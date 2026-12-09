#!/usr/bin/env python3
"""Voice track for an episode: Brazilian voices from the ElevenLabs shared library (added to the account on first
use), TTS per line, pitch/tempo per character, silent gaps for scripted events (door opening etc.).

Usage: python cartoon/voices.py <episode.json> <out_dir>
Writes <slug>_timeline.json, <slug>_mix.wav and <slug>_voices.txt to out_dir.
Episode "lines" items: {"who": name, "text": ...} or {"event": "door", "dur": 1.8}.
Character keys: "br": {"gender": "female"|"male", "age": "young"|"middle_aged"|"old"}, "voices": fallback names,
"pitch", "speed".
"""
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
import requests

SR = 44100
KEY = os.environ["ELEVENLABS_API_KEY"]
HDR = {"xi-api-key": KEY}
API = "https://api.elevenlabs.io/v1"


def my_voices():
    r = requests.get(f"{API}/voices", headers=HDR, timeout=60); r.raise_for_status()
    return r.json().get("voices", [])


def find_br(crit, taken):
    """Most used Brazilian-Portuguese shared voice matching gender/age that we don't use yet."""
    params = {"language": "pt", "accent": "brazilian", "page_size": 30, "sort": "usage_character_count_1y"}
    params.update({k: v for k, v in crit.items() if k in ("gender", "age", "use_case")})
    try:
        r = requests.get(f"{API}/shared-voices", headers=HDR, params=params, timeout=60)
        r.raise_for_status()
    except Exception as e:
        print("shared-voices search failed:", e); return None
    for v in r.json().get("voices", []):
        if v["voice_id"] in taken:
            continue
        return v
    return None


def add_shared(v):
    name = f"BR {v.get('name', 'voz')[:30]}"
    r = requests.post(f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}", headers=HDR,
                      json={"new_name": name}, timeout=60)
    if r.ok:
        return r.json().get("voice_id"), name
    print("add shared voice failed:", r.status_code, r.text[:200])
    return None, None


def tts(voice_id, text, out):
    for body in ({"text": text, "model_id": "eleven_v3", "language_code": "pt",
                  "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}},
                 {"text": text, "model_id": "eleven_multilingual_v2",
                  "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.5}}):
        r = requests.post(f"{API}/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                          headers={**HDR, "Content-Type": "application/json"}, json=body, timeout=180)
        if r.ok and len(r.content) > 1000:
            out.write_bytes(r.content); return body["model_id"]
        print("TTS", body["model_id"], r.status_code, r.text[:160])
    raise RuntimeError("TTS failed")


def to_wav(src, dst, pitch, speed):
    chain = []
    if abs(pitch - 1) > 0.01:
        chain.append(f"asetrate={int(SR * pitch)},aresample={SR}")
    tempo = speed / pitch
    if abs(tempo - 1) > 0.01:
        chain.append(f"atempo={tempo:.4f}")
    chain += ["silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
              "silenceremove=start_periods=1:start_threshold=-45dB,areverse", "loudnorm=I=-16:TP=-1.5"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af", ",".join(chain), "-ac", "1",
                    "-ar", str(SR), str(dst)], check=True)


def read(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def main(ep_path, out_dir):
    ep = json.loads(Path(ep_path).read_text())
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    work = out / f"_{ep['slug']}"; work.mkdir(exist_ok=True)
    mine = my_voices()
    by_name = {v["name"]: v["voice_id"] for v in mine}
    short = {v["name"].split(" ")[0]: v["voice_id"] for v in mine}
    taken, chosen = set(), {}
    # fixed cast voices (cartoon/cast.json): every character keeps the same voice in every episode; all registered
    # voices are reserved so a new character never takes a recurring character's voice
    cast_file = Path(__file__).with_name("cast.json")
    CAST = json.loads(cast_file.read_text()) if cast_file.exists() else {}
    taken |= {by_name[v["voice_name"]] for v in CAST.values() if v.get("voice_name") in by_name}
    for n, c in ep["characters"].items():
        vid = label = None
        pinned = CAST.get(n, {}).get("voice_name")
        if c.get("voice_id"):
            vid, label = c["voice_id"], c["voice_id"]
        elif pinned in by_name:
            vid, label = by_name[pinned], pinned
        elif c.get("br"):
            v = find_br(c["br"], taken)
            if v:
                nm = f"BR {v.get('name', 'voz')[:30]}"
                if nm in by_name:
                    vid, label = by_name[nm], nm
                else:
                    vid, label = add_shared(v)
                    if vid:
                        by_name[label] = vid
        if not vid:
            for pref in c.get("voices", []):
                if pref in short and short[pref] not in taken:
                    vid, label = short[pref], pref; break
        if not vid:
            vid, label = "7lu3ze7orhWaNeSPowWx", "padrão do canal"
        taken.add(vid); c["_vid"] = vid; chosen[n] = label
        print(f"{n}: {label}")
    (out / f"{ep['slug']}_voices.txt").write_text("\n".join(f"{k}: {v}" for k, v in chosen.items()))

    t, gap = 0.45, 0.24
    tl, parts = [], []
    for i, ln in enumerate(ep["lines"]):
        if ln.get("event"):
            tl.append({"event": ln["event"], "start": t, "end": t + ln.get("dur", 1.5), **{k: v for k, v in ln.items() if k not in ("event", "dur")}})
            t += ln.get("dur", 1.5) + gap
            continue
        c = ep["characters"][ln["who"]]
        mp3, wav = work / f"l{i:02d}.mp3", work / f"l{i:02d}.wav"
        tts(c["_vid"], ln["text"], mp3)
        to_wav(mp3, wav, c.get("pitch", 1.0), c.get("speed", 1.0))
        a = read(wav)
        tl.append({"who": ln["who"], "text": ln["text"], "start": t, "end": t + len(a) / SR, **{k: v for k, v in ln.items() if k not in ("who", "text")}})
        parts.append((t, a))
        t += len(a) / SR + gap
    total = t + 0.8
    mix = np.zeros(int(total * SR) + SR // 2, dtype=np.float32)
    for st, a in parts:
        s = int(st * SR); mix[s:s + len(a)] += a
    with wave.open(str(out / f"{ep['slug']}_mix.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    (out / f"{ep['slug']}_timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    print(f"{ep['slug']}: {total:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

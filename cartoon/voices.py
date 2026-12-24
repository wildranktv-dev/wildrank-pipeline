#!/usr/bin/env python3
"""Voice track for an episode: Brazilian voices from the ElevenLabs shared library (added to the account on first
use), TTS per line, pitch/tempo per character, silent gaps for scripted events (door opening etc.).

Usage: python cartoon/voices.py <episode.json> <out_dir>
Writes <slug>_timeline.json, <slug>_mix.wav and <slug>_voices.txt to out_dir.
Episode "lines" items: {"who": name, "text": ...} or {"event": "door", "dur": 1.8}.
Character keys: "br": {"gender": "female"|"male", "age": "young"|"middle_aged"|"old"}, "voices": fallback names,
"pitch", "speed". cast.json "pitch_rb" + "treble" (formant-preserving pitch-up, brighter) override "pitch".
Acting (owner, 11/12/2026: voices were flat, the Ovo's energy is the reference): every spoken line goes to Eleven v3 with
an emotion tag. A line may carry "tone": "excited" (or inline tags like "[gasps] Não!" in its text); otherwise the
character's default "tone" from cast.json is used. Tags are spoken as direction, never shown in captions. cast.json may
also set "speed_min" (floor for the episode's speed) and "stability" (v3: 0.0 creative, 0.5 natural, 1.0 robust).
A cast entry with "recast" and no "voice_name" gets a new Brazilian voice from the shared library on its next episode.
"""
import re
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
    params.update({k: v for k, v in crit.items() if k in ("gender", "age", "use_case", "search", "descriptives")})
    try:
        r = requests.get(f"{API}/shared-voices", headers=HDR, params=params, timeout=60)
        r.raise_for_status()
    except Exception as e:
        print("shared-voices search failed:", e); return None
    for v in r.json().get("voices", []):
        # "taken" holds account ids, shared-library ids and "BR <name>" labels: the account id differs from the shared id,
        # so without the labels a new character got a recurring character's voice (Garrafa Térmica = Manteiga, 15/12/2026)
        if v["voice_id"] in taken or f"BR {v.get('name', 'voz')[:30]}" in taken:
            continue
        return v
    if crit.get("search"):  # nothing matched the descriptive search: same gender/age, most used
        return find_br({k: v for k, v in crit.items() if k != "search"}, taken)
    return None


def restore_voice(cc):
    """Find the cast voice in the shared library (by its shared id, else by name) and add it back with its pinned name."""
    if cc.get("shared_voice_id") and cc.get("public_owner_id"):  # exact voice from the casting test (owner, 14/12/2026)
        r = requests.post(f"{API}/voices/add/{cc['public_owner_id']}/{cc['shared_voice_id']}", headers=HDR,
                          json={"new_name": cc["voice_name"]}, timeout=60)
        if r.ok:
            return r.json().get("voice_id"), cc["voice_name"]
        print("add exact shared voice failed:", r.status_code, r.text[:200])
    want_id = cc.get("shared_voice_id")
    base = cc["voice_name"].removeprefix("BR ").split(" - ")[0]
    try:
        r = requests.get(f"{API}/shared-voices", headers=HDR, timeout=60,
                         params={"search": base, "language": "pt", "page_size": 50})
        r.raise_for_status()
    except Exception as e:  # noqa: BLE001
        print("shared voice search failed:", e); return None
    for v in r.json().get("voices", []):
        if (want_id and v.get("voice_id") == want_id) or (not want_id and f"BR {v.get('name', '')[:30]}" == cc["voice_name"]):
            vid, name = add_shared(v)
            return (vid, name) if vid else None
    return None


def add_shared(v):
    name = f"BR {v.get('name', 'voz')[:30]}"
    r = requests.post(f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}", headers=HDR,
                      json={"new_name": name}, timeout=60)
    if r.ok:
        return r.json().get("voice_id"), name
    print("add shared voice failed:", r.status_code, r.text[:200])
    return None, None


INTENSE = {"shouts", "shouting", "crying", "angry", "furious", "desperate", "laughs", "gasps", "panicking",
            "frustrated", "disappointed", "offended", "dramatically", "screaming", "sobbing"}
TAG = re.compile(r"\[[^\]]{1,30}\]\s*")


def clean(text):
    """Text without audio tags (captions, v2 fallback)."""
    return re.sub(r"\s{2,}", " ", TAG.sub("", text)).strip()


LANG = "pt"  # episode "language" (Wild Rank duel tests are in English)


def tts(voice_id, text, out, stability=0.5):
    for body in ({"text": text, "model_id": "eleven_v3", "language_code": LANG,
                  "voice_settings": {"stability": stability, "similarity_boost": 0.8}},
                 {"text": clean(text), "model_id": "eleven_multilingual_v2",
                  "voice_settings": {"stability": 0.3, "similarity_boost": 0.8, "style": 0.6}}):
        r = requests.post(f"{API}/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                          headers={**HDR, "Content-Type": "application/json"}, json=body, timeout=180)
        if r.ok and len(r.content) > 1000:
            out.write_bytes(r.content); return body["model_id"]
        print("TTS", body["model_id"], r.status_code, r.text[:160])
    raise RuntimeError("TTS failed")


def to_wav(src, dst, pitch, speed, rb_pitch=None, treble=None):
    chain = []
    if rb_pitch:  # owner, 13/12/2026: shrill kid voices; rubberband keeps the voice clear (asetrate muffled it)
        chain.append(f"rubberband=pitch={rb_pitch}:formant=preserved:transients=crisp")
        if treble:
            chain.append(f"treble=g={treble}:f=3500")
        pitch = 1.0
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
    global LANG
    LANG = ep.get("language", "pt")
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
    for n in ep["characters"]:  # a pinned cast voice missing from the account (e.g. deleted by a casting test) is re-added
        cc = CAST.get(n, {})
        if cc.get("voice_name") and cc["voice_name"] not in by_name:
            got = restore_voice(cc)
            if got:
                by_name[got[1]] = by_name[cc["voice_name"]] = got[0]
                print(f"restored missing cast voice for {n}: {got[1]}")
            else:
                print(f"WARNING: cast voice for {n} ({cc['voice_name']}) is missing and could not be restored")
    taken |= {by_name[v[k]] for v in CAST.values() for k in ("voice_name", "old_voice_name") if v.get(k) in by_name}
    taken |= {v[k] for v in CAST.values() for k in ("voice_name", "old_voice_name", "shared_voice_id") if v.get(k)}
    for n, c in ep["characters"].items():
        vid = label = None
        cc = CAST.get(n, {})
        pinned = cc.get("voice_name")
        if not pinned and cc.get("recast") and not c.get("voice_id"):
            c["br"] = {**c.get("br", {}), **cc["recast"]}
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
        taken |= {vid, label}; c["_vid"] = vid; chosen[n] = label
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
        cc = CAST.get(ln["who"], {})
        mp3, wav = work / f"l{i:02d}.mp3", work / f"l{i:02d}.wav"
        spoken = ln["text"]
        tone = ln.get("tone") or ("" if TAG.match(spoken) else cc.get("tone", ""))
        tags = [x.strip() for x in tone.split(",") if x.strip()]
        if tags and not TAG.match(spoken):
            spoken = " ".join(f"[{x}]" for x in tags[:2]) + " " + spoken
        # strong emotions (owner, 11/12/2026: more shouting, real disappointment) use v3's creative setting
        inline = set(re.findall(r"\[([^\]]{1,30})\]", ln["text"]))
        stab = ln.get("stability", cc.get("stability", 0.0))  # owner 14/12/2026: same expressive mode as the casting test (v3 creative = 0.0) for everyone
        if not (mp3.exists() and mp3.stat().st_size > 1000):  # resume after a quota stop: never pay a line twice (24/12/2026)
            tts(c["_vid"], spoken, mp3, stab)
        to_wav(mp3, wav, c.get("pitch", 1.0), max(c.get("speed", 1.0), cc.get("speed_min", 0)), cc.get("pitch_rb"), cc.get("treble"))
        a = read(wav)
        tl.append({"who": ln["who"], "text": clean(ln["text"]), "start": t, "end": t + len(a) / SR,
                   **{k: v for k, v in ln.items() if k not in ("who", "text", "tone", "stability")}})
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

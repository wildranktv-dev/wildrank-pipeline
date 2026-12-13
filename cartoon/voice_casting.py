#!/usr/bin/env python3
"""Voice casting test (owner, 13/12/2026: "as vozes precisam ser engraçadas, ter sotaque, chamar a atenção; a do ovo
é muito boa; o menino está abafado"). For each character, several Brazilian candidates say the SAME funny test line
with Eleven v3 acting tags and no pitch shift (pitch-shifting with asetrate is what made some voices sound muffled):
- library candidates: ElevenLabs shared library, searched by accent/region/style words;
- designed candidates: ElevenLabs Voice Design from a written description (regional accent, energy), when allowed.
Writes <out>/casting.json (who, option, source, name, ids, file) and one mp3 per candidate. Library voices are added to
the account only to speak the test line and removed right after (no voice slots used); the chosen ones are re-added
later from their ids.

    python cartoon/voice_casting.py cartoon/casting.json out/
"""
import base64
import json
import os
import sys
import time
from pathlib import Path

import subprocess

import requests

KEY = os.environ["ELEVENLABS_API_KEY"]
EXCLUDE = set()
HDR = {"xi-api-key": KEY}
API = "https://api.elevenlabs.io/v1"


def variants(f, specs, results, base):
    """Extra versions of the same take (no extra TTS cost): e.g. higher and brighter for a shrill kid voice.
    rubberband keeps the voice clear (asetrate made voices sound muffled)."""
    for k, v in enumerate(specs):
        g = f.with_name(f.stem + "abcdefg"[k + 1] + ".mp3")
        af = f"rubberband=pitch={v['pitch']}:formant=preserved:transients=crisp,treble=g={v.get('treble', 4)}:f=3500,loudnorm=I=-16"
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(f), "-af", af, "-b:a", "160k", str(g)])
        if r.returncode == 0:
            results.append(dict(base, opt=f"{base['opt']}{'abcdefg'[k + 1]}", variant=v["name"], file=g.name))


def search(q, taken):
    params = {"language": "pt", "page_size": 20, "sort": "usage_character_count_1y"}
    params.update(q)
    r = requests.get(f"{API}/shared-voices", headers=HDR, params=params, timeout=60)
    if not r.ok:
        print("search failed", q, r.status_code, r.text[:200]); return None
    for v in r.json().get("voices", []):
        if v["voice_id"] in taken or v.get("name", "").split(" - ")[0] in EXCLUDE or (v.get("accent") or "").lower() not in ("brazilian", "", "brazil", "pt-br", "brasileiro"):
            continue
        return v
    return None


def tts(voice_id, text, out):
    body = {"text": text, "model_id": "eleven_v3", "language_code": "pt", "voice_settings": {"stability": 0.0}}
    r = requests.post(f"{API}/text-to-speech/{voice_id}?output_format=mp3_44100_128", headers=HDR, json=body, timeout=180)
    if not r.ok:
        print("tts failed", r.status_code, r.text[:200]); return False
    out.write_bytes(r.content); return True


def main(cfg_path, out_dir):
    cfg = json.loads(Path(cfg_path).read_text())
    EXCLUDE.update(cfg.get("exclude", []))
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    mine = requests.get(f"{API}/voices", headers=HDR, timeout=60).json().get("voices", [])
    by_name = {v["name"]: v["voice_id"] for v in mine}
    results, taken = [], {v["voice_id"] for v in mine}  # never audition (and then delete) a voice we already own
    for ch in cfg["characters"]:
        who, line = ch["who"], ch["line"]
        n = 0
        if ch.get("current"):  # the voice in use today, for comparison
            vid = by_name.get(ch["current"])
            if vid:
                n += 1
                f = out / f"{who}_{n}.mp3"
                if tts(vid, line, f):
                    results.append({"who": who, "opt": n, "source": "atual", "name": ch["current"], "voice_id": vid, "file": f.name})
        for q in ch.get("library", []):
            if n >= ch.get("max", 4):
                break
            v = search(q, taken)
            if not v:
                continue
            taken.add(v["voice_id"])
            r = requests.post(f"{API}/voices/add/{v['public_owner_id']}/{v['voice_id']}", headers=HDR,
                              json={"new_name": f"casting {who} {v['name'][:20]}"}, timeout=60)
            if not r.ok:
                print("add failed", r.status_code, r.text[:200]); continue
            vid = r.json()["voice_id"]
            n += 1
            f = out / f"{who}_{n}.mp3"
            ok = tts(vid, line, f)
            if vid not in by_name.values():  # only remove the temporary copy, never a cast voice
                requests.delete(f"{API}/voices/{vid}", headers=HDR, timeout=60)
            if ok:
                base = {"who": who, "opt": n, "source": "biblioteca", "name": v["name"], "accent": v.get("accent"),
                        "description": (v.get("description") or "")[:160], "public_owner_id": v["public_owner_id"],
                        "shared_voice_id": v["voice_id"], "file": f.name, "query": q}
                results.append(base)
                variants(f, ch.get("variants", []), results, base)
            time.sleep(0.5)
        for desc in ch.get("design", []):
            text = line if len(line) >= 100 else (line + " ") * (100 // max(1, len(line)) + 1)
            r = requests.post(f"{API}/text-to-voice/design", headers=HDR, timeout=180,
                              json={"voice_description": desc, "model_id": "eleven_ttv_v3", "text": text[:1000]})
            if not r.ok:
                print("design failed", r.status_code, r.text[:300]); continue
            pv = (r.json().get("previews") or [None])[0]
            if not pv:
                continue
            n += 1
            f = out / f"{who}_{n}.mp3"
            f.write_bytes(base64.b64decode(pv["audio_base_64"]))
            vid = None
            c = requests.post(f"{API}/text-to-voice", headers=HDR, timeout=120,
                              json={"voice_name": f"casting {who} {n}", "voice_description": desc, "generated_voice_id": pv.get("generated_voice_id")})
            if c.ok:
                vid = c.json().get("voice_id")
            else:
                print("create designed voice failed", c.status_code, c.text[:200])
            results.append({"who": who, "opt": n, "source": "criada", "name": f"casting {who} {n}", "description": desc,
                            "voice_id": vid, "file": f.name})
        print(who, n, "opções")
    (out / "casting.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

#!/usr/bin/env python3
"""Cartoon Short composer: original characters + AI voices (ElevenLabs), lip flap, blinking, big captions.

Usage: python cartoon/compose.py cartoon/episodes/<ep>.json [--fake-audio]
Output: out/cartoon/<slug>.mp4 (1080x1920, 30 fps) and <slug>_voices.txt
Env: ELEVENLABS_API_KEY (not needed with --fake-audio, which uses placeholder tones to check visuals).
"""
import json
import math
import os
import random
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK = (29, 27, 46)


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


# ---------- voices ----------
def el_voices(key):
    import requests
    r = requests.get("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": key}, timeout=60)
    r.raise_for_status()
    return {v["name"].split(" ")[0].split("-")[0].strip(): v["voice_id"] for v in r.json().get("voices", [])}


def tts(key, voice_id, text, speed, out_mp3):
    import requests
    body_v3 = {"text": text, "model_id": "eleven_v3", "language_code": "pt",
               "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}
    body_v2 = {"text": text, "model_id": "eleven_multilingual_v2",
               "voice_settings": {"stability": 0.35, "similarity_boost": 0.75, "style": 0.55,
                                  "speed": max(0.7, min(1.2, speed))}}
    for body in (body_v3, body_v2):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
                          headers={"xi-api-key": key, "Content-Type": "application/json"}, json=body, timeout=180)
        if r.ok and len(r.content) > 1000:
            out_mp3.write_bytes(r.content)
            return body["model_id"]
        print(f"TTS {body['model_id']} failed {r.status_code}: {r.text[:200]}")
    raise RuntimeError("TTS failed")


def to_wav(src, dst, pitch=1.0, speed=1.0, v3=False):
    """Mono 44.1k wav; pitch shift keeps duration (asetrate + atempo); v3 has no speed setting, so apply it here."""
    tempo = (1.0 / pitch) * (speed if v3 else 1.0)
    chain = []
    if abs(pitch - 1) > 0.01:
        chain.append(f"asetrate={int(SR * pitch)},aresample={SR}")
    t = tempo
    while t > 2.0:
        chain.append("atempo=2.0"); t /= 2
    while t < 0.5:
        chain.append("atempo=0.5"); t /= 0.5
    if abs(t - 1) > 0.01:
        chain.append(f"atempo={t:.4f}")
    chain.append("silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse")
    chain.append("loudnorm=I=-16:TP=-1.5")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-af", ",".join(chain), "-ac", "1", "-ar", str(SR), str(dst)])


def fake_wav(text, dst, pitch):
    n = int(SR * max(0.8, len(text.split()) * 0.33))
    t = np.arange(n) / SR
    env = (np.sin(2 * np.pi * 3.5 * t) > -0.2).astype(float)
    sig = 0.25 * np.sin(2 * np.pi * 220 * pitch * t) * env
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((sig * 32767).astype(np.int16).tobytes())


def read_wav(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


# ---------- drawing ----------
def load_char(name, height, sketch=False):
    """Variants keyed (mouth, eyes, seed). Sketch style has 3 line-boil seeds per pose."""
    v = {}
    for mo in (0, 1):
        for ec in (0, 1):
            for sd in (range(3) if sketch else [0]):
                f = ASSETS / ("sketch" if sketch else "") / (f"{name}_m{mo}_e{ec}_s{sd}.png" if sketch else f"{name}_m{mo}_e{ec}.png")
                im = Image.open(f).convert("RGBA")
                im = im.crop(im.getbbox())
                w = int(im.width * height / im.height)
                v[(mo, ec, sd)] = im.resize((w, height), Image.LANCZOS)
    return v


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        t = f"{cur} {wd}".strip()
        if draw.textlength(t, font=font) > maxw and cur:
            lines.append(cur); cur = wd
        else:
            cur = t
    lines.append(cur)
    return lines


def main(ep_path, fake=False):
    ep = json.loads(Path(ep_path).read_text())
    slug = ep["slug"]
    out = Path("out/cartoon"); out.mkdir(parents=True, exist_ok=True)
    work = Path("work/cartoon") / slug; work.mkdir(parents=True, exist_ok=True)
    chars = ep["characters"]

    # 1) voices
    key = os.environ.get("ELEVENLABS_API_KEY")
    avail = {} if fake else el_voices(key)
    if not fake:
        print("available voices:", ", ".join(sorted(avail)))
    chosen, used = {}, set()
    for name, c in chars.items():
        vid = None
        for pref in c["voices"]:
            if pref in avail and avail[pref] not in used:
                vid = avail[pref]; chosen[name] = pref; break
        if not vid and not fake:
            rest = [v for k, v in sorted(avail.items()) if v not in used]
            vid = rest[0] if rest else "7lu3ze7orhWaNeSPowWx"
            chosen[name] = next((k for k, v in avail.items() if v == vid), vid)
        used.add(vid)
        c["_vid"] = vid
    (out / f"{slug}_voices.txt").write_text("\n".join(f"{k}: {v}" for k, v in chosen.items()))

    # 2) audio per line -> timeline
    gap, t = 0.22, 0.35
    timeline, pieces = [], []
    for i, ln in enumerate(ep["lines"]):
        c = chars[ln["who"]]
        wav = work / f"l{i:02d}.wav"
        if fake:
            fake_wav(ln["text"], wav, c.get("pitch", 1))
        else:
            mp3 = work / f"l{i:02d}.mp3"
            model = tts(key, c["_vid"], ln["text"], c.get("speed", 1.0), mp3)
            to_wav(mp3, wav, c.get("pitch", 1.0), c.get("speed", 1.0), v3=(model == "eleven_v3"))
        a = read_wav(wav)
        timeline.append({"who": ln["who"], "text": ln["text"], "start": t, "end": t + len(a) / SR, "audio": a})
        t += len(a) / SR + gap
    total = t + 0.6
    mix = np.zeros(int(total * SR) + SR, dtype=np.float32)
    for seg in timeline:
        s = int(seg["start"] * SR); mix[s:s + len(seg["audio"])] += seg["audio"]
    mix = np.clip(mix, -1, 1)
    audio_path = out / f"{slug}_mix.wav"
    (out / f"{slug}_timeline.json").write_text(json.dumps(
        [{k: v for k, v in sg.items() if k != "audio"} for sg in timeline], ensure_ascii=False, indent=1))
    with wave.open(str(audio_path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    nframes = int(total * FPS)
    hop = SR // FPS
    rms = np.array([np.sqrt(np.mean(mix[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(nframes)])
    thr = max(0.02, np.percentile(rms[rms > 0.005], 35) if (rms > 0.005).any() else 0.02)

    # 3) frames
    sketch = ep.get("style") == "sketch"
    bg = Image.open(ASSETS / ("sketch" if sketch else "") / f"{ep['bg']}.png").convert("RGBA").resize((W, H))
    sprites = {n: load_char(n, c["height"], sketch) for n, c in chars.items() if not c.get("offscreen")}
    hand = str(ROOT / "fonts" / "PatrickHandSC-Regular.ttf")
    f_cap = ImageFont.truetype(hand if sketch else FONT, 84 if sketch else 66)
    f_tag = ImageFont.truetype(hand if sketch else FONT, 50 if sketch else 38)
    f_ban = ImageFont.truetype(hand if sketch else FONT, 58 if sketch else 46)
    rnd = random.Random(7)
    blink_at = {n: [] for n in sprites}
    for n in sprites:
        tt = rnd.uniform(0.5, 2.0)
        while tt < total:
            blink_at[n].append(tt); tt += rnd.uniform(2.2, 4.5)

    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio_path),
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                             "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                             str(out / f"{slug}.mp4")], stdin=subprocess.PIPE)
    mouth_state = {n: 0 for n in sprites}
    for fi in range(nframes):
        ts = fi / FPS
        cur = next((s for s in timeline if s["start"] - 0.05 <= ts <= s["end"] + 0.12), None)
        speaker = cur["who"] if cur else None
        frame = bg.copy()
        shake = (0, 0)
        if speaker and chars[speaker].get("shake"):
            shake = (rnd.randint(-14, 14), rnd.randint(-10, 10))
        for n, c in chars.items():
            if c.get("offscreen"):
                continue
            talking = speaker == n
            if talking:
                loud = rms[fi] > thr
                mouth_state[n] = 1 if loud and (fi % 4 != 3) else 0
            else:
                mouth_state[n] = 0
            ec = 1 if any(b <= ts < b + 0.13 for b in blink_at[n]) else 0
            sd = (fi // 4) % 3 if sketch else 0  # line boil at 7.5 fps
            im = sprites[n][(mouth_state[n], ec, sd)]
            if talking:
                sc = 1.0 + 0.035 * abs(math.sin(ts * 9))
                im = im.resize((int(im.width * sc), int(im.height * sc)), Image.BILINEAR)
                dy = -int(10 * abs(math.sin(ts * 9)))
            else:
                dy = int(4 * math.sin(ts * 2 + hash(n) % 7))
            if c.get("flip"):
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
            x = c["x"] - im.width // 2 + shake[0]
            y = c["bottom"] - im.height + dy + shake[1]
            # soft shadow
            sh = Image.new("RGBA", (int(im.width * 0.8), 40), (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse([0, 0, sh.width, 40], fill=(0, 0, 0, 70))
            frame.alpha_composite(sh, (c["x"] - sh.width // 2, c["bottom"] - 22))
            frame.alpha_composite(im, (x, y))
        d = ImageDraw.Draw(frame)
        if sketch:
            pen, red = (43, 38, 34), (122, 34, 34)
            d.text((W / 2, 170), ep["banner"], font=f_ban, fill=red, anchor="mm")
            if cur:
                c = chars[cur["who"]]
                d.text((W / 2, 270), c["label"] + ":", font=f_tag, fill=red, anchor="mm")
                lines = wrap(d, cur["text"].upper(), f_cap, 940)
                for k, ln in enumerate(lines[:5]):
                    d.text((W / 2, 370 + k * 98), ln, font=f_cap, fill=pen, anchor="mm")
            proc.stdin.write(frame.convert("RGB").tobytes())
            continue
        # banner (episode context) at the top
        bw = d.textlength(ep["banner"], font=f_ban)
        d.rounded_rectangle([(W - bw) / 2 - 30, 150, (W + bw) / 2 + 30, 230], radius=24, fill=(20, 18, 35, 220))
        d.text((W / 2, 190), ep["banner"], font=f_ban, fill=(255, 210, 63), anchor="mm")
        # caption of the current line
        if cur:
            c = chars[cur["who"]]
            lines = wrap(d, cur["text"], f_cap, 900)
            y0 = 1610
            tag = c["label"]
            tw = d.textlength(tag, font=f_tag)
            col = tuple(int(c["color"][i:i + 2], 16) for i in (1, 3, 5))
            d.rounded_rectangle([60, y0 - 70, 60 + tw + 40, y0 - 12], radius=18, fill=col + (255,), outline=INK, width=5)
            d.text((80, y0 - 41), tag, font=f_tag, fill=INK, anchor="lm")
            for k, ln in enumerate(lines[:4]):
                d.text((W / 2, y0 + 40 + k * 82), ln, font=f_cap, fill="white", anchor="mm",
                       stroke_width=9, stroke_fill=INK)
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    print(f"{slug}: {total:.1f}s, voices {chosen}")


if __name__ == "__main__":
    main(sys.argv[1], fake="--fake-audio" in sys.argv)

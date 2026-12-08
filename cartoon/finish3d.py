#!/usr/bin/env python3
"""Upscale rendered 3D frames to 1080x1920, add Shorts captions + POV title, mux the voice track.
Usage: python cartoon/finish3d.py <episode.json> <timeline.json> <mix.wav> <frames_dir> <fps> <out.mp4>
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ep, tl, wav, frames, fps, out = sys.argv[1:7]
import wave as _w
import numpy as np


def add_sfx(wav_in, timeline, wav_out):
    """Fridge hum + door click/whoosh/thump + boing on exclamations, mixed under the voices."""
    with _w.open(wav_in) as w:
        sr = w.getframerate(); v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    rng = np.random.default_rng(3); n = len(v); t = np.arange(n) / sr
    hum = 0.012 * (np.sin(2 * np.pi * 58 * t) + 0.5 * np.sin(2 * np.pi * 116 * t)) + 0.004 * np.convolve(rng.normal(0, 1, n), np.ones(30) / 30, "same")
    mix = v + hum.astype(np.float32)
    def put(at, sig, g):
        s = int(at * sr); e = min(n, s + len(sig))
        if 0 <= s < n: mix[s:e] += (sig[:e - s] * g).astype(np.float32)
    def click():
        tt = np.arange(int(sr * 0.05)) / sr; return np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 120)
    def whoosh(d=0.6):
        m = int(sr * d); x = np.convolve(rng.normal(0, 1, m), np.ones(12) / 12, "same"); return x * np.sin(np.pi * np.arange(m) / m)
    def thump():
        tt = np.arange(int(sr * 0.3)) / sr; return np.sin(2 * np.pi * (60 + 50 * np.exp(-tt * 25)) * tt) * np.exp(-tt * 12)
    def boing():
        tt = np.arange(int(sr * 0.45)) / sr; f = 170 + 200 * np.sin(np.pi * tt / 0.45) + 22 * np.sin(2 * np.pi * 17 * tt)
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 5)
    for s in timeline:
        if s.get("event") == "door":
            put(s["start"] - 0.05, click(), 0.5); put(s["start"], whoosh(), 0.35)
            if not s.get("stay_open"):
                put(s["end"] - 0.1, thump(), 0.8)
        elif s.get("text", "").strip().endswith("!") and s.get("who") != "vo":
            put(s["start"] + 0.05, boing(), 0.12)
    with _w.open(wav_out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
fps = int(fps)
ep = json.loads(Path(ep).read_text())
timeline = json.loads(Path(tl).read_text())
add_sfx(wav, timeline, wav + ".sfx.wav"); wav = wav + ".sfx.wav"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_cap, f_tag, f_ban = ImageFont.truetype(FONT, 70), ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 50)
files = sorted(Path(frames).glob("f*.png"))
W, H = 1080, 1920


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=font) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    return lines + [cur]


p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                      "-r", str(fps), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
                     stdin=subprocess.PIPE)
for i, f in enumerate(files):
    t = i / fps
    im = Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im, "RGBA")
    ban = ep["banner"]
    fb = f_ban
    while d.textlength(ban, font=fb) > 900:
        fb = ImageFont.truetype(FONT, fb.size - 2)
    bw = d.textlength(ban, font=fb)
    d.rounded_rectangle([(W - bw) / 2 - 28, 150, (W + bw) / 2 + 28, 236], radius=26, fill=(15, 14, 28, 200))
    d.text((W / 2, 193), ban, font=fb, fill=(255, 210, 63), anchor="mm")
    cur = next((s for s in timeline if "who" in s and s["start"] - 0.05 <= t <= s["end"] + 0.12), None)
    if cur:
        c = ep["characters"][cur["who"]]
        fc = f_cap
        lines = wrap(d, cur["text"], fc, 920)
        while len(lines) > 4 and fc.size > 46:
            fc = ImageFont.truetype(FONT, fc.size - 4); lines = wrap(d, cur["text"], fc, 920)
        y0 = 1480
        tag = c["label"]; tw = d.textlength(tag, font=f_tag)
        col = tuple(int(c["color"][k:k + 2], 16) for k in (1, 3, 5))
        d.rounded_rectangle([60, y0 - 72, 60 + tw + 40, y0 - 14], radius=18, fill=col + (255,), outline=(20, 20, 30), width=5)
        d.text((80, y0 - 43), tag, font=f_tag, fill=(20, 20, 30), anchor="lm")
        for k, ln in enumerate(lines[:4]):
            d.text((W / 2, y0 + 40 + k * int(fc.size * 1.22)), ln, font=fc, fill="white", anchor="mm", stroke_width=9, stroke_fill=(20, 18, 30))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print("ok", out)

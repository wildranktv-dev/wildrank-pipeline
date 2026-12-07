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
fps = int(fps)
ep = json.loads(Path(ep).read_text())
timeline = json.loads(Path(tl).read_text())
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
    cur = next((s for s in timeline if s["start"] - 0.05 <= t <= s["end"] + 0.12), None)
    if cur:
        c = ep["characters"][cur["who"]]
        lines = wrap(d, cur["text"], f_cap, 920)
        y0 = 1480
        tag = c["label"]; tw = d.textlength(tag, font=f_tag)
        col = tuple(int(c["color"][k:k + 2], 16) for k in (1, 3, 5))
        d.rounded_rectangle([60, y0 - 72, 60 + tw + 40, y0 - 14], radius=18, fill=col + (255,), outline=(20, 20, 30), width=5)
        d.text((80, y0 - 43), tag, font=f_tag, fill=(20, 20, 30), anchor="lm")
        for k, ln in enumerate(lines[:4]):
            d.text((W / 2, y0 + 40 + k * 86), ln, font=f_cap, fill="white", anchor="mm", stroke_width=9, stroke_fill=(20, 18, 30))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print("ok", out)

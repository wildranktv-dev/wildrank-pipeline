#!/usr/bin/env python3
"""2D cartoon Short with lots of motion: whip-zoom camera cuts, character entrances, hops with squash, double takes,
pop-up '!'/'?' effects, word-by-word captions and synthesized sound effects (whoosh, pop, boing).

Usage: python cartoon/compose_motion.py <episode.json> <timeline.json> <mix.wav> <out.mp4>
(timeline + mix come from compose.py, so no new TTS is spent)
"""
import json
import math
import random
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from compose import ASSETS, FONT, INK, load_char  # noqa: E402

W, H, FPS, SR = 1080, 1920, 30, 44100
ep_p, tl_p, wav_p, out_p = sys.argv[1:5]
ep = json.loads(Path(ep_p).read_text())
timeline = json.loads(Path(tl_p).read_text())
chars = ep["characters"]
with wave.open(wav_p) as w:
    voice = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
TOTAL = len(voice) / SR
NF = int(TOTAL * FPS)
hop = SR // FPS
rms = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(NF)])
thr = max(0.02, np.percentile(rms[rms > 0.005], 35))
rnd = random.Random(5)


# ---------- synthesized SFX ----------
def sfx_whoosh(d=0.28):
    n = int(SR * d); t = np.arange(n) / SR
    noise = np.random.default_rng(1).normal(0, 1, n)
    # crude band sweep: moving average of decreasing length
    out = np.zeros(n)
    for k, win in enumerate((40, 20, 10, 5)):
        sm = np.convolve(noise, np.ones(win) / win, mode="same")
        out += sm * np.clip(1 - abs(t / d - (k + 0.5) / 4) * 3, 0, 1)
    return 0.5 * out * np.sin(np.pi * t / d)


def sfx_pop(d=0.12):
    t = np.arange(int(SR * d)) / SR
    f = 900 * np.exp(-t * 25) + 250
    return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)


def sfx_boing(d=0.45):
    t = np.arange(int(SR * d)) / SR
    f = 180 + 220 * np.sin(np.pi * t / d) + 25 * np.sin(2 * np.pi * 18 * t)
    return 0.45 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)


def sfx_thud(d=0.25):
    t = np.arange(int(SR * d)) / SR
    return 0.8 * np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 14)


SFX = {"whoosh": sfx_whoosh(), "pop": sfx_pop(), "boing": sfx_boing(), "thud": sfx_thud()}
events = []  # (time, name, gain)

# ---------- plan: camera shots, hops, icons ----------
on_stage = [n for n, c in chars.items() if not c.get("offscreen")]
shots = []
for i, s in enumerate(timeline):
    excl = s["text"].strip().endswith("!") or s["text"].strip().endswith("!?")
    ques = s["text"].strip().endswith("?")
    off = chars[s["who"]].get("offscreen")
    if off:
        shot = ("wide", 1.08)
    elif i == 0 or i % 3 == 2:
        shot = ("wide", 1.0)
    else:
        shot = (s["who"], 1.6)
    shots.append(shot)
    s.update(excl=excl, ques=ques, off=off)
    if i > 0 and shots[i] != shots[i - 1]:
        events.append((s["start"] - 0.18, "whoosh", 0.5))
    if excl and not off:
        events.append((s["start"] + 0.05, "boing", 0.45)); events.append((s["start"] + 0.05, "pop", 0.4))
    if off:
        events.append((s["start"], "thud", 0.9))
    if ques and not off:
        events.append((s["start"] + 0.1, "pop", 0.3))
events.append((0.05, "whoosh", 0.5))
events.append((0.55, "thud", 0.5))

mix = voice.copy()
for t, name, g in events:
    a = SFX[name] * g * 0.55
    s = int(max(0, t) * SR); e = min(len(mix), s + len(a))
    mix[s:e] += a[:e - s]
mix = np.clip(mix, -1, 1)
mix_path = Path(out_p).with_suffix(".mix.wav")
with wave.open(str(mix_path), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------- assets ----------
bg = Image.open(ASSETS / f"{ep['bg']}.png").convert("RGBA").resize((W, H))
for n in on_stage:  # flat style positions: characters a bit lower/bigger than the sketch layout
    pass
sprites = {n: load_char(n, chars[n]["height"]) for n in on_stage}
f_cap = ImageFont.truetype(FONT, 72)
f_tag = ImageFont.truetype(FONT, 40)
f_ban = ImageFont.truetype(FONT, 48)
f_icon = ImageFont.truetype(FONT, 190)
blinks = {n: [] for n in on_stage}
for n in on_stage:
    t = rnd.uniform(0.6, 2);
    while t < TOTAL:
        blinks[n].append(t); t += rnd.uniform(2.0, 4.0)


def ease_out_back(x):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def cur_line(t):
    return next((s for s in timeline if s["start"] - 0.05 <= t <= s["end"] + 0.12), None)


def shot_idx(t):
    idx = 0
    for i, s in enumerate(timeline):
        if t >= s["start"] - 0.2:
            idx = i
    return idx


def cam_for(shot):
    who, z = shot
    if who == "wide":
        return (W / 2, H * 0.52, z)
    c = chars[who]
    return (c["x"], c["bottom"] - c["height"] * 0.55, z)


proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-i", str(mix_path), "-c:v", "libx264", "-preset", "veryfast",
                         "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest",
                         "-movflags", "+faststart", out_p], stdin=subprocess.PIPE)
prev_cam = cam_for(shots[0])
for fi in range(NF):
    t = fi / FPS
    cur = cur_line(t)
    who = cur["who"] if cur else None
    scene = bg.copy()
    # characters
    for k, n in enumerate(on_stage):
        c = chars[n]
        talking = who == n
        loud = rms[fi] > thr
        mo = 1 if talking and loud and fi % 4 != 3 else 0
        ec = 1 if any(b <= t < b + 0.12 for b in blinks[n]) else 0
        im = sprites[n][(mo, ec, 0)]
        sx = sy = 1.0
        dx = dy = 0.0
        # entrance: slide in from the side with overshoot
        enter = ease_out_back(min(1.0, t / 0.55)) if t < 0.55 else 1.0
        side = -1 if c["x"] < W / 2 else 1
        dx += (1 - enter) * side * 700
        if talking:
            sy *= 1 + 0.05 * abs(math.sin(t * 10)); sx *= 1 - 0.025 * abs(math.sin(t * 10))
            dy -= 8 * abs(math.sin(t * 10))
            dx += -side * 18  # lean toward the other
        else:
            sy *= 1 + 0.012 * math.sin(t * 2.4 + k)
        if cur:
            lt = t - cur["start"]
            if cur["excl"] and talking and 0 <= lt < 0.45:  # hop with squash on landing
                ph = lt / 0.45
                dy -= 150 * math.sin(math.pi * ph)
                if ph > 0.85:
                    sy *= 0.85; sx *= 1.12
            if cur["off"] and 0 <= lt < 0.6:  # everyone jumps at the shout
                dy -= 110 * math.sin(math.pi * min(1, lt / 0.4)) * (1 if lt < 0.4 else 0)
                sx *= 1.05
            if cur["ques"] and not talking and 0.15 <= lt < 0.6:  # double take
                dx += 14 * math.sin((lt - 0.15) * 40) * (0.6 - lt)
        if sx != 1 or sy != 1:
            im = im.resize((max(1, int(im.width * sx)), max(1, int(im.height * sy))), Image.BILINEAR)
        x = int(c["x"] - im.width / 2 + dx)
        y = int(c["bottom"] - im.height + dy)
        sh = Image.new("RGBA", (int(im.width * 0.8), 44), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([0, 0, sh.width, 44], fill=(0, 0, 0, 80 if dy > -40 else 40))
        scene.alpha_composite(sh, (int(c["x"] + dx - sh.width / 2), c["bottom"] - 24))
        scene.alpha_composite(im, (x, y))
        # pop-up icons above the head
        if cur and talking and (cur["excl"] or cur["ques"]):
            lt = t - cur["start"]
            if 0 <= lt < 1.1:
                s_ = ease_out_back(min(1, lt / 0.25))
                icon = "!" if cur["excl"] else "?"
                ic = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
                ImageDraw.Draw(ic).text((130, 130), icon, font=f_icon, fill=(255, 210, 63), anchor="mm",
                                        stroke_width=10, stroke_fill=INK)
                ic = ic.resize((max(1, int(260 * s_)), max(1, int(260 * s_))))
                ang = 12 * math.sin(lt * 14)
                ic = ic.rotate(ang, expand=True)
                scene.alpha_composite(ic, (int(c["x"] + side * -120 - ic.width / 2), int(y - ic.height * 0.7)))
        if cur and cur["off"]:
            lt = t - cur["start"]
            if 0 <= lt < 1.4:
                ic = Image.new("RGBA", (300, 260), (0, 0, 0, 0))
                ImageDraw.Draw(ic).text((150, 130), "!!", font=f_icon, fill=(255, 93, 115), anchor="mm",
                                        stroke_width=10, stroke_fill=INK)
                scene.alpha_composite(ic, (int(c["x"] - 150), int(y - 240)))
    # camera: whip zoom between shots, slow push, shake on the shout
    i = shot_idx(t)
    target = cam_for(shots[i])
    st = timeline[i]["start"] - 0.2
    k = ease((t - st) / 0.28) if i > 0 else 1.0
    if k < 1 and i > 0:
        a = cam_for(shots[i - 1])
        cx, cy, z = (a[j] + (target[j] - a[j]) * k for j in range(3))
    else:
        cx, cy, z = target
    z *= 1 + 0.04 * ease((t - st) / 3.0)  # slow push-in
    if cur and cur["excl"] and 0 <= t - cur["start"] < 0.25:
        z *= 1 + 0.08 * math.sin(math.pi * (t - cur["start"]) / 0.25)
    shx = shy = 0
    if cur and cur["off"] and t - cur["start"] < 1.2:
        amp = 26 * (1 - (t - cur["start"]) / 1.2)
        shx, shy = rnd.uniform(-amp, amp), rnd.uniform(-amp, amp)
    z = max(1.0, z)
    cw, ch = W / z, H / z
    x0 = min(max(cx - cw / 2 + shx, 0), W - cw); y0 = min(max(cy - ch / 2 + shy, 0), H - ch)
    frame = scene.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
    # speed lines during the whip
    d = ImageDraw.Draw(frame, "RGBA")
    if 0 < k < 1:
        for _ in range(14):
            yy = rnd.randint(0, H); ln = rnd.randint(200, 600); xx = rnd.randint(-200, W)
            d.line([(xx, yy), (xx + ln, yy)], fill=(255, 255, 255, 120), width=rnd.randint(3, 8))
    # banner + word-by-word caption
    fb = f_ban
    while d.textlength(ep["banner"], font=fb) > 900:
        fb = ImageFont.truetype(FONT, fb.size - 2)
    bw = d.textlength(ep["banner"], font=fb)
    d.rounded_rectangle([(W - bw) / 2 - 28, 150, (W + bw) / 2 + 28, 234], radius=26, fill=(20, 18, 35, 215))
    d.text((W / 2, 192), ep["banner"], font=fb, fill=(255, 210, 63), anchor="mm")
    if cur:
        c = chars[cur["who"]]
        words = cur["text"].split()
        prog = (t - cur["start"]) / max(0.3, cur["end"] - cur["start"])
        shown = words[:max(1, min(len(words), int(prog * len(words) * 1.15) + 1))]
        lines, line = [], ""
        for wd in words:
            tt = f"{line} {wd}".strip()
            if d.textlength(tt, font=f_cap) > 920 and line:
                lines.append(line); line = wd
            else:
                line = tt
        lines.append(line)
        y0c = 1500
        tag = c["label"]; tw = d.textlength(tag, font=f_tag)
        col = tuple(int(c["color"][j:j + 2], 16) for j in (1, 3, 5))
        d.rounded_rectangle([60, y0c - 74, 60 + tw + 40, y0c - 14], radius=18, fill=col + (255,), outline=INK, width=5)
        d.text((80, y0c - 44), tag, font=f_tag, fill=INK, anchor="lm")
        cnt = 0
        for li, ln in enumerate(lines[:4]):
            ws = ln.split()
            full_w = d.textlength(ln, font=f_cap)
            xx = W / 2 - full_w / 2
            for wd in ws:
                cnt += 1
                if cnt <= len(shown):
                    fill = (255, 210, 63) if cnt == len(shown) else (255, 255, 255)
                    d.text((xx, y0c + 40 + li * 88), wd, font=f_cap, fill=fill, anchor="lm", stroke_width=9, stroke_fill=INK)
                xx += d.textlength(wd + " ", font=f_cap)
    proc.stdin.write(frame.convert("RGB").tobytes())
proc.stdin.close(); proc.wait()
print("ok", out_p, f"{TOTAL:.1f}s")

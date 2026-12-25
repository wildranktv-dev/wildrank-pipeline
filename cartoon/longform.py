#!/usr/bin/env python3
"""Geladeira da Vó long video (16:9) from an arc: vertical chapters + NEW scenes over a drawn 1920x1080 set.

Owner, 13/12/2026 + 21/12/2026: weekly long videos are NOT a plain collage. Each chapter plays centred inside a frame
on a drawn kitchen wall (the arc's list pinned on the left with the current chapter circled, the window with the
pisca-pisca on the right, the Christmas table along the bottom), each chapter opens with a drawn title card
"PARTE N" (the chapter's star drawn on it), the Shorts' own end cards are cut, and the new scenes (opening, bridges,
extra ending) are rendered by episode2d.yml like any episode and placed in the same frame.

    python cartoon/longform.py build  <manifest.json> <clips_dir> <out_dir>   # -> <slug>.mp4, _chapters.txt, _grid.jpg
    python cartoon/longform.py thumbs <manifest.json> <out_dir>                # -> <slug>_thumb_a/b/c.jpg (1280x720)

clips_dir holds <release>_2d.mp4 and <release>_timeline.json for every "scene" segment of the manifest.
"""
import json
import math
import random
import subprocess
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import render2d as R  # noqa: E402  (registers the whole approved cast in R.E.FN / R.MOODS)
import design_b as D  # noqa: E402
import music2d as MU  # noqa: E402

E = R.E
W, H, FPS, SR = 1920, 1080, 24, 48000
VX, VW = 656, 608                      # where the vertical chapter sits (608x1080 = 720x1280 scaled)
RED, GREEN, GOLD, CREAM = (0.78, 0.16, 0.13), (0.15, 0.45, 0.25), (0.96, 0.78, 0.22), (0.99, 0.97, 0.92)
ROOT = Path(__file__).resolve().parent.parent


def sh(cmd):
    subprocess.run(cmd, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).decode())


def font(c, size, face="Comic Relief", bold=True):
    c.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def text(c, s, x, y, size, color, face="Comic Relief", center=True, outline=0.0, ocol=D.INK):
    font(c, size, face)
    e = c.text_extents(s)
    if center:
        x -= e[4] / 2 + e[0]
    c.move_to(x, y); c.text_path(s)
    if outline:
        c.set_source_rgb(*ocol); c.set_line_width(outline); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*color); c.fill()
    return e[4]


def draw_char(c, who, x, yb, size, mood, seed=5):
    """A cast member at its own drawn expression for a universal mood (same drawings as the episodes)."""
    D.floor_shadow(c, x, yb, 120 * size)
    E.FN[who](c, x, yb, size, R.expr(who, mood), seed)


# ---------------------------------------------------------------- the set: kitchen wall, list, window, table
def garland(c, y, x0, x1, phase, seed):
    pts = [(x0 + (x1 - x0) * k / 40, y + 26 * math.sin(math.pi * (k % 10) / 10)) for k in range(41)]
    D.line(c, pts, 3, seed, (0.2, 0.28, 0.2), 0.6)
    cols = [RED, GOLD, (0.2, 0.5, 0.85), (0.25, 0.65, 0.3)]
    for k in range(1, 40, 2):
        x, yy = pts[k]
        on = (k // 2 + phase) % 2 == 0
        col = cols[(k // 2) % 4]
        if on:
            g = cairo.RadialGradient(x, yy + 14, 0, x, yy + 14, 34)
            g.add_color_stop_rgba(0, *col, 0.55); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.arc(x, yy + 14, 34, 0, 7); c.fill()
        f = col if on else tuple(0.55 + 0.25 * v for v in col)
        D.shape(c, D.ell(x, yy + 14, 8, 12, 14), f, 2.2, seed + k)


def table(c, x0, x1, seed):
    top = [(x0 - 20, 905), (x1 + 20, 905), (x1 + 20, 1090), (x0 - 20, 1090)]
    D.shape(c, top, (0.95, 0.93, 0.88), 4, seed)
    for k in range(int((x1 - x0) / 46) + 2):  # checked cloth
        xx = x0 + k * 46
        D.line(c, [(xx, 908), (xx - 10, 1080)], 4, seed + k, (0.82, 0.36, 0.32), 0.3)
    for yy in (950, 1010, 1060):
        D.line(c, [(x0, yy), (x1, yy)], 4, seed + 3, (0.82, 0.36, 0.32), 0.3)
    D.line(c, [(x0 - 20, 905), (x1 + 20, 905)], 6, seed + 9)


def plate(c, x, y, s, seed, food=None):
    D.shape(c, D.ell(x, y, 92 * s, 26 * s, 28), (0.98, 0.98, 0.97), 3, seed)
    D.line(c, D.ell(x, y, 66 * s, 17 * s, 24), 1.6, seed + 1, (0.6, 0.6, 0.65), 0.3, closed=True)
    if food == "farofa":
        D.shape(c, D.smooth([(x - 50 * s, y), (x - 30 * s, y - 34 * s), (x + 30 * s, y - 36 * s), (x + 52 * s, y)], 4), (0.88, 0.72, 0.42), 2.5, seed + 2)
        r = random.Random(seed)
        for _ in range(14):
            c.set_source_rgb(0.5, 0.33, 0.2); c.arc(x + r.uniform(-34, 34) * s, y - r.uniform(4, 26) * s, 3 * s, 0, 7); c.fill()
    if food == "rabanada":
        for k in range(3):
            D.shape(c, [(x - 52 * s + k * 34 * s, y - 6 * s), (x - 30 * s + k * 34 * s, y - 30 * s), (x - 4 * s + k * 34 * s, y - 22 * s),
                        (x - 20 * s + k * 34 * s, y + 2 * s)], (0.86, 0.6, 0.3), 2.5, seed + 3 + k)


def candle(c, x, y, seed, lit=True):
    D.shape(c, [(x - 13, y), (x + 13, y), (x + 13, y - 90), (x - 13, y - 90)], (0.97, 0.95, 0.88), 3, seed)
    D.shape(c, D.ell(x, y, 34, 10, 16), (0.3, 0.55, 0.32), 3, seed + 1)
    if lit:
        g = cairo.RadialGradient(x, y - 110, 0, x, y - 110, 60)
        g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.5); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
        c.set_source(g); c.arc(x, y - 110, 60, 0, 7); c.fill()
        D.shape(c, D.smooth([(x, y - 132), (x + 9, y - 104), (x, y - 94), (x - 9, y - 104)], 4), (1, 0.75, 0.25), 2, seed + 2)


def wall(c, seed):
    D.paper(c, W, H)
    c.set_source_rgba(0.83, 0.9, 0.84, 0.55); c.rectangle(0, 0, W, 900); c.fill()   # light green kitchen wall
    for yy in range(560, 900, 68):                                                     # tile band under the window line
        D.line(c, [(0, yy), (W, yy)], 1.4, seed + yy, (0.5, 0.6, 0.55), 0.4)
        for xx in range((yy // 68 % 2) * 34, W, 68):
            D.line(c, [(xx, yy), (xx, yy + 68)], 1.2, seed + xx, (0.5, 0.6, 0.55), 0.4)
    D.graphite(c, [(0, 0), (W, 0), (W, 900), (0, 900)], seed + 2, dark=0.18, side=(0, 1), dense=0.25)


def chapter_list(c, man, cur, seed):
    """The vó's list pinned on the wall: every chapter, the done ones ticked, the current one circled."""
    x0, y0, x1, y1 = 70, 96, 590, 860
    D.shape(c, [(x0, y0), (x1, y0 + 8), (x1 - 6, y1), (x0 + 8, y1 - 6)], CREAM, 4, seed)
    for k in range(15):
        D.line(c, [(x0 + 20, 214 + k * 44), (x1 - 24, 214 + k * 44 + 4)], 1.2, seed + k, (0.6, 0.7, 0.85), 0.3)
    for tx, rot in ((x0 + 150, -0.15), (x1 - 150, 0.2)):
        c.save(); c.translate(tx, y0 + 4); c.rotate(rot)
        c.set_source_rgba(0.95, 0.9, 0.6, 0.85); c.rectangle(-50, -15, 100, 30); c.fill(); c.restore()
    text(c, man.get("list_title", "A CEIA DA VÓ"), (x0 + x1) / 2, y0 + 78, 50, RED, "Luckiest Guy")
    parts = man["parts"]
    step = min(48, (y1 - 200 - y0) / max(1, len(parts)))
    for k, p in enumerate(parts):
        yy = y0 + 150 + k * step
        n = p["part"]
        done = cur is not None and n < cur
        col = D.INK if (cur is None or n >= cur) else (0.45, 0.42, 0.4)
        label = f'{n}. {p["name"]}'
        font(c, 30)
        while c.text_extents(label)[4] > x1 - x0 - 110 and len(label) > 6:
            label = label[:-2]
        w = text(c, label, x0 + 54, yy, 30, col, center=False)
        if done:
            D.line(c, [(x0 + 22, yy - 12), (x0 + 32, yy - 2), (x0 + 46, yy - 26)], 4, seed + k, GREEN)
        if cur == n:
            pts = D.ell(x0 + 54 + w / 2, yy - 10, w / 2 + 26, 26, 40, 0.3, 0.3 + 2 * math.pi * 1.05)
            D.line(c, pts, 5, seed + 40 + k, RED, 1.0)


def window(c, seed, day=24):
    x0, y0, x1, y1 = 1340, 150, 1840, 540
    D.shape(c, [(x0 - 18, y0 - 18), (x1 + 18, y0 - 18), (x1 + 18, y1 + 18), (x0 - 18, y1 + 18)], (0.94, 0.93, 0.9), 4, seed)
    D.shape(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.12, 0.16, 0.32), 4, seed + 1)
    r = random.Random(seed)
    for _ in range(40):
        x, y = r.uniform(x0 + 10, x1 - 10), r.uniform(y0 + 10, y1 - 60)
        c.set_source_rgba(1, 0.95, 0.7, r.uniform(0.4, 0.9)); c.arc(x, y, r.uniform(1.5, 3.5), 0, 7); c.fill()
    D.shape(c, D.ell(x1 - 90, y0 + 80, 40, 40, 30), (0.98, 0.95, 0.8), 2.5, seed + 2)
    D.shape(c, D.smooth([(x0, y1), (x0 + 120, y1 - 70), (x0 + 260, y1 - 40), (x0 + 400, y1 - 80), (x1, y1 - 30), (x1, y1)], 6, True),
            (0.9, 0.93, 0.97), 3, seed + 3)  # roofs with snow-white moonlight (no real snow: Brazilian summer, just light)
    D.line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 6, seed + 4)
    D.line(c, [(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 6, seed + 5)
    # the calendar under the window: 24 DEZ
    cx, cy = 1590, 640
    D.shape(c, [(cx - 90, cy - 10), (cx + 90, cy - 4), (cx + 86, cy + 170), (cx - 86, cy + 166)], CREAM, 3.5, seed + 6)
    D.shape(c, [(cx - 90, cy - 10), (cx + 90, cy - 4), (cx + 90, cy + 40), (cx - 90, cy + 36)], RED, 3.5, seed + 7)
    text(c, "DEZEMBRO", cx, cy + 28, 26, CREAM)
    text(c, str(day), cx, cy + 132, 84, D.INK, "Luckiest Guy")
    D.line(c, D.ell(cx, cy + 102, 70, 52, 30, 0.2, 0.2 + 2 * math.pi), 4, seed + 8, RED, 1.0, closed=False)


def frame_border(c, seed):
    """Wooden frame around the chapter (the vertical video covers the inside)."""
    for x in (VX - 22, VX + VW + 4):
        D.shape(c, [(x, -10), (x + 18, -10), (x + 18, H + 10), (x, H + 10)], (0.55, 0.37, 0.24), 3.5, seed + x)
        D.graphite(c, [(x, 0), (x + 18, 0), (x + 18, H), (x, H)], seed + x + 1, dark=0.5, side=(1, 0), dense=0.4)


def set_frame(man, cur, phase, seed=11, day=None):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(S)
    wall(c, seed)
    chapter_list(c, man, cur, seed + 20)
    window(c, seed + 40, day if day is not None else man.get("day", 24))
    garland(c, 18, 0, W, phase, seed + 60)
    table(c, 0, W, seed + 80)
    plate(c, 210, 975, 1.1, seed + 90, "farofa"); candle(c, 470, 1010, seed + 95)
    plate(c, 1440, 975, 1.1, seed + 100, "rabanada"); candle(c, 1760, 1010, seed + 105)
    frame_border(c, seed + 120)
    c.set_source_rgb(0, 0, 0); c.rectangle(VX, 0, VW, H); c.fill()
    return S


# ---------------------------------------------------------------- title cards
def card_frame(man, seg, u, seed=7):
    """Full-screen chapter card: PARTE N, the chapter name, the chapter's star drawn at its side. u = 0..1."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(S)
    D.paper(c, W, H)
    c.set_source_rgba(0.83, 0.9, 0.84, 0.45); c.paint()
    garland(c, 18, 0, W, int(u * 6) % 2, seed + 60)
    pop = 1 + 0.12 * math.exp(-u * 9) * math.cos(u * 30)
    c.save(); c.translate(W * 0.43, H * 0.5); c.scale(pop, pop); c.rotate(-0.03); c.translate(-W * 0.43, -H * 0.5)
    D.shape(c, [(250, 250), (1390, 262), (1380, 820), (262, 806)], CREAM, 5, seed)
    D.graphite(c, [(250, 250), (1390, 262), (1380, 820), (262, 806)], seed + 1, dark=0.15, side=(1, 1), dense=0.3)
    big = seg.get("big") or f'PARTE {seg["part"]}'
    text(c, big, 820, 500, 150, RED, "Luckiest Guy", outline=10, ocol=D.INK)
    name = seg.get("name", "")
    size = 74
    font(c, size)
    while c.text_extents(name)[4] > 1040 and size > 40:
        size -= 4; font(c, size)
    text(c, name, 820, 640, size, D.INK)
    if seg.get("note"):
        text(c, seg["note"], 820, 730, 40, GREEN)
    c.restore()
    if seg.get("star"):
        bob = 18 * math.sin(u * math.pi * 2)
        yb = 950 + 80 * math.exp(-u * 6) + bob * 0.3
        draw_char(c, seg["star"], 1630, yb, seg.get("star_size", 0.95), seg.get("mood", "happy"), seed + 3)
    return S


def card_audio(path, secs, kind="open"):
    n = int(secs * SR)
    out = np.zeros(n, np.float32)
    notes = ("C", "E", "G") if kind == "open" else ("G", "E", "C")
    t = 0.12
    for k, nn in enumerate(notes):
        s = MU.pluck(MU.NOTE[nn] * 2, 0.9, 1.2)
        i = int((t + 0.13 * k) * SR)
        out[i:i + len(s)] += s[: n - i] * 0.45
    tt = np.arange(n) / SR  # soft held chord under the whole card, so the sound never drops out
    env = np.minimum(1, tt / 0.25) * np.minimum(1, (secs - tt) / 0.35)
    for nn in ("C", "E", "G"):
        f0 = MU.NOTE[nn]
        out += (0.035 * env * (np.sin(2 * np.pi * f0 * tt) + 0.3 * np.sin(4 * np.pi * f0 * tt)) * (1 + 0.15 * np.sin(2 * np.pi * 3 * tt))).astype(np.float32)
    if secs > 4:  # long end card: a second strum halfway
        for k, nn in enumerate(("C", "E", "G", "C")):
            s2 = MU.pluck(MU.NOTE[nn] * (4 if k == 3 else 2), 1.2, 1.1)
            i = int((secs / 2 + 0.12 * k) * SR)
            out[i:i + len(s2)] += s2[: max(0, n - i)] * 0.35
    L = int(0.3 * SR); tt = np.arange(L) / SR  # soft whoosh at the start
    out[:L] += (np.random.default_rng(3).normal(0, 1, L) * np.exp(-((tt - 0.12) / 0.07) ** 2) * 0.08).astype(np.float32)
    out = np.clip(out, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "160k", "-ar", str(SR), "-ac", "2"]


def render_card(man, seg, out, tmp):
    secs = seg.get("secs", 2.6)
    wav = tmp / (out.stem + ".wav")
    card_audio(wav, secs, seg.get("sound", "open"))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", str(wav), *ENC, "-shortest", str(out)], stdin=subprocess.PIPE)
    for f in range(int(secs * FPS)):
        S = card_frame(man, seg, f / (secs * FPS))
        p.stdin.write(bytes(S.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode:
        raise SystemExit(f"card encode failed: {out}")


def cut_point(seg, clip, tl_path):
    """End of the clip without the Short's own end card ("CONTINUA...", "AMANHÃ: ...", the list card)."""
    full = dur(clip)
    if seg.get("keep_end"):
        return full
    ep = json.loads((ROOT / seg["ep"]).read_text())
    tl = json.loads(Path(tl_path).read_text())
    end = max(it.get("end", 0) for it in tl)
    star = ep.get("star") in ep.get("cast", {}) or ep.get("star") in ep.get("characters", {})
    if ep.get("card") or ep.get("ending") == "gancho":
        cut = end + (1.5 if star else 0.4)
    else:
        cut = end + seg.get("tail", 2.4)
    return min(full, cut)


def render_scene(man, seg, cur, clips, out, tmp):
    clip = clips / f'{seg["release"]}_2d.mp4'
    T = cut_point(seg, clip, clips / f'{seg["release"]}_timeline.json')
    day = seg.get("day", man.get("day", 24))  # the calendar under the window follows the story's day
    bg = tmp / f"bg_{cur}_{day}"
    bg.mkdir(exist_ok=True)
    for ph in (0, 1):
        f = bg / f"{ph}.png"
        if not f.exists():
            set_frame(man, cur, ph, day=day).write_to_png(str(f))
    fo = max(0.0, T - 0.18)
    sh(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-framerate", "1.25", "-i", str(bg / "%d.png"), "-i", str(clip),
        "-filter_complex",
        f"[0:v]fps={FPS},format=yuv420p[bg];[1:v]scale={VW}:{H}:flags=lanczos,setsar=1[v];[bg][v]overlay={VX}:0:shortest=1[o];"
        f"[1:a]aresample={SR},aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={fo:.3f}:d=0.18[a]",
        "-map", "[o]", "-map", "[a]", "-t", f"{T:.3f}", *ENC, str(out)])
    return T


def build(man_path, clips, out_dir):
    man = json.loads(Path(man_path).read_text())
    clips, out_dir = Path(clips), Path(out_dir)
    tmp = out_dir / "seg"; tmp.mkdir(parents=True, exist_ok=True)
    slug = man["slug"]
    cur, segs, chapters, t = None, [], [], 0.0
    for i, seg in enumerate(man["segments"]):
        out = tmp / f"{i:02d}.mp4"
        if seg["kind"] == "card":
            cur = seg.get("part", cur)
            render_card(man, seg, out, tmp)
        else:
            render_scene(man, seg, seg.get("part", cur), clips, out, tmp)
        d = dur(out)
        if seg.get("chapter"):
            chapters.append((t, seg["chapter"]))
        print(f"{i:02d} {seg['kind']:5s} {seg.get('release', seg.get('name', '')):28s} {d:6.2f}s  at {t:7.2f}", flush=True)
        segs.append(out); t += d
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in segs))
    final = out_dir / f"{slug}.mp4"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(final)])
    total = dur(final)
    with open(out_dir / f"{slug}_chapters.txt", "w") as f:
        for s, name in chapters:
            f.write(f"{int(s // 60):02d}:{int(s % 60):02d} {name}\n")
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", str(final), "-vf", "fps=1/10,scale=320:-1,tile=8x9", "-frames:v", "1",
        str(out_dir / f"{slug}_grid.jpg")])
    print(f"TOTAL {total:.1f}s = {int(total // 60)}:{int(total % 60):02d}")
    print((out_dir / f"{slug}_chapters.txt").read_text())


# ---------------------------------------------------------------- thumbnails (MINIATURA EM TESTE: 3, one change each)
def thumb(v, out):
    """v: focus (vo|peru), text, mood. 1280x720: the vó + the Christmas table, one clear subject, high contrast."""
    TW, TH = 1280, 720
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, TW, TH)
    c = cairo.Context(S)
    g = cairo.RadialGradient(TW * 0.62, TH * 0.45, 40, TW * 0.62, TH * 0.45, 900)
    g.add_color_stop_rgb(0, 1.0, 0.86, 0.45); g.add_color_stop_rgb(1, 0.72, 0.12, 0.1)
    c.set_source(g); c.paint()
    garland(c, 8, 0, TW, 0, 61)
    def front_table():
        D.shape(c, [(-20, 580), (TW + 20, 580), (TW + 20, 740), (-20, 740)], (0.97, 0.95, 0.9), 5, 3)
        for k in range(30):
            D.line(c, [(k * 46, 582), (k * 46 - 12, 720)], 5, 4 + k, (0.82, 0.3, 0.28), 0.3)
        D.line(c, [(-20, 580), (TW + 20, 580)], 7, 8)
    if v.get("main"):                                                     # generic: one big subject, one small
        draw_char(c, v["main"], v.get("main_x", 900), v.get("main_y", 800), v.get("main_size", 1.0), v["mood"], 5)
        front_table()
        if v.get("side"):
            draw_char(c, v["side"], v.get("side_x", 1150), v.get("side_y", 660), v.get("side_size", 0.55), v.get("side_mood", "scared"), 9)
    elif v["focus"] == "vo":
        draw_char(c, "vo", 900, 800, 1.0, v["mood"], 5)                  # the vó big, behind the table
        front_table()
        draw_char(c, "peru", 1150, 660, 0.55, "scared", 9)               # the peru on the table, small
    else:
        draw_char(c, "vo", 1150, 860, 0.72, "happy", 5)
        front_table()
        draw_char(c, "peru", 870, 690, 1.0, v["mood"], 9)                # the peru in focus, on the table
    words = v["text"].split("\n")
    y = 200 if len(words) == 2 else 260
    for k, wline in enumerate(words):
        size = 118
        font(c, size, "Luckiest Guy")
        while c.text_extents(wline)[4] > 640 and size > 60:
            size -= 6; font(c, size, "Luckiest Guy")
        c.save(); c.translate(330, y + k * 135); c.rotate(-0.05)
        text(c, wline, 0, 0, size, (1, 0.97, 0.88) if k == 0 else GOLD, "Luckiest Guy", outline=14, ocol=D.INK)
        c.restore()
    tmp = Path(out).with_suffix(".png")
    S.write_to_png(str(tmp))
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp), "-q:v", "2", str(out)])
    tmp.unlink()


def thumbs(man_path, out_dir):
    man = json.loads(Path(man_path).read_text())
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    for k, v in man["thumbs"].items():
        thumb(v, out_dir / f'{man["slug"]}_thumb_{k}.jpg')
        print("thumb", k, v)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build(*sys.argv[2:5])
    elif sys.argv[1] == "thumbs":
        thumbs(*sys.argv[2:4])
    elif sys.argv[1] == "preview":  # one set frame + one card, for a quick look
        man = json.loads(Path(sys.argv[2]).read_text())
        set_frame(man, 3, 0).write_to_png(sys.argv[3] + "_set.png")
        card_frame(man, [s for s in man["segments"] if s["kind"] == "card"][2], 0.6).write_to_png(sys.argv[3] + "_card.png")

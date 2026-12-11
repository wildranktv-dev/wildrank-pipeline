#!/usr/bin/env python3
"""Geladeira da Vó in 2D cartoon (style B, owner 11/12/2026): bold outlines, flat bright colors, detailed sets,
characters that move (blink, lip-sync from the voice track, look at the speaker, hop, shiver, freeze), camera that
follows the speaker, ambient motion (fridge light, cold mist, fairy lights).

Usage: python cartoon/fridge2d.py <timeline.json> <mix.wav> <out.mp4> --episode <episode.json> [--fps 24] [--res 720x1280]
The timeline/mix come from cartoon/voices.py (same as the 3D pipeline). Characters are drawn by code so they look the
same in every episode; sets are drawn once per episode and reused.
"""
import argparse
import json
import math
import random
import subprocess
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

O = (0.08, 0.13, 0.22)          # outline ink
FONT = "Archivo Black"
SETW, SETH = 1000, 1600          # sets are larger than the frame so the camera can move


# ---------------------------------------------------------------- drawing helpers
def jitter_path(c, pts, amp, seed, closed=True):
    r = random.Random(seed)
    q = [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]
    c.move_to(*q[0])
    for p in q[1:]:
        c.line_to(*p)
    if closed:
        c.close_path()


def shape(c, pts, fill=None, lw=6.0, seed=1, amp=0.5, closed=True, color=O):
    if fill is not None:
        jitter_path(c, pts, amp * 0.5, seed, closed)
        if len(fill) == 4:
            c.set_source_rgba(*fill)
        else:
            c.set_source_rgb(*fill)
        c.fill()
    if lw:
        jitter_path(c, pts, amp, seed, closed)
        c.set_source_rgb(*color)
        c.set_line_width(lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()


def ell(cx, cy, rx, ry, n=64, a0=0, a1=2 * math.pi, rot=0.0):
    out = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return out


def egg(cx, cy, rx, ry, n=64):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        s = math.sin(a)
        k = 1 - 0.28 * max(0, -s)  # narrower top
        out.append((cx + rx * math.cos(a) * k, cy + ry * s))
    return out


def rrect(x, y, w, h, r, n=8):
    out = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def curve(c, pts, lw, seed=0, amp=0.3, color=O):
    shape(c, pts, None, lw, seed, amp, closed=False, color=color)


def bezier_pts(p0, p1, p2, n=12):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def text(c, s, x, y, size, color, stroke=None, center=True, font=FONT):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    if center:
        x -= e[4] / 2 + e[0]
    if stroke:
        c.move_to(x, y); c.text_path(s)
        c.set_source_rgb(*stroke[0]); c.set_line_width(stroke[1]); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.move_to(x, y); c.set_source_rgb(*color); c.show_text(s)
    return e[4]


def wrap(c, s, size, maxw, font=FONT):
    c.select_font_face(font); c.set_font_size(size)
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    return out + [cur]


# ---------------------------------------------------------------- sets (drawn once)
def set_fridge():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SETW, SETH)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, SETH)
    g.add_color_stop_rgb(0, 0.80, 0.94, 0.99); g.add_color_stop_rgb(1, 0.62, 0.84, 0.95)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.45)  # back wall ribs
    for i in range(9):
        c.rectangle(70 + i * 102, 120, 34, 1400); c.fill()
    r = random.Random(4)  # frost speckles
    for _ in range(900):
        x, y = r.uniform(0, SETW), r.uniform(0, SETH)
        if min(x, SETW - x, y, SETH - y) < r.uniform(30, 150):
            c.set_source_rgba(1, 1, 1, r.uniform(0.3, 0.8)); c.arc(x, y, r.uniform(1, 4), 0, 7); c.fill()
    # side walls
    shape(c, [(0, 0), (60, 90), (60, 1500), (0, 1600)], (0.70, 0.88, 0.97), 6, 2)
    shape(c, [(SETW, 0), (SETW - 60, 90), (SETW - 60, 1500), (SETW, 1600)], (0.70, 0.88, 0.97), 6, 3)
    # lamp
    shape(c, rrect(440, 70, 120, 46, 20), (1, 0.98, 0.85), 6, 5)

    def shelf(y):
        shape(c, [(40, y), (SETW - 40, y), (SETW - 30, y + 26), (30, y + 26)], (0.88, 0.97, 1.0, 0.95), 6, 7)
        c.set_source_rgba(1, 1, 1, 0.8); c.rectangle(80, y + 5, SETW - 160, 5); c.fill()

    # ---- top shelf props (y 470)
    shelf(470)
    # jam jar with checkered lid and bow
    shape(c, rrect(90, 330, 120, 140, 22), (0.78, 0.15, 0.25), 6, 11)
    shape(c, rrect(84, 312, 132, 34, 10), (1, 1, 1), 6, 12)
    for i in range(6):
        c.set_source_rgb(0.85, 0.2, 0.25); c.rectangle(88 + i * 22, 314 + (i % 2) * 14, 11, 14); c.fill()
    shape(c, rrect(110, 380, 80, 50, 8), (1, 0.97, 0.88), 4, 13)
    curve(c, [(125, 398), (175, 398)], 4, 14); curve(c, [(125, 412), (165, 412)], 4, 15)
    shape(c, ell(150, 306, 22, 12), (0.1, 0.6, 0.3), 5, 16)  # bow
    shape(c, ell(128, 300, 16, 10, rot=-0.5), (0.1, 0.6, 0.3), 5, 17)
    shape(c, ell(172, 300, 16, 10, rot=0.5), (0.1, 0.6, 0.3), 5, 18)
    # cheese wedge
    shape(c, [(250, 470), (390, 470), (390, 400), (250, 440)], (1, 0.84, 0.3), 6, 21)
    for cx, cy, rr in ((300, 450, 9), (350, 430, 12), (370, 455, 7)):
        shape(c, ell(cx, cy, rr, rr * 0.8), (0.95, 0.72, 0.2), 4, cx)
    # leftovers with foil
    shape(c, rrect(430, 380, 190, 90, 14), (0.75, 0.78, 0.82), 6, 31)
    for i in range(5):
        curve(c, [(445 + i * 36, 392), (462 + i * 36, 410), (448 + i * 36, 430)], 3, 32 + i, color=(0.55, 0.58, 0.62))
    # milk carton (no brand)
    shape(c, [(660, 470), (660, 300), (700, 260), (760, 260), (800, 300), (800, 470)], (1, 1, 1), 6, 41)
    shape(c, [(660, 360), (800, 360), (800, 420), (660, 420)], (0.25, 0.55, 0.95), 5, 42)
    shape(c, ell(730, 390, 18, 18), (1, 1, 1), 4, 43)
    # yogurt cups
    for i, col in enumerate(((1, 0.6, 0.75), (0.75, 0.6, 1))):
        x = 830 + i * 64
        shape(c, [(x, 470), (x + 8, 400), (x + 52, 400), (x + 60, 470)], col, 5, 50 + i)
        shape(c, ell(x + 30, 400, 24, 7), (0.9, 0.9, 0.95), 4, 52 + i)
    # ---- middle shelf (cast stands here; y 1050)
    shelf(1050)
    # background items behind the cast (smaller, softer)
    shape(c, rrect(70, 900, 110, 150, 16), (1, 0.93, 0.7), 5, 61)        # pote de margarina
    shape(c, rrect(64, 886, 122, 26, 10), (1, 0.85, 0.2), 5, 62)
    shape(c, rrect(830, 860, 90, 190, 30), (0.45, 0.25, 0.15), 5, 63)    # coffee/achocolatado jar, unbranded
    shape(c, rrect(838, 846, 74, 26, 8), (0.95, 0.85, 0.6), 5, 64)
    # ---- crisper drawer (bottom)
    shape(c, rrect(70, 1200, 860, 320, 30), (0.85, 0.96, 1.0, 0.75), 6, 71)
    for i, (cx, col) in enumerate(((210, (0.35, 0.75, 0.3)), (360, (1, 0.55, 0.15)), (520, (0.35, 0.75, 0.3)),
                                   (680, (0.9, 0.2, 0.2)), (820, (1, 0.55, 0.15)))):
        if col == (1, 0.55, 0.15):  # carrots
            shape(c, [(cx - 40, 1290), (cx + 40, 1300), (cx + 4, 1440)], col, 5, 80 + i)
            curve(c, [(cx, 1292), (cx - 10, 1260)], 5, 90 + i, color=(0.2, 0.6, 0.25))
        else:
            shape(c, ell(cx, 1350, 70, 60), col, 5, 80 + i)
            curve(c, [(cx - 30, 1340), (cx, 1320), (cx + 30, 1345)], 4, 95 + i)
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(70, 1200, 860, 320); c.fill()
    shape(c, rrect(380, 1215, 240, 34, 16), (0.95, 1, 1), 5, 99)  # drawer handle
    return s


def set_kitchen():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SETW, SETH)
    c = cairo.Context(s)
    c.set_source_rgb(0.98, 0.93, 0.80); c.paint()
    # azulejos (blue tiles, typical Brazilian kitchen)
    for y in range(900, SETH, 70):
        for x in range(0, SETW, 70):
            c.set_source_rgb(0.86, 0.93, 0.98); c.rectangle(x + 2, y + 2, 66, 66); c.fill()
            c.set_source_rgb(0.35, 0.55, 0.85); c.arc(x + 35, y + 35, 9, 0, 7); c.fill()
    # window with night sky
    shape(c, rrect(60, 150, 300, 380, 14), (0.12, 0.16, 0.38), 8, 3)
    r = random.Random(9)
    for _ in range(30):
        c.set_source_rgb(1, 1, 0.85); c.arc(r.uniform(80, 340), r.uniform(170, 510), r.uniform(1.5, 3.5), 0, 7); c.fill()
    shape(c, ell(290, 230, 34, 34), (1, 0.97, 0.8), 5, 4)
    curve(c, [(210, 150), (210, 530)], 8, 5); curve(c, [(60, 340), (360, 340)], 8, 6)
    # calendar (December)
    shape(c, rrect(90, 600, 170, 200, 10), (1, 1, 1), 6, 7)
    shape(c, rrect(90, 600, 170, 52, 10), (0.85, 0.15, 0.2), 6, 8)
    text(c, "DEZ", 175, 640, 30, (1, 1, 1))
    for i in range(20):
        c.set_source_rgb(0.75, 0.75, 0.78); c.rectangle(104 + (i % 5) * 30, 666 + (i // 5) * 30, 18, 14); c.fill()
    shape(c, ell(104 + 4 * 30 + 9, 666 + 3 * 30 + 7, 16, 13), None, 4, 9, color=(0.85, 0.15, 0.2))
    # counter with filtro de barro
    shape(c, [(0, 1250), (420, 1250), (420, 1300), (0, 1300)], (0.55, 0.35, 0.22), 7, 10)
    shape(c, [(0, 1300), (410, 1300), (410, 1600), (0, 1600)], (0.92, 0.88, 0.78), 7, 11)
    shape(c, rrect(140, 1000, 150, 130, 50), (0.78, 0.45, 0.3), 6, 12)
    shape(c, rrect(150, 1110, 130, 140, 40), (0.78, 0.45, 0.3), 6, 13)
    shape(c, rrect(186, 980, 58, 30, 10), (0.7, 0.38, 0.25), 5, 14)
    curve(c, [(150, 1180), (120, 1180), (120, 1200)], 6, 15)
    # the fridge (retro, cream) on the right
    shape(c, rrect(470, 120, 480, 1420, 70), (0.98, 0.96, 0.9), 9, 20)
    curve(c, [(470, 520), (950, 520)], 7, 21)
    shape(c, rrect(500, 560, 26, 220, 13), (0.8, 0.82, 0.85), 6, 22)   # handle
    # magnets: fruit shapes (no brands)
    shape(c, ell(620, 220, 34, 34), (1, 0.55, 0.15), 5, 30)
    shape(c, ell(860, 300, 30, 40), (0.9, 0.2, 0.25), 5, 31)
    curve(c, [(860, 260), (870, 245)], 5, 32, color=(0.2, 0.6, 0.25))
    shape(c, egg(760, 410, 28, 36), (1, 0.98, 0.92), 5, 33)
    # child's drawing held by a magnet
    shape(c, [(820, 600), (930, 610), (925, 760), (812, 750)], (1, 1, 1), 5, 34)
    shape(c, ell(870, 680, 30, 30), (1, 0.85, 0.2), 4, 35)
    for k in range(8):
        a = k * math.pi / 4
        curve(c, [(870 + 36 * math.cos(a), 680 + 36 * math.sin(a)), (870 + 48 * math.cos(a), 680 + 48 * math.sin(a))], 3, 36 + k)
    # the list (gancho): taped paper
    shape(c, [(590, 820), (800, 810), (810, 1130), (600, 1140)], (1, 1, 0.96), 6, 50)
    shape(c, [(660, 800), (730, 796), (732, 830), (662, 834)], (0.95, 0.9, 0.6, 0.85), 3, 51)
    text(c, "CEIA", 700, 880, 40, (0.85, 0.15, 0.2))
    c.set_source_rgb(0.1, 0.12, 0.2)
    text(c, "1.", 630, 950, 30, O, center=False)
    for i in range(3):
        curve(c, [(630, 1000 + i * 40), (780, 995 + i * 40)], 3, 60 + i, color=(0.6, 0.62, 0.7))
    # ink blot over name #1 (the hook)
    shape(c, ell(720, 940, 60, 22, rot=-0.08), (0.12, 0.14, 0.3), 3, 70)
    return s


# ---------------------------------------------------------------- characters
PAL = {
    "pote": {"body": (0.99, 0.97, 0.9), "lid": (1.0, 0.36, 0.42)},
    "ovo": {"body": (1, 0.98, 0.92)},
    "limao": {"body": (0.80, 0.93, 0.22)},
    "tomate": {"body": (0.95, 0.25, 0.22), "leaf": (0.2, 0.65, 0.3)},
    "garrafa": {"body": (0.55, 0.85, 0.55, 0.85), "liquid": (0.45, 0.18, 0.1), "label": (0.95, 0.3, 0.2)},
}
SIZE = {"pote": (190, 200), "ovo": (90, 130), "limao": (120, 100), "tomate": (120, 112), "garrafa": (86, 250)}


def face(c, cx, cy, sc, st, seed):
    """Eyes, brows, mouth. st: dict with look, blink, mouth (0..1), mood, eyes_big."""
    er = 26 * sc * st.get("eyes_big", 1.0)
    dx = 34 * sc
    lid = st["blink"]
    mood = st["mood"]
    for side in (-1, 1):
        ex, ey = cx + side * dx, cy
        shape(c, ell(ex, ey, er, er * 1.12, 28), (1, 1, 1), 4.5 * sc + 1, seed + side)
        px, py = ex + st["look"][0] * er * 0.38, ey + st["look"][1] * er * 0.3
        c.set_source_rgb(*O); c.arc(px, py, er * 0.5, 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(px + er * 0.18, py - er * 0.2, er * 0.15, 0, 7); c.fill()
        lidf = max(lid, {"sarcastic": 0.42, "nervous": 0.18, "whispers": 0.3}.get(mood, 0))
        if lidf > 0.02:
            c.save()
            c.arc(ex, ey, er * 1.15, 0, 7); c.clip()
            c.rectangle(ex - er * 1.3, ey - er * 1.3, er * 2.6, er * 2.6 * lidf)
            c.set_source_rgb(*st["skin"]); c.fill()
            c.restore()
            yl = ey - er * 1.3 + er * 2.6 * lidf
            curve(c, [(ex - er * 1.05, yl), (ex + er * 1.05, yl)], 4 * sc + 1, seed + 5)
        # brows
        by = ey - er * 1.45
        tilt = {"sarcastic": 0.35 * side, "nervous": -0.35 * side, "dramatically": -0.3 * side, "gasps": 0,
                "shouts": 0.35 * side, "curious": -0.2 * side, "whispers": 0.1 * side}.get(mood, 0)
        if mood == "sarcastic" and side == 1:
            by -= 10 * sc; tilt = -0.25
        bl = er * 0.85
        curve(c, [(ex - bl, by + tilt * bl * side), (ex + bl, by - tilt * bl * side)], 6 * sc + 1, seed + 7)
    # mouth
    mx, my = cx, cy + 56 * sc
    m = st["mouth"]
    if m > 0.08 or mood in ("gasps", "shouts"):
        oh = max(m, 0.45 if mood in ("gasps", "shouts") else 0) * 34 * sc
        ow = (16 + 12 * (mood in ("excited", "shouts", "cheerfully"))) * sc + oh * 0.25
        shape(c, ell(mx, my, ow, oh * 0.5 + 3, 24), (0.55, 0.1, 0.15), 4.5 * sc + 1, seed + 9)
        if oh > 10:
            c.set_source_rgb(1, 0.45, 0.5); c.arc(mx, my + oh * 0.28, ow * 0.5, 0, math.pi); c.fill()
    elif mood in ("nervous", "whispers"):
        curve(c, [(mx - 22 * sc, my), (mx - 11 * sc, my - 7 * sc), (mx, my), (mx + 11 * sc, my - 7 * sc), (mx + 22 * sc, my)], 5 * sc + 1, seed + 11)
    elif mood == "sarcastic":
        curve(c, [(mx - 18 * sc, my + 2 * sc), (mx + 20 * sc, my - 6 * sc)], 5 * sc + 1, seed + 11)
    else:
        curve(c, bezier_pts((mx - 22 * sc, my - 4 * sc), (mx, my + 14 * sc), (mx + 22 * sc, my - 4 * sc), 8), 5 * sc + 1, seed + 11)
    if mood in ("excited", "cheerfully", "dramatically", "gasps"):
        c.set_source_rgba(1, 0.45, 0.5, 0.45)
        c.arc(cx - dx - er * 0.6, cy + er * 1.2, 13 * sc, 0, 7); c.fill(); c.arc(cx + dx + er * 0.6, cy + er * 1.2, 13 * sc, 0, 7); c.fill()


def arm(c, sx, sy, ex, ey, sc, seed, bend=30):
    mid = ((sx + ex) / 2, (sy + ey) / 2 + bend * sc)
    curve(c, bezier_pts((sx, sy), mid, (ex, ey), 10), 6 * sc + 1, seed)
    shape(c, ell(ex, ey, 11 * sc, 11 * sc, 16), (1, 1, 1), 4.5 * sc + 1, seed + 1)


def draw_char(c, name, x, y, st, seed):
    """x, y = bottom center on the shelf. st holds the animation state."""
    w, h = SIZE[name]
    sc = st.get("scale", 1.0)
    sq = st.get("squash", 0.0)          # + squash (wider/shorter), - stretch
    w2, h2 = w * sc * (1 + sq), h * sc * (1 - sq)
    y = y - st.get("hop", 0.0)
    c.save()
    c.translate(x, y); c.rotate(st.get("tilt", 0.0)); c.translate(-x, -y)
    lw = 7
    P = PAL[name]
    top = y - h2
    # shadow
    c.set_source_rgba(0, 0.1, 0.25, 0.18); c.save(); c.translate(x, y + st.get("hop", 0) + 6)
    c.scale(1, 0.22); c.arc(0, 0, w2 * 0.55 / max(0.6, 1 + st.get("hop", 0) / 200), 0, 7); c.restore(); c.fill()
    # arms (behind body edges)
    ap = st.get("arms", "down")
    side_y = top + h2 * 0.55
    if name == "garrafa":
        side_y = top + h2 * 0.62
    for side in (-1, 1):
        sx = x + side * w2 * 0.48
        if ap == "up":
            ex, ey = sx + side * 40 * sc, side_y - 90 * sc + 8 * math.sin(st["t"] * 12 + side)
        elif ap == "mouth" and side == 1:
            ex, ey = x + 10 * sc, top + h2 * 0.62
        elif ap == "wave" and side == 1:
            ex, ey = sx + 50 * sc, side_y - 60 * sc + 18 * math.sin(st["t"] * 14)
        elif ap == "point" and side == st.get("point_side", 1):
            ex, ey = sx + side * 85 * sc, side_y - 20 * sc
        else:
            ex, ey = sx + side * 30 * sc, side_y + 55 * sc
        arm(c, sx, side_y, ex, ey, sc, seed + 20 + side, bend=25 * side if ap != "up" else -20)
    st["skin"] = P["body"][:3]
    if name == "pote":
        shape(c, rrect(x - w2 / 2, top + 22 * sc, w2, h2 - 22 * sc, 28 * sc), P["body"], lw, seed)
        shape(c, rrect(x - w2 / 2 - 10 * sc, top, w2 + 20 * sc, 42 * sc, 15 * sc), P["lid"], lw, seed + 1)
        face(c, x, top + h2 * 0.42, sc, st, seed + 3)
    elif name == "ovo":
        shape(c, egg(x, top + h2 / 2, w2 / 2, h2 / 2), P["body"], lw, seed)
        face(c, x, top + h2 * 0.5, sc * 0.62, st, seed + 3)
    elif name == "limao":
        shape(c, ell(x, top + h2 / 2, w2 / 2, h2 / 2, 48, rot=-0.12), P["body"], lw, seed)
        shape(c, [(x - w2 / 2 - 2, top + h2 * 0.5), (x - w2 / 2 - 22 * sc, top + h2 * 0.45), (x - w2 / 2 - 4, top + h2 * 0.38)],
              P["body"], lw - 1, seed + 1)
        face(c, x + 4, top + h2 * 0.48, sc * 0.68, st, seed + 3)
    elif name == "tomate":
        shape(c, ell(x, top + h2 / 2 + 6, w2 / 2, h2 / 2 - 4, 48), P["body"], lw, seed)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.55
            shape(c, [(x, top + 12), (x + 34 * sc * math.cos(a) * 1.2, top + 12 + 18 * sc * math.sin(a) + 14),
                      (x + 8 * math.cos(a + 0.4), top + 16)], P["leaf"], 4, seed + 4 + k)
        face(c, x, top + h2 * 0.52, sc * 0.7, st, seed + 3)
    elif name == "garrafa":
        neck = w2 * 0.38
        body = [(x - neck / 2, top + 30 * sc), (x - neck / 2, top + h2 * 0.25), (x - w2 / 2, top + h2 * 0.4),
                (x - w2 / 2, y - 14 * sc), (x - w2 / 2 + 14 * sc, y), (x + w2 / 2 - 14 * sc, y), (x + w2 / 2, y - 14 * sc),
                (x + w2 / 2, top + h2 * 0.4), (x + neck / 2, top + h2 * 0.25), (x + neck / 2, top + 30 * sc)]
        shape(c, body, P["body"], lw, seed)
        c.save(); jitter_path(c, body, 0.2, seed); c.clip()
        c.set_source_rgba(*P["liquid"], 0.85); c.rectangle(x - w2, top + h2 * 0.5, w2 * 2, h2); c.fill()
        c.set_source_rgb(*P["label"]); c.rectangle(x - w2, top + h2 * 0.5, w2 * 2, h2 * 0.2); c.fill()
        r = random.Random(int(st["t"] * 8))
        for _ in range(5):  # bubbles
            c.set_source_rgba(1, 1, 1, 0.7); c.arc(x + r.uniform(-w2 / 3, w2 / 3), y - r.uniform(10, h2 * 0.4), r.uniform(2, 5), 0, 7); c.fill()
        c.restore()
        shape(c, body, None, lw, seed)
        shape(c, rrect(x - neck / 2 - 6, top, neck + 12, 34 * sc, 8), (0.9, 0.15, 0.2), lw - 1, seed + 1)
        face(c, x, top + h2 * 0.4, sc * 0.6, st, seed + 3)
    if st.get("sweat"):
        shape(c, [(x + w2 * 0.45, top + 10), (x + w2 * 0.5 + 10, top + 36), (x + w2 * 0.45, top + 46), (x + w2 * 0.4 - 8, top + 36)],
              (0.45, 0.78, 1), 4, seed + 40)
    c.restore()


# ---------------------------------------------------------------- animation
def envelope(wav, fps):
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    hop = sr // fps
    n = len(a) // hop
    rms = np.sqrt(np.mean(a[: n * hop].reshape(n, hop) ** 2, axis=1))
    return np.clip(rms / (np.percentile(rms[rms > 0.005], 90) + 1e-6), 0, 1.2) if (rms > 0.005).any() else rms, len(a) / sr


def build_sfx(path, total, door, t_end, sr=44100):
    """Fridge hum under everything, a door whoosh on door events, a suspense sting on the final 'continua'."""
    n = int(total * sr) + sr
    t = np.arange(n) / sr
    rng = np.random.default_rng(1)
    hum = 0.018 * np.sin(2 * np.pi * 60 * t) + 0.01 * np.sin(2 * np.pi * 120 * t)
    out = hum.astype(np.float32)
    for d in door:
        s0 = int(d["start"] * sr); ln = int(0.9 * sr)
        nz = rng.standard_normal(ln).astype(np.float32)
        nz = np.convolve(nz, np.ones(40) / 40, mode="same")
        envl = np.sin(np.linspace(0, np.pi, ln)) ** 2
        out[s0:s0 + ln] += 0.5 * nz * envl
        ck = int(0.04 * sr)
        out[s0:s0 + ck] += 0.35 * np.sin(2 * np.pi * 900 * np.arange(ck) / sr) * np.linspace(1, 0, ck)
    s0 = int((t_end + 0.9) * sr); ln = int(1.6 * sr)
    tt = np.arange(ln) / sr
    sting = sum(np.sin(2 * np.pi * f * tt) for f in (196, 233.1, 277.2)) / 3
    out[s0:s0 + ln] += 0.25 * sting * np.exp(-tt * 1.6) * np.minimum(1, tt * 30)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


LAYOUT = {  # fridge set coordinates (bottom center on the middle shelf, y=1050)
    "limao": (165, 1050), "pote": (385, 1050), "ovo": (585, 1050), "tomate": (745, 1050), "garrafa": (885, 1050),
}
CHAR_SCALE = 1.35


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("timeline"); ap.add_argument("mix"); ap.add_argument("out")
    ap.add_argument("--episode", required=True); ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--res", default="720x1280"); ap.add_argument("--frames", default="")
    a = ap.parse_args()
    ep = json.loads(Path(a.episode).read_text())
    tl = json.loads(Path(a.timeline).read_text())
    W, H = map(int, a.res.split("x"))
    env, dur = envelope(a.mix, a.fps)
    outro = 2.6  # final shot: the list on the door + "continua"
    total = max(dur, tl[-1]["end"] + 0.4) + outro
    nf = int(total * a.fps)
    fridge, kitchen = set_fridge(), set_kitchen()
    cast = [n for n in LAYOUT if n in ep["characters"]]
    lines = [l for l in tl if "who" in l]
    script = [l for l in ep["lines"] if "text" in l]  # acting direction comes from the script (same order)
    for l, sl in zip(lines, script):
        l.setdefault("tone", sl.get("tone") or "")
    door = [l for l in tl if l.get("event") == "door"]
    t_end = tl[-1]["end"] + 0.4
    title = ep.get("title", "").split(" | ")[0]
    arc_label = (ep.get("title", "").split(" | ") + [""])[1].upper()
    blink_at = {n: sorted(random.Random(i).uniform(0.5, total) for _ in range(int(total / 2.6))) for i, n in enumerate(cast)}

    sfx = Path(a.out).with_suffix(".sfx.wav")
    build_sfx(sfx, total, door, t_end)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-i", str(a.mix), "-i", str(sfx), "-filter_complex",
                           f"[1:a]apad=pad_dur={outro + 1}[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                           "-shortest", str(a.out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    cam = [500.0, 900.0, 1.0]  # center x, y, zoom (in set coordinates)
    rng = range(nf)
    if a.frames:
        f0, f1 = map(int, a.frames.split(":")); rng = range(f0, f1)
    for fi in rng:
        t = fi / a.fps
        cur = next((l for l in lines if l["start"] - 0.05 <= t <= l["end"] + 0.1), None)
        last = next((l for l in reversed(lines) if l["start"] <= t), None)
        speaker = cur["who"] if cur else None
        e = float(env[min(fi, len(env) - 1)]) if fi < len(env) else 0.0
        d_on = next((d for d in door if d["start"] <= t <= d["end"] + 0.6), None)
        outro_t = t - t_end
        # --- camera target
        if outro_t > 0:
            scene, tgt = kitchen, (700, 960, 1.0 + 0.55 * ease(outro_t / 1.6))
        else:
            scene = fridge
            if speaker in LAYOUT:
                sx, sy = LAYOUT[speaker]
                tgt = (0.7 * sx + 0.3 * 520, 880, 1.6)
            elif speaker == "vo" or d_on:
                tgt = (520, 900, 1.12)
            else:
                tgt = (520, 890, 1.25)
        k = 0.12 if outro_t <= 0 else 0.35
        if outro_t > 0 and outro_t < 1 / a.fps * 1.5:
            cam = [tgt[0], tgt[1], 1.0]
        cam = [cam[i] + (tgt[i] - cam[i]) * k for i in range(3)]
        shake = 0.0
        if cur and cur.get("tone") in ("gasps", "shouts") and t - cur["start"] < 0.35:
            shake = 7 * (1 - (t - cur["start"]) / 0.35)
        z = cam[2] * W / 760
        c.identity_matrix()
        c.translate(W / 2 + random.uniform(-shake, shake), H / 2 + random.uniform(-shake, shake))
        c.scale(z, z)
        c.translate(-cam[0], -cam[1])
        c.set_source_surface(scene, 0, 0); c.paint()
        if outro_t <= 0:
            # lamp glow flicker + mist
            fl = 0.25 + 0.05 * math.sin(t * 9) + (0.1 if random.Random(fi // 5).random() > 0.93 else 0)
            g = cairo.RadialGradient(500, 95, 10, 500, 95, 420)
            g.add_color_stop_rgba(0, 1, 1, 0.85, fl); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
            c.set_source(g); c.paint()
            for m in range(7):
                mx = (m * 170 + t * (18 + m * 3)) % 1200 - 100
                g2 = cairo.RadialGradient(mx, 1010 - m % 3 * 20, 5, mx, 1010 - m % 3 * 20, 140)
                g2.add_color_stop_rgba(0, 1, 1, 1, 0.22); g2.add_color_stop_rgba(1, 1, 1, 1, 0)
                c.set_source(g2); c.paint()
            # characters
            for i, n in enumerate(cast):
                bx, by = LAYOUT[n]
                ph = i * 1.7
                st = {"t": t, "scale": CHAR_SCALE, "look": [0, 0], "blink": 0.0, "mouth": 0.0, "mood": "", "squash": 0.02 * math.sin(t * 2.4 + ph),
                      "tilt": 0.015 * math.sin(t * 1.3 + ph), "hop": 0.0, "arms": "down"}
                for b in blink_at[n]:
                    if 0 <= t - b < 0.14:
                        st["blink"] = 1 - abs((t - b) / 0.07 - 1)
                if speaker in LAYOUT and speaker != n:
                    st["look"] = [max(-1, min(1, (LAYOUT[speaker][0] - bx) / 250)), 0]
                elif speaker == "vo" or d_on:
                    st["look"] = [0.8, -0.8]
                if n == speaker:
                    tone = cur.get("tone", "")
                    st["mood"] = tone
                    st["mouth"] = min(1.0, e * 1.1)
                    st["squash"] += 0.06 * e
                    st["hop"] = 6 * e
                    lt = t - cur["start"]
                    if tone in ("gasps", "shouts"):
                        st["hop"] += 70 * max(0, math.sin(min(lt, 0.45) / 0.45 * math.pi)) if lt < 0.45 else 0
                        st["arms"] = "up"; st["eyes_big"] = 1.25
                    elif tone == "excited":
                        st["hop"] += 22 * abs(math.sin(lt * 7)); st["arms"] = "wave"
                    elif tone == "dramatically":
                        st["arms"] = "up"; st["tilt"] += 0.08 * math.sin(lt * 3)
                    elif tone == "whispers":
                        st["arms"] = "mouth"; st["tilt"] += 0.06
                    elif tone == "nervous":
                        st["tilt"] += 0.03 * math.sin(t * 40); st["sweat"] = True
                    elif tone == "sarcastic":
                        st["arms"] = "point"; st["point_side"] = -1 if bx > 500 else 1
                elif last and last["who"] == n and t - last["end"] < 0.6:
                    st["mood"] = last.get("tone", "")
                # reactions of listeners
                if cur and cur.get("tone") in ("gasps", "shouts") and n != speaker and t - cur["start"] < 0.5:
                    st["squash"] -= 0.08; st["eyes_big"] = 1.15; st["mood"] = "gasps"
                if speaker == "vo":
                    st["mood"] = st["mood"] or ("nervous" if n in ("pote", "limao") else "curious")
                if d_on:
                    p = (t - d_on["start"]) / max(0.1, d_on["end"] - d_on["start"])
                    st["squash"] = -0.1; st["mood"] = "gasps"; st["eyes_big"] = 1.3
                    st["tilt"] = 0.01 * math.sin(t * 50)
                if outro_t > -1.2 and n == "limao":
                    st["sweat"] = True
                draw_char(c, n, bx, by, st, seed=100 * i + (fi // 3) % 4)
            if d_on:  # door light flood
                p = (t - d_on["start"]) / max(0.1, d_on["end"] - d_on["start"])
                alpha = 0.75 * math.sin(min(1, max(0, p)) * math.pi)
                c.identity_matrix(); c.set_source_rgba(1, 0.97, 0.85, alpha); c.paint()
                c.identity_matrix()
                g = cairo.LinearGradient(W, 0, 0, 0)
                g.add_color_stop_rgba(0, 1, 0.9, 0.6, alpha * 0.8); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
                c.set_source(g); c.paint()
        else:
            # fairy lights blinking on the kitchen
            c.set_line_width(4); c.set_source_rgb(*O)
            pts = bezier_pts((0, 90), (500, 200), (1000, 90), 24)
            jitter_path(c, pts, 0.2, 1, closed=False); c.stroke()
            cols = [(1, 0.25, 0.3), (1, 0.85, 0.2), (0.3, 0.85, 0.4), (0.35, 0.6, 1)]
            for j, (px, py) in enumerate(pts[1:-1]):
                on = (j + int(t * 3)) % 3 != 0
                col = cols[j % 4]
                if on:
                    g = cairo.RadialGradient(px, py + 14, 2, px, py + 14, 34)
                    g.add_color_stop_rgba(0, *col, 0.6); g.add_color_stop_rgba(1, *col, 0)
                    c.set_source(g); c.paint()
                shape(c, ell(px, py + 14, 9, 13, 14), col if on else tuple(v * 0.5 for v in col), 3, j)
        # ---------- overlay (screen space)
        c.identity_matrix()
        # top: title + arc tag
        if arc_label:
            c.set_source_rgb(*O)
            wl = 24 * 0.62 * len(arc_label) + 40
            jitter_path(c, rrect(W / 2 - wl / 2, 70, wl, 46, 23), 0.2, 3); c.fill()
            text(c, arc_label, W / 2, 102, 24, (1, 0.86, 0.2))
        for j, ln in enumerate(wrap(c, title.upper(), 40, W - 80)):
            text(c, ln, W / 2, 178 + j * 46, 38, (1, 1, 1), stroke=(O, 7))
        # captions
        if cur and outro_t <= 0:
            who = "VÓ (LÁ DA SALA)" if cur["who"] == "vo" else {"garrafa": "REFRI", "limao": "LIMÃO"}.get(cur["who"], cur["who"].upper())
            c.select_font_face(FONT); c.set_font_size(24)
            tw = c.text_extents(who)[4]
            c.set_source_rgb(*O); jitter_path(c, rrect(50, H - 300, tw + 36, 44, 10), 0.2, 2); c.fill()
            text(c, who, 68, H - 268, 24, (0.85, 0.95, 0.2), center=False)
            for j, ln in enumerate(wrap(c, cur["text"], 42, W - 90)):
                text(c, ln, W / 2, H - 205 + j * 52, 42, (1, 1, 1), stroke=(O, 9))
        if outro_t > 0.9:
            p = ease((outro_t - 0.9) / 0.4)
            text(c, "CONTINUA...", W / 2, H - 170 + 30 * (1 - p), 58, (1, 0.86, 0.2), stroke=(O, 12))
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print(f"done {a.out} {total:.1f}s {nf} frames")


if __name__ == "__main__":
    main()

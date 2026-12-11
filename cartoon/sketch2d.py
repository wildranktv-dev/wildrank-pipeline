#!/usr/bin/env python3
"""Geladeira da Vó in hand-drawn style A (owner, 11/12/2026, reference: minimalist hand-drawn Shorts that cut every
2-3 s). Language of the reference: one shot per line, only the speaker and the reaction in frame, big expressive
faces, a different camera angle at every cut, clean cream-paper background with a strong perspective floor, a thesis
line on top at the start, small colored captions, a change of place for the payoff.

Usage: python cartoon/sketch2d.py <timeline.json> <mix.wav> <out.mp4> --episode <episode.json> [--frames a:b]
The episode JSON carries "shots": [{"seg": i | "outro", "from": 0..1, "type": close|two|group|squeeze|xclose|door|
kitchen|list, "chars": [...], "angle": low|front|high|tilt, "fx": "!!"|confetti|rays|sweat|balloon, "look": ...}],
"thesis": ["line 1", "line 2"]. seg i = index in the voices timeline (spoken lines and events), from = fraction of
that segment where the cut happens. Characters are drawn by code (same look in every episode).
"""
import argparse
import json
import math
import random
import subprocess
from pathlib import Path

import cairocffi as cairo

from fridge2d import build_sfx, envelope, ease, ell, egg, rrect, bezier_pts, jitter_path

W, H = 720, 1280
INK = (0.2, 0.15, 0.12)
PAPER = (0.95, 0.93, 0.88)
HAND = "Comic Relief"
BLUE = (0.2, 0.3, 0.55)
RED = (0.58, 0.13, 0.12)
FILL = {
    "pote": {"body": (0.97, 0.95, 0.9), "lid": (0.86, 0.45, 0.4)},
    "ovo": {"body": (0.99, 0.97, 0.92)},
    "limao": {"body": (0.76, 0.83, 0.45)},
    "tomate": {"body": (0.86, 0.38, 0.31), "leaf": (0.47, 0.62, 0.36)},
    "garrafa": {"body": (0.8, 0.89, 0.78), "liquid": (0.5, 0.32, 0.22), "label": (0.86, 0.45, 0.4)},
    "banana": {"body": (0.97, 0.86, 0.38), "tip": (0.45, 0.33, 0.2)},
    "maca": {"body": (0.82, 0.25, 0.25), "leaf": (0.47, 0.62, 0.36)},
    "abacaxi": {"body": (0.92, 0.72, 0.32), "leaf": (0.4, 0.58, 0.32)},
}
SIZE = {"pote": (190, 200), "ovo": (95, 135), "limao": (125, 105), "tomate": (125, 115), "garrafa": (90, 260),
        "banana": (120, 210), "maca": (130, 125), "abacaxi": (130, 250)}
NAMES = {"maca": "MAÇÃ", "abacaxi": "ABACAXI", "banana": "BANANA", "garrafa": "REFRI", "limao": "LIMÃO", "vo": "VÓ", "pote": "POTE", "ovo": "OVO", "tomate": "TOMATE"}


# ---------------------------------------------------------------- ink helpers (double wobbly stroke = hand drawn)
def tone(col):
    """Reference palette: softer, slightly aged colors (desaturated, warm)."""
    r, g, b = col[:3]
    l = 0.3 * r + 0.59 * g + 0.11 * b
    r, g, b = (v + (l - v) * 0.28 for v in (r, g, b))
    r, g, b = (v * 0.9 + w * 0.1 for v, w in zip((r, g, b), (0.86, 0.78, 0.66)))
    return (r, g, b) + tuple(col[3:])


def ink(c, pts, fill=None, lw=4.0, seed=1, closed=True, color=INK, amp=1.1):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if fill is not None:
        f = tone(fill)
        jitter_path(c, pts, amp * 0.4, seed, closed)
        c.set_source_rgba(*f) if len(f) == 4 else c.set_source_rgb(*f)
        c.fill()
    jitter_path(c, pts, amp, seed, closed)
    c.set_source_rgb(*color); c.set_line_width(lw); c.stroke()
    if fill is not None and closed and lw >= 2.5:  # thick-thin line: heavier on the shadow side (bottom-right)
        c.save(); c.translate(lw * 0.32, lw * 0.4)
        jitter_path(c, pts, amp, seed + 13, closed)
        c.set_source_rgba(*color, 0.55); c.set_line_width(lw * 0.85); c.stroke(); c.restore()
    else:
        jitter_path(c, pts, amp, seed + 13, closed)
        c.set_source_rgb(*color); c.set_line_width(lw * 0.45); c.stroke()


def stroke(c, pts, lw=4.0, seed=1, color=INK, amp=0.8):
    ink(c, pts, None, lw, seed, False, color, amp)


_GRAIN = None


def _grain():
    global _GRAIN
    if _GRAIN is None:
        g = cairo.ImageSurface(cairo.FORMAT_ARGB32, 256, 256)
        gc = cairo.Context(g)
        r = random.Random(3)
        for _ in range(5200):
            a = r.uniform(0.05, 0.22)
            gc.set_source_rgba(0.25, 0.18, 0.12, a)
            x, y = r.uniform(0, 256), r.uniform(0, 256)
            gc.move_to(x, y); gc.line_to(x + r.uniform(1, 4), y + r.uniform(-1, 1)); gc.set_line_width(1); gc.stroke()
        _GRAIN = cairo.SurfacePattern(g); _GRAIN.set_extend(cairo.EXTEND_REPEAT)
    return _GRAIN


def hatch(c, pts, x0, x1, y0, y1, step, seed, alpha=0.3):
    """Pencil shading like the reference: soft shadow toward the right/bottom, a highlight top-left, graphite grain."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
    c.save()
    jitter_path(c, pts, 0.3, seed); c.clip()
    g = cairo.LinearGradient(bx0 + (bx1 - bx0) * 0.35, by0 + (by1 - by0) * 0.2, bx1, by1)
    g.add_color_stop_rgba(0, 0.35, 0.26, 0.2, 0.0); g.add_color_stop_rgba(1, 0.35, 0.26, 0.2, 0.38 * alpha / 0.3)
    c.set_source(g); c.paint()
    hl = cairo.RadialGradient(bx0 + (bx1 - bx0) * 0.3, by0 + (by1 - by0) * 0.22, 2,
                              bx0 + (bx1 - bx0) * 0.3, by0 + (by1 - by0) * 0.22, max(bx1 - bx0, by1 - by0) * 0.45)
    hl.add_color_stop_rgba(0, 1, 1, 0.97, 0.35); hl.add_color_stop_rgba(1, 1, 1, 0.97, 0)
    c.set_source(hl); c.paint()
    c.set_source(_grain()); c.paint_with_alpha(0.55)
    c.restore()


def htext(c, s, x, y, size, color, center=True, bold=True, font=HAND):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    if center:
        x -= e[4] / 2 + e[0]
    c.move_to(x, y); c.set_source_rgb(*color); c.show_text(s)


def hwrap(c, s, size, maxw):
    c.select_font_face(HAND, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    return out + [cur]


# ---------------------------------------------------------------- backgrounds (one per shot, cached)
M = 260  # margin so the frame can rotate/zoom


def paper_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, H + 2 * M)
    c = cairo.Context(s)
    c.set_source_rgb(*PAPER); c.paint()
    r = random.Random(7)
    for _ in range(16000):
        g = r.uniform(0.83, 0.9)
        c.set_source_rgba(g, g * 0.98, g * 0.93, 0.35)
        c.rectangle(r.uniform(0, W + 2 * M), r.uniform(0, H + 2 * M), 1.5, 1.5); c.fill()
    return s


def bg_shelf(paper, angle, seed, kind="fridge"):
    """Fridge interior reduced to essentials: back wall ribs + glass shelf with tiles in perspective."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, H + 2 * M)
    c = cairo.Context(s)
    c.set_source_surface(paper); c.paint()
    c.translate(M, M)
    hz, vx, edge = {"low": (1080, 360, 1180), "front": (900, 360, 1090), "high": (330, 360, 1060),
                    "tilt": (900, 300, 1090)}[angle]
    if kind == "table":  # kitchen wall: azulejos + a window
        for y in range(-M, min(hz, edge), 70):
            stroke(c, [(-M, y), (W + M, y)], 1.3, seed + y, (0.45, 0.6, 0.8), 0.6)
        for x in range(-M, W + M, 70):
            stroke(c, [(x, -M), (x, min(hz, edge))], 1.3, seed + x, (0.45, 0.6, 0.8), 0.6)
        ink(c, rrect(470, 120, 210, 260, 10), (0.85, 0.9, 0.95), 4, seed + 1)
        stroke(c, [(575, 120), (575, 380)], 3, seed + 2); stroke(c, [(470, 250), (680, 250)], 3, seed + 3)
    for i in (range(-3, 11) if kind == "fridge" else []):
        x = i * 90
        top_x = 360 + (x - 360) * (0.55 if angle == "low" else 1.0)
        stroke(c, [(x, min(hz, edge)), (top_x, -M)], 1.6, seed + i, (0.55, 0.62, 0.7), 0.6)
    # shelf surface with perspective tiles (like the reference's board)
    c.set_source_rgba(*((0.82, 0.88, 0.92, 0.55) if kind == "fridge" else (0.84, 0.66, 0.46, 0.55)))
    c.move_to(-M, edge); c.line_to(W + M, edge); c.line_to(W + M, hz); c.line_to(-M, hz); c.close_path()
    if angle != "low":
        c.fill()
    else:
        c.new_path()
    n = 9
    for i in range(-n, n + 1):  # lines to the vanishing point
        bx = 360 + i * 120
        stroke(c, [(vx + (bx - vx) * 0.02, hz), (bx + (bx - vx) * 0.6, edge)], 1.4, seed + 40 + i, (0.5, 0.56, 0.62), 0.5)
    for j in range(1, 7):  # depth lines
        f = (j / 7) ** 1.8
        y = hz + (edge - hz) * f
        stroke(c, [(-M, y), (W + M, y)], 1.3, seed + 60 + j, (0.5, 0.56, 0.62), 0.5)
    for i in range(-n, n):  # alternate tiles shaded (checker feel)
        for j in range(0, 7):
            if (i + j) % 2:
                continue
            f0, f1 = (j / 7) ** 1.8, ((j + 1) / 7) ** 1.8
            y0, y1 = hz + (edge - hz) * f0, hz + (edge - hz) * f1
            def X(bx, f):
                return vx + ((bx + (bx - vx) * 0.6) - vx) * f / 1.0 * 1.0 if f > 0 else vx
            a0, a1 = 360 + i * 120, 360 + (i + 1) * 120
            p = [(vx + (a0 + (a0 - vx) * 0.6 - vx) * f0, y0), (vx + (a1 + (a1 - vx) * 0.6 - vx) * f0, y0),
                 (vx + (a1 + (a1 - vx) * 0.6 - vx) * f1, y1), (vx + (a0 + (a0 - vx) * 0.6 - vx) * f1, y1)]
            c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
            c.set_source_rgba(*((0.45, 0.52, 0.6, 0.14) if kind == "fridge" else (0.55, 0.35, 0.2, 0.16))); c.fill()
    # shelf front edge (thick double ink line) + frost below
    stroke(c, [(-M, edge), (W + M, edge)], 5, seed + 90)
    stroke(c, [(-M, edge + 14), (W + M, edge + 14)], 2, seed + 91)
    r = random.Random(seed)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(edge + 30, H)
        stroke(c, [(x, y), (x + r.uniform(6, 16), y + r.uniform(-3, 3))], 1.2, seed + int(x), (0.6, 0.66, 0.72), 0.4)
    return s, edge


def bg_kitchen(paper, close=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, H + 2 * M)
    c = cairo.Context(s)
    c.set_source_surface(paper); c.paint()
    c.translate(M, M)
    if close:
        c.translate(360, 640); c.scale(1.9, 1.9); c.translate(-470, -600)
    # azulejos
    for y in range(-M, H + M, 64):
        stroke(c, [(-M, y), (W + M, y)], 1.2, y, (0.45, 0.6, 0.8), 0.6)
    for x in range(-M, W + M, 64):
        stroke(c, [(x, -M), (x, H + M)], 1.2, x + 5, (0.45, 0.6, 0.8), 0.6)
    # fridge (retro)
    ink(c, rrect(250, 60, 440, 1180, 60), (0.97, 0.95, 0.9), 5, 3)
    stroke(c, [(250, 420), (690, 420)], 4, 4)
    ink(c, rrect(280, 470, 24, 200, 12), (0.8, 0.8, 0.82), 4, 5)
    hatch(c, rrect(250, 60, 440, 1180, 60), 600, 700, 60, 1240, 12, 6, 0.18)
    # magnets
    ink(c, ell(360, 160, 28, 28), (0.95, 0.6, 0.3), 3, 7)
    ink(c, egg(610, 230, 22, 30), (0.99, 0.97, 0.92), 3, 8)
    ink(c, ell(470, 320, 22, 30), (0.86, 0.38, 0.31), 3, 9)
    # the list (hook)
    ink(c, [(380, 560), (590, 548), (600, 880), (390, 892)], (1, 0.99, 0.95), 4, 10)
    ink(c, [(450, 540), (520, 536), (522, 572), (452, 576)], (0.93, 0.88, 0.6, 0.85), 2, 11)
    htext(c, "CEIA", 492, 625, 44, RED)
    htext(c, "1.", 412, 700, 34, INK, center=False)
    ink(c, ell(505, 690, 58, 20, rot=-0.06), INK, 2, 12)
    for i in range(3):
        stroke(c, [(415, 750 + i * 40), (575, 745 + i * 40)], 2, 13 + i, (0.55, 0.55, 0.6))
    # floor
    if not close:
        c.set_source_rgba(0.75, 0.68, 0.6, 0.35); c.rectangle(-M, 1240, W + 2 * M, H); c.fill()
        stroke(c, [(-M, 1240), (W + M, 1240)], 4, 14)
    return s


# ---------------------------------------------------------------- characters
def face(c, cx, cy, sc, st, seed, skin):
    er = 28 * sc * st.get("eyes_big", 1.0)
    dx = 34 * sc
    mood = st.get("mood", "")
    lw = max(2.0, 3.2 * sc ** 0.6)
    for side in (-1, 1):
        ex, ey = cx + side * dx, cy
        ink(c, ell(ex, ey, er, er * 1.15, 30), (1, 1, 1), lw * 0.8, seed + side, amp=0.5)
        lx, ly = st.get("look", (0, 0))
        px, py = ex + lx * er * 0.45, ey + ly * er * 0.38
        c.set_source_rgb(*INK); c.arc(px, py, er * 0.36, 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(px + er * 0.12, py - er * 0.14, er * 0.1, 0, 7); c.fill()
        stroke(c, ell(ex, ey, er * 1.02, er * 1.17, 16, math.pi * 1.08, math.pi * 1.92), lw * 1.7, seed + 4, amp=0.3)
        lid = max(st.get("blink", 0), {"sarcastic": 0.45, "nervous": 0.15, "whispers": 0.3}.get(mood, 0))
        if lid > 0.02:
            c.save(); c.arc(ex, ey, er * 1.15, 0, 7); c.clip()
            c.rectangle(ex - er * 1.3, ey - er * 1.3, er * 2.6, er * 2.6 * lid); c.set_source_rgb(*skin); c.fill()
            c.restore()
            yl = ey - er * 1.3 + er * 2.6 * lid
            stroke(c, [(ex - er * 1.05, yl), (ex + er * 1.05, yl)], lw, seed + 5, amp=0.4)
        by = ey - er * 1.5
        tilt = {"sad": 0.55 * side, "angry": -0.55 * side, "sarcastic": 0.3 * side, "nervous": 0.4 * side,
                "dramatically": 0.3 * side, "gasps": 0, "shouts": -0.4 * side, "curious": 0.2 * side,
                "whispers": -0.1 * side, "excited": 0.15 * side}.get(mood, 0)
        if mood == "sarcastic" and side == 1:
            by -= 9 * sc; tilt = -0.3
        bl = er * 0.85
        stroke(c, bezier_pts((ex - bl, by + tilt * bl * side), (ex, by - er * 0.18 + (tilt * bl * side) * 0), (ex + bl, by - tilt * bl * side), 8),
               lw * 2.3, seed + 7, amp=0.4)
    mx, my = cx, cy + 55 * sc
    m = st.get("mouth", 0)
    if m > 0.08 or mood in ("gasps", "shouts", "angry"):
        boost = 1.35 if st.get("loud") else 1.0
        oh = max(m * boost, 0.5 if mood in ("gasps", "shouts", "angry") else 0) * 36 * sc
        ow = (15 + 12 * (mood in ("excited", "shouts", "cheerfully", "dramatically"))) * sc + oh * 0.25
        mpts = ell(mx, my, ow, oh * 0.5 + 3, 26)
        ink(c, mpts, (0.3, 0.12, 0.1), lw, seed + 9, amp=0.5)
        if oh > 10:
            c.save(); jitter_path(c, mpts, 0.2, seed + 9); c.clip()
            c.set_source_rgb(*tone((0.86, 0.45, 0.45))); c.arc(mx, my + oh * 0.4, ow * 0.6, 0, 7); c.fill()
            c.set_source_rgb(1, 0.99, 0.95); c.rectangle(mx - ow, my - oh * 0.5 - 3, ow * 2, oh * 0.18); c.fill()
            c.restore()
    elif mood == "sad":
        stroke(c, bezier_pts((mx - 22 * sc, my + 8 * sc), (mx, my - 12 * sc), (mx + 22 * sc, my + 8 * sc), 8), lw, seed + 11, amp=0.4)
    elif mood in ("nervous", "whispers"):
        stroke(c, [(mx - 22 * sc, my), (mx - 11 * sc, my - 7 * sc), (mx, my), (mx + 11 * sc, my - 7 * sc), (mx + 22 * sc, my)],
               lw, seed + 11, amp=0.4)
    elif mood == "sarcastic":
        stroke(c, [(mx - 18 * sc, my + 2 * sc), (mx + 20 * sc, my - 7 * sc)], lw, seed + 11, amp=0.4)
    else:
        stroke(c, bezier_pts((mx - 22 * sc, my - 4 * sc), (mx, my + 15 * sc), (mx + 22 * sc, my - 4 * sc), 8), lw, seed + 11, amp=0.4)


def tears(c, cx, cy, sc, t, seed):
    for side in (-1, 1):
        x = cx + side * 33 * sc
        for k in range(3):
            y = cy + 20 * sc + ((t * 140 + k * 45) % 135) * sc * 0.5
            ink(c, [(x, y), (x + 6 * sc, y + 14 * sc), (x, y + 20 * sc), (x - 6 * sc, y + 14 * sc)], (0.55, 0.75, 0.95), 2, seed + k)
        stroke(c, [(x, cy + 18 * sc), (x + side * 2, cy + 70 * sc)], 5 * sc ** 0.5, seed + 9, (0.55, 0.75, 0.95), 0.4)


def arm(c, sx, sy, ex, ey, sc, seed, bend, col=(0.96, 0.93, 0.86)):
    lw = max(2.0, 3.0 * sc ** 0.6)
    pts = bezier_pts((sx, sy), ((sx + ex) / 2, (sy + ey) / 2 + bend * sc), (ex, ey), 12)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    jitter_path(c, pts, 0.4, seed, False); c.set_source_rgb(*INK); c.set_line_width(13 * sc + 2 * lw); c.stroke()
    jitter_path(c, pts, 0.4, seed, False); c.set_source_rgb(*tone(col)); c.set_line_width(13 * sc); c.stroke()
    ang = math.atan2(ey - sy, ex - sx)
    hand = ell(ex + math.cos(ang) * 6 * sc, ey + math.sin(ang) * 6 * sc, 13 * sc, 11 * sc, 18, rot=ang)
    ink(c, hand, col, lw, seed + 1, amp=0.4)
    tx, ty = ex + math.cos(ang - 1.2) * 13 * sc, ey + math.sin(ang - 1.2) * 13 * sc  # thumb
    ink(c, ell(tx, ty, 6 * sc, 5 * sc, 12, rot=ang), col, lw * 0.8, seed + 2, amp=0.3)


def draw_char(c, name, x, yb, sc, st, seed):
    w, h = SIZE[name]
    sq = st.get("squash", 0.0)
    w2, h2 = w * sc * (1 + sq), h * sc * (1 - sq)
    yb -= st.get("hop", 0)
    top = yb - h2
    lw = max(2.2, 3.4 * sc ** 0.6)
    F = FILL[name]
    c.save()
    c.translate(x, yb); c.rotate(st.get("tilt", 0)); c.translate(-x, -yb)
    # arms
    ap = st.get("arms", "down")
    ay = top + h2 * (0.62 if name == "garrafa" else 0.55)
    t = st["t"]
    for side in (-1, 1):
        sx = x + side * w2 * 0.47
        if ap == "up":
            ex, ey = sx + side * 38 * sc, ay - 95 * sc + 7 * sc * math.sin(t * 11 + side)
        elif ap == "mouth" and side == 1:
            ex, ey = x + 12 * sc, top + h2 * 0.66
        elif ap == "wave" and side == 1:
            ex, ey = sx + 45 * sc, ay - 65 * sc + 16 * sc * math.sin(t * 13)
        elif ap == "point" and side == st.get("point_side", 1):
            ex, ey = sx + side * 80 * sc, ay - 22 * sc
        elif ap == "hips":
            ex, ey = sx + side * 22 * sc, ay + 28 * sc
        else:
            ex, ey = sx + side * 28 * sc, ay + 52 * sc
        arm(c, sx, ay, ex, ey, sc, seed + 20 + side, 22 * side if ap != "up" else -18, F.get("body", (0.96, 0.93, 0.86))[:3])
    fcx = fcy = fsc = None
    if name == "pote":
        body = rrect(x - w2 / 2, top + 22 * sc, w2, h2 - 22 * sc, 26 * sc)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.22, x + w2 / 2 + 4, top, yb, 9 * sc ** 0.7, seed + 2)
        ink(c, rrect(x - w2 / 2 - 9 * sc, top, w2 + 18 * sc, 40 * sc, 14 * sc), F["lid"], lw, seed + 1)
        fcx, fcy, fsc = x, top + h2 * 0.44, sc
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "ovo":
        body = egg(x, top + h2 / 2, w2 / 2, h2 / 2)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.18, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        fcx, fcy, fsc = x, top + h2 * 0.5, sc * 0.62
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "limao":
        body = ell(x, top + h2 / 2, w2 / 2, h2 / 2, 50, rot=-0.12)
        ink(c, body, F["body"], lw, seed)
        ink(c, [(x - w2 / 2, top + h2 * 0.5), (x - w2 / 2 - 20 * sc, top + h2 * 0.45), (x - w2 / 2 - 2, top + h2 * 0.38)], F["body"], lw * 0.8, seed + 1)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        fcx, fcy, fsc = x + 4 * sc, top + h2 * 0.48, sc * 0.66
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "tomate":
        body = ell(x, top + h2 / 2 + 5 * sc, w2 / 2, h2 / 2 - 4 * sc, 50)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.55
            ink(c, [(x, top + 12 * sc), (x + 36 * sc * math.cos(a), top + 12 * sc + 16 * sc * math.sin(a) + 12 * sc),
                    (x + 8 * sc * math.cos(a + 0.4), top + 16 * sc)], F["leaf"], lw * 0.8, seed + 4 + k)
        fcx, fcy, fsc = x, top + h2 * 0.53, sc * 0.68
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "garrafa":
        nk = w2 * 0.38
        body = [(x - nk / 2, top + 30 * sc), (x - nk / 2, top + h2 * 0.25), (x - w2 / 2, top + h2 * 0.4),
                (x - w2 / 2, yb - 12 * sc), (x - w2 / 2 + 12 * sc, yb), (x + w2 / 2 - 12 * sc, yb), (x + w2 / 2, yb - 12 * sc),
                (x + w2 / 2, top + h2 * 0.4), (x + nk / 2, top + h2 * 0.25), (x + nk / 2, top + 30 * sc)]
        ink(c, body, F["body"], lw, seed)
        c.save(); jitter_path(c, body, 0.2, seed); c.clip()
        c.set_source_rgb(*F["liquid"]); c.rectangle(x - w2, top + h2 * 0.5, w2 * 2, h2); c.fill()
        c.set_source_rgb(*F["label"]); c.rectangle(x - w2, top + h2 * 0.5, w2 * 2, h2 * 0.18); c.fill()
        r = random.Random(int(t * 8))
        for _ in range(6):
            c.set_source_rgba(1, 1, 1, 0.75); c.arc(x + r.uniform(-w2 / 3, w2 / 3), yb - r.uniform(8, h2 * 0.42), r.uniform(1.5, 4) * sc, 0, 7); c.fill()
        c.restore()
        ink(c, body, None, lw, seed)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        ink(c, rrect(x - nk / 2 - 5 * sc, top, nk + 10 * sc, 32 * sc, 7 * sc), F["label"], lw * 0.9, seed + 1)
        fcx, fcy, fsc = x, top + h2 * 0.4, sc * 0.58
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "banana":
        bw = w2 * 0.62
        def prof(k):  # thick middle, tapered ends, strong curve (banana)
            f = k / 20
            return 0.35 + 0.65 * math.sin(math.pi * f) ** 0.6, w2 * 0.42 * math.sin(math.pi * f)
        outer, inner = [], []
        for k in range(21):
            wk, cv = prof(k)
            yk = top + h2 * k / 20
            outer.append((x - cv + w2 * 0.12 - bw * wk / 2, yk))
            inner.append((x - cv + w2 * 0.12 + bw * wk / 2 * 0.9, yk))
        inner = inner[::-1]
        body = outer + inner
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.1, x + w2, top, yb, 8 * sc ** 0.7, seed + 2)
        ink(c, rrect(x - bw * 0.25 - w2 * 0.05, top - 16 * sc, bw * 0.45, 22 * sc, 6 * sc), F["tip"], lw * 0.8, seed + 1)
        ink(c, ell(x + w2 * 0.05, yb - 4 * sc, bw * 0.28, 8 * sc), F["tip"], lw * 0.8, seed + 4)
        fcx, fcy, fsc = x + w2 * 0.08, top + h2 * 0.42, sc * 0.6
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "maca":
        body = [(x + w2 / 2 * math.cos(a) * (1 - 0.12 * max(0, -math.sin(a)) ** 6),
                 top + h2 * 0.55 + h2 * 0.47 * math.sin(a) - (h2 * 0.08 if abs(math.cos(a)) < 0.25 and math.sin(a) < 0 else 0))
                for a in [2 * math.pi * k / 60 for k in range(60)]]
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        stroke(c, [(x, top + h2 * 0.12), (x + 6 * sc, top - 14 * sc)], lw, seed + 5)
        ink(c, ell(x + 26 * sc, top - 4 * sc, 22 * sc, 10 * sc, 20, rot=-0.4), F["leaf"], lw * 0.8, seed + 6)
        fcx, fcy, fsc = x, top + h2 * 0.55, sc * 0.68
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
    elif name == "abacaxi":
        by0 = top + h2 * 0.36
        body = ell(x, by0 + (yb - by0) / 2, w2 / 2, (yb - by0) / 2, 50)
        ink(c, body, F["body"], lw, seed)
        c.save(); jitter_path(c, body, 0.2, seed); c.clip()
        c.set_source_rgba(*INK, 0.35); c.set_line_width(1.8)
        for k in range(-8, 9):
            c.move_to(x + k * 22 * sc - 200 * sc, by0); c.line_to(x + k * 22 * sc + 200 * sc, yb); c.stroke()
            c.move_to(x + k * 22 * sc + 200 * sc, by0); c.line_to(x + k * 22 * sc - 200 * sc, yb); c.stroke()
        c.restore()
        for k in range(7):  # crown
            a = -math.pi / 2 + (k - 3) * 0.32
            ln = (90 if k == 3 else 70 - abs(k - 3) * 6) * sc
            ink(c, [(x - 10 * sc, by0 + 4), (x + ln * math.cos(a), by0 + ln * math.sin(a)), (x + 10 * sc, by0 + 4)], F["leaf"], lw * 0.8, seed + 10 + k)
        fcx, fcy, fsc = x, by0 + (yb - by0) * 0.42, sc * 0.66
        face(c, fcx, fcy, fsc, st, seed + 3, F["body"])
        # grumpy old moustache
        mx, my = fcx, fcy + 40 * fsc
        ink(c, ell(mx - 22 * fsc, my, 24 * fsc, 10 * fsc, 20, rot=0.2), (0.96, 0.95, 0.9), lw * 0.7, seed + 20)
        ink(c, ell(mx + 22 * fsc, my, 24 * fsc, 10 * fsc, 20, rot=-0.2), (0.96, 0.95, 0.9), lw * 0.7, seed + 21)
    if st.get("mood") == "sad" and fcx is not None:
        tears(c, fcx, fcy, fsc, t, seed + 50)
    if st.get("mood") == "angry" and fcx is not None:
        for k in range(3):
            p = ((t * 1.6 + k / 3) % 1)
            ink(c, ell(fcx + (k - 1) * 40 * fsc, fcy - 120 * fsc - p * 140 * fsc, (14 + 18 * p) * fsc, (12 + 14 * p) * fsc, 20),
                (1, 1, 1, 0.9 - 0.8 * p), 2, seed + 60 + k)
    c.restore()
    return top, w2, h2


# ---------------------------------------------------------------- effects drawn in ink
def heart(c, x, y, size, col, seed):
    pts = [(x + size * 16 * math.sin(a) ** 3 / 16, y - size * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16)
           for a in [2 * math.pi * k / 40 for k in range(40)]]
    ink(c, pts, col, 3, seed, amp=0.5)


def fx_bang(c, x, y, sc, p, seed):
    s = (0.6 + 0.6 * min(1, p * 4)) * sc
    for k, dx in enumerate((0, 34)):
        ink(c, [(x + dx * s, y - 70 * s), (x + dx * s + 14 * s, y - 70 * s), (x + dx * s + 8 * s, y - 15 * s)], INK, 2, seed + k)
        c.set_source_rgb(*INK); c.arc(x + dx * s + 6 * s, y, 7 * s, 0, 7); c.fill()


def fx_sweat(c, x, y, sc, t, seed):
    for k in range(2):
        yy = y + ((t * 60 + k * 30) % 60) * sc * 0.6
        ink(c, [(x + k * 26 * sc, yy), (x + k * 26 * sc + 9 * sc, yy + 22 * sc), (x + k * 26 * sc, yy + 30 * sc),
                (x + k * 26 * sc - 9 * sc, yy + 22 * sc)], (0.65, 0.8, 0.92), 2, seed + k)


def fx_rays(c, x, y, r0, t, seed):
    for k in range(14):
        a = k * 2 * math.pi / 14 + t * 0.4
        stroke(c, [(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + (r0 + 170) * math.cos(a), y + (r0 + 170) * math.sin(a))],
               3, seed + k, (0.8, 0.62, 0.3), 0.8)


def fx_confetti(c, t, seed):
    r = random.Random(seed)
    cols = [(0.86, 0.38, 0.31), (0.2, 0.3, 0.55), (0.47, 0.62, 0.36), (0.85, 0.65, 0.25)]
    for k in range(40):
        x = r.uniform(30, W - 30); y = (r.uniform(-H, 0) + t * r.uniform(160, 300)) % (H * 0.9)
        a = t * r.uniform(2, 6) + k
        stroke(c, [(x, y), (x + 14 * math.cos(a), y + 14 * math.sin(a))], 4, seed + k, cols[k % 4], 0.3)


def fx_balloon(c, t, seed):
    pts = [(W + 20, 380), (560, 390), (520, 430), (470, 410), (430, 450), (380, 420)]
    ink(c, ell(560, 460, 170, 70, 40), (1, 0.99, 0.96), 3, seed)
    ink(c, [(700, 470), (760, 520), (720, 440)], (1, 0.99, 0.96), 3, seed + 1)
    for k in range(3):
        c.set_source_rgb(*INK); c.arc(510 + k * 50, 460 + 6 * math.sin(t * 8 + k), 9, 0, 7); c.fill()


def fx_speed(c, t, seed):
    r = random.Random(seed + int(t * 12))
    for k in range(26):
        a = r.uniform(0, 2 * math.pi)
        r0 = r.uniform(430, 520)
        stroke(c, [(360 + r0 * math.cos(a), 640 + r0 * 1.5 * math.sin(a)),
                   (360 + (r0 + r.uniform(120, 260)) * math.cos(a), 640 + (r0 + 200) * 1.5 * math.sin(a))], 3, seed + k, amp=0.3)


def bowl(c, cx, top_y, half_w, seed, front=True):
    """Ceramic fruit bowl: back rim (front=False) is drawn before the fruits, the body after them."""
    if not front:
        ink(c, ell(cx, top_y, half_w, half_w * 0.16, 40, math.pi, 2 * math.pi), (0.93, 0.9, 0.84), 4, seed)
        return
    pts = ell(cx, top_y, half_w, half_w * 0.16, 40, 0, math.pi)[::-1] + \
          [(cx - half_w * 0.98, top_y + 6), (cx - half_w * 0.6, top_y + half_w * 0.42), (cx + half_w * 0.6, top_y + half_w * 0.42),
           (cx + half_w * 0.98, top_y + 6)]
    body = [(cx - half_w, top_y)] + bezier_pts((cx - half_w, top_y), (cx, top_y + half_w * 0.85), (cx + half_w, top_y), 24)
    ink(c, body, (0.92, 0.9, 0.86), 5, seed)
    stroke(c, bezier_pts((cx - half_w * 0.8, top_y + half_w * 0.12), (cx, top_y + half_w * 0.5), (cx + half_w * 0.8, top_y + half_w * 0.12), 20),
           2.4, seed + 1, (0.3, 0.45, 0.75))
    for k in range(5):
        fx = cx - half_w * 0.5 + k * half_w * 0.25
        ink(c, ell(fx, top_y + half_w * 0.2, 10, 10, 14), (0.3, 0.45, 0.75), 2, seed + 2 + k)
    ink(c, ell(cx, top_y, half_w, half_w * 0.16, 40, 0, math.pi), None, 4, seed + 9, closed=False)


def kid_hand(c, x, y, sc, seed, from_top=True, grip=False):
    """The neto's arm (striped sleeve, no face)."""
    sleeve = [(x - 55 * sc, y - 90 * sc), (x + 55 * sc, y - 90 * sc), (x + 75 * sc, -400), (x - 75 * sc, -400)]
    ink(c, sleeve, (0.86, 0.4, 0.35), 4, seed)
    c.save(); jitter_path(c, sleeve, 0.2, seed); c.clip()
    for k in range(12):
        c.set_source_rgba(0.95, 0.93, 0.88, 0.95); c.rectangle(x - 120 * sc, y - 120 * sc - k * 60 * sc, 240 * sc, 26 * sc); c.fill()
    c.restore()
    ink(c, sleeve, None, 4, seed)
    ink(c, ell(x, y - 30 * sc, 52 * sc, 62 * sc, 30), (0.95, 0.8, 0.68), 4, seed + 1)
    for k in range(4):
        fx = x - 33 * sc + k * 22 * sc
        ink(c, ell(fx, y + (18 if not grip else 4) * sc, 10 * sc, (22 if not grip else 14) * sc, 14), (0.95, 0.8, 0.68), 3, seed + 2 + k)


def kid_ear(c, seed):
    ink(c, [(-60, 300), (140, 330), (230, 520), (200, 760), (90, 880), (-60, 900)], (0.95, 0.8, 0.68), 5, seed)
    stroke(c, bezier_pts((60, 430), (170, 560), (80, 760), 14), 4, seed + 1)
    for k in range(9):
        stroke(c, [(-60 + k * 22, 300 - k * 4), (20 + k * 26, 160 + k * 8)], 4, seed + 2 + k, (0.3, 0.2, 0.15))


def vo_hand(c, x, y, sc, seed, paper=False):
    """The vó's arm entering from the right (floral sleeve), no face: she stays off screen."""
    sleeve = [(W + 60, y - 60 * sc), (x + 120 * sc, y - 50 * sc), (x + 110 * sc, y + 40 * sc), (W + 60, y + 50 * sc)]
    ink(c, sleeve, (0.62, 0.68, 0.85), 4, seed)
    r = random.Random(seed)
    for _ in range(10):
        fx, fy = r.uniform(x + 130 * sc, W), r.uniform(y - 40 * sc, y + 30 * sc)
        c.set_source_rgb(0.95, 0.93, 0.85); c.arc(fx, fy, 6 * sc, 0, 7); c.fill()
    ink(c, ell(x + 60 * sc, y, 64 * sc, 44 * sc, 30), (0.93, 0.78, 0.66), 4, seed + 1)
    for k in range(3):
        ink(c, ell(x + 8 * sc, y - 26 * sc + k * 24 * sc, 26 * sc, 11 * sc, 16), (0.93, 0.78, 0.66), 3, seed + 2 + k)
    if paper:
        ink(c, [(x - 150 * sc, y - 130 * sc), (x + 10 * sc, y - 140 * sc), (x + 20 * sc, y + 90 * sc), (x - 140 * sc, y + 100 * sc)],
            (1, 0.99, 0.95), 3, seed + 9)
        htext(c, "CEIA", x - 65 * sc, y - 80 * sc, 34 * sc, RED)


# ---------------------------------------------------------------- shot layouts
def layout(shot, edge):
    typ, chars = shot["type"], shot.get("chars", [])
    if typ == "close":
        n = chars[0]; w, h = SIZE[n]
        sc = min(520 / w, 600 / h)
        return [(n, 360, edge + (60 if shot.get("angle") == "low" else 0), sc)]
    if typ == "xclose":
        n = chars[0]; w, h = SIZE[n]
        sc = 1250 / w
        return [(n, 360, 640 + h * sc * 0.52, sc)]
    if typ == "two":
        out = []
        for i, n in enumerate(chars):
            w, h = SIZE[n]; sc = min(290 / w, 470 / h)
            out.append((n, 200 + i * 320, edge, sc))
        return out
    if typ in ("group", "door", "squeeze"):
        unit = sum(SIZE[n][0] for n in chars) + 4 * (len(chars) - 1)
        sc = {"group": min(2.1, 640 / unit), "door": min(2.0, 660 / unit), "squeeze": max(1.75, 900 / unit)}[typ]
        widths = [SIZE[n][0] * sc for n in chars]
        gap = {"group": 4, "door": 4, "squeeze": -70}[typ]
        total = sum(widths) + gap * (len(chars) - 1)
        x = 360 - total / 2
        out = []
        for n, wd in zip(chars, widths):
            out.append((n, x + wd / 2, edge, sc)); x += wd + gap
        return out
    if typ == "held":
        n = chars[0]; w, h = SIZE[n]; sc = min(420 / w, 560 / h)
        return [(n, 360, 1000, sc)]
    if typ == "phone":
        n = chars[0]; w, h = SIZE[n]; sc = min(460 / w, 650 / h)
        return [(n, 420, 1120, sc)]
    return []


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("timeline"); ap.add_argument("mix"); ap.add_argument("out")
    ap.add_argument("--episode", required=True); ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--frames", default="")
    a = ap.parse_args()
    ep = json.loads(Path(a.episode).read_text())
    tl = json.loads(Path(a.timeline).read_text())
    script = [l for l in ep["lines"] if "text" in l]
    for l, sl in zip([l for l in tl if "who" in l], script):
        l.setdefault("tone", sl.get("tone") or "")
    import house2d as HZ
    ALL = {**SIZE, **HZ.SIZE}
    env, dur = envelope(a.mix, a.fps)
    t_end = tl[-1]["end"] + 0.4
    outro = 3.0 if any(s_["seg"] == "outro" for s_ in ep["shots"]) else 1.2
    total = max(dur, t_end) + outro
    nf = int(total * a.fps)
    # resolve shots to absolute times
    shots = []
    for s in ep["shots"]:
        if s["seg"] == "outro":
            st0 = t_end
        else:
            g = tl[s["seg"]]
            st0 = g["start"] + s.get("from", 0) * (g["end"] - g["start"])
        shots.append({**s, "start": st0})
    shots[0]["start"] = 0
    for i, s in enumerate(shots):
        s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else total
    paper = paper_surface()
    cache = {}

    def bg(i):
        if i not in cache:
            s = shots[i]
            if s.get("type") == "kitchen":
                cache[i] = (bg_kitchen(paper), 1240)
            elif s.get("type") == "list":
                cache[i] = (bg_kitchen(paper, close=True), 1240)
            elif ep.get("scene") == "sala":
                cache[i] = HZ.bg_sala(paper, s.get("angle", "front"), 100 + i)
            else:
                cache[i] = bg_shelf(paper, s.get("angle", "front"), 100 + i,
                                    "table" if ep.get("scene") == "fruteira" else "fridge")
        return cache[i]

    sfx = Path(a.out).with_suffix(".sfx.wav")
    build_sfx(sfx, total, [g for g in tl if g.get("event") in ("door", "hand_pass", "hand_grab")], t_end)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-i", str(a.mix), "-i", str(sfx), "-filter_complex",
                           f"[1:a]apad=pad_dur={outro + 1}[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", str(a.out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    lines = [g for g in tl if "who" in g]
    blinks = {n: sorted(random.Random(k).uniform(0.3, total) for _ in range(int(total / 2.3))) for k, n in enumerate(SIZE)}
    rng = range(nf)
    if a.frames:
        f0, f1 = map(int, a.frames.split(":")); rng = range(f0, f1)
    for fi in rng:
        t = fi / a.fps
        si = max(i for i, s in enumerate(shots) if s["start"] <= t + 1e-6)
        shot = shots[si]
        u = (t - shot["start"]) / max(0.1, shot["end"] - shot["start"])
        lt = t - shot["start"]
        cur = next((g for g in lines if g["start"] - 0.05 <= t <= g["end"] + 0.08), None)
        speaker = cur["who"] if cur else None
        e = float(env[fi]) if fi < len(env) else 0.0
        boil = (fi // 3) % 3
        # camera: slow push + punch-in on hits + tilt
        zoom = 1.0 + 0.06 * ease(u)
        if shot.get("fx") == "!!" and lt < 0.18:
            zoom += 0.12 * (1 - lt / 0.18)
        if shot.get("type", "place") == "squeeze":
            zoom += 0.01 * math.sin(t * 40)
        loud = cur and set(q.strip() for q in cur.get("tone", "").split(",")) & {"shouts", "angry", "offended", "crying", "screaming"}
        if loud and t - cur["start"] < 0.25:
            zoom += 0.1 * (1 - (t - cur["start"]) / 0.25)
        rot = {"tilt": -0.11}.get(shot.get("angle"), 0.0)
        c.identity_matrix()
        sh = 6 * e if loud else 0
        c.translate(W / 2 + random.uniform(-sh, sh), H / 2 + random.uniform(-sh, sh)); c.rotate(rot); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
        bsurf, edge = bg(si)
        c.set_source_surface(bsurf, -M, -M); c.paint()
        typ = shot.get("type", "place")
        if typ in ("kitchen", "list"):
            if typ == "kitchen":
                reach = ease(min(1, lt / 1.6))
                vo_hand(c, 330 + 260 * (1 - reach), 600, 1.0, 300 + boil)
            if typ == "list" and lt > 1.0:
                p = ease((lt - 1.0) / 0.5)
                c.identity_matrix()
                c.set_source_rgba(*PAPER, 0.92); c.rectangle(0, 1140, W, 140); c.fill()
                htext(c, "CONTINUA...", W / 2, 1225 + 30 * (1 - p), 72, RED)
        else:
            extra = {}
            if "place" in shot:
                L = [(q["n"], q["x"], q["y"], q["sc"]) for q in shot["place"]]
                extra = {q["n"]: q for q in shot["place"]}
            else:
                L = layout(shot, edge)
            for prop in shot.get("props", []):
                if prop == "sofa":
                    HZ.prop_sofa(c, edge, 400 + boil)
                elif prop == "tv":
                    HZ.prop_tv(c, edge, t, 420 + boil)
                elif prop == "rug":
                    HZ.prop_rug(c, edge, 440 + boil)
            fruit = ep.get("scene") == "fruteira" and typ in ("group", "two", "close", "squeeze")
            if fruit:
                span = (max(x + ALL[n][0] * sc / 2 for n, x, _, sc in L) - min(x - ALL[n][0] * sc / 2 for n, x, _, sc in L))
                bhw = max(span / 2 + 50, 300) if typ != "close" else 470
                btop = edge - (80 if typ != "close" else 70)
                bowl(c, 360, btop, bhw, 600 + boil, front=False)
            # the neto's hand
            hx = hy = None
            grab_dy = 0.0
            if shot.get("hand") == "pass":
                hx, hy = -160 + 1040 * ease(u), edge - 380 + 40 * math.sin(u * math.pi)
            elif shot.get("hand") == "grab":
                tx = next((x for n, x, _, _ in L if n == shot.get("grab")), 360)
                if u < 0.45:
                    hx, hy = tx + 300 * (1 - ease(u / 0.45)), edge - 520 + 230 * ease(u / 0.45)
                else:
                    grab_dy = 1500 * ease((u - 0.45) / 0.55)
                    hx, hy = tx, edge - 290 - grab_dy
            xs = {n: x for n, x, _, _ in L}
            if shot.get("fx") == "rays":
                n, x, yb, sc = L[0]
                fx_rays(c, x, yb - ALL[n][1] * sc * 0.7, 120, t, 500)
            if typ == "phone":
                kid_ear(c, 900 + boil)
            for k, (n, x, yb, sc) in enumerate(L):
                ph = k * 1.9
                st = {"t": t, "squash": 0.025 * math.sin(t * 2.6 + ph), "tilt": 0.02 * math.sin(t * 1.4 + ph), "look": (0, 0)}
                for bl in blinks.get(n, []):
                    if 0 <= t - bl < 0.14:
                        st["blink"] = 1 - abs((t - bl) / 0.07 - 1)
                mood = shot.get("mood", {}).get(n, "")
                look = shot.get("look")
                if look == "up":
                    st["look"] = (0.6, -0.95)
                elif look == "right":
                    st["look"] = (1, 0)
                elif look == "each" and len(L) == 2:
                    st["look"] = (1, 0) if k == 0 else (-1, 0)
                elif look == "scan":
                    st["look"] = (math.sin(lt * 2.2), 0.1)
                elif (look == "hand" or shot.get("hand")) and hx is not None:
                    st["look"] = (max(-1, min(1, (hx - x) / 220)), -0.8)
                elif speaker in xs and speaker != n:
                    st["look"] = (max(-1, min(1, (xs[speaker] - x) / 200)), 0)
                elif speaker == "vo":
                    st["look"] = (0.8, -0.7)
                if n == speaker:
                    tags = [q.strip() for q in cur.get("tone", "").split(",") if q.strip()]
                    T = set(tags)
                    if T & {"crying", "disappointed", "sobbing"}:
                        mood = "sad"
                    elif T & {"offended", "angry", "furious"} or shot.get("fx") == "steam":
                        mood = "angry"
                    elif "shouts" in T and not mood:
                        mood = "shouts"
                    elif "laughs" in T:
                        mood = "excited"
                    else:
                        mood = mood or (tags[0] if tags else "")
                    lt2 = t - cur["start"]
                    st["mouth"] = min(1.0, e * 1.1)
                    st["squash"] += 0.06 * e
                    st["hop"] = 5 * e * sc
                    st["loud"] = bool(T & {"shouts", "angry", "offended", "crying", "screaming"})
                    if T & {"gasps", "shouts", "screaming"}:
                        p_ = min(1, lt2 / 0.45)
                        st["hop"] += 60 * sc * math.sin(p_ * math.pi) if p_ < 1 else 0
                        st["arms"] = "up"; st["eyes_big"] = 1.3
                    if "excited" in T and "shouts" not in T:
                        st["hop"] += 16 * sc * abs(math.sin(lt2 * 7)); st["arms"] = "wave"
                    if "laughs" in T:
                        st["hop"] += 12 * sc * abs(math.sin(lt2 * 16)); st["tilt"] += 0.08 * math.sin(lt2 * 16); st["arms"] = "up"
                    if "dramatically" in T:
                        st["arms"] = "up"; st["tilt"] += 0.07 * math.sin(t * 3)
                    if "whispers" in T:
                        st["arms"] = "mouth"; st["tilt"] += 0.07
                    if "nervous" in T:
                        st["tilt"] += 0.03 * math.sin(t * 38)
                    if "sarcastic" in T:
                        st["arms"] = "hips"
                    if mood == "sad":
                        st["squash"] += 0.08; st["tilt"] += 0.05 * math.sin(t * 9); st["arms"] = "up" if "crying" in T else "down"
                    if mood == "angry":
                        st["tilt"] += 0.05 * math.sin(t * 30); st["arms"] = "up"
                elif mood == "excited":
                    st["hop"] = 12 * sc * abs(math.sin(t * 6 + ph)); st["arms"] = "wave"
                elif mood == "sarcastic":
                    st["arms"] = "hips"; st["look"] = (0.3, -1) if int(t * 2) % 2 else st["look"]
                elif mood == "disappointed":
                    mood = "sad"; st["squash"] += 0.06
                if typ == "squeeze":
                    st["squash"] = (0.18 if k % 2 else -0.12) + 0.03 * math.sin(t * 30 + k); mood = mood or "nervous"
                    st["tilt"] = 0.08 * (1 if k % 2 else -1)
                if typ == "door":
                    st["squash"] = -0.12; mood = "gasps"; st["eyes_big"] = 1.3; st["look"] = (0.9, -0.3)
                if speaker == "vo" and n != speaker and not mood:
                    mood = "nervous" if n in ("pote", "limao", "banana") else "curious"
                if shot.get("hand") and n != shot.get("grab") and not mood:
                    mood = "nervous"
                st["mood"] = mood
                if shot.get("lean") == n:
                    st["tilt"] += 0.16; st["arms"] = "mouth"; st["mood"] = "whispers"
                ex_ = extra.get(n, {})
                if ex_.get("tilt") is not None:
                    st["tilt"] += ex_["tilt"]
                if ex_.get("mood") and n != speaker:
                    st["mood"] = ex_["mood"]
                if ex_.get("arms") and n != speaker:
                    st["arms"] = ex_["arms"]
                xx = x
                anim = ex_.get("anim")
                if anim == "lift":
                    yb = yb - 520 * ease(u); st["tilt"] += 0.25 * ease(u); st["mood"] = "gasps"
                elif anim == "fall":
                    q = min(1, u / 0.7)
                    xx = x + 260 * q
                    yb = yb - 520 * math.sin(q * math.pi) * (1 - 0.3 * q)
                    st["tilt"] += q * 1.7 + 0.2 * math.sin(t * 20) * (q < 1)
                    st["mood"] = "dramatically" if q < 1 else "sad"
                    if q >= 1:
                        st["arms"] = "down"
                elif anim == "tap":
                    for k0 in (0.25, 0.55):
                        if 0 <= u - k0 < 0.12:
                            st["squash"] = 0.25 * (1 - (u - k0) / 0.12); st["mood"] = "gasps"
                    if u > 0.7:
                        st["mood"] = "excited"
                x = xx
                yb2 = yb
                if shot.get("grab") == n:
                    yb2 = yb - grab_dy
                    st["mood"] = "excited" if grab_dy > 0 else "gasps"; st["arms"] = "up" if grab_dy > 0 else st.get("arms", "down")
                if typ == "phone":
                    st["tilt"] += -0.32
                if typ == "held":
                    st["tilt"] += 0.05 * math.sin(t * 5)
                drawer = HZ.draw_obj if HZ.is_mine(n) else draw_char
                top, w2, h2 = drawer(c, n, x, yb2, sc, st, seed=200 * k + 31 * boil)
                if anim == "fall" and u > 0.75:  # tiny white flag of surrender
                    stroke(c, [(x + 30, yb2 - 20), (x + 30, yb2 - 140)], 3, 77)
                    ink(c, [(x + 30, yb2 - 140), (x + 90, yb2 - 125), (x + 30, yb2 - 105)], (1, 1, 1), 2, 78)
                if anim == "tap":
                    hu = None
                    for k0 in (0.25, 0.55):
                        if -0.12 <= u - k0 < 0.12:
                            hu = abs(u - k0) / 0.12
                    vo_hand(c, x + 120 + 60 * (hu if hu is not None else 1), top - 40 - 80 * (hu if hu is not None else 1), 1.0, 330 + boil)
                    if hu is not None and hu < 0.5:
                        htext(c, "TUM!", x - 170, top + 40, 64, RED)
                if shot.get("fx") == "!!" and n == speaker:
                    fx_bang(c, x + w2 * 0.42, top - 10, min(2.2, sc * 0.9), lt, 700 + boil)
                if (shot.get("fx") == "sweat" and (typ != "squeeze" or k % 2 == 0)) or st["mood"] == "nervous":
                    fx_sweat(c, x + w2 * 0.38, top + 8, min(2.5, sc * 0.8), t, 800 + k + boil)
            if fruit:
                bowl(c, 360, btop, bhw, 600 + boil, front=True)
            if hx is not None:
                kid_hand(c, hx, hy, 1.15, 950 + boil, grip=shot.get("hand") == "grab" and u >= 0.45)
            if typ in ("held", "phone"):
                n, x, yb, sc = L[0]
                c.save(); c.translate(0, 2 * (yb + 40)); c.scale(1, -1)
                kid_hand(c, x + (60 if typ == "phone" else 0), yb + 40, 1.6, 960 + boil, grip=True)
                c.restore()
            if shot.get("fx") == "speed":
                c.save(); c.identity_matrix(); fx_speed(c, t, 990); c.restore()
            if shot.get("fx") == "hearts":
                for k0 in range(6):
                    hx_ = 360 + 230 * math.cos(k0 * 1.1 + t)
                    hy_ = 700 - ((t * 120 + k0 * 90) % 500)
                    heart(c, hx_, hy_, 34, (0.88, 0.35, 0.4), 990 + k0)
            if shot.get("fx") == "confetti":
                fx_confetti(c, t, 900)
            if shot.get("fx") == "balloon":
                fx_balloon(c, t, 950 + boil)
            if typ == "door":  # door light + the vó's hand with the list
                p = min(1, lt / 1.2)
                c.identity_matrix()
                c.move_to(W, 0); c.line_to(W - 520 * p, 0); c.line_to(W - 260 * p, H); c.line_to(W, H); c.close_path()
                c.set_source_rgba(1, 0.93, 0.7, 0.55 * math.sin(min(1, lt / 1.6) * math.pi) + 0.15); c.fill()
                vo_hand(c, 470 + 120 * (1 - ease(p)), 420, 1.0, 330 + boil, paper=True)
        # ---- overlay text (screen space)
        c.identity_matrix()
        c.select_font_face(HAND); c.set_font_size(18); c.set_source_rgba(0.45, 0.4, 0.35, 0.8)
        c.move_to(W - 210, 72); c.show_text("@geladeiradavo")
        thesis = ep.get("thesis")
        y0 = 150
        if thesis and t < 6.5:
            htext(c, thesis[0], W / 2, 150, 44, INK)
            htext(c, thesis[1], W / 2, 202, 44, RED)
            y0 = 268
        if cur and typ not in ("list",):
            who_in = speaker in [n for n in shot.get("chars", [])] + [q["n"] for q in shot.get("place", [])]
            txt = cur["text"] if who_in else f"{NAMES.get(speaker, speaker.upper())}: {cur['text']}"
            col = RED if speaker == "vo" else BLUE
            lns = hwrap(c, txt, 32, W - 110)[:3]
            c.set_source_rgba(*PAPER, 0.88)
            jitter_path(c, rrect(30, y0 - 38, W - 60, 40 * len(lns) + 20, 16), 0.8, 5); c.fill()
            for j, ln in enumerate(lns):
                htext(c, ln, W / 2, y0 + j * 40, 32, col)
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print(f"done {a.out} {total:.1f}s {nf} frames, {len(shots)} shots")


if __name__ == "__main__":
    main()

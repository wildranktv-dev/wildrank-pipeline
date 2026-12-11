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
INK = (0.17, 0.13, 0.11)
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
}
SIZE = {"pote": (190, 200), "ovo": (95, 135), "limao": (125, 105), "tomate": (125, 115), "garrafa": (90, 260)}
NAMES = {"garrafa": "REFRI", "limao": "LIMÃO", "vo": "VÓ", "pote": "POTE", "ovo": "OVO", "tomate": "TOMATE"}


# ---------------------------------------------------------------- ink helpers (double wobbly stroke = hand drawn)
def ink(c, pts, fill=None, lw=4.0, seed=1, closed=True, color=INK, amp=1.1):
    if fill is not None:
        jitter_path(c, pts, amp * 0.4, seed, closed)
        c.set_source_rgba(*fill) if len(fill) == 4 else c.set_source_rgb(*fill)
        c.fill()
    for k in range(2):
        jitter_path(c, pts, amp, seed + 13 * k, closed)
        c.set_source_rgb(*color)
        c.set_line_width(lw if k == 0 else lw * 0.45)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()


def stroke(c, pts, lw=4.0, seed=1, color=INK, amp=0.8):
    ink(c, pts, None, lw, seed, False, color, amp)


def hatch(c, pts, x0, x1, y0, y1, step, seed, alpha=0.3):
    """Diagonal hatching inside a shape, between x0..x1 (the shadow side)."""
    c.save()
    jitter_path(c, pts, 0.3, seed); c.clip()
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    r = random.Random(seed)
    c.set_source_rgba(*INK, alpha); c.set_line_width(1.6)
    x = x0 - (y1 - y0)
    while x < x1:
        c.move_to(x + r.uniform(-1, 1), y1); c.line_to(x + (y1 - y0) * 0.7 + r.uniform(-2, 2), y0); c.stroke()
        x += step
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


def bg_shelf(paper, angle, seed):
    """Fridge interior reduced to essentials: back wall ribs + glass shelf with tiles in perspective."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, H + 2 * M)
    c = cairo.Context(s)
    c.set_source_surface(paper); c.paint()
    c.translate(M, M)
    hz, vx, edge = {"low": (1080, 360, 1180), "front": (900, 360, 1090), "high": (330, 360, 1060),
                    "tilt": (900, 300, 1090)}[angle]
    # wall ribs (converge slightly upward on low angle)
    for i in range(-3, 11):
        x = i * 90
        top_x = 360 + (x - 360) * (0.55 if angle == "low" else 1.0)
        stroke(c, [(x, min(hz, edge)), (top_x, -M)], 1.6, seed + i, (0.55, 0.62, 0.7), 0.6)
    # shelf surface with perspective tiles (like the reference's board)
    c.set_source_rgba(0.82, 0.88, 0.92, 0.55)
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
            c.set_source_rgba(0.45, 0.52, 0.6, 0.14); c.fill()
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
    er = 25 * sc * st.get("eyes_big", 1.0)
    dx = 33 * sc
    mood = st.get("mood", "")
    lw = max(2.0, 3.2 * sc ** 0.6)
    for side in (-1, 1):
        ex, ey = cx + side * dx, cy
        ink(c, ell(ex, ey, er, er * 1.12, 30), (1, 0.99, 0.96), lw, seed + side, amp=0.6)
        lx, ly = st.get("look", (0, 0))
        px, py = ex + lx * er * 0.4, ey + ly * er * 0.32
        c.set_source_rgb(*INK); c.arc(px, py, er * 0.5, 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(px + er * 0.18, py - er * 0.2, er * 0.14, 0, 7); c.fill()
        lid = max(st.get("blink", 0), {"sarcastic": 0.45, "nervous": 0.15, "whispers": 0.3}.get(mood, 0))
        if lid > 0.02:
            c.save(); c.arc(ex, ey, er * 1.15, 0, 7); c.clip()
            c.rectangle(ex - er * 1.3, ey - er * 1.3, er * 2.6, er * 2.6 * lid); c.set_source_rgb(*skin); c.fill()
            c.restore()
            yl = ey - er * 1.3 + er * 2.6 * lid
            stroke(c, [(ex - er * 1.05, yl), (ex + er * 1.05, yl)], lw, seed + 5, amp=0.4)
        by = ey - er * 1.5
        tilt = {"sarcastic": 0.3 * side, "nervous": -0.4 * side, "dramatically": -0.3 * side, "shouts": 0.4 * side,
                "curious": -0.25 * side, "whispers": 0.15 * side, "excited": -0.15 * side}.get(mood, 0)
        if mood == "sarcastic" and side == 1:
            by -= 9 * sc; tilt = -0.3
        bl = er * 0.85
        stroke(c, [(ex - bl, by + tilt * bl * side), (ex + bl, by - tilt * bl * side)], lw * 1.5, seed + 7, amp=0.5)
    mx, my = cx, cy + 55 * sc
    m = st.get("mouth", 0)
    if m > 0.08 or mood in ("gasps", "shouts"):
        oh = max(m, 0.5 if mood in ("gasps", "shouts") else 0) * 36 * sc
        ow = (15 + 12 * (mood in ("excited", "shouts", "cheerfully", "dramatically"))) * sc + oh * 0.25
        ink(c, ell(mx, my, ow, oh * 0.5 + 3, 26), (0.45, 0.12, 0.12), lw, seed + 9, amp=0.5)
        if oh > 10:
            c.set_source_rgb(0.86, 0.45, 0.45); c.arc(mx, my + oh * 0.28, ow * 0.5, 0, math.pi); c.fill()
    elif mood in ("nervous", "whispers"):
        stroke(c, [(mx - 22 * sc, my), (mx - 11 * sc, my - 7 * sc), (mx, my), (mx + 11 * sc, my - 7 * sc), (mx + 22 * sc, my)],
               lw, seed + 11, amp=0.4)
    elif mood == "sarcastic":
        stroke(c, [(mx - 18 * sc, my + 2 * sc), (mx + 20 * sc, my - 7 * sc)], lw, seed + 11, amp=0.4)
    else:
        stroke(c, bezier_pts((mx - 22 * sc, my - 4 * sc), (mx, my + 15 * sc), (mx + 22 * sc, my - 4 * sc), 8), lw, seed + 11, amp=0.4)


def arm(c, sx, sy, ex, ey, sc, seed, bend):
    lw = max(2.0, 3.0 * sc ** 0.6)
    stroke(c, bezier_pts((sx, sy), ((sx + ex) / 2, (sy + ey) / 2 + bend * sc), (ex, ey), 10), lw, seed, amp=0.6)
    ink(c, ell(ex, ey, 10 * sc, 10 * sc, 16), (1, 0.99, 0.96), lw, seed + 1, amp=0.5)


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
        arm(c, sx, ay, ex, ey, sc, seed + 20 + side, 22 * side if ap != "up" else -18)
    if name == "pote":
        body = rrect(x - w2 / 2, top + 22 * sc, w2, h2 - 22 * sc, 26 * sc)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.22, x + w2 / 2 + 4, top, yb, 9 * sc ** 0.7, seed + 2)
        ink(c, rrect(x - w2 / 2 - 9 * sc, top, w2 + 18 * sc, 40 * sc, 14 * sc), F["lid"], lw, seed + 1)
        face(c, x, top + h2 * 0.44, sc, st, seed + 3, F["body"])
    elif name == "ovo":
        body = egg(x, top + h2 / 2, w2 / 2, h2 / 2)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.18, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        face(c, x, top + h2 * 0.5, sc * 0.62, st, seed + 3, F["body"])
    elif name == "limao":
        body = ell(x, top + h2 / 2, w2 / 2, h2 / 2, 50, rot=-0.12)
        ink(c, body, F["body"], lw, seed)
        ink(c, [(x - w2 / 2, top + h2 * 0.5), (x - w2 / 2 - 20 * sc, top + h2 * 0.45), (x - w2 / 2 - 2, top + h2 * 0.38)], F["body"], lw * 0.8, seed + 1)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        face(c, x + 4 * sc, top + h2 * 0.48, sc * 0.66, st, seed + 3, F["body"])
    elif name == "tomate":
        body = ell(x, top + h2 / 2 + 5 * sc, w2 / 2, h2 / 2 - 4 * sc, 50)
        ink(c, body, F["body"], lw, seed)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 8 * sc ** 0.7, seed + 2)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.55
            ink(c, [(x, top + 12 * sc), (x + 36 * sc * math.cos(a), top + 12 * sc + 16 * sc * math.sin(a) + 12 * sc),
                    (x + 8 * sc * math.cos(a + 0.4), top + 16 * sc)], F["leaf"], lw * 0.8, seed + 4 + k)
        face(c, x, top + h2 * 0.53, sc * 0.68, st, seed + 3, F["body"])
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
        face(c, x, top + h2 * 0.4, sc * 0.58, st, seed + 3, F["body"])
    c.restore()
    return top, w2, h2


# ---------------------------------------------------------------- effects drawn in ink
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
        sc = {"group": 1.12, "door": 1.15, "squeeze": 1.75}[typ]
        widths = [SIZE[n][0] * sc for n in chars]
        gap = {"group": 4, "door": 4, "squeeze": -70}[typ]
        total = sum(widths) + gap * (len(chars) - 1)
        x = 360 - total / 2
        out = []
        for n, wd in zip(chars, widths):
            out.append((n, x + wd / 2, edge, sc)); x += wd + gap
        return out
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
    env, dur = envelope(a.mix, a.fps)
    t_end = tl[-1]["end"] + 0.4
    outro = 3.0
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
            if s["type"] == "kitchen":
                cache[i] = (bg_kitchen(paper), 1240)
            elif s["type"] == "list":
                cache[i] = (bg_kitchen(paper, close=True), 1240)
            else:
                cache[i] = bg_shelf(paper, s.get("angle", "front"), 100 + i)
        return cache[i]

    sfx = Path(a.out).with_suffix(".sfx.wav")
    build_sfx(sfx, total, [g for g in tl if g.get("event") == "door"], t_end)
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
        if shot["type"] == "squeeze":
            zoom += 0.01 * math.sin(t * 40)
        rot = {"tilt": -0.11}.get(shot.get("angle"), 0.0)
        c.identity_matrix()
        c.translate(W / 2, H / 2); c.rotate(rot); c.scale(zoom, zoom); c.translate(-W / 2, -H / 2)
        bsurf, edge = bg(si)
        c.set_source_surface(bsurf, -M, -M); c.paint()
        typ = shot["type"]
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
            L = layout(shot, edge)
            xs = {n: x for n, x, _, _ in L}
            if shot.get("fx") == "rays":
                n, x, yb, sc = L[0]
                fx_rays(c, x, yb - SIZE[n][1] * sc * 0.7, 120, t, 500)
            for k, (n, x, yb, sc) in enumerate(L):
                ph = k * 1.9
                st = {"t": t, "squash": 0.025 * math.sin(t * 2.6 + ph), "tilt": 0.02 * math.sin(t * 1.4 + ph), "look": (0, 0)}
                for b in blinks[n]:
                    if 0 <= t - b < 0.14:
                        st["blink"] = 1 - abs((t - b) / 0.07 - 1)
                mood = shot.get("mood", {}).get(n, "")
                look = shot.get("look")
                if look == "up":
                    st["look"] = (0.7, -0.9)
                elif look == "right":
                    st["look"] = (1, 0)
                elif look == "each" and len(L) == 2:
                    st["look"] = (1, 0) if k == 0 else (-1, 0)
                elif look == "scan":
                    st["look"] = (math.sin(lt * 2.2) * 1.0, 0.1)
                elif speaker in xs and speaker != n:
                    st["look"] = (max(-1, min(1, (xs[speaker] - x) / 200)), 0)
                elif speaker == "vo":
                    st["look"] = (0.8, -0.7)
                if n == speaker:
                    tone = cur.get("tone", "")
                    mood = mood or tone
                    st["mouth"] = min(1.0, e * 1.1)
                    st["squash"] += 0.05 * e
                    st["hop"] = 5 * e * sc
                    if tone in ("gasps", "shouts"):
                        p = min(1, (t - cur["start"]) / 0.45)
                        st["hop"] += 60 * sc * math.sin(p * math.pi) if p < 1 else 0
                        st["arms"] = "up"; st["eyes_big"] = 1.25
                    elif tone == "excited":
                        st["hop"] += 16 * sc * abs(math.sin((t - cur["start"]) * 7)); st["arms"] = "wave"
                    elif tone == "dramatically":
                        st["arms"] = "up"; st["tilt"] += 0.07 * math.sin(t * 3)
                    elif tone == "whispers":
                        st["arms"] = "mouth"; st["tilt"] += 0.07
                    elif tone == "nervous":
                        st["tilt"] += 0.03 * math.sin(t * 38)
                    elif tone == "sarcastic":
                        st["arms"] = "hips"
                elif mood == "excited":
                    st["hop"] = 12 * sc * abs(math.sin(t * 6 + ph)); st["arms"] = "wave"
                elif mood == "sarcastic":
                    st["arms"] = "hips"; st["look"] = (0.3, -1) if int(t * 2) % 2 else st["look"]
                if typ == "squeeze":
                    st["squash"] = (0.18 if k % 2 else -0.12) + 0.03 * math.sin(t * 30 + k); mood = mood or "nervous"
                    st["tilt"] = 0.08 * (1 if k % 2 else -1)
                if typ == "door":
                    p = (t - shot["start"]) / max(0.1, shot["end"] - shot["start"])
                    st["squash"] = -0.12; mood = "gasps"; st["eyes_big"] = 1.3; st["look"] = (0.9, -0.3)
                if speaker == "vo" and n != speaker and not mood:
                    mood = "nervous" if n in ("pote", "limao") else "curious"
                st["mood"] = mood
                if shot.get("lean") == n:
                    st["tilt"] += 0.16; st["arms"] = "mouth"; st["mood"] = "whispers"
                top, w2, h2 = draw_char(c, n, x, yb, sc, st, seed=200 * k + 31 * boil)
                if shot.get("fx") == "!!" and n == speaker:
                    fx_bang(c, x + w2 * 0.42, top - 10, min(2.2, sc * 0.9), lt, 700 + boil)
                if (shot.get("fx") == "sweat" and (typ != "squeeze" or k % 2 == 0)) or st["mood"] == "nervous":
                    fx_sweat(c, x + w2 * 0.38, top + 8, min(2.5, sc * 0.8), t, 800 + k + boil)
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
            who_in = speaker in [n for n in shot.get("chars", [])]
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

#!/usr/bin/env python3
"""Hoot & Zip — "Real-Life Powers" mini-series (owner, 14/12/2026: shorts comparing animals with the powers of the
heroes of the film releasing on 18/12). Original animal drawings only, in the same hand-drawn style as design_duel.py.
No film character, costume, logo or prop is ever drawn: the heroes exist only as words.

expr for every animal: talk, smug, proud, scared.

    python cartoon/design_powers.py out.png
"""
import math
import random
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_c as C  # noqa: E402
from design_b import INK, ell, line, shape, smooth, eye, mouth, label, paper  # noqa: E402

LW = 3.2


def _mouth(c, x, y, w, expr, seed, open_talk=True):
    kind = {"smug": "smirk", "proud": "grin", "scared": "sad"}.get(expr, "grin")
    if expr == "talk":
        mouth(c, x, y, w, "scream", seed, lw=LW, open_=0.45)
    else:
        mouth(c, x, y, w, kind, seed, lw=LW)


def eel(c, x, yb, s, expr, seed, t=0.0):
    """Electric eel (Electrophorus voltai): long olive-grey body, orange belly, sparks when proud/talk."""
    col, belly = (0.38, 0.42, 0.36), (0.95, 0.6, 0.3)
    pts = [(x - 280 * s + k * 40 * s, yb - 60 * s - 40 * s * math.sin(k * 0.7 + t * 3)) for k in range(12)]
    line(c, smooth(pts, 6, False), 70 * s, seed, INK)
    line(c, smooth(pts, 6, False), 62 * s, seed + 1, col)
    line(c, smooth([(px, py + 18 * s) for px, py in pts], 6, False), 18 * s, seed + 2, belly)
    hx, hy = pts[-1]
    head = smooth([(hx - 40 * s, hy - 40 * s), (hx + 50 * s, hy - 45 * s), (hx + 95 * s, hy - 5 * s), (hx + 60 * s, hy + 40 * s), (hx - 40 * s, hy + 38 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 3)
    C.soft(c, head, (0.1, 0.12, 0.1), 0.18)
    lid = {"smug": 0.5, "scared": 0.0}.get(expr, 0.15)
    eye(c, hx + 30 * s, hy - 18 * s, 20 * s, (0.4, 0) if expr != "scared" else (-0.5, 0), lid, -0.2 if expr == "smug" else 0, bag=False, skin=col, seed=seed + 4, lw=LW, pupil=0.3)
    _mouth(c, hx + 55 * s, hy + 18 * s, 55 * s, expr, seed + 5)
    if expr in ("proud", "talk"):
        r = random.Random(seed + int(t * 8))
        for k in range(7):  # lightning sparks along the body
            px, py = pts[r.randrange(len(pts))]
            zz = [(px, py - 40 * s)]
            for j in range(4):
                zz.append((zz[-1][0] + r.uniform(-22, 22) * s, zz[-1][1] - r.uniform(18, 30) * s))
            line(c, zz, 4, seed + 10 + k, (1.0, 0.9, 0.2))
    if expr == "scared":
        C.sweat(c, hx + 70 * s, hy - 60 * s, s, 2, seed + 9)


def glassfrog(c, x, yb, s, expr, seed, clear=0.0):
    """Glass frog: lime green back, see-through belly. clear 0..1 = how transparent (sleeping = clearer)."""
    col = (0.62, 0.86, 0.35)
    a = 1.0 - 0.75 * clear
    body = smooth([(x - 120 * s, yb), (x - 140 * s, yb - 90 * s), (x - 80 * s, yb - 170 * s), (x + 80 * s, yb - 170 * s), (x + 140 * s, yb - 90 * s), (x + 120 * s, yb)], 6)
    c.save(); c.push_group()
    shape(c, body, col, LW + 0.4, seed)
    bel = ell(x, yb - 55 * s, 80 * s, 45 * s, 24)
    shape(c, bel, (0.85, 0.93, 0.88), 2.4, seed + 1)
    # organs visible through the belly (heart red fades as it "hides" the blood)
    shape(c, ell(x - 20 * s, yb - 60 * s, 18 * s, 14 * s, 14), (0.85 - 0.3 * clear, 0.25 + 0.5 * clear, 0.3 + 0.5 * clear), 1.8, seed + 2)
    shape(c, ell(x + 25 * s, yb - 50 * s, 26 * s, 16 * s, 14), (0.75, 0.78, 0.82), 1.8, seed + 3)
    for k in range(6):
        c.set_source_rgba(0.95, 0.85, 0.4, 0.9); c.arc(x + (k - 2.5) * 38 * s, yb - 135 * s + 12 * math.sin(k) * s, 7 * s, 0, 7); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    for side in (-1, 1):  # legs + toe pads stay visible
        line(c, smooth([(x + side * 110 * s, yb - 20 * s), (x + side * 170 * s, yb - 10 * s), (x + side * 190 * s, yb)], 3, False), 18 * s, seed + 5 + side, col)
        for k in range(3):
            c.set_source_rgb(*col); c.arc(x + side * (180 + k * 14) * s, yb + 2, 8 * s, 0, 7); c.fill()
    for side in (-1, 1):  # big eyes on top, always fully visible
        shape(c, ell(x + side * 62 * s, yb - 175 * s, 40 * s, 38 * s, 24), col, LW, seed + 8 + side)
        lid = {"smug": 0.45, "scared": 0.0}.get(expr, 0.1)
        eye(c, x + side * 62 * s, yb - 178 * s, 30 * s, (0.2 * side, 0) if expr != "scared" else (-0.4, -0.2), lid, 0, bag=False, skin=col, seed=seed + 10 + side, lw=LW, pupil=0.32)
    _mouth(c, x, yb - 115 * s, 120 * s, expr, seed + 12)


def falcon(c, x, yb, s, expr, seed, dive=False):
    """Peregrine falcon: slate-blue back, barred cream chest, dark 'helmet' head, yellow beak base."""
    col, chest, helm = (0.42, 0.48, 0.6), (0.96, 0.92, 0.82), (0.2, 0.22, 0.3)
    c.save()
    if dive:
        c.translate(x, yb - 150 * s); c.rotate(0.9); c.translate(-x, -(yb - 150 * s))
    wl = 120 if not dive else 40
    for side in (-1, 1):
        shape(c, smooth([(x + side * 50 * s, yb - 200 * s), (x + side * (90 + wl) * s, yb - 230 * s), (x + side * (60 + wl * 0.9) * s, yb - 160 * s), (x + side * 60 * s, yb - 110 * s)], 4), col, LW, seed + side)
    body = smooth([(x - 70 * s, yb - 30 * s), (x - 85 * s, yb - 170 * s), (x - 55 * s, yb - 250 * s), (x + 55 * s, yb - 250 * s), (x + 85 * s, yb - 170 * s), (x + 70 * s, yb - 30 * s), (x, yb)], 6)
    shape(c, body, col, LW + 0.4, seed + 3)
    bel = ell(x, yb - 110 * s, 55 * s, 85 * s, 26)
    shape(c, bel, chest, 2.4, seed + 4)
    for k in range(5):
        line(c, [(x - 35 * s, yb - 70 * s - k * 25 * s), (x + 35 * s, yb - 70 * s - k * 25 * s)], 2, seed + 5 + k, (0.4, 0.4, 0.45))
    hy = yb - 290 * s
    head = ell(x, hy, 75 * s, 65 * s, 30)
    shape(c, head, chest, LW + 0.4, seed + 10)
    shape(c, smooth([(x - 75 * s, hy + 5 * s), (x - 70 * s, hy - 45 * s), (x, hy - 68 * s), (x + 70 * s, hy - 45 * s), (x + 75 * s, hy + 5 * s), (x + 40 * s, hy - 10 * s), (x - 40 * s, hy - 10 * s)], 4), helm, LW, seed + 11)
    for side in (-1, 1):
        shape(c, smooth([(x + side * 40 * s, hy - 10 * s), (x + side * 55 * s, hy + 45 * s), (x + side * 30 * s, hy + 40 * s)], 3), helm, 2.4, seed + 12 + side)
        lid = {"smug": 0.4, "scared": 0.0, "proud": 0.25}.get(expr, 0.1)
        shape(c, ell(x + side * 30 * s, hy - 5 * s, 22 * s, 22 * s, 16), (0.98, 0.85, 0.3), 2.2, seed + 14 + side)
        eye(c, x + side * 30 * s, hy - 5 * s, 17 * s, (0.3, 0) if expr != "scared" else (0, -0.5), lid, side * 0.25 if expr == "proud" else 0, bag=False, skin=chest, seed=seed + 16 + side, lw=LW, pupil=0.4)
    shape(c, [(x - 18 * s, hy + 18 * s), (x + 18 * s, hy + 18 * s), (x + 4 * s, hy + 52 * s)], (0.95, 0.8, 0.25), 2.4, seed + 18)
    if expr == "talk":
        shape(c, ell(x, hy + 36 * s, 10 * s, 7 * s, 10), (0.5, 0.15, 0.15), 1.8, seed + 19)
    if dive:
        for k in range(5):
            line(c, [(x - 60 * s + k * 30 * s, yb - 420 * s), (x - 60 * s + k * 30 * s, yb - 560 * s)], 3, seed + 30 + k, (1, 1, 1))
    c.restore()


def beetle(c, x, yb, s, expr, seed, pull=0.0):
    """Horned dung beetle (Onthophagus taurus): glossy black-bronze, two curved horns, six legs."""
    col, hi = (0.22, 0.2, 0.18), (0.55, 0.45, 0.3)
    for k in range(3):
        for side in (-1, 1):
            line(c, smooth([(x + side * 50 * s, yb - 60 * s - k * 30 * s), (x + side * (110 + 10 * k) * s, yb - 40 * s - k * 30 * s + 10 * pull * s), (x + side * (130 + 10 * k) * s, yb)], 3, False), 9 * s + 1, seed + k * 2 + side, INK)
    body = ell(x, yb - 90 * s, 105 * s, 80 * s, 36)
    shape(c, body, col, LW + 0.4, seed + 10)
    line(c, [(x, yb - 170 * s), (x, yb - 12 * s)], 2.2, seed + 11, (0.45, 0.4, 0.35))
    c.set_source_rgba(*hi, 0.55); c.arc(x - 40 * s, yb - 125 * s, 22 * s, 0, 7); c.fill()
    hx, hy = x, yb - 190 * s
    shape(c, ell(hx, hy, 70 * s, 50 * s, 28), col, LW + 0.4, seed + 12)
    for side in (-1, 1):  # two horns curving back
        line(c, smooth([(hx + side * 35 * s, hy - 30 * s), (hx + side * 55 * s, hy - 95 * s), (hx + side * 30 * s, hy - 130 * s)], 3, False), 12 * s + 2, seed + 13 + side, INK)
        line(c, smooth([(hx + side * 35 * s, hy - 30 * s), (hx + side * 55 * s, hy - 95 * s), (hx + side * 30 * s, hy - 130 * s)], 3, False), 8 * s, seed + 15 + side, col)
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.1)
        shape(c, ell(hx + side * 30 * s, hy - 5 * s, 22 * s, 22 * s, 16), (0.96, 0.93, 0.85), 2.2, seed + 17 + side)
        eye(c, hx + side * 30 * s, hy - 5 * s, 18 * s, (0, 0.1) if expr != "scared" else (0, -0.5), lid, side * 0.2 if expr == "proud" else 0, bag=False, skin=(0.96, 0.93, 0.85), seed=seed + 19 + side, lw=LW, pupil=0.38)
    _mouth(c, hx, hy + 28 * s, 60 * s, expr, seed + 21)
    if expr == "scared":
        C.sweat(c, hx + 70 * s, hy - 40 * s, s, 2, seed + 22)


def ironsnail(c, x, yb, s, expr, seed, glint=0.0):
    """Scaly-foot snail (Chrysomallon squamiferum): dark metallic shell, foot covered in iron-black scales."""
    shell, scale, skin = (0.3, 0.27, 0.25), (0.18, 0.18, 0.2), (0.86, 0.72, 0.6)
    foot = smooth([(x - 150 * s, yb), (x + 170 * s, yb), (x + 200 * s, yb - 40 * s), (x + 150 * s, yb - 70 * s), (x - 140 * s, yb - 60 * s)], 5)
    shape(c, foot, scale, LW + 0.4, seed)
    r = random.Random(seed)
    for k in range(18):  # the iron scales
        px, py = x - 130 * s + k * 17 * s, yb - 18 * s - r.uniform(0, 30) * s
        shape(c, [(px - 9 * s, py), (px, py - 16 * s), (px + 9 * s, py), (px, py + 8 * s)], (0.28, 0.28, 0.32), 1.4, seed + 1 + k)
    sh = ell(x - 30 * s, yb - 150 * s, 120 * s, 105 * s, 40)
    shape(c, sh, shell, LW + 0.4, seed + 30)
    line(c, [(x - 30 * s + 100 * s * math.cos(a) * (1 - a / 16), yb - 150 * s + 90 * s * math.sin(a) * (1 - a / 16)) for a in [k * 0.3 for k in range(50)]], 3, seed + 31, (0.55, 0.52, 0.5))
    c.set_source_rgba(1, 1, 1, 0.35 + 0.5 * glint); c.arc(x - 70 * s, yb - 200 * s, 18 * s, 0, 7); c.fill()
    hx, hy = x + 170 * s, yb - 90 * s
    shape(c, ell(hx, hy, 50 * s, 42 * s, 22), skin, LW, seed + 32)
    for k, side in enumerate((-1, 1)):
        line(c, [(hx + side * 18 * s, hy - 35 * s), (hx + side * 28 * s, hy - 100 * s)], 7 * s + 1, seed + 33 + k, skin)
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.1)
        shape(c, ell(hx + side * 28 * s, hy - 110 * s, 20 * s, 20 * s, 16), (0.97, 0.95, 0.9), 2.2, seed + 35 + k)
        eye(c, hx + side * 28 * s, hy - 110 * s, 16 * s, (0.2, 0.2) if expr != "scared" else (0, -0.5), lid, 0, bag=False, skin=(0.97, 0.95, 0.9), seed=seed + 37 + k, lw=LW, pupil=0.38)
    _mouth(c, hx + 10 * s, hy + 12 * s, 50 * s, expr, seed + 40)


def octopus(c, x, yb, s, expr, seed, mode="octopus", t=0.0):
    """Mimic octopus (Thaumoctopus mimicus): cream with brown bands. mode: octopus, lionfish (arms spread like
    spines), snake (two banded arms waving, the rest hidden)."""
    col, band = (0.93, 0.85, 0.72), (0.45, 0.28, 0.18)
    hx, hy = x, yb - 210 * s
    if mode == "snake":
        for k, side in enumerate((-1, 1)):
            pts = [(x + side * (40 + j * 38) * s, yb - 60 * s - 40 * s * math.sin(j * 0.9 + t * 4 + k)) for j in range(8)]
            line(c, smooth(pts, 5, False), 34 * s, seed + k, INK)
            line(c, smooth(pts, 5, False), 28 * s, seed + 2 + k, col)
            for j in range(1, 8, 2):
                c.set_source_rgb(*band); c.arc(pts[j][0], pts[j][1], 13 * s, 0, 7); c.fill()
        hy = yb - 90 * s
        shape(c, ell(x, yb - 20, 150 * s, 30 * s, 24), (0.85, 0.78, 0.6), 2.4, seed + 9)  # the burrow
    else:
        n = 8
        for k in range(n):
            a = math.pi * (0.1 + 0.8 * k / (n - 1))
            L = (230 if mode == "lionfish" else 170) * s
            ex, ey = x - math.cos(a) * L, yb - 40 * s - (math.sin(a) * L * (0.9 if mode == "lionfish" else 0.35))
            mid = ((x + ex) / 2 + 20 * s * math.sin(t * 3 + k), (yb - 60 * s + ey) / 2 + 30 * s)
            line(c, smooth([(x, yb - 90 * s), mid, (ex, ey)], 4, False), 26 * s, seed + 10 + k, INK)
            line(c, smooth([(x, yb - 90 * s), mid, (ex, ey)], 4, False), 20 * s, seed + 20 + k, col)
            for j in (0.4, 0.7):
                c.set_source_rgb(*band); c.arc(x + (ex - x) * j, yb - 90 * s + (ey - yb + 90 * s) * j, 9 * s, 0, 7); c.fill()
    mantle = smooth([(hx - 80 * s, hy + 60 * s), (hx - 90 * s, hy - 40 * s), (hx, hy - 110 * s), (hx + 90 * s, hy - 40 * s), (hx + 80 * s, hy + 60 * s)], 6)
    shape(c, mantle, col, LW + 0.4, seed + 30)
    for k in range(3):
        line(c, smooth([(hx - 70 * s, hy - 30 * s + k * 30 * s), (hx, hy - 45 * s + k * 30 * s), (hx + 70 * s, hy - 30 * s + k * 30 * s)], 3, False), 6 * s, seed + 31 + k, band)
    for side in (-1, 1):
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.1)
        shape(c, ell(hx + side * 38 * s, hy + 30 * s, 24 * s, 24 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 34 + side)
        eye(c, hx + side * 38 * s, hy + 30 * s, 19 * s, (0.3 * side, 0) if expr != "scared" else (0, -0.5), lid, side * 0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 36 + side, lw=LW, pupil=0.38)
    _mouth(c, hx, hy + 70 * s, 50 * s, expr, seed + 40)


def pangolin(c, x, yb, s, expr, seed, ball=False):
    """Pangolin: overlapping brown keratin scales, long tail, small pointed face. ball=True: rolled up."""
    col, scale, skin = (0.55, 0.38, 0.22), (0.62, 0.45, 0.28), (0.85, 0.7, 0.58)
    if ball:
        shape(c, ell(x, yb - 130 * s, 135 * s, 125 * s, 40), col, LW + 0.6, seed)
        for ring in range(4):
            for k in range(8 + ring * 3):
                a = k * 2 * math.pi / (8 + ring * 3)
                r = (110 - ring * 28) * s
                px, py = x + r * math.cos(a), yb - 130 * s + r * 0.92 * math.sin(a)
                shape(c, [(px - 16 * s, py), (px, py - 14 * s), (px + 16 * s, py), (px, py + 12 * s)], scale, 1.6, seed + ring * 20 + k)
        hx, hy = x + 30 * s, yb - 110 * s  # the face peeking out
        shape(c, ell(hx, hy, 38 * s, 30 * s, 18), skin, 2.4, seed + 99)
        eye(c, hx + 10 * s, hy - 6 * s, 13 * s, (0.4, 0), 0.3 if expr != "scared" else 0.0, 0, bag=False, skin=skin, seed=seed + 98, lw=2.6, pupil=0.42)
        return
    line(c, smooth([(x - 120 * s, yb - 60 * s), (x - 230 * s, yb - 40 * s), (x - 290 * s, yb + 0 * s)], 4, False), 60 * s, seed, INK)
    line(c, smooth([(x - 120 * s, yb - 60 * s), (x - 230 * s, yb - 40 * s), (x - 290 * s, yb + 0 * s)], 4, False), 52 * s, seed + 1, col)
    body = smooth([(x - 150 * s, yb - 20 * s), (x - 160 * s, yb - 140 * s), (x - 60 * s, yb - 220 * s), (x + 80 * s, yb - 200 * s), (x + 140 * s, yb - 110 * s), (x + 120 * s, yb - 20 * s)], 6)
    for lx in (-100, 70):
        line(c, [(x + lx * s, yb - 40 * s), (x + lx * s, yb)], 22 * s, seed + 3 + lx, skin)
    shape(c, body, col, LW + 0.6, seed + 5)
    r = random.Random(seed)
    for row in range(5):
        for k in range(7):
            px = x - 130 * s + k * 40 * s + (row % 2) * 20 * s
            py = yb - 50 * s - row * 34 * s - 18 * s * math.sin((k + 0.5) / 7 * math.pi)
            shape(c, [(px - 20 * s, py), (px, py - 18 * s), (px + 20 * s, py), (px, py + 14 * s)], scale, 1.6, seed + 10 + row * 10 + k)
    hx, hy = x + 150 * s, yb - 130 * s
    shape(c, smooth([(hx - 40 * s, hy - 40 * s), (hx + 60 * s, hy - 20 * s), (hx + 110 * s, hy + 10 * s), (hx + 50 * s, hy + 35 * s), (hx - 40 * s, hy + 40 * s)], 5), skin, LW, seed + 80)
    lid = {"smug": 0.5, "scared": 0.0, "proud": 0.3}.get(expr, 0.15)
    shape(c, ell(hx + 20 * s, hy - 8 * s, 20 * s, 20 * s, 16), (0.97, 0.95, 0.9), 2.2, seed + 81)
    eye(c, hx + 20 * s, hy - 8 * s, 16 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.97, 0.95, 0.9), seed=seed + 82, lw=LW, pupil=0.4)
    _mouth(c, hx + 70 * s, hy + 18 * s, 40 * s, expr, seed + 83)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 60 * s, s, 2, seed + 84)


def turtle(c, x, yb, s, expr, seed, field=False, t=0.0):
    """Loggerhead sea turtle: red-brown shell, yellow-tan skin, flippers. field=True: magnetic field lines + compass."""
    shell, skin = (0.62, 0.36, 0.2), (0.85, 0.7, 0.42)
    if field:
        for k in range(6):
            y0 = yb - 420 * s + k * 70 * s
            line(c, smooth([(x - 330 * s, y0 + 30 * s), (x, y0 - 20 * s + 8 * math.sin(t * 2 + k) * s), (x + 330 * s, y0 + 30 * s)], 4, False), 3, seed + 90 + k, (0.4, 0.7, 1.0))
    for side in (-1, 1):
        shape(c, smooth([(x + side * 60 * s, yb - 120 * s), (x + side * 210 * s, yb - 150 * s + 20 * math.sin(t * 3) * s), (x + side * 200 * s, yb - 110 * s), (x + side * 70 * s, yb - 80 * s)], 4), skin, LW, seed + side)
        shape(c, smooth([(x + side * 80 * s, yb - 40 * s), (x + side * 150 * s, yb - 10 * s), (x + side * 90 * s, yb - 15 * s)], 3), skin, LW, seed + 3 + side)
    sh = ell(x, yb - 90 * s, 150 * s, 100 * s, 40)
    shape(c, sh, shell, LW + 0.6, seed + 6)
    for k in range(5):
        shape(c, ell(x - 80 * s + k * 40 * s, yb - 100 * s + (k % 2) * 30 * s, 26 * s, 22 * s, 6), (0.7, 0.45, 0.25), 1.8, seed + 7 + k)
    hx, hy = x, yb - 210 * s
    shape(c, ell(hx, hy, 60 * s, 52 * s, 26), skin, LW + 0.4, seed + 20)
    for side in (-1, 1):
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.25}.get(expr, 0.15)
        shape(c, ell(hx + side * 26 * s, hy - 10 * s, 18 * s, 18 * s, 14), (0.98, 0.96, 0.9), 2.2, seed + 21 + side)
        eye(c, hx + side * 26 * s, hy - 10 * s, 14 * s, (0, 0.1) if expr != "scared" else (0, -0.5), lid, 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 23 + side, lw=LW, pupil=0.42)
    _mouth(c, hx, hy + 25 * s, 45 * s, expr, seed + 26)


def gorilla(c, x, yb, s, expr, seed, beat=False, t=0.0):
    """Silverback gorilla (front view): near-black fur, silver saddle, crest on the head. beat=True: cupped hands on
    the chest with drum lines (the chest beat)."""
    fur, silver, face = (0.2, 0.2, 0.22), (0.68, 0.68, 0.7), (0.3, 0.28, 0.3)
    # legs
    for side in (-1, 1):
        shape(c, smooth([(x + side * 40 * s, yb - 120 * s), (x + side * 150 * s, yb - 110 * s), (x + side * 160 * s, yb), (x + side * 50 * s, yb)], 4), fur, LW, seed + side)
    body = smooth([(x - 170 * s, yb - 80 * s), (x - 220 * s, yb - 260 * s), (x - 150 * s, yb - 400 * s), (x, yb - 430 * s), (x + 150 * s, yb - 400 * s), (x + 220 * s, yb - 260 * s), (x + 170 * s, yb - 80 * s)], 6)
    shape(c, body, fur, LW + 0.6, seed + 3)
    shape(c, smooth([(x - 180 * s, yb - 330 * s), (x, yb - 420 * s), (x + 180 * s, yb - 330 * s), (x + 120 * s, yb - 290 * s), (x - 120 * s, yb - 290 * s)], 5), silver, 2.4, seed + 4)
    shape(c, ell(x, yb - 200 * s, 95 * s, 85 * s, 28), (0.36, 0.34, 0.36), 2.4, seed + 5)  # bare chest
    if beat:
        k = (t * 6) % 1 < 0.5
        for side in (-1, 1):
            hx_, hy_ = x + side * (60 if k == (side > 0) else 80) * s, yb - 215 * s
            line(c, smooth([(x + side * 190 * s, yb - 330 * s), (x + side * 200 * s, yb - 230 * s), (hx_, hy_)], 4, False), 70 * s, seed + 6 + side, INK)
            line(c, smooth([(x + side * 190 * s, yb - 330 * s), (x + side * 200 * s, yb - 230 * s), (hx_, hy_)], 4, False), 62 * s, seed + 8 + side, fur)
            shape(c, ell(hx_, hy_, 48 * s, 40 * s, 18), face, 2.4, seed + 10 + side)
        for r in (1, 2, 3):  # drum waves
            c.set_source_rgba(1, 0.95, 0.5, 0.95 - 0.25 * r); c.set_line_width(8)
            c.arc(x, yb - 210 * s, (130 + 70 * r + 30 * ((t * 6) % 1)) * s, math.pi * 0.75, math.pi * 1.25); c.stroke()
            c.arc(x, yb - 210 * s, (130 + 70 * r + 30 * ((t * 6) % 1)) * s, -math.pi * 0.25, math.pi * 0.25); c.stroke()
    else:
        for side in (-1, 1):  # knuckles on the ground
            line(c, smooth([(x + side * 190 * s, yb - 330 * s), (x + side * 250 * s, yb - 170 * s), (x + side * 240 * s, yb - 30 * s)], 4, False), 70 * s, seed + 6 + side, INK)
            line(c, smooth([(x + side * 190 * s, yb - 330 * s), (x + side * 250 * s, yb - 170 * s), (x + side * 240 * s, yb - 30 * s)], 4, False), 62 * s, seed + 8 + side, fur)
            shape(c, ell(x + side * 240 * s, yb - 20 * s, 42 * s, 26 * s, 16), face, 2.4, seed + 10 + side)
    hy = yb - 470 * s
    shape(c, smooth([(x - 100 * s, hy + 40 * s), (x - 105 * s, hy - 40 * s), (x - 40 * s, hy - 120 * s), (x, hy - 150 * s), (x + 40 * s, hy - 120 * s), (x + 105 * s, hy - 40 * s), (x + 100 * s, hy + 40 * s), (x, hy + 90 * s)], 6), fur, LW + 0.6, seed + 12)
    shape(c, smooth([(x - 80 * s, hy - 20 * s), (x + 80 * s, hy - 20 * s), (x + 75 * s, hy + 50 * s), (x, hy + 85 * s), (x - 75 * s, hy + 50 * s)], 5), face, LW, seed + 13)
    line(c, smooth([(x - 85 * s, hy - 22 * s), (x, hy - 40 * s), (x + 85 * s, hy - 22 * s)], 4, False), 14 * s, seed + 14, INK)  # brow ridge
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.15)
    for side in (-1, 1):
        shape(c, ell(x + side * 38 * s, hy - 2 * s, 22 * s, 20 * s, 16), (0.96, 0.92, 0.85), 2.2, seed + 15 + side)
        eye(c, x + side * 38 * s, hy - 2 * s, 17 * s, (0, 0.1) if expr != "scared" else (0, -0.5), lid, side * 0.15 if expr == "smug" else 0, bag=False, skin=(0.96, 0.92, 0.85), seed=seed + 17 + side, lw=LW, pupil=0.42)
    for side in (-1, 1):
        c.set_source_rgb(*INK); c.arc(x + side * 14 * s, hy + 32 * s, 7 * s, 0, 7); c.fill()
    _mouth(c, x, hy + 55 * s, 70 * s, expr, seed + 20)
    if expr == "scared":
        C.sweat(c, x + 110 * s, hy - 60 * s, s, 2, seed + 21)


def pistolshrimp(c, x, yb, s, expr, seed, snap=0.0):
    """Snapping (pistol) shrimp: small orange-red body, ONE giant claw. snap 0..1: claw closes, a bubble shoots out
    and collapses with a flash."""
    col, claw = (0.92, 0.45, 0.3), (0.82, 0.25, 0.2)
    for k in range(5):  # legs
        line(c, [(x - 120 * s + k * 40 * s, yb - 40 * s), (x - 130 * s + k * 40 * s, yb)], 6 * s + 1, seed + k, col)
    body = smooth([(x - 230 * s, yb - 60 * s), (x - 200 * s, yb - 130 * s), (x + 40 * s, yb - 150 * s), (x + 120 * s, yb - 110 * s), (x + 100 * s, yb - 40 * s), (x - 180 * s, yb - 30 * s)], 6)
    shape(c, body, col, LW + 0.4, seed + 6)
    for k in range(4):
        line(c, smooth([(x - 180 * s + k * 50 * s, yb - 140 * s), (x - 170 * s + k * 50 * s, yb - 40 * s)], 3, False), 2.2, seed + 7 + k, (0.75, 0.3, 0.2))
    shape(c, smooth([(x - 230 * s, yb - 70 * s), (x - 300 * s, yb - 120 * s), (x - 310 * s, yb - 30 * s)], 3), col, LW, seed + 12)  # tail fan
    # the giant claw, in front, pointing right
    cx, cy = x + 150 * s, yb - 120 * s
    shape(c, smooth([(cx - 50 * s, cy + 20 * s), (cx + 40 * s, cy - 60 * s), (cx + 230 * s, cy - 70 * s), (cx + 260 * s, cy - 10 * s), (cx + 200 * s, cy + 40 * s), (cx - 20 * s, cy + 50 * s)], 6), claw, LW + 0.6, seed + 13)
    line(c, smooth([(cx + 40 * s, cy - 20 * s), (cx + 140 * s, cy - 30 * s), (cx + 220 * s, cy - 45 * s)], 3, False), 2.4, seed + 16)
    c.set_source_rgba(1, 1, 1, 0.35); c.arc(cx + 90 * s, cy - 35 * s, 18 * s, 0, 7); c.fill()
    ang = 0.55 * (1 - snap)
    c.save(); c.translate(cx + 220 * s, cy - 50 * s); c.rotate(-ang)
    shape(c, smooth([(0, 0), (120 * s, 10 * s), (150 * s, 40 * s), (100 * s, 50 * s), (0, 30 * s)], 4), claw, LW, seed + 14)
    c.restore()
    if snap > 0.6:
        bx = cx + 250 * s + 40 * s * min(1.0, (snap - 0.6) / 0.3)
        if snap < 0.92:
            c.set_source_rgba(0.85, 0.95, 1, 0.8); c.arc(bx, cy - 10 * s, 40 * s, 0, 7); c.fill()
            line(c, ell(bx, cy - 10 * s, 40 * s, 40 * s, 20), 2.4, seed + 15, (0.4, 0.6, 0.8))
        else:  # the bubble collapses: a flash of light
            g = cairo.RadialGradient(bx, cy - 10 * s, 0, bx, cy - 10 * s, 170 * s)
            g.add_color_stop_rgba(0, 1, 1, 0.95, 1); g.add_color_stop_rgba(0.3, 1, 0.85, 0.3, 0.85); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
            c.set_source(g); c.arc(bx, cy - 10 * s, 170 * s, 0, 7); c.fill()
    # head with stalked eyes
    hx, hy = x + 70 * s, yb - 150 * s
    for side in (-1, 1):
        line(c, [(hx + side * 22 * s, hy), (hx + side * 30 * s, hy - 60 * s)], 6 * s + 1, seed + 20 + side, col)
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.1)
        shape(c, ell(hx + side * 30 * s, hy - 75 * s, 22 * s, 22 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 22 + side)
        eye(c, hx + side * 30 * s, hy - 75 * s, 18 * s, (0.3, 0) if expr != "scared" else (0, -0.5), lid, 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 24 + side, lw=LW, pupil=0.4)
    for k in (-1, 1):  # antennae
        line(c, smooth([(hx, hy - 10 * s), (hx + k * 60 * s, hy - 160 * s), (hx + k * 130 * s, hy - 200 * s)], 4, False), 2.2, seed + 26 + k)
    _mouth(c, hx + 40 * s, hy + 50 * s, 50 * s, expr, seed + 28)


def mantisshrimp(c, x, yb, s, expr, seed, punch=0.0):
    """Peacock mantis shrimp: green body, orange legs, blue-red tail, stalked eyes, folded club. punch 0..1 = strike."""
    col, legs, club = (0.3, 0.7, 0.45), (0.98, 0.55, 0.25), (0.95, 0.35, 0.4)
    for k in range(6):
        line(c, [(x - 160 * s + k * 50 * s, yb - 40 * s), (x - 170 * s + k * 50 * s, yb)], 8 * s + 1, seed + k, legs)
    body = smooth([(x - 260 * s, yb - 50 * s), (x - 230 * s, yb - 150 * s), (x + 80 * s, yb - 170 * s), (x + 160 * s, yb - 120 * s), (x + 140 * s, yb - 40 * s), (x - 220 * s, yb - 30 * s)], 6)
    shape(c, body, col, LW + 0.4, seed + 8)
    for k in range(6):
        line(c, smooth([(x - 220 * s + k * 50 * s, yb - 160 * s), (x - 210 * s + k * 50 * s, yb - 40 * s)], 3, False), 2.2, seed + 9 + k, (0.2, 0.5, 0.35))
    shape(c, smooth([(x - 260 * s, yb - 60 * s), (x - 340 * s, yb - 130 * s), (x - 350 * s, yb - 20 * s)], 3), (0.25, 0.45, 0.85), LW, seed + 16)
    for k in range(3):
        c.set_source_rgb(0.9, 0.25, 0.3); c.arc(x - 320 * s, yb - 100 * s + k * 30 * s, 6 * s, 0, 7); c.fill()
    # the club (raptorial appendage): folded under the head, or shot forward
    hx, hy = x + 150 * s, yb - 140 * s
    reach = 150 * s * ease_out(punch)
    line(c, [(hx - 10 * s, hy + 40 * s), (hx + 40 * s + reach, hy + 10 * s)], 22 * s + 4, seed + 17, INK)
    line(c, [(hx - 10 * s, hy + 40 * s), (hx + 40 * s + reach, hy + 10 * s)], 22 * s, seed + 18, club)
    shape(c, ell(hx + 60 * s + reach, hy + 8 * s, 36 * s, 30 * s, 18), club, LW, seed + 19)
    if punch > 0.5:
        for k in range(4):
            line(c, [(hx - 60 * s + reach * 0.3, hy - 20 * s + k * 22 * s), (hx + reach * 0.7, hy - 20 * s + k * 22 * s)], 3, seed + 20 + k, (1, 1, 1))
        c.set_source_rgba(1, 1, 0.7, 0.6); c.arc(hx + 110 * s + reach, hy + 8 * s, 40 * s, 0, 7); c.fill()
    for side in (-1, 1):  # stalked eyes, big
        line(c, [(hx + side * 22 * s, hy - 20 * s), (hx + side * 35 * s, hy - 100 * s)], 9 * s + 1, seed + 25 + side, col)
        lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.1)
        shape(c, ell(hx + side * 38 * s, hy - 120 * s, 28 * s, 24 * s, 16), (0.98, 0.96, 0.9), 2.4, seed + 27 + side)
        eye(c, hx + side * 38 * s, hy - 120 * s, 21 * s, (0.3, 0) if expr != "scared" else (0, -0.5), lid, 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 29 + side, lw=LW, pupil=0.4)
    _mouth(c, hx + 10 * s, hy + 0 * s, 50 * s, expr, seed + 31)


def ease_out(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def sheet3(out):
    W, H = 2000, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "Real-Life Powers — lote 3: gorila, camarão-pistola, tamarutaca", W / 2, 50, 32, (0.6, 0.14, 0.12))
    gorilla(c, 260, 900, 0.75, "proud", 1); label(c, "gorila", 260, 940, 22)
    gorilla(c, 720, 900, 0.75, "talk", 2, beat=True); label(c, "· batendo no peito", 720, 940, 22)
    pistolshrimp(c, 1050, 330, 0.6, "smug", 3); label(c, "camarão-pistola", 1100, 370, 22)
    pistolshrimp(c, 1050, 600, 0.6, "proud", 4, snap=0.75); label(c, "· estalo (bolha)", 1100, 640, 22)
    pistolshrimp(c, 1050, 870, 0.6, "talk", 4, snap=1.0); label(c, "· clarão", 1100, 910, 22)
    mantisshrimp(c, 1700, 450, 0.7, "talk", 5); label(c, "tamarutaca-pavão", 1700, 490, 22)
    mantisshrimp(c, 1650, 850, 0.7, "proud", 6, punch=1.0); label(c, "· soco", 1650, 890, 22)
    surf.write_to_png(out)


def armadillo(c, x, yb, s, expr, seed, ball=0.0):
    """Three-banded armadillo: tan-grey armour with 3 movable bands, small head shield, ears. ball 0..1 rolls it up."""
    arm, band, skin = (0.72, 0.62, 0.48), (0.62, 0.52, 0.4), (0.9, 0.78, 0.66)
    if ball > 0.5:
        r = 120 * s
        shape(c, ell(x, yb - r, r, r * 0.95, 40), arm, LW + 0.6, seed)
        for k in range(3):
            line(c, smooth([(x - r * 0.95, yb - r + (k - 1) * 30 * s), (x, yb - r - 40 * s + (k - 1) * 30 * s), (x + r * 0.95, yb - r + (k - 1) * 30 * s)], 4, False), 3, seed + 1 + k)
        rr = random.Random(seed)
        for k in range(26):
            a, d = rr.uniform(0, 6.28), rr.uniform(0, 0.85)
            c.set_source_rgba(0.55, 0.45, 0.35, 0.6); c.arc(x + r * d * math.cos(a), yb - r + r * 0.9 * d * math.sin(a), 6 * s, 0, 7); c.fill()
        hx, hy = x + 55 * s, yb - r + 10 * s  # head shield + tail tip close the ball; one eye peeks
        shape(c, smooth([(hx - 40 * s, hy - 30 * s), (hx + 40 * s, hy - 30 * s), (hx + 30 * s, hy + 30 * s), (hx - 30 * s, hy + 30 * s)], 4), band, 2.6, seed + 5)
        shape(c, ell(hx - 50 * s, hy - 8 * s, 18 * s, 18 * s, 14), (0.97, 0.95, 0.9), 2.2, seed + 6)
        eye(c, hx - 50 * s, hy - 8 * s, 14 * s, (0.3, 0), 0.3 if expr != "scared" else 0.0, 0, bag=False, skin=(0.97, 0.95, 0.9), seed=seed + 7, lw=LW, pupil=0.42)
        return
    for lx in (-90, -40, 50, 100):
        shape(c, [(x + lx * s - 18 * s, yb - 40 * s), (x + lx * s + 18 * s, yb - 40 * s), (x + lx * s + 20 * s, yb), (x + lx * s - 20 * s, yb)], skin, LW, seed + lx)
    line(c, smooth([(x - 150 * s, yb - 60 * s), (x - 210 * s, yb - 40 * s), (x - 230 * s, yb - 20 * s)], 3, False), 22 * s, seed + 1, arm)
    body = smooth([(x - 160 * s, yb - 40 * s), (x - 160 * s, yb - 130 * s), (x - 60 * s, yb - 200 * s), (x + 80 * s, yb - 200 * s), (x + 170 * s, yb - 130 * s), (x + 160 * s, yb - 40 * s)], 6)
    shape(c, body, arm, LW + 0.6, seed + 2)
    for k in range(3):  # the 3 movable bands in the middle
        bx = x - 30 * s + k * 34 * s
        line(c, smooth([(bx, yb - 200 * s), (bx + 6 * s, yb - 120 * s), (bx, yb - 42 * s)], 3, False), 4, seed + 3 + k, (0.45, 0.36, 0.28))
    rr = random.Random(seed)
    for k in range(30):
        c.set_source_rgba(0.55, 0.45, 0.35, 0.55); c.arc(x + rr.uniform(-140, 150) * s, yb - rr.uniform(60, 180) * s, 6 * s, 0, 7); c.fill()
    hx, hy = x + 210 * s, yb - 110 * s
    head = smooth([(hx - 50 * s, hy - 50 * s), (hx + 30 * s, hy - 40 * s), (hx + 100 * s, hy + 10 * s), (hx + 40 * s, hy + 40 * s), (hx - 50 * s, hy + 40 * s)], 5)
    shape(c, head, skin, LW + 0.4, seed + 8)
    shape(c, smooth([(hx - 50 * s, hy - 50 * s), (hx + 30 * s, hy - 45 * s), (hx + 60 * s, hy - 15 * s), (hx - 30 * s, hy - 20 * s)], 4), band, 2.4, seed + 9)  # head shield
    for k in (-1, 1):
        shape(c, ell(hx - 30 * s + k * 18 * s, hy - 70 * s, 14 * s, 26 * s, 14), skin, 2.4, seed + 10 + k)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx + 20 * s, hy - 5 * s, 20 * s, 20 * s, 16), (0.97, 0.95, 0.9), 2.2, seed + 12)
    eye(c, hx + 20 * s, hy - 5 * s, 16 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.97, 0.95, 0.9), seed=seed + 13, lw=LW, pupil=0.42)
    _mouth(c, hx + 65 * s, hy + 22 * s, 40 * s, expr, seed + 14)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 70 * s, s, 2, seed + 15)


def cuttlefish(c, x, yb, s, expr, seed, pattern="plain", t=0.0):
    """Cuttlefish (side view, facing right): oval mantle with a wavy fin skirt, W-pupil eye drawn as a round pupil for
    the cartoon, 8 short arms. pattern: plain, zebra (dark stripes), sand (mottled + bumps = papillae), flash (pulsing
    bands of colour, 'passing clouds')."""
    base = {"plain": (0.88, 0.72, 0.55), "zebra": (0.92, 0.88, 0.8), "sand": (0.82, 0.74, 0.58), "flash": (0.95, 0.55, 0.45)}[pattern]
    mx, my = x - 20 * s, yb - 130 * s
    fin = [(mx + 210 * s * math.cos(a), my + 95 * s * math.sin(a) + 8 * s * math.sin(a * 9 + t * 8)) for a in [k * 0.2 for k in range(32)]]
    shape(c, smooth(fin, 3), (0.95, 0.85, 0.7), 2.4, seed)
    mantle = ell(mx, my, 185 * s, 80 * s, 36)
    shape(c, mantle, base, LW + 0.6, seed + 1)
    c.save(); D_path(c, mantle); c.clip()
    rr = random.Random(seed)
    if pattern == "zebra":
        for k in range(9):
            line(c, [(mx - 170 * s + k * 42 * s, my - 90 * s), (mx - 150 * s + k * 42 * s, my + 90 * s)], 12 * s, seed + 10 + k, (0.2, 0.18, 0.2))
    elif pattern == "sand":
        for k in range(40):
            c.set_source_rgba(0.5, 0.4, 0.28, 0.6); c.arc(mx + rr.uniform(-180, 180) * s, my + rr.uniform(-75, 75) * s, rr.uniform(5, 14) * s, 0, 7); c.fill()
    elif pattern == "flash":
        for k in range(6):
            xx = mx - 200 * s + ((t * 260 * s + k * 80 * s) % (420 * s))
            c.set_source_rgba(0.45, 0.2, 0.5, 0.55); c.rectangle(xx, my - 90 * s, 34 * s, 180 * s); c.fill()
    else:
        for k in range(14):
            c.set_source_rgba(0.7, 0.5, 0.35, 0.5); c.arc(mx + rr.uniform(-170, 170) * s, my + rr.uniform(-60, 60) * s, 6 * s, 0, 7); c.fill()
    c.restore()
    if pattern == "sand":  # papillae: little 3-D bumps on top
        for k in range(7):
            px = mx - 140 * s + k * 45 * s
            shape(c, [(px - 12 * s, my - 72 * s), (px, my - 100 * s), (px + 12 * s, my - 72 * s)], (0.6, 0.5, 0.36), 1.8, seed + 40 + k)
    hx, hy = mx + 190 * s, my + 5 * s
    shape(c, ell(hx, hy, 55 * s, 50 * s, 24), base, LW + 0.4, seed + 50)
    for k in range(5):  # arms
        a = -0.6 + k * 0.3
        line(c, smooth([(hx + 40 * s, hy + 10 * s), (hx + 110 * s, hy + 10 * s + 70 * s * a), (hx + 150 * s, hy + 20 * s + 90 * s * a + 8 * s * math.sin(t * 5 + k))], 3, False), 14 * s, seed + 51 + k, base)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx - 10 * s, hy - 22 * s, 26 * s, 26 * s, 18), (0.98, 0.96, 0.9), 2.4, seed + 60)
    eye(c, hx - 10 * s, hy - 22 * s, 21 * s, (0.3, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 61, lw=LW, pupil=0.42)
    _mouth(c, hx + 20 * s, hy + 22 * s, 40 * s, expr, seed + 62)


def chameleon(c, x, yb, s, expr, seed, tongue=0.0, t=0.0):
    """Tiny chameleon on a branch (facing right): green body, curled tail, turret eye. tongue 0..1 shoots the tongue
    out to ~2.5 body lengths (the record of Rhampholeon spinosus)."""
    col = (0.45, 0.75, 0.35)
    D_branch = [(x - 300 * s, yb + 10 * s), (x + 420 * s, yb - 10 * s)]
    line(c, D_branch, 26 * s, seed, (0.45, 0.32, 0.2))
    for k in (-1, 1):
        line(c, smooth([(x + k * 60 * s, yb - 50 * s), (x + k * 75 * s, yb - 10 * s), (x + k * 70 * s, yb + 5 * s)], 3, False), 12 * s, seed + 1 + k, col)
    tail = [(x - 120 * s + 60 * s * math.cos(a) * (1 - a / 14), yb - 30 * s + 60 * s * math.sin(a) * (1 - a / 14)) for a in [k * 0.35 for k in range(30)]]
    line(c, tail, 16 * s, seed + 4, col)
    body = smooth([(x - 130 * s, yb - 40 * s), (x - 110 * s, yb - 120 * s), (x - 20 * s, yb - 160 * s), (x + 90 * s, yb - 130 * s), (x + 120 * s, yb - 70 * s), (x + 80 * s, yb - 30 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 5)
    for k in range(6):
        line(c, [(x - 90 * s + k * 35 * s, yb - 150 * s + abs(k - 2.5) * 6 * s), (x - 80 * s + k * 35 * s, yb - 170 * s + abs(k - 2.5) * 6 * s)], 3, seed + 6 + k, (0.3, 0.55, 0.25))
    hx, hy = x + 140 * s, yb - 110 * s
    head = smooth([(hx - 50 * s, hy - 60 * s), (hx + 20 * s, hy - 70 * s), (hx + 80 * s, hy - 10 * s), (hx + 70 * s, hy + 30 * s), (hx - 40 * s, hy + 40 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 13)
    if tongue > 0.02:  # the tongue: pink line + sticky club tip, up to 2.5 body lengths (~2.5 x 250 s)
        L = 620 * s * tongue
        line(c, [(hx + 70 * s, hy + 12 * s), (hx + 70 * s + L, hy + 12 * s - 0.25 * L)], 10 * s + 2, seed + 14, (0.92, 0.45, 0.55))
        shape(c, ell(hx + 70 * s + L, hy + 12 * s - 0.25 * L, 22 * s, 18 * s, 16), (0.95, 0.5, 0.6), 2.4, seed + 15)
    shape(c, ell(hx + 5 * s, hy - 25 * s, 34 * s, 34 * s, 20), col, LW, seed + 16)  # turret
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx + 8 * s, hy - 25 * s, 22 * s, 22 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 17)
    look = (0.6, 0.1) if tongue > 0.02 else ((0.3, 0) if expr != "scared" else (0, -0.5))
    eye(c, hx + 8 * s, hy - 25 * s, 17 * s, look, lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 18, lw=LW, pupil=0.42)
    if tongue <= 0.02:
        _mouth(c, hx + 45 * s, hy + 15 * s, 45 * s, expr, seed + 19)


def D_path(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def sheet4(out):
    W, H = 2000, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "Real-Life Powers — lote 4: tatu-bola, choco (siba), camaleão", W / 2, 50, 32, (0.6, 0.14, 0.12))
    armadillo(c, 260, 430, 0.9, "proud", 1); label(c, "tatu-bola", 300, 470, 22)
    armadillo(c, 260, 880, 0.9, "smug", 2, ball=1.0); label(c, "· bola", 260, 920, 22)
    cuttlefish(c, 800, 330, 0.75, "talk", 3); label(c, "choco", 800, 370, 22)
    cuttlefish(c, 800, 600, 0.75, "smug", 4, pattern="zebra"); label(c, "· zebra", 800, 640, 22)
    cuttlefish(c, 800, 880, 0.75, "proud", 5, pattern="sand"); label(c, "· areia + papilas", 800, 920, 22)
    cuttlefish(c, 1300, 330, 0.6, "proud", 6, pattern="flash", t=0.4); label(c, "· nuvens passando", 1300, 370, 22)
    chameleon(c, 1450, 600, 0.75, "talk", 7); label(c, "camaleão", 1450, 640, 22)
    chameleon(c, 1300, 900, 0.6, "proud", 8, tongue=1.0); label(c, "· língua (2,5x o corpo)", 1450, 940, 22)
    surf.write_to_png(out)


def beakedwhale(c, x, yb, s, expr, seed, t=0.0, dive=False):
    """Cuvier's beaked whale (side view, facing right): grey-brown body, pale scarred head, short beak, small fin.
    dive=True tilts it nose-down."""
    col, head = (0.48, 0.45, 0.45), (0.82, 0.8, 0.76)
    c.save()
    if dive:
        c.translate(x, yb - 120 * s); c.rotate(0.55); c.translate(-x, -(yb - 120 * s))
    body = smooth([(x - 330 * s, yb - 120 * s), (x - 200 * s, yb - 190 * s), (x + 120 * s, yb - 210 * s), (x + 280 * s, yb - 160 * s), (x + 300 * s, yb - 110 * s),
                   (x + 200 * s, yb - 60 * s), (x - 120 * s, yb - 50 * s), (x - 300 * s, yb - 100 * s)], 6)
    shape(c, smooth([(x - 300 * s, yb - 110 * s), (x - 400 * s, yb - 170 * s + 15 * math.sin(t * 3) * s), (x - 380 * s, yb - 110 * s), (x - 400 * s, yb - 50 * s - 15 * math.sin(t * 3) * s)], 3), col, LW, seed)
    shape(c, body, col, LW + 0.6, seed + 1)
    shape(c, smooth([(x + 120 * s, yb - 210 * s), (x + 280 * s, yb - 160 * s), (x + 300 * s, yb - 110 * s), (x + 200 * s, yb - 80 * s), (x + 120 * s, yb - 120 * s)], 4), head, 2.4, seed + 2)
    shape(c, smooth([(x + 290 * s, yb - 130 * s), (x + 360 * s, yb - 115 * s), (x + 290 * s, yb - 100 * s)], 3), head, LW, seed + 3)  # beak
    shape(c, [(x - 120 * s, yb - 190 * s), (x - 90 * s, yb - 240 * s), (x - 60 * s, yb - 195 * s)], col, LW, seed + 4)
    rr = random.Random(seed)
    for k in range(7):  # pale scars
        px, py = x + rr.uniform(-200, 100) * s, yb - rr.uniform(90, 180) * s
        line(c, [(px, py), (px + rr.uniform(30, 60) * s, py + rr.uniform(-10, 10) * s)], 2.4, seed + 10 + k, (0.85, 0.83, 0.8))
    shape(c, smooth([(x + 40 * s, yb - 90 * s), (x + 100 * s, yb - 40 * s), (x + 60 * s, yb - 80 * s)], 3), col, LW, seed + 5)  # flipper
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(x + 215 * s, yb - 150 * s, 22 * s, 22 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 6)
    eye(c, x + 215 * s, yb - 150 * s, 17 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 7, lw=LW, pupil=0.42)
    _mouth(c, x + 300 * s, yb - 100 * s, 45 * s, expr, seed + 8)
    c.restore()


def crow(c, x, yb, s, expr, seed, tool=0):
    """New Caledonian crow: glossy black, strong straight bill. tool: 0 none, 1 hooked stick in the bill,
    4 = a long pole of 4 pieces joined together."""
    blk, hi = (0.14, 0.14, 0.18), (0.32, 0.34, 0.45)
    for k in (-1, 1):
        line(c, [(x + k * 25 * s, yb - 40 * s), (x + k * 30 * s, yb)], 6 * s + 1, seed + k, INK)
    shape(c, smooth([(x - 60 * s, yb - 160 * s), (x - 170 * s, yb - 60 * s), (x - 110 * s, yb - 50 * s)], 3), blk, LW, seed + 2)  # tail
    body = smooth([(x - 90 * s, yb - 60 * s), (x - 100 * s, yb - 170 * s), (x - 20 * s, yb - 230 * s), (x + 80 * s, yb - 200 * s), (x + 90 * s, yb - 100 * s), (x + 30 * s, yb - 40 * s)], 6)
    shape(c, body, blk, LW + 0.6, seed + 3)
    line(c, smooth([(x - 70 * s, yb - 170 * s), (x - 20 * s, yb - 120 * s), (x + 40 * s, yb - 110 * s)], 3, False), 3, seed + 4, hi)
    hx, hy = x + 60 * s, yb - 260 * s
    shape(c, ell(hx, hy, 62 * s, 55 * s, 26), blk, LW + 0.4, seed + 5)
    bill = [(hx + 45 * s, hy - 10 * s), (hx + 140 * s, hy + 10 * s), (hx + 45 * s, hy + 25 * s)]
    shape(c, bill, (0.2, 0.2, 0.22), LW, seed + 6)
    if tool == 1:
        line(c, [(hx + 110 * s, hy + 12 * s), (hx + 330 * s, hy + 60 * s)], 7 * s + 2, seed + 7, (0.55, 0.4, 0.25))
        line(c, smooth([(hx + 330 * s, hy + 60 * s), (hx + 350 * s, hy + 80 * s), (hx + 335 * s, hy + 95 * s)], 3, False), 7 * s + 2, seed + 8, (0.55, 0.4, 0.25))
    elif tool >= 2:
        L = 90 * s
        for k in range(tool):
            col = [(0.55, 0.4, 0.25), (0.75, 0.6, 0.35), (0.5, 0.55, 0.3), (0.7, 0.45, 0.3)][k % 4]
            line(c, [(hx + 110 * s + k * L, hy + 12 * s + k * 0.18 * L), (hx + 110 * s + (k + 1) * L, hy + 12 * s + (k + 1) * 0.18 * L)], 10 * s + 2, seed + 9 + k, col)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx + 15 * s, hy - 12 * s, 20 * s, 20 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 20)
    eye(c, hx + 15 * s, hy - 12 * s, 16 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 21, lw=LW, pupil=0.42)
    if expr == "talk" and not tool:
        shape(c, [(hx + 45 * s, hy + 12 * s), (hx + 130 * s, hy + 30 * s), (hx + 45 * s, hy + 40 * s)], (0.5, 0.15, 0.15), 1.8, seed + 22)


def orangutan(c, x, yb, s, expr, seed, leaf=False):
    """Sumatran orangutan (front view): long orange-red hair, long arms, pale face. leaf=True holds a leafy vine."""
    fur, face = (0.78, 0.38, 0.16), (0.72, 0.55, 0.42)
    for side in (-1, 1):  # long arms
        line(c, smooth([(x + side * 110 * s, yb - 300 * s), (x + side * 230 * s, yb - 200 * s), (x + side * 220 * s, yb - 20 * s)], 4, False), 60 * s + 4, seed + side, INK)
        line(c, smooth([(x + side * 110 * s, yb - 300 * s), (x + side * 230 * s, yb - 200 * s), (x + side * 220 * s, yb - 20 * s)], 4, False), 54 * s, seed + 2 + side, fur)
        shape(c, ell(x + side * 220 * s, yb - 15 * s, 36 * s, 24 * s, 14), face, 2.4, seed + 4 + side)
    body = smooth([(x - 150 * s, yb - 20 * s), (x - 170 * s, yb - 200 * s), (x - 110 * s, yb - 330 * s), (x + 110 * s, yb - 330 * s), (x + 170 * s, yb - 200 * s), (x + 150 * s, yb - 20 * s)], 6)
    shape(c, body, fur, LW + 0.6, seed + 6)
    rr = random.Random(seed)
    for k in range(16):  # shaggy hair strokes
        px, py = x + rr.uniform(-140, 140) * s, yb - rr.uniform(30, 300) * s
        line(c, [(px, py), (px + rr.uniform(-8, 8) * s, py + 30 * s)], 2.4, seed + 10 + k, (0.6, 0.26, 0.1))
    if leaf:
        hx_, hy_ = x + 150 * s, yb - 300 * s
        line(c, smooth([(hx_, hy_ + 60 * s), (hx_ + 30 * s, hy_ - 40 * s), (hx_ + 10 * s, hy_ - 140 * s)], 3, False), 4, seed + 30, (0.3, 0.45, 0.2))
        for k in range(4):
            shape(c, ell(hx_ + 30 * s + (k % 2) * 30 * s, hy_ - 30 * s - k * 30 * s, 26 * s, 12 * s, 14, rot=0.5), (0.4, 0.65, 0.3), 2, seed + 31 + k)
    hy = yb - 400 * s
    shape(c, ell(x, hy, 110 * s, 95 * s, 30), fur, LW + 0.4, seed + 40)
    shape(c, smooth([(x - 75 * s, hy - 40 * s), (x + 75 * s, hy - 40 * s), (x + 85 * s, hy + 30 * s), (x + 40 * s, hy + 85 * s), (x - 40 * s, hy + 85 * s), (x - 85 * s, hy + 30 * s)], 6), face, LW, seed + 41)
    if leaf:  # the healed wound mark on the right cheek, barely visible
        line(c, [(x + 40 * s, hy + 10 * s), (x + 65 * s, hy + 20 * s)], 2, seed + 42, (0.6, 0.42, 0.32))
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.15)
    for side in (-1, 1):
        shape(c, ell(x + side * 32 * s, hy - 12 * s, 19 * s, 18 * s, 16), (0.97, 0.94, 0.88), 2.2, seed + 43 + side)
        eye(c, x + side * 32 * s, hy - 12 * s, 15 * s, (0, 0.1) if expr != "scared" else (0, -0.5), lid, side * 0.15 if expr == "smug" else 0, bag=False, skin=(0.97, 0.94, 0.88), seed=seed + 45 + side, lw=LW, pupil=0.42)
    for side in (-1, 1):
        c.set_source_rgb(*INK); c.arc(x + side * 10 * s, hy + 22 * s, 5 * s, 0, 7); c.fill()
    _mouth(c, x, hy + 52 * s, 60 * s, expr, seed + 48)


def sheet5(out):
    W, H = 2000, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "Real-Life Powers — lote 5: baleia-bicuda-de-cuvier, corvo-da-nova-caledônia, orangotango", W / 2, 50, 32, (0.6, 0.14, 0.12))
    beakedwhale(c, 450, 420, 0.9, "talk", 1); label(c, "baleia-bicuda-de-cuvier", 450, 460, 22)
    beakedwhale(c, 450, 850, 0.8, "proud", 2, dive=True); label(c, "· mergulho", 450, 930, 22)
    crow(c, 1000, 450, 1.0, "talk", 3); label(c, "corvo", 1000, 490, 22)
    crow(c, 950, 880, 0.9, "proud", 4, tool=4); label(c, "· vara de 4 peças", 1000, 920, 22)
    crow(c, 1250, 450, 0.7, "smug", 5, tool=1); label(c, "· gancho", 1300, 490, 22)
    orangutan(c, 1650, 450, 0.75, "talk", 6); label(c, "orangotango", 1650, 490, 22)
    orangutan(c, 1650, 900, 0.75, "proud", 7, leaf=True); label(c, "· com a planta", 1650, 940, 22)
    surf.write_to_png(out)


def beaver(c, x, yb, s, expr, seed, gnaw=False):
    """North American beaver (front 3/4 view): brown fur, flat scaly tail, big ORANGE incisors (iron-rich enamel)."""
    fur, tail = (0.5, 0.34, 0.2), (0.32, 0.27, 0.24)
    shape(c, ell(x - 150 * s, yb - 30 * s, 120 * s, 40 * s, 24, rot=-0.15), tail, LW, seed)
    for k in range(6):
        line(c, [(x - 230 * s + k * 30 * s, yb - 55 * s + k * 4 * s), (x - 220 * s + k * 30 * s, yb - 10 * s + k * 4 * s)], 1.6, seed + 1 + k, (0.45, 0.4, 0.36))
    body = smooth([(x - 120 * s, yb - 10 * s), (x - 140 * s, yb - 150 * s), (x - 80 * s, yb - 250 * s), (x + 80 * s, yb - 250 * s), (x + 140 * s, yb - 150 * s), (x + 120 * s, yb - 10 * s)], 6)
    shape(c, body, fur, LW + 0.6, seed + 8)
    shape(c, ell(x, yb - 100 * s, 70 * s, 80 * s, 24), (0.66, 0.5, 0.34), 2.2, seed + 9)
    for side in (-1, 1):
        shape(c, ell(x + side * 60 * s, yb - 160 * s, 26 * s, 20 * s, 14), (0.35, 0.25, 0.18), 2.2, seed + 10 + side)  # paws
    hy = yb - 300 * s
    shape(c, ell(x, hy, 100 * s, 85 * s, 30), fur, LW + 0.4, seed + 12)
    for side in (-1, 1):
        shape(c, ell(x + side * 78 * s, hy - 65 * s, 18 * s, 16 * s, 14), fur, 2.4, seed + 13 + side)
    shape(c, ell(x, hy + 35 * s, 52 * s, 36 * s, 20), (0.66, 0.5, 0.34), 2.4, seed + 15)
    c.set_source_rgb(*INK); c.arc(x, hy + 15 * s, 13 * s, 0, 7); c.fill()
    for side in (-1, 1):  # the orange incisors
        shape(c, [(x + side * 2 * s, hy + 45 * s), (x + side * 24 * s, hy + 45 * s), (x + side * 22 * s, hy + (95 if not gnaw else 80) * s), (x + side * 3 * s, hy + (95 if not gnaw else 80) * s)], (0.95, 0.55, 0.15), 2.4, seed + 16 + side)
    if gnaw:
        for k in range(5):
            c.set_source_rgba(0.75, 0.55, 0.3, 0.9); c.arc(x + 120 * s - k * 40 * s, hy + 140 * s + (k % 2) * 30 * s, 9 * s, 0, 7); c.fill()
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    for side in (-1, 1):
        shape(c, ell(x + side * 38 * s, hy - 22 * s, 19 * s, 19 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 20 + side)
        eye(c, x + side * 38 * s, hy - 22 * s, 15 * s, (0, 0.1) if expr != "scared" else (0, -0.5), lid, side * 0.15 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 22 + side, lw=LW, pupil=0.42)
    if expr == "talk":
        shape(c, ell(x, hy + 105 * s, 16 * s, 10 * s, 12), (0.5, 0.15, 0.15), 1.8, seed + 25)


def bombardier(c, x, yb, s, expr, seed, spray=0.0, t=0.0):
    """Bombardier beetle (side view, facing right): orange head/legs, dark blue-black wing covers with pale marks.
    spray 0..1: pulses of hot spray shoot from the rear (left), with puffs of steam."""
    col, wing = (0.92, 0.55, 0.2), (0.15, 0.17, 0.3)
    for k in range(3):
        for d in (-1, 1):
            line(c, smooth([(x - 40 * s + k * 50 * s, yb - 40 * s), (x - 50 * s + k * 50 * s + d * 10 * s, yb - 10 * s), (x - 60 * s + k * 50 * s + d * 15 * s, yb)], 3, False), 7 * s + 1, seed + k * 2 + d, col)
    body = smooth([(x - 150 * s, yb - 70 * s), (x - 120 * s, yb - 150 * s), (x + 30 * s, yb - 160 * s), (x + 80 * s, yb - 110 * s), (x + 60 * s, yb - 40 * s), (x - 130 * s, yb - 40 * s)], 6)
    shape(c, body, wing, LW + 0.6, seed + 8)
    line(c, [(x - 140 * s, yb - 100 * s), (x + 70 * s, yb - 100 * s)], 2.2, seed + 9, (0.35, 0.38, 0.55))
    for k in range(3):
        c.set_source_rgba(0.95, 0.85, 0.5, 0.85); c.arc(x - 90 * s + k * 50 * s, yb - 125 * s, 9 * s, 0, 7); c.fill()
    shape(c, ell(x + 100 * s, yb - 100 * s, 40 * s, 36 * s, 20), col, LW, seed + 10)  # thorax
    hx, hy = x + 160 * s, yb - 105 * s
    shape(c, ell(hx, hy, 45 * s, 40 * s, 20), col, LW + 0.4, seed + 11)
    for d in (-1, 1):
        line(c, smooth([(hx + 25 * s, hy - 25 * s), (hx + 80 * s, hy - 80 * s + d * 20 * s), (hx + 120 * s, hy - 70 * s + d * 40 * s)], 3, False), 3, seed + 12 + d, col)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx + 10 * s, hy - 10 * s, 18 * s, 18 * s, 14), (0.98, 0.96, 0.9), 2.2, seed + 15)
    eye(c, hx + 10 * s, hy - 10 * s, 14 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 16, lw=LW, pupil=0.42)
    _mouth(c, hx + 30 * s, hy + 18 * s, 30 * s, expr, seed + 17)
    if spray > 0.05:
        for k in range(7):  # pulses: small hot droplets in a stream, leaving to the left
            px = x - 160 * s - (k * 45 * s + (t * 900 * s) % (45 * s)) * spray
            c.set_source_rgba(1, 0.95, 0.7, 0.9); c.arc(px, yb - 70 * s - k * 6 * s, (12 - k) * s + 2, 0, 7); c.fill()
        for k in range(4):
            c.set_source_rgba(1, 1, 1, 0.45); c.arc(x - 200 * s - k * 60 * s * spray, yb - 120 * s - k * 30 * s, (25 + k * 10) * s, 0, 7); c.fill()


def archerfish(c, x, yb, s, expr, seed, shoot=0.0, t=0.0):
    """Archerfish (side view, facing right, just under the surface): silver with black bands, big eyes.
    shoot 0..1: a jet of water arcs up-right from its mouth and merges into a blob before the target."""
    col = (0.85, 0.88, 0.85)
    body = smooth([(x - 170 * s, yb - 80 * s), (x - 60 * s, yb - 150 * s), (x + 90 * s, yb - 140 * s), (x + 160 * s, yb - 95 * s), (x + 90 * s, yb - 40 * s), (x - 60 * s, yb - 30 * s)], 6)
    shape(c, smooth([(x - 160 * s, yb - 85 * s), (x - 250 * s, yb - 140 * s), (x - 235 * s, yb - 85 * s), (x - 250 * s, yb - 30 * s)], 3), col, LW, seed)
    shape(c, body, col, LW + 0.6, seed + 1)
    c.save(); D_path(c, body); c.clip()
    for k in range(4):
        line(c, [(x - 110 * s + k * 55 * s, yb - 160 * s), (x - 100 * s + k * 55 * s, yb - 110 * s)], 18 * s, seed + 2 + k, (0.12, 0.12, 0.14))
    c.restore()
    hx, hy = x + 110 * s, yb - 105 * s
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.12)
    shape(c, ell(hx, hy - 10 * s, 26 * s, 26 * s, 18), (0.98, 0.96, 0.9), 2.4, seed + 9)
    eye(c, hx, hy - 10 * s, 21 * s, (0.5, -0.4) if expr != "scared" else (0, -0.5), lid, 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 10, lw=LW, pupil=0.42)
    _mouth(c, hx + 40 * s, hy + 25 * s, 30 * s, expr, seed + 11)
    if shoot > 0.05:
        mx, my = x + 160 * s, yb - 100 * s
        n = int(14 * shoot)
        pts = [(mx + k * 22 * s, my - k * 38 * s + k * k * 0.9 * s) for k in range(n)]
        for k, (px, py) in enumerate(pts):
            r = (6 + k * 0.8) * s if k < n - 1 or shoot < 0.95 else 22 * s
            c.set_source_rgba(0.75, 0.9, 1, 0.9); c.arc(px, py, r, 0, 7); c.fill()


def elephant(c, x, yb, s, expr, seed, rumble=0.0, t=0.0):
    """African elephant (front 3/4 view, facing right): grey, big ears, trunk. rumble 0..1: low-frequency waves travel
    through the ground from its feet."""
    col = (0.6, 0.6, 0.62)
    if rumble > 0.02:
        for k in range(5):
            r = ((t * 220 + k * 120) % 600) * s
            c.set_source_rgba(0.5, 0.35, 0.2, max(0, 0.6 - r / (700 * s)) * rumble); c.set_line_width(5)
            c.save(); c.translate(x, yb); c.scale(1, 0.25); c.arc(0, 0, r + 40 * s, 0, 2 * math.pi); c.restore(); c.stroke()
    for lx in (-110, -40, 50, 120):
        shape(c, [(x + lx * s - 32 * s, yb - 140 * s), (x + lx * s + 32 * s, yb - 140 * s), (x + lx * s + 34 * s, yb), (x + lx * s - 34 * s, yb)], col, LW, seed + lx)
    body = smooth([(x - 180 * s, yb - 100 * s), (x - 190 * s, yb - 250 * s), (x - 80 * s, yb - 330 * s), (x + 100 * s, yb - 320 * s), (x + 170 * s, yb - 220 * s), (x + 160 * s, yb - 100 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 5)
    hx, hy = x + 180 * s, yb - 300 * s
    shape(c, smooth([(hx - 70 * s, hy - 110 * s), (hx - 190 * s, hy - 60 * s), (hx - 180 * s, hy + 110 * s), (hx - 70 * s, hy + 80 * s)], 5), (0.55, 0.55, 0.58), LW, seed + 6)  # ear
    shape(c, ell(hx, hy, 90 * s, 95 * s, 28), col, LW + 0.4, seed + 7)
    trunk = smooth([(hx + 40 * s, hy + 30 * s), (hx + 70 * s, hy + 140 * s), (hx + 50 * s, hy + 240 * s), (hx + 90 * s, hy + 280 * s)], 5, False)
    line(c, trunk, 44 * s + 4, seed + 8, INK); line(c, trunk, 44 * s, seed + 9, col)
    for k in range(5):
        line(c, [(hx + 45 * s + k * 2 * s, hy + 90 * s + k * 35 * s), (hx + 85 * s + k * 2 * s, hy + 90 * s + k * 35 * s)], 1.8, seed + 10 + k, (0.45, 0.45, 0.48))
    shape(c, [(hx + 5 * s, hy + 55 * s), (hx + 25 * s, hy + 50 * s), (hx - 10 * s, hy + 130 * s)], (0.97, 0.95, 0.88), 2, seed + 16)  # tusk
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.15)
    shape(c, ell(hx + 20 * s, hy - 20 * s, 20 * s, 20 * s, 16), (0.98, 0.96, 0.9), 2.2, seed + 17)
    eye(c, hx + 20 * s, hy - 20 * s, 16 * s, (0.3, 0) if expr != "scared" else (0, -0.5), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 18, lw=LW, pupil=0.42)
    _mouth(c, hx - 15 * s, hy + 50 * s, 40 * s, expr, seed + 19)


def sheet6(out):
    W, H = 2000, 1000
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "Real-Life Powers — lote 6: castor, besouro-bombardeiro, peixe-arqueiro, elefante", W / 2, 50, 32, (0.6, 0.14, 0.12))
    beaver(c, 250, 470, 0.9, "talk", 1); label(c, "castor", 250, 500, 22)
    beaver(c, 250, 930, 0.9, "proud", 2, gnaw=True); label(c, "· roendo", 250, 960, 22)
    bombardier(c, 750, 380, 1.1, "smug", 3); label(c, "besouro-bombardeiro", 750, 420, 22)
    bombardier(c, 800, 800, 1.1, "proud", 4, spray=1.0, t=0.3); label(c, "· jato", 800, 840, 22)
    archerfish(c, 1200, 380, 0.9, "talk", 5); label(c, "peixe-arqueiro", 1200, 420, 22)
    archerfish(c, 1150, 900, 0.8, "proud", 6, shoot=1.0); label(c, "· jato d'água", 1150, 940, 22)
    elephant(c, 1700, 480, 0.8, "talk", 7); label(c, "elefante", 1700, 510, 22)
    elephant(c, 1650, 930, 0.7, "proud", 8, rumble=1.0, t=0.5); label(c, "· ronco pelo chão", 1650, 960, 22)
    surf.write_to_png(out)


def sheet(out):
    W, H = 2000, 1150
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "HOOT & ZIP — Real-Life Powers: os 5 animais (todas as expressões têm pupila)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    eel(c, 330, 420, 0.9, "proud", 1); label(c, "enguia-elétrica · orgulhosa", 330, 470, 22)
    eel(c, 330, 680, 0.7, "scared", 2); label(c, "· com medo", 330, 720, 22)
    glassfrog(c, 900, 420, 1.0, "talk", 3, 0.0); label(c, "perereca-de-vidro · acordada", 900, 470, 22)
    glassfrog(c, 900, 720, 1.0, "smug", 4, 1.0); label(c, "· dormindo (transparente)", 900, 760, 22)
    falcon(c, 1350, 460, 0.95, "proud", 5); label(c, "falcão-peregrino", 1350, 500, 22)
    falcon(c, 1750, 640, 0.8, "talk", 6, dive=True); label(c, "· mergulho", 1750, 700, 22)
    beetle(c, 450, 1080, 1.0, "smug", 7); label(c, "besouro-rola-bosta (O. taurus)", 450, 1120, 22)
    ironsnail(c, 1150, 1080, 0.95, "proud", 8, 1.0); label(c, "caramujo-de-pé-escamoso", 1150, 1120, 22)
    ironsnail(c, 1700, 1080, 0.7, "scared", 9); label(c, "· com medo", 1700, 1120, 22)
    surf.write_to_png(out)


def sheet2(out):
    W, H = 2000, 900
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "Real-Life Powers — lote 2: polvo-mímico, pangolim, tartaruga-marinha", W / 2, 50, 32, (0.6, 0.14, 0.12))
    octopus(c, 230, 520, 0.9, "talk", 1); label(c, "polvo", 230, 560, 22)
    octopus(c, 560, 520, 0.8, "smug", 2, mode="lionfish"); label(c, "· peixe-leão", 560, 560, 22)
    octopus(c, 900, 520, 0.9, "proud", 3, mode="snake"); label(c, "· cobra-marinha", 900, 560, 22)
    pangolin(c, 1350, 520, 1.0, "smug", 4); label(c, "pangolim", 1350, 560, 22)
    pangolin(c, 1780, 520, 1.0, "scared", 5, ball=True); label(c, "· bola", 1780, 560, 22)
    turtle(c, 600, 860, 1.0, "proud", 6, field=True); label(c, "tartaruga-cabeçuda + campo magnético", 600, 890, 22)
    turtle(c, 1300, 860, 0.9, "talk", 7); label(c, "· falando", 1300, 890, 22)
    surf.write_to_png(out)


if __name__ == "__main__":
    fn = {"1": sheet, "2": sheet2, "3": sheet3, "4": sheet4, "5": sheet5, "6": sheet6}[sys.argv[2] if len(sys.argv) > 2 else "1"]
    fn(sys.argv[1] if len(sys.argv) > 1 else "/tmp/powers.png")

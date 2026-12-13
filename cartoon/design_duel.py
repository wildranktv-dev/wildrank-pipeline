#!/usr/bin/env python3
"""Wild Rank option 2 (simulation, owner 13/12/2026): an original animated duel show with two fixed hosts.
- Professor Hoot: an owl biologist, dry and precise (he gives the real data).
- Zip: a gecko sports announcer, hyped and easily scared (he makes it a show).
Plus the fighters of the test episode: hippo and Nile crocodile. Same v3 line style as Geladeira da Vó.

    python cartoon/design_duel.py out.png
"""
import math
import random
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_c as C  # noqa: E402
from design_b import INK, ell, line, shape, smooth, eye, mouth, noodle_arm, label, paper, face  # noqa: E402

LW = 3.2


def owl(c, x, yb, s, expr, seed):
    """Professor Hoot. expr: neutral, sarcastic, dramatic, curious, sad."""
    col, belly = (0.55, 0.42, 0.3), (0.9, 0.82, 0.66)
    body = smooth([(x - 120 * s, yb), (x - 140 * s, yb - 170 * s), (x - 110 * s, yb - 300 * s), (x - 70 * s, yb - 360 * s), (x - 40 * s, yb - 340 * s),
                   (x, yb - 350 * s), (x + 40 * s, yb - 340 * s), (x + 70 * s, yb - 360 * s), (x + 110 * s, yb - 300 * s), (x + 140 * s, yb - 170 * s), (x + 120 * s, yb)], 6)
    shape(c, body, col, LW + 0.6, seed)
    C.soft(c, body, (0.3, 0.2, 0.1), 0.18)
    bel = ell(x, yb - 120 * s, 85 * s, 110 * s, 30)
    shape(c, bel, belly, LW, seed + 1)
    r = random.Random(seed)
    for k in range(9):  # feather marks
        px, py = x + r.uniform(-55, 55) * s, yb - r.uniform(40, 200) * s
        line(c, smooth([(px - 10 * s, py), (px, py + 8 * s), (px + 10 * s, py)], 3, False), 2, seed + 10 + k, (0.6, 0.5, 0.35))
    # wings as arms
    if expr in ("dramatic",):
        noodle_arm(c, x - 120 * s, yb - 200 * s, x - 210 * s, yb - 330 * s, -30 * s, seed + 20, lw=LW, fingers=4, splay=1.3)
    else:
        noodle_arm(c, x - 120 * s, yb - 200 * s, x - 170 * s, yb - 90 * s, -20 * s, seed + 20, lw=LW, fingers=4)
    noodle_arm(c, x + 120 * s, yb - 200 * s, x + 60 * s, yb - 250 * s, 30 * s, seed + 21, lw=LW, fingers=4)  # hand on chin
    # big round eyes + glasses + beak
    fy = yb - 260 * s
    look = {"sarcastic": (0.6, 0.2), "curious": (-0.2, -0.3), "sad": (0, 0.4)}.get(expr, (0, 0))
    lid = {"sarcastic": 0.55, "sad": 0.5, "dramatic": 0.1, "curious": 0.15}.get(expr, 0.35)
    for side in (-1, 1):
        shape(c, ell(x + side * 48 * s, fy, 52 * s, 50 * s, 30), (0.95, 0.9, 0.78), LW, seed + 30 + side)
        eye(c, x + side * 48 * s, fy, 34 * s, look, lid, side * (0.12 if expr == "sarcastic" else 0), bag=False, skin=(0.95, 0.9, 0.78), seed=seed + 32 + side, lw=LW, pupil=0.28)
        line(c, ell(x + side * 48 * s, fy, 44 * s, 42 * s, 26), 3, seed + 34 + side)
    line(c, [(x - 6 * s, fy - 2 * s), (x + 6 * s, fy - 2 * s)], 3, seed + 36)
    shape(c, [(x - 16 * s, fy + 34 * s), (x + 16 * s, fy + 34 * s), (x, fy + 70 * s)], (0.95, 0.7, 0.25), LW, seed + 37)
    if expr in ("dramatic", "curious"):
        shape(c, ell(x, fy + 52 * s, 12 * s, 9 * s, 12), (0.5, 0.15, 0.15), 2, seed + 38)
    # bow tie + tufts
    for side in (-1, 1):
        shape(c, [(x, yb - 192 * s), (x + side * 40 * s, yb - 210 * s), (x + side * 40 * s, yb - 176 * s)], (0.75, 0.2, 0.25), 2.6, seed + 40 + side)
    shape(c, ell(x, yb - 193 * s, 9 * s, 9 * s, 10), (0.75, 0.2, 0.25), 2.4, seed + 43)


def gecko(c, x, yb, s, expr, seed):
    """Zip, the gecko announcer. expr: excited, shout, nervous, happy."""
    col = (0.45, 0.78, 0.35)
    lean = {"shout": -0.06, "nervous": 0.06}.get(expr, 0.0)
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    line(c, smooth([(x + 40 * s, yb - 40 * s), (x + 120 * s, yb - 20 * s), (x + 170 * s, yb - 70 * s), (x + 150 * s, yb - 110 * s)], 4, False), 16 * s + 3, seed, col)
    body = smooth([(x - 55 * s, yb), (x - 70 * s, yb - 120 * s), (x - 45 * s, yb - 200 * s), (x + 45 * s, yb - 200 * s), (x + 70 * s, yb - 120 * s), (x + 55 * s, yb)], 5)
    shape(c, body, col, LW + 0.6, seed + 1)
    C.soft(c, body, (0.1, 0.3, 0.1), 0.18)
    r = random.Random(seed)
    for _ in range(10):
        c.set_source_rgba(0.95, 0.75, 0.3, 0.8); c.arc(x + r.uniform(-45, 45) * s, yb - r.uniform(30, 180) * s, r.uniform(5, 9) * s, 0, 7); c.fill()
    # microphone + arms
    if expr == "nervous":
        noodle_arm(c, x - 60 * s, yb - 150 * s, x - 20 * s, yb - 300 * s, -20 * s, seed + 5, lw=LW, fingers=4)
        noodle_arm(c, x + 60 * s, yb - 150 * s, x + 25 * s, yb - 300 * s, 20 * s, seed + 6, lw=LW, fingers=4)
    else:
        noodle_arm(c, x + 60 * s, yb - 150 * s, x + 120 * s, yb - 230 * s, 25 * s, seed + 6, lw=LW, fingers=4)
        line(c, [(x + 120 * s, yb - 230 * s), (x + 135 * s, yb - 290 * s)], 7 * s + 2, seed + 7, (0.2, 0.2, 0.22))
        shape(c, ell(x + 138 * s, yb - 300 * s, 16 * s, 18 * s, 14), (0.3, 0.3, 0.32), 2.4, seed + 8)
        up = expr in ("shout", "excited", "happy")
        noodle_arm(c, x - 60 * s, yb - 150 * s, x - 140 * s, yb - (290 if up else 100) * s, -25 * s, seed + 5, lw=LW, fingers=4, splay=1.4 if up else 1)
    # head: wide, flat, eyes on top corners
    hy = yb - 260 * s
    head = smooth([(x - 95 * s, hy + 30 * s), (x - 100 * s, hy - 30 * s), (x - 60 * s, hy - 70 * s), (x + 60 * s, hy - 70 * s), (x + 100 * s, hy - 30 * s), (x + 95 * s, hy + 30 * s),
                   (x + 50 * s, hy + 70 * s), (x - 50 * s, hy + 70 * s)], 5)
    shape(c, head, col, LW + 0.6, seed + 10)
    er = 40 * s
    for side in (-1, 1):
        if expr == "shout":
            eye(c, x + side * 75 * s, hy - 70 * s, er * 1.1, (0, 0), 0.0, bag=False, skin=col, seed=seed + 12 + side, lw=LW, pupil=0.12)
        elif expr == "nervous":
            eye(c, x + side * 75 * s, hy - 65 * s, er, (-0.6, 0.2), 0.0, bag=False, skin=col, seed=seed + 12 + side, lw=LW, pupil=0.15)
        else:
            eye(c, x + side * 75 * s, hy - 65 * s, er, (0, -0.2), 0.08, bag=False, skin=col, seed=seed + 12 + side, lw=LW, pupil=0.3)
    if expr == "shout":
        mouth(c, x, hy + 18 * s, 120 * s, "scream", seed + 20, lw=LW, open_=0.75)
    elif expr == "nervous":
        line(c, [(x - 50 * s, hy + 30 * s), (x - 25 * s, hy + 20 * s), (x, hy + 30 * s), (x + 25 * s, hy + 20 * s), (x + 50 * s, hy + 30 * s)], LW, seed + 20)
        C.sweat(c, x + 110 * s, hy - 40 * s, s, 3, seed + 21)
    else:
        mouth(c, x, hy + 25 * s, 130 * s, "grin", seed + 20, lw=LW)
    c.restore()


def hippo(c, x, yb, s, expr, seed):
    """The hippo. expr: calm, yawn (mouth wide open), angry, win."""
    col = (0.62, 0.55, 0.62)
    body = smooth([(x - 230 * s, yb - 20 * s), (x - 250 * s, yb - 160 * s), (x - 170 * s, yb - 250 * s), (x + 40 * s, yb - 260 * s), (x + 150 * s, yb - 200 * s),
                   (x + 170 * s, yb - 40 * s), (x + 120 * s, yb)], 6)
    for k, lx in enumerate((-190, -110, 30, 110)):
        shape(c, [(x + lx * s - 28 * s, yb - 60 * s), (x + lx * s + 28 * s, yb - 60 * s), (x + lx * s + 30 * s, yb), (x + lx * s - 30 * s, yb)], col, LW, seed + k)
    shape(c, body, col, LW + 0.6, seed + 5)
    C.soft(c, body, (0.25, 0.2, 0.3), 0.2)
    hx, hy = x + 150 * s, yb - 230 * s
    if expr == "yawn":
        jaw = smooth([(hx - 60 * s, hy + 40 * s), (hx + 150 * s, hy + 80 * s), (hx + 170 * s, hy + 140 * s), (hx - 40 * s, hy + 120 * s)], 4)
        top = smooth([(hx - 70 * s, hy + 20 * s), (hx - 40 * s, hy - 160 * s), (hx + 140 * s, hy - 240 * s), (hx + 190 * s, hy - 200 * s), (hx + 60 * s, hy + 10 * s)], 4)
        shape(c, smooth([(hx - 50 * s, hy + 40 * s), (hx + 160 * s, hy + 100 * s), (hx + 180 * s, hy - 210 * s), (hx - 40 * s, hy - 150 * s)], 4), (0.85, 0.45, 0.5), LW, seed + 9)
        shape(c, jaw, col, LW, seed + 10); shape(c, top, col, LW, seed + 11)
        for tx, ty, d in ((hx + 120 * s, hy + 80 * s, -1), (hx + 30 * s, hy + 60 * s, -1), (hx + 150 * s, hy - 170 * s, 1)):
            shape(c, [(tx - 10 * s, ty), (tx + 10 * s, ty), (tx, ty + d * 60 * s)], (0.98, 0.96, 0.88), 2.4, seed + 12)
        eye(c, hx - 30 * s, hy - 120 * s, 26 * s, (0, -0.4), 0.55, bag=False, skin=col, seed=seed + 13, lw=LW, pupil=0.25)
    else:
        head = smooth([(hx - 70 * s, hy + 60 * s), (hx - 80 * s, hy - 40 * s), (hx - 20 * s, hy - 90 * s), (hx + 120 * s, hy - 60 * s), (hx + 170 * s, hy + 20 * s), (hx + 150 * s, hy + 90 * s)], 6)
        shape(c, head, col, LW + 0.6, seed + 10)
        for side in (-30, 30):
            shape(c, ell(hx + side * s, hy - 92 * s, 14 * s, 18 * s, 12), col, LW, seed + 14 + side)
        for k in range(2):
            shape(c, ell(hx + 130 * s + k * 26 * s, hy - 10 * s, 8 * s, 6 * s, 10), INK, 1.8, seed + 16 + k)
        lid = {"angry": 0.3, "win": 0.15}.get(expr, 0.5)
        for k, ex in enumerate((hx - 10 * s, hx + 50 * s)):
            eye(c, ex, hy - 60 * s, 24 * s, (0.4, 0), lid, (0.2 if expr == "angry" else 0) * (1 if k else -1), bag=False, skin=col, seed=seed + 18 + k, lw=LW, pupil=0.28)
        kind = {"angry": "sad", "win": "grin"}.get(expr, "smirk")
        mouth(c, hx + 80 * s, hy + 50 * s, 80 * s, kind, seed + 20, lw=LW)
        for side in (-1, 1):
            c.set_source_rgba(0.9, 0.5, 0.55, 0.35); c.arc(hx + (40 + side * 50) * s, hy + 20 * s, 18 * s, 0, 7); c.fill()


def croc(c, x, yb, s, expr, seed):
    """The Nile crocodile. expr: snap (jaws open), smug, scared."""
    col = (0.42, 0.55, 0.32)
    body = smooth([(x - 260 * s, yb - 30 * s), (x - 170 * s, yb - 80 * s), (x - 20 * s, yb - 100 * s), (x + 90 * s, yb - 80 * s), (x + 120 * s, yb - 20 * s), (x - 100 * s, yb - 10 * s)], 5)
    shape(c, body, col, LW + 0.6, seed)
    for k in range(7):  # back scutes
        bx = x - 220 * s + k * 45 * s
        shape(c, [(bx - 12 * s, yb - 70 * s - k * 2 * s), (bx, yb - 95 * s - k * 2 * s), (bx + 12 * s, yb - 70 * s - k * 2 * s)], (0.35, 0.47, 0.26), 2, seed + 1 + k)
    for k, lx in enumerate((-160, -40, 60)):
        line(c, [(x + lx * s, yb - 30 * s), (x + lx * s - 10 * s, yb)], 14 * s + 2, seed + 10 + k, col)
    hx, hy = x + 120 * s, yb - 60 * s
    if expr == "snap":
        shape(c, smooth([(hx - 20 * s, hy - 10 * s), (hx + 260 * s, hy - 150 * s), (hx + 270 * s, hy - 120 * s), (hx + 10 * s, hy + 20 * s)], 4), col, LW, seed + 20)
        shape(c, smooth([(hx - 20 * s, hy + 10 * s), (hx + 260 * s, hy + 50 * s), (hx + 260 * s, hy + 80 * s), (hx - 10 * s, hy + 40 * s)], 4), col, LW, seed + 21)
        for k in range(8):
            tx = hx + 30 * s + k * 28 * s
            shape(c, [(tx, hy - 10 * s - k * 17 * s), (tx + 10 * s, hy - 10 * s - k * 17 * s), (tx + 5 * s, hy + 12 * s - k * 17 * s)], (0.98, 0.96, 0.88), 1.6, seed + 22 + k)
            shape(c, [(tx, hy + 22 * s + k * 4 * s), (tx + 10 * s, hy + 22 * s + k * 4 * s), (tx + 5 * s, hy + 2 * s + k * 4 * s)], (0.98, 0.96, 0.88), 1.6, seed + 32 + k)
        eye(c, hx + 10 * s, hy - 60 * s, 26 * s, (0.5, 0), 0.2, -0.3, bag=False, skin=col, seed=seed + 40, lw=LW, pupil=0.22)
    else:
        snout = smooth([(hx - 20 * s, hy - 40 * s), (hx + 230 * s, hy - 20 * s), (hx + 250 * s, hy + 10 * s), (hx - 20 * s, hy + 30 * s)], 4)
        shape(c, snout, col, LW + 0.4, seed + 20)
        line(c, [(hx + 20 * s, hy + 2 * s), (hx + 240 * s, hy + 4 * s)], 2.4, seed + 21)
        for k in range(6):
            tx = hx + 40 * s + k * 34 * s
            shape(c, [(tx, hy + 2 * s), (tx + 9 * s, hy + 2 * s), (tx + 4 * s, hy + 16 * s)], (0.98, 0.96, 0.88), 1.4, seed + 22 + k)
        lid, look = (0.55, (0.6, 0)) if expr == "smug" else (0.0, (-0.6, 0))
        eye(c, hx + 10 * s, hy - 55 * s, 28 * s, look, lid, -0.15 if expr == "smug" else 0, bag=False, skin=col, seed=seed + 40, lw=LW, pupil=0.2 if expr == "smug" else 0.14)
        if expr == "scared":
            C.sweat(c, hx + 40 * s, hy - 100 * s, s, 3, seed + 42)


def sheet(out):
    W, H = 2000, 1100
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "WILD RANK — opção 2 (simulação): os apresentadores e os lutadores do episódio teste", W / 2, 50, 32, (0.6, 0.14, 0.12))
    owl(c, 180, 500, 0.95, "sarcastic", 1); label(c, "Prof. Hoot · sarcástico", 180, 545, 22)
    owl(c, 480, 500, 0.95, "dramatic", 2); label(c, "Prof. Hoot · dramático", 480, 545, 22)
    gecko(c, 800, 500, 1.0, "excited", 3); label(c, "Zip · empolgado", 800, 545, 22)
    gecko(c, 1120, 500, 1.0, "shout", 4); label(c, "Zip · GRITO", 1120, 545, 22)
    gecko(c, 1440, 500, 1.0, "nervous", 5); label(c, "Zip · nervoso", 1440, 545, 22)
    hippo(c, 300, 1000, 0.85, "calm", 6); label(c, "hipopótamo", 300, 1045, 22)
    hippo(c, 800, 1000, 0.75, "yawn", 7); label(c, "hipopótamo · bocejo", 800, 1045, 22)
    croc(c, 1250, 1000, 0.85, "snap", 8); label(c, "crocodilo · mordida", 1300, 1045, 22)
    croc(c, 1720, 1000, 0.75, "scared", 9); label(c, "crocodilo · com medo", 1760, 1045, 22)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "/tmp/duel.png")

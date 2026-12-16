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
import design_b as B  # noqa: E402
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
    tk = B.TALK if (B.TALK is not None and B.TALK > 0.12) else 0.0  # owner, 16/12/2026: the beak opens with the voice
    if not tk:
        shape(c, [(x - 16 * s, fy + 34 * s), (x + 16 * s, fy + 34 * s), (x, fy + 70 * s)], (0.95, 0.7, 0.25), LW, seed + 37)
    if expr in ("dramatic", "curious") and not tk:
        shape(c, ell(x, fy + 52 * s, 12 * s, 9 * s, 12), (0.5, 0.15, 0.15), 2, seed + 38)
    # bow tie + tufts
    for side in (-1, 1):
        shape(c, [(x, yb - 192 * s), (x + side * 40 * s, yb - 210 * s), (x + side * 40 * s, yb - 176 * s)], (0.75, 0.2, 0.25), 2.6, seed + 40 + side)
    shape(c, ell(x, yb - 193 * s, 9 * s, 9 * s, 10), (0.75, 0.2, 0.25), 2.4, seed + 43)
    if tk:  # open beak drawn last, over the bow tie: upper beak + dark mouth + lower beak dropping with the voice
        gap = (8 + 26 * min(1.0, tk)) * s
        shape(c, smooth([(x - 15 * s, fy + 40 * s), (x + 15 * s, fy + 40 * s), (x + 12 * s, fy + 44 * s + gap), (x - 12 * s, fy + 44 * s + gap)], 4),
              (0.45, 0.12, 0.12), 2.4, seed + 39)
        shape(c, [(x - 18 * s, fy + 32 * s), (x + 18 * s, fy + 32 * s), (x, fy + 52 * s)], (0.95, 0.7, 0.25), LW, seed + 37)
        shape(c, [(x - 13 * s, fy + 42 * s + gap), (x + 13 * s, fy + 42 * s + gap), (x, fy + 58 * s + gap)], (0.95, 0.7, 0.25), LW, seed + 44)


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
        if B.TALK is not None and B.TALK > 0.12:
            mouth(c, x, hy + 25 * s, 90 * s, "talk", seed + 20, lw=LW)
        else:
            line(c, [(x - 50 * s, hy + 30 * s), (x - 25 * s, hy + 20 * s), (x, hy + 30 * s), (x + 25 * s, hy + 20 * s), (x + 50 * s, hy + 30 * s)], LW, seed + 20)
        C.sweat(c, x + 110 * s, hy - 40 * s, s, 3, seed + 21)
    else:
        mouth(c, x, hy + 25 * s, 130 * s, "grin", seed + 20, lw=LW)
    c.restore()


def hippo(c, x, yb, s, expr, seed, t=0.0, walk=False, fly=False):
    """The hippo. expr: calm, yawn (mouth wide open), angry, win, talk (mouth open, tusks visible), proud.
    walk=True: legs step; fly=True: trot with an airborne phase (all four feet off the ground, shadow stays down)."""
    col = (0.62, 0.55, 0.62)
    talk = expr == "talk"
    swing = [0, 0, 0, 0]
    if fly:
        hop = abs(math.sin(t * 5.2)) ** 0.7
        c.save(); c.translate(x, yb + 12 * s); c.scale(1, 0.12); c.new_path(); c.arc(0, 0, (230 - 60 * hop) * s, 0, 7); c.restore()
        c.set_source_rgba(0.2, 0.15, 0.1, 0.35); c.fill()
        yb -= 150 * s * hop
        swing = [-34, 26, -26, 34]
    elif walk:
        swing = [24 * math.sin(t * 5 + k * 1.7) for k in range(4)]
    body = smooth([(x - 230 * s, yb - 20 * s), (x - 250 * s, yb - 160 * s), (x - 170 * s, yb - 250 * s), (x + 40 * s, yb - 260 * s), (x + 150 * s, yb - 200 * s),
                   (x + 170 * s, yb - 40 * s), (x + 120 * s, yb)], 6)
    for k, lx in enumerate((-190, -110, 30, 110)):
        f = swing[k] * s
        shape(c, [(x + lx * s - 28 * s, yb - 110 * s), (x + lx * s + 28 * s, yb - 110 * s), (x + lx * s + 30 * s + f, yb), (x + lx * s - 30 * s + f, yb)], col, LW, seed + k)
    if walk or fly:  # the belly lifts so the moving legs show
        yb -= 52 * s
        body = [(px, py - 52 * s) for px, py in body]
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
        lid = {"angry": 0.3, "win": 0.15, "talk": 0.1, "proud": 0.2}.get(expr, 0.5)
        for k, ex in enumerate((hx - 10 * s, hx + 50 * s)):
            eye(c, ex, hy - 60 * s, 24 * s, (0.4, 0), lid, (0.2 if expr == "angry" else 0) * (1 if k else -1), bag=False, skin=col, seed=seed + 18 + k, lw=LW, pupil=0.28)
        kind = {"angry": "sad", "win": "grin", "proud": "grin"}.get(expr, "smirk")
        if talk:
            jaw = smooth([(hx - 40 * s, hy + 50 * s), (hx + 150 * s, hy + 60 * s), (hx + 160 * s, hy + 130 * s), (hx + 60 * s, hy + 165 * s), (hx - 30 * s, hy + 120 * s)], 5)
            shape(c, jaw, col, LW, seed + 22)
            shape(c, smooth([(hx - 15 * s, hy + 52 * s), (hx + 140 * s, hy + 58 * s), (hx + 136 * s, hy + 105 * s), (hx + 60 * s, hy + 130 * s), (hx, hy + 100 * s)], 5), (0.8, 0.38, 0.44), 2.6, seed + 23)
            for tx in (12, 112):  # lower tusks
                shape(c, smooth([(hx + (tx - 9) * s, hy + 112 * s), (hx + (tx - 4) * s, hy + 70 * s), (hx + (tx + 4) * s, hy + 56 * s), (hx + (tx + 9) * s, hy + 112 * s)], 3), (0.98, 0.96, 0.88), 2.2, seed + 24)
        else:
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


def badger(c, x, yb, s, expr, seed, t=0.0):
    """Honey badger (side view, facing right): black body, grey-white mantle from the head to the tail, short legs,
    big claws. expr: talk, smug, proud, scared, sleepy."""
    blk, mantle = (0.16, 0.15, 0.16), (0.86, 0.86, 0.82)
    for k, lx in enumerate((-150, -70, 60, 140)):
        shape(c, [(x + lx * s - 26 * s, yb - 70 * s), (x + lx * s + 26 * s, yb - 70 * s), (x + lx * s + 28 * s, yb), (x + lx * s - 28 * s, yb)], blk, LW, seed + k)
        for j in range(3):
            line(c, [(x + lx * s + 18 * s + j * 9 * s, yb - 6 * s), (x + lx * s + 30 * s + j * 9 * s, yb + 4 * s)], 3, seed + 5 + j, (0.9, 0.88, 0.8))
    line(c, smooth([(x - 200 * s, yb - 120 * s), (x - 260 * s, yb - 150 * s), (x - 280 * s, yb - 120 * s)], 3, False), 26 * s + 3, seed + 9, INK)
    body = smooth([(x - 220 * s, yb - 50 * s), (x - 230 * s, yb - 150 * s), (x - 100 * s, yb - 200 * s), (x + 120 * s, yb - 200 * s), (x + 200 * s, yb - 140 * s), (x + 190 * s, yb - 50 * s)], 6)
    shape(c, body, blk, LW + 0.6, seed + 10)
    shape(c, smooth([(x - 230 * s, yb - 140 * s), (x - 100 * s, yb - 205 * s), (x + 130 * s, yb - 205 * s), (x + 230 * s, yb - 170 * s), (x + 150 * s, yb - 150 * s), (x - 90 * s, yb - 150 * s)], 5), mantle, 2.4, seed + 11)
    hx, hy = x + 240 * s, yb - 140 * s
    head = smooth([(hx - 70 * s, hy - 60 * s), (hx + 30 * s, hy - 70 * s), (hx + 110 * s, hy - 20 * s), (hx + 120 * s, hy + 20 * s), (hx + 40 * s, hy + 50 * s), (hx - 70 * s, hy + 40 * s)], 6)
    shape(c, head, blk, LW + 0.6, seed + 12)
    shape(c, smooth([(hx - 70 * s, hy - 60 * s), (hx + 30 * s, hy - 72 * s), (hx + 100 * s, hy - 35 * s), (hx + 20 * s, hy - 30 * s), (hx - 60 * s, hy - 20 * s)], 4), mantle, 2.2, seed + 13)
    shape(c, ell(hx - 40 * s, hy - 62 * s, 16 * s, 12 * s, 12), mantle, 2.2, seed + 14)  # small ear
    c.set_source_rgb(*INK); c.arc(hx + 118 * s, hy + 6 * s, 10 * s, 0, 7); c.fill()  # nose
    lid = {"smug": 0.5, "scared": 0.0, "proud": 0.3, "sleepy": 0.62}.get(expr, 0.15)
    shape(c, ell(hx + 30 * s, hy - 10 * s, 24 * s, 22 * s, 16), (0.98, 0.96, 0.9), 2.4, seed + 15)
    eye(c, hx + 30 * s, hy - 10 * s, 19 * s, (0.4, 0.1) if expr != "scared" else (-0.4, -0.3), lid, -0.2 if expr == "smug" else 0, bag=False, skin=(0.98, 0.96, 0.9), seed=seed + 16, lw=LW, pupil=0.42)
    kind = {"smug": "smirk", "proud": "grin", "scared": "sad", "sleepy": "smirk"}.get(expr, "grin")
    if expr == "talk":
        mouth(c, hx + 70 * s, hy + 25 * s, 55 * s, "scream", seed + 17, lw=LW, open_=0.45)
    else:
        mouth(c, hx + 70 * s, hy + 25 * s, 55 * s, kind, seed + 17, lw=LW)
    if expr == "sleepy":
        for k in range(3):
            label(c, "z", hx + 60 * s + k * 30 * s, hy - 100 * s - k * 40 * s - 10 * math.sin(t * 3 + k), int(30 + k * 10), (0.95, 0.95, 1))
    if expr == "scared":
        C.sweat(c, hx + 60 * s, hy - 80 * s, s, 2, seed + 18)


def cobra(c, x, yb, s, expr, seed, hood=1.0, t=0.0):
    """A cobra (front view): coils on the ground, raised body, spread hood (hood 0..1). expr: talk, smug, proud,
    scared, strike (lunging, mouth open)."""
    col, belly, mark = (0.72, 0.55, 0.25), (0.93, 0.82, 0.55), (0.45, 0.3, 0.12)
    for k in range(3):  # coils
        shape(c, ell(x, yb - 30 * s - k * 34 * s, (150 - k * 30) * s, 36 * s, 30), col, LW, seed + k)
    sway = 18 * s * math.sin(t * 2.2)
    lean = 70 * s if expr == "strike" else 0
    neck = smooth([(x, yb - 120 * s), (x + 30 * s + sway, yb - 230 * s), (x + sway + lean, yb - 330 * s)], 4, False)
    line(c, neck, 64 * s + 4, seed + 4, INK); line(c, neck, 64 * s, seed + 5, col)
    line(c, smooth([(x, yb - 120 * s), (x + 30 * s + sway, yb - 230 * s), (x + sway + lean, yb - 320 * s)], 4, False), 26 * s, seed + 6, belly)
    hx, hy = x + sway + lean, yb - 380 * s
    w = (60 + 70 * hood) * s
    hd = smooth([(hx, hy - 90 * s), (hx + w, hy - 30 * s), (hx + w * 0.9, hy + 70 * s), (hx, hy + 110 * s), (hx - w * 0.9, hy + 70 * s), (hx - w, hy - 30 * s)], 6)
    shape(c, hd, col, LW + 0.6, seed + 7)
    shape(c, ell(hx, hy + 30 * s, w * 0.45, 70 * s, 24), belly, 2.2, seed + 8)
    if hood > 0.5:  # the "spectacle" marks on the hood
        for side in (-1, 1):
            line(c, ell(hx + side * w * 0.6, hy + 10 * s, 18 * s, 22 * s, 16), 4, seed + 9 + side, mark)
    head = smooth([(hx - 45 * s, hy - 60 * s), (hx + 45 * s, hy - 60 * s), (hx + 50 * s, hy - 10 * s), (hx, hy + 15 * s), (hx - 50 * s, hy - 10 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 12)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3, "strike": 0.25}.get(expr, 0.15)
    for side in (-1, 1):
        shape(c, ell(hx + side * 26 * s, hy - 38 * s, 16 * s, 16 * s, 14), (0.98, 0.92, 0.5), 2.2, seed + 13 + side)
        eye(c, hx + side * 26 * s, hy - 38 * s, 13 * s, (0, 0.2) if expr != "scared" else (0, -0.5), lid, side * 0.25 if expr in ("smug", "strike") else 0, bag=False, skin=(0.98, 0.92, 0.5), seed=seed + 15 + side, lw=LW, pupil=0.42)
    if expr in ("talk", "strike"):
        mouth(c, hx, hy - 8 * s, 50 * s, "scream", seed + 17, lw=LW, open_=0.4 if expr == "talk" else 0.7)
        if expr == "strike":
            line(c, [(hx - 4 * s, hy + 50 * s), (hx - 4 * s, hy + 80 * s), (hx - 14 * s, hy + 92 * s)], 3, seed + 18, (0.85, 0.2, 0.25))
            line(c, [(hx - 4 * s, hy + 80 * s), (hx + 6 * s, hy + 92 * s)], 3, seed + 19, (0.85, 0.2, 0.25))
    else:
        mouth(c, hx, hy - 6 * s, 50 * s, {"smug": "smirk", "proud": "grin", "scared": "sad"}.get(expr, "smirk"), seed + 17, lw=LW)
    if expr == "scared":
        C.sweat(c, hx + w, hy - 70 * s, s, 2, seed + 20)


def sheet2(out):
    W, H = 2000, 900
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "HOOT & ZIP — duelo 2: texugo-do-mel vs naja (todas as expressões têm pupila)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    badger(c, 250, 420, 0.8, "proud", 1); label(c, "texugo-do-mel · orgulhoso", 300, 460, 22)
    badger(c, 750, 420, 0.8, "talk", 2); label(c, "· falando", 800, 460, 22)
    badger(c, 250, 820, 0.8, "sleepy", 3); label(c, "· apagado (dormindo)", 300, 860, 22)
    badger(c, 750, 820, 0.8, "scared", 4); label(c, "· com medo", 800, 860, 22)
    cobra(c, 1250, 500, 0.95, "smug", 5); label(c, "naja · capuz aberto", 1250, 540, 22)
    cobra(c, 1700, 500, 0.95, "strike", 6); label(c, "· bote", 1700, 540, 22)
    cobra(c, 1250, 880, 0.7, "scared", 7, hood=0.0); label(c, "· capuz fechado, medo", 1450, 860, 22)
    cobra(c, 1750, 880, 0.7, "talk", 8, hood=0.6); label(c, "· falando", 1850, 860, 22)
    surf.write_to_png(out)


def grizzly(c, x, yb, s, expr, seed, paw=False, sleep=False, moths=0, t=0.0):
    """Grizzly bear (front view, sitting): brown grizzled fur, shoulder hump, round ears, pale muzzle, long claws.
    paw=True: one forepaw raised, claws towards the viewer; sleep=True: lying down with a nightcap and z's;
    moths=n: moths fluttering around the head. expr: talk, smug, proud, scared, sleepy."""
    fur, dark, tip, muz = (0.52, 0.34, 0.2), (0.38, 0.24, 0.14), (0.72, 0.54, 0.34), (0.8, 0.64, 0.45)
    clawc = (0.95, 0.9, 0.76)

    def claws(px, py, w, up, sd):
        for j in range(5):
            cx = px + (j - 2) * w * 0.36
            d = -1 if up else 1
            L = w * (1.15 if up else 0.85)
            shape(c, smooth([(cx - w * 0.13, py), (cx + (j - 2) * w * 0.1 - w * 0.04, py + d * L * 0.6), (cx + (j - 2) * w * 0.16, py + d * L),
                             (cx + (j - 2) * w * 0.1 + w * 0.09, py + d * L * 0.5), (cx + w * 0.13, py)], 3), clawc, 2.4, sd + j)

    if sleep:
        br = 1 + 0.03 * math.sin(t * 1.8)
        body = smooth([(x - 290 * s, yb), (x - 310 * s, yb - 130 * s), (x - 180 * s, yb - 270 * s * br), (x + 30 * s, yb - 300 * s * br), (x + 200 * s, yb - 210 * s), (x + 280 * s, yb - 90 * s), (x + 260 * s, yb)], 6)
        shape(c, body, fur, LW + 0.6, seed + 3)
        C.soft(c, body, (0.2, 0.1, 0.05), 0.18)
        hx, hy = x + 130 * s, yb - 105 * s
    else:
        for side in (-1, 1):  # hind legs + soles
            shape(c, ell(x + side * 165 * s, yb - 55 * s, 105 * s, 60 * s, 26), fur, LW, seed + side)
            shape(c, ell(x + side * 215 * s, yb - 48 * s, 46 * s, 46 * s, 22), dark, 2.6, seed + 4 + side)
        body = smooth([(x - 175 * s, yb - 15 * s), (x - 215 * s, yb - 200 * s), (x - 190 * s, yb - 370 * s), (x - 90 * s, yb - 470 * s), (x + 90 * s, yb - 470 * s),
                       (x + 190 * s, yb - 370 * s), (x + 215 * s, yb - 200 * s), (x + 175 * s, yb - 15 * s)], 6)
        shape(c, body, fur, LW + 0.6, seed + 3)
        C.soft(c, body, (0.2, 0.1, 0.05), 0.18)
        shape(c, ell(x, yb - 165 * s, 115 * s, 125 * s, 30), (0.62, 0.43, 0.26), 2.2, seed + 7)
        r = random.Random(5)
        for k in range(16):  # grizzled (silver-tipped) fur
            px, py = x + r.uniform(-165, 165) * s, yb - r.uniform(290, 430) * s
            line(c, [(px, py), (px + 5 * s, py + 20 * s)], 2.6, seed + 20 + k, tip)
        for side in (-1, 1):
            up = paw and side == 1
            if up:
                pts = smooth([(x + 165 * s, yb - 360 * s), (x + 255 * s, yb - 330 * s), (x + 262 * s, yb - 440 * s)], 4, False)
            else:
                pts = smooth([(x + side * 165 * s, yb - 360 * s), (x + side * 205 * s, yb - 230 * s), (x + side * 110 * s, yb - 130 * s)], 4, False)
            line(c, pts, 84 * s, seed + 40 + side, INK); line(c, pts, 76 * s, seed + 42 + side, fur)
            px, py = pts[-1]
            claws(px, py - 34 * s if up else py + 28 * s, 56 * s if up else 46 * s, up, seed + 50 + 6 * side)
            shape(c, ell(px, py, 58 * s if up else 50 * s, 52 * s if up else 42 * s, 24), dark if up else fur, LW, seed + 44 + side)
            if up:
                shape(c, ell(px, py + 12 * s, 30 * s, 22 * s, 18), (0.24, 0.15, 0.1), 2, seed + 47)
                for j in (-1, 0, 1):
                    shape(c, ell(px + j * 27 * s, py - 22 * s, 11 * s, 11 * s, 12), (0.24, 0.15, 0.1), 1.8, seed + 48 + j)
        hx, hy = x, yb - 530 * s
    for side in (-1, 1):
        shape(c, ell(hx + side * 108 * s, hy - 92 * s, 42 * s, 42 * s, 22), fur, LW, seed + 60 + side)
        shape(c, ell(hx + side * 108 * s, hy - 88 * s, 22 * s, 22 * s, 16), dark, 2, seed + 62 + side)
    head = smooth([(hx - 150 * s, hy + 25 * s), (hx - 140 * s, hy - 70 * s), (hx - 70 * s, hy - 125 * s), (hx + 70 * s, hy - 125 * s), (hx + 140 * s, hy - 70 * s), (hx + 150 * s, hy + 25 * s),
                   (hx + 80 * s, hy + 100 * s), (hx - 80 * s, hy + 100 * s)], 6)
    shape(c, head, fur, LW + 0.6, seed + 65)
    shape(c, ell(hx, hy + 42 * s, 78 * s, 62 * s, 28), muz, LW, seed + 66)
    shape(c, smooth([(hx - 30 * s, hy + 2 * s), (hx + 30 * s, hy + 2 * s), (hx + 14 * s, hy + 28 * s), (hx - 14 * s, hy + 28 * s)], 4), (0.14, 0.1, 0.1), 2.4, seed + 67)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3, "sleepy": 0.62}.get(expr, 0.35 if sleep else 0.15)
    for side in (-1, 1):
        ex_, ey = hx + side * 62 * s, hy - 32 * s
        if sleep and expr != "talk":
            line(c, smooth([(ex_ - 24 * s, ey), (ex_, ey + 14 * s), (ex_ + 24 * s, ey)], 4, False), 5, seed + 70 + side)
            continue
        shape(c, ell(ex_, ey, 28 * s, 27 * s, 18), (0.97, 0.93, 0.85), 2.2, seed + 70 + side)
        eye(c, ex_, ey, 23 * s, (0, 0.15) if expr != "scared" else (0, -0.4), lid, side * 0.15 if expr == "smug" else 0, bag=False, skin=fur, seed=seed + 72 + side, lw=LW, pupil=0.42)
    my = hy + 56 * s
    if expr == "talk":
        mouth(c, hx, my, 64 * s, "scream", seed + 75, lw=LW, open_=0.45)
    else:
        mouth(c, hx, my, 60 * s, {"smug": "smirk", "proud": "grin", "scared": "sad", "sleepy": "smirk"}.get(expr, "smirk"), seed + 75, lw=LW)
    if sleep:  # nightcap + z's
        cap = smooth([(hx - 100 * s, hy - 100 * s), (hx - 30 * s, hy - 200 * s), (hx + 110 * s, hy - 215 * s), (hx + 185 * s, hy - 130 * s), (hx + 100 * s, hy - 150 * s), (hx + 95 * s, hy - 100 * s)], 5)
        shape(c, cap, (0.35, 0.45, 0.75), LW, seed + 80)
        line(c, [(hx - 108 * s, hy - 98 * s), (hx + 104 * s, hy - 98 * s)], 26 * s, seed + 81, (0.95, 0.95, 0.95))
        shape(c, ell(hx + 187 * s, hy - 122 * s, 24 * s, 24 * s, 16), (0.97, 0.97, 0.97), 2.4, seed + 82)
        for k in range(3):
            label(c, "Z", hx - 150 * s - k * 55 * s, hy - 170 * s - k * 75 * s - 12 * math.sin(t * 2.5 + k), int((46 + k * 22) * max(s, 0.7)), (1, 1, 1))
    for k in range(moths):
        a = t * (1.1 + 0.15 * (k % 4)) + k * 2.4
        mx, my_ = hx + (190 + 40 * (k % 3)) * s * math.cos(a), hy - 60 * s + (150 + 30 * (k % 2)) * s * math.sin(a * 1.3)
        fl = 0.45 + 0.55 * abs(math.sin(t * 16 + k))
        for side in (-1, 1):
            shape(c, smooth([(mx, my_), (mx + side * 30 * fl * s, my_ - 22 * s), (mx + side * 34 * fl * s, my_ + 8 * s), (mx + side * 12 * s, my_ + 16 * s)], 4), (0.78, 0.7, 0.55), 2, seed + 90 + 3 * k + side)
        line(c, [(mx, my_ - 12 * s), (mx, my_ + 16 * s)], 7 * s, seed + 91 + 3 * k, (0.4, 0.32, 0.24))


def polar(c, x, yb, s, expr, seed, t=0.0, swim=False, hot=False):
    """Polar bear (a diva): creamy white coat, long neck, small round ears, long muzzle with a black nose, blue scarf.
    swim=True: only head, neck and paddling forepaws above the waterline (yb = waterline); hot=True: tongue-out sweat and
    a little hand fan. expr: talk, smug, proud, scared."""
    fur, shade, nose = (0.97, 0.95, 0.88), (0.86, 0.85, 0.82), (0.13, 0.12, 0.15)
    if swim:
        yb = yb + 250 * s + 10 * s * math.sin(t * 2.2)
    else:
        for side in (-1, 1):
            shape(c, ell(x + side * 160 * s, yb - 52 * s, 105 * s, 58 * s, 26), fur, LW, seed + side)
            shape(c, ell(x + side * 212 * s, yb - 48 * s, 44 * s, 44 * s, 22), shade, 2.6, seed + 4 + side)
            shape(c, ell(x + side * 212 * s, yb - 38 * s, 22 * s, 18 * s, 16), nose, 2, seed + 6 + side)
            for j in (-1, 0, 1):
                shape(c, ell(x + side * 212 * s + j * 20 * s, yb - 68 * s, 8 * s, 9 * s, 10), nose, 1.6, seed + 8 + j)
    body = smooth([(x - 170 * s, yb - 15 * s), (x - 215 * s, yb - 170 * s), (x - 165 * s, yb - 330 * s), (x - 85 * s, yb - 440 * s), (x - 75 * s, yb - 560 * s),
                   (x + 75 * s, yb - 560 * s), (x + 85 * s, yb - 440 * s), (x + 165 * s, yb - 330 * s), (x + 215 * s, yb - 170 * s), (x + 170 * s, yb - 15 * s)], 6)
    shape(c, body, fur, LW + 0.6, seed + 3)
    C.soft(c, body, (0.35, 0.45, 0.6), 0.16)
    r = random.Random(9)
    for k in range(12):
        px, py = x + r.uniform(-130, 130) * s, yb - r.uniform(60, 330) * s
        line(c, smooth([(px - 9 * s, py), (px, py + 9 * s), (px + 9 * s, py)], 3, False), 2.2, seed + 20 + k, (0.74, 0.74, 0.74))
    for side in (-1, 1):
        if swim:
            a = math.sin(t * 4 + (0 if side > 0 else math.pi))
            pts = smooth([(x + side * 130 * s, yb - 330 * s), (x + side * 215 * s, yb - (330 + 40 * a) * s), (x + side * 270 * s, yb - (285 + 60 * a) * s)], 4, False)
        elif hot and side == 1:
            pts = smooth([(x + 135 * s, yb - 340 * s), (x + 235 * s, yb - 330 * s), (x + 225 * s, yb - 450 * s)], 4, False)
        elif expr == "scared":
            pts = smooth([(x + side * 140 * s, yb - 340 * s), (x + side * 200 * s, yb - 300 * s), (x + side * 95 * s, yb - 430 * s)], 4, False)
        else:  # paws on the hips / resting
            pts = smooth([(x + side * 140 * s, yb - 340 * s), (x + side * 235 * s, yb - 230 * s), (x + side * 120 * s, yb - 150 * s)], 4, False)
        line(c, pts, 80 * s, seed + 40 + side, INK); line(c, pts, 72 * s, seed + 42 + side, fur)
        px, py = pts[-1]
        for j in range(4):
            shape(c, ell(px + (j - 1.5) * 22 * s, py + 40 * s, 6 * s, 13 * s, 10), nose, 1.8, seed + 50 + j)
        shape(c, ell(px, py, 50 * s, 42 * s, 24), fur, LW, seed + 44 + side)
        if hot and side == 1:  # paper hand fan
            an = 0.35 * math.sin(t * 13)
            c.save(); c.translate(px, py - 30 * s); c.rotate(an)
            shape(c, [(0, 0)] + [(120 * s * math.sin(q), -120 * s * math.cos(q)) for q in [-0.9 + 0.2 * m for m in range(10)]], (0.9, 0.4, 0.45), LW, seed + 48)
            for q in (-0.6, -0.2, 0.2, 0.6):
                line(c, [(0, 0), (115 * s * math.sin(q), -115 * s * math.cos(q))], 2, seed + 49)
            c.restore()
    # scarf
    sc = (0.25, 0.5, 0.8)
    shape(c, smooth([(x - 98 * s, yb - 440 * s), (x - 90 * s, yb - 495 * s), (x, yb - 478 * s), (x + 90 * s, yb - 495 * s), (x + 98 * s, yb - 440 * s), (x, yb - 415 * s)], 5), sc, LW, seed + 54)
    if not swim:
        shape(c, smooth([(x - 62 * s, yb - 440 * s), (x - 12 * s, yb - 430 * s), (x - 22 * s, yb - 300 * s), (x - 72 * s, yb - 306 * s)], 4), sc, LW, seed + 55)
        for k in (0, 1):
            line(c, [(x - 66 * s, yb - (345 + 40 * k) * s), (x - 20 * s, yb - (340 + 40 * k) * s)], 5, seed + 56 + k, (0.95, 0.97, 1))
    hx, hy = x, yb - 610 * s
    for side in (-1, 1):
        shape(c, ell(hx + side * 92 * s, hy - 84 * s, 29 * s, 29 * s, 20), fur, LW, seed + 60 + side)
        shape(c, ell(hx + side * 92 * s, hy - 81 * s, 14 * s, 15 * s, 14), (0.55, 0.52, 0.55), 2, seed + 62 + side)
    head = smooth([(hx - 122 * s, hy + 10 * s), (hx - 112 * s, hy - 70 * s), (hx - 55 * s, hy - 112 * s), (hx + 55 * s, hy - 112 * s), (hx + 112 * s, hy - 70 * s), (hx + 122 * s, hy + 10 * s),
                   (hx + 75 * s, hy + 112 * s), (hx - 75 * s, hy + 112 * s)], 6)
    shape(c, head, fur, LW + 0.6, seed + 65)
    shape(c, ell(hx, hy + 58 * s, 68 * s, 70 * s, 28), (1.0, 0.99, 0.95), LW, seed + 66)
    shape(c, smooth([(hx - 34 * s, hy + 6 * s), (hx + 34 * s, hy + 6 * s), (hx + 16 * s, hy + 38 * s), (hx - 16 * s, hy + 38 * s)], 4), nose, 2.4, seed + 67)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3}.get(expr, 0.15)
    for side in (-1, 1):
        ex_, ey = hx + side * 56 * s, hy - 34 * s
        eye(c, ex_, ey, 27 * s, (0, 0.15) if expr != "scared" else (-0.5, 0.1), lid, side * 0.15 if expr == "smug" else 0, bag=False, skin=fur, seed=seed + 72 + side, lw=LW, pupil=0.4)
        for j in (0, 1):  # diva lashes
            line(c, [(ex_ + side * (20 + 5 * j) * s, ey - (19 - 11 * j) * s), (ex_ + side * (37 + 6 * j) * s, ey - (31 - 13 * j) * s)], 3.4, seed + 74 + j)
    my = hy + 74 * s
    if expr == "talk":
        mouth(c, hx, my, 60 * s, "scream", seed + 75, lw=LW, open_=0.45)
    else:
        mouth(c, hx, my, 58 * s, {"smug": "smirk", "proud": "grin", "scared": "sad"}.get(expr, "smirk"), seed + 75, lw=LW)
    if hot or expr == "scared":
        C.sweat(c, hx + 135 * s, hy - 50 * s, s, 3, seed + 80)


def sheet4(out):
    W, H = 2000, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0.62, 0.78, 0.86); c.paint()
    label(c, "HOOT & ZIP — duelo 4: urso-polar + hipopótamo (falando, andando, voando)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw) in enumerate((("smug", {}), ("talk", {"hot": True}), ("scared", {}), ("proud", {"swim": True}))):
        px, py = 260 + k * 490, 740
        polar(c, px, py, 0.8, e, 1 + 100 * k, t=0.7, **kw); label(c, f"{e} {kw}", px, py + 36, 22)
    for k, (e, kw) in enumerate((("calm", {}), ("talk", {"walk": True}), ("talk", {"fly": True}), ("proud", {}))):
        px, py = 250 + k * 480, 1380
        hippo(c, px, py, 0.85, e, 1 + 100 * k, t=0.3, **kw); label(c, f"{e} {kw}", px, py + 40, 22)
    surf.write_to_png(out)


def sheet3(out):
    W, H = 2000, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "HOOT & ZIP — duelo 3: urso-grizzly (todas as expressões têm pupila)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw) in enumerate((("smug", {}), ("talk", {"paw": True}), ("proud", {"moths": 5}), ("sleepy", {}), ("scared", {}), ("smug", {"sleep": True}))):
        px, py = 320 + (k % 3) * 670, 640 + (k // 3) * 590
        if kw.get("sleep"):
            c.set_source_rgb(0.3, 0.4, 0.5); c.rectangle(px - 330, py - 480, 660, 500); c.fill()
        grizzly(c, px, py, 0.72, e, 1 + 100 * k, t=0.7, **kw); label(c, f"{e} {kw}", px, py + 36, 22)
    surf.write_to_png(out)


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
    (sheet4 if sys.argv[2:] == ["4"] else sheet3 if sys.argv[2:] == ["3"] else sheet2 if len(sys.argv) > 2 else sheet)(sys.argv[1] if len(sys.argv) > 1 else "/tmp/duel.png")

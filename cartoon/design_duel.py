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
ZIP_TAIL = True  # hz16: set to False by a shot after Zip drops his tail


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
    if ZIP_TAIL:
        line(c, smooth([(x + 40 * s, yb - 40 * s), (x + 120 * s, yb - 20 * s), (x + 170 * s, yb - 70 * s), (x + 150 * s, yb - 110 * s)], 4, False), 16 * s + 3, seed, col)
    else:  # hz16: the tail is gone (geckos can drop it), a round stub is left
        shape(c, ell(x + 66 * s, yb - 38 * s, 17 * s, 14 * s, 16), (0.75, 0.88, 0.6), LW, seed)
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


def grizzly(c, x, yb, s, expr, seed, paw=False, sleep=False, moths=0, t=0.0, coat="grizzly"):
    """Grizzly bear (front view, sitting): brown grizzled fur, shoulder hump, round ears, pale muzzle, long claws.
    paw=True: one forepaw raised, claws towards the viewer; sleep=True: lying down with a nightcap and z's;
    moths=n: moths fluttering around the head. expr: talk, smug, proud, scared, sleepy."""
    fur, dark, tip, muz = (0.52, 0.34, 0.2), (0.38, 0.24, 0.14), (0.72, 0.54, 0.34), (0.8, 0.64, 0.45)
    if coat == "pizzly":  # hz13 (19/12/2026): the 2006 Banks Island hybrid = creamy white coat with brown patches
        fur, dark, tip, muz = (0.9, 0.86, 0.74), (0.62, 0.48, 0.32), (0.97, 0.94, 0.86), (0.86, 0.78, 0.6)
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
        shape(c, ell(x, yb - 165 * s, 115 * s, 125 * s, 30), (0.62, 0.43, 0.26) if coat != "pizzly" else (0.95, 0.92, 0.84), 2.2, seed + 7)
        if coat == "pizzly":
            for (px, py, rx, ry) in ((-120, -260, 40, 30), (110, -200, 34, 44), (-60, -120, 30, 22)):
                shape(c, ell(x + px * s, yb + py * s, rx * s, ry * s, 16), (0.6, 0.44, 0.28), 1.6, seed + 8)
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


# ---------- duels 5-7 (17/12/2026): bald eagle, great horned owl, jaguar, caiman, white rhino ----------
def _tk():
    return min(1.0, B.TALK) if (B.TALK is not None and B.TALK > 0.12) else 0.0


def _lerp2(a, b2, k):
    return [(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k) for p, q in zip(a, b2)]


def _wing(c, x, y, side, k, s, col, tipcol, seed, up=0.0):
    """Bird wing from the shoulder (x, y): k = 0 folded along the body .. 1 wide open with finger feathers; up lifts the tip."""
    fold = [(0, -10), (34, 30), (44, 110), (26, 190), (8, 200), (-4, 190), (-8, 170), (-12, 120), (-14, 60), (-10, 20)]
    wide = [(0, -20), (110, -70), (230, -78), (322, -30), (296, 2), (268, 22), (222, 46), (150, 66), (80, 76), (10, 70)]
    pts = []
    for px, py in _lerp2(fold, wide, k):
        a = -up * (px / 320.0)
        pts.append((x + side * px * s, y + (py + a * 190) * s))
    if k > 0.5:  # finger feathers at the tip
        tx, ty = pts[2]
        for j in range(4):
            a = -0.42 + 0.3 * j - up * 0.55
            L = (112 - 10 * j) * (k - 0.2) * s
            bx_, by_ = tx + side * (28 - 8 * j) * s, ty + (14 + 24 * j) * s
            ex_, ey_ = bx_ + side * L * math.cos(a), by_ + L * math.sin(a)
            nx_, ny_ = -math.sin(a) * 13 * s * side, math.cos(a) * 13 * s
            shape(c, smooth([(bx_ - nx_, by_ - ny_), (ex_ - nx_ * 0.8, ey_ - ny_ * 0.8), (ex_ + nx_ * 0.4, ey_ + ny_ * 0.4), (bx_ + nx_, by_ + ny_)], 4), tipcol, LW, seed + 40 + j)
    sm = smooth(pts, 5)
    shape(c, sm, col, LW + 0.4, seed)
    C.soft(c, sm, (0.1, 0.06, 0.03), 0.15)
    for j, i in enumerate((4, 5, 6, 7, 8)):  # flight feathers
        bx, by = pts[0][0] * 0.55 + pts[i][0] * 0.45, pts[0][1] * 0.55 + pts[i][1] * 0.45
        line(c, [(bx, by), pts[i]], 2.4, seed + 2 + j, tipcol)


def eagle(c, x, yb, s, expr, seed, t=0.0, wing=0.0, up=0.0, feet=True):
    """Bald eagle (front view): dark brown body, white head, yellow hooked beak and feet. wing 0..1 opens the wings,
    up (-1..1) lifts / lowers the tips (flapping). expr: proud, smug, scared, laugh, neutral."""
    col, dark, white, yel = (0.36, 0.24, 0.16), (0.24, 0.15, 0.1), (0.98, 0.97, 0.93), (0.98, 0.76, 0.2)
    shape(c, smooth([(x - 46 * s, yb - 60 * s), (x + 46 * s, yb - 60 * s), (x + 60 * s, yb + 34 * s), (x, yb + 46 * s), (x - 60 * s, yb + 34 * s)], 4), white, LW, seed)  # tail
    for side in (-1, 1):
        if wing > 0.15:
            _wing(c, x + side * 76 * s, yb - 235 * s, side, wing, s, col, dark, seed + 10 + 8 * side, up)
    body = smooth([(x - 66 * s, yb - 24 * s), (x - 98 * s, yb - 150 * s), (x - 72 * s, yb - 262 * s), (x + 72 * s, yb - 262 * s), (x + 98 * s, yb - 150 * s), (x + 66 * s, yb - 24 * s), (x, yb)], 6)
    shape(c, body, col, LW + 0.6, seed + 3)
    C.soft(c, body, (0.1, 0.05, 0.02), 0.2)
    for k in range(9):  # chest feathers
        px, py = x + ((k % 3) - 1) * 40 * s + (10 if k // 3 % 2 else -6) * s, yb - (70 + 48 * (k // 3)) * s
        line(c, smooth([(px - 12 * s, py), (px, py + 11 * s), (px + 12 * s, py)], 3, False), 2.4, seed + 30 + k, (0.56, 0.4, 0.26))
    if wing <= 0.15:
        for side in (-1, 1):
            _wing(c, x + side * 70 * s, yb - 225 * s, side, 0.0, s, col, dark, seed + 10 + 8 * side)
    if feet:
        for side in (-1, 1):
            for j in (-1, 0, 1):
                fx = x + side * 36 * s + j * 17 * s
                line(c, [(x + side * 36 * s, yb - 14 * s), (fx, yb + 10 * s)], 13 * s, seed + 40 + j, INK)
                line(c, [(x + side * 36 * s, yb - 14 * s), (fx, yb + 10 * s)], 9 * s, seed + 43 + j, yel)
                shape(c, [(fx - 5 * s, yb + 8 * s), (fx + 5 * s, yb + 8 * s), (fx + 1 * s, yb + 26 * s)], INK, 1.4, seed + 46)
    hy = yb - 318 * s
    neck = smooth([(x - 74 * s, hy + 70 * s), (x - 50 * s, hy + 98 * s), (x - 26 * s, hy + 74 * s), (x, hy + 106 * s), (x + 26 * s, hy + 74 * s), (x + 50 * s, hy + 98 * s), (x + 74 * s, hy + 70 * s),
                   (x + 88 * s, hy), (x + 62 * s, hy - 62 * s), (x, hy - 80 * s), (x - 62 * s, hy - 62 * s), (x - 88 * s, hy)], 5)
    shape(c, neck, white, LW + 0.6, seed + 50)
    for j in (-1, 0, 1):  # crest
        line(c, [(x + j * 16 * s, hy - 76 * s), (x + j * 26 * s, hy - 98 * s)], 4, seed + 51 + j)
    lid = {"smug": 0.48, "scared": 0.0, "proud": 0.3, "laugh": 0.4}.get(expr, 0.18)
    look = {"scared": (0.3, -0.4), "smug": (0.5, 0.1)}.get(expr, (0.1, 0.1))
    for side in (-1, 1):
        eye(c, x + side * 42 * s, hy - 10 * s, 29 * s, look, lid, side * 0.2 if expr in ("proud", "smug") else 0, bag=False, skin=white, seed=seed + 54 + side, lw=LW, pupil=0.24 if expr == "scared" else 0.36)
        if expr == "scared":
            line(c, [(x + side * 20 * s, hy - 56 * s), (x + side * 60 * s, hy - 46 * s)], 5, seed + 58 + side)
        else:  # the angry eagle brow
            line(c, [(x + side * 14 * s, hy - 24 * s), (x + side * 74 * s, hy - 44 * s)], 8 * s + 1, seed + 58 + side)
    k = _tk()
    gap = (6 + 34 * k) * s if k else 0
    by = hy + 12 * s
    if k:
        shape(c, smooth([(x - 24 * s, by + 14 * s), (x + 24 * s, by + 14 * s), (x + 18 * s, by + 30 * s + gap), (x - 18 * s, by + 30 * s + gap)], 4), (0.45, 0.12, 0.12), 2.4, seed + 60)
        shape(c, smooth([(x - 21 * s, by + 22 * s + gap), (x + 21 * s, by + 22 * s + gap), (x + 4 * s, by + 46 * s + gap), (x - 4 * s, by + 46 * s + gap)], 4), yel, LW, seed + 61)
    shape(c, smooth([(x - 32 * s, by + 8 * s), (x - 16 * s, by - 14 * s), (x + 16 * s, by - 14 * s), (x + 32 * s, by + 8 * s), (x + 18 * s, by + 26 * s), (x + 4 * s, by + (46 if k else 66) * s), (x - 8 * s, by + 30 * s), (x - 22 * s, by + 24 * s)], 5), yel, LW, seed + 62)
    for side in (-1, 1):
        c.new_path(); c.set_source_rgb(*INK); c.arc(x + side * 10 * s, by + 1 * s, 3.4 * s, 0, 7); c.fill()
    if expr == "scared":
        C.sweat(c, x + 108 * s, hy - 40 * s, s, 3, seed + 64)


def hornedowl(c, x, yb, s, expr, seed, t=0.0, wing=0.0, up=0.0, glow=False, feet=True):
    """Great horned owl (front view): grey-brown barred, feather 'horns', big yellow eyes, white bib. glow=True: the eyes
    shine in the dark. expr: calm, smug, shout, neutral."""
    col, dark, bel, yel = (0.5, 0.4, 0.32), (0.3, 0.22, 0.17), (0.86, 0.76, 0.6), (1.0, 0.82, 0.2)
    for side in (-1, 1):
        if wing > 0.15:
            _wing(c, x + side * 82 * s, yb - 205 * s, side, wing, s * 0.92, col, dark, seed + 10 + 8 * side, up)
    body = smooth([(x - 70 * s, yb - 14 * s), (x - 112 * s, yb - 130 * s), (x - 100 * s, yb - 250 * s), (x + 100 * s, yb - 250 * s), (x + 112 * s, yb - 130 * s), (x + 70 * s, yb - 14 * s), (x, yb + 4 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 3)
    C.soft(c, body, (0.1, 0.06, 0.03), 0.2)
    shape(c, ell(x, yb - 108 * s, 72 * s, 94 * s, 28), bel, 2.4, seed + 4)
    for k in range(5):
        hw = (58 - 7 * abs(k - 2)) * s
        line(c, smooth([(x - hw, yb - (44 + 30 * k) * s), (x, yb - (36 + 30 * k) * s), (x + hw, yb - (44 + 30 * k) * s)], 4, False), 4, seed + 20 + k, dark)
    if wing <= 0.15:
        for side in (-1, 1):
            _wing(c, x + side * 80 * s, yb - 215 * s, side, 0.0, s, col, dark, seed + 10 + 8 * side)
    if feet:
        for side in (-1, 1):
            shape(c, ell(x + side * 36 * s, yb - 6 * s, 30 * s, 18 * s, 16), bel, LW, seed + 40 + side)
            for j in (-1, 0, 1):
                fx = x + side * 36 * s + j * 16 * s
                shape(c, [(fx - 5 * s, yb + 6 * s), (fx + 5 * s, yb + 6 * s), (fx, yb + 24 * s)], INK, 1.4, seed + 43 + j)
    hy = yb - 285 * s
    for side in (-1, 1):  # the horns: feather tufts
        shape(c, smooth([(x + side * 34 * s, hy - 66 * s), (x + side * 106 * s, hy - 138 * s), (x + side * 104 * s, hy - 40 * s)], 4), dark, LW, seed + 48 + side)
    head = smooth([(x - 118 * s, hy + 10 * s), (x - 100 * s, hy - 62 * s), (x - 40 * s, hy - 84 * s), (x + 40 * s, hy - 84 * s), (x + 100 * s, hy - 62 * s), (x + 118 * s, hy + 10 * s), (x + 70 * s, hy + 72 * s), (x - 70 * s, hy + 72 * s)], 6)
    shape(c, head, col, LW + 0.6, seed + 50)
    shape(c, smooth([(x - 62 * s, hy + 62 * s), (x, hy + 50 * s), (x + 62 * s, hy + 62 * s), (x, hy + 96 * s)], 5), (0.98, 0.96, 0.9), 2.4, seed + 51)  # bib
    lid = {"calm": 0.42, "smug": 0.5, "shout": 0.0}.get(expr, 0.2)
    for side in (-1, 1):
        ex_, ey = x + side * 50 * s, hy - 6 * s
        shape(c, ell(ex_, ey, 50 * s, 49 * s, 28), (0.78, 0.6, 0.42), LW, seed + 52 + side)
        if glow:
            g = cairo.RadialGradient(ex_, ey, 10 * s, ex_, ey, 95 * s); g.add_color_stop_rgba(0, 1, 0.85, 0.2, 0.55); g.add_color_stop_rgba(1, 1, 0.85, 0.2, 0)
            c.new_path(); c.arc(ex_, ey, 95 * s, 0, 7); c.set_source(g); c.fill()
        shape(c, ell(ex_, ey, 37 * s, 37 * s, 26), yel, LW, seed + 54 + side)
        py = ey + (10 if lid > 0.3 else 0) * s
        c.new_path(); c.set_source_rgb(*INK); c.arc(ex_, py, 16 * s, 0, 7); c.fill()
        c.new_path(); c.set_source_rgb(1, 1, 1); c.arc(ex_ + 6 * s, py - 6 * s, 5 * s, 0, 7); c.fill()
        if lid > 0.02:  # flat, unimpressed lid
            yl = ey - 37 * s + 74 * s * lid * 0.8
            c.save(); c.new_path(); c.arc(ex_, ey, 37 * s, 0, 7); c.clip(); c.new_path(); c.set_source_rgb(0.62, 0.46, 0.32); c.rectangle(ex_ - 40 * s, ey - 40 * s, 80 * s, yl - ey + 40 * s); c.fill(); c.restore(); c.new_path()
            line(c, [(ex_ - 36 * s, yl), (ex_ + 36 * s, yl)], LW + 1, seed + 56 + side)
    for side in (-1, 1):
        line(c, [(x + side * 8 * s, hy - 26 * s), (x + side * 92 * s, hy - 62 * s)], 10 * s + 1, seed + 58 + side, dark)
    k = _tk()
    gap = (6 + 30 * k) * s if k else 0
    by = hy + 12 * s
    if k:
        shape(c, smooth([(x - 15 * s, by + 10 * s), (x + 15 * s, by + 10 * s), (x + 12 * s, by + 22 * s + gap), (x - 12 * s, by + 22 * s + gap)], 4), (0.45, 0.12, 0.12), 2.4, seed + 60)
        shape(c, [(x - 13 * s, by + 18 * s + gap), (x + 13 * s, by + 18 * s + gap), (x, by + 36 * s + gap)], (0.25, 0.23, 0.25), 2.4, seed + 61)
    shape(c, smooth([(x - 19 * s, by + 4 * s), (x, by - 10 * s), (x + 19 * s, by + 4 * s), (x + 3 * s, by + (30 if k else 44) * s), (x - 3 * s, by + (30 if k else 44) * s)], 4), (0.25, 0.23, 0.25), LW, seed + 62)


def _rosettes(c, pts, n_seed, col, r0, area):
    r = random.Random(n_seed)
    c.save(); c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    for (px, py) in area:
        px += r.uniform(-4, 4); py += r.uniform(-4, 4)
        a0 = r.uniform(0, 6)
        for j in range(4):
            a = a0 + j * 1.57
            line(c, ell(px, py, r0, r0 * 0.8, 5, a, a + 1.0), r0 * 0.42, n_seed + j, col)
        c.new_path(); c.set_source_rgb(*col); c.arc(px, py, r0 * 0.2, 0, 7); c.fill()
    c.restore(); c.new_path()


def jaguar(c, x, yb, s, expr, seed, t=0.0, walk=False, leap=False, crouch=0.0, napkin=False, swim=False, coat="jaguar"):
    """Jaguar (side view, facing right): golden coat with rosettes, stocky, big head. walk: legs step; leap: stretched
    legs; crouch 0..1: belly to the ground, hips wiggling; napkin: dinner bib; swim: only head and back (yb = waterline)."""
    col, bel, blk, ros = (0.93, 0.68, 0.3), (0.99, 0.93, 0.78), (0.13, 0.1, 0.1), (0.3, 0.17, 0.08)
    tig = coat == "tiger"
    chee = coat == "cheetah"
    leo = coat in ("lion", "lioness", "puma")
    if leo:  # hz14 (20/12/2026): plain tawny coat, pale belly, dark tail tuft; the male gets a big mane
        col, bel, ros = (0.87, 0.67, 0.38), (0.98, 0.91, 0.76), (0.36, 0.22, 0.12)
    if coat == "puma":  # qv28 (31/12/2026): onça-parda / suçuarana = plain greyish-tawny coat, cream belly, BLACK tail tip
        col, bel, ros = (0.76, 0.58, 0.4), (0.97, 0.93, 0.85), (0.14, 0.11, 0.1)
    if tig:  # hz08 (18/12/2026): bright orange, white belly and cheeks, black stripes
        col, bel, ros = (0.97, 0.55, 0.16), (1, 0.98, 0.94), (0.1, 0.08, 0.08)
    yf = yb  # feet line
    hs, lw_leg = 1.0, 58
    if chee:  # hz12 (19/12/2026): cheetah = pale gold, solid black spots, black "tear lines", long thin legs, small head
        col, bel, ros = (0.95, 0.76, 0.42), (1, 0.97, 0.88), (0.1, 0.08, 0.07)
        yb = yb - 62 * s
        hs, lw_leg = 0.8, 42
    if swim:
        yb = yb + 150 * s + 6 * s * math.sin(t * 5)
    d = 58 * crouch * s
    wig = 9 * s * math.sin(t * 15) * crouch
    tail = smooth([(x - 205 * s + wig, yb - 165 * s + d), (x - 280 * s, yb - (190 + 24 * math.sin(t * 3)) * s + d), (x - 318 * s, yb - (265 + 40 * math.sin(t * 3 + 1)) * s + d), (x - 285 * s, yb - (310 + 44 * math.sin(t * 3 + 1.4)) * s + d)], 5, False)
    line(c, tail, 32 * s + 4, seed, INK); line(c, tail, 32 * s - 2, seed + 1, col)
    if leo:
        shape(c, ell(tail[-1][0], tail[-1][1], 26 * s, 34 * s, 14), ros, LW, seed + 3)
    else:
        for j in (9, 11, 13):
            line(c, [tail[j], tail[min(j + 1, len(tail) - 1)]], 30 * s - 2, seed + 2, ros)
    legs = (-165, -105, 70, 135)
    if not swim:
        for k in (1, 3, 0, 2):
            lx = legs[k]
            top = yb - 100 * s + d
            if leap:
                fx, fy = ((lx - 105) * s, yf + 12 * s) if k < 2 else ((lx + 120) * s, yf - 62 * s)
            else:
                f = (34 * math.sin(t * 8 + (0 if k in (0, 3) else math.pi))) if walk else 0
                fx, fy = (lx + f) * s, yf - (max(0, 14 * math.sin(t * 8 + (0 if k in (0, 3) else math.pi) + 1.4)) if walk else 0) * s
            lcol = col if k in (0, 2) else (0.82, 0.57, 0.24)
            mid = ((lx * s + fx) / 2 + x + (-12 if k < 2 else 8) * s, (top + fy) / 2)
            p_ = smooth([(x + lx * s + (wig if k < 2 else 0), top), mid, (x + fx, fy - 18 * s)], 4, False)
            line(c, p_, lw_leg * s + 5, seed + 5 + k, INK); line(c, p_, lw_leg * s - 1, seed + 9 + k, lcol)
            if chee:
                for j in range(3):
                    q_ = p_[min(len(p_) - 1, 2 + j * 3)]
                    c.new_path(); c.set_source_rgb(*ros); c.arc(q_[0] + 4 * s, q_[1], 5 * s, 0, 7); c.fill()
            shape(c, ell(x + fx + 12 * s, fy - 12 * s, (30 if chee else 37) * s, 19 * s, 18), lcol, LW, seed + 13 + k)
            for j in (0, 1):
                line(c, [(x + fx + (18 + 13 * j) * s, fy - 12 * s), (x + fx + (20 + 13 * j) * s, fy - 1 * s)], 2.2, seed + 17 + j)
    body = smooth([(x - 215 * s + wig, yb - 85 * s + d), (x - 222 * s + wig, yb - 190 * s + d * 0.7), (x - 110 * s, yb - 232 * s + d), (x + 60 * s, yb - 236 * s + d), (x + 178 * s, yb - 215 * s + d), (x + 190 * s, yb - 100 * s + d), (x + 60 * s, yb - 72 * s + d), (x - 110 * s, yb - 78 * s + d)], 6)
    shape(c, body, col, LW + 0.6, seed + 20)
    area = [(x + (-185 + 52 * i + (26 if j % 2 else 0)) * s, yb + (-206 + 38 * j) * s + d) for j in range(4) for i in range(8)]
    if tig:
        c.save(); c.new_path(); c.move_to(*body[0])
        for q in body[1:]:
            c.line_to(*q)
        c.close_path(); c.clip()
        shape(c, smooth([(x - 200 * s, yb - 70 * s + d), (x - 40 * s, yb - 118 * s + d), (x + 150 * s, yb - 120 * s + d), (x + 190 * s, yb - 60 * s + d)], 4), bel, 2, seed + 70)
        for k in range(9):
            bx = x + (-196 + 44 * k) * s + (wig if k < 4 else 0)
            w_ = (15 - abs(k - 4)) * s
            line(c, smooth([(bx - 8 * s, yb - 250 * s + d), (bx + 10 * s, yb - 200 * s + d), (bx - 6 * s, yb - 160 * s + d), (bx + 6 * s, yb - 128 * s + d)], 4, False), w_, seed + 71 + k, ros)
        c.restore(); c.new_path()
    elif leo:
        c.save(); c.new_path(); c.move_to(*body[0])
        for q in body[1:]:
            c.line_to(*q)
        c.close_path(); c.clip()
        shape(c, smooth([(x - 200 * s, yb - 70 * s + d), (x - 40 * s, yb - 112 * s + d), (x + 150 * s, yb - 114 * s + d), (x + 190 * s, yb - 60 * s + d)], 4), bel, 2, seed + 70)
        c.restore(); c.new_path()
    elif chee:
        c.save(); c.new_path(); c.move_to(*body[0])
        for q in body[1:]:
            c.line_to(*q)
        c.close_path(); c.clip()
        shape(c, smooth([(x - 200 * s, yb - 70 * s + d), (x - 40 * s, yb - 112 * s + d), (x + 150 * s, yb - 114 * s + d), (x + 190 * s, yb - 60 * s + d)], 4), bel, 2, seed + 70)
        rr = random.Random(seed + 7)
        for (px, py) in area:
            c.new_path(); c.set_source_rgb(*ros); c.arc(px + rr.uniform(-9, 9) * s, py + rr.uniform(-7, 7) * s, (7 + rr.uniform(0, 3)) * s, 0, 7); c.fill()
        c.restore(); c.new_path()
    else:
        _rosettes(c, body, 77, ros, 15 * s, area)
    C.soft(c, body, (0.3, 0.14, 0.02), 0.14)
    line(c, body, LW + 0.6, seed + 20, closed=True)
    hx, hy = x + 200 * s, yb - 232 * s + d * 0.9
    if chee:
        hx, hy = hx - 14 * s, hy - 14 * s
    c.save(); c.translate(hx, hy); c.scale(hs, hs); c.translate(-hx, -hy)
    if coat == "lion":  # the mane: a ring of shaggy brown tufts behind the head
        mane = []
        for k in range(22):
            a = k * 2 * math.pi / 22
            r_ = (158 if k % 2 else 132) * s
            mane.append((hx + r_ * math.cos(a), hy + 10 * s + r_ * 1.05 * math.sin(a)))
        shape(c, smooth(mane, 4), (0.62, 0.36, 0.14), LW + 0.6, seed + 22)
        shape(c, ell(hx, hy + 10 * s, 122 * s, 126 * s, 26), (0.74, 0.46, 0.2), 2, seed + 23)
    for side in (-1, 1):
        shape(c, ell(hx + side * 74 * s, hy - 74 * s, 30 * s, 30 * s, 20), col, LW, seed + 24 + side)
        shape(c, ell(hx + side * 74 * s, hy - 72 * s, 16 * s, 17 * s, 14), blk, 2, seed + 26 + side)
    head = smooth([(hx - 106 * s, hy + 12 * s), (hx - 94 * s, hy - 58 * s), (hx - 40 * s, hy - 88 * s), (hx + 40 * s, hy - 88 * s), (hx + 94 * s, hy - 58 * s), (hx + 106 * s, hy + 12 * s), (hx + 64 * s, hy + 82 * s), (hx - 64 * s, hy + 82 * s)], 6)
    shape(c, head, col, LW + 0.6, seed + 30)
    if tig:
        for side in (-1, 1):  # white cheeks + brow spots, forehead and cheek stripes
            shape(c, smooth([(hx + side * 30 * s, hy + 20 * s), (hx + side * 104 * s, hy + 6 * s), (hx + side * 112 * s, hy + 50 * s), (hx + side * 60 * s, hy + 86 * s)], 4), bel, 1.6, seed + 80 + side)
            shape(c, ell(hx + side * 42 * s, hy - 48 * s, 15 * s, 9 * s, 12), bel, 1.4, seed + 82 + side)
            for j in range(3):
                line(c, [(hx + side * (102 - 4 * j) * s, hy + (14 + 20 * j) * s), (hx + side * (70 - 6 * j) * s, hy + (20 + 22 * j) * s)], 7 * s, seed + 84 + j, ros)
            line(c, [(hx + side * 94 * s, hy - 40 * s), (hx + side * 66 * s, hy - 28 * s)], 8 * s, seed + 88, ros)
        for j, w_ in enumerate((52, 40, 28)):
            line(c, smooth([(hx - w_ * s, hy - (78 - 12 * j) * s), (hx, hy - (68 - 12 * j) * s), (hx + w_ * s, hy - (78 - 12 * j) * s)], 3, False), 7 * s, seed + 90 + j, ros)
    elif leo:
        if coat == "puma":  # dark marks on each side of the white muzzle + dark backs of the ears
            for side in (-1, 1):
                shape(c, ell(hx + side * 40 * s, hy + 44 * s, 22 * s, 14 * s, 12, side * 0.4), ros, 1.4, seed + 86 + side)
    elif chee:
        for (dx, dy) in ((-22, -70), (0, -62), (22, -70), (-46, -56), (46, -56), (0, -44)):
            c.new_path(); c.set_source_rgb(*ros); c.arc(hx + dx * s, hy + dy * s, 5 * s, 0, 7); c.fill()
    else:
        for (dx, dy) in ((-22, -70), (0, -62), (22, -70), (-40, -52), (40, -52), (0, -42), (-88, 20), (88, 20), (-78, 40), (78, 40), (-92, -6), (92, -6)):
            c.new_path(); c.set_source_rgb(*ros); c.arc(hx + dx * s, hy + dy * s, 6 * s, 0, 7); c.fill()
    shape(c, ell(hx, hy + 48 * s, 62 * s, 42 * s, 26), bel, LW, seed + 31)
    if chee:  # the black "tear lines" from the inner eye to the mouth corners
        for side in (-1, 1):
            line(c, smooth([(hx + side * 26 * s, hy - 2 * s), (hx + side * 34 * s, hy + 30 * s), (hx + side * 50 * s, hy + 62 * s)], 3, False), 8 * s + 1, seed + 95 + side, ros)
    lid = {"smug": 0.46, "scared": 0.0, "proud": 0.3, "hunt": 0.36, "calm": 0.4}.get(expr, 0.15)
    for side in (-1, 1):
        eye(c, hx + side * 44 * s, hy - 14 * s, 28 * s, (0.45, 0.1) if expr != "scared" else (-0.4, -0.2), lid, side * 0.22 if expr in ("smug", "hunt") else 0, bag=False, skin=col, seed=seed + 32 + side, lw=LW, pupil=0.34)
        for j in (0, 1, 2):
            line(c, [(hx + side * 40 * s, hy + (44 + 9 * j) * s), (hx + side * 116 * s, hy + (34 + 16 * j) * s)], 1.8, seed + 36 + j)
    shape(c, smooth([(hx - 22 * s, hy + 16 * s), (hx + 22 * s, hy + 16 * s), (hx, hy + 38 * s)], 4), (0.75, 0.35, 0.36), 2.6, seed + 40)
    k = _tk()
    if k:
        mouth(c, hx, hy + 50 * s, 62 * s, "talk", seed + 41, lw=LW)
        for side in (-1, 1):
            shape(c, [(hx + side * 20 * s - 5 * s, hy + 50 * s), (hx + side * 20 * s + 5 * s, hy + 50 * s), (hx + side * 20 * s, hy + 66 * s)], (1, 0.99, 0.94), 1.6, seed + 42)
    else:
        mouth(c, hx, hy + 52 * s, 58 * s, {"scared": "sad", "proud": "grin"}.get(expr, "smirk"), seed + 41, lw=LW)
    if napkin:
        shape(c, smooth([(hx - 66 * s, hy + 80 * s), (hx, hy + 96 * s), (hx + 66 * s, hy + 80 * s), (hx + 50 * s, hy + 150 * s), (hx, hy + 196 * s), (hx - 50 * s, hy + 150 * s)], 4), (1, 0.99, 0.96), LW, seed + 50)
        line(c, [(hx - 40 * s, hy + 138 * s), (hx, hy + 166 * s), (hx + 40 * s, hy + 138 * s)], 3, seed + 51, (0.8, 0.25, 0.25))
    c.restore()


def caiman(c, x, yb, s, expr, seed, t=0.0, walk=False, bow=False, swim=False, jaw=None, kind="caiman", tear=False, ring=False):
    """Yacare caiman (side view, facing right): olive back with scutes and dark bands, pale belly, long toothy jaws that open
    with the voice. walk: legs run; bow: dinner bow tie; swim: only the top half above the waterline (yb)."""
    col, bel, dk = (0.46, 0.5, 0.3), (0.9, 0.86, 0.62), (0.3, 0.34, 0.2)
    # hz09 (18/12/2026): kind="gator" = American alligator (dark, broad rounded U snout, lower teeth hidden by the
    # overbite); kind="croc" = American crocodile (light grey-green, slender pointed V snout, 4th lower tooth showing)
    SN = {"caiman": (1.0, 1.0), "gator": (0.86, 1.7), "croc": (1.2, 0.7)}[kind]
    if kind == "gator":
        col, bel, dk = (0.24, 0.27, 0.22), (0.86, 0.84, 0.7), (0.15, 0.17, 0.14)
    elif kind == "croc":
        col, bel, dk = (0.6, 0.62, 0.44), (0.95, 0.92, 0.72), (0.4, 0.42, 0.3)
    if swim:
        yb = yb + 62 * s + 5 * s * math.sin(t * 6)
    sw = math.sin(t * (9 if (walk or swim) else 2.5))
    if not swim:
        for k, lx in enumerate((-95, 75, -60, 110)):
            f = 26 * math.sin(t * 13 + k * 1.6) if walk else 0
            lc = dk if k < 2 else col
            p_ = [(x + lx * s, yb - 50 * s), (x + (lx - 14 + f * 0.4) * s, yb - 26 * s), (x + (lx + f) * s, yb - 9 * s)]
            line(c, p_, 32 * s + 4, seed + k, INK); line(c, p_, 32 * s - 2, seed + 4 + k, lc)
            for j in range(3):
                line(c, [(x + (lx + f) * s, yb - 8 * s), (x + (lx + f + 10 + 12 * j) * s, yb - 1 * s)], 6 * s, seed + 8 + j, lc)
    body = smooth([(x - 300 * s, yb - (58 + 26 * sw) * s), (x - 210 * s, yb - (62 + 12 * sw) * s), (x - 110 * s, yb - 92 * s), (x + 20 * s, yb - 112 * s), (x + 130 * s, yb - 100 * s), (x + 150 * s, yb - 44 * s), (x + 30 * s, yb - 22 * s), (x - 110 * s, yb - 26 * s), (x - 210 * s, yb - (36 - 8 * sw) * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 12)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x - 230 * s, yb - 20 * s), (x - 60 * s, yb - 46 * s), (x + 160 * s, yb - 58 * s), (x + 170 * s, yb), (x - 220 * s, yb)], 4), bel, 2.2, seed + 13)
    for k in range(6):
        bx = x - (230 - 62 * k) * s
        line(c, [(bx, yb - 130 * s), (bx - 12 * s, yb - 60 * s)], 13 * s, seed + 14 + k, dk)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 12, closed=True)
    for k in range(9):
        bx = x - (250 - 43 * k) * s
        rel = -250 + 43 * k
        prof = ((-300, 58 + 26 * sw), (-210, 62 + 12 * sw), (-110, 92), (20, 112), (130, 100))  # the body's top line
        by = yb - 94 * s
        for (xa, ya), (xb, yb2) in zip(prof, prof[1:]):
            if xa <= rel <= xb:
                by = yb - (ya + (yb2 - ya) * (rel - xa) / (xb - xa) + 1) * s
        shape(c, [(bx - 15 * s, by + 8 * s), (bx + 2 * s, by - 17 * s), (bx + 17 * s, by + 8 * s)], dk, 2.2, seed + 21 + k)
    hx, hy = x + 140 * s, yb - 92 * s
    k = _tk() if jaw is None else jaw
    op = 0.05 + 0.5 * k
    def R(px, py, a):
        if px > 40:  # snout: longer/shorter and fatter/slimmer by kind (tip rounder for the gator)
            px = 40 + (px - 40) * SN[0]
            py = 14 + (py - 14) * (SN[1] if px > 120 else 1 + (SN[1] - 1) * (px - 40) / 80)
        return (hx + (px * math.cos(a) - py * math.sin(a)) * s, hy + (px * math.sin(a) + py * math.cos(a)) * s)
    lo, hi = op * 0.55, -op
    if k > 0.05:
        shape(c, [R(-10, 10, 0), R(176, 6, hi), R(176, 26, lo)], (0.8, 0.4, 0.42), 2, seed + 31)
    shape(c, smooth([R(-40, 4, lo), R(60, 14, lo), R(180, 16, lo), R(196, 30, lo), R(170, 46, lo), R(40, 52, lo), R(-44, 44, lo)], 5), bel, LW, seed + 32)
    for j in range(7):
        a_ = 34 + 22 * j
        if kind == "gator" and k <= 0.05:
            continue
        tall = 1 if not (kind == "croc" and j == 3) else 2.4
        shape(c, [R(a_, 17, lo), R(a_ + 10, 17, lo), R(a_ + 5, 17 - 16 * tall, lo)], (1, 0.99, 0.94), 1.5, seed + 33 + j)
    shape(c, smooth([R(-62, 26, 0), R(-66, -30, hi * 0.4), R(-10, -62, hi), R(42, -40, hi), R(120, -22, hi), R(186, -26, hi), R(206, -4, hi), R(186, 12, hi), R(60, 14, hi)], 5), col, LW + 0.6, seed + 41)
    for j in range(7):
        a_ = 44 + 21 * j
        shape(c, [R(a_, 10, hi), R(a_ + 10, 10, hi), R(a_ + 5, 25, hi)], (1, 0.99, 0.94), 1.5, seed + 43 + j)
    nx, ny = R(188, -20, hi)
    c.new_path(); c.set_source_rgb(*INK); c.arc(nx, ny, 5 * s, 0, 7); c.fill()
    if kind == "croc" and k <= 0.05:  # the 4th lower tooth sticks up outside the closed jaw (NPS)
        shape(c, [R(100, 22, lo), R(114, 22, lo), R(108, -12, lo)], (1, 0.99, 0.94), 2, seed + 49)
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.25, "puzzled": 0.12}.get(expr, 0.15)
    look = {"scared": (-0.6, -0.1), "puzzled": (0.1, -0.6)}.get(expr, (0.45, 0))
    for j, (ex_, ey_) in enumerate(((22, -74), (-24, -70))):
        px, py = R(ex_, ey_, hi * 0.8)
        eye(c, px, py, 29 * s, look, lid + (0.22 if expr == "puzzled" and j else 0), 0, bag=False, skin=col, seed=seed + 52 + j, lw=LW, pupil=0.25 if expr == "scared" else 0.34)
    if ring:  # QA/teaching ring around the 4th lower tooth (hz09)
        px, py = R(108, 0, lo)
        c.new_path(); c.set_source_rgb(0.85, 0.12, 0.1); c.set_line_width(7); c.arc(px, py, 46 * s, 0, 7); c.stroke()
    if tear:  # the crocodile's salt glands on the tongue: a salty drop
        px, py = R(90, 26, lo)
        q = (t * 1.3) % 1
        shape(c, smooth([(px, py + 40 * q * s), (px + 9 * s, py + (58 + 40 * q) * s), (px, py + (66 + 40 * q) * s), (px - 9 * s, py + (58 + 40 * q) * s)], 4), (0.75, 0.9, 1), 1.6, seed + 59)
    if bow:
        bx, by = hx - 24 * s, hy + 62 * s
        for side in (-1, 1):
            shape(c, [(bx, by), (bx + side * 44 * s, by - 24 * s), (bx + side * 44 * s, by + 24 * s)], (0.8, 0.18, 0.25), 2.8, seed + 56 + side)
        shape(c, ell(bx, by, 10 * s, 11 * s, 12), (0.8, 0.18, 0.25), 2.6, seed + 58)
    if expr == "scared":
        C.sweat(c, hx - 70 * s, hy - 96 * s, s, 3, seed + 60)


def rhino(c, x, yb, s, expr, seed, t=0.0, walk=False, squint=True, dust=False):
    """White rhino (side view, facing right): big grey body with a shoulder hump, low square-lipped head, two horns. He is
    short-sighted: squinting eyes. walk: legs gallop; dust: dust cloud behind. expr: angry, proud, calm, happy."""
    col, dk, horn = (0.66, 0.66, 0.68), (0.5, 0.5, 0.54), (0.9, 0.85, 0.74)
    if dust:
        for k in range(8):
            a = (t * 3 + k * 0.37) % 1.0
            c.new_path(); c.set_source_rgba(0.9, 0.8, 0.6, 0.75 * (1 - a)); c.arc(x - (210 + 190 * a) * s, yb - (14 + 80 * a * ((k * 7) % 5) / 4) * s, (22 + 44 * a) * s, 0, 7); c.fill()
    ph = t * 14
    bob = (9 * abs(math.sin(ph))) * s if walk else 0
    for k, lx in enumerate((-110, 120, -175, 60)):
        f = 44 * math.sin(ph + (0, math.pi, 0.6, math.pi + 0.6)[k]) if walk else 0
        lf = max(0, 18 * math.cos(ph + (0, math.pi, 0.6, math.pi + 0.6)[k])) if walk else 0
        lc = dk if k < 2 else col
        X0, X1 = x + lx * s, x + (lx + f) * s
        shape(c, [(X0 - 36 * s, yb - 130 * s), (X0 + 36 * s, yb - 130 * s), (X1 + 33 * s, yb - lf * s), (X1 - 33 * s, yb - lf * s)], lc, LW, seed + k)
        for j in (-1, 0, 1):
            shape(c, ell(X1 + j * 20 * s, yb - (7 + lf) * s, 9 * s, 8 * s, 10), horn, 1.8, seed + 4 + j)
    yb -= bob
    line(c, smooth([(x - 232 * s, yb - 215 * s), (x - 262 * s, yb - 180 * s), (x - 258 * s, yb - 130 * s)], 4, False), 9 * s + 2, seed + 8)
    body = smooth([(x - 225 * s, yb - 95 * s), (x - 240 * s, yb - 220 * s), (x - 130 * s, yb - 275 * s), (x + 10 * s, yb - 262 * s), (x + 110 * s, yb - 305 * s), (x + 190 * s, yb - 230 * s), (x + 175 * s, yb - 100 * s), (x + 60 * s, yb - 68 * s), (x - 110 * s, yb - 66 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 10)
    C.soft(c, body, (0.2, 0.2, 0.28), 0.16)
    for (a0, b0, a1, b1) in ((-95, -262, -118, -150), (95, -285, 84, -120)):  # skin folds
        line(c, smooth([(x + a0 * s, yb + b0 * s), (x + (a0 + a1 + 30) / 2 * s, yb + (b0 + b1) / 2 * s), (x + a1 * s, yb + b1 * s)], 4, False), 3, seed + 12, dk)
    hx, hy = x + 215 * s, yb - 205 * s
    for side in (0, 1):  # ears
        ex_ = hx + (-44 + 40 * side) * s
        shape(c, smooth([(ex_ - 16 * s, hy - 52 * s), (ex_ - 12 * s, hy - 100 * s), (ex_ + 4 * s, hy - 118 * s), (ex_ + 18 * s, hy - 92 * s), (ex_ + 14 * s, hy - 52 * s)], 4), col, LW, seed + 14 + side)
        line(c, [(ex_ + 2 * s, hy - 64 * s), (ex_ + 3 * s, hy - 98 * s)], 5 * s, seed + 16, (0.85, 0.6, 0.6))
    head = smooth([(hx - 80 * s, hy + 40 * s), (hx - 74 * s, hy - 46 * s), (hx - 8 * s, hy - 72 * s), (hx + 70 * s, hy - 34 * s), (hx + 140 * s, hy + 34 * s), (hx + 148 * s, hy + 104 * s), (hx + 90 * s, hy + 124 * s), (hx + 6 * s, hy + 96 * s)], 6)
    k = _tk()
    if k:  # lower jaw drops under the square lip
        g_ = (10 + 40 * k) * s
        shape(c, smooth([(hx + 14 * s, hy + 88 * s), (hx + 138 * s, hy + 96 * s), (hx + 128 * s, hy + 118 * s + g_), (hx + 60 * s, hy + 124 * s + g_), (hx + 16 * s, hy + 104 * s + g_ * 0.5)], 5), col, LW, seed + 18)
        shape(c, smooth([(hx + 30 * s, hy + 92 * s), (hx + 130 * s, hy + 100 * s), (hx + 116 * s, hy + 108 * s + g_), (hx + 60 * s, hy + 110 * s + g_)], 4), (0.72, 0.32, 0.36), 2.4, seed + 19)
    shape(c, head, col, LW + 0.6, seed + 20)
    C.soft(c, head, (0.2, 0.2, 0.28), 0.12)
    shape(c, smooth([(hx + 92 * s, hy - 8 * s), (hx + 130 * s, hy - 92 * s), (hx + 182 * s, hy - 178 * s), (hx + 172 * s, hy - 74 * s), (hx + 146 * s, hy + 44 * s)], 5), horn, LW, seed + 21)  # front horn
    shape(c, smooth([(hx + 38 * s, hy - 46 * s), (hx + 64 * s, hy - 104 * s), (hx + 84 * s, hy - 24 * s)], 4), horn, LW, seed + 22)
    c.new_path(); c.set_source_rgb(*INK); c.arc(hx + 124 * s, hy + 62 * s, 8 * s, 0, 7); c.fill()
    lid = 0.5 if squint else 0.0
    for j, ex_ in enumerate((hx + 46 * s, hx - 4 * s)):
        eye(c, ex_, hy - 14 * s, 25 * s, (0.5, 0) if squint else (0.5, 0.1), lid, 0.22 * (1 if j else -1) if expr == "angry" else 0, bag=False, skin=col, seed=seed + 24 + j, lw=LW, pupil=0.3)
        if squint:  # squeezing the lower lid too: he really can't see
            line(c, smooth([(ex_ - 22 * s, hy + 6 * s), (ex_, hy + 13 * s), (ex_ + 22 * s, hy + 6 * s)], 3, False), 4, seed + 26 + j)
    if not k:
        if expr in ("proud", "happy"):
            line(c, smooth([(hx + 44 * s, hy + 80 * s), (hx + 90 * s, hy + 104 * s), (hx + 138 * s, hy + 84 * s)], 4, False), LW + 1, seed + 28)
        else:
            line(c, smooth([(hx + 50 * s, hy + 102 * s), (hx + 92 * s, hy + 88 * s), (hx + 138 * s, hy + 96 * s)], 4, False), LW + 1, seed + 28)


def tiger(c, x, yb, s, expr, seed, **kw):
    """Bengal/Amur tiger: the jaguar body with the tiger coat (hz08)."""
    jaguar(c, x, yb, s, expr, seed, coat="tiger", **kw)


def gator(c, x, yb, s, expr, seed, **kw):
    caiman(c, x, yb, s, expr, seed, kind="gator", **kw)


def amcroc(c, x, yb, s, expr, seed, **kw):
    caiman(c, x, yb, s, expr, seed, kind="croc", **kw)


def gorilla(c, x, yb, s, expr, seed, **kw):
    import design_powers as DP
    DP.gorilla(c, x, yb, s, expr, seed, **kw)


CANIDS = {  # body, back, belly, marks, muzzle, ear style, back slope (front - hip height), tail
    "wolf": ((0.64, 0.64, 0.68), (0.4, 0.4, 0.45), (0.94, 0.92, 0.88), None, (0.94, 0.92, 0.88), "point", 0, "bushy"),
    "hyena": ((0.8, 0.66, 0.44), (0.5, 0.38, 0.24), (0.9, 0.82, 0.64), "spots", (0.24, 0.2, 0.18), "round", 60, "tuft"),
    "shyena": ((0.84, 0.8, 0.7), (0.3, 0.28, 0.26), (0.92, 0.9, 0.84), "stripes", (0.22, 0.2, 0.19), "point", 50, "tuft"),
}


def canid(c, x, yb, s, expr, seed, t=0.0, kind="wolf", walk=False, run=False, howl=0.0, bone=False):
    """Wolf / spotted hyena / striped hyena (side body facing right, front-facing head like the jaguar). walk/run: legs
    step (run = faster, longer); howl 0..1: head tilts up with the muzzle open; bone: a bone in the jaws. expr: calm,
    smug, angry, scared, laugh, proud."""
    col, back, bel, marks, muz, ears, slope, tailk = CANIDS[kind]
    ph = t * (16 if run else 9)
    bob = (8 * abs(math.sin(ph))) * s if (walk or run) else 0
    top_f, top_h = 230 + slope * 0.5, 230 - slope * 0.5
    legs = (-165, -120, 95, 140)
    for k in (1, 3, 0, 2):
        lx = legs[k]
        st = 0 if k in (0, 3) else math.pi
        amp = 46 if run else 30
        f = amp * math.sin(ph + st) if (walk or run) else 0
        lift = max(0, 22 * math.sin(ph + st + 1.4)) if (walk or run) else 0
        top = yb - (top_h if k < 2 else top_f) * s * 0.52
        fx, fy = x + (lx + f) * s, yb - lift * s
        lcol = col if k in (0, 2) else back
        mid = ((x + lx * s + fx) / 2 + (-10 if k < 2 else 6) * s, (top + fy) / 2)
        p_ = smooth([(x + lx * s, top), mid, (fx, fy - 14 * s)], 4, False)
        line(c, p_, 34 * s + 5, seed + 5 + k, INK); line(c, p_, 34 * s - 1, seed + 9 + k, lcol)
        shape(c, ell(fx + 8 * s, fy - 10 * s, 24 * s, 13 * s, 16), lcol if kind == "wolf" else muz, LW, seed + 13 + k)
    yb -= bob
    if tailk == "bushy":
        tl_ = smooth([(x - 200 * s, yb - 205 * s), (x - 250 * s, yb - (170 + 8 * math.sin(t * 4)) * s), (x - 272 * s, yb - (100 + 12 * math.sin(t * 4 + 1)) * s)], 4, False)
        line(c, tl_, 40 * s + 5, seed + 1, INK); line(c, tl_, 40 * s - 1, seed + 2, back)
        shape(c, smooth([(tl_[-1][0] - 20 * s, tl_[-1][1] - 14 * s), (tl_[-1][0] + 20 * s, tl_[-1][1] - 14 * s), (tl_[-1][0], tl_[-1][1] + 36 * s)], 4), INK, 2, seed + 3)
    else:
        tl_ = smooth([(x - 205 * s, yb - (top_h - 20) * s), (x - 250 * s, yb - (top_h - 70) * s), (x - 262 * s, yb - (top_h - 120) * s)], 4, False)
        line(c, tl_, 18 * s + 4, seed + 1, INK); line(c, tl_, 18 * s - 1, seed + 2, col)
        shape(c, ell(tl_[-1][0], tl_[-1][1] + 18 * s, 18 * s, 30 * s, 14), INK, 2, seed + 3)
    body = smooth([(x - 205 * s, yb - 120 * s), (x - 215 * s, yb - (top_h - 10) * s), (x - 120 * s, yb - top_h * s), (x + 30 * s, yb - (top_h + top_f) / 2 * s), (x + 130 * s, yb - top_f * s), (x + 185 * s, yb - (top_f - 60) * s), (x + 170 * s, yb - 120 * s), (x + 60 * s, yb - 104 * s), (x - 110 * s, yb - 108 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 20)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x - 200 * s, yb - 100 * s), (x - 40 * s, yb - 135 * s), (x + 160 * s, yb - 140 * s), (x + 190 * s, yb - 90 * s)], 4), bel, 2, seed + 21)
    shape(c, smooth([(x - 230 * s, yb - (top_h + 20) * s), (x - 120 * s, yb - (top_h + 10) * s), (x + 130 * s, yb - (top_f + 20) * s), (x + 120 * s, yb - (top_f - 50) * s), (x - 120 * s, yb - (top_h - 45) * s)], 4), back, 2, seed + 22)
    if marks == "spots":
        r = random.Random(seed)
        for j in range(26):
            px, py = x + r.uniform(-200, 170) * s, yb - r.uniform(115, top_f - 30) * s
            c.new_path(); c.set_source_rgb(0.36, 0.25, 0.14); c.arc(px, py, r.uniform(9, 14) * s, 0, 7); c.fill()
    elif marks == "stripes":
        for j in range(8):
            bx = x + (-190 + 48 * j) * s
            line(c, smooth([(bx, yb - (top_f + 10) * s), (bx + 12 * s, yb - 180 * s), (bx - 4 * s, yb - 120 * s)], 3, False), 11 * s, seed + 23 + j, back)
    c.restore(); c.new_path()
    C.soft(c, body, (0.2, 0.15, 0.1), 0.14)
    line(c, body, LW + 0.6, seed + 20, closed=True)
    if kind != "wolf":  # the mane along the neck and back
        for j in range(9):
            mx = x + (-60 + 28 * j) * s
            my = yb - ((top_h + top_f) / 2 + (top_f - top_h) * (j / 9) * 0.6) * s
            hgt = (34 if kind == "shyena" else 20) * s
            shape(c, [(mx - 12 * s, my + 4 * s), (mx + 4 * s, my - hgt), (mx + 14 * s, my + 4 * s)], back, 2, seed + 30 + j)
    hx, hy = x + 205 * s, yb - (top_f + 20) * s
    c.save(); c.translate(hx, hy + 40 * s); c.rotate(-0.5 * howl); c.translate(-hx, -hy - 40 * s)
    for side in (-1, 1):
        ex_ = hx + side * 64 * s
        if ears == "round":
            shape(c, ell(ex_, hy - 78 * s, 30 * s, 34 * s, 20), col, LW, seed + 40 + side)
            shape(c, ell(ex_, hy - 76 * s, 16 * s, 20 * s, 14), back, 1.6, seed + 42 + side)
        else:
            shape(c, [(ex_ - 30 * s, hy - 46 * s), (ex_ + side * 8 * s, hy - 128 * s), (ex_ + 32 * s, hy - 46 * s)], col, LW, seed + 40 + side)
            shape(c, [(ex_ - 14 * s, hy - 54 * s), (ex_ + side * 6 * s, hy - 104 * s), (ex_ + 16 * s, hy - 54 * s)], back if kind == "wolf" else (0.3, 0.28, 0.26), 1.6, seed + 42 + side)
    head = smooth([(hx - 96 * s, hy + 18 * s), (hx - 86 * s, hy - 52 * s), (hx - 36 * s, hy - 80 * s), (hx + 36 * s, hy - 80 * s), (hx + 86 * s, hy - 52 * s), (hx + 96 * s, hy + 18 * s), (hx + 58 * s, hy + 70 * s), (hx - 58 * s, hy + 70 * s)], 6)
    shape(c, head, col, LW + 0.6, seed + 44)
    if kind == "wolf":  # pale mask
        for side in (-1, 1):
            shape(c, smooth([(hx + side * 20 * s, hy - 10 * s), (hx + side * 92 * s, hy + 6 * s), (hx + side * 80 * s, hy + 50 * s), (hx + side * 30 * s, hy + 66 * s)], 4), bel, 1.4, seed + 46 + side)
        shape(c, smooth([(hx - 14 * s, hy - 74 * s), (hx + 14 * s, hy - 74 * s), (hx + 22 * s, hy - 10 * s), (hx - 22 * s, hy - 10 * s)], 3), back, 1.4, seed + 48)
    elif marks == "spots":
        for (dx, dy) in ((-60, -40), (60, -40), (-74, -8), (74, -8), (-40, -60), (40, -60)):
            c.new_path(); c.set_source_rgb(0.36, 0.25, 0.14); c.arc(hx + dx * s, hy + dy * s, 7 * s, 0, 7); c.fill()
    muzzle = smooth([(hx - 50 * s, hy + 6 * s), (hx + 50 * s, hy + 6 * s), (hx + 56 * s, hy + 64 * s), (hx, hy + 96 * s), (hx - 56 * s, hy + 64 * s)], 5)
    shape(c, muzzle, muz if kind != "wolf" else bel, LW, seed + 49)
    shape(c, smooth([(hx - 22 * s, hy + 18 * s), (hx + 22 * s, hy + 18 * s), (hx, hy + 40 * s)], 4), INK, 2.4, seed + 50)
    lid = {"smug": 0.46, "scared": 0.0, "proud": 0.3, "calm": 0.4, "angry": 0.3, "laugh": 0.5}.get(expr, 0.15)
    skin = col
    for side in (-1, 1):
        eye(c, hx + side * 40 * s, hy - 22 * s, 24 * s, (0.4, 0.1) if expr != "scared" else (-0.4, -0.2), lid, side * 0.25 if expr in ("smug", "angry") else 0, bag=False, skin=skin, seed=seed + 52 + side, lw=LW, pupil=0.36)
    k = _tk()
    mc = (1, 0.97, 0.9) if kind != "wolf" else INK
    if k or howl > 0.3:
        kk = max(k, howl)
        mp = smooth([(hx - 34 * s, hy + 52 * s), (hx + 34 * s, hy + 52 * s), (hx + 26 * s, hy + (66 + 40 * kk) * s), (hx - 26 * s, hy + (66 + 40 * kk) * s)], 4)
        shape(c, mp, (0.3, 0.08, 0.08), LW, seed + 54)
        c.new_path(); c.set_source_rgb(0.85, 0.42, 0.45); c.arc(hx, hy + (62 + 36 * kk) * s, 14 * s, 0, 7); c.fill()
        for side in (-1, 1):
            shape(c, [(hx + side * 22 * s - 5 * s, hy + 52 * s), (hx + side * 22 * s + 5 * s, hy + 52 * s), (hx + side * 22 * s, hy + 68 * s)], (1, 0.99, 0.94), 1.6, seed + 55)
        line(c, mp, LW, seed + 54, closed=True)
    elif expr == "laugh":
        mouth(c, hx, hy + 54 * s, 70 * s, "grin", seed + 56, lw=LW)
    else:
        mouth(c, hx, hy + 56 * s, 56 * s, {"scared": "sad", "proud": "grin", "angry": "sad"}.get(expr, "smirk"), seed + 56, lw=LW)
    if bone:
        by = hy + 62 * s
        shape(c, [(hx - 110 * s, by - 9 * s), (hx + 110 * s, by - 9 * s), (hx + 110 * s, by + 9 * s), (hx - 110 * s, by + 9 * s)], (0.98, 0.95, 0.86), 2.4, seed + 58)
        for side in (-1, 1):
            for dy in (-12, 12):
                shape(c, ell(hx + side * 114 * s, by + dy * s, 16 * s, 15 * s, 12), (0.98, 0.95, 0.86), 2.2, seed + 59)
    if expr == "scared":
        C.sweat(c, hx + 80 * s, hy - 90 * s, s, 3, seed + 60)
    c.restore(); c.new_path()


def wolf(c, x, yb, s, expr, seed, **kw):
    canid(c, x, yb, s, expr, seed, kind="wolf", **kw)


def hyena(c, x, yb, s, expr, seed, **kw):
    canid(c, x, yb, s, expr, seed, kind="hyena", **kw)


def shyena(c, x, yb, s, expr, seed, **kw):
    canid(c, x, yb, s, expr, seed, kind="shyena", **kw)


def pizzly(c, x, yb, s, expr, seed, **kw):
    """Grizzly x polar bear hybrid (hz13): the grizzly build with a creamy coat and brown patches."""
    grizzly(c, x, yb, s, expr, seed, coat="pizzly", **kw)


def cheetah(c, x, yb, s, expr, seed, **kw):
    """Cheetah (hz12, 19/12/2026): the jaguar build with the cheetah coat, long thin legs and a small head."""
    jaguar(c, x, yb, s, expr, seed, coat="cheetah", **kw)


def lion(c, x, yb, s, expr, seed, **kw):
    """Male African lion (hz14, 20/12/2026): the jaguar build, plain tawny coat, big brown mane, dark tail tuft."""
    jaguar(c, x, yb, s, expr, seed, coat="lion", **kw)


def puma(c, x, yb, s, expr, seed, **kw):
    """Onça-parda / suçuarana / puma (qv28, 31/12/2026): the jaguar build, plain greyish-tawny coat without spots, cream
    belly, black tail tip and dark marks beside the white muzzle (San Diego Zoo; the mammal with the most names, Guinness)."""
    jaguar(c, x, yb, s, expr, seed, coat="puma", **kw)


def lioness(c, x, yb, s, expr, seed, **kw):
    """Lioness (hz14): the lion without the mane."""
    jaguar(c, x, yb, s, expr, seed, coat="lioness", **kw)


def _rope(c, pts, w, col, bel, spot, seed, belly=(0.0, 0.28), spots=True):
    """A thick snake body along pts: ink outline, body colour, belly stripe offset by belly*w, black oval spots."""
    line(c, pts, w + 5, seed, INK)
    line(c, pts, w - 1, seed + 1, col)
    if belly:
        line(c, [(px + belly[0] * w, py + belly[1] * w) for px, py in pts], w * 0.2, seed + 2, bel)
    if spots:
        for j in range(2, len(pts) - 1, 4):
            px, py = pts[j]
            shape(c, ell(px, py - w * 0.1, w * 0.22, w * 0.16, 10), spot, 1.2, seed + 3 + j)


def anaconda(c, x, yb, s, expr, seed, t=0.0, swim=False, rise=1.0, wrap=None, flick=0.0, pal=None, long=1.0, thick=1.0):
    """Green anaconda (hz11, 19/12/2026; side view, head to the right): olive green with black oval spots, yellow belly,
    eyes and nostrils on TOP of the head (Smithsonian). Coiled on the ground with the head raised (rise 0..1); swim: humps
    along the waterline yb (cover the lower half with front_water); wrap=(bx, by, bw, bh): coils hugging a box the caller
    drew (Zip's lunch box); flick 0..1: forked tongue out. Jaw opens with the voice (design_b.TALK)."""
    col, bel, spot = pal or ((0.4, 0.5, 0.22), (0.93, 0.84, 0.4), (0.1, 0.11, 0.06))
    w = 60 * s * thick  # thick/long (qv25, 30/12/2026): stretched body for the measuring tape (swim mode only for long)
    sway = 14 * s * math.sin(t * 2.0)
    if swim:
        pts = [(x + (210 - 540 * long + 30 * long * j) * s, yb + 22 * s * math.sin(j * 0.75 - t * 4)) for j in range(19)]
        _rope(c, smooth(pts, 4, False), w, col, bel, spot, seed)
        hx, hy = x + 260 * s, yb - 30 * s
        neck = smooth([pts[-2], pts[-1], (hx - 70 * s, hy + 10 * s)], 4, False)
        _rope(c, neck, w, col, bel, spot, seed + 30, spots=False)
    else:
        for k in range(3):  # flat coils on the ground, back to front
            cy = yb - 34 * s - k * 46 * s
            pts = ell(x - 30 * s + k * 10 * s, cy, (190 - 34 * k) * s, (40 - 4 * k) * s, 30)
            _rope(c, pts, w * (1 - 0.06 * k), col, bel, spot, seed + 10 * k, belly=None)
        if wrap:
            bx, by, bw, bh = wrap
            for k in range(3):  # bands across the box, with a little squeeze
                sq = 1 + 0.04 * math.sin(t * 6 + k)
                y0 = by - bh * 0.3 + k * bh * 0.32
                band = smooth([(bx - bw * 0.62 * sq, y0 + 18 * s), (bx, y0 - 10 * s), (bx + bw * 0.62 * sq, y0 + 8 * s)], 4, False)
                _rope(c, band, w * 0.86, col, bel, spot, seed + 40 + k, belly=None)
            hx, hy = bx + bw * 0.55 + sway * 0.4, by - bh * 0.62
            neck = smooth([(x + 120 * s, yb - 120 * s), (bx + bw * 0.7, by + bh * 0.2), (hx - 70 * s, hy + 18 * s)], 4, False)
        else:
            top = yb - (110 + 230 * rise) * s
            hx, hy = x + 150 * s + sway, top
            neck = smooth([(x + 110 * s, yb - 120 * s), (x + 160 * s, yb - (130 + 90 * rise) * s), (x + 90 * s + sway, top + 60 * s), (hx - 70 * s, hy + 12 * s)], 4, False)
        _rope(c, neck, w * 0.92, col, bel, spot, seed + 30, belly=(0.3, 0.1))
    # head (side view): long rounded wedge; upper head + lower jaw hinged at the back
    k = _tk()
    gap = 0.42 * k
    jaw = [(hx - 70 * s, hy + 6 * s), (hx + 40 * s, hy + 14 * s), (hx + 84 * s, hy + 6 * s)]
    if k:
        ca, sa = math.cos(gap), math.sin(gap)
        jaw = [(hx - 70 * s + (px - hx + 70 * s) * ca - (py - hy - 6 * s) * sa, hy + 6 * s + (px - hx + 70 * s) * sa + (py - hy - 6 * s) * ca) for px, py in jaw]
        shape(c, smooth([(hx - 70 * s, hy + 6 * s), (hx + 80 * s, hy + 6 * s), jaw[2], jaw[1]], 4), (0.6, 0.16, 0.18), 2.4, seed + 50)
    lower = smooth([jaw[0], jaw[1], jaw[2], (jaw[2][0] - 10 * s, jaw[2][1] + 16 * s), (jaw[1][0], jaw[1][1] + 26 * s), (jaw[0][0], jaw[0][1] + 26 * s)], 4)
    shape(c, lower, bel, LW, seed + 51)
    head = smooth([(hx - 78 * s, hy + 10 * s), (hx - 74 * s, hy - 34 * s), (hx - 20 * s, hy - 52 * s), (hx + 40 * s, hy - 46 * s), (hx + 92 * s, hy - 18 * s), (hx + 92 * s, hy + 6 * s), (hx + 20 * s, hy + 8 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 52)
    for (dx, dy, r_) in ((-50, -20, 11), (-20, -8, 8), (8, -30, 7)):
        shape(c, ell(hx + dx * s, hy + dy * s, r_ * s, r_ * 0.7 * s, 10), spot, 1.2, seed + 53)
    line(c, smooth([(hx - 30 * s, hy - 40 * s), (hx + 20 * s, hy - 10 * s), (hx + 70 * s, hy - 4 * s)], 3, False), 6 * s, seed + 54, (0.95, 0.6, 0.2))  # orange stripe
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3, "calm": 0.4}.get(expr, 0.15)
    shape(c, ell(hx + 24 * s, hy - 46 * s, 22 * s, 18 * s, 16), col, LW, seed + 55)  # eye bump on top
    eye(c, hx + 24 * s, hy - 50 * s, 16 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, 0.2 if expr in ("smug", "proud") else 0, bag=False, skin=col, seed=seed + 56, lw=LW, pupil=0.42)
    c.new_path(); c.set_source_rgb(*INK); c.arc(hx + 80 * s, hy - 22 * s, 4 * s, 0, 7); c.fill()  # nostril on top
    if not k:
        line(c, smooth([(hx - 40 * s, hy + 6 * s), (hx + 30 * s, hy + 10 * s), (hx + 70 * s, hy + (0 if expr in ("smug", "proud", "calm") else 10) * s)], 3, False), 2.6, seed + 57)
    if flick > 0:
        tx = hx + 92 * s + 40 * flick * s
        line(c, [(hx + 88 * s, hy + 4 * s), (tx, hy + 6 * s)], 4, seed + 58, (0.85, 0.2, 0.25))
        line(c, [(tx, hy + 6 * s), (tx + 14 * s, hy - 4 * s)], 3, seed + 59, (0.85, 0.2, 0.25))
        line(c, [(tx, hy + 6 * s), (tx + 14 * s, hy + 16 * s)], 3, seed + 60, (0.85, 0.2, 0.25))
    if expr == "scared":
        C.sweat(c, hx + 60 * s, hy - 70 * s, s, 2, seed + 61)


def peregrine(c, x, yb, s, expr, seed, t=0.0, wing=0.0, up=0.0, feet=True):
    """Peregrine falcon for the duels (hz12, 19/12/2026; front view, same rig as the eagle): slate-blue back and wings,
    cream chest with dark bars, dark helmet with the black 'moustache' under each eye, yellow eye-ring, cere and feet,
    grey hooked beak that opens with the voice. wing 0..1 opens the wings, up flaps them; for the stoop pass wing=0 and
    tilt it with act(rot=...)."""
    col, dark, cream, yel, helm = (0.4, 0.46, 0.58), (0.22, 0.25, 0.33), (0.97, 0.94, 0.84), (0.98, 0.8, 0.2), (0.16, 0.18, 0.24)
    shape(c, smooth([(x - 40 * s, yb - 60 * s), (x + 40 * s, yb - 60 * s), (x + 46 * s, yb + 40 * s), (x, yb + 50 * s), (x - 46 * s, yb + 40 * s)], 4), dark, LW, seed)  # tail
    for side in (-1, 1):
        if wing > 0.15:
            _wing(c, x + side * 66 * s, yb - 225 * s, side, wing, s, col, dark, seed + 10 + 8 * side, up)
    body = smooth([(x - 60 * s, yb - 24 * s), (x - 86 * s, yb - 150 * s), (x - 64 * s, yb - 250 * s), (x + 64 * s, yb - 250 * s), (x + 86 * s, yb - 150 * s), (x + 60 * s, yb - 24 * s), (x, yb)], 6)
    shape(c, body, col, LW + 0.6, seed + 3)
    chest = ell(x, yb - 120 * s, 52 * s, 100 * s, 26)
    shape(c, chest, cream, 2.4, seed + 4)
    for k in range(5):  # dark bars on the lower chest
        py = yb - 60 * s - k * 20 * s
        for j in (-1, 0, 1):
            line(c, [(x + j * 26 * s - 9 * s, py), (x + j * 26 * s + 9 * s, py + 3 * s)], 3, seed + 5 + k, (0.3, 0.3, 0.36))
    if wing <= 0.15:
        for side in (-1, 1):
            _wing(c, x + side * 62 * s, yb - 220 * s, side, 0.0, s, col, dark, seed + 10 + 8 * side)
    if feet:
        for side in (-1, 1):
            for j in (-1, 0, 1):
                fx = x + side * 32 * s + j * 15 * s
                line(c, [(x + side * 32 * s, yb - 14 * s), (fx, yb + 10 * s)], 12 * s, seed + 40 + j, INK)
                line(c, [(x + side * 32 * s, yb - 14 * s), (fx, yb + 10 * s)], 8 * s, seed + 43 + j, yel)
    hy = yb - 300 * s
    head = ell(x, hy, 82 * s, 74 * s, 30)
    shape(c, head, cream, LW + 0.6, seed + 50)
    shape(c, smooth([(x - 82 * s, hy + 6 * s), (x - 76 * s, hy - 46 * s), (x, hy - 76 * s), (x + 76 * s, hy - 46 * s), (x + 82 * s, hy + 6 * s), (x + 52 * s, hy - 16 * s), (x - 52 * s, hy - 16 * s)], 4), helm, LW, seed + 51)
    for side in (-1, 1):  # moustache stripes
        shape(c, smooth([(x + side * 44 * s, hy - 14 * s), (x + side * 70 * s, hy + 6 * s), (x + side * 56 * s, hy + 60 * s), (x + side * 36 * s, hy + 54 * s)], 3), helm, 2.4, seed + 52 + side)
    lid = {"smug": 0.42, "scared": 0.0, "proud": 0.3, "laugh": 0.38}.get(expr, 0.12)
    look = {"scared": (0.3, -0.4), "smug": (0.5, 0.1)}.get(expr, (0.1, 0.1))
    for side in (-1, 1):
        shape(c, ell(x + side * 34 * s, hy - 4 * s, 30 * s, 30 * s, 18), yel, 2.4, seed + 54 + side)
        eye(c, x + side * 34 * s, hy - 4 * s, 23 * s, look, lid, side * 0.2 if expr in ("proud", "smug") else 0, bag=False, skin=helm, seed=seed + 56 + side, lw=LW, pupil=0.4)
    k = _tk()
    gap = (6 + 30 * k) * s if k else 0
    by = hy + 22 * s
    if k:
        shape(c, smooth([(x - 20 * s, by + 12 * s), (x + 20 * s, by + 12 * s), (x + 15 * s, by + 26 * s + gap), (x - 15 * s, by + 26 * s + gap)], 4), (0.45, 0.12, 0.12), 2.4, seed + 60)
        shape(c, smooth([(x - 18 * s, by + 20 * s + gap), (x + 18 * s, by + 20 * s + gap), (x + 3 * s, by + 40 * s + gap), (x - 3 * s, by + 40 * s + gap)], 4), (0.5, 0.52, 0.58), LW, seed + 61)
    shape(c, smooth([(x - 26 * s, by + 6 * s), (x - 14 * s, by - 12 * s), (x + 14 * s, by - 12 * s), (x + 26 * s, by + 6 * s), (x + 15 * s, by + 22 * s), (x + 3 * s, by + (40 if k else 56) * s), (x - 7 * s, by + 26 * s), (x - 18 * s, by + 20 * s)], 5), (0.5, 0.52, 0.58), LW, seed + 62)
    shape(c, smooth([(x - 24 * s, by + 2 * s), (x - 12 * s, by - 12 * s), (x + 12 * s, by - 12 * s), (x + 24 * s, by + 2 * s), (x, by + 4 * s)], 3), yel, 2, seed + 63)  # cere
    if expr == "scared":
        C.sweat(c, x + 96 * s, hy - 40 * s, s, 3, seed + 64)


# ---------- hz15 (20/12/2026): orca and great white shark (side view, facing right, yb = belly line) ----------
def _sea_mouth(c, x0, y0, x1, y1, k, seed, teeth, s=1.0, gum=(0.55, 0.16, 0.18)):
    """A long side mouth from the snout (x1, y1) back to the corner (x0, y0); k 0..1 drops the lower jaw."""
    gap = (14 + 46 * k) * s
    if k:
        pts = smooth([(x1 + 4 * s, y1), (x0, y0), (x0 + 30 * s, y0 + gap * 0.7), (x1 - 20 * s, y1 + gap)], 4)
        shape(c, pts, gum, LW, seed)
        for j in range(teeth):
            u = (j + 0.5) / teeth
            px, py = x1 + (x0 - x1) * u * 0.9, y1 + (y0 - y1) * u * 0.9
            shape(c, [(px - 7 * s, py), (px + 7 * s, py), (px, py + 15 * s)], (1, 0.99, 0.94), 1.4, seed + 1 + j)
            qx, qy = px + 10 * s * u, py + gap * (1 - u * 0.4)
            shape(c, [(qx - 6 * s, qy), (qx + 6 * s, qy), (qx, qy - 12 * s)], (1, 0.99, 0.94), 1.2, seed + 9 + j)
    else:
        line(c, smooth([(x1, y1), ((x0 + x1) / 2, y1 + 10 * s), (x0, y0)], 3, False), LW + 0.6, seed)
        for j in range(teeth):
            u = (j + 0.5) / teeth
            px, py = x1 + (x0 - x1) * u * 0.85, y1 + 4 * s + (y0 - y1) * u * 0.85
            shape(c, [(px - 6 * s, py), (px + 6 * s, py), (px, py + 11 * s)], (1, 0.99, 0.94), 1.2, seed + 1 + j)


def orca(c, x, yb, s, expr, seed, t=0.0):
    """Orca (killer whale), side view facing right: black body, white eye patch, white chin and belly, grey saddle,
    tall dorsal fin; big cartoon eye with a visible pupil; the jaw opens with the voice (teeth)."""
    blk, wht, grey = (0.1, 0.1, 0.13), (0.98, 0.98, 0.96), (0.55, 0.56, 0.6)
    w = 14 * math.sin(t * 3)
    fl = smooth([(x - 330 * s, yb - 120 * s), (x - 450 * s, yb - (200 + w) * s), (x - 470 * s, yb - (170 + w) * s), (x - 420 * s, yb - 115 * s), (x - 470 * s, yb - (55 - w) * s), (x - 450 * s, yb - (30 - w) * s)], 3)
    shape(c, fl, blk, LW, seed)
    shape(c, smooth([(x - 90 * s, yb - 200 * s), (x - 60 * s, yb - 330 * s), (x - 30 * s, yb - 440 * s), (x + 20 * s, yb - 300 * s), (x + 60 * s, yb - 200 * s)], 4), blk, LW, seed + 1)
    body = smooth([(x - 340 * s, yb - 110 * s), (x - 200 * s, yb - 185 * s), (x + 60 * s, yb - 215 * s), (x + 250 * s, yb - 190 * s), (x + 345 * s, yb - 120 * s),
                   (x + 330 * s, yb - 70 * s), (x + 180 * s, yb - 10 * s), (x - 100 * s, yb - 15 * s), (x - 300 * s, yb - 70 * s)], 6)
    shape(c, body, blk, LW + 0.6, seed + 2)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x + 340 * s, yb - 95 * s), (x + 200 * s, yb - 70 * s), (x + 40 * s, yb - 60 * s), (x - 60 * s, yb - 80 * s), (x - 30 * s, yb), (x + 340 * s, yb)], 4), wht, 2.2, seed + 3)
    shape(c, smooth([(x - 120 * s, yb - 120 * s), (x - 160 * s, yb - 60 * s), (x - 250 * s, yb - 40 * s), (x - 140 * s, yb - 20 * s), (x - 60 * s, yb - 60 * s)], 3), wht, 2, seed + 4)  # flank flash
    shape(c, smooth([(x - 120 * s, yb - 200 * s), (x - 40 * s, yb - 215 * s), (x + 60 * s, yb - 205 * s), (x + 30 * s, yb - 180 * s), (x - 90 * s, yb - 178 * s)], 3), grey, 1.6, seed + 5)  # saddle
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 2, closed=True)
    shape(c, ell(x + 170 * s, yb - 160 * s, 52 * s, 24 * s, 18, -0.15), wht, 2.4, seed + 6)  # eye patch
    shape(c, smooth([(x + 60 * s, yb - 60 * s), (x + 20 * s, yb + 30 * s), (x - 30 * s, yb + 40 * s), (x + 10 * s, yb - 50 * s)], 3), blk, LW, seed + 7)  # flipper
    lid = {"smug": 0.42, "scared": 0.0, "proud": 0.28, "laugh": 0.4}.get(expr, 0.1)
    shape(c, ell(x + 255 * s, yb - 145 * s, 38 * s, 38 * s, 18), wht, 2.4, seed + 8)
    eye(c, x + 255 * s, yb - 145 * s, 32 * s, (0.5, 0.1) if expr != "scared" else (-0.3, -0.4), lid, -0.2 if expr == "smug" else 0, bag=False, skin=blk, seed=seed + 9, lw=LW, pupil=0.42)
    _sea_mouth(c, x + 230 * s, yb - 86 * s, x + 340 * s, yb - 100 * s, _tk(), seed + 10, 5, s)
    if expr == "scared":
        C.sweat(c, x + 330 * s, yb - 220 * s, s, 3, seed + 20)


def shark(c, x, yb, s, expr, seed, t=0.0, kind="white", gape=None):
    """Great white shark, side view facing right: slate-grey back, sharp white belly line, tall triangular dorsal fin,
    crescent tail, five gill slits, pointed snout; big eye with a visible pupil; the jaw opens with the voice.
    kind="thresher" (qv19, 27/12/2026): tubarão-raposa, bronze-violet back and the VERY long upper tail lobe (about half
    the body length) that gives it its name."""
    top, wht = ((0.5, 0.42, 0.52), (0.98, 0.97, 0.95)) if kind == "thresher" else ((0.47, 0.53, 0.6), (0.98, 0.97, 0.95))
    if kind == "reef":  # qv27 (31/12/2026): a generic grey-brown reef shark with white fin tips (gape 0..1 = the bite)
        top = (0.52, 0.5, 0.47)
    w = 16 * math.sin(t * 4)
    if kind == "thresher":
        shape(c, smooth([(x - 300 * s, yb - 130 * s), (x - 520 * s, yb - (230 + w) * s), (x - 760 * s, yb - (330 + 1.6 * w) * s), (x - 770 * s, yb - (315 + 1.6 * w) * s),
                         (x - 530 * s, yb - (200 + w) * s), (x - 340 * s, yb - 110 * s), (x - 390 * s, yb - (40 - w) * s), (x - 360 * s, yb - (30 - w) * s)], 4), top, LW, seed)
    else:
        shape(c, smooth([(x - 300 * s, yb - 120 * s), (x - 400 * s, yb - (290 + w) * s), (x - 380 * s, yb - 125 * s), (x - 430 * s, yb - (10 - w) * s)], 3), top, LW, seed)
    shape(c, smooth([(x - 80 * s, yb - 190 * s), (x - 60 * s, yb - 300 * s), (x - 40 * s, yb - 390 * s), (x + 30 * s, yb - 280 * s), (x + 70 * s, yb - 195 * s)], 3), top, LW, seed + 1)
    if kind == "reef":
        shape(c, smooth([(x - 52 * s, yb - 340 * s), (x - 40 * s, yb - 390 * s), (x - 8 * s, yb - 336 * s)], 3), wht, 1.6, seed + 30)
    body = smooth([(x - 320 * s, yb - 120 * s), (x - 180 * s, yb - 175 * s), (x + 60 * s, yb - 205 * s), (x + 250 * s, yb - 180 * s), (x + 370 * s, yb - 125 * s),
                   (x + 330 * s, yb - 85 * s), (x + 180 * s, yb - 30 * s), (x - 100 * s, yb - 30 * s), (x - 300 * s, yb - 95 * s)], 6)
    shape(c, body, top, LW + 0.6, seed + 2)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    rr = random.Random(seed)
    zz = [(x + 360 * s, yb - 110 * s)] + [(x + (300 - 70 * k) * s, yb - (95 + rr.uniform(-8, 8) + (8 if k % 2 else -6)) * s) for k in range(9)] + [(x - 340 * s, yb - 100 * s), (x - 340 * s, yb + 10 * s), (x + 380 * s, yb + 10 * s)]
    shape(c, zz, wht, 2.2, seed + 3)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 2, closed=True)
    for k in range(5):
        gx = x + (120 - 18 * k) * s
        line(c, smooth([(gx, yb - 160 * s), (gx - 8 * s, yb - 130 * s), (gx, yb - 100 * s)], 3, False), 2.4, seed + 4 + k)
    shape(c, smooth([(x + 40 * s, yb - 80 * s), (x - 20 * s, yb + 30 * s), (x - 70 * s, yb + 35 * s), (x - 20 * s, yb - 60 * s)], 3), top, LW, seed + 10)  # pectoral fin
    lid = {"smug": 0.45, "scared": 0.0, "proud": 0.3, "laugh": 0.4}.get(expr, 0.12)
    shape(c, ell(x + 245 * s, yb - 148 * s, 36 * s, 36 * s, 18), wht, 2.4, seed + 11)
    eye(c, x + 245 * s, yb - 148 * s, 30 * s, (0.5, 0.1) if expr != "scared" else (-0.4, -0.4), lid, -0.25 if expr in ("smug", "proud") else 0, bag=False, skin=top, seed=seed + 12, lw=LW, pupil=0.42)
    _sea_mouth(c, x + 215 * s, yb - 78 * s, x + 335 * s, yb - 92 * s, _tk() if gape is None else max(_tk(), gape), seed + 13, 6, s)
    if expr == "scared":
        C.sweat(c, x + 330 * s, yb - 230 * s, s, 3, seed + 20)


def zip_orca_fin(c, x, yb, s, seed):
    """Zip's orca costume, back layer: a cardboard dorsal fin strapped behind him (draw BEFORE gecko)."""
    shape(c, smooth([(x - 30 * s, yb - 170 * s), (x + 10 * s, yb - 330 * s), (x + 30 * s, yb - 420 * s), (x + 80 * s, yb - 300 * s), (x + 70 * s, yb - 170 * s)], 3), (0.1, 0.1, 0.13), LW, seed)


def zip_orca_suit(c, x, yb, s, seed):
    """Zip's orca costume, front layer (draw AFTER gecko): black vest with a white belly patch and a string."""
    vest = smooth([(x - 58 * s, yb - 5 * s), (x - 72 * s, yb - 120 * s), (x - 48 * s, yb - 195 * s), (x + 48 * s, yb - 195 * s), (x + 72 * s, yb - 120 * s), (x + 58 * s, yb - 5 * s)], 5)
    shape(c, vest, (0.1, 0.1, 0.13), LW, seed)
    shape(c, ell(x, yb - 80 * s, 34 * s, 60 * s, 20), (0.98, 0.98, 0.96), 2, seed + 1)
    shape(c, ell(x + 40 * s, yb - 160 * s, 16 * s, 8 * s, 12), (0.98, 0.98, 0.96), 1.6, seed + 2)


def zip_tail(c, x, y, s, seed, t=0.0):
    """Zip's dropped tail, wriggling on its own (hz16)."""
    pts = [(x + (k - 3) * 34 * s, y + 26 * s * math.sin(t * 16 + k * 1.1) * (0.4 + 0.12 * k)) for k in range(7)]
    line(c, smooth(pts, 5, False), 30 * s + 5, seed, INK)
    line(c, smooth(pts, 5, False), 30 * s, seed + 1, (0.45, 0.78, 0.35))
    for k in (1, 3, 5):
        c.new_path(); c.set_source_rgba(0.95, 0.75, 0.3, 0.9); c.arc(pts[k][0], pts[k][1], 7 * s, 0, 7); c.fill()


def crab_claw(c, px, py, s, ang, gape, seed, col=(0.93, 0.36, 0.22)):
    """A crab claw with its wrist at (px, py), pointing along ang (radians, 0 = right); gape 0..1 opens the pincer."""
    c.save(); c.translate(px, py); c.rotate(ang)
    shape(c, smooth([(-8 * s, -26 * s), (55 * s, -58 * s), (120 * s, -42 * s), (128 * s, 6 * s), (100 * s, 42 * s), (40 * s, 46 * s), (-8 * s, 24 * s)], 5), col, LW + 0.4, seed)
    a = 0.1 + 0.45 * gape
    for sg, ln in ((-1, 105), (1, 92)):  # fixed finger and moving thumb, dark tips
        c.save(); c.translate(105 * s, sg * 16 * s); c.rotate(sg * a)
        shape(c, smooth([(-14 * s, -22 * s), (45 * s, -24 * s), (ln * s, sg * -10 * s), (45 * s, 18 * s), (-14 * s, 22 * s)], 5), col, LW, seed + 3 + sg)
        shape(c, smooth([((ln - 38) * s, -15 * s), (ln * s, sg * -10 * s), ((ln - 38) * s, 10 * s)], 4), (0.25, 0.13, 0.12), 2, seed + 6 + sg)
        c.restore()
    for k in range(3):
        c.new_path(); c.set_source_rgba(1, 0.75, 0.55, 0.9); c.arc((35 + 26 * k) * s, (-20 + 12 * (k % 2)) * s, 6 * s, 0, 7); c.fill()
    c.restore(); c.new_path()


def crab(c, x, yb, s, expr, seed, t=0.0, left=1.0, right=1.0, up=0.0, gape=None, walk=False, guard=0.0):
    """Reef crab seen from the front: wide spiny shell, stalked eyes, eight legs, two claws. left / right 0..1 = size of
    each claw (0 = dropped, a round stub is left); up raises the claws, guard folds them in front like a boxer."""
    col, dark, bel = (0.93, 0.36, 0.22), (0.72, 0.22, 0.15), (1.0, 0.78, 0.58)
    if gape is None:
        gape = 0.5 + 0.5 * math.sin(t * 9)
    for side in (-1, 1):
        for k in range(4):
            ph = math.sin(t * 22 + k * 1.7 + side) if walk else 0.25 * math.sin(t * 3 + k)
            x0, y0 = x + side * (95 + 14 * k) * s, yb - (112 - 12 * k) * s
            kx, ky = x + side * (190 + 24 * k) * s, yb - (165 - 38 * k + 14 * ph) * s
            fx, fy = x + side * (235 + 12 * k + 14 * ph) * s, yb - max(0, 26 * ph) * s - (24 - 8 * k) * s
            line(c, smooth([(x0, y0), (kx, ky), (fx, fy)], 5, False), 21 * s + 5, seed + k, INK)
            line(c, smooth([(x0, y0), (kx, ky), (fx, fy)], 5, False), 21 * s, seed + k, col if k % 2 else dark)
    shell = smooth([(x - 175 * s, yb - 135 * s), (x - 150 * s, yb - 205 * s), (x - 70 * s, yb - 245 * s), (x + 70 * s, yb - 245 * s), (x + 150 * s, yb - 205 * s),
                    (x + 175 * s, yb - 135 * s), (x + 105 * s, yb - 55 * s), (x - 105 * s, yb - 55 * s)], 6)
    for side in (-1, 1):  # shell spines
        for k in range(3):
            sx, sy = x + side * (112 + 26 * k) * s, yb - (232 - 32 * k) * s
            shape(c, [(sx - 13 * s, sy + 18 * s), (sx + side * 20 * s, sy - 20 * s), (sx + 13 * s, sy + 20 * s)], dark, LW, seed + 10 + k)
    shape(c, shell, col, LW + 0.6, seed + 14)
    C.soft(c, shell, (0.4, 0.05, 0.05), 0.16)
    shape(c, smooth([(x - 100 * s, yb - 100 * s), (x, yb - 118 * s), (x + 100 * s, yb - 100 * s), (x + 70 * s, yb - 62 * s), (x - 70 * s, yb - 62 * s)], 5), bel, 2.4, seed + 15)
    for k in range(7):
        c.new_path(); c.set_source_rgba(1, 0.72, 0.5, 0.85); c.arc(x + (-120 + 40 * k) * s, yb - (212 + 12 * math.sin(k * 2.0)) * s, (6 + k % 3 * 2) * s, 0, 7); c.fill()
    lid = {"smug": 0.42, "proud": 0.3, "scared": 0.0, "nervous": 0.05, "laugh": 0.45}.get(expr, 0.12)
    look = {"scared": (0.5, -0.1), "nervous": (0.6, 0.2)}.get(expr, (0.15, 0.1))
    for side in (-1, 1):
        ex, ey = x + side * 58 * s, yb - 305 * s
        line(c, [(x + side * 46 * s, yb - 235 * s), (ex, ey)], 20 * s + 5, seed + 17 + side, INK)
        line(c, [(x + side * 46 * s, yb - 235 * s), (ex, ey)], 20 * s, seed + 17 + side, dark)
        eye(c, ex, ey, 42 * s, look, lid, side * (0.22 if expr == "smug" else 0), bag=False, skin=col, seed=seed + 20 + side, lw=LW, pupil=0.24 if expr in ("scared", "nervous") else 0.34)
    k = _tk()
    my = yb - 160 * s
    if k:
        mouth(c, x, my - 14 * s, 84 * s, "scream", seed + 24, lw=LW, open_=0.12 + 0.3 * k)
    elif expr in ("scared", "nervous"):
        line(c, [(x - 46 * s, my + 4 * s), (x - 23 * s, my - 7 * s), (x, my + 4 * s), (x + 23 * s, my - 7 * s), (x + 46 * s, my + 4 * s)], LW, seed + 24)
    else:
        mouth(c, x, my, 110 * s, "grin" if expr in ("proud", "laugh") else "smirk", seed + 24, lw=LW)
    for side, sz in ((-1, left), (1, right)):
        ax, ay = x + side * 150 * s, yb - 130 * s
        wx = x + side * (225 - 75 * guard) * s
        wy = yb - (120 + 130 * up) * s
        if sz < 0.05:
            shape(c, ell(ax + side * 14 * s, ay, 20 * s, 18 * s, 16), bel, LW, seed + 28 + side)
            continue
        w = (26 * s) * (0.5 + 0.5 * sz)
        line(c, smooth([(ax, ay), (x + side * 215 * s, yb - 80 * s) if up < 0.5 else (x + side * 225 * s, yb - 150 * s), (wx, wy)], 5, False), w + 5, seed + 30 + side, INK)
        line(c, smooth([(ax, ay), (x + side * 215 * s, yb - 80 * s) if up < 0.5 else (x + side * 225 * s, yb - 150 * s), (wx, wy)], 5, False), w, seed + 30 + side, col)
        ang = -math.pi / 2 + side * (0.35 - 0.75 * guard)
        crab_claw(c, wx, wy, s * 0.95 * sz, ang, gape, seed + 34 + 12 * side)
    if expr in ("scared", "nervous"):
        C.sweat(c, x + 120 * s, yb - 330 * s, s, 3, seed + 60)


def mantis(c, x, yb, s, expr, seed, t=0.0, punch=0.0, punch2=None, walk=False):
    """Peacock mantis shrimp, side view facing right: armoured green tail on the sand with a blue-and-red fan, raised chest
    and head, leopard-spotted shoulder shield, orange legs, two red clubs (punch / punch2 0..1 = strike), big stalked eyes
    with the dark band across them and a visible pupil. The mouth follows the voice."""
    grn, dkg, org, red, blu, yel = (0.2, 0.62, 0.45), (0.1, 0.42, 0.36), (0.98, 0.55, 0.22), (0.92, 0.22, 0.28), (0.2, 0.42, 0.85), (0.98, 0.85, 0.4)
    if punch2 is None:
        punch2 = punch
    br = 5 * math.sin(t * 3) * s
    for k in range(3):  # tail fan
        a = 2.75 + 0.35 * k
        tx, ty = x - 265 * s, yb - 62 * s
        shape(c, smooth([(tx, ty - 24 * s), (tx + 120 * s * math.cos(a) - 18 * s, ty - 95 * s * math.sin(a) - 20 * s), (tx + 135 * s * math.cos(a), ty - 110 * s * math.sin(a) + 12 * s), (tx, ty + 26 * s)], 5), blu if k != 1 else red, LW, seed + k)
    for k in range(7):  # swimmerets and walking legs
        ph = (18 * math.sin(t * 20 + k * 1.4) if walk else 3 * math.sin(t * 4 + k)) * s
        lx = x + (-215 + 48 * k) * s
        line(c, smooth([(lx, yb - 50 * s), (lx + 6 * s + ph * 0.4, yb - 22 * s), (lx - 8 * s + ph, yb)], 4, False), 13 * s + 4, seed + 5 + k, INK)
        line(c, smooth([(lx, yb - 50 * s), (lx + 6 * s + ph * 0.4, yb - 22 * s), (lx - 8 * s + ph, yb)], 4, False), 13 * s, seed + 5 + k, org)
    for k in range(6):  # tail plates, back to front
        px, py = x + (-235 + 52 * k) * s, yb - (78 + 5 * k) * s + br * 0.12 * k
        r = (44 + 3.5 * k) * s
        shape(c, ell(px, py, 42 * s, r, 26), grn if k % 2 else (0.26, 0.7, 0.5), LW, seed + 14 + k)
        line(c, ell(px + 5 * s, py, 32 * s, r * 0.82, 14, -1.1, 1.1), 3, seed + 22 + k, yel)
    chest = smooth([(x - 10 * s, yb - 50 * s), (x - 5 * s, yb - 130 * s), (x + 55 * s, yb - 215 * s + br), (x + 150 * s, yb - 235 * s + br), (x + 175 * s, yb - 160 * s + br), (x + 130 * s, yb - 80 * s), (x + 70 * s, yb - 38 * s)], 6)
    shape(c, chest, grn, LW + 0.6, seed + 30)
    C.soft(c, chest, (0.02, 0.2, 0.2), 0.18)
    hx, hy = x + 125 * s, yb - 245 * s + br
    shape(c, smooth([(x + 5 * s, yb - 150 * s), (x + 45 * s, yb - 225 * s + br), (x + 95 * s, yb - 250 * s + br), (x + 105 * s, yb - 180 * s), (x + 50 * s, yb - 105 * s)], 5), (0.92, 0.82, 0.62), LW, seed + 31)
    for k, (dx, dy, r) in enumerate(((40, -165, 12), (68, -205, 13), (62, -145, 9), (85, -175, 9), (30, -135, 7))):  # shoulder spots
        c.new_path(); c.set_source_rgb(0.35, 0.16, 0.14); c.arc(x + dx * s, yb + dy * s + br * 0.6, r * s, 0, 7); c.fill()
    for side in (-1, 1):  # antennal scales and antennae
        shape(c, smooth([(hx + 20 * s, hy + 8 * s), (hx + (60 + 20 * side) * s, hy - (70 - 12 * side) * s), (hx + (85 + 18 * side) * s, hy - (48 - 14 * side) * s), (hx + 50 * s, hy + 20 * s)], 4), org if side < 0 else red, LW, seed + 38 + side)
    head = smooth([(hx - 62 * s, hy + 30 * s), (hx - 58 * s, hy - 32 * s), (hx, hy - 58 * s), (hx + 66 * s, hy - 34 * s), (hx + 84 * s, hy + 18 * s), (hx + 40 * s, hy + 62 * s), (hx - 30 * s, hy + 60 * s)], 6)
    shape(c, head, (0.26, 0.7, 0.5), LW + 0.6, seed + 40)
    lid = {"smug": 0.42, "scared": 0.0, "proud": 0.28, "laugh": 0.42, "sweet": 0.0}.get(expr, 0.1)
    look = {"scared": (-0.4, -0.3), "sweet": (0.3, 0.1)}.get(expr, (0.5, 0.15))
    for side in (-1, 1):
        ex, ey = hx + (8 + side * 46) * s, hy - (112 + 6 * math.sin(t * 2.4 + side)) * s
        line(c, [(hx + side * 22 * s, hy - 44 * s), (ex, ey)], 17 * s + 5, seed + 43 + side, INK)
        line(c, [(hx + side * 22 * s, hy - 44 * s), (ex, ey)], 17 * s, seed + 43 + side, blu)
        eye(c, ex, ey, 42 * s, look, lid, -0.15 if expr == "smug" else 0, bag=False, skin=(0.55, 0.42, 0.8), seed=seed + 46 + side, lw=LW, pupil=0.42 if expr == "sweet" else 0.34)
    k = _tk()
    mx, my = hx + 20 * s, hy + 12 * s
    if k:
        mouth(c, mx, my - 16 * s, 58 * s, "scream", seed + 50, lw=LW, open_=0.12 + 0.33 * k)
    elif expr == "scared":
        line(c, [(mx - 34 * s, my + 8 * s), (mx - 17 * s, my - 2 * s), (mx, my + 8 * s), (mx + 17 * s, my - 2 * s), (mx + 34 * s, my + 8 * s)], LW, seed + 50)
    else:
        mouth(c, mx, my, 78 * s, "grin" if expr in ("proud", "laugh", "sweet") else "smirk", seed + 50, lw=LW)
    for j, pu in ((0, punch2), (1, punch)):  # the two clubs, folded under the chin or shot forward
        e = 1 - (1 - max(0.0, min(1.0, pu))) ** 3
        sx, sy = x + (88 + 26 * j) * s, yb - (128 - 24 * j) * s
        ex2, ey2 = sx + (62 + 170 * e) * s, sy + (18 - 40 * e + 20 * j) * s
        kx, ky = sx + (72 + 40 * e) * s, sy + (52 - 40 * e) * s
        arm = smooth([(sx, sy), (kx, ky), (ex2, ey2)], 6, False)
        line(c, arm, 28 * s + 6, seed + 52 + j, INK); line(c, arm, 28 * s, seed + 52 + j, org)
        shape(c, ell(ex2 + 12 * s, ey2 - 4 * s, 40 * s, 34 * s, 22), red, LW + 0.4, seed + 55 + j)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.55); c.arc(ex2 + 2 * s, ey2 - 18 * s, 8 * s, 0, 7); c.fill()
    if expr == "scared":
        C.sweat(c, hx + 100 * s, hy - 120 * s, s, 3, seed + 60)


def sheet9(out):
    """hz16 (21/12/2026): crab, mantis shrimp, dropped claw, Zip without his tail."""
    global ZIP_TAIL
    W, H = 2100, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    for k, (talk, e, kw) in enumerate(((None, "smug", {}), (0.9, "proud", {"up": 1.0}), (None, "scared", {"right": 0.0}), (0.6, "nervous", {"guard": 1.0, "walk": True}))):
        B.TALK = talk
        crab(c, 280 + k * 520, 470, 0.72, e, 10 + k, t=0.3, **kw)
    for k, (talk, e, kw) in enumerate(((None, "smug", {}), (0.9, "proud", {}), (0.5, "smug", {"punch": 1.0}), (None, "scared", {}))):
        B.TALK = talk
        mantis(c, 300 + k * 500, 940, 0.9, e, 30 + k, **kw)
    B.TALK = None
    crab_claw(c, 120, 1300, 1.0, -0.3, 0.5, 5)
    zip_tail(c, 560, 1330, 1.0, 7, 0.4)
    ZIP_TAIL = False
    gecko(c, 900, 1440, 0.9, "shout", 8); gecko(c, 1300, 1440, 0.9, "nervous", 8)
    ZIP_TAIL = True
    gecko(c, 1700, 1440, 0.9, "nervous", 8)
    surf.write_to_png(out)


def sheet8(out):
    """hz14-hz15 (20/12/2026): lion, lioness, gorilla, orca, shark, Zip in the orca costume."""
    W, H = 2200, 1900
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    rows = [(lion, 0.72, ((None, "smug", {}), (0.9, "proud", {"walk": True}), (None, "scared", {}), (0.6, "hunt", {"leap": True}))),
            (lioness, 0.72, ((None, "smug", {}), (0.9, "proud", {"walk": True}), (None, "hunt", {"crouch": 1.0}), (0.6, "scared", {}))),
            (orca, 0.6, ((None, "smug", {}), (0.9, "proud", {}), (None, "scared", {}), (0.6, "laugh", {}))),
            (shark, 0.6, ((None, "smug", {}), (0.9, "proud", {}), (None, "scared", {}), (0.6, "laugh", {})))]
    for r, (fn, sc, cells) in enumerate(rows):
        for k, (talk, e, kw) in enumerate(cells):
            B.TALK = talk
            try:
                fn(c, 280 + k * 540, 330 + r * 400, sc * 0.6, e, 10 * r + k, t=0.3, **kw)
            finally:
                B.TALK = None
    for k, e in enumerate(("excited", "shout", "nervous")):
        zip_orca_fin(c, 300 + k * 400, 1850, 0.7, 5)
        gecko(c, 300 + k * 400, 1850, 0.7, e, 6)
        zip_orca_suit(c, 300 + k * 400, 1850, 0.7, 7)
    B.TALK = 0.9
    gorilla(c, 1700, 1850, 0.42, "smug", 3, t=0.3)
    B.TALK = None
    surf.write_to_png(out)


def sheet7(out):
    """hz11-hz13 (19/12/2026): anaconda, cheetah, peregrine (+ gorilla, polar, grizzly as used)."""
    W, H = 2200, 2050
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    rows = [(anaconda, 0.7, ((None, "smug", {}), (0.9, "proud", {"flick": 1.0}), (None, "calm", {"swim": True}), (0.6, "scared", {"rise": 0.4}))),
            (cheetah, 0.72, ((None, "smug", {}), (0.9, "proud", {"walk": True}), (None, "hunt", {"leap": True}), (0.6, "scared", {}))),
            (peregrine, 0.72, ((None, "smug", {}), (0.9, "proud", {"wing": 1.0}), (None, "laugh", {"wing": 0.8, "up": 0.6}), (0.6, "scared", {}))),
            (polar, 0.72, ((None, "smug", {}), (0.9, "proud", {}), (None, "scared", {}), (0.6, "smug", {"swim": True}))),
            (grizzly, 0.72, ((None, "smug", {}), (0.9, "proud", {}), (None, "scared", {}), (0.6, "smug", {"paw": True}))),
            (pizzly, 0.72, ((None, "smug", {}), (0.9, "proud", {}), (None, "scared", {}), (0.6, "smug", {"paw": True})))]
    for r, (fn, sc, cells) in enumerate(rows):
        for k, (talk, e, kw) in enumerate(cells):
            B.TALK = talk
            try:
                fn(c, 280 + k * 540, 300 + r * 330, sc * 0.6, e, 10 * r + k, t=0.3, **kw)
            finally:
                B.TALK = None
    surf.write_to_png(out)


def sheet6(out):
    W, H = 2200, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    rows = [(tiger, 0.72, ((None, "smug", {}), (0.9, "hunt", {"crouch": 1.0}), (None, "hunt", {"leap": True}), (0.6, "scared", {"swim": True}))),
            (gorilla, 0.55, ((None, "smug", {}), (0.9, "smug", {"beat": True}), (None, "scared", {}), (0.6, "proud", {}))),
            (gator, 0.78, ((None, "smug", {}), (0.9, "proud", {"walk": True}), (None, "puzzled", {}), (0.5, "scared", {}))),
            (amcroc, 0.78, ((None, "smug", {}), (0.9, "proud", {"tear": True}), (None, "puzzled", {}), (0.5, "scared", {}))),
            (wolf, 0.7, ((None, "calm", {}), (0.9, "angry", {"run": True}), (None, "proud", {"howl": 1.0}), (0.6, "scared", {}))),
            (hyena, 0.7, ((None, "smug", {}), (0.9, "laugh", {"walk": True}), (None, "proud", {"bone": True}), (0.6, "scared", {}))),
            (shyena, 0.7, ((None, "calm", {}), (0.9, "smug", {"walk": True}), (None, "angry", {}), (0.6, "laugh", {})))]
    for r, (fn, sc, cells) in enumerate(rows):
        for k, (talk, e, kw) in enumerate(cells):
            B.TALK = talk
            try:
                fn(c, 260 + k * 540, 200 + r * 205, sc * 0.55, e, 10 * r + k, t=0.3, **kw) if fn is not gorilla else fn(c, 260 + k * 540, 200 + r * 205, sc * 0.4, e, 10 * r + k, t=0.3, **kw)
            finally:
                B.TALK = None
    surf.write_to_png(out)


def sheet5(out):
    W, H = 2200, 2350
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0.7, 0.82, 0.86); c.paint()
    rows = [(eagle, 0.8, ((None, "proud", {}), (0.9, "smug", {"wing": 1.0, "up": 0.3}), (0.5, "scared", {"wing": 0.8, "up": 0.9}), (None, "laugh", {}))),
            (hornedowl, 0.8, ((None, "calm", {}), (0.9, "shout", {"wing": 1.0, "up": 0.4}), (0.4, "smug", {"glow": True}), (None, "neutral", {"wing": 0.6}))),
            (jaguar, 0.72, ((None, "smug", {"napkin": True}), (0.8, "hunt", {"crouch": 1.0}), (None, "hunt", {"leap": True}), (0.6, "proud", {"walk": True}))),
            (caiman, 0.8, ((None, "proud", {"bow": True}), (0.9, "scared", {"walk": True}), (0.4, "puzzled", {}), (None, "smug", {}))),
            (rhino, 0.72, ((None, "angry", {}), (0.9, "angry", {"walk": True, "dust": True}), (None, "proud", {}), (0.5, "happy", {"squint": False})))]
    for j, (fn, s, cells) in enumerate(rows):
        for k, (tk, e, kw) in enumerate(cells):
            px, py = 290 + k * 545, 400 + j * 455
            B.TALK = tk
            fn(c, px - (30 if fn in (jaguar, caiman, rhino) else 0), py, s, e, 1 + 100 * k, t=0.7, **kw)
            B.TALK = None
            label(c, f"{fn.__name__} {e} {kw or ''}", px, py + 42, 20)
    surf.write_to_png(out)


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


def anteater(c, x, yb, s, expr, seed, t=0.0, walk=False, stand=0.0, tongue=0.0, arms=None):
    """Giant anteater / tamanduá-bandeira (qv10, 22/12/2026; side view, facing right): grey-brown coat, the black diagonal
    band with white edges from the throat over the shoulder, pale front legs with a black wrist band, long curved front
    claws (walks on its knuckles), a long tube snout with a tiny mouth at the tip, a huge bushy fan tail.
    stand 0..1: rears up on the hind legs leaning on the tail (Smithsonian: its defensive pose), front arms open with the
    claws out (arms 0..1 overrides how open). tongue 0..1: the long sticky tongue out of the snout tip. The mouth at the
    snout tip opens with the voice (design_b.TALK) and the tongue flicks. expr: calm, smug, proud, angry, scared, happy."""
    col, dk, pale, blk, wht = (0.5, 0.45, 0.4), (0.36, 0.32, 0.28), (0.88, 0.84, 0.76), (0.12, 0.11, 0.1), (0.97, 0.96, 0.92)
    k_t = _tk()
    ph = t * 9
    bob = 6 * abs(math.sin(ph)) * s if walk and stand < 0.1 else 0
    st = max(0.0, min(1.0, stand))
    ao = st if arms is None else arms
    # tail: a big fan of long hair behind, resting on the ground (it props the body when standing)
    tx, ty = x - 170 * s, yb - 90 * s
    fan = smooth([(tx + 20 * s, ty - 30 * s), (tx - 120 * s, ty - 130 * s - 40 * st * s), (tx - 250 * s, ty - 90 * s - 30 * st * s),
                  (tx - 300 * s, ty + 20 * s), (tx - 260 * s, yb - 4 * s), (tx - 120 * s, yb - 2 * s), (tx + 20 * s, ty + 50 * s)], 6)
    shape(c, fan, dk, LW, seed)
    for j in range(7):
        a0 = tx - (60 + 30 * j) * s
        line(c, smooth([(a0, ty - (60 + 6 * j) * s), (a0 - 30 * s, ty - 20 * s), (a0 - 40 * s, ty + 40 * s)], 3, False), 2.4, seed + 1 + j, (0.28, 0.25, 0.22))
    # hind legs (stay on the ground)
    for k_, lx in enumerate((-120, -60)):
        f = 26 * math.sin(ph + k_ * math.pi) * s if walk and st < 0.1 else 0
        X = x + lx * s
        shape(c, [(X - 30 * s, yb - 110 * s), (X + 30 * s, yb - 110 * s), (X + 26 * s + f, yb), (X - 30 * s + f, yb)], dk if k_ == 0 else col, LW, seed + 10 + k_)
        for j in (-1, 0, 1):
            shape(c, ell(X + f + j * 14 * s, yb - 5 * s, 8 * s, 6 * s, 8), (0.25, 0.22, 0.2), 1.6, seed + 12 + j)
    # everything above the hips turns up around the hip when standing
    hpx, hpy = x - 90 * s, yb - 100 * s - bob
    c.save(); c.translate(hpx, hpy); c.rotate(-1.2 * st); c.translate(-hpx, -hpy)
    Y = yb - bob
    # front legs (back one first): knuckle-walking on the ground, or arms open with the claws out when standing
    def front_leg(lx, side, sd):
        if st < 0.5:
            f = 30 * math.sin(ph + side * math.pi) * s if walk else 0
            X = x + lx * s
            shape(c, [(X - 30 * s, Y - 120 * s), (X + 30 * s, Y - 120 * s), (X + 30 * s + f, Y - 6 * s), (X - 26 * s + f, Y - 6 * s)], pale, LW, sd)
            shape(c, [(X - 30 * s + f * 0.4, Y - 62 * s), (X + 30 * s + f * 0.4, Y - 62 * s), (X + 30 * s + f * 0.5, Y - 44 * s), (X - 28 * s + f * 0.5, Y - 44 * s)], blk, 1.6, sd + 1)
            for j in range(3):  # claws folded under (knuckle walk)
                line(c, smooth([(X + (-14 + 14 * j) * s + f, Y - 8 * s), (X + (-4 + 14 * j) * s + f, Y + 2 * s), (X + (-20 + 14 * j) * s + f, Y + 4 * s)], 3, False), 4 * s + 1, sd + 2 + j, (0.2, 0.18, 0.16))
        else:  # arm reaching forward-up from the shoulder, claws spread like a hug
            sx_, sy_ = x + 90 * s, Y - 150 * s
            ang = -0.2 - 0.75 * ao + (0.4 if side else 0.0)  # local angle; the body frame is turned up by 1.2 rad
            a = ang - 1.2
            L = 170 * s
            ex_, ey_ = sx_ + L * math.cos(a + 1.2), sy_ - L * math.sin(a + 1.2)
            line(c, [(sx_, sy_), (ex_, ey_)], 52 * s, sd, INK); line(c, [(sx_, sy_), (ex_, ey_)], 44 * s, sd + 1, pale)
            mx, my = sx_ + 0.62 * (ex_ - sx_), sy_ + 0.62 * (ey_ - sy_)
            c.new_path(); c.set_source_rgb(*blk); c.arc(mx, my, 23 * s, 0, 7); c.fill()
            for j in range(3):  # the long curved claws
                b0 = a + 1.2 + (j - 1) * 0.35
                pts = [(ex_, ey_), (ex_ + 50 * s * math.cos(b0), ey_ - 50 * s * math.sin(b0)), (ex_ + 70 * s * math.cos(b0 - 0.5), ey_ - 70 * s * math.sin(b0 - 0.5))]
                line(c, smooth(pts, 3, False), 8 * s + 1.5, sd + 3 + j, (0.22, 0.2, 0.18))
    front_leg(150, 1, seed + 20)
    # body
    body = smooth([(x - 190 * s, Y - 110 * s), (x - 170 * s, Y - 200 * s), (x - 40 * s, Y - 245 * s), (x + 110 * s, Y - 230 * s),
                   (x + 200 * s, Y - 170 * s), (x + 190 * s, Y - 100 * s), (x + 40 * s, Y - 80 * s), (x - 120 * s, Y - 80 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 30)
    C.soft(c, body, (0.2, 0.18, 0.16), 0.14)
    # the black band with white edges, from the throat over the shoulder to the back
    band = [(x + 190 * s, Y - 120 * s), (x + 150 * s, Y - 205 * s), (x - 10 * s, Y - 246 * s), (x - 60 * s, Y - 238 * s), (x + 110 * s, Y - 178 * s), (x + 160 * s, Y - 108 * s)]
    shape(c, [(px + 6 * s, py - 8 * s) for px, py in band], wht, 1.5, seed + 31)
    shape(c, band, blk, 1.8, seed + 32)
    front_leg(100, 0, seed + 40)
    # head: a small skull and a long tube snout to the right
    hx, hy = x + 205 * s, Y - 175 * s
    c.save(); c.translate(hx - 20 * s, hy); c.rotate(1.05 * st); c.translate(-(hx - 20 * s), -hy)  # the head stays level
    droop = {"scared": 18, "calm": 6}.get(expr, 0) * s
    snout = smooth([(hx - 30 * s, hy - 38 * s), (hx + 40 * s, hy - 34 * s), (hx + 200 * s, hy - 10 * s + droop), (hx + 214 * s, hy + 6 * s + droop),
                    (hx + 200 * s, hy + 18 * s + droop), (hx + 40 * s, hy + 34 * s), (hx - 30 * s, hy + 30 * s)], 6)
    shape(c, snout, col, LW + 0.4, seed + 50)
    C.soft(c, snout, (0.2, 0.18, 0.16), 0.1)
    shape(c, smooth([(hx - 8 * s, hy - 34 * s), (hx - 2 * s, hy - 62 * s), (hx + 18 * s, hy - 66 * s), (hx + 22 * s, hy - 34 * s)], 3), dk, LW, seed + 51)  # ear
    tip = (hx + 212 * s, hy + 8 * s + droop)
    mo = k_t
    if mo or tongue > 0:
        c.new_path(); c.set_source_rgb(0.45, 0.12, 0.14); c.save(); c.translate(*tip); c.scale(1, 0.5 + 0.9 * mo); c.arc(0, 0, 11 * s, 0, 7); c.restore(); c.fill()
    tl_ = max(tongue, 0.35 * mo * (0.5 + 0.5 * math.sin(t * 30)))
    if tl_ > 0.02:
        L = 230 * s * tl_
        pts = [tip, (tip[0] + L * 0.5, tip[1] + 14 * s * math.sin(t * 8)), (tip[0] + L, tip[1] + 30 * s * tl_)]
        line(c, smooth(pts, 4, False), 9 * s + 2, seed + 52, INK); line(c, smooth(pts, 4, False), 7 * s, seed + 53, (0.86, 0.36, 0.48))
    c.new_path(); c.set_source_rgb(*INK); c.arc(tip[0] - 4 * s, tip[1] - 6 * s, 4 * s, 0, 7); c.fill()  # nostril
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "angry": 0.3}.get(expr, 0.0)
    eye(c, hx + 48 * s, hy - 10 * s, 15 * s, (0.6, 0.0) if expr != "scared" else (0.1, -0.2), lid, -0.25 if expr == "angry" else 0, bag=False, skin=col, seed=seed + 54, lw=LW, pupil=0.36)
    if expr == "angry" or (st > 0.5 and expr != "scared"):
        line(c, [(hx + 30 * s, hy - 34 * s), (hx + 66 * s, hy - 24 * s)], 4, seed + 55)
    c.restore()
    c.restore(); c.new_path()


def sheet10(out):
    """qv10 (22/12/2026): tamanduá-bandeira (anteater): walk, stand up (defence), tongue, talking."""
    W, H = 2000, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — tamanduá-bandeira (qv10)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw, tk) in enumerate((("calm", {}, None), ("smug", {"walk": True, "t": 0.3}, None), ("proud", {"tongue": 1.0}, None),
                                     ("angry", {"stand": 1.0}, None), ("proud", {"stand": 0.6}, 0.8), ("scared", {}, 0.7))):
        px, py = 420 + (k % 3) * 600, 600 + (k // 3) * 600
        B.TALK = tk
        anteater(c, px, py, 0.62, e, 1 + 100 * k, **kw)
        B.TALK = None
        label(c, f"{e} {kw} talk={tk}", px, py + 36, 22)
    surf.write_to_png(out)


# ---------- qv12 (23/12/2026): cachalote (sperm whale) ----------
def spermwhale(c, x, yb, s, expr, seed, t=0.0, mouth_open=None):
    """Sperm whale (cachalote), side view facing right, yb = belly line: dark grey-brown body with wrinkled skin, the huge
    square head (about a third of the body, NOAA), a narrow lower jaw underneath with the teeth (teeth only on the lower
    jaw, NOAA), a low hump and knuckles instead of a tall fin, wide triangular flukes; a big cartoon eye with a visible
    pupil near the jaw corner. The lower jaw drops with the voice (design_b.TALK) or with mouth_open 0..1."""
    skin, dk, lt = (0.36, 0.33, 0.36), (0.24, 0.22, 0.25), (0.62, 0.6, 0.64)
    w = 18 * math.sin(t * 2.6)
    # flukes (behind the body)
    shape(c, smooth([(x - 420 * s, yb - 120 * s), (x - 520 * s, yb - (210 + w) * s), (x - 560 * s, yb - (200 + w) * s), (x - 500 * s, yb - 118 * s),
                     (x - 560 * s, yb - (40 - w) * s), (x - 520 * s, yb - (30 - w) * s)], 3), skin, LW, seed)
    body = smooth([(x - 440 * s, yb - 115 * s), (x - 300 * s, yb - 160 * s), (x - 160 * s, yb - 205 * s), (x - 90 * s, yb - 225 * s), (x - 40 * s, yb - 240 * s),
                   (x + 120 * s, yb - 250 * s), (x + 330 * s, yb - 245 * s), (x + 345 * s, yb - 160 * s), (x + 330 * s, yb - 80 * s),
                   (x + 200 * s, yb - 60 * s), (x + 20 * s, yb - 20 * s), (x - 200 * s, yb - 30 * s), (x - 380 * s, yb - 80 * s)], 6)
    shape(c, body, skin, LW + 0.6, seed + 1)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    for k in range(9):  # wrinkled skin behind the head
        bx = x - 330 * s + k * 42 * s
        line(c, smooth([(bx, yb - 190 * s), (bx + 14 * s, yb - 140 * s), (bx - 4 * s, yb - 90 * s)], 3, False), 2.2, seed + 2 + k, dk)
    shape(c, smooth([(x - 300 * s, yb - 40 * s), (x - 60 * s, yb - 40 * s), (x + 180 * s, yb - 70 * s), (x + 180 * s, yb), (x - 300 * s, yb)], 4), lt, 2, seed + 12)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 1, closed=True)
    line(c, smooth([(x + 40 * s, yb - 245 * s), (x + 50 * s, yb - 160 * s), (x + 60 * s, yb - 90 * s)], 3, False), 2.4, seed + 13, dk)  # where the head ends
    for k in range(3):  # hump + knuckles
        hx = x - 150 * s - k * 70 * s
        shape(c, smooth([(hx - 30 * s, yb - (200 - 28 * k) * s), (hx, yb - (232 - 28 * k) * s), (hx + 30 * s, yb - (205 - 28 * k) * s)], 3), skin, 2.4, seed + 14 + k)
    shape(c, smooth([(x - 40 * s, yb - 70 * s), (x - 80 * s, yb + 10 * s), (x - 120 * s, yb + 20 * s), (x - 70 * s, yb - 60 * s)], 3), skin, LW, seed + 18)  # flipper
    # lower jaw: long and narrow, hinged at the back (x + 80), drops with the voice
    k = _tk() if mouth_open is None else mouth_open
    a = 0.05 + 0.42 * k
    jx, jy = x + 80 * s, yb - 70 * s
    L = 250 * s
    tip = (jx + L * math.cos(a), jy + L * math.sin(a))
    if k > 0.05:
        shape(c, [(jx, jy), (x + 330 * s, yb - 80 * s), tip], (0.55, 0.18, 0.2), 2.4, seed + 19)
    jaw = [(jx, jy - 6 * s), tip, (tip[0] - 10 * s, tip[1] + 22 * s), (jx, jy + 26 * s)]
    shape(c, jaw, lt, LW, seed + 20)
    for j in range(7):  # teeth on the lower jaw only
        u = 0.2 + 0.11 * j
        px, py = jx + (tip[0] - jx) * u, jy - 4 * s + (tip[1] - jy) * u
        shape(c, [(px - 6 * s, py), (px + 6 * s, py), (px, py - 16 * s)], (1, 0.99, 0.94), 1.3, seed + 21 + j)
    lid = {"smug": 0.4, "scared": 0.0, "proud": 0.3, "calm": 0.35}.get(expr, 0.12)
    ex_, ey = x + 20 * s, yb - 112 * s
    shape(c, ell(ex_, ey, 40 * s, 40 * s, 18), (1, 1, 0.98), 2.4, seed + 30)
    eye(c, ex_, ey, 34 * s, (0.5, 0.1) if expr != "scared" else (-0.3, -0.4), lid, -0.2 if expr == "smug" else 0, bag=False, skin=skin, seed=seed + 31, lw=LW, pupil=0.42)
    if expr == "angry":
        line(c, [(ex_ - 40 * s, ey - 50 * s), (ex_ + 36 * s, ey - 34 * s)], 7 * s, seed + 32)
    if expr == "scared":
        C.sweat(c, x + 300 * s, yb - 280 * s, s, 3, seed + 33)


def sheet11(out):
    """qv11-qv12 (23/12/2026): cachalote (new), orca, sucuri and jacaré poses used in the two episodes."""
    W, H = 2200, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — cachalote (qv12) + sucuri/jacaré (qv11)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, tk) in enumerate((("calm", None), ("proud", 0.9), ("angry", 0.5), ("scared", None))):
        B.TALK = tk
        spermwhale(c, 600 + (k % 2) * 1050, 420 + (k // 2) * 420, 0.75, e, 1 + 10 * k, t=0.4 * k)
        B.TALK = None
        label(c, f"{e} talk={tk}", 600 + (k % 2) * 1050, 450 + (k // 2) * 420, 22)
    B.TALK = 0.8
    anaconda(c, 400, 1400, 0.6, "smug", 50, swim=True)
    caiman(c, 1100, 1400, 0.7, "scared", 60, swim=True)
    B.TALK = None
    orca(c, 1800, 1400, 0.5, "smug", 70)
    surf.write_to_png(out)


# ---------- qv13-qv14 (24/12/2026): queixada (white-lipped peccary) and Titanoboa ----------
def titanoboa(c, x, yb, s, expr, seed, **kw):
    """Titanoboa (qv14, 24/12/2026): extinct giant boid of the Paleocene of Colombia, ~58-60 million years ago (Head et al.,
    Nature 2009). Same body plan as the anaconda drawing (a boid), but an earthy brown-grey coat with dark saddle blotches
    and a cream belly so it never reads as today's sucuri. The real colour is unknown (only vertebrae were found): the
    episode says so. Jaw opens with the voice (design_b.TALK)."""
    return anaconda(c, x, yb, s, expr, seed, pal=((0.55, 0.45, 0.32), (0.92, 0.86, 0.7), (0.24, 0.16, 0.1)), **kw)


def peccary(c, x, yb, s, expr, seed, t=0.0, walk=False, run=False, crest=0.0, clack=0.0, kind="queixada"):
    """Queixada / white-lipped peccary (qv13, 24/12/2026; side view, facing right): stocky barrel body with dark grey-black
    bristly coat, the white patch on the lips and chin that gives the name, a pig-like snout with a round disc nose, small
    round ears, short thin legs with little hooves, a crest of long bristles along the back (crest 0..1 raises it, the
    alarm/threat pose), a tiny tusk. walk/run: legs step (run = faster, body tilted). clack 0..1: the jaw snaps open and
    shut fast (teeth clattering, its warning; Ultimate Ungulate). The jaw also opens with the voice (design_b.TALK).
    expr: calm, smug, proud, angry, scared, happy."""
    col, dk, wht, nose = (0.27, 0.25, 0.25), (0.15, 0.14, 0.14), (0.97, 0.96, 0.92), (0.55, 0.42, 0.42)
    boar = kind == "javali"  # qv13: the invasive wild boar (Ibama), shown once: brown coat, no white lips, bigger tusks
    if boar:
        col, dk, wht = (0.45, 0.33, 0.24), (0.3, 0.22, 0.16), (0.45, 0.33, 0.24)
    ph = t * (16 if run else 9)
    bob = (8 if run else 4) * abs(math.sin(ph)) * s if (walk or run) else 0
    Y = yb - bob
    # legs (far pair first)
    def leg(lx, ph0, sd, cc):
        f = (34 if run else 20) * math.sin(ph + ph0) * s if (walk or run) else 0
        X = x + lx * s
        shape(c, [(X - 17 * s, Y - 95 * s), (X + 17 * s, Y - 95 * s), (X + 11 * s + f, yb - 12 * s), (X - 11 * s + f, yb - 12 * s)], cc, LW, sd)
        shape(c, [(X - 13 * s + f, yb - 14 * s), (X + 13 * s + f, yb - 14 * s), (X + 15 * s + f, yb), (X - 13 * s + f, yb)], (0.12, 0.1, 0.1), 1.6, sd + 1)
    leg(-95, math.pi, seed, dk); leg(95, 0, seed + 2, dk)
    # body: a barrel, higher at the shoulders
    body = smooth([(x - 170 * s, Y - 120 * s), (x - 140 * s, Y - 190 * s), (x - 20 * s, Y - 215 * s), (x + 110 * s, Y - 205 * s),
                   (x + 170 * s, Y - 160 * s), (x + 160 * s, Y - 95 * s), (x + 40 * s, Y - 72 * s), (x - 120 * s, Y - 78 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 4)
    C.soft(c, body, (0.05, 0.05, 0.05), 0.16)
    for j in range(16):  # bristle strokes on the coat
        bx = x - 140 * s + j * 18 * s
        line(c, [(bx, Y - 175 * s + 18 * s * math.sin(j)), (bx - 8 * s, Y - 150 * s + 18 * s * math.sin(j))], 1.8, seed + 5 + j, (0.42, 0.4, 0.4))
    # the crest of long bristles on the back
    cr = 0.25 + 0.75 * max(0.0, min(1.0, crest))
    for j in range(11):
        u = j / 10
        bx = x - 140 * s + 260 * s * u
        by = Y - (190 + 25 * math.sin(math.pi * u)) * s
        L = (16 + 34 * cr * math.sin(math.pi * u)) * s
        a = -1.9 + 0.5 * u - 0.15 * math.sin(t * 20 + j) * (1 if crest > 0.5 else 0)
        line(c, [(bx, by), (bx + L * math.cos(a), by + L * math.sin(a))], 3.2 * s + 1, seed + 25 + j, dk)
    leg(-60, 0, seed + 40, col); leg(130, math.pi, seed + 42, col)
    # tail stub
    line(c, smooth([(x - 168 * s, Y - 160 * s), (x - 190 * s, Y - 150 * s), (x - 186 * s, Y - 130 * s)], 3, False), 6 * s + 1, seed + 44, dk)
    # head: wedge to the right, white lips/chin, disc nose; lower jaw hinged under the eye
    hx, hy = x + 175 * s, Y - 150 * s
    k = _tk()
    if clack > 0:
        k = max(k, clack * (0.5 + 0.5 * math.sin(t * 38)))
    gap = 0.38 * k
    jx, jy = hx + 10 * s, hy + 20 * s
    jaw = [(jx, jy), (hx + 120 * s, jy + 12 * s), (hx + 118 * s, jy + 34 * s), (jx - 6 * s, jy + 38 * s)]
    ca, sa = math.cos(gap), math.sin(gap)
    jaw = [(jx + (px - jx) * ca - (py - jy) * sa, jy + (px - jx) * sa + (py - jy) * ca) for px, py in jaw]
    if k > 0.03:
        shape(c, [(jx, jy), (hx + 128 * s, jy + 6 * s), jaw[1]], (0.55, 0.15, 0.18), 2.2, seed + 45)
        for j in range(4):  # little teeth on the upper jaw
            tx_ = jx + 24 * s + j * 24 * s
            shape(c, [(tx_ - 5 * s, jy + 7 * s), (tx_ + 5 * s, jy + 7 * s), (tx_, jy + 17 * s)], (1, 0.99, 0.94), 1.2, seed + 46 + j)
    shape(c, smooth(jaw, 3), wht, LW, seed + 50)  # white chin
    head = smooth([(hx - 50 * s, hy - 60 * s), (hx + 20 * s, hy - 62 * s), (hx + 120 * s, hy - 18 * s), (hx + 132 * s, hy + 24 * s),
                   (hx + 20 * s, hy + 28 * s), (hx - 60 * s, hy + 40 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 51)
    shape(c, smooth([(hx + 40 * s, hy + 4 * s), (hx + 120 * s, hy + 8 * s), (hx + 130 * s, hy + 26 * s), (hx + 30 * s, hy + 28 * s)], 3), wht, 1.8, seed + 52)  # white lip band
    shape(c, ell(hx + 132 * s, hy + 2 * s, 14 * s, 24 * s, 14), nose, LW, seed + 53)  # disc nose
    for dy in (-8, 10):
        c.new_path(); c.set_source_rgb(*INK); c.arc(hx + 134 * s, hy + dy * s, 3.5 * s, 0, 7); c.fill()
    if boar:  # big curved tusks
        line(c, smooth([(hx + 70 * s, hy + 22 * s), (hx + 88 * s, hy - 4 * s), (hx + 80 * s, hy - 22 * s)], 3, False), 9 * s + 2, seed + 54, (1, 0.99, 0.94))
    else:
        shape(c, [(hx + 62 * s, hy + 18 * s), (hx + 70 * s, hy + 18 * s), (hx + 64 * s, hy + 36 * s)], (1, 0.99, 0.94), 1.4, seed + 54)  # tusk
    ears = -0.3 if expr in ("angry",) or crest > 0.5 else 0.2
    shape(c, smooth([(hx - 40 * s, hy - 52 * s), (hx - 52 * s + 20 * ears * s, hy - 90 * s), (hx - 20 * s, hy - 58 * s)], 3), dk, LW, seed + 55)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "angry": 0.3}.get(expr, 0.0)
    eye(c, hx + 26 * s, hy - 26 * s, 15 * s, (0.6, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0,
        bag=False, skin=col, seed=seed + 56, lw=LW, pupil=0.4)
    if expr == "angry":
        line(c, [(hx + 6 * s, hy - 50 * s), (hx + 46 * s, hy - 38 * s)], 5 * s + 1, seed + 57)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 80 * s, s, 2, seed + 58)


def otter(c, x, yb, s, expr, seed, t=0.0, swim=False, stand=0.0, splash=0.0, walk=False):
    """Ariranha / giant otter (long video "Os animais que fazem a onça fugir", 24/12/2026; side view, facing right): long
    sleek dark-brown body, the cream throat patch (unique to each animal), small round ears, whiskers, webbed feet, a flat
    paddle tail. stand 0..1: the "periscope" alarm pose, up on the hind legs with the head high (giant otters raise the head
    to look and call); swim: only head, neck and the top of the back above the waterline yb (the caller draws the water in
    front); splash 0..1: water thrown up around it (the family's mobbing). Mouth opens with the voice (design_b.TALK) and
    when expr == "angry" (its loud alarm call). expr: calm, proud, angry, scared, happy, smug."""
    col, dk, thr = (0.36, 0.24, 0.16), (0.22, 0.14, 0.09), (0.96, 0.9, 0.74)
    st = max(0.0, min(1.0, stand))
    ph = t * 9
    bob = 5 * math.sin(t * 3) * s if swim else (4 * abs(math.sin(ph)) * s if walk else 0)
    Y = yb + bob
    ang = -1.05 * st  # body rotates up around the hips when it stands
    ca, sa = math.cos(ang), math.sin(ang)
    hipx, hipy = x - 60 * s, Y - 40 * s

    def R(px, py):  # rotate a body point around the hips
        dx, dy = px - hipx, py - hipy
        return hipx + dx * ca - dy * sa, hipy + dx * sa + dy * ca
    if not swim:
        # paddle tail on the ground behind
        shape(c, smooth([(x - 70 * s, Y - 60 * s), (x - 190 * s, Y - 40 * s), (x - 260 * s, Y - 14 * s), (x - 250 * s, Y - 4 * s),
                         (x - 170 * s, Y - 18 * s), (x - 70 * s, Y - 24 * s)], 4), col, LW, seed)
        for lx, ph0, cc in ((-70, math.pi, dk), (60, 0, dk)):  # far legs
            f = 16 * math.sin(ph + ph0) * s if walk else 0
            X, Yt = R(x + lx * s, Y - 50 * s)
            if st > 0.5 and lx > 0:
                continue
            shape(c, [(X - 14 * s, Yt), (X + 14 * s, Yt), (x + lx * s + 18 * s + f, yb), (x + lx * s - 16 * s + f, yb)], cc, LW, seed + 1 + int(lx))
    body = [R(px, py) for px, py in [(x - 90 * s, Y - 30 * s), (x - 110 * s, Y - 80 * s), (x - 40 * s, Y - 120 * s), (x + 80 * s, Y - 118 * s),
                                     (x + 150 * s, Y - 100 * s), (x + 150 * s, Y - 50 * s), (x + 60 * s, Y - 26 * s)]]
    shape(c, smooth(body, 6), col, LW + 0.6, seed + 4)
    C.soft(c, smooth(body, 6), (0.05, 0.03, 0.02), 0.18)
    for j in range(9):  # sleek wet-fur strokes
        px, py = R(x - 80 * s + j * 25 * s, Y - 95 * s + 8 * s * math.sin(j * 1.7))
        line(c, [(px, py), (px + 14 * s, py + 4 * s)], 1.8, seed + 5 + j, (0.5, 0.36, 0.26))
    if not swim:
        for lx, ph0 in ((-40, 0), (110, math.pi)):  # near legs + webbed feet
            f = 16 * math.sin(ph + ph0) * s if walk else 0
            X, Yt = R(x + lx * s, Y - 45 * s)
            if st > 0.5 and lx > 0:  # standing: the front paws hang in front of the chest
                cx_, cy_ = R(x + 140 * s, Y - 60 * s)
                shape(c, smooth([(X - 10 * s, Yt), (cx_ + 10 * s, cy_ + 10 * s), (cx_ + 26 * s, cy_ + 36 * s), (cx_ - 4 * s, cy_ + 34 * s)], 4), col, LW, seed + 20)
                continue
            fx = x + lx * s + f
            shape(c, [(X - 15 * s, Yt), (X + 15 * s, Yt), (fx + 16 * s, yb - 8 * s), (fx - 16 * s, yb - 8 * s)], col, LW, seed + 21 + int(lx))
            shape(c, smooth([(fx - 20 * s, yb - 10 * s), (fx + 30 * s, yb - 10 * s), (fx + 36 * s, yb), (fx - 20 * s, yb)], 3), dk, 1.8, seed + 22 + int(lx))
    # neck + head (front end of the body)
    nx, ny = R(x + 150 * s, Y - 90 * s)
    hx, hy = nx + 70 * s, ny - 40 * s - 30 * s * st
    shape(c, smooth([(nx - 30 * s, ny + 30 * s), (nx - 20 * s, ny - 40 * s), (hx - 20 * s, hy - 30 * s), (hx + 10 * s, hy + 30 * s), (nx + 30 * s, ny + 40 * s)], 4), col, LW, seed + 30)
    # cream throat patch with its own blotchy outline
    shape(c, smooth([(nx - 6 * s, ny + 6 * s), (nx + 20 * s, ny - 20 * s), (hx - 6 * s, hy + 16 * s), (hx + 22 * s, hy + 34 * s), (nx + 40 * s, ny + 30 * s), (nx + 10 * s, ny + 34 * s)], 4),
          thr, 2.0, seed + 31)
    head = smooth([(hx - 50 * s, hy - 10 * s), (hx - 30 * s, hy - 48 * s), (hx + 30 * s, hy - 50 * s), (hx + 80 * s, hy - 26 * s), (hx + 96 * s, hy + 2 * s),
                   (hx + 70 * s, hy + 22 * s), (hx, hy + 26 * s), (hx - 44 * s, hy + 16 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 32)
    shape(c, ell(hx - 30 * s, hy - 44 * s, 14 * s, 12 * s, 12), dk, LW, seed + 33)  # round ear
    shape(c, ell(hx + 92 * s, hy - 6 * s, 13 * s, 10 * s, 12), (0.12, 0.08, 0.06), 2, seed + 34)  # nose
    k = max(_tk(), (0.55 + 0.45 * math.sin(t * 30)) if expr == "angry" and B.TALK is None else 0.0)
    if k > 0.05:  # open mouth: dark gap + little teeth
        gap = (6 + 26 * k) * s
        shape(c, smooth([(hx + 20 * s, hy + 12 * s), (hx + 88 * s, hy + 10 * s), (hx + 70 * s, hy + 14 * s + gap), (hx + 26 * s, hy + 16 * s + gap * 0.6)], 3),
              (0.5, 0.13, 0.15), 2, seed + 35)
        for j in range(3):
            tx_ = hx + 40 * s + j * 16 * s
            shape(c, [(tx_ - 4 * s, hy + 12 * s), (tx_ + 4 * s, hy + 12 * s), (tx_, hy + 22 * s)], (1, 0.99, 0.94), 1.2, seed + 36 + j)
    else:
        line(c, smooth([(hx + 30 * s, hy + 14 * s), (hx + 60 * s, hy + 18 * s), (hx + 84 * s, hy + 12 * s)], 3, False), 2.4, seed + 35)
    for j in range(3):  # whiskers
        line(c, [(hx + 78 * s, hy + 4 * s + j * 5 * s), (hx + 128 * s, hy - 8 * s + j * 12 * s)], 1.5, seed + 40 + j)
    lid = {"smug": 0.45, "calm": 0.3, "proud": 0.35, "angry": 0.25}.get(expr, 0.0)
    eye(c, hx + 36 * s, hy - 22 * s, 13 * s, (0.6, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0,
        bag=False, skin=col, seed=seed + 45, lw=LW, pupil=0.42)
    if expr == "angry":
        line(c, [(hx + 18 * s, hy - 44 * s), (hx + 54 * s, hy - 34 * s)], 5 * s + 1, seed + 46)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 70 * s, s, 2, seed + 47)
    if splash > 0:
        for j in range(7):
            a = -math.pi / 2 + (j - 3) * 0.35
            L = (60 + 30 * math.sin(t * 12 + j)) * s * splash
            sx_, sy_ = x + (j - 3) * 40 * s, yb
            line(c, [(sx_, sy_), (sx_ + L * math.cos(a), sy_ + L * math.sin(a))], 4 * s + 1, seed + 50 + j, (0.75, 0.88, 0.95))
            shape(c, ell(sx_ + L * 1.15 * math.cos(a), sy_ + L * 1.15 * math.sin(a), 7 * s, 9 * s, 10), (0.82, 0.92, 0.98), 1.5, seed + 60 + j)


# ---------- qv15-qv16 (25/12/2026): harpia, ema / avestruz, seriema ----------
def harpy(c, x, yb, s, expr, seed, t=0.0, wing=0.0, up=0.0, feet=True, crest=0.6):
    """Harpia / harpy eagle (qv15, 25/12/2026; front view, same body plan as eagle()): slate-grey back and wings, white
    belly, the black chest band, pale grey head with the forked double crest (crest 0..1 raises it), dark hooked beak,
    thick yellow legs with HUGE black talons (rear talons ~7.6-10 cm, Peregrine Fund). Beak opens with the voice.
    expr: proud, smug, scared, laugh, neutral, angry."""
    col, dark, white, grey, yel = (0.33, 0.35, 0.38), (0.18, 0.19, 0.21), (0.98, 0.97, 0.94), (0.78, 0.79, 0.8), (0.98, 0.78, 0.24)
    shape(c, smooth([(x - 46 * s, yb - 60 * s), (x + 46 * s, yb - 60 * s), (x + 62 * s, yb + 40 * s), (x, yb + 50 * s), (x - 62 * s, yb + 40 * s)], 4), col, LW, seed)  # tail
    for k in range(3):
        line(c, [(x - 54 * s, yb + (0 + 14 * k) * s), (x + 54 * s, yb + (0 + 14 * k) * s)], 3, seed + 1 + k, dark)
    for side in (-1, 1):
        if wing > 0.15:
            _wing(c, x + side * 78 * s, yb - 235 * s, side, wing, s, col, dark, seed + 10 + 8 * side, up)
    body = smooth([(x - 70 * s, yb - 24 * s), (x - 104 * s, yb - 150 * s), (x - 76 * s, yb - 262 * s), (x + 76 * s, yb - 262 * s), (x + 104 * s, yb - 150 * s), (x + 70 * s, yb - 24 * s), (x, yb)], 6)
    shape(c, body, white, LW + 0.6, seed + 3)
    C.soft(c, body, (0.1, 0.1, 0.12), 0.12)
    band = smooth([(x - 84 * s, yb - 250 * s), (x + 84 * s, yb - 250 * s), (x + 92 * s, yb - 200 * s), (x, yb - 186 * s), (x - 92 * s, yb - 200 * s)], 4)
    shape(c, band, dark, LW, seed + 4)  # the black chest band
    for k in range(6):  # leg "trousers" stripes
        px = x + ((k % 2) * 2 - 1) * 40 * s
        line(c, smooth([(px - 14 * s, yb - (40 + 22 * (k // 2)) * s), (px, yb - (32 + 22 * (k // 2)) * s), (px + 14 * s, yb - (40 + 22 * (k // 2)) * s)], 3, False), 2.4, seed + 30 + k, grey)
    if wing <= 0.15:
        for side in (-1, 1):
            _wing(c, x + side * 74 * s, yb - 225 * s, side, 0.0, s, col, dark, seed + 10 + 8 * side)
    if feet:
        for side in (-1, 1):
            line(c, [(x + side * 38 * s, yb - 40 * s), (x + side * 40 * s, yb - 2 * s)], 22 * s, seed + 39, INK)
            line(c, [(x + side * 38 * s, yb - 40 * s), (x + side * 40 * s, yb - 2 * s)], 17 * s, seed + 38, yel)
            for j in (-1, 0, 1):
                fx = x + side * 40 * s + j * 20 * s
                line(c, [(x + side * 40 * s, yb - 6 * s), (fx, yb + 10 * s)], 11 * s, seed + 40 + j, yel)
                shape(c, smooth([(fx - 7 * s, yb + 6 * s), (fx + 7 * s, yb + 6 * s), (fx + 4 * s, yb + 34 * s), (fx - 2 * s, yb + 40 * s)], 3), INK, 1.4, seed + 46 + j)  # big talons
    hy = yb - 318 * s
    cr = 0.3 + 0.7 * max(0.0, min(1.0, crest))
    for side in (-1, 1):  # forked double crest
        for j in range(3):
            bx = x + side * (20 + 10 * j) * s
            line(c, smooth([(bx, hy - 62 * s), (bx + side * (14 + 8 * j) * s, hy - (62 + 50 * cr + 10 * j) * s), (bx + side * (30 + 8 * j) * s, hy - (70 + 70 * cr) * s)], 3, False), 7 * s + 1, seed + 70 + 3 * side + j, dark)
    head = smooth([(x - 80 * s, hy + 72 * s), (x, hy + 96 * s), (x + 80 * s, hy + 72 * s), (x + 90 * s, hy), (x + 62 * s, hy - 64 * s), (x, hy - 78 * s), (x - 62 * s, hy - 64 * s), (x - 90 * s, hy)], 5)
    shape(c, head, grey, LW + 0.6, seed + 50)
    lid = {"smug": 0.48, "scared": 0.0, "proud": 0.3, "laugh": 0.4, "angry": 0.28}.get(expr, 0.18)
    look = {"scared": (0.3, -0.4), "smug": (0.5, 0.1)}.get(expr, (0.1, 0.1))
    for side in (-1, 1):
        eye(c, x + side * 42 * s, hy - 10 * s, 27 * s, look, lid, side * 0.25 if expr in ("proud", "smug", "angry") else 0, bag=False, skin=grey, seed=seed + 54 + side, lw=LW, pupil=0.24 if expr == "scared" else 0.38)
        if expr != "scared":
            line(c, [(x + side * 14 * s, hy - 26 * s), (x + side * 72 * s, hy - 40 * s)], 7 * s + 1, seed + 58 + side, dark)
    k = _tk()
    gap = (6 + 34 * k) * s if k else 0
    by = hy + 12 * s
    bc = (0.22, 0.22, 0.24)
    if k:
        shape(c, smooth([(x - 24 * s, by + 14 * s), (x + 24 * s, by + 14 * s), (x + 18 * s, by + 30 * s + gap), (x - 18 * s, by + 30 * s + gap)], 4), (0.45, 0.12, 0.12), 2.4, seed + 60)
        shape(c, smooth([(x - 21 * s, by + 22 * s + gap), (x + 21 * s, by + 22 * s + gap), (x + 4 * s, by + 46 * s + gap), (x - 4 * s, by + 46 * s + gap)], 4), bc, LW, seed + 61)
    shape(c, smooth([(x - 32 * s, by + 8 * s), (x - 16 * s, by - 14 * s), (x + 16 * s, by - 14 * s), (x + 32 * s, by + 8 * s), (x + 18 * s, by + 26 * s), (x + 4 * s, by + (46 if k else 66) * s), (x - 8 * s, by + 30 * s), (x - 22 * s, by + 24 * s)], 5), bc, LW, seed + 62)
    if expr == "scared":
        C.sweat(c, x + 108 * s, hy - 40 * s, s, 3, seed + 64)


def _bird_leg(c, hx, hy, footx, yb, s, col, w, seed, lift=0.0):
    """Two-segment bird leg from the hip (hx, hy) to the foot (footx, yb - lift): the 'knee' (ankle) bends backwards."""
    fy = yb - lift
    kx, ky = (hx + footx) / 2 - 26 * s, (hy + fy) / 2
    line(c, [(hx, hy), (kx, ky), (footx, fy)], w + 3, seed, INK)
    line(c, [(hx, hy), (kx, ky), (footx, fy)], w, seed + 1, col)
    for a in (-0.25, 0.15, 0.55):
        line(c, [(footx, fy), (footx + 34 * s * math.cos(a), fy + 10 * s * math.sin(a) + 4 * s)], w * 0.7, seed + 2, col)


def _side_beak(c, hx, hy, s, L, col, seed, k, hook=0.0, h=1.0):
    """Side beak pointing right from (hx, hy): the lower half opens with k (0..1)."""
    ang = 0.42 * k
    lower = [(hx, hy + 2 * s), (hx + L * s, hy + 6 * s), (hx, hy + 14 * s * h)]
    ca, sa = math.cos(ang), math.sin(ang)
    lower = [(hx + (px - hx) * ca - (py - hy) * sa, hy + (px - hx) * sa + (py - hy) * ca) for px, py in lower]
    if k > 0.03:
        shape(c, [(hx, hy), (hx + L * 0.9 * s, hy + 2 * s), lower[1]], (0.55, 0.15, 0.18), 2, seed)
    shape(c, lower, col, LW, seed + 1)
    shape(c, smooth([(hx, hy - 14 * s * h), (hx + L * 0.7 * s, hy - 6 * s * h), (hx + L * s, hy + (2 + 10 * hook) * s), (hx, hy + 4 * s)], 3), col, LW, seed + 2)


def ratite(c, x, yb, s, expr, seed, t=0.0, walk=False, run=False, kick=0.0, kind="ema"):
    """Ema / greater rhea (qv15-qv16, 25/12/2026; side view, facing right): grey-brown fluffy body, long grey neck with the
    darker base, small head, flat grey beak, long grey legs with three toes (the rhea is 1.34-1.70 m tall, ADW).
    kind="avestruz": the ostrich (qv16), black body with white wing plumes, pinkish-grey bare neck and legs, two toes,
    taller (~2 m on average, Natural History Museum). walk/run step the legs; kick 0..1 swings the near leg forward and up.
    Beak opens with the voice (design_b.TALK). expr: calm, smug, proud, angry, scared, happy."""
    ost = kind == "avestruz"
    body_c = (0.18, 0.17, 0.17) if ost else (0.62, 0.58, 0.52)
    neck_c = (0.86, 0.72, 0.7) if ost else (0.7, 0.68, 0.64)
    leg_c = (0.85, 0.68, 0.66) if ost else (0.6, 0.6, 0.58)
    tall = 1.3 if ost else 1.0
    ph = t * (16 if run else 8)
    bob = (10 if run else 4) * abs(math.sin(ph)) * s if (walk or run) else 0
    Y = yb - bob
    hipy = Y - 300 * tall * s
    sw = (60 if run else 34) * s
    f1 = sw * math.sin(ph) if (walk or run) else 0
    _bird_leg(c, x - 10 * s, hipy, x - 20 * s - f1, yb, s, leg_c, 12 * s, seed)  # far leg
    body = smooth([(x - 150 * s, hipy - 40 * s), (x - 100 * s, hipy - 120 * s), (x + 40 * s, hipy - 140 * s), (x + 130 * s, hipy - 90 * s),
                   (x + 120 * s, hipy + 10 * s), (x - 20 * s, hipy + 40 * s), (x - 130 * s, hipy + 10 * s)], 6)
    shape(c, body, body_c, LW + 0.6, seed + 4)
    C.soft(c, body, (0.05, 0.04, 0.03), 0.18)
    for j in range(7):  # fluffy feather tips on the back / tail
        bx = x - 150 * s + j * 30 * s
        line(c, smooth([(bx, hipy - 60 * s - 10 * math.sin(j) * s), (bx - 16 * s, hipy - 20 * s), (bx - 8 * s, hipy + 10 * s)], 3, False), 3, seed + 5 + j,
             (0.98, 0.97, 0.94) if ost else (0.48, 0.44, 0.4))
    if ost:
        for j in range(4):
            shape(c, ell(x - 140 * s - 10 * j * s, hipy - 50 * s + 22 * j * s, 34 * s, 16 * s, 12), (0.98, 0.97, 0.94), 2.2, seed + 12 + j)
    # neck: from the chest up to the head
    nb = (x + 100 * s, hipy - 80 * s)
    nh = (x + 150 * s, hipy - 330 * tall * s)
    neck = smooth([(nb[0] - 34 * s, nb[1]), (nh[0] - 16 * s, nh[1] + 20 * s), (nh[0] + 16 * s, nh[1] + 20 * s), (nb[0] + 40 * s, nb[1] + 20 * s)], 4)
    shape(c, neck, neck_c, LW, seed + 20)
    if not ost:  # the rhea's darker neck base
        shape(c, smooth([(nb[0] - 34 * s, nb[1]), (nb[0] - 20 * s, nb[1] - 70 * s), (nb[0] + 30 * s, nb[1] - 60 * s), (nb[0] + 40 * s, nb[1] + 20 * s)], 3), (0.25, 0.24, 0.24), 2.4, seed + 21)
    hx, hy = nh
    shape(c, ell(hx + 6 * s, hy, 40 * s, 32 * s, 18), neck_c, LW, seed + 22)
    k = _tk()
    _side_beak(c, hx + 36 * s, hy + 6 * s, s, 48, (0.45, 0.42, 0.4) if ost else (0.5, 0.48, 0.46), seed + 23, k, h=0.9)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "angry": 0.3, "happy": 0.2}.get(expr, 0.0)
    eye(c, hx + 10 * s, hy - 8 * s, (19 if ost else 16) * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0,
        bag=False, skin=neck_c, seed=seed + 24, lw=LW, pupil=0.42)
    if ost:  # long lashes
        for j in range(3):
            line(c, [(hx + (2 + 8 * j) * s, hy - 26 * s), (hx + (6 + 10 * j) * s, hy - 36 * s)], 2.2, seed + 25 + j)
    if expr == "angry":
        line(c, [(hx - 8 * s, hy - 30 * s), (hx + 30 * s, hy - 20 * s)], 5 * s + 1, seed + 28)
    if expr == "scared":
        C.sweat(c, hx + 30 * s, hy - 50 * s, s, 2, seed + 29)
    # near leg (the kicking one)
    kk = max(0.0, min(1.0, kick))
    fx = x + 10 * s + f1 + 190 * s * kk
    _bird_leg(c, x + 20 * s, hipy, fx, yb, s, leg_c, 14 * s, seed + 30, lift=200 * s * kk)
    if kk > 0.6:
        for j in range(3):
            line(c, [(fx + 40 * s, yb - 200 * s * kk + (j - 1) * 24 * s), (fx + 80 * s, yb - 200 * s * kk + (j - 1) * 34 * s)], 4, seed + 34 + j, (0.6, 0.14, 0.12))


def seriema(c, x, yb, s, expr, seed, t=0.0, walk=False, run=False, slam=0.0, call=0.0, prey=False):
    """Seriema / red-legged seriema (qv15, 25/12/2026; side view, facing right): grey-brown streaky body, long tail, long RED
    legs, short red beak, the tuft crest standing on the forehead, pale-blue skin around the eye. slam 0..1: the head swings
    down and the beak hits the ground (it slams prey on hard ground to kill it, Peregrine Fund); prey=True puts a little
    snake in its beak. call 0..1: head thrown back, beak wide open (its loud yelping call). Beak opens with the voice.
    expr: calm, smug, proud, angry, scared, happy."""
    body_c, red, dk = (0.66, 0.6, 0.5), (0.85, 0.2, 0.16), (0.42, 0.36, 0.28)
    ph = t * (16 if run else 8)
    bob = (8 if run else 3) * abs(math.sin(ph)) * s if (walk or run) else 0
    Y = yb - bob
    hipy = Y - 200 * s
    sw = (50 if run else 28) * s
    f1 = sw * math.sin(ph) if (walk or run) else 0
    _bird_leg(c, x - 4 * s, hipy, x - 10 * s - f1, yb, s, red, 9 * s, seed)
    shape(c, smooth([(x - 90 * s, hipy - 70 * s), (x - 250 * s, hipy - 40 * s), (x - 250 * s, hipy - 10 * s), (x - 80 * s, hipy - 20 * s)], 3), dk, LW, seed + 3)  # tail
    for j in range(3):
        line(c, [(x - (120 + 40 * j) * s, hipy - 52 * s), (x - (128 + 40 * j) * s, hipy - 22 * s)], 3, seed + 60 + j, (0.98, 0.95, 0.85))
    body = smooth([(x - 100 * s, hipy - 50 * s), (x - 50 * s, hipy - 110 * s), (x + 50 * s, hipy - 110 * s), (x + 90 * s, hipy - 60 * s),
                   (x + 60 * s, hipy + 10 * s), (x - 60 * s, hipy + 14 * s)], 6)
    shape(c, body, body_c, LW + 0.6, seed + 4)
    C.soft(c, body, (0.05, 0.04, 0.03), 0.15)
    for j in range(8):
        bx = x - 60 * s + j * 18 * s
        line(c, [(bx, hipy - 80 * s + 8 * math.sin(j) * s), (bx - 6 * s, hipy - 50 * s)], 2, seed + 5 + j, dk)
    sl = max(0.0, min(1.0, slam)); cl = max(0.0, min(1.0, call))
    nb = (x + 70 * s, hipy - 80 * s)
    hx = x + 130 * s + 80 * s * sl - 40 * s * cl
    hy = hipy - 210 * s + 380 * s * sl - 20 * s * cl
    shape(c, smooth([(nb[0] - 26 * s, nb[1]), (hx - 14 * s, hy + 10 * s), (hx + 14 * s, hy + 16 * s), (nb[0] + 30 * s, nb[1] + 14 * s)], 4), body_c, LW, seed + 20)
    shape(c, ell(hx, hy, 32 * s, 28 * s, 18), body_c, LW, seed + 22)
    for j in range(5):  # forehead tuft crest
        a = -2.2 + 0.18 * j - 0.6 * cl
        line(c, [(hx + 22 * s, hy - 18 * s), (hx + 22 * s + 52 * s * math.cos(a), hy - 18 * s + 52 * s * math.sin(a))], 3.4 * s + 1, seed + 30 + j, dk)
    shape(c, ell(hx + 6 * s, hy - 6 * s, 18 * s, 15 * s, 14), (0.66, 0.8, 0.9), 2, seed + 23)  # bare blue skin
    k = max(_tk(), 0.9 * cl)
    c.save(); c.translate(hx + 26 * s, hy + 4 * s); c.rotate(-0.6 * cl + 0.9 * sl); c.translate(-(hx + 26 * s), -(hy + 4 * s))
    _side_beak(c, hx + 26 * s, hy + 4 * s, s, 40, red, seed + 24, k, hook=0.5, h=0.9)
    if prey:  # a little snake hanging from the beak
        line(c, smooth([(hx + 56 * s, hy + 8 * s), (hx + 70 * s, hy + 40 * s), (hx + 50 * s, hy + 70 * s), (hx + 74 * s, hy + 100 * s)], 4, False), 9 * s + 1, seed + 26, (0.85, 0.3, 0.16))
    c.restore(); c.new_path()
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "angry": 0.3, "happy": 0.2}.get(expr, 0.0)
    eye(c, hx + 6 * s, hy - 6 * s, 13 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0,
        bag=False, skin=(0.66, 0.8, 0.9), seed=seed + 27, lw=LW, pupil=0.45)
    if expr == "scared":
        C.sweat(c, hx + 30 * s, hy - 50 * s, s, 2, seed + 28)
    if cl > 0.4:  # sound arcs of the call
        for j in range(3):
            c.new_path(); c.set_source_rgba(0.6, 0.14, 0.12, 0.8); c.set_line_width(5)
            c.arc(hx + 60 * s, hy - 30 * s, (40 + 30 * j + 20 * ((t * 3) % 1)) * s, -1.6, -0.2); c.stroke()
    _bird_leg(c, x + 10 * s, hipy, x + 4 * s + f1, yb, s, red, 10 * s, seed + 40)


def python_af(c, x, yb, s, expr, seed, **kw):
    """Píton-africana / African rock python (qv16, 25/12/2026): the boid body of anaconda() with a tan coat and dark brown
    blotches, so it never reads as the sucuri (Python sebae: 3-5 m, 44-55 kg on average, ADW)."""
    return anaconda(c, x, yb, s, expr, seed, pal=((0.72, 0.6, 0.4), (0.95, 0.9, 0.76), (0.36, 0.24, 0.14)), **kw)


def reticulada(c, x, yb, s, expr, seed, **kw):
    """Píton-reticulada (qv25, 30/12/2026): the boid body of anaconda() in golden yellow with black spots, slimmer
    (thick 0.8 by default), so it never reads as the olive sucuri nor the tan píton-africana. Python reticulatus: the
    longest snake, regularly over 6.25 m (Natural History Museum, London)."""
    kw.setdefault("thick", 0.8)
    return anaconda(c, x, yb, s, expr, seed, pal=((0.88, 0.7, 0.26), (0.98, 0.93, 0.74), (0.12, 0.1, 0.07)), **kw)


# ---------- qv17-qv18 (26/12/2026): jubarte (humpback), foca-de-weddell, capivara ----------
def humpback(c, x, yb, s, expr, seed, t=0.0, flipper=0.0):
    """Baleia-jubarte / humpback whale (qv17, 26/12/2026; side view facing right, yb = belly line): dark slate back, the
    knobby head (tubercles), white throat pleats, the VERY long white pectoral flipper that gives the name Megaptera
    ("big wing", NOAA), a small dorsal hump, wide flukes with a white underside; big cartoon eye with a visible pupil near
    the mouth corner. flipper 0..1 raises the flipper (the slap/shield used in the episode). The lower jaw drops with the
    voice (design_b.TALK)."""
    top, wht, dk = (0.2, 0.22, 0.28), (0.96, 0.96, 0.94), (0.12, 0.13, 0.17)
    w = 18 * math.sin(t * 2.4)
    shape(c, smooth([(x - 420 * s, yb - 110 * s), (x - 520 * s, yb - (200 + w) * s), (x - 575 * s, yb - (185 + w) * s), (x - 500 * s, yb - 110 * s),
                     (x - 575 * s, yb - (35 - w) * s), (x - 520 * s, yb - (20 - w) * s)], 3), top, LW, seed)
    shape(c, smooth([(x - 555 * s, yb - (178 + w) * s), (x - 505 * s, yb - 120 * s), (x - 525 * s, yb - (190 + w) * s)], 3), wht, 1.6, seed + 1)
    body = smooth([(x - 440 * s, yb - 105 * s), (x - 300 * s, yb - 150 * s), (x - 120 * s, yb - 190 * s), (x + 80 * s, yb - 200 * s),
                   (x + 260 * s, yb - 175 * s), (x + 370 * s, yb - 120 * s), (x + 360 * s, yb - 80 * s), (x + 220 * s, yb - 20 * s),
                   (x + 20 * s, yb - 5 * s), (x - 220 * s, yb - 35 * s), (x - 390 * s, yb - 75 * s)], 6)
    shape(c, body, top, LW + 0.6, seed + 2)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x + 360 * s, yb - 85 * s), (x + 200 * s, yb - 55 * s), (x - 40 * s, yb - 45 * s), (x - 260 * s, yb - 40 * s), (x - 260 * s, yb + 5 * s), (x + 380 * s, yb + 5 * s)], 4), wht, 2, seed + 3)
    for k in range(7):  # throat pleats
        py = yb - 40 * s + k * 6 * s
        line(c, [(x - 60 * s + k * 10 * s, py), (x + 290 * s - k * 22 * s, py - 20 * s + k * 4 * s)], 1.8, seed + 4 + k, (0.55, 0.57, 0.62))
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 2, closed=True)
    for k in range(7):  # knobs on the head
        shape(c, ell(x + 220 * s + k * 20 * s, yb - 168 * s + k * 9 * s, 7 * s, 6 * s, 10), dk, 1.4, seed + 12 + k)
    shape(c, smooth([(x - 230 * s, yb - 168 * s), (x - 205 * s, yb - 200 * s), (x - 175 * s, yb - 178 * s)], 3), top, 2.4, seed + 20)  # hump
    # the long white flipper: from under the eye, swinging up with "flipper"
    fa = 1.95 + 2.3 * max(0.0, min(1.0, flipper))
    L = 300 * s
    bx, by = x + 70 * s, yb - 40 * s
    tipx, tipy = bx + L * math.cos(fa), by + L * math.sin(fa)
    nx, ny = -math.sin(fa), math.cos(fa)
    fl = smooth([(bx - 30 * nx * s, by - 30 * ny * s), (tipx - 18 * nx * s, tipy - 18 * ny * s), (tipx + 10 * nx * s, tipy + 10 * ny * s), (bx + 34 * nx * s, by + 34 * ny * s)], 4)
    shape(c, fl, wht, LW, seed + 21)
    for k in range(4):  # knobs on the flipper's front edge
        u = 0.25 + 0.18 * k
        shape(c, ell(bx + (tipx - bx) * u - 30 * nx * s * (1 - u), by + (tipy - by) * u - 30 * ny * s * (1 - u), 6 * s, 6 * s, 8), (0.8, 0.8, 0.8), 1.2, seed + 22 + k)
    # mouth: long curved line; the lower jaw drops with the voice
    k = _tk()
    mx0, my0, mx1, my1 = x + 230 * s, yb - 78 * s, x + 362 * s, yb - 100 * s
    if k > 0.05:
        gap = (10 + 46 * k) * s
        shape(c, smooth([(mx1, my1), (mx0, my0), (mx0 + 30 * s, my0 + gap * 0.6), (mx1 - 18 * s, my1 + gap)], 4), (0.5, 0.16, 0.2), LW, seed + 30)
        for j in range(6):  # baleen plates (no teeth)
            u = (j + 0.5) / 6
            px = mx1 + (mx0 - mx1) * u
            line(c, [(px, my1 + (my0 - my1) * u + 2 * s), (px - 4 * s, my1 + (my0 - my1) * u + 16 * s)], 2, seed + 31 + j, (0.85, 0.8, 0.6))
    else:
        line(c, smooth([(mx1, my1), ((mx0 + mx1) / 2, my1 + 12 * s), (mx0, my0)], 3, False), LW + 0.6, seed + 30)
    lid = {"smug": 0.42, "scared": 0.0, "proud": 0.3, "calm": 0.35, "happy": 0.2}.get(expr, 0.1)
    shape(c, ell(x + 215 * s, yb - 118 * s, 34 * s, 34 * s, 18), (1, 1, 0.98), 2.4, seed + 40)
    eye(c, x + 215 * s, yb - 118 * s, 29 * s, (0.5, 0.1) if expr != "scared" else (-0.3, -0.4), lid, -0.2 if expr == "smug" else 0, bag=False, skin=top, seed=seed + 41, lw=LW, pupil=0.42)
    if expr == "angry":
        line(c, [(x + 180 * s, yb - 166 * s), (x + 250 * s, yb - 150 * s)], 6 * s + 1, seed + 42)
    if expr == "scared":
        C.sweat(c, x + 300 * s, yb - 230 * s, s, 3, seed + 43)


def seal(c, x, yb, s, expr, seed, t=0.0):
    """Foca-de-weddell / Weddell seal (qv17; side view facing right, lying on the ice, yb = ground): plump grey body with
    silver-white blotches, small round head with no ear flaps, big dark eyes, whiskers, front flipper, rear flippers. Mouth
    opens with the voice (design_b.TALK). expr: calm, happy, scared, smug, proud."""
    col, lt, dk = (0.4, 0.43, 0.5), (0.78, 0.8, 0.85), (0.24, 0.26, 0.32)
    br = 4 * math.sin(t * 3) * s
    shape(c, smooth([(x - 150 * s, yb - 40 * s), (x - 230 * s, yb - 70 * s), (x - 250 * s, yb - 40 * s), (x - 235 * s, yb - 8 * s), (x - 160 * s, yb - 14 * s)], 3), dk, LW, seed)
    body = smooth([(x - 170 * s, yb - 20 * s), (x - 140 * s, yb - 85 * s - br), (x - 20 * s, yb - 120 * s - br), (x + 90 * s, yb - 110 * s - br),
                   (x + 140 * s, yb - 70 * s), (x + 120 * s, yb - 5 * s), (x - 120 * s, yb - 2 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 1)
    rr = random.Random(seed)
    for j in range(9):
        shape(c, ell(x - 120 * s + rr.uniform(0, 210) * s, yb - rr.uniform(30, 95) * s, rr.uniform(8, 16) * s, rr.uniform(5, 10) * s, 10), lt, 1.2, seed + 2 + j)
    hx, hy = x + 140 * s, yb - 120 * s
    shape(c, smooth([(hx - 60 * s, hy + 10 * s), (hx - 40 * s, hy - 45 * s), (hx + 30 * s, hy - 50 * s), (hx + 75 * s, hy - 10 * s), (hx + 70 * s, hy + 30 * s), (hx - 20 * s, hy + 50 * s)], 5), col, LW + 0.4, seed + 15)
    shape(c, ell(hx + 70 * s, hy + 2 * s, 11 * s, 9 * s, 12), (0.1, 0.1, 0.12), 2, seed + 16)
    k = _tk()
    if k > 0.05:
        gap = (6 + 24 * k) * s
        shape(c, smooth([(hx + 20 * s, hy + 22 * s), (hx + 66 * s, hy + 18 * s), (hx + 56 * s, hy + 22 * s + gap), (hx + 26 * s, hy + 24 * s + gap * 0.6)], 3), (0.55, 0.16, 0.2), 2, seed + 17)
    else:
        line(c, smooth([(hx + 22 * s, hy + 22 * s), (hx + 44 * s, hy + 28 * s), (hx + 66 * s, hy + 20 * s)], 3, False), 2.4, seed + 17)
    for j in range(3):
        line(c, [(hx + 62 * s, hy + 10 * s + j * 5 * s), (hx + 112 * s, hy - 2 * s + j * 12 * s)], 1.5, seed + 18 + j)
    lid = {"smug": 0.45, "calm": 0.3, "proud": 0.35, "happy": 0.2}.get(expr, 0.0)
    shape(c, ell(hx + 20 * s, hy - 14 * s, 20 * s, 20 * s, 16), (1, 1, 0.98), 2, seed + 21)
    eye(c, hx + 20 * s, hy - 14 * s, 17 * s, (0.5, 0.0) if expr != "scared" else (-0.4, -0.3), lid, 0, bag=False, skin=col, seed=seed + 22, lw=LW, pupil=0.55)
    shape(c, smooth([(x + 40 * s, yb - 40 * s), (x + 10 * s, yb + 4 * s), (x + 60 * s, yb + 2 * s)], 3), dk, LW, seed + 25)
    if expr == "scared":
        C.sweat(c, hx + 30 * s, hy - 70 * s, s, 3, seed + 26)


def capybara(c, x, yb, s, expr, seed, t=0.0, walk=False, swim=False):
    """Capivara / capybara (qv18, 26/12/2026; side view facing right): barrel body with coarse reddish-brown fur, no tail,
    the big blunt square head, small round ears, eyes AND nostrils high on the head (so only the top of the head shows when
    it swims, San Diego Zoo), slightly webbed feet, the orange incisors when it talks. swim: only the top of the head and
    back above the waterline yb (the caller draws water in front). Mouth opens with the voice (design_b.TALK).
    expr: calm, smug, proud, happy, scared, angry."""
    col, dk, nose = (0.58, 0.4, 0.26), (0.36, 0.24, 0.15), (0.2, 0.13, 0.1)
    ph = t * 9
    Y = yb + (4 * math.sin(t * 2.5) * s if swim else (4 * abs(math.sin(ph)) * s if walk else 0))
    if swim:
        Y = yb + 95 * s + 4 * math.sin(t * 2.5) * s  # sinks: the head top stays above yb
    if not swim:
        for lx, ph0 in ((-90, math.pi), (60, 0)):
            f = 14 * math.sin(ph + ph0) * s if walk else 0
            shape(c, [(x + (lx - 14) * s, Y - 50 * s), (x + (lx + 14) * s, Y - 50 * s), (x + (lx + 14) * s + f, yb), (x + (lx - 14) * s + f, yb)], dk, LW, seed + 1 + lx)
    body = smooth([(x - 150 * s, Y - 60 * s), (x - 140 * s, Y - 140 * s), (x - 40 * s, Y - 175 * s), (x + 80 * s, Y - 165 * s),
                   (x + 130 * s, Y - 120 * s), (x + 120 * s, Y - 45 * s), (x - 20 * s, Y - 35 * s), (x - 130 * s, Y - 40 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 3)
    C.soft(c, body, (0.05, 0.03, 0.02), 0.15)
    for j in range(10):
        px, py = x - 120 * s + j * 24 * s, Y - 150 * s + 10 * s * math.sin(j * 1.3)
        line(c, [(px, py), (px + 10 * s, py + 12 * s)], 1.6, seed + 4 + j, (0.44, 0.3, 0.18))
    if not swim:
        for lx, ph0 in ((-60, 0), (90, math.pi)):
            f = 14 * math.sin(ph + ph0) * s if walk else 0
            fx = x + lx * s + f
            shape(c, [(x + (lx - 16) * s, Y - 50 * s), (x + (lx + 16) * s, Y - 50 * s), (fx + 16 * s, yb - 6 * s), (fx - 16 * s, yb - 6 * s)], col, LW, seed + 20 + lx)
            shape(c, smooth([(fx - 20 * s, yb - 8 * s), (fx + 26 * s, yb - 8 * s), (fx + 30 * s, yb), (fx - 20 * s, yb)], 3), dk, 1.6, seed + 21 + lx)
    hx, hy = x + 150 * s, Y - 140 * s
    head = smooth([(hx - 60 * s, hy - 20 * s), (hx - 40 * s, hy - 55 * s), (hx + 60 * s, hy - 58 * s), (hx + 120 * s, hy - 40 * s), (hx + 130 * s, hy + 20 * s),
                   (hx + 110 * s, hy + 50 * s), (hx + 20 * s, hy + 55 * s), (hx - 50 * s, hy + 40 * s)], 6)
    shape(c, head, col, LW + 0.4, seed + 30)
    shape(c, ell(hx - 30 * s, hy - 58 * s, 16 * s, 13 * s, 12), dk, LW, seed + 31)  # small round ear on top
    shape(c, ell(hx + 116 * s, hy - 22 * s, 12 * s, 8 * s, 12, rot=-0.4), nose, 2, seed + 32)  # high nostril
    k = _tk()
    if k > 0.05:
        gap = (6 + 26 * k) * s
        shape(c, smooth([(hx + 60 * s, hy + 28 * s), (hx + 120 * s, hy + 26 * s), (hx + 110 * s, hy + 30 * s + gap), (hx + 66 * s, hy + 32 * s + gap * 0.6)], 3), (0.5, 0.15, 0.16), 2, seed + 33)
        shape(c, [(hx + 104 * s, hy + 26 * s), (hx + 120 * s, hy + 26 * s), (hx + 118 * s, hy + 42 * s), (hx + 106 * s, hy + 42 * s)], (0.96, 0.66, 0.3), 1.4, seed + 34)
    else:
        line(c, smooth([(hx + 70 * s, hy + 30 * s), (hx + 100 * s, hy + 36 * s), (hx + 124 * s, hy + 26 * s)], 3, False), 2.4, seed + 33)
        shape(c, [(hx + 108 * s, hy + 28 * s), (hx + 120 * s, hy + 26 * s), (hx + 119 * s, hy + 36 * s), (hx + 109 * s, hy + 37 * s)], (0.96, 0.66, 0.3), 1.2, seed + 34)
    lid = {"smug": 0.5, "calm": 0.45, "proud": 0.4, "happy": 0.3, "angry": 0.25}.get(expr, 0.0)
    eye(c, hx + 40 * s, hy - 30 * s, 15 * s, (0.6, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0,
        bag=False, skin=col, seed=seed + 35, lw=LW, pupil=0.45)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 80 * s, s, 2, seed + 36)


def sheet15(out):
    """qv17-qv18 (26/12/2026): jubarte, foca-de-weddell, capivara."""
    W, H = 2400, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — jubarte + foca (qv17), capivara (qv18)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw, tk) in enumerate((("calm", {}, None), ("proud", {"flipper": 1.0}, 0.9))):
        B.TALK = tk
        humpback(c, 700 + k * 1100, 480, 0.85, e, 1 + 10 * k, **kw)
        B.TALK = None
        label(c, f"jubarte {e} {kw} talk={tk}", 700 + k * 1100, 520, 20)
    items = [(seal, "calm", {}, None), (seal, "scared", {}, 0.8), (capybara, "calm", {}, None), (capybara, "smug", {"walk": True, "t": 0.3}, 0.9),
             (capybara, "proud", {"swim": True}, 0.7), (capybara, "scared", {}, None)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 220 + k * 380, 1100
        B.TALK = tk
        fn(c, px, py, 0.8, e, 50 + 10 * k, **kw)
        B.TALK = None
        if kw.get("swim"):
            c.set_source_rgba(0.2, 0.45, 0.6, 0.85); c.rectangle(px - 180, py, 360, 120); c.fill()
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 150, 16)
    surf.write_to_png(out)


# ---------- qv19-qv20 (27/12/2026): bodião-limpador, garoupa, tubarão-raposa (shark kind), cobras-corais ----------
def thresher(c, x, yb, s, expr, seed, **kw):
    """Tubarão-raposa (qv19): the shark rig with the long thresher tail."""
    return shark(c, x, yb, s, expr, seed, kind="thresher", **kw)


def cleaner(c, x, yb, s, expr, seed, t=0.0, swim=True):
    """Bodião-limpador / bluestreak cleaner wrasse (qv19, 27/12/2026; side view facing right, yb = belly line): slim
    torpedo body, pale yellow-white front fading to electric blue behind, the thick BLACK stripe from the snout to the tail
    that widens backwards (the 'uniform' clients recognise), small pointed snout, big cartoon eye with a visible pupil.
    Drawn big on purpose (real fish: ~10 cm, up to ~14 cm). Mouth opens with the voice (design_b.TALK)."""
    wig = 10 * math.sin(t * 9) * s if swim else 0
    pale, blue, blk = (0.98, 0.95, 0.78), (0.25, 0.55, 0.95), (0.08, 0.08, 0.1)
    shape(c, smooth([(x - 150 * s, yb - 60 * s), (x - 215 * s, yb - 105 * s + wig), (x - 205 * s, yb - 60 * s), (x - 215 * s, yb - 15 * s + wig)], 3), blue, LW, seed)
    shape(c, smooth([(x - 90 * s, yb - 95 * s), (x - 20 * s, yb - 122 * s), (x + 60 * s, yb - 108 * s), (x - 60 * s, yb - 98 * s)], 3), blue, 2.2, seed + 1)  # dorsal
    body = smooth([(x - 160 * s, yb - 60 * s), (x - 90 * s, yb - 100 * s), (x + 40 * s, yb - 110 * s), (x + 130 * s, yb - 80 * s), (x + 165 * s, yb - 58 * s),
                   (x + 130 * s, yb - 35 * s), (x + 30 * s, yb - 12 * s), (x - 90 * s, yb - 22 * s)], 6)
    shape(c, body, pale, LW + 0.4, seed + 2)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, [(x - 200 * s, yb - 130 * s), (x - 10 * s, yb - 130 * s), (x - 60 * s, yb), (x - 200 * s, yb)], blue, 0.1, seed + 3)
    shape(c, [(x + 165 * s, yb - 64 * s), (x + 40 * s, yb - 72 * s), (x - 170 * s, yb - 82 * s), (x - 170 * s, yb - 40 * s), (x + 40 * s, yb - 52 * s), (x + 165 * s, yb - 56 * s)], blk, 0.1, seed + 4)
    c.restore(); c.new_path()
    line(c, body, LW + 0.4, seed + 2, closed=True)
    shape(c, smooth([(x + 10 * s, yb - 40 * s), (x - 30 * s, yb - 5 * s + wig * 0.5), (x + 30 * s, yb - 30 * s)], 3), (0.75, 0.85, 1.0), 1.8, seed + 5)  # pectoral
    k = _tk()
    if k > 0.05:
        gap = (6 + 22 * k) * s
        shape(c, smooth([(x + 168 * s, yb - 60 * s), (x + 135 * s, yb - 56 * s), (x + 140 * s, yb - 56 * s + gap), (x + 165 * s, yb - 58 * s + gap * 0.8)], 3), (0.55, 0.16, 0.2), 2, seed + 6)
    else:
        line(c, [(x + 168 * s, yb - 58 * s), (x + 140 * s, yb - 54 * s)], 2.4, seed + 6)
    lid = {"smug": 0.42, "calm": 0.3, "proud": 0.32, "happy": 0.18}.get(expr, 0.0)
    shape(c, ell(x + 105 * s, yb - 80 * s, 24 * s, 24 * s, 16), (1, 1, 0.98), 2.2, seed + 7)
    eye(c, x + 105 * s, yb - 80 * s, 20 * s, (0.5, 0.0) if expr != "scared" else (-0.4, -0.3), lid, 0, bag=False, skin=pale, seed=seed + 8, lw=LW, pupil=0.48)
    if expr == "scared":
        C.sweat(c, x + 120 * s, yb - 140 * s, s, 2, seed + 9)


def grouper(c, x, yb, s, expr, seed, t=0.0, gape=None, pal=None, boom=0.0):
    """Garoupa / grouper (qv19; side view facing right, yb = belly line): heavy brown body with pale blotches, big rounded
    fins, the HUGE lower-jawed mouth that gapes open for the cleaner to swim in (gape 0..1; without it the jaw follows the
    voice), big cartoon eye with a visible pupil."""
    col, lt, dk = pal or ((0.55, 0.36, 0.22), (0.82, 0.66, 0.46), (0.36, 0.22, 0.13))
    w = 10 * math.sin(t * 2.5) * s
    if boom > 0:  # qv26: the swim bladder "drum" -- sound rings spreading from the belly (0..1 = ring phase)
        for j in range(3):
            q = (boom + j / 3) % 1
            c.new_path(); c.set_source_rgba(0.98, 0.95, 0.85, 0.75 * (1 - q)); c.set_line_width(8 * s + 2)
            c.arc(x, yb - 110 * s, (160 + 520 * q) * s, 0, 7); c.stroke()
    shape(c, smooth([(x - 260 * s, yb - 110 * s), (x - 360 * s, yb - 190 * s + w), (x - 370 * s, yb - 110 * s), (x - 360 * s, yb - 30 * s + w)], 3), dk, LW, seed)
    shape(c, smooth([(x - 220 * s, yb - 190 * s), (x - 60 * s, yb - 260 * s), (x + 120 * s, yb - 240 * s), (x - 100 * s, yb - 200 * s)], 4), dk, LW, seed + 1)
    body = smooth([(x - 270 * s, yb - 110 * s), (x - 200 * s, yb - 200 * s), (x + 20 * s, yb - 245 * s), (x + 200 * s, yb - 210 * s), (x + 290 * s, yb - 140 * s),
                   (x + 290 * s, yb - 80 * s), (x + 180 * s, yb - 15 * s), (x - 60 * s, yb - 5 * s), (x - 230 * s, yb - 50 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 2)
    rr = random.Random(seed)
    for j in range(14):
        shape(c, ell(x - 200 * s + rr.uniform(0, 380) * s, yb - rr.uniform(40, 200) * s, rr.uniform(9, 18) * s, rr.uniform(7, 13) * s, 10), lt, 1.2, seed + 3 + j)
    shape(c, smooth([(x + 40 * s, yb - 90 * s), (x - 30 * s, yb - 20 * s + w), (x + 70 * s, yb - 60 * s)], 3), dk, LW, seed + 20)  # pectoral
    k = _tk() if gape is None else max(_tk(), gape)
    mx, my = x + 290 * s, yb - 110 * s
    if k > 0.05:
        gap = (20 + 140 * k) * s
        shape(c, smooth([(mx + 10 * s, my - 30 * s), (mx - 90 * s, my - 10 * s), (mx - 80 * s, my + gap * 0.5), (mx + 20 * s, my + gap)], 4), (0.45, 0.12, 0.16), LW, seed + 21)
        shape(c, smooth([(mx - 70 * s, my + gap * 0.35), (mx - 20 * s, my + gap * 0.2), (mx, my + gap * 0.6)], 3), (0.25, 0.06, 0.08), 0.1, seed + 22)  # throat
        line(c, smooth([(mx + 20 * s, my + gap), (mx - 10 * s, my + gap + 20 * s), (mx - 120 * s, my + gap * 0.5 + 10 * s)], 3, False), LW + 1, seed + 23, dk)  # lower lip
    else:
        line(c, smooth([(mx + 12 * s, my - 20 * s), (mx - 40 * s, my + 2 * s), (mx - 100 * s, my - 6 * s)], 3, False), LW + 1, seed + 21)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.32, "happy": 0.2}.get(expr, 0.1)
    shape(c, ell(x + 200 * s, yb - 170 * s, 30 * s, 30 * s, 16), (1, 1, 0.98), 2.4, seed + 24)
    eye(c, x + 200 * s, yb - 170 * s, 26 * s, (0.5, 0.1) if expr != "scared" else (-0.3, -0.4), lid, 0, bag=False, skin=col, seed=seed + 25, lw=LW, pupil=0.45)
    if expr == "scared":
        C.sweat(c, x + 250 * s, yb - 260 * s, s, 3, seed + 26)


def mero(c, x, yb, s, expr, seed, **kw):
    """Mero / Atlantic goliath grouper (qv26, 30/12/2026): the grouper rig in olive-yellow with dark blotchy bars (Epinephelus
    itajara: up to ~2.5 m and ~363 kg, Florida Museum). boom 0..1 draws the swim-bladder sound rings."""
    return grouper(c, x, yb, s, expr, seed, pal=((0.56, 0.5, 0.3), (0.74, 0.68, 0.44), (0.3, 0.27, 0.16)), **kw)


def reefshark(c, x, yb, s, expr, seed, **kw):
    """Tubarão de recife (qv27): the shark rig in grey-brown with a white dorsal tip; gape 0..1 opens the bite."""
    return shark(c, x, yb, s, expr, seed, kind="reef", **kw)


def sole(c, x, yb, s, expr, seed, t=0.0, ooze=0.0, wave=1.0):
    """Linguado-de-moisés / Moses sole (qv27, 31/12/2026; Pardachirus marmoratus, up to 26 cm, FishBase): a flat oval
    fish lying on the sand (yb = sand line), seen a little from above so the body shows; brown with cream marbling, a
    continuous fringe fin all around, BOTH eyes on the same (upper) side near the head, small mouth at the front tip that
    opens with the voice. ooze 0..1: the milky, bitter defence liquid leaving the fin bases as white clouds (FishBase)."""
    col, lt, dk, fin = (0.56, 0.44, 0.3), (0.93, 0.87, 0.7), (0.36, 0.27, 0.17), (0.72, 0.6, 0.44)
    cy = yb - 58 * s
    if ooze > 0:  # milky cloud BEHIND the fish so the fish stays readable
        rr = random.Random(seed + 40)
        for j in range(16):
            a = rr.uniform(0, 6.28)
            d = (60 + 260 * ooze * rr.uniform(0.5, 1.0)) * s
            r_ = (26 + 46 * ooze * rr.uniform(0.4, 1.0)) * s
            px, py = x + math.cos(a) * (200 * s + d), cy + math.sin(a) * (60 * s + d * 0.55)
            c.new_path(); c.set_source_rgba(0.99, 0.98, 0.94, 0.55 * (1.15 - ooze * 0.6)); c.arc(px, py, r_, 0, 7); c.fill()
    w = 8 * s * math.sin(t * 6) * wave
    ring = []  # the fringe fin: a scalloped ring around the body
    for k in range(48):
        a = k * 2 * math.pi / 48
        r_ = 1.0 + (0.07 if k % 2 else 0.0)
        ring.append((x + (232 * r_) * s * math.cos(a), cy + (88 * r_) * s * math.sin(a) + w * math.sin(a * 3 + t * 6)))
    shape(c, smooth(ring, 3), fin, LW, seed)
    for k in range(0, 48, 2):
        a = k * 2 * math.pi / 48
        if math.cos(a) > 0.93:
            continue
        line(c, [(x + 198 * s * math.cos(a), cy + 66 * s * math.sin(a)), (x + 236 * s * math.cos(a), cy + 90 * s * math.sin(a))], 1.6, seed + 1 + k, dk)
    body = ell(x, cy, 200 * s, 66 * s, 30)
    shape(c, body, col, LW + 0.4, seed + 2)
    rr = random.Random(seed)
    for j in range(16):
        shape(c, ell(x - 160 * s + rr.uniform(0, 300) * s, cy + rr.uniform(-44, 44) * s, rr.uniform(10, 20) * s, rr.uniform(6, 11) * s, 10, rr.uniform(0, 3)), lt, 1.0, seed + 3 + j)
    for j in range(8):
        c.new_path(); c.set_source_rgb(*dk); c.arc(x - 150 * s + rr.uniform(0, 290) * s, cy + rr.uniform(-40, 40) * s, rr.uniform(3, 6) * s, 0, 7); c.fill()
    k = _tk()
    mx, my = x + 202 * s, cy + 8 * s
    if k > 0.05:
        gap = (5 + 20 * k) * s
        shape(c, ell(mx - 8 * s, my, 14 * s, gap, 12), (0.55, 0.16, 0.2), 2, seed + 30)
    else:
        line(c, smooth([(mx, my - 2 * s), (mx - 14 * s, my + 6 * s), (mx - 26 * s, my + 2 * s)], 3, False), 2.6, seed + 30)
    lid = {"smug": 0.45, "calm": 0.32, "proud": 0.3, "happy": 0.18}.get(expr, 0.05)
    look = (0.5, 0.0) if expr != "scared" else (-0.4, -0.3)
    for (ex_, ey_, r_) in ((x + 138 * s, cy - 34 * s, 23), (x + 168 * s, cy - 6 * s, 20)):  # both eyes on the SAME side
        shape(c, ell(ex_, ey_, r_ * s, r_ * s, 14), (1, 1, 0.98), 2.2, seed + 31)
        eye(c, ex_, ey_, (r_ - 4) * s, look, lid, -0.2 if expr == "smug" else 0, bag=False, skin=col, seed=seed + 32, lw=LW, pupil=0.5)
    if expr == "scared":
        C.sweat(c, x + 170 * s, cy - 90 * s, s, 2, seed + 34)


CORAL_RINGS = {"verdadeira": [(0.86, 0.14, 0.12)] * 3 + [(0.08, 0.08, 0.1), (0.97, 0.95, 0.85), (0.08, 0.08, 0.1), (0.97, 0.95, 0.85), (0.08, 0.08, 0.1)],
               "falsa": [(0.86, 0.14, 0.12)] * 3 + [(0.08, 0.08, 0.1), (0.97, 0.93, 0.7), (0.08, 0.08, 0.1), (0.97, 0.93, 0.7), (0.08, 0.08, 0.1)] + [(0.86, 0.14, 0.12)]}


def coral(c, x, yb, s, expr, seed, t=0.0, kind="verdadeira", rise=1.0, flick=0.0, flip_dir=False):
    """Cobra-coral (qv20, 27/12/2026; side view, head to the right): an S-curve on the ground with the head raised (rise
    0..1), red / black / white rings around the body. kind "verdadeira" (red + black-white-black triads, like Micrurus) or
    "falsa" (a look-alike with almost the same rings: on purpose, since you can't tell them apart by colour, Butantan via
    National Geographic Brasil). Small round head, small black eyes (with a white shine so the pupil reads), short tail.
    Mouth opens with the voice (design_b.TALK); flick 0..1 = forked tongue out."""
    w = 44 * s
    sway = 12 * s * math.sin(t * 2.2 + seed)
    top = yb - (60 + 170 * rise) * s
    hx, hy = x + 170 * s + sway, top
    pts = smooth([(x - 230 * s, yb - 20 * s), (x - 140 * s, yb - 50 * s), (x - 40 * s, yb - 10 * s), (x + 60 * s, yb - 40 * s), (x + 120 * s, yb - 80 * s),
                  (x + 130 * s, yb - (100 + 80 * rise) * s), (hx - 60 * s, hy + 20 * s)], 6, False)
    line(c, pts, w + 5, seed, INK)
    rings = CORAL_RINGS[kind]
    pts = smooth(pts, 3, False)  # denser path: narrow rings
    for j in range(len(pts) - 1):
        col = rings[(j // 2) % len(rings)]
        line(c, [pts[j], pts[j + 1]], w - 1, seed + 1 + j, col, amp=0.2)
    k = _tk()
    gap = 0.4 * k
    jaw = [(hx - 50 * s, hy + 6 * s), (hx + 20 * s, hy + 12 * s), (hx + 54 * s, hy + 6 * s)]
    if k:
        ca, sa = math.cos(gap), math.sin(gap)
        jaw = [(hx - 50 * s + (px - hx + 50 * s) * ca - (py - hy - 6 * s) * sa, hy + 6 * s + (px - hx + 50 * s) * sa + (py - hy - 6 * s) * ca) for px, py in jaw]
        shape(c, smooth([(hx - 50 * s, hy + 6 * s), (hx + 52 * s, hy + 6 * s), jaw[2], jaw[1]], 4), (0.6, 0.16, 0.18), 2.4, seed + 50)
    shape(c, smooth([jaw[0], jaw[1], jaw[2], (jaw[2][0] - 8 * s, jaw[2][1] + 12 * s), (jaw[0][0], jaw[0][1] + 18 * s)], 4), (0.08, 0.08, 0.1), LW, seed + 51)
    head = smooth([(hx - 56 * s, hy + 10 * s), (hx - 52 * s, hy - 26 * s), (hx - 10 * s, hy - 38 * s), (hx + 36 * s, hy - 30 * s), (hx + 60 * s, hy - 8 * s), (hx + 56 * s, hy + 8 * s)], 5)
    shape(c, head, (0.08, 0.08, 0.1), LW + 0.4, seed + 52)
    line(c, [(hx - 46 * s, hy - 20 * s), (hx - 44 * s, hy + 8 * s)], 8 * s, seed + 53, rings[4] if kind == "verdadeira" else rings[4])  # pale collar
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "sneaky": 0.45}.get(expr, 0.05)
    eye(c, hx + 16 * s, hy - 16 * s, 14 * s, (0.4, 0) if expr != "scared" else (0, -0.5), lid, 0.2 if expr in ("smug", "sneaky") else 0, bag=False, skin=(0.08, 0.08, 0.1), seed=seed + 54, lw=2.6, pupil=0.5)
    if not k:
        line(c, smooth([(hx - 20 * s, hy + 6 * s), (hx + 20 * s, hy + 10 * s), (hx + 50 * s, hy + (0 if expr in ("smug", "proud", "calm", "sneaky") else 8) * s)], 3, False), 2.4, seed + 57, (0.9, 0.85, 0.8))
    if flick > 0:
        tx = hx + 60 * s + 36 * flick * s
        line(c, [(hx + 56 * s, hy + 2 * s), (tx, hy + 4 * s)], 4, seed + 58, (0.85, 0.2, 0.25))
        line(c, [(tx, hy + 4 * s), (tx + 12 * s, hy - 6 * s)], 3, seed + 59, (0.85, 0.2, 0.25))
        line(c, [(tx, hy + 4 * s), (tx + 12 * s, hy + 14 * s)], 3, seed + 60, (0.85, 0.2, 0.25))
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 60 * s, s, 2, seed + 61)


def sheet16(out):
    """qv19-qv20 (27/12/2026): tubarão-raposa, bodião-limpador, garoupa, cobras-corais."""
    W, H = 2400, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — tubarão-raposa, bodião-limpador, garoupa (qv19), cobras-corais (qv20)", W / 2, 50, 30, (0.6, 0.14, 0.12))
    for k, (e, tk) in enumerate((("smug", None), ("calm", 0.9))):
        B.TALK = tk
        thresher(c, 900 + k * 1100, 480, 0.6, e, 1 + k)
        B.TALK = None
        label(c, f"tubarao-raposa {e} talk={tk}", 700 + k * 1100, 520, 20)
    items = [(cleaner, "happy", {}, None), (cleaner, "smug", {"t": 0.4}, 0.9), (grouper, "calm", {}, None), (grouper, "happy", {"gape": 1.0}, None),
             (coral, "sneaky", {"kind": "verdadeira", "flick": 1.0}, None), (coral, "smug", {"kind": "falsa"}, 0.9)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 220 + k * 390, 1100
        B.TALK = tk
        fn(c, px, py, 0.8 if fn is not grouper else 0.55, e, 50 + 10 * k, **kw)
        B.TALK = None
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 150, 15)
    surf.write_to_png(out)


def sheet14(out):
    """qv15-qv16 (25/12/2026): harpia, ema, avestruz, seriema, píton-africana."""
    W, H = 2400, 1600
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — harpia, ema, seriema (qv15) + avestruz, píton (qv16)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    items = [(harpy, "proud", {}, None), (harpy, "angry", {"wing": 1.0, "crest": 1.0}, 0.9), (ratite, "proud", {}, 0.8), (ratite, "angry", {"kick": 1.0}, None),
             (seriema, "calm", {}, 0.8), (seriema, "angry", {"slam": 1.0, "prey": True}, None), (seriema, "happy", {"call": 1.0, "t": 0.3}, None),
             (ratite, "smug", {"kind": "avestruz"}, 0.8), (ratite, "scared", {"run": True, "t": 0.2}, None), (python_af, "smug", {}, 0.8)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 260 + (k % 5) * 470, 720 + (k // 5) * 760
        B.TALK = tk
        fn(c, px, py, 0.8 if fn is not python_af else 0.5, e, 1 + 100 * k, **kw)
        B.TALK = None
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 50, 18)
    surf.write_to_png(out)


def sheet13(out):
    """Long video 24/12/2026: the new ariranha (giant otter) in its poses."""
    W, H = 2200, 1100
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — ariranha (vídeo longo 26/12)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw, tk) in enumerate((("calm", {}, None), ("angry", {"t": 0.1}, None), ("proud", {"walk": True, "t": 0.3}, 0.9),
                                     ("angry", {"stand": 1.0}, 0.8), ("scared", {"swim": True}, None), ("happy", {"swim": True, "splash": 1.0, "t": 0.4}, 0.7))):
        px, py = 380 + (k % 3) * 720, 420 + (k // 3) * 480
        B.TALK = tk
        otter(c, px, py, 1.0, e, 1 + 100 * k, **kw)
        B.TALK = None
        label(c, f"{e} {kw} talk={tk}", px, py + 36, 20)
    surf.write_to_png(out)


def sheet12(out):
    """qv13-qv14 (24/12/2026): queixada (new), Titanoboa (new palette on the boid body) next to today's sucuri."""
    W, H = 2200, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — queixada (qv13) + Titanoboa (qv14)", W / 2, 50, 32, (0.6, 0.14, 0.12))
    for k, (e, kw, tk) in enumerate((("calm", {}, None), ("angry", {"crest": 1.0}, None), ("proud", {"walk": True, "t": 0.3}, 0.9),
                                     ("angry", {"run": True, "t": 0.2, "crest": 1.0, "clack": 1.0}, None), ("scared", {}, 0.6), ("smug", {}, None))):
        px, py = 380 + (k % 3) * 720, 420 + (k // 3) * 420
        B.TALK = tk
        peccary(c, px, py, 0.9, e, 1 + 100 * k, **kw)
        B.TALK = None
        label(c, f"{e} {kw} talk={tk}", px, py + 36, 20)
    B.TALK = 0.8
    peccary(c, 1850, 1000, 0.6, "smug", 90, kind="javali")
    titanoboa(c, 500, 1420, 0.75, "smug", 50)
    B.TALK = None
    titanoboa(c, 1150, 1420, 0.6, "proud", 60, swim=True)
    anaconda(c, 1750, 1420, 0.5, "smug", 70)
    surf.write_to_png(out)


def manatee(c, x, yb, s, expr, seed, t=0.0, chew=0.0, plant=False, tilt=0.0):
    """Peixe-boi-da-amazônia / Amazonian manatee (qv22, 28/12/2026; side view facing right, swimming, (x, yb) = the belly
    line under the middle of the body): long grey spindle body, the white-pinkish patch on the belly (typical of the
    Amazonian species), round paddle tail, flippers WITHOUT nails (the only manatee without them, National Geographic
    Brasil), small eyes, the big bristly upper lip with whiskers and the nostrils on top of the snout (it rises to breathe
    air). chew 0..1: the lips working on a mouthful (plant=True: a tuft of capim hanging from the mouth). tilt: nose up
    (to breathe). Mouth opens with the voice (design_b.TALK). expr: calm, happy, smug, proud, scared, sleepy."""
    col, dk, belly = (0.5, 0.52, 0.55), (0.34, 0.36, 0.4), (0.95, 0.86, 0.84)
    c.save(); c.translate(x, yb); c.rotate(-tilt); c.translate(-x, -yb)
    Y = yb + 4 * math.sin(t * 2.2) * s
    sw = math.sin(t * 2.6)
    # paddle tail (round, wide) going up and down
    tx, ty = x - 250 * s, Y - 70 * s + 16 * sw * s
    tail = smooth([(x - 170 * s, Y - 95 * s), (tx - 20 * s, ty - 60 * s), (tx - 110 * s, ty - 55 * s), (tx - 140 * s, ty),
                   (tx - 110 * s, ty + 55 * s), (tx - 20 * s, ty + 60 * s), (x - 170 * s, Y - 45 * s)], 6)
    shape(c, tail, dk, LW, seed + 1)
    body = smooth([(x - 190 * s, Y - 70 * s), (x - 120 * s, Y - 150 * s), (x + 20 * s, Y - 175 * s), (x + 160 * s, Y - 160 * s),
                   (x + 235 * s, Y - 125 * s), (x + 250 * s, Y - 60 * s), (x + 200 * s, Y - 5 * s), (x + 40 * s, Y + 2 * s),
                   (x - 110 * s, Y - 15 * s), (x - 185 * s, Y - 45 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 2)
    C.soft(c, body, (0.05, 0.05, 0.08), 0.12)
    shape(c, smooth([(x - 60 * s, Y - 14 * s), (x + 10 * s, Y - 30 * s), (x + 110 * s, Y - 28 * s), (x + 150 * s, Y - 10 * s),
                     (x + 60 * s, Y - 2 * s)], 5), belly, 1.8, seed + 3)  # the pale belly patch
    for j in range(7):  # a few wrinkles
        px = x - 120 * s + j * 40 * s
        line(c, smooth([(px, Y - 140 * s + 6 * j * s % 20), (px + 8 * s, Y - 120 * s), (px + 4 * s, Y - 100 * s)], 3, False), 1.4, seed + 4 + j, dk)
    # flipper without nails, paddling
    fa = 0.5 * math.sin(t * 3.0)
    fx, fy = x + 140 * s, Y - 40 * s
    ca, sa = math.cos(0.9 + fa), math.sin(0.9 + fa)
    fl = [(fx + (u * ca - v * sa) * s, fy + (u * sa + v * ca) * s) for u, v in ((0, -18), (60, -22), (95, -6), (90, 14), (50, 20), (0, 18))]
    shape(c, smooth(fl, 4), dk, LW, seed + 10)
    # head and the big upper lip
    hx, hy = x + 240 * s, Y - 90 * s
    lip = smooth([(hx - 10 * s, hy - 40 * s), (hx + 50 * s, hy - 48 * s), (hx + 82 * s, hy - 20 * s), (hx + 84 * s, hy + 18 * s),
                  (hx + 50 * s, hy + 34 * s), (hx, hy + 30 * s)], 5)
    shape(c, lip, (0.56, 0.57, 0.6), LW, seed + 11)
    for k in range(9):  # whiskers / bristles on the lip
        a = -0.6 + k * 0.17
        bx, by = hx + 55 * s + 22 * s * math.cos(a), hy + 2 * s + 26 * s * math.sin(a)
        line(c, [(bx, by), (bx + 14 * s * math.cos(a), by + 14 * s * math.sin(a))], 1.6, seed + 12 + k)
    shape(c, ell(hx + 62 * s, hy - 40 * s, 7 * s, 4 * s, 10), INK, 1.2, seed + 22)  # nostrils on top
    shape(c, ell(hx + 78 * s, hy - 32 * s, 6 * s, 4 * s, 10), INK, 1.2, seed + 23)
    k = max(_tk(), 0.6 * chew * (0.5 + 0.5 * math.sin(t * 16)))
    my = hy + 30 * s
    if k > 0.05:
        gap = (4 + 24 * k) * s
        shape(c, smooth([(hx + 6 * s, my - 4 * s), (hx + 60 * s, my - 6 * s), (hx + 52 * s, my + gap), (hx + 12 * s, my + gap * 0.7)], 3), (0.5, 0.18, 0.2), 2, seed + 24)
        shape(c, smooth([(hx, my + gap * 0.6), (hx + 50 * s, my + gap * 0.9), (hx + 40 * s, my + gap + 14 * s), (hx + 4 * s, my + gap * 0.8 + 10 * s)], 3), (0.52, 0.53, 0.56), 2, seed + 25)
    else:
        line(c, smooth([(hx + 4 * s, my), (hx + 30 * s, my + 6 * s), (hx + 58 * s, my - 2 * s)], 3, False), 2.4, seed + 24)
    if plant:
        for j in range(5):
            gx = hx + 30 * s + j * 6 * s
            line(c, smooth([(gx, my), (gx + 6 * s, my + 40 * s), (gx - 4 * s + 10 * s * math.sin(t * 3 + j), my + 80 * s)], 3, False), 4, seed + 30 + j, (0.3, 0.6, 0.25))
    lid = {"calm": 0.4, "smug": 0.5, "proud": 0.35, "happy": 0.3, "sleepy": 0.6}.get(expr, 0.05)
    eye(c, hx - 10 * s, hy - 26 * s, 12 * s, (0.5, 0.0) if expr != "scared" else (-0.2, -0.3), lid, 0, bag=False, skin=col,
        seed=seed + 40, lw=LW, pupil=0.5)
    if expr == "scared":
        C.sweat(c, hx, hy - 70 * s, s, 2, seed + 41)
    c.restore(); c.new_path()


def sheet17(out):
    """qv21-qv22 (28/12/2026): ariranha x jacaré (desenhos que já existem) e o peixe-boi-da-amazônia novo."""
    W, H = 2400, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — ariranha x jacaré (qv21), peixe-boi-da-amazônia (qv22)", W / 2, 50, 30, (0.6, 0.14, 0.12))
    items = [(manatee, "calm", {}, None), (manatee, "happy", {"chew": 1.0, "plant": True, "t": 0.1}, None), (manatee, "smug", {}, 0.9),
             (manatee, "scared", {"tilt": 0.3}, None)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 330 + k * 590, 420
        B.TALK = tk
        fn(c, px, py, 0.8, e, 10 + 10 * k, **kw)
        B.TALK = None
        label(c, f"peixe-boi {e} {kw} talk={tk}", px, py + 60, 16)
    items = [(otter, "angry", {"stand": 1.0}, 0.9), (otter, "calm", {"swim": True}, None), (caiman, "smug", {}, 0.9), (caiman, "scared", {"swim": True}, None)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 330 + k * 590, 1050
        B.TALK = tk
        fn(c, px, py, 0.7, e, 60 + 10 * k, **kw)
        B.TALK = None
        if kw.get("swim"):
            c.set_source_rgba(0.2, 0.45, 0.6, 0.85); c.rectangle(px - 260, py, 520, 120); c.fill()
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 150, 16)
    surf.write_to_png(out)


def piranha(c, x, yb, s, expr, seed, t=0.0, swim=True, kind="vermelha"):
    """Piranha (qv24, 29/12/2026; side view facing right, yb = belly line). kind "vermelha" = piranha-vermelha /
    red-bellied piranha (Pygocentrus nattereri: silver-grey back with glitter dots, ORANGE-RED belly and throat);
    "preta" = piranha-preta (Serrasalmus rhombeus: dark grey body, red eye). Tall disc body, blunt head, the heavy
    under-bite with the row of triangular teeth (always visible, a little), big cartoon eye with a visible pupil.
    Mouth opens with the voice (design_b.TALK). Drawn big on purpose (real fish ~20-30 cm). expr: calm, angry, smug,
    scared, nervous."""
    wig = 12 * math.sin(t * 10 + seed) * s if swim else 0
    if kind == "preta":
        col, belly, fin, eyec = (0.3, 0.31, 0.34), (0.42, 0.42, 0.45), (0.2, 0.2, 0.22), (0.85, 0.12, 0.1)
    else:
        col, belly, fin, eyec = (0.66, 0.68, 0.72), (0.93, 0.36, 0.16), (0.42, 0.44, 0.5), (1, 1, 0.98)
    # tail (forked) and fins
    shape(c, smooth([(x - 120 * s, yb - 80 * s), (x - 200 * s, yb - 150 * s + wig), (x - 175 * s, yb - 80 * s), (x - 200 * s, yb - 10 * s + wig), (x - 120 * s, yb - 70 * s)], 3), fin, LW, seed)
    shape(c, smooth([(x - 60 * s, yb - 150 * s), (x - 20 * s, yb - 200 * s), (x + 20 * s, yb - 160 * s)], 3), fin, 2.2, seed + 1)  # dorsal
    shape(c, smooth([(x - 70 * s, yb - 18 * s), (x - 40 * s, yb + 22 * s), (x + 10 * s, yb - 8 * s)], 3), belly if kind != "preta" else fin, 2.2, seed + 2)  # anal fin
    body = smooth([(x - 130 * s, yb - 80 * s), (x - 60 * s, yb - 155 * s), (x + 40 * s, yb - 170 * s), (x + 120 * s, yb - 135 * s), (x + 160 * s, yb - 85 * s),
                   (x + 150 * s, yb - 40 * s), (x + 80 * s, yb - 5 * s), (x - 20 * s, yb), (x - 110 * s, yb - 40 * s)], 6)
    shape(c, body, col, LW + 0.5, seed + 3)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x + 170 * s, yb - 70 * s), (x + 60 * s, yb - 60 * s), (x - 80 * s, yb - 50 * s), (x - 140 * s, yb - 30 * s), (x - 60 * s, yb + 10 * s), (x + 170 * s, yb + 10 * s)], 4), belly, 0.1, seed + 4)
    rr = random.Random(seed)
    for j in range(18):  # glitter dots
        c.set_source_rgba(1, 1, 1, 0.5); c.arc(x - 90 * s + rr.uniform(0, 200) * s, yb - rr.uniform(80, 160) * s, 3.5 * s, 0, 7); c.fill()
    c.restore(); c.new_path()
    line(c, body, LW + 0.5, seed + 3, closed=True)
    shape(c, smooth([(x + 40 * s, yb - 70 * s), (x - 10 * s, yb - 40 * s + wig * 0.4), (x + 50 * s, yb - 50 * s)], 3), fin, 1.8, seed + 5)  # pectoral
    # jaws: lower jaw juts out, teeth always peek; the voice opens the gap
    k = _tk()
    if expr in ("angry", "shout"):
        k = max(k, 0.35)
    mx, my = x + 155 * s, yb - 62 * s
    gap = (4 + 46 * k) * s
    if k > 0.05:
        shape(c, smooth([(mx + 6 * s, my - 10 * s), (mx - 50 * s, my - 4 * s), (mx - 46 * s, my + gap), (mx + 12 * s, my + gap + 4 * s)], 3), (0.45, 0.1, 0.12), 2, seed + 6)
    for j in range(5):  # upper teeth
        tx = mx - 44 * s + j * 11 * s
        shape(c, [(tx, my - 6 * s), (tx + 10 * s, my - 6 * s), (tx + 5 * s, my + 6 * s)], (1, 1, 0.97), 1.0, seed + 7 + j)
    for j in range(5):  # lower teeth on the jutting jaw
        tx = mx - 40 * s + j * 12 * s
        shape(c, [(tx, my + gap + 2 * s), (tx + 11 * s, my + gap + 2 * s), (tx + 5.5 * s, my + gap - 11 * s)], (1, 1, 0.97), 1.0, seed + 12 + j)
    line(c, smooth([(mx + 14 * s, my + gap + 4 * s), (mx - 20 * s, my + gap + 14 * s), (mx - 60 * s, my + gap * 0.6 + 8 * s)], 3, False), LW, seed + 17)
    lid = {"smug": 0.4, "calm": 0.3, "angry": 0.25}.get(expr, 0.0)
    shape(c, ell(x + 105 * s, yb - 115 * s, 24 * s, 24 * s, 16), eyec, 2.2, seed + 18)
    eye(c, x + 105 * s, yb - 115 * s, 20 * s, (0.5, 0.0) if expr not in ("scared", "nervous") else (-0.4, -0.3), lid, 0.25 if expr == "angry" else 0, bag=False, skin=col, seed=seed + 19, lw=LW, pupil=0.5)
    if expr == "angry":
        line(c, [(x + 80 * s, yb - 150 * s), (x + 130 * s, yb - 135 * s)], LW + 1, seed + 20)
    if expr in ("scared", "nervous"):
        C.sweat(c, x + 130 * s, yb - 175 * s, s, 2, seed + 21)


def boto(c, x, yb, s, expr, seed, t=0.0, bend=0.0, gape=None):
    """Boto-cor-de-rosa / Amazon river dolphin (Inia geoffrensis; qv24, 29/12/2026; side view facing right, yb = belly line):
    chunky PINK body (pinker on the belly), a low ridge instead of a tall dorsal fin, broad paddle flippers, the round
    melon on the forehead and the LONG thin beak with bristles, small cartoon eye with a visible pupil. bend 0..1: the head
    turns down at the neck (unfused neck vertebrae let it bend up to ~90 degrees, National Geographic). The beak opens
    with the voice (design_b.TALK) or gape. expr: calm, smug, happy, proud, scared."""
    pink, lt, dk = (0.93, 0.62, 0.68), (0.99, 0.8, 0.82), (0.72, 0.45, 0.52)
    w = 12 * math.sin(t * 3) * s
    # flukes
    shape(c, smooth([(x - 250 * s, yb - 90 * s), (x - 350 * s, yb - 160 * s + w), (x - 370 * s, yb - 130 * s + w), (x - 320 * s, yb - 88 * s),
                     (x - 370 * s, yb - 40 * s - w), (x - 350 * s, yb - 15 * s - w)], 3), dk, LW, seed)
    body = smooth([(x - 260 * s, yb - 90 * s), (x - 150 * s, yb - 150 * s), (x, yb - 175 * s), (x + 120 * s, yb - 165 * s), (x + 175 * s, yb - 130 * s),
                   (x + 170 * s, yb - 50 * s), (x + 60 * s, yb - 5 * s), (x - 120 * s, yb - 15 * s), (x - 240 * s, yb - 60 * s)], 6)
    shape(c, body, pink, LW + 0.6, seed + 1)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([(x + 180 * s, yb - 70 * s), (x, yb - 55 * s), (x - 200 * s, yb - 40 * s), (x - 200 * s, yb + 10 * s), (x + 180 * s, yb + 10 * s)], 4), lt, 0.1, seed + 2)
    for j in range(5):  # scars (the pink comes partly from scar tissue)
        px = x - 120 * s + j * 55 * s
        line(c, [(px, yb - 140 * s + j % 2 * 20 * s), (px + 30 * s, yb - 120 * s + j % 2 * 20 * s)], 1.6, seed + 3 + j, dk)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 1, closed=True)
    shape(c, smooth([(x - 80 * s, yb - 165 * s), (x - 20 * s, yb - 190 * s), (x + 30 * s, yb - 172 * s)], 3), dk, 2.2, seed + 9)  # low ridge, no tall fin
    shape(c, smooth([(x + 40 * s, yb - 60 * s), (x + 10 * s, yb + 30 * s + w * 0.5), (x - 50 * s, yb + 40 * s), (x - 10 * s, yb - 40 * s)], 4), dk, LW, seed + 10)  # big flipper
    # head: neck pivot at (x+150, yb-110); bend rotates melon + beak down
    px, py = x + 150 * s, yb - 105 * s
    c.save(); c.translate(px, py); c.rotate(bend * 1.0); c.translate(-px, -py)
    head = smooth([(x + 120 * s, yb - 160 * s), (x + 200 * s, yb - 190 * s), (x + 260 * s, yb - 160 * s), (x + 275 * s, yb - 110 * s), (x + 240 * s, yb - 70 * s), (x + 150 * s, yb - 55 * s)], 5)
    shape(c, head, pink, LW + 0.4, seed + 11)
    shape(c, ell(x + 140 * s, yb - 108 * s, 42 * s, 50 * s, 16), pink, 0.01, seed + 8)  # hide the neck seam (one body)
    k = _tk() if gape is None else max(_tk(), gape)
    bx, by = x + 265 * s, yb - 100 * s
    L = 170 * s
    gap = (4 + 40 * k) * s
    upper = smooth([(bx - 10 * s, by - 24 * s), (bx + L * 0.5, by - 17 * s), (bx + L, by - 8 * s), (bx + L + 6 * s, by + 2 * s), (bx + L * 0.5, by + 3 * s), (bx - 10 * s, by + 6 * s)], 4)
    lower = [(px2, py2 + gap) for px2, py2 in smooth([(bx - 10 * s, by + 4 * s), (bx + L * 0.5, by + 4 * s), (bx + L - 8 * s, by + 8 * s), (bx + L * 0.5, by + 18 * s), (bx - 10 * s, by + 22 * s)], 4)]
    if k > 0.05:
        shape(c, [(bx - 6 * s, by + 4 * s), (bx + L * 0.9, by + 2 * s), (bx + L * 0.9, by + 6 * s + gap), (bx - 6 * s, by + 10 * s + gap)], (0.5, 0.15, 0.2), 1.5, seed + 12)
    shape(c, lower, pink, LW, seed + 20)
    shape(c, upper, pink, LW, seed + 21)
    if k > 0.05:  # small conical teeth under the upper beak
        for j in range(7):
            tx = bx + 20 * s + j * 20 * s
            shape(c, [(tx, by + 3 * s), (tx + 8 * s, by + 3 * s), (tx + 4 * s, by + 14 * s)], (1, 1, 0.97), 0.8, seed + 13 + j)
    for j in range(6):  # bristles on the beak
        tx = bx + 40 * s + j * 25 * s
        line(c, [(tx, by - 14 * s), (tx + 3 * s, by - 24 * s)], 1.3, seed + 22 + j)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "happy": 0.25}.get(expr, 0.05)
    shape(c, ell(x + 225 * s, yb - 125 * s, 17 * s, 17 * s, 14), (1, 1, 0.98), 2.0, seed + 30)
    eye(c, x + 225 * s, yb - 125 * s, 14 * s, (0.5, 0.1) if expr != "scared" else (-0.3, -0.3), lid, -0.2 if expr == "smug" else 0, bag=False, skin=pink, seed=seed + 31, lw=LW, pupil=0.5)
    c.restore(); c.new_path()
    if expr == "scared":
        C.sweat(c, x + 230 * s, yb - 220 * s, s, 2, seed + 40)


def sheet18(out):
    """qv23-qv24 (29/12/2026): gorila (desenho que já existe), piranhas e boto-cor-de-rosa novos."""
    W, H = 2400, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — gorila (qv23), piranhas e boto-cor-de-rosa (qv24)", W / 2, 50, 30, (0.6, 0.14, 0.12))
    items = [(piranha, "calm", {}, None), (piranha, "angry", {}, 0.9), (piranha, "scared", {"kind": "preta"}, None), (piranha, "nervous", {"kind": "preta"}, 0.9)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 330 + k * 590, 380
        B.TALK = tk
        fn(c, px, py, 1.1, e, 10 + 10 * k, **kw)
        B.TALK = None
        label(c, f"piranha {e} {kw} talk={tk}", px, py + 60, 16)
    items = [(boto, "calm", {}, None), (boto, "smug", {}, 0.9), (boto, "happy", {"bend": 0.8}, None), (gorilla, "smug", {"t": 0.1}, 0.9)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 300 + k * 590, 1050
        B.TALK = tk
        fn(c, px, py, 0.7 if fn is boto else 0.55, e, 60 + 10 * k, **kw)
        B.TALK = None
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 150, 16)
    surf.write_to_png(out)


def sheet19(out):
    """qv27-qv28 (31/12/2026): linguado-de-moisés e tubarão de recife (qv27), onça-parda/suçuarana (qv28)."""
    W, H = 2400, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — linguado-de-moisés + tubarão de recife (qv27), onça-parda (qv28)", W / 2, 50, 30, (0.6, 0.14, 0.12))
    items = [(sole, "calm", {}, None), (sole, "smug", {}, 0.9), (sole, "smug", {"ooze": 0.8}, None), (reefshark, "angry", {"gape": 0.8}, None)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 330 + k * 590, 470
        B.TALK = tk
        fn(c, px, py, 0.9 if fn is sole else 0.6, e, 10 + 10 * k, **kw)
        B.TALK = None
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 60, 16)
    items = [(puma, "calm", {}, None), (puma, "proud", {}, 0.9), (puma, "smug", {"leap": True}, None), (reefshark, "scared", {}, 0.9)]
    for k, (fn, e, kw, tk) in enumerate(items):
        px, py = 300 + k * 590, 1180
        B.TALK = tk
        fn(c, px, py, 0.62 if fn is puma else 0.55, e, 60 + 10 * k, **kw)
        B.TALK = None
        label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 40, 16)
    surf.write_to_png(out)


def swift(c, x, y, s, expr, seed, t=0.0, wing=None, sil=0.0, wet=0.0):
    """Andorinhão-das-cataratas / great dusky swift (qv29, 01/01/2027; Cypseloides senex, ~18 cm, ICMBio guia de aves do
    Parque Nacional do Iguaçu; nests and roosts on the wet cliffs BEHIND the falls and flies through the water curtain,
    BBC Wildlife / Birds of the World). Flying, seen from the side facing right, (x, y) = body centre: sooty brown body,
    paler greyish head, long scythe-shaped wings, short square tail, tiny beak with a wide gape that opens with the voice
    (design_b.TALK), big cartoon eye with a visible pupil. wing 0..1 = wing beat phase (None: beats with t). sil 0..1
    fades it to a black silhouette (the 'qual é o bicho?' mystery). wet > 0: water drops flying off the body."""
    dk, col, hd = (0.2, 0.17, 0.15), (0.34, 0.28, 0.24), (0.55, 0.5, 0.47)
    if sil > 0:
        mix = lambda a: tuple(a[i] * (1 - sil) + 0.06 * sil for i in range(3))  # noqa: E731
        dk, col, hd = mix(dk), mix(col), mix(hd)
    ph = (math.sin(t * 14) * 0.5 + 0.5) if wing is None else wing
    up = (ph - 0.5) * 2  # -1 down .. 1 up
    # far wing
    shape(c, smooth([(x - 10 * s, y - 10 * s), (x - 90 * s, y - 60 * s - 120 * up * s), (x - 260 * s, y - 40 * s - 170 * up * s), (x - 120 * s, y - 20 * s - 30 * up * s)], 4), dk, LW, seed)
    shape(c, [(x - 110 * s, y + 10 * s), (x - 190 * s, y - 14 * s), (x - 200 * s, y + 24 * s), (x - 180 * s, y + 30 * s)], dk, LW, seed + 1)  # square tail
    body = smooth([(x - 130 * s, y + 10 * s), (x - 60 * s, y - 34 * s), (x + 60 * s, y - 40 * s), (x + 110 * s, y - 14 * s), (x + 100 * s, y + 24 * s), (x + 20 * s, y + 40 * s), (x - 80 * s, y + 30 * s)], 6)
    shape(c, body, col, LW + 0.4, seed + 2)
    shape(c, ell(x + 80 * s, y - 8 * s, 46 * s, 38 * s, 18), hd, LW, seed + 3)
    k = _tk()
    bx, by = x + 124 * s, y - 2 * s
    gap = (3 + 26 * k) * s
    if k > 0.05:
        shape(c, [(bx - 26 * s, by), (bx + 4 * s, by - 6 * s), (bx + 2 * s, by + gap), (bx - 26 * s, by + 4 * s)], (0.6, 0.18, 0.22), 1.6, seed + 4)
    shape(c, [(bx - 18 * s, by - 10 * s), (bx + 16 * s, by - 3 * s), (bx - 18 * s, by + 2 * s)], (0.15, 0.13, 0.12), 1.6, seed + 5)
    shape(c, [(bx - 18 * s, by + 2 * s + gap * 0.6), (bx + 8 * s, by + 4 * s + gap * 0.8), (bx - 18 * s, by + 8 * s + gap * 0.6)], (0.15, 0.13, 0.12), 1.6, seed + 6)
    lid = {"smug": 0.45, "calm": 0.3, "proud": 0.3, "happy": 0.2}.get(expr, 0.05)
    shape(c, ell(x + 90 * s, y - 20 * s, 17 * s, 17 * s, 14), (1, 1, 0.98), 2.0, seed + 7)
    eye(c, x + 90 * s, y - 20 * s, 14 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.2 if expr == "smug" else 0, bag=False, skin=hd, seed=seed + 8, lw=LW, pupil=0.5)
    # near wing (long scythe)
    shape(c, smooth([(x - 20 * s, y + 2 * s), (x - 60 * s, y - 50 * s - 110 * up * s), (x - 250 * s, y - 10 * s - 190 * up * s), (x - 310 * s, y + 20 * s - 190 * up * s),
                     (x - 150 * s, y + 20 * s - 40 * up * s)], 4), dk, LW + 0.2, seed + 9)
    if wet > 0:
        rr = random.Random(seed + int(t * 8))
        for j in range(int(10 * wet)):
            c.new_path(); c.set_source_rgba(0.85, 0.95, 1.0, 0.9); c.arc(x + rr.uniform(-200, 160) * s, y + rr.uniform(-120, 90) * s, rr.uniform(4, 9) * s, 0, 7); c.fill()
    if expr == "scared":
        C.sweat(c, x + 110 * s, y - 70 * s, s, 2, seed + 10)


def kiwi(c, x, yb, s, expr, seed, t=0.0, walk=False, egg=0.0):
    """Kiwi (qv30, 01/01/2027; New Zealand, Oceania; side view facing right): a round brown fuzzy body with no visible wings
    or tail, short strong legs, a small head and a LONG thin curved beak with the nostrils at the tip, whiskers at the base.
    egg 0..1: the huge egg shown beside it (the egg averages about 15% of the female's body weight, Smithsonian's
    National Zoo). The beak opens with the voice (design_b.TALK). expr: calm, smug, proud, happy, scared."""
    col, dk, lt = (0.55, 0.4, 0.26), (0.36, 0.25, 0.15), (0.72, 0.58, 0.42)
    ph = t * 10
    bob = 6 * abs(math.sin(ph)) * s if walk else 0
    Y = yb - bob
    if egg > 0:  # the egg, almost the size of its body
        q = min(1.0, egg)
        shape(c, ell(x - 230 * s, yb - 105 * s * q, 80 * s * q, 105 * s * q, 30), (0.98, 0.97, 0.92), LW + 0.4, seed + 40)
        C.soft(c, ell(x - 230 * s, yb - 105 * s * q, 80 * s * q, 105 * s * q, 30), (0.2, 0.2, 0.3), 0.12)
    f = 22 * s * math.sin(ph) if walk else 0
    for dx, ff in ((-30, -f), (20, f)):
        lx = x + dx * s
        line(c, [(lx, Y - 70 * s), (lx + 6 * s + ff, yb - 6 * s)], 14 * s, seed + 1, (0.78, 0.7, 0.55))
        for a in (-0.5, 0.0, 0.5):
            line(c, [(lx + 6 * s + ff, yb - 4 * s), (lx + 6 * s + ff + 30 * s * math.cos(a), yb - 4 * s + 6 * s * math.sin(a))], 7 * s, seed + 2, (0.78, 0.7, 0.55))
    body = smooth([(x - 150 * s, Y - 120 * s), (x - 80 * s, Y - 220 * s), (x + 60 * s, Y - 225 * s), (x + 140 * s, Y - 160 * s), (x + 130 * s, Y - 80 * s), (x + 20 * s, Y - 50 * s), (x - 120 * s, Y - 60 * s)], 6)
    shape(c, body, col, LW + 0.6, seed + 3)
    rr = random.Random(seed)
    for j in range(26):  # shaggy hair-like feathers
        px, py = x - 130 * s + rr.uniform(0, 250) * s, Y - rr.uniform(70, 210) * s
        line(c, [(px, py), (px - 14 * s, py + 14 * s)], 2.2, seed + 4 + j, dk)
    hx, hy = x + 130 * s, Y - 170 * s
    shape(c, ell(hx, hy, 46 * s, 40 * s, 18), lt, LW, seed + 30)
    k = _tk()
    L = 170 * s
    gap = (2 + 22 * k) * s
    upper = smooth([(hx + 34 * s, hy - 6 * s), (hx + 34 * s + L * 0.6, hy + 20 * s), (hx + 34 * s + L, hy + 60 * s), (hx + 34 * s + L * 0.6, hy + 30 * s), (hx + 34 * s, hy + 8 * s)], 4)
    lower = [(a, b2 + gap) for a, b2 in smooth([(hx + 30 * s, hy + 8 * s), (hx + 30 * s + L * 0.55, hy + 30 * s), (hx + 30 * s + L * 0.9, hy + 60 * s), (hx + 30 * s + L * 0.55, hy + 38 * s), (hx + 30 * s, hy + 18 * s)], 4)]
    if k > 0.05:
        shape(c, [(hx + 30 * s, hy + 6 * s), (hx + 30 * s + L * 0.5, hy + 26 * s), (hx + 30 * s + L * 0.5, hy + 30 * s + gap), (hx + 30 * s, hy + 18 * s + gap)], (0.6, 0.18, 0.22), 1.5, seed + 31)
    shape(c, lower, (0.9, 0.84, 0.66), LW, seed + 32)
    shape(c, upper, (0.9, 0.84, 0.66), LW, seed + 33)
    for j in range(3):  # whiskers at the beak base
        line(c, [(hx + 34 * s, hy + j * 6 * s), (hx + 4 * s, hy - 24 * s + j * 16 * s)], 1.6, seed + 34 + j)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "happy": 0.2}.get(expr, 0.05)
    shape(c, ell(hx + 8 * s, hy - 10 * s, 15 * s, 15 * s, 14), (1, 1, 0.98), 2.0, seed + 37)
    eye(c, hx + 8 * s, hy - 10 * s, 12 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.2 if expr == "smug" else 0, bag=False, skin=lt, seed=seed + 38, lw=LW, pupil=0.5)
    if expr == "scared":
        C.sweat(c, hx + 20 * s, hy - 60 * s, s, 2, seed + 39)


def cassowary(c, x, yb, s, expr, seed, t=0.0, walk=False, kick=0.0, claw=0.0):
    """Casuar / southern cassowary (qv30, 01/01/2027; Australia and New Guinea, Oceania; side view facing right): a big
    black shaggy body, bright BLUE bare neck with two red wattles, the brown horn-like casque on the head, thick grey legs
    with the long dagger claw on the inner toe (nearly 13 cm, National Geographic). claw 0..1 lifts the near foot and shows
    the claw big with a highlight. Beak opens with the voice (design_b.TALK). expr: calm, smug, proud, angry, scared."""
    blk, blue, red, leg = (0.12, 0.11, 0.12), (0.2, 0.45, 0.85), (0.85, 0.15, 0.15), (0.45, 0.45, 0.48)
    ph = t * 8
    bob = 4 * abs(math.sin(ph)) * s if walk else 0
    Y = yb - bob
    hipy = Y - 260 * s
    f1 = 30 * s * math.sin(ph) if walk else 0
    _bird_leg(c, x - 10 * s, hipy, x - 20 * s - f1, yb, s, leg, 22 * s, seed)
    body = smooth([(x - 170 * s, hipy + 10 * s), (x - 130 * s, hipy - 110 * s), (x + 20 * s, hipy - 150 * s), (x + 130 * s, hipy - 100 * s),
                   (x + 130 * s, hipy + 10 * s), (x - 20 * s, hipy + 50 * s), (x - 150 * s, hipy + 40 * s)], 6)
    shape(c, body, blk, LW + 0.6, seed + 4)
    for j in range(12):  # hair-like black plumes
        bx = x - 170 * s + j * 26 * s
        line(c, smooth([(bx, hipy - 60 * s), (bx - 14 * s, hipy + 10 * s), (bx - 6 * s, hipy + 60 * s)], 3, False), 3, seed + 5 + j, (0.3, 0.28, 0.3))
    nb, nh = (x + 100 * s, hipy - 90 * s), (x + 140 * s, hipy - 300 * s)
    shape(c, smooth([(nb[0] - 34 * s, nb[1]), (nh[0] - 20 * s, nh[1] + 20 * s), (nh[0] + 20 * s, nh[1] + 20 * s), (nb[0] + 40 * s, nb[1] + 20 * s)], 4), blue, LW, seed + 20)
    for j in (0, 1):  # red wattles hanging from the throat
        shape(c, smooth([(nb[0] + 10 * s + j * 24 * s, nb[1] - 60 * s), (nb[0] + 30 * s + j * 24 * s, nb[1] + 10 * s), (nb[0] + 4 * s + j * 24 * s, nb[1] + 20 * s)], 3), red, 2.4, seed + 21 + j)
    hx, hy = nh
    shape(c, ell(hx + 6 * s, hy, 40 * s, 32 * s, 18), blue, LW, seed + 23)
    shape(c, smooth([(hx - 24 * s, hy - 20 * s), (hx - 4 * s, hy - 100 * s), (hx + 30 * s, hy - 96 * s), (hx + 36 * s, hy - 24 * s)], 4), (0.55, 0.4, 0.25), LW, seed + 24)  # casque
    k = _tk()
    _side_beak(c, hx + 36 * s, hy + 6 * s, s, 52, (0.2, 0.18, 0.18), seed + 25, k, hook=0.3, h=1.0)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "angry": 0.3, "happy": 0.2}.get(expr, 0.0)
    eye(c, hx + 12 * s, hy - 8 * s, 16 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0, bag=False, skin=blue, seed=seed + 26, lw=LW, pupil=0.45)
    if expr == "angry":
        line(c, [(hx - 8 * s, hy - 30 * s), (hx + 34 * s, hy - 20 * s)], 5 * s + 1, seed + 27)
    if expr == "scared":
        C.sweat(c, hx + 30 * s, hy - 60 * s, s, 2, seed + 28)
    kk = max(kick, claw)
    fx = x + 10 * s + f1 + 150 * s * kk
    fy = yb - 170 * s * kk
    _bird_leg(c, x + 20 * s, hipy, fx, yb, s, leg, 24 * s, seed + 30, lift=170 * s * kk)
    cl = (40 + 50 * claw) * s  # the inner-toe dagger claw
    shape(c, [(fx + 4 * s, fy - 8 * s), (fx + 14 * s + cl, fy - 20 * s - cl * 0.4), (fx + 10 * s, fy + 8 * s)], (0.2, 0.2, 0.22), 2.4, seed + 34)
    if claw > 0.3:
        line(c, [(fx + 14 * s, fy - 8 * s), (fx + 6 * s + cl * 0.9, fy - 16 * s - cl * 0.36)], 2.2, seed + 35, (0.95, 0.95, 0.95))


def armadillo(c, x, yb, s, expr, seed, t=0.0, walk=False, dig=0.0, claw=0.0):
    """Tatu-canastra / giant armadillo (qv30, 01/01/2027; Priodontes maximus, Brazil; side view facing right): a long dark
    brown banded shell (paler lower rim), small narrow head with a tube snout, small ears, pale pink-grey skin, long
    tapering armoured tail, and the HUGE sickle claw on the front foot (nearly 20 cm, National Geographic). dig 0..1
    scratches the front claw down with dirt flying; claw 0..1 raises the front foot to show the claw with a highlight.
    Mouth at the snout tip opens with the voice (design_b.TALK). expr: calm, smug, proud, angry, scared, happy."""
    shell, rim, skin, dk = (0.36, 0.28, 0.22), (0.78, 0.7, 0.58), (0.86, 0.74, 0.7), (0.22, 0.17, 0.13)
    ph = t * 8
    bob = 4 * abs(math.sin(ph)) * s if walk else 0
    Y = yb - bob
    f = 22 * s * math.sin(ph) if walk else 0
    # tail
    shape(c, smooth([(x - 190 * s, Y - 70 * s), (x - 330 * s, Y - 40 * s), (x - 400 * s, Y - 14 * s), (x - 320 * s, Y - 24 * s), (x - 190 * s, Y - 40 * s)], 4), shell, LW, seed)
    for j in range(5):
        line(c, [(x - 220 * s - j * 36 * s, Y - 62 * s + j * 8 * s), (x - 220 * s - j * 36 * s, Y - 38 * s + j * 4 * s)], 1.6, seed + 1 + j, rim)
    # far legs
    for lx in (x - 110 * s - f, x + 90 * s + f):
        shape(c, smooth([(lx - 20 * s, Y - 60 * s), (lx + 20 * s, Y - 60 * s), (lx + 24 * s, yb), (lx - 24 * s, yb)], 3), (0.7, 0.6, 0.56), LW, seed + 7)
    body = smooth([(x - 210 * s, Y - 50 * s), (x - 190 * s, Y - 170 * s), (x - 40 * s, Y - 230 * s), (x + 110 * s, Y - 205 * s), (x + 190 * s, Y - 120 * s), (x + 180 * s, Y - 50 * s)], 6)
    shape(c, body, shell, LW + 0.6, seed + 8)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    for j in range(12):  # the movable bands
        bx = x - 170 * s + j * 30 * s
        line(c, smooth([(bx, Y - 240 * s), (bx + 6 * s, Y - 140 * s), (bx, Y - 40 * s)], 3, False), 2.2, seed + 9 + j, dk)
    shape(c, [(x - 230 * s, Y - 80 * s), (x + 200 * s, Y - 80 * s), (x + 200 * s, Y), (x - 230 * s, Y)], rim, 0.1, seed + 22)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 8, closed=True)
    # head
    hx, hy = x + 210 * s, Y - 110 * s
    shape(c, smooth([(hx - 40 * s, hy - 40 * s), (hx + 30 * s, hy - 36 * s), (hx + 110 * s, hy - 4 * s), (hx + 112 * s, hy + 14 * s), (hx + 20 * s, hy + 30 * s), (hx - 40 * s, hy + 30 * s)], 4), skin, LW, seed + 23)
    shape(c, smooth([(hx - 30 * s, hy - 70 * s), (hx - 10 * s, hy - 100 * s), (hx + 6 * s, hy - 46 * s)], 3), skin, 2.4, seed + 24)  # ear
    k = _tk()
    if k > 0.05:
        shape(c, ell(hx + 104 * s, hy + 10 * s, 10 * s, (3 + 12 * k) * s, 10), (0.55, 0.16, 0.2), 1.6, seed + 25)
    else:
        line(c, [(hx + 96 * s, hy + 12 * s), (hx + 112 * s, hy + 12 * s)], 2.4, seed + 25)
    lid = {"smug": 0.45, "calm": 0.32, "proud": 0.3, "happy": 0.2}.get(expr, 0.05)
    shape(c, ell(hx + 20 * s, hy - 12 * s, 15 * s, 15 * s, 14), (1, 1, 0.98), 2.0, seed + 26)
    eye(c, hx + 20 * s, hy - 12 * s, 12 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.25 if expr == "angry" else 0, bag=False, skin=skin, seed=seed + 27, lw=LW, pupil=0.5)
    if expr == "angry":
        line(c, [(hx + 2 * s, hy - 38 * s), (hx + 40 * s, hy - 30 * s)], 4 * s + 1, seed + 28)
    if expr == "scared":
        C.sweat(c, hx + 40 * s, hy - 60 * s, s, 2, seed + 29)
    # near front leg with the giant claw
    ang = -1.1 * claw + 0.5 * math.sin(t * 16) * dig
    fx, fy = x + 140 * s, Y - 70 * s
    c.save(); c.translate(fx, fy); c.rotate(ang)
    shape(c, smooth([(-24 * s, 0), (24 * s, 0), (28 * s, 64 * s), (-22 * s, 66 * s)], 3), (0.7, 0.6, 0.56), LW, seed + 30)
    cl = (90 + 70 * claw) * s
    shape(c, smooth([(0, 60 * s), (cl * 0.6, 62 * s), (cl, 100 * s), (cl * 0.5, 84 * s), (-4 * s, 76 * s)], 3), (0.93, 0.88, 0.75), 2.4, seed + 31)
    if claw > 0.3:
        line(c, [(10 * s, 66 * s), (cl * 0.8, 86 * s)], 2.0, seed + 32, (1, 1, 1))
    c.restore(); c.new_path()
    shape(c, smooth([(x - 120 * s + f, Y - 60 * s), (x - 80 * s + f, Y - 60 * s), (x - 78 * s + f, yb), (x - 126 * s + f, yb)], 3), (0.7, 0.6, 0.56), LW, seed + 33)
    if dig > 0:
        rr = random.Random(seed + int(t * 10))
        for j in range(int(12 * dig)):
            c.new_path(); c.set_source_rgba(0.45, 0.32, 0.2, 0.9); c.arc(x + 230 * s + rr.uniform(0, 160) * s, yb - rr.uniform(10, 160) * s, rr.uniform(5, 11) * s, 0, 7); c.fill()


def pirarucu(c, x, yb, s, expr, seed, t=0.0, gape=None, jump=0.0):
    """Pirarucu / arapaima (qv30, 01/01/2027; Arapaima gigas, Amazon; max published weight 200 kg, FishBase; side view facing
    right, yb = belly line): a LONG torpedo body, olive-grey at the front turning RED on the rear scales and tail (the name
    means 'red fish' in Tupi), big scales, a flat bony head with an upturned mouth that opens with the voice or gape,
    small cartoon eye with a visible pupil. jump 0..1 arches the body (it comes up to gulp air)."""
    fr, rd, dk = (0.45, 0.5, 0.42), (0.82, 0.28, 0.2), (0.28, 0.3, 0.26)
    w = 14 * math.sin(t * 3) * s
    arch = 60 * jump * s
    pts = lambda u, off: (x - 360 * s + 720 * s * u, yb - 80 * s + off * s - arch * math.sin(u * math.pi))  # noqa: E731
    shape(c, smooth([pts(0.02, -10), (x - 440 * s, yb - 160 * s + w - arch * 0.2), (x - 460 * s, yb - 80 * s), (x - 440 * s, yb + 0 * s - w - arch * 0.2)], 3), rd, LW, seed)
    top = [pts(u, -70 - 10 * math.sin(u * math.pi)) for u in (0.0, 0.2, 0.45, 0.7, 0.88, 1.0)]
    bot = [pts(u, 70 + 6 * math.sin(u * math.pi)) for u in (1.0, 0.88, 0.7, 0.45, 0.2, 0.0)]
    body = smooth(top + bot, 5)
    shape(c, body, fr, LW + 0.6, seed + 1)
    c.save(); c.new_path(); c.move_to(*body[0])
    for q in body[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    shape(c, smooth([pts(0.0, -120), pts(0.45, -120), pts(0.55, 120), pts(0.0, 120)], 3), rd, 0.1, seed + 2)
    for i in range(12):  # big scales
        for j in range(3):
            u = 0.05 + i * 0.065
            px, py = pts(u, -40 + j * 40)
            line(c, smooth([(px, py - 18 * s), (px + 16 * s, py), (px, py + 18 * s)], 3, False), 1.6, seed + 3 + i * 3 + j, dk)
    c.restore(); c.new_path()
    line(c, body, LW + 0.6, seed + 1, closed=True)
    hx, hy = pts(0.9, 0)
    shape(c, smooth([pts(0.78, -76), pts(1.0, -50), pts(1.02, 10), pts(0.9, 66), pts(0.78, 70)], 4), (0.5, 0.52, 0.44), LW, seed + 40)
    k = _tk() if gape is None else max(_tk(), gape)
    mx, my = pts(1.02, -20)
    if k > 0.05:
        shape(c, ell(mx - 14 * s, my + 10 * s, 26 * s, (6 + 30 * k) * s, 14), (0.45, 0.12, 0.16), LW, seed + 41)
    else:
        line(c, smooth([(mx + 4 * s, my), (mx - 30 * s, my + 14 * s), (mx - 60 * s, my + 8 * s)], 3, False), LW, seed + 41)
    lid = {"smug": 0.45, "calm": 0.35, "proud": 0.3, "happy": 0.2}.get(expr, 0.08)
    ex_, ey_ = pts(0.92, -30)
    shape(c, ell(ex_, ey_, 18 * s, 18 * s, 14), (1, 1, 0.98), 2.0, seed + 42)
    eye(c, ex_, ey_, 15 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, 0, bag=False, skin=fr, seed=seed + 43, lw=LW, pupil=0.5)
    if expr == "scared":
        C.sweat(c, ex_ + 20 * s, ey_ - 60 * s, s, 2, seed + 44)


def murraycod(c, x, yb, s, expr, seed, **kw):
    """Bacalhau-de-murray / Murray cod (qv30, 01/01/2027; Maccullochella peelii, Australia's largest freshwater fish, up to
    1.8 m and 113.5 kg, Australian Museum): the grouper rig in green-yellow with dark green mottling."""
    return grouper(c, x, yb, s, expr, seed, pal=((0.5, 0.56, 0.3), (0.3, 0.38, 0.18), (0.24, 0.3, 0.14)), **kw)


def ant(c, x, yb, s, expr, seed, t=0.0, walk=False, bite=0.0, helmet=False):
    """Formiga (qv31, 01/01/2027; side view facing right): the three-part body (head, thorax, big abdomen) in reddish brown,
    six thin bent legs, elbowed antennae, big cartoon eye with a visible pupil, mandibles at the front that open with the
    voice (design_b.TALK) or bite 0..1. helmet=True: the troop leader with a leaf helmet. expr: calm, angry, proud, scared."""
    col, dk = (0.62, 0.24, 0.14), (0.38, 0.12, 0.07)
    ph = t * 18
    f = 10 * s * math.sin(ph) if walk else 0
    for j, lx in enumerate((x - 30 * s, x, x + 30 * s)):  # legs
        d = f if j % 2 else -f
        line(c, [(lx, yb - 60 * s), (lx - 20 * s + d, yb - 86 * s), (lx - 30 * s + d, yb)], 4, seed + j, dk)
        line(c, [(lx + 4 * s, yb - 60 * s), (lx + 24 * s - d, yb - 84 * s), (lx + 34 * s - d, yb)], 4, seed + 3 + j, dk)
    shape(c, ell(x - 80 * s, yb - 70 * s, 58 * s, 42 * s, 20), col, LW, seed + 10)  # abdomen
    shape(c, ell(x, yb - 66 * s, 36 * s, 22 * s, 16), col, LW, seed + 11)  # thorax
    hx, hy = x + 66 * s, yb - 82 * s
    shape(c, ell(hx, hy, 36 * s, 32 * s, 18), col, LW, seed + 12)
    for a in (-0.3, 0.2):  # elbowed antennae
        line(c, [(hx + 10 * s, hy - 26 * s), (hx + 20 * s + 20 * a * s, hy - 70 * s), (hx + 60 * s, hy - 80 * s + 30 * a * s)], 3.2, seed + 13, dk)
    if helmet:
        shape(c, smooth([(hx - 40 * s, hy - 14 * s), (hx - 10 * s, hy - 52 * s), (hx + 34 * s, hy - 40 * s), (hx + 44 * s, hy - 16 * s)], 4), (0.3, 0.62, 0.28), 2.4, seed + 14)
    k = max(_tk(), bite)
    mx, my = hx + 32 * s, hy + 10 * s
    for sgn in (-1, 1):  # mandibles
        a = sgn * (0.15 + 0.6 * k)
        line(c, [(mx, my), (mx + 30 * s * math.cos(a), my + 30 * s * math.sin(a)), (mx + 20 * s * math.cos(a * 2), my + 36 * s * math.sin(a * 1.6) * sgn * sgn)], 4, seed + 15, dk)
    if k > 0.05:
        shape(c, ell(mx - 2 * s, my, 8 * s, (3 + 9 * k) * s, 10), (0.5, 0.12, 0.14), 1.4, seed + 16)
    lid = {"calm": 0.3, "proud": 0.3, "angry": 0.3}.get(expr, 0.05)
    shape(c, ell(hx + 8 * s, hy - 6 * s, 14 * s, 14 * s, 14), (1, 1, 0.98), 2.0, seed + 17)
    eye(c, hx + 8 * s, hy - 6 * s, 11 * s, (0.5, 0.0) if expr != "scared" else (-0.3, -0.3), lid, -0.3 if expr == "angry" else 0, bag=False, skin=col, seed=seed + 18, lw=LW, pupil=0.5)
    if expr == "angry":
        line(c, [(hx - 8 * s, hy - 26 * s), (hx + 24 * s, hy - 16 * s)], 3 * s + 1, seed + 19)
    if expr == "scared":
        C.sweat(c, hx + 20 * s, hy - 50 * s, s, 2, seed + 20)


def sheet20(out):
    """qv29-qv31 (01/01/2027): andorinhão-das-cataratas, kiwi, casuar, tatu-canastra, pirarucu, bacalhau-de-murray, formiga."""
    W, H = 2400, 1900
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — qv29 andorinhão, qv30 Brasil x Oceania, qv31 formigas", W / 2, 50, 30, (0.6, 0.14, 0.12))
    rows = [[(swift, "calm", {"wing": 0.9}, None, 0.9, 300), (swift, "smug", {"wing": 0.1, "wet": 1.0}, 0.9, 0.9, 300), (swift, "calm", {"sil": 1.0}, None, 0.9, 300), (kiwi, "proud", {"egg": 1.0}, 0.9, 0.9, 500)],
            [(cassowary, "angry", {"claw": 1.0}, 0.9, 0.7, 1100), (armadillo, "proud", {"claw": 1.0}, 0.9, 0.7, 1050), (armadillo, "calm", {"dig": 1.0, "t": 0.3}, None, 0.7, 1050), (kiwi, "scared", {}, None, 0.9, 1050)],
            [(pirarucu, "proud", {"jump": 0.6}, 0.9, 0.55, 1650), (murraycod, "smug", {}, 0.9, 0.5, 1650), (ant, "angry", {"helmet": True}, 0.9, 1.6, 1650), (ant, "calm", {"walk": True, "t": 0.1}, None, 1.6, 1650)]]
    for r, row in enumerate(rows):
        for k, (fn, e, kw, tk, sc, py) in enumerate(row):
            px = 330 + k * 590
            B.TALK = tk
            fn(c, px, py, sc, e, 10 + 10 * k + 100 * r, **kw)
            B.TALK = None
            label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 50, 16)
    surf.write_to_png(out)


def caravela(c, x, y, s, expr, seed, t=0.0, tent=1.0, sail=0.0, beach=False):
    """Caravela-portuguesa / Portuguese man o' war (qv32, 02/01/2027; Physalia physalis): NOT a jellyfish but a colony of
    clones (siphonophore) with four kinds of specialised parts (NOAA Ocean Service). (x, y) = waterline under the float:
    a translucent blue-violet gas float with a pink crest (the 'sail', tilts with the wind), cartoon eyes with visible pupils
    and a mouth on the float that opens with the voice (design_b.TALK), clusters of polyps under it and long blue tentacles
    curling down (tent 0..1 = length shown; the real ones average ~10 m and reach ~30 m). sail 0..1 leans the crest into the
    wind. beach=True: lying on the sand, tentacles spread sideways (it still stings for weeks, NOAA). expr: smug, proud,
    happy, calm, scared, angry."""
    fl, dk, crest, ten = (0.62, 0.74, 0.98), (0.35, 0.42, 0.82), (0.95, 0.5, 0.75), (0.3, 0.38, 0.9)
    bob = 0 if beach else 6 * s * math.sin(t * 3)
    Y = y + bob
    if not beach and tent > 0:
        for k in range(7):  # tentacles curling down
            x0 = x - 90 * s + k * 30 * s
            L = (260 + 60 * (k % 3)) * s * tent
            pts = []
            for j in range(9):
                f = j / 8
                pts.append((x0 + 26 * s * math.sin(t * 2.2 + k + f * 5) * f, Y + 20 * s + L * f))
            line(c, smooth(pts, 3, False), 5 * s + 1.5, seed + k, ten)
            for j in range(1, 6):
                px, py = pts[min(8, j * 1 + 2)]
                c.new_path(); c.set_source_rgb(*dk); c.arc(px, py, 4 * s + 1, 0, 7); c.fill()
    elif beach:
        for k in range(6):
            sg = -1 if k % 2 else 1
            pts = [(x + sg * (40 + 20 * k) * s, Y + 8 * s), (x + sg * (120 + 40 * k) * s, Y + 18 * s + 10 * math.sin(k) * s), (x + sg * (200 + 50 * k) * s, Y + 10 * s)]
            line(c, smooth(pts, 3, False), 4 * s + 1, seed + k, ten)
    for k in range(5):  # polyp clusters under the float
        shape(c, ell(x - 70 * s + k * 35 * s, Y + 14 * s, 18 * s, 14 * s, 12), (0.55, 0.45, 0.9) if k % 2 else (0.8, 0.5, 0.85), 2, seed + 20 + k)
    lean = (0.35 * sail + 0.06 * math.sin(t * 2)) if not beach else -0.5
    # crest (the sail) drawn behind the float top
    c.save(); c.translate(x, Y - 90 * s); c.rotate(lean)
    shape(c, smooth([(-110 * s, 10 * s), (-70 * s, -70 * s), (-10 * s, -95 * s), (60 * s, -80 * s), (110 * s, 5 * s)], 5), crest, LW, seed + 30)
    for k in range(6):
        line(c, [(-80 * s + k * 32 * s, 0), (-70 * s + k * 30 * s, -55 * s - 20 * math.sin(k) * s)], 2, seed + 31 + k, (0.8, 0.3, 0.55))
    c.restore(); c.new_path()
    flt = smooth([(x - 150 * s, Y), (x - 160 * s, Y - 60 * s), (x - 90 * s, Y - 110 * s), (x + 60 * s, Y - 115 * s), (x + 165 * s, Y - 70 * s), (x + 170 * s, Y - 10 * s), (x + 60 * s, Y + 10 * s), (x - 80 * s, Y + 10 * s)], 6)
    c.save(); c.new_path(); c.move_to(*flt[0])
    for q in flt[1:]:
        c.line_to(*q)
    c.close_path(); c.set_source_rgba(fl[0], fl[1], fl[2], 0.9); c.fill(); c.restore()
    line(c, flt, LW + 0.4, seed + 40, closed=True)
    shape(c, ell(x - 40 * s, Y - 80 * s, 60 * s, 14 * s, 14), (0.9, 0.95, 1.0), 0.1, seed + 41)  # shine
    lid = {"smug": 0.42, "calm": 0.3, "proud": 0.3, "happy": 0.18, "angry": 0.3}.get(expr, 0.0)
    for ex in (x + 20 * s, x + 90 * s):
        shape(c, ell(ex, Y - 58 * s, 22 * s, 24 * s, 16), (1, 1, 0.98), 2.2, seed + 42)
        eye(c, ex, Y - 58 * s, 18 * s, (0.4, 0.1) if expr != "scared" else (-0.3, -0.3), lid, -0.3 if expr == "angry" else 0, bag=False, skin=fl, seed=seed + 43, lw=LW, pupil=0.5)
    k = _tk()
    mx, my = x + 60 * s, Y - 22 * s
    if k > 0.05:
        shape(c, ell(mx, my, 26 * s, (5 + 16 * k) * s, 16), (0.5, 0.14, 0.24), 2.2, seed + 44)
    elif expr in ("happy", "smug", "proud"):
        line(c, smooth([(mx - 26 * s, my - 4 * s), (mx, my + 8 * s), (mx + 26 * s, my - 4 * s)], 3, False), 3, seed + 44)
    else:
        line(c, [(mx - 20 * s, my), (mx + 20 * s, my)], 3, seed + 44)
    if expr == "scared":
        C.sweat(c, x + 140 * s, Y - 120 * s, s, 2, seed + 45)


def nomeus(c, x, yb, s, expr, seed, t=0.0, swim=True):
    """Peixe-pastor / man-of-war fish (qv32, 02/01/2027; Nomeus gronovii, up to ~39 cm, lives among the tentacles of the
    caravela-portuguesa and nibbles its tentacles and gonads, FishBase). Side view facing right, yb = belly line: silvery
    body with dark blue blotches, forked tail, big cartoon eye with a visible pupil, mouth that opens with the voice."""
    wig = 10 * math.sin(t * 10) * s if swim else 0
    silv, blue = (0.86, 0.9, 0.95), (0.14, 0.24, 0.55)
    shape(c, smooth([(x - 120 * s, yb - 50 * s), (x - 180 * s, yb - 100 * s + wig), (x - 160 * s, yb - 50 * s), (x - 180 * s, yb - 5 * s + wig)], 3), blue, LW, seed)
    shape(c, smooth([(x - 70 * s, yb - 85 * s), (x - 10 * s, yb - 118 * s), (x + 40 * s, yb - 92 * s)], 3), blue, 2.2, seed + 1)
    body = smooth([(x - 130 * s, yb - 50 * s), (x - 60 * s, yb - 92 * s), (x + 50 * s, yb - 96 * s), (x + 125 * s, yb - 62 * s), (x + 135 * s, yb - 45 * s),
                   (x + 100 * s, yb - 20 * s), (x, yb - 8 * s), (x - 90 * s, yb - 20 * s)], 6)
    shape(c, body, silv, LW + 0.4, seed + 2)
    for k, (bx, by, r) in enumerate(((-70, -60, 22), (-20, -70, 26), (30, -55, 20), (-40, -30, 16), (10, -28, 14))):
        shape(c, ell(x + bx * s, yb + by * s, r * s, r * 0.8 * s, 12), blue, 0.1, seed + 3 + k)
    line(c, body, LW + 0.4, seed + 2, closed=True)
    k = _tk()
    if k > 0.05:
        gap = (6 + 20 * k) * s
        shape(c, smooth([(x + 136 * s, yb - 47 * s), (x + 108 * s, yb - 44 * s), (x + 112 * s, yb - 44 * s + gap), (x + 133 * s, yb - 46 * s + gap * 0.8)], 3), (0.55, 0.16, 0.2), 2, seed + 9)
    else:
        line(c, [(x + 136 * s, yb - 46 * s), (x + 110 * s, yb - 42 * s)], 2.4, seed + 9)
    lid = {"smug": 0.42, "calm": 0.3, "proud": 0.32, "happy": 0.18}.get(expr, 0.0)
    shape(c, ell(x + 85 * s, yb - 66 * s, 22 * s, 22 * s, 16), (1, 1, 0.98), 2.2, seed + 10)
    eye(c, x + 85 * s, yb - 66 * s, 18 * s, (0.5, 0.0) if expr != "scared" else (-0.4, -0.3), lid, 0, bag=False, skin=silv, seed=seed + 11, lw=LW, pupil=0.48)
    if expr == "scared":
        C.sweat(c, x + 100 * s, yb - 120 * s, s, 2, seed + 12)


def sheet21(out):
    """qv32-qv34 (02/01/2027): caravela-portuguesa, peixe-pastor, capivara, jacaré, onça nadando, tigre e leão."""
    W, H = 2400, 1900
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "QUEM VENCERIA? — qv32 caravela, qv33 capivara x jacaré, qv34 gatos que nadam", W / 2, 50, 30, (0.6, 0.14, 0.12))
    rows = [[(caravela, "smug", {"sail": 1.0}, None, 1.0, 300), (caravela, "happy", {}, 0.9, 1.0, 300), (caravela, "scared", {"beach": True}, None, 1.0, 420), (nomeus, "happy", {}, 0.9, 1.2, 420)],
            [(capybara, "calm", {}, None, 0.8, 1050), (capybara, "smug", {}, 0.9, 0.8, 1050), (caiman, "angry", {}, 0.9, 0.7, 1050), (caiman, "calm", {"swim": True}, None, 0.7, 1000)],
            [(jaguar, "proud", {"swim": True}, 0.9, 0.6, 1550), (tiger, "smug", {"swim": True}, 0.9, 0.6, 1550), (lion, "angry", {"swim": True}, 0.9, 0.6, 1550), (lion, "proud", {}, None, 0.6, 1750)]]
    for r, row in enumerate(rows):
        for k, (fn, e, kw, tk, sc, py) in enumerate(row):
            px = 330 + k * 590
            B.TALK = tk
            fn(c, px, py, sc, e, 10 + 10 * k + 100 * r, **kw)
            B.TALK = None
            label(c, f"{fn.__name__} {e} {kw} talk={tk}", px, py + 60, 16)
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
    (sheet21 if sys.argv[2:] == ["21"] else sheet20 if sys.argv[2:] == ["20"] else sheet18 if sys.argv[2:] == ["18"] else sheet17 if sys.argv[2:] == ["17"] else sheet16 if sys.argv[2:] == ["16"] else sheet15 if sys.argv[2:] == ["15"] else sheet14 if sys.argv[2:] == ["14"] else sheet13 if sys.argv[2:] == ["13"] else sheet12 if sys.argv[2:] == ["12"] else sheet11 if sys.argv[2:] == ["11"] else sheet10 if sys.argv[2:] == ["10"] else sheet8 if sys.argv[2:] == ["8"] else sheet7 if sys.argv[2:] == ["7"] else sheet6 if sys.argv[2:] == ["6"] else sheet5 if sys.argv[2:] == ["5"] else sheet4 if sys.argv[2:] == ["4"] else sheet3 if sys.argv[2:] == ["3"] else sheet2 if len(sys.argv) > 2 else sheet)(sys.argv[1] if len(sys.argv) > 1 else "/tmp/duel.png")

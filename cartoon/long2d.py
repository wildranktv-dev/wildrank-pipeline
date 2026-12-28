#!/usr/bin/env python3
"""Quem Venceria? — HORIZONTAL renderer for the weekly long video (1920x1080, owner's decision 21/12/2026 14:47:
"vídeo longo semanal, sábado 16:00"). Built 24/12/2026 for "Os animais que fazem a onça fugir".

Same drawings as the Shorts (design_duel: Prof. Corujão = owl, Zeca = gecko, the animals), same voices (voices.py)
and the same lip-sync rule (the mouth follows the loudness of the line, normalised per line). What is new: a wide
studio, wide habitats, side panels for the number cards (the animals stay visible next to the card), chapter cards,
YouTube chapter timestamps and the 3 test thumbnails.

Everything is DATA in the episode JSON (no per-episode .py): every line may carry a "shot" and every
{"event": "chapter", "dur": s, "num": n, "title": "..."} line opens a chapter. Shot spec:
  {"scene": "studio", "cam": "wide" | "hoot" | "zip", "hoot": expr, "zip": expr, "card": {...}}
  {"scene": "pantanal" | "river" | "tree" | "forest" | "night", "actors": [actor, ...], "card": {...},
   "boom": [[text, x, y], ...], "zoom": [z0, z1, cx, cy], "flash": true, "shake": px, "water": y}
  actor = {"n": design_duel function, "x", "y" (feet), "s", "e": expr, "who": speaker key (mouth follows that voice),
           "flip": bool, "kw": {...}, "from": [x0, y0], "dur": s, "hop": px, "move_kw": {...}, "herd": n, "dx", "dy"}
  "from" = the actor moves from there to (x, y) with the body tilted into the move, a small overshoot and a squash on
  landing (ACTIONS rule), using "move_kw" (e.g. {"run": true}) while it moves.
  card = {"type": "bars", "title", "rows": [[label, value, frac], ...], "src"} | {"type": "big", "title", "big",
          "sub", "src"} | {"type": "list", "title", "items": [...], "src"}; "side": "right" (default) | "left".

    python cartoon/long2d.py frames <episode.json> <timeline.json> <mix.wav> <out.mp4> <part> <parts>
    python cartoon/long2d.py assemble <episode.json> <timeline.json> <mix.wav> <parts_dir> <out.mp4>
    python cartoon/long2d.py thumbs <episode.json> <out_dir>
    python cartoon/long2d.py still <episode.json> <timeline.json> <t> <out.png>   (QA of one frame)
"""
import inspect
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
import design_b as D  # noqa: E402
import design_duel as DU  # noqa: E402
import music2d as MU  # noqa: E402

W, H, FPS, SR = 1920, 1080, 24, 44100
RED, INK, PAPER = (0.6, 0.14, 0.12), D.INK, D.PAPER
GOLD = (0.98, 0.85, 0.35)
HANDLE = "@QuemVenceriaTV"
NAMES = {"hoot": "PROF. CORUJÃO", "zip": "ZECA"}
CUR = (None, 0.0)  # (speaker, mouth level) of the frame being drawn


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def back_out(u, k=1.7):
    u = max(0.0, min(1.0, u)) - 1
    return 1 + u * u * ((k + 1) * u + k)


def text(c, s, x, y, size, col, center=True, bold=True):
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    e = c.text_extents(s)
    if center:
        x -= e[4] / 2 + e[0]
    c.move_to(x, y); c.set_source_rgb(*col); c.show_text(s)
    return e[4]


def fit_size(c, s, size, maxw):
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = c.text_extents(s)[4]
    return size if w <= maxw else size * maxw / w


def wrap(c, s, size, maxw):
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if c.text_extents(t)[4] > maxw and cur:
            out.append(cur); cur = w_
        else:
            cur = t
    return out + [cur]


def panel(c, x0, y0, x1, y1, seed, alpha=0.95):
    c.set_source_rgba(0.98, 0.95, 0.85, alpha); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    D.line(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 4, seed, closed=True)


# ---------------------------------------------------------------- the wide studio
HOOT_X, ZIP_X, DESK_Y = 690, 1240, 800


def studio(c, t, seed, chapter, wide=True):
    c.set_source_rgb(0.2, 0.22, 0.32); c.paint()
    cx, cy = W / 2, 300
    for k in range(18):
        a = k * 2 * math.pi / 18 + t * 0.12
        c.move_to(cx, cy); c.line_to(cx + 2400 * math.cos(a), cy + 2400 * math.sin(a))
        c.line_to(cx + 2400 * math.cos(a + 0.15), cy + 2400 * math.sin(a + 0.15)); c.close_path()
        c.set_source_rgba(1, 0.9, 0.6, 0.06); c.fill()
    # the show sign, high on the wall (out of the frame in the close-ups, never cut in half)
    D.shape(c, [(560, 40), (1360, 40), (1360, 215), (560, 215)], GOLD, 4, seed)
    text(c, "QUEM VENCERIA?", W / 2, 130, 84, RED)
    text(c, "com Prof. Corujão e Zeca", W / 2, 190, 40, INK)
    # a screen on each side: left = the chapter number, right = a paw print (wide shots only: a close-up would cut them)
    for sx in ((110, 1550) if wide else ()):
        D.shape(c, [(sx, 300), (sx + 260, 300), (sx + 260, 470), (sx, 470)], (0.12, 0.14, 0.2), 4, seed + 3 + sx)
        c.set_source_rgba(0.5, 0.8, 1.0, 0.12 + 0.05 * math.sin(t * 2 + sx)); c.rectangle(sx + 10, 310, 240, 150); c.fill()
    if not wide:
        pass
    elif chapter and chapter[0] == "?":
        text(c, chapter[1], 240, 400, fit_size(c, chapter[1], 40, 230), GOLD)
    elif chapter:
        text(c, f"Nº {chapter[0]}", 240, 375, 54, GOLD)
        text(c, chapter[1], 240, 430, fit_size(c, chapter[1], 30, 230), (0.9, 0.92, 1.0))
    else:
        text(c, "AO VIVO", 240, 400, 44, (0.95, 0.35, 0.3))
    for k, (px, py) in enumerate(() if not wide else ((1640, 420), (1680, 360), (1720, 340), (1760, 360), (1800, 420))):
        D.shape(c, D.ell(px - 5, py, 16 if k else 14, 20 if k else 16, 14), GOLD, 2, seed + 40 + k)
    if wide:
        D.shape(c, D.ell(1700, 420, 40, 30, 20), GOLD, 2, seed + 46)
    yf = 690
    c.set_source_rgb(0.3, 0.25, 0.32); c.rectangle(0, yf, W, H - yf); c.fill()
    for i in range(-14, 15):
        D.line(c, [(W / 2 + i * 70, yf), (W / 2 + i * 260, H)], 1.2, seed + 60 + i, (0.5, 0.45, 0.55), 0.2)
    D.line(c, [(0, yf), (W, yf)], 3, seed + 90)


def desk(c, seed):
    D.shape(c, [(400, DESK_Y - 40), (1520, DESK_Y - 40), (1560, DESK_Y), (360, DESK_Y)], (0.65, 0.38, 0.3), 3, seed + 1)
    D.shape(c, [(360, DESK_Y), (1560, DESK_Y), (1560, H + 20), (360, H + 20)], (0.55, 0.3, 0.25), 4, seed)
    text(c, "VS", W / 2, DESK_Y + 120, 110, GOLD)
    # Corujão's mug, Zeca's lunch box (the running gag: he bets it)
    D.shape(c, [(880, DESK_Y - 40), (930, DESK_Y - 40), (926, DESK_Y - 100), (884, DESK_Y - 100)], (0.95, 0.95, 0.95), 2.4, seed + 2)
    D.line(c, D.ell(938, DESK_Y - 70, 16, 18, 14, -1.4, 1.4), 3, seed + 3)
    D.shape(c, [(1390, DESK_Y - 40), (1500, DESK_Y - 40), (1500, DESK_Y - 115), (1390, DESK_Y - 115)], (0.86, 0.26, 0.22), 3, seed + 4)
    D.line(c, D.smooth([(1420, DESK_Y - 115), (1445, DESK_Y - 140), (1470, DESK_Y - 115)], 4, False), 6, seed + 5)


def hosts(c, sh, seed):
    for n, x, s, fn in (("hoot", HOOT_X, 1.12, DU.owl), ("zip", ZIP_X, 1.18, DU.gecko)):
        lvl = CUR[1] if CUR[0] == n else 0.0
        D.TALK = min(1.0, lvl * 1.15) if lvl > 0.1 else None
        c.save()
        if D.TALK:
            c.translate(x, DESK_Y); c.scale(1 - 0.03 * D.TALK, 1 + 0.05 * D.TALK); c.translate(-x, -DESK_Y)
        fn(c, x, DESK_Y + 20, s, sh.get(n, "neutral" if n == "hoot" else "excited"), seed + (11 if n == "hoot" else 23))
        c.restore(); D.TALK = None


STUDIO_CAMS = {"wide": (1.0, W / 2, H / 2), "hoot": (1.75, HOOT_X + 40, 560), "zip": (1.75, ZIP_X - 40, 560),
               "both": (1.25, W / 2 + 10, 655)}


# ---------------------------------------------------------------- wide habitats (Pantanal)
def sky(c, top, bottom):
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bottom)
    c.set_source(g); c.paint()


def treeline(c, y, seed, col=(0.28, 0.45, 0.25), n=16):
    r = random.Random(seed)
    for k in range(n):
        x = -60 + k * (W + 120) / (n - 1) + r.uniform(-30, 30)
        D.shape(c, D.ell(x, y - r.uniform(20, 60), r.uniform(90, 150), r.uniform(60, 100), 20), col, 2, seed + k)


def carandá(c, x, y, h, seed):
    D.line(c, [(x, y), (x + 8, y - h)], 12, seed, (0.45, 0.36, 0.26))
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.36
        D.line(c, D.smooth([(x + 8, y - h), (x + 8 + 70 * math.cos(a), y - h + 70 * math.sin(a) - 10), (x + 8 + 120 * math.cos(a), y - h + 120 * math.sin(a) + 25)], 4, False),
               5, seed + 1 + k, (0.25, 0.48, 0.22))


def grass(c, y0, seed, col=(0.55, 0.66, 0.3)):
    c.set_source_rgb(*col); c.rectangle(0, y0, W, H - y0); c.fill()
    r = random.Random(seed)
    for k in range(70):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, H)
        D.line(c, [(x, y), (x - 6, y - 22), ], 2, seed + k, (0.38, 0.5, 0.2), 0.3)
        D.line(c, [(x + 6, y), (x + 10, y - 18)], 2, seed + 100 + k, (0.38, 0.5, 0.2), 0.3)
    D.line(c, [(0, y0), (W, y0)], 3, seed + 300, (0.3, 0.4, 0.18))


def hab_pantanal(c, t, seed):
    sky(c, (0.98, 0.84, 0.58), (0.96, 0.92, 0.78))
    c.new_path(); c.set_source_rgba(1, 0.95, 0.7, 0.9); c.arc(1500, 200, 90, 0, 7); c.fill()
    treeline(c, 600, seed)
    carandá(c, 260, 640, 300, seed + 50); carandá(c, 1650, 640, 260, seed + 60)
    grass(c, 600, seed + 70)


def hab_river(c, t, seed):
    sky(c, (0.98, 0.82, 0.55), (0.96, 0.9, 0.75))
    c.new_path(); c.set_source_rgba(1, 0.95, 0.7, 0.9); c.arc(420, 210, 80, 0, 7); c.fill()
    treeline(c, 540, seed, (0.26, 0.42, 0.24))
    c.set_source_rgb(0.62, 0.55, 0.36); c.rectangle(0, 540, W, 60); c.fill()  # far bank
    c.set_source_rgb(0.33, 0.52, 0.55); c.rectangle(0, 600, W, H - 600); c.fill()
    for k in range(14):
        y = 640 + k * 32 + 5 * math.sin(t * 2 + k)
        x0 = (k * 173) % 900
        D.line(c, [(x0, y), (x0 + 260, y)], 2, seed + 20 + k, (0.8, 0.9, 0.94), 0.2)
        D.line(c, [(x0 + 900, y + 10), (x0 + 1120, y + 10)], 2, seed + 40 + k, (0.8, 0.9, 0.94), 0.2)
    # near bank on the left (where the jaguar stands)
    D.shape(c, D.smooth([(-20, 760), (520, 770), (760, 860), (860, H + 20), (-20, H + 20)], 5), (0.66, 0.56, 0.36), 3, seed + 80)


def front_water(c, y0, t, seed, x0=700, x1=W + 20):
    """Water in front of swimmers (they are drawn first with swim=True)."""
    pts = [(x0, y0)] + [(x, y0 + 6 * math.sin(x / 50 + t * 3)) for x in range(int(x0), int(x1), 40)] + [(x1, y0), (x1, H + 20), (x0, H + 20)]
    c.set_source_rgba(0.3, 0.5, 0.56, 0.96); D.path(c, pts); c.fill()
    D.line(c, pts[:-3], 2.5, seed, (0.85, 0.93, 0.96), 0.3)


def hab_tree(c, t, seed):
    hab_pantanal(c, t, seed)
    # a big tree (ipê/figueira) on the left with a strong horizontal branch
    D.shape(c, [(330, H), (470, H), (450, 380), (360, 380)], (0.45, 0.33, 0.24), 4, seed + 200)
    D.shape(c, [(400, 460), (900, 430), (905, 470), (420, 505)], (0.45, 0.33, 0.24), 4, seed + 201)
    for k, (x, y, r) in enumerate(((250, 250, 170), (480, 180, 200), (760, 260, 170), (950, 330, 120))):
        D.shape(c, D.ell(x, y, r, r * 0.7, 24), (0.24, 0.46, 0.24), 3, seed + 210 + k)


def hab_forest(c, t, seed):
    sky(c, (0.55, 0.72, 0.6), (0.7, 0.82, 0.66))
    treeline(c, 520, seed, (0.2, 0.38, 0.22), 20)
    for k, x in enumerate((120, 520, 1500, 1820)):
        D.shape(c, [(x - 45, H), (x + 45, H), (x + 35, 0), (x - 35, 0)], (0.4, 0.3, 0.22), 4, seed + 30 + k)
    grass(c, 640, seed + 70, (0.42, 0.56, 0.28))


def scratched_trunk(c, x, seed, fresh=1.0):
    """The marked tree of chapter 5: claw marks (tree raking, San Diego Zoo) on a thick trunk."""
    D.shape(c, [(x - 80, 660), (x + 80, 660), (x + 70, 0), (x - 70, 0)], (0.48, 0.36, 0.26), 4, seed)
    for k in range(4):
        D.line(c, [(x - 40 + k * 22, 300), (x - 30 + k * 22, 300 + 150 * fresh)], 7, seed + 1 + k, (0.88, 0.76, 0.58))


def hab_night(c, t, seed):
    sky(c, (0.06, 0.08, 0.2), (0.12, 0.16, 0.3))
    r = random.Random(seed)
    for k in range(60):
        c.new_path(); c.set_source_rgba(1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 3 + k)); c.arc(r.uniform(0, W), r.uniform(0, 480), 2.2, 0, 7); c.fill()
    c.new_path(); c.set_source_rgba(1, 0.97, 0.85, 0.95); c.arc(1600, 170, 70, 0, 7); c.fill()
    treeline(c, 600, seed, (0.08, 0.16, 0.12))
    grass(c, 620, seed + 70, (0.16, 0.24, 0.16))


def camera_trap(c, x, y, seed, flash=0.0):
    """A camera trap strapped to a post (the researchers' hidden camera)."""
    D.shape(c, [(x - 22, y), (x + 22, y), (x + 18, y - 330), (x - 18, y - 330)], (0.4, 0.3, 0.22), 3, seed)
    D.shape(c, [(x - 60, y - 300), (x + 60, y - 300), (x + 60, y - 180), (x - 60, y - 180)], (0.32, 0.38, 0.24), 3, seed + 1)
    D.shape(c, D.ell(x - 14, y - 240, 26, 26, 20), (0.15, 0.15, 0.18), 3, seed + 2)
    D.shape(c, D.ell(x - 14, y - 240, 12, 12, 14), (0.35, 0.55, 0.75), 2, seed + 3)
    D.shape(c, [(x + 22, y - 290), (x + 52, y - 290), (x + 52, y - 268), (x + 22, y - 268)], (0.95, 0.95, 0.8) if flash > 0 else (0.6, 0.6, 0.55), 2, seed + 4)
    if flash > 0:
        c.set_source_rgba(1, 1, 0.95, 0.55 * flash); c.paint()


HABS = {"pantanal": hab_pantanal, "river": hab_river, "tree": hab_tree, "forest": hab_forest, "night": hab_night}


# ---------------------------------------------------------------- tournament props (qvl02, 28/12/2026)
def hab_arena(c, t, seed):
    """The tournament ground: Pantanal field with a lagoon on the right (for the swimmers) and a banner on two posts."""
    hab_pantanal(c, t, seed)
    D.shape(c, D.smooth([(1180, H + 20), (1230, 820), (1380, 745), (1700, 735), (W + 20, 740), (W + 20, H + 20)], 5),
            (0.33, 0.52, 0.55), 3, seed + 400)
    for k in range(7):
        y = 790 + k * 40 + 4 * math.sin(t * 2 + k)
        D.line(c, [(1340 + (k * 97) % 200, y), (1520 + (k * 97) % 200, y)], 2, seed + 410 + k, (0.8, 0.9, 0.94), 0.2)


def banner(c, txt, x0, x1, y, seed, t=0.0):
    for x in (x0, x1):
        D.shape(c, [(x - 10, y + 360), (x + 10, y + 360), (x + 8, y - 20), (x - 8, y - 20)], (0.45, 0.33, 0.24), 3, seed + x)
    sw = 6 * math.sin(t * 1.5)
    pts = [(x0, y), (x1, y), (x1, y + 90), ((x0 + x1) / 2, y + 100 + sw), (x0, y + 90)]
    D.shape(c, D.smooth(pts, 3), (0.86, 0.26, 0.22), 4, seed)
    text(c, txt, (x0 + x1) / 2, y + 66, fit_size(c, txt, 54, x1 - x0 - 60), (1, 0.97, 0.85))


def trophy(c, x, y, s, seed, t=0.0, shine=True):
    """A gold cup on a wooden base; (x, y) = bottom of the base."""
    g = GOLD; dk = (0.8, 0.6, 0.15)
    D.shape(c, [(x - 70 * s, y), (x + 70 * s, y), (x + 60 * s, y - 50 * s), (x - 60 * s, y - 50 * s)], (0.45, 0.3, 0.2), 3, seed)
    D.shape(c, [(x - 20 * s, y - 50 * s), (x + 20 * s, y - 50 * s), (x + 14 * s, y - 110 * s), (x - 14 * s, y - 110 * s)], dk, 3, seed + 1)
    cup = D.smooth([(x - 95 * s, y - 260 * s), (x + 95 * s, y - 260 * s), (x + 80 * s, y - 170 * s), (x + 30 * s, y - 112 * s),
                    (x - 30 * s, y - 112 * s), (x - 80 * s, y - 170 * s)], 4)
    D.shape(c, cup, g, 4, seed + 2)
    for sd in (-1, 1):
        D.line(c, D.ell(x + sd * 100 * s, y - 210 * s, 34 * s, 40 * s, 14, -1.6 if sd > 0 else 1.6, 1.6 if sd > 0 else 4.7), 8 * s, seed + 3 + sd, dk)
    D.shape(c, D.ell(x, y - 258 * s, 95 * s, 16 * s, 20), dk, 3, seed + 6)
    if shine:
        a = 0.5 + 0.5 * math.sin(t * 4)
        for k in range(4):
            ang = k * math.pi / 2 + 0.4
            D.line(c, [(x - 40 * s + 30 * s * math.cos(ang), y - 210 * s + 30 * s * math.sin(ang)),
                       (x - 40 * s + (50 + 20 * a) * s * math.cos(ang), y - 210 * s + (50 + 20 * a) * s * math.sin(ang))], 4, seed + 7 + k, (1, 1, 0.85))


WHEEL_COLS = [(0.93, 0.62, 0.25), (0.45, 0.6, 0.35), (0.5, 0.55, 0.8), (0.86, 0.4, 0.35), (0.7, 0.5, 0.75), (0.35, 0.65, 0.7)]


def wheel(c, x, y, r, labels, ang, seed):
    """The prize wheel (roleta) of the provas; ang = rotation in radians; the pointer is on top."""
    D.shape(c, [(x - 16, y + r + 120), (x + 16, y + r + 120), (x + 10, y), (x - 10, y)], (0.45, 0.33, 0.24), 3, seed)
    n = len(labels)
    for k, lab in enumerate(labels):
        a0 = ang + k * 2 * math.pi / n - math.pi / 2 - math.pi / n
        a1 = a0 + 2 * math.pi / n
        c.move_to(x, y); c.arc(x, y, r, a0, a1); c.close_path()
        c.set_source_rgb(*WHEEL_COLS[k % len(WHEEL_COLS)]); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        am = (a0 + a1) / 2
        c.save(); c.translate(x + 0.6 * r * math.cos(am), y + 0.6 * r * math.sin(am)); c.rotate(am + math.pi / 2)
        text(c, lab, 0, 10, fit_size(c, lab, 30, r * 0.62), INK); c.restore()
    D.shape(c, D.ell(x, y, 26, 26, 16), GOLD, 3, seed + 1)
    D.shape(c, [(x - 30, y - r - 40), (x + 30, y - r - 40), (x, y - r + 20)], RED, 3, seed + 2)


def envelope_prop(c, x, y, s, seed, opened=0.0, txt=""):
    """Zeca's sealed envelope; opened 0..1 lifts a card out of it with txt."""
    if opened > 0 and txt:
        cy = y - 60 * s - 160 * s * ease(opened)
        D.shape(c, [(x - 110 * s, cy - 70 * s), (x + 110 * s, cy - 70 * s), (x + 110 * s, cy + 70 * s), (x - 110 * s, cy + 70 * s)], PAPER, 3, seed + 3)
        for j, ln in enumerate(txt.split("|")):
            text(c, ln, x, cy - 10 * s + j * 46 * s, fit_size(c, ln, 40 * s, 200 * s), RED)
    D.shape(c, [(x - 130 * s, y - 85 * s), (x + 130 * s, y - 85 * s), (x + 130 * s, y + 85 * s), (x - 130 * s, y + 85 * s)], (0.96, 0.9, 0.72), 3, seed)
    flap = [(x - 130 * s, y - 85 * s), (x, y + (10 - 150 * opened) * s), (x + 130 * s, y - 85 * s)]
    D.line(c, flap, 3, seed + 1)
    if opened < 0.2:
        D.shape(c, D.ell(x, y + 5 * s, 24 * s, 24 * s, 14), RED, 2, seed + 2)
        text(c, "?", x, y + 18 * s, 34 * s, (1, 0.95, 0.85))


def bracket(c, pr, seed, u=1.0):
    """Full tournament chart (chave): pr = {"q": [[a, b, winner|None] x4], "s": [[a, b, w] x2], "f": [a, b, w], "title"}."""
    panel(c, 120, 70, 1800, 900, seed)
    text(c, pr.get("title", "A CHAVE DO TORNEIO"), W / 2, 140, 54, RED)
    def slot(x, y, name, state):
        col = {"win": (0.98, 0.85, 0.35), "out": (0.78, 0.76, 0.72), None: (0.98, 0.95, 0.85)}[state]
        D.shape(c, [(x, y), (x + 360, y), (x + 360, y + 62), (x, y + 62)], col, 3, seed + int(x + y))
        tc = (0.45, 0.42, 0.4) if state == "out" else INK
        text(c, name, x + 180, y + 44, fit_size(c, name, 32, 330), tc)
        if state == "out":
            D.line(c, [(x + 20, y + 31), (x + 340, y + 31)], 3, seed + int(x) + 7, (0.6, 0.2, 0.15))
    for k, (a, b, w) in enumerate(pr.get("q", [])):
        y = 200 + k * 175
        slot(180, y, a, None if not w else ("win" if w == a else "out"))
        slot(180, y + 72, b, None if not w else ("win" if w == b else "out"))
    for k, sm in enumerate(pr.get("s", [])):
        a, b, w = sm
        y = 285 + k * 350
        slot(700, y, a, None if not w else ("win" if w == a else "out"))
        slot(700, y + 72, b, None if not w else ("win" if w == b else "out"))
    f = pr.get("f")
    if f:
        a, b, w = f
        slot(1220, 460, a, None if not w else ("win" if w == a else "out"))
        slot(1220, 532, b, None if not w else ("win" if w == b else "out"))
    text(c, "QUARTAS", 360, 190, 30, (0.4, 0.36, 0.32)); text(c, "SEMIFINAIS", 880, 190, 30, (0.4, 0.36, 0.32))
    text(c, "FINAL", 1400, 190, 30, (0.4, 0.36, 0.32))
    trophy(c, 1690, 760, 0.8, seed + 900, 0.0, shine=False)


def draw_props(c, sh, t, dt, seed):
    for p in sh.get("props", []):
        k = p["p"]
        if k == "trophy":
            trophy(c, p["x"], p["y"], p.get("s", 1.0), seed + 800, t)
        elif k == "banner":
            banner(c, p["text"], p.get("x0", 500), p.get("x1", 1420), p.get("y", 120), seed + 810, t)
        elif k == "wheel":
            a0, a1 = p.get("spin", [0, 0])
            q = min(1.0, dt / p.get("dur", 2.5))
            ang = a0 + (a1 - a0) * (1 - (1 - q) ** 3)
            wheel(c, p["x"], p["y"], p.get("r", 230), p["labels"], ang, seed + 820)
        elif k == "envelope":
            op = p.get("open", 0.0)
            if p.get("open_at") is not None:
                op = max(0.0, min(1.0, (dt - p["open_at"]) / 0.8))
            envelope_prop(c, p["x"], p["y"], p.get("s", 1.0), seed + 830, op, p.get("text", ""))
        elif k == "bracket":
            bracket(c, p, seed + 840)
        elif k == "eggs":
            for j in range(p.get("n", 6)):
                ex = p["x"] + (j % 5) * 46 * p.get("s", 1.0) - 90 * p.get("s", 1.0); ey = p["y"] - (j // 5) * 30 * p.get("s", 1.0)
                D.shape(c, D.ell(ex, ey - 26 * p.get("s", 1.0), 22 * p.get("s", 1.0), 28 * p.get("s", 1.0), 14), (0.96, 0.92, 0.6), 2.4, seed + 850 + j)


HABS["arena"] = hab_arena


# ---------------------------------------------------------------- actors
_SIG = {}


def act(c, name, x, y, s, expr, seed, t, who=None, flip=False, rot=0.0, sq=0.0, kw=None):
    fn = getattr(DU, name)
    if name not in _SIG:
        _SIG[name] = set(inspect.signature(fn).parameters)
    kw = dict(kw or {})
    if "t" in _SIG[name]:
        kw.setdefault("t", t)
    lvl = min(1.0, CUR[1] * 1.15) if (who and CUR[0] == who) else 0.0
    c.save(); c.translate(x, y); c.rotate(rot)
    c.scale((-1 if flip else 1) * (1 + 0.6 * sq), 1 - sq)
    D.TALK = lvl if lvl > 0.12 else None
    try:
        e = expr
        if name == "hippo" and lvl > 0.22:
            e = "talk"
        fn(c, 0, 0, s, e, seed, **kw)
    finally:
        D.TALK = None
        c.restore(); c.new_path()


def draw_actor(c, a, t, dt, seed):
    n = a.get("herd", 1)
    for j in range(n):
        x = a["x"] + j * a.get("dx", 0) + (25 if j % 2 else 0) * (1 if n > 1 else 0)
        y = a["y"] + j * a.get("dy", 0) + (j % 3) * 14 * (1 if n > 1 else 0)
        kw = dict(a.get("kw", {}))
        rot, sq = a.get("rot", 0.0), 0.0
        if "from" in a:
            dur = a.get("dur", 0.7)
            q = dt / dur
            x0 = a["from"][0] + j * a.get("dx", 0); y0 = a["from"][1] + j * a.get("dy", 0)
            if q < 1:
                k = back_out(q) if a.get("overshoot", True) else ease(q)
                hop = a.get("hop", 0) * math.sin(math.pi * min(1.0, q))
                x, y = x0 + (x - x0) * k, y0 + (y - y0) * k - hop
                dirn = 1 if (a["x"] - a["from"][0]) >= 0 else -1
                rot += 0.18 * dirn * (1 if not a.get("flip") else -1) * math.sin(math.pi * min(1.0, q)) * (1 if a.get("tilt", True) else 0)
                kw.update(a.get("move_kw", {}))
            else:
                sq = 0.14 * max(0.0, 1 - (dt - dur) / 0.18) if (dt - dur) < 0.18 else 0.0
        who = a.get("who") if j == a.get("talker", 0) else None
        act(c, a["n"], x, y, a.get("s", 0.8) * (0.94 + 0.06 * (j % 2) if n > 1 else 1), a.get("e", "calm"), seed + 13 * j + a.get("seed", 0),
            t + 0.37 * j, who=who, flip=a.get("flip", False), rot=rot, sq=sq, kw=kw)


# ---------------------------------------------------------------- cards
def draw_card(c, cd, u, seed):
    side = cd.get("side", "right")
    x0, x1 = (1060, 1860) if side == "right" else (60, 860)
    if cd.get("wide"):
        x0, x1 = 260, 1660
    typ = cd.get("type", "bars")
    rows = cd.get("rows", []); items = cd.get("items", [])
    h = {"bars": 150 + 125 * len(rows), "big": 330 if cd.get("sub") else 260, "list": 150 + 72 * len(items)}[typ] + (46 if cd.get("src") else 0)
    y0 = 90
    pop = back_out(min(1.0, u * 5))
    c.save(); c.translate((x0 + x1) / 2, y0); c.scale(pop, pop); c.translate(-(x0 + x1) / 2, -y0)
    panel(c, x0, y0, x1, y0 + h, seed)
    mx = (x0 + x1) / 2
    text(c, cd["title"], mx, y0 + 70, fit_size(c, cd["title"], 50, x1 - x0 - 60), RED)
    if typ == "bars":
        for k, (lab, val, frac) in enumerate(rows):
            y = y0 + 120 + k * 125
            text(c, lab, x0 + 36, y + 22, fit_size(c, lab, 34, x1 - x0 - 72), INK, center=False)
            wmax = x1 - x0 - 300
            w = max(8, wmax * frac * ease(min(1.0, u * 3)))
            col = [(0.93, 0.62, 0.25), (0.45, 0.6, 0.35), (0.5, 0.5, 0.65), (0.7, 0.45, 0.35)][k % 4]
            D.shape(c, [(x0 + 36, y + 40), (x0 + 36 + w, y + 40), (x0 + 36 + w, y + 92), (x0 + 36, y + 92)], col, 3, seed + 1 + k)
            if u > 0.12:
                text(c, val, x0 + 50 + w, y + 80, fit_size(c, val, 38, 240), INK, center=False)
    elif typ == "big":
        text(c, cd["big"], mx, y0 + 190, fit_size(c, cd["big"], 110, x1 - x0 - 60), INK)
        if cd.get("sub"):
            for j, ln in enumerate(wrap(c, cd["sub"], 34, x1 - x0 - 70)[:2]):
                text(c, ln, mx, y0 + 250 + 40 * j, 34, (0.3, 0.28, 0.26))
    else:
        for k, it in enumerate(items):
            if u * 6 > k * 0.6:
                text(c, "• " + it, x0 + 36, y0 + 130 + 72 * k, fit_size(c, "• " + it, 38, x1 - x0 - 72), INK, center=False)
    if cd.get("src"):
        text(c, "Fonte: " + cd["src"], mx, y0 + h - 22, fit_size(c, "Fonte: " + cd["src"], 24, x1 - x0 - 50), (0.4, 0.36, 0.32), bold=False)
    c.restore()


def boom(c, txt, x, y, size, t, k, col=RED):
    if (t * 3 + k * 0.33) % 1 > 0.65:
        return
    c.save(); c.translate(x, y); c.rotate(-0.1 + 0.1 * k)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(txt)
    c.move_to(-e[4] / 2, 0); c.text_path(txt)
    c.set_source_rgb(1, 0.97, 0.85); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()


def chapter_card(c, ev, t, dt, seed):
    c.set_source_rgb(0.2, 0.22, 0.32); c.paint()
    for k in range(18):
        a = k * 2 * math.pi / 18 + t * 0.3
        c.move_to(W / 2, H / 2); c.line_to(W / 2 + 2400 * math.cos(a), H / 2 + 2400 * math.sin(a))
        c.line_to(W / 2 + 2400 * math.cos(a + 0.15), H / 2 + 2400 * math.sin(a + 0.15)); c.close_path()
        c.set_source_rgba(1, 0.9, 0.6, 0.08); c.fill()
    for a in ev.get("actors", []):
        draw_actor(c, a, t, dt, seed + 500)
    pop = back_out(min(1.0, dt / 0.5))
    c.save(); c.translate(560, 420); c.scale(pop, pop)
    D.shape(c, D.ell(0, 0, 170, 170, 40), GOLD, 5, seed)
    if ev.get("num"):
        text(c, str(ev["num"]), 0, 60, 190, RED)
    else:
        text(c, "?", 0, 60, 190, RED)
    c.restore()
    if dt > 0.25:
        label = ev.get("kicker", f"NÚMERO {ev['num']}" if ev.get("num") else "")
        if label:
            text(c, label, 560, 690, 54, (0.95, 0.92, 0.85))
        text(c, ev["title"], 560, 790, fit_size(c, ev["title"], 86, 980), GOLD)


# ---------------------------------------------------------------- timeline helpers
def envelope(wav):
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    hop = sr // FPS
    m = len(a) // hop
    rms = np.sqrt(np.mean(a[: m * hop].reshape(m, hop) ** 2, axis=1))
    return np.clip(rms / (np.percentile(rms[rms > 0.005], 90) + 1e-6), 0, 1.2)


def shots_of(tl):
    """[(t0, item)]: every line/event opens a shot; a line without "shot" keeps the previous shot (same t0)."""
    out = []
    for it in tl:
        if it.get("event") or it.get("shot"):
            out.append([it["start"] - (0.12 if out else 0.0), it])
    out[0][0] = 0.0
    return out


def chapters_of(tl):
    cur, res = None, []
    for it in tl:
        if it.get("event") == "chapter":
            cur = (it.get("num") or "?", it["title"])
        res.append(cur)
    return res


def caption(c, cur, t, onscreen):
    txt = cur["text"]
    if cur["who"] not in onscreen:
        txt = f"{NAMES.get(cur['who'], cur['who'].upper())}: {txt}"
    ls = wrap(c, txt, 44, W - 360)
    if len(ls) > 2:  # page by page, never cut
        u = (t - cur["start"]) / max(0.1, cur["end"] - cur["start"])
        n = math.ceil(len(ls) / 2)
        ls = ls[min(n - 1, int(u * n)) * 2:][:2]
    col = (0.2, 0.3, 0.55) if cur["who"] != "hoot" else (0.45, 0.2, 0.12)
    y0 = H - 40 - 56 * len(ls)
    c.set_source_rgba(*PAPER, 0.9); c.rectangle(150, y0 - 4, W - 300, 56 * len(ls) + 22); c.fill()
    for j, ln in enumerate(ls):
        text(c, ln, W / 2, y0 + 44 + 56 * j, 44, col)


class Renderer:
    def __init__(self, ep, tl, mix=None):
        self.ep, self.tl = ep, tl
        NAMES.update(ep.get("names_pt", {}))
        self.lines = [g for g in tl if g.get("who")]
        self.env = envelope(mix) if mix else None
        self.sh = shots_of(tl)
        self.chap = {id(it): ch for it, ch in zip(tl, chapters_of(tl))}
        self.total = tl[-1]["end"] + ep.get("tail", 4.0)
        self.ref = {}

    def frame(self, c, fi):
        global CUR
        t = fi / FPS
        boil = (fi // 3) % 3
        seed = 700 + 11 * boil
        i = max(k for k, (t0, _) in enumerate(self.sh) if t0 <= t + 1e-6)
        t0, it = self.sh[i]
        t1 = self.sh[i + 1][0] if i + 1 < len(self.sh) else self.total
        u = (t - t0) / max(0.1, t1 - t0); dt = t - t0
        cur = next((g for g in self.lines if g["start"] - 0.05 <= t <= g["end"] + 0.05), None)
        e = 0.0
        if cur is not None and self.env is not None:
            k0, k1 = int(cur["start"] * FPS), max(int(cur["start"] * FPS) + 1, int(cur["end"] * FPS))
            ref = self.ref.get(k0)
            if ref is None:
                seg = self.env[k0:k1]
                ref = self.ref[k0] = float(np.percentile(seg, 85)) if len(seg) else 1.0
            e = float(np.clip((self.env[fi] if fi < len(self.env) else 0.0) / max(ref, 0.05), 0, 1.2))
        elif cur is not None:  # stills / QA without audio: a fake syllable rhythm
            e = 0.8 if (t * 7) % 1 < 0.55 else 0.0
        CUR = (cur["who"] if cur else None, e)
        c.identity_matrix()
        c.set_source_rgb(*PAPER); c.paint()
        onscreen = set()
        if it.get("event") == "chapter":
            chapter_card(c, it, t, dt, seed)
        else:
            sh = it["shot"]
            shake = sh.get("shake", 0) * e + (3 if dt < 0.12 and i > 0 else 0)
            c.translate(random.uniform(-shake, shake), random.uniform(-shake, shake))
            if sh.get("scene", "studio") == "studio":
                z, cx, cy = STUDIO_CAMS[sh.get("cam", "wide")]
                z *= 1 + 0.03 * ease(u)
                c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
                studio(c, t, seed, self.chap.get(id(it)), sh.get("cam", "wide") == "wide")
                hosts(c, sh, seed); desk(c, seed)
                draw_props(c, sh, t, dt, seed)
                onscreen = {"wide": {"hoot", "zip"}, "both": {"hoot", "zip"}, "hoot": {"hoot"}, "zip": {"zip"}}[sh.get("cam", "wide")]
            else:
                zm = sh.get("zoom")
                if zm:
                    z = zm[0] + (zm[1] - zm[0]) * ease(u)
                    c.translate(zm[2], zm[3]); c.scale(z, z); c.translate(-zm[2], -zm[3])
                HABS[sh["scene"]](c, t, seed)
                if sh.get("trunk") is not None:
                    scratched_trunk(c, sh["trunk"], seed + 900)
                if sh.get("camtrap"):
                    fl = max(0.0, 1 - abs(dt - sh.get("flash_at", 0.8)) / 0.25) if sh.get("flash") else 0.0
                    camera_trap(c, sh["camtrap"], 880, seed + 950, 0.0)
                for a in sh.get("actors", []):
                    if a.get("front"):
                        continue
                    draw_actor(c, a, t, dt, seed)
                if sh.get("water") is not None:
                    front_water(c, sh["water"], t, seed + 960, *sh.get("water_x", [700, W + 20]))
                for a in sh.get("actors", []):
                    if a.get("front"):
                        draw_actor(c, a, t, dt, seed)
                draw_props(c, sh, t, dt, seed)
                for k, b in enumerate(sh.get("boom", [])):
                    boom(c, b[0], b[1], b[2], b[3] if len(b) > 3 else 70, t, k)
                if sh.get("camtrap") and sh.get("flash"):
                    c.set_source_rgba(1, 1, 0.95, 0.45 * fl); c.paint()
                onscreen = {a.get("who") for a in sh.get("actors", []) if a.get("who")}
            c.identity_matrix()
            if sh.get("card"):
                draw_card(c, sh["card"], u if sh.get("card_from_start", True) else u, seed + 70)
        # overlay: vignette, title at the start, chapter badge, captions, handle
        c.identity_matrix()
        g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.2, 0.15, 0.1, 0.25)
        c.set_source(g); c.paint()
        if t < self.ep.get("title_until", 0) and self.ep.get("title_card"):
            tc = self.ep["title_card"]
            panel(c, 560, 30, 1360, 190, 31)
            text(c, tc[0], W / 2, 100, fit_size(c, tc[0], 56, 760), INK)
            text(c, tc[1], W / 2, 165, fit_size(c, tc[1], 44, 760), RED)
        ch = self.chap.get(id(it))
        if ch and it.get("event") != "chapter" and it.get("shot", {}).get("scene", "studio") != "studio":
            badge = ch[1] if ch[0] == "?" else f"Nº {ch[0]} · {ch[1]}"
            c.set_source_rgba(0.2, 0.22, 0.32, 0.85); c.rectangle(30, 30, 330, 64); c.fill()
            text(c, badge, 195, 74, fit_size(c, badge, 32, 310), GOLD)
        ec = self.ep.get("end_card")
        if ec and t > self.tl[-1]["end"] + 0.6:  # end screen: room for YouTube's end-screen elements (last 5-20 s)
            pop = back_out(min(1.0, (t - self.tl[-1]["end"] - 0.6) / 0.5))
            c.save(); c.translate(W / 2, 920); c.scale(pop, pop); c.translate(-W / 2, -920)
            panel(c, 460, 830, 1460, 830 + 110 + 90 * (len(ec) - 1), 41, alpha=1.0)
            for j, ln in enumerate(ec):
                text(c, ln, W / 2, 910 + 90 * j, fit_size(c, ln, 64 if j == 0 else 52, 940), RED if j == 0 else INK)
            c.restore()
        if cur and not it.get("nocap"):
            caption(c, cur, t, onscreen)
        c.select_font_face("Comic Relief"); c.set_font_size(26); c.set_source_rgba(0.95, 0.92, 0.85, 0.75)
        c.move_to(W - 40 - c.text_extents(HANDLE)[4], 60); c.show_text(HANDLE)


def render_frames(ep_path, tl_path, mix, out, part, parts):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    R = Renderer(ep, tl, mix)
    n = int(R.total * FPS)
    part, parts = int(part), int(parts)
    a, b = n * part // parts, n * (part + 1) // parts
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    for fi in range(a, b):
        R.frame(c, fi)
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print("part", part, "frames", a, b)


def still(ep_path, tl_path, t, out):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    R = Renderer(ep, tl, None)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    R.frame(c, int(float(t) * FPS)); surf.write_to_png(out)


# ---------------------------------------------------------------- sound + assembly
def sfx_track(tl, total):
    n = int((total + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)
    spoken = [(it["start"], it["end"]) for it in tl if it.get("who")]
    out += MU.bed(total + 0.5, spoken, max(spoken[-1][1] + 0.3, total - 1.2))[:n]  # the music plays under the end screen

    def add(t0, sig, g):
        s0 = int(t0 * SR); e = min(n, s0 + len(sig))
        if 0 <= s0 < n:
            out[s0:e] += g * sig[: e - s0]
    lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731
    for t0, it in shots_of(tl)[1:]:
        L = int(0.3 * SR)
        add(max(0, t0 - 0.1), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.12)
        if it.get("event") == "chapter":
            add(t0 + 0.1, MU.jingle("final_feliz"), 0.35)
        sf = (it.get("shot") or {}).get("sfx")
        if sf == "tec":
            for k in range(10):
                L = int(0.05 * SR)
                add(t0 + 0.2 + k * 0.13, (lp(rng.standard_normal(L), 2) * np.exp(-np.arange(L) / SR / 0.01)).astype(np.float32), 0.35)
        elif sf == "splash":
            L = int(0.8 * SR)
            add(t0 + 0.2, (lp(rng.standard_normal(L), 6) * np.exp(-np.arange(L) / SR / 0.25)).astype(np.float32), 0.3)
        elif sf == "click":
            L = int(0.06 * SR)
            add(t0 + 0.75, (lp(rng.standard_normal(L), 2) * np.exp(-np.arange(L) / SR / 0.008)).astype(np.float32), 0.5)
        elif sf == "sad":
            add(t0 + 0.3, MU.jingle("plano_falha"), 0.4)
    add(tl[-1]["end"] + 0.3, MU.jingle("loop"), 0.5)
    return np.clip(out, -1, 1)


def chapter_marks(tl):
    marks = [(0.0, "Abertura")]
    for it in tl:
        if it.get("event") == "chapter":
            marks.append((max(0.0, it["start"] - 0.12), it.get("yt", it["title"].title())))
    return "\n".join(f"{int(s // 60):02d}:{int(s % 60):02d} {name}" for s, name in marks)


def assemble(ep_path, tl_path, mix, parts_dir, out):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    total = tl[-1]["end"] + ep.get("tail", 4.0)
    fx = Path(out).with_suffix(".sfx.wav")
    sig = sfx_track(tl, total)
    with wave.open(str(fx), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((sig * 32767).astype(np.int16).tobytes())
    parts = sorted(Path(parts_dir).glob("part_*.mp4"), key=lambda p: int(p.stem.split("_")[1]))
    lst = Path(parts_dir) / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(mix), "-i", str(fx),
                    "-filter_complex", "[1:a]apad=pad_dur=6[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", str(out)], check=True)
    Path(out).with_name(Path(out).stem.replace("_pt", "") + "_chapters.txt").write_text(chapter_marks(tl) + "\n")
    print("assembled", out, f"{total:.1f}s", len(parts), "parts")


# ---------------------------------------------------------------- thumbnails (MINIATURA EM TESTE)
def thumbs(ep_path, out_dir):
    """3 thumbnails 1280x720 (rendered at 1920x1080 and scaled) from the episode's "thumbs" list; each entry is a shot
    spec + "text" [line1, line2] + optional "bg" colour. The three must change ONE thing each (owner, 21/12/2026)."""
    ep = json.loads(Path(ep_path).read_text())
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    for k, th in zip("abc", ep["thumbs"]):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        global CUR
        CUR = (None, 0.0)
        HABS[th["scene"]](c, 1.0, 700)
        if th.get("bg"):
            c.set_source_rgba(*th["bg"], 0.35); c.paint()
        for a in th.get("actors", []):
            draw_actor(c, a, 1.0, 5.0, 700)
        draw_props(c, th, 1.0, 5.0, 700)
        for j, ln in enumerate(th["text"]):
            c.save(); c.translate(th.get("tx", 1400), 290 + j * 190)
            c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            size = fit_size(c, ln, 170, th.get("tw", 900)); c.set_font_size(size)
            e = c.text_extents(ln); c.move_to(-e[4] / 2, 0); c.text_path(ln)
            c.set_source_rgb(0.1, 0.08, 0.08); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
            c.set_source_rgb(*(GOLD if j == 0 else (1, 1, 1))); c.fill(); c.restore()
        png = out_dir / f"_thumb_{k}.png"; surf.write_to_png(str(png))
        jpg = out_dir / f"{ep['slug']}_thumb_{k}.jpg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-vf", "scale=1280:720", "-q:v", "2", str(jpg)], check=True)
        png.unlink()
        print("thumb", jpg)


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    {"frames": render_frames, "assemble": assemble, "thumbs": thumbs, "still": still}[cmd](*args)

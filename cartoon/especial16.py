#!/usr/bin/env python3
"""Geladeira da Vó — HORIZONTAL renderer (1920x1080) for the long SPECIAL episodes.

Owner, 25/12/2026 18:16: "nunca use no vídeo longo trechos dos Shorts, que seja um episódio especial que complemente os
Shorts [...] a história com reviravoltas, com mais animação, com investigação". So the long video is a NEW story drawn
natively at 16:9 (never Shorts inside a frame). Built 25/12/2026 for "A Ceia da Vó" (the night of the ceia).

Same world as the Shorts: the approved v2 cast (render2d/E.FN: design_b + design_cast), the same 3D sets built in depth
(cozinha = scene_test.draw_set, sala = episode_v2.draw_room, quarto = render2d.draw_quarto, geladeira =
episode_fridge.draw_fridge, widened for 16:9), the same voices (voices.py, cast.json) and the same lip-sync rule (the
mouth follows the loudness of the line, normalised per line). What is new: wide sets with several characters moving at
once, a Christmas dinner table ("mesa"), the Christmas tree in the sala, night windows with fireworks, the clock badge
(countdown to midnight), chapter cards, YouTube chapter timestamps and the 3 test thumbnails.

Everything is DATA in the episode JSON (cartoon/especial/<slug>.json). Every line / event may carry:
  "shot":  {"scene": "mesa"|"cozinha"|"sala"|"quarto"|"fridge", "cam": "wide"|"close"|"medium"|"xclose"|"two"|
            [x, h, horizon, z0], "on": name, "on2": name, "pov": [humans at the fridge door], "fx": [...], "zoom": k,
            "move": "push"|"pull"|"still"|"pan"}           (scene persists; cam is automatic when omitted)
  "stage": {name: [X, Z] | [X, Y, Z]}   instant placement in the shot's scene (the actor is now there)
  "move":  {name: [X, Z] | [X, Y, Z]}   the actor walks there during this line (body tilted, overshoot, squash)
  "leave": [names]                       the actor is no longer in this scene
  "mood":  {name: mood}                  reaction of the others (the speaker's mood comes from "tone")
  "acao":  render2d actions (SHOTS.md "Ações"): entrar/sair/ir_ate/apontar/abracar/segurar_mao/soltar/ameacar/
           esconder/aparecer/pular/tremer/cair/luz/flagra/apagar/abrir/fechar ("alvo" may be a world point [X, Y, Z])
  "set":   {"toalha": true, "trilha": true, "noite": true, ...}   persistent set flags of the scene
  "clock": "23:41"                       the countdown badge (persists)
  "sfx":   "sting"|"meianoite"|"tick"|"run"
Events: {"event": "chapter", "dur": s, "num": n|null, "title", "yt", "clock", "actors": [[name, x, y, s, mood], ...]}
        {"event": "beat", "dur": s, ...shot/stage/move/acao}  (a silent action moment)

    python cartoon/especial16.py frames <episode.json> <timeline.json> <mix.wav> <out.mp4> <part> <parts>
    python cartoon/especial16.py assemble <episode.json> <timeline.json> <mix.wav> <parts_dir> <out.mp4>
    python cartoon/especial16.py thumbs <episode.json> <out_dir>
    python cartoon/especial16.py still <episode.json> <timeline.json> <t> <out.png>     (QA of one frame)
    python cartoon/especial16.py faketl <episode.json> <out_timeline.json>              (estimated timing, no TTS)
    python cartoon/especial16.py check <episode.json> <timeline.json>                   (every speaker on screen)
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
import design_b as D  # noqa: E402
import scene_test as ST  # noqa: E402
import episode_v2 as E  # noqa: E402
import episode_fridge as FR  # noqa: E402
import render2d as R  # noqa: E402
import music2d as MU  # noqa: E402
from scene_test import Cam, lerp, ease  # noqa: E402

W, H, FPS, SR = 1920, 1080, 24, 44100
F = 1250.0
for _m in (ST, E, FR, R):  # the sets were written for the vertical frame: same world, wider lens
    _m.W, _m.H = W, H
ST.F = F
R.F = F
FR.XL, FR.XR = -2.5, 2.5   # a wider fridge so the 16:9 frame is all fridge (more room on the shelves)
HUMANS = set(R.HUMANS) | {"tia", "vomoderna", "vizinha", "mae", "pai", "vovo"}
RED, INK, PAPER, GOLD = (0.6, 0.14, 0.12), D.INK, D.PAPER, (0.98, 0.85, 0.35)
HANDLE = "@geladeiradavo"
CUR = (None, 0.0)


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


def panel(c, x0, y0, x1, y1, seed, alpha=0.95, col=(0.98, 0.95, 0.85)):
    c.set_source_rgba(*col, alpha); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    D.line(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 4, seed, closed=True)


# ---------------------------------------------------------------- scenes (world coordinates, metres)
TABLE = dict(x0=-1.95, x1=1.95, z0=6.15, z1=7.15, y=0.82)
TREE = (-3.0, 7.55)  # sala: X, Z
WIDE = {  # camera presets (x, h, horizon, z0)
    "mesa": (0.1, 1.45, 430, 1.5), "cozinha": (0.4, 1.5, 470, 1.2), "sala": (-0.4, 1.3, 470, 0.0),
    "quarto": (0.0, 1.25, 470, 0.6), "fridge": (0.0, 1.05, 470, -1.05),
}
SHELF = {"top": FR.TOP, "mid": FR.MID, "bot": 0.0}
SCALE = {"fridge": 1.6, "mesa": 0.78}  # the food is drawn bigger inside the wide 16:9 fridge (cartoon licence: the shelves stay readable)


def size(n, sc):
    return R.size_of(n, {}) * (1.0 if n in HUMANS else SCALE.get(sc, 1.0))


def wh(n, sc):
    return R.world_h(n, size(n, sc))


def night_window(c, cam, t, seed, fireworks=0.0):
    """The kitchen window at night (over the set's daylight window), stars, the moon, fireworks at midnight."""
    wx, wy = cam.p(-0.6, 3.6, ST.WALL_Z); sc = cam.scale(ST.WALL_Z)
    w, h = 1.6 * sc, 1.3 * sc
    D.shape(c, [(wx, wy), (wx + w, wy), (wx + w, wy + h), (wx, wy + h)], (0.1, 0.13, 0.28), 3, seed + 70)
    r = random.Random(5)
    for k in range(14):
        c.new_path(); c.set_source_rgba(1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 3 + k))
        c.arc(wx + r.uniform(0.05, 0.95) * w, wy + r.uniform(0.05, 0.9) * h, max(1.2, 0.012 * sc), 0, 7); c.fill()
    c.new_path(); c.set_source_rgba(1, 0.97, 0.85, 0.95); c.arc(wx + 0.75 * w, wy + 0.28 * h, 0.09 * sc, 0, 7); c.fill()
    if fireworks > 0:
        for k in range(4):
            ph = (t * 0.9 + k * 0.27) % 1.0
            fx, fy = wx + (0.2 + 0.2 * k) * w, wy + (0.25 + 0.12 * (k % 2)) * h
            col = [(1, 0.4, 0.4), (1, 0.9, 0.4), (0.5, 0.9, 1), (0.8, 0.5, 1)][k]
            for j in range(12):
                a = j * math.pi / 6
                rr = ph * 0.32 * w
                c.new_path(); c.set_source_rgba(*col, (1 - ph) * fireworks)
                c.arc(fx + rr * math.cos(a), fy + rr * math.sin(a), max(1.5, 0.018 * sc), 0, 7); c.fill()
    D.line(c, [(wx + w / 2, wy), (wx + w / 2, wy + h)], 2.5, seed + 71)


def garland(c, cam, t, seed, z, y, x0, x1, sag=0.25):
    """A pisca-pisca garland across a wall (bulbs blink in turns)."""
    pts = [(x0 + (x1 - x0) * k / 40, y - sag * math.sin(math.pi * ((k % 10) / 10))) for k in range(41)]
    D.line(c, [cam.p(px, py, z) for px, py in pts], 2, seed, (0.2, 0.35, 0.2), 0.3)
    s = cam.scale(z)
    for k in range(0, 41, 2):
        px, py = pts[k]
        x, yy = cam.p(px, py - 0.04, z)
        on = (k // 2 + int(t * 3)) % 3 != 0
        col = [(0.95, 0.3, 0.3), (0.98, 0.85, 0.3), (0.4, 0.75, 0.95), (0.5, 0.85, 0.45)][(k // 2) % 4]
        if on:
            c.new_path(); c.set_source_rgba(*col, 0.28); c.arc(x, yy, 0.07 * s, 0, 7); c.fill()
        D.shape(c, D.ell(x, yy, 0.025 * s, 0.035 * s, 10), col if on else (0.55, 0.55, 0.5), 1.5, seed + k, amp=0.3)


def drops(c, cam, pts, seed, s_=1.0):
    """The trail of gravy drops on the floor (world points X, Z)."""
    for k, (X, Z) in enumerate(pts):
        if Z - cam.z0 < 0.4:
            continue
        x, y = cam.p(X, 0.0, Z); sc = cam.scale(Z)
        D.shape(c, D.ell(x, y, 0.07 * sc * s_, 0.025 * sc * s_, 12), (0.55, 0.32, 0.14), 1.6, seed + k, amp=0.3)


TRAILS = {
    "mesa": [(2.9 - k * 0.55, 11.5 - k * 0.42) for k in range(13)],
    "cozinha": [(2.9 - k * 0.55, 11.5 - k * 0.42) for k in range(13)],
    "sala": [(4.2 - k * 0.5, 4.6 + k * 0.28) for k in range(12)],
    "quarto": [(-3.6 + k * 0.38, 4.9 + k * 0.2) for k in range(10)],
}


def table_prop(c, cam, t, seed, toalha=False, travessa=None):
    """The Christmas dinner table (front face + top), drawn as an actor so the depth order works: people behind it are
    cut at the waist, food stands on it."""
    x0, x1, z0, z1, y = TABLE["x0"], TABLE["x1"], TABLE["z0"], TABLE["z1"], TABLE["y"]
    if z0 - cam.z0 < 0.3:
        return
    p = cam.p
    for lx, lz in ((x0 + 0.15, z0 + 0.1), (x1 - 0.15, z0 + 0.1)):
        D.line(c, [p(lx, y, lz), p(lx, 0, lz)], max(2.0, cam.scale(lz) * 0.05), seed + 1, (0.45, 0.32, 0.22))
    top = [p(x0, y, z1), p(x1, y, z1), p(x1, y, z0), p(x0, y, z0)]
    cloth_col = (0.99, 0.98, 0.95) if toalha else (0.97, 0.94, 0.9)
    D.shape(c, top, cloth_col, 3.5, seed + 2)
    drop = 0.34
    front = [p(x0 - 0.04, y, z0), p(x1 + 0.04, y, z0), p(x1 + 0.04, y - drop, z0)] + \
            [p(x1 - (x1 - x0 + 0.08) * k / 16, y - drop - (0.04 if k % 2 else 0.0), z0) for k in range(1, 16)] + [p(x0 - 0.04, y - drop, z0)]
    D.shape(c, front, cloth_col, 3.5, seed + 3)
    if toalha:  # the embroidered Christmas tablecloth: red cross-stitch border, little stars and holly
        for k in range(1, 30):
            xx = x0 + (x1 - x0) * k / 30
            a, b = p(xx - 0.03, y - 0.08, z0 - 0.001), p(xx + 0.03, y - 0.14, z0 - 0.001)
            D.line(c, [a, b], 2.2, seed + 10 + k, (0.8, 0.15, 0.15)); D.line(c, [(a[0], b[1]), (b[0], a[1])], 2.2, seed + 40 + k, (0.8, 0.15, 0.15))
        for k in range(5):
            xx = x0 + 0.4 + k * (x1 - x0 - 0.8) / 4
            hx, hy = p(xx, y - 0.24, z0 - 0.001); s = cam.scale(z0)
            D.shape(c, D.ell(hx - 0.04 * s, hy, 0.045 * s, 0.022 * s, 10), (0.2, 0.55, 0.25), 1.5, seed + 70 + k)
            D.shape(c, D.ell(hx + 0.04 * s, hy, 0.045 * s, 0.022 * s, 10), (0.2, 0.55, 0.25), 1.5, seed + 75 + k)
            D.shape(c, D.ell(hx, hy - 0.01 * s, 0.022 * s, 0.022 * s, 8), (0.85, 0.15, 0.15), 1.2, seed + 80 + k)
        D.line(c, [p(x0, y - 0.04, z0 - 0.001), p(x1, y - 0.04, z0 - 0.001)], 2, seed + 90, (0.8, 0.15, 0.15), 0.4)
    else:  # the everyday checked cloth
        for k in range(1, 14):
            xx = x0 + (x1 - x0) * k / 14
            D.line(c, [p(xx, y, z0), p(xx, y - drop, z0)], 3, seed + 10 + k, (0.82, 0.36, 0.32), 0.3)
        D.line(c, [p(x0, y - drop / 2, z0), p(x1, y - drop / 2, z0)], 3, seed + 30, (0.82, 0.36, 0.32), 0.3)
    # plates, glasses, the farofa bowl and two candles (the food characters stand on the table themselves)
    for k, xx in enumerate((-1.6, -0.55, 0.55, 1.15)):
        cx, cy = p(xx, y, z0 + 0.22); s = cam.scale(z0 + 0.22)
        D.shape(c, D.ell(cx, cy, 0.17 * s, 0.045 * s, 18), (0.97, 0.97, 0.98), 2, seed + 100 + k)
        D.shape(c, D.ell(cx, cy, 0.1 * s, 0.026 * s, 14), (0.92, 0.92, 0.94), 1.4, seed + 110 + k)
    for k, xx in enumerate((-1.82, 1.85)):
        cx, cy = p(xx, y, z0 + 0.12); s = cam.scale(z0 + 0.12)
        D.shape(c, [(cx - 0.02 * s, cy), (cx + 0.02 * s, cy), (cx + 0.02 * s, cy - 0.22 * s), (cx - 0.02 * s, cy - 0.22 * s)], (0.97, 0.95, 0.88), 1.5, seed + 120 + k)
        fl = 1 + 0.15 * math.sin(t * 9 + k)
        c.new_path(); c.set_source_rgba(1, 0.85, 0.4, 0.25); c.arc(cx, cy - 0.25 * s, 0.07 * s, 0, 7); c.fill()
        D.shape(c, D.ell(cx, cy - 0.25 * s, 0.014 * s, 0.03 * s * fl, 8), (1, 0.75, 0.3), 1.2, seed + 124 + k)
    bx, by = p(-1.05 if travessa else 0.15, y, z1 - 0.35); s = cam.scale(z1 - 0.35)
    D.shape(c, D.smooth([(bx - 0.2 * s, by - 0.12 * s), (bx - 0.16 * s, by), (bx + 0.16 * s, by), (bx + 0.2 * s, by - 0.12 * s)], 3), (0.85, 0.82, 0.78), 2, seed + 130)
    D.shape(c, D.ell(bx, by - 0.12 * s, 0.2 * s, 0.05 * s, 16), (0.88, 0.7, 0.4), 1.8, seed + 131)
    if travessa:  # the peru's platter waiting in the middle
        tx, ty = p(travessa, y, z0 + 0.5); s = cam.scale(z0 + 0.5)
        D.shape(c, D.ell(tx, ty, 0.42 * s, 0.07 * s, 24), (0.92, 0.92, 0.95), 2.4, seed + 140)


def tree_prop(c, cam, t, seed):
    """The Christmas tree of the sala (cone of branches, blinking lights, star on top)."""
    X, Z = TREE
    if Z - cam.z0 < 0.4:
        return
    p = cam.p; s = cam.scale(Z)
    bx, by = p(X, 0, Z)
    D.shape(c, [(bx - 0.18 * s, by), (bx + 0.18 * s, by), (bx + 0.14 * s, by - 0.3 * s), (bx - 0.14 * s, by - 0.3 * s)], (0.75, 0.3, 0.25), 2.5, seed)
    for k, (yy, ww) in enumerate(((0.3, 0.75), (0.85, 0.6), (1.35, 0.45), (1.8, 0.3))):
        y0 = by - yy * s
        D.shape(c, [(bx - ww * s, y0), (bx + ww * s, y0), (bx, y0 - 0.75 * s)], (0.2, 0.48, 0.26), 3, seed + 1 + k)
        for j in range(7):
            f = (j + 0.5) / 7
            lx, ly = bx + (f - 0.5) * 2 * ww * s * 0.8, y0 - 0.12 * s - 0.05 * s * math.sin(j)
            on = (j + k + int(t * 2.5)) % 3 != 0
            col = [(0.95, 0.3, 0.3), (0.98, 0.85, 0.3), (0.4, 0.75, 0.95)][(j + k) % 3]
            if on:
                c.new_path(); c.set_source_rgba(*col, 0.3); c.arc(lx, ly, 0.06 * s, 0, 7); c.fill()
            D.shape(c, D.ell(lx, ly, 0.03 * s, 0.03 * s, 10), col if on else (0.5, 0.5, 0.45), 1.5, seed + 10 + j + 7 * k, amp=0.3)
    sx, sy = bx, by - 2.6 * s
    pts = [(sx + (0.16 if q % 2 == 0 else 0.07) * s * math.sin(q * math.pi / 5), sy - (0.16 if q % 2 == 0 else 0.07) * s * math.cos(q * math.pi / 5)) for q in range(10)]
    c.new_path(); c.set_source_rgba(1, 0.9, 0.4, 0.25 + 0.1 * math.sin(t * 3)); c.arc(sx, sy, 0.3 * s, 0, 7); c.fill()
    D.shape(c, pts, GOLD, 2.5, seed + 60)


def travessa_vazia(c, cam, X, Y, Z, seed):
    """The peru's empty platter on the fridge shelf (only a puddle of gravy left)."""
    x, y = cam.p(X, Y, Z); s = cam.scale(Z) * SCALE["fridge"]
    D.shape(c, D.ell(x, y - 0.02 * s, 0.5 * s, 0.08 * s, 26), (0.93, 0.93, 0.96), 2.6, seed)
    D.shape(c, D.ell(x, y - 0.03 * s, 0.36 * s, 0.05 * s, 20), (0.88, 0.88, 0.92), 1.6, seed + 1)
    D.shape(c, D.ell(x + 0.08 * s, y - 0.035 * s, 0.13 * s, 0.025 * s, 14), (0.58, 0.34, 0.15), 1.4, seed + 2)


def toalha_wrap(c, x, yb, s, seed, t):
    """The old embroidered tablecloth wrapped around the peru (white, red cross-stitch, hanging to the floor)."""
    k = s * 300
    cloth = D.smooth([(x - 0.66 * k, yb - 0.05 * k), (x - 0.58 * k, yb - 0.24 * k), (x - 0.1 * k, yb - 0.16 * k), (x + 0.5 * k, yb - 0.26 * k),
                      (x + 0.7 * k, yb - 0.05 * k), (x + 0.86 * k, yb + 0.3 * k), (x + 0.2 * k, yb + 0.14 * k), (x - 0.7 * k, yb + 0.14 * k)], 5)
    D.shape(c, cloth, (0.99, 0.98, 0.95), 3, seed)
    for j in range(9):
        xx = x - 0.55 * k + j * 0.14 * k; yy = yb + 0.02 * k
        D.line(c, [(xx - 0.02 * k, yy - 0.02 * k), (xx + 0.02 * k, yy + 0.02 * k)], 2, seed + 1 + j, (0.8, 0.15, 0.15))
        D.line(c, [(xx - 0.02 * k, yy + 0.02 * k), (xx + 0.02 * k, yy - 0.02 * k)], 2, seed + 20 + j, (0.8, 0.15, 0.15))
    D.shape(c, D.ell(x + 0.35 * k, yb - 0.12 * k, 0.05 * k, 0.03 * k, 10), (0.2, 0.55, 0.25), 1.4, seed + 40)
    D.shape(c, D.ell(x + 0.43 * k, yb - 0.13 * k, 0.05 * k, 0.03 * k, 10), (0.2, 0.55, 0.25), 1.4, seed + 41)
    D.shape(c, D.ell(x + 0.39 * k, yb - 0.15 * k, 0.025 * k, 0.025 * k, 8), (0.85, 0.15, 0.15), 1.2, seed + 42)


def draw_set(c, cam, t, seed, sc, flags):
    if sc in ("mesa", "cozinha"):
        ST.draw_set(c, cam, seed)
        night_window(c, cam, t, seed, flags.get("fogos", 0.0))
        garland(c, cam, t, seed + 300, ST.WALL_Z - 0.05, 3.9, -3.6, 4.6)
    elif sc == "sala":
        E.CLOCK = {"time": flags["relogio"], "run": bool(flags.get("relogio_anda", True))} if flags.get("relogio") else None
        E.draw_room(c, cam, t, seed)
        E.CLOCK = None
        garland(c, cam, t, seed + 300, E.WALL - 0.05, 3.0, -4.6, 4.6, 0.2)
    elif sc == "quarto":
        R.draw_quarto(c, cam, t, seed)
    else:
        FR.HIDE_PROPS = {"leite", "pudim", "manteiga", "pote2"}
        FR.draw_fridge(c, cam, t, seed, {}, 0)
    if flags.get("trilha") and sc in TRAILS:
        drops(c, cam, TRAILS[sc], seed + 500, 1.8)


# ---------------------------------------------------------------- direction: one shot per timeline item
MOVE_T = {"walk": 0.9, "run": 0.6, "slide": 0.45, "hop": 0.45}


def _acts(it):
    a = it.get("acao") or []
    return [a] if isinstance(a, dict) else list(a)


def _xyz(v, sc, cur=None):
    if len(v) == 3:
        return tuple(float(q) for q in v)
    return (float(v[0]), 0.0, float(v[1]))  # [X, Z] = standing on the floor


def _wid(n, sc="mesa"):
    return wh(n, sc) * 0.75


def mood_of(tone):
    return R.mood_of(tone)


def direct(ep, tl):
    src = {i: l for i, l in enumerate(ep["lines"])}
    st = {}          # scene -> {"pos": {}, "here": set(), "hide": {}, "hold": {}, "open": {}, "flags": {}, "flip": {}}
    shots = []
    scene, clock, chap = ep.get("scene", "mesa"), ep.get("clock", ""), None
    prev_spk = None
    for i, it0 in enumerate(tl):
        it = dict(src.get(i, {}), **it0)
        for k in ("shot", "stage", "move", "acao", "leave", "mood", "set", "sfx"):  # the script's current staging wins
            if k in src.get(i, {}):
                it[k] = src[i][k]
            elif k in it and i in src:
                it.pop(k)
        sh = dict(it.get("shot") or {})
        scene = sh.get("scene", scene)
        S = st.setdefault(scene, {"pos": {}, "here": set(), "hide": {}, "hold": {}, "open": {}, "flags": {}, "flip": {}})
        clock = it.get("clock", clock)
        if it.get("event") == "chapter":
            chap = (it.get("num"), it.get("title", ""))
        s = {"i": i, "t0": 0.0 if i == 0 else it["start"] - 0.1, "scene": scene, "clock": clock, "chap": chap,
             "fx": list(sh.get("fx", [])), "react": dict(it.get("mood") or {}), "anim": {}, "point": {}, "threat": {},
             "event": it.get("event"), "item": it, "pov": sh.get("pov", []), "sfx": it.get("sfx")}
        S["flags"].update(it.get("set") or {})
        p0 = dict(S["pos"])
        how = {}
        for n in it.get("leave") or []:  # first: who is no longer here (a "stage" in the same line may bring him back)
            S["here"].discard(n); S["hide"].pop(n, None); S["hold"].pop(n, None)
        for n, v in (it.get("stage") or {}).items():
            S["pos"][n] = _xyz(v, scene, S["pos"].get(n)); p0[n] = S["pos"][n]; S["here"].add(n)
        for n, v in (it.get("move") or {}).items():
            S["pos"][n] = _xyz(v, scene, S["pos"].get(n)); how[n] = "walk"; S["here"].add(n)
        gone_after = set()
        for a in _acts(it):
            tipo = a.get("tipo", "")
            q = a.get("quem") or it.get("who")
            o = a.get("alvo") or a.get("com") or a.get("atras")
            if tipo == "entrar":
                x, y, z = S["pos"].get(q, (0.0, 0.0, 5.0))
                sd = -1 if a.get("de", "esquerda") == "esquerda" else 1
                p0[q] = (x + sd * 6.0, y, z); how[q] = "run" if a.get("correndo") else "walk"; S["here"].add(q)
            elif tipo == "sair" and q in S["pos"]:
                x, y, z = S["pos"][q]
                sd = -1 if a.get("para", "direita") == "esquerda" else 1
                S["pos"][q] = (x + sd * 6.5, y, z); how[q] = "run" if a.get("correndo") else "walk"; gone_after.add(q)
            elif tipo == "ir_ate":
                if isinstance(o, list):
                    S["pos"][q] = _xyz(o, scene, S["pos"].get(q))
                elif o in S["pos"]:
                    ox, oy, oz = S["pos"][o]; sd = 1 if S["pos"][q][0] >= ox else -1
                    S["pos"][q] = (ox + sd * (_wid(q, scene) + _wid(o, scene)) * 0.5, S["pos"][q][1], oz - 0.02)
                how[q] = "walk"
            elif tipo in ("abracar", "segurar_mao") and o in S["pos"]:
                ox, oy, oz = S["pos"][o]; sd = 1 if S["pos"][q][0] >= ox else -1
                S["pos"][q] = (ox + sd * (_wid(q, scene) + _wid(o, scene)) * 0.42, S["pos"][q][1], oz - 0.03); how[q] = "slide"
                S["hold"][q] = (o, "mao" if tipo == "segurar_mao" else "abraco")
            elif tipo == "soltar":
                S["hold"].pop(q, None)
            elif tipo == "ameacar" and o in S["pos"]:
                ox, oy, oz = S["pos"][o]; sd = 1 if S["pos"][q][0] >= ox else -1
                S["pos"][q] = (ox + sd * (_wid(q, scene) + _wid(o, scene)) * 0.5, S["pos"][q][1], oz - 0.03); how[q] = "slide"
                s["threat"][q] = o; s["react"].setdefault(o, "scared")
            elif tipo == "apontar":
                s["point"][q] = o
            elif tipo == "esconder" and o in S["pos"]:
                ox, oy, oz = S["pos"][o]
                S["hide"][q] = (o, S["pos"].get(q)); S["pos"][q] = (ox + 0.05, oy, oz + 0.32); how[q] = "hop"
            elif tipo in ("aparecer", "voltar"):
                h_ = S["hide"].pop(q, None)
                if h_ and h_[1]:
                    S["pos"][q] = h_[1]
                elif q in S["pos"]:
                    x, y, z = S["pos"][q]; S["pos"][q] = (x + 0.75, y, z - 0.45)
                how[q] = "hop"
            elif tipo in ("pular", "tremer", "cair"):
                s["anim"][q] = {"pular": "jump", "tremer": "shake", "cair": "fall"}[tipo]
            elif tipo in ("luz", "flagra"):
                s["fx"] += ["flash"]
            elif tipo == "apagar":
                s["fx"] += ["dark"]
            elif tipo in ("abrir", "fechar"):
                S["open"][q] = 1 if tipo == "abrir" else 0
                if tipo == "abrir":
                    s["anim"][q] = "shake"
        s["mv"] = {n: (p0.get(n, S["pos"][n]), S["pos"][n], how.get(n, "walk")) for n in S["pos"]}
        s["here"] = set(S["here"]); s["hide"] = dict(S["hide"]); s["hold"] = dict(S["hold"])
        s["open"] = dict(S["open"]); s["flags"] = dict(S["flags"])
        S["here"] -= gone_after
        s["gone_end"] = gone_after
        who = it.get("who")
        if who:
            s["on"] = who; s["mood"] = mood_of(it.get("tone", ""))
        cam = sh.get("cam")
        if cam is None and it.get("event") != "chapter":
            intense = any(k in (it.get("tone") or "").lower() for k in R.INTENSE)
            if not who:
                cam = "wide"
            elif i == 0 or (shots and shots[-1]["scene"] != scene):
                cam = "wide"
            elif intense:
                cam = "xclose"
            elif prev_spk and prev_spk != who and prev_spk in S["here"] and len(shots) % 4 == 3:
                cam = "two"; s["on2"] = prev_spk
            else:
                cam = ["close", "medium", "close", "wide"][len(shots) % 4] if who not in HUMANS else ["close", "medium", "close", "medium"][len(shots) % 4]
        s["cam"] = cam
        for k in ("on", "on2", "zoom", "move_cam", "aim"):
            if k in sh:
                s[k] = sh[k]
        if s["cam"] == "two" and not s.get("on2"):
            others = [n for n in S["here"] if n != s.get("on")]
            if prev_spk in others:
                s["on2"] = prev_spk
            elif others and s.get("on") in S["pos"]:
                s["on2"] = min(others, key=lambda n: abs(S["pos"][n][0] - S["pos"][s["on"]][0]))
        s["move"] = sh.get("move", "push" if s["cam"] in ("wide", "close") else ("still" if s["cam"] == "xclose" else "pull"))
        if who:
            prev_spk = who
        shots.append(s)
    return shots


def staged(s, n, t):
    """Position of actor n at time t of shot s + lean + squash (fast move, body tilted, overshoot, squash, still)."""
    p0, p1, how = s["mv"].get(n, (None, None, "walk"))
    if p1 is None:
        return None
    if p0 == p1:
        return p1[0], p1[1], p1[2], 0.0, 0.0
    dist = math.dist(p0, p1)
    T = MOVE_T.get(how, 0.6) * max(0.7, min(2.2, 0.45 + 0.28 * dist))
    r = (t - s["t0"] - 0.05) / T
    d = 1 if p1[0] > p0[0] else -1
    if r <= 0:
        return p0[0], p0[1], p0[2], 0.0, 0.0
    if r < 1:
        q = 1 - (1 - r) ** 2.2
        X, Y, Z = (lerp(p0[k], p1[k], q) for k in range(3))
        steps = max(2, round(dist * (4 if how == "walk" else 5)))
        if how in ("walk", "run"):
            Y += abs(math.sin(math.pi * r * steps)) * (0.06 if how == "walk" else 0.1)
            return X, Y, Z, (0.14 if how == "walk" else 0.24) * d + 0.1 * math.sin(math.pi * r * steps), 0.0
        if how == "hop":
            Y += 0.2 * math.sin(math.pi * r)
            return X, Y, Z, 0.35 * d * (1 - r), -0.12 * math.sin(math.pi * r)
        return X, Y, Z, 1.0 * d * (1 - r) ** 1.5, 0.0
    post = (r - 1) * T
    return p1[0], p1[1], p1[2], 0.16 * d * math.exp(-post * 5) * math.cos(post * 13), 0.2 * math.exp(-post * 11)


def face_y(n, Y, sc):
    h = wh(n, sc)
    return Y + h * (0.8 if n in HUMANS else R.FACE_Y.get(n, 0.55)), h


def frame_cam(s, pos, u):
    sc = s["scene"]
    kind, mv = s["cam"], s.get("move", "still")
    k_mv = {"push": lerp(1.08, 0.94, ease(u)), "pull": lerp(0.94, 1.08, ease(u)), "still": lerp(1.01, 0.99, u), "pan": 1.0}.get(mv, 1.0)
    if isinstance(kind, list):
        x, h, hz, z0 = kind
        return Cam(x + (0.25 * (u - 0.5) if mv == "pan" else 0), h, hz, z0 + (1 - k_mv) * 2.0)
    if kind == "wide" or s.get("on") not in pos:
        x, h, hz, z0 = WIDE[sc]
        if s.get("zoom"):
            z0 += s["zoom"]
        return Cam(x + (0.3 * (u - 0.5) if mv == "pan" else 0), h, hz, z0 + (1 - k_mv) * 2.5)
    X, Y, Z = pos[s["on"]][:3]
    fy, hw = face_y(s["on"], Y, sc)
    human = s["on"] in HUMANS
    if human:
        frac = {"xclose": 1.6, "close": 1.25, "medium": 0.95, "two": 0.8}.get(kind, 1.25)
        ty = {"xclose": 0.44, "close": 0.36, "medium": 0.3, "two": 0.34}.get(kind, 0.36) * H
    else:
        frac = {"xclose": 0.78, "close": 0.52, "medium": 0.36, "two": 0.36}.get(kind, 0.5)
        ty = 0.44 * H
        fy = Y + hw * 0.5
    d = F * hw / (frac * H) * s.get("zoom", 1.0)
    cx = X
    if kind == "two" and s.get("on2") in pos:
        # both on screen: the nearer one framed at medium, then step back until both fit (with margins)
        X2, Y2, Z2 = pos[s["on2"]][:3]
        fy2, hw2 = face_y(s["on2"], Y2, sc)
        if s["on2"] not in HUMANS:
            fy2 = Y2 + hw2 * 0.5
        near_h, near_hum = (hw, human) if Z <= Z2 else (hw2, s["on2"] in HUMANS)
        Zn = min(Z, Z2)
        d = F * near_h / ((0.72 if near_hum else 0.4) * H) * s.get("zoom", 1.0)
        cx = (X + X2) / 2
        for _ in range(40):
            z0_ = Zn - d
            xs = [F * (Xi - cx) / (Zi - z0_) for Xi, Zi in ((X, Z), (X2, Z2))]
            if all(abs(v) < 0.33 * W for v in xs):
                break
            d *= 1.1
        fy = (fy + fy2) / 2
        ty = 0.4 * H
        Z = Zn
    if s.get("aim"):  # nudge the framing (dx, dy) in metres
        cx += s["aim"][0]; fy += s["aim"][1]
    d *= k_mv
    if mv == "pan":
        cx += 0.1 * (u - 0.5) * d
    z0 = Z - d
    if sc == "fridge":
        z0 = min(z0, FR.FRONT - 0.08)
        d = Z - z0
    return Cam(cx, fy, ty, z0)


def draw_human_pov(c, t, boil, who, mood, rise, x_frac, scale=1.55):
    s = scale
    yb = H + 760 * s / 1.55 - 600 * rise * s / 1.55
    spk, e = CUR
    D.TALK = min(1.0, e * 1.15) if spk == who else None
    E.FN[who](c, W * x_frac, yb, s, R.expr(who, mood), 61 + boil)
    D.TALK = None


class Renderer:
    def __init__(self, ep, tl, mix=None):
        self.ep, self.tl = ep, tl
        self.lines = [g for g in tl if g.get("who")]
        self.env = envelope(mix) if mix else None
        self.shots = direct(ep, tl)
        self.total = tl[-1]["end"] + ep.get("tail", 6.0)
        self.ref = {}

    def shot_at(self, t):
        i = 0
        for k, s in enumerate(self.shots):
            if s["t0"] <= t + 1e-6:
                i = k
        return i

    def frame(self, c, fi, nocap=False):
        global CUR
        t = fi / FPS
        boil = (fi // 3) % 3
        seed = 700 + 11 * boil
        i = self.shot_at(t)
        s = self.shots[i]
        t1 = self.shots[i + 1]["t0"] if i + 1 < len(self.shots) else self.total
        u = (t - s["t0"]) / max(0.1, t1 - s["t0"]); dt = t - s["t0"]
        cur = next((g for g in self.lines if g["start"] - 0.05 <= t <= g["end"] + 0.05), None)
        e = 0.0
        if cur is not None and self.env is not None:
            k0, k1 = int(cur["start"] * FPS), max(int(cur["start"] * FPS) + 1, int(cur["end"] * FPS))
            ref = self.ref.get(k0)
            if ref is None:
                seg = self.env[k0:k1]
                seg = seg[seg > 0.02] if (seg > 0.02).sum() > 5 else seg
                # 26/12/2026 QA: with the 85th percentile the v3 lines (pauses, whispers) left the mouth almost shut
                # (e ~0.3); the median of the voiced frames makes every syllable open the mouth wide and close again
                ref = self.ref[k0] = float(np.percentile(seg, 55)) if len(seg) else 1.0
            e = float(np.clip((self.env[fi] if fi < len(self.env) else 0.0) / max(ref, 0.03), 0, 1.2))
        elif cur is not None:
            e = 0.8 if (t * 7) % 1 < 0.55 else 0.0
        CUR = (cur["who"] if cur else None, e)
        c.identity_matrix(); c.set_source_rgb(*PAPER); c.paint()
        visible = set()
        if s["event"] == "chapter":
            chapter_card(c, s["item"], t, dt, seed)
        else:
            visible = self.scene(c, s, t, u, dt, boil, seed, e)
        self.overlay(c, s, t, cur, visible, nocap)
        return visible

    def scene(self, c, s, t, u, dt, boil, seed, e):
        sc = s["scene"]
        pos = {}
        for n in s["mv"]:
            if n not in s["here"] and n not in s["gone_end"]:
                continue
            p = staged(s, n, t)
            if p:
                pos[n] = p
        final = {n: s["mv"][n][1] for n in pos}
        # a hidden actor peeks out beside what hides him (more when he talks)
        for n, (o, _) in s["hide"].items():
            if n in pos and o in pos:
                k = 0.7 if n == s.get("on") else 0.18
                X, Y, Z, ln, sq = pos[n]
                pos[n] = (X + k * _wid(o, sc), Y, Z, ln + (0.2 if n == s.get("on") else 0.05), sq)
                final[n] = (final[n][0] + k * _wid(o, sc), final[n][1], final[n][2])
        cam = frame_cam(s, final, u)
        shake = (10 if "shake" in s["fx"] else 0) * e + (3 if dt < 0.1 and s["i"] > 0 else 0)
        c.translate(random.uniform(-shake, shake), random.uniform(-shake, shake))
        fl = dict(s["flags"])
        if "fogos" in s["fx"]:
            fl["fogos"] = 1.0
        draw_set(c, cam, t, seed, sc, fl)
        items = []
        for n, (X, Y, Z, ln, sq) in pos.items():
            if n not in E.FN:
                continue
            items.append((Z, "actor", n, (X, Y, Z, ln, sq)))
        if sc == "mesa":
            items.append((TABLE["z1"] - 0.05, "table", None, None))
        if sc == "sala":
            items.append((TREE[1], "tree", None, None))
        if sc == "fridge" and s["flags"].get("travessa"):
            tv = s["flags"]["travessa"]
            items.append((tv[2], "travessa", None, tv))
        visible = set()
        zon = pos[s["on"]][2] if s.get("on") in pos and s["cam"] in ("close", "xclose", "medium") else None
        if s["cam"] == "two" and s.get("on") in pos and s.get("on2") in pos:
            zon = min(pos[s["on"]][2], pos[s["on2"]][2])
        for Z, kind, n, p in sorted(items, key=lambda q: -q[0]):
            if Z - cam.z0 < 0.35:
                continue
            if zon is not None and kind == "actor" and n not in (s["on"], s.get("on2")) and Z < zon - 0.4:
                continue  # a close-up never has someone's head between the camera and the speaker
            if kind == "table":
                table_prop(c, cam, t, seed + 800, toalha=s["flags"].get("toalha"), travessa=s["flags"].get("travessa_mesa"))
            elif kind == "tree":
                tree_prop(c, cam, t, seed + 900)
            elif kind == "travessa":
                travessa_vazia(c, cam, p[0], p[1], p[2], seed + 950)
            else:
                if self.actor(c, cam, s, n, p, pos, t, u, boil, e):
                    visible.add(n)
        if sc == "fridge":
            FR.draw_trims(c, cam, 900 + 11 * boil)
        if s["pov"]:
            rise = ease(min(1.0, dt / 0.45)) if s["i"] == 0 or self.shots[s["i"] - 1].get("pov") != s["pov"] else 1.0
            g = cairo.RadialGradient(W / 2, H, 0, W / 2, H, H * 1.2)
            g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.5 * rise); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.0)
            c.set_source(g); c.paint()
            xs = s["item"].get("shot", {}).get("pov_x") or {1: [0.16], 2: [0.13, 0.88], 3: [0.13, 0.5, 0.87]}[len(s["pov"])]
            pk = s["item"].get("shot", {}).get("pov_scale", 1.0)
            for who, xf in zip(s["pov"], xs):
                mood = s["react"].get(who) or (s.get("mood") if who == s.get("on") else "neutral")
                draw_human_pov(c, t, boil, who, mood, rise, xf, (1.1 if who == "vo" else 1.3) * pk)
                visible.add(who)
        if "confetti" in s["fx"]:
            for k in range(60):
                r = random.Random(k)
                x = (r.uniform(0, W) + 40 * math.sin(t * 2 + k)) % W
                y = (r.uniform(-H, 0) + (t - s["t0"]) * r.uniform(220, 380)) % (H + 60) - 30
                c.save(); c.translate(x, y); c.rotate(t * 3 + k)
                c.set_source_rgb(*[(0.95, 0.3, 0.3), (0.98, 0.85, 0.3), (0.4, 0.75, 0.95), (0.5, 0.85, 0.45)][k % 4])
                c.rectangle(-7, -4, 14, 8); c.fill(); c.restore()
        if "flash" in s["fx"]:
            a = max(0.0, 0.85 * (1 - dt / 0.35))
            if a > 0:
                c.identity_matrix(); c.set_source_rgba(1, 0.98, 0.9, a); c.paint()
        if "dark" in s["fx"]:
            c.identity_matrix(); c.set_source_rgba(0.05, 0.05, 0.12, 0.55); c.paint()
        if "warm" in s["fx"] or "fogos" in s["fx"]:
            c.identity_matrix(); c.set_source_rgba(1, 0.85, 0.55, 0.12 + (0.06 * math.sin(t * 6) if "fogos" in s["fx"] else 0)); c.paint()
        c.identity_matrix()
        return visible

    def actor(self, c, cam, s, n, p, pos, t, u, boil, e):
        X, Y, Z, lean, sq = p
        x, yb = cam.p(X, Y, Z)
        sz = size(n, s["scene"])
        sc_ = cam.scale(Z) * E.K * sz
        hpx = R.hpx(n) * sc_
        if x < -0.6 * hpx or x > W + 0.6 * hpx or yb - hpx > H or yb < -40:
            return False
        anim = s["anim"].get(n)
        dy, rot = 0.0, 0.0
        if anim == "jump":
            dy = abs(math.sin(t * 7)) * 0.12
        elif anim == "shake":
            lean += 0.05 * math.sin(t * 40)
        elif anim == "fall":
            rot = 1.3 * ease(min(1.0, u * 2))
        if dy:
            x, yb = cam.p(X, Y + dy, Z)
        mood = s["react"].get(n) or (s.get("mood") if n == s.get("on") else "neutral")
        ex = R.expr(n, mood)
        if n == "guarda" and s["open"].get(n):
            ex = f"{ex}|2"
        tgt = s["point"].get(n) or s["threat"].get(n)
        reach = None
        if tgt is not None:
            if isinstance(tgt, list):
                tp = cam.p(*tgt)
            elif tgt in pos:
                ox, oy, oz = pos[tgt][:3]
                tp = cam.p(ox, oy + 0.6 * wh(tgt, s["scene"]), oz)
            else:
                tp = None
            if tp:
                sd = 1 if tp[0] > x else -1
                if n in s["point"]:
                    reach = {"side": sd, "pts": [tp], "max": 0.5}
                    lean += 0.08 * sd
                else:
                    lunge = ease(max(0.0, min(1.0, (t - s["t0"] - 0.7) / 0.25)))
                    lean += (0.12 + 0.25 * lunge) * sd
        for qn, tg in s["threat"].items():
            if tg == n and qn in pos:
                lunge = ease(max(0.0, min(1.0, (t - s["t0"] - 0.75) / 0.25)))
                lean -= (0.05 + 0.2 * lunge) * (1 if pos[qn][0] > X else -1)
                sq += 0.1 * lunge
        hold = s["hold"].get(n)
        if hold and hold[0] in pos and math.dist(pos[n][:3], s["mv"][n][1]) < 0.03:
            ox, oy, oz = pos[hold[0]][:3]; oh = wh(hold[0], s["scene"])
            sd = 1 if ox > X else -1
            pt = (ox - sd * 0.05 * oh, oy + (0.35 if hold[1] == "mao" else 0.55) * oh, oz - 0.05)
            reach = {"side": sd, "pts": [cam.p(*pt)], "max": 0.8}
            lean += 0.15 * sd
        # shadow on the floor / table
        if Z - cam.z0 > 0.4 and not (s["scene"] == "sala" and n == "pisca"):
            sx_, sy_ = cam.p(X, Y, Z); rs = cam.scale(Z) * 0.45 * sz * (2.2 if n in HUMANS else 1.0)
            c.save(); c.translate(sx_, sy_); c.scale(1, 0.22)
            g_ = cairo.RadialGradient(0, 0, 0, 0, 0, rs); g_.add_color_stop_rgba(0, 0.1, 0.07, 0.05, 0.3); g_.add_color_stop_rgba(1, 0.1, 0.07, 0.05, 0)
            c.set_source(g_); c.arc(0, 0, rs, 0, 7); c.fill(); c.restore()
        spk, lvl = CUR
        D.TALK = min(1.0, lvl * 1.4) if (n == spk and lvl > 0.1) else None
        lean += 0.015 * math.sin(t * 2.2 + X)
        c.save(); c.translate(x, yb); c.rotate(lean + rot)
        if D.TALK:
            c.scale(1 - 0.03 * D.TALK, 1 + 0.05 * D.TALK)
        if sq:
            c.scale(1 + 0.6 * sq, 1 - sq)
        c.translate(-x, -yb)
        if reach:
            cos_, sin_ = math.cos(lean + rot), math.sin(lean + rot)
            pts = [(x + (px - x) * cos_ + (py - yb) * sin_, yb - (px - x) * sin_ + (py - yb) * cos_) for px, py in reach["pts"]]
            D.ARM_CTX = {"cx": x, "side": reach["side"], "pts": pts, "max": reach["max"] * 300 * sc_ * 2.2}
        try:
            E.FN[n](c, x, yb, sc_, ex, (sum(map(ord, n)) % 997) + 37 * boil)
        finally:
            D.ARM_CTX = None
            c.restore(); D.TALK = None; c.new_path()
        if n == "peru" and s["flags"].get("enrolado"):
            toalha_wrap(c, x, yb, sc_, 970 + boil, t)
        return True

    def overlay(self, c, s, t, cur, visible, nocap):
        c.identity_matrix()
        g = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.2, 0.15, 0.1, 0.22)
        c.set_source(g); c.paint()
        last_end = self.tl[-1]["end"]
        if s["event"] != "chapter" and s.get("clock") and t < last_end:
            clock_badge(c, s["clock"], t)
        ec = self.ep.get("end_card")
        if ec and t > last_end + 0.6:
            pop = back_out(min(1.0, (t - last_end - 0.6) / 0.5))
            c.save(); c.translate(W / 2, 190); c.scale(pop, pop); c.translate(-W / 2, -190)
            panel(c, 460, 90, 1460, 90 + 110 + 90 * (len(ec) - 1), 41, alpha=1.0)
            for j, ln in enumerate(ec):
                text(c, ln, W / 2, 170 + 90 * j, fit_size(c, ln, 64 if j == 0 else 52, 940), RED if j == 0 else INK)
            c.restore()
        if cur and not nocap and not s["item"].get("nocap"):
            caption(c, cur, t, visible)
        c.select_font_face("Comic Relief"); c.set_font_size(26); c.set_source_rgba(0.95, 0.92, 0.85, 0.8)
        c.move_to(W - 40 - c.text_extents(HANDLE)[4], 60); c.show_text(HANDLE)


def clock_badge(c, clk, t):
    """Countdown badge (top left): a little wall clock + the time of the story."""
    c.set_source_rgba(0.16, 0.12, 0.12, 0.82); c.rectangle(30, 28, 250, 76); c.fill()
    D.shape(c, D.ell(72, 66, 26, 26, 20), (0.98, 0.95, 0.85), 2.5, 77)
    if "?" in clk:  # nobody knows the time (Ano Novo special): a question mark instead of hands
        text(c, "?", 72, 80, 34, INK)
        text(c, clk, 180, 82, 44, GOLD)
        return
    try:
        hh, mm = (int(q) for q in clk.split(":"))
    except ValueError:
        hh, mm = 0, 0
    am, ah = mm / 60 * 2 * math.pi, ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    D.line(c, [(72, 66), (72 + 18 * math.sin(am), 66 - 18 * math.cos(am))], 2.5, 78)
    D.line(c, [(72, 66), (72 + 11 * math.sin(ah), 66 - 11 * math.cos(ah))], 3.5, 79)
    text(c, clk, 180, 82, 44, GOLD if (clk < "23:55" and clk >= "01:00") else (1, 0.45, 0.4))


def caption(c, cur, t, onscreen):
    txt = cur["text"]
    if cur["who"] not in onscreen:
        txt = f"{E.NAMES.get(cur['who'], cur['who'].upper())}: {txt}"
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ls = E.wrap(c, txt, 44, W - 360)
    if len(ls) > 2:  # page by page, never cut
        u = (t - cur["start"]) / max(0.1, cur["end"] - cur["start"])
        n = math.ceil(len(ls) / 2)
        ls = ls[min(n - 1, int(u * n)) * 2:][:2]
    col = RED if cur["who"] == "vo" else (0.2, 0.3, 0.55)
    y0 = H - 40 - 56 * len(ls)
    c.set_source_rgba(*PAPER, 0.9); c.rectangle(150, y0 - 4, W - 300, 56 * len(ls) + 22); c.fill()
    for j, ln in enumerate(ls):
        text(c, ln, W / 2, y0 + 44 + 56 * j, 44, col)


def chapter_card(c, ev, t, dt, seed):
    """A note stuck on the fridge door with a magnet: CAPÍTULO N + title + the clock; characters peek in."""
    c.set_source_rgb(0.95, 0.93, 0.88); c.paint()
    for i in range(-2, 22):  # the checked tablecloth
        D.line(c, [(i * 100, 0), (i * 100, H)], 22, seed + i, (0.82, 0.36, 0.32), 0.25)
    for j in range(0, 12):
        D.line(c, [(0, j * 100), (W, j * 100)], 22, seed + 40 + j, (0.82, 0.36, 0.32), 0.25)
    global CUR
    for a in ev.get("actors", []):
        n, x, y, s, mood = a
        hop = 18 * abs(math.sin(t * 5 + x)) if dt > 0.3 else 0
        E.FN[n](c, x, y - hop, s, R.expr(n, mood), seed + 13)
    pop = back_out(min(1.0, dt / 0.5))
    c.save(); c.translate(W / 2, 470); c.rotate(-0.025); c.scale(pop, pop); c.translate(-W / 2, -470)
    D.shape(c, [(560, 210), (1360, 200), (1370, 760), (552, 770)], (1, 0.99, 0.93), 5, seed)
    D.shape(c, D.ell(960, 215, 34, 34, 20), (0.85, 0.25, 0.25), 3, seed + 1)
    if ev.get("num"):
        text(c, f"CAPÍTULO {ev['num']}", 960, 340, 58, (0.4, 0.36, 0.32))
        title = ev["title"]
        ls = E.wrap(c, title, 92, 720)
        for j, ln in enumerate(ls[:3]):
            text(c, ln, 960, 470 + 100 * j - 40 * (len(ls) - 1), fit_size(c, ln, 92, 740), RED)
    else:
        text(c, ev.get("kicker", "ESPECIAL DE NATAL"), 960, 330, 50, (0.4, 0.36, 0.32))
        text(c, ev["title"], 960, 470, fit_size(c, ev["title"], 120, 760), RED)
        if ev.get("sub"):
            text(c, ev["sub"], 960, 570, fit_size(c, ev["sub"], 60, 740), INK)
    if ev.get("clock"):
        text(c, ev["clock"], 960, 700, 64, INK)
    c.restore()


# ---------------------------------------------------------------- timeline helpers
def envelope(wav):
    with wave.open(str(wav)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate()
    hop = sr // FPS
    m = len(a) // hop
    rms = np.sqrt(np.mean(a[: m * hop].reshape(m, hop) ** 2, axis=1))
    return np.clip(rms / (np.percentile(rms[rms > 0.005], 90) + 1e-6), 0, 1.2)


def fake_timeline(ep_path, out):
    """Estimated timing without TTS (QA of the staging before paying for voices): ~10.9 characters per second, measured on ep57b/ep61/ep62/ep64."""
    ep = json.loads(Path(ep_path).read_text())
    t, tl = 0.45, []
    for ln in ep["lines"]:
        if ln.get("event"):
            tl.append(dict({k: v for k, v in ln.items() if k != "dur"}, start=t, end=t + ln.get("dur", 1.5)))
            t += ln.get("dur", 1.5) + 0.24
        else:
            d = max(1.2, len(ln["text"]) / 10.9 + 0.2)
            tl.append(dict({k: v for k, v in ln.items() if k not in ("tone",)}, start=t, end=t + d))
            t += d + 0.24
    Path(out).write_text(json.dumps(tl, ensure_ascii=False, indent=1))
    print(f"estimated {t / 60:.1f} min, {sum(1 for l in ep['lines'] if l.get('who'))} lines, "
          f"{sum(len(l.get('text', '').split()) for l in ep['lines'])} words, {sum(len(l.get('text', '')) for l in ep['lines'])} characters")


def check(ep_path, tl_path):
    """Every speaker drawn and on screen in his own line (rule ABERTURA COM GENTE item 6, LIP-SYNC)."""
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    Rr = Renderer(ep, tl, None)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 480, 270); c = cairo.Context(surf)
    big = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cb = cairo.Context(big)
    bad = 0
    for g in tl:
        if not g.get("who"):
            continue
        for frac in (0.15, 0.6, 0.95):
            tt = g["start"] + frac * (g["end"] - g["start"])
            vis = Rr.frame(cb, int(tt * FPS), nocap=True)
            if g["who"] not in vis:
                bad += 1
                print(f"NOT ON SCREEN {tt:7.2f}s {g['who']}: {g['text'][:60]}")
                break
    print("check:", "OK" if not bad else f"{bad} line(s) with the speaker off screen")
    return bad


def render_frames(ep_path, tl_path, mix, out, part, parts):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    Rr = Renderer(ep, tl, mix)
    n = int(Rr.total * FPS)
    part, parts = int(part), int(parts)
    a, b = n * part // parts, n * (part + 1) // parts
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    for fi in range(a, b):
        Rr.frame(c, fi)
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print("part", part, "frames", a, b)


def still(ep_path, tl_path, t, out):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    Rr = Renderer(ep, tl, None)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    Rr.frame(c, int(float(t) * FPS)); surf.write_to_png(out)


# ---------------------------------------------------------------- sound + assembly
def sfx_track(ep, tl, total):
    n = int((total + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)
    spoken = [(it["start"], it["end"]) for it in tl if it.get("who")]
    out += MU.bed(total + 0.5, spoken, max(spoken[-1][1] + 0.3, total - 1.2))[:n]

    def add(t0, sig, g):
        s0 = int(t0 * SR); e = min(n, s0 + len(sig))
        if 0 <= s0 < n:
            out[s0:e] += g * sig[: e - s0]
    lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731

    def env(L, a, d):
        x = np.arange(L) / SR
        return np.minimum(1, x / a) * np.exp(-x / d)

    def tone_(f, L):
        return np.sin(2 * np.pi * f * np.arange(L) / SR)
    shots = direct(ep, tl)
    for j, s in enumerate(shots):
        t0 = s["t0"]
        t1 = shots[j + 1]["t0"] if j + 1 < len(shots) else total
        it = s["item"]
        if j:
            L = int(0.3 * SR)
            add(max(0, t0 - 0.1), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.1)
        if s["event"] == "chapter":
            add(t0 + 0.1, MU.jingle("final_feliz"), 0.35)
            for k in range(int((t1 - t0) / 0.5)):  # tick-tock of the countdown
                L = int(0.04 * SR)
                add(t0 + 0.6 + k * 0.5, (tone_(2400 if k % 2 else 1900, L) * env(L, 0.0005, 0.006)).astype(np.float32), 0.18)
        if any(m[0] != m[1] for m in s["mv"].values()):  # footsteps of whoever walks in this shot
            fast = any(m[2] == "run" for m in s["mv"].values() if m[0] != m[1])
            for k in range(10 if fast else 6):
                L = int(0.05 * SR)
                add(t0 + 0.1 + k * (0.13 if fast else 0.22), (tone_(140, L) * env(L, 0.001, 0.02) + lp(rng.standard_normal(L), 3) * env(L, 0.0005, 0.01) * 0.5).astype(np.float32), 0.25)
        if "jump" in s["anim"].values():
            for k in range(max(1, int((t1 - t0) / 0.45))):
                L = int(0.22 * SR); f = np.linspace(220, 520, L)
                add(t0 + 0.1 + k * 0.45, (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.003, 0.09)).astype(np.float32), 0.18)
        if "shake" in s["anim"].values():
            for k in range(6):
                L = int(0.04 * SR)
                add(t0 + 0.1 + k * 0.09, (lp(rng.standard_normal(L), 2) * env(L, 0.001, 0.015)).astype(np.float32), 0.15)
        if "shake" in s["fx"]:
            L = int(0.25 * SR)
            add(t0, (tone_(70, L) * env(L, 0.002, 0.08) + lp(rng.standard_normal(L), 4) * env(L, 0.001, 0.02) * 0.4).astype(np.float32), 0.4)
        if "flash" in s["fx"]:
            L = int(0.5 * SR)
            add(t0, (lp(rng.standard_normal(L), 10) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.35)
        if any(v for k, v in s["open"].items()) and "shake" in s["anim"].values():  # the wardrobe creaks open
            L = int(1.0 * SR); f = 300 + 120 * np.sin(np.linspace(0, 9, L))
            add(t0 + 0.1, (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.05, 0.5) * 0.5).astype(np.float32), 0.25)
        sf = s.get("sfx")
        if sf == "sting":
            add(t0 + 0.05, MU.jingle("gancho"), 0.5)
        elif sf == "meianoite":
            for k in range(12):
                L = int(0.9 * SR)
                bell = sum(tone_(f, L) * g for f, g in ((523, 1.0), (1046, 0.5), (1568, 0.25))) * env(L, 0.002, 0.35)
                add(t0 + 0.1 + k * 0.27, bell.astype(np.float32), 0.22)
            for k in range(8):  # fireworks
                L = int(0.35 * SR)
                add(t0 + 1.0 + k * 0.33, (lp(rng.standard_normal(L), 3) * env(L, 0.001, 0.08)).astype(np.float32), 0.3)
        elif sf == "sad":
            add(t0 + 0.2, MU.jingle("plano_falha"), 0.35)
        elif sf == "magic":
            for k, f in enumerate((1568, 2093, 2637, 3136, 4186)):
                L = int(0.3 * SR)
                add(t0 + 0.05 + k * 0.08, (tone_(f, L) * env(L, 0.002, 0.1)).astype(np.float32), 0.08)
    add(tl[-1]["end"] + 0.3, MU.jingle("final_feliz"), 0.5)
    return np.clip(out, -1, 1)


def chapter_marks(tl, first="Começo"):
    marks = [(0.0, first)]  # the episode's "first_chapter" (was hardcoded to the Ceia's "O peru sumiu")
    for it in tl:
        if it.get("event") == "chapter" and it.get("num"):
            marks.append((max(0.0, it["start"] - 0.12), it.get("yt", it["title"])))
    return "\n".join(f"{int(s // 60):02d}:{int(s % 60):02d} {name}" for s, name in marks)


def assemble(ep_path, tl_path, mix, parts_dir, out):
    ep = json.loads(Path(ep_path).read_text()); tl = json.loads(Path(tl_path).read_text())
    total = tl[-1]["end"] + ep.get("tail", 6.0)
    fx = Path(out).with_suffix(".sfx.wav")
    sig = sfx_track(ep, tl, total)
    with wave.open(str(fx), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((sig * 32767).astype(np.int16).tobytes())
    parts = sorted(Path(parts_dir).glob("part_*.mp4"), key=lambda p: int(p.stem.split("_")[1]))
    lst = Path(parts_dir) / "list.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(mix), "-i", str(fx),
                    "-filter_complex", "[1:a]apad=pad_dur=8[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", str(out)], check=True)
    Path(out).with_name(ep["slug"] + "_chapters.txt").write_text(chapter_marks(tl, ep.get("first_chapter", "Começo")) + "\n")
    print("assembled", out, f"{total:.1f}s", len(parts), "parts")


# ---------------------------------------------------------------- thumbnails (MINIATURA EM TESTE)
def thumbs(ep_path, out_dir):
    """3 thumbnails 1280x720 from the episode's "thumbs": each = a one-line fake episode (shot/stage/set) + "text" lines.
    The three change ONE thing each (owner, 21/12/2026) and show only what the video delivers."""
    ep = json.loads(Path(ep_path).read_text())
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    for k, th in zip("abc", ep["thumbs"]):
        line = dict(th["line"])
        fake = {"slug": "thumb", "lines": [line], "tail": 0}
        tl = [dict(line, start=0.0, end=3.0)]
        Rr = Renderer(fake, tl, None)
        global CUR
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
        s = Rr.shots[0]
        CUR = (line.get("who"), float(th.get("talk", 0.0)))  # "talk": open the speaker's mouth (a thumbnail mid-shout)
        c.set_source_rgb(*PAPER); c.paint()
        Rr.scene(c, s, 2.0, 1.0, 2.0, 0, 700, 0.0)
        c.identity_matrix()
        if th.get("dim"):
            c.set_source_rgba(0, 0, 0, th["dim"]); c.paint()
        for j, ln in enumerate(th["text"]):
            c.save(); c.translate(th.get("tx", 1400), th.get("ty", 250) + j * 190)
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
    r = {"frames": render_frames, "assemble": assemble, "thumbs": thumbs, "still": still, "faketl": fake_timeline,
         "check": check}[cmd](*args)
    if cmd == "check" and r:
        sys.exit(1)

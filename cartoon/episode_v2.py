#!/usr/bin/env python3
"""Full test episode, everything together (owner, 11/12/2026): design v2 characters, the vó's living room built in
depth (wooden floor in perspective, sofa with plastic cover, TV, pendulum clock), a camera per line, movement in depth,
lip-sync from the voices, sound effects. Voices = the test 4 recording (no new TTS).

python cartoon/episode_v2.py <timeline.json> <mix.wav> <out.mp4>"""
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
from scene_test import Cam, shadow, lerp, ease  # noqa: E402

W, H, FPS, SR = 720, 1280, 24, 44100
K = 1 / 300.0 * 1.1
FN = {"controle": D.controle, "almofada": D.almofada, "pilha": D.pilha, "neto": D.neto, "vo": D.vo,
      "ovo": D.ovo, "pote": D.pote, "limao": D.limao, "tomate": D.tomate, "garrafa": D.garrafa, "lata": D.lata}
NAMES = {"controle": "CONTROLE", "almofada": "ALMOFADA", "pilha": "PILHA", "neto": "NETO", "vo": "VÓ",
         "ovo": "OVO", "pote": "POTE", "limao": "LIMÃO", "tomate": "TOMATE", "garrafa": "GARRAFA", "lata": "LATA"}
WALL = 8.5
CLOCK = None  # {"time": "HH:MM", "run": bool} — set by especial16 for the sala clock; None = the Shorts' clock


# ---------------------------------------------------------------- living room in depth
def draw_room(c, cam, t, seed, tv_on=0.0):
    yf = cam.p(0, 0, WALL)[1]
    c.set_source_rgb(0.95, 0.9, 0.8); c.rectangle(0, -50, W, yf + 50); c.fill()
    for i in range(-30, 31):  # wallpaper stripes
        x0 = cam.p(i * 0.22, 0, WALL)[0]
        D.line(c, [(x0, -50), (x0, yf)], 2.0 if i % 2 else 1.0, seed + i, (0.8, 0.68, 0.52), 0.4)
    sc = cam.scale(WALL)
    # skirting board
    D.line(c, [(0, yf - 0.12 * sc), (W, yf - 0.12 * sc)], 3, seed + 70)
    # portrait (the late grandpa, a doodle)
    px, py = cam.p(0.7, 2.4, WALL)
    D.shape(c, [(px, py), (px + 0.7 * sc, py), (px + 0.7 * sc, py + 0.85 * sc), (px, py + 0.85 * sc)], (0.75, 0.6, 0.42), 3, seed + 71)
    D.shape(c, [(px + 0.1 * sc, py + 0.1 * sc), (px + 0.6 * sc, py + 0.1 * sc), (px + 0.6 * sc, py + 0.75 * sc), (px + 0.1 * sc, py + 0.75 * sc)], (0.93, 0.9, 0.82), 2, seed + 72)
    D.shape(c, D.ell(px + 0.35 * sc, py + 0.38 * sc, 0.13 * sc, 0.16 * sc, 16), (0.9, 0.78, 0.66), 2, seed + 73)
    for side in (-1, 1):
        D.shape(c, D.shaggy(px + (0.35 + side * 0.06) * sc, py + 0.5 * sc, 0.07 * sc, 0.03 * sc, seed + 74 + side, spikes=6), (0.3, 0.25, 0.2), 1.5, seed + 76)
    # pendulum clock (moves: background life)
    cx_, cy_ = cam.p(-2.0, 2.6, WALL)
    D.shape(c, D.smooth([(cx_ - 0.25 * sc, cy_), (cx_, cy_ - 0.2 * sc), (cx_ + 0.25 * sc, cy_), (cx_ + 0.22 * sc, cy_ + 1.4 * sc), (cx_ - 0.22 * sc, cy_ + 1.4 * sc)], 4), (0.5, 0.33, 0.22), 3, seed + 80)
    D.shape(c, D.ell(cx_, cy_ + 0.25 * sc, 0.16 * sc, 0.16 * sc, 20), (0.96, 0.93, 0.85), 2.5, seed + 81)
    a = 0.35 * math.sin(t * math.pi)
    if CLOCK:  # the long specials set the time on the vó's clock (and may stop it: no pilha = the pendulum hangs still)
        if not CLOCK.get("run", True):
            a = 0.0
        try:
            hh, mm = (int(q) for q in str(CLOCK.get("time", "10:10")).split(":"))
        except ValueError:
            hh, mm = 10, 10
        am, ah = mm / 60 * 2 * math.pi, ((hh % 12) + mm / 60) / 12 * 2 * math.pi
        ox, oy = cx_, cy_ + 0.25 * sc
        for k in range(12):
            q = k / 12 * 2 * math.pi
            D.line(c, [(ox + 0.12 * sc * math.sin(q), oy - 0.12 * sc * math.cos(q)), (ox + 0.145 * sc * math.sin(q), oy - 0.145 * sc * math.cos(q))], 1.6, seed + 90 + k)
        D.line(c, [(ox, oy), (ox + 0.08 * sc * math.sin(ah), oy - 0.08 * sc * math.cos(ah))], 3.2, seed + 82)
        D.line(c, [(ox, oy), (ox + 0.125 * sc * math.sin(am), oy - 0.125 * sc * math.cos(am))], 2.2, seed + 85)
        if CLOCK.get("run", True):
            asec = (t % 60) / 60 * 2 * math.pi
            D.line(c, [(ox, oy), (ox + 0.13 * sc * math.sin(asec), oy - 0.13 * sc * math.cos(asec))], 1.0, seed + 86, (0.75, 0.15, 0.12))
    else:
        D.line(c, [(cx_, cy_ + 0.25 * sc), (cx_ + 0.1 * sc, cy_ + 0.2 * sc)], 2, seed + 82)
    D.line(c, [(cx_, cy_ + 0.5 * sc), (cx_ + 0.55 * sc * math.sin(a), cy_ + 0.5 * sc + 0.55 * sc * math.cos(a))], 2.5, seed + 83)
    D.shape(c, D.ell(cx_ + 0.6 * sc * math.sin(a), cy_ + 0.5 * sc + 0.6 * sc * math.cos(a), 0.08 * sc, 0.08 * sc, 14), (0.85, 0.7, 0.35), 2, seed + 84)
    # wooden floor (planks along Z) in perspective
    c.save(); c.rectangle(0, yf, W, H - yf + 60); c.clip()
    c.set_source_rgb(0.74, 0.56, 0.4); c.paint()
    zn = max(cam.z0 + 0.25, 0.3)
    for i in range(-40, 41):
        x0, x1 = i * 0.3, (i + 1) * 0.3
        if i % 3 == 0:
            pts = [cam.p(x0, 0, zn), cam.p(x1, 0, zn), cam.p(x1, 0, WALL), cam.p(x0, 0, WALL)]
            D.path(c, pts); c.set_source_rgba(0.62, 0.45, 0.32, 0.6); c.fill()
        D.line(c, [cam.p(x0, 0, zn), cam.p(x0, 0, WALL)], 1.2, seed + 100 + i, (0.42, 0.3, 0.22), 0.3)
        r = random.Random(i)
        z = r.uniform(0.3, 2.0)
        while z < WALL:  # staggered seams
            if z > zn:
                D.line(c, [cam.p(x0, 0, z), cam.p(x1, 0, z)], 1.0, seed + 300 + i, (0.42, 0.3, 0.22), 0.2)
            z += r.uniform(1.6, 2.6)
    # rug
    rug = [cam.p(1.7 * math.cos(q), 0, 4.3 + 0.9 * math.sin(q)) for q in [2 * math.pi * k / 50 for k in range(50)]]
    if all(cam.p(0, 0, 4.3 - 0.9)[1] < H + 2000 for _ in [0]) and 4.3 - 0.9 > cam.z0 + 0.3:
        D.shape(c, rug, (0.75, 0.42, 0.35), 3, seed + 400)
        rug2 = [cam.p(1.2 * math.cos(q), 0, 4.3 + 0.6 * math.sin(q)) for q in [2 * math.pi * k / 50 for k in range(50)]]
        D.shape(c, rug2, (0.88, 0.75, 0.45), 2.5, seed + 401)
    c.restore()
    D.line(c, [(0, yf), (W, yf)], 3, seed + 200)
    # TV on a stand (right)
    tv_tl = cam.p(2.15, 1.35, 6.9); tv_br = cam.p(3.15, 0.6, 6.9)
    if tv_tl[0] < W + 300:
        for lx in (2.25, 3.05):
            D.line(c, [cam.p(lx, 0.6, 6.9), cam.p(lx, 0.0, 6.9)], 3, seed + 410 + int(lx * 10))
        box = [tv_tl, (tv_br[0], tv_tl[1]), tv_br, (tv_tl[0], tv_br[1])]
        D.shape(c, box, (0.5, 0.38, 0.28), 4, seed + 412)
        m = (tv_br[0] - tv_tl[0]) * 0.1
        scr = [(tv_tl[0] + m, tv_tl[1] + m), (tv_br[0] - m * 2.5, tv_tl[1] + m), (tv_br[0] - m * 2.5, tv_br[1] - m), (tv_tl[0] + m, tv_br[1] - m)]
        D.shape(c, scr, (0.35, 0.4, 0.42) if tv_on < 0.5 else (0.78, 0.88, 0.9), 3, seed + 413)
        if tv_on > 0:
            c.save(); D.path(c, scr); c.clip()
            c.set_source_rgba(1, 0.92, 0.6, 0.3 + 0.15 * math.sin(t * 8)); c.paint()
            hx, hy = (scr[0][0] + scr[1][0]) / 2, (scr[0][1] + scr[2][1]) / 2
            heart(c, hx, hy, (scr[1][0] - scr[0][0]) * 0.18, (0.85, 0.3, 0.35), seed + 414)
            c.restore()
        for side in (-1, 1):
            D.line(c, [((tv_tl[0] + tv_br[0]) / 2, tv_tl[1]), ((tv_tl[0] + tv_br[0]) / 2 + side * (tv_br[0] - tv_tl[0]) * 0.35, tv_tl[1] - (tv_br[0] - tv_tl[0]) * 0.4)], 2.5, seed + 415 + side)
    # sofa with plastic cover + crochet doily
    draw_sofa(c, cam, seed + 500)


def heart(c, x, y, size, col, seed):
    pts = [(x + size * math.sin(a) ** 3, y - size * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16)
           for a in [2 * math.pi * k / 40 for k in range(40)]]
    D.shape(c, pts, col, 2.5, seed, amp=0.4)


def box(cam, x0, x1, y0, y1, z0, z1):
    """Front face + top face of a box (enough for a sofa seen from the front)."""
    front = [cam.p(x0, y1, z0), cam.p(x1, y1, z0), cam.p(x1, y0, z0), cam.p(x0, y0, z0)]
    top = [cam.p(x0, y1, z1), cam.p(x1, y1, z1), cam.p(x1, y1, z0), cam.p(x0, y1, z0)]
    return front, top


def draw_sofa(c, cam, seed):
    if 5.6 - cam.z0 < 0.3:
        return
    col, dark = (0.62, 0.44, 0.36), (0.5, 0.35, 0.28)
    f, tp = box(cam, -1.7, 1.7, 0.45, 1.2, 6.45, 6.75)  # backrest
    D.shape(c, tp, dark, 3.5, seed); D.shape(c, f, col, 4, seed + 1); D.graphite(c, f, seed + 2, dark=0.5, side=(1, 0.4), dense=0.5)
    f, tp = box(cam, -1.55, 1.55, 0.2, 0.45, 5.7, 6.45)  # seat
    D.shape(c, tp, (0.68, 0.5, 0.4), 3.5, seed + 3); D.shape(c, f, dark, 4, seed + 4)
    for side in (-1, 1):  # arms
        x0, x1 = (-1.9, -1.55) if side < 0 else (1.55, 1.9)
        f, tp = box(cam, x0, x1, 0.2, 0.75, 5.65, 6.75)
        D.shape(c, tp, dark, 3.5, seed + 5 + side); D.shape(c, f, col, 4, seed + 7 + side)
    for k in range(6):  # plastic cover shine
        a = cam.p(-1.4 + k * 0.55, 1.1, 6.45); b = cam.p(-1.25 + k * 0.55, 0.85, 6.45)
        D.line(c, [a, b], 3, seed + 20 + k, (1, 1, 1), 0.3)
    dc = cam.p(0, 1.1, 6.44); ds = cam.scale(6.44)
    D.shape(c, D.ell(dc[0], dc[1], 0.45 * ds, 0.12 * ds, 30), (0.98, 0.97, 0.93), 2.5, seed + 30)
    for k in range(10):
        a = k * 2 * math.pi / 10
        D.line(c, D.ell(dc[0] + 0.36 * ds * math.cos(a), dc[1] + 0.09 * ds * math.sin(a), 0.03 * ds, 0.02 * ds, 10), 1.5, seed + 31 + k)
    # legs
    for lx in (-1.7, 1.7):
        D.line(c, [cam.p(lx, 0.2, 5.68), cam.p(lx, 0.0, 5.68)], 4, seed + 50 + int(lx))


# ---------------------------------------------------------------- shots
SOFA_Y, SOFA_Z = 0.45, 6.05


def held_hand(c, x, y, s, seed):
    D.shape(c, D.ell(x, y, 26 * s, 20 * s, 18), D.SK, 3, seed)
    for k in range(4):
        D.line(c, [(x - 20 * s + k * 13 * s, y - 14 * s), (x - 22 * s + k * 13 * s, y - 32 * s)], 3, seed + 1 + k)


def shots(tl):
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731
    out = []

    def add(t0, fn):
        out.append((t0, fn))

    def A(n, X, Y, Z, size, expr, lean=0.0, rot=0.0, extra=None):
        return {"n": n, "X": X, "Y": Y, "Z": Z, "size": size, "expr": expr, "lean": lean, "rot": rot, "extra": extra or {}}

    base = lambda: [A("almofada", -0.55, SOFA_Y, SOFA_Z, 0.5, "whisper"), A("controle", 0.25, SOFA_Y, SOFA_Z, 0.5, "smug")]  # noqa: E731
    add(0, lambda t, u: (Cam(0.0, 0.62, 600, lerp(0.0, 2.6, ease(u))), base(), {}))
    add(S(0, 0.55), lambda t, u: (Cam(0.25, 0.95, 520, lerp(4.35, 4.6, u)), base(), {}))
    add(S(1), lambda t, u: (Cam(0.15, 0.82, 560, 4.0), [A("controle", 0.4, SOFA_Y, SOFA_Z + 0.15, 0.5, "smug", lean=0.1),
                                                       A("almofada", 0.1, SOFA_Y, SOFA_Z - 0.15, 0.55, "whisper")], {}))
    add(S(2), lambda t, u: (Cam(-0.5, 0.7, 640, 0.7), [A("almofada", 0.1, SOFA_Y, SOFA_Z - 0.15, 0.55, "whisper"),
                                                       A("controle", 0.4, SOFA_Y, SOFA_Z + 0.15, 0.5, "nervous"),
                                                       A("neto", lerp(-2.1, -0.75, ease(min(1, u * 2.2))), abs(math.sin(t * 14)) * 0.08 * (u < 0.6), 3.5, 0.7, "shout",
                                                         lean=-0.12 * (u < 0.6))], {"steps": True}))
    add(S(3), lambda t, u: (Cam(0.35, 0.74, 560, 4.75), [A("controle", 0.45, SOFA_Y, SOFA_Z + 0.15, 0.5, "nervous", lean=0.05 * math.sin(t * 30)),
                                                       A("almofada", 0.1, SOFA_Y, SOFA_Z - 0.15, 0.55, "whisper")], {}))
    add(S(4), lambda t, u: (Cam(-0.1, 1.0, 470, 2.4), [A("controle", 0.4, SOFA_Y, SOFA_Z + 0.15, 0.5, "nervous" if u < 0.6 else "scream"),
                                                       A("almofada", 0.1 - 0.4 * ease(u), SOFA_Y + 1.1 * ease(u), SOFA_Z - 0.15 - 0.6 * ease(u), 0.55, "gasp", rot=-0.3 * ease(u)),
                                                       A("neto", -0.7, 0, 4.9, 0.7, "sly")], {}))
    add(S(5), lambda t, u: (Cam(0.42, 0.86, 520, 5.0), [A("controle", 0.42, SOFA_Y, SOFA_Z + 0.15, 0.5, "scream")], {"shake": 9}))
    add(S(6), lambda t, u: (Cam(0.6, 0.8, 560, 4.35), [A("controle", 0.35, SOFA_Y, SOFA_Z + 0.15, 0.5, "scream"),
                                                       A("pilha", 0.95, SOFA_Y, SOFA_Z, 0.36, "panic")], {}))
    add(S(7), lambda t, u: (Cam(0.95, 0.5, 720, 5.15), [A("pilha", 0.95, SOFA_Y, SOFA_Z, 0.36, "heroic", lean=0.04 * math.sin(t * 6))], {"rays": True}))

    def fall(t, u):
        q = min(1.0, u / 0.65)
        X = lerp(0.95, 1.2, q); Z = lerp(SOFA_Z, 4.6, q)
        Y = SOFA_Y * (1 - q) + 1.2 * math.sin(q * math.pi)
        return (Cam(1.05, 1.05, 420, 2.6), [A("controle", 0.35, SOFA_Y, SOFA_Z + 0.15, 0.5, "dead", rot=0.25),
                                           A("pilha", X, Y, Z, 0.36, "panic" if q < 1 else "fallen", rot=q * 1.5 + (0.1 * math.sin(t * 30) if q < 1 else 0))],
                {"flag": q >= 1, "flagpos": (1.2, 4.6)})
    add(S(8), fall)
    add(S(9), lambda t, u: (Cam(-0.25, 0.95, 520, 2.5), [A("controle", 0.35, SOFA_Y, SOFA_Z + 0.15, 0.5, "dead", rot=0.25),
                                                       A("neto", -0.75, 0, 4.3, 0.7, "sad")], {}))
    add(S(10), lambda t, u: (Cam(0.35, 0.7, 610, 0.8), [A("controle", 0.35, SOFA_Y, SOFA_Z + 0.15, 0.5, "dead", rot=0.25),
                                                       A("pilha", 1.2, 0, 4.6, 0.36, "fallen", rot=1.5),
                                                       A("neto", -0.7, 0, 4.2, 0.7, "sad"),
                                                       A("vo", lerp(2.9, 1.0, ease(u)), abs(math.sin(t * 6)) * 0.03 * (u < 0.9), lerp(7.8, 5.0, ease(u)), 0.72, "laugh")],
                                            {"slippers": True}))

    def tap(t, u):
        bump = 0.0; hit = None
        for k0 in (0.25, 0.55):
            if 0 <= u - k0 < 0.12:
                bump = 0.08 * (1 - (u - k0) / 0.12); hit = k0
        expr = "dead" if u < 0.62 else "love"
        return (Cam(1.15, 1.2, 470, 3.25), [A("vo", 1.0, 0, 5.0, 0.72, "stern"),
                                            A("controle", 1.47, 1.0 - bump, 4.95, 0.42, expr, extra={"held": True})], {"tum": hit is not None})
    add(S(11), tap)
    add(S(12), lambda t, u: (Cam(1.5, 1.28, 470, 4.05), [A("vo", 1.0, 0, 5.0, 0.72, "sly"),
                                                       A("controle", 1.47, 1.0, 4.95, 0.42, "love", extra={"held": True})], {"hearts": True}))
    add(S(13), lambda t, u: (Cam(-0.35, 0.9, 520, 2.1), [A("neto", -0.4, 0, 4.2, 0.7, "sly")], {}))
    add(S(14), lambda t, u: (Cam(lerp(0.3, 0.6, u), 0.85, 560, lerp(0.9, 1.6, ease(u))), [A("controle", 1.42, 1.0, 4.55, 0.42, "love", extra={"held": True}),
                                                       A("vo", 0.95, 0, 4.6, 0.72, "sly"), A("neto", -0.8, 0, 3.9, 0.7, "sly")], {"tv": True}))
    return out


# ---------------------------------------------------------------- sound design
def sfx(path, tl, total):
    n = int((total + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(5)
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731

    def add(t0, sig, g=1.0):
        s0 = int(t0 * SR); e = min(n, s0 + len(sig))
        if s0 < n:
            out[s0:e] += g * sig[: e - s0]

    def env(L, a, d):
        tt = np.arange(L) / SR
        return np.minimum(1, tt / a) * np.exp(-tt / d)

    lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731
    tt = np.arange(n) / SR
    out += (0.006 * np.sin(2 * np.pi * 60 * tt) + 0.003 * lp(rng.standard_normal(n), 40)).astype(np.float32)
    for k in range(int(total)):  # pendulum clock: tick-tock
        L = int(0.04 * SR)
        add(k + 0.05, (np.sin(2 * np.pi * (2400 if k % 2 else 1900) * np.arange(L) / SR) * env(L, 0.0005, 0.006)).astype(np.float32), 0.12)

    def step(t0, g, pitch):
        L = int(0.12 * SR)
        add(t0, (np.sin(2 * np.pi * pitch * np.arange(L) / SR) * env(L, 0.001, 0.03) * 0.7 + lp(rng.standard_normal(L), 6) * env(L, 0.001, 0.02) * 0.5).astype(np.float32), g)
    t0 = S(2)
    for k in range(9):
        step(t0 + k * 0.22, 0.5, 150)
    for k in range(7):  # slippers
        L = int(0.18 * SR)
        add(S(10) + k * 0.5, (lp(rng.standard_normal(L), 3) * env(L, 0.02, 0.06)).astype(np.float32), 0.35)
    L = int(0.6 * SR)  # cushion lift whoosh
    add(S(4), (lp(rng.standard_normal(L), 10) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.6)
    L = int(0.25 * SR)  # battery pops out (spring "boing")
    f = np.linspace(300, 900, L)
    add(S(8), (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.002, 0.12)).astype(np.float32), 0.35)
    q_land = S(8) + 0.65 * (tl[8]["end"] - tl[8]["start"])
    for k, (dt, g) in enumerate(((0, 0.6), (0.18, 0.3), (0.3, 0.15))):  # metal clinks on the floor
        L = int(0.3 * SR)
        sig = sum(np.sin(2 * np.pi * fq * np.arange(L) / SR) for fq in (1800, 2650, 3900)) / 3 * env(L, 0.0005, 0.05)
        add(q_land + dt, sig.astype(np.float32), g)
    for k0 in (0.25, 0.55):  # the vó's two taps: TUM TUM
        L = int(0.25 * SR)
        thump = np.sin(2 * np.pi * 95 * np.arange(L) / SR) * env(L, 0.001, 0.05) + lp(rng.standard_normal(L), 4) * env(L, 0.0005, 0.01) * 0.6
        add(S(11, k0), thump.astype(np.float32), 0.9)
    L = int(0.08 * SR)  # TV switch on: click + static + little jingle
    add(S(14) + 0.2, (lp(rng.standard_normal(L), 2) * env(L, 0.0005, 0.01)).astype(np.float32), 0.5)
    L = int(0.6 * SR)
    add(S(14) + 0.25, (rng.standard_normal(L) * env(L, 0.01, 0.15) * 0.15).astype(np.float32), 0.5)
    for k, fq in enumerate((523, 659, 784, 1046)):
        L = int(0.3 * SR)
        add(S(14) + 0.5 + k * 0.14, (np.sin(2 * np.pi * fq * np.arange(L) / SR) * env(L, 0.005, 0.12)).astype(np.float32), 0.12)
    for tc, _ in shots(tl)[1:]:  # soft whoosh on cuts
        L = int(0.3 * SR)
        add(max(0, tc - 0.12), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.12)
    out = np.clip(out, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- render
LINE_REF = {}
CUR_TALK = (None, 0.0)  # (speaker, mouth openness) of the frame being drawn; read by close-up shots


def envelope(wav):
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    hop = sr // FPS
    m = len(a) // hop
    rms = np.sqrt(np.mean(a[: m * hop].reshape(m, hop) ** 2, axis=1))
    return np.clip(rms / (np.percentile(rms[rms > 0.005], 90) + 1e-6), 0, 1.2)


def text(c, s, x, y, size, color, center=True):
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s)
    if center:
        x -= e[4] / 2 + e[0]
    c.move_to(x, y); c.set_source_rgb(*color); c.show_text(s)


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


def caption_page(ls, u, per=3):
    """Captions longer than `per` lines are shown page by page while the line is spoken (u = 0..1), never cut off
    (found 15/12/2026: lines over 3 rows lost their ending on screen)."""
    if len(ls) <= per:
        return ls
    n = math.ceil(len(ls) / per)
    cuts = [round(k * len(ls) / n) for k in range(n + 1)]
    pages = [ls[a:b] for a, b in zip(cuts, cuts[1:])]
    total = sum(len(x) for x in ls)
    acc = 0.0
    for pg in pages:
        acc += sum(len(x) for x in pg) / total
        if u < acc:
            return pg
    return pages[-1]


def main(tl_path, mix, out, room=None, shotfn=None, sfxfn=None, thesis=("NA CASA DA VÓ,", "QUEM MANDA É ELE:"), tail=1.6, hz_shift=190, handle="@geladeiradavo"):
    room = room or (lambda c, cam, t, seed, ex, t0: draw_room(c, cam, t, seed, tv_on=1.0 if ex.get("tv") and t > t0 + 0.2 else 0.0))
    tl = json.loads(Path(tl_path).read_text())
    total = tl[-1]["end"] + tail
    env = envelope(mix)
    sh = (shotfn or shots)(tl)
    fx = Path(out).with_suffix(".sfx.wav")
    (sfxfn or sfx)(fx, tl, total)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", str(mix), "-i", str(fx), "-filter_complex",
                           "[1:a]apad=pad_dur=3[v];[v][2:a]amix=inputs=2:duration=longest:normalize=0[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}", str(out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    lines = [g for g in tl if "who" in g]
    for fi in range(int(total * FPS)):
        t = fi / FPS
        boil = (fi // 3) % 3
        i = max(k for k, (t0, _) in enumerate(sh) if t0 <= t + 1e-6)
        t0 = sh[i][0]; t1 = sh[i + 1][0] if i + 1 < len(sh) else total
        u = (t - t0) / max(0.1, t1 - t0)
        cam, acts, ex = sh[i][1](t, u)
        cam.hz += hz_shift  # subjects in the middle/lower part of the vertical frame, captions on top
        cur = next((g for g in lines if g["start"] - 0.05 <= t <= g["end"] + 0.05), None)
        speaker = cur["who"] if cur else None
        e = float(env[fi]) if fi < len(env) else 0.0
        if cur:  # owner, 16/12/2026: mouths must move on every line, whispers too -> normalise by the line's own loudness
            k0, k1 = int(cur["start"] * FPS), max(int(cur["start"] * FPS) + 1, int(cur["end"] * FPS))
            ref = LINE_REF.get((cur["start"], cur["end"]))
            if ref is None:
                seg = env[k0:k1]
                ref = LINE_REF[(cur["start"], cur["end"])] = float(np.percentile(seg, 85)) if len(seg) else 1.0
            e = float(np.clip(e / max(ref, 0.05), 0, 1.2))
        global CUR_TALK
        CUR_TALK = (speaker, e)
        shake = ex.get("shake", 0) * e
        if u < 0.08 and i > 0:
            shake += 3
        c.identity_matrix()
        c.translate(random.uniform(-shake, shake), random.uniform(-shake, shake))
        c.set_source_rgb(*D.PAPER); c.paint()
        room(c, cam, t, 700 + 11 * boil, ex, t0)
        if ex.get("rays"):
            a0 = acts[0]; x, y = cam.p(a0["X"], a0["Y"] + 0.35, a0["Z"])
            for k in range(16):
                a = k * 2 * math.pi / 16 + t * 0.5
                D.line(c, [(x + 180 * math.cos(a), y + 180 * math.sin(a)), (x + 420 * math.cos(a), y + 420 * math.sin(a))], 3, 60 + k, (0.8, 0.6, 0.3), 0.6)
        for a in sorted(acts, key=lambda q: -q["Z"]):
            if a["Z"] - cam.z0 < 0.35:
                continue
            gy = a["extra"].get("gy", 0.0 if a["Y"] < 0.05 else None)
            if gy is not None:
                sx_, sy_ = cam.p(a["X"], gy, a["Z"]); rs = cam.scale(a["Z"]) * 0.45 * a["size"] * (2.2 if a["n"] in ("vo", "neto") else 1.0)
                c.save(); c.translate(sx_, sy_); c.scale(1, 0.22)
                g_ = cairo.RadialGradient(0, 0, 0, 0, 0, rs); g_.add_color_stop_rgba(0, 0.1, 0.07, 0.05, 0.35); g_.add_color_stop_rgba(1, 0.1, 0.07, 0.05, 0)
                c.set_source(g_); c.arc(0, 0, rs, 0, 7); c.fill(); c.restore()
            x, yb = cam.p(a["X"], a["Y"], a["Z"])
            s = cam.scale(a["Z"]) * K * a["size"]
            D.TALK = min(1.0, e * 1.15) if a["n"] == speaker else None
            c.save(); c.translate(x, yb); c.rotate(a["lean"] + a["rot"])
            if D.TALK:  # squash and stretch with the voice
                c.scale(1 - 0.03 * D.TALK, 1 + 0.05 * D.TALK)
            if a["extra"].get("sq"):  # landing / impact squash (actions)
                c.scale(1 + 0.6 * a["extra"]["sq"], 1 - a["extra"]["sq"])
            c.translate(-x, -yb)
            rc = a["extra"].get("reach")  # actions: the character's own arms reach world points (hand, hug, point)
            if rc:
                pts = [cam.p(*w) for w in rc["pts"]]
                cos_, sin_ = math.cos(a["lean"] + a["rot"]), math.sin(a["lean"] + a["rot"])
                # the body is drawn rotated around (x, yb): bring the targets into the body's frame
                pts = [(x + (px - x) * cos_ + (py - yb) * sin_, yb - (px - x) * sin_ + (py - yb) * cos_) for px, py in pts]
                D.ARM_CTX = {"cx": x, "side": rc.get("side", 0), "pts": pts, "max": rc.get("max", 2.2) * 300 * s}
            FN[a["n"]](c, x, yb, s, a["expr"], seed=(sum(map(ord, a["n"])) % 997) + 37 * boil)
            D.ARM_CTX = None
            c.restore()
            D.TALK = None
            if a["extra"].get("held"):
                held_hand(c, x - 10 * s, yb - 40 * s, s * 1.4, 90 + boil)
        if ex.get("post"):
            ex["post"](c, t, boil)
        if ex.get("flag"):
            x, y = cam.p(ex["flagpos"][0] + 0.25, 0, ex["flagpos"][1])
            sc = cam.scale(ex["flagpos"][1]) / 300
            D.line(c, [(x, y), (x, y - 170 * sc)], 3, 77)
            D.shape(c, [(x, y - 170 * sc), (x + 70 * sc, y - 150 * sc), (x, y - 128 * sc)], (1, 1, 1), 2.5, 78)
        if ex.get("tum"):
            text(c, "TUM!", 560, 560, 80, (0.8, 0.25, 0.22))
        if ex.get("hearts"):
            for k in range(6):
                heart(c, 360 + 230 * math.cos(k * 1.1 + t), 760 - ((t * 120 + k * 90) % 520), 30, (0.86, 0.32, 0.38), 990 + k + boil)
        # overlay: grain-vignette + thesis + captions
        c.identity_matrix()
        g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.78)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.2, 0.15, 0.1, 0.22)
        c.set_source(g); c.paint()
        y0 = 160
        if t < 6.2 and thesis and thesis[0]:
            c.set_source_rgba(*D.PAPER, 0.85); c.rectangle(0, 95, W, 150); c.fill()
            text(c, thesis[0], W / 2, 150, 46, D.INK)
            text(c, thesis[1], W / 2, 205, 46, (0.6, 0.14, 0.12))
            y0 = 290
        if ex.get("overlay"):
            ex["overlay"](c, t, boil)
        if cur and not ex.get("nocap"):
            on = speaker in [a["n"] for a in acts]
            txt = cur["text"] if on else f"{NAMES.get(speaker, speaker)}: {cur['text']}"
            col = (0.6, 0.14, 0.12) if speaker == "vo" else (0.2, 0.3, 0.55)
            ls = caption_page(wrap(c, txt, 34, W - 110), (t - cur["start"]) / max(0.1, cur["end"] - cur["start"]))
            c.set_source_rgba(*D.PAPER, 0.85); c.rectangle(30, y0 - 40, W - 60, 44 * len(ls) + 18); c.fill()
            for j, ln in enumerate(ls):
                text(c, ln, W / 2, y0 + j * 44, 34, col)
        c.select_font_face("Comic Relief"); c.set_font_size(18); c.set_source_rgba(0.4, 0.35, 0.3, 0.8)
        c.move_to(W - 30 - c.text_extents(handle)[4], 60); c.show_text(handle)
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print("done", out, f"{total:.1f}s", len(sh), "shots")


if __name__ == "__main__":
    main(*sys.argv[1:4])

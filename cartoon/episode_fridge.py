#!/usr/bin/env python3
"""Ceia da Vó, parte 1, redrawn in the approved v2 pattern (owner, 11/12/2026): v2 characters, the fridge interior
built in depth (glass shelves, back wall, crisper, light), the vó's kitchen outside, one camera per line, lip-sync,
sound effects and a cliffhanger card. Reuses episode_v2.main (same renderer as the remote-control episode).

python cartoon/episode_fridge.py <timeline.json> <mix.wav> <out.mp4>"""
import math
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import design_b as D  # noqa: E402
import episode_v2 as E  # noqa: E402
import scene_test as ST  # noqa: E402
from scene_test import Cam, lerp, ease  # noqa: E402

W, H, SR = E.W, E.H, E.SR
XL, XR = -1.3, 1.3          # fridge interior
FRONT, BACK = 2.6, 4.3      # shelf depth
SHELVES = (0.0, 1.0, 2.0)   # glass shelves (Y)
CEIL, BOTTOM = 3.0, -0.65
ZC = 3.35                   # where the cast stands
TOP, MID = 2.0, 1.0


# ---------------------------------------------------------------- the fridge interior
def quad(c, pts, fill, lw, seed, alpha=1.0):
    D.path(c, pts); c.set_source_rgba(*fill, alpha); c.fill_preserve(); c.set_source_rgba(*D.INK, 0.9); c.set_line_width(lw); c.stroke()


HIDE_PROPS = set()  # background props to leave out (render2d: a character of the episode is not also scenery)


def draw_fridge(c, cam, t, seed, ex, t0):
    c.set_source_rgb(0.16, 0.17, 0.2); c.paint()  # outside the opening: the dark kitchen (door closed)
    p = cam.p
    back = [p(XL, CEIL, BACK), p(XR, CEIL, BACK), p(XR, BOTTOM, BACK), p(XL, BOTTOM, BACK)]
    quad(c, back, (0.86, 0.92, 0.95), 3, seed)
    for i in range(1, 13):  # cooling plate ribs
        x = XL + i * (XR - XL) / 13
        D.line(c, [p(x, CEIL - 0.15, BACK), p(x, 0.1, BACK)], 1.2, seed + i, (0.6, 0.7, 0.78), 0.3)
    for side, X in ((-1, XL), (1, XR)):  # side walls with shelf rails
        wall = [p(X, CEIL, FRONT), p(X, CEIL, BACK), p(X, BOTTOM, BACK), p(X, BOTTOM, FRONT)]
        quad(c, wall, (0.78, 0.85, 0.9), 3, seed + 20 + side)
        for y in SHELVES + (0.5, 1.5, 2.5):
            D.line(c, [p(X, y - 0.04, FRONT), p(X, y - 0.04, BACK)], 1.5, seed + 30 + int(y * 10), (0.55, 0.62, 0.7), 0.3)
    quad(c, [p(XL, CEIL, FRONT), p(XR, CEIL, FRONT), p(XR, CEIL, BACK), p(XL, CEIL, BACK)], (0.8, 0.86, 0.9), 3, seed + 40)
    # light bulb + glow
    bx, by = p(0, CEIL - 0.08, BACK - 0.3)
    g = cairo.RadialGradient(bx, by, 0, bx, by, cam.scale(BACK) * 2.2)
    g.add_color_stop_rgba(0, 1, 0.98, 0.85, 0.55); g.add_color_stop_rgba(1, 1, 0.98, 0.85, 0)
    c.set_source(g); c.paint()
    D.shape(c, D.ell(bx, by, 0.16 * cam.scale(BACK), 0.08 * cam.scale(BACK), 16), (1, 0.98, 0.8), 2, seed + 41)
    # crisper drawer (bottom) with lettuce and a carrot showing through
    cr = [p(XL + 0.05, -0.05, FRONT + 0.02), p(XR - 0.05, -0.05, FRONT + 0.02), p(XR - 0.05, BOTTOM + 0.05, FRONT + 0.02), p(XL + 0.05, BOTTOM + 0.05, FRONT + 0.02)]
    for k in range(5):
        lx, ly = p(XL + 0.4 + k * 0.5, -0.3, FRONT + 0.4)
        D.shape(c, D.shaggy(lx, ly, 0.22 * cam.scale(FRONT + 0.4), 0.14 * cam.scale(FRONT + 0.4), seed + 50 + k, spikes=12), (0.5, 0.72, 0.35), 2, seed + 55 + k)
    quad(c, cr, (0.75, 0.9, 0.8), 3, seed + 60, 0.55)
    hx, hy = p(0, -0.18, FRONT + 0.02)
    D.shape(c, D.ell(hx, hy, 0.3 * cam.scale(FRONT), 0.05 * cam.scale(FRONT), 16), (0.9, 0.95, 0.95), 2, seed + 61)
    # background props on the shelves (behind the cast)
    for (X, Y, kind) in ((-1.0, MID, "leite"), (1.05, TOP, "pote2"), (-0.95, 0.0, "pudim"), (0.6, 0.0, "manteiga")):
        if kind in HIDE_PROPS:
            continue
        prop(c, cam, X, Y, BACK - 0.35, kind, seed + 70)
    # glass shelves (top surfaces), drawn before the cast
    for y in SHELVES:
        surf = [p(XL, y, FRONT), p(XR, y, FRONT), p(XR, y, BACK), p(XL, y, BACK)]
        D.path(c, surf); c.set_source_rgba(0.75, 0.88, 0.95, 0.45); c.fill()
        D.line(c, [p(XL, y, BACK), p(XR, y, BACK)], 2, seed + 80 + int(y * 10))
    if ex.get("pre"):
        ex["pre"](c, cam, t)


def draw_trims(c, cam, seed):
    """Front plastic trims of the shelves + the cabinet frame (drawn over the cast's feet)."""
    p = cam.p
    for y in SHELVES:
        tr = [p(XL, y + 0.03, FRONT), p(XR, y + 0.03, FRONT), p(XR, y - 0.06, FRONT), p(XL, y - 0.06, FRONT)]
        quad(c, tr, (0.97, 0.97, 0.95), 3, seed + 90 + int(y * 10))
    fr_out = [p(XL - 0.25, CEIL + 0.25, FRONT), p(XR + 0.25, CEIL + 0.25, FRONT), p(XR + 0.25, BOTTOM - 0.2, FRONT), p(XL - 0.25, BOTTOM - 0.2, FRONT)]
    fr_in = [p(XL, CEIL, FRONT), p(XR, CEIL, FRONT), p(XR, BOTTOM, FRONT), p(XL, BOTTOM, FRONT)]
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    D.path(c, fr_out); D.path(c, fr_in[::-1]); c.set_source_rgb(0.95, 0.94, 0.9); c.fill(); c.restore()
    D.line(c, fr_in, 3.5, seed + 95, closed=True)
    D.line(c, fr_out, 3.5, seed + 96, closed=True)


def prop(c, cam, X, Y, Z, kind, seed):
    x, y = cam.p(X, Y, Z); s = cam.scale(Z) / 300
    if kind == "leite":
        D.shape(c, [(x - 30 * s, y), (x + 30 * s, y), (x + 30 * s, y - 120 * s), (x, y - 150 * s), (x - 30 * s, y - 120 * s)], (0.96, 0.96, 0.98), 3, seed)
        D.shape(c, [(x - 30 * s, y - 40 * s), (x + 30 * s, y - 40 * s), (x + 30 * s, y - 80 * s), (x - 30 * s, y - 80 * s)], (0.45, 0.6, 0.85), 2, seed + 1)
    elif kind == "pote2":
        D.shape(c, D.smooth([(x - 40 * s, y), (x - 45 * s, y - 60 * s), (x + 45 * s, y - 60 * s), (x + 40 * s, y)], 3), (0.95, 0.75, 0.4), 3, seed + 2)
        D.shape(c, [(x - 48 * s, y - 60 * s), (x + 48 * s, y - 60 * s), (x + 48 * s, y - 75 * s), (x - 48 * s, y - 75 * s)], (0.85, 0.3, 0.3), 2.5, seed + 3)
    elif kind == "pudim":
        D.shape(c, D.ell(x, y - 6 * s, 70 * s, 14 * s, 24), (0.95, 0.95, 0.92), 2.5, seed + 4)
        D.shape(c, D.smooth([(x - 50 * s, y - 10 * s), (x - 40 * s, y - 70 * s), (x + 40 * s, y - 70 * s), (x + 50 * s, y - 10 * s)], 4), (0.95, 0.8, 0.45), 3, seed + 5)
        D.shape(c, D.ell(x, y - 70 * s, 40 * s, 10 * s, 18), (0.7, 0.4, 0.2), 2.5, seed + 6)
    elif kind == "manteiga":
        D.shape(c, [(x - 50 * s, y), (x + 50 * s, y), (x + 45 * s, y - 40 * s), (x - 45 * s, y - 40 * s)], (0.98, 0.92, 0.6), 3, seed + 7)


# ---------------------------------------------------------------- shots
def shots(tl):
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731
    A = lambda n, X, Y, Z, size, expr, lean=0.0, rot=0.0, extra=None: {"n": n, "X": X, "Y": Y, "Z": Z, "size": size, "expr": expr,  # noqa: E731
                                                                     "lean": lean, "rot": rot, "extra": dict({"gy": Y}, **(extra or {}))}
    out = []

    def add(t0, fn):
        out.append((t0, fn))

    def cast(t, moods=None, ovo_x=0.15, bounce=None):
        m = {"pote": "sneaky", "garrafa": "proud", "tomate": "excited", "ovo": "panic", "limao": "sarcastic"}
        m.update(moods or {})
        b = bounce or {}
        return [A("pote", -0.55, TOP, ZC, 0.42, m["pote"]),
                A("garrafa", 0.55, TOP, ZC, 0.5, m["garrafa"]),
                A("tomate", -0.7, MID + b.get("tomate", 0), ZC, 0.48, m["tomate"], extra={"gy": MID}),
                A("ovo", ovo_x, MID + b.get("ovo", 0), ZC, 0.45, m["ovo"], extra={"gy": MID}),
                A("limao", 0.78, MID, ZC, 0.5, m["limao"])]

    trims = lambda ex: dict(ex, post=None)  # noqa: E731

    def inside(cam, acts, ex=None):
        ex = dict(ex or {})
        prev = ex.get("post")

        def post(c, t, boil, cam=cam, prev=prev):
            draw_trims(c, cam, 900 + 11 * boil)
            if prev:
                prev(c, t, boil)
        ex["post"] = post
        return cam, acts, ex

    # 0 ovo runs in along the middle shelf: "Gente! A vó tá no telefone..."
    def s0(t, u):
        q = ease(min(1.0, u * 1.8))
        run = abs(math.sin(t * 16)) * 0.05 * (q < 1)
        acts = cast(t, {"tomate": "excited", "limao": "sarcastic"}, ovo_x=lerp(1.25, 0.1, q), bounce={"ovo": run})
        return inside(Cam(0.0, 1.45, 460, lerp(-0.6, 0.7, ease(u))), acts, {"steps": True})
    add(0, s0)

    # 1 the vó on the phone in her kitchen (outside)
    def s1(t, u):
        cam = Cam(lerp(1.0, 1.15, u), 1.3, 470, lerp(4.0, 4.6, ease(u)))
        X, Z = 1.0, 7.6

        def phone(c, t, boil, cam=cam):
            x, yb = cam.p(X, 0, Z); s = cam.scale(Z) * E.K * 0.75
            hx, hy = x + 175 * s, yb - 470 * s
            D.shape(c, D.smooth([(hx - 18 * s, hy - 60 * s), (hx + 22 * s, hy - 66 * s), (hx + 30 * s, hy + 70 * s), (hx - 10 * s, hy + 76 * s)], 4), (0.82, 0.25, 0.22), 3, 31 + boil)
            cord = [(hx + 10 * s + 18 * s * math.sin(k * 1.3 + t * 2), hy + 76 * s + k * 26 * s) for k in range(16)]
            D.line(c, D.smooth(cord, 4, False), 2.5, 33 + boil)
            D.noodle_arm(c, x + 70 * s, yb - 330 * s, hx, hy + 30 * s, 40 * s, 35 + boil, lw=4, fingers=4)
        return cam, [{"n": "vo", "X": X, "Y": 0, "Z": Z, "size": 0.75, "expr": "laugh", "lean": 0.03 * math.sin(t * 3), "rot": 0, "extra": {}}], {"post": phone, "kitchen": True}
    add(S(1), s1)

    # 2 tomate jumps for joy
    def s2(t, u):
        j = abs(math.sin(t * 7)) * 0.16
        acts = cast(t, {"tomate": "excited"}, bounce={"tomate": j})
        return inside(Cam(-0.6, 1.22, 520, 1.95), acts, {"confetti": True})
    add(S(2), s2)

    # 3 garrafa, low angle, the diva moment
    add(S(3), lambda t, u: inside(Cam(0.5, 2.3, 560, lerp(1.55, 1.95, ease(u))), cast(t, {"garrafa": "dramatic", "tomate": "excited"}), {"rays2": (0.55, TOP + 0.4)}))

    # 4 limão kills the mood; tomate deflates behind
    add(S(4), lambda t, u: inside(Cam(lerp(0.4, 0.6, u), 1.3, 500, lerp(1.5, 2.1, ease(u))),
                                  cast(t, {"limao": "sarcastic", "tomate": "scared" if u > 0.55 else "excited", "ovo": "whisper"})))

    # 5 the vó, outside, looking at the fridge: "vou ter que abrir espaço"
    def s5(t, u):
        cam = Cam(lerp(1.2, 1.35, u), 1.45, 520, lerp(4.4, 5.6, ease(u)))
        return cam, [{"n": "vo", "X": 1.2, "Y": 0, "Z": 7.6, "size": 0.75, "expr": "sly", "lean": 0, "rot": 0, "extra": {}}], {"kitchen": True, "suspense": True}
    add(S(5), s5)

    # 6 pote whispers; everyone leans in; crash zoom at the end
    def s6(t, u):
        z = lerp(1.2, 1.5, ease(u)) + (0.6 * ease((u - 0.8) / 0.2) if u > 0.8 else 0)
        acts = cast(t, {"pote": "sneaky", "tomate": "scared", "ovo": "whisper", "limao": "nervous", "garrafa": "scared"})
        for a in acts:
            a["lean"] = -0.08 if a["X"] > -0.55 else 0.0
        return inside(Cam(-0.35, 2.0, 470, z - 0.2), acts)
    add(S(6), s6)

    # 7 door opens: light floods, the vó's face fills the frame, everyone freezes
    def s7(t, u):
        cam = Cam(0.0, 1.45, 470, 0.6)
        acts = cast(t, {"pote": "busted", "tomate": "scared", "ovo": "panic", "limao": "scared", "garrafa": "scared"})
        rise = ease(min(1.0, u * 2.5)) * (1 - ease(max(0.0, (u - 0.85) / 0.15)))

        def vo_face(c, t, boil):
            g = cairo.RadialGradient(W / 2, H * 0.9, 0, W / 2, H * 0.9, H * 0.9)
            g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.75 * rise); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.25 * rise)
            c.set_source(g); c.paint()
            yb = H + 820 - 640 * rise
            D.vo(c, W / 2, yb, 1.75, "sly", 61 + boil)
        return inside(cam, acts, {"post": vo_face, "shake": 6, "door": True})
    add(S(7), s7)

    # 8 ovo screams the news
    add(S(8), lambda t, u: inside(Cam(0.15, 1.2, 520, 2.15), cast(t, {"ovo": "panic", "tomate": "scared", "limao": "scared"}), {"shake": 10}))

    # 9 limão: "O primeiro nome da lista é..." slow push to an extreme close, the others turn to him
    add(S(9), lambda t, u: inside(Cam(lerp(0.6, 0.78, u), 1.25, 520, lerp(1.6, 2.45, ease(u))),
                                  cast(t, {"limao": "nervous", "ovo": "whisper", "tomate": "scared"}), {"heart": True}))

    # 10 cliffhanger card: the list on the fridge door, first name hidden under a magnet
    def card(t, u):
        def draw(c, t, boil):
            c.identity_matrix()
            c.set_source_rgb(0.95, 0.94, 0.9); c.paint()
            D.graphite(c, [(0, 0), (W, 0), (W, H), (0, H)], 5 + boil, dark=0.25, side=(1, 0.3), dense=0.6)
            zoom = 1 + 0.06 * u
            c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.rotate(-0.04); c.translate(-W / 2, -H / 2)
            sheet = [(150, 360), (575, 350), (585, 930), (140, 945)]
            D.shape(c, sheet, (1, 0.99, 0.94), 4, 7 + boil)
            for k in range(9):
                D.line(c, [(170, 520 + k * 46), (560, 515 + k * 46)], 1.2, 20 + k, (0.6, 0.7, 0.85), 0.3)
            for tx, ty, rot in ((300, 360, -0.2), (430, 352, 0.25)):
                c.save(); c.translate(tx, ty); c.rotate(rot)
                c.set_source_rgba(0.95, 0.9, 0.6, 0.85); c.rectangle(-45, -14, 90, 28); c.fill(); c.restore()
            E.text(c, "CEIA DA VÓ", 362, 450, 48, (0.6, 0.14, 0.12))
            E.text(c, "quem sai da geladeira:", 362, 500, 30, D.INK)
            E.text(c, "1. ", 200, 575, 40, D.INK, center=False)
            D.line(c, [(250, 590), (540, 585)], 2, 40 + boil)
            for k, txt in enumerate(("2. ????", "3. ????")):
                E.text(c, txt, 200, 655 + k * 70, 40, (0.4, 0.38, 0.36), center=False)
            # heart magnet hiding the first name
            E.heart(c, 400, 560, 80, (0.86, 0.3, 0.36), 50 + boil)
            c.identity_matrix()
            if u > 0.25:
                E.text(c, "CONTINUA...", W / 2, 1110, 62, (0.6, 0.14, 0.12))
        return Cam(0, 1.4, 500, 0), [], {"overlay": draw, "nocap": True}
    add(tl[-1]["end"] + 0.25, card)
    return out


def kitchen_room(c, cam, t, seed, ex, t0):
    if ex.get("kitchen"):
        ST.draw_set(c, cam, seed)
    else:
        draw_fridge(c, cam, t, seed, ex, t0)
    if ex.get("rays2"):
        x, y = cam.p(ex["rays2"][0], ex["rays2"][1], ZC)
        for k in range(18):
            a = k * 2 * math.pi / 18 + t * 0.6
            D.line(c, [(x + 130 * math.cos(a), y + 130 * math.sin(a)), (x + 520 * math.cos(a), y + 520 * math.sin(a))], 3, 60 + k, (0.85, 0.65, 0.3), 0.6)


def confetti_post(c, t):
    for k in range(26):
        x = (k * 97 + 40) % W
        y = ((t * 260 + k * 131) % (H * 0.7)) + 200
        c.save(); c.translate(x, y); c.rotate(t * 4 + k)
        c.set_source_rgb(*((0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.95, 0.8, 0.3), (0.4, 0.75, 0.4))[k % 4]); c.rectangle(-6, -3, 12, 6); c.fill(); c.restore()


# ---------------------------------------------------------------- sound design
def sfx(path, tl, total):
    n = int((total + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(9)
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731
    tt = np.arange(n) / SR
    lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731

    def add(t0, sig, g=1.0):
        s0 = int(t0 * SR); e = min(n, s0 + len(sig))
        if 0 <= s0 < n:
            out[s0:e] += g * sig[: e - s0]

    def env(L, a, d):
        x = np.arange(L) / SR
        return np.minimum(1, x / a) * np.exp(-x / d)

    def tone_(f, L):
        return np.sin(2 * np.pi * f * np.arange(L) / SR)

    # fridge hum inside, kitchen room tone outside
    inside = np.ones(n, np.float32)
    for i in (1, 5):
        a, b = int(S(i) * SR), int(tl[i]["end"] * SR + 0.2 * SR)
        inside[a:b] = 0.25
    hum = 0.02 * np.sin(2 * np.pi * 55 * tt) + 0.012 * np.sin(2 * np.pi * 110 * tt) + 0.006 * lp(rng.standard_normal(n), 30)
    out += (hum * lp(inside, 2000)).astype(np.float32)
    # ovo's tiny running feet
    for k in range(10):
        L = int(0.06 * SR)
        add(0.25 + k * 0.17, (tone_(900, L) * env(L, 0.0005, 0.01)).astype(np.float32), 0.25)
    # tomate boings on every jump
    for k in range(5):
        L = int(0.22 * SR); f = np.linspace(220, 520, L)
        add(S(2) + 0.1 + k * 0.45, (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.003, 0.09)).astype(np.float32), 0.25)
    # garrafa: sparkle + little fanfare chord
    for k, f in enumerate((1568, 2093, 2637, 3136)):
        L = int(0.25 * SR)
        add(S(3) + 0.05 + k * 0.07, (tone_(f, L) * env(L, 0.002, 0.08)).astype(np.float32), 0.08)
    L = int(1.2 * SR)
    add(S(3) + 0.35, (sum(tone_(f, L) for f in (392, 494, 587)) / 3 * env(L, 0.08, 0.5)).astype(np.float32), 0.1)
    # limão: deflating whistle for the tomate's mood
    L = int(0.9 * SR); f = np.linspace(900, 200, L)
    add(S(4, 0.55), (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.02, 0.5)).astype(np.float32), 0.07)
    # suspense drone under the vó and the pote
    L = int((tl[6]["end"] - S(5)) * SR)
    dr = (tone_(73, L) + 0.6 * tone_(77.8, L)) * np.minimum(1, np.arange(L) / (1.5 * SR))
    add(S(5), (dr * 0.5).astype(np.float32), 0.06)
    # door: seal pop, light buzz, sting
    L = int(0.15 * SR)
    add(S(7), (lp(rng.standard_normal(L), 3) * env(L, 0.001, 0.03)).astype(np.float32), 0.6)
    L = int(1.4 * SR)
    add(S(7) + 0.05, (tone_(120, L) * 0.4 * env(L, 0.05, 0.8)).astype(np.float32), 0.15)
    add(S(7) + 0.05, (sum(tone_(f, L) for f in (233, 247, 370)) / 3 * env(L, 0.01, 0.6)).astype(np.float32), 0.22)
    L = int(0.2 * SR)  # door shuts
    add(tl[7]["end"] - 0.1, (tone_(80, L) * env(L, 0.002, 0.05) + lp(rng.standard_normal(L), 4) * env(L, 0.001, 0.02) * 0.4).astype(np.float32), 0.5)
    # heartbeat under the limão's last line
    for k in range(4):
        for dt, g in ((0, 0.5), (0.18, 0.35)):
            L = int(0.15 * SR)
            add(S(9) + k * 0.6 + dt, (tone_(55, L) * env(L, 0.003, 0.05)).astype(np.float32), g)
    # dun dun DUN on the card
    t_card = tl[-1]["end"] + 0.25
    for k, (f, d) in enumerate(((147, 0.25), (139, 0.25), (110, 1.2))):
        L = int(d * 1.3 * SR)
        sig = (tone_(f, L) + 0.5 * tone_(f * 2, L) + 0.3 * tone_(f * 3, L)) * env(L, 0.01, d)
        add(t_card + k * 0.35, (sig / 1.8).astype(np.float32), 0.3)
    # soft whoosh on every cut
    for tc, _ in shots(tl)[1:]:
        L = int(0.3 * SR)
        add(max(0, tc - 0.12), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.1)
    out = np.clip(out, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


def shots_with_fx(tl):
    """Wrap shots to add confetti / heartbeat pulses through the generic post hook."""
    out = []
    for t0, fn in shots(tl):
        def wrapped(t, u, fn=fn):
            cam, acts, ex = fn(t, u)
            if ex.get("confetti"):
                prev = ex.get("post")
                ex["post"] = lambda c, t, b, prev=prev: (prev(c, t, b) if prev else None, confetti_post(c, t))
            if ex.get("heart"):
                prev2 = ex.get("overlay")

                def pulse(c, t, b, prev2=prev2):
                    k = max(0.0, math.sin(t * math.pi / 0.6 * 2)) ** 8
                    c.set_source_rgba(0.5, 0.05, 0.05, 0.18 * k); c.paint()
                    if prev2:
                        prev2(c, t, b)
                ex["overlay"] = pulse
            return cam, acts, ex
        out.append((t0, wrapped))
    return out


if __name__ == "__main__":
    E.main(sys.argv[1], sys.argv[2], sys.argv[3], room=kitchen_room, shotfn=shots_with_fx, sfxfn=sfx,
           thesis=("A VÓ AVISOU QUE", "A CEIA É AQUI:"), tail=2.9, hz_shift=170)

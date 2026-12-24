#!/usr/bin/env python3
"""Wild Rank option 2 simulation renderer (owner, 13/12/2026): animated duel show in the hand-drawn style.
Studio with the two hosts behind a desk (lip-sync on the one speaking), cutaways to the river with the fighters,
stat cards with real numbers, winner card, music bed + ending jingle. English voices, Portuguese captions.

    python cartoon/duel2d.py <episode.json> <timeline.json> <mix.wav> <out.mp4>
"""
import json
import math
import random
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import design_b as D  # noqa: E402
import design_duel as DU  # noqa: E402
import episode_v2 as E  # noqa: E402
import music2d as MU  # noqa: E402
import episode_fridge as FR  # noqa: E402
from scene_test import Cam, lerp, ease  # noqa: E402

W, H, SR = E.W, E.H, E.SR
E.FN.update({"hoot": DU.owl, "zip": DU.gecko})
E.NAMES.update({"hoot": "PROF. HOOT", "zip": "ZIP", "croc": "CROCODILO", "hippo": "HIPOPÓTAMO"})
HOOT, ZIP = (-0.55, 0.0, 4.0), (0.62, 0.0, 4.0)


SIGN = ["HOOT & ZIP", "WHO WOULD WIN?"]  # studio sign; episode "sign_text" overrides (Quem Venceria?, 21/12/2026)
LANG = "pt"  # on-screen text language: "pt" for the owner's preview, "en" for the channel
EN = {"VENCEDOR": "WINNER", "HIPOPÓTAMO": "HIPPO", "CROCODILO": "CROCODILE", "semana passada": "last week",
      "VENCEDOR: HIPOPÓTAMO": "WINNER: HIPPO", "PERDEDOR: o lanche do Zip": "LOSER: Zip's lunch", "PRÓXIMO DUELO:": "NEXT DUEL:",
      "TEXUGO-DO-MEL vs NAJA": "HONEY BADGER vs COBRA", "(o Zip já apostou na naja)": "(Zip already bet on the cobra)",
      "FORÇA DA MORDIDA": "BITE FORCE", "MORDIDA": "BITE", "PESO": "WEIGHT", "Crocodilo": "Crocodile", "Hipopótamo": "Hippo",
      "Hipopótamo (macho grande)": "Hippo (big male)", "Crocodilo-do-nilo": "Nile crocodile", "+3.000 kg": "3,000+ kg",
      "~3.700 psi": "~3,700 psi", "~1.800 psi": "~1,800 psi", "até ~750 kg": "up to ~750 kg"}



def _voice_open(t):
    """True while the current line's voice is loud enough for an open mouth (same envelope as the hosts' lip-sync)."""
    ev = sys.modules.get("episode_v2")
    if ev is None or getattr(ev, "CUR_TALK", None) is None:
        return (t * 7) % 1 < 0.55
    return ev.CUR_TALK[1] > 0.22

def text(c, s, x, y, size, col, center=True):
    if LANG == "en":
        s = EN.get(s, s)
    E.text(c, s, x, y, size, col, center)


def studio(c, cam, t, seed):
    c.set_source_rgb(0.2, 0.22, 0.32); c.paint()
    # back wall with light rays and the show sign
    cx, cy = cam.p(0, 2.2, 7)
    for k in range(14):
        a = k * 2 * math.pi / 14 + t * 0.15
        c.move_to(cx, cy); c.line_to(cx + 1400 * math.cos(a), cy + 1400 * math.sin(a)); c.line_to(cx + 1400 * math.cos(a + 0.18), cy + 1400 * math.sin(a + 0.18)); c.close_path()
        c.set_source_rgba(1, 0.9, 0.6, 0.06); c.fill()
    sx, sy = cam.p(-1.3, 2.9, 7); ex_, ey = cam.p(1.3, 1.5, 7)
    D.shape(c, [(sx, sy), (ex_, sy), (ex_, ey), (sx, ey)], (0.95, 0.85, 0.35), 4, seed)
    sc = cam.scale(7) / 300
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    # Caça-falhas 23/12/2026: in Zeca's close-ups the sign runs off the frame and its letters were cut ("JEM VENCERIA?").
    # The lettering now sits on the VISIBLE part of the sign, shrunk to fit it; if too little of the sign shows, no text.
    vx0, vx1 = max(sx, 14), min(ex_, W - 14)
    if vx1 - vx0 > 220:
        mx = (vx0 + vx1) / 2
        fit = lambda txt, size: min(size, 0.92 * (vx1 - vx0) / max(1, 0.56 * len(txt)))  # noqa: E731
        text(c, SIGN[0], mx, sy + (ey - sy) * 0.45, fit(SIGN[0], 120 * sc * min(1.0, 9 / max(9, len(SIGN[0])))), (0.6, 0.14, 0.12))
        text(c, SIGN[1], mx, sy + (ey - sy) * 0.85, fit(SIGN[1], 60 * sc), D.INK)
    # floor
    yf = cam.p(0, 0, 7)[1]
    c.set_source_rgb(0.3, 0.25, 0.32); c.rectangle(0, yf, W, H); c.fill()
    for i in range(-10, 11):
        D.line(c, [cam.p(i * 0.5, 0, 1.0), cam.p(i * 0.5, 0, 7)], 1.2, seed + 20 + i, (0.5, 0.45, 0.55), 0.2)


def desk(c, cam, seed):
    a = cam.p(-1.4, 0.62, 3.55); b = cam.p(1.5, 0.62, 3.55); bb = cam.p(1.5, -0.2, 3.55); ab = cam.p(-1.4, -0.2, 3.55)
    D.shape(c, [a, b, bb, ab], (0.55, 0.3, 0.25), 4, seed)
    D.shape(c, [a, b, cam.p(1.5, 0.62, 3.9), cam.p(-1.4, 0.62, 3.9)], (0.65, 0.38, 0.3), 3, seed + 1)
    mx = (a[0] + b[0]) / 2; my = (a[1] + bb[1]) / 2
    if cam.scale(3.55) / 300 < 1.4:  # in close-ups the giant letters only look like stray shapes
        text(c, "VS", mx, my + 20 * cam.scale(3.55) / 300, 90 * cam.scale(3.55) / 300, (0.98, 0.85, 0.35))
    # coffee mug for Hoot, little trophy for Zip
    mx2, my2 = cam.p(-0.15, 0.62, 3.7); s2 = cam.scale(3.7) / 300
    D.shape(c, [(mx2 - 22 * s2, my2), (mx2 + 22 * s2, my2), (mx2 + 20 * s2, my2 - 50 * s2), (mx2 - 20 * s2, my2 - 50 * s2)], (0.95, 0.95, 0.95), 2.4, seed + 2)


def river(c, t, u, seed, push=1.0):
    """Cutaway: African river at golden hour."""
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.98, 0.82, 0.55); g.add_color_stop_rgb(0.55, 0.96, 0.9, 0.75); g.add_color_stop_rgb(0.56, 0.45, 0.62, 0.6); g.add_color_stop_rgb(1, 0.3, 0.45, 0.5)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 0.95, 0.7, 0.9); c.arc(560, 260, 90, 0, 7); c.fill()
    for k in range(5):  # acacia silhouettes on the horizon
        x = 60 + k * 170
        D.line(c, [(x, 704), (x + 6, 620)], 6, seed + k, (0.35, 0.3, 0.22))
        D.shape(c, D.ell(x + 6, 610, 60, 18, 20), (0.45, 0.42, 0.25), 2, seed + 10 + k)
    for k in range(9):  # ripples
        y = 760 + k * 55 + 6 * math.sin(t * 2 + k)
        D.line(c, [(40 + (k * 97) % 300, y), (200 + (k * 97) % 300, y)], 2, seed + 20 + k, (0.85, 0.92, 0.95), 0.2)


def card_bars(c, title, rows, u, seed):
    """Stat card: title + bars that grow (rows = [(label, value_text, frac, colour)])."""
    c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(40, 330, W - 80, 120 + 170 * len(rows)); c.fill()
    D.line(c, [(40, 330), (W - 40, 330), (W - 40, 450 + 170 * len(rows)), (40, 450 + 170 * len(rows))], 4, seed, closed=True)
    text(c, title, W / 2, 400, 46, (0.6, 0.14, 0.12))
    for k, (lab, val, frac, col) in enumerate(rows):
        y = 470 + k * 170
        text(c, lab, 70, y + 20, 34, D.INK, center=False)
        w = (W - 160) * frac * ease(min(1.0, u * 2.2))
        D.shape(c, [(70, y + 45), (70 + max(w, 6), y + 45), (70 + max(w, 6), y + 105), (70, y + 105)], col, 3, seed + 1 + k)
        if u > 0.35:
            text(c, val, 80 + max(w, 6) + 10 if w < W - 380 else W - 230, y + 90, 36, D.INK, center=False)


def build_shots_v1(tl):
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731
    out = []

    def hosts(moods, look=None):
        return [{"n": "hoot", "X": HOOT[0], "Y": 0, "Z": HOOT[2], "size": 0.95, "expr": moods[0], "lean": 0, "rot": 0, "extra": {}},
                {"n": "zip", "X": ZIP[0], "Y": 0, "Z": ZIP[2], "size": 1.0, "expr": moods[1], "lean": 0, "rot": 0, "extra": {}}]

    def studio_shot(cam_fn, moods, extra=None):
        def fn(t, u):
            cam = cam_fn(u)
            ex = {"room": "studio", "post": lambda c, t_, b, cam=cam: desk(c, cam, 700 + b)}
            ex.update(extra or {})
            return cam, hosts(moods), ex
        return fn

    wide = lambda u: Cam(0.05, 1.05, 600, lerp(1.2, 1.7, ease(u)))  # noqa: E731
    close_h = lambda u: Cam(HOOT[0] + 0.05, 1.05, 640, lerp(2.4, 2.6, u))  # noqa: E731
    close_z = lambda u: Cam(ZIP[0] - 0.05, 1.0, 650, lerp(2.3, 2.6, u))  # noqa: E731
    xclose_z = lambda u: Cam(ZIP[0], 1.15, 600, 2.95)  # noqa: E731

    def cut(draw):
        def fn(t, u):
            return Cam(0, 1, 640, 0), [], {"room": "cut", "draw": draw}
        return fn

    # 0 cold open: title card over the studio, Zip hyped
    out.append((0.0, studio_shot(wide, ("neutral", "excited"), {"overlay": lambda c, t, b: title_vs(c, t)})))
    out.append((S(1), studio_shot(close_h, ("curious", "excited"))))
    # 2 the crocodile's bite (cutaway + bite card)

    def bite(c, t, u, b):
        river(c, t, u, 40 + b)
        DU.croc(c, 250 + 40 * u, 980, 1.15, "snap" if (t * 2) % 1 < 0.6 else "smug", 41 + b)
        if u > 0.3:
            card_bars(c, "FORÇA DA MORDIDA", [("Crocodilo", "~3.700 psi", 0.92, (0.42, 0.62, 0.32)), ("Hipopótamo", "~1.800 psi", 0.45, (0.62, 0.55, 0.62))], (u - 0.3) / 0.7, 42 + b)
    out.append((S(2), cut(bite)))
    out.append((S(3), studio_shot(close_h, ("sarcastic", "excited"))))

    def weight(c, t, u, b):
        river(c, t, u, 50 + b)
        DU.hippo(c, 330, 1000, 1.05, "calm", 51 + b)
        card_bars(c, "PESO", [("Hipopótamo (macho grande)", "+3.000 kg", 0.95, (0.62, 0.55, 0.62)), ("Crocodilo-do-nilo", "até ~750 kg", 0.23, (0.42, 0.62, 0.32))], u, 52 + b)
    out.append((S(4), cut(weight)))
    out.append((S(5), studio_shot(xclose_z, ("neutral", "shout"), {"shake": 9})))

    def yawn(c, t, u, b):
        river(c, t, u, 60 + b)
        z = 1 + 0.25 * ease(u)
        c.save(); c.translate(W / 2, 950); c.scale(z, z); c.translate(-W / 2, -950)
        DU.hippo(c, 230, 1050, 1.2, "yawn" if u > 0.25 else "calm", 61 + b)
        c.restore()
        if u > 0.7:  # Zip's silhouette fits in the mouth
            DU.gecko(c, 560, 760, 0.45, "nervous", 62 + b)
    out.append((S(6), cut(yawn)))
    out.append((S(7), studio_shot(close_z, ("neutral", "nervous"))))

    def encounter(c, t, u, b):
        river(c, t, u, 70 + b)
        DU.hippo(c, 260 + 60 * ease(u), 1020, 0.95, "angry", 71 + b)
        DU.croc(c, 380 + 160 * ease(u), 1150, 0.8, "scared", 72 + b)
    out.append((S(8), cut(encounter)))

    def winner(c, t, u, b):
        river(c, t, u, 80 + b)
        DU.hippo(c, 300, 1050, 1.1, "win", 81 + b)
        FR.confetti_post(c, t)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(60, 330, W - 120, 220); c.fill()
        text(c, "VENCEDOR", W / 2, 410, 50, (0.6, 0.14, 0.12))
        text(c, "HIPOPÓTAMO", W / 2, 500, 80 + 6 * math.sin(t * 8), D.INK)
    out.append((S(9), cut(winner)))
    out.append((S(10), studio_shot(close_h, ("sarcastic", "neutral"))))
    out.append((tl[-1]["end"] + 0.25, studio_shot(lambda u: Cam(0.05, 1.05, 600, lerp(1.5, 1.9, u)), ("neutral", "happy"),
                                                   {"overlay": lambda c, t, b: next_card(c, t)})))
    return out


def snail(c, x, y, s, seed):
    D.shape(c, D.smooth([(x - 60 * s, y), (x + 70 * s, y), (x + 90 * s, y - 25 * s), (x + 75 * s, y - 30 * s), (x + 60 * s, y - 10 * s), (x - 50 * s, y - 10 * s)], 4), (0.75, 0.85, 0.55), 2.4, seed)
    D.shape(c, D.ell(x, y - 45 * s, 42 * s, 40 * s, 24), (0.85, 0.6, 0.35), 2.6, seed + 1)
    D.line(c, [(x + 40 * s * math.cos(a) * (1 - a / 14), y - 45 * s + 38 * s * math.sin(a) * (1 - a / 14)) for a in [k * 0.35 for k in range(36)]], 2, seed + 2)
    for k in (0, 1):
        D.line(c, [(x + 80 * s, y - 25 * s), (x + (85 + 12 * k) * s, y - 55 * s)], 2, seed + 3 + k)
        c.set_source_rgb(*D.INK); c.arc(x + (85 + 12 * k) * s, y - 57 * s, 4 * s, 0, 7); c.fill()


def build_shots(tl):
    """v2 (owner: 'precisa ter um ar de humor'): running gag (Zip always bets on the loser), talking fighters,
    reveal gag (camera pulls back from the croc to the giant hippo), roar, crying announcer."""
    if len(tl) < 13:
        return build_shots_v1(tl)
    S = lambda i, f=0.0: tl[i]["start"] + f * (tl[i]["end"] - tl[i]["start"])  # noqa: E731
    talking = lambda i, t: tl[i]["start"] <= t <= tl[i]["end"] and _voice_open(t)  # noqa: E731  (mouth follows the voice, owner 16/12/2026)
    out = []

    def hosts(moods):
        return [{"n": "hoot", "X": HOOT[0], "Y": 0, "Z": HOOT[2], "size": 0.95, "expr": moods[0], "lean": 0, "rot": 0, "extra": {}},
                {"n": "zip", "X": ZIP[0], "Y": 0, "Z": ZIP[2], "size": 1.0, "expr": moods[1], "lean": 0, "rot": 0, "extra": {}}]

    def studio_shot(cam_fn, moods, extra=None):
        def fn(t, u):
            cam = cam_fn(u)
            ex = {"room": "studio", "post": lambda c, t_, b, cam=cam: desk(c, cam, 700 + b)}
            ex.update(extra or {})
            return cam, hosts(moods), ex
        return fn

    wide = lambda u: Cam(0.05, 1.05, 600, lerp(1.2, 1.7, ease(u)))  # noqa: E731
    close_h = lambda u: Cam(HOOT[0] + 0.05, 1.05, 640, lerp(2.4, 2.6, u))  # noqa: E731
    close_z = lambda u: Cam(ZIP[0] - 0.05, 1.0, 650, lerp(2.3, 2.6, u))  # noqa: E731
    xclose_z = lambda u: Cam(ZIP[0], 1.15, 600, 2.95)  # noqa: E731

    def cut(draw):
        def fn(t, u):
            return Cam(0, 1, 640, 0), [], {"room": "cut", "draw": draw}
        return fn

    out.append((0.0, studio_shot(wide, ("neutral", "excited"), {"overlay": lambda c, t, b: title_vs(c, t)})))

    def snail_gag(c, t, b):  # inset: "last week" the snail Zip bet on, still walking
        c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(380, 330, 300, 230); c.fill()
        D.line(c, [(380, 330), (680, 330), (680, 560), (380, 560)], 3, 90 + b, closed=True)
        text(c, "semana passada", 530, 370, 26, (0.6, 0.14, 0.12))
        snail(c, 470 + 8 * math.sin(t), 520, 0.9, 91 + b)
        D.line(c, [(640, 530), (640, 420)], 3, 92 + b)
        D.shape(c, [(640, 420), (675, 432), (640, 444)], (0.85, 0.2, 0.2), 2, 93 + b)
    out.append((S(1), studio_shot(close_h, ("sad", "excited"), {"overlay": snail_gag})))

    def croc_brag(c, t, u, b):
        river(c, t, u, 40 + b)
        DU.croc(c, 230, 1000, 1.2, "snap" if talking(2, t) else "smug", 41 + b)
        if u > 0.45:
            card_bars(c, "MORDIDA", [("Crocodilo", "~3.700 psi", 0.92, (0.42, 0.62, 0.32))], (u - 0.45) / 0.55, 42 + b)
    out.append((S(2), cut(croc_brag)))
    out.append((S(3), studio_shot(xclose_z, ("neutral", "happy"), {"shake": 7})))
    out.append((S(4), studio_shot(close_h, ("sarcastic", "excited"))))

    def reveal(c, t, u, b):  # starts on the croc... pulls back: the hippo is HUGE behind it
        river(c, t, u, 50 + b)
        z = lerp(2.2, 1.0, ease(min(1.0, u * 1.6)))
        c.save(); c.translate(W * 0.62, 1080); c.scale(z, z); c.translate(-W * 0.62, -1080)
        DU.hippo(c, 260, 1060, 1.35, "win" if talking(5, t) else "calm", 51 + b)
        DU.croc(c, 380, 1160, 0.55, "scared", 52 + b)
        c.restore()
    out.append((S(5, -0.4) if False else tl[5]["start"] - 0.2, cut(reveal)))

    def weight(c, t, u, b):
        river(c, t, u, 55 + b)
        DU.hippo(c, 260, 1060, 1.35, "calm", 56 + b)
        DU.croc(c, 380, 1160, 0.55, "scared", 57 + b)
        card_bars(c, "PESO", [("Hipopótamo (macho grande)", "+3.000 kg", 0.95, (0.62, 0.55, 0.62)), ("Crocodilo-do-nilo", "~750 kg", 0.23, (0.42, 0.62, 0.32))], u, 58 + b)
    out.append((S(6), cut(weight)))
    out.append((S(7), studio_shot(xclose_z, ("neutral", "shout"), {"shake": 9})))

    def croc_scared(c, t, u, b):
        river(c, t, u, 60 + b)
        DU.croc(c, 140, 1000, 1.3, "scared", 61 + b)
        if talking(8, t):
            D.line(c, [(560, 900), (600, 880)], 3, 62 + b)
    out.append((S(8), cut(croc_scared)))
    out.append((S(9), studio_shot(close_h, ("curious", "nervous"))))

    def roar(c, t, u, b):
        river(c, t, u, 70 + b)
        z = 1 + 0.35 * ease(u)
        sh = 14 * math.sin(t * 60) * (1 - u)
        c.save(); c.translate(W / 2 + sh, 980); c.scale(z, z); c.translate(-W / 2, -980)
        DU.hippo(c, 230, 1050, 1.25, "yawn", 71 + b)
        c.restore()
        text(c, "ROOOAR!", W / 2, 420, 90, (0.6, 0.14, 0.12))
    out.append((tl[10]["start"], cut(roar)))

    def zip_cry(c, t, b):
        C_tears(c, t, b)
    out.append((S(11), studio_shot(xclose_z, ("neutral", "nervous"), {"shake": 6, "overlay": zip_cry})))

    def winner(c, t, b):
        c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(60, 330, W - 120, 220); c.fill()
        text(c, "VENCEDOR: HIPOPÓTAMO", W / 2, 410, 38, (0.6, 0.14, 0.12))
        text(c, "PERDEDOR: o lanche do Zip", W / 2, 490, 34, D.INK)
        FR.confetti_post(c, t)
    out.append((S(12), studio_shot(wide, ("curious", "nervous"), {"overlay": winner})))
    out.append((tl[-1]["end"] + 0.25, studio_shot(lambda u: Cam(0.05, 1.05, 600, lerp(1.5, 1.9, u)), ("sarcastic", "excited"),
                                                   {"overlay": lambda c, t, b: next_card2(c, t)})))
    return out


def C_tears(c, t, b):
    import design_c as DC
    for side in (-1, 1):
        DC.tears(c, W / 2 + side * 250, 560, 1.6, side, t, 95 + b)


def next_card2(c, t):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.93); c.rectangle(0, 330, W, 210); c.fill()
    text(c, "PRÓXIMO DUELO:", W / 2, 390, 40, (0.6, 0.14, 0.12))
    text(c, "TEXUGO-DO-MEL vs NAJA", W / 2, 450, 46, D.INK)
    text(c, "(o Zip já apostou na naja)", W / 2, 505, 32, (0.35, 0.33, 0.3))


def title_vs(c, t):
    if t > 3.2:
        return
    c.set_source_rgba(0.98, 0.95, 0.85, 0.93); c.rectangle(0, 330, W, 230); c.fill()
    text(c, "HIPOPÓTAMO", W / 2, 410, 70, (0.45, 0.35, 0.5))
    text(c, "vs", W / 2, 470, 44, (0.6, 0.14, 0.12))
    text(c, "CROCODILO", W / 2, 535, 70, (0.3, 0.45, 0.25))


def next_card(c, t):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.93); c.rectangle(0, 330, W, 160); c.fill()
    text(c, "PRÓXIMO DUELO:", W / 2, 395, 40, (0.6, 0.14, 0.12))
    text(c, "TEXUGO-DO-MEL vs NAJA", W / 2, 455, 46, D.INK)


def room(c, cam, t, seed, ex, t0):
    if ex.get("room") == "cut":
        u = ex.get("_u", 0.5)
        ex["draw"](c, t, u, seed % 3)
    else:
        studio(c, cam, t, seed)


def sfx_fn(tl):
    def sfx(path, tl_, total):
        n = int((total + 0.5) * SR)
        out = np.zeros(n, np.float32)
        rng = np.random.default_rng(7)
        spoken = [(it["start"], it["end"]) for it in tl if it.get("who")]
        out += MU.bed(total + 0.5, spoken, spoken[-1][0] - 0.25)[:n]

        def add(t0, sig, g):
            s0 = int(t0 * SR); e = min(n, s0 + len(sig))
            out[s0:e] += g * sig[: e - s0]
        lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731
        for i in range(1, len(tl)):
            L = int(0.3 * SR)
            add(max(0, tl[i]["start"] - 0.15), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.12)
        v2 = len(tl) >= 13
        for k in range(3):  # jaw snaps
            L = int(0.12 * SR)
            add(tl[2]["start"] + 0.6 + k * 0.5, (lp(rng.standard_normal(L), 2) * np.exp(-np.arange(L) / SR / 0.02)).astype(np.float32), 0.5)
        L = int(0.4 * SR)
        add(tl[5 if v2 else 4]["start"] + 0.1, (np.sin(2 * np.pi * 60 * np.arange(L) / SR) * np.exp(-np.arange(L) / SR / 0.12)).astype(np.float32), 0.6)
        if v2:  # the roar: low growl + noise, then a sad trombone for Zip's lunch
            L = int(1.3 * SR); tt = np.arange(L) / SR
            growl = (np.sin(2 * np.pi * (70 + 20 * np.sin(2 * np.pi * 9 * tt)) * tt) * 0.7 + lp(rng.standard_normal(L), 12) * 0.6) * np.minimum(1, tt / 0.05) * np.exp(-tt / 0.9)
            add(tl[10]["start"] + 0.05, growl.astype(np.float32), 0.8)
            add(tl[11]["end"] + 0.05, MU.jingle("plano_falha"), 0.45)
        else:
            add(tl[9]["start"], MU.jingle("final_feliz"), 0.4)
        add(tl[-1]["end"] + 0.3, MU.jingle("loop"), 0.5)
        out[:] = np.clip(out, -1, 1)
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((out * 32767).astype(np.int16).tobytes())
    return sfx


def main(ep_path, tl_path, mix, out, lang="pt"):
    global LANG, SIGN
    LANG = lang
    ep = json.loads(Path(ep_path).read_text())
    SIGN = ep.get("sign_text", SIGN)
    tl = json.loads(Path(tl_path).read_text())
    if lang == "pt":  # owner's preview: Portuguese captions over the English voices
        for it, src in zip([x for x in tl if x.get("who")], [l for l in ep["lines"] if l.get("who")]):
            it["text"] = src.get("text_pt", it["text"])
    else:  # channel version: English captions, English names
        E.NAMES.update({"croc": "CROCODILE", "hippo": "HIPPO"})
    E.NAMES.update(ep.get("names_" + lang, {}))  # per-episode caption names, e.g. {"badger": "HONEY BADGER"}
    # Per-episode direction (Hoot & Zip daily runs): "module": "cartoon/duels/<slug>.py" defines
    # build_shots(tl, K) -> [(t0, fn)] and optionally sfx(tl, K) -> sfx writer; K is this module (studio, desk,
    # river, card_bars, text, hosts helpers, EN dict...). Without it, the hippo-vs-croc episode 1 direction is used.
    mod = None
    if ep.get("module"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("duel_ep", ep["module"])
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    K = sys.modules[__name__]
    tl2 = Path(out).with_suffix(".tl.json"); tl2.write_text(json.dumps(tl, ensure_ascii=False))
    shots = mod.build_shots(tl, K) if mod else build_shots(tl)
    wrapped = []
    for i, (t0, fn) in enumerate(shots):
        def w(t, u, fn=fn):
            cam, acts, ex = fn(t, u)
            ex["_u"] = u
            return cam, acts, ex
        wrapped.append((t0, w))
    E.main(str(tl2), mix, out, room=room, shotfn=lambda _tl: wrapped, sfxfn=(mod.sfx(tl, K) if mod and hasattr(mod, "sfx") else sfx_fn(tl)), thesis=("", ""), tail=3.0, hz_shift=0, handle=ep.get("handle", "@HootAndZip" if LANG == "pt" else "Hoot & Zip"))


if __name__ == "__main__":
    main(*sys.argv[1:6])

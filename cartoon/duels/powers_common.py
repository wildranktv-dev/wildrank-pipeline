"""Shared direction helpers for the Hoot & Zip "Real-Life Powers" mini-series (owner, 14/12/2026).
Each episode module (cartoon/duels/hzpN-*.py) calls build(tl, K, CFG) with its own per-line shot list, habitat,
cards and texts, so every episode keeps its own staging and jokes. Heroes are only named in text, never drawn.
"""
import math
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import design_b as D  # noqa: E402
import design_powers as DP  # noqa: E402
import episode_fridge as FR  # noqa: E402
from scene_test import Cam, lerp, ease  # noqa: E402

RED = (0.6, 0.14, 0.12)



def _voice_open(t):
    """True while the current line's voice is loud enough for an open mouth (same envelope as the hosts' lip-sync)."""
    ev = sys.modules.get("episode_v2")
    if ev is None or getattr(ev, "CUR_TALK", None) is None:
        return (t * 7) % 1 < 0.55
    return ev.CUR_TALK[1] > 0.22

def studio(K):
    """Same set as the duels, but the sign reads REAL-LIFE POWERS."""
    def fn(c, cam, t, seed):
        c.set_source_rgb(0.18, 0.2, 0.34); c.paint()
        cx, cy = cam.p(0, 2.2, 7)
        for k in range(14):
            a = k * 2 * math.pi / 14 + t * 0.15
            c.move_to(cx, cy); c.line_to(cx + 1400 * math.cos(a), cy + 1400 * math.sin(a)); c.line_to(cx + 1400 * math.cos(a + 0.18), cy + 1400 * math.sin(a + 0.18)); c.close_path()
            c.set_source_rgba(0.7, 0.85, 1, 0.07); c.fill()
        sx, sy = cam.p(-1.3, 2.9, 7); ex_, ey = cam.p(1.3, 1.5, 7)
        D.shape(c, [(sx, sy), (ex_, sy), (ex_, ey), (sx, ey)], (0.95, 0.85, 0.35), 4, seed)
        sc = cam.scale(7) / 300
        K.text(c, "HOOT & ZIP", (sx + ex_) / 2, sy + (ey - sy) * 0.45, 120 * sc, RED)
        K.text(c, "REAL-LIFE POWERS", (sx + ex_) / 2, sy + (ey - sy) * 0.85, 58 * sc, D.INK)
        yf = cam.p(0, 0, 7)[1]
        c.set_source_rgb(0.28, 0.25, 0.34); c.rectangle(0, yf, K.W, K.H); c.fill()
        for i in range(-10, 11):
            D.line(c, [cam.p(i * 0.5, 0, 1.0), cam.p(i * 0.5, 0, 7)], 1.2, seed + 20 + i, (0.5, 0.45, 0.55), 0.2)
    return fn


# ---------- habitats ----------
def hab_river(K):
    return lambda c, t, s: K.river(c, t, 0.5, s)


def hab_rainforest(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.12, 0.3, 0.22); g.add_color_stop_rgb(1, 0.05, 0.16, 0.12)
        c.set_source(g); c.paint()
        for k in range(9):
            x = (k * 97) % K.W
            D.line(c, [(x, K.H), (x + 30 * math.sin(k), 0)], 14, s + k, (0.08, 0.2, 0.14))
        for k in range(5):  # big leaves; the frog sits on the middle one
            cx, cy = 140 + k * 200, 700 + 260 * ((k * 7) % 3) / 2
            D.shape(c, D.smooth([(cx - 160, cy), (cx, cy - 70), (cx + 170, cy - 10), (cx, cy + 60)], 5), (0.3, 0.62, 0.3), 3, s + 10 + k)
        D.shape(c, D.smooth([(140, 1110), (540, 980), (960, 1060), (560, 1200)], 5), (0.42, 0.75, 0.35), 4, s + 30)
        D.line(c, [(200, 1100), (900, 1060)], 3, s + 31, (0.25, 0.5, 0.25))
        for k in range(14):  # night drizzle / fireflies
            c.set_source_rgba(1, 0.95, 0.6, 0.5 + 0.4 * math.sin(t * 3 + k)); c.arc((k * 233) % K.W, (k * 377) % 650 + 60, 4, 0, 7); c.fill()
    return fn


def hab_sky(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.45, 0.68, 0.95); g.add_color_stop_rgb(1, 0.85, 0.93, 1.0)
        c.set_source(g); c.paint()
        for k in range(5):
            y = (200 + k * 330 - t * 900) % (K.H + 300) - 150
            D.shape(c, D.ell((k * 290) % K.W + 60, y, 140, 45, 24), (1, 1, 1), 2, s + k)
        D.shape(c, [(0, K.H), (0, 1150), (260, 1090), (420, 1180), (K.W, 1480), (K.W, K.H)], (0.45, 0.5, 0.42), 3, s + 20)
    return fn


def hab_soil(K):
    def fn(c, t, s):
        c.set_source_rgb(0.42, 0.3, 0.2); c.paint()
        c.set_source_rgb(0.55, 0.75, 0.4); c.rectangle(0, 0, K.W, 250); c.fill()
        D.line(c, [(0, 250), (K.W, 250)], 4, s)
        for k in range(40):
            c.set_source_rgba(0.3, 0.2, 0.12, 0.6); c.arc((k * 197) % K.W, 300 + (k * 431) % 1500, 6 + k % 5, 0, 7); c.fill()
        D.shape(c, D.smooth([(60, 1000), (K.W - 60, 960), (K.W - 40, 1180), (80, 1200)], 5), (0.3, 0.2, 0.13), 3, s + 1)  # the tunnel
    return fn


def hab_deepsea(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.02, 0.06, 0.16); g.add_color_stop_rgb(1, 0.05, 0.1, 0.2)
        c.set_source(g); c.paint()
        for k, (x, w) in enumerate(((120, 90), (820, 120))):  # black smokers
            D.shape(c, [(x - w, 1300), (x - w * 0.4, 700), (x + w * 0.4, 700), (x + w, 1300)], (0.2, 0.18, 0.18), 3, s + k)
            for j in range(6):
                y = 700 - ((t * 120 + j * 90) % 540)
                c.set_source_rgba(0.15, 0.15, 0.17, 0.55); c.arc(x + 20 * math.sin(t + j), y, 40 + j * 8, 0, 7); c.fill()
        c.set_source_rgb(0.15, 0.13, 0.13); c.rectangle(0, 1250, K.W, K.H); c.fill()
        D.line(c, [(0, 1250), (K.W, 1250)], 4, s + 9)
    return fn


def hab_seafloor(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.2, 0.55, 0.7); g.add_color_stop_rgb(1, 0.1, 0.3, 0.45)
        c.set_source(g); c.paint()
        for k in range(6):  # light rays
            x = 60 + k * 130 + 30 * math.sin(t * 0.7 + k)
            c.move_to(x, 0); c.line_to(x + 60, 0); c.line_to(x + 160, K.H * 0.8); c.line_to(x + 40, K.H * 0.8); c.close_path()
            c.set_source_rgba(1, 1, 0.9, 0.06); c.fill()
        D.shape(c, D.smooth([(-20, 1000), (200, 960), (420, 990), (740, 950), (740, 1300), (-20, 1300)], 5), (0.85, 0.78, 0.6), 3, s)
        for k in range(10):
            y = (1200 - (t * 80 + k * 137) % 1200)
            c.set_source_rgba(1, 1, 1, 0.35); c.arc(80 + (k * 71) % 600, y, 6 + k % 4, 0, 7); c.stroke()
    return fn


def hab_savanna_night(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.08, 0.1, 0.25); g.add_color_stop_rgb(1, 0.2, 0.18, 0.3)
        c.set_source(g); c.paint()
        c.set_source_rgba(1, 0.97, 0.8, 0.95); c.arc(560, 230, 70, 0, 7); c.fill()
        for k in range(30):
            c.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 2 + k)); c.arc((k * 97) % K.W, (k * 53) % 600, 2, 0, 7); c.fill()
        D.shape(c, [(0, 1000), (K.W, 960), (K.W, K.H), (0, K.H)], (0.35, 0.3, 0.2), 3, s)
        for k in range(8):
            D.line(c, [(30 + k * 95, 1000), (40 + k * 95, 950)], 3, s + k, (0.5, 0.55, 0.3))
    return fn


def hab_ocean(K):
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.15, 0.45, 0.75); g.add_color_stop_rgb(1, 0.05, 0.2, 0.45)
        c.set_source(g); c.paint()
        for k in range(8):
            y = 120 + k * 140 + 10 * math.sin(t + k)
            D.line(c, [(40 + (k * 83) % 200, y), (240 + (k * 83) % 200, y)], 2, s + k, (0.6, 0.8, 0.95), 0.2)
    return fn



def hab_cloudforest(K):
    """Misty mountain forest by day (gorillas)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.72, 0.82, 0.78); g.add_color_stop_rgb(1, 0.3, 0.45, 0.3)
        c.set_source(g); c.paint()
        for k in range(7):  # tree trunks + canopy
            x = 40 + k * 110 + 20 * math.sin(k * 3)
            D.line(c, [(x, K.H), (x + 10, 120)], 26, s + k, (0.32, 0.26, 0.2))
            D.shape(c, D.ell(x, 160 + (k % 3) * 60, 110, 70, 24), (0.25 + 0.04 * (k % 3), 0.5, 0.28), 2.4, s + 10 + k)
        for k in range(4):  # drifting mist
            x = (k * 260 + t * 25) % (K.W + 400) - 200
            c.set_source_rgba(1, 1, 1, 0.22); c.save(); c.translate(x, 500 + k * 150); c.scale(2.6, 0.5); c.arc(0, 0, 110, 0, 7); c.restore(); c.fill()
        D.shape(c, [(0, 1080), (K.W, 1040), (K.W, K.H), (0, K.H)], (0.3, 0.5, 0.25), 3, s + 20)
        for k in range(12):
            D.shape(c, D.ell(30 + k * 62, 1070 - (k % 2) * 20, 50, 26, 14), (0.35, 0.62, 0.3), 2, s + 30 + k)
    return fn


def hab_savanna(K):
    """Dry savanna by day (honey badger vs cobra)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.55, 0.78, 0.95); g.add_color_stop_rgb(0.5, 0.98, 0.9, 0.7); g.add_color_stop_rgb(0.51, 0.85, 0.72, 0.42); g.add_color_stop_rgb(1, 0.72, 0.58, 0.32)
        c.set_source(g); c.paint()
        c.new_path(); c.set_source_rgba(1, 0.95, 0.6, 0.9); c.arc(140, 220, 70, 0, 7); c.fill()
        for k in range(3):  # acacias
            x = 120 + k * 260
            D.line(c, [(x, 650), (x + 8, 560)], 8, s + k, (0.4, 0.32, 0.22))
            D.shape(c, D.ell(x + 8, 550, 90, 24, 20), (0.5, 0.55, 0.28), 2, s + 5 + k)
        for k in range(30):  # dry grass tufts
            x, y = (k * 151) % K.W, 700 + (k * 233) % 560
            for j in (-1, 0, 1):
                D.line(c, [(x, y), (x + j * 12, y - 30)], 2.2, s + 10 + k + j, (0.6, 0.48, 0.25))
    return fn


def hab_reef(K):
    """Coral reef (mantis shrimp)."""
    base = hab_seafloor(K)

    def fn(c, t, s):
        base(c, t, s)
        for k, (x, col) in enumerate(((70, (0.95, 0.45, 0.5)), (190, (0.98, 0.75, 0.3)), (600, (0.6, 0.45, 0.85)), (680, (0.95, 0.55, 0.4)))):
            for j in range(4):
                D.line(c, D.smooth([(x, 1000), (x + (j - 1.5) * 25, 900), (x + (j - 1.5) * 45, 800 - j * 20)], 3, False), 14, s + 10 * k + j, col)
    return fn


def hab_mountains(K):
    """High mountain meadow with snowy peaks and conifers (grizzly)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.5, 0.74, 0.92); g.add_color_stop_rgb(0.6, 0.88, 0.93, 0.92); g.add_color_stop_rgb(1, 0.88, 0.93, 0.92)
        c.set_source(g); c.paint()
        for k, (x, h, w) in enumerate(((120, 330, 300), (610, 300, 320), (370, 430, 260))):
            D.shape(c, [(x - w, 900), (x, h), (x + w, 900)], (0.5 + 0.05 * k, 0.55 + 0.04 * k, 0.64), 3, s + k)
            f = 0.3
            D.shape(c, [(x - w * f, h + (900 - h) * f), (x, h), (x + w * f, h + (900 - h) * f), (x + w * 0.1, h + (900 - h) * f * 0.75), (x - w * 0.06, h + (900 - h) * f * 1.05)], (0.97, 0.98, 1), 2.4, s + 5 + k)
        for k in range(9):  # conifers
            x, y = 10 + k * 90, 880 + (k * 37) % 40
            D.line(c, [(x, y), (x, y - 40)], 9, s + 10 + k, (0.35, 0.26, 0.2))
            for j in range(3):
                D.shape(c, [(x - 46 + j * 10, y - 26 - j * 42), (x, y - 100 - j * 42), (x + 46 - j * 10, y - 26 - j * 42)], (0.2, 0.42, 0.3), 2.2, s + 20 + 3 * k + j)
        D.shape(c, [(0, 890), (K.W, 870), (K.W, K.H), (0, K.H)], (0.55, 0.7, 0.36), 3, s + 60)
        for k in range(22):  # meadow flowers
            x, y = (k * 173) % K.W, 930 + (k * 97) % 330
            c.new_path(); c.set_source_rgb(*((0.98, 0.85, 0.35) if k % 2 else (0.95, 0.6, 0.75))); c.arc(x, y, 7, 0, 7); c.fill()
    return fn


def hab_split(K):
    """Split screen: misty African forest (left) and the Rockies (right) — the two fighters never share a continent."""
    a, b2 = hab_cloudforest(K), hab_mountains(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        D.line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_arctic(K):
    """Sea ice under a pale aurora (polar bear)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.16, 0.26, 0.48); g.add_color_stop_rgb(0.65, 0.62, 0.8, 0.92); g.add_color_stop_rgb(1, 0.8, 0.9, 0.96)
        c.set_source(g); c.paint()
        for k in range(3):  # aurora ribbons
            pts = [(x, 150 + k * 70 + 40 * math.sin(x / 130 + t * 0.6 + k)) for x in range(-40, K.W + 80, 40)]
            c.new_path(); c.move_to(*pts[0])
            for q in pts[1:]:
                c.line_to(*q)
            c.set_source_rgba(0.45, 0.95, 0.7, 0.22); c.set_line_width(46); c.stroke()
        for k, (x, h, w) in enumerate(((90, 620, 170), (640, 560, 190), (380, 700, 130))):  # icebergs
            D.shape(c, [(x - w, 900), (x - w * 0.6, h + 90), (x - w * 0.1, h), (x + w * 0.45, h + 70), (x + w, 900)], (0.8 + 0.04 * k, 0.9, 0.97), 3, s + k)
        D.shape(c, [(0, 900), (K.W, 885), (K.W, K.H), (0, K.H)], (0.93, 0.96, 0.99), 3, s + 20)
        for k in range(6):  # cracks in the ice
            x, y = (k * 211) % K.W, 960 + (k * 83) % 280
            D.line(c, [(x, y), (x + 45, y + 14), (x + 70, y + 2)], 2.4, s + 30 + k, (0.6, 0.76, 0.88))
        for k in range(26):  # snow
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.85); c.arc((k * 137 + 25 * math.sin(t + k)) % K.W, (k * 211 + t * 70) % K.H, 3 + k % 4, 0, 7); c.fill()
    return fn


def hab_opensea(K):
    """Cold open sea with ice floes (swimming polar bear). Waterline at y = 900; pair it with front_water."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgb(0, 0.55, 0.75, 0.9); g.add_color_stop_rgb(1, 0.9, 0.95, 0.97)
        c.set_source(g); c.paint()
        for k in range(3):
            x = (80 + k * 300 - t * 18) % (K.W + 300) - 150
            D.shape(c, [(x - 90, 880), (x - 50, 800 - 20 * k), (x + 30, 780), (x + 100, 880)], (0.93, 0.97, 1), 3, s + k)
        c.set_source_rgb(0.2, 0.42, 0.6); c.rectangle(0, 870, K.W, K.H); c.fill()
    return fn


def front_water(K, y0=930, col=(0.2, 0.46, 0.66)):
    def fn(c, t, s):
        pts = [(x, y0 + 12 * math.sin(x / 55 + t * 3)) for x in range(-20, K.W + 60, 24)]
        D.shape(c, pts + [(K.W + 40, K.H + 20), (-20, K.H + 20)], col, 4, s + 80)
        for k in range(8):
            y = y0 + 60 + k * 42
            x = (k * 173 - t * 60) % (K.W + 200) - 100
            D.line(c, [(x, y), (x + 60, y - 9), (x + 120, y)], 3, s + 84 + k, (0.6, 0.8, 0.92))
    return fn


def hab_riverbed(K):
    """Under the river: light shafts, pebbles, weeds and bubbles (hippo walking on the bottom)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.5, 0.78, 0.72); g.add_color_stop_rgb(1, 0.14, 0.36, 0.4)
        c.set_source(g); c.paint()
        for k in range(4):
            x = 60 + k * 200 + 20 * math.sin(t * 0.7 + k)
            c.new_path(); c.move_to(x, 0); c.line_to(x + 70, 0); c.line_to(x - 60, 1120); c.line_to(x - 190, 1120); c.close_path()
            c.set_source_rgba(1, 1, 0.8, 0.1); c.fill()
        D.shape(c, [(0, 1130), (240, 1110), (500, 1135), (K.W, 1115), (K.W, K.H), (0, K.H)], (0.62, 0.52, 0.36), 3, s)
        off = -(t * 70) % 120  # the bottom slides by: he is walking
        for k in range(8):
            D.shape(c, D.ell(-60 + k * 120 + off, 1190 + (k % 3) * 24, 34, 18, 14), (0.5, 0.48, 0.45), 2.2, s + 5)
        for k in range(5):
            x = (40 + k * 170 - t * 70) % (K.W + 120) - 60
            D.line(c, D.smooth([(x, 1125), (x + 18 * math.sin(t * 2 + k), 1030), (x - 12 + 26 * math.sin(t * 2 + k), 930)], 4, False), 11, s + 20 + k, (0.3, 0.55, 0.28))
        for k in range(14):
            y = K.H - (k * 97 + t * 130) % K.H
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3); c.arc(430 + 130 * math.sin(k * 2.1) + 8 * math.sin(t * 3 + k), y, 6 + k % 4 * 4, 0, 7); c.stroke()
    return fn


def hab_split_polar(K):
    """Split screen: the Arctic (left) and an African savanna (right)."""
    a, b2 = hab_arctic(K), hab_savanna(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        D.line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


# ---------- stage for acted shots (owner, 16/12/2026: "as ações acontecem de verdade") ----------
def act(c, K, name, x, y, s, expr, seed, who=None, flip=False, rot=0.0, sq=0.0, **kw):
    """Draw a design_duel animal with its feet at (x, y): flip mirrors it, rot tilts it into the move, sq squashes it on a
    landing (0..0.4). who = the caption speaker: when that voice is on, the mouth opens with the real loudness."""
    ev = sys.modules.get("episode_v2")
    cur = getattr(ev, "CUR_TALK", (None, 0.0)) if ev else (None, 0.0)
    lvl = min(1.0, cur[1] * 1.15) if (who and cur[0] == who) else 0.0
    c.save(); c.translate(x, y); c.rotate(rot)
    c.scale((-1 if flip else 1) * (1 + 0.6 * sq), 1 - sq)
    D.TALK = lvl if lvl > 0.12 else None
    try:
        e = expr
        if name == "hippo" and lvl > 0.22:  # the hippo has its own talking jaw
            e = "talk"
        getattr(K.DU, name)(c, 0, 0, s, e, seed, **kw)
    finally:
        D.TALK = None
        c.restore(); c.new_path()


def versus(c, K, a, b2, cola, colb, t, fit=1080):
    """First frame of a duel: both names and a big VS, readable on a phone at t = 0. fit: lower it for long names
    (hz15 'GREAT WHITE' touched the 720-px edges at the default)."""
    for s_, y, col in ((a, 378, cola), (b2, 588, colb)):
        size = min(116, fit / max(1, len(s_)))
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y - size * 0.86, K.W, size * 1.14); c.fill()
        K.text(c, s_, K.W / 2, y + size * 0.06, size, col)
    k = 1 + 0.08 * math.sin(t * 9)
    c.new_path(); c.set_source_rgb(0.6, 0.14, 0.12); c.arc(K.W / 2, 464, 47 * k, 0, 7); c.fill()
    K.text(c, "VS", K.W / 2, 464 + 19 * k, 54 * k, (1, 0.9, 0.4))


def boom(c, K, txt, x, y, size, rot=0.0, col=RED):
    """Comic impact word with a paper outline."""
    c.save(); c.translate(x, y); c.rotate(rot)
    for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        K.text(c, txt, dx, dy, size, (1, 0.98, 0.9))
    K.text(c, txt, 0, 0, size, col)
    c.restore(); c.new_path()


def back_out(u):
    """0..1 with a small overshoot, then still."""
    u = max(0.0, min(1.0, u)) - 1
    return 1 + 2.4 * u ** 3 + 1.4 * u ** 2


def hab_pines(K, night=False):
    """Lake and pine trees, by day or by night (eagle and owl). Perch branch at y ~ 1090 is drawn by the episode."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H)
        a, b = ((0.04, 0.06, 0.17), (0.14, 0.17, 0.33)) if night else ((0.4, 0.68, 0.92), (0.88, 0.95, 0.97))
        g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(0.75, *b); g.add_color_stop_rgb(1, *b)
        c.set_source(g); c.paint()
        if night:
            for k in range(40):
                c.new_path(); c.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 2 + k)); c.arc((k * 197) % K.W, (k * 83) % 800, 2 + k % 2, 0, 7); c.fill()
            c.new_path(); c.set_source_rgb(0.98, 0.95, 0.8); c.arc(600, 690, 48, 0, 7); c.fill()
            c.new_path(); c.set_source_rgb(0.112, 0.133, 0.285); c.arc(578, 678, 42, 0, 7); c.fill()
        else:
            for k in range(3):
                x = (k * 300 + t * 14) % (K.W + 300) - 150
                D.shape(c, D.smooth([(x - 90, 690 + k * 50), (x - 40, 650 + k * 50), (x + 30, 655 + k * 50), (x + 95, 692 + k * 50)], 5), (1, 1, 1), 2, s + k)
        hill = (0.08, 0.13, 0.2) if night else (0.45, 0.62, 0.5)
        D.shape(c, D.smooth([(-60, K.H + 60), (-60, 990), (150, 900), (360, 960), (560, 880), (K.W + 60, 950), (K.W + 60, K.H + 60)], 5), hill, 3, s + 10)
        tc = (0.06, 0.16, 0.16) if night else (0.2, 0.42, 0.3)
        for k in range(9):
            x, y = -10 + k * 92, 1060 + (k * 53) % 50
            for j in range(3):
                D.shape(c, [(x - 58 + j * 12, y - 40 - j * 52), (x, y - 130 - j * 52), (x + 58 - j * 12, y - 40 - j * 52)], tc, 2.2, s + 20 + 3 * k + j)
        D.shape(c, [(-20, 1060), (K.W + 20, 1060), (K.W + 20, K.H + 20), (-20, K.H + 20)], (0.05, 0.11, 0.12) if night else (0.34, 0.52, 0.3), 3, s + 60)
    return fn


def hab_pantanal(K, dusk=False):
    """Brazilian wetland: river with lily pads, a sand bank in front (bank line y ~ 1010)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, 800)
        if dusk:
            g.add_color_stop_rgb(0, 0.42, 0.25, 0.42); g.add_color_stop_rgb(1, 0.99, 0.66, 0.38)
        else:
            g.add_color_stop_rgb(0, 0.45, 0.74, 0.9); g.add_color_stop_rgb(1, 0.9, 0.95, 0.85)
        c.set_source(g); c.paint()
        if dusk:
            c.new_path(); c.set_source_rgb(1, 0.85, 0.45); c.arc(520, 730, 74, 0, 7); c.fill()
        for k in range(6):  # far jungle and palms
            x = 30 + k * 135
            D.shape(c, D.ell(x, 780, 105, 66, 22), (0.2, 0.36 + 0.03 * (k % 2), 0.24) if not dusk else (0.26, 0.22, 0.24), 2.4, s + k)
        for k, x in enumerate((95, 610)):
            D.line(c, D.smooth([(x, 790), (x + 12, 700), (x + 4, 620)], 4, False), 13, s + 10 + k, (0.42, 0.32, 0.22))
            for j in range(6):
                a = -2.9 + j * 0.52
                D.line(c, D.smooth([(x + 4, 620), (x + 4 + 55 * math.cos(a), 606 + 42 * math.sin(a)), (x + 4 + 92 * math.cos(a), 634 + 34 * math.sin(a))], 4, False), 11, s + 12 + j, (0.22, 0.46, 0.26))
        c.set_source_rgb(*((0.24, 0.48, 0.5) if not dusk else (0.36, 0.3, 0.42))); c.rectangle(-20, 800, K.W + 40, 260); c.fill()
        for k in range(8):
            y = 822 + k * 25
            x = (k * 173 + t * 22) % (K.W + 160) - 120
            D.line(c, [(x, y), (x + 55, y - 5), (x + 105, y)], 2.6, s + 20 + k, (0.75, 0.88, 0.85) if not dusk else (0.98, 0.75, 0.55))
        for k, (x, y) in enumerate(((70, 850), (640, 880), (330, 835))):
            D.shape(c, D.ell(x, y, 46, 13, 20, 0.3, 6.0), (0.36, 0.62, 0.3), 2.2, s + 30 + k)
        D.shape(c, D.smooth([(-60, 1015), (160, 992), (400, 1012), (K.W + 60, 990), (K.W + 60, K.H + 60), (-60, K.H + 60)], 5), (0.86, 0.74, 0.5) if not dusk else (0.66, 0.48, 0.4), 3, s + 40)
        for k in range(16):
            x, y = (k * 149) % K.W, 1060 + (k * 67) % 200
            D.line(c, [(x, y), (x + 22, y + 2)], 2.4, s + 50 + k, (0.68, 0.56, 0.36) if not dusk else (0.5, 0.36, 0.32))
    return fn


HABS = {"pines": hab_pines, "pines_night": lambda K: hab_pines(K, True), "pantanal": hab_pantanal, "pantanal_dusk": lambda K: hab_pantanal(K, True),
        "arctic": hab_arctic, "opensea": hab_opensea, "riverbed": hab_riverbed, "split_polar": hab_split_polar, "mountains": hab_mountains, "split": hab_split, "seafloor": hab_seafloor, "savanna_night": hab_savanna_night, "ocean": hab_ocean, "river": hab_river, "rainforest": hab_rainforest, "sky": hab_sky, "soil": hab_soil, "deepsea": hab_deepsea,
        "cloudforest": hab_cloudforest, "savanna": hab_savanna, "reef": hab_reef}


def hab_teak(K):
    """Indian dry forest by day (tiger, hz08): pale trunks, golden tall grass, warm haze."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H); g.add_color_stop_rgb(0, 0.98, 0.86, 0.62); g.add_color_stop_rgb(0.55, 0.92, 0.74, 0.45); g.add_color_stop_rgb(1, 0.66, 0.5, 0.26)
        c.set_source(g); c.paint()
        for k in range(6):
            x = 30 + k * 132 + 18 * math.sin(k * 2.3)
            D.line(c, [(x, 1040), (x + 8, 150)], 24, s + k, (0.78, 0.7, 0.58))
            D.shape(c, D.ell(x + 6, 170 + (k % 2) * 70, 120, 64, 22), (0.55 + 0.04 * (k % 3), 0.6, 0.3), 2.4, s + 10 + k)
        D.shape(c, [(0, 1010), (K.W, 990), (K.W, K.H), (0, K.H)], (0.8, 0.62, 0.3), 3, s + 20)
        for k in range(34):
            x, y = (k * 151) % K.W, 990 + (k * 97) % 290
            sw = 8 * math.sin(t * 2 + k)
            D.shape(c, [(x - 8, y + 16), (x + sw, y - 70 - (k % 4) * 14), (x + 9, y + 16)], (0.88, 0.7, 0.32), 1.6, s + 30 + k)
    return fn


def hab_split_tiger(K):
    """Split screen: African mountain forest (left, gorilla) and Indian forest (right, tiger)."""
    a, b2 = hab_cloudforest(K), hab_teak(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        D.line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_desert(K, night=False):
    """Negev-style desert canyon (striped hyena with wolves, hz10): layered rock walls, sand floor (y ~ 1020)."""
    def fn(c, t, s):
        g = cairo.LinearGradient(0, 0, 0, K.H)
        if night:
            g.add_color_stop_rgb(0, 0.1, 0.1, 0.24); g.add_color_stop_rgb(1, 0.36, 0.26, 0.3)
        else:
            g.add_color_stop_rgb(0, 0.55, 0.75, 0.93); g.add_color_stop_rgb(1, 0.98, 0.88, 0.7)
        c.set_source(g); c.paint()
        if night:
            for k in range(36):
                c.new_path(); c.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 2 + k)); c.arc((k * 197) % K.W, (k * 83) % 640, 2, 0, 7); c.fill()
        rk = ((0.78, 0.5, 0.36), (0.7, 0.42, 0.3), (0.86, 0.6, 0.42)) if not night else ((0.36, 0.26, 0.3), (0.3, 0.22, 0.27), (0.42, 0.3, 0.32))
        D.shape(c, [(-20, 1040), (-20, 520), (120, 500), (170, 610), (260, 640), (300, 1040)], rk[0], 3, s)
        D.shape(c, [(K.W + 20, 1040), (K.W + 20, 470), (600, 490), (540, 600), (450, 650), (420, 1040)], rk[1], 3, s + 1)
        for k in range(5):
            D.line(c, [(-20, 600 + 80 * k), (230 + 15 * k, 640 + 80 * k)], 3, s + 2 + k, rk[2])
            D.line(c, [(K.W + 20, 560 + 90 * k), (470 - 10 * k, 620 + 90 * k)], 3, s + 8 + k, rk[2])
        D.shape(c, [(-20, 1020), (K.W + 20, 1000), (K.W + 20, K.H + 20), (-20, K.H + 20)], (0.93, 0.8, 0.58) if not night else (0.5, 0.4, 0.42), 3, s + 20)
        for k in range(14):
            x, y = (k * 173) % K.W, 1060 + (k * 61) % 200
            D.line(c, [(x, y), (x + 30, y + 3)], 2.4, s + 30 + k, (0.8, 0.66, 0.46) if not night else (0.4, 0.32, 0.34))
    return fn


HABS.update({"teak": hab_teak, "split_tiger": hab_split_tiger, "desert": hab_desert, "desert_night": lambda K: hab_desert(K, True)})


def build(tl, K, CFG):
    """CFG: animal (key in tl 'who'), draw (DP function name), pos (x, yb, s), hab, title (2 lines), verdict (2 lines),
    next (2 lines), cards [{title, rows}], shots [one dict per timeline item, see the episode modules]."""
    if CFG.get("sign", "powers") == "powers":  # duels keep duel2d's WHO WOULD WIN? set
        K.studio = studio(K)
    W, H = K.W, K.H
    lib = CFG.get("lib", DP)  # drawings module: design_powers (default) or design_duel for duels
    draw = getattr(lib, CFG["draw"])
    hab = HABS[CFG["hab"]](K)
    HOOT, ZIP = K.HOOT, K.ZIP
    S = lambda i: tl[i]["start"]  # noqa: E731
    talking = lambda i, t: tl[i]["start"] <= t <= tl[i]["end"] and _voice_open(t)  # noqa: E731  (mouth follows the voice, owner 16/12/2026)

    def hosts(moods):
        return [{"n": "hoot", "X": HOOT[0], "Y": 0, "Z": HOOT[2], "size": 0.95, "expr": moods[0], "lean": 0, "rot": 0, "extra": {}},
                {"n": "zip", "X": ZIP[0], "Y": 0, "Z": ZIP[2], "size": 1.0, "expr": moods[1], "lean": 0, "rot": 0, "extra": {}}]

    cams = {"wide": lambda u: Cam(0.05, 1.05, 600, lerp(1.2, 1.7, ease(u))),
            "hoot": lambda u: Cam(HOOT[0] + 0.05, 1.05, 640, lerp(2.4, 2.6, u)),
            "zip": lambda u: Cam(ZIP[0] - 0.05, 1.0, 650, lerp(2.3, 2.6, u)),
            "zipx": lambda u: Cam(ZIP[0], 1.15, 600, 2.95)}

    def card(c, spec, u, seed):
        if spec.get("rows"):
            K.card_bars(c, spec["title"], spec["rows"], u, seed)
        else:  # big single-number card
            c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(40, 330, W - 80, 260); c.fill()
            D.line(c, [(40, 330), (W - 40, 330), (W - 40, 590), (40, 590)], 4, seed, closed=True)
            K.text(c, spec["title"], W / 2, 400, min(40, 760 / max(1, len(spec["title"]))), RED)
            K.text(c, spec["big"], W / 2, 500, min(76, 900 / max(1, len(spec["big"]))), D.INK)
            if spec.get("small"):
                K.text(c, spec["small"], W / 2, 560, min(28, 950 / max(1, len(spec["small"]))), (0.35, 0.33, 0.3))

    def banner(c, lines, col=RED, y0=None):
        # studio banners (verdict, end card) go on the desk, below the "QUEM VENCERIA?" sign (Caça-falhas 22/12/2026:
        # at y 296 the band covered half the sign and its letters showed through); the title banner keeps y 296
        y0 = CFG.get("banner_y", 870) if y0 is None else y0
        c.set_source_rgba(0.98, 0.95, 0.85, 0.97); c.rectangle(0, y0, W, 186); c.fill()
        D.line(c, [(0, y0), (W, y0)], 4, 7); D.line(c, [(0, y0 + 186), (W, y0 + 186)], 4, 8)
        K.text(c, lines[0], W / 2, y0 + 76, min(60, 760 / max(1, len(lines[0]))), col)
        K.text(c, lines[1], W / 2, y0 + 150, min(38, 900 / max(1, len(lines[1]))), D.INK)

    out = []
    for i, sp in enumerate(CFG["shots"]):
        k = sp["k"]
        t0 = 0.0 if i == 0 else S(i) - sp.get("lead", 0.0)
        if k == "play":  # acted shot: fn(c, t, u, dt, b, K) draws everything over the habitat; the card goes on top
            def playfn(c, t, u, b, i=i, sp=sp, t0=t0):
                HABS[sp.get("hab", CFG["hab"])](K)(c, t, 40 + b)
                sp["fn"](c, t, u, t - t0, b, K)
                if sp.get("card") is not None and u > sp.get("card_at", 0.25):
                    card(c, CFG["cards"][sp["card"]], (u - sp.get("card_at", 0.25)) / (1 - sp.get("card_at", 0.25)), 60 + b)
            out.append((t0, (lambda d, sh: (lambda t, u: (Cam(0, 1, 640, 0), [], {"room": "cut", "draw": d, "shake": sh})))(playfn, sp.get("shake", 0))))
        elif k == "cut":
            def drawfn(c, t, u, b, i=i, sp=sp):
                (HABS[sp['hab']](K) if sp.get('hab') else hab)(c, t, 40 + b)  # per-shot habitat (rankings)
                if sp.get("actors"):  # several animals in one shot (duels): [{draw, pos, expr, state, who}]
                    z = sp.get("zoom", 0.0)
                    zx, zy = sp.get("zoom_at", (W / 2, 1100))
                    if z:
                        zz = 1 + z * ease(u)
                        c.save(); c.translate(zx, zy); c.scale(zz, zz); c.translate(-zx, -zy)
                    for a in sp["actors"]:
                        ex_ = "talk" if a.get("who") and tl[i].get("who") == a["who"] and talking(i, t) else a.get("expr", "smug")
                        kw = dict(a.get("state", {}))
                        if a.get("t"):
                            kw["t"] = t
                        ax, ay, asz = a["pos"]
                        if "move" in a:  # [dx, dy] over the shot
                            ax += a["move"][0] * ease(u); ay += a["move"][1] * ease(u)
                        getattr(lib, a["draw"])(c, ax, ay, asz, ex_, 50 + b + a.get("seed", 0), **kw)
                    if sp.get("front"):  # foreground layer, e.g. water over a swimming animal
                        sp["front"](K)(c, t, 70 + b)
                    if z:
                        c.restore()
                    if sp.get("card") is not None and u > sp.get("card_at", 0.25):
                        card(c, CFG["cards"][sp["card"]], (u - sp.get("card_at", 0.25)) / (1 - sp.get("card_at", 0.25)), 60 + b)
                    if sp.get("fx") == "flash" and (t * 6) % 1 < 0.3:
                        c.set_source_rgba(1, 1, 0.6, 0.25); c.paint()
                    return
                x, yb, s = sp.get("pos", CFG["pos"])
                z = sp.get("zoom", 0.0)
                if z:
                    zz = 1 + z * ease(u)
                    c.save(); c.translate(x, yb); c.scale(zz, zz); c.translate(-x, -yb)
                expr = sp.get("expr", "smug")
                if tl[i].get("who") == CFG["animal"] and talking(i, t):
                    expr = "talk"
                kw = dict(sp.get("state", {}))
                if "anim" in sp:  # a state that animates over the shot, e.g. {"clear": [0, 1]}
                    for key, (a, b2) in sp["anim"].items():
                        kw[key] = lerp(a, b2, ease(min(1.0, u * 1.4)))
                if CFG["draw"] in ("eel", "octopus", "turtle", "gorilla", "badger", "cobra", "cuttlefish", "chameleon", "beakedwhale"):
                    kw.setdefault("t", t)
                draw(c, x, yb, s, expr, 50 + b, **kw)
                if z:
                    c.restore()
                if sp.get("card") is not None and u > sp.get("card_at", 0.25):
                    card(c, CFG["cards"][sp["card"]], (u - sp.get("card_at", 0.25)) / (1 - sp.get("card_at", 0.25)), 60 + b)
                if sp.get("fx") == "flash" and (t * 6) % 1 < 0.3:
                    c.set_source_rgba(1, 1, 0.6, 0.25); c.paint()
            out.append((t0, (lambda d: (lambda t, u: (Cam(0, 1, 640, 0), [], {"room": "cut", "draw": d})))(drawfn)))
        else:
            ov = sp.get("ov")

            def overlay(c, t, b, ov=ov, i=i):
                if ov == "title" and t - S(i) < 3.4:
                    banner(c, CFG["title"], y0=296)
                elif ov == "verdict":
                    banner(c, CFG["verdict"])
                    FR.confetti_post(c, t)
                elif ov == "tears":
                    K.C_tears(c, t, b)
                elif ov in CFG.get("overlays", {}):  # episode-specific overlay: fn(c, t, t since the line started, boil, K)
                    CFG["overlays"][ov](c, t, t - S(i), b, K)
                elif ov == "squeak":  # Zip's tiny chest beat: small, high-pitched "pip!" bubbles
                    px, py = (150, 640) if (t * 5) % 1 < 0.5 else (570, 600)
                    c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.save(); c.translate(px, py); c.scale(1.6, 1); c.arc(0, 0, 50, 0, 7); c.restore(); c.fill()
                    K.text(c, "pip!", px, py + 14, 44, RED)
            ex = {"overlay": overlay} if ov else {}
            if sp.get("shake"):
                ex["shake"] = sp["shake"]
            moods = tuple(sp.get("moods", ("neutral", "excited")))

            def fn(t, u, cam_fn=cams[k], moods=moods, ex=ex):
                cam = cam_fn(u)
                e = {"room": "studio", "post": lambda c, t_, b, cam=cam: K.desk(c, cam, 700 + b)}
                e.update(ex)
                return cam, hosts(moods), e
            out.append((t0, fn))
    # end card: the next real-life power
    out.append((tl[-1]["end"] + 0.25, lambda t, u: (Cam(0.05, 1.05, 600, lerp(1.5, 1.9, u)), hosts(("sarcastic", "excited")),
                                                    {"room": "studio", "post": lambda c, t_, b: K.desk(c, Cam(0.05, 1.05, 600, 1.7), 700 + b),
                                                     "overlay": lambda c, t_, b: banner(c, CFG["next"])})))
    return out


def sfx(tl, K, verdict_line, zap_lines=()):
    """Music bed under the dialogue, whoosh on each cut, optional zaps, ta-da on the verdict, loop sting at the end."""
    import wave
    import numpy as np
    SR = K.SR
    MU = K.MU

    def fn(path, tl_, total):
        n = int((total + 0.5) * SR)
        out = np.zeros(n, np.float32)
        rng = np.random.default_rng(11)
        spoken = [(it["start"], it["end"]) for it in tl if it.get("who")]
        out += MU.bed(total + 0.5, spoken, tl[verdict_line]["start"] - 0.2)[:n]

        def add(t0, sig, g):
            s0 = int(t0 * SR); e = min(n, s0 + len(sig))
            if s0 < n:
                out[s0:e] += g * sig[: e - s0]
        lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731
        for i in range(1, len(tl)):
            L = int(0.3 * SR)
            add(max(0, tl[i]["start"] - 0.15), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.12)
        for i in zap_lines:
            L = int(0.35 * SR); tt = np.arange(L) / SR
            z = (np.sign(np.sin(2 * np.pi * 180 * tt)) * 0.4 + lp(rng.standard_normal(L), 2) * 0.6) * np.exp(-tt / 0.12)
            add(tl[i]["start"] + 0.3, z.astype(np.float32), 0.35)
        add(tl[verdict_line]["start"], MU.jingle("final_feliz"), 0.4)
        add(tl[-1]["end"] + 0.3, MU.jingle("loop"), 0.5)
        out[:] = np.clip(out, -1, 1)
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((out * 32767).astype(np.int16).tobytes())
    return fn

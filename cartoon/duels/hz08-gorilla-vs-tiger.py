"""Direction for hz08-gorilla-vs-tiger (duels, Hoot & Zip daily run 18/12/2026): the gorilla drums, the tiger is
already behind him, and Zip paid the tiger's plane ticket (they live on different continents)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

DARK, ORANGE = (0.2, 0.2, 0.24), (0.85, 0.42, 0.05)


def rings(c, x, y, t, n=4, col=(1, 0.95, 0.5), rmax=420):
    """Sound waves of the chest beat travelling out."""
    for r in range(n):
        q = ((t * 1.6) + r / n) % 1
        c.new_path(); c.set_source_rgba(*col, 0.85 * (1 - q)); c.set_line_width(9)
        c.arc(x, y, 60 + rmax * q, math.pi * 0.7, math.pi * 1.3); c.stroke()
        c.new_path(); c.arc(x, y, 60 + rmax * q, -math.pi * 0.3, math.pi * 0.3); c.stroke()


def grass(c, t, y, n, seed, h=110, col=(0.88, 0.7, 0.32)):
    for k in range(n):
        x = -10 + k * 740 / n
        sw = 10 * math.sin(t * 2 + k)
        hh = h * (0.7 + 0.5 * ((k * 7) % 5) / 4)
        shape(c, [(x - 12, y + 30), (x + sw, y - hh), (x + 14, y + 30)], col, 2, seed + k)


def plane(c, K, t, x, y, s, seed, tiger=True, b=0):
    """A cartoon airliner (facing right) with one big round window; the tiger waves from it."""
    bob = 10 * math.sin(t * 3)
    y += bob
    shape(c, [(x - 60 * s, y - 20 * s), (x - 260 * s, y - 230 * s), (x - 170 * s, y - 230 * s), (x + 40 * s, y - 20 * s)], (0.85, 0.88, 0.95), 3, seed)  # wing (back)
    body = smooth([(x - 420 * s, y - 40 * s), (x - 470 * s, y - 180 * s), (x - 380 * s, y - 120 * s), (x + 300 * s, y - 110 * s), (x + 420 * s, y - 60 * s), (x + 430 * s, y + 10 * s), (x + 320 * s, y + 60 * s), (x - 380 * s, y + 50 * s)], 5)
    shape(c, body, (0.97, 0.97, 1), 4, seed + 1)
    line(c, [(x - 380 * s, y + 20 * s), (x + 330 * s, y + 30 * s)], 10 * s, seed + 2, (0.85, 0.25, 0.2))
    for k in range(6):
        if k == 3:
            continue
        shape(c, ell(x + (-300 + 90 * k) * s, y - 50 * s, 22 * s, 26 * s, 16), (0.55, 0.75, 0.95), 2.4, seed + 3 + k)
    wx, wy, wr = x - 30 * s, y - 50 * s, 100 * s
    shape(c, ell(wx, wy, wr, wr, 30), (0.6, 0.82, 1), 3, seed + 10)
    if tiger:
        c.save(); c.new_path(); c.arc(wx, wy, wr - 3, 0, 7); c.clip()
        P.act(c, K, "tiger", wx - 200 * s * 0.6, wy + 250 * s * 0.6, 0.6 * s, "smug", 120 + b, who="tiger", t=t)
        c.restore(); c.new_path()
    line(c, ell(wx, wy, wr, wr, 30), 4, seed + 11, closed=True)
    shape(c, [(x - 60 * s, y + 20 * s), (x - 150 * s, y + 220 * s), (x - 60 * s, y + 220 * s), (x + 60 * s, y + 30 * s)], (0.88, 0.9, 0.97), 3, seed + 12)  # wing (front)


def s_open(c, t, u, dt, b, K):
    """Face to face on the split screen: Africa (left) vs Asia (right)."""
    k = max(0, math.sin(dt * 4.4)) ** 3
    P.act(c, K, "gorilla", 175 + 10 * k, 1235, 0.78, "smug", 140 + b, rot=-0.04 * k, t=t)
    P.act(c, K, "tiger", 520 - 12 * k, 1240, 0.78, "hunt", 120 + b, flip=True, rot=0.05 * k, t=t)
    P.versus(c, K, "GORILLA", "TIGER", DARK, ORANGE, t)


def s_beat(c, t, u, dt, b, K):
    q = P.back_out(dt / 0.35)
    rings(c, 360, 1000, t)
    P.act(c, K, "gorilla", 360, 1240, 0.8 + 0.06 * q, "proud", 140 + b, who="gorilla", t=t, beat=True, sq=0.1 * max(0, 1 - dt / 0.25))
    P.boom(c, K, "THUMP!", 360, 640 + 6 * math.sin(t * 12), 110, -0.06 + 0.04 * math.sin(t * 9))


def s_km(c, t, u, dt, b, K):
    """Small gorilla drumming far left; the waves cross a 1 km ruler."""
    rings(c, 130, 1060, t, 5, rmax=700)
    P.act(c, K, "gorilla", 130, 1180, 0.36, "proud", 140 + b, t=t, beat=True)
    y = 1235
    shape(c, [(70, y - 16), (660, y - 16), (660, y + 16), (70, y + 16)], (1, 0.88, 0.4), 3, 300 + b)
    for k in range(11):
        line(c, [(70 + 59 * k, y - 16), (70 + 59 * k, y - (2 if k % 5 else -14))], 3, 301 + k)
    K.text(c, "1 km", 600, y - 40, 44, P.RED)


def s_behind(c, t, u, dt, b, K):
    """The gorilla drums in the front; the tiger slides in through the grass behind him."""
    q = P.ease(min(1, dt / 1.2))
    P.act(c, K, "tiger", 760 - 290 * q, 1010, 0.6, "hunt", 120 + b, who="tiger", flip=True, t=t, crouch=1.0, walk=q < 1)
    grass(c, t, 1020, 16, 200 + b, 80)
    rings(c, 220, 1060, t, 3, rmax=260)
    P.act(c, K, "gorilla", 220, 1250, 0.72, "proud", 140 + b, t=t, beat=True)


def s_weight(c, t, u, dt, b, K):
    q = P.back_out((dt - 0.1) / 0.4)
    P.act(c, K, "tiger", 330, 1230, 0.74 + 0.08 * q, "smug", 120 + b, t=t, walk=dt < 0.5)
    grass(c, t, 1265, 14, 220 + b, 60)


def s_leaves(c, t, u, dt, b, K):
    """The gorilla shrugs and munches a leafy branch."""
    P.act(c, K, "gorilla", 360, 1240, 0.86, "scared" if u < 0.4 else "smug", 140 + b, who="gorilla", t=t, rot=0.03 * math.sin(t * 4))
    for k in range(5):  # leaves falling around him
        x = 140 + 110 * k + 20 * math.sin(t * 2 + k)
        y = 640 + ((t * 120 + k * 90) % 520)
        shape(c, ell(x, y, 22, 10, 14, rot=t + k), (0.35, 0.62, 0.3), 2, 260 + k)
    shape(c, smooth([(470, 900), (560, 860), (610, 880), (560, 920)], 4), (0.35, 0.62, 0.3), 2.4, 270 + b)
    line(c, [(420, 930), (600, 870)], 6, 271, (0.4, 0.3, 0.2))


def s_leap(c, t, u, dt, b, K):
    """The tiger jumps across the frame (body tilted into the move) and lands with a squash."""
    q = min(1.0, max(0.0, (dt - 0.15) / 1.1))
    x = -40 + 460 * q
    y = 1230 - 430 * math.sin(math.pi * q)
    land = 0.18 * max(0, 1 - (dt - 1.25) / 0.3) if dt > 1.25 else 0
    P.act(c, K, "tiger", x, y, 0.66, "proud", 120 + b, who="tiger", t=t, leap=0 < q < 1, rot=-0.25 * math.cos(math.pi * q) if 0 < q < 1 else 0, sq=land)
    for k in range(9):  # dotted arc
        qq = k / 8
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.8); c.arc(-40 + 460 * qq + 150, 1030 - 430 * math.sin(math.pi * qq), 6, 0, 7); c.fill()
    grass(c, t, 1275, 14, 230 + b, 60)


def s_ticket(c, t, u, dt, b, K):
    """Zip waves a giant plane ticket over the split screen."""
    a = dt * 6
    P.act(c, K, "gecko", 360, 1240 - 30 * abs(math.sin(a)), 1.0, "shout", 150 + b, who="zip", rot=0.08 * math.sin(a))
    c.save(); c.translate(360, 820); c.rotate(-0.08 + 0.05 * math.sin(t * 5))
    shape(c, [(-230, -90), (230, -90), (230, 90), (-230, 90)], (1, 0.97, 0.86), 4, 280 + b)
    line(c, [(110, -90), (110, 90)], 3, 281)
    K.text(c, "PLANE TICKET", -50, -30, 40, P.RED)
    K.text(c, "ASIA TO AFRICA", -50, 30, 36, INK)
    K.text(c, "1 TIGER", -50, 74, 26, (0.35, 0.33, 0.3))
    shape(c, [(150, -10), (200, 0), (150, 10), (170, 0)], (0.6, 0.62, 0.7), 2, 282)
    c.restore(); c.new_path()


def s_plane(c, t, u, dt, b, K):
    for k in range(3):  # clouds rushing by
        x = (k * 300 - dt * 600) % (K.W + 400) - 200
        shape(c, ell(x, 700 + k * 230, 150, 50, 24), (1, 1, 1), 2, 290 + k)
    plane(c, K, t, 400, 1050, 1.0, 300 + b, b=b)


def s_laugh(c, t, u, dt, b, K):
    P.act(c, K, "gorilla", 360, 1240, 0.86, "proud", 140 + b, who="gorilla", t=t, sq=0.06 * abs(math.sin(t * 9)))
    plane(c, K, t, 560 - 80 * dt, 560, 0.35, 320 + b, tiger=False)


def s_cry(c, t, u, dt, b, K):
    """Zip alone, empty pockets, the plane leaving behind him."""
    plane(c, K, t, 600 - 160 * dt, 560 - 40 * dt, 0.3, 330 + b, tiger=False)
    P.act(c, K, "gecko", 360, 1245, 1.05, "nervous", 150 + b, who="zip", rot=0.05 * math.sin(t * 3))
    for side in (-1, 1):  # pockets turned out
        shape(c, ell(360 + side * 70, 1080, 26, 34, 16), (1, 0.98, 0.94), 2.4, 340 + side)
    K.C_tears(c, t, b)


CFG = {
    "sign": "duel", "draw": "tiger", "hab": "teak", "animal": "tiger", "title": ["GORILLA vs TIGER", "who would win?"],
    "verdict": ["PROBABLY THE TIGER", "(but they never meet: Africa vs Asia)"],
    "next": ["NEXT: CROCODILE vs ALLIGATOR", "(Zip can't tell them apart)"],
    "overlays": {},
    "cards": [
        {"title": "GORILLA CHEST BEATS", "big": "HEARD OVER 1 km", "small": "bigger males sound deeper (Sci. Reports, 2021)"},
        {"title": "MALE WEIGHT", "rows": [("Amur tiger (up to)", "~300 kg", 0.62, (0.97, 0.55, 0.16)), ("Wild gorilla", "~143-169 kg", 0.34, (0.35, 0.35, 0.4))]},
        {"title": "TIGER JUMP", "big": "~5.5-6 m (18-20 ft)", "small": "Smithsonian's National Zoo"},
        {"title": "WHERE THEY LIVE", "big": "AFRICA vs ASIA", "small": "gorillas and tigers never meet in the wild"},
    ],
    "shots": [
        {"k": "play", "hab": "split_tiger", "fn": s_open},
        {"k": "play", "hab": "cloudforest", "fn": s_beat, "shake": 8},
        {"k": "play", "hab": "cloudforest", "fn": s_km, "card": 0, "card_at": 0.1},
        {"k": "play", "hab": "teak", "fn": s_behind},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "teak", "fn": s_weight, "card": 1, "card_at": 0.06},
        {"k": "play", "hab": "cloudforest", "fn": s_leaves},
        {"k": "play", "hab": "teak", "fn": s_leap, "card": 2, "card_at": 0.45},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "split_tiger", "fn": s_ticket, "card": 3, "card_at": 0.55},
        {"k": "play", "hab": "sky", "fn": s_plane},
        {"k": "play", "hab": "cloudforest", "fn": s_laugh},
        {"k": "play", "hab": "cloudforest", "fn": s_cry},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

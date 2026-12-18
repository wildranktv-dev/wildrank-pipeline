"""Direction for hz10-wolf-vs-hyena (duels, Hoot & Zip daily run 18/12/2026): the cool wolf, the bone-cracking hyena,
and the real twist from the Negev: striped hyenas walking inside wolf packs. They team up and share Zip's lunch."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREY, TAN = (0.3, 0.32, 0.4), (0.62, 0.42, 0.18)


def hab_split_wolf(K):
    """Split screen: the Rockies (left, wolf) and the savanna (right, hyena)."""
    a, b2 = P.hab_mountains(K), P.hab_savanna(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


P.HABS["split_wolf"] = hab_split_wolf


def bone(c, x, y, s, rot, seed, half=0):
    """A bone; half = -1/+1 draws only one broken half."""
    c.save(); c.translate(x, y); c.rotate(rot)
    x0, x1 = (-110 * s, 110 * s) if half == 0 else ((-110 * s, -8 * s) if half < 0 else (8 * s, 110 * s))
    shape(c, [(x0, -10 * s), (x1, -10 * s), (x1, 10 * s), (x0, 10 * s)], (0.98, 0.95, 0.86), 2.4, seed)
    for side in (-1, 1):
        if half and side != half:
            continue
        for dy in (-13, 13):
            shape(c, ell(side * 114 * s, dy * s, 17 * s, 16 * s, 12), (0.98, 0.95, 0.86), 2.2, seed + 1)
    c.restore(); c.new_path()


def lunch(c, K, x, y, s, seed, split=0.0):
    """Zip's sandwich; split 0..1 pulls the two halves apart."""
    for side in (-1, 1):
        dx = side * 70 * split * s
        xs = [(x + dx + side * 4 * s, y), (x + dx + side * 90 * s, y)]
        a, b2 = (xs[0][0], xs[1][0]) if side > 0 else (xs[1][0], xs[0][0])
        shape(c, [(a, y - 50 * s), (b2, y - 50 * s), (b2, y - 30 * s), (a, y - 30 * s)], (0.9, 0.7, 0.4), 2.4, seed + side)
        shape(c, [(a, y - 30 * s), (b2, y - 30 * s), (b2, y - 20 * s), (a, y - 20 * s)], (0.4, 0.72, 0.3), 2, seed + 2 + side)
        shape(c, [(a, y - 20 * s), (b2, y - 20 * s), (b2, y), (a, y)], (0.9, 0.7, 0.4), 2.4, seed + 4 + side)


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "wolf", 230 + 12 * k, 1000, 0.62, "angry", 120 + b, rot=-0.04 * k, t=t)
    P.act(c, K, "hyena", 470 - 12 * k, 1240, 0.66, "laugh", 160 + b, flip=True, rot=0.04 * k, t=t)
    P.versus(c, K, "WOLF", "HYENA", GREY, TAN, t)


def s_howl(c, t, u, dt, b, K):
    h = P.ease(min(1, dt / 0.4))
    P.act(c, K, "wolf", 300, 1240, 0.9, "proud", 120 + b, who="wolf", t=t, howl=h if u < 0.55 else 0.0)
    if u < 0.55:
        for r in range(3):
            q = ((t * 1.4) + r / 3) % 1
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.8 * (1 - q)); c.set_line_width(7)
            c.arc(560, 760, 40 + 230 * q, -2.4, -0.6); c.stroke()
        P.boom(c, K, "AHOOO!", 380, 700, 90, -0.12)


def s_crack(c, t, u, dt, b, K):
    """Hee-hee... CRACK: the bone snaps in two."""
    snap = dt > 1.0
    P.act(c, K, "hyena", 330, 1240, 0.95, "laugh", 160 + b, who="hyena", t=t, bone=not snap, sq=0.12 if 1.0 < dt < 1.2 else 0)
    if snap:
        q = min(1, (dt - 1.0) / 0.6)
        hx, hy = 330 + 205 * 0.95, 1240 - (230 + 30 + 20) * 0.95 + 62 * 0.95
        bone(c, hx - 60 - 120 * q, hy - 200 * q + 260 * q * q, 0.8, -2 * q, 300 + b, -1)
        bone(c, hx + 60 + 120 * q, hy - 220 * q + 260 * q * q, 0.8, 2 * q, 302 + b, 1)
        if dt < 1.5:
            P.boom(c, K, "CRACK!", 380, 760, 110, 0.08)


def s_bite(c, t, u, dt, b, K):
    P.act(c, K, "hyena", 300, 1240, 0.9, "smug", 160 + b, t=t, bone=True, sq=0.06 * abs(math.sin(t * 10)))


def s_clan(c, t, u, dt, b, K):
    """The big female in front, the smaller males behind her."""
    for k, x in enumerate((140, 560)):
        P.act(c, K, "hyena", x, 1000, 0.45, "scared" if k else "smug", 170 + k + b, flip=k == 1, t=t)
    q = P.back_out(dt / 0.4)
    P.act(c, K, "hyena", 330, 1245, 0.8 + 0.12 * q, "proud", 160 + b, who="hyena", t=t)


def s_alone(c, t, u, dt, b, K):
    """'I never come alone': wolves pop up behind him, one by one, with a little squash."""
    for k, x in enumerate((120, 600, 360)):
        a = dt - 0.6 - 0.35 * k
        if a > 0:
            q = P.back_out(a / 0.3)
            P.act(c, K, "wolf", x, 1010 - 30 * (1 - q), 0.42 * q, "angry", 180 + k + b, flip=x > 360, t=t, sq=0.15 * max(0, 1 - a / 0.25))
    P.act(c, K, "wolf", 300, 1245, 0.88, "angry", 120 + b, who="wolf", t=t)


def s_pack(c, t, u, dt, b, K):
    """Ten wolves run across, tilted into the run."""
    for k in range(10):
        row = k % 3
        x = ((dt * 420 + k * 170) % 1300) - 300
        P.act(c, K, "wolf", x, 1060 + row * 90, 0.36 + 0.05 * row, "angry", 190 + k + b, t=t + k * 0.2, run=True, rot=0.06)


def s_negev(c, t, u, dt, b, K):
    """Night in the Negev: a striped hyena trots in the middle of a wolf pack."""
    off = (dt * 70) % 160
    for k, x in enumerate((-60, 130, 520, 700)):
        P.act(c, K, "wolf", x + off, 1080 + (k % 2) * 40, 0.4, "calm", 200 + k + b, t=t + k * 0.3, walk=True)
    P.act(c, K, "shyena", 330 + off * 0.5, 1210, 0.55, "smug", 160 + b, t=t, walk=True)


def s_who(c, t, u, dt, b, K):
    """Zip with his lunch box between the two new friends."""
    P.act(c, K, "wolf", 140, 1030, 0.5, "smug", 120 + b, t=t)
    P.act(c, K, "hyena", 580, 1030, 0.5, "laugh", 160 + b, flip=True, t=t)
    a = dt * 6
    P.act(c, K, "gecko", 360, 1245 - 24 * abs(math.sin(a)), 0.95, "nervous", 150 + b, who="zip", rot=0.07 * math.sin(a))
    lunch(c, K, 360 + 8 * math.sin(a), 860 - 24 * abs(math.sin(a)), 1.1, 320 + b)


def s_share(c, t, u, dt, b, K):
    """They split the sandwich between them; Zip cries in the middle."""
    q = P.ease(min(1, dt / 0.8))
    P.act(c, K, "wolf", 130, 1240, 0.62, "proud", 120 + b, t=t)
    P.act(c, K, "hyena", 590, 1240, 0.62, "laugh", 160 + b, who="hyena", flip=True, t=t)
    lunch(c, K, 360, 1030, 1.0, 330 + b, split=1.4 * q)
    P.act(c, K, "gecko", 360, 1250, 0.6, "nervous", 150 + b)
    K.C_tears(c, t, b)


CFG = {
    "sign": "duel", "draw": "wolf", "hab": "mountains", "animal": "wolf", "title": ["WOLF vs HYENA", "who would win?"],
    "verdict": ["1 vs 1: PROBABLY THE HYENA", "(a whole wolf pack changes everything)"],
    "next": ["NEXT: GORILLA vs ANACONDA", "(Zip bet on the anaconda)"],
    "overlays": {},
    "cards": [
        {"title": "SPOTTED HYENA BITE (measured)", "big": "~4,500 N", "small": "one captive hyena; they crush big bones (San Diego Zoo)"},
        {"title": "SPOTTED HYENA WEIGHT", "big": "40-86 kg", "small": "females tend to be heavier than males (San Diego Zoo)"},
        {"title": "YELLOWSTONE WOLVES", "rows": [("Male weight (avg)", "~50 kg", 0.4, (0.55, 0.56, 0.62)), ("Pack size (avg)", "9.8 wolves", 0.6, (0.4, 0.42, 0.5))]},
        {"title": "NEGEV DESERT, ISRAEL", "big": "HYENAS INSIDE WOLF PACKS", "small": "striped hyenas (Zoology in the Middle East, 2016)"},
    ],
    "shots": [
        {"k": "play", "hab": "split_wolf", "fn": s_open},
        {"k": "play", "hab": "pines_night", "fn": s_howl},
        {"k": "play", "hab": "savanna", "fn": s_crack, "shake": 6},
        {"k": "play", "hab": "savanna", "fn": s_bite, "card": 0, "card_at": 0.08},
        {"k": "play", "hab": "savanna", "fn": s_clan, "card": 1, "card_at": 0.3},
        {"k": "play", "hab": "mountains", "fn": s_alone},
        {"k": "play", "hab": "mountains", "fn": s_pack, "card": 2, "card_at": 0.1},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "desert_night", "fn": s_negev, "card": 3, "card_at": 0.25},
        {"k": "play", "hab": "desert", "fn": s_who},
        {"k": "play", "hab": "desert", "fn": s_share},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

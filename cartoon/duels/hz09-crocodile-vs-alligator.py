"""Direction for hz09-crocodile-vs-alligator (duels, Hoot & Zip daily run 18/12/2026): Zip can't tell them apart,
learns the snout and tooth test... and still pays the wrong one."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

DARK, LIGHT = (0.18, 0.24, 0.16), (0.42, 0.5, 0.2)


def bag(c, K, x, y, s, seed):
    """Zip's lunch-money bag."""
    shape(c, smooth([(x - 50 * s, y), (x - 60 * s, y - 70 * s), (x - 20 * s, y - 110 * s), (x + 20 * s, y - 110 * s), (x + 60 * s, y - 70 * s), (x + 50 * s, y)], 5), (0.85, 0.75, 0.5), 3, seed)
    line(c, [(x - 26 * s, y - 104 * s), (x + 26 * s, y - 104 * s)], 5, seed + 1, (0.6, 0.3, 0.2))
    K.text(c, "$", x, y - 26 * s, 64 * s, (0.2, 0.45, 0.2))


def water(c, K, t, y, col=(0.24, 0.48, 0.5), seed=0):
    pts = [(x, y + 10 * math.sin(x / 50 + t * 3)) for x in range(-20, K.W + 60, 24)]
    shape(c, pts + [(K.W + 40, K.H + 20), (-20, K.H + 20)], col, 4, seed)


def s_open(c, t, u, dt, b, K):
    snap = max(0, math.sin(dt * 5.2))
    P.act(c, K, "gator", 300, 1010, 0.8, "smug", 120 + b, t=t, jaw=0.1 + 0.8 * snap)
    P.act(c, K, "amcroc", 420, 1240, 0.8, "proud", 160 + b, flip=True, t=t, jaw=0.1 + 0.8 * max(0, math.sin(dt * 5.2 + 1.6)))
    P.versus(c, K, "CROCODILE", "ALLIGATOR", LIGHT, DARK, t)


def s_gator(c, t, u, dt, b, K):
    P.act(c, K, "amcroc", 470, 1020, 0.55, "puzzled", 160 + b, flip=True, t=t)
    P.act(c, K, "gator", 300, 1240, 0.95, "smug", 120 + b, who="gator", t=t, sq=0.08 * max(0, 1 - dt / 0.3))


def s_croc(c, t, u, dt, b, K):
    P.act(c, K, "gator", 230, 1010, 0.52, "smug", 120 + b, t=t)
    q = P.back_out(dt / 0.4)
    P.act(c, K, "amcroc", 410, 1240, 0.95, "proud", 160 + b, who="croc", flip=True, rot=-0.05 * q, t=t)


def s_snouts(c, t, u, dt, b, K):
    """Both heads stacked, a big U over the gator's snout and a V over the croc's."""
    P.act(c, K, "gator", 160, 1010, 0.95, "smug", 120 + b, t=t)
    P.act(c, K, "amcroc", 140, 1250, 0.95, "smug", 160 + b, t=t)
    if u > 0.3:
        q = P.back_out((u - 0.3) / 0.15)
        P.boom(c, K, "U", 570, 900, 150 * q, 0.05, (0.15, 0.2, 0.15))
    if u > 0.6:
        q = P.back_out((u - 0.6) / 0.15)
        P.boom(c, K, "V", 600, 1140, 150 * q, -0.05, (0.35, 0.45, 0.15))


def s_tooth(c, t, u, dt, b, K):
    """Close-up on the croc's grin: the 4th lower tooth sticks out, circled in red."""
    z = 1 + 0.5 * P.ease(min(1, dt / 0.8))
    c.save(); c.translate(470, 1000); c.scale(z, z); c.translate(-470, -1000)
    P.act(c, K, "amcroc", 200, 1130, 1.0, "proud", 160 + b, who="croc", t=t, ring=u > 0.45)
    c.restore(); c.new_path()


def s_bet(c, t, u, dt, b, K):
    a = dt * 7
    P.act(c, K, "amcroc", 470, 1040, 0.5, "proud", 160 + b, flip=True, t=t)
    P.act(c, K, "gecko", 230, 1240 - 40 * abs(math.sin(a)), 0.95, "excited", 150 + b, who="zip", rot=0.1 * math.sin(a))
    P.boom(c, K, "TOOTH GUY!", 400, 800, 76, -0.06)


def s_florida(c, t, u, dt, b, K):
    """Fresh-water marsh on the left, salty mangrove coast on the right: both of them, one place."""
    c.set_source_rgb(0.3, 0.55, 0.62); c.rectangle(380, 990, K.W, K.H); c.fill()
    for k in range(4):  # mangrove roots on the salty side
        x = 450 + 80 * k
        for j in (-1, 0, 1):
            line(c, smooth([(x, 960), (x + j * 30, 1010), (x + j * 46, 1050)], 3, False), 6, 400 + k + j, (0.4, 0.3, 0.2))
        shape(c, ell(x, 940, 60, 32, 18), (0.25, 0.48, 0.25), 2.4, 410 + k)
    P.act(c, K, "gator", 170, 1210, 0.55, "smug", 120 + b, t=t, walk=True)
    P.act(c, K, "amcroc", 560, 1230, 0.55, "smug", 160 + b, flip=True, t=t, swim=True)
    K.text(c, "FRESH", 170, 1270, 40, (0.98, 0.95, 0.85))
    K.text(c, "SALTY", 560, 1270, 40, (0.98, 0.95, 0.85))


def s_bite(c, t, u, dt, b, K):
    """The gator snaps hard: jaws open, then CHOMP with a squash."""
    ph = dt % 1.2
    jaw = 1.0 if ph < 0.5 else max(0.0, 1 - (ph - 0.5) / 0.08)
    sq = 0.12 if 0.58 < ph < 0.75 else 0.0
    P.act(c, K, "gator", 260, 1240, 1.0, "proud", 120 + b, t=t, jaw=jaw, sq=sq, rot=-0.04 if ph < 0.5 else 0.02)
    if 0.58 < ph < 0.85:
        P.boom(c, K, "CHOMP!", 470, 850, 100, 0.06)


def s_salt(c, t, u, dt, b, K):
    """The croc floats in the sea; a salty drop leaves its tongue."""
    P.act(c, K, "amcroc", 330, 1080, 1.0, "smug", 160 + b, who="croc", t=t, swim=True, tear=True)
    P.front_water(K, 1080, (0.18, 0.4, 0.6))(c, t, 300 + b)


def s_money(c, t, u, dt, b, K):
    """Zip marches proudly to the dark one with the bag."""
    q = P.ease(min(1, dt / 1.3))
    P.act(c, K, "gator", 600, 1230, 0.72, "smug", 120 + b, flip=True, t=t)
    a = dt * 8
    zx = 40 + 150 * q
    P.act(c, K, "gecko", zx, 1240 - (30 * abs(math.sin(a)) if q < 1 else 0), 0.8, "happy", 150 + b, who="zip", rot=0.08 * math.sin(a) if q < 1 else 0)
    bag(c, K, zx + 70, 1040, 0.9, 300 + b)


def s_wrong(c, t, u, dt, b, K):
    """CHOMP: the alligator takes the bag and swims off laughing; the crocodile facepalms in the back."""
    P.act(c, K, "amcroc", 560, 1000, 0.5, "puzzled", 160 + b, flip=True, t=t)
    q = P.ease(max(0, min(1, (dt - 0.4) / 2.6)))
    x = 250 + 200 * q
    P.act(c, K, "gator", x, 1240, 0.8, "smug", 120 + b, who="gator", t=t, walk=0 < q < 1, rot=0.04 * q)
    bag(c, K, x + 245, 1190, 0.7, 320 + b)
    P.act(c, K, "gecko", 110, 1245, 0.7, "nervous", 150 + b, rot=-0.06)
    if u > 0.5:
        P.boom(c, K, "?!", 110, 900, 110, 0.1)


CFG = {
    "sign": "duel", "draw": "gator", "hab": "pantanal", "animal": "gator", "title": ["CROCODILE vs ALLIGATOR", "who would win?"],
    "verdict": ["IT DEPENDS", "(on size, and on whose water)"],
    "next": ["NEXT: WOLF vs HYENA", "(Zip bet on the wolf)"],
    "overlays": {},
    "cards": [
        {"title": "SNOUT TEST", "big": "U = GATOR, V = CROC", "small": "National Park Service"},
        {"title": "CROCODILE SIGNATURE", "big": "4th LOWER TOOTH SHOWS", "small": "even with the mouth closed (NPS)"},
        {"title": "BOTH IN THE WILD", "big": "ONLY SOUTH FLORIDA", "small": "National Park Service / USGS"},
        {"title": "WILD ALLIGATOR BITE (13 ft)", "big": "~2,980 lb of force", "small": "Erickson et al., PLoS ONE 2012"},
        {"title": "CROCODILE TONGUE", "big": "SALT GLANDS", "small": "alligators stick to fresh water"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_gator},
        {"k": "play", "hab": "pantanal", "fn": s_croc},
        {"k": "play", "hab": "pantanal", "fn": s_snouts, "card": 0, "card_at": 0.08},
        {"k": "play", "hab": "pantanal", "fn": s_tooth, "card": 1, "card_at": 0.5},
        {"k": "play", "hab": "pantanal", "fn": s_bet},
        {"k": "play", "hab": "pantanal", "fn": s_florida, "card": 2, "card_at": 0.1},
        {"k": "play", "hab": "pantanal", "fn": s_bite, "card": 3, "card_at": 0.35, "shake": 6},
        {"k": "play", "hab": "opensea", "fn": s_salt, "card": 4, "card_at": 0.3},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "pantanal", "fn": s_money},
        {"k": "play", "hab": "pantanal", "fn": s_wrong},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

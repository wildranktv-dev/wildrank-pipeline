"""Direction for hz11-gorilla-vs-anaconda (duels, Hoot & Zip daily run 19/12/2026): the anaconda offers a 250-kg hug,
the gorilla tests the water with a stick (Leah, Mbeli Bai, 2005), Zip hides the stick, the gorilla snaps a new one
("this is a FOREST"), and the anaconda keeps Zip's lunch box in a hug."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BLACK, GREEN = (0.2, 0.2, 0.24), (0.28, 0.42, 0.14)
STICK = (0.5, 0.34, 0.18)


def hab_split_ana(K):
    """Split screen: the African forest (left, gorilla) and the South American wetland (right, anaconda)."""
    a, b2 = P.hab_cloudforest(K), P.hab_pantanal(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_bai(K):
    """Mbeli Bai: a swampy clearing in the Congo forest with a pool in front (y = 1080)."""
    a = P.hab_cloudforest(K)
    w = P.front_water(K, y0=1090, col=(0.34, 0.46, 0.4))

    def fn(c, t, s):
        a(c, t, s)
        w(c, t, s + 5)
    return fn


P.HABS["split_ana"] = hab_split_ana
P.HABS["bai"] = hab_bai


def stick(c, x0, y0, x1, y1, seed):
    line(c, [(x0, y0), (x1, y1)], 16, seed, INK)
    line(c, [(x0, y0), (x1, y1)], 11, seed + 1, STICK)
    mx, my = (x0 * 0.6 + x1 * 0.4), (y0 * 0.6 + y1 * 0.4)
    line(c, [(mx, my), (mx + 26, my - 34)], 6, seed + 2, STICK)
    shape(c, ell(mx + 30, my - 40, 16, 9, 10, rot=-0.8), (0.4, 0.66, 0.3), 2, seed + 3)


def ripples(c, x, y, t):
    for r in range(3):
        q = ((t * 1.6) + r / 3) % 1
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.8 * (1 - q)); c.set_line_width(4)
        c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, 20 + 110 * q, 0, 7); c.restore(); c.stroke()


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)
    shape(c, ell(x, y - 80 * s, 34 * s, 22 * s, 14), (1, 0.9, 0.4), 2, seed + 2)


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "gorilla", 190 + 10 * k, 1000, 0.56, "smug", 140 + b, rot=-0.04 * k, t=t)
    P.act(c, K, "anaconda", 430 - 10 * k, 1250, 0.95, "smug", 170 + b, t=t, flick=k)
    P.versus(c, K, "GORILLA", "ANACONDA", BLACK, GREEN, t)


def s_hug(c, t, u, dt, b, K):
    """The anaconda rises out of her coils, little overshoot, and flicks her tongue."""
    q = P.back_out(dt / 0.5)
    P.act(c, K, "anaconda", 300, 1250, 1.05, "proud", 170 + b, who="anaconda", t=t, rise=0.3 + 0.7 * q,
          flick=max(0, math.sin(t * 9)) if dt > 0.8 else 0, sq=0.12 * max(0, 1 - abs(dt - 0.5) / 0.15))
    if 0.6 < dt < 2.2:
        P.boom(c, K, "HSSSS!", 520, 720, 84, 0.1, (0.28, 0.42, 0.14))


def s_swim(c, t, u, dt, b, K):
    """She glides through the swamp, only her back and head above water."""
    x = -120 + dt * 150
    P.act(c, K, "anaconda", x, 1050, 1.0, "smug", 170 + b, t=t, swim=True)
    P.front_water(K, y0=1070, col=(0.3, 0.44, 0.4))(c, t, 75 + b)


def s_silver(c, t, u, dt, b, K):
    P.act(c, K, "gorilla", 360, 1240, 0.86, "smug" if u < 0.5 else "scared", 140 + b, who="gorilla", t=t, rot=0.03 * math.sin(t * 3))


def _poke(c, t, dt, b, K, x0, who=None, expr="proud"):
    P.act(c, K, "gorilla", x0, 1140, 0.74, expr, 140 + b, who=who, t=t)
    k = abs(math.sin(dt * 5))  # poke, poke
    sx, sy = x0 + 120, 900
    stick(c, sx, sy, sx + 120, 1100 + 50 * k, 300 + b)
    ripples(c, sx + 125, 1100, t)


def s_leah(c, t, u, dt, b, K):
    _poke(c, t, dt, b, K, 230)


def s_pokepoke(c, t, u, dt, b, K):
    _poke(c, t, dt, b, K, 230, who="gorilla")
    if (dt * 5 / math.pi) % 1 < 0.5:
        P.boom(c, K, "POKE!", 520, 800, 80, -0.1, (0.4, 0.25, 0.1))


def s_hide(c, t, u, dt, b, K):
    """Zip tiptoes in, grabs the stick and runs off with it, tilted into the run."""
    P.act(c, K, "gorilla", 230, 1140, 0.74, "smug", 140 + b, t=t)
    if dt < 0.9:  # tiptoe in
        zx = 760 - 300 * P.ease(min(1, dt / 0.9))
        stick(c, 350, 900, 470, 1110, 300 + b)
        P.act(c, K, "gecko", zx, 1210 - 10 * abs(math.sin(dt * 10)), 0.6, "happy", 150 + b, who="zip", flip=True, rot=0.05)
    else:  # runs right and ducks behind a bush, the stick poking out
        a = dt - 0.9
        q = P.ease(min(1, a / 0.9))
        zx = 460 + 180 * q
        hop = 30 * abs(math.sin(a * 14)) * (1 - q)
        stick(c, zx - 30, 990 + 60 * q, zx + 70, 1160, 300 + b)
        P.act(c, K, "gecko", zx, 1220 - hop + 40 * q, 0.6, "happy", 150 + b, who="zip", rot=0.22 * (1 - q), sq=0.12 if 0.85 < a < 1.0 else 0)
    for k_, (bx, by, r_) in enumerate(((560, 1240, 90), (660, 1230, 100), (610, 1170, 80))):
        shape(c, ell(bx, by, r_, r_ * 0.8, 20), (0.24, 0.5, 0.22), 3, 600 + k_ + b)


def s_forest(c, t, u, dt, b, K):
    """The gorilla laughs and snaps a fresh branch off a tree: SNAP."""
    line(c, [(600, 1240), (620, 300)], 46, 400 + b, INK); line(c, [(600, 1240), (620, 300)], 40, 401 + b, (0.42, 0.28, 0.16))
    snap = dt > 0.9
    if not snap:
        stick(c, 610, 640, 420, 720, 410 + b)
    P.act(c, K, "gorilla", 330, 1240, 0.86, "proud", 140 + b, who="gorilla", t=t, sq=0.1 if 0.9 < dt < 1.1 else 0)
    if snap:
        stick(c, 470, 760, 560, 1180, 410 + b)
        if dt < 1.5:
            P.boom(c, K, "SNAP!", 520, 640, 96, 0.1)


def s_hugbox(c, t, u, dt, b, K):
    """The anaconda keeps Zip's lunch box in a hug; Zip cries next to it."""
    P.act(c, K, "anaconda", 330, 1250, 1.0, "smug", 170 + b, t=t, rise=0.0)
    lunchbox(c, 430, 1130, 1.1, 500 + b)
    # the hug: coils across the box (wrap is relative to the snake's own origin)
    P.act(c, K, "anaconda", 330, 1250, 1.0, "smug", 170 + b, who="anaconda", t=t, wrap=(100, -170, 240, 165))
    q = P.ease(min(1, dt / 0.5))
    P.act(c, K, "gecko", 110 + 30 * q, 1250, 0.6, "nervous", 150 + b, rot=0.1 * math.sin(t * 12))


CFG = {
    "sign": "duel", "draw": "gorilla", "hab": "cloudforest", "animal": "gorilla", "title": ["GORILLA vs ANACONDA", "who would win?"],
    "verdict": ["ON LAND: PROBABLY THE GORILLA", "(in deep water, bet on the anaconda)"],
    "next": ["NEXT: FALCON vs CHEETAH", "(Zip bet on the cheetah)"],
    "overlays": {},
    "cards": [
        {"title": "GREEN ANACONDA", "big": "up to ~250 kg", "small": "females are much bigger than males (Smithsonian's National Zoo)"},
        {"title": "WILD MALE GORILLA", "big": "~143-169 kg", "small": "BBC Wildlife"},
        {"title": "MBELI BAI, CONGO (2005)", "big": "A STICK TO TEST THE WATER", "small": "first tool use seen in wild gorillas (Breuer et al., PLoS Biology)"},
    ],
    "shots": [
        {"k": "play", "hab": "split_ana", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_hug},
        {"k": "play", "hab": "pantanal", "fn": s_swim, "card": 0, "card_at": 0.15},
        {"k": "play", "hab": "cloudforest", "fn": s_silver, "card": 1, "card_at": 0.2},
        {"k": "play", "hab": "bai", "fn": s_leah, "card": 2, "card_at": 0.3},
        {"k": "play", "hab": "bai", "fn": s_pokepoke},
        {"k": "play", "hab": "bai", "fn": s_hide},
        {"k": "play", "hab": "cloudforest", "fn": s_forest},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zipx", "moods": ["neutral", "nervous"]},
        {"k": "play", "hab": "pantanal", "fn": s_hugbox},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

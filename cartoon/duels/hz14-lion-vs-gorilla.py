"""Direction for hz14-lion-vs-gorilla (duels, Hoot & Zip daily run 20/12/2026): the 'king of the jungle' roars (heard up
to ~8 km, Smithsonian's National Zoo), but lions stay out of the wet tropical forest where gorillas live; the lion tries
to walk in and gets tangled in vines. He brags he's a born hunter; a lioness walks in (females are the primary hunters).
Zip wins a bet for the first time ever... and the lionesses carry his lunch box away ('we did the hunting')."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, DARK = (0.62, 0.38, 0.1), (0.2, 0.2, 0.24)
VINE = (0.22, 0.5, 0.2)


def hab_split_lion(K):
    """Split screen: the open savanna (left, lion) and the misty African forest (right, gorilla)."""
    a, b2 = P.hab_savanna(K), P.hab_cloudforest(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_edge(K):
    """Where the savanna ends and the forest wall begins (forest from x ~ 430 to the right)."""
    a, b2 = P.hab_savanna(K), P.hab_cloudforest(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(470, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(430, K.H)
        for k in range(12):
            c.line_to(430 + 40 * math.sin(k * 1.7), K.H - k * 110)
        c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
    return fn


P.HABS["split_lion"] = hab_split_lion
P.HABS["edge"] = hab_edge


def vines(c, xs, t, seed, y1=1000):
    for k, x in enumerate(xs):
        sw = 14 * math.sin(t * 2 + k)
        pts = smooth([(x, 0), (x + sw, y1 * 0.5), (x - sw, y1)], 4, False)
        line(c, pts, 12, seed + k, INK); line(c, pts, 8, seed + 10 + k, VINE)
        for j in range(4):
            px, py = pts[min(len(pts) - 1, 3 + j * 3)]
            shape(c, ell(px + 14, py, 16, 8, 10, rot=0.5), (0.35, 0.66, 0.3), 1.6, seed + 20 + j)


def roar_rings(c, x, y, t, col=(1, 0.95, 0.6)):
    for r in range(4):
        q = ((t * 1.8) + r / 4) % 1
        c.new_path(); c.set_source_rgba(col[0], col[1], col[2], 0.9 * (1 - q)); c.set_line_width(10)
        c.arc(x, y, 60 + 520 * q, -0.7, 0.7); c.stroke()


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.4)) ** 3
    P.act(c, K, "lion", 200 + 12 * k, 1250, 0.62, "smug", 120 + b, rot=0.04 * k, t=t)
    P.act(c, K, "gorilla", 565 - 10 * k, 1250, 0.56, "smug", 140 + b, rot=-0.04 * k, t=t)
    P.versus(c, K, "LION", "GORILLA", GOLD, DARK, t)


def s_roar(c, t, u, dt, b, K):
    """The ROAR: the lion rears up into it (tilt back, then forward with a squash), rings fly out, the grass bends."""
    q = P.back_out(dt / 0.35)
    roar_rings(c, 560, 1000, t)
    P.act(c, K, "lion", 270, 1250, 0.9, "proud", 120 + b, who="lion", t=t, rot=-0.08 * q, sq=0.1 * max(0, 1 - abs(dt - 0.35) / 0.12))
    if dt < 1.6:
        P.boom(c, K, "ROOOAAAR!", 380, 700, 96, -0.06)


def s_far(c, t, u, dt, b, K):
    """Far away: the lion small on the left, the roar rings crossing the savanna; a distance arrow."""
    roar_rings(c, 150, 1020, t)
    P.act(c, K, "lion", 150, 1060, 0.36, "proud", 120 + b, t=t)
    line(c, [(260, 1140), (660, 1140)], 6, 300 + b, INK)
    shape(c, [(660, 1122), (700, 1140), (660, 1158)], INK, 2, 301 + b)
    K.text(c, "~8 km", 470, 1210, 54, P.RED)


def s_forest(c, t, u, dt, b, K):
    """The lion strides to the forest wall... and walks straight into the vines: stuck, mane tangled."""
    q = P.ease(min(1, dt / 1.4))
    x = 120 + 220 * q
    walk = dt < 1.4
    P.act(c, K, "lion", x, 1250 - (8 * abs(math.sin(t * 7)) if walk else 0), 0.62, "smug" if walk else "scared", 120 + b, t=t, walk=walk,
          rot=0.04 * math.sin(t * 7) if walk else -0.06, sq=0.12 * max(0, 1 - abs(dt - 1.45) / 0.12))
    vines(c, (470, 540, 610, 680), t, 320 + b, 1150)
    if dt > 1.5:
        P.boom(c, K, "BOING!", 520, 760, 70, 0.1)


def s_peek(c, t, u, dt, b, K):
    """Inside the forest the lion hides behind a big trunk and peeks out, whispering, eyes wide."""
    vines(c, (90, 650), t, 330 + b)
    peek = P.back_out(dt / 0.4)
    P.act(c, K, "lion", 650 - 150 * peek, 1250, 0.8, "scared", 120 + b, who="lion", t=t, flip=True, rot=0.05 * (1 - min(1, dt / 0.4)))
    line(c, [(525, K.H), (535, 0)], 170, 340 + b, INK)
    line(c, [(525, K.H), (535, 0)], 160, 341 + b, (0.34, 0.27, 0.2))


def s_welcome(c, t, u, dt, b, K):
    """The gorilla knuckle-walks in fast, leaning into it, lands with a squash and bows; a vine drops on his head."""
    q = P.back_out(dt / 0.45)
    P.act(c, K, "gorilla", 820 - 450 * q, 1250, 0.78, "smug", 140 + b, who="gorilla", t=t, rot=-0.12 * (1 - min(1, dt / 0.45)) + (0.08 if 0.9 < dt < 1.8 else 0),
          sq=0.12 * max(0, 1 - abs(dt - 0.45) / 0.15))
    vines(c, (120, 640), t, 350 + b)


def s_weigh(c, t, u, dt, b, K):
    P.act(c, K, "lion", 180, 1250, 0.6, "proud", 120 + b, t=t)
    P.act(c, K, "gorilla", 540, 1250, 0.56, "smug", 140 + b, t=t)


def s_hunter(c, t, u, dt, b, K):
    """'Born HUNTER!': crouch, wiggle... pounce across the frame, squash on landing, then pose."""
    if dt < 0.8:
        P.act(c, K, "lion", 200, 1250, 0.78, "hunt", 120 + b, who="lion", t=t, crouch=1.0)
    else:
        q = P.back_out((dt - 0.8) / 0.35)
        air = dt < 1.15
        P.act(c, K, "lion", 200 + 200 * q, 1250 - (120 * math.sin(min(1, (dt - 0.8) / 0.35) * math.pi) if air else 0), 0.78, "hunt" if air else "proud", 120 + b, who="lion",
              t=t, leap=air, rot=-0.15 if air else 0, sq=0.14 * max(0, 1 - abs(dt - 1.15) / 0.12))
        if 1.1 < dt < 1.8:
            P.boom(c, K, "POUNCE!", 360, 760, 80, -0.06)


def s_lioness(c, t, u, dt, b, K):
    """A lioness walks in from the left past him, unimpressed; the lion shrinks behind."""
    q = P.ease(min(1, dt / 1.0))
    P.act(c, K, "lion", 630, 1110, 0.46, "proud" if dt < 1 else "scared", 120 + b, t=t, flip=True)
    P.act(c, K, "lioness", -200 + 420 * q, 1250 - 8 * abs(math.sin(t * 7)) * (q < 1), 0.78, "smug", 180 + b, who="lioness", t=t, walk=q < 1,
          rot=0.04 * math.sin(t * 7) * (q < 1))


def s_lunch(c, t, u, dt, b, K):
    """Two lionesses carry Zip's lunch box off (it hangs between them); Zip, small in front, reaches after it."""
    q = P.ease(min(1, max(0, dt - 0.4) / 2.2))
    x = 300 + 380 * q
    P.act(c, K, "lioness", x - 140, 1150, 0.5, "smug", 180 + b, t=t, walk=q > 0, flip=False)
    lunchbox(c, x + 30, 1050 - 6 * abs(math.sin(t * 7)), 0.5, 360 + b)
    P.act(c, K, "lioness", x + 170, 1170, 0.52, "smug", 190 + b, who="lioness", t=t, walk=q > 0)
    P.act(c, K, "gecko", 150, 1270, 0.6, "nervous", 150 + b)


CFG = {
    "sign": "duel", "draw": "lion", "hab": "savanna", "animal": "lion", "title": ["LION vs GORILLA", "who would win?"],
    "verdict": ["IN OPEN COUNTRY: PROBABLY THE LION", "(but they'd almost never meet)"],
    "next": ["NEXT: ORCA vs GREAT WHITE", "(Zip bet on the shark)"],
    "overlays": {},
    "cards": [
        {"title": "A LION'S ROAR", "big": "heard up to ~8 km", "small": "Smithsonian's National Zoo"},
        {"title": "WHERE LIONS DON'T LIVE", "big": "WET TROPICAL FOREST", "small": "...where gorillas live (Smithsonian's National Zoo)"},
        {"title": "WEIGHT (adult males)", "rows": [("Lion", "150-250 kg", 0.55, (0.87, 0.67, 0.38)), ("Wild gorilla", "~143-169 kg", 0.37, (0.3, 0.3, 0.34))]},
        {"title": "IN A LION PRIDE", "big": "FEMALES: MAIN HUNTERS", "small": "males sometimes join in (Smithsonian's National Zoo)"},
    ],
    "shots": [
        {"k": "play", "hab": "split_lion", "fn": s_open},
        {"k": "play", "hab": "savanna", "fn": s_roar, "shake": 8},
        {"k": "play", "hab": "savanna", "fn": s_far, "card": 0, "card_at": 0.3},
        {"k": "play", "hab": "edge", "fn": s_forest, "card": 1, "card_at": 0.55},
        {"k": "play", "hab": "cloudforest", "fn": s_peek},
        {"k": "play", "hab": "cloudforest", "fn": s_welcome},
        {"k": "play", "hab": "split_lion", "fn": s_weigh, "card": 2, "card_at": 0.12},
        {"k": "play", "hab": "savanna", "fn": s_hunter},
        {"k": "play", "hab": "savanna", "fn": s_lioness, "card": 3, "card_at": 0.5},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "hab": "savanna", "fn": s_lunch},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

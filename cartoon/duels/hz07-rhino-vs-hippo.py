"""Direction for hz07-rhino-vs-hippo (duels, Hoot & Zip daily run 17/12/2026): the rhino can't see who he is fighting."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREY, MAUVE = (0.32, 0.33, 0.38), (0.48, 0.3, 0.46)


def rock(c, x, y, s, seed):
    """A boulder with two ears of grass: from a blurry distance, a hippo."""
    shape(c, smooth([(x - 120 * s, y), (x - 128 * s, y - 90 * s), (x - 60 * s, y - 170 * s), (x + 40 * s, y - 176 * s), (x + 118 * s, y - 100 * s), (x + 124 * s, y)], 5), (0.6, 0.54, 0.5), 4, seed)
    line(c, [(x - 40 * s, y - 150 * s), (x - 10 * s, y - 100 * s), (x - 30 * s, y - 60 * s)], 3, seed + 1, (0.42, 0.37, 0.34))
    line(c, [(x + 50 * s, y - 120 * s), (x + 30 * s, y - 70 * s)], 3, seed + 2, (0.42, 0.37, 0.34))
    for k in (-1, 1):
        shape(c, [(x + k * 50 * s - 16 * s, y - 160 * s), (x + k * 62 * s, y - 214 * s), (x + k * 50 * s + 16 * s, y - 156 * s)], (0.45, 0.55, 0.28), 3, seed + 3 + k)


def dust(c, x, y, q, seed):
    if not 0 < q < 1:
        return
    for k in range(10):
        a = math.pi * (1 + k / 9)
        r = 210 * (1 - (1 - q) ** 2)
        c.new_path(); c.set_source_rgba(0.93, 0.84, 0.64, 0.85 * (1 - q)); c.arc(x + r * math.cos(a), y + 0.5 * r * math.sin(a), 30 + 44 * q, 0, 7); c.fill()


def speed(c, t, y0, y1, n, seed, d=1):
    for k in range(n):
        x = ((k * 211 - d * t * 1900) % 1100) - 200
        y = y0 + (y1 - y0) * ((k * 37) % 100) / 100
        line(c, [(x, y), (x + 150, y)], 4, seed + k, (1, 0.97, 0.85))


def s_open(c, t, u, dt, b, K):
    """Both giants fill the frame and bump: rhino from the left, hippo from the right."""
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "hippo", 448 - 14 * k, 985, 0.82, "angry", 140 + b, flip=True, rot=0.03 * k, t=t)
    P.act(c, K, "rhino", 268 + 14 * k, 1245, 0.86, "angry", 120 + b, rot=-0.05 * k, t=t)
    dust(c, 330, 1250, (dt * 0.73) % 1, 200)
    P.versus(c, K, "RHINO", "HIPPO", GREY, MAUVE, t)


def s_rock(c, t, u, dt, b, K):
    """He threatens, nose to nose... with a rock."""
    rock(c, 600, 1195, 0.95, 300 + b)
    q = math.sin(min(1, (dt % 1.1) / 0.3) * math.pi)
    P.act(c, K, "rhino", 258 + 22 * q, 1200, 0.9, "angry", 120 + b, who="rhino", rot=0.05 * q, t=t)
    if u > 0.45:
        P.boom(c, K, "?", 606, 930 + 8 * math.sin(t * 6), 120, 0.1, (0.8, 0.45, 0.1))


def s_behind(c, t, u, dt, b, K):
    rock(c, 628, 985, 0.5, 300 + b)
    P.act(c, K, "rhino", 385, 990, 0.5, "angry", 120 + b, t=t)
    P.act(c, K, "hippo", 290, 1225, 0.98, "calm", 140 + b, who="hippo", t=t, sq=0.1 * max(0, 1 - dt / 0.3))


def s_eyes(c, t, u, dt, b, K):
    """What he sees: a blurry world, where only the moving thing stands out."""
    for k, (x, y) in enumerate(((150, 1010), (330, 1000), (520, 1015))):  # still shapes, a blur
        for r, a in ((1.0, 0.18), (0.86, 0.22), (0.7, 0.26)):
            c.save(); c.translate(x, y - 90); c.scale(1, 1.15); c.new_path(); c.arc(0, 0, 105 * r, 0, 7); c.restore()
            c.set_source_rgba(0.45, 0.42, 0.42, a); c.fill()
    x = 120 + 480 * (0.5 - 0.5 * math.cos(dt * 1.5))
    P.act(c, K, "gecko", x, 1215 - 50 * abs(math.sin(dt * 8)), 0.7, "nervous", 150 + b, rot=0.12 * math.sin(dt * 8))
    a = 40 * t
    c.save(); c.translate(x, 1070); c.rotate(math.radians(a))
    for k in range(8):
        c.rotate(math.pi / 4); line(c, [(196, 0), (232, 0)], 9, 340 + k, P.RED)
    c.restore()


def s_weight(c, t, u, dt, b, K):
    if u < 0.62:
        P.act(c, K, "rhino", 168, 1200, 0.5, "proud", 120 + b, t=t, sq=0.12 * max(0, 1 - dt / 0.3))
        P.act(c, K, "hippo", 548, 1200, 0.43, "calm", 140 + b, flip=True, t=t)
    else:
        speed(c, t, 640, 1180, 10, 350)
        P.act(c, K, "rhino", 330 + 10 * math.sin(t * 20), 1200, 0.95, "angry", 120 + b, rot=0.04, t=t, walk=True, dust=True)


def s_charge(c, t, u, dt, b, K):
    """CHARGE! ... straight past the hippo."""
    P.act(c, K, "hippo", 350, 985, 0.62, "calm", 140 + b, t=t)
    if True:
        speed(c, t, 1000, 1240, 7, 350)
        q = (u + 0.02) / 0.95
        x = 60 + 1080 * q * q
        P.act(c, K, "rhino", x, 1240, 0.95, "angry", 120 + b, who="rhino", rot=0.06, t=t, walk=True, dust=True)
        if q > 0.75:
            P.boom(c, K, "CRASH!", 405, 660, 140, -0.08)
            for k in range(6):
                a = t * 4 + k * 1.05
                shape(c, [(650 + 60 * math.cos(a) + 18 * math.cos(j * 1.257 - 1.57) * (1 if j % 2 else 0.45), 1010 + 30 * math.sin(a) + 18 * math.sin(j * 1.257 - 1.57) * (1 if j % 2 else 0.45)) for j in range(5)], (1, 0.85, 0.3), 2, 360 + k)


def s_tusks(c, t, u, dt, b, K):
    if u < 0.35:
        P.act(c, K, "hippo", 310, 1215, 1.0, "calm", 140 + b, who="hippo", t=t)
    else:
        q = P.back_out((u - 0.35) / 0.12)
        P.act(c, K, "hippo", 250, 1215, 0.86 + 0.08 * q, "yawn", 140 + b, t=t)


def s_horn(c, t, u, dt, b, K):
    """He lifts the horn next to a ruler."""
    q = P.back_out((dt - 0.2) / 0.4)
    P.act(c, K, "rhino", 290, 1225, 0.92, "proud", 120 + b, who="rhino", rot=-0.1 * q, t=t)
    if u > 0.4:
        x = 650
        shape(c, [(x, 830), (x + 44, 830), (x + 44, 1225), (x, 1225)], (1, 0.85, 0.35), 3, 380 + b)
        for k in range(1, 8):
            line(c, [(x, 830 + 49 * k), (x + (28 if k % 2 == 0 else 16), 830 + 49 * k)], 3, 381 + k)


def s_kruger(c, t, u, dt, b, K):
    """The filmed night: the hippo gapes and pushes in, the bull turns and chases it off."""
    if u < 0.5:
        P.act(c, K, "rhino", 520, 985, 0.46, "calm", 160 + b, flip=True, t=t)
        P.act(c, K, "rhino", 560, 1200, 0.52, "calm", 120 + b, flip=True, t=t)
        x = 120 + 60 * P.ease(u * 2) + 12 * math.sin(dt * 7)
        P.act(c, K, "hippo", x, 1210, 0.5, "yawn" if (dt % 1.4) > 0.5 else "angry", 140 + b, t=t, walk=True)
    else:
        q = (u - 0.5) / 0.5
        speed(c, t, 950, 1230, 7, 350, -1)
        P.act(c, K, "rhino", 520 - 10 * math.sin(t * 18), 1210, 0.56, "angry", 120 + b, flip=True, rot=-0.05, t=t, walk=True, dust=True)
        P.act(c, K, "hippo", 178 - 30 * q, 1205, 0.48, "angry", 140 + b, flip=True, rot=-0.06, t=t * 2.2, walk=True)



def s_dance(c, t, u, dt, b, K):
    """Zip's sad dance on the open savanna; behind him, the rhino stops grazing and looks up."""
    P.act(c, K, "rhino", 190, 960, 0.45, "calm", 120 + b, t=t, squint=u < 0.6)
    if u > 0.6:
        P.boom(c, K, "!", 330, 730, 130, 0.08)
    a = dt * 7
    P.act(c, K, "gecko", 484 + 50 * math.sin(a * 0.5), 1230 - 36 * abs(math.sin(a)), 0.95, "nervous", 150 + b, who="zip", rot=0.16 * math.sin(a), sq=0.12 * max(0, math.cos(a * 2)))
    for k in range(4):
        K.text(c, "\u266a", 70 + 190 * k, 800 + 26 * math.sin(t * 6 + k), 70, (0.25, 0.4, 0.8))


def s_final(c, t, u, dt, b, K):
    """Now he sees something: Zip. Run!"""
    if u < 0.3:
        z = 1.1 + 0.5 * P.ease(u / 0.3)
        c.save(); c.translate(420, 1000); c.scale(z, z); c.translate(-470, -1000)
        P.act(c, K, "rhino", 270, 1220, 1.0, "happy", 120 + b, who="rhino", t=t, squint=False)
        c.restore()
    else:
        speed(c, t, 640, 1200, 12, 350)
        P.act(c, K, "rhino", 235 + 12 * math.sin(t * 18), 1220, 0.74, "happy", 120 + b, who="rhino", rot=0.05, t=t, walk=True, dust=True, squint=False)
        P.act(c, K, "gecko", 595 + 10 * math.sin(t * 25), 1205 - 46 * abs(math.sin(t * 15)), 0.66, "shout", 150 + b, rot=0.2)


CFG = {
    "sign": "duel", "draw": "rhino", "hab": "savanna", "animal": "rhino", "title": ["RHINO vs HIPPO", "who would win?"],
    "verdict": ["ON LAND: THE RHINO", "(probably; in deep water, the hippo)"],
    "next": ["NEXT: GORILLA vs TIGER", "(Zip bet on the gorilla)"],
    "overlays": {},
    "cards": [
        {"title": "WHITE RHINO EYESIGHT", "big": "POOR", "small": "spots moving things more easily (San Diego Zoo)"},
        {"title": "MALE WEIGHT", "rows": [("White rhino", "~2,300 kg", 0.56, (0.55, 0.56, 0.6)), ("Hippo (average)", "~1,500 kg", 0.365, (0.62, 0.5, 0.62))]},
        {"title": "MALE HIPPO TUSKS", "big": "UP TO 50 cm (20 in)", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "LONGEST FRONT HORNS", "big": "~2 m (79 in)", "small": "southern white rhino (Save the Rhino)"},
        {"title": "FILMED IN GREATER KRUGER", "big": "HIPPO vs RHINO HERD", "small": "nobody was hurt (Latest Sightings)"},
    ],
    "shots": [
        {"k": "play", "hab": "savanna", "fn": s_open},
        {"k": "play", "hab": "savanna", "fn": s_rock},
        {"k": "play", "hab": "savanna", "fn": s_behind},
        {"k": "play", "hab": "savanna", "fn": s_eyes, "card": 0, "card_at": 0.12},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "savanna", "fn": s_weight, "card": 1, "card_at": 0.06},
        {"k": "play", "hab": "savanna", "fn": s_charge, "shake": 10},
        {"k": "play", "hab": "savanna", "fn": s_tusks, "card": 2, "card_at": 0.35},
        {"k": "play", "hab": "savanna", "fn": s_horn, "card": 3, "card_at": 0.35},
        {"k": "play", "hab": "savanna_night", "fn": s_kruger, "card": 4, "card_at": 0.08},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "savanna", "fn": s_dance},
        {"k": "play", "hab": "savanna", "fn": s_final, "shake": 6},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

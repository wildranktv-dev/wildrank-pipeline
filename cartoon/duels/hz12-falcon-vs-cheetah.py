"""Direction for hz12-falcon-vs-cheetah (duels, Hoot & Zip daily run 19/12/2026): a speed race, not a fight. The cheetah
sprints (93 km/h, Wilson et al. 2013), the falcon first flies UP ("wrong way!"), then stoops past everyone; the cheetah's
real secret is braking; Zip runs to collect his bet, can't brake and slides into the water hole."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

SLATE, GOLD = (0.26, 0.3, 0.42), (0.72, 0.48, 0.12)


def hab_split_speed(K):
    """Split screen: the sky (left, falcon) and the savanna (right, cheetah)."""
    a, b2 = P.hab_sky(K), P.hab_savanna(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_track(K):
    """Savanna race track: start/finish line with a checkered stripe and a little water hole on the right."""
    a = P.hab_savanna(K)

    def fn(c, t, s):
        a(c, t, s)
        for j in range(8):
            for i in range(2):
                c.set_source_rgb(*((0.1, 0.1, 0.1) if (i + j) % 2 else (1, 1, 1)))
                c.rectangle(90 + i * 22, 1100 + j * 22, 22, 22); c.fill()
    return fn


P.HABS["split_speed"] = hab_split_speed
P.HABS["track"] = hab_track


def speedlines(c, x0, x1, y0, y1, t, seed, n=7, col=(1, 1, 1)):
    for k in range(n):
        y = y0 + (y1 - y0) * k / max(1, n - 1)
        L = 80 + 60 * ((k * 37 + int(t * 20)) % 3)
        line(c, [(x0, y), (x0 + (x1 - x0) * 0.2 + L, y)], 5, seed + k, col)


def dust(c, x, y, t, k=1.0):
    for j in range(5):
        q = ((t * 2.2) + j / 5) % 1
        c.new_path(); c.set_source_rgba(0.85, 0.72, 0.5, 0.75 * (1 - q) * k); c.arc(x - 70 * q - 20 * j, y - 30 * q - 8 * j, 22 + 40 * q, 0, 7); c.fill()


def gallop(c, K, x, y, s, expr, seed, t, who=None, flip=False):
    """Cheetah at full speed: legs alternate stretched / gathered, body tilted into the run."""
    ph = math.sin(t * 16)
    P.act(c, K, "cheetah", x, y - 20 * abs(ph), s, expr, seed, who=who, flip=flip, t=t * 3, leap=ph > 0, walk=ph <= 0, rot=(0.06 if not flip else -0.06))


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "peregrine", 170, 940 - 20 * k, 0.6, "smug", 120 + b, t=t, wing=0.9, up=0.4 * math.sin(t * 8))
    P.act(c, K, "cheetah", 470 - 10 * k, 1250, 0.72, "smug", 160 + b, flip=True, t=t)
    P.versus(c, K, "FALCON", "CHEETAH", SLATE, GOLD, t)


def s_sprint(c, t, u, dt, b, K):
    """The cheetah crosses the screen at full speed, then stops dead with a squash and poses."""
    if dt < 1.1:
        x = -300 + 760 * (dt / 1.1)
        speedlines(c, x - 600, x - 300, 980, 1160, t, 200 + b)
        gallop(c, K, x, 1240, 0.82, "hunt", 160 + b, t, who="cheetah")
        dust(c, x - 280, 1240, t)
    else:
        a = dt - 1.1
        P.act(c, K, "cheetah", 460, 1240, 0.82, "proud", 160 + b, who="cheetah", t=t, rot=-0.08 * max(0, 1 - a / 0.3), sq=0.14 * max(0, 1 - a / 0.25))
        if a < 0.6:
            dust(c, 650, 1240, t, 1 - a / 0.6)


def s_botswana(c, t, u, dt, b, K):
    """Loops across the savanna (the study's 367 runs); card on top."""
    x = (dt * 420) % 1300 - 300
    gallop(c, K, x, 1240, 0.7, "hunt", 160 + b, t)
    dust(c, x - 250, 1240, t)


def s_up(c, t, u, dt, b, K):
    """'I need to go UP first': perched on a rock, then flaps straight up out of the frame."""
    shape(c, smooth([(160, 1280), (220, 1120), (420, 1100), (520, 1280)], 4), (0.6, 0.56, 0.5), 3, 300 + b)
    a = max(0.0, dt - 1.2)
    y = 1130 - 900 * a * a
    P.act(c, K, "peregrine", 340, y, 0.85, "smug", 120 + b, who="falcon", t=t, wing=0.0 if a == 0 else 1.0, up=0.7 * math.sin(t * 14) if a else 0, feet=a == 0)
    if a:
        for k in range(4):
            line(c, [(300 + 26 * k, y + 60 + 40 * k), (300 + 26 * k, y + 120 + 40 * k)], 4, 320 + k + b, (1, 1, 1))


def s_wrong(c, t, u, dt, b, K):
    """Zip on the start line with his flag, laughing; the falcon is a dot climbing in the sky."""
    a = dt * 8
    P.act(c, K, "gecko", 300, 1240 - 26 * abs(math.sin(a)), 0.9, "excited", 150 + b, who="zip", rot=0.08 * math.sin(a))
    line(c, [(420, 1140), (440, 900)], 6, 330 + b)
    shape(c, [(440, 900), (540, 920), (436, 960)], (0.85, 0.2, 0.2), 2.5, 331 + b)
    fy = 300 - dt * 60
    P.act(c, K, "peregrine", 560, fy, 0.16, "smug", 120 + b, t=t, wing=1.0, up=0.7 * math.sin(t * 14), feet=False)
    P.boom(c, K, "WRONG WAY!", 360, 560, 70, -0.06)


def s_stoop(c, t, u, dt, b, K):
    """The stoop: wings tucked, head first, from the top-left corner down across the frame."""
    q = min(1.0, dt / 2.2)
    x, y = 120 + 520 * q, -200 + 1500 * q * q
    for k in range(8):
        line(c, [(x - 150 - 30 * k, y - 300 - 60 * k), (x - 110 - 30 * k, y - 230 - 60 * k)], 5, 340 + k + b, (1, 1, 1))
    P.act(c, K, "peregrine", x, y, 0.75, "proud", 120 + b, t=t, rot=2.6, feet=False)


def s_whoosh(c, t, u, dt, b, K):
    """WHOOOSH: the falcon streaks past the cheetah; the cheetah spins, fur blown back."""
    x = -200 + 1400 * min(1.0, dt / 0.7)
    P.act(c, K, "cheetah", 380, 1240, 0.8, "scared", 160 + b, t=t, rot=-0.08 * (1 if 0.3 < dt < 1.2 else 0))
    if dt < 0.9:
        speedlines(c, x - 700, x - 260, 820, 900, t, 350 + b, n=4)
        P.act(c, K, "peregrine", x, 960, 0.6, "laugh", 120 + b, who="falcon", t=t, rot=1.45, feet=False)
    else:
        P.act(c, K, "peregrine", 600, 520 - 40 * (dt - 0.9), 0.3, "laugh", 120 + b, who="falcon", t=t, wing=1.0, up=0.6 * math.sin(t * 12), feet=False)
    if 0.2 < dt < 1.4:
        P.boom(c, K, "WHOOOSH!", 360, 700, 92, 0.08)


def s_brake(c, t, u, dt, b, K):
    """The cheetah sprints in and brakes hard: body leaning back, dust, then a sharp turn."""
    if dt < 0.8:
        x = -250 + 640 * (dt / 0.8)
        gallop(c, K, x, 1240, 0.78, "hunt", 160 + b, t, who="cheetah")
    else:
        a = dt - 0.8
        P.act(c, K, "cheetah", 400 + 20 * min(1, a / 0.2), 1240, 0.78, "smug", 160 + b, who="cheetah", t=t, rot=-0.14 * max(0, 1 - a / 0.5), sq=0.1 * max(0, 1 - a / 0.3))
        if a < 0.8:
            dust(c, 640, 1240, t, 1 - a / 0.8)
            P.boom(c, K, "SCREECH!", 360, 760, 80, -0.08)


def s_nobrake(c, t, u, dt, b, K):
    """Zip runs to collect, can't brake, and slides into the water hole: SPLASH."""
    shape(c, ell(600, 1210, 200, 50, 30), (0.3, 0.52, 0.66), 3, 360 + b)
    a = dt * 9
    if dt < 1.4:
        x = 60 + 500 * (dt / 1.4)
        P.act(c, K, "gecko", x, 1200 - 30 * abs(math.sin(a)), 0.7, "shout", 150 + b, who="zip", rot=0.2)
        speedlines(c, x - 320, x - 160, 1060, 1180, t, 362 + b, n=4, col=(0.98, 0.95, 0.85))
    else:
        q = min(1, (dt - 1.4) / 0.4)
        P.act(c, K, "gecko", 600, 1200 + 70 * q, 0.7, "nervous", 150 + b, who="zip")
        shape(c, ell(600, 1235, 205, 40, 30), (0.3, 0.52, 0.66), 2, 364 + b)
        if dt < 2.4:
            for k in range(7):
                ang = -2.9 + k * 0.45
                r_ = 60 + 140 * q
                shape(c, ell(600 + r_ * math.cos(ang), 1180 + r_ * math.sin(ang) * 0.8, 14, 20, 10), (0.6, 0.82, 0.95), 2, 366 + k + b)
            P.boom(c, K, "SPLASH!", 360, 800, 96, 0.06, (0.2, 0.42, 0.66))


def s_lunch(c, t, u, dt, b, K):
    """Zip sits in the water hole, only his head out; the falcon lands on the rock with Zip's sandwich."""
    shape(c, smooth([(420, 1280), (470, 1100), (660, 1090), (720, 1280)], 4), (0.6, 0.56, 0.5), 3, 370 + b)
    shape(c, ell(250, 1210, 220, 60, 30), (0.3, 0.52, 0.66), 3, 371 + b)
    P.act(c, K, "gecko", 250, 1290, 0.7, "nervous", 150 + b)
    shape(c, ell(250, 1240, 225, 40, 30), (0.3, 0.52, 0.66), 2, 372 + b)
    q = P.back_out(dt / 0.4)
    P.act(c, K, "peregrine", 570, 1100 - 200 * (1 - q), 0.8, "laugh", 120 + b, who="falcon", t=t, wing=0.9 * (1 - q), sq=0.12 * max(0, 1 - abs(dt - 0.4) / 0.15))
    sx, sy = 570, 1100 - 200 * (1 - q) + 6
    shape(c, [(sx - 70, sy - 40), (sx + 70, sy - 40), (sx + 70, sy - 22), (sx - 70, sy - 22)], (0.9, 0.7, 0.4), 2.4, 373 + b)
    shape(c, [(sx - 70, sy - 22), (sx + 70, sy - 22), (sx + 70, sy - 12), (sx - 70, sy - 12)], (0.4, 0.72, 0.3), 2, 374 + b)
    shape(c, [(sx - 70, sy - 12), (sx + 70, sy - 12), (sx + 70, sy + 6), (sx - 70, sy + 6)], (0.9, 0.7, 0.4), 2.4, 375 + b)


CFG = {
    "sign": "duel", "draw": "cheetah", "hab": "savanna", "animal": "cheetah", "title": ["FALCON vs CHEETAH", "who would win the race?"],
    "verdict": ["IN A DIVE: THE FALCON, BY FAR", "(on legs, nothing beats the cheetah)"],
    "next": ["NEXT: POLAR BEAR vs GRIZZLY", "(Zip bet on the polar bear)"],
    "overlays": {},
    "cards": [
        {"title": "WILD CHEETAH TOP SPEED", "big": "93 km/h", "small": "367 runs of 5 wild cheetahs, Botswana (Wilson et al., Nature 2013)"},
        {"title": "PEREGRINE STOOP (DIVE)", "big": "320+ km/h", "small": "estimates (BioNumbers; Ponitz et al., PLoS ONE 2014)"},
        {"title": "CHEETAH HUNTS (same study)", "big": "AVERAGE RUN: 173 m", "small": "braking and turning mattered more than top speed"},
    ],
    "shots": [
        {"k": "play", "hab": "split_speed", "fn": s_open},
        {"k": "play", "hab": "savanna", "fn": s_sprint},
        {"k": "play", "hab": "savanna", "fn": s_botswana, "card": 0, "card_at": 0.1},
        {"k": "play", "hab": "savanna", "fn": s_up},
        {"k": "play", "hab": "track", "fn": s_wrong},
        {"k": "play", "hab": "sky", "fn": s_stoop, "card": 1, "card_at": 0.45},
        {"k": "play", "hab": "savanna", "fn": s_whoosh, "shake": 6},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "savanna", "fn": s_brake, "card": 2, "card_at": 0.45},
        {"k": "play", "hab": "track", "fn": s_nobrake, "shake": 5},
        {"k": "play", "hab": "savanna", "fn": s_lunch},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 7, ())

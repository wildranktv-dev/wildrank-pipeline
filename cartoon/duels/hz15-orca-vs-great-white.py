"""Direction for hz15-orca-vs-great-white (duels, Hoot & Zip daily run 20/12/2026): no fight. At Southeast Farallon
Island (California) 165 tagged white sharks left within minutes when orcas visited and stayed away up to a year
(Jorgensen et al., Scientific Reports, 2019). The shark 'remembers a dentist appointment'; Zip comes back in an orca
costume 'for safety' to call his shark back and scares it off for another year."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BLACK, SLATE = (0.1, 0.1, 0.13), (0.36, 0.44, 0.54)
ROCK = (0.5, 0.46, 0.42)


def hab_farallon(K):
    """Cold Pacific off California: grey sky, the rocky Farallon island on the horizon (surface y = 560), sea below."""
    def fn(c, t, s):
        c.set_source_rgb(0.78, 0.84, 0.88); c.paint()
        shape(c, [(70, 560), (130, 470), (190, 430), (250, 470), (300, 400), (360, 450), (420, 520), (470, 560)], ROCK, 3, s + 1)
        for k in range(3):
            line(c, [(170 + 70 * k, 470 + 15 * k), (200 + 70 * k, 500 + 10 * k)], 3, s + 2 + k, (0.36, 0.33, 0.3))
        for k in range(5):  # sea birds
            bx, by = (k * 150 + t * 30) % K.W, 200 + 40 * (k % 3)
            line(c, smooth([(bx - 16, by), (bx - 6, by - 8), (bx, by), (bx + 6, by - 8), (bx + 16, by)], 3, False), 3, s + 10 + k)
        import cairocffi as cairo
        g = cairo.LinearGradient(0, 560, 0, K.H); g.add_color_stop_rgb(0, 0.2, 0.46, 0.6); g.add_color_stop_rgb(1, 0.05, 0.18, 0.32)
        c.set_source(g); c.rectangle(0, 560, K.W, K.H - 560); c.fill()
        line(c, [(0, 560 + 4 * math.sin(t * 2 + x / 60)) if False else (x, 560 + 5 * math.sin(t * 2 + x / 60)) for x in range(0, K.W + 20, 20)], 5, s + 20, (0.85, 0.93, 0.97))
        for k in range(10):  # light shafts and bubbles
            x = (k * 83 + 30) % K.W
            c.set_source_rgba(1, 1, 1, 0.06); c.move_to(x, 570); c.line_to(x + 60, 570); c.line_to(x + 160, K.H); c.line_to(x + 80, K.H); c.close_path(); c.fill()
            by = K.H - ((t * 60 + k * 120) % 700)
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.5); c.arc((k * 97 + 20) % K.W, by, 6 + k % 3, 0, 7); c.stroke()
    return fn


P.HABS["farallon"] = hab_farallon


def speed_lines(c, x, y, n, length, seed, right=True):
    for k in range(n):
        yy = y - 120 + k * 60
        d = 1 if right else -1
        line(c, [(x - d * 40, yy), (x - d * (40 + length), yy)], 4, seed + k, (0.9, 0.96, 1))


def tag(c, x, y, seed):
    shape(c, [(x - 10, y - 26), (x + 10, y - 26), (x + 10, y + 6), (x - 10, y + 6)], (1, 0.55, 0.1), 2, seed)
    line(c, [(x, y + 6), (x, y + 20)], 2, seed + 1)


def costume_zip(c, K, x, y, s, expr, seed, who=None, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    K.DU.zip_orca_fin(c, x, y, s, seed)
    P.act(c, K, "gecko", x, y, s, expr, seed + 1, who=who)
    K.DU.zip_orca_suit(c, x, y, s, seed + 2)
    c.restore(); c.new_path()


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.4)) ** 3
    P.act(c, K, "orca", 320 + 12 * k, 1010, 0.6, "smug", 120 + b, t=t, rot=-0.03 * k)
    P.act(c, K, "shark", 400 - 12 * k, 1270, 0.6, "smug", 160 + b, t=t, flip=True, rot=0.03 * k)
    P.versus(c, K, "ORCA", "GREAT WHITE", BLACK, SLATE, t, fit=930)


def s_boss(c, t, u, dt, b, K):
    """The shark patrols in front of the island, chest out, then turns to camera with a grin."""
    q = P.ease(min(1, dt / 1.2))
    P.act(c, K, "shark", -150 + 470 * q, 1050 + 14 * math.sin(t * 3), 0.9, "smug", 160 + b, who="shark", t=t,
          rot=0.05 * math.sin(t * 3), sq=0.08 * max(0, 1 - abs(dt - 1.25) / 0.12))


def s_tagged(c, t, u, dt, b, K):
    """Many little tagged sharks circle the island (165 tagged), beep beep."""
    for k in range(7):
        a = t * 0.6 + k * 0.9
        x, y = 360 + 280 * math.cos(a), 900 + 220 * math.sin(a) + 60 * (k % 3)
        flip = math.sin(a) > 0
        P.act(c, K, "shark", x, y, 0.2, "smug", 170 + k + b, t=t, flip=flip)
        tag(c, x + (8 if flip else -8), y - 70, 300 + k + b)
        if (t * 2 + k) % 1 < 0.3:
            K.text(c, "beep", x, y - 110, 26, P.RED)


def s_knock(c, t, u, dt, b, K):
    """The orca glides in from the left, stops with a little overshoot, and taps the 'door' (the water) twice."""
    q = P.back_out(dt / 0.5)
    tap = 0.06 * math.sin(dt * 20) if 0.6 < dt < 1.4 else 0
    P.act(c, K, "orca", -300 + 620 * q, 1060, 0.85, "smug", 120 + b, who="orca", t=t, rot=tap, sq=0.1 * max(0, 1 - abs(dt - 0.5) / 0.14))
    if 0.6 < dt < 1.6:
        P.boom(c, K, "KNOCK KNOCK", 360, 720, 64, -0.05, BLACK)


def s_flee(c, t, u, dt, b, K):
    """The shark spins round (scared), then ZOOMS off to the right, tilted into it, speed lines behind."""
    T = 2.0
    if dt < T:
        P.act(c, K, "shark", 380, 1050, 0.8, "scared", 160 + b, who="shark", t=t, flip=dt < 0.35, rot=0.04 * math.sin(t * 30))
        if dt > 1.2:
            P.boom(c, K, "DENTIST!", 360, 760, 80, 0.06)
    else:
        q = min(1, (dt - T) / 0.45)
        x = 380 + 700 * q ** 2
        P.act(c, K, "shark", x, 1050, 0.8, "scared", 160 + b, who="shark", t=t, rot=-0.12, sq=0.0)
        speed_lines(c, x - 300, 1000, 5, 260, 320 + b)
        if dt < 3.4:
            P.boom(c, K, "ZOOM!", 300, 760, 96, -0.08)


def s_leave(c, t, u, dt, b, K):
    """Map view of the island: tagged-shark blips race away from the island in every direction."""
    for k in range(10):
        a = k * 0.63
        r = 60 + 420 * P.ease(min(1, max(0, dt - 0.4) / 2.0))
        x, y = 360 + r * math.cos(a), 1000 + r * 0.7 * math.sin(a)
        c.new_path(); c.set_source_rgb(1, 0.55, 0.1); c.arc(x, y, 12, 0, 7); c.fill()
        line(c, [(360 + (r - 60) * math.cos(a), 1000 + (r - 60) * 0.7 * math.sin(a)), (x, y)], 3, 330 + k + b, (1, 0.8, 0.5))
    shape(c, ell(360, 1000, 60, 34, 16), ROCK, 3, 340 + b)
    P.act(c, K, "orca", 360, 1240, 0.34, "proud", 120 + b, t=t)


def s_pod(c, t, u, dt, b, K):
    """The orca, big, with two more orcas sliding in behind (the family)."""
    q = P.back_out(max(0, dt - 0.8) / 0.5)
    P.act(c, K, "orca", 120 - 400 * (1 - q), 860, 0.42, "smug", 130 + b, t=t)
    P.act(c, K, "orca", 640 + 400 * (1 - q), 900, 0.42, "smug", 140 + b, t=t, flip=True)
    P.act(c, K, "orca", 360, 1200, 0.78, "proud", 120 + b, who="orca", t=t)


def s_costume(c, t, u, dt, b, K):
    """Zip paddles out on a tiny raft in his orca costume, waving: 'Shark, come back!'."""
    q = P.ease(min(1, dt / 0.9))
    x = -100 + 400 * q
    shape(c, [(x - 110, 580), (x + 110, 580), (x + 90, 615), (x - 90, 615)], (0.7, 0.5, 0.3), 3, 350 + b)
    costume_zip(c, K, x, 585 + 4 * math.sin(t * 3), 0.75, "shout", 150 + b, who="zip", rot=0.04 * math.sin(t * 3))
    P.act(c, K, "shark", 560, 1160, 0.4, "smug", 160 + b, t=t, flip=True)


def s_again(c, t, u, dt, b, K):
    """The shark peeks back, sees 'another orca' on the raft, screams and rockets away; Zip's raft spins."""
    x0 = 300
    shape(c, [(x0 - 110, 580), (x0 + 110, 580), (x0 + 90, 615), (x0 - 90, 615)], (0.7, 0.5, 0.3), 3, 350 + b)
    costume_zip(c, K, x0, 585, 0.75, "nervous", 150 + b, rot=0.15 * math.sin(dt * 6) if dt > 1.0 else 0)
    if dt < 1.0:
        q = P.back_out(dt / 0.4)
        P.act(c, K, "shark", 820 - 300 * q, 1050, 0.7, "scared", 160 + b, who="shark", t=t, flip=True, rot=0.04 * math.sin(t * 30))
        if dt > 0.4:
            P.boom(c, K, "AAAH!", 500, 820, 80, 0.08)
    else:
        q = min(1, (dt - 1.0) / 0.5)
        x = 520 + 600 * q ** 2
        P.act(c, K, "shark", x, 1050, 0.7, "scared", 160 + b, who="shark", t=t, rot=-0.12)
        speed_lines(c, x - 260, 1000, 5, 240, 360 + b)
        P.boom(c, K, "SEE YOU NEXT YEAR!", 360, 820, 54, -0.05)


CFG = {
    "sign": "duel", "draw": "orca", "hab": "farallon", "animal": "orca", "title": ["ORCA vs GREAT WHITE", "who would win?"],
    "verdict": ["THE ORCA", "(the sharks don't even stay to find out)"],
    "next": ["NEXT: MANTIS SHRIMP vs CRAB", "(Zip bet on the crab)"],
    "overlays": {},
    "cards": [
        {"title": "GREAT WHITE SHARK", "big": "up to ~6.4 m, ~2 t", "small": "NOAA Fisheries"},
        {"title": "SE FARALLON ISLAND, CALIFORNIA", "big": "165 SHARKS TAGGED", "small": "2006-2013 (Jorgensen et al., Scientific Reports, 2019)"},
        {"title": "WHEN ORCAS SHOWED UP", "big": "SHARKS LEFT IN MINUTES", "small": "some stayed away up to a year (Jorgensen et al., 2019)"},
        {"title": "MAXIMUM LENGTH", "rows": [("Orca", "~9.8 m", 0.6, (0.1, 0.1, 0.13)), ("Great white", "~6.4 m", 0.39, (0.47, 0.53, 0.6))]},
    ],
    "shots": [
        {"k": "play", "hab": "farallon", "fn": s_open},
        {"k": "play", "hab": "farallon", "fn": s_boss, "card": 0, "card_at": 0.35},
        {"k": "play", "hab": "farallon", "fn": s_tagged, "card": 1, "card_at": 0.15},
        {"k": "play", "hab": "farallon", "fn": s_knock},
        {"k": "play", "hab": "farallon", "fn": s_flee, "shake": 6},
        {"k": "play", "hab": "farallon", "fn": s_leave, "card": 2, "card_at": 0.45},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "hab": "farallon", "fn": s_pod, "card": 3, "card_at": 0.25},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "farallon", "fn": s_costume},
        {"k": "play", "hab": "farallon", "fn": s_again, "shake": 5},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

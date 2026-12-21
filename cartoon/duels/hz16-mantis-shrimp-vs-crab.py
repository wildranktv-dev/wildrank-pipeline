"""Direction for hz16-mantis-shrimp-vs-crab (duels, Hoot & Zip daily run 21/12/2026). The adorable mantis asks 'are you
CRUNCHY?' and strikes; Zip blinks and misses it, so Hoot runs the replay (two clubs + two collapsing bubbles = four force
peaks, Patek Lab). The crab drops a claw to escape and runs off sideways with Zip's lunch; a BOO at the aquarium glass makes
Zip drop his own tail (geckos do that too)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

TEAL, CORAL = (0.05, 0.42, 0.36), (0.78, 0.24, 0.14)
FLOOR = 1150


def hab_tank(K):
    """The studio's aquarium corner: warm wall, a table with a big tank on the right (glass from x = 330)."""
    def fn(c, t, s):
        c.set_source_rgb(0.93, 0.78, 0.55); c.paint()
        for k in range(6):
            c.set_source_rgba(0.85, 0.66, 0.42, 0.5); c.rectangle(k * 130, 0, 60, 1130); c.fill()
        shape(c, [(-20, 1130), (K.W + 20, 1130), (K.W + 20, K.H + 20), (-20, K.H + 20)], (0.45, 0.29, 0.22), 4, s)
        shape(c, [(330, 640), (K.W + 30, 640), (K.W + 30, 1130), (330, 1130)], (0.42, 0.75, 0.83), 5, s + 1)
        shape(c, [(330, 1070), (K.W + 30, 1050), (K.W + 30, 1128), (330, 1128)], (0.93, 0.85, 0.63), 3, s + 2)
        for k in range(3):
            line(c, smooth([(660 + 16 * k, 1060), (650 + 20 * k + 8 * math.sin(t * 2 + k), 960), (664 + 14 * k, 880 - 20 * k)], 4, False), 11, s + 3 + k, (0.95, 0.5, 0.45))
        for k in range(7):
            by = 1050 - (t * 70 + k * 70) % 390
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(2.5); c.arc(400 + (k * 61) % 290, by, 5 + k % 4, 0, 7); c.stroke()
    return fn


P.HABS["tank"] = hab_tank


def glass(c, K, seed):
    c.set_source_rgba(1, 1, 1, 0.14); c.move_to(380, 645); c.line_to(470, 645); c.line_to(400, 1125); c.line_to(334, 1125); c.close_path(); c.fill()
    line(c, [(330, 640), (330, 1130)], 9, seed, (0.8, 0.93, 0.96))


def speed_lines(c, x, y, n, length, seed, right=True):
    for k in range(n):
        yy, d = y - 110 + k * 52, 1 if right else -1
        line(c, [(x - d * 40, yy), (x - d * (40 + length), yy)], 4, seed + k, (0.95, 0.98, 1))


def burst(c, K, x, y, r, seed, txt="", col=(1, 0.92, 0.4)):
    pts = []
    for k in range(20):
        rr = r * (1.0 if k % 2 == 0 else 0.58)
        pts.append((x + rr * math.cos(k * math.pi / 10), y + rr * math.sin(k * math.pi / 10)))
    shape(c, pts, col, 3.2, seed)
    if txt:
        K.text(c, txt, x, y + r * 0.26, r * 0.8, P.RED)


def lunch(c, K, x, y, s, seed, rot=0.0):
    """Zip's lunch: a brown paper bag with his name."""
    c.save(); c.translate(x, y); c.rotate(rot)
    shape(c, [(-44 * s, -100 * s), (-30 * s, -112 * s), (-14 * s, -98 * s), (2 * s, -112 * s), (18 * s, -98 * s), (34 * s, -112 * s), (44 * s, -98 * s), (48 * s, 0), (-48 * s, 0)], (0.8, 0.6, 0.38), 3, seed)
    K.text(c, "ZIP", 0, -34 * s, 40 * s, INK)
    c.restore(); c.new_path()


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "mantis", 185 + 12 * k, 1180, 0.8, "sweet", 120 + b, t=t, punch=0.45 * k, punch2=0.0)
    P.act(c, K, "crab", 545 - 8 * k, 1180, 0.56, "smug", 160 + b, t=t, up=0.4 + 0.5 * k)
    P.versus(c, K, "MANTIS SHRIMP", "CRAB", TEAL, CORAL, t, fit=900)


def s_side(c, t, u, dt, b, K):
    """The crab scuttles in sideways from the right, past the camera, brakes with a squash and snaps both claws."""
    T = 0.9
    q = min(1, dt / T)
    x = 1000 - 640 * P.back_out(q)
    mv = q < 1
    P.act(c, K, "crab", x, 1175, 1.0, "smug" if mv else "proud", 160 + b, who="crab", t=t, walk=mv, up=0.0 if mv else 0.85,
          rot=-0.12 if q < 0.8 else 0.0, sq=0.13 * max(0, 1 - abs(dt - T) / 0.13))
    if mv:
        speed_lines(c, x + 330, 1080, 5, 220, 300 + b, right=False)
    elif (t * 3) % 1 < 0.5:
        P.boom(c, K, "SNAP!", 170 if (t * 1.5) % 1 < 0.5 else 560, 640, 62, -0.1)


def s_burrow(c, t, u, dt, b, K):
    """The mantis pops up out of its burrow (the sand covers the lower half), looks around, and spots the passing crab."""
    q = P.back_out(max(0, dt - 0.25) / 0.5)
    P.act(c, K, "mantis", 250, 1560 - 330 * q, 1.0, "sweet", 120 + b, t=t)
    shape(c, smooth([(-60, 1210), (120, 1165), (330, 1150), (560, 1170), (K.W + 60, 1215), (K.W + 60, K.H + 60), (-60, K.H + 60)], 5), (0.85, 0.78, 0.6), 3, 340 + b)
    for k in range(6):
        c.new_path(); c.set_source_rgba(0.7, 0.62, 0.45, 0.9); c.arc(90 + k * 105, 1225 + 14 * (k % 2), 6, 0, 7); c.fill()
    x = 820 - 260 * P.ease(min(1, max(0, dt - 2.2) / 1.2))
    if dt > 2.2:
        P.act(c, K, "crab", x, 1195, 0.42, "smug", 160 + b, t=t, walk=x > 562)


def s_crunchy(c, t, u, dt, b, K):
    """Nose to nose: the mantis leans in with huge sweet eyes; on the last word both clubs fire and the crab flies back."""
    hit = u > 0.86
    q = P.ease(min(1, dt / 0.8))
    pu = 0.0 if not hit else min(1, (u - 0.86) / 0.03)
    P.act(c, K, "mantis", 70 + 100 * q, 1180, 0.88, "sweet", 120 + b, who="mantis", t=t, walk=q < 1, rot=0.05 * math.sin(t * 5) if not hit else 0.07, punch=pu)
    dx = 0 if not hit else 110 * P.ease(min(1, (u - 0.88) / 0.1))
    P.act(c, K, "crab", 555 + dx, 1180 - 0.5 * dx, 0.58, "nervous" if not hit else "scared", 160 + b, t=t, guard=1.0, gape=0.3, rot=0.0 if not hit else 0.5)
    if hit:
        burst(c, K, 470, 1010, 105, 350 + b)
        P.boom(c, K, "POW!", 400, 700, 120, -0.1)


def s_replay(c, t, u, dt, b, K):
    """Replay in slow motion: club 1, club 2, bubble 1, bubble 2 land one by one on the crab's raised claw."""
    c.set_source_rgba(0.25, 0.2, 0.45, 0.28); c.paint()
    n = u * 1.25
    p1, p2 = min(1, max(0, (n - 0.25) / 0.16)), min(1, max(0, (n - 0.45) / 0.16))
    P.act(c, K, "crab", 540 + 12 * p1 + 12 * p2, 1185, 0.58, "scared", 160 + b, t=t * 0.25, guard=1.0, gape=0.2, rot=0.05 * p1 + 0.06 * p2)
    P.act(c, K, "mantis", 150, 1185, 0.86, "proud", 120 + b, t=t * 0.25, punch=p1, punch2=p2, rot=0.03)
    for at, x, y, txt, col in ((0.40, 400, 1130, "1", (1, 0.92, 0.4)), (0.60, 420, 1000, "2", (1, 0.92, 0.4)), (0.76, 560, 1120, "3", (0.7, 0.93, 1)), (0.90, 540, 880, "4", (0.7, 0.93, 1))):
        if n > at:
            burst(c, K, x, y, 62 * P.back_out((n - at) / 0.08), 350 + b, txt, col)
        elif txt in "34" and n > at - 0.18:  # the vapour bubble grows before it collapses
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(4); c.arc(x, y, 46 * (n - at + 0.18) / 0.18, 0, 7); c.stroke()
    if (t * 1.6) % 1 < 0.65:
        K.text(c, "SLOW-MOTION REPLAY", 360, 655, 38, (1, 1, 1))


def s_bell(c, t, u, dt, b, K):
    """Reef carnival high striker: the mantis punches the pad, the puck flies up, the bell rings."""
    T = 0.7
    pu = min(1, max(0, dt - T) / 0.08) if dt < T + 0.5 else max(0, 1 - (dt - T - 0.5) / 0.3)
    x0, y0, y1 = 590, 1150, 720
    shape(c, [(x0 - 34, y1), (x0 + 34, y1), (x0 + 34, y0), (x0 - 34, y0)], (0.98, 0.93, 0.8), 4, 360 + b)
    for k in range(9):
        shape(c, [(x0 - 34, y0 - 48 * k), (x0 + 34, y0 - 48 * k), (x0 + 34, y0 - 48 * k - 24), (x0 - 34, y0 - 48 * k - 24)], (0.9, 0.3, 0.3), 1.5, 361 + k + b)
    shape(c, [(x0 - 95, y0 - 75), (x0 - 34, y0 - 75), (x0 - 34, y0), (x0 - 95, y0)], (0.35, 0.3, 0.6), 4, 372 + b)
    up = P.ease(min(1, max(0, dt - T - 0.05) / 0.3))
    ring = up >= 1
    sh = 6 * math.sin(t * 50) * max(0, 1 - (dt - T - 0.35) / 1.2) if ring else 0
    shape(c, ell(x0 + sh, y1 - 34, 52, 42, 24), (0.98, 0.8, 0.25), 4, 374 + b)
    shape(c, ell(x0, y0 - 40 - (y0 - y1 - 50) * up, 30, 18, 18), (0.2, 0.2, 0.25), 3, 376 + b)
    P.act(c, K, "mantis", 235, 1185, 1.0, "proud", 120 + b, who="mantis", t=t, punch=pu, rot=0.06 * pu)
    if ring and dt < T + 1.7:
        P.boom(c, K, "DING!", 420, 690, 78, -0.08)


def s_drop(c, t, u, dt, b, K):
    """The crab pops his claw off on purpose, grabs Zip's lunch with the other one and bolts sideways to the left."""
    T = dt / max(u, 0.01) * 0.52  # he runs over the second half of his own line
    CX = 455
    if dt < T:
        off = dt > 0.75
        P.act(c, K, "crab", CX, 1180, 0.86, "nervous", 160 + b, who="crab", t=t, right=0.0 if off else 1.0, up=0.5, rot=0.05 * math.sin(t * 28), sq=0.1 * max(0, 1 - abs(dt - 0.78) / 0.1))
        lunch(c, K, 150, 1190, 1.0, 390 + b)
        if off:
            P.boom(c, K, "POP!", 610, 800, 80, 0.12)
    else:
        q = min(1, (u - 0.52) / 0.42)
        x = CX - 830 * q ** 1.5
        P.act(c, K, "crab", x, 1180, 0.86, "scared", 160 + b, who="crab", t=t, right=0.0, up=0.6, walk=True, rot=-0.14)
        if x > 325:
            lunch(c, K, 150, 1190, 1.0, 390 + b)
        else:  # the good claw snatches the bag as he passes and swings it up
            g = P.ease(min(1, (325 - x) / 60))
            lunch(c, K, x - 175, 1190 - 175 * g, 1.0, 390 + b, 0.25 * g)
        speed_lines(c, x + 260, 1080, 5, 240, 395 + b, right=False)
        if dt < T + 1.6:
            P.boom(c, K, "BYE!", 420, 800, 90, -0.08)
    if dt > 0.75:
        d = min(1, (dt - 0.75) / 0.35)
        K.DU.crab_claw(c, 505, 1010 + 180 * d ** 2, 0.72, -0.35 + 0.5 * d, 0.5 + 0.5 * math.sin(t * 6), 398 + b)


def s_molts(c, t, u, dt, b, K):
    """The crab at home: with every molt the new claw is bigger (three molts)."""
    st = min(3, int(max(0, u - 0.12) / 0.2))
    size = (0.0, 0.4, 0.7, 1.0)[st]
    pop = max(0, 1 - ((u - 0.12) % 0.2) / 0.05) if 0 < st and u < 0.75 else 0
    P.act(c, K, "crab", 360, 1185, 0.98, "scared" if st == 0 else "proud", 160 + b, t=t, right=size, up=0.3 + 0.5 * (st == 3), sq=0.12 * pop)
    for k in range(3):
        on = st > k
        shape(c, ell(190 + 170 * k, 640, 66, 66, 26), (0.98, 0.93, 0.8) if on else (0.55, 0.68, 0.72), 4, 400 + k + b)
        K.text(c, "MOLT", 190 + 170 * k, 628, 30, INK if on else (0.4, 0.5, 0.55))
        K.text(c, str(k + 1), 190 + 170 * k, 680, 52, P.RED if on else (0.4, 0.5, 0.55))


def s_boo(c, t, u, dt, b, K):
    """Zip has his face near the glass; the mantis whispers him closer, then punches the glass: BOO."""
    K.DU.ZIP_TAIL = True
    hit = u > 0.68
    near = P.ease(min(1, u / 0.5))
    P.act(c, K, "mantis", 600, 1110, 0.72, "sweet" if not hit else "laugh", 120 + b, who="mantis", t=t, flip=True, punch=0.0 if not hit else min(1, (u - 0.68) / 0.04) * 0.7)
    glass(c, K, 410 + b)
    if not hit:
        P.act(c, K, "gecko", 130 + 60 * near, 1215, 1.05, "happy", 150 + b, rot=0.09 * near)
    else:
        j = min(1, (u - 0.68) / 0.3)
        P.act(c, K, "gecko", 190 - 5 * j, 1215 - 150 * math.sin(min(1, j * 1.4) * math.pi / 2), 1.05, "shout", 150 + b, rot=-0.06)
        P.boom(c, K, "BOO!", 480, 580, 130, 0.08)


def s_tail(c, t, u, dt, b, K):
    """Zip lands without his tail; the tail wriggles away on the floor. The mantis laughs behind the glass."""
    K.DU.ZIP_TAIL = False
    P.act(c, K, "mantis", 600, 1110, 0.72, "laugh", 120 + b, t=t, flip=True, rot=0.04 * math.sin(t * 16))
    glass(c, K, 410 + b)
    q = min(1, dt / 0.22)
    P.act(c, K, "gecko", 185, 1065 + 130 * q ** 2, 1.1, "shout", 150 + b, who="zip", sq=0.22 * max(0, 1 - abs(dt - 0.24) / 0.12), rot=0.03 * math.sin(t * 22))
    fly = min(1, dt / 0.5)
    K.DU.zip_tail(c, 250 + 240 * fly, 1205 - 260 * math.sin(fly * math.pi), 1.1, 420 + b, t)
    if dt < 1.0:
        P.boom(c, K, "POP!", 500, 580, 90, 0.1)


def s_score(c, t, u, dt, b, K):
    """Final score: Hoot reads it out, Zip stares at his wriggling tail."""
    K.DU.ZIP_TAIL = False
    P.act(c, K, "owl", 185, 1215, 1.02, "sarcastic", 130 + b, who="hoot")
    P.act(c, K, "gecko", 560, 1215, 1.0, "nervous", 150 + b)
    K.DU.zip_tail(c, 390, 1240, 0.9, 420 + b, t)
    if u > 0.3:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(40, 320, K.W - 80, 290); c.fill()
        line(c, [(40, 320), (K.W - 40, 320), (K.W - 40, 610), (40, 610)], 4, 430 + b, closed=True)
        K.text(c, "FINAL SCORE", 360, 385, 46, P.RED)
        K.text(c, "CRAB: -1 CLAW", 360, 460, 50, CORAL)
        if u > 0.58:
            K.text(c, "ZIP: -1 LUNCH", 360, 525, 50, (0.2, 0.45, 0.15))
        if u > 0.78:
            K.text(c, "AND -1 TAIL", 360, 588, 50, (0.2, 0.45, 0.15))


CFG = {
    "sign": "duel", "draw": "mantis", "hab": "reef", "animal": "mantis", "title": ["MANTIS SHRIMP vs CRAB", "who would win?"],
    "verdict": ["THE MANTIS SHRIMP", "(if the crab stays)"],
    "next": ["NEXT: KOMODO DRAGON vs KING COBRA", "(Zip bet on the cobra. Again.)"],
    "overlays": {},
    "cards": [
        {"title": "PEACOCK MANTIS SHRIMP", "big": "up to ~18 cm", "small": "Georgia Aquarium"},
        {"title": "ONE ATTACK, UP TO 4 HITS", "big": "in < 0.001 second", "small": "Patek Lab, Duke University"},
        {"title": "PEAK FORCE", "big": "~1,500 N", "small": "over 2,500x its weight (Patek Lab, Duke)"},
    ],
    "shots": [
        {"k": "play", "hab": "reef", "fn": s_open},
        {"k": "play", "hab": "reef", "fn": s_side},
        {"k": "play", "hab": "seafloor", "fn": s_burrow, "card": 0, "card_at": 0.3},
        {"k": "play", "hab": "reef", "fn": s_crunchy},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 7},
        {"k": "play", "hab": "reef", "fn": s_replay, "card": 1, "card_at": 0.32},
        {"k": "play", "hab": "seafloor", "fn": s_bell, "card": 2, "card_at": 0.45},
        {"k": "play", "hab": "reef", "fn": s_drop, "shake": 4},
        {"k": "play", "hab": "seafloor", "fn": s_molts},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "tank", "fn": s_boo},
        {"k": "play", "hab": "tank", "fn": s_tail, "shake": 6},
        {"k": "play", "hab": "tank", "fn": s_score},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, (6,))

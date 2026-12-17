"""Direction for hz05-eagle-vs-owl (duels, Hoot & Zip daily run 17/12/2026): first frame = both birds face to face."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth  # noqa: E402

BROWN, PLUM = (0.45, 0.26, 0.12), (0.3, 0.22, 0.45)
YB = 1112  # feet on the branch


def branch(c, x0, x1, seed, y=YB + 18, night=False):
    col = (0.2, 0.15, 0.16) if night else (0.45, 0.32, 0.22)
    pts = smooth([(x0, y + 12), ((x0 * 2 + x1) / 3, y + 2), ((x0 + x1 * 2) / 3, y + 12), (x1, y)], 5, False)
    line(c, pts, 44, seed, (0.13, 0.1, 0.1)); line(c, pts, 36, seed + 1, col)
    for k in range(3):
        bx = x0 + (x1 - x0) * (0.2 + 0.28 * k)
        line(c, [(bx, y), (bx + 44, y + 2)], 3, seed + 2 + k, (0.3, 0.2, 0.14) if not night else (0.1, 0.08, 0.1))


def feathers(c, x, y, dt, n, col, seed):
    for k in range(n):
        a = k * 2.4
        px = x + math.cos(a) * 190 * min(1, dt * 2.2) + 16 * math.sin(dt * 5 + k)
        py = y + math.sin(a) * 150 * min(1, dt * 2.2) + 90 * dt
        shape(c, ell(px, py, 19, 7, 12, rot=a + dt * 2), col, 2, seed + k)


def s_open(c, t, u, dt, b, K):
    """Day on the left, night on the right; they lean in and puff up at each other."""
    c.save(); c.new_path(); c.move_to(372, 0); c.line_to(K.W + 30, 0); c.line_to(K.W + 30, K.H + 30); c.line_to(348, K.H + 30); c.close_path(); c.clip()
    P.hab_pines(K, True)(c, t, 70 + b)
    c.restore(); c.new_path()
    line(c, [(372, 0), (348, K.H)], 10, 90 + b, (0.98, 0.95, 0.85))
    branch(c, -30, 340, 100 + b); branch(c, 372, 750, 110 + b, night=True)
    lunge = math.sin(min(1, (dt % 1.5) / 0.35) * math.pi)
    P.act(c, K, "eagle", 180 + 16 * lunge, YB, 1.02, "proud", 120 + b, rot=0.05 + 0.1 * lunge, t=t)
    P.act(c, K, "hornedowl", 540 - 16 * (1 - lunge), YB, 1.1, "smug", 150 + b, rot=-0.04 - 0.09 * (1 - lunge), t=t)
    P.versus(c, K, "EAGLE", "OWL", BROWN, PLUM, t)


def ov_flag(c, t, dt, b, K):
    """Completely impartial: Hoot's TEAM OWL flag pops up and waves."""
    up = P.back_out((dt - 1.2) / 0.4) if dt > 1.2 else 0
    if up <= 0:
        return
    x, y = 694, 1400 - 900 * up
    a = 0.1 * math.sin(t * 8)
    c.save(); c.translate(x, y + 330); c.rotate(a); c.translate(-x, -(y + 330))
    line(c, [(x, y + 420), (x, y - 110)], 12, 400 + b, (0.5, 0.35, 0.22))
    wv = 12 * math.sin(t * 9)
    shape(c, smooth([(x, y - 104), (x - 110, y - 118 + wv), (x - 240, y - 100 - wv), (x - 236, y + 46 - wv), (x - 110, y + 34 + wv), (x, y + 44)], 4), (0.98, 0.83, 0.3), 4, 402 + b)
    K.text(c, "TEAM", x - 122, y - 48, 54, P.RED); K.text(c, "OWL", x - 122, y + 18, 66, (0.13, 0.1, 0.1))
    c.restore()


def s_wings(c, t, u, dt, b, K):
    branch(c, -30, 750, 100 + b)
    w = P.back_out((dt - 0.1) / 0.35)
    if u > 0.72:  # ... a pillow with eyes: she leans and looks down at the little owl
        q = P.back_out((u - 0.72) / 0.1)
        P.act(c, K, "eagle", 225, YB, 1.12, "smug", 120 + b, who="eagle", rot=0.1 * q, t=t, wing=max(0, 1 - q * 1.2))
        P.act(c, K, "hornedowl", 560, YB, 0.72, "calm", 150 + b, t=t)
    else:
        P.act(c, K, "eagle", 360, YB, 0.8, "proud", 120 + b, who="eagle", sq=0.12 * max(0, 1 - dt / 0.3), t=t, wing=max(0.2, w), up=0.2 + 0.18 * math.sin(t * 7))


def s_owl(c, t, u, dt, b, K):
    branch(c, -30, 750, 100 + b)
    z = 0.7 + 0.05 * P.ease(u)
    P.act(c, K, "hornedowl", 360, YB, z, "calm", 150 + b, who="owl", t=t)


def ov_clock(c, t, dt, b, K):
    """The studio clock races from 12:00 to 9:25 pm and the light goes out."""
    q = P.ease(min(1, max(0, dt - 1.6) / 2.2))
    c.set_source_rgba(0.03, 0.04, 0.16, 0.55 * q); c.rectangle(-20, 260, K.W + 40, K.H); c.fill()
    x, y, r = 560, 400, 108
    shape(c, ell(x, y, r, r, 40), (0.98, 0.96, 0.9), 6, 420 + b)
    for k in range(12):
        a = k * math.pi / 6
        line(c, [(x + 0.84 * r * math.sin(a), y - 0.84 * r * math.cos(a)), (x + 0.94 * r * math.sin(a), y - 0.94 * r * math.cos(a))], 4, 422)
    h = 9.42 * q
    for ang, L, w in ((h * math.pi / 6, 0.5, 9), ((h % 1) * 2 * math.pi, 0.76, 6)):
        line(c, [(x, y), (x + L * r * math.sin(ang), y - L * r * math.cos(ang))], w, 430 + b)
    if q > 0.95:
        P.boom(c, K, "9:25 PM", x - 20, y + 170, 62, 0, (0.3, 0.25, 0.6))


def s_dark(c, t, u, dt, b, K):
    branch(c, -30, 750, 100 + b, night=True)
    P.act(c, K, "eagle", 300 + 3 * math.sin(t * 40), YB, 1.05, "scared", 120 + b, who="eagle", t=t)
    c.set_source_rgba(0.03, 0.04, 0.14, 0.45); c.rectangle(-20, -20, K.W + 40, K.H + 40); c.fill()
    if u > 0.35:  # two yellow eyes open in the dark behind him
        k = min(1, (u - 0.35) / 0.08)
        for ex in (548, 640):
            g = 34 * k
            c.new_path(); c.set_source_rgba(1, 0.85, 0.2, 0.25); c.arc(ex, 800, 62 * k, 0, 7); c.fill()
            shape(c, ell(ex, 800, 34, max(2, g), 24), (1, 0.82, 0.2), 3, 160 + b)
            c.new_path(); c.set_source_rgb(0.08, 0.06, 0.06); c.arc(ex - 8, 800, 14 * k, 0, 7); c.fill()


HIT = 0.74  # share of the line at which "BOO!" lands


def s_swoop(c, t, u, dt, b, K):
    """The owl glides in without a sound, then hits the perch: the eagle is knocked off."""
    branch(c, -30, 750, 100 + b, night=True)
    if u < HIT:
        P.act(c, K, "eagle", 500, YB, 0.95, "scared" if (t % 1.2) < 0.6 else "neutral", 120 + b, flip=(t % 1.2) < 0.6, t=t)
        q = P.ease(u / HIT)
        x, y = -40 + 330 * q, 720 + 260 * q + 10 * math.sin(t * 3)
        P.act(c, K, "hornedowl", x + 20, y + 100, 0.8, "smug", 150 + b, who="owl", rot=0.16, t=t, wing=1.0, up=0.28 + 0.1 * math.sin(t * 4), glow=True)
    else:
        q = min(1, (u - HIT) / (1 - HIT))
        k = P.back_out(min(1, q * 2.4))
        P.act(c, K, "eagle", 520 + 170 * q, YB - 130 * math.sin(min(1, q * 1.3) * math.pi) + 260 * q * q, 0.9, "scared", 120 + b, rot=1.5 * q, t=t, wing=0.9, up=0.5 * math.sin(t * 25))
        P.act(c, K, "hornedowl", 300 + 60 * k, YB - 20 * (1 - k), 1.0, "shout", 150 + b, who="owl", rot=0.2 * (1 - k), sq=0.2 * max(0, 1 - q * 3), t=t, wing=1.0, up=0.5)
        feathers(c, 520, 900, q * 1.2, 9, (0.36, 0.24, 0.16), 170 + b)
        P.boom(c, K, "BOO!", 250, 560, 150, -0.1, (0.75, 0.2, 0.15))


def s_fall(c, t, u, dt, b, K):
    """Flapping like mad, he drops past the trees, then catches himself: he is fine."""
    for k in range(7):  # speed lines going up
        x = 60 + k * 100
        y = (k * 237 - t * 1500) % 1200
        line(c, [(x, y), (x, y + 120)], 4, 180 + k, (0.8, 0.85, 1))
    q = min(1, u / 0.7)
    y = 760 + 320 * P.ease(q) - (90 * P.back_out((u - 0.7) / 0.2) if u > 0.7 else 0)
    P.act(c, K, "eagle", 360 + 16 * math.sin(t * 6), y, 0.78, "scared", 120 + b, who="eagle", rot=0.45 * math.sin(t * 9) * (1 - q), t=t, wing=1.0, up=0.15 + 0.75 * math.sin(t * 26))
    feathers(c, 360, 560, u * 0.9, 6, (0.36, 0.24, 0.16), 170 + b)


def s_cam(c, t, u, dt, b, K):
    """Nest-camera re-enactment in night vision."""
    branch(c, -30, 750, 100 + b, night=True)
    cyc = (dt % 2.9) / 2.9
    if cyc < 0.45:
        P.act(c, K, "eagle", 420, YB, 0.85, "smug", 120 + b, t=t)
        q = P.ease(cyc / 0.45)
        P.act(c, K, "hornedowl", -110 + 380 * q, 800 + 290 * q, 0.75, "calm", 150 + b, rot=0.2, t=t, wing=1.0, up=0.3)
    else:
        q = (cyc - 0.45) / 0.55
        P.act(c, K, "eagle", 440 + 190 * min(1, q * 1.6), YB - 110 * math.sin(min(1, q * 1.6) * math.pi) + 700 * max(0, q - 0.45), 0.82, "scared", 120 + b, rot=1.3 * min(1, q * 1.6), t=t, wing=0.9, up=0.5 * math.sin(t * 25))
        P.act(c, K, "hornedowl", 330, YB, 0.82, "smug", 150 + b, sq=0.22 * max(0, 1 - q * 5), t=t, wing=max(0, 0.9 - q * 2))
    c.set_source_rgba(0.35, 0.8, 0.5, 0.26); c.rectangle(-20, -20, K.W + 40, K.H + 40); c.fill()
    for y in range(0, K.H, 14):
        c.set_source_rgba(0, 0.1, 0, 0.1); c.rectangle(0, y, K.W, 5); c.fill()
    c.new_path(); c.set_source_rgb(0.95, 0.2, 0.2)
    if (t * 1.5) % 1 < 0.6:
        c.arc(60, 660, 13, 0, 7); c.fill()
    K.text(c, "REC", 120, 675, 38, (0.95, 1, 0.95)); K.text(c, "(re-enactment)", 360, 1235, 32, (0.95, 1, 0.95))


def ov_lost(c, t, dt, b, K):
    K.C_tears(c, t, b)


def s_nest(c, t, u, dt, b, K):
    """Zip's desk sign, microphone and all, are now the owl's nest."""
    D = P.D
    K.studio(c, P.Cam(0.05, 1.05, 790, 1.2), t, 40 + b)
    shape(c, [(40, 1010), (680, 1010), (680, K.H + 30), (40, K.H + 30)], (0.55, 0.3, 0.25), 4, 200 + b)
    K.text(c, "ZIP'S DESK", 360, 1180, 64, (0.98, 0.85, 0.35))
    line(c, [(120, 1158), (600, 1152)], 8, 203, P.RED)
    P.act(c, K, "hornedowl", 360, 985, 1.0, "smug", 150 + b, who="owl", sq=0.16 * max(0, 1 - dt / 0.35), t=t)
    for k in range(34):  # twigs
        a = (k * 0.618) % 1
        x = 130 + 460 * a
        y = 985 + 34 * math.sin(math.pi * a) * ((k % 5) / 4) - 26 * abs(2 * a - 1)
        line(c, [(x - 60, y + 10 * ((k % 3) - 1)), (x + 60, y - 12 * ((k % 4) - 1.5))], 9, 210 + k, ((0.5, 0.35, 0.2), (0.62, 0.45, 0.27), (0.4, 0.27, 0.16))[k % 3])
    line(c, [(560, 985), (600, 880)], 14, 250 + b, (0.2, 0.2, 0.22)); shape(c, ell(606, 860, 30, 34, 18), (0.3, 0.3, 0.32), 3, 251 + b)  # Zip's mic


CFG = {
    "sign": "duel", "draw": "eagle", "hab": "pines", "animal": "eagle", "title": ["EAGLE vs OWL", "who would win?"],
    "verdict": ["VERDICT: IT DEPENDS!", "eagle by day, owl by surprise at night"],
    "next": ["NEXT: JAGUAR vs CAIMAN", "(Zip already bet on the caiman)"],
    "overlays": {"flag": ov_flag, "clock": ov_clock, "lost": ov_lost},
    "cards": [
        {"title": "BALD EAGLE WINGSPAN", "big": "~2 m (80 in)", "small": "weight 3 to 6.3 kg (Cornell Lab of Ornithology)"},
        {"title": "WEIGHT", "rows": [("Bald eagle", "up to 6.3 kg", 0.5, BROWN), ("Great horned owl", "up to ~1.6 kg", 0.127, (0.5, 0.4, 0.6))]},
        {"title": "PITTSBURGH NEST CAMERA", "big": "FEB 22, 2021 - 9:25 PM", "small": "the eagle was fine (CBS Pittsburgh)"},
    ],
    "shots": [
        {"k": "play", "hab": "pines", "fn": s_open},
        {"k": "hoot", "moods": ["sarcastic", "excited"], "ov": "flag"},
        {"k": "play", "hab": "pines", "fn": s_wings, "card": 0, "card_at": 0.12},
        {"k": "play", "hab": "pines", "fn": s_owl, "card": 1, "card_at": 0.05},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "hoot", "moods": ["sarcastic", "excited"], "ov": "clock"},
        {"k": "play", "hab": "pines_night", "fn": s_dark},
        {"k": "play", "hab": "pines_night", "fn": s_swoop},
        {"k": "play", "hab": "pines_night", "fn": s_fall, "shake": 8},
        {"k": "play", "hab": "pines_night", "fn": s_cam, "card": 2, "card_at": 0.1},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zip", "moods": ["neutral", "nervous"], "ov": "lost"},
        {"k": "play", "hab": "pines_night", "fn": s_nest},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

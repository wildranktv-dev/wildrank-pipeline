"""Direction for hz13-polar-bear-vs-grizzly (duels, Hoot & Zip daily run 19/12/2026): the diva polar bear (hz04) meets
the grizzly at the whale-bone pile near Kaktovik, Alaska, where grizzlies, often smaller, chase polar bears off (USGS
researcher in the Alaska Science Forum). Twist: the Banks Island hybrid (2006, DNA: polar mom, grizzly dad) walks in and
splits Zip's bet 'half for mom, half for dad'."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

ICE, BROWN = (0.2, 0.42, 0.62), (0.45, 0.28, 0.14)
BONE = (0.96, 0.93, 0.84)


def hab_split_bears(K):
    """Split screen: the sea ice (left, polar bear) and the mountains (right, grizzly)."""
    a, b2 = P.hab_arctic(K), P.hab_mountains(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


def hab_bones(K):
    """Arctic coast near Kaktovik: grey sea, gravel beach, a pile of giant whale bones in the middle."""
    def fn(c, t, s):
        c.set_source_rgb(0.72, 0.8, 0.86); c.paint()
        c.set_source_rgb(0.42, 0.52, 0.6); c.rectangle(0, 760, K.W, 200); c.fill()
        for k in range(4):
            x = (k * 230 - t * 20) % (K.W + 200) - 100
            line(c, [(x, 800 + k * 30), (x + 90, 790 + k * 30)], 3, s + k, (0.8, 0.88, 0.92))
        shape(c, [(0, 930), (K.W, 910), (K.W, K.H), (0, K.H)], (0.66, 0.62, 0.56), 3, s + 10)
        for k in range(30):
            c.new_path(); c.set_source_rgb(0.5, 0.47, 0.43); c.arc((k * 97) % K.W, 980 + (k * 53) % 290, 4 + k % 3, 0, 7); c.fill()
        bonepile(c, 360, 1090, 1.0, s + 20)
    return fn


P.HABS["split_bears"] = hab_split_bears
P.HABS["bones"] = hab_bones


def bonepile(c, x, y, sc, seed):
    for k, (dx, dy, w, rot) in enumerate(((-120, 0, 200, 0.2), (60, -20, 240, -0.15), (-20, -60, 180, 0.05), (130, -70, 120, 0.6))):
        c.save(); c.translate(x + dx * sc, y + dy * sc); c.rotate(rot)
        shape(c, [(-w / 2 * sc, -14 * sc), (w / 2 * sc, -14 * sc), (w / 2 * sc, 14 * sc), (-w / 2 * sc, 14 * sc)], BONE, 2.6, seed + k)
        for e in (-1, 1):
            shape(c, ell(e * w / 2 * sc, 0, 24 * sc, 24 * sc, 14), BONE, 2.4, seed + 5 + k)
        c.restore(); c.new_path()
    for j in range(5):  # a curved rib
        line(c, smooth([(x - 220 * sc + j * 30, y - 20), (x - 180 * sc + j * 30, y - 150 - 10 * j), (x - 120 * sc + j * 30, y - 190 - 10 * j)], 3, False), 14 * sc, seed + 20 + j, INK)
        line(c, smooth([(x - 220 * sc + j * 30, y - 20), (x - 180 * sc + j * 30, y - 150 - 10 * j), (x - 120 * sc + j * 30, y - 190 - 10 * j)], 3, False), 9 * sc, seed + 25 + j, BONE)


def lunch_half(c, x, y, s, seed):
    shape(c, [(x - 45 * s, y - 50 * s), (x + 45 * s, y - 50 * s), (x + 45 * s, y - 30 * s), (x - 45 * s, y - 30 * s)], (0.9, 0.7, 0.4), 2.4, seed)
    shape(c, [(x - 45 * s, y - 30 * s), (x + 45 * s, y - 30 * s), (x + 45 * s, y - 20 * s), (x - 45 * s, y - 20 * s)], (0.4, 0.72, 0.3), 2, seed + 1)
    shape(c, [(x - 45 * s, y - 20 * s), (x + 45 * s, y - 20 * s), (x + 45 * s, y), (x - 45 * s, y)], (0.9, 0.7, 0.4), 2.4, seed + 2)


def s_open(c, t, u, dt, b, K):
    k = max(0, math.sin(dt * 4.6)) ** 3
    P.act(c, K, "polar", 170 + 10 * k, 1030, 0.62, "smug", 120 + b, rot=-0.04 * k, t=t)
    P.act(c, K, "grizzly", 530 - 10 * k, 1250, 0.74, "smug", 160 + b, rot=0.04 * k, t=t)
    P.versus(c, K, "POLAR BEAR", "GRIZZLY", ICE, BROWN, t)


def s_seal(c, t, u, dt, b, K):
    """She waits by a seal breathing hole, sniffing; a little whiskered nose pops up, sees her and ducks: bloop."""
    shape(c, ell(520, 1180, 70, 22, 20), (0.2, 0.36, 0.5), 3, 300 + b)
    pop = max(0, math.sin((dt - 1.0) * 3)) if 1.0 < dt < 2.05 else 0
    if pop > 0:
        shape(c, ell(520, 1180 - 26 * pop, 30, 26 * pop, 16), (0.5, 0.48, 0.46), 2.4, 301 + b)
        c.new_path(); c.set_source_rgb(*INK); c.arc(510, 1172 - 26 * pop, 4, 0, 7); c.arc(530, 1172 - 26 * pop, 4, 0, 7); c.fill()
    P.act(c, K, "polar", 270, 1240, 0.95, "proud", 120 + b, who="polar", t=t, rot=0.1 + 0.03 * math.sin(t * 5))
    if 1.6 < dt < 2.4:
        P.boom(c, K, "bloop!", 560, 1040, 60, 0.1, (0.2, 0.36, 0.5))


def s_weigh(c, t, u, dt, b, K):
    P.act(c, K, "polar", 360, 1240, 1.0, "smug", 120 + b, t=t)


def s_grow(c, t, u, dt, b, K):
    """The grizzly sits up taller and taller (coastal), then shrinks for 'inland cousins'."""
    q = P.back_out(dt / 0.5)
    sz = 0.86 + 0.18 * q
    if u > 0.6:
        sz -= 0.4 * P.ease(min(1, (u - 0.6) / 0.15))
    P.act(c, K, "grizzly", 360, 1240, sz, "proud", 160 + b, who="bear", t=t, paw=u < 0.6)


def s_arrive(c, t, u, dt, b, K):
    """Both bears walk to the whale bones from both sides, bobbing."""
    q = P.ease(min(1, dt / 2.0))
    P.act(c, K, "polar", -80 + 200 * q, 1200 - 8 * abs(math.sin(t * 6)), 0.62, "proud", 120 + b, t=t, rot=0.04 * math.sin(t * 6))
    P.act(c, K, "grizzly", 800 - 200 * q, 1240 - 8 * abs(math.sin(t * 6 + 1)), 0.7, "smug", 160 + b, t=t, rot=-0.04 * math.sin(t * 6))


def s_mine(c, t, u, dt, b, K):
    """MINE: the grizzly lunges forward, tilted into it, squash on landing; the polar bear leans back."""
    q = P.back_out(dt / 0.3)
    P.act(c, K, "polar", 165, 1200, 0.62, "scared", 120 + b, t=t, rot=-0.12 * q)
    P.act(c, K, "grizzly", 600 - 160 * q, 1240, 0.8, "proud", 160 + b, who="bear", t=t, paw=True, rot=-0.12 * (1 - q), sq=0.14 * max(0, 1 - abs(dt - 0.3) / 0.12))
    if dt > 0.2:
        P.boom(c, K, "MINE!", 420, 640, 110, -0.08)


def s_leave(c, t, u, dt, b, K):
    """'Rude!' The polar bear backs off and walks away to the left, nose in the air."""
    P.act(c, K, "grizzly", 440, 1240, 0.8, "smug", 160 + b, t=t)
    q = P.ease(min(1, max(0, dt - 0.6) / 1.4))
    P.act(c, K, "polar", 165 - 400 * q, 1200 - 8 * abs(math.sin(t * 7)) * (q > 0), 0.62, "smug" if dt < 0.6 else "proud", 120 + b, who="polar", t=t, rot=0.05 * math.sin(t * 7) * (q > 0))


def s_report(c, t, u, dt, b, K):
    """The grizzly sits on the bones; far away, three polar bears wait their turn."""
    for k, x in enumerate((90, 200, 640)):
        P.act(c, K, "polar", x, 960, 0.26, "scared", 130 + k + b, t=t)
    P.act(c, K, "grizzly", 380, 1215, 0.78, "smug", 160 + b, t=t, sq=0.03 * abs(math.sin(t * 3)))


def s_pizzly(c, t, u, dt, b, K):
    """The hybrid pops in from the right with a little overshoot and waves."""
    q = P.back_out(dt / 0.45)
    P.act(c, K, "pizzly", 820 - 460 * q, 1240, 0.9, "proud", 170 + b, who="pizzly", t=t, paw=dt > 0.5, rot=-0.1 * (1 - min(1, dt / 0.45)), sq=0.12 * max(0, 1 - abs(dt - 0.45) / 0.15))


def s_split(c, t, u, dt, b, K):
    """Half for mom, half for dad: the sandwich halves fly to the two bears in the back; Zip cries in front."""
    P.act(c, K, "polar", 110, 1010, 0.4, "proud", 120 + b, t=t)
    P.act(c, K, "grizzly", 610, 1030, 0.46, "proud", 160 + b, t=t)
    P.act(c, K, "pizzly", 360, 1180, 0.7, "smug", 170 + b, who="pizzly", t=t)
    q = P.ease(min(1, max(0, dt - 0.8) / 0.9))
    lunch_half(c, 360 - 230 * q, 900 - 120 * math.sin(q * math.pi), 1.0, 400 + b)
    lunch_half(c, 360 + 230 * q, 900 - 120 * math.sin(q * math.pi), 1.0, 410 + b)
    P.act(c, K, "gecko", 600, 1270, 0.55, "nervous", 150 + b)


CFG = {
    "sign": "duel", "draw": "grizzly", "hab": "bones", "animal": "bear", "title": ["POLAR BEAR vs GRIZZLY", "who would win?"],
    "verdict": ["AT THE BONE PILE: THE GRIZZLY", "(out on the sea ice, it's her world)"],
    "next": ["NEXT: LION vs GORILLA", "(Zip bet on the lion)"],
    "overlays": {},
    "cards": [
        {"title": "ALASKA POLAR BEAR MALES", "big": "273-545 kg", "small": "exceptional males 770+ kg (Alaska Dept. of Fish and Game)"},
        {"title": "BROWN BEAR MALES (max)", "rows": [("Coastal Alaska", "up to 680 kg", 0.9, (0.52, 0.34, 0.2)), ("Interior Alaska", "up to 227 kg", 0.3, (0.72, 0.54, 0.34))]},
        {"title": "WHALE BONES, KAKTOVIK, ALASKA", "big": "GRIZZLIES WIN THE PILE", "small": "often smaller, they chase polar bears off (Alaska Science Forum)"},
        {"title": "BANKS ISLAND, CANADA (2006)", "big": "POLAR MOM + GRIZZLY DAD", "small": "first wild hybrid confirmed by DNA (Alaska Science Forum)"},
    ],
    "shots": [
        {"k": "play", "hab": "split_bears", "fn": s_open},
        {"k": "play", "hab": "arctic", "fn": s_seal},
        {"k": "play", "hab": "arctic", "fn": s_weigh, "card": 0, "card_at": 0.15},
        {"k": "play", "hab": "mountains", "fn": s_grow, "card": 1, "card_at": 0.2},
        {"k": "play", "hab": "bones", "fn": s_arrive},
        {"k": "play", "hab": "bones", "fn": s_mine, "shake": 8},
        {"k": "play", "hab": "bones", "fn": s_leave},
        {"k": "play", "hab": "bones", "fn": s_report, "card": 2, "card_at": 0.15},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "hab": "arctic", "fn": s_pizzly, "card": 3, "card_at": 0.35},
        {"k": "play", "hab": "arctic", "fn": s_split},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

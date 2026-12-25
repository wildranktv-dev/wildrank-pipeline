"""Direction for qv15-aves-do-acampamento (Quem Venceria? #15, 28/12/2026 12:02; formato extra "Quem você escolheria?",
insights 24/12: "Escolha 3 aves brasileiras pra te defender"). O Zeca vai acampar na beira da mata e só pode levar UMA ave:
harpia, ema ou seriema. Abre com SUSTO (exp: abertura-bicho; o qv14 abriu com o final primeiro): a harpia desce em
cima da barraca de asas abertas e garras pra frente. Fatos: garras traseiras de ~7,6-10 cm, comparadas às de um urso
(Peregrine Fund); ema de 1,34-1,70 m (ADW) que desvia usando as asas como leme (Smithsonian's National Zoo); seriema
que mata e come até cobra-coral e bate a presa no chão (Peregrine Fund); canto alto, em dueto, de manhã (Peregrine
Fund). Gag nova: o Zeca escolhe a seriema contra cobra e ganha um DESPERTADOR às 5 da manhã. Final: reviravolta (o
qv14 foi "nunca se encontram"). Sem fala ao público (fica para o qv16). Sem lanche roubado (gag usada demais)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

SLATE, GREY, RED2 = (0.25, 0.27, 0.3), (0.45, 0.42, 0.38), (0.75, 0.18, 0.14)


def tag(c, K, txt, x, y, size=34, col=INK):
    w = 0.78 * size * len(txt) + 30
    w = min(w, K.W - 20)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(x - w / 2, y - size * 0.95, w, size * 1.3); c.fill()
    K.text(c, txt, x, y, size, col)


def tent(c, x, y, s, seed, shake=0.0):
    """A little orange tent with the door flap open."""
    dx = shake
    shape(c, [(x - 170 * s + dx, y), (x + dx, y - 230 * s), (x + 170 * s + dx, y)], (0.95, 0.55, 0.18), 3.4, seed)
    shape(c, [(x - 40 * s + dx, y), (x + dx, y - 150 * s), (x + 40 * s + dx, y)], (0.35, 0.2, 0.12), 2.4, seed + 1)
    line(c, [(x + dx, y - 230 * s), (x + dx, y - 270 * s)], 5, seed + 2, (0.4, 0.3, 0.2))


def branch(c, x0, x1, y, seed):
    line(c, smooth([(x0, y + 10), ((x0 + x1) / 2, y - 6), (x1, y + 4)], 4, False), 22, seed, (0.42, 0.3, 0.18))
    for k in range(4):
        shape(c, ell(x0 + 40 + k * (x1 - x0 - 80) / 3, y - 26, 46, 22, 14), (0.3, 0.5, 0.22), 2, seed + 3 + k)


def night(c, K, a=0.45):
    c.set_source_rgba(0.05, 0.07, 0.2, a); c.rectangle(0, 0, K.W, K.H); c.fill()
    c.new_path(); c.set_source_rgba(1, 0.97, 0.8, 0.95); c.arc(580, 200, 40, 0, 7); c.fill()


def title3(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 300, K.W, 230); c.fill()
    K.text(c, "HARPIA, EMA", K.W / 2, 390, 84, SLATE)
    K.text(c, "OU SERIEMA?", K.W / 2, 488, 84, RED2)


def clock(c, K, x, y, r, t, seed):
    """Alarm clock bubble (the gag: the seriema is an alarm clock)."""
    sh = 6 * math.sin(t * 40)
    shape(c, ell(x + sh, y, r, r, 30), (0.98, 0.97, 0.94), 4, seed)
    for side in (-1, 1):
        shape(c, ell(x + sh + side * r * 0.7, y - r * 0.9, r * 0.32, r * 0.24, 14), (0.85, 0.2, 0.16), 3, seed + 2 + side)
    line(c, [(x + sh, y), (x + sh, y - r * 0.65)], 6, seed + 5)
    line(c, [(x + sh, y), (x + sh + r * 0.5, y)], 6, seed + 6)
    K.text(c, "5h", x + sh, y + r * 0.6, int(r * 0.45), P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the harpy swoops down over Zeca's tent, wings wide, talons forward; Zeca jumps back, scared."""
    tent(c, 260, 1250, 1.0, 400 + b)
    P.act(c, K, "gecko", 560, 1250, 0.85, "nervous", 150 + b, rot=0.12)
    q = P.ease(min(1.0, dt / 0.9))
    P.act(c, K, "harpy", 330, 880 + 120 * q, 0.95, "angry", 200 + b, who="harpy", wing=1.0, up=0.5 * math.sin(t * 9), crest=1.0)
    title3(c, K)


def s_zeca(c, t, u, dt, b, K):
    """Zeca with a giant backpack, shouting; a sign 'SÓ CABE 1 AVE' on a post."""
    tent(c, 160, 1250, 0.7, 400 + b)
    line(c, [(560, 1250), (560, 900)], 14, 410 + b, (0.45, 0.3, 0.16))
    shape(c, [(430, 830), (690, 830), (690, 960), (430, 960)], (0.82, 0.64, 0.4), 4, 411 + b)
    K.text(c, "SÓ CABE", 560, 880, 40, INK)
    K.text(c, "1 AVE!", 560, 940, 52, P.RED)
    shape(c, [(250, 1120), (390, 1120), (380, 1250), (260, 1250)], (0.3, 0.45, 0.6), 3, 412 + b)  # backpack
    a = dt * 9
    P.act(c, K, "gecko", 330, 1250 - 24 * abs(math.sin(a)), 0.9, "shout", 150 + b, who="zip", rot=0.1 * math.sin(a))


def s_talons(c, t, u, dt, b, K):
    """Close on the harpy on a branch: the camera looks up at its big talons gripping the wood."""
    branch(c, -20, 740, 1180, 420 + b)
    P.act(c, K, "harpy", 360, 1180, 1.25, "proud", 200 + b, crest=0.6)


def s_bear(c, t, u, dt, b, K):
    """The harpy opens its wings with a small overshoot and talks; a ruler next to the talons."""
    branch(c, -20, 740, 1210, 420 + b)
    q = P.back_out(min(1.0, dt / 0.5))
    P.act(c, K, "harpy", 360, 1210, 0.95, "proud", 200 + b, who="harpy", wing=q, crest=1.0)
    tag(c, K, "COMO AS DE UM URSO", 360, 640, 40, P.RED)


def s_ema(c, t, u, dt, b, K):
    """The rhea runs in from the left zigzagging fast, talking; Zeca turns his head to follow it."""
    x = -150 + 500 * P.ease(min(1.0, dt / 1.4)) + 30 * math.sin(dt * 7)
    P.act(c, K, "gecko", 620, 1250, 0.6, "excited", 150 + b)
    P.act(c, K, "ratite", x, 1250, 0.85, "happy", 210 + b, who="ema", t=t, run=dt < 1.6, rot=0.08 * math.sin(dt * 7))


def s_rudder(c, t, u, dt, b, K):
    """Top-down-ish chase gag: the rhea dodges left and right with one wing out like a rudder; arrows show the dodges."""
    k = math.sin(dt * 4)
    P.act(c, K, "ratite", 320 + 100 * k, 1250, 0.75, "smug", 210 + b, t=t, run=True, rot=0.16 * k)
    for j in range(3):
        y = 760 + 60 * j
        line(c, [(160, y), (300, y - 30 * (1 if j % 2 else -1)), (440, y), (560, y - 30)], 5, 430 + j + b, (0.6, 0.14, 0.12))
    tag(c, K, "ASA = LEME", 360, 660, 48, P.RED)


def s_slam(c, t, u, dt, b, K):
    """The seriema with a little coral-coloured snake in its beak swings its head down: a dust cloud and TUM! (nothing graphic)."""
    sl = 0.0 if dt < 0.9 else min(1.0, (dt - 0.9) / 0.25)
    P.act(c, K, "seriema", 400, 1250, 0.95, "angry", 220 + b, who="seriema", slam=sl, prey=sl < 1.0)
    if sl >= 1.0:
        for k in range(6):
            r = 60 + 14 * k
            shape(c, ell(560 + 30 * math.cos(k), 1220 - 10 * k, r, r * 0.55, 18), (0.86, 0.8, 0.68), 2.2, 440 + k + b)
        P.boom(c, K, "TUM!", 560, 1080, 80, -0.1, P.RED)


def s_hire(c, t, u, dt, b, K):
    """Zeca jumps up and hugs the seriema's leg; a stamp ESCOLHIDA! lands with a squash."""
    P.act(c, K, "seriema", 440, 1250, 0.9, "happy", 220 + b, t=t)
    a = dt * 9
    P.act(c, K, "gecko", 250, 1250 - 40 * abs(math.sin(a)), 0.8, "excited", 150 + b, who="zip", rot=0.1)
    q = P.back_out(min(1.0, max(0.0, dt - 0.5) / 0.4))
    if q > 0:
        c.save(); c.translate(360, 640); c.scale(q, q); c.rotate(-0.12)
        line(c, [(-230, -60), (230, -60), (230, 50), (-230, 50)], 8, 450 + b, P.RED, closed=True)
        K.text(c, "ESCOLHIDA!", 0, 22, 64, P.RED)
        c.restore(); c.new_path()


def s_night(c, t, u, dt, b, K):
    """Night: Zeca asleep in the tent (ZZZ), the seriema standing guard next to it."""
    tent(c, 300, 1250, 1.0, 400 + b)
    P.act(c, K, "seriema", 520, 1250, 0.75, "calm", 220 + b, t=t)
    night(c, K)
    for k in range(3):
        yy = 920 - ((t * 70 + k * 60) % 180)
        K.text(c, "Z", 300 + 40 * k, yy, 46 + 12 * k, (0.9, 0.9, 1))


def s_call(c, t, u, dt, b, K):
    """Dawn: TWO seriemas throw their heads back and call in duet; the tent shakes."""
    c.set_source_rgba(1, 0.75, 0.45, 0.25); c.rectangle(0, 0, K.W, K.H); c.fill()
    tent(c, 360, 1250, 0.9, 400 + b, shake=8 * math.sin(t * 50))
    P.act(c, K, "seriema", 130, 1250, 0.7, "happy", 220 + b, who="seriema", t=t, call=0.6 + 0.4 * math.sin(t * 8))
    P.act(c, K, "seriema", 600, 1250, 0.7, "happy", 260 + b, t=t, call=0.6 + 0.4 * math.cos(t * 8), flip=True)
    P.boom(c, K, "KA-KA-KA!", 360, 760, 76, 0.06, P.RED)


def s_wake(c, t, u, dt, b, K):
    """Zeca crawls out of the tent, half asleep and crying; the alarm clock bubble rings over the seriema."""
    tent(c, 230, 1250, 0.9, 400 + b)
    P.act(c, K, "seriema", 560, 1250, 0.75, "happy", 220 + b, t=t, call=0.3)
    P.act(c, K, "gecko", 330, 1250, 0.8, "nervous", 150 + b, who="zip", rot=-0.05)
    clock(c, K, 560, 700, 90, t, 460 + b)


def s_end(c, t, u, dt, b, K):
    """The harpy on its branch, smug and quiet, folds its wings; the camera eases in."""
    branch(c, -20, 740, 1180, 420 + b)
    z = 1 + 0.12 * P.ease(u)
    c.save(); c.translate(360, 1000); c.scale(z, z); c.translate(-360, -1000)
    P.act(c, K, "harpy", 360, 1180, 0.95, "smug", 200 + b, who="harpy", crest=0.4)
    c.restore(); c.new_path()


CFG = {
    "sign": "duel", "draw": "harpy", "hab": "pantanal", "animal": "harpy", "title": ["HARPIA, EMA OU SERIEMA?", "quem você escolheria?"],
    "verdict": ["QUEM VOCÊ LEVAVA?", "harpia, ema ou seriema"],
    "next": ["HOJE ÀS 18h: BRASIL x ÁFRICA", "cinco rodadas de bicho contra bicho"],
    "overlays": {},
    "cards": [
        {"title": "GARRAS TRASEIRAS DA HARPIA", "big": "7,6 A 10 cm", "small": "Peregrine Fund"},
        {"title": "EMA", "big": "ATÉ ~1,70 m", "small": "de altura (Animal Diversity Web)"},
        {"title": "PRA DESVIAR DOS PREDADORES", "big": "ASAS DE LEME", "small": "Smithsonian's National Zoo"},
        {"title": "A SERIEMA COME", "big": "ATÉ COBRA-CORAL", "small": "e bate a presa no chão (Peregrine Fund)"},
        {"title": "O CANTO DA SERIEMA", "big": "ALTO, EM DUETO", "small": "muitas vezes de manhã (Peregrine Fund)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_zeca, "shake": 4},
        {"k": "play", "hab": "rainforest", "fn": s_talons, "card": 0, "card_at": 0.35},
        {"k": "play", "hab": "rainforest", "fn": s_bear},
        {"k": "play", "hab": "pantanal", "fn": s_ema, "card": 1, "card_at": 0.45},
        {"k": "play", "hab": "pantanal", "fn": s_rudder, "card": 2, "card_at": 0.5},
        {"k": "play", "hab": "pantanal", "fn": s_slam, "card": 3, "card_at": 0.65, "shake": 4},
        {"k": "play", "hab": "pantanal", "fn": s_hire},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_night, "card": 4, "card_at": 0.4},
        {"k": "play", "hab": "pantanal", "fn": s_call, "shake": 7},
        {"k": "play", "hab": "pantanal", "fn": s_wake},
        {"k": "play", "hab": "rainforest", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

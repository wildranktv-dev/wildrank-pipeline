"""Direction for qv10-tamandua-vs-onca (Quem Venceria? #10, 25/12/2026 18:00, Natal): o tamanduá-bandeira já está de pé,
apoiado no rabo, com as garras abertas na frente da onça agachada ("Chega mais. Eu dou um ABRAÇO.", exp: abertura-bicho,
tipo ameaça); a onça ri; a língua no cupinzeiro (30 mil por dia); balança de peso; o tamanduá se ergue de novo; as garras
rasgam o cupinzeiro; a cena real do Pantanal (a onça deita e só olha); "barriga cheia ou garras? os especialistas
discordam"; o tamanduá limpa com a língua as formigas do lanche do Zeca. exp: duelo-curto (~90 palavras)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREY, GOLD = (0.3, 0.27, 0.24), (0.62, 0.38, 0.1)


def mound(c, x, y, s, seed, torn=0.0):
    """A termite mound (hard clay cone); torn 0..1 opens a slash in it."""
    shape(c, smooth([(x - 120 * s, y), (x - 90 * s, y - 160 * s), (x - 30 * s, y - 300 * s), (x + 20 * s, y - 310 * s), (x + 80 * s, y - 170 * s), (x + 120 * s, y)], 5), (0.68, 0.48, 0.3), 3.6, seed)
    for k in range(5):
        line(c, [(x - 60 * s + 25 * k * s, y - (40 + 40 * k) * s), (x - 40 * s + 25 * k * s, y - (50 + 40 * k) * s)], 3, seed + 1 + k, (0.5, 0.34, 0.2))
    if torn > 0:
        shape(c, [(x - 40 * s, y - 220 * s), (x + 50 * s * torn, y - 120 * s), (x - 10 * s, y - 60 * s), (x - 60 * s * torn, y - 150 * s)], (0.3, 0.2, 0.12), 2.5, seed + 8)


def ants(c, x, y, w, t, n=14, seed=0):
    for k in range(n):
        ax = x + ((k * 37 + t * 60 * (1 if k % 2 else -1)) % w)
        ay = y + 10 * math.sin(k * 1.7 + t * 4)
        c.new_path(); c.set_source_rgb(0.15, 0.1, 0.08); c.arc(ax, ay, 4, 0, 7); c.arc(ax + 7, ay, 3, 0, 7); c.fill()


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the anteater already standing tall with its claws open; the jaguar crouches in front, ears back."""
    k = 0.5 + 0.5 * math.sin(dt * 4)
    P.act(c, K, "jaguar", 190, 1250, 0.6, "hunt", 120 + b, t=t, crouch=0.8)
    P.act(c, K, "anteater", 520, 1250, 0.7, "angry", 140 + b, who="anteater", t=t, flip=True, stand=1.0, arms=0.85 + 0.15 * k)
    P.versus(c, K, "TAMANDUÁ", "ONÇA", GREY, GOLD, t, fit=900)


def s_laugh(c, t, u, dt, b, K):
    """The jaguar laughs, rolling back; the anteater, back on four legs, licks ants off a mound."""
    mound(c, 600, 1250, 0.6, 300 + b)
    P.act(c, K, "anteater", 450, 1250, 0.46, "calm", 140 + b, t=t, tongue=0.4 + 0.3 * math.sin(t * 9))
    P.act(c, K, "jaguar", 120, 1250, 0.52, "smug", 120 + b, who="jaguar", t=t, rot=-0.08 * abs(math.sin(t * 8)))


def s_tongue(c, t, u, dt, b, K):
    """Close: the long tongue flicks in and out of the mound; a counter runs up to 30 MIL."""
    mound(c, 600, 1250, 0.9, 300 + b)
    P.act(c, K, "anteater", 230, 1250, 0.8, "smug", 140 + b, t=t, tongue=0.55 + 0.45 * abs(math.sin(t * 7)))
    ants(c, 480, 1000, 200, t, 10, 310 + b)


def s_stand(c, t, u, dt, b, K):
    """The anteater rears up (overshoot + squash), leaning on its tail; the jaguar backs off a step."""
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "jaguar", 170 - 30 * min(1, dt / 0.8), 1250, 0.55, "puzzled", 120 + b, t=t)
    P.act(c, K, "anteater", 530, 1250, 0.72, "proud", 140 + b, who="anteater", t=t, flip=True, stand=min(1.0, q), sq=0.08 * max(0, 1 - abs(dt - 0.6) / 0.15))


def s_claws(c, t, u, dt, b, K):
    """The claws rip the termite mound open (swipe, tilt into it, a bit of dust)."""
    sw = min(1.0, max(0.0, (dt - 0.3) / 0.25))
    mound(c, 520, 1250, 0.95, 300 + b, torn=sw)
    P.act(c, K, "anteater", 280, 1250, 0.78, "angry", 140 + b, t=t, stand=0.7, arms=1.0 - 0.6 * sw, rot=0.08 * sw)
    if 0.3 < dt < 1.4:
        P.boom(c, K, "CRAC!", 560, 760, 90, 0.1)


def s_pantanal(c, t, u, dt, b, K):
    """The real Pantanal scene: the anteater drinks at the lake; the jaguar creeps up behind it... and lies down to watch."""
    down = min(1.0, max(0.0, (dt - 1.2) / 0.5))
    P.act(c, K, "anteater", 470, 1250, 0.55, "calm", 140 + b, t=t, tongue=0.3 * abs(math.sin(t * 3)))
    x = 60 + 100 * min(1, dt / 1.2)
    P.act(c, K, "jaguar", x, 1250, 0.5, "smug" if down > 0 else "hunt", 120 + b, t=t, crouch=0.6 + 0.4 * down)


def s_belly(c, t, u, dt, b, K):
    """The jaguar, lying down, pats its round belly, a bit embarrassed."""
    P.act(c, K, "jaguar", 330, 1250, 0.85, "puzzled", 120 + b, who="jaguar", t=t, crouch=1.0)
    K.text(c, "barriga cheia?", 380, 860, 52, P.RED)


def s_ants(c, t, u, dt, b, K):
    """Zeca's lunch box crawling with ants; the anteater's tongue cleans it in three flicks; Zeca stares."""
    lunchbox(c, 470, 1250, 0.7, 320 + b)
    left = max(0, 1 - dt / 2.2)
    ants(c, 400, 1100 + 20 * math.sin(t), int(140 * left) or 1, t, max(1, int(14 * left)), 330 + b)
    P.act(c, K, "anteater", 170, 1250, 0.55, "happy", 140 + b, who="anteater", t=t, tongue=0.6 + 0.4 * abs(math.sin(t * 6)))
    P.act(c, K, "gecko", 640, 1250, 0.6, "nervous", 150 + b, rot=-0.1)


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["TAMANDUÁ vs ONÇA", "quem venceria?"],
    "verdict": ["BARRIGA CHEIA OU GARRAS?", "os especialistas discordam (National Geographic Brasil)"],
    "next": ["O ABRAÇO MAIS PERIGOSO DO PANTANAL", "tamanduá-bandeira: de pé, ele vira problema"],
    "overlays": {},
    "cards": [
        {"title": "O TAMANDUÁ COME", "big": "ATÉ 30 MIL", "small": "formigas e cupins por dia (BBC Wildlife)"},
        {"title": "PESO", "rows": [("Onça do Pantanal (macho, média)", "~100 kg", 0.6, GOLD), ("Tamanduá-bandeira", "27 a 45 kg", 0.27, GREY)]},
        {"title": "AS GARRAS", "big": "AFASTAM ONÇA E PUMA", "small": "BBC Wildlife"},
        {"title": "PANTANAL, 2017", "big": "A ONÇA DEITOU", "small": "e não atacou (National Geographic Brasil)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_laugh},
        {"k": "play", "hab": "pantanal", "fn": s_tongue, "card": 0, "card_at": 0.35},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "pantanal", "fn": s_stand, "card": 1, "card_at": 0.1},
        {"k": "play", "hab": "pantanal", "fn": s_claws, "card": 2, "card_at": 0.5, "shake": 5},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_pantanal, "card": 3, "card_at": 0.55},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_belly},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "pantanal", "fn": s_ants},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

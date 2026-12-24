"""Direction for qv13-onca-vs-queixadas (Quem Venceria? #13, 27/12/2026 12:02): a onça bebe água no rio e um bando de
queixadas sai do mato batendo os dentes ("TEC-TEC-TEC! Aqui ninguém anda sozinho!", exp: abertura-bicho, tipo susto);
não é porco, é queixada (nativa); o javali é invasor (Ibama); 25-40 kg; bandos de 20 a 300 ("é torcida!"); a onça é
predadora da queixada, mas contra o bando inteiro às vezes recua; a onça vai pescar; o bando come a fruta do lanche do Zeca.
exp: abertura-bicho, duelo-curto (~103 palavras). Zeca não tem close extremo (zipx): a placa ao fundo saía cortada
(Caça-falhas 23/12/2026)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, DARK = (0.8, 0.5, 0.12), (0.22, 0.2, 0.2)
WATER = (0.2, 0.42, 0.46)


def bush(c, x, y, s, seed, shake=0.0):
    for k in range(4):
        dx = (k - 1.5) * 70 * s + shake * math.sin(k * 2.1)
        shape(c, ell(x + dx, y - (60 + 30 * (k % 2)) * s, 80 * s, 70 * s, 18), (0.2, 0.46 - 0.04 * (k % 2), 0.22), 2.8, seed + k)


def herd(c, K, t, x0, y0, n, s, b, dx=110, dy=0, run=True, crest=1.0, clack=1.0, expr="angry", who="peccary", talker=0, flip=False):
    """n queixadas in a staggered line (back to front); the talker (index) is the one whose mouth follows the voice."""
    for j in range(n):
        x = x0 + j * dx + (30 if j % 2 else 0)
        y = y0 + (j % 3) * 18 * s + j * dy
        P.act(c, K, "peccary", x, y, s * (0.92 + 0.08 * (j % 2)), expr, 300 + 13 * j + b, who=who if j == talker else None,
              t=t + 0.37 * j, run=run, crest=crest, clack=clack if j != talker else 0.0, flip=flip)


def tecs(c, K, t, b):
    for k, (x, y) in enumerate(((470, 820), (600, 700), (360, 720))):
        if (t * 3 + k * 0.33) % 1 < 0.6:
            P.boom(c, K, "TEC!", x, y, 52, -0.1 + 0.1 * k, INK)


def lunchbox(c, x, y, s, seed, open_=0.0):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    if open_ <= 0:
        line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def fruit(c, x, y, r, col, seed):
    shape(c, ell(x, y, r, r, 14), col, 2.4, seed)
    line(c, [(x, y - r), (x + 4, y - r - 12)], 3, seed + 1, (0.4, 0.3, 0.15))


def s_open(c, t, u, dt, b, K):
    """Frame 1: the jaguar drinks at the river (left, head down); the herd bursts out of the bush on the right, crests up,
    teeth clattering, already charging at it."""
    q = min(1.0, dt / 1.2)
    bush(c, 640, 1060, 1.1, 600 + b, shake=10 * math.sin(t * 30))
    P.act(c, K, "jaguar", 190, 1240, 0.55, "calm" if dt < 0.5 else "scared", 120 + b, t=t, crouch=0.6)
    herd(c, K, t, 760 - 230 * P.ease(q), 1250, 3, 0.62, b, dx=-115, flip=True, talker=0)
    tecs(c, K, t, b)
    P.versus(c, K, "ONÇA", "QUEIXADAS", GOLD, DARK, t, fit=980)


def s_jump(c, t, u, dt, b, K):
    """The jaguar leaps back (body tilted into the jump, overshoot, squash on landing), talking; the herd stops, clattering."""
    q = min(1.0, dt / 0.45)
    x = 260 - 140 * P.ease(q)
    y = 1240 - 170 * math.sin(math.pi * q) if q < 1 else 1240
    land = 0.14 * max(0.0, 1 - abs(dt - 0.5) / 0.15)
    herd(c, K, t, 640, 1250, 3, 0.55, b, dx=-100, flip=True, run=False, talker=-1)
    P.act(c, K, "jaguar", x, y, 0.55, "scared", 120 + b, who="jaguar", t=t, rot=0.3 * (1 - q), sq=land, leap=q < 1)


def s_native(c, t, u, dt, b, K):
    """One queixada steps forward (walk in, overshoot, still), pointing its white chin up; a sign with a crossed-out PORCO."""
    q = P.back_out(min(1.0, dt / 0.7))
    shape(c, [(80, 650), (330, 650), (330, 760), (80, 760)], (0.98, 0.95, 0.85), 3, 610 + b)
    K.text(c, "PORCO?", 205, 725, 50, INK)
    if u > 0.2:
        line(c, [(90, 660), (320, 750)], 9, 611 + b, P.RED); line(c, [(90, 750), (320, 660)], 9, 612 + b, P.RED)
    P.act(c, K, "peccary", 150 + 230 * q, 1250, 0.85, "proud", 300 + b, t=t, walk=dt < 0.7, crest=0.3)


def s_boar(c, t, u, dt, b, K):
    """Left: the queixada (native) on its side of a fence; right: the brown wild boar with a red INVASOR stamp."""
    line(c, [(360, 900), (360, 1280)], 12, 620 + b, (0.5, 0.36, 0.2))
    for y in (960, 1080, 1200):
        line(c, [(330, y), (390, y)], 8, 621 + b + y, (0.5, 0.36, 0.2))
    P.act(c, K, "peccary", 170, 1250, 0.6, "smug", 300 + b, t=t)
    P.act(c, K, "peccary", 530, 1250, 0.62, "scared" if u > 0.6 else "calm", 330 + b, t=t, kind="javali", flip=True)
    for x0, x1 in ((40, 300), (420, 660)):
        c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(x0, 815, x1 - x0, 110); c.fill()
    K.text(c, "QUEIXADA", 170, 860, 40, (0.15, 0.5, 0.2))
    K.text(c, "nativa", 170, 905, 32, INK)
    K.text(c, "JAVALI", 540, 860, 40, (0.45, 0.3, 0.2))
    K.text(c, "veio de fora", 540, 905, 30, INK)
    if u > 0.35:
        P.boom(c, K, "INVASOR", 540, 760, 58, -0.12, P.RED)


def s_scale(c, t, u, dt, b, K):
    """The queixada jumps on a scale (squash on landing); the needle swings and settles."""
    shape(c, [(260, 1200), (620, 1200), (620, 1260), (260, 1260)], (0.75, 0.75, 0.78), 3, 630 + b)
    shape(c, ell(440, 1120, 70, 70, 24), (0.98, 0.97, 0.94), 3, 631 + b)
    q = min(1.0, dt / 0.5)
    a = -2.6 + 1.4 * P.back_out(min(1.0, dt / 0.9))
    line(c, [(440, 1120), (440 + 55 * math.cos(a), 1120 + 55 * math.sin(a))], 5, 632 + b, P.RED)
    land = 0.15 * max(0.0, 1 - abs(dt - 0.5) / 0.15)
    y = 1200 - 160 * math.sin(math.pi * q) if q < 1 else 1200
    P.act(c, K, "peccary", 440, y, 0.7, "proud", 300 + b, who="peccary", t=t, sq=land)


def s_count(c, t, u, dt, b, K):
    """The herd crosses the screen in rows (walking); a counter runs from 20 to 300."""
    for r in range(3):
        y = 1050 + r * 95
        off = (t * 90 + r * 140) % 260
        herd(c, K, t + r, -200 + off, y, 6, 0.32 + 0.06 * r, b + 40 * r, dx=150, run=False, crest=0.4, clack=0.0, expr="calm", who=None)
    n = int(20 + 280 * P.ease(min(1.0, u * 1.15)))
    c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(170, 640, 380, 140); c.fill()
    K.text(c, f"{n}", 360, 745, 96, P.RED)


def s_hunter(c, t, u, dt, b, K):
    """The jaguar crouches in the grass, hips wiggling, eyes on the herd passing far behind."""
    herd(c, K, t, 380, 1060, 4, 0.34, b, dx=95, run=False, crest=0.3, clack=0.0, expr="calm", who=None)
    shape(c, smooth([(-20, 1130), (720, 1110), (740, 1300), (-20, 1300)], 4), (0.5, 0.66, 0.3), 3, 640 + b)
    P.act(c, K, "jaguar", 260, 1270, 0.72, "hunt", 120 + b, t=t, crouch=1.0)


def s_back(c, t, u, dt, b, K):
    """The whole herd in a wall, crests up, clattering; the jaguar backs off step by step (walking backwards), ears down."""
    herd(c, K, t, 680, 1250, 4, 0.5, b, dx=-95, flip=True, run=False, talker=-1)
    tecs(c, K, t, b)
    P.act(c, K, "jaguar", 260 - 150 * P.ease(u), 1250, 0.55, "scared", 120 + b, t=t, walk=True, rot=0.05)


def s_fish(c, t, u, dt, b, K):
    """The jaguar, in the river up to the shoulders, waves goodbye with a fish in its mouth area (swim), talking."""
    P.act(c, K, "jaguar", 330, 1020, 0.62, "happy", 120 + b, who="jaguar", t=t, swim=True)
    P.front_water(K, 1010, WATER)(c, t, 70 + b)
    fx, fy = 560 + 20 * math.sin(t * 6), 900 - 60 * abs(math.sin(t * 3))
    shape(c, smooth([(fx - 50, fy), (fx, fy - 26), (fx + 40, fy), (fx, fy + 26)], 4), (0.55, 0.7, 0.85), 2.6, 650 + b)
    shape(c, [(fx - 50, fy), (fx - 80, fy - 22), (fx - 80, fy + 22)], (0.55, 0.7, 0.85), 2.4, 651 + b)
    if u < 0.5:
        P.boom(c, K, "SPLASH!", 520, 760, 56, 0.06, (0.15, 0.4, 0.6))


def s_lunch(c, t, u, dt, b, K):
    """The herd trots to Zeca's lunch box, it pops open and fruit rolls out; the front queixada (talking) bites an apple,
    Zeca leans back."""
    q = min(1.0, dt / 0.8)
    open_ = dt > 0.9
    P.act(c, K, "gecko", 610, 1250, 0.68, "nervous", 150 + b, rot=0.12 if open_ else -0.05)
    lunchbox(c, 470, 1250, 0.5, 660 + b, open_=1.0 if open_ else 0.0)
    if open_:
        for k, (dx, col) in enumerate(((-70, (0.85, 0.2, 0.2)), (-20, (0.95, 0.7, 0.2)), (40, (0.4, 0.7, 0.25)))):
            fruit(c, 420 + dx - 60 * min(1.0, (dt - 0.9) * 2), 1240, 22, col, 670 + k + b)
    herd(c, K, t, 40 + 170 * P.ease(q), 1270, 2, 0.6, b, dx=-130, run=q < 1, crest=0.2, clack=0.0, expr="happy", talker=0)


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["ONÇA vs QUEIXADAS", "quem venceria?"],
    "verdict": ["UMA QUEIXADA: ONÇA", "o bando inteiro, batendo os dentes: às vezes a onça recua"],
    "next": ["HOJE 18h: TITANOBOA", "a maior cobra que já existiu encara a sucuri"],
    "overlays": {},
    "cards": [
        {"title": "QUEIXADA", "big": "NATIVA DO BRASIL", "small": "Tayassu pecari, o porco-do-mato do bando"},
        {"title": "JAVALI NO BRASIL", "big": "ESPÉCIE INVASORA", "small": "Ibama, Instrução Normativa 03/2013"},
        {"title": "QUEIXADA ADULTA", "big": "25 A 40 KG", "small": "Ultimate Ungulate"},
        {"title": "TAMANHO DO BANDO", "big": "20 A 300", "small": "Ultimate Ungulate"},
        {"title": "QUEIXADA COME", "big": "FRUTAS E SEMENTES", "small": "e castanhas de palmeira (Ultimate Ungulate)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open, "shake": 3},
        {"k": "play", "hab": "pantanal", "fn": s_jump, "shake": 4},
        {"k": "zip", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "hab": "pantanal", "fn": s_native, "card": 0, "card_at": 0.45},
        {"k": "play", "hab": "pantanal", "fn": s_boar, "card": 1, "card_at": 0.6},
        {"k": "play", "hab": "pantanal", "fn": s_scale, "card": 2, "card_at": 0.5},
        {"k": "play", "hab": "pantanal", "fn": s_count},
        {"k": "zip", "moods": ["nervous", "nervous"]},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_hunter},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_back, "shake": 3},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_fish},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_lunch, "card": 4, "card_at": 0.55},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

"""Direction for qv04-leao-vs-tigre (Quem Venceria? #4, 22/12/2026 18:00): o leão abre rugindo na cara do tigre
("eu NUNCA ando sozinho", exp: abertura-bicho); gangorra de peso (o tigre afunda o lado dele); rugido de 8 km contra
pulo de 6 m; as leoas chegam (a família); veredito um contra um = tigre; o tigre volta pra Ásia; o Zeca tenta trocar
a aposta para "a família" e a aposta já está encerrada."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

TAWNY, ORANGE = (0.62, 0.4, 0.12), (0.85, 0.4, 0.05)


def hab_split_lt(K):
    """Split: savanna (left, lion) | Asian teak forest (right, tiger)."""
    a, b2 = P.hab_savanna(K), P.HABS["teak"](K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


P.HABS["split_lt"] = hab_split_lt


def grass(c, t, y, n, seed, h=60):
    for k in range(n):
        x = -10 + k * 740 / n
        sw = 10 * math.sin(t * 2 + k)
        hh = h * (0.7 + 0.5 * ((k * 7) % 5) / 4)
        shape(c, [(x - 11, y + 20), (x + sw, y - hh), (x + 13, y + 20)], (0.72, 0.62, 0.3), 2, seed + k)


def roar_rings(c, x, y, t, col=(1, 0.95, 0.6), flip=False):
    for r in range(4):
        q = ((t * 1.8) + r / 4) % 1
        c.new_path(); c.set_source_rgba(col[0], col[1], col[2], 0.9 * (1 - q)); c.set_line_width(10)
        a0 = math.pi if flip else 0
        c.arc(x, y, 60 + 520 * q, a0 - 0.7, a0 + 0.7); c.stroke()


def s_open(c, t, u, dt, b, K):
    """Frame 1: the lion roars right into the tiger's face; the tiger leans back, eyes squeezed."""
    k = max(0, math.sin(dt * 5)) ** 2
    P.act(c, K, "lion", 210, 1250, 0.6, "proud", 120 + b, who="lion", t=t, rot=-0.05 * k)
    roar_rings(c, 330, 1000, t)
    P.act(c, K, "tiger", 560 + 10 * k, 1250, 0.6, "scared", 130 + b, t=t, flip=True, rot=0.08 * k)
    grass(c, t, 1275, 14, 200 + b)
    P.versus(c, K, "LEÃO", "TIGRE", TAWNY, ORANGE, t)


def s_alone(c, t, u, dt, b, K):
    """The tiger alone in its forest, walking in slowly, proud."""
    q = P.ease(min(1, dt / 1.2))
    P.act(c, K, "tiger", 760 - 400 * q, 1250 - 8 * abs(math.sin(t * 7)) * (q < 1), 0.86, "smug", 130 + b, who="tiger", t=t, flip=True, walk=q < 1)


def seesaw(c, x, y, ang, b):
    """Plank on a triangle pivot; returns (left end, right end)."""
    shape(c, [(x - 60, y + 90), (x + 60, y + 90), (x, y - 10)], (0.55, 0.4, 0.25), 3.5, 500 + b)
    L = 300
    p0 = (x - L * math.cos(ang), y - 10 + L * math.sin(ang))
    p1 = (x + L * math.cos(ang), y - 10 - L * math.sin(ang))
    line(c, [p0, p1], 30, 501 + b, INK); line(c, [p0, p1], 22, 502 + b, (0.78, 0.6, 0.38))
    return p0, p1


def s_weigh(c, t, u, dt, b, K):
    """Seesaw: the tiger's side drops (with a bounce), the lion goes up."""
    q = P.back_out(dt / 0.8)
    ang = 0.24 * q  # positive: right end goes DOWN
    p0, p1 = seesaw(c, 360, 1160, -ang, b)
    P.act(c, K, "lion", p0[0] + 70, p0[1] - 12, 0.42, "scared" if q > 0.6 else "proud", 120 + b, t=t, rot=-ang)
    P.act(c, K, "tiger", p1[0] - 70, p1[1] - 12, 0.46, "smug", 130 + b, t=t, flip=True, rot=-ang)
    grass(c, t, 1275, 14, 200 + b)


def s_roar(c, t, u, dt, b, K):
    """The lion throws its head back and roars; the rings fly across the savanna."""
    q = P.back_out(dt / 0.35)
    P.act(c, K, "lion", 230, 1250, 0.9, "proud", 120 + b, who="lion", t=t, rot=-0.08 * q, sq=0.1 * max(0, 1 - abs(dt - 0.35) / 0.12))
    roar_rings(c, 420, 950, t)
    grass(c, t, 1275, 14, 200 + b)


def s_leap(c, t, u, dt, b, K):
    """The tiger jumps across the frame, tilted into the move, and lands with a squash; the lion ducks."""
    q = min(1.0, max(0.0, (dt - 0.15) / 1.1))
    x = -60 + 550 * q
    y = 1240 - 470 * math.sin(math.pi * q)
    land = 0.18 * max(0, 1 - (dt - 1.25) / 0.3) if dt > 1.25 else 0
    P.act(c, K, "lion", 250, 1250, 0.45, "scared" if 0.3 < q < 1 else "puzzled", 120 + b, t=t, rot=0.04 * math.sin(t * 20) if 0.3 < q < 1 else 0)
    P.act(c, K, "tiger", x, y, 0.62, "proud", 130 + b, who="tiger", t=t, leap=0 < q < 1, rot=-0.25 * math.cos(math.pi * q) if 0 < q < 1 else 0, sq=land)
    for k in range(9):  # dotted arc
        qq = k / 8
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.8); c.arc(-60 + 550 * qq + 150, 1060 - 470 * math.sin(math.pi * qq), 6, 0, 7); c.fill()
    grass(c, t, 1275, 14, 200 + b)


def s_group(c, t, u, dt, b, K):
    """The lion stands proud; three lionesses walk in from the left one by one behind him."""
    for k in range(3):
        q = P.ease(min(1, max(0, (dt - 0.35 * k) / 0.9)))
        P.act(c, K, "lioness", -220 + (180 + 150 * k) * q, 1110 + 30 * k, 0.44, "smug", 180 + 10 * k + b, t=t, walk=q < 1)
    P.act(c, K, "lion", 470, 1250, 0.72, "proud", 120 + b, t=t)


def s_hello(c, t, u, dt, b, K):
    """Close: the lead lioness leans into the frame, sweet and dangerous; two more behind; the tiger, small, sweats."""
    q = P.back_out(dt / 0.4)
    P.act(c, K, "lioness", 130, 1100, 0.46, "smug", 190 + b, t=t)
    P.act(c, K, "lioness", 600, 1110, 0.46, "smug", 200 + b, t=t, flip=True)
    P.act(c, K, "tiger", 660, 1250, 0.34, "scared", 130 + b, t=t, flip=True, rot=0.04 * math.sin(t * 30))
    P.act(c, K, "lioness", 320 - 60 * (1 - q), 1250, 0.84, "smug", 180 + b, who="lioness", t=t, rot=-0.06 * (1 - q))


def s_asia(c, t, u, dt, b, K):
    """The tiger walks off into its forest; card: only India has both in the wild."""
    q = P.ease(min(1, dt / 1.6))
    P.act(c, K, "tiger", 300 + 420 * q, 1250 - 8 * abs(math.sin(t * 7)) * (q < 1), 0.7, "smug", 130 + b, who="tiger", t=t, walk=q < 1)


def ov_closed(c, t, dt, b, K):
    """Stamp over Zeca's bet: APOSTA ENCERRADA."""
    q = P.back_out((dt - 0.9) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, 520); c.rotate(-0.12); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.92); c.rectangle(-290, -80, 580, 160); c.fill()
    line(c, [(-280, -70), (280, -70), (280, 70), (-280, 70)], 8, 520 + b, P.RED, closed=True)
    K.text(c, "APOSTA", 0, -10, 62, P.RED); K.text(c, "ENCERRADA", 0, 52, 52, P.RED)
    c.restore(); c.new_path()


CFG = {
    "sign": "duel", "draw": "tiger", "hab": "savanna", "animal": "tiger", "title": ["LEÃO vs TIGRE", "quem venceria?"],
    "verdict": ["UM CONTRA UM: TIGRE", "(contra a família inteira, ninguém aposta)"],
    "next": ["NA NATUREZA, QUASE NUNCA SE ENCONTRAM", "tigre: florestas da Ásia; leão: savanas da África"],
    "overlays": {"closed": ov_closed},
    "cards": [
        {"title": "PESO DO MACHO (ATÉ)", "rows": [("Tigre-siberiano", "~300 kg", 0.75, ORANGE), ("Leão", "~250 kg", 0.62, TAWNY)]},
        {"title": "RUGIDO DO LEÃO", "big": "ATÉ 8 km", "small": "de distância (Smithsonian's National Zoo)"},
        {"title": "PULO DO TIGRE", "big": "5,5 A 6 m", "small": "Smithsonian's National Zoo"},
        {"title": "NA NATUREZA", "big": "SÓ A ÍNDIA", "small": "é o único país com os dois soltos (BBC Wildlife)"},
    ],
    "shots": [
        {"k": "play", "hab": "savanna", "fn": s_open},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "teak", "fn": s_alone},
        {"k": "play", "hab": "savanna", "fn": s_weigh, "card": 0, "card_at": 0.35},
        {"k": "play", "hab": "savanna", "fn": s_roar, "card": 1, "card_at": 0.45, "shake": 6},
        {"k": "play", "hab": "savanna", "fn": s_leap, "card": 2, "card_at": 0.6},
        {"k": "zip", "moods": ["neutral", "nervous"]},
        {"k": "play", "hab": "savanna", "fn": s_group},
        {"k": "play", "hab": "savanna", "fn": s_hello},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "teak", "fn": s_asia, "card": 3, "card_at": 0.3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "closed"},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

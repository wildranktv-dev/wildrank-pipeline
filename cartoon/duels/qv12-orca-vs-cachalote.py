"""Direction for qv12-orca-vs-cachalote (Quem Venceria? #12, 26/12/2026 18:00): o cachalote enorme encara a orca, que mede a
cabeça dele com uma fita ("Minha cabeça é um TERÇO do meu corpo.", exp: abertura-bicho, tipo fato estranho); a orca chama
o bando; tamanho; o mergulho de 600 m; Califórnia 1997: 35 orcas x 9 cachalotes; a formação margarida vista de cima; quem
é puxado para fora é buscado de volta; veredito; o Zeca quer o meio da margarida, o meio é dos filhotes. exp: duelo-curto."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

SLATE, BLK = (0.36, 0.33, 0.36), (0.1, 0.1, 0.13)


def tape(c, x0, x1, y, u, seed):
    """Yellow measuring tape unrolling from x0 to x1."""
    xe = x0 + (x1 - x0) * min(1.0, u)
    shape(c, [(x0, y - 14), (xe, y - 14), (xe, y + 14), (x0, y + 14)], (0.98, 0.85, 0.3), 2.2, seed)
    for k in range(int(abs(xe - x0) / 30)):
        xx = x0 + k * 30 * (1 if x1 > x0 else -1)
        line(c, [(xx, y - 14), (xx, y - (2 if k % 2 else -4))], 2, seed + 1 + k)


def deep(c, K, k):
    """Darken the sea for the dive (k 0..1)."""
    c.set_source_rgba(0.02, 0.05, 0.14, 0.75 * k); c.rectangle(0, 0, K.W, K.H); c.fill()


def ring(c, K, cx, cy, n, R, s, b, t, open_=0.0, out_k=None, out_d=0.0, who=None):
    """Top-down marguerite: n sperm whales, heads to the centre, tails out. open_ 0..1 spreads them; out_k is pulled out by out_d."""
    for k in range(n):
        a = k * 2 * math.pi / n + 0.2
        r = R + 160 * open_ + (out_d if k == out_k else 0)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        P.act(c, K, "spermwhale", x, y + 70 * s, s, "angry", 300 + 3 * k + b, who=who if k == 6 else None, rot=a + math.pi, t=t + k)


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the huge sperm whale (head right) talking; a small orca in front of its head unrolls a tape along it."""
    P.act(c, K, "spermwhale", 330, 1180, 0.78, "proud", 200 + b, who="spermwhale", t=t)
    tape(c, 590, 330, 1000, dt / 1.6 + 0.15, 210 + b)
    P.act(c, K, "orca", 560, 1240, 0.3, "smug", 220 + b, t=t, flip=True, rot=-0.1)
    P.versus(c, K, "CACHALOTE", "ORCA", SLATE, BLK, t, fit=900)


def s_mock(c, t, u, dt, b, K):
    """The orca laughs and rolls; two more orcas slide in behind it (overshoot), the gang."""
    P.act(c, K, "orca", 390, 1060, 0.55, "laugh", 220 + b, who="orca", t=t, rot=0.1 * math.sin(t * 9))
    for k, (x, y, d) in enumerate(((180, 820, 0.4), (560, 760, 0.8))):
        q = P.back_out(min(1.0, max(0.0, (dt - d) / 0.4)))
        P.act(c, K, "orca", x - 400 * (1 - q), y, 0.38, "smug", 230 + 7 * k + b, t=t + k)


def s_size(c, t, u, dt, b, K):
    """Side by side: the sperm whale and the orca."""
    P.act(c, K, "spermwhale", 330, 1060, 0.62, "calm", 200 + b, t=t)
    P.act(c, K, "orca", 400, 1230, 0.38, "smug", 220 + b, t=t)


def s_dive(c, t, u, dt, b, K):
    """The sperm whale dives head first; the sea darkens; a depth gauge runs down to 600 m."""
    k = P.ease(min(1.0, u * 1.3))
    deep(c, K, k)
    P.act(c, K, "spermwhale", 380, 820 + 300 * k, 0.6, "smug", 200 + b, who="spermwhale", t=t, rot=1.0)
    for j in range(8):
        y = (1100 - (t * 160 + j * 140) % 900)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(3); c.arc(560 + 20 * math.sin(j + t), y, 8 + j % 3 * 4, 0, 7); c.stroke()
    P.boom(c, K, f"{int(600 * k)} m", 150, 1130, 66, 0.0, (0.98, 0.85, 0.35))


def s_pod(c, t, u, dt, b, K):
    """Many orcas against nine sperm whales; '35' and '9' pop up."""
    for k in range(9):
        P.act(c, K, "spermwhale", 160 + (k % 3) * 210, 1000 + (k // 3) * 100, 0.2, "scared", 250 + k + b, t=t + k)
    for k in range(12):
        x = 60 + (k % 6) * 120 + 30 * math.sin(t * 2 + k)
        P.act(c, K, "orca", x, 700 + (k // 6) * 110, 0.14, "smug", 270 + k + b, t=t + k)
    if u > 0.3:
        P.boom(c, K, "35 ORCAS", 360, 560, 70, -0.03, BLK)
    if u > 0.55:
        P.boom(c, K, "9 CACHALOTES", 360, 1290 - 60, 64, 0.03, P.RED)


def s_flower(c, t, u, dt, b, K):
    """Top-down: the nine whales swing in, heads to the centre, tails out; MARGARIDA."""
    ring(c, K, 360, 760, 9, 150, 0.26, b, t, open_=1 - P.ease(min(1.0, dt / 1.2)), who="spermwhale")
    if dt > 1.2:
        P.boom(c, K, "MARGARIDA!", 360, 1200, 84, -0.04, P.RED)


def s_bring(c, t, u, dt, b, K):
    """An orca tugs one whale out of the ring by the tail; the neighbours push it back in."""
    q = math.sin(math.pi * min(1.0, dt / 2.4))
    ring(c, K, 360, 760, 9, 150, 0.26, b, t, out_k=1, out_d=170 * q)
    a = 1 * 2 * math.pi / 9 + 0.2
    ox, oy = 360 + (150 + 170 * q + 230) * math.cos(a), 760 + (150 + 170 * q + 230) * math.sin(a)
    P.act(c, K, "orca", ox, oy, 0.16, "smug", 290 + b, t=t, rot=a)
    if dt > 1.4:
        P.boom(c, K, "VOLTA!", 520, 1240, 70, 0.05, P.RED)


def s_beg(c, t, u, dt, b, K):
    """Zeca on a tiny float with his lunch box, paddling toward the middle of the flower."""
    ring(c, K, 360, 720, 9, 170, 0.24, b, t)
    x = 120 + 220 * P.ease(min(1.0, dt / 1.6))
    shape(c, ell(x, 1180, 120, 30, 20), (0.98, 0.6, 0.2), 3, 320 + b)
    P.act(c, K, "gecko", x, 1170, 0.45, "nervous", 150 + b, rot=0.06 * math.sin(t * 6))
    lunchbox(c, x + 70, 1170, 0.3, 330 + b)


def s_calf(c, t, u, dt, b, K):
    """Side view: the big sperm whale gently nudges a small calf; Zeca, on the float, looks between them."""
    P.act(c, K, "spermwhale", 300, 1000, 0.55, "calm", 200 + b, who="spermwhale", t=t)
    P.act(c, K, "spermwhale", 430, 1210, 0.24, "proud", 340 + b, t=t * 1.5)
    shape(c, ell(600, 1240, 90, 24, 20), (0.98, 0.6, 0.2), 3, 320 + b)
    P.act(c, K, "gecko", 600, 1230, 0.38, "nervous", 150 + b)


def s_baby(c, t, u, dt, b, K):
    """Zeca squeezes in next to the calf, shouting, the lunch box in his arms; the calf stares."""
    P.act(c, K, "spermwhale", 250, 1180, 0.3, "puzzled", 340 + b, t=t * 1.5)
    shk = 5 * math.sin(t * 40)
    P.act(c, K, "gecko", 520 + shk, 1250, 0.7, "shout", 150 + b, rot=-0.06)
    lunchbox(c, 600, 1120, 0.35, 330 + b)


CFG = {
    "sign": "duel", "draw": "orca", "hab": "ocean", "animal": "orca", "title": ["ORCA vs CACHALOTE", "quem venceria?"],
    "verdict": ["EM BANDO: ORCAS", "mas o cachalote também anda em grupo"],
    "next": ["A FLOR MAIS FORTE DO MAR", "cachalotes em roda: cabeças no meio, filhotes no centro"],
    "overlays": {},
    "cards": [
        {"title": "COMPRIMENTO", "rows": [("Cachalote macho (até)", "~16 m", 0.9, SLATE), ("Orca (até)", "~9,8 m", 0.55, BLK)]},
        {"title": "O MERGULHO", "big": "~600 m, ATÉ 45 MIN", "small": "NOAA Fisheries"},
        {"title": "CALIFÓRNIA, 1997", "big": "35 ORCAS x 9", "small": "Pitman et al., Marine Mammal Science (2001)"},
        {"title": "O CACHALOTE MACHO", "big": "ATÉ 45 TONELADAS", "small": "a cabeça: 1/3 do corpo (NOAA Fisheries)"},
    ],
    "shots": [
        {"k": "play", "hab": "ocean", "fn": s_open},
        {"k": "play", "hab": "ocean", "fn": s_mock},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "ocean", "fn": s_size, "card": 0, "card_at": 0.3},
        {"k": "play", "hab": "ocean", "fn": s_dive, "card": 1, "card_at": 0.6},
        {"k": "play", "hab": "ocean", "fn": s_pod, "card": 2, "card_at": 0.8},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 10},
        {"k": "play", "hab": "ocean", "fn": s_flower},
        {"k": "play", "hab": "ocean", "fn": s_bring},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "ocean", "fn": s_beg},
        {"k": "play", "hab": "ocean", "fn": s_calf},
        {"k": "play", "hab": "ocean", "fn": s_baby},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

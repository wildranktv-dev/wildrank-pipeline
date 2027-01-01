"""Direction for qv29-passaro-que-mora-atras-da-cachoeira (Quem Venceria? #29, seg 04/01/2027 12:02). Formato "qual é o
bicho?" com o pássaro em SILHUETA até a revelação: o andorinhão-das-cataratas (Cypseloides senex), tema "Em alta" de 31/12
(Foz do Iguaçu). Papel do Zeca "sabe-o-fato": ele dá as pistas; o Corujão chuta martim-pescador e beija-flor. Curiosidade:
"Qual pássaro atravessa uma cachoeira pra chegar em casa?", respondida só no fim. Fatos: ~18 cm (ICMBio), 50-100 g, ninho de
musgo, pedrinhas e barro atrás das quedas, quedas de ~80 m, o filhote faz o 1º voo atravessando a água (BBC Wildlife).
Abre com a silhueta furando a cortina de água e falando primeiro. Sem lanche, sem fala ao público, sem pré-histórico."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN = (0.12, 0.36, 0.2)
CLIFF = (0.33, 0.3, 0.27)


def falls(c, K, t, b, top=120, bot=1280, x0=-40, x1=760, behind=False):
    """A tall wall of falling water over a dark wet cliff, spray at the bottom. behind=True: seen from the cave behind it."""
    c.set_source_rgb(0.42, 0.66, 0.84) if not behind else c.set_source_rgb(0.12, 0.13, 0.14)
    c.paint()
    if not behind:
        shape(c, [(-20, top - 80), (K.W + 20, top - 80), (K.W + 20, top), (-20, top)], (0.3, 0.55, 0.3), 3, 800 + b)  # jungle on top
        for k in range(8):
            shape(c, ell(40 + k * 95, top - 90, 60, 40, 14), (0.24, 0.5, 0.26), 2, 801 + b + k)
    for k in range(26):  # the curtain: falling streaks
        x = x0 + (x1 - x0) * k / 25
        col = (0.88, 0.95, 1.0) if k % 2 else (0.72, 0.86, 0.96)
        a = 0.55 if behind else 0.95
        c.new_path(); c.set_source_rgba(col[0], col[1], col[2], a)
        w = 24 + 8 * math.sin(k * 1.7)
        c.rectangle(x - w / 2, top, w, bot - top); c.fill()
        for j in range(4):
            y = top + ((t * 900 + j * 300 + k * 53) % (bot - top))
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.8 * a); c.rectangle(x - w / 3, y, w * 0.66, 60); c.fill()
    if not behind:
        for k in range(12):  # spray
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.55); c.arc((k * 71 + t * 40) % K.W, bot - 40 - 30 * math.sin(t * 3 + k), 40 + 10 * (k % 3), 0, 7); c.fill()


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "QUAL PÁSSARO", K.W / 2, y + 80, 60, GREEN)
    K.text(c, "ATRAVESSA UMA", K.W / 2, y + 150, 56, GREEN)
    K.text(c, "CACHOEIRA?", K.W / 2, y + 222, 66, P.RED)


def splash(c, x, y, t, b, n=14, r=120):
    rr = random.Random(b + int(t * 12))
    for j in range(n):
        a = rr.uniform(0, 6.28)
        d = rr.uniform(20, r)
        c.new_path(); c.set_source_rgba(0.9, 0.97, 1.0, 0.9); c.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.7, rr.uniform(6, 14), 0, 7); c.fill()


def s_open(c, t, u, dt, b, K):
    """Frame 1 (silhueta em ação): a black silhouette bursts out of the curtain with a splash, the big question on top."""
    falls(c, K, t, b)
    q = P.ease(min(1.0, dt / 1.2))
    x = 120 + 380 * q
    P.act(c, K, "swift", x, 820 - 80 * q, 0.9, "calm", 200 + b, who="swift", t=t, sil=1.0, wet=1.0, rot=-0.15)
    if dt < 1.6:
        splash(c, 160 + 200 * q, 830, t, b)
    question(c, K)


def s_ruler(c, t, u, dt, b, K):
    """The silhouette hovers next to an 18-cm ruler, tiny in front of the giant curtain (card: 18 cm)."""
    falls(c, K, t, b)
    shape(c, [(120, 700), (560, 700), (560, 760), (120, 760)], (0.98, 0.85, 0.25), 3, 820 + b)
    for j in range(10):
        line(c, [(140 + j * 44, 700), (140 + j * 44, 724 if j % 5 else 740)], 2.4, 821 + b + j)
    P.boom(c, K, "18 cm", 340, 840, 60, 0.0, P.RED)
    P.act(c, K, "swift", 360, 600 + 12 * math.sin(t * 4), 0.7, "smug", 200 + b, t=t, sil=1.0)


def cave(c, K, t, b):
    falls(c, K, t, b, behind=True)
    shape(c, smooth([(-20, 1280), (-20, 880), (200, 820), (420, 860), (740, 800), (740, 1280)], 4), CLIFF, 4, 830 + b)
    for k in range(3):  # moss-and-mud nests on the ledge
        x = 140 + k * 220
        shape(c, ell(x, 850 - 10 * (k % 2), 70, 26, 18), (0.36, 0.5, 0.24), 3, 831 + b + k)
        shape(c, ell(x, 840 - 10 * (k % 2), 48, 12, 14), (0.45, 0.34, 0.22), 2, 834 + b + k)


def s_nest(c, t, u, dt, b, K):
    """Behind the curtain: a dark wet ledge with moss-and-mud nests; the silhouette lands on one (card: the nest)."""
    cave(c, K, t, b)
    q = P.back_out(min(1.0, dt / 0.9))
    P.act(c, K, "swift", 360, 760 - 200 * (1 - q), 0.7, "calm", 200 + b, t=t, sil=1.0, wing=0.5 + 0.5 * math.sin(t * 12) if q < 0.98 else 0.2)


def s_behind(c, t, u, dt, b, K):
    """Close on the silhouette resting on its nest, smug, water falling in front."""
    cave(c, K, t, b)
    P.act(c, K, "swift", 380, 740, 1.0, "smug", 200 + b, who="swift", t=t, sil=1.0, wing=0.15)


def s_height(c, t, u, dt, b, K):
    """Wide: the whole fall with an 80-m marker; the tiny silhouette at the bottom (card: ~80 m)."""
    falls(c, K, t, b, top=160)
    shape(c, [(640, 160), (668, 160), (668, 1240), (640, 1240)], (0.98, 0.85, 0.25), 2.6, 840 + b)
    P.boom(c, K, "~80 m", 500, 700, 64, -0.05, P.RED)
    P.act(c, K, "swift", 200 + 60 * math.sin(t), 1060, 0.25, "calm", 200 + b, t=t, sil=1.0)


def s_through(c, t, u, dt, b, K):
    """A small silhouette (the chick) tries its first flight through the water: splash, drops, out the other side."""
    falls(c, K, t, b)
    k = min(1.0, dt / 2.2)
    x = -60 + 700 * P.ease(k)
    P.act(c, K, "swift", x, 760 - 60 * math.sin(k * math.pi), 0.55, "scared" if k < 0.5 else "happy", 200 + b, t=t, sil=1.0, wet=1.0)
    if 0.25 < k < 0.75:
        splash(c, x, 760, t, b, 18, 140)
    P.boom(c, K, "1º VOO!", 360, 1040, 60, 0.05, P.RED)


def s_reveal(c, t, u, dt, b, K):
    """The reveal: the silhouette fades into the real sooty-brown swift, name tag on top."""
    falls(c, K, t, b)
    sil = max(0.0, 1.0 - dt / 0.8)
    P.act(c, K, "swift", 360, 760 + 10 * math.sin(t * 3), 1.1, "happy", 200 + b, t=t, sil=sil, wet=0.5)
    if dt > 0.6:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 300, K.W, 200); c.fill()
        K.text(c, "ANDORINHÃO-", K.W / 2, 380, 62, GREEN)
        K.text(c, "DAS-CATARATAS", K.W / 2, 460, 62, GREEN)
        K.text(c, "Foz do Iguaçu (PR)", K.W / 2, 1120, 40, INK)


def s_end(c, t, u, dt, b, K):
    """Loop: the revealed swift flies back through the curtain, the same splash as the first frame."""
    falls(c, K, t, b)
    q = P.ease(min(1.0, dt / 1.6))
    x = 520 - 420 * q
    P.act(c, K, "swift", x, 760 + 60 * q, 0.9, "smug", 200 + b, who="swift", t=t, flip=True, wet=1.0, rot=0.1)
    if q > 0.6:
        splash(c, 150, 820, t, b)


def _bubble(c, K, dt, l1, l2, col2=P.RED, y=395):
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, 200, K.W, 340); c.fill()  # covers the studio sign
    line(c, [(0, 200), (K.W, 200)], 4, 7); line(c, [(0, 540), (K.W, 540)], 4, 8)
    q = P.back_out((dt - 0.3) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, y); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(2.3, 1); c.arc(0, 0, 95, 0, 7); c.restore(); c.fill()
    K.text(c, l1, 0, -14, 40, INK)
    K.text(c, l2, 0, 52, 54, col2)
    c.restore(); c.new_path()


def ov_qual(c, t, dt, b, K):
    _bubble(c, K, dt, "QUAL PÁSSARO", "MORA NA CACHOEIRA?")


def ov_martim(c, t, dt, b, K):
    _bubble(c, K, dt, "PALPITE 1:", "MARTIM-PESCADOR?", INK)


def ov_beija(c, t, dt, b, K):
    _bubble(c, K, dt, "PALPITE 2:", "BEIJA-FLOR?", INK)


def ov_errou(c, t, dt, b, K):
    _bubble(c, K, dt, "ERROU DE NOVO!", "PISTA 2")


CFG = {
    "sign": "duel", "draw": "swift", "hab": "cloudforest", "animal": "swift", "title": ["QUAL PÁSSARO É ESSE?", "atravessa a cachoeira"],
    "verdict": ["ANDORINHÃO-DAS-CATARATAS", "Foz do Iguaçu"],
    "next": ["ELE MORA ATRÁS DA ÁGUA", "licença, cachoeira!"],
    "overlays": {"qual": ov_qual, "martim": ov_martim, "beija": ov_beija, "errou": ov_errou},
    "cards": [
        {"title": "PISTA 1: TAMANHO", "big": "~18 CM", "small": "uns 50 a 100 gramas (ICMBio; BBC Wildlife)"},
        {"title": "PISTA 2: O NINHO", "big": "MUSGO E BARRO", "small": "no paredão molhado atrás da água (BBC Wildlife)"},
        {"title": "ALTURA DAS QUEDAS", "big": "~80 METROS", "small": "Cataratas do Iguaçu (BBC Wildlife)"},
        {"title": "O PRIMEIRO VOO", "big": "ATRAVÉS DA ÁGUA", "small": "o filhote sai do ninho pela cortina (BBC Wildlife)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "qual"},
        {"k": "hoot", "moods": ["sarcastic", "neutral"], "ov": "martim"},
        {"k": "play", "fn": s_ruler, "card": 0, "card_at": 0.35},
        {"k": "hoot", "moods": ["curious", "neutral"], "ov": "beija"},
        {"k": "play", "fn": s_nest, "card": 1, "card_at": 0.45},
        {"k": "play", "fn": s_behind},
        {"k": "play", "fn": s_height, "card": 2, "card_at": 0.45},
        {"k": "play", "fn": s_through, "card": 3, "card_at": 0.7},
        {"k": "play", "fn": s_reveal},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

"""Direction for qv27-peixe-que-o-tubarao-desiste (Quem Venceria? #27, dom 03/01/2027 12:02). Formato duelo: um tubarão
de recife com fome contra o linguado-de-moisés (Pardachirus marmoratus, até 26 cm, FishBase). Papel do Zeca
"escolhe-o-publico": vira para a câmera e deixa quem assiste chutar (tamanho, pele ou outra coisa). Curiosidade: "Por que
um tubarão com fome desiste desse peixe?", respondida só no fim: o líquido leitoso e amargo da base das nadadeiras
(FishBase), com pardaxina, que irrita as brânquias (Tachibana e Gruber, Toxicon 1988); Eugenie Clark viu os tubarões pararem
e sacudirem a cabeça (Smithsonian Ocean; Clark e George 1979). Abre com SUSTO (qv26 abriu com som + ameaça): o tubarão
parte para cima do peixe chato na areia, com a pergunta grande. Nada gráfico: a boca para antes de fechar e ninguém se
machuca. Final: arma secreta + loop do "petisco deitado na areia". Sem onça, sem lanche, sem pré-histórico."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

SEA = (0.1, 0.32, 0.5)
SX, SY = 430, 1110  # the sole on the sand


def question(c, K, y=300):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "POR QUE O TUBARÃO", K.W / 2, y + 80, 56, SEA)
    K.text(c, "DESISTE DESSE", K.W / 2, y + 150, 56, SEA)
    K.text(c, "PEIXE?", K.W / 2, y + 218, 62, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (susto): the reef shark rushes in from the left, jaws opening, at the flat fish on the sand."""
    q = P.ease(min(1.0, dt / 1.4))
    P.act(c, K, "sole", SX, SY, 0.8, "scared" if q > 0.5 else "calm", 300 + b, t=t)
    P.act(c, K, "reefshark", 90 + 130 * q, 1000 + 60 * q, 0.7, "angry", 200 + b, who="tubarao", t=t, rot=0.12 * (1 - q), gape=0.5 + 0.4 * q)
    question(c, K)


def s_size(c, t, u, dt, b, K):
    """The sole alone on the sand next to a 26 cm ruler (the size card)."""
    shape(c, [(120, 1160), (620, 1160), (620, 1190), (120, 1190)], (0.98, 0.85, 0.25), 2.6, 840 + b)
    for k in range(14):
        x = 120 + k * 500 / 13
        line(c, [(x, 1160), (x, 1172 if k % 2 else 1182)], 3, 841 + b + k)
    K.text(c, "26 cm", 370, 1240, 40, P.RED)
    P.act(c, K, "sole", 370, 1150, 0.92, "calm", 300 + b, t=t)


def s_eyes(c, t, u, dt, b, K):
    """Close-up: the sole talks; an arrow points at its two eyes on the same side."""
    P.act(c, K, "sole", 330, 1130, 1.3, "smug", 300 + b, who="linguado", t=t)
    if dt > 0.4:
        line(c, [(600, 760), (560, 920)], 7, 850 + b, P.RED)
        shape(c, [(540, 905), (580, 905), (558, 950)], P.RED, 2, 851 + b)
        P.boom(c, K, "2 OLHOS, 1 LADO!", 450, 720, 50, -0.05, P.RED)


def s_bite(c, t, u, dt, b, K):
    """The shark lunges, jaws wide open over the sole (NHAAAC!) and freezes just before closing."""
    q = P.ease(min(1.0, dt / 0.6))
    P.act(c, K, "sole", SX, SY, 0.8, "smug", 300 + b, t=t)
    P.act(c, K, "reefshark", 20 + 160 * q, 1060 + 110 * q, 0.7, "angry", 200 + b, who="tubarao", t=t, rot=0.2 * q, gape=0.4 + 0.6 * q, sq=0.05 * math.sin(dt * 20) * (1 - q))
    if dt > 0.5:
        P.boom(c, K, "NHAAAC!", 380, 640, 82, -0.08, P.RED)


def s_gag(c, t, u, dt, b, K):
    """The milky cloud reaches the shark: it stops, shakes its head side to side and backs off (ECA!)."""
    oz = min(1.0, dt / 0.6)
    P.act(c, K, "sole", SX, SY, 0.8, "smug", 300 + b, t=t, ooze=oz)
    sh = 0.22 * math.sin(dt * 16)
    P.act(c, K, "reefshark", 170 - 140 * P.ease(min(1.0, dt / 1.5)), 1120 - 140 * P.ease(min(1.0, dt / 1.5)), 0.7, "scared", 200 + b, who="tubarao", t=t, rot=sh)
    P.boom(c, K, "ECA!", 520, 640, 96, 0.08 * math.sin(dt * 10), (0.35, 0.62, 0.2))


def s_clark(c, t, u, dt, b, K):
    """Wide: the shark keeps shaking its head as it swims away; the sole stays still on the sand (Clark card)."""
    P.act(c, K, "sole", SX, SY, 0.75, "calm", 300 + b, t=t, ooze=0.5)
    P.act(c, K, "reefshark", 260 - 300 * P.ease(u), 820, 0.5, "scared", 200 + b, t=t, rot=0.25 * math.sin(t * 12), flip=True)


def s_ooze(c, t, u, dt, b, K):
    """Close on the sole: white clouds pour out of the fin bases; gill icons with red sparks on the side (answer card)."""
    P.act(c, K, "sole", 360, 1150, 1.1, "smug", 300 + b, t=t, ooze=0.5 + 0.5 * P.ease(min(1.0, dt / 1.0)))


def s_end(c, t, u, dt, b, K):
    """Loop: the sole alone on the sand, smug; far behind, the shark swims off shaking its head."""
    P.act(c, K, "reefshark", 520 - 200 * P.ease(u), 700, 0.3, "scared", 200 + b, t=t, rot=0.2 * math.sin(t * 12), flip=True)
    P.act(c, K, "sole", SX, SY, 0.8, "smug", 300 + b, who="linguado", t=t)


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


def ov_chute(c, t, dt, b, K):
    _bubble(c, K, dt, "TAMANHO? PELE?", "OUTRA COISA?")


def ov_arma(c, t, dt, b, K):
    _bubble(c, K, dt, "O PEIXINHO TEM UMA", "ARMA SECRETA?")


def ov_acertou(c, t, dt, b, K):
    _bubble(c, K, dt, "OUTRA COISA =", "UM GOSTO AMARGO!")


CFG = {
    "sign": "duel", "draw": "sole", "hab": "seafloor", "animal": "linguado", "title": ["POR QUE O TUBARÃO DESISTE?", "um peixe de 26 cm"],
    "verdict": ["LÍQUIDO LEITOSO E AMARGO", "irrita as brânquias do tubarão"],
    "next": ["PETISCO? NÃO.", "esse ninguém termina"],
    "overlays": {"chute": ov_chute, "arma": ov_arma, "acertou": ov_acertou},
    "cards": [
        {"title": "LINGUADO-DE-MOISÉS", "big": "NO MÁXIMO 26 CM", "small": "Pardachirus marmoratus (FishBase)"},
        {"title": "EUGENIE CLARK VIU:", "big": "O TUBARÃO PARA", "small": "e sacode a cabeça (Smithsonian Ocean; Clark e George 1979)"},
        {"title": "DA BASE DAS NADADEIRAS", "big": "LÍQUIDO AMARGO", "small": "pardaxina irrita as brânquias (FishBase; Tachibana e Gruber 1988)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 4},
        {"k": "hoot", "moods": ["curious", "neutral"]},
        {"k": "zipx", "moods": ["neutral", "happy"], "ov": "chute"},
        {"k": "play", "fn": s_size, "card": 0, "card_at": 0.4},
        {"k": "play", "fn": s_eyes},
        {"k": "play", "fn": s_bite, "shake": 6},
        {"k": "play", "fn": s_gag, "shake": 4},
        {"k": "play", "fn": s_clark, "card": 1, "card_at": 0.3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "arma"},
        {"k": "play", "fn": s_ooze, "card": 2, "card_at": 0.35},
        {"k": "zip", "moods": ["happy", "excited"], "ov": "acertou"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

"""Direction for qv28-onca-parda-quarenta-nomes (Quem Venceria? #28, dom 03/01/2027 18:02). Formato curiosidade de um
bicho só (qv27 foi duelo): a onça-parda / suçuarana / puma (Puma concolor), tema "Em alta" de 30/12. Papel do Zeca
"erra-o-corujao": o Corujão jura que puma e suçuarana são bichos diferentes e o Zeca corrige. Curiosidade: "Por que um
bicho só tem uns quarenta nomes?", respondida só no fim: vive do Canadá até a Argentina, a maior área de um mamífero
terrestre das Américas tirando o ser humano (San Diego Zoo), e cada povo deu um nome (Guinness World Records). Fatos: mais
de 40 nomes só em inglês (Guinness); não ruge, ronrona (San Diego Zoo); pula ~5,5 m do chão até a árvore (San Diego Zoo).
Abre com FATO ESTRANHO em ação (qv27 abriu com susto): a onça-parda salta para o galho com os nomes voando em volta e a
pergunta grande. Gag nova: o Corujão espera um rugido e ela ronrona. Final: o mapa + loop dos nomes. Sem lanche, sem fala
ao público, sem pré-histórico."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN = (0.12, 0.36, 0.2)
NAMES = ["PUMA", "SUÇUARANA", "LEÃO-BAIO", "ONÇA-PARDA", "COUGAR", "MOUNTAIN LION", "PANTHER", "ONÇA-VERMELHA"]


def branch(c, b, y=760):
    line(c, smooth([(-20, y + 30), (260, y), (560, y - 20), (760, y - 60)], 4, False), 34, 900 + b, (0.4, 0.3, 0.2))
    for k in range(5):
        shape(c, ell(80 + k * 150, y - 40 - 20 * (k % 2), 60, 26, 14), (0.3, 0.55, 0.28), 2, 905 + b + k)


def names_around(c, K, t, dt, n=8, cx=360, cy=900, r=290, all_at_once=False):
    for k in range(n if all_at_once else min(n, int(dt * 5) + 1)):
        a = k * 2 * math.pi / 8 + 0.3 * math.sin(t * 0.8)
        x, y = cx + r * math.cos(a), cy + r * 0.62 * math.sin(a)
        s = NAMES[k]
        hw = 11 * len(s) + 10
        x = min(K.W - hw - 8, max(hw + 8, x))  # keep every tag whole inside the 720-px frame
        c.set_source_rgba(0.98, 0.95, 0.85, 0.92); c.rectangle(x - hw, y - 28, 2 * hw, 42); c.fill()
        K.text(c, s, x, y + 6, 28, P.RED if k < 4 else INK)


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "POR QUE UM BICHO SÓ", K.W / 2, y + 80, 54, GREEN)
    K.text(c, "TEM UNS 40", K.W / 2, y + 150, 60, GREEN)
    K.text(c, "NOMES?", K.W / 2, y + 220, 64, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (fato estranho em ação): the onça-parda leaps from the ground onto a branch while the names fly around it."""
    branch(c, b)
    q = P.ease(min(1.0, dt / 0.9))
    hop = math.sin(min(1.0, dt / 0.9) * math.pi) * 120
    P.act(c, K, "puma", 300 + 60 * q, 1180 - 440 * q - hop, 0.6, "proud", 200 + b, who="puma", t=t, leap=dt < 0.9, sq=0.15 if 0.9 < dt < 1.05 else 0.0)
    names_around(c, K, t, dt, cy=1000, r=280, all_at_once=True)
    question(c, K)


def s_guinness(c, t, u, dt, b, K):
    """The onça-parda sits proudly in the forest while name tags pop around it (Guinness card)."""
    P.act(c, K, "puma", 330, 1180, 0.62, "smug", 200 + b, t=t)
    names_around(c, K, t, dt, cy=880, r=300)


def s_purr(c, t, u, dt, b, K):
    """Close: it puffs up for a roar... and only a purr comes out: little 'prrr' hearts float up."""
    P.act(c, K, "puma", 300, 1170, 0.85, "calm" if dt > 1.0 else "proud", 200 + b, who="puma", t=t, sq=-0.05 * math.sin(min(1.0, dt) * math.pi))
    if dt < 0.6:
        P.boom(c, K, "RRRR...", 460, 640, 76, -0.06, P.RED)
    else:
        for k in range(4):
            y = 760 - ((dt - 0.6) * 90 + k * 60) % 240
            P.boom(c, K, "prrr", 470 + 40 * math.sin(k + t * 2), y, 40, 0.1, (0.75, 0.4, 0.55))


def s_jump(c, t, u, dt, b, K):
    """The leap: from the ground up to a high branch, with a 5,5 m marker (jump card)."""
    branch(c, b, y=560)
    shape(c, [(650, 1180), (678, 1180), (678, 560), (650, 560)], (0.98, 0.85, 0.25), 2.6, 840 + b)
    P.boom(c, K, "5,5 m", 600, 470, 50, 0.0, P.RED)
    k = min(1.0, max(0.0, (dt - 0.3) / 0.8))
    q = P.ease(k)
    hop = math.sin(k * math.pi) * 150
    P.act(c, K, "puma", 220 + 140 * q, 1180 - 620 * q - hop, 0.42, "proud", 200 + b, t=t, leap=0 < k < 1, sq=0.15 if 1.1 < dt < 1.25 else 0.0, rot=-0.35 * math.sin(k * math.pi))


AMERICAS = [(250, 260), (330, 230), (430, 250), (470, 300), (440, 360), (400, 420), (380, 480), (340, 520), (360, 560), (420, 600),
            (500, 640), (520, 720), (480, 800), (440, 880), (400, 960), (370, 1040), (350, 1120), (330, 1160), (310, 1110), (300, 1000),
            (290, 880), (270, 760), (260, 660), (300, 600), (270, 560), (220, 500), (180, 420), (160, 330)]


def s_map(c, t, u, dt, b, K):
    """A hand-drawn map of the Americas: the orange range spreads from Canada down to Argentina; name tags pop along it."""
    c.set_source_rgb(0.55, 0.78, 0.92); c.paint()
    shape(c, smooth(AMERICAS, 3), (0.62, 0.78, 0.45), 4, 950 + b)
    q = P.ease(min(1.0, dt / 2.0))
    c.save(); c.new_path(); c.rectangle(0, 0, K.W, 240 + 940 * q); c.clip()
    shape(c, smooth(AMERICAS, 3), (0.95, 0.6, 0.25), 2, 951 + b)
    c.restore(); c.new_path()
    for (lab, x, y) in (("CANADÁ", 330, 300), ("BRASIL", 430, 760), ("ARGENTINA", 340, 1060)):
        c.set_source_rgba(0.98, 0.95, 0.85, 0.9); c.rectangle(x - 16 * len(lab), y - 28, 32 * len(lab), 40); c.fill()
        K.text(c, lab, x, y + 4, 34, INK)
    for k, (s, x, y) in enumerate((("cougar", 560, 330), ("mountain lion", 150, 450), ("puma", 590, 560), ("suçuarana", 600, 760), ("leão-baio", 180, 900), ("onça-parda", 560, 1000))):
        if dt > 0.5 + 0.35 * k:
            P.boom(c, K, s, x, y, 34, 0.0, P.RED)
    P.act(c, K, "puma", 520, 1250, 0.25, "smug", 200 + b, t=t)


def s_end(c, t, u, dt, b, K):
    """Loop: back on the branch, smug, the names flying around again."""
    branch(c, b)
    P.act(c, K, "puma", 360, 740, 0.55, "smug", 200 + b, who="puma", t=t)
    names_around(c, K, t, dt, cy=980, r=280)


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


def ov_quarenta(c, t, dt, b, K):
    _bubble(c, K, dt, "UM BICHO SÓ,", "UNS 40 NOMES?")


def ov_dois(c, t, dt, b, K):
    _bubble(c, K, dt, "PUMA ≠ SUÇUARANA?", "2 BICHOS?", INK)


def ov_mesmo(c, t, dt, b, K):
    _bubble(c, K, dt, "É TUDO A MESMA:", "ONÇA-PARDA!")


def ov_ruge(c, t, dt, b, K):
    _bubble(c, K, dt, "E O RUGIDO?", "RUGE?")


def ov_tantos(c, t, dt, b, K):
    _bubble(c, K, dt, "E OS NOMES?", "POR QUE TANTOS?")


def ov_povo(c, t, dt, b, K):
    _bubble(c, K, dt, "CADA POVO,", "UM NOME!")


CFG = {
    "sign": "duel", "draw": "puma", "hab": "cloudforest", "animal": "puma", "title": ["UM BICHO, UNS 40 NOMES", "por quê?"],
    "verdict": ["DO CANADÁ À ARGENTINA", "cada povo deu um nome"],
    "next": ["PUMA, SUÇUARANA, LEÃO-BAIO", "pode chamar como quiser"],
    "overlays": {"quarenta": ov_quarenta, "dois": ov_dois, "mesmo": ov_mesmo, "ruge": ov_ruge, "tantos": ov_tantos, "povo": ov_povo},
    "cards": [
        {"title": "MAMÍFERO COM MAIS NOMES", "big": "+40 SÓ EM INGLÊS", "small": "onça-parda / puma (Guinness World Records)"},
        {"title": "NÃO RUGE:", "big": "RONRONA", "small": "como os gatos pequenos (San Diego Zoo Wildlife Alliance)"},
        {"title": "DO CHÃO ATÉ A ÁRVORE", "big": "~5,5 METROS", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "TIRANDO O SER HUMANO", "big": "MAIOR ÁREA DAS AMÉRICAS", "small": "do Canadá à Argentina (San Diego Zoo; Guinness)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "quarenta"},
        {"k": "hoot", "moods": ["sarcastic", "neutral"], "ov": "dois"},
        {"k": "play", "fn": s_guinness, "card": 0, "card_at": 0.3},
        {"k": "hoot", "moods": ["nervous", "neutral"], "ov": "ruge"},
        {"k": "play", "fn": s_purr},
        {"k": "play", "fn": s_guinness, "card": 1, "card_at": 0.2},
        {"k": "play", "fn": s_jump, "card": 2, "card_at": 0.55},
        {"k": "zipx", "moods": ["neutral", "happy"], "ov": "tantos"},
        {"k": "play", "fn": s_map, "card": 3, "card_at": 0.62},
        {"k": "zip", "moods": ["happy", "excited"], "ov": "povo"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

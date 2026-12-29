"""Direction for qv23-gorila-forte-sem-academia (Quem Venceria? #23, sex 01/01/2027 12:02). Formato "curiosidade de um
bicho só" (recomendacoes.md QV, Aplicar já item 3 de 28/12: "Por que o gorila é forte sem academia?"; Revisor 29/12 item 4:
nada de "qual é o bicho?" nem "aposta-perde" em 01/01). Papel do Zeca "erra-o-corujao": o Corujão começa a dizer que folha
quase não tem proteína e o Zeca o corrige com o número (Rothman et al., Biology Letters 2011). Curiosidade: "Por que o
gorila é forte sem academia?", respondida só no fim (a fábrica na barriga: fibra fermentada pode dar mais da metade da
energia, Popovich et al., J. Nutrition 1997). Abre com PROVOCAÇÃO EM AÇÃO: o gorila bate no peito ("BUM BUM") com a pergunta
grande (qv22 abriu com som de mastigar). Sem lanche, sem aposta, sem fala ao público. Final: o gorila repete o "Academia?"
da 1ª fala (loop) batendo no peito, com a placa FÁBRICA na barriga. Desenho do gorila já existia (qv07)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import line, shape, smooth, ell  # noqa: E402

GREEN = (0.2, 0.45, 0.2)
LEAF, LEAF2 = (0.3, 0.62, 0.28), (0.5, 0.78, 0.35)


def ground(c, K):
    shape(c, [(0, 1180), (K.W, 1160), (K.W, K.H), (0, K.H)], (0.3, 0.24, 0.16), 3, 5)


def branch(c, x, y, ang, s, b, young=False):
    """A leafy stem held in the gorilla's hand (young = light green fresh leaves)."""
    ex, ey = x + 150 * s * math.cos(ang), y + 150 * s * math.sin(ang)
    line(c, [(x, y), (ex, ey)], 7 * s, 300 + b, (0.4, 0.3, 0.18))
    for k in range(5):
        u = 0.25 + 0.17 * k
        px, py = x + (ex - x) * u, y + (ey - y) * u
        for side in (-1, 1):
            a = ang + side * 1.0
            shape(c, smooth([(px, py), (px + 30 * s * math.cos(a - 0.3), py + 30 * s * math.sin(a - 0.3)), (px + 55 * s * math.cos(a), py + 55 * s * math.sin(a)),
                             (px + 30 * s * math.cos(a + 0.3), py + 30 * s * math.sin(a + 0.3))], 4), LEAF2 if young else LEAF, 2, 310 + b + k * 2 + side)


def gor(c, K, x, y, s, e, b, t, **kw):
    P.act(c, K, "gorilla", x, y, s, e, 140 + b, who="gorilla", t=t, **kw)


def question(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 250, K.W, 200); c.fill()
    K.text(c, "POR QUE O GORILA É FORTE", K.W / 2, 330, 44, GREEN)
    K.text(c, "SEM ACADEMIA?", K.W / 2, 418, 66, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the silverback, front view in the forest, drums his chest at the camera (BUM BUM); the question on top."""
    ground(c, K)
    k = (t * 6) % 1 < 0.5
    gor(c, K, 360, 1260, 0.78, "smug", b, t, beat=True)
    P.boom(c, K, "BUM!", 130 if k else 590, 700, 72, -0.1 if k else 0.1, P.RED)
    question(c, K)


def s_eat(c, t, u, dt, b, K):
    """He sits and munches a leafy stem, leaves disappearing one by one (the 220 kg card on top)."""
    ground(c, K)
    gor(c, K, 360, 1260, 0.78, "proud", b, t)
    ch = math.sin(t * 14)
    branch(c, 440, 830 + 6 * ch, -2.3, 1.0, b)
    P.boom(c, K, "nhac", 580, 720, 46, 0.1, GREEN)


def s_zip_gym(c, t, u, dt, b, K):
    """Zeca, in the forest, lifts a tiny dumbbell up and down, sure the gorilla trains in secret."""
    ground(c, K)
    gor(c, K, 520, 1250, 0.4, "proud", b, t)
    yy = 640 + 40 * math.sin(t * 7)
    P.act(c, K, "gecko", 230, 1180, 1.05, "excited", 20 + b, who="zip")
    line(c, [(150, yy), (310, yy)], 10, 400 + b, (0.3, 0.3, 0.32))
    for xx in (150, 310):
        shape(c, ell(xx, yy, 24, 34, 12), (0.25, 0.25, 0.28), 3, 401 + b + xx)
    P.boom(c, K, "UF!", 400, 560, 56, 0.1, P.RED)


def s_correct(c, t, u, dt, b, K):
    """Zeca points at the gorilla, who picks FRESH light-green leaves (the protein card on top)."""
    ground(c, K)
    gor(c, K, 430, 1250, 0.55, "proud", b, t)
    branch(c, 520, 930, -2.1, 0.85, b, young=True)
    P.act(c, K, "gecko", 130, 1180, 0.8, "shout", 20 + b, who="zip", rot=-0.08)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(380, 705, 290, 72); c.fill()
    K.text(c, "FOLHA NOVA", 525, 756, 42, GREEN)


def s_pile(c, t, u, dt, b, K):
    """The gorilla sits behind a growing PILE of leaves and eats from it (the 20 kg a day card)."""
    ground(c, K)
    gor(c, K, 360, 1180, 0.6, "smug", b, t)
    h = 60 + 120 * P.ease(min(1.0, u * 2))
    for k in range(18):
        lx = 200 + (k * 53) % 330
        ly = 1250 - (k % 4) * h / 4 - 20
        shape(c, smooth([(lx - 40, ly), (lx, ly - 25), (lx + 45, ly - 4), (lx, ly + 22)], 4), LEAF if k % 2 else LEAF2, 2, 500 + b + k)
    P.boom(c, K, "POR DIA!", 520, 1080, 56, -0.08, P.RED)


def s_belly(c, t, u, dt, b, K):
    """X-ray circle over the gorilla's belly: leaves fall in, little bacteria dots chew them, flames of energy come out."""
    ground(c, K)
    gor(c, K, 360, 1260, 0.78, "proud", b, t)
    cx, cy, r = 360, 1090, 180 * P.back_out(min(1.0, u * 3))
    if r > 10:
        c.new_path(); c.arc(cx, cy, r, 0, 7); c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.fill_preserve(); c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(5); c.stroke()
        c.save(); c.new_path(); c.arc(cx, cy, r - 4, 0, 7); c.clip()
        for k in range(5):  # leaves sinking into the gut
            ly = cy - 150 + ((t * 80 + k * 60) % 220)
            shape(c, smooth([(cx - 90 + k * 40 - 20, ly), (cx - 90 + k * 40, ly - 12), (cx - 90 + k * 40 + 22, ly), (cx - 90 + k * 40, ly + 12)], 4), LEAF, 2, 600 + b + k)
        for k in range(16):  # bacteria
            a = k * 0.9 + t * 1.5
            bx, by = cx + 110 * math.cos(a) * ((k % 3 + 1) / 3), cy + 60 + 60 * math.sin(a * 1.3) * ((k % 2 + 1) / 2)
            shape(c, ell(bx, by, 14, 8, 10, a), (0.62, 0.36, 0.7), 1.5, 620 + b + k)
        for k in range(3):  # energy flames out
            fx = cx - 60 + k * 60
            fh = 40 + 20 * math.sin(t * 9 + k)
            shape(c, smooth([(fx - 18, cy + 20), (fx, cy + 20 - fh), (fx + 18, cy + 20)], 3), (1, 0.6, 0.15), 2, 640 + b + k)
        c.restore(); c.new_path()


def s_zip_leaf(c, t, u, dt, b, K):
    """Zeca chews a leaf, flexes a skinny arm: nothing happens (sweat, sad)."""
    ground(c, K)
    P.act(c, K, "gecko", 360, 1180, 1.15, "nervous", 20 + b, who="zip")
    for k in range(3):
        shape(c, smooth([(470 + k * 50, 660), (500 + k * 50, 625), (540 + k * 50, 655), (505 + k * 50, 690)], 4), LEAF, 2, 700 + b + k)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 470, K.W, 90); c.fill()
    K.text(c, "3 FOLHAS = 0 MÚSCULO", K.W / 2, 532, 48, P.RED)


def s_end(c, t, u, dt, b, K):
    """Loop: the chest beat again, with a sign FÁBRICA hanging on his belly."""
    ground(c, K)
    gor(c, K, 360, 1260, 0.78, "smug", b, t, beat=True)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(230, 1080, 260, 70); c.fill()
    K.text(c, "FÁBRICA", 360, 1130, 46, P.RED)
    k = (t * 6) % 1 < 0.5
    P.boom(c, K, "BUM!", 130 if k else 590, 700, 72, -0.1 if k else 0.1, P.RED)


CFG = {
    "sign": "duel", "draw": "gorilla", "hab": "rainforest", "animal": "gorilla", "title": ["POR QUE O GORILA É FORTE?", "sem academia"],
    "verdict": ["A FÁBRICA NA BARRIGA", "fibra que vira energia"],
    "next": ["FÁBRICA DE FOLHA", "aberta 24 horas"],
    "overlays": {},
    "cards": [
        {"title": "GORILA MACHO ADULTO", "big": "ATÉ ~227 KG", "small": "média ~136 kg (Zoo Nacional Smithsonian)"},
        {"title": "NA ÉPOCA DAS FOLHAS", "big": "~30% DA ENERGIA", "small": "vem da proteína (Rothman et al., Biology Letters, 2011)"},
        {"title": "UM MACHO COME POR DIA", "big": "~20 KG", "small": "45 libras de comida (Zoo Nacional Smithsonian)"},
        {"title": "ENERGIA DA FIBRA FERMENTADA", "big": "ATÉ ~57%", "small": "estimativa (Popovich et al., J. Nutrition, 1997)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_eat, "card": 0, "card_at": 0.45},
        {"k": "play", "fn": s_zip_gym},
        {"k": "hoot", "moods": ["sarcastic", "excited"]},
        {"k": "play", "fn": s_correct, "card": 1, "card_at": 0.45, "shake": 6},
        {"k": "hoot", "moods": ["dramatic", "excited"]},
        {"k": "play", "fn": s_pile, "card": 2, "card_at": 0.5},
        {"k": "play", "fn": s_belly, "card": 3, "card_at": 0.55},
        {"k": "play", "fn": s_zip_leaf},
        {"k": "hoot", "moods": ["sarcastic", "nervous"]},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 7, ())

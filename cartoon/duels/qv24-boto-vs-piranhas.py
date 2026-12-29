"""Direction for qv24-boto-vs-piranhas (Quem Venceria? #24, sex 01/01/2027 18:02). Formato "duelo" (boto-cor-de-rosa x
cardume de piranhas, dois bichos brasileiros de rio; qv23 foi curiosidade de um bicho só). Papel do Zeca "sem-aposta": ele
chuta que o bando é para atacar e depois descobre o contrário, sem aposta (Revisor 29/12 item 4: nada de "aposta-perde"
nos 3 seguintes ao qv22). Curiosidade: "Por que a piranha anda sempre em bando?", respondida só no fim: o bando é escudo,
não equipe de caça (Queiroz e Magurran, Biology Letters 2005: grupo menor = respiração mais acelerada, sinal de estresse;
piranhas têm predadores como botos, peixes maiores e aves). Fatos: piranha-preta morde com mais de 30 vezes o próprio peso
(Grubich et al., Scientific Reports 2012); boto até ~2,4 m e ~200 kg, pescoço que dobra até 90° (National Geographic);
come pelo menos 43 espécies de peixe, piranhas entre as preferidas (Animal Diversity Web). Abre com SUSTO: o cardume se
fecha em bola quando o bico cor-de-rosa aparece ("BOTO! Todo mundo JUNTO"), qv23 abriu com provocação. Nada gráfico:
ninguém é comido na tela. Final: reviravolta (a fera é a presa) + loop "Todo mundo MAIS junto". Desenhos novos: piranha e
boto em design_duel.py (sheet18). Sem lanche, sem aposta, sem fala ao público."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import line, shape, smooth, ell  # noqa: E402

PINK = (0.85, 0.35, 0.5)


def school(c, K, cx, cy, r, b, t, n=11, e="nervous", spin=1.0, kind="vermelha", s=0.42, who=None):
    """A ball of piranhas circling (cx, cy) with radius r; the first fish is the speaker."""
    for k in range(n):
        a = k * 2 * math.pi / n + t * 1.6 * spin
        rr = r * (0.55 + 0.45 * ((k * 7) % 5) / 4)
        x, y = cx + rr * math.cos(a), cy + rr * 0.6 * math.sin(a)
        flip = math.sin(a) * spin < 0
        P.act(c, K, "piranha", x, y + 60 * s, s, e, 300 + b + k, who=(who if k == 0 else None), flip=flip, t=t, kind=kind)


def boto(c, K, x, y, s, e, b, t, flip=False, **kw):
    P.act(c, K, "boto", x, y, s, e, 200 + b, who="boto", t=t, flip=flip, **kw)


def question(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 250, K.W, 200); c.fill()
    K.text(c, "POR QUE A PIRANHA", K.W / 2, 330, 52, (0.2, 0.3, 0.45))
    K.text(c, "ANDA EM BANDO?", K.W / 2, 418, 66, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: a loose shoal; the pink beak slides in from the left and the fish snap into a tight ball (AGORA!)."""
    q = P.ease(min(1.0, dt / 1.2))
    school(c, K, 450, 880, 230 - 120 * q, b, t, spin=1 + 2 * q, who="piranha", e="scared" if q > 0.5 else "calm", s=0.5)
    boto(c, K, -40 + 140 * q, 1070, 0.62, "smug", b, t)
    if q > 0.6:
        P.boom(c, K, "JUNTO!", 470, 1180, 72, -0.06, P.RED)
    question(c, K)


def s_ball(c, t, u, dt, b, K):
    """Close: the ball of piranhas turning, teeth glinting (Corujão asks the question)."""
    school(c, K, 360, 880, 170, b, t, n=13, e="nervous", spin=1.5, s=0.55)


def s_bite(c, t, u, dt, b, K):
    """A big black piranha snaps a hard seed in half: CREC (the 30x bite card)."""
    q = (t * 2.2) % 1
    P.act(c, K, "piranha", 330, 1150, 1.3, "angry", 400 + b, t=t, kind="preta")
    if q < 0.5:
        shape(c, ell(600 - 40 * q, 1080, 34, 26, 12), (0.55, 0.38, 0.2), 3, 410 + b)
    else:
        shape(c, ell(620, 1050 - 60 * q, 18, 24, 10), (0.55, 0.38, 0.2), 3, 411 + b)
        shape(c, ell(640, 1110 + 40 * q, 18, 24, 10), (0.55, 0.38, 0.2), 3, 412 + b)
        P.boom(c, K, "CREC!", 560, 960, 70, 0.08, P.RED)


def s_neck(c, t, u, dt, b, K):
    """The boto glides between flooded tree roots and BENDS its neck down to peek behind one (the size card)."""
    for k in range(4):  # roots / trunks of the flooded forest
        x = 80 + k * 190
        shape(c, [(x - 22, 0), (x + 22, 0), (x + 30, 1140), (x - 30, 1140)], (0.35, 0.27, 0.18), 3, 500 + b + k)
    bend = 0.9 * P.ease(min(1.0, max(0.0, u * 2 - 0.3)))
    boto(c, K, 260, 1000, 0.95, "smug", b, t, bend=bend)


def s_toward(c, t, u, dt, b, K):
    """Wide: the boto swims straight at the ball of piranhas, which shrinks and sweats (the diet card)."""
    q = P.ease(u)
    school(c, K, 540, 860, 130 - 30 * q, b, t, n=11, e="scared", spin=2.2, s=0.45)
    boto(c, K, 60 + 140 * q, 1080, 0.62, "happy", b, t)


def s_compare(c, t, u, dt, b, K):
    """Split: two lonely piranhas panting fast (bubbles race) vs a big calm shoal breathing slowly (the study card)."""
    c.set_source_rgba(0.98, 0.95, 0.85, 0.9); c.rectangle(358, 620, 6, 600); c.fill()
    for k, (x, y) in enumerate(((150, 1000), (200, 1150))):
        P.act(c, K, "piranha", x, y, 0.55, "scared", 600 + b + k, t=t * 2)
        for j in range(4):  # fast bubbles
            by = y - 150 - ((t * 260 + j * 40) % 160)
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(3); c.arc(x + 110, by, 7, 0, 7); c.stroke()
    school(c, K, 545, 1000, 110, b, t * 0.4, n=9, e="calm", spin=0.5, s=0.32)
    K.text(c, "2", 180, 700, 70, P.RED)
    K.text(c, "8", 545, 700, 70, (0.2, 0.45, 0.3))


def s_end(c, t, u, dt, b, K):
    """Loop: the ball squeezes even tighter as the boto circles round it, smiling (MAIS JUNTO!)."""
    a = t * 1.2
    school(c, K, 360, 900, 80, b, t, n=12, e="scared", spin=3.0, who="piranha", s=0.42)
    boto(c, K, 330 + 200 * math.cos(a), 1090, 0.55, "smug", b, t, flip=math.sin(a) > 0)
    P.boom(c, K, "MAIS JUNTO!", 360, 640, 64, -0.05, P.RED)


CFG = {
    "sign": "duel", "draw": "piranha", "hab": "riverbed", "animal": "piranha", "title": ["POR QUE A PIRANHA", "anda em bando?"],
    "verdict": ["O BANDO É ESCUDO", "a piranha é que tem medo"],
    "next": ["TODO MUNDO JUNTO", "o boto vem aí"],
    "overlays": {},
    "cards": [
        {"title": "PIRANHA-PRETA", "big": "MORDE COM +30x O PESO", "small": "Grubich et al., Scientific Reports, 2012"},
        {"title": "BOTO-COR-DE-ROSA", "big": "ATÉ ~2,4 M E ~200 KG", "small": "o pescoço dobra até 90° (National Geographic)"},
        {"title": "O BOTO COME", "big": "43+ ESPÉCIES DE PEIXE", "small": "piranhas entre as preferidas (Animal Diversity Web)"},
        {"title": "GRUPO MENOR", "big": "RESPIRAÇÃO MAIS RÁPIDA", "small": "sinal de estresse (Queiroz e Magurran, Biology Letters, 2005)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_ball},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "fn": s_bite, "card": 0, "card_at": 0.45},
        {"k": "play", "fn": s_neck, "card": 1, "card_at": 0.55},
        {"k": "zip", "moods": ["neutral", "nervous"]},
        {"k": "play", "fn": s_toward, "card": 2, "card_at": 0.45},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "fn": s_compare, "card": 3, "card_at": 0.5},
        {"k": "zip", "moods": ["sarcastic", "happy"]},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

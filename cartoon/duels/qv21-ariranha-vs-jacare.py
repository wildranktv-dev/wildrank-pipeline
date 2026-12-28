"""Direction for qv21-ariranha-vs-jacare (Quem Venceria? #21, 31/12/2026 12:02). Formato DUELO, papel do Zeca
"aposta-ganha": ele aposta nas ariranhas logo no começo e acerta; o Corujão duvida (30 kg contra um jacaré) e é quem se
surpreende (regra SEM FÓRMULA, dono 25/12/2026 23:36). Curiosidade: "Uma ariranha de 30 kg contra um jacaré: quem leva a
melhor?", respondida só na penúltima fala. Abre com AMEAÇA + SOM (qv20 abriu com provocação): a ariranha de pé na margem
grita "HAH! HAH!" para o jacaré no rio, com a pergunta grande na tela (Insights 27/12: 1ª fala = bicho fazendo algo, nunca
se apresentando). Fatos: ariranha até ~34 kg, grupos de 3 a 9, 22 sons diferentes nos adultos, o "hah" é alerta
(Mumm & Knörnschild, PLOS ONE 2014, via Science News); jacaré-do-pantanal macho com corpo de ~1,3 m sem contar a cauda
(Embrapa Pantanal, 2022); ariranhas filmadas caçando jacarés JOVENS no Pantanal na seca de 2009 (Studies on Neotropical
Fauna and Environment, 2012). Nada gráfico: a caçada não aparece, só o cartão com o registro; o jacaré só recua nadando.
Veredito honesto: em grupo, contra jacaré jovem; adulto grande = sem registro (cartão/descrição). Final: a ariranha
repete o "HAH!" virada para a câmera (loop). Sem onça, sem lanche, sem fala ao público."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import shape, ell  # noqa: E402

WATER = (0.24, 0.48, 0.5)
BROWN = (0.36, 0.24, 0.16)


def front(c, K, t, b, y0=930):
    """Front water band over swimming animals (they sink behind it)."""
    pts = [(x, y0 + 7 * math.sin(x / 45 + t * 3)) for x in range(-20, K.W + 60, 24)]
    shape(c, pts + [(K.W + 40, 1010), (-20, 1010)], WATER, 2.5, 80 + b)


def bank(c, K, b):
    """Sand bank in front (the otters stand on it)."""
    shape(c, [(-20, 1010), (200, 990), (480, 1005), (K.W + 20, 995), (K.W + 20, K.H + 10), (-20, K.H + 10)], (0.86, 0.76, 0.52), 3, 90 + b)


def waves(c, x, y, t, n=3, col=(1, 0.95, 0.6)):
    """Sound rings out of the otter's mouth (the alarm call)."""
    for k in range(n):
        r = 30 + ((t * 160 + k * 45) % 140)
        c.new_path(); c.arc(x, y, r, -0.9, 0.9)
        c.set_source_rgba(*col, max(0.0, 0.9 - r / 170)); c.set_line_width(7); c.stroke()


def question(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 250, K.W, 250); c.fill()
    K.text(c, "30 kg CONTRA", K.W / 2, 330, 70, BROWN)
    K.text(c, "UM JACARÉ", K.W / 2, 410, 70, (0.3, 0.4, 0.2))
    K.text(c, "QUEM LEVA A MELHOR?", K.W / 2, 476, 44, P.RED)


def caiman_w(c, K, t, b, x=520, y=930, s=0.72, e="smug", who="caiman", flip=True):
    P.act(c, K, "caiman", x, y, s, e, 300 + b, who=who, swim=True, t=t, flip=flip)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the otter up on its hind legs on the bank, screaming at the caiman in the river; the question big on top."""
    caiman_w(c, K, t, b, e="smug")
    front(c, K, t, b)
    bank(c, K, b)
    q = P.back_out(min(1.0, dt / 0.5))
    P.act(c, K, "otter", 170, 1200, 0.95, "angry", 200 + b, who="otter", stand=q, t=t)
    waves(c, 330, 900, t)
    P.boom(c, K, "HAH!", 200, 640, 90, -0.08, P.RED)
    question(c, K)


def s_caiman(c, t, u, dt, b, K):
    """Close: the caiman rises out of the water (overshoot), smug, jaws talking; the body-length card."""
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "caiman", 320, 1000 - 60 * q, 1.15, "smug", 300 + b, who="caiman", swim=True, t=t, flip=False)
    front(c, K, t, b, 1000)


def s_alone(c, t, u, dt, b, K):
    """Wide: ONE small otter on the bank, a spotlight on it, the caiman big in the water; the otter looks left and right."""
    caiman_w(c, K, t, b, 480, 930, 0.9, "smug", who=None)
    front(c, K, t, b)
    bank(c, K, b)
    c.set_source_rgba(1, 1, 0.8, 0.22); c.new_path(); c.move_to(120, 0); c.line_to(260, 0); c.line_to(330, 1220); c.line_to(40, 1220); c.close_path(); c.fill()
    P.act(c, K, "otter", 190, 1190, 0.6, "scared", 200 + b, flip=(t * 1.5) % 2 > 1, t=t)
    P.boom(c, K, "SOZINHA?", 250, 760, 60, 0.05, P.RED)


def s_call(c, t, u, dt, b, K):
    """The otter shoots up into the periscope pose and screams three times: sound rings, the water shakes."""
    caiman_w(c, K, t, b, 560, 930, 0.6, "neutral", who=None)
    front(c, K, t, b)
    bank(c, K, b)
    q = P.back_out(min(1.0, dt / 0.4))
    P.act(c, K, "otter", 230, 1210, 1.1, "angry", 200 + b, who="otter", stand=q, sq=0.12 if dt < 0.25 else 0.0, t=t)
    waves(c, 420, 860, t, 4)
    for k, w in enumerate(("HAH!", "HAH!", "HAAAH!")):
        if u > k * 0.28:
            P.boom(c, K, w, 200 + k * 160, 560 + k * 70, 66 + 10 * k, -0.08 + 0.06 * k, P.RED)


def s_family(c, t, u, dt, b, K):
    """Heads pop up out of the river one by one (overshoot), splashing: the family answers; the 22-sounds card on top."""
    for k in range(5):
        st = k * 0.13
        if u > st:
            q = P.back_out(min(1.0, (u - st) * 6))
            P.act(c, K, "otter", 80 + k * 140, 960 + 60 * (1 - q), 0.5, "angry", 400 + b + k, swim=True, splash=1.0 if q < 1 else 0.3, t=t + k)
    front(c, K, t, b, 960)
    bank(c, K, b)


def s_group(c, t, u, dt, b, K):
    """The family swims together in a line toward the caiman; a counter over them goes 3 ... 9."""
    n = 3 + int(6 * min(1.0, u * 1.4))
    for k in range(n):
        x = -60 + 85 * k + 140 * P.ease(u)
        P.act(c, K, "otter", x, 950 + 14 * math.sin(t * 4 + k), 0.38, "angry", 500 + b + k, swim=True, splash=0.5, t=t + k)
    front(c, K, t, b, 950)
    bank(c, K, b)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(K.W / 2 - 120, 1080, 240, 110); c.fill()
    K.text(c, str(n), K.W / 2, 1170, 100, P.RED)


def s_scared(c, t, u, dt, b, K):
    """The caiman, eyes wide and sweating, swims backwards away from the splashes coming from the left."""
    x = 380 + 180 * P.ease(u)
    P.act(c, K, "caiman", x, 960, 0.95, "scared", 300 + b, who="caiman", swim=True, t=t, flip=True)
    for k in range(4):
        P.act(c, K, "otter", 40 + k * 60, 965, 0.34, "angry", 600 + b + k, swim=True, splash=1.0, t=t + k)
    front(c, K, t, b, 965)


def s_verdict(c, t, u, dt, b, K):
    """The family stands proud on the bank; far off in the river only the caiman's eyes show, moving away. Card + 'PONTO PRO ZECA!'"""
    P.act(c, K, "caiman", 600 + 60 * u, 905, 0.35, "scared", 300 + b, swim=True, t=t, flip=False)
    front(c, K, t, b)
    bank(c, K, b)
    for k in range(5):
        P.act(c, K, "otter", 80 + k * 135, 1230 - (k % 2) * 30, 0.55, "proud", 700 + b + k, stand=0.8, t=t + k)
    if u > 0.75:
        P.boom(c, K, "PONTO PRO ZECA!", K.W / 2, 760, 60, -0.04, P.RED)


def s_end(c, t, u, dt, b, K):
    """Loop: the otter, big in the foreground, turns to the camera (to the Corujão) and screams the first line again."""
    front(c, K, t, b)
    bank(c, K, b)
    q = P.back_out(min(1.0, dt / 0.4))
    P.act(c, K, "otter", 260, 1260, 1.3, "angry", 200 + b, who="otter", stand=q, t=t)
    waves(c, 470, 820, t, 3)
    P.boom(c, K, "HAH!", 430, 600, 100, 0.06, P.RED)


CFG = {
    "sign": "duel", "draw": "otter", "hab": "pantanal", "animal": "otter", "title": ["ARIRANHA vs JACARÉ", "quem leva a melhor?"],
    "verdict": ["ARIRANHAS, EM GRUPO", "contra jacaré jovem (filmado em 2009)"],
    "next": ["JACARÉ ADULTO GRANDE?", "isso ninguém filmou ainda"],
    "overlays": {},
    "cards": [
        {"title": "JACARÉ-DO-PANTANAL (MACHO)", "big": "CORPO DE ~1,3 m", "small": "sem contar a cauda (Embrapa Pantanal, 2022)"},
        {"title": "ARIRANHA ADULTA", "big": "22 SONS DIFERENTES", "small": "e o \"hah\" é alerta (Mumm e Knörnschild, PLOS ONE, 2014)"},
        {"title": "ARIRANHA: ATÉ ~34 kg", "big": "GRUPOS DE 3 A 9", "small": "Mumm e Knörnschild, PLOS ONE (2014)"},
        {"title": "PANTANAL, SECA DE 2009", "big": "CAÇANDO JACARÉS JOVENS", "small": "Studies on Neotropical Fauna and Environment (2012)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 5},
        {"k": "hoot", "moods": ["curious", "neutral"]},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "fn": s_caiman, "card": 0, "card_at": 0.45},
        {"k": "play", "fn": s_alone},
        {"k": "zip", "moods": ["neutral", "sneaky"]},
        {"k": "play", "fn": s_call, "shake": 8},
        {"k": "play", "fn": s_family, "card": 1, "card_at": 0.4},
        {"k": "play", "fn": s_group, "card": 2, "card_at": 0.55},
        {"k": "play", "fn": s_scared, "shake": 4},
        {"k": "play", "fn": s_verdict, "card": 3, "card_at": 0.2},
        {"k": "play", "fn": s_end, "shake": 6},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

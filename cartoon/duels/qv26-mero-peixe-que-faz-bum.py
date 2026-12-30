"""Direction for qv26-mero-peixe-que-faz-bum (Quem Venceria? #26, sáb 02/01/2027 18:02). Formato "curiosidade de um bicho
só" (qv25 foi mito ou verdade): o mero (Epinephelus itajara), peixe do litoral brasileiro (fila "Insights 29/12"). Papel
do Zeca "sabe-o-fato": ele já sabe a resposta e segura até o fim; o Corujão fica impaciente ("Tá, Zeca, mas e o BUM?").
Curiosidade: "Como um peixe faz BUM debaixo d'água, e pra quê?", respondida só nas últimas falas: a bexiga natatória
apertada pelos músculos (Florida Atlantic University: pico ~60 Hz) e o som é um aviso quando ameaçado (Florida Museum).
Fatos: até ~2,5 m e ~363 kg, engole lagosta e caranguejo inteiros (Florida Museum); vive mais de 30 anos, em quase todo o
litoral do Brasil (NOAA Fisheries). Abre com SOM + AMEAÇA (qv25 abriu com provocação): o mero solta o BUM na porta da toca
e os anéis de som atravessam a tela, com a pergunta grande. Nada gráfico: a presa some na boca, sem ferimento. Final: o som
explicado + loop "sai da minha toca". Sem onça, sem lanche, sem fala ao público, sem pré-histórico."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

SEA = (0.1, 0.32, 0.5)


def cave(c, b):
    """The mero's den: a dark rock arch on the sea floor."""
    shape(c, smooth([(-40, 1060), (-30, 640), (180, 520), (520, 540), (760, 660), (760, 1060)], 6), (0.36, 0.38, 0.42), 4, 800 + b)
    shape(c, smooth([(40, 1060), (70, 760), (260, 660), (500, 680), (690, 800), (700, 1060)], 6), (0.1, 0.13, 0.18), 3, 801 + b)


def fishlets(c, t, dt, b, flee=0.0):
    """A few tiny reef fish; flee 0..1 scatters them away from the centre."""
    for k in range(6):
        a = k * 1.05 + 0.4
        r = 260 + 420 * flee
        x, y = 360 + r * math.cos(a) + 10 * math.sin(t * 3 + k), 820 + r * 0.6 * math.sin(a)
        d = 1 if math.cos(a) >= 0 else -1
        shape(c, ell(x, y, 26, 13, 12), (0.98, 0.8, 0.3) if k % 2 else (0.4, 0.75, 0.95), 2, 820 + b + k)
        shape(c, [(x - 24 * d, y), (x - 44 * d, y - 13), (x - 44 * d, y + 13)], (0.98, 0.8, 0.3) if k % 2 else (0.4, 0.75, 0.95), 2, 830 + b + k)


def question(c, K, y=300):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "COMO UM PEIXE", K.W / 2, y + 80, 62, SEA)
    K.text(c, "FAZ BUM", K.W / 2, y + 150, 62, SEA)
    K.text(c, "DEBAIXO D'ÁGUA?", K.W / 2, y + 216, 52, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (som + ameaça): at the mouth of its den the mero booms; sound rings cross the screen and the little fish
    scatter; the question big on screen from the first frame."""
    cave(c, b)
    boom = (dt * 0.9) % 1
    fishlets(c, t, dt, b, flee=min(1.0, dt / 1.2))
    P.act(c, K, "mero", 390, 1190, 0.9, "angry", 200 + b, who="mero", t=t, boom=boom, sq=0.04 * math.sin(dt * 18) * max(0, 1 - dt))
    if dt < 1.4:
        P.boom(c, K, "BUUUM!", 470, 680, 80, -0.06, P.RED)
    question(c, K)


def s_size(c, t, u, dt, b, K):
    """The whole mero glides across the reef past a 2.5 m ruler planted in the sand (the size card)."""
    shape(c, [(626, 1150), (654, 1150), (654, 600), (626, 600)], (0.98, 0.85, 0.25), 2.6, 840 + b)
    for k in range(6):
        y = 1150 - k * 110
        line(c, [(626, y), (646, y)], 3, 841 + b + k)
    K.text(c, "2,5 m", 640, 580, 34, P.RED)
    P.act(c, K, "mero", 290 + 30 * P.ease(u), 1150, 0.72, "calm", 200 + b, t=t)


def s_gulp(c, t, u, dt, b, K):
    """The mero opens its huge mouth: a crab and a lobster-coloured shrimp are pulled in whole and vanish (nothing graphic)."""
    g = P.ease(min(1.0, dt / 0.5)) if dt < 2.0 else max(0.0, 1 - (dt - 2.0) / 0.4)
    P.act(c, K, "mero", 300, 1160, 0.64, "smug", 200 + b, who="mero", t=t, gape=g)
    mx, my = 300 + 290 * 0.64, 1160 - 110 * 0.64
    for k, (x0, y0) in enumerate(((600, 860), (640, 1080))):
        q = P.ease(min(1.0, max(0.0, (dt - 0.4 - 0.5 * k) / 0.7)))
        if q >= 1:
            continue
        x, y = x0 + (mx - x0) * q, y0 + (my - y0) * q
        P.act(c, K, "crab", x, y + 40, 0.42 * (1 - 0.7 * q), "scared", 860 + b + k, t=t)
        if q > 0.6:
            P.boom(c, K, "PUF!", mx + 40, my - 90, 46, 0.1, P.RED)


def s_coast(c, t, u, dt, b, K):
    """Calm: the old mero drifts in front of its den, a few slow bubbles (the 30+ years card)."""
    cave(c, b)
    P.act(c, K, "mero", 370, 1180, 0.8, "calm", 200 + b, t=t * 0.5)
    for k in range(4):
        y = 950 - ((t * 60 + k * 70) % 300)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3); c.arc(560 + 10 * math.sin(t + k), y, 8, 0, 7); c.stroke()


def s_xray(c, t, u, dt, b, K):
    """X-ray window over the mero's belly: the swim bladder balloon squeezed by muscle bands, rings pulsing out (the 60 Hz card)."""
    beat = (t * 2.5) % 1
    P.act(c, K, "mero", 360, 1170, 0.8, "calm", 200 + b, t=t, boom=(t * 0.9) % 1)
    cx, cy = 330, 1040
    c.save(); c.new_path(); c.arc(cx, cy, 120, 0, 7); c.clip()
    c.set_source_rgba(0.1, 0.16, 0.24, 0.88); c.paint()
    sq = 1 - 0.18 * math.exp(-beat * 6)
    shape(c, ell(cx, cy, 90 * sq, 44 / sq, 24), (0.82, 0.92, 1.0), 3, 870 + b)
    for k in (-1, 1):
        line(c, [(cx + k * 70 * sq, cy - 60), (cx + k * 70 * sq, cy + 60)], 10, 871 + b, (0.95, 0.45, 0.45))
    c.restore(); c.new_path()
    c.new_path(); c.set_source_rgb(0.98, 0.95, 0.85); c.set_line_width(5); c.arc(cx, cy, 120, 0, 7); c.stroke()
    if beat < 0.35:
        P.boom(c, K, "BUM", cx + 170, cy - 170, 48, -0.1, P.RED)


def s_end(c, t, u, dt, b, K):
    """Loop: back at the den, the mero booms again and the fish scatter (BUUUM!)."""
    cave(c, b)
    fishlets(c, t, dt, b, flee=min(1.0, dt / 1.0))
    P.act(c, K, "mero", 390, 1190, 0.9, "angry", 200 + b, who="mero", t=t, boom=(dt * 0.9) % 1)
    if dt < 1.6:
        P.boom(c, K, "BUUUM!", 470, 680, 80, -0.06, P.RED)


def _bubble(c, K, dt, l1, l2, col2=P.RED, y=395):
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, 200, K.W, 340); c.fill()  # covers the studio sign
    line(c, [(0, 200), (K.W, 200)], 4, 7); line(c, [(0, 540), (K.W, 540)], 4, 8)
    q = P.back_out((dt - 0.4) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, y); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(2.3, 1); c.arc(0, 0, 95, 0, 7); c.restore(); c.fill()
    K.text(c, l1, 0, -14, 40, INK)
    K.text(c, l2, 0, 52, 62, col2)
    c.restore(); c.new_path()


def ov_puf(c, t, dt, b, K):
    _bubble(c, K, dt, "NADA DE MASTIGAR:", "PUF!")


def ov_tambor(c, t, dt, b, K):
    _bubble(c, K, dt, "BEXIGA NATATÓRIA =", "TAMBOR!")


def ov_aviso(c, t, dt, b, K):
    _bubble(c, K, dt, "O BUM É UM AVISO:", "PERTO DEMAIS!")


def ov_bum(c, t, dt, b, K):
    """A ghost of the boom keeps shaking a 'BUM?' sign while the Corujão waits."""
    _bubble(c, K, dt, "E O...", "BUM?")


CFG = {
    "sign": "duel", "draw": "mero", "hab": "reef", "animal": "mero", "title": ["COMO UM PEIXE FAZ BUM?", "e pra quê?"],
    "verdict": ["BEXIGA NATATÓRIA = TAMBOR", "e o BUM é um aviso"],
    "next": ["O MERO AVISOU", "chegou perto demais da toca"],
    "overlays": {"puf": ov_puf, "tambor": ov_tambor, "aviso": ov_aviso, "bum": ov_bum},
    "cards": [
        {"title": "MERO", "big": "ATÉ ~2,5 M E ~363 KG", "small": "Florida Museum of Natural History"},
        {"title": "ENGOLE INTEIRO", "big": "LAGOSTA E CARANGUEJO", "small": "crustáceos são a maior parte da dieta (Florida Museum)"},
        {"title": "VIVE MAIS DE", "big": "30 ANOS", "small": "em quase todo o litoral do Brasil (NOAA Fisheries)"},
        {"title": "SOM GRAVE", "big": "PICO DE ~60 HERTZ", "small": "bexiga natatória + músculos (Florida Atlantic University)"},
    ],
    "shots": [
        {"k": "play", "hab": "seafloor", "fn": s_open, "shake": 5},
        {"k": "hoot", "moods": ["curious", "neutral"]},
        {"k": "zipx", "moods": ["neutral", "happy"]},
        {"k": "play", "fn": s_size, "card": 0, "card_at": 0.45},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "puf"},
        {"k": "play", "fn": s_gulp, "card": 1, "card_at": 0.6},
        {"k": "play", "hab": "seafloor", "fn": s_coast, "card": 2, "card_at": 0.35},
        {"k": "hoot", "moods": ["nervous", "neutral"], "ov": "bum"},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "tambor", "shake": 6},
        {"k": "play", "fn": s_xray, "card": 3, "card_at": 0.5},
        {"k": "zip", "moods": ["neutral", "sarcastic"], "ov": "aviso"},
        {"k": "play", "hab": "seafloor", "fn": s_end, "shake": 5},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

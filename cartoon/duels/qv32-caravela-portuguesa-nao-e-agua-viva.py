"""Direction for qv32-caravela-portuguesa-nao-e-agua-viva (Quem Venceria? #32, ter 05/01/2027 18:02). Curiosidade de um
bicho só: a caravela-portuguesa (tema "Em alta" de 01/01, férias na praia). Papel do Zeca "erra-o-corujao": o Corujão diz
que ela nada atrás dos peixes; o Zeca corrige. Curiosidade: "Se não é água-viva, o que é?", respondida só no fim (colônia
de clones, 4 tipos de partes: NOAA). Fatos: não nada, vai com o vento e a corrente; tentáculos ~10 m, até ~30 m; na areia
ainda queima por semanas (NOAA); peixe-pastor de até 39 cm vive entre os tentáculos e come pedacinhos deles (FishBase).
Abre com a caravela velejando contra o cardume, com som de vento (Aplicar já 1 de 01/01). Nada de ferimento na tela."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

NAVY = (0.1, 0.25, 0.5)
WL = 700  # waterline


def sea(c, K, t, b, wl=WL):
    """Sunny sky over a blue sea; the waterline at wl, darker water below with light rays."""
    c.set_source_rgb(0.62, 0.84, 0.98); c.paint()
    c.new_path(); c.set_source_rgb(1, 0.93, 0.55); c.arc(600, 560, 60, 0, 7); c.fill()
    c.set_source_rgb(0.2, 0.5, 0.82); c.rectangle(0, wl, K.W, K.H - wl); c.fill()
    c.set_source_rgb(0.12, 0.36, 0.68); c.rectangle(0, wl + 300, K.W, K.H); c.fill()
    for k in range(5):
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.08)
        x = 80 + k * 150 + 20 * math.sin(t + k)
        c.move_to(x, wl); c.line_to(x + 60, wl); c.line_to(x - 40, K.H); c.line_to(x - 120, K.H); c.close_path(); c.fill()
    pts = [(x, wl + 8 * math.sin(x / 40 + t * 3)) for x in range(-20, K.W + 40, 30)]
    line(c, pts, 4, 900 + b, (0.9, 0.97, 1.0))


def wind(c, K, t, b, y0=560, n=4):
    """Wind streaks blowing from right to left."""
    for k in range(n):
        x = K.W - ((t * 420 + k * 190) % (K.W + 200))
        y = y0 + k * 34
        line(c, smooth([(x, y), (x + 60, y - 10), (x + 130, y + 4)], 3, False), 4, 910 + b + k, (1, 1, 1))


def school(c, K, t, b, x0, y0, flee=0.0, n=6):
    for k in range(n):
        x = x0 + (k % 3) * 70 - flee * (120 + 40 * k)
        y = y0 + (k // 3) * 60 + 6 * math.sin(t * 6 + k)
        P.act(c, K, "cleaner", x, y, 0.32, "scared" if flee > 0.1 else "calm", 300 + b + k, t=t + k, flip=True)


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "PARECE ÁGUA-VIVA...", K.W / 2, y + 80, 52, NAVY)
    K.text(c, "MAS NÃO É.", K.W / 2, y + 150, 58, NAVY)
    K.text(c, "ENTÃO O QUE É?", K.W / 2, y + 222, 62, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (som + movimento): the caravela sails in from the right on the wind, the little fish scatter, FUUU!"""
    sea(c, K, t, b)
    q = P.ease(min(1.0, dt / 1.6))
    school(c, K, t, b, 120, WL + 140, flee=q)
    P.act(c, K, "caravela", 560 - 200 * q, WL, 0.95, "smug", 200 + b, who="caravela", t=t, tent=0.9, sail=1.0, rot=-0.05)
    wind(c, K, t, b, 540)
    P.boom(c, K, "FUUU!", 560, 620, 56, 0.08, P.RED)
    question(c, K)


def s_wind(c, t, u, dt, b, K):
    """The caravela drifts where the wind pushes it: big arrow VENTO, no fins, no swimming (card: não nada)."""
    sea(c, K, t, b, wl=800)
    wind(c, K, t, b, 640, 5)
    P.act(c, K, "caravela", 480 - 180 * P.ease(u), 800, 1.0, "happy", 200 + b, who="caravela", t=t, tent=0.8, sail=1.0)
    shape(c, [(690, 1000), (560, 1000), (560, 970), (480, 1030), (560, 1090), (560, 1060), (690, 1060)], (0.98, 0.95, 0.85), 3, 950 + b)
    K.text(c, "VENTO", 610, 1045, 34, INK)


def ruler(c, K, x, y0, y1, b, lab):
    line(c, [(x, y0), (x, y1)], 6, 960 + b, (0.98, 0.9, 0.3))
    for k in range(6):
        y = y0 + (y1 - y0) * k / 5
        line(c, [(x - 14, y), (x + 14, y)], 4, 961 + b + k, (0.98, 0.9, 0.3))
    K.text(c, lab, x, y1 + 50, 42, (1, 0.95, 0.5))


def s_tent(c, t, u, dt, b, K):
    """Underwater: the tentacles grow down past the frame, a yellow ruler beside them (card: ~10 m, até ~30 m)."""
    sea(c, K, t, b, wl=720)
    P.act(c, K, "caravela", 330, 720, 0.9, "proud", 200 + b, t=t, tent=0.6 + 1.0 * P.ease(u))
    ruler(c, K, 600, 760, 1160, b, "10 M")


def s_fish(c, t, u, dt, b, K):
    """The peixe-pastor swims between the tentacles, nibbling one (nhac!)."""
    sea(c, K, t, b, wl=480)
    P.act(c, K, "caravela", 360, 480, 0.9, "calm", 200 + b, t=t, tent=1.6)
    fx = 250 + 200 * math.sin(t * 0.8)
    P.act(c, K, "nomeus", fx, 1000 + 20 * math.sin(t * 2), 0.9, "happy", 400 + b, who="nomeus", t=t)
    if (t * 2) % 1 < 0.5:
        P.boom(c, K, "nhac!", fx + 150, 880, 40, -0.1, P.RED)


def beach(c, K, t, b):
    c.set_source_rgb(0.62, 0.84, 0.98); c.paint()
    c.set_source_rgb(0.2, 0.5, 0.82); c.rectangle(0, 560, K.W, 140); c.fill()
    pts = [(x, 700 + 10 * math.sin(x / 50 + t * 2)) for x in range(-20, K.W + 40, 30)]
    shape(c, pts + [(K.W + 40, 720), (-20, 720)], (0.95, 0.98, 1.0), 2, 970 + b)
    c.set_source_rgb(0.96, 0.86, 0.6); c.rectangle(0, 715, K.W, K.H); c.fill()
    rr = random.Random(5)
    for k in range(40):
        c.new_path(); c.set_source_rgb(0.86, 0.74, 0.5); c.arc(rr.uniform(0, K.W), rr.uniform(730, K.H), 3, 0, 7); c.fill()


def s_beach(c, t, u, dt, b, K):
    """A caravela lying on the sand, tentacles spread, a warning halo (card: queima por semanas)."""
    beach(c, K, t, b)
    P.act(c, K, "caravela", 360, 1050, 0.9, "calm", 200 + b, t=t, beach=True)
    if (t * 3) % 1 < 0.6:
        P.boom(c, K, "CUIDADO!", 360, 860, 52, -0.05, P.RED)


def s_warn(c, t, u, dt, b, K):
    """Beach: lifeguard tower with a red flag and a sign NÃO ENCOSTE next to the stranded caravela (no people on screen)."""
    beach(c, K, t, b)
    line(c, [(460, 1100), (500, 760)], 8, 980 + b, (0.5, 0.3, 0.18)); line(c, [(620, 1100), (580, 760)], 8, 981 + b, (0.5, 0.3, 0.18))
    shape(c, [(440, 700), (660, 700), (660, 780), (440, 780)], (0.95, 0.3, 0.2), 3, 982 + b)
    K.text(c, "SALVA-VIDAS", 550, 752, 30, (1, 1, 1))
    line(c, [(650, 700), (650, 560)], 5, 983 + b)
    shape(c, [(650, 560), (650 - 70 - 10 * math.sin(t * 6), 585), (650, 610)], (0.9, 0.15, 0.12), 2, 984 + b)
    line(c, [(200, 1120), (200, 930)], 7, 985 + b, (0.5, 0.3, 0.18))
    shape(c, [(40, 830), (360, 830), (360, 940), (40, 940)], (0.98, 0.95, 0.85), 3, 986 + b)
    K.text(c, "NÃO ENCOSTE", 200, 900, 36, P.RED)
    P.act(c, K, "caravela", 330, 1150, 0.55, "scared", 200 + b, t=t, beach=True)


def s_reveal(c, t, u, dt, b, K):
    """The answer: the caravela in the middle, four labels pop around it (FLUTUA, PESCA, COME, FILHOTES) + UM TIME DE CLONES."""
    sea(c, K, t, b, wl=760)
    P.act(c, K, "caravela", 360, 760, 0.85, "proud", 200 + b, t=t, tent=0.9, sail=0.5)
    labs = [("FLUTUA", 150, 560), ("PESCA", 600, 840), ("COME", 130, 900), ("FILHOTES", 590, 600)]
    for k, (lab, x, y) in enumerate(labs):
        q = P.back_out((dt - 0.3 - 0.35 * k) / 0.3)
        if q <= 0:
            continue
        c.save(); c.translate(x, y); c.scale(q, q)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(1.9, 1); c.arc(0, 0, 60, 0, 7); c.restore(); c.fill()
        K.text(c, lab, 0, 14, 36, P.RED)
        c.restore(); c.new_path()
    if dt > 1.8:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 1100, K.W, 110); c.fill()
        K.text(c, "UM TIME DE CLONES", K.W / 2, 1172, 54, NAVY)


def s_end(c, t, u, dt, b, K):
    """Loop: the caravela sails off to the left on the wind again, the fish scatter."""
    sea(c, K, t, b)
    school(c, K, t, b, 140, WL + 150, flee=min(1.0, dt / 1.5))
    P.act(c, K, "caravela", 560 - 300 * P.ease(u), WL, 0.85, "proud", 200 + b, who="caravela", t=t, tent=0.9, sail=1.0, rot=-0.05)
    wind(c, K, t, b, 560)


def _bubble(c, K, dt, l1, l2, col2=P.RED, y=395):
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, 200, K.W, 340); c.fill()
    line(c, [(0, 200), (K.W, 200)], 4, 7); line(c, [(0, 540), (K.W, 540)], 4, 8)
    q = P.back_out((dt - 0.3) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, y); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(2.3, 1); c.arc(0, 0, 95, 0, 7); c.restore(); c.fill()
    K.text(c, l1, 0, -14, 40, INK)
    K.text(c, l2, 0, 52, 50, col2)
    c.restore(); c.new_path()


def ov_oque(c, t, dt, b, K):
    _bubble(c, K, dt, "NÃO É ÁGUA-VIVA?", "ENTÃO O QUE É?")


def ov_nada(c, t, dt, b, K):
    _bubble(c, K, dt, "CORUJÃO: ELA NADA", "ATRÁS DO PEIXE", INK)


def ov_trinta(c, t, dt, b, K):
    _bubble(c, K, dt, "TENTÁCULOS DE", "ATÉ ~30 METROS?!")


CFG = {
    "sign": "duel", "draw": "caravela", "hab": "opensea", "animal": "caravela", "title": ["CARAVELA-PORTUGUESA", "não é água-viva"],
    "verdict": ["UM TIME DE CLONES", "cada parte com um trabalho"],
    "next": ["VENTO A FAVOR!", "quem manda nela é o vento"],
    "overlays": {"oque": ov_oque, "nada": ov_nada, "trinta": ov_trinta},
    "cards": [
        {"title": "ELA NÃO NADA", "big": "VAI COM O VENTO", "small": "e com a corrente (NOAA Ocean Service)"},
        {"title": "TENTÁCULOS: EM MÉDIA", "big": "~10 METROS", "small": "podem chegar a ~30 m (NOAA Ocean Service)"},
        {"title": "PEIXE-PASTOR, ATÉ 39 CM", "big": "MORA NO MEIO", "small": "e come pedacinhos dos tentáculos (FishBase)"},
        {"title": "NA AREIA, MESMO MORTA", "big": "QUEIMA POR SEMANAS", "small": "não encoste e chame o salva-vidas (NOAA; Bombeiros)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "oque"},
        {"k": "hoot", "moods": ["smug", "neutral"], "ov": "nada"},
        {"k": "play", "fn": s_wind, "card": 0, "card_at": 0.45},
        {"k": "play", "fn": s_tent, "card": 1, "card_at": 0.45},
        {"k": "hoot", "moods": ["scared", "excited"], "ov": "trinta"},
        {"k": "play", "fn": s_fish},
        {"k": "play", "fn": s_fish, "card": 2, "card_at": 0.2},
        {"k": "play", "fn": s_beach, "card": 3, "card_at": 0.4},
        {"k": "play", "fn": s_warn},
        {"k": "play", "fn": s_reveal},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

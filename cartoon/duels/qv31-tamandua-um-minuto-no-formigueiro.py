"""Direction for qv31-tamandua-um-minuto-no-formigueiro (Quem Venceria? #31, ter 05/01/2027 12:02). Duelo brasileiro:
tamanduá-bandeira x formigas. Papel do Zeca "aposta-ganha": aposta que o formigueiro continua de pé; o Corujão duvida.
Curiosidade: "Por que o tamanduá só come um minuto em cada formigueiro?", respondida só no fim. Fatos: até 30 mil formigas
e cupins por dia, língua de ~60 cm até 150 vezes por minuto, ~1 minuto por formigueiro porque as formigas picam (San Diego
Zoo; National Geographic), ~140 por visita (Smithsonian), nunca destrói o ninho e volta outro dia (National Geographic).
Abre com a formiga-chefe dando o alarme em ação (1ª fala do bicho, Aplicar já 2 de 31/12). Nada gráfico."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN = (0.12, 0.36, 0.2)


def cerrado(c, K, t, b):
    """Cerrado at golden hour: dry grass, a twisted tree, the ground line at y ~ 1010."""
    c.set_source_rgb(0.98, 0.85, 0.55); c.paint()
    c.set_source_rgb(0.85, 0.72, 0.42); c.rectangle(0, 1000, K.W, 280); c.fill()
    line(c, smooth([(90, 1005), (110, 860), (70, 760), (120, 700)], 4, False), 16, 800 + b, (0.4, 0.28, 0.18))
    shape(c, ell(120, 680, 110, 55, 18), (0.42, 0.55, 0.3), 2.4, 801 + b)
    rr = random.Random(7)
    for k in range(40):
        x = rr.uniform(0, K.W)
        line(c, [(x, 1010 + rr.uniform(0, 250)), (x + rr.uniform(-10, 10), 990 + rr.uniform(0, 240) - 30)], 2.2, 802 + b + k, (0.68, 0.56, 0.3))


def mound(c, x, y, s, b, dug=0.0):
    """A tall reddish-brown mound; dug 0..1 shows the small hole the anteater opens (it never destroys the nest)."""
    shape(c, smooth([(x - 170 * s, y), (x - 120 * s, y - 180 * s), (x - 40 * s, y - 330 * s), (x + 30 * s, y - 320 * s), (x + 110 * s, y - 160 * s), (x + 170 * s, y)], 5),
          (0.72, 0.46, 0.3), 3.6, 820 + b)
    for j in range(6):
        line(c, [(x - 100 * s + j * 36 * s, y - 40 * s - j % 3 * 60 * s), (x - 80 * s + j * 36 * s, y - 60 * s - j % 3 * 60 * s)], 2.2, 821 + b + j, (0.5, 0.3, 0.2))
    if dug > 0:
        shape(c, ell(x + 60 * s, y - 150 * s, 30 * s * dug, 22 * s * dug, 14), (0.2, 0.12, 0.08), 2, 830 + b)


def crowd(c, K, t, b, x0, x1, y, n=9, s=0.45, climb=None):
    """A line of small ants marching; climb = (x, y) target they swarm towards."""
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1
        x = x0 + (x1 - x0) * ph
        yy = y
        if climb:
            x = x0 + (climb[0] - x0) * ph
            yy = y + (climb[1] - y) * ph
        P.act(c, K, "ant", x, yy, s, "angry", 300 + b + k, t=t + k, walk=True)


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "POR QUE O TAMANDUÁ", K.W / 2, y + 80, 52, GREEN)
    K.text(c, "SÓ COME 1 MINUTO", K.W / 2, y + 150, 56, GREEN)
    K.text(c, "EM CADA FORMIGUEIRO?", K.W / 2, y + 220, 50, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (ameaça + som): the leader ant shouts from the top of the mound, ants pour out, the long snout enters."""
    cerrado(c, K, t, b)
    mound(c, 300, 1010, 1.0, b)
    q = P.ease(min(1.0, dt / 1.2))
    P.act(c, K, "anteater", 900 - 240 * q, 1070, 0.6, "calm", 400 + b, t=t, walk=dt < 1.2, flip=True)
    crowd(c, K, t, b, 140, 480, 1060)
    P.act(c, K, "ant", 290, 700, 1.0, "angry", 200 + b, who="formiga", t=t, helmet=True)
    P.boom(c, K, "ALERTA!", 520, 620, 60, 0.08, P.RED)
    question(c, K)


def s_walk(c, t, u, dt, b, K):
    """The anteater walks on its knuckles through the cerrado towards the mound (card: 30 mil por dia)."""
    cerrado(c, K, t, b)
    mound(c, 580, 1010, 0.8, b)
    P.act(c, K, "anteater", 140 + 160 * P.ease(u), 1100, 0.75, "happy", 200 + b, t=t, walk=True)


def s_tongue(c, t, u, dt, b, K):
    """Close: the snout at a small hole in the mound, the tongue flicking in and out fast (card: 60 cm, 150x/min)."""
    cerrado(c, K, t, b)
    mound(c, 560, 1100, 1.1, b, dug=1.0)
    P.act(c, K, "anteater", 200, 1200, 1.15, "happy", 200 + b, who="anteater", t=t, tongue=0.5 + 0.5 * math.sin(t * 16))
    P.boom(c, K, "SLURP!", 360, 700, 60, -0.06, P.RED)


def s_attack(c, t, u, dt, b, K):
    """The troop climbs the snout; the leader ant points and shouts from the mound."""
    cerrado(c, K, t, b)
    mound(c, 560, 1100, 1.1, b, dug=1.0)
    P.act(c, K, "anteater", 250, 1180, 0.95, "scared", 400 + b, t=t)
    crowd(c, K, t, b, 560, 560, 1000, n=8, s=0.38, climb=(440, 1010))
    P.act(c, K, "ant", 600, 760, 0.9, "angry", 200 + b, who="formiga", t=t, helmet=True, bite=0.6)


def s_ouch(c, t, u, dt, b, K):
    """The anteater backs off shaking its head, little "AI!" pops, ants falling off the snout."""
    cerrado(c, K, t, b)
    mound(c, 580, 1010, 0.8, b, dug=0.7)
    shake = 0.15 * math.sin(t * 20)
    P.act(c, K, "anteater", 260 - 80 * P.ease(u), 1080, 0.7, "scared", 200 + b, who="anteater", t=t, rot=shake)
    for k in range(3):
        if dt > 0.3 + 0.5 * k:
            P.boom(c, K, "AI!", 420 + 70 * k, 760 - 40 * k, 44, 0.1 * k, P.RED)


def stopwatch(c, K, x, y, r, frac, b):
    shape(c, ell(x, y, r, r, 36), (0.98, 0.97, 0.92), 4, 850 + b)
    line(c, [(x - 20, y - r - 10), (x + 20, y - r - 10)], 8, 851 + b)
    a = -math.pi / 2 + 2 * math.pi * frac
    line(c, [(x, y), (x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a))], 6, 852 + b, P.RED)
    K.text(c, "1 MIN", x, y + r + 50, 40, INK)


def s_minute(c, t, u, dt, b, K):
    """The anteater walks away from the nearly untouched mound; a stopwatch reaches one minute (card: ~140 por visita)."""
    cerrado(c, K, t, b)
    mound(c, 430, 1010, 0.8, b, dug=0.5)
    P.act(c, K, "anteater", 250 - 200 * P.ease(u), 1080, 0.6, "calm", 200 + b, t=t, walk=True, flip=True)
    stopwatch(c, K, 620, 790, 70, min(1.0, dt / 1.5), b)


def s_return(c, t, u, dt, b, K):
    """The mound stands whole; a little calendar flips to AMANHÃ and the anteater peeks back in from the edge."""
    cerrado(c, K, t, b)
    mound(c, 360, 1010, 1.0, b)
    shape(c, [(480, 640), (700, 640), (700, 800), (480, 800)], (0.98, 0.97, 0.92), 3, 860 + b)
    c.set_source_rgb(0.75, 0.2, 0.16); c.rectangle(480, 640, 220, 40); c.fill()
    K.text(c, "AMANHÃ" if dt > 0.8 else "HOJE", 590, 760, 34, INK)
    P.act(c, K, "anteater", -40 + 60 * P.ease(min(1.0, dt / 1.0)), 1130, 0.5, "happy", 200 + b, t=t)


def s_end(c, t, u, dt, b, K):
    """Loop: the leader ant on top of the whole mound, whispering, looking at the horizon."""
    cerrado(c, K, t, b)
    mound(c, 300, 1010, 1.0, b)
    crowd(c, K, t, b, 140, 480, 1060, n=6)
    P.act(c, K, "ant", 290, 700, 1.0, "scared", 200 + b, who="formiga", t=t, helmet=True)


def _bubble(c, K, dt, l1, l2, col2=P.RED, y=395):
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, 200, K.W, 340); c.fill()
    line(c, [(0, 200), (K.W, 200)], 4, 7); line(c, [(0, 540), (K.W, 540)], 4, 8)
    q = P.back_out((dt - 0.3) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, y); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(2.3, 1); c.arc(0, 0, 95, 0, 7); c.restore(); c.fill()
    K.text(c, l1, 0, -14, 40, INK)
    K.text(c, l2, 0, 52, 54, col2)
    c.restore(); c.new_path()


def ov_minuto(c, t, dt, b, K):
    _bubble(c, K, dt, "SÓ 1 MINUTO", "POR FORMIGUEIRO?")


def ov_aposta(c, t, dt, b, K):
    _bubble(c, K, dt, "APOSTA DO ZECA:", "FICA DE PÉ!")


def ov_duvido(c, t, dt, b, K):
    _bubble(c, K, dt, "COM ESSAS GARRAS?", "DUVIDO!", INK)


def ov_ganhou(c, t, dt, b, K):
    _bubble(c, K, dt, "O ZECA", "ACERTOU!")


CFG = {
    "sign": "duel", "draw": "anteater", "hab": "pantanal", "animal": "anteater", "title": ["TAMANDUÁ vs FORMIGAS", "só 1 minuto?"],
    "verdict": ["FORMIGUEIRO DE PÉ", "ele volta outro dia"],
    "next": ["O NARIGUDO VOLTA AMANHÃ", "alerta no formigueiro!"],
    "overlays": {"minuto": ov_minuto, "aposta": ov_aposta, "duvido": ov_duvido, "ganhou": ov_ganhou},
    "cards": [
        {"title": "POR DIA, ATÉ", "big": "30 MIL", "small": "formigas e cupins (San Diego Zoo Wildlife Alliance)"},
        {"title": "LÍNGUA DE ~60 CM", "big": "150 VEZES POR MINUTO", "small": "San Diego Zoo; Smithsonian's National Zoo"},
        {"title": "EM CADA VISITA", "big": "~140 INSETOS", "small": "as formigas picam e ele vai embora (Smithsonian; NatGeo)"},
        {"title": "O NINHO FICA INTEIRO", "big": "ELE VOLTA DEPOIS", "small": "nunca destrói o formigueiro (National Geographic)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "minuto"},
        {"k": "play", "fn": s_walk, "card": 0, "card_at": 0.3},
        {"k": "play", "fn": s_tongue, "card": 1, "card_at": 0.4},
        {"k": "zip", "moods": ["sarcastic", "happy"], "ov": "aposta"},
        {"k": "hoot", "moods": ["sarcastic", "neutral"], "ov": "duvido"},
        {"k": "play", "fn": s_attack, "shake": 2},
        {"k": "play", "fn": s_ouch},
        {"k": "play", "fn": s_minute, "card": 2, "card_at": 0.45},
        {"k": "play", "fn": s_return, "card": 3, "card_at": 0.5},
        {"k": "hoot", "moods": ["curious", "happy"], "ov": "ganhou"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

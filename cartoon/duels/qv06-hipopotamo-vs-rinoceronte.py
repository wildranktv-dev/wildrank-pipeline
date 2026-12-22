"""Direction for qv06-hipopotamo-vs-rinoceronte (Quem Venceria? #6, 23/12/2026 18:00): o hipopótamo abre a boca de
150 graus na cara do rinoceronte (exp: abertura-bicho, tipo "fato estranho"); o rinoceronte, que enxerga mal, responde
para uma pedra; o Zeca ensina o hipopótamo a ficar paradinho; balança de peso; carga a 40 km/h; o hipopótamo afunda no
rio ("lá na água eu te espero"); a noite filmada perto do Kruger; veredito terra x água; o rinoceronte, pastando, come
o sanduíche de alface do Zeca, que ficou paradinho."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import line, shape, smooth, ell  # noqa: E402

GREY, MAUVE = (0.32, 0.33, 0.38), (0.48, 0.3, 0.46)


def rock(c, x, y, s, seed):
    shape(c, smooth([(x - 120 * s, y), (x - 128 * s, y - 90 * s), (x - 60 * s, y - 170 * s), (x + 40 * s, y - 176 * s), (x + 118 * s, y - 100 * s), (x + 124 * s, y)], 5), (0.6, 0.54, 0.5), 4, seed)
    line(c, [(x - 40 * s, y - 150 * s), (x - 10 * s, y - 100 * s), (x - 30 * s, y - 60 * s)], 3, seed + 1, (0.42, 0.37, 0.34))


def dust(c, x, y, q):
    if not 0 < q < 1:
        return
    for k in range(10):
        a = math.pi * (1 + k / 9)
        r = 210 * (1 - (1 - q) ** 2)
        c.new_path(); c.set_source_rgba(0.93, 0.84, 0.64, 0.85 * (1 - q)); c.arc(x + r * math.cos(a), y + 0.5 * r * math.sin(a), 30 + 44 * q, 0, 7); c.fill()


def speed(c, t, y0, y1, n, seed, d=1):
    for k in range(n):
        x = ((k * 211 - d * t * 1900) % 1100) - 200
        y = y0 + (y1 - y0) * ((k * 37) % 100) / 100
        line(c, [(x, y), (x + 150, y)], 4, seed + k, (1, 0.97, 0.85))


def arc_gape(c, K, x, y, t):
    """A protractor arc that sweeps open to 150 degrees in front of the hippo's mouth."""
    q = min(1.0, max(0.0, t))
    c.new_path(); c.set_source_rgba(1, 0.85, 0.3, 0.95); c.set_line_width(9)
    c.arc_negative(x, y, 120, 0, -math.radians(150) * q); c.stroke()
    if q > 0.95:
        K.text(c, "150°", x + 10, y - 140, 62, P.RED)


def sandwich(c, x, y, s, seed, bite=0.0):
    """Zeca's lettuce sandwich (bite 0..1 = how much is gone, from the right)."""
    w = 120 * s * (1 - bite)
    if w < 4:
        return
    shape(c, [(x - 60 * s, y - 10 * s), (x - 60 * s + w, y - 10 * s), (x - 60 * s + w, y + 14 * s), (x - 60 * s, y + 14 * s)], (0.93, 0.78, 0.5), 3, seed)
    for k in range(int(5 * (1 - bite)) + 1):
        shape(c, ell(x - 50 * s + k * 22 * s, y - 14 * s, 14 * s, 8 * s, 16), (0.45, 0.78, 0.3), 2, seed + 1 + k)
    shape(c, [(x - 60 * s, y - 34 * s), (x - 60 * s + w, y - 34 * s), (x - 60 * s + w, y - 16 * s), (x - 60 * s, y - 16 * s)], (0.93, 0.78, 0.5), 3, seed + 9)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the hippo yawns 150 degrees right in the rhino's face; the rhino squints, leaning back."""
    k = min(1.0, dt / 0.6)
    P.act(c, K, "rhino", 140 - 14 * k, 1250, 0.58, "angry", 120 + b, t=t, rot=0.05 * k)
    P.act(c, K, "hippo", 600, 1245, 0.62, "yawn", 140 + b, who="hippo", flip=True, t=t, rot=-0.05 * k)
    arc_gape(c, K, 430, 1060, (dt + 0.2) / 1.0)
    P.versus(c, K, "HIPOPÓTAMO", "RINOCERONTE", MAUVE, GREY, t, fit=860)


def s_rock(c, t, u, dt, b, K):
    """The rhino answers... a rock. The hippo, behind him, raises an eyebrow."""
    rock(c, 600, 1200, 0.95, 300 + b)
    q = math.sin(min(1, (dt % 1.2) / 0.3) * math.pi)
    P.act(c, K, "hippo", 95, 960, 0.34, "calm", 140 + b, t=t)
    P.act(c, K, "rhino", 300 + 18 * q, 1230, 0.86, "angry", 120 + b, who="rhino", rot=0.05 * q, t=t)
    if u > 0.4:
        P.boom(c, K, "?", 606, 930 + 8 * math.sin(t * 6), 120, 0.1, (0.8, 0.45, 0.1))


def s_blur(c, t, u, dt, b, K):
    """What the rhino sees: blurry still shapes; only the thing that moves (Zeca) stands out."""
    for x, y in ((150, 1010), (360, 1000), (560, 1015)):
        for r, a in ((1.0, 0.18), (0.86, 0.22), (0.7, 0.26)):
            c.save(); c.translate(x, y - 90); c.scale(1.2, 1.0); c.new_path(); c.arc(0, 0, 105 * r, 0, 7); c.restore()
            c.set_source_rgba(0.45, 0.42, 0.45, a); c.fill()
    x = 120 + 480 * (0.5 - 0.5 * math.cos(dt * 1.6))
    P.act(c, K, "gecko", x, 1215 - 50 * abs(math.sin(dt * 8)), 0.7, "nervous", 150 + b, rot=0.12 * math.sin(dt * 8))
    c.save(); c.translate(x, 1070); c.rotate(math.radians(40 * t))
    for k in range(8):
        c.rotate(math.pi / 4); line(c, [(170, 0), (206, 0)], 9, 340 + k, P.RED)
    c.restore()


def s_freeze(c, t, u, dt, b, K):
    """Zeca whispers to the hippo; the hippo freezes like a statue while the rhino sniffs past, lost."""
    P.act(c, K, "hippo", 470, 1230, 0.66, "calm", 140 + b, flip=True, t=t)
    P.act(c, K, "gecko", 640, 1235, 0.5, "nervous", 150 + b, who="zip", rot=-0.1)
    x = -150 + 330 * P.ease(min(1, dt / 2.2))
    P.act(c, K, "rhino", x, 1000, 0.48, "calm", 120 + b, t=t, rot=0.03 * math.sin(t * 5))
    K.text(c, "psiu...", 600, 1040, 46, (0.25, 0.25, 0.3))


def s_weight(c, t, u, dt, b, K):
    """Both step on a big scale; the rhino lands with a thump and the needle swings to his side."""
    q = P.back_out(dt / 0.5)
    shape(c, [(40, 1250), (680, 1250), (680, 1280), (40, 1280)], (0.5, 0.5, 0.55), 3, 400 + b)
    P.act(c, K, "rhino", 190, 1250, 0.5, "proud", 120 + b, t=t, sq=0.14 * max(0, 1 - dt / 0.35))
    P.act(c, K, "hippo", 540, 1250, 0.44, "calm", 140 + b, flip=True, t=t)
    ang = -0.9 * q
    c.new_path(); c.set_source_rgb(0.98, 0.95, 0.85); c.arc(360, 960, 70, 0, 7); c.fill()
    line(c, [(360, 960), (360 + 60 * math.sin(ang), 960 - 60 * math.cos(ang))], 7, 401 + b, P.RED)


def s_charge(c, t, u, dt, b, K):
    """CHARGE: the rhino gallops across the frame, body tilted into the run, dust behind."""
    speed(c, t, 980, 1240, 8, 350)
    q = min(1.0, dt / 1.6)
    x = -100 + 700 * q
    P.act(c, K, "rhino", x, 1240, 0.9, "angry", 120 + b, who="rhino", rot=0.06, t=t, walk=True, dust=True)


def s_sink(c, t, u, dt, b, K):
    """The hippo backs into the river and sinks to the eyes; the rhino brakes at the bank."""
    q = P.ease(min(1, dt / 1.6))
    pond = [(250, 1150)] + [(250 + 20 * k, 1150 - 6 * math.sin(k * 0.8 + t * 3)) for k in range(1, 26)] + [(760, 1150), (760, 1300), (250, 1300)]
    shape(c, pond, (0.2, 0.46, 0.66), 4, 610 + b)
    P.act(c, K, "rhino", 150, 1250, 0.5, "angry", 120 + b, t=t, sq=0.1 * max(0, 1 - abs(dt - 0.4) / 0.2))
    P.act(c, K, "hippo", 500, 1180 + 120 * q, 0.62, "calm", 140 + b, who="hippo", flip=True, t=t)
    front = [(250 + 20 * k, 1185 + 8 * math.sin(k * 0.9 + t * 3)) for k in range(0, 26)] + [(760, 1300), (250, 1300)]
    shape(c, front, (0.2, 0.46, 0.66), 4, 611 + b)
    for k in range(3):
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.8); c.arc(450 + 50 * k, 1150 - ((t * 60 + k * 30) % 90), 9, 0, 7); c.fill()


def s_night(c, t, u, dt, b, K):
    """The filmed night: a lone hippo follows the rhinos, gaping."""
    P.act(c, K, "rhino", 470, 990, 0.42, "calm", 160 + b, t=t)
    P.act(c, K, "rhino", 520, 1210, 0.5, "calm", 120 + b, t=t)
    x = 170 + 70 * P.ease(u) + 10 * math.sin(dt * 7)
    P.act(c, K, "hippo", x, 1215, 0.5, "yawn" if (dt % 1.4) > 0.6 else "angry", 140 + b, t=t, walk=True)


def s_wait(c, t, u, dt, b, K):
    """Zeca bouncing with suspense in the dark; the rhinos stop, ears up."""
    P.act(c, K, "rhino", 560, 1000, 0.4, "calm", 160 + b, flip=True, t=t)
    P.act(c, K, "gecko", 300, 1230 - 40 * abs(math.sin(dt * 9)), 0.85, "shout", 150 + b, who="zip", rot=0.1 * math.sin(dt * 9))
    P.boom(c, K, "!", 560, 760, 110, 0.1)


def s_chase(c, t, u, dt, b, K):
    """The rhinos turn and chase the hippo off; nobody hurt: the hippo trots away, offended."""
    speed(c, t, 950, 1230, 7, 350, -1)
    q = min(1.0, dt / 4.0)
    P.act(c, K, "rhino", 600 - 200 * q, 1215, 0.5, "angry", 120 + b, flip=True, rot=-0.05, t=t, walk=True, dust=True)
    P.act(c, K, "rhino", 660 - 200 * q, 1000, 0.38, "angry", 160 + b, flip=True, t=t, walk=True)
    P.act(c, K, "hippo", 300 - 260 * q, 1210, 0.44, "angry", 140 + b, flip=True, rot=-0.06, t=t * 2.2, walk=True)


def s_salad(c, t, u, dt, b, K):
    """Zeca frozen stiff with his sandwich; the grazing rhino, not seeing him, munches the lettuce sandwich away."""
    bite = P.ease(min(1, max(0, (dt - 0.5) / 2.6)))
    P.act(c, K, "rhino", 230 + 70 * bite, 1240, 0.62, "happy" if bite > 0.3 else "calm", 120 + b, t=t, rot=0.04 * math.sin(t * 10) * bite)
    P.act(c, K, "gecko", 610, 1240, 0.7, "shout" if bite > 0.6 else "nervous", 150 + b, who="zip", rot=0.12 * (bite > 0.6) * math.sin(t * 20))
    sandwich(c, 520, 1110, 1.0, 600 + b, bite)
    if bite > 0.3:
        K.text(c, "nhac", 380, 880 + 10 * math.sin(t * 8), 54, (0.3, 0.55, 0.2))


CFG = {
    "sign": "duel", "draw": "rhino", "hab": "savanna", "animal": "rhino", "title": ["HIPOPÓTAMO vs RINOCERONTE", "quem venceria?"],
    "verdict": ["NA TERRA: RINOCERONTE", "(na água funda, o hipopótamo manda)"],
    "next": ["AMANHÃ 12h: LEÃO vs GORILA", "(o Zeca já escolheu o lanche novo)"],
    "overlays": {},
    "cards": [
        {"title": "BOCA DO HIPOPÓTAMO", "big": "ABRE ~150°", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "VISÃO DO RINOCERONTE", "big": "FRACA", "small": "vê melhor o que se mexe (San Diego Zoo)"},
        {"title": "PESO DO MACHO", "rows": [("Rinoceronte-branco", "~2.300 kg", 0.56, (0.55, 0.56, 0.6)), ("Hipopótamo (média)", "~1.500 kg", 0.365, (0.62, 0.5, 0.62))]},
        {"title": "CARGA DO RINOCERONTE", "big": "ATÉ 40 km/h", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "FILMADO PERTO DO KRUGER", "big": "RINOCERONTES 1 x 0", "small": "ninguém se machucou (Latest Sightings)"},
    ],
    "shots": [
        {"k": "play", "hab": "savanna", "fn": s_open, "card": 0, "card_at": 0.62},
        {"k": "play", "hab": "savanna", "fn": s_rock},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "savanna", "fn": s_blur, "card": 1, "card_at": 0.2},
        {"k": "play", "hab": "savanna", "fn": s_freeze},
        {"k": "play", "hab": "savanna", "fn": s_weight, "card": 2, "card_at": 0.1},
        {"k": "play", "hab": "savanna", "fn": s_charge, "card": 3, "card_at": 0.45, "shake": 8},
        {"k": "play", "hab": "savanna", "fn": s_sink},
        {"k": "play", "hab": "savanna_night", "fn": s_night},
        {"k": "play", "hab": "savanna_night", "fn": s_wait},
        {"k": "play", "hab": "savanna_night", "fn": s_chase, "card": 4, "card_at": 0.4},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "savanna", "fn": s_salad, "shake": 5},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, ())

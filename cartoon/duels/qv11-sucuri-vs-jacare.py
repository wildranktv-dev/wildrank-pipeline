"""Direction for qv11-sucuri-vs-jacare (Quem Venceria? #11, 26/12/2026 12:00): no rio só aparecem dois pares de olhos;
o segundo par, colado no jacaré, é da sucuri ("Psiu... esses olhinhos do lado são meus.", exp: abertura-bicho, tipo susto);
o jacaré pula para a margem; olhos e narinas no topo (os dois); tamanho e peso; "o grandão é o macho?" -> a fêmea;
o cardápio da sucuri; veredito; a sucuri só come a cada poucas semanas, o jacaré de folga pega o lanche do Zeca.
exp: duelo-curto (~105 palavras)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN, OLIVE = (0.28, 0.42, 0.16), (0.4, 0.44, 0.26)
WATER = (0.2, 0.42, 0.46)


def river(c, K, y=900):
    c.set_source_rgb(0.24, 0.48, 0.5); c.rectangle(-20, y, K.W + 40, K.H); c.fill()


def bank(c, b, y=1010):
    shape(c, smooth([(-60, y), (180, y - 20), (420, y + 10), (780, y - 10), (780, 1300), (-60, 1300)], 5), (0.86, 0.74, 0.5), 3.5, 400 + b)


def arrow(c, x0, y0, x1, y1, col, seed):
    line(c, [(x0, y0), (x1, y1)], 8, seed, col)
    a = math.atan2(y1 - y0, x1 - x0)
    shape(c, [(x1 + 22 * math.cos(a), y1 + 22 * math.sin(a)), (x1 + 18 * math.cos(a + 2.2), y1 + 18 * math.sin(a + 2.2)), (x1 + 18 * math.cos(a - 2.2), y1 + 18 * math.sin(a - 2.2))], col, 2, seed + 1)


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the caiman floats with only its eyes/snout out; right beside it a second head rises: the anaconda, staring."""
    river(c, K, 880)
    P.act(c, K, "caiman", 200, 1135, 1.15, "smug" if dt < 0.9 else "scared", 160 + b, t=t, swim=True)
    rise = min(1.0, dt / 0.5)
    P.act(c, K, "anaconda", 300, 1160 - 60 * P.back_out(rise), 1.1, "smug", 170 + b, who="anaconda", t=t, swim=True)
    P.front_water(K, 1100, WATER)(c, t, 70 + b)
    P.versus(c, K, "SUCURI", "JACARÉ", GREEN, OLIVE, t)


def s_jump(c, t, u, dt, b, K):
    """The caiman shoots out of the water onto the bank (tilted into the jump, overshoot, squash), shouting; the anaconda floats."""
    river(c, K, 880); bank(c, b, 1040)
    q = min(1.0, dt / 0.45)
    x = 470 + 120 * P.ease(q)
    y = 1180 - 220 * math.sin(math.pi * min(1.0, q)) if q < 1 else 1200
    land = 0.12 * max(0.0, 1 - abs(dt - 0.5) / 0.15)
    P.act(c, K, "anaconda", 140, 985, 0.7, "smug", 170 + b, t=t, swim=True)
    P.front_water(K, 990, WATER)(c, t, 70 + b)
    P.act(c, K, "caiman", x, y, 0.72, "scared", 160 + b, who="caiman", t=t, rot=-0.35 * (1 - q), sq=land, flip=True)
    if dt < 0.9:
        P.boom(c, K, "TCHIBUM!", 300, 760, 90, -0.05, (0.15, 0.4, 0.6))


def s_eyes(c, t, u, dt, b, K):
    """Close on the waterline: two heads with eyes and nostrils on top; arrows point at them."""
    river(c, K, 760)
    P.act(c, K, "caiman", 150, 1060, 1.2, "puzzled", 160 + b, t=t, swim=True)
    P.act(c, K, "anaconda", 300, 1035, 1.25, "smug", 170 + b, t=t, swim=True)
    P.front_water(K, 1040, WATER)(c, t, 70 + b)
    if u > 0.25:
        P.boom(c, K, "OLHOS E NARINAS", 360, 620, 58, 0.0, P.RED)
        P.boom(c, K, "NO TOPO", 360, 690, 58, 0.0, P.RED)
        arrow(c, 220, 720, 300, 930, P.RED, 500 + b)
        arrow(c, 500, 720, 610, 920, P.RED, 510 + b)


def s_caiman(c, t, u, dt, b, K):
    """The caiman on the bank, proud, next to a measuring tape."""
    river(c, K, 880); bank(c, b, 1010)
    shape(c, [(80, 1240), (650, 1240), (650, 1270), (80, 1270)], (0.98, 0.85, 0.3), 2.4, 520 + b)
    for k in range(12):
        line(c, [(80 + k * 50, 1240), (80 + k * 50, 1255 if k % 2 else 1265)], 2, 530 + k)
    P.act(c, K, "caiman", 380, 1225, 0.95, "proud", 160 + b, t=t)


def s_proud(c, t, u, dt, b, K):
    """The anaconda rises tall out of the coils on the bank, talking; the caiman looks up and leans back."""
    river(c, K, 880); bank(c, b, 1010)
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "caiman", 560, 1240, 0.55, "scared", 160 + b, t=t, flip=True, rot=0.06 * q)
    P.act(c, K, "anaconda", 230, 1250, 0.95, "proud", 170 + b, who="anaconda", t=t, rise=0.3 + 0.7 * min(1.0, q))


def s_female(c, t, u, dt, b, K):
    """Two anacondas side by side: the big female and the small male (the male waves shyly). Labels."""
    river(c, K, 880); bank(c, b, 1010)
    P.act(c, K, "anaconda", 230, 1250, 0.95, "proud", 170 + b, t=t, rise=0.9)
    P.act(c, K, "anaconda", 560, 1250, 0.45, "scared", 180 + b, t=t, rise=0.6 + 0.1 * math.sin(t * 6))
    if u > 0.3:
        P.boom(c, K, "FÊMEA", 250, 700, 64, -0.04, P.RED)
        P.boom(c, K, "macho", 590, 980, 42, 0.04, INK)


def s_menu(c, t, u, dt, b, K):
    """The anaconda holds a menu board in its coils; the caiman reads its own name on it and freezes."""
    river(c, K, 880); bank(c, b, 1010)
    shape(c, [(420, 640), (690, 640), (690, 960), (420, 960)], (0.98, 0.95, 0.85), 3, 540 + b)
    K.text(c, "CARDÁPIO", 555, 700, 40, P.RED)
    for k, item in enumerate(("capivara", "veado", "jacaré")):
        if u > 0.2 + 0.2 * k:
            K.text(c, item, 555, 775 + 60 * k, 40 if k < 2 else 48, INK if k < 2 else P.RED)
    line(c, [(555, 960), (540, 1060)], 10, 545 + b, (0.5, 0.36, 0.2))
    P.act(c, K, "anaconda", 230, 1250, 0.85, "smug", 170 + b, t=t, rise=0.8, flick=max(0.0, math.sin(t * 8)))
    P.act(c, K, "caiman", 560, 1260, 0.5, "scared" if u > 0.75 else "puzzled", 160 + b, t=t, flip=True)


def s_cry(c, t, u, dt, b, K):
    """Close: the caiman bawls on the bank (shaking, tears flying)."""
    river(c, K, 880); bank(c, b, 1010)
    shk = 6 * math.sin(t * 40)
    P.act(c, K, "caiman", 360 + shk, 1230, 1.05, "scared", 160 + b, who="caiman", t=t)
    for k in range(6):
        a = (t * 1.8 + k / 6) % 1
        c.new_path(); c.set_source_rgba(0.55, 0.8, 1, 0.9 * (1 - a)); c.arc(470 + 120 * a * (1 if k % 2 else -0.6), 1000 - 140 * a + 260 * a * a, 12, 0, 7); c.fill()


def s_weeks(c, t, u, dt, b, K):
    """The anaconda yawns and curls up for a nap; a calendar flips pages behind it."""
    river(c, K, 880); bank(c, b, 1010)
    shape(c, [(440, 600), (660, 600), (660, 860), (440, 860)], (0.98, 0.97, 0.94), 3, 560 + b)
    shape(c, [(440, 600), (660, 600), (660, 650), (440, 650)], P.RED, 3, 561 + b)
    n = int(min(3, u * 4))
    K.text(c, ["SEMANA 1", "SEMANA 2", "SEMANA 3", "SEMANA 4"][n], 550, 770, 40, INK)
    P.act(c, K, "anaconda", 230, 1250, 0.85, "calm", 170 + b, who="anaconda", t=t * 0.4, rise=0.5 - 0.3 * P.ease(u))
    if u > 0.7:
        P.boom(c, K, "Zzz", 300, 880, 52, 0.1, (0.3, 0.3, 0.6))


def s_lunch(c, t, u, dt, b, K):
    """The caiman, relaxed, walks up to Zeca and takes the lunch box with its jaws (body to box); Zeca leans back."""
    river(c, K, 880); bank(c, b, 1010)
    q = min(1.0, dt / 0.9)
    take = dt > 1.1
    P.act(c, K, "gecko", 600, 1250, 0.55, "nervous", 150 + b, rot=0.12 if take else -0.05)
    cx = 110 + 220 * P.ease(q)
    P.act(c, K, "caiman", cx, 1240, 0.72, "smug", 160 + b, who="caiman", t=t, walk=q < 1, rot=-0.06 if take else 0, jaw=0.15 if take else None)
    if take:
        lunchbox(c, cx + 140, 1150, 0.4, 570 + b)
    else:
        lunchbox(c, 470, 1250, 0.45, 570 + b)


CFG = {
    "sign": "duel", "draw": "caiman", "hab": "pantanal", "animal": "caiman", "title": ["SUCURI vs JACARÉ", "quem venceria?"],
    "verdict": ["VEREDITO: SUCURI GRANDE", "contra uma sucuri grande, o jacaré provavelmente perde"],
    "next": ["NO RIO, OS OLHOS ENTREGAM", "sucuri e jacaré: olhos e narinas no alto da cabeça"],
    "overlays": {},
    "cards": [
        {"title": "COMPRIMENTO", "rows": [("Sucuri-verde (até)", "~9 m", 0.9, GREEN), ("Jacaré-do-pantanal (macho)", "2 a 3 m", 0.3, OLIVE)]},
        {"title": "PESO", "rows": [("Sucuri-verde (até)", "~250 kg", 0.9, GREEN), ("Jacaré-do-pantanal (macho, até)", "~58 kg", 0.21, OLIVE)]},
        {"title": "SUCURI ADULTA CAÇA", "big": "CAPIVARA, VEADO, JACARÉ", "small": "Smithsonian's National Zoo"},
        {"title": "A SUCURI COME", "big": "A CADA POUCAS SEMANAS", "small": "metabolismo lento (Smithsonian)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_jump, "shake": 4},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "pantanal", "fn": s_eyes},
        {"k": "play", "hab": "pantanal", "fn": s_caiman, "card": 0, "card_at": 0.3},
        {"k": "play", "hab": "pantanal", "fn": s_proud, "card": 1, "card_at": 0.45},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "hab": "pantanal", "fn": s_female},
        {"k": "play", "hab": "pantanal", "fn": s_menu, "card": 2, "card_at": 0.82},
        {"k": "play", "hab": "pantanal", "fn": s_cry},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_weeks, "card": 3, "card_at": 0.55},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_lunch},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

"""Direction for qv07-leao-vs-gorila (Quem Venceria? #7, 24/12/2026 12:00): o leão entra de fininho na floresta e o
gorila se vira batendo no peito ("Tá perdido, GATINHO?", exp: abertura-bicho, tipo susto/provocação); o leão estufa a
juba ("rei da selva"); o Corujão mostra o mapa (leão = savana); balança de peso; o tambor do gorila com ondas que
cruzam a floresta (mais de 1 km, som mais grave = gorila maior); o leão boceja, deita e ronca (descansa até 20 h);
"eles nunca se encontram" (tela dividida que se separa); o gorila descasca a banana do lanche do Zeca."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, DARK = (0.62, 0.38, 0.1), (0.2, 0.2, 0.24)
VINE = (0.22, 0.5, 0.2)


def hab_split_gap(K, gap=0.0):
    """Savanna (left) and forest (right) with a white gap that can widen ('they never meet')."""
    a, b2 = P.hab_savanna(K), P.hab_cloudforest(K)

    def fn(c, t, s):
        a(c, t, s)
        c.save(); c.new_path(); c.move_to(400 + gap, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(320 + gap, K.H); c.close_path(); c.clip()
        b2(c, t, s)
        c.restore(); c.new_path()
        line(c, [(400, 0), (320, K.H)], 12, s + 90, (0.98, 0.95, 0.85))
    return fn


P.HABS["split_lg"] = hab_split_gap


def vines(c, xs, t, seed, y1=1000):
    for k, x in enumerate(xs):
        sw = 14 * math.sin(t * 2 + k)
        pts = smooth([(x, 0), (x + sw, y1 * 0.5), (x - sw, y1)], 4, False)
        line(c, pts, 12, seed + k, INK); line(c, pts, 8, seed + 10 + k, VINE)
        for j in range(4):
            px, py = pts[min(len(pts) - 1, 3 + j * 3)]
            shape(c, ell(px + 14, py, 16, 8, 10, rot=0.5), (0.35, 0.66, 0.3), 1.6, seed + 20 + j)


def drum_waves(c, x, y, t, col=(0.98, 0.95, 0.85), low=False):
    """Sound rings from the chest: wide and slow when low=True (a bigger gorilla, a deeper sound)."""
    for r in range(5 if not low else 3):
        q = ((t * (1.2 if low else 2.2)) + r / (5 if not low else 3)) % 1
        c.new_path(); c.set_source_rgba(col[0], col[1], col[2], 0.9 * (1 - q)); c.set_line_width(14 if low else 7)
        c.arc(x, y, 50 + 560 * q, 0, 2 * math.pi); c.stroke()


def banana(c, x, y, s, seed, peel=0.0):
    pts = smooth([(x - 50 * s, y - 30 * s), (x, y + 10 * s), (x + 50 * s, y - 30 * s), (x + 40 * s, y - 20 * s), (x, y - 8 * s), (x - 40 * s, y - 20 * s)], 4)
    shape(c, pts, (0.98, 0.86, 0.25), 3, seed)
    if peel > 0:
        for k in (-1, 1):
            shape(c, [(x + 40 * s, y - 26 * s), (x + 40 * s + k * 30 * s * peel, y - 60 * s), (x + 52 * s, y - 30 * s)], (0.95, 0.8, 0.2), 2.5, seed + 2 + k)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the gorilla, already turned, drums his chest right at the lion, who leans back with his ears down."""
    k = max(0, math.sin(dt * 5)) ** 2
    vines(c, (650,), t, 330 + b)
    P.act(c, K, "lion", 180 - 10 * k, 1250, 0.6, "scared", 120 + b, t=t, rot=-0.06 - 0.04 * k)
    drum_waves(c, 520, 1060, t)
    P.act(c, K, "gorilla", 520, 1250, 0.6, "smug", 140 + b, who="gorilla", t=t, beat=True, rot=0.03 * k)
    P.versus(c, K, "LEÃO", "GORILA", GOLD, DARK, t)


def s_mane(c, t, u, dt, b, K):
    """The lion puffs his mane, chin up, with a paper crown that pops on his head."""
    q = P.back_out(dt / 0.4)
    P.act(c, K, "lion", 330, 1250, 0.86, "proud", 120 + b, who="lion", t=t, rot=-0.06 * q, sq=0.08 * max(0, 1 - abs(dt - 0.4) / 0.15))
    if dt > 0.4:
        cx, cy = 470, 900 - 30 * min(1, (dt - 0.4) / 0.2)
        shape(c, [(cx - 70, cy + 40), (cx - 70, cy - 20), (cx - 35, cy + 10), (cx, cy - 40), (cx + 35, cy + 10), (cx + 70, cy - 20), (cx + 70, cy + 40)], (1, 0.82, 0.25), 3, 400 + b)


def s_map(c, t, u, dt, b, K):
    """Split screen: the lion slides back onto the savanna side; the gorilla stays in his forest."""
    q = P.ease(min(1, dt / 1.0))
    P.act(c, K, "lion", 420 - 230 * q, 1250, 0.55, "scared", 120 + b, t=t, walk=q < 1, flip=q < 1)
    P.act(c, K, "gorilla", 560, 1250, 0.5, "smug", 140 + b, t=t)


def s_weigh(c, t, u, dt, b, K):
    """Side by side on the line between their worlds: the lion whispers, chest out; the gorilla shrugs."""
    P.act(c, K, "lion", 180, 1250, 0.6, "proud", 120 + b, who="lion", t=t)
    P.act(c, K, "gorilla", 540, 1250, 0.56, "smug", 140 + b, t=t)


def s_drum(c, t, u, dt, b, K):
    """The gorilla drums, leaning into it; rings cross the forest."""
    vines(c, (90, 660), t, 350 + b)
    drum_waves(c, 360, 1040, t)
    P.act(c, K, "gorilla", 360, 1250, 0.86, "smug", 140 + b, who="gorilla", t=t, beat=dt > 0.8, rot=0.03 * math.sin(t * 14) * (dt > 0.8))


def s_far(c, t, u, dt, b, K):
    """Small gorilla far left drumming; the rings travel across the frame; '> 1 km' arrow."""
    drum_waves(c, 150, 1050, t)
    P.act(c, K, "gorilla", 150, 1120, 0.36, "smug", 140 + b, t=t, beat=True)
    line(c, [(260, 1180), (660, 1180)], 6, 300 + b, INK)
    shape(c, [(660, 1162), (700, 1180), (660, 1198)], INK, 2, 301 + b)
    K.text(c, "+ de 1 km", 470, 1250, 54, P.RED)


def s_deep(c, t, u, dt, b, K):
    """A small gorilla drums with tight rings; a big one with wide slow rings (deeper sound)."""
    vines(c, (40, 690), t, 360 + b)
    drum_waves(c, 180, 1110, t)
    drum_waves(c, 500, 1000, t, (0.6, 0.85, 1.0), low=True)
    P.act(c, K, "gorilla", 180, 1250, 0.4, "smug", 150 + b, t=t, beat=True)
    P.act(c, K, "gorilla", 500, 1250, 0.66, "smug", 140 + b, t=t, beat=True)
    K.text(c, "agudo", 180, 870, 44, INK); K.text(c, "GRAVE", 500, 640, 64, P.RED)


def s_nap(c, t, u, dt, b, K):
    """The lion yawns, walks back to the savanna and flops down: belly to the ground, Zzz rising."""
    q = P.ease(min(1, dt / 1.2))
    down = dt > 1.4
    P.act(c, K, "lion", 520 - 250 * q, 1250, 0.66, "scared" if not down else "smug", 120 + b, who="lion", t=t, walk=not down and q < 1, flip=not down,
          crouch=1.0 if down else 0.0, sq=0.12 * max(0, 1 - abs(dt - 1.45) / 0.12))
    if down:
        for k in range(3):
            y = 980 - ((t * 70 + k * 60) % 180)
            K.text(c, "Z", 380 + 40 * k, y, 50 + 12 * k, (0.3, 0.3, 0.6))


def s_apart(c, t, u, dt, b, K):
    """The split widens: savanna and forest drift apart; the lion asleep on one side, the gorilla on the other."""
    P.act(c, K, "lion", 170, 1250, 0.46, "smug", 120 + b, t=t, crouch=1.0)
    P.act(c, K, "gorilla", 580, 1250, 0.46, "smug", 140 + b, t=t)
    K.text(c, "SAVANA", 170, 900, 50, GOLD); K.text(c, "FLORESTA", 560, 900, 50, DARK)


def s_banana(c, t, u, dt, b, K):
    """The gorilla picks Zeca's banana from the lunch box and peels it; Zeca reaches up, too small."""
    peel = P.ease(min(1, max(0, (dt - 0.5) / 1.2)))
    vines(c, (60, 690), t, 370 + b)
    P.act(c, K, "gorilla", 330, 1250, 0.82, "smug", 140 + b, who="gorilla", t=t)
    banana(c, 470, 980 - 40 * peel, 1.6, 380 + b, peel)
    P.act(c, K, "gecko", 610, 1250, 0.6, "nervous", 150 + b, rot=-0.15)


def s_cry(c, t, u, dt, b, K):
    """Zeca stamps and cries in front of the forest; the gorilla eats the banana behind him; tears fly."""
    vines(c, (60, 690), t, 370 + b)
    P.act(c, K, "gorilla", 560, 1150, 0.5, "smug", 140 + b, t=t)
    banana(c, 620, 860, 0.7, 380 + b, 1.0)
    a = dt * 9
    P.act(c, K, "gecko", 300, 1250 - 30 * abs(math.sin(a)), 0.95, "shout", 150 + b, who="zip", rot=0.12 * math.sin(a))
    for k in range(4):
        q = (dt * 1.6 + k / 4) % 1
        c.new_path(); c.set_source_rgba(0.4, 0.7, 1, 0.9 * (1 - q)); c.arc(300 + (k % 2 * 2 - 1) * (60 + 160 * q), 980 - 120 * math.sin(math.pi * q), 14, 0, 7); c.fill()


CFG = {
    "sign": "duel", "draw": "lion", "hab": "savanna", "animal": "lion", "title": ["LEÃO vs GORILA", "quem venceria?"],
    "verdict": ["NÃO TEM BRIGA", "savana de um lado, floresta do outro"],
    "next": ["HOJE 18h: QUEM VOCÊ CHAMARIA?", "um time de guarda-costas do Pantanal"],
    "overlays": {},
    "cards": [
        {"title": "ONDE O LEÃO NÃO VIVE", "big": "FLORESTA TROPICAL", "small": "...onde vive o gorila (Smithsonian's National Zoo)"},
        {"title": "PESO DO MACHO", "rows": [("Leão", "150 a 250 kg", 0.55, (0.87, 0.67, 0.38)), ("Gorila selvagem", "~143 a 169 kg", 0.37, (0.3, 0.3, 0.34))]},
        {"title": "BATUQUE NO PEITO", "big": "+ DE 1 km", "small": "Scientific Reports, 2021"},
        {"title": "SOM MAIS GRAVE", "big": "= GORILA MAIOR", "small": "um aviso honesto (Scientific Reports, 2021)"},
        {"title": "DESCANSO DO LEÃO", "big": "ATÉ 20 h POR DIA", "small": "na natureza (San Diego Zoo Wildlife Alliance)"},
    ],
    "shots": [
        {"k": "play", "hab": "cloudforest", "fn": s_open},
        {"k": "play", "hab": "cloudforest", "fn": s_mane},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "split_lg", "fn": s_map, "card": 0, "card_at": 0.35},
        {"k": "play", "hab": "split_lg", "fn": s_weigh, "card": 1, "card_at": 0.2},
        {"k": "play", "hab": "cloudforest", "fn": s_drum, "shake": 6},
        {"k": "play", "hab": "cloudforest", "fn": s_far, "card": 2, "card_at": 0.45},
        {"k": "play", "hab": "cloudforest", "fn": s_deep, "card": 3, "card_at": 0.55},
        {"k": "play", "hab": "savanna", "fn": s_nap, "card": 4, "card_at": 0.6},
        {"k": "zip", "moods": ["neutral", "nervous"]},
        {"k": "play", "hab": "split_lg", "fn": s_apart},
        {"k": "play", "hab": "cloudforest", "fn": s_banana},
        {"k": "play", "hab": "cloudforest", "fn": s_cry},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

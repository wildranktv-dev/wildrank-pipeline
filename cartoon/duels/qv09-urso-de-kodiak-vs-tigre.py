"""Direction for qv09-urso-de-kodiak-vs-tigre (Quem Venceria? #9, 25/12/2026 12:00, Natal): o urso-de-kodiak se ergue com a
pata para cima na frente do tigre, ao lado de uma régua de 3 m (exp: abertura-bicho, tipo "fato estranho"); o tigre nem
se mexe; balança de peso; o urso pega um salmão no ar; o mapa (ilhas Kodiak no Alasca x Rússia, com o mar no meio); o
tigre vai embora; na floresta russa aparece o primo, um urso-pardo de gorro; veredito; o primo foge com a lancheira do
Zeca. exp: duelo-curto (90 palavras)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BROWN, ORANGE = (0.45, 0.28, 0.14), (0.85, 0.4, 0.05)


def talking(who):
    ev = sys.modules.get("episode_v2")
    cur = getattr(ev, "CUR_TALK", (None, 0.0)) if ev else (None, 0.0)
    return cur[0] == who and cur[1] > 0.22


def bear(c, K, x, y, s, expr, seed, who=None, rot=0.0, sq=0.0, hat=False, **kw):
    """The front-view bear; the mouth opens on its own lines (expr 'talk'); hat=True: the cousin's fur hat."""
    e = "talk" if who and talking(who) else expr
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1 + 0.6 * sq, 1 - sq)
    K.DU.grizzly(c, 0, 0, s, e, seed, **kw)
    if hat:
        shape(c, [(-165 * s, -600 * s), (165 * s, -600 * s), (150 * s, -700 * s), (-150 * s, -700 * s)], (0.35, 0.22, 0.14), 3.4, seed + 90)
        shape(c, [(-175 * s, -610 * s), (175 * s, -610 * s), (175 * s, -565 * s), (-175 * s, -565 * s)], (0.82, 0.72, 0.58), 3.4, seed + 91)
        for k in (-1, 1):
            shape(c, [(k * 170 * s, -580 * s), (k * 200 * s, -580 * s), (k * 196 * s, -470 * s), (k * 168 * s, -480 * s)], (0.82, 0.72, 0.58), 3, seed + 92 + k)
    c.restore(); c.new_path()


def salmon(c, x, y, s, seed, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    shape(c, smooth([(-80 * s, 0), (-30 * s, -28 * s), (50 * s, -22 * s), (80 * s, 0), (50 * s, 22 * s), (-30 * s, 26 * s)], 5), (0.85, 0.5, 0.45), 3, seed)
    shape(c, [(-78 * s, 0), (-120 * s, -30 * s), (-120 * s, 30 * s)], (0.8, 0.45, 0.4), 3, seed + 1)
    c.new_path(); c.set_source_rgb(*INK); c.arc(56 * s, -6 * s, 5 * s, 0, 7); c.fill()
    c.restore(); c.new_path()


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)
    shape(c, ell(x, y - 80 * s, 34 * s, 22 * s, 14), (1, 0.9, 0.4), 2, seed + 2)


def ruler(c, K, x, y0, y1, seed, label):
    shape(c, [(x, y0), (x + 44, y0), (x + 44, y1), (x, y1)], (1, 0.85, 0.35), 3, seed)
    for k in range(1, 10):
        yy = y1 - (y1 - y0) * k / 10
        line(c, [(x, yy), (x + (28 if k % 2 == 0 else 16), yy)], 3, seed + k)
    K.text(c, label, x + 22, y0 - 20, 50, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the Kodiak bear rears up big with a paw raised next to a 3 m ruler; the small tiger leans back."""
    q = P.back_out(min(1.0, (dt + 0.25) / 0.45))
    ruler(c, K, 620, 760, 1250, 300 + b, "3 m")
    bear(c, K, 270, 1250, 0.78 + 0.08 * q, "proud", 120 + b, who="bear", paw=True, t=t, rot=-0.03 * q)
    P.act(c, K, "tiger", 560, 1250, 0.42, "scared", 130 + b, t=t, flip=True, rot=0.06)
    P.versus(c, K, "URSO-DE-KODIAK", "TIGRE", BROWN, ORANGE, t, fit=900)


def s_cool(c, t, u, dt, b, K):
    """The tiger yawns it off and walks across in front, tail swishing; the bear sits behind."""
    q = P.ease(min(1, dt / 1.6))
    bear(c, K, 200, 1080, 0.5, "smug", 120 + b, t=t)
    P.act(c, K, "tiger", 760 - 400 * q, 1250 - 8 * abs(math.sin(t * 7)) * (q < 1), 0.8, "smug", 130 + b, who="tiger", t=t, flip=True, walk=q < 1)


def s_weigh(c, t, u, dt, b, K):
    bear(c, K, 200, 1250, 0.6, "proud", 120 + b, t=t, sq=0.1 * max(0, 1 - dt / 0.35))
    P.act(c, K, "tiger", 540, 1250, 0.5, "smug", 130 + b, t=t, flip=True)


def s_salmon(c, t, u, dt, b, K):
    """A salmon leaps out of the river and lands in the bear's raised paw."""
    q = min(1.0, dt / 0.9)
    fx, fy = 640 - 260 * q, 1150 - 420 * math.sin(math.pi * min(1, q * 0.9))
    if q < 1:
        salmon(c, fx, fy, 1.0, 400 + b, rot=-0.8 + 1.6 * q)
    bear(c, K, 280, 1250, 0.82, "proud", 120 + b, who="bear", paw=True, t=t)
    if q >= 1:
        salmon(c, 440, 640, 0.8, 400 + b, rot=-1.4)
    P.front_water(K, 1180, (0.25, 0.5, 0.7))(c, t, 70 + b)


def island(c, x, y, w, h, seed, col=(0.55, 0.62, 0.4)):
    pts = [(x + w * math.cos(a) * (1 + 0.15 * math.sin(3 * a + seed)), y + h * math.sin(a) * (1 + 0.15 * math.cos(2 * a + seed))) for a in [k * 0.4 for k in range(16)]]
    shape(c, smooth(pts + [pts[0]], 4), col, 4, seed)


def s_map(c, t, u, dt, b, K):
    """Map over the sea: the Kodiak islands (Alaska) on the right, Russia on the left; both tiny animals on their land."""
    island(c, 170, 1050, 240, 170, 500 + b)
    island(c, 560, 1080, 110, 70, 510 + b); island(c, 650, 1000, 50, 40, 520 + b)
    K.text(c, "RÚSSIA", 170, 880, 50, INK); K.text(c, "ILHAS KODIAK", 560, 950, 38, INK); K.text(c, "(ALASCA)", 560, 1200, 34, INK)
    P.act(c, K, "tiger", 170, 1100, 0.22, "smug", 130 + b, t=t, flip=True)
    bear(c, K, 560, 1110, 0.16, "smug", 120 + b, t=t)
    for k in range(5):
        x = 330 + 30 * k + 6 * math.sin(t * 3 + k)
        line(c, [(x, 1120 + 12 * k), (x + 20, 1120 + 12 * k)], 3, 530 + k, (0.85, 0.92, 1))


def s_bye(c, t, u, dt, b, K):
    """The tiger turns and walks off into the snowy pines, tail up: 'Tchau'."""
    q = P.ease(min(1, dt / 2.6))
    P.act(c, K, "tiger", 520 - 520 * q, 1250 - 8 * abs(math.sin(t * 7)) * (q < 1), 0.72, "smug", 130 + b, who="tiger", t=t, flip=True, walk=q < 1)


def s_cousin(c, t, u, dt, b, K):
    """In the Russian forest the tiger stops: a brown bear in a fur hat steps out from behind a pine."""
    peek = P.back_out(dt / 0.6)
    P.act(c, K, "tiger", 210, 1250, 0.62, "scared", 130 + b, t=t)
    line(c, [(600, 1280), (610, 0)], 110, 600 + b, INK); line(c, [(600, 1280), (610, 0)], 100, 601 + b, (0.36, 0.26, 0.18))
    bear(c, K, 700 - 160 * peek, 1250, 0.6, "smug", 140 + b, hat=True, t=t)


def s_standoff(c, t, u, dt, b, K):
    """Tiger and cousin bear face off in the snow, both leaning in and back (a dance, nobody hurt)."""
    k = math.sin(dt * 3)
    P.act(c, K, "tiger", 200 + 20 * k, 1250, 0.6, "smug", 130 + b, t=t, rot=-0.04 * k)
    bear(c, K, 540 + 20 * k, 1250, 0.55, "smug", 140 + b, hat=True, t=t, rot=0.03 * k)


def s_steal(c, t, u, dt, b, K):
    """The cousin bear grabs Zeca's lunch box and runs off, hat bouncing; Zeca reaches after him."""
    q = P.ease(min(1, max(0, dt - 1.2) / 2.0))
    x = 440 + 380 * q
    bear(c, K, x, 1250 - 10 * abs(math.sin(t * 9)) * (0 < q < 1), 0.6, "smug", 140 + b, who="cousin", hat=True, t=t, rot=0.05 * (0 < q < 1))
    lunchbox(c, x + 120, 1010, 0.5, 620 + b)
    P.act(c, K, "gecko", 170, 1250, 0.8, "shout" if q > 0 else "nervous", 150 + b, rot=-0.15 * (q > 0))


CFG = {
    "sign": "duel", "draw": "tiger", "hab": "mountains", "animal": "tiger", "title": ["URSO-DE-KODIAK vs TIGRE", "quem venceria?"],
    "verdict": ["KODIAK x TIGRE: NUNCA SE CRUZAM", "na Rússia, tigre e urso-pardo se enfrentam"],
    "next": ["HOJE 18h: TAMANDUÁ vs ONÇA", "(o abraço mais perigoso do Pantanal)"],
    "overlays": {},
    "cards": [
        {"title": "PESO DO MACHO (ATÉ)", "rows": [("Urso-de-kodiak", "~635 kg", 0.74, BROWN), ("Tigre-siberiano", "~300 kg", 0.35, ORANGE)]},
        {"title": "CARDÁPIO DO KODIAK", "big": "~64% SALMÃO", "small": "U.S. Fish & Wildlife Service"},
        {"title": "ONDE O KODIAK VIVE", "big": "SÓ NO ALASCA", "small": "arquipélago de Kodiak (U.S. Fish & Wildlife Service)"},
        {"title": "NA RÚSSIA (PANTHERA)", "big": "TIGRE CAÇA URSO", "small": "e urso grande rouba a caça do tigre"},
    ],
    "shots": [
        {"k": "play", "hab": "mountains", "fn": s_open},
        {"k": "play", "hab": "mountains", "fn": s_cool},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "mountains", "fn": s_weigh, "card": 0, "card_at": 0.15},
        {"k": "play", "hab": "mountains", "fn": s_salmon, "card": 1, "card_at": 0.55},
        {"k": "play", "hab": "opensea", "fn": s_map, "card": 2, "card_at": 0.55},
        {"k": "play", "hab": "pines", "fn": s_bye},
        {"k": "zip", "moods": ["neutral", "nervous"]},
        {"k": "play", "hab": "pines", "fn": s_cousin},
        {"k": "play", "hab": "pines", "fn": s_standoff, "card": 3, "card_at": 0.25},
        {"k": "play", "hab": "pines", "fn": s_steal},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

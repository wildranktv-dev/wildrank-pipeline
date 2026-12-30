"""Direction for qv25-sucuri-mais-pesada-nao-mais-comprida (Quem Venceria? #25, sáb 02/01/2027 12:02). Formato "mito ou
verdade" (qv24 foi duelo): "A sucuri é a maior cobra do mundo?". Papel do Zeca "aposta-ganha": ele aposta em "meio mito,
meio verdade" e acerta; o Corujão, que dizia que "ciência não tem meio", se surpreende. Tema "Em alta" de 29/12 (píton no
Google Trends Brasil): só o tema, nunca a notícia. Fatos (Natural History Museum, Londres): a sucuri-verde é a cobra mais
pesada (a mais pesada registrada: 227 kg); a píton-reticulada é a mais comprida e passa dos 6,25 m com frequência, a sucuri
raramente; a sucuri é da América do Sul (Smithsonian's National Zoo) e a reticulada do Sudeste Asiático (Animal Diversity
Web): nunca se encontram. Abre com PROVOCAÇÃO em ação (qv24 abriu com susto): a reticulada se estica ao longo da fita métrica
com a pergunta grande na tela. Gag nova: a balança pede socorro. Final: veredito dividido + loop invertido ("encosta na
BALANÇA"). Sem onça, sem lanche, sem fala ao público, sem pré-histórico."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN, GOLD = (0.2, 0.42, 0.16), (0.7, 0.5, 0.05)
PXM = 91.0  # tape: pixels per metre, zero at x = 40


def hab_lab(K):
    """The Corujão's measuring room: graph paper wall, a wooden floor (floor line y ~ 1000)."""
    def fn(c, t, s):
        c.set_source_rgb(0.93, 0.95, 0.9); c.paint()
        c.set_source_rgba(0.55, 0.7, 0.8, 0.35); c.set_line_width(2)
        for k in range(0, K.W + 1, 45):
            c.move_to(k, 0); c.line_to(k, 1000)
        for k in range(0, 1001, 45):
            c.move_to(0, k); c.line_to(K.W, k)
        c.stroke()
        shape(c, [(-10, 1000), (K.W + 10, 990), (K.W + 10, K.H + 10), (-10, K.H + 10)], (0.72, 0.52, 0.32), 3, s)
        for k in range(6):
            line(c, [(-10, 1040 + 50 * k), (K.W + 10, 1032 + 50 * k)], 2, s + 1 + k, (0.6, 0.42, 0.25))
    return fn


P.HABS["lab25"] = hab_lab


def tape(c, K, y, b, upto=7.0):
    """A yellow tape measure along the floor with metre marks 0..7."""
    x1 = 40 + PXM * upto
    shape(c, [(30, y - 20), (x1 + 10, y - 20), (x1 + 10, y + 20), (30, y + 20)], (0.98, 0.85, 0.25), 2.6, 900 + b)
    for m in range(0, int(upto) + 1):
        x = 40 + PXM * m
        line(c, [(x, y - 20), (x, y + 4)], 3, 910 + b + m)
        K.text(c, f"{m} m" if m in (0, 6) else str(m), x, y + 52, 30 if m != 6 else 34, P.RED if m == 6 else INK)


def snake_on_tape(c, K, name, metres, y, b, expr, who=None, thick=None, t=0.0, s=0.55):
    """A stretched snake lying on the tape, tail at 0 m and nose at `metres` (drawing: swim mode, long body)."""
    nose = 40 + PXM * metres
    span = nose - 43
    L = (span / s - 142) / 540
    kw = {"swim": True, "long": max(0.4, L), "t": t * 0.4}
    if thick:
        kw["thick"] = thick
    P.act(c, K, name, nose - 194 * s, y, s, expr, b, who=who, **kw)


def question(c, K, y=300, small="MITO OU VERDADE?"):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 250); c.fill()
    K.text(c, "A SUCURI É A MAIOR", K.W / 2, y + 78, 56, GREEN)
    K.text(c, "COBRA DO MUNDO?", K.W / 2, y + 152, 62, GREEN)
    K.text(c, small, K.W / 2, y + 218, 46, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (provocação): the golden reticulada stretches along the tape, nose sliding past the 6 m mark, while the
    sucuri, coiled on the right, glares; the question big on screen from the first frame."""
    q = P.ease(min(1.0, dt / 1.6))
    P.act(c, K, "anaconda", 590, 1000, 0.42, "angry" if q > 0.5 else "smug", 300 + b, thick=1.3)
    tape(c, K, 1170, b)
    snake_on_tape(c, K, "reticulada", 3.2 + 3.3 * q, 1110, 200 + b, "smug", who="reticulada", t=t)
    question(c, K)


def s_proud(c, t, u, dt, b, K):
    """Pantanal: the sucuri rises from her thick coils, puffed up (PESADA!)."""
    P.act(c, K, "anaconda", 330, 1120, 0.95, "proud", 300 + b, who="anaconda", rise=0.6 + 0.4 * P.ease(min(1, dt / 0.8)), thick=1.3, t=t)
    if dt > 0.9:
        P.boom(c, K, "PESADA!", 520, 700, 70, -0.08, P.RED)


def scale(c, K, x, y, kg, b, shake=0.0, face=False):
    """A big platform scale: base, platform, round dial whose needle points to kg (0..250)."""
    dx = shake * math.sin(b * 7.3)
    shape(c, [(x - 230 + dx, y), (x + 230 + dx, y), (x + 210 + dx, y - 40), (x - 210 + dx, y - 40)], (0.55, 0.58, 0.62), 3, 950 + b)
    line(c, [(x + 170 + dx, y - 40), (x + 190 + dx, y - 300)], 14, 951 + b, (0.45, 0.48, 0.52))
    cx, cy = x + 190 + dx, y - 380
    shape(c, ell(cx, cy, 95, 95, 30), (0.98, 0.97, 0.92), 4, 952 + b)
    for k in range(6):
        a = math.pi * (0.8 + 1.4 * k / 5)
        line(c, [(cx + 74 * math.cos(a), cy + 74 * math.sin(a)), (cx + 88 * math.cos(a), cy + 88 * math.sin(a))], 3, 953 + b + k)
    a = math.pi * (0.8 + 1.4 * min(1.0, kg / 250))
    line(c, [(cx, cy), (cx + 70 * math.cos(a), cy + 70 * math.sin(a))], 6, 960 + b, P.RED)
    K.text(c, f"{int(kg)} kg", cx, cy + 48, 30, INK)
    if face:  # the scale itself panics (the gag)
        for ex in (-28, 28):
            shape(c, ell(cx + ex, cy - 30, 12, 16, 10), (1, 1, 1), 2, 970 + b)
            c.new_path(); c.set_source_rgb(*INK); c.arc(cx + ex, cy - 26, 5, 0, 7); c.fill()


def s_scale(c, t, u, dt, b, K):
    """The sucuri coils onto the scale; the needle swings up to 227 kg (the weight card)."""
    kg = 227 * P.back_out(min(1.0, dt / 1.4))
    scale(c, K, 330, 1150, kg, b, shake=6 * max(0.0, 1 - dt))
    P.act(c, K, "anaconda", 290, 1110, 0.62, "proud", 300 + b, thick=1.3, rise=0.5, t=t)


def s_whisper(c, t, u, dt, b, K):
    """Asian rainforest, close: the reticulada leans in and whispers, pulling the tape measure out of its roll."""
    lean = 0.06 * math.sin(min(1.0, dt / 0.6) * math.pi / 2)
    P.act(c, K, "reticulada", 300, 1180, 0.95, "smug", 200 + b, who="reticulada", rot=lean, rise=0.8, t=t)
    shape(c, ell(600, 1110, 60, 60, 20), (0.98, 0.85, 0.25), 3, 980 + b)
    shape(c, ell(600, 1110, 20, 20, 12), (0.5, 0.4, 0.2), 2, 981 + b)
    n = 60 + 160 * P.ease(min(1.0, dt / 1.2))
    shape(c, [(600, 1155), (600 - n, 1160), (600 - n, 1172), (600, 1170)], (0.98, 0.85, 0.25), 2, 982 + b)
    if (t * 2) % 1 < 0.5:
        P.boom(c, K, "psiu...", 520, 820, 44, 0.06, GOLD)


def s_measure(c, t, u, dt, b, K):
    """Two tapes on the floor: the sucuri, thick, stops near 5 m; the slim reticulada slides past 6 m (the length card)."""
    tape(c, K, 960, b)
    snake_on_tape(c, K, "anaconda", 5.0, 900, 300 + b, "nervous", thick=1.35, t=t)
    tape(c, K, 1225, b + 40)
    snake_on_tape(c, K, "reticulada", 3.5 + 3.0 * P.ease(min(1.0, dt / 1.6)), 1165, 200 + b, "smug", t=t)
    for txt, x, y, col in (("SUCURI", 120, 830, GREEN), ("RETICULADA", 150, 1100, GOLD)):
        c.set_source_rgba(0.98, 0.95, 0.85, 0.92); c.rectangle(x - 15 - 11 * len(txt), y - 32, 30 + 22 * len(txt), 44); c.fill()
        K.text(c, txt, x, y, 32, col)


def board(c, K, dt, y=640):
    """The split verdict: two rows that pop in one after the other."""
    rows = (("MAIS PESADA:", "SUCURI", GREEN), ("MAIS COMPRIDA:", "PÍTON", GOLD))
    for k, (a, b2, col) in enumerate(rows):
        q = P.back_out((dt - 0.3 - 1.0 * k) / 0.35)
        if q <= 0:
            continue
        c.save(); c.translate(360, y + 100 * k); c.scale(q, q)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(-320, -42, 640, 84); c.fill()
        line(c, [(-320, -42), (320, -42), (320, 42), (-320, 42)], 4, 990 + k, col, closed=True)
        K.text(c, f"{a} {b2}", 0, 14, 40, col)
        c.restore(); c.new_path()


def s_split(c, t, u, dt, b, K):
    """Split screen: Asian rainforest (left, reticulada) | Pantanal (right, sucuri); the two never meet."""
    c.save(); c.new_path(); c.move_to(372, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(348, K.H); c.close_path(); c.clip()
    P.HABS["pantanal"](K)(c, t, 80 + b)
    c.restore(); c.new_path()
    line(c, [(372, 0), (348, K.H)], 12, 90 + b, (0.98, 0.95, 0.85))
    P.act(c, K, "reticulada", 140, 1180, 0.5, "happy", 200 + b, rise=0.7, t=t)
    P.act(c, K, "anaconda", 500, 1180, 0.5, "proud", 300 + b, rise=0.7, thick=1.3, t=t)
    for txt, x in (("ÁSIA", 180), ("BRASIL", 540)):
        c.set_source_rgba(0.98, 0.95, 0.85, 0.92); c.rectangle(x - 110, 1200, 220, 60); c.fill()
        K.text(c, txt, x, 1242, 38, INK)
    board(c, K, dt)


def s_end(c, t, u, dt, b, K):
    """Loop: the sucuri shoves the big scale across the floor toward the reticulada, who backs away (BALANÇA!)."""
    q = P.ease(min(1.0, dt / 1.4))
    scale(c, K, 470 - 140 * q, 1150, 0, b, face=True)
    P.act(c, K, "anaconda", 560, 1110, 0.5, "smug", 300 + b, who="anaconda", thick=1.3, rise=0.6, t=t)
    P.act(c, K, "reticulada", 190 - 30 * q, 1110, 0.45, "scared", 200 + b, rise=0.5, flip=True, t=t)
    if dt > 0.8:
        P.boom(c, K, "BALANÇA!", 380, 640, 70, -0.05, P.RED)


def band(c, K, y0=200, h=340):
    """Paper band that fully covers the studio sign behind an overlay (no letters peeking out)."""
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, y0, K.W, h); c.fill()
    line(c, [(0, y0), (K.W, y0)], 4, 7); line(c, [(0, y0 + h), (K.W, y0 + h)], 4, 8)


def ov_mito(c, t, dt, b, K):
    """MITO | VERDADE cards swing like a pendulum while the Corujão asks."""
    band(c, K)
    sw = 0.12 * math.sin(t * 3)
    for k, (txt, col, x) in enumerate((("MITO", P.RED, 200), ("VERDADE", GREEN, 520))):
        q = P.back_out((dt - 0.2 - 0.3 * k) / 0.3)
        if q <= 0:
            continue
        c.save(); c.translate(x, 400); c.rotate(sw if k == 0 else -sw); c.scale(q, q)
        c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(-140, -46, 280, 92); c.fill()
        line(c, [(-140, -46), (140, -46), (140, 46), (-140, 46)], 4, 995 + k, col, closed=True)
        K.text(c, txt, 0, 16, 46, col)
        c.restore(); c.new_path()


def ov_socorro(c, t, dt, b, K):
    """The scale's cry for help pops up above Zeca (the gag)."""
    band(c, K)
    q = P.back_out((dt - 0.6) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, 395); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(1.9, 1); c.arc(0, 0, 100, 0, 7); c.restore(); c.fill()
    K.text(c, "BALANÇA:", 0, -20, 40, INK)
    K.text(c, "SOCORRO!", 0, 44, 66, P.RED)
    c.restore(); c.new_path()


def ov_meio(c, t, dt, b, K):
    """Zeca's winning sign: MEIO MITO, MEIO VERDADE."""
    band(c, K)
    q = P.back_out((dt - 0.3) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, 400); c.rotate(-0.04); c.scale(q, q)
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(-320, -80, 640, 160); c.fill()
    line(c, [(-320, -80), (320, -80), (320, 80), (-320, 80)], 5, 998, P.RED, closed=True)
    K.text(c, "MEIO MITO,", 0, -12, 52, P.RED)
    K.text(c, "MEIO VERDADE!", 0, 52, 52, GREEN)
    c.restore(); c.new_path()


CFG = {
    "sign": "duel", "draw": "anaconda", "hab": "lab25", "animal": "anaconda", "title": ["A SUCURI É A MAIOR?", "mito ou verdade"],
    "verdict": ["MAIS PESADA: SUCURI", "mais comprida: píton-reticulada"],
    "next": ["MAIS PESADA: SUCURI", "mais comprida: píton-reticulada"],
    "overlays": {"mito": ov_mito, "socorro": ov_socorro, "meio": ov_meio},
    "cards": [
        {"title": "SUCURI MAIS PESADA JÁ REGISTRADA", "big": "227 KG", "small": "Natural History Museum, Londres"},
        {"title": "PÍTON-RETICULADA", "big": "PASSA DOS 6,25 M", "small": "com frequência; a sucuri, raramente (Natural History Museum)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "hoot", "moods": ["curious", "neutral"], "ov": "mito"},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "hoot", "moods": ["sarcastic", "neutral"]},
        {"k": "play", "hab": "pantanal", "fn": s_proud},
        {"k": "play", "fn": s_scale, "card": 0, "card_at": 0.4},
        {"k": "zipx", "moods": ["neutral", "shout"], "ov": "socorro", "shake": 6},
        {"k": "play", "hab": "rainforest", "fn": s_whisper},
        {"k": "play", "fn": s_measure, "card": 1, "card_at": 0.5},
        {"k": "zipx", "moods": ["neutral", "happy"], "ov": "meio", "shake": 8},
        {"k": "play", "hab": "rainforest", "fn": s_split},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

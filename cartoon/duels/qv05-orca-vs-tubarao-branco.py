"""Direction for qv05-orca-vs-tubarao-branco (Quem Venceria? #5, 23/12/2026 12:00): abre com o FINAL (o tubarão foge com
a mala, exp: abertura-bicho); a orca só veio dar um oi; 165 tubarões com etiqueta; todos fazem as malas em minutos;
quiz com o público (o Corujão pergunta quanto tempo eles ficam longe); o lanche do Zeca vai na mala do tubarão."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BLACK, SLATE = (0.1, 0.1, 0.13), (0.36, 0.44, 0.54)
ROCK = (0.5, 0.46, 0.42)
CASE = (0.55, 0.3, 0.16)


def hab_farallon(K):
    """Cold Pacific off California: grey sky, the rocky Farallon island on the horizon (surface y = 560), sea below."""
    import cairocffi as cairo

    def fn(c, t, s):
        c.set_source_rgb(0.78, 0.84, 0.88); c.paint()
        shape(c, [(70, 560), (130, 470), (190, 430), (250, 470), (300, 400), (360, 450), (420, 520), (470, 560)], ROCK, 3, s + 1)
        for k in range(5):  # sea birds
            bx, by = (k * 150 + t * 30) % K.W, 200 + 40 * (k % 3)
            line(c, smooth([(bx - 16, by), (bx - 6, by - 8), (bx, by), (bx + 6, by - 8), (bx + 16, by)], 3, False), 3, s + 10 + k)
        g = cairo.LinearGradient(0, 560, 0, K.H); g.add_color_stop_rgb(0, 0.2, 0.46, 0.6); g.add_color_stop_rgb(1, 0.05, 0.18, 0.32)
        c.set_source(g); c.rectangle(0, 560, K.W, K.H - 560); c.fill()
        line(c, [(x, 560 + 5 * math.sin(t * 2 + x / 60)) for x in range(0, K.W + 20, 20)], 5, s + 20, (0.85, 0.93, 0.97))
        for k in range(10):
            x = (k * 83 + 30) % K.W
            c.set_source_rgba(1, 1, 1, 0.06); c.move_to(x, 570); c.line_to(x + 60, 570); c.line_to(x + 160, K.H); c.line_to(x + 80, K.H); c.close_path(); c.fill()
            by = K.H - ((t * 60 + k * 120) % 700)
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.5); c.arc((k * 97 + 20) % K.W, by, 6 + k % 3, 0, 7); c.stroke()
    return fn


P.HABS["farallon_pt"] = hab_farallon


def suitcase(c, x, y, s, seed, open_=0.0, lunch=False):
    """Brown suitcase with a handle on top at (x, y - 120 s); open_ 0..1 lifts the lid; lunch: Zeca's red box sticks out."""
    if lunch:
        shape(c, [(x - 20 * s, y - 150 * s), (x + 70 * s, y - 150 * s), (x + 70 * s, y - 60 * s), (x - 20 * s, y - 60 * s)], (0.86, 0.26, 0.22), 3, seed + 5)
    shape(c, [(x - 90 * s, y - 100 * s), (x + 90 * s, y - 100 * s), (x + 90 * s, y), (x - 90 * s, y)], CASE, 3.5, seed)
    line(c, [(x - 90 * s, y - 50 * s), (x + 90 * s, y - 50 * s)], 3, seed + 1, (0.35, 0.18, 0.08))
    if open_ > 0:
        lid = [(x - 90 * s, y - 100 * s), (x + 90 * s, y - 100 * s - 120 * open_ * s), (x + 90 * s, y - 130 * s - 120 * open_ * s), (x - 90 * s, y - 130 * s)]
        shape(c, lid, CASE, 3, seed + 2)
    line(c, smooth([(x - 30 * s, y - 100 * s), (x, y - 140 * s), (x + 30 * s, y - 100 * s)], 4, False), 7 * s + 2, seed + 3)
    for k in (-1, 1):
        shape(c, [(x + k * 60 * s - 8 * s, y - 104 * s), (x + k * 60 * s + 8 * s, y - 104 * s), (x + k * 60 * s + 8 * s, y - 90 * s), (x + k * 60 * s - 8 * s, y - 90 * s)], (0.9, 0.75, 0.3), 1.5, seed + 4)


def speed_lines(c, x, y, n, length, seed, right=True):
    for k in range(n):
        yy = y - 120 + k * 60
        d = 1 if right else -1
        line(c, [(x - d * 40, yy), (x - d * (40 + length), yy)], 4, seed + k, (0.9, 0.96, 1))


def tag(c, x, y, seed):
    shape(c, [(x - 10, y - 26), (x + 10, y - 26), (x + 10, y + 6), (x - 10, y + 6)], (1, 0.55, 0.1), 2, seed)
    line(c, [(x, y + 6), (x, y + 20)], 2, seed + 1)


def shark_with_case(c, K, x, y, s, expr, seed, t, who=None, rot=0.0, lunch=False):
    P.act(c, K, "shark", x, y, s, expr, seed, who=who, t=t, rot=rot)
    suitcase(c, x + 330 * s, y + 60 * s, s * 1.1, seed + 30, lunch=lunch)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (the ending first): the shark rushes off to the right with its suitcase, the orca waves behind it."""
    k = math.sin(t * 3)
    P.act(c, K, "orca", 210, 1270, 0.5, "smug", 120 + b, t=t, rot=0.03 * k)
    shark_with_case(c, K, 400 + 8 * math.sin(t * 9), 1000, 0.5, "scared", 160 + b, t, who="shark", rot=-0.08)
    speed_lines(c, 250, 980, 4, 150, 300 + b)
    P.versus(c, K, "ORCA", "TUBARÃO-BRANCO", BLACK, SLATE, t, fit=900)


def s_hello(c, t, u, dt, b, K):
    """The orca glides in, stops with an overshoot and waves a flipper (rocks side to side)."""
    q = P.back_out(dt / 0.5)
    P.act(c, K, "orca", -300 + 620 * q, 1060, 0.85, "smug", 120 + b, who="orca", t=t, rot=0.06 * math.sin(dt * 8) if dt > 0.6 else 0,
          sq=0.1 * max(0, 1 - abs(dt - 0.5) / 0.14))
    if 0.6 < dt < 1.8:
        P.boom(c, K, "OI!", 520, 720, 96, -0.05, BLACK)


def s_sizes(c, t, u, dt, b, K):
    """Side by side to scale: the orca above, the shark below."""
    P.act(c, K, "orca", 380, 1010, 0.6, "smug", 120 + b, t=t)
    P.act(c, K, "shark", 380, 1265, 0.4, "puzzled", 160 + b, t=t)


def s_boss(c, t, u, dt, b, K):
    """The shark puffs up, chest out, turns to camera."""
    q = P.back_out(dt / 0.4)
    P.act(c, K, "shark", 330, 1080, 0.85 + 0.05 * q, "smug", 160 + b, who="shark", t=t, rot=-0.05 * q, sq=0.08 * max(0, 1 - abs(dt - 0.4) / 0.12))


def s_tagged(c, t, u, dt, b, K):
    """Many little tagged sharks circle the island: bip, bip."""
    for k in range(7):
        a = t * 0.6 + k * 0.9
        x, y = 360 + 280 * math.cos(a), 900 + 220 * math.sin(a) + 60 * (k % 3)
        flip = math.sin(a) > 0
        P.act(c, K, "shark", x, y, 0.2, "smug", 170 + k + b, t=t, flip=flip)
        tag(c, x + (8 if flip else -8), y - 70, 300 + k + b)
        if (t * 2 + k) % 1 < 0.3:
            K.text(c, "bip", x, y - 110, 26, P.RED)


def s_minutes(c, t, u, dt, b, K):
    """The orca arrives on the left; the little sharks grab suitcases and zip off to the right."""
    q = P.back_out(dt / 0.6)
    P.act(c, K, "orca", -250 + 400 * q, 1150, 0.62, "smug", 120 + b, t=t)
    for k in range(5):
        go = max(0, dt - 0.8 - 0.35 * k)
        x = 300 + 60 * k + 260 * go ** 2
        y = 720 + 110 * k
        shark_with_case(c, K, x, y, 0.2, "scared", 170 + k + b, t, rot=-0.1)
    if dt > 0.8:
        c.save(); c.translate(560, 640); c.rotate(0.08)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(-140, -50, 280, 90); c.fill()
        K.text(c, "MINUTOS", 0, 22, 56, P.RED)
        c.restore(); c.new_path()


def s_pack(c, t, u, dt, b, K):
    """Close: the shark stuffs things into an open suitcase, panicking."""
    shk = 3 * math.sin(t * 40)
    P.act(c, K, "shark", 300 + shk, 1120, 0.72, "scared", 160 + b, who="shark", t=t)
    suitcase(c, 560, 1230, 1.0, 400 + b, open_=0.6 + 0.4 * abs(math.sin(dt * 6)))
    for k in range(3):  # socks and a tiny map flying in
        q = (dt * 1.5 + k / 3) % 1
        x, y = 470 + 90 * q, 1000 + 160 * q * q - 100 * math.sin(q * math.pi)
        shape(c, ell(x, y, 22, 12, 10, rot=q * 5), [(0.9, 0.9, 1), (1, 0.85, 0.4), (0.7, 0.9, 0.7)][k], 2, 410 + k + b)


def ov_quiz(c, t, dt, b, K):
    """Quiz card: A) 1 dia B) 1 mês C) até 1 ano; Zeca's pick (A) gets circled when he speaks (next line)."""
    q = P.back_out((dt - 0.4) / 0.4)
    if q <= 0:
        return
    c.save(); c.translate(360, 470); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(-300, -170, 600, 330); c.fill()
    line(c, [(-300, -170), (300, -170), (300, 160), (-300, 160)], 4, 450 + b, closed=True)
    K.text(c, "QUANTO TEMPO LONGE?", 0, -110, 40, P.RED)
    for k, s in enumerate(("A) 1 dia", "B) 1 mês", "C) até 1 ano")):
        K.text(c, s, 0, -30 + 70 * k, 48, INK)
    c.restore(); c.new_path()


def ov_pick(c, t, dt, b, K):
    ov_quiz(c, t, 9.0, b, K)
    if dt > 0.3:
        c.new_path(); c.set_source_rgb(*P.RED); c.set_line_width(7)
        c.save(); c.translate(360, 428); c.scale(1.7, 0.42); c.arc(0, 0, 90, 0, 7); c.restore(); c.stroke()


def ov_answer(c, t, dt, b, K):
    """The answer: C) até 1 ano, circled in green; A crossed out."""
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(60, 300, 600, 330); c.fill()
    line(c, [(60, 300), (660, 300), (660, 630), (60, 630)], 4, 460 + b, closed=True)
    K.text(c, "RESPOSTA", 360, 360, 40, P.RED)
    K.text(c, "A) 1 dia", 360, 440, 48, (0.55, 0.52, 0.5)); line(c, [(250, 425), (470, 425)], 6, 461, P.RED)
    K.text(c, "C) ATÉ 1 ANO", 360, 540, 60, (0.15, 0.55, 0.25))
    K.text(c, "Scientific Reports, 2019", 360, 600, 24, (0.35, 0.33, 0.3))


def s_bye(c, t, u, dt, b, K):
    """The shark swims off into the distance with the suitcase; Zeca's red lunch box sticks out of it."""
    q = P.ease(min(1, dt / 2.0))
    s = 0.7 - 0.25 * q
    shark_with_case(c, K, 180 + 220 * q, 1150 - 220 * q, s, "smug", 160 + b, t, rot=-0.06, lunch=True)
    if dt > 0.5:
        P.boom(c, K, "TCHAU!", 520, 1150, 72, 0.06, SLATE)


CFG = {
    "sign": "duel", "draw": "orca", "hab": "farallon_pt", "animal": "orca", "title": ["ORCA vs TUBARÃO-BRANCO", "quem venceria?"],
    "verdict": ["VEREDITO: ORCA", "(sem nem encostar)"],
    "next": ["E VOCÊ, CHUTOU QUAL?", "A) 1 dia  B) 1 mês  C) até 1 ano"],
    "overlays": {"quiz": ov_quiz, "pick": ov_pick, "answer": ov_answer},
    "cards": [
        {"title": "COMPRIMENTO (ATÉ)", "rows": [("Orca", "~9,8 m", 0.58, BLACK), ("Tubarão-branco", "~6,4 m", 0.38, SLATE)]},
        {"title": "FARALLON, CALIFÓRNIA", "big": "165 TUBARÕES", "small": "com etiqueta, de 2006 a 2013 (Scientific Reports)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_hello},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "fn": s_sizes, "card": 0, "card_at": 0.25},
        {"k": "play", "fn": s_boss, "shake": 4},
        {"k": "play", "fn": s_tagged, "card": 1, "card_at": 0.4},
        {"k": "play", "fn": s_minutes},
        {"k": "play", "fn": s_pack, "shake": 3},
        {"k": "hoot", "moods": ["curious", "excited"], "ov": "quiz"},
        {"k": "zip", "moods": ["neutral", "excited"], "ov": "pick"},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "answer"},
        {"k": "play", "fn": s_bye},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

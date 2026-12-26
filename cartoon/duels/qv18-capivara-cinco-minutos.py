"""Direction for qv18-capivara-cinco-minutos (Quem Venceria? #18, 29/12/2026 18:02). Formato "mito ou verdade", papel do
Zeca "erra-o-corujao": o Corujão diz MITO, o Zeca diz VERDADE e acerta (regra SEM FÓRMULA, dono 25/12/2026 23:36).
Curiosidade: "A capivara fica 5 minutos debaixo d'água?", respondida só no fim, quando ela sobe com o cronômetro em 5:00.
Abre com fato estranho EM AÇÃO (o qv17 abriu com susto): a capivara entra no rio com um cronômetro gigante e a pergunta
grande na tela. Fatos (San Diego Zoo Wildlife Alliance): fica até 5 minutos debaixo d'água para se esconder de predadores;
27-79 kg, o maior roedor do mundo; patas com um pouco de membrana; olhos, orelhas e narinas no alto da cabeça. Prima do
porquinho-da-índia (família Caviidae). O cronômetro é acelerado na tela ("tempo acelerado"). Final: o cronômetro revela;
a última fala do Zeca volta à primeira ("Segura o cronômetro"). Sem onça, sem lanche, sem aposta, sem fala ao público."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BROWN, WATER = (0.45, 0.3, 0.18), (0.24, 0.48, 0.5)


def band(c, K, t, b, y0=900):
    """Front water between the river and the sand bank (the swimming capybara sinks behind it)."""
    pts = [(x, y0 + 8 * math.sin(x / 50 + t * 3)) for x in range(-20, K.W + 60, 24)]
    shape(c, pts + [(K.W + 40, 1000), (-20, 1000)], WATER, 3, 80 + b)
    for k in range(5):
        x = (k * 170 - t * 40) % (K.W + 200) - 100
        line(c, [(x, y0 + 40 + k * 9), (x + 60, y0 + 34 + k * 9), (x + 110, y0 + 40 + k * 9)], 2.4, 84 + k + b, (0.75, 0.88, 0.85))


def ripples(c, x, y, t, n=3):
    for k in range(n):
        r = 30 + ((t * 60 + k * 40) % 120)
        c.save(); c.translate(x, y); c.scale(2.4, 0.5); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore()
        c.set_source_rgba(0.85, 0.95, 0.95, max(0.0, 0.8 - r / 160)); c.set_line_width(3); c.stroke()


def bubbles(c, K, x, y0, t, n=8):
    for k in range(n):
        y = y0 - ((t * 140 + k * 70) % 500)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.65); c.set_line_width(3); c.arc(x + 25 * math.sin(t * 2 + k), y, 6 + k % 3 * 4, 0, 7); c.stroke()


def stopwatch(c, K, x, y, r, txt, seed, sub=True):
    """Giant stopwatch with the time in the middle and the 'tempo acelerado' tag under it."""
    shape(c, [(x - r * 0.14, y - r * 1.25), (x + r * 0.14, y - r * 1.25), (x + r * 0.14, y - r * 0.95), (x - r * 0.14, y - r * 0.95)], (0.8, 0.2, 0.16), 3, seed)
    shape(c, ell(x, y, r, r, 40), (0.98, 0.97, 0.94), 5, seed + 1)
    shape(c, ell(x, y, r * 0.86, r * 0.86, 40), (1, 1, 1), 2, seed + 2)
    K.text(c, txt, x, y + r * 0.2, int(r * 0.58), P.RED)
    if sub:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(x - 150, y + r + 14, 300, 44); c.fill()
        K.text(c, "tempo acelerado", x, y + r + 46, 28, INK)


def question(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 290, K.W, 250); c.fill()
    K.text(c, "5 MINUTOS SEM", K.W / 2, 372, 74, BROWN)
    K.text(c, "RESPIRAR?", K.W / 2, 452, 74, BROWN)
    K.text(c, "MITO OU VERDADE?", K.W / 2, 518, 44, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the capybara walks to the river's edge, a giant stopwatch at 0:00 beside it; the question big on screen."""
    x = 260 + 120 * P.ease(min(1.0, dt / 1.6))
    P.act(c, K, "capybara", x - 60, 1190, 1.25, "smug", 200 + b, who="capybara", walk=dt < 1.6, t=t)
    stopwatch(c, K, 570, 700, 85, "0:00", 300 + b, sub=False)
    question(c, K)


def s_dive(c, t, u, dt, b, K):
    """The capybara slides into the river head first; a splash, then only ripples. The stopwatch starts."""
    q = min(1.0, dt / 0.9)
    if q < 1:
        P.act(c, K, "capybara", 300 + 120 * q, 900 + 60 * q, 0.8, "proud", 200 + b, rot=0.5 * q, swim=q > 0.5, t=t)
    band(c, K, t, b)
    if q > 0.5:
        ripples(c, 440, 910, t)
        P.boom(c, K, "TCHIBUM!", 360, 700, 80, -0.05, P.RED)
    stopwatch(c, K, 360, 1090, 75, "0:00", 300 + b)


def wait(txt, expr):
    def fn(c, t, u, dt, b, K):
        """Zeca on the sand bank holding the stopwatch, staring at the ripples."""
        band(c, K, t, b)
        ripples(c, 330, 920, t, 2)
        stopwatch(c, K, 520, 680, 100, txt, 300 + b)
        P.act(c, K, "gecko", 230, 1220, 0.85, expr, 150 + b, who="zip", rot=0.05 * math.sin(t * 7))
    return fn


def s_big(c, t, u, dt, b, K):
    """Under the river: the capybara walks calmly along the bottom, bubbles up; the weight card."""
    P.act(c, K, "capybara", 330 + 40 * u, 1180, 0.9, "calm", 200 + b, walk=True, t=t)
    bubbles(c, K, 520, 1000, t)


def s_parts(c, t, u, dt, b, K):
    """Under the river, close: arrows to the webbed feet and to the eyes, ears and nostrils high on the head."""
    P.act(c, K, "capybara", 280, 1180, 1.05, "smug", 200 + b, t=t)
    bubbles(c, K, 600, 1000, t, 5)
    if u > 0.15:
        P.boom(c, K, "MEMBRANA", 300, 1260 - 10, 44, 0.0, P.RED)
    if u > 0.45:
        for tx, ty in ((406, 950), (480, 975), (559, 985)):
            line(c, [(tx, 760), (tx, ty)], 5, 330 + b, P.RED)
            shape(c, [(tx - 12, ty - 18), (tx + 12, ty - 18), (tx, ty)], P.RED, 2, 331 + b)
        P.boom(c, K, "TUDO NO ALTO", 470, 730, 56, -0.03, P.RED)


def s_count(c, t, u, dt, b, K):
    """Zeca counting the last seconds, shaking, the stopwatch ticking 4:58 -> 4:59; bubbles rise faster."""
    band(c, K, t, b)
    ripples(c, 330, 920, t * 2, 3)
    txt = "4:58" if u < 0.5 else "4:59"
    stopwatch(c, K, 520, 680, 110, txt, 300 + b)
    shk = 4 * math.sin(t * 40)
    P.act(c, K, "gecko", 230 + shk, 1220, 0.85, "shout", 150 + b, who="zip")


def s_up(c, t, u, dt, b, K):
    """5:00 — the capybara pops up (overshoot): only the top of the head out of the water, calm; then the card."""
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "capybara", 330, 1040 - 140 * q, 0.95, "smug", 200 + b, who="capybara", swim=True, t=t)
    band(c, K, t, b)
    ripples(c, 400, 915, t, 3)
    stopwatch(c, K, 560, 740, 80, "5:00", 300 + b, sub=False)


def s_hand(c, t, u, dt, b, K):
    """Loop: Zeca on the bank holds the stopwatch out toward the camera (to the Corujão); the capybara floats, eyes half shut."""
    P.act(c, K, "capybara", 520, 1010, 0.7, "calm", 200 + b, swim=True, t=t)
    band(c, K, t, b)
    q = P.back_out(min(1.0, dt / 0.5))
    stopwatch(c, K, 360, 760 - 40 * q, 70 + 30 * q, "0:00", 300 + b, sub=False)
    P.act(c, K, "gecko", 220, 1230, 0.9, "excited", 150 + b, who="zip", rot=-0.06)


CFG = {
    "sign": "duel", "draw": "capybara", "hab": "pantanal", "animal": "capybara", "title": ["5 MINUTOS SEM RESPIRAR?", "mito ou verdade?"],
    "verdict": ["VERDADE", "até 5 minutos debaixo d'água"],
    "next": ["AGORA É A VEZ DO CORUJÃO", "segura o cronômetro, professor"],
    "overlays": {},
    "cards": [
        {"title": "O MAIOR ROEDOR DO MUNDO", "big": "27 A 79 kg", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "OLHOS, ORELHAS E NARINAS", "big": "NO ALTO DA CABEÇA", "small": "patas com um pouco de membrana (San Diego Zoo)"},
        {"title": "DEBAIXO D'ÁGUA, PRA SE ESCONDER", "big": "ATÉ 5 MINUTOS", "small": "San Diego Zoo Wildlife Alliance"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "hoot", "moods": ["curious", "excited"]},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "fn": s_dive},
        {"k": "play", "fn": wait("1:00", "nervous")},
        {"k": "play", "hab": "riverbed", "fn": s_big, "card": 0, "card_at": 0.3},
        {"k": "play", "fn": wait("2:00", "shout")},
        {"k": "play", "hab": "riverbed", "fn": s_parts, "card": 1, "card_at": 0.7},
        {"k": "play", "fn": s_count, "shake": 4},
        {"k": "play", "fn": s_up, "card": 2, "card_at": 0.45},
        {"k": "hoot", "moods": ["dramatic", "excited"], "shake": 6},
        {"k": "play", "fn": s_hand},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

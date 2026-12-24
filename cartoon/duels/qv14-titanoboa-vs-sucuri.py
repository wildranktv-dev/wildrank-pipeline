"""Direction for qv14-titanoboa-vs-sucuri (Quem Venceria? #14, 27/12/2026 18:02; 1º PRÉ-HISTÓRICO, dono 23/12/2026: no
máximo 1 em 7). A Titanoboa (extinta, desenhada meio transparente, "de outro tempo") se debruça sobre a sucuri de hoje e
abre com o final: "Relaxa, sucuri. Eu sou só um fóssil." (exp: abertura-bicho, tipo o final primeiro). Ciência honesta:
viveu na Colômbia há ~60 milhões de anos; só acharam vértebras; 13 m e ~1.135 kg são ESTIMATIVAS (Head et al., Nature
2009); a sucuri-verde de hoje chega a ~9 m e 250 kg (Smithsonian); precisava de calor (média de 30-34 °C, estimativa);
"elas nunca se encontram"; mesma família (Boidae, a das jiboias); a sucuri leva o lanche do Zeca ("aposta em fóssil não
vale"). exp: abertura-bicho, duelo-curto, pre-historico. Sem close extremo do Zeca."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BROWN, GREEN = (0.5, 0.36, 0.2), (0.28, 0.42, 0.16)


def ghost(c, draw, a=0.82):
    """The extinct snake is drawn a little see-through: it is from another time and never shares the scene for real."""
    c.push_group(); draw(); c.pop_group_to_source(); c.paint_with_alpha(a); c.new_path()


def tb(c, K, x, y, s, expr, b, talk=True, **kw):
    ghost(c, lambda: P.act(c, K, "titanoboa", x, y, s, expr, 200 + b, who="titanoboa" if talk else None, **kw))


def tag(c, K, txt, x, y, size=34, col=INK):
    w = 0.6 * size * len(txt) + 30
    c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(x - w / 2, y - size * 0.95, w, size * 1.3); c.fill()
    K.text(c, txt, x, y, size, col)


def lunchbox(c, x, y, s, seed):
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)


def vertebra(c, x, y, s, seed):
    shape(c, ell(x, y, 34 * s, 26 * s, 14), (0.93, 0.88, 0.76), 2.6, seed)
    shape(c, [(x - 8 * s, y - 24 * s), (x + 8 * s, y - 24 * s), (x + 4 * s, y - 60 * s), (x - 4 * s, y - 60 * s)], (0.93, 0.88, 0.76), 2.4, seed + 1)
    for d in (-1, 1):
        shape(c, [(x + d * 30 * s, y - 6 * s), (x + d * 62 * s, y - 14 * s), (x + d * 60 * s, y + 2 * s), (x + d * 30 * s, y + 8 * s)], (0.93, 0.88, 0.76), 2.2, seed + 2 + d)
    c.new_path(); c.set_source_rgb(0.3, 0.25, 0.2); c.arc(x, y, 9 * s, 0, 7); c.fill()


def s_open(c, t, u, dt, b, K):
    """Frame 1: the giant (see-through) Titanoboa coiled behind, head lowered right over today's sucuri, which looks up
    scared; TITANOBOA vs SUCURI big."""
    P.act(c, K, "anaconda", 470, 1260, 0.5, "scared", 300 + b, t=t, rise=0.5)
    lean = 40 * P.ease(min(1.0, dt / 0.8))
    tb(c, K, 150 + lean, 1270, 1.15, "smug", b, t=t, rise=0.95)
    P.versus(c, K, "TITANOBOA", "SUCURI", BROWN, GREEN, t, fit=980)


def s_offended(c, t, u, dt, b, K):
    """The sucuri shoots up tall (overshoot), offended, talking; the Titanoboa looks down at it."""
    tb(c, K, 120, 1270, 1.1, "smug", b, talk=False, t=t, rise=1.0)
    q = P.back_out(min(1.0, dt / 0.5))
    P.act(c, K, "anaconda", 470, 1260, 0.6, "angry", 300 + b, who="anaconda", t=t, rise=0.3 + 0.7 * q)
    tag(c, K, "FÓSSIL?!", 520, 640, 50, P.RED)


def s_time(c, t, u, dt, b, K):
    """Time tunnel: rings fly past while a year counter runs back to -60 MILHÕES; the Titanoboa swims in its hot jungle."""
    for k in range(7):
        r = ((k / 7 + t * 0.6) % 1) * 700
        c.new_path(); c.set_source_rgba(1, 0.9, 0.5, 0.25 * (1 - r / 700)); c.set_line_width(14); c.arc(360, 700, r, 0, 7); c.stroke()
    tb(c, K, 360, 1150, 0.8, "proud", b, talk=False, t=t, swim=True)
    n = int(60 * P.ease(min(1.0, u * 1.3)))
    tag(c, K, f"HÁ {n} MILHÕES DE ANOS", 360, 640, 36, P.RED)
    tag(c, K, "COLÔMBIA", 360, 1240, 40, INK)


def s_bones(c, t, u, dt, b, K):
    """A dig: a row of fossil vertebrae in the ground; a magnifier slides over them; a dotted snake outline appears above."""
    shape(c, [(-20, 1050), (740, 1030), (740, 1300), (-20, 1300)], (0.72, 0.58, 0.4), 3, 400 + b)
    for k in range(5):
        vertebra(c, 120 + k * 120, 1180 + 10 * math.sin(k), 1.0, 410 + 5 * k + b)
    mx = 100 + 520 * P.ease(u)
    c.new_path(); c.set_source_rgba(0.8, 0.95, 1, 0.35); c.arc(mx, 1150, 80, 0, 7); c.fill()
    line(c, ell(mx, 1150, 80, 80, 24), 7, 440 + b, closed=True)
    line(c, [(mx + 56, 1206), (mx + 120, 1280)], 14, 441 + b, (0.4, 0.3, 0.2))
    if u > 0.45:
        c.set_dash([18, 14])
        pts = [(60 + 30 * j, 900 - 40 * math.sin(j * 0.6 + 1)) for j in range(21)]
        c.set_source_rgba(0.5, 0.36, 0.2, 0.9); c.set_line_width(10); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke(); c.set_dash([])
        tag(c, K, "ESTIMATIVA", 360, 760, 48, P.RED)


def s_measure(c, t, u, dt, b, K):
    """The Titanoboa stretched out along a tape (13 m, estimated) next to today's sucuri stretched (9 m), talking."""
    tb(c, K, 330, 1000, 0.95, "proud", b, t=t, swim=True)
    P.act(c, K, "anaconda", 260, 1200, 0.66, "puzzled", 300 + b, t=t, swim=True)
    shape(c, [(20, 1250), (700, 1250), (700, 1280), (20, 1280)], (0.98, 0.85, 0.3), 2.4, 450 + b)
    for k in range(14):
        line(c, [(20 + k * 50, 1250), (20 + k * 50, 1262 if k % 2 else 1272)], 2, 460 + k)


def s_proud(c, t, u, dt, b, K):
    """Today's sucuri, proud on its coils in the Pantanal, talking; the giant's shadow falls over it at the end."""
    P.act(c, K, "anaconda", 300, 1250, 0.95, "proud", 300 + b, who="anaconda", t=t, rise=0.9)
    if u > 0.7:
        c.set_source_rgba(0.1, 0.08, 0.06, 0.25 * min(1.0, (u - 0.7) * 5)); c.rectangle(0, 0, K.W, K.H); c.fill()


def s_heat(c, t, u, dt, b, K):
    """Hot ancient jungle: a thermometer climbs past 30 °C; the Titanoboa basks, sweating a little (it needs the heat)."""
    tb(c, K, 330, 1250, 0.85, "calm", b, talk=False, t=t * 0.4, rise=0.6)
    shape(c, [(560, 620), (620, 620), (620, 1000), (560, 1000)], (0.98, 0.97, 0.94), 3, 470 + b)
    h = 330 * P.ease(min(1.0, u * 1.3))
    c.set_source_rgb(0.85, 0.18, 0.15); c.rectangle(572, 990 - h, 36, h); c.fill()
    c.new_path(); c.arc(590, 1030, 46, 0, 7); c.fill()
    tag(c, K, "30 °C+", 590, 590, 46, P.RED)


def s_family(c, t, u, dt, b, K):
    """Family photo: the Titanoboa (see-through) and the sucuri side by side under a sign BOIDAE, the Titanoboa talking."""
    tb(c, K, 170, 1260, 0.75, "happy", b, t=t, rise=0.8)
    P.act(c, K, "anaconda", 470, 1260, 0.6, "smug", 300 + b, t=t, rise=0.8)
    tag(c, K, "FAMÍLIA BOIDAE", 360, 640, 46, P.RED)
    tag(c, K, "(a das jiboias)", 360, 700, 34, INK)
    if (dt % 1.6) < 0.12:  # photo flash
        c.set_source_rgba(1, 1, 1, 0.6); c.paint()


def s_lunch(c, t, u, dt, b, K):
    """The sucuri slides to Zeca's lunch box and wraps its coils around it, talking; Zeca leans back, sad."""
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "gecko", 665, 1250, 0.55, "nervous", 150 + b, rot=0.1 * q)
    lunchbox(c, 450, 1180, 0.8, 480 + b)
    P.act(c, K, "anaconda", 300, 1260, 0.75, "smug", 300 + b, who="anaconda", t=t, wrap=(150, -140, 176, 120), flick=max(0, math.sin(t * 7)))
    if u > 0.6:
        P.boom(c, K, "MEU!", 450, 900, 70, -0.08, P.RED)


CFG = {
    "sign": "duel", "draw": "anaconda", "hab": "pantanal", "animal": "anaconda", "title": ["TITANOBOA vs SUCURI", "quem venceria?"],
    "verdict": ["VEREDITO: NÃO TEM", "elas nunca se encontram: 60 milhões de anos as separam"],
    "next": ["TREZE METROS, SÓ NO FÓSSIL", "a sucuri-verde de hoje chega a cerca de 9 m"],
    "overlays": {},
    "cards": [
        {"title": "TITANOBOA", "big": "EXTINTA", "small": "Colômbia, há cerca de 60 milhões de anos"},
        {"title": "ACHARAM SÓ", "big": "VÉRTEBRAS", "small": "tamanho estimado (Head et al., Nature 2009)"},
        {"title": "COMPRIMENTO", "rows": [("Titanoboa (estimativa)", "~13 m", 1.0, BROWN), ("Sucuri-verde (até)", "~9 m", 0.69, GREEN)]},
        {"title": "PESO", "rows": [("Titanoboa (estimativa)", "~1.135 kg", 1.0, BROWN), ("Sucuri-verde (até)", "~250 kg", 0.22, GREEN)]},
        {"title": "PRA VIVER, PRECISAVA DE", "big": "30 A 34 °C", "small": "de média anual (estimativa, Head et al. 2009)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_offended, "shake": 3},
        {"k": "zip", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "hab": "rainforest", "fn": s_time, "card": 0, "card_at": 0.6},
        {"k": "play", "hab": "pantanal", "fn": s_bones, "card": 1, "card_at": 0.7},
        {"k": "play", "hab": "rainforest", "fn": s_measure, "card": 2, "card_at": 0.3},
        {"k": "play", "hab": "pantanal", "fn": s_proud, "card": 3, "card_at": 0.35},
        {"k": "zip", "moods": ["nervous", "nervous"]},
        {"k": "play", "hab": "rainforest", "fn": s_heat, "card": 4, "card_at": 0.6},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_family},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_lunch},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

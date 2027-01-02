"""Direction for qv34-gato-odeia-agua-um-nadou-um-quilometro (Quem Venceria? #34, qua 06/01/2027 18:02). Formato "Quem você
escolheria?": onça-pintada, tigre ou leão para atravessar o rio (tema "Em alta" de 01/01, gato que nada; sem a onça-parda e
sem a notícia). Papel do Zeca "escolhe-o-publico": vira para a câmera e pergunta. Curiosidade: "Qual gato grande nadou 1,5 km
no escuro?", respondida no fim: o leão (2 irmãos, canal Kazinga, Uganda, fev/2024, drone térmico; Guinness; Braczkowski et
al., Ecology and Evolution 2024; nados de leão anteriores de 10 m a poucas centenas). Onça nada e mergulha atrás de jacaré
no Pantanal (Jaguar Identification Project / BBC Wildlife; Panthera); tigre nadador excelente (Smithsonian). Abre com a onça
pulando no rio, SPLASH (Aplicar já 1). Nada gráfico: a caça é só dita."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD = (0.55, 0.32, 0.05)


def water(c, K, t, b, y=1060, col=(0.28, 0.5, 0.6), a=0.85):
    c.set_source_rgba(col[0], col[1], col[2], a); c.rectangle(0, y, K.W, K.H - y); c.fill()
    pts = [(x, y + 6 * math.sin(x / 35 + t * 3)) for x in range(-20, K.W + 40, 30)]
    line(c, pts, 4, 990 + b, (0.85, 0.95, 1.0))


def splash(c, x, y, t, b, n=16, r=130):
    rr = random.Random(b + int(t * 12))
    for j in range(n):
        a = rr.uniform(3.3, 6.1)
        d = rr.uniform(20, r)
        c.new_path(); c.set_source_rgba(0.9, 0.97, 1.0, 0.9); c.arc(x + math.cos(a) * d, y + math.sin(a) * d, rr.uniform(6, 15), 0, 7); c.fill()


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "GATO ODEIA ÁGUA?", K.W / 2, y + 80, 58, GOLD)
    K.text(c, "QUAL NADOU 1,5 KM", K.W / 2, y + 150, 54, GOLD)
    K.text(c, "NO ESCURO?", K.W / 2, y + 222, 66, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (som + movimento): the jaguar leaps off the bank into the river, SPLASH!"""
    q = min(1.0, dt / 0.9)
    if q < 1.0:
        x = 120 + 260 * q
        y = 1010 - 180 * math.sin(math.pi * q) + 60 * q
        P.act(c, K, "jaguar", x, y, 0.55, "excited", 200 + b, who="jaguar", t=t, leap=True, rot=0.3 * (q - 0.5))
    else:
        P.act(c, K, "jaguar", 380 + 40 * (dt - 0.9), 1070, 0.55, "happy", 200 + b, who="jaguar", t=t, swim=True)
        splash(c, 400, 1070, t, b)
    water(c, K, t, b, 1070)
    P.boom(c, K, "SPLASH!", 470, 700, 64, 0.08, P.RED)
    question(c, K)


def s_swim(c, t, u, dt, b, K, name="jaguar", who=None, expr="proud", y=1060, bubbles=True):
    P.act(c, K, name, 120 + 300 * P.ease(u), y, 0.6, expr, 200 + b, who=who, t=t, swim=True)
    water(c, K, t, b, y)
    if bubbles:
        for k in range(6):
            ph = (t * 0.8 + k / 6) % 1
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); c.arc(80 + 300 * P.ease(u) + 20 * k, y + 160 - 120 * ph, 8, 0, 7); c.fill()


def s_jag(c, t, u, dt, b, K):
    """The jaguar swims across the Pantanal river, bubbles, a caiman's eyes far away (no hunt shown)."""
    P.act(c, K, "caiman", 600, 1060, 0.35, "scared", 300 + b, t=t, swim=True, flip=True)
    s_swim(c, t, u, dt, b, K, "jaguar", "jaguar")


def s_tiger(c, t, u, dt, b, K):
    """The tiger swims across an Indian forest river, laughing."""
    s_swim(c, t, u, dt, b, K, "tiger", "tiger", "smug")


def s_lion(c, t, u, dt, b, K):
    """The lion stands on the savanna bank, looking at the water with its nose up, offended."""
    P.act(c, K, "lion", 330, 1040, 0.7, "angry", 200 + b, who="lion", t=t)
    water(c, K, t, b, 1120, a=0.75)


def s_chart(c, t, u, dt, b, K):
    """A short blue bar (10 m to a few hundred m) on the bank, the lion beside it (card: nados de leão antes)."""
    shape(c, [(90, 1000), (90 + 160 * P.ease(min(1.0, dt / 1.2)), 1000), (90 + 160 * P.ease(min(1.0, dt / 1.2)), 1050), (90, 1050)], (0.3, 0.55, 0.9), 3, 750 + b)
    K.text(c, "ANTES", 170, 980, 32, INK)
    P.act(c, K, "lion", 520, 1120, 0.55, "calm", 200 + b, t=t)


def night(c, K, t, b):
    c.set_source_rgb(0.05, 0.07, 0.16); c.paint()
    rr = random.Random(3)
    for k in range(40):
        c.new_path(); c.set_source_rgba(1, 1, 0.9, 0.5 + 0.5 * math.sin(t * 2 + k)); c.arc(rr.uniform(0, K.W), rr.uniform(560, 900), 2.2, 0, 7); c.fill()
    c.set_source_rgb(0.06, 0.14, 0.1); c.rectangle(0, 930, K.W, 60); c.fill()
    c.set_source_rgb(0.06, 0.14, 0.1); c.rectangle(0, 1220, K.W, 60); c.fill()


def drone(c, K, t, x, y, b):
    line(c, [(x - 60, y), (x + 60, y)], 6, 760 + b, (0.8, 0.8, 0.85))
    for sx in (-60, 60):
        line(c, [(x + sx - 30, y - 12 + 3 * math.sin(t * 40)), (x + sx + 30, y - 12 - 3 * math.sin(t * 40))], 3, 761 + b, (0.9, 0.9, 0.95))
    shape(c, ell(x, y + 8, 26, 16, 14), (0.3, 0.3, 0.35), 2, 762 + b)
    c.new_path(); c.set_source_rgba(1, 0.4, 0.2, 0.9 if (t * 2) % 1 < 0.5 else 0.2); c.arc(x, y + 20, 6, 0, 7); c.fill()


def s_night(c, t, u, dt, b, K, rec=False):
    """Night, the Kazinga channel: two lions swim side by side (warm thermal glow), a drone above with a blinking light."""
    night(c, K, t, b)
    for k, (x0, yy) in enumerate(((120, 1000), (10, 1070))):
        x = x0 + 330 * P.ease(u)
        c.new_path(); c.set_source_rgba(1, 0.55, 0.2, 0.35); c.arc(x + 40, yy - 90, 110, 0, 7); c.fill()
        P.act(c, K, "lion", x, yy, 0.5, "proud" if rec else "calm", 200 + b + 10 * k, t=t, swim=True)
    water(c, K, t, b, 1050, col=(0.08, 0.16, 0.3), a=0.7)
    drone(c, K, t, 560, 640 if not rec else 880, b)
    if rec:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 720, K.W, 100); c.fill()
        K.text(c, "UGANDA, FEV/2024", K.W / 2, 788, 44, P.RED)


def s_record(c, t, u, dt, b, K):
    s_night(c, t, u, dt, b, K, rec=True)


def s_three(c, t, u, dt, b, K):
    """Zeca's choice card: the three swimmers side by side, numbers 1 2 3 popping."""
    for k, (nm, x) in enumerate((("jaguar", 140), ("tiger", 370), ("lion", 600))):
        P.act(c, K, nm, x, 1080, 0.34, "happy", 200 + b + 10 * k, t=t + k, swim=True)
        q = P.back_out((dt - 0.3 - 0.3 * k) / 0.3)
        if q > 0:
            c.save(); c.translate(x, 860); c.scale(q, q)
            c.new_path(); c.set_source_rgb(0.98, 0.95, 0.85); c.arc(0, 0, 48, 0, 7); c.fill()
            K.text(c, ("ONÇA", "TIGRE", "LEÃO")[k], 0, 12, 30, P.RED)
            c.restore(); c.new_path()
    water(c, K, t, b, 1080)


def s_end(c, t, u, dt, b, K):
    """Loop: the jaguar jumps in again, SPLASH, racing the other two."""
    P.act(c, K, "lion", 60 + 60 * P.ease(u), 1010, 0.4, "calm", 210 + b, t=t, swim=True)
    P.act(c, K, "tiger", 220 + 80 * P.ease(u), 1050, 0.42, "smug", 220 + b, t=t, swim=True)
    P.act(c, K, "jaguar", 380 + 120 * P.ease(u), 1100, 0.5, "excited", 200 + b, who="jaguar", t=t, swim=True)
    water(c, K, t, b, 1110, a=0.6)
    splash(c, 420 + 120 * P.ease(u), 1100, t, b, 10, 90)
    P.boom(c, K, "SPLASH!", 460, 760, 60, 0.08, P.RED)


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


def ov_qual(c, t, dt, b, K):
    _bubble(c, K, dt, "1,5 KM NO ESCURO:", "QUAL GATO?")


def ov_palpite(c, t, dt, b, K):
    _bubble(c, K, dt, "PALPITE DO CORUJÃO:", "A ONÇA", INK)


def ov_leao(c, t, dt, b, K):
    _bubble(c, K, dt, "E O LEÃO?", "FOGE DA ÁGUA?")


def ov_voce(c, t, dt, b, K):
    _bubble(c, K, dt, "E VOCÊ?", "ONÇA, TIGRE OU LEÃO?")


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["GATOS QUE NADAM", "onça, tigre ou leão?"],
    "verdict": ["FOI O LEÃO!", "~1,5 km à noite, em Uganda"],
    "next": ["SPLASH!", "quem chega primeiro?"],
    "overlays": {"qual": ov_qual, "palpite": ov_palpite, "leao": ov_leao, "voce": ov_voce},
    "cards": [
        {"title": "ONÇA-PINTADA", "big": "NADA E MERGULHA", "small": "atrás de jacaré, no Pantanal (Jaguar ID Project, BBC Wildlife)"},
        {"title": "TIGRE", "big": "NADADOR EXCELENTE", "small": "há relatos de caça na água (Smithsonian's National Zoo)"},
        {"title": "NADOS DE LEÃO, ANTES", "big": "10 M A ~200 M", "small": "Braczkowski et al., Ecology and Evolution, 2024"},
        {"title": "2 LEÕES, CANAL KAZINGA", "big": "~1,5 KM À NOITE", "small": "filmados por drone (Guinness; Ecology and Evolution, 2024)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "qual"},
        {"k": "hoot", "moods": ["smug", "neutral"], "ov": "palpite"},
        {"k": "play", "fn": s_jag, "card": 0, "card_at": 0.3},
        {"k": "play", "fn": s_tiger, "hab": "teak", "card": 1, "card_at": 0.4},
        {"k": "zip", "moods": ["neutral", "sarcastic"], "ov": "leao"},
        {"k": "play", "fn": s_lion, "hab": "savanna"},
        {"k": "play", "fn": s_chart, "hab": "savanna", "card": 2, "card_at": 0.35},
        {"k": "play", "fn": s_night},
        {"k": "play", "fn": s_record, "card": 3, "card_at": 0.3},
        {"k": "zipx", "moods": ["happy", "excited"], "ov": "voce"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

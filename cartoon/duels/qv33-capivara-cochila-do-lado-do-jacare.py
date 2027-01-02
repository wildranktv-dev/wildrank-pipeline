"""Direction for qv33-capivara-cochila-do-lado-do-jacare (Quem Venceria? #33, qua 06/01/2027 12:02). Duelo brasileiro:
capivara x jacaré-do-pantanal. Papel do Zeca "sem-aposta": chuta medo, amizade e preguiça. Curiosidade: "Por que o jacaré
não come a capivara do lado dele?", respondida no fim. Fatos: capivara = maior roedor do mundo, 27-79 kg, nada muito bem
(San Diego Zoo); o estômago de 196 jacarés do Pantanal tinha principalmente insetos e peixes (Santos et al., Herpetological
Journal 1996). Abre com o jacaré dando o bote no ar (NHAC!) do lado da capivara que cochila (Aplicar já 1). Nada gráfico."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN = (0.12, 0.36, 0.2)


def water(c, K, t, b, y=1060):
    """Front water band over the swimming animals (the pantanal bank line is ~1010)."""
    c.set_source_rgba(0.28, 0.5, 0.6, 0.85); c.rectangle(0, y, K.W, K.H - y); c.fill()
    pts = [(x, y + 6 * math.sin(x / 35 + t * 3)) for x in range(-20, K.W + 40, 30)]
    line(c, pts, 4, 990 + b, (0.85, 0.95, 1.0))


def zzz(c, K, t, x, y):
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        K.text(c, "z", x + 30 * k + 20 * ph, y - 80 * ph - 30 * k, 30 + 12 * k, (0.3, 0.3, 0.45))


def question(c, K, y=250):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "POR QUE O JACARÉ", K.W / 2, y + 80, 56, GREEN)
    K.text(c, "NÃO COME A", K.W / 2, y + 150, 56, GREEN)
    K.text(c, "CAPIVARA?", K.W / 2, y + 222, 66, P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (ameaça + som): the caiman lunges out of the water snapping the air beside the napping capybara. NHAC!"""
    q = P.back_out(min(1.0, dt / 0.5))
    P.act(c, K, "capybara", 470, 1120, 0.7, "calm", 200 + b, t=t)
    zzz(c, K, t, 580, 880)
    jaw = 0.9 if (dt < 0.6 or (t * 3) % 1 < 0.4) else 0.1
    P.act(c, K, "caiman", 60 + 110 * q, 1180, 0.62, "angry", 300 + b, who="caiman", t=t, jaw=jaw, rot=-0.12 * q)
    water(c, K, t, b, 1170)
    P.boom(c, K, "NHAC!", 260, 700, 70, -0.1, P.RED)
    question(c, K)


def s_nap(c, t, u, dt, b, K):
    """The capybara lying calm on the bank, eyes half shut, the caiman grumbling in the water behind."""
    P.act(c, K, "caiman", 160, 1060, 0.55, "angry", 300 + b, t=t, swim=True)
    P.act(c, K, "capybara", 430, 1120, 0.85, "smug", 200 + b, who="capybara", t=t)
    zzz(c, K, t, 560, 820)


def s_scale(c, t, u, dt, b, K):
    """The capybara on a big scale; the needle swings up (card: até ~79 kg)."""
    shape(c, [(170, 1110), (560, 1110), (560, 1170), (170, 1170)], (0.75, 0.75, 0.78), 3, 700 + b)
    shape(c, ell(365, 1240, 70, 50, 20), (0.95, 0.95, 0.92), 3, 701 + b)
    a = -2.6 + 1.9 * P.ease(min(1.0, dt / 1.2)) + 0.05 * math.sin(t * 9)
    line(c, [(365, 1255), (365 + 50 * math.cos(a), 1255 + 50 * math.sin(a))], 5, 702 + b, P.RED)
    P.act(c, K, "capybara", 360, 1110, 0.75, "proud", 200 + b, t=t)


def s_jaw(c, t, u, dt, b, K):
    """Close: the caiman opens its long jaws wide, showing off (no prey anywhere)."""
    jaw = 0.5 + 0.5 * abs(math.sin(t * 3))
    P.act(c, K, "caiman", 260, 1130, 1.0, "smug", 300 + b, who="caiman", t=t, jaw=jaw)
    P.boom(c, K, "GRANDE!", 520, 760, 56, 0.08, P.RED)


def s_study(c, t, u, dt, b, K):
    """A clipboard over the river: 196 JACARÉS, a tally filling up; the caiman peeks in the water (card: o estudo)."""
    P.act(c, K, "caiman", 480, 1060, 0.5, "scared", 300 + b, t=t, swim=True)
    water(c, K, t, b, 1080)
    shape(c, [(70, 640), (380, 640), (380, 1040), (70, 1040)], (0.98, 0.97, 0.92), 3, 710 + b)
    shape(c, [(170, 620), (280, 620), (280, 660), (170, 660)], (0.5, 0.5, 0.55), 2, 711 + b)
    n = int(20 * P.ease(min(1.0, dt / 2.5)))
    for k in range(n):
        x = 110 + (k % 5) * 50; y = 720 + (k // 5) * 70
        for j in range(4):
            line(c, [(x + j * 8, y), (x + j * 8, y + 40)], 3, 720 + b + k * 5 + j)
        line(c, [(x - 6, y + 34), (x + 32, y + 6)], 3, 725 + b + k * 5)
    K.text(c, "196", 225, 1010, 44, P.RED)


def s_menu(c, t, u, dt, b, K):
    """The caiman in front of a chalk menu: INSETO and PEIXE; the capybara passes far behind (card: o que mais comem)."""
    shape(c, [(360, 640), (680, 640), (680, 980), (360, 980)], (0.18, 0.24, 0.2), 4, 730 + b)
    K.text(c, "CARDÁPIO", 520, 700, 38, (1, 1, 0.9))
    if dt > 0.5:
        K.text(c, "INSETO", 520, 800, 50, (1, 0.9, 0.5))
    if dt > 1.0:
        K.text(c, "PEIXE", 520, 880, 50, (1, 0.9, 0.5))
    if dt > 1.6:
        K.text(c, "capivara? não", 520, 950, 30, (0.85, 0.85, 0.8))
    P.act(c, K, "caiman", 120, 1130, 0.6, "happy", 300 + b, t=t)


def s_swim(c, t, u, dt, b, K):
    """The capybara swims off fast past the caiman, only the top of its head out (card: nada muito bem)."""
    P.act(c, K, "caiman", 540, 1060, 0.55, "scared", 300 + b, t=t, swim=True, flip=True)
    P.act(c, K, "capybara", 120 + 260 * P.ease(u), 1060, 0.8, "smug", 200 + b, who="capybara", t=t, swim=True)
    water(c, K, t, b, 1080)
    for k in range(4):
        line(c, [(60 + 260 * P.ease(u) - 40 * k, 1090 + 8 * k), (20 + 260 * P.ease(u) - 40 * k, 1090 + 8 * k)], 3, 740 + b + k, (1, 1, 1))


def s_end(c, t, u, dt, b, K):
    """Loop: the caiman snaps half-heartedly at a little fish (NHAC...), the capybara still asleep."""
    P.act(c, K, "capybara", 500, 1120, 0.7, "calm", 200 + b, t=t)
    zzz(c, K, t, 600, 880)
    jaw = 0.6 if (t * 2) % 1 < 0.3 else 0.1
    P.act(c, K, "caiman", 160, 1180, 0.62, "sad", 300 + b, who="caiman", t=t, jaw=jaw)
    water(c, K, t, b, 1170)
    fy = 1160 - 120 * abs(math.sin(t * 2.5))
    P.act(c, K, "piranha", 330, fy, 0.25, "scared", 400 + b, t=t, flip=True)
    P.boom(c, K, "nhac...", 250, 760, 44, -0.08, P.RED)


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


def ov_porque(c, t, dt, b, K):
    _bubble(c, K, dt, "DO LADO DELE", "E NÃO COME?")


def ov_chute(c, t, dt, b, K):
    _bubble(c, K, dt, "MEDO? AMIZADE?", "PREGUIÇA?", INK)


def ov_barriga(c, t, dt, b, K):
    _bubble(c, K, dt, "O QUE TINHA", "NA BARRIGA?")


def ov_segredo(c, t, dt, b, K):
    _bubble(c, K, dt, "GRANDE DEMAIS", "PRO CARDÁPIO!")


CFG = {
    "sign": "duel", "draw": "capybara", "hab": "pantanal", "animal": "capybara", "title": ["CAPIVARA x JACARÉ", "por que ele não come?"],
    "verdict": ["GRANDE DEMAIS", "pro cardápio do jacaré"],
    "next": ["NHAC... PEIXINHO DE NOVO", "e a capivara segue cochilando"],
    "overlays": {"porque": ov_porque, "chute": ov_chute, "barriga": ov_barriga, "segredo": ov_segredo},
    "cards": [
        {"title": "O MAIOR ROEDOR DO MUNDO", "big": "ATÉ ~79 KG", "small": "de 27 a 79 kg (San Diego Zoo Wildlife Alliance)"},
        {"title": "ESTÔMAGO DE", "big": "196 JACARÉS", "small": "do Pantanal (Santos et al., Herpetological Journal, 1996)"},
        {"title": "O QUE MAIS COMIAM", "big": "INSETO E PEIXE", "small": "Santos et al., Herpetological Journal, 1996"},
        {"title": "A CAPIVARA", "big": "NADA MUITO BEM", "small": "e fica até 5 min debaixo d'água (San Diego Zoo)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "porque"},
        {"k": "play", "fn": s_nap},
        {"k": "play", "fn": s_scale, "card": 0, "card_at": 0.35},
        {"k": "play", "fn": s_jaw, "shake": 2},
        {"k": "zip", "moods": ["neutral", "excited"], "ov": "chute"},
        {"k": "play", "fn": s_study, "card": 1, "card_at": 0.5},
        {"k": "zip", "moods": ["curious", "excited"], "ov": "barriga"},
        {"k": "play", "fn": s_menu, "card": 2, "card_at": 0.55},
        {"k": "play", "fn": s_swim, "card": 3, "card_at": 0.45},
        {"k": "zipx", "moods": ["happy", "excited"], "ov": "segredo"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

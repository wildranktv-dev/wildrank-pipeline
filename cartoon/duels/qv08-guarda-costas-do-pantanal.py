"""Direction for qv08-guarda-costas-do-pantanal (Quem Venceria? #8, 24/12/2026 18:00; formato extra "Quem você
escolheria?"): entrevista de emprego de guarda-costas no Pantanal, à noitinha. Abre com o final (exp: abertura-bicho,
tipo "o final primeiro"): a sucuri já se enrola na lancheira do Zeca e "aceita o emprego, depois do almoço". Os três
candidatos passam na frente de uma placa "VAGA: GUARDA-COSTAS": a onça mostra a mordida, o jacaré guarda o ninho, a
sucuri se ergue a 9 m; o Zeca contrata a sucuri; ela come o lanche e dorme no serviço. Fim: o Corujão pergunta a quem
assiste quem ela chamaria (fala ao público; a anterior foi no qv05)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, GREEN, OLIVE = (0.62, 0.38, 0.1), (0.25, 0.42, 0.12), (0.3, 0.36, 0.16)


def lunchbox(c, x, y, s, seed, rot=0.0, open_=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    if open_:
        shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 90 * s, y - 230 * s), (x - 130 * s, y - 230 * s)], (0.8, 0.22, 0.2), 3, seed + 3)
    else:
        line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)
        shape(c, ell(x, y - 80 * s, 34 * s, 22 * s, 14), (1, 0.9, 0.4), 2, seed + 2)
    c.restore(); c.new_path()


def sign(c, K, x, y, seed):
    """A wooden board on a post: VAGA: GUARDA-COSTAS."""
    line(c, [(x, y), (x, y + 300)], 16, seed, (0.45, 0.3, 0.16))
    shape(c, [(x - 250, y - 90), (x + 250, y - 90), (x + 250, y + 40), (x - 250, y + 40)], (0.82, 0.64, 0.4), 4, seed + 1)
    K.text(c, "VAGA:", x, y - 34, 40, P.RED)
    K.text(c, "GUARDA-COSTAS", x, y + 20, 44, INK)


def title3(c, K, t):
    """First frame title for the 3-way format: the three names and the question."""
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 300, K.W, 230); c.fill()
    K.text(c, "ONÇA, SUCURI", K.W / 2, 390, 84, GOLD)
    K.text(c, "OU JACARÉ?", K.W / 2, 488, 84, GREEN)


def zzz(c, K, x, y, t):
    for k in range(3):
        yy = y - ((t * 70 + k * 60) % 180)
        K.text(c, "Z", x + 40 * k, yy, 46 + 12 * k, (0.3, 0.3, 0.6))


def s_open(c, t, u, dt, b, K):
    """Frame 1: the sucuri has already coiled around Zeca's lunch box; the jaguar and the caiman look on."""
    P.act(c, K, "jaguar", 110, 1130, 0.38, "puzzled", 120 + b, t=t)
    P.act(c, K, "caiman", 470, 860, 0.42, "smug", 180 + b, t=t, flip=True, swim=True)
    lunchbox(c, 430, 1130, 1.1, 300 + b)
    P.act(c, K, "anaconda", 330, 1250, 1.0, "smug", 170 + b, who="anaconda", t=t, wrap=(100, -170, 240, 165), flick=max(0, math.sin(t * 7)))
    title3(c, K, t)


def s_zeca(c, t, u, dt, b, K):
    """Zeca runs in hugging his lunch box, looking over his shoulder at the dark."""
    q = P.ease(min(1, dt / 0.8))
    a = dt * 12
    x = -100 + 420 * q
    P.act(c, K, "gecko", x, 1250 - 30 * abs(math.sin(a)) * (q < 1), 0.95, "nervous", 150 + b, who="zip", rot=0.1 * math.sin(a) * (q < 1))
    lunchbox(c, x + 120, 1150, 0.45, 300 + b)
    for k in range(2):  # eyes glowing in the dark grass behind
        c.new_path(); c.set_source_rgba(1, 0.9, 0.3, 0.8 * (0.5 + 0.5 * math.sin(t * 3 + k))); c.arc(560 + 30 * k, 980, 9, 0, 7); c.fill()


def s_line(c, t, u, dt, b, K):
    """The three candidates line up next to the sign; Zeca the interviewer with a clipboard."""
    sign(c, K, 360, 700, 400 + b)
    P.act(c, K, "jaguar", 130, 1250, 0.4, "smug", 120 + b, t=t)
    P.act(c, K, "anaconda", 370, 1250, 0.55, "smug", 170 + b, t=t, rise=0.8)
    P.act(c, K, "caiman", 600, 1250, 0.38, "smug", 180 + b, t=t, flip=True)


def s_bite(c, t, u, dt, b, K):
    """The jaguar steps forward and shows the bite: a big snap with a squash."""
    q = P.back_out(dt / 0.4)
    P.act(c, K, "jaguar", 200 + 80 * q, 1250, 0.9, "hunt" if (dt % 1.2) < 0.4 else "proud", 120 + b, who="jaguar", t=t,
          rot=-0.06 * q, sq=0.1 * max(0, 1 - abs(dt - 0.4) / 0.12))
    if 0.3 < dt < 1.4:
        P.boom(c, K, "NHAC!", 520, 760, 90, 0.1)


def s_diet(c, t, u, dt, b, K):
    """Menu board: a caiman and a sucuri peek nervously from behind a tree while the jaguar licks its lips."""
    line(c, [(560, K.H), (570, 0)], 150, 410 + b, INK); line(c, [(560, K.H), (570, 0)], 140, 411 + b, (0.34, 0.27, 0.2))
    P.act(c, K, "caiman", 620, 1250, 0.4, "scared", 180 + b, t=t, flip=True, tear=True)
    P.act(c, K, "anaconda", 640, 1010, 0.45, "scared", 170 + b, t=t, flip=True, rise=0.6)
    P.act(c, K, "jaguar", 230, 1250, 0.7, "smug", 120 + b, t=t)


def nest(c, x, y, seed, n=5):
    shape(c, smooth([(x - 150, y), (x - 120, y - 70), (x, y - 100), (x + 120, y - 70), (x + 150, y)], 4), (0.55, 0.44, 0.26), 4, seed)
    for k in range(n):
        shape(c, ell(x - 70 + 35 * k, y - 60 - 10 * (k % 2), 18, 24, 14), (0.98, 0.96, 0.9), 2.5, seed + 1 + k)


def s_guard(c, t, u, dt, b, K):
    """The caiman curls around her nest of eggs, chin up, guarding it."""
    nest(c, 170, 1240, 420 + b)
    P.act(c, K, "caiman", 330, 1250, 0.66, "proud", 180 + b, who="caiman", t=t)


def s_guard2(c, t, u, dt, b, K):
    """Close on the nest: one egg wobbles; the caiman glances down, tender."""
    P.act(c, K, "caiman", 300, 1140, 0.5, "smug", 180 + b, t=t)
    nest(c, 360, 1250, 420 + b)


def s_tall(c, t, u, dt, b, K):
    """The sucuri rises up to full height with a 9 m ruler next to her."""
    q = P.back_out(dt / 0.6)
    P.act(c, K, "anaconda", 260, 1250, 1.0, "proud", 170 + b, who="anaconda", t=t, rise=0.2 + 0.8 * q, sq=0.1 * max(0, 1 - abs(dt - 0.6) / 0.15))
    x = 620
    shape(c, [(x, 700), (x + 44, 700), (x + 44, 1250), (x, 1250)], (1, 0.85, 0.35), 3, 430 + b)
    for k in range(1, 10):
        line(c, [(x, 700 + 61 * k), (x + (28 if k % 2 == 0 else 16), 700 + 61 * k)], 3, 431 + k)
    K.text(c, "9 m", x + 22, 670, 50, P.RED)


def s_hire(c, t, u, dt, b, K):
    """Zeca shakes the sucuri's tail tip and hands her the lunch box."""
    q = P.back_out(dt / 0.5)
    P.act(c, K, "anaconda", 230, 1250, 0.8, "smug", 170 + b, t=t, rise=0.7)
    P.act(c, K, "gecko", 560, 1250, 0.85, "happy", 150 + b, who="zip", rot=-0.08 * q, sq=0.08 * max(0, 1 - abs(dt - 0.5) / 0.15))
    lunchbox(c, 450 - 60 * q, 1150, 0.45, 300 + b)
    K.text(c, "CONTRATADA!", 360, 720, 70, P.RED)


def s_coil(c, t, u, dt, b, K):
    """The sucuri coils around the lunch box... the lid pops open: empty. Her eyelids droop."""
    lunchbox(c, 430, 1130, 1.1, 300 + b, open_=u > 0.5)
    P.act(c, K, "anaconda", 330, 1250, 1.0, "smug", 170 + b, t=t, wrap=(100, -170, 240, 165))
    if u > 0.5:
        K.text(c, "VAZIA", 470, 860, 56, P.RED)


def s_sleep(c, t, u, dt, b, K):
    """She yawns and falls asleep wrapped around the empty box: Zzz."""
    lunchbox(c, 430, 1130, 1.1, 300 + b, open_=True)
    P.act(c, K, "anaconda", 330, 1250, 1.0, "smug", 170 + b, who="anaconda", t=t, wrap=(100, -170, 240, 165))
    zzz(c, K, 200, 930, t)


def s_cry(c, t, u, dt, b, K):
    """Zeca stamps and cries next to the snoring sucuri; the jaguar and the caiman shrug in the back."""
    P.act(c, K, "jaguar", 120, 1000, 0.36, "smug", 120 + b, t=t)
    P.act(c, K, "caiman", 600, 1010, 0.34, "smug", 180 + b, t=t, flip=True)
    P.act(c, K, "anaconda", 190, 1250, 0.6, "smug", 170 + b, t=t, rise=0.15)
    lunchbox(c, 300, 1250, 0.45, 300 + b, open_=True)
    zzz(c, K, 120, 1000, t)
    a = dt * 9
    P.act(c, K, "gecko", 480, 1250 - 30 * abs(math.sin(a)), 0.95, "shout", 150 + b, who="zip", rot=0.12 * math.sin(a))


def ov_pick(c, t, dt, b, K):
    """The three choices pop in one by one while the Corujão asks the audience."""
    names = (("ONÇA", GOLD), ("SUCURI", GREEN), ("JACARÉ", OLIVE))
    for k, (nm, col) in enumerate(names):
        q = P.back_out((dt - 0.6 - 0.5 * k) / 0.3)
        if q <= 0:
            continue
        x = 130 + 230 * k
        c.save(); c.translate(x, 470); c.scale(q, q)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(-105, -55, 210, 110); c.fill()
        line(c, [(-105, -55), (105, -55), (105, 55), (-105, 55)], 4, 520 + k + b, col, closed=True)
        K.text(c, nm, 0, 16, 44, col)
        c.restore(); c.new_path()


CFG = {
    "sign": "duel", "draw": "anaconda", "hab": "pantanal_dusk", "animal": "anaconda", "title": ["ONÇA, SUCURI OU JACARÉ?", "quem você escolheria?"],
    "verdict": ["QUEM VOCÊ CHAMARIA?", "onça, sucuri ou jacaré"],
    "next": ["QUEM VOCÊ CHAMARIA?", "onça, sucuri ou jacaré"],
    "overlays": {"pick": ov_pick},
    "cards": [
        {"title": "MORDIDA DA ONÇA", "big": "A MAIS FORTE", "small": "dos felinos selvagens, para o tamanho (Panthera)"},
        {"title": "NO CARDÁPIO DA ONÇA", "big": "JACARÉ E SUCURI", "small": "Panthera"},
        {"title": "JACARÉ-DO-PANTANAL", "big": "A FÊMEA VIGIA", "small": "o ninho depois de botar os ovos (Animal Diversity Web)"},
        {"title": "SUCURI-VERDE", "big": "ATÉ ~9 m", "small": "e 250 kg (Smithsonian's National Zoo)"},
        {"title": "A SUCURI COME", "big": "A CADA POUCAS SEMANAS", "small": "metabolismo lento (Smithsonian's National Zoo)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal_dusk", "fn": s_open},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_zeca},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_line},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_bite, "card": 0, "card_at": 0.45, "shake": 5},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_diet, "card": 1, "card_at": 0.3},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_guard},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_guard2, "card": 2, "card_at": 0.2},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_tall, "card": 3, "card_at": 0.55},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_hire},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_coil, "card": 4, "card_at": 0.3},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_sleep},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_cry},
        {"k": "hoot", "moods": ["curious", "nervous"], "ov": "pick"},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 12, ())

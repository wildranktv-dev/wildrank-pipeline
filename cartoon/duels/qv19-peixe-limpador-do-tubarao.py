"""Direction for qv19-peixe-limpador-do-tubarao (Quem Venceria? #19, 30/12/2026 12:02). Formato "curiosidade de um bicho
só" (o bodião-limpador), papel do Zeca "sem-aposta" (regra SEM FÓRMULA, dono 25/12/2026 23:36): ele chuta uma resposta
errada e depois traz o fato do Brasil. Curiosidade: "Por que o tubarão não come esse peixinho de 10 centímetros?", só
respondida na penúltima fala (ele é o médico do recife: tira ~1.200 parasitas por dia; Grutter 1996). Abre com SUSTO (o
qv18 abriu com fato estranho): o tubarão-raposa abre a boca na frente do peixinho, com a pergunta grande na tela. Fatos:
tubarões-raposa visitam estações de limpeza nas Filipinas (Oliver et al., PLoS ONE 2011); limpadores beliscam parasitas
do corpo e da boca de peixes grandes (UT Marine Science Institute); ~2.300 peixes atendidos por dia (Grutter, MEPS 1996);
passou no teste do espelho (Kohda et al., PLOS Biology 2019); Elacatinus figaro, limpador que só existe no Brasil e é
vulnerável (Marine Biodiversity Records; IUCN via FishBase). Final: a última fala do tubarão volta à primeira ("consulta").
Sem onça, sem lanche, sem aposta, sem fala ao público."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, INK  # noqa: E402

TEAL = (0.1, 0.35, 0.5)


def question(c, K, y=300):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 240); c.fill()
    K.text(c, "POR QUE O TUBARÃO", K.W / 2, y + 78, 62, TEAL)
    K.text(c, "NÃO COME ESSE", K.W / 2, y + 148, 62, TEAL)
    K.text(c, "PEIXINHO?", K.W / 2, y + 214, 56, P.RED)


def bubbles(c, x, y0, t, n=6):
    for k in range(n):
        y = y0 - ((t * 120 + k * 60) % 420)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3); c.arc(x + 20 * math.sin(t * 2 + k), y, 5 + k % 3 * 3, 0, 7); c.stroke()


def s_open(c, t, u, dt, b, K):
    """Frame 1 (susto): the thresher shark glides in from the left and opens its mouth right in front of the tiny cleaner;
    the question big on screen."""
    q = P.ease(min(1.0, dt / 1.2))
    P.act(c, K, "thresher", 250 + 110 * q, 1080, 0.44, "smug", 200 + b, who="thresher", t=t)
    P.act(c, K, "cleaner", 620, 990 + 8 * math.sin(t * 5), 0.42, "scared" if dt < 1.6 else "happy", 300 + b, who="cleaner", t=t)
    question(c, K)


def s_close_fish(expr, who_expr="scared"):
    def fn(c, t, u, dt, b, K):
        """Close: the cleaner hovers by the shark's gills; the shark holds still, eyes half shut."""
        P.act(c, K, "thresher", 150, 1150, 0.85, "calm", 200 + b, who="thresher", t=t)
        P.act(c, K, "cleaner", 250 + 30 * math.sin(t * 3), 1030, 0.5, expr, 300 + b, who="cleaner", t=t)
    return fn


def s_gills(c, t, u, dt, b, K):
    """The cleaner pecks along the gill slits (little 'tic' marks), the shark relaxed; the cleaning-station card."""
    P.act(c, K, "thresher", 120, 1180, 0.9, "calm", 200 + b, who="thresher", t=t)
    x = 230 - 90 * P.ease(u)
    P.act(c, K, "cleaner", x, 1040 + 6 * math.sin(t * 14), 0.45, "happy", 300 + b, rot=-0.15 * math.sin(t * 14), t=t)
    if (t * 4) % 1 < 0.5:
        P.boom(c, K, "tic!", x + 120, 960, 40, -0.1, P.RED)


def s_mouth(c, t, u, dt, b, K):
    """The grouper gapes; the cleaner swims INTO its mouth (overshoot) and talks from inside."""
    P.act(c, K, "grouper", 260, 1150, 0.9, "calm", 200 + b, gape=1.0, t=t)
    q = P.back_out(min(1.0, dt / 1.0))
    P.act(c, K, "cleaner", 700 - 170 * q, 1000 + 30 * q, 0.42, "smug", 300 + b, who="cleaner", flip=True, t=t)


def s_out(c, t, u, dt, b, K):
    """The cleaner pops back out of the grouper's mouth with a SPLASH of bubbles; Zeca (inset) shouts."""
    P.act(c, K, "grouper", 260, 1150, 0.9, "happy", 200 + b, gape=max(0.0, 1 - dt / 0.8), t=t)
    q = P.back_out(min(1.0, max(0.0, dt - 0.7) / 0.6))
    P.act(c, K, "cleaner", 520 + 140 * q, 1000 - 40 * q, 0.42, "happy", 300 + b, t=t)
    bubbles(c, 560, 1000, t, 8)
    if dt > 0.7:
        P.boom(c, K, "SAIU!", 520, 760, 90, -0.06, P.RED)
    P.act(c, K, "gecko", 600, 1260, 0.5, "shout", 150 + b, who="zip", rot=0.05 * math.sin(t * 9))


def s_queue(c, t, u, dt, b, K):
    """A line of fish (grouper, the shark, more groupers) waits at the cleaning station with ticket numbers; the counter
    rolls up to 2.300."""
    for k in range(3):
        x = 640 - k * 250 + 30 * P.ease(u)
        P.act(c, K, "grouper" if k != 1 else "thresher", x, 1240 - k * 30, 0.34 if k != 1 else 0.32, "calm", 400 + 10 * k + b, t=t)
        c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(x - 40, 1000 - k * 30, 80, 46); c.fill()
        K.text(c, f"{2297 + k}", x, 1034 - k * 30, 30, INK)
    P.act(c, K, "cleaner", 620, 830, 0.4, "happy", 300 + b, rot=-0.1, t=t)
    n = int(2300 * P.ease(min(1.0, u * 1.3)))
    K.text(c, f"{n:,}".replace(",", "."), K.W / 2, 700, 84, P.RED)
    K.text(c, "peixes por dia", K.W / 2, 760, 40, INK)


def s_mirror(c, t, u, dt, b, K):
    """The cleaner in front of a mirror on the reef: its reflection; a mark on its throat; it scrapes the mark on a rock."""
    shape(c, [(380, 640), (680, 640), (680, 1150), (380, 1150)], (0.75, 0.88, 0.95), 5, 500 + b)
    c.set_source_rgba(1, 1, 1, 0.35); c.move_to(420, 680); c.line_to(480, 680); c.line_to(400, 800); c.close_path(); c.fill()
    P.act(c, K, "cleaner", 230, 930, 0.6, "curious" if u < 0.5 else "scared", 300 + b, t=t)
    P.act(c, K, "cleaner", 560, 930, 0.6, "curious" if u < 0.5 else "scared", 300 + b, flip=True, t=t)
    shape(c, ell(300, 912, 16, 13, 12), (0.5, 0.28, 0.12), 2, 510 + b)  # the mark on the throat
    shape(c, ell(490, 912, 16, 13, 12), (0.5, 0.28, 0.12), 2, 511 + b)
    if u > 0.4:
        P.boom(c, K, "SOU EU?!", 360, 1260, 64, -0.04, P.RED)


def s_brazil(c, t, u, dt, b, K):
    """Brazilian reef: Zeca with a tiny flag next to a small goby-like cleaner (drawn with the same rig, smaller)."""
    P.act(c, K, "cleaner", 470, 1010 + 6 * math.sin(t * 6), 0.3, "happy", 300 + b, t=t)
    shape(c, [(150, 860), (300, 860), (300, 960), (150, 960)], (0.1, 0.6, 0.25), 3, 520 + b)
    shape(c, [(225, 870), (290, 910), (225, 950), (160, 910)], (0.98, 0.85, 0.15), 2, 521 + b)
    shape(c, ell(225, 910, 22, 22, 16), (0.1, 0.25, 0.65), 2, 522 + b)
    line(c, [(150, 860), (150, 1150)], 5, 523 + b)
    P.act(c, K, "gecko", 230, 1260, 0.7, "excited", 150 + b, who="zip")


def s_reveal(c, t, u, dt, b, K):
    """Answer: the shark, cleaned, shines (sparkles); a counter of parasites removed rolls to 1.200."""
    P.act(c, K, "thresher", 160, 1130, 0.85, "smug", 200 + b, t=t)
    P.act(c, K, "cleaner", 560, 1000, 0.5, "proud", 300 + b, t=t)
    for k in range(6):
        a = t * 3 + k
        x, y = 300 + 200 * math.cos(a), 900 + 80 * math.sin(a * 1.3)
        r = 14 + 4 * math.sin(t * 8 + k)
        line(c, [(x - r, y), (x + r, y)], 4, 600 + k + b, (1, 0.95, 0.5))
        line(c, [(x, y - r), (x, y + r)], 4, 610 + k + b, (1, 0.95, 0.5))


def s_end(c, t, u, dt, b, K):
    """Loop: the shark calls the next patient; a grouper swims in from the right."""
    P.act(c, K, "thresher", 200, 1120, 0.75, "happy", 200 + b, who="thresher", t=t)
    q = P.ease(min(1.0, dt / 1.5))
    P.act(c, K, "grouper", 900 - 260 * q, 1300, 0.4, "calm", 400 + b, flip=True, t=t)
    P.act(c, K, "cleaner", 560, 960, 0.42, "happy", 300 + b, t=t)


CFG = {
    "sign": "duel", "draw": "thresher", "hab": "reef", "animal": "thresher", "title": ["POR QUE O TUBARÃO", "não come o peixinho?"],
    "verdict": ["ELE É O MÉDICO", "do recife"],
    "next": ["PRÓXIMO PACIENTE!", "a consulta continua"],
    "overlays": {},
    "cards": [
        {"title": "TUBARÕES-RAPOSA NA ESTAÇÃO DE LIMPEZA", "big": "FILIPINAS", "small": "Oliver et al., PLoS ONE (2011)"},
        {"title": "UM BODIÃO-LIMPADOR ATENDE", "big": "~2.300 PEIXES/DIA", "small": "Grutter, Marine Ecology Progress Series (1996)"},
        {"title": "TESTE DO ESPELHO", "big": "SE RECONHECEU", "small": "Kohda et al., PLOS Biology (2019)"},
        {"title": "SÓ EXISTE NO BRASIL", "big": "Elacatinus figaro", "small": "limpador vulnerável (IUCN, via FishBase)"},
        {"title": "PARASITAS TIRADOS POR DIA", "big": "~1.200", "small": "Grutter (1996)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 3},
        {"k": "hoot", "moods": ["curious", "nervous"]},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "fn": s_gills, "card": 0, "card_at": 0.35},
        {"k": "play", "fn": s_mouth},
        {"k": "play", "fn": s_out, "shake": 6},
        {"k": "play", "fn": s_queue, "card": 1, "card_at": 0.6},
        {"k": "zip", "moods": ["sarcastic", "happy"]},
        {"k": "play", "fn": s_mirror, "card": 2, "card_at": 0.6},
        {"k": "play", "fn": s_brazil, "card": 3, "card_at": 0.4},
        {"k": "play", "fn": s_reveal, "card": 4, "card_at": 0.25},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

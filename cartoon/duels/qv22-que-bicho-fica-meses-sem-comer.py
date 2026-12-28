"""Direction for qv22-que-bicho-fica-meses-sem-comer (Quem Venceria? #22, 31/12/2026 18:02). Formato "qual é o bicho?",
papel do Zeca "aposta-perde" (aposta que é PEIXE na 3ª fala e erra; última aposta-perde bem antes de qv19-qv21; regra SEM
FÓRMULA, dono 25/12/2026 23:36). Curiosidade: "Que bicho come até 8% do peso por dia e depois passa MESES sem comer?",
respondida só na penúltima fala, quando a silhueta vira o peixe-boi-da-amazônia. O bicho fica em SILHUETA na água escura
até a revelação (quem conhece o bicho não leva a resposta de graça). Abre com o BICHO FAZENDO ALGO COM SOM (Insights 27/12):
a silhueta mastiga uma moita de capim, "Nhac, nhac", com a pergunta grande (qv21 abriu com ameaça). Pistas com fonte:
sobe para respirar ar; o filhote mama uns 2 anos (National Geographic Brasil); o parente vivo mais próximo é o elefante
(Smithsonian Magazine); come até 8% do peso por dia (National Geographic Brasil; WWF); na seca passa meses quase sem comer,
vivendo da gordura (FAO, "Manatees"; Best, Biotropica 1983). Sem lanche do Zeca, sem fala ao público (última: qv20).
Final: o peixe-boi repete o "só mais UMA" (loop). 28/12: a fala do Zeca depois da revelação foi cortada do áudio pago (duração); o cartão da seca entra na própria revelação. Desenho novo: manatee em design_duel.py (sheet17)."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import line, shape, smooth  # noqa: E402

GREEN = (0.2, 0.45, 0.2)


def murk(c, K, a=0.35):
    c.set_source_rgba(0.08, 0.18, 0.2, a); c.paint()


def plants(c, K, t, b, x0=520):
    """A floating mat of capim at the top and stems hanging down (what it eats)."""
    for k in range(9):
        x = x0 + k * 24 - 100
        line(c, smooth([(x, 760), (x + 10 * math.sin(t + k), 880), (x - 6 + 14 * math.sin(t * 1.3 + k), 990)], 3, False), 7, 400 + b + k, (0.3, 0.6, 0.25))


def mana(c, K, x, y, s, e, b, t, sil=1.0, who="manatee", **kw):
    """The manatee; sil 1 = dark silhouette (mystery), 0 = full colour (revealed)."""
    if sil <= 0.01:
        P.act(c, K, "manatee", x, y, s, e, 200 + b, who=who, t=t, **kw); return
    c.push_group()
    P.act(c, K, "manatee", x, y, s, e, 200 + b, who=who, t=t, **kw)
    pat = c.pop_group()
    if sil < 1:
        c.set_source(pat); c.paint_with_alpha(1 - sil)
    c.set_source_rgba(0.06, 0.12, 0.15, 0.93 * sil); c.mask(pat)
    if sil > 0.5 and s > 0.5:  # the mystery mark over it (not on the calf)
        K.text(c, "?", x + 40 * s, y - 230 * s, int(150 * s), (1, 0.9, 0.4))


def question(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 250, K.W, 260); c.fill()
    K.text(c, "COME O DIA TODO...", K.W / 2, 330, 50, GREEN)
    K.text(c, "E FICA MESES SEM COMER", K.W / 2, 405, 42, P.RED)
    K.text(c, "QUE BICHO É ESSE?", K.W / 2, 482, 50, (0.25, 0.25, 0.3))


def clue(c, K, n, txt, u):
    q = P.back_out(min(1.0, u * 4))
    y = 610 + 30 * (1 - q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(30, y - 70, K.W - 60, 100); c.fill()
    K.text(c, f"PISTA {n}: {txt}", K.W / 2, y, min(48, 1000 / max(1, len(txt) + 9)), P.RED)


def s_open(c, t, u, dt, b, K):
    """Frame 1: murky river; the silhouette munching a tuft of capim (lips working), 'NHAC' pops; the question big on top."""
    plants(c, K, t, b)
    mana(c, K, 270, 1150, 0.95, "happy", b, t, chew=1.0, plant=True)
    murk(c, K, 0.2)
    P.boom(c, K, "NHAC!", 520, 1240, 70, 0.08 if (t * 3) % 1 < 0.5 else -0.04, P.RED)
    question(c, K)


def s_eat(c, t, u, dt, b, K):
    """The silhouette keeps eating, swimming slowly along the mat of capim (the 8%-a-day card goes on top)."""
    plants(c, K, t, b, 420 + 60 * u)
    mana(c, K, 230 + 60 * u, 1150, 0.9, "happy", b, t, who=None, chew=1.0, plant=True)


def s_breathe(c, t, u, dt, b, K):
    """Clue 1: the silhouette tilts its nose up and rises; at the top only the nostrils break the surface: PSSH + bubbles."""
    q = P.ease(min(1.0, u * 1.6))
    mana(c, K, 300, 1150 - 330 * q, 0.85, "calm", b, t, who=None, tilt=0.35 * q)
    c.set_source_rgba(0.85, 0.95, 1, 0.5); c.rectangle(0, 650, K.W, 8); c.fill()
    if q > 0.95:
        P.boom(c, K, "PSSSH!", 560, 600, 70, -0.05, (0.2, 0.4, 0.7))
    clue(c, K, 1, "RESPIRA AR", u)


def s_calf(c, t, u, dt, b, K):
    """Clue 2: a small silhouette (the calf) snuggles under the mother's flipper and stays there, nursing."""
    mana(c, K, 300, 1130, 0.9, "calm", b, t, who=None)
    mana(c, K, 470 - 40 * P.ease(min(1.0, u * 2)), 1180, 0.38, "happy", b + 7, t + 1, who=None)
    clue(c, K, 2, "O FILHOTE MAMA", u)


def s_elephant(c, t, u, dt, b, K):
    """Clue 3: next to the silhouette, a thought bubble with an elephant's trunk-and-ear outline drawn in chalk lines."""
    mana(c, K, 250, 1180, 0.85, "calm", b, t, who=None)
    q = P.back_out(min(1.0, u * 3))
    cx, cy, r = 470, 840, 150 * q
    if r > 5:
        c.new_path(); c.arc(cx, cy, r, 0, 7); c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.fill_preserve(); c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(4); c.stroke()
        for k, (bx, by, br) in enumerate(((380, 1010, 18 * q), (340, 1060, 11 * q))):
            c.new_path(); c.arc(bx, by, br, 0, 7); c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.fill()
        if q > 0.6:  # elephant head: big ear, eye, trunk curling down
            ink = (0.3, 0.3, 0.35)
            shape(c, smooth([(cx - 60, cy - 70), (cx + 10, cy - 90), (cx + 60, cy - 40), (cx + 50, cy + 30), (cx - 20, cy + 40), (cx - 70, cy)], 4), (0.7, 0.72, 0.76), 3, 600 + b)
            shape(c, smooth([(cx - 50, cy - 40), (cx - 110, cy - 60), (cx - 120, cy + 10), (cx - 60, cy + 30)], 4), (0.62, 0.64, 0.7), 3, 601 + b)
            line(c, smooth([(cx + 45, cy + 10), (cx + 70, cy + 60), (cx + 60, cy + 110), (cx + 30, cy + 115)], 4, False), 16, 602 + b, (0.7, 0.72, 0.76))
            c.new_path(); c.arc(cx + 15, cy - 30, 6, 0, 7); c.set_source_rgb(*ink); c.fill()
    clue(c, K, 3, "PARENTE DO ELEFANTE", u)


def s_reveal(c, t, u, dt, b, K):
    """Answer: the silhouette lights up into the full-colour manatee (overshoot), name banner drops; then the fasting card."""
    q = min(1.0, dt / 0.8)
    sz = 0.9 + 0.12 * P.back_out(q)
    mana(c, K, 260, 1160, sz, "proud", b, t, who=None, sil=1 - q)
    if q > 0.6:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 650, K.W, 120); c.fill()
        K.text(c, "PEIXE-BOI-DA-AMAZÔNIA", K.W / 2, 730, 40, GREEN)


def s_fat(c, t, u, dt, b, K):
    """The manatee floats lazily, eyes half shut, belly up a little: living off its own fat (the dry-season idea)."""
    mana(c, K, 270, 1120, 1.0, "sleepy", b, t, who=None, sil=0, tilt=-0.08)
    for k in range(5):
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(3)
        c.arc(560 + 20 * math.sin(t + k), 1000 - ((t * 90 + k * 80) % 380), 8 + k % 3 * 3, 0, 7); c.stroke()
    K.text(c, "z z z", 560, 820, 60, (0.95, 0.95, 1))


def s_end(c, t, u, dt, b, K):
    """Loop: full colour now, the manatee grabs one more tuft of capim and chews, 'NHAC' again."""
    plants(c, K, t, b)
    mana(c, K, 270, 1150, 0.95, "smug", b, t, sil=0, who="peixeboi", chew=1.0, plant=True)
    P.boom(c, K, "NHAC!", 520, 1240, 70, 0.08 if (t * 3) % 1 < 0.5 else -0.04, P.RED)


CFG = {
    "sign": "duel", "draw": "manatee", "hab": "riverbed", "animal": "manatee", "title": ["QUE BICHO É ESSE?", "come o dia todo..."],
    "verdict": ["PEIXE-BOI-DA-AMAZÔNIA", "não é peixe nem boi"],
    "next": ["SÓ MAIS UMA MOITA", "ele não perde tempo"],
    "overlays": {},
    "cards": [
        {"title": "ELE COME POR DIA", "big": "ATÉ 8% DO PESO", "small": "em plantas (National Geographic Brasil; WWF)"},
        {"title": "O FILHOTE MAMA", "big": "CERCA DE 2 ANOS", "small": "National Geographic Brasil"},
        {"title": "PARENTE VIVO MAIS PRÓXIMO", "big": "O ELEFANTE", "small": "Smithsonian Magazine"},
        {"title": "NA SECA", "big": "MESES QUASE SEM COMER", "small": "vive da própria gordura (FAO; Best, Biotropica, 1983)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_eat, "card": 0, "card_at": 0.5},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "fn": s_breathe},
        {"k": "zip", "moods": ["neutral", "nervous"]},
        {"k": "play", "fn": s_calf, "card": 1, "card_at": 0.55},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 6},
        {"k": "play", "fn": s_elephant, "card": 2, "card_at": 0.6},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "fn": s_reveal, "card": 3, "card_at": 0.6},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

"""Direction for qv17-quem-faz-a-orca-desistir (Quem Venceria? #17, 29/12/2026 12:02). Formato "qual é o bicho?"
(adivinhação), papel do Zeca "sabe-o-fato": hoje QUEM PERGUNTA é o Zeca e o Corujão erra os palpites (regra SEM FÓRMULA,
dono 25/12/2026 23:36). Curiosidade: "Quem faz a orca desistir da foca?", respondida só no fim (a jubarte).
Abre com SUSTO (exp: abertura-bicho; o qv16 abriu com provocação): a orca sobe da água na frente da foca no gelo, com a
pergunta grande na tela. Fatos: jubarte de até ~40 t (NOAA Fisheries); 115 encontros de jubartes com orcas caçando, e em
~89% a presa da orca era OUTRO bicho (Pitman et al., Marine Mammal Science 2017; National Geographic 2016); Megaptera =
"asa grande", pelas nadadeiras longas (NOAA); Brasil: mais de 35 mil jubartes (estimativa 2022, Instituto Baleia Jubarte),
~90% em Abrolhos (BA). Final: revelação do quiz; a última fala da orca volta à primeira ("jantar SERVIDO" -> "CANCELADO").
Sem lanche do Zeca, sem aposta, sem fala ao público."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BLK, SLATE, SEA = (0.1, 0.1, 0.13), (0.2, 0.22, 0.28), (0.18, 0.4, 0.62)
WL = 900  # waterline


def floe(c, x, y, w, seed):
    """An ice floe floating at the waterline (top surface at y)."""
    shape(c, [(x - w, y + 40), (x - w * 0.85, y), (x + w * 0.8, y - 6), (x + w, y + 36), (x + w * 0.7, y + 70), (x - w * 0.7, y + 74)], (0.93, 0.97, 1), 3, seed)
    line(c, [(x - w * 0.8, y + 30), (x + w * 0.85, y + 26)], 2, seed + 1, (0.66, 0.8, 0.92))


def water(c, K, t, b, y0=WL):
    P.front_water(K, y0, SEA)(c, t, b)


def question(c, K, l1, l2, y=300):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 230); c.fill()
    K.text(c, l1, K.W / 2, y + 92, min(80, 980 / max(1, len(l1))), BLK)
    K.text(c, l2, K.W / 2, y + 190, min(80, 980 / max(1, len(l2))), P.RED)


def shadow(c, K, x, y, t, k=1.0):
    """The mystery animal: a huge dark shape under the water with a '?'."""
    c.save(); c.translate(x + 20 * math.sin(t * 0.8), y); c.scale(3.2, 1)
    c.new_path(); c.arc(0, 0, 95, 0, 7); c.restore()
    c.set_source_rgba(0.02, 0.05, 0.12, 0.55 * k); c.fill()
    K.text(c, "?", x + 20 * math.sin(t * 0.8), y + 40, 120, (0.98, 0.95, 0.85))


def s_open(c, t, u, dt, b, K):
    """Frame 1 (susto): the seal on its floe; the orca bursts up from the water with the jaw open, leaning in."""
    floe(c, 520, WL - 10, 170, 400 + b)
    P.act(c, K, "seal", 500, WL - 6, 0.62, "scared", 410 + b, who="seal", t=t)
    q = P.back_out(min(1.0, dt / 0.7))
    water(c, K, t, b)
    P.act(c, K, "orca", 200, 1180 - 210 * q, 0.5, "smug", 220 + b, who="orca", t=t, rot=-0.45 + 0.1 * q)
    question(c, K, "QUEM FAZ A ORCA", "DESISTIR?")


def s_ask(c, t, u, dt, b, K):
    """Zeca on a little float, holding a quiz card, grinning; the orca circles behind him."""
    x = 260 + 30 * math.sin(t * 1.4)
    P.act(c, K, "orca", 560 - 90 * u, WL + 120, 0.3, "smug", 220 + b, t=t)
    water(c, K, t, b, WL + 40)
    shape(c, ell(360, WL + 210, 150, 34, 20), (0.98, 0.6, 0.2), 3, 320 + b)
    P.act(c, K, "gecko", 360, WL + 200, 0.75, "excited", 150 + b, who="zip", rot=0.05 * math.sin(t * 6))
    shape(c, [(440, WL - 40), (600, WL - 40), (600, WL + 60), (440, WL + 60)], (0.98, 0.95, 0.85), 3, 330 + b)
    K.text(c, "QUIZ", 520, WL + 26, 46, P.RED)
    _ = x


def s_clue1(c, t, u, dt, b, K):
    """Clue 1: the giant shadow under the floe; a weight card."""
    floe(c, 520, WL - 10, 170, 400 + b)
    P.act(c, K, "seal", 500, WL - 6, 0.62, "scared", 410 + b, t=t)
    water(c, K, t, b)
    shadow(c, K, 360, 1130, t)
    P.act(c, K, "orca", 130, 1050, 0.24, "smug", 220 + b, t=t)


def s_115(c, t, u, dt, b, K):
    """Clue 2: many little scenes of the shadow next to orcas, a counter running up to 115."""
    water(c, K, t, b, 760)
    for k in range(6):
        x, y = 140 + (k % 3) * 220, 900 + (k // 3) * 220
        c.save(); c.translate(x, y); c.scale(1.6, 0.6); c.new_path(); c.arc(0, 0, 70, 0, 7); c.restore()
        c.set_source_rgba(0.02, 0.05, 0.12, 0.5); c.fill()
        P.act(c, K, "orca", x + 60, y - 40, 0.12, "scared" if k % 2 else "smug", 240 + k + b, t=t + k)
    n = int(115 * min(1.0, dt / 2.0))
    P.boom(c, K, str(n), 360, 1290 - 100, 110, -0.03, P.RED)


def s_seal(c, t, u, dt, b, K):
    """The seal, on its floe, talking and pointing at itself; an orca fin circles."""
    floe(c, 400, WL - 10, 230, 400 + b)
    P.act(c, K, "seal", 380, WL - 6, 0.95, "scared", 410 + b, who="seal", t=t, rot=0.04 * math.sin(t * 8))
    water(c, K, t, b)
    fx = 100 + (dt * 220) % 600
    shape(c, smooth([(fx - 40, WL + 30), (fx, WL - 90), (fx + 40, WL + 30)], 3), BLK, 3, 230 + b)


def s_clue3(c, t, u, dt, b, K):
    """Clue 3: a long WHITE flipper rises out of the water next to the shadow."""
    water(c, K, t, b, 1000)
    shadow(c, K, 360, 1150, t)
    q = P.back_out(min(1.0, dt / 0.8))
    shape(c, smooth([(330, 1000), (300 - 40 * q, 1000 - 420 * q), (360 - 40 * q, 1000 - 440 * q), (400, 1000)], 4), (0.96, 0.96, 0.94), 3.4, 420 + b)
    for k in range(4):
        shape(c, ell(320 - 30 * q * k / 3, 980 - 100 * q * k, 7, 7, 8), (0.8, 0.8, 0.8), 1.2, 430 + k + b)


def s_reveal(c, t, u, dt, b, K):
    """The humpback surfaces between the orca and the seal and swings its flipper up; the orca bounces back (overshoot)."""
    floe(c, 590, WL - 20, 130, 400 + b)
    P.act(c, K, "seal", 600, WL - 16, 0.45, "happy", 410 + b, t=t)
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "orca", 150 - 70 * q, WL + 60, 0.26, "scared", 220 + b, t=t, rot=0.3 * q)
    P.act(c, K, "humpback", 300, WL + 260 - 250 * q, 0.52, "angry", 450 + b, who="humpback", t=t, flipper=min(1.0, dt / 0.5), rot=-0.12 * q)
    water(c, K, t, b, WL + 40)
    if dt > 0.4:
        P.boom(c, K, "SPLASH!", 360, 600, 90, -0.05, P.RED)


def s_song(c, t, u, dt, b, K):
    """Zeca lying on the float with headphones, eyes half closed; the humpback below sends up music notes."""
    water(c, K, t, b, 760)
    P.act(c, K, "humpback", 380, 1220, 0.42, "calm", 450 + b, t=t)
    shape(c, ell(330, 800, 150, 34, 20), (0.98, 0.6, 0.2), 3, 320 + b)
    P.act(c, K, "gecko", 330, 790, 0.6, "excited", 150 + b, who="zip")
    line(c, smooth([(280, 690), (330, 640), (380, 690)], 4, False), 8, 335 + b)  # headphones band
    for k in range(4):
        y = 1050 - ((t * 120 + k * 90) % 330)
        K.text(c, "♪", 470 + 30 * math.sin(t * 2 + k), y, 60, (0.98, 0.95, 0.85))


def s_end(c, t, u, dt, b, K):
    """Loop: the seal naps on the floe next to the humpback; the orca sulks off with its jaw shut."""
    floe(c, 520, WL - 10, 170, 400 + b)
    P.act(c, K, "seal", 500, WL - 6, 0.62, "calm", 410 + b, t=t)
    P.act(c, K, "humpback", 330, WL + 75, 0.42, "smug", 450 + b, t=t)
    P.act(c, K, "orca", 220 - 160 * P.ease(u), WL + 110, 0.32, "angry", 220 + b, who="orca", t=t, flip=True)
    water(c, K, t, b, WL + 40)


CFG = {
    "sign": "duel", "draw": "orca", "hab": "opensea", "animal": "orca", "title": ["QUEM FAZ A ORCA DESISTIR?", "qual é o bicho?"],
    "verdict": ["A JUBARTE", "atrapalha a caçada da orca"],
    "next": ["JUBARTE 1 x 0 ORCA", "e a foca nem é parente dela"],
    "overlays": {},
    "cards": [
        {"title": "PISTA 1", "big": "ATÉ ~40 TONELADAS", "small": "NOAA Fisheries"},
        {"title": "PISTA 2", "big": "115 ENCONTROS", "small": "com orcas caçando (Pitman et al., 2017)"},
        {"title": "A PRESA DA ORCA ERA", "big": "~89%: OUTRO BICHO", "small": "focas, leões-marinhos, botos (Pitman et al.)"},
        {"title": "PISTA 3", "big": "MEGAPTERA", "small": "= \"asa grande\": nadadeiras longas (NOAA)"},
        {"title": "BRASIL, LITORAL DA BAHIA", "big": "+35 MIL JUBARTES", "small": "estimativa 2022, Instituto Baleia Jubarte"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_ask},
        {"k": "hoot", "moods": ["sarcastic", "excited"]},
        {"k": "play", "fn": s_clue1, "card": 0, "card_at": 0.3},
        {"k": "hoot", "moods": ["curious", "excited"]},
        {"k": "play", "hab": "ocean", "fn": s_115, "card": 1, "card_at": 0.55},
        {"k": "play", "fn": s_seal, "card": 2, "card_at": 0.35},
        {"k": "play", "hab": "ocean", "fn": s_clue3, "card": 3, "card_at": 0.45},
        {"k": "hoot", "moods": ["dramatic", "excited"], "shake": 6},
        {"k": "play", "fn": s_reveal, "shake": 8},
        {"k": "wide", "moods": ["curious", "excited"]},
        {"k": "play", "hab": "ocean", "fn": s_song, "card": 4, "card_at": 0.3},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

"""Direction for qv30-brasil-contra-oceania (Quem Venceria? #30, seg 04/01/2027 18:02). 1º episódio da série semanal em
teste "Brasil contra o mundo" (dono, 31/12/2026 15:18): Brasil x Oceania em 3 rodadas, cada uma com fonte no cartão.
Rodada 1, ovo: kiwi ~15% do peso da mãe (Smithsonian's National Zoo) -> Oceania. Rodada 2, garra: tatu-canastra ~20 cm x
casuar ~13 cm (National Geographic) -> Brasil. Rodada 3, peixe de rio: pirarucu até 200 kg (FishBase) x bacalhau-de-murray
até 113,5 kg (Australian Museum) -> Brasil. Papel do Zeca "aposta-perde" (aposta na Oceania). Curiosidade: quem leva?,
respondida só no fim. Abre com provocação em ação: o kiwi empurra o ovo gigante. Título sem placar. Sem lanche."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

BR, OC = (0.1, 0.45, 0.2), (0.75, 0.3, 0.12)


def bg(c, K, t, b):
    """Split screen: Brazil on the left (green, river, palm), Oceania on the right (red outback with a eucalyptus)."""
    c.set_source_rgb(0.5, 0.78, 0.92); c.paint()
    c.set_source_rgb(0.3, 0.6, 0.3); c.rectangle(0, 820, 360, 460); c.fill()
    c.set_source_rgb(0.86, 0.5, 0.3); c.rectangle(360, 820, 360, 460); c.fill()
    for k in range(3):
        shape(c, ell(60 + k * 110, 800, 80, 50, 18), (0.2, 0.42, 0.24), 2.4, 800 + b + k)
    line(c, smooth([(640, 820), (650, 700), (630, 600)], 3, False), 14, 805 + b, (0.9, 0.88, 0.8))
    shape(c, ell(630, 580, 90, 60, 18), (0.45, 0.6, 0.45), 2.4, 806 + b)
    line(c, [(360, 0), (360, K.H)], 10, 807 + b, (0.98, 0.95, 0.85))


def score(c, K, br, oc, y=610):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, y, K.W, 110); c.fill()
    K.text(c, "BRASIL", 150, y + 62, 46, BR)
    K.text(c, f"{br} x {oc}", 360, y + 70, 64, INK)
    K.text(c, "OCEANIA", 575, y + 62, 46, OC)


def tag(c, K, s, x, y, col, size=34):
    w = 0.7 * size * len(s)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.92); c.rectangle(x - w / 2 - 12, y - size * 0.9, w + 24, size * 1.3); c.fill()
    K.text(c, s, x, y + 4, size, col)


def s_open(c, t, u, dt, b, K):
    """Frame 1 (provocação em ação): the kiwi pushes its giant egg into the Oceania side, the title card on top."""
    bg(c, K, t, b)
    q = P.ease(min(1.0, dt / 1.2))
    P.act(c, K, "kiwi", 660 - 170 * q, 1150, 1.0, "proud", 200 + b, who="kiwi", t=t, walk=dt < 1.2, egg=1.0)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 250, K.W, 240); c.fill()
    K.text(c, "BRASIL", K.W / 2, 340, 80, BR)
    K.text(c, "contra a", K.W / 2, 400, 40, INK)
    K.text(c, "OCEANIA", K.W / 2, 470, 80, OC)


def s_egg(c, t, u, dt, b, K):
    """Round 1: the ema (Brazil) and the kiwi with its huge egg (Oceania) side by side (card: 15%)."""
    bg(c, K, t, b)
    P.act(c, K, "ratite", 170, 1180, 0.55, "calm", 200 + b, t=t, kind="ema")
    P.act(c, K, "kiwi", 530, 1160, 0.8, "proud", 300 + b, t=t, egg=1.0)
    tag(c, K, "EMA", 170, 1230, BR); tag(c, K, "KIWI", 540, 1230, OC)
    score(c, K, 0, 0)


def s_ema(c, t, u, dt, b, K):
    """Close on the ema, embarrassed; the score flips to 0 x 1."""
    bg(c, K, t, b)
    P.act(c, K, "ratite", 260, 1250, 0.85, "scared", 200 + b, who="ema", t=t, kind="ema")
    score(c, K, 0, 1 if dt > 0.8 else 0)


def s_casuar(c, t, u, dt, b, K):
    """Round 2: the cassowary lifts its foot and shows the dagger claw on the Oceania side."""
    bg(c, K, t, b)
    k = min(1.0, dt / 0.6)
    P.act(c, K, "cassowary", 480, 1200, 0.85, "angry", 200 + b, who="casuar", t=t, claw=P.back_out(k))
    P.boom(c, K, "~13 cm", 600, 1130, 56, 0.05, OC)
    score(c, K, 0, 1)


def s_tatu(c, t, u, dt, b, K):
    """The giant armadillo (Brazil side) raises its front claw, bigger; then the score goes 1 x 1 (card: 20 x 13)."""
    bg(c, K, t, b)
    k = min(1.0, dt / 0.6)
    P.act(c, K, "armadillo", 120, 1160, 1.0, "proud", 200 + b, who="tatu", t=t, claw=P.back_out(k))
    P.act(c, K, "cassowary", 620, 1200, 0.5, "scared", 300 + b, t=t)
    P.boom(c, K, "~20 cm!", 330, 1240, 60, -0.05, BR)
    score(c, K, 1 if dt > 1.2 else 0, 1)


def s_cod(c, t, u, dt, b, K):
    """Round 3: the Murray cod swims in on the Oceania side (card: 113,5 kg)."""
    bg(c, K, t, b)
    c.set_source_rgba(0.25, 0.5, 0.7, 0.85); c.rectangle(360, 900, 360, 380); c.fill()
    c.set_source_rgba(0.25, 0.5, 0.6, 0.85); c.rectangle(0, 900, 360, 380); c.fill()
    P.act(c, K, "murraycod", 540 + 20 * math.sin(t), 1190, 0.5, "smug", 200 + b, t=t)
    tag(c, K, "BACALHAU-DE-MURRAY", 500, 1250, OC, 26)
    score(c, K, 1, 1)


def s_pirarucu(c, t, u, dt, b, K):
    """The pirarucu jumps out of the Brazilian river, arched, with a splash; the score goes 2 x 1 (card: 200 kg)."""
    bg(c, K, t, b)
    c.set_source_rgba(0.25, 0.5, 0.6, 0.85); c.rectangle(0, 900, 360, 380); c.fill()
    c.set_source_rgba(0.25, 0.5, 0.7, 0.85); c.rectangle(360, 900, 360, 380); c.fill()
    k = min(1.0, dt / 1.0)
    hop = math.sin(k * math.pi) * 260
    P.act(c, K, "pirarucu", 250, 1120 - hop, 0.5, "proud", 200 + b, who="pirarucu", t=t, jump=math.sin(k * math.pi), rot=-0.18 * math.cos(k * math.pi))
    if k < 0.2 or k > 0.8:
        P.boom(c, K, "SPLASH!", 200, 880, 48, 0.0, (0.2, 0.4, 0.7))
    score(c, K, 2 if dt > 1.2 else 1, 1)


def s_end(c, t, u, dt, b, K):
    """Loop: the kiwi hugs its egg, smug, under the 2 x 1 scoreboard."""
    bg(c, K, t, b)
    P.act(c, K, "kiwi", 480, 1150, 1.0, "smug", 200 + b, who="kiwi", t=t, egg=1.0)
    score(c, K, 2, 1)


def _bubble(c, K, dt, l1, l2, col2=P.RED, y=395):
    c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(0, 200, K.W, 340); c.fill()
    line(c, [(0, 200), (K.W, 200)], 4, 7); line(c, [(0, 540), (K.W, 540)], 4, 8)
    q = P.back_out((dt - 0.3) / 0.3)
    if q <= 0:
        return
    c.save(); c.translate(360, y); c.scale(q, q)
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.save(); c.scale(2.3, 1); c.arc(0, 0, 95, 0, 7); c.restore(); c.fill()
    K.text(c, l1, 0, -14, 40, INK)
    K.text(c, l2, 0, 52, 54, col2)
    c.restore(); c.new_path()


def ov_quem(c, t, dt, b, K):
    _bubble(c, K, dt, "3 RODADAS:", "QUEM LEVA?")


def ov_um(c, t, dt, b, K):
    _bubble(c, K, dt, "UM A UM!", "FALTA O PEIXE", INK)


def ov_dois(c, t, dt, b, K):
    _bubble(c, K, dt, "BRASIL 2 x 1", "E A APOSTA DO ZECA?")


CFG = {
    "sign": "duel", "draw": "kiwi", "hab": "pantanal", "animal": "kiwi", "title": ["BRASIL x OCEANIA", "3 rodadas"],
    "verdict": ["BRASIL 2 x 1 OCEANIA", "garra e peixe de rio"],
    "next": ["BRASIL CONTRA O MUNDO", "próxima segunda: Ásia"],
    "overlays": {"quem": ov_quem, "um": ov_um, "dois": ov_dois},
    "cards": [
        {"title": "RODADA 1: OVO", "big": "KIWI: ~15% DO PESO", "small": "da mãe; avestruz, ~2% (Smithsonian's National Zoo)"},
        {"title": "RODADA 2: GARRA", "big": "TATU 20 x CASUAR 13 CM", "small": "quase 20 cm x quase 13 cm (National Geographic)"},
        {"title": "RODADA 3: PEIXE DE RIO", "big": "ATÉ 113,5 KG", "small": "bacalhau-de-murray, Austrália (Australian Museum)"},
        {"title": "RODADA 3: PEIXE DE RIO", "big": "PIRARUCU: 200 KG", "small": "peso máximo publicado (FishBase)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open, "shake": 2},
        {"k": "zipx", "moods": ["neutral", "excited"], "ov": "quem"},
        {"k": "play", "fn": s_egg, "card": 0, "card_at": 0.35},
        {"k": "play", "fn": s_ema},
        {"k": "play", "fn": s_casuar},
        {"k": "play", "fn": s_tatu, "card": 1, "card_at": 0.55},
        {"k": "zip", "moods": ["nervous", "nervous"], "ov": "um"},
        {"k": "play", "fn": s_cod, "card": 2, "card_at": 0.5},
        {"k": "play", "fn": s_pirarucu, "card": 3, "card_at": 0.55},
        {"k": "zipx", "moods": ["sarcastic", "nervous"], "ov": "dois"},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

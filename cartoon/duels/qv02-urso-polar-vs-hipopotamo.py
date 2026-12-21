"""Quem Venceria? #2 (21/12/2026), remake em português de hz04. Direction for hz04-polar-bear-vs-hippo (duels, Hoot & Zip daily run 16/12/2026)."""
import math
import sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape  # noqa: E402


def B(expr, pos=(360, 1225, 1.05), **kw):
    return {"draw": "polar", "pos": list(pos), "expr": expr, "who": "polar", "t": True, "state": kw, "seed": 100}


def H(expr, pos=(320, 1220, 1.2), **kw):
    move = kw.pop("move", None)
    a = {"draw": "hippo", "pos": list(pos), "expr": expr, "who": "hippo", "t": True, "state": kw}
    if move:
        a["move"] = move
    return a


def thermo(c, x, y, deg, seed):
    """Wall thermostat: a tube whose blue level falls with the temperature."""
    shape(c, [(x - 75, y - 170), (x + 75, y - 170), (x + 75, y + 170), (x - 75, y + 170)], (0.97, 0.95, 0.88), 4, seed)
    k = max(0.0, min(1.0, (deg + 25) / 50))
    shape(c, [(x - 16, y - 140), (x + 16, y - 140), (x + 16, y + 50), (x - 16, y + 50)], (1, 1, 1), 3, seed + 1)
    col = (0.85, 0.25, 0.2) if deg > 8 else (0.25, 0.55, 0.9)
    top = y + 50 - 180 * k
    shape(c, [(x - 11, top), (x + 11, top), (x + 11, y + 60), (x - 11, y + 60)], col, 1.5, seed + 2)
    shape(c, ell(x, y + 70, 28, 28, 20), col, 3, seed + 3)


def ov_open(c, t, dt, b, K):
    if dt < 2.4:
        c.set_source_rgba(0.98, 0.95, 0.85, 0.94); c.rectangle(0, 330, K.W, 230); c.fill()
        K.text(c, "URSO-POLAR vs HIPOPÓTAMO", K.W / 2, 420, 46, P.RED)
        K.text(c, "quem venceria?", K.W / 2, 510, 38, (0.13, 0.1, 0.1))
        return
    deg = max(-20, 22 - 24 * (dt - 2.4))
    thermo(c, 360, 480, deg, 300 + b)
    K.text(c, f"{deg:.0f}\u00b0C", 360, 630, 44, (0.2, 0.4, 0.75))


def ov_frost(c, t, dt, b, K):
    """Zip freezes: cold tint, icicles from the top, frosty edges, snow and a thermostat at -20."""
    f = min(1.0, dt / 1.2)
    c.set_source_rgba(0.45, 0.72, 1.0, 0.34 * f); c.paint()
    for k in range(11):
        x = 5 + k * 72
        L = (110 + 90 * ((k * 5) % 4) / 3) * f
        shape(c, [(x - 28, -6), (x + 28, -6), (x + 3, L)], (0.85, 0.95, 1.0), 3, 320 + k + b)
    for k in range(30):
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.9 * f); c.arc((k * 137 + 30 * math.sin(t * 1.3 + k)) % K.W, (k * 211 + t * 120) % K.H, 4 + k % 4, 0, 7); c.fill()
    thermo(c, 615, 1010, -20, 340 + b)
    K.text(c, "-20\u00b0C", 615, 1165, 38, (0.2, 0.4, 0.75))


def ov_cold(c, t, dt, b, K):
    for k in range(30):
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.9); c.arc((k * 137 + 30 * math.sin(t * 1.3 + k)) % K.W, (k * 211 + t * 120) % K.H, 4 + k % 4, 0, 7); c.fill()


CFG = {
    "sign": "duel", "draw": "polar", "pos": (360, 1225, 1.05), "hab": "arctic", "animal": "polar",
    "title": ["URSO-POLAR vs HIPOPÓTAMO", "quem venceria?"],
    "verdict": ["VEREDITO: HIPOPÓTAMO", "(provavelmente: eles nunca se encontram)"],
    "next": ["PRÓXIMO DUELO: AMANHÃ!", "(qual você quer ver? conta nos comentários)"],
    "overlays": {"open": ov_open, "frost": ov_frost, "cold": ov_cold},
    "cards": [
        {"title": "PESO DO MACHO ADULTO", "rows": [("Urso-polar (macho grande)", "~650 kg", 0.27, (0.45, 0.65, 0.85)), ("Hipopótamo (macho médio)", "~1.500 kg", 0.62, (0.62, 0.55, 0.62))]},
        {"title": "MAIOR NADO DE URSO-POLAR", "big": "685 km", "small": "nove dias, de uma vez (Guinness World Records)"},
        {"title": "HIPOPÓTAMO NA ÁGUA", "big": "AFUNDA E ANDA", "small": "corre pelo fundo (BBC Wildlife)"},
        {"title": "HIPOPÓTAMO NO TROTE", "big": "0,3 s NO AR", "small": "as quatro patas fora do chão (Royal Veterinary College)"},
        {"title": "PRESAS DO HIPOPÓTAMO", "big": "ATÉ 50 cm", "small": "San Diego Zoo Wildlife Alliance"},
        {"title": "HIPOPÓTAMO EM TERRA", "big": "ATÉ ~30 km/h", "small": "em distâncias curtas (BBC Wildlife)"},
    ],
    "shots": [
        {"k": "wide", "moods": ["neutral", "excited"], "ov": "open"},
        {"k": "cut", "hab": "split_polar", "actors": [B("smug", (168, 1215, 0.47)), H("calm", (508, 1215, 0.6))], "card": 0, "card_at": 0.2},
        {"k": "cut", "hab": "opensea", "actors": [B("proud", (360, 1000, 0.82), swim=True)], "front": P.front_water, "card": 1, "card_at": 0.5},
        {"k": "cut", "hab": "river", "actors": [H("proud", (305, 1220, 1.08))]},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "cut", "hab": "riverbed", "actors": [H("calm", (300, 1150, 1.05), walk=True)], "card": 2, "card_at": 0.35},
        {"k": "cut", "hab": "savanna", "actors": [H("proud", (150, 1200, 0.9), walk=True, move=[260, 0])], "card": 5, "card_at": 0.15},
        {"k": "cut", "hab": "savanna", "actors": [H("proud", (300, 1190, 1.0), fly=True, move=[60, 0])], "card": 3, "card_at": 0.2},
        {"k": "cut", "hab": "savanna", "actors": [B("scared", (548, 1190, 0.5), hot=True), H("proud", (207, 1215, 0.76))], "card": 4, "card_at": 0.3},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zip", "moods": ["neutral", "nervous"], "ov": "frost", "shake": 5},
        {"k": "hoot", "moods": ["sarcastic", "nervous"], "ov": "cold"},
        {"k": "cut", "hab": "arctic", "actors": [B("smug")], "zoom": 0.12, "zoom_at": (360, 700)},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = SimpleNamespace(polar=K.DU.polar, hippo=K.DU.hippo)
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

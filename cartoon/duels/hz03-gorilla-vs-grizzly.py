"""Direction for hz03-gorilla-vs-grizzly (duels, Hoot & Zip daily run 15/12/2026)."""
import sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402


def G(expr, pos=(360, 1225, 0.95), **kw):
    move = kw.pop("move", None)
    a = {"draw": "gorilla", "pos": list(pos), "expr": expr, "who": "gorilla", "t": True, "state": kw}
    if move:
        a["move"] = move
    return a


def B(expr, pos=(345, 1215, 1.0), **kw):
    return {"draw": "grizzly", "pos": list(pos), "expr": expr, "who": "bear", "t": True, "state": kw, "seed": 100}


CFG = {
    "sign": "duel", "draw": "grizzly", "pos": (345, 1215, 1.0), "hab": "mountains", "animal": "bear",
    "title": ["GORILLA vs GRIZZLY", "who would win?"],
    "verdict": ["VERDICT: GRIZZLY", "(probably — they never meet in the wild)"],
    "next": ["NEXT: POLAR BEAR vs HIPPO", "(Zip already bet on the polar bear)"],
    "cards": [
        {"title": "AVERAGE MALE WEIGHT", "rows": [("Gorilla (wild)", "~180 kg", 0.58, (0.45, 0.45, 0.5)), ("Grizzly (Yellowstone)", "~187 kg", 0.605, (0.62, 0.42, 0.25))]},
        {"title": "GORILLA CHARGE", "big": "MOSTLY A BLUFF", "small": "usually runs past, no hit (Smithsonian)"},
        {"title": "LONGEST GRIZZLY CLAW", "big": "15 cm (5.9 in)", "small": "average is 4.5 cm (National Park Service)"},
        {"title": "MOTHS PER DAY", "big": "UP TO 40,000", "small": "in peak moth season (National Geographic)"},
        {"title": "MALE GRIZZLY WINTER NAP", "big": "131 DAYS", "small": "Yellowstone average (National Park Service)"},
    ],
    "shots": [
        {"k": "wide", "moods": ["neutral", "excited"], "ov": "title"},
        {"k": "cut", "hab": "split", "actors": [G("smug", (172, 1215, 0.6)), B("smug", (532, 1215, 0.66))], "card": 0, "card_at": 0.2},
        {"k": "cut", "hab": "cloudforest", "actors": [G("proud", beat=True)], "zoom": 0.22, "zoom_at": (360, 900)},
        {"k": "cut", "hab": "cloudforest", "actors": [G("proud", (40, 1225, 0.85), move=[760, 0])], "card": 1, "card_at": 0.3},
        {"k": "cut", "hab": "cloudforest", "actors": [G("scared")], "zoom": 0.12, "zoom_at": (360, 760)},
        {"k": "cut", "actors": [B("smug", (305, 1215, 0.92), paw=True)], "card": 2, "card_at": 0.45},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "cut", "actors": [B("proud", (350, 1215, 0.88), moths=9)], "card": 3, "card_at": 0.35},
        {"k": "zip", "moods": ["neutral", "happy"]},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 7, "ov": "tears"},
        {"k": "cut", "actors": [B("sleepy", (340, 1200, 1.0), sleep=True)], "card": 4, "card_at": 0.55},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = SimpleNamespace(gorilla=P.DP.gorilla, grizzly=K.DU.grizzly)
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

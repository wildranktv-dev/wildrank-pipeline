"""Direction for hzp7-doom-pangolin (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'pangolin', 'pos': (300, 1120, 1.1), 'hab': 'savanna_night', 'title': ['REAL-LIFE DOCTOR DOOM?', 'who wears the armor?'], 'verdict': ['REAL-LIFE DOCTOR DOOM:', 'THE PANGOLIN'], 'next': ['NEXT: REAL-LIFE MAGNETO', '(Zip bet on his fridge)'], 'cards': [{'title': 'ARMOR MADE OF', 'big': 'KERATIN', 'small': 'like your fingernails · the only mammal with large scales'}, {'title': 'SCALES ≈ BODY WEIGHT', 'big': '~20%', 'small': 'often-cited estimate (African Wildlife Foundation)'}, {'title': 'BIGGEST THREAT', 'big': 'TRAFFICKING', 'small': "believed to be the world's most trafficked mammal"}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.15}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'scared', 'state': {'ball': True}, 'card': 1, 'card_at': 0.3}, {'k': 'cut', 'expr': 'smug', 'state': {'ball': True}, 'zoom': 0.3}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'expr': 'scared', 'card': 2, 'card_at': 0.15}, {'k': 'cut', 'expr': 'scared', 'zoom': 0.15}, {'k': 'wide', 'moods': ['sad', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'pangolin'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

"""Direction for hzp13-mystique-cuttlefish (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'cuttlefish', 'pos': (300, 1040, 1.15), 'hab': 'seafloor', 'animal': 'cuttle', 'title': ['REAL-LIFE MYSTIQUE?', 'who is the real shapeshifter?'], 'verdict': ['REAL-LIFE MYSTIQUE:', 'CUTTLEFISH'], 'next': ['NEXT: REAL-LIFE MISTER FANTASTIC', '(Zip bet on spaghetti)'], 'cards': [{'title': 'COLOUR CELLS IN ITS SKIN', 'big': 'UP TO ~200 / mm²', 'small': 'National Geographic (R. Hanlon)'}, {'title': 'ITS OWN COLOUR VISION', 'big': 'COLOUR-BLIND', 'small': 'and it still matches the background'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'state': {'pattern': 'sand'}, 'zoom': 0.1}, {'k': 'cut', 'expr': 'proud', 'state': {'pattern': 'flash'}, 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'proud', 'state': {'pattern': 'zebra'}}, {'k': 'cut', 'expr': 'proud', 'state': {'pattern': 'sand'}, 'zoom': 0.2}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'hoot', 'moods': ['curious', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'state': {'pattern': 'flash'}, 'card': 1, 'card_at': 0.1}, {'k': 'cut', 'expr': 'smug', 'state': {'pattern': 'zebra'}, 'zoom': 0.2}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 4}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, ())

"""Direction for hzp19-thor-vs-doom-eel-vs-pangolin (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'sign': 'duel', 'draw': 'eel', 'pos': (360, 1100, 1.0), 'hab': 'river', 'animal': 'eel', 'title': ['REAL-LIFE THOR vs DOOM', 'electric eel vs pangolin'], 'verdict': ["VERDICT: IT'S A DRAW", '(they would never meet)'], 'next': ['NEXT: REAL-LIFE WINTER SOLDIER', '(Zip bet on a can opener)'], 'cards': [{'title': 'WHERE THEY LIVE', 'big': 'NEVER MEET', 'small': 'eel: South America · pangolin: Africa & Asia'}, {'title': 'ELECTRIC EEL', 'big': 'UP TO 860 V', 'small': 'and it can leap to shock (Catania, PNAS 2016)'}, {'title': 'PANGOLIN SCALES', 'big': '~20% OF ITS WEIGHT', 'small': 'keratin (African Wildlife Foundation)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'cut', 'hab': 'river', 'actors': [{'draw': 'eel', 'pos': [330, 1150, 0.8], 'expr': 'smug', 'who': None, 't': True, 'state': {}}], 'card': 0, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 7}, {'k': 'cut', 'hab': 'river', 'actors': [{'draw': 'eel', 'pos': [330, 1100, 1.0], 'expr': 'proud', 'who': 'eel', 't': True, 'state': {}}], 'fx': 'flash'}, {'k': 'cut', 'hab': 'river', 'actors': [{'draw': 'eel', 'pos': [330, 1000, 1.0], 'expr': 'proud', 'who': None, 't': True, 'state': {}}], 'card': 1, 'card_at': 0.25}, {'k': 'cut', 'hab': 'savanna', 'actors': [{'draw': 'pangolin', 'pos': [300, 1120, 1.1], 'expr': 'smug', 'who': 'pangolin', 't': False, 'state': {}}], 'card': 2, 'card_at': 0.3}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'cut', 'hab': 'savanna', 'actors': [{'draw': 'pangolin', 'pos': [360, 1120, 1.1], 'expr': 'scared', 'who': 'pangolin', 't': False, 'state': {'ball': True}}]}, {'k': 'cut', 'hab': 'river', 'actors': [{'draw': 'eel', 'pos': [330, 1100, 1.0], 'expr': 'smug', 'who': 'eel', 't': True, 'state': {}}], 'zoom': 0.2, 'zoom_at': (520, 1000)}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 8, 'ov': 'tears'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, (3,))

"""Direction for hzp22-cyclops-archerfish (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'archerfish', 'pos': (300, 1000, 1.1), 'hab': 'river', 'animal': 'fish', 'title': ['REAL-LIFE CYCLOPS?', 'who has a real beam?'], 'verdict': ['REAL-LIFE CYCLOPS:', 'ARCHERFISH'], 'next': ['NEXT: REAL-LIFE PROFESSOR X', '(Zip bet on his Wi-Fi router)'], 'cards': [{'title': 'HITS TARGETS UP TO', 'big': '6x ITS LENGTH', 'small': 'Burnette & Ashley-Ross, Zoology (2015)'}, {'title': 'THE JET', 'big': 'ONE BLOB', 'small': 'timed to merge just before impact (2015)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'pos': (200, 1150, 0.95), 'anim': {'shoot': [0.0, 1.0]}}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 6}, {'k': 'cut', 'expr': 'proud', 'pos': (200, 1150, 0.95), 'anim': {'shoot': [0.0, 1.0]}, 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'smug', 'pos': (200, 1150, 0.95), 'anim': {'shoot': [0.3, 1.0]}, 'card': 1, 'card_at': 0.3}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous'], 'shake': 4}, {'k': 'zipx', 'moods': ['neutral', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

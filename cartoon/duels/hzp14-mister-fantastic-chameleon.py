"""Direction for hzp14-mister-fantastic-chameleon (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'chameleon', 'pos': (300, 1100, 1.1), 'hab': 'cloudforest', 'animal': 'cham', 'title': ['REAL-LIFE MISTER FANTASTIC?', 'who really stretches?'], 'verdict': ['REAL-LIFE MISTER FANTASTIC:', 'CHAMELEON'], 'next': ['NEXT: REAL-LIFE NAMOR', '(Zip bet on a submarine)'], 'cards': [{'title': 'TONGUE REACH', 'big': '~2.5x BODY LENGTH', 'small': 'Anderson, Scientific Reports (2016)'}, {'title': 'TONGUE ACCELERATION', 'big': '264 g', 'small': 'Anderson, Scientific Reports (2016)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'pos': (120, 1150, 0.72), 'anim': {'tongue': [0.0, 1.0]}, 'card': 0, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 7}, {'k': 'cut', 'expr': 'proud', 'pos': (120, 1150, 0.72), 'anim': {'tongue': [0.0, 1.0]}, 'card': 1, 'card_at': 0.2}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'cut', 'expr': 'proud', 'pos': (120, 1150, 0.72), 'anim': {'tongue': [0.0, 1.0]}, 'fx': 'flash'}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 9, 'ov': 'tears'}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, (8,))

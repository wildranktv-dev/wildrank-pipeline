"""Direction for hzp12-captain-america-armadillo (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'armadillo', 'pos': (300, 1130, 1.15), 'hab': 'savanna', 'animal': 'armadillo', 'title': ['REAL-LIFE CAPTAIN AMERICA?', 'who has a real shield?'], 'verdict': ['REAL-LIFE CAPTAIN AMERICA:', 'THREE-BANDED ARMADILLO'], 'next': ['NEXT: REAL-LIFE MYSTIQUE', '(Zip bet on a mood ring)'], 'cards': [{'title': 'THREE-BANDED ARMADILLO', 'big': '~1.5 kg', 'small': "Smithsonian's National Zoo"}, {'title': 'ROLLS INTO A', 'big': 'COMPLETE BALL', 'small': 'head, tail and feet tuck inside'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'smug', 'card': 1, 'card_at': 0.3, 'pos': (360, 1130, 1.15), 'anim': {'ball': [0.0, 1.0]}}, {'k': 'cut', 'expr': 'smug', 'pos': (360, 1130, 1.3), 'anim': {'ball': [0.3, 1.0]}, 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'state': {'ball': 1.0}, 'pos': (360, 1130, 1.3)}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'zip', 'moods': ['neutral', 'excited'], 'shake': 5}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

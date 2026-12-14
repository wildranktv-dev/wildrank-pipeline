"""Direction for hzp9-mbaku-gorilla (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'gorilla', 'pos': (360, 1235, 0.95), 'hab': 'cloudforest', 'animal': 'gorilla', 'title': ["REAL-LIFE M'BAKU?", 'who has real strength?'], 'verdict': ["REAL-LIFE M'BAKU:", 'SILVERBACK GORILLA'], 'next': ['NEXT: REAL-LIFE HUMAN TORCH', '(Zip bet on a spicy pepper)'], 'cards': [{'title': 'ADULT MALE GORILLA', 'big': 'UP TO ~200 kg', 'small': 'WWF: up to 440 lb'}, {'title': 'CHEST BEAT HEARD', 'big': '1+ KM AWAY', 'small': 'Max Planck Society (2021)'}, {'title': 'BIGGER GORILLA =', 'big': 'LOWER PITCH', 'small': 'Wright et al., Scientific Reports (2021)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.35}, {'k': 'cut', 'expr': 'proud', 'state': {'beat': True}, 'card': 1, 'card_at': 0.35, 'zoom': 0.1}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 6}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'ov': 'squeak'}, {'k': 'cut', 'expr': 'smug', 'state': {'beat': True}, 'card': 2, 'card_at': 0.2}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'zip', 'moods': ['sad', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

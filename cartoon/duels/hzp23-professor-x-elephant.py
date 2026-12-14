"""Direction for hzp23-professor-x-elephant (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'elephant', 'pos': (280, 1180, 1.0), 'hab': 'savanna', 'animal': 'eleph', 'title': ['REAL-LIFE PROFESSOR X?', 'who sends messages without words?'], 'verdict': ['REAL-LIFE PROFESSOR X:', 'AFRICAN ELEPHANT'], 'next': ['NEXT: THE FINAL QUIZ', '(guess the real-life Avenger)'], 'cards': [{'title': 'PART OF THE RUMBLE IS', 'big': 'BELOW 20 Hz', 'small': 'Cornell Elephant Listening Project'}, {'title': 'RUMBLES THROUGH THE GROUND', 'big': '6+ KM', 'small': 'estimate: Mortimer et al., Current Biology (2018)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.1}, {'k': 'cut', 'expr': 'proud', 'state': {'rumble': 1.0}, 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'proud', 'state': {'rumble': 1.0}, 'card': 1, 'card_at': 0.25}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'state': {'rumble': 1.0}, 'zoom': 0.15}, {'k': 'hoot', 'moods': ['curious', 'nervous']}, {'k': 'zip', 'moods': ['neutral', 'nervous'], 'shake': 6}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

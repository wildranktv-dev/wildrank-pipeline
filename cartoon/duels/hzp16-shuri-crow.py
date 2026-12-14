"""Direction for hzp16-shuri-crow (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'crow', 'pos': (230, 1120, 1.2), 'hab': 'cloudforest', 'animal': 'crow', 'title': ['REAL-LIFE SHURI?', 'who is the real inventor?'], 'verdict': ['REAL-LIFE SHURI:', 'NEW CALEDONIAN CROW'], 'next': ['NEXT: THE BIG RANKING', '(which real-life Avenger beats humans most?)'], 'cards': [{'title': 'TOOL BUILT FROM', 'big': 'UP TO 4 PIECES', 'small': 'von Bayern et al., Scientific Reports (2018)'}, {'title': 'CROWS THAT WORKED IT OUT', 'big': '4 OF 8', 'small': 'no training on the solution (2018)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.12}, {'k': 'cut', 'expr': 'smug', 'state': {'tool': 1}, 'pos': (170, 1120, 1.0)}, {'k': 'cut', 'expr': 'smug', 'pos': (230, 1120, 1.2), 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'state': {'tool': 4}, 'pos': (130, 1150, 0.9), 'card': 0, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'cut', 'expr': 'proud', 'state': {'tool': 4}, 'pos': (130, 1150, 0.9), 'card': 1, 'card_at': 0.2}, {'k': 'zip', 'moods': ['sad', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

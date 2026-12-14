"""Direction for hzp15-namor-beaked-whale (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'beakedwhale', 'pos': (330, 900, 0.95), 'hab': 'ocean', 'animal': 'whale', 'title': ['REAL-LIFE NAMOR?', 'who rules the deep?'], 'verdict': ['REAL-LIFE NAMOR:', "CUVIER'S BEAKED WHALE"], 'next': ['NEXT: REAL-LIFE SHURI', '(Zip bet on his calculator)'], 'cards': [{'title': 'DEEPEST DIVE RECORDED', 'big': '2,992 m', 'small': 'Schorr et al., PLoS ONE (2014)'}, {'title': 'LONGEST DIVE, ONE BREATH', 'big': '137 min', 'small': 'Schorr et al., PLoS ONE (2014)'}, {'title': 'HUMAN FREEDIVE RECORD', 'big': '214 m', 'small': 'Guinness: Herbert Nitsch (2007)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'state': {'dive': True}, 'pos': (330, 1000, 0.85), 'card': 0, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'proud', 'state': {'dive': True}, 'pos': (330, 1000, 0.85), 'card': 1, 'card_at': 0.2}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'expr': 'proud', 'card': 2, 'card_at': 0.25}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.3}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

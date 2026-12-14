"""Direction for hzp11-shang-chi-mantis-shrimp (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'mantisshrimp', 'pos': (305, 1060, 0.82), 'hab': 'reef', 'animal': 'mantis', 'title': ['REAL-LIFE SHANG-CHI?', 'who has the fastest punch?'], 'verdict': ['REAL-LIFE SHANG-CHI:', 'PEACOCK MANTIS SHRIMP'], 'next': ['NEXT: REAL-LIFE CAPTAIN AMERICA', '(Zip bet on a frying pan)'], 'cards': [{'title': 'STRIKE SPEED', 'big': 'UP TO 23 m/s', 'small': 'Patek et al., Nature (2004)'}, {'title': 'PEAK IMPACT FORCE', 'big': 'UP TO ~1,500 N', 'small': 'Patek & Caldwell, J. Exp. Biol. (2005)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'anim': {'punch': [0.0, 1.0]}, 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'proud', 'anim': {'punch': [0.0, 1.0]}, 'fx': 'flash'}, {'k': 'cut', 'expr': 'proud', 'anim': {'punch': [0.0, 1.0]}, 'card': 1, 'card_at': 0.2}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 9}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, (4,))

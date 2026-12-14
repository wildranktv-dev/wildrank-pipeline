"""Direction for hzp10-human-torch-pistol-shrimp (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'pistolshrimp', 'pos': (278, 1060, 0.8), 'hab': 'seafloor', 'animal': 'shrimp', 'title': ['REAL-LIFE HUMAN TORCH?', 'who makes real heat?'], 'verdict': ['REAL-LIFE HUMAN TORCH:', 'SNAPPING SHRIMP'], 'next': ['NEXT: REAL-LIFE SHANG-CHI', '(Zip bet on a kangaroo)'], 'cards': [{'title': 'WATER JET FROM THE SNAP', 'big': '~25 m/s', 'small': 'Versluis et al., Science (2000)'}, {'title': 'INSIDE THE COLLAPSING BUBBLE', 'big': '5,000+ K', 'small': 'estimate: Lohse et al., Nature (2001)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'anim': {'snap': [0.0, 0.85]}, 'card': 0, 'card_at': 0.3}, {'k': 'zip', 'moods': ['neutral', 'happy']}, {'k': 'cut', 'expr': 'smug', 'anim': {'snap': [0.6, 0.85]}}, {'k': 'cut', 'expr': 'proud', 'anim': {'snap': [0.85, 1.0]}, 'card': 1, 'card_at': 0.3, 'fx': 'flash'}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 9}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'cut', 'expr': 'proud', 'anim': {'snap': [0.7, 1.0]}}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 6, 'ov': 'tears'}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, (5,))

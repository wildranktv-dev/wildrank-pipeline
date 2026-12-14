"""Direction for hzp21-gambit-bombardier-beetle (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'bombardier', 'pos': (330, 1120, 1.4), 'hab': 'cloudforest', 'animal': 'bomb', 'title': ['REAL-LIFE GAMBIT?', 'who has explosive power?'], 'verdict': ['REAL-LIFE GAMBIT:', 'BOMBARDIER BEETLE'], 'next': ['NEXT: REAL-LIFE CYCLOPS', '(Zip bet on a laser pointer)'], 'cards': [{'title': 'DEFENSIVE SPRAY', 'big': '~100 °C', 'small': 'MIT / Science (2015)'}, {'title': 'PULSES PER SECOND', 'big': '~370–735', 'small': 'X-ray video, Arndt et al. (2015)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'anim': {'spray': [0.0, 1.0]}, 'pos': (420, 1120, 1.3), 'card': 0, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'proud', 'state': {'spray': 1.0}, 'pos': (420, 1120, 1.3), 'card': 1, 'card_at': 0.2, 'fx': 'flash'}, {'k': 'cut', 'expr': 'smug', 'state': {'spray': 1.0}, 'pos': (420, 1120, 1.3)}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'hoot', 'moods': ['curious', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 10}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, (5,))

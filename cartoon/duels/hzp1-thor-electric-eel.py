"""Direction for hzp1-thor-electric-eel (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'eel', 'pos': (560, 1180, 1.1), 'hab': 'river', 'title': ['REAL-LIFE THOR?', 'who has the lightning?'], 'verdict': ['REAL-LIFE THOR:', 'ELECTRIC EEL (860 V)'], 'next': ['NEXT: REAL-LIFE ANT-MAN', '(Zip bet on the elephant)'], 'cards': [{'title': 'MEASURED SHOCK', 'rows': [['Electrophorus voltai', '860 V', 0.95, [0.95, 0.75, 0.2]], ['Wall socket (US)', '~120 V', 0.14, [0.6, 0.6, 0.65]]]}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.15}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.3, 'fx': 'flash'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'wide', 'moods': ['dramatic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'eel'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, (2, 5))

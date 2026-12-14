"""Direction for hzp5-thing-scaly-foot-snail (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'ironsnail', 'pos': (250, 1180, 1.4), 'hab': 'deepsea', 'title': ['REAL-LIFE THING?', 'who has the toughest armor?'], 'verdict': ['REAL-LIFE THING:', 'SCALY-FOOT SNAIL'], 'next': ['NEXT: REAL-LIFE LOKI', '(Zip bet on his uncle)'], 'cards': [{'title': 'WHERE IT LIVES', 'big': '2,400–2,900 m', 'small': 'hydrothermal vents, Indian Ocean'}, {'title': 'ARMOR', 'big': 'IRON SULFIDE', 'small': 'the only known living animal with it in its skeleton'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.12}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.3, 'state': {'glint': 1.0}}, {'k': 'cut', 'expr': 'proud', 'card': 1, 'card_at': 0.1, 'state': {'glint': 1.0}}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'wide', 'moods': ['dramatic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'snail'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

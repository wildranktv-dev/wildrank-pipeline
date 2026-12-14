"""Direction for hzp8-magneto-sea-turtle (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'turtle', 'pos': (360, 1100, 1.4), 'hab': 'ocean', 'title': ['REAL-LIFE MAGNETO?', 'who controls magnetism?'], 'verdict': ['REAL-LIFE MAGNETO:', 'LOGGERHEAD SEA TURTLE'], 'next': ["NEXT: REAL-LIFE M'BAKU", '(Zip bet on a very big cat)'], 'cards': [{'title': 'HOW THEY FIND HOME', 'big': 'MAGNETIC MAP', 'small': 'each coast has its own magnetic signature'}, {'title': 'NESTS STUDIED (FLORIDA)', 'big': '19 YEARS', 'small': 'Brothers & Lohmann, Current Biology (2015)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'state': {'field': True}, 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'state': {'field': True}, 'card': 0, 'card_at': 0.15}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'cut', 'expr': 'proud', 'state': {'field': True}, 'card': 1, 'card_at': 0.1}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'state': {'field': True}, 'zoom': 0.3}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'turtle'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

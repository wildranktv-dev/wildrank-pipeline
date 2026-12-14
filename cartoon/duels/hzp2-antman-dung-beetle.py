"""Direction for hzp2-antman-dung-beetle (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'beetle', 'pos': (540, 1180, 1.6), 'hab': 'soil', 'title': ['REAL-LIFE ANT-MAN?', 'tiny and super strong'], 'verdict': ['REAL-LIFE ANT-MAN:', 'DUNG BEETLE (1,141x)'], 'next': ['NEXT: REAL-LIFE INVISIBLE WOMAN', '(Zip bet on a ghost)'], 'cards': [{'title': 'PULLS x ITS BODY WEIGHT', 'rows': [['Onthophagus taurus', '1,141x', 0.95, [0.55, 0.45, 0.3]], ['Rhinoceros beetle (often cited)', '~850x', 0.7, [0.6, 0.6, 0.65]]]}, {'title': 'FOR A 70 KG HUMAN', 'big': '~80 TONNES', 'small': 'about six full double-decker buses'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.12}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'proud', 'card': 1, 'card_at': 0.1}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.25, 'state': {'pull': 1.0}}, {'k': 'hoot', 'moods': ['curious', 'nervous']}, {'k': 'zip', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'beetle'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

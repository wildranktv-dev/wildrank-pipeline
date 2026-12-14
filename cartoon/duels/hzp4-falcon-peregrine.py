"""Direction for hzp4-falcon-peregrine (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'falcon', 'pos': (360, 1160, 1.2), 'hab': 'sky', 'title': ['REAL-LIFE FALCON?', 'who flies fastest?'], 'verdict': ['REAL-LIFE FALCON:', 'PEREGRINE FALCON'], 'next': ['NEXT: REAL-LIFE THING', '(Zip bet on a rock)'], 'cards': [{'title': 'HUNTING DIVE', 'rows': [['Peregrine falcon', '320+ km/h', 0.7, [0.42, 0.48, 0.6]], ['Highway speed', '~110 km/h', 0.24, [0.6, 0.6, 0.65]]]}, {'title': 'RECORD DIVE (1999)', 'big': '~389 km/h', 'small': 'trained falcon, from a plane (Guinness)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.15}, {'k': 'cut', 'expr': 'proud', 'state': {'dive': True}, 'pos': [250, 1160, 1.05], 'card': 0, 'card_at': 0.15}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.2}, {'k': 'cut', 'expr': 'proud', 'state': {'dive': True}, 'pos': [250, 1160, 1.05], 'card': 1, 'card_at': 0.1}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'state': {'dive': True}, 'pos': [250, 1160, 1.05], 'zoom': 0.3}, {'k': 'wide', 'moods': ['dramatic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'falcon'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

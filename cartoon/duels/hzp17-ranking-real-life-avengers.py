"""Direction for hzp17-ranking-real-life-avengers (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'beakedwhale', 'pos': (330, 900, 0.95), 'hab': 'ocean', 'animal': 'whale', 'title': ['RANKING THE REAL-LIFE AVENGERS', 'rule: times better than the human best'], 'verdict': ['#1 REAL-LIFE AVENGER:', "CUVIER'S BEAKED WHALE (~14x)"], 'next': ['NEXT: REAL-LIFE BEAST', '(Zip bet on a bodybuilder who reads)'], 'cards': [{'title': 'FALCON DIVE vs USAIN BOLT', 'big': '~7x', 'small': '320+ km/h vs ~44.7 km/h (a dive is not a sprint!)'}, {'title': 'ELECTRIC EEL vs US OUTLET', 'big': '~7x', 'small': '860 V vs 120 V'}, {'title': 'TIMES THE HUMAN BEST', 'rows': [['#1 Beaked whale (depth)', '~14x', 1.0, (0.3, 0.45, 0.75)], ['#2 Peregrine (speed)', '~7x', 0.5, (0.85, 0.55, 0.25)], ['#2 Electric eel (volts)', '~7x', 0.5, (0.42, 0.62, 0.32)]]}, {'title': 'HONOURABLE MENTION', 'big': '1,141x ITS WEIGHT', 'small': 'dung beetle pull (Knell & Simmons, 2010)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['curious', 'excited']}, {'k': 'cut', 'hab': 'sky', 'actors': [{'draw': 'falcon', 'pos': [360, 1000, 1.3], 'expr': 'proud', 'who': None, 't': False, 'state': {'dive': True}}], 'card': 0, 'card_at': 0.35}, {'k': 'cut', 'hab': 'river', 'actors': [{'draw': 'eel', 'pos': [380, 1100, 1.05], 'expr': 'proud', 'who': None, 't': True, 'state': {}}], 'card': 1, 'card_at': 0.35}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 6}, {'k': 'cut', 'actors': [{'draw': 'beakedwhale', 'pos': [330, 1050, 0.85], 'expr': 'proud', 'who': None, 't': True, 'state': {'dive': True}}], 'card': 2, 'card_at': 0.3}, {'k': 'cut', 'actors': [{'draw': 'beakedwhale', 'pos': [330, 900, 0.95], 'expr': 'smug', 'who': 'whale', 't': True, 'state': {}}], 'zoom': 0.15, 'zoom_at': (520, 760)}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 9}, {'k': 'cut', 'hab': 'soil', 'actors': [{'draw': 'beetle', 'pos': [360, 1150, 1.3], 'expr': 'proud', 'who': None, 't': False, 'state': {}}], 'card': 3, 'card_at': 0.3}, {'k': 'cut', 'hab': 'soil', 'actors': [{'draw': 'beetle', 'pos': [360, 1150, 1.4], 'expr': 'smug', 'who': 'beetle', 't': False, 'state': {}}], 'zoom': 0.15, 'zoom_at': (360, 900)}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 6, 'ov': 'tears'}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, ())

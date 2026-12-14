"""Direction for hzp20-winter-soldier-beaver (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'beaver', 'pos': (360, 1180, 1.25), 'hab': 'river', 'animal': 'beaver', 'title': ['REAL-LIFE WINTER SOLDIER?', 'who has real metal?'], 'verdict': ['REAL-LIFE WINTER SOLDIER:', 'BEAVER'], 'next': ['NEXT: REAL-LIFE GAMBIT', '(Zip bet on fireworks)'], 'cards': [{'title': 'NORTH AMERICAN BEAVER', 'big': '16–30 kg', 'small': "Smithsonian's National Zoo: 35–65 lb"}, {'title': 'FRONT-TEETH ENAMEL', 'big': 'IRON-RICH', 'small': 'Gordon et al., Science (2015)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.3, 'card': 1, 'card_at': 0.3}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'proud', 'card': 1, 'card_at': 0.1}, {'k': 'cut', 'expr': 'smug', 'state': {'gnaw': True}, 'zoom': 0.15}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'expr': 'smug', 'state': {'gnaw': True}, 'zoom': 0.3}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

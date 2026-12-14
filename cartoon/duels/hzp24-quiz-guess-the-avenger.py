"""Direction for hzp24-quiz-guess-the-avenger (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'beetle', 'pos': (360, 1150, 1.3), 'hab': 'soil', 'animal': 'none', 'title': ['GUESS THE REAL-LIFE AVENGER', '3 animals, 3 superpowers'], 'verdict': ["ZIP'S SCORE:", '1 OUT OF 3'], 'next': ['NEXT: BACK TO WHO WOULD WIN?', '(new duels every day)'], 'cards': [{'title': 'ROUND 1: WHICH HERO?', 'big': '1,141x ITS WEIGHT', 'small': 'pull strength'}, {'title': 'ANSWER: ANT-MAN', 'big': 'DUNG BEETLE', 'small': 'Knell & Simmons (2010)'}, {'title': 'ROUND 2: WHICH HERO?', 'big': '2,992 m DIVE', 'small': 'on one breath'}, {'title': 'ANSWER: NAMOR', 'big': 'BEAKED WHALE', 'small': 'Schorr et al. (2014)'}, {'title': 'ROUND 3: WHICH HERO?', 'big': '~89% BLOOD HIDDEN', 'small': 'turns almost see-through'}, {'title': 'ANSWER: INVISIBLE WOMAN', 'big': 'GLASS FROG', 'small': 'Taboada et al., Science (2022)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'cut', 'hab': 'soil', 'actors': [{'draw': 'beetle', 'pos': [360, 1150, 1.3], 'expr': 'smug', 'who': None, 't': False, 'state': {}}], 'card': 0, 'card_at': 0.1}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 7}, {'k': 'cut', 'hab': 'soil', 'actors': [{'draw': 'beetle', 'pos': [360, 1150, 1.3], 'expr': 'proud', 'who': None, 't': False, 'state': {}}], 'card': 1, 'card_at': 0.05}, {'k': 'cut', 'hab': 'ocean', 'actors': [{'draw': 'beakedwhale', 'pos': [330, 1050, 0.85], 'expr': 'smug', 'who': None, 't': True, 'state': {'dive': True}}], 'card': 2, 'card_at': 0.1}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'cut', 'hab': 'ocean', 'actors': [{'draw': 'beakedwhale', 'pos': [330, 900, 0.95], 'expr': 'proud', 'who': None, 't': True, 'state': {}}], 'card': 3, 'card_at': 0.05}, {'k': 'cut', 'hab': 'rainforest', 'actors': [{'draw': 'glassfrog', 'pos': [360, 1110, 1.3], 'expr': 'smug', 'who': None, 't': False, 'state': {'clear': 1.0}}], 'card': 4, 'card_at': 0.1}, {'k': 'zipx', 'moods': ['neutral', 'nervous']}, {'k': 'cut', 'hab': 'rainforest', 'actors': [{'draw': 'glassfrog', 'pos': [360, 1110, 1.3], 'expr': 'proud', 'who': None, 't': False, 'state': {'clear': 1.0}}], 'card': 5, 'card_at': 0.05}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 9}, {'k': 'wide', 'moods': ['sarcastic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, ())

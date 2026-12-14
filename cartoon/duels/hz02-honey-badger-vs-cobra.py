"""Direction for hz02-honey-badger-vs-cobra (duels, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'sign': 'duel', 'draw': 'badger', 'pos': (300, 1100, 1.0), 'hab': 'savanna', 'animal': 'badger', 'title': ['HONEY BADGER vs COBRA', 'who would win?'], 'verdict': ['VERDICT: HONEY BADGER', '(usually — snakes sometimes win)'], 'next': ['NEXT DUEL: GORILLA vs GRIZZLY', '(Zip already has a bet)'], 'cards': [{'title': 'HONEY BADGER WEIGHT', 'big': '~6–14 kg', 'small': 'National Geographic: 13–30 lb'}, {'title': 'COBRA TOXIN TARGET', 'big': 'MUTATED', 'small': 'the receptor it grabs (Drabeck et al., Toxicon 2015)'}, {'title': 'SAME TRICK EVOLVED IN', 'big': 'MONGOOSE · HEDGEHOG · PIG', 'small': 'convergent evolution (Drabeck et al., 2015)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sad', 'excited']}, {'k': 'cut', 'actors': [{'draw': 'cobra', 'pos': [360, 1180, 1.35], 'expr': 'smug', 'who': 'cobra', 't': True, 'state': {}}], 'zoom': 0.12, 'zoom_at': (360, 800)}, {'k': 'cut', 'actors': [{'draw': 'badger', 'pos': [290, 1100, 1.0], 'expr': 'proud', 'who': 'badger', 't': True, 'state': {}}], 'card': 0, 'card_at': 0.3}, {'k': 'cut', 'actors': [{'draw': 'badger', 'pos': [220, 1120, 0.75], 'expr': 'smug', 'who': 'badger', 't': True, 'state': {}}, {'draw': 'cobra', 'pos': [585, 1135, 0.88], 'expr': 'smug', 'who': 'cobra', 't': True, 'state': {}}], 'card': 1, 'card_at': 0.15}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'actors': [{'draw': 'badger', 'pos': [290, 1100, 1.0], 'expr': 'proud', 'who': 'badger', 't': True, 'state': {}}], 'card': 2, 'card_at': 0.15}, {'k': 'cut', 'actors': [{'draw': 'cobra', 'pos': [360, 1180, 1.35], 'expr': 'scared', 'who': 'cobra', 't': True, 'state': {'hood': 0.2}}], 'zoom': 0.15, 'zoom_at': (360, 800)}, {'k': 'cut', 'actors': [{'draw': 'badger', 'pos': [190, 1120, 0.75], 'expr': 'proud', 'who': 'badger', 't': True, 'state': {}, 'move': [60, 0]}, {'draw': 'cobra', 'pos': [585, 1135, 0.88], 'expr': 'scared', 'who': 'cobra', 't': True, 'state': {'hood': 0.3}}]}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zip', 'moods': ['neutral', 'happy']}, {'k': 'cut', 'actors': [{'draw': 'badger', 'pos': [290, 1100, 1.0], 'expr': 'smug', 'who': 'badger', 't': True, 'state': {}}], 'zoom': 0.35, 'zoom_at': (560, 960)}, {'k': 'zipx', 'moods': ['neutral', 'nervous'], 'shake': 7, 'ov': 'tears'}]}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, (11,))

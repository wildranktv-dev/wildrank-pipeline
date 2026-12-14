"""Direction for hzp3-invisible-woman-glass-frog (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'glassfrog', 'pos': (360, 1080, 1.35), 'hab': 'rainforest', 'title': ['REAL-LIFE INVISIBLE WOMAN?', 'now you see it...'], 'verdict': ['REAL-LIFE INVISIBLE WOMAN:', 'THE GLASS FROG'], 'next': ['NEXT: REAL-LIFE FALCON', '(Zip bet on a pigeon with a jetpack)'], 'cards': [{'title': 'WHILE SLEEPING', 'big': '~89%', 'small': 'of red blood cells packed into the liver'}, {'title': 'TRANSPARENCY', 'big': '2-3x', 'small': 'more see-through (Science, 2022)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.15}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'cut', 'expr': 'smug', 'anim': {'clear': [0, 1]}}, {'k': 'cut', 'expr': 'smug', 'state': {'clear': 1.0}, 'card': 0, 'card_at': 0.1}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'state': {'clear': 1.0}, 'card': 1, 'card_at': 0.05}, {'k': 'wide', 'moods': ['dramatic', 'excited'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'frog'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 9, ())

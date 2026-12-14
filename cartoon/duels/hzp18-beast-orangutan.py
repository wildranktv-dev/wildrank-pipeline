"""Direction for hzp18-beast-orangutan (real-life-powers, Hoot & Zip daily run 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'orangutan', 'pos': (360, 1180, 1.05), 'hab': 'cloudforest', 'animal': 'orang', 'title': ['REAL-LIFE BEAST?', 'strong AND smart?'], 'verdict': ['REAL-LIFE BEAST:', 'SUMATRAN ORANGUTAN'], 'next': ['NEXT: REAL-LIFE THOR vs DOOM', '(eel vs pangolin, Zip already bet)'], 'cards': [{'title': 'THE MEDICINAL VINE', 'big': 'AKAR KUNING', 'small': 'Fibraurea tinctoria (Laumer et al., 2024)'}, {'title': 'WOUND CLOSED IN', 'big': '5 DAYS', 'small': 'Laumer et al., Scientific Reports (2024)'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'proud', 'zoom': 0.12}, {'k': 'cut', 'expr': 'proud', 'state': {'leaf': True}, 'card': 0, 'card_at': 0.35}, {'k': 'cut', 'expr': 'smug', 'state': {'leaf': True}, 'zoom': 0.2}, {'k': 'cut', 'expr': 'proud', 'state': {'leaf': True}, 'card': 1, 'card_at': 0.2}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 8}, {'k': 'cut', 'expr': 'smug', 'zoom': 0.25}, {'k': 'zip', 'moods': ['neutral', 'nervous']}, {'k': 'hoot', 'moods': ['sarcastic', 'nervous']}, {'k': 'wide', 'moods': ['dramatic', 'nervous'], 'ov': 'verdict'}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}]}


def build_shots(tl, K):
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

"""Direction for hzp6-loki-mimic-octopus (Real-Life Powers, owner 14/12/2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402

CFG = {'draw': 'octopus', 'pos': (360, 1100, 1.5), 'hab': 'seafloor', 'title': ['REAL-LIFE LOKI?', 'the master of disguise'], 'verdict': ['REAL-LIFE LOKI:', 'MIMIC OCTOPUS'], 'next': ['NEXT: REAL-LIFE DOCTOR DOOM', '(Zip bet on a toaster with a mask)'], 'cards': [{'title': 'DISGUISES SEEN', 'big': 'LIONFISH · SEA SNAKE · FLATFISH', 'small': 'Norman, Finn & Tregenza, Proc. R. Soc. B (2001)'}, {'title': 'KNOWN TO SCIENCE SINCE', 'big': '1998', 'small': 'Indonesia; named Thaumoctopus mimicus in 2005'}], 'shots': [{'k': 'wide', 'moods': ['neutral', 'excited'], 'ov': 'title'}, {'k': 'hoot', 'moods': ['sarcastic', 'excited']}, {'k': 'cut', 'expr': 'smug', 'state': {'mode': 'lionfish'}, 'zoom': 0.15}, {'k': 'zipx', 'moods': ['neutral', 'shout'], 'shake': 9}, {'k': 'cut', 'expr': 'smug', 'state': {'mode': 'lionfish'}}, {'k': 'cut', 'expr': 'smug', 'state': {'mode': 'snake'}, 'zoom': 0.2}, {'k': 'cut', 'expr': 'proud', 'state': {'mode': 'snake'}, 'card': 0, 'card_at': 0.1}, {'k': 'zip', 'moods': ['neutral', 'excited']}, {'k': 'hoot', 'moods': ['curious', 'nervous']}, {'k': 'cut', 'expr': 'proud', 'state': {'mode': 'octopus'}, 'zoom': 0.25}, {'k': 'cut', 'expr': 'smug', 'state': {'mode': 'octopus'}, 'card': 1, 'card_at': 0.15}, {'k': 'zipx', 'moods': ['sarcastic', 'excited']}], 'animal': 'octopus'}


def build_shots(tl, K):
    for c in CFG["cards"]:
        for r in c.get("rows", []):
            r[3] = tuple(r[3])
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

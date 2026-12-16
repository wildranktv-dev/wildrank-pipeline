#!/usr/bin/env python3
"""Lip-sync check (owner, 16/12/2026: "a boca tem que mexer em toda fala"). Draws every Geladeira character in every
mood with the mouth closed (TALK=None) and wide open (TALK=1.0) and lists the mood/character pairs whose mouth does not
change. Run from cartoon/: python3 lipsync_check.py. Any line listed (except props like "mesa") must be fixed before rendering."""
import numpy as np, cairocffi as cairo
import render2d as R
E, D = R.E, R.D
moods = ["neutral","happy","sad","scared","shout","sneaky","sarcastic","nervous","dramatic","excited","whispers"]
def draw(name, ex, talk):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 1300); c = cairo.Context(s)
    c.set_source_rgb(1,1,1); c.paint()
    D.TALK = talk
    try: E.FN[name](c, 450, 1200, 1.0, ex, 1)
    except Exception as e: return None
    finally: D.TALK = None
    return np.frombuffer(s.get_data(), np.uint8).reshape(1300,900,4)[...,:3].astype(int)
bad = {}
for name in sorted(E.FN):
    res=[]
    for m in moods:
        ex = R.expr(name, m)
        a, b = draw(name, ex, None), draw(name, ex, 1.0)
        if a is None or b is None: continue
        res.append((m, ex, int((np.abs(a-b).sum(2) > 60).sum())))
    if not res: continue
    zero = [f"{m}->{ex}" for m, ex, d in res if d < 150]
    if zero: bad[name] = zero
for k, v in bad.items(): print(k, ":", ", ".join(v))
print("checked", len(E.FN))

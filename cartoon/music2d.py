#!/usr/bin/env python3
"""Little music for the 2D episodes (owner, 13/12/2026: "no final coloque musiquinhas e precisa ser engraçado").
All synthesized here (no third-party music, no copyright): a soft ukulele/marimba bed under the dialogue that ducks
under the voices and STOPS right before the punchline (silence makes the joke land), and an ending jingle per ending
type: happy "ta-da" run, sad trombone "wah-wah-waaah", suspense "tan-tan-TAAAN", loop "boing" reprise.
"""
import numpy as np

SR = 44100


def _t(L):
    return np.arange(L) / SR


def pluck(f, dur, bright=1.0):
    """Ukulele/marimba-like note: a few decaying harmonics."""
    L = int(dur * SR); t = _t(L)
    sig = np.zeros(L)
    for k, a in enumerate((1.0, 0.5 * bright, 0.28 * bright, 0.12 * bright), start=1):
        sig += a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (4 + 3 * k))
    return sig * np.minimum(1, t / 0.004)


def brass(f0, f1, dur, vib=6.0):
    """Muted trombone-ish note gliding f0 -> f1 (harmonic sawtooth, vibrato, soft lowpass)."""
    L = int(dur * SR); t = _t(L)
    f = np.linspace(f0, f1, L) * (1 + 0.012 * np.sin(2 * np.pi * vib * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = sum(np.sin(k * ph) / k for k in range(1, 9))
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08)
    sig = np.convolve(sig, np.ones(6) / 6, mode="same")
    return sig * env


NOTE = {n: 261.63 * 2 ** (i / 12) for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def chord(name):
    root = {"C": "C", "Am": "A", "F": "F", "G": "G", "Dm": "D", "E": "E"}[name]
    f = NOTE[root] / 2
    third = 3 if name.endswith("m") else 4
    return [f, f * 2 ** (third / 12), f * 2 ** (7 / 12), f * 2]


def bed(total, speech, stop_at, bpm=104):
    """Quiet strummed progression for the whole episode. speech = [(start, end)] of spoken lines (ducking);
    stop_at = time where the bed stops (just before the punchline)."""
    n = int(total * SR)
    out = np.zeros(n)
    beat = 60.0 / bpm
    prog = ["C", "Am", "F", "G"]
    t, i = 0.0, 0
    while t < stop_at - 0.05:
        ch = chord(prog[(i // 4) % 4])
        # off-beat strum pattern: bass on 1, chord on 2 and 4, little lead pick on 3
        if i % 4 == 0:
            sig = pluck(ch[0] / 2, 0.5, 0.6) * 0.9
        elif i % 2 == 1:
            sig = sum(pluck(f, 0.35) * (0.6 - 0.1 * j) for j, f in enumerate(ch[1:]))
            sig = np.concatenate([np.zeros(int(0.012 * SR)), sig])  # strum spread
        else:
            sig = pluck(ch[2] * 2, 0.25, 1.2) * 0.5
        s0 = int(t * SR); e = min(n, s0 + len(sig))
        out[s0:e] += sig[: e - s0]
        t += beat / 2; i += 1
    # ducking under the voices
    g = np.ones(n)
    for a, b in speech:
        g[int(max(0, a - 0.05) * SR):int(min(total, b + 0.1) * SR)] = 0.45
    g = np.convolve(g, np.ones(2205) / 2205, mode="same")
    fade = np.ones(n); s = int(stop_at * SR)
    fade[s:] = 0; fade[max(0, s - 6000):s] = np.linspace(1, 0, min(6000, s))
    return (out * g * fade * 0.05).astype(np.float32)


def jingle(kind):
    """Ending jingle (2-3 s) by ending type."""
    parts = []
    if kind in ("plano_falha", "confissao", "sad"):
        for f0, f1, d in ((392, 392, 0.32), (370, 370, 0.32), (349, 349, 0.32), (330, 300, 1.1)):
            parts.append(brass(f0 / 2, f1 / 2, d, vib=7 if d > 1 else 0.1))
            parts.append(np.zeros(int(0.04 * SR)))
        sig = np.concatenate(parts) * 0.55
    elif kind == "gancho":
        for f, d in ((147, 0.22), (139, 0.22), (110, 1.3)):
            L = int(d * SR); t = _t(L)
            s = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.3 * np.sin(6 * np.pi * f * t)) * np.exp(-t * (1.2 / d))
            parts.append(s / 1.8); parts.append(np.zeros(int(0.12 * SR)))
        sig = np.concatenate(parts) * 0.9
    elif kind == "loop":
        L = int(0.35 * SR); t = _t(L)
        boing = np.sin(2 * np.pi * np.cumsum(np.linspace(180, 520, L)) / SR) * np.exp(-t * 6)
        run = np.concatenate([pluck(NOTE[n] * 2, 0.16, 1.3) for n in ("C", "E", "G", "E", "C")])
        sig = np.concatenate([boing * 0.6, run * 0.7, pluck(NOTE["G"] * 2, 0.8, 1.2) * 0.8])
    else:  # happy ta-da: quick xylophone run up + strummed C chord
        run = np.concatenate([pluck(NOTE[n] * 2 * (2 if k > 4 else 1), 0.09, 1.4) for k, n in enumerate(("C", "D", "E", "F", "G", "A", "B", "C"))])
        ch = sum(pluck(f * 2, 1.4, 1.1) for f in chord("C")) / 2.5
        sig = np.concatenate([run * 0.7, np.zeros(int(0.05 * SR)), ch])
    return sig.astype(np.float32)

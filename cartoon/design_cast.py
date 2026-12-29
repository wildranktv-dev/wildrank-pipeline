#!/usr/bin/env python3
"""Geladeira da Vó — full cast proposal for the owner's approval (owner, 13/12/2026: "crie a neta e outros
personagens, pelo menos 50, inclusive os que já existem, e aí eu falo qual precisa mudar").

Style v3 (studied from the reference channel): thin clean ink line, flat muted colours with at most one soft shadow,
big bulging eyes with heavy lids, extreme mouths, noodle arms, stick legs. Every character has a number, a name and
a one-line personality (the comedy engine), so the owner can answer "muda o 7 e o 23".

    python cartoon/design_cast.py <out_dir>   -> elenco_1.png ... elenco_4.png
"""
import math
import random
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
import design_c as C  # noqa: E402
from design_b import INK, SK, ell, line, shape, smooth, eye, mouth, noodle_arm, label, paper, face  # noqa: E402

LW = 3.2


# ---------------------------------------------------------------- generic object character
def body_pts(kind, x, yb, w, h):
    top = yb - h
    if kind == "oval":
        return ell(x, yb - h / 2, w / 2, h / 2, 40)
    if kind == "round":
        return [(x + w / 2 * (1 + 0.04 * math.cos(5 * a)) * math.cos(a), yb - h / 2 - h / 2 * (1 + 0.04 * math.cos(5 * a)) * math.sin(a))
                for a in [2 * math.pi * k / 40 for k in range(40)]]
    if kind == "box":
        r = min(w, h) * 0.12
        return smooth([(x - w / 2, yb), (x - w / 2, top + r), (x - w / 2 + r, top), (x + w / 2 - r, top), (x + w / 2, top + r), (x + w / 2, yb)], 3)
    if kind == "carton":
        return [(x - w / 2, yb), (x - w / 2, top + h * 0.22), (x, top), (x + w / 2, top + h * 0.22), (x + w / 2, yb)]
    if kind == "bottle":
        return smooth([(x - w / 2, yb), (x - w * 0.52, yb - h * 0.55), (x - w * 0.2, yb - h * 0.75), (x - w * 0.16, top),
                       (x + w * 0.16, top), (x + w * 0.2, yb - h * 0.75), (x + w * 0.52, yb - h * 0.55), (x + w / 2, yb)], 5)
    if kind == "jar":
        return smooth([(x - w / 2, yb), (x - w * 0.55, yb - h * 0.5), (x - w / 2, top + h * 0.1), (x + w / 2, top + h * 0.1),
                       (x + w * 0.55, yb - h * 0.5), (x + w / 2, yb)], 4)
    if kind == "pot":  # cooking pot / cylinder
        return smooth([(x - w / 2, yb), (x - w / 2, top + h * 0.1), (x + w / 2, top + h * 0.1), (x + w / 2, yb)], 2)
    if kind == "drop":  # onion / garlic / teardrop
        return smooth([(x, top), (x + w * 0.18, top + h * 0.25), (x + w / 2, yb - h * 0.35), (x + w * 0.35, yb - h * 0.05), (x, yb),
                       (x - w * 0.35, yb - h * 0.05), (x - w / 2, yb - h * 0.35), (x - w * 0.18, top + h * 0.25)], 6)
    if kind == "cone":  # carrot
        return smooth([(x - w / 2, top), (x + w / 2, top), (x + w * 0.08, yb), (x - w * 0.08, yb)], 4)
    if kind == "wedge":  # cheese
        return [(x - w / 2, yb), (x - w / 2, top + h * 0.35), (x + w / 2, top), (x + w / 2, yb)]
    if kind == "sack":
        return smooth([(x - w / 2, yb), (x - w * 0.55, yb - h * 0.6), (x - w * 0.3, top + h * 0.12), (x - w * 0.15, top), (x, top + h * 0.1),
                       (x + w * 0.15, top), (x + w * 0.3, top + h * 0.12), (x + w * 0.55, yb - h * 0.6), (x + w / 2, yb)], 5)
    if kind == "bean":
        return smooth([(x - w / 2, yb - h * 0.2), (x - w * 0.45, top + h * 0.15), (x, top), (x + w * 0.45, top + h * 0.15), (x + w / 2, yb - h * 0.2),
                       (x + w * 0.2, yb), (x, yb - h * 0.12), (x - w * 0.2, yb)], 6)
    if kind == "dome":  # pudim / pavê / panetone
        return smooth([(x - w / 2, yb), (x - w * 0.46, top + h * 0.2), (x - w * 0.25, top), (x + w * 0.25, top), (x + w * 0.46, top + h * 0.2), (x + w / 2, yb)], 5)
    if kind == "screen":
        return [(x - w / 2, yb - h * 0.12), (x - w / 2, top), (x + w / 2, top), (x + w / 2, yb - h * 0.12)]
    return ell(x, yb - h / 2, w / 2, h / 2, 40)


def obj(c, x, yb, s, spec, seed):
    """spec: kind, w, h, col, mood, face (fy fraction), er, pre(c,x,yb,w,h,s), post(c,x,yb,w,h,s), legs, arms ('up','down','hips','wave')"""
    w, h = spec["w"] * s, spec["h"] * s
    lean = spec.get("lean", 0.0)
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    leg = spec.get("legs", 0.0) * s
    yb2 = yb - leg
    if leg:
        for side in (-1, 1):
            lx = x + side * w * 0.18
            line(c, [(lx, yb2 - 4 * s), (lx + side * 4 * s, yb - 10 * s)], LW, seed + 70 + side)
            shape(c, smooth([(lx - side * 8 * s, yb), (lx - side * 8 * s, yb - 12 * s), (lx + side * 26 * s, yb - 14 * s), (lx + side * 28 * s, yb)], 4),
                  spec.get("shoe", (0.3, 0.25, 0.22)), 2.4, seed + 72 + side)
    if spec.get("under"):
        spec["under"](c, x, yb2, w, h, s, seed)
    pts = body_pts(spec["kind"], x, yb2, w, h)
    shape(c, pts, spec["col"], LW + 0.6, seed)
    if spec.get("tex"):
        spec["tex"](c, x, yb2, w, h, s, seed, pts)
    C.soft(c, pts, spec.get("shade", (0.3, 0.2, 0.15)), 0.16)
    if spec.get("post"):
        spec["post"](c, x, yb2, w, h, s, seed)
    fy = yb2 - h * spec.get("face", 0.55)
    er = spec.get("er", 26) * s
    face(c, x + spec.get("fx", 0) * s, fy, s, spec.get("mood", "excited"), spec.get("skin", spec["col"]), seed + 20, er=er)
    arms = spec.get("arms", "down")
    ay = yb2 - h * spec.get("arm_y", 0.42)
    aw = w * spec.get("arm_x", 0.5)
    if arms == "up":
        noodle_arm(c, x - aw, ay, x - aw - 60 * s, ay - 90 * s, -25 * s, seed + 30, lw=LW, fingers=4, splay=1.4)
        noodle_arm(c, x + aw, ay, x + aw + 60 * s, ay - 90 * s, 25 * s, seed + 31, lw=LW, fingers=4, splay=1.4)
    elif arms == "hips":
        noodle_arm(c, x - aw, ay, x - aw - 30 * s, ay + 30 * s, -30 * s, seed + 30, lw=LW, fingers=0)
        noodle_arm(c, x + aw, ay, x + aw + 30 * s, ay + 30 * s, 30 * s, seed + 31, lw=LW, fingers=0)
    elif arms == "wave":
        noodle_arm(c, x - aw, ay, x - aw - 45 * s, ay + 50 * s, -15 * s, seed + 30, lw=LW, fingers=4)
        noodle_arm(c, x + aw, ay, x + aw + 50 * s, ay - 80 * s, 30 * s, seed + 31, lw=LW, fingers=4, splay=1.3)
    elif arms != "none":
        noodle_arm(c, x - aw, ay, x - aw - 35 * s, ay + 60 * s, -12 * s, seed + 30, lw=LW, fingers=4)
        noodle_arm(c, x + aw, ay, x + aw + 35 * s, ay + 60 * s, 12 * s, seed + 31, lw=LW, fingers=4)
    if spec.get("top"):
        spec["top"](c, x, yb2, w, h, s, seed)
    c.restore()


# ---------------------------------------------------------------- generic human (v3 proportions)
def human(c, x, yb, s, spec, seed):
    """spec: age kid|adult|old, skin, hair (curly|bun|pigtails|bald|long|short|ponytail|bob), hair_col, glasses,
    mustache, beard, top_col, bottom ('shorts'|'pants'|'skirt'|'dress'), bottom_col, apron, mood, extra(c,...)"""
    age = spec.get("age", "adult")
    hr = {"kid": 140, "adult": 120, "old": 118}[age] * s
    body_h = {"kid": 300, "adult": 430, "old": 400}[age] * s
    hx, hy = x, yb - body_h - hr * 0.8
    skin = spec.get("skin", SK)
    lean = spec.get("lean", 0.0)
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    leg_h = body_h * 0.4
    bw = {"kid": 62, "adult": 78, "old": 82}[age] * s * spec.get("wide", 1.0)
    bottom = spec.get("bottom", "pants")
    for side in (-1, 1):  # legs + shoes
        lx = x + side * bw * 0.42
        if bottom in ("pants",):
            shape(c, [(lx - 16 * s, yb - leg_h), (lx + 16 * s, yb - leg_h), (lx + 15 * s, yb - 22 * s), (lx - 15 * s, yb - 22 * s)], spec.get("bottom_col", (0.35, 0.42, 0.6)), LW, seed + side)
        else:
            line(c, [(lx, yb - leg_h), (lx + side * 4 * s, yb - 22 * s)], LW, seed + side)
        shape(c, smooth([(lx - side * 14 * s, yb), (lx - side * 14 * s, yb - 24 * s), (lx + side * 18 * s, yb - 28 * s), (lx + side * 36 * s, yb - 12 * s), (lx + side * 36 * s, yb)], 5),
              spec.get("shoe", (0.95, 0.95, 0.93)), LW, seed + 3 + side)
    torso_top = yb - body_h
    if bottom == "dress":
        dress = smooth([(x - bw * 1.25, yb - leg_h * 0.7), (x - bw * 0.9, torso_top + body_h * 0.1), (x - bw * 0.5, torso_top), (x + bw * 0.5, torso_top),
                        (x + bw * 0.9, torso_top + body_h * 0.1), (x + bw * 1.25, yb - leg_h * 0.7)], 5)
        shape(c, dress, spec.get("top_col", (0.5, 0.6, 0.85)), LW, seed + 8)
        r = random.Random(seed)
        for _ in range(int(18 * spec.get("dots", 1))):
            px, py = x + r.uniform(-0.9, 0.9) * bw, torso_top + r.uniform(0.15, 0.9) * (body_h - leg_h * 0.7)
            c.set_source_rgba(1, 1, 1, 0.8); c.arc(px, py, 4 * s, 0, 7); c.fill()
        C.soft(c, dress, (0.2, 0.2, 0.4), 0.15)
    else:
        bot = [(x - bw, yb - leg_h), (x - bw * 1.02, yb - leg_h - body_h * 0.22), (x + bw * 1.02, yb - leg_h - body_h * 0.22), (x + bw, yb - leg_h)]
        if bottom == "skirt":
            bot = [(x - bw * 1.35, yb - leg_h * 0.7), (x - bw, yb - leg_h - body_h * 0.22), (x + bw, yb - leg_h - body_h * 0.22), (x + bw * 1.35, yb - leg_h * 0.7)]
        shape(c, smooth(bot, 3), spec.get("bottom_col", (0.35, 0.42, 0.6)), LW, seed + 8)
        torso = smooth([(x - bw, yb - leg_h - body_h * 0.18), (x - bw * 1.08, torso_top + body_h * 0.18), (x - bw * 0.5, torso_top), (x + bw * 0.5, torso_top),
                        (x + bw * 1.08, torso_top + body_h * 0.18), (x + bw, yb - leg_h - body_h * 0.18)], 5)
        shape(c, torso, spec.get("top_col", (0.98, 0.8, 0.32)), LW, seed + 9)
        if spec.get("stripes"):
            c.save(); B.path(c, torso); c.clip()
            for k in range(8):
                c.set_source_rgba(1, 1, 1, 0.75); c.rectangle(x - 2 * bw, torso_top + k * 26 * s, 4 * bw, 10 * s); c.fill()
            c.restore(); line(c, torso, LW, seed + 9, closed=True)
        C.soft(c, torso, (0.4, 0.3, 0.1), 0.15)
    if spec.get("apron"):
        ap = smooth([(x - bw * 0.7, yb - leg_h * 0.9), (x - bw * 0.62, torso_top + body_h * 0.32), (x + bw * 0.62, torso_top + body_h * 0.32), (x + bw * 0.7, yb - leg_h * 0.9)], 3)
        shape(c, ap, (0.97, 0.95, 0.88), LW, seed + 10)
        shape(c, ell(x + bw * 0.25, yb - leg_h * 1.4, bw * 0.2, bw * 0.16, 16), (0.85, 0.45, 0.45), 2, seed + 11)
    # arms by mood
    mood = spec.get("mood", "neutral")
    sh = torso_top + body_h * 0.08
    pose = spec.get("arms", {"shout": "up", "happy": "up"}.get(mood, "down"))
    if pose == "up":
        noodle_arm(c, x - bw, sh, x - bw - 110 * s, sh - 120 * s, -30 * s, seed + 12, lw=LW, fingers=4, splay=1.4)
        noodle_arm(c, x + bw, sh, x + bw + 110 * s, sh - 120 * s, 30 * s, seed + 13, lw=LW, fingers=4, splay=1.4)
    elif pose == "hips":
        noodle_arm(c, x - bw, sh, x - bw * 1.05, sh + body_h * 0.32, -60 * s, seed + 12, lw=LW, fingers=0)
        noodle_arm(c, x + bw, sh, x + bw * 1.05, sh + body_h * 0.32, 60 * s, seed + 13, lw=LW, fingers=0)
    elif pose == "phone":
        noodle_arm(c, x - bw, sh, x - bw * 1.1, sh + body_h * 0.4, -10 * s, seed + 12, lw=LW, fingers=4)
        noodle_arm(c, x + bw, sh, hx + hr * 0.95, hy + hr * 0.2, 40 * s, seed + 13, lw=LW, fingers=4)
        shape(c, [(hx + hr * 0.85, hy - hr * 0.2), (hx + hr * 1.12, hy - hr * 0.22), (hx + hr * 1.14, hy + hr * 0.35), (hx + hr * 0.87, hy + hr * 0.37)], (0.2, 0.22, 0.26), 2.4, seed + 14)
    else:
        noodle_arm(c, x - bw, sh, x - bw * 1.15, sh + body_h * 0.42, -10 * s, seed + 12, lw=LW, fingers=4)
        noodle_arm(c, x + bw, sh, x + bw * 1.15, sh + body_h * 0.42, 10 * s, seed + 13, lw=LW, fingers=4)
    # head
    head = smooth([(hx - hr, hy + hr * 0.05), (hx - hr * 0.86, hy - hr * 0.62), (hx, hy - hr * 0.95), (hx + hr * 0.86, hy - hr * 0.62),
                   (hx + hr, hy + hr * 0.05), (hx + hr * 0.8, hy + hr * 0.7), (hx, hy + hr * 0.92), (hx - hr * 0.8, hy + hr * 0.7)], 6)
    hair = spec.get("hair", "short"); hc = spec.get("hair_col", (0.3, 0.2, 0.14))
    if hair in ("long", "pigtails", "bob"):  # hair behind the head
        if hair == "long":
            shape(c, smooth([(hx - hr * 1.1, hy + hr * 1.3), (hx - hr * 1.2, hy - hr * 0.5), (hx, hy - hr * 1.15), (hx + hr * 1.2, hy - hr * 0.5), (hx + hr * 1.1, hy + hr * 1.3)], 5), hc, LW, seed + 15)
        if hair == "bob":
            shape(c, smooth([(hx - hr * 1.15, hy + hr * 0.75), (hx - hr * 1.2, hy - hr * 0.4), (hx, hy - hr * 1.12), (hx + hr * 1.2, hy - hr * 0.4), (hx + hr * 1.15, hy + hr * 0.75)], 5), hc, LW, seed + 15)
        if hair == "pigtails":
            for side in (-1, 1):
                shape(c, C.curly_mass(hx + side * hr * 1.25, hy + hr * 0.1, hr * 0.42, hr * 0.5, seed + 16 + side), hc, LW, seed + 16 + side)
                shape(c, ell(hx + side * hr * 0.98, hy - hr * 0.2, hr * 0.12, hr * 0.1, 12), spec.get("bow", (0.92, 0.4, 0.55)), 2, seed + 18 + side)
    for side in (-1, 1):  # ears
        shape(c, ell(hx + side * hr * 1.0, hy + hr * 0.15, hr * 0.13, hr * 0.18, 16), skin, LW, seed + 19 + side)
    shape(c, head, skin, LW + 0.6, seed + 21)
    C.soft(c, head, (0.6, 0.35, 0.25), 0.12)
    if hair == "curly":
        shape(c, C.curly_mass(hx, hy - hr * 0.42, hr * 1.0, hr * 0.62, seed + 22), hc, LW, seed + 22)
    elif hair == "bun":  # vó-style grey curls + bun
        B.curls(c, hx, hy - hr * 0.55, hr * 0.95, hr * 0.5, seed + 22, n=14, col=hc)
        shape(c, ell(hx, hy - hr * 1.05, hr * 0.32, hr * 0.26, 20), hc, LW, seed + 23)
    elif hair == "bald":
        for side in (-1, 1):
            shape(c, C.curly_mass(hx + side * hr * 0.82, hy - hr * 0.1, hr * 0.28, hr * 0.32, seed + 22 + side), hc, LW, seed + 24 + side)
        line(c, ell(hx - hr * 0.3, hy - hr * 0.7, hr * 0.15, hr * 0.06, 10, 3.6, 5.8), 2, seed + 26, (1, 1, 1), 0.3)
    elif hair in ("short", "ponytail"):
        cap = smooth([(hx - hr * 1.0, hy - hr * 0.05), (hx - hr * 0.92, hy - hr * 0.7), (hx, hy - hr * 1.05), (hx + hr * 0.92, hy - hr * 0.7), (hx + hr * 1.0, hy - hr * 0.05),
                      (hx + hr * 0.8, hy - hr * 0.5), (hx + hr * 0.2, hy - hr * 0.55), (hx - hr * 0.5, hy - hr * 0.42), (hx - hr * 0.8, hy - hr * 0.5)], 5)
        shape(c, cap, hc, LW, seed + 22)
        if hair == "ponytail":
            shape(c, smooth([(hx + hr * 0.7, hy - hr * 0.8), (hx + hr * 1.45, hy - hr * 0.6), (hx + hr * 1.6, hy + hr * 0.2), (hx + hr * 1.2, hy - hr * 0.2), (hx + hr * 0.9, hy - hr * 0.5)], 5), hc, LW, seed + 23)
            shape(c, ell(hx + hr * 0.85, hy - hr * 0.72, hr * 0.12, hr * 0.12, 12), spec.get("bow", (0.92, 0.4, 0.55)), 2, seed + 24)
    elif hair in ("long", "bob", "pigtails"):
        fringe = smooth([(hx - hr * 0.98, hy - hr * 0.1), (hx - hr * 0.9, hy - hr * 0.75), (hx, hy - hr * 1.08), (hx + hr * 0.9, hy - hr * 0.75), (hx + hr * 0.98, hy - hr * 0.1),
                         (hx + hr * 0.6, hy - hr * 0.45), (hx, hy - hr * 0.5), (hx - hr * 0.6, hy - hr * 0.45)], 5)
        shape(c, fringe, hc, LW, seed + 22)
    for side in (-1, 1):  # cheeks
        c.set_source_rgba(0.9, 0.45, 0.42, 0.32); c.arc(hx + side * hr * 0.55, hy + hr * 0.38, hr * 0.13, 0, 7); c.fill()
    ex, er, ey = hr * 0.74, hr * 0.32, hy + hr * 0.02
    look = spec.get("look", (0, 0.1))
    if mood == "shout":
        for side in (-1, 1):
            eye(c, hx + side * ex * 1.05, ey - hr * 0.2, er * 1.05, (0, 0), 0.0, bag=False, skin=skin, seed=seed + 30 + side, lw=LW, pupil=0.13)
        mouth(c, hx, hy + hr * 0.42, hr * 0.95, "scream", seed + 34, lw=LW, open_=0.85)
    else:
        lid = {"neutral": 0.5, "sly": 0.58, "happy": 0.12, "sad": 0.5, "bored": 0.64, "gossip": 0.45}.get(mood, 0.45)
        for side in (-1, 1):
            eye(c, hx + side * ex, ey, er, look, lid, side * (0.12 if mood == "sly" else 0.0), bag=age == "old", skin=skin, seed=seed + 30 + side, lw=LW, pupil=0.22)
        kind = {"happy": "grin", "sad": "sad", "sly": "smirk", "gossip": "talk", "bored": "sad"}.get(mood, "smirk")
        mouth(c, hx + (hr * 0.08 if kind == "smirk" else 0), hy + hr * 0.5, hr * (0.8 if kind == "grin" else 0.5), kind, seed + 34, lw=LW)
    if spec.get("glasses"):
        for side in (-1, 1):
            line(c, ell(hx + side * ex, ey, er * 1.18, er * 1.15, 24), 2.6, seed + 40 + side)
        line(c, [(hx - ex + er * 1.1, ey - er * 0.2), (hx + ex - er * 1.1, ey - er * 0.2)], 2.6, seed + 43)
    if spec.get("mustache"):
        shape(c, smooth([(hx - hr * 0.42, hy + hr * 0.42), (hx - hr * 0.2, hy + hr * 0.28), (hx, hy + hr * 0.34), (hx + hr * 0.2, hy + hr * 0.28), (hx + hr * 0.42, hy + hr * 0.42),
                         (hx + hr * 0.2, hy + hr * 0.4), (hx, hy + hr * 0.44), (hx - hr * 0.2, hy + hr * 0.4)], 4), spec.get("mustache_col", hc), 2.4, seed + 44)
    if spec.get("beard"):
        line(c, [(hx + hr * k * 0.12, hy + hr * (0.62 + 0.04 * (k % 2))) for k in range(-5, 6)], 2, seed + 45, (0.3, 0.25, 0.2), 0.3)
    line(c, smooth([(hx - hr * 0.04, hy + hr * 0.2), (hx + hr * 0.05, hy + hr * 0.27), (hx - hr * 0.02, hy + hr * 0.31)], 3, False), 2.2, seed + 46)
    if spec.get("extra"):
        spec["extra"](c, x, yb, s, hx, hy, hr, seed)
    c.restore()


# ---------------------------------------------------------------- details
def dots(col, n=20, r=2.2, a=0.5):
    def f(c, x, yb, w, h, s, seed, pts):
        c.save(); B.path(c, pts); c.clip()
        rr = random.Random(seed)
        for _ in range(n):
            c.set_source_rgba(*col, a); c.arc(x + rr.uniform(-0.5, 0.5) * w, yb - rr.uniform(0.05, 0.95) * h, r * s + 0.8, 0, 7); c.fill()
        c.restore()
    return f


def stripes_v(col, n=6, a=0.4):
    def f(c, x, yb, w, h, s, seed, pts):
        c.save(); B.path(c, pts); c.clip()
        for k in range(n):
            xx = x - w / 2 + (k + 0.5) * w / n
            line(c, [(xx, yb - h * 1.05), (xx + 4 * s, yb + 5)], 7 * s, seed + k, col, 0.4)
        c.restore()
    return f


def leaf_top(col=(0.36, 0.6, 0.25), n=3, size=1.0):
    def f(c, x, yb, w, h, s, seed):
        for k in range(n):
            a = -math.pi / 2 + (k - (n - 1) / 2) * 0.45
            tx, ty = x, yb - h + 6 * s
            ex_, ey_ = tx + 70 * size * s * math.cos(a), ty + 70 * size * s * math.sin(a)
            shape(c, smooth([(tx, ty), (tx + (ex_ - tx) * 0.5 - 14 * s, ty + (ey_ - ty) * 0.5), (ex_, ey_), (tx + (ex_ - tx) * 0.5 + 14 * s, ty + (ey_ - ty) * 0.5)], 4), col, 2.6, seed + 50 + k)
    return f


def label_band(text, band_col, txt_col=(0.2, 0.2, 0.2), y0=0.18, y1=0.42):
    def f(c, x, yb, w, h, s, seed):
        pts = [(x - w * 0.5, yb - h * y0), (x + w * 0.5, yb - h * y0), (x + w * 0.5, yb - h * y1), (x - w * 0.5, yb - h * y1)]
        shape(c, pts, band_col, 2.4, seed + 60)
        c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(min(30 * s, w * 0.28))
        e = c.text_extents(text); c.move_to(x - e[4] / 2, yb - h * (y0 + y1) / 2 + e[3] / 2); c.set_source_rgb(*txt_col); c.show_text(text)
    return f


def lid_top(col, hfrac=0.12, wfrac=1.08):
    def f(c, x, yb, w, h, s, seed):
        shape(c, [(x - w * wfrac / 2, yb - h * (1 - hfrac) + 4 * s), (x + w * wfrac / 2, yb - h * (1 - hfrac) + 4 * s), (x + w * wfrac / 2, yb - h - 4 * s), (x - w * wfrac / 2, yb - h - 4 * s)], col, 2.8, seed + 61)
    return f


def combine(*fs):
    def f(*a):
        for g in fs:
            g(*a)
    return f


def handles(col=(0.25, 0.25, 0.27)):
    def f(c, x, yb, w, h, s, seed):
        for side in (-1, 1):
            shape(c, ell(x + side * w * 0.58, yb - h * 0.7, 18 * s, 10 * s, 14), col, 2.4, seed + 62 + side)
    return f


def steam(c, x, y, s, seed):
    for k in range(3):
        line(c, smooth([(x + (k - 1) * 22 * s, y), (x + (k - 1) * 22 * s + 10 * s, y - 25 * s), (x + (k - 1) * 22 * s - 8 * s, y - 50 * s), (x + (k - 1) * 22 * s + 6 * s, y - 75 * s)], 4, False), 2.4, seed + k, (0.6, 0.6, 0.65), 0.4)


# ---------------------------------------------------------------- the cast (number, name, personality, drawer)
def O(**k):
    f = lambda c, x, yb, s, seed: obj(c, x, yb, s, k, seed)  # noqa: E731
    f.obj_spec = k
    return f


def Hm(**k):
    f = lambda c, x, yb, s, seed: human(c, x, yb, s, k, seed)  # noqa: E731
    f.human_spec = k
    return f


def old_b(fn, expr, scale=1.0):
    return lambda c, x, yb, s, seed: fn(c, x, yb, s * scale, expr, seed)


GREY = (0.86, 0.86, 0.84)
# 22/12/2026: Vó Moderna — cabelo curto lilás, óculos, conjunto de moletom turquesa e tênis, sempre com o celular na mão
VO_MODERNA = dict(age="old", hair="bob", hair_col=(0.72, 0.6, 0.86), glasses=True, top_col=(0.25, 0.72, 0.7), bottom="pants",
                  bottom_col=(0.2, 0.55, 0.55), shoe=(0.98, 0.98, 0.98), wide=1.05, skin=(0.93, 0.76, 0.64))


def _vo_moderna_phone(c, x, yb, s, hx, hy, hr, seed):
    """The phone she never lets go of, in her right hand."""
    px, py, pw, ph = x + 112 * s, yb - 238 * s, 30 * s, 52 * s
    shape(c, [(px - pw, py - ph), (px + pw, py - ph), (px + pw, py + ph), (px - pw, py + ph)], (0.18, 0.2, 0.24), 2.6, seed + 70)
    shape(c, [(px - pw * 0.78, py - ph * 0.82), (px + pw * 0.78, py - ph * 0.82), (px + pw * 0.78, py + ph * 0.72), (px - pw * 0.78, py + ph * 0.72)], (0.55, 0.85, 0.95), 1.6, seed + 71)
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(px, py - ph * 0.1, 10 * s, 0, 7); c.fill()


VO_MODERNA["extra"] = _vo_moderna_phone
NETA = dict(age="kid", hair="pigtails", hair_col=(0.18, 0.12, 0.1), top_col=(0.95, 0.55, 0.65), bottom="skirt", bottom_col=(0.45, 0.4, 0.75),
            skin=(0.8, 0.6, 0.45))


# 29/12/2026 (pedido do dono): Kiara, a "Kiki" — filha da Tia Fofoqueira, 16 anos, mora na rua de trás e vive na casa da vó
# por causa do Wi-Fi e do lanche. Avoada e adorável: erra conta e geografia, quer ganhar bem sem trabalhar, sonha ser
# influencer e solta perguntas sem pé nem cabeça. Personagem original (não é retrato de ninguém). Visual: rabo de cavalo
# castanho com mecha rosa, moletom cropped lilás, calça jeans clara, tênis branco grandão, celular de capinha rosa na mão.
KIARA = dict(age="adult", hair="ponytail", bow=(0.98, 0.45, 0.68), hair_col=(0.32, 0.2, 0.14), top_col=(0.78, 0.66, 0.92), bottom="pants",
             bottom_col=(0.62, 0.74, 0.88), shoe=(0.99, 0.99, 0.99), wide=0.92, skin=(0.86, 0.66, 0.5))


def _kiara_extra(c, x, yb, s, hx, hy, hr, seed):
    """The pink hair streak and the pink-case phone she never puts down."""
    shape(c, smooth([(hx - hr * 0.55, hy - hr * 0.95), (hx - hr * 0.3, hy - hr * 1.02), (hx - hr * 0.62, hy - hr * 0.2), (hx - hr * 0.82, hy - hr * 0.35)], 4),
          (0.98, 0.45, 0.68), 2.2, seed + 72)
    px, py, pw, ph = x + 104 * s, yb - 232 * s, 30 * s, 52 * s
    shape(c, [(px - pw, py - ph), (px + pw, py - ph), (px + pw, py + ph), (px - pw, py + ph)], (0.97, 0.52, 0.72), 2.6, seed + 74)
    shape(c, [(px - pw * 0.74, py - ph * 0.8), (px + pw * 0.74, py - ph * 0.8), (px + pw * 0.74, py + ph * 0.7), (px - pw * 0.74, py + ph * 0.7)], (0.62, 0.88, 0.98), 1.6, seed + 75)
    c.set_source_rgba(1, 1, 1, 0.95); c.move_to(px - 9 * s, py - 6 * s); c.line_to(px + 11 * s, py + 4 * s); c.line_to(px - 9 * s, py + 14 * s); c.close_path(); c.fill()


KIARA["extra"] = _kiara_extra


def neta(c, x, yb, s, expr, seed):
    """The neta as a production character (moods: neutral, sly, happy, sad, bored, gossip, shout)."""
    human(c, x, yb, s * 0.85, dict(NETA, mood=expr), seed)


def dog(c, x, yb, s, seed):
    col = (0.84, 0.6, 0.35)
    for k, lx in enumerate((-70, -30, 40, 80)):
        line(c, [(x + lx * s, yb - 70 * s), (x + lx * s, yb - 6 * s)], 9 * s, seed + k, col)
        line(c, [(x + lx * s, yb - 70 * s), (x + lx * s, yb - 6 * s)], 2, seed + 10 + k)
    body = ell(x, yb - 110 * s, 120 * s, 60 * s, 40)
    shape(c, body, col, LW + 0.4, seed + 20); C.soft(c, body, (0.4, 0.25, 0.1))
    line(c, smooth([(x - 115 * s, yb - 120 * s), (x - 150 * s, yb - 170 * s), (x - 140 * s, yb - 200 * s)], 4, False), 6 * s + 2, seed + 21)
    hx, hy = x + 110 * s, yb - 200 * s
    head = ell(hx, hy, 80 * s, 70 * s, 40)
    for side in (-1, 1):
        shape(c, smooth([(hx + side * 50 * s, hy - 50 * s), (hx + side * 95 * s, hy - 20 * s), (hx + side * 85 * s, hy + 50 * s), (hx + side * 55 * s, hy + 10 * s)], 4), (0.6, 0.4, 0.22), LW, seed + 22 + side)
    shape(c, head, col, LW + 0.4, seed + 24)
    shape(c, ell(hx, hy + 30 * s, 40 * s, 28 * s, 24), (0.95, 0.85, 0.7), 2.4, seed + 25)
    shape(c, ell(hx, hy + 14 * s, 14 * s, 10 * s, 14), INK, 2, seed + 26)
    shape(c, smooth([(hx + 6 * s, hy + 46 * s), (hx + 26 * s, hy + 50 * s), (hx + 22 * s, hy + 84 * s), (hx + 8 * s, hy + 80 * s)], 4), (0.9, 0.45, 0.5), 2, seed + 27)
    for side in (-1, 1):
        eye(c, hx + side * 42 * s, hy - 18 * s, 24 * s, (0, -0.3), 0.15, bag=False, skin=col, seed=seed + 28 + side, lw=LW, pupil=0.3)


def cat(c, x, yb, s, seed):
    col = (0.55, 0.56, 0.6)
    body = smooth([(x - 70 * s, yb), (x - 80 * s, yb - 120 * s), (x - 40 * s, yb - 170 * s), (x + 40 * s, yb - 170 * s), (x + 80 * s, yb - 120 * s), (x + 70 * s, yb)], 5)
    line(c, smooth([(x + 70 * s, yb - 20 * s), (x + 150 * s, yb - 40 * s), (x + 160 * s, yb - 130 * s), (x + 130 * s, yb - 170 * s)], 4, False), 12 * s + 2, seed, col)
    shape(c, body, col, LW + 0.4, seed + 1); C.soft(c, body, (0.1, 0.1, 0.2))
    for k in range(3):
        line(c, [(x - 60 * s, yb - (60 + 30 * k) * s), (x - 30 * s, yb - (64 + 30 * k) * s)], 3, seed + 2 + k, (0.35, 0.36, 0.4))
    hx, hy = x, yb - 230 * s
    head = smooth([(hx - 85 * s, hy + 30 * s), (hx - 90 * s, hy - 60 * s), (hx - 60 * s, hy - 40 * s), (hx, hy - 50 * s), (hx + 60 * s, hy - 40 * s), (hx + 90 * s, hy - 60 * s),
                   (hx + 85 * s, hy + 30 * s), (hx, hy + 60 * s)], 5)
    shape(c, head, col, LW + 0.4, seed + 5)
    for side in (-1, 1):
        eye(c, hx + side * 40 * s, hy - 5 * s, 26 * s, (0.6, 0), 0.6, side * 0.1, bag=False, skin=col, seed=seed + 6 + side, lw=LW, pupil=0.18)
        for k in range(3):
            line(c, [(hx + side * 30 * s, hy + 30 * s), (hx + side * 95 * s, hy + (18 + 10 * k) * s)], 1.6, seed + 9 + k)
    shape(c, ell(hx, hy + 22 * s, 8 * s, 6 * s, 12), (0.9, 0.5, 0.55), 2, seed + 12)
    mouth(c, hx + 6 * s, hy + 40 * s, 30 * s, "smirk", seed + 13, lw=LW)


def neto3_d(expr):
    return lambda c, x, yb, s, seed: C.neto3(c, x, yb, s * 0.85, expr, seed)


def celular_d(expr):
    return lambda c, x, yb, s, seed: C.celular(c, x, yb, s * 0.8, expr, seed)


def tablet(c, x, yb, s, seed):
    obj(c, x, yb, s, dict(kind="screen", w=300, h=230, col=(0.25, 0.26, 0.3), mood="sarcastic", face=0.5, er=30, skin=(0.75, 0.88, 0.95), legs=40, arms="hips",
                          post=lambda c, x, yb, w, h, s, seed: shape(c, [(x - w * 0.44, yb - h * 0.2), (x + w * 0.44, yb - h * 0.2), (x + w * 0.44, yb - h * 0.94), (x - w * 0.44, yb - h * 0.94)], (0.75, 0.88, 0.95), 2, seed + 3)), seed)


def charger(c, x, yb, s, seed):
    line(c, smooth([(x - 120 * s, yb - 10 * s), (x - 70 * s, yb - 60 * s), (x - 10 * s, yb - 20 * s), (x + 30 * s, yb - 90 * s), (x + 10 * s, yb - 150 * s)], 6, False), 9 * s + 2, seed, (0.95, 0.95, 0.95))
    line(c, smooth([(x - 120 * s, yb - 10 * s), (x - 70 * s, yb - 60 * s), (x - 10 * s, yb - 20 * s), (x + 30 * s, yb - 90 * s), (x + 10 * s, yb - 150 * s)], 6, False), 2, seed + 1)
    obj(c, x + 10 * s, yb - 140 * s, s, dict(kind="box", w=110, h=120, col=(0.96, 0.96, 0.95), mood="nervous", face=0.5, er=22, arms="up", arm_y=0.5,
                                             top=lambda c, x, yb, w, h, s, seed: [line(c, [(x + d * s, yb - h), (x + d * s, yb - h - 34 * s)], 6 * s + 1, seed + d) for d in (-20, 20)]), seed + 5)


def tv(c, x, yb, s, seed, mood="sarcastic"):
    def ant(c, x, yb, w, h, s, seed):
        for side in (-1, 1):
            line(c, [(x, yb - h), (x + side * 70 * s, yb - h - 90 * s)], 3, seed + side)
            shape(c, ell(x + side * 70 * s, yb - h - 90 * s, 7 * s, 7 * s, 10), (0.8, 0.3, 0.3), 2, seed + 3 + side)

    def scr(c, x, yb, w, h, s, seed):
        shape(c, smooth([(x - w * 0.42, yb - h * 0.12), (x - w * 0.44, yb - h * 0.88), (x + w * 0.24, yb - h * 0.88), (x + w * 0.22, yb - h * 0.12)], 3), (0.78, 0.86, 0.82), 2.4, seed + 5)
        for k in range(2):
            shape(c, ell(x + w * 0.36, yb - h * (0.68 - k * 0.3), 14 * s, 14 * s, 12), (0.85, 0.75, 0.5), 2, seed + 6 + k)
    obj(c, x, yb, s, dict(kind="box", w=300, h=230, col=(0.6, 0.43, 0.3), mood=mood, face=0.52, fx=-30, er=30, skin=(0.78, 0.86, 0.82), legs=45, arms="hips",
                          post=scr, top=ant), seed)


def fan(c, x, yb, s, seed, mood="shout"):
    line(c, [(x, yb - 20 * s), (x, yb - 230 * s)], 8 * s + 2, seed, (0.85, 0.85, 0.88))
    shape(c, ell(x, yb - 10 * s, 70 * s, 16 * s, 20), (0.85, 0.85, 0.88), 2.4, seed + 1)
    cx, cy = x, yb - 330 * s
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.4
        shape(c, smooth([(cx, cy), (cx + 120 * s * math.cos(a - 0.35), cy + 120 * s * math.sin(a - 0.35)), (cx + 135 * s * math.cos(a), cy + 135 * s * math.sin(a)),
                         (cx + 120 * s * math.cos(a + 0.35), cy + 120 * s * math.sin(a + 0.35))], 4), (0.55, 0.75, 0.9), 2.4, seed + 2 + k)
    line(c, ell(cx, cy, 150 * s, 150 * s, 40), 2, seed + 6, (0.5, 0.5, 0.55))
    shape(c, ell(cx, cy, 62 * s, 62 * s, 30), (0.95, 0.95, 0.96), LW, seed + 7)
    face(c, cx, cy - 6 * s, s * 0.8, mood, (0.95, 0.95, 0.96), seed + 8, er=18 * s)
    for k in range(3):
        line(c, [(cx - 190 * s, cy - 60 * s + k * 50 * s), (cx - 250 * s, cy - 60 * s + k * 50 * s)], 2, seed + 10 + k, (0.5, 0.6, 0.7))


def pisca(c, x, yb, s, seed, mood="nervous"):
    """Pisca-pisca do ano passado (21/12/2026): a ball of tangled green wire with coloured bulbs; the lower half of the
    bulbs is burnt (grey) unless the mood is happy/excited, where the top half glows."""
    r = random.Random(seed)
    cx, cy, R = x, yb - 150 * s, 135 * s
    shape(c, ell(cx, cy, R, R * 0.95, 40), (0.22, 0.45, 0.25), LW + 0.6, seed)
    C.soft(c, ell(cx, cy, R, R * 0.95, 40), (0.1, 0.2, 0.1), 0.2)
    glow = mood in ("happy", "excited", "dramatic")
    cols = [(0.95, 0.25, 0.25), (0.98, 0.85, 0.25), (0.3, 0.55, 0.95), (0.95, 0.5, 0.85)]
    for k in range(5):  # loose loops of wire around the ball
        a0 = r.uniform(0, 6.28)
        pts = [(cx + (R + r.uniform(-8, 22) * s) * math.cos(a0 + t * 0.35), cy + (R * 0.95 + r.uniform(-8, 22) * s) * math.sin(a0 + t * 0.35)) for t in range(7)]
        line(c, smooth(pts, 4, False), 5 * s + 1, seed + 3 + k, (0.15, 0.35, 0.18))
        for j, (bx, by) in enumerate(pts[1::2]):
            col = cols[(k + j) % 4] if (by < cy + 10 * s and glow) or (by < cy + 10 * s and r.random() < 0.6) else (0.62, 0.62, 0.6)
            shape(c, ell(bx, by, 11 * s, 16 * s, 12), col, 2.2, seed + 20 + k * 5 + j)
            if glow and by < cy + 10 * s:
                for q in range(4):
                    a = q * 1.57 + 0.6
                    line(c, [(bx + 20 * s * math.cos(a), by + 20 * s * math.sin(a)), (bx + 30 * s * math.cos(a), by + 30 * s * math.sin(a))], 2, seed + 60 + q, col)
    # the plug sticking out (with a little tail of wire to the floor)
    line(c, smooth([(cx + R * 0.7, cy + R * 0.6), (cx + R * 1.05, yb - 20 * s), (cx + R * 1.35, yb - 12 * s)], 4, False), 5 * s + 1, seed + 40, (0.15, 0.35, 0.18))
    shape(c, [(cx + R * 1.3, yb - 30 * s), (cx + R * 1.6, yb - 30 * s), (cx + R * 1.6, yb - 2 * s), (cx + R * 1.3, yb - 2 * s)], (0.95, 0.95, 0.93), 2.4, seed + 41)
    for d in (-8, 8):
        line(c, [(cx + R * 1.6, yb - 16 * s + d * s), (cx + R * 1.6 + 22 * s, yb - 16 * s + d * s)], 4 * s + 1, seed + 42 + d)
    face(c, cx, cy - 6 * s, s * 0.95, mood, (0.4, 0.68, 0.42), seed + 50, er=24 * s)
    up = mood in ("shout", "scared", "excited", "happy")
    for side in (-1, 1):
        ax = cx + side * R * 0.92
        if up:
            noodle_arm(c, ax, cy, ax + side * 60 * s, cy - 90 * s, side * 25 * s, seed + 70 + side, lw=LW, fingers=4, splay=1.4)
        else:
            noodle_arm(c, ax, cy + 10 * s, ax + side * 35 * s, cy + 70 * s, side * 12 * s, seed + 70 + side, lw=LW, fingers=4)
    for side in (-1, 1):  # short legs
        lx = cx + side * R * 0.35
        line(c, [(lx, cy + R * 0.9), (lx + side * 4 * s, yb - 10 * s)], LW, seed + 80 + side)
        shape(c, smooth([(lx - side * 8 * s, yb), (lx - side * 8 * s, yb - 12 * s), (lx + side * 26 * s, yb - 14 * s), (lx + side * 28 * s, yb)], 4), (0.3, 0.25, 0.22), 2.4, seed + 82 + side)


def tampa(c, x, yb, s, seed, mood="excited"):
    """Tampa azul da gaveta (21/12/2026): a round plastic lid standing on its edge, with a rim and a little pull tab."""
    def rim(c, x, yb, w, h, s, seed):
        line(c, ell(x, yb - h / 2, w * 0.4, h * 0.4, 36), 4 * s + 1, seed + 3, (0.2, 0.4, 0.65), 0.7)
        line(c, ell(x, yb - h / 2, w * 0.46, h * 0.46, 36), 2, seed + 4, (0.2, 0.4, 0.65), 0.5)

    def tab(c, x, yb, w, h, s, seed):
        shape(c, smooth([(x + w * 0.3, yb - h * 0.9), (x + w * 0.42, yb - h * 1.04), (x + w * 0.55, yb - h * 0.95), (x + w * 0.44, yb - h * 0.8)], 3), (0.45, 0.7, 0.95), 2.4, seed + 6)
    obj(c, x, yb, s, dict(kind="round", w=250, h=250, col=(0.45, 0.7, 0.95), mood=mood, face=0.52, er=24, legs=30,
                          arms="up" if mood in ("shout", "scared", "excited", "happy") else "down", arm_y=0.45, post=rim, top=tab), seed)


def presente(c, x, yb, s, seed, mood="excited"):
    """Presente (23/12/2026): a gift box wrapped in the vó's reused paper — red with gold dots, creased from nine
    Christmases, three yellowed tape patches, a crooked ribbon cross and a bow on top. It survives every Christmas."""
    def creases(c, x, yb, w, h, s, seed):
        top = yb - h
        c.set_source_rgba(1.0, 0.85, 0.35, 0.9)
        rnd = random.Random(seed + 5)
        for _ in range(16):
            px, py = x + (rnd.random() - 0.5) * w * 0.85, top + 14 * s + rnd.random() * (h - 30 * s)
            c.arc(px, py, 6 * s, 0, 7); c.fill()
        for k, (a, b) in enumerate((((-0.45, 0.25), (-0.1, 0.4)), ((0.15, 0.7), (0.45, 0.6)), ((-0.4, 0.82), (-0.05, 0.95)), ((-0.2, 0.12), (0.05, 0.22)))):
            line(c, [(x + a[0] * w, top + a[1] * h), (x + b[0] * w, top + b[1] * h)], 1.6, seed + 10 + k, (0.45, 0.08, 0.08), 0.9)
        for k, (tx, ty, rot) in enumerate(((-0.36, 0.12, -0.3), (0.34, 0.86, 0.25), (-0.05, 0.9, 0.5))):  # old tape patches
            cx, cy = x + tx * w, top + ty * h
            c.save(); c.translate(cx, cy); c.rotate(rot)
            shape(c, [(-30 * s, -9 * s), (30 * s, -9 * s), (30 * s, 9 * s), (-30 * s, 9 * s)], (0.96, 0.9, 0.6), 1.4, seed + 20 + k)
            c.restore()
        rib = (0.98, 0.82, 0.25)
        rx = x + w * 0.3  # the ribbon was tied crooked (nine Christmases)
        shape(c, [(rx - 13 * s, top + 4 * s), (rx + 13 * s, top + 4 * s), (rx + 15 * s, yb), (rx - 11 * s, yb)], rib, 2.2, seed + 30)
        shape(c, [(x - w / 2, yb - h * 0.2 - 12 * s), (x + w / 2, yb - h * 0.23 - 12 * s), (x + w / 2, yb - h * 0.23 + 12 * s), (x - w / 2, yb - h * 0.2 + 12 * s)], rib, 2.2, seed + 31)

    def bow(c, x, yb, w, h, s, seed):
        top = yb - h
        x = x + w * 0.3
        rib = (0.98, 0.82, 0.25)
        for side in (-1, 1):
            shape(c, smooth([(x, top + 2 * s), (x + side * 70 * s, top - 52 * s), (x + side * 82 * s, top - 6 * s), (x, top + 2 * s)], 4), rib, 2.6, seed + 40 + side)
            line(c, smooth([(x, top + 4 * s), (x + side * 40 * s, top + 40 * s), (x + side * 52 * s, top + 70 * s)], 3, False), 6 * s + 1, seed + 44 + side, rib)
        shape(c, ell(x, top - 4 * s, 18 * s, 15 * s, 16), rib, 2.6, seed + 47)
    obj(c, x, yb, s, dict(kind="box", w=300, h=270, col=(0.86, 0.2, 0.2), mood=mood, face=0.62, er=32, legs=26, fx=-30,
                          arms="up" if mood in ("shout", "scared", "excited", "happy") else "down", arm_y=0.5,
                          post=creases, top=bow), seed)


def chinelo(c, x, yb, s, seed):
    sole = smooth([(x - 150 * s, yb - 10 * s), (x - 140 * s, yb - 70 * s), (x + 100 * s, yb - 80 * s), (x + 160 * s, yb - 40 * s), (x + 150 * s, yb)], 5)
    shape(c, sole, (0.3, 0.45, 0.75), LW + 0.4, seed)
    line(c, smooth([(x - 20 * s, yb - 70 * s), (x + 20 * s, yb - 150 * s), (x + 80 * s, yb - 74 * s)], 4, False), 12 * s + 2, seed + 1, (0.95, 0.95, 0.95))
    face(c, x - 60 * s, yb - 120 * s, s, "sarcastic", (0.3, 0.45, 0.75), seed + 3, er=24 * s)
    noodle_arm(c, x - 140 * s, yb - 60 * s, x - 200 * s, yb - 130 * s, -20 * s, seed + 5, lw=LW, fingers=4)
    noodle_arm(c, x + 140 * s, yb - 60 * s, x + 200 * s, yb - 150 * s, 20 * s, seed + 6, lw=LW, fingers=4, splay=1.3)


def colher(c, x, yb, s, seed):
    line(c, [(x, yb), (x, yb - 210 * s)], 24 * s + 4, seed, (0.78, 0.58, 0.38))
    line(c, [(x - 12 * s, yb), (x - 12 * s, yb - 210 * s)], 2, seed + 1); line(c, [(x + 12 * s, yb), (x + 12 * s, yb - 210 * s)], 2, seed + 2)
    head = ell(x, yb - 290 * s, 70 * s, 95 * s, 30)
    shape(c, head, (0.78, 0.58, 0.38), LW + 0.4, seed + 3); C.soft(c, head, (0.4, 0.25, 0.1))
    face(c, x, yb - 300 * s, s, "sarcastic", (0.78, 0.58, 0.38), seed + 4, er=24 * s)
    noodle_arm(c, x - 12 * s, yb - 160 * s, x - 70 * s, yb - 110 * s, -20 * s, seed + 6, lw=LW, fingers=0)
    noodle_arm(c, x + 12 * s, yb - 160 * s, x + 70 * s, yb - 110 * s, 20 * s, seed + 7, lw=LW, fingers=0)


def pote_sorvete(c, x, yb, s, seed, mood="sarcastic"):
    """The classic 2-litre ice-cream tub that lives in every Brazilian fridge holding beans: wider at the top,
    napolitano-striped lid and band (chocolate / strawberry / cream), 'SORVETE 2L' printed on it, and a strip of
    masking tape on the lid that says 'FEIJÃO'. The lid sits a bit open and a few beans peek out."""
    wt, wb, h = 300 * s, 250 * s, 190 * s
    top = yb - h
    tub = [(x - wb / 2 + 8 * s, yb), (x - wb / 2, yb - 8 * s), (x - wt / 2, top + 14 * s), (x - wt / 2 + 10 * s, top), (x + wt / 2 - 10 * s, top),
           (x + wt / 2, top + 14 * s), (x + wb / 2, yb - 8 * s), (x + wb / 2 - 8 * s, yb)]
    shape(c, tub, (0.98, 0.97, 0.95), LW + 0.6, seed)
    c.save(); B.path(c, tub); c.clip()
    for k, col in enumerate(((0.45, 0.28, 0.18), (0.95, 0.62, 0.68), (0.98, 0.92, 0.75))):
        c.set_source_rgb(*col); c.rectangle(x - wt, yb - h * 0.34 + k * h * 0.09, 2 * wt, h * 0.09); c.fill()
    c.restore(); line(c, tub, LW + 0.6, seed, closed=True)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(22 * s)
    e = c.text_extents("SORVETE 2L"); c.move_to(x - e[4] / 2, yb - 10 * s); c.set_source_rgb(0.75, 0.2, 0.25); c.show_text("SORVETE 2L")
    C.soft(c, tub, (0.3, 0.25, 0.2), 0.12)
    face(c, x, yb - h * 0.66, s, mood, (0.98, 0.97, 0.95), seed + 20, er=24 * s)
    for k, dx in enumerate((-60, -20, 30)):  # beans peeking under the lid
        shape(c, ell(x + dx * s, top - 6 * s, 16 * s, 11 * s, 14), (0.42, 0.25, 0.18), 2, seed + 5 + k)
    c.save(); c.translate(x - wt / 2, top); c.rotate(-0.12)  # lid, a bit open
    lid = [(-8 * s, 0), (wt + 16 * s, 0), (wt + 12 * s, -30 * s), (-4 * s, -30 * s)]
    shape(c, lid, (0.45, 0.28, 0.18), LW, seed + 9)
    for k, col in enumerate(((0.95, 0.62, 0.68), (0.98, 0.92, 0.75))):
        c.set_source_rgb(*col); c.rectangle((wt + 8 * s) * (k + 1) / 3, -28 * s, (wt + 8 * s) / 3, 26 * s); c.fill()
    line(c, lid, LW, seed + 9, closed=True)
    c.translate(wt * 0.55, -16 * s); c.rotate(-0.08)
    c.set_source_rgba(0.95, 0.9, 0.7, 0.97); c.rectangle(-70 * s, -16 * s, 140 * s, 30 * s); c.fill()
    c.set_font_size(24 * s); e = c.text_extents("FEIJÃO"); c.move_to(-e[4] / 2, 7 * s); c.set_source_rgb(0.25, 0.2, 0.2); c.show_text("FEIJÃO")
    c.restore()
    noodle_arm(c, x - wb / 2 - 10 * s, yb - h * 0.45, x - wb / 2 - 60 * s, yb - h * 0.05, -20 * s, seed + 30, lw=LW, fingers=4)
    noodle_arm(c, x + wb / 2 + 10 * s, yb - h * 0.45, x + wb / 2 + 70 * s, yb - h * 0.75, 25 * s, seed + 31, lw=LW, fingers=4)


def picole(c, x, yb, s, seed):
    """Picolé forgotten at the back of the freezer: frosty, wooden stick for legs."""
    line(c, [(x, yb), (x, yb - 90 * s)], 22 * s + 4, seed, (0.88, 0.75, 0.55))
    line(c, [(x, yb), (x, yb - 90 * s)], 2, seed + 1)
    obj(c, x, yb - 80 * s, s, dict(kind="box", w=150, h=230, col=(0.95, 0.55, 0.6), mood="nervous", face=0.55, er=22, arms="hips",
                                   tex=dots((1, 1, 1), 14, 5, 0.6)), seed + 2)
    for k in range(5):
        line(c, [(x - 70 * s + k * 35 * s, yb - 310 * s), (x - 62 * s + k * 35 * s, yb - 330 * s)], 3, seed + 10 + k, (0.85, 0.92, 1.0))


def peru(c, x, yb, s, seed, mood="nervous"):
    """Roast turkey: plump golden body on a platter, two drumsticks up like arms with paper frills."""
    shape(c, ell(x, yb - 8 * s, 190 * s, 26 * s, 36), (0.96, 0.96, 0.95), 2.6, seed)
    col = (0.8, 0.5, 0.22)
    body = smooth([(x - 160 * s, yb - 30 * s), (x - 170 * s, yb - 130 * s), (x - 90 * s, yb - 215 * s), (x + 90 * s, yb - 215 * s), (x + 170 * s, yb - 130 * s), (x + 160 * s, yb - 30 * s)], 6)
    for side in (-1, 1):  # drumsticks raised like arms
        bx, by = x + side * 120 * s, yb - 150 * s
        tx, ty = x + side * 210 * s, yb - 300 * s
        shape(c, smooth([(bx - 30 * s, by), (tx - 20 * s, ty + 10 * s), (tx + 20 * s, ty - 10 * s), (bx + 30 * s, by - 20 * s)], 4), (0.75, 0.45, 0.2), LW, seed + 2 + side)
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.35 + side * 0.6
            line(c, [(tx, ty), (tx + 30 * s * math.cos(a), ty + 30 * s * math.sin(a))], 3, seed + 10 + k, (0.98, 0.98, 0.98))
    shape(c, body, col, LW + 0.6, seed + 1)
    C.soft(c, body, (0.4, 0.2, 0.05), 0.2)
    for k in range(4):
        line(c, smooth([(x - 120 * s + k * 70 * s, yb - 190 * s), (x - 100 * s + k * 70 * s, yb - 110 * s)], 3, False), 2, seed + 20 + k, (0.6, 0.35, 0.12), 0.4)
    face(c, x, yb - 120 * s, s, mood, col, seed + 30, er=28 * s)


def cast_list():
    pal = dict(red=(0.86, 0.26, 0.2), green=(0.55, 0.78, 0.3), yellow=(0.98, 0.85, 0.35), cream=(0.97, 0.93, 0.8))
    vo_cur = old_b(B.vo, "laugh", 0.62)
    L = [
        # FAMÍLIA
        ("Vó", "a dona da casa: doce com a visita, general com a geladeira", vo_cur),
        ("Neto (v3)", "8 anos, vive com 1% de bateria e 'não tem nada pra comer'", neto3_d("sly")),
        ("Neta", "10 anos, esperta, grava 'vídeo' de tudo e entrega todo mundo", Hm(**NETA, mood="sly")),
        ("Vô", "dorme no sofá 'só descansando o olho', ronca na novela", Hm(age="old", hair="bald", hair_col=GREY, glasses=True, mustache=True, mustache_col=(0.9, 0.9, 0.88), top_col=(0.6, 0.75, 0.6), bottom_col=(0.5, 0.42, 0.35), mood="bored", wide=1.2)),
        ("Mãe", "chega cansada e pergunta 'quem deixou isso aqui?'", Hm(age="adult", hair="bob", hair_col=(0.25, 0.15, 0.1), top_col=(0.4, 0.62, 0.8), bottom_col=(0.3, 0.3, 0.38), mood="neutral", arms="hips")),
        ("Pai", "jura que sabe consertar tudo e chama o técnico depois", Hm(age="adult", hair="short", hair_col=(0.2, 0.15, 0.12), beard=True, top_col=(0.85, 0.45, 0.3), bottom_col=(0.35, 0.4, 0.55), mood="happy", wide=1.15, skin=(0.78, 0.58, 0.44))),
        ("Tia Fofoqueira", "sabe da vida da rua inteira e conta 'só pra você'", Hm(age="adult", hair="long", hair_col=(0.75, 0.35, 0.2), top_col=(0.7, 0.4, 0.75), bottom="dress", mood="gossip", arms="phone", dots=0.6)),
        ("Vizinha", "aparece pra pedir 'um pouquinho de açúcar' e o pote nunca volta", Hm(age="old", hair="short", hair_col=(0.55, 0.45, 0.55), glasses=True, top_col=(0.95, 0.75, 0.5), bottom="dress", mood="sly", dots=0.4)),
        # BICHOS
        ("Caramelo", "o vira-lata da casa: fiscal oficial de tudo que cai da mesa", dog),
        ("Gato", "julga todo mundo do alto da geladeira", cat),
        # GELADEIRA
        ("Ovo", "medroso, exagerado e o mais animado da casa", old_b(B.ovo, "panic", 0.95)),
        ("Pote de Sorvete (com feijão)", "todo mundo abre esperando sorvete; é feijão", pote_sorvete),
        ("Limão", "o azedo: estraga a empolgação de todo mundo", old_b(B.limao, "sarcastic", 0.95)),
        ("Tomate", "festeiro, quer ir pra toda receita", old_b(B.tomate, "excited", 0.95)),
        ("Suco de Uva", "a diva guardada pro Natal desde o ano passado", old_b(B.garrafa, "dramatic", 0.75)),
        ("Pudim", "a estrela da festa, morre de medo da faca", O(kind="dome", w=230, h=150, col=(0.97, 0.82, 0.45), mood="nervous", face=0.45, er=24, arms="up",
                                                             under=lambda c, x, yb, w, h, s, seed: shape(c, ell(x, yb, w * 0.7, 22 * s, 30), (0.96, 0.96, 0.95), 2.4, seed + 1),
                                                             top=lambda c, x, yb, w, h, s, seed: shape(c, smooth([(x - w * 0.27, yb - h + 2 * s), (x + w * 0.27, yb - h + 2 * s), (x + w * 0.2, yb - h * 0.75), (x + w * 0.05, yb - h * 0.82), (x - w * 0.1, yb - h * 0.6), (x - w * 0.22, yb - h * 0.8)], 4), (0.6, 0.32, 0.12), 2.4, seed + 2))),
        ("Manteiga", "derrete de vergonha com qualquer elogio", O(kind="box", w=220, h=120, col=(0.98, 0.9, 0.55), mood="excited", face=0.5, er=20, legs=30, arms="wave",
                                                             top=lambda c, x, yb, w, h, s, seed: shape(c, ell(x + w * 0.3, yb - h - 2 * s, 30 * s, 10 * s, 14), (0.98, 0.9, 0.55), 2, seed + 3))),
        ("Pote de Margarina", "faz 3 anos que não vê margarina; hoje guarda feijão", O(kind="pot", w=230, h=140, col=(0.98, 0.86, 0.35), mood="sarcastic", face=0.62, er=20, legs=30,
                                                                                       top=lid_top((0.95, 0.75, 0.25)), post=label_band("FEIJÃO?", (1, 1, 1), y0=0.06, y1=0.24))),
        ("Melancia", "grande demais pra caber em qualquer prateleira", O(kind="oval", w=320, h=230, col=(0.32, 0.6, 0.3), mood="sad", face=0.55, er=28, legs=30, tex=stripes_v((0.18, 0.4, 0.18), 7))),
        ("Picolé", "esquecido no fundo do congelador desde o verão passado", picole),
        ("Ovos Caipiras", "o trio chique da feira, se acha melhor que o Ovo", lambda c, x, yb, s, seed: [obj(c, x + dx * s, yb, s * 0.8, dict(kind="oval", w=120, h=160, col=(0.85, 0.65, 0.45), mood="sarcastic", face=0.55, er=18, arms="none", legs=25), seed + i) for i, dx in enumerate((-110, 0, 110))]),
        ("Leite", "caixinha nervosa: vive com medo de passar do prazo", O(kind="carton", w=150, h=260, col=(0.97, 0.97, 0.98), mood="nervous", face=0.6, er=22, legs=30, post=label_band("LEITE", (0.45, 0.6, 0.85), (1, 1, 1), 0.12, 0.3))),
        ("Queijo", "cheio de buraco na história, mente mal", O(kind="wedge", w=240, h=160, col=(0.98, 0.84, 0.4), mood="sly", face=0.45, er=22, legs=30, tex=dots((0.85, 0.65, 0.2), 7, 9, 0.7))),
        ("Refri (sem marca)", "se acha o rei da festa; perde o gás rapidinho", O(kind="bottle", w=150, h=330, col=(0.35, 0.22, 0.15), mood="excited", face=0.5, er=22, skin=(0.35, 0.22, 0.15), legs=0,
                                                                                    post=label_band("REFRI", (0.85, 0.25, 0.25), (1, 1, 1), 0.08, 0.24), top=lambda c, x, yb, w, h, s, seed: shape(c, ell(x, yb - h, 26 * s, 12 * s, 14), (0.85, 0.25, 0.25), 2.4, seed))),
        ("Alface", "murcha no fim da semana e faz drama", O(kind="round", w=230, h=200, col=(0.6, 0.82, 0.45), mood="dramatic", face=0.5, er=22, legs=30, tex=stripes_v((0.4, 0.62, 0.3), 5, 0.3))),
        ("Cenoura", "atleta da geladeira, faz polichinelo", O(kind="cone", w=120, h=280, col=(0.96, 0.55, 0.2), mood="excited", face=0.8, er=18, legs=30, arms="up", arm_y=0.7, arm_x=0.35, top=leaf_top(n=4))),
        # FRUTEIRA
        ("Banana", "acha que é a mais bonita da fruteira até pintar", O(kind="bean", w=260, h=170, col=(0.98, 0.88, 0.35), mood="excited", face=0.55, er=22, legs=30, tex=dots((0.5, 0.35, 0.15), 6, 4, 0.6))),
        ("Maçã", "a certinha, que vai na lancheira todo dia", O(kind="round", w=200, h=190, col=(0.85, 0.2, 0.22), mood="sarcastic", face=0.5, er=22, legs=30, top=leaf_top(n=1))),
        ("Abacaxi", "durão por fora, chorão por dentro", O(kind="oval", w=180, h=240, col=(0.95, 0.72, 0.25), mood="nervous", face=0.5, er=22, legs=30, tex=dots((0.6, 0.4, 0.1), 18, 4, 0.6), top=leaf_top(n=5, size=1.2))),
        ("Laranja", "a mais 'suco' da casa: espreme todo mundo por fofoca", O(kind="round", w=200, h=200, col=(0.98, 0.6, 0.2), mood="sly", face=0.5, er=22, legs=30, tex=dots((0.8, 0.45, 0.1), 18, 2, 0.5), top=leaf_top(n=1, size=0.6))),
        ("Uva-passa", "a mais odiada do arroz de Natal (e ela sabe)", O(kind="round", w=120, h=110, col=(0.38, 0.22, 0.3), mood="sad", face=0.5, er=16, legs=24, tex=stripes_v((0.25, 0.12, 0.2), 4, 0.4))),
        # COZINHA
        ("Panela de Pressão", "chia de raiva; quando apita, todo mundo corre", O(kind="pot", w=250, h=200, col=(0.75, 0.76, 0.78), mood="shout", face=0.5, er=24, legs=30, under=handles(),
                                                                                    top=lambda c, x, yb, w, h, s, seed: (shape(c, ell(x, yb - h, w * 0.55, 18 * s, 24), (0.6, 0.6, 0.62), 2.4, seed), shape(c, [(x - 8 * s, yb - h - 10 * s), (x + 8 * s, yb - h - 10 * s), (x + 8 * s, yb - h - 40 * s), (x - 8 * s, yb - h - 40 * s)], (0.25, 0.25, 0.27), 2, seed + 1), steam(c, x, yb - h - 50 * s, s, seed + 2)))),
        ("Colher de Pau", "a lenda: só de aparecer, a casa fica em silêncio", colher),
        ("Chaleira", "assobia quando fica nervosa (sempre)", O(kind="round", w=230, h=180, col=(0.9, 0.4, 0.3), mood="nervous", face=0.5, er=22, legs=30,
                                                         under=lambda c, x, yb, w, h, s, seed: shape(c, smooth([(x + w * 0.4, yb - h * 0.45), (x + w * 0.75, yb - h * 0.75), (x + w * 0.82, yb - h * 0.72), (x + w * 0.46, yb - h * 0.3)], 3), (0.9, 0.4, 0.3), 2.6, seed + 4),
                                                         top=lambda c, x, yb, w, h, s, seed: (line(c, smooth([(x - w * 0.3, yb - h * 0.9), (x, yb - h * 1.25), (x + w * 0.3, yb - h * 0.9)], 4, False), 6 * s + 2, seed), steam(c, x + w * 0.8, yb - h * 0.85, s, seed + 3)))),
        ("Garrafa Térmica", "café desde as 5h, sabe tudo que acontece na cozinha", O(kind="pot", w=150, h=300, col=(0.85, 0.3, 0.25), mood="sarcastic", face=0.6, er=22, legs=0,
                                                                                    top=lambda c, x, yb, w, h, s, seed: shape(c, [(x - w * 0.4, yb - h * 0.92), (x + w * 0.4, yb - h * 0.92), (x + w * 0.3, yb - h - 30 * s), (x - w * 0.3, yb - h - 30 * s)], (0.25, 0.25, 0.27), 2.4, seed))),
        ("Liquidificador", "fala alto, treme e acha que está sempre certo", O(kind="jar", w=170, h=270, col=(0.8, 0.9, 0.95), mood="shout", face=0.62, er=20, skin=(0.8, 0.9, 0.95), legs=0,
                                                                                   under=lambda c, x, yb, w, h, s, seed: shape(c, [(x - w * 0.6, yb + 2), (x + w * 0.6, yb + 2), (x + w * 0.5, yb - 50 * s), (x - w * 0.5, yb - 50 * s)], (0.3, 0.3, 0.33), 2.4, seed),
                                                                                   top=lid_top((0.3, 0.3, 0.33), 0.06, 0.95))),
        ("Pão de Ontem", "duro, rabugento, jura que ainda está bom", O(kind="bean", w=240, h=140, col=(0.88, 0.65, 0.35), mood="sarcastic", face=0.55, er=20, legs=30,
                                                                   tex=lambda c, x, yb, w, h, s, seed, pts: line(c, smooth([(x - w * 0.35, yb - h * 0.9), (x - w * 0.1, yb - h * 0.75), (x + w * 0.15, yb - h * 0.9), (x + w * 0.35, yb - h * 0.75)], 4, False), 2.4, seed))),
        ("Cebola", "faz todo mundo chorar, e chora junto", O(kind="drop", w=200, h=230, col=(0.85, 0.65, 0.75), mood="dramatic", face=0.45, er=20, legs=30, tex=stripes_v((0.7, 0.45, 0.6), 5, 0.4))),
        ("Arroz", "o veterano de todo almoço, odeia uva-passa", O(kind="sack", w=200, h=250, col=(0.96, 0.95, 0.9), mood="sarcastic", face=0.45, er=20, legs=24, post=label_band("ARROZ", (0.9, 0.8, 0.4), y0=0.12, y1=0.3))),
        ("Feijão", "o grão que vive gritando 'Eu sou feijão!'", O(kind="bean", w=150, h=110, col=(0.42, 0.25, 0.18), mood="shout", face=0.55, er=18, legs=24, arms="up")),
        # SALA / CASA
        ("Controle Remoto", "o chefe da sala, embrulhado no plástico", old_b(B.controle, "smug", 0.62)),
        ("Almofada", "cúmplice do Controle, esconde ele de todo mundo", old_b(B.almofada, "whisper", 0.85)),
        ("Pilha", "a fiel escudeira, se sacrifica toda vez", old_b(B.pilha, "heroic", 0.9)),
        ("TV de Tubo", "a anciã da sala: 'no meu tempo eu tinha 4 canais'", tv),
        ("Ventilador", "grita no verão, ninguém entende o que ele diz", fan),
        ("Chinelo da Vó", "a arma secreta; só aparece em emergência", chinelo),
        # CRIANÇAS DE HOJE
        ("Celular", "a bateria é o humor dele: 100% elétrico, 1% morrendo", celular_d("hyper")),
        ("Tablet", "o irmão mais velho do Celular, viciado em desenho", tablet),
        ("Carregador", "o mais procurado da casa: ninguém sabe onde está", charger),
        # NATAL
        ("Peru", "chegou pra ceia achando que era convidado", peru),
        ("Pavê", "cansado do 'é pavê ou pacomê?' todo Natal", O(kind="box", w=260, h=170, col=(0.98, 0.92, 0.78), mood="sarcastic", face=0.45, er=22, legs=30, tex=stripes_v((0.6, 0.4, 0.25), 4, 0.25),
                                                              top=lambda c, x, yb, w, h, s, seed: shape(c, smooth([(x - w / 2, yb - h), (x - w * 0.3, yb - h - 14 * s), (x, yb - h - 4 * s), (x + w * 0.3, yb - h - 16 * s), (x + w / 2, yb - h)], 4), (0.5, 0.3, 0.2), 2, seed))),
        ("Panetone", "acha que tem fruta cristalizada demais (e tem)", O(kind="dome", w=220, h=230, col=(0.88, 0.62, 0.3), mood="excited", face=0.5, er=22, legs=30, tex=dots((0.85, 0.25, 0.2), 10, 6, 0.8),
                                                                  under=lambda c, x, yb, w, h, s, seed: shape(c, [(x - w * 0.52, yb), (x + w * 0.52, yb), (x + w * 0.52, yb - h * 0.45), (x - w * 0.52, yb - h * 0.45)], (0.9, 0.85, 0.7), 2.4, seed))),
        ("Farofa", "se mete em tudo, gruda em todo mundo", O(kind="pot", w=230, h=120, col=(0.93, 0.78, 0.45), mood="sly", face=0.5, er=20, legs=24, tex=dots((0.6, 0.4, 0.2), 30, 2.5, 0.7))),
        ("Pisca-pisca", "sai da caixa todo ano enrolado; metade dele queimou em 2019", lambda c, x, yb, s, seed: pisca(c, x, yb, s, seed)),
        ("Tampa", "a tampa azul da gaveta: jura que serve em todo pote", lambda c, x, yb, s, seed: tampa(c, x, yb, s, seed)),
        ("Guarda-roupa", "a vó jura que esconde os presentes nele; ele é só a isca", lambda c, x, yb, s, seed: guarda(c, x, yb, s, "nervous", seed)),
        # 22/12/2026: série semanal "Vó Raiz x Vó Moderna" (a Vó Raiz é a nossa Vó; a Vó Moderna é a outra avó dos netos)
        ("Vó Moderna", "a outra avó: tudo pelo aplicativo, foto de tudo pro grupo da família", Hm(**VO_MODERNA, mood="sly")),
        # 23/12/2026: o papel de presente que a vó reaproveita há nove Natais
        ("Presente", "embrulhado no papel que a vó reaproveita desde 2015; já rodou a família inteira", lambda c, x, yb, s, seed: presente(c, x, yb, s, seed)),
        # 29/12/2026: Kiara (Kiki), a prima avoada do Wi-Fi
        ("Kiara", "a Kiki, 16 anos, filha da Tia: vive na casa da vó pelo Wi-Fi, erra conta, quer ser influencer e pergunta coisa sem pé nem cabeça", Hm(**KIARA, mood="happy")),
    ]
    return L


# ---------------------------------------------------------------- approved cast -> production characters (render2d)
# production key -> name in cast_list(). Any of them can act in an episode: add a voice in cast.json and use the key.
ACTORS = {"pudim": "Pudim", "manteiga": "Manteiga", "margarina": "Pote de Margarina", "melancia": "Melancia", "leite": "Leite",
          "queijo": "Queijo", "refri": "Refri (sem marca)", "alface": "Alface", "cenoura": "Cenoura", "banana": "Banana", "maca": "Maçã",
          "abacaxi": "Abacaxi", "laranja": "Laranja", "passa": "Uva-passa", "panela": "Panela de Pressão", "chaleira": "Chaleira",
          "termica": "Garrafa Térmica", "liquidificador": "Liquidificador", "pao": "Pão de Ontem", "cebola": "Cebola", "arroz": "Arroz",
          "feijao": "Feijão", "pave": "Pavê", "ventilador": "Ventilador", "panetone": "Panetone", "tia": "Tia Fofoqueira", "vizinha": "Vizinha", "vovo": "Vô", "mae": "Mãe", "pai": "Pai",
          "vomoderna": "Vó Moderna", "kiara": "Kiara"}
ACTOR_HUMANS = {"tia", "vizinha", "vovo", "mae", "pai", "vomoderna", "kiara"}
OBJ_MOODS = dict(neutral="sarcastic", happy="happy", excited="excited", sad="sad", scared="scared", shout="shout", sneaky="sarcastic",
                 sarcastic="sarcastic", nervous="nervous", dramatic="dramatic", love="happy", dead="sad")
HUMAN_MOODS = dict(neutral="sly", happy="happy", excited="happy", sad="sad", scared="shout", shout="shout", sneaky="gossip",
                   sarcastic="sly", nervous="sad", dramatic="shout", love="happy")


def actor(fn):
    """A cast_list drawing as an actor: same approved drawing, the mood (and raised arms on big emotions) changes."""
    if hasattr(fn, "obj_spec"):
        def f(c, x, yb, s, expr, seed):
            sp = dict(fn.obj_spec, mood=expr)
            if sp.get("arms") != "none" and expr in ("shout", "scared", "excited", "happy"):
                sp["arms"] = "up"
            elif sp.get("arms") == "up":
                sp["arms"] = "down"
            obj(c, x, yb, s, sp, seed)
    else:
        def f(c, x, yb, s, expr, seed):
            human(c, x, yb, s * 0.85, dict(fn.human_spec, mood=expr), seed)
    return f


# ---------------------------------------------------------------- 17/12/2026: sacola de sacolas, sacola chique, porta, último pedaço de bolo
def sacola(c, x, yb, s, expr, seed):
    """The bag full of bags: a fat plastic bag hanging by its handles, other bags bursting out of the top."""
    expr, _, gift = expr.partition("|")  # "|1" (acao "abrir"): the hidden present shows on top of the bags (22/12/2026)
    w, h = 270 * s, 300 * s
    top = yb - h
    for k, (dx, dy, r, col) in enumerate(((-70, 22, 46, (0.95, 0.75, 0.3)), (66, 20, 48, (0.55, 0.75, 0.55)), (-8, 40, 52, (0.9, 0.5, 0.45)),
                                          (-40, 8, 34, (0.6, 0.72, 0.9)), (36, 6, 34, (0.96, 0.96, 0.92)))):  # crumpled bags peeking out
        cx, cy = x + dx * s, top - dy * s
        pts = [(cx + r * s * (1 + 0.22 * (j % 2)) * math.cos(j * math.pi / 5), cy + r * s * (1 + 0.22 * (j % 2)) * math.sin(j * math.pi / 5)) for j in range(10)]
        shape(c, pts, col, 2.6, seed + 40 + k)
        line(c, [(cx - 12 * s, cy + 8 * s), (cx + 2 * s, cy - 14 * s), (cx + 14 * s, cy + 4 * s)], 1.8, seed + 50 + k)
    for side in (-1, 1):  # the two handles stretched up to the hook
        shape(c, smooth([(x + side * 118 * s, top + 34 * s), (x + side * 96 * s, top - 50 * s), (x + side * 10 * s, top - 142 * s), (x - side * 2 * s, top - 128 * s),
                         (x + side * 62 * s, top - 40 * s), (x + side * 70 * s, top + 30 * s)], 4), (0.93, 0.95, 0.95), LW, seed + 4 + side)
    line(c, smooth([(x, top - 178 * s), (x, top - 150 * s), (x + 12 * s, top - 128 * s), (x + 26 * s, top - 142 * s)], 4, False), 6 * s + 1.5, seed + 8, (0.45, 0.45, 0.48))
    if int(gift or 0):
        gx, gy, g = x - 30 * s, top - 50 * s, 66 * s
        shape(c, [(gx - g, gy + g), (gx - g, gy - g * 0.75), (gx + g, gy - g * 0.75), (gx + g, gy + g)], (0.85, 0.22, 0.25), LW, seed + 90)
        shape(c, [(gx - 11 * s, gy + g), (gx - 11 * s, gy - g * 0.75), (gx + 11 * s, gy - g * 0.75), (gx + 11 * s, gy + g)], (0.98, 0.85, 0.35), 2.2, seed + 91)
        for side in (-1, 1):
            shape(c, smooth([(gx, gy - g * 0.75), (gx + side * 40 * s, gy - g * 1.35), (gx + side * 56 * s, gy - g * 0.85)], 5), (0.98, 0.85, 0.35), 2.6, seed + 92 + side)
    body = smooth([(x - w * 0.3, yb), (x - w * 0.52, yb - h * 0.2), (x - w * 0.56, yb - h * 0.6), (x - w * 0.44, top + 8 * s), (x - w * 0.16, top + 26 * s), (x + w * 0.14, top + 24 * s),
                   (x + w * 0.44, top + 6 * s), (x + w * 0.56, yb - h * 0.55), (x + w * 0.5, yb - h * 0.18), (x + w * 0.28, yb - 2 * s)], 5)
    shape(c, body, (0.93, 0.95, 0.95), LW + 0.6, seed)
    c.save(); B.path(c, body); c.clip()  # the colours inside show through the thin plastic
    for k, (dx, dy, r, col) in enumerate(((-100, 60, 60, (0.9, 0.5, 0.45)), (95, 70, 64, (0.55, 0.75, 0.55)), (-85, 220, 56, (0.6, 0.72, 0.9)), (90, 225, 58, (0.95, 0.75, 0.3)))):
        c.set_source_rgba(*col, 0.3); c.arc(x + dx * s, yb - dy * s, r * s, 0, 7); c.fill()
    c.restore()
    C.soft(c, body, (0.3, 0.35, 0.4), 0.14)
    for k in (-1, 1):
        line(c, [(x + k * w * 0.36, yb - h * 0.82), (x + k * w * 0.42, yb - h * 0.62)], 2, seed + 12 + k, (0.55, 0.6, 0.62))
        line(c, [(x + k * w * 0.3, yb - h * 0.12), (x + k * w * 0.4, yb - h * 0.26)], 2, seed + 14 + k, (0.55, 0.6, 0.62))
    face(c, x, yb - h * 0.55, s, expr, (0.93, 0.95, 0.95), seed + 20, er=33 * s)
    up = expr in ("shout", "scared", "excited", "happy")
    for side in (-1, 1):
        ay = yb - h * 0.45
        noodle_arm(c, x + side * w * 0.54, ay, x + side * (w * 0.54 + (66 if up else 34) * s), ay + (-100 if up else 70) * s, side * 22 * s, seed + 30 + side, lw=LW, fingers=4, splay=1.3)


def chique(c, x, yb, s, expr, seed):
    """The gift bag: pink paper with gold dots, satin ribbon handles and a bow. A snob."""
    w, h, leg = 190 * s, 230 * s, 34 * s
    y2, col = yb - leg, (0.95, 0.62, 0.72)
    for side in (-1, 1):
        lx = x + side * 36 * s
        line(c, [(lx, y2 - 3 * s), (lx + side * 3 * s, yb - 10 * s)], LW, seed + 70 + side)
        shape(c, smooth([(lx - side * 8 * s, yb), (lx - side * 8 * s, yb - 12 * s), (lx + side * 22 * s, yb - 14 * s), (lx + side * 26 * s, yb)], 4), (0.75, 0.2, 0.35), 2.4, seed + 72 + side)
    line(c, smooth([(x - 46 * s, y2 - h + 6 * s), (x - 40 * s, y2 - h - 66 * s), (x + 40 * s, y2 - h - 66 * s), (x + 46 * s, y2 - h + 6 * s)], 6, False), 6 * s + 1.5, seed + 2, (0.8, 0.62, 0.25))
    body = [(x - w * 0.47, y2), (x - w * 0.5, y2 - h), (x + w * 0.5, y2 - h), (x + w * 0.47, y2)]
    shape(c, body, col, LW + 0.6, seed)
    c.save(); B.path(c, body); c.clip()
    for i in range(5):
        for j in range(6):
            c.set_source_rgba(0.98, 0.86, 0.5, 0.9); c.arc(x + (i - 2 + 0.5 * (j % 2)) * 44 * s, y2 - (j + 0.4) * 42 * s, 5.5 * s, 0, 7); c.fill()
    c.restore()
    C.soft(c, body, (0.5, 0.15, 0.3), 0.15)
    by = y2 - h * 0.93
    for side in (-1, 1):  # bow
        shape(c, smooth([(x, by), (x + side * 46 * s, by - 26 * s), (x + side * 52 * s, by + 20 * s)], 5), (0.8, 0.2, 0.36), 2.4, seed + 5 + side)
    shape(c, ell(x, by, 10 * s, 10 * s, 12), (0.8, 0.2, 0.36), 2.2, seed + 8)
    face(c, x, y2 - h * 0.52, s, expr, col, seed + 20, er=25 * s)
    up = expr in ("shout", "scared", "excited", "happy")
    for side in (-1, 1):
        ay = y2 - h * 0.4
        noodle_arm(c, x + side * w * 0.48, ay, x + side * (w * 0.48 + (54 if up else 30) * s), ay + (-86 if up else 56) * s, side * 20 * s, seed + 30 + side, lw=LW, fingers=4, splay=1.3)


def porta(c, x, yb, s, expr, seed):
    """Prop: grandma's kitchen door (the bag of bags hangs behind it)."""
    w, h = 430 * s, 900 * s
    shape(c, [(x - w * 0.56, yb), (x - w * 0.56, yb - h * 1.04), (x + w * 0.56, yb - h * 1.04), (x + w * 0.56, yb)], (0.86, 0.8, 0.68), LW, seed)
    shape(c, [(x - w / 2, yb), (x - w / 2, yb - h), (x + w / 2, yb - h), (x + w / 2, yb)], (0.62, 0.74, 0.72), LW + 0.4, seed + 1)
    for (y0, y1) in ((0.06, 0.42), (0.5, 0.94)):
        line(c, [(x - w * 0.36, yb - h * y0), (x - w * 0.36, yb - h * y1), (x + w * 0.36, yb - h * y1), (x + w * 0.36, yb - h * y0)], 2.4, seed + 3, (0.35, 0.46, 0.46), closed=True)
    shape(c, ell(x + w * 0.42, yb - h * 0.46, 14 * s, 14 * s, 16), (0.85, 0.68, 0.3), 2.4, seed + 6)


BOLO_W = (1.0, 0.6, 0.33, 0.0)  # width left after each "só um pedacinho"


def bolo(c, x, yb, s, expr, seed):
    """The last slice of cake on its plate. expr may carry the cuts taken: "shout|2" (0 whole ... 3 only a crumb)."""
    expr, _, k = expr.partition("|")
    k = min(3, int(k or 0))
    sponge, cream, choc = (0.93, 0.74, 0.42), (0.99, 0.95, 0.86), (0.42, 0.24, 0.16)
    shape(c, ell(x, yb - 12 * s, 190 * s, 24 * s, 36), (0.97, 0.97, 0.96), LW, seed)
    line(c, ell(x, yb - 15 * s, 150 * s, 15 * s, 30), 1.8, seed + 1, (0.55, 0.65, 0.8), closed=True)
    r = random.Random(5)
    for _ in range(3 + 5 * k):  # crumbs on the plate
        px = x + r.uniform(-135, 135) * s
        shape(c, ell(px, yb - (14 + r.uniform(0, 12)) * s, 5 * s, 4 * s, 7), sponge, 1.2, seed + 2)
    y2 = yb - 18 * s
    if k == 3:  # the crumb
        pts = [(x + 25 * s * (1 + 0.16 * (j % 2)) * math.cos(j * math.pi / 5), y2 - 24 * s + 22 * s * (1 + 0.16 * (j % 2)) * math.sin(j * math.pi / 5)) for j in range(10)]
        shape(c, pts, sponge, 2.4, seed + 3)
        face(c, x, y2 - 29 * s, s * 0.32, expr, sponge, seed + 20, er=9.5 * s)
        up = expr in ("shout", "scared", "excited", "happy")
        for side in (-1, 1):
            noodle_arm(c, x + side * 25 * s, y2 - 20 * s, x + side * 46 * s, y2 - (48 if up else 6) * s, side * 7 * s, seed + 30 + side, lw=2, fingers=3)
        return
    w, h = 250 * s * BOLO_W[k], 185 * s
    cut = [0, 10, 8][k] * s  # the bitten side is uneven
    L, R_ = x - w / 2, x + w / 2
    edge = [(R_, y2), (R_ - cut, y2 - h * 0.2), (R_ + cut * 0.4, y2 - h * 0.42), (R_ - cut, y2 - h * 0.65), (R_, y2 - h)]
    body = [(L, y2 - h), (L, y2)] + edge
    shape(c, body, sponge, LW + 0.6, seed + 3)
    c.save(); B.path(c, body); c.clip()
    for f in (0.3, 0.62):
        c.set_source_rgb(*cream); c.rectangle(L - 5, y2 - h * f - 10 * s, w + 10, 20 * s); c.fill()
        line(c, [(L, y2 - h * f - 10 * s), (R_, y2 - h * f - 10 * s)], 1.8, seed + 5); line(c, [(L, y2 - h * f + 10 * s), (R_, y2 - h * f + 10 * s)], 1.8, seed + 6)
    c.restore()
    C.soft(c, body, (0.4, 0.22, 0.05), 0.14)
    line(c, body, LW + 0.6, seed + 3, closed=True)
    if k < 2:  # chocolate icing with drips (the vó's "lasquinha" takes it)
        n = 5 if k == 0 else 3
        drip = [(L - 6 * s, y2 - h + 6 * s), (L - 4 * s, y2 - h - 24 * s), (R_ + 4 * s, y2 - h - 24 * s), (R_ + 6 * s, y2 - h + 6 * s)]
        for j in range(n, -1, -1):
            drip.append((L + w * (j + 0.0) / n, y2 - h + (30 if j % 2 else 8) * s))
        shape(c, smooth(drip, 4), choc, LW, seed + 7)
        shape(c, ell(x - w * 0.1, y2 - h - 38 * s, 20 * s, 19 * s, 18), (0.85, 0.18, 0.2), 2.6, seed + 8)
        line(c, smooth([(x - w * 0.1, y2 - h - 54 * s), (x - w * 0.05, y2 - h - 78 * s), (x + 8 * s, y2 - h - 88 * s)], 4, False), 2.4, seed + 9, (0.3, 0.45, 0.2))
    er = (26, 22, 15)[k] * s
    face(c, x, y2 - h * 0.55, er / 26, expr, sponge, seed + 20, er=er)
    up = expr in ("shout", "scared", "excited", "happy")
    for side in (-1, 1):
        ay = y2 - h * 0.42
        noodle_arm(c, x + side * w * 0.48, ay, x + side * (w * 0.48 + (54 if up else 32) * s), ay + (-80 if up else 46) * s, side * 18 * s, seed + 30 + side, lw=LW, fingers=4, splay=1.3)


def louca(c, x, yb, s, expr, seed):
    """Prop: the pile of dishes on the vó's table (22/12/2026)."""
    r = random.Random(4)
    for k in range(6):
        cx, cy = x + r.uniform(-9, 9) * s, yb - (12 + k * 21) * s
        rx = (112 - k * 4) * s
        shape(c, smooth([(cx - rx, cy - 12 * s), (cx - rx * 0.55, cy + 8 * s), (cx + rx * 0.55, cy + 8 * s), (cx + rx, cy - 12 * s)], 4), (0.96, 0.96, 0.95), 2.6, seed + k)
        shape(c, ell(cx, cy - 12 * s, rx, 13 * s, 30), (0.99, 0.99, 0.98), 2.6, seed + 10 + k)
        line(c, ell(cx, cy - 12 * s, rx * 0.72, 8 * s, 26), 1.6, seed + 20 + k, (0.45, 0.6, 0.8), closed=True)
    cy = yb - 142 * s
    shape(c, smooth([(x - 38 * s, cy - 58 * s), (x - 28 * s, cy), (x + 28 * s, cy), (x + 38 * s, cy - 58 * s)], 3), (0.85, 0.5, 0.42), 2.6, seed + 40)
    line(c, ell(x + 44 * s, cy - 32 * s, 16 * s, 16 * s, 14), 2.8, seed + 41)


def guarda(c, x, yb, s, expr, seed):
    """The vó's old wardrobe (22/12/2026): solid wood, the face on the top panel, two doors below. expr may carry "|1" =
    doors open (acao "abrir"): coats on the rail and only a note pinned inside, signed by the vó."""
    expr, _, k = expr.partition("|")
    is_open = int(k or 0) > 0
    wood, dark, light = (0.72, 0.5, 0.32), (0.5, 0.33, 0.2), (0.82, 0.62, 0.42)
    w, h, leg = 380 * s, 620 * s, 34 * s
    y2, top = yb - leg, yb - h
    ph = 205 * s  # the top panel, where the face lives
    for side in (-1, 1):  # turned feet
        lx = x + side * w * 0.38
        shape(c, smooth([(lx - 18 * s, y2 - 2 * s), (lx - 24 * s, yb - 14 * s), (lx - 12 * s, yb), (lx + 12 * s, yb), (lx + 24 * s, yb - 14 * s), (lx + 18 * s, y2 - 2 * s)], 3), dark, 2.6, seed + 1 + side)
    body = [(x - w / 2, y2), (x - w / 2, top), (x + w / 2, top), (x + w / 2, y2)]
    shape(c, body, wood, LW + 1, seed)
    C.soft(c, body, (0.3, 0.17, 0.08), 0.16)
    shape(c, smooth([(x - w * 0.55, top + 14 * s), (x - w * 0.53, top - 12 * s), (x - w * 0.2, top - 16 * s), (x, top - 44 * s), (x + w * 0.2, top - 16 * s), (x + w * 0.53, top - 12 * s), (x + w * 0.55, top + 14 * s)], 4), dark, LW, seed + 5)  # cornice
    for j in range(5):  # grain on the panel's edges
        for side in (-1, 1):
            gx = x + side * (w * 0.33 + j * 9 * s)
            line(c, [(gx, top + 34 * s), (gx + 3 * s, top + ph - 14 * s)], 1.3, seed + 10 + j + side, dark, 0.8)
    dy0, dy1 = top + ph, y2 - 16 * s
    L, R_ = x - w * 0.46, x + w * 0.46
    if is_open:
        shape(c, [(L, dy1), (L, dy0), (R_, dy0), (R_, dy1)], (0.3, 0.2, 0.14), LW, seed + 20)
        line(c, [(L, dy0 + 26 * s), (R_, dy0 + 26 * s)], 5 * s + 1, seed + 21, (0.75, 0.72, 0.65))
        for j, col in enumerate(((0.62, 0.3, 0.36), (0.42, 0.52, 0.66), (0.62, 0.62, 0.4), (0.7, 0.55, 0.7))):  # coats
            cx = L + (0.13 + 0.245 * j) * (R_ - L)
            if j in (1, 2):
                cx += (-14 if j == 1 else 14) * s
            line(c, smooth([(cx, dy0 + 26 * s), (cx + 7 * s, dy0 + 14 * s), (cx + 2 * s, dy0 + 8 * s)], 3, False), 2.4, seed + 24 + j)
            shape(c, smooth([(cx - 12 * s, dy0 + 34 * s), (cx - 40 * s, dy0 + 62 * s), (cx - 36 * s, dy0 + 230 * s), (cx + 36 * s, dy0 + 232 * s), (cx + 40 * s, dy0 + 62 * s), (cx + 12 * s, dy0 + 34 * s)], 3), col, 2.8, seed + 30 + j)
            line(c, [(cx, dy0 + 40 * s), (cx, dy0 + 228 * s)], 1.8, seed + 40 + j)
        nx, ny = x, dy0 + 120 * s  # the note ("|2" = open without the note: something else is inside, especial16)
        if int(k or 0) == 2:
            c.save(); c.translate(nx, ny); c.scale(0.001, 0.001); c.translate(-nx, -ny)
        c.save(); c.translate(nx, ny); c.rotate(-0.06); c.translate(-nx, -ny)
        shape(c, [(nx - 74 * s, ny - 50 * s), (nx + 74 * s, ny - 50 * s), (nx + 74 * s, ny + 58 * s), (nx - 74 * s, ny + 58 * s)], (1, 0.98, 0.86), 3, seed + 50)
        label(c, "EU SABIA!", nx, ny + 0 * s, 23 * s, (0.6, 0.14, 0.12))
        label(c, "ass: VÓ", nx, ny + 36 * s, 21 * s, (0.2, 0.2, 0.25))
        c.restore()
        if int(k or 0) == 2:
            c.restore()
        for side in (-1, 1):  # doors swung outwards (foreshortened)
            ex = L if side < 0 else R_
            d = [(ex, dy0), (ex + side * 86 * s, dy0 - 26 * s), (ex + side * 86 * s, dy1 + 30 * s), (ex, dy1)]
            shape(c, d, light, LW, seed + 60 + side)
            line(c, [(ex + side * 18 * s, dy0 + 26 * s), (ex + side * 68 * s, dy0 + 12 * s), (ex + side * 68 * s, dy1 - 14 * s), (ex + side * 18 * s, dy1 - 24 * s)], 2, seed + 64 + side, dark, 0.6, closed=True)
    else:
        for side in (-1, 1):
            a, b = (L, x - 2 * s) if side < 0 else (x + 2 * s, R_)
            shape(c, [(a, dy1), (a, dy0), (b, dy0), (b, dy1)], light, LW, seed + 60 + side)
            line(c, [(a + 20 * s, dy0 + 22 * s), (b - 20 * s, dy0 + 22 * s), (b - 20 * s, dy1 - 22 * s), (a + 20 * s, dy1 - 22 * s)], 2.2, seed + 64 + side, dark, 0.6, closed=True)
            shape(c, ell(x + side * 17 * s, (dy0 + dy1) / 2, 8 * s, 11 * s, 14), (0.9, 0.75, 0.35), 2.4, seed + 68 + side)
    face(c, x, top + ph * 0.42, s, expr, light, seed + 80, er=38 * s)
    up = expr in ("shout", "scared", "excited", "happy")
    for side in (-1, 1):
        ay = top + ph * 0.75
        noodle_arm(c, x + side * w * 0.5, ay, x + side * (w * 0.5 + (74 if up else 44) * s), ay + (-110 if up else 96) * s, side * 24 * s, seed + 90 + side, lw=LW + 0.4, fingers=4, splay=1.3)


def production():
    """(FN, MOODS, humans) for render2d: every approved drawing of ACTORS + the custom-drawn ones."""
    by = {n: fn for n, _, fn in cast_list()}
    fns = {k: actor(by[n]) for k, n in ACTORS.items()}
    def base(c, x, yb, w, h, s, seed):  # a flat dark foot so the thermos stands on the table
        shape(c, [(x - w * 0.47, yb - 26 * s), (x + w * 0.47, yb - 26 * s), (x + w * 0.45, yb + 26 * s), (x - w * 0.45, yb + 26 * s)], (0.25, 0.25, 0.27), 2.6, seed + 63)
    fns["termica"] = actor(O(**dict(by["Garrafa Térmica"].obj_spec, post=base)))
    fns["peru"] = lambda c, x, yb, s, expr, seed: peru(c, x, yb, s, seed, mood=expr)
    def peru2(c, x, yb, s, expr, seed):  # 22/12: o "peru" da Tia: maior, com a etiqueta do mercado pendurada (é um frangão)
        peru(c, x, yb, s * 1.18, seed + 7, mood=expr)
        tx, ty = x + 150 * s, yb - 120 * s
        line(c, [(x + 105 * s, yb - 170 * s), (tx, ty - 26 * s)], 2.2, seed + 80)
        shape(c, [(tx - 46 * s, ty - 26 * s), (tx + 46 * s, ty - 26 * s), (tx + 46 * s, ty + 26 * s), (tx - 46 * s, ty + 26 * s)], (0.99, 0.98, 0.9), 2.2, seed + 81)
        c.set_source_rgb(0.2, 0.2, 0.2); c.set_font_size(20 * s); c.move_to(tx - 34 * s, ty + 7 * s); c.show_text("FRAN...")
    fns["peru2"] = peru2
    fns["tv"] = lambda c, x, yb, s, expr, seed: tv(c, x, yb, s, seed, mood=expr)
    fns["celular"] = lambda c, x, yb, s, expr, seed: C.celular(c, x, yb, s * 0.8, expr, seed)
    fns.update(sacola=sacola, chique=chique, porta=porta, bolo=bolo, guarda=guarda, louca=louca)
    fns["carregador"] = lambda c, x, yb, s, expr, seed: charger(c, x, yb, s, seed)
    fns["ventilador"] = lambda c, x, yb, s, expr, seed: fan(c, x, yb, s, seed, mood=expr)  # 18/12: the fan acts (mood-aware face)
    fns["pisca"] = lambda c, x, yb, s, expr, seed: pisca(c, x, yb, s, seed, mood=expr)  # 21/12: pisca-pisca do ano passado
    fns["tampa"] = lambda c, x, yb, s, expr, seed: tampa(c, x, yb, s, seed, mood=expr)  # 21/12: tampa azul da gaveta
    fns["presente"] = lambda c, x, yb, s, expr, seed: presente(c, x, yb, s, seed, mood=expr)  # 23/12: papel de presente reaproveitado
    moods = {k: dict(HUMAN_MOODS if k in ACTOR_HUMANS else OBJ_MOODS) for k in fns}
    # the phone's battery is its mood: by default it lives at 1% (an episode with a full battery uses excited/sneaky)
    moods["celular"] = dict(neutral="dying", happy="hyper", excited="hyper", sad="dying", scared="panic", shout="panic", sneaky="smug",
                            sarcastic="smug", nervous="panic", dramatic="panic", love="hyper", dead="off")
    return fns, moods, set(ACTOR_HUMANS)


def mesa(c, x, yb, s, expr, seed):
    """Prop: grandma's kitchen table with a checked cloth and a coffee cup (drawn as an actor so depth order works)."""
    w, h = 560 * s, 262 * s
    for lx in (-0.42, 0.42):
        line(c, [(x + lx * w, yb - h), (x + lx * w, yb)], 9 * s + 2, seed, (0.45, 0.32, 0.22))
    top = [(x - w * 0.5, yb - h + 16 * s), (x - w * 0.44, yb - h - 26 * s), (x + w * 0.44, yb - h - 26 * s), (x + w * 0.5, yb - h + 16 * s)]
    cloth = [top[0], top[3], (x + w * 0.49, yb - h + 80 * s)] + [(x + w * (0.49 - 0.98 * k / 8), yb - h + (96 if k % 2 else 78) * s) for k in range(1, 9)]
    shape(c, cloth, (0.97, 0.95, 0.9), LW, seed + 1)
    for k in range(1, 12):
        line(c, [(x - w * 0.5 + w * k / 12, yb - h + 16 * s), (x - w * 0.49 + w * 0.98 * k / 12, yb - h + 78 * s)], 5 * s + 1, seed + 2, (0.82, 0.36, 0.32), 0.3)
    line(c, [(x - w * 0.49, yb - h + 48 * s), (x + w * 0.49, yb - h + 48 * s)], 5 * s + 1, seed + 3, (0.82, 0.36, 0.32), 0.3)
    shape(c, top, (0.99, 0.97, 0.93), LW, seed + 4)
    cx, cy = x + w * 0.3, yb - h - 4 * s  # cup and saucer
    shape(c, ell(cx, cy, 40 * s, 9 * s, 20), (0.96, 0.96, 0.95), 2.4, seed + 5)
    shape(c, smooth([(cx - 26 * s, cy - 42 * s), (cx - 20 * s, cy - 4 * s), (cx + 20 * s, cy - 4 * s), (cx + 26 * s, cy - 42 * s)], 3), (0.96, 0.96, 0.95), 2.4, seed + 6)
    line(c, ell(cx + 32 * s, cy - 26 * s, 12 * s, 12 * s, 12), 2.4, seed + 7)
    steam(c, cx, cy - 48 * s, s * 0.6, seed + 8)


def fit_scale(fn, seed, target_h=430, max_w=310):
    """Scale so every character fills about the same box on the sheet (they are drawn at different native sizes)."""
    import numpy as np
    S = cairo.ImageSurface(cairo.FORMAT_A8, 1600, 1600)
    c = cairo.Context(S)
    fn(c, 800, 1400, 1.0, seed)
    a = np.frombuffer(S.get_data(), np.uint8).reshape(1600, S.get_stride())[:, :1600]
    ys, xs = np.where(a > 40)
    if not len(ys):
        return 0.6
    h, w = 1400 - ys.min(), xs.max() - xs.min()
    return min(target_h / max(h, 1), max_w / max(w, 1))


def sheets(out_dir):
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    cast = cast_list()
    per, cols = 14, 7
    groups = [cast[i:i + per] for i in range(0, len(cast), per)]
    files = []
    n0 = 1
    for gi, grp in enumerate(groups):
        W_, H_ = 2450, 1500
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_); c = cairo.Context(surf)
        paper(c, W_, H_)
        label(c, f"ELENCO GELADEIRA DA VÓ — folha {gi + 1}/{len(groups)}  (diga os números que precisa mudar)", W_ / 2, 50, 34, (0.6, 0.14, 0.12))
        for k, (name, desc, fn) in enumerate(grp):
            col, row = k % cols, k // cols
            cx, base = 175 + col * 350, 560 + row * 700
            sc = fit_scale(fn, 11 + n0 + k)
            fn(c, cx, base, sc, 11 + n0 + k)
            label(c, f"{n0 + k}. {name}", cx, base + 55, 26, (0.15, 0.15, 0.15))
            words = desc.split(); lines_, cur = [], ""
            c.select_font_face("Comic Relief"); c.set_font_size(19)
            for w in words:
                t = (cur + " " + w).strip()
                if c.text_extents(t)[4] > 320 and cur:
                    lines_.append(cur); cur = w
                else:
                    cur = t
            lines_.append(cur)
            for j, ln in enumerate(lines_[:3]):
                label(c, ln, cx, base + 88 + j * 24, 19, (0.35, 0.33, 0.3))
        f = out / f"elenco_{gi + 1}.png"
        surf.write_to_png(str(f)); files.append(f)
        n0 += len(grp)
    print(len(cast), "personagens", [str(f) for f in files])
    return files


if __name__ == "__main__":
    sheets(sys.argv[1] if len(sys.argv) > 1 else "/tmp/elenco")

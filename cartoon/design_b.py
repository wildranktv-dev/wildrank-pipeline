#!/usr/bin/env python3
"""Character design v2 for Geladeira da Vó (owner, 11/12/2026: characters looked lifeless and too round; follow the
reference). Principles taken from the reference close-ups:
- eyes bulge out of the silhouette, heavy upper lids, small pupils, bags, asymmetric sizes;
- extreme mouths (the scream takes over the body: teeth, tongue, uvula), crooked sly smiles;
- bodies bend and lean (no upright symmetric primitives);
- shaggy hair/moustaches with scribbled edges;
- thin noodle arms with small drawn hands (fingers);
- graphite scribble shading with real value contrast, grainy paper.
Run: python cartoon/design_b.py out.png  -> a design sheet (5 characters x 3 expressions)."""
import math
import random
import sys

import cairocffi as cairo

INK = (0.13, 0.1, 0.09)
PAPER = (0.94, 0.92, 0.87)


# ---------------------------------------------------------------- primitives
def path(c, pts, closed=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if closed:
        c.close_path()


def wob(pts, amp, seed):
    r = random.Random(seed)
    return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]


def smooth(pts, n=6, closed=True):
    """Catmull-Rom through control points -> organic contour."""
    out = []
    m = len(pts)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % m], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        if not closed:
            p0 = pts[max(i - 1, 0)]; p3 = pts[min(i + 2, m - 1)]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 +
                                    (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    if not closed:
        out.append(pts[-1])
    return out


def ell(cx, cy, rx, ry, n=48, a0=0.0, a1=2 * math.pi, rot=0.0):
    out = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return out


def line(c, pts, lw, seed=0, color=INK, amp=0.6, closed=False):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, f in ((0, 1.0), (1, 0.35)):
        path(c, wob(pts, amp, seed + k * 7), closed)
        c.set_source_rgb(*color); c.set_line_width(lw * f); c.stroke()


def shape(c, pts, fill, lw=5.5, seed=0, amp=0.7):
    path(c, wob(pts, amp * 0.4, seed))
    c.set_source_rgba(*fill) if len(fill) == 4 else c.set_source_rgb(*fill)
    c.fill()
    line(c, pts, lw, seed, amp=amp, closed=True)


def graphite(c, pts, seed, dark=0.45, side=(1, 1), dense=1.0):
    """Pencil scribble shading toward `side` + grain, clipped to the shape."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, h = x1 - x0, y1 - y0
    c.save(); path(c, pts); c.clip()
    g = cairo.LinearGradient(x0 + w * (0.5 - 0.5 * side[0]), y0 + h * (0.5 - 0.5 * side[1]),
                             x0 + w * (0.5 + 0.5 * side[0]), y0 + h * (0.5 + 0.5 * side[1]))
    g.add_color_stop_rgba(0, 0.3, 0.24, 0.2, 0.0); g.add_color_stop_rgba(0.55, 0.3, 0.24, 0.2, 0.08 * dark / 0.45)
    g.add_color_stop_rgba(1, 0.3, 0.24, 0.2, 0.5 * dark)
    c.set_source(g); c.paint()
    r = random.Random(seed)
    n = int(w * h / 260 * dense)
    c.set_line_width(1.1)
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        f = ((x - x0) / max(w, 1) * side[0] + (y - y0) / max(h, 1) * side[1]) / (abs(side[0]) + abs(side[1]) + 1e-6)
        f = max(0.0, f + (0.5 if side[0] < 0 else 0) * 0)
        if r.random() > f * 1.3:
            continue
        L = r.uniform(5, 14)
        a = -0.9 + r.uniform(-0.15, 0.15)
        c.set_source_rgba(0.2, 0.15, 0.12, 0.08 + 0.22 * f * dark / 0.45)
        c.move_to(x, y); c.line_to(x + L * math.cos(a), y + L * math.sin(a)); c.stroke()
    for _ in range(int(w * h / 90)):
        c.set_source_rgba(0.25, 0.2, 0.15, r.uniform(0.03, 0.1))
        c.rectangle(r.uniform(x0, x1), r.uniform(y0, y1), 1.3, 1.3); c.fill()
    c.restore()


def shaggy(cx, cy, rx, ry, seed, spikes=22, jag=0.22, a0=0.0, a1=2 * math.pi):
    r = random.Random(seed)
    pts = []
    n = spikes * 3
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        k = 1 + (jag if i % 3 == 1 else -jag * 0.3) * r.uniform(0.6, 1.2)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return pts


# ---------------------------------------------------------------- face parts
def eye(c, x, y, r, look=(0, 0), lid=0.35, lid_tilt=0.0, bag=True, skin=(0.9, 0.85, 0.75), seed=0, lw=4.5, pupil=0.27):
    """Bulging eye: white sphere, small pupil, heavy upper lid (filled with skin) and a bag line."""
    shape(c, ell(x, y, r, r * 1.05, 36), (1, 1, 0.98), lw, seed, amp=0.5)
    # owner, 13/12/2026: every eye must show its black dot. Heavy lids are capped and the pupil is pushed just
    # below the lid line, so a sleepy / laughing eye never looks empty.
    lid = min(lid, 0.64)
    px, py = x + look[0] * r * 0.5, y + look[1] * r * 0.45
    if lid > 0.02:
        y_lid = y - r + 2 * r * lid + abs(lid_tilt) * r
        py = max(py, min(y_lid + r * pupil * 0.95, y + r * 0.82))
        px = x + (px - x) * max(0.0, 1 - (py - y) / r) ** 0.5
    c.set_source_rgb(*INK); c.arc(px, py, r * pupil, 0, 7); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(px + r * pupil * 0.35, py - r * pupil * 0.35, r * pupil * 0.3, 0, 7); c.fill()
    if lid > 0.02:
        c.save(); c.arc(x, y, r * 1.02, 0, 7); c.clip()
        yl = y - r + 2 * r * lid
        c.move_to(x - r * 1.2, y - r * 1.3); c.line_to(x + r * 1.2, y - r * 1.3)
        c.line_to(x + r * 1.2, yl - lid_tilt * r); c.line_to(x - r * 1.2, yl + lid_tilt * r); c.close_path()
        c.set_source_rgb(*skin); c.fill(); c.restore()
        line(c, [(x - r * 1.05, y - r + 2 * r * lid + lid_tilt * r), (x, y - r + 2 * r * lid - r * 0.08),
                 (x + r * 1.05, y - r + 2 * r * lid - lid_tilt * r)], lw * 1.6, seed + 3)
    if bag:
        line(c, ell(x, y + r * 0.15, r * 0.9, r * 1.05, 12, 0.35, math.pi - 0.35), lw * 0.55, seed + 5)


def brow(c, x, y, w, ang, thick, seed, color=INK):
    """Tapered brow (thick in the middle)."""
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(11):
        t = i / 10
        bx, by = x + (t - 0.5) * w * ca, y + (t - 0.5) * w * sa - math.sin(t * math.pi) * w * 0.08
        pts.append((bx, by))
    top = [(px - sa * thick * math.sin((i / 10) * math.pi + 0.15) / 2, py - ca * thick * math.sin((i / 10) * math.pi + 0.15) / 2) for i, (px, py) in enumerate(pts)]
    bot = [(px + sa * thick * math.sin((i / 10) * math.pi + 0.15) / 2, py + ca * thick * math.sin((i / 10) * math.pi + 0.15) / 2) for i, (px, py) in enumerate(pts)]
    path(c, wob(top + bot[::-1], 0.5, seed)); c.set_source_rgb(*color); c.fill()


TALK = None  # set by the episode renderer: mouth openness 0..1 of the character being drawn while it speaks


def mouth(c, x, y, w, kind, seed, lw=4.5, open_=1.0):
    if TALK is not None and TALK > 0.12 and kind != "scream":
        k = min(1.0, TALK)
        pts = smooth([(x - w * (0.3 + 0.1 * k), y), (x, y - w * 0.08), (x + w * (0.32 + 0.1 * k), y + w * 0.02),
                      (x + w * 0.12, y + w * (0.12 + 0.45 * k)), (x - w * 0.18, y + w * (0.1 + 0.42 * k))], 6)
        shape(c, pts, (0.2, 0.08, 0.07), lw, seed)
        if k > 0.45:
            c.save(); path(c, pts); c.clip()
            c.set_source_rgb(0.85, 0.42, 0.42); c.arc(x, y + w * (0.12 + 0.45 * k), w * 0.22, 0, 7); c.fill()
            c.set_source_rgb(1, 0.99, 0.95); c.rectangle(x - w, y - w * 0.2, 2 * w, w * 0.16); c.fill()
            c.restore(); line(c, pts, lw, seed, closed=True)
        return
    if TALK is not None and kind == "scream":
        open_ = 0.55 + 0.55 * min(1.0, TALK)
    if kind == "smirk":
        line(c, smooth([(x - w * 0.5, y - w * 0.02), (x - w * 0.1, y + w * 0.12), (x + w * 0.35, y + w * 0.02), (x + w * 0.55, y - w * 0.16)], 6, False), lw, seed)
        line(c, [(x + w * 0.5, y - w * 0.2), (x + w * 0.6, y - w * 0.1)], lw * 0.7, seed + 1)  # dimple
    elif kind == "sad":
        line(c, smooth([(x - w * 0.45, y + w * 0.14), (x - w * 0.15, y - w * 0.04), (x + w * 0.15, y - w * 0.05), (x + w * 0.45, y + w * 0.16)], 6, False), lw, seed)
        for k in (-1, 1):  # quivering chin
            line(c, [(x + k * w * 0.12, y + w * 0.28), (x + k * w * 0.16, y + w * 0.36)], lw * 0.5, seed + 3 + k)
    elif kind == "grin":
        pts = smooth([(x - w * 0.55, y - w * 0.08), (x, y + w * 0.06), (x + w * 0.55, y - w * 0.1), (x + w * 0.3, y + w * 0.42),
                      (x - w * 0.3, y + w * 0.4)], 6)
        shape(c, pts, (0.22, 0.08, 0.07), lw, seed)
        c.save(); path(c, pts); c.clip()
        c.set_source_rgb(1, 0.99, 0.95); path(c, [(x - w, y - w), (x + w, y - w), (x + w, y + w * 0.12), (x - w, y + w * 0.1)]); c.fill()
        for k in range(-3, 4):
            line(c, [(x + k * w * 0.14, y - w * 0.1), (x + k * w * 0.14, y + w * 0.1)], 1.6, seed + 10 + k)
        c.set_source_rgb(0.8, 0.38, 0.38); c.arc(x + w * 0.05, y + w * 0.42, w * 0.28, 0, 7); c.fill()
        c.restore(); line(c, pts, lw, seed, closed=True)
    elif kind == "scream":
        h = w * 1.7 * open_
        pts = smooth([(x - w * 0.42, y - h * 0.08), (x, y - h * 0.14), (x + w * 0.45, y - h * 0.05), (x + w * 0.55, y + h * 0.5),
                      (x + w * 0.28, y + h * 0.95), (x - w * 0.25, y + h), (x - w * 0.55, y + h * 0.55)], 7)
        shape(c, pts, (0.1, 0.06, 0.06), lw * 1.1, seed)
        c.save(); path(c, pts); c.clip()
        c.set_source_rgb(1, 0.99, 0.95)  # top teeth
        path(c, [(x - w, y - h * 0.3), (x + w, y - h * 0.3), (x + w, y + h * 0.07), (x - w, y + h * 0.1)]); c.fill()
        for k in range(-4, 5):
            line(c, [(x + k * w * 0.12, y - h * 0.1), (x + k * w * 0.11, y + h * 0.08)], 1.4, seed + 20 + k)
        c.set_source_rgb(0.85, 0.42, 0.42); c.save(); c.translate(x + w * 0.05, y + h * 0.88); c.scale(1, 0.55)
        c.arc(0, 0, w * 0.42, 0, 7); c.restore(); c.fill()  # tongue
        line(c, [(x + w * 0.05, y + h * 0.72), (x + w * 0.05, y + h * 0.9)], 1.6, seed + 40)
        shape(c, ell(x - w * 0.02, y + h * 0.2, w * 0.07, w * 0.12, 16), (0.75, 0.3, 0.32), 1.6, seed + 41)  # uvula
        c.restore()
    else:  # talk
        pts = smooth([(x - w * 0.35, y), (x, y - w * 0.06), (x + w * 0.38, y + w * 0.02), (x + w * 0.1, y + w * 0.34), (x - w * 0.2, y + w * 0.3)], 6)
        shape(c, pts, (0.2, 0.08, 0.07), lw, seed)


# owner, 16/12/2026 (actions follow the line): render2d sets ARM_CTX before drawing a character so its own arms reach a
# point (hold a hand, hug, point). {"cx": body x, "side": +1 right arm / -1 left / 0 any, "pts": [(x, y)...], "max": px}
ARM_CTX = None


def noodle_arm(c, sx, sy, ex, ey, bend, seed, lw=3.2, fingers=3, splay=1.0):
    ctx = ARM_CTX
    if ctx and ctx.get("pts") and (ctx.get("side", 0) == 0 or (sx - ctx["cx"]) * ctx["side"] > 0):
        ex, ey = ctx["pts"].pop(0)
        dx, dy = ex - sx, ey - sy
        L = math.hypot(dx, dy)
        if L > ctx.get("max", 1e9):
            ex, ey = sx + dx * ctx["max"] / L, sy + dy * ctx["max"] / L
        bend = 0.18 * (1 if dx > 0 else -1) * min(L, ctx.get("max", L))
    pts = smooth([(sx, sy), ((sx + ex) / 2 + bend, (sy + ey) / 2 - abs(bend) * 0.3), (ex, ey)], 8, False)
    line(c, pts, lw, seed, amp=0.4)
    a = math.atan2(ey - sy, ex - sx)
    for k in range(fingers):
        fa = a + (k - (fingers - 1) / 2) * 0.55 * splay
        line(c, [(ex, ey), (ex + 13 * math.cos(fa), ey + 13 * math.sin(fa))], lw * 0.9, seed + 3 + k, amp=0.3)
    ta = a - 1.4
    line(c, [(ex, ey), (ex + 9 * math.cos(ta), ey + 9 * math.sin(ta))], lw * 0.9, seed + 9, amp=0.3)


def bend_pts(pts, bx, by_top, by_bot, amount):
    """Bend a body: the top shifts sideways by `amount`, the base stays."""
    out = []
    for x, y in pts:
        t = max(0.0, min(1.0, (by_bot - y) / max(1, by_bot - by_top)))
        out.append((x + amount * t * t, y))
    return out


# ---------------------------------------------------------------- characters
SK = (0.93, 0.8, 0.68)


def controle(c, x, yb, s, expr, seed):
    """The boss remote: tall, slightly bent, frog eyes on top, shaggy moustache, plastic wrap + tape."""
    h, w = 330 * s, 118 * s
    lean = {"smug": -14, "scream": 0, "love": 18, "nervous": -6, "dead": 24}[expr] * s
    stretch = 1.18 if expr == "scream" else 1.0
    top = yb - h * stretch
    body = smooth([(x - w * 0.46, yb), (x - w * 0.5, yb - h * 0.5 * stretch), (x - w * 0.44, top + 20 * s), (x - w * 0.1, top),
                   (x + w * 0.32, top + 4 * s), (x + w * 0.48, top + 30 * s), (x + w * 0.52, yb - h * 0.5 * stretch), (x + w * 0.46, yb)], 6)
    body = bend_pts(body, x, top, yb, lean)
    # arms behind
    if expr == "smug":
        noodle_arm(c, x - w * 0.45 + lean * 0.4, yb - h * 0.45, x - w * 0.85, yb - h * 0.3, -20 * s, seed + 1)
        noodle_arm(c, x + w * 0.48 + lean * 0.4, yb - h * 0.45, x + w * 0.85, yb - h * 0.32, 20 * s, seed + 2)
    shape(c, body, (0.36, 0.35, 0.37), 6 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.6, side=(1, 0.6))
    # buttons
    cols = [(0.78, 0.36, 0.33), (0.45, 0.65, 0.45), (0.85, 0.75, 0.4), (0.4, 0.5, 0.75)]
    for k in range(9):
        bx = x - w * 0.22 + (k % 3) * w * 0.22 + lean * 0.25
        by = yb - h * stretch * 0.42 + (k // 3) * 34 * s
        shape(c, ell(bx, by, 11 * s, 8 * s, 14), cols[k % 4] if k < 4 else (0.72, 0.7, 0.68), 2.5, seed + 3 + k, amp=0.3)
    # plastic wrap highlights + wrinkled tape
    for k in range(3):
        line(c, [(x - w * 0.3 + k * 22 * s + lean, top + 30 * s), (x - w * 0.22 + k * 22 * s + lean * 0.9, top + 90 * s)], 3, seed + 20 + k, (1, 1, 1), 0.4)
    ty = yb - h * stretch * 0.22
    tape = smooth([(x - w * 0.62, ty), (x, ty - 6 * s), (x + w * 0.62, ty - 2 * s), (x + w * 0.62, ty + 26 * s), (x, ty + 22 * s), (x - w * 0.62, ty + 28 * s)], 4)
    shape(c, tape, (0.88, 0.82, 0.58, 0.9), 3, seed + 25)
    for k in range(4):
        line(c, [(x - w * 0.4 + k * w * 0.27, ty + 2 * s), (x - w * 0.35 + k * w * 0.27, ty + 22 * s)], 1.3, seed + 26 + k, (0.6, 0.55, 0.4))
    fx = x + lean * 0.85
    fy = top + 62 * s
    skin = (0.5, 0.49, 0.5)
    if expr == "smug":
        eye(c, fx - 30 * s, fy - 22 * s, 30 * s, (0.5, 0.1), 0.52, 0.12, skin=skin, seed=seed + 30)
        eye(c, fx + 28 * s, fy - 26 * s, 34 * s, (0.5, 0.1), 0.45, -0.15, skin=skin, seed=seed + 31)
        brow(c, fx - 32 * s, fy - 62 * s, 50 * s, 0.25, 9 * s, seed + 32)
        brow(c, fx + 30 * s, fy - 78 * s, 54 * s, -0.35, 9 * s, seed + 33)
        mouth(c, fx + 4 * s, fy + 48 * s, 56 * s, "smirk", seed + 34)
    elif expr == "scream":
        eye(c, fx - 34 * s, fy - 40 * s, 38 * s, (0, 0), 0.0, skin=skin, seed=seed + 30, pupil=0.16)
        eye(c, fx + 34 * s, fy - 44 * s, 42 * s, (0, 0), 0.0, skin=skin, seed=seed + 31, pupil=0.16)
        brow(c, fx - 36 * s, fy - 96 * s, 52 * s, -0.4, 9 * s, seed + 32)
        brow(c, fx + 36 * s, fy - 104 * s, 56 * s, 0.4, 9 * s, seed + 33)
        mouth(c, fx, fy + 26 * s, 74 * s, "scream", seed + 34, open_=1.0)
        noodle_arm(c, x - w * 0.5, yb - h * 0.55, fx - 70 * s, fy + 30 * s, -30 * s, seed + 1)
        noodle_arm(c, x + w * 0.5, yb - h * 0.55, fx + 74 * s, fy + 26 * s, 30 * s, seed + 2)
    elif expr == "nervous":
        eye(c, fx - 30 * s, fy - 26 * s, 32 * s, (-0.8, 0.1), 0.2, -0.1, skin=skin, seed=seed + 30, pupil=0.2)
        eye(c, fx + 30 * s, fy - 28 * s, 34 * s, (-0.8, 0.1), 0.2, 0.1, skin=skin, seed=seed + 31, pupil=0.2)
        brow(c, fx - 32 * s, fy - 70 * s, 50 * s, -0.4, 8 * s, seed + 32); brow(c, fx + 32 * s, fy - 74 * s, 50 * s, 0.4, 8 * s, seed + 33)
        if TALK is not None and TALK > 0.12:
            mouth(c, fx, fy + 46 * s, 44 * s, "talk", seed + 34)
        else:
            line(c, [(fx - 30 * s, fy + 50 * s), (fx - 15 * s, fy + 42 * s), (fx, fy + 50 * s), (fx + 15 * s, fy + 42 * s), (fx + 30 * s, fy + 50 * s)], 4.5, seed + 34)
        for k in range(2):
            shape(c, [(fx + 72 * s, fy - 60 * s + k * 34 * s), (fx + 82 * s, fy - 38 * s + k * 34 * s), (fx + 72 * s, fy - 30 * s + k * 34 * s), (fx + 62 * s, fy - 38 * s + k * 34 * s)], (0.62, 0.8, 0.95), 2, seed + 35 + k)
        noodle_arm(c, x - w * 0.45, yb - h * 0.45, x - w * 0.8, yb - h * 0.25, -20 * s, seed + 1)
        noodle_arm(c, x + w * 0.48, yb - h * 0.45, fx + 30 * s, fy + 60 * s, 30 * s, seed + 2)
    elif expr == "dead":
        for side in (-1, 1):
            ex = fx + side * 30 * s
            line(c, [(ex - 16 * s, fy - 40 * s), (ex + 16 * s, fy - 8 * s)], 6, seed + 30 + side)
            line(c, [(ex - 16 * s, fy - 8 * s), (ex + 16 * s, fy - 40 * s)], 6, seed + 32 + side)
        line(c, smooth([(fx - 30 * s, fy + 52 * s), (fx, fy + 44 * s), (fx + 30 * s, fy + 54 * s)], 5, False), 4, seed + 34)
        shape(c, D_tongue(fx + 12 * s, fy + 52 * s, s), (0.85, 0.42, 0.42), 2.5, seed + 36)
        noodle_arm(c, x - w * 0.45, yb - h * 0.45, x - w * 0.75, yb - h * 0.1, -10 * s, seed + 1)
        noodle_arm(c, x + w * 0.48, yb - h * 0.45, x + w * 0.78, yb - h * 0.08, 10 * s, seed + 2)
    else:  # love
        eye(c, fx - 28 * s, fy - 22 * s, 30 * s, (0.2, -0.3), 0.62, 0.05, skin=skin, seed=seed + 30)
        eye(c, fx + 28 * s, fy - 24 * s, 31 * s, (0.2, -0.3), 0.6, -0.05, skin=skin, seed=seed + 31)
        brow(c, fx - 30 * s, fy - 62 * s, 48 * s, -0.25, 8 * s, seed + 32)
        brow(c, fx + 30 * s, fy - 66 * s, 50 * s, 0.25, 8 * s, seed + 33)
        mouth(c, fx, fy + 46 * s, 60 * s, "grin", seed + 34)
        c.set_source_rgba(0.85, 0.35, 0.35, 0.35); c.arc(fx - 56 * s, fy + 20 * s, 16 * s, 0, 7); c.fill(); c.arc(fx + 56 * s, fy + 18 * s, 16 * s, 0, 7); c.fill()
        noodle_arm(c, x - w * 0.48, yb - h * 0.45, fx - 20 * s, fy + 92 * s, -40 * s, seed + 1)
        noodle_arm(c, x + w * 0.48, yb - h * 0.45, fx + 20 * s, fy + 94 * s, 40 * s, seed + 2)
    # shaggy boss moustache (over the mouth top)
    if expr not in ("scream", "dead"):
        my = fy + 30 * s
        for side in (-1, 1):
            m = shaggy(fx + side * 24 * s, my, 30 * s, 13 * s, seed + 40 + side, spikes=10, jag=0.28)
            shape(c, m, (0.2, 0.17, 0.15), 2.5, seed + 42 + side)


def curls(c, cx, cy, rx, ry, seed, n=16, col=(0.88, 0.87, 0.85), a0=math.pi * 0.95, a1=math.pi * 2.05, size=0.26):
    """Curly hair: overlapping little curls (each with a spiral stroke) along an arc, plus a filled core."""
    core = ell(cx, cy, rx * 0.92, ry * 0.85, 40, a0, a1) + [(cx + rx * 0.8, cy + ry * 0.3), (cx - rx * 0.8, cy + ry * 0.3)]
    path(c, core); c.set_source_rgb(*col); c.fill()
    r = random.Random(seed)
    for k in range(n):
        a = a0 + (a1 - a0) * k / (n - 1)
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        rr = rx * size * r.uniform(0.85, 1.1)
        shape(c, ell(px, py, rr, rr * 0.9, 18), col, 3.2, seed + k, amp=0.5)
        line(c, ell(px + rr * 0.1, py, rr * 0.45, rr * 0.4, 12, 0.5, 5.2), 1.6, seed + 30 + k, (0.55, 0.55, 0.55))
    for k in range(7):
        px, py = cx + r.uniform(-rx * 0.5, rx * 0.5), cy + r.uniform(-ry * 0.4, ry * 0.1)
        line(c, ell(px, py, rx * 0.12, rx * 0.1, 10, 0.5, 5.2), 1.5, seed + 60 + k, (0.6, 0.6, 0.6))


def D_tongue(x, y, s):
    return smooth([(x - 10 * s, y), (x + 10 * s, y), (x + 9 * s, y + 18 * s), (x, y + 24 * s), (x - 9 * s, y + 18 * s)], 4)


def almofada(c, x, yb, s, expr, seed):
    """The Almofada (crochet cushion): squishy, sleepy-eyed accomplice of the Controle."""
    w, h = 250 * s, 190 * s
    sq = {"whisper": 0.0, "gasp": -0.12, "happy": 0.06}[expr]
    w2, h2 = w * (1 + sq), h * (1 - sq)
    top = yb - h2
    body = smooth([(x - w2 * 0.5, yb - h2 * 0.1), (x - w2 * 0.56, top + h2 * 0.45), (x - w2 * 0.48, top + h2 * 0.05), (x, top + h2 * 0.12),
                   (x + w2 * 0.48, top + h2 * 0.03), (x + w2 * 0.56, top + h2 * 0.45), (x + w2 * 0.5, yb - h2 * 0.08), (x, yb)], 6)
    shape(c, body, (0.9, 0.62, 0.6), 5.5 * s ** 0.5, seed)
    for k in range(9):  # crochet flowers
        a = k * 2 * math.pi / 9
        line(c, ell(x + w2 * 0.3 * math.cos(a), top + h2 * 0.58 + h2 * 0.26 * math.sin(a), 12 * s, 11 * s, 14), 2, seed + 2 + k, (0.6, 0.35, 0.35), 0.3)
    graphite(c, body, seed + 1, dark=0.45, side=(1, 0.7))
    for corner in ((-1, -1), (1, -1), (-1, 1), (1, 1)):  # tassels
        cx, cy = x + corner[0] * w2 * 0.5, (top + h2 * 0.06) if corner[1] < 0 else (yb - h2 * 0.08)
        for k in range(4):
            line(c, [(cx, cy), (cx + corner[0] * (14 + k * 4) * s, cy + corner[1] * (10 + k * 5) * s)], 2.2, seed + 20 + k)
    fx, fy = x, top + h2 * 0.42
    skin = (0.9, 0.62, 0.6)
    if expr == "whisper":
        eye(c, fx - 30 * s, fy, 27 * s, (0.7, 0.2), 0.55, 0.1, skin=skin, seed=seed + 30)
        eye(c, fx + 28 * s, fy - 2 * s, 28 * s, (0.7, 0.2), 0.58, -0.1, skin=skin, seed=seed + 31)
        mouth(c, fx + 6 * s, fy + 44 * s, 42 * s, "smirk", seed + 34)
    elif expr == "gasp":
        eye(c, fx - 32 * s, fy - 6 * s, 32 * s, (0, 0), 0.0, skin=skin, seed=seed + 30, pupil=0.16)
        eye(c, fx + 32 * s, fy - 8 * s, 34 * s, (0, 0), 0.0, skin=skin, seed=seed + 31, pupil=0.16)
        mouth(c, fx, fy + 40 * s, 40 * s, "scream", seed + 34, open_=0.5)
    else:
        eye(c, fx - 30 * s, fy, 27 * s, (0, -0.2), 0.65, -0.05, skin=skin, seed=seed + 30)
        eye(c, fx + 30 * s, fy, 27 * s, (0, -0.2), 0.65, 0.05, skin=skin, seed=seed + 31)
        mouth(c, fx, fy + 42 * s, 48 * s, "grin", seed + 34)
    c.set_source_rgba(0.85, 0.35, 0.4, 0.3); c.arc(fx - 58 * s, fy + 24 * s, 14 * s, 0, 7); c.fill(); c.arc(fx + 58 * s, fy + 22 * s, 14 * s, 0, 7); c.fill()


def pilha(c, x, yb, s, expr, seed):
    """The Pilha (AA battery): small, loyal, heroic; copper top like a helmet."""
    h, w = 230 * s, 86 * s
    lean = {"heroic": -10, "panic": 0, "fallen": 0}[expr] * s
    top = yb - h
    body = smooth([(x - w * 0.5, yb), (x - w * 0.52, top + h * 0.3), (x - w * 0.46, top + 22 * s), (x + w * 0.46, top + 22 * s),
                   (x + w * 0.52, top + h * 0.3), (x + w * 0.5, yb)], 4)
    body = bend_pts(body, x, top, yb, lean)
    shape(c, body, (0.22, 0.21, 0.23), 5 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.6, side=(1, 0.5))
    capb = smooth([(x - w * 0.5 + lean, top + h * 0.32), (x - w * 0.48 + lean, top + 20 * s), (x + w * 0.48 + lean, top + 20 * s), (x + w * 0.5 + lean, top + h * 0.32)], 3)
    shape(c, capb, (0.88, 0.56, 0.25), 4.5, seed + 2)
    shape(c, smooth([(x - w * 0.18 + lean, top + 22 * s), (x - w * 0.16 + lean, top), (x + w * 0.16 + lean, top), (x + w * 0.18 + lean, top + 22 * s)], 3), (0.78, 0.76, 0.74), 3.5, seed + 3)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34 * s)
    c.move_to(x - 9 * s + lean, top + h * 0.24); c.set_source_rgb(*INK); c.show_text("+")
    fx, fy = x + lean * 0.5, top + h * 0.55
    face = ell(fx, fy + 6 * s, 36 * s, 44 * s, 24)
    shape(c, face, (0.94, 0.92, 0.86), 3, seed + 4)
    sk = (0.94, 0.92, 0.86)
    if expr == "heroic":
        eye(c, fx - 15 * s, fy - 6 * s, 15 * s, (0.3, -0.2), 0.35, -0.2, skin=sk, seed=seed + 30, lw=3)
        eye(c, fx + 16 * s, fy - 7 * s, 16 * s, (0.3, -0.2), 0.35, 0.2, skin=sk, seed=seed + 31, lw=3)
        brow(c, fx - 15 * s, fy - 28 * s, 22 * s, 0.4, 5 * s, seed + 32); brow(c, fx + 16 * s, fy - 29 * s, 22 * s, -0.4, 5 * s, seed + 33)
        mouth(c, fx, fy + 22 * s, 24 * s, "grin", seed + 34, lw=3)
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, x - w * 1.0, yb - h * 0.85, -20 * s, seed + 5, fingers=4)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 0.9, yb - h * 0.3, 20 * s, seed + 6)
    elif expr == "panic":
        eye(c, fx - 15 * s, fy - 8 * s, 17 * s, (0, 0), 0.0, skin=sk, seed=seed + 30, lw=3, pupil=0.15)
        eye(c, fx + 16 * s, fy - 9 * s, 18 * s, (0, 0), 0.0, skin=sk, seed=seed + 31, lw=3, pupil=0.15)
        mouth(c, fx, fy + 18 * s, 24 * s, "scream", seed + 34, lw=3, open_=0.45)
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, x - w * 0.9, yb - h * 0.9, -20 * s, seed + 5, splay=1.4)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 0.9, yb - h * 0.9, 20 * s, seed + 6, splay=1.4)
    else:  # fallen: dizzy
        for side in (-1, 1):
            line(c, ell(fx + side * 15 * s, fy - 6 * s, 12 * s, 12 * s, 16, 0, 5.5), 3, seed + 30 + side)
        mouth(c, fx, fy + 24 * s, 22 * s, "sad", seed + 34, lw=3)
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, x - w * 0.85, yb - h * 0.1, -10 * s, seed + 5)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 0.85, yb - h * 0.12, 10 * s, seed + 6)


def vo(c, x, yb, s, expr, seed):
    """The vó: short and round, big head with curly grey hair + bun, big round glasses, jowls, floral dress, apron."""
    tilt = {"sly": -0.06, "stern": 0.0, "laugh": 0.07}[expr]
    c.save(); c.translate(x, yb); c.rotate(tilt); c.translate(-x, -yb)
    hr = 132 * s
    hx, hy = x, yb - 470 * s
    # body: round torso, dress to the floor
    body = smooth([(x - 115 * s, yb), (x - 132 * s, yb - 110 * s), (x - 118 * s, hy + hr * 1.35), (x - 62 * s, hy + hr * 0.95),
                   (x + 62 * s, hy + hr * 0.95), (x + 118 * s, hy + hr * 1.35), (x + 132 * s, yb - 110 * s), (x + 115 * s, yb)], 6)
    shape(c, body, (0.55, 0.62, 0.8), 6 * s ** 0.5, seed)
    r = random.Random(seed)
    c.save(); path(c, body); c.clip()
    for _ in range(70):
        fx, fy = r.uniform(x - 150 * s, x + 150 * s), r.uniform(hy + hr * 0.9, yb)
        c.set_source_rgb(0.96, 0.95, 0.9); c.arc(fx, fy, 5.5 * s, 0, 7); c.fill()
        c.set_source_rgb(0.9, 0.72, 0.35); c.arc(fx, fy, 2.2 * s, 0, 7); c.fill()
    c.restore()
    graphite(c, body, seed + 1, dark=0.5, side=(1, 0.5))
    # apron (lower half, with ruffle and a side pocket)
    apron = smooth([(x - 70 * s, yb - 175 * s), (x + 70 * s, yb - 175 * s), (x + 86 * s, yb - 40 * s), (x, yb - 32 * s), (x - 86 * s, yb - 40 * s)], 6)
    shape(c, apron, (0.97, 0.92, 0.82), 4, seed + 2)
    for k in range(8):
        line(c, ell(x - 80 * s + k * 23 * s, yb - 38 * s, 11 * s, 9 * s, 10, 0, math.pi), 2, seed + 3 + k)
    shape(c, smooth([(x + 28 * s, yb - 140 * s), (x + 62 * s, yb - 140 * s), (x + 64 * s, yb - 105 * s), (x + 30 * s, yb - 105 * s)], 3), (0.88, 0.55, 0.5), 3, seed + 12)
    line(c, [(x - 70 * s, yb - 175 * s), (x - 60 * s, hy + hr * 1.05)], 2.5, seed + 13)  # apron strings
    line(c, [(x + 70 * s, yb - 175 * s), (x + 60 * s, hy + hr * 1.05)], 2.5, seed + 14)
    # pearls
    for k in range(11):
        a = math.pi * (0.15 + 0.7 * k / 10)
        shape(c, ell(hx + hr * 0.55 * math.cos(a), hy + hr * 0.98 + hr * 0.22 * math.sin(a), 6.5 * s, 6.5 * s, 10), (0.98, 0.97, 0.93), 1.6, seed + 20 + k, amp=0.2)
    # bun + hair back
    curls(c, hx + 6 * s, hy - hr * 1.08, hr * 0.34, hr * 0.28, seed + 30, n=8, a0=0, a1=2 * math.pi, size=0.4)
    # jowly head
    head = smooth([(hx - hr * 0.95, hy - hr * 0.15), (hx - hr * 0.72, hy - hr * 0.85), (hx, hy - hr * 1.0), (hx + hr * 0.75, hy - hr * 0.82),
                   (hx + hr * 0.98, hy - hr * 0.1), (hx + hr * 0.94, hy + hr * 0.5), (hx + hr * 0.5, hy + hr * 0.92),
                   (hx - hr * 0.48, hy + hr * 0.94), (hx - hr * 0.96, hy + hr * 0.48)], 6)
    for side in (-1, 1):
        shape(c, ell(hx + side * hr * 0.97, hy + hr * 0.12, hr * 0.11, hr * 0.17, 16), SK, 3.5, seed + 31 + side)
    shape(c, head, SK, 6 * s ** 0.5, seed + 32)
    graphite(c, head, seed + 33, dark=0.4, side=(1, 0.8), dense=0.8)
    curls(c, hx, hy - hr * 0.5, hr * 1.02, hr * 0.62, seed + 34, n=15, size=0.24)
    # face
    ey = hy - hr * 0.02
    look = {"sly": (0.6, 0.1), "stern": (0, 0.25), "laugh": (0, 0)}[expr]
    lid = {"sly": 0.52, "stern": 0.38, "laugh": 0.78}[expr]
    for side, sz in ((-1, 1.0), (1, 1.07)):
        ex = hx + side * hr * 0.37
        eye(c, ex, ey, hr * 0.2 * sz, look, lid, 0.15 * side * (1 if expr == "stern" else -1), skin=SK, seed=seed + 50 + side, lw=3.5)
        line(c, ell(ex, ey, hr * 0.31 * sz, hr * 0.29 * sz, 28), 3.4, seed + 55 + side, (0.35, 0.28, 0.24))
        c.save(); c.set_source_rgba(1, 1, 1, 0.35)
        line(c, [(ex - hr * 0.12, ey - hr * 0.2), (ex - hr * 0.02, ey - hr * 0.26)], 2.5, seed + 57 + side, (1, 1, 1))
        c.restore()
    line(c, [(hx - hr * 0.06, ey - hr * 0.02), (hx + hr * 0.06, ey - hr * 0.02)], 3, seed + 58, (0.35, 0.28, 0.24))
    bt = {"sly": (0.05, -0.3), "stern": (0.4, -0.4), "laugh": (-0.2, 0.2)}[expr]
    brow(c, hx - hr * 0.38, ey - hr * 0.42, hr * 0.36, bt[0], 5.5 * s, seed + 60, (0.55, 0.55, 0.55))
    brow(c, hx + hr * 0.4, ey - hr * 0.46, hr * 0.36, bt[1], 5.5 * s, seed + 61, (0.55, 0.55, 0.55))
    shape(c, ell(hx + hr * 0.04, hy + hr * 0.24, hr * 0.13, hr * 0.11, 20), (0.92, 0.72, 0.62), 3, seed + 62)
    c.set_source_rgba(0.88, 0.45, 0.45, 0.35); c.arc(hx - hr * 0.6, hy + hr * 0.34, hr * 0.16, 0, 7); c.fill(); c.arc(hx + hr * 0.62, hy + hr * 0.32, hr * 0.16, 0, 7); c.fill()
    for side in (-1, 1):
        line(c, smooth([(hx + side * hr * 0.3, hy + hr * 0.34), (hx + side * hr * 0.42, hy + hr * 0.52), (hx + side * hr * 0.36, hy + hr * 0.7)], 5, False), 2.2, seed + 63 + side, (0.45, 0.33, 0.28))
        line(c, [(hx + side * hr * 0.62, ey - hr * 0.05), (hx + side * hr * 0.72, ey - hr * 0.1)], 1.6, seed + 66 + side, (0.45, 0.33, 0.28))
    mk = {"sly": "smirk", "stern": "talk", "laugh": "grin"}[expr]
    mouth(c, hx + hr * 0.02, hy + hr * 0.58, hr * 0.4, mk, seed + 68, lw=3.6)
    # arms in front (short sleeves + noodle forearms)
    sy = hy + hr * 1.25
    for side in (-1, 1):
        shape(c, ell(x + side * 112 * s, sy + 10 * s, 34 * s, 30 * s, 20), (0.55, 0.62, 0.8), 4, seed + 70 + side)
    if expr == "sly":
        noodle_arm(c, x + 128 * s, sy + 26 * s, x + 150 * s, sy + 170 * s, 30 * s, seed + 73, lw=4, fingers=4)
        noodle_arm(c, x - 128 * s, sy + 26 * s, hx - hr * 0.55, hy + hr * 0.62, -60 * s, seed + 74, lw=4, fingers=4)
    elif expr == "stern":
        noodle_arm(c, x + 128 * s, sy + 26 * s, x + 30 * s, sy + 120 * s, 40 * s, seed + 73, lw=4, fingers=4)
        noodle_arm(c, x - 128 * s, sy + 26 * s, x - 30 * s, sy + 130 * s, -40 * s, seed + 74, lw=4, fingers=4)
    else:
        noodle_arm(c, x + 128 * s, sy + 26 * s, x + 175 * s, sy - 60 * s, 30 * s, seed + 73, lw=4, fingers=4, splay=1.3)
        noodle_arm(c, x - 128 * s, sy + 26 * s, x - 100 * s, sy + 160 * s, -30 * s, seed + 74, lw=4, fingers=4)
    c.restore()


def neto(c, x, yb, s, expr, seed):
    """The neto (~8): big head, backward red cap, spiky hair, freckles, gap tooth, striped tee, sneakers."""
    hr = 105 * s
    lean = {"shout": -0.05, "sad": 0.1, "sly": -0.08}[expr]
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    hx, hy = x, yb - 520 * s + hr
    # legs + sneakers
    for side in (-1, 1):
        lx = x + side * 34 * s
        line(c, [(lx, yb - 150 * s), (lx + side * 4 * s, yb - 22 * s)], 9 * s, seed + side, (0.93, 0.8, 0.68))
        line(c, [(lx, yb - 150 * s), (lx + side * 4 * s, yb - 22 * s)], 2.6, seed + side + 2)
        shape(c, smooth([(lx - 30 * s, yb), (lx - 28 * s, yb - 26 * s), (lx + 10 * s, yb - 30 * s), (lx + 38 * s, yb - 14 * s), (lx + 36 * s, yb)], 5), (0.97, 0.96, 0.94), 3.5, seed + 4 + side)
    shorts = smooth([(x - 70 * s, yb - 150 * s), (x - 74 * s, yb - 220 * s), (x + 74 * s, yb - 220 * s), (x + 70 * s, yb - 150 * s)], 3)
    shape(c, shorts, (0.33, 0.45, 0.66), 4, seed + 8)
    tee = smooth([(x - 78 * s, yb - 210 * s), (x - 86 * s, yb - 330 * s), (x - 40 * s, hy + hr * 0.95), (x + 40 * s, hy + hr * 0.95),
                  (x + 86 * s, yb - 330 * s), (x + 78 * s, yb - 210 * s)], 5)
    shape(c, tee, (0.82, 0.36, 0.32), 4.5, seed + 9)
    c.save(); path(c, tee); c.clip()
    for k in range(7):
        c.set_source_rgb(0.95, 0.92, 0.85); c.rectangle(x - 120 * s, hy + hr + k * 30 * s, 240 * s, 13 * s); c.fill()
    c.restore(); line(c, tee, 4.5, seed + 9, closed=True)
    graphite(c, tee, seed + 10, dark=0.45, side=(1, 0.5))
    # arms
    if expr == "shout":
        noodle_arm(c, x - 80 * s, yb - 320 * s, x - 150 * s, hy - hr * 0.6, -30 * s, seed + 11, lw=3.6, fingers=4, splay=1.4)
        noodle_arm(c, x + 80 * s, yb - 320 * s, x + 150 * s, hy - hr * 0.7, 30 * s, seed + 12, lw=3.6, fingers=4, splay=1.4)
    elif expr == "sad":
        noodle_arm(c, x - 80 * s, yb - 320 * s, x - 70 * s, yb - 200 * s, -20 * s, seed + 11, lw=3.6, fingers=4)
        noodle_arm(c, x + 80 * s, yb - 320 * s, x + 74 * s, yb - 196 * s, 20 * s, seed + 12, lw=3.6, fingers=4)
    else:
        noodle_arm(c, x - 80 * s, yb - 320 * s, x - 40 * s, yb - 260 * s, -30 * s, seed + 11, lw=3.6, fingers=4)
        noodle_arm(c, x + 80 * s, yb - 320 * s, x + 40 * s, hy + hr * 0.55, 40 * s, seed + 12, lw=3.6, fingers=4)
    # head (slightly oval, chin)
    head = smooth([(hx - hr, hy - hr * 0.1), (hx - hr * 0.75, hy - hr * 0.85), (hx, hy - hr), (hx + hr * 0.8, hy - hr * 0.8), (hx + hr * 1.0, hy - hr * 0.05),
                   (hx + hr * 0.75, hy + hr * 0.7), (hx + hr * 0.1, hy + hr), (hx - hr * 0.7, hy + hr * 0.72)], 6)
    for side in (-1, 1):
        shape(c, ell(hx + side * hr * 0.98, hy + hr * 0.05, hr * 0.17, hr * 0.24, 18), SK, 4, seed + 13 + side)
    shape(c, head, SK, 5.5 * s ** 0.5, seed + 15)
    graphite(c, head, seed + 16, dark=0.35, side=(1, 0.8), dense=0.7)
    # spiky hair + backward cap
    shape(c, shaggy(hx - 10 * s, hy - hr * 0.62, hr * 0.92, hr * 0.42, seed + 17, spikes=12, jag=0.35, a0=math.pi * 0.95, a1=math.pi * 2.05), (0.32, 0.22, 0.16), 4, seed + 18)
    cap = smooth([(hx - hr * 0.85, hy - hr * 0.55), (hx - hr * 0.6, hy - hr * 1.05), (hx + hr * 0.3, hy - hr * 1.12), (hx + hr * 0.82, hy - hr * 0.7), (hx + hr * 0.7, hy - hr * 0.52)], 6)
    shape(c, cap, (0.8, 0.27, 0.25), 4.5, seed + 19)
    graphite(c, cap, seed + 20, dark=0.5, side=(1, 0.6), dense=0.8)
    shape(c, smooth([(hx - hr * 0.85, hy - hr * 0.6), (hx - hr * 1.35, hy - hr * 0.5), (hx - hr * 1.3, hy - hr * 0.36), (hx - hr * 0.8, hy - hr * 0.45)], 4), (0.7, 0.22, 0.2), 4, seed + 21)
    # face
    ey = hy - hr * 0.05
    if expr == "shout":
        eye(c, hx - hr * 0.36, ey - hr * 0.08, hr * 0.26, (0, 0), 0.0, skin=SK, seed=seed + 30, lw=3.8, pupil=0.2)
        eye(c, hx + hr * 0.38, ey - hr * 0.1, hr * 0.28, (0, 0), 0.0, skin=SK, seed=seed + 31, lw=3.8, pupil=0.2)
        brow(c, hx - hr * 0.38, ey - hr * 0.48, hr * 0.42, 0.35, 7 * s, seed + 32, (0.32, 0.22, 0.16))
        brow(c, hx + hr * 0.4, ey - hr * 0.5, hr * 0.42, -0.35, 7 * s, seed + 33, (0.32, 0.22, 0.16))
        mouth(c, hx + hr * 0.02, hy + hr * 0.32, hr * 0.62, "scream", seed + 34, lw=4, open_=0.75)
    elif expr == "sad":
        eye(c, hx - hr * 0.34, ey, hr * 0.24, (-0.2, 0.5), 0.42, 0.25, skin=SK, seed=seed + 30, lw=3.8)
        eye(c, hx + hr * 0.36, ey, hr * 0.25, (-0.2, 0.5), 0.42, -0.25, skin=SK, seed=seed + 31, lw=3.8)
        brow(c, hx - hr * 0.36, ey - hr * 0.42, hr * 0.38, -0.45, 6 * s, seed + 32, (0.32, 0.22, 0.16))
        brow(c, hx + hr * 0.38, ey - hr * 0.42, hr * 0.38, 0.45, 6 * s, seed + 33, (0.32, 0.22, 0.16))
        mouth(c, hx, hy + hr * 0.52, hr * 0.42, "sad", seed + 34, lw=3.8)
        for side in (-1, 1):  # tears welling
            shape(c, ell(hx + side * hr * 0.36, ey + hr * 0.3, hr * 0.06, hr * 0.09, 12), (0.6, 0.78, 0.95), 2, seed + 36 + side)
    else:
        eye(c, hx - hr * 0.34, ey, hr * 0.24, (0.6, 0.0), 0.5, 0.15, skin=SK, seed=seed + 30, lw=3.8)
        eye(c, hx + hr * 0.38, ey - hr * 0.02, hr * 0.27, (0.6, 0.0), 0.42, -0.1, skin=SK, seed=seed + 31, lw=3.8)
        brow(c, hx - hr * 0.36, ey - hr * 0.42, hr * 0.4, 0.15, 6 * s, seed + 32, (0.32, 0.22, 0.16))
        brow(c, hx + hr * 0.4, ey - hr * 0.55, hr * 0.42, -0.3, 6 * s, seed + 33, (0.32, 0.22, 0.16))
        mouth(c, hx + hr * 0.05, hy + hr * 0.5, hr * 0.48, "smirk", seed + 34, lw=3.8)
    shape(c, ell(hx + hr * 0.06, hy + hr * 0.18, hr * 0.09, hr * 0.07, 14), (0.9, 0.7, 0.6), 2.4, seed + 38)
    r = random.Random(seed)
    for side in (-1, 1):  # freckles
        for _ in range(5):
            c.set_source_rgba(0.55, 0.35, 0.25, 0.7); c.arc(hx + side * hr * r.uniform(0.45, 0.7), hy + hr * r.uniform(0.15, 0.35), 2.2 * s, 0, 7); c.fill()
    c.restore()


def ovo(c, x, yb, s, expr, seed):
    """The Ovo: nervous egg, bulging eyes over the top, tiny pupils, hands on the face when scared."""
    h, w = 210 * s, 150 * s
    lean = {"panic": 0, "whisper": -16, "happy": 10}[expr] * s
    body = smooth([(x, yb), (x - w * 0.5, yb - h * 0.25), (x - w * 0.46, yb - h * 0.68), (x - w * 0.18, yb - h * 0.97), (x + w * 0.16, yb - h * 0.98),
                   (x + w * 0.45, yb - h * 0.7), (x + w * 0.52, yb - h * 0.26)], 6)
    body = bend_pts(body, x, yb - h, yb, lean)
    shape(c, body, (0.97, 0.95, 0.9), 5.5 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.35, side=(1, 0.7))
    fx, fy = x + lean * 0.8, yb - h * 0.78
    if expr == "panic":
        eye(c, fx - 30 * s, fy - 6 * s, 32 * s, (0, 0), 0.0, skin=(0.97, 0.95, 0.9), seed=seed + 2, pupil=0.13)
        eye(c, fx + 32 * s, fy - 10 * s, 36 * s, (0, 0), 0.0, skin=(0.97, 0.95, 0.9), seed=seed + 3, pupil=0.13)
        brow(c, fx - 30 * s, fy - 52 * s, 34 * s, -0.5, 6 * s, seed + 4); brow(c, fx + 32 * s, fy - 60 * s, 36 * s, 0.5, 6 * s, seed + 5)
        mouth(c, fx, fy + 52 * s, 40 * s, "scream", seed + 6, open_=0.6)
        noodle_arm(c, x - w * 0.45, yb - h * 0.4, fx - 48 * s, fy + 48 * s, -30 * s, seed + 7)
        noodle_arm(c, x + w * 0.46, yb - h * 0.4, fx + 50 * s, fy + 44 * s, 30 * s, seed + 8)
        for k in range(2):  # sweat
            shape(c, [(fx + 70 * s + k * 18 * s, fy - 40 * s + k * 30 * s), (fx + 78 * s + k * 18 * s, fy - 20 * s + k * 30 * s), (fx + 70 * s + k * 18 * s, fy - 12 * s + k * 30 * s), (fx + 62 * s + k * 18 * s, fy - 20 * s + k * 30 * s)], (0.62, 0.8, 0.95), 2, seed + 9 + k)
    elif expr == "whisper":
        eye(c, fx - 28 * s, fy, 28 * s, (-0.7, 0), 0.38, 0.1, skin=(0.97, 0.95, 0.9), seed=seed + 2)
        eye(c, fx + 26 * s, fy - 2 * s, 29 * s, (-0.7, 0), 0.4, -0.1, skin=(0.97, 0.95, 0.9), seed=seed + 3)
        brow(c, fx - 28 * s, fy - 42 * s, 32 * s, -0.3, 5 * s, seed + 4); brow(c, fx + 26 * s, fy - 44 * s, 32 * s, 0.3, 5 * s, seed + 5)
        mouth(c, fx - 6 * s, fy + 50 * s, 26 * s, "talk", seed + 6)
        noodle_arm(c, x + w * 0.4, yb - h * 0.45, fx + 14 * s, fy + 46 * s, 20 * s, seed + 7)
        noodle_arm(c, x - w * 0.46, yb - h * 0.4, x - w * 0.7, yb - h * 0.15, -20 * s, seed + 8)
    else:
        eye(c, fx - 28 * s, fy, 28 * s, (0.1, -0.2), 0.62, -0.05, skin=(0.97, 0.95, 0.9), seed=seed + 2)
        eye(c, fx + 28 * s, fy - 2 * s, 29 * s, (0.1, -0.2), 0.62, 0.05, skin=(0.97, 0.95, 0.9), seed=seed + 3)
        brow(c, fx - 28 * s, fy - 44 * s, 32 * s, 0.25, 5 * s, seed + 4); brow(c, fx + 28 * s, fy - 46 * s, 32 * s, -0.25, 5 * s, seed + 5)
        mouth(c, fx, fy + 46 * s, 44 * s, "grin", seed + 6)
        noodle_arm(c, x - w * 0.45, yb - h * 0.45, x - w * 0.8, yb - h * 0.95, -30 * s, seed + 7, splay=1.3)
        noodle_arm(c, x + w * 0.46, yb - h * 0.45, x + w * 0.8, yb - h * 0.98, 30 * s, seed + 8, splay=1.3)


def pote(c, x, yb, s, expr, seed):
    """The Pote de sorvete (it's beans): tub, lid like a hat pulled down over the eyes, sneaky."""
    h, w = 200 * s, 230 * s
    lean = {"sneaky": -12, "proud": 8, "busted": 0}[expr] * s
    body = smooth([(x - w * 0.42, yb), (x - w * 0.5, yb - h * 0.85), (x + w * 0.5, yb - h * 0.85), (x + w * 0.42, yb)], 3)
    body = bend_pts(body, x, yb - h, yb, lean)
    shape(c, body, (0.96, 0.93, 0.86), 5.5 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.45, side=(1, 0.6))
    line(c, [(x - w * 0.36 + lean * 0.3, yb - h * 0.25), (x + w * 0.36 + lean * 0.3, yb - h * 0.25)], 2, seed + 2, (0.6, 0.5, 0.45))
    fx, fy = x + lean * 0.7, yb - h * 0.6
    lid_tilt = {"sneaky": 0.12, "proud": -0.05, "busted": -0.25}[expr]
    if expr == "sneaky":
        eye(c, fx - 34 * s, fy, 30 * s, (-0.8, 0.1), 0.48, 0.15, skin=(0.96, 0.93, 0.86), seed=seed + 3)
        eye(c, fx + 32 * s, fy - 2 * s, 31 * s, (-0.8, 0.1), 0.5, -0.12, skin=(0.96, 0.93, 0.86), seed=seed + 4)
        mouth(c, fx - 8 * s, fy + 50 * s, 50 * s, "smirk", seed + 5)
        noodle_arm(c, x - w * 0.46, yb - h * 0.45, x - w * 0.75, yb - h * 0.2, -20 * s, seed + 6)
        noodle_arm(c, x + w * 0.46, yb - h * 0.45, fx + 10 * s, fy + 52 * s, 30 * s, seed + 7)
    elif expr == "proud":
        eye(c, fx - 34 * s, fy, 30 * s, (0, -0.4), 0.55, -0.1, skin=(0.96, 0.93, 0.86), seed=seed + 3)
        eye(c, fx + 34 * s, fy, 30 * s, (0, -0.4), 0.55, 0.1, skin=(0.96, 0.93, 0.86), seed=seed + 4)
        mouth(c, fx, fy + 52 * s, 58 * s, "grin", seed + 5)
        noodle_arm(c, x - w * 0.46, yb - h * 0.45, x - w * 0.35, yb - h * 0.25, -40 * s, seed + 6)
        noodle_arm(c, x + w * 0.46, yb - h * 0.45, x + w * 0.35, yb - h * 0.25, 40 * s, seed + 7)
    else:
        eye(c, fx - 36 * s, fy - 6 * s, 34 * s, (0, 0), 0.0, skin=(0.96, 0.93, 0.86), seed=seed + 3, pupil=0.15)
        eye(c, fx + 36 * s, fy - 8 * s, 36 * s, (0, 0), 0.0, skin=(0.96, 0.93, 0.86), seed=seed + 4, pupil=0.15)
        mouth(c, fx, fy + 50 * s, 48 * s, "sad", seed + 5)
        noodle_arm(c, x - w * 0.46, yb - h * 0.45, x - w * 0.8, yb - h * 1.0, -30 * s, seed + 6, splay=1.4)
        noodle_arm(c, x + w * 0.46, yb - h * 0.45, x + w * 0.8, yb - h * 1.02, 30 * s, seed + 7, splay=1.4)
    # the lid, pulled over the eyes like a hat
    lx, ly = x + lean, yb - h * 0.83
    lid = smooth([(lx - w * 0.58, ly + 18 * s + lid_tilt * w * 0.5), (lx - w * 0.56, ly - 22 * s + lid_tilt * w * 0.5),
                  (lx + w * 0.56, ly - 22 * s - lid_tilt * w * 0.5), (lx + w * 0.58, ly + 18 * s - lid_tilt * w * 0.5)], 3)
    shape(c, lid, (0.82, 0.38, 0.36), 5, seed + 9)
    graphite(c, lid, seed + 10, dark=0.5, side=(1, 0.8))
    if expr == "busted":
        for k in range(3):
            shape(c, [(fx + 80 * s, fy - 50 * s + k * 26 * s), (fx + 90 * s, fy - 30 * s + k * 26 * s), (fx + 80 * s, fy - 22 * s + k * 26 * s), (fx + 70 * s, fy - 30 * s + k * 26 * s)], (0.62, 0.8, 0.95), 2, seed + 11 + k)


def face(c, fx, fy, s, mood, skin, seed, er=28):
    """Shared v2 face kit for the fridge cast: eyes + brows + mouth for one mood."""
    if mood in ("sarcastic", "smug"):
        eye(c, fx - er, fy, er, (0.5, 0.1), 0.58, 0.12, skin=skin, seed=seed)
        eye(c, fx + er * 1.05, fy - 3 * s, er * 1.05, (0.5, 0.1), 0.5, -0.12, skin=skin, seed=seed + 1)
        brow(c, fx - er, fy - er * 1.35, er * 1.2, 0.15, 6 * s, seed + 2); brow(c, fx + er * 1.05, fy - er * 1.75, er * 1.2, -0.35, 6 * s, seed + 3)
        mouth(c, fx + 6 * s, fy + er * 1.6, er * 1.5, "smirk", seed + 4)
    elif mood in ("nervous", "scared"):
        eye(c, fx - er, fy - 4 * s, er * 1.1, (-0.6, 0.2), 0.0, skin=skin, seed=seed, pupil=0.16)
        eye(c, fx + er * 1.1, fy - 6 * s, er * 1.18, (-0.6, 0.2), 0.0, skin=skin, seed=seed + 1, pupil=0.16)
        brow(c, fx - er, fy - er * 1.6, er * 1.1, -0.45, 6 * s, seed + 2); brow(c, fx + er * 1.1, fy - er * 1.7, er * 1.1, 0.45, 6 * s, seed + 3)
        if mood == "scared":
            mouth(c, fx, fy + er * 1.6, er * 1.3, "scream", seed + 4, open_=0.55)
        elif TALK is not None and TALK > 0.12:  # speaking while nervous: the mouth must move (owner, 16/12/2026)
            mouth(c, fx, fy + er * 1.6, er * 1.2, "talk", seed + 4)
        else:
            k = er * 1.1
            line(c, [(fx - k, fy + er * 1.7), (fx - k / 2, fy + er * 1.45), (fx, fy + er * 1.7), (fx + k / 2, fy + er * 1.45), (fx + k, fy + er * 1.7)], 4.5, seed + 4)
        for k in range(2):
            shape(c, [(fx + er * 2.3, fy - er * 1.4 + k * er), (fx + er * 2.6, fy - er * 0.7 + k * er), (fx + er * 2.3, fy - er * 0.45 + k * er), (fx + er * 2.0, fy - er * 0.7 + k * er)], (0.62, 0.8, 0.95), 2, seed + 5 + k)
    elif mood in ("excited", "happy"):
        eye(c, fx - er, fy, er, (0.1, -0.3), 0.08, skin=skin, seed=seed, pupil=0.3)
        eye(c, fx + er, fy - 2 * s, er * 1.05, (0.1, -0.3), 0.08, skin=skin, seed=seed + 1, pupil=0.3)
        brow(c, fx - er, fy - er * 1.6, er * 1.1, 0.3, 6 * s, seed + 2); brow(c, fx + er, fy - er * 1.7, er * 1.1, -0.3, 6 * s, seed + 3)
        mouth(c, fx, fy + er * 1.5, er * 1.8, "grin", seed + 4)
    elif mood == "shout":
        eye(c, fx - er, fy - 6 * s, er * 1.15, (0, 0), 0.0, skin=skin, seed=seed, pupil=0.12)
        eye(c, fx + er * 1.15, fy - 8 * s, er * 1.25, (0, 0), 0.0, skin=skin, seed=seed + 1, pupil=0.12)
        brow(c, fx - er, fy - er * 1.75, er * 1.2, -0.55, 7 * s, seed + 2); brow(c, fx + er * 1.15, fy - er * 1.9, er * 1.2, 0.55, 7 * s, seed + 3)
        mouth(c, fx, fy + er * 1.7, er * 1.6, "scream", seed + 4, open_=1.0)
    elif mood == "dramatic":
        eye(c, fx - er, fy, er, (0, -0.8), 0.45, -0.15, skin=skin, seed=seed)
        eye(c, fx + er, fy - 2 * s, er, (0, -0.8), 0.45, 0.15, skin=skin, seed=seed + 1)
        brow(c, fx - er, fy - er * 1.4, er * 1.1, -0.35, 6 * s, seed + 2); brow(c, fx + er, fy - er * 1.4, er * 1.1, 0.35, 6 * s, seed + 3)
        mouth(c, fx, fy + er * 1.6, er * 1.2, "talk", seed + 4)
        for k in range(2):  # tears of emotion
            shape(c, D_tear(fx + (k * 2 - 1) * er * 1.2, fy + er * 1.1, s), (0.62, 0.8, 0.95), 2, seed + 5 + k)
    else:  # sad / whisper fallback
        eye(c, fx - er, fy, er, (-0.6, 0.3), 0.45, 0.2, skin=skin, seed=seed)
        eye(c, fx + er, fy, er, (-0.6, 0.3), 0.45, -0.2, skin=skin, seed=seed + 1)
        mouth(c, fx, fy + er * 1.6, er * 1.2, "sad", seed + 4)


def D_tear(x, y, s):
    return smooth([(x, y), (x + 8 * s, y + 18 * s), (x, y + 26 * s), (x - 8 * s, y + 18 * s)], 4)


def limao(c, x, yb, s, expr, seed):
    """The Limão: lime, the cynic of the fridge. Pointy ends, pore texture, a leaf like a hair tuft, lazy lids."""
    h, w = 190 * s, 170 * s
    lean = {"sarcastic": -10, "nervous": 6, "scared": 0}[expr] * s
    body = smooth([(x, yb), (x - w * 0.42, yb - h * 0.12), (x - w * 0.56, yb - h * 0.48), (x - w * 0.42, yb - h * 0.84), (x - w * 0.08, yb - h * 0.98),
                   (x + w * 0.08, yb - h * 1.08), (x + w * 0.2, yb - h * 0.97), (x + w * 0.5, yb - h * 0.8), (x + w * 0.56, yb - h * 0.42), (x + w * 0.4, yb - h * 0.1)], 6)
    body = bend_pts(body, x, yb - h, yb, lean)
    col = (0.55, 0.78, 0.3)
    shape(c, body, col, 5.5 * s ** 0.5, seed)
    r = random.Random(seed)
    for _ in range(26):  # pores
        px, py = x + r.uniform(-0.4, 0.4) * w, yb - r.uniform(0.1, 0.9) * h
        c.set_source_rgba(0.3, 0.45, 0.15, 0.35); c.arc(px, py, 1.6 * s + 1, 0, 7); c.fill()
    graphite(c, body, seed + 1, dark=0.5, side=(1, 0.6))
    tx, ty = x + w * 0.1 + lean, yb - h * 1.06
    leaf = smooth([(tx, ty), (tx + 30 * s, ty - 34 * s), (tx + 70 * s, ty - 40 * s), (tx + 40 * s, ty - 8 * s)], 5)
    shape(c, leaf, (0.36, 0.6, 0.25), 3.5, seed + 2)
    line(c, [(tx, ty), (tx + 55 * s, ty - 32 * s)], 2, seed + 3)
    fx, fy = x + lean * 0.7, yb - h * 0.58
    face(c, fx, fy, s, expr, col, seed + 10, er=27 * s)
    if expr == "sarcastic":  # arms crossed
        noodle_arm(c, x - w * 0.5, yb - h * 0.3, x + w * 0.2, yb - h * 0.12, 10 * s, seed + 20, fingers=0)
        noodle_arm(c, x + w * 0.5, yb - h * 0.3, x - w * 0.18, yb - h * 0.16, -10 * s, seed + 21, fingers=0)
    elif expr == "nervous":
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, fx - 10 * s, fy + 62 * s, -30 * s, seed + 20)
        noodle_arm(c, x + w * 0.52, yb - h * 0.4, fx + 18 * s, fy + 64 * s, 30 * s, seed + 21)
    else:
        noodle_arm(c, x - w * 0.5, yb - h * 0.45, x - w * 0.85, yb - h * 1.0, -25 * s, seed + 20, splay=1.4)
        noodle_arm(c, x + w * 0.52, yb - h * 0.45, x + w * 0.85, yb - h * 1.0, 25 * s, seed + 21, splay=1.4)


def tomate(c, x, yb, s, expr, seed):
    """The Tomate: party-lover, squat and lumpy, star-shaped green crown, freckles, always bouncing."""
    h, w = 175 * s, 215 * s
    sq = {"excited": -0.08, "shout": -0.04, "scared": 0.06}[expr]
    w2, h2 = w * (1 - sq), h * (1 + sq)
    pts = []
    for k in range(40):
        a = 2 * math.pi * k / 40
        bump = 1 + 0.05 * math.cos(5 * a)
        pts.append((x + w2 * 0.5 * bump * math.cos(a), yb - h2 * 0.5 - h2 * 0.5 * bump * math.sin(a)))
    col = (0.86, 0.26, 0.2)
    shape(c, pts, col, 5.5 * s ** 0.5, seed)
    graphite(c, pts, seed + 1, dark=0.55, side=(1, 0.7))
    c.set_source_rgba(1, 1, 1, 0.5); c.arc(x - w2 * 0.25, yb - h2 * 0.8, 12 * s, 0, 7); c.fill()
    cx, cy = x, yb - h2 * 0.98
    star = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = (46 if k % 2 == 0 else 14) * s
        star.append((cx + rr * math.cos(a) * 1.3, cy + rr * math.sin(a) * 0.45 + 6 * s))
    shape(c, star, (0.35, 0.6, 0.25), 3, seed + 2)
    line(c, [(cx, cy), (cx + 6 * s, cy - 26 * s)], 4, seed + 3)
    fx, fy = x, yb - h2 * 0.55
    face(c, fx, fy, s, expr, col, seed + 10, er=27 * s)
    for k in range(3):
        for side in (-1, 1):
            c.set_source_rgba(0.55, 0.12, 0.1, 0.6); c.arc(fx + side * (62 + k * 9) * s, fy + (26 + (k % 2) * 8) * s, 2.4 * s + 0.8, 0, 7); c.fill()
    if expr == "excited":
        noodle_arm(c, x - w2 * 0.48, yb - h2 * 0.5, x - w2 * 0.85, yb - h2 * 1.15, -25 * s, seed + 20, splay=1.4)
        noodle_arm(c, x + w2 * 0.48, yb - h2 * 0.5, x + w2 * 0.85, yb - h2 * 1.15, 25 * s, seed + 21, splay=1.4)
    elif expr == "shout":
        noodle_arm(c, x - w2 * 0.48, yb - h2 * 0.5, fx - 70 * s, fy + 40 * s, -20 * s, seed + 20)
        noodle_arm(c, x + w2 * 0.48, yb - h2 * 0.5, x + w2 * 0.9, yb - h2 * 0.9, 25 * s, seed + 21)
    else:
        noodle_arm(c, x - w2 * 0.48, yb - h2 * 0.5, fx - 40 * s, fy + 50 * s, -25 * s, seed + 20)
        noodle_arm(c, x + w2 * 0.48, yb - h2 * 0.5, fx + 40 * s, fy + 50 * s, 25 * s, seed + 21)


def garrafa(c, x, yb, s, expr, seed):
    """The Garrafa (grape juice saved for Christmas): tall, dark glass, red bow, a diva; theatrical gestures."""
    h, w = 330 * s, 110 * s
    lean = {"dramatic": -8, "proud": 10, "scared": 0}[expr] * s
    body = smooth([(x - w * 0.5, yb), (x - w * 0.52, yb - h * 0.55), (x - w * 0.22, yb - h * 0.72), (x - w * 0.17, yb - h * 0.95),
                   (x + w * 0.17, yb - h * 0.95), (x + w * 0.22, yb - h * 0.72), (x + w * 0.52, yb - h * 0.55), (x + w * 0.5, yb)], 5)
    body = bend_pts(body, x, yb - h, yb, lean)
    col = (0.38, 0.17, 0.36)
    shape(c, body, col, 5.5 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.6, side=(1, 0.5))
    line(c, [(x - w * 0.36, yb - h * 0.08), (x - w * 0.38, yb - h * 0.5)], 4, seed + 2, (1, 1, 1), 0.4)
    capx = x + lean
    shape(c, [(capx - w * 0.2, yb - h * 0.95), (capx + w * 0.2, yb - h * 0.95), (capx + w * 0.2, yb - h * 1.02), (capx - w * 0.2, yb - h * 1.02)], (0.85, 0.72, 0.35), 3, seed + 3)
    lab = [(x - w * 0.47, yb - h * 0.05), (x + w * 0.47, yb - h * 0.05), (x + w * 0.49, yb - h * 0.24), (x - w * 0.49, yb - h * 0.24)]
    shape(c, lab, (0.95, 0.9, 0.78), 3, seed + 4)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30 * s)
    e = c.text_extents("UVA"); c.move_to(x - e[4] / 2, yb - h * 0.11); c.set_source_rgb(0.45, 0.15, 0.35); c.show_text("UVA")
    bx, by = x + lean * 0.6, yb - h * 0.75
    for side in (-1, 1):
        shape(c, smooth([(bx, by), (bx + side * 34 * s, by - 20 * s), (bx + side * 38 * s, by + 14 * s)], 4), (0.85, 0.2, 0.22), 3, seed + 5 + side)
    shape(c, ell(bx, by, 9 * s, 9 * s, 12), (0.85, 0.2, 0.22), 3, seed + 8)
    fx, fy = x + lean * 0.5, yb - h * 0.5
    face(c, fx, fy - 4 * s, s * 0.85, {"proud": "smug"}.get(expr, expr), col, seed + 10, er=24 * s)
    if expr == "dramatic":  # back of the hand on the forehead
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, fx - 8 * s, fy - 52 * s, -40 * s, seed + 20)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 1.1, yb - h * 0.55, 30 * s, seed + 21, splay=1.3)
    elif expr == "proud":
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, x - w * 0.6, yb - h * 0.2, -30 * s, seed + 20, fingers=0)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 0.62, yb - h * 0.2, 30 * s, seed + 21, fingers=0)
    else:
        noodle_arm(c, x - w * 0.5, yb - h * 0.4, x - w * 1.0, yb - h * 0.75, -25 * s, seed + 20, splay=1.4)
        noodle_arm(c, x + w * 0.5, yb - h * 0.4, x + w * 1.0, yb - h * 0.75, 25 * s, seed + 21, splay=1.4)


def lata(c, x, yb, s, expr, seed):
    """The Lata (round blue cookie tin that has held the vó's sewing kit for 20 years): squat, tired, melodramatic.
    The lid is her hat: it pops up when she shouts or is happy. No brand, only drawn swirls."""
    h, w = 200 * s, 260 * s
    lean = {"sad": -6, "happy": 8, "shout": 0, "dramatic": -10}.get(expr, 0) * s
    col = (0.24, 0.4, 0.7)
    body = smooth([(x - w * 0.5, yb - h * 0.08), (x - w * 0.52, yb - h * 0.85), (x + w * 0.52, yb - h * 0.85), (x + w * 0.5, yb - h * 0.08),
                   (x, yb)], 3)
    body = bend_pts(body, x, yb - h, yb, lean)
    shape(c, body, col, 5.5 * s ** 0.5, seed)
    graphite(c, body, seed + 1, dark=0.5, side=(1, 0.6))
    # white swirl band near the bottom (generic, no brand)
    for k in range(7):
        bx = x - w * 0.39 + k * w * 0.13 + lean * 0.2
        line(c, ell(bx, yb - h * 0.15, 11 * s, 7 * s, 16, 0.3, 5.8), 2.4, seed + 3 + k, (0.95, 0.95, 1.0), 0.3)
    # the lid: pops up on shout/happy, tilted when dramatic
    lift = {"shout": 44, "happy": 26, "scared": 18}.get(expr, 0) * s
    tilt = {"dramatic": 0.16, "sad": -0.06, "shout": -0.12}.get(expr, 0.0)
    lx, ly = x + lean, yb - h * 0.85 - lift
    lid = smooth([(lx - w * 0.57, ly + 14 * s + tilt * w * 0.5), (lx - w * 0.55, ly - 16 * s + tilt * w * 0.5),
                  (lx + w * 0.55, ly - 16 * s - tilt * w * 0.5), (lx + w * 0.57, ly + 14 * s - tilt * w * 0.5)], 3)
    shape(c, lid, (0.17, 0.3, 0.58), 5, seed + 12)
    graphite(c, lid, seed + 13, dark=0.5, side=(1, 0.8))
    if lift > 0:  # what peeks out under the lid: a thread spool and a button (sewing kit) or cookies when happy
        if expr == "happy":
            for k in range(3):
                shape(c, ell(x - 50 * s + k * 50 * s, yb - h * 0.86 - 6 * s, 22 * s, 10 * s, 18), (0.86, 0.66, 0.38), 2.5, seed + 15 + k)
        else:
            shape(c, [(x - 60 * s, yb - h * 0.86), (x - 60 * s, yb - h * 0.86 - 26 * s), (x - 30 * s, yb - h * 0.86 - 26 * s),
                      (x - 30 * s, yb - h * 0.86)], (0.85, 0.3, 0.3), 2.5, seed + 15)
            shape(c, ell(x + 40 * s, yb - h * 0.86 - 8 * s, 14 * s, 8 * s, 14), (0.95, 0.85, 0.4), 2.5, seed + 16)
    fx, fy = x + lean * 0.6, yb - h * 0.66
    face(c, fx, fy, s, expr, col, seed + 20, er=24 * s)
    if expr == "dramatic":  # back of the hand on the forehead
        noodle_arm(c, x - w * 0.5, yb - h * 0.45, fx - 20 * s, fy - 46 * s, -40 * s, seed + 30)
        noodle_arm(c, x + w * 0.5, yb - h * 0.45, x + w * 0.85, yb - h * 0.7, 30 * s, seed + 31, splay=1.3)
    elif expr in ("shout", "scared", "happy"):
        noodle_arm(c, x - w * 0.5, yb - h * 0.45, x - w * 0.8, yb - h * 1.15, -30 * s, seed + 30, splay=1.4)
        noodle_arm(c, x + w * 0.5, yb - h * 0.45, x + w * 0.8, yb - h * 1.15, 30 * s, seed + 31, splay=1.4)
    elif expr == "nervous":
        noodle_arm(c, x - w * 0.5, yb - h * 0.45, fx - 16 * s, fy + 58 * s, -30 * s, seed + 30)
        noodle_arm(c, x + w * 0.5, yb - h * 0.45, fx + 22 * s, fy + 58 * s, 30 * s, seed + 31)
    else:  # sad / sarcastic: arms hanging
        noodle_arm(c, x - w * 0.5, yb - h * 0.45, x - w * 0.66, yb - h * 0.08, -20 * s, seed + 30)
        noodle_arm(c, x + w * 0.5, yb - h * 0.45, x + w * 0.66, yb - h * 0.08, 20 * s, seed + 31)


# ---------------------------------------------------------------- sheet
def paper(c, W, H):
    c.set_source_rgb(*PAPER); c.paint()
    r = random.Random(9)
    for _ in range(int(W * H / 30)):
        g = r.uniform(0.8, 0.9)
        c.set_source_rgba(g, g * 0.97, g * 0.92, 0.35); c.rectangle(r.uniform(0, W), r.uniform(0, H), 1.5, 1.5); c.fill()


def floor_shadow(c, x, yb, w):
    c.save(); c.translate(x, yb + 4); c.scale(1, 0.2)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, w)
    g.add_color_stop_rgba(0, 0.3, 0.24, 0.2, 0.35); g.add_color_stop_rgba(1, 0.3, 0.24, 0.2, 0)
    c.set_source(g); c.arc(0, 0, w, 0, 7); c.fill(); c.restore()


def label(c, txt, x, y, size=26, color=INK):
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(txt); c.move_to(x - e[4] / 2 - e[0], y); c.set_source_rgb(*color); c.show_text(txt)


def sheet(out):
    rows = [("CONTROLE", controle, ["smug", "scream", "love"], ["se achando", "desesperado", "apaixonado"], 1.0, 0),
            ("VÓ", vo, ["sly", "stern", "laugh"], ["sabida", "brava", "rindo"], 0.76, 0),
            ("NETO", neto, ["shout", "sad", "sly"], ["gritando", "decepcionado", "aprontando"], 0.85, 0),
            ("OVO", ovo, ["panic", "whisper", "happy"], ["pânico", "cochichando", "feliz"], 1.7, 0),
            ("POTE (É FEIJÃO)", pote, ["sneaky", "proud", "busted"], ["disfarçando", "orgulhoso", "pego no flagra"], 1.12, 0)]
    CW, CH = 420, 560
    W, H = CW * 3 + 80, CH * len(rows) + 140
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    paper(c, W, H)
    label(c, "GELADEIRA DA VÓ — DESIGN DE PERSONAGENS v2", W / 2, 70, 40)
    for i, (name, fn, exprs, names, sc, _) in enumerate(rows):
        y0 = 110 + i * CH
        label(c, name, W / 2, y0 + 30, 34, (0.55, 0.13, 0.12))
        for j, (ex, nm) in enumerate(zip(exprs, names)):
            x = 40 + j * CW + CW / 2
            yb = y0 + CH - 70
            floor_shadow(c, x, yb, 120 * sc)
            fn(c, x, yb, sc, ex, seed=100 * i + 10 * j)
            label(c, nm, x, y0 + CH - 20, 24, (0.2, 0.3, 0.55))
    s.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "design_v2.png")

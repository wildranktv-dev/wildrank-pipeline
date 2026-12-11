"""The vó's house for sketch2d (style A): living-room set, props (sofa with plastic cover, TV, rug), the people (vó,
neto) and more objects (controle remoto, almofada, pilha). Owner, 11/12/2026: people can appear on screen, new
characters are welcome, better drawing (pencil shading, thick/thin ink)."""
import math
import random

import cairocffi as cairo

import sketch2d as S
from sketch2d import INK, ink, stroke, hatch, ell, rrect, bezier_pts, jitter_path

SKIN = (0.96, 0.8, 0.68)
FILL = {
    "controle": {"body": (0.3, 0.3, 0.33), "face": (0.88, 0.88, 0.86)},
    "almofada": {"body": (0.93, 0.66, 0.66)},
    "pilha": {"body": (0.22, 0.22, 0.24), "top": (0.9, 0.6, 0.25), "face": (0.95, 0.93, 0.88)},
}
SIZE = {"controle": (110, 300), "almofada": (260, 200), "pilha": (72, 175), "neto": (230, 600), "vo": (260, 640)}
HUMANS = {"neto", "vo"}


def is_mine(name):
    return name in SIZE


# ------------------------------------------------------------------ faces
def dead_face(c, cx, cy, sc, seed):
    for side in (-1, 1):
        ex = cx + side * 33 * sc
        stroke(c, [(ex - 16 * sc, cy - 16 * sc), (ex + 16 * sc, cy + 16 * sc)], 5 * sc ** 0.6, seed + side)
        stroke(c, [(ex - 16 * sc, cy + 16 * sc), (ex + 16 * sc, cy - 16 * sc)], 5 * sc ** 0.6, seed + side + 3)
    stroke(c, [(cx - 20 * sc, cy + 55 * sc), (cx + 20 * sc, cy + 55 * sc)], 4 * sc ** 0.6, seed + 9)


def any_face(c, cx, cy, sc, st, seed, skin):
    if st.get("mood") == "dead":
        dead_face(c, cx, cy, sc, seed)
    else:
        S.face(c, cx, cy, sc, st, seed, skin)


def human_face(c, cx, cy, r, st, seed, old=False):
    """Cartoon human face inside a head of radius r."""
    mood = st.get("mood", "")
    lw = max(2.0, r * 0.035)
    er = r * 0.17 * st.get("eyes_big", 1.0)
    for side in (-1, 1):
        ex, ey = cx + side * r * 0.36, cy - r * 0.05
        ink(c, ell(ex, ey, er, er * 1.15, 26), (1, 0.99, 0.96), lw, seed + side, amp=0.5)
        lx, ly = st.get("look", (0, 0))
        c.set_source_rgb(*INK); c.arc(ex + lx * er * 0.42, ey + ly * er * 0.35, er * 0.4, 0, 7); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(ex + lx * er * 0.42 + er * 0.12, ey + ly * er * 0.35 - er * 0.15, er * 0.11, 0, 7); c.fill()
        stroke(c, ell(ex, ey, er * 1.02, er * 1.17, 16, math.pi * 1.08, math.pi * 1.92), lw * 1.7, seed + 4, amp=0.3)
        lid = max(st.get("blink", 0), {"sarcastic": 0.45, "sad": 0.25, "mischievously": 0.35}.get(mood, 0))
        if lid > 0.02:
            c.save(); c.arc(ex, ey, er * 1.2, 0, 7); c.clip()
            c.rectangle(ex - er * 1.3, ey - er * 1.3, er * 2.6, er * 2.6 * lid); c.set_source_rgb(*SKIN); c.fill(); c.restore()
            yl = ey - er * 1.3 + er * 2.6 * lid
            stroke(c, [(ex - er * 1.1, yl), (ex + er * 1.1, yl)], lw, seed + 5, amp=0.4)
        if old:  # round glasses
            ink(c, ell(ex, ey, er * 1.7, er * 1.6, 28), None, lw * 0.9, seed + 20 + side, amp=0.4)
        tilt = {"sad": 0.5 * side, "angry": -0.5 * side, "shouts": -0.3 * side, "curious": 0.3 * side,
                "sarcastic": 0.3 * side, "mischievously": -0.25 * side, "disappointed": 0.5 * side}.get(mood, 0)
        bl, by = er * 1.15, ey - er * (2.3 if old else 1.8)
        stroke(c, [(ex - bl, by + tilt * bl * side), (ex + bl, by - tilt * bl * side)], lw * (1.6 if old else 2.4), seed + 7,
               (0.85, 0.85, 0.85) if old else INK, 0.4)
    # nose
    stroke(c, bezier_pts((cx - r * 0.03, cy + r * 0.08), (cx + r * 0.1, cy + r * 0.22), (cx - r * 0.06, cy + r * 0.26), 8), lw, seed + 8)
    c.set_source_rgba(0.95, 0.5, 0.5, 0.35)
    c.arc(cx - r * 0.55, cy + r * 0.25, r * 0.13, 0, 7); c.fill(); c.arc(cx + r * 0.55, cy + r * 0.25, r * 0.13, 0, 7); c.fill()
    mx, my = cx, cy + r * 0.45
    m = st.get("mouth", 0)
    if m > 0.08 or mood in ("shouts", "gasps"):
        oh = max(m * (1.3 if st.get("loud") else 1), 0.5 if mood in ("shouts", "gasps") else 0) * r * 0.32
        ow = r * 0.17 + oh * 0.3
        ink(c, ell(mx, my, ow, oh * 0.5 + 2, 24), (0.45, 0.12, 0.12), lw, seed + 9, amp=0.4)
    elif mood in ("sad", "disappointed"):
        stroke(c, bezier_pts((mx - r * 0.18, my + r * 0.06), (mx, my - r * 0.1), (mx + r * 0.18, my + r * 0.06), 8), lw, seed + 11)
    elif mood in ("sarcastic", "mischievously"):
        stroke(c, bezier_pts((mx - r * 0.2, my), (mx + r * 0.02, my + r * 0.1), (mx + r * 0.22, my - r * 0.08), 8), lw, seed + 11)
    else:
        stroke(c, bezier_pts((mx - r * 0.2, my - r * 0.03), (mx, my + r * 0.12), (mx + r * 0.2, my - r * 0.03), 8), lw, seed + 11)
    if old:  # smile lines
        for side in (-1, 1):
            stroke(c, [(cx + side * r * 0.32, cy + r * 0.3), (cx + side * r * 0.38, cy + r * 0.5)], lw * 0.7, seed + 30 + side, (0.6, 0.45, 0.4))
    if mood in ("sad", "disappointed") and st.get("crying"):
        S.tears(c, cx, cy - r * 0.05, r / 130, st["t"], seed + 40)


# ------------------------------------------------------------------ people
def human_arm(c, sx, sy, ex, ey, sc, seed, sleeve, bend=20):
    lw = max(2.4, 3.6 * sc ** 0.6)
    pts = bezier_pts((sx, sy), ((sx + ex) / 2 + bend * sc, (sy + ey) / 2), (ex, ey), 12)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    jitter_path(c, pts, 0.4, seed, False); c.set_source_rgb(*INK); c.set_line_width(36 * sc + 2 * lw); c.stroke()
    jitter_path(c, pts, 0.4, seed, False); c.set_source_rgb(*sleeve); c.set_line_width(36 * sc); c.stroke()
    ink(c, ell(ex, ey, 22 * sc, 22 * sc, 18), SKIN, lw, seed + 1, amp=0.5)


def draw_human(c, name, x, yb, sc, st, seed):
    w, h = SIZE[name]
    w2, h2 = w * sc, h * sc * (1 - st.get("squash", 0))
    yb -= st.get("hop", 0)
    top = yb - h2
    t = st["t"]
    lw = max(2.4, 3.6 * sc ** 0.6)
    old = name == "vo"
    r = (118 if old else 112) * sc
    hx, hy = x, top + r
    c.save(); c.translate(x, yb); c.rotate(st.get("tilt", 0)); c.translate(-x, -yb)
    # body
    shirt = (0.86, 0.4, 0.35) if not old else (0.55, 0.62, 0.85)
    if old:
        body = [(x - w2 * 0.32, top + 2 * r), (x + w2 * 0.32, top + 2 * r), (x + w2 * 0.5, yb - 40 * sc), (x - w2 * 0.5, yb - 40 * sc)]
    else:
        body = rrect(x - w2 * 0.33, top + 1.85 * r, w2 * 0.66, h2 * 0.36, 30 * sc)
    ink(c, body, shirt, lw, seed)
    c.save(); jitter_path(c, body, 0.2, seed); c.clip()
    if not old:  # stripes
        for k in range(8):
            c.set_source_rgba(0.96, 0.93, 0.86, 0.95); c.rectangle(x - w2, top + 1.95 * r + k * 34 * sc, 2 * w2, 14 * sc); c.fill()
    else:  # flowered dress
        rr = random.Random(seed)
        for _ in range(26):
            fx, fy = rr.uniform(x - w2 * 0.5, x + w2 * 0.5), rr.uniform(top + 2 * r, yb)
            c.set_source_rgb(0.97, 0.95, 0.9); c.arc(fx, fy, 6 * sc, 0, 7); c.fill()
            c.set_source_rgb(0.9, 0.75, 0.35); c.arc(fx, fy, 2.5 * sc, 0, 7); c.fill()
    c.restore()
    ink(c, body, None, lw, seed)
    hatch(c, body, x + w2 * 0.15, x + w2 * 0.6, top + 2 * r, yb, 9 * sc ** 0.7, seed + 2, 0.22)
    if old:  # apron + pearl necklace
        apron = rrect(x - w2 * 0.22, top + 2.4 * r, w2 * 0.44, h2 * 0.38, 18 * sc)
        ink(c, apron, (0.97, 0.92, 0.82), lw * 0.8, seed + 3)
        ay0 = top + 2.4 * r + h2 * 0.38
        for k in range(7):  # ruffled hem
            ink(c, ell(x - w2 * 0.19 + k * w2 * 0.063, ay0, w2 * 0.035, 10 * sc, 12, 0, math.pi), None, lw * 0.6, seed + 80 + k, closed=False, amp=0.3)
        ink(c, rrect(x - w2 * 0.11, top + 2.4 * r + h2 * 0.17, w2 * 0.22, h2 * 0.1, 8 * sc), (0.9, 0.55, 0.5), lw * 0.7, seed + 90)  # pocket
        for k in range(3):
            stroke(c, [(x - w2 * 0.2 + k * w2 * 0.2, top + 2.4 * r + 8 * sc), (x - w2 * 0.2 + k * w2 * 0.2, top + 2.4 * r + 18 * sc)], lw * 0.4, seed + 95 + k, (0.85, 0.5, 0.45))
        for k in range(9):
            a = math.pi * (0.15 + 0.7 * k / 8)
            c.set_source_rgb(0.98, 0.97, 0.94); c.arc(hx + r * 0.62 * math.cos(a), hy + r * 0.95 + r * 0.35 * math.sin(a), 6 * sc, 0, 7); c.fill()
    else:  # shorts + legs + sneakers
        sh = rrect(x - w2 * 0.31, top + 1.85 * r + h2 * 0.34, w2 * 0.62, h2 * 0.14, 12 * sc)
        ink(c, sh, (0.3, 0.42, 0.65), lw, seed + 4)
        for side in (-1, 1):
            lx = x + side * w2 * 0.15
            ly0 = top + 1.85 * r + h2 * 0.47
            stroke(c, [(lx, ly0), (lx, yb - 30 * sc)], 30 * sc, seed + 5 + side, SKIN, 0.3)
            ink(c, rrect(lx - 34 * sc + side * 8 * sc, yb - 40 * sc, 68 * sc, 40 * sc, 16 * sc), (0.95, 0.95, 0.95), lw, seed + 7 + side)
    # arms
    ap = st.get("arms", "down")
    sy = top + 2.15 * r
    for side in (-1, 1):
        sx = x + side * w2 * 0.33
        if ap == "up":
            ex, ey = sx + side * 70 * sc, sy - 180 * sc + 10 * sc * math.sin(t * 10 + side)
        elif ap == "hold" and side == 1:
            ex, ey = sx + 60 * sc, sy - 120 * sc
        elif ap == "wave" and side == 1:
            ex, ey = sx + 80 * sc, sy - 140 * sc + 20 * sc * math.sin(t * 12)
        elif ap == "hips":
            ex, ey = sx + side * 40 * sc, sy + 90 * sc
        else:
            ex, ey = sx + side * 30 * sc, sy + 170 * sc
        human_arm(c, sx, sy, ex, ey, sc, seed + 40 + side, shirt, 20 * side)
    # head
    if old:  # hair bun behind head
        ink(c, ell(hx, hy - r * 1.12, r * 0.36, r * 0.3, 24), (0.86, 0.86, 0.85), lw, seed + 50)
        for k in range(3):
            stroke(c, ell(hx, hy - r * 1.12, r * (0.12 + 0.08 * k), r * (0.1 + 0.07 * k), 16, 0.3, 4.5), lw * 0.5, seed + 51 + k, (0.6, 0.6, 0.6))
    head = ell(hx, hy, r, r * 1.02, 48)
    ink(c, head, SKIN, lw, seed + 51)
    hatch(c, head, hx + r * 0.35, hx + r * 1.1, hy - r, hy + r, 9 * sc ** 0.7, seed + 52, 0.18)
    for side in (-1, 1):  # ears
        ink(c, ell(hx + side * r * 0.97, hy + r * 0.08, r * (0.1 if old else 0.15), r * (0.16 if old else 0.22), 16), SKIN, lw, seed + 53 + side)
    if old:  # curly grey hair (little curls around the top of the head) + bun
        for k in range(13):
            a = math.pi * (1.02 + 0.96 * k / 12)
            rr = r * (0.98 + 0.06 * math.sin(k * 2.3))
            ink(c, ell(hx + rr * math.cos(a), hy - r * 0.12 + rr * 0.92 * math.sin(a), r * 0.24, r * 0.2, 16), (0.88, 0.88, 0.87), lw * 0.8, seed + 56 + k, amp=0.4)
        for k in range(7):
            a = math.pi * (1.2 + 0.6 * k / 6)
            ink(c, ell(hx + r * 0.6 * math.cos(a), hy - r * 0.35 + r * 0.6 * math.sin(a), r * 0.22, r * 0.18, 16), (0.9, 0.9, 0.89), lw * 0.7, seed + 70 + k, amp=0.4)
    else:  # messy hair + backward cap
        ink(c, ell(hx, hy - r * 0.55, r * 0.98, r * 0.5, 40, math.pi, 2 * math.pi), (0.35, 0.22, 0.15), lw, seed + 55)
        ink(c, ell(hx + r * 0.05, hy - r * 0.78, r * 0.85, r * 0.42, 36, math.pi, 2 * math.pi), (0.86, 0.3, 0.28), lw, seed + 57)
        ink(c, rrect(hx - r * 1.15, hy - r * 0.86, r * 0.5, r * 0.16, r * 0.06), (0.86, 0.3, 0.28), lw, seed + 58)
        for k in range(5):
            stroke(c, [(hx - r * 0.5 + k * r * 0.22, hy - r * 0.42), (hx - r * 0.42 + k * r * 0.22, hy - r * 0.2)], lw * 0.8, seed + 60 + k, (0.35, 0.22, 0.15))
    human_face(c, hx, hy + r * 0.05, r, st, seed + 70, old=old)
    c.restore()
    return top, w2, h2


# ------------------------------------------------------------------ objects
def draw_obj(c, name, x, yb, sc, st, seed):
    if name in HUMANS:
        return draw_human(c, name, x, yb, sc, st, seed)
    w, h = SIZE[name]
    sq = st.get("squash", 0.0)
    w2, h2 = w * sc * (1 + sq), h * sc * (1 - sq)
    yb -= st.get("hop", 0)
    top = yb - h2
    lw = max(2.2, 3.4 * sc ** 0.6)
    F = FILL[name]
    t = st["t"]
    c.save(); c.translate(x, yb); c.rotate(st.get("tilt", 0)); c.translate(-x, -yb)
    ap = st.get("arms", "down")
    ay = top + h2 * 0.55
    if name != "almofada":
        for side in (-1, 1):
            sx = x + side * w2 * 0.47
            if ap == "up":
                ex, ey = sx + side * 38 * sc, ay - 90 * sc + 7 * sc * math.sin(t * 11 + side)
            elif ap == "mouth" and side == 1:
                ex, ey = x + 12 * sc, top + h2 * 0.5
            elif ap == "hips":
                ex, ey = sx + side * 22 * sc, ay + 26 * sc
            else:
                ex, ey = sx + side * 28 * sc, ay + 50 * sc
            S.arm(c, sx, ay, ex, ey, sc, seed + 20 + side, 22 * side if ap != "up" else -18, F.get("face", F["body"])[:3])
    if name == "controle":
        body = rrect(x - w2 / 2, top, w2, h2, 30 * sc)
        ink(c, body, F["body"], lw, seed)
        ink(c, rrect(x - w2 * 0.38, top + h2 * 0.1, w2 * 0.76, h2 * 0.36, 16 * sc), F["face"], lw * 0.8, seed + 1)
        cols = [(0.85, 0.3, 0.3), (0.3, 0.7, 0.4), (0.9, 0.8, 0.3), (0.35, 0.5, 0.85)]
        for k in range(9):  # buttons
            bx, by = x - w2 * 0.25 + (k % 3) * w2 * 0.25, top + h2 * 0.58 + (k // 3) * h2 * 0.11
            ink(c, ell(bx, by, 9 * sc, 7 * sc, 12), cols[k % 4] if k < 4 else (0.75, 0.75, 0.75), lw * 0.5, seed + 2 + k, amp=0.3)
        # plastic wrap + tape
        c.set_source_rgba(0.8, 0.9, 1, 0.25); jitter_path(c, rrect(x - w2 / 2 - 8 * sc, top - 8 * sc, w2 + 16 * sc, h2 + 16 * sc, 34 * sc), 0.8, seed + 12); c.fill()
        for k in range(4):
            stroke(c, [(x - w2 * 0.4 + k * w2 * 0.25, top + 20 * sc), (x - w2 * 0.3 + k * w2 * 0.25, top + 60 * sc)], 2, seed + 13 + k, (1, 1, 1), 0.3)
        for yy in (0.48, 0.9):
            ink(c, [(x - w2 / 2 - 12 * sc, top + h2 * yy), (x + w2 / 2 + 12 * sc, top + h2 * yy - 6 * sc),
                    (x + w2 / 2 + 12 * sc, top + h2 * yy + 16 * sc), (x - w2 / 2 - 12 * sc, top + h2 * yy + 22 * sc)], (0.93, 0.88, 0.62, 0.85), lw * 0.5, seed + 20)
        fcx, fcy, fsc = x, top + h2 * 0.25, sc * 0.5
        any_face(c, fcx, fcy, fsc, st, seed + 3, F["face"])
        if st.get("mood") != "dead":  # boss moustache
            for side in (-1, 1):
                ink(c, ell(fcx + side * 19 * fsc, fcy + 33 * fsc, 20 * fsc, 8 * fsc, 18, rot=side * -0.25), (0.25, 0.2, 0.18), lw * 0.6, seed + 30 + side)
    elif name == "almofada":
        body = [(x - w2 / 2 + 10 * sc * math.sin(k), top + h2 * k / 12) for k in range(13)] + \
               [(x + w2 / 2 + 10 * sc * math.sin(k + 1), top + h2 * (12 - k) / 12) for k in range(13)]
        body = rrect(x - w2 / 2, top, w2, h2, 60 * sc)
        ink(c, body, F["body"], lw, seed)
        for k in range(7):  # crochet circles
            a = k * 2 * math.pi / 7
            ink(c, ell(x + w2 * 0.26 * math.cos(a), top + h2 * 0.55 + h2 * 0.26 * math.sin(a), 13 * sc, 13 * sc, 14), None, lw * 0.45, seed + 3 + k, amp=0.3)
        hatch(c, body, x + w2 * 0.2, x + w2 / 2 + 4, top, yb, 9 * sc ** 0.7, seed + 2)
        for corner in (-1, 1):  # tassels
            stroke(c, [(x + corner * w2 / 2, top + 10 * sc), (x + corner * (w2 / 2 + 26 * sc), top - 14 * sc)], lw, seed + 12 + corner)
        fcx, fcy, fsc = x, top + h2 * 0.42, sc * 0.75
        any_face(c, fcx, fcy, fsc, st, seed + 4, F["body"])
    elif name == "pilha":
        body = rrect(x - w2 / 2, top + 16 * sc, w2, h2 - 16 * sc, 14 * sc)
        ink(c, body, F["body"], lw, seed)
        ink(c, rrect(x - w2 / 2, top + 16 * sc, w2, h2 * 0.32, 14 * sc), F["top"], lw, seed + 1)
        ink(c, rrect(x - w2 * 0.2, top, w2 * 0.4, 20 * sc, 5 * sc), (0.75, 0.75, 0.75), lw * 0.8, seed + 2)
        S.htext(c, "+", x, top + h2 * 0.27, 34 * sc, INK)
        fcx, fcy, fsc = x, top + h2 * 0.58, sc * 0.52
        ink(c, ell(fcx, fcy + 10 * fsc, 62 * fsc, 70 * fsc, 24), F["face"], lw * 0.6, seed + 5)
        any_face(c, fcx, fcy, fsc, st, seed + 3, F["face"])
    if st.get("mood") in ("sad", "disappointed"):
        S.tears(c, fcx, fcy, fsc, t, seed + 50)
    c.restore()
    return top, w2, h2


# ------------------------------------------------------------------ set + props
def bg_sala(paper, angle, seed):
    W, H, M = S.W, S.H, S.M
    s, edge = S.bg_shelf(paper, angle, seed, "table")
    c = cairo.Context(s)
    c.translate(M, M)
    # cover the azulejo wall with wallpaper stripes + a picture frame
    hz = {"low": 1080, "front": 900, "high": 330, "tilt": 900}[angle]
    top_wall = min(hz, edge)
    c.set_source_rgba(0.96, 0.92, 0.84, 1); c.rectangle(-M, -M, W + 2 * M, top_wall + M); c.fill()
    for x in range(-M, W + M, 46):
        stroke(c, [(x, -M), (x, top_wall)], 2.2, seed + x, (0.82, 0.7, 0.55), 0.5)
    if angle != "high":
        ink(c, rrect(90, 140, 170, 210, 8), (0.9, 0.84, 0.7), 5, seed + 1)
        ink(c, rrect(112, 162, 126, 166, 4), (0.97, 0.95, 0.9), 3, seed + 2)
        ink(c, ell(175, 230, 30, 34), (0.96, 0.8, 0.68), 2, seed + 3)  # a portrait doodle (grandpa)
        stroke(c, bezier_pts((150, 300), (175, 270), (200, 300), 8), 2, seed + 4)
    return s, edge


def prop_sofa(c, edge, seed):
    W = S.W
    back = rrect(-40, edge - 620, W + 80, 420, 60)
    ink(c, back, (0.62, 0.45, 0.38), 5, seed)
    seat = rrect(-60, edge - 260, W + 120, 230, 40)
    ink(c, seat, (0.68, 0.5, 0.42), 5, seed + 1)
    hatch(c, back, W * 0.6, W + 60, edge - 640, edge, 12, seed + 2, 0.18)
    # plastic cover shine
    for k in range(7):
        x = 40 + k * 110
        stroke(c, [(x, edge - 580), (x + 40, edge - 470)], 3, seed + 3 + k, (1, 1, 1), 0.4)
    # crochet doily on the back
    ink(c, ell(W / 2, edge - 560, 150, 46, 30), (0.98, 0.97, 0.93), 3, seed + 12)
    for k in range(10):
        a = k * 2 * math.pi / 10
        ink(c, ell(W / 2 + 120 * math.cos(a), edge - 560 + 36 * math.sin(a), 12, 8, 10), None, 2, seed + 13 + k, amp=0.3)


def prop_tv(c, edge, t, seed):
    tv = rrect(30, edge - 900, 250, 200, 20)
    ink(c, tv, (0.5, 0.42, 0.35), 5, seed)
    scr = rrect(52, edge - 880, 206, 160, 26)
    ink(c, scr, (0.7, 0.85, 0.9), 4, seed + 1)
    g = 0.5 + 0.5 * math.sin(t * 7)
    c.save(); jitter_path(c, scr, 0.2, seed + 1); c.clip()
    c.set_source_rgba(1, 0.9, 0.6, 0.25 + 0.2 * g); c.paint()
    S.heart(c, 155, edge - 800, 40, (0.85, 0.3, 0.35), seed + 9)
    c.restore()
    for side in (-1, 1):
        stroke(c, [(155 + side * 20, edge - 900), (155 + side * 70, edge - 990)], 3, seed + 3 + side)


def prop_rug(c, edge, seed):
    ink(c, ell(S.W / 2, edge + 20, 380, 120, 50), (0.82, 0.55, 0.4, 0.8), 4, seed)
    ink(c, ell(S.W / 2, edge + 20, 300, 88, 50), None, 3, seed + 1)
    ink(c, ell(S.W / 2, edge + 20, 210, 60, 50), (0.9, 0.75, 0.45, 0.8), 3, seed + 2)

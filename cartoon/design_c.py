#!/usr/bin/env python3
"""Design proposals v3 (owner, 13/12/2026: "o menino ainda precisa melhorar um pouco o designer, reveja o vídeo do
canal que mandei e veja os traços"). Studied from the reference channel's frames:
- the kid's head is HUGE (more than half of the body), the body is a small simple shape with stick legs;
- the eyes are two big balls stuck to the SIDES of the head, often poking out of its outline, with heavy lids;
- expressions are extreme: a scream takes the whole lower face (teeth, tongue, uvula), crying is a wide wail
  with streams of tears, sweat drops fly off;
- thin clean ink line, flat muted colours, almost no shading; big hair mass (curly or shaggy).

    python cartoon/design_c.py out.png   -> sheet: neto v2 (current) vs neto v3, celular (new), vó v3
"""
import math
import random
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
from design_b import (INK, PAPER, SK, ell, line, shape, smooth, eye, mouth, noodle_arm, shaggy, label, paper,  # noqa: E402
                      curls)

LW = 3.2  # thinner, cleaner line than v2


def soft(c, pts, col, alpha=0.18):
    """Very light flat shadow on one side (the reference has almost no shading)."""
    c.save(); c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.clip()
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x1, y0, y1 = max(xs), min(ys), max(ys)
    w = x1 - min(xs)
    c.move_to(x1 - w * 0.28, y0); c.curve_to(x1 - w * 0.12, (y0 + y1) / 2, x1 - w * 0.12, (y0 + y1) / 2, x1 - w * 0.3, y1)
    c.line_to(x1 + 10, y1); c.line_to(x1 + 10, y0); c.close_path()
    c.set_source_rgba(*col, alpha); c.fill(); c.restore()


def tears(c, x, y, s, side, t=0.0, seed=0):
    """A waterfall of tears down the cheek plus drops flying outwards (wail)."""
    stream = [(x, y), (x + side * 6 * s, y + 40 * s), (x + side * 4 * s, y + 90 * s), (x + side * 10 * s, y + 140 * s)]
    shape(c, smooth(stream + [(x + side * 30 * s, y + 140 * s), (x + side * 22 * s, y + 90 * s), (x + side * 24 * s, y + 40 * s), (x + side * 16 * s, y)], 4),
          (0.55, 0.78, 0.97), 2, seed)
    for k in range(3):
        dx, dy = side * (40 + 22 * k) * s, (-10 + 18 * k) * s
        shape(c, ell(x + dx, y + dy, 7 * s, 9 * s, 12), (0.55, 0.78, 0.97), 1.6, seed + 1 + k)


def curly_mass(cx, cy, rx, ry, seed):
    """Cloud of round curls (hair) along the top half of an ellipse."""
    r = random.Random(seed)
    pts = []
    n = 11
    for k in range(n + 1):
        a0 = math.pi * (0.95 + 1.1 * k / n)
        a1 = math.pi * (0.95 + 1.1 * (k + 1) / n)
        bulge = 1.0 + r.uniform(0.12, 0.22)
        for j in range(6):
            a = a0 + (a1 - a0) * j / 5
            b = 1 + (bulge - 1) * math.sin(math.pi * j / 5)
            pts.append((cx + rx * b * math.cos(a), cy + ry * b * math.sin(a)))
    pts.append((cx + rx * 0.95, cy + ry * 0.55)); pts.append((cx - rx * 0.95, cy + ry * 0.55))
    return pts


def sweat(c, x, y, s, n=3, seed=0):
    r = random.Random(seed)
    for k in range(n):
        dx, dy = r.uniform(-30, 30) * s, r.uniform(-20, 20) * s
        shape(c, smooth([(x + dx, y + dy - 14 * s), (x + dx + 9 * s, y + dy + 6 * s), (x + dx, y + dy + 13 * s), (x + dx - 9 * s, y + dy + 6 * s)], 4),
              (0.62, 0.82, 0.97), 2, seed + k)


def neto3(c, x, yb, s, expr, seed):
    """The neto v3: giant round head, side eyes poking out, big shaggy brown hair, small body in a plain yellow tee,
    stick legs, big sneakers. Expressions: bored, shout, sad (wail), sly, happy."""
    hr = 150 * s
    hx, hy = x, yb - 300 * s - hr * 0.85
    lean = {"shout": -0.04, "sad": 0.05, "sly": -0.06, "happy": 0.0, "bored": 0.03}.get(expr, 0.0)
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    # legs + sneakers
    for side in (-1, 1):
        lx = x + side * 26 * s
        line(c, [(lx, yb - 120 * s), (lx + side * 6 * s, yb - 24 * s)], LW, seed + side)
        # shoe drawn for the right foot and mirrored for the left one (side=-1), so both point outward
        shape(c, smooth([(lx - side * 16 * s, yb), (lx - side * 16 * s, yb - 24 * s), (lx + side * 18 * s, yb - 30 * s),
                         (lx + side * 40 * s, yb - 14 * s), (lx + side * 40 * s, yb)], 5), (0.95, 0.95, 0.93), LW, seed + 3 + side)
        line(c, [(lx - side * 14 * s, yb - 5 * s), (lx + side * 38 * s, yb - 5 * s)], 2, seed + 5 + side, (0.82, 0.3, 0.28))
    # shorts + tee (small body)
    shape(c, smooth([(x - 52 * s, yb - 110 * s), (x - 56 * s, yb - 160 * s), (x + 56 * s, yb - 160 * s), (x + 52 * s, yb - 110 * s)], 3), (0.38, 0.5, 0.7), LW, seed + 8)
    tee = smooth([(x - 58 * s, yb - 150 * s), (x - 66 * s, yb - 250 * s), (x - 30 * s, yb - 300 * s), (x + 30 * s, yb - 300 * s),
                  (x + 66 * s, yb - 250 * s), (x + 58 * s, yb - 150 * s)], 5)
    shape(c, tee, (0.98, 0.8, 0.32), LW, seed + 9)
    soft(c, tee, (0.6, 0.4, 0.1))
    # arms (thin noodles) depend on the expression
    sh_l, sh_r = (x - 60 * s, yb - 270 * s), (x + 60 * s, yb - 270 * s)
    if expr == "shout":
        noodle_arm(c, *sh_l, x - 170 * s, hy - hr * 0.3, -40 * s, seed + 11, lw=LW, fingers=4, splay=1.5)
        noodle_arm(c, *sh_r, x + 170 * s, hy - hr * 0.4, 40 * s, seed + 12, lw=LW, fingers=4, splay=1.5)
    elif expr == "sad":
        noodle_arm(c, *sh_l, x - 60 * s, yb - 120 * s, -10 * s, seed + 11, lw=LW, fingers=4)
        noodle_arm(c, *sh_r, x + 60 * s, yb - 120 * s, 10 * s, seed + 12, lw=LW, fingers=4)
    elif expr == "sly":
        noodle_arm(c, *sh_l, x - 30 * s, yb - 200 * s, -30 * s, seed + 11, lw=LW, fingers=4)
        noodle_arm(c, *sh_r, x + 10 * s, yb - 210 * s, 30 * s, seed + 12, lw=LW, fingers=4)  # rubbing hands
    elif expr == "happy":
        noodle_arm(c, *sh_l, x - 150 * s, yb - 360 * s, -30 * s, seed + 11, lw=LW, fingers=4, splay=1.3)
        noodle_arm(c, *sh_r, x + 150 * s, yb - 360 * s, 30 * s, seed + 12, lw=LW, fingers=4, splay=1.3)
    else:  # bored: arms dangling
        noodle_arm(c, *sh_l, x - 74 * s, yb - 150 * s, -8 * s, seed + 11, lw=LW, fingers=4)
        noodle_arm(c, *sh_r, x + 74 * s, yb - 150 * s, 8 * s, seed + 12, lw=LW, fingers=4)
    # head: big, slightly wider at the cheeks
    head = smooth([(hx - hr, hy + hr * 0.05), (hx - hr * 0.86, hy - hr * 0.62), (hx, hy - hr * 0.95), (hx + hr * 0.86, hy - hr * 0.62),
                   (hx + hr, hy + hr * 0.05), (hx + hr * 0.8, hy + hr * 0.7), (hx, hy + hr * 0.92), (hx - hr * 0.8, hy + hr * 0.7)], 6)
    for side in (-1, 1):  # ears
        shape(c, ell(hx + side * hr * 1.0, hy + hr * 0.15, hr * 0.13, hr * 0.18, 16), SK, LW, seed + 13 + side)
    shape(c, head, SK, LW + 0.6, seed + 15)
    soft(c, head, (0.75, 0.45, 0.35), 0.14)
    # hair: big shaggy mass on top
    hair = curly_mass(hx, hy - hr * 0.42, hr * 1.0, hr * 0.62, seed + 17)
    shape(c, hair, (0.42, 0.28, 0.18), LW, seed + 18)
    r_ = random.Random(seed)
    for k in range(7):  # curl marks
        a = math.pi * (1.08 + k * 0.12)
        cx_, cy_ = hx + hr * 0.62 * math.cos(a), hy - hr * 0.45 + hr * 0.42 * math.sin(a)
        line(c, ell(cx_, cy_, hr * 0.07, hr * 0.06, 10, 0.3, 4.6 + r_.uniform(-0.3, 0.3)), 2, seed + 19 + k, (0.25, 0.16, 0.1))
    # cheeks
    for side in (-1, 1):
        c.set_source_rgba(0.9, 0.45, 0.42, 0.35); c.arc(hx + side * hr * 0.55, hy + hr * 0.38, hr * 0.13, 0, 7); c.fill()
    # eyes on the sides of the head, poking out of the outline
    ey = hy + hr * 0.02
    ex = hr * 0.74
    er = hr * 0.34
    if expr == "shout":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, hx + side * ex * 1.08, ey - hr * 0.22, er * 1.05, (0, 0), 0.0, bag=False, skin=SK, seed=seed + sd, lw=LW, pupil=0.13)
        mouth(c, hx, hy + hr * 0.4, hr * 1.15, "scream", seed + 34, lw=LW, open_=0.95)
        sweat(c, hx + hr * 1.15, hy - hr * 0.5, s * 1.2, 3, seed + 40)
        sweat(c, hx - hr * 1.15, hy - hr * 0.45, s * 1.2, 2, seed + 43)
    elif expr == "sad":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, hx + side * ex, ey, er, (0, 0.4), 0.5, side * -0.3, bag=False, skin=SK, seed=seed + sd, lw=LW, pupil=0.2)
        mouth(c, hx, hy + hr * 0.5, hr * 0.7, "scream", seed + 34, lw=LW, open_=0.75)
        for side in (-1, 1):
            tears(c, hx + side * (ex + er * 0.5), ey + er * 0.4, s, side, 0, seed + 45 + side)
    elif expr == "sly":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, hx + side * ex, ey, er, (0.7, 0.1), 0.58, side * 0.12, bag=False, skin=SK, seed=seed + sd, lw=LW, pupil=0.22)
        mouth(c, hx + hr * 0.1, hy + hr * 0.5, hr * 0.6, "smirk", seed + 34, lw=LW)
    elif expr == "happy":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, hx + side * ex, ey - hr * 0.05, er, (0, -0.2), 0.1, bag=False, skin=SK, seed=seed + sd, lw=LW, pupil=0.3)
        mouth(c, hx, hy + hr * 0.45, hr * 1.0, "grin", seed + 34, lw=LW)
    else:  # bored: heavy lids, flat little mouth
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, hx + side * ex, ey, er, (0, 0.3), 0.62, 0.0, bag=True, skin=SK, seed=seed + sd, lw=LW, pupil=0.2)
        if B.TALK is not None and B.TALK > 0.12:  # speaking while bored: the mouth must move
            mouth(c, hx, hy + hr * 0.5, hr * 0.5, "talk", seed + 34, lw=LW)
        else:
            line(c, smooth([(hx - hr * 0.16, hy + hr * 0.55), (hx, hy + hr * 0.52), (hx + hr * 0.14, hy + hr * 0.56)], 4, False), LW, seed + 34)
    # nose: tiny dot-line
    line(c, smooth([(hx - hr * 0.04, hy + hr * 0.2), (hx + hr * 0.04, hy + hr * 0.26), (hx - hr * 0.02, hy + hr * 0.3)], 3, False), 2.2, seed + 38)
    c.restore()


def celular(c, x, yb, s, expr, seed):
    """New character for kids-today stories: the neto's phone. Cracked corner, sticker on the back, battery bar on
    the screen that IS its mood (full = hyper, 1% = dying). Expressions: hyper, dying, smug, panic (1%, screaming),
    off (screen gone dark)."""
    w, h = 170 * s, 320 * s
    lean = {"hyper": -0.05, "dying": 0.18, "smug": -0.08, "panic": -0.04, "off": 0.24}.get(expr, 0.0)
    c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
    top = yb - h
    body = smooth([(x - w / 2, yb - 20 * s), (x - w / 2, top + 20 * s), (x - w / 2 + 6 * s, top + 4 * s), (x - w / 2 + 24 * s, top),
                   (x + w / 2 - 24 * s, top), (x + w / 2 - 6 * s, top + 4 * s), (x + w / 2, top + 20 * s), (x + w / 2, yb - 20 * s),
                   (x + w / 2 - 6 * s, yb - 4 * s), (x + w / 2 - 24 * s, yb), (x - w / 2 + 24 * s, yb), (x - w / 2 + 6 * s, yb - 4 * s)], 2)
    shape(c, body, (0.25, 0.27, 0.32), LW + 0.6, seed)
    scr = [(x - w / 2 + 12 * s, top + 26 * s), (x + w / 2 - 12 * s, top + 26 * s), (x + w / 2 - 12 * s, yb - 26 * s), (x - w / 2 + 12 * s, yb - 26 * s)]
    col = {"hyper": (0.82, 0.93, 0.98), "dying": (0.55, 0.6, 0.66), "panic": (0.95, 0.72, 0.66), "off": (0.13, 0.14, 0.17), "smug": (0.86, 0.95, 0.88)}.get(expr, (0.82, 0.93, 0.98))
    shape(c, scr, col, 2.2, seed + 1)
    # crack in the corner
    cx0, cy0 = x + w / 2 - 22 * s, top + 40 * s
    for k, (dx, dy) in enumerate(((-40, 18), (-22, 44), (-8, 30))):
        line(c, [(cx0, cy0), (cx0 + dx * s * 0.6, cy0 + dy * s * 0.5), (cx0 + dx * s, cy0 + dy * s)], 1.6, seed + 2 + k)
    # battery bar
    level = {"hyper": 1.0, "dying": 0.04, "smug": 0.7, "panic": 0.04, "off": 0.0}.get(expr, 0.7)
    bx, by = x - 34 * s, top + 46 * s
    shape(c, [(bx, by), (bx + 68 * s, by), (bx + 68 * s, by + 22 * s), (bx, by + 22 * s)], (1, 1, 1), 2, seed + 6)
    c.set_source_rgb(*((0.3, 0.75, 0.35) if level > 0.2 else (0.85, 0.2, 0.2))); c.rectangle(bx + 3 * s, by + 3 * s, (62 * level + 2) * s, 16 * s); c.fill()
    fx, fy = x, top + h * 0.5
    er = 30 * s
    if expr == "hyper":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, fx + side * 38 * s, fy, er, (0, -0.2), 0.0, bag=False, seed=seed + sd, lw=LW, pupil=0.32)
        mouth(c, fx, fy + 62 * s, 70 * s, "grin", seed + 34, lw=LW)
        for k in range(4):  # notification dings
            a = -math.pi / 2 + (k - 1.5) * 0.5
            line(c, [(fx + 110 * s * math.cos(a), top - 10 * s + 40 * s * math.sin(a)), (fx + 140 * s * math.cos(a), top - 10 * s + 60 * s * math.sin(a))], 3, seed + 50 + k)
    elif expr == "panic":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, fx + side * 38 * s, fy, er * 1.15, (0, 0), 0.0, bag=False, seed=seed + sd, lw=LW, pupil=0.2)
        mouth(c, fx, fy + 62 * s, 48 * s, "scream", seed + 34, lw=LW)
    elif expr == "off":
        for side in (-1, 1):  # closed eyes, drawn in grey on the dark screen
            line(c, smooth([(fx + side * 38 * s - 24 * s, fy), (fx + side * 38 * s, fy + 12 * s), (fx + side * 38 * s + 24 * s, fy)], 4, False), 4, seed + 30 + side, (0.75, 0.77, 0.8))
        line(c, [(fx - 20 * s, fy + 62 * s), (fx + 20 * s, fy + 62 * s)], 4, seed + 34, (0.75, 0.77, 0.8))
    elif expr == "dying":
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, fx + side * 38 * s, fy, er, (0, 0.5), 0.72, side * -0.2, bag=True, skin=col, seed=seed + sd, lw=LW, pupil=0.2)
        mouth(c, fx, fy + 66 * s, 50 * s, "sad", seed + 34, lw=LW)
    if expr in ("dying", "panic"):
        c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26 * s)
        c.set_source_rgb(0.85, 0.2, 0.2); c.move_to(x - 18 * s, by + 46 * s); c.show_text("1%")
    elif expr not in ("hyper", "off"):
        for side, sd in ((-1, 30), (1, 31)):
            eye(c, fx + side * 38 * s, fy, er, (0.6, 0), 0.55, side * 0.15, bag=False, skin=col, seed=seed + sd, lw=LW, pupil=0.22)
        mouth(c, fx + 8 * s, fy + 62 * s, 60 * s, "smirk", seed + 34, lw=LW)
    # charger cable tail
    if expr in ("hyper", "smug"):  # no cable when the battery is dying
        line(c, smooth([(x, yb), (x + 10 * s, yb + 20 * s), (x + 60 * s, yb + 14 * s), (x + 90 * s, yb + 30 * s)], 4, False), 3, seed + 60)
    noodle_arm(c, x - w / 2, yb - h * 0.45, x - w * 0.95, yb - h * (0.75 if expr == "hyper" else 0.3), -25 * s, seed + 61, lw=LW, fingers=4)
    noodle_arm(c, x + w / 2, yb - h * 0.45, x + w * 0.95, yb - h * (0.75 if expr == "hyper" else 0.3), 25 * s, seed + 62, lw=LW, fingers=4)
    c.restore()


def sheet(out):
    import design_b as B
    W, H = 2050, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    paper(c, W, H)
    label(c, "NETO hoje (v2)", 170, 40, 30, (0.55, 0.15, 0.12))
    label(c, "NETO proposta v3 (cabeção, olhos nas laterais, traço fino, cores chapadas)", 1150, 40, 30, (0.2, 0.4, 0.2))
    B.neto(c, 170, 620, 0.95, "sly", 3); label(c, "v2 · maroto", 170, 665, 22)
    for i, ex in enumerate(("bored", "sly", "shout", "sad", "happy")):
        x = 500 + i * 315
        neto3(c, x, 620, 0.95, ex, 7 + i)
        label(c, {"bored": "entediado", "sly": "maroto", "shout": "GRITO", "sad": "berreiro", "happy": "feliz"}[ex], x, 665, 22)
    label(c, "CELULAR (novo: a bateria mostra o humor)", 420, 760, 30, (0.2, 0.4, 0.2))
    for i, ex in enumerate(("hyper", "smug", "dying")):
        x = 250 + i * 330
        celular(c, x, 1200, 0.95, ex, 21 + i)
        label(c, {"hyper": "100% elétrico", "smug": "se achando", "dying": "1% morrendo"}[ex], x, 1250, 22)
    neto3(c, 1500, 1200, 0.85, "shout", 40); celular(c, 1760, 1170, 0.7, "dying", 41)
    label(c, "cena: \"MEU CELULAR TÁ COM 1%!\"", 1620, 1250, 22)
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "/tmp/design_c.png")

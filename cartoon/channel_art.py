#!/usr/bin/env python3
"""Channel art for Geladeira da Vó (owner, 13/12/2026: "pode fazer" — new description and cover).
banner 2560x1440 (everything important inside the 1546x423 safe area in the middle) + avatar 800x800.

    python cartoon/channel_art.py <out_dir>
"""
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
import design_c as C  # noqa: E402
import design_cast as K  # noqa: E402


def title(c, x, y, size, text, col, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(text)
    c.move_to(-e[4] / 2 + size * 0.04, size * 0.04); c.text_path(text); c.set_source_rgba(0.2, 0.15, 0.1, 0.35); c.fill()
    c.move_to(-e[4] / 2, 0); c.text_path(text)
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*B.INK); c.set_line_width(size * 0.05); c.stroke()
    c.restore()


def banner(out):
    W, H = 2560, 1440
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    B.paper(c, W, H)
    # soft checkered kitchen floor band + fridge-door frame look
    c.set_source_rgba(0.85, 0.35, 0.33, 0.12)
    for i in range(0, W, 120):
        for j in range(1000, H, 120):
            if (i // 120 + j // 120) % 2 == 0:
                c.rectangle(i, j, 120, 120)
    c.fill()
    cy = H / 2
    # cast lineup (safe area: x 507..2053, y 508..931)
    yb = cy + 175
    K.cast_list()  # warm up
    items = [
        (lambda c, x, yb: K.pote_sorvete(c, x, yb, 0.44, 3), 600),
        (lambda c, x, yb: B.ovo(c, x, yb, 0.7, "panic", 4), 735),
        (lambda c, x, yb: B.vo(c, x, yb, 0.33, "laugh", 6), 860),
        (lambda c, x, yb: K.neta(c, x, yb, 0.4, "happy", 8), 1700),
        (lambda c, x, yb: B.tomate(c, x, yb, 0.64, "excited", 9), 1830),
        (lambda c, x, yb: C.neto3(c, x, yb, 0.37, "shout", 7), 1965),
    ]
    for fn, x in items:
        fn(c, x, yb)
    title(c, W / 2, cy - 30, 118, "GELADEIRA", (0.98, 0.84, 0.3), -0.03)
    title(c, W / 2, cy + 82, 100, "DA VÓ", (0.86, 0.3, 0.3), 0.02)
    B.label(c, "episódio novo todo dia · 12h · 18h · 21h", W / 2, cy + 150, 28, (0.3, 0.25, 0.2))
    s.write_to_png(out)


def avatar(out):
    """Profile picture (owner, 13/12/2026: "algo da vó"): the vó's face, big, on a warm checkered kitchen tile."""
    W = 800
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, W); c = cairo.Context(s)
    c.set_source_rgb(0.98, 0.86, 0.4); c.paint()
    c.set_source_rgba(0.86, 0.3, 0.3, 0.18)
    for i in range(0, W, 100):
        for j in range(0, W, 100):
            if (i // 100 + j // 100) % 2 == 0:
                c.rectangle(i, j, 100, 100)
    c.fill()
    B.vo(c, W / 2, 1250, 1.68, "laugh", 21)
    s.write_to_png(out)


if __name__ == "__main__":
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/art"); d.mkdir(parents=True, exist_ok=True)
    banner(str(d / "banner_geladeira.png")); avatar(str(d / "avatar_geladeira.png"))
    print("ok", d)

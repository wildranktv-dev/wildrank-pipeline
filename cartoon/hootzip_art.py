#!/usr/bin/env python3
"""Channel art for "Hoot & Zip" (ex Wild Rank; owner, 13/12/2026: "pode trocar oficial já, mude capa e perfil").
banner 2560x1440 (safe area 1546x423 in the middle) + avatar 800x800.

    python cartoon/hootzip_art.py <out_dir>
"""
import math
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
import design_duel as DU  # noqa: E402
from channel_art import title  # noqa: E402


def rays(c, cx, cy, n, col, a):
    for k in range(n):
        t0 = k * 2 * math.pi / n
        c.move_to(cx, cy); c.line_to(cx + 3000 * math.cos(t0), cy + 3000 * math.sin(t0)); c.line_to(cx + 3000 * math.cos(t0 + math.pi / n), cy + 3000 * math.sin(t0 + math.pi / n)); c.close_path()
        c.set_source_rgba(*col, a); c.fill()


def banner(out):
    W, H = 2560, 1440
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.2, 0.22, 0.32); c.paint()
    rays(c, W / 2, H / 2, 18, (1, 0.9, 0.6), 0.07)
    cy = H / 2
    DU.hippo(c, 600, cy + 200, 0.42, "win", 3)
    DU.owl(c, 840, cy + 200, 0.62, "sarcastic", 4)
    DU.gecko(c, 1720, cy + 200, 0.62, "excited", 5)
    DU.croc(c, 1850, cy + 200, 0.34, "scared", 6)
    title(c, W / 2 + 10, cy - 60, 100, "HOOT & ZIP", (0.98, 0.84, 0.3), -0.02)
    title(c, W / 2, cy + 40, 52, "WHO WOULD WIN?", (0.95, 0.95, 0.95), 0.0)
    B.label(c, "real animal facts · terrible bets", W / 2, cy + 115, 28, (0.95, 0.9, 0.75))
    s.write_to_png(out)


def avatar(out):
    W = 800
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, W); c = cairo.Context(s)
    c.set_source_rgb(0.98, 0.84, 0.3); c.paint()
    rays(c, W / 2, W / 2, 14, (1, 1, 1), 0.15)
    DU.owl(c, 270, 900, 1.45, "sarcastic", 11)
    DU.gecko(c, 560, 880, 1.25, "excited", 12)
    s.write_to_png(out)


if __name__ == "__main__":
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/hz"); d.mkdir(parents=True, exist_ok=True)
    banner(str(d / "banner_hootzip.png")); avatar(str(d / "avatar_hootzip.png"))

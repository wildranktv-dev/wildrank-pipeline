#!/usr/bin/env python3
"""Channel art for "Quem Venceria?" (ex Hoot & Zip; owner, 21/12/2026: canal brasileiro, capa em português).
banner 2560x1440 (safe area 1546x423 in the middle) + avatar 800x800. Hosts: Professor Corujão (owl) and o Zeca (gecko).

    python cartoon/quemvenceria_art.py <out_dir>
"""
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
import design_duel as DU  # noqa: E402
from channel_art import title  # noqa: E402
from hootzip_art import rays, avatar  # noqa: E402


def banner(out):
    W, H = 2560, 1440
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.12, 0.34, 0.24); c.paint()          # verde mata
    rays(c, W / 2, H / 2, 18, (1, 0.86, 0.3), 0.08)
    cy = H / 2
    DU.jaguar(c, 330, cy + 215, 0.42, "win", 3)              # onça
    DU.owl(c, 660, cy + 205, 0.55, "sarcastic", 4)            # Professor Corujão
    DU.gecko(c, 1910, cy + 205, 0.55, "excited", 5)           # Zeca
    DU.caiman(c, 2260, cy + 215, 0.5, "scared", 6)          # jacaré
    title(c, W / 2 + 10, cy - 55, 104, "QUEM VENCERIA?", (0.99, 0.84, 0.2), -0.02)
    title(c, W / 2, cy + 40, 40, "UM DUELO ANIMAL NOVO TODO DIA", (0.96, 0.96, 0.96), 0.0)
    B.label(c, "fatos reais · apostas péssimas · Prof. Corujão & Zeca", W / 2, cy + 112, 28, (0.95, 0.92, 0.75))
    s.write_to_png(out)


if __name__ == "__main__":
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/qv"); d.mkdir(parents=True, exist_ok=True)
    banner(str(d / "banner_quemvenceria.png")); avatar(str(d / "avatar_quemvenceria.png"))

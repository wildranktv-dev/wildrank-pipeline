#!/usr/bin/env python3
"""Channel banner (2560x1440, logo inside the 1546x423 safe area) + round avatar from Blender stills.
Usage: python cartoon/branding/make_art.py <banner.png> <avatar.png> <out_dir> "<Name line 1>|<line 2>" <tag>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ban, ava, out, name, tag = sys.argv[1:6]
out = Path(out); out.mkdir(parents=True, exist_ok=True)
F = str(Path(__file__).parents[1] / "fonts" / "LuckiestGuy-Regular.ttf")
lines = name.split("|")

b = Image.open(ban).convert("RGB").resize((2560, 1440), Image.LANCZOS)
d = ImageDraw.Draw(b, "RGBA")
# safe area: x 507..2053, y 508..931 ; logo on the left half of it, cast stays on the right
sx0, sy0, sx1, sy1 = 507, 508, 2053, 931
glow = Image.new("RGBA", b.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.rounded_rectangle([sx0 - 20, sy0 - 10, sx0 + 730, sy1 + 10], radius=60, fill=(20, 24, 60, 170))
b = Image.alpha_composite(b.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(25)))
d = ImageDraw.Draw(b)
size = 170
while True:
    f = ImageFont.truetype(F, size)
    if max(d.textlength(l, font=f) for l in lines) <= 700 and size * len(lines) * 1.0 <= 340:
        break
    size -= 4
y = sy0 + 30
for i, l in enumerate(lines):
    d.text((sx0 + 360, y + size / 2), l, font=f, fill=(255, 210, 63) if i == 0 else (255, 255, 255), anchor="mm",
           stroke_width=12, stroke_fill=(32, 20, 50))
    y += int(size * 1.02)
ft = ImageFont.truetype(F, 52)
d.text((sx0 + 360, sy1 - 30), tag, font=ft, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(32, 20, 50))
slug = "_".join(l.lower() for l in lines).replace(" ", "-")
b.convert("RGB").save(out / f"banner_{slug}.jpg", quality=92)

a = Image.open(ava).convert("RGB").resize((800, 800), Image.LANCZOS)
mask = Image.new("L", (800, 800), 0); ImageDraw.Draw(mask).ellipse([0, 0, 800, 800], fill=255)
circ = Image.new("RGB", (800, 800), (255, 255, 255)); circ.paste(a, (0, 0), mask)
circ.save(out / "avatar.jpg", quality=92)
print("ok", slug)

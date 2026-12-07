#!/usr/bin/env python3
"""Hand-drawn 'ink on paper' version of the cartoon characters.

Reuses the shapes in art.py, mutes the palette, adds stick arms and a wobbly-line SVG filter rendered with
3 different noise seeds per pose (cycling them gives the classic hand-drawn 'line boil').
Output: cartoon/assets/sketch/<char>_m{0,1}_e{0,1}_s{0,1,2}.png and paper backgrounds.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import art

OUT = Path(__file__).parent / "assets" / "sketch"
OUT.mkdir(parents=True, exist_ok=True)

# bright -> muted, paper-friendly colours
MUTE = {
    "#9aa3b5": "#bdb6aa", "#c9cfdb": "#d8d2c6", "#e6e9f0": "#ece6da", "#f2a7b8": "#d9a59a", "#e87a95": "#c98476",
    "#e8a94f": "#d6b07c", "#f7dcae": "#eedcbf", "#a8672a": "#a07a52",
    "#7c5cff": "#9a91bf", "#3a2a8a": "#5e5785", "#ffd23f": "#d9bf6a", "#ff5d73": "#c8796b", "#3ddc97": "#8fb89a",
    "#4cc9f0": "#8db3c4", "#1fb5a8": "#86b3a8", "#0e6e66": "#5b8278",
    "#fbfbff": "#f4ecdc", "#ffd9a8": "#ead2ad", "#c2185b": "#8e3b3b",
    "#eef3f8": "#ebe5d9", "#b8c4d0": "#b7b0a3", "#cfd8e2": "#d3ccbf",
    "#5b1f2e": "#5a2a2a", "#ff7d93": "#c98476", "#7fd3ff": "#a9c6d1", "#333": "#4a4440",
}
ARMS = {  # (x1, y1, x2, y2) stick arms in the 600x700 box, with a little round hand
    "cachorro": [],
    "gato": [],
    "controle": [(95, 470, 30, 400), (505, 470, 570, 420)],
    "headset": [(95, 470, 35, 540), (505, 470, 565, 410)],
    "pote": [(170, 520, 95, 470), (430, 520, 505, 560)],
    "geladeira": [(130, 420, 60, 360), (470, 420, 540, 470)],
}


def svg_for(name, mo, ec, seed):
    body = art.CHARS[name](mo, ec)
    for a, b in MUTE.items():
        body = body.replace(f'"{a}"', f'"{b}"')
    body = body.replace(f'stroke-width="{art.SW}"', 'stroke-width="7"').replace('#1d1b2e', '#2b2622')
    arms = ""
    for (x1, y1, x2, y2) in ARMS.get(name, []):
        arms += (f'<path d="M{x1},{y1} Q{(x1+x2)/2},{(y1+y2)/2-25} {x2},{y2}" fill="none" stroke="#2b2622" '
                 f'stroke-width="7" stroke-linecap="round"/><circle cx="{x2}" cy="{y2}" r="11" fill="#ece6da" '
                 f'stroke="#2b2622" stroke-width="6"/>')
    flt = (f'<filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" '
           f'baseFrequency="0.035" numOctaves="2" seed="{seed * 7 + 3}"/>'
           f'<feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="740" viewBox="-20 -20 640 740">'
            f'<defs>{flt}</defs><g filter="url(#w)">{arms}{body}</g></svg>')


def paper(w=1080, h=1920, seed=1):
    rng = np.random.default_rng(seed)
    base = np.ones((h, w, 3)) * np.array([239, 233, 220])
    grain = rng.normal(0, 7, (h, w, 1))
    blotch = np.array(Image.fromarray((rng.random((h // 40, w // 40)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.0
    img = base + grain + (blotch[..., None] - 0.5) * 10
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def wobble_line(d, p1, p2, rng, width=5, color=(60, 54, 48)):
    pts = []
    for t in np.linspace(0, 1, 18):
        x = p1[0] + (p2[0] - p1[0]) * t + rng.normal(0, 1.4)
        y = p1[1] + (p2[1] - p1[1]) * t + rng.normal(0, 1.4)
        pts.append((x, y))
    d.line(pts, fill=color, width=width, joint="curve")


def floor_bg(name, seed=1, dark=False):
    """Paper with a hand-drawn checkered floor in perspective (generic, our own layout)."""
    img = paper(seed=seed)
    d = ImageDraw.Draw(img, "RGBA")
    rng = np.random.default_rng(seed + 10)
    horizon, vx = 1050, 540
    ink = (60, 54, 48)
    # floor tiles: rows get taller towards the viewer
    rows = [1050, 1110, 1190, 1300, 1450, 1650, 1920]
    cols = np.linspace(-1600, 2680, 17)
    def proj(xb, y):
        k = (y - horizon) / (1920 - horizon)
        return vx + (xb - vx) * (0.25 + 0.75 * k), y
    for r in range(len(rows) - 1):
        for c in range(len(cols) - 1):
            if (r + c) % 2 == 0:
                a = proj(cols[c], rows[r]); b = proj(cols[c + 1], rows[r])
                cc = proj(cols[c + 1], rows[r + 1]); dd = proj(cols[c], rows[r + 1])
                d.polygon([a, b, cc, dd], fill=(130, 124, 116, 150) if not dark else (90, 86, 100, 170))
    for y in rows[:-1]:
        wobble_line(d, proj(-1600, y), proj(2680, y), rng, 4, ink)
    for xb in cols:
        wobble_line(d, proj(xb, 1050), proj(xb, 1920), rng, 4, ink)
    wobble_line(d, (0, 1050), (1080, 1050), rng, 6, ink)
    if name == "quarto":  # a simple monitor on the wall
        d.rounded_rectangle([200, 790, 560, 990], radius=14, fill=(70, 74, 90, 255), outline=ink, width=6)
        d.rectangle([222, 812, 538, 968], fill=(150, 185, 200, 255))
        d.rectangle([355, 990, 405, 1045], fill=(90, 86, 82, 255), outline=ink, width=5)
        wobble_line(d, (120, 1045), (960, 1045), rng, 6, ink)
    if name == "cozinha":  # window
        d.rectangle([700, 790, 940, 960], fill=(200, 220, 228, 255), outline=ink, width=6)
        wobble_line(d, (820, 790), (820, 960), rng, 5, ink); wobble_line(d, (700, 875), (940, 875), rng, 5, ink)
    if dark:
        ov = Image.new("RGBA", img.size, (40, 44, 80, 45))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    return img.filter(ImageFilter.GaussianBlur(0.4))


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 640, "height": 740})
        for name in art.CHARS:
            for mo in (0, 1):
                for ec in (0, 1):
                    for s in range(3):
                        pg.set_content(f'<html><body style="margin:0;background:transparent">{svg_for(name, mo, ec, s)}</body></html>')
                        pg.screenshot(path=str(OUT / f"{name}_m{mo}_e{ec}_s{s}.png"), omit_background=True,
                                      clip={"x": 0, "y": 0, "width": 640, "height": 740})
        b.close()
    floor_bg("cozinha", 1).save(OUT / "bg_cozinha.png")
    floor_bg("quarto", 2, dark=True).save(OUT / "bg_quarto.png")
    floor_bg("noite", 3, dark=True).save(OUT / "bg_cozinha_noite.png")
    print("ok", len(list(OUT.glob("*.png"))))


if __name__ == "__main__":
    main()

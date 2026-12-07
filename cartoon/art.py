#!/usr/bin/env python3
"""Original cartoon characters and backgrounds for the cartoon pilot (drawn as SVG, rasterized with Playwright).

Each character gets 4 PNG variants: mouth closed/open x eyes open/closed (for lip flap and blinking).
Run: python3 cartoon/art.py   -> writes cartoon/assets/*.png
"""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
INK = "#1d1b2e"
SW = 9  # outline width


def eyes_pair(cx1, cx2, cy, r, closed, lid=0.0, look=(0, 0), brows=None):
    """Two cartoon eyes. lid = 0..0.8 upper-lid coverage (tired / dramatic look)."""
    s = ""
    for cx in (cx1, cx2):
        if closed:
            s += f'<path d="M{cx-r},{cy} Q{cx},{cy+r*0.7} {cx+r},{cy}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
            continue
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
        s += f'<circle cx="{cx+look[0]}" cy="{cy+look[1]}" r="{r*0.45}" fill="{INK}"/>'
        s += f'<circle cx="{cx+look[0]-r*0.15}" cy="{cy+look[1]-r*0.18}" r="{r*0.14}" fill="#fff"/>'
        if lid > 0:
            y = cy - r + 2 * r * lid
            s += (f'<path d="M{cx-r-4},{cy-r-6} L{cx+r+4},{cy-r-6} L{cx+r+4},{y} Q{cx},{y+r*0.25} {cx-r-4},{y} Z" '
                  f'fill="{brows or "#9aa0ad"}"/>')
            s += f'<path d="M{cx-r},{y} Q{cx},{y+r*0.25} {cx+r},{y}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
    return s


def mouth(cx, cy, w, open_, style="smile"):
    if open_:
        h = w * 0.55
        return (f'<path d="M{cx-w/2},{cy} Q{cx},{cy+h*1.6} {cx+w/2},{cy} Z" fill="#5b1f2e" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M{cx-w*0.25},{cy+h*0.7} Q{cx},{cy+h*0.35} {cx+w*0.25},{cy+h*0.7} Q{cx},{cy+h*1.05} {cx-w*0.25},{cy+h*0.7} Z" fill="#ff7d93"/>')
    if style == "flat":
        return f'<path d="M{cx-w/2},{cy} L{cx+w/2},{cy}" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
    if style == "frown":
        return f'<path d="M{cx-w/2},{cy+12} Q{cx},{cy-14} {cx+w/2},{cy+12}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
    if style == "cat":
        return (f'<path d="M{cx-w/2},{cy} Q{cx-w/4},{cy+w*0.35} {cx},{cy} Q{cx+w/4},{cy+w*0.35} {cx+w/2},{cy}" '
                f'fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
    return f'<path d="M{cx-w/2},{cy} Q{cx},{cy+w*0.45} {cx+w/2},{cy}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'


# ---------------- characters (viewBox 600x700, feet at the bottom) ----------------
def gato(mo, ec):
    g = "#9aa3b5"
    s = f'<ellipse cx="300" cy="560" rx="170" ry="130" fill="{g}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M455,600 Q560,560 540,450 Q530,410 505,430" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>'
    s += f'<path d="M455,600 Q560,560 540,450 Q530,410 505,430" fill="none" stroke="{g}" stroke-width="24" stroke-linecap="round"/>'
    s += f'<ellipse cx="300" cy="640" rx="120" ry="40" fill="#c9cfdb" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M150,250 L170,90 L260,180 Z" fill="{g}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M450,250 L430,90 L340,180 Z" fill="{g}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M180,215 L188,140 L232,185 Z" fill="#f2a7b8"/><path d="M420,215 L412,140 L368,185 Z" fill="#f2a7b8"/>'
    s += f'<ellipse cx="300" cy="300" rx="175" ry="150" fill="{g}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="300" cy="370" rx="85" ry="55" fill="#e6e9f0"/>'
    s += eyes_pair(232, 368, 280, 40, ec, lid=0.45, look=(4, 6), brows=g)
    if not ec:  # dramatic raised brow
        s += f'<path d="M330,215 Q370,190 410,212" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
    s += f'<path d="M286,340 L314,340 L300,356 Z" fill="#e87a95" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    for dy in (-12, 10):
        s += f'<path d="M215,{360+dy} L120,{350+dy*2}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        s += f'<path d="M385,{360+dy} L480,{350+dy*2}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    s += mouth(300, 378, 60, mo, "cat")
    # paw raised theatrically
    s += f'<ellipse cx="160" cy="470" rx="45" ry="60" fill="{g}" stroke="{INK}" stroke-width="{SW}" transform="rotate(-25 160 470)"/>'
    return s


def cachorro(mo, ec):
    c = "#e8a94f"
    s = f'<ellipse cx="300" cy="575" rx="160" ry="120" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="300" cy="590" rx="80" ry="80" fill="#f7dcae"/>'
    s += f'<ellipse cx="215" cy="660" rx="55" ry="32" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="385" cy="660" rx="55" ry="32" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="300" cy="300" rx="170" ry="160" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M145,210 Q80,260 105,400 Q150,420 175,330 Z" fill="#a8672a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M455,210 Q520,260 495,400 Q450,420 425,330 Z" fill="#a8672a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<ellipse cx="300" cy="375" rx="105" ry="75" fill="#f7dcae" stroke="{INK}" stroke-width="6"/>'
    s += eyes_pair(235, 365, 270, 44, ec, look=(0, 4))
    s += f'<ellipse cx="300" cy="335" rx="34" ry="24" fill="{INK}"/><circle cx="290" cy="328" r="7" fill="#fff"/>'
    if mo:
        s += mouth(300, 385, 110, True)
    else:
        s += (f'<path d="M240,382 Q300,440 360,382" fill="#5b1f2e" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M285,405 Q300,470 318,405 Z" fill="#ff7d93" stroke="{INK}" stroke-width="6"/>')
    return s


def controle(mo, ec):
    p = "#7c5cff"
    s = (f'<path d="M110,330 Q120,250 210,250 L390,250 Q480,250 490,330 L530,520 Q545,600 470,610 Q420,615 390,540 '
         f'L210,540 Q180,615 130,610 Q55,600 70,520 Z" fill="{p}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    s += f'<rect x="150" y="345" width="26" height="80" rx="6" fill="#3a2a8a"/><rect x="123" y="372" width="80" height="26" rx="6" fill="#3a2a8a"/>'
    for (x, y, col) in ((450, 345, "#ffd23f"), (480, 375, "#ff5d73"), (420, 375, "#3ddc97"), (450, 405, "#4cc9f0")):
        s += f'<circle cx="{x}" cy="{y}" r="15" fill="{col}" stroke="{INK}" stroke-width="5"/>'
    s += f'<circle cx="230" cy="480" r="34" fill="#3a2a8a" stroke="{INK}" stroke-width="6"/><circle cx="370" cy="480" r="34" fill="#3a2a8a" stroke="{INK}" stroke-width="6"/>'
    s += eyes_pair(258, 342, 330, 34, ec, lid=0.5, look=(0, 6), brows=p)
    # tired eye bags
    if not ec:
        s += f'<path d="M228,372 Q258,385 288,372" fill="none" stroke="#3a2a8a" stroke-width="6"/><path d="M312,372 Q342,385 372,372" fill="none" stroke="#3a2a8a" stroke-width="6"/>'
    s += mouth(300, 420, 56, mo, "flat")
    # cable
    s += f'<path d="M300,250 Q300,160 360,120" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    return s


def headset(mo, ec):
    t = "#1fb5a8"
    s = f'<path d="M140,420 Q140,130 300,130 Q460,130 460,420" fill="none" stroke="{INK}" stroke-width="58" stroke-linecap="round"/>'
    s += f'<path d="M140,420 Q140,130 300,130 Q460,130 460,420" fill="none" stroke="{t}" stroke-width="40" stroke-linecap="round"/>'
    s += f'<rect x="85" y="360" width="120" height="200" rx="55" fill="{t}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="395" y="360" width="120" height="200" rx="55" fill="{t}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="185" y="390" width="34" height="140" rx="16" fill="#0e6e66" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="381" y="390" width="34" height="140" rx="16" fill="#0e6e66" stroke="{INK}" stroke-width="6"/>'
    s += f'<path d="M150,540 Q170,640 270,640" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
    s += f'<ellipse cx="285" cy="640" rx="26" ry="20" fill="#333" stroke="{INK}" stroke-width="6"/>'
    # floating anxious face between the cups
    s += eyes_pair(255, 345, 330, 40, ec, look=(-6, -2))
    if not ec:
        s += f'<path d="M215,272 L285,285" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/><path d="M385,272 L315,285" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += f'<path d="M420,250 Q432,270 420,285 Q408,270 420,250 Z" fill="#7fd3ff" stroke="{INK}" stroke-width="4"/>'  # sweat drop
    s += mouth(300, 430, 70, mo, "frown")
    return s


def pote(mo, ec):
    s = f'<path d="M150,330 L450,330 L415,660 L185,660 Z" fill="#fbfbff" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<rect x="130" y="270" width="340" height="75" rx="20" fill="#ff5d73" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M165,430 L435,430 L425,540 L175,540 Z" fill="#ffd9a8" stroke="{INK}" stroke-width="6"/>'
    s += f'<text x="300" y="505" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="44" fill="#c2185b" text-anchor="middle">SORVETE</text>'
    s += eyes_pair(250, 350, 385, 30, ec, look=(8, 0))
    if not ec:
        s += f'<path d="M222,345 L272,355" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M378,345 L328,355" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    s += mouth(300, 580, 60, mo, "frown")
    return s


def geladeira(mo, ec):
    s = f'<rect x="130" y="20" width="340" height="670" rx="40" fill="#eef3f8" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M130,270 L470,270" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="420" y="90" width="22" height="120" rx="10" fill="#b8c4d0" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="420" y="320" width="22" height="200" rx="10" fill="#b8c4d0" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="170" y="330" width="70" height="55" rx="8" fill="#ffd23f" stroke="{INK}" stroke-width="5" transform="rotate(-6 205 357)"/>'
    s += f'<circle cx="330" cy="560" r="26" fill="#3ddc97" stroke="{INK}" stroke-width="5"/>'
    s += eyes_pair(240, 340, 120, 38, ec, lid=0.55, look=(-4, 6), brows="#cfd8e2")
    s += mouth(290, 205, 80, mo, "flat")
    return s


CHARS = {"gato": gato, "cachorro": cachorro, "controle": controle, "headset": headset, "pote": pote, "geladeira": geladeira}


# ---------------- backgrounds 1080x1920 ----------------
def bg_cozinha():
    s = '<rect width="1080" height="1920" fill="#fff1c9"/>'
    for y in range(300, 1300, 90):
        for x in range(0, 1080, 90):
            s += f'<rect x="{x+4}" y="{y+4}" width="82" height="82" rx="6" fill="#fde7a8"/>'
    s += '<rect x="0" y="0" width="1080" height="300" fill="#ffe6a0"/>'
    s += f'<rect x="80" y="80" width="300" height="200" rx="16" fill="#bfe6ff" stroke="{INK}" stroke-width="8"/><path d="M230,80 L230,280 M80,180 L380,180" stroke="{INK}" stroke-width="8"/>'
    s += f'<rect x="560" y="600" width="520" height="80" fill="#c98a5b" stroke="{INK}" stroke-width="8"/><rect x="580" y="680" width="500" height="560" fill="#e0a877" stroke="{INK}" stroke-width="8"/>'
    s += f'<circle cx="760" cy="560" r="45" fill="#ff8a5c" stroke="{INK}" stroke-width="7"/><rect x="860" y="500" width="70" height="100" rx="10" fill="#9be7a0" stroke="{INK}" stroke-width="7"/>'
    s += '<rect x="0" y="1240" width="1080" height="680" fill="#f4b183"/>'
    for i in range(0, 1080, 135):
        for j, y in enumerate(range(1240, 1920, 135)):
            if (i // 135 + j) % 2 == 0:
                s += f'<rect x="{i}" y="{y}" width="135" height="135" fill="#e89a67"/>'
    s += f'<ellipse cx="560" cy="1420" rx="90" ry="34" fill="#3a7bd5" stroke="{INK}" stroke-width="8"/><ellipse cx="560" cy="1410" rx="60" ry="14" fill="#d9b48a"/>'
    return s


def bg_quarto():
    s = '<rect width="1080" height="1920" fill="#1b1f3b"/>'
    s += f'<rect x="680" y="160" width="300" height="300" rx="14" fill="#2c3570" stroke="{INK}" stroke-width="8"/><circle cx="880" cy="250" r="50" fill="#fff6c4"/><circle cx="902" cy="236" r="44" fill="#2c3570"/>'
    for (x, y) in ((730, 380), (760, 220), (950, 400), (820, 330)):
        s += f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>'
    s += f'<rect x="90" y="420" width="520" height="330" rx="18" fill="#0d0f1f" stroke="{INK}" stroke-width="10"/><rect x="115" y="445" width="470" height="280" rx="8" fill="#4cc9f0" opacity="0.85"/>'
    s += f'<rect x="320" y="750" width="60" height="110" fill="#30365e" stroke="{INK}" stroke-width="8"/>'
    s += '<radialGradient id="g"><stop offset="0" stop-color="#4cc9f0" stop-opacity="0.35"/><stop offset="1" stop-color="#4cc9f0" stop-opacity="0"/></radialGradient>'
    s += '<ellipse cx="350" cy="700" rx="700" ry="600" fill="url(#g)"/>'
    s += f'<rect x="0" y="1180" width="1080" height="70" fill="#6b4a3a" stroke="{INK}" stroke-width="8"/><rect x="0" y="1250" width="1080" height="670" fill="#2a2347"/>'
    s += f'<rect x="60" y="1100" width="300" height="80" rx="10" fill="#22223a" stroke="{INK}" stroke-width="6"/>'
    for (x, y, c) in ((150, 900, "#ff5d73"), (980, 980, "#3ddc97"), (60, 600, "#ffd23f")):
        s += f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" opacity="0.8"/>'
    return s


def bg_cozinha_noite():
    s = '<rect width="1080" height="1920" fill="#20264a"/>'
    for y in range(300, 1300, 90):
        for x in range(0, 1080, 90):
            s += f'<rect x="{x+4}" y="{y+4}" width="82" height="82" rx="6" fill="#262d57"/>'
    s += f'<rect x="80" y="100" width="320" height="220" rx="16" fill="#101433" stroke="{INK}" stroke-width="8"/><circle cx="300" cy="190" r="40" fill="#fff6c4"/>'
    s += '<radialGradient id="l"><stop offset="0" stop-color="#fff7d6" stop-opacity="0.55"/><stop offset="1" stop-color="#fff7d6" stop-opacity="0"/></radialGradient>'
    s += '<ellipse cx="760" cy="1050" rx="560" ry="760" fill="url(#l)"/>'
    s += '<rect x="0" y="1240" width="1080" height="680" fill="#3a3466"/>'
    for i in range(0, 1080, 135):
        for j, y in enumerate(range(1240, 1920, 135)):
            if (i // 135 + j) % 2 == 0:
                s += f'<rect x="{i}" y="{y}" width="135" height="135" fill="#332d5c"/>'
    return s


BGS = {"bg_cozinha": bg_cozinha, "bg_quarto": bg_quarto, "bg_cozinha_noite": bg_cozinha_noite}


def main():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 600, "height": 700})
        for name, fn in CHARS.items():
            for mo in (0, 1):
                for ec in (0, 1):
                    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="700" viewBox="0 0 600 700">{fn(mo, ec)}</svg>'
                    pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
                    pg.screenshot(path=str(OUT / f"{name}_m{mo}_e{ec}.png"), omit_background=True,
                                  clip={"x": 0, "y": 0, "width": 600, "height": 700})
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for name, fn in BGS.items():
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{fn()}</svg>'
            pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
            pg.screenshot(path=str(OUT / f"{name}.png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1920})
        b.close()
    print("ok", len(list(OUT.glob("*.png"))))


if __name__ == "__main__":
    main()

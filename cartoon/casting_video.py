#!/usr/bin/env python3
"""Casting sheet video: one card per candidate voice (the character's drawing, "NETO · opção 2", where the voice
comes from) while it says the test line. Vertical, to watch on the phone.

    python cartoon/casting_video.py <casting_dir> <casting.json config> <out.mp4>
"""
import json
import subprocess
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parent))
import design_b as B  # noqa: E402
import design_c as C  # noqa: E402
import design_cast as K  # noqa: E402

_NETA = next(fn for name, _, fn in K.cast_list() if name == "Neta")

W, H = 720, 1280
DRAW = {"neto": (C.neto3, "shout", 0.9), "neta": (lambda c, x, yb, s, e, seed: _NETA(c, x, yb, s, seed), "", 1.0), "celular": (C.celular, "hyper", 1.2), "vo": (B.vo, "laugh", 0.62),
        "tomate": (B.tomate, "excited", 1.5), "limao": (B.limao, "sarcastic", 1.5), "garrafa": (B.garrafa, "dramatic", 1.2),
        "pote": (lambda c, x, yb, s, e, seed: K.pote_sorvete(c, x, yb, s, seed), "", 1.1), "controle": (B.controle, "smug", 1.0), "ovo": (B.ovo, "panic", 1.6)}
NOMES = {"neta": "NETA", "neto": "NETO", "celular": "CELULAR", "vo": "VÓ", "tomate": "TOMATE", "limao": "LIMÃO", "garrafa": "GARRAFA",
         "pote": "POTE", "controle": "CONTROLE", "ovo": "OVO (referência)"}


def wrap(c, s, size, maxw):
    c.set_font_size(size); out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    return out + [cur]


def card(item, line, png):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    B.paper(c, W, H)
    c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    who = item["who"]
    fn, ex, sc = DRAW.get(who, (B.ovo, "happy", 1.5))
    fn(c, W / 2, 900, sc, ex, 5)
    B.label(c, NOMES.get(who, who.upper()), W / 2, 100, 60, (0.6, 0.14, 0.12))
    opt = str(item["opt"]).upper()
    B.label(c, "VOZ ATUAL" if item["source"] == "atual" else f"VOZ {opt}", W / 2, 215, 110, B.INK)
    base = opt.rstrip("BC")
    kind = {"": "natural", "B": "versão mais aguda", "C": "versão bem aguda e chata"}[opt[len(base):]]
    sub = "a voz de hoje" if item["source"] == "atual" else f"voz {base} · {kind}"
    B.label(c, sub, W / 2, 275, 34, (0.3, 0.3, 0.3))
    clean = " ".join(p.split("]")[-1] for p in line.split("[")).strip()
    for k, ln in enumerate(wrap(c, clean, 30, W - 90)[:5]):
        B.label(c, ln, W / 2, 1000 + k * 40, 30, (0.2, 0.3, 0.55))
    surf.write_to_png(png)


def main(d, cfg_path, out, only=None):
    d = Path(d)
    items = json.loads((d / "casting.json").read_text())
    if only:
        items = [it for it in items if it["who"] == only]
    lines = {c["who"]: c["line"] for c in json.loads(Path(cfg_path).read_text())["characters"]}
    order = [c["who"] for c in json.loads(Path(cfg_path).read_text())["characters"]]
    order = (["ovo"] if "ovo" in order else []) + [w for w in order if w != "ovo"]
    items.sort(key=lambda it: (order.index(it["who"]) if it["who"] in order else 99, str(it["opt"]).zfill(3)))
    parts = []
    for i, it in enumerate(items):
        png = d / f"card_{i}.png"; card(it, lines.get(it["who"], ""), str(png))
        part = d / f"part_{i}.mp4"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(png), "-i", str(d / it["file"]),
                        "-filter_complex", "[1:a]aresample=44100,apad=pad_dur=0.8[a]", "-map", "0:v", "-map", "[a]", "-shortest",
                        "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "24",
                        "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", str(part)], check=True)
        parts.append(part)
    lst = d / "parts.txt"; lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", out], check=True)
    print("ok", out, len(parts), "cards")


if __name__ == "__main__":
    main(*sys.argv[1:5])

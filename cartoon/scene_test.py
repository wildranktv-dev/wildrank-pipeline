#!/usr/bin/env python3
"""Set test (owner, 11/12/2026): depth like the reference's chessboard, characters moving at some moments, background
sounds (something breaking). The vó's kitchen: red/white checkered floor in real perspective (our "board"), fridge and
table far away for depth, characters (design v2) placed in world coordinates (X, Z) so they shrink/grow with distance
and cast shadows, a plate that falls and shatters, footsteps, whooshes. No dialogue: it tests the set, motion and sound.

Run: python cartoon/scene_test.py out.mp4"""
import math
import random
import subprocess
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import design_b as D  # noqa: E402

W, H, FPS = 720, 1280, 24
TOTAL = 14.0
SR = 44100
F = 900.0  # focal length (px)


class Cam:
    def __init__(self, x=0.0, h=1.6, horizon=520.0, z0=0.0):
        self.x, self.h, self.hz, self.z0 = x, h, horizon, z0

    def p(self, X, Y, Z):
        """World (X right, Y up, Z forward) -> screen."""
        z = max(0.05, Z - self.z0)
        return W / 2 + F * (X - self.x) / z, self.hz + F * (self.h - Y) / z

    def scale(self, Z):
        return F / max(0.05, Z - self.z0)


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def tone(col):
    return D.__dict__.get("tone", lambda c_: c_)(col)


# ---------------------------------------------------------------- set
WALL_Z = 13.0


def draw_set(c, cam, seed):
    # wall (vertical plane at WALL_Z): cream azulejos with blue motif
    y_floor = cam.p(0, 0, WALL_Z)[1]
    c.set_source_rgb(0.93, 0.9, 0.83); c.rectangle(0, 0, W, y_floor); c.fill()
    for i in range(-14, 15):
        x0, _ = cam.p(i * 0.5, 0, WALL_Z)
        D.line(c, [(x0, 0), (x0, y_floor)], 1.2, seed + i, (0.55, 0.62, 0.75), 0.4)
    for j in range(0, 12):
        _, y0 = cam.p(0, j * 0.5, WALL_Z)
        D.line(c, [(0, y0), (W, y0)], 1.2, seed + 40 + j, (0.55, 0.62, 0.75), 0.4)
    sc = cam.scale(WALL_Z)
    # window
    wx, wy = cam.p(-0.6, 3.6, WALL_Z)
    D.shape(c, [(wx, wy), (wx + 1.6 * sc, wy), (wx + 1.6 * sc, wy + 1.3 * sc), (wx, wy + 1.3 * sc)], (0.78, 0.86, 0.92), 3, seed + 70)
    D.line(c, [(wx + 0.8 * sc, wy), (wx + 0.8 * sc, wy + 1.3 * sc)], 2.5, seed + 71)
    # retro fridge on the right
    fx, fy = cam.p(2.2, 3.4, WALL_Z - 0.6)
    fsc = cam.scale(WALL_Z - 0.6)
    fr = D.smooth([(fx, fy + 0.25 * fsc), (fx + 0.1 * fsc, fy), (fx + 1.5 * fsc, fy), (fx + 1.6 * fsc, fy + 0.25 * fsc),
                   (fx + 1.6 * fsc, fy + 3.4 * fsc), (fx, fy + 3.4 * fsc)], 4)
    D.shape(c, fr, (0.95, 0.93, 0.87), 3.5, seed + 72)
    D.graphite(c, fr, seed + 73, dark=0.4, side=(1, 0.3))
    D.line(c, [(fx, fy + 1.2 * fsc), (fx + 1.6 * fsc, fy + 1.2 * fsc)], 2.5, seed + 74)
    D.shape(c, [(fx + 0.15 * fsc, fy + 1.4 * fsc), (fx + 0.25 * fsc, fy + 1.4 * fsc), (fx + 0.25 * fsc, fy + 2.1 * fsc), (fx + 0.15 * fsc, fy + 2.1 * fsc)], (0.75, 0.75, 0.75), 2, seed + 75)
    # table + fruit bowl on the left
    tx, ty = cam.p(-3.4, 1.0, WALL_Z - 1.2)
    tsc = cam.scale(WALL_Z - 1.2)
    D.shape(c, [(tx, ty), (tx + 2.0 * tsc, ty), (tx + 2.1 * tsc, ty + 0.18 * tsc), (tx - 0.1 * tsc, ty + 0.18 * tsc)], (0.62, 0.45, 0.32), 3, seed + 76)
    for lx in (0.1, 1.8):
        D.line(c, [(tx + lx * tsc, ty + 0.18 * tsc), (tx + lx * tsc, ty + 1.0 * tsc)], 3, seed + 77 + int(lx))
    D.shape(c, D.ell(tx + 1.0 * tsc, ty - 0.12 * tsc, 0.42 * tsc, 0.14 * tsc, 20, 0, math.pi), (0.9, 0.88, 0.82), 2.5, seed + 79)
    for k, col in enumerate(((0.9, 0.8, 0.3), (0.8, 0.3, 0.3), (0.9, 0.6, 0.25))):
        D.shape(c, D.ell(tx + (0.78 + k * 0.2) * tsc, ty - 0.2 * tsc, 0.1 * tsc, 0.09 * tsc, 14), col, 2, seed + 80 + k)
    # floor: red/white checker in perspective (our "board")
    c.save(); c.rectangle(0, y_floor, W, H - y_floor); c.clip()
    c.set_source_rgb(0.92, 0.88, 0.8); c.paint()
    T = 0.6
    for i in range(-16, 17):
        for j in range(0, 24):
            z0, z1 = j * T + 0.2, (j + 1) * T + 0.2
            if z1 > WALL_Z:
                continue
            x0, x1 = i * T, (i + 1) * T
            if z0 - cam.z0 < 0.15:
                continue
            pts = [cam.p(x0, 0, z0), cam.p(x1, 0, z0), cam.p(x1, 0, z1), cam.p(x0, 0, z1)]
            if (i + j) % 2 == 0:
                D.path(c, pts); c.set_source_rgb(*tone((0.74, 0.36, 0.3))); c.fill()
    # grout lines
    for i in range(-16, 18):
        D.line(c, [cam.p(i * T, 0, max(cam.z0 + 0.2, 0.2)), cam.p(i * T, 0, WALL_Z)], 1.0, seed + 100 + i, (0.4, 0.3, 0.26), 0.3)
    c.restore()
    D.line(c, [(0, y_floor), (W, y_floor)], 3, seed + 200)
    # soft depth haze toward the back wall
    g = cairo.LinearGradient(0, y_floor, 0, y_floor + 260)
    g.add_color_stop_rgba(0, 0.93, 0.9, 0.84, 0.55); g.add_color_stop_rgba(1, 0.93, 0.9, 0.84, 0)
    c.set_source(g); c.rectangle(0, y_floor, W, 260); c.fill()


def shadow(c, cam, X, Z, size):
    x, y = cam.p(X, 0, Z)
    s = cam.scale(Z) * size
    c.save(); c.translate(x, y); c.scale(1, 0.22)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, s)
    g.add_color_stop_rgba(0, 0.25, 0.18, 0.15, 0.45); g.add_color_stop_rgba(1, 0.25, 0.18, 0.15, 0)
    c.set_source(g); c.arc(0, 0, s, 0, 7); c.fill(); c.restore()


# ---------------------------------------------------------------- actors (world positions over time)
K = 1 / 300.0  # design_b px at s=1  ->  world units


def actors(t):
    """Each actor: (name, fn, X, Z, expr, size, bob, lean)."""
    out = []
    crash = 5.0
    # Controle walks toward the camera, then screams at the crash
    zc = lerp(9.5, 3.6, ease(t / 4.6)) if t < 5 else 3.6
    walking = t < 4.6
    out.append(("controle", D.controle, 0.4, zc, "smug" if t < crash else ("scream" if t < 9.8 else "love"), 1.0,
                abs(math.sin(t * 9)) * 0.06 if walking else 0, 0.04 * math.sin(t * 9) if walking else 0))
    # neto runs across far back, stops and shouts at the crash
    if t < crash:
        xn = lerp(-5.5, 1.8, t / crash)
        out.append(("neto", D.neto, xn, 8.5, "sly", 0.85, abs(math.sin(t * 14)) * 0.09, 0.12))
    else:
        out.append(("neto", D.neto, 1.8, 8.5, "shout", 0.85, 0, 0))
    # ovo panics and runs across the front after the crash
    if 6.2 < t < 10.5:
        xo = lerp(4.5, -4.5, (t - 6.2) / 3.6)
        out.append(("ovo", D.ovo, xo, 4.3, "panic", 0.95, abs(math.sin(t * 16)) * 0.08, -0.15))
    # the vó comes from the back, slow and stern
    if t > 7.2:
        zv = lerp(11.5, 5.0, ease((t - 7.2) / 3.0))
        out.append(("vo", D.vo, -1.3, zv, "stern", 0.8, abs(math.sin(t * 6)) * 0.04 if t < 10.2 else 0, 0))
    return out


PLATE = {"X": -0.6, "Z": 4.6, "h0": 3.0, "t0": 4.55}


def plate_and_shards(c, cam, t, seed):
    t_hit = PLATE["t0"] + math.sqrt(2 * PLATE["h0"] / 9.8)
    if PLATE["t0"] <= t < t_hit:
        h = PLATE["h0"] - 0.5 * 9.8 * (t - PLATE["t0"]) ** 2
        x, y = cam.p(PLATE["X"], h, PLATE["Z"])
        s = cam.scale(PLATE["Z"]) * 0.45
        rot = (t - PLATE["t0"]) * 9
        pts = D.ell(x, y, s, s * 0.35, 30, rot=rot * 0.2)
        D.shape(c, pts, (0.97, 0.96, 0.93), 3, seed)
        D.line(c, D.ell(x, y, s * 0.7, s * 0.24, 24, rot=rot * 0.2), 2, seed + 1, (0.35, 0.45, 0.75))
    elif t >= t_hit:
        r = random.Random(4)
        dt = t - t_hit
        for k in range(11):
            ang = r.uniform(0, 2 * math.pi)
            sp = r.uniform(0.6, 1.8)
            vy = r.uniform(1.0, 2.6)
            d = min(dt, 0.9)
            X = PLATE["X"] + math.cos(ang) * sp * d
            Z = PLATE["Z"] + math.sin(ang) * sp * d * 0.8
            hy = max(0.0, vy * dt - 4.9 * dt * dt)
            x, y = cam.p(X, hy, Z)
            s = cam.scale(Z) * r.uniform(0.07, 0.14)
            a = r.uniform(0, 6) + (dt * 8 if dt < 0.9 else 7.2)
            tri = [(x + s * math.cos(a + q * 2.2), y + s * 0.6 * math.sin(a + q * 2.2)) for q in range(3)]
            D.shape(c, tri, (0.97, 0.96, 0.93), 2, seed + 10 + k, amp=0.2)
        if dt < 0.5:  # "CRASH!" doodle + dust puff
            x, y = cam.p(PLATE["X"], 0.2, PLATE["Z"])
            p = dt / 0.5
            c.save()
            for k in range(7):
                a = k * 2 * math.pi / 7
                D.line(c, [(x + math.cos(a) * 40 * (1 + p), y - 30 + math.sin(a) * 30 * (1 + p)),
                           (x + math.cos(a) * 90 * (1 + p), y - 30 + math.sin(a) * 70 * (1 + p))], 4, seed + 30 + k)
            c.restore()
            c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(70 + 30 * p)
            c.move_to(x - 150, y - 160); c.text_path("CRASH!")
            c.set_source_rgb(*D.INK); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(0.85, 0.3, 0.25); c.fill()
    return t_hit


# ---------------------------------------------------------------- cameras (3 shots)
def camera(t):
    if t < 6.2:  # low wide, slow dolly in
        return Cam(x=0.0, h=0.9, horizon=560 - 20 * t, z0=lerp(0, 0.8, t / 6.2)), "A"
    if t < 10.3:  # high angle over the broken plate
        u = (t - 6.2) / 4.1
        return Cam(x=lerp(-0.4, -0.9, u), h=4.2, horizon=-120, z0=lerp(0.2, 1.0, u)), "B"
    u = (t - 10.3) / 3.7  # low close on the vó, push in
    return Cam(x=-1.2, h=0.55, horizon=470, z0=lerp(1.6, 2.4, ease(u))), "C"


# ---------------------------------------------------------------- sound design
def synth_sfx(path, t_hit):
    n = int((TOTAL + 0.5) * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(2)

    def add(t0, sig, gain=1.0):
        s0 = int(t0 * SR)
        e = min(n, s0 + len(sig))
        out[s0:e] += gain * sig[: e - s0]

    def env(L, a=0.002, d=0.15):
        tt = np.arange(L) / SR
        return np.minimum(1, tt / a) * np.exp(-tt / d)

    def lowpass(x, k):
        return np.convolve(x, np.ones(k) / k, mode="same")

    # room tone (kitchen): soft hum + faint fridge buzz
    tt = np.arange(n) / SR
    out += 0.012 * np.sin(2 * np.pi * 55 * tt) + 0.006 * np.sin(2 * np.pi * 110 * tt)
    out += 0.004 * lowpass(rng.standard_normal(n), 30)
    # footsteps: controle (slow), neto (fast, far = quieter), ovo (tiny fast), vó (slippers)
    def step(t0, gain, pitch):
        L = int(0.12 * SR)
        thud = np.sin(2 * np.pi * pitch * np.arange(L) / SR) * env(L, 0.001, 0.03)
        noise = lowpass(rng.standard_normal(L), 6) * env(L, 0.001, 0.02)
        add(t0, (thud * 0.7 + noise * 0.5).astype(np.float32), gain)
    for k in range(int(4.6 / (math.pi / 9))):
        step(k * math.pi / 9 + 0.1, 0.35, 90)
    for k in range(int(5.0 / (math.pi / 14))):
        step(k * math.pi / 14, 0.12, 140)
    for k in range(int(3.6 / (math.pi / 16))):
        step(6.2 + k * math.pi / 16, 0.25, 220)
    for k in range(int(3.0 / (math.pi / 6))):  # slippers: shhk
        L = int(0.18 * SR)
        add(7.2 + k * math.pi / 6, (lowpass(rng.standard_normal(L), 3) * env(L, 0.02, 0.06)).astype(np.float32), 0.18)
    # plate: whistle while falling, then the crash (impact + shatter noise + glassy tinkles)
    L = int((t_hit - PLATE["t0"]) * SR)
    f = np.linspace(900, 1400, L)
    add(PLATE["t0"], (0.05 * np.sin(2 * np.pi * np.cumsum(f) / SR)).astype(np.float32))
    L = int(1.6 * SR)
    imp = lowpass(rng.standard_normal(L), 2) * env(L, 0.0005, 0.09)
    body = np.sin(2 * np.pi * 180 * np.arange(L) / SR) * env(L, 0.0005, 0.05)
    crash = imp * 0.9 + body * 0.5
    for _ in range(26):  # tinkles
        t0 = rng.uniform(0.02, 1.1); fq = rng.uniform(2500, 6500)
        Lk = int(0.25 * SR)
        k0 = int(t0 * SR)
        tk = np.sin(2 * np.pi * fq * np.arange(Lk) / SR) * env(Lk, 0.0005, 0.04) * rng.uniform(0.1, 0.35)
        crash[k0:k0 + Lk] += tk[: max(0, min(Lk, L - k0))]
    add(t_hit, crash.astype(np.float32), 0.9)
    # whooshes on the cuts
    for tc in (6.2, 10.3):
        L = int(0.45 * SR)
        wsh = lowpass(rng.standard_normal(L), 12) * np.sin(np.linspace(0, np.pi, L)) ** 2
        add(tc - 0.2, wsh.astype(np.float32), 0.35)
    # tension sting on the vó + a small "boing" when the controle switches to love
    L = int(2.4 * SR)
    ts = np.arange(L) / SR
    sting = sum(np.sin(2 * np.pi * fq * ts) for fq in (110, 130.8, 155.6)) / 3 * np.exp(-ts * 0.9) * np.minimum(1, ts * 20)
    add(10.3, sting.astype(np.float32), 0.3)
    L = int(0.4 * SR)
    fb = np.linspace(300, 700, L) * (1 + 0.15 * np.sin(np.arange(L) / SR * 60))
    add(9.8, (np.sin(2 * np.pi * np.cumsum(fb) / SR) * env(L, 0.005, 0.15)).astype(np.float32), 0.15)
    out = np.clip(out / max(1.0, np.abs(out).max() / 0.9), -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- render
def main(out):
    out = Path(out)
    sfx = out.with_suffix(".wav")
    t_hit = PLATE["t0"] + math.sqrt(2 * PLATE["h0"] / 9.8)
    synth_sfx(sfx, t_hit)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", str(sfx), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", str(out)], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    for fi in range(int(TOTAL * FPS)):
        t = fi / FPS
        boil = (fi // 3) % 3
        cam, shot = camera(t)
        shake = 0
        if 0 <= t - t_hit < 0.35:
            shake = 14 * (1 - (t - t_hit) / 0.35)
        c.identity_matrix()
        c.translate(random.uniform(-shake, shake), random.uniform(-shake, shake))
        c.set_source_rgb(*D.PAPER); c.paint()
        draw_set(c, cam, 500 + 7 * boil)
        acts = sorted(actors(t), key=lambda a: -a[3])
        drawn_plate = False
        for name, fn, X, Z, expr, size, bob, lean in acts:
            if not drawn_plate and Z < PLATE["Z"]:
                plate_and_shards(c, cam, t, 900 + boil); drawn_plate = True
            if Z - cam.z0 < 0.5:
                continue
            shadow(c, cam, X, Z, 0.55 * size)
            x, yb = cam.p(X, bob, Z)
            s = cam.scale(Z) * K * size * 1.1
            c.save(); c.translate(x, yb); c.rotate(lean); c.translate(-x, -yb)
            fn(c, x, yb, s, expr, seed=hash(name) % 1000 + 37 * boil)
            c.restore()
        if not drawn_plate:
            plate_and_shards(c, cam, t, 900 + boil)
        # graphite grain over everything + vignette
        c.identity_matrix()
        g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.2, 0.15, 0.1, 0.25)
        c.set_source(g); c.paint()
        c.select_font_face("Comic Relief", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26)
        c.set_source_rgba(0.35, 0.3, 0.26, 0.85); c.move_to(24, 52); c.show_text("teste de cenário — plano " + shot)
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    print("done", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "scene_test.mp4")

"""Direction for qv01-onca-vs-jacare (Quem Venceria? #1, 21/12/2026): remake em português de hz06; Zeca fala com o público no fim."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, GREEN = (0.72, 0.42, 0.08), (0.28, 0.4, 0.16)


def grass(c, t, y, n, seed, h=90):
    for k in range(n):
        x = -10 + k * 740 / n
        sw = 10 * math.sin(t * 2 + k)
        hh = h * (0.7 + 0.5 * ((k * 7) % 5) / 4)
        shape(c, [(x - 11, y + 20), (x + sw, y - hh), (x + 13, y + 20)], (0.3 + 0.05 * (k % 3), 0.52, 0.24), 2, seed + k)


def table(c, t, x, y, b, plates=1):
    """Candle-lit dinner table (front layer)."""
    shape(c, [(x - 150, y), (x + 150, y), (x + 175, y + 150), (x + 120, y + 135), (x + 60, y + 155), (x, y + 135), (x - 60, y + 155), (x - 120, y + 135), (x - 175, y + 150)], (0.98, 0.96, 0.92), 3.5, 300 + b)
    shape(c, ell(x, y, 158, 30, 34), (1, 0.99, 0.96), 3.5, 301 + b)
    shape(c, ell(x - 40, y - 2, 62, 13, 26), (0.85, 0.9, 0.95), 3, 302 + b); shape(c, ell(x - 40, y - 4, 38, 7, 22), (0.96, 0.98, 1), 2, 303 + b)
    line(c, [(x - 118, y + 4), (x - 112, y - 10)], 4, 304, (0.5, 0.5, 0.55)); line(c, [(x + 34, y + 4), (x + 30, y - 10)], 4, 305, (0.5, 0.5, 0.55))
    shape(c, [(x + 84, y - 4), (x + 104, y - 4), (x + 102, y - 84), (x + 86, y - 84)], (0.98, 0.93, 0.8), 3, 306 + b)
    f = 5 * math.sin(t * 13)
    c.new_path(); c.set_source_rgba(1, 0.8, 0.3, 0.28); c.arc(x + 94, y - 108, 56 + f, 0, 7); c.fill()
    shape(c, smooth([(x + 94 + f, y - 142), (x + 106, y - 108), (x + 94, y - 90), (x + 82, y - 108)], 4), (1, 0.7, 0.2), 2.4, 307 + b)


def splash(c, x, y, q, seed):
    """Crown of water drops, q 0..1."""
    if not 0 < q < 1:
        return
    for k in range(16):
        a = -math.pi * (0.1 + 0.8 * k / 15)
        r = 270 * (1 - (1 - q) ** 2) * (0.75 + 0.35 * ((k * 5) % 4) / 3)
        px, py = x + r * 1.1 * math.cos(a), y + r * 1.2 * math.sin(a) + 330 * q * q
        sz = 26 * (1 - 0.6 * q)
        shape(c, smooth([(px, py - sz * 1.4), (px + sz * 0.7, py + sz * 0.3), (px, py + sz), (px - sz * 0.7, py + sz * 0.3)], 4), (0.72, 0.9, 0.95), 2.6, seed + k)


WATER = (0.2, 0.42, 0.46)


def river_only(c, K, b, y=966):
    """The river fills the foreground (no sand bank)."""
    c.set_source_rgb(0.24, 0.48, 0.5); c.rectangle(-20, y, K.W + 40, K.H); c.fill()


def s_open(c, t, u, dt, b, K):
    snap = max(0, math.sin(dt * 5.5))
    P.act(c, K, "jaguar", 262, 985, 0.82, "hunt", 120 + b, rot=0.05, t=t, crouch=0.55)
    P.act(c, K, "caiman", 405 - 8 * snap, 1235, 0.94, "proud", 160 + b, flip=True, rot=0.07 * snap, t=t, jaw=0.15 + 0.85 * snap)
    grass(c, t, 1275, 14, 200 + b, 60)
    P.versus(c, K, "ONÇA", "JACARÉ", GOLD, GREEN, t)


def s_brag(c, t, u, dt, b, K):
    hop = abs(math.sin(dt * 5)) * (1 if u < 0.5 else 0.5)
    P.act(c, K, "caiman", 330, 1180 - 34 * hop, 1.0, "proud", 160 + b, who="caiman", rot=-0.05 * hop, sq=0.1 * (1 - hop) if hop < 0.3 else 0, t=t, walk=True, bow=True)
    grass(c, t, 1290, 12, 200 + b, 60)


def s_table(c, t, u, dt, b, K):
    P.act(c, K, "jaguar", 330, 1170, 0.96, "smug", 120 + b, who="jaguar", t=t, napkin=True)
    table(c, t, 545, 1120, b)


def s_two(c, t, u, dt, b, K):
    P.act(c, K, "jaguar", 190, 960, 0.52, "smug", 120 + b, t=t, napkin=True)
    table(c, t, 560, 930, b)
    P.act(c, K, "caiman", 330, 1200, 0.98, "puzzled", 160 + b, who="caiman", rot=0.03 * math.sin(t * 3), t=t, bow=True)
    for k in range(3):
        if u > 0.2 + 0.2 * k:
            P.boom(c, K, "?", 330 + 110 * k, 560 - 46 * (k % 2) + 8 * math.sin(t * 5 + k), 120, 0.15 * (k - 1), (0.8, 0.45, 0.1))


def ov_clip(c, t, dt, b, K):
    """Hoot's clipboard slides in: 138 samples."""
    q = P.back_out((dt - 0.8) / 0.4)
    if q <= 0:
        return
    x, y = 540 + 320 * (1 - q), 400
    c.save(); c.translate(x, y); c.rotate(0.06)
    shape(c, [(-140, -130), (140, -130), (140, 170), (-140, 170)], (0.6, 0.42, 0.28), 4, 320 + b)
    shape(c, [(-120, -104), (120, -104), (120, 152), (-120, 152)], (1, 0.99, 0.95), 3, 321 + b)
    shape(c, [(-46, -146), (46, -146), (46, -108), (-46, -108)], (0.7, 0.72, 0.76), 3, 322 + b)
    K.text(c, "138", 0, 20, 104, P.RED); K.text(c, "cocôs", 0, 74, 42, INK); K.text(c, "de onça", 0, 122, 42, INK)
    c.restore()


def s_data(c, t, u, dt, b, K):
    P.act(c, K, "jaguar", 345, 1215, 0.98, "proud" if u < 0.5 else "smug", 120 + b, t=t, napkin=True)


def s_menu(c, t, u, dt, b, K):
    shk = 4 * math.sin(t * 45)
    P.act(c, K, "caiman", 320 + shk, 1200, 1.0, "scared", 160 + b, who="caiman", t=t, bow=True)
    q = P.back_out(dt / 0.35)
    c.save(); c.translate(360, 560); c.scale(max(0.05, q), 1); c.rotate(-0.03)
    shape(c, [(-230, -230), (230, -230), (230, 250), (-230, 250)], (0.45, 0.14, 0.16), 5, 330 + b)
    shape(c, [(-205, -205), (205, -205), (205, 225), (-205, 225)], (0.99, 0.96, 0.88), 3, 331 + b)
    K.text(c, "CARDÁPIO", 0, -120, 72, P.RED)
    line(c, [(-150, -92), (150, -92)], 4, 332, P.RED)
    K.text(c, "Prato do dia:", 0, -30, 40, INK); K.text(c, "JACARÉ", 0, 70, 96, GREEN); K.text(c, "(é você)", 0, 140, 40, (0.4, 0.36, 0.32))
    c.restore()


def s_stalk(c, t, u, dt, b, K):
    P.act(c, K, "jaguar", 290 + 70 * P.ease(u), 1190, 0.94, "hunt", 120 + b, who="jaguar", t=t, crouch=1.0)
    grass(c, t, 1290, 13, 200 + b, 130)


def s_pounce(c, t, u, dt, b, K):
    """She crouches on the bank, leaps, splash; then the diagram: teeth in front, she aims behind."""
    D0, D1 = 1.1, 1.6  # leap and landing times
    if u < 0.62:
        river_only(c, K, b)
        shape(c, smooth([(-40, 1000), (200, 985), (250, 1060), (230, 1300), (-40, 1300)], 4), (0.6, 0.5, 0.32), 4, 340 + b)
        P.act(c, K, "caiman", 480 + (90 * min(1, (dt - D1) / 0.8) if dt > D1 else 0), 1058 + (70 * min(1, (dt - D1) / 0.5) if dt > D1 else 0), 0.62, "puzzled" if dt < D0 else "scared", 160 + b, t=t, swim=True)
        if dt < D0:
            P.act(c, K, "jaguar", 165, 990, 0.5, "hunt", 120 + b, t=t, crouch=0.4 + 0.6 * min(1, dt / 0.8))
        elif dt < D1:
            q = (dt - D0) / (D1 - D0)
            P.act(c, K, "jaguar", 165 + 190 * q, 990 - 300 * math.sin(math.pi * min(1, q * 0.9)) + 130 * q, 0.56, "hunt", 120 + b, rot=-0.55 + 1.25 * q, t=t, leap=True)
        else:
            P.act(c, K, "jaguar", 320, 1090, 0.62, "puzzled", 120 + b, t=t, swim=True)
        P.front_water(K, 1080, WATER)(c, t, 70 + b)
        splash(c, 400, 1080, (dt - D1) / 0.9, 350)
        if D1 < dt < D1 + 0.9:
            P.boom(c, K, "TCHIBUM!", 360, 690, 130, -0.06, (0.15, 0.4, 0.6))
    else:
        P.act(c, K, "caiman", 330, 1060, 1.0, "puzzled", 160 + b, t=t, jaw=0.5 + 0.4 * math.sin(t * 6))
        q = P.back_out((u - 0.62) / 0.06)
        P.boom(c, K, "DENTES", 590, 770, 62 * max(0.1, q), 0.05, GREEN)
        line(c, [(590, 790), (594, 855)], 9, 360, GREEN); shape(c, [(576, 850), (612, 850), (594, 882)], GREEN, 2, 361)
        P.boom(c, K, "ELA MORDE AQUI", 290, 680, 62 * max(0.1, q), -0.04, P.RED)
        line(c, [(330, 705), (392, 842)], 9, 362, P.RED); shape(c, [(372, 846), (410, 830), (404, 874)], P.RED, 2, 363)


def s_flee(c, t, u, dt, b, K):
    """Full speed out of the restaurant, bow tie and all; the jaguar waves from the bank."""
    river_only(c, K, b)
    shape(c, smooth([(-60, 900), (60, 872), (300, 876), (390, 925), (250, 965), (-60, 975)], 5), (0.86, 0.74, 0.5), 3.5, 341 + b)
    P.act(c, K, "jaguar", 185, 900, 0.5, "smug", 120 + b, t=t, napkin=True)
    x = 250 + 120 * P.ease(u) + 10 * math.sin(t * 20)
    P.act(c, K, "caiman", x, 1120 + 12 * math.sin(t * 17), 0.98, "scared", 160 + b, who="caiman", rot=-0.07, t=t * 1.7, swim=True)
    P.front_water(K, 1130, WATER)(c, t * 2, 70 + b)
    for k in range(9):  # wake
        a = (t * 2.4 + k * 0.11) % 1
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.8 * (1 - a)); c.arc(x - 180 - 260 * a, 1130 - 70 * math.sin(a * 3) * ((k % 3) / 2), 13 + 20 * a, 0, 7); c.fill()


def ov_bill(c, t, dt, b, K):
    K.C_tears(c, t, b)
    q = P.back_out((dt - 0.5) / 0.4)
    if q <= 0:
        return
    x, y = 360, 1500 - 500 * q
    c.save(); c.translate(x, y); c.rotate(-0.04)
    shape(c, [(-190, -150)] + [(-190 + 380 * k / 12, -150 + (10 if k % 2 else -10)) for k in range(13)] + [(190, 260), (-190, 260)], (1, 0.99, 0.95), 4, 370 + b)
    K.text(c, "A CONTA", 0, -80, 64, P.RED)
    K.text(c, "1 mesa pra um", 0, -18, 36, INK); K.text(c, "1 vela", 0, 32, 36, INK)
    line(c, [(-150, 58), (150, 58)], 3, 372)
    K.text(c, "TOTAL:", 0, 110, 40, INK); K.text(c, "TODO o lanche do Zeca", 0, 164, 34, P.RED)
    c.restore()


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["ONÇA vs JACARÉ", "quem venceria?"],
    "verdict": ["VEREDITO: ONÇA", "(mas o jacaré-açu gigante é outra história)"],
    "next": ["PRÓXIMO DUELO: VOCÊ ESCOLHE!", "(o mais curtido nos comentários vira episódio)"],
    "overlays": {"clip": ov_clip, "bill": ov_bill},
    "cards": [
        {"title": "JACARÉ-DO-PANTANAL ADULTO", "big": "2,5 a 3 m", "small": "de comprimento (Live Science)"},
        {"title": "EM 138 COCÔS DE ONÇA", "rows": [("Répteis aquáticos (jacarés, tartarugas)", "55%", 0.62, GREEN), ("Peixes", "46%", 0.52, (0.35, 0.6, 0.8))]},
        {"title": "MORDIDA PRO TAMANHO", "big": "Nº 1 DOS FELINOS", "small": "onça: a mais forte pro tamanho (Panthera)"},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_brag, "card": 0, "card_at": 0.08},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_table},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_two},
        {"k": "hoot", "moods": ["curious", "excited"], "ov": "clip"},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_data, "card": 1, "card_at": 0.02},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_menu, "shake": 6},
        {"k": "play", "hab": "pantanal", "fn": s_stalk, "card": 2, "card_at": 0.12},
        {"k": "play", "hab": "pantanal", "fn": s_pounce},
        {"k": "play", "hab": "pantanal", "fn": s_flee, "shake": 6},
        {"k": "wide", "moods": ["dramatic", "nervous"], "ov": "verdict"},
        {"k": "zip", "moods": ["neutral", "nervous"], "ov": "bill"},
        {"k": "zip", "moods": ["neutral", "excited"]},  # Zeca fala com o público (dono, 21/12/2026)
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 11, ())

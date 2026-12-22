"""Direction for qv03-onca-vs-sucuri (Quem Venceria? #3, 22/12/2026 12:00): a sucuri cai do galho bem na frente da onça
(abre com o BICHO, exp: abertura-bicho); uma come a outra; três rodadas com placar (terra, rio fundo, vida real);
o lanche do Zeca cai do galho junto."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GOLD, GREEN = (0.72, 0.42, 0.08), (0.28, 0.42, 0.14)
BARK, LEAF = (0.42, 0.28, 0.16), (0.3, 0.55, 0.24)
WATER = (0.2, 0.42, 0.46)


def branch(c, b, y=330, x1=520, right=False):
    """A thick branch coming in from the top left (or from the right edge), with leaves."""
    pts = [(-40, y - 40), (x1 * 0.5, y), (x1, y + 30)]
    if right:
        pts = [(760, y - 40), (760 - x1 * 0.5, y), (760 - x1, y + 30)]
    line(c, smooth(pts, 4, False), 52, 400 + b, INK); line(c, smooth(pts, 4, False), 44, 401 + b, BARK)
    for k in range(7):
        lx, ly = 30 + k * x1 / 7, y - 20 + 14 * math.sin(k * 1.7)
        if right:
            lx = 720 - lx
        shape(c, ell(lx, ly - 34, 46, 26, 16, rot=0.4 * math.sin(k)), LEAF, 2.4, 410 + k + b)


def falling_leaves(c, t, dt, b, x0=380):
    for k in range(6):
        q = (dt * 0.7 + k / 6) % 1
        x = x0 + 120 * math.sin(k * 2.1 + dt * 2) - 60
        y = 700 + 520 * q
        shape(c, ell(x, y, 18, 10, 10, rot=dt * 3 + k), LEAF, 2, 420 + k + b)


def lunchbox(c, x, y, s, seed, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    shape(c, [(x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 110 * s, y), (x - 110 * s, y)], (0.86, 0.26, 0.22), 3.2, seed)
    line(c, smooth([(x - 50 * s, y - 150 * s), (x, y - 200 * s), (x + 50 * s, y - 150 * s)], 4, False), 8, seed + 1)
    shape(c, ell(x, y - 80 * s, 34 * s, 22 * s, 14), (1, 0.9, 0.4), 2, seed + 2)
    c.restore(); c.new_path()


def score(c, K, a, b2, t):
    """Scoreboard at the top: ONÇA a x b2 SUCURI."""
    c.set_source_rgba(0.12, 0.12, 0.14, 0.9); c.rectangle(60, 250, 600, 110); c.fill()
    line(c, [(60, 250), (660, 250), (660, 360), (60, 360)], 4, 430, (0.98, 0.95, 0.85), closed=True)
    K.text(c, "ONÇA", 170, 322, 44, (1, 0.8, 0.35)); K.text(c, "SUCURI", 550, 322, 44, (0.6, 0.85, 0.4))
    K.text(c, f"{a} x {b2}", 360, 328, 64, (1, 1, 1))


def s_open(c, t, u, dt, b, K):
    """Frame 1: the sucuri has just fallen off the branch, right in front of the crouching jaguar."""
    branch(c, b, y=690, x1=430, right=True)
    q = P.back_out(dt / 0.35)
    land = 0.14 * max(0, 1 - abs(dt - 0.3) / 0.12)
    P.act(c, K, "jaguar", 210, 1000, 0.62, "hunt", 120 + b, t=t, crouch=0.7)
    P.act(c, K, "anaconda", 300, 1180 + 30 * (1 - q), 0.92, "scared", 170 + b, who="anaconda", t=t, rise=0.6, sq=land)
    falling_leaves(c, t, dt, b)
    if 0.25 < dt < 1.3:
        P.boom(c, K, "TUM!", 560, 860, 92, 0.1, GREEN)
    P.versus(c, K, "ONÇA", "SUCURI", GOLD, GREEN, t)


def s_lunch(c, t, u, dt, b, K):
    """The jaguar creeps closer, hips wiggling; the sucuri leans back."""
    P.act(c, K, "anaconda", 590, 1250, 0.7, "scared", 170 + b, t=t, flip=True, rise=0.8 - 0.3 * P.ease(u))
    P.act(c, K, "jaguar", 170 + 60 * P.ease(u), 1240, 0.82, "smug", 120 + b, who="jaguar", t=t, crouch=1.0)


def s_big(c, t, u, dt, b, K):
    """The sucuri rises to full height; the jaguar looks up."""
    q = P.back_out(dt / 0.6)
    P.act(c, K, "jaguar", 520, 1250, 0.5, "puzzled", 120 + b, t=t, flip=True)
    P.act(c, K, "anaconda", 200, 1250, 1.0, "proud", 170 + b, t=t, rise=0.2 + 0.8 * q, sq=0.1 * max(0, 1 - abs(dt - 0.6) / 0.15))


def s_gulp(c, t, u, dt, b, K):
    """The sucuri leans in with her tongue out; the jaguar backs off, sweating."""
    P.act(c, K, "jaguar", 560 + 40 * P.ease(u), 1250, 0.55, "scared", 120 + b, t=t, flip=True, rot=0.04 * math.sin(t * 30))
    P.act(c, K, "anaconda", 230, 1250, 0.95, "smug", 170 + b, who="anaconda", t=t, rise=1.0, flick=max(0, math.sin(t * 9)))
    if u > 0.55:
        P.boom(c, K, "GLUP!", 560, 760, 84, -0.1, GOLD)


def ov_smith(c, t, dt, b, K):
    """Hoot's note slides in: the Smithsonian sentence."""
    q = P.back_out((dt - 0.5) / 0.4)
    if q <= 0:
        return
    c.save(); c.translate(360 + 340 * (1 - q), 420); c.rotate(-0.04)
    shape(c, [(-270, -120), (270, -120), (270, 130), (-270, 130)], (1, 0.99, 0.95), 4, 440 + b)
    K.text(c, "ZOOLÓGICO SMITHSONIAN:", 0, -60, 34, P.RED)
    K.text(c, "a sucuri pode derrubar", 0, 0, 36, INK); K.text(c, "presas grandes,", 0, 46, 36, INK)
    K.text(c, "INCLUSIVE ONÇAS", 0, 100, 42, GREEN)
    c.restore(); c.new_path()


def s_menu(c, t, u, dt, b, K):
    """The jaguar proudly holds up her own menu: sucuri on it."""
    P.act(c, K, "jaguar", 230, 1240, 0.86, "proud", 120 + b, who="jaguar", t=t, rot=-0.04 * math.sin(t * 4))
    q = P.back_out(dt / 0.35)
    c.save(); c.translate(500, 700); c.scale(max(0.05, q), 1); c.rotate(0.04)
    shape(c, [(-190, -220), (190, -220), (190, 240), (-190, 240)], (0.45, 0.14, 0.16), 5, 450 + b)
    shape(c, [(-168, -198), (168, -198), (168, 218), (-168, 218)], (0.99, 0.96, 0.88), 3, 451 + b)
    K.text(c, "CARDÁPIO", 0, -130, 54, P.RED)
    K.text(c, "da onça", 0, -84, 32, INK)
    for k, (it, col) in enumerate((("jacaré", INK), ("tartaruga", INK), ("capivara", INK), ("SUCURI", GREEN))):
        K.text(c, it, 0, -10 + 58 * k, 52 if it == "SUCURI" else 38, col)
    K.text(c, "(Panthera)", 0, 222, 22, (0.4, 0.36, 0.32))
    c.restore(); c.new_path()


def s_round1(c, t, u, dt, b, K):
    """On land: the jaguar leaps onto the sucuri's head. POU! (no blood: impact word and dust)."""
    D0, D1 = 0.5, 0.95
    P.act(c, K, "anaconda", 400, 1250, 0.8, "scared" if dt > D0 else "smug", 170 + b, t=t, rise=0.5)
    if dt < D0:
        P.act(c, K, "jaguar", 150, 1250, 0.62, "hunt", 120 + b, t=t, crouch=0.6 + 0.4 * dt / D0)
    elif dt < D1:
        q = (dt - D0) / (D1 - D0)
        P.act(c, K, "jaguar", 150 + 270 * q, 1250 - 330 * math.sin(math.pi * q * 0.85), 0.62, "hunt", 120 + b, t=t, leap=True, rot=-0.4 + 0.6 * q)
    else:
        land = 0.16 * max(0, 1 - (dt - D1) / 0.15)
        P.act(c, K, "jaguar", 430, 1020, 0.62, "proud", 120 + b, t=t, sq=land)
        if dt < D1 + 1.0:
            P.boom(c, K, "POU!", 560, 760, 100, 0.12)
            for k in range(6):
                a = k * 1.05
                c.new_path(); c.set_source_rgba(0.85, 0.75, 0.55, 0.7); c.arc(500 + 140 * math.cos(a) * (dt - D1 + 0.3), 1200 + 30 * math.sin(a), 20, 0, 7); c.fill()
    if u > 0.55:
        score(c, K, 1, 0, t)


def s_round2(c, t, u, dt, b, K):
    """Deep river: the sucuri swims with only eyes and nostrils above water; the jaguar paddles, worried."""
    c.set_source_rgb(0.24, 0.48, 0.5); c.rectangle(-20, 960, K.W + 40, K.H); c.fill()
    P.act(c, K, "jaguar", 170 + 30 * math.sin(t * 2), 1010, 0.55, "scared", 120 + b, t=t, swim=True)
    P.act(c, K, "anaconda", 420 + 40 * P.ease(u), 1060, 0.75, "smug", 170 + b, who=None, t=t, swim=True, flip=True)
    P.front_water(K, 1070, WATER)(c, t, 70 + b)
    if 0.2 < u < 0.7:
        P.boom(c, K, "OLHOS E NARIZ", 420, 820, 50, -0.04, GREEN)
        P.boom(c, K, "NO TOPO", 420, 880, 50, -0.04, GREEN)
    if u > 0.6:
        score(c, K, 1, 1, t)


def s_round3(c, t, u, dt, b, K):
    """Real life, Pantanal 2025: the jaguar on the bank, proud, next to a photo frame of the record."""
    P.act(c, K, "jaguar", 260, 1250, 0.86, "proud", 120 + b, t=t)
    q = P.back_out((dt - 0.3) / 0.4)
    if q > 0:
        c.save(); c.translate(500, 760); c.rotate(0.06); c.scale(q, q)
        shape(c, [(-170, -150), (170, -150), (170, 170), (-170, 170)], (1, 1, 0.98), 4, 460 + b)
        c.set_source_rgb(0.52, 0.66, 0.5); c.rectangle(-145, -125, 290, 220); c.fill()
        K.text(c, "PANTANAL", 0, -40, 46, (1, 1, 1)); K.text(c, "OUT/2025", 0, 20, 46, (1, 1, 1))
        K.text(c, "a onça Âmbar venceu", 0, 138, 28, INK)
        c.restore(); c.new_path()
    if u > 0.55:
        score(c, K, 2, 1, t)


def s_nap(c, t, u, dt, b, K):
    """The sucuri climbs back to her branch to sulk."""
    branch(c, b, y=420, x1=640)
    q = P.ease(min(1, dt / 1.2))
    P.act(c, K, "anaconda", 300, 1250 - 260 * q, 0.8, "scared", 170 + b, who="anaconda", t=t, rise=1.0 - 0.6 * q)
    P.act(c, K, "jaguar", 600, 1250, 0.45, "smug", 120 + b, t=t, flip=True)


def ov_lunch(c, t, dt, b, K):
    """Zeca's lunch box falls from the top of the frame: TUM."""
    q = min(1, max(0, (dt - 0.3) / 0.45))
    y = 200 + 800 * q * q
    lunchbox(c, 560, y, 0.7, 470 + b, rot=0.3 * (1 - q))
    if q >= 1 and dt < 2.2:
        P.boom(c, K, "TUM!", 560, 820, 80, 0.1)
    K.C_tears(c, t, b)


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["ONÇA vs SUCURI", "quem venceria?"],
    "verdict": ["PLACAR: ONÇA 2 x 1 SUCURI", "(no rio fundo, a vantagem é dela)"],
    "next": ["PLACAR FINAL: ONÇA 2 x 1", "em terra, onça; no rio fundo, sucuri"],
    "overlays": {"smith": ov_smith, "lunch": ov_lunch},
    "cards": [
        {"title": "PESO", "rows": [("Sucuri-verde (até)", "250 kg", 0.56, GREEN), ("Onça do Pantanal (macho, média)", "100 kg", 0.22, GOLD)]},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_lunch},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "pantanal", "fn": s_big, "card": 0, "card_at": 0.3},
        {"k": "play", "hab": "pantanal", "fn": s_gulp, "shake": 4},
        {"k": "hoot", "moods": ["curious", "nervous"], "ov": "smith"},
        {"k": "play", "hab": "pantanal", "fn": s_menu},
        {"k": "zipx", "moods": ["neutral", "shout"], "shake": 8},
        {"k": "play", "hab": "pantanal", "fn": s_round1, "shake": 5},
        {"k": "play", "hab": "pantanal", "fn": s_round2},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_round3},
        {"k": "play", "hab": "pantanal_dusk", "fn": s_nap},
        {"k": "zip", "moods": ["neutral", "nervous"], "ov": "lunch"},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

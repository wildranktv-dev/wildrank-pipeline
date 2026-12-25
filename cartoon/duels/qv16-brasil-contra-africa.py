"""Direction for qv16-brasil-contra-africa (Quem Venceria? #16, 28/12/2026 18:02; teste "Brasil contra o mundo", aprovado
pelo dono 21/12 17:31, exp: brasil-x-mundo; ler em 30/12). Tela dividida o tempo todo: Pantanal (BRASIL) à esquerda,
savana (ÁFRICA) à direita, placar no meio. Abre com PROVOCAÇÃO (o qv15 abriu com susto): a onça encosta o focinho no
leão na linha do meio, "Rei da selva? Aqui é o BRASIL, leão." Cinco rodadas, cada uma com número e fonte no cartão:
(1) mordida pelo tamanho, índice BFQ: onça 137 x leão 112 (Wroe et al. 2005) -> Brasil; (2) cobra mais pesada:
sucuri-verde até ~250 kg (Smithsonian) x píton-africana ~44-55 kg de média (ADW) -> Brasil; (3) jacaré-açu (passa de
5 m nos machos muito velhos) x crocodilo-do-nilo (máximo registrado 5 m) -> EMPATE; (4) turma: clã de hienas-malhadas
de 8 a 80 (San Diego Zoo) x grupos de ariranha de 2 a 20 -> África; (5) altura: avestruz ~2 m em média (Natural History
Museum) x ema até ~1,70 m (ADW) -> África. Placar 2 x 2 (+1 empate). Final: o Corujão fala com o público (a única fala
ao público entre qv14-qv16): contra qual continente o Brasil joga na próxima. Gag nova: o Zeca de torcedor, "juiz
ladrão!" no empate (só letreiro). 25/12: as falas "Dois a zero. Pode ANOTAR." (sucuri) e "EMPATE?! Juiz LADRÃO!" (Zeca)
foram cortadas do áudio já pago (sem TTS novo) para o episódio caber em 45-55 s; s_note e s_ref saíram."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import ell, line, shape, smooth, INK  # noqa: E402

GREEN, GOLD, AFR = (0.12, 0.5, 0.22), (0.85, 0.65, 0.1), (0.7, 0.36, 0.1)
SCORE = [(0, 0), (0, 0), (0, 0), (1, 0), (2, 0), (2, 0), (2, 1), (2, 2), (2, 2), (2, 2)]


def split_bg(c, K, t, b):
    """Right half = African savanna clipped over the Pantanal (drawn by the shot's 'hab'); a paper line in the middle."""
    c.save(); c.new_path(); c.move_to(372, 0); c.line_to(K.W, 0); c.line_to(K.W, K.H); c.line_to(348, K.H); c.close_path(); c.clip()
    P.HABS["savanna"](K)(c, t, 80 + b)
    c.restore(); c.new_path()
    line(c, [(372, 560), (348, K.H)], 12, 90 + b, (0.98, 0.95, 0.85))


def board(c, K, i, dt, b, y=600):
    """Scoreboard BRASIL x ÁFRICA; the number that just changed pops."""
    br, af = SCORE[i]
    pbr, paf = SCORE[i - 1] if i else (0, 0)
    c.set_source_rgba(0.12, 0.12, 0.14, 0.92); c.rectangle(90, y - 48, K.W - 180, 92); c.fill()
    K.text(c, "BRASIL", 185, y + 12, 34, (1, 0.85, 0.3))
    K.text(c, "ÁFRICA", K.W - 185, y + 12, 34, (1, 0.7, 0.45))
    for val, old, x in ((br, pbr, 318), (af, paf, K.W - 318)):
        q = 1 + 0.5 * max(0.0, 1 - abs(dt - 0.6) / 0.3) if val != old else 1
        K.text(c, str(val), x, y + 16, int(52 * q), (1, 1, 1))
    K.text(c, "x", K.W / 2, y + 12, 34, (0.8, 0.8, 0.8))


def rnd(c, K, n, txt):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.95); c.rectangle(0, 662, K.W, 64); c.fill()
    K.text(c, f"RODADA {n}: {txt}", K.W / 2, 708, 38, P.RED)


def result(c, K, dt, txt, col, x, y=900):
    q = P.back_out((dt - 2.4) / 0.35)
    if q > 0:
        c.save(); c.translate(x, y); c.scale(q, q); c.rotate(-0.1)
        line(c, [(-150, -48), (150, -48), (150, 40), (-150, 40)], 7, 501, col, closed=True)
        K.text(c, txt, 0, 18, 50, col)
        c.restore(); c.new_path()


def s_open(c, t, u, dt, b, K):
    """Frame 1: the jaguar steps up to the middle line and pushes its nose at the lion; BRASIL vs ÁFRICA big."""
    split_bg(c, K, t, b)
    q = P.back_out(min(1.0, dt / 0.6))
    P.act(c, K, "lion", 560, 1250, 0.62, "angry", 120 + b, flip=True)
    P.act(c, K, "jaguar", 70 + 90 * q, 1250, 0.62, "angry", 130 + b, who="jaguar", rot=-0.05 * q)
    P.versus(c, K, "BRASIL", "ÁFRICA", GREEN, AFR, t)


def s_fan(c, t, u, dt, b, K):
    """Zeca the supporter: foam finger, jumping, shouting 5 x 0; the empty scoreboard."""
    split_bg(c, K, t, b)
    board(c, K, 1, dt, b)
    a = dt * 9
    P.act(c, K, "gecko", 360, 1250 - 40 * abs(math.sin(a)), 1.0, "shout", 150 + b, who="zip", rot=0.1 * math.sin(a))
    shape(c, [(470, 1000 - 40 * abs(math.sin(a))), (540, 1000 - 40 * abs(math.sin(a))), (530, 860 - 40 * abs(math.sin(a))), (480, 860 - 40 * abs(math.sin(a)))], (0.15, 0.6, 0.25), 3, 300 + b)
    K.text(c, "5x0", 505, 960 - 40 * abs(math.sin(a)), 30, (1, 0.9, 0.3))


def s_bite(c, t, u, dt, b, K):
    """Round 1: both cats open their jaws wide at the same time (bite!), the jaguar's wider."""
    split_bg(c, K, t, b)
    board(c, K, 2, dt, b)
    rnd(c, K, 1, "MORDIDA")
    snap = 1.0 if (dt % 1.0) < 0.5 else None
    P.act(c, K, "jaguar", 180, 1250, 0.55, "angry", 130 + b)
    P.act(c, K, "lion", 540, 1250, 0.55, "angry", 120 + b, flip=True)
    if snap:
        P.boom(c, K, "NHAC!", 180, 1000, 54, -0.1, GREEN)
    result(c, K, dt, "BRASIL!", GREEN, 180)


def s_snake(c, t, u, dt, b, K):
    """Round 2: the sucuri and the African rock python on scales; the sucuri's side sinks."""
    split_bg(c, K, t, b)
    board(c, K, 3, dt, b)
    rnd(c, K, 2, "COBRA MAIS PESADA")
    tilt = 60 * P.ease(min(1.0, dt / 1.2))
    for x, dy in ((180, tilt), (540, -tilt)):
        shape(c, [(x - 130, 1170 + dy), (x + 130, 1170 + dy), (x + 110, 1195 + dy), (x - 110, 1195 + dy)], (0.7, 0.7, 0.72), 3, 310 + b + x)
    line(c, [(180, 1170 + tilt), (540, 1170 - tilt)], 8, 320 + b, (0.4, 0.4, 0.42))
    P.act(c, K, "anaconda", 180, 1170 + tilt, 0.5, "smug", 170 + b, t=t, rise=0.4)
    P.act(c, K, "python_af", 540, 1170 - tilt, 0.32, "scared", 175 + b, t=t, rise=0.3)
    result(c, K, dt, "BRASIL!", GREEN, 180)


def s_note(c, t, u, dt, b, K):
    """The sucuri rises tall, smug, talking; the board shows 2 x 0 big."""
    split_bg(c, K, t, b)
    board(c, K, 4, dt, b)
    q = P.back_out(min(1.0, dt / 0.5))
    P.act(c, K, "anaconda", 200, 1250, 0.75, "smug", 170 + b, who="anaconda", t=t, rise=0.4 + 0.5 * q)
    P.act(c, K, "python_af", 560, 1250, 0.42, "scared", 175 + b, t=t, rise=0.2)


def s_croc(c, t, u, dt, b, K):
    """Round 3: the jacaré-açu and the Nile crocodile lie nose to nose along a tape: both pass 5 m -> EMPATE."""
    split_bg(c, K, t, b)
    board(c, K, 4, dt, b)
    rnd(c, K, 3, "O MAIOR RÉPTIL")
    P.act(c, K, "caiman", 230, 1060, 0.55, "smug", 180 + b, t=t, kind="gator")
    P.act(c, K, "amcroc", 490, 1220, 0.55, "smug", 185 + b, t=t, flip=True)
    shape(c, [(20, 1245), (700, 1245), (700, 1270), (20, 1270)], (0.98, 0.85, 0.3), 2.4, 330 + b)
    result(c, K, dt, "EMPATE", INK, 360, 935)
    if dt > 3.4:  # Zeca's "juiz ladrão!" as a sign only (the spoken line was cut to keep 45-55 s)
        P.act(c, K, "gecko", 620, 1250, 0.45, "shout", 150 + b, rot=0.1 * math.sin(dt * 14))
        P.boom(c, K, "JUIZ LADRÃO!", 360, 848, 46, 0.03, P.RED)


def s_ref(c, t, u, dt, b, K):
    """Zeca, furious, waves his arms at a referee's whistle sign; red card flashes."""
    split_bg(c, K, t, b)
    board(c, K, 6, dt, b)
    a = dt * 14
    P.act(c, K, "gecko", 360, 1250, 1.1, "shout", 150 + b, who="zip", rot=0.12 * math.sin(a))
    if (dt * 3) % 1 < 0.6:
        shape(c, [(540, 860), (620, 860), (620, 970), (540, 970)], (0.9, 0.15, 0.12), 3, 340 + b)
    P.boom(c, K, "JUIZ LADRÃO!", 360, 820, 56, 0.05, P.RED)


def s_clan(c, t, u, dt, b, K):
    """Round 4: the hyena clan pours in on the right (many small hyenas), the big one laughs and talks."""
    split_bg(c, K, t, b)
    board(c, K, 5, dt, b)
    rnd(c, K, 4, "A MAIOR TURMA")
    n = int(14 * P.ease(min(1.0, dt / 1.5)))
    for k in range(n):
        P.act(c, K, "hyena", 420 + (k % 5) * 66, 930 + (k // 5) * 60, 0.18, "smug", 190 + b + k, flip=True)
    P.act(c, K, "hyena", 560, 1250, 0.45, "laugh", 190 + b, who="hyena", flip=True)
    P.act(c, K, "otter", 170, 1250, 0.4, "scared", 200 + b)


def s_otters(c, t, u, dt, b, K):
    """The giant otters line up on the left (a family), the big one sighs and talks; card: 80 x 20."""
    split_bg(c, K, t, b)
    board(c, K, 6, dt, b)
    for k in range(5):
        P.act(c, K, "otter", 60 + k * 60, 1050 + 10 * (k % 2), 0.2, "calm", 210 + b + k)
    P.act(c, K, "otter", 180, 1250, 0.45, "calm", 200 + b, who="otter")
    for k in range(8):
        P.act(c, K, "hyena", 430 + (k % 4) * 74, 1080 + (k // 4) * 80, 0.22, "smug", 190 + b + k, flip=True)
    result(c, K, dt, "ÁFRICA!", AFR, 540)


def s_tall(c, t, u, dt, b, K):
    """Round 5: the ostrich and the rhea back to back under a height ruler; the ostrich's head goes higher."""
    split_bg(c, K, t, b)
    board(c, K, 7, dt, b)
    rnd(c, K, 5, "A AVE MAIS ALTA")
    P.act(c, K, "ratite", 210, 1250, 0.62, "smug", 220 + b)
    P.act(c, K, "ratite", 520, 1250, 0.62, "proud", 230 + b, kind="avestruz", flip=True)
    result(c, K, dt, "ÁFRICA!", AFR, 540)


def s_tie(c, t, u, dt, b, K):
    """Zeca crying in front of the board 2 x 2; the jaguar and the lion shrug on both sides."""
    split_bg(c, K, t, b)
    board(c, K, 8, dt, b)
    P.act(c, K, "jaguar", 110, 1250, 0.4, "puzzled", 130 + b)
    P.act(c, K, "lion", 610, 1250, 0.4, "puzzled", 120 + b, flip=True)
    P.act(c, K, "gecko", 360, 1250, 0.95, "nervous", 150 + b, who="zip")
    for k in range(4):
        yy = 900 + ((t * 300 + k * 70) % 260)
        shape(c, ell(320 + 80 * (k % 2), yy, 10, 16, 10), (0.5, 0.75, 1), 1.5, 350 + k)


def ov_next(c, t, dt, b, K):
    """The Corujão asks the audience: three continent cards pop in, one by one."""
    names = (("ÁSIA", (0.7, 0.2, 0.2)), ("AMÉRICA DO NORTE", (0.2, 0.35, 0.65)), ("OCEANIA", (0.15, 0.5, 0.5)))
    for k, (nm, col) in enumerate(names):
        q = P.back_out((dt - 0.5 - 0.4 * k) / 0.3)
        if q <= 0:
            continue
        c.save(); c.translate(360, 380 + 96 * k); c.scale(q, q)
        c.set_source_rgb(0.98, 0.95, 0.85); c.rectangle(-330, -44, 660, 88); c.fill()
        line(c, [(-330, -44), (330, -44), (330, 44), (-330, 44)], 4, 520 + k + b, col, closed=True)
        K.text(c, nm + "?", 0, 14, 42, col)
        c.restore(); c.new_path()


CFG = {
    "sign": "duel", "draw": "jaguar", "hab": "pantanal", "animal": "jaguar", "title": ["BRASIL x ÁFRICA", "cinco rodadas"],
    "verdict": ["BRASIL 2 x 2 ÁFRICA", "e um empate no meio"],
    "next": ["BRASIL 2 x 2 ÁFRICA", "o desempate é seu: qual continente vem agora?"],
    "overlays": {"next": ov_next},
    "cards": [
        {"title": "MORDIDA PRO TAMANHO", "rows": [("Onça (índice BFQ)", "137", 1.0, GREEN), ("Leão", "112", 0.82, AFR)]},
        {"title": "PESO", "rows": [("Sucuri-verde (até)", "~250 kg", 1.0, GREEN), ("Píton-africana (média)", "~50 kg", 0.2, AFR)]},
        {"title": "MAIORES JÁ MEDIDOS", "rows": [("Jacaré-açu", "+5 m", 1.0, GREEN), ("Crocodilo-do-nilo", "5 m", 0.98, AFR)]},
        {"title": "TAMANHO DO GRUPO", "rows": [("Ariranhas (até)", "~20", 0.25, GREEN), ("Hienas-malhadas (até)", "~80", 1.0, AFR)]},
        {"title": "ALTURA", "rows": [("Ema (até)", "~1,70 m", 0.85, GREEN), ("Avestruz (média)", "~2 m", 1.0, AFR)]},
    ],
    "shots": [
        {"k": "play", "hab": "pantanal", "fn": s_open},
        {"k": "play", "hab": "pantanal", "fn": s_fan, "shake": 4},
        {"k": "play", "hab": "pantanal", "fn": s_bite, "card": 0, "card_at": 0.4},
        {"k": "play", "hab": "pantanal", "fn": s_snake, "card": 1, "card_at": 0.4},
        {"k": "play", "hab": "pantanal", "fn": s_croc, "card": 2, "card_at": 0.35},
        {"k": "play", "hab": "pantanal", "fn": s_clan},
        {"k": "play", "hab": "pantanal", "fn": s_otters, "card": 3, "card_at": 0.25},
        {"k": "play", "hab": "pantanal", "fn": s_tall, "card": 4, "card_at": 0.45},
        {"k": "play", "hab": "pantanal", "fn": s_tie},
        {"k": "hoot", "moods": ["curious", "nervous"], "ov": "next"},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 8, ())

"""Direction for qv20-coral-verdadeira-ou-falsa (Quem Venceria? #20, 30/12/2026 18:02). Formato "qual é o bicho?", papel
do Zeca "escolhe-o-publico" (ele chuta e pergunta a quem assiste, dentro da história; última fala ao público foi no qv16).
Curiosidade: "Uma é coral-verdadeira, a outra é inofensiva: qual é qual?", respondida só na penúltima fala, junto com a
regra de segurança (viu coral, se afasta: Instituto Butantan via National Geographic Brasil). Abre com PROVOCAÇÃO entre as
duas cobras (qv19 abriu com susto): as DUAS dizem que são a falsa. Fatos: a olho nu não dá para diferenciar, a falsa
imita as cores e os anéis (Butantan, NatGeo Brasil 2024); um rapaz de 28 anos foi picado num acampamento por uma
Micrurus corallinus que acharam que não era venenosa, tomou soro e se recuperou (J. Venom. Anim. Toxins incl. Trop. Dis.,
2018); picadas de coral são menos de 1% dos casos notificados no Brasil (mesmo artigo). Nada de ensinar a pegar ou a
identificar para manusear: a mensagem é "não toque em nenhuma". Final: a verdadeira repete a primeira fala (loop).
Sem onça, sem lanche, sem aposta."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import powers_common as P  # noqa: E402
from design_b import line, shape  # noqa: E402

GREEN = (0.16, 0.4, 0.2)
LX, RX, Y = 185, 515, 1150  # left = falsa, right = verdadeira (drawn almost the same on purpose)


def corals(c, K, t, b, rise_l=1.0, rise_r=1.0, el="smug", er="sneaky", flick_r=0.0, s=0.72):
    P.act(c, K, "coral", LX, Y, s, el, 200 + b, who="falsa", kind="falsa", rise=rise_l, t=t)
    P.act(c, K, "coral", RX, Y + 20, s, er, 300 + b, who="verdadeira", kind="verdadeira", rise=rise_r, flick=flick_r, t=t)


def leaves(c, K, t, b, y=1180):
    for k in range(9):
        x = k * 90 - 20
        shape(c, [(x, y + 40), (x + 50, y - 30 + 8 * math.sin(t + k)), (x + 110, y + 40)], (0.3, 0.55, 0.22) if k % 2 else (0.42, 0.62, 0.26), 2.4, 400 + k + b)


def big_q(c, K):
    c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(0, 290, K.W, 230); c.fill()
    K.text(c, "UMA É VENENOSA.", K.W / 2, 370, 64, P.RED)
    K.text(c, "QUAL É?", K.W / 2, 460, 84, GREEN)


def s_open(c, t, u, dt, b, K):
    """Frame 1: the two corals side by side on the forest floor; the right one leans in, tongue flicking, sweet-talking."""
    corals(c, K, t, b, 0.6, 0.9 + 0.1 * math.sin(t * 3), "calm", "sneaky", flick_r=(t * 2) % 1)
    leaves(c, K, t, b)
    big_q(c, K)


def s_offended(c, t, u, dt, b, K):
    """The left one shoots up (overshoot) offended and shouts; the right one pulls back."""
    q = P.back_out(min(1.0, dt / 0.5))
    corals(c, K, t, b, 0.4 + 0.7 * q, 0.7, "angry", "smug")
    leaves(c, K, t, b)
    if dt > 0.4:
        P.boom(c, K, "MENTIRA!", 250, 700, 80, -0.06, P.RED)


def s_rings(c, t, u, dt, b, K):
    """Close on the two bodies, zoomed: arrows say 'mesmas cores'; the card."""
    corals(c, K, t, b, 0.5, 0.5, "smug", "smug", s=0.8)
    for x in (LX, RX):
        line(c, [(x, 760), (x, 1000)], 6, 500 + b + x, P.RED)
        shape(c, [(x - 16, 980), (x + 16, 980), (x, 1010)], P.RED, 2, 501 + b + x)
    P.boom(c, K, "MESMAS CORES?", K.W / 2, 730, 56, -0.03, P.RED)


def s_tiptoe(c, t, u, dt, b, K):
    """Zeca tiptoes toward the corals, bending in with a magnifying glass."""
    corals(c, K, t, b, 0.6, 0.6, "smug", "sneaky")
    leaves(c, K, t, b)
    x = 700 - 150 * P.ease(u)
    P.act(c, K, "gecko", x, 1260, 0.55, "nervous", 150 + b, who="zip", rot=-0.15)
    c.new_path(); c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(6); c.arc(x - 90, 1060, 34, 0, 7); c.stroke()


def s_stop(c, t, u, dt, b, K):
    """A big 'NÃO!' freezes Zeca mid-step (squash); the corals duck; the real case card."""
    corals(c, K, t, b, 0.3, 0.3, "scared", "scared")
    leaves(c, K, t, b)
    P.act(c, K, "gecko", 600, 1260, 0.55, "shout", 150 + b, sq=0.15 if dt < 0.3 else 0.0, rot=0.12)
    P.boom(c, K, "NÃO!", K.W / 2, 760, 120, 0.05, P.RED)


def s_hide(c, t, u, dt, b, K):
    """The corals sink into the leaf litter (rise -> 0); only the heads peek out."""
    r = max(0.0, 0.6 - 0.6 * P.ease(u))
    corals(c, K, t, b, r, r, "calm", "smug")
    leaves(c, K, t, b, 1150)


def s_reveal(c, t, u, dt, b, K):
    """Answer: labels drop over each snake (overshoot): FALSA (left), VERDADEIRA (right); then the safety card."""
    corals(c, K, t, b, 0.7, 0.7, "calm", "sneaky")
    leaves(c, K, t, b)
    q = P.back_out(min(1.0, dt / 0.5))
    for x, txt, col in ((LX + 20, "FALSA", (0.2, 0.45, 0.2)), (RX + 10, "VERDADEIRA", P.RED)):
        y = 820 * q
        c.set_source_rgba(0.98, 0.95, 0.85, 0.96); c.rectangle(x - 150, y - 50, 300, 70); c.fill()
        K.text(c, txt, x, y, 40 if len(txt) > 6 else 48, col)


def s_end(c, t, u, dt, b, K):
    """Loop: Zeca far in the back, watching from a safe distance; the right coral leans in and whispers the first line."""
    P.act(c, K, "gecko", 110, 950, 0.3, "nervous", 150 + b)
    corals(c, K, t, b, 0.4, 1.0, "calm", "sneaky", flick_r=(t * 2) % 1)
    leaves(c, K, t, b)


CFG = {
    "sign": "duel", "draw": "coral", "hab": "rainforest", "animal": "verdadeira", "title": ["UMA É VENENOSA", "qual é?"],
    "verdict": ["VIU CORAL?", "se afasta"],
    "next": ["NA DÚVIDA, NÃO TOQUE", "em nenhuma cobra"],
    "overlays": {},
    "cards": [
        {"title": "A OLHO NU NÃO DÁ", "big": "A FALSA IMITA", "small": "Instituto Butantan, via National Geographic Brasil"},
        {"title": "RAPAZ PICADO NUM ACAMPAMENTO", "big": "ACHARAM QUE ERA FALSA", "small": "tomou soro e se recuperou (J. Venom. Anim. Toxins, 2018)"},
        {"title": "PICADAS DE CORAL NO BRASIL", "big": "MENOS DE 1%", "small": "dos casos notificados (J. Venom. Anim. Toxins, 2018)"},
        {"title": "VIU UMA CORAL?", "big": "SE AFASTE", "small": "e avise as autoridades locais (Instituto Butantan)"},
    ],
    "shots": [
        {"k": "play", "fn": s_open},
        {"k": "play", "fn": s_offended, "shake": 6},
        {"k": "hoot", "moods": ["curious", "nervous"]},
        {"k": "zipx", "moods": ["neutral", "excited"]},
        {"k": "play", "fn": s_rings, "card": 0, "card_at": 0.45},
        {"k": "play", "fn": s_tiptoe},
        {"k": "play", "fn": s_stop, "shake": 8, "card": 1, "card_at": 0.35},
        {"k": "zip", "moods": ["sad", "nervous"]},
        {"k": "play", "fn": s_hide, "card": 2, "card_at": 0.3},
        {"k": "play", "fn": s_hide},
        {"k": "play", "fn": s_reveal, "card": 3, "card_at": 0.55},
        {"k": "play", "fn": s_end},
    ],
}


def build_shots(tl, K):
    CFG["lib"] = K.DU
    return P.build(tl, K, CFG)


def sfx(tl, K):
    return P.sfx(tl, K, 10, ())

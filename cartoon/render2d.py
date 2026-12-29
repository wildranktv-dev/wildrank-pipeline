#!/usr/bin/env python3
"""Geladeira da Vó production renderer, style A v2 (approved by the owner 11/12/2026).

Episode JSON + voices (timeline/mix from voices.py) -> vertical video with one camera per line, sets built in
depth, v2 characters (cartoon/design_b.py), lip-sync from the voice, squash and stretch, effects and sound design.

    python cartoon/render2d.py <episode.json> <timeline.json> <mix.wav> <out.mp4>

Shot direction ("decupagem") is automatic and can be overridden per line with "shot" (see cartoon/SHOTS.md).
"""
import json
import math
import sys
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import design_b as D  # noqa: E402
import music2d as MU  # noqa: E402
import design_cast as DC  # noqa: E402
import episode_v2 as E  # noqa: E402
import episode_fridge as FR  # noqa: E402
import scene_test as ST  # noqa: E402
from scene_test import Cam, lerp, ease  # noqa: E402

W, H, F, SR = E.W, E.H, 900.0, E.SR
TARGET_Y = 760          # where the subject's face lands on screen (captions live on top)
HUMANS = {"vo", "neto", "neta"}
E.FN.setdefault("neta", DC.neta)
# owner, 14/12/2026 ("está tudo aprovado"): the approved cast replaces the old neto and pote drawings
E.FN["neto"] = lambda c, x, yb, s, expr, seed: DC.C.neto3(c, x, yb, s * 0.85, expr, seed)
E.FN["pote"] = lambda c, x, yb, s, expr, seed: DC.pote_sorvete(c, x, yb, s, seed, mood=expr)
E.NAMES.setdefault("neta", "NETA")
# the rest of the approved cast (design_cast.ACTORS), ready to act: key in the episode JSON + voice in cast.json
_FN, _MOODS, _HUM = DC.production()
for _k, _f in _FN.items():
    E.FN.setdefault(_k, _f)
E.FN["mesa"] = DC.mesa  # prop for "cozinha": {"mesa": {"at": "mesa"}} + characters "at": "sobre_mesa"
HUMANS |= _HUM
for _k, _n in dict(peru="PERU", pudim="PUDIM", tv="TV", termica="GARRAFA TÉRMICA", tia="TIA", vizinha="VIZINHA", pave="PAVÊ", leite="LEITE",
                   manteiga="MANTEIGA", margarina="MARGARINA", vovo="VÔ", mae="MÃE", pai="PAI", maca="MAÇÃ", pao="PÃO", feijao="FEIJÃO",
                   celular="CELULAR", carregador="CARREGADOR", arroz="ARROZ", passa="UVA-PASSA",
                   sacola="SACOLA", chique="SACOLA CHIQUE", bolo="BOLO",
                   ventilador="VENTILADOR", panetone="PANETONE", liquidificador="LIQUIDIFICADOR",
                   pisca="PISCA-PISCA", tampa="TAMPA", guarda="GUARDA-ROUPA",
                   vomoderna="VÓ MODERNA", kiara="KIKI", peru2="PERU DA TIA", presente="PRESENTE").items():
    E.NAMES.setdefault(_k, _n)

# ---------------------------------------------------------------- moods
# universal moods -> each character's own drawn expressions
MOODS = {
    "ovo": dict(neutral="happy", happy="happy", excited="happy", sad="whisper", scared="panic", shout="panic", sneaky="whisper",
                sarcastic="whisper", nervous="panic", dramatic="panic", love="happy"),
    "pote": dict(neutral="sarcastic", happy="happy", excited="excited", sad="sad", scared="scared", shout="shout", sneaky="smirk",
                 sarcastic="sarcastic", nervous="nervous", dramatic="dramatic", love="happy"),
    "limao": dict(neutral="sarcastic", happy="sarcastic", excited="sarcastic", sad="nervous", scared="scared", shout="scared",
                  sneaky="sarcastic", sarcastic="sarcastic", nervous="nervous", dramatic="scared", love="sarcastic"),
    "tomate": dict(neutral="excited", happy="excited", excited="excited", sad="scared", scared="scared", shout="shout",
                   sneaky="excited", sarcastic="excited", nervous="scared", dramatic="shout", love="excited"),
    "garrafa": dict(neutral="proud", happy="proud", excited="dramatic", sad="dramatic", scared="scared", shout="scared",
                    sneaky="proud", sarcastic="proud", nervous="scared", dramatic="dramatic", love="proud"),
    "controle": dict(neutral="smug", happy="smug", excited="smug", sad="nervous", scared="scream", shout="scream", sneaky="smug",
                     sarcastic="smug", nervous="nervous", dramatic="scream", love="love", dead="dead"),
    "almofada": dict(neutral="whisper", happy="happy", excited="happy", sad="whisper", scared="gasp", shout="gasp", sneaky="whisper",
                     sarcastic="whisper", nervous="gasp", dramatic="gasp", love="happy"),
    "pilha": dict(neutral="heroic", happy="heroic", excited="heroic", sad="fallen", scared="panic", shout="panic", sneaky="heroic",
                  sarcastic="heroic", nervous="panic", dramatic="heroic", love="heroic", dead="fallen"),
    "vo": dict(neutral="sly", happy="laugh", excited="laugh", sad="stern", scared="stern", shout="stern", sneaky="sly",
               sarcastic="sly", nervous="stern", dramatic="stern", love="laugh"),
    "lata": dict(neutral="sad", happy="happy", excited="happy", sad="sad", scared="scared", shout="shout", sneaky="sarcastic",
                 sarcastic="sarcastic", nervous="nervous", dramatic="dramatic", love="happy", dead="sad"),
    "neta": dict(neutral="sly", happy="happy", excited="happy", sad="sad", scared="shout", shout="shout", sneaky="sly",
                 sarcastic="sly", nervous="sad", dramatic="shout", love="happy"),
    "neto": dict(neutral="bored", happy="happy", excited="happy", sad="sad", scared="shout", shout="shout", sneaky="sly",
                 sarcastic="sly", nervous="sad", dramatic="shout", love="happy"),
}
for _k, _m in _MOODS.items():
    MOODS.setdefault(_k, _m)
TONE_MOOD = [("shout", "shout"), ("scream", "shout"), ("panick", "shout"), ("offended", "shout"), ("gasp", "scared"),
             ("nervous", "nervous"), ("whisper", "sneaky"), ("mischiev", "sneaky"), ("sarcas", "sarcastic"), ("sigh", "sad"),
             ("disappoint", "sad"), ("cry", "sad"), ("dramatic", "dramatic"), ("laugh", "happy"), ("cheerful", "happy"),
             ("excited", "excited"), ("curious", "neutral")]
INTENSE = ("shout", "scream", "panick", "gasp", "offended")


def mood_of(tone):
    t = (tone or "").lower()
    for k, m in TONE_MOOD:
        if k in t:
            return m
    return "neutral"


def expr(name, mood):
    m = MOODS.get(name, {})
    return m.get(mood) or m.get("neutral") or mood


# ---------------------------------------------------------------- character sizes (measured once from the drawings)
_HPX = {}


def hpx(name):
    """Drawn height in px at s=1 (bounding box of the character at its neutral mood)."""
    if name not in _HPX:
        S = cairo.ImageSurface(cairo.FORMAT_A8, 900, 1300)
        c = cairo.Context(S)
        E.FN[name](c, 450, 1200, 1.0, expr(name, "neutral"), 1)
        a = np.frombuffer(S.get_data(), np.uint8).reshape(1300, S.get_stride())[:, :900]
        ys = np.where(a.max(axis=1) > 40)[0]
        _HPX[name] = float(1200 - ys.min()) if len(ys) else 300.0
    return _HPX[name]


SIZE = {"vo": 0.75, "neto": 0.72, "neta": 0.72, "controle": 0.5, "garrafa": 0.5, "pilha": 0.36,
        "tia": 0.72, "vizinha": 0.72, "vovo": 0.74, "mae": 0.76, "pai": 0.78, "peru": 0.62, "pudim": 0.6, "tv": 0.95, "termica": 0.5, "mesa": 1.0, "celular": 0.5, "carregador": 0.36,
        "arroz": 0.42, "passa": 0.5, "sacola": 0.62, "chique": 0.5, "porta": 1.35, "bolo": 0.62, "guarda": 0.95, "louca": 0.5}


# camera distance per character: wide-headed kids need a step back, wide flat objects a step closer
ZOOM = {"neto": 1.45, "neta": 1.2, "tia": 1.2, "vizinha": 1.2, "tv": 0.58, "peru": 0.72, "celular": 0.98, "leite": 0.78, "arroz": 0.85, "passa": 1.35, "sacola": 0.72, "bolo": 0.85, "chique": 0.9, "guarda": 0.36}
FACE_Y = {"guarda": 0.84}  # tall objects whose face is not in the middle


def size_of(name, cast):
    return cast.get(name, {}).get("size", SIZE.get(name, 0.47))


def world_h(name, size):
    return hpx(name) * E.K * size


# ---------------------------------------------------------------- scenes and places
SCENES = {
    "fridge": {"places": {"top_l": (-0.55, FR.TOP, FR.ZC), "top_c": (0.0, FR.TOP, FR.ZC), "top_r": (0.55, FR.TOP, FR.ZC),
                          "mid_l": (-0.72, FR.MID, FR.ZC), "mid_c": (0.08, FR.MID, FR.ZC), "mid_r": (0.8, FR.MID, FR.ZC),
                          "bot_l": (-0.6, 0.0, FR.ZC), "bot_c": (0.0, 0.0, FR.ZC), "bot_r": (0.6, 0.0, FR.ZC)},
               "order": ["mid_c", "mid_r", "mid_l", "top_l", "top_r", "bot_l", "bot_r", "top_c", "bot_c"],
               "wide": (0.0, 1.45, -0.3, 630), "zmax": FR.FRONT - 0.15},
    "sala": {"places": {"sofa_l": (-0.55, 0.45, 6.05), "sofa_c": (0.25, 0.45, 6.2), "sofa_r": (0.95, 0.45, 6.05),
                        "floor_l": (-0.75, 0.0, 4.3), "floor_c": (0.0, 0.0, 4.6), "floor_r": (1.0, 0.0, 5.0), "back": (-1.5, 0.0, 7.2),
                        "tv": (2.65, 0.45, 6.8)},  # over the set's TV stand
             "order": ["sofa_c", "sofa_l", "sofa_r", "floor_l", "floor_r", "floor_c", "back"],
             "wide": (0.0, 0.62, 0.6, 790), "zmax": 99},
    "cozinha": {"places": {"c": (1.0, 0.0, 7.6), "l": (-0.3, 0.0, 7.2), "r": (2.0, 0.0, 8.2), "front": (0.6, 0.0, 6.0),
                           "mesa": (0.9, 0.0, 6.9), "sobre_mesa": (0.75, 1.03, 6.85)},
                "order": ["c", "l", "r", "front"], "wide": (1.0, 1.3, 3.0, 640), "zmax": 99},
    # the vó's bedroom (22/12/2026): wardrobe against the wall ("c"), bed on the right, window on the left
    "quarto": {"places": {"c": (0.0, 0.0, 7.0), "l": (-1.0, 0.0, 5.6), "r": (1.0, 0.0, 5.7), "cama": (2.3, 0.62, 6.6), "front": (0.0, 0.0, 4.6)},
               "order": ["c", "l", "r", "front"], "wide": (0.0, 1.05, 1.6, 690), "zmax": 99},
}


def layout(ep):
    """Place every character of the episode: cast[name].at, else the scene's next free place. Humans who are
    not placed in the main scene live in the kitchen (cut to them when they speak)."""
    scene = ep.get("scene", "fridge")
    if scene not in SCENES:
        scene = "fridge"
    cast = {k: dict(v) for k, v in ep.get("cast", {}).items()}
    names = list(ep.get("characters", {}).keys())
    used = {v.get("at") for v in cast.values()}
    for n in names:
        if n not in E.FN:
            continue
        cast.setdefault(n, {})
        if cast[n].get("at"):
            continue
        if n in HUMANS and scene == "fridge":
            cast[n]["at"] = "cozinha:c" if "cozinha:c" not in used else "cozinha:l"
        else:
            free = [p for p in SCENES[scene]["order"] if p not in used]
            cast[n]["at"] = free[0] if free else SCENES[scene]["order"][0]
        used.add(cast[n]["at"])
    for n, v in cast.items():
        at = v["at"]
        sc, pl = (at.split(":", 1) if ":" in at else (scene, at))
        v["scene"], v["pos"] = sc, SCENES[sc]["places"][pl]
        if v.get("dx") or v.get("dy") or v.get("dz"):  # nudge from the named place (props, overlaps)
            v["pos"] = tuple(p + v.get(k, 0) for p, k in zip(v["pos"], ("dx", "dy", "dz")))
    return scene, cast


# ---------------------------------------------------------------- actions (owner, 16/12/2026: "as ações acontecem de verdade")
# A line (or event) may carry "acao": one dict or a list. "quem" defaults to the speaker. Staging persists across lines
# until another action changes it (someone hidden stays hidden, a held hand stays held until "soltar"/"flagra").
#   esconder {quem, atras}      hides behind atras; when he speaks he peeks out and talks from there
#   aparecer {quem}             leaves the hiding place / goes back home        (also: voltar)
#   segurar_mao {quem, com}     walks next to com, their arms meet in a clasp    soltar {quem}: both jump apart
#   abracar {quem, com}         hugs com (arms around)                            soltar ends it
#   ameacar {quem, alvo}        slides close, leans over alvo, alvo recoils scared
#   ir_ate {quem, alvo}         walks to an actor or a named place               apontar {quem, alvo}: arm points
#   entrar {quem, de: esquerda|direita}   slides in from off screen (invisible before)
#   sair {quem, para: esquerda|direita}   walks off screen (gone after)      levar {quem}: lifted out by a hand
#   pular / tremer / cair {quem}          one-line body action
#   luz {}  flash of light               flagra {}: flash + every held hand/hug lets go at once, everyone startled
#   apagar {} lights out
#   abrir / fechar {quem}       opens / closes the doors of a piece of furniture ("guarda"); stays until the other one
#   diminuir {quem, por}        "por" (vo | neto) leans in at the lower corner, reaches and takes a piece: the "bolo" gets smaller
MOVE_T = {"slide": 0.4, "walk": 0.7, "hop": 0.45, "jump": 0.38, "rise": 0.5, "fly": 0.42}


def _acts(it):
    a = it.get("acao") or []
    return [a] if isinstance(a, dict) else list(a)


def _wid(n, cast):
    return world_h(n, size_of(n, cast)) * 0.72


def action_state(ep, cast):
    st = {"pos": {n: tuple(a["pos"]) for n, a in cast.items()}, "hide": {}, "hold": {}, "gone": set(), "side": {}, "cut": {}}
    first = {}
    for l in ep.get("lines", []):
        for a in _acts(l):
            q = a.get("quem") or l.get("who")
            first.setdefault(q, a.get("tipo"))
    st["gone"] = {n for n, t in first.items() if t == "entrar" and n in cast}
    return st


def apply_actions(s, it, st, cast, scene):
    """Advance the staging state by this line's actions and store the per-shot motion in s."""
    p0, gone0 = dict(st["pos"]), set(st["gone"])
    how, anim, react, fx, two = {}, {}, {}, [], None
    home = {n: tuple(a["pos"]) for n, a in cast.items()}

    def beside(q, other, side=None):
        ox, oy, oz = st["pos"][other]
        if side is None:
            side = 1 if home[q][0] >= ox else -1
        return (ox + side * (_wid(q, cast) + _wid(other, cast)) * 0.5, oy, oz - 0.02)

    def release(n):
        m = st["hold"].pop(n, None)
        if m:
            st["hold"].pop(m[0], None)
            for k in (n, m[0]):
                st["pos"][k] = home[k]; how[k] = "jump"; react[k] = "scared"

    for a in _acts(it):
        tipo = a.get("tipo", "")
        q = a.get("quem") or it.get("who")
        o = a.get("atras") or a.get("com") or a.get("alvo")
        if q not in cast and tipo not in ("luz", "flagra", "apagar"):
            continue
        if tipo == "esconder" and o in cast:
            ox, oy, oz = st["pos"][o]
            sd = 1 if st["pos"][q][0] >= ox else -1
            st["side"][q] = sd
            st["pos"][q] = (ox + sd * 0.05, oy, oz + 0.32); st["hide"][q] = o; how[q] = "hop"; two = (q, o)
        elif tipo in ("aparecer", "voltar"):
            st["hide"].pop(q, None); release(q); st["pos"][q] = home[q]; how[q] = "hop"
        elif tipo in ("segurar_mao", "abracar") and o in cast:
            st["hide"].pop(q, None)
            st["pos"][q] = beside(q, o); how[q] = "slide"
            mode = "mao" if tipo == "segurar_mao" else "abraco"
            st["hold"][q] = (o, mode); st["hold"][o] = (q, mode if mode == "mao" else "abracado"); two = (q, o)
        elif tipo == "soltar":
            release(q)
        elif tipo == "ameacar" and o in cast:
            st["pos"][q] = beside(q, o); how[q] = "slide"; s.setdefault("threat", {})[q] = o
            react[o] = "scared"; two = (q, o)
        elif tipo == "ir_ate":
            if o in cast:
                st["pos"][q] = beside(q, o)
            elif o in SCENES[scene]["places"]:
                st["pos"][q] = SCENES[scene]["places"][o]
            how[q] = "walk"
        elif tipo == "apontar" and o in cast:
            s.setdefault("point", {})[q] = o
        elif tipo == "entrar":
            sd = -1 if a.get("de", "esquerda") == "esquerda" else 1
            x, y, z = st["pos"][q]
            p0[q] = (x + sd * 2.2, y, z); st["gone"].discard(q); how[q] = "slide"
        elif tipo == "sair":
            sd = -1 if a.get("para", "direita") == "esquerda" else 1
            x, y, z = st["pos"][q]
            release(q); st["pos"][q] = (x + sd * 2.4, y, z); st["gone"].add(q); how[q] = "walk"
        elif tipo == "levar":
            x, y, z = st["pos"][q]
            release(q); st["gone"].add(q); s["take"] = {"q": q, "who": a.get("por", "vo")}
        elif tipo == "diminuir":
            s["bite"] = {"q": q, "por": a.get("por", "neto"), "k0": st["cut"].get(q, 0)}
            st["cut"][q] = st["cut"].get(q, 0) + 1
        elif tipo in ("abrir", "fechar"):  # doors of a piece of furniture (the drawing reads "mood|1")
            st["cut"][q] = 1 if tipo == "abrir" else 0
            anim[q] = "shake" if tipo == "abrir" else anim.get(q)
        elif tipo in ("pular", "tremer", "cair"):
            anim[q] = {"pular": "jump", "tremer": "shake", "cair": "fall"}[tipo]
        elif tipo in ("luz", "flagra"):
            fx += ["flash", "light"]
            if tipo == "flagra":
                for n in list(st["hold"]):
                    release(n)
                for n in cast:
                    react.setdefault(n, "scared")
        elif tipo == "apagar":
            fx += ["dark"]
    for n, o in list(st["hide"].items()):  # what hid him was taken away: he is exposed where he stood
        if o in st["gone"]:
            st["hide"].pop(n); react.setdefault(n, "scared")
    s["mv"] = {n: (p0[n], st["pos"][n], how.get(n, "slide")) for n in cast}
    s["cut"] = dict(st["cut"])
    s["hide"] = dict(st["hide"]); s["hold"] = dict(st["hold"]); s["hide_side"] = dict(st["side"])
    s["gone"] = {n for n in cast if n in gone0 and n in st["gone"]}
    s["gone_end"] = set(st["gone"])
    if anim:
        s["anim"] = dict(s.get("anim", {}), **anim)
    if react:
        s["react"] = dict(s.get("react", {}), **react)
    if fx:
        s["fx"] = s.get("fx", []) + fx
    if two and "cam" not in (it.get("shot") or {}) and cast[two[0]]["scene"] == s["scene"]:
        s.update(cam="two", on=two[0], on2=two[1], move="still")
        s.pop("rays_at", None)


def staged(s, cast, n, t):
    """World position of actor n at time t of shot s + lean (rad) + squash, in the reference's language: a fast move
    with the body tilted into it (it arrives almost lying down and swings upright), a small overshoot that leans on
    whoever it arrives at, a squash on landing, then stillness."""
    p0, p1, how = s.get("mv", {}).get(n, (cast[n]["pos"], cast[n]["pos"], "slide"))
    if p0 == p1:
        return p1[0], p1[1], p1[2], 0.0, 0.0
    dist = math.dist(p0, p1)
    T = MOVE_T.get(how, 0.45) * (1.0 if how != "walk" else max(0.7, min(1.6, 0.4 + 0.35 * dist)))
    r = (t - s["t0"] - 0.05) / T
    d = 1 if p1[0] > p0[0] else -1
    if r <= 0:
        return p0[0], p0[1], p0[2], 0.0, 0.0
    if r < 1:
        q = 1 - (1 - r) ** 3  # fast start, soft stop
        X, Y, Z = (lerp(p0[k], p1[k], q) for k in range(3))
        if how == "walk":  # little hops, rocking side to side
            Y += abs(math.sin(math.pi * r * max(2, round(dist * 4)))) * 0.07
            return X, Y, Z, 0.16 * d + 0.12 * math.sin(math.pi * r * max(2, round(dist * 4))), 0.0
        if how in ("hop", "jump"):
            Y += (0.16 if how == "hop" else 0.24) * math.sin(math.pi * r)
            return X, Y, Z, 0.35 * d * (1 - r), -0.12 * math.sin(math.pi * r)
        if how == "rise":  # yanked out through the door
            return X, Y, Z, 0.9 * d * r, 0.0
        return X, Y, Z, 1.25 * d * (1 - r) ** 1.5, 0.0  # slide/fly: arrives tilted and swings upright
    post = (r - 1) * T
    lean = 0.16 * d * math.exp(-post * 5) * math.cos(post * 13)  # overshoot and settle
    sq = 0.2 * math.exp(-post * 11)
    return p1[0], p1[1], p1[2], lean, sq


def peek(s, cast, n, speaking):
    """A hidden actor shows a sliver beside what hides him; when he talks he leans out to talk from there."""
    o = s.get("hide", {}).get(n)
    if not o or o not in cast:
        return 0.0, 0.0
    sd = s.get("hide_side", {}).get(n, 1)
    k = 0.75 if speaking else 0.2
    return sd * k * _wid(o, cast), sd * (0.22 if speaking else 0.06)


# ---------------------------------------------------------------- automatic shot direction
def direct(ep, tl):
    """One shot per timeline item (line or event). A line's "shot" dict overrides any field."""
    scene, cast = layout(ep)
    shots, open_ = [], False
    prev_speaker = None
    stage = action_state(ep, cast)
    src = ep.get("lines", [])
    for i, it in enumerate(tl):
        if i < len(src):  # tone and shot hints come from the episode script (the timeline drops the tone)
            it = dict(src[i], **it)
            if "shot" in src[i] or "shot" in it:  # the script's current shot wins over a stale one in a reused timeline
                it["shot"] = src[i].get("shot", {})
            if "acao" in src[i] or "acao" in it:  # 19/12: same for actions (a reused timeline kept the old "acao")
                it["acao"] = src[i].get("acao", [])
        s = {"i": i, "t0": 0.0 if i == 0 else it["start"] - 0.1, "scene": scene, "fx": [], "react": {}, "anim": {}}
        if it.get("event"):
            ev = it["event"]
            if ev == "door":
                open_ = True
                nxt = [l.get("who") for l in src[i + 1:] if l.get("who") in HUMANS]
                s.update(cam="pov", move="still", fx=["door"], pov_who=it.get("who") or (nxt[0] if nxt else "vo"))
                if not it.get("stay_open"):
                    s["closes"] = True
            elif ev == "close":
                open_ = False
                s.update(cam="wide", move="still", fx=["dark"])
            else:
                tgt = it.get("target")
                s.update(cam="medium" if tgt else "group", on=tgt, move="push", fx=["whoosh"])
                if ev == "turn":
                    s["react"] = {n: "scared" for n in cast}
                    s["look"] = tgt
        else:
            who, mood = it["who"], mood_of(it.get("tone", ""))
            s.update(on=who, mood=mood)
            home = cast.get(who, {}).get("scene", scene)
            intense = any(k in (it.get("tone") or "").lower() for k in INTENSE)
            if who in HUMANS and home != scene:
                if scene == "fridge" and open_:
                    s.update(cam="pov", move="still", fx=["door_open"])
                else:
                    s.update(scene=home, cam="medium" if len(shots) % 2 else "close", move="push")
            elif i == 0:
                s.update(cam="wide", move="push")
            elif intense:
                s.update(cam="xclose", move="still", fx=["shake"])
            elif mood == "dramatic":
                s.update(cam="low", move="push", fx=["rays"])
            elif mood == "sneaky":
                s.update(cam="close", move="push")
            elif prev_speaker and prev_speaker != who and len(shots) % 3 == 2 and cast.get(prev_speaker, {}).get("scene") == home:
                s.update(cam="two", on2=prev_speaker, move="pan")
            else:
                s.update(cam=["close", "medium", "high"][len(shots) % 3], move=["push", "pull", "push"][len(shots) % 3])
            if mood in ("excited", "happy") and who not in HUMANS:
                s["anim"] = {who: "jump"}
                if mood == "excited":
                    s["fx"] = s["fx"] + ["confetti"]
            if scene == "fridge" and open_:
                s["fx"] = s["fx"] + ["light"]
            prev_speaker = who
        apply_actions(s, it, stage, cast, scene)
        s.update(it.get("shot", {}))  # manual override from the episode JSON
        if s.get("closes"):
            open_ = False
        shots.append(s)
    return scene, cast, shots


# ---------------------------------------------------------------- cameras
def frame_cam(s, cast, u):
    sc = SCENES[s["scene"]]
    kind, mv = s.get("cam", "close"), s.get("move", "still")
    k_mv = {"push": lerp(1.12, 0.9, ease(u)), "pull": lerp(0.9, 1.12, ease(u)), "still": lerp(1.02, 0.98, u)}.get(mv, 1.0)
    if kind in ("wide", "group", "pov") or not s.get("on") or s.get("on") not in cast:
        X, Y, Z0, HZ = sc["wide"]
        if kind == "group" and s.get("scene") == "fridge":
            Z0 = 0.5
        if kind == "group" and s.get("scene") == "sala":
            Z0 = 1.6
        z0 = Z0 + (1 - k_mv) * 3.0
        return Cam(X + (0.15 * (u - 0.5) if mv == "pan" else 0), Y, HZ, z0)
    a = cast[s["on"]]
    X, Y, Z = a["pos"]
    hw = world_h(s["on"], size_of(s["on"], cast))
    human = s["on"] in HUMANS
    fy = Y + hw * (0.8 if human else FACE_Y.get(s["on"], 0.55))
    if human:
        fy = Y + hw * 0.78
        d = hw * {"close": 0.6, "medium": 0.95, "xclose": 0.42, "low": 0.75, "high": 0.8, "two": 0.9}.get(kind, 0.6)
    else:
        d = hw * 3.4 * {"close": 1.0, "medium": 1.8, "xclose": 0.62, "low": 0.95, "high": 1.3, "two": 1.0}.get(kind, 1.0)
    d *= ZOOM.get(s["on"], 1.0) * s.get("zoom", 1.0)
    if s.get("cut", {}).get(s["on"], 0) >= 3 and kind != "two":  # only a crumb left: get down to it
        fy = Y + hw * 0.17
        d *= 0.5
    cx = X
    if kind == "two" and s.get("on2") in cast:
        X2 = cast[s["on2"]]["pos"][0]
        cx = (X + X2) / 2
        d = max(d, (abs(X - X2) / 2 + 0.35) / 0.38)
    d *= k_mv
    if mv == "pan":
        cx += 0.12 * (u - 0.5) * d
    z0 = min(Z - d, sc["zmax"])
    d = Z - z0
    h = fy + {"low": -0.2 * d, "high": 0.3 * d}.get(kind, 0.0)
    hz = TARGET_Y - F * (h - fy) / d
    return Cam(cx, h, hz, z0)


# ---------------------------------------------------------------- per-frame shot builder
def build_one(ep, cast, s, j, shots, total_end):
    t_next = shots[j + 1]["t0"] if j + 1 < len(shots) else total_end + 2.0

    def fn(t, u, s=s, t_next=t_next):
        sc = s["scene"]
        now, final, squash = {}, {}, {}
        for n, a in cast.items():
            X, Y, Z, ln, sq = staged(s, cast, n, t)
            px, pl = peek(s, cast, n, n == s.get("on"))
            now[n] = (X + px, Y, Z, ln + pl)
            squash[n] = sq
            p1 = s.get("mv", {}).get(n, (None, a["pos"]))[1]
            final[n] = dict(a, pos=(p1[0] + px, p1[1], p1[2]))
        cam = frame_cam(s, final, u)
        acts = []
        for n, a in cast.items():
            if a["scene"] != sc or n not in E.FN:
                continue
            if s["i"] < a.get("from", 0):  # appears only from line N on (a reveal)
                continue
            if n in s.get("gone", ()) or n == s.get("take", {}).get("q"):
                continue
            X, Y, Z, mlean = now[n]
            mood = s.get("react", {}).get(n) or (s.get("mood") if n == s.get("on") else a.get("idle", "neutral"))
            anim = s.get("anim", {}).get(n)
            dy, lean, rot = 0.0, mlean, 0.0
            if anim == "jump":
                dy = abs(math.sin(t * 7)) * 0.12
            elif anim == "shake":
                lean = 0.06 * math.sin(t * 40)
            elif anim == "fall":
                rot = 1.4 * ease(min(1.0, u * 2))
            elif anim == "run_in":
                q = ease(min(1.0, u * 2.2))
                X = lerp(X + 1.4 * (1 if X >= 0 else -1), X, q)
                dy = abs(math.sin(t * 16)) * 0.05 * (q < 1)
            if s.get("look") and n != s["look"] and n in cast and s["look"] in cast:
                lean = 0.07 * (1 if cast[s["look"]]["pos"][0] > X else -1)
            extra = {"gy": None if a.get("hang") else Y, "sq": squash.get(n, 0.0)}
            h = world_h(n, size_of(n, cast))
            hold = s.get("hold", {}).get(n)
            def arrived(k):
                return math.dist(now[k][:3], s.get("mv", {}).get(k, (None, now[k][:3]))[1]) < 0.03
            if hold and hold[0] in now and cast[hold[0]]["scene"] == sc and arrived(n) and arrived(hold[0]):
                o = hold[0]; ox, oy, oz, _ = now[o]; oh = world_h(o, size_of(o, cast))
                sd = 1 if ox > X else -1
                if hold[1] == "mao":
                    extra["reach"] = {"side": sd, "pts": [hand_point(now, cast, n, o)], "max": 0.7}
                    lean += 0.1 * sd
                elif hold[1] == "abraco":
                    extra["reach"] = {"side": sd, "pts": [(ox - sd * 0.05 * oh, oy + 0.55 * oh, oz - 0.05)], "max": 0.8}
                    lean += 0.2 * sd
                else:  # the one being hugged leans into it too
                    lean += 0.12 * sd
            tgt = (s.get("point", {}).get(n) or s.get("threat", {}).get(n))
            if tgt in now:
                ox, oy, oz, _ = now[tgt]; oh = world_h(tgt, size_of(tgt, cast))
                sd = 1 if ox > X else -1
                threat = tgt == s.get("threat", {}).get(n)
                lunge = ease(max(0.0, min(1.0, (t - s["t0"] - 0.7) / 0.25)))  # holds, then the "bote"
                if not threat:
                    extra["reach"] = {"side": sd, "pts": [(ox, oy + 0.7 * oh, oz)], "max": 0.3}
                lean += ((0.12 + 0.3 * lunge) if threat else 0.1) * sd
            for qn, tg in s.get("threat", {}).items():  # the victim cringes back when the lunge comes
                if tg == n and qn in now:
                    lunge = ease(max(0.0, min(1.0, (t - s["t0"] - 0.75) / 0.25)))
                    lean -= (0.05 + 0.22 * lunge) * (1 if now[qn][0] > X else -1)
                    extra["sq"] = extra.get("sq", 0.0) + 0.12 * lunge
            acts.append({"n": n, "X": X, "Y": Y + dy, "Z": Z, "size": size_of(n, cast), "expr": expr(n, mood),
                         "lean": lean + 0.015 * math.sin(t * 2.2 + X), "rot": rot, "extra": extra})
        ex = {"kitchen": sc == "cozinha", "sala": sc == "sala", "scene": sc, "fxl": s.get("fx", []), "u": u}
        fx = s.get("fx", [])
        if "shake" in fx:
            ex["shake"] = 10
        if "rays" in fx and s.get("on") in cast:
            X, Y, Z = cast[s["on"]]["pos"]
            ex["rays_at"] = (X, Y + world_h(s["on"], size_of(s["on"], cast)) * 0.6, Z)
        posts = []
        if sc == "fridge":
            posts.append(lambda c, t, b, cam=cam: FR.draw_trims(c, cam, 900 + 11 * b))
        bt = s.get("bite")
        if bt and bt["q"] in now:
            X, Y, Z, _ = now[bt["q"]]
            hq = world_h(bt["q"], size_of(bt["q"], cast))
            posts.append(lambda c, t, b, w=(X + 0.18 * hq, Y + 0.62 * hq, Z), cam=cam, t0=s["t0"], por=bt["por"]: bite_post(c, t - t0, cam, w, b, por))
        if "phone" in fx and s.get("on") in cast:
            posts.append(lambda c, t, b, cam=cam, a=cast[s["on"]], n=s["on"]: phone(c, t, b, cam, a, size_of(n, cast)))
        if "confetti" in fx:
            posts.append(lambda c, t, b: FR.confetti_post(c, t))
        done = set()
        for n, hold in s.get("hold", {}).items():  # the clasp where two hands meet
            if hold[1] == "mao" and n in now and hold[0] in now and cast[n]["scene"] == sc and frozenset((n, hold[0])) not in done:
                done.add(frozenset((n, hold[0])))
                if n in s.get("gone", ()) or hold[0] in s.get("gone", ()):
                    continue
                if any(math.dist(now[k][:3], s.get("mv", {}).get(k, (None, now[k][:3]))[1]) > 0.03 for k in (n, hold[0])):
                    continue
                hp = hand_point(now, cast, n, hold[0])
                posts.append(lambda c, t, b, hp=hp, cam=cam: clasp(c, cam, hp, b))
        tk = s.get("take")
        if tk and tk["q"] in now and tk["who"] in E.FN:
            q = tk["q"]; X, Y, Z, _ = now[q]
            sq_ = cam.scale(Z) * E.K * size_of(q, cast)
            x0, y0 = cam.p(X, Y, Z)
            posts.append(lambda c, t, b, q=q, x0=x0, y0=y0, sq_=sq_, who=tk["who"], t0=s["t0"]: take_post(c, t - t0, b, q, x0, y0, sq_, who))
        if "flash" in fx:
            posts.append(lambda c, t, b, t0=s["t0"]: flash(c, t - t0))
        if "door" in fx or "door_open" in fx:
            who = s.get("on") if s.get("on") in HUMANS else s.get("pov_who", "vo")
            rise = ease(min(1.0, u * 2.5)) if "door" in fx else 1.0
            if s.get("closes"):
                rise *= 1 - ease(max(0.0, (u - 0.85) / 0.15))
            mood = s.get("mood", "neutral") if s.get("on") in HUMANS else "neutral"
            posts.append(lambda c, t, b, rise=rise, who=who, mood=mood: pov_face(c, t, b, who, mood, rise))
            for a in acts:
                a["expr"] = expr(a["n"], "scared")
        elif "light" in fx:
            posts.append(lambda c, t, b: warm(c, 0.35))
        for a in acts:  # how much of it is left ("shout|2")
            k = s.get("cut", {}).get(a["n"], 0)
            if bt and bt["q"] == a["n"] and t - s["t0"] < BITE_T:
                k = bt["k0"]
            if k:
                a["expr"] = f'{a["expr"]}|{k}'
        if "dark" in fx:
            posts.append(lambda c, t, b, u=u: dark(c, 0.75 * math.sin(math.pi * min(1.0, u))))
        if posts:
            ex["post"] = lambda c, t, b, posts=posts: [p(c, t, b) for p in posts]
        return cam, acts, ex
    return fn


def hand_point(now, cast, a, b):
    ax, ay, az, _ = now[a]; bx, by, bz, _ = now[b]
    h = min(world_h(a, size_of(a, cast)), world_h(b, size_of(b, cast)))
    return ((ax + bx) / 2, min(ay, by) + 0.34 * h, min(az, bz) - 0.03)


def clasp(c, cam, w, boil):
    x, y = cam.p(*w)
    r = max(5.0, cam.scale(w[2]) * E.K * 0.47 * 15)
    D.shape(c, D.ell(x, y, r * 1.25, r, 14), (0.97, 0.95, 0.9), max(2.0, r * 0.28), 515 + boil)
    D.line(c, [(x - r * 0.3, y - r * 0.8), (x - r * 0.1, y + r * 0.8)], max(1.5, r * 0.2), 517 + boil)


def take_post(c, r, boil, q, x0, y0, sq_, who):
    """The vó peeks in at the lower corner of the open door (opposite side of the item), reaches across with her
    floral sleeve, grabs the item (it squeaks), pulls it to herself and goes down with it, out of the frame."""
    side = 1 if x0 >= W / 2 else -1
    up = ease(min(1.0, r / 0.3))
    down = ease(max(0.0, min(1.0, (r - 1.45) / 0.45)))
    lift = 520 * (up - down)                       # how far her head comes up into the frame
    S = 1.25
    vx, vyb = W / 2 - side * 210, H + 560 - lift   # her body, lower corner
    sh = (vx + side * 120, H - lift * 0.55 + 140)  # her shoulder on the item's side
    hpx_q = hpx(q) * sq_
    reach = ease(max(0.0, min(1.0, (r - 0.25) / 0.3)))
    pull = ease(max(0.0, min(1.0, (r - 0.75) / 0.5)))
    grab = r > 0.55
    k = 1.0 + 0.45 * pull
    ix = lerp(x0, vx + side * 230, pull)
    iy = lerp(y0, H - lift * 0.55 + 120, pull) if grab else y0
    sqz = 0.18 * math.exp(-max(0.0, r - 0.55) * 9) if grab else 0.0
    # 1) the vó (behind her own arm and what she holds)
    if lift > 1:
        spk, e = E.CUR_TALK
        D.TALK = min(1.0, e * 1.15) if spk == who else None
        E.FN[who](c, vx, vyb, S, expr(who, "happy"), 61 + boil)
        D.TALK = None
    # 2) the item
    spk, e = E.CUR_TALK
    D.TALK = min(1.0, e * 1.15) if spk == q else None
    c.save(); c.translate(ix, iy); c.scale(k * (1 + 0.6 * sqz), k * (1 - sqz)); c.rotate(-0.3 * side * math.sin(math.pi * pull)); c.translate(-ix, -iy)
    E.FN[q](c, ix, iy, sq_, expr(q, "scared" if grab else "neutral"), 71 + boil)
    c.restore(); D.TALK = None
    # 3) her sleeve and hand on top
    if lift > 1 and reach > 0:
        tx, ty = (x0, y0 - hpx_q * 0.5) if not grab else (ix, iy - hpx_q * k * 0.5)
        hx, hy = lerp(sh[0], tx, reach), lerp(sh[1], ty, reach)
        w_ = 40
        nx, ny = hx - sh[0], hy - sh[1]
        L = max(1.0, math.hypot(nx, ny)); px_, py_ = -ny / L * w_, nx / L * w_
        sleeve = [(sh[0] + px_ * 1.4, sh[1] + py_ * 1.4), (hx + px_ * 0.7, hy + py_ * 0.7), (hx - px_ * 0.7, hy - py_ * 0.7), (sh[0] - px_ * 1.4, sh[1] - py_ * 1.4)]
        D.shape(c, sleeve, (0.55, 0.62, 0.82), 4, 530 + boil)
        for j in range(6):
            f = (j + 0.5) / 6
            D.shape(c, D.ell(lerp(sh[0], hx, f) + px_ * 0.35 * math.sin(j * 2.1), lerp(sh[1], hy, f) + py_ * 0.35 * math.sin(j * 2.1), 6, 6, 8), (0.97, 0.95, 0.88), 1.5, 540 + j)
        D.shape(c, D.ell(hx, hy, 36, 27, 16), D.SK, 3.5, 550 + boil)
        for j in range(4):  # open fingers while reaching, wrapped around the item once she grabs it
            fx = hx - 33 + j * 22
            D.shape(c, D.ell(fx, hy + (24 if grab else -26), 9, 20, 10), D.SK, 3, 555 + j + boil)


def grab_hand(c, cam, w, boil):
    """The vó's hand (floral sleeve) coming from the top and holding what she takes."""
    x, y = cam.p(*w)
    r = max(20.0, cam.scale(w[2]) * 0.16)
    D.shape(c, [(x - r * 0.7, y - r * 0.4), (x - r * 0.5, -40), (x + r * 0.9, -40), (x + r * 0.7, y - r * 0.5)], (0.62, 0.68, 0.85), 3, 520 + boil)
    D.shape(c, D.ell(x, y, r * 0.95, r * 0.55, 18), D.SK, 3, 521 + boil)
    for k in range(4):
        fx = x - r * 0.75 + k * r * 0.5
        D.shape(c, D.ell(fx, y + r * 0.55, r * 0.2, r * 0.32, 12), D.SK, 2.5, 522 + k + boil)


BITE_T = 0.6  # the moment the hand leaves with the piece


def bite_post(c, r, cam, w, boil, por):
    """Whoever takes the piece is seen doing it: leans in at the lower corner, the arm reaches the cake and leaves with a piece."""
    x, y = cam.p(*w)
    side = 1 if x >= W / 2 - 40 else -1
    up = ease(min(1.0, r / 0.22)) * (1 - ease(max(0.0, min(1.0, (r - 0.9) / 0.35))))
    if up <= 0:
        return
    S, rise = (1.0, 470) if por == "vo" else (1.15, 430)
    vx, vyb = W / 2 - side * 235, H + 560 * S - rise * up
    D.TALK = None
    E.FN[por](c, vx, vyb, S, expr(por, "sneaky"), 61 + boil)
    reach = ease(max(0.0, min(1.0, (r - 0.18) / 0.3))) * (1 - 0.75 * ease(max(0.0, min(1.0, (r - BITE_T) / 0.4))))
    sx, sy = vx + side * 120, H + 110 - 60 * up
    hx, hy = lerp(sx, x, reach), lerp(sy, y, reach)
    nx, ny = hx - sx, hy - sy
    L = max(1.0, math.hypot(nx, ny)); px_, py_ = -ny / L * 30, nx / L * 30
    arm = lambda f0, f1, k0, k1: [(lerp(sx, hx, f0) + px_ * k0, lerp(sy, hy, f0) + py_ * k0), (lerp(sx, hx, f1) + px_ * k1, lerp(sy, hy, f1) + py_ * k1),  # noqa: E731
                                  (lerp(sx, hx, f1) - px_ * k1, lerp(sy, hy, f1) - py_ * k1), (lerp(sx, hx, f0) - px_ * k0, lerp(sy, hy, f0) - py_ * k0)]
    if por == "vo":
        D.shape(c, arm(0, 1, 1.4, 0.75), (0.55, 0.62, 0.82), 4, 530 + boil)
    else:
        D.shape(c, arm(0.3, 1, 0.7, 0.6), D.SK, 4, 530 + boil)
        D.shape(c, arm(0, 0.42, 1.35, 1.1), (0.97, 0.79, 0.3), 4, 531 + boil)
    if r >= BITE_T:  # the piece it took
        D.shape(c, [(hx - 34, hy - 78), (hx + 32, hy - 84), (hx + 36, hy - 4), (hx - 32, hy)], (0.93, 0.74, 0.42), 3.5, 540 + boil)
        D.line(c, [(hx - 32, hy - 42), (hx + 34, hy - 46)], 10, 541, (0.99, 0.95, 0.86), 0.3)
    D.shape(c, D.ell(hx, hy, 36, 27, 16), D.SK, 3.5, 550 + boil)
    for j in range(4):
        D.shape(c, D.ell(hx - 30 + j * 20, hy - 24, 9, 19, 10), D.SK, 3, 555 + j + boil)


def flash(c, dt):
    a = max(0.0, 0.85 * (1 - dt / 0.35))
    if a > 0:
        c.identity_matrix(); c.set_source_rgba(1, 0.98, 0.9, a); c.paint()


def build(ep, tl):
    scene, cast, shots = direct(ep, tl)
    FR.HIDE_PROPS = set(cast) | ({"leite"} if any(a.get("at") == "mid_l" for a in cast.values()) else set())
    total_end = tl[-1]["end"]
    out = []
    for j, s in enumerate(shots):
        out.append((s["t0"], build_one(ep, cast, s, j, shots, total_end)))
    # the "button": after the punchline, a reaction shot while the ending jingle plays
    star = ep.get("star") if ep.get("star") in cast else None
    if star and cast[star]["scene"] in SCENES:
        bmood = {"plano_falha": "sad", "confissao": "sad", "gancho": "scared", "loop": "shout"}.get(ep.get("ending"), "happy")
        bmood = ep.get("button_mood", bmood)
        bs = {"i": len(shots), "t0": total_end + 0.25, "scene": cast[star]["scene"], "cam": "xclose" if bmood != "happy" else "close",
              "on": star, "mood": bmood, "move": "push", "fx": ["confetti"] if bmood == "happy" else [],
              "react": {n: ("happy" if bmood == "happy" else "scared") for n in cast if n != star},
              "anim": {star: "jump"} if bmood == "happy" else ({star: "shake"} if bmood in ("shout", "scared") else {})}
        last = shots[-1]
        for k in ("hide", "hold", "hide_side", "cut"):
            bs[k] = dict(last.get(k, {}))
        bs["mv"] = {n: (m[1], m[1], "slide") for n, m in last.get("mv", {}).items()}
        bs["gone"] = set(last.get("gone_end", ()))
        shots.append(bs)
        sub = build_one(ep, cast, bs, len(shots) - 1, shots, total_end)
        out.append((bs["t0"], sub))
    # closing card / "CONTINUA..." for cliffhangers
    card = ep.get("card")
    if card or ep.get("ending") == "gancho":
        out.append((total_end + (1.5 if star else 0.25), card_shot(card or {}, out[-1][1])))
    return scene, cast, shots, out


def pov_face(c, t, boil, who, mood, rise):
    g = cairo.RadialGradient(W / 2, H * 0.9, 0, W / 2, H * 0.9, H * 0.9)
    g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.75 * rise); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.25 * rise)
    c.set_source(g); c.paint()
    s = 1.75 if who == "vo" else 2.0
    yb = H + 820 * s / 1.75 - 640 * rise * s / 1.75
    spk, e = E.CUR_TALK  # close-ups (vó / neto POV) lip-sync too (owner, 16/12/2026)
    D.TALK = min(1.0, e * 1.15) if spk == who else None
    E.FN[who](c, W / 2, yb, s, expr(who, mood), 61 + boil)
    D.TALK = None


def phone(c, t, boil, cam, a, size):
    X, Y, Z = a["pos"]
    x, yb = cam.p(X, Y, Z); s = cam.scale(Z) * E.K * size
    hx, hy = x + 175 * s, yb - 470 * s
    D.shape(c, D.smooth([(hx - 18 * s, hy - 60 * s), (hx + 22 * s, hy - 66 * s), (hx + 30 * s, hy + 70 * s), (hx - 10 * s, hy + 76 * s)], 4), (0.82, 0.25, 0.22), 3, 31 + boil)
    cord = [(hx + 10 * s + 18 * s * math.sin(k * 1.3 + t * 2), hy + 76 * s + k * 26 * s) for k in range(16)]
    D.line(c, D.smooth(cord, 4, False), 2.5, 33 + boil)
    D.noodle_arm(c, x + 70 * s, yb - 330 * s, hx, hy + 30 * s, 40 * s, 35 + boil, lw=4, fingers=4)


def warm(c, a):
    c.set_source_rgba(1, 0.92, 0.7, a * 0.4); c.paint()


def dark(c, a):
    c.set_source_rgba(0.05, 0.05, 0.1, max(0.0, a)); c.paint()


def card_shot(card, last):
    def shot(t, u):
        def draw(c, t, boil):
            c.identity_matrix()
            if card.get("items"):
                c.set_source_rgb(0.95, 0.94, 0.9); c.paint()
                D.graphite(c, [(0, 0), (W, 0), (W, H), (0, H)], 5 + boil, dark=0.25, side=(1, 0.3), dense=0.6)
                c.save(); zoom = 1 + 0.06 * u
                c.translate(W / 2, H / 2); c.scale(zoom, zoom); c.rotate(-0.04); c.translate(-W / 2, -H / 2)
                D.shape(c, [(150, 360), (575, 350), (585, 930), (140, 945)], (1, 0.99, 0.94), 4, 7 + boil)
                for k in range(9):
                    D.line(c, [(170, 520 + k * 46), (560, 515 + k * 46)], 1.2, 20 + k, (0.6, 0.7, 0.85), 0.3)
                for tx, ty, rot in ((300, 360, -0.2), (430, 352, 0.25)):
                    c.save(); c.translate(tx, ty); c.rotate(rot)
                    c.set_source_rgba(0.95, 0.9, 0.6, 0.85); c.rectangle(-45, -14, 90, 28); c.fill(); c.restore()
                E.text(c, card.get("title", ""), 362, 450, 48, (0.6, 0.14, 0.12))
                E.text(c, card.get("sub", ""), 362, 500, 30, D.INK)
                for k, it in enumerate(card["items"]):
                    E.text(c, f"{k + 1}. {it}", 200, 575 + k * 70, 40, D.INK if k == 0 else (0.4, 0.38, 0.36), center=False)
                if card.get("hide_first", True):
                    E.heart(c, 400, 560, 80, (0.86, 0.3, 0.36), 50 + boil)
                c.restore()
            else:
                c.set_source_rgba(0.05, 0.04, 0.04, 0.55 * min(1.0, u * 3)); c.paint()
            if u > 0.2:
                E.text(c, card.get("text", "CONTINUA..."), W / 2, 1110, 62, (0.95, 0.85, 0.3) if not card.get("items") else (0.6, 0.14, 0.12))
        if card.get("items"):
            return Cam(0, 1.4, 500, 0), [], {"overlay": draw, "nocap": True}
        cam, acts, ex = last(t, 1.0)
        ex = dict(ex, overlay=draw, nocap=True)
        return cam, acts, ex
    return shot


# ---------------------------------------------------------------- the vó's bedroom (22/12/2026)
def draw_quarto(c, cam, t, seed):
    WZ = 8.2
    yf = cam.p(0, 0, WZ)[1]; sc = cam.scale(WZ)
    c.set_source_rgb(0.86, 0.88, 0.9); c.rectangle(0, -50, W, yf + 50); c.fill()
    for i in range(-14, 15):  # little flowers on the wallpaper
        for j in range(0, 10):
            fx, fy = cam.p(i * 0.5 + (0.25 if j % 2 else 0), 0.45 + j * 0.45, WZ)
            if -20 < fx < W + 20 and -20 < fy < yf:
                D.shape(c, D.ell(fx, fy, 0.045 * sc, 0.045 * sc, 8), (0.88, 0.66, 0.68), 1.2, seed + i * 11 + j, amp=0.3)
    D.line(c, [(0, yf - 0.14 * sc), (W, yf - 0.14 * sc)], 3, seed + 70)
    x0, y0 = cam.p(-2.7, 2.7, WZ); x1, y1 = cam.p(-1.45, 1.3, WZ)  # window with curtains (night, a star)
    D.shape(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (0.25, 0.3, 0.45), 3.5, seed + 71)
    D.line(c, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 3, seed + 72)
    D.shape(c, D.ell(x0 + (x1 - x0) * 0.72, y0 + (y1 - y0) * 0.3, 0.1 * sc, 0.1 * sc, 14), (0.97, 0.93, 0.75), 2, seed + 73)
    D.line(c, [(x0 - 0.45 * sc, y0 - 0.12 * sc), (x1 + 0.45 * sc, y0 - 0.12 * sc)], 5, seed + 74, (0.5, 0.35, 0.22))
    for side, xx in ((-1, x0), (1, x1)):  # straight curtains with folds
        a, b = sorted((xx + side * 0.38 * sc, xx - side * 0.12 * sc))
        ct, cb, n = y0 - 0.12 * sc, y1 + 0.42 * sc, 5
        D.shape(c, [(a, ct), (b, ct), (b, cb)] + [(b + (a - b) * q / (2 * n), cb + (0.05 * sc if q % 2 else 0)) for q in range(1, 2 * n)] + [(a, cb)], (0.8, 0.45, 0.42), 3, seed + 75 + side)
        for q in range(1, n):
            D.line(c, [(a + (b - a) * q / n, ct + 0.05 * sc), (a + (b - a) * q / n, cb - 0.03 * sc)], 1.8, seed + 78 + q, (0.55, 0.28, 0.27), 0.6)
    c.save(); c.rectangle(0, yf, W, H - yf + 60); c.clip()  # floor boards
    c.set_source_rgb(0.7, 0.53, 0.4); c.paint()
    zn = max(cam.z0 + 0.25, 0.3)
    for i in range(-40, 41):
        if i % 3 == 0:
            D.path(c, [cam.p(i * 0.3, 0, zn), cam.p((i + 1) * 0.3, 0, zn), cam.p((i + 1) * 0.3, 0, WZ), cam.p(i * 0.3, 0, WZ)])
            c.set_source_rgba(0.58, 0.42, 0.3, 0.55); c.fill()
        D.line(c, [cam.p(i * 0.3, 0, zn), cam.p(i * 0.3, 0, WZ)], 1.2, seed + 100 + i, (0.4, 0.28, 0.2), 0.3)
    if 4.4 > cam.z0 + 0.3:  # crochet rug
        for k, (rx, rz, col) in enumerate(((1.5, 0.8, (0.93, 0.9, 0.82)), (1.1, 0.56, (0.62, 0.72, 0.8)), (0.65, 0.32, (0.93, 0.9, 0.82)))):
            D.shape(c, [cam.p(rx * math.cos(q), 0, 5.2 + rz * math.sin(q)) for q in [2 * math.pi * n / 44 for n in range(44)]], col, 2.5, seed + 200 + k)
    c.restore()
    D.line(c, [(0, yf), (W, yf)], 3, seed + 201)
    if 6.0 > cam.z0 + 0.3:  # the bed on the right with a patchwork quilt
        f, tp = E.box(cam, 1.75, 3.6, 0.6, 1.35, 7.7, 7.85); D.shape(c, f, (0.55, 0.37, 0.24), 4, seed + 210)
        f, tp = E.box(cam, 1.75, 3.6, 0.15, 0.62, 6.0, 7.7)
        D.shape(c, tp, (0.9, 0.86, 0.78), 3.5, seed + 211); D.shape(c, f, (0.8, 0.5, 0.48), 3.5, seed + 212)
        for a in range(6):
            for b in range(2):
                qx0, qx1 = 1.75 + a * 0.308, 1.75 + (a + 1) * 0.308
                qy0, qy1 = 0.15 + b * 0.235, 0.15 + (b + 1) * 0.235
                D.shape(c, [cam.p(qx0, qy1, 5.99), cam.p(qx1, qy1, 5.99), cam.p(qx1, qy0, 5.99), cam.p(qx0, qy0, 5.99)],
                        ((0.85, 0.55, 0.5), (0.95, 0.88, 0.7), (0.55, 0.68, 0.75))[(a + b) % 3], 2, seed + 213 + a * 2 + b)
        px, py = cam.p(2.5, 0.75, 7.4); ps = cam.scale(7.4)
        D.shape(c, D.ell(px, py, 0.5 * ps, 0.16 * ps, 24), (0.97, 0.96, 0.93), 3, seed + 230)


# ---------------------------------------------------------------- set dispatch
def room(c, cam, t, seed, ex, t0):
    sc = ex.get("scene", "fridge")
    if sc == "cozinha":
        ST.draw_set(c, cam, seed)
    elif sc == "sala":
        E.draw_room(c, cam, t, seed)
    elif sc == "quarto":
        draw_quarto(c, cam, t, seed)
    else:
        FR.draw_fridge(c, cam, t, seed, ex, t0)
    if ex.get("rays_at"):
        x, y = cam.p(*ex["rays_at"])
        for k in range(18):
            a = k * 2 * math.pi / 18 + t * 0.6
            D.line(c, [(x + 130 * math.cos(a), y + 130 * math.sin(a)), (x + 520 * math.cos(a), y + 520 * math.sin(a))], 3, 60 + k, (0.85, 0.65, 0.3), 0.6)


# ---------------------------------------------------------------- sound design (generic)
def make_sfx(ep, scene, shots):
    def sfx(path, tl, total):
        n = int((total + 0.5) * SR)
        out = np.zeros(n, np.float32)
        rng = np.random.default_rng(3)
        tt = np.arange(n) / SR
        lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")  # noqa: E731

        def add(t0, sig, g=1.0):
            s0 = int(t0 * SR); e = min(n, s0 + len(sig))
            if 0 <= s0 < n:
                out[s0:e] += g * sig[: e - s0]

        def env(L, a, d):
            x = np.arange(L) / SR
            return np.minimum(1, x / a) * np.exp(-x / d)

        def tone_(f, L):
            return np.sin(2 * np.pi * f * np.arange(L) / SR)

        # ambience per shot: fridge hum / living-room clock / kitchen room tone
        amb = np.zeros(n, np.float32)
        hum = 0.02 * np.sin(2 * np.pi * 55 * tt) + 0.012 * np.sin(2 * np.pi * 110 * tt) + 0.006 * lp(rng.standard_normal(n), 30)
        room_ = 0.004 * lp(rng.standard_normal(n), 40) + 0.004 * np.sin(2 * np.pi * 60 * tt)
        bounds = [s["t0"] for s in shots] + [total]
        for j, s in enumerate(shots):
            a, b = int(bounds[j] * SR), min(n, int(bounds[j + 1] * SR))
            amb[a:b] = (hum if s["scene"] == "fridge" else room_)[a:b]
        out += amb
        if scene == "sala" or any(s["scene"] == "sala" for s in shots):
            for k in range(int(total)):
                L = int(0.04 * SR)
                add(k + 0.05, (tone_(2400 if k % 2 else 1900, L) * env(L, 0.0005, 0.006)).astype(np.float32), 0.1)
        for j, s in enumerate(shots):
            t0, t1 = bounds[j], bounds[j + 1]
            fx = s.get("fx", [])
            if j:
                L = int(0.3 * SR)
                add(max(0, t0 - 0.12), (lp(rng.standard_normal(L), 14) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.1)
            if "jump" in s.get("anim", {}).values():
                for k in range(int((t1 - t0) / 0.45)):
                    L = int(0.22 * SR); f = np.linspace(220, 520, L)
                    add(t0 + 0.1 + k * 0.45, (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(L, 0.003, 0.09)).astype(np.float32), 0.2)
            if "run_in" in s.get("anim", {}).values():
                for k in range(8):
                    L = int(0.06 * SR)
                    add(t0 + 0.1 + k * 0.15, (tone_(900, L) * env(L, 0.0005, 0.01)).astype(np.float32), 0.25)
            if "rays" in fx:
                for k, f in enumerate((1568, 2093, 2637, 3136)):
                    L = int(0.25 * SR)
                    add(t0 + 0.05 + k * 0.07, (tone_(f, L) * env(L, 0.002, 0.08)).astype(np.float32), 0.08)
            if "shake" in fx:
                L = int(0.25 * SR)
                add(t0, (tone_(70, L) * env(L, 0.002, 0.08) + lp(rng.standard_normal(L), 4) * env(L, 0.001, 0.02) * 0.4).astype(np.float32), 0.45)
            if "door" in fx:
                L = int(0.15 * SR)
                add(t0, (lp(rng.standard_normal(L), 3) * env(L, 0.001, 0.03)).astype(np.float32), 0.6)
                L = int(1.4 * SR)
                add(t0 + 0.05, (sum(tone_(f, L) for f in (233, 247, 370)) / 3 * env(L, 0.01, 0.6)).astype(np.float32), 0.2)
                if s.get("closes"):
                    L = int(0.2 * SR)
                    add(t1 - 0.3, (tone_(80, L) * env(L, 0.002, 0.05)).astype(np.float32), 0.5)
            if "dark" in fx:
                L = int(0.2 * SR)
                add(t0, (tone_(80, L) * env(L, 0.002, 0.05) + lp(rng.standard_normal(L), 4) * env(L, 0.001, 0.02) * 0.4).astype(np.float32), 0.5)
            if "whoosh" in fx:
                L = int(0.5 * SR)
                add(t0, (lp(rng.standard_normal(L), 10) * np.sin(np.linspace(0, np.pi, L)) ** 2).astype(np.float32), 0.4)
            if "heart" in fx:
                for k in range(int((t1 - t0) / 0.6)):
                    for dt, g in ((0, 0.5), (0.18, 0.35)):
                        L = int(0.15 * SR)
                        add(t0 + k * 0.6 + dt, (tone_(55, L) * env(L, 0.003, 0.05)).astype(np.float32), g)
        end = tl[-1]["end"]
        ending = ep.get("ending", "")
        # music bed under the dialogue; it stops right before the punchline (the last spoken line)
        spoken = [(it["start"], it["end"]) for it in tl if it.get("who")]
        stop = spoken[-1][0] - 0.25 if spoken else end
        if ep.get("music", True):
            out[:] += MU.bed(total + 0.5, spoken, stop)[:n]
        # ending jingle on the "button" (reaction) after the punchline
        add(end + 0.3, MU.jingle(ending), 0.55)
        out = np.clip(out, -1, 1)
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((out * 32767).astype(np.int16).tobytes())
    return sfx


def main(ep_path, tl_path, mix, out):
    ep = json.loads(Path(ep_path).read_text())
    tl = json.loads(Path(tl_path).read_text())
    # 28/12/2026: "looks": {"garrafa": "refri"} draws a voiced character with another approved drawing in this episode
    # (keeps its voice and a reused timeline; ex.: the Garrafa as the unbranded soda bottle instead of the grape juice)
    for _who, _look in (ep.get("looks") or {}).items():
        E.FN[_who] = E.FN[_look]
        if _look in MOODS:
            MOODS[_who] = MOODS[_look]
    # an event item never speaks: a stray "who" on an event (old timelines reused with reuse_audio) crashed the captions
    if any(it.get("event") and "who" in it for it in tl):
        for it in tl:
            if it.get("event"):
                it.pop("who", None)
        Path(tl_path).write_text(json.dumps(tl, ensure_ascii=False))
    scene, cast, shots, built = build(ep, tl)
    for s in shots:
        print(f"{s['t0']:6.2f}  {s['scene']:7s} {s.get('cam', ''):7s} {s.get('on') or '':9s} {s.get('move', ''):5s} {','.join(s.get('fx', []))}")

    tail = 3.6 if (ep.get("card") or ep.get("ending") == "gancho") else 3.0
    E.main(tl_path, mix, out, room=room, shotfn=lambda _tl: built, sfxfn=make_sfx(ep, scene, shots),
           thesis=tuple(ep.get("thesis", ["", ""])[:2]), tail=tail, hz_shift=0)


if __name__ == "__main__":
    main(*sys.argv[1:5])

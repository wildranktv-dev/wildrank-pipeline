#!/usr/bin/env python3
"""Anti-repetition check for Geladeira da Vó scripts (owner, 11/12/2026: endings were always the same rule, it felt
like a template, and YouTube demonetizes repetitive/template content). Run before every render:

    python cartoon/variety_check.py cartoon/episodes/<new>.json

Compares the new script with the previous episodes (ordered by the number in the file name) and exits 1 with the
reasons when it repeats the series' worn patterns. Rules are in cartoon/STORY_BIBLE.md ("Regras de variedade").
New episodes must declare: "arc" (arc slug or "avulso"), "part" (int, for arcs), "ending" (one of ENDINGS),
"scene", and give most lines a "tone" (acting direction, see voices.py).
"""
import json
import re
import sys
from pathlib import Path

ENDINGS = {
    "gancho": "cliffhanger: the story continues in the next part",
    "virada_interna": "a character inside the scene causes the twist (no vó verdict)",
    "plano_falha": "a character's plan backfires on its author",
    "revelacao": "a hidden fact comes out (often a callback to an earlier episode)",
    "confissao": "someone confesses",
    "final_feliz": "warm resolution, the gag is in the reaction",
    "loop": "the last line reconnects to the first",
    "inversao_papeis": "the victim becomes the winner or the bully gets bullied",
    "veredito_vo": "the vó enters and her decision flips the expectation (worn out: rationed)",
    "bordao": "the catchphrase closes the episode (worn out: rationed)",
}
EP_DIR = Path(__file__).with_name("episodes")


def num(p):
    m = re.search(r"ep(\d+)", p.name)
    return int(m.group(1)) if m else 0


def spoken(ep):
    return [l for l in ep.get("lines", []) if "text" in l]


def ending_of(ep):
    if ep.get("ending"):
        return ep["ending"]
    sp = spoken(ep)
    last = sp[-1]["text"].lower() if sp else ""
    if "sou feijão" in last:
        return "bordao"
    if any(l["who"] == "vo" for l in sp[-3:]):
        return "veredito_vo"
    return "virada_interna"


def feijao(ep):
    return sum("sou feijão" in l["text"].lower() for l in spoken(ep))


def check(new_path):
    new_path = Path(new_path)
    new = json.loads(new_path.read_text())
    prev = sorted((p for p in EP_DIR.glob("*.json") if p.resolve() != new_path.resolve() and num(p) < num(new_path)),
                  key=num)
    hist = [json.loads(p.read_text()) for p in prev]
    errs, warns = [], []

    for k in ("arc", "ending", "scene"):
        if not new.get(k):
            errs.append(f'missing "{k}"')
    end = new.get("ending")
    if end and end not in ENDINGS:
        errs.append(f'ending "{end}" unknown; use one of {sorted(ENDINGS)}')
    if new.get("arc") and new["arc"] != "avulso" and not isinstance(new.get("part"), int):
        errs.append('arc episode without integer "part"')

    last2 = [ending_of(e) for e in hist[-2:]]
    if end and end in last2:
        errs.append(f'ending "{end}" repeats one of the last 2 episodes ({last2})')
    last4 = [ending_of(e) for e in hist[-3:]] + [end]
    if end == "veredito_vo" and last4.count("veredito_vo") > 1:
        errs.append("vó verdict ending more than once in 4 episodes")
    if end == "bordao" and "bordao" in [ending_of(e) for e in hist[-5:]]:
        errs.append("catchphrase ending already used in the last 5 episodes")
    if feijao(new) and sum(feijao(e) for e in hist[-4:]) + feijao(new) > 1:
        errs.append('"Eu sou feijão" more than once in 5 episodes (catchphrase worn out: save it for a real payoff)')

    sp = spoken(new)
    if sp and sp[-1]["who"] == "vo":
        warns.append("the vó has the last line again: prefer the twist from a character on screen")
    stars = [e.get("star") for e in hist[-2:]]
    if new.get("star") and new["star"] in stars:
        errs.append(f'star "{new["star"]}" was the star of one of the last 2 episodes')
    doors = [any(l.get("event") == "door" for l in e.get("lines", [])) for e in hist[-3:]]
    if any(l.get("event") == "door" for l in new.get("lines", [])) and all(doors):
        errs.append("door-opening beat in 4 episodes in a row")
    scenes = [e.get("scene", "fridge") for e in hist[-2:]] + [new.get("scene", "fridge")]
    if len(set(scenes)) == 1:
        warns.append(f'3 episodes in a row in "{scenes[0]}": aim for 1 in 3 in another place')
    if sp:
        toned = sum(1 for l in sp if l.get("tone") or l["text"].startswith("["))
        if toned < len(sp) * 0.5:
            warns.append(f"only {toned}/{len(sp)} lines have acting direction (tone or [tag])")
        if sp[0]["who"] == spoken(hist[-1])[0]["who"] if hist and spoken(hist[-1]) else False:
            warns.append("same character opens as in the previous episode")
    if new.get("arc") and new["arc"] != "avulso":
        same = [e for e in hist if e.get("arc") == new["arc"]]
        if same and new.get("part") != max(e.get("part", 0) for e in same) + 1:
            warns.append("part number does not follow the previous part of this arc")
    else:
        if [e.get("arc", "avulso") for e in hist[-2:]] == ["avulso", "avulso"] and len(hist) >= 2 and \
                all(e.get("arc") for e in hist[-2:]):
            errs.append("3 standalone episodes in a row: continue an arc")

    # owner, 22/12/2026 ("corrija a ideia nos próximos para não termos vídeos assim com baixa visualização"): the two
    # episodes under 1k (ep51, ep53) opened with an object talking about itself, without people, and depended on other
    # episodes; every hit (ventilador, sacola, pisca-pisca) had people disputing something in the first 2 lines.
    HUMANS = {"vo", "neto", "neta", "tia", "vomoderna", "kiara", "vovo", "tio", "mae", "pai", "vizinha"}
    if sp:
        whos = [l["who"] for l in sp]
        # numbers 22/12: person in the first 2 lines = median 2,296 views at 48 h (9 eps) vs 1,402 without (32 eps).
        # Exceptions exist (sacola 9.3k, novela 12.5k: premise is a pure human situation), so an episode may open
        # without people only with "abertura_sem_gente": "<why the premise is still a human situation>", 1 in 4 max.
        if not any(w in HUMANS for w in whos[:2]) and not new.get("abertura_sem_gente"):
            errs.append("no person (vó, neto, neta, Tia...) in the first 2 lines: open with people in a situation everyone "
                        "has lived, two of them disputing something (rule ABERTURA COM GENTE, owner 22/12/2026)")
        if whos[0] == (new.get("star") or "") and whos[0] not in HUMANS and len(sp) > 1 and sp[0]["who"] != sp[1]["who"]:
            warns.append("the star object opens talking about itself: weakest opening in our numbers")
        if new.get("abertura_sem_gente") and any(e.get("abertura_sem_gente") for e in hist[-3:]):
            errs.append('"abertura_sem_gente" already used in the last 3 episodes (max 1 in 4)')
        # Revisor 24/12/2026 (TÍTULOS E FORMATO item 5: abertura nunca igual em 2 episódios seguidos): the 24/12 batch
        # (ep60, ep61, ep62) all opened with the neto+neta pair. Alternate who opens: vó, Tia, netos, Vó Moderna...
        prev_sp = spoken(hist[-1]) if hist else []
        if len(whos) > 1 and len(prev_sp) > 1 and {whos[0], whos[1]} == {prev_sp[0]["who"], prev_sp[1]["who"]}:
            warns.append(f"same opening pair {sorted({whos[0], whos[1]})} as the previous episode: vary who opens "
                         "(vó, Tia, netos, Vó Moderna...; rule REVISOR DE REGRAS 24/12/2026)")
        if len(set(whos)) > 4:
            errs.append(f"{len(set(whos))} speaking characters: max 4 in a Short (5 voices in ep51 = 42,6% continued)")
        objs = [e for e in hist[-3:] if not any(l.get("who") in HUMANS for l in spoken(e))]
        if not any(w in HUMANS for w in whos) and objs:
            errs.append("objects-only episode right after another objects-only one: put people on screen")

    # owner, 22/12/2026, rule ABERTURA COM GENTE item (4): the same joke detail never in two episodes of the same day.
    # A daily run writes 3 episodes in sequence, so the 2 previous episode numbers are the same day's batch.
    # Each episode lists its joke details in "detalhes" (e.g. ["peru", "etiqueta"]); overlap with the last 2 = FAIL.
    # (Supervisor 22/12/2026: 23/12 had "peru x peru" at 18:00 and 21:00 because this was not checked.)
    det = {str(d).strip().lower() for d in (new.get("detalhes") or [])}
    if not det:
        warns.append('no "detalhes" list (joke details/objects of the premise): add it so the same-day repeat check works')
    else:
        for e in hist[-2:]:
            same = det & {str(d).strip().lower() for d in (e.get("detalhes") or [])}
            if same:
                errs.append(f'joke detail {sorted(same)} also in "{e.get("title", "?")}" (same day): '
                            "change the premise (rule ABERTURA COM GENTE item 4)")

    # owner, 16/12/2026: when a line says an action (hide, hold a hand, leave, point...), the drawing must do it
    acts = re.compile(r"\b(escond\w*|atr[aá]s d[eo]|segur\w*|m[aã]o\b|abra[cç]\w*|sai\b|sair|vai embora|entr[ao]\b|"
                      r"chega\w*|pul\w*|corr[eo]\w*|cai\b|caiu|aponta\w*|olh[ae] ali|pega\w*|levou|leva\b|empurr\w*|"
                      r"embaixo de mim|esse aqui|ela ali|ele ali)", re.I)
    allowed = {"esconder", "aparecer", "voltar", "segurar_mao", "abracar", "soltar", "ameacar", "ir_ate", "apontar",
               "entrar", "sair", "levar", "pular", "tremer", "cair", "luz", "flagra", "apagar", "diminuir", "abrir", "fechar"}
    for i, l in enumerate(new.get("lines", [])):
        a = l.get("acao")
        for x in ([a] if isinstance(a, dict) else (a or [])):
            if x.get("tipo") not in allowed:
                errs.append(f'line {i}: unknown acao tipo "{x.get("tipo")}" (see SHOTS.md "Ações")')
        if "text" in l and not a and acts.search(l["text"]):
            warns.append(f'line {i} describes an action ("{acts.search(l["text"]).group(0)}") but has no "acao": '
                         f'stage it (SHOTS.md "Ações") or confirm it needs none')
    for w in warns:
        print("WARN:", w)
    for e in errs:
        print("FAIL:", e)
    print("OK" if not errs else f"{len(errs)} problem(s): rewrite before rendering")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(check(sys.argv[1]))

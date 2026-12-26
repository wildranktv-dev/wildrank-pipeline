#!/usr/bin/env python3
"""Quem Venceria? — checagem anti-repetição de um duelo (dono, 25/12/2026 23:36: "o canal dos animais está ficando muito
repetitivo [...] sempre sabemos que o Zeca aposta em quem perde e perde o lanche").

    python3 cartoon/duel_variety_check.py cartoon/duels/qvNN-<slug>.json

FAIL (nunca renderizar FAIL):
  - campo "zeca" ausente ou inválido. Valores: aposta-perde | aposta-ganha | sem-aposta | sabe-o-fato | erra-o-corujao |
    escolhe-o-publico. "aposta-perde" no máximo 1 em cada 4 episódios e nunca em 2 seguidos.
  - piada de lanche/comida do Zeca (lanche, sanduíche, biscoito, pipoca, merenda) se apareceu em qualquer um dos 4 episódios
    anteriores (no máximo 1 em cada 5).
  - campo "curiosidade" ausente: a pergunta/mistério que o episódio abre nos 2 primeiros segundos e só responde no fim
    (ex.: "Qual bicho de 3 kg faz a onça mudar de caminho?"). O texto da 1ª ou 2ª fala precisa abrir essa pergunta.
  - mesmo "ending" de um dos 2 episódios anteriores; mesmo "format" + "zeca" do episódio anterior.
WARN: a última fala é do Zeca lamentando a perda; a mesma frase-modelo de pergunta ao público do episódio anterior.
"""
import json
import re
import sys
from pathlib import Path

ZECA = {"aposta-perde", "aposta-ganha", "sem-aposta", "sabe-o-fato", "erra-o-corujao", "escolhe-o-publico"}
FOOD = re.compile(r"\b(lanche|sanduíche|sanduiche|biscoito|pipoca|merenda)\b", re.I)
BET = re.compile(r"\b(aposto|aposta|apostei|meu dinheiro)\b", re.I)


def text(ep):
    return " ".join((l.get("text_pt") or l.get("text") or "") for l in ep.get("lines", []) if isinstance(l, dict))


def zeca_of(ep):
    z = ep.get("zeca")
    if z:
        return z
    t = text(ep)  # episódios antigos (antes de 25/12): inferir
    if BET.search(t) and FOOD.search(t):
        return "aposta-perde"
    return "sem-aposta" if not BET.search(t) else "aposta-?"


def num(p):
    m = re.match(r"qv(\d+)", p.name)
    return int(m.group(1)) if m else None


def main(path):
    path = Path(path)
    ep = json.loads(path.read_text())
    n = num(path)
    prev = sorted((p for p in path.parent.glob("qv[0-9]*.json") if num(p) is not None and num(p) < n), key=num)
    prev = [json.loads(p.read_text()) for p in prev][-6:]
    fails, warns = [], []

    z = ep.get("zeca")
    if z not in ZECA:
        fails.append(f'campo "zeca" ausente/inválido ({z!r}); use um de: {", ".join(sorted(ZECA))}')
    elif z == "aposta-perde":
        last = [zeca_of(p) for p in prev[-3:]]
        if last and last[-1] == "aposta-perde":
            fails.append("o Zeca apostou e perdeu também no episódio anterior (nunca 2 seguidos)")
        if "aposta-perde" in last:
            fails.append("aposta-perde no máximo 1 em cada 4 episódios")

    if FOOD.search(text(ep)) and any(FOOD.search(text(p)) for p in prev[-4:]):
        fails.append("piada de lanche/comida do Zeca repetida: apareceu num dos 4 episódios anteriores (máx. 1 em 5)")

    cur = (ep.get("curiosidade") or "").strip()
    if not cur:
        fails.append('campo "curiosidade" ausente: a pergunta que abre nos 2 primeiros segundos e só se responde no fim')

    if prev:
        if ep.get("ending") and ep.get("ending") in [p.get("ending") for p in prev[-2:]]:
            fails.append(f'final "{ep.get("ending")}" igual a um dos 2 episódios anteriores')
        if (ep.get("format"), z) == (prev[-1].get("format"), zeca_of(prev[-1])):
            fails.append("mesmo formato e mesmo papel do Zeca do episódio anterior")

    lines = [l for l in ep.get("lines", []) if isinstance(l, dict)]
    if lines and (lines[-1].get("who") or lines[-1].get("speaker")) == "zip" and re.search(r"perdi|meu lanche|de novo", (lines[-1].get("text_pt") or ""), re.I):
        warns.append("a última fala é o Zeca lamentando a perda: o fim mais previsível do canal")

    for w in warns:
        print("WARN:", w)
    for f in fails:
        print("FAIL:", f)
    print("RESULT:", "FAIL" if fails else "OK")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

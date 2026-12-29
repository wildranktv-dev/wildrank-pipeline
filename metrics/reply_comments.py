#!/usr/bin/env python3
"""Publica as respostas do Quem Venceria? aos comentários do público (dono, 29/12/2026: "quero que seja algo automático").

Lê comments/replies.json (escrito pela tarefa "Comentários — responder nos dois canais"):
  [{"channel": "quemvenceria"|"geladeiradavo", "comment_id": "...", "video_id": "...", "text": "...", "status": "pending"}]
Responde pela API (comments.insert, token YT_* do Quem Venceria?, escopo youtube.force-ssl) só os itens "quemvenceria" pendentes,
uma vez por comentário (comments/replied.json guarda os ids). A Geladeira não tem token de escrita: os itens dela ficam "pending" e são
respondidos no Studio pelo Chrome do dono. Trava: no máximo 30 respostas por execução; texto de 1 a 500 caracteres, sem links.
"""
import json
import os
import re
from pathlib import Path

import requests

from geladeira_views import API, token

ROOT = Path(__file__).resolve().parent.parent / "comments"
QUEUE, DONE = ROOT / "replies.json", ROOT / "replied.json"
QV = "UCE6icOTx09L4cguDtRUgyTg"


def main():
    queue = json.loads(QUEUE.read_text()) if QUEUE.exists() else []
    done = set(json.loads(DONE.read_text())) if DONE.exists() else set()
    H = {"Authorization": "Bearer " + token(os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"], os.environ["YT_REFRESH_TOKEN"])}
    sent = 0
    for it in queue:
        if it.get("channel") != "quemvenceria" or it.get("status") != "pending":
            continue
        if it["comment_id"] in done:
            it["status"] = "done"
            continue
        txt = re.sub(r"\s*[—–]\s*|\s+-\s+", " ", it["text"]).strip()  # dono 29/12: nunca travessão nem traço
        if not (1 <= len(txt) <= 500) or re.search(r"https?://|www\.", txt):
            it["status"] = "blocked"
            print("bloqueado (tamanho ou link):", it["comment_id"])
            continue
        if sent >= 30:
            break
        r = requests.post(f"{API}/comments", params={"part": "snippet"}, headers=H, timeout=30,
                          json={"snippet": {"parentId": it["comment_id"], "textOriginal": txt}})
        if r.status_code == 200 and r.json()["snippet"].get("authorChannelId", {}).get("value") == QV:
            it["status"] = "done"
            done.add(it["comment_id"])
            sent += 1
            print("respondido:", it["comment_id"])
        else:
            it["status"] = "error"
            it["error"] = f"{r.status_code} {r.text[:200]}"
            print("erro:", it["comment_id"], r.status_code, r.text[:200])
    # Corrige respostas nossas já publicadas com travessão/traço (dono, 29/12 20:09).
    for cid in sorted(done):
        try:
            rs = requests.get(f"{API}/comments", params={"part": "snippet", "parentId": cid, "maxResults": 100, "textFormat": "plainText"},
                              headers=H, timeout=30).json().get("items", [])
        except Exception as e:
            print("leitura falhou:", cid, e)
            continue
        for rep in rs:
            sn = rep["snippet"]
            if sn.get("authorChannelId", {}).get("value") != QV:
                continue
            old = sn.get("textOriginal") or sn.get("textDisplay", "")
            new = re.sub(r"\s*[—–]\s*|\s+-\s+", " ", old).strip()
            if new != old:
                u = requests.put(f"{API}/comments", params={"part": "snippet"}, headers=H, timeout=30,
                                 json={"id": rep["id"], "snippet": {"textOriginal": new}})
                print("corrigido (sem traço):" if u.status_code == 200 else "erro ao corrigir:", rep["id"], u.status_code)
    QUEUE.write_text(json.dumps(queue, ensure_ascii=False, indent=1))
    DONE.write_text(json.dumps(sorted(done), indent=1))
    print(f"{sent} respostas publicadas pelo Quem Venceria?")


if __name__ == "__main__":
    main()

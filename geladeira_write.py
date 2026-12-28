#!/usr/bin/env python3
"""Geladeira da Vó: ajustes de escrita pela API do YouTube (dono, 27/12/2026: "como te dou acesso de edição no
geladeira da vó para escrita").

Hoje faz uma coisa: põe o idioma Português (Brasil) (defaultLanguage + defaultAudioLanguage = pt-BR) em todo vídeo do
canal que ainda não tem, porque o Metricool sobe sem idioma e o YouTube marcava como português de Portugal.
Uma vez por vídeo (estado em geladeira_write_state.json, guardado pelo actions/cache) e no máximo MAX_UPDATES
atualizações por execução (cada uma custa 50 unidades da cota diária do projeto, que o localize do Quem Venceria?
também usa).

Env: GDV_W_REFRESH_TOKEN (token com escopo youtube.force-ssl autorizado escolhendo o canal Geladeira da Vó) e
GDV_W_CLIENT_ID / GDV_W_CLIENT_SECRET (o cliente OAuth usado para gerar esse token). Sem o token, sai sem fazer nada.
Segurança: se o token não for do canal da Geladeira, para sem mexer em nada.
"""
import json
import os
import sys
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
CHANNEL = "UC0yBf_m6h0EnOBoijVSM2Lg"          # Geladeira da Vó
MAX_UPDATES = 40
STATE = Path(os.environ.get("GDV_WRITE_STATE", "geladeira_write_state.json"))


def main():
    cid, sec, rt = (os.environ.get(k) for k in ("GDV_W_CLIENT_ID", "GDV_W_CLIENT_SECRET", "GDV_W_REFRESH_TOKEN"))
    if not (cid and sec and rt):
        print("Segredos GDV_W_* ainda não configurados; nada a fazer.")
        return
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": cid, "client_secret": sec, "refresh_token": rt, "grant_type": "refresh_token"}, timeout=60)
    if not r.ok:
        print(f"Falha ao renovar o token: {r.status_code} {r.text[:200]}")
        return 1
    H = {"Authorization": f"Bearer {r.json()['access_token']}"}

    def get(path, **params):
        g = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60)
        g.raise_for_status()
        return g.json()

    mine = get("channels", part="id", mine="true").get("items", [])
    if not mine or mine[0]["id"] != CHANNEL:
        print(f"O token não é do canal Geladeira da Vó ({mine[0]['id'] if mine else 'nenhum canal'}); parei sem mexer.")
        return 1

    try:
        state = json.loads(STATE.read_text())
    except (OSError, ValueError):
        state = {}
    done = set(state.get("lang", []))

    ids, page = [], None
    while True:
        params = dict(part="contentDetails", playlistId="UU" + CHANNEL[2:], maxResults=50)
        if page:
            params["pageToken"] = page
        data = get("playlistItems", **params)
        ids += [it["contentDetails"]["videoId"] for it in data.get("items", [])]
        page = data.get("nextPageToken")
        if not page:
            break
    todo = [v for v in ids if v not in done]
    print(f"{len(ids)} vídeos no canal, {len(todo)} ainda não conferidos")

    updates = 0
    for i in range(0, len(todo), 50):
        for v in get("videos", part="snippet", id=",".join(todo[i:i + 50])).get("items", []):
            sn = v["snippet"]
            if sn.get("defaultLanguage") == "pt-BR" and sn.get("defaultAudioLanguage") == "pt-BR":
                done.add(v["id"])
                continue
            if updates >= MAX_UPDATES:
                continue
            body = {"id": v["id"], "snippet": {
                "title": sn["title"], "description": sn.get("description", ""), "categoryId": sn["categoryId"],
                "tags": sn.get("tags", []), "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"}}
            u = requests.put(f"{API}/videos", params={"part": "snippet"}, headers=H, json=body, timeout=60)
            updates += 1
            print(f"== {v['id']} idioma pt-BR: {u.status_code} {'' if u.ok else u.text[:200]}  {sn['title'][:60]}")
            if u.ok:
                done.add(v["id"])
    STATE.write_text(json.dumps({"lang": sorted(done)}))
    print(f"estado: {len(done)} vídeos com pt-BR conferido; {updates} atualizações nesta execução")


if __name__ == "__main__":
    sys.exit(main())

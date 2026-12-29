#!/usr/bin/env python3
"""Comentários do público dos dois canais (só leitura) -> metrics/comments_week.csv (reconstruído a cada execução).

Por quê (revisão semanal 27/12/2026): a regra PÚBLICO NA HISTÓRIA pede que a revisão semanal escolha a ideia do público com
mais curtidas, mas nenhuma sessão na nuvem conseguia ler os comentários sem o Chrome do dono. commentThreads.list é dado
público: o token do Quem Venceria? (YT_*) lê comentários de qualquer vídeo público, inclusive os da Geladeira.
Pula o comentário do próprio canal (o 1º comentário fixado). Uploads dos últimos 14 dias dos dois canais. ~1 unidade por vídeo.
"""
import csv
import os
from datetime import datetime, timezone
from pathlib import Path

from geladeira_views import API, get, token, ts

CHANNELS = {"quemvenceria": "UCE6icOTx09L4cguDtRUgyTg", "geladeiradavo": "UC0yBf_m6h0EnOBoijVSM2Lg"}
OUT = Path(__file__).parent / "comments_week.csv"
COLS = ["read_utc", "channel", "video_id", "video_title", "comment_published_utc", "author", "likes", "replies", "text", "comment_id", "channel_replied", "channel_reply_text"]


def main():
    H = {"Authorization": "Bearer " + token(os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"], os.environ["YT_REFRESH_TOKEN"])}
    now = datetime.now(timezone.utc)
    rows = []
    for name, ch in CHANNELS.items():
        items = get(H, f"{API}/playlistItems", part="contentDetails,snippet", playlistId="UU" + ch[2:], maxResults=50)["items"]
        for it in items:
            vid, title = it["contentDetails"]["videoId"], it["snippet"]["title"]
            pub = it["contentDetails"].get("videoPublishedAt") or it["snippet"]["publishedAt"]
            if (now - ts(pub)).total_seconds() > 14 * 86400:
                continue
            try:
                th = get(H, f"{API}/commentThreads", part="snippet,replies", videoId=vid, maxResults=100, order="relevance", textFormat="plainText")
            except Exception as e:  # vídeo privado ou comentários desativados
                print(f"skip {vid}: {str(e)[:120]}")
                continue
            for t in th.get("items", []):
                c = t["snippet"]["topLevelComment"]["snippet"]
                if c.get("authorChannelId", {}).get("value") == ch:
                    continue
                rows.append([now.strftime("%Y-%m-%dT%H:%M:%SZ"), name, vid, title, c["publishedAt"], c.get("authorDisplayName", ""),
                             c.get("likeCount", 0), t["snippet"].get("totalReplyCount", 0), c.get("textDisplay", "").replace("\n", " "), t["id"],
                             int(any(r["snippet"].get("authorChannelId", {}).get("value") == ch for r in t.get("replies", {}).get("comments", []))),
                             " || ".join(r["snippet"].get("textDisplay", "").replace("\n", " ") for r in t.get("replies", {}).get("comments", [])
                                         if r["snippet"].get("authorChannelId", {}).get("value") == ch)])
    rows.sort(key=lambda r: (r[1], -int(r[6])))
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        w.writerows(rows)
    print(f"{len(rows)} comentários do público gravados em {OUT.name}")


if __name__ == "__main__":
    main()

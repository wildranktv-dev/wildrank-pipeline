#!/usr/bin/env python3
"""Views públicas dos VÍDEOS LONGOS dos dois canais, de hora em hora (só leitura) -> metrics/long_views.csv (append).

Por quê (revisão semanal 27/12/2026): geladeira_velocity.csv só conta Shorts (de propósito) e o especial "A Ceia da Vó"
não aparecia em tabela nenhuma; as horas de vídeo longo são o caminho da monetização. Longo = duração >= 3 min, últimos 60 dias.
"""
import csv
import re
from datetime import datetime, timezone
import os
from pathlib import Path

from geladeira_views import API, get, token, ts

CHANNELS = {"quemvenceria": "UCE6icOTx09L4cguDtRUgyTg", "geladeiradavo": "UC0yBf_m6h0EnOBoijVSM2Lg"}
OUT = Path(__file__).parent / "long_views.csv"
COLS = ["ts_utc", "channel", "video_id", "published_utc", "age_h", "duration_s", "privacy", "views", "likes", "comments", "title"]


def secs(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def main():
    H = {"Authorization": "Bearer " + token(os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"], os.environ["YT_REFRESH_TOKEN"])}
    now = datetime.now(timezone.utc)
    new = not OUT.exists()
    with OUT.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLS)
        for name, ch in CHANNELS.items():
            ids = [i["contentDetails"]["videoId"] for i in
                   get(H, f"{API}/playlistItems", part="contentDetails", playlistId="UU" + ch[2:], maxResults=50)["items"]]
            for v in get(H, f"{API}/videos", part="snippet,statistics,status,contentDetails", id=",".join(ids))["items"]:
                sn, st = v["snippet"], v.get("statistics", {})
                dur = secs(v["contentDetails"].get("duration"))
                age = (now - ts(sn["publishedAt"])).total_seconds() / 3600
                if dur < 180 or age > 24 * 60:
                    continue
                w.writerow([now.strftime("%Y-%m-%dT%H:%M:%SZ"), name, v["id"], sn["publishedAt"], f"{age:.1f}", dur,
                            v["status"]["privacyStatus"], st.get("viewCount", 0), st.get("likeCount", 0), st.get("commentCount", 0), sn["title"]])


if __name__ == "__main__":
    main()

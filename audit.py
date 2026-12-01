#!/usr/bin/env python3
"""Read-only audit of the channel's uploads: id, date, privacy, views, title; flags repeated titles.
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Never changes anything."""
import os
import re
from collections import defaultdict

import requests

from localize import API, token


def main():
    H = {"Authorization": f"Bearer {token()}"}

    def get(path, **p):
        r = requests.get(f"{API}/{path}", headers=H, params=p, timeout=60)
        r.raise_for_status()
        return r.json()

    ch = get("channels", part="snippet,contentDetails,statistics", mine="true")["items"][0]
    print("CHANNEL", ch["snippet"]["title"], ch["statistics"])
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, page = [], None
    while True:
        p = dict(part="contentDetails", playlistId=uploads, maxResults=50)
        if page:
            p["pageToken"] = page
        d = get("playlistItems", **p)
        ids += [i["contentDetails"]["videoId"] for i in d.get("items", [])]
        page = d.get("nextPageToken")
        if not page:
            break
    rows = []
    for i in range(0, len(ids), 50):
        for v in get("videos", part="snippet,status,statistics,contentDetails", id=",".join(ids[i:i + 50]))["items"]:
            rows.append((v["snippet"]["publishedAt"], v["id"], v["status"]["privacyStatus"],
                         v["statistics"].get("viewCount", "?"), v["contentDetails"]["duration"], v["snippet"]["title"]))
    rows.sort()
    print(f"UPLOADS {len(rows)}")
    for r in rows:
        print(" | ".join(r))
    groups = defaultdict(list)
    for r in rows:
        key = re.sub(r"\(.*?\)|#shorts|[^a-z0-9 ]", "", r[5].lower()).strip()
        groups[key].append(r)
    print("POSSIBLE DUPLICATES")
    for k, g in groups.items():
        if len(g) > 1:
            for r in g:
                print("DUP", " | ".join(r))


if __name__ == "__main__":
    main()

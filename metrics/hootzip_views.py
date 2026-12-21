#!/usr/bin/env python3
"""Hoot & Zip: hourly public view counts of every upload of the last 14 days + privacy status (read-only).

Why (15/12/2026): Metricool's per-video data lags 2-3 days, so views per hour at 24 h / 48 h were impossible to read, and
nobody could see from the cloud which Shorts still wait private for the Portuguese audio track.
Age counts from the first snapshot in which the video was PUBLIC (Shorts are uploaded private 2 h before their slot).
Writes hootzip_views.csv (append) and hootzip_velocity.csv (rebuilt). Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import csv
import os
import statistics
from datetime import datetime, timezone
from pathlib import Path

from geladeira_views import API, at_age, get, token, ts

UPLOADS = "UUE6icOTx09L4cguDtRUgyTg"
HERE = Path(__file__).parent
SNAP, VEL = HERE / "hootzip_views.csv", HERE / "hootzip_velocity.csv"
COLS = ["ts_utc", "video_id", "published_utc", "privacy", "publish_at", "audio_lang", "views", "likes", "comments", "title"]


PT_SINCE = "2026-12-21T20:00:00Z"  # first Portuguese episode (qv01): every upload from here on is "Quem Venceria?"


def fmt(title, published=""):
    if published >= PT_SINCE:
        return "qv"
    if title.startswith(("Real-Life", "Ranking the Real-Life", "Guess the Real-Life")):
        return "powers"
    return "duel" if "Who Would Win" in title else "old"


def main():
    H = {"Authorization": "Bearer " + token(os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"], os.environ["YT_REFRESH_TOKEN"])}
    now = datetime.now(timezone.utc)
    ids = [i["contentDetails"]["videoId"] for i in get(H, f"{API}/playlistItems", part="contentDetails", playlistId=UPLOADS, maxResults=50)["items"]]
    new = not SNAP.exists()
    with SNAP.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLS)
        for v in get(H, f"{API}/videos", part="snippet,statistics,status", id=",".join(ids))["items"]:
            sn, st, s = v["snippet"], v.get("statistics", {}), v["status"]
            if (now - ts(sn["publishedAt"])).total_seconds() > 14 * 86400:
                continue
            w.writerow([now.strftime("%Y-%m-%dT%H:%M:%SZ"), v["id"], sn["publishedAt"], s["privacyStatus"], s.get("publishAt", ""),
                        sn.get("defaultAudioLanguage", ""), st.get("viewCount", 0), st.get("likeCount", 0), st.get("commentCount", 0), sn["title"]])
    by = {}
    for r in csv.DictReader(SNAP.open()):
        by.setdefault(r["video_id"], []).append(r)
    table = []
    for vid, rs in by.items():
        pub = [r for r in rs if r["privacy"] == "public"]
        row = dict(video_id=vid, format=fmt(rs[-1]["title"], rs[-1]["published_utc"]), title=rs[-1]["title"], status=rs[-1]["privacy"], publish_at=rs[-1]["publish_at"],
                   public_since_utc="", views_24h="", views_48h="", views_now=rs[-1]["views"], age_h="", views_per_h="")
        if pub:
            t0 = ts(pub[0]["published_utc"]) if rs[0]["privacy"] == "public" else ts(pub[0]["ts_utc"])
            age = (ts(rs[-1]["ts_utc"]) - t0).total_seconds() / 3600
            a, b = at_age(pub, t0, 24), at_age(pub, t0, 48)
            row.update(public_since_utc=t0.strftime("%Y-%m-%dT%H:%M:%SZ"), views_24h="" if a is None else a, views_48h="" if b is None else b,
                       age_h=f"{age:.1f}", views_per_h=round(int(rs[-1]["views"]) / max(age, 1), 1))
        table.append(row)
    table.sort(key=lambda r: r["public_since_utc"] or "9")
    with VEL.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0])); w.writeheader(); w.writerows(table)
    for k in ("qv", "powers", "duel", "old"):
        vals = [r["views_per_h"] for r in table if r["format"] == k and r["views_per_h"] != ""]
        print(k, len(vals), "median views/h", statistics.median(vals) if vals else "-")


if __name__ == "__main__":
    main()

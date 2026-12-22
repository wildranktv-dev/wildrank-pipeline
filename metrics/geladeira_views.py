#!/usr/bin/env python3
"""Geladeira da Vó: hourly public view counts of every episode, views at 24 h / 48 h and the velocity index.

Why: Metricool's per-video data lags 2-3 days, so it can never say how an episode did at 24 h / 48 h, and the owner
would otherwise have to send Studio screenshots. Public counts are read with the existing Wild Rank OAuth token
(public data of any channel is readable with it; read-only calls, ~3 quota units per run).

Optional (only when the Geladeira secrets exist, see GDV_* below): YouTube Analytics per episode for THIS channel
(average % viewed, average view duration, subscribers gained, engaged views, shares) — Studio metrics without Chrome.

Writes (all under metrics/):
  geladeira_views.csv     append: one row per episode per run (snapshot history, never edited)
  geladeira_velocity.csv  rebuilt: views at ~24 h / ~48 h per episode and the index vs the median of the
                          previous 10 episodes at the same age (top quartile = study it, bottom = diagnose it)
  geladeira_analytics.csv rebuilt (optional): Analytics API metrics per episode
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (public counts);
     GDV_REFRESH_TOKEN (+ GDV_CLIENT_ID / GDV_CLIENT_SECRET if a different OAuth client was used) for Analytics.
"""
import csv
import json
import os
import statistics
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
CHANNEL = "UC0yBf_m6h0EnOBoijVSM2Lg"          # Geladeira da Vó (ex-Setup Rank)
UPLOADS = "UU" + CHANNEL[2:]
HERE = Path(__file__).parent
SNAP, VEL, ANA = HERE / "geladeira_views.csv", HERE / "geladeira_velocity.csv", HERE / "geladeira_analytics.csv"
BRT = timezone(timedelta(hours=-3))
EP_TITLES = {json.loads(p.read_text()).get("title", "").lower().strip()
             for p in (HERE.parent / "cartoon" / "episodes").glob("ep*.json")} - {""}
# Titles changed in Metricool after the episode JSON was written (one published title per line; "#" = comment).
# Caça-falhas 22/12/2026: ep55 was retitled on 21/12 and never reached the velocity table.
ALIASES = HERE / "geladeira_title_aliases.txt"
if ALIASES.exists():
    EP_TITLES |= {l.lower().replace("#shorts", "").strip() for l in ALIASES.read_text().splitlines()
                  if l.strip() and not l.lstrip().startswith("#")}


def token(cid, secret, refresh):
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": cid, "client_secret": secret, "refresh_token": refresh, "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status()
    return r.json()["access_token"]


def get(H, url, **p):
    r = requests.get(url, headers=H, params=p, timeout=60)
    if r.status_code >= 400:
        print("API error", r.status_code, r.text[:400])
    r.raise_for_status()
    return r.json()


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def episodes(H):
    ids, page = [], None
    while True:
        p = dict(part="contentDetails", playlistId=UPLOADS, maxResults=50)
        if page:
            p["pageToken"] = page
        d = get(H, f"{API}/playlistItems", **p)
        ids += [i["contentDetails"]["videoId"] for i in d.get("items", [])]
        page = d.get("nextPageToken")
        if not page:
            break
    out = []
    for i in range(0, len(ids), 50):
        for v in get(H, f"{API}/videos", part="snippet,statistics", id=",".join(ids[i:i + 50]))["items"]:
            title = v["snippet"]["title"]
            # old Setup Rank uploads are not episodes; titles may start with "Quando..." etc. (ep32 was missed until 16/12/2026)
            if not (title.startswith("POV") or title.lower().replace("#shorts", "").strip() in EP_TITLES):
                continue
            st = v["statistics"]
            out.append(dict(id=v["id"], title=title, published=v["snippet"]["publishedAt"],
                            views=int(st.get("viewCount", 0)), likes=int(st.get("likeCount", 0)),
                            comments=int(st.get("commentCount", 0))))
    return out


def at_age(rows, pub, hours, tol=3.0):
    """Views at `hours` after publication, interpolated between the snapshots around it (None if not covered)."""
    pts = sorted(((ts(r["ts_utc"]) - pub).total_seconds() / 3600, int(r["views"])) for r in rows)
    before = [p for p in pts if p[0] <= hours]
    after = [p for p in pts if p[0] >= hours]
    if before and after:
        (a, va), (b, vb) = before[-1], after[0]
        if b - a <= 2 * tol:
            return round(va if b == a else va + (vb - va) * (hours - a) / (b - a))
    near = [p for p in pts if abs(p[0] - hours) <= tol]
    return min(near, key=lambda p: abs(p[0] - hours))[1] if near else None


def velocity():
    rows = list(csv.DictReader(SNAP.open()))
    by = {}
    for r in rows:
        by.setdefault(r["video_id"], []).append(r)
    eps = sorted(by.items(), key=lambda kv: kv[1][0]["published_utc"])
    table = []
    for vid, rs in eps:
        pub = ts(rs[0]["published_utc"])
        table.append(dict(video_id=vid, title=rs[-1]["title"], published_brt=pub.astimezone(BRT).strftime("%Y-%m-%d %H:%M"),
                          slot=pub.astimezone(BRT).strftime("%H:00"), views_24h=at_age(rs, pub, 24),
                          views_48h=at_age(rs, pub, 48), views_now=rs[-1]["views"], age_h=rs[-1]["age_h"]))
    for k in ("24h", "48h"):
        for i, t in enumerate(table):
            prev = [p[f"views_{k}"] for p in table[:i] if p[f"views_{k}"] is not None][-10:]
            t[f"idx_{k}"] = (round(t[f"views_{k}"] / statistics.median(prev), 2)
                             if t[f"views_{k}"] is not None and len(prev) >= 3 and statistics.median(prev) else "")
    with VEL.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]) if table else ["video_id"])
        w.writeheader(); w.writerows(table)
    print(f"velocity: {sum(t['views_24h'] is not None for t in table)} episodes with 24 h, "
          f"{sum(t['views_48h'] is not None for t in table)} with 48 h")


def analytics(eps):
    refresh = os.environ.get("GDV_REFRESH_TOKEN")
    if not refresh:
        print("GDV_REFRESH_TOKEN not set: Analytics (average % viewed, subscribers per episode) skipped.")
        return
    H = {"Authorization": "Bearer " + token(os.environ.get("GDV_CLIENT_ID") or os.environ["YT_CLIENT_ID"],
                                            os.environ.get("GDV_CLIENT_SECRET") or os.environ["YT_CLIENT_SECRET"], refresh)}
    me = get(H, f"{API}/channels", part="id", mine="true")["items"][0]["id"]
    if me != CHANNEL:
        sys.exit(f"GDV_REFRESH_TOKEN belongs to channel {me}, not Geladeira da Vó ({CHANNEL}): re-authorize choosing the right channel.")
    start = min(e["published"] for e in eps)[:10] if eps else "2026-12-08"
    end = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    base = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,likes,comments,shares"
    for metrics in (base + ",engagedViews", base):
        try:
            d = get(H, "https://youtubeanalytics.googleapis.com/v2/reports", ids="channel==MINE", startDate=start,
                    endDate=end, metrics=metrics, dimensions="video", sort="-views", maxResults=200)
            break
        except requests.HTTPError:
            continue
    else:
        return
    titles = {e["id"]: e["title"] for e in eps}
    cols = [c["name"] for c in d["columnHeaders"]]
    with ANA.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["read_utc", "title"] + cols)
        for r in d.get("rows", []):
            if r[0] in titles:
                w.writerow([end, titles[r[0]]] + r)
    print("analytics rows:", sum(1 for r in d.get("rows", []) if r[0] in titles))


def main():
    H = {"Authorization": "Bearer " + token(os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"],
                                            os.environ["YT_REFRESH_TOKEN"])}
    now = datetime.now(timezone.utc)
    eps = episodes(H)
    new = not SNAP.exists()
    with SNAP.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["ts_utc", "video_id", "published_utc", "age_h", "views", "likes", "comments", "title"])
        for e in eps:
            age = (now - ts(e["published"])).total_seconds() / 3600
            if age <= 24 * 14:  # keep the history small: only the last 14 days of episodes
                w.writerow([now.strftime("%Y-%m-%dT%H:%M:%SZ"), e["id"], e["published"], f"{age:.1f}",
                            e["views"], e["likes"], e["comments"], e["title"]])
    print(f"snapshot: {len(eps)} episodes")
    velocity()
    analytics(eps)


if __name__ == "__main__":
    main()

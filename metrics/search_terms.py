"""YouTube search terms and traffic sources for both channels (owner, 13/12/2026: "avalie os termos de pesquisa do
YouTube para melhorar o alcance"). Read-only YouTube Analytics API, last 28 days and since launch:
  metrics/search_terms.csv     date, channel, window, term, views, watch minutes
  metrics/traffic_sources.csv  date, channel, window, source, views, watch minutes
Hoot & Zip (ex Wild Rank) uses HZ_REFRESH_TOKEN (read-only Analytics token; client = YT_CLIENT_ID/SECRET), Geladeira da Vó the GDV_* secrets. A channel whose token lacks the
yt-analytics.readonly scope is skipped with a message (re-authorize that token with the scope to enable it)."""
import csv
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

HERE = Path(__file__).parent
API = "https://youtubeanalytics.googleapis.com/v2/reports"
CHANNELS = [("hootzip", "UCE6icOTx09L4cguDtRUgyTg", "HZ", "2026-11-20"),
            ("geladeiradavo", "UC0yBf_m6h0EnOBoijVSM2Lg", "GDV", "2026-12-07")]


def token(pfx):
    refresh = os.environ.get(f"{pfx}_REFRESH_TOKEN")
    if not refresh:
        return None
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ.get(f"{pfx}_CLIENT_ID") or os.environ.get("YT_CLIENT_ID"),
        "client_secret": os.environ.get(f"{pfx}_CLIENT_SECRET") or os.environ.get("YT_CLIENT_SECRET"),
        "refresh_token": refresh, "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status()
    return r.json()["access_token"]


def report(H, **p):
    r = requests.get(API, headers=H, params=dict(ids="channel==MINE", **p), timeout=60)
    if r.status_code >= 400:
        print("  analytics error", r.status_code, r.text[:200])
        return []
    return r.json().get("rows", [])


def append(path, header, rows):
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(header)
        w.writerows(rows)


def main():
    today = datetime.now(timezone.utc).date()
    end = str(today)
    for name, cid, pfx, launch in CHANNELS:
        tok = token(pfx)
        if not tok:
            print(f"{name}: no {pfx}_REFRESH_TOKEN, skipped"); continue
        H = {"Authorization": "Bearer " + tok}
        me = requests.get("https://www.googleapis.com/youtube/v3/channels", headers=H, params=dict(part="id", mine="true"), timeout=60).json()
        if me.get("items", [{}])[0].get("id") != cid:
            print(f"{name}: token belongs to another channel, skipped"); continue
        for window, start in (("28d", str(today - timedelta(days=28))), ("launch", launch)):
            src = report(H, startDate=start, endDate=end, metrics="views,estimatedMinutesWatched",
                         dimensions="insightTrafficSourceType", sort="-views")
            terms = report(H, startDate=start, endDate=end, metrics="views,estimatedMinutesWatched",
                           dimensions="insightTrafficSourceDetail", filters="insightTrafficSourceType==YT_SEARCH",
                           sort="-views", maxResults=25)
            append(HERE / "traffic_sources.csv", ["date", "channel", "window", "source", "views", "watch_minutes"],
                   [[end, name, window] + r for r in src])
            append(HERE / "search_terms.csv", ["date", "channel", "window", "term", "views", "watch_minutes"],
                   [[end, name, window] + r for r in terms])
            print(f"{name} {window}: {len(src)} sources, {len(terms)} search terms")
            for r in src[:8]:
                print("   ", r)
            for r in terms[:15]:
                print("    search:", r)


if __name__ == "__main__":
    main()

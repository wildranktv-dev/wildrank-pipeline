#!/usr/bin/env python3
"""Add Portuguese (and English) subtitles plus a pt-BR title/description to published Wild Rank videos.

Runs on a schedule in GitHub Actions. For every job in jobs/*.json whose title matches a video on the
channel, it uploads <slug>_pt.srt / <slug>_en.srt from the job's release (if those tracks are missing)
and sets the pt-BR localization from the job's title_pt / description_pt.

Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (OAuth, scope youtube.force-ssl).
"""
import json
import os
import sys
import time
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
RELEASES = "https://github.com/wildranktv-dev/wildrank-pipeline/releases/download"


def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token"}, timeout=60)
    r.raise_for_status()
    return r.json()["access_token"]


def main():
    if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        print("YouTube API secrets not configured; skipping.")
        return
    H = {"Authorization": f"Bearer {token()}"}
    # Quota (10,000 units/day): captions.list costs 50 per video, so checking every video every 30 min exhausted it
    # (403 quotaExceeded, 09-10/12). Finished videos are remembered in a state file kept by actions/cache.
    state_path = Path(os.environ.get("LOCALIZE_STATE", "localize_state.json"))
    try:
        state = json.loads(state_path.read_text())
    except (OSError, ValueError):
        state = {}
    done, in_pl = set(state.get("done", [])), set(state.get("in_playlist", []))
    lang_br = set(state.get("lang", []))

    def save_state():
        state_path.write_text(json.dumps({"done": sorted(done), "in_playlist": sorted(in_pl),
                                          "commented": sorted(state.get("commented", [])),
                                          "lang": sorted(lang_br)}))

    def get(path, **params):
        # Intermittent 403/5xx from the API (seen 09-10/12) clear on retry; log Google's reason when they don't.
        for attempt in range(4):
            r = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60)
            if r.ok:
                return r.json()
            if r.status_code not in (403, 429, 500, 502, 503) or attempt == 3:
                print(f"   API {path} {r.status_code}: {r.text[:300]}")
                r.raise_for_status()
            time.sleep(10 * (attempt + 1))

    ch = get("channels", part="contentDetails", mine="true")["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    videos = {}
    page = None
    while True:
        params = dict(part="snippet", playlistId=uploads, maxResults=50)
        if page:
            params["pageToken"] = page
        data = get("playlistItems", **params)
        for it in data.get("items", []):
            videos[it["snippet"]["title"].strip()] = it["snippet"]["resourceId"]["videoId"]
        page = data.get("nextPageToken")
        if not page:
            break

    # First comments (owner, 15/12/2026): Hoot & Zip Shorts go up PRIVATE (Portuguese-audio gate), so Metricool's
    # first comment fails. first_comments.json maps the exact title -> comment; post it once the video is public.
    commented = set(state.get("commented", []))
    try:
        fc = json.loads(Path("first_comments.json").read_text())
    except (OSError, ValueError):
        fc = {}
    want = {videos[t.strip()]: c for t, c in fc.items() if t.strip() in videos and videos[t.strip()] not in commented}
    ids = list(want)
    for i in range(0, len(ids), 50):
        for it in get("videos", part="status,snippet", id=",".join(ids[i:i + 50])).get("items", []):
            vid = it["id"]
            if it["status"].get("privacyStatus") != "public":
                continue
            r = requests.post(f"{API}/commentThreads", params={"part": "snippet"}, headers=H, timeout=60, json={
                "snippet": {"channelId": it["snippet"]["channelId"], "videoId": vid,
                            "topLevelComment": {"snippet": {"textOriginal": want[vid]}}}})
            print(f"== first comment {vid}: {r.status_code} {'' if r.ok else r.text[:200]}")
            if r.ok:
                commented.add(vid)
    state["commented"] = sorted(commented)

    def localize(vid, base, label, title_pt, desc_pt):
        if vid in done:
            return
        print(f"== {label} -> {vid}")
        ok = True
        tracks = get("captions", part="snippet", videoId=vid).get("items", [])
        have = {(t["snippet"]["language"].lower(), t["snippet"].get("trackKind")) for t in tracks}
        for lang, code, name in (("pt", "pt-BR", "Português"), ("en", "en", "English")):
            if any(l.startswith(lang) and k != "asr" for l, k in have):
                print(f"   {code} subtitles already present")
                continue
            srt = requests.get(f"{base}_{lang}.srt", timeout=60)
            if not srt.ok:
                print(f"   no {lang} srt in release")
                ok = False
                continue
            meta = json.dumps({"snippet": {"videoId": vid, "language": code, "name": name}})
            r = requests.post(
                "https://www.googleapis.com/upload/youtube/v3/captions",
                params={"part": "snippet", "uploadType": "multipart"}, headers=H, timeout=120,
                files={"metadata": ("metadata", meta, "application/json; charset=UTF-8"),
                       "file": (f"{label}_{lang}.srt", srt.content, "application/octet-stream")})
            print(f"   upload {code} subtitles: {r.status_code} {r.text[:200] if not r.ok else ''}")
            ok = ok and r.ok

        if title_pt:
            v = get("videos", part="snippet,localizations", id=vid)["items"][0]
            loc = v.get("localizations", {})
            if loc.get("pt-BR", {}).get("title") == title_pt[:100]:
                print("   pt-BR title already set")
                if ok:
                    done.add(vid)
                return
            sn = v["snippet"]
            body = {
                "id": vid,
                "snippet": {"title": sn["title"], "description": sn.get("description", ""),
                            "categoryId": sn["categoryId"], "tags": sn.get("tags", []),
                            "defaultLanguage": sn.get("defaultLanguage") or "en"},
                "localizations": {**loc, "pt-BR": {"title": title_pt[:100], "description": (desc_pt or "")[:5000]}},
            }
            r = requests.put(f"{API}/videos", params={"part": "snippet,localizations"}, headers=H,
                             json=body, timeout=60)
            print(f"   pt-BR title/description: {r.status_code} {r.text[:200] if not r.ok else ''}")
            ok = ok and r.ok
        if ok:
            done.add(vid)

    def safe(*args):
        # One video failing (e.g. a transient 403 right after publishing) must not stop the others;
        # the workflow runs every 30 min, so it is retried on the next run.
        try:
            localize(*args)
        except requests.exceptions.RequestException as e:
            print(f"   WARN {args[2]}: {e} (will retry on the next run)")

    # Series playlists (playlists.json: slug -> playlist title). Only missing items are inserted.
    series = {k: v for k, v in json.loads(Path("playlists.json").read_text()).items()
              if not k.startswith("_")} if Path("playlists.json").exists() else {}
    pl_ids, pl_items = {}, {}

    def playlist_id(title):
        if not pl_ids:
            page = None
            while True:
                params = dict(part="snippet", mine="true", maxResults=50)
                if page:
                    params["pageToken"] = page
                data = get("playlists", **params)
                for it in data.get("items", []):
                    pl_ids[it["snippet"]["title"].strip()] = it["id"]
                page = data.get("nextPageToken")
                if not page:
                    break
        if title not in pl_ids:
            r = requests.post(f"{API}/playlists", params={"part": "snippet,status"}, headers=H, timeout=60,
                              json={"snippet": {"title": title}, "status": {"privacyStatus": "public"}})
            r.raise_for_status()
            pl_ids[title] = r.json()["id"]
            pl_items[pl_ids[title]] = set()  # brand new: nothing to list yet (listing right away returns 404)
            print(f"   created playlist {title}")
        return pl_ids[title]

    def add_to_playlist(vid, title):
        if f"{title}|{vid}" in in_pl:
            return
        try:
            pid = playlist_id(title)
            if pid not in pl_items:
                have, page = set(), None
                while True:
                    params = dict(part="contentDetails", playlistId=pid, maxResults=50)
                    if page:
                        params["pageToken"] = page
                    data = get("playlistItems", **params)
                    have |= {it["contentDetails"]["videoId"] for it in data.get("items", [])}
                    page = data.get("nextPageToken")
                    if not page:
                        break
                pl_items[pid] = have
            if vid in pl_items[pid]:
                in_pl.add(f"{title}|{vid}")
                return
            r = requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=H, timeout=60,
                              json={"snippet": {"playlistId": pid,
                                                "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            print(f"   add {vid} to playlist '{title}': {r.status_code} {r.text[:200] if not r.ok else ''}")
            if r.ok:
                pl_items[pid].add(vid)
                in_pl.add(f"{title}|{vid}")
        except requests.exceptions.RequestException as e:
            print(f"   WARN playlist {title}: {e} (will retry on the next run)")

    import atexit
    atexit.register(save_state)

    for jp in sorted(Path("jobs").glob("*.json")):
        job = json.loads(jp.read_text())
        slug = job["slug"]
        vid = videos.get(job["title"].strip())
        if vid:
            safe(vid, f"{RELEASES}/{slug}/{slug}", slug, job.get("title_pt"), job.get("description_pt"))
            if slug in series:
                add_to_playlist(vid, series[slug])
        # Shorts: matched by the exact titles used when scheduling them (job["short_titles"]).
        titles_pt = job.get("short_titles_pt", [])
        descs_pt = job.get("short_descriptions_pt", [])
        for n, title in enumerate(job.get("short_titles", []), 1):
            svid = videos.get(title.strip())
            if not svid:
                continue
            safe(svid, f"{RELEASES}/{slug}/{slug}_short_{n}", f"{slug}_short_{n}",
                     titles_pt[n - 1] if n <= len(titles_pt) else None,
                     descs_pt[n - 1] if n <= len(descs_pt) else None)
            if slug in series:
                add_to_playlist(svid, series[slug])
    # Hoot & Zip episodes (cartoon/duels/*.json): series playlist by slug in playlists.json, else by format
    # (owner, 16/12/2026: group the channel into playlists every day so search and binge-watching find them).
    for dp in sorted(Path("cartoon/duels").glob("*.json")):
        try:
            ep = json.loads(dp.read_text())
        except ValueError:
            continue
        slug, title = ep.get("slug", dp.stem), (ep.get("title") or "").strip()
        vid = videos.get(title)
        if not vid:
            continue
        raw_pl = json.loads(Path("playlists.json").read_text())
        pl = series.get(slug) or (raw_pl.get("_qvl") if slug.startswith("qvl") else raw_pl.get("_qv") if slug.startswith("qv") else raw_pl.get("_hzp") if slug.startswith("hzp") else raw_pl.get("_hz"))
        if pl:
            add_to_playlist(vid, pl)
        # pt-BR title/description of the duels (17/12/2026): only once public, no SRT files (captions are burned in),
        # and the audio language set in Studio ("Inglês") is sent back so this update never clears it.
        # Idioma "Português (Brasil)" (dono, 27/12/2026: "pode mudar em ambos os canais para Brasil"): o Metricool sobe
        # sem idioma e o YouTube marcava os qv* como português de Portugal. Uma vez por vídeo (estado "lang").
        if ep.get("language") == "pt" and vid not in lang_br:
            try:
                v = get("videos", part="snippet", id=vid)["items"][0]
                sn = v["snippet"]
                if sn.get("defaultLanguage") == "pt-BR" and sn.get("defaultAudioLanguage") == "pt-BR":
                    lang_br.add(vid)
                else:
                    snip = {"title": sn["title"], "description": sn.get("description", ""), "categoryId": sn["categoryId"],
                            "tags": sn.get("tags", []), "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"}
                    r = requests.put(f"{API}/videos", params={"part": "snippet"}, headers=H, timeout=60,
                                     json={"id": vid, "snippet": snip})
                    print(f"== {slug} idioma pt-BR: {r.status_code} {'' if r.ok else r.text[:200]}")
                    if r.ok:
                        lang_br.add(vid)
            except requests.exceptions.RequestException as e:
                print(f"   WARN {slug} idioma: {e} (will retry on the next run)")
        if ep.get("title_pt") and ep.get("language") != "pt" and vid not in done:  # duelos em português (qv*): nada de localização en
            try:
                v = get("videos", part="snippet,localizations,status", id=vid)["items"][0]
                if v["status"].get("privacyStatus") != "public":
                    continue
                loc, sn = v.get("localizations", {}), v["snippet"]
                if loc.get("pt-BR", {}).get("title") != ep["title_pt"][:100]:
                    snip = {"title": sn["title"], "description": sn.get("description", ""), "categoryId": sn["categoryId"],
                            "tags": sn.get("tags", []), "defaultLanguage": sn.get("defaultLanguage") or "en",
                            "defaultAudioLanguage": sn.get("defaultAudioLanguage") or "en"}
                    r = requests.put(f"{API}/videos", params={"part": "snippet,localizations"}, headers=H, timeout=60, json={
                        "id": vid, "snippet": snip,
                        "localizations": {**loc, "pt-BR": {"title": ep["title_pt"][:100], "description": ep.get("description_pt", "")[:5000]}}})
                    print(f"== {slug} pt-BR title/description: {r.status_code} {'' if r.ok else r.text[:200]}")
                    if not r.ok:
                        continue
                done.add(vid)
            except requests.exceptions.RequestException as e:
                print(f"   WARN {slug}: {e} (will retry on the next run)")
    # Videos whose YouTube title differs from the episode JSON (e.g. hz01): exact YouTube title -> "_hz"/"_hzp"/title.
    raw_pl = json.loads(Path("playlists.json").read_text())
    for yt_title, key in raw_pl.get("_titles", {}).items():
        vid = videos.get(yt_title.strip())
        if vid:
            add_to_playlist(vid, raw_pl.get(key, key))
    save_state()
    print(f"state: {len(done)} videos done, {len(in_pl)} playlist entries")

if __name__ == "__main__":
    sys.exit(main())

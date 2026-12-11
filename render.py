#!/usr/bin/env python3
"""Wild Rank renderer.

Reads a job JSON (jobs/<slug>.json) and produces in out/<slug>/:
  - <slug>.mp4            long-form 1920x1080 video
  - <slug>_thumb.jpg      1280x720 thumbnail
  - <slug>_short_<n>.mp4  vertical 1080x1920 Shorts (one per item listed in job["shorts"])
  - manifest.json         durations, footage credits, file list

Needs env: ELEVENLABS_API_KEY, PIXABAY_API_KEY. Needs ffmpeg/ffprobe on PATH.
"""
import hashlib
import itertools
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

W, H, FPS = 1920, 1080, 30
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DEFAULT_VOICE = "JBFqnCBsd6RMkjVDRZzb"  # ElevenLabs premade narrator voice
DENY_TAGS = {"3d", "animation", "cartoon", "render", "cgi", "ai generated", "illustration", "anime", "toy"}
EL_KEY = os.environ["ELEVENLABS_API_KEY"]
PX_KEY = os.environ["PIXABAY_API_KEY"]
SLUG = None
JOB = {}


def run(cmd):
    print("+", " ".join(str(c) for c in cmd)[:300], flush=True)
    subprocess.run(cmd, check=True)


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        check=True, capture_output=True, text=True).stdout.strip()
    return float(out)


def request_retry(method, url, tries=4, **kw):
    r = None
    for i in range(tries):
        try:
            r = requests.request(method, url, timeout=120, **kw)
        except requests.exceptions.RequestException as e:
            # broken downloads (ChunkedEncodingError, resets) are transient: retry instead of failing the render
            if i == tries - 1:
                raise
            print(f"retry {i + 1} after {type(e).__name__}: {url[:80]}")
            time.sleep(2 ** i * 3)
            continue
        if r.status_code < 500 and r.status_code != 429:
            return r
        time.sleep(2 ** i * 3)
    return r


# ---------- voice ----------
def pick_voice(job):
    vid = job.get("voice_id") or DEFAULT_VOICE
    r = request_retry("GET", "https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": EL_KEY})
    if r.ok:
        ids = [v["voice_id"] for v in r.json().get("voices", [])]
        if ids and vid not in ids:
            print(f"voice {vid} not available, using {ids[0]}")
            vid = ids[0]
    return vid


REPO_RELEASES = "https://github.com/wildranktv-dev/wildrank-pipeline/releases/download"


def tts(text, voice, path, slug=None):
    """Generate narration, reusing audio already stored in the job's release (saves credits on re-renders)."""
    import hashlib
    if path.exists():
        return
    key = hashlib.md5(f"{voice}|{text}".encode()).hexdigest()[:16]
    cached = path.with_name(f"tts_{key}.mp3")
    if slug:
        r = requests.get(f"{REPO_RELEASES}/{slug}/{cached.name}", timeout=60)
        if r.ok and len(r.content) > 1000:
            path.write_bytes(r.content)
            cached.write_bytes(r.content)
            print(f"reused narration {cached.name}")
            return
    r = request_retry(
        "POST",
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
        headers={"xi-api-key": EL_KEY, "Content-Type": "application/json"},
        json={"text": text, "model_id": "eleven_multilingual_v2",
              "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25}})
    if not r.ok:
        raise RuntimeError(f"ElevenLabs error {r.status_code}: {r.text[:300]}")
    path.write_bytes(r.content)
    cached.write_bytes(r.content)


# ---------- footage ----------
used_ids = set()
credits = []


def search_clips(query, must=None, n=8):
    r = request_retry("GET", "https://pixabay.com/api/videos/", params={
        "key": PX_KEY, "q": query, "per_page": 30, "safesearch": "true", "order": "popular"})
    r.raise_for_status()
    hits = []
    for h in r.json().get("hits", []):
        if (h["id"] in used_ids and not JOB.get("allow_reuse")) or h["id"] in JOB.get("deny_ids", []):
            continue
        tags = [t.strip().lower() for t in h.get("tags", "").split(",") if t.strip()]
        if any(t in DENY_TAGS or t in JOB.get("deny", []) for t in tags):
            continue
        # the subject must be one of the first 3 tags, matched exactly
        if must and not any(t in must for t in tags[:3]):
            continue
        v = h["videos"].get("large") or {}
        if not v.get("url") or v.get("width", 0) < 1280:
            v = h["videos"].get("medium") or {}
        if not v.get("url") or v.get("width", 0) < v.get("height", 1):
            continue
        hits.append((h, v))
    return hits[:n]


used_photos = set()


def search_photos(query, must=None, n=12, allow_used=False):
    r = request_retry("GET", "https://pixabay.com/api/", params={
        "key": PX_KEY, "q": query, "image_type": "photo", "orientation": "horizontal",
        "per_page": 50, "safesearch": "true", "order": "popular", "min_width": 1600})
    if not r.ok:
        return []
    hits = []
    for h in r.json().get("hits", []):
        if (h["id"] in used_photos and not allow_used) or h["id"] in JOB.get("deny_ids", []):
            continue
        tags = [t.strip().lower() for t in h.get("tags", "").split(",") if t.strip()]
        if any(t in DENY_TAGS or t in JOB.get("deny", []) for t in tags):
            continue
        if must and not any(t in must for t in tags[:3]):
            continue
        hits.append(h)
    return hits[:n]


def get_photos(seg, workdir, count):
    out = []
    queries = seg.get("photo_queries", seg["queries"]) + ([] if seg.get("footage") == "photos" else JOB.get("photo_queries", []))
    seen = set()
    for allow_used in (False, True):
      if seg.get("interleave"):
          # alternate photo queries too (lion, tiger, lion...) so a two-animal segment shows both
          lists = [[(q, h) for h in search_photos(q, seg.get("must") or JOB.get("pool_must"), allow_used=allow_used)]
                   for q in queries]
          pairs = [x for row in itertools.zip_longest(*lists) for x in row if x]
      else:
          pairs = ((q, h) for q in queries
                   for h in search_photos(q, seg.get("must") or JOB.get("pool_must"), allow_used=allow_used))
      for q, h in pairs:
        if True:
            if len(out) >= count:
                return out
            if h["id"] in seen:
                continue
            seen.add(h["id"])
            p = workdir / f"img_{h['id']}.jpg"
            if not p.exists():
                rr = request_retry("GET", h.get("largeImageURL") or h["webformatURL"])
                if not rr.ok:
                    continue
                p.write_bytes(rr.content)
            used_photos.add(h["id"])
            credits.append({"id": h["id"], "type": "photo", "user": h.get("user"), "page": h.get("pageURL"),
                            "query": q, "tags": h.get("tags")})
            out.append((p, 4.5))
    return out


# ---------- Wikimedia Commons (free licences that allow commercial use; credited in the description) ----------
COMMONS_OK = ("cc0", "public domain", "pd", "cc by 1.0", "cc by 2.0", "cc by 2.5", "cc by 3.0", "cc by 4.0", "cc-by-")
COMMONS_DENY = ("drawing", "engraving", "illustration", "label", "dead", "prey", "preying", "carcass", "pone.", "journal",
                "diagram", "map", "plate ", "chart", "logo", "screenshot", "museum", "pinned", "casent",
                "figure", "zookeys", "print", "radiograph", "iconographia", "sculpture", "statue", "specimen", "skull",
                "skeleton", "fossil", "irwin", "wiz science", "fmib", "naturgeschichte", "poissons", "fishing", "(am ",
                "exercise", "taxiderm", "stuffed", "-youtube", "youtube")
COMMONS_UA = {"User-Agent": "WildRankPipeline/1.0 (https://github.com/wildranktv-dev/wildrank-pipeline)"}


def _licence_ok(lic):
    l = (lic or "").lower()
    if any(x in l for x in ("nc", "nd", "sa", "gfdl", "fair use")):
        return False
    return any(l.startswith(x) or x in l for x in COMMONS_OK)


def commons_search(query, kind, n=15):
    """kind: 'video' or 'bitmap'. Returns dicts with url, title, licence, artist, page."""
    r = request_retry("GET", "https://commons.wikimedia.org/w/api.php", headers=COMMONS_UA, params={
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 40,
        "gsrsearch": f'filetype:{kind} "{query}"', "prop": "imageinfo",
        "iiprop": "url|mime|size|extmetadata", "iiextmetadatafilter": "LicenseShortName|Artist",
        "iiurlwidth": 1920})
    if not r.ok:
        print(f"commons search failed {r.status_code}")
        return []
    out = []
    for pg in (r.json().get("query", {}).get("pages", {}) or {}).values():
        ii = (pg.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        if not _licence_ok(lic):
            continue
        tl = (pg.get("title") or "").lower() + " " + meta.get("Artist", {}).get("value", "").lower()
        if any(w in tl for w in COMMONS_DENY):
            continue
        if kind == "bitmap" and min(ii.get("width", 0), ii.get("height", 0)) < 700:
            continue
        import re
        artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()[:80] or "unknown"
        url = ii.get("thumburl") if kind == "bitmap" else ii.get("url")
        out.append({"url": url, "title": pg.get("title"), "licence": lic, "artist": artist,
                    "page": ii.get("descriptionurl"), "duration": ii.get("duration")})
    print(f"commons {kind} '{query}': {len(out)} usable")
    return out[:n]


def get_commons(seg, workdir, need_seconds):
    """Exact-subject videos, then photos, from Wikimedia Commons."""
    out, t = [], 0.0
    names = seg.get("commons_queries") or seg.get("photo_queries") or seg["queries"]
    for kind in ("video", "bitmap"):
        for q in names:
            for h in commons_search(q, kind):
                if t >= need_seconds:
                    return out
                words = [w.lower() for w in seg.get("commons_title_words", [])]
                if words and not all(w in h["title"].lower() for w in words):
                    continue
                # exact subject: the file title must name the animal (Commons search also matches descriptions)
                req = [w.lower() for w in seg.get("commons_require_any", [])]
                if req and not any(w in h["title"].lower() for w in req):
                    print(f"commons skip (title lacks subject): {h['title'][:90]}")
                    continue
                if any(w.lower() in h["title"].lower() for w in seg.get("commons_deny", [])):
                    print(f"commons skip (denied word): {h['title'][:90]}")
                    continue
                key = hashlib.md5(h["url"].encode()).hexdigest()[:12]
                if kind == "video":
                    raw = workdir / f"cm_{key}.src"
                    clip = workdir / f"cm_{key}.mp4"
                    if not clip.exists():
                        rr = request_retry("GET", h["url"], headers=COMMONS_UA)
                        if not rr.ok or len(rr.content) < 10000:
                            continue
                        raw.write_bytes(rr.content)
                        try:
                            try:
                                skip = max(0.0, duration(raw) * 0.25)
                            except Exception:
                                skip = 0.0
                            run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{skip:.2f}", "-i", str(raw), "-t", "20", "-an",
                                 "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
                                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(clip)])
                        except Exception as e:
                            print(f"commons video convert failed: {e}")
                            clip.unlink(missing_ok=True)
                            continue
                    try:
                        d = min(duration(clip) - 0.6, 6.0)
                    except Exception:
                        clip.unlink(missing_ok=True)
                        continue
                    if d < 2:
                        continue
                    out.append((clip, d))
                    t += d
                else:
                    p = workdir / f"cm_{key}.jpg"
                    if not p.exists():
                        rr = request_retry("GET", h["url"], headers=COMMONS_UA)
                        if not rr.ok:
                            print(f"commons photo download failed {rr.status_code}: {h['title'][:90]}")
                            continue
                        p.write_bytes(rr.content)
                    out.append((p, 4.5))
                    t += 4.5
                credits.append({"id": h["title"], "type": f"commons-{kind}", "user": h["artist"],
                                "licence": h["licence"], "page": h["page"], "query": q, "tags": h["title"]})
    return out


def _get_video_clips(seg, workdir, need_seconds):
    """Return (clips, illustrative). Specific queries must match `must` tags; otherwise use fallback queries."""
    plans = [(q, seg.get("must")) for q in seg["queries"]]
    plans += [(q, JOB.get("pool_must")) for q in JOB.get("pool_queries", []) if q not in seg["queries"]]
    fallback = [(q, seg.get("fallback_must")) for q in seg.get("fallback", [])]
    for group, illustrative in ((plans, False), (fallback, True)):
        files, total = [], 0.0
        if seg.get("interleave"):
            # alternate between the queries (e.g. lion, tiger, lion...) instead of exhausting the first one
            lists = [[(q, must, hv) for hv in search_clips(q, must)] for q, must in group]
            order = [x for row in itertools.zip_longest(*lists) for x in row if x]
        else:
            order = ((q, must, hv) for q, must in group for hv in search_clips(q, must))
        for q, must, (h, v) in order:
            if h["id"] in used_ids and not JOB.get("allow_reuse"):
                continue
            if True:
                p = workdir / f"px_{h['id']}.mp4"
                if not p.exists():
                    rr = request_retry("GET", v["url"])
                    if not rr.ok:
                        continue
                    p.write_bytes(rr.content)
                used_ids.add(h["id"])
                credits.append({"id": h["id"], "user": h.get("user"), "page": h.get("pageURL"), "query": q,
                                "tags": h.get("tags")})
                d = min(duration(p), 6.0)
                files.append((p, d))
                total += d
                if total >= need_seconds:
                    return files, illustrative
        if len(files) >= 2:
            return files, illustrative
    raise RuntimeError(f"no footage for {seg.get('name') or seg.get('overlay')}")


def get_clips(seg, workdir, need_seconds):
    if seg.get("footage") == "commons":
        items = get_commons(seg, workdir, need_seconds)
        if len(items) >= 2 or (items and items[0][1] >= need_seconds):
            return items, False
        print(f"commons gave {len(items)} items for {seg.get('name')}, trying Pixabay photos")
        seg = {**seg, "footage": "photos"}
    if seg.get("footage") == "photos":
        # Real video of the exact animal first (owner's preference), photos only to fill the gap.
        vids, vt = [], 0.0
        try:
            vids, _ = _get_video_clips({**seg, "fallback": []}, workdir, need_seconds)
            vt = sum(d for _, d in vids)
        except RuntimeError:
            pass
        if vids and vt >= need_seconds * 0.9:
            return vids, False
        # Exact-subject photos (whole animal visible, gentle zoom), for subjects with little video on Pixabay.
        photos = get_photos(seg, workdir, int(max(need_seconds - vt, 0) / 4.5) + 1)
        if vids or len(photos) >= 2:
            mixed = []
            for i in range(max(len(vids), len(photos))):
                if i < len(vids):
                    mixed.append(vids[i])
                if i < len(photos):
                    mixed.append(photos[i])
            if len(mixed) >= 2:
                return mixed, False
        print(f"only {len(photos)} photos for {seg.get('name')}, falling back to video search")
    if not JOB.get("photos"):
        return _get_video_clips(seg, workdir, need_seconds)
    vids, illus = _get_video_clips(seg, workdir, need_seconds * 0.45)
    photos = get_photos(seg, workdir, int(need_seconds * 0.6 / 4.5) + 1)
    mixed = []
    for i in range(max(len(vids), len(photos))):
        if i < len(photos):
            mixed.append(photos[i])
        if i < len(vids):
            mixed.append(vids[i])
    return mixed, illus


# ---------- video building ----------
def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def build_segment(seg, idx, voice, work):
    audio = work / f"a{idx:02d}.mp3"
    tts(seg["text"], voice, audio, SLUG)
    adur = duration(audio)
    vdur = adur + 0.6
    clips, illustrative = get_clips(seg, work, vdur)
    illustrative = illustrative or bool(seg.get("illustrative"))  # e.g. only close relatives of the species have footage

    # normalise clips and loop through them until vdur is covered
    parts, t, k = [], 0.0, 0
    while t < vdur:
        src, d = clips[k % len(clips)]
        d = min(d, vdur - t)
        if d < 0.5 and parts:
            break
        out = work / f"s{idx:02d}_{k:02d}.mp4"
        if src.suffix == ".jpg":
            frames = int(d * FPS) + 1
            zin = k % 2 == 0
            # whole animal always visible: fit the photo (no crop) over a blurred copy of itself,
            # with a very gentle zoom (max 4%) so nothing of the animal is cut off
            z = "min(1.0+0.0003*on,1.04)" if zin else "max(1.04-0.0003*on,1.0)"
            run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(src), "-t", f"{d:.3f}",
                 "-vf", "split[a][b];[a]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
                        "boxblur=40:4,eq=brightness=-0.18[bg];"
                        "[b]scale=3600:2040:force_original_aspect_ratio=decrease[fg];"
                        "[bg][fg]overlay=(W-w)/2:(H-h)/2,"
                        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},setsar=1",
                 "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(out)])
            parts.append(out)
            t += d
            k += 1
            continue
        start = 0.5 if duration(src) > d + 1 else 0
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start}", "-t", f"{d:.3f}", "-i", str(src),
             "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1",
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(out)])
        parts.append(out)
        t += d
        k += 1

    lst = work / f"s{idx:02d}.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    raw = work / f"s{idx:02d}_raw.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(raw)])

    # text overlays
    filters = []
    card_png = None
    if seg.get("specs"):
        card_png = work / f"card{idx:02d}.png"
        make_card(seg, card_png)
        filters.append(
            f"drawtext=fontfile={FONT}:text='#{seg['rank']}':fontsize=320:fontcolor=white:"
            f"borderw=10:bordercolor=black@0.7:x=(w-tw)/2:y=(h-th)/2:enable='lt(t,2.0)'")
    elif seg.get("rank") is not None:
        # "vs" episodes use rounds: `label` replaces "#N NAME", `big` replaces the big "#N" (e.g. "ROUND 3")
        label = esc(seg.get("label") or f"#{seg['rank']}  {seg['name'].upper()}")
        big = seg.get("big") or f"#{seg['rank']}"
        big_fs = 320 if len(big) <= 3 else max(120, int(1500 / len(big)))
        filters.append(
            f"drawtext=fontfile={FONT}:text='{label}':fontsize=64:fontcolor=white:"
            f"box=1:boxcolor=black@0.55:boxborderw=24:x=60:y=h-th-90")
        filters.append(
            f"drawtext=fontfile={FONT}:text='{esc(big)}':fontsize={big_fs}:fontcolor=white:"
            f"borderw=10:bordercolor=black@0.7:x=(w-tw)/2:y=(h-th)/2:enable='lt(t,2.2)'")
        if seg.get("stat"):
            filters.append(
                f"drawtext=fontfile={FONT}:text='{esc(seg['stat'])}':fontsize=52:fontcolor=#FFD23F:"
                f"box=1:boxcolor=black@0.55:boxborderw=18:x=60:y=60:enable='between(t,2.5,{max(3.0, adur - 1):.2f})'")
    elif seg.get("overlay"):
        filters.append(
            f"drawtext=fontfile={FONT}:text='{esc(seg['overlay'])}':fontsize=96:fontcolor=white:"
            f"borderw=8:bordercolor=black@0.7:x=(w-tw)/2:y=(h-th)/2:enable='lt(t,4)'")
    if illustrative or JOB.get("always_illustrative"):
        filters.append(f"drawtext=fontfile={FONT}:text='{esc(seg.get('illustrative_label') or JOB.get('illustrative_label', 'Illustrative footage'))}'"
                       f":fontsize=28:fontcolor=white@0.85:box=1:boxcolor=black@0.4:boxborderw=10:x=w-tw-40:y=h-th-40")
    filters.append(f"drawtext=fontfile={FONT}:text='{esc(JOB.get('brand', 'WILD RANK'))}'"
                   f":fontsize=34:fontcolor=white@0.8:x=w-tw-40:y=36")
    seg_out = work / f"seg{idx:02d}.mp4"
    if card_png:
        fc = (f"[0:v]{','.join(filters)}[b];[2:v]format=rgba[c];"
              f"[b][c]overlay=0:0:enable='gte(t,2.0)'[v];[1:a]adelay=200|200,apad[a]")
        inputs = ["-i", str(raw), "-i", str(audio), "-loop", "1", "-i", str(card_png)]
    else:
        fc = f"[0:v]{','.join(filters)}[v];[1:a]adelay=200|200,apad[a]"
        inputs = ["-i", str(raw), "-i", str(audio)]
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs,
         "-filter_complex", fc,
         "-map", "[v]", "-map", "[a]", "-t", f"{vdur:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "44100", str(seg_out)])
    return seg_out, raw, illustrative, adur


# ---------- subtitles ----------
def _chunks(text, maxlen=84):
    import re
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for snt in sents:
        words, cur = snt.split(), ""
        for w in words:
            if len(cur) + len(w) + 1 > maxlen and cur:
                out.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        if cur:
            out.append(cur)
    return out


def _ts(t):
    h, rem = divmod(t, 3600)
    m, sec = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int(round((sec % 1) * 1000)) % 1000:03d}"


def write_srt(segments, timings, field, path, max_t=None):
    """timings: list of (start, audio_duration) per segment. Text chunks are spread by length over the narration."""
    lines, n = [], 1
    for seg, (start, adur) in zip(segments, timings):
        text = seg.get(field)
        if not text:
            continue
        parts = _chunks(text)
        total = sum(len(p) for p in parts) or 1
        t = start + 0.2
        for p in parts:
            d = adur * len(p) / total
            if len(p) > 42:
                cut = p.rfind(" ", 0, len(p) // 2 + 6)
                p = p[:cut] + "\n" + p[cut + 1:]
            if max_t is not None and t >= max_t:
                break
            end = t + d - 0.05 if max_t is None else min(t + d - 0.05, max_t)
            lines.append(f"{n}\n{_ts(t)} --> {_ts(end)}\n{p}\n")
            n += 1
            t += d
    path.write_text("\n".join(lines), encoding="utf-8")


def write_short_subs(job, seg, n, adur, out_dir):
    """Subtitles for Short n (its audio is the segment narration, capped at 58 s)."""
    files = []
    if seg.get("short_text"):  # Short-only narration: subtitles follow it, not the long-video segment
        seg = {"text": seg["short_text"], "text_pt": seg.get("short_text_pt", "")}
    for field, lang in (("text", job.get("lang", "en")), ("text_pt", "pt")):
        if seg.get(field):
            sp = out_dir / f"{job['slug']}_short_{n}_{lang}.srt"
            write_srt([seg], [(0.0, adur)], field, sp, max_t=58.0)
            files.append(sp.name)
    return files


CARD_BG = (12, 14, 30, 225)
CY, MG = (0, 214, 255), (170, 80, 255)


def make_card(seg, path, accent=CY):
    """Transparent 1920x1080 PNG with a product spec panel on the left (Setup Rank)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, y0, x1 = 60, 150, 980
    lines = seg.get("specs", [])
    f_rank = ImageFont.truetype(FONT, 64)
    f_name = ImageFont.truetype(FONT, 50 if len(seg["name"]) <= 24 else 40)
    f_tag = ImageFont.truetype(FONT, 30)
    f_spec = ImageFont.truetype(FONT, 34)
    for_lines = []
    if seg.get("for"):
        cur = ""
        for w in ("Para quem: " + seg["for"]).split():
            test = f"{cur} {w}".strip()
            if d.textlength(test, font=f_tag) > (x1 - x0 - 72) and cur:
                for_lines.append(cur)
                cur = w
            else:
                cur = test
        for_lines.append(cur)
    h = 250 + 62 * len(lines) + 42 * len(for_lines) + (30 if for_lines else 0)
    d.rounded_rectangle([x0, y0, x1, y0 + h], radius=28, fill=CARD_BG, outline=accent, width=4)
    d.text((x0 + 36, y0 + 28), f"#{seg['rank']}", font=f_rank, fill=accent)
    if seg.get("tier"):
        tw = d.textlength(seg["tier"], font=f_tag)
        d.rounded_rectangle([x1 - tw - 70, y0 + 40, x1 - 30, y0 + 88], radius=20, fill=MG)
        d.text((x1 - tw - 50, y0 + 46), seg["tier"], font=f_tag, fill=(255, 255, 255))
    d.text((x0 + 36, y0 + 118), seg["name"], font=f_name, fill=(255, 255, 255))
    y = y0 + 205
    for ln in lines:
        d.ellipse([x0 + 40, y + 12, x0 + 54, y + 26], fill=accent)
        d.text((x0 + 72, y), ln, font=f_spec, fill=(230, 235, 245))
        y += 62
    y += 14
    for fl in for_lines:
        d.text((x0 + 36, y), fl, font=f_tag, fill=accent)
        y += 42
    img.save(path)


def make_short(seg_file, raw_file, seg, out, illustrative=False, audio=None):
    # audio: optional Short-only narration (seg["short_text"]) that opens on the hook instead of "Number N: ..."
    d = min(duration(audio) + 0.4, 58.0) if audio else min(duration(seg_file), 58.0)
    a_src = str(audio) if audio else str(seg_file)
    label = seg.get("short_label") or seg.get("label") or f"#{seg['rank']} {seg['name'].upper()}"
    fs = 78 if len(label) <= 16 else max(44, int(78 * 16 / len(label)))
    top = esc(label)
    # whole frame visible in the vertical Short (no 9:16 centre crop that cuts the animal):
    # full 16:9 frame across the width, blurred copy fills the rest
    vf = ("split[sa][sb];[sa]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          "boxblur=30:4,eq=brightness=-0.2[sbg];[sb]scale=1080:-2[sfg];[sbg][sfg]overlay=(W-w)/2:(H-h)/2,setsar=1,"
          f"drawtext=fontfile={FONT}:text='{top}':fontsize={fs}:fontcolor=white:box=1:boxcolor=black@0.6:"
          f"boxborderw=26:x=(w-tw)/2:y=220,"
          f"drawtext=fontfile={FONT}:text='{esc(JOB.get('short_footer', 'Full ranking on Wild Rank'))}'"
          f":fontsize=46:fontcolor=#FFD23F:box=1:boxcolor=black@0.6:boxborderw=18:x=(w-tw)/2:y=h-360")
    hook = (seg.get("hook") or "").strip()
    card_at = 2.0
    if hook:
        # big hook text in the first seconds (stops the scroll), the spec card only comes in after it
        hs = 120 if len(hook) <= 12 else max(64, int(120 * 12 / len(hook)))
        vf += (f",drawtext=fontfile={FONT}:text='{esc(hook)}':fontsize={hs}:fontcolor=#FFD23F:"
               f"borderw=8:bordercolor=black:x=(w-tw)/2:y=1330:enable='lt(t,3.2)'")
        card_at = 3.2
    if illustrative or JOB.get("always_illustrative"):
        vf += (f",drawtext=fontfile={FONT}:text='{esc(JOB.get('illustrative_label', 'Illustrative footage'))}'"
               f":fontsize=30:fontcolor=white@0.85:"
               f"box=1:boxcolor=black@0.4:boxborderw=10:x=(w-tw)/2:y=h-260")
    card = Path(raw_file).with_name("card" + Path(raw_file).name[1:].replace("_raw.mp4", ".png"))
    if seg.get("specs") and card.exists():
        im = Image.open(card)
        im = im.crop(im.getbbox())
        cw = 860 if hook else 1000
        im = im.resize((cw, int(im.height * cw / im.width)))
        cs = card.with_name(card.stem + "_short.png")
        im.save(cs)
        fc = f"[0:v]{vf}[b];[2:v]format=rgba[c];[b][c]overlay=(W-w)/2:H-h-430:enable='gte(t,{card_at})'[v]"
        run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(raw_file), "-i", a_src, "-loop", "1",
             "-i", str(cs), "-t", f"{d:.3f}", "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", str(out)])
        return
    run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(raw_file), "-i", a_src, "-t", f"{d:.3f}",
         "-map", "0:v", "-map", "1:a", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", str(out)])


def thumb_pair_image(pair, workdir):
    """Two exact-animal Pixabay photos side by side (for "A vs B" thumbnails)."""
    halves = []
    for spec in pair:
        hits = search_photos(spec["query"], spec.get("must"), allow_used=True)
        if spec.get("id"):
            hits = [h for h in hits if h["id"] == spec["id"]] or hits
        if not hits:
            return None
        h = hits[0]
        p = workdir / f"thumb_{h['id']}.jpg"
        p.write_bytes(request_retry("GET", h.get("largeImageURL") or h["webformatURL"]).content)
        credits.append({"id": h["id"], "type": "thumb-photo", "user": h.get("user"), "page": h.get("pageURL"),
                        "query": spec["query"], "tags": h.get("tags")})
        im = Image.open(p).convert("RGB")
        tw, th = 640, 720
        sc = max(tw / im.width, th / im.height)
        im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1))
        fx = spec.get("focus_x", 0.5)
        left = int(min(max(im.width * fx - tw / 2, 0), im.width - tw))
        top = int((im.height - th) / 2)
        halves.append(im.crop((left, top, left + tw, top + th)))
    img = Image.new("RGB", (1280, 720))
    img.paste(halves[0], (0, 0))
    img.paste(halves[1], (640, 0))
    ImageDraw.Draw(img).rectangle((634, 0, 646, 720), fill=(255, 210, 63))
    return img


def make_thumb(src_video, text_lines, out, pair_img=None):
    frame = out.with_suffix(".frame.jpg")
    if pair_img is not None:
        pair_img.save(frame)
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", str(src_video), "-frames:v", "1", str(frame)])
    img = Image.open(frame).convert("RGB").resize((1280, 720))
    img = ImageEnhance.Brightness(img).enhance(0.75 if pair_img is None else 0.95)
    img = ImageEnhance.Contrast(img).enhance(1.25)
    d = ImageDraw.Draw(img)
    y = 70
    if pair_img is not None:
        # "A vs B": the animals' faces sit in the upper half, so the text goes to the bottom
        y = 720 - 40 - sum((120 if i == 0 else 84) + 24 for i in range(len(text_lines)))
    for i, line in enumerate(text_lines):
        size = 120 if i == 0 else 84
        f = ImageFont.truetype(FONT, size)
        color = (255, 210, 63) if i == 0 else (255, 255, 255)
        d.text((60, y), line, font=f, fill=color, stroke_width=8, stroke_fill=(0, 0, 0))
        y += size + 24
    img.save(out, quality=92)
    frame.unlink(missing_ok=True)


def main(job_path):
    job = json.loads(Path(job_path).read_text())
    global SLUG, JOB
    JOB = job
    slug = job["slug"]
    SLUG = slug
    out_dir = Path("out") / slug
    work = Path("work") / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    voice = pick_voice(job)

    segments = job["segments"]
    seg_files, raw_files, illus_flags, audio_durs = [], [], [], []
    for i, seg in enumerate(segments):
        out, raw, illus, adur = build_segment(seg, i, voice, work)
        audio_durs.append(adur)
        illus_flags.append(illus)
        seg_files.append(out)
        raw_files.append(raw)

    lst = work / "final.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in seg_files))
    final = out_dir / f"{slug}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final)])

    files = [final.name]
    timings, t0 = [], 0.0
    for sf, ad in zip(seg_files, audio_durs):
        timings.append((t0, ad))
        t0 += duration(sf)
    for field, lang in (("text", job.get("lang", "en")), ("text_pt", "pt")):
        if any(sg.get(field) for sg in segments):
            sp = out_dir / f"{slug}_{lang}.srt"
            write_srt(segments, timings, field, sp)
            files.append(sp.name)
    for n, rank in enumerate(job.get("shorts", []), 1):
        i = next(k for k, s in enumerate(segments) if s.get("rank") == rank)
        sp = out_dir / f"{slug}_short_{n}.mp4"
        s_audio = None
        if segments[i].get("short_text"):
            s_audio = work / f"short{i:02d}.mp3"
            tts(segments[i]["short_text"], voice, s_audio, SLUG)
        make_short(seg_files[i], raw_files[i], segments[i], sp, illus_flags[i], audio=s_audio)
        files.append(sp.name)
        files += write_short_subs(job, segments[i], n, duration(s_audio) if s_audio else audio_durs[i], out_dir)

    thumb_src = raw_files[next(k for k, s in enumerate(segments) if s.get("rank") == job.get("thumb_rank", 1))]
    thumb = out_dir / f"{slug}_thumb.jpg"
    pair_img = None
    if job.get("thumb_pair"):
        try:
            pair_img = thumb_pair_image(job["thumb_pair"], work)
        except Exception as e:  # never lose a render over the thumbnail
            print(f"thumb_pair failed: {e}")
    make_thumb(thumb_src, job["thumbnail_text"], thumb, pair_img)
    files.append(thumb.name)

    for f in work.glob("tts_*.mp3"):
        (out_dir / f.name).write_bytes(f.read_bytes())
    cm = [c for c in credits if str(c.get("type", "")).startswith("commons")]
    if cm:
        seen, lines = set(), []
        for c in cm:
            if c["id"] in seen:
                continue
            seen.add(c["id"])
            lines.append(f'{c["id"].replace("File:", "")} — {c["user"]} — {c["licence"]} — {c["page"]}')
        cp = out_dir / f"{slug}_credits.txt"
        cp.write_text("Wikimedia Commons footage (licence allows commercial use):\n" + "\n".join(lines) + "\n", encoding="utf-8")
        files.append(cp.name)
    manifest = {"slug": slug, "duration": duration(final), "files": files, "credits": credits,
                "chars": sum(len(s["text"]) for s in segments)}
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(json.dumps(manifest, indent=2))


def short_subs_only(job_path):
    """Build Short subtitle files for an already rendered job from the narration cached in its release."""
    import hashlib
    job = json.loads(Path(job_path).read_text())
    slug = job["slug"]
    out_dir = Path("out") / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    voice = job.get("voice_id") or DEFAULT_VOICE
    for n, rank in enumerate(job.get("shorts", []), 1):
        seg = next(s for s in job["segments"] if s.get("rank") == rank)
        key = hashlib.md5(f"{voice}|{seg['text']}".encode()).hexdigest()[:16]
        r = requests.get(f"{REPO_RELEASES}/{slug}/tts_{key}.mp3", timeout=60)
        if not r.ok:
            print(f"short {n}: cached narration not found ({r.status_code})")
            continue
        mp3 = out_dir / f"tts_{key}.mp3"
        mp3.write_bytes(r.content)
        for f in write_short_subs(job, seg, n, duration(mp3), out_dir):
            print(out_dir / f)
        mp3.unlink()


if __name__ == "__main__":
    if sys.argv[1] == "--short-subs":
        short_subs_only(sys.argv[2])
    else:
        main(sys.argv[1])

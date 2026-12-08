"""Writes metrics/dashboard/studio.json and events.json from the CSVs (files attached to the dashboard)."""
import csv, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "dashboard"); os.makedirs(out, exist_ok=True)
def num(v):
    if v in ("", None): return None
    try: return float(v) if "." in v else int(v)
    except ValueError: return None
studio = []
for r in csv.DictReader(open(os.path.join(here, "channel_snapshots.csv"), encoding="utf-8")):
    studio.append({"date": r["date"], "time": r["time"], "channel": {"wildrank": "Wild Rank", "setuprank": "Geladeira da Vó", "geladeiradavo": "Geladeira da Vó"}.get(r["channel"], r["channel"]),
                   "source": r["source"], "subscribers": num(r["subscribers"]), "views_28d": num(r["views_28d"]),
                   "watch_hours_28d": num(r["watch_hours_28d"]), "notes": r["notes"]})
events = [{"n": int(r["n"]), "date": r["date"], "channel": {"Setup Rank": "Geladeira da Vó"}.get(r["channel"], r["channel"]), "change": r["change"]}
          for r in csv.DictReader(open(os.path.join(here, "events.csv"), encoding="utf-8"))]
json.dump(studio, open(os.path.join(out, "studio.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(events, open(os.path.join(out, "events.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(studio), "snapshots,", len(events), "events")

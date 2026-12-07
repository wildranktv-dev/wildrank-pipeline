# Growth log — every change made by the weekly growth review (newest first)

## 2026-12-07 — weekly review (re-run on Monday; the Sunday 06/12 firing failed at start with "access denied")
- insights.md: weekly numbers, views/hour ranking, new hypothesis "physical-power numbers beat endurance records" (Wild
  Rank Shorts, 13 vs 2), Setup Rank "category beats title" (mouse Shorts 116–136 vs others 27–50), 21:00 mid-test read,
  vidIQ benchmark (our Shorts at the median, long videos below it). Reason: our own Metricool data.
- engagement-playbook.md: Shorts section gets the 72 h rule (confirmed twice), the "Related video" link on every Short,
  and the two data-backed packaging notes. Reason: own data + vidIQ Related Links guidance.
- topics.md reordered: fastest-animals → lion-vs-tiger → best-jumpers → tiny-giants (NEW) → loudest → superheroes
  (still date-locked to 18/12). Reason: all 1k+ Shorts are force/speed numbers; lion vs tiger = search demand + "vs" format
  slot; tiny-giants packages our only proven Short pattern.
- topics-setup.md: after the two date-locked topics (Natal 08/12, mitos 10/12) mouse topics move up; NEW "Superlight 2 SE
  vs Superlight 2: vale a pena?" (real Logitech launch in Brazil, Oct 2026) and NEW "Mouse gamer barato por faixa de preço".
  Reason: mouse is Setup Rank's best category in every metric.
- Posting times: NO change. 21:00 test runs until 15/12 (Wild Rank 21:00 is the best slot so far, n=4; Setup Rank 21:00
  looks weak but is confounded by product category, n=2).
- Scheduled Shorts: NO title changes. Two old Wild Rank titles without a number (leafcutter 08/12 12:00, hyena 08/12
  18:00) would justify it, but the localize workflow matches Shorts by the exact job `short_titles` and jobs/*.json must
  not be touched here, so changing them would cost the pt-BR subtitles/title.
- Found (reported, not fixed): localize workflow fails ~half of its runs with HTTP 403 on channels.list — most likely YouTube API
  daily quota exhaustion: every run re-checks captions of every already-localized video (~25 × captions.list).
  Re-check same day: failures started 04/12 and grow with the video count; every day all runs from 08–15 UTC (right
  after the quota reset at midnight Pacific) succeed and the failures cluster later, but some late runs still succeed,
  so the cause is likely but not proven (the script does not print the error reason). Impact so far: none — the last
  successful run shows all 25 published Wild Rank videos/Shorts with pt-BR + en subtitles and pt-BR title; a video
  published late in the day may wait until the next morning.

## 2026-12-01 — manual review (owner request)
- Long videos moved 18:00 → 16:00 (both channels); production runs moved 15:17 → 10:43.
- Shorts: 3/day every day at 12:00, 18:00, 21:00 (21:00 = 2-week test started 01/12).
- Added "Continuous improvement" section to CLAUDE.md and created the weekly growth review scheduled task (Sundays).

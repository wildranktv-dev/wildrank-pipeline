# Growth log — every change made by the weekly growth review (newest first)

## 2026-12-27 — weekly review
- Policy watch: nothing new (7 d / next 90 d); own audit OK on both channels (details in policy-watch.md). Minor finding: QV uploads show
  audio language pt-PT for their first ~30 h (API) -> owner decision (Studio upload defaults to Português (Brasil)).
- New read-only automation: `.github/workflows/comments.yml` + `metrics/read_comments.py` (audience comments of both channels, Sundays
  09:17 BRT, before this review) -> metrics/comments_week.csv. Reason: PÚBLICO NA HISTÓRIA needs the most-liked idea and no cloud session
  could read comments without the owner's Chrome.
- New read-only metric: `metrics/long_views.py` as a step of geladeira-views (hourly) -> metrics/long_views.csv. Reason: the Geladeira
  special was in no table (geladeira_velocity is Shorts-only) and long-form watch hours are the monetization route.
- Playlists: playlists.json `_qvl` + localize.py rule (qvl* -> "Quem venceria? Especiais longos de animais (onça, tubarão, orca)"),
  created automatically by localize. Reason: specials in their own searchable playlist, not mixed with the Shorts duels.
- `exp: duelo-curto` closed in insights.md (views equal, retention up; stays 45–55 s).
- Studio items NOT done (no Chrome in this session): Geladeira playlist "Férias na casa da vó", home-tab sections with the newest long
  video on top, related video on Shorts since 26/12 19:00/19:30, 3-thumbnail tests of qvl01 and especial-ceia-da-vo, notification bell,
  Investigação, viewed-vs-swiped -> listed for the Insights agents (today 16:47 / 17:17, they have the owner's Chrome).
- Scheduled posts: NO changes (QV until 30/12 18:02, Geladeira until 28/12 21:00, no same-minute pairs, draft 27/12 16:00 untouched).

## 2026-12-20 — weekly review
- Policy watch: nothing new in the last 7 days; logged the May 2026 AI-label change (photorealistic only, low risk for 2D) and the Dec 2026 ads-policy trim
  (advertisers only) in policy-watch.md. No CLAUDE.md or task-prompt change needed for policy.
- Geladeira: `exp: quando` CLOSED (3 of 3 in the top quarter); topics-geladeira.md gets a Réveillon block of 5 original "Quando..." topics for 26–31/12 and the
  TV-sequel topic is marked dropped. Reason: "Quando" 48 h median 6,167 vs 1,361 for "POV:" standalones; exp: sequencia closed negative on 19/12.
- Hoot & Zip: Real-Life Powers formally CLOSED by the numbers (0.2/h vs duels 0.7/h); topics-hootzip.md +5 duels of famous giants with documented real
  encounters (queue back to 9). Reason: the only breakout is Polar Bear vs Hippo; birds/small animals are the bottom.
- engagement-playbook.md: new "Confirmed by our own numbers (20/12)" block (Quando + object; giants > hero powers; Shorts custom cover as a tool).
- JOURNEY.md: milestone "100 inscritos" (Geladeira, 19/12) and Passo a passo items 10–11.
- Scheduled posts: NO changes (Hoot & Zip all private at slot − 4 h; Geladeira 21/12 filled; no duplicates; Powers drafts untouched).
- Posting times: NO change (12:00 looks strongest on Geladeira but every "Quando" test aired at 12:00 — confounded).
- Found (reported, not fixed): task "Hoot & Zip — áudio em português" suspended since 18/12 22:06 (owner's computer absent) → 3 Shorts private past their
  slot, 6 by tonight. Also: this weekly task's own prompt still says "2 h before the slot"; the rule in force is TIMING v2 (4 h) — followed 4 h.

## 2026-12-13 — weekly review
- 21:00 Short slot test (01–15/12) CLOSED, both channels keep 3 Shorts/day (12:00, 18:00, 21:00). CLAUDE.md step 6
  updated. Reason: with the series held constant, 21:00 is not weaker (Wild Rank superpowers 21:00 median 349 vs 18:00
  179; bites 21:00 1,198 vs 18:00 1,150; Geladeira 21:00 at the channel median). Raw medians are confounded by content.
- Wild Rank long-video rule: at least 1 of every 2 long videos is a head-to-head with real data (was 1 in 3 "vs or
  myth"). CLAUDE.md "Both channels" updated. Reason: lion vs tiger 444 views / 16 h in ~4 days = 58% of the channel's
  long-form watch time; the myth list was the weakest long (23 views).
- topics.md: NEW orca-vs-great-white first (Mon 14/12), NEW hippo-vs-crocodile after superheroes; tiny-giants stays
  next. Reason: A vs B evidence above + documented real interactions (sourceable, honest).
- shorts-queue.md: best-jumpers Shorts (short_text) moved ahead of the 2 lion-vs-tiger history Shorts; flea Short last
  (needs re-render); 9 retired Setup Rank Shorts archived (never to be scheduled). CLAUDE.md step 6: queue order =
  top of shorts-queue.md, weekly review may reorder by evidence. Reason: every Short published 09–11/12 with the old
  "Number N" long-segment narration is weak (13–165 views in lagged Metricool data) and `exp: short-text` could not
  start before 19/12 anyway.
- topics-geladeira.md: `exp: verdade-universal` closed (confirmed, top 3 vs bottom 3); new priority block of 9 avulsos
  (5 moved up, 4 NEW original: gaveta de tampas, pano de prato no ombro, capa de plástico do sofá, garrafa térmica).
  Reason: the 3 fastest episodes are all universal-truth objects.
- engagement-playbook.md: new "Confirmed by our own numbers" section (A vs B, universal-truth object, 21:00).
- Scheduled posts: NO changes (Wild Rank scheduled to 18/12, Geladeira to 14/12 by the daily run; nothing broken).
- Posting times: no change beyond closing the test.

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

- 18/12/2026 (sessão com o Chrome do dono): Geladeira — 7 episódios novos na playlist "todos os episódios" (26), Ceia partes 5 e 6
  na playlist da Ceia (6, em ordem), descrição da playlist geral sem "3D" e com termos de busca, seção "A Ceia da Vó" em 2º na
  página inicial (logo após "Para si"). Capa e foto de perfil novas já estavam no canal. Hoot & Zip — seção "Who Would Win?
  Animal Duels" em 2º na página inicial; descrição do canal: "a new animal duel every day" e áudio em português.


- 21/12/2026 (Quem Venceria?): capa nova em português publicada; as 8 playlists antigas em inglês ficaram PRIVADAS (Studio > playlist > https://studio.youtube.com/playlist/<id>/edit > Visibilidade > Privada > Guardar). Playlists novas em português ficam para a produção.

## 2026-12-23 17:25 — Geladeira: playlist "Coisas que só acontecem na casa da vó" (agente de Insights, com o "sim" do dono na conversa)
- Criada no Studio (pública, ordem por data): ventilador, sacola de sacolas, carregador, sofá de plástico, lata de biscoito, controle remoto.
  Descrição com "casa da vó", #casadavó #humor. Nova seção "Playlist única" na página inicial (publicada; ficou no fim do esquema,
  o arrastar não funcionou pela automação — subir para depois da Ceia manualmente se quiser).
- Pendente: "Férias na casa da vó" em 25/12, quando sair o capítulo 1.

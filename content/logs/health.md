# Health log

## 2026-11-10T22:58Z ALERT
- Stories lead is only to Nov 13 19:00Z (about 3 days, under 5): IG/FB Stories have 6 future items each and no Zion stories. IG/FB Reels (last Nov 21) and TikTok (Nov 21) are fine. Zion Part 3 (~Nov 15) and the Zion film (Nov 19) still do not exist; recommended three days running, so escalated.
- yt-link cron (19:37Z) skipped again (second day in a row); I dispatched it once (run 42918744862). Proposed a second schedule (I23).
- No failed runs in 24 h, no missed posts, no duplicates. 21 pending comments, none overdue; Zion P2 premiere comment is queued for Nov 12 20:05Z.
- YouTube 13 subs (12 yesterday, 8 on Nov 3), 4,057 views (3,990), long-form watch about 8.2 h of 8,000 (5.6 yesterday). RELATED_VIDEO is 38 views and 377 min, so the Short-to-film link works. Median public Short 19 views; "Shot twice, he crawled 12 miles" at 615 is the standout (person + number).
- Details: content/metrics/health_2026-11-10.md. COMPASS rows I05, I11 changed; I22 and I23 added.

## 2026-11-11T23:00Z ALERT
- Zion Part 3 (~Nov 15) and the Zion film (Nov 19) still have no script/assets in the repo (4th report, I05). Stories lead only to Nov 13 19:00Z (4 future items per platform, I22, 2nd report). Reels/TikTok lead to Nov 21 is fine.
- yt-link cron (19:37Z) skipped a third day; dispatched once (run 43115856683). Backup schedule (I23) still not implemented.
- No real failures in 24 h, 0 missed posts, no duplicates, 19 pending comments none overdue. Zion Short tb-0953M_T8 went public on time with title intact.
- YouTube 13 subs (flat), 4,434 views (+377), RELATED_VIDEO 43 views / 407 min; long-form about 8-9 h of 8,000. Best Short still "crawled 12 miles" 621; no new outliers. IG 131 followers, FB 152 flat. Repo .git 152 MB, fine.
- Details: content/metrics/health_2026-11-11.md. COMPASS rows I05, I11, I22, I23 updated.

## 2026-11-12T23:05Z ALERT
- yt-link failed: cron 19:37Z skipped a 4th day; my two dispatches (43324065641 KeyError 'videos' because metrics had no YouTube data; 43324513392 failed in step "Link", detail not retrievable, debug artifact uploaded). Last good run 01:47Z. Not retried further; owner cookie re-export only if it keeps failing (I25, I23 still not implemented).
- YouTube OAuth token died ~18:58Z (yt-followup failed 4x, metrics 20:54Z empty); owner re-authorized 22:25Z, yt-followup now OK, comments posted ~4 h late (I22).
- Zion Part 3 (~Nov 15) and Zion film (Nov 19) still have no script/assets (5th report, I05). Stories lead only to Nov 13 19:00Z (3rd report, I24). Reels/TikTok lead to Nov 21 OK. 0 missed posts, no duplicates; Zion P2 premiere 1KUANk1uGtU public on time.
- YouTube 14 subs (13), 4,871 views (+437), long-form about 10.5 h of 8,000. New best Short: "Three thousand elk in one winter" 1,328 views, 5 subs (about 30x median 39; animal + number). IG 133 followers, FB 152.
- Details: content/metrics/health_2026-11-12.md. COMPASS rows I02, I03, I05, I11, I22, I23, I24 (renumbered Stories), I25, I26 updated.

## 2026-11-13T23:00Z ALERT
- yt-link is down: Studio session logged out ("studio status: login", exit 2) in 4 runs since 11-13 00:41Z, incl. my single dispatch today (43523077497). Cron 19:37Z skipped a 5th day (I23 unbuilt). OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried further (I17, I25).
- No IG/FB Stories queued at all (4th report, I24). Zion Part 3 (~11-15) and Zion film (11-19) still have no script/assets (6th report, I05). Reels lead to 11-21 OK; TikTok OK.
- No other failed runs, 0 missed posts, no duplicates, 14 pending comments none overdue; Zion Shorts zscU0YPpl_Y and 6sIg9L_rgX4 public with titles intact.
- YouTube 16 subs (+2), 5,621 views (+750), long-form about 11-12 h of 8,000. Kolob ledge Short 444 views at 24 h (9x median 47); elk still best at 1,328. IG top 1,822/1,809 (12x median 155), TikTok top 1,803; hard-number/news hooks win everywhere. IG 136 followers, FB 152.
- Details: content/metrics/health_2026-11-13.md. COMPASS rows I02, I05, I11, I17, I20, I23, I24, I25, I26 updated.

## 2026-11-14T23:05Z ALERT
- Zion Part 3 (premiere ~11-15, tomorrow) and Zion film (11-19) still have no script/assets (7th report, I05). IG/FB Stories queue empty (5th report, I24b). Reels lead to 11-21 and TikTok OK.
- yt-link recovered: owner cookies renewed, run 20:45Z linked 6 Zion Shorts. 19:37Z cron skipped a 6th day; I added backup cron 03:41Z to yt-link.yml (fd122b2), verify 11-15.
- No failed runs, 0 missed posts, no duplicates, 12 pending comments none overdue.
- YouTube 17 subs (16), 6,547 views (+926; +3,504 in 7 d), long-form about 11.0 h of 8,000. New #2 Short: Zion dog-died 1,042 views (18x median 58, animal + hour). RELATED_VIDEO 48 views unchanged. Repo .git 152 MB.
- Details: content/metrics/health_2026-11-14.md. COMPASS rows I02, I05, I11, I17, I18, I20, I23b-I26b updated, I27 added.

## 2026-11-15T23:00Z ALERT
- Zion Part 3 (due ~11-15) is NOT public and content/zion has no p3/film files (8th report, I05); Zion film 11-19 also nothing. IG/FB Stories queue still empty (6th report, I24b). Reels lead to 11-21 OK.
- yt-link: no run since 11-14 20:56Z; backup cron 03:41Z did not fire and 19:37Z skipped a 7th day (I11). Dispatched once 22:53Z (run 43771798742, result unconfirmed). No cookie/login failure seen.
- 0 failed runs in 24 h, 0 missed posts, no duplicates, 10 pending comments (private Shorts) none overdue; Zion Shorts T5BjlD54g9Y, vfEdsxIDZZ0 public on time, titles intact.
- YouTube 17 subs (flat), 7,158 views (+611), long-form about 14-15 h of 8,000. RELATED_VIDEO 66 views/580 min. IG 146 followers; IG 1,364/1,463 and TikTok 1,638 outliers (8-9x median) on Angels Landing deaths/dog/5-tons-waste hooks; the same Angels deaths Short got only 13 YT views.
- Details: content/metrics/health_2026-11-15.md. COMPASS rows I02, I05, I11, I20, I23b, I24b updated.

## 2026-11-16T23:00Z ALERT
- Zion Part 3 (due ~11-15) still NOT public and content/zion has no p3/film files (9th report, I05, ESCALATED); Zion film 11-19 (3 days) has nothing. IG/FB Stories queue empty (7th report, I24b). Reels/TikTok lead only to 11-21 (4.9 days, under the 5-day bar), nothing queued after.
- yt-link: 19:37Z cron skipped an 8th evening (I11); dispatched once 22:54Z (run 43974385904, result unconfirmed). 02:49Z and 12:08Z runs were OK.
- 0 failed runs in 24 h, 0 missed posts, no duplicates, 8 pending comments none overdue; Zion Shorts lake-350-ft and mountain-fell public on time, titles intact.
- YouTube 19 subs (+7 in 7 d), 7,243 views (+3,253 in 7 d), long-form about 31 h of 8,000. RELATED_VIDEO 109 views/1,310 min. Public Shorts median 66; Zion lake 350 ft 1,134 views (17x) in <1 day, TikTok 5 tons waste 6,452 (38x median 171), IG 17 deaths 2,085 (12x). IG 160 followers, FB 152 flat.
- Details: content/metrics/health_2026-11-16.md. COMPASS rows I05, I11, I24b updated, I29 added.

## 2026-11-17T23:00Z ALERT
- Zion Part 3 (due ~11-15) still NOT public, no p3/film files (10th report, I05); Zion film 11-19 is 2 days away with nothing. IG/FB Reels last slot 11-21 20:00Z (3.9 days), TikTok 11-21 03:00Z (3.2 days), Stories queue empty (8th report): posting stops after Nov 21 without an owner decision (I29).
- yt-link: 19:37Z cron skipped a 9th evening (I11); dispatched once 22:53Z (run 44194425233, result unconfirmed). Last good run 12:34Z.
- 0 failed runs in 24 h, 0 missed posts, no duplicates, 6 pending comments none overdue; Zion Shorts Hoover Dams and 430-people public on time, titles intact.
- YouTube 20 subs (+1), 9,616 views (+2,373 in 24 h), long-form about 36.8 h of 8,000. RELATED_VIDEO 125 views/1,512 min. Hoover Dams Short 1,024 views in <1 day (14x median 72); TikTok 5 tons waste 7,663 (45x). IG 160 followers, FB 152 flat.
- Details: content/metrics/health_2026-11-17.md. COMPASS rows I02, I03, I05, I11, I20, I23, I24b, I29 updated.

## 2026-11-18T23:00Z ALERT
- Lead time: IG/FB Reels last slot 11-21 20:00Z (3.0 days), TikTok 11-21 03:00Z (2.2 days), Stories queue empty (10th report): posting stops after Nov 21 without owner decision (I05/I29). Progress: Zion P3 production started today (script, TTS, media list, AI stills committed); P3 and Zion film (11-19) not on YouTube yet.
- yt-link: 19:37Z cron skipped a 10th evening (I11); dispatched once 22:56Z (run 44416234536). Last good run 12:24Z.
- 0 failed runs in 24 h, 0 missed posts, no duplicates, 4 pending comments none overdue; lumber and Cable Mountain Shorts public on time, titles intact.
- YouTube 23 subs (+3), 9,658 views, long-form about 39.9 h of 8,000. RELATED_VIDEO 143 views/1,836 min. Zion lumber-on-a-wire Short 1,146 views in <1 day (16x median 72). TikTok metrics fetch errored (I31). Repo .git 152 MB.
- Details: content/metrics/health_2026-11-18.md. COMPASS rows I02, I03, I05, I11, I20, I23, I24b, I29 updated, I31 added.

## 2026-11-19T23:00Z ALERT
- Lead time: IG/FB Reels last slot 11-21 20:00Z (1.9 days), TikTok 11-21 03:00Z (1.2 days), Stories queue empty (11th report): posting stops after Nov 21 without new items (I05/I29, 4th report). Zion film (due today 11-19) and P3 are NOT on YouTube; P3 script/TTS files exist, no film files.
- yt-link: 19:37Z cron skipped an 11th evening (I11); dispatched once 22:54Z (run 44632836299, result unconfirmed). Last good run 12:18Z.
- 0 failed runs in last 40, 0 missed posts, no duplicates, 2 pending comments (private Shorts) none overdue; Lodge-burned and deer/cougar Shorts public on time, titles intact.
- YouTube 23 subs (flat), 11,908 views (+2,250 in 24 h), long-form about 46.6 h of 8,000 (+6.7 h). RELATED_VIDEO 164 views/2,155 min. Public Shorts median 82; lumber wire 1,148, lake 1,142, dog 1,062; deer/cougar 366 at 5 h. TikTok fetch recovered (I31 closed).
- Details: content/metrics/health_2026-11-19.md. COMPASS rows I02, I03, I05, I11, I20, I23, I24b, I29, I30, I31 updated.

## 2026-11-20T23:00Z ALERT
- Lead time: IG/FB Reels last slot 11-21 20:00Z (~21 h), TikTok last 11-21 03:00Z (~4 h), Stories queue empty (12th report): posting stops after Nov 21 (I05/I29, 5th report). PROGRESS: Zion Part 3 "The Impossible Tunnel" (30zzYRt_Mgk, 10:37) went public 18:31Z, but no Shorts/Reels/Stories exist for it and the Zion film (due 11-19) is still missing.
- yt-link: 19:37Z cron skipped a 12th evening (I11); dispatched once 22:56Z (run 44832983199, in progress). Last good run 12:21Z. yt-publish 18:26Z and zion-p3-build 18:00Z failed once, both fixed and green on re-run.
- 0 missed posts, no duplicates, comment sweeps and followups OK, no viewer comments.
- YouTube 25 subs (+2), 13,316 views (+1,408), long-form about 51.2 h of 8,000 (+4.6 h). RELATED_VIDEO 174 views/2,368 min. Public Shorts median 85; "80 deer became 600" 982 (11.5x). IG 161 followers, median 166, Cable Mountain 1,533; FB 152 flat; TikTok median 168. Repo .git 159 MB.
- Details: content/metrics/health_2026-11-20.md. COMPASS rows I02, I03, I05, I11, I20, I23, I24b, I29, I30 updated.

## 2026-11-21T23:00Z ALERT
- Lead time: IG/FB Reels last slot 11-26 20:00Z (4.9 days), TikTok 11-27 00:00Z (5.1 d), Stories last 11-25 02:00Z (3.1 d). All queued items are Zion P3 Shorts; nothing exists for the Zion film (public 11-21 00:56Z, 27 views) and nothing after 11-27 (I29, 6th report, I33 new).
- Spotify: Zion film posted on EN; ES blocked, film_es.m4a missing (I32).
- yt-link: 19:37Z cron skipped a 13th evening (I11); dispatched once 22:56Z (run 44959285290). Runs 01:07Z and 11:54Z OK.
- 0 real failures, 0 missed posts, no duplicates, 10 pending comments none overdue, no viewer comments.
- YouTube 26 subs (+1), 14,540 views (+1,224; +7,993 in 7 d), long-form about 55.0 h of 8,000 (+3.8 h). RELATED_VIDEO 182 views/2,553 min (14 min/view). Median Short 85; lake-700-years 1,030 (12x). IG 163 followers, FB 152 flat, TikTok median 171 (top 8,387).
- Details: content/metrics/health_2026-11-21.md. COMPASS rows I02, I03, I05, I11, I20, I23, I24b, I29, I30 updated; I32, I33 added.

## 2026-11-22T22:40Z ALERT
- Lead time: IG/FB Reels last slot 11-26 20:00Z (3.9 days, under 5), Stories last 11-25 02:00Z (2.1 d), TikTok 11-27 00:00Z (5.1 d). All queued items are Zion P3; nothing for the Zion FILM (63 views, P3 18) and nothing after 11-27 (I29, 7th report; I33).
- yt-link: 19:37Z cron skipped a 14th evening (I11); dispatched once ~22:35Z. Last good run 12:07Z. GRAWb3Xymmw and NNK2KmB2RIg await linking.
- 0 real failures, 0 missed posts, no duplicates, 8 pending comments none overdue, no viewer comments. Spotify ES for the film still blocked (I32).
- YouTube 28 subs (+2), 15,992 views (+1,452; +8,834 in 7 d), long-form about 58.9 h of 8,000 (+3.9 h). RELATED_VIDEO 205 views/2,835 min (13.8 min/view). Median Short 85; "146 tons of dynamite" 648 (7.6x). IG 165 followers, FB 152 flat, TikTok median 170.
- Details: content/metrics/health_2026-11-22.md. COMPASS rows I02, I05, I11, I20, I23, I24b, I29, I33 updated.

## 2026-11-23T23:00Z ALERT
- Lead time: IG/FB Reels last 11-29 20:00Z (5.9 d OK), Stories 11-27 02:00Z (3.1 d, under 5), TikTok backlog 11-29 22:00Z. Nothing exists for the Zion FILM or after Part 4 (I29/I33, 9th report).
- yt-link: 19:37Z cron skipped a 15th evening (I11); dispatched once 22:56Z (run 45284327457). Last good 13:48Z.
- 0 real failures, 0 missed posts, no duplicates, 12 pending comments none overdue, no viewer comments. Fixed adjacent_gate false positives (shared "Zion National Park history:" prefix; gate now PASS, commit fe739b9). Spotify ES for film still blocked (I32).
- YouTube 28 subs (flat), 16,858 views (+866), long-form 68.0 h of 8,000. RELATED_VIDEO 255 views/3,336 min (13.1 min/view). Median Short 91.5; dynamite 777 (8.5x), dog-on-wire 718 (7.8x). IG 164 followers, FB 152 flat, TikTok median 169.
- Details: content/metrics/health_2026-11-23.md. COMPASS rows I11, I12, I20, I24b, I29, I33 updated; I35 added.

## 2026-11-24T23:00Z ALERT
- Lead time: Stories last 11-27 02:00Z (~2.1 d, 5 IG + 5 FB pending, under 5); IG/FB Reels last 11-29 20:00Z (5.9 d OK); TikTok last due 11-29 22:00Z but 3 Part 4 items still without Buffer id. Nothing exists for the Zion FILM or after Part 4 (I29/I33, 10th report).
- yt-link: 19:37Z cron skipped a 16th evening (I11); dispatched once 22:54Z (run 45505256141, in progress at write time). Runs 04:37Z and 14:25Z OK. metrics-daily dispatched (latest.json was ~22 h old), success.
- 0 real failures in last 30 runs, 0 missed posts, no duplicates, 10 pending comments none overdue, no viewer comments. Spotify ES for the film still blocked (I32, 4th report). COMPASS file not rewritten this run (35 KB round trip too large); tracker deltas are in the health report.
- YouTube 29 subs (+1), 18,951 views (+2,093), long-form 72.0 h of 8,000 (+4.0 h). RELATED_VIDEO 269 views/3,497 min (13.0 min/view). Median Short 92; dog-on-wire 823, 1.1 miles/6 windows 724 at ~27 h (7.9x). Zion film 91 views, 23 % avg view (Yellowstone film 63 %). IG 164 followers, median 202; FB 152 flat; TikTok median 171.
- Details: content/metrics/health_2026-11-24.md.

## 2026-11-25T23:00Z ALERT
- Lead time: Stories last 11-28 02:00Z (2.1 d, under 5; 16th report). IG/FB Reels last 12-02 01:00Z (6.1 d OK), TikTok last 12-02 03:00Z (5 Part 5 items not yet in Buffer). Nothing exists for the Zion FILM (108 views) or after Part 5 (I29/I33, 11th report).
- yt-link: 19:37Z cron skipped a 17th evening (I11); dispatched once 22:53Z (run 45717019811). Runs 03:22Z and 13:38Z OK.
- 0 real failures (zion-p5-shorts one-off, re-run green), 0 missed posts, no duplicates, 13 pending comments none overdue, no viewer comments. Spotify ES for film still blocked (I32, 5th report).
- YouTube 29 subs (+6 in 7 d), 19,358 views (+9,700 in 7 d), long-form 74.5 h of 8,000 (+34.6 h in 7 d). RELATED_VIDEO 281 views/3,633 min. Median Short 85; 1.1 miles/6 windows 930, dog-on-wire 835; Part 3 Shorts at 44-47 s got 0 views (I35). IG median 200 (top 2,106), FB 152 flat, TikTok median 173 (top 8,396). .git 164 MB.
- Details: content/metrics/health_2026-11-25.md. COMPASS rows I02, I06, I11, I20, I24b, I29, I32, I33 updated; I38 added.

## 2026-11-26T23:00Z ALERT
- Lead time: Stories last 11-28 02:00Z (1.1 d, 3 IG + 3 FB, under 5; 17th report). IG/FB Reels last 12-02 01:00Z (5.1 d OK), TikTok last 12-02 03:00Z. Nothing for the Zion FILM (108 views) or after Part 5 (I29/I33, 12th report).
- yt-link: 19:37Z cron skipped an 18th evening (I11); dispatched once (run 45907867463). Runs 02:38Z, 13:18Z OK.
- 0 real failures in last 30 runs, 0 missed posts, no duplicates, 11 pending comments none overdue, no viewer comments. Spotify ES for the film still blocked (I32, 6th report).
- YouTube 29 subs (flat), 19,648 views (+290 in 24 h, sharp slowdown, I39), long-form 75.6 h of 8,000 (+1.1 h). RELATED_VIDEO 286 views/3,716 min. Median Short 86, no new outliers. IG median 200 (top 2,106), FB 152 flat, TikTok median 168 (top 8,396). .git 164 MB.
- Details: content/metrics/health_2026-11-26.md. COMPASS rows I02, I11, I20, I24b, I29, I32, I33, I38 updated; I39 added.

## 2026-11-27T23:00Z ALERT
- Lead time: Stories last 11-28 19:00Z (0.8 d, 2 IG + 2 FB, under 5; 18th report). IG/FB Reels last 12-03 20:00Z (5.9 d OK), TikTok last 12-03 22:00Z (5 items not yet in Buffer). Nothing for the Zion FILM (108 views, 22 % avg view) or after Part 6 (I29/I33, 13th report).
- yt-link: 19:37Z cron skipped a 19th evening (I11); dispatched once (run 46079336491, in progress at write time). Runs 02:36Z, 13:16Z OK.
- 0 failed runs in last 30, 0 missed posts, no duplicates, 12 pending comments (private Shorts) none overdue, no viewer comments. Part 4 Short Y3ztJLv8Igg public on time, title intact. Spotify ES for the film still blocked (I32, 7th report).
- YouTube 29 subs (flat), 20,718 views (+1,070 in 24 h, slowdown reversed), long-form 77.4 h of 8,000 (+1.8 h; +26.2 h in 7 d). RELATED_VIDEO 296 views/3,776 min. Median Short 98; 25-30 s re-cut "Taller than 11 ft 4 in" 1,026 views at ~21 h (10.5x) vs 0-5 for 44-47 s Shorts. IG median 199 (top 2,106), FB 152 flat, TikTok median 173 (top 8,396).
- Details: content/metrics/health_2026-11-27.md. COMPASS rows I02, I11, I20, I24b, I29, I30, I32, I33, I35, I38, I39 updated; EDITING_RULES growth log appended.

## 2026-11-28T23:00Z ALERT
- Lead time: Stories 0 pending on IG and FB (z6t1 was the last, posted 11-28 19:00Z; 19th report, I24b/I38). IG/FB Reels last 12-03 20:00Z (4.9 d, under 5); TikTok last due 12-03 22:00Z (z6s1-z6s3 not yet in Buffer). Nothing for the Zion FILM (132 views, 24 % avg view) or after Part 6 (I29/I33, 14th report).
- yt-link: 19:37Z cron skipped a 20th evening (I11); dispatched once ~22:53Z (run 46198911596, in progress at write time). Runs 02:22Z, 12:29Z OK.
- 0 failed runs in last 30, 0 missed posts, no duplicates, 10 pending comments none overdue, no viewer comments. Spotify ES for the film still blocked (I32, 8th report).
- YouTube 29 subs (flat), 20,919 views (+201 in 24 h, slowdown again, I39), long-form 78.8 h of 8,000 (+1.4 h; +23.8 h in 7 d). RELATED_VIDEO 300 views/3,853 min (12.8 min/view). Median Short 85; Part 4 Shorts weak (CCC camp 10, $30/month 5, switchbacks 36 at 2 h). IG median 199 (top 2,108, newest Reels 113-154, avg watch 3.7 s), FB 152 flat, TikTok median 176 (top 8,397). .git 221 MB (164 on 11-25).
- Details: content/metrics/health_2026-11-28.md. COMPASS NOT rewritten (43 KB too large); tracker deltas are in the health report.

## 2026-11-29T23:00Z ALERT
- Lead time: Stories 0 pending on IG and FB (20th report, I24b/I38). IG/FB Reels last 12-03 20:00Z (4.9 d, under 5, 8 pending each); TikTok last due 12-03 22:00Z. Nothing for the Zion FILM (128 views, 24.9 % avg view) or after Part 6 (I29/I33, 15th report).
- Failure fixed: social-post 20:06Z failed in "Save post log" (nothing to commit because a parallel run had already pushed the log); the post itself succeeded (z4s5 IG+FB done), nothing lost. Patched the workflow (f634ea9), verify on the next posting run. yt-link: 19:37Z cron skipped a 21st evening (I11); dispatched once.
- 0 missed posts, no duplicates, 8 pending comments none overdue, no viewer comments (sweeps 12:38Z, 22:16Z OK). Spotify ES for the film still blocked (I32, 9th report).
- YouTube 29 subs (flat), 21,717 views (+798 in 24 h; +5,725 in 7 d), long-form 81.9 h of 8,000 (+3.1 h; +23.0 h in 7 d). RELATED_VIDEO 310 views/3,995 min (12.9 min/view). Median Short 98; bighorn "vanished, then 14 came back" 957 views in ~22 h (9.8x, animal + number) but its same-topic twin "14 sheep to 500" only 32 at 3 h. IG median 194 (top 2,109, newest Reels 123-163, avg watch 3.8-7.1 s), FB 152 flat, TikTok median 179 (top 8,397). .git 221 MB, tree 228 MB.
- Details: content/metrics/health_2026-11-29.md. COMPASS NOT rewritten (43 KB); tracker deltas (I02, I05/I29, I11, I18, I20, I24b/I38, I32, I33, I39, new I41) are in the health report.

## 2026-11-30T23:05Z ALERT
- yt-link is DOWN: Studio session expired ("studio status: login", exit 2) in run 46438106586 (14:21Z) and in my confirming dispatch 46531567311 (22:53Z); 19:37Z cron skipped a 22nd evening. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried further (I17, I11).
- Lead time: IG/FB Reels last 12-03 20:00Z (~3.0 d, 6 pending each), TikTok last due 12-03 22:00Z (~3.0 d), Stories 0 pending (21st report). Nothing for the Zion FILM (155 views, 26 % avg view) or after Part 6 (I29/I33, 16th report).
- No other failed runs, 0 missed posts, no duplicates, 7 pending comments none overdue, no viewer comments. social-post "Save post log" fix verified (I41 DONE). Spotify ES for the film still blocked (I32).
- YouTube 31 subs (+3 in 7 d), 23,005 views (+1,288 in 24 h; +6,147 in 7 d), long-form 83.0 h (+1.1 h in 24 h; +15.0 h in 7 d) of 8,000. Median Short 98; bighorn 1,055 (10.8x) and its twin "14 sheep to 500" 637 (6.5x); Grafton 306 at 20 h. IG median 194 (newest 145-164, avg watch 5.7-7.9 s), FB 152 flat, TikTok median 188 (top 8,400). .git 221 MB.
- Details: content/metrics/health_2026-11-30.md. COMPASS NOT rewritten (44 KB); tracker deltas (I02, I11, I17, I20, I24b, I29, I33, I39, I41) are in the health report.

## 2026-12-01T23:05Z ALERT
- yt-link is DOWN: Studio session expired (step "Link" exit 2) in run 46754203207 (21:55Z), same as 11-30; 19:37Z cron skipped a 23rd evening. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried (I17, I11).
- Lead time: IG/FB Reels last 12-03 20:00Z (1.9 d), TikTok last due 12-03 22:00Z (1.9 d), Stories 0 pending (22nd report). z5s4/z5s5 still HELD (own-clip rule), not posted. Nothing for the Zion FILM or after Part 6 (I29/I33).
- Failures: yt-followup 403 on private Rockville Short 58d1HXTL4rE (re-dispatch same, new I42: comment script should skip private videos); social-post 20:35Z ffmpeg-install step one-off, nothing due, no post lost. 0 missed posts, no duplicates.
- YouTube 31 subs (+2 in 7 d), 23,524 views (~650/day over 7 d), median Short 92.5. New Grafton photo Shorts 0-3 views at 22-26 h vs bighorn/14-sheep 844-1,105. IG median 194.5, FB 152 flat, TikTok median 179.
- Details: content/metrics/health_2026-12-01.md. COMPASS not rewritten (44 KB); deltas I02, I11, I17, I24b/I38, I29, I33, I40, new I42 in the report.

## 2026-12-02T23:05Z ALERT
- yt-link is DOWN (4th report): Studio session rejected ("status: login", step "Link" exit 2) in run 46918627124 (15:46Z); last OK run 11-29 23:11Z; 19:37Z cron skipped a 24th evening. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried (I17, I11). Shorts public since 11-30 have no Related-video link, RELATED_VIDEO only +14 views since 11-30.
- Lead time: IG/FB Reels last 12-07 01:00Z (4.1 d, under 5), TikTok last due 12-07 03:00Z (4.2 d, 9 items not yet in Buffer), Stories 0 pending until 12-04 02:00Z then 7 to 12-07 (no Story since 11-28). All queued = Grand Canyon P1 (gs1-7, st1-7); nothing for 12-08 onward; z5s4/z5s5 HELD (own-clip rule, not V52), not posted (I29/I24b).
- Fixed I42: yt_comment.py now leaves comments pending while the video is private (acb2e9b); yt-followup was red every run since 11-30. Verification dispatch 46990162003 was still running at write time. Other failures: gc-shorts 21:56Z one-off (same-sha rerun green), social-post 16:37Z ffmpeg timeout one-off. 0 missed posts, no duplicates.
- YouTube 31 subs (+2 in 7 d), 23,587 views (~600/day over 7 d), long-form 86.2 h of 8,000 (1.1 %; ~1.1 h/day last 3 days). RELATED_VIDEO 324 views/4,187 min. Median Short 92.5; bighorn 1,109 (12x) and 14-sheep 845 = animal + number, 25-30 s; Grafton photo Shorts 324/3/0. IG median 196 (165 followers), FB 152 flat, TikTok median 179 (top 8,409).
- Details: content/metrics/health_2026-12-02.md. COMPASS not rewritten (48 KB); deltas I11, I17, I29, I24b/I38, I33, I40, I42 (DONE), I20 are in the report.

## 2026-12-03T23:10Z ALERT
- yt-link is DOWN (6th report): Studio session rejected ("status: login", step "Link" exit 2) in runs 47024592561 (03:03Z) and 47194353255 (20:17Z); last OK 11-29 23:11Z. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried (I17, I11).
- V53 violation found and HELD: Grand Canyon P2/P3 Shorts/Stories are 50 % stills (cap 25 %; gen_shorts_gc.py puts a still on every 2nd shot). Held 30 IG/FB/Stories queue items + 7 TikTok (commit aa42232, first due 12-08 01:00Z); effective Reels lead falls to ~12-07 until rebuilt (I43). Raw lead before holds: Reels 7.1 d, Stories 7.8 d, TikTok 7.2 d. No V52 hold touched; z5s4/z5s5 still held.
- 0 missed posts, no duplicates, comments OK (2 private-video comments pending by design), no viewer comments. All other workflows green.
- YouTube 33 subs (+4 in 7 d), 23,603 views (+3,955 in 7 d), long-form 86.1 h of 8,000 (+10.5 h in 7 d, slowing). Median Short 104.5; "Angels Landing 1924: no chains, no switchbacks" 1,092 (10x) and Walter's Wiggles 737 (7x); Grafton photo Shorts 3 views. IG median 185, FB 152 flat, TikTok median 179. Repo size API 31.6 GB (incl. footage branch), audit run 47223169604 pending.
- Details: content/metrics/health_2026-12-03.md. COMPASS rows I11, I17, I18, I20, I24b, I25, I29 updated; I42, I43 added.

## 2026-12-04T23:15Z ALERT
- yt-link is DOWN (7th report): 19:37Z cron did not run; my single dispatch 22:56Z (run 47442505432) failed in step "Link": "studio status: login", exit 2 (rolling session from 11-29 23:11Z). OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not retried again (I17, I11). Shorts public since 11-30 have no Related-video link.
- V53 holds of 12-03 were released after GC P2/P3 rebuild (99c965e, 60eb6f1; 1 still per item, own-mix QA pass); no hold of any kind in queue/backlog, no V52 hold touched. 0 missed posts, no duplicates, comments OK, no viewer comments. Only non-green run: pages build cancelled (noise).
- Lead: IG/FB Reels 12 each to 12-11 01:00Z (6.1 d), Stories 13 each to 12-11 19:00Z (6.8 d), TikTok 13 to 12-11 03:00Z (6.1 d). All Grand Canyon P1-P3; nothing for Zion film Shorts or Yosemite, so lead ends 12-11.
- YouTube 37 subs (+4 in 24 h, +8 vs 11-27), 29,387 views (+5,784 in 24 h), long-form 89.2 h of 8,000 (1.1 %; +3.0 h in 24 h, +11.8 h in 7 d, ~1.7 h/day vs ~22 needed). Median Short 125; Grand Canyon "Three men walked out of the canyon" 1,448 in ~22 h (11.6x), Narrows 1,078 (8.6x), Rockville 843 / Springdale 593 (own-clip builds); Grafton photo Shorts 3 views. IG median 179.5 (165 followers), FB 152 flat, TikTok median 176.5 (top 8,775). GC films 47 / 25 views.
- Details: content/metrics/health_2026-12-04.md. COMPASS not rewritten (53 KB); deltas I17, I11, I20, I25, I29, I33, I43 (DONE) are in the report.

## 2026-12-05T23:45Z ALERT
- yt-link is DOWN (8th report): run 47520301740 (12:33Z) failed in step "Link", exit 2 (Studio session rejected); 19:37Z cron did not run (25th skip). OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION; not re-dispatched (I17, I11). Shorts public since 11-30 have no Related-video link.
- Lead: IG/FB Reels 10 each to 12-11 01:00Z (5.1 d), Stories 11 each to 12-11 19:00Z (5.8 d), TikTok last 12-11 03:00Z (5.1 d); falls under 5 d tomorrow. All Grand Canyon P1-P3; nothing built for the GC full film, Yosemite or Zion film Shorts, so posting stops after 12-11 (I29/I33). GC P3 public 12-05 17:00Z (rM0Lx2rsEOA).
- 0 failed runs except yt-link, 0 missed posts, no duplicates, no holds (no V52/V53), 10 pending comments none overdue, no viewer comments (sweeps 12:38Z, 22:27Z OK). Spotify session logged out (no film sync).
- YouTube 39 subs (+10 in 7 d), 32,923 views (+3,536 in 24 h; +12,004 in 7 d), long-form 92.9 h of 8,000 (1.2 %; +3.7 h in 24 h, +14.2 h in 7 d, ~2 h/day vs ~22 needed). RELATED_VIDEO 371 views/4,432 min. Median Short 134; GC "The rapid where the crew split in two" 1,513 (11x), "Three men walked out" 1,508, Rockville telegraph 1,245 (own-clip). IG 168 followers, median 193.5 (top 2,116; GC Kaibab Reel 937), FB 152 flat, TikTok median 183. Repo tree 771 MB (228 MB on 11-29): own GC clips 542 MB on main, still far under 5 GB (I18).
- Details: content/metrics/health_2026-12-05.md. COMPASS not rewritten (54 KB); deltas I11, I17, I18, I20, I25, I29/I33, I43 are in the report.

## 2026-12-06T23:05Z ALERT
- yt-link is DOWN (9th report): 12:33Z run 47649968858 and watchdog 02:36Z run failed in step "Link", exit 2, "status: login"; 19:37Z cron did not run (26th skip). Not re-dispatched (already ran today, no repeated retries). OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- Lead UNDER 5 d: IG/FB Reels last 12-11 01:00Z (4.1 d), TikTok 12-11 03:00Z (4.2 d), Stories 12-11 19:00Z (4.8 d). All Grand Canyon P1-P3; nothing built for GC full film, Yosemite or Zion film Shorts, posting stops after 12-11 (I29/I33, 3rd recommendation).
- 0 missed posts, no duplicates, no holds (no V52/V53), 8 pending comments none overdue, no new viewer comments. All other runs green.
- YouTube 40 subs (+11 in 7 d), 35,932 views (+3,009 in 24 h; +14,215 in 7 d), long-form 93.7 h of 8,000 (1.2 %; +5.8 h in 7 d, ~0.8 h/day vs ~22 needed). Median Short 177; GC "They walked away and vanished" 1,519, "Three men walked out" 1,518, "rapid where the crew split" 1,516 (8.6x). IG 168 followers flat, median 187.5, newest Reels 133-143 (avg watch 5-10 s); FB 152 flat, 0 plays; TikTok median 187.5. Repo tree 771 MB flat.
- Details: content/metrics/health_2026-12-06.md. COMPASS rows I11, I17, I18, I20, I25, I29 updated; growth-log entry added to EDITING_RULES.

## 2026-12-07T22:50Z ALERT
- yt-link is DOWN (11th report): run 47838381363 (14:08Z) failed in step "Link", exit 2, "status: login"; last good 11-29 23:11Z; 19:37Z cron did not run (27th skip). Not re-dispatched (ran today, cookies need the owner). OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11). GC P1-P3 films get no Related link.
- Lead UNDER 5 d: IG/FB Reels last 12-11 01:00Z (3.1 d), Stories 12-11 19:00Z (3.9 d), TikTok 12-11 03:00Z (3.2 d). All Grand Canyon P2/P3; nothing built for GC full film, Yosemite or Zion-film Shorts, posting stops after 12-11 (I29/I33, 5th report). Slot gap: no Story/Reel was queued for 12-07 19:00Z/20:00Z.
- 0 missed posts, no duplicates, no holds (no V52/V53), 7 pending comments none overdue (earliest 12-10 20:06Z). All other workflows green (pages build cancelled = noise).
- YouTube 43 subs (+3 in 24 h, +12 in 7 d), 39,310 views (+3,378 in 24 h; +16,305 in 7 d), long-form 96.4 h of 8,000 (1.2 %; +2.5 h in 24 h, +13.3 h in 7 d, ~1.9 h/day vs ~22 needed). RELATED_VIDEO 392 views/4,653 min (+13 views in 24 h). Public Shorts median 760; GC top 1,633 / 1,541 / 1,525, newest 1,436 at 22 h, no post >= 3x median. IG 168 followers flat, median 170 (top 943); FB 152 flat; TikTok median 196 (top 482).
- Details: content/metrics/health_2026-12-07.md. COMPASS not rewritten (55 KB); deltas I05/I29/I33, I11/I17, I20, I23, I24b/I38, I25, I43 are in the report.

## 2026-12-08T23:05Z ALERT
- yt-link is DOWN (12th report): run 48086411248 (14:51Z) failed in step "Link", "status: login", exit 2; last good 11-29; 19:37Z cron skipped (28th). Not re-dispatched. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- Lead UNDER 5 d: IG/FB Reels last 12-11 01:00Z (2.1 d), TikTok 12-11 03:00Z (2.1 d), Stories 12-11 19:00Z (2.8 d). Nothing built for GC film, Yosemite or Zion-film Shorts (I29/I33, 6th report): posting stops after 12-11.
- 0 missed posts, no duplicates, no holds (no V52/V53), 5 pending comments none overdue. Other runs green; metrics-daily dispatched (latest was >20 h old) and succeeded.
- YouTube 44 subs (+1), 40,380 views (+1,070), long-form 100.2 h of 8,000 (+3.8 h/day vs ~22 needed). Public Shorts median 792, no post >= 3x. IG 168 / FB 152 flat, TikTok median 202.5. Repo 771 MB.
- Details: content/metrics/health_2026-12-08.md. COMPASS rows I11, I17, I20, I25, I29, I33 updated.

## 2026-12-09T23:05Z ALERT
- yt-link is DOWN (13th report): run 48359962836 (17:18Z) failed in step "Link" (Studio session login, exit 2); last good 11-29; 19:37Z cron did not run (29th skip). Not re-dispatched. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- Lead nearly gone: IG/FB Reels last 12-11 01:00Z (~1.1 d, 3 pending each), Stories 12-11 19:00Z (~1.9 d, 4 each), TikTok 12-11 03:00Z (~1.1 d). Nothing built for GC film, Yosemite or Zion-film Shorts (I29/I33, 7th report): posting stops after 12-11.
- 0 missed posts, no duplicates, no holds (no V52/V53). Other runs green (social-post x3, yt-followup x2, comment-sweep). metrics-daily dispatched (latest was ~22.7 h old), run 48425132349 in progress at write time.
- YouTube 44 subs (flat), 40,380 views (snapshot 00:09Z), long-form ~100 h of 8,000. RELATED_VIDEO 406 views/4,881 min. Public Shorts median 233, top GC 1,654 / 1,550 / 1,529, no post >= 3x. IG 168 / FB 152 flat, TikTok newest 219 / 139. COMPASS not rewritten (57 KB).
- Details: content/metrics/health_2026-12-09.md. Tracker deltas I11/I17/I25, I05/I29/I33, I20 in the report.


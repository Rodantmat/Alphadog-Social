# Health log

(Entries 2026-11-10 to 2026-12-09 are preserved in git history of this file and in content/metrics/health_<date>.md; condensed here to keep the log readable.)

## 2026-11-10 to 2026-11-30 (condensed)
- Recurring: Zion Part 3/film delayed then delivered; yt-link cron 19:37Z skipped every evening (I11), backup cron added 11-14; Studio cookie expiries 11-13, 11-30; Stories/Reels lead repeatedly under 5 d (I24b/I29/I33); social-post "Save post log" fix 11-29 verified 11-30 (I41); adjacent_gate false positives fixed 11-23.
- Growth: animal/landmark + hard number hooks win (elk 1,328; dog-died 1,042; lumber-wire 1,146; bighorn 1,055); 25-30 s Shorts beat 44-47 s Shorts; photo-only Grafton Shorts 0-3 views.

## 2026-12-01 to 2026-12-09 (condensed)
- yt-link DOWN every day since 11-30 (Studio session rejected, step "Link" exit 2; last good 11-29 23:11Z; reports 4th-13th). Owner must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- 12-02: I42 fixed (yt_comment skips private videos). 12-03: V53 violation (GC P2/P3 50 % stills) held 37 items, released 12-04 after rebuild (I43 DONE). z5s4/z5s5 held (own-clip rule) not posted.
- Lead: Reels/Stories/TikTok end 12-11 (nothing built for GC full film, Yosemite, Zion-film Shorts; I29/I33 reports 3-7). Long-form 86 h (12-03) to ~100 h (12-09) of 8,000. Subs 33 to 44.

## 2026-12-10T23:05Z ALERT
- social-post BROKEN since ~19:05Z: step "ffmpeg (V46 silent-audio guard)" failed with "E: Unable to locate package ffmpeg" (apt-get install without apt-get update) in 6 runs (48624048793, 48635883570, 48637186093, 48638686470, 48643198780, 48644837526); Post step skipped. gs22_fb (FB Reel due 20:00Z) MISSED (IG gs22_ig posted). Fixed workflow (96e9266: apt-get update first) and re-dispatched only=gs22_fb (run 48667183066, in progress at write time; verify next run, I44).
- yt-link DOWN (14th report): run 48621384632 (18:52Z) failed in step "Link", Studio login, exit 2; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11). Shorts since 11-30 have no Related link.
- Lead under 1 d: IG/FB Reels last 12-11 01:00Z, Stories 12-11 19:00Z (2 each), TikTok last 12-11 03:00Z. Nothing built for GC full film, Yosemite or Zion-film Shorts (I29/I33, 8th report): posting stops after 12-11. No holds (no V52/V53), no duplicates.
- YouTube 45 subs (+12 in 7 d), 42,549 views (+18,946 in 7 d), long-form 101.1 h of 8,000 (+14.9 h in 7 d, ~2.1 h/day vs ~22 needed). RELATED_VIDEO 403 views/4,823 min. Public Shorts median 247.5, top 1,703 ("Almost 5 million visits"), newest 271-346, none >=3x median. IG 168 followers, median 198 (newest 1,203); FB 151; TikTok median 191.
- Details: content/metrics/health_2026-12-10.md. COMPASS not rewritten (57 KB); deltas I11/I17, I29/I33, new I44 in the report.

## 2026-12-11T22:55Z ALERT
- yt-link still DOWN (15th report): run 48864623558 (20:02Z) step "Link", "status: login", exit 2; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- Queue extended: 40 Zion P7 items (z7s1-10 Reels, z7t1-10 Stories, IG+FB) to 12-16 20:00Z; TikTok to 12-17 00:00Z. Lead 4.8-4.9 d on IG/FB (just under 5 d), TikTok 5.05 d. Nothing built for GC film, Zion-film Shorts or Yosemite (I29/I33, 9th report). No missed posts, no holds, no duplicates; social-post green on 3 runs after the ffmpeg fix (I44 DONE).
- YouTube 45 subs (flat vs 12-10), 43,707 views, long-form 101.0 h of 8,000 (~2 h/day; I25 re-plan review due 12-14). RELATED_VIDEO 404 views/4,825 min. Public Shorts median 260.5; new outlier "22 condors left in the world" 1,519 (5.8x, animal + number) but IG 120 / TikTok 86 for the same hook. Repo tree ~955 MB (166 MB on 11-21): prune large media (I18).
- Details: content/metrics/health_2026-12-11.md. COMPASS not rewritten (57 KB); deltas in the report.

## 2026-12-12T22:58Z ALERT
- yt-link still DOWN (16th report): runs 49012663263 (18:52Z) and 48962291607 (10:17Z) failed in step "Link", "status: login", exit 2; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- Lead recovered: Zion P8 added (z8s/z8t); IG/FB Reels + Stories now to 12-19 (6.9 d). No missed posts, no holds (V52/V53), no duplicates; social-post, yt-followup, comment-sweep green. Film Shorts for GC/Zion and Yosemite still unbuilt (I29/I33, 10th report).
- YouTube 45 subs (flat), 45,881 views (+3,332 in 2 d), long-form 101.07 h of 8,000 (flat, ~2 h/day; I25 re-plan due 12-14). Shorts median 234, no new >=3x outlier; IG median 186.5 (newest 127-130), TikTok median 192.5 (newest 120-127). Repo tree 988 MB near 1 GB soft limit: prune media (I18).
- Details: content/metrics/health_2026-12-12.md. COMPASS not rewritten (58 KB).

## 2026-12-13T22:58Z ALERT
- yt-link still DOWN (17th report): run 49146430141 (18:22Z) failed in step "Link", exit 2 (Studio login); last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11). RELATED_VIDEO has stalled (+26 views in 7 d).
- Everything else healthy: social-post, yt-followup, comment-sweep green; no missed posts, no holds (V52/V53), no duplicates; IG/FB Reels + Stories lead 6.9 d (to 12-19), TikTok to 12-20. Film Shorts for GC/Zion and Yosemite still unbuilt (I29/I33, 11th report); lead ends 12-19.
- YouTube 48 subs (+8 in 7 d), 46,411 views (+10.5k in 7 d), long-form 101.25 h of 8,000 (+7.3 h in 7 d, ~1 h/day vs ~22 needed; I25 re-plan due 12-14). Shorts median 301; top 1,745 / condors 1,601 / flood 1,476. IG median 193.5 (newest 134-369), TikTok 192.5 (newest 78-145). Repo size figure needs verification (I18).
- Details: content/metrics/health_2026-12-13.md. COMPASS not rewritten (58 KB).

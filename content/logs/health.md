# Health log

(Entries 2026-11-10 to 2026-12-09 are preserved in git history of this file and in content/metrics/health_<date>.md; condensed here to keep the log readable.)

## 2026-11-10 to 2026-11-30 (condensed)
- Recurring: Zion Part 3/film delayed then delivered; yt-link cron 19:37Z skipped every evening (I11), backup cron added 11-14; Studio cookie expiries 11-13, 11-30; Stories/Reels lead repeatedly under 5 d (I24b/I29/I33); social-post "Save post log" fix 11-29 verified 11-30 (I41); adjacent_gate false positives fixed 11-23.
- Growth: animal/landmark + hard number hooks win (elk 1,328; dog-died 1,042; lumber-wire 1,146; bighorn 1,055); 25-30 s Shorts beat 44-47 s Shorts; photo-only Grafton Shorts 0-3 views.

## 2026-12-01 to 2026-12-13 (condensed)
- yt-link DOWN every day since 11-30 (Studio session rejected, step "Link" exit 2; last good 11-29 23:11Z; reports 4th-17th). Owner must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11).
- 12-02: I42 fixed. 12-03: V53 violation (GC P2/P3 50 % stills) held 37 items, released 12-04 after rebuild (I43 DONE). 12-10: social-post ffmpeg apt step broken ~19:05Z, fixed 96e9266, gs22_fb re-posted (I44 DONE).
- Lead recovered 12-12 with Zion P8 (to 12-19); film Shorts for GC/Zion and Yosemite never built (I29/I33 reports 3-11). Long-form 86 h (12-03) to 101 h (12-13). Subs 33 to 48. Repo tree ~988 MB near 1 GB (I18).

## 2026-12-14T23:05Z ALERT
- yt-link still DOWN (18th report): run 49378958585 (19:58Z) step "Link", Studio login; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17, I11); RELATED_VIDEO +16 views in 7 d.
- Lead 4.9 d (IG/FB Reels+Stories to 12-19, TikTok to 12-20): under 5 d; nothing built for GC full film, film Shorts or Yosemite (I29/I33, 12th report). No missed posts, no holds, no duplicates; other workflows green.
- YouTube 50 subs, 51,860 views, long-form 102.0 h of 8,000 (~0.8 h/day vs ~22 needed). Repo ~989 MB near 1 GB (I18). Details: content/metrics/health_2026-12-14.md.

## 2026-12-15T23:00Z ALERT
- yt-link still DOWN (19th report): run 49567437637 (14:48Z) step "Link", Studio login; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17). NEW: spotify-keepalive 49551002385 failed NOT_LOGGED_IN (Spotify session expired; I47), blocks Spotify film uploads.
- Lead 3.9 d (IG/FB Reels+Stories to 12-19 20:00Z, TikTok to 12-20): under 5 d; GC full film, film Shorts, Yosemite not built (I29/I33, 13th report). No missed posts, no holds, no duplicates, no overdue comments.
- YouTube 50 subs (+6/7 d), 52,019 views, long-form 102.0 h (+1.8 h in 7 d, ~0.25 h/day vs ~22 needed). Best recent Shorts: number/event hooks 1.5-1.9k; "Four ways a cliff lets go" 28 views. Repo .git 975 MB (I18). Details: content/metrics/health_2026-12-15.md.

## 2026-12-16T23:00Z ALERT
- yt-link still DOWN (20th report): runs 49758758752 (08:58Z) and 49824367294 (14:49Z) failed at step "Link", Studio login; last good 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17).
- Lead 2.9 d (IG/FB Reels+Stories to 12-19 20:00Z, TikTok to 12-20): under 5 d; GC film Shorts, GC full film, Yosemite not built (I29/I33, 14th report). No missed posts, no holds, no duplicates, no overdue comments.
- YouTube 52 subs (+7/7 d), 53,223 views, long-form 102.3 h (+1.2 h/7 d vs ~22 h/day needed). Outliers: "200 to 4,500 cfs" 1,897, "112 mph" 1,716; abstract titles 30-92. Repo 989 MB (I18). Details: content/metrics/health_2026-12-16.md.

## 2026-12-17T23:05Z ALERT
- Cloud yt-link still not renewed (21st report; no cloud entry in log since 11-29); a PC-runner pass linked 10 Shorts today. Spotify keepalive 50161811974 failed NOT_LOGGED_IN again. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION and SPOTIFY_CREATORS_SESSION.
- Lead RECOVERED: IG/FB Reels + Stories to 2027-01-09 (~22 d), TikTok to 01-10. No missed posts, holds, duplicates or overdue comments. yo-shorts (Yosemite) build 50177246273 failed: own clip yo_j_tiogaroad_20231014092008 too short (frame 377 of 377); nothing published.
- YouTube 53 subs, 55,886 views (+13.3k in 7 d), long-form ~99 h (flat vs 12-10) vs ~22 h/day needed. Best: "200 to 4,500 cfs" 1,908, "112 mph" 1,725; abstract titles 30-170. Details: content/metrics/health_2026-12-17.md.


## 2026-12-18T23:05Z ALERT
- yt-link still DOWN (22nd report): manual dispatch 50405586167 (22:54Z) failed at step "Link" (Studio login); last good cloud run 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17) and SPOTIFY_CREATORS_SESSION (I47). comment-sweep 20:04Z failed on a github.com network blip, re-run 20:18Z OK.
- Lead ~32 d on IG/FB Reels + Stories (to 2027-01-20) and TikTok (to 01-20). No missed posts, holds, duplicates. GC full film 58XEQ2pWgXo live (11 views); GC film/P2/P3 Shorts blocked by exhausted own clips.
- YouTube 54 subs, 57,697 views, long-form ~102 h of 8,000 (flat). Outliers: "200 to 4,500 cfs" 1,910, "5 million visits" 1,787, "112 mph" 1,728. Details: content/metrics/health_2026-12-18.md.


## 2026-12-19T23:00Z ALERT
- yt-link still DOWN (23rd report): run 50548158123 (22:30Z) step "Link", Studio login (session from 11-29). Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17) and SPOTIFY_CREATORS_SESSION (GC film + Zion ES not on Spotify, I30/I32). All other workflows green.
- Lead > 30 d (IG/FB Reels + Stories to 2027-01-20, TikTok to 01-20). No missed posts, holds, duplicates or overdue comments. Yosemite/GC Shorts scheduled private 12-22 to 01-17; 7 GC Shorts >30 s not uploaded. No per-video V53 shares file (I45, 4th report).
- YouTube 54 subs (+9/7 d), 60,005 views (+14.1k), long-form ~107.4 h of 8,000 (+2.4 h/7 d). Number/event Shorts 1.2-1.9k vs abstract titles 31-176 (new I48: retitle abstract private Yosemite Shorts). IG top 1,437 (7x median). Details: content/metrics/health_2026-12-19.md.

## 2026-12-20T23:00Z ALERT
- yt-link still DOWN (24th report): run 50690584137 (22:47Z) failed, Studio session from 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17) and SPOTIFY_CREATORS_SESSION (I47). All other workflows green.
- Lead > 30 d (IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20). No missed posts, holds, duplicates. I48 recommended 2nd time: abstract private Yosemite/GC Short titles not retitled; first goes public 12-22 20:00Z. I45 (5th report) no per-video V53 shares file.
- YouTube 54 subs, 62,549 views (+2.5k/d), long-form ~104.6 h of 8,000. IG newest Reel 3,533 views (>3x median). Details: content/metrics/health_2026-12-20.md.

## 2026-12-21T23:05Z ALERT
- yt-link still DOWN (26th report): manual dispatch 50919634695 (22:56Z) failed at step "Link" (Studio login); last cloud success 11-29. Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17) and SPOTIFY_CREATORS_SESSION (I47). Other workflows green.
- Lead ~30 d (IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20). No missed posts, holds, duplicates or overdue comments. I45 (7th report): still no composition.json, V53 unverifiable.
- YouTube 56 subs (+6/7 d), 65,182 views (+13.3k), long-form ~106 h of 8,000 (0.6 h/day vs ~22 needed). Number hooks 1.6-1.9k vs abstract 31-176; IG flash-flood Reel 5,048 (>25x median). Details: content/metrics/health_2026-12-21.md.



## 2026-12-22T22:50Z ALERT
- yt-link still DOWN (27th report): run 51037204536 (10:43Z) failed at step "Link", Studio login (session from 11-29); not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17); Spotify session also logged out (I47). All other workflows green in last 24 h.
- Lead ~28 d: IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20 (226 pending, 0 past due, 0 holds, adjacent gate PASS). No overdue comments; no viewer-reply problems. I45 (8th report): no per-video composition file, V53 unverifiable. Repo size API 41.7 GB (was 31.6 GB 12-03; footage branch) vs GitHub soft limit: I18.
- YouTube 56 subs (+6/7 d), 67,292 views (+15.3k), long-form ~106 h of 8,000 (+4.3 h/7 d vs ~22/day needed). Public Shorts median ~930, none >=3x; IG flash-flood Reel 5,084 (25x median 205). Details: content/metrics/health_2026-12-22.md.

## 2026-12-23T23:05Z ALERT
- yt-link still DOWN (28th report): no cron run today; manual dispatch 51457873312 (22:54Z) failed (Studio login, last cloud success 11-29). Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17) and SPOTIFY_CREATORS_SESSION (I47). Other workflows green.
- Lead ~28 d (IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20). 0 past due, 0 holds, 0 duplicates. I45 (9th report): no per-video composition file, V53 unverifiable.
- YouTube 57 subs (+5/7 d), 68,882 views (+15.7k), long-form ~109 h of 8,000 (~1 h/day vs ~22 needed). Number hooks 1.6-1.9k vs narrative 489; IG flash-flood Reel 5,110 (24x median). Details: content/metrics/health_2026-12-23.md.

## 2026-12-24T23:00Z ALERT
- yt-link still DOWN (29th report): no cron run in the visible window; dispatched once 22:54Z (run 51681846649, result pending at write time; Studio login failing since 11-29). Not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17). spotify-keepalive 22:09Z also failed NOT_LOGGED_IN (I47: SPOTIFY_CREATORS_SESSION). Other workflows green (social-post x3, yt-followup, comment-sweep, metrics-daily).
- Lead ~26 d: IG/FB Reels 53 pending to 2027-01-20, Stories 52 to 01-19, TikTok 54 future to 01-20. 0 past due, 0 holds (no V52/V53), 0 duplicate files. I45 (10th report): no per-video composition file, V53 unverifiable.
- YouTube 57 subs (+4/7 d), 70,789 views (+14.9k), long-form ~114 h of 8,000 (~2 h/day vs ~22 needed). Yosemite Part 2 public 20:00Z. IG 1,542 and 1,171 (dog-death / 1995 landslide, 5-7x median 216). Details: content/metrics/health_2026-12-24.md.

## 2026-12-25T23:00Z ALERT
- NEW: Instagram metrics token expired (OAuthException 190, 12-24 17:54 PST): metrics-daily 19:21Z has no IG data (I51). Posting unaffected (yos6_ig/fb posted 20:00Z). OWNER must refresh the token.
- yt-link still DOWN (30th report): no cron run today, dispatched once 22:56Z (run 51860663637); Studio login failing since 11-29; not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17). Other workflows green (social-post x4, yt-followup, comment-sweep, metrics-daily).
- Lead ~26 d: IG/FB Reels 51 pending to 2027-01-20, Stories 50 to 01-19, TikTok 52 future to 01-20; 0 past due, 0 holds (no V52/V53), no duplicates.
- YouTube 58 subs, 72,241 views (+7.1k since 12-21), long-form ~114 h of 8,000 (~1.9 h/day vs ~22 needed). Public Shorts median ~620, newest 947-987, none >=3x. Details: content/metrics/health_2026-12-25.md.

## 2026-12-26T23:00Z ALERT
- yt-link still DOWN (31st report): no cron run in the window; dispatched once 22:54Z (run 52021094660), failed at step Link (Studio login, last success 11-29); not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17). Instagram metrics token still expired (OAuthException 190, I51: IG numbers blind in latest.json); posting unaffected. All other runs green in the last ~9 h (social-post x5, yt-followup x2, comment-sweep, metrics-daily, spotify-stats).
- Lead ~25 d: IG/FB Reels 49 pending to 2027-01-20, Stories 48 to 01-19, TikTok 146 pending to 01-20; 0 past due, 0 holds (no V52/V53), no duplicate uploads (Yosemite Part 2 appears twice in the API list but is one id p2HPcGsLNyQ). I45 (11th report): no per-video composition file, V53 unverifiable. Yosemite film 26DDUPfj3Nk + Part 3 2dYBfdbyqs4 still private.
- YouTube 58 subs (+4/7 d), 72,410 views (+12.4k/7 d), long-form ~115 h of 8,000 (+12 h/7 d vs ~22/day needed). Public Shorts median 627; only >=3x: 200-to-4,500 cfs 1,910. Traffic: SHORTS 67.7k views, RELATED_VIDEO 451 views / 5,373 min, YT_SEARCH 1,116. Details: content/metrics/health_2026-12-26.md.

## 2026-12-27T23:00Z ALERT
- yt-link still DOWN (32nd report): no cron run today, dispatched once 22:54Z (run 52184229883); Studio login failing since 11-29; not retried. OWNER must re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION (I17). Instagram metrics token still expired (I51, 3rd report): IG numbers blind. All other runs green in the last ~9 h.
- Lead ~23 d: IG/FB Reels 47 pending to 2027-01-20, Stories 46 to 01-19, TikTok 47 future to 01-20; 0 past due, 0 holds (no V52/V53), no duplicate files. Yosemite Part 3 public 16:00Z. I45 (12th report): no per-video composition file, V53 unverifiable.
- YouTube 58 subs (+4/7 d), 74,744 views (+12.2k), long-form ~116 h of 8,000 (~1 h/day vs ~22 needed). Shorts median 627, newest-20 median 1,129; none new >=3x. RELATED_VIDEO 460 views / 5,424 min. Details: content/metrics/health_2026-12-27.md.

## 2026-12-28T23:00Z ALERT
- Studio session still rejected (I17, 33rd report): yt-link cron did not run; dispatched once 22:54Z, not retried. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION.
- IG metrics token still expired (I51, 5th report): OWNER refresh needed; posting fine.
- No failed runs, 0 past due, 0 holds, lead ~22 days all platforms. Subs 60, views 77,863, long-form ~117 h of 8,000 (~1 h/day vs ~22 needed). No post newly >=3x median; low: sheep Short 192 (I48).

## 2026-12-29T23:05Z ALERT
- Studio session still rejected (I17, 34th report): yt-link cron did not run; dispatched once 22:54Z, failed "status: login", not retried. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION.
- IG metrics token still expired (I51, 6th report). NEW: metrics-daily TikTok section returns 0 videos (I52, 20:50Z and re-run 22:55Z); TikTok numbers blind.
- One real failure: social-post 19:05Z ffmpeg apt step timed out (I53); next runs green, all items posted. yt-followup dispatched once for a late comment on Oh-Z9w6TqxU (success). 0 past due, 0 holds, lead ~21 d all platforms.
- Subs 60 (+4/7 d), views 80,199 (+12.9k/7 d), long-form ~119.5 h of 8,000 (~1.9 h/day vs ~22 needed). Shorts median 711; nothing >= 3x median.

## 2026-12-30T23:00Z ALERT
- Studio session still rejected (I17, 35th report): yt-link cron did not run today; dispatched once 22:54Z (run 52857060415), failed at step "Link" (login); not retried. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION.
- IG metrics token still expired (I51, 7th report); TikTok metrics still 0 videos (I52). Posting fine. All other runs green; 0 past due, 0 holds, 0 duplicates, lead ~20 d on all platforms (IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20).
- Subs 61 (+4/7 d), views 82,019 (+13.1k/7 d), long-form ~122.8 h of 8,000 (~2 h/day vs ~22 needed). Shorts median 563; nothing newly >=3x. Details: content/metrics/health_2026-12-30.md.

## 2026-12-31T23:00Z ALERT
- Studio session still rejected (I17, 36th report): yt-link cron did not run today; dispatched once 22:55Z (run 53051759304), failed at step "Link" (status: login); not retried. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION.
- NEW (I54): spotify-keepalive 22:49Z failed NOT_LOGGED_IN (SPOTIFY_CREATORS_SESSION); not retried. IG metrics token still expired (I51, 8th report); TikTok metrics still 0 videos (I52, 4th day).
- Otherwise green: social-post, comment-sweep, metrics-daily (20:35Z), yt-followup. 0 past due, 0 holds (no V52/V53), lead ~20 d (IG/FB Reels to 2027-01-20, TikTok 01-20). Yosemite full film public 20:00Z today.
- Subs 61 (+4/7 d), views 84,422 (+13.6k/7 d), long-form ~124 h of 8,000 (~2 h/day vs ~22 needed). Shorts median 733; nothing >=3x (2,199). Details: content/metrics/health_2026-12-31.md.

## 2027-01-01T23:00Z ALERT
- Studio session still rejected (I17, 37th report): yt-link cron did not run today; dispatched once 22:53Z (run 53212367386), failed at step "Link" (login); not retried. OWNER: re-export YT_STUDIO_SESSION / YT_GOOGLE_SESSION. IG metrics token still expired (I51, 9th report); TikTok metrics still 0 videos (I52).
- All other runs green in the last 24 h (social-post, comment-sweep, metrics-daily 20:54Z, yt-followup, trends-parks). 0 past due, 0 holds (no V52/V53), no duplicate files; lead ~19 d (IG/FB Reels to 2027-01-20, Stories 01-19, TikTok 01-20). I45 (13th report): no per-video composition file, V53 unverifiable.
- YouTube 61 subs (flat vs 12-31), 85,895 views (+1.5k/d), long-form ~125 h of 8,000 (~1 h/day vs ~22 needed). Shorts median 734; none newly >=3x; lowest new: Bridalveil glacier Short 221. RELATED_VIDEO 506 views / 5,815 min, SHORTS 80.9k views. Details: content/metrics/health_2027-01-01.md.

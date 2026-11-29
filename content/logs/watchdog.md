# Posting watchdog log

## 2026-11-29 02:36 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items, none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: latest runs 46214188297 (02:05Z), 46209555626 (01:05Z), 46192410263 (2026-11-28 21:35Z), all success. No failures in the window.
- YouTube: 9 pending comment files, all "after" in the future (earliest 2026-11-29T20:06Z). yt-followup not triggered.
- yt-link: 46208222921 (00:49Z) and 46198911596 (2026-11-28 22:53Z) both success. Backup dispatch not needed (success within 12 h).
- ALERT, still open: the previous run's overwrite of this file (commit e013bb6) removed 63 entries. They remain in git at commit 59bbf07 (content/logs/watchdog.md, 52771 bytes). Not restored by this run. Restore: `git show 59bbf07:content/logs/watchdog.md`, re-add the old entries below this one.
- Run ids: social-post 46214188297, 46209555626; yt-link 46208222921. No dispatches.

## 2026-11-29 01:36 UTC ALERT
- Posts: 0 missed in social_queue.json (246 items checked; next due 2026-12-02T20:00Z). tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest visible runs 46209555626 (01:05Z), 46192410263 (2026-11-28 21:35Z), 46184582199 (20:05Z), all success. A 4th-latest run is older than the 40-run listing, not checked.
- YouTube: 9 pending comment files, all "after" in the future (earliest 2026-11-29T20:06Z). yt-followup not triggered.
- yt-link: latest 46208222921 success (2026-11-29 00:49Z). This run is not the 18:35 PT backup slot, so no backup dispatch.
- ALERT, self-inflicted: during this run the watchdog accidentally overwrote this file with placeholder text via social_put_file (commit e013bb6). The 63 prior entries are NOT in this file any more. They are intact in git at commit 59bbf07 (content/logs/watchdog.md, 52771 bytes). Restore: `git show 59bbf07:content/logs/watchdog.md`, then re-add the entries from there, keeping this one on top.
- Run ids: social-post 46209555626; yt-link 46208222921; no dispatches made.

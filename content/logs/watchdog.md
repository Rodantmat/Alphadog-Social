# Posting watchdog log

## 2026-12-01 19:37 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; none past-due without done/hold. Nothing posted. tiktok_backlog.json: every past-due non-held item has "scheduled". Nothing triggered.
- HELD, not posted (not forced): z5s4_ig and z5s4_fb (due 2026-12-01 20:00Z), z5s5_ig and z5s5_fb (due 2026-12-02 01:00Z), plus TikTok z5s4 and z5s5 in tiktok_backlog.json. Hold text: "owner: photos only, no own clips (rule I37/I40); rebuild with own D: clips". The hold does not contain the text V52, but the item looks photos-only, so it is reported, not posted. These four IG/FB items will be missed at their due time unless the owner rebuilds or releases them.
- social-post: latest 2 runs in the listing both success: 46722425527 (2026-12-01 19:06Z), 46579567395 (04:58Z). No other social-post runs in the last 60 runs, so the 4-latest check is incomplete. No failures visible.
- YouTube: 5 pending comment files, all "after" in the future (earliest 2026-12-01 20:06Z). yt-followup not triggered. Last yt-followup 46725227302 success (19:20Z).
- yt-link: FAILED. Run 46612974311 (2026-12-01 09:05Z), "Link" step, exit code 2, log "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). Needs a manual YouTube Studio re-login to refresh YT_STUDIO_SESSION. No yt-link success visible since 04:58Z. Current time is not the 02:35Z backup slot, so no dispatch.
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Commit 59bbf07 is not in the local checkout, so this run could not restore them.
- Run ids: social-post 46722425527, 46579567395; yt-followup 46725227302 (not dispatched this run); yt-link 46612974311 (failure); no dispatches.

## 2026-12-01 02:35 UTC ALERT
- Posts: 0 missed. social_queue.json: 236 past-due items, all with a done record; none without done/hold. Nothing to post. tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest 4 runs all success: 46558485750 (02:06Z), 46550570750 (01:05Z), 46502390485 (20:05Z), 46491471570 (19:05Z). No failures in these four.
- YouTube: 5 pending comment files, all "after" in the future (earliest 2026-12-01T20:06Z). yt-followup not triggered.
- yt-link: 18:35 PT backup slot. No yt-link success in the last 12 h (latest 46531567311, 2026-11-30 22:53Z, failure in the "Link" step: "status: login", YouTube Studio session rejected). Backup dispatch done once: run 46562301601 (queued at 02:36Z). Manual YouTube Studio re-login is still needed to refresh YT_STUDIO_SESSION.
- Run ids: social-post 46558485750, 46550570750, 46502390485, 46491471570; yt-link 46531567311 (failure), 46562301601 (dispatched); no other dispatches.
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Commit 59bbf07 is not in the local checkout, so this run could not restore them.

## 2026-12-01 01:38 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; every past-due item has a done record or hold. Nothing to post. tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest 4 runs all success: 46550570750 (01:05Z), 46502390485 (20:05Z), 46491471570 (19:05Z), 46415213056 (12:05Z). No failures in these four.
- YouTube: 2 comments were past their 30-min window (YWKXvmVLD18 after 2026-11-30T20:06Z; xEqDcOZYHMA after 2026-12-01T01:06Z). yt-followup 46554704653 triggered once: success. Log: "comment posted YWKXvmVLD18 106 chars", "comment posted xEqDcOZYHMA 106 chars". The other 5 pending are not yet due.
- yt-link: 46531567311 (2026-11-30 22:53Z) and 46438106586 (14:21Z) failed in the "Link" step: "status: login" (YouTube Studio session rejected). Latest success 46320607993 (2026-11-29 22:57Z) is older than 12 h. Not the 02:35Z backup slot, so no dispatch. Needs a manual re-login to refresh YT_STUDIO_SESSION.
- Log note: the 63 entries lost in commit e013bb6 are still not restored.
- Run ids: yt-followup 46554704653; social-post 46550570750, 46502390485, 46491471570, 46415213056; yt-link 46531567311, 46438106586; no yt-link dispatch.

## 2026-11-30 20:32 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; every past-due item has a done record or hold. Nothing to post, nothing triggered. tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest 3 runs 46502390485 (20:05Z), 46491471570 (19:05Z), 46415213056 (12:05Z) all success.
- YouTube: 7 pending comment files; earliest "after" 2026-11-30T20:06Z, under 30 min past. yt-followup not triggered.
- yt-link: 46438106586 (2026-11-30 14:21Z) still the latest failure, "Link" step: "status: login". Needs a manual re-login. No yt-link success in the last 12 h. Not the backup slot, so no dispatch.
- Run ids: social-post 46502390485, 46491471570, 46415213056; yt-link 46438106586 (failure); no dispatches.

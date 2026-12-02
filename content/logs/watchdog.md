# Posting watchdog log

## 2026-12-02 19:41 UTC ALERT
- Posts: 0 missed without hold. social_queue.json: 246 items checked. Only past-due items without done are the 4 held items below. Nothing posted now (no forced posts, no only= overrides).
- V52 HELD: none. No hold in the queue mentions V52.
- HELD, not posted (hold text is "photos only, no own clips (rule I37/I40)", no V52 text): z5s4_ig, z5s4_fb (due 2026-12-01 20:00Z), z5s5_ig, z5s5_fb (due 2026-12-02 01:00Z). TikTok z5s4 and z5s5 also held. Owner must rebuild with own D: clips or release them.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- yt-followup: pending comments past their after-time: 58d1HXTL4rE (after 2026-12-01 20:06Z) and LdC139z0nPY (after 2026-12-02 01:06Z). Dispatched once: run 46954066274 (19:37Z) FAILED, 403 "insufficient permissions" on both comment threads. Same 403 in 46922751498 (16:08Z) and earlier runs. Nothing posted. Owner action: check YouTube OAuth grant and commentThread permission (I22). The other 3 pending are not yet due.
- social-post, latest runs: 46947399672 (19:06Z) success; 46927242724 (16:37Z) FAILURE: step "ffmpeg (needed by the V46 silent-audio guard)" timed out after 6 min, so "Post" was skipped. Also download-artifact "shorts" and "promo" reported Artifact not found (footage-branch fallback used). No item due in that window is missing now. The run listing reaches back only to 14:24Z, so the 4-latest check is incomplete.
- yt-link: latest 46918627124 (2026-12-02 15:46Z) FAILED in the "Link" step, log "status: login" (YouTube Studio session rejected). Not the 02:35Z backup slot, so no dispatch. Manual YouTube Studio re-login needed (I17).
- Other (not social-post): gc-p1-build 46945596435 (18:57Z) and 46947685860 (19:07Z) failed; 46948061046 (19:09Z) success; 46953491173 in progress.
- Run ids: yt-followup 46954066274 (dispatched, failure), 46922751498 (failure); social-post 46947399672 (success), 46927242724 (failure); yt-link 46918627124 (failure); no yt-link dispatch.
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-02 02:41 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items; no item past due without done/hold. No social-post dispatch needed.
- Held, not posted (hold text does not mention V52, reported as photos-only holds): z5s4_ig, z5s4_fb (due 2026-12-01 20:00Z) and z5s5_ig, z5s5_fb (due 2026-12-02 01:00Z). Hold: "photos only, no own clips (rule I37/I40)". TikTok z5s4 and z5s5 are held too. No V52 holds in the queue. These four IG/FB posts are now past their due time and need an owner rebuild with own D: clips, or a release decision.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- social-post, latest 4 runs: 46792451724 success (02:05Z); 46784451103 success (01:06Z); 46739406054 FAILURE (2026-12-01 20:35Z): step "ffmpeg (needed by the V46 silent-audio guard)" timed out after 6 min, so "Post" was skipped; download-artifact "shorts" and "promo" not found (footage-branch fallback used). No item was due in that run that was not later accounted for (z5s4 is held). 46733883873 success (20:06Z).
- YouTube yt-followup: dispatched once, run 46796393601 (02:36Z) FAILED. "comment failed" with 403 "insufficient permissions" on 58d1HXTL4rE and LdC139z0nPY (both overdue since 2026-12-01 20:06Z). Same 403 in 46788601500 (01:36Z), 46764927935 (22:56Z) and 46739687376 (20:36Z). Nothing posted. Owner action needed: check the YouTube OAuth grant and commentThread permission (I22). Other 3 pending are not yet due.
- yt-link: 18:35 PT backup slot. No yt-link success visible in the last 12 h, so dispatched once: run 46796398669 (02:36Z) FAILED in the "Link" step, exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). Needs a manual YouTube Studio re-login to refresh the session (I17).
- Run ids: social-post 46792451724, 46784451103, 46739406054 (failure), 46733883873; yt-followup 46796393601 (dispatched, failure), 46788601500 (failure), 46764927935 (failure); yt-link 46796398669 (dispatched, failure), 46754203207 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Commit 59bbf07 is not reachable from this run.

## 2026-12-01 19:37 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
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
- Run ids: yt-followup 46554704653; social-post 46550570750, 46502390485, 46491471570, 46415213056; yt-link 46531567311, 46438106586; no yt-link dispatch.
- Log note: the 63 entries lost in commit e013bb6 are still not restored.

## 2026-11-30 20:32 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; every past-due item has a done record or hold. Nothing to post, nothing triggered. tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest 3 runs 46502390485 (20:05Z), 46491471570 (19:05Z), 46415213056 (12:05Z) all success.
- YouTube: 7 pending comment files; earliest "after" 2026-11-30T20:06Z, under 30 min past. yt-followup not triggered.
- yt-link: 46438106586 (2026-11-30 14:21Z) still the latest failure, "Link" step: "status: login". Needs a manual re-login. No yt-link success in the last 12 h. Not the backup slot, so no dispatch.
- Run ids: social-post 46502390485, 46491471570, 46415213056; yt-link 46438106586 (failure); no dispatches.

## 2026-11-30 19:36 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items, every past-due item has a done record; none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: last 4 runs all success: 46491471570 (19:05Z), 46415213056 (12:05Z), 46338850999 (02:06Z), 46338755104 (02:05Z). No failures in these four.
- YouTube: 7 pending comment files, all "after" in the future (earliest 2026-11-30T20:06Z). yt-followup not triggered.
- yt-link: latest run 46438106586 (2026-11-30 14:21Z) conclusion failure in the "Link" step. Log: "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No yt-link success in the last 12 h (last success 46320607993, 2026-11-29 22:57Z). Current time 19:36Z, not the 02:35Z backup slot, so no dispatch.
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Commit 59bbf07 is not in the local checkout, so this run could not restore them.
- Run ids: social-post 46491471570, 46415213056, 46338850999, 46338755104; yt-link 46438106586 (failure); no dispatches.

## 2026-11-30 02:37 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items, every past-due item has a done record (posted, with permalink or media/video id). Nothing triggered.
- tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: latest 3 runs 46338850999 (02:06Z), 46338755104 (02:05Z), 46332816192 (01:06Z) all success. 4th-latest 46304562501 (2026-11-29 20:06Z) failure, re-checked this run: failing step "Save post log" (exit 1), error "nothing added to commit but untracked files present (use "git add" to track)" (media/ untracked). "Post" step succeeded, so no post was lost.
- YouTube: 7 pending comment files, earliest "after" 2026-11-30T20:06Z (future). yt-followup not triggered.
- yt-link: 46335968413 (2026-11-30 01:37Z) failure in the "Link" step. Log: "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). Needs a manual re-login to refresh YT_STUDIO_SESSION. Latest success 46320607993 (2026-11-29 22:57Z) is within 12 h, so no backup dispatch at the 02:35Z slot.
- Run ids: social-post 46338850999, 46338755104, 46332816192, 46304562501; yt-link 46335968413 (failure), 46320607993; no dispatches.
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Commit 59bbf07 is not in the local checkout, so this run could not restore them.

## 2026-11-30 01:36 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items, none past-due without done/hold (nothing to post). tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: latest 3 visible runs checked: 46332816192 (2026-11-30 01:06Z) success; 46304562501 (2026-11-29 20:06Z) conclusion failure, same as the 21:35 entry: "Post" step succeeded, failing step "Save post log" (error: "nothing added to commit but untracked files present"), so no post was lost; 46304378395 (20:04Z) success. The 4th-latest run is outside the 100-run listing, not checked.
- YouTube: 7 pending comment files, all "after" in the future (earliest 2026-11-30T20:06Z). yt-followup not triggered.
- yt-link: latest 46320607993 (2026-11-29 22:57Z) success, within 12 h. Current time is about 01:35Z (17:35 PT), not the 02:35Z backup slot, so no dispatch.
- Log note: the 63 entries lost in commit e013bb6 are still not restored.
- Run ids: social-post 46332816192, 46304562501, 46304378395; yt-link 46320607993; no dispatches.

## 2026-11-29 21:35 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked, none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing reposted.
- social-post: latest 4 runs checked. 46304562501 (20:06Z) conclusion failure: steps "Post" succeeded; failing step "Save post log" (exit 1). Error line: "nothing added to commit but untracked files present (use "git add" to track)" (the queue was unchanged, so the commit had nothing to record; no post was lost). 46304378395 (20:04Z) success.
- YouTube: 9 pending comment files; 1AV0X6lkH34 (after 20:06Z) was past 30 min. Triggered yt-followup once: run 46307429502 success, log "comment posted 1AV0X6lkH34 106 chars".
- yt-link: latest 46262731836 (2026-11-29 12:31Z) success. Not the 02:35Z backup slot, so no yt-link dispatch.
- Run ids: social-post 46304562501 (failure), 46304378395; yt-followup 46307429502 (dispatched); yt-link 46262731836.
- The 63 entries lost in commit e013bb6 are still not restored in this file. Recovery source is commit 59bbf07.

## 2026-11-29 19:40 UTC OK
- Posts: 0 missed. social_queue.json: 246 items checked, none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: latest runs 46298982629 (19:06Z) and 46258220075 (11:38Z), both success. No failures.
- YouTube: 9 pending comment files, earliest "after" 2026-11-29T20:06Z (still in the future). yt-followup not triggered.
- yt-link: latest 46262731836 (2026-11-29 12:31Z) success, within 12 h. Not the 02:35Z backup slot, so no dispatch.
- Log note: the 63 entries lost in the earlier overwrite (commit e013bb6) are still not restored here. Recovery source is commit 59bbf07.
- Run ids: social-post 46298982629, 46258220075; yt-link 46262731836; no dispatches.

## 2026-11-29 01:36 UTC ALERT
- Posts: 0 missed in social_queue.json (246 items checked; next due 2026-12-02T20:00Z). tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest visible runs 46209555626 (01:05Z), 46192410263 (2026-11-28 21:35Z), 46184582199 (20:05Z), all success.
- YouTube: 9 pending comment files, all "after" in the future. yt-followup not triggered.
- yt-link: latest 46208222921 success (2026-11-29 00:49Z). Not the backup slot, so no dispatch.
- ALERT, self-inflicted: an earlier watchdog run overwrote this file with placeholder text (commit e013bb6). The 63 prior entries are NOT in this file any more. They are intact in git at commit 59bbf07 (content/logs/watchdog.md, 52771 bytes). Restore: `git show 59bbf07:content/logs/watchdog.md`.
- Run ids: social-post 46209555626; yt-link 46208222921; no dispatches made.

## 2026-11-29 02:36 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items, none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- social-post: latest runs 46214188297 (02:05Z), 46209555626 (01:05Z), 46192410263 (2026-11-28 21:35Z), all success. No failures in the window.
- YouTube: 9 pending comment files, all "after" in the future. yt-followup not triggered.
- yt-link: 46208222921 (00:49Z) and 46198911596 (2026-11-28 22:53Z) both success. Backup dispatch not needed.
- ALERT, still open: commit e013bb6 removed 63 entries. They remain in git at commit 59bbf07 (content/logs/watchdog.md, 52771 bytes). Not restored by this run.
- Run ids: social-post 46214188297, 46209555626; yt-link 46208222921. No dispatches.

# Posting watchdog log

## 2026-12-02 01:37 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items; every past-due item has a done record or a hold. Nothing posted, no social-post dispatch.
- Held, not posted (hold text does not mention V52): z5s4_ig, z5s4_fb (due 2026-12-01 20:00Z) and z5s5_ig, z5s5_fb (due 2026-12-02 01:00Z). Hold: "photos only, no own clips (rule I37/I40)". TikTok z5s4 and z5s5 are held too. No V52 holds.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- social-post, latest 4 runs: 46784451103 success (01:06Z); 46733883873 success (20:06Z); 46739406054 FAILURE (2026-12-01 20:35Z): step "ffmpeg (needed by the V46 silent-audio guard)" timed out after 6 min, "Post" skipped; download-artifact "shorts" and "promo" not found (footage-branch fallback used). No item was lost (queue check above); 46722425527 success (19:06Z).
- YouTube: comment 58d1HXTL4rE (after 2026-12-01 20:06Z) is overdue. yt-followup run 46788601500 (01:36Z, dispatched once) failed with 403 "insufficient permissions" on 58d1HXTL4rE and LdC139z0nPY; nothing posted. Same 403 in 46764927935 (22:56Z). Owner action needed: check the YouTube OAuth grant / commentThread permission. Other 3 pending are not yet due.
- yt-link: 46754203207 (2026-12-01 21:55Z) failed in the "Link" step, exit 2, "status: login" (YouTube Studio session rejected). Needs a manual Studio re-login (I17). Not the 02:35Z slot, so no backup dispatch.
- Run ids: social-post 46784451103, 46733883873, 46739406054 (failure), 46722425527; yt-followup 46788601500 (dispatched, failure), 46764927935 (failure); yt-link 46754203207 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored (recovery source 59bbf07; not reachable from this run).

## 2026-12-01 19:37 UTC ALERT
- Posts: 0 missed. social_queue.json: 246 items checked; none past-due without done/hold. tiktok_backlog.json: every past-due item has "scheduled". Nothing triggered.
- HELD, not posted (not forced): z5s4_ig and z5s4_fb (due 2026-12-01 20:00Z), z5s5_ig and z5s5_fb (due 2026-12-02 01:00Z), plus TikTok z5s4 and z5s5 in tiktok_backlog.json. Hold text: "owner: photos only, no own clips (rule I37/I40); rebuild with own D: clips". The hold does not contain the text V52, but the item looks photos-only, so it is reported, not posted.
- social-post: latest 2 runs in the listing both success: 46722425527 (2026-12-01 19:06Z), 46579567395 (04:58Z). No failures visible.
- YouTube: 5 pending comment files, all "after" in the future (earliest 2026-12-01 20:06Z). yt-followup not triggered. Last yt-followup 46725227302 success (19:20Z).
- yt-link: FAILED. Run 46612974311 (2026-12-01 09:05Z), "Link" step, exit code 2, log "status: login". Needs a manual YouTube Studio re-login.
- Run ids: social-post 46722425527, 46579567395; yt-followup 46725227302; yt-link 46612974311 (failure); no dispatches.

## 2026-12-01 02:35 UTC ALERT
- Posts: 0 missed. social_queue.json: 236 past-due items, all with a done record; none without done/hold. tiktok_backlog.json: every past-due item has "scheduled".
- social-post: latest 4 runs all success: 46558485750, 46550570750, 46502390485, 46491471570.
- yt-link: 18:35 PT backup slot. No yt-link success in the last 12 h. Backup dispatch done once: run 46562301601. Manual YouTube Studio re-login still needed.
- Run ids: social-post 46558485750, 46550570750, 46502390485, 46491471570; yt-link 46531567311 (failure), 46562301601 (dispatched).
- Log note: the 63 entries lost in commit e013bb6 are still not restored.

## 2026-12-01 01:38 UTC ALERT
- Posts: 0 missed. tiktok_backlog.json: every past-due item has "scheduled".
- YouTube: 2 comments past their 30-min window; yt-followup 46554704653 triggered once: success, both posted.
- yt-link: 46531567311 and 46438106586 failed in the "Link" step: "status: login". Needs a manual re-login.
- Run ids: yt-followup 46554704653; social-post 46550570750, 46502390485, 46491471570, 46415213056; yt-link 46531567311, 46438106586; no yt-link dispatch.

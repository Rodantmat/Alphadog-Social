# Posting watchdog log

## 2026-12-04 02:41 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; 250 past-due items all carry "done" (no dry_run markers); no past-due item without done and without hold. Nothing forced, no only= overrides, nothing edited in the queue.
- V52 HELD: none. No queue hold mentions V52. Held, not posted (not V52): zion_p5 z5s4 and z5s5 (hold "photos only, no own clips", rule I37/I40); grand-canyon gc_p2 gs11-gs14 and gc_p3 gs21-gs23 (hold "V53": stills are 50% of shots, limit 25%). Owner: rebuild or release.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- yt-followup: dispatched once, run 47252959231 (02:36Z) success, nothing posted: 58d1HXTL4rE and LdC139z0nPY skipped "video not public yet, stays pending" (both videos private). 13 others not yet due. Owner: make those two videos public or they stay overdue.
- yt-link: 18:35 PT backup slot (02:35Z). No yt-link success since 2026-11-29 23:11Z, so dispatched once: run 47252963123 (02:37Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). Same failure in 47194353255 (2026-12-03 20:17Z). No linking happened. Owner action: manual YouTube Studio re-login (I17).
- social-post, latest 4: 47248982331 (02:06Z), 47240575345 (01:06Z), 47192304167 (20:06Z), 47181257734 (19:06Z) all success. No failures.
- Run ids: yt-followup 47252959231 (dispatched, success); yt-link 47252963123 (dispatched, failure), 47194353255 (failure); social-post 47248982331, 47240575345, 47192304167, 47181257734 (success).

## 2026-12-04 19:37 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; no item with a "hold" field; none past due without done. Nothing posted by this run, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: every past-due item has "scheduled". Held, not posted (not V52): zion_p5 z5s4 and z5s5 (photos only, rule I37/I40), both marked late with buffer schedule fields; owner to confirm status.
- yt-followup: not dispatched. The earliest pending comment is due 2026-12-04 20:06Z (uWLZ8itX-rM), so none is more than 30 min overdue. 58d1HXTL4rE and LdC139z0nPY no longer appear in content/pending.
- yt-link: 02:35Z backup dispatch run 47252963123 FAILED in the "Link" step, "status: login" (YouTube Studio session rejected). No dispatch this run (11:37 PT, not the backup slot). Owner action: manual YouTube Studio re-login (I17). The 47252963123 run was the last yt-link run visible; the 100-run listing reaches back only to 07:49Z.
- social-post: 47404932838 (19:07Z), 47401591960 (18:48Z), 47310588273 (09:52Z) all success. No social-post failures in the visible runs.
- Other failure seen, not investigated: spotify-keepalive 47304946265 (2026-12-04 09:16Z) failure.
- Run ids: social-post 47404932838, 47401591960, 47310588273 (success); yt-link 47252963123 (failure, backup dispatch of 02:37Z); spotify-keepalive 47304946265 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-04 20:40 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none past due without done and without hold. Nothing forced, no only= overrides, queue not edited. No V52 holds.
- Posted now: uWLZ8itX-rM (yt-followup run 47420280686, 20:36Z, success; log "comment posted uWLZ8itX-rM 114 chars"). It was 30+ min overdue (after 2026-12-04 20:06Z). The other 12 pending are not yet due.
- tiktok_backlog.json: every past-due item has "scheduled". Held, not posted (not V52): zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-link: no backup dispatch (not the 02:35Z slot). The last failed run is 47252963123 (02:37Z, "status: login", YouTube Studio session rejected). Owner action: manual YouTube Studio re-login (I17).
- social-post latest 4: 47415059903 (20:05Z), 47404932838 (19:07Z), 47401591960 (18:48Z), 47310588273 (09:52Z) all success. No failures.
- Other failure seen, not investigated: spotify-keepalive 47304946265 (09:16Z) failure.
- Run ids: yt-followup 47420280686 (dispatched, success); social-post 47415059903, 47404932838, 47401591960, 47310588273 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-05 01:38 UTC ALERT
- Posts missed: 1 (YouTube comment). social_queue.json: 304 items; the 256 past-due items all carry "done"; no past-due item has a "hold"; no V52 holds. Queue not edited, no only= overrides, no dry_run.
- Posted now: YouTube comment mnWI2sG69YU (after 2026-12-05 01:06Z, about 31 min overdue). yt-followup run 47462417378 (01:36Z) success; log "comment posted mnWI2sG69YU 114 chars". The other 11 pending are not yet due.
- tiktok_backlog.json: every past-due item has "scheduled". No holds in that file's past-due items.
- yt-link: latest visible run 47442505432 (2026-12-04 22:56Z) FAILED in the "Link" step: exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No backup dispatch: this run is 17:37 PT, not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- social-post latest 4: 47462422918 (01:36Z), 47459059469 (01:05Z), 47415059903 (20:05Z), 47404932838 (19:07Z) all success. No failures.
- Run ids: yt-followup 47462417378 (dispatched, success); social-post 47462422918, 47459059469, 47415059903, 47404932838 (success); yt-link 47442505432 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-05 02:40 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; no past-due item with a "hold" and no past-due item without done. Nothing posted now, no only= overrides, no forced posts, queue not edited. No V52 holds.
- Held, not posted (not V52): TikTok backlog zion_p5 z5s4 and z5s5 (photos only, no own clips, rule I37/I40), both late. Owner: rebuild with own D: clips or release.
- tiktok_backlog.json: every past-due item has "scheduled".
- yt-followup: not dispatched. Earliest pending comment is after 2026-12-05 20:06Z (bYX9vKEZYRI); none overdue. 11 pending in content/pending.
- yt-link: 02:35Z backup slot. No yt-link success in the last 12 h, so dispatched once: run 47468537120 (queued 02:36Z). Latest failure 47465190690 (02:03Z) FAILED in the "Link" step, exit 2, "status: login" (YouTube Studio session rejected). Owner action: manual YouTube Studio re-login (I17); until then the dispatch will fail the same way.
- social-post latest 4: 47465456987 (02:05Z), 47462422918 (01:36Z), 47459059469 (01:05Z), 47415059903 (20:05Z) all success. No failures.
- Other failure seen, not investigated: none this run.
- Run ids: yt-link 47468537120 (dispatched, queued), 47465190690 (failure); social-post 47465456987, 47462422918, 47459059469, 47415059903 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-05 19:36 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none past due without done and without hold. Nothing posted now, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: every past-due item has "scheduled". No past-due unscheduled item, no hold.
- yt-followup: not dispatched. All 11 pending comments have after-times in the future (earliest bYX9vKEZYRI, after 2026-12-05 20:06Z), none overdue.
- yt-link: latest run 47520301740 (2026-12-05 12:33Z) FAILED in the "Link" step: exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No backup dispatch: this run is 11:36 PT, not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- social-post: 47557566537 (19:05Z), 47556236371 (18:52Z), 47508816652 (10:20Z) all success. The bridge listing reaches back only about 30 runs, so the 4th-latest social-post run is not visible.
- Run ids: social-post 47557566537, 47556236371, 47508816652 (success); yt-link 47520301740 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-05 20:40 UTC ALERT
- Posts missed: 0 queue posts. One YouTube comment was overdue and is now posted: bYX9vKEZYRI (after 2026-12-05 20:06Z, 30+ min overdue). yt-followup run 47566368278 (dispatched 20:36Z, success; log "comment posted bYX9vKEZYRI 114 chars").
- social_queue.json: 304 items; every past-due item carries "done"; none past due without done and without hold. No V52 holds. No only= overrides, no dry_run, queue not edited.
- tiktok_backlog.json: every past-due item has "scheduled".
- Pending comments: 10 remain, all with after-times in the future (earliest 2026-12-06 01:06Z, rIThuclXBko and others).
- yt-link: latest run 47520301740 (2026-12-05 12:33Z) FAILED in the "Link" step, exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No backup dispatch: 20:36Z is 12:36 PT, not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- social-post latest 4: 47563356038 (20:05Z), 47557566537 (19:05Z), 47556236371 (18:52Z), 47508816652 (10:20Z) all success. No failures.
- Run ids: yt-followup 47566368278 (dispatched, success); social-post 47563356038, 47557566537, 47556236371, 47508816652 (success); yt-link 47520301740 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-06 01:41 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 304 items; every past-due item carries "done"; no past-due item with a "hold"; no V52 holds. Nothing forced, no only= overrides, queue not edited.
- One YouTube comment was overdue and is now posted: rIThuclXBko (after 2026-12-06 01:06Z). yt-followup run 47593925315 (dispatched 01:36Z, success; log "comment posted rIThuclXBko 114 chars"). The other 9 pending are not yet due.
- tiktok_backlog.json: every past-due item has "scheduled". No past-due unscheduled item.
- yt-link: latest run 47591916575 (2026-12-06 01:13Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No backup dispatch: this is not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- social-post latest 4: 47591296885 (01:06Z), 47589724585 (00:48Z), 47563356038 (20:05Z), 47557566537 (19:05Z) all success. No failures.
- Run ids: yt-followup 47593925315 (dispatched, success); social-post 47591296885, 47589724585, 47563356038, 47557566537 (success); yt-link 47591916575 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-06 02:36 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; no item has a "hold" field; no past-due item without done. Nothing posted by this run, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: every past-due item has "scheduled". No past-due unscheduled item.
- yt-followup: not dispatched. All 9 pending comments have after-times in the future (earliest jEeGZM93D5M, after 2026-12-06 20:06Z); none more than 30 min overdue.
- yt-link: 02:35Z backup slot. gh API shows no yt-link success since 2026-11-29 22:57Z (the 12-hour window was empty) and none queued or in progress, so dispatched once: run 47599105749 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). Same failure in 47591916575 (2026-12-06 01:13Z). No linking happened. Owner action: manual YouTube Studio re-login to refresh the session (I17); until then every dispatch fails the same way.
- social-post latest 4: 47596424882 (02:05Z), 47591296885 (01:06Z), 47589724585 (00:48Z), 47563356038 (20:05Z) all success. No failures.
- Other failure seen, not investigated: none in this window.
- Run ids: yt-link 47599105749 (dispatched, failure), 47591916575 (failure); social-post 47596424882, 47591296885, 47589724585, 47563356038 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-06 19:36 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; 268 past-due items all carry "done" (no dry_run); none with a "hold"; no V52 holds. Nothing posted now, no only= overrides, no forced posts, queue not edited.
- tiktok_backlog.json: every past-due item has "scheduled". Held per earlier logs, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 9 pending comments; earliest after-time 2026-12-06 20:06Z (jEeGZM93D5M), so none is overdue.
- yt-link: the 02:35Z backup slot already ran (run 47599105749, 02:36Z, FAILED, "status: login"). No dispatch this run. Latest run 47649968858 (2026-12-06 12:33Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). Owner action: manual YouTube Studio re-login (I17); until then the linker cannot run.
- social-post: latest visible runs 47689297056 (19:05Z), 47680688933 (17:41Z), 47628813292 (08:37Z) all success. The 50-run bridge listing reaches back only to 02:46Z, so the 4th-latest social-post run is not visible and that check is incomplete.
- Run ids: yt-link 47649968858 (failure), 47599105749 (failure); social-post 47689297056, 47680688933, 47628813292 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-07 01:41 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 304 items; all 272 past-due items carry "done"; none with a "hold"; no V52 holds. No only= overrides, no forced posts, queue not edited.
- Posted now: YouTube comment zRvnfbEpOdc (after 2026-12-07 01:06Z, 31 min overdue). yt-followup run 47730117616 (dispatched 01:36Z, success; log "comment posted zRvnfbEpOdc 114 chars"). The other 7 pending are not yet due.
- tiktok_backlog.json: every past-due item has "scheduled". No past-due unscheduled item.
- yt-link: latest run 47729278481 (2026-12-07 01:28Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No backup dispatch: this is not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- social-post: the two visible in the last 10 runs, 47726771421 (01:06Z) and 47719366682 (2026-12-06 23:58Z), both success. The 4th-latest check is incomplete (bridge listing shows only 10 runs).
- Run ids: yt-followup 47730117616 (dispatched, success); yt-link 47729278481 (failure); social-post 47726771421, 47719366682 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-07 02:40 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 304 items; all 274 past-due items carry "done"; none with a "hold"; no V52 holds. Nothing forced, no only= overrides, queue not edited.
- tiktok_backlog.json: every past-due item has "scheduled". Held per earlier logs, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 7 pending comment files, all with after-times in the future (earliest 2026-12-08T01:06Z); none overdue.
- yt-link: 02:35Z backup slot. No yt-link success in the last 12 h (visible runs: 47729278481 at 01:28Z, failure, the only yt-link run in that window), none queued or in progress, so dispatched once: run 47736729045 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No linking happened. Owner action: manual YouTube Studio re-login (I17); until then every dispatch fails the same way.
- social-post latest visible: 47733289081 (02:06Z), 47726771421 (01:06Z), 47719366682 (2026-12-06 23:58Z) all success. The 4th-latest run is outside the bridge listing, so that check is incomplete. No social-post failures visible.
- Other failures seen in the listing: none beyond yt-link.
- Run ids: yt-link 47736729045 (dispatched, failure), 47729278481 (failure); social-post 47733289081, 47726771421, 47719366682 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-07 20:35 UTC OK
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none with a "hold"; no past-due item without done. Nothing posted, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: every past-due item has "scheduled". Held, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 7 pending comments; earliest after-time 2026-12-08T01:06Z (EC0WSr5j72o), none overdue.
- yt-link: not the 02:35Z backup slot, so no dispatch. Latest visible run 47838381363 (2026-12-07 14:08Z) FAILED in the "Link" step, "status: login" (YouTube Studio session rejected). Owner action: manual YouTube Studio re-login (I17).
- social-post: 3 runs visible in the bridge listing, all success: 47907341322 (20:05Z), 47898340189 (19:05Z), 47769506551 (07:09Z). The 4th-latest run is outside the listing, so that check is incomplete.
- Run log note: the watchdog log was accidentally overwritten by a test write at 20:4x UTC (commit 37114c7) and restored from 0f3ba23 in this commit.
- Run ids: social-post 47907341322, 47898340189, 47769506551 (success); yt-link 47838381363 (failure).

## 2026-12-08 19:36 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none has a "hold" (so no V52 holds); no past-due item without done. Nothing posted, no only= overrides, no forced posts, queue not edited. Next due: gs12_ig/gs12_fb 20:00Z, gs13 01:00Z.
- V52 HELD: none.
- tiktok_backlog.json: every past-due item has "scheduled". Held per earlier logs, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 6 pending comment files in content/pending; earliest after-time 2026-12-08 20:06Z (Axme_jcjEDY); none overdue.
- yt-link: not the 02:35Z backup slot, so no dispatch. Latest visible run 48086411248 (2026-12-08 14:51Z) FAILED in the "Link" step; the log tail shows only the artifact upload, so the cause is taken from earlier runs: YouTube Studio session rejected ("status: login"). Owner action: manual YouTube Studio re-login (I17).
- social-post: 48141903160 (19:25Z) success, 48137994573 (19:05Z) success. The bridge listing (30 runs) shows only these two social-post runs, so the latest-4 check is incomplete. No social-post failure visible.
- Run ids: social-post 48141903160, 48137994573 (success); yt-link 48086411248 (failure), 48003092706 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-09 02:37 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none with a "hold" (no V52 holds); no past-due item without done. Nothing posted, no only= overrides, no forced posts, queue not edited.
- tiktok_backlog.json: every past-due item has "scheduled". Held, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 4 pending comment files, all with after-times in the future (earliest 2026-12-09 20:06Z, 46PosTaa_4E); none more than 30 min overdue.
- yt-link: 02:35Z backup slot, no yt-link success in the last 12 h and none queued or in progress, so dispatched once: run 48214423636 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). Every yt-link run since 2026-12-05 has failed with the same error (latest visible 48086411248, 2026-12-08 14:51Z). No linking happened. Owner action: manual YouTube Studio re-login (I17); until then every dispatch fails the same way.
- social-post latest 4: 48210239212 (02:05Z), 48201885479 (01:06Z), 48149782176 (20:05Z), 48141903160 (19:25Z) all success. No failures.
- Other failures seen, not investigated: none in this window.
- Run ids: yt-link 48214423636 (dispatched, failure), 48086411248 (failure); social-post 48210239212, 48201885479, 48149782176, 48141903160 (success).

## 2026-12-09 19:36 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; all 288 past-due items carry "done" (no dry_run); none has a "hold"; no V52 holds. Nothing posted by this run, no only= overrides, no forced posts, queue not edited.
- tiktok_backlog.json: every item carries "scheduled" (none past due unscheduled). Held per earlier logs, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-followup: not dispatched. 4 pending comment files; earliest after-time 2026-12-09 20:06Z (46PosTaa_4E), none overdue.
- yt-link: 19:36Z is not the 02:35Z backup slot, so no dispatch. Latest run 48359962836 (2026-12-09 17:18Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, log "status: login" (YouTube Studio session rejected). Earlier 48227436496 (04:18Z) failed the same way. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post: 3 runs visible in the last 60-run listing, all success: 48381760091 (19:05Z), 48371758587 (18:16Z), 48227122347 (04:15Z). The 4th-latest run is outside the listing, so that check is incomplete. No social-post failure visible.
- Run ids: social-post 48381760091, 48371758587, 48227122347 (success); yt-link 48359962836 (failure), 48227436496 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-10 01:40 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 304 items; all 292 past-due items carry "done" (no dry_run); none with a "hold"; no V52 holds. Nothing forced, no only= overrides, queue not edited.
- Posted now: YouTube comment y4Fa9S6DJ54 (after 2026-12-10 01:06Z, about 30 min overdue). yt-followup run 48449769719 (dispatched 01:36Z, success; log "comment posted y4Fa9S6DJ54 114 chars"). Still pending: 01CzvRv6sns (after 2026-12-11 01:06Z) and T8kNy8MihKU (after 2026-12-10 20:06Z), not yet due.
- tiktok_backlog.json: every past-due item has "scheduled". Held, not V52: zion_p5 z5s4 and z5s5 (photos only, rule I37/I40).
- yt-link: 01:36Z is not the 02:35Z backup slot, so no dispatch. The bridge run listing (30 runs, back to 17:24Z) shows no yt-link run; the last recorded failure is 48359962836 (2026-12-09 17:18Z, "status: login"). Owner action: manual YouTube Studio re-login (I17).
- social-post latest 4: 48445521123 (01:06Z), 48393671010 (20:06Z), 48381760091 (19:05Z), 48371758587 (18:16Z) all success. No failures.
- Run ids: yt-followup 48449769719 (dispatched, success); social-post 48445521123, 48393671010, 48381760091, 48371758587 (success); yt-link 48359962836 (failure, from log).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-10 21:10 UTC ALERT
- Posts missed: 2 (Instagram and Facebook, gs22, due 2026-12-10 20:00Z, Grand Canyon part 3). Neither is held.
- gs22_ig POSTED now: run 48641854642 (dispatch 20:36Z, success, log "OK gs22_ig"), permalink https://www.instagram.com/reel/DgyCZGYPp7Y/
- gs22_fb NOT POSTED: run 48643198780 (20:43Z) and retry 48644837526 (20:52Z) both FAILED at the step "ffmpeg (needed by the V46 silent-audio guard)"; Post was skipped. Retry error: "E: Unable to locate package ffmpeg" (exit 100). The first attempt's error was "E: Failed to fetch .../libsndfile1 ... 404 Not Found" (apt mirror). The step is broken on the runner (apt), not the post itself. Owner or ops action needed; the retry allowance is used up. gs22_fb must be posted once the runner's ffmpeg install works (social-post with only=gs22_fb).
- V52 HELD: none. No queue hold mentions V52.
- Other queue items: gs23, st23 and st24 are not yet due.
- Latest 4 social-post runs: 48644837526 (20:52Z) FAILURE and 48643198780 (20:43Z) FAILURE, both at the apt ffmpeg step; 48641854642 (20:36Z) success; 48638686470 (20:20Z) FAILURE at the same apt ffmpeg step, error "E: Failed to fetch ... libsndfile1 ... 404 Not Found". Earlier failures 48624048793 (19:05Z), 48635883570 (20:05Z) and 48637186093 (20:12Z) had the same step.
- yt-followup: dispatched once, run 48646269588 (20:59Z) success; log "comment posted T8kNy8MihKU". Posted now: T8kNy8MihKU (after 2026-12-10 20:06Z, 50+ min overdue). The other pending comment 01CzvRv6sns (after 2026-12-11 01:06Z) is not yet due.
- yt-link: latest 48621384632 (2026-12-10 18:52Z) FAILED in the "Link" step, exit 2, "status: login" (YouTube Studio session rejected). No backup dispatch: this run is 12:36 PT, not the 02:35Z slot. Owner action: manual YouTube Studio re-login (I17).
- Held, not posted (not V52): zion_p5 z5s4 and z5s5 (photos only, rule I37/I40); grand-canyon gs11-gs14 and gs21-gs23 under hold V53 (stills share over 25%).
- Run ids: social-post 48641854642 (success, posted gs22_ig); 48643198780, 48644837526, 48638686470 (failure, apt ffmpeg step); yt-followup 48646269588 (success); yt-link 48621384632 (failure).
- Log note: this entry was written with social_put_file (full file re-sent). The 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07.

## 2026-12-11 01:40 UTC ALERT
- Posts missed: 0 unposted queue items at 01:35Z. One missed item was found in the 21:10 window and has since been posted: gs22_fb (Facebook, Grand Canyon part 3), permalink https://www.facebook.com/reel/1200109639118446/. social_queue.json: 304 items; every past-due item carries "done"; none with a "hold"; no V52 holds. Nothing forced, no only= overrides, queue not edited.
- Posted now: YouTube comment 01CzvRv6sns (after 2026-12-11 01:06Z, 30+ min overdue). yt-followup run 48691483974 (dispatched 01:36Z, success; log "comment posted 01CzvRv6sns 114 chars").
- social-post latest 4: 48688443783 (01:14Z) success, 48687332409 (01:06Z) success, 48667183066 (22:54Z) success, 48644837526 (20:52Z) FAILURE: step "ffmpeg (needed by the V46 silent-audio guard)", error "E: Unable to locate package ffmpeg" (exit 100); Post skipped. Its item gs22_fb was later posted; the step passes in the 01:06Z and 01:14Z runs.
- V52 HELD: none.
- tiktok_backlog.json: every past-due item has "scheduled". Owner to confirm: zion_p5 z5s4 and z5s5 carry buffer schedule fields in tiktok_backlog.json while COMPASS status lists them as held (photos only, rule I37/I40).
- yt-link: no yt-link run in the 30-run listing (back to 17:37Z); last recorded failure 48621384632 (2026-12-10 18:52Z, "status: login"). Not the 02:35Z slot, so no dispatch. Owner action: manual YouTube Studio re-login (I17).
- Run ids: yt-followup 48691483974 (dispatched, success); social-post 48688443783, 48687332409, 48667183066 (success), 48644837526 (failure); yt-link 48621384632 (failure, from log).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07.

## 2026-12-11 02:37 UTC OK
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none has a "hold"; no V52 holds. Nothing posted, no only= overrides, no forced posts, queue not edited.
- tiktok_backlog.json: every past-due item has "scheduled". zion_p5 z5s4 and z5s5 carry buffer schedule fields while COMPASS and earlier logs list them as held (photos only, rule I37/I40). Owner to confirm.
- yt-followup: not dispatched. content/pending has no comment_*.json files (only ctext_*.txt comment texts, which carry no schedule field), so no overdue comment is visible to act on.
- yt-link: 02:35Z backup slot. No yt-link success in the last 12 h and none queued or in progress, so dispatched once: run 48699410639 (02:36Z, queued). Recent yt-link runs all failed with "status: login" (YouTube Studio session rejected). Owner action: manual YouTube Studio re-login (I17); until then the dispatch will fail the same way.
- social-post latest 4: 48695415963 (02:05Z) success, 48688443783 (01:14Z) success, 48687332409 (01:06Z) success, 48644837526 (20:52Z) FAILURE at the "ffmpeg (needed by the V46 silent-audio guard)" step, "E: Unable to locate package ffmpeg" (exit 100), Post skipped. Its item gs22_fb was posted later. Earlier 48643198780 (20:43Z) failed at the same step with an apt 404 on libsndfile1. The step passes in the later runs; the apt install on the runner is flaky.
- Run ids: yt-link 48699410639 (dispatched, queued), 48621384632 (failure); social-post 48695415963, 48688443783, 48687332409 (success), 48644837526 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07.

## 2026-12-11 20:37 UTC ALERT
- Posts missed: 0. social_queue.json: 304 items; every past-due item carries "done"; none has a "hold" (no V52 holds); no past-due item without done. Nothing posted, no only= overrides, no forced posts, queue not edited.
- tiktok_backlog.json: 78 items; all 68 past-due carry "scheduled"; no past-due unscheduled item; no holds.
- yt-followup: not dispatched. 10 comment_*.json files in content/pending, all with after-times in the future; earliest BUdpUHJhU9E (after 2026-12-12 01:06Z), none overdue.
- yt-link: 20:37Z is not the 02:35Z backup slot, so no dispatch. Latest failure 48864623558 (2026-12-11 20:02Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). Earlier 48758040409 (09:51Z) failed the same way. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post latest visible: 48865200467 (20:06Z), 48854567759 (19:06Z), 48830735228 (16:57Z) all success. The 4th-latest run is outside the 30-run listing, so that check is incomplete. No social-post failures visible.
- Run ids: social-post 48865200467, 48854567759, 48830735228 (success); yt-link 48864623558 (failure), 48758040409 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07.

## 2026-12-12 02:37 UTC OK
- Posts missed: 0. social_queue.json: 368 items; every past-due item carries "done" (the 6 items in the last 12 h, st24_ig/fb, z7s1_ig/fb, z7t1_ig/fb, all posted); none has a "hold"; no past-due item without done or dry_run. Nothing posted by this run, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: 84 items; 0 past-due unscheduled, 0 held. Held per COMPASS, not re-verified here: zion_p5 z5s4 and z5s5.
- yt-followup: due comment BUdpUHJhU9E (after 2026-12-12 01:06Z, about 90 min overdue) was posted by run 48920205589 (02:36Z, success; log "comment posted BUdpUHJhU9E 128 chars"). The remaining comment files are not yet due.
- yt-link: 02:35Z backup slot. No yt-link success in the last 12 h (only failure in window: 48864623558, 2026-12-11 20:02Z), none queued or in progress, so dispatched once: run 48920208528 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No linking happened. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post latest 4: 48917057550 (02:06Z), 48910606249 (01:06Z), 48865200467 (20:06Z), 48854567759 (19:06Z) all success. No failures.
- Run ids: yt-followup 48920205589 (dispatched, success); yt-link 48920208528 (dispatched, failure), 48864623558 (failure); social-post 48917057550, 48910606249, 48865200467, 48854567759 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07.

## 2026-12-12 19:35 UTC ALERT
- Posts missed: 0. social_queue.json: 368 items; every past-due item carries "done"; none has a "hold"; no past-due item without done or dry_run. Nothing posted by this run, no only= overrides, no forced posts, queue not edited. No V52 holds.
- tiktok_backlog.json: 84 items; 0 past-due unscheduled, 0 held.
- yt-followup: not dispatched. 14 comment_*.json files in content/pending, all with after-times in the future; earliest wL6AU_k6grM (after 2026-12-12 20:06Z). None overdue.
- yt-link: 19:35Z is not the 02:35Z backup slot, so no dispatch. Latest run 49012663263 (2026-12-12 18:52Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, log "status: login" (YouTube Studio session rejected). Earlier 48962291607 (10:17Z) failed the same way. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post: 49013985148 (19:05Z) and 48953228116 (08:37Z) both success. The 60-run bridge listing shows only these two social-post runs, so the latest-4 check is incomplete. No social-post failure visible.
- Other failures in the listing: none beyond yt-link.
- Run ids: social-post 49013985148, 48953228116 (success); comment-sweep 49013172247 (success); yt-link 49012663263 (failure), 48962291607 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-12 20:37 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 368 items; every past-due item carries "done"; none has a "hold" (so no V52 holds); no past-due item without done or dry_run. Nothing posted by this run except the overdue YouTube comment below; no only= overrides, no forced posts, queue not edited.
- YouTube comment posted now: wL6AU_k6grM (after 2026-12-12 20:06Z, 30+ min overdue). yt-followup run 49023229214 (dispatched 20:36Z, success; log "comment posted wL6AU_k6grM 128 chars"). The other 13 pending comments are not yet due.
- tiktok_backlog.json: 84 items; 0 past-due unscheduled, 0 held.
- yt-link: 20:37Z is not the 02:35Z backup slot, so no dispatch. Latest run 49012663263 (2026-12-12 18:52Z) FAILED in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). Earlier 48962291607 (10:17Z) failed the same way. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post: 49020126180 (20:05Z), 49013985148 (19:05Z), 48953228116 (08:37Z) all success. The bridge listing shows only these three social-post runs, so the 4th-latest check is incomplete. No social-post failure visible.
- Run ids: yt-followup 49023229214 (dispatched, success); yt-link 49012663263 (failure), 48962291607 (failure); social-post 49020126180, 49013985148, 48953228116 (success); comment-sweep 49013172247 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-13 02:45 UTC ALERT
- Posts missed: 0 queue posts. social_queue.json: 368 items; all 316 past-due items carry "done"; none has a "hold" (so no V52 holds); no past-due item without done. Nothing forced, no only= overrides, queue not edited.
- Posted now: YouTube comment FJSzAZG_B78 (after 2026-12-13 01:06Z, about 90 min overdue). yt-followup run 49057203256 (dispatched 02:36Z, success; log "comment posted FJSzAZG_B78 128 chars"). The other 13 pending comments are not yet due (earliest rhLUZNJEqFo, after 2026-12-13 20:06Z).
- tiktok_backlog.json: 84 items; 70 past-due, all carry "scheduled"; 0 held, 0 past-due unscheduled.
- yt-link: 02:35Z backup slot. No yt-link success in the last 12 h and none queued or in progress, so dispatched once: run 49057206019 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected; rolling copy from 2026-11-29 23:11 UTC). No linking happened. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post latest 4: 49054552975 (02:06Z), 49049217523 (01:05Z), 49048500399 (00:58Z), 49020126180 (2026-12-12 20:05Z) all success. No failures.
- Run ids: yt-followup 49057203256 (dispatched, success); yt-link 49057206019 (dispatched, failure), 48920208528 (failure); social-post 49054552975, 49049217523, 49048500399, 49020126180 (success).

## 2026-12-13 19:37 UTC ALERT
- Posts missed: 0. social_queue.json: 368 items; no past-due item lacks "done" without a hold. No past-due holds, so no V52 holds. Nothing posted now (no forced posts, no only= overrides, queue not edited).
- V52 HELD: none.
- tiktok_backlog.json: 84 items; 71 past-due, all with "scheduled"; 0 held; 0 past-due unscheduled.
- social-post: 49150986716 (19:05Z) and 49120060593 (14:13Z) success. Only these two appear in the 30-run listing, so the latest-4 check is incomplete; no failure seen.
- yt-link FAILED: 49146430141 (18:22Z) and 49085604100 (08:10Z), both in the "Link" step: scripts/yt_studio_link.py exit 2, "status: login" (YouTube Studio session rejected). The 02:35Z backup slot has passed and no yt-link run is queued or in progress, so no dispatch. Owner action: manual YouTube Studio re-login (I17).
- yt-followup: not dispatched. All 13 pending comments have "after" in the future (earliest rhLUZNJEqFo, after 2026-12-13 20:06Z).
- Run ids: social-post 49150986716, 49120060593; yt-link 49146430141 (failure), 49085604100 (failure).

## 2026-12-14 02:38 UTC OK
- Posts missed: 0. social_queue.json: 368 items; no item past due without "done" and without "hold"; no dry_run. Nothing posted by this run, no only= overrides, no forced posts, queue not edited. No V52 holds. Held, not V52: none in queue.
- tiktok_backlog.json: 84 items; 0 past-due unscheduled, 0 held.
- yt-followup: due comment hyXmhbcr1OI (after 2026-12-14 01:06Z, about 90 min overdue) was dispatched once: run 49199562145 (02:36Z) success; log "comment posted hyXmhbcr1OI 128 chars". The other 11 pending are not yet due (earliest L1mWMoJvt60, after 2026-12-15 01:06Z).
- yt-link: 02:35Z backup slot. No yt-link success in the visible window (run list reaches back only to 18:30Z), none queued or in progress, so dispatched once: run 49199571709 (02:36Z) FAILED in the "Link" step, scripts/yt_studio_link.py exit 2, log "status: login" (YouTube Studio session rejected). No linking happened. Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post latest 4: 49196045873 (02:05Z), 49189349277 (01:05Z), 49157366190 (20:05Z), 49150986716 (19:05Z) all success. No failures.
- Other failure seen, not investigated: pages build and deployment 49159377557 (2026-12-13 20:24Z) failure.
- Run ids: yt-followup 49199562145 (dispatched, success); yt-link 49199571709 (dispatched, failure), 49146430141 (failure); social-post 49196045873, 49189349277, 49157366190, 49150986716 (success).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-15 19:36 UTC ALERT
- Posts missed: 0. Nothing posted now. social_queue.json: 368 items; every past-due item carries "done"; none has a "hold" (so no V52 holds); no past-due item without done. Queue not edited, no only= overrides, no dry_run. Next due z7s8_fb and z7s8_ig at 20:00Z (not yet due).
- V52 HELD: none.
- tiktok_backlog.json: 84 items; 0 past-due unscheduled, 0 held.
- yt-followup: not dispatched. 9 comment_*.json files in content/pending, all after-times in the future; earliest xQYyW_gWogk (after 2026-12-15 20:06Z). None more than 30 min overdue.
- yt-link FAILED: latest 49567437637 (2026-12-15 14:48Z), failed in the "Link" step: "status: login" (YouTube Studio session rejected), exit 2. Earlier runs 49085604100 and 49146430141 failed the same way. No backup dispatch (11:36 PT, not the 02:35Z slot). Owner action: manual YouTube Studio re-login (I17); until then every yt-link run fails.
- social-post: latest visible 49622968593 (19:05Z) and 49595837969 (16:56Z), both success. No social-post failure in the 30-run listing; the 4th-latest check is incomplete because only 2 social-post runs are visible.
- Other failure seen, not investigated: none beyond yt-link.
- Run ids: social-post 49622968593, 49595837969 (success); yt-link 49567437637 (failure).
- Log note: the 63 entries lost in commit e013bb6 are still not restored. Recovery source is commit 59bbf07 (`git show 59bbf07:content/logs/watchdog.md`).

## 2026-12-15 20:36 UTC OK
- Posts: 0 missed. social_queue.json: 368 items checked; no item past its "at" time without done/hold. Nothing posted, no only= overrides.
- V52 HELD: none in the queue.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- yt-followup: dispatched once (run 49641430262, success). Comment posted: xQYyW_gWogk (128 chars). Other pending comments not yet due.
- social-post, latest 3 runs: 49635298398 (20:06Z) success; 49622968593 (19:05Z) success; 49595837969 (16:56Z) success.
- yt-link: latest 49567437637 (2026-12-15 14:48Z) FAILED in the "Link" step, log "studio status: login" (exit 2, YouTube Studio session rejected). Not the 02:35Z backup slot, so no dispatch this run. Manual YouTube Studio re-login needed.
- Not social-post, FYI: spotify-keepalive 49551002385 (13:27Z) failed.
- Logging: watchdog.md updated via local commit and push to main (social_put_file not used; full-file rewrite judged too large).

## 2026-12-16 19:35 UTC ALERT
- Missed posts: none. Queue (368 items) has no past-due item without a done field or hold; TikTok backlog has no past-due unscheduled item. Nothing posted by this run.
- V52 holds hit: none.
- social-post runs: latest two (49880019208, 49875016819) success; no social-post failure in the last 15 runs.
- FAILED yt-link run 49824367294 (2026-12-16 14:49 UTC, job "go"): step "Link" (xvfb-run python3 scripts/yt_studio_link.py) exit 2; log "studio status: login" (rolling session copy from 2026-11-29 has expired). Needs a fresh YT Studio session login; not fixed by this run.
- yt-link backup dispatch: not due (runs only on the 18:35 PT check); not dispatched.
- yt-followup: 7 content/pending/comment_*.json files, all "after" times in the future (earliest 2026-12-16T20:06Z); not dispatched.
- Run ids used: 49880019208, 49875016819, 49824367294 (plus run list of 15).

## 2026-12-16 20:36 UTC ALERT
- Missed posts: 0. social_queue.json: 368 items; 344 done, 24 not yet due, 0 past-due without done/hold. Nothing posted, no only= dispatch.
- V52 HELD: none (no past-due item carries a hold).
- TikTok backlog: every past-due item has a "scheduled" field.
- social-post.yml, latest 4 runs: 49892548050 (20:05Z), 49880019208 (19:05Z), 49875016819 (18:41Z), 49747824177 (07:53Z): all success.
- yt-link.yml FAILED, 2 runs: 49824367294 (2026-12-16 14:49Z) and 49758758752 (08:58Z). Step "Link" exit code 2; log says "studio status: login", i.e. the rolling YouTube Studio session no longer logs in. Needs a fresh Studio session login; this run did not fix it. No yt-link success in the last 30 runs.
- yt-link backup dispatch: not applicable (this is not the 18:35 PT run); not dispatched.
- yt-followup: 7 content/pending/comment_*.json. Earliest "after" is 2026-12-16T20:06Z, 29 min past at check (threshold is 30 min); the rest are later. Not dispatched; re-check on the next run.
- Run ids used: 49892548050, 49880019208, 49875016819, 49747824177, 49824367294, 49758758752 (read only, no dispatches).

## 2026-12-17 01:35 UTC ALERT
- Missed posts: none. Queue checked (368 items): no past-due item without a done record and without a hold. Latest posted: z8s1_ig/z8s1_fb at 01:10Z.
- Posted now: none. V52 holds: none found among past-due items.
- tiktok_backlog.json: 78 past-due items, all have a "scheduled" field.
- social-post.yml, latest 4 runs: 49947477807, 49944429510, 49892548050, 49880019208 all success.
- yt-link.yml run 49946786527 (01:01Z) FAILED at step "Link" (exit code 2, studio status: login): the rolling YouTube Studio session (copy from 2026-11-29) was rejected. Upload artifact was empty. Owner needs to refresh the YT Studio session secret.
- yt-followup: no comment_*.json past its after time by more than 30 min (nearest OhEaLZNcnOE, after 01:06Z). Not dispatched.
- yt-link backup dispatch: not due (runs only on the 02:35Z check). Not dispatched.
- Run ids used: 49947477807, 49944429510, 49892548050, 49880019208, 49946786527.
- Log write: pending until social_put_file returns ok.

## 2026-12-17 02:37 UTC ALERT
- Queue scan (368 items, now 02:36Z): no missed posts; no past-due unheld item lacking done. No stories missed. Posted now: none.
- V52 holds: none among past-due items. Nothing forced.
- social-post: last 3 runs in the 30-run window succeeded (49956310249, 49947477807, 49944429510). No failures.
- yt-link FAILED: run 49946786527 (2026-12-17 01:01Z), step Link (scripts/yt_studio_link.py), exit code 2; log shows studio status: login, i.e. the rolling YouTube Studio session (copied 2026-11-29) is expired. Needs a fresh YT_STUDIO_SESSION login.
- yt-link backup dispatch (18:35 PT run): no successful yt-link in last 12h, so dispatched once: run 49960696051 (created 02:36Z, in progress at report time). Expect the same login failure until the session is refreshed.
- yt-followup: 5 comment_*.json pending, earliest after=2026-12-17T20:06Z, none overdue; no dispatch.
- TikTok backlog: 0 past-due unheld items missing a scheduled field. All posts on time.
- Log write: this entry.

## 2026-12-17 19:40 UTC ALERT
- Posts: 0 missed. social_queue.json: 390 items, none past-due without done/dry_run and without hold. Nothing posted now (no forced posts, no only= overrides, no dry_run).
- V52 HELD in queue: none (0 holds in the queue). Build-gate V52 block: yellowstone-ys23-shorts run 50133219576 (19:02Z) cross-video duplicate picture (ch3 Chief Joseph pictures in y2t5, y3s4). Nothing from it is queued; not posted.
- Failing runs: yellowstone-ys23-shorts 50134286891 (19:07Z) build failed: own clip ys_j_fountainpaint_20211004105006 too short (needs frame 602 of 602). gc-spec 50138149270 (19:26Z, not social-post) failed in step "Specs", exit 1, no traceback in the log tail.
- social-post, latest in the 30-run window: 50134036205 (19:06Z) success; 50131724953 (18:55Z) success. Only 2 social-post runs fall in that window, so the latest-4 check is incomplete.
- tiktok_backlog.json: every past-due non-held item has "scheduled".
- YouTube: 11 comment_*.json pending; earliest "after" is 2026-12-17T20:06Z, so none overdue. yt-followup not dispatched.
- yt-link: no run in the 30-run window. Backup dispatch is for the 02:35Z run only, so not dispatched now.
- Next due: z8s2_ig and z8s2_fb at 2026-12-17T20:00Z.

## 2026-12-17 20:36 UTC OK
- Missed posts found: 0 (queue: all 352 past-due items have done/permalink; none without done, none held).
- Posted now: none. Latest posted: z8s2_ig/z8s2_fb 20:00Z (IG permalink DhEA86cRT8r; FB reel 1066598823116007 published).
- Stories: z8t2_ig/z8t2_fb 19:00Z done (media 18136618789764729).
- tiktok_backlog: 0 past-due unscheduled, unheld.
- V52 holds: none encountered among past-due items.
- yt-followup: no comment_*.json past its after-time (earliest after 2026-12-18T01:06Z); not dispatched. A yt-followup run 50151754366 was already in_progress (created 20:35:45Z, not by this watchdog).
- yt-link: backup dispatch not due (window 02:35Z); not dispatched. yt-link runs were not in the last 30 social-repo runs, so their status is not verified here.
- social-post.yml: none of the last 30 social-repo runs was social-post.yml, so the last-4 conclusion check could not be completed; indirect evidence: all recent posts recorded done with permalinks.
- Other failures seen in last 30 social-repo runs (outside social-post/yt-link scope, not investigated): gc-shorts 50146655544, yellowstone-ys23-shorts 50146139033, yt-audio-track 50148099306.
- Run ids used: 50151754366 (yt-followup, in progress, not triggered here), none triggered by this run.

## 2026-12-18 01:38 UTC OK
- Missed posts: 0. social_queue.json: 354 past-due items, all have done (permalink/media_id); none held, none dry_run. Posted now: none.
- V52 holds: none among past-due items. TikTok backlog: every past-due unheld item has a scheduled field.
- social-post.yml: run 50198204542 (01:05Z) success. Only one social-post run is in the last 30 repo runs, so the latest-4 check is incomplete.
- yt-followup: comment viQTj4DdzfU (after 2026-12-18T01:06Z) was 30+ min overdue, so dispatched once: run 50202563285 (01:36Z) success, log says comment posted viQTj4DdzfU (128 chars). Other comment_*.json not yet due.
- yt-link.yml: run 50179097398 (2026-12-17 23:02Z) FAILED at step Link (exit 2, studio status: login). The rolling YouTube Studio session is expired; owner needs a fresh YT_STUDIO_SESSION. Backup dispatch not applicable (this run is 17:35 PT, not the 18:35 PT run).
- Other failures outside scope (not investigated further): yo-shorts 50177238908, 50177246273, 50177252581, 50178969936 (22:51-23:02Z), build step: own clip yo_j_maderacounty_20231005120129 too short (needs frame 210 of 210). Also pages build cancelled 50178264737, 50178259670, 50186539490.
- Run ids used: 50198204542, 50202563285, 50179097398, 50177238908.

## 2026-12-18 02:40 UTC ALERT
- Missed posts: none in content/social_queue.json (all past-due items done or held). TikTok backlog: all 80 past-due items scheduled, none held.
- V52 holds: none encountered.
- social-post runs in visible window (since 23:02Z): 50206601065 success, 50205517701 success, 50198204542 success. Fourth latest not in the bridge window.
- yt-followup: no pending comment past its after time (earliest after 2026-12-18T20:06Z); none dispatched. Recent yt-followup runs 50202563285 and 50195118768 succeeded.
- yt-link FAILED: 50205799867 (02:00Z) and 50179097398 (23:02Z), step Link, log shows '***studio*** status: login' (YouTube Studio session expired, stored session cookies not logged in).
- BACKUP DISPATCH: yt-link dispatched at 02:36Z (no success visible in the last 12 hours, none queued). Run 50210748105 FAILED at step Link with the same 'status: login' error. Needs a fresh YT_STUDIO_SESSION secret.
- Logging: this entry written by watchdog.

## 2026-12-18 19:40 UTC ALERT
- Missed posts: none in content/social_queue.json (358 past-due items, all with done or hold). Nothing posted by watchdog this run.
- V52 holds: none among past-due items.
- TikTok backlog: all past-due items scheduled, none held.
- social-post runs: 50372545564 (19:33Z) success, 50367576650 (19:05Z) success, 50318772177 (14:45Z) success, 50251699686 (07:52Z) success. No failures in latest 4.
- yt-followup: last run 50365866519 (18:56Z) success, no comment due at that time. Pending comment files still exist with later after-times; not re-dispatched.
- yt-link FAILED: 50271545909 (09:59Z), step Link, exit code 2, log shows '***studio*** status: login' (YouTube Studio session expired). No yt-link success in last 12 hours. Backup dispatch not run (only on the 18:35 PT run). Needs a fresh YT_STUDIO_SESSION secret.
- Logging: this entry written by watchdog.

## 2026-12-18 20:40 UTC ALERT
- Missed: 1 YouTube comment PeOxQ3F3vqE (after 2026-12-18T20:06Z, 31 min overdue). Posted now via yt-followup run 50383467991 (dispatched by watchdog; log: "comment posted PeOxQ3F3vqE 128 chars").
- Social queue: 0 missed IG/FB/TikTok items; 360 past items all done; no held items (no hold fields in queue). tiktok_backlog: 0 past-due unscheduled items.
- V52 HELD: none (no hold fields in social_queue.json).
- social-post last 4 runs: 50378160780, 50372545564, 50367576650, 50318772177 all success. No social-post failures.
- comment-sweep run 50377937154 (20:04Z) failed at checkout: git fetch to github.com port 443 refused, then TLS RPC failure (runner network). Next run 50380201144 (20:18Z) succeeded; not a post failure.
- yt-link.yml: no run in the last 30 workflow runs (since ~14:45Z), so the 19:37Z cron did not run. Backup dispatch not due this run (02:35Z only); not dispatched.
- Stories expired/overdue: none.
- Run ids used: 50383467991 (yt-followup, posted PeOxQ3F3vqE), 50378160780, 50372545564, 50367576650, 50318772177 (social-post), 50377937154 (comment-sweep failure), 50365866519 (yt-followup 18:56, all not yet).

## 2026-12-19 01:38 UTC ALERT
- Missed posts: 0 in social_queue.json (362 past-due items, all carry done; no hold fields). Nothing posted via social-post; no only= dispatch.
- Missed YouTube comment: sh1qNCbFiCs (overdue after the 22:49Z yt-followup run). Dispatched yt-followup once: run 50426341530 (01:36Z) success, log: "comment posted sh1qNCbFiCs 128 chars". Posted now.
- V52 HELD: none. No hold fields anywhere in the queue.
- tiktok_backlog.json: 82 past-due items, 0 unscheduled.
- social-post latest 4 runs: all success (50422862600, 50410093934, 50378160780, 50372545564). No social-post failures.
- FAILED yt-link runs 50406881278 (23:02Z) and 50405586167 (22:53Z): step Link, exit code 2, log "***studio*** status: login". YouTube Studio session expired (rolling copy from 2026-11-29). Owner action: manual YouTube Studio re-login to refresh YT_STUDIO_SESSION. No yt-link success in the last 12 hours.
- yt-link backup dispatch: not done. This run is the 17:35 PT firing, not the 18:35 PT slot (02:35Z).
- Run ids used: 50426341530 (yt-followup, posted), 50422862600, 50410093934, 50378160780, 50372545564 (social-post), 50406881278, 50405586167 (yt-link failures).
- Logging: this entry written by watchdog.

## 2026-12-19 02:38 UTC ALERT
- Missed posts: none. All 364 past-due queue items have a "done" record; none held.
- Latest 4 social-post runs (50431860992, 50429430873, 50422862600, 50410093934): all success.
- TikTok backlog: every past-due item has "scheduled". Nothing to post.
- V52 holds: none in the due window.
- YouTube comments: 49 content/pending/comment_*.json. Sampled 7; all "after" times are in the future, so no yt-followup dispatch. Last yt-followup run 50430206198 success (02:13Z). Remaining 42 not individually read.
- yt-link FAILED: step "Link" (scripts/yt_studio_link.py), log "***studio*** status: login", exit 2. The stored YouTube Studio session (rolling copy from 2026-11-29) has expired. Earlier failures: 50406881278 (Dec 18 23:02Z, verified) and 50405586167 (22:53Z, failure, cause not read).
- Backup yt-link dispatch (02:35Z slot): done, run 50432638641, failed with the same login error.
- Action needed by a person: refresh the YouTube Studio login/session secret (YT_STUDIO_SESSION). The watchdog cannot fix this.
- Run ids used: 50431860992, 50429430873, 50422862600, 50410093934 (social-post); 50430206198 (yt-followup); 50406881278, 50405586167, 50432638641 (yt-link).
- Logging: this entry written by watchdog.

## 2026-12-19 19:36 UTC ALERT
- Missed posts: none. social_queue.json has 366 past-due items; all have a done record, none held. No V52 holds in queue.
- Backlog: tiktok_backlog.json has 83 past-due items, all with a scheduled field. OK.
- YouTube followups: no comment_*.json pending with after before now (earliest after = 2026-12-19T20:06Z). yt-followup not dispatched.
- Failing: yt-link.yml run 50471589057 (2026-12-19 09:36 UTC) failed in step "Link" with "status: login" (exit code 2). The YouTube Studio session is expired. Needs a person to refresh the YT_STUDIO_SESSION secret. The watchdog cannot fix this.
- Backup yt-link dispatch: not applicable (only on the 02:35Z slot; this is the 19:35Z run).
- social-post failures in latest runs: none (3 of the latest social-post runs succeeded: 50527573640, 50524972933, 50498960942).
- Run ids used: 50527573640, 50524972933, 50498960942 (social-post); 50523673947, 50497428842 (yt-followup); 50471589057 (yt-link, failure).
- Logging: this entry written by watchdog.

## 2026-12-19 20:35 UTC OK
- Missed posts: 0. All 368 past-due queue items have a done record; none held. No V52 holds (no hold fields in queue). Nothing posted by watchdog this run.
- social-post.yml latest 4 runs all success (50533634229, 50527573640, 50524972933, 50498960942). No failures to explain.
- yt-followup: no comment_*.json past the 30-min cutoff. Nearest: comment_YUlNZcDLG_s (after 2026-12-19T20:06Z), picked up on next check. Not dispatched.
- yt-link: no yt-link.yml run in the last 30 workflow runs (window starts 2026-12-19T10:25Z). Run 20:35Z is not the 02:35Z backup slot; no dispatch.
- tiktok_backlog: 146 items, 83 due in past, all have a scheduled field.
- Run ids checked: 50535663317 (latest pages), 50533634229 (social-post).

## 2026-12-20 01:35 UTC ALERT
- Missed posts: none. Queue: 370 past-due items, all have "done"; no holds, no V52 holds, nothing posted by watchdog this run.
- TikTok backlog: 84 past-due items, all have "scheduled"; none held.
- social-post last 4 runs: all success (50563050104, 50559923305, 50544610280, 50533634229).
- yt-followup: no comment_*.json due (latest run 50562331686 at 01:00Z logged "not yet" for all pending; sampled comment_02T7e8dXkK4 is due 2027-01-03). No dispatch.
- yt-link run 50548158123 (2026-12-19 22:30Z) FAILED at step "Link" (exit code 2, log: "status: login"): the YouTube Studio session was not logged in; the rolling session copy needs renewing. Not fixed here.
- Backup yt-link dispatch: not applicable (this run is 17:35 PT, not the 18:35 PT run).

## 2026-12-20 02:41 UTC ALERT
- Posts: 0 missed. Queue (616 items): all 372 past-due items have a done record; no hold fields in queue. TikTok backlog: 84 past-due scheduled, 0 unscheduled. No V52 holds in queue (none reported). No forced items, so no Zion look-alike check needed.
- Social-post latest 4 runs (50568427907, 50563050104, 50559923305, 50544610280): all success.
- YouTube comments: yt-followup 50571287877 dispatched; log shows "comment posted VzibqTortIA 128 chars" (was 01:06Z, missed by the 00:59Z run). All other pending comments have future "after" times.
- yt-link backup dispatch (18:35 PT run): dispatched yt-link.yml run 50571230563 -> FAILURE at step "Link": "***studio*** status: login" then "Process completed with exit code 2". Cause: saved YouTube Studio session (content/private/yt_studio_session.enc) is logged out. Earlier run 50548158123 (2026-12-19 22:30Z) failed the same way. Needs owner to re-login/refresh the Studio session; no related-video links added since 2026-12-19 14:35Z.
- Runs used: 50571287877 (yt-followup, success), 50571230563 (yt-link, failure), 50548158123 (yt-link earlier, failure).

## 2026-12-20 19:40 UTC ALERT
- Posts: 0 missed. Queue (616 items): every item with "at" before now has a done record; no hold fields in queue. Nothing posted by watchdog this run (no `only=` dispatches).
- V52 holds: none (no hold fields in queue; COMPASS top block has the rule, nothing active to report).
- TikTok backlog: 85 past-due items, 0 unscheduled.
- social-post.yml: latest runs 50667277168 (19:05Z, success), 50653574034 (16:58Z, success), 50620900772 (11:45Z, success). The 4th-latest social-post run is older than the 30-run listing window, so not checked.
- yt-followup: pending comment_*.json all read (50 files); earliest "after" is 2026-12-20T20:06Z, none past the 30-min cutoff. Not dispatched. Last run 50662886065 (18:24Z) success.
- yt-link FAILURE run 50609005167 (2026-12-20 09:42Z), step "Link": "***studio*** status: login" then exit code 2. Cause: saved YouTube Studio session (content/private/yt_studio_session.enc) is logged out; the rolling session copy needs re-login by the owner. Still unresolved; no related-video links added while it is down.
- yt-link backup dispatch: not applicable (this run is 11:35 PT, not the 18:35 PT slot). Not dispatched.
- Run ids used: 50667277168, 50653574034, 50620900772, 50662886065, 50609005167, 50670432214 (comment-sweep, in progress, not touched).

## 2026-12-20 20:40 UTC OK
- Scheduled-post check: queue has 0 missed posts (all 376 past-due items have a done record; none on hold). No item posted by watchdog this run.
- TikTok backlog: 0 past-due unscheduled items.
- social-post runs checked (last 4): 50676029444 success, 50673555920 success, 50667277168 success, 50653574034 success. No failures.
- YouTube: 1 pending comment past its time (bqhLYRWVNB0, due 2026-12-20T20:06Z) -> yt-followup run 50676849063 success, log: comment posted bqhLYRWVNB0. Other 49 pending comments due 2026-12-21 or later.
- yt-link.yml: no runs in last 30 workflow runs, no failures. Backup dispatch not applicable (this is the 12:35 PT run; dispatch is for the 18:35 PT run only).
- Run ids used: 50676849063 (yt-followup), 50676029444, 50673555920, 50667277168, 50653574034 (social-post).

## 2026-12-21 01:38 UTC ALERT
- Missed social posts: 0. social_queue.json: 378 past-due items, all carry "done"; 0 past-due items without done and without hold; no overdue stories. Nothing forced, no only= overrides.
- TikTok backlog: 0 past-due unscheduled unheld items.
- V52 HELD: none.
- YouTube comment pWWdsHS5aMs (due 01:06Z) was late by about 30 min. yt-followup run 50708672250 posted it (log: "comment posted pWWdsHS5aMs 128 chars"). Other pending comments are not yet due (earliest next 2026-12-21T20:06Z).
- social-post latest runs 50705181251, 50696623856, 50676029444: all success, no failures.
- yt-link run 50690584137 (2026-12-20 22:47Z) FAILED at step "Link", exit code 2. Studio status was "login", so the YouTube Studio session (content/private/yt_studio_session.enc) has expired. Needs a fresh login and session refresh by the owner.
- yt-link backup dispatch: not done (this is the 17:35 PT run, not the 18:35 PT run).
- Runs used: 50708672250 (yt-followup, success).

## 2026-12-21 02:40 UTC ALERT
- ALERT: yt-link failed twice, both with the YouTube Studio session at login (needs owner re-login / session refresh, see COMPASS I17).
- Missed social posts: 0. social_queue.json: 380 past-due items, all carry "done"; 0 past-due without done and without hold; no overdue stories. Nothing forced, no only= overrides, no dry_run.
- TikTok backlog: 0 past-due unscheduled unheld items (146 post items checked).
- V52 HELD: none (0 hold fields in queue).
- social-post latest 4 runs (50711821863, 50705181251, 50696623856, 50676029444): all success, no failures.
- yt-followup: pending comment files not yet due at the 02:08 run (log "not yet" for all remaining); last run 50712148011 success. No dispatch needed.
- yt-link: run 50690584137 (2026-12-20 22:47Z) FAILED at step "Link", exit code 2, Studio status "login". Backup dispatch on this 18:35 PT run: triggered yt-link.yml, run 50715453853 (02:36Z) FAILED at step "Link", exit code 2, same cause: "status: login". Dispatch used once.
- Runs used: 50715453853 (yt-link, failure), 50690584137 (yt-link, failure), 50712148011 (yt-followup, success), 50711821863 (social-post, success).

## 2026-12-21 19:36 UTC OK
- Queue: 616 items; past-due and unposted with no hold: 0 (no missed posts). No held items; no V52 holds.
- TikTok backlog: 146 items; no due-and-unscheduled items.
- social-post (last runs): 50876484259 (19:05Z) success; 50803101307 (12:42Z) success. No failures in last 30 runs.
- yt-followup: 0 comment_*.json due (all 59 pending have after-time in 2027); no dispatch needed. Last run 50875263993 success.
- yt-link: run 50787220338 (2026-12-21 11:08Z) conclusion failure, step "Link" failed: YouTube Studio session not logged in ("status: login", "Process completed with exit code 2"), so the saved session has expired. No backup dispatch (not the 18:35 PT run).
- Posted now: none. Log written by watchdog task 2026-12-21 19:36Z.

## 2026-12-21 20:40 UTC ALERT
- Queue check: 384 past items, all have a done record, none missed (no items without done/hold past due). Stories: none expired unposted.
- TikTok backlog: 146 items, 0 past-due unscheduled.
- Missed posts posted now: none.
- V52 HELD: none encountered among past items.
- YT pending comments: m60EQpLu6CQ was 34 min overdue (after 2026-12-21T20:06Z); dispatched yt-followup run 50893620986 (success), log: "comment posted m60EQpLu6CQ 128 chars". All other 49 pending comments are dated after 2026-12-21T20:06Z (next: 2026-12-22T01:06Z); "not yet".
- social-post runs (latest 3 in last 30 runs): 50887687747 success, 50876484259 success, 50803101307 success. No failures.
- yt-link: last run 50787220338 (2026-12-21 11:08Z) failure at step "Link" (exit code 2, status: login, rolling session from 2026-11-29). Not fixed here; needs a fresh yt studio session. Backup dispatch not applicable (runs 02:35Z only).
- Log step: ok.
Runs used: 50893620986 (yt-followup), 50787220338 (yt-link inspected).

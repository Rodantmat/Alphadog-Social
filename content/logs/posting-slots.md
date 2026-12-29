# Posting slots report log

## 2026-11-30 01:12 UTC OK
- Slot: 17:05 PT Reels (Sun Nov 29). Run 46332816192 (social-post, success; created 01:06:03Z, triggered with no inputs). Posted z5s1_ig https://www.instagram.com/reel/DgWMTamxdKX/ (IG media_id 18200122030395741) and z5s1_fb https://www.facebook.com/reel/4609520105962644/ (FB post_id 1134303806035278). No retries needed.
- TikTok backlog -> Buffer: step succeeded. Buffer scheduled zion_p6_z6s3.mp4 for 2026-12-03T22:00Z (Buffer 6b0ccc14fdca5b48941db440).
- Queue check: z5s1 ig/fb were the only past-due items without done/hold; both now done. No retries needed.
- No DUPLICATE BLOCKED lines. Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded (same as prior runs).
- Next due: z5s2 ig/fb reels 2026-11-30 20:00Z (12:05 PT).
- Run ids used: 46332816192.

## 2026-11-30 02:08 UTC OK
- Slot: 18:05 PT Stories (Sun Nov 29). Run 46338755104 (social-post, success; created 02:05:57Z, triggered once with no inputs). "Anything due?" = no; Post step skipped.
- Nothing posted: no queue item due this slot. Queue: 246 items; 0 past-due without done/hold (z6t1 ig/fb already done); no retries needed.
- TikTok backlog -> Buffer: step succeeded; nothing reported as scheduled.
- Anomaly, no post impact: a second social-post run 46338850999 (created 02:06:54Z, success, Post skipped) appeared although only one dispatch was sent by this task; source not identified.
- No DUPLICATE BLOCKED lines; no errors.
- Next due: z5s2 ig/fb reels 2026-11-30 20:00Z (12:05 PT).
- Run ids used: 46338755104, 46338850999.

## 2026-11-30 20:12 UTC OK
- Slot: 12:05 PT Reels (Mon Nov 30). Run 46502390485 (social-post, success; dispatched 20:05:54Z, triggered with no inputs).
- Posted z5s2_ig https://www.instagram.com/reel/DgYOxpatCSH/ (IG media_id 18115496840087028) and z5s2_fb https://www.facebook.com/reel/1827069025222545/ (FB post_id 1135157392616586). No retries needed.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Queue check: 246 items; z5s2 ig/fb were the only past-due items without done/hold; both now done. z5s3 (2026-12-01 01:00Z) onward not yet due.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded. No DUPLICATE BLOCKED lines.
- Run ids used: 46502390485.

## 2026-12-01 02:10 UTC OK
- Slot: 18:05 PT Stories (Mon Nov 30). Run 46558485750 (social-post, success; created 02:06:07Z, triggered with no inputs). "Anything due?" = no; Post step skipped.
- Nothing posted: no queue item due this slot. Queue: 246 items; 0 past-due without done/hold; no retries needed.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- No DUPLICATE BLOCKED lines; no errors.
- Next due: z5s3 ig/fb reels 2026-12-01 01:00Z was already done; next pending is z5s4 (not yet due).
- Log written via local clone (social_put_file would require resending the full ~44KB file); commit to main.
- Run ids used: 46558485750.

## 2026-12-01 19:12 UTC ALERT
- Slot: 11:05 PT Stories (Mon Dec 1). Run 46722425527 (social-post, success; created 19:06:07Z, triggered with no inputs). Nothing posted: "Anything due?" = no, Post step skipped.
- Guard: "GUARD ok: nothing to hold"; V48 adjacent gate PASS (6 pending, 0 problems). V52 HELD: none reported this run.
- HELD, not posted (owner hold note "photos only, no own clips (rule I37/I40)", not V52 text): z5s4 ig/fb (due 2026-12-01 20:00Z) and z5s5 ig/fb (due 2026-12-02 01:00Z). Not forced, not un-held. They stay missing until rebuilt with own D: clips or the owner decides.
- Queue check: 246 items; 0 past-due without done/hold; no retries needed. Next pending: z5s4 (held), z6s1 ig/fb 2026-12-02 20:00Z.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- No DUPLICATE BLOCKED lines; no errors.
- Run ids used: 46722425527.

## 2026-12-01 20:10 UTC ALERT
- Slot: 12:05 PT Reels (Tue Dec 1). Run 46733883873 (social-post, success; created 20:06:17Z, triggered with no inputs).
- ALERT (held, not missed by the bot): z5s4 ig/fb (due 2026-12-01 20:00Z) and z5s5 ig/fb (due 2026-12-02 01:00Z) are HELD by the publish guard: "HOLD 2026-11-30 owner: photos only, no own clips (rule I37/I40); rebuild with own D: clips before posting". The hold text does not say V52, but these are the known COMPASS holds. Not posted, not forced, not un-held. Needs own D: clips rebuild or owner decision.
- Queue check: no past-due undone items without hold; z6s1-z6s3 not yet due. No retries needed.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Guard: "GUARD ok: nothing to hold" (publish_guard); no DUPLICATE BLOCKED lines; non-fatal download-artifact "shorts"/"promo" not found, footage-branch fallback succeeded.
- V52 HELD: none reported as V52 by the guard this run.
- Run ids used: 46733883873.

## 2026-12-02 01:10 UTC ALERT
- Slot: 17:05 PT Reels (Mon Dec 1). Run 46784451103 (social-post, success; created 01:06:01Z, triggered with no inputs). Nothing posted: the publish guard held the two due items, so Post had nothing to send.
- ALERT, still missing: z5s4 ig/fb (due 2026-12-01 20:00Z) and z5s5 ig/fb (due 2026-12-02 01:00Z) are HELD with "HOLD 2026-11-30 owner: photos only, no own clips (rule I37/I40); rebuild with own D: clips before posting". The hold text does not contain "V52", but it is the same photos-only look-alike case the owner blocked, so they were not forced or un-held. Needs own D: clips rebuild or an owner decision.
- V52 HELD: none tagged V52 in this run.
- Queue check (queue fetched 01:06Z): 246 items, 10 undone; the only past-due undone items are the 4 held ones above; no retries needed; next pending z6s1-z6s3 (not yet due).
- Non-fatal: download-artifact "shorts"/"promo" not found; footage-branch fallback succeeded. No DUPLICATE BLOCKED lines; no workflow step broken.
- TikTok backlog -> Buffer: nothing to feed (no unscheduled items due within 4 days).
- Run ids used: 46784451103.

## 2026-12-02 02:12 UTC ALERT
- Slot: 18:05 PT Stories (Mon Dec 1). Run 46792451724 (social-post, success; created 02:05:59Z, triggered with no inputs).
- Nothing posted by the run: the Post step held the due items (z5s4, z5s5 below), so nothing was sent.
- ALERT, still missing: z5s4 ig/fb (due 2026-12-01 20:00Z) and z5s5 ig/fb (due 2026-12-02 01:00Z) are HELD with "HOLD 2026-11-30 owner: photos only, no own clips (rule I37/I40); rebuild with own D: clips before posting". No "V52" text in the hold. Not forced, not un-held. Needs own D: clips rebuild or an owner decision.
- V52 HELD: none tagged V52 in this run.
- Queue check (queue fetched after the run): 246 items; the only past-due undone items are the 4 held ones; z6s1-z6s3 (due 2026-12-02 20:00Z onward) not yet due. No retries needed.
- Non-fatal: download-artifact "shorts"/"promo" not found; footage-branch fallback succeeded. No DUPLICATE BLOCKED lines; no workflow step broken.
- TikTok backlog -> Buffer: step succeeded; no scheduled item was reported in the run log.
- Run ids used: 46792451724.

## 2026-12-04 02:14 UTC OK
- Slot: 11:05 PT Stories (Thu Dec 3). Run 47248982331 (social-post, success). Triggered run; log read after completion.
- Posted st1_ig story (media_id 18120445337521267; stories have no permalink)
- Posted st1_fb story (video_id 2125582561414384, post_id 1736085578220130)
- V52 guard: GUARD ok, nothing to hold. No "V52 HELD" items. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: step ran, log shows "pending: 9"; no explicit scheduled-count line found in log, not confirmed.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); job continued and concluded success.
- Queue check: only st1 was due and unposted; nothing overdue left. Queue holds on gs11-14, st11-14, gs21-23, st21-24 are V53 health-monitor holds (not V52), not forced.
- Next due: gs2 / st2 at 19:00-20:00Z Dec 4.

## 2026-12-06 19:12 UTC OK
- Slot: 11:05 PT Stories (Sun Dec 6). Run 47689297056 (social-post, success).
- Posted st6_ig story (media_id 18071810165620012; stories have no permalink)
- Posted st6_fb story (video_id 1899536737870367, post_id 1969990987499187)
- V52 guard: ran, no HELD items, no "V52 HELD" lines. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: "nothing to feed" (no new items due within 4 days).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); job continued and concluded success.
- Queue check: no past-due unposted items; nothing to catch up. Next due: gs6_ig/gs6_fb at 20:00Z (12:00 PT Dec 6).

## 2026-12-07 20:07 UTC OK
- Slot: 12:05 PT Reels. Run 47907341322 (social-post, success). Guard: "GUARD ok: nothing to hold" (no V52 holds).
- Due check: no past-due unposted items; "Anything due?" returned due=no, so Post step skipped. Nothing posted this run.
- TikTok backlog -> Buffer: "nothing to feed" (no items due within 4 days needed feeding).
- Queue check: no past-due unposted items, no holds. Next due: gs11_ig/gs11_fb and st11 at 01:00Z/02:00Z Dec 8; st11 Stories slot at 02:00Z.
- Non-fatal: download-artifact "shorts" and "promo" steps skipped (no posts to make).
- Note: social_get_file could not return this file in-session (51 KB, over output limit); appended via git commit to main instead of social_put_file.

## 2026-12-08 01:13 UTC OK
- Slot: 17:05 PT Reels (Mon Dec 7). Run 47959626396 (social-post, success). Trigger: social_trigger_workflow, no inputs.
- V52 guard: ran, no HELD lines. Duplicate guard: no DUPLICATE BLOCKED lines.
- Posted gs11_ig https://www.instagram.com/reel/DgqywMNRHZF/ (IG OK on first try)
- Posted gs11_fb https://www.facebook.com/reel/1181886110902720/ (FB publish complete)
- TikTok backlog -> Buffer: "nothing to feed" (no items due within 4 days needed scheduling).
- Queue check: no past-due unposted, unheld items after run. Next due: st11_ig/st11_fb 02:00Z (18:00 PT Stories), gs12_ig/gs12_fb 20:00Z.
- Non-fatal: none in post job; all steps success.
- Note: social_get_file returns this file over the output limit; appended via git commit to main (same method as the prior run).

## 2026-12-08 02:12 UTC OK
- Slot: 18:05 PT Stories (Mon Dec 7, due 02:00Z). Run 47968018441 (social-post, success). Trigger: social_trigger_workflow, no inputs.
- Posted st11_ig (IG story, media_id 18135665581775341, OK first try).
- Posted st11_fb (FB story, video_id 1621123189327182, post_id 2583955055423345, processing).
- V52 guard: ran, no HELD lines. Duplicate guard: no DUPLICATE BLOCKED lines. No V52 holds.
- TikTok backlog -> Buffer: "nothing to feed" (no items due within 4 days needed scheduling).
- Queue check: no past-due unposted items after run. Next due: gs12_ig/gs12_fb 20:00Z.
- Non-fatal: download-artifact steps logged "Artifact not found for name: shorts/promo" but steps concluded success; post step success.
- Log written by git append to origin/main (social_put_file not used: file exceeds tool size limit).

## 2026-12-08 19:16 UTC OK
- Slot: 11:05 PT Stories (Mon Dec 8, due 19:00Z). Run 48137994573 (social-post, success). Trigger: social_trigger_workflow, no inputs.
- Posted st12_ig (IG story, media_id 18378542008214791).
- Posted st12_fb (FB story, video_id 1858097495530280, post_id 1478295424282774, processing).
- V52 guard: ran, no HELD lines. Duplicate guard: no DUPLICATE BLOCKED lines. No V52 holds.
- TikTok backlog -> Buffer: "nothing to feed" (no items due within 4 days needed scheduling).
- Queue check: no past-due unposted items after run. Next due: gs12_ig/gs12_fb 20:00Z (12:05 PT Reels), st13 02:00Z.
- Non-fatal: download-artifact "shorts" and "promo" not found; steps concluded success; post step success.
- Log written by git append to origin/main (social_put_file not used: file exceeds tool size limit).

## 2026-12-09 01:20 UTC OK
- OK: social-post run 48201885479 finished success. Nothing failed, nothing missing, no ALERT.
- Posted on time (due 01:00Z): gs13 Grand Canyon P2 Reel. IG https://www.instagram.com/reel/DgtXqK_o-sG/ and FB https://www.facebook.com/reel/1855272588932569/ (Stories were not due this slot).
- Due-check after run: no past-due unposted item, so no only= retries. Next pending: st13 02:00Z, st14 19:00Z, gs14 20:00Z, then GC P3 items to 12-11.
- TikTok backlog: nothing new scheduled this run (items due within 4 days already have Buffer ids).
- V52 holds: none. Guard ran with no HELD lines and no hold fields in the queue. Duplicate guard: no DUPLICATE BLOCKED lines.
- Non-fatal: download-artifact "shorts" and "promo" not found (same as prior runs); the workflow steps still concluded success.
- Log written by git append to origin/main (social_put_file not used: file is about 54K characters).
- Run ids: 48201885479

## 2026-12-09 19:15 UTC OK
- Slot: 11:05 PT Stories (run dispatched by scheduled task). Run 48381760091 (social-post, success; all steps green).
- Posted st14_ig https://www.instagram.com/ (IG story media 18144349198548140)
- Posted st14_fb (FB story video 1561806922474104, status Processing)
- Past-due and unposted: none. Next pending: gs14_ig/gs14_fb due 2026-12-09 20:00Z (12:00 PT), not yet due.
- TikTok backlog -> Buffer step succeeded; no new TikTok lines in run log.
- V52 HELD: none. V47 DUPLICATE BLOCKED: none.
- No retries needed. Log written by git commit to main (social_put_file not used; file too large to round-trip).

## 2026-12-09 20:15 UTC OK
- Slot: 12:05 PT Reels (social-post.yml dispatch). Run 48393671010 (success; all steps green; V52 guard ran with no HELD lines; no DUPLICATE BLOCKED lines).
- Posted gs14_ig https://www.instagram.com/reel/DgvaAznhmeP/ (media 18006502844798406)
- Posted gs14_fb https://www.facebook.com/reel/1988770555434699/ (post 1145102054955453)
- TikTok backlog -> Buffer step succeeded; no new TikTok lines in the run log.
- V52 HELD: none.
- Due-check after run: no past-due unposted items, so no only= retries. Next pending: gs21 and st21 due 2026-12-10 01:00Z and 02:00Z.
- Non-fatal: none in this run's log.
- Log written by git commit to origin/main (social_put_file not used: file is about 56K characters).
- Run ids: 48393671010

## 2026-12-10 01:14 UTC OK
- Slot: 17:05 PT Reels (Wed Dec 9). Run 48445521123 (social-post, success).
- Posted gs21_ig https://www.instagram.com/reel/Dgv8iFjPiEC/ (IG ProcessingFailedError on attempt 1, recovered on retry); gs21_fb https://www.facebook.com/reel/1718289863244612/
- TikTok backlog -> Buffer: nothing to feed (no new items due within 4 days).
- V52 holds: none seen in this run's log. No DUPLICATE BLOCKED lines.
- Not posted: nothing overdue. Next due: st21 stories 02:00Z (18:05 PT slot), then gs22 20:00Z.
- Non-fatal: download-artifact "shorts" and "promo" not found (upstream artifacts missing); footage-branch fallback ran and the post step succeeded.
- Run ids: 48445521123

## 2026-12-10 19:28 UTC ALERT
- ALERT: first run 48624048793 (dispatched 19:05Z, due slot st22 19:00Z) concluded failure. Failing step "ffmpeg (needed by the V46 silent-audio guard)" exit 100: `E: Failed to fetch mirror+file:/etc/apt/apt-mirrors.txt/pool/main/libs/libsndfile/libsndfile1_1.2.2-4ubuntu0.26.04.1_amd64v3.deb 404 Not Found`. Post step skipped, so st22_ig and st22_fb were NOT posted in that run.
- Retry 1 (only=st22_ig), run 48625247549: success, ffmpeg installed. OK st22_ig media_id 18140074432678496 (Instagram story, no permalink).
- Retry 2 (only=st22_fb), run 48626477453: success. OK st22_fb video_id 1492770208943380, post_id 29731080203170870 (Facebook story).
- Overdue and unposted after the retries: none. Next due: gs22 ig/fb 20:00Z.
- V52 holds: none (no hold entries in the queue); V52 guard step succeeded on every run. Per-item HELD lines were not visible in the fetched log tails.
- TikTok backlog -> Buffer step succeeded on every run; no scheduled-item detail visible in the log tails.
- Open risk: the apt ffmpeg install has no retry, so a mirror 404 can skip the Post step again. Workflow fix needed (apt-get update, or retry), not changed by this run.
- Run ids: 48624048793 (failed), 48625247549 (ok), 48626477453 (ok).

## 2026-12-11 19:15 UTC OK
- Slot: 11:05 PT Stories (Fri Dec 11). Run 48854567759 (social-post, success; all steps green).
- Posted st24_ig story (media_id 18116867531238795; stories have no permalink)
- Posted st24_fb story (video_id 1891775911858782, post_id 1114248111617886)
- Overdue check after run: no other past-due item without done or hold. Retries: none needed.
- TikTok backlog -> Buffer step succeeded (count not in the log tail read).
- V52 HELD: none seen in the run log.
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch step succeeded.
- Next due: z7t1 stories 02:00Z (Sat Dec 12). Queue has pending z7 items only after this run.

## 2026-12-13 02:12 UTC OK
- Slot: 18:05 PT Stories (Sat Dec 12). Run 49054552975 (social-post, success).
- Posted z7t3_ig story (media_id 17970059444984432; stories have no permalink).
- Posted z7t3_fb story (video_id 1700345218285020, post_id 1784585145937783).
- Retry not needed. Nothing overdue or missing after the run (only z7t3 was due).
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days).
- V52 HELD: none (guard step succeeded, no HELD lines in the run log).
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch step succeeded.
- Next due: z7t4 ig/fb 2026-12-13T19:00Z (11:00 PT Stories).
- Log write: social_put_file would need the full 59 KB file echoed; the entry was committed to content/logs/posting-slots.md on origin/main by git instead.

## 2026-12-13 19:20 UTC OK
- Slot: 11:05 PT Stories (Sun Dec 13). Run 49150986716 (social-post, success; dispatched 19:05:52Z, triggered with no inputs).
- Posted z7t4_ig story (media_id 18222865219348845; stories have no permalink).
- Posted z7t4_fb story (video_id 1681660093362990, post_id 2030885304275002; FB reports video still processing).
- TikTok backlog -> Buffer: step succeeded; no TikTok scheduling lines in the run log.
- Queue check: 0 past-due items without done/hold after the run; no retries needed. V52 HELD: none. No DUPLICATE BLOCKED lines.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch step succeeded.
- Next due: z7s4 ig/fb 2026-12-13 20:00Z (12:00 PT Reels).
- Log write: social_put_file cannot take the ~60 KB file, so this entry was appended to content/logs/posting-slots.md on origin/main via git.
- Run ids used: 49150986716.

## 2026-12-14 01:14 UTC OK
- Slot: 17:05 PT Reels (Sun Dec 13). Run 49189349277 (social-post, success; V52 guard and V48 gate steps succeeded).
- Posted z7s5_ig https://www.instagram.com/reel/Dg6PsGLTP94/ (media 17879142987593366)
- Posted z7s5_fb https://www.facebook.com/reel/2308974056344056/ (video 2308974056344056, publish_status published)
- TikTok backlog -> Buffer: step succeeded; no TikTok scheduling lines confirmed in the run log.
- Queue check: 0 past-due items without done/hold after the run; no retries needed. V52 HELD: none (no hold fields in queue). No DUPLICATE BLOCKED lines seen.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch step succeeded.
- Next due: z7s6 ig/fb (pending, not yet due).
- Log write: social_put_file cannot take the ~60 KB file, so this entry was appended to content/logs/posting-slots.md on origin/main via git.
- Run ids used: 49189349277.

## 2026-12-14 02:15 UTC OK
- Slot: 18:05 PT Stories (Sun Dec 13). Run 49196045873 (social-post, success).
- Posted z7t5_ig story (media_id 18255970354313600; stories have no permalink)
- Posted z7t5_fb story (video_id 2288039532128184, post_id 1515244410481985)
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days).
- V52 HELD: none in this run (no HELD lines, no hold fields on pending items).
- Queue after run: 0 past-due items without done/hold; next due z7s6 ig/fb 20:00Z (12:00 PT Reels).
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch and post steps succeeded.
- Run ids used: 49196045873.

## 2026-12-14 19:16 UTC OK
- Slot: 11:05 PT Stories (Mon Dec 14). Run 49368291552 (social-post, success).
- Posted z7t6_ig story (media_id 17950072788370155; stories have no permalink)
- Posted z7t6_fb story (video_id 990170934177354, post_id 2215922006005362)
- TikTok backlog -> Buffer: step succeeded; no per-item TikTok line in the log.
- V52 HELD: none (no hold fields in queue, no HELD lines in run).
- Queue after run: 0 past-due items without done/hold; no retries needed. Next due: z7s6 ig/fb 20:00Z (12:00 PT Reels), z7t7 stories 02:00Z Dec 15.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch and post steps succeeded.
- Run ids used: 49368291552.

## 2026-12-14 20:16 UTC OK
- Slot: 12:05 PT Reels (Mon Dec 14). Run 49380528474 (social-post, success).
- Posted z7s6_ig reel https://www.instagram.com/reel/Dg8SPVQBPBj/ (media_id 17955318402056799)
- Posted z7s6_fb reel https://www.facebook.com/reel/2308873949675710/ (FB publish_status published)
- TikTok backlog -> Buffer: step succeeded; no per-item TikTok line in the log.
- V52 HELD: none (no hold fields in queue, no HELD lines in run).
- Queue after run: 0 past-due items without done/hold; no retries needed. Next due: z7s7 ig/fb 2026-12-15 01:00Z.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch and post steps succeeded.
- Logging: social_put_file cannot take the ~63 KB file, so this entry was appended to content/logs/posting-slots.md on origin/main via git.
- Run ids used: 49380528474.

## 2026-12-15 01:18 UTC OK
- Slot: 17:05 PT Reels (Mon Dec 14). Run 49435177652 (social-post, success).
- Posted z7s7_ig reel https://www.instagram.com/reel/Dg80yOPt5xT/ (media_id 18139186588743278)
- Posted z7s7_fb reel https://www.facebook.com/reel/1464243035917724/ (FB publish_status published)
- TikTok backlog -> Buffer: step succeeded; no per-item TikTok line in the log.
- V52 HELD: none (no HELD lines in run).
- Queue after run: 0 past-due items without done/hold; no retries needed. Next due: z7s8 ig/fb 2026-12-15 20:00Z.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch and post steps succeeded.
- Run took about 17 minutes wall clock (footage clone step was slow), not a failure.
- Run ids used: 49435177652.

## 2026-12-16 01:10 UTC OK
- Slot: 17:05 PT Reels (Tue Dec 15). Run 49689575984 (social-post, success).
- Posted z7s9_ig reel https://www.instagram.com/reel/Dg_YwWrtCnX/ (media_id 18115398116264812)
- Posted z7s9_fb reel https://www.facebook.com/reel/1478214323863469/ (FB publish_status published)
- TikTok backlog -> Buffer: step succeeded; no per-item TikTok line in the log.
- V52 HELD: none (no HELD lines in run log; V52 publish guard step succeeded).
- Queue after run: 0 past-due items without done/hold; no retries needed. Next due: z7t9 ig/fb 2026-12-16 02:00Z.
- Non-fatal: download-artifact "shorts"/"promo" not found (expired); footage-branch, ffmpeg and Post steps succeeded.
- Run ids used: 49689575984.

## 2026-12-16 19:15 UTC OK

- OK: social-post run 49880019208 completed success (dispatched 19:05Z, posts logged 19:14Z). Every post due at dispatch went out.
- Posted: z7t10_ig (Instagram Story, media 18114748094625464); z7t10_fb (Facebook Story, video 1025901977248469, FB reports still processing).
- TikTok backlog -> Buffer: nothing due within 4 days, nothing fed this run.
- V52 HELD: none this run (no HELD lines in the guard output).
- Duplicates blocked (V47): none.
- Not posted: none past due. Still queued, not yet due (not forced early): z7s10_ig/_fb (12:00 PT Reel), z8s1 onward.
- Run ids used: 49880019208 (only one run; the poll of the run log returned 404 while in progress, then succeeded).
- Log append: done (this entry).

## 2026-12-16 20:10 UTC OK

- OK: social-post run 49892548050 completed success (dispatched 20:05Z, posts logged 20:08Z). Every post due at dispatch went out.
- Posted: z7s10_ig (Instagram Reel, media 18117016946138431, https://www.instagram.com/reel/DhBbNOaQq7-/); z7s10_fb (Facebook Reel, https://www.facebook.com/reel/1495090236087386/, published).
- Queue check after the run: 0 due items without done or hold. No retries needed.
- TikTok backlog -> Buffer: nothing to feed this run (0 items due within 4 days were unscheduled).
- V52 HELD: none (guard output: GUARD ok, nothing to hold).
- Duplicates blocked (V47): none.
- Warnings, not failures: download-artifact could not find artifacts 'shorts' (run 40389484496) and 'promo' (run 40643777226); the Yellowstone footage step and post step still succeeded.
- Not posted: none past due. Next queued: z8s1_ig/_fb (17:00 PT Reel), not yet due, not forced.
- Run ids used: 49892548050 (only one run).
- Log append: done (this entry).

## 2026-12-17 01:11 UTC OK
- Slot: 17:05 PT Reels (Wed Dec 16). Run 49947477807 (social-post, success; ~5 min).
- Posted z8s1_ig https://www.instagram.com/reel/DhB9wiCAkBG/ and z8s1_fb https://www.facebook.com/reel/1707206300756694/ (01:00 UTC slot).
- Queue after run: no past-due item left undone or held, so no only= forcing was needed. Next due: z8s2 (12:00 PT Dec 17).
- TikTok backlog step succeeded; no TikTok items reported as scheduled in this run's log.
- V52 holds: none in this run. DUPLICATE BLOCKED: none.
- Note: the two download-artifact steps logged 'Artifact not found' (shorts, promo) but concluded success; posting was unaffected. Worth a look.
- FYI (other workflow): yt-link run 49946786527 concluded failure at 01:01 UTC.
- Logging: this entry written by the 17:05 PT routine.

## 2026-12-17 02:09 UTC OK
- Slot: 18:05 PT Stories (due 02:00 UTC). Run 49956310249 (social-post, success; ~4 min). Triggered by this routine.
- Posted z8t1_ig (IG story, media 17885251413546651) and z8t1_fb (FB story, video 3279358508931377, post 2562502620942495; FB reports 'Video is Processing').
- Queue after run: no past-due item left undone or held, so no only= forcing was needed. Next due: z8t2 (11:00 PT Dec 17, IG+FB stories), then z8s2 (12:00 PT Dec 17).
- TikTok backlog step succeeded: nothing to feed (0 items scheduled to Buffer).
- V52 holds: none (guard reported 'nothing to hold'). DUPLICATE BLOCKED: none.
- Note: the two download-artifact steps logged 'Artifact not found' (shorts, promo) but concluded success; posting was unaffected.

## 2026-12-17 19:16 UTC OK
- Run social-post 50134036205 (11:05 PT Stories slot): success. V52 guard: no HELD lines, no V52 holds. DUPLICATE BLOCKED: none.
- Posted: z8t2_ig media 18136618789764729 (IG story); z8t2_fb video 1743350610710240 (FB story, processing).
- Past-due queue items without done/hold: none, so no forced only= runs or retries.
- Still pending, future due: z8s2-z8s6, z8t3-z8t6, z9 slots (not due yet).
- TikTok backlog -> Buffer: 87 of 89 items scheduled; the 2 unscheduled are outside the 4-day window.
- Note: the Yellowstone shorts download steps logged 'Artifact not found' (shorts, promo) but concluded success; Post step ran fine.
- Separate workflow yellowstone-ys23-shorts run 50133219576 concluded failure at 19:02Z (not social-post; not investigated).
- Runs used: 50134036205

## 2026-12-17 20:30 UTC OK
- Slot: 12:05 PT Reels (due 20:05 UTC). Run 50145874369 (social-post, conclusion success, about 12 min). Dispatched by this routine.
- Posted z8s2_ig: https://www.instagram.com/reel/DhEA86cRT8r/ (media 18135172441694863). Posted z8s2_fb: https://www.facebook.com/reel/1066598823116007/ (FB reports publish_status published).
- Retries: none needed. Queue check after the run: no past-due item without done or hold.
- V52 guard: ran, no HELD lines, no V52 holds. DUPLICATE BLOCKED: none. Forced only= runs: none.
- TikTok backlog -> Buffer step: nothing to feed (0 items scheduled).
- All workflow steps concluded success. Nothing ALERT.
- Next due: z8t3 stories (IG+FB) at 02:00 UTC Dec 18 (18:05 PT); z8s3 Reels (IG+FB) at 01:00 UTC Dec 18 (17:05 PT).
- Log step: appended by this routine.
- Runs used: 50145874369.

## 2026-12-18 01:12 UTC OK
- Slot: 17:05 PT Reels (due 01:05 UTC Dec 18). Run 50198204542 (social-post, conclusion success).
- Posted z8s3_ig: https://www.instagram.com/reel/DhEifLHI2-q/ (media 18085292360735968). Posted z8s3_fb: https://www.facebook.com/reel/1030012560164069/ (FB publish_status published).
- Retries: none needed. Queue check after the run: no past-due item without done or hold. Next due: z8t3 stories (IG+FB) at 02:00 UTC Dec 18 (18:05 PT).
- V52 guard: ran, no HELD lines, no hold fields in queue. DUPLICATE BLOCKED: none. Forced only= runs: none.
- TikTok backlog -> Buffer: zion_p9_z9s4 scheduled in Buffer for 2026-12-22 (Buffer reported 58 pending).
- All workflow steps concluded success. Nothing ALERT.
- Note: the Yellowstone download-artifact steps logged 'Artifact not found' (shorts, promo) but concluded success; Post step ran fine.
- Runs used: 50198204542.

## 2026-12-18 02:12 UTC OK
- Slot: 18:05 PT Stories (due 02:00 UTC Dec 18). Run 50206601065 (social-post, conclusion success).
- Posted z8t3_ig (story, media 17960570601334778). Posted z8t3_fb (story, video 2781209282295828, post 995247876712388; FB reports video processing).
- Retries: none needed. Queue check after the run: 0 past-due items without done or hold.
- V52 guard: ran, no HELD lines, 0 hold fields in queue. DUPLICATE BLOCKED: none. Forced only= runs: none.
- TikTok backlog -> Buffer: nothing to feed (0 items scheduled).
- All workflow steps concluded success. Nothing ALERT.
- Note: Yellowstone download-artifact steps logged 'Artifact not found' (shorts, promo) but concluded success again; Post step ran fine.
- Next due: z8t4 stories (IG+FB) at 19:00 UTC Dec 18 (11:05 PT); z8s4 Reels (IG+FB) at 20:00 UTC Dec 18 (12:00 PT).
- Log step: appended by this routine.
- Runs used: 50206601065.

## 2026-12-18 19:15 UTC OK
- Slot: 11:05 PT Stories (Fri Dec 18). Run 50367576650 (social-post, success; ~9 min). Run 50368617171 is an unrelated pages build.
- Posted z8t4_ig (story) media 18418390315093435, OK.
- Posted z8t4_fb (story) video 1187369750680203, post 1415646223790779, status Processing.
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days).
- V52 guard: GUARD ok, nothing held. No V52 HELD entries. No DUPLICATE BLOCKED lines seen.
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch fallback step succeeded (same as earlier runs).
- No overdue un-posted items (queue checked; the only unposted items are future: z8s4 ig/fb due 2026-12-18 20:00Z, the 12:05 PT Reels slot). No catch-up runs needed.
- Run ids used: 50367576650 (social-post), 50365866519 (yt-followup, context only).

## 2026-12-18 20:23 UTC ALERT
ALERT social-post run 50378160780 (dispatched 20:05 UTC = 12:05 PT) still in_progress ~30 min later; run log returns 404 while running, no OK/HELD/DUPLICATE lines readable.
Queue unchanged (sha 64ad2b81), so no item was marked done by this run.
Due and NOT posted: z8s4_ig, z8s4_fb (12:00 PT slot). Not re-triggered to avoid a concurrent run racing the first one for the same items.
TikTok backlog: unknown (run did not finish). V52 holds: none readable from this run.
Other runs: comment-sweep 50380201144 success; comment-sweep 50377937154 failure (not this task).
Log step: this entry written; no action taken on V52 items.
Runs used: 50378160780 (social-post), 50380201144, 50377937154 (for reference).

## 2026-12-19 01:19 UTC OK
- Triggered social-post.yml (no inputs). Run 50422862600 finished success, all 14 steps success (V52 guard, V48 gate, TikTok backlog, post).
- Posted (17:00 PT Reels slot, zion_p8_z8s5.mp4): z8s5_ig https://www.instagram.com/reel/DhHH6XvtlSI/ and z8s5_fb https://www.facebook.com/reel/1169402775573536/ (FB status: video processing, post_id 1155080570624268).
- Retries: none needed. Past-due open items after run: 0.
- TikTok backlog: step ran; 0 new items scheduled to Buffer in this window.
- V52 holds: none. V52 HELD: none. No look-alike or photos-only item was forced.
- Non-fatal: artifact download warnings for shorts and promo (steps still succeeded; no post affected).
- Log step: this entry written.
- Runs used: 50422862600 (social-post). Reference only: 50421440508 comment-sweep success.

## 2026-12-19 02:12 UTC OK
- Slot: 18:05 PT Stories (Fri Dec 18). Run 50429430873 (social-post, success; ~6 min).
- Posted z8t5_ig (IG story, media 18102515039447796).
- Posted z8t5_fb (FB story, video 1723598052764385, post 1183095161251936; FB reports processing). Stories return no permalink.
- Guard: "GUARD ok: nothing to hold". No V52 HELD lines. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days not yet scheduled).
- No failures. Queue check: 252 pending items, 0 past due without done/hold; no retries needed.
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch fallback step succeeded.
- Next due: z8t6 stories 2026-12-19 19:00Z (11:05 PT), z8s6 reels 20:00Z (12:05 PT).

## 2026-12-19 19:12 UTC OK
- Slot: 11:05 PT Stories (Fri Dec 19). Run 50527573640 (social-post, success; ~5 min).
- V52 guard: "GUARD ok: nothing to hold". No HELD lines. No DUPLICATE BLOCKED lines.
- Posted z8t6_ig (IG story, media 18116378786353517).
- Posted z8t6_fb (FB story, video 1183673051268285; FB reports "Video is Processing", post 1475964417409881).
- TikTok backlog -> Buffer: "nothing to feed" (no items due within 4 days).
- Past-due check of content/social_queue.json: 0 undone, unheld items; no retries needed.
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch fallback step succeeded.
- Next due: z8s6 reels 2026-12-19 20:00Z (12:00 PT), z9s1 2026-12-20 01:00Z.
- Log write: content/logs/posting-slots.md updated (85 -> 86 entries, none pruned).

## 2026-12-19 20:15 UTC OK
- OK run 50533634229 (dispatched 20:05 UTC = 12:05 PT, Reels slot): conclusion success; all steps succeeded.
- Posted z8s6_ig: https://www.instagram.com/reel/DhJJ96MPl_7/ (media 17877156072641341).
- Posted z8s6_fb: https://www.facebook.com/reel/4712023592364695/ (FB status: published).
- Past-due check of content/social_queue.json (616 items): 0 undone and unheld items; no retries needed.
- V52 HELD: none in this run (no "HELD ... V52 guard" lines). DUPLICATE BLOCKED: none.
- TikTok backlog -> Buffer: nothing new to schedule (no unscheduled items due within 4 days). 16:00 PT zion_p8_z8s6 and 19:00 PT zion_p9_z9s1 already scheduled in Buffer.
- Non-fatal: download-artifact "shorts" and "promo" not found (##[error] lines); steps still concluded success and posting was unaffected.
- Next due: z9s1 reels 2026-12-20 01:00Z (17:00 PT Dec 19)... see queue; z9t1 stories 2026-12-20 02:00Z.
- Run ids used: 50533634229 (social-post), log write via social_put_file.
- Log write: content/logs/posting-slots.md 86 -> 87 entries (none pruned, under 150).

## 2026-12-20 01:13 UTC OK
- OK run 50563050104 (dispatched 01:06 UTC = 17:05 PT, Reels slot): conclusion success; all steps succeeded.
- Posted z9s1 (due 01:00 UTC = 17:00 PT): z9s1_ig https://www.instagram.com/reel/DhJsQwXq5lr/ ; z9s1_fb https://www.facebook.com/reel/1110874578642129/ (publish_status published).
- V52 guard: GUARD ok, nothing to hold. V52 HELD: none.
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days).
- Queue check after run: 0 items due and not done/held. Nothing still missing. No retries needed.
- Step-level ##[error] lines for missing artifacts shorts/promo appeared in the log; those steps still concluded success and did not block posting (noted only).
- Run ids: 50563050104 (social-post, dispatched via social_trigger_workflow, no inputs).

## 2026-12-20 02:15 UTC OK
- Slot: 18:05 PT Stories (Sat Dec 19 evening; dispatched 02:05 UTC Dec 20). Run 50568427907 (social-post, success; all posting steps succeeded).
- V52 guard: no HELD lines and no DUPLICATE BLOCKED lines in the run log I could read. V52 HELD: none.
- Posted z9t1 (due 02:00 UTC = 18:00 PT): z9t1_ig IG story media 18156846118574388; z9t1_fb FB story video 1871237634029137 (FB reports processing; stories return no permalink).
- TikTok backlog -> Buffer: no items due within 4 days left to schedule (91 backlog items already scheduled); nothing new to feed.
- Queue check after run (content/social_queue.json, 616 items): 0 past-due items without done or hold; no retries needed. Next due: z9s2 Reels 2026-12-20 20:00 UTC (12:05 PT Dec 20).
- Non-fatal: download-artifact "shorts" and "promo" not found (##[error] lines); those steps still concluded success and posting was unaffected.
- Run ids used: 50568427907 (social-post, social_trigger_workflow with no inputs).

## 2026-12-20 19:13 UTC OK
- Slot: 11:05 PT Stories (Sun Dec 20). Run 50667277168 (social-post, success).
- Posted z9t2_ig (Instagram Story, media id 18656746387057900) and z9t2_fb (Facebook Story, video id 1001042552754945; FB reports video processing).
- V52 guard: "GUARD ok: nothing to hold". No V52 HELD items.
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days).
- No overdue un-posted queue items; no retries needed. Next due: z9s2 Reels 2026-12-20 20:00Z (12:05 PT).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); run still succeeded. No DUPLICATE BLOCKED lines.
- Log entry written to content/logs/posting-slots.md.

## 2026-12-20 20:16 UTC OK
- Slot: 12:05 PT Reels (Sun Dec 20). Run 50673555920 (social-post, success; all steps success).
- Posted z9s2_ig (Instagram Reel, https://www.instagram.com/reel/DhLu0bXR5k9/) and z9s2_fb (Facebook Reel, video id 1500526538910421; FB reports video processing).
- V52 guard: no HELD items this run. Past-due pending items: none. No retries needed.
- TikTok backlog -> Buffer step succeeded; the log shows no item scheduled this run.
- Warning (non-fatal): artifact download 'shorts' and 'promo' not found; steps still succeeded.

## 2026-12-21 01:12 UTC OK
- Run 50705181251 (social-post, 17:05 PT Reels slot): conclusion success. V52 guard: nothing to hold. V48 gate ok.
- Posted: z9s3_ig https://www.instagram.com/reel/DhMQ8qVFXRI/ ; z9s3_fb https://www.facebook.com/reel/1169511255435190/ (both OK in log).
- TikTok backlog -> Buffer step succeeded; no TikTok line in the filtered log.
- Past-due unposted items: none. Next queued: z9t3_ig (story) at 2026-12-21 02:00 UTC.
- V52 HELD: none.
- Still not posted: none due. Artifact-download warnings (shorts, promo) are non-fatal, as in earlier runs.
- Run ids used: 50705181251.

## 2026-12-21 02:12 UTC OK
- Slot: 18:05 PT Stories (Sun Dec 20). Run 50711821863 (social-post, success; ~5 min).
- Posted z9t3_ig (Instagram story, media id 18148203067721726) and z9t3_fb (Facebook story, post id 4863873863899284). Permalinks not returned by the run log.
- V52 guard: no HELD lines in the run log; nothing held. V47: no DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer step succeeded; the log shows no per-item count.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback succeeded.
- Overdue check: 236 queue items still open, none past due; no catch-up runs needed. Next due: z9t4 story 2026-12-21 19:00Z, z9s4 reel 20:00Z.
- Run ids used: 50711821863.

## 2026-12-21 19:16 UTC OK
- Slot: 11:05 PT Stories (Sun Dec 21). Run 50876484259 (social-post, success; about 14 min).
- Posted z9t4_ig (IG story, media 18047073269849264) and z9t4_fb (FB story, video 1858647695341559, post 4520649834733549).
- V52 guard: "GUARD ok: nothing to hold". V52 HELD: none.
- TikTok backlog -> Buffer: nothing to feed (no items due within 4 days). No DUPLICATE BLOCKED lines.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Overdue check: 382 past-due queue items all have a done record; 0 un-posted, 0 held. Next due: z9s4 reels 2026-12-21 20:00Z (12:05 PT run).
- Log write: OK.

## 2026-12-21 20:18 UTC OK
- Slot: 12:05 PT Reels (Mon Dec 21). Run 50887687747 (social-post, success; started 20:06Z, ~8 min).
- Posted z9s4_ig https://www.instagram.com/reel/DhOTxdxiwj2/ and z9s4_fb https://www.facebook.com/reel/1025342516802794/ (due 20:00Z).
- TikTok backlog -> Buffer: nothing new this run (backlog already scheduled through 2026-12-25; next TikTok due 2026-12-22 00:00Z).
- V52 holds: none (publish guard step succeeded, no HELD lines). V47 duplicate blocks: none.
- Queue check: 0 overdue un-posted items after run; no retries needed. Next due: z9s5 reels/FB 2026-12-22 01:00Z, story z9t5 2026-12-22 02:00Z.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Log write: content/logs/posting-slots.md updated via social_put_file.

## 2026-12-22 01:12 UTC OK
- Slot: 17:05 PT Reels (Mon Dec 21). Run 50941306134 (social-post, success; ~7 min).
- Posted z9s5_ig https://www.instagram.com/reel/DhO1rfMJWzP/
- Posted z9s5_fb https://www.facebook.com/reel/1697627245362429/
- TikTok backlog -> Buffer: yo_p1_yos6.mp4 scheduled for 2026-12-26T00:00Z (Buffer 6b29cd0cb3b57be55d0a22c4).
- V52 guard: GUARD ok, nothing held (no V52 HELD). No DUPLICATE BLOCKED lines.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch step succeeded.
- No overdue un-posted items in queue (230 undone, none due). Next due: z9t5 ig/fb 2026-12-22 02:00Z.

## 2026-12-22 02:40 UTC OK
- Run 18:05 PT slot (Stories). social-post run 50950661123: success, all steps green. Dispatched by scheduled task trig_01P4XyQLKcbLQf8uFgapxPvB.
- Posted z9t5_ig (Instagram story) media_id 18382661848244213 at 02:15:54Z.
- Posted z9t5_fb (Facebook story) video_id 1866394054506806, post_id 1558080449568404 (Facebook reports video processing).
- Overdue items before run: z9t5_ig and z9t5_fb (both due 2026-12-22 02:00Z). Both now marked done. Re-check after run: 0 overdue, 0 undone-and-due.
- TikTok backlog -> Buffer: nothing to feed (no unscheduled items due within 4 days).
- V52 guard: no HELD lines, no holds in queue. No DUPLICATE BLOCKED lines.
- Not this task: yt-link run 50948356339 concluded failure at 01:50Z; not touched.
- Run ids used: 50950661123 (social-post, dispatched), 50948356339 (context only).

## 2026-12-22 19:12 UTC OK
- OK. Run 11:05 PT slot (Stories). social-post run 51144410150: success, all steps green. Dispatched by scheduled task trig_01P4XyQLKcbLQf8uFgapxPvB.
- Posted z9t6_ig (Instagram story) media_id 18066037646534914 at 19:10:41Z.
- Posted z9t6_fb (Facebook story) video_id 2482475555616517, post_id 1196122072835093 (Facebook reports video processing).
- Overdue before run: none. After run: 0 items past due and undone (226 pending, all future; next yos1 ig/fb 2026-12-23 01:00Z = 17:00 PT).
- TikTok backlog -> Buffer: nothing to feed (no unscheduled items due within 4 days).
- V52 guard: no HELD lines, no holds hit this run. No DUPLICATE BLOCKED lines.
- Download-artifact steps logged "Artifact not found" for shorts and promo (step conclusions still success; posts unaffected).
- Run ids used: 51144410150 (social-post, dispatched).

## 2026-12-22 20:09 UTC OK
- Run 51157117793 (social-post, dispatched 20:05Z) completed: success. Post step skipped: nothing due.
- Overdue before/after run: none. 226 pending items, all in the future; earliest yos1 ig/fb 2026-12-23 01:00Z (17:00 PT). Nothing forced.
- Quality gates: V52 publish guard "GUARD ok: nothing to hold"; V48 adjacent gate "PASS: 226 pending items, 0 problems". No HELD lines, no holds in queue, no DUPLICATE BLOCKED.
- TikTok backlog -> Buffer: nothing to feed (no unscheduled items due within 4 days).
- No ALERT. Log step: this entry written to content/logs/posting-slots.md.
- Run ids used: 51157117793 (social-post).

## 2026-12-23 01:20 UTC OK
- Slot: 17:05 PT Reels (Tue Dec 22). Run 51214875437 (social-post, success; dispatched 01:05:43Z, finished ~01:17Z). Post step success.
- Posted yos1_ig https://www.instagram.com/reel/DhRbSmNAeYv/
- Posted yos1_fb https://www.facebook.com/reel/1644921886845024/
- Queue check: 224 open items, none past-due without done/hold; no retries needed. Next due: yot1_ig/yot1_fb 2026-12-23 02:00Z (18:00 PT).
- V52 holds this run: none. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer step succeeded (per-item count not visible in the log tail).
- Non-fatal: download-artifact "shorts" and "promo" not found; the footage-branch fallback step succeeded.
- Historical errored items (done with errors, not due, not retried): sh3_fb, sh2_ig, promo_ig, y1_ig, y2_ig (Oct 2026), z7t9_ig (Dec 16, Media ID not available).
- Logged via Alphadog_Bridge social_* tools.

## 2026-12-23 02:18 UTC OK
- Slot: 18:05 PT Stories (Mon Dec 22). Run 51224646434 (social-post, success, ~10 min).
- Posted yot1_ig (IG story, media 18106309100069163) and yot1_fb (FB story, video 1134779656217992, post 962434150169456). No IG permalink returned for stories.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- V52 guard ran: no HELD lines, no DUPLICATE BLOCKED lines, no V52 holds.
- Queue check: 616 items, none past-due without done/hold; no retries or forced posts needed.
- Non-fatal warning: download-artifact "shorts" and "promo" not found (step still concluded success); footage-branch fallback ran.
- Next due: yot2_ig at 2026-12-23T19:00:00Z.

## 2026-12-23 19:15 UTC OK
- Slot: 11:05 PT Stories (Wed Dec 23). Run 51414486231 (social-post, success, ~9 min).
- Posted yot2_ig (IG story, media 17959165803351045) and yot2_fb (FB story, video 1697084838530934, post 1474578268215387). No IG permalink returned for stories.
- TikTok backlog -> Buffer: step concluded success, but its item lines were not in the log I could read, so the count is not confirmed.
- V52 guard ran (success): no HELD lines and no DUPLICATE BLOCKED lines visible in the log; no V52 holds.
- Queue check: 616 items, none past-due without done/hold; no retries or forced posts needed.
- Non-fatal warning: download-artifact "shorts" and "promo" not found (step still concluded success); footage-branch fallback ran.
- Next due: yos2_ig and yos2_fb at 2026-12-23T20:00:00Z; yot3_ig at 2026-12-24T02:00:00Z.

## 2026-12-23 20:17 UTC OK
- Slots: 12:05 PT Reels (run 51426470004, social-post, success, created 20:05:48Z).
- Posted yos2_ig https://www.instagram.com/reel/DhTdXH6BecG/
- Posted yos2_fb https://www.facebook.com/reel/1984939305804693/
- Queue check (20:13Z): only overdue item was yos2_ig/yos2_fb (now done). No other past-due items without done/hold; no retries needed.
- V52 guard: no HELD lines, no holds in queue. V47 DUPLICATE BLOCKED: none.
- TikTok backlog -> Buffer: nothing to feed (no unscheduled items due within 4 days).
- Non-fatal: download-artifact shorts and promo not found (expired); footage-branch fallback succeeded.
- Next due: yos3_ig/yos3_fb (pending in queue).

## 2026-12-24 01:13 UTC OK
- Run social-post.yml (dispatch 01:05 UTC = 17:05 PT Reels slot): success, run 51479163419.
- Posted: yos3_ig https://www.instagram.com/reel/DhT_k5WvB-f/ and yos3_fb https://www.facebook.com/reel/1866230791356358/ (both OK, published 01:12 UTC).
- Due items still unposted after the run: none (no retry needed).
- Upcoming pending: yot3_ig/fb (Stories, 02:00 UTC = 18:00 PT) and yos4 (20:00 UTC) are not yet due; left for the 18:05 PT run.
- TikTok backlog -> Buffer: nothing to feed (0 items due within 4 days).
- V52 holds: none (guard: nothing to hold).
- Notes: download-artifact steps logged "Artifact not found" for shorts and promo; the step still concluded success and no post was affected.
- Run ids used: 51479163419 (social-post). Queue read at 01:13 UTC, 616 items.

## 2026-12-24 02:12 UTC OK
- Run social-post.yml (dispatch 02:05 UTC = 18:05 PT Stories slot): success, run 51488298749. V52 guard: nothing to hold.
- Posted: yot3_ig (Story, media 18118759253463445) and yot3_fb (Story, post 1928149181842350), both OK, 02:09-02:10 UTC.
- Due items still unposted after the run: none (scan of 616 queue items: no past-due item without done or hold; no retry needed).
- TikTok backlog -> Buffer: nothing to feed (0 items due within 4 days).
- V52 holds: none.
- Upcoming pending: yot4 (19:00 UTC) and yos4 (20:00 UTC) on 2026-12-24 not yet due; left for the next runs.
- Notes: download-artifact steps logged "Artifact not found" for shorts and promo; steps still concluded success and no post was affected.
- Run ids used: 51488298749 (social-post). Queue read at 02:12 UTC.

## 2026-12-24 19:14 UTC OK
- Slot: 11:05 PT Stories (Thu Dec 24). Run 51649782488 (social-post, success; dispatched 19:07Z, no inputs).
- Posted yot4_ig story (media_id 18086179916717495) and yot4_fb story (video_id 3310657315771585, post_id 1226901486430776). Both were due 19:00Z.
- Past-due check on the queue: no other unposted due items, so no only= re-runs were needed. Nothing still missing.
- TikTok backlog: nothing to feed (no items due within 4 days that were not yet scheduled).
- V52 holds: none. No HELD lines in the run and no hold in the queue.
- Anomaly, not blocking: the Yellowstone download-artifact steps logged 'Artifact not found' for shorts and promo; the steps still concluded success and Post succeeded.
- Run ids used: 51649782488 (social-post).

## 2026-12-24 20:13 UTC OK
- Slot: 12:05 PT Reels (social-post run 51658385404, success; dispatched 20:05:55Z, no inputs).
- Posted yos4_ig reel (media_id 18097777250206689, https://www.instagram.com/reel/DhWByXIviuZ/) and yos4_fb (video_id 1725617159180210, https://www.facebook.com/reel/1725617159180210/).
- Past-due unposted items: none. Remaining undone queue items (210) are all future-dated; next is yos5 at 2026-12-25 01:00Z.
- TikTok backlog: nothing to feed (no items due within 4 days that were not yet scheduled).
- V52 holds: none (no HELD lines in the run, no hold in the queue).
- Anomaly, not blocking: Yellowstone download-artifact steps logged 'Artifact not found' for shorts and promo; those steps and Post still concluded success.
- Run ids used: 51658385404 (social-post).

## 2026-12-25 01:17 UTC OK
- Slot: 17:05 PT Reels (Thu Dec 24). Run 51698956418 (social-post, success; dispatched 01:05:56Z, no inputs).
- Posted yos5_ig Reel: https://www.instagram.com/reel/DhWkflJsa5f/ (media_id 17960189469389307).
- Posted yos5_fb Reel: https://www.facebook.com/reel/2583223492164038/ (video_id 2583223492164038, published).
- Queue check: 0 past-due items without done/hold; next due yot5_ig story 2026-12-25 02:00Z, yos6 2026-12-25 20:00Z.
- TikTok backlog: no items due within 4 days that were unscheduled; none added this run. Next scheduled: 2026-12-25 03:00Z.
- V52 holds: none (no HELD lines in the run, no hold in the queue).
- Anomaly, not blocking: Yellowstone download-artifact steps logged 'Artifact not found' for shorts and promo; those steps and Post still concluded success.
- Unrelated: yt-link run 51688551444 failed 2026-12-24 23:45Z (not part of this task).
- Run ids used: 51698956418 (social-post).

## 2026-12-25 02:12 UTC OK
- Slot: 18:05 PT Stories (Thu Dec 24). Run 51706631669 (social-post, success; dispatched 02:05:49Z, no inputs).
- Posted yot5_ig story (media_id 18295023232288229; stories have no permalink)
- Posted yot5_fb story (video_id 2928475584213549, post_id 975088248874904; FB reports the video as processing)
- V52 guard: "GUARD ok: nothing to hold". No HELD lines. No DUPLICATE BLOCKED lines; no errors.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Queue check: no past-due items without done or hold. No retries needed. Next due: yot6 stories 2026-12-25 19:00Z (11:00 PT), then yos6 reels 2026-12-25 20:00Z (12:05 PT).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 51706631669.

## 2026-12-25 19:14 UTC OK
- Slot: 11:05 PT Stories (Thu Dec 25). Run 51833779511 (social-post, success; dispatched 19:05:42Z, no inputs).
- Posted yot6_ig story (media_id 18129351097929032; stories have no permalink)
- Posted yot6_fb story (video_id 2409295549917173; FB reports the video as processing)
- V52 guard: no HELD lines; V52 HELD: none. No DUPLICATE BLOCKED lines; no errors.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Queue check: 0 past-due items without done or hold (616 items). No retries needed. Next due: yos6 reels 2026-12-25 20:00Z (12:05 PT).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 51833779511.

## 2026-12-25 20:13 UTC OK
- Slot: 12:05 PT Reels (Thu Dec 25). Run 51840912019 (social-post, success; dispatched 20:05:52Z, no inputs).
- Posted yos6_ig https://www.instagram.com/reel/DhYmnRzu1mO/ (IG media_id 18101013425691472) and yos6_fb https://www.facebook.com/reel/1908636220153915/
- V52 guard ran: no holds in the queue; no HELD or DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: step succeeded, nothing new to feed (146 items, 102 already scheduled, none unscheduled and due within 4 days).
- Queue check: no past-due items without done or hold remain. No retries needed. Next due: yos7 reels 2026-12-26 01:00Z (17:05 PT), then yot7 2026-12-26 02:00Z.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 51840912019.

## 2026-12-26 01:12 UTC OK
- Slot: 17:05 PT Reels (Thu Dec 25). Run 51875086569 (social-post, success; dispatched 01:05:54Z, no inputs).
- Posted yos7_ig https://www.instagram.com/reel/DhZI4q9iVdP/ (IG media_id 17970609860984117) and yos7_fb https://www.facebook.com/reel/2225253134735846/
- V52 guard ran: no HELD lines, no V52 holds; no DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: step succeeded; no new items reported in the log.
- Queue check: no past-due items without done or hold remain. No retries needed.
- Note: two download-artifact steps logged 'Artifact not found' (shorts, promo) but finished as success; no post affected.
- Next due: yot7_ig and yot7_fb at 2026-12-26 02:00Z (18:00 PT).
- Run ids used: 51875086569

## 2026-12-26 02:12 UTC OK
- Slot: 18:05 PT Stories (Fri Dec 25). Run 51881564100 (social-post, success; dispatched 02:05:41Z, triggered with no inputs).
- Posted yot7_ig story (IG media_id 18023849846967105; stories have no permalink) and yot7_fb story (video_id 1939740523873034, post_id 1814212617380774; FB reported video still processing).
- TikTok backlog -> Buffer: step succeeded; no scheduled items captured in the log.
- Queue check: no past-due items without done/hold (earliest undone is 2026-12-26 19:00Z). No retries needed.
- No DUPLICATE BLOCKED or HELD lines in the log; no V52 holds in the queue.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 51881564100.

## 2026-12-26 19:20 UTC OK
- Slot: 11:05 PT Stories (Fri Dec 26). Run 51994411651 (social-post, success; dispatched 19:05:46Z, no inputs).
- Posted yot8_ig story (IG media_id 18000544203070033) and yot8_fb story (FB video_id 1187728284248843, post_id 1496313406009259; FB reported video still processing). Both were the only due items (19:00Z) without done/hold.
- V52 guard: ran first, no HELD lines; no V52 holds reported. V48 gate passed. No DUPLICATE BLOCKED lines. No retries needed.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 51994411651.

## 2026-12-26 20:20 UTC OK
- Slot: 12:05 PT Reels (Sat Dec 26). Run 52001534313 (social-post, success; dispatched 20:05:46Z, triggered with no inputs).
- Posted yos8_ig https://www.instagram.com/reel/DhbMItFxKPv/ (IG media_id 18124221616772196) and yos8_fb https://www.facebook.com/reel/978089315389096/ (FB post_id 1163507453114913). No retries needed.
- Queue check: yos8 ig/fb were the only past-due items without done/hold; no past-due pending items remain. Next due: yos9 reels 2026-12-27 01:00Z (17:00 PT).
- V52 guard: ran first, no HELD lines; no V52 holds.
- TikTok backlog -> Buffer: step succeeded; no new items reported in the log.
- No DUPLICATE BLOCKED lines; no errors. Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch fallback step succeeded.
- Run ids used: 52001534313.

## 2026-12-27 01:16 UTC OK
- Run 52035677212 (social-post, conclusion success, 01:05-01:12 UTC). Reels slot 17:05 PT posted: yos9 IG https://www.instagram.com/reel/Dhbt6qIATME/ and yos9 FB https://www.facebook.com/reel/1205492671994775/
- Retries: none needed. No past-due open queue items (every item with at <= now has done).
- TikTok backlog: nothing new to schedule this run (no unscheduled item due within 4 days). 8 already in Buffer, due Dec 27-30: gc_p4_gs32 to gs38, gc_p2_gs15.
- V52 holds: none. No DUPLICATE BLOCKED lines.
- Not posted: none.
- Non-fatal: download-artifact steps logged 'Artifact not found' for shorts and promo; the steps still concluded success.
- Log write-back: queue log committed by the run (social: post log).

## 2026-12-27 02:18 UTC OK
- Run 52042028878 (social-post, conclusion success, 02:05-02:13 UTC). Stories slot 18:05 PT posted: yot9 IG story (media_id 17939980674147233) and yot9 FB story (post_id 1740210321067278).
- Retries: none needed. Re-checked queue after run: no past-due open items (every item with at <= now has done); no holds.
- TikTok backlog: step ran OK and fed items due within 4 days to Buffer. Backlog now 105 of 146 scheduled; none unscheduled within 4 days.
- V52 holds: none. No DUPLICATE BLOCKED lines.
- Not posted: none.
- Non-fatal: download-artifact steps logged 'Artifact not found' for shorts and promo; the steps still concluded success.
- Log write-back: queue log committed by the run (social: post log).
- Log note: run log fetch was unavailable while the run was in progress; the final log was read after completion.

## 2026-12-27 19:14 UTC OK
- Slot: 11:05 PT Stories (Fri Dec 27). Run 52157054401 (social-post, success; dispatched 19:05:56Z, triggered with no inputs).
- Posted yot10_ig story (media_id 18037264010860695) and yot10_fb story (video_id 2666737260436156, post_id 1731041085474149; FB reported video still processing). Stories have no permalink.
- V52 guard: "GUARD ok: nothing to hold". No HELD lines.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Queue check after run: 0 past-due items without done/hold; no retries needed. Next due: yos10 ig/fb 2026-12-27 20:00Z (12:05 PT).
- No DUPLICATE BLOCKED lines; no errors. Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 52157054401.
- Log write: this entry saved to content/logs/posting-slots.md.

## 2026-12-27 20:21 UTC OK
- Slot: 12:05 PT Reels (Sun Dec 27). Run 52164249278 (social-post, success; dispatched 20:05:53Z, triggered with no inputs).
- Posted yos10_ig https://www.instagram.com/reel/DhdwyAGK5pH/ (IG media_id 18124796065785964) and yos10_fb https://www.facebook.com/reel/1238408448886090/ (FB post_id 1164520169680308). No retries needed.
- No V52 HELD lines, no DUPLICATE BLOCKED lines, no holds in the queue.
- TikTok backlog -> Buffer: "nothing to feed" (no unscheduled items due within 4 days).
- Queue check: 0 past-due items without done/hold after the run. Next due: yos11_ig and yos11_fb 2026-12-28 01:00Z (17:05 PT).
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback step succeeded.
- Run ids used: 52164249278.

## 2026-12-28 01:15 UTC OK
- Slot: 17:05 PT Reels (Sun Dec 27). Run 52199676604 (social-post, success; dispatched 01:05:51Z, no inputs). Posted yos11_ig https://www.instagram.com/reel/DheSh45B8za/ (IG media_id 17909046384610494) and yos11_fb https://www.facebook.com/reel/1528125416073960/ (FB post_id 1164691939663131). No retries needed.
- Queue check: 0 past-due items without done/hold. Next queued 2026-12-28T02:00Z.
- TikTok backlog -> Buffer: step succeeded. Buffer scheduled gc_p2_gs17.mp4 for 2026-12-31T22:00Z (Buffer 6b31b62131208f43e1c7e66f); 39 pending remain in backlog.
- V52 guard: GUARD ok, nothing to hold. No V52 HELD items. No DUPLICATE BLOCKED lines.
- Non-fatal: download-artifact "shorts" and "promo" not found; footage-branch fallback step succeeded (same as prior runs).
- Run ids used: 52199676604.

## 2026-12-28 02:45 UTC ALERT
- ALERT: run 52206943449 (social-post, dispatched 02:06:07Z, no inputs) is still in_progress after ~40 min; its log returns 404, so no OK/DUPLICATE/HELD lines could be read. Not a failure conclusion, but stuck.
- Queue check (content/social_queue.json, 616 items): 2 past-due items without done/hold: yot11_ig and yot11_fb (instagram_story / facebook_story, yo_p2_yot11.mp4, due 2026-12-28T02:00Z = 18:00 PT, Stories slot). Neither is confirmed posted. No V52 hold applied to either.
- Retry: triggered only=yot11_ig and only=yot11_fb at ~02:32Z. Runs 52210213317 and 52210218882 were cancelled (concurrency); run 52210696970 is pending behind the stuck run. Nothing verified yet.
- Posted permalinks: none confirmed. TikTok backlog: not reported (no log readable).
- Needs owner attention: cancel stuck run 52206943449 so the queued run can start, then confirm yot11_ig / yot11_fb.
- Run ids used: 52206943449, 52210213317, 52210218882, 52210696970.
- Note: 12:05/17:05 PT Reels and 11:05 PT Stories slots not checked here; this run's dispatch was the 18:05 PT Stories slot.

## 2026-12-28 19:13 UTC OK
- Run 52364978908 (social-post, dispatched 19:06Z): completed, conclusion success. Guard: nothing to hold. No V52 holds. No DUPLICATE BLOCKED lines.
- Posted: yot12_ig (Story, media 18137359955503255), yot12_fb (Story, video 2100705510646911, post 2266067490640785).
- Nothing overdue after the run; no retries or forced posts needed. Still pending in queue: yos12 Reels due 20:00Z (12:00 PT, next 12:05 PT run).
- TikTok backlog: nothing to feed (no items due within 4 days unscheduled).
- Note: download-artifact steps logged 'Artifact not found' for shorts and promo; steps still concluded success and posting was unaffected.
- Run ids: 52364978908

## 2026-12-28 20:17 UTC OK
- Slot: 12:05 PT Reels (Mon Dec 28). Run 52375256270 (social-post, success; created 20:05:55Z, triggered with no inputs).
- Posted yos12_ig https://www.instagram.com/reel/DhgVoTKMQCr/ (IG media_id 18098220131202597) and yos12_fb https://www.facebook.com/reel/2163977337590627/ (FB video_id 2163977337590627). No retries needed.
- Queue check: yos12 ig/fb were the only past-due items without done/hold (both due 20:00Z). Both now done.
- V52 holds: none in this run's log. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: step succeeded; no scheduled-item lines were found in the grep I ran, so not verified.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback succeeded (same as prior runs).
- Run ids used: 52375256270.

## 2026-12-29 01:12 UTC OK
- Slot: 17:05 PT Reels (Sun Dec 28). Run 52422304487 (social-post, success; dispatched 01:05:59Z, triggered with no inputs).
- Posted yos13_ig https://www.instagram.com/reel/Dhg3T5-KR59/ (IG media_id 18138637144689057) and yos13_fb https://www.facebook.com/reel/1744583843889606/ (FB video_id 1744583843889606). No retries needed.
- Queue check: yos13 ig/fb were the only past-due items without done/hold. After the run, 0 past-due items remain without done/hold.
- V52 holds: none in this run's log. No DUPLICATE BLOCKED lines.
- TikTok backlog -> Buffer: 1 item scheduled, gc_p3_gs25 (due 2027-01-01T22:00Z, Buffer 6b3307a26e771785420328a8); 37 still pending in the backlog.
- Non-fatal: download-artifact "shorts" and "promo" not found (expired); footage-branch fallback succeeded (same as prior runs).
- Next due: stories 18:05 PT (2026-12-29 02:05Z) run.
- Run ids used: 52422304487.

## ## 2026-12-29 02:10 UTC OK
Run 52430366249 (social-post, dispatched 02:05Z = 18:05 PT Stories). Conclusion: success; V52 guard, V48 gate, TikTok backlog, Post all green.
Posted (Stories): yot13_ig media 18120294815466090; yot13_fb video 2269078263992198 (post 1069820269510718, Page video processing).
Due and not posted after run: none. Retries: none needed.
V52 holds: none (guard log: nothing to hold). No DUPLICATE BLOCKED lines.
TikTok backlog -> Buffer: nothing to feed (0 items scheduled this run).
Not posted: none due. Next pending: yot14_ig/fb 2026-12-29 19:00Z, yos14 20:00Z.
Logging: this entry written OK.
## 2026-12-29 19:36 UTC ALERT
ALERT: social-post run 52592611961 (19:05Z) FAILED at step "ffmpeg (needed by the V46 silent-audio guard)": apt-get install timed out after 6 min; Post step skipped, nothing posted in that run.
Retry run 52595020193 (only=yot14_ig): OK yot14_ig, Instagram story, media_id 18115498798933638 (permalink not returned by the log).
Retry run 52595028580 (only=yot14_fb): OK yot14_fb, Facebook story, video_id 1132674369820288 (status Processing; post_id 1914269370250623).
Live queue checked after retries: yot14_ig and yot14_fb both marked done.
TikTok backlog: nothing new to feed into Buffer (no unscheduled items due within 4 days).
V52 HELD: none.
Still not posted: none due. Next due: yos14 ig/fb at 20:00Z.
Non-fatal: download-artifact "shorts"/"promo" not found in both runs (the Post step still ran).
Runs used: 52592611961 (failed), 52595020193, 52595028580.

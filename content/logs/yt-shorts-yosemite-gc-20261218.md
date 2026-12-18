# YouTube Shorts: Yosemite (P1, P2, P3, film) + Grand Canyon P4, 2026-12-17/18

## Uploaded: 36 of 43 candidate Shorts (private + publishAt), 0 failures, no quota error
- Workflow yt-yg-shorts.yml (new): reads content/yt-yg/yg_plan.json, copies media + metas from footage branch yellowstone-shorts/{yosemite1..4,grandcanyon4}, scripts/yt_yg_prep.py writes meta_yt_NN.json (publish_at from plan, queue_comment.after = publish_at + 6 min, Yosemite P1 tags fixed: removed copy-paste Colorado River / John Wesley Powell, added El Capitan / Half Dome), scripts/yt_upload.py uploads. Runs 50211838874 (items 1-3) and 50212054600 (4-36). Original footage metas untouched.
- Every Short links its matching full film in the description (P1 7DlePjGTv80, P2 p2HPcGsLNyQ, P3 2dYBfdbyqs4, film 26DDUPfj3Nk; GC P1 scoizFsVLp8, P2 tVb-NHcaKPk, P3 rM0Lx2rsEOA) and has a queued first comment (content/pending, posted by yt-followup once public). Titles unchanged (existing style, "#Shorts").
- Slots: only the 01:00Z / 20:00Z sequence (max 2 per UTC day and max 2 per Pacific day), skipping every slot already used by a scheduled Short or film (read-only list via new yt-sched-list.yml), each after its film is public (Yosemite P1 >= 12-20 16:00Z, P2 >= 12-24 20:00Z, P3 >= 12-27 16:00Z, film >= 12-31 20:00Z). Existing publish times not changed. Used slots: 2026-12-22 20:00Z .. 2027-01-02 20:00Z, then 2027-01-10 01:00Z .. 2027-01-17 01:00Z (Jan 3-9 are taken by Yellowstone P2/P3). Last slot 2027-01-17 01:00Z.
- All 36 durations 17-30 s (<= 30 s).
- Video ids in plan order (content/yt-yg/yg_plan.json): NVHJqi6RVBs Oe72LIFPYzw esJnwRpzuyU iPPOUz_F0Z4 xwF1wVxkbgU vsSCVLqGQqk EJsq_IiKRHQ ZLWSZUtM000 fYszCA0tMHY HHet_NXmSd4 9CFSvOCrLis CAjEj4T0HyY mTM4e--Eaxo Oh-Z9w6TqxU 4va5X3d9Cis m9xCpiOMfJk 30uDPhsxaXk i_IsbLBOjQg cVRqtP4a-DU a_s0IKL9Hfo 0ilfoO3-mQk pTEaXZyo1rI BC5r_vgWna0 hIi38Av3ZKY ppfhtI-IlgA DIo_t0WbNJU wG8FUruTm84 2vqlSY9uC4g Kl4m00zk9TM xdoyPNL2Rkk GrRrwqHkEH0 3AFqNA08qKw 1xQStIiW-ns k8lrBTRRGI8 11WY5596XNM WaTNfIH-x3g.

## NOT uploaded (7): over 30 s
GC gs15 (32.4 s), gs16 (40.9 s), gs17 (38.1 s), gs24 (31.9 s), gs25 (35.9 s), gs26 (33.8 s), gs27 (33.7 s) from grandcanyon2/grandcanyon3. Hard rule Shorts <= 30 s, no re-cut done. Also their descriptions point to the channel URL, not the film. They need a shorter cut (and film link fix) before upload; gs11-14 / gs21-23 are already on YouTube as older private uploads (not touched).

## Quota
No quotaExceeded in any run (36 uploads, about 57,600 units at 1,600 each, so the project has more than the 10,000 default). Not stopped. Exact remaining quota is not readable via the API.

## Related-video linking (PC runner, scripts D:\_Organizer\yt\yt_link_pc3.py = yt_link_pc2.py with result file yt_link_result3.json; todo3.json; bat yt_run_20261218_yg.bat, output reports\yt_run_20261218_yg.txt)
- Grand Canyon P4: LINKED 8 of 8 (P1 Short -> Ten Men, Four Boats; P2 -> People Who Were Already Home; P3 -> Two Airliners, a Dam).
- Yosemite: 0 of 28 linked. MATCHES=0: the Yosemite films (P1 12-20 16:00Z, P2 12-24 20:00Z, P3 12-27 16:00Z, film 12-31 20:00Z) are still private/scheduled, and the Studio related-video picker only lists public videos. Prepared on the PC, not queued: D:\_Organizer\yt\todo_yos_p1/p2/p3/film.json and yt_run_yos_p1/p2/p3/film.bat. When each film is public, copy its bat into D:\_Organizer\queue (the runner executes it; result reports\yt_run_yos_<part>.txt). Link the 7 Shorts per part after the film goes public.

## Blockers
- 7 over-length GC Shorts (above).
- Yosemite related-video linking waits for the films to go public (dates above).
- Comments on the new Shorts stay pending until each Short is public (yt-followup).
- Cloud yt-link remains dead (cookies expired); PC route used.

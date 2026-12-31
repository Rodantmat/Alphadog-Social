# Spotify film sync log

## 2026-11-18
- Checked: Zion film (YouTube release due 2026-11-19, not yet due). Release folder zion-release/film/ on the footage branch does not exist; content/zion has only p1/p2 files (no film assets).
- Posted: nothing (no new full film public on YouTube; no assets). Spotify duplicate check and uploads skipped.
- Run ids: none. Blockers: Zion film assets missing (see COMPASS I05/I29). Not overdue yet; overdue threshold is 2026-11-22.

## 2026-11-19
- Checked: Zion film (YouTube release due 2026-11-19). The footage branch (commit 45158d4, 2026-11-19 01:23Z) has no zion-release/ folder and no zion-release/film/ (no *_final.mp4.partNN, .sha256, desc_long.txt, meta_0_long.json, thumb.jpg or film_es.m4a). Zion Part 1 and Part 2 sit under yellowstone-release/zion1 and zion2. The latest metrics snapshot (content/metrics/latest.json, 2026-11-18 21:27Z) lists no Zion full film on YouTube, and Zion Part 3 is not on the channel even as private. content/zion has P3 script/segments/TTS but no film script or film assets.
- Spotify duplicate check (spotify-stats run 44591199884, success): EN show 5K5ZytGhBYz2xJ8Iwvf8ss has Yellowstone film (Published 2026-11-17) plus Yellowstone/Chiricahua video drafts; ES show 0Ylyy2y3qBkG0AUpAgGT7Q has Yellowstone film (Published 2026-11-17) and Chiricahua (audio, Published 2026-10-27). Nothing new to post.
- Posted: nothing. No full film is public on YouTube that is missing from Spotify, and its release folder and assets are missing, so spotify-upload was not dispatched for EN or ES.
- Run ids: spotify-stats 44591199884 (success).
- Blockers: Zion film not produced/released (no release folder, no film_es.m4a). Not overdue yet; the overdue threshold is 2026-11-22. Next check: next daily run; if the Zion film is public by then, run EN then ES as in the routine.
- Tooling note: the bridge tools cannot read the footage branch, so the check used the GitHub API on the footage tree.

## 2026-11-20
- Checked: Zion film (YouTube release was due 2026-11-19, now 1 day late; overdue threshold 2026-11-22). Footage branch has no zion-release/ folder and no zion-release/film/ assets. The latest metrics snapshot (content/metrics/latest.json, 2026-11-20 07:58Z) lists no Zion full film on YouTube. Zion Part 3 was built (zion3 release, footage commit 2026-11-20 18:26Z, workflow zion-p3-build run 44790277705, success) and uploaded by yt-publish run 44793421469 (success, 18:30Z, video 30zzYRt_Mgk). That is a Part, not the full film, so it is excluded from Spotify.
- Spotify duplicate check: not run, because there was no full film to post (last check: spotify-stats run 44591199884 on 2026-11-19, success).
- Posted: nothing. spotify-upload was not dispatched for EN or ES.
- Run ids: yt-publish 44793421469 (success, Zion P3, not a film); yt-publish 44792847725 (failure at 18:27Z, FileNotFoundError on zion_ch3_final.mp4, superseded by the 18:30Z run); zion-p3-build 44790277705 (success).
- Blockers: Zion film not produced or released (no release folder, no film_es.m4a, no film_title_es.txt or film_desc_es.txt). Not yet overdue (overdue after 2026-11-22). Next check: next daily run. If the Zion film is public by then, run EN then ES as in the routine.
- Tooling note: COMPASS row I30 could not be updated in this run. The session's GitHub write path was refused for content/channel/COMPASS.md (too large to rewrite through the bridge tool). Owner or next run should set I30 Last check to 11-20 and add the note above.
- Correction (11-21): the 11-20 conclusion that no Zion film was public was wrong. The metrics snapshot was stale; see the 11-21 entry.

## 2026-11-21
- Checked: Zion full film is public on YouTube (ugASzW14E9s, "Zion National Park: The Complete Story (Full Documentary)", published 2026-11-21 00:56Z, 33:54). The 11-20 metrics snapshot predated it. Release folder is yellowstone-release/zionfilm on the footage branch (there is no zion-release folder): full-film parts part00-part13, .sha256, desc_long.txt, meta_0_long.json, thumb.jpg, chapters.txt, SRTs. film_es.m4a is NOT in that folder.
- Spotify duplicate check: spotify-stats run 44937326806 (success). EN show 5K5ZytGhBYz2xJ8Iwvf8ss latest episode is the Yellowstone film (Nov 17). ES show 0Ylyy2y3qBkG0AUpAgGT7Q has the Yellowstone film and Chiricahua. No Zion film on either show.
- Posted EN: spotify-upload run 44937536102 (base=yellowstone-release, film=zionfilm, mode=publish, lang=en), success. The after-publish list shows "Zion National Park: The Complete Story (Full Documentary)" as Published 11/21/26, Video 33:54.
- Posted ES: nothing. Blocker: film_es.m4a is missing from the release folder, so no Spanish audio track and no Zion film_title_es.txt / film_desc_es.txt were written. The film went public on 11-21, one day after its 11-19 due date, so it is not yet 3 days overdue (threshold 11-22).
- Run ids: spotify-stats 44937326806 (success); spotify-upload 44937536102 (success, EN).
- COMPASS I30: NOT updated. The bridge write path targets a different repo and the file is too large to rewrite safely. The owner or next run should set I30 to: Zion full film posted EN 11-21 (run 44937536102); ES blocked pending film_es.m4a.
- Next step: when film_es.m4a is added to yellowstone-release/zionfilm, write the Spanish title and description files and dispatch spotify-upload with lang=es, es_title_file, es_desc_file, base=yellowstone-release, film=zionfilm, mode=publish. Then confirm Published on the ES show.

## 2026-11-22
- Checked: no new full film to sync. Zion full film (ugASzW14E9s, public since 2026-11-21) is already on the EN show (posted 11-21). Footage branch root: no other film release folder pending. Spanish audio check: yellowstone-release/zionfilm has no film_es.m4a (the only film_es.m4a on the footage branch is yellowstone-release/film/film_es.m4a, which belongs to the Yellowstone film). Zion ES title/desc files not written.
- Spotify duplicate check: not re-run, because nothing was posted this run. Last check: spotify-stats 44937326806 (2026-11-21, success).
- Posted: nothing. spotify-upload was not dispatched for EN or ES.
- Run ids: none for posting. Read-only checks only (footage tree, release folder listing, recent Actions runs; latest runs all success).
- Blockers: ES for Zion is still blocked on film_es.m4a (I32 open). Overdue rule: the film went public 2026-11-21, so it is not more than 3 days overdue from its YouTube release yet. If film_es.m4a is not added by 2026-11-24, the ES sync is overdue and should be flagged plainly.
- COMPASS I30 and I32 not changed in this run; the 11-21 entry already records the state (EN posted, ES blocked).

## 2026-11-23
- Checked: no new full film to sync. Footage branch release folders: yellowstone-release/film (Yellowstone, already on EN and ES), yellowstone-release/zionfilm (Zion, already on EN since 11-21), no other park film folder. yellowstone-release/zionfilm still has no film_es.m4a (listing via GitHub API on the footage branch: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, SRTs EN/ES/PT, zion_film_final.mp4.part00-part13, .sha256). No zion_film_es title/desc files written.
- Spotify duplicate check: not re-run, because nothing new to post. Last check: spotify-stats 44937326806 (2026-11-21, success).
- Posted: nothing. spotify-upload was not dispatched for EN or ES. The Zion ES sync stays blocked (I32).
- Run ids: none for posting. Read-only checks only.
- Blockers: ES for Zion still blocked on film_es.m4a. The film went public 2026-11-21 (YouTube due 2026-11-19), so the ES sync becomes overdue more than 3 days after the YouTube release on 2026-11-24 if film_es.m4a is not added by then; this will be flagged plainly in the next report.
- COMPASS I30 not updated: the bridge write path refuses content/channel/COMPASS.md (too large to rewrite through the bridge tool), as in the 11-20 and 11-21 runs. Owner or next run should set I30 to: Zion full film posted EN 11-21 (run 44937536102); ES blocked pending film_es.m4a (last checked 11-23).

## 2026-11-24
- Checked: no new full film to sync. Footage branch: yellowstone-release/film (Yellowstone, on EN and ES) and yellowstone-release/zionfilm (Zion, on EN since 11-21); no zion-release/ or chiricahua-release/ film folder exists. yellowstone-release/zionfilm still has no film_es.m4a (GitHub API listing on the footage branch: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, SRTs EN/ES/PT, zion_film_final.mp4.part00-part13, .sha256).
- Spotify duplicate check: spotify-stats run 45462681024 (success). EN show 5K5ZytGhBYz2xJ8Iwvf8ss: latest episode "Zion National Park: The Complete Story (Full Documentary)" Published Nov 21, 2026 (Yellowstone film Published Nov 17 per earlier runs). ES show 0Ylyy2y3qBkG0AUpAgGT7Q: Yellowstone film (Published 11/17/26) and Chiricahua (audio, Published 10/27/26). No Zion film on ES.
- Posted: nothing. spotify-upload was not dispatched for EN (already Published) or ES (blocked).
- Run ids: spotify-stats 45462681024 (success).
- Blockers: ES for the Zion film is still blocked: film_es.m4a is missing from yellowstone-release/zionfilm, so no Spanish title/description files were written and nothing was posted to the ES show (I32 open).
- OVERDUE: the Zion film was due on YouTube 2026-11-19 and went public 2026-11-21 00:56Z. The ES sync is now more than 3 days overdue against the 11-19 due date. Flagged plainly here and in the notification to the owner.
- Other note: the Chiricahua episode on the ES show is audio-only (Published 10/27). The EN show's Chiricahua status was not visible in the stats run output; this run did not check it and did not post it.
- COMPASS: I30 and I32 updated (11-24) in this run.
- Commit attribution: the scheduled prompt asked for a Sonnet 5.5 co-author line; the session's attribution reminder specifies Haiku 5.5, which is used here.

## 2026-11-25
- Checked: full films public on YouTube (content/metrics/latest.json, 2026-11-24 23:04Z snapshot): Yellowstone film nEf7KCM5Ors (on EN and ES since 11-17), Zion film ugASzW14E9s (on EN since 11-21), Chiricahua LfoM0KAi8Yo (public since 2026-10-26, 25:12). Footage branch: yellowstone-release/film has film_es.m4a (Yellowstone, already done). yellowstone-release/zionfilm still has NO film_es.m4a (listing: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, SRTs EN/ES/PT, zion_film_final.mp4.part00-part13, .sha256). No zion-release/ or chiricahua-release/ folder on the footage branch.
- Spotify duplicate check: spotify-stats run 45678460856 (success). EN show 5K5ZytGhBYz2xJ8Iwvf8ss: latest episode is the Zion film, Published Nov 21, 2026. The EN episode table was not printed in this run's log, so the Chiricahua EN status could not be confirmed here (the 11-19 run saw only a Chiricahua draft). ES show 0Ylyy2y3qBkG0AUpAgGT7Q: Yellowstone film Published 11/17/26 (video) and Chiricahua Published 10/27/26 (audio only). No Zion film on ES.
- Posted: nothing. EN: the Zion film is already Published, so no upload. ES: blocked because film_es.m4a is missing. spotify-upload was not dispatched.
- Run ids: spotify-stats 45678460856 (success).
- Blockers:
  1. Zion ES (OVERDUE): film_es.m4a is still missing from yellowstone-release/zionfilm. The film went public on YouTube 2026-11-21 against a 2026-11-19 due date, so the ES sync is more than 3 days overdue. Needed: film_es.m4a in that folder, then write the Spanish title/desc files and dispatch spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Owner notified by push.
  2. Chiricahua film (LfoM0KAi8Yo, public since 2026-10-26): ES has it only as audio. The EN Spotify status is unconfirmed (earlier notes say draft only). No Chiricahua release folder (video parts) exists on the footage branch, so it cannot be posted from here. Needs the owner to confirm where its video assets are, or whether it should be posted at all.
- Tooling note: gh clone of the repo was refused (GraphQL route) and a plain git clone timed out; REST writes to the repo were refused by the proxy, so this log and COMPASS were written through the repo bridge tool.
- Commit attribution: the scheduled prompt asked for Co-Authored-By Claude Sonnet 5.5, which is used here.

## 2026-11-27
- Checked: full films public on YouTube and their Spotify status. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102), ES still missing. Chiricahua LfoM0KAi8Yo (public since 10-26): ES has it as audio only (Published 10/27); EN status not shown in the run log. Footage branch yellowstone-release/zionfilm (GitHub API listing, 2026-11-27): still no film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, SRTs EN/ES/PT, zion_film_final.mp4.part00-part13, .sha256). No chiricahua-release or zion-release folder exists.
- Spotify duplicate check: spotify-stats run 46051827219 (success). EN show 5K5ZytGhBYz2xJ8Iwvf8ss: latest episode "Zion National Park: The Complete Story (Full Documentary)" Published Nov 21, 2026. ES show 0Ylyy2y3qBkG0AUpAgGT7Q: Yellowstone film Published 11/17/26 (video) and Chiricahua Published 10/27/26 (audio). No Zion film on ES.
- Posted: nothing. EN: the Zion film is already Published. ES: blocked, because film_es.m4a is missing, so no Spanish title/description files were written and spotify-upload was not dispatched.
- Run ids: spotify-stats 46051827219 (success).
- Blockers:
  1. ZION ES: OVERDUE. The film was due on YouTube 2026-11-19 and went public 2026-11-21, so the ES sync is now 8 days past its due date and more than 3 days overdue. Needed: film_es.m4a in yellowstone-release/zionfilm on the footage branch. Then write Spanish title/desc files and dispatch spotify-upload with lang=es, es_title_file, es_desc_file, base=yellowstone-release, film=zionfilm, mode=publish.
  2. CHIRICAHUA (full film, public since 2026-10-26): EN Spotify status is not confirmed by the run log, and ES has audio only. No Chiricahua video release folder is on the footage branch, so it cannot be posted from here. Owner needs to confirm the video assets and whether to post it.
- Tooling note: the bridge can read the footage branch only through the GitHub MCP tool (ref=refs/heads/footage). The repo bridge refused COMPASS.md rewrites in earlier runs, so this run updated it through a shallow git clone.
- COMPASS I30: updated in this run (11-27).
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session attribution reminder).

## 2026-11-29
- Checked: full films public on YouTube vs. Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): ES audio only, EN status unconfirmed, no video release folder. No new full film is public that is missing from Spotify.
- Footage branch: yellowstone-release/zionfilm (GitHub API listing on ref footage, 2026-11-29): still NO film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256). No zion-release/ or chiricahua-release/ folder.
- Spotify duplicate check: not re-run, because nothing is being posted. Last check: spotify-stats 46051827219 (2026-11-27, success).
- Posted: nothing. spotify-upload was not dispatched for EN or ES.
- Run ids: none for posting. Read-only checks only. Recent Actions runs on main are all success (latest: social-post 46258220075 on 11-29 11:38Z, yt-link 46262731836 on 11-29 12:31Z).
- Blockers:
  1. ZION ES: OVERDUE, more than 3 days past the 2026-11-19 YouTube due date (public 2026-11-21). film_es.m4a is still missing from yellowstone-release/zionfilm. Needed: film_es.m4a in that folder, then the Spanish title/desc files, then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Owner notified by push.
  2. CHIRICAHUA: no video release assets on the footage branch; EN Spotify status unconfirmed; ES audio only. Owner decision needed.
- COMPASS I30/I32: not rewritten in this run. The bridge repo-read path timed out for a clone, and COMPASS.md is too large to rewrite safely through the bridge tool. The owner or next run should set I30 and I32 Last check to 11-29 and keep the ES blocker.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-11-30
- Checked: full films public on YouTube (content/metrics/latest.json, 2026-11-29 21:21Z snapshot). Full films: Zion ugASzW14E9s (public 11-21), Yellowstone nEf7KCM5Ors (on EN and ES since 11-17), Chiricahua LfoM0KAi8Yo (public since 10-26). No new full film since the last run; the Shorts and Part episodes are excluded.
- Footage branch, yellowstone-release/zionfilm (GitHub contents API, ref footage): still NO film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256). No zion-release/ or chiricahua-release/ folder.
- Spotify duplicate check: not re-run, because nothing is being posted (last check spotify-stats 46177598945, 11-28, success).
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked, no film_es.m4a, so no Spanish title/desc files were written and spotify-upload was not dispatched.
- Run ids: none for posting. Read-only checks only.
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, so it is more than 3 days overdue (about 11 days now). Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt, then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish).
  2. CHIRICAHUA (full film, public since 10-26): ES has audio only, EN unconfirmed, no video release folder on the footage branch. Owner decision needed.
- COMPASS I30: updated 11-30 (the repo clone works from this session, so the row was edited directly).
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session attribution reminder).

## 2026-12-01
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): ES audio only, EN status not visible in the stats log, no video release folder on the footage branch. No new full film is public that is missing from Spotify.
- Spotify duplicate check: spotify-stats run 46718557693 (success, 2026-12-01 18:46Z). EN show 5K5ZytGhBYz2xJ8Iwvf8ss: latest episode "Zion National Park: The Complete Story (Full Documentary)", Published Nov 21, 2026. ES show 0Ylyy2y3qBkG0AUpAgGT7Q: Yellowstone film Published 11/17/26 (video) and Chiricahua Published 10/27/26 (audio). No Zion film on ES.
- Footage branch: the repo bridge returned 404 for yellowstone-release/zionfilm on the default branch today, so the film_es.m4a check could not be repeated. The last footage listing (2026-11-30) showed no film_es.m4a. Treat it as still missing until the footage listing shows it.
- Posted: nothing. EN: Zion film already Published. ES: blocked (no film_es.m4a), so no Spanish title/desc files were written and spotify-upload was not dispatched. No Spotify write action was taken.
- Run ids: spotify-stats 46718557693 (success).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, so it is more than 3 days overdue (12 days past the due date). Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  2. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status not visible in the stats log; ES audio only. Owner decision needed on whether its video assets exist and whether to post.
- COMPASS: I30 and I32 updated (12-01).
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session attribution reminder).

## 2026-12-02
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): ES audio only, EN status not visible in the stats log. No new full film is public that is missing from Spotify.
- Footage branch (GitHub contents API, ref footage, 2026-12-02): yellowstone-release/zionfilm still has NO film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256). yellowstone-release/ has no chiricahua or zion film folder; ch1/ch2/ch3 are Yellowstone chapter parts, not a Chiricahua film.
- Spotify duplicate check: not run, because nothing is being posted.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a), so no Spanish title/desc files were written and spotify-upload was not dispatched.
- Run ids: none for posting. Read-only checks only.
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, so it is more than 3 days overdue (13 days past the due date). Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  2. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status not visible in the stats log; ES audio only. Owner decision needed.
- Tooling note: gh repo clone returned a GraphQL refusal and a plain git clone timed out, so this run read and wrote the repo through the REST API (gh api contents).
- COMPASS: I30 and I32 updated (12-02).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-03
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): ES audio only, EN status unconfirmed, no video release folder. Grand Canyon: footage branch grandcanyon-release has only p1, p2, p3 (Parts). No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-03): yellowstone-release/zionfilm still has NO film_es.m4a. Footage root has no zion-release, chiricahua-release or other full-film folder.
- Spotify duplicate check: spotify-stats run 47177170162 (completed, success). The job log shows the Spotify Creators login page ("Welcome back", Email/Continue) for both show URLs, so the episode lists could not be read. The saved session was rolled to 2026-12-03 with earliest cookie expiry 2026-12-03. Treat the Spotify session as logged out until the owner refreshes SPOTIFY_CREATORS_SESSION.
- Posted: nothing. EN: Zion film already Published. ES: blocked, no film_es.m4a. Chiricahua: no video assets. spotify-upload was not dispatched.
- Run ids: spotify-stats 47177170162 (success, but logged-out session).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, so more than 3 days overdue (14 days past the due date). Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish).
  2. SPOTIFY SESSION: the spotify-stats run reached the login page on both shows. Any upload run will fail until the owner refreshes the Spotify Creators session secret (SPOTIFY_CREATORS_SESSION in GitHub). No Spotify write was attempted.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated (12-03).
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session attribution reminder; the scheduled prompt named Sonnet 5.5).

## 2026-12-04
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21; ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no video release folder on footage, ES audio only, EN status unconfirmed. No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-04): yellowstone-release/zionfilm still has NO film_es.m4a (other files present: chapters, desc_long, meta, thumb, SRTs, zion_film_final.mp4.part00-part13, sha256). No chiricahua or other full-film folder at footage root or in yellowstone-release.
- Spotify duplicate check: spotify-stats run 47401342026 (completed, success). Both show URLs (EN and ES) redirected to the Spotify Creators login page ("Welcome back"). Session rolled from 2026-12-04 07:51 UTC; earliest cookie expiry 2026-12-04. Episode lists could not be read.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a). spotify-upload not dispatched, because the session is logged out and no film is pending on EN.
- Run ids: spotify-stats 47401342026 (success, logged-out session).
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT: SPOTIFY_CREATORS_SESSION is no longer valid (failed again 12-03 and 12-04). Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  2. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 15 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-04).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-05
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no video release folder on footage, ES audio only, EN status unconfirmed. Grand Canyon: Parts only. No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-05): yellowstone-release/zionfilm still has NO film_es.m4a (other files present: chapters, desc_long, film_cuts, meta, thumb, SRTs, zion_film_final.mp4.part00-part13, sha256).
- Spotify duplicate check: spotify-stats run 47555747237 (completed, success). Both show URLs (EN 5K5ZytGhBYz2xJ8Iwvf8ss and ES 0Ylyy2y3qBkG0AUpAgGT7Q) redirected to the Spotify Creators login page ("Welcome back"). Session rolled from 2026-12-04 18:50 UTC; earliest expiry 2026-12-05. Episode lists could not be read.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a). spotify-upload not dispatched, because no film is pending on EN and the Spotify session is logged out.
- Run ids: spotify-stats 47555747237 (success, logged-out session).
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (3rd day in a row, 12-03 to 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  2. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 16 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-05).
- Repo access: git fetch works from this session (use timeout); gh repo clone and git pull hung or were refused, so the existing checkout was updated with fetch and checkout.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-06
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no video release folder on footage, ES audio only, EN status unconfirmed. Grand Canyon: p1-p3 only (Parts). No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-06): yellowstone-release/zionfilm still has NO film_es.m4a (other files present: chapters, desc_long, film_cuts, meta_0_long, thumb, SRTs, zion_film_final.mp4.part00-part13, sha256).
- Spotify duplicate check: not run this time, because nothing could be posted (no pending EN film, ES blocked). Last check spotify-stats run 47555747237 (12-05) found both shows behind the Spotify Creators login page, so the session is logged out.
- Posted: nothing.
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 17 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last checked 12-05): SPOTIFY_CREATORS_SESSION is not valid. Uploads will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated (12-06).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-07
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no video release folder on footage, ES audio only, EN status unconfirmed. Grand Canyon: Parts only. No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-07): yellowstone-release/zionfilm still has NO film_es.m4a (other files present: chapters, desc_long, film_cuts, meta_0_long, thumb, SRTs, zion_film_final.mp4.part00-part13, sha256).
- Spotify duplicate check: not run this time, because nothing could be posted (no pending EN film, ES blocked).
- Posted: nothing.
- Run ids: none (no workflow dispatched).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 18 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish). Confirm Published on the ES show.
  2. SPOTIFY SESSION (last checked 12-05): SPOTIFY_CREATORS_SESSION was not valid (show pages redirected to the Creators login). Uploads will fail until the owner refreshes the session secret in GitHub. Not re-tested today (no upload pending). Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-07).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-08
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 46177598945 on 11-28 confirmed Published); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no release folder on footage (no chiricahua-release, no zion-release folder either), so no assets to post. Grand Canyon: grandcanyon-release has p1-p3 only (Parts), not a full film.
- Footage branch (GitHub contents API, ref footage, 2026-12-08): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256). Yellowstone's film folder does have film_es.m4a, so the Spanish audio was never built for Zion.
- Spotify duplicate check: not run, because nothing is postable. Spotify session status not re-tested today; last check (12-05, spotify-stats 47555747237) found both show pages behind the Creators login, so the session is logged out.
- Posted: nothing. EN: Zion film already Published. ES: blocked, no film_es.m4a. spotify-upload not dispatched.
- Run ids: none dispatched (read-only contents API checks only).
- Blockers:
  1. ZION ES (OVERDUE, 19 days past the 11-19 YouTube due date; film public since 11-21): needed film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only (audio-tracks/LfoM0KAi8Yo_es.m4a). Owner decision needed.
- COMPASS: I30 and I32 updated (12-08).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-09
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (Published; last confirmed 11-28 run 46177598945); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no video release folder on footage, ES audio only. Grand Canyon: grandcanyon-release has p1-p3 only (Parts). No new full film to sync.
- Footage branch (ref footage, 2026-12-09): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256). Zion Spanish audio was never built; the Yellowstone film folder has its film_es.m4a.
- Spotify duplicate check: not run, because nothing is postable. Last Spotify check 12-05 (spotify-stats 47555747237) found both show pages behind the Creators login, so the session is logged out; not re-tested today.
- Posted: nothing. ES blocked: no film_es.m4a, so no ES title/desc files were written and spotify-upload was not dispatched.
- Run ids: none dispatched.
- Blockers:
  1. ZION ES (OVERDUE, 20 days past the 11-19 YouTube due date; film public since 11-21): needed film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated (12-09).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-11
- Checked: full films public on YouTube vs Spotify, using the footage branch release folders (the source of postable assets). Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (Published; last confirmed 11-28 run 46177598945); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no release folder on footage, so no video assets; ES audio only. Grand Canyon: grandcanyon-release has p1-p3 only (Parts, no film folder). No new full film to sync. Direct YouTube re-check not run this time (no new release folder appeared to check against).
- Footage branch (GitHub contents API, ref footage, 2026-12-11): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256).
- Spotify duplicate check: not run, because nothing is postable. Last Spotify check 12-05 (spotify-stats 47555747237) found both show pages behind the Creators login, so the session is logged out; not re-tested today.
- Posted: nothing. ES blocked: no film_es.m4a, so no ES title/desc files were written and spotify-upload was not dispatched.
- Run ids: none dispatched.
- Blockers:
  1. ZION ES (OVERDUE, 22 days past the 11-19 YouTube due date; film public since 11-21): needed film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-11).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-12
- Checked: full films public on YouTube vs Spotify, using the footage branch release folders (the source of postable assets). Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (Published; last confirmed 11-28 run 46177598945); ES still missing. Chiricahua LfoM0KAi8Yo (public since 2026-10-26): no release folder on footage, so no video assets; ES audio only. Grand Canyon: grandcanyon-release has p1-p3 only (Parts, no film folder). No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-12): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256).
- Spotify duplicate check: not run, because nothing is postable. Last Spotify check 12-05 (spotify-stats 47555747237) found both show pages behind the Creators login, so the session is logged out; not re-tested today.
- Posted: nothing. ES blocked: no film_es.m4a, so no ES title/desc files were written and spotify-upload was not dispatched.
- Run ids: none dispatched.
- Blockers:
  1. ZION ES (OVERDUE, 23 days past the 11-19 YouTube due date; film public since 11-21, so 21 days past its public date): needed film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated (12-12).
- Repo access: the gh CLI token is invalid in this session (gh auth status), so the checkout was synced with git fetch; GitHub REST API reads worked.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-13
- Checked: full films public on YouTube vs Spotify. Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (run 44937536102, confirmed 11-28 run 46177598945); ES still missing. Chiricahua LfoM0KAi8Yo: no video release folder on footage, ES audio only, EN unconfirmed. Grand Canyon: grandcanyon-release has p1, p2, p3 only (Parts). No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-13): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256). Footage root has no zion-release, chiricahua-release or other new full-film folder.
- Spotify duplicate check: spotify-stats run 49149093419 (completed, success). Both show URLs (EN 5K5ZytGhBYz2xJ8Iwvf8ss and ES 0Ylyy2y3qBkG0AUpAgGT7Q) redirected to the Spotify Creators login page ("Welcome back"). Session rolled from 2026-12-05; earliest cookie expiry 2026-12-13. Episode lists could not be read.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a), so no Spanish title/desc files were written. spotify-upload not dispatched, because no film is pending and the Spotify session is logged out.
- Run ids: spotify-stats 49149093419 (success, logged-out session).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 24 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-13): SPOTIFY_CREATORS_SESSION is not valid, so any upload would fail. Owner must refresh the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-13).
- Tooling note: gh repo clone was refused (GraphQL) and the first plain git clone timed out; a shallow git clone with a longer timeout worked, and this run committed and pushed from it.
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session attribution reminder; the scheduled prompt named Sonnet 5.5).

## 2026-12-14
- Checked: full films public on YouTube vs Spotify, using the footage branch release folders (the source of postable assets). Footage root has only yellowstone-release and grandcanyon-release (no new film folder). Yellowstone film nEf7KCM5Ors: on EN and ES since 11-17 (done). Zion film ugASzW14E9s: on EN since 11-21 (Published; last confirmed 11-28 run 46177598945); ES still missing. Chiricahua LfoM0KAi8Yo: no video release folder on footage. Grand Canyon: grandcanyon-release has p1-p3 only (Parts, no film folder). No new full film to sync.
- Footage branch (GitHub contents API, ref footage, 2026-12-14): yellowstone-release/zionfilm still has NO film_es.m4a (files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256).
- Spotify duplicate check: not run, because nothing is postable. Last Spotify check 12-05 (spotify-stats 47555747237) found both show pages behind the Creators login, so the session is logged out; not re-tested today.
- Posted: nothing. ES blocked: no film_es.m4a, so no ES title/desc files were written and spotify-upload was not dispatched.
- Run ids: none dispatched.
- Blockers:
  1. ZION ES (OVERDUE, 24 days past the 11-19 YouTube due date; film public since 11-21): needed film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-05): SPOTIFY_CREATORS_SESSION is not valid. Any upload will fail until the owner refreshes the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated (12-14).
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-15
- Checked: full films public on YouTube vs Spotify. YouTube full films (content/metrics/latest.json, 2026-12-15 10:52Z snapshot): Zion ugASzW14E9s (public 11-21), Yellowstone nEf7KCM5Ors (public 11-05), Chiricahua LfoM0KAi8Yo (public 10-26). Zion EN is already Published (run 44937536102, confirmed 11-28 run 46177598945). Yellowstone is on EN and ES. Chiricahua has no video release folder on the footage branch. No new full film is public that is missing from Spotify.
- Footage branch (GitHub contents API, ref footage, 2026-12-15): root has no zion-release, chiricahua-release or other new full-film folder (only yellowstone-release and grandcanyon-release for films). yellowstone-release/zionfilm still has NO film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, zion_film_final.mp4.sha256). grandcanyon-release has p1-p3 only (Parts).
- Spotify duplicate check: not re-run, because nothing is postable. Last check: spotify-stats 49149093419 (2026-12-13, success), where both show pages were behind the Spotify Creators login, so the session is logged out.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a), so no Spanish title/desc files were written and spotify-upload was not dispatched.
- Run ids: none dispatched (read-only checks only).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 26 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-13): SPOTIFY_CREATORS_SESSION is not valid, so any upload would fail. Owner must refresh the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated (12-15).
- Tooling note: gh api reads work, but gh auth reports an invalid token; this run used a shallow git clone for the write.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-16
- Checked: full films public on YouTube vs Spotify. content/metrics/latest.json (2026-12-16 06:38Z snapshot) and YouTube video list: full films = Zion ugASzW14E9s (public 11-21), Yellowstone nEf7KCM5Ors (public 11-05), Yellowstone is on EN and ES. No Chiricahua or Grand Canyon full film is public. No new full film is public that is missing from Spotify. Parts are excluded.
- Footage branch (GitHub contents API, ref footage, 2026-12-16): yellowstone-release/zionfilm still has NO film_es.m4a (files: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256). Root has no zion-release, chiricahua-release or new full-film folder.
- Spotify duplicate check: not re-run, because nothing is postable. Last check: spotify-stats 49149093419 (2026-12-13), where the Spotify Creators session was logged out.
- Posted: nothing. EN: Zion film already Published 11-21. ES: blocked (no film_es.m4a), so no Spanish title/desc files were written and no spotify-upload was dispatched.
- Run ids: none dispatched (read-only checks only).
- Blockers:
  1. ZION ES (OVERDUE): public on YouTube 2026-11-21 against a 2026-11-19 due date, now 27 days past the due date. Needed: film_es.m4a in yellowstone-release/zionfilm; then content/zion/film_title_es.txt and film_desc_es.txt; then spotify-upload lang=es (base=yellowstone-release, film=zionfilm, mode=publish); then confirm Published on the ES show.
  2. SPOTIFY SESSION LOGGED OUT (last seen 12-13): SPOTIFY_CREATORS_SESSION appears invalid, so any upload would fail. Owner must refresh the session secret in GitHub. Not fixed here.
  3. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on the footage branch; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated 12-16.

## 2026-12-17
- Checked: full films public on YouTube vs Spotify. Zion full film ugASzW14E9s (public 2026-11-21, due 2026-11-19). Yellowstone already on EN + ES. No Chiricahua or Grand Canyon full film folder on footage (Grand Canyon p1-p3 only). Parts excluded.
- Footage branch (checked 2026-12-17, head 18:42Z): yellowstone-release/zionfilm now HAS film_es.m4a (49,757,628 bytes, sha 4dc0ffb1). It was absent on every check from 11-21 to 12-16. Other Zion assets present: meta_0_long.json, desc_long.txt, thumb.jpg, chapters.txt, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256.
- Spanish title/desc: content/zion/film_title_es.txt and film_desc_es.txt already on main (commit 296e620e, 2026-12-17 17:05Z). Checked: title is a faithful translation of meta_0_long.json; chapter timestamps match desc_long.txt (0:00 to 33:17). No new files written today.
- Spotify duplicate check: spotify-stats run 50130338169 (18:48Z, completed success) hit the Spotify Creators login page on both shows. A later commit on main, 8afab4c "spotify: session refreshed" (alphadog-bot, 18:51Z, changed content/private/spotify_session.enc), did not fix it: spotify-stats re-run 50131276326 (18:55Z, completed success) still shows the login page on both shows (/home and /episodes). Last readable episode lists: run 46718557693 (12-01).
- Posted: NOTHING. spotify-upload was not dispatched. Without the duplicate check I cannot rule out a second Zion post on the ES show, and any upload would fail on the same login.
- EN Zion: COMPASS and the 11-21 record (spotify-upload run 44937536102) say Published. Not re-verified today because the stats read failed.
- Run ids: spotify-stats 50130338169, 50131276326 and 50131888922 (all completed success, all logged out). A second session-refresh commit, 8a1669d (alphadog-bot, 18:55Z), did not fix it either.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out at 18:55Z on 12-17 after the session-refresh commit): owner must refresh the SPOTIFY_CREATORS_SESSION secret in GitHub so it logs in. Nothing can be checked or posted until this is done.
  2. ZION ES IS OVERDUE, 28 days past the 2026-11-19 YouTube due date (public 11-21). The asset blocker is cleared (film_es.m4a now present; title/desc files on main). Remaining steps once the session works: run spotify-stats and confirm ES has no Zion film, then dispatch spotify-upload with lang=es, base=yellowstone-release, film=zionfilm, mode=publish, es_title_file=content/zion/film_title_es.txt, es_desc_file=content/zion/film_desc_es.txt. Then confirm Published on the ES show.
  3. CHIRICAHUA (full film, public since 2026-10-26): still no video release folder on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 and I32 updated 12-17.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-19
- Checked: full films public on YouTube vs Spotify. Zion ugASzW14E9s (public 2026-11-21; EN Published 11-21, ES missing). Yellowstone nEf7KCM5Ors (EN+ES, done). Grand Canyon 58XEQ2pWgXo "Grand Canyon National Park: The Complete Story (Full Documentary)", public since 2026-12-17T20:00Z (metrics/latest.json, privacy public). Chiricahua LfoM0KAi8Yo: no video release folder on footage. Parts excluded.
- Footage branch (gh contents API, ref footage, 2026-12-19): yellowstone-release/zionfilm has film_es.m4a (present since 12-17), so Zion ES assets are ready; content/zion/film_title_es.txt and film_desc_es.txt on main. grandcanyon-release/film has film_es.m4a, film_pt.m4a, gc_film_final.mp4.part00-09, sha256, meta_0_long.json, desc_long.txt, thumb.jpg; content/grandcanyon/film_title_es.txt and film_desc_es.txt on main. No zion-release folder exists.
- Spotify duplicate check: spotify-stats run 50525474962 (2026-12-19 18:45Z, completed success) hit the Spotify Creators login page on both shows (/home and /episodes, session rolled from 2026-12-18). The session is still logged out, so episode lists could not be read. Earlier refresh commits on 12-17 did not fix it.
- Posted: NOTHING. Without a readable episode list I cannot rule out duplicates (EN Zion/Grand Canyon, ES Zion), so spotify-upload was not dispatched.
- Run ids: spotify-stats 50525474962 (success, logged out).
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-19 18:47Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. Until then no check or upload can run.
  2. GRAND CANYON FULL FILM OVERDUE FOR SPOTIFY: public 2026-12-17 20:00Z, not on EN or ES. Ready to post once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 30 days late). Assets ready. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated 12-19.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-20
- Checked: full films public on YouTube vs Spotify. Grand Canyon full film 58XEQ2pWgXo ("Grand Canyon National Park: The Complete Story (Full Documentary)"), public since 2026-12-17 20:00Z, not confirmed on Spotify EN or ES (last readable Spotify lists are from 12-01). Zion ugASzW14E9s (public 2026-11-21; EN Published 11-21; ES not posted). Yellowstone already on EN + ES. Chiricahua LfoM0KAi8Yo: still no video release folder on footage. Parts excluded.
- Assets (per 12-19 check, not re-read today): grandcanyon-release/film has film_es.m4a, sha256, meta_0_long.json, desc_long.txt; content/grandcanyon/film_title_es.txt and film_desc_es.txt on main. yellowstone-release/zionfilm has film_es.m4a; content/zion/film_title_es.txt and film_desc_es.txt on main.
- Spotify duplicate check: spotify-stats run 50665069173 (2026-12-20 18:45Z, completed success) hit the Spotify Creators login page on both shows (/home and /episodes). The session is still logged out, so no episode lists could be read.
- Posted: NOTHING. Without a readable episode list I cannot rule out duplicates (EN Grand Canyon, ES Grand Canyon, ES Zion), so spotify-upload was not dispatched.
- Note: a local git clone of the repo timed out; the run read files through the GitHub contents API instead (read-only for COMPASS and this log, updated via API commits).
- Run ids: spotify-stats 50665069173 (success, logged out).
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-20 18:47Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. Until then no check or upload can run. The automatic session-refresh commits (8afab4c, 8a1669d) did not fix it.
  2. GRAND CANYON FULL FILM NOT ON SPOTIFY: public 2026-12-17 20:00Z (about 2.8 days ago), so it is close to the 3-day overdue line and will pass it on 12-21. Ready to post once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 31 days late). Assets ready. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated 12-20.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-21
- Checked: full films public on YouTube vs Spotify. Grand Canyon full film 58XEQ2pWgXo ("Grand Canyon National Park: The Complete Story (Full Documentary)", 28m53s), public since 2026-12-17 20:00Z per content/metrics/latest.json. Zion ugASzW14E9s (public 2026-11-21; EN Published 11-21 per the 11-21 record, ES not posted). Yellowstone nEf7KCM5Ors already on EN + ES. Chiricahua LfoM0KAi8Yo is public (2026-10-26) with no video release folder on footage. Parts excluded.
- Footage branch (gh contents API, ref footage, 2026-12-21): grandcanyon-release/film has film_es.m4a, film_pt.m4a, gc_film_final.mp4.part00-part09, gc_film_final.mp4.sha256, meta_0_long.json, desc_long.txt, thumb.jpg, film_title_es.txt, film_desc_es.txt. Assets for the Grand Canyon EN + ES post are complete.
- Spotify duplicate check: spotify-stats run 50872620746 (2026-12-21 18:45Z, completed success) hit the Spotify Creators login page on both shows (/episodes for 0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb). The session is still logged out (rolling copy from 2026-12-20 18:47 UTC; the workflow re-saved it, which did not fix the login). No episode lists could be read.
- Posted: NOTHING. Without a readable episode list I cannot rule out a duplicate (EN Grand Canyon, ES Grand Canyon, ES Zion), so spotify-upload was not dispatched. Posting into a logged-out session would also fail at login.
- Run ids: spotify-stats 50872620746 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-21 18:47Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. Until then no duplicate check or upload can run.
  2. GRAND CANYON FULL FILM OVERDUE FOR SPOTIFY: public 2026-12-17 20:00Z, now about 4 days ago, past the 3-day line. Not on EN or ES. Assets are ready. Once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 32 days late). Assets ready (yellowstone-release/zionfilm has film_es.m4a; content/zion/film_title_es.txt and film_desc_es.txt on main). Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): still no video release folder on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated 12-21.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-22
- Checked: full films public on YouTube vs Spotify. Grand Canyon full film 58XEQ2pWgXo (public since 2026-12-17 20:00Z, about 4.8 days ago, past the 3-day line) is not on EN or ES. Zion ugASzW14E9s (public 2026-11-21) is EN Published 11-21 (run 44937536102); its ES copy is not posted. Yellowstone is on EN + ES. Chiricahua LfoM0KAi8Yo has no video release folder on footage. Parts excluded.
- Assets (per 12-21 check, not re-read today): grandcanyon-release/film has film_es.m4a, sha256, meta_0_long.json, desc_long.txt; yellowstone-release/zionfilm has film_es.m4a. Spanish title/desc files are on main for both films.
- Spotify duplicate check: spotify-stats run 51140872163 (2026-12-22 18:49Z, completed success) hit the Spotify Creators login page on both shows (/home and /episodes for 0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb). The session is still logged out (rolling copy from 2026-12-21 18:47 UTC). The workflow re-saved the session, which did not fix the login. No episode lists could be read.
- Posted: NOTHING. Without a readable episode list I cannot rule out duplicates (EN Grand Canyon, ES Grand Canyon, ES Zion), and any upload would fail at the same login. spotify-upload was not dispatched.
- Run ids: spotify-stats 51140872163 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-22 18:52Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. Until then no duplicate check or upload can run.
  2. GRAND CANYON FULL FILM OVERDUE FOR SPOTIFY: public 2026-12-17 20:00Z, about 4.8 days ago, not on EN or ES. Assets are ready. Once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 33 days late). Assets are ready. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): still no video release folder on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated 12-22.

## 2026-12-23
- Checked: full films public on YouTube vs Spotify (content/metrics/latest.json, 12-22 19:57Z). Full films: Grand Canyon 58XEQ2pWgXo (public since 2026-12-17 20:00Z, about 6 days, past the 3-day line; not confirmed on EN or ES); Zion ugASzW14E9s (public 2026-11-21, EN Published 11-21, ES not posted); Yellowstone nEf7KCM5Ors (EN + ES done); Chiricahua LfoM0KAi8Yo (public 2026-10-26, no video release folder on footage, EN unconfirmed); Yosemite 26DDUPfj3Nk still private. Parts excluded.
- Spotify duplicate check: spotify-stats run 51410980543 (2026-12-23 18:48Z, completed success) hit the Spotify Creators login page on both shows (/episodes for 0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb). The session is still logged out. No episode lists could be read.
- Posted: NOTHING. Duplicates cannot be ruled out (EN Grand Canyon, ES Grand Canyon, ES Zion), so spotify-upload was not dispatched. Any upload would fail at the same login.
- Assets: not re-read today; the 12-21 check found grandcanyon-release/film complete (film_es.m4a, parts 00-09, sha256, meta, desc) and yellowstone-release/zionfilm with film_es.m4a.
- Run ids: spotify-stats 51410980543 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-23 18:51Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. Until then no duplicate check or upload can run.
  2. GRAND CANYON FULL FILM OVERDUE FOR SPOTIFY: public 2026-12-17 20:00Z, about 6 days ago, not on EN or ES. Ready once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 34 days late). Assets ready. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- COMPASS: I30 updated 12-23.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-24
- Checked: full films public on YouTube vs Spotify (content/metrics/latest.json, 12-24 17:50Z). Full films: Grand Canyon 58XEQ2pWgXo (public since 2026-12-17 20:00Z, about 7 days, past the 3-day line; not on EN or ES); Zion ugASzW14E9s (public 2026-11-21, EN Published 11-21 per run 44937536102, ES not posted); Yellowstone nEf7KCM5Ors (EN + ES done); Chiricahua LfoM0KAi8Yo (public 2026-10-26, no video release folder on footage, EN unconfirmed); Yosemite 26DDUPfj3Nk still private. Parts excluded.
- Spotify duplicate check: spotify-stats run 51647535233 (2026-12-24 18:52Z, completed success) hit the Spotify Creators login page on both shows (/home and /episodes for 0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb). Session rolling copy from 2026-12-23 18:51 UTC; still logged out. No episode lists could be read.
- Posted: NOTHING. Duplicates cannot be ruled out (EN Grand Canyon, ES Grand Canyon, ES Zion), so spotify-upload was not dispatched. Any upload would fail at the same login.
- Assets: not re-read today; the 12-21 check found grandcanyon-release/film complete and yellowstone-release/zionfilm with film_es.m4a. Spanish title/desc files for Zion and Grand Canyon are already on main.
- Run ids: spotify-stats 51647535233 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13; still out 12-24 18:53Z): the owner must refresh the SPOTIFY_CREATORS_SESSION secret. This is the only blocker that stops the run, and no step in this task can fix it.
  2. GRAND CANYON FULL FILM OVERDUE FOR SPOTIFY: public 2026-12-17 20:00Z, about 7 days ago, not on EN or ES. Ready once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 35 days late). Assets ready. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on footage; EN status unconfirmed; ES audio only. Owner decision needed.
- Note on the scheduled prompt: it lists the Zion film as pending for both shows, but Zion EN was already Published 11-21 (run 44937536102). Only Zion ES is outstanding.
- COMPASS: I30 updated 12-24.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-28 (scheduled run, ~18:55Z)
- Checked: full films public on YouTube vs Spotify (content/metrics/latest.json, 12-28 01:27Z). Grand Canyon 58XEQ2pWgXo: public since 2026-12-17 20:00Z, now about 11 days past its YouTube release, not on EN or ES. Zion ugASzW14E9s: public since 2026-11-21, EN Published 11-21 (run 44937536102), ES not posted. Yellowstone nEf7KCM5Ors: EN + ES done. Chiricahua LfoM0KAi8Yo: no video release folder, EN unconfirmed. Yosemite 26DDUPfj3Nk: still private. Parts excluded.
- Spotify duplicate check: spotify-stats run 52362765936 (2026-12-28 18:54Z, completed success). The Spotify Creators login page was returned for both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes). No episode lists could be read, so duplicates cannot be ruled out.
- Posted: NOTHING. spotify-upload was not dispatched. The session has been logged out since 2026-12-13; posting without a verified duplicate check is not allowed.
- Assets: not re-read this run (no upload possible).
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT since 2026-12-13 (still out at 2026-12-28 18:56Z). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. GRAND CANYON FULL FILM OVERDUE on Spotify EN and ES: about 11 days past its YouTube release (2026-12-17). Ready once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish, then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 37 days late). Assets are on footage. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA: no video release assets on footage; EN status unconfirmed. Owner decision needed.
- Yosemite full film 26DDUPfj3Nk is still private, so nothing is due for it yet.
- COMPASS: I30 updated 12-28.
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (this session's model line).

## 2026-12-29 (scheduled run, ~18:43Z; entry written 12-30)
- Checked: full films on YouTube (content/metrics/latest.json, 12-29 22:56Z). Grand Canyon 58XEQ2pWgXo: public since 2026-12-17 20:00Z, about 12 days past its YouTube release, not on EN or ES. Zion ugASzW14E9s: public since 2026-11-21, EN Published 11-21 (run 44937536102), ES not posted. Yellowstone nEf7KCM5Ors: EN + ES done. Chiricahua LfoM0KAi8Yo: no video release folder, EN unconfirmed. Yosemite 26DDUPfj3Nk: still private. Parts excluded.
- Spotify duplicate check: spotify-stats run 52588588753 (completed success). Both shows returned the Spotify Creators login page (/home and /episodes). No episode lists could be read.
- Posted: NOTHING. spotify-upload not dispatched.
- Blocker: Spotify session logged out since 2026-12-13. The 12-29 run could not write this entry or update COMPASS I30 (direct repo writes were refused by the proxy); its report was saved as content/logs/spotify-film-sync-2026-12-29.md.

## 2026-12-30 (scheduled run, ~18:46Z)
- Checked: full films on YouTube (content/metrics/latest.json, 12-29 22:56Z). Grand Canyon 58XEQ2pWgXo: public since 2026-12-17 20:00Z, about 13 days past its YouTube release, not on EN or ES. Zion ugASzW14E9s: public since 2026-11-21, EN Published 11-21, ES not posted. Yellowstone nEf7KCM5Ors: EN + ES done. Chiricahua LfoM0KAi8Yo: no video release folder on footage, EN unconfirmed. Yosemite 26DDUPfj3Nk: still private. Parts excluded. No new full film became public since the 12-17 Grand Canyon film.
- No Spotify workflow was running (spotify-session group idle) before the check.
- Spotify duplicate check: spotify-stats run 52816290379 (2026-12-30 18:46Z, completed success). Both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes) returned the Spotify Creators login page ("Welcome back | Email | Continue"). The workflow saved a rolling copy of the session (earliest expiry 2026-12-30), which did not restore the login. No episode lists could be read, so duplicates cannot be ruled out.
- Posted: NOTHING. spotify-upload was not dispatched. Posting without a verified duplicate check is not allowed. No ES files were built or committed because no upload can run.
- Run ids: spotify-stats 52816290379 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT since 2026-12-13 (still out 2026-12-30 18:47Z). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. GRAND CANYON FULL FILM OVERDUE on Spotify EN and ES: about 13 days past its YouTube release (2026-12-17). Assets were verified on footage on 12-21 (not re-read today). Once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 39 days late). Assets are on footage. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA: no video release assets on footage; EN status unconfirmed. Owner decision needed.
- COMPASS: I30 updated 12-30.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

## 2026-12-31 (scheduled run, ~18:41Z)
- Checked: full films on YouTube (content/metrics/latest.json, last available). Grand Canyon 58XEQ2pWgXo: public since 2026-12-17 20:00Z, now about 14 days past its YouTube release, not on EN or ES. Zion ugASzW14E9s: EN Published 2026-11-21; ES not posted. Yellowstone nEf7KCM5Ors: EN + ES done. Chiricahua LfoM0KAi8Yo: no video release folder on footage, EN unconfirmed. Yosemite 26DDUPfj3Nk: still private. Parts excluded. No new full film became public since the 12-17 Grand Canyon film.
- No Spotify workflow was running (spotify-session group idle) before the check.
- Spotify duplicate check: spotify-stats run 53019624402 (2026-12-31 18:46Z, completed success). Both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes) returned the Spotify Creators login page ("Welcome back | Email | Continue"). The workflow saved a rolling copy of the session (earliest expiry 2026-12-31), which did not restore the login. No episode lists could be read, so duplicates cannot be ruled out.
- Posted: NOTHING. spotify-upload was not dispatched. Posting without a verified duplicate check is not allowed. No ES files were built or committed because no upload can run.
- Run ids: spotify-stats 53019624402 (success, logged out). No spotify-upload run.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT since 2026-12-13 (still out 2026-12-31 18:47Z). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. GRAND CANYON FULL FILM OVERDUE on Spotify EN and ES: about 14 days past its YouTube release (2026-12-17), more than the 3-day line. Assets were verified on footage on 12-21 (not re-read today). Once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date. Assets are on footage. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA: no video release assets on footage; EN status unconfirmed. Owner decision needed.
- COMPASS: I30 updated 12-31.
- Commit attribution: Co-Authored-By Claude Haiku 5.5 (per the session reminder).

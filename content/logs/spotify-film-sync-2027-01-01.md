# Spotify film sync log: 2027-01-01 report

Note: this run could not append to content/logs/spotify-film-sync.md. The file is 75 KB and the repo bridge cannot rewrite a file that large in one call, and direct REST writes are refused. This report is kept here until the main log is merged. Prior history: content/logs/spotify-film-sync.md (latest section 2026-12-31).

## 2027-01-01 (scheduled run, ~18:41Z)
- Checked: full films on YouTube (content/metrics/latest.json, snapshot 2026-12-31 20:35Z). Yosemite 26DDUPfj3Nk ("Yosemite National Park: The Complete Story (Full Documentary)") became PUBLIC 2026-12-31 20:00:03Z. The 12-31 entry above recorded it as still private; that was out of date. It is a new full film missing from EN and ES. Grand Canyon 58XEQ2pWgXo: public since 2026-12-17, about 15 days past its YouTube release, not on EN or ES. Zion ugASzW14E9s: EN Published 2026-11-21; ES not posted. Yellowstone nEf7KCM5Ors: EN and ES done. Chiricahua LfoM0KAi8Yo: EN unconfirmed, no video assets. Parts excluded. The Yosemite release folder was not read this run (no upload was possible).
- Spotify duplicate check: spotify-stats run 53182681831 (2027-01-01 18:45Z, completed success). Both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes) still returned the Spotify Creators login page ("Welcome back | Email | Continue"). The rolling session copy from 2026-12-31 18:48Z was restored and saved again, with earliest expiry 2027-01-01. No episode lists could be read, so duplicates cannot be ruled out.
- Posted: NOTHING. spotify-upload was not dispatched for EN or ES. Posting without a verified duplicate check is not allowed. No ES files were built or committed.
- Run ids: spotify-stats 53019624402 (12-31, logged out); spotify-stats 53182681831 (01-01, logged out). No spotify-upload run. spotify-keepalive NOT_LOGGED_IN (I54) has not been retried here.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT since 2026-12-13 (still out at 2027-01-01 18:47Z). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. YOSEMITE FULL FILM (public 2026-12-31 20:00Z) is not on EN or ES. It is not yet overdue (the 3-day line is 2027-01-03 20:00Z). Next run, if the session works: verify yosemite-release/film assets, check duplicates, then spotify-upload EN and ES.
  3. GRAND CANYON FULL FILM OVERDUE on Spotify EN and ES: about 15 days past its YouTube release (2026-12-17), more than the 3-day line. Assets were verified on footage on 12-21. Once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  4. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date. Assets are on footage. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  5. CHIRICAHUA: no video release assets on footage; EN status unconfirmed. Owner decision needed.
- COMPASS: I30 updated 01-01.
- Commit attribution: Co-Authored-By Claude Sonnet 5.5 (per the scheduled prompt).

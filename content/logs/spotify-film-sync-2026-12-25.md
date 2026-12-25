# Spotify film sync — 2026-12-25 (scheduled run, 18:47Z)

This entry belongs in content/logs/spotify-film-sync.md. The run could not append there: the file is about 67 KB and the write path refused a full rewrite. Please merge it into that log.

- Checked: COMPASS I30 and the 12-21 asset check. Grand Canyon full film 58XEQ2pWgXo (public 2026-12-17 20:00Z) is still not on Spotify EN or ES, about 8 days past its YouTube release. Zion EN is already Published (run 44937536102); only Zion ES is outstanding. Yosemite 26DDUPfj3Nk was not re-checked.
- Duplicate check: spotify-stats run 51831605165 (2026-12-25 18:47Z, success) hit the Spotify Creators login page on both shows. No episode lists could be read.
- Posted: NOTHING. spotify-upload was not dispatched: duplicates cannot be ruled out and an upload would fail at the same login.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT (since 12-13). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. Grand Canyon full film is overdue on Spotify EN and ES (about 8 days past its YouTube release).
  3. Zion ES is overdue (public 2026-11-21 against the 2026-11-19 due date). Assets are on footage.
  4. Chiricahua and Yosemite: unchanged, see COMPASS I30.
- Run ids: spotify-stats 51831605165 (success, logged out). No spotify-upload run.
- COMPASS I30 was NOT updated in this run (the file is too large for the write path). Suggested addition to I30: "12-25: spotify-stats 51831605165 still logged out; nothing posted; Grand Canyon about 8 days past its YouTube release; Zion ES still overdue."

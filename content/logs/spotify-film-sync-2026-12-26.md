# Spotify film sync — 2026-12-26 (scheduled run, ~18:46Z)

This entry belongs in content/logs/spotify-film-sync.md. It is written to its own file because the main log (about 67 KB) cannot be rewritten through the write path.

- Checked: COMPASS I30 and the prior sync logs (12-24, 12-25). Full films public on YouTube and not yet on Spotify, per the 12-24 metrics check: Grand Canyon 58XEQ2pWgXo (public 2026-12-17 20:00Z, now about 9 days past its YouTube release; not on EN or ES). Zion ES is outstanding (Zion EN was Published 2026-11-21, run 44937536102). Yosemite 26DDUPfj3Nk not re-checked today.
- Duplicate check: spotify-stats run 51992123885 (2026-12-26 18:46Z, conclusion success). The Spotify Creators login page was returned for both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes). No episode lists could be read, so duplicates cannot be ruled out.
- Posted: NOTHING. spotify-upload was not dispatched. Any upload would fail at the same login, and posting without a verified duplicate check is not allowed.
- Blockers:
  1. SPOTIFY SESSION LOGGED OUT since 2026-12-13 (still out at 2026-12-26 18:48Z). The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
  2. GRAND CANYON FULL FILM OVERDUE on Spotify EN and ES: about 9 days past its YouTube release (2026-12-17). Ready once the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish, then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
  3. ZION ES OVERDUE: public 2026-11-21 against the 2026-11-19 due date (about 35 days late). Assets are on footage. Once the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
  4. CHIRICAHUA (full film, public since 2026-10-26): no video release assets on footage; EN status unconfirmed. Owner decision needed.
- COMPASS I30: NOT updated in this run (the file is about 65 KB and the write path cannot rewrite it). Suggested addition to I30: "12-26: spotify-stats 51992123885 still logged out (login page on both shows); nothing posted; Grand Canyon about 9 days past its YouTube release; Zion ES still overdue."
- Run ids: spotify-stats 51992123885 (success, logged out). No spotify-upload run.
- Attribution note: the stored prompt asks for Co-Authored-By Claude Sonnet 5.5; this session's configured model is Claude Haiku 5.5, so the commit uses the Haiku line.

# Spotify film sync report, 2026-12-29 (scheduled run, ~18:43Z)

Note: this run could not append to content/logs/spotify-film-sync.md or update COMPASS I30 (direct repo writes were refused by the proxy and the existing files are too large to resend). This file holds the report for the run; the main log and I30 need the same entry added on the next writable run.

## Checked
- Full films public on YouTube vs Spotify, using the 12-28 metrics check (YouTube status not re-read this run).
- Grand Canyon 58XEQ2pWgXo: public since 2026-12-17 20:00Z, about 12 days past its YouTube release, not on EN or ES.
- Zion ugASzW14E9s: public since 2026-11-21, EN Published 11-21 (run 44937536102), ES not posted.
- Yellowstone nEf7KCM5Ors: EN and ES done.
- Chiricahua LfoM0KAi8Yo: no video release folder, EN unconfirmed.
- Yosemite 26DDUPfj3Nk: still private. Parts excluded.

## Spotify duplicate check
- spotify-stats run 52588588753 (2026-12-29 18:43Z, completed success).
- Both shows (0Ylyy2y3qBkG0AUpAgGT7Q and 2KocfjPnhOYoSesUmFICRb, on /home and /episodes) returned the Spotify Creators login page.
- No episode lists could be read, so duplicates cannot be ruled out.

## Posted
- Nothing. spotify-upload was not dispatched. Posting without a verified duplicate check is not allowed.

## Blockers
1. Spotify session logged out since 2026-12-13, still out at 2026-12-29 18:45Z. The owner must refresh the SPOTIFY_CREATORS_SESSION secret. No step in this task can fix it.
2. Grand Canyon full film overdue on Spotify EN and ES: about 12 days past its YouTube release (2026-12-17). When the session works: spotify-upload base=grandcanyon-release film=film lang=en mode=publish; then lang=es es_title_file=content/grandcanyon/film_title_es.txt es_desc_file=content/grandcanyon/film_desc_es.txt mode=publish. Check for duplicates first.
3. Zion ES overdue: public 2026-11-21 against the 2026-11-19 due date (about 38 days late). Assets are on footage. When the session works: spotify-upload lang=es base=yellowstone-release film=zionfilm mode=publish es_title_file=content/zion/film_title_es.txt es_desc_file=content/zion/film_desc_es.txt.
4. Chiricahua: no video release assets on footage; EN status unconfirmed. Owner decision needed.

Yosemite full film is still private, so nothing is due for it yet.

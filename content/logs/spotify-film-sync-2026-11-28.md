# Spotify film sync — 2026-11-28 run

Note: this run's report is in its own file because content/logs/spotify-film-sync.md could not be safely rewritten through the bridge (its earlier 11-27 entry was also written through a clone). Earlier history stays in spotify-film-sync.md.

## Checked
- Full films public on YouTube: Yellowstone film nEf7KCM5Ors (EN + ES, done 11-17); Zion film ugASzW14E9s (EN done 11-21; ES blocked); Chiricahua LfoM0KAi8Yo (public since 10-26, no video release folder on the footage branch).
- No new full film is public that is missing from Spotify. No Zion-style Part episode is eligible (Parts are excluded).
- Footage branch, yellowstone-release/zionfilm (GitHub API, ref footage, read-only): still NO film_es.m4a. Files present: chapters.txt, desc_long.txt, film_cuts.json, meta_0_long.json, thumb.jpg, zion_film.en/es/pt.srt, zion_film_final.mp4.part00-part13, .sha256.
- No zion-release/ or chiricahua-release/ release folder exists.

## Spotify duplicate check
- spotify-stats run 46177598945 (success, dispatched 18:45Z, log read).
- EN show 5K5ZytGhBYz2xJ8Iwvf8ss: latest episode "Zion National Park: The Complete Story (Full Documentary)", Published Nov 21, 2026. The Yellowstone film was Published Nov 17 (earlier runs). The Chiricahua EN status is NOT visible in this log (the EN episode table was not printed); a Chiricahua EN poll line is truncated, so it is unconfirmed.
- ES show 0Ylyy2y3qBkG0AUpAgGT7Q: Yellowstone film Published 11/17/26 (video); Chiricahua Published 10/27/26 (audio only). No Zion film.

## Posted
- Nothing. EN: Zion film already Published. ES: blocked, no film_es.m4a, so no Spanish title/desc files were written and spotify-upload was not dispatched (per the rule: post nothing for ES, log the blocker).

## Blockers / overdue
1. ZION ES (OVERDUE): the film went public on YouTube 2026-11-21 (due 2026-11-19), so the ES sync is more than 3 days overdue. Needed: film_es.m4a in yellowstone-release/zionfilm on the footage branch. Then: write content/zion/... film_title_es.txt and film_desc_es.txt (model: content/yellowstone/), commit, and dispatch spotify-upload lang=es, base=yellowstone-release, film=zionfilm, mode=publish.
2. CHIRICAHUA (full film, public since 2026-10-26): ES has audio only; EN not confirmed from the stats log; no video release folder on the footage branch, so it cannot be posted from here. Owner decision needed: confirm where its video assets are and whether to post it on both shows.

## Run ids
- spotify-stats 46177598945 (success).

## COMPASS I30 / I32
- Not edited in this run: COMPASS.md (43 KB) cannot be patched through the social bridge (only full-file rewrite is available). Suggested row update: I30 — Zion film EN 11-21 (run 44937536102); ES blocked pending film_es.m4a (checked 11-28); Chiricahua EN unconfirmed + no video assets (owner decision). I32 — still open, overdue; checked 11-28, film_es.m4a absent.

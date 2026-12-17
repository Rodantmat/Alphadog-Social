# Yosemite series: Chrome blockers (2026-12-17)

Method: owner's real Chrome (Claude in Chrome, one tab group). Studio and Spotify Creators sessions were active; no login expired.

## ES/PT audio tracks (YouTube Studio)
- All four videos (P1 7DlePjGTv80, P2 p2HPcGsLNyQ, P3 2dYBfdbyqs4, film 26DDUPfj3Nk) have ES + PT audio uploaded and saved (Atualizar).
- The first pass used the ~192 kbps built files. Studio returned "Falha no processamento" on P1 and the film. Re-encoded at 80 kbps stereo 48 kHz (same lesson as Zion/Grand Canyon) and replaced the failed or processing audio rows (my own audio-track rows only; no videos or drafts deleted).
- 80k files: footage branch `audio-tracks/<id>_{es,pt}_80k.m4a` (commit 8671ca6) and `yosemite-release/film/film_{es,pt}_yt80k.m4a`.
- Status at the end of the session: all 8 rows "Processando… 95%" or "Processando…" (no failures). Re-check later; if any fails, retry at 96k.

## End screens
- P1 -> Part 2, P2 -> Part 3, P3 -> Yosemite film, film -> Grand Canyon film (58XEQ2pWgXo). Last 20 s each. All saved. Studio shows end screens only once videos are public.

## Spotify (EN show 5K5ZytGhBYz2xJ8Iwvf8ss, ES show 0Ylyy2y3qBkG0AUpAgGT7Q)
- Built via spotify-build-chrome run 50184039159 (base=yosemite-release, film=film, name=yofilm, lang=en,es). Parts in footage `spotify-out/`.
- EN episode scheduled 12/31/2026 3:00 PM GMT-5 (= 20:00Z, when the YouTube film goes public).
- ES episode scheduled 12/31/2026 6:43 PM GMT-5 (the time fields did not take; it is still after the film goes public; adjust in Spotify if exact time matters).
- The description editor needed the HTML-toggle method (set textarea, then toggle off). One stray "Untitled" draft from an earlier wizard crash was reused for EN. No drafts deleted.
- Publish times of the YouTube videos were not changed.

## Cleanup
- /tmp/r2 and /mnt/user-data/uploads/* removed; scratchpad work dirs removed.

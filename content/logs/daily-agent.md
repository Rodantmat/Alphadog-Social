# Daily catch-up agent log (newest last)

Each run processes every day after LAST_OK_DATE through today. A day is only marked OK when every step passed.

## 2026-12-09 (seeded manually)
- Shorts -> film links: all 21 Shorts published since 2026-11-29 linked through the owner's Chrome (Studio cloud login still dead; yt-link cloud job fails with status login).
- scripts/yt_studio_link.py now resolves the film from youtu.be/<id> (Zion + Grand Canyon formats).
- Metrics baseline (12-08): subs 45, 28-day views 36.1K, total watch hours 207.5, qualified long-form hours 84, Spotify 74 plays (EN).
- Open blockers: Studio cloud login dead (yt-link, yt-audio-track); Spotify Creators session dead; Zion film ES audio and Zion Part 1 (30zzYRt_Mgk) es/pt dubs never built; Chiricahua film Spotify assets missing (owner decision).

LAST_OK_DATE=2026-12-09

## 2026-12-10 (manual, PC runner)
- Zion Part 3 (30zzYRt_Mgk) ES+PT dub tracks and Zion film (ugASzW14E9s) ES+PT dub tracks uploaded via persistent PC Chrome profile; Studio shows "Processing". Recorded in audio_tracks.json.
- Zion film description chapter labels fixed on YouTube (were Yellowstone part names); script scripts/zion_film_build.py fixed. QA-analyzer rule to add: chapter part names must match the film's own parts.
- 21:23 PT daily agent: no log commit seen yet at 21:45 PT check-in.
- 2026-12-10 06:25Z: Grand Canyon ES/PT narration (content/grandcanyon/p{1,2,3}_segments_{es,pt}.json) built; dubs via scripts/gc_dub.py pushed to footage audio-tracks/ (scoizFsVLp8 p1, tVb-NHcaKPk p2, rM0Lx2rsEOA p3). PC job runner had died (stalled since 19:35 PT); restarted by Claude via File Explorer at 22:29 PT.
- 06:30-06:42Z: all 6 GC ES/PT audio tracks uploaded via PC runner (run_gc_audio1.bat), all "published"/Processing; recorded in audio_tracks.json (commit 442a4bb).
- Spotify: Zion film ES episode published on the Spanish show (0Ylyy2y3qBkG0AUpAgGT7Q), "Parque Nacional Zion: la historia completa (documental completo)", 33:54. Upload route: PC runner served the m4a on localhost:8765 (run_serve1.bat), owner's Chrome fetched it into the Spotify wizard. Spanish description is short (no chapter list yet).
- Open: Zion film EN on Spotify not checked; Chiricahua EN on Spotify; daily agent 21:23 run no log (fix prompt GC mapping scoizFsVLp8=p1, tVb-NHcaKPk=p2, rM0Lx2rsEOA=p3); footage zionfilm desc_long.txt part names; QA rule; make runner auto-start at logon.

### 2026-12-10 afternoon/evening: YouTube "Falha no processamento" retries
- Studio flagged some dub tracks "Falha no processamento": tVb pt, rM0 pt, ugAS es+pt (50 MB originals). The upload script treats any existing row (even failed) as "already", so failed rows must be deleted in Studio first, then re-uploaded.
- Fixes: tVb pt re-upload -> Publicado (18:07Z). Zion film ES re-encoded 80k (~21 MB) -> Publicado (19:16Z). Grand Canyon p3 PT failed 2x; re-encoded 128k -1 dB (9 MB) -> Publicado (20:39Z).
- Zion film PT (ugASzW14E9s) FAILED 4 times (original, 80k x2, 96k -1.5 dB). Final state 21:33Z: "Falha no processamento". Left missing; failed row still in Studio (must be deleted before any retry). Next try for the daily agent: delete the failed row, re-encode PT at 128k with the film split or a different voice-render, or try a mono 64k file; if it fails again, leave and note.
- Cause unknown (files decode clean, ES same length passes): looks intermittent/server-side. Lesson: delete failed row first; large ES/PT files are more likely to fail, re-encode lower bitrate.
- audio_tracks.json corrected with true times (commits 9790c68, a5b0062).
- Metrics 12-10: subs 45, 28d views 38.1K, 28d watch hours 212.6, qualified long-form hours 88; Spotify EN 83 all-time plays, 0 followers.

LAST_OK_DATE=2026-12-09

RUN START 2026-12-10 (scheduled catch-up agent, 21:26 PT)

### Daily agent run 2026-12-10 21:26-21:35 PT (day NOT marked OK)
1. POSTS: all 12-10 PT queue items done (st22 IG/FB story, gs22 IG/FB reel, gs23 IG/FB reel, st23 IG/FB story); latest YT Shorts public 12-10 20:00Z and 12-11 01:00Z; TikTok latest 12-11 03:01Z. Queue ends 2026-12-11 19:00Z (st24 pending) = under 5 days ahead -> ALERT.
2. SHORTS -> FILM LINKS: BLOCKED. Folder D:\_Organizer not connected to the session; folder access prompt unanswered (unattended). Not run. Cloud yt-link run 48699410639 failed 02:36Z (known Studio login-dead). Metrics-daily refreshed 05:27Z.
3. AUDIO/SPOTIFY: not attempted (needs PC runner). Zion film PT still failing; no new films.
4. METRICS (05:27Z refresh): subs 45; channel views 43,707 total, 103 videos; analytics_by_video sum 42,574 views / 243.4 hours (per-video analytics window, not the Studio 28d figure); IG followers 168 (131 media); FB followers 151; qualified long-form hours and Spotify plays need Studio/Spotify (not read).
5. HEALTH: only failure in last 24h is yt-link (login dead); other runs success.

LAST_OK_DATE=2026-12-09

# Longs audit 2026-12-17 (read-only)

Sources: content/metrics/latest.json (2026-12-16 21:49Z), content/published/audio_tracks.json, content/social_queue.json, content/tiktok_backlog.json, logs/spotify-film-sync.md (to 12-16), COMPASS, next_park_decision.md. Chapters, end cards, description CTA, pinned comment and playlist are NOT in any repo file or metrics: unverified here (need yt-video-detail run per id).
Dubs planned: ES + PT audio tracks on every long (audio_tracks.json has both for every long id). Spotify: full films only, EN + ES.

## Table (queue counts = items queued/posted in social_queue.json / tiktok_backlog.json; YT Shorts mirror the IG queue, no per-park YT Shorts count exists in metrics)

| Long | YT id | Published (UTC) | Slot | YT EN | YT dub ES / PT | Spotify EN | Spotify ES | Shorts (IG/FB queue ~ YT) | Stories | TikTok | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chiricahua film | LfoM0KAi8Yo | 10-26 | single film | public 25:12 | ES already / PT already | unconfirmed (draft only seen 11-19) | audio-only, Published 10-27 | 3 (+spotify promo 1) | 0 | 3 drafts | no parts by design; Spotify EN unconfirmed; ES is audio not video |
| Yellowstone P1 "What's Really Under Yellowstone?" | -vkXqMrSljM | 10-30 | P1 | public | ES/PT "Processando..." (10-29/30, never re-verified) | n/a | n/a | 10 (ch1) | 7 (+23 generic) | in 11 ys items | dub status stale |
| Yellowstone P2 "When the Cavalry Guarded the Geysers" | P99Gu3GCZVw | 11-01 | P2 | public | ES/PT "Processando..." | n/a | n/a | 10 | 0 | in ys set | dub stale; no Stories |
| Yellowstone P3 "13 Days in Yellowstone: The Nez Perce, 1877" | jbZbPS173wc | 11-03 | P3 | public | ES/PT "Processando..." | n/a | n/a | 10 | 0 | in ys set | dub stale; no Stories |
| Yellowstone film | nEf7KCM5Ors | 11-05 | FILM | public 34:56 | ES/PT "Processando..." | Published 11-17 | Published 11-17 | 0 film-specific | 0 | 0 | dub stale; no film Shorts |
| Zion P1 "Zion's Deadliest Day" | Hlr80lyDlwA | 11-08 | P1 | public | ES/PT "Processando..." | n/a | n/a | 9 | 0 | 9 | dub stale; no Stories |
| Zion P2 "The Day the Mountain Fell" | 1KUANk1uGtU | 11-12 | P2 | public | ES/PT "Processando..." | n/a | n/a | 10 | 0 | 10 | dub stale; no Stories |
| Zion P3 "The Impossible Tunnel" | 30zzYRt_Mgk | 11-20 | P3 (plan 11-15, 5 d late) | public | ES Publicado / PT Publicado | n/a | n/a | 11 | 9 | 11 | none |
| Zion film "The Complete Story (Full Documentary)" | ugASzW14E9s | 11-21 (plan 11-19) | FILM | public 33:54 | ES Publicado (80k re-encode) / PT FAILED (4 uploads, failed row still in Studio) | Published 11-21 | MISSING (no film_es.m4a) | 0 film Shorts | 0 | 0 | PT dub failed; Spotify ES missing 27 d; no film Shorts/Stories/TikTok (I33) |
| Zion P4-P8 | none | n/a | Shorts/Stories batches only, NOT longs (zion_p4..p8 = 5/5/3/10/6 Shorts) | | | | | | | | none (no long exists) |
| Grand Canyon P1 "Ten Men, Four Boats..." | scoizFsVLp8 | 12-02 | P1 | public | ES Publicado / PT Publicado (12-10) | n/a | n/a | 7 | 7 | 7 | none |
| Grand Canyon P2 "The People Who Were Already Home..." | tVb-NHcaKPk | 12-02 (same day as P1; no gap) | P2 | public | ES Publicado / PT Publicado | n/a | n/a | 4 (plan 7) | 4 (plan 7) | 4 (plan 7) | 3 Shorts + 3 Stories short of plan |
| Grand Canyon P3 "Two Airliners, a Dam..." | rM0Lx2rsEOA | 12-05 | P3 | public | ES Publicado / PT Publicado | n/a | n/a | 3 (plan 7) | 4 (plan 7) | 3 (plan 7) | 4 Shorts + 3 Stories + 4 TikTok short of plan |
| Grand Canyon FULL FILM | none | not built | FILM | MISSING | MISSING | MISSING | MISSING | 0 | 0 | 0 | no film exists; grandcanyon-release has p1-p3 only |

## Consistency findings
- Sequence P1, P2, P3, film held for Yellowstone and Zion. Grand Canyon: P1+P2 same day, film absent (15 d after P1).
- Titles are not one pattern: Yellowstone/Zion parts are hook titles with no "Part N"; Grand Canyon parts all use "The Grand Canyon: ..." prefix; film titles differ per park ("All Three Parts in One Film: ...", "The Complete Story (Full Documentary)", Chiricahua "The Strange History of ...").
- Film Shorts: zero for Yellowstone, Zion and GC films (COMPASS I33 open since 11-21).
- Short counts per part: Yellowstone 10, Zion 9-11, GC 7/4/3 (decreasing). Stories only P1 Yellowstone, Zion P3, GC all parts.
- Chapters/end cards/CTA/pinned comment/playlist/related-video: not verifiable from repo. yt-link 12-17 pass: ALREADY 83, LINKED 10, NODESC 4, MATCHES=0 1, NOSAVE 1, 5 unreported (Shorts to parts, not films).
- Spotify session logged out as of 12-13 (SPOTIFY_CREATORS_SESSION invalid): blocks every Spotify action.

## Gaps and the action to close each
1. Grand Canyon full film missing: gc-build.yml (film concat) then yt-publish.yml (footage_dir grandcanyon-release/film), yt-film.yml / yt-thumb.yml / yt-endscreen.yml, then yt-audio-track.yml (ES, PT).
2. Zion film PT dub failed: yt-audio-track.yml (lang pt, id ugASzW14E9s; delete failed Studio row first; lower bitrate, re-encode as done for ES).
3. Zion film Spotify ES: build film_es.m4a (tts.yml / zion_p3_dub-style dub into yellowstone-release/zionfilm), write content/zion/film_title_es.txt + film_desc_es.txt, refresh SPOTIFY_CREATORS_SESSION (spotify-keepalive.yml / owner), then spotify-upload.yml (lang=es, base=yellowstone-release, film=zionfilm, mode=publish), verify with spotify-stats.yml.
4. Spotify for the GC film (EN then ES) after gap 1: spotify-upload.yml lang=en then es; Chiricahua Spotify EN unconfirmed: spotify-stats.yml then spotify-upload if absent (needs video assets, none on footage branch).
5. Yellowstone P1-3, film, Zion P1/P2 dub status stale ("Processando..."): re-check with yt-video-detail.yml / yt-probe.yml; re-run yt-audio-track.yml if absent.
6. GC P2/P3 Shorts/Stories/TikTok shortfall to 7+7+7 each: gc-shorts.yml (gen_shorts_gc.py), gc_pack.py --queue, social-post.yml / buffer-post.yml.
7. Film Shorts for Yellowstone, Zion, GC films (none exist): new batch via gc-shorts.yml / zion-film.yml style builds, then social-post.yml, yt-link.yml.
8. Stories missing for Yellowstone P2/P3, Zion P1/P2: only if owner wants parity (not rebuilt retroactively per already-posted rule).
9. Title/CTA pattern unification, chapters, pinned comment, playlist verification: yt-video-detail.yml read first, then yt-settitle.yml / yt-desc-replace.yml / yt-followup.yml; changes to published items need owner OK.

## Planned sequence after Grand Canyon
Per next_park_decision.md (2026-12-17): 1) Grand Teton NP, 3 parts + full film (P1 Teton Range and Jenny Lake, P2 Jackson Hole wildlife and rivers, P3 People of the valley), 7 Shorts + 7 Stories per part, ready ~January, premiere before Apr-May search ramp; 2) Badlands + Black Hills next batch; Pikes Peak = Shorts-only. COMPASS still says "Yosemite" next, but Yosemite has no own footage so it is excluded (fails own-clips gate).

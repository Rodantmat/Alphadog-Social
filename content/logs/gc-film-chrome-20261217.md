# GC film 58XEQ2pWgXo, Chrome pass 2026-12-17

## Done
- Public: Studio shows visibility Publico (scheduled 20:00Z went live).
- ES + PT audio tracks added in Studio (80k files audio-tracks/58XEQ2pWgXo_es.m4a, _pt.m4a). Both reached "Publicado" (no 96k retry needed). Lesson: in the language dialog, after the audio dialog "Publicar" you MUST also click "Atualizar" (top right) or nothing is saved; the Audio "Adicionar" button is only inside the language row dialog (click the language name), not in the table cell.
- End screen: 1 video element (Zion film ugASzW14E9s, 28:32-28:52) saved in Editor > Tela final.
- Spotify EN (show 5K5ZytGhBYz2xJ8Iwvf8ss): episode "Grand Canyon National Park: The Complete Story (Full Documentary)" Published 12/17/26, Video 28:52.
- Spotify ES (show 0Ylyy2y3qBkG0AUpAgGT7Q): "Parque Nacional del Gran Canon: la historia completa (documental completo)" Published 12/17/26, Video 28:52. No drafts deleted; old EN drafts untouched.
- New workflow spotify-build-chrome.yml (run 50147501193): 720p films (en original audio, es dub muxed) split in 90 MB parts at footage:spotify-out/spotify_gcfilm_{en,es}.mp4.partNN (+ .sha16). Browser assembles parts into a File and sets it on the wizard file input.
- Credits comment: yt-followup cron (:17) had not run; dispatched manually 20:35Z, run 50151754366 posted the comment (8224 chars) and a reply (2613 chars) at 20:36Z (about 30 min after go-live); pending file consumed. Studio comments list showed none right after (lag); pin status unverifiable via API.
- Zion film PT dub (ugASzW14E9s): Studio shows ES and PT audio both "Publicado" already; no manual upload needed.

## Remaining
- Confirm the credits comment is visible/pinned on the watch page.
- GC Shorts/Stories/TikToks still blocked by footage (see gc-film-20261217.md).

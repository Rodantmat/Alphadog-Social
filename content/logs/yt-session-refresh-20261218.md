# YT Studio session refresh attempt, 2026-12-17 (PT) / 12-18

Status: NOT refreshed. Stopped by design; nothing changed, no secrets touched or printed.

## Documented routes found
1. Cloud (yt-link.yml, yt-audio-track, yt-endscreen, ...): GitHub secrets YT_STUDIO_SESSION (Cookie-Editor JSON export on studio.youtube.com) and YT_GOOGLE_SESSION (export on accounts.google.com). Source: scripts/yt_studio_session.py header, yt-studio-keepalive.yml header, COMPASS I17. The rolling copy content/private/yt_studio_session.enc is keyed by SHA-256 of both secrets, so a new export in either secret wins automatically. Documented owner action: re-export both with Cookie-Editor and save to the two secrets.
2. PC route: scripts/yt_studio_session_pc.py drives the dedicated signed-in Chrome profile (D:\_Organizer\yt_profile, port 9333); jobs are .bat files in D:\_Organizer picked up by the PC job runner ("Start organizer runner.bat"). It needs no cookie secrets. Used successfully 12-11 (yt_run_20261211_0935) and 12-17 (yt_run_20261216_2120: ALREADY 83, LINKED 10, NODESC 4, MATCHES=0 1, NOSAVE 1; 5 of 104 ids not reported; see yt-link-20261217.md).

## Why the cloud refresh was not done
- Exporting the Google/Studio cookies means HttpOnly session credentials of the owner's Google account pass through the session transcript, then must be written into repo secrets. No secret-write path exists for these two secrets: yt-auth.yml/SECRETS_WRITER_TOKEN only writes YT_REFRESH_TOKEN, and the sandbox has no valid GitHub token and the proxy blocks the Actions secrets API.
- The keepalive schedule was disabled 2026-10-29 because repeated datacenter sign-ins risk Google challenges.

## What is needed
- Owner: Cookie-Editor JSON export on studio.youtube.com -> secret YT_STUDIO_SESSION, and on accounts.google.com -> YT_GOOGLE_SESSION (repo Rodantmat/Alphadog-Social). Then dispatch yt-link (VIDEO_IDS auto).
- Or, without the secrets: run the PC runner (yt_run bat for the Yosemite / Yellowstone P2/P3 / Grand Canyon Short ids not reported 12-17); needs the runner started on the PC.

## Verification not done
yt-link was not run (it would fail with "status: login"); Yosemite, Yellowstone P2/P3 and Grand Canyon linking is unverified. The 12-17 PC pass left 5 ids unreported and NODESC/NOSAVE/MATCHES=0 follow-ups.

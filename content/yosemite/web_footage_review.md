# Yosemite web footage review (collector run 50130374291, label yosemite1, 2026-12-17)

Sources probed: Wikimedia Commons (6,404 candidate titles, 252 categories walked), NPS pages, archive.org (NPS, Prelinger, public domain), LoC. Commons returned 0 HD video files (license/topic/resolution filters); no Yosemite video of usable licence there.

Kept video (all NPS, public domain, 2009 "Yosemite Stock Footage" + NPS Study-the-Scientist series, archive.org licence mark Public Domain 1.0):

| file | content | length | res | verdict |
|---|---|---|---|---|
| video/nps_1e07a6b330.mp4 | NPS scenic reel (valley, falls, Half Dome, El Cap, Glacier Point, sequoias, Tioga Road) | 240 s | 1280x720 | USED (pool A_* windows) |
| video/nps_e5831d3895.mp4 | NPS "Yosemite Stock Footage (2009)" (valley, falls, bear, coyotes, meadow, flowers, sequoias) | 196 s | 1280x720 | USED (pool B_* windows) |
| video/archive_526654cc1c.mp4 | Study the Scientist: Historical Architect (ranger interview, Ahwahnee interiors) | 167 s | 1280x720 | rejected: talking head |
| video/archive_dd516100d5.mp4 | Study the Scientist: Hydrologist (ranger interview) | 201 s | 1280x720 | rejected: talking head |

Not kept (size guard >60 MB, deleted by the workflow): 1080p copies of the two scenic reels, and the long NPS videos (1,394 s, 1,406 s). Rejected at download: 32 sub-HD / vertical archive.org candidates (home movies, 1920-1960 films: 240p-480p).

Images (60, from the earlier yosemite1 collect, index in web_images_index.json): Commons CC0 / CC BY / CC BY-SA / public domain plus 6 LoC items. Not used: Dome of the Rock (junk), St Petersburg cathedral (junk), USGS-style trail maps.

Supply for Part 1: 436 s distinct HD web video + 237 s own horizontal (bear, Tioga Road) + 83 own vertical proxies. Gate (V53: web+own_h >= 45%, stills <= 20%, own vertical <= 12%) is checked by gen_plan_yo.py at build.

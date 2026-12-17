# Grand Teton film series log 2026-12-17
- 17:00Z read pipeline docs; no gc-film-20261217.md log exists yet (gc-film workflow runs 50106251445 done, 50107172920 in progress at start) - no Teton slot set yet, release must follow GC full film.
- factcheck.md written (content/granteton/factcheck.md, sources NPS/USGS/Rockefeller Archive/govinfo/NARA).
- Catalog finding: footage branch granteton1 is NOT Teton: 9 of 13 videos are NASA Titan renders (reject). grandteton1 HD usable: commons_82d2b2082a (NPS Berry Fire 720p 60 s), commons_7b814124ae (PeakNav 3D orbit 1080p 36 s, CC BY-SA 4.0, credit Upabjojr), archive_219082bada (NPS Academy 720p 60 s, PDM). Archive items are 480p (reject for film). Real HD Teton web supply = ~3 clips/156 s, too thin for V53 (web+drone >=45%).
- Own: 11 vertical proxies (157 s) in content/granteton/own/clips; vertical cap 12% = ~70 s of a 10 min film.
- Dispatched collect-media label granteton2 (run 50109132329; NPS grte videos pages, commons cats, archive.org dl 4/q, LoC; max_video 25 max_img 60).
- p1_segments.json written (31 segs, 1169 words ~8.3 min). Scripts: gen_plan_gt.py build_gt.py gt_release.py, workflow gt-p1-build.yml (dirs granteton1 granteton2 grandteton1).
- BLOCKER found + fixed: tts.yml failed (runs 50110333159, 50111601962): torch 2.16 breaks kokoro import (torch.jit.script missing). Pinned torch==2.15.0 (last good 12-10) + empty-output guard. Re-run 50112556593.
- Disk: / 252G, 31G used, 12G free at 17:30Z.

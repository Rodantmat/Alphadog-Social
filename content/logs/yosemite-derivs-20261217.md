# Yosemite derivatives: Part 2, Part 3, full film (2026-12-17)

Built: 3 videos x (7 Shorts + 7 Stories with audio) = 42 videos, plus 21 TikTok (the 21 Shorts reused). Workflow yo-shorts.yml (parts p2, p3, p4); final successful runs 50183825193 / 50183832505 / 50183838415 on commit 81e42be. Media on footage branch yellowstone-shorts/yosemite2, yosemite3, yosemite4 (yo_pN_yosNN.mp4 shorts, yo_pN_yotNN.mp4 stories).

Gates, all passing in CI for every part (none relaxed): own_mix_qa, xvideo_dup_qa (V52, specs p1-p4 together), motion_qa, color_mix_qa. First shot is an own D: clip; stills <= clips. CTA: every Short/Story points to the full YouTube film (p2 p2HPcGsLNyQ, p3 2dYBfdbyqs4, film 26DDUPfj3Nk).

Fixes along the way: scene lengths snap to caption bounds so window need = real scene length + 0.4 (earlier "clip too short" failures); windows containing internal source cuts (yosemitetunnel clips) are skipped in the generator (motion_qa hard-cut on yot18).

Footage: 85 vertical own clips (2 new tail proxies via PC job: subdome, vernalfall; two tiogaroad tails rejected, dark/letterboxed). 194 windows total (51 from P1). New Commons stills via yosemite-stills.yml (labels yosemite4, yosemite5), CC/PD with credits in specs.

Queue (append only): 21 reels x IG+FB from 2027-01-10T01:00Z, 21 stories x IG+FB from 2027-01-09T19:00Z, 21 TikTok backlog entries. Queue now ends 2027-01-20 (lead well over 5 days). Posted items untouched.

Blockers (inherited): YouTube Studio login expired (ES/PT audio tracks, endscreens); Spotify Creators login expired. A yt-link run failed (unrelated). A safety check blocked `git rebase --abort` in the shared clone /home/claude/alphadog-social; I used a fresh clone instead.

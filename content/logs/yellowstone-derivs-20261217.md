# Yellowstone derivatives + longs credits 2026-12-17

## Job 1: credits comments (posted)
- Built per-video credit text from plan tokens + footage-branch media index metadata (author, license, link to original file): Grand Canyon P1/P2/P3 from grandcanyon-release/*/plan(.txt) + grandcanyon*/index.json (sets match the earlier timeline-based lists exactly: 35/39/44 web items, plus own-footage spot list); Zion P3 from yellowstone-media/zion3/index.json (82 items, 13 CC BY / CC BY-SA credited by author + license + link; old header wrongly said "all public domain", fixed); Zion film = Part 1 + Part 2 (posted credit texts) + Part 3, 168 items.
- Queued via content/pending/comment_<id>.json + ctext_<id>.txt, dispatched yt-followup: posted on 30zzYRt_Mgk (4 comments), ugASzW14E9s (6), scoizFsVLp8 (2), tVb-NHcaKPk (2), rM0Lx2rsEOA (2). Queue files removed right after (the bot's own cleanup push lost a race; removed manually before the next hourly cron, no duplicates).
- Pinning is not possible through the API: owner pins the first comment of each video in Studio.
- Files: content/pending/credits_{zion_p3,zion_film,gc_p1,gc_p2,gc_p3}.txt

## Job 2: Yellowstone P2 / P3 Stories + Shorts
- Own clips: PC job aa_pcproxy_yellowstone_20261217.bat (pcproxy_ys.py, ys_list.json: 60 portrait clips >=8 s picked from footage_inventory_usable.json, Yellowstone trip folder, Rodo + Jessi, Teton spots excluded) -> D:\_Organizer\proxies\yellowstone\v (manifest.json). Sandbox QA: 6 duplicate clusters, 17 rejects (dashcam/windshield, selfies, RV interior, Moose = Grand Teton) -> 38 clips trimmed to 20 s, 128 MB, committed to content/yellowstone/own/clips.
- Narration: the films' own segment audio (yellowstone-ch2/ch3-narration + fix1/fix2 audio on footage), captions from ch2/ch3 segment text (+ fixes), pronunciation brackets stripped.
- Spec: content/yellowstone/tools/gen_shorts_ys.py -> shorts_y2_spec.json, shorts_y3_spec.json (7 Shorts + 7 Stories per part, first shot own clip, 1 still per item, one clip per spot per video, max 3 windows per clip); CTA end card = matching part thumbnail, comment/caption link to P99Gu3GCZVw (P2) / jbZbPS173wc (P3).
- Workflow: .github/workflows/yellowstone-ys23-shorts.yml (gates: own_mix_qa, xvideo_dup_qa, motion_qa, color_mix_qa, reels_distinct_gate vs existing Yellowstone Shorts) -> footage yellowstone-shorts/ys23.
- Pack: content/yellowstone/tools/ys_pack.py (metas, queue). Slots: Shorts from 12-22 20:00Z (2/day), Stories from 12-23 02:00Z (2/day), P2/P3 alternating.

## Result (final)
- Built 28/28 (Yellowstone P2: 7 Shorts + 7 Stories; P3: 7 Shorts + 7 Stories), all with narration from the film segments, own clip as first shot, CTA end card to the matching part. Shorts 15.7-29.5 s (four over 30 s were cut to one segment each), stories 9-25 s.
- Gates passed on run 50161539577: own_mix_qa, xvideo_dup_qa (incl. Zion/GC specs), motion_qa, color_mix_qa, reels_distinct_gate (V45) vs existing Yellowstone Shorts ch1/ch2/ch3.
- Fixes along the way: source-clip internal hard cuts avoided (own/clip_cuts.json), static own clips kept out of hook-overlay scenes (clip_motion.json), pale clips kept out of stories/covers (clip_sat.json), long stories get 4 scenes, y3t1 still swapped (look-alike vs ch3_y5), y3t1/y2t5 duplicate pictures resolved earlier.
- Media on footage branch yellowstone-shorts/ys23 (28 mp4 + 14 metas).
- Queue: GC derivatives had since been queued up to 2027-01-02, so the slots were moved after them. IG/FB Reels 2027-01-03 01:00Z .. 2027-01-09 20:00Z (alternating 01:00Z/20:00Z), IG/FB Stories 2027-01-02 19:00Z .. 2027-01-09 02:00Z (02:00Z/19:00Z). social_queue 476 -> 532 entries (+56), tiktok_backlog 111 -> 125 (+14 Shorts; TikTok due = slot +2h/+4h). No V52/V53 holds touched.
- YouTube: 14 Shorts uploaded private with publish_at 2027-01-03 .. 2027-01-09 (yt-publish-list run 50165586165). Comments stay pending while private.
- Notes: 38 own proxies come mostly from Jessi's folder (Yellowstone 2021-10). Credit comments for the longs must be pinned manually in Studio.

# QA rules added 2026-11-20 (Zion Part 3)
- Title/overlay text must fit the frame (thumbnail title was clipped at the right edge: auto-fit text width; check any text bbox <= width-120).
- Plan stills per segment against the real picture content (contact sheet), never blind assignment (culvert photos over the tunnel cold open).
- Repetition gate: each picture <=2 uses (important historical <=3), <=3 different repeated pictures per video; Shorts/Stories use pictures disjoint from each other.
- Captions must not split on abbreviations (St., Mr., Dr.).
- Every Short/Story must carry an audio stream; end card to the full film is phone-safe.

## 2026-11-22 — text glyph defect (owner screenshot of IG Story)
- Never use ffmpeg drawtext with multi-line text (textfile/newlines render as tofu boxes). All hook/caption/end-card text is drawn with PIL into PNG overlays; ffmpeg only overlays them.
- Every rendered Short/Story must be checked on real frames (t=2 s and t=6 s minimum) before queueing: no tofu boxes, no clipped text, no black scan borders (stills are pre-cropped 4.5% per side).
- Safe area for 1080x1920: hook below y=288, captions end at y<=1440 (asserted in build_shorts_p3.py), no text in outer 108 px side margins.
- Long caption sentences are split at commas/conjunctions to <=95 chars; never a 6+ line box.
- Fixing a scheduled YouTube Short = upload the new one with the same publish_at (yt-p3-replace.yml), keep old private with publishAt cleared, drop old queued comment. Verify with yt-delete mode=list that old ones show publishAt None.

## 2026-11-25 Shorts length rule (data-driven)
- Zion-era public Shorts >=48 h old (n=22): <30 s median 986 views, 73% avg viewed; 30-40 s median 576, 60%; 40-60 s n=1. The three Part 3 Shorts at 40-47 s earned 159 / 0 / 0 views on YouTube.
- Rule: every new Short is 24-30 s (about 45-55 spoken words incl. hook), a numeric or object hook in the first line, and an end card. Stories 15-25 s. A Short over 32 s must be cut before queueing (QA analyzer: length gate).
- Replacement procedure now carries the queued link comment over to the new video (yt-p3-replace / yt-p4-replace).

## 2026-11-25 Motion & cadence standard (research-grounded, see content/channel/RESEARCH_2026-11-25.md)
- Builds use MOTION=2: sub-pixel float crops (no integer stair-step), smoothstep ease, push-in/pull-out toward the picture's detail centroid, 0.5 s dissolves between scenes (never a hard cut), scene cuts land on narration-segment starts, per-image `focus` override in the spec when the subject is text/sign.
- A scene is 4-5 s: >=5 distinct pictures per 30 s Short, >=4 per Story where material allows; a picture matching the sentence on screen (cut at the segment that names it).
- tools/motion_qa.py is a build gate: hard cut, freeze >1.2 s => the build fails before commit.
- Template risk (YouTube July 2026 inauthentic-content clarification): vary hook formula/structure across a series, one story arc per video, every claim sourced in the factcheck file, keep synthetic disclosure on.
- V50 (2026-11-26, owner): every Short/Story/documentary mixes the owner's own D: video clips with archival/outside material; copy the early successful (Chiricahua sh1-sh3) structure: hook, 6-9 shots each starting on the phrase it illustrates, mostly moving clips, gold numbers/names in captions, end card = FULL film thumbnail. Enforced by own_mix_qa.py in the build workflow (first scene own, >=40% own scenes, >=1 own clip per Short, no clip window reused, still:clip <= 1.5:1).

- V51 (2026-11-27, owner: "overdose of black and white ... diversify"): no Short may be >40% grayscale frames; the first frame (the grid cover) must be colour; batches must mix colour archival/modern/own clips. Enforced by content/zion/tools/color_mix_qa.py in the zion-p3..p6 build workflows. P3/P4/P5 queued grayscale-heavy items rebuilt (z3s1-6, z4s1-3, z5s4-5). TODO: same-layout variety (caption/title placement) and extend gate to Yellowstone/Chiricahua.

- V52 (2026-11-30, owner: 'still publishing almost duplicate' + 'no own clips, just photos'): (a) no picture may appear in two videos and no two videos may share a cover - perceptual-hash gate xvideo_dup_qa.py (hash cache pic_hashes.json) in zion-p3..p6 builds; already-posted pairs listed in xvideo_dup_known.txt, never add. (b) own D: clips are mandatory in EVERY part: own_mix_qa.py now wired into p3-p5 builds too (posted items exempt via own_mix_exempt.txt, never add). z5s4/z5s5 HELD until rebuilt with own footage (D: Zion has no Rockville/Springdale town clips - needs owner pointer or new capture).

## 2026-12-11 (owner-pointed error, Zion film)
- V54: the chapter list in a film's YouTube/Spotify description must use that film's OWN part names (Zion film: Part 1 The Deadliest Day, Part 2 The Day the Mountain Fell, Part 3 The Impossible Tunnel). The Zion film shipped with Yellowstone part names; fixed on YouTube 2026-12-10. Gate: before any publish or description edit, compare every chapter label against the part titles in the film's release meta (meta_0_long.json / segments); any label not found in the film's own part titles fails the build. Applies to YouTube, Spotify EN and ES descriptions.
- V55: Shorts length audit - every Short in a new batch must be <=30 s measured on the final mp4 (a 32 s Short went public 2026-12-09 'XoUUxcJuzms'; posted items stay, new ones must pass the length gate).

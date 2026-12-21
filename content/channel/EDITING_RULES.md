# AlphaDog Studio — Standing Editing Rules

Every owner critique becomes a rule here. Each rule has an ID. Rules marked **[AUTO]** are enforced in code by `qa_check.py`, which fails the build before anything is shown to the owner. Rules marked **[REVIEW]** go on the pre-delivery checklist and are checked against contact sheets.

Every episode inherits all rules. Never ask the owner to repeat one.

## Footage & imagery

| ID | Rule | Origin | Check |
|---|---|---|---|
| V1 | Real moving footage first (aerial/drone, hikers, places). Stills only for genuine historical photos. No "dancing photos", no Ken Burns paths over modern photos. | Owner, v1 | [AUTO] still share ≤ 20%, historical photos only |
| V2 | The picture must match the narration at that moment, with coherent sequence. No unrelated subject (e.g. a horse during the volcano part). | Owner, v1 | [REVIEW] per-shot sheet with the narration line |
| V3 | Never show the same image repeatedly in a short span. | Owner, v1 | [AUTO] same source+window not reused within 60 s, except deliberate recaps |
| V4 | **No flash shots.** No clip may show only a few frames before a cut. That covers cuts inside the source clip, not just our own cuts. Every visible scene lasts ≥ 2.5 s. | Owner, v2 | [AUTO] scene-cut detection on sources + final render; min visible scene 2.5 s |
| V5 | Maps, interviews and news clips play long enough to be fully seen. Maps play their whole animation plus a ≥ 1 s hold. Interviews play the full bite. | Owner, v2 | [AUTO] map shot ≥ animation length + 1 s |
| V6 | Scenery may be shorter, but not too short: target 4–8 s, minimum 3.5 s. | Owner, v2 | [AUTO] |
| V7 | Drone/FPV footage at a calm pace that matches the film (slowed to about 0.5–0.6×, smooth frames). | Owner, v2 | [AUTO] FPV/drone sources carry speed ≤ 0.6 |
| V8 | Less generic scenery (sunsets, skies, stars, clouds). Favour content: the actual place, the people, documents, maps, archival film. At most 1 generic shot per segment, and only when the line is atmospheric. | Owner, v2 | [AUTO] generic-tag share ≤ 10% of runtime; [REVIEW] |
| V9 | Interview/news clips as breaks from the narrator, grounded in sources. | Owner, v1 | [AUTO] ≥ 1 non-narrator voice per ~8 min |
| V10 | No faces of random vloggers, no creator overlays or end cards, no pillar/letterboxed phone video, no copyrighted film inside CC clips. Every source piece gets frame-reviewed safe windows. | Claude QA, v2 | [AUTO] shot must lie inside a reviewed SAFE window |
| V11 | Modern footage standing in for history is graded to period, and archival is never rapidly intercut with 4K. | Claude QA, v2 | [REVIEW] |
| V13 | When the narration describes something visual (e.g. the "face" in the mountain), the picture must clearly show it: the best real view, held long enough, with a subtle on-screen guide (outline/label) if needed. | Owner, v2 | [REVIEW] visual-claim list per script |
| V14 | The intro/teaser shows the most specific, best-matching imagery for each highlight it names (the actual people, places and events), never random scenery. Open on the best story with the best-matched images. Each chapter opens on its strongest matching image. | Owner, v2 | [AUTO] no generic-tag shot in cold open/teaser or as a chapter's first shot; [REVIEW] |
| S1 | Chapter order is grounded in audience-demand research: the strongest story is chapter 1, the second-strongest is saved for the last chapter (before the epilogue), and the rest run from stronger to weaker in between. Transitions are rewritten to fit. | Owner, v2 | [REVIEW] demand ranking with sources kept in the episode notes |
| V12 | No stereotyped "Native" imagery (Plains headdress stock, sham-battle films), no AI images of real people/events. | Research rubric | [REVIEW] banned-source list |

## Sound

| ID | Rule | Origin | Check |
|---|---|---|---|
| A1 | Sound effects and light background music, coherent with picture; nothing clashes. | Owner, v2 | [REVIEW] |
| A2 | −14 LUFS integrated, true peak ≤ −1 dB; music ≥ 18 dB under narration; ambience ≥ 18 dB under. | Research rubric | [AUTO] |
| A3 | Interview bites matched to narrator loudness (±2 LU). | Claude QA, v2 | [AUTO] |
| A4 | Picture/sound sync: inserts and cards start exactly with their audio. | Claude QA, v2 | [AUTO] offset = 0 |
| A5 | Names pronounced consistently and correctly. Transcribe the narration and check proper nouns; use inline IPA where needed. | Claude QA, v2 | [AUTO] transcript name check |

## Delivery

| ID | Rule | Origin | Check |
|---|---|---|---|
| D1 | Subtitles as selectable tracks (not burned in): English plus at least Spanish, timed to the voice. | Owner, v2 | [AUTO] en + es SRT present; cue timing anchored to speech pauses |
| D2 | Before calling an episode final, critique it through the audience personas and score it, grounded in research. | Owner, v2 | [REVIEW] scorecard |
| D3 | Credits for every CC/PD asset (title, author, link, license): pinned comment < 10,000 chars, overflow in the description (< 5,000); AI narration disclosed. | Research rubric | [AUTO] every used source has a credit |

## V47 — No double post (owner 2026-11-08, hard rule)
A story/caption may exist ONCE per platform. social_post.py refuses to publish when another queue item on the same platform with the same normalized caption is already logged as posted, or the same caption is already live on the platform (Graph API read; if the read fails the item is blocked, never posted blind). Rebuilt/re-released items count as the same story. The post log is merged onto the newest origin queue (scripts/merge_queue_log.py) so a rebase conflict can never lose a "done" entry (that loss caused the 2026-11-08 double post of ch2 y10). Never delete a reel by an id from the queue without opening it first and verifying caption/permalink.

## Hook playbook for new Shorts/Reels (from the 2026-11-08 reach sweep; applies to future items only)
Data (IG/YT, 26 reels): winners were animal / famous landmark-or-person / myth-bust + a hard number (3,000 elk 1,806 views; Roosevelt arch 1,799; "never afraid of geysers" 1,203; bison law 950). Dry chronology/obscure-name hooks (nine tourists, Nez Perce timeline) sat at 130-250.
- First 3 s: animal, landmark or famous name + one number; no obscure proper nouns first.
- Put a new visual or surprising fact at ~12-15 s (IG average watch time is ~15 s of 45 s).
- Zion order already leads with numbers (z1 7 canyoneers, z6 17 deaths, z9 4,000 to 5 million); keep that for Parts 2/3.
- Shorts drive ~2,750 views but only ~17 related-video views to the longs: every Short keeps the end card + link comment to the full film; long-form views stay small until that conversion improves.
- Facebook reels average 0-4 plays: keep auto-posting, spend no extra effort.
- Weekly 11-16 data: IG Reels with avg watch >= 15 s get ~2.5x the 14-day median reach of those under 10 s (2nd week in a row); winners on IG/TikTok/YT this week were recent or deadly facts with a number in line one (17 deaths at Angels Landing, 5 tons of waste in 2021, a lake 350 feet deep). Keep Zion Shorts 20-36 s; length effect is not proven (YT favours <36 s, TikTok does not).
- Weekly 12-14 data (composition + hook): video-heavy builds (own D: clips + web/drone/archival horizontal, since 12-03) get a median 1,428 YT views vs 166 for still-heavy builds (8.6x; IG 1.8x, TikTok no effect; all 19-31 s so not length). Top Shorts = hard number + a physical event ("200 to 4,500 cubic feet per second" 1,870; "112 miles per hour" 1,683; "5 million visits" 1,756); descriptive/process hooks (microbe, hike, telegraph) sit at 130-330. IG Reels with avg watch >= 9 s get ~4x the reach of those under 9 s (median avg watch only 8.2 s): motion in the first 3 s. Keep every Short 20-30 s; no photo-only Shorts.
- Weekly 12-21 data (posts 12-07..12-21, per-post 24 h/72 h interpolated from consecutive snapshots, spelled-out numbers counted): number/dated-event first line vs abstract/process first line = YT Shorts r24 1.05 vs 0.47 (2.2x) and r72 1.23 vs 0.42 (2.9x); IG 1.46 vs 0.71 (2.1x) and 1.36 vs 0.61; TikTok only 1.1x. So: every YouTube title and first caption line carries a year/number or a physical event (flood at 2:22 p.m., mountain fell at 112 mph); no abstract titles ("Four ways a cliff lets go" 31 views, "Creating paradise through cataclysm" 115). IG avg watch >= 9 s = median 1,206 views vs 216 under 9 s (5.6x, n 11/16): keep motion + payoff in the first 3 s. Time-stamped disaster narration (z9 flash-flood Reels) gave the two best IG Reels ever (5,047 and 3,748).

## Related video link (Short -> full film)
No public API. Done in the cloud by .github/workflows/yt-link.yml (scripts/yt_studio_link.py, saved Studio session), once a day at 19:37 UTC for every public Short, film parsed from the Short's own "Full documentary (...)" description line. Never accept a Short as the related video (#Shorts titles are excluded). Studio's UI language in the cloud session is Portuguese; selectors are language-tolerant.

## Report logs (owner rule 2026-11-08)
Every scheduled job appends a dated entry to a committed log so it can be read, analyzed and improved later:
- content/logs/posting-slots.md (slot task), watchdog.md (watchdog), health.md (daily health/growth), weekly.md (weekly review), yt-link.md (daily Related-video linker, written by the workflow).
- Format: "## <UTC datetime> OK|ALERT" + short report; newest ~150 entries kept. The health and weekly tasks read these logs first.

## V48 — Neighbouring posts differ DRASTICALLY (owner 2026-11-08)
Back-to-back posts (same platform, same kind) must differ drastically: footage, topic, hook, film/segment, music, layout. Never look-alikes.
- scripts/recipe/adjacent_gate.py: metadata (same file, caption-hook overlap >= 0.4 within a 3-post window) + optional visual check (`--footage DIR`: no repeated frame between neighbours).
- Run it on every new batch BEFORE queueing; a failure means re-order/replace the item. social-post.yml runs it advisory only (a missed post is also unacceptable).
- Music is checked by hand per batch (never repeat a track); add an audio fingerprint check when tracks are catalogued.

## V49 — Animation strictness for NEW videos (owner 2026-11-10)
Every new AI clip must match the script line, era, story and audio; no hallucination, drift, morphing, flicker, anachronism, stray people/objects, or static clips. Already-posted/queued content stays unless truly weird.
- scripts/recipe/anim_gate.py (workflow anim-gate.yml, dir=<footage dir with spec.json>): each spec item {id, clip, intent, era, narration}. PASS needs no score < 8, overall >= 8.5, no flags.
- Procedure: generate -> gate -> REJECT clips get regenerated (new seed / tighter prompt, "no people", era words) -> re-gate. Max 3 tries, then replace with archival/own footage. Nothing ships unrejected.
- Calibration 2026-11-10 (17 Zion P2 clips, existing): judge rejected nearly all, so it is a strict filter, not a verdict; use its reasons (intent/sync 0-3, anachronism, people in "no people" scenes) to drive regeneration. Clips with intent/sync <=3 are the real problems (S03, S04, S06, S08, R01, R04).
- Also feed the same checks into analyze.py review of finished films (owner rule: every correction goes in the analyzer).

## Growth log
- 2026-11-21: number-first object/animal Shorts keep repeating the 10x+ pattern on YouTube (elk 1,329; lumber wire 1,148; lake 350 ft 1,142; dog 1,062; Hoover Dams 1,038; lake 700 years 1,030 vs median 85). On TikTok the lake-700-years Short got only 1.8x median (311), so YT and TikTok winners differ; the TikTok outlier is still 5 tons of waste (8,387, ~49x). Shorts feed gives 13,043 views / 3,107 min but RELATED_VIDEO (182 views) gives 2,553 min = 14 min/view: the Short-to-film link is what earns long-form hours; the Zion film and P3 (27 / 15 views) have no Shorts pointing at them yet.
- 2026-11-27: length rule confirmed (effect >= 2x, repeated twice): the Part 3 tunnel Short (z3s9) re-cut from 44-47 s to 25-30 s with an object + number hook ("Taller than 11 ft 4 in? This tunnel says no", 0fT1Q3iBt-M) got 1,026 YouTube views in ~21 h (10.5x median 98), while the uncut 44-47 s Part 3 Shorts got 0, 0 and 5 views. Keep every new Short <= 30 s with the object/number in the title and first 3 s.
- 2026-12-03: year + concrete contrast hooks repeat the 7-10x effect on YouTube Shorts: "Angels Landing, 1924: no chains, no switchbacks" 1,092 views (10x median 104) and "21 switchbacks cut into solid rock in 1926" 737 at ~22 h (7x). Photo-only Grafton Shorts got 3 / 3 views (first one 324), confirming the V53 photo cap. IG/TikTok showed no outlier (medians 185 / 179). Keep: year/number + visible contrast in 3 s, <= 30 s, own clip first.

- 2026-12-06 growth log: Grand Canyon mystery/people hooks ("They walked away and vanished", "Three men walked out of the canyon", "The rapid where the crew split in two") reach 8.5-8.6x the Shorts median (1,500+ views, ~1 day); stat-only hooks ("Almost 5 million visits") stay at median; photo-heavy Shorts stay <= 15 views. Day-1 views understate (120 at 3.5 h became 1,519 at 27 h): judge hooks at 24 h+. Repeated 3 reports running.

## V53 — COMPOSITION BLUEPRINT (owner 2026-12-02, binding for every NEW film, part, Short, Reel and Story; sits on top of V1-V52)
Owner words: no super-zoomed videos, not too many vertical videos, prefer high-quality HORIZONTAL video, no too-short clips, not too many photos; combine animations, photos, internet material, landscape, drone, historical material, a few photos and the owner's own videos. Every mistake the owner already named stays banned: near-duplicate pictures across videos (V52), photos-only Shorts with no own clips (I37/I40), look-alike neighbours (V45/V48), flash shots (V4), colour sameness, generic scenery filler (V8), drift away from the script (V2), repeated music, Shorts over 30 s (I35).

**A. Long films and parts (16:9) - share of screen time per chapter, whole film must also fit**
| Layer | Target | Hard limit |
|---|---|---|
| Real HORIZONTAL video from the web (PD/CC: Commons, Archive, NPS, Coverr, LoC; frame-reviewed SAFE windows) | 25-30% | >= 20% |
| Owner's OWN footage (D: drive; horizontal first, vertical only as a short insert) | 20-25% | >= 15% |
| Drone / aerial (own or CC, slowed 0.5-0.6x, V7) | 10-15% | >= 8% when the place has aerials |
| Historical archival film + photos (era-matched, V11) | 15-20% | >= 12% |
| AI animation (V49 gate, <= 3 tries then replace) | 8-12% | <= 15% |
| Stills of any kind (historic or modern) | <= 15% total | hard cap 20%; modern stills never Ken Burns (V1); a picture appears <= 2x, a key historical one <= 3x |
| Maps / documents / graphics (V5 full play + 1 s hold) | 5-8% | - |
| VERTICAL footage | <= 10% | never full-frame pillarboxed; side-by-side pairs only if the two clips are completely different, and rarely |
Order inside a chapter: open on the strongest matching moving shot, alternate layers (never 3 same-layer shots in a row, never 2 stills back to back), every picture matches the narration line (V2/V13), one non-narrator voice per ~8 min (V9).

**B. Shorts/Reels/Stories (9:16)**
- Length: Shorts 20-30 s (not shorter than 20 s; never over 30 s). Stories 12-20 s with audio. Every visible shot 3-5 s (min 2.5 s, V4); 6-9 shots.
- Mix per Short: first shot OWN footage; >= 40% own scenes and >= 2 real video clips; stills <= 25% of shots (never 2 stills in a row); the rest = web video, drone/aerial, archival film/photo, one animation at most. Never a photos-only Short.
- Horizontal sources: prefer them (higher quality). Fill 9:16 by a slow lateral pan/crop ONLY if the source window height is >= 1200 px (UHD/4K sources); HD-only horizontal clips may be used as at most 2 "wide band" shots per Short, never as the first shot or the cover. Never letterbox the cover.
- Vertical own clips: true-vertical only, played in real time (no loop, no freeze); Live Photo 2-s .MOV files count as stills.
- No zoom: no digital punch-in beyond 1.08x, no crop upscale above 1.6x of source pixels, no motion that makes the frame look zoomed/blurry; reject soft or upscaled sources instead of cropping harder.
- Colour: <= 40% black-and-white shots, first frame in colour (color_mix_qa).
- Gates that must PASS before anything is queued: xvideo_dup_qa, own_mix_qa, color_mix_qa, motion_qa, adjacent_gate, anim_gate (animations), composition check (layer shares above, vertical share, still share, shot length, zoom factor). A failing gate means REBUILD, never loosen the gate, never add an exemption.

**C. Procedure for every new park/batch (do not skip steps)**
1. Read COMPASS gates + this rule + memory preferences. 2. Demand research (trends_parks.json) + sources + fact-check. 3. Collect web footage (collect-media) AND catalogue the owner's D: footage (horizontal clips, true verticals, drone, stills; Live Photos = stills) BEFORE scripting, so scripts are written to the real material. 4. Script -> shot list with the layer of every shot -> composition check on the SHOT LIST first. 5. Build -> all gates -> frame-review contact sheets (look at them) -> queue. 6. Log the layer percentages in content/<park>/composition_report.md.


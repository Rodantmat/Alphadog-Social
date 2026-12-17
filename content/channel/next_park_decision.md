# Next park decision (2026-12-17) - research + catalog only

Existing films: Yellowstone, Zion, Chiricahua, Grand Canyon P1-3. Queue lead is short; Yosemite (named in COMPASS "next batch") has NO own footage on D: (trip folders 2021 list has no Yosemite), so it cannot satisfy gate 2 (own clips mandatory) - not ranked.

## Ranked table

| Rank | Park / film | Own real videos (>8 MB, deduped, no Live-Photo pair) | Own Live Photo clips (2-3 s, still-like) | Unique spots | Web HD supply (Commons video hits; NPS/archive TBD) | Search demand (trends_parks.json, mean vs Yellowstone=1.0) | Recommendation |
|---|---|---|---|---|---|---|---|
| 1 | Grand Teton NP | ~31: Teton trip folder 14 (Chapel of Transfiguration 7, Signal Mtn Marina 4, Jenny Lake 2, String Lake 1) + Yellowstone-trip folder Teton spots ~17 (Hidden Falls 7, Teton Park Road 5 incl. IMG_3528 28 MB, IMG_3543 49 MB, IMG_3546 44 MB, IMG_3548 62 MB, Moose 4, Jenny Lake Loop 1) | ~60+ | ~20 (Schwabacher Landing, Snake River Overlook, Jenny Lake, Hidden Falls, String Lake, Phelps Lake, Signal Mtn, Chapel, Colter Bay, Moose, Mt Moran Turnout, Willow Flats, Jackson, Victor/Tetonia) + hundreds of stills | Commons only 4 videos (needs NPS/archive.org/LoC; dispatched) | 0.032 (peak May; Jun-Aug flat 0.06 floor; weak but on par with Rocky Mtn 0.028) | BUILD NEXT. Largest and most varied own catalog, iconic spots, fall-colour Oct 2021 footage = consistent look. Release timing: ready by ~Jan, premiere before the Apr-May search ramp. |
| 2 | Badlands + Black Hills (Wind Cave, Custer SP, Rushmore, Devils Tower) | 26: Wanblee 10 (IMG_2210 328 MB, IMG_2216 160, 20210921122545 149, IMG_2200 108, IMG_2199 64 ...), Custer SP 4, On the Road 4, Hot Springs 2, Misc 2, Scenic 2, Sylvan Lake 2 | many (Mt Rushmore 21, Custer County 6, Devils Tower 4) | ~24 folders (Badlands Loop Rd, Big Badlands Overlook, Pinnacles, Conata Basin, Panorama Pt, Window, Wind Cave, Devils Tower, Rushmore, Sylvan Lake, Spearfish...) | Commons: Black Hills 170 hits (mostly NASA/satellite cloud clips), Rushmore 8, Devils Tower 3, Badlands ~0 usable | not in trends file (needs a run with Badlands/Wind Cave/Mount Rushmore) | Strong runner-up; Badlands NP itself is mostly stills (big videos are a drive, Wanblee). Run trends-parks with these names before committing. |
| 3 | Pikes Peak / Garden of the Gods / Manitou | ~10 (IMG_1865 115 MB, IMG_1859 93, IMG_1862 94, Misc 64 + 43, Pikes Peak 52 + 44 + 20, El Paso 42, Cliff Dwellings 21) | ~100 (Kissing Camels = Garden of the Gods, Cliff Dwellings, Rainbow Falls, Tower of Babel) | ~10 | Commons Pikes Peak 2, Garden of the Gods 0-4 | not in trends | Not a national park (city park/mountain); good Shorts-only series, no film. |
| 4 | Bighorn Mtns (Crazy Woman Canyon) | ~5 | ~10 | 5 | n/a | n/a | Too thin. |
| 5 | Salt Lake City / Park City | ~2 (borderline 8.2 MB) | few | 4 | n/a | n/a | Too thin, not a park. |
| - | Yellowstone leftovers | Yellowstone proper ~70 real (Grand Prismatic 25, Fountain Paint 20, Mesa Falls 11, Grand Canyon of Yellowstone 8) | many | 40 folders | Commons 227 | 1.00 (baseline) | Already a film; the Yellowstone folder also holds the Teton clips used in rank 1. Possible later "Yellowstone Part 2" Shorts series. |

Counts come from a recursive listing of D:\Rodo\Photos & Videos\Travels & Events\2021\; the Yellowstone folder listing was cut at 2000 entries (alphabetical, ended inside "Moose"), so spots after M (Mt Moran Turnout, Mud Volcano, Norris, Snake River Overlook, Teton Park Road, Tetonia, Tower Junction, West Thumb, West Yellowstone, N. Entrance) were listed individually only for Teton ones. Orientation NOT probed: device_stage_files timed out twice (3 files and 1 file, 15-62 MB) - per own_catalog.md iPhone clips are phone-vertical (-90 rotation), so assume vertical until a ffprobe of a staged proxy says otherwise; plan own clips as the Shorts/Stories layer and <=10% vertical inserts in the film.

Caveat on the Live-Photo filter: a MOV with a same-named HEIC/JPG is treated as a 2-3 s Live Photo (excluded). Google-Photos-style timestamp names (e.g. 20211019180336.MOV, 15 MB) have no pair and are counted real.

## Reuse check (step 3)
- content/yellowstone has no own/ folder and COMPASS has no record of own Yellowstone-trip clips being used; Yellowstone film predates the own-clip rule (I37, 2026-11-25). content/zion/own/clips and content/grandcanyon/own/clips are Zion / Grand Canyon trips only. So no Teton clip is known to be used. Before any build: run xvideo_dup_qa.py (pic_hashes.json) because Yellowstone Shorts may have used Teton stills from the 2021-10 Yellowstone folder (Hidden Falls, Jenny Lake Loop, Moose, Teton Park Road).
- Do not mix the Teton-trip folder and the Yellowstone-trip Teton spots for the same shot: Jenny Lake / Phelps Lake / Snake River Overlook / Schwabacher Landing exist in both folders (different photos, same place).

## Demand notes
- trends_parks.json (Google Trends, US, 5y, scaled to Yellowstone): Yosemite 0.22, Grand Teton 0.032, Rocky Mountain 0.028. Grand Teton readings are mostly at the 0.06 floor, so low volume; its gain is that every Yellowstone viewer is adjacent (Yellowstone peak Nov-Jan), and it shares the same trip/season look. Badlands, Wind Cave, Mount Rushmore, Pikes Peak are missing from the trends list - add them to trends-parks.yml and rerun before the Badlands decision.
- vidIQ keyword volumes not pulled (5 credits/call, not authorised for this task).

## Build plan: Grand Teton (V53 rules, own clips mandatory)
Films: 3 parts + full film, same as Grand Canyon.
- P1 "Teton Range and Jenny Lake" (geology/uplift, Jenny Lake, Hidden Falls, String Lake, Phelps Lake).
- P2 "Jackson Hole wildlife and rivers" (Schwabacher Landing reflections, Snake River Overlook / Ansel Adams story, Moose, Willow Flats, Colter Bay).
- P3 "People of the valley" (Mormon Row/Chapel of the Transfiguration, Signal Mountain, Mount Moran, Jackson town, conservation/Rockefeller).
Shorts: 7 per part (21) + Stories 7 per part, as Grand Canyon. Own clip proxies: stage <=3 files per call (<=100 MB, one at a time for >40 MB), ffprobe orientation, make 720x1280 proxies, commit to content/grandteton/own/clips; do not duplicate a source under two names (own_mix_qa lesson).
Collect first (in this order):
1. collect-media grandteton1 (dispatched 2026-12-17: Commons Grand Teton/Teton Range/Jackson Hole + categories, NPS grte videos pages, archive.org, LoC; no Coverr).
2. Real HD horizontal web/drone footage (V53 needs mostly horizontal HD): NPS videos, archive.org PD films, Pexels/Pixabay only after license check; Grand Canyon notes say Coverr/archive results were unusable, so budget extra time for drone/archival sources.
3. Own-clip proxies for the ~31 real videos, prioritising Teton Park Road (4 big clips), Chapel of the Transfiguration (7), Signal Mountain Marina (4), Jenny Lake (2) and Hidden Falls (7).
4. Archival/history stills (LoC, NPS: Mormon Row, Ansel Adams, Rockefeller) within the <=15% still cap.
5. Fact-check file and own_catalog.md in content/grandteton/ before scripting (COMPASS rule: catalogue own footage BEFORE scripting).
6. Add Grand Teton, Badlands, Wind Cave, Mount Rushmore, Pikes Peak to trends-parks.yml.
Then Badlands + Black Hills as the following batch (collect its web footage in parallel while Teton builds).

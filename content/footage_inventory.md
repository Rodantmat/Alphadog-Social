# Footage inventory of D: (own footage, read-only) - 2026-12-17

Method: ffprobe over every video file (.mov .mp4 .m4v .avi .mts .mkv .insv + .m2ts .lrv .3gp .mpg .wmv) under D:\Rodo, D:\Jessi and all other D: roots (D:\Trash, D:\iMobie, D:\LocationFix hold 0 videos; D:\_Organizer excluded). No other drives are mounted (only C: and D:). Nothing on D: was moved, deleted or transcoded. Full per-file data: D:\_Organizer\reports\footage_inventory.json and .csv (45,034 rows: path, bytes, dur, w, h, rotation, orientation, codec, fps, dates, make/model); folder aggregate footage_inventory_folders.json; usable-only list footage_inventory_usable.json. Script: D:\_Organizer\inv_scan.py (queue job inv_20261217.bat, 1,008 s run).

## Totals
- Video files found: 45,034 (Rodo 24,740; Jessi 20,294).
- Live Photos / short clips (<6 s, incl. 0-length): 26,407 - reported separately, not counted below.
- Usable videos >=6 s: 18,627 files, of which 1,435 are exact duplicates across Rodo/Jessi (same bytes + duration); all tables below are deduplicated (Rodo copy kept).
- Orientation of usable clips (all files): 13,711 portrait, 3,977 landscape, 939 square/unknown (by ffprobe size with rotation applied). iPhone footage is portrait; landscape is rare in every park.
- Years with usable clips: 2018 1,576; 2019 2,195; 2020 3,646; 2021 3,501; 2022 3,230; 2023 1,501; 2024 710; 2025 588; 2026 271 (not only 2021).
- Mapping: park names come from Travels & Events trip folders plus spot sub-folders (Teton spots inside the Yellowstone trip folder are moved to Grand Teton). Files under Photos & Videos\General (month folders, not trip-tagged) are NOT mapped to parks.
- 6-s windows = sum of min(floor(dur/6), 6) per clip, the number of 6-s pieces available at the pcproxy cap of 36 s per clip.

## Candidate next parks (not yet films), ranked by usable own seconds
| Park / area | Usable >=6 s | Landscape | Portrait | Total s | Landscape s | Land. share (s) | 6-s windows (cap 36 s/clip) | Rodo/Jessi clips | Live Photos (<6 s, separate) | Long-clip highlights |
|---|---|---|---|---|---|---|---|---|---|---|
| Great Smoky Mtns / Blue Ridge Pkwy | 225 | 14 | 211 | 5817 | 390 | 6.7% | 680 | 28/197 | 762 | 172s L 2020-06 - Smoky Mo/Sevier County; 151s P 2022-08 - North Ca/Blue Ridge Parkway |
| Everglades NP | 83 | 15 | 68 | 3202 | 775 | 24.2% | 295 | 66/17 | 245 | 240s P 2020-03 - Everglad/Monroe County; 215s L 2020-03 - Everglad/Collier County |
| Badlands + Black Hills + Wind Cave (Sep 2021 trip; Rushmore/Devils Tower = Live Photos only) | 94 | 8 | 86 | 3183 | 427 | 13.4% | 349 | 27/67 | 309 | 140s P 2021-09 - Badlands/Wanblee; 140s P 2021-09 - Badlands/Wanblee |
| Yosemite NP (+Mono Lake, Bodie, Tahoe) | 140 | 13 | 127 | 3011 | 435 | 14.4% | 397 | 5/135 | 396 | 67s L 2020-11 - Yosemite/Misc; 67s P 2020-11 - Yosemite/Vernal Fall |
| Sequoia & Kings Canyon NP | 52 | 4 | 48 | 1730 | 49 | 2.8% | 185 | 12/40 | 231 | 138s P 2020-11 - Sequoia /Sequoia - Giant Fo; 122s P 2023-07 - Sequoia /Tunnel Log |
| Olympic NP (+Cannon Beach) | 53 | 2 | 51 | 1608 | 45 | 2.8% | 195 | 0/53 | 49 | 90s P 2024-11 - Olympic /Astoria; 77s P 2024-11 - Olympic /Haystack Hill Stat |
| Redwoods (2023-09, 2024-11) | 75 | 4 | 71 | 1585 | 72 | 4.5% | 200 | 0/75 | 10 | 115s P 2023-09 - Redwoods/Dyerville Giant; 75s P 2023-09 - Redwoods/Miranda |
| Grand Teton NP | 63 | 8 | 55 | 1435 | 434 | 30.2% | 178 | 28/35 | 717 | 146s L 2021-10 - Grand Te/Moose; 85s L 2021-10 - Grand Te/Moose |
| Joshua Tree NP (+Salton Sea) | 45 | 0 | 45 | 1167 | 0 | 0.0% | 150 | 0/45 | 10 | 76s P 2024-01 - Joshua T/Desert Palms; 72s P 2024-01 - Joshua T/Desert Palms |
| Colorado: Rocky Mtn NP area (Oct 2018, Trail Ridge) | 19 | 8 | 11 | 803 | 361 | 45.0% | 92 | 0/19 | 42 | 142s L 2018-10 - Colorado/Stanley Heights Su; 75s P 2018-10 - Colorado/Fall River Estates |

## Parks already made into films (reference)
| Park / area | Usable >=6 s | Landscape | Portrait | Total s | Landscape s | Land. share (s) | 6-s windows (cap 36 s/clip) | Rodo/Jessi clips | Live Photos (<6 s, separate) | Long-clip highlights |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellowstone NP (+area) | 267 | 62 | 205 | 9248 | 1370 | 14.8% | 805 | 115/152 | 1741 | 937s P 2021-10 - Yellowst/West Yellowstone; 937s P 2021-10 - Yellowst/West Yellowstone |
| Zion NP | 287 | 12 | 275 | 7118 | 674 | 9.5% | 800 | 163/124 | 1838 | 178s P 2021-11 - Zion/Narrows Top-Down; 178s P 2021-11 - Zion/Narrows Top-Down |
| Grand Canyon NP (+2017/2023 stops) | 186 | 18 | 168 | 4381 | 484 | 11.0% | 553 | 76/110 | 1048 | 136s P 2021-12 - Cameron-/Cameron; 112s P 2023-07 - Grand Ca/Indian Route 215 |
| Page / Horseshoe Bend / Monument Valley | 38 | 4 | 34 | 1045 | 67 | 6.4% | 122 | 31/7 | 266 | 112s P Buckskin Gulch/Edited; 78s P Toadstools Hoodoos/Edited |

## Other areas / trips with park-like footage
| Park / area | Usable >=6 s | Landscape | Portrait | Total s | Landscape s | Land. share (s) | 6-s windows (cap 36 s/clip) | Rodo/Jessi clips | Live Photos (<6 s, separate) | Long-clip highlights |
|---|---|---|---|---|---|---|---|---|---|---|
| Sedona / Petrified Forest (not NP) | 200 | 37 | 162 | 5790 | 983 | 17.0% | 669 | 83/117 | 1380 | 164s P 2022-01 - Sedona/Arizona Snowbowl; 164s P 2022-01 - Sedona/Arizona Snowbowl |
| Big Sur & Monterey | 43 | 8 | 35 | 1085 | 240 | 22.1% | 135 | 17/26 | 351 | 82s P 2020-11 - Big Sur /Keyhole Arch; 68s P 2020-11 - Big Sur /Keyhole Arch |
| Anza-Borrego / Salton Sea / Slab City | 190 | 3 | 187 | 3315 | 40 | 1.2% | 408 | 0/190 | 61 | 109s P 2023-05 - Salton S/San Diego; 99s P 2023-05 - Salton S/Tijuana |
| Niagara Falls | 32 | 14 | 18 | 978 | 490 | 50.1% | 119 | 0/32 | 7 | 85s L 2018-09 - Niagara /Niagara Falls; 65s P 2018-09 - Niagara /Niagara Falls |
| Iguazu Falls (Brazil) | 57 | 2 | 55 | 1586 | 38 | 2.4% | 206 | 16/41 | 293 | 139s P 2022-05 - Brazil -/Salto Santa María; 63s P 2022-05 - Brazil -/Foz do Iguaçu |
| Colorado other (Breckenridge/Aspen/Pikes) | 88 | 12 | 76 | 2150 | 262 | 12.2% | 266 | 65/23 | 1572 | 198s P 2021-08 - Aspen & /Pitkin County; 80s P 2021-08 - Colorado/Pikes Peak |
| Bighorn Mtns WY | 5 | 0 | 5 | 229 | 0 | 0.0% | 17 | 0/5 | 121 | 146s P 2021-09 - Wyoming /Crazy Woman Canyon; 28s P 2021-09 - Wyoming /On the Road |
| Idaho Falls | 4 | 0 | 4 | 131 | 0 | 0.0% | 18 | 4/0 | 70 | 43s P 2021-10 - Idaho Fa/Freeman Park - Ida; 43s P 2021-10 - Idaho Fa/Freeman Park - Ida |

## Drone, GoPro, other cameras
- Drone (DJI_*.MP4/MOV, Drone folders, Sky folder): 80 usable clips, 4,340 s, all landscape, 54 at 3840x2160 (rest 1920x1080 / 2720x1530). Months: 2018-12, 2019-01, 2019-03, 2019-05, 2019-06, 2019-07, 2019-09, 2019-11, 2019-12, 2020-03, 2021-01, 2023-04, 2023-07. All sit in D:\Rodo\Photos & Videos\General (not trip-tagged, so no park assignment; none inside a Travels & Events park folder). Largest folders: General/2023/04-2023/Drone 22; General/2019/09-2019/Drone/Drone 10-23-19 9; General/2019/11-2019/Drone 8; General/2019/01-2019/Drone 7; General/2018/12-2018/Drone 7; General/2019/07-2019/Drone/Drone 10-23-19 6. Longest: 326s 1920px General/Sky/2019/DJI_0327.MP4; 290s 3840px General/2019/01-2019/Drone/DJI_0079.MP4; 194s 3840px General/2019/01-2019/Drone/DJI_0080.MP4; 194s 3840px General/2018/12-2018/Drone/DJI_0024.MP4.
- GoPro: 2 clips (General\2019\03-2019\GoPro). Insta360 (.insv): none. Mavic/Mini named folders: none beyond the DJI files above (no Mavic/Mini model tag).
- Other cameras: Canon EOS 70D 1 clip; iPhone 11 Pro 5,864, iPhone X 785, iPhone 16 Pro 377 of the usable clips carry a model tag.

## Unmapped General month folders with possible park footage (unverified)
Photos & Videos\General holds 11,297 usable clips (Rodo 8,216, Jessi 3,081), landscape share by seconds about 50% (Rodo) - mostly home/daily life. Clips whose capture date falls inside park-trip windows (not frame-checked): Nov 20-Dec 5 2020 (Yosemite/Sequoia/Big Sur/Tahoe/SF) 142 clips, 41 landscape, 11,649 s total (5,665 s landscape); Jun 10-30 2020 (Smokies/Chattanooga/Asheville) 136 clips, 30 landscape, 6,662 s; Oct 5-22 2021 (Yellowstone/Teton) 58 clips, 3 landscape; Nov 24-Dec 12 2021 (Grand Canyon) 38 clips, 7 landscape; Oct 30-Nov 12 2021 (Zion) 29 clips, 5 landscape; Sep 15-30 2021 (Badlands) 31 clips, 1 landscape. These are leads to verify with a frame check, not counted above.

## Caveats
- A clip counts as usable at >=6 s, so Live-Photo-like 6-9 s stills-in-motion are included; QA (own_mix_qa, dup check) still applies before use.
- Same-scene duplicates under different names (IMG_ and timestamp names, '(2)' copies) with different byte sizes are not caught by the exact-duplicate rule; e.g. the three 937 s West Yellowstone files are one long recording.
- Earlier note (content/channel/next_park_decision.md) said Yosemite had NO footage and Grand Teton horizontal = 0; this inventory corrects both: Yosemite has 140 usable clips (trips 2020-11 and 2023-10), Grand Teton has 8 landscape clips >=6 s (Moose 146 s and 85 s, 1920x1080, 2021-10-19) - verify content with a frame before use.
- Trip dates come from file creation_time (falls back to modified time) so a few clips show years later than the trip (copies).

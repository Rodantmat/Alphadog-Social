# Next park decision v2 (2026-12-17) - from the full own-footage inventory

Source: content/footage_inventory.md (ffprobe of all 45,034 video files on D:; 18,627 usable >=6 s, 1,435 exact duplicates removed). Demand: content/metrics/trends_parks.json (Google Trends, US, 5 y, mean vs Yellowstone = 1.0). Existing films excluded: Yellowstone, Zion, Chiricahua, Grand Canyon.

## NEXT PARK: Yosemite
- Own supply: 140 usable clips, 3,011 s, 397 six-second windows (7.1x the 56 windows a Grand Canyon-size film needed); 13 landscape clips = 435 s (14.4%). Trips: 2020-11 Yosemite & Mono Lake (22 raw clips) and 2023-10 Yosemite, Bodie & Lake Tahoe (140 raw clips incl. Tioga Road, Mariposa, Tunnel View, El Capitan, Half Dome); after dedupe 140 clips remain (Rodo 5, Jessi 135, so mostly Jessi's phone). Plus a possible General-folder pool Nov 20-Dec 5 2020: 142 clips / 41 landscape / 5,665 landscape s (unverified; mixes Yosemite, Sequoia, Big Sur, SF).
- Demand: 0.220 vs Yellowstone, 2.8x Joshua Tree (0.080), 3.3x Everglades (0.067) and 6.9x Grand Teton (0.032). Peak July (0.316).
- Demand x usable s: Yosemite 662 vs Everglades 215 vs Joshua Tree 93 vs Smoky 93 (table below).
- Correction: content/channel/next_park_decision.md (Grand Teton first) assumed no Yosemite footage and zero horizontal Teton clips; both were wrong (Yosemite 140 clips; Teton 8 landscape clips = 434 s, Moose 146 s + 85 s).

## Ranking (candidate parks)
| Rank | Park | Usable s | Landscape clips | Landscape share | 6-s windows | Windows vs 56 needed | Search demand (mean vs Yellowstone=1.0) | Demand x usable s |
|---|---|---|---|---|---|---|---|---|
| 1 | Yosemite | 3011 | 13 | 14.4% | 397 | 7.1x | 0.220 | 662 |
| 2 | Everglades | 3202 | 15 | 24.2% | 295 | 5.3x | 0.067 | 215 |
| 3 | Joshua Tree | 1167 | 0 | 0.0% | 150 | 2.7x | 0.080 | 93 |
| 4 | Great Smoky Mtns | 5817 | 14 | 6.7% | 680 | 12.1x | 0.016 | 93 |
| 5 | Sequoia & Kings Canyon | 1730 | 4 | 2.8% | 185 | 3.3x | 0.036 | 62 |
| 6 | Grand Teton | 1435 | 8 | 30.2% | 178 | 3.2x | 0.032 | 46 |
| 7 | Olympic | 1608 | 2 | 2.8% | 195 | 3.5x | 0.018 | 29 |
| 8 | Rocky Mtn NP area (Colorado 2018) | 803 | 8 | 45.0% | 92 | 1.6x | 0.028 | 22 |
| 9 | Badlands + Black Hills | 3183 | 8 | 13.4% | 349 | 6.2x | not measured | n/a |
| 10 | Redwoods | 1585 | 4 | 4.5% | 200 | 3.6x | not measured | n/a |

Reading: seconds alone favour Great Smoky Mountains (5,817 s) but its demand is 0.016 and 94% of its clips are portrait; Everglades (3,202 s, 24% landscape) is the best backup (demand 0.067); Badlands + Black Hills (3,183 s) is not in the trends file yet, so no demand number (run trends-parks for Badlands, Wind Cave, Mount Rushmore, Devils Tower; Rushmore/Devils Tower have 0 clips >=6 s). Joshua Tree has 0 landscape clips; Sequoia and Olympic are below 2k s.

## Risk and gate checks before building
1. Landscape own footage is 435 s for Yosemite, so the film stays web/drone/archival horizontal HD + own vertical layer (V53: <=10% vertical inserts in film; own clips mainly Shorts/Stories). Own drone footage: 80 clips / 4,340 s / all landscape (54 at 4K), but none tagged to a park (General folders, Florida/Colorado era 2018-2023); Yosemite drone = 0.
2. Run the own-clip QA first: dedupe (same clip under IMG_ and timestamp names), content check (Tahoe/Bodie/Mono Lake are not Yosemite), then proxies (pcproxy.py, <=36 s, 720x1280).
3. Verify the General Nov 2020 pool by frame check before counting it.
4. Backup order if Yosemite fails QA: Everglades, then Badlands + Black Hills, then Grand Teton (best landscape share 30.2%).

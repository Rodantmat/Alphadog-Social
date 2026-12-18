# GC Shorts recut to <= 30 s, 2026-12-18

Rule: every Short <= 30 s. gs15, gs16, gs17 (Part 2) and gs24, gs25, gs26, gs27 (Part 3) had run 32-41 s (two narration segments each).

## Rebuilt (all 7 now 17.7-22.4 s)
- One narration segment per Short (same approach as the Yellowstone derivatives): narration 14.5-16.5 s, 4 shots (own D: clip first, own clips, one commons still last), CTA end card to the matching GC part film (P2 tVb-NHcaKPk, P3 rM0Lx2rsEOA).
- Segments: gs15 s017, gs16 s027, gs17 s014 (P2); gs24 s005, gs25 s023, gs26 s030, gs27 s012 (P3). Hooks/captions rewritten to match the single segment (gs15, gs17, gs26 hooks changed; gs26 now the 4.4 million visits line only, the 848 EMS stat stays in the film).
- Specs patched by scripts/gc_recut.py (workflow gc-recut.yml, mode specs) + scripts/gc_recut_fix.py (mode fix). Window clips unchanged, shots 6 -> 4.
- Builds with gc-shorts.yml (only="gs15 gs16 gs17" / "gs24 gs25 gs26 gs27", yt_url = the matching part film): own_mix_qa, xvideo_dup_qa (V52), motion_qa, color_mix_qa all PASS, none relaxed. Runs: P2 50214837601, P3 50216290926. Files replaced on footage yellowstone-shorts/grandcanyon2 and grandcanyon3.
- One gate failure on the way: gs24 failed motion_qa (hard cut at 4.5 s = the hook overlay vanishing over the near-static page_20211208182809 clip). Fix: clip order changed (studhorsepoint first, page third), not the gate. Re-run passed.
- Side effect: the gc-shorts metas step rewrote meta_gs*.json of the same part dir with the film URL in the description (gs11-14/21-23 metas on the footage branch; their YouTube uploads already exist and were not touched).

## Queue (in place, same slots, nothing posted yet)
- content/social_queue.json: gs15,16,17,24,25,26,27 _ig and _fb (14 entries): caption + first-comment film link updated; ids, files, slots unchanged (2026-12-30 20:00Z .. 2027-01-02 20:00Z). content/tiktok_backlog.json: 7 entries text updated, due unchanged. The script skips any entry with a done flag or a past slot (none were skipped).

## YouTube (private + publishAt, new workflow yt-gc-shorts.yml, plan content/yt-yg/gc_recut_plan.json)
Pattern of yt-shorts-yosemite-gc-20261218.md: 01:00Z / 20:00Z slots, max 2 per UTC and Pacific day, after the last used slot (2027-01-17 01:00Z, checked with yt-sched-list run 50214690366). Run 50217005053, 7/7 uploaded, no quota error.
| slot (UTC) | Short | video id |
|---|---|---|
| 2027-01-17 20:00 | gs15 | LrbnoYOlD3Q |
| 2027-01-18 01:00 | gs24 | ZSsonCws5ZQ |
| 2027-01-18 20:00 | gs16 | LClZW2d_BEI |
| 2027-01-19 01:00 | gs25 | R7VYHiolYWw |
| 2027-01-19 20:00 | gs17 | vQ0A2jRfZYY |
| 2027-01-20 01:00 | gs26 | _68NcjWJjms |
| 2027-01-20 20:00 | gs27 | B7k9tqQ_Ik8 |
Descriptions link the matching part film; first comments queued (content/pending, +6 min after publish).

## Related-video linking (PC runner)
D:\_Organizer\yt\todo_gc_recut_20261218.json + D:\_Organizer\queue\yt_run_gc_recut_20261218.bat (yt_link_pc3.py = yt_link_pc2.py with its own result file), report D:\_Organizer\reports\yt_run_gc_recut_20261218.txt: LINKED 7 of 7 (P2 Shorts -> The People Who Were Already Home; P3 Shorts -> Two Airliners, a Dam).

## Blockers
None. Comments on the 7 Shorts stay pending until each is public (yt-followup).

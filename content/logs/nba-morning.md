# NBA morning monitor log


## 2026-11-14 13:57 UTC ACTION
- Market term: review revert. audit_market_coverage (run 43601986214) VERDICT NOT READY, 24 dates pooled: coverage 13.3% (ref 64.3%), depth 1.71 (ref 2.11), player match 13.6% (<95%). 11-13 alone: coverage 36.3%, depth 2.33. 11-13 window rungs 2,510, avg 2.33 books.
- Pipelines: P2A 11-14 success (03:31-03:43 PT); P2A/P2B/P3 11-13 all success (P3 claimed 13:16 PT, workflow_dispatch); P3 11-13 no soft-step failures. Scheduler tick 48s old.
- PP 11-13 (PLAY): 5 slips (all graded_void), 5u staked, 0 returned, net -5u, ROI -100%. Season: 102 slips, 102u, 144.5u, +42.5u, ROI +41.7%.
- UD P5 (shadow) 11-13: 4 slips, 4u, 2.25u returned, -1.75u, ROI -43.8%. Season P5 (stake>0): 80 slips, 74u, 99.2u, +25.2u, ROI +34.1%.
- Strategies: no state/cap changes vs 11-13; B_demon_3flex / B_demon_5flex still red (REQUAL HOLD 11-09).
- Edge monitors: PP z 2.70, UD z 1.96, both RUNNING (24 slates), no ALARM.
- Boards 11-14 (5 games): 0 rows for every app so far - watch P2B ~08:06 PT.

[... entries 2026-11-15 through 2026-12-24 condensed in this rewrite; see git history of this file for the full text of each entry ...]

## 2026-12-24 13:58 UTC ACTION
- Verifier FAIL: NBA Final Chain run 51578436343 (11:47Z) failed at step 5 "Verifier (grade phase)": grade.health_rows FAIL - 2026-12-23 evening health = FAIL (f=1, w=2) at 12-24 03:17Z. Other verifier checks PASS.
- Market term: review revert (carried). audit_market_coverage run 51598797298 still in_progress at report time. Last verdict 12-22 (run 51348834531) NOT READY, 61 dates: coverage 21.8%, depth 2.54, player match 6.7%. 12-23 window rungs 3,055, avg 2.44 books.
- Pipelines: P2A 12-23 / P2B 12-23 / P3 12-23 / P2A 12-24 all success. Scheduler tick 39s old. 12-23 slate (15 games) graded.
- PP 12-23 (PLAY): 12 slips, 12u staked, 0.4u returned, net -11.6u, ROI -96.7%. Season PLAY: 274 slips, 274u, 369.45u, +95.45u, ROI +34.8%.
- UD 12-23 (stake>0): H live 11 slips -4.16u; P5 shadow 4 slips -4u. Season P5: 177 slips, 170u, +40.86u, ROI +24.0%.
- Strategies: no state/cap changes. Red: A_wsteals_5flex, B_demon_3flex/5flex. Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. _ROTATION rotation cap 1.
- Edge monitors: PP look-0 z 1.48 RUNNING; UD look-0 z 1.27 RUNNING; no ALARM.
- Boards 12-24 (5 games): 0 rows for every app at 05:53 PT - empty-board flag; same early-morning pattern.

## 2026-12-25 13:58 UTC ACTION
- Verifier FAIL (2nd day running): NBA Final Chain run 51779955732 (11:45Z) failed at step 5 "Verifier (grade phase)": grade.health_rows FAIL - 2026-12-24 evening health = FAIL (f=3, w=2) at 12-25 03:09Z; grade.daily_table PEND (no x_extra_daily rows for 12-24). Which health check failed not pulled.
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 51795346470), queued/in_progress at report time (log 404), VERDICT pending. Last verdict 12-22 NOT READY, 61 dates: coverage 21.8%, depth 2.54, player match 6.7%. 12-24 window rungs 0 (no slate 12-24, not a flag by itself).
- Pipelines: no failed/missing. P2A 12-24 / P2B 12-24 / P3 12-24 (13:16-13:23 PT) / P2A 12-25 (03:31-03:45 PT) all success. Scheduler tick 28s old. P3 12-24 soft-failed grep skipped (12-24 not a slate day).
- Yesterday (12-24): no slate (slate_games: 15 games 12-23, 5 today 12-25, 8 on 12-26); no slips to grade. Season carried: PP PLAY 274 slips, 274u, 369.45u, +95.45u, ROI +34.8%; UD P5 177 slips, 170u, +40.86u, ROI +24.0%.
- Strategies: no state/cap changes vs 12-24 live_state_history (diff empty). Red cap 0: A_wsteals_5flex (RED_STICKY 1, H1_z 2.11), B_demon_3flex/5flex (REQUAL HOLD 11-09). Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. C_wstocks_4flex paper cap 2. _ROTATION rotation cap 1 (steals cool 0.386, turnovers ok 0.507).
- Edge monitors: PP look-60 z 1.36 UNDECIDED (look-30 z 2.83 UNDECIDED); UD look-0 z 1.27 RUNNING (59 slates), look-30 z 1.95 UNDECIDED; no ALARM.
- Boards 12-25 (5 games): prizepicks 4,723, underdog 2,317, sleeper 2,185, betr 2,608, fliff 1,178. No app empty; sportsbooks 0 so far.

# NBA morning monitor log

## 2026-11-29 13:58 UTC ACTION
- Boards 11-29 (10 games): 0 rows for every app (PP, UD, Sleeper, Betr, Fliff) and sportsbooks at 05:53 PT - empty-board flag. Same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window); recheck later.
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 11th day running. Last verdict 11-18 NOT READY, 28 dates. 11-28 window rungs 1,005, avg 2.43 books (non-zero).
- Pipelines: P2A 11-29 success (03:31-03:44 PT); P2A/P2B/P3 11-28 all success (P3 claimed 13:16 PT, finished 13:52 PT). Scheduler tick 24s old. P3 11-28 soft-failed grep NOT done (run outside last-100-runs window). Outside the pipeline: NBA Underdog Token Refresh failed 11-29 04:35 PT; NBA Underdog Login (one-time token) failed 11-28 22:10 and 22:20 PT; a few NBA Research Run failures ~00:36-00:39 PT.
- PP 11-28 (PLAY): 2 slips (P_FB_U3power), 2u staked, 6u returned, net +4u, ROI +200%. Season: 170 slips, 170u, 196.7u, +26.7u, ROI +15.7%.
- UD 11-28: P5 (shadow) 3 slips, 2.5u, -2.5u; H live 3 slips, -3u; T 1 slip +2.93u; C 1 slip -1u; P4 3 slips +1.94u. Season (profit col, stake>0): P5 124 slips, 117u, +20.47u (+17.5%); T 70 slips +21.2u; C 41 slips +13.12u; H 40 slips +34.7u; P4 124 slips +11.3u.
- Strategies: no state/cap changes vs latest live_state_history.
- Edge monitors: PP z 2.83 (look 30, UNDECIDED), UD z 1.95 (look 30, UNDECIDED), no ALARM.

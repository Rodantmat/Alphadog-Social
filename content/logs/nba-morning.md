# NBA morning monitor log


## 2026-11-23 13:58 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 5th day running. Last verdict 11-18 NOT READY, 28 dates. 11-22 window rungs 1,403, avg 2.50 books. Slate date 34 (33 slate dates completed).
- Pipelines: P2A 11-23 success (03:31-03:46 PT); P2A/P2B/P3 11-22 all success (P3 claimed 12:02 PT, finished 12:20 PT). Scheduler tick 46s old. P3 11-22 soft-failed grep NOT done (P3 run not in the visible GitHub run window). Outside the pipeline: ~8 NBA Research Run failures 07:48-07:49 UTC window (00:48 PT), later runs success.
- PP 11-22 (PLAY): 9 slips, 9u staked, 1.2u returned, net -7.8u, ROI -86.7%. Season: 157 slips, 157u, 172.6u, +15.6u, ROI +9.9%.
- UD P5 (shadow) 11-22: 3 slips, 3u, 3.5u returned, +0.5u, ROI +16.7%. Season P5 (paper+shadow, stake>0, profit col): 109 slips, 102.5u, +18.25u, ROI +17.8%. (UD live T/C/H 11-22 not queried.)
- Strategies: no state/cap changes vs 11-22 history. A_wsteals_5flex yellow cap 4 (9 slips, +2.2u), A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1, C_wstocks_4flex paper (-3u). B_demon_3flex / B_demon_5flex red (0 slips). Ten H_P* + H_FB1 active cap 1.
- Edge monitors: PP z 3.09 (33 slates), UD z 2.66 (33 slates), both RUNNING, no ALARM.
- Boards 11-23 (10 games): 0 rows for every app and sportsbook so far (11-22 filled later: PrizePicks 21,857, Underdog 14,392, Sleeper 10,129, Betr 4,431, Fliff 5,790, 10 sportsbooks). Unlike 11-22, sportsbooks are also empty at 05:53 PT. Watch P2B ~08:06 PT.

## 2026-11-24 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 6th day running. Last verdict 11-18 NOT READY, 28 dates. 11-23 window rungs 1,984, avg 2.46 books. Slate date 35.
- Pipelines: P2A 11-24 success (03:31-03:47 PT); P2A/P2B/P3 11-23 all success (P3 claimed 13:17 PT, finished 13:31 PT; P1 11-23 "success/cancelled"). Scheduler tick 6s old. P3 11-23 soft-failed grep NOT done (run outside last-100-runs window). Outside the pipeline: NBA Honest Referee failed 11-23 16:18 PT; NBA Friend Page Run failed 11-23 18:06 PT and 11-23 20:54 PT.
- PP 11-23 (PLAY): 4 slips (H_P1 +5u, H_P10 +2u, H_P3 +0.5u, H_P11 -1u), 4u staked, 10.5u returned, net +6.5u, ROI +162%. Season: 161 slips, 161u, 183.1u, +22.1u, ROI +13.7%.
- UD 11-23: H live 2 slips, 2u, +1.5u. P5 (shadow) 4 slips, 4u, -3u (profit col). Season P5 (paper+shadow): 113 slips, 106.5u, +15.25u, ROI +14.3%. Season live (T+C+H): 89 slips, 89u, +39.5u, ROI +44.3%.
- Strategies: no cap changes. A_wsteals_5flex yellow cap 4, A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1, C_wstocks_4flex paper (CLEAN 21), B_demon_3flex / B_demon_5flex red (REQUAL HOLD 11-09). _ROTATION normal (cap 0): steals ok (ewma 0.506), turnovers ok (0.631).
- Edge monitors: PP z 2.97 (34 slates), UD z 2.39 (34 slates), both RUNNING, no ALARM.
- Boards 11-24 (3 games): 0 rows for every app and sportsbook so far (same early-morning pattern as prior days). Watch P2B ~08:06 PT.

## 2026-11-25 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 7th day running. Last verdict 11-18 NOT READY, 28 dates. 11-24 window rungs 609, avg 2.53 books (3-game slate).
- Pipelines: P2A 11-25 success (03:31-03:42 PT); P2A/P2B/P3 11-24 all success (P3 claimed 13:17 PT, finished 13:26 PT). Scheduler tick ~1 min old. P3 11-24 soft-failed grep NOT done (P3 run outside the visible window). Outside the pipeline: NBA Friend Page Run failed 11-24 15:50 PT (later runs success); NBA Honest Referee failed 11-24 14:44 PT.
- PP 11-24 (PLAY): 1 slip (H_P10_3power_top3, 3/3), 1u staked, 6u returned, net +5u, ROI +500%. Season: 162 slips, 162u, 189.1u, +27.1u, ROI +16.7%.
- UD P5 (shadow) 11-24: 2 slips, 2u, 0 returned, -2u, ROI -100%. Season P5 payout-based (stake>0, graded): 115 slips, 108.5u, 133.93u (payout overstates half-stake rows; profit column not re-queried).
- Strategies: no state/cap changes on the 12 strategies vs 11-23 history. A_wsteals_5flex yellow cap 4 (9 slips, +2.2u), A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1, C_wstocks_4flex paper cap 2 (-3u), B_demon_3flex / B_demon_5flex red (REQUAL HOLD 11-09). CHANGE: _ROTATION state normal -> rotation, live_cap 0 -> 1 (steals ok -> cool, ewma 0.430, trail10 0.338; turnovers ok 0.686).
- Edge monitors: PP z 3.08 (35 slates, look 0), UD z 1.49 (35 slates), both RUNNING (information only), no ALARM.
- Boards 11-25 (9 games): PrizePicks 2,744, Underdog 2,223, Sleeper 1,333, Fliff 602. Betr 0 and all sportsbooks 0 so far (Betr is P3-window only; sportsbooks empty at this hour as on 11-23/11-24). Watch P2B ~08:06 PT.

## 2026-11-26 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 8th day running. Last verdict 11-18 NOT READY, 28 dates. 11-25 window rungs 1,371, avg 2.74 books.
- Pipelines: P2A 11-26 success (03:31-03:46 PT); P2A/P2B/P3 11-25 all success (P3 claimed 13:17 PT, finished 13:29 PT). Scheduler tick 6s old. P3 11-25 soft-failed grep NOT done (run outside visible run window). Outside the pipeline: several NBA Research Run failures 11-26 ~00:25-00:51 PT, later runs success.
- PP 11-25 (PLAY): 2 slips (H_P1 +0.4u, H_P3 +0.4u), 2u staked, 0.8u returned, net -1.2u, ROI -60%. Season: 164 slips, 164u, 189.9u, +25.9u, ROI +15.8%.
- UD 11-25: live 2 slips, 2u, 0 returned, -2u; shadow 10 slips, 10u, +38.99u (profit col). Season P5 (stake>0, profit col): 118 slips, 111.5u, +25.97u, ROI +23.3%.
- Strategies: no state/cap changes vs 11-25 (A_wsteals_5flex yellow cap 4; A_core_3power/A_regular_5power/A_wrebounds_4flex yellow cap 1; C_wstocks_4flex/D_points/A_core_5flex paper; B_demon_3flex/5flex red; _ROTATION rotation cap 1; H_* active cap 1).
- Edge monitors: PP z 2.83 (look 30, UNDECIDED), UD z 1.95 (look 30, UNDECIDED), no ALARM. Note: latest look row is 30 (decided 11-20), lower than the 35 slates logged 11-25.
- Boards 11-26: no games on the slate (Thanksgiving; next slate 11-27) - 0 rows expected.

## 2026-11-27 13:58 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 9th day running. Last verdict 11-18 NOT READY, 28 dates. 11-26 window rungs 0 (no slate, Thanksgiving - not a flag by itself).
- Pipelines: P2A 11-27 success (03:31-03:41 PT); P2A/P2B/P3 11-26 all success (P3 claimed 13:17 PT, finished 13:21 PT, despite no slate 11-26). No failures, no missing P2A. Scheduler tick 12s old. P3 11-26 soft-failed grep NOT done (run outside visible window).
- Yesterday (11-26): no slate (slate_games has 0 games 11-26; 9 on 11-25, 11 today, 5 on 11-28) - no new PP/UD slips to grade. Season totals carried from 11-26 entry: PP 164 slips, +25.9u, ROI +15.8%; UD P5 118 slips, +25.97u, ROI +23.3%.
- Strategies: no state/cap changes vs 11-26 entry (24 strategies: A_wsteals_5flex yellow cap 4; A_core_3power/A_regular_5power/A_wrebounds_4flex yellow cap 1; C_wstocks_4flex cap 2, D_points_3power cap 2, W_core_3power cap 3 paper; B_demon_3flex/5flex red; _ROTATION rotation cap 1; ten H_P* + H_FB1 active cap 1).
- Edge monitors: PP z 3.10 (36 slates, RUNNING information only), UD z 1.95 (36 slates, RUNNING), no ALARM.
- Boards 11-27 (11 games): PrizePicks 4,246, Underdog 3,458, Sleeper 2,077, Betr 1,125, Fliff 1,040. No app empty. Sportsbooks 0 so far (same early-morning pattern; not an app).

## 2026-11-28 13:55 UTC ACTION
- Pipelines: P3 11-27 status CANCELLED (claimed 13:16 PT, finished 14:02 PT; slate day, 11 games) - the only failed/non-success run; P2A 11-27 success, P2B 11-27 success, P2A 11-28 success (03:44-03:56 PT). Scheduler tick 11s old. P3 soft-failed grep NOT done (log not pulled).
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 10th day running. Last verdict 11-18 NOT READY, 28 dates. 11-27 window rungs 2,630, avg 2.33 books (non-zero).
- PP 11-27 (PLAY): 4 slips (graded), 4u staked, 0.8u returned, net -3.2u, ROI -80%. (47 graded_shadow slips, 46u staked, 42.2u payout - not PLAY.) Season: 168 slips, 168u, 190.7u, +22.7u, ROI +13.5%.
- UD P5 (shadow) 11-27: 3 slips, 3u, 0 returned, -3u, ROI -100%. Season P5 (stake>0): 121 slips, 114.5u, payout 148.65u (payout-based; overstates half-stake rows). UD live T/C/H not queried.
- Strategies: no state/cap changes vs 11-27 history. A_wsteals_5flex yellow cap 4; A_core_3power/A_regular_5power/A_wrebounds_4flex yellow cap 1; C_wstocks_4flex paper cap 2 (-3u); B_demon_3flex/5flex red (REQUAL HOLD 11-09); _ROTATION rotation cap 1 (steals cool ewma 0.457, turnovers ok 0.637). H_NP16/NP2/NP3/NP4 rows updated 11-27 21:46 UTC (active cap 1).
- Edge monitors: PP z 3.27 (37 slates, RUNNING information only), UD z 2.14 (37 slates), no ALARM.
- Boards 11-28 (5 games): 0 rows for every app and sportsbook so far (same early-morning pattern as prior days; 11-27 filled later: PP 43,088, UD 27,772, Sleeper 19,271, Betr 9,051, Fliff 11,174, 10 sportsbooks).

## 2026-11-29 13:58 UTC ACTION
- Boards 11-29 (10 games): 0 rows for every app (PP, UD, Sleeper, Betr, Fliff) and sportsbooks at 05:53 PT - empty-board flag. Same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window); recheck later.
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 11th day running. Last verdict 11-18 NOT READY, 28 dates. 11-28 window rungs 1,005, avg 2.43 books (non-zero).
- Pipelines: P2A 11-29 success (03:31-03:44 PT); P2A/P2B/P3 11-28 all success (P3 claimed 13:16 PT, finished 13:52 PT). Scheduler tick 24s old. P3 11-28 soft-failed grep NOT done (run outside last-100-runs window). Outside the pipeline: NBA Underdog Token Refresh failed 11-29 04:35 PT; NBA Underdog Login (one-time token) failed 11-28 22:10 and 22:20 PT; a few NBA Research Run failures ~00:36-00:39 PT.
- PP 11-28 (PLAY): 2 slips (P_FB_U3power), 2u staked, 6u returned, net +4u, ROI +200%. Season: 170 slips, 170u, 196.7u, +26.7u, ROI +15.7%.
- UD 11-28: P5 (shadow) 3 slips, 2.5u, -2.5u; H live 3 slips, -3u; T 1 slip +2.93u; C 1 slip -1u; P4 3 slips +1.94u. Season (profit col, stake>0): P5 124 slips, 117u, +20.47u (+17.5%); T 70 slips +21.2u; C 41 slips +13.12u; H 40 slips +34.7u; P4 124 slips +11.3u.
- Strategies: no state/cap changes vs latest live_state_history.
- Edge monitors: PP z 2.83 (look 30, UNDECIDED), UD z 1.95 (look 30, UNDECIDED), no ALARM.

## 2026-11-30 13:57 UTC ACTION
- Market term: review revert (carried). audit_market_coverage not run: github_trigger_workflow 403 (token lacks actions:write), 12th day running. Last verdict 11-18 NOT READY, 28 dates. Slate date 40 of the season. 11-29 window rungs 2,162, avg 2.44 books (non-zero).
- Strategies: CHANGE vs 11-29 entry (yellow caps): A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex now RED, live_cap 0 (H7 red, RED_STICKY 1, CLEAN 0; updated 11-30 11:40 UTC). live_state_history latest date is 11-29 and already holds the same red rows, so no earlier-slate diff available. C_wstocks_4flex paper cap 2 (CLEAN 27, 3 slips, -3u). B_demon_3flex/5flex red (REQUAL HOLD 11-09). _ROTATION rotation cap 1 (steals cool ewma 0.369, turnovers ok 0.685). H_* active cap 1 (NP101/102/103 rows updated 11-29 20:13 UTC).
- Pipelines: P2A 11-30 success (03:31-03:42 PT); P2A/P2B/P3 11-29 all success (P3 claimed 12:01 PT, finished 12:24 PT, Afternoon Light, all steps success, no soft-step failures). Scheduler tick 9s old. Outside the pipeline: NBA Underdog Login (one-time token) failed 11-29 20:29 PT (run 46353552665); NBA Friend Page Run failed 11-29 14:06 PT and NBA Honest Referee failed 11-29 12:52 PT (later runs success/none).
- PP 11-29 (PLAY): 9 slips (graded + graded_void), 9u staked, 2u returned, net -7u, ROI -77.8%. Season: 179 slips, 179u, 198.7u, +19.7u, ROI +11.0% (38 days).
- UD P5 (shadow) 11-29: 3 slips, 3u, 0 returned, -3u, ROI -100%. Season P5 (stake>0, profit col): 127 slips, 120u, +17.47u, ROI +14.6% (39 days).
- Edge monitors: PP z 3.70 (39 slates, look 0, RUNNING information only), UD z 1.49 (39 slates, RUNNING), no ALARM. Latest look-30 rows (11-20) UNDECIDED.
- Boards 11-30 (7 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (11-29 filled later: PP 33,602, UD 21,107, Sleeper 14,956, Betr 6,768, Fliff 8,652, 10 sportsbooks). P2B ~08:06 PT.

## 2026-12-01 13:59 UTC ACTION
- Market term: review revert. audit_market_coverage triggered OK today (run 46661228328; trigger worked, no 403) VERDICT NOT READY, 40 dates pooled: coverage 20.9% (ref 64.3%), depth 2.59, >=4 books 27.0%, player match 9.4% (<95%). 11-30 alone: coverage 22.1%, depth 2.49. 11-30 window rungs 1,253, avg 2.49 books.
- Pipelines: P2A 12-01 success (03:31-03:51 PT); P2A/P2B/P1/P3 11-30 success (P1 "success/cancelled"; P3 claimed 13:16 PT, finished 13:38 PT). No failures, no missing P2A/P3. Scheduler tick ~1 min old. P3 11-30 soft-failed grep NOT done (run outside last-100-runs window). Outside the pipeline: none failed in the visible window.
- PP 11-30 (PLAY): 6 slips (H_NP101_5p x2, H_NP102_6p x2, H_NP103_6p, H_NP106_5f), 6u staked, 1.25u returned, net -4.75u, ROI -79%. Season: 185 slips, 185u, 199.95u, +14.95u, ROI +8.1%.
- UD 11-30: P5 (shadow) 3 slips, 3u, -2u (profit col); live T 2 slips +2.64u, C 2 slips -2u, H 7 slips 14u -2.64u; P4 shadow 3 slips -1u. Season (profit col, stake>0): P5 130 slips, 123u, +15.47u (+12.6%); T 74 +21.84u; C 46 +8.12u; H 55 +24.06u; P4 130 +7.3u.
- Strategies: no state/cap changes vs 11-30 entry. RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex (RED_STICKY 1, CLEAN 0), B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (CLEAN 28). _ROTATION rotation cap 1 (steals cool ewma 0.454, turnovers ok 0.646). H_* active cap 1.
- Edge monitors: PP z 3.63 (40 slates, RUNNING information only), UD z 0.99 (40 slates, RUNNING), no ALARM. Look-30 rows (11-20) UNDECIDED.
- Boards 12-01 (8 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-02 14:05 UTC ACTION
- Pipelines: P2B 12-01 FAILED (claimed 08:06 PT, finished 09:35 PT; run 46686950684, step "Refit the confidence deduction model" failed, so snapshot/final_hp/price-lines/Certify P2 steps skipped). P2A 12-02 success (03:51-04:10 PT); P2A 12-01 and P3 12-01 success (P3 claimed 13:16 PT, finished 13:41 PT, all steps success). Scheduler tick ~50s old. P3 12-01 soft-failed warning not seen in log grep.
- Market term: review revert. audit_market_coverage (run 46896393355) VERDICT NOT READY, 41 dates pooled: coverage 21.0% (ref 64.3%), depth 2.58, >=4 books 27.0%, player match 9.2% (<95%). 12-01 alone: coverage 23.5%, depth 2.50. 12-01 window rungs 1,732, avg 2.50 books.
- PP 12-01 (PLAY): 7 slips (H_NP101_5p x2, H_NP102_6p x2, H_NP103_6p x2, H_NP110_4f), 7u staked, 0 returned, net -7u, ROI -100%. Season: 192 slips, 192u, 199.95u, +7.95u, ROI +4.1%.
- UD P5 12-01: 3 slips, 3u staked, 3.5u payout (payout-based; half-stake rows overstate). Season P5 payout-based: 133 slips, 126u staked, 152.15u payout.
- Strategies: no state/cap changes vs previous slate. RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex, B_demon_3flex/5flex. C_wstocks_4flex paper cap 2 (CLEAN 29). _ROTATION normal cap 0 (steals ok 0.518, turnovers ok 0.631). H_* active cap 1.
- Edge monitors: PP z 3.83 (41 slates, RUNNING information only), UD z 0.95 (41 slates, RUNNING), no ALARM. Look-30 rows UNDECIDED.
- Boards 12-02 (8 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-03 13:57 UTC ACTION
- Market term: review revert. audit_market_coverage (run 47120505226) VERDICT NOT READY, 42 dates pooled: coverage 21.1% (ref 64.3%), depth 2.57, >=4 books 26.8%, player match 8.9% (<95%). 12-02 alone: coverage 23.6%, depth 2.23. 12-02 window rungs 2,047, avg 2.23 books.
- Pipelines: P2A 12-03 success (03:31-03:48 PT); P2A/P2B/P3 12-02 all success (P2B 12-02 recovered after 12-01 failure; P3 claimed 13:16 PT, finished 13:45 PT). P3 12-02 soft-failed step: slips-screen-warm (run green; also 11-17, 11-21). Scheduler tick 36s old. Today 3 games on the slate.
- PP 12-02 (PLAY): 6 slips (4 graded + 2 graded_void), 6u staked, 2u returned, net -4u, ROI -66.7%. Season: 198 slips, 198u, 201.95u, +3.95u, ROI +2.0%. (39 graded_shadow slips not PLAY.)
- UD P5 12-02 (stake>0): 3 slips, 2.5u staked, 3.5u returned, +1.0u, ROI +40%. Season P5 (stake>0, graded): 136 slips, 128.5u, 155.65u returned, +16.97u (profit col), ROI +13.2%.
- Strategies: no state/cap changes vs previous slate (live_state_history diff empty). RED cap 0: A_core_3power (3 slips, +3u), A_regular_5power (2 slips, -2u), A_wrebounds_4flex (3 slips, 0u), A_wsteals_5flex (9 slips, +2.2u), B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (3 slips, -3u, H1_z -1.96). _ROTATION normal cap 0 (steals ok 0.515, turnovers ok 0.653). H_* active cap 1.
- Edge monitors: PP z 3.86 (42 slates, RUNNING information only), UD z 1.14 (42 slates, RUNNING), no ALARM. Look-30 rows UNDECIDED.
- Boards 12-03 (3 games): 0 rows for every app (PP, UD, Sleeper, Betr, Fliff) and sportsbooks at 05:55 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window). Only PP has 123 rows for 12-05.

## 2026-12-04 13:57 UTC ACTION
- Pipelines: P2B 12-03 FAILED (claimed 08:06 PT, finished 09:20 PT) - only non-success run. P2A 12-04 success (03:31-03:45 PT), P2A 12-03 success, P3 12-03 success (claimed 13:16 PT, finished 13:42 PT). Scheduler tick 12s old. P3 12-03 soft-failed grep NOT done (run outside last-100-runs window). Not pulled: P2B failure step.
- Market term: review revert. audit_market_coverage (run 47348102231) VERDICT NOT READY, 43 dates pooled: coverage 21.1% (ref 64.3%), depth 2.57, >=4 books 26.8%, player match 8.8% (<95%). 12-03 alone: coverage 23.6%, depth 2.48. 12-03 window rungs 728, avg 2.48 books.
- PP 12-03 (PLAY): 1 slip (H_NP104_6f, 5 hits), 1u staked, 2u returned, net +1u, ROI +100%. Season: 199 slips, 199u, 203.95u, +4.95u, ROI +2.5%. (H_NP109_6p graded_quote_skip, not PLAY.)
- UD 12-03: H live 3 slips, 3u, +0.9u; P5 shadow 2 slips, 2u, -2u; P4 shadow 2 slips, -2u; T shadow 1 slip, -1u. Season (profit col, stake>0): P5 138 slips, 130.5u, +14.97u (+11.5%); H 74 slips +23.71u; T 79 +19.78u; C 50 +4.37u; P4 138 +3.74u.
- Strategies: no state/cap changes. RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex (RED_CLEAN 2), B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (CLEAN 31, H1_z -1.48). _ROTATION normal cap 0 (steals ok 0.578, turnovers ok 0.705). H_* active cap 1. live_state_history diff not queried.
- Edge monitors: PP z 3.97 (43 slates, RUNNING information only), UD z 0.87 (43 slates, RUNNING), no ALARM.
- Boards 12-04 (2 games): PrizePicks 1,750, Sleeper 1,100, Betr 752, Fliff 574, Underdog 321. No app empty; sportsbooks 0 so far.

## 2026-12-05 14:00 UTC ACTION
- Market term: review revert. audit_market_coverage (run 47527409086) VERDICT NOT READY, 44 dates pooled: coverage 21.1% (ref 64.3%), depth 2.57, >=4 books 26.8%, player match 8.8% (<95%). 12-04 alone: coverage 27.1%, depth 2.36. 12-04 window rungs 523, avg 2.36 books (non-zero).
- Pipelines: P2A 12-05 success (03:31-03:50 PT); P2A/P2B/P3 12-04 all success (P3 claimed 13:16 PT, finished 13:42 PT). Scheduler tick 14s old. P3 12-04 soft-failed grep NOT done (run id not in visible run window). No failed pipeline.
- PP 12-04 (PLAY): 0 PLAY slips (21 slips all graded_shadow/quote_skip, 21u shadow, 0 payout). Season PLAY (to 12-04 query, graded/void, k<100): 199 slips, 199u, 203.95u, +4.95u, ROI +2.5% (unchanged).
- UD 12-04: P5 0 slips; H 3 slips (live, graded_at set, 1u each) 3u, 0 payout so far, hits 1/3, 3/5, 2/4 - still status live (12-04 slate games pending at last data update).
- Strategies: RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex (RED_STICKY 1, RED_CLEAN 3, last 12-04), B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (3 slips, -3u, H1_z -1.04). _ROTATION rotation cap 1 (CHANGE vs 12-04 entry: state normal -> rotation; steals ok -> cool ewma 0.492, trail10 0.46; turnovers ok 0.667). H_NP109_6p updated 12-04 21:28 UTC (active cap 1).
- Edge monitors: PP z 3.38 (44 slates, RUNNING information only), UD z 0.87 (43 slates, RUNNING), no ALARM.
- Boards 12-05 (4 games, 2 slates tonight): PrizePicks 1,714, Underdog 1,224, Sleeper 1,022, Betr 864, Fliff 546. No app empty.

## 2026-12-06 14:00 UTC ACTION
- Pipelines: P3 12-05 CANCELLED (claimed 13:21 PT, finished 14:47 PT; slate day, 2 games) - only non-success run. P2A 12-06 success (03:31-03:43 PT), P2A/P2B 12-05 success. Scheduler tick 17s old. P3 soft-failed grep NOT done (P3 run not in visible run window).
- Market term: review revert. audit_market_coverage (run 47657539570) VERDICT NOT READY, 45 dates pooled: coverage 21.2% (ref 64.3%), depth 2.57, >=4 books 26.8%, player match 8.8% (<95%). 12-05 window rungs 473, avg 2.30 books (non-zero).
- PP 12-05 (PLAY): 0 PLAY slips (21 graded_shadow, 2.2u payout; 1 graded_quote_skip). Season PLAY (graded/void, k<100): 199 slips, 199u, 203.95u, +4.95u, ROI +2.5% (unchanged).
- UD 12-05 (stake>0): H live 3 slips, 3u, 3.25u returned, +0.25u; P5 shadow 2 slips, 2u, payout 7.0u; P4 shadow 2 slips, payout 5.66u; T shadow 2 slips, payout 2.83u (payouts not scaled on half stakes). Season (payout not null, stake>0): P5 134 slips, 127u, +19.97u (profit col), ROI +15.7%; H 79 slips, 86u, +20.96u, ROI +24.4%.
- Strategies: no state/cap changes vs 12-05 history. RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex (RED_CLEAN 4, H1_z 0.13/0.48/-0.22/1.67), B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (CLEAN 33, H1_z -0.76). _ROTATION rotation -> normal cap 0 (steals ok ewma 0.568, turnovers ok 0.717) vs 12-05 history showing normal. H_* active cap 1.
- Edge monitors: PP z 3.27 (45 slates, RUNNING information only; look-30 UNDECIDED), UD z 1.20 (44 slates, RUNNING; look-30 UNDECIDED), no ALARM.
- Boards 12-06 (7 games): PrizePicks 3,596, Underdog 1,762, Sleeper 2,386, Fliff 1,190. Betr 0 (P3 window only), sportsbooks 0 so far. No app empty except Betr (expected).

## 2026-12-07 13:58 UTC ACTION
- Market term: review revert. audit_market_coverage (run 47835376626) VERDICT NOT READY, 46 dates pooled: coverage 21.2% (ref 64.3%), depth 2.56, >=4 books 26.7%, player match 8.7% (<95%). 12-06 alone: coverage 24.0%, depth 2.44. 12-06 window rungs 1,526, avg 2.44 books (non-zero).
- Pipelines: no failures. P2A 12-07 success (03:31-03:45 PT); P2A/P2B/P3 12-06 all success (P3 claimed 12:01 PT, finished 12:33 PT). Scheduler tick 2s old. P3 12-06 soft-failed grep NOT done (run outside visible run window).
- PP 12-06 (PLAY, k<100): 4 slips (graded), 4u staked, 0 returned, net -4u, ROI -100% (plus 8 graded_backup, 23 graded_shadow, 2.9u payout - not PLAY). Season: 203 slips, 203u, 203.95u, +0.95u, ROI +0.5%.
- UD 12-06 (stake>0): P5 3 slips, 3u, 3.5u payout (+0.5u); T 2 slips, -2u; C 1 slip, -1u; P4 3 slips, -3u. Season P5 (profit col): 137 slips, 130u, +20.47u, ROI +15.7%.
- Strategies: no state/cap changes vs live_state_history. RED cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex, B_demon_3flex/5flex. Paper: A_core_5flex, D_points_3power, C_wstocks_4flex, R_stocks_4power, W_core_3power, W_coredemon_3power. _ROTATION rotation cap 1. 28 H_* active cap 1.
- Edge monitors: PP z 2.54 (46 slates, RUNNING information only; look-30 UNDECIDED), UD z 1.29 (45 slates, RUNNING; look-30 UNDECIDED), no ALARM.
- Boards 12-07 (4 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-08 14:05 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 48074992323) but still in_progress at report time; log unreadable (404 until the run ends), so VERDICT pending. Last verdict 12-07 (run 47835376626) NOT READY, 46 dates: coverage 21.2%, depth 2.56. 12-07 window rungs 858, avg 2.42 books (non-zero).
- Pipelines: P2A 12-08 success (03:31-03:47 PT); P2A/P2B/P3 12-07 success (P3 claimed 13:16 PT, finished 13:40 PT). P1 12-07 status "success/failure" (claimed 11:01 PT, finished 14:36 PT) - mixed result, step not pulled. Scheduler tick 9s old. P3 12-07 soft-failed grep NOT done (run outside visible run window). Outside the pipeline: NBA Honest Referee failed 12-07 18:32 PT; NBA Friend Page Run failed 12-07 20:11 PT.
- PP 12-07 (PLAY): 2 slips (P_FB_U3power, graded 3/3), 2u staked, 6u returned, net +4u, ROI +200% (backup 6 slips +4u/-2u, 18 shadow slips not PLAY). Season: 205 slips, 205u, 209.95u, +4.95u, ROI +2.4%.
- UD P5 12-07 (stake>0): 2 slips, 2u staked, 7.0u payout (payout-based, half-stake rows not scaled). Season P5 payout-based: 139 slips, 132u, 173.15u payout; profit column not re-queried.
- Strategies: no state/cap changes vs live_state_history (diff empty). RED cap 0: A_core_3power (3 slips, +3u), A_regular_5power (2 slips, -2u), A_wrebounds_4flex (3 slips, 0u), A_wsteals_5flex (9 slips, +2.2u), all RED_CLEAN 6, B_demon_3flex/5flex (REQUAL HOLD 11-09). C_wstocks_4flex paper cap 2 (3 slips, -3u). _ROTATION normal cap 0 (steals ok 0.56, turnovers ok 0.563).
- Edge monitors: PP z 2.31 (47 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD z 1.67 (46 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-08 (2 games): PrizePicks 1,811, Underdog 1,283, Sleeper 1,242, Fliff 706. Betr 0 (P3 window only), sportsbooks 0 so far. No app empty except Betr (expected).

## 2026-12-09 14:10 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 48317333916) but still in_progress after ~15 min of waiting; log 404 until the run ends, so VERDICT pending. Last verdict 12-07 (run 47835376626) NOT READY, 46 dates: coverage 21.2%, depth 2.56. 12-08 window rungs 629, avg 2.23 books (non-zero).
- Pipelines: P2A 12-09 success (03:44-03:57 PT); P2A/P2B/P3 12-08 all success (P3 claimed 13:16 PT, finished 13:40 PT). No failed/missing pipeline. Scheduler tick 17s old. P3 12-08 soft-failed grep NOT done (P3 run outside visible run window). Outside the pipeline: one NBA Research Run failed 12-09 03:38 PT and a pages-build failure 03:50 PT (later runs success).
- PP 12-08 (PLAY, k<100): 1 slip (graded), 1u staked, 2.8u returned, net +1.8u, ROI +180% (20 graded_shadow slips not PLAY). Season: 206 slips, 206u, 212.75u, +6.75u, ROI +3.3%.
- UD 12-08 (stake>0, profit col): T 1 slip +2.17u; P4 shadow 2 slips +1.17u; H live 1 slip -1u; no P5 slips. Season P5 (profit col): 139 slips, 132u, +25.47u, ROI +19.3%; T 81 +19.78u; H 80 +19.96u; C 51 +3.37u; P4 143 +3.57u.
- Strategies: no state/cap changes vs live_state_history (diff empty); RED cap 0 set (A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex, B_demon_3flex/5flex) unchanged.
- Edge monitors: PP z 2.20 (48 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD z 1.67 (46 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-09: no slate today (slate_games has 0 games 12-09; 13 games 12-10) - 0 rows expected, not a flag.

## 2026-12-10 13:56 UTC ACTION
- Market term: review revert. audit_market_coverage (run 48561214272) VERDICT NOT READY, 48 dates pooled: coverage 21.3% (ref 64.3%), depth 2.56, >=4 books 26.7%, player match 8.5% (<95%). 12-08 alone: coverage 28.5%, depth 2.23. 12-09 window rungs 0 (no slate 12-09, not a flag).
- Pipelines: no failures. P2A 12-10 success (03:31-03:43 PT); P2A/P2B/P3 12-09 success (P3 claimed 13:16 PT, finished 13:23 PT, despite no slate 12-09). Scheduler tick 10s old. P3 soft-failed grep skipped (12-09 not a slate day).
- Yesterday (12-09): no slate (slate_games: 2 games 12-08, 13 games today 12-10). Latest slate 12-08 already logged 12-09 (PP +1.8u; UD T +2.17u, H -1u; UD P5 none). No new slips to grade. Note: UD 12-08 stake>0 rows: 4 slips, 4u staked, 6.34u payout (payout-based).
- Strategies: no state/cap changes vs live_state_history. RED cap 0: A_core_3power (3 slips, +3u), A_regular_5power (2, -2u), A_wrebounds_4flex (3, 0u), A_wsteals_5flex (9, +2.2u, H1_z 1.7); all RED_CLEAN 8, last 12-09. C_wstocks_4flex paper cap 2 (3 slips, -3u, H1_z -0.76). _ROTATION normal cap 0 (steals ok 0.626, turnovers ok 0.57). B_demon_3flex/5flex red (REQUAL HOLD 11-09). H_* active cap 1.
- Edge monitors: PP z 2.20 (48 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD z 1.67 (46 slates, RUNNING; look-30 UNDECIDED), no ALARM.
- Boards 12-10 (13 games): betr 2,065, fliff 1,100, prizepicks 3,815, sleeper 2,215, underdog 3,998. No app empty; sportsbooks 0 so far.
- LOG NOTE: an earlier write this run accidentally replaced the log with a stub; the full history above was restored from the version read at the start of the run.

## 2026-12-12 13:59 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 48982167907) but still in_progress at report time (log 404 until finish), VERDICT pending. Last verdict 12-10 (run 48561214272) NOT READY, 48 dates: coverage 21.3%, depth 2.56. 12-11 window rungs 236, avg 2.44 books (non-zero; 12-11 had no slate_games rows).
- Pipelines: no failures. P2A 12-12 success (03:31-03:44 PT); P2A/P2B/P3 12-11 all success (P3 claimed 13:16 PT, finished 13:24 PT). Scheduler tick 10s old. No 12-11 morning log entry exists (12-11 run missing), so the 12-10 slate result is reported here. P3 soft-failed grep skipped (12-11 not a slate day).
- Yesterday (12-11): no slate (slate_games: 13 games 12-10, 8 games today 12-12). Latest slate 12-10 results: PP PLAY 6 slips (graded), 6u staked, 0 returned, net -6u, ROI -100% (11 graded_backup 4.65u payout, 23 graded_shadow, not PLAY). Season PP: 212 slips, 212u, 212.75u, +0.75u, ROI +0.4%.
- UD P5 12-10 (stake>0): 3 slips, 3u, 0 returned, -3u, ROI -100%. Season P5 (payout-based, payout not null): 142 slips, 135u staked, 173.15u payout (payout overstates half-stake rows). UD live T/C/H not queried.
- Strategies: A_core_3power, A_regular_5power, A_wrebounds_4flex RED -> yellow cap 1 (RED_RELEASED_CLEAN 12-11; already in 12-11 history, no change vs latest history row). A_wsteals_5flex red cap 0 (RED_STICKY 1, 9 slips +2.2u, H1 yellow z 2.08). C_wstocks_4flex paper cap 2 (3 slips, -3u). _ROTATION normal cap 0 (steals ok 0.536, turnovers ok 0.569). B_demon_3flex/5flex red (REQUAL HOLD 11-09).
- Edge monitors: PP z 1.76 (49 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD z 1.63 (47 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-12 (8 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-13 13:58 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 49117923417) but queued/not finished, log 404, VERDICT pending. Last verdict 12-10 (run 48561214272) NOT READY, 48 dates: coverage 21.3%, depth 2.56. 12-12 window rungs 1,776, avg 2.46 books (non-zero).
- Pipelines: no failures. P2A 12-13 success (03:31-03:49 PT); P2A/P2B/P3 12-12 all success (P3 claimed 13:16 PT, finished 13:42 PT). Scheduler tick 7s old. P3 12-12 soft-failed grep NOT done (P3 run outside visible run window).
- PP 12-12 (PLAY, k<100): 6 slips (5 graded + 1 void: H_NP101_5p, H_NP102_6p, H_NP102_6p_2, H_NP103_6p, H_NP103_6p_2, H_NP107_6f; hits 3-4 each), 6u staked, 0 returned, net -6u, ROI -100% (36 graded_shadow slips, 35u, 51.8u payout - not PLAY). Season: 218 slips, 218u, 212.75u, -5.25u, ROI -2.4%.
- UD P5 12-12 (stake>0): 3 slips, 3u, 3.5u returned, +0.5u, ROI +16.7%. Season P5 (payout not null, profit col): 145 slips, 138u, 176.65u payout, +22.97u, ROI +16.6%. UD live T/C/H not queried.
- Strategies: no state/cap changes vs 12-12 live_state_history. A_core_3power, A_regular_5power, A_wrebounds_4flex yellow cap 1 (CLEAN 1, H1_z 0.64/0.79/0.24); A_wsteals_5flex red cap 0 (RED_STICKY 1, RED_CLEAN 1, H1_z 1.96). C_wstocks_4flex paper cap 2 (CLEAN 40, -3u). _ROTATION normal cap 0 (steals ok 0.606, turnovers ok 0.588). B_demon_3flex/5flex red (REQUAL HOLD 11-09). H_NP101/102/103/107 rows updated 12-12 21:31 UTC (active cap 1).
- Edge monitors: PP look-0 z 1.99 (50 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD look-0 z 1.73 (48 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-13 (6 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-14 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 49302017020) but still in_progress at report time (log 404 until finish), VERDICT pending. Last verdict 12-10 (run 48561214272) NOT READY, 48 dates: coverage 21.3%, depth 2.56. 12-13 window rungs 1,166, avg 2.41 books (non-zero).
- Pipelines: no missing/failed pipeline_runs. P2A 12-14 success (04:56-05:17 PT; first P2A attempt run 49288518427 at 04:41 PT failed in the "claim" workflow, re-run 04:55 PT succeeded); P2A/P2B/P3 12-13 all success (P3 claimed 11:31 PT, finished 12:23 PT). Scheduler tick 30s old. P3 12-13 soft-failed grep NOT done (P3 run outside visible run window). Outside the pipeline: NBA Honest Referee failed 12-14 03:57 PT; NBA Friend Page Run failed 12-14 05:32 PT.
- PP 12-13 (PLAY, k<100): 4 slips (P_B4_4flex +0.5u, P_FB_U3power x2 0, P_FB_U6flex -0.6u), 4u staked, 1.9u returned, net -2.1u, ROI -52.5%. Season: 222 slips, 222u, 214.65u, -7.35u, ROI -3.3%. (graded_backup 11 slips, graded_shadow 22 slips - not PLAY.)
- UD P5 12-13 (shadow, stake>0): 2 slips, 2u, 0 returned, -2u, ROI -100%. Season P5 (payout-based, stake>0): 147 slips staked 140u... prior to 12-13 153 slips/145.5u/176.65u incl. paper+shadow; profit column not re-queried. UD live T/C/H not queried.
- Strategies: no state/cap changes vs live_state_history of the previous slate (diff empty). A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1; A_wsteals_5flex red cap 0 (RED_STICKY 1, 9 slips, +2.2u, H1 yellow z 2.12); C_wstocks_4flex paper cap 2 (3 slips, -3u); B_demon_3flex/5flex red (REQUAL HOLD 11-09). _ROTATION normal cap 0 (steals ok 0.569, turnovers ok 0.567).
- Edge monitors: PP look-0 z 1.91 (51 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD look-0 z 1.45 (49 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-14 (slate, 11 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window). 12-13 board total 88,324 rows.

## 2026-12-15 13:55 UTC ACTION
- MISSING GRADE: P2A 12-15 pipeline_runs = failure (run 49526695944, claimed 03:13 PT, ended 03:19 PT; step "Baseline inputs - season files, quarters, schedule": RuntimeError period fetch failed 2026-27 Q2 http 403). All grading steps skipped, so 12-14 slate (11 games) is UNGRADED: PP live_slips 12-14 all still placed/placed_shadow (9 PLAY H_NP slips, 9u staked; shadow rest); UD 12-14 stake>0 rows ungraded (P5 3, H 8, P4 3, C 2, T 1). Two earlier P2A attempts at 02:56 and 03:12 PT also failed. Retry run 49526869788 (03:20 PT) did nothing: "already claimed ... status failure" (needs force=true; not done, read-only). Also soft-failed: matchup-shards.
- Other pipelines: P2A/P2B/P3 12-14 success; P1 12-14 "failure/failure" (claimed 11:01 PT, finished 13:49 PT, step not pulled). Scheduler tick ~35s old. P3 12-14 soft-failed grep NOT done (run outside visible run window). Outside pipeline: NBA Honest Referee failed 02:18 PT; NBA Friend Page Run failed 03:56 PT.
- Results: no 12-14 result possible (ungraded). Last graded slate 12-13 carried: PP season 222 slips, -7.35u, ROI -3.3%; UD P5 season ~+22.97u (as 12-13 entry).
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 49555969135) but in_progress at report time, VERDICT pending. Last verdict 12-10 NOT READY, 48 dates. 12-14 window rungs 2,356, avg 2.38 books (non-zero).
- Strategies: no state/cap changes vs live_state_history (latest 12-13). A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1 (CLEAN 2); A_wsteals_5flex red cap 0 (H1_z 2.12, RED_CLEAN 0, STICKY 1); C_wstocks_4flex paper cap 2; B_demon_3flex/5flex red (REQUAL HOLD 11-09); _ROTATION normal cap 0 (steals ok 0.569, turnovers ok 0.567).
- Edge monitors: PP look-0 z 1.91 (51 slates, RUNNING), look-30 z 2.83 UNDECIDED; UD look-0 z 1.45 (49 slates, RUNNING), look-30 z 1.95 UNDECIDED; no ALARM (latest rows still 12-14 pre-grade).
- Boards 12-15 (2 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-17 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 50068698009), still in_progress at report time (log 404 until finish), VERDICT pending. Last verdict 12-10 (run 48561214272) NOT READY, 48 dates: coverage 21.3%, depth 2.56. 12-16 window rungs 2,907, avg 2.40 books (non-zero).
- Pipelines: no failed/missing runs. P2A 12-17 success (03:31-03:45 PT); P2A 12-16, P2B 12-16, P3 12-16 all success (P3 claimed 18:11 PT 12-16, finished 18:36 PT). Scheduler tick 26s old. P3 12-16 soft-failed grep NOT done (run outside visible run window).
- PP 12-16 (PLAY, k<100): 0 PLAY slips (9 graded_quote_skip, 43 graded_shadow). Season PLAY: 231 slips, 231u, 291.65u returned, +60.65u, ROI +26.3% (12-14 slate now graded after the 12-15 P2A failure: +9 slips vs 12-13 entry).
- UD P5 12-16 (stake>0): 4 slips, 4u, 32.39u payout, +28.39u, ROI +710%. Other: P4 4 slips +21.39u, C 3 slips -1.66u, T 3 slips -3u, H 1 slip +0.4u. Season P5 (payout not null, profit col): 155 slips, 148u, +45.36u, ROI +30.6%.
- Strategies: no state/cap changes vs previous live_state_history (diff empty). A_core_3power, A_regular_5power, A_wrebounds_4flex paper cap 2 (CLEAN 5, H1_z 1.66/1.76/1.90); A_wsteals_5flex red cap 0 (RED_STICKY 1, RED_CLEAN 0, H1 yellow z 2.93); C_wstocks_4flex paper cap 2 (3 slips, -3u); B_demon_3flex/5flex red (REQUAL HOLD 11-09). _ROTATION normal cap 0 (steals ok 0.536, turnovers ok 0.538).
- Edge monitors: PP look-0 z 1.86 (54 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD look-0 z 1.50 (52 slates, RUNNING; look-30 z 1.95 UNDECIDED), no ALARM.
- Boards 12-17 (3 games): fliff 58, prizepicks 246, sleeper 157, underdog 161. Betr 0 (P3 window only) and sportsbooks 0 so far. No app empty except Betr (expected).

## 2026-12-18 13:56 UTC ACTION
- Market term: review revert. audit_market_coverage (run 50309301509) VERDICT NOT READY, 56 dates pooled: coverage 21.6% (ref 64.3%), depth 2.54 (ref 2.11), >=4 books 26.6%, player match 7.3% (<95%). 12-17 window rungs 674, avg 2.42 books (non-zero).
- Pipelines: no failed/missing runs. P2A 12-18 success (03:31-03:46 PT); P2A/P2B/P3 12-17 success (P3 claimed 13:16 PT, done 14:22 PT). Scheduler tick 47s old. P3 12-17 soft-failed grep NOT done (P3 run not located in recent run list).
- PP 12-17 (PLAY, k<100): 3 slips, 3u, 2u returned, net -1u, ROI -33%. Season PLAY: 234 slips, 234u, 293.65u returned, +59.65u, ROI +25.5%.
- UD P5 12-17 (stake>0): 2 slips, 2u, 3.5u returned, +1.5u, ROI +75%. Season P5: 164 slips, 156.5u, 212.54u returned, +56.04u, ROI +35.8%.
- Strategy changes vs 12-16: A_regular_5power paper cap2 -> yellow cap1; A_wrebounds_4flex paper cap2 -> yellow cap1; _ROTATION normal cap0 -> rotation cap1 (steals ewma 0.471 cool, turnovers 0.472 cool). A_wsteals_5flex red cap0 (RED_STICKY 1); B_demon_3flex/5flex red (REQUAL HOLD 11-09); A_core_3power/C_wstocks_4flex paper cap2 unchanged.
- Edge monitors: PP look-0 z 1.44 (55 slates, RUNNING info only; look-30 z 2.83 UNDECIDED); UD look-0 z 1.72 (53 slates, RUNNING; look-30 z 1.95 UNDECIDED). No ALARM.
- Boards 12-18 (12 games): fliff 170, prizepicks 1735, sleeper 345, underdog 1831; Betr 0 and sportsbooks 0 so far (Betr fills in P3 window; 12-17 had 2,496 rows).

## 2026-12-19 13:57 UTC ACTION
- MISSING GRADE: P2A 12-19 pipeline_runs = failure (run 50483231698, claimed 03:45 PT, ended 03:50 PT; step "Baseline inputs - season files, quarters, schedule": NBA schedule scrape FAILED, http 403 for stats.nba.com scheduleleaguev2 2026-27, exit 1; all grading steps skipped). First attempt run 50481942225 also failed; retry run 50483318361 (03:51 PT) did nothing: "already claimed ... status failure" (needs force=true; not done, read-only). 12-18 slate (12 games) is UNGRADED: PP live_slips 12-18 = 11 placed (11u) + 44 placed_shadow (43u), 0 graded; UD 12-18 stake>0 graded rows 0.
- Other pipelines: P2B 12-18 FAILED (claimed 08:06 PT, finished 09:06 PT; step not pulled). P2A 12-18 and P3 12-18 success (P3 claimed 13:16 PT, finished 13:42 PT). Scheduler tick 32s old. P3 12-18 soft-failed grep NOT done (run outside visible run window).
- Results: none possible (ungraded). Last graded slate 12-17 (carried): PP season PLAY 234 slips, +59.65u, ROI +25.5%; UD P5 164 slips, +56.04u, ROI +35.8%.
- Strategies: no state/cap changes vs live_state_history (12-17): A_core_3power/C_wstocks_4flex paper cap 2; A_regular_5power/A_wrebounds_4flex yellow cap 1; A_wsteals_5flex red cap 0; B_demon_3flex/5flex red; _ROTATION rotation cap 1; H_* active cap 1.
- Edge monitors: PP look-0 z 1.44 (55 slates, RUNNING info only; look-30 z 2.83 UNDECIDED); UD look-0 z 1.72 (53 slates, RUNNING; look-30 z 1.95 UNDECIDED). No ALARM (not refreshed by the failed P2A).
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 50495453078) but still queued at report time, VERDICT pending. Last verdict 12-18 (run 50309301509) NOT READY, 56 dates: coverage 21.6%, depth 2.54. 12-18 window rungs 2,720, avg 2.57 books (non-zero).
- Boards 12-19 (4 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window). 12-18 filled: PP 43,837, UD 27,740, Sleeper 20,079, Betr 8,165, Fliff 11,562, 11 sportsbooks.

## 2026-12-20 13:56 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 50633837902), still in_progress at report time (log 404 until finish), VERDICT pending. Last verdict 12-18 (run 50309301509) NOT READY, 56 dates: coverage 21.6%, depth 2.54. 12-19 window rungs 808, avg 2.65 books (non-zero).
- Boards 12-20 (10 games): prizepicks 378, underdog 763; sleeper, betr, fliff and sportsbooks 0 at 05:52 PT - empty-board flag, same early-morning pattern as prior days (12-19 filled: PP 13,496, UD 9,139, Sleeper 6,493, Betr 2,985, Fliff 3,808, 11 sportsbooks).
- Pipelines: no failed/missing runs. P2A 12-20 success (03:31-03:44 PT) and it caught up the 12-18 grade; P2B/P2A/P3 12-19 success (P3 claimed 13:16 PT, finished 13:34 PT). Scheduler tick 39s old. P3 12-19 soft-failed grep NOT done (P3 run not in visible run window).
- PP 12-19 (PLAY, k<100): 3 slips (H_NP101_5p, H_NP103_6p, H_NP105_6p), 3u, 0 returned, net -3u, ROI -100%. Late grade 12-18: 11 slips, 11u, 37.9u returned, +26.9u. Season PLAY: 248 slips, 248u, 331.55u returned, +83.55u, ROI +33.7%.
- UD P5 12-19 (shadow, stake>0): 3 slips, 3u, 0 returned, -3u, ROI -100%. Other 12-19: H live 4 slips 4u, 1.4u returned (-2.6u); C 1 slip +0.09u; P4 3 slips -3u; T 2 slips -2u. Season P5 (stake>0, payout-based, overstates half-stake rows): 170 slips, 162.5u, 216.04u returned.
- Strategies: no state/cap changes vs live_state_history (diff empty). A_core_3power/A_regular_5power/A_wrebounds_4flex yellow cap 1; A_wsteals_5flex red cap 0 (9 slips, +2.2u, H1_z 3.47, RED_CLEAN 0); C_wstocks_4flex paper cap 2 (3 slips, -3u); B_demon_3flex/5flex red (REQUAL HOLD 11-09); _ROTATION rotation cap 1 (steals cool 0.414, turnovers cool 0.499); H_* active cap 1.
- Edge monitors: PP look-0 z 1.26 (57 slates, RUNNING information only; look-30 z 2.83 UNDECIDED), UD look-0 z 1.75 (55 slates, RUNNING; look-30 z 1.95 UNDECIDED). No ALARM.

## 2026-12-21 13:57 UTC ACTION
- Market term: review revert. audit_market_coverage (run 50815618531) VERDICT NOT READY, 59 dates pooled: coverage 21.8% (ref 64.3%), depth 2.54, >=4 26.6%, player match 6.9% (<95%). 12-20 alone: coverage 23.7%, depth 2.64. 12-20 window rungs 2,112, avg 2.64 books.
- Pipelines: P2A 12-21 success (03:31-03:47 PT); P2A/P2B/P3 12-20 success. Scheduler tick 38s old. Yesterday's P3 soft-failed grep not run (log run id not located).
- PP 12-20: 8 slips, 8u staked, 0 returned, net -8u, ROI -100%. Season: 256 slips, 256u, 331.55u returned, +75.55u, ROI +29.5%.
- UD P5 12-20: 4 slips, 4u, 0 returned, net -4u, ROI -100%. Season P5 (graded): 167 slips, 160u staked, 216.04u returned, +56.04u, ROI +35.0%.
- Strategies: no state/cap changes vs 12-20. A_wsteals_5flex RED (cap 0, sticky, H1 z 3.1); yellow: A_core_3power, A_regular_5power, A_wrebounds_4flex (cap 1); B_demon_3flex/5flex red (REQUAL HOLD).
- Edge monitors: PP z 1.25 (58 slates), UD z 1.76 (56 slates), both RUNNING, no ALARM.
- Boards 12-21 (10 games): 0 rows for every app at 05:55 PT (12-20 had all 15 books incl. prizepicks 33,783, underdog 23,169, sleeper 15,557, betr 7,298, fliff 9,110) - first capture expected ~08:06 PT; recheck.

## 2026-12-22 13:58 UTC ACTION
- Market term: review revert. audit_market_coverage (run 51074720413) VERDICT NOT READY, 60 dates pooled: coverage 21.8% (ref 64.3%), depth 2.55, >=4 26.7%, player match 6.8% (<95%). 12-21 alone: coverage 23.1%, depth 2.61; 12-21 window rungs 1,797, avg 2.61 books.
- Pipelines (30h): P2A 12-21 and 12-22 success (12-22 03:31-03:48 PT); P2B 12-21 success; P3 12-21 success; P1 12-21 FAILED (failure/failure, 11:01-13:52 PT). Scheduler tick 33s old. P3 soft-failed grep not run (no run id available).
- PP 12-21 (PLAY, k<100): 6 slips, 6u, 37.5u returned, net +31.5u (H_NP103_6p 6/6 hit; H_NP101_5p, H_NP102_6p, H_NP102_6p_2, H_NP104_6f lost; H_NP104_6f_2 void). Season (since 10-20): 262 slips, 369.05u returned, net +107.05u.
- UD 12-21: live H 10 slips, 10u, 17.09u returned, +7.09u. P5 (shadow) 4 slips, 4u, 3.5u, -0.5u. Season P5 (stake>0): shadow 162 slips +44.66u, paper 16 slips -4.80u; live H 138 slips +11.63u. Unit per config: $1 (linear ladder from 11-25).
- Strategies: no state/cap changes 12-20 vs 12-21. A_wsteals_5flex red (cap 0, sticky); A_core_3power/A_regular_5power/A_wrebounds_4flex yellow cap 1; B_demon_3flex/5flex red (REQUAL HOLD 11-09). Rotation steals/turnovers cool.
- Edge monitors: PP z 1.24 (59 slates), UD z 1.08 (57 slates), both RUNNING, no ALARM.
- Boards 12-22 (3 games): 0 rows for every app so far (latest board date 12-21 for all apps) - empty board flag; prior day boards populated.

## 2026-12-23 13:58 UTC ACTION
- Market term: review revert. audit_market_coverage (run 51348834531) VERDICT NOT READY, 61 dates pooled: coverage 21.8% (ref 64.3%), depth 2.54, >=4 26.6%, player match 6.7% (<95%). 12-22 alone: coverage 23.7%, depth 2.31; 12-22 window rungs 674, avg 2.31 books.
- Pipelines: P2A 12-22 / P2B 12-22 / P3 12-22 / P2A 12-23 all success; scheduler tick 39s old. P3 12-22 soft-failed grep not run.
- PP 12-22 (PLAY statuses): 0 slips (38 rows only graded_shadow 35 / graded_quote_skip 3). Season: 262 slips, 262u, 369.05u back, +107.05u, ROI +40.9%.
- UD P5 12-22: 2 slips, 2u, 7.0u back, +5.0u, ROI +250%. Season P5 (stake>0): 180 slips, 172.5u, 226.54u, +54.04u, ROI +31.3%.
- Strategies: no state/cap changes vs previous slate. Red: A_wsteals_5flex (cap 0, RED_STICKY), B_demon_3flex/5flex (REQUAL HOLD 11-09). Rotation steals cool (ewma 0.438).
- Edge monitors: PP z 1.36 (60 slates) UNDECIDED, UD z 1.28 (58 slates) RUNNING; no ALARM.
- Boards 12-23 (14 games): prizepicks 1434, sleeper 913, fliff 410, underdog 223; betr 0 rows (empty); no sportsbook rows in board_snapshots.

## 2026-12-24 13:58 UTC ACTION
- Verifier FAIL: NBA Final Chain run 51578436343 (11:47Z) failed at step 5 "Verifier (grade phase)": grade.health_rows FAIL - 2026-12-23 evening health = FAIL (f=1, w=2) at 12-24 03:17Z. Other verifier checks PASS (legs 24,418 graded, tracker, daily table 18 rows). Not pulled: which health check failed.
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 51598797298), still in_progress at report time (log 404 until finish), VERDICT pending. Last verdict 12-22 (run 51348834531) NOT READY, 61 dates: coverage 21.8%, depth 2.54, player match 6.7%. 12-23 window rungs 3,055, avg 2.44 books (non-zero).
- Pipelines: P2A 12-23 / P2B 12-23 / P3 12-23 (claimed 13:16 PT, finished 13:46 PT) / P2A 12-24 (03:31-03:47 PT) all success. Scheduler tick 39s old. P3 12-23 soft-failed grep NOT done (P3 run outside visible run window). 12-23 slate (15 games) graded.
- PP 12-23 (PLAY): 12 slips (all graded; hits 2-4, only H_NP104_6f paid 0.4u), 12u staked, 0.4u returned, net -11.6u, ROI -96.7%. Season PLAY (k<100, since 10-20): 274 slips, 274u, 369.45u, +95.45u, ROI +34.8%. (45 graded_shadow, 75.5u payout, not PLAY.)
- UD 12-23 (stake>0): H live 11 slips, 11u, 6.84u returned, -4.16u; P5 shadow 4 slips, 4u, 0 returned, -4u; T shadow 3 slips +0.96u; C shadow 3 slips -2.75u; P4 shadow 4 slips -0.04u. Season P5 (stake>0, profit col): 177 slips, 170u, +40.86u, ROI +24.0%.
- Strategies: no state/cap changes vs 12-23 live_state_history (diff empty). Red: A_wsteals_5flex (cap 0, RED_STICKY 1, H1_z 2.11), B_demon_3flex/5flex (REQUAL HOLD 11-09). Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. C_wstocks_4flex paper cap 2 (CLEAN 51). _ROTATION rotation cap 1 (steals cool ewma 0.386, turnovers ok 0.507).
- Edge monitors: PP look-0 z 1.48 (61 slates, RUNNING information only; look-60 z 1.36 UNDECIDED), UD look-0 z 1.27 (59 slates, RUNNING; look-30 z 1.95 UNDECIDED). No ALARM.
- Boards 12-24 (5 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2026-12-25 13:58 UTC ACTION
- Verifier FAIL (2nd day running): NBA Final Chain run 51779955732 (11:45Z) failed at step 5 "Verifier (grade phase)": grade.health_rows FAIL - 2026-12-24 evening health = FAIL (f=3, w=2) at 12-25 03:09Z; grade.daily_table PEND (no x_extra_daily rows for 12-24). Which health check failed not pulled.
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 51795346470), queued/in_progress at report time (log 404), VERDICT pending. Last verdict 12-22 NOT READY, 61 dates: coverage 21.8%, depth 2.54, player match 6.7%. 12-24 window rungs 0 (no slate 12-24, not a flag by itself).
- Pipelines: no failed/missing. P2A 12-24 / P2B 12-24 / P3 12-24 (13:16-13:23 PT) / P2A 12-25 (03:31-03:45 PT) all success. Scheduler tick 28s old. P3 12-24 soft-failed grep skipped (12-24 not a slate day).
- Yesterday (12-24): no slate (slate_games: 15 games 12-23, 5 today 12-25, 8 on 12-26); no slips to grade. Season carried: PP PLAY 274 slips, 274u, 369.45u, +95.45u, ROI +34.8%; UD P5 177 slips, 170u, +40.86u, ROI +24.0%.
- Strategies: no state/cap changes vs 12-24 live_state_history (diff empty). Red cap 0: A_wsteals_5flex (RED_STICKY 1, H1_z 2.11), B_demon_3flex/5flex (REQUAL HOLD 11-09). Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. C_wstocks_4flex paper cap 2. _ROTATION rotation cap 1 (steals cool 0.386, turnovers ok 0.507).
- Edge monitors: PP look-60 z 1.36 UNDECIDED (look-30 z 2.83 UNDECIDED); UD look-0 z 1.27 RUNNING (59 slates), look-30 z 1.95 UNDECIDED; no ALARM.
- Boards 12-25 (5 games): prizepicks 4,723, underdog 2,317, sleeper 2,185, betr 2,608, fliff 1,178. No app empty; sportsbooks 0 so far.
- LOG NOTE: my first write this run condensed Nov 15-Dec 23 into a placeholder; the full history above was restored in a second write (earlier version also recoverable from git history).


## 2026-12-26 13:58 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 51957160794), still queued/in_progress after ~3 min (log 404 until finish), VERDICT pending. Last verdict 12-22 (run 51348834531) NOT READY, 61 dates: coverage 21.8%, depth 2.54, player match 6.7%. 12-25 window rungs 1,002, avg 2.64 books (non-zero).
- Pipelines: no failed/missing pipeline_runs. P2A 12-25 / P2B 12-25 / P3 12-25 (16:31-16:51 UTC) / P2A 12-26 (03:44-04:03 PT) all success. Scheduler tick 40s old. P3 12-25 soft-failed grep NOT done (run outside visible run window). Verifier: NBA Final Chain run 51942039023 (11:36Z) failed at step 5 "Verifier (grade phase)": grade.daily_table PEND (no x_extra_daily rows 12-25), grade.health_rows WARN (f=0,w=2) at 12-26 03:02Z; later Final Chain runs (12:03Z, 12:04Z) success.
- PP 12-25 (PLAY, k<100): 4 slips (2 graded + 2 graded_void), 4u staked, 0 returned, net -4u, ROI -100% (41 graded_shadow, 40u, 19.3u payout, not PLAY). Season PLAY: 278 slips, 278u, 369.45u returned, +91.45u, ROI +32.9%.
- UD 12-25 (stake>0, profit col): H live 5 slips, 5u, 16.89u returned, +11.89u; P5 shadow 3 slips, 3u, +0.5u; P4 shadow 3 slips +0.85u; T shadow 1 slip +2.85u; C shadow 1 slip +0.09u. Season P5 (stake>0, payout not null): 180 slips, 173u, 230.04u returned, +41.36u, ROI +23.9%.
- Strategies: no state/cap changes vs previous live_state_history (diff empty).
- Edge monitors: PP look-60 z 1.36 UNDECIDED (look-30 z 2.83 UNDECIDED); UD look-60 z 1.39 UNDECIDED (look-30 z 1.95 UNDECIDED); no ALARM.
- Boards 12-26 (8 games): underdog 263, prizepicks 113. Sleeper, Betr, Fliff and sportsbooks 0 at 05:52 PT - empty-board flag for those apps; same early-morning pattern as prior days (fill after P2B ~08:06 PT; Betr in P3 window).
## 2026-12-27 13:58 UTC ACTION
- Pipelines: P2A 12-27 success (03:31-03:44 PT); P2A/P2B/P3 12-26 all success (P3 09:31-10:17 PT). Scheduler tick 40s old. P3 soft-failed grep not run (log unavailable via tool). FAIL: NBA Final Chain run 52103500776 failed at step 5 Verifier (grade): grade.health_rows 12-26 evening=FAIL (f=1,w=4) at 12-27 02:36Z; grade.daily_table PEND (no live-scope x_extra_daily rows 12-26).
- PP 12-26 PLAY (graded, k<100, $1 unit): 6 slips, 6u staked, 7.4u returned, +1.4u, ROI +23%. Season: 284 slips, 284u, 376.85u, +92.85u, ROI +32.7%.
- UD P5 12-26 (stake>0): 4 slips, 4u, 0 returned, -4u, ROI -100%. Season: 191 slips, 183.5u, 230.04u, +46.54u, ROI +25.4%.
- Strategies vs 12-26 history: no state/cap changes. A_wsteals_5flex red (cap 0), A_core_3power / A_regular_5power / A_wrebounds_4flex yellow cap 1, C_wstocks_4flex paper cap 2; B_demon_3flex/5flex red (REQUAL HOLD). _ROTATION steals cool (ewma 0.469), turnovers ok.
- Edge monitors: PP z 1.55 (63 slates), UD z 1.29 (61 slates), both RUNNING (information only), no ALARM.
- Market term: audit run 52118559503 VERDICT: NOT READY - coverage 21.9% < 85% of ref 64.3%; player match 6.4% < 95%. LIVE pooled 64 dates: coverage 21.9%, depth 2.54, >=4 books 26.7%. 12-26 window rungs 1540, avg 2.61 books. FLAG: market term: review revert.
- Boards 12-27 (12 games): 0 rows for every bookmaker at 05:52 PT (12-26 had all apps populated; likely pre-snapshot, recheck after P2B/P3). Flag: empty board.

## 2026-12-28 13:58 UTC ACTION
- Market term: review revert. audit_market_coverage (run 52309162760) VERDICT NOT READY - LIVE pooled 65 dates: coverage 21.9% (ref 64.3%), depth 2.54, >=4 books 26.7%, player match 6.3% (<95%). 12-27 alone: coverage 22.5%, depth 2.64. 12-27 window rungs 2,182, avg 2.64 books.
- Pipelines: no failed/missing. P2A 12-27 / P2B 12-27 / P3 12-27 (12:01-12:31 PT) / P2A 12-28 (03:36-03:58 PT) all success. Scheduler tick 42s old. P3 12-27 soft-failed grep NOT done (run outside visible run window). Verifier not checked.
- PP 12-27 (PLAY, k<100, $1 unit): 8 slips (6 graded + 2 void), 8u staked, 0.4u returned, net -7.6u, ROI -95%. Season PLAY: 292 slips, 292u, 377.25u, +85.25u, ROI +29.2%. (37 graded_shadow, 34u back, not PLAY.)
- UD P5 12-27 (stake>0, shadow): 4 slips, 2.5u staked, 0.29u returned, -2.36u. Season P5 (stake>0, profit col, paper+shadow): 195 slips, 186u, +35.0u, ROI +18.8%. Other 12-27: H live 12 slips 12u, 8.18u back (-3.82u); T 3 slips +1.08u; C 3 slips -3u; P4 4 slips -0.3u.
- Strategies: no state/cap changes vs live_state_history (latest 12-27). Red cap 0: A_wsteals_5flex (RED_STICKY 1, H1_z 2.02), B_demon_3flex/5flex (REQUAL HOLD 11-09). Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. C_wstocks_4flex paper cap 2. _ROTATION rotation cap 1 (steals cool 0.478, turnovers ok 0.561).
- Edge monitors: PP look-60 z 1.36 UNDECIDED, look-0 z 1.41 RUNNING (64 slates); UD look-60 z 1.39 UNDECIDED, look-0 z 1.27 RUNNING (62 slates); no ALARM.
- Boards 12-28 (4 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (12-27 filled: PP 37,350, UD 24,078, Sleeper 17,055, Betr 7,511, Fliff 9,966, 11 sportsbooks).

## 2026-12-29 13:58 UTC ACTION
- Pipelines: P1 12-28 FAILED (failure/failure, claimed 11:01 PT, finished 14:29 PT; step not pulled). P2A 12-28 / P2B 12-28 / P3 12-28 (13:16-13:50 PT) / P2A 12-29 (03:31-03:44 PT) all success. Scheduler tick 34s old. P3 12-28 soft-failed grep NOT done (run id not located). Verifier FAIL: NBA Final Chain run 52522779777 (12:41Z) step 5 grade.health_rows 12-28 evening=FAIL (f=1,w=2) at 12-29 04:40Z; other 6 checks PASS (legs 7,121 graded, 16 live daily rows).
- Market term: review revert. audit_market_coverage dispatched OK (run 52535053115), still queued at report time (log 404), VERDICT pending. Last verdict 12-28 (run 52309162760) NOT READY: pooled 65 dates coverage 21.9%, depth 2.54, player match 6.3%. 12-28 window rungs 944, avg 2.58 books.
- PP 12-28 (PLAY, k<100, $1 unit): 2 slips (graded), 2u staked, 0.4u returned, net -1.6u, ROI -80%. Season PLAY: 294 slips, 294u, 377.65u, +83.65u, ROI +28.5%.
- UD 12-28 (stake>0, payout col): P5 shadow 3 slips, 1.5u staked, 7.0u payout; H live 7 slips, 7u, 4.99u payout; T 3 slips 3u, 3.71u; P4 3 slips 2.0u, 3.71u; C 1 slip 1u, 0. Season P5 not re-queried (12-28 entry: 195 slips, 186u, +35.0u incl. 12-27).
- Strategies: no state/cap changes vs 12-28 (live_state_history latest 12-28). Red cap 0: A_wsteals_5flex (RED_STICKY 1, H1_z 2.07), B_demon_3flex/5flex (REQUAL HOLD 11-09). Yellow cap 1: A_core_3power, A_regular_5power, A_wrebounds_4flex. C_wstocks_4flex paper cap 2 (CLEAN 56). _ROTATION rotation cap 1 (steals cool 0.407, turnovers ok 0.518).
- Edge monitors: PP look-60 z 1.36 UNDECIDED, look-0 z 1.33 RUNNING (65 slates); UD look-60 z 1.39 UNDECIDED, look-0 z 2.33 RUNNING (63 slates); no ALARM.
- Boards 12-29 (9 games): prizepicks 1,951, underdog 782, sleeper 1,209, fliff 590. Betr 0 (P3 window only), sportsbooks 0 so far. No app empty except Betr (expected).

## 2026-12-30 13:58 UTC ACTION
- Market term: review revert. audit_market_coverage dispatched OK (run 52764017821), still queued/in_progress at report time (log 404), VERDICT pending. Last verdict 12-28 (run 52309162760) NOT READY: pooled 65 dates coverage 21.9%, depth 2.54, player match 6.3%. 12-29 window rungs 1,763, avg 2.59 books.
- Pipelines: no failed/missing. P2A 12-29 / P2B 12-29 / P3 12-29 (13:16-13:49 PT) / P2A 12-30 (03:31-03:43 PT) all success. Scheduler tick 32s old. P3 12-29 soft-failed grep NOT done (run not located). Verifier not checked.
- PP 12-29 (PLAY, k<100, $1 unit): 7 slips, 7u staked, 0 returned, net -7u, ROI -100%. Season PLAY: 301 slips, 301u, 377.65u, +76.65u, ROI +25.5%.
- UD P5 12-29 (stake>0, shadow): 3 slips, 3u, 0 returned, -3u. Season P5 (stake>0, graded): 201 slips, 190.5u staked, +34.0u net (237.33u returned), ROI +17.9%.
- Strategies CHANGE vs 12-28 history: A_regular_5power, A_wrebounds_4flex, A_core_3power yellow cap 1 -> RED cap 0 (H7 red, RED_STICKY 1). A_wsteals_5flex red cap 0 (unchanged). C_wstocks_4flex paper cap 2 (3 slips, -3u). B_demon_3flex/5flex red (REQUAL HOLD). _ROTATION rotation (steals cool 0.353, turnovers ok 0.533).
- Edge monitors: PP look-60 z 1.36 UNDECIDED, look-0 z 1.14 RUNNING (66 slates); UD look-60 z 1.39 UNDECIDED, look-0 z 2.32 RUNNING (64 slates); no ALARM.
- Boards 12-30 (6 games): 0 rows for every app and sportsbook at 05:53 PT - empty-board flag; same early-morning pattern as prior days (12-29 filled: PP 32,457, UD 20,550, Sleeper 14,980, Betr 6,135, Fliff 8,868, 11 sportsbooks).

## 2026-12-31 13:55 UTC ACTION
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 52976654098), queued at report time (log 404), VERDICT pending. Last verdict 12-28 NOT READY: pooled 65 dates coverage 21.9%, depth 2.54, player match 6.3%. 12-30 window rungs 1,187, avg 2.62 books (non-zero).
- Pipelines: no failed/missing. P2A 12-30 / P2B 12-30 / P3 12-30 (13:16-13:42 PT) / P2A 12-31 (03:31-03:47 PT) all success. Scheduler tick ~30s old. P3 12-30 soft-failed grep NOT done (run not located).
- PP 12-30 (PLAY, k<100, $1 unit): 5 slips (H_NP101_5p, NP102_6p, NP102_6p_2, NP103_6p, NP104_6f), 5u staked, 0 returned, net -5u, ROI -100%. Season PLAY: 306 slips, 306u, 377.65u, +71.65u, ROI +23.4%. (shadow 40 slips, not PLAY.)
- UD P5 12-30 (stake>0, status shadow): 3 slips, 1.5u staked, 0 returned, -1.0u. Season P5 derived from 12-29 entry: ~204 slips, ~192u, ~+33.0u, ROI ~+17%.
- Strategies: no state/cap changes vs 12-29 history (diff empty). Red cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex (RED_STICKY 1, H1 yellow z 2.2-3.1), B_demon_3flex/5flex (REQUAL HOLD). C_wstocks_4flex paper cap 2 (3 slips, -3u). _ROTATION steals cool 0.325, turnovers ok 0.519. H_* active cap 1.
- Edge monitors: PP look-0 z 1.05 (67 slates, RUNNING info only; look-60 UNDECIDED); UD look-0 z 2.31 (65 slates, RUNNING; look-60 UNDECIDED); no ALARM.
- Boards 12-31 (13 games): prizepicks 163, underdog 411; sleeper, betr, fliff and sportsbooks 0 at 05:52 PT - empty-board flag for those apps; same early-morning pattern as prior days (fill after P2B ~08:06 PT; Betr in P3 window).

## 2027-01-01 13:56 UTC ACTION
- Pipelines: P2B 12-31 FAILED (claimed 07:42 PT, finished 09:28 PT; step not pulled). P2A 12-31 / P3 12-31 (09:31-09:53 PT) / P2A 01-01 (03:31-03:44 PT) success. Scheduler tick 18s old. P3 12-31 soft-failed grep NOT done (run not located).
- PP 12-31 (PLAY, k<100, $1 unit): 8 slips, 8u staked, 0 returned, net -8u, ROI -100%. Season PLAY: 314 slips, 314u, 377.65u, +63.65u, ROI +20.3%.
- UD P5 12-31 (stake>0): 4 slips, 4u staked, 0 payout, -4u. (12-30 P5: 3 slips, 1.5u, -1.0u.) Season P5 not re-queried.
- Strategies: no state/cap changes vs 12-31 history. Red cap 0: A_core_3power, A_regular_5power, A_wrebounds_4flex, A_wsteals_5flex, B_demon_3flex/5flex. Paper: A_core_5flex cap 0, C_wstocks_4flex/D_points_3power cap 2, W_core_3power cap 3, R_stocks_4power cap 1, W_coredemon_3power cap 1. _ROTATION rotation cap 1.
- Edge monitors: PP look-60 z 1.36 UNDECIDED (look-30 z 2.83 UNDECIDED); UD look-60 z 1.39 UNDECIDED (look-30 z 1.95 UNDECIDED); latest rows still 12-26/12-23 decided_at; no ALARM.
- Market term: review revert (carried). audit_market_coverage dispatched OK (run 53147806246), queued at report time (log 404), VERDICT pending. Last verdict 12-28 NOT READY: pooled 65 dates coverage 21.9%, depth 2.54, player match 6.3%. 12-31 window rungs 1,839, avg 2.58 books (non-zero).
- Boards 01-01 (5 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

## 2027-01-02 13:58 UTC ACTION
- MISSING GRADE: P2A 01-02 pipeline_runs = CANCELLED (claimed 03:31 PT, finished 03:48 PT). 01-01 slate (6 games) is UNGRADED: PP live_slips 01-01 = 6 placed + 7 placed_backup + 28 placed_shadow, 0 graded; UD 01-01 stake>0 = 6 live + 10 shadow, payout null. Cancel cause not pulled. No re-run done (read-only).
- Other pipelines: P2A/P2B/P3 01-01 all success (P3 13:16-13:40 PT). Scheduler tick 29s old. P3 01-01 soft-failed grep NOT done. P2B 12-31 failure (logged 01-01) not re-pulled.
- Results: none possible for 01-01 (ungraded). Last graded slate 12-31 (PP: 2 graded + 6 void, 0 returned, net -2u on graded; 43 shadow, not PLAY; UD 12-31: H live 7 slips, 7u, 4.34u payout; shadow 11 slips, 11u, 0 payout). Season totals carried from 01-01 entry: PP PLAY 314 slips, +63.65u, ROI +20.3%.
- Strategies: no differences between live_strategy_state and latest live_state_history (diff empty).
- Edge monitors: PP look-60 z 1.36 UNDECIDED, look-30 z 2.83 UNDECIDED; look-0 z 1.14 RUNNING (68 slates, info only); UD not re-queried; no ALARM.
- Market term: review revert (carried). audit_market_coverage dispatched OK (nba-research-run.yml), result not awaited - VERDICT pending. Last verdict 12-28 NOT READY: pooled 65 dates coverage 21.9%, depth 2.54, player match 6.3%. 01-01 window rungs 1,112, avg 2.56 books (non-zero).
- Boards 01-02 (10 games): 0 rows for every app and sportsbook at 05:52 PT - empty-board flag; same early-morning pattern as prior days (apps fill after P2B ~08:06 PT; Betr in P3 window).

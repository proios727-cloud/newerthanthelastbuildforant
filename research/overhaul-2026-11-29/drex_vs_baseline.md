# Drex vs free classifier (walk-forward) - paper/research only

Run (cwd must be repo): `cd /home/user/newerthanthelastbuildforant && python3 /tmp/claude-0/-home-user-newerthanthelastbuildforant/bcf81532-fc43-5324-adb5-56886fa59adb/scratchpad/overhaul/drex/drex_vs_baseline.py`
(needs scikit-learn; I pip-installed it; network for Binance klines; repo files untouched.)

CONFIRMED data: decisions.jsonl (origin/regime-bot-state) has 2067 kind=regime rows (2061 after candle_t dedupe/labelable), each with full `candle` (20 indicators) and `book` (depth/imbalance) state, probs, q_version. Candles for labels are NOT in the log; fetched from Binance and labelled with review.realized_regime (imported, not reimplemented), same as export_dashboard.
Features (23): ret_1/12/48, atr_pct, atr_ratio_vs_100, realized_vol_24_pct, adx14, rsi14, ema20_slope_pct, bb_width_pct, vol_ratio_vs_50, taker_buy_share, range_pct_last, drawdown_from_48h_high_pct, close_vs_ema20_pct, ema20_vs_ema50_pct, bb_pos (derived scale-free), book spread_bps, imbalance 0.1/0.5/1.0pct, bid/ask btc depth 0.5pct. Drex's own prob is not a feature.
Walk-forward: expanding window, retrain every 24h, train only rows with candle_t + 13 candles <= test-day start, min 200 train rows. Test = 1808 rows from 2026-11-05 23:30 (first ~250 rows are warm-up for everyone). Same rows for all models. Brier = sum over 3 classes of (p-y)^2 (as review.py). Logreg C=0.3; HGB depth 3, 80 iters, lr .05.
Test label mix: CHOPPY 1179 (65.2%), TRENDING 453 (25.1%), PANIC 176 (9.7%).

| model | n | acc | Brier | logloss | TRENDING recall |
|---|---|---|---|---|---|
| Drex (all versions) | 1808 | 0.622 | 0.600 | 1.148 | 0.117 |
| base-rate probs (expanding) | 1808 | 0.652 | **0.506** | **0.860** | 0.000 |
| always-CHOPPY (hard) | 1808 | 0.652 | 0.694 | 2.405 | 0.000 |
| logreg | 1808 | 0.618 | 0.554 | 0.990 | 0.068 |
| HistGB | 1808 | 0.590 | 0.579 | 1.031 | 0.236 |
| blend (Drex+logreg)/2 | 1808 | 0.636 | 0.541 | 0.959 | 0.095 |

Drex by version (test rows): v3 n110 acc .800 Brier .385; v4 n233 .532/.740; v5 n294 .680/.526; v6 n1093 acc .612 Brier .612 logloss 1.129 recall .076; v7 n78 acc .564 Brier .580 logloss .906 recall .310.

Same-row slices (acc / Brier / logloss / trend recall):
- v6 (n1093): Drex .612/.612/1.129/.076; base .637/.518/.873/0; logreg .630/.521/.902/.042; HGB .622/.540/.945/.257; blend .634/.538/.934/.056
- v7 (n78): Drex .564/.580/.906/.310; base .628/.493/.782/0; logreg .590/.582/.919/0; HGB .474/.590/.893/.241; blend .564/.546/.864/.276

Findings
- CONFIRMED (table above): Drex is worse than plain base-rate probabilities on Brier (0.600 vs 0.506) and log loss (1.148 vs 0.860), and on accuracy (0.622 vs 0.652), over all 1808 test rows and in the v6 slice. Drex is overconfident (hard probabilities hurt log loss).
- CONFIRMED: no model has useful TRENDING recall. Drex 11.7% (v7: 31% on only 29 rows); HGB 23.6% but at lower accuracy/Brier.
- CONFIRMED: the free logreg on logged features (Brier .554) beats Drex (.600) but not the base rate (.506). The blend (.541) beats Drex alone but also not the base rate.
- HYPOTHESIS: the logged features carry little out-of-sample signal for this label at ~4 weeks of data (one regime period); more data or better features could change it. Probability calibration (shrinking Drex toward base rate) would likely recover most of the Brier gap - not tested.
- Uncertain: v7 is only 78 rows (no conclusion); 8 days earlier than test start excluded as warm-up; overlapping 12-candle labels make rows autocorrelated, so effective n is smaller than stated and no significance test was run; the test window mixes q_versions 3-7, so the Drex "all" row is not a single policy.

Recommendation: replace-or-recalibrate - Drex raw probs lose to a free base-rate prior (Brier 0.600 vs 0.506, logloss 1.148 vs 0.860); do not keep as-is, and do not swap in logreg (0.554); at minimum shrink/blend Drex with the base rate before using p_panic/p_trending downstream.

# Setups autopsy (paper/research only)

Run (read-only on repo; reuses review.fetch_range, review.r_of, strategies.resolve; Binance data-api.binance.vision reachable):
```
cd /home/user/newerthanthelastbuildforant
S=/tmp/claude-0/-home-user-newerthanthelastbuildforant/bcf81532-fc43-5324-adb5-56886fa59adb/scratchpad/overhaul/setups
git fetch origin regime-bot-state && git show origin/regime-bot-state:state/decisions.jsonl > $S/decisions.jsonl
PYTHONPATH=. python3 $S/setups_autopsy.py $S/decisions.jsonl > $S/out.txt
```
Outcome rules = strategies.resolve (stop wins ties, 96-candle window; "TO" = 96 candles without hit, R=0 gross; none OPEN). Entry assumed at signal close (resolve does not model LIMIT/WAIT fills). 108 signal rows (not 105), all unique trade_ids. Note: "net" columns in the breakdown tables use a conservative cost (20bps fees + 4bps slippage round trip); the "Paper-broker cost model" and filter-combo sections use the actual broker.py cost (20bps fees, +2bps only on MARKET entry).

## CONFIRMED mechanics (code)
- strategies.py: breakout (TRENDING) stop = entry -/+ stop_atr(1.5)*ATR14, target = 3.0*ATR (rr fixed 2.0). mean_reversion (CHOPPY) stop = 1.5*ATR, target = 20-bar mean (rr varies 0.69-~3, median 1.48; requires mean > px+0.5ATR). Stop is always exactly 1.5 ATR (atr_k min=max=1.50 in output), so "stop distance in ATR" has no variance to analyse.
- config.py: allow_shorts=False -> every setup is LONG. PLAYBOOK has no TRENDING-down or PANIC play. Result: 107/108 setups are mean_reversion LONG ("buy below lower 2sd band, RSI<35"); only 1 breakout setup ever.
- risk.py: blocks rr<1 (6 of 108 setups have rr<1 and can never be taken). Size = 0.5% equity / stop distance.
- broker.py: fee 10bps on each leg's notional; slippage 2bps only on MARKET entry; stop/target fills at the exact price (no exit slippage); no time-out/max-hold on an open position (time-out of 96 candles exists only in the review replay). Entry types: MARKET fills at ask+slip; LIMIT rests at bid with ttl 2 candles; WAIT = no order.
- Cost check against the one real trade: entry 60300.94, stop 59817.77 (0.80% stop), r_multiple -1.249 = -1R minus 0.249R of fees (fees 1.99+1.97 / (483.17*0.03308)). So a stop loss costs 1.25R.


## Findings
1. CONFIRMED: the setups lose gross, before costs. 108 setups: 35 TP / 71 SL / 2 TO, win rate 33% (TP/(TP+SL) 33%), avg -0.17R gross, total -18.6R. Breakeven win rate at median rr 1.48 is ~40%, so the strategy is ~7pts under breakeven gross. Costs then take ~0.32R per setup (paper-broker model, mean) -> avg -0.49R net, total -53R. Costs are roughly 2/3 of the loss; the other third is a bad hit rate.
2. CONFIRMED: costs eat a lot because stops are tight in price terms. Median stop is 0.70% (min 0.26%); round-trip fees 20bps = 0.29R median, 0.59R at 0.2-0.4% stops, 0.17R at 1-2% stops. Tight-stop setups (<0.5%, n=25) lose -0.65R gross / -1.26R net avg (conservative cost). Setups with stop >= 0.5% (n=83) are about gross breakeven (-0.03R).
3. CONFIRMED: it is a one-playbook, long-only, falling-knife system in a falling market. BTC went 78.0k -> 58.7k across the sample; 80% of setups fire with EMA20<EMA50. Buying "below lower band" repeatedly into the move: the 11-13/11-14 crash produced 15 stop-outs with 0 wins (-15R gross). Median bars-to-stop is 4 candles (1h), median bars-to-target 7; 13/71 stops hit on the very first candle. MFE: 75% of setups touch +1R at some point within 24h (median MFE 1.9R) - the bounce comes, but after the 1.5 ATR stop is hit.
4. CONFIRMED: Drex entry label discriminates somewhat: WAIT (n=55, Drex says do not enter) avg -0.31R gross, LIMIT -0.07R, MARKET +0.13R (n=11). take_p buckets are NOT monotonic: 0.2-0.5 is worst (-0.36R, n=56), >=0.5 best (+0.41R, n=5), so the 0.65 TAKE threshold is not backed by evidence yet (n too small).
5. CONFIRMED: book_control matters: BUYERS n=45 avg +0.14R gross (42% win), BALANCED n=47 -0.38R, SELLERS n=16 -0.45R. regime_p>=0.8: n=67, +0.05R gross vs regime_p<0.8: n=41, -0.53R.
6. CONFIRMED: signals are clustered (52 of 107 are on consecutive candles; de-clustered to >=8 candles apart n=44, avg -0.10R gross, -0.52R net). Effective n is ~45, not 108. The by-day table shows outcomes are regime-of-the-day dominated (11-15..11-17 +21R; 11-13/14 -15R).
7. CONFIRMED (not an issue): no same-candle stop/target ambiguity (0/108), so tie-breaking does not bias the result.

## Counterfactuals (HYPOTHESIS, in-sample, n~108 with effective n ~45, post-hoc). The tables above (stop 1.0..3.0 ATR, target variants) show:
- Wider stop (same target price) helps monotonically but never reaches positive: 1.0 ATR -0.88R, 1.5 -0.55, 2.0 -0.45, 3.0 -0.33 avg net (conservative cost). Wider stops only convert noise-stops into winners; they do not create edge. Tighter is clearly worse.
- Target 1R at 2.0 ATR stop: -0.40R avg net (44% win). Closer to breakeven but negative; large-rr targets (2R) get 14-17% win rate and lose most.
- Best filter found (HYPOTHESIS, heavy overfit risk, picked after seeing the data): book BUYERS & regime_p>=0.8: n=30, 47% TP, +0.38R gross, +0.12R net (paper cost). Not trustworthy at that n.
- Excluding WAIT: n=53, -0.03R gross, -0.33R net. BUYERS only: +0.14R gross, -0.12R net. Longs-only vs shorts: no short data exists; allow_shorts=False so untestable here.

## Ranked list
DROP / BLOCK (numbers CONFIRMED in-sample, direction HYPOTHESIS):
1. Setups with Drex entry=WAIT: 55 setups, -0.31R gross, -17R total gross. They should not be traded and should not count as setups; they are half of all losses.
2. Setups where stop < 0.5% of price: 25 setups, -0.65R gross; fees alone are 0.4-0.6R. Add a min stop-percent (or min stop in $) filter, e.g. skip if stop_pct < 0.5% (prefer: if fees > ~0.25R).
3. Mean_reversion LONG when book_control is not BUYERS (BALANCED+SELLERS n=63, -0.39R gross, -24.8R) and when regime_p < 0.8 (n=41, -0.53R).
4. rr<1 setups (6): already blocked by risk.py; stop generating them.

FIX:
1. The core design flaw: a single long-only mean-reversion playbook with a 1.5 ATR stop buys falling knives (80% of setups in EMA20<EMA50, 15 stops, 0 wins in the 11-13/14 dump). Add a trend/impulse filter (HYPOTHESIS: skip when prior-24h return < -10 ATR: n=23 -0.33R gross, or EMA20<EMA50 plus falling), or require a stabilization candle before entry. Test on out-of-sample data before shipping.
2. Stop width: 2.0-3.0 ATR (HYPOTHESIS) improves net avg from -0.55R to -0.33..-0.45R but is not sufficient alone; combine with smaller size (already risk-based) and a realistic target (target 1R of the wider stop gave -0.40R).
3. Fee drag: at 0.29R median per round trip, a fixed 1.5 ATR stop on 15m BTC (0.7%) needs ~48% win rate just to break even at rr 1.48. Raise min target distance (skip mean-reversion setups where the mean is < ~1.5R away net of fees) or use maker/limit exits.
4. Breakout (TRENDING) playbook: only 1 sample (a loser, 0.28% stop, 0.85R cost) - nothing can be concluded; with 0.28% stops it will have the same fee problem.
5. Bot logging gap: signal rows record no ATR/stop pct; add them so this can be evaluated without re-fetching candles.

## Uncertainties
- In-sample, one falling-market week (BTC -25%); regime-of-the-day dominates (11-15..17 would show the same playbook winning +21R in the bounce). Effective n ~45 after clustering; all subgroup (n<30) numbers are noise-level.
- Replay assumes entry at signal close for every setup regardless of MARKET/LIMIT/WAIT; actual fills for LIMIT may not occur (ttl 2) and WAIT never trades, so "WAIT" rows are counterfactual R only.
- Time-out: broker has no max hold; 96-candle replay timeouts (n=2) scored 0R gross (cost still charged in net).
- Counterfactual cost uses 24bps round trip; paper-broker is 20bps (+2bps MARKET entry).
- Counterfactual stop/target re-simulation uses ATR at signal bar recomputed from fetched candles (same atr() as bot; warm-up differs slightly from bot's 200-candle window).

---
# Raw script output (out.txt)
signal rows 108, unique trade_id 108

### ALL
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 108 | 35 | 71 | 2 | 0 | 33% | -0.17 | -18.58 | -0.55 | -59.74 |

### playbook
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| breakout | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |
| mean_reversion | 107 | 35 | 70 | 2 | 0 | 33% | -0.16 | -17.58 | -0.54 | -57.89 |

### side
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| LONG | 108 | 35 | 71 | 2 | 0 | 33% | -0.17 | -18.58 | -0.55 | -59.74 |

### regime at signal
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| CHOPPY | 107 | 35 | 70 | 2 | 0 | 33% | -0.16 | -17.58 | -0.54 | -57.89 |
| TRENDING | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |

### playbook x regime
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| ('breakout', 'TRENDING') | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |
| ('mean_reversion', 'CHOPPY') | 107 | 35 | 70 | 2 | 0 | 33% | -0.16 | -17.58 | -0.54 | -57.89 |

### entry type (Drex)
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| LIMIT | 42 | 15 | 25 | 2 | 0 | 38% | -0.07 | -2.87 | -0.44 | -18.57 |
| MARKET | 11 | 5 | 6 | 0 | 0 | 45% | +0.13 | +1.46 | -0.18 | -2.02 |
| WAIT | 55 | 15 | 40 | 0 | 0 | 27% | -0.31 | -17.17 | -0.71 | -39.15 |

### book_control
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| BALANCED | 47 | 13 | 34 | 0 | 0 | 28% | -0.38 | -17.64 | -0.79 | -37.12 |
| BUYERS | 45 | 18 | 25 | 2 | 0 | 42% | +0.14 | +6.25 | -0.17 | -7.61 |
| SELLERS | 16 | 4 | 12 | 0 | 0 | 25% | -0.45 | -7.19 | -0.94 | -15.01 |

### playbook x book_control
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| ('breakout', 'SELLERS') | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |
| ('mean_reversion', 'BALANCED') | 47 | 13 | 34 | 0 | 0 | 28% | -0.38 | -17.64 | -0.79 | -37.12 |
| ('mean_reversion', 'BUYERS') | 45 | 18 | 25 | 2 | 0 | 42% | +0.14 | +6.25 | -0.17 | -7.61 |
| ('mean_reversion', 'SELLERS') | 15 | 4 | 11 | 0 | 0 | 27% | -0.41 | -6.19 | -0.88 | -13.16 |

### reward:risk bucket
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.5-2.0 | 28 | 6 | 22 | 0 | 0 | 21% | -0.42 | -11.86 | -0.80 | -22.32 |
| 2.0-2.5 | 18 | 4 | 13 | 1 | 0 | 24% | -0.25 | -4.47 | -0.60 | -10.75 |
| <1.5 | 56 | 23 | 33 | 0 | 0 | 41% | -0.10 | -5.54 | -0.51 | -28.76 |
| >=2.5 | 6 | 2 | 3 | 1 | 0 | 40% | +0.55 | +3.29 | +0.35 | +2.09 |

### stop distance in ATR
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.5 | 108 | 35 | 71 | 2 | 0 | 33% | -0.17 | -18.58 | -0.55 | -59.74 |

### stop distance %
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.2-0.3% | 2 | 0 | 2 | 0 | 0 | 0% | -1.00 | -2.00 | -1.88 | -3.77 |
| 0.3-0.5% | 23 | 4 | 19 | 0 | 0 | 17% | -0.62 | -14.33 | -1.21 | -27.80 |
| >=0.5% | 83 | 31 | 50 | 2 | 0 | 38% | -0.03 | -2.25 | -0.34 | -28.17 |

### hour UTC (6h blocks)
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 00-05 | 30 | 8 | 22 | 0 | 0 | 27% | -0.25 | -7.40 | -0.65 | -19.37 |
| 06-11 | 19 | 9 | 10 | 0 | 0 | 47% | +0.05 | +1.04 | -0.41 | -7.88 |
| 12-17 | 51 | 16 | 33 | 2 | 0 | 33% | -0.20 | -10.11 | -0.53 | -27.19 |
| 18-23 | 8 | 2 | 6 | 0 | 0 | 25% | -0.26 | -2.11 | -0.66 | -5.30 |

### take_p bucket
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.05-0.2 | 40 | 14 | 24 | 2 | 0 | 37% | -0.03 | -1.10 | -0.39 | -15.61 |
| 0.2-0.5 | 56 | 15 | 41 | 0 | 0 | 27% | -0.36 | -19.91 | -0.72 | -40.45 |
| <0.05 | 7 | 3 | 4 | 0 | 0 | 43% | +0.05 | +0.36 | -0.51 | -3.56 |
| >=0.5 | 5 | 3 | 2 | 0 | 0 | 60% | +0.41 | +2.07 | -0.03 | -0.13 |

### gate decision
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| SKIP | 107 | 35 | 70 | 2 | 0 | 33% | -0.16 | -17.58 | -0.55 | -58.46 |
| TAKE | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.28 | -1.28 |

### regime_p bucket
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.8-0.95 | 62 | 26 | 34 | 2 | 0 | 43% | +0.10 | +5.90 | -0.24 | -15.19 |
| <0.8 | 41 | 8 | 33 | 0 | 0 | 20% | -0.53 | -21.73 | -0.93 | -38.31 |
| >=0.95 | 5 | 1 | 4 | 0 | 0 | 20% | -0.55 | -2.76 | -1.25 | -6.25 |

### Costs
stop_pct median 0.697%  min 0.262%  max 1.584%
atr_k min/max 1.50/1.50
cost R (2*10bps fee + 1*2bps slip) median 0.316  mean 0.349
cost R (fees + 2 legs slip)  median 0.344  mean 0.381  p90 0.606
breakout: median stop 0.281%, median rr 2.00, mean cost R 0.853, gross-win R after cost, breakeven winrate (gross, no cost) 33%, with cost 62%
mean_reversion: median stop 0.703%, median rr 1.47, mean cost R 0.377, gross-win R after cost, breakeven winrate (gross, no cost) 38%, with cost 53%

### Clustering: signals with gap==1 candle to previous: 52/107; gap<=4: 65

### de-clustered (>=8 candles apart)
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| breakout | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |
| mean_reversion | 44 | 17 | 26 | 1 | 0 | 40% | -0.10 | -4.57 | -0.52 | -22.99 |

### Counterfactuals NET of costs (HYPOTHESIS, in-sample, ALL signals regardless of gate)
| scenario | n | avg R net | total R net | win% |
|---|---|---|---|---|
| baseline 1.5 ATR stop, original target | 108 | -0.553 | -59.74 | 32% |
| stop 1.0 ATR, original target price | 108 | -0.884 | -95.48 | 22% |
| stop 2.0 ATR, original target price | 108 | -0.453 | -48.97 | 39% |
| stop 2.5 ATR, original target price | 108 | -0.351 | -37.96 | 45% |
| stop 3.0 ATR, original target price | 108 | -0.329 | -35.49 | 48% |
| stop 1.5 ATR, target 1.0R | 108 | -0.529 | -57.16 | 43% |
| stop 1.5 ATR, target 1.5R | 108 | -0.562 | -60.66 | 32% |
| stop 1.5 ATR, target 2.0R | 108 | -0.863 | -93.16 | 17% |
| stop 2.0 ATR, target 1.0R | 108 | -0.397 | -42.87 | 44% |
| stop 2.0 ATR, target 1.5R | 108 | -0.795 | -85.87 | 19% |
| stop 2.0 ATR, target 2.0R | 108 | -0.832 | -89.87 | 14% |
| stop 3.0 ATR, target 1.0R | 108 | -0.496 | -53.58 | 31% |
| stop 3.0 ATR, target 1.5R | 108 | -0.552 | -59.58 | 20% |
| stop 3.0 ATR, target 2.0R | 108 | -0.542 | -58.58 | 16% |
| breakout only, baseline | 1 | -1.853 | -1.85 | 0% |
| breakout only, stop 2.0 ATR orig target | 1 | -1.639 | -1.64 | 0% |
| breakout only, stop 2.0 ATR, 1R target | 1 | -1.639 | -1.64 | 0% |
| mean_reversion only, baseline | 107 | -0.541 | -57.89 | 33% |
| mean_reversion only, stop 2.0 ATR orig target | 107 | -0.442 | -47.33 | 39% |
| mean_reversion only, stop 2.0 ATR, 1R target | 107 | -0.385 | -41.23 | 44% |
| MR book SELLERS-excluded | 93 | -0.501 | -46.58 | 33% |

### MFE (max favourable excursion in R within 96 candles, ignoring stop)
breakout n 1 median MFE R 14.36 share reaching 1R 100% share reaching target 0%
mean_reversion n 107 median MFE R 1.9 share reaching 1R 75% share reaching target 33%

### Actual taken trade: [('7110349bf8a1', 'STOP', -1.249, 'mean_reversion')]

### Paper-broker cost model (CONFIRMED broker.py: fee 10.0bps each leg on notional; slip only on MARKET entry; stop/target fill at exact price)
mean cost_paper R = 0.320, median 0.287; total R paper-net = -53.17, avg -0.492  (gross avg -0.172)
cost R by stop-% bucket (fees only 20bps round trip):
  stop 0.2-0.4%: n=12 cost=0.590R  gross avg -0.81  paper-net avg -1.40
  stop 0.4-0.7%: n=42 cost=0.376R  gross avg -0.11  paper-net avg -0.48
  stop 0.7-1.0%: n=34 cost=0.246R  gross avg -0.36  paper-net avg -0.60
  stop 1.0-2.0%: n=20 cost=0.167R  gross avg +0.39  paper-net avg +0.22
rr<1 setups: 6 (risk.py blocks rr<1 -> these can never be TAKEn); min rr 0.69; median 1.48

same-candle stop+target ambiguity (resolved as STOP): 0/108
stopped on the very first candle after signal: 13/71 stops
bars to stop: median 4, p25 2, p75 8
bars to target: median 7

### trend at signal (EMA20 vs EMA50)
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| EMA20<EMA50 (downtrend) | 86 | 26 | 58 | 2 | 0 | 31% | -0.19 | -16.32 | -0.56 | -47.83 |
| EMA20>EMA50 (uptrend) | 22 | 9 | 13 | 0 | 0 | 41% | -0.10 | -2.26 | -0.54 | -11.91 |

### prior 96-bar (24h) return in ATR
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| -10..-4 | 35 | 11 | 24 | 0 | 0 | 31% | -0.25 | -8.61 | -0.55 | -19.21 |
| -4..0 | 33 | 13 | 18 | 2 | 0 | 42% | +0.05 | +1.72 | -0.28 | -9.19 |
| <-10 | 23 | 5 | 18 | 0 | 0 | 22% | -0.33 | -7.51 | -0.78 | -18.02 |
| >=0 | 17 | 6 | 11 | 0 | 0 | 35% | -0.25 | -4.18 | -0.78 | -13.32 |

### prior 16-bar (4h) return in ATR
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| -4..-2 | 65 | 18 | 46 | 1 | 0 | 28% | -0.31 | -20.30 | -0.70 | -45.76 |
| <-4 | 18 | 6 | 11 | 1 | 0 | 35% | +0.20 | +3.58 | -0.10 | -1.85 |
| >=-2 | 25 | 11 | 14 | 0 | 0 | 44% | -0.07 | -1.86 | -0.49 | -12.13 |

### by UTC day
| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |
|---|---|---|---|---|---|---|---|---|---|---|
| 11-03 | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.85 | -1.85 |
| 11-04 | 1 | 1 | 0 | 0 | 0 | 100% | +1.24 | +1.24 | +0.60 | +0.60 |
| 11-05 | 2 | 0 | 2 | 0 | 0 | 0% | -1.00 | -2.00 | -1.81 | -3.62 |
| 11-06 | 5 | 2 | 3 | 0 | 0 | 40% | -0.14 | -0.70 | -0.61 | -3.04 |
| 11-08 | 1 | 1 | 0 | 0 | 0 | 100% | +2.01 | +2.01 | +1.70 | +1.70 |
| 11-09 | 1 | 0 | 1 | 0 | 0 | 0% | -1.00 | -1.00 | -1.49 | -1.49 |
| 11-13 | 4 | 0 | 4 | 0 | 0 | 0% | -1.00 | -4.00 | -1.39 | -5.54 |
| 11-14 | 11 | 0 | 11 | 0 | 0 | 0% | -1.00 | -11.00 | -1.34 | -14.74 |
| 11-15 | 7 | 5 | 2 | 0 | 0 | 71% | +0.84 | +5.85 | +0.56 | +3.95 |
| 11-16 | 6 | 6 | 0 | 0 | 0 | 100% | +1.31 | +7.85 | +0.91 | +5.45 |
| 11-17 | 8 | 7 | 1 | 0 | 0 | 88% | +0.99 | +7.94 | +0.67 | +5.38 |
| 11-18 | 8 | 2 | 6 | 0 | 0 | 25% | -0.19 | -1.49 | -0.59 | -4.74 |
| 11-19 | 8 | 1 | 7 | 0 | 0 | 12% | -0.64 | -5.13 | -0.95 | -7.61 |
| 11-20 | 7 | 1 | 6 | 0 | 0 | 14% | -0.72 | -5.01 | -0.92 | -6.46 |
| 11-21 | 8 | 2 | 6 | 0 | 0 | 25% | +0.04 | +0.29 | -0.28 | -2.23 |
| 11-22 | 4 | 0 | 4 | 0 | 0 | 0% | -1.00 | -4.00 | -1.52 | -6.08 |
| 11-24 | 6 | 2 | 4 | 0 | 0 | 33% | -0.27 | -1.61 | -0.61 | -3.64 |
| 11-25 | 5 | 2 | 3 | 0 | 0 | 40% | +0.02 | +0.09 | -0.32 | -1.60 |
| 11-26 | 3 | 3 | 0 | 0 | 0 | 100% | +1.03 | +3.08 | +0.58 | +1.73 |
| 11-27 | 4 | 0 | 2 | 2 | 0 | 0% | -0.50 | -2.00 | -0.81 | -3.26 |
| 11-28 | 5 | 0 | 5 | 0 | 0 | 0% | -1.00 | -5.00 | -1.68 | -8.38 |
| 11-29 | 3 | 0 | 3 | 0 | 0 | 0% | -1.00 | -3.00 | -1.43 | -4.28 |

BTC over the sample: first signal close 78041.86 last 58728.64 ; share of signals in EMA downtrend 80%

### Filter combos (HYPOTHESIS, in-sample, post-hoc; paper-broker cost). n tiny -> do not trust
| filter | n | TP% | gross avg R | gross tot R | net avg R | net tot R |
|---|---|---|---|---|---|---|
| all | 108 | 32% | -0.17 | -18.58 | -0.49 | -53.17 |
| exclude rr<1 (gate would block anyway) | 102 | 32% | -0.16 | -16.53 | -0.48 | -49.10 |
| exclude entry=WAIT | 53 | 38% | -0.03 | -1.41 | -0.33 | -17.68 |
| book BUYERS only | 45 | 40% | +0.14 | +6.25 | -0.12 | -5.59 |
| regime_p >= 0.8 | 67 | 40% | +0.05 | +3.15 | -0.26 | -17.49 |
| book BUYERS & regime_p>=0.8 | 30 | 47% | +0.38 | +11.41 | +0.12 | +3.74 |
| stop >= 0.5% only | 83 | 37% | -0.03 | -2.25 | -0.29 | -24.04 |
| stop >= 0.5% & rr>=1 | 78 | 37% | -0.02 | -1.20 | -0.28 | -21.48 |
| stop >= 0.5% & BUYERS | 39 | 41% | +0.20 | +7.88 | -0.03 | -1.19 |
| EMA downtrend only (falling knife) | 86 | 30% | -0.19 | -16.32 | -0.50 | -42.87 |
| EMA uptrend only (pullback) | 22 | 41% | -0.10 | -2.26 | -0.47 | -10.30 |
| prior-24h return > -4 ATR | 50 | 38% | -0.05 | -2.46 | -0.39 | -19.30 |
| prior-4h return >= -2 ATR (not a fresh dump) | 25 | 44% | -0.07 | -1.86 | -0.42 | -10.42 |

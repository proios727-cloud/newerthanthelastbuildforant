# Review 2026-12-05  (BTCUSDT 15m, last 168h)

- Log integrity: OK (3182 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 47.8%; mean Brier 0.716 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 22 | 53 | 10 |
| CHOPPY | 199 | 293 | 79 |
| PANIC | 0 | 3 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 40 | -0.64 | -25.68 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 8 | -1.0 | -8.0 |
| 0.45 | 4 | -1.0 | -4.0 |
| 0.50 | 2 | -1.0 | -2.0 |
| 0.55 | 1 | -1.0 | -1.0 |
| 0.60 | 1 | -1.0 | -1.0 |
| 0.65 | 0 | — | 0 |
| 0.70 | 0 | — | 0 |
| 0.75 | 0 | — | 0 |
| 0.80 | 0 | — | 0 |
| 0.85 | 0 | — | 0 |
| 0.90 | 0 | — | 0 |

## Realized R by entry type
| entry | n | avg R |
|---|---|---|

## Threshold changes: none (current take 0.65, regime 0.6)

## Question version in use: 7
Worst regime misses written to review-2026-12-05-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-04 20:00Z, BTC 45,500.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-04 20:00Z. flat, EMA20d 61.0k below EMA50d 67.9k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-04 20:00Z. flat, EMA20d 61.0k below EMA50d 67.9k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-04 20:00Z. flat, close 45.5k below EMA50d 67.9k, RSI 17; needs close back above EMA50d
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-04 20:00Z. flat, close 45.5k is 43.6% below the 20d closing high 65.4k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-04 20:00Z. flat, ADX 65 (trending, needs <20), close 45.5k vs lower band 46.1k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,654.49, exposure 100%, entries 1, updated 2026-12-04 20:00Z. long, holds 12 bars after a shock; 6-bar move -2.5 ATR (needs below -4), ATR 2.29x its 100-bar avg (needs >1.3x)

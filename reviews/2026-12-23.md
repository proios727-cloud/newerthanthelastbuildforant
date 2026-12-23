# Review 2026-12-23  (BTCUSDT 15m, last 168h)

- Log integrity: OK (5279 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 52.5%; mean Brier 0.648 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 26 | 80 | 21 |
| CHOPPY | 165 | 320 | 46 |
| PANIC | 0 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 31 | -0.14 | -4.43 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 5 | -0.472 | -2.36 |
| 0.45 | 3 | -1.0 | -3.0 |
| 0.50 | 3 | -1.0 | -3.0 |
| 0.55 | 1 | -1.0 | -1.0 |
| 0.60 | 0 | — | 0 |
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
Worst regime misses written to review-2026-12-23-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-22 20:00Z, BTC 48,034.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-22 20:00Z. flat, EMA20d 48.6k below EMA50d 56.8k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-22 20:00Z. flat, EMA20d 48.6k below EMA50d 56.8k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-22 20:00Z. flat, close 48.0k below EMA50d 56.8k, RSI 74; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-22 20:00Z. flat, close 48.0k is 23.6% below the 20d closing high 59.4k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-22 20:00Z. flat, ADX 26 (trending, needs <20), close 48.0k vs lower band 44.3k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-22 20:00Z. flat, 6-bar move +2.3 ATR (needs below -4), ATR 1.13x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

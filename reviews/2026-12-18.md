# Review 2026-12-18  (BTCUSDT 15m, last 168h)

- Log integrity: OK (4700 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 49.6%; mean Brier 0.651 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 31 | 106 | 9 |
| CHOPPY | 162 | 296 | 53 |
| PANIC | 1 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 36 | +0.18 | +6.61 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 0 | — | 0 |
| 0.45 | 0 | — | 0 |
| 0.50 | 0 | — | 0 |
| 0.55 | 0 | — | 0 |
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
Worst regime misses written to review-2026-12-18-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-17 20:00Z, BTC 44,843.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-17 20:00Z. flat, EMA20d 50.3k below EMA50d 59.2k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-17 20:00Z. flat, EMA20d 50.3k below EMA50d 59.2k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-17 20:00Z. flat, close 44.8k below EMA50d 59.2k, RSI 46; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-17 20:00Z. flat, close 44.8k is 36.5% below the 20d closing high 61.2k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-17 20:00Z. flat, ADX 29 (trending, needs <20), close 44.8k vs lower band 43.2k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-17 20:00Z. flat, 6-bar move +0.7 ATR (needs below -4), ATR 0.83x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

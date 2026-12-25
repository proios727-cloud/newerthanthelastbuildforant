# Review 2026-12-25  (BTCUSDT 15m, last 168h)

- Log integrity: OK (5501 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 61.6%; mean Brier 0.572 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 30 | 41 | 14 |
| CHOPPY | 169 | 376 | 27 |
| PANIC | 1 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 28 | -0.21 | -6.01 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 6 | -0.56 | -3.36 |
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
Worst regime misses written to review-2026-12-25-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-24 20:00Z, BTC 49,213.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-24 20:00Z. flat, EMA20d 48.5k below EMA50d 56.1k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-24 20:00Z. flat, EMA20d 48.5k below EMA50d 56.1k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-24 20:00Z. flat, close 49.2k below EMA50d 56.1k, RSI 68; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-24 20:00Z. flat, close 49.2k is 2.8% below the 20d closing high 50.6k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-24 20:00Z. flat, ADX 52 (trending, needs <20), close 49.2k vs lower band 44.1k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-24 20:00Z. flat, 6-bar move +1.9 ATR (needs below -4), ATR 1.06x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

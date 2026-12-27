# Review 2026-12-27  (BTCUSDT 15m, last 168h)

- Log integrity: OK (5735 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 58.3%; mean Brier 0.619 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 33 | 47 | 15 |
| CHOPPY | 169 | 351 | 42 |
| PANIC | 1 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 27 | -0.49 | -13.32 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 11 | -0.729 | -8.02 |
| 0.45 | 8 | -0.627 | -5.02 |
| 0.50 | 7 | -0.574 | -4.02 |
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
Worst regime misses written to review-2026-12-27-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-26 20:00Z, BTC 49,346.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-26 20:00Z. flat, EMA20d 48.7k below EMA50d 55.6k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-26 20:00Z. flat, EMA20d 48.7k below EMA50d 55.6k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-26 20:00Z. flat, close 49.3k below EMA50d 55.6k, RSI 55; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-26 20:00Z. flat, close 49.3k is 2.5% below the 20d closing high 50.6k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-26 20:00Z. flat, ADX 47 (trending, needs <20), close 49.3k vs lower band 47.1k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-26 20:00Z. flat, 6-bar move -0.7 ATR (needs below -4), ATR 0.78x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

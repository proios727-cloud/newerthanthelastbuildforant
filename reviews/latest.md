# Review 2026-12-29  (BTCUSDT 15m, last 168h)

- Log integrity: OK (5967 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 58.1%; mean Brier 0.635 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 39 | 34 | 17 |
| CHOPPY | 160 | 344 | 63 |
| PANIC | 1 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 24 | -0.16 | -3.77 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 8 | -0.627 | -5.02 |
| 0.45 | 6 | -0.503 | -3.02 |
| 0.50 | 4 | -0.255 | -1.02 |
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
Worst regime misses written to review-2026-12-29-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-28 20:00Z, BTC 49,024.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-28 20:00Z. flat, EMA20d 48.7k below EMA50d 55.1k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-28 20:00Z. flat, EMA20d 48.7k below EMA50d 55.1k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-28 20:00Z. flat, close 49.0k below EMA50d 55.1k, RSI 52; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-28 20:00Z. flat, close 49.0k is 3.2% below the 20d closing high 50.6k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-28 20:00Z. flat, ADX 28 (trending, needs <20), close 49.0k vs lower band 48.1k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-28 20:00Z. flat, 6-bar move -0.3 ATR (needs below -4), ATR 0.80x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

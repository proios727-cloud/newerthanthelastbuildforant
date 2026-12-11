# Review 2026-12-11  (BTCUSDT 15m, last 168h)

- Log integrity: OK (3881 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 58.1%; mean Brier 0.566 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 29 | 45 | 9 |
| CHOPPY | 167 | 354 | 52 |
| PANIC | 0 | 3 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 35 | +0.18 | +6.31 |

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
Worst regime misses written to review-2026-12-11-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-10 20:00Z, BTC 46,920.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-10 20:00Z. flat, EMA20d 54.7k below EMA50d 63.4k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-10 20:00Z. flat, EMA20d 54.7k below EMA50d 63.4k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-10 20:00Z. flat, close 46.9k below EMA50d 63.4k, RSI 37; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-10 20:00Z. flat, close 46.9k is 34.1% below the 20d closing high 62.9k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-10 20:00Z. flat, ADX 18 (range, needs <20), close 46.9k vs lower band 45.9k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-10 20:00Z. flat, 6-bar move -2.8 ATR (needs below -4), ATR 0.85x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

# Review 2026-12-15  (BTCUSDT 15m, last 168h)

- Log integrity: OK (4346 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- No closed trades

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 55.7%; mean Brier 0.605 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 34 | 87 | 7 |
| CHOPPY | 148 | 333 | 47 |
| PANIC | 1 | 2 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 39 | +0.33 | +13.01 |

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
Worst regime misses written to review-2026-12-15-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-14 20:00Z, BTC 45,740.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-14 20:00Z. flat, EMA20d 52.3k below EMA50d 61.0k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-14 20:00Z. flat, EMA20d 52.3k below EMA50d 61.0k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-14 20:00Z. flat, close 45.7k below EMA50d 61.0k, RSI 22; needs close back above EMA50d
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-14 20:00Z. flat, close 45.7k is 34.8% below the 20d closing high 61.7k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-14 20:00Z. flat, ADX 32 (trending, needs <20), close 45.7k vs lower band 46.2k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-14 20:00Z. flat, 6-bar move -2.1 ATR (needs below -4), ATR 0.63x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

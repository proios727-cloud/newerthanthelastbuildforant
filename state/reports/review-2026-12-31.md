# Review 2026-12-31  (BTCUSDT 15m, last 168h)

- Log integrity: OK (6204 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- Paper P&L (closed): -12.61 over 1 trades, win rate 0%

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 54.3%; mean Brier 0.662 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 42 | 62 | 30 |
| CHOPPY | 133 | 316 | 76 |
| PANIC | 0 | 0 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 29 | +0.09 | +2.57 |
| TAKE | 1 | -1.00 | -1.00 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 11 | -0.729 | -8.02 |
| 0.45 | 10 | -0.702 | -7.02 |
| 0.50 | 8 | -0.627 | -5.02 |
| 0.55 | 3 | -1.0 | -3.0 |
| 0.60 | 1 | -1.0 | -1.0 |
| 0.65 | 1 | -1.0 | -1.0 |
| 0.70 | 0 | — | 0 |
| 0.75 | 0 | — | 0 |
| 0.80 | 0 | — | 0 |
| 0.85 | 0 | — | 0 |
| 0.90 | 0 | — | 0 |

## Realized R by entry type
| entry | n | avg R |
|---|---|---|
| LIMIT | 1 | -1.46 |

## Threshold changes: none (current take 0.65, regime 0.6)

## Question version in use: 7
Worst regime misses written to review-2026-12-31-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-30 20:00Z, BTC 50,000.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-30 20:00Z. flat, EMA20d 48.7k below EMA50d 54.6k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-30 20:00Z. flat, EMA20d 48.7k below EMA50d 54.6k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-30 20:00Z. flat, close 50.0k below EMA50d 54.6k, RSI 70; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-30 20:00Z. flat, close 50.0k is 0.7% below the 20d closing high 50.3k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-30 20:00Z. flat, ADX 22 (trending, needs <20), close 50.0k vs lower band 47.4k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-30 20:00Z. flat, 6-bar move +2.2 ATR (needs below -4), ATR 0.93x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

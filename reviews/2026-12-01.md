# Review 2026-12-01  (BTCUSDT 15m, last 168h)

- Log integrity: OK (2711 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- Paper P&L (closed): -19.96 over 1 trades, win rate 0%

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 57.7%; mean Brier 0.623 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 22 | 46 | 6 |
| CHOPPY | 149 | 358 | 73 |
| PANIC | 1 | 4 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 34 | -0.35 | -11.80 |
| TAKE | 1 | -1.00 | -1.00 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 7 | -1.0 | -7.0 |
| 0.45 | 4 | -1.0 | -4.0 |
| 0.50 | 1 | -1.0 | -1.0 |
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
| LIMIT | 1 | -1.25 |

## Threshold changes: none (current take 0.65, regime 0.6)

## Question version in use: 7
Worst regime misses written to review-2026-12-01-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-11-30 20:00Z, BTC 59,613.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, EMA20d 63.6k below EMA50d 69.9k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, EMA20d 63.6k below EMA50d 69.9k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, close 59.6k below EMA50d 69.9k, RSI 51; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, close 59.6k is 24.8% below the 20d closing high 74.4k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, ADX 29 (trending, needs <20), close 59.6k vs lower band 58.5k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 10,000.00, exposure 0%, entries 0, updated 2026-11-30 20:00Z. flat, 6-bar move -0.3 ATR (needs below -4), ATR 0.97x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

# Review 2026-12-30  (BTCUSDT 15m, last 168h)

- Log integrity: OK (6091 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- Paper P&L (closed): -12.61 over 1 trades, win rate 0%

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 60.2%; mean Brier 0.587 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 43 | 48 | 21 |
| CHOPPY | 122 | 354 | 69 |
| PANIC | 1 | 1 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 30 | -0.14 | -4.28 |
| TAKE | 1 | -1.00 | -1.00 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 12 | -0.752 | -9.02 |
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
Worst regime misses written to review-2026-12-30-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2026-12-29 20:00Z, BTC 48,075.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-29 20:00Z. flat, EMA20d 48.7k below EMA50d 54.8k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-29 20:00Z. flat, EMA20d 48.7k below EMA50d 54.8k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-29 20:00Z. flat, close 48.1k below EMA50d 54.8k, RSI 38; needs close back above EMA50d and RSI below 35
- **breakout**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-29 20:00Z. flat, close 48.1k is 4.9% below the 20d closing high 50.4k; enters on a close above it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2026-12-29 20:00Z. flat, ADX 24 (trending, needs <20), close 48.1k vs lower band 47.5k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2026-12-29 20:00Z. flat, 6-bar move -1.4 ATR (needs below -4), ATR 0.73x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

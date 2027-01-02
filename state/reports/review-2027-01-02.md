# Review 2027-01-02  (BTCUSDT 15m, last 168h)

- Log integrity: OK (6449 records); 3 fork(s) from concurrent writes at line(s) 1322, 1445, 1567, nothing missing
- Drex errors: none
- Paper P&L (closed): -12.61 over 1 trades, win rate 0%

## Regime calls vs realized (next 12 candles)
Scored 659; accuracy 57.2%; mean Brier 0.633 (lower is better, 0.667 = uniform)

| called \ actual | TRENDING | CHOPPY | PANIC |
|---|---|---|---|
| TRENDING | 27 | 48 | 34 |
| CHOPPY | 136 | 350 | 64 |
| PANIC | 0 | 0 | 0 |

## TAKE / SKIP replay (resolved signals)
| decision | n | avg R | total R |
|---|---|---|---|
| SKIP | 42 | -0.20 | -8.58 |
| TAKE | 1 | -1.00 | -1.00 |

## TAKE threshold sweep
| p ≥ | n | avg R | total R |
|---|---|---|---|
| 0.40 | 13 | -0.804 | -10.45 |
| 0.45 | 12 | -0.788 | -9.45 |
| 0.50 | 8 | -1.0 | -8.0 |
| 0.55 | 4 | -1.0 | -4.0 |
| 0.60 | 2 | -1.0 | -2.0 |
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
Worst regime misses written to review-2027-01-02-packet.json for question rewriting.

## Swing desks
Latest closed 4h candle 2027-01-01 20:00Z, BTC 47,381.

- **trend**: value 10,000.00, exposure 0%, entries 0, updated 2027-01-01 20:00Z. flat, EMA20d 48.9k below EMA50d 54.2k; enters long when EMA20d crosses above
- **volgate_trend**: value 10,000.00, exposure 0%, entries 0, updated 2027-01-01 20:00Z. flat, EMA20d 48.9k below EMA50d 54.2k; enters long when EMA20d crosses above
- **pullback**: value 10,000.00, exposure 0%, entries 0, updated 2027-01-01 20:00Z. flat, close 47.4k below EMA50d 54.2k, RSI 23; needs close back above EMA50d
- **breakout**: value 9,256.00, exposure 100%, entries 1, updated 2027-01-01 20:00Z. long, close 47.4k above 10d low 46.7k; exits on a close below it
- **range_revert**: value 10,000.00, exposure 0%, entries 0, updated 2027-01-01 20:00Z. flat, ADX 27 (trending, needs <20), close 47.4k vs lower band 47.1k; enters when ADX < 20 and close is below the band
- **shock_rebound**: value 8,258.42, exposure 0%, entries 1, updated 2027-01-01 20:00Z. flat, 6-bar move -2.2 ATR (needs below -4), ATR 0.98x its 100-bar avg (needs >1.3x); enters on a sharp drop while volatility is elevated

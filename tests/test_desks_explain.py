"""explain() must agree with the desk functions on synthetic candles: flat and would-enter case per desk."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import desks


def K_of(c, wick=0.002):
    c = np.asarray(c, float)
    t = np.arange(len(c), dtype=np.int64) * desks.BAR_MS
    return {"t": t, "o": c, "h": c * (1 + wick), "l": c * (1 - wick), "c": c, "v": np.ones(len(c))}


def noise(n, seed=1, sd=0.002):
    return np.random.default_rng(seed).normal(0, sd, n)


def rising(n=700):
    return 100 * np.exp(np.cumsum(0.0006 + noise(n)))


def falling(n=700):
    return 100 * np.exp(np.cumsum(-0.0006 + noise(n)))


def check(name, c, long_expected, needle):
    K = K_of(c)
    text = desks.explain(name, K)
    fn, _, default = desks.DESKS[name]
    assert (fn(K, **default)[-1] > 0) == long_expected, (name, text)
    assert text.startswith(("long", "enters long") if long_expected else "flat"), text
    assert needle in text, text
    return text


def test_trend_and_volgate():
    for name in ("trend", "volgate_trend"):
        check(name, falling(), False, "enters long when EMA20d crosses above")
        check(name, rising(), True, " above EMA50d")
    assert "% size" in desks.explain("volgate_trend", K_of(rising()))


def test_pullback():
    check("pullback", falling(), False, "needs close back above EMA50d")
    up = rising()
    check("pullback", up, False, "needs RSI below 35")
    dip = np.concatenate([up, up[-1] * np.cumprod(np.full(6, 0.995))])  # sharp dip inside the uptrend
    check("pullback", dip, True, "RSI")


def test_breakout():
    check("breakout", falling(), False, "below the 20d closing high")
    base = np.concatenate([np.full(300, 100.0) + noise(300, 2, 0.001) * 100])
    check("breakout", np.append(base, base.max() * 1.05), True, "above 10d low")


def test_range_revert():
    n = 400
    flat = 100 + noise(n, 3, 0.004) * 100
    check("range_revert", flat, False, "enters when ADX < 20")
    check("range_revert", np.append(flat, flat.mean() - 3.0), True, "exits at the 20-bar mean")


def test_shock_rebound():
    calm = 100 + noise(400, 4, 0.001) * 100
    check("shock_rebound", calm, False, "enters on a sharp drop")
    crash = np.concatenate([calm, calm[-1] * np.cumprod(np.full(6, 0.97))])
    check("shock_rebound", crash, True, "holds 12 bars after a shock")


def test_section_stale_and_missing():
    K = K_of(rising())
    st = {"trend": {"value": 10000.0, "exposure": 0.0, "entries": 0, "last_t": int(K["t"][-1]) - 3 * desks.BAR_MS,
                    "setting": {"fast": 20, "slow": 50}},
          "pullback": {"value": 10000.0, "exposure": 0.0, "entries": 0, "last_t": int(K["t"][-1]), "setting": None}}
    txt = "\n".join(desks.status_section(st, K))
    assert txt.count("STALE") == 1 and "no paper state yet" in txt and txt.startswith("## Swing desks")


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v(); print("ok", k)

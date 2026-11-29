"""Drex vs free classifier, walk-forward. Run from repo root:
  cd /home/user/newerthanthelastbuildforant && python3 /tmp/claude-0/-home-user-newerthanthelastbuildforant/bcf81532-fc43-5324-adb5-56886fa59adb/scratchpad/overhaul/drex/drex_vs_baseline.py
Reads git origin/regime-bot-state:state/decisions.jsonl, fetches Binance 15m candles (public), labels via review.realized_regime.
Writes drex_vs_baseline_dataset.csv next to this script. No repo files modified."""
import json, subprocess, sys, time, warnings
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, ".")
from binance import INTERVAL_MS, Binance
from config import Config
from features import arrays, atr
from review import H, fetch_range, realized_regime
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings("ignore")
OUT = Path(__file__).parent
CL = ["TRENDING", "CHOPPY", "PANIC"]
MIN_TRAIN, RETRAIN_MS = 200, 86_400_000

raw = subprocess.check_output(["git", "show", "origin/regime-bot-state:state/decisions.jsonl"], text=True)
reg = {}
for l in raw.splitlines():
    if l.strip():
        r = json.loads(l)
        if r["kind"] == "regime": reg[r["candle_t"]] = r  # dedupe by candle, keep last
regs = [reg[k] for k in sorted(reg)]
cfg = Config.load(); ms = INTERVAL_MS[cfg.interval]
candles = fetch_range(Binance(cfg.binance_base), cfg, regs[0]["candle_t"] - 60 * ms, int(time.time() * 1000))
idx = {c["t"]: i for i, c in enumerate(candles)}
_, hh, ll, cc, _ = arrays(candles); atrs = atr(hh, ll, cc, cfg.atr_period)

rows = []
for r in regs:
    i = idx.get(r["candle_t"])
    if i is None or i + H >= len(candles): continue
    c, b = r["candle"], r["book"]; px = c["close"]
    f = {k: c[k] for k in ["ret_1", "ret_12", "ret_48", "atr_pct", "atr_ratio_vs_100", "realized_vol_24_pct", "adx14", "rsi14",
         "ema20_slope_pct", "bb_width_pct", "vol_ratio_vs_50", "taker_buy_share", "range_pct_last", "drawdown_from_48h_high_pct"]}
    f["close_vs_ema20_pct"] = (px / c["ema20"] - 1) * 100
    f["ema20_vs_ema50_pct"] = (c["ema20"] / c["ema50"] - 1) * 100
    f["bb_pos"] = (px - c["bb_lower"]) / max(c["bb_upper"] - c["bb_lower"], 1e-9)
    for k in ["spread_bps", "imbalance_0.1pct", "imbalance_0.5pct", "imbalance_1.0pct", "bid_btc_0.5pct", "ask_btc_0.5pct"]:
        f["book_" + k] = b[k]
    row = dict(t=r["candle_t"], q_version=r["q_version"], actual=realized_regime(candles[i + 1:i + 1 + H], float(atrs[i])),
               drex=r["regime"], **{"d_" + k: r["probs"].get(k, 0.0) for k in CL}, **f)
    rows.append(row)
df = pd.DataFrame(rows); FEATS = [c for c in df.columns if c not in ("t", "q_version", "actual", "drex") and not c.startswith("d_")]
df.to_csv(OUT / "drex_vs_baseline_dataset.csv", index=False)
Y = df.actual.map({k: i for i, k in enumerate(CL)}).values
D = df[["d_TRENDING", "d_CHOPPY", "d_PANIC"]].values
X = df[FEATS].values; T = df.t.values
resolve_ms = (H + 1) * ms  # outcome known once candle i+H has closed

def full(p, m):  # pad to 3 classes
    o = np.zeros((len(p), 3)); o[:, m.classes_] = p; return o
P = {k: np.full((len(df), 3), np.nan) for k in ["base", "logreg", "hgb", "blend"]}
test_start = None
n = len(df); i = 0
while i < n:
    t0 = T[i]; j = i
    while j < n and T[j] < t0 + RETRAIN_MS: j += 1
    tr = np.where(T + resolve_ms <= t0)[0]
    if len(tr) >= MIN_TRAIN and len(np.unique(Y[tr])) > 1:
        test_start = test_start or t0
        base = np.bincount(Y[tr], minlength=3) / len(tr)
        P["base"][i:j] = np.clip(base, 1e-3, 1)
        sc = StandardScaler().fit(X[tr])
        lr = LogisticRegression(C=0.3, max_iter=2000).fit(sc.transform(X[tr]), Y[tr])
        P["logreg"][i:j] = full(lr.predict_proba(sc.transform(X[i:j])), lr)
        hg = HistGradientBoostingClassifier(max_depth=3, max_iter=80, learning_rate=0.05, min_samples_leaf=30, random_state=0).fit(X[tr], Y[tr])
        P["hgb"][i:j] = full(hg.predict_proba(X[i:j]), hg)
        P["blend"][i:j] = (D[i:j] + P["logreg"][i:j]) / 2
    i = j
mask = ~np.isnan(P["base"][:, 0])
P["drex"] = D
Yo = np.eye(3)[Y]
def metrics(p, m):
    p = p[m]; y = Y[m]; yo = Yo[m]; p = p / p.sum(1, keepdims=True)
    tr = y == 0
    return dict(n=int(m.sum()), acc=(p.argmax(1) == y).mean(), brier=((p - yo) ** 2).sum(1).mean(),
                logloss=-np.log(np.clip(p[np.arange(len(y)), y], 1e-6, 1)).mean(),
                trend_recall=(p.argmax(1)[tr] == 0).mean() if tr.any() else np.nan, n_trend=int(tr.sum()))
res = {k: metrics(P[k], mask) for k in ["drex", "base", "logreg", "hgb", "blend"]}
res["always_CHOPPY"] = metrics(np.tile([0.0, 1.0, 0.0], (len(df), 1)) * 0.998 + 0.001, mask)
vs = {f"drex_v{v}": metrics(D, mask & (df.q_version.values == v)) for v in sorted(df.q_version[mask].unique())}
tab = pd.DataFrame({**res, **vs}).T
print("scored rows", len(df), "test rows", int(mask.sum()), "test start", pd.to_datetime(test_start, unit="ms"))
print("actual dist (test):", df.actual[mask].value_counts().to_dict(), " q_version dist:", df.q_version[mask].value_counts().to_dict())
print(tab.round(4).to_string())
# slices: all models on v6 and v7 rows
sl = {}
for v in [6, 7]:
    m = mask & (df.q_version.values == v)
    for k in ["drex", "base", "logreg", "hgb", "blend"]: sl[f"{k}|v{v}"] = metrics(P[k], m)
st = pd.DataFrame(sl).T; print(st.round(4).to_string())
print("FEATS", FEATS)
tab.round(4).to_csv(OUT / "results_table.csv"); st.round(4).to_csv(OUT / "results_slices.csv")

"""Setup autopsy. Reuses review.py (fetch_range, r_of) and strategies.resolve. Read-only.
Run: cd /home/user/newerthanthelastbuildforant && git fetch origin regime-bot-state && \
 git show origin/regime-bot-state:state/decisions.jsonl > $S/decisions.jsonl && \
 python3 -I -c "import sys; sys.path.insert(0,'.'); sys.argv=['x','$S/decisions.jsonl']; exec(open('$S/setups_autopsy.py').read())"
(simpler: python3 setups_autopsy.py [decisions.jsonl]  with PYTHONPATH=/home/user/newerthanthelastbuildforant)
"""
import json, sys, time, collections
from datetime import datetime, timezone
import numpy as np
from binance import Binance, INTERVAL_MS
from config import Config
from features import arrays, atr
from review import fetch_range, r_of
from strategies import resolve

path = sys.argv[1] if len(sys.argv) > 1 else "decisions.jsonl"
cfg = Config.load()
rows = [json.loads(l) for l in open(path)]
sigs, gates, fills, exits = {}, {}, {}, {}
for r in rows:
    k = r["kind"]
    if k == "signal": sigs.setdefault(r["trade_id"], r)
    elif k == "gate": gates[r["trade_id"]] = r
    elif k == "exit": exits[r["trade_id"]] = r
print(f"signal rows {sum(r['kind']=='signal' for r in rows)}, unique trade_id {len(sigs)}")
ms = INTERVAL_MS[cfg.interval]
t0 = min(s["candle_t"] for s in sigs.values()); 
bx = Binance(cfg.binance_base)
candles = fetch_range(bx, cfg, t0 - 300 * ms, int(time.time() * 1000))
idx = {c["t"]: i for i, c in enumerate(candles)}
_, hh, ll, cc, _ = arrays(candles)
A = atr(hh, ll, cc, cfg.atr_period)
WIN = 96
FEE, SLIP = cfg.fee_bps, cfg.slippage_bps
out = []
for tid, s in sigs.items():
    i = idx.get(s["candle_t"])
    if i is None: continue
    sg = s["signal"]
    fut = candles[i + 1:i + 1 + WIN]
    o = resolve(sg, fut)
    if o == "OPEN" and len(fut) >= WIN: o = "TIMEOUT"
    r = r_of(sg, o)
    stop_d = abs(sg["entry"] - sg["stop"])
    # round-trip cost in R: fee both legs + slippage on market entry and market exit(approx 2 legs) 
    cost_r = (2 * FEE + SLIP) / 1e4 * sg["entry"] / stop_d       # fees both legs + 1 leg slip (limit-entry/ stop-exit worst case ~ 2 legs below)
    cost_r2 = (2 * FEE + 2 * SLIP) / 1e4 * sg["entry"] / stop_d  # market in + market out
    rr = sg["rr"]
    # time-out mark-to-market R (alt)
    mtm = 0.0
    if o == "TIMEOUT":
        mtm = (fut[-1]["c"] - sg["entry"]) / stop_d * (1 if sg["side"] == "LONG" else -1)
    g = gates.get(tid, {})
    out.append(dict(tid=tid, t=s["candle_t"], pb=sg["playbook"], side=sg["side"], regime=s["regime"],
                    entry_type=s["entry"], book=s["book_control"], rr=rr, atr_k=stop_d / A[i],
                    stop_pct=stop_d / sg["entry"] * 100, hour=datetime.fromtimestamp(s["candle_t"] / 1000, timezone.utc).hour,
                    take_p=s["take_p"], regime_p=s["regime_p"], outcome=o, r=r, cost_r=cost_r, cost_r2=cost_r2,
                    r_net=(r - cost_r2) if o in ("TARGET", "STOP") else (-cost_r2 if o == "TIMEOUT" else 0.0),
                    mtm=mtm, dec=g.get("decision"), maxmfe=max(((k["h"] - sg["entry"]) if sg["side"] == "LONG" else (sg["entry"] - k["l"])) / stop_d for k in fut) if fut else 0))
json.dump(out, open(path.rsplit("/", 1)[0] + "/resolved.json", "w"), default=float)

def tab(title, rowsel, keyf, order=None):
    g = collections.defaultdict(list)
    for x in rowsel: g[keyf(x)].append(x)
    print(f"\n### {title}\n| bucket | n | TP | SL | TO | open | win% (TP/(TP+SL)) | avg R gross | total R gross | avg R net | total R net |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for k in (order or sorted(g, key=str)):
        v = g.get(k)
        if not v: continue
        d = [x for x in v if x["outcome"] != "OPEN"]
        tp = sum(x["outcome"] == "TARGET" for x in v); sl = sum(x["outcome"] == "STOP" for x in v)
        to = sum(x["outcome"] == "TIMEOUT" for x in v); op = sum(x["outcome"] == "OPEN" for x in v)
        wr = tp / (tp + sl) if tp + sl else float("nan")
        gr = [x["r"] for x in d]; nr = [x["r_net"] for x in d]
        print(f"| {k} | {len(v)} | {tp} | {sl} | {to} | {op} | {wr:.0%} | {np.mean(gr) if gr else 0:+.2f} | {sum(gr):+.2f} | {np.mean(nr) if nr else 0:+.2f} | {sum(nr):+.2f} |")

ALL = out
tab("ALL", ALL, lambda x: "all")
tab("playbook", ALL, lambda x: x["pb"])
tab("side", ALL, lambda x: x["side"])
tab("regime at signal", ALL, lambda x: x["regime"])
tab("playbook x regime", ALL, lambda x: (x["pb"], x["regime"]))
tab("entry type (Drex)", ALL, lambda x: x["entry_type"])
tab("book_control", ALL, lambda x: x["book"])
tab("playbook x book_control", ALL, lambda x: (x["pb"], x["book"]))
tab("reward:risk bucket", ALL, lambda x: "<1.5" if x["rr"] < 1.5 else "1.5-2.0" if x["rr"] < 2.0 else "2.0-2.5" if x["rr"] < 2.5 else ">=2.5")
tab("stop distance in ATR", ALL, lambda x: round(x["atr_k"], 1))
tab("stop distance %", ALL, lambda x: "<0.2%" if x["stop_pct"] < .2 else "0.2-0.3%" if x["stop_pct"] < .3 else "0.3-0.5%" if x["stop_pct"] < .5 else ">=0.5%")
tab("hour UTC (6h blocks)", ALL, lambda x: f"{x['hour']//6*6:02d}-{x['hour']//6*6+5:02d}")
tab("take_p bucket", ALL, lambda x: "<0.05" if x["take_p"] < .05 else "0.05-0.2" if x["take_p"] < .2 else "0.2-0.5" if x["take_p"] < .5 else ">=0.5")
tab("gate decision", ALL, lambda x: x["dec"])
tab("regime_p bucket", ALL, lambda x: "<0.8" if x["regime_p"] < .8 else "0.8-0.95" if x["regime_p"] < .95 else ">=0.95")

# costs
d = [x for x in ALL]
print("\n### Costs")
print(f"stop_pct median {np.median([x['stop_pct'] for x in d]):.3f}%  min {min(x['stop_pct'] for x in d):.3f}%  max {max(x['stop_pct'] for x in d):.3f}%")
print(f"atr_k min/max {min(x['atr_k'] for x in d):.2f}/{max(x['atr_k'] for x in d):.2f}")
print(f"cost R (2*10bps fee + 1*2bps slip) median {np.median([x['cost_r'] for x in d]):.3f}  mean {np.mean([x['cost_r'] for x in d]):.3f}")
print(f"cost R (fees + 2 legs slip)  median {np.median([x['cost_r2'] for x in d]):.3f}  mean {np.mean([x['cost_r2'] for x in d]):.3f}  p90 {np.percentile([x['cost_r2'] for x in d],90):.3f}")
for pb in ("breakout", "mean_reversion"):
    v = [x for x in d if x["pb"] == pb]
    if v: print(f"{pb}: median stop {np.median([x['stop_pct'] for x in v]):.3f}%, median rr {np.median([x['rr'] for x in v]):.2f}, mean cost R {np.mean([x['cost_r2'] for x in v]):.3f}, gross-win R after cost, breakeven winrate (gross, no cost) {1/(1+np.mean([x['rr'] for x in v])):.0%}, with cost {(1+np.mean([x['cost_r2'] for x in v]))/(1+np.mean([x['rr'] for x in v])):.0%}")

# clustering: signals on consecutive candles
ts = sorted(x["t"] for x in ALL)
gaps = [(b - a) // ms for a, b in zip(ts, ts[1:])]
print(f"\n### Clustering: signals with gap==1 candle to previous: {sum(g==1 for g in gaps)}/{len(gaps)}; gap<=4: {sum(g<=4 for g in gaps)}")
# independent subsample: keep one signal per 8-candle window
keep, last = [], -10**18
for x in sorted(ALL, key=lambda x: x["t"]):
    if x["t"] - last >= 8 * ms: keep.append(x); last = x["t"]
tab("de-clustered (>=8 candles apart)", keep, lambda x: x["pb"])

# Counterfactuals (HYPOTHESIS). Re-simulate with different stop mult / target mult using candle path.
def sim(x, stop_k, tgt_mode, tgt_k=None, win=WIN, side_filter=None):
    s = sigs[x["tid"]]["signal"]; i = idx[sigs[x["tid"]]["candle_t"]]
    a = A[i]; e = s["entry"]; long = s["side"] == "LONG"; sgn = 1 if long else -1
    stop = e - sgn * stop_k * a
    if tgt_mode == "orig": tgt = s["target"]
    elif tgt_mode == "rr": tgt = e + sgn * tgt_k * stop_k * a
    else: tgt = e + sgn * tgt_k * a
    fut = candles[i + 1:i + 1 + win]
    o = resolve({"side": s["side"], "stop": stop, "target": tgt}, fut)
    if o == "OPEN" and len(fut) < win: return None
    sd = abs(e - stop)
    r = {"TARGET": abs(tgt - e) / sd, "STOP": -1.0}.get(o, 0.0)
    c = (2 * FEE + 2 * SLIP) / 1e4 * e / sd
    return r - c if o != "OPEN" else r - c if o == "TIMEOUT" else r - c
def run(label, f, sel=lambda x: True, **kw):
    rs = []
    for x in ALL:
        if not sel(x): continue
        v = sim(x, **kw)
        if v is not None: rs.append(v)
    print(f"| {label} | {len(rs)} | {np.mean(rs) if rs else 0:+.3f} | {sum(rs):+.2f} | {np.mean([r > 0 for r in rs]) if rs else 0:.0%} |")
print("\n### Counterfactuals NET of costs (HYPOTHESIS, in-sample, ALL signals regardless of gate)\n| scenario | n | avg R net | total R net | win% |\n|---|---|---|---|---|")
run("baseline 1.5 ATR stop, original target", None, stop_k=1.5, tgt_mode="orig")
for sk in (1.0, 2.0, 2.5, 3.0):
    run(f"stop {sk} ATR, original target price", None, stop_k=sk, tgt_mode="orig")
for sk in (1.5, 2.0, 3.0):
    for rr in (1.0, 1.5, 2.0):
        run(f"stop {sk} ATR, target {rr}R", None, stop_k=sk, tgt_mode="rr", tgt_k=rr)
for pb in ("breakout", "mean_reversion"):
    run(f"{pb} only, baseline", None, sel=lambda x, pb=pb: x["pb"] == pb, stop_k=1.5, tgt_mode="orig")
    run(f"{pb} only, stop 2.0 ATR orig target", None, sel=lambda x, pb=pb: x["pb"] == pb, stop_k=2.0, tgt_mode="orig")
    run(f"{pb} only, stop 2.0 ATR, 1R target", None, sel=lambda x, pb=pb: x["pb"] == pb, stop_k=2.0, tgt_mode="rr", tgt_k=1.0)
run("MR book SELLERS-excluded", None, sel=lambda x: not (x["pb"] == "mean_reversion" and x["book"] == "SELLERS"), stop_k=1.5, tgt_mode="orig")

# R path diagnostic: MFE in R before resolution
print("\n### MFE (max favourable excursion in R within 96 candles, ignoring stop)")
for pb in ("breakout", "mean_reversion"):
    v = [x["maxmfe"] for x in ALL if x["pb"] == pb]
    if v: print(pb, "n", len(v), "median MFE R", round(float(np.median(v)), 2), "share reaching 1R", f"{np.mean([m>=1 for m in v]):.0%}", "share reaching target", f"{np.mean([x['outcome']=='TARGET' for x in ALL if x['pb']==pb]):.0%}")
print("\n### Actual taken trade:", [(e['trade_id'], e['reason'], e['r_multiple'], sigs.get(e['trade_id'],{}).get('signal',{}).get('playbook')) for e in exits.values()])

# ======================= PART 2: context, cost-model check, ambiguity, combined filters =======================
from features import ema
E20, E50 = ema(cc, 20), ema(cc, 50)
for x in ALL:
    i = idx[x["t"]]
    x["e_up"] = bool(E20[i] > E50[i])
    x["ret96_atr"] = (cc[i] - cc[i - 96]) / A[i]
    x["ret16_atr"] = (cc[i] - cc[i - 16]) / A[i]
    x["day"] = datetime.fromtimestamp(x["t"] / 1000, timezone.utc).strftime("%m-%d")
    x["rr_lt1"] = x["rr"] < 1.0
    # paper-broker actual cost: fee both legs, stop/target exits fill at exact price (no slippage); MARKET entry +slip
    sd = x["stop_pct"] / 100
    x["cost_paper"] = (2 * FEE + (SLIP if x["entry_type"] == "MARKET" else 0)) / 1e4 / sd
    x["r_paper"] = x["r"] - x["cost_paper"] if x["outcome"] in ("TARGET", "STOP", "TIMEOUT") else 0
print(f"\n### Paper-broker cost model (CONFIRMED broker.py: fee {FEE}bps each leg on notional; slip only on MARKET entry; stop/target fill at exact price)")
print(f"mean cost_paper R = {np.mean([x['cost_paper'] for x in ALL]):.3f}, median {np.median([x['cost_paper'] for x in ALL]):.3f}; total R paper-net = {sum(x['r_paper'] for x in ALL):+.2f}, avg {np.mean([x['r_paper'] for x in ALL]):+.3f}  (gross avg {np.mean([x['r'] for x in ALL]):+.3f})")
print("cost R by stop-% bucket (fees only 20bps round trip):")
for lo, hi in ((0.2, 0.4), (0.4, 0.7), (0.7, 1.0), (1.0, 2.0)):
    v = [x for x in ALL if lo <= x["stop_pct"] < hi]
    if v: print(f"  stop {lo}-{hi}%: n={len(v)} cost={np.mean([x['cost_paper'] for x in v]):.3f}R  gross avg {np.mean([x['r'] for x in v]):+.2f}  paper-net avg {np.mean([x['r_paper'] for x in v]):+.2f}")
print(f"rr<1 setups: {sum(x['rr_lt1'] for x in ALL)} (risk.py blocks rr<1 -> these can never be TAKEn); min rr {min(x['rr'] for x in ALL):.2f}; median {np.median([x['rr'] for x in ALL]):.2f}")

# same-candle ambiguity (stop AND target both inside one candle; resolve gives STOP)
amb = 0
for x in ALL:
    s = sigs[x["tid"]]["signal"]; i = idx[x["t"]]
    for k in candles[i + 1:i + 1 + WIN]:
        hs = k["l"] <= s["stop"]; ht = k["h"] >= s["target"]
        if hs or ht:
            amb += (hs and ht); break
print(f"\nsame-candle stop+target ambiguity (resolved as STOP): {amb}/{len(ALL)}")
# first-candle stop: stopped on the very next candle
fc = sum(1 for x in ALL if x["outcome"] == "STOP" and candles[idx[x['t']]+1]["l"] <= sigs[x['tid']]['signal']['stop'])
print(f"stopped on the very first candle after signal: {fc}/{sum(x['outcome']=='STOP' for x in ALL)} stops")
bars_to_stop = []
for x in ALL:
    if x["outcome"] != "STOP": continue
    s = sigs[x["tid"]]["signal"]; i = idx[x["t"]]
    for j, k in enumerate(candles[i + 1:i + 1 + WIN], 1):
        if k["l"] <= s["stop"]: bars_to_stop.append(j); break
print(f"bars to stop: median {np.median(bars_to_stop):.0f}, p25 {np.percentile(bars_to_stop,25):.0f}, p75 {np.percentile(bars_to_stop,75):.0f}")
bt = []
for x in ALL:
    if x["outcome"] != "TARGET": continue
    s = sigs[x["tid"]]["signal"]; i = idx[x["t"]]
    for j, k in enumerate(candles[i + 1:i + 1 + WIN], 1):
        if k["h"] >= s["target"]: bt.append(j); break
print(f"bars to target: median {np.median(bt):.0f}")

tab("trend at signal (EMA20 vs EMA50)", ALL, lambda x: "EMA20>EMA50 (uptrend)" if x["e_up"] else "EMA20<EMA50 (downtrend)")
tab("prior 96-bar (24h) return in ATR", ALL, lambda x: "<-10" if x["ret96_atr"] < -10 else "-10..-4" if x["ret96_atr"] < -4 else "-4..0" if x["ret96_atr"] < 0 else ">=0")
tab("prior 16-bar (4h) return in ATR", ALL, lambda x: "<-4" if x["ret16_atr"] < -4 else "-4..-2" if x["ret16_atr"] < -2 else ">=-2")
tab("by UTC day", ALL, lambda x: x["day"])
print("\nBTC over the sample: first signal close", ALL[0]["t"] and cc[idx[min(x['t'] for x in ALL)]], "last", cc[idx[max(x['t'] for x in ALL)]], "; share of signals in EMA downtrend", f"{np.mean([not x['e_up'] for x in ALL]):.0%}")

def combo(label, f):
    v = [x for x in ALL if f(x)]
    rs = [x["r_paper"] for x in v]; gr = [x["r"] for x in v]
    print(f"| {label} | {len(v)} | {np.mean([x['outcome']=='TARGET' for x in v]) if v else 0:.0%} | {np.mean(gr) if v else 0:+.2f} | {sum(gr):+.2f} | {np.mean(rs) if v else 0:+.2f} | {sum(rs):+.2f} |")
print("\n### Filter combos (HYPOTHESIS, in-sample, post-hoc; paper-broker cost). n tiny -> do not trust\n| filter | n | TP% | gross avg R | gross tot R | net avg R | net tot R |\n|---|---|---|---|---|---|---|")
combo("all", lambda x: True)
combo("exclude rr<1 (gate would block anyway)", lambda x: x["rr"] >= 1.0)
combo("exclude entry=WAIT", lambda x: x["entry_type"] != "WAIT")
combo("book BUYERS only", lambda x: x["book"] == "BUYERS")
combo("regime_p >= 0.8", lambda x: x["regime_p"] >= 0.8)
combo("book BUYERS & regime_p>=0.8", lambda x: x["book"] == "BUYERS" and x["regime_p"] >= 0.8)
combo("stop >= 0.5% only", lambda x: x["stop_pct"] >= 0.5)
combo("stop >= 0.5% & rr>=1", lambda x: x["stop_pct"] >= 0.5 and x["rr"] >= 1)
combo("stop >= 0.5% & BUYERS", lambda x: x["stop_pct"] >= 0.5 and x["book"] == "BUYERS")
combo("EMA downtrend only (falling knife)", lambda x: not x["e_up"])
combo("EMA uptrend only (pullback)", lambda x: x["e_up"])
combo("prior-24h return > -4 ATR", lambda x: x["ret96_atr"] >= -4)
combo("prior-4h return >= -2 ATR (not a fresh dump)", lambda x: x["ret16_atr"] >= -2)

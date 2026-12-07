"""QOZ/NDQ weekly DCA; same execution conventions as existing studies."""
import csv
import json
import math
import statistics
import tempfile
import subprocess
from pathlib import Path
from datetime import date
from etf_backtest import data
from etf_backtest.engine import xirr

ROOT = Path(__file__).resolve().parents[1]

def simulate(prices, distributions, weights, days, config):
    units = dict.fromkeys(weights, 0)
    cash = invested = fees = 0.
    pending = []
    events = {}
    for s in weights:
        for d in distributions[s]:
            events.setdefault(d["ex_date"], []).append((s,d))
    flows, returns = [], []
    prior = None
    week = None
    index = peak = 1.
    drawdown = 0.
    for day in days:
        now = date.fromisoformat(day)
        for s in weights:
            units[s] *= prices[s][day]["split"]
        for s,d in events.get(day, []):
            pending.append((d["pay_date"], units[s]*d["amount"]))
        cash += sum(v for p,v in pending if p <= day)
        pending = [(p,v) for p,v in pending if p > day]
        external = 0.
        if now.isocalendar()[:2] != week:
            week = now.isocalendar()[:2]
            external = 500.
            invested += external
            cash += external
            flows.append((now,-external))
            total = cash + sum(units[s]*prices[s][day]["open"] for s in weights)
            deficits = {s:max(0,weights[s]*total-units[s]*prices[s][day]["open"]) for s in weights}
            available = cash
            for s in weights:
                budget = available*deficits[s]/sum(deficits.values()) if sum(deficits.values()) else 0
                px = prices[s][day]["open"]*(1+config["slippage"])
                qty = max(0,math.floor((budget-config["brokerage"])/px))
                if qty:
                    cash -= qty*px+config["brokerage"]
                    units[s] += qty
                    fees += config["brokerage"]
        assert cash >= -1e-7
        wealth = cash + sum(v for _,v in pending) + sum(max(0,units[s]*prices[s][day]["close"]*(1-config["slippage"])-config["brokerage"]) for s in weights if units[s])
        ratio = wealth/(prior+external) if prior is not None else wealth/invested
        returns.append(ratio-1)
        index *= ratio
        peak = max(peak,index)
        drawdown = min(drawdown,index/peak-1)
        prior = wealth
    flows.append((date.fromisoformat(days[-1]),wealth))
    vol = statistics.stdev(returns)*math.sqrt(252)
    return dict(start=days[0],end=days[-1],contributions=invested,final_wealth=wealth,profit=wealth-invested,money_weighted_return=xirr(flows),maximum_drawdown=drawdown,annualised_volatility=vol,sharpe_zero_cash=statistics.mean(returns)*252/vol if vol else None,brokerage_paid=fees,final_cash=cash)

def main():
    config = json.loads((ROOT/"config.json").read_text())
    # Isolate newly fetched QOZ history; do not modify existing study inputs.
    prices, distributions = data.load(ROOT)
    out = ROOT/"results"
    out.mkdir(exist_ok=True)
    snapshot = ROOT/"data/qoz/distributions.csv"
    with snapshot.open() as f:
        distributions["QOZ"] = [dict(ex_date=r["ex_date"],pay_date=r["pay_date"],amount=float(r["amount"])) for r in csv.DictReader(f)]
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp)/"QOZ.json"
        url = "https://query2.finance.yahoo.com/v8/finance/chart/QOZ.AX?range=15y&interval=1d&events=div,splits"
        subprocess.run(["curl","-fLsS","--retry","2","--max-time","60","-A","Mozilla/5.0",url,"-o",str(raw)],check=True)
        chart = json.loads(raw.read_text())["chart"]["result"][0]
        assert chart["meta"]["currency"] == "AUD"
        events = chart.get("events",{})
        splits = {data.local_day(v["date"]):v["numerator"]/v["denominator"] for v in events.get("splits",{}).values()}
        quote = chart["indicators"]["quote"][0]
        qprices = {}
        excluded = []
        for i, ts in enumerate(chart["timestamp"]):
            day = data.local_day(ts)
            if day > config["end"]: continue
            op,cl,volume = (quote[k][i] for k in ("open","close","volume"))
            if op is None or cl is None or not volume:
                excluded.append(day)
                continue
            if min(op,cl)<=0: raise ValueError("Nonpositive QOZ quote")
            factor = math.prod(r for ex,r in splits.items() if ex>day)
            qprices[day] = dict(open=op*factor,close=cl*factor,split=splits.get(day,1))
        issuer = {d["ex_date"]:d["amount"] for d in distributions["QOZ"]}
        discrepancies = []
        for div in events.get("dividends",{}).values():
            day = data.local_day(div["date"])
            if min(issuer)<=day<=config["end"]:
                amount = div["amount"]*math.prod(r for ex,r in splits.items() if ex>day)
                if day not in issuer or abs(issuer[day]-amount)>0.001:
                    discrepancies.append(dict(date=day,yahoo=amount,issuer=issuer.get(day)))
        prices["QOZ"] = qprices
        audit = dict(price_source=url,price_sha256=__import__("hashlib").sha256(raw.read_bytes()).hexdigest(),
            distribution_source="https://www.betashares.com.au/advisers/fund/australia-200-fundamental-value-etf/",
            distribution_snapshot=str(snapshot.relative_to(ROOT)),distribution_sha256=__import__("hashlib").sha256(snapshot.read_bytes()).hexdigest(),
            distribution_rows=len(issuer),last_distribution=max(issuer),price_rows=len(qprices),
            excluded_dates=excluded,provider_discrepancies=discrepancies,distribution_policy="Official issuer cash amounts and actual payment dates; no estimates")
        (out/"qoz_data_audit.json").write_text(json.dumps(audit,indent=2)+"\n")
    symbols = ("QOZ","NDQ")
    start = max(config["start"],*(min(prices[s]) for s in symbols))
    end = min(config["end"],*(max(prices[s]) for s in symbols))
    common = sorted(d for d in set(prices["QOZ"]) & set(prices["NDQ"]) if start <= d <= end)
    gaps = sorted(d for d in set(prices["QOZ"]) ^ set(prices["NDQ"]) if start <= d <= end)
    for s in symbols:
        if any(start <= d["ex_date"] <= end and d["ex_date"] not in common for d in distributions[s]):
            raise ValueError("Missing distribution ex-date")
    rows = []
    for begin,finish in [(start,end),("2020-01-01","2020-12-31"),("2022-01-01","2022-12-31"),("2023-05-12",end),("2024-04-02",end)]:
        days = [d for d in common if begin <= d <= finish]
        if len(days)<2: continue
        for q in (1.,.7,.5,.3,0.):
            weights = {s:w for s,w in zip(symbols,(q,1-q)) if w}
            row = simulate(prices,distributions,weights,days,config)
            rows.append(dict(qoz_weight=q,ndq_weight=1-q,missing_sessions=sum(days[0]<=d<=days[-1] for d in gaps),**row))
    data.write_csv(out/"qoz_ndq_weekly.csv",rows)
    print((out/"qoz_ndq_weekly.csv").read_text())

if __name__ == "__main__":
    main()

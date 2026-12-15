#!/usr/bin/env python3
"""J0073 backtest on cleaned logs only. No trading connection."""
import csv, collections, json, os, re
from datetime import datetime, timedelta

DATA = os.environ.get("RESEARCH_DATA", "/home/hatch/workspace/muse-inbox/data/research_2026-12")
OUT = os.path.join(os.path.dirname(__file__), "..")

def stats(trades, key="pts"):
    n=len(trades); pts=sum(t[key] for t in trades); wins=sum(t[key]>0 for t in trades)
    eq=peak=dd=0.0
    for t in trades:
        eq+=t[key]; peak=max(peak,eq); dd=min(dd,eq-peak)
    return dict(n=n, wr=round(wins/n*100,1) if n else 0, wins=wins, pts=round(pts,1), max_dd=round(dd,1))

rows=list(csv.DictReader(open(f"{DATA}/tg_signals_2026-11-25.csv")))
ent={}
for r in rows:
    if r["action"] in ("ARM","ENTER") and r["signal_id"] and r["signal_id"] not in ent:
        ent[r["signal_id"]]=r
trades=[]; seen=set(); excluded=[]
for c in rows:
    if c["action"]!="CLOSE": continue
    if c["outcome"]=="dong_theo_bias":
        excluded.append((c["signal_id"],"bias close, no close price")); continue
    if c["signal_id"] in seen:
        excluded.append((c["signal_id"],"duplicate CLOSE after bias close")); continue
    e=ent.get(c["signal_id"])
    if not e:
        excluded.append((c["signal_id"],"no ARM/ENTER entry")); continue
    seen.add(c["signal_id"])
    entry=float(e["entry"]); s=1 if c["side"]=="BUY" else -1
    level=float(c["close_level"]); price=float(c["close_price"])
    risk=abs(entry-float(e["sl"])) if e["sl"] else 0
    trades.append(dict(signal_id=c["signal_id"],symbol=c["symbol"],side=c["side"],
        setup_type=e["setup_type"],session=e["session"],counter_bias=e["counter_bias"],
        entry_time=e["time"],close_time=c["time"],entry=entry,close_level=level,close_price=price,
        pts=round(s*(level-entry),2),pts_price=round(s*(price-entry),2),
        pts_r=round(float(c["r_mult"])*risk,2) if c["r_mult"] else None,
        outcome=c["outcome"],close_reason=c["close_reason"],r_mult=c["r_mult"]))

# baseline variants
variants={}
variants["level_full62"]=stats(trades)
variants["price_full62"]=stats(trades,"pts_price")
variants["r_risk_full62"]=stats(trades,"pts_r")
pre=[t for t in trades if t["close_time"]<"2026-12-15 16:00"]
variants["level_pre_last61"]=stats(pre)
variants["r_risk_pre_last61"]=stats(pre,"pts_r")
for name,sub in [("zone_star",[t for t in trades if t["setup_type"]=="zone_star"]),
                 ("zone_plus_dca",[t for t in trades if t["setup_type"] in ("zone_star","dca")]),
                 ("breakout",[t for t in trades if t["setup_type"]=="breakout"]),
                 ("dca",[t for t in trades if t["setup_type"]=="dca"]),
                 ("engine_E",[t for t in trades if t["setup_type"]=="engine_E"])]:
    variants[name]=stats(sub)

base=stats(trades)
proposals=[]
def add(pid,label,sub,key="pts"):
    st=stats(sub,key); st.update(proposal=pid,option=label,delta_pts=round(st["pts"]-base["pts"],1)); proposals.append(st); return st
add("baseline","Tất cả (close_level)",trades)
add("a","Bỏ XAU phiên MY",[t for t in trades if not(t["symbol"]=="XAU" and t["session"]=="MY")])
add("a2","Chỉ bỏ XAU MY ngược bias",[t for t in trades if not(t["symbol"]=="XAU" and t["session"]=="MY" and t["counter_bias"]=="True")])
add("a3","Chỉ XAU MY (tập bị bỏ)",[t for t in trades if t["symbol"]=="XAU" and t["session"]=="MY"])
add("b1","Chỉ zone_star",[t for t in trades if t["setup_type"]=="zone_star"])
add("b2","Chỉ breakout",[t for t in trades if t["setup_type"]=="breakout"])
add("b3","zone_star+dca",[t for t in trades if t["setup_type"] in ("zone_star","dca")])
add("b4","Chỉ dca",[t for t in trades if t["setup_type"]=="dca"])
add("b5","Chỉ engine_E",[t for t in trades if t["setup_type"]=="engine_E"])
add("b6","Bỏ engine_E",[t for t in trades if t["setup_type"]!="engine_E"])

# (d) SL/BE message errors: BE outcome but r_mult negative / text says cham SL
be=[t for t in trades if t["outcome"]=="hòa vốn"]
bias_closes=[r for r in rows if r["action"]=="CLOSE" and r["outcome"]=="dong_theo_bias"]
# wrong-sign: outcome TP but pts<=0 or SL loss but pts>0 (level def)
wrong=[t for t in trades if (t["outcome"]=="chốt lời" and t["pts"]<=0) or (t["outcome"]=="cắt lỗ" and t["pts"]>0)]
d_info=dict(be_count=len(be),be_pts_level=round(sum(t["pts"] for t in be),1),
            be_pts_r=round(sum(t["pts_r"] for t in be),1),be_r=[(t["signal_id"],t["r_mult"]) for t in be],
            bias_count=len(bias_closes),bias_r=[(r["signal_id"],r["r_mult"]) for r in bias_closes],
            wrong_sign=[t["signal_id"] for t in wrong])

# (c) x1 demo: OUT deals, points from profit/(lots*100) cross-check price diff
deals=list(csv.DictReader(open(f"{DATA}/demo_deals_2026-12-01_09.csv")))
x1=[d for d in deals if d["system"]=="x1" and d["in_out"]=="OUT"]
x1_trades=[]
for d in x1:
    lots=float(d["lots"]); profit=float(d["profit"])
    pts=profit/(lots*100) if lots else 0
    x1_trades.append(dict(open_time=d["open_time"],close_time=d["time"],lots=lots,profit=profit,pts=round(pts,2)))
# price path from he signals x1 (minute prices, all signals)
sig=list(csv.DictReader(open(f"{DATA}/demo_he_signals_2026-12-01_15.csv")))
x1_path=sorted((s["entry_utc"],float(s["price"])) for s in sig if s["system"]=="x1")
# deals time is server time; he entry_utc UTC. Offset unknown: try offsets -7..+7h, count path coverage in trade windows
def parse(t): return datetime.strptime(t,"%Y-%m-%d %H:%M:%S")
best=None
for off in range(-8,9):
    cov=0
    for d in x1:
        o=parse(d["open_time"])+timedelta(hours=off); c=parse(d["time"])+timedelta(hours=off)
        if any(o<=datetime.fromisoformat(t.replace("+00:00",""))<=c for t,_ in x1_path): cov+=1
    if best is None or cov>best[1]: best=(off,cov)
c_info=dict(x1_out=len(x1_trades),profit=round(sum(t["profit"] for t in x1_trades),2),
            pts_sum=round(sum(t["pts"] for t in x1_trades),1),
            ge5=sum(t["pts"]>=5 for t in x1_trades),lt5=sum(t["pts"]<5 for t in x1_trades),
            path_offset_hours=best[0],path_coverage=best[1],trades=x1_trades)
# TP5 determinable subset: final pts>=5 would have hit TP5 (cap at 5); final pts<5 unknown intra-trade
c_info["tp5_cap_ge5_only_pts"]=round(sum(min(t["pts"],5) for t in x1_trades if t["pts"]>=5),1)
c_info["tp5_if_others_unchanged_pts"]=round(sum(min(t["pts"],5) for t in x1_trades),1)

# (e) tran_lot US500 episodes
tran=[s for s in sig if s["skip_reason"]=="tran_lot" and s["asset"]=="US500"]
episodes=[]
for s in tran:
    t=datetime.fromisoformat(s["entry_utc"].replace("+00:00",""))
    if episodes and episodes[-1]["system"]==s["system"] and episodes[-1]["side"]==s["side"] and (t-episodes[-1]["last"]).total_seconds()<=180:
        episodes[-1]["count"]+=1; episodes[-1]["last"]=t
    else:
        episodes.append(dict(system=s["system"],side=s["side"],first=s["entry_utc"],last=t,count=1,lot=s["lot"],detail=s["skip_detail"],price=s["price"]))
for ep in episodes: ep["last"]=ep["last"].isoformat()
caps=collections.Counter()
for s in tran:
    m=re.search(r">([\d.]+)",s["skip_detail"]); caps[m.group(1) if m else "?"]+=1
held=collections.Counter()
for s in tran:
    m=re.search(r"tran_lot ([\d.]+)\+",s["skip_detail"]); held[m.group(1) if m else "?"]+=1
e_info=dict(tran_signals=len(tran),by_system=dict(collections.Counter(s["system"] for s in tran)),
            episodes=len(episodes),caps=dict(caps),held=dict(held),
            first=tran[0]["entry_utc"] if tran else None,last=tran[-1]["entry_utc"] if tran else None,
            episode_list=episodes)
# LAYER lines u13
layer=[l.strip() for l in open(f"{DATA}/demo_he_run_events.log") if "LAYER" in l]
e_info["layer_lines"]=len(layer); e_info["layer_sample"]=layer[:3]+layer[-3:]

result=dict(baseline=base,variants=variants,excluded=excluded,proposals=proposals,d=d_info,c=c_info,e=e_info)
os.makedirs(OUT,exist_ok=True)
with open(os.path.join(OUT,"lenh_baseline.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(trades[0].keys())); w.writeheader(); w.writerows(trades)
with open(os.path.join(OUT,"BANG_TONG_HOP.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["proposal","option","n","wins","wr","pts","max_dd","delta_pts"]); w.writeheader()
    for p in proposals: w.writerow({k:p[k] for k in w.fieldnames})
with open(os.path.join(OUT,"ket_qua.json"),"w") as f: json.dump(result,f,ensure_ascii=False,indent=1)
print(json.dumps({k:result[k] for k in ("baseline","variants","proposals","d")},ensure_ascii=False,indent=1))
print("C",{k:v for k,v in c_info.items() if k!="trades"})
print("E",{k:v for k,v in e_info.items() if k not in ("episode_list","layer_sample")})
print("episodes sample",episodes[:5])

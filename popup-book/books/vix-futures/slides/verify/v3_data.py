import pandas as pd, numpy as np, json
CUT=pd.Timestamp("2026-06-03")
v=pd.read_csv("../src/VIX_History.csv",parse_dates=["DATE"]).set_index("DATE")["CLOSE"]
v=v[v.index<=CUT]
vx=pd.read_parquet("../src/cboe_vx_monthly_settlements_2004_2026.parquet")
vx=vx[(vx.trade_date<=CUT)&(vx.settle>0)].copy()
vx["dte"]=(vx.expiry-vx.trade_date).dt.days
# ---- events
s=v[v.index>=pd.Timestamp("2004-03-26")]
peaks=[]
vals=s.values; idx=s.index
for i in range(len(s)):
    lo=max(0,i-40); hi=min(len(s),i+41)
    if vals[i]>=35 and vals[i]==vals[lo:hi].max():
        peaks.append(idx[i])
print("peaks:",[(p.date().isoformat(),float(s[p])) for p in peaks])
out={"events":[]}
allv=v
for p in peaks:
    i=allv.index.get_loc(p)
    pre=float(np.median(allv.values[i-60:i-20]))
    path=allv.values[i:i+121]
    ex=(path-pre)/(path[0]-pre)
    def first_le(th):
        w=np.where(ex<=th)[0]
        return int(w[0]) if len(w) else None
    t50,t25=first_le(0.5),first_le(0.25)
    # futures on peak day
    day=vx[vx.trade_date==p].sort_values("expiry")
    live=day[day.dte>=1]
    f1=live.iloc[0]; f2=live.iloc[1] if len(live)>1 else None
    ev={"date":p.date().isoformat(),"spot":float(allv[p]),"pre":pre,"t50":t50,"t25":t25,
        "ratio":(t25/t50 if t50 and t25 else None),
        "f1":float(f1.settle),"f1_dte":int(f1.dte),"f2":(float(f2.settle) if f2 is not None else None),"f2_dte":(int(f2.dte) if f2 is not None else None),
        "ex":[round(float(x),4) for x in ex[:121]],"path":[round(float(x),2) for x in path]}
    # same contract f2: path until expiry and final settlement (last row)
    if f2 is not None:
        c=vx[vx.expiry==f2.expiry].sort_values("trade_date")
        c=c[c.trade_date>=p]
        ev["f2_path"]=[(d.date().isoformat(),float(x)) for d,x in zip(c.trade_date,c.settle)][:80]
        ev["f2_last"]=float(c.settle.iloc[-1]); ev["f2_last_date"]=c.trade_date.iloc[-1].date().isoformat()
    out["events"].append(ev)
    print(f"{ev['date']}: spot {ev['spot']:.2f} pre {pre:.1f} | front {ev['f1']:.2f} ({ev['f1_dte']}d) second {ev['f2']} ({ev['f2_dte']}d) | t50={t50} t25={t25} ratio={ev['ratio']}")
# share of spike priced by futures: (f - pre)/(spot - pre)
for ev in out["events"]:
    print("  ",ev["date"],"front priced share of excess: %.2f ; second: %.2f"%((ev["f1"]-ev["pre"])/(ev["spot"]-ev["pre"]),(ev["f2"]-ev["pre"])/(ev["spot"]-ev["pre"])))
# ---- average relaxation & fits (pooled median of normalized excess)
E=np.array([e["ex"] for e in out["events"] if len(e["ex"])==121])
med=np.median(E,axis=0); out["median_ex"]=[round(float(x),4) for x in med]
t=np.arange(1,121)
from scipy.optimize import curve_fit
y=med[1:]
pe,_=curve_fit(lambda t,k: np.exp(-k*t),t,y,p0=[0.05])
pp,_=curve_fit(lambda t,c,p_: (1+t/c)**(-p_),t,y,p0=[5,1.0],maxfev=20000)
p2,_=curve_fit(lambda t,w,k1,k2: w*np.exp(-k1*t)+(1-w)*np.exp(-k2*t),t,y,p0=[0.6,0.2,0.01],maxfev=20000)
rm=lambda f: float(np.sqrt(np.mean((f-y)**2)))
out["fit"]={"exp_k":float(pe[0]),"exp_rmse":rm(np.exp(-pe[0]*t)),"pow_c":float(pp[0]),"pow_p":float(pp[1]),"pow_rmse":rm((1+t/pp[0])**(-pp[1])),
            "two_w":float(p2[0]),"two_k1":float(p2[1]),"two_k2":float(p2[2]),"two_rmse":rm(p2[0]*np.exp(-p2[1]*t)+(1-p2[0])*np.exp(-p2[2]*t))}
print("fits:",out["fit"]); print("exp half-life days:",np.log(2)/pe[0]," two-exp half-lives:",np.log(2)/p2[1],np.log(2)/p2[2])
json.dump(out,open("events.json","w"))
# ---- shape stats
d=pd.read_csv("../src/paperA/curve_shape_7pt_2026-06-12.csv",parse_dates=["ts_event"])
print("shape: n",len(d)," nflips>=1: %.1f%%"%(100*(d.nflips>=1).mean())," >=2: %.1f%%"%(100*(d.nflips>=2).mean())," >=3: %.1f%%"%(100*(d.nflips>=3).mean()))
bk=d[d.vix>d.c0]; print("  backwardation-day (vix>c0) share nonmono: %.1f%% (n=%d)"%(100*(bk.nflips>=1).mean(),len(bk)))
ex=d[(d.nflips==1)&(d.c1-d.vix>1.0)&(d.c5<d[["c1","c2","c3","c4"]].max(axis=1)-0.6)].head(5); print(ex.to_string())
ex2=d[(d.nflips==1)&(d.vix-d.c1>3)].head(5); print(ex2.to_string())

import numpy as np, json, pandas as pd
from scipy.stats import norm
D="data/"
def gamma(S,K,T,sig):
    d1=(np.log(S/K)+0.5*sig*sig*T)/(sig*np.sqrt(T)); return norm.pdf(d1)/(S*sig*np.sqrt(T))
def bs(S,K,T,sig,cp):
    d1=(np.log(S/K)+0.5*sig*sig*T)/(sig*np.sqrt(T)); d2=d1-sig*np.sqrt(T)
    return S*norm.cdf(d1)-K*norm.cdf(d2) if cp==1 else K*norm.cdf(-d2)-S*norm.cdf(-d1)
# c1-3 / c0-2: dollar gamma of one option
S=np.arange(50,151,1.0); T=0.25; sig=0.20
dg=gamma(S,100,T,sig)*S*S
json.dump({"note":"K=100, T=0.25y, sigma=20%, r=0. dollar_gamma = Gamma*S^2","S":S.tolist(),"dollar_gamma":np.round(dg,4).tolist()},open(D+"c1_dollar_gamma.json","w"))
# c2-2: 1/K^2 weighted bumps and their sum
Ks=np.arange(40,201,5.0); S2=np.arange(60,141,1.0)
bumps={int(k):np.round(gamma(S2,k,T,sig)*S2*S2/k**2*5.0,5).tolist() for k in Ks}
tot=np.sum([gamma(S2,k,T,sig)*S2*S2/k**2*5.0 for k in Ks],axis=0)
json.dump({"note":"each bump = (1/K^2)*Gamma(S,K)*S^2*dK with dK=5; total over K=40..200. T=0.25y sigma=20%","S":S2.tolist(),"bumps":bumps,"total":np.round(tot,5).tolist(),"show_strikes":[70,80,90,100,110,120,130]},open(D+"c2_strip_flat.json","w"))
print("c2 total min/max over S=60..140:",tot.min(),tot.max())
# c3-5: per-strike contribution with a realistic-looking skew (schematic)
F=5000.0; T30=30/365
def vol(k):
    return 0.14+1.0*np.log(F/k) if k<F else max(0.14-0.6*np.log(k/F),0.10)
strikes=np.arange(3000,6001,25.0); K0=5000.0
con=[]
for i,k in enumerate(strikes):
    q=bs(F,k,T30,vol(k),-1) if k<K0 else (bs(F,k,T30,vol(k),1) if k>K0 else 0.5*(bs(F,k,T30,vol(k),-1)+bs(F,k,T30,vol(k),1)))
    con.append((2/T30)*25.0/k**2*q)
con=np.array(con); vix=100*np.sqrt(con.sum())
# bucket by moneyness
b=lambda lo,hi: float(con[(strikes>=lo*F)&(strikes<hi*F)].sum()/con.sum())
buckets={"puts <85%":b(0,0.85),"puts 85-90%":b(0.85,0.90),"puts 90-95%":b(0.90,0.95),"puts 95-100%":b(0.95,1.0),"calls 100-105%":b(1.0,1.05),"calls >105%":b(1.05,9)}
print("c3-5 VIX",vix,buckets)
# same strip but deep OTM put quotes widened: mid lifted (bid 0 -> ask doubled illustration): multiply put quotes below 90% by 3
con2=con.copy(); con2[strikes<0.90*F]*=3
print("   if quotes of puts <90% tripled: VIX",100*np.sqrt(con2.sum()))
json.dump({"note":"schematic smile: ATM 14%, puts +1.0*ln(F/K), calls -0.6*ln(K/F) floored 10%; F=5000, 30 days, strike step 25","strikes":strikes.tolist(),"share":np.round(con/con.sum(),5).tolist(),"vol":[round(vol(k),4) for k in strikes],"vix":vix,"buckets":buckets,"vix_if_deep_put_quotes_x3":100*np.sqrt(con2.sum())},open(D+"c3_strip_contrib.json","w"))
# c4-3 jensen numbers
rows=[]
for vv in (0.3,0.6,1.0,1.4):
    s=vv*np.sqrt(0.25); m2=400*np.exp(s*s); varX2=m2**2*(np.exp(4*s*s)-1)
    rows.append({"vol_of_vol":vv,"sqrt_E_X2":round(float(np.sqrt(m2)),2),"exact":20.0,"second_order":round(float(np.sqrt(m2)-varX2/(8*m2**1.5)),2)})
json.dump({"note":"VIX_T lognormal, E[VIX_T]=20, horizon 0.25y","rows":rows},open(D+"c4_jensen.json","w"))
# c5-1 OU curves
taus=np.linspace(0,1,101); th=20; kap=4
json.dump({"note":"schematic: theta=20, kappa=4/yr","tau_years":taus.tolist(),"curves":{str(s0):np.round(th+(s0-th)*np.exp(-kap*taus),3).tolist() for s0 in (12,16,25,40)}},open(D+"c5_ou_curves.json","w"))
# c5-2 exp vs power law shapes
t=np.arange(0,121)
json.dump({"t":t.tolist(),"exp":np.round(np.exp(-0.0716*t),5).tolist(),"pow":np.round((1+t/1.80)**(-0.563),5).tolist()},open(D+"c5_exp_vs_pow.json","w"))
print("done")

import numpy as np
from scipy.stats import norm
from scipy.integrate import quad
rng=np.random.default_rng(7)
def bs(S,K,T,sig,cp):
    if T<=0: return max(cp*(S-K),0.0)
    d1=(np.log(S/K)+0.5*sig*sig*T)/(sig*np.sqrt(T)); d2=d1-sig*np.sqrt(T)
    return S*norm.cdf(d1)-K*norm.cdf(d2) if cp==1 else K*norm.cdf(-d2)-S*norm.cdf(-d1)
def delta(S,K,T,sig): 
    d1=(np.log(S/K)+0.5*sig*sig*T)/(sig*np.sqrt(T)); return norm.cdf(d1)
def gamma(S,K,T,sig):
    d1=(np.log(S/K)+0.5*sig*sig*T)/(sig*np.sqrt(T)); return norm.pdf(d1)/(S*sig*np.sqrt(T))
print("== 1. delta-hedged P&L (r=0): simulated vs sum 1/2 Gamma S^2 (r^2 - sI^2 dt)")
S0,K,T,sI,sR=100,100,0.25,0.20,0.30; n=63*26; dt=T/n
for trial in range(3):
    z=rng.standard_normal(n); S=S0*np.exp(np.cumsum((-0.5*sR**2)*dt+sR*np.sqrt(dt)*z)); S=np.r_[S0,S]
    pnl=0; approx=0
    for i in range(n):
        t=T-i*dt
        d=delta(S[i],K,t,sI); g=gamma(S[i],K,t,sI)
        dV=bs(S[i+1],K,t-dt,sI,1)-bs(S[i],K,t,sI,1)
        pnl+=dV-d*(S[i+1]-S[i])
        r=(S[i+1]-S[i])/S[i]
        approx+=0.5*g*S[i]**2*(r*r-sI*sI*dt)
    print(f"  path {trial}: hedged P&L {pnl:.4f}   formula {approx:.4f}")
print("== 2. dollar gamma of 1/K^2-weighted strip is flat in S")
Ks=np.arange(20,400.01,0.5)
for S in (70,85,100,115,130):
    tot=sum((1/k**2)*gamma(S,k,0.25,0.2)*S*S*0.5 for k in Ks)
    print(f"  S={S}: sum w*Gamma*S^2 = {tot:.5f}   single K=100 option: {gamma(S,100,0.25,0.2)*S*S/100**2:.5f}")
print("== 3. log-contract identity on a diffusion path: 2*(sum dS/S - ln(ST/S0)) vs sum r^2")
n=252*78; dt=1/n; sig=0.2
z=rng.standard_normal(n); S=np.r_[100,100*np.exp(np.cumsum(-0.5*sig**2*dt+sig*np.sqrt(dt)*z))]
r=np.diff(S)/S[:-1]; x=np.diff(np.log(S))
print(f"  2*(sum dS/S - ln ST/S0) = {2*(r.sum()-np.log(S[-1]/S[0])):.6f}   sum x^2 = {(x**2).sum():.6f}   sigma^2 T = {sig**2:.6f}")
print("== 4. Carr-Madan: -ln(ST/K0) + (ST-K0)/K0 = int_0^K0 (K-ST)^+/K^2 dK + int_K0^inf (ST-K)^+/K^2 dK")
K0=100
for ST in (60,90,100,125,180):
    lhs=-np.log(ST/K0)+(ST-K0)/K0
    a=quad(lambda k:max(k-ST,0)/k**2,1e-9,K0,points=[ST] if ST<K0 else None)[0]
    b=quad(lambda k:max(ST-k,0)/k**2,K0,2000,points=[ST] if ST>K0 else None)[0]
    print(f"  ST={ST}: lhs {lhs:.6f}  rhs {a+b:.6f}")
print("== 5. Cboe formula on flat-vol BS prices (r=0): recovers sigma")
def cboe_var(F,T,strikes,volfun):
    K0=strikes[strikes<=F].max()
    tot=0; contrib=[]
    for i,k in enumerate(strikes):
        dK=(strikes[i+1]-strikes[i-1])/2 if 0<i<len(strikes)-1 else (strikes[1]-strikes[0] if i==0 else strikes[-1]-strikes[-2])
        if k<K0: q=bs(F,k,T,volfun(k),-1)
        elif k>K0: q=bs(F,k,T,volfun(k),1)
        else: q=0.5*(bs(F,k,T,volfun(k),-1)+bs(F,k,T,volfun(k),1))
        c=(2/T)*dK/k**2*q; tot+=c; contrib.append(c)
    corr=(1/T)*(F/K0-1)**2
    return tot-corr, tot, corr, np.array(contrib), K0
F=5003.0; T=30/365
for step in (5,25,50):
    strikes=np.arange(2500,7500+1,step,dtype=float)
    v,tot,corr,_,K0=cboe_var(F,T,strikes,lambda k:0.20)
    print(f"  strike step {step}: K0={K0:.0f}  sum={tot:.6f} corr={corr:.2e}  VIX={100*np.sqrt(v):.4f}  (without corr {100*np.sqrt(tot):.4f})")
print("   exact correction 2/T*(F/K0-1-ln(F/K0)) vs (1/T)(F/K0-1)^2:")
for K0 in (5000.,4975.,4950.):
    print(f"   K0={K0}: {2/T*(F/K0-1-np.log(F/K0)):.3e}  vs  {(1/T)*(F/K0-1)**2:.3e}")
print("== 5b. skewed smile: contribution by strike region")
skew=lambda k: 0.16+0.9*max(np.log(F/k),0)**1.0*0.35+0.02*max(np.log(k/F),0)
strikes=np.arange(2500,7500+1,25,dtype=float)
v,tot,corr,con,K0=cboe_var(F,T,strikes,skew)
print(f"  VIX={100*np.sqrt(v):.2f}; share from puts K<0.9F: {con[strikes<0.9*F].sum()/tot:.3f}; puts 0.9F..K0: {con[(strikes>=0.9*F)&(strikes<=K0)].sum()/tot:.3f}; calls: {con[strikes>K0].sum()/tot:.3f}")
import json
json.dump({"F":F,"K0":K0,"strikes":strikes.tolist(),"contrib":(con/tot).tolist(),"vol":[skew(k) for k in strikes],"vix":100*np.sqrt(v)},open("strip_contrib.json","w"))
print("== 6. 30-day interpolation with T1=23d, T2=37d")
N1,N2=23*1440,37*1440; N30=30*1440; N365=365*1440
s1,s2=0.18**2,0.22**2; T1,T2=N1/N365,N2/N365
vix=100*np.sqrt((T1*s1*(N2-N30)/(N2-N1)+T2*s2*(N30-N1)/(N2-N1))*N365/N30)
print(f"  VIX={vix:.3f}; total variance interp: {(T1*s1+T2*s2)/2*365/30:.6f} -> {100*np.sqrt((T1*s1+T2*s2)/2*365/30):.3f}")
print("== 7. Jensen: lognormal VIX_T, E=20? exact vs 2nd-order")
for volofvol in (0.3,0.6,1.0,1.4):
    T=0.25; s=volofvol*np.sqrt(T); m2=20.0**2*np.exp(s*s)  # choose E[X]=20 → X=20*exp(sZ - s^2/2); E[X^2]=400 e^{s^2}
    EX=20.0; varX2=m2**2*(np.exp(4*s*s)-1)   # X^2 lognormal with sd 2s: Var = E[X^2]^2 (e^{4s^2}-1)
    approx=np.sqrt(m2)-varX2/(8*m2**1.5)
    print(f"  vol-of-vol {volofvol}: sqrt(E[X^2])={np.sqrt(m2):.3f}  exact F={EX:.3f}  2nd-order={approx:.3f}  exact gap={np.sqrt(m2)-EX:.3f}; check F=sqrt(E[X^2]-Var X): {np.sqrt(m2-(m2-EX**2)):.3f}")

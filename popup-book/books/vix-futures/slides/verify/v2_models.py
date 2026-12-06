import numpy as np, json
from scipy.integrate import quad, solve_ivp
from scipy.stats import ncx2
rng=np.random.default_rng(11)
tb=30/365
# ---------- Zhu & Lian ----------
def ab(kap,th,lam=0,muV=0,muS=0,sigS=0,rhoJ=0):
    a=(1-np.exp(-kap*tb))/(kap*tb)
    mbar=np.exp(muS+0.5*sigS**2)/(1-rhoJ*muV)-1 if lam>0 else 0.0
    c=2*(mbar-(muS+rhoJ*muV))
    b=(th+lam*muV/kap)*(1-a)+lam*c
    return a,b
def mgf(phi,tau,V,kap,th,sv,lam=0,muV=0):
    D=2*kap*phi/(sv**2*phi+(2*kap-sv**2*phi)*np.exp(kap*tau))
    C=-(2*kap*th/sv**2)*np.log(1+sv**2*phi*(np.exp(-kap*tau)-1)/(2*kap))
    A=0.0
    if lam>0:
        A=(2*muV*lam/(2*muV*kap-sv**2))*np.log(1+phi*(sv**2-2*muV*kap)*(np.exp(-kap*tau)-1)/(2*kap*(1-muV*phi)))
    return np.exp(C+D*V+A), (C,D,A)
def fut_exact(vix,tau,kap,th,sv,**jp):
    a,b=ab(kap,th,jp.get('lam',0),jp.get('muV',0),jp.get('muS',0),jp.get('sigS',0),jp.get('rhoJ',0))
    V=((vix/100)**2-b)/a
    f=lambda s:(1-np.exp(-s*b)*mgf(-s*a,tau,V,kap,th,sv,jp.get('lam',0),jp.get('muV',0))[0])/s**1.5
    I=quad(f,0,1,limit=400)[0]+quad(f,1,np.inf,limit=400)[0]
    return 100*I/(2*np.sqrt(np.pi)), V, a, b
kap,th,sv=2.268,0.0444,0.3856
print("== ZL1: a,b for SV:",ab(kap,th))
# a by numerical integration of E[V_s]
V0=0.02
num=quad(lambda u: th+(V0-th)*np.exp(-kap*u),0,tb)[0]/tb
a,b=ab(kap,th); print("   (1/tb)∫E[V] =",num," aV+b =",a*V0+b)
print("== ZL2: sqrt identity:", [ (x, quad(lambda s:(1-np.exp(-s*x))/s**1.5,0,np.inf)[0]/(2*np.sqrt(np.pi)), np.sqrt(x)) for x in (0.02,0.5,4.0)])
print("== ZL3: MGF coefficients vs Riccati ODE (with jumps)")
lam,muV=0.5,0.05
for phi in (-5.0,-40.0):
    tau=0.5
    def rhs(t,y):
        D,C,A=y
        return [-kap*D+0.5*sv**2*D*D, kap*th*D, lam*(1/(1-muV*D)-1)]
    sol=solve_ivp(rhs,[0,tau],[phi,0,0],rtol=1e-11,atol=1e-13)
    _, (C,D,A)=mgf(phi,tau,0.03,kap,th,sv,lam,muV)
    print(f"   phi={phi}: closed D,C,A = {D:.8f},{C:.8f},{A:.8f} ; ODE = {sol.y[0,-1]:.8f},{sol.y[1,-1]:.8f},{sol.y[2,-1]:.8f}")
print("== ZL4: exact futures formula vs non-central chi-square integration (SV)")
def fut_ncx2(vix,tau):
    a,b=ab(kap,th); V=((vix/100)**2-b)/a
    c=sv**2*(1-np.exp(-kap*tau))/(4*kap); d=4*kap*th/sv**2; nc=V*np.exp(-kap*tau)/c
    f=lambda v: np.sqrt(a*v+b)*ncx2.pdf(v/c,d,nc)/c
    return 100*quad(f,0,np.inf,limit=400)[0]
for vix,tau in ((15.63,30/365),(15.63,0.5),(40.0,0.25),(12.0,1.0)):
    print(f"   VIX={vix}, tau={tau:.3f}: formula {fut_exact(vix,tau,kap,th,sv)[0]:.5f}   ncx2 {fut_ncx2(vix,tau):.5f}")
print("== ZL5: with variance jumps: formula vs Monte Carlo")
def mc(vix,tau,lam,muV,n=400000,steps=400):
    a,b=ab(kap,th,lam,muV); V=np.full(n,((vix/100)**2-b)/a); dt=tau/steps
    for _ in range(steps):
        Vp=np.maximum(V,0)
        V=V+kap*(th-Vp)*dt+sv*np.sqrt(Vp*dt)*rng.standard_normal(n)
        J=rng.random(n)<lam*dt
        V=V+J*rng.exponential(muV,n)
    x=100*np.sqrt(np.maximum(a*np.maximum(V,0)+b,0)); return x.mean(), x.std()/np.sqrt(n)
m,se=mc(18.0,0.25,0.5,0.05); print(f"   SVVJ-type (lam=0.5, muV=0.05) VIX=18 tau=0.25: formula {fut_exact(18.0,0.25,kap,th,sv,lam=0.5,muV=0.05)[0]:.4f}  MC {m:.4f} ± {se:.4f}")
print("== ZL6: convexity approximations vs exact, SV, VIX0=15.63, 1y, vary sigma_V")
def moments(V,tau,kap,th,sv):
    e=np.exp(-kap*tau); m=th+(V-th)*e
    var=V*sv**2/kap*(e-e*e)+th*sv**2/(2*kap)*(1-e)**2
    return m,var
rows=[]
for s in (0.1,0.2,0.3856,0.6,0.8,1.0):
    Fx,V,a,b=fut_exact(15.63,1.0,kap,th,s)
    m,var=moments(V,1.0,kap,th,s); x=a*m+b; vx=a*a*var
    naive=100*np.sqrt(x); lin=100*(np.sqrt(x)-vx/(8*x**1.5))
    rows.append((s,Fx,naive,lin))
    print(f"   sigma_V={s}: exact {Fx:.3f}  sqrt(E[VIX^2]) {naive:.3f}  2nd-order {lin:.3f}  err {100*(lin/Fx-1):+.2f}%")
json.dump({"rows":rows},open("zl_convexity.json","w"))
print("== ZL7: model curve at VIX=15.63 (SV params) 0..250 days")
curve=[(d,fut_exact(15.63,d/365,kap,th,sv)[0]) for d in (1,10,30,60,90,120,150,180,210,250)]
print("  ",[(d,round(f,2)) for d,f in curve])
curve40=[(d,fut_exact(40.0,d/365,kap,th,sv)[0]) for d in (1,10,30,60,90,120,150,180,210,250)]
print("   VIX=40:",[(d,round(f,2)) for d,f in curve40])
json.dump({"calm":curve,"stress":curve40,"a":ab(kap,th)[0],"b":ab(kap,th)[1]},open("zl_curves.json","w"))
# ---------- two-factor ----------
print("== TF1: two-factor formula vs ODE")
kS,kth,thbar=6.885277,0.755096,22.994175
def F2(tau,S,thet):
    B=np.exp(-kS*tau); C=kS/(kS-kth)*(np.exp(-kth*tau)-np.exp(-kS*tau))
    return thbar+(S-thbar)*B+(thet-thbar)*C
for S,thet in ((14,18),(45,28),(20,30)):
    sol=solve_ivp(lambda t,y:[kS*(y[1]-y[0]),kth*(thbar-y[1])],[0,1.0],[S,thet],rtol=1e-11,atol=1e-12,dense_output=True)
    print(f"   S={S},theta={thet}: F(0.1)={F2(0.1,S,thet):.5f} ODE {sol.sol(0.1)[0]:.5f};  F(0.75)={F2(0.75,S,thet):.5f} ODE {sol.sol(0.75)[0]:.5f}")
print("   half-lives (trading days): S", np.log(2)/kS*252, " theta", np.log(2)/kth*252, "; calendar days:", np.log(2)/kS*365, np.log(2)/kth*365)
ts=np.log(kS/kth)/(kS-kth); print("   C(tau) peaks at tau*=",ts,"yr =",ts*365,"days; C max=",kS/(kS-kth)*(np.exp(-kth*ts)-np.exp(-kS*ts)))
# hump example
for S,thet in ((20,30),(30,16)):
    taus=np.linspace(0,1,201); f=F2(taus,S,thet); i=np.argmax(f) if thet>S else np.argmin(f)
    print(f"   S={S},theta={thet}: extremum at tau={taus[i]:.3f} value {f[i]:.2f}, F(0)={f[0]:.2f}, F(1)={f[-1]:.2f}")
# ---------- log three-factor closed form vs MC ----------
print("== L3: lognormal closed form vs MC")
k=np.array([8.0,1.5,0.2]); Sig=np.array([[0.9,0,0],[0.3,0.5,0],[0.1,0.1,0.25]]); Smat=Sig@Sig.T
X0=np.array([0.3,-0.1,0.05]); d0=np.log(19.0); tau=0.4
mean=d0+(np.exp(-k*tau)*X0).sum()
var=sum(Smat[i,j]*(1-np.exp(-(k[i]+k[j])*tau))/(k[i]+k[j]) for i in range(3) for j in range(3))
closed=np.exp(mean+0.5*var)
n=400000; steps=400; dt=tau/steps; X=np.tile(X0,(n,1))
for _ in range(steps):
    X=X-X*k*dt+np.sqrt(dt)*rng.standard_normal((n,3))@Sig.T
mcv=np.exp(d0+X.sum(1))
print(f"   closed {closed:.4f}  MC {mcv.mean():.4f} ± {mcv.std()/np.sqrt(n):.4f}  (convexity term adds {100*(np.exp(0.5*var)-1):.2f}%)")
print("== CAL: one weekday holiday in a 30-day window")
for w_wk,w_hol in ((0.27,0.65),(0.27,0.73),(0.27,0.47)):
    Bref=22+8*w_wk; B=Bref-(1-w_hol)
    print(f"   w_wk={w_wk}, w_hol={w_hol}: Bref={Bref:.2f}, effect = {100*0.5*np.log(B/Bref):.2f}%")

"""Nachrechnen der Zahlen auf den Spickzetteln (Ausgabe auf der Konsole, schreibt nichts).
Aufruf: python tools/spickzettel/calc.py   (braucht numpy und scipy)
"""
import numpy as np
from scipy import stats as st
from math import sqrt, ceil
print("== W01")
for sd in (2.0,4.0,4.1,5.0):
    se=sd*sqrt(2/30); t=2.1/se; print("K1 sd",sd,"p",round(2*st.t.sf(t,58),4))
se=4*sqrt(2/30); tc=st.t.ppf(.975,58); print("KI MUC",2.1-tc*se,2.1+tc*se,"d",2.1/4)
for n in (20,500,1000,1720,1740,5000):
    se=180*sqrt(2/n); df=2*n-2; t=12/se; tc=st.t.ppf(.975,df)
    print("K2 n",n,"p",round(2*st.t.sf(t,df),4),"KI",round(12-tc*se,1),round(12+tc*se,1))
print("SE 3/sqrt(9),900",3/3,3/30)
print("K3 230*2/60",230*2/60,"6min",230*6/60)
for s in (4,8,2): print("K3 Direkt sdnew",s,st.norm.cdf(2/sqrt(16+s*s)))
for s in (2,4,8): print("K4 d",2/s,"Direkt",st.norm.cdf(2/(s*sqrt(2))))
h=5e6*4/3600; print("K5 h",h,180e6/h, 180e6/(5e6*120/3600), 180e6/(5e6*130/3600))
se=240*sqrt(2/100000); print("K5 p",2*st.norm.sf(4/se))
np.random.seed(42); N=40
se_vals=np.random.uniform(0.4,2.0,N); eff=np.random.normal(2.0,se_vals,N); sig=(eff/se_vals)>1.96
print("K6 all",eff.mean(),"nsig",sig.sum(),"sigmean",eff[sig].mean(),"gew",np.sum(eff[sig]/se_vals[sig]**2)/np.sum(1/se_vals[sig]**2), "neg", (eff<0).sum())
# Abschluss-Satz: 100 Fahrten 50 je Gruppe 12.5 vs 10.5 SD 4
se=4*sqrt(2/50); tc=st.t.ppf(.975,98); print("Abschluss KI",2-tc*se,2+tc*se, 2-1.96*se, 2+1.96*se)
print("== W02")
for n in (20,180,246,500): 
    se=8/sqrt(n); print("K1 n",n,"SE",se,"P within 1",2*st.norm.cdf(1/se)-1)
np.random.seed(42); K=np.random.uniform(1,10,100); R=5.25-0.5*K+np.random.normal(0,1.5,100); E=R-R.mean()+2.5
for g in (10,9,7,4): b=K<=g; print("K2 grenze",g,b.sum(),round(E[b].mean(),2), "fehlende", round(E[~b].mean(),2) if (~b).any() else None)
for E_ in (3.0,2.0,1.5,1.0,0.8,0.75,0.7): print("K4 E",E_,(1.96*8/E_)**2,ceil((1.96*8/E_)**2))
for n in (10,40,100,400,1000,110): print("K4 n",n,1.96*8/sqrt(n))
print("s=12 n=110",1.96*12/sqrt(110),(1.96*12/1.5)**2, "t10", st.t.ppf(.975,9))
for n,s in ((40,8),(20,8),(110,8),(110,15),(390,15),(380,15)): h=1.96*s/sqrt(n); print("K5",n,s,round(2.5-h,2),round(2.5+h,2))
print("== W03")
for k,n in ((3,5),(7,10),(16,20),(41,50),(428,500),(4,5),(400,500)):
    b=st.beta(k+1,n-k+1); print("K1",k,n,round(b.ppf(.025),3),round(b.ppf(.975),3))
ev=.95*.03+.08*.97; print("K2",ev,.95*.03/ev)
for f in (.03,.02): print(" fa",f,.95*.03/(.95*.03+f*.97))
print(" prior50",.95*.5/(.95*.5+.08*.5), "F3", .9*.1/(.9*.1+.1*.9))
for m,s in ((0,10),(8,10),(8,3.5),(8,3),(8,2),(8,1)): print("K3",m,s,st.norm.cdf(0,m,s),st.norm.ppf([.025,.975],m,s))
d=np.array([3,7,5,9,6.]); sdd=d.std(ddof=1); print("K4 mean",d.mean(),"sd",sdd,"se",sdd/sqrt(5))
def rl(t): return np.exp(-0.5*((d-t)**2).sum()/sdd**2 + 0.5*((d-6)**2).sum()/sdd**2)
for t in (2,3,4,5,6,6.4,7,8): print("  relL",t,round(rl(t),3), "prior", round(st.norm.pdf(t,8,2),3), "prod", round(rl(t)*st.norm.pdf(t,8,2),3))
def post(m,s,dm=6,ds=sdd/sqrt(5)):
    w1,w2=1/s**2,1/ds**2; pm=(w1*m+w2*dm)/(w1+w2); ps=sqrt(1/(w1+w2)); return pm,ps
for m,s in ((8,2),(8,10),(8,1),(20,1)):
    pm,ps=post(m,s); print("K5",m,s,round(pm,2),round(ps,3),np.round(st.norm.ppf([.025,.975],pm,ps),2))
pm,ps=post(8,2); print("gewichte", (1/1)/(1/4+1), "P(theta>5)",st.norm.sf(5,pm,ps),"P>4",st.norm.sf(4,pm,ps),"P>6",st.norm.sf(6,pm,ps))
print("mit SD=1 exakt:", post(8,2,6,1.0))
for a,b in ((.9,2.2),(.5,2.2),(.9,4.0),(ps,sdd)):
    s=sqrt(a*a+b*b); print("K6",a,b,round(s,2),np.round(st.norm.ppf([.025,.975],6.4,s),1),round(st.norm.cdf(0,6.4,s)*100,1))

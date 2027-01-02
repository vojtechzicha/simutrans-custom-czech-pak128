"""two.py : several slanting photographs of one side solved together. photo = {name: x}, anchors = {name: u}, equal = [(names of points at one pitch)]"""
import numpy as np
from scipy.optimize import least_squares
def solve(P,anchor,equal=(),mirror=(),L=26.4):
    names=sorted({n for p in P for n in p}); I={n:i for i,n in enumerate(names)}
    def cam(p,k): x0,s,c=k; u=p; return x0+s*(u-L/2)/(1+c*(u-L/2))
    def f(v,full=False):
        u=v[:len(names)]; r=[]
        for j,p in enumerate(P):
            k=v[len(names)+3*j:len(names)+3*j+3]; x=np.array([p[n] for n in p]); q=u[[I[n] for n in p]]; d=1+k[2]*(q-L/2); px=k[0]+k[1]*(q-L/2)/d; loc=abs(k[1])/d**2; r+=list((px-x)/np.maximum(loc,2)/.03)
        r+=[(u[I[n]]-a)/.03 for n,a in anchor.items() if n in I]
        for e in equal:
            c=np.array([np.mean([u[I[m]] for m in (n if isinstance(n,tuple) else (n,))]) for n in e]); r+=list(np.diff(c,2)/.03)
        for a,b in mirror: r.append((u[I[a]]+u[I[b]]-L)/.03)
        return np.array(r)
    best=None
    for s in np.linspace(.02,.06,3):
        for sg in range(2**len(P)):
            v=np.r_[np.zeros(len(names)),*[[np.mean(list(p.values())),(max(p.values())-min(p.values()))/24,(s if sg>>j&1 else -s)] for j,p in enumerate(P)]]
            for n in names:
                j=next(j for j,p in enumerate(P) if n in p); p=P[j]; lo,hi=min(p.values()),max(p.values()); v[I[n]]=1+(p[n]-lo)/(hi-lo)*24.4
            try: o=least_squares(f,v,loss="soft_l1",max_nfev=400)
            except Exception: continue
            if best is None or o.cost<best.cost: best=o
    u=best.x; print("cost",round(best.cost,2)); return {n:round(float(u[I[n]]),2) for n in names}

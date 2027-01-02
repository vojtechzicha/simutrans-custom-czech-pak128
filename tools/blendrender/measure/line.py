"""The quick test of a side: one photograph sees the places m along it as m = (p u + q) / (r u + 1). fit(P, use) solves that for P = [(name, m of the model, pixel)] and prints how far every mark lies off in cm; z([(a, b), ..], [(x, y), ..]) makes such a list of windows or doors. Every section of an articulated tram by itself: on a curve they don't stand in one line."""
import numpy as np
from scipy.optimize import least_squares
def z(L,X,n=""): return [(n,a,x) for (a,b),(x,y) in zip(L,X) for a,x in ((a,x),(b,y))]
def fit(P,use=None,name="",tell=True):
    m=np.array([p[1] for p in P],float); u=np.array([p[2] for p in P],float); c,s=u.mean(),u.std(); v=(u-c)/s; k=np.array([use is None or p[0] in use for p in P])
    A=np.c_[v,np.ones_like(v),-v*m][k]; t=np.linalg.lstsq(A,m[k],rcond=None)[0]; f=lambda t,v:(t[0]*v+t[1])/(t[2]*v+1); inv=lambda t,m:(t[1]-m)/(t[2]*m-t[0])
    t=least_squares(lambda t:(inv(t,m)-v)[k]*s,t,loss="soft_l1",f_scale=3.,x_scale=np.abs(t)+.01).x; d=f(t,v)-m
    tell and print(name,"rms %.0f cm, %.1f px"%(100*np.sqrt((d[k]**2).mean()),np.sqrt((((inv(t,m)-v)[k]*s)**2).mean())),"  ".join(f"{p[0]}{p[1]:.2f}{100*e:+.0f}" for p,e in zip(P,d))); return lambda x:f(t,(x-c)/s)

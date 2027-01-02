"""The 15T and the 52T along their sides; both are the same from either end, which sets the scale and the perspective at once.
15T: "Škoda 15T na Palmovce" (9201, left side, seen from its rear, which has the face of the front). 52T: "Narodní Třída - Škoda 52T" (door side), "Škoda 52T, Hlubočepy" and "Praha, Smíchov, Dvorecký most, tramvaj Škoda 52T" (left side).
Every picture has its own line m = (p u + q)/(r u + 1); the places are common."""
import numpy as np
from scipy.optimize import least_squares
def solve(pics,guess,extra=lambda P:[],fixed={}):
    """pics = {name: {place: pixel}}; guess = {place: metres}"""
    N=[n for n in guess if n not in fixed]; K=list(pics); S={k:(np.mean(list(pics[k].values())),np.std(list(pics[k].values()))) for k in K}
    f=lambda t,k,u:(t[0]*(u-S[k][0])/S[k][1]+t[1])/(t[2]*(u-S[k][0])/S[k][1]+1); inv=lambda t,k,m:S[k][0]+S[k][1]*(t[1]-m)/(t[2]*m-t[0])
    def un(v): return {k:v[3*i:3*i+3] for i,k in enumerate(K)},{**fixed,**dict(zip(N,v[3*len(K):]))}
    def res(v):
        T,P=un(v); return np.r_[[inv(T[k],k,P[n])-u for k in K for n,u in pics[k].items()],[40*e for e in extra(P)]]
    x=[]
    for k in K:
        u=np.array([(q-S[k][0])/S[k][1] for q in pics[k].values()]); m=np.array([guess[n] if n in guess else fixed[n] for n in pics[k]]); x+=list(np.linalg.lstsq(np.c_[u,np.ones_like(u),-u*m],m,rcond=None)[0])
    s=least_squares(res,x+[guess[n] for n in N],x_scale="jac",loss="soft_l1",f_scale=3.); T,P=un(s.x); r=res(s.x); print("rms %.1f px"%np.sqrt((r**2).mean()),{n:round(float(v),2) for n,v in P.items()}); return lambda k,u:round(float(f(T[k],k,u)),2)
def main():
    B=31.4; G=dict(k=1.1,c1b=4.5,c2a=9.4,j1a=10.55,j1b=11.35,c2b=12.5,c3a=18.9,j2a=20.05,j2b=20.85,c3b=22.,c4a=26.9,e=30.3)
    h=solve({"rear":dict(k=1362,c1b=1092,c2a=638,j1a=590,j1b=550,c2b=515,c3a=288,j2a=263,j2b=246,c3b=224,c4a=103)},G,lambda P:[P["c1b"]+P["c4a"]-B,P["j1a"]+P["j2b"]-B,P["j1b"]+P["j2a"]-B,P["c2a"]+P["c3b"]-B,P["c2b"]+P["c3a"]-B,(P["j1b"]-P["j1a"])-(P["j2b"]-P["j2a"]),P["k"]-1.0])
    print("15T rear window",h("rear",1318),h("rear",1200),"pillar",h("rear",1150)," first window ends",h("rear",1040),h("rear",905),h("rear",760))
    B=31.99; G=dict(k=2.5,c1a=1.6,c1b=4.2,red=5.1,j1=10.15,j2=14.05,j3=17.94,j4=21.84,d1a=5.0,d1b=6.5,d2a=8.,d2b=9.5)
    # the nose ties it: in the camera solution of skoda52.py the cover of the first bogie lies at .131 and .3635 of the way from the nose to the first joint, whatever the scale
    h=solve({"door":dict(c1a=1018,c1b=772,d1a=705,d1b=605,d2a=518,d2b=448,j1=420,j2=262,j3=157,j4=80),"c":dict(k=815,c1b=936,red=990,j1=1307,j2=1486,j3=1604,j4=1696),"b":dict(c1a=1003,c1b=1135,red=1160,j1=1302,j2=1367,j3=1409,j4=1439)},G,lambda P:[P["j1"]+P["j4"]-B,P["j2"]+P["j3"]-B,(P["d1b"]-P["d1a"])-(P["d2b"]-P["d2a"]),P["c1a"]-.131*P["j1"],P["c1b"]-.3635*P["j1"]])
    print("52T door 3",h("door",232),h("door",190)," end of side",h("c",1812)," cab door",h("door",975),h("door",890)," red on the roof ends",h("c",1290))
if __name__=="__main__": main()

"""symcam.py: a camera from one photograph of a two-ended vehicle: fixed points (x, y, z known) and pairs of points that mirror each other about the
middle (place and height unknown). x = metres from the near end, y = metres from the axis towards the camera, z = up. After solve(): C.where(px, py, y) gives (x, z) on the plane y."""
import numpy as np
from scipy.optimize import least_squares
class Cam:
    def __init__(s,size,f=None,left=False): s.cx,s.cy=size[0]/2,size[1]/2; s.f0=f; s.m=-1 if left else 1                 # left: the near end stands at the left of the picture
    def rot(s,q):
        yaw,pit,rol=q[3:6]; f=np.array([np.cos(yaw)*np.cos(pit),np.sin(yaw)*np.cos(pit),np.sin(pit)]); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); return f,r*np.cos(rol)+u*np.sin(rol),u*np.cos(rol)-r*np.sin(rol)
    def px(s,P,q=None):
        q=s.q if q is None else q; f,r,u=s.rot(q); d=np.asarray(P,float)-q[:3]; D=d@f; F=q[6]*1000; return np.array([s.cx+s.m*F*(d@r)/D,s.cy-F*(d@u)/D])
    def solve(s,L,fixed,pairs,y=1.47,tries=((-1,),(1,)),flo=(.8,12)):
        """fixed = [((px,py),(x,y,z),weight)] (None = not read), pairs = [((px,py),(px,py)[, y])]: the near one, the far one"""
        n=len(pairs)
        def res(v):
            q=v[:7]; o=[]
            for (a,b),P,w in fixed:
                t=s.px(P,q); o+=[(t[0]-a)*w if a is not None else 0,(t[1]-b)*w if b is not None else 0]
            for k,pr in enumerate(pairs):
                a,b=pr[:2]; Y=pr[2] if len(pr)>2 else y; m,z=v[7+2*k:9+2*k]; o+=list(s.px((m,Y,z),q)-a)+list(s.px((L-m,Y,z),q)-b)
            if s.f0: o.append((q[6]*1000/s.f0-1)*400)
            o.append(q[5]*200); return np.clip(np.nan_to_num(np.array(o),nan=1e4),-1e4,1e4)
        best=None
        for d in (8,15,30):
            for e in (-6,0,4):
                for yaw in (.5,1.1,2.0,2.6):
                    sgn=-1; x0=[e,y+d,2.5,-yaw,-.02,0,(s.f0 or 2500)/1000]+[3.0,2.0]*n
                    try: S=least_squares(res,x0,x_scale=[2,2,1,.1,.05,.02,.5]+[1,.5]*n,loss="soft_l1",max_nfev=400,bounds=([-90,y+.5,-3,-6.3,-.6,-.3,flo[0]]+[-1,-1]*n,[90,200,20,3.2,.6,.3,flo[1]]+[L,7]*n))
                    except Exception: continue
                    if best is None or S.cost<best.cost: best=S
        s.q=best.x[:7]; s.pairs=[(round(float(a),2),round(float(b),2)) for a,b in best.x[7:].reshape(-1,2)]; r=res(best.x); print("cost",round(best.cost,1),"worst",np.round(np.abs(r[:-1]).max(),1),"camera",np.round(s.q,2)); print("  pairs (x from the near end, z):",s.pairs); return s
    def where(s,px,py,y=1.47):
        f,r,u=s.rot(s.q); F=s.q[6]*1000; d=f+s.m*r*(px-s.cx)/F+u*(s.cy-py)/F; t=(y-s.q[1])/d[1]; P=s.q[:3]+d*t; return round(float(P[0]),2),round(float(P[2]),2)
    def whereN(s,px,py,x):
        """on the plane x = const (a face): (y, z)"""
        f,r,u=s.rot(s.q); F=s.q[6]*1000; d=f+s.m*r*(px-s.cx)/F+u*(s.cy-py)/F; t=(x-s.q[0])/d[0]; P=s.q[:3]+d*t; return round(float(P[1]),2),round(float(P[2]),2)
def flat(C,px,py,z):
    """the point of a picture at the height z: (x, y)"""
    f,r,u=C.rot(C.q); F=C.q[6]*1000; d=f+C.m*r*(px-C.cx)/F+u*(C.cy-py)/F; t=(z-C.q[2])/d[2]; P=C.q[:3]+d*t; return round(float(P[0]),2),round(float(P[1]),2)
def solve_named(C,pts,guess,quiet=False,w=None,flo=(.6,14)):
    """pts = [((px, py), (x, y, z)[, weight])]; a coordinate may be a name (or "-name"), solved along with the camera; guess = {name: first value}; px or py may be None"""
    names=sorted({str(v).lstrip("-") for p in pts for v in p[1] if isinstance(v,str)}); 
    def val(v,V): return (-V[v[1:]] if v.startswith("-") else V[v]) if isinstance(v,str) else v
    def res(u):
        V=dict(zip(names,u[7:])); o=[]
        for p in pts:
            t=C.px([val(v,V) for v in p[1]],u[:7]); k=p[2] if len(p)>2 else 1; o+=[(t[i]-p[0][i])*k if p[0][i] is not None else 0 for i in (0,1)]
        return np.clip(np.nan_to_num(np.array(o+[u[5]*200]+([(u[6]*1000/C.f0-1)*600] if C.f0 else [])),nan=1e4),-1e4,1e4)
    best=None; n=len(names)
    for cx in (-4,2,7):
        for cy in (6,14,28):
            for yaw in (-.7,-1.2,-1.57,-1.95,-2.4):
                x0=[cx,cy,1.9,yaw,-.02,0,2.0+cy*.06]+[guess[k] for k in names]
                S=least_squares(res,x0,x_scale=[2,2,1,.1,.05,.02,.5]+[.5]*n,loss="soft_l1",max_nfev=250,bounds=([-90,1.7,-3,-3.3,-.6,-.3,flo[0]]+[-20]*n,[90,120,20,.3,.6,.3,flo[1]]+[40]*n))
                if best is None or S.cost<best.cost: best=S
    best=least_squares(res,best.x,x_scale=[2,2,1,.1,.05,.02,.5]+[.5]*n,loss="soft_l1",max_nfev=4000); C.q=best.x[:7]; V={k:round(float(v),2) for k,v in zip(names,best.x[7:])}
    if not quiet: r=res(best.x); print("cost",round(best.cost,1),"camera",np.round(C.q,2),"worst",np.round(np.abs(r).max(),1)); print("  ",V)
    return V

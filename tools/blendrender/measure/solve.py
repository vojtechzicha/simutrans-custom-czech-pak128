"""Measures a vehicle on several photographs at once. Points are read off the pictures on a pixel grid (grid.py); every photograph gets a camera, and all share the places they show:
  obs = [(photo, x, y, m, side, z)]   m = metres from the front, side = -1 right (doors), +1 left, or a number of metres to the left; z = height. m and z are numbers where known, names where not,
  side may be a name too (metres to the left, for points of the face and the tail seen on two pictures),
  tie = [(name, value)] fixes a place, [(name, name, sign)] asks for a + sign b = 0 (mirror images: +1 for the sides, -1 for m and z),
  m = None: a point of a horizontal edge at height z (only its y counts), z = None: a point of a vertical edge at m (only its x counts).
solve(obs, guess, photos={n: (width, height, start, focal length in pixels)}) -> focal lengths, cameras, names with metres, residuals in pixels. proj() lays model points over the photograph again."""
import numpy as np
from scipy.optimize import least_squares
def rot(a):
    (cy,cp,cr),(sy,sp,sr)=np.cos(a),np.sin(a); return np.array([[cr,0,sr],[0,1,0],[-sr,0,cr]])@np.array([[1,0,0],[0,cp,sp],[0,-sp,cp]])@np.array([[cy,sy,0],[-sy,cy,0],[0,0,1]])
def proj(cam,f,C,P):
    """x right, y down in pixels; the vehicle stands along m (from the front), y to its RIGHT as one looks at its left side (see body()), z up"""
    P=np.atleast_2d(np.asarray(P,float)); q=(P-cam[:3])@rot(cam[3:6]).T; return np.c_[C[0]+f*q[:,0]/q[:,1],C[1]-f*q[:,2]/q[:,1]]
def look(x,y,z,tx,ty,tz):
    d=np.array([tx-x,ty-y,tz-z],float); return [x,y,z,-np.arctan2(d[0],d[1]),np.arctan2(d[2],np.hypot(d[0],d[1])),0.]
def solve(obs,guess,photos,HW=1.275,fdev=.05,tie=(),verbose=0):
    """fdev = how far the focal lengths may stray, one number or {photo: number}; side +1 = the left side of the vehicle (without doors) lies at y = -HW, the right one at y = +HW: with m growing to the rear this is a right-handed frame, z up"""
    K=sorted(photos); nc=len(K); fd=np.array([fdev.get(k,.3) if isinstance(fdev,dict) else fdev for k in K],float); N=sorted({v for o in obs for v in (o[3],o[4],o[5]) if isinstance(v,str)}); ix={n:i for i,n in enumerate(N)}; base=7*nc; f0=np.array([photos[k][3] for k in K],float)
    ph=np.array([K.index(o[0]) for o in obs]); X=np.array([np.nan if o[1] is None else o[1] for o in obs],float); Y=np.array([np.nan if o[2] is None else o[2] for o in obs],float); S0=np.array([0. if isinstance(o[4],str) else -HW*o[4] if o[4] in(-1,1) else -o[4] for o in obs],float); si=np.array([ix[o[4]] if isinstance(o[4],str) else -1 for o in obs])
    mi=np.array([ix[o[3]] if isinstance(o[3],str) else -1 for o in obs]); zi=np.array([ix[o[5]] if isinstance(o[5],str) else -1 for o in obs]); m0=np.array([o[3] if isinstance(o[3],(int,float)) else 0. for o in obs]); z0=np.array([o[5] if isinstance(o[5],(int,float)) else 0. for o in obs])
    mf=np.array([o[3] is None for o in obs]); zf=np.array([o[5] is None for o in obs]); CX=np.array([photos[k][0]/2 for k in K]); CY=np.array([photos[k][1]/2 for k in K])
    G0=lambda n:{"m":guess.get("end"+n[0],.3),"y":0.,"z":1.}.get(n.split(".")[-1],6.)      # points of the face F…, of the tail T…
    def res(v):
        n=np.r_[v[base:],0.]; m=np.where(mi>=0,n[mi],m0); z=np.where(zi>=0,n[zi],z0); S=np.where(si>=0,-n[si],S0); r=np.zeros((len(obs),2))
        for k in range(nc):
            i=np.nonzero(ph==k)[0]; c=v[nc+6*k:nc+6+6*k]; R=rot(c[3:6]); F=v[k]*f0[k]; P=np.c_[m[i],S[i],z[i]]-c[:3]; ux,uy=(X[i]-CX[k])/F,-(Y[i]-CY[k])/F
            a=mf[i]; w=R[0]-ux[:,None]*R[1]; P[a,0]=-(w[a,1]*P[a,1]+w[a,2]*P[a,2])/w[a,0]; b=zf[i]; w=R[2]-uy[:,None]*R[1]; P[b,2]=-(w[b,0]*P[b,0]+w[b,1]*P[b,1])/w[b,2]
            q=P@R.T; r[i,0]=CX[k]+F*q[:,0]/q[:,1]-X[i]; r[i,1]=CY[k]-F*q[:,2]/q[:,1]-Y[i]; r[i[a],0]=0; r[i[b],1]=0
        r=np.nan_to_num(r,nan=0.); return np.r_[r.ravel(),(v[:nc]-1)/fd*3,[(n[ix[q[0]]]-q[1])*200 if len(q)==2 else (n[ix[q[0]]]+q[2]*n[ix[q[1]]])*100 for q in tie]]
    v=np.r_[np.ones(nc),np.concatenate([look(*photos[k][2]) for k in K]),[guess[n] if n in guess else G0(n) for n in N]]
    for k in range(nc):                                                   # every camera by itself on the guessed places, then everything together
        q=v.copy(); J=np.arange(nc+6*k,nc+6+6*k); sure=np.array([all(not isinstance(t,str) or t in guess for t in o[3:6]) for o in obs]); M=np.repeat((ph==k)&sure,2)
        def one(c): q[J]=c; return res(q)[:2*len(obs)][M]
        b=v[J]; lo=np.r_[b[0]-7,(1.6 if b[1]>0 else -25),.4,b[3]-.9,-.5,-.25]; hi=np.r_[b[0]+7,(25 if b[1]>0 else -1.6),4.5,b[3]+.9,.5,.25]
        if abs(b[1])<1.6: lo[1],hi[1]=-4,4                              # a picture of the face or the tail
        best=min((least_squares(one,np.clip(b+np.r_[d,0,0,0],lo+1e-3,hi-1e-3),bounds=(lo,hi),x_scale=(1,1,.3,.1,.1,.1),loss="soft_l1",f_scale=15.,max_nfev=200) for d in ((0,0,0),(2,2*np.sign(b[1]),0),(-2,0,0),(0,-2*np.sign(b[1]),0))),key=lambda t:t.cost); v[J]=best.x
        verbose and print("camera",K[k],"alone: rms %.1f px"%np.sqrt((one(best.x)**2).mean()*2),best.x.round(2))
    s=least_squares(res,v,x_scale="jac",loss="soft_l1",f_scale=10.,max_nfev=300); s=least_squares(res,s.x,x_scale="jac",loss="soft_l1",f_scale=2.,max_nfev=300); v=s.x
    J=s.jac; cov=np.linalg.pinv(J.T@J); sd=np.sqrt(np.diag(cov))*max(1,np.sqrt(2*s.cost/max(1,len(s.fun)-len(v)))); return {k:v[i]*f0[i] for i,k in enumerate(K)},{k:v[nc+6*i:nc+6+6*i] for i,k in enumerate(K)},{n:v[base+i] for n,i in ix.items()},res(v)[:2*len(obs)].reshape(-1,2),{n:sd[base+i] for n,i in ix.items()}
def onplane(cam,f,C,x,y,side=None,m=None,HW=1.275):
    """where the ray through a pixel meets the side of the vehicle (side = +1 left, -1 right or metres to the left) -> (m, z), or the plane across it at m metres from the front -> (metres to the left, z)"""
    R=rot(cam[3:6]); q=R.T@np.array([(x-C[0])/f,1,-(y-C[1])/f])
    if m is None: Y=-HW*side if side in(-1,1) else -side; t=(Y-cam[1])/q[1]; return round(float(cam[0]+t*q[0]),2),round(float(cam[2]+t*q[2]),2)
    t=(m-cam[0])/q[0]; return round(float(-(cam[1]+t*q[1])),2),round(float(cam[2]+t*q[2]),2)
def mirror(*pairs):
    """left and right of the vehicle are mirror images"""
    return [t for a,b in pairs for t in ((a+".y",b+".y",1),(a+".m",b+".m",-1),(a+".z",b+".z",-1))]
def report(obs,F,d,r,sd,show=None):
    e=np.hypot(*r.T); print("f",{k:round(float(v)) for k,v in F.items()},"rms %.2f px over %d readings; worst:"%(np.sqrt((r**2).sum(1).mean()),len(obs)),[(obs[i][0],obs[i][3],obs[i][5],[round(float(t),1) for t in r[i]]) for i in np.argsort(-e)[:6]]); print("  ".join(f"{k} {v:.3f}±{sd[k]:.3f}" for k,v in sorted(d.items()) if show is None or show(k)))

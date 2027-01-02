"""What the trams share, on top of loco.py. A tram is described once, from its front to its rear, in m = metres from the front; the joints cut it into
the sections of the sheet, each drawn at its true place. The doors are on the right side, y < 0.

A spec is a dict: cuts = (0, joints .., length); sec = the cross section; front(z), rear(z) -> (m of the tip, depth of the rounding, exponent, bow), the
rear measured from the rear end (None = like the front); paint(p, m, k) colours the points of section k; bogies = [(m, wheelbase, wheel)];
roof(at) builds what stands on the roof of the section it is called for; cut(m, y, z) = where there is no skin; bellow = (half width, bottom, top); gap = the half length of the bellows at a joint; taper(m) = the width there as a part of the full one, for bodies that narrow towards their ends."""
from loco import *
TWIRE=5.40                                                                 # where the head of a raised pantograph touches the tram wire of pak128.cs (checked in the game)
AMB=(250,178,54); DK=(24,26,30); RUBB=(30,32,35)
def tbogie(X,wb=1.9,d=.70,frame=(58,56,53),y=1.0,half=0):
    """a small tram bogie, half hidden behind the skirt; half = 1 / -1: only its front / rear half, for a bogie under a joint"""
    lo,hi=X-wb/2-.25 if half<=0 else X+.01,X+wb/2+.25 if half>=0 else X-.01; c=(lo+hi)/2; l=hi-lo
    for s in (-1,1):
        for w in [w for w in (X-wb/2,X+wb/2) if lo<w<hi]: prim("cyl",(w,s*.76,d/2),(d,d,.12),(112,106,99),.45,axis="y"); prim("cyl",(w,s*.83,d/2),(d*.68,d*.68,.05),(74,70,66),.6,axis="y"); prim("box",(w,s*y,d/2),(.34,.16,.26),frame,.7,bev=.04)
        prim("box",(c,s*y,d/2+.10),(l,.12,.16),frame,.75,bev=.03); prim("box",(c,s*(y-.02),.14),(l*.42,.10,.09),(52,50,48),.8); [prim("cyl",(X+q,s*y,d/2+.20),(.20,.20,.22),(84,80,74),.6) for q in (-.28,.28) if lo<X+q<hi]
    box(lo,hi,-.72,.72,.20,.72,(26,25,24),.9)
def coupler(x,e,z=.55,l=.5,col=(66,64,62)): box(min(x,x-e*l),max(x,x-e*l),-.10,.10,z-.07,z+.07,col,.6); box(min(x,x-e*.16),max(x,x-e*.16),-.17,.17,z-.14,z+.14,(84,82,78),.5,.03)
def leafdoor(p,q,m,a,b,z0,z1,col,n=4,glass=(1.05,None),joint=(30,32,36),frame=None,lit=True,pad=.045):
    """a folding or swinging door of n leaves, each with its pane"""
    d=q&(m>a)&(m<b)&(p.z>z0)&(p.z<z1); p.put(d,col,.4); w=(b-a)/n; t=glass[1] or z1-.14
    for i in range(n): p.win(q,m,a+i*w+pad,a+(i+1)*w-pad,z0+glass[0],t,.05,frame=.03 if frame else 0,fcol=frame or joint,lit=lit)
    for i in range(1,n): p.put(d&(np.abs(m-a-i*w)<(.022 if i*2!=n else .035)),joint)
    p.put(q&(m>a-.03)&(m<b+.03)&(p.z>z0)&(p.z<z1+.04)&~((m>a+.012)&(m<b-.012)&(p.z<z1)),joint)
def plugdoor(p,q,m,a,b,z0,z1,col=None,joint=(20,22,25),top=None,n=2,bot=.16,rim=.07,lit=True):
    """a modern glass door: dark leaves almost all glass"""
    d=q&(m>a)&(m<b)&(p.z>z0)&(p.z<z1); p.put(d,col or joint,.3); w=(b-a)/n
    for i in range(n): p.win(q,m,a+i*w+rim,a+(i+1)*w-rim,z0+bot,(top or z1)-.08,.06,frame=0,lit=lit)
    p.put(d&(np.abs(m-(a+b)/2)<.02),joint) if n==2 else None; p.seam(q&(m>a-.025)&(m<b+.025)&(p.z>z0)&(p.z<z1+.025)&~((m>a+.01)&(m<b-.01)&(p.z<z1-.01)),.45)
def tcorner(p,a,e,d,z0,y0=.66,y1=1.15,h=.11,near=1.2):
    """a lamp seen round the corner from the side (see loco.corner), for a car in sections: d = the distance from the end e, a = 1 a white lamp, -1 a red one"""
    p.k[(p.nx*e>.03)&(p.ay>y0)&(p.ay<y1)&(np.abs(p.z-z0)<h)&(d<near)]=np.array((0,0,1) if a>0 else (1,0,1))*.45
def led(p,q,u,z,u0,u1,z0,z1,bg=(16,17,19),col=AMB,seed=4):
    """a dot display with its route"""
    p.put(q&(u>u0)&(u<u1)&(z>z0)&(z<z1),bg,.3); p.put(q&(u>u0+.05)&(u<u1-.05)&(z>z0+.05)&(z<z1-.05)&(noise(u,z,.055,seed)>.46),col,.3)
def ostrava(p,mm,m,z0,z1,col=(226,232,234),q=None):
    """the three exclamation marks of the city of Ostrava over a door (outlined on the trams; drawn full, as wide as a pixel of the small picture, or they would vanish)"""
    z=p.z; q=p.side(-1) if q is None else q; h=z1-z0
    for i in (-1,0,1): x=mm-m-i*.55+(z-z0)*.05; p.put(q&(np.abs(x)<.125)&(z>z0+.42*h)&(z<z1),col); p.put(q&(np.abs(x)<.125)&(z>z0)&(z<z0+.28*h),col)
def roofbox(at,m0,m1,hw,z0,z1,col,cx=.12,cy=.14,lid=None): trap(min(at(m0),at(m1)),max(at(m0),at(m1)),hw,z0,z1,col,cx,cy,lid)
def section(T,k):
    c=T["cuts"]; n=len(c)-1; a,b=c[k],c[k+1]; at=lambda m:b-m; g=T.get("gap",.20); F=T["front"]; R_=T.get("rear") or F; L=c[-1]
    def make():
        fr=(lambda z:(at(0)-F(z)[0],*F(z)[1:])) if k==0 else (lambda z:(at(a)-g,.05,6,0)); re=(lambda z:R_(z)) if k==n-1 else (lambda z:(g,.05,6,0)); cu=T.get("cut")
        hull(T["sec"],fr,re,lambda p:T["paint"](p,b-p.x,k),cu and (lambda x,y,z:cu(b-x,y,z)),dx=.03,m=90,taper=T.get("taper") and (lambda x:T["taper"](b-x)))
        hw,z0,z1=T.get("bellow",(1.06,.42,3.0)); col=T.get("bellowcol",(38,40,43))
        for on,e,x in ((k>0,1,at(a)),(k<n-1,-1,0)):
            if on: [box(min(x-e*.055*j,x-e*.055*(j+1)),max(x-e*.055*j,x-e*.055*(j+1)),-hw-.03*(j%2),hw+.03*(j%2),z0,z1+.03*(j%2),(34,36,39) if j==0 else col if j%2 else tuple(int(v*1.25) for v in col),.95) for j in range(max(5,int(round(g/.055))+1))]
        for m,wb,d in T.get("bogies",()):
            if min(abs(m-a),abs(m-b))<.10 and 0<m<L: tbogie(at(m),wb,d,half=-1 if abs(m-a)<.10 else 1)           # under a joint: each section has its own half
            elif a<=m<b: tbogie(at(m),wb,d)
        f0=T.get("floor",(.34,.50,1.10)); e0=T.get("free",1.7); box(at(b)+(.5 if k<n-1 else e0),at(a)-(.5 if k>0 else e0),-f0[2],f0[2],f0[0],f0[1],(30,31,33),.9)
        T.get("roof") and T["roof"](k,at,lambda m:a<=m<b); T.get("below") and T["below"](k,at,lambda m:a<=m<b)
    return make,b-a
def rows(T,ks=None): return [(*section(T,k),False) for k in (ks if ks is not None else range(len(T["cuts"])-1))]
def go(R_,cam=None,dist=6.2):
    """the run; R_ = the rows of the sheet; the check views look at the row ROWS"""
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0; L=R_[i][1]
    run(R_[i:] if i else R_,check=dict(side=(L/2,2.3,max(L,9)+2.4),photos=cam or [("front",(L+dist,-5.6,1.8),(L-3.0,-.1,1.8),40),("left",(L+dist,5.6,1.8),(L-3.0,.1,1.8),40),("face",(L+13,0,1.9),(L-1,0,1.9),110),("rear",(-dist,-5.6,1.8),(3.0,-.1,1.8),40),("roof",(L+11,10,14),(L/2+.6,0,2),55)]))

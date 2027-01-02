"""What the buses and trolleybuses share, on top of tram.py. Like a tram a bus is described once, in m = metres from its front; the joint cuts it into the rows
of the sheet. The doors are on the right side, y < 0; z is measured from the road.

A spec is a dict: cuts = (0, joint, length); sec = the cross section; front(z), rear(z) as in tram.py; lift(m, y, z) = how much higher the roof is there;
paint(p, m, k); axles = [(m, "s" single / "t" twin tyres)]; rim = the colour of the wheels; roof(k, at, on) and below(k, at, on) build the parts;
mirrors(at) the mirrors; poles = (m of their foot, its height) of a trolleybus."""
from tram import *
import stage
WD=.96; HW=1.275                                                           # a 275/70 R22.5 tyre; half the width of a city bus
if not MASK: bpy.data.objects["Plane"].location.z=-.01                     # the road; a train's ground lies under its rails
def wheel(X,kind="s",rim=(164,168,171),d=WD,y=1.20,hub=(92,96,99)):
    """a pair of wheels: dished rims in front (single tyres), deep ones at the rear (twins)"""
    for s in (-1,1):
        prim("cyl",(X,s*(y-.14),d/2),(d,d,.28),(30,30,31),.9,axis="y"); r=d*.62; out=s*(y+(.012 if kind=="s" else -.010))
        prim("cyl",(X,out,d/2),(r,r,.03),rim if kind=="s" else tuple(int(c*.72) for c in rim),.45,axis="y"); prim("cyl",(X,s*(y+(.035 if kind=="s" else .01)),d/2),(r*.46,r*.46,.05),hub,.5,axis="y")
        for q in range(8): a=q*np.pi/4; prim("cyl",(X+np.cos(a)*r*.37,out+s*.012,d/2+np.sin(a)*r*.37),(r*.13,r*.13,.03),(44,46,48),.7,axis="y")
def arches(ax,r=.60,zc=WD/2,inner=.70):
    """the wheel arches as holes in the skin"""
    def f(m,y,z):
        o=np.zeros(np.shape(m),bool)
        for a,_ in ax: o|=(np.hypot(m-a,z-zc)<r)&(np.abs(y)>inner)
        return o
    return f
def section(T,k):
    c=T["cuts"]; n=len(c)-1; a,b=c[k],c[k+1]; at=lambda m:b-m; g=T.get("gap",.20); F=T["front"]; R_=T["rear"]; L=c[-1]; ax=T["axles"]; wd=T.get("wd",WD); ar=arches(ax,T.get("arch",.60)*wd/WD,wd/2); cu=T.get("cut"); on=lambda m:a<=m<b
    def make():
        fr=(lambda z:(at(0)-F(z)[0],*F(z)[1:])) if k==0 else (lambda z:(at(a)-g,.05,6,0)); re=(lambda z:R_(z)) if k==n-1 else (lambda z:(g,.05,6,0)); li=T.get("lift")
        hull(T["sec"],fr,re,lambda p:T["paint"](p,b-p.x,k),lambda x,y,z:ar(b-x,y,z)|(cu(b-x,y,z) if cu else False),dx=.025,m=100,lift=li and (lambda x,y,z:li(b-x,y,z)))
        hw,z0,z1=T.get("bellow",(1.12,.42,2.72)); col=T.get("bellowcol",(52,54,57))
        for o,e,x in ((k>0,1,at(a)),(k<n-1,-1,0)):
            if o: [box(min(x-e*.055*j,x-e*.055*(j+1)),max(x-e*.055*j,x-e*.055*(j+1)),-hw-.03*(j%2),hw+.03*(j%2),z0,z1+.03*(j%2),(34,36,39) if j==0 else col if j%2 else tuple(int(v*1.25) for v in col),.95) for j in range(5)]
        for m,kind in ax:
            if on(m): wheel(at(m),kind,T.get("rim",(164,168,171)),d=wd); [box(at(m)-.60*min(1,wd/WD),at(m)+.60*min(1,wd/WD),min(s*.66,s*1.10),max(s*.66,s*1.10),wd/2,1.02*(wd/WD)**.5,(18,18,19),.95) for s in (-1,1)]
        x0=at(b)+(.35 if k==n-1 else .10); x1=at(a)-(.75 if k==0 else .10); e=sorted([at(m) for m,_ in ax if on(m)]); z=[x0]+[q for m in e for q in (m-.62,m+.62)]+[x1]
        for p0,p1 in zip(z[::2],z[1::2]): p1>p0 and box(p0,p1,-1.20,1.20,.30,.44,(28,29,30),.9)
        box(x0,x1,-.62,.62,.30,.50,(28,29,30),.9)
        for key in ("roof","below"): T.get(key) and T[key](k,at,on)
        if k==0 and T.get("mirrors"): T["mirrors"](at)
        q=T.get("narrow",1)
        if q!=1:                                                             # a midibus or a van: everything closer to the middle
            import bpy; from mathutils import Matrix; bpy.context.view_layer.update()
            for o in bpy.context.scene.objects:
                if o.type=="MESH": o.matrix_world=Matrix.Scale(q,4,(0,1,0))@o.matrix_world
    return make,b-a
def rows(T,ks=None): return [(*section(T,k),False) for k in (ks if ks is not None else range(len(T["cuts"])-1))]
def ears(col=(26,27,29),out=1.42,fwd=.10,z=(1.74,2.42),arm=(.50,1.16,2.60),size=(.22,.27)):
    """the mirrors on arms before the windscreen"""
    def f(at):
        for s in (-1,1): box(at(-fwd)-size[0]/2,at(-fwd)+size[0]/2,s*out-size[1]/2,s*out+size[1]/2,*z,col,.45,.05); rod((at(arm[0]),s*arm[1],arm[2]),(at(-fwd),s*(out-.03),z[1]-.03),.17,col)
    return f
def rings(ax,m,z,wd=WD): return np.minimum.reduce([np.hypot(m-a,z-wd/2) for a,_ in ax])      # the distance from the nearest wheel
def bands(p,q,z,L):
    """horizontal bands from the bottom: [(upper edge, colour)]"""
    lo=-1
    for top,col in L: p.put(q&(z>=lo)&(z<top),col); lo=top
def dots(p,q,u,z,u0,u1,z0,z1,col,bg=(14,15,17),seed=4):
    """a route display, letters as blots of light"""
    p.put(q&(u>u0)&(u<u1)&(z>z0)&(z<z1),bg,.3); p.put(q&(u>u0+.06)&(u<u1-.06)&(z>z0+.05)&(z<z1-.05)&(noise(u,z*.6,.075,seed)>.40),col,.4)
AMBER=(250,172,44); GREEN_LED=(112,232,96); WHITE_LED=(226,230,232)

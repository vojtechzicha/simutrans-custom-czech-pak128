"""The body of a railcar or a coach, for the models that are not as special as the 844 and 847.

A body is a stack of horizontal slices: `section()` gives the half width at every height, front(z) and rear(z) give how far the
end reaches there and how it is rounded in plan. So raked and rounded cabs, flat ends and domed roofs are all one function.
`Paint` holds the points of the body while a model colours them: p.put(where, colour), windows, doors, lamps.

x along the car (front +x), y to its left, z up from the rail, metres. Seen from outside the front is at the left on the car's
left side (+y) and at the right on the other, so a design that reads the same on both sides uses p.seen instead of x."""
import numpy as np
from kit import *
from stage import *
import stage

def section(wall,top,p=2.5,step=.025):
    """wall = [(z, half width)] from the sill to where the roof begins to curve, top = height of its middle, p = 2 round .. 4 boxy"""
    z=np.array([a for a,_ in wall],float); w=np.array([b for _,b in wall],float); zz=np.linspace(z[0],z[-1],400); ww=pchip(z,w,zz) if len(z)>2 else np.interp(zz,z,w)
    a=np.linspace(0,np.pi/2,900); W=np.r_[ww,ww[-1]*np.cos(a[1:])**(2/p)]; Z=np.r_[zz,z[-1]+(top-z[-1])*np.sin(a[1:])**(2/p)]; W[-1]=0
    s=np.r_[0,np.cumsum(np.hypot(np.diff(W),np.diff(Z)))]; t=np.linspace(0,s[-1],int(s[-1]/step)+1); return np.interp(t,s,W),np.interp(t,s,Z)

def polysec(pts,step=.025):
    """a cross section with edges: pts = [(half width, z)] from the sill to the middle of the roof"""
    w,z=np.array(pts,float).T; s=np.r_[0,np.cumsum(np.hypot(np.diff(w),np.diff(z)))]; t=np.unique(np.r_[np.linspace(0,s[-1],int(s[-1]/step)+1),s]); return np.interp(t,s,w),np.interp(t,s,z)

def _end(w,D,n,B,m):
    """the plan of an end from its middle to the side: x back from the tip, y, equal steps"""
    D=min(D,w+.02); a=np.linspace(0,np.pi/2,500); y=np.sin(a)**(2/n); x=D*(1-np.cos(a)**(2/n))+B*y*y*min(1,w/.6); y=y*w
    s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; t=np.linspace(0,max(s[-1],1e-6),m); return np.interp(t,s,x),np.interp(t,s,y)

class Paint:
    """the points while they are coloured: x y z, nx ny = the plan direction they face, c = linear colour, r = roughness, k = mask"""
    def __init__(s,x,y,z,nx,ny):
        s.x,s.y,s.z,s.nx,s.ny=x,y,z,nx,ny; s.ay=np.abs(y); s.sg=np.where(y>=0,1,-1); s.seen=-s.sg*x
        s.c=np.zeros(x.shape+(3,)); s.k=np.zeros(x.shape+(3,)); s.r=np.full(x.shape,.38); s.flank=np.abs(ny)>.55; s.fr=nx>.30; s.re=nx<-.30
    def put(s,m,col,ro=None):
        s.c[m]=lin(col); s.k[m]=0
        if ro is not None: s.r[m]=ro
    def thin(s,m,col): s.put(m,col); s.k[m]=(0,1,0)                      # a line that keeps its full colour (sheet.py: thin)
    def glass(s,m,lit=True,col=GLASS):
        s.put(m,col,.08)
        if lit: s.k[m]=(1,0,0)
    def side(s,sg=0): return s.flank if not sg else s.flank&(s.sg==sg)
    def rr(s,u,x0,x1,z0,z1,rad=.1): return rr(u,s.z,x0,x1,z0,z1,rad)
    def win(s,m,u,x0,x1,z0,z1,rad=.12,frame=.05,fcol=BLACK,lit=True,vent=0):
        """a window: frame, glass and, `vent` under its top, the bar of the opening part"""
        if frame: s.put(m&s.rr(u,x0-frame,x1+frame,z0-frame,z1+frame,rad+frame),fcol,.4)
        s.glass(m&s.rr(u,x0,x1,z0,z1,rad),lit)
        if vent: b=m&s.rr(u,x0+.05,x1-.05,z1-vent-.02,z1-vent+.02,.01); s.c[b]=lin((74,80,86))
    def word(s,m,u,x0,x1,z0,z1,col,seed=9,size=.09,much=.42): s.put(m&(u>x0)&(u<x1)&(s.z>z0)&(s.z<z1)&(noise(u,s.z,size,seed)>much),col)
    def seam(s,m,by=.5): s.c[m]*=by
    def lamp(s,y,z,rad,ring=0,head=(250,244,214),tail=(226,52,44),both=True):
        """a pair of lamps at +-y: white in front (+x), red behind, one full pixel each in the sheet"""
        d=np.hypot(s.ay-y,s.z-z)
        for end,col,key in ((s.fr,head,(0,0,1)),(s.re,tail,(1,0,1))) if both else ((s.fr,head,(0,0,1)),):
            if ring: s.put(end&(d<rad+ring),(24,25,28),.3)
            s.put(end&(d<rad),col,.1); s.k[end&(d<max(rad,.17))]=key
    def weather(s,roof,light=0,soot=(),dirt=1,ends=None):
        """dust, streaks and mud of the 847; roof = where the roof begins; light = how much greyer a white roof gets between the
        cabs `ends`=(x0, x1); soot = [(x, y, length, width, strength)] round the exhausts"""
        x,y,z=s.x,s.y,s.z; big=noise(x,z+y,1.1,1); fine=noise(x,z+y*1.3,.11,2); streak=noise(x,z*.07,.10,4); rf=np.clip((z-roof)/.3,0,1)
        k=.90+.13*big+.07*(fine-.5); k*=1-.13*dirt*np.clip(streak-.45,0,1)*(1-rf)*(z>.3); k*=1-.30*dirt*np.clip((1.15-z)/.9,0,1)*(.5+.8*fine); s.c*=k[...,None]
        if light:
            t=np.clip((z-roof)/.25,0,1); a=b=1
            if ends: a=np.clip((x-ends[0])/.8,0,1); b=np.clip((ends[1]-x)/.8,0,1)
            s.c*=(1-light*t*a*b*(.75+.5*noise(x,y*.35,.5,31)))[...,None]
        for X,Y,l,w,q in soot: s.c*=(1-q*np.clip((z-roof)/.2,0,1)*np.exp(-((x-X)/l)**2-((y-Y)/w)**2)*(.6+.7*noise(x,y,.22,33)))[...,None]
        du=(rf*(.02+.10*noise(x,y,.45,7)+.07*noise(x,y*.2,.12,8)))[...,None]; s.c=s.c*(1-du)+lin((96,104,112))*du
        mud=(np.clip((.95-z)/.6,0,1)*.28*dirt*(.4+fine))[...,None]; s.c=s.c*(1-mud)+lin((84,74,64))*mud; s.r=np.clip(s.r+.25*rf+.1*fine,.03,1)

def rr(u,v,x0,x1,z0,z1,rad=.1):
    rad=min(rad,(x1-x0)/2,(z1-z0)/2); dx=np.maximum(np.maximum(x0+rad-u,u-x1+rad),0); dz=np.maximum(np.maximum(z0+rad-v,v-z1+rad),0); return dx*dx+dz*dz<=rad*rad
def poly(u,v,pts):
    """inside a polygon"""
    o=np.zeros(u.shape,bool); n=len(pts)
    for i in range(n):
        (a,b),(c,d)=pts[i],pts[(i+1)%n]
        if b==d: continue
        o^=((b>v)!=(d>v))&(u<(c-a)*(v-b)/(d-b)+a)
    return o
def disc(u,v,x,z,rad): return np.hypot(u-x,v-z)<rad
def band(u,v,xs,zs,wd):
    """a stripe of width wd (or a width at each point) along the curve through (xs, zs)"""
    f=pchip(xs,zs,np.clip(u,xs[0],xs[-1])); g=(pchip(xs,zs,np.clip(u+.02,xs[0],xs[-1]))-pchip(xs,zs,np.clip(u-.02,xs[0],xs[-1])))/.04
    w=wd if np.isscalar(wd) else np.interp(u,xs,wd); return (u>xs[0])&(u<xs[-1])&(np.abs(v-f)/np.sqrt(1+g*g)<w/2)

def hull(sec,front,rear,paint,cut=None,dx=.028,m=110,name="body",taper=None,lift=None):
    """front(z), rear(z) -> (x of the tip, depth of the rounding, exponent 2 round .. 6 square, bow); paint(Paint) colours the
    points; cut(x, y, z) -> where there is no skin; taper(x) = a factor on the width; lift(x, y, z) = how much higher a point lies, for
    a roof that rises towards an end"""
    W,Z=sec; X=[];Y=[]; ends=[(front(z),rear(z)) for z in Z]; ns=int(max(f[0]-r[0] for f,r in ends)/dx)+2
    for w,(f,r) in zip(W,ends):
        ax,ay=_end(w,*f[1:],m); bx,by=_end(w,*r[1:],m); ax=f[0]-ax; bx=r[0]+bx; s=np.linspace(ax[-1],bx[-1],ns)[1:-1]
        X.append(np.r_[ax,s,bx[::-1]]); Y.append(np.r_[ay,np.full(ns-2,w),by[::-1]])
    X=np.array(X); Y=np.array(Y); X=np.c_[X,X[:,::-1]]; Y=np.c_[Y,-Y[:,::-1]]; ZZ=np.repeat(Z[:,None],X.shape[1],1)
    h=X.shape[1]//2; tx=np.gradient(X[:,:h],axis=1); ty=np.gradient(Y[:,:h],axis=1); q=np.hypot(tx,ty)+1e-9; nx=ty/q; ny=-tx/q; nx=np.c_[nx,nx[:,::-1]]; ny=np.c_[ny,-ny[:,::-1]]
    if taper: Y=Y*taper(X)
    if lift: ZZ=ZZ+lift(X,Y,ZZ)
    p=Paint(X,Y,ZZ,nx,ny); paint(p); nr,nc=X.shape; i=np.arange(nr*nc).reshape(nr,nc); Q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    if cut: mid=lambda A: A.ravel()[Q].mean(1); Q=Q[~cut(mid(X),mid(Y),mid(ZZ))]
    return mesh(name,np.c_[X.ravel(),Y.ravel(),ZZ.ravel()],Q,(p.k if MASK else p.c).reshape(-1,3),p.r.ravel())

# ---- running gear and the parts under and at the ends
def axle(X,d=.84,box=True):
    """one wheel pair of a two-axle car with its axle boxes, leaf springs and hangers"""
    for s in (-1,1):
        prim("cyl",(X,s*.76,d/2),(d,d,.13),(104,97,90),.5,axis="y"); prim("cyl",(X,s*.84,d/2),(d*.5,d*.5,.08),(70,65,60),.6,axis="y")
        if box:
            prim("box",(X,s*1.02,d/2),(.34,.22,.34),DARK,.7,bev=.04); prim("box",(X,s*1.03,d/2+.27),(1.5,.10,.07),(58,54,50),.7); prim("box",(X,s*1.03,d/2+.20),(.9,.10,.07),(58,54,50),.7)
            for q in (-.72,.72): prim("box",(X+q,s*1.03,d/2+.34),(.08,.1,.24),(50,47,44),.8)
    prim("cyl",(X,0,d/2),(.18,.18,1.5),(60,56,52),.7,axis="y")
def buffers(x,e,z=1.05,y=.875,rect=False,col=(58,56,54),reach=.6):
    """the two buffers of an end, heads at x (outermost), e = +1 front / -1 rear"""
    for s in (-1,1):
        prim("cyl",(x-e*(reach/2+.03),s*y,z),(reach-.06,.20,.20),(70,67,63),.6,axis="x"); prim("box",(x-e*reach*.85,s*y,z),(.10,.34,.34),(64,61,58),.7)
        if rect: prim("box",(x-e*.03,s*y,z),(.06,.62,.34),col,.55,bev=.02)
        else: prim("cyl",(x-e*.03,s*y,z),(.06,.45,.45),col,.5,axis="x")
def plough(x,e,col,lip,wt=1.38,wb=.98,top=.92,bottom=.20,lean=.10,depth=.9,slope=.6,stripes=None,edge=.34):
    """the plough under an end whose face is at x: wt, wb = half widths at the top and the bottom edge"""
    z=np.linspace(bottom,top,60); w=np.interp(z,[bottom,bottom+(top-bottom)*.25,bottom+(top-bottom)*.6,top],[wb,wb+(wt-wb)*.35,wt-.05,wt]); X0=x-e*depth
    tip=lambda z: x-e*lean*float(np.clip((top-z)/(top-bottom),0,1))**2; a=lambda z:(tip(z),.5,2.6,.05); b=lambda z:(X0,.02,6,0)
    def pnt(p):
        p.put(p.z>0,col,.5)
        if stripes: p.put((np.mod(p.y+.5*p.z,.34)<.17)&(p.nx*e>.3),stripes)
        p.put(p.z<edge,lip,.45); p.weather(9)
    hull((w,z),a if e>0 else b,b if e>0 else a,pnt,cut=lambda X,Y,Z:(e*(X-X0)<.1)|(e*(X-X0)<depth*.68-(Z-bottom)*slope),m=60,name="plough")
def hoses(x,e,ys=(.34,.52),z0=.42,z1=.92):
    for s in (-1,1):
        for y in ys: prim("cyl",(x,s*y,(z0+z1)/2),(.06,.06,z1-z0),(22,22,24),.6)
def louvre(p,m,u,step=.16,a=(16,17,20),b=(96,100,104)):
    """slats across u in the opening m"""
    p.put(m,a,.8); p.put(m&(np.mod(u,step)<step*.3),b,.6)
def hook(x,e,z=1.02):
    prim("box",(x-e*.20,0,z),(.30,.09,.16),(74,70,66),.6); prim("box",(x-e*.10,0,z-.20),(.08,.10,.36),(62,59,56),.6)
    for s in (-1,1): prim("cyl",(x-e*.16,s*.42,z-.22),(.07,.07,.42),(22,22,24),.6)
def auto_coupler(x,e,z=1.0,col=(120,120,118)):
    prim("box",(x-e*.38,0,z),(.5,.22,.2),(70,70,70),.5); prim("box",(x-e*.13,0,z),(.24,.40,.38),col,.4,bev=.05)
def box(x0,x1,y0,y1,z0,z1,col,ro=.7,bev=0): return prim("box",((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),col,ro,bev=bev)
def fan(x,y,z,d=.6,col=(30,32,36)): prim("cyl",(x,y,z),(d,d,.05),col,.6); prim("cyl",(x,y,z+.03),(d*.3,d*.3,.03),(92,95,98),.5)
def horn(x,y,z,e=1): prim("cyl",(x,y,z),(.34,.09,.09),(150,150,150),.35,axis="x"); prim("cyl",(x+e*.17,y,z),(.05,.18,.18),(120,120,120),.35,axis="x")
def gangway(x,e,w=1.0,z0=1.0,z1=3.1,col=(34,35,38)):
    """rubber bellows of a coach end"""
    for k in range(4): prim("box",(x+e*(.04+.07*k),0,(z0+z1)/2),(.05,w+.06*(k%2),z1-z0+.05*(k%2)),col if k%2 else (52,53,56),.9)

# ---- the roof of an electric train
def quads(V,Q,col,ro=.55,name="q",shade=None):
    """flat faces from points, one colour (or one per point), with the unevenness of prim()"""
    V=np.array(V,float); g=.85+.3*noise(V[:,0]+V[:,2],V[:,1],.5,21); C=np.broadcast_to(lin(np.array([recolour[0](c) for c in col]) if np.ndim(col)==2 else recolour[0](col)),(len(V),3))*g[:,None]
    return mesh(name,V,np.array(Q),C*(not MASK),np.full(len(V),ro),False)
def rod(a,b,d,col,ro=.45,n=7):
    """a round bar from a to b"""
    a=np.array(a,float); b=np.array(b,float); t=b-a; t/=np.linalg.norm(t); u=np.cross(t,(0,0,1) if abs(t[2])<.9 else (1,0,0)); u/=np.linalg.norm(u); w=np.cross(t,u); an=np.arange(n)*2*np.pi/n
    R=(np.cos(an)[:,None]*u+np.sin(an)[:,None]*w)*d/2; V=np.r_[a+R,b+R]; return quads(V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,ro,"rod")
def trap(x0,x1,w,z0,z1,col,cx=.25,cy=.3,top=None,low=None):
    """a roof box with sloping shoulders: half width w at the foot, cx and cy = how far its top is set in, top = colour of the lid, low = where the slopes begin"""
    zs=z0+.45*(z1-z0) if low is None else low; a=[(x,y) for x,y in ((x0,-w),(x1,-w),(x1,w),(x0,w))]; b=[(x0+cx,-w+cy),(x1-cx,-w+cy),(x1-cx,w-cy),(x0+cx,w-cy)]; S=[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]
    quads([(x,y,z0) for x,y in a]+[(x,y,zs) for x,y in a],S,col); quads([(x,y,zs) for x,y in a]+[(x,y,z1) for x,y in b],S,tuple(min(255,int(c*1.12)) for c in col)); quads([(x,y,z1) for x,y in b],[(0,1,2,3)],top or col,.5)
def insulator(x,y,z0,z1,col=(104,58,44),d=.17): prim("cyl",(x,y,(z0+z1)/2),(d,d,z1-z0),col,.35)
WIRE=6.95                                                           # height of the contact strip of a raised pantograph: it touches the wire of pak128.cs in the game
def pantograph(x,e,z0,top=WIRE,col=(92,96,102),head=(58,60,64),w=.80,reach=1.75,upper=None):
    """a single arm pantograph on the roof z0, its foot at x, the knee towards e (+1 front, -1 rear); top=None = lowered"""
    for X in (-.45,.45):
        for Y in (-.50,.50): insulator(x+X,Y,z0,z0+.24)
        rod((x+X,-.58,z0+.28),(x+X,.58,z0+.28),.10,col)
    for Y in (-.50,.50): rod((x-.5,Y,z0+.28),(x+.5,Y,z0+.28),.10,col)
    f=(x-e*.25,z0+.34); up=top is not None; k=(f[0]+e*reach*(1 if up else 1.02),z0+.34+((top-z0-.34)*.47 if up else .10)); h=(x-e*.10,top) if up else (x-e*.32,z0+.52)
    rod((f[0],0,f[1]),(k[0],0,k[1]),.17,col); rod((f[0]+e*.35,.12,f[1]-.02),(k[0]-e*.12,.12,k[1]-.14),.06,col)                       # lower arm and its rod
    for s in (-1,1): rod((k[0],s*.07,k[1]),(h[0],s*.34,h[1]-.13),.09,upper or col)
    for d in (-.17,.17):
        q=[(h[0]+d,y,h[1]-z) for y,z in ((-w-.16,.24),(-w,.06),(-w+.18,0),(w-.18,0),(w,.06),(w+.16,.24))]
        for a,b in zip(q[:-1],q[1:]): rod(a,b,.085,head)
    for s in (-1,1): rod((h[0]-.17,s*.34,h[1]-.05),(h[0]+.17,s*.34,h[1]-.05),.06,head)

"""What the locomotives share, on top of railcar.py: bogies with big wheels, the lamps of a vehicle with two cabs, roof gear and the run.

A locomotive lies along x from 0 to L over the buffers, cab 1 at +x. `ends(p, L)` gives for each end e (+1 cab 1, -1 cab 2) the distance m from
its buffers, the points that face it and the coordinate across as seen by somebody standing before it (+ = on their right)."""
from railcar import *

def ends(p,L,reach=3.5,face=.05):
    for e in (1,-1):
        m=(L-p.x) if e>0 else p.x; yield e,m,(p.nx*e>face)&(m<reach),p.y*e
def light(p,e,f,D,r,white=(250,246,226),red=(226,44,36),off=None,key=True):
    """one lamp, D = the distance from its middle: white at the front, red at the rear (or `off` at the rear) and its pixel in the sheet"""
    p.put(f&(D<r),white if e>0 else (off or red),.08)
    if key: p.k[f&(D<max(r,.17))]=(0,0,1) if e>0 else (1,0,1)
def corner(p,e,z0,y0=1.15,y1=1.44,h=.13,near=2.2,L=None):
    """the half-weight of a lamp that shines round the corner: seen from the side it still gets its pixel"""
    m=(L-p.x) if e>0 else p.x; p.k[(p.nx*e>.03)&(p.ay>y0)&(p.ay<y1)&(np.abs(p.z-z0)<h)&(m<near)]=np.array((0,0,1) if e>0 else (1,0,1))*.45

def lbogie(X,wb,d=1.25,frame=(70,68,64),boxes=(58,56,53),beam=(.62,.94),y=1.08,spring=True,wheel=(112,106,99),inner=False,axles=2,damper=True,sand=True,low=False):
    """an outside framed bogie: X its centre, wb its wheelbase, d the wheels' diameter, beam = the height of the side frame"""
    W=[X-wb/2,X+wb/2] if axles==2 else [X-wb/2,X,X+wb/2]
    for s in (-1,1):
        for w in W:
            prim("cyl",(w,s*.76,d/2),(d,d,.14),wheel,.45,axis="y"); prim("cyl",(w,s*.84,d/2),(d*.72,d*.72,.06),tuple(int(c*.72) for c in wheel),.6,axis="y"); prim("cyl",(w,s*.90,d/2),(d*.30,d*.30,.30),tuple(int(c*.9) for c in wheel),.5,axis="y")
            prim("box",(w,s*(y+.02),d/2),(.46,.24,.40),boxes,.7,bev=.05); prim("cyl",(w,s*(y+.15),d/2),(.30,.30,.05),tuple(int(c*1.25) for c in boxes),.5,axis="y")
            for q in (-.36,.36): prim("cyl",(w+q,s*y,d/2+.16),(.20,.20,.34),(84,80,74),.6)
        prim("box",(X,s*y,(beam[0]+beam[1])/2),(wb+.9,.17,beam[1]-beam[0]),frame,.75,bev=.05)
        if low: prim("box",(X,s*y,beam[0]-.08),(wb-1.35,.19,.26),frame,.75,bev=.05)
        if spring: [prim("cyl",(X+q,s*(y-.02),beam[1]+.10),(.34,.34,.34),(88,84,78),.55) for q in (-.34,.34)]
        if damper: rod((X-.95,s*(y+.14),beam[1]-.04),(X+.55,s*(y+.14),beam[1]-.02),.10,(96,94,90))
        if sand: [box(w_+q*(d/2+.20)-.10,w_+q*(d/2+.20)+.10,s*.90-.12,s*.90+.12,.30,.86,(50,48,46),.8,.03) for w_,q in ((W[0],-1),(W[-1],1))]
    box(X-wb/2-.3,X+wb/2+.3,-.92,.92,.32,.92,(24,23,22),.9)
def under(x0,x1,z0=.42,z1=1.05,y=1.30,col=(60,62,64),n=3):
    """transformer and boxes between the bogies"""
    g=np.linspace(x0,x1,n+1); [box(a+.03,b-.03,-y,y,z0+.05*(k%2),z1,tuple(int(c*(1+.10*(k%2))) for c in col),.7,.04) for k,(a,b) in enumerate(zip(g[:-1],g[1:]))]
def rails(x,y,z0,z1,col=(190,190,188),d=.05):
    """a pair of upright handrails beside a door, x = (front, rear)"""
    for s in (-1,1): [rod((q,s*y,z0),(q,s*y,z1),d,col) for q in x]
def steps(x,y,zs,col=(52,52,52),w=.5):
    for s in (-1,1): [box(x-w/2,x+w/2,s*y-.12,s*y+.06,z-.02,z+.02,col,.8) for z in zs]
def roofgrid(x0,x1,w,z,col,n=None,lid=None):
    """a flat box of the roof with a slatted lid"""
    box(x0,x1,-w,w,z[0],z[1],col,.6,.04); n=n or int((x1-x0-.3)/.32); g=np.linspace(x0+.2,x1-.2,n+1); [box(a+.05,b-.05,-w+.14,w-.14,z[1]-.01,z[1]+.012,lid or tuple(int(c*.62) for c in col),.7) for a,b in zip(g[:-1],g[1:])]
def busbar(pts,col=(120,66,44),z=None,ins=(104,58,44)):
    """the high voltage line over the roof on its insulators: pts = [(x, y)], z = (roof, line)"""
    for (a,b),(c,e) in zip(pts[:-1],pts[1:]): rod((a,b,z[1]),(c,e,z[1]),.055,col)
    for a,b in pts: insulator(a,b,z[0],z[1]+.02,ins,.15)
def show(make,L,side=None,cam=None,rows=None):
    """the run of a locomotive and its check views"""
    run(rows or [(make,L,False)],check=dict(side=(L/2,2.3,side or L+2.4),photos=cam or [("front",(L+6.2,-5.4,1.8),(L-2.8,-.1,2.1),40),("left",(L+6.2,5.4,1.8),(L-2.8,.1,2.1),40),("face",(L+13,0,2.0),(L-1,0,2.2),100),("roof",(L+14,12,16),(L/2+.8,0,2),60)]))
# ---- big lettering that is read when zoomed in: a 5 x 7 font, columns from the left, lowest bit on top
_F="f087E090102 A7E1111117E B7F49494936 C3E41414122 D7F4141221C E7F49494941 F7F09090901 G3E4149497A H7F0808087F I00417F4100 J2040413F01 K7F08142241 L7F40404040 M7F020C027F N7F0408107F O3E4141413E P7F09090906 Q3E4151215E R7F09192946 S4649494931 T01017F0101 U3F4040403F V1F2040201F W3F4038403F X6314081463 Y0708700807 Z6151494543 03E5149453E 100427F4000 24261514946 32141454B31 41814127F10 52745454539 63C4A494930 70171090503 83649494936 9064949291E a2054545478 b7F48444438 c3844444420 d384444487F e3854545418 g0C5252523E h7F08040478 i00447D4000 j2040443D00 k7F10284400 l00417F4000 m7C04180478 n7C08040478 o3844444438 p7C14141408 r7C08040408 s4854545420 t043F444020 u3C4040207C v1C2040201C w3C4030403C x4428102844 y0C5050503C z4464544C44 |007F7F0000 -0808080808 !00005F0000".split()
FONT={a[0]:np.array([[int(a[1+2*i:3+2*i],16)>>r&1 for i in range(5)] for r in range(7)],bool) for a in _F}
FONT["."]=np.array([[0]]*6+[[1]],bool)
def walls(name,P,z0,z1,fn):
    """upright walls over the corners P = [(x, y), ...] of a plan; `fn` paints one after the other: p.w = its number, p.u = metres from its left end as it is seen
    from outside, p.l = its length"""
    n=len(P); cc=sum(P[k][0]*P[(k+1)%n][1]-P[(k+1)%n][0]*P[k][1] for k in range(n))>0
    for k in range(n):
        A,B=(P[k],P[(k+1)%n]) if cc else (P[(k+1)%n],P[k]); l=float(np.hypot(B[0]-A[0],B[1]-A[1])); t=np.linspace(0,1,int(l/.02)+2); z=np.linspace(z0,z1,int((z1-z0)/.02)+2); T,Z=np.meshgrid(t,z); X=A[0]+(B[0]-A[0])*T; Y=A[1]+(B[1]-A[1])*T; o=np.ones_like(T)
        p=Paint(X,Y,Z,o*(B[1]-A[1])/l,o*(A[0]-B[0])/l); p.w,p.u,p.l=k,T*l,l; fn(p); nr,nc=X.shape; i=np.arange(nr*nc).reshape(nr,nc); Q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); mesh(f"{name}{k}",np.c_[X.ravel(),Y.ravel(),Z.ravel()],Q,(p.k if MASK else p.c).reshape(-1,3),p.r.ravel())
def numplate(x,e,w,z0,h,txt,col,rim=(214,216,210),y=0):
    """a number plate across an end, its face at x, looking towards e"""
    import marks
    def f(p): z,u=p.z,p.u; p.put(p.ay<9,rim); q=(np.abs(u-p.l/2)<p.l/2-.02)&(z>z0+.02)&(z<z0+h-.02); p.put(q,col,.4); p.l>.3 and marks.text(p,q,u,z,.06,z0+h*.22,h*.58,txt,WHITE,width=p.l-.12,bold=.012)
    walls(f"np{x:.1f}{y}",[(x,y-w),(x,y+w),(x-e*.04,y+w),(x-e*.04,y-w)],z0,z0+h,f)
def letters(p,q,u,z,u0,z0,h,text,col,wide=.62,slant=0,gap=1):
    """text in capitals h high on the points q, its left end at u0 (u = metres from the left as the side is seen), wide = width of a letter / height"""
    M=np.concatenate([np.c_[FONT.get(c,np.zeros((7,5),bool)),np.zeros((7,gap),bool)] for c in text],1); w=h*wide/5; i=np.floor((u-u0-slant*(z-z0))/w).astype(int); j=np.floor((z0+h-z)/(h/7)).astype(int); ok=q&(i>=0)&(i<M.shape[1])&(j>=0)&(j<7); o=np.zeros(ok.shape,bool); o[ok]=M[j[ok],i[ok]]; p.put(o,col); return u0+M.shape[1]*w
def cityshuttle_word(p,q,u,z,a,z0,k=1.,col=(226,228,228)):
    """ÖBB's CityShuttle, bold, leaning, "Shuttle" hanging a little lower; 3.35 m long and .84 m high at k = 1 ("2018-01-04 (307) ÖBB 50 81 21-73 071-9")"""
    for d,e in ((0,0),(.045,0),(.09,0),(.045,.035)): letters(p,q,u-d*k,z-e*k,a,z0+.14*k,.66*k,"City",col,.40,.20); letters(p,q,u-d*k,z-e*k,a+1.24*k,z0,.66*k,"Shuttle",col,.345,.20)
def regiojet_word(p,q,u,z,u0,z0,h,c1=(196,34,40),c2=(28,64,150),wide=.66):
    """|| REGIOJET, red and blue, leaning"""
    for k in (0,.42): p.put(q&(np.abs(u-u0-(k+.12)*h-.22*(z-z0))<.10*h)&(z>z0)&(z<z0+h),c1)
    e=letters(p,q,u,z,u0+1.05*h,z0,h,"REGIO",c1,wide,.22); return letters(p,q,u,z,e,z0,h,"JET",c2,wide,.22)
def cdlogo(p,q,u,z,u0,z0,h,col):
    """ČD in its rounded frame, h high, its left end at u0"""
    a=(u-u0)/h; b=(z-z0)/h; fr=rr(a,b,0,1.75,0,1,.3)&~rr(a,b,.15,1.60,.15,.85,.18); C=(np.hypot(a-.55,b-.5)<.27)&~((np.hypot(a-.55,b-.5)<.13)|(a>.62)&(np.abs(b-.5)<.12)); D=(a>.85)&(a<1.38)&(b>.23)&(b<.77)&~((a>.99)&(a<1.24)&(b>.36)&(b<.64)); p.put(q&(fr|C|D),col)
def diamond(x,z0,top,col=(150,44,40),head=(58,60,64),w=.72):
    """a pantograph of the old kind with arms on both sides, top=None = lowered"""
    for X in (-.55,.55):
        for Y in (-.52,.52): insulator(x+X,Y,z0,z0+.22)
        rod((x+X,-.60,z0+.26),(x+X,.60,z0+.26),.08,col)
    for Y in (-.52,.52): rod((x-.6,Y,z0+.26),(x+.6,Y,z0+.26),.08,col)
    up=top is not None; h=top if up else z0+.50; kz=z0+.30+((h-z0-.30)*.48 if up else .06); kx=1.15 if up else 1.45
    for e in (-1,1):
        for s in (-1,1): rod((x+e*.30,s*.42,z0+.28),(x+e*kx,s*.50,kz),.075,col); rod((x+e*kx,s*.50,kz),(x+e*.12,s*.40,h-.10),.06,col)
        rod((x+e*kx,-.55,kz),(x+e*kx,.55,kz),.06,col); rod((x+e*kx,-.50,kz),(x+e*.12,.40,h-.10),.035,col)
    for d in (-.17,.17):
        q=[(x+d,y,h-z) for y,z in ((-w-.16,.24),(-w,.06),(-w+.18,0),(w-.18,0),(w,.06),(w+.16,.24))]; [rod(a,b,.07,head) for a,b in zip(q[:-1],q[1:])]
def front_end(at,bx,e,beam,plough=YEL,width=1.38,depth=(.40,.66),z=(.62,1.235),reach=.42,tank=None,step=None,split=True,rect=True):
    """buffer beam, buffers, hook, hoses and the split plough of an old locomotive"""
    bx(*depth,-width,width,*z,beam,.6,.03); buffers(at(0),e,z=1.05,y=.875,rect=rect,col=(44,46,48),reach=reach); hook(at(.08),e,1.02); hoses(at(depth[0]-.06),e,ys=(.30,.46),z0=.45,z1=.95)
    if plough is not None: [bx(depth[0]-.06,depth[0]+.22,s*.72-.50,s*.72+.50,.20,.56,plough,.5,.03) for s in (-1,1)] if split else bx(depth[0]-.06,depth[0]+.22,-1.22,1.22,.20,.56,plough,.5,.03)
    if tank: [prim("cyl",(at(tank),s*1.0,.68),(.52,.46,.46),(96,99,100),.5,axis="y") for s in (-1,1)]
    if step: steps(at(step),1.34,(.36,.60,.84),YEL)

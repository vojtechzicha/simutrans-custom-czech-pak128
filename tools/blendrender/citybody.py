"""A bus body from its measures: sides, windows, doors, roof. The face and the tail are functions of the type (busface.py); the paint is a dict like busliv.S.

A type is a dict (see TYPES in buses.py): B length, J joints, AX axles [(m, "s"/"t")], DR doors on the right (m, m), ROOF height of the roof, SEC half section [(y, z)], nose / tail = [(z, m)] outlines,
bow = (depth, exponent, roundness) of the nose, BZ / GT = the lower and upper edge of the window band, W = (z0, z1) of the panes, style "band" (one black band) or "bays" (panes in black frames between
pillars in the colour of the body), pane = about how wide one is, end = (right, left) where the windows stop before the rear, drv = (m, m, z) the driver's window, door = (kind, z0, z1), lift, face, back, parts."""
from types import SimpleNamespace
from bus import *
from busliv import *
sm=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
BLK=(8,9,10)
def split(a,b,w=1.20,g=.07): n=max(1,round((b-a+g)/(w+g))); u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
def windows(G):
    if getattr(G,"WR",None): return list(G.WR),list(G.WL)                         # measured panes (bodies.py)
    J=G.J; w=G.pane; g=.07 if G.style=="band" else .15; R=[]; L=[]
    def run(a,b,out):
        cuts=[a]+[x for j in J if a<j<b for x in (j-.36,j+.36)]+[b]; [out.extend(split(p,q,w,g)) for p,q in zip(cuts[::2],cuts[1::2]) if q-p>.35]
    D=sorted(G.DR); ends=[(a,b) for a,b in zip([G.first]+[d[1]+.10 for d in D],[d[0]-.10 for d in D]+[G.B-G.end[0]]) if b-a>.35]; [run(a,b,R) for a,b in ends]
    dl=sorted(G.DL); s=G.drv[1]+.14; [run(a,b,L) for a,b in zip([s]+[d[1]+.10 for d in dl],[d[0]-.10 for d in dl]+[G.B-G.end[1]]) if b-a>.35]; return R,L
def prodoor(p,s,m,a,b,z,d0,d1,G):
    """the coach doors of the Crossway PRO: panels in the colour of the body; the front one glass above the falling belt and a low pane with round corners, the other one glass down to 0.56 m (measure/crossway_line_13.py)"""
    q=s&(m>a)&(m<b)&(z>d0)&(z<d1)
    if a<1: p.put(q&(z>level(G,m)),BLK,.35); p.glass(q&(m>a+.07)&(m<b-.08)&(z>level(G,m)+.09)&(z<d1-.08),True); p.put(s&rr(m,z,a+.20,b-.11,.48,1.10,.16),BLK,.35); p.glass(s&rr(m,z,a+.26,b-.17,.54,1.04,.13),True)
    else: p.put(q&(z>.56),BLK,.35); p.glass(q&(m>a+.08)&(m<b-.08)&(z>.66)&(z<d1-.08),True)
    p.seam(s&(m>a-.02)&(m<b+.02)&(z>d0)&(z<d1+.02)&~((m>a+.015)&(m<b-.015)&(z<d1-.01)),.35)
def coachdoor(p,s,m,a,b,z,d0,d1,G,n):
    """the doors of a coach: a panel in the colour of the body under the glass. G.cdoor = (front, other), each dict(foot=([0, 1], [z at its front edge, z at its rear edge]) or None for a door without glass, low=(z0, z1, margin, round) of a second pane, top, round)"""
    k=G.cdoor[0 if a<1 else 1]; d1=k.get("top") or d1; q=s&(m>a)&(m<b)&(z>d0)&(z<d1)
    if k.get("foot"):
        fz=np.interp((m-a)/(b-a),*k["foot"]); p.put(q&(z>fz),BLK,.35)
        for i in range(n): x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n; p.glass(q&(m>x0+.06)&(m<x1-.06)&(z>fz+.07)&(z<d1-.08),True)
    if k.get("low"):
        z0,z1,e,r=k["low"]; w=s&(rr(m,z,a+e,b-e,z0,z1,r) if r else (m>a+e)&(m<b-e)&(z>z0)&(z<z1)); p.put(w,BLK,.35)
        for i in range(n): x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n; p.glass(w&(m>max(x0+.05,a+e+.05))&(m<min(x1-.05,b-e-.05))&(z>z0+.05)&(z<z1-.05),True)
    p.put(s&(z>d0)&(z<d1+.02)&((np.abs(m-a)<.022)|(np.abs(m-b)<.022)|((n==2)&(np.abs(m-(a+b)/2)<.022))|(np.abs(z-d1)<.018)&(m>a)&(m<b)),(26,28,31))
def cndoor(p,s,m,a,b,z,G,n,full):
    """the doors of the low-entry SOR (measure/sor_cn.py): the front one has a panel in the colour of the body under its slanting glass and a dark pane below the moulding, the others are glass down to the moulding at 0.94 m and painted below, or glass all the way on Prague's"""
    up=.25 if G.HF else 0; mo=.99 if G.HF else .937; q=s&(m>a)&(m<b)&(z>.27)&(z<2.33+up); c=(a+b)/2
    if a<1:
        sl=1.15+up+.30*np.clip((m-a)/(b-a),0,1); u=q&(z>sl); p.put(u,BLK,.4); p.glass(u&(m>a+.08)&(m<b-.08)&(z>sl+.07)&(z<2.25+up),True); l=q&(z<.955)&(not G.HF); p.put(l,BLK,.4); p.glass(l&(m>a+.07)&(m<b-.07)&(z>.36)&(z<.88),True)
    else:
        lo=.30 if full else mo+.018; p.put(q&(z>lo),BLK,.4)
        for i in range(n): x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n; p.glass(q&(m>x0+.06)&(m<x1-.06)&(z>lo+.06)&(z<2.25+up),True)
    p.put(s&(z>.27)&(z<2.36+up)&((np.abs(m-a)<.028)|(np.abs(m-b)<.028)|((n==2)&(np.abs(m-c)<.030))),(26,28,31))
def wedges(p,m,z,x,R,Lf,G,c,line=None,left=True,rear=8.2):
    """the slanting fields in the roof's colour on the black cornice of the Solaris IV: off 598 and 592 of Plzeň, 237 of Jihlava, Ostrava's electric one"""
    t=(z-2.36)/.37; q=(p.ay>1.02)&(z>2.36)&(z<2.80); A=[(Lf|(q&(p.y>0)),2.58-.28*t,7.7+.9*t)] if left else []; A+=[(R|(q&(p.y<0)),2.92+.25*t,3.30+.25*t),(R|(q&(p.y<0)),4.95-.25*t,rear-.9*t if rear<11 else rear+0*t)]
    for s,a,b in A: w=q&s&(m>a)&(m<b); p.put(w,c); line and p.put(w&(z<2.47),line)
def archcover(p,m,z,fl,o,G):
    """the angular covers of the wheel arches of the Solaris IV, off its catalogue"""
    for a,*_ in G.AX: w=np.interp(z,[.30,.95,1.17,1.26],[.80,.70,.52,.28]); q=fl&(np.abs(m-a+.04)<w)&(z<1.26)&(rings(G.AX,m,z)>.56); p.put(q,o["arch_line"]) if o["arch_line"] else p.seam(q&~((np.abs(m-a+.04)<w-.035)&(z<1.225)),.55)
def level(G,m):
    """the lower edge of the windows at m metres from the front: a number, or a line of points (Crossway, SOR)"""
    return np.interp(m,G.bz[0],G.bz[1]) if getattr(G,"bz",None) else G.BZ
def sides(p,m,x,z,o,G):
    """everything but the face and the tail"""
    ay,y=p.ay,p.y; R,Lf=p.side(-1),p.side(1); fl=p.flank; BZ,GT=level(G,m),o["top"] or G.GT
    top=o["roof"]; WD_=getattr(G,"wd",WD); RG=rings(G.AX,m,z,WD_)*(WD/WD_)                 # small wheels: the same rings round a smaller circle
    if getattr(G,"bzR",None): BZ=np.where(y<0,np.interp(m,*G.bzR),BZ)            # the door side has a belt of its own
    p.put(z>-9,top,.35); bands(p,z<BZ+.01,z,o["low"]); p.put((z>=BZ)&(z<G.EDGE)&(ay>1.0),o["cant"] or top); side=fl|(m<1.0)|(x<.6)
    if G.style=="band": a0,b0=(G.band or (-1,99)); e_=getattr(G,"rend",None); p.put(fl&(z>BZ)&(z<GT)&(m>a0)&(m<G.B-b0 if b0<90 else True)&((x>np.interp(z,*e_)) if e_ else True),BLK,.42)      # rend = a slanting or curved rear end of the black band
    getattr(G,"shape",None) and G.shape(p,m,x,z,fl,o,G)                          # what the body itself adds: swooshes, trims, the decks of a double-decker
    o["cantline"] and p.put((ay>1.0)&(z>GT)&(z<GT+.12),o["cantline"]); o["sill"] and p.put(fl&(z>BZ-.11)&(z<BZ+.05),o["sill"])
    fm=getattr(G,"film",None)                                                # the black film of the CN 12,3: under the raised windows, so that the belt looks straight, and up the edge of the roof
    if fm: fm!="roof" and p.put(fl&(p.z>1.47)&(p.z<1.72)&(m>G.hump[0]-.1)&(x>G.band[1]),BLK,.42); p.put((ay>1.02)&(z>G.GT-.02)&(z<2.49-.14*np.clip((m-G.hump[0])/(G.hump[1]-G.hump[0]),0,1))&(m<G.hump[1])&(m>.9),BLK,.35)
    if getattr(G,"cnd",None):                                                # the dark moulding, a step higher at the engine
        k_=m>G.rear-.20; p.put(fl&(np.abs(z-(.99 if G.HF else .937))<.022)&(m>.45)&(m<G.rear)&(RG>.55),(40,43,47)); p.put(fl&(np.abs(p.z-(1.322 if G.HF else 1.273))<.024)&(m>G.rear-.02)&(x>.22),(40,43,47)); p.seam(Lf&(m>G.rear+.08)&(x>.66)&(p.z>.62)&(p.z<1.20)&(np.mod(p.z,.07)<.032),.45)
    rb=None if getattr(G,"cnd",None) else getattr(G,"rub",None); rb and p.put(fl&(np.abs(z-rb)<.026)&(RG>.60),(44,47,51))      # the dark moulding along the side
    cr=getattr(G,"crease",None); cr and p.seam(fl&(np.abs(z-cr)<.014)&(RG>.60),.72)        # the joint between the upper and the lower panels
    d0=np.hypot(m-G.A0,z-WD/2); o["arch"] and p.put(fl&(d0<.78)&(z>.5)&(z<BZ),o["arch"]); o["arch_line"] and not getattr(G,"trap",False) and p.put(fl&(RG>.66)&(RG<.80)&(z<BZ),o["arch_line"]); getattr(G,"trap",False) and archcover(p,m,z,fl,o,G); p.seam(fl&(RG<.645),.35)
    o["extra"] and o["extra"](p,m,x,z,R,Lf)
    z0,z1=G.W; W,V=windows(G); cabs=[(Lf,*G.drv)] if G.drv else []
    for s,a,b,c in cabs:
        G.style=="bays" and p.put(s&rr(m,z,a-.05,b+.05,c-.05,z1+.05,.10),BLK,.42); p.glass(s&rr(m,z,a,b,c,z1,.07),False)
    if getattr(G,"panel",None): p.put(fl&(m>G.panel)&(x>.12)&(z>.70)&(z<G.EDGE),o.get("corner_rear") or BLK,.42)      # the black corner in front of the tail
    for s,q in ((R,getattr(G,"GR",None)),(Lf,getattr(G,"VL",None))):                # measured grilles
        for q in (() if not q else q if isinstance(q[0],tuple) else (q,)): p.seam(s&(m>q[0])&(m<q[1])&(z>q[2])&(z<q[3])&(np.mod(z,.10)<.045),.50)
    gl=getattr(G,"grilleL",None) if not getattr(G,"WR",None) else None; gl and p.seam(Lf&(x<gl[0])&(x>gl[1])&(z>gl[2])&(z<gl[3])&(np.mod(z,.10)<.045),.48)
    gr=getattr(G,"grille",None) if not getattr(G,"WR",None) else None; gr and p.seam(R&(x<gr[0])&(x>gr[1])&(z>gr[2])&(z<gr[3])&(np.mod(z,.115)<.05),.50)      # the engine's grille in the wall
    up=(lambda a,b:float(max(level(G,a),level(G,b),level(G,(a+b)/2)))+z0-G.BZ) if getattr(G,"bz",None) else (lambda a,b:z0)
    for s,Q in ((R,W),(Lf,V)):
        for a,b,*k0 in Q:
            z0_=k0[0] if k0 else up(a,b) if s is Lf or not getattr(G,"bzR",None) else max(float(np.interp(t_,*G.bzR)) for t_ in (a,b))+z0-G.BZ
            G.style=="bays" and p.put(s&rr(m,z,a-.05,b+.05,z0_-.05,z1+.05,.10),BLK,.42); p.glass(s&rr(m,z,a,b,z0_,z1,.06),True); G.hop and p.put(s&(m>a)&(m<b)&(np.abs(z-G.hop)<.014),(50,53,56))
    for s,Q in ((R,getattr(G,"SR",())),(Lf,getattr(G,"SL",()))):                 # the sliding windows along the top of a pane
        for a,b in Q:
            if getattr(G,"bar",False): p.put(s&(m>a)&(m<b)&(np.abs(z-G.slide[0]-.05)<.05),(34,36,39)); continue      # a tilting pane: only its lower rail shows
            q=s&(m>a+.03)&(m<b-.03)&(z>G.slide[0])&(z<G.slide[1]); p.put(q&((z<G.slide[0]+.03)|(z>G.slide[1]-.03)|(np.abs(m-(a+b)/2)<.02)),(34,36,39))
    if getattr(G,"sash",None): a,b,c,d=G.sash; p.put(Lf&rr(m,z,a-.04,b+.04,c-.04,d+.04,.06)&~rr(m,z,a,b,c,d,.05),(30,32,35)); p.put(Lf&(m<G.sash_end)&(np.abs(z-G.sash_sill)<.03),(24,25,28))
    kind,d0,d1=G.door; n_=1
    for s,D in ((R,G.DR),(Lf,G.DL)):
        for a,b in D:
            n_=getattr(G,"leaves",{}).get(a) or (2 if b-a>.90 else 1)
            if getattr(G,"pro",False): prodoor(p,s,m,a,b,z,d0,d1,G); continue
            if getattr(G,"cdoor",None): coachdoor(p,s,m,a,b,z,d0,d1,G,n_); continue
            if getattr(G,"cnd",None): cndoor(p,s,m,a,b,z,G,n_,a>1 and G.cnd=="full"); continue
            if kind=="plug": plugdoor(p,s,m,a,b,d0,d1,o["door"],rim=.075,bot=.16,n=n_)
            else: leafdoor(p,s,m,a,b,d0,d1,o["door"],n=n_*(2 if kind=="fold" else 1),glass=(.20,None),joint=(24,26,29))
            o["foot"] and p.put(s&(m>a+.02)&(m<b-.02)&(z<d0+.17),o["foot"]); n_==2 and [p.put(s&(np.abs(z-(1.34-.95*(e*(m-c)-.16)))<.030)&(e*(m-c)>.16)&(e*(m-c)<(b-a)/2-.10),o["bar"]) for c,e in ((a,1),(b,-1))]
    if W and G.sdisp:
        a,b=(W[1] if len(W[0])>2 else W[0])[:2] if G.sdisp is True else G.sdisp; dots(p,R,-m,z,-b+.06,-max(a,b-1.35)-.06,z1-.25,z1-.03,o["led"],seed=6)
    o["late"] and o["late"](p,m,x,z,R,Lf)
    if o.get("excl"):                                                       # the three exclamation marks of Ostrava over the second door: dots on the roof edge, strokes up the roof (outlined on the buses, full here)
        c=sum(sorted(G.DR)[1])/2; E=G.EDGE; x0,x1=getattr(G,"exz",None) or (E-.27,E-.02); r=(y<-.9)&(z>min(G.GT-.02,x0))&(z<E+.03)
        if o.get("field"): p.put(r&(np.abs(m-c)<.95+.8*(z-GT)),o["field"]); p.put(r&(np.abs(m-G.DR[0][1]-.62-1.3*(z-GT))<.25),o["field"])
        for i in (-1,0,1): q=np.abs(m-c-i*.58)<.13; p.put(r&q&(z>x0)&(z<x1),o["excl"]); any(k_[0]+.3<c<k_[1]-.3 and k_[3]>.1 for k_ in G.parts) or p.put((y<-.40)&(y>(-1.13 if E<2.8 or G.kind=="sol" else -1.27))&q&(z>E+.05),o["excl"])
def step(G,m):
    """the hump of the low-entry SOR: how much higher the upper body is at m metres from the front (G.hump = from, to, height)"""
    h=getattr(G,"hump",None); return h[2]*(np.clip((m-h[0])/(h[1]-h[0]),0,1) if getattr(G,"WR",None) else sm((m-h[0])/(h[1]-h[0]))) if h else 0.0
def recolour(p,q,c0,c1):
    """c1 in place of c0 within q: a nose or tail in two colours, whatever stands on it"""
    p.put(q&(np.abs(p.c-lin(c0)).sum(1 if p.c.ndim==2 else -1)<.004),c1)
def paint(o,G):
    def f(p,m,k):
        x=G.B-m; Z=p.z-step(G,m)*np.clip((p.z-1.20)/.35,0,1); sides(p,m,x,Z,o,G); G.face(p,m,p.z,p.y,p.ay,(p.nx>.28)&(m<1.3),o,G); G.back(p,x,Z,-p.y,p.ay,(p.nx<-.45)&(x<.9),o,G); [recolour(p,q(p,m,x),c0,c1) for q,c0,c1 in o.get("swap",())]; o.get("ends") and o["ends"](p,m,x,p.z,G)      # marks on front and tail, after them
        p.weather(G.EDGE,dirt=.55,light=.10 if sum(o["roof"])>560 else 0,soot=G.soot)
    return f
def roof(o,G):
    """what stands on the roof: (from, to, half width, height, kind[, colour]); ac = a unit with fans, fair = a smooth fairing, gas = a bulged one, flat = a low box, dark, rack = a rail frame"""
    pod=o["pod"] or o["roof"]
    def f(k,at,on):
        for a,b,w,h,kind,*c in G.parts:
            if not on((a+b)/2): continue
            h=h+float(step(G,(a+b)/2))
            col=c[0] if c else o["pod_ac"] if kind=="ac" and o.get("pod_ac") else most(pod,a,b) if callable(pod) else pod; z0=G.ROOF-.05; zt=G.ROOF+h; x0,x1=at(b),at(a); dk=lambda q:tuple(int(v*q) for v in col)
            e_=sum(sorted(G.DR)[1])/2 if o.get("excl") else None
            if e_ and a+.3<e_<b-.3 and h>.1:                                          # their strokes go on over the cover
                cy,lo={"fair":(.15,.14),"gas":(.18,.20),"ac":(.20,.12)}.get(kind,(.04,h-.02))
                for i in (-1,0,1):
                    q0=at(e_+i*.58); Y=[(-w-.008,z0),(-w-.008,z0+lo),(-w+cy-.006,zt+.008),(-w+cy+.25,zt+.008)]; V=[(x_,y_,z_) for x_ in (q0-.13,q0+.13) for y_,z_ in Y]; quads(V,[(n,n+1,n+5,n+4) for n in range(3)],o["excl"])
            if callable(pod) and not c and kind in("fair","gas","dome") and b-a>3.2:          # Prague's columns cross a long cover as bands
                cx,cy,lo={"fair":(.45,.15,.14),"gas":(.60,.18,.20),"dome":(.35,.20,.16)}[kind]; M=np.arange(a+(1.6 if kind=="dome" else cx),b-cx,.05); C=[pod(m) for m in M]; i=0
                while i<len(M):
                    j=i
                    while j+1<len(M) and C[j+1]==C[i]: j+=1
                    if C[i]!=col and j>i:
                        q0,q1,e=at(M[j]+.05),at(M[i]),.006; Y=[(-w-e,z0),(-w-e,z0+lo),(-w+cy-e*.5,zt+e),(w-cy+e*.5,zt+e),(w+e,z0+lo),(w+e,z0)]; V=[(x_,y_,z_) for x_ in (q0,q1) for y_,z_ in Y]
                        quads(V,[(n,n+1,n+7,n+6) for n in range(5)],C[i])
                    i=j+1
            if kind=="ac": trap(x0,x1,w,z0,zt,col,.22,.20,low=z0+.07); [box(x0+(x1-x0)*q-.28,x0+(x1-x0)*q+.28,-w+.28,w-.28,zt-.01,zt+.015,dk(.52),.7) for q in (.28,.72)]
            elif kind=="fair": trap(x0,x1,w,z0,zt,col,.45,.15,low=z0+.14)
            elif kind=="dome":                                                 # Scania's gas cover: it rises slowly from the front and ends steeply
                S=[(b,.03),(b-.30,h),(a+1.55,h),(a+.35,h*.42),(a,.02)]; V=[(at(m_),s_*q_,z_) for m_,e_h in S for s_,q_,z_ in ((-1,w,z0),(-1,w,G.ROOF+e_h*.45),(-1,w-.20,G.ROOF+e_h),(1,w-.20,G.ROOF+e_h),(1,w,G.ROOF+e_h*.45),(1,w,z0))]
                quads(V,[(6*i+n,6*i+n+1,6*i+n+7,6*i+n+6) for i in range(4) for n in range(5)],tuple(min(255,int(v*1.06)) for v in col))
            elif kind=="gas": trap(x0,x1,w,z0,zt,col,.60,.18,low=z0+.20)
            elif kind=="cool": trap(x0,x1,w,z0,zt,(214,214,208),.16,.06); box((x0+x1)/2-.30,(x0+x1)/2+.25,-w*.55,w*.55,zt,zt+.012,(120,124,128),.7)      # the small unit over the cab
            elif kind=="tower": box(x0,x1,-w,w,z0,G.ROOF+.15,o["roof"],.5,.05); trap(x0-.02,x1+.45,w+.02,G.ROOF+.10,zt,(36,38,41),.50,.12)      # the Streetway: the foot in the colour of the roof, a black cap that slopes forward
            elif kind=="flat": box(x0,x1,-w,w,zt-.10,zt+.012,dk(.93),.6,.02); [box(x0+(x1-x0)*q/3-.014,x0+(x1-x0)*q/3+.014,-w+.04,w-.04,zt,zt+.018,dk(.66),.7) for q in (1,2)]
            elif kind=="rack": [rod((x0,s*w,zt),(x1,s*w,zt),.05,(168,172,175)) for s in (-1,1)]; [rod((x0+(x1-x0)*q,s*w,z0),(x0+(x1-x0)*q,s*w,zt),.045,(150,154,157)) for s in (-1,1) for q in (0,.33,.66,1)]
            else: box(x0,x1,-w,w,z0,zt,c[0] if c else (66,69,72),.7,.03)
        for m in G.hatch:
            if on(m): box(at(m)-.30,at(m)+.30,-.32,.32,G.ROOF-.02,G.ROOF+.07+float(step(G,m)),tuple(int(v*.86) for v in (pod(m) if callable(pod) else o["roof"])),.6,.03)
    return f
def most(pod,a,b):
    """the colour that covers most of a roof unit"""
    c=[pod(a+(b-a)*(i+.5)/24) for i in range(24)]; return max(c,key=c.count)
BASE=dict(J=(),DL=[],first=None,style="band",band=None,pane=1.25,end=(.62,.92),hop=2.02,door=("plug",.34,2.42),sdisp=True,lift=None,parts=[],hatch=(),soot=(),bow=(.30,3.2,.10),round=(.16,4.5,.03),cut=None,EL=False,GAS=False,TALL=False,mir=None,gap=.20,kind="")
def body(T):
    G=SimpleNamespace(**{**BASE,**T}); G.A0=G.AX[0][0]; G.ART=bool(G.J); G.EDGE=getattr(G,"EDGE",G.ROOF-.10); G.HW=G.SEC[0][0] if False else HW
    if G.first is None: G.first=sorted(G.DR)[0][1]+.10 if G.DR and sorted(G.DR)[0][0]<1.4 else 1.0
    return G
def spec(G,o):
    N=lambda L:(lambda z:float(np.interp(z,[q for q,_ in L],[q for _,q in L]))); n_,t_=N(G.nose),N(G.tail)
    return dict(cuts=(0,*G.J,G.B),sec=polysec([*G.SEC,(.5,G.ROOF-.005),(0,G.ROOF)]),front=lambda z:(n_(z),*(G.bow(z) if callable(G.bow) else G.bow)),rear=lambda z:(t_(z),*G.round),lift=(lambda m,y,z:step(G,m)*np.clip((z-1.20)/.30,0,1)) if getattr(G,"hump",None) else G.lift and (lambda m,y,z:G.lift(m,y,z,G)),paint=paint(o,G),axles=G.AX,rim=o["rim"],roof=roof(o,G),
                mirrors=G.mir(o["mirror"]) if G.mir else ears(o["mirror"]),bellow=(1.10,.42,G.ROOF-.10),bellowcol=getattr(G,"bellowcol",(92,95,98)),arch=getattr(G,"arch",.60),gap=G.gap,narrow=getattr(G,"narrow",1),wd=getattr(G,"wd",WD))
# ---------------------------------------------------------------- the palettes of the earlier drawings (bus_pal.py), toned like paint in soft light
def tone(c):
    r=np.array(c,float); g=r.mean(); r=g+(r-g)*.90; q=np.clip(r*.86+4,0,255); return tuple(int(v) for v in (q if g<200 else q*.99))
def convert(P,G,decals):
    """a palette of the old tables -> what the paint needs"""
    t=lambda c:None if c is None else tone(c); b=P["body"]; lo=P.get("lower",b); BZ=G.BZ; L=[]
    sl=(.27 if G.EDGE<2.7 else .14) if G.kind=="sol" and getattr(G,"WR",None) is not None else None; uw=G.kind in("uw","nb","cit","ew") and getattr(G,"WR",None) is not None                                                            # the Urbanway's bands end at its dark moulding, 0.75 m up
    if P.get("skirt"): L.append((sl+P["skirt"][0] if sl else .25+P["skirt"][0] if uw else .30+P["skirt"][0]+.10,t(P["skirt"][1])))
    if P.get("stripe"): a,c,col=P["stripe"]; a+=sl or (.25 if uw else .30); c+=sl or (.25 if uw else .34); c=max(c,(L[-1][0] if L else a)+(.08 if sl else .19)); L+=[(a,t(lo)),(c,t(col))] if not L or a>L[-1][0]+.05 else [(c,t(col))]
    for zt,col in P.get("bands") or []: L.append((zt,t(col)))
    L=sorted(L,key=lambda q:q[0])+[(9,t(lo))]; F=P.get("front") or {}; Q=P.get("rear") or {}; rf=P.get("roof",b); ds=[decals[P[k]] for k in ("decal","overlay") if P.get(k) in decals]; d=(lambda *q:[f(*q) for f in ds]) if ds else None; pole=P.get("poles") or {}
    R_=dict(S,low=L,roof=t(rf),cant=t(P.get("cant")) or t(rf),cantline=t(P.get("roofedge")),sill=t(P.get("sill")),body=t(b),nose=t(F.get("nose") or F.get("mask") or b),mask=t(F.get("mask")),chin=t(F.get("bumper") or lo),chin2=t(F.get("chin")),corner=t(F.get("corner")),band=t(F.get("band")),fstripe=t(F.get("stripe")),
                strip=t(F.get("trim") or b),cap=t(P.get("cap") or rf),podcol=t(P.get("podcol")),arch=None,rpanel=t(Q.get("panel") or b),rbump=t(Q.get("bumper") or lo),rframe=t(Q.get("upper") or b),rtop=t(rf),rstripe=t(Q.get("stripe")),pod=t(P.get("pod") or rf),pod_ac=t(P.get("pod_ac")),excl=t(P.get("excl")),field=t(P.get("field")),led=t(P.get("disp") or (250,172,44)),foot=None,
                extra=d and (lambda p,m,x,z,R,Lf:d(p,m,x,z,R,Lf,G)),rails=False)
    if G.kind=="sol":                                                       # the Solaris: nose in the body's colour, black cornice and coloured arches on the IV, the unit over the cab
        four=G.EDGE>2.7; ar=P.get("arch"); R_.update(nose=t(F.get("nose") or b),chin2=t(F.get("bumper_mid")),cant=t(P["cant4"]) if four and P.get("cant4") else (9,10,11) if four else t(P.get("cant") or b),arch_line=t(ar[0]) if ar else None,strip=t(b))
        if P.get("cant4") or four: R_["cantline"]=None
        if F.get("apron"): R_["chin"]=t(F["apron"])
        if P.get("ac_front"): u=t(P["ac_front"]); R_["pod"]=(lambda m,a=R_["pod"]:u if m<2.6 else a)
    return R_

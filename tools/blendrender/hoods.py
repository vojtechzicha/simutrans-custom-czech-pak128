# Diesels with hoods and a cab between them, each a list of blocks: ČD 714 (14.24 m, vagonWEB's side drawing CD_714-a), 743.2 (14.22 m, solved on "RD
# 250720 stanice Děčín hlavní nádraží, lokomotiva 743 204" and "CD 743 204 Decin 10 23"), 704 (7.50 m, "Rakovník, nádraží, lokomotiva řady 704"), 794
# (7.94 m, "Lokomotiva 794 010 - 9 obr.01 / 04"), 799 (7.24 m, "Lokomotiva 799", "Lokomotiva 799 035-1"); RegioJet 703 (7.22 m, "703 602 Smichov",
# "RegioJet 703 602-3"), 730 (13.98 m, "RJP 730 625-1 Praha-Malešice"), 740 (13.60 m, "20230326 Regiojet 740832", "740 832 Smichov"); MBM 708 (9.45 m,
# "CD 708 002"), all Wikimedia Commons; the lengths of hoods and cabs of the 730, 740 and 708 as measured for the sheets of 2026.
# s = metres from the front buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
N=FAM.split("/")[1]; L={"714":14.24,"743_2":14.22,"704":7.50,"794":7.94,"799":7.24,"703":7.22,"730":13.98,"740":13.60,"708":9.45}[N]
X=lambda s:L-s; BK=(34,36,38); CR=(226,216,178); RA=(206,210,210); BUF=(44,46,48)
def coord(p): return L-p.x,np.where(p.y>0,L-p.x,p.x),p.z,p.flank
def block(name,s0,s1,w,z0,z1,fn,crown=.10,edge=.10,l0=0,l1=0,rd=.06,d=6):
    """a hood or a cab from s0 to s1, 2 w wide, its ends leaning in by l0 and l1 at the top; fn(p) paints it"""
    S=polysec([(w-.01,z0),(w,z0+.04),(w,z1-edge),(w-edge*.55,z1-edge*.2),(max(0,w-edge*1.6),z1+crown*.35),(0,z1+crown)]); t=lambda z: float(np.clip((z-z0)/(z1-z0),0,1.1))
    hull(S,lambda z:(X(s0)-l0*t(z),rd,d,0),lambda z:(X(s1)+l1*t(z),rd,d,0),fn,None,dx=.03,name=name)
def bx(s0,s1,*r,**k): return box(min(X(s0),X(s1)),max(X(s0),X(s1)),*r,**k)
def roofslab(s0,s1,w,z0,z1,col,cx=.4,cy=.22,top=None): trap(X(s1),X(s0),w,z0,z1,col,cx,cy,top); bx(s0+.02,s1-.02,-w+.02,w-.02,z0-.045,z0+.005,tuple(int(c*.5) for c in col),.6)
def chain(pts,col,d=.045): [rod((X(a[0]),a[1],a[2]),(X(b[0]),b[1],b[2]),d,col) for a,b in zip(pts[:-1],pts[1:])]
def walk(s0,s1,y,z0,zt,col,mid=True,step=1.35):
    """handrail along a walkway on both sides"""
    n=max(1,round((s1-s0)/step))
    for q in (-1,1): chain([(s0,q*y,zt),(s1,q*y,zt)],col); mid and chain([(s0,q*y,(z0+zt)/2),(s1,q*y,(z0+zt)/2)],col,.035); [chain([(s,q*y,z0),(s,q*y,zt)],col) for s in np.linspace(s0,s1,n+1)]
def endrail(s,z0,zt,col,w=1.34,i=.48,mid=True):
    for e in (1,-1):
        a=s if e>0 else L-s
        for q in (-1,1): chain([(a,q*w,z0),(a,q*w,zt),(a,q*i,zt),(a,q*i,z0)],col); mid and chain([(a,q*w,(z0+zt)/2),(a,q*i,(z0+zt)/2)],col,.035)
def lamps(p,ends_,spots,r=.11,rim=(60,62,64),off=(206,206,196),tail=None):
    """spots = [(ay, z)]: lamps on the outer end faces, the first of them is the one in the sheet, `tail` the red one"""
    s=L-p.x
    for e,se in ends_:
        g=(p.nx*e>.5); yy=p.y*e; ay=p.ay; m=np.abs(s-se)<.5
        for a,z in spots: q=g&m&(np.hypot(ay-a,p.z-z)<r+.03); p.put(q,rim,.3); p.put(g&m&(np.hypot(ay-a,p.z-z)<r),(232,232,222) if e>0 else off,.1)
        if tail: a,z=tail; p.put(g&m&(np.hypot(ay-a,p.z-z)<r),(168,40,36),.1)
        a,z=spots[0] if e>0 or not tail else tail; k=np.array((0,0,1) if e>0 else (1,0,1)); p.k[g&m&(np.hypot(ay-a,p.z-z)<.17)]=k; p.k[p.flank&(np.abs(s-se)<.24)&(np.abs(p.z-z)<.16)]=k*.55
def louv(p,q,c,pitch=.115,duty=.45,dark=.45,rim=None): rim is not None and p.put(q,rim); p.c[q&(np.mod(c,pitch)<pitch*duty)]*=dark
def frame(s0,s1,w,z0,z1,col,top=None): box(X(s1),X(s0),-w,w,z0,z1,col,.6,.02); box(X(s1)+.02,X(s0)-.02,-w+.02,w-.02,z1-.01,z1+.02,top or tuple(int(c*.9) for c in col),.8)
def beams(col,s=.45,z=(.62,1.24),w=1.36,plough=None,rect=True,stairs=None,yl=YEL,ss=1.0,reach=None):
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); b_=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); b_(s,s+.14,-w,w,*z,col,.6,.03); buffers(at(0),e,z=1.05,y=.875,rect=rect,col=BUF,reach=reach or s); hook(at(.10),e,1.02); hoses(at(s-.06),e,ys=(.28,.42),z0=.45,z1=1.0)
        if plough: b_(s-.04,s+.22,-1.24,1.24,.18,.56,plough[0],.5,.03); b_(s-.055,s+.0,-1.22,1.22,.18,.32,plough[1],.5)
        stairs and [b_(ss-.28,ss+.28,q*w-.05,q*w+.05,.34,z[1],tuple(int(c*.7) for c in col),.7) for q in (-1,1)]; stairs and steps(at(ss),w+.03,stairs,yl,.5)
def pane(p,q,a,a0,a1,z0,z1,col=None,r=.05): p.win(q,a,a0,a1,z0,z1,r,frame=.04,fcol=col or (40,42,44),lit=False)
def front_panes(p,g,w,z0,z1,n=2,col=None):
    """the windows over a hood: n panes across 2 w"""
    W=2*w/n
    for k in range(n): a=-w+k*W+.03; pane(p,g,p.y,a,a+W-.06,z0,z1,col)
def wheel(x,d): prim("cyl",(x,0,d/2),(.13,.13,1.5),(70,68,66),.6,axis="y"); [(prim("cyl",(x,q*.75,d/2),(d,d,.13),(112,106,99),.45,axis="y"),prim("cyl",(x,q*.80,d/2),(d*.62,d*.62,.10),(74,70,66),.7,axis="y")) for q in (-1,1)]
def axles(ss,d=1.0,y=1.12,col=(66,66,64)):
    for s in ss: wheel(X(s),d); [prim("box",(X(s),q*y,.52),(.46,.16,.34),col,.7,bev=.03) for q in (-1,1)]; [prim("cyl",(X(s+a),q*y,.80),(.18,.18,.30),(50,50,50),.7) for a in (-.42,.42) for q in (-1,1)]
# ---- four axles
def c714():
    NV=LIV!="cervenomodra"; RD=(204,58,42); BU=(38,78,164); G_=(170,172,166) if not NV else NAVY; cy=LIV=="cyklohracek"; PK,TE,OR=(228,70,140),(64,184,178),(240,142,40)
    def bands(p,z):
        if LIV=="najbrt2": p.put(z>0,SKY); p.put(z<2.36,WHITE); p.put(z<2.02,NAVY)
        elif cy: p.put(z>0,OR); p.put(z<2.72,PK); p.put(z<2.34,TE); p.put(z<1.90,(70,150,214))
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out)
            if LIV=="cervenomodra": p.put(z>0,BU); p.put((i<.34)|~fl,RD)
            if LIV=="najbrt1_2": p.put(z>0,SKY); p.put(fl&(z<1.62+.9*np.clip((i-.3)/5,0,1)),NAVY); p.put((i<.34)|~fl,(210,213,214)); p.put(z>3.12,(96,100,104))
            for c in np.arange(a+.45,b-.3,.62): louv(p,fl&(s>c)&(s<c+.44)&(z>1.95)&(z<2.95)&(np.abs(z-2.45)>.04),z)
            g=~fl&(i<.4); ay=p.ay
            if LIV=="cervenomodra": p.put(g&(z<2.72)&(z>1.85+.0*ay)&(z>2.05-.0)&(ay<.84)&(z>1.72+ay*.55),(222,222,214))
            if not cy or out>L/2: louv(p,g&(ay<.50)&(z>1.92)&(z<2.62),z,.10,rim=(208,210,206) if LIV!="najbrt2" else (200,206,212))
            if cy: [p.put(g&(np.hypot((p.y-q*.30)/.8,z-2.36)<.20),WHITE) for q in (-1,1)]; [p.put(g&(np.hypot(p.y-q*.25,z-2.32)<.085),(24,24,26)) for q in (-1,1)]; p.put(g&(np.abs(z-1.98-.35*p.y**2)<.05)&(ay<.52),(214,40,60) if out>L/2 else (24,24,26))
            lamps(p,[(1,a) if out==a else (-1,b)],[(.80,2.02)],.11,tail=(.80,1.76)); q=g&rr(ay,z,-.01,.30,2.80,3.06,.04); p.put(q,BK,.3); p.put(g&(np.hypot(ay-.14,z-2.93)<.095),(226,228,220),.1); not cy and cdlogo(p,g,p.y*(1 if out==a else -1),z,-.86,2.80,.24,WHITE if LIV!="najbrt1_2" else NAVY); p.weather(3.2,light=0,dirt=.9)
        return f
    frame(.50,L-.50,1.44,.98,1.50,G_,(150,150,146) if not NV else (84,92,112)); block("h1",1.14,4.36,1.04,1.50,3.20,hood(1.14,4.36,1.14),crown=.05); block("h2",6.42,13.24,1.04,1.50,3.20,hood(6.42,13.24,13.24),crown=.05)
    CB=RD if LIV=="cervenomodra" else (OR if cy else SKY); CT={"cervenomodra":RD,"najbrt2":NAVY,"najbrt1_2":NAVY,"cyklohracek":PK}[LIV]; RF={"cervenomodra":(190,60,48),"najbrt2":NAVY,"najbrt1_2":(150,154,156),"cyklohracek":(214,48,72)}[LIV]
    def cab(p):
        s,u,z,fl=coord(p); p.put(z>0,CB); bands(p,z); LIV=="najbrt1_2" and p.put(fl&(z<2.1),NAVY); p.put(z>2.98,CT); [pane(p,fl,s,a,b,3.06,3.80) for a,b in ((4.54,4.98),(5.14,5.66),(5.80,6.26))]; front_panes(p,~fl&(z>3.2),1.26,3.30,3.82,3); d=fl&rr(s,z,5.70,6.34,1.56,3.86,.04); p.seam(d&~rr(s,z,5.73,6.31,1.59,3.83,.03),.55); louv(p,fl&(s>4.6)&(s<5.5)&(z>1.66)&(z<2.0),z,.09); cdlogo(p,fl,u,z,np.where(p.y>0,4.75,L-5.55),2.52,.30,WHITE); q=fl&rr(s,z,4.72,5.58,2.20,2.42,.02); LIV=="cervenomodra" and p.put(q,(38,86,160)); p.word(q,s,4.78,5.52,2.23,2.39,WHITE,size=.06,much=.42); p.weather(3.9,light=0,dirt=.7)
    block("cab",4.36,6.42,1.42,1.50,3.98,cab,crown=.03,l0=.10,l1=.10); roofslab(3.90,6.90,1.50,3.99,4.20,RF); prim("cyl",(X(6.78),.52,3.78),(.22,.22,1.15),(40,40,40),.6); bx(4.9,5.6,-.25,.25,4.2,4.30,RF); horn(X(5.3),.5,4.32,1)
    for s in (3.44,11.10): lbogie(X(s),2.4,d=1.0,frame=(124,122,112) if not NV else (76,77,76),beam=(.52,.84),y=1.08)
    bx(5.6,8.9,-1.20,1.20,.42,.98,(96,98,94) if not NV else (58,60,62),.7,.06); beams(G_,plough=((70,72,72) if not NV else NAVY,YEL),stairs=(.42,.70,.98),s=.50); walk(1.0,4.2,1.40,1.5,2.60,RA); walk(6.6,13.2,1.40,1.5,2.60,RA); endrail(.58,1.50,2.60,RA); [bx(a,a+.9,-.4,.4,3.24,3.32,(60,62,64),.7,.03) for a in (1.8,7.8,9.6,11.4)]
def c743():
    def bands(p,z): p.put(z>0,SKY); p.put(z<1.90,(224,228,230)); p.put(z>2.95,NAVY)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z)
            if b-a>3: louv(p,fl&(((s>9.0)&(s<10.3)))&(z>1.95)&(z<3.15),s,.10); [p.seam(fl&(np.abs(s-c)<.016)&(z<3.1),.6) for c in np.arange(a+.9,b,.95)]
            else: louv(p,fl&(s>a+.25)&(s<b-.15)&(z>1.62)&(z<1.88),s,.10)
            g=~fl&(np.abs(s-out)<.4); louv(p,g&(p.ay<.7)&(z>1.62)&(z<1.88),p.y,.10) if b-a<3 else None; p.seam(g&(np.abs(p.ay-.5)<.014)&(z<2.95),.6); q=g&(np.hypot(p.y,z-3.12)<.17); p.put(q,(40,42,46),.3); p.put(g&(np.hypot(p.y,z-3.12)<.12),(226,228,220),.1); p.weather(3.3,light=.03,dirt=.7)
        return f
    frame(.52,L-.52,1.44,.98,1.55,NAVY,(86,94,114)); block("h1",.95,2.15,1.05,1.55,3.25,hood(.95,2.15,.95),crown=.10,edge=.22); block("h2",5.05,13.35,1.05,1.55,3.25,hood(5.05,13.35,13.35),crown=.10,edge=.22)
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); p.put(z>2.78,NAVY); wf=(196,202,206); [pane(p,fl,s+(z-3.0)*q,a,b,2.98,3.92,wf) for a,b,q in ((3.34,4.00,-.0),(4.16,4.86,.0))]; q=fl&(s>2.15)&(s<2.95)&(z>1.6)&(z<3.95); p.put(q,(30,34,46)); p.put(q&(s>2.5)&(s<2.56),wf); front_panes(p,~fl&(z>3.2),1.25,3.36,3.90,2); cdlogo(p,fl,u,z,np.where(p.y>0,3.15,L-4.85),2.18,.42,WHITE); [p.word(fl&(p.y*h>0),u,a,a+.95,2.24,2.48,WHITE,size=.08) for h,a in ((1,3.95),(-1,L-4.05))]; p.word(fl,s,3.2,4.9,1.62,1.82,(60,70,110),size=.06,much=.46); p.weather(3.9,light=0,dirt=.6)
    block("cab",2.15,5.05,1.43,1.55,4.05,cab,crown=.03,l0=.12,l1=.30); roofslab(1.95,5.05,1.50,4.05,4.28,NAVY,cx=.5); prim("cyl",(X(6.9),0,3.75),(.34,.34,.95),(176,180,182),.35); horn(X(3.4),.5,4.40,1); [bx(a,a+1.6,-.6,.6,3.32,3.42,(36,52,104),.6,.03) for a in (7.6,9.6,11.5)]; [prim("cyl",(X(.98),q*.0,3.2),(.1,.1,.1),BK,.5) for q in ()]
    for s in (3.76,10.46): lbogie(X(s),2.4,d=1.0,frame=(112,104,92),beam=(.52,.84),y=1.08)
    bx(5.9,8.3,-1.20,1.20,.40,.98,(60,62,64),.7,.05); [prim("cyl",(X(7.1),q*1.24,.86),(2.6,.34,.34),(150,154,156),.4,axis="x") for q in (-1,1)]
    def lp(p): s,u,z,fl=coord(p); p.put(z>0,NAVY); lamps(p,[(1,.46),(-1,L-.46)],[(.95,1.44)],.13)
    for a,b in ((.46,.75),(L-.75,L-.46)): block(f"lp{a:.1f}",a,b,1.16,1.20,1.68,lp,crown=0,edge=.03)
    beams(NAVY,plough=(NAVY,YEL),stairs=(.42,.70,.98),s=.50); walk(5.2,13.2,1.40,1.55,2.62,RA); walk(.95,1.9,1.40,1.55,2.62,RA); endrail(.60,1.55,2.70,RA)
def c740():
    G=(44,158,126); W_=(226,228,222); ZB=1.60
    def side(p,z): p.put(z>0,G); p.put(z<2.10,W_); p.put((z>2.28)&(z<2.48),W_); p.put(z>3.30,(214,216,210)); p.put(z>3.66,(168,170,166))
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); side(p,z); g=~fl&(np.abs(s-out)<.4); t=z-p.ay*1.45; p.put(g,W_); p.put(g&(t>2.36),G); p.put(g&(t>1.62)&(t<2.02),G); p.put(g&(z>3.72),(168,170,166))
            for c in (np.arange(5.3,9.0,.50) if b-a>3 else (a+.35,)): louv(p,fl&(s>c)&(s<c+.34)&(z>2.62)&(z<3.14),z,.10)
            if b-a>3:
                q=fl&(s>10.1)&(s<11.9)&(z>2.02)&(z<3.2); k=(z>2.02)&(z<2.75-.62*np.abs(s-11.0)); p.put(q,G); p.put(q&k,W_); louv(p,q,z,.12,dark=.62); p.word(fl,s,12.2,12.7,3.36,3.58,BK,size=.07,much=.5)
            lamps(p,[(1,a) if out==a else (-1,b)],[(.80,2.18)],.11,tail=(.80,1.90)); q=g&rr(p.ay,z,-.01,.27,3.28,3.56,.04); p.put(q,BK,.3); p.put(g&(np.hypot(p.ay-.13,z-3.42)<.095),(226,228,220),.1); p.weather(3.6,light=0,dirt=1.1)
        return f
    def cab(p):
        s,u,z,fl=coord(p); p.put(z>0,G); [pane(p,fl,s,a,b,2.62,3.42) for a,b in ((2.50,2.96),(3.22,3.64),(3.68,4.10),(4.14,4.40))]; d=fl&rr(s,z,2.42,3.04,1.66,3.50,.04); p.seam(d&~rr(s,z,2.45,3.01,1.69,3.47,.03),.5); louv(p,fl&(s>3.2)&(s<4.4)&(z>1.7)&(z<2.4),z,.14,dark=.8); q=fl&rr(s,z,3.35,4.0,2.12,2.30,.02); p.put(q,(176,40,44)); p.weather(3.4,light=0,dirt=1)
    frame(.45,L-.45,1.44,1.06,1.60,BK,(70,72,72)); block("h1",.98,2.36,1.04,1.60,3.72,hood(.98,2.36,.98),crown=.06,edge=.34); block("h2",4.48,12.72,1.04,1.60,3.72,hood(4.48,12.72,12.72),crown=.06,edge=.34); block("cab",2.36,4.48,1.42,1.60,3.62,cab,crown=.02)
    trap(X(4.56),X(2.24),1.56,3.60,3.96,(150,160,150),.12,.75,(160,166,158)); bx(5.6,7.4,-.55,.55,3.76,3.90,(176,178,174),.6,.05); trap(X(12.1),X(9.9),1.12,3.56,4.02,(186,188,182),.10,.34); bx(10.1,11.9,-.72,.72,4.01,4.05,(60,62,62),.7); horn(X(3.6),.4,4.05,1); horn(X(3.6),-.4,4.05,1)
    for s in (3.45,10.15): lbogie(X(s),2.4,d=1.0,frame=(140,142,140),beam=(.52,.84),y=1.08)
    bx(5.5,8.1,-1.20,1.20,.36,.98,(146,148,146),.7,.10); [prim("cyl",(X(6.9),q*1.2,1.12),(2.2,.30,.30),(54,56,56),.5,axis="x") for q in (-1,1)]; Y_=(222,176,40); beams(BK,plough=(BK,(206,168,40)),stairs=(.40,.68,.96),s=.50,yl=Y_); walk(4.7,12.6,1.40,1.6,2.66,Y_); endrail(.56,1.6,2.72,Y_)
def c730():
    P_=(150,108,182); Y_=(242,200,64); K_=(36,34,40); ZB=(2.66,2.94)
    def bands(p,z): p.put(z>0,Y_); p.put(z<ZB[1],K_); p.put(z<ZB[0],P_)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); g=~fl&(np.abs(s-out)<.4)
            if b-a>3:
                q=fl&(s>7.0)&(s<10.9)&(z>1.90)&(z<2.52); p.put(q,Y_); [regiojet_word(p,q&(p.y*h>0),u,z,v,2.02,.36) for h,v in ((1,7.4),(-1,L-10.4))]; louv(p,fl&(((s>5.6)&(s<6.4))|((s>11.3)&(s<12.7)))&(z>1.72)&(z<2.6),z,.11)
            else: louv(p,fl&(s>a+.5)&(s<b-.15)&(z>1.72)&(z<2.6),z,.11)
            louv(p,g&(p.ay>.18)&(p.ay<.72)&(z>2.1)&(z<2.95),z,.10); p.put(g&(p.ay<.42)&(z<2.05),BK); lamps(p,[(1,a) if out==a else (-1,b)],[(.88,1.84)],.12,tail=(.88,2.12)); zt=z>0; h=3.32 if b-a>3 else 3.02; q=g&rr(p.ay,z,-.01,.28,h-.26,h,.04); p.put(q,P_,.3); p.put(g&(np.hypot(p.ay-.13,z-h+.13)<.09),(226,228,220),.1); p.weather(3.3,light=.03,dirt=.8)
        return f
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); [pane(p,fl,s,a,b,3.08,3.78) for a,b in ((2.72,3.12),(3.36,3.80),(4.00,4.44))]; front_panes(p,~fl&(z>3.2),1.08,3.28 if 1 else 3.2,3.80,2); d=fl&rr(s,z,3.28,3.90,1.66,3.84,.04); p.seam(d&~rr(s,z,3.31,3.87,1.69,3.81,.03),.55); p.put(fl&rr(s,z,2.7,3.2,2.3,2.5,.02),(200,50,58)); p.weather(3.7,light=.03,dirt=.6)
    frame(.50,L-.50,1.44,.94,1.60,P_,(70,66,80)); block("h1",1.0,2.56,1.08,1.60,3.12,hood(1.0,2.56,1.0),crown=.05); block("h2",4.6,13.06,1.08,1.60,3.42,hood(4.6,13.06,13.06),crown=.05); block("cab",2.56,4.60,1.30,1.60,3.92,cab,crown=.02,l0=.16,l1=.10)
    roofslab(2.42,4.66,1.38,3.94,4.18,(168,128,196),cx=.35); bx(4.62,5.50,-.70,.70,3.40,4.10,P_,.5,.05); [bx(a,b,-.82,.82,3.44,3.72,(226,186,62),.6,.04) for a,b in ((9.95,11.15),(11.8,12.85))]; horn(X(3.2),.45,4.28,1)
    for s in (3.54,10.60): lbogie(X(s),2.4,d=1.0,frame=(64,62,70),beam=(.52,.84),y=1.08)
    bx(5.7,8.5,-1.20,1.20,.42,.94,(62,60,68),.7,.06); beams(P_,plough=((74,74,78),YEL),stairs=(.40,.66,.92),s=.50); walk(4.8,13.0,1.40,1.6,2.66,K_); walk(1.1,2.4,1.40,1.6,2.66,K_); endrail(.58,1.6,2.70,K_)
# ---- two axles
def c708():
    OR=(222,72,44); BU=(44,92,172); G_=(186,186,178)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); p.put(z>0,BU); g=~fl&(np.abs(s-out)<.5); p.put(g|(np.abs(s-out)<.34),OR); [louv(p,fl&(s>c)&(s<c+.42)&(z>1.9)&(z<2.8),z,.11) for c in np.arange(a+.5,b-.3,.58)]; louv(p,g&(p.ay<.46)&(z>1.7)&(z<2.7),z,.10,rim=(206,208,206)); lamps(p,[(1,a) if out==a else (-1,b)],[(.80,1.98)],.11,tail=(.80,1.72)); p.weather(3.0,light=0,dirt=.8)
        return f
    def cab(p):
        s,u,z,fl=coord(p); p.put(z>0,OR); [pane(p,fl,s,a,b,3.02,3.88) for a,b in ((5.10,5.56),(5.72,6.42),(6.56,7.24))]; front_panes(p,~fl&(z>3.0),1.28,3.14,3.88,2); d=fl&rr(s,z,5.02,5.64,1.42,3.94,.04); p.seam(d&~rr(s,z,5.05,5.61,1.45,3.91,.03),.5); louv(p,fl&(s>5.9)&(s<7.2)&(z>1.46)&(z<1.74),s,.10); q=fl&rr(s,z,6.1,6.95,2.12,2.34,.02); p.put(q,(40,90,166)); p.word(q,s,6.15,6.9,2.15,2.31,WHITE,size=.06,much=.42); p.weather(4.0,light=0,dirt=.6)
    frame(.44,L-.44,1.46,.86,1.35,G_,(160,160,154)); block("h1",.62,4.95,1.02,1.35,3.0,hood(.62,4.95,.62),crown=.05); block("h2",7.45,8.82,1.02,1.35,2.92,hood(7.45,8.82,8.82),crown=.05); block("cab",4.95,7.45,1.45,1.35,4.02,cab,crown=.02,l0=.12,l1=.12); roofslab(4.62,7.78,1.52,4.02,4.26,(206,70,46)); prim("cyl",(X(4.72),-.62,3.75),(.20,.20,1.5),BK,.6); horn(X(6.0),.4,4.34,1); [bx(a,a+.9,-.4,.4,3.04,3.12,(40,70,130),.7,.03) for a in (1.5,2.9)]
    axles((2.75,6.70),y=1.16,col=(150,150,142)); bx(3.5,5.95,-1.24,1.24,.36,.90,(176,176,168),.7,.05); beams(G_,plough=((200,164,44),BK),stairs=(.42,.72,1.0),s=.44,z=(.56,1.35),ss=1.05); walk(.9,4.8,1.40,1.35,2.40,RA,step=1.3); walk(7.6,8.75,1.40,1.35,2.40,RA); endrail(.52,1.35,2.40,RA)
def c704():
    R_=(150,34,54); NB=LIV!="cervenokremova"; F_={"cervenokremova":(74,76,76),"najbrt2":NAVY,"najbrt1_2":(60,63,66)}[LIV]; GR=(210,213,214)
    def bands(p,z,s=None):
        if LIV=="cervenokremova": p.put(z>0,R_); p.put((z>1.64)&(z<2.33),CR)
        elif LIV=="najbrt2": p.put(z>0,SKY); p.put(z<1.72,WHITE); p.put(z>2.52,NAVY)
        else: p.put(z>0,GR)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out); g=~fl&(i<.4)
            if LIV=="najbrt1_2" and b-a>2: t=1.42+1.2*np.clip((i-.45)/2.6,0,1); p.put(fl&(i>.45)&(z<2.45),SKY); p.put(fl&(i>.45)&(z<t),NAVY)
            [louv(p,fl&(s>c)&(s<c+.36)&(z>1.62)&(z<2.36),z,.095,dark=.55) for c in np.arange(a+.18,b-.3,.56)]; louv(p,g&(p.ay<.55)&(z>1.62)&(z<2.36),z,.095); lamps(p,[(1,a) if out==a else (-1,b)],[(.78,1.55)],.11,off=(168,40,36)); p.put(g&(np.hypot(p.y,z-2.52)<.09),(226,228,220),.1); p.weather(2.6,light=0,dirt=.9)
        return f
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); [pane(p,fl,s,a,b,2.50,3.43,CR if not NB else (180,188,194)) for a,b in ((3.91,4.37),(4.53,4.97),(5.05,5.51))]; front_panes(p,~fl&(z>2.7),1.24,2.80,3.42,3); d=fl&rr(s,z,3.85,4.43,1.38,3.48,.04); p.seam(d&~rr(s,z,3.88,4.40,1.41,3.45,.03),.5); q=fl&rr(s,z,4.66,5.48,1.74,1.96,.02); p.put(q,(184,34,42)); p.word(q,s,4.72,5.42,1.77,1.93,WHITE,size=.06,much=.42); cdlogo(p,fl,u,z,np.where(p.y>0,4.90,L-5.25),2.06,.20,NAVY if LIV!="najbrt2" else WHITE); p.weather(3.5,light=0,dirt=.7)
    frame(.44,L-.44,1.40,.80,1.32,F_,tuple(int(c*.85+20) for c in F_)); block("h1",.58,3.81,.98,1.32,2.66,hood(.58,3.81,.58),crown=.05); block("h2",5.61,6.92,.98,1.32,2.66,hood(5.61,6.92,6.92),crown=.05); block("cab",3.81,5.61,1.38,1.32,3.52,cab,crown=.02); rf={"cervenokremova":(170,160,156),"najbrt2":NAVY,"najbrt1_2":(168,172,175)}[LIV]; roofslab(3.36,6.06,1.46,3.53,3.78,rf); horn(X(4.4),.4,3.90,1)
    axles((2.24,5.38)); bx(3.0,4.2,-1.18,1.18,.44,.80,(70,72,72),.7,.04); beams(F_,plough=(F_ if NB else (92,92,90),YEL),stairs=(.44,.72,1.0),s=.44,z=(.50,1.32),w=1.34,ss=.78); walk(.9,2.9,1.34,1.32,2.38,RA,mid=False,step=1); endrail(.50,1.32,2.30,RA,w=1.28)
def c794():
    def bands(p,z): p.put(z>0,SKY); p.put(z<1.78,(226,229,230)); p.put((z>2.40)&(z<2.57),(226,229,230)); p.put(z>=2.57,NAVY)
    def hood(p):
        s,u,z,fl=coord(p); bands(p,z); g=~fl&(s<1.2); [p.put(fl&(s>a)&(s<a+.58)&(z>1.42)&(z<2.42),(196,48,48)) for a in (1.30,1.95)]; louv(p,fl&(s>1.3)&(s<2.53)&(z>1.42)&(z<2.42),z,.20,.18,.75); louv(p,fl&(s>3.05)&(s<3.45)&(z>1.55)&(z<2.1),z,.09); p.put(g&(p.ay<.56)&(z>1.45)&(z<2.5),(34,36,38)); louv(p,g&(p.ay<.56)&(z>1.45)&(z<2.5),p.y,.09,dark=.6); lamps(p,[(1,.62)],[(.84,1.60)],.13); p.put(g&(np.hypot(p.y,z-2.70)<.13),(40,42,44),.3); p.put(g&(np.hypot(p.y,z-2.70)<.10),(226,228,220),.1); p.weather(2.9,light=.03,dirt=.7)
    def nose(p): s,u,z,fl=coord(p); bands(p,z); g=~fl&(s>7); cdlogo(p,g,-p.y,z,-.72,2.04,.22,WHITE); p.seam(g&(np.abs(p.ay-.45)<.012)&(z<2.5),.6); lamps(p,[(-1,7.36)],[(.84,1.60)],.13); p.put(g&(np.hypot(p.y,z-2.72)<.13),(40,42,44),.3); p.put(g&(np.hypot(p.y,z-2.72)<.10),(200,202,196),.1); p.weather(2.9,light=.03,dirt=.7)
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); wf=(214,218,220); [pane(p,fl,s,a,b,2.66,3.46,wf) for a,b in ((4.52,5.10),(5.14,5.66),(5.94,6.38))]; front_panes(p,~fl&(z>2.8),1.22,2.94,3.46,2); d=fl&rr(s,z,5.84,6.48,1.32,3.52,.04); p.seam(d&~rr(s,z,5.87,6.45,1.35,3.49,.03),.5); [p.put(fl&(np.abs(s-c)<.03)&(z>1.5)&(z<2.9),wf) for c in (5.78,6.52)]; cdlogo(p,fl,u,z,np.where(p.y>0,4.45,L-5.7),2.08,.24,WHITE); [p.word(fl&(p.y*h>0),u,a,a+.75,2.10,2.26,WHITE,size=.06) for h,a in ((1,4.92),(-1,L-5.22))]; p.word(fl,s,4.5,5.7,1.48,1.62,(50,56,80),size=.05,much=.46); p.weather(3.5,light=0,dirt=.6)
    frame(.46,L-.46,1.42,.72,1.27,NAVY,(74,84,112)); block("h1",.62,4.36,1.08,1.27,2.82,hood,crown=.10,edge=.18); block("nose",6.56,7.36,1.08,1.27,2.82,nose,crown=.10,edge=.18,rd=.14,d=3.5); block("cab",4.36,6.60,1.42,1.27,3.56,cab,crown=.02,l1=.10); roofslab(4.10,7.02,1.50,3.57,3.80,(58,76,128),cx=.45); prim("cyl",(X(3.9),.3,3.15),(.20,.20,.8),(180,184,186),.35); horn(X(6.2),.35,3.95,-1); [bx(a,a+1.1,-.5,.5,2.90,2.97,(36,48,92),.7,.02) for a in (1.0,2.4)]
    axles((2.20,5.70),y=1.14,col=(104,92,80)); bx(3.0,4.9,-1.20,1.20,.40,.74,(50,60,100),.7,.04); beams(NAVY,plough=(NAVY,(226,186,70)),stairs=(.40,.66,.94),s=.46,z=(.40,1.27),w=1.36,ss=1.0); endrail(.56,1.27,2.1,(226,229,230),i=1.30,mid=False); walk(.9,4.0,1.0,2.9,3.06,RA,mid=False,step=3)
def c799():
    OB=LIV=="oranzovomodra"; B_=(224,82,34) if OB else SKY; F_=(66,70,74) if OB else NAVY; RF=(92,166,222) if OB else NAVY
    def bands(p,z): p.put(z>0,B_); OB or p.put(z<1.50,WHITE)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out); g=~fl&(i<.4); OB and p.put(g&(z>1.24)|fl&(i<.30),(216,212,186)); louv(p,fl&(i>.14 if not OB else i>.34)&(i<.86)&(z>1.26)&(z<1.76),z,.09,dark=.5); lamps(p,[(1,a) if out==a else (-1,b)],[(.54,1.56)],.115,tail=(.24,1.56)); p.weather(2.0,light=0,dirt=.8)
        return f
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); OB or p.put(z>2.30,NAVY); fc=(44,46,48) if OB else (190,198,204); pane(p,fl,s,2.30,3.28,2.32,3.05,fc); pane(p,fl,s,3.44,3.98,2.32,3.05,fc); front_panes(p,~fl&(z>2.2),1.22,2.34,3.06,3,fc); d=fl&rr(s,z,3.36,4.06,1.22,3.10,.05); p.seam(d&~rr(s,z,3.39,4.03,1.25,3.07,.04),.5); q=fl&rr(s,z,2.38,3.18,1.86,2.08,.04); p.put(q,WHITE); p.word(q,s,2.44,3.12,1.89,2.05,(176,40,40),size=.06,much=.45); p.weather(3.1,light=0,dirt=.7)
    frame(.50,L-.50,1.36,.78,1.17,F_,tuple(int(c*.9+14) for c in F_)); block("h1",1.0,2.24,1.02,1.17,1.94,hood(1.0,2.24,1.0),crown=.05); block("h2",4.10,6.24,1.02,1.17,1.94,hood(4.10,6.24,6.24),crown=.05); bx(1.72,2.3,-.92,.92,1.94,2.12,B_,.6,.04); bx(4.05,4.9,-.92,.92,1.94,2.12,B_,.6,.04); block("cab",2.20,4.18,1.34,1.17,3.12,cab,crown=.02); roofslab(1.62,4.76,1.46,3.13,3.44,RF,cx=.62,cy=.20); horn(X(3.1),.3,3.52,1)
    axles((2.18,4.84),d=.95,y=1.10,col=(54,56,56)); bx(2.9,4.1,-1.05,1.05,.36,.76,(52,54,56),.7,.03); beams(F_,plough=(F_ if not OB else (200,168,44),YEL if not OB else BK),stairs=(.42,.68,.92),s=.48,z=(.44,1.17),w=1.30,ss=.86,rect=False); endrail(.60,1.17,1.72,(120,124,126),w=1.26,i=.95,mid=False); [chain([(3.38,q*1.36,.40),(3.38,q*1.36,1.2)],(60,62,62)) for q in (-1,1)]; [steps(X(3.70),1.34,(.42,.68,.92),(120,124,120),.44)]
def c703():
    R_=(150,42,56); G_=(82,96,110); W_=(222,222,220)
    def bands(p,z): p.put(z>0,R_); p.put((z>1.94)&(z<2.08),W_)
    def hood(p): s,u,z,fl=coord(p); bands(p,z); g=~fl&(s<1.6); [louv(p,fl&(s>c)&(s<c+.28)&((z>2.3)&(z<2.6)|(z>1.5)&(z<1.76)),z,.08) for c in np.arange(1.42,4.2,.52)]; louv(p,g&(p.ay<.30)&(z>1.9)&(z<2.7),z,.09); lamps(p,[(1,1.18)],[(.58,1.62)],.12); p.put(g&(np.hypot(p.y,z-2.80)<.09),(226,228,220),.1); p.weather(2.9,light=0,dirt=.7)
    def cab(p):
        s,u,z,fl=coord(p); bands(p,z); pane(p,fl,s,5.20,5.76,2.18,2.88,(206,208,206)); pane(p,fl,s,5.78,6.34,2.18,2.88,(206,208,206)); pane(p,fl,s,4.60,4.78,2.18,2.88); front_panes(p,~fl&(s<5)&(p.ay>.78),1.24,2.2,2.86,2); front_panes(p,~fl&(s>5),1.16,2.2,2.86,2,(206,208,206)); lamps(p,[(-1,6.44)],[(.92,1.55)],.11); p.word(fl,s,5.0,6.2,1.66,1.80,W_,size=.05,much=.45); p.weather(3.1,light=0,dirt=.6)
    frame(.46,L-.46,1.38,.86,1.24,G_); block("h1",1.18,4.50,.74,1.24,2.84,hood,crown=.06); block("cab",4.50,6.44,1.36,1.24,3.10,cab,crown=.10,edge=.14,l1=.06); prim("cyl",(X(4.30),0,3.10),(.24,.24,.55),(190,194,194),.4); bx(5.2,5.6,-.2,.2,3.18,3.28,(70,72,74)); rod((X(1.2),-.70,2.98),(X(4.3),-.70,2.98),.05,(60,50,54)); rod((X(1.2),.70,2.98),(X(4.3),.70,2.98),.05,(60,50,54))
    def fr(p): s,u,z,fl=coord(p); p.put(z>0,G_); regiojet_word(p,fl,u,z,np.where(p.y>0,2.9,L-4.9),.96,.20,W_,W_)
    block("fr",1.3,L-1.3,1.395,.90,1.23,fr,crown=0,edge=.02)
    def ch(p): s,u,z,fl=coord(p); p.put(z>0,G_); g=~fl; p.put(g,W_); p.put(g&(np.mod(p.ay+z*.9,.44)<.22),(196,46,50))
    for a,b in ((.48,1.12),(L-1.12,L-.48)): block(f"c{a:.1f}",a,b,1.36,.42,1.25,ch,crown=0,edge=.02)
    axles((2.35,5.25),y=1.10,col=(58,64,72)); bx(3.2,4.4,-1.10,1.10,.48,.86,(76,88,100),.7,.03); beams(G_,stairs=(.40,.68,.96),s=.44,z=(1.14,1.24),w=1.34,yl=(120,128,136),ss=.84,rect=False); endrail(.56,1.24,2.0,(70,76,84),i=.85,mid=False)
if __name__=="__main__": show({"714":c714,"743_2":c743,"740":c740,"730":c730,"708":c708,"704":c704,"794":c794,"799":c799,"703":c703}[N],L)

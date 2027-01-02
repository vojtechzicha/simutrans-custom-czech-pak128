# Diesels with hoods and a cab between them, each a list of blocks: ČD 714 (14.24 m, solved on photographs, see there), 743.2 (14.22 m, solved on "RD
# 250720 stanice Děčín hlavní nádraží, lokomotiva 743 204" and "CD 743 204 Decin 10 23"), 704 (7.50 m, "Rakovník, nádraží, lokomotiva řady 704"), 794
# (7.94 m, "Lokomotiva 794 010 - 9 obr.01 / 04"), 799 (7.24 m, "Lokomotiva 799", "Lokomotiva 799 035-1"); RegioJet 703 (7.22 m, "703 602 Smichov",
# "RegioJet 703 602-3"), 730 (13.98 m, "RJP 730 625-1 Praha-Malešice"), 740 (13.60 m, "20230326 Regiojet 740832", "740 832 Smichov"); MBM 708 (9.45 m,
# "CD 708 002"), all Wikimedia Commons; the lengths of hoods and cabs of the 730, 740 and 708 as measured for the sheets of 2026.
# s = metres from the front buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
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
def prism(name,plan,z0,z1,fn,lean=None):
    """upright walls over a plan [(s, y), ...] that `fn` paints one after the other: p.w = number of the wall (from the plan's point of that number to the
    next), p.u = metres from its left end as it is seen from outside, p.l = its length; lean(z) = a factor on y"""
    P=[(L-a,b) for a,b in plan]; n=len(P); cc=sum(P[k][0]*P[(k+1)%n][1]-P[(k+1)%n][0]*P[k][1] for k in range(n))>0
    for k in range(n):
        A,B=(P[k],P[(k+1)%n]) if cc else (P[(k+1)%n],P[k]); l=float(np.hypot(B[0]-A[0],B[1]-A[1])); t=np.linspace(0,1,int(l/.02)+2); z=np.linspace(z0,z1,int((z1-z0)/.02)+2); T,Z=np.meshgrid(t,z)
        XX=A[0]+(B[0]-A[0])*T; Y=A[1]+(B[1]-A[1])*T; o=np.ones_like(T); p=Paint(XX,Y,Z,o*(B[1]-A[1])/l,o*(A[0]-B[0])/l); p.w,p.u,p.l=k,T*l,l; fn(p); Y=Y*lean(Z) if lean else Y
        nr,nc=XX.shape; i=np.arange(nr*nc).reshape(nr,nc); Q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); mesh(f"{name}{k}",np.c_[XX.ravel(),Y.ravel(),Z.ravel()],Q,(p.k if MASK else p.c).reshape(-1,3),p.r.ravel())
def c714():
    """Solved on both sides: "20190118-České-dráhy-714 214-4" (long hood at the left) and "Lokomotiva 714 v HK" (714.205, short hood at the left): the walls of
    the cab run from 4.30 to 6.43 m on the right and from 4.78 to 6.95 m on the left, each with its door on a slanted corner, diagonally opposite. Paints
    after these, 714.017 ("Hlavní nádraží, lokomotiva 714 (2)"), 714.228 (Praha-Smíchov), 714.202 (Vrané, Najbrt 2), 714.222 and 714.023 (Najbrt 1.2), 714.217
    (two pictures of the Cyklohráček, either end)."""
    RB=LIV=="cervenomodra"; N2=LIV=="najbrt2"; N1=LIV=="najbrt1_2"; CY=LIV=="cyklohracek"; RD=(206,56,42); BU=(44,80,160); GW=(214,214,206); PK,TE,OR,BL=(228,62,136),(64,184,172),(242,142,40),(84,164,222); SP=(40,62,128)
    G_={"cervenomodra":(128,124,110),"najbrt2":(36,52,112),"najbrt1_2":(66,63,57),"cyklohracek":(36,50,98)}[LIV]; NO={"cervenomodra":"714 017-1","najbrt2":"714 202-9","najbrt1_2":"714 222-7","cyklohracek":"714 217-7"}[LIV]; RL=(184,188,186) if not CY else (226,224,210)
    def bands(p,white=True):
        z=p.z
        if N2: p.put(z>0,SKY); p.put(z>3.03,NAVY); p.put((z>2.87)&(z<=3.03)|(z<1.80),WHITE)
        if CY: p.put(z>0,OR); p.put(z<2.76,PK); p.put(z<2.42,TE); p.put(z<2.08,(232,232,220) if white else BL); p.put(z<1.72,BL)
    # the louvred leaves of the long hood, place in metres from the front buffers, (foot, top) of every strip, for either side
    F_,SP_,HA=[(1.69,2.97)],[(1.69,2.33),(2.73,2.97)],[(1.69,2.24),(2.38,2.92)]
    LG={-1:[(L-1.55,.34,F_),(L-2.06,.33,SP_),(L-2.54,.33,F_),(L-3.03,.32,SP_),(L-3.70,.29,HA),(L-4.24,.35,F_),(L-5.38,.34,HA),(L-5.91,.35,SP_),(L-6.89,.83,[(1.62,2.25)]),(L-6.72,.25,[(2.45,2.75)])],
        1:[(7.58,.33,HA),(8.10,.34,SP_),(8.60,.33,SP_),(9.11,.32,SP_),(9.74,.34,HA),(10.23,.33,F_),(11.33,.30,F_),(11.78,.34,SP_),(12.25,.74,[(1.62,2.20)])]}
    SM={-1:[(2.20,.52,[(1.60,2.10)])],1:[]}; DO={-1:[1.60,2.05,2.85,3.28,3.72],1:[1.67,2.21,2.64,3.13,3.62,4.11]}
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); long_=out>L/2; i=np.abs(s-out); ay=p.ay; bands(p,not long_); yy=p.y*(1 if out==a else -1); g=~fl&(i<.4)
            if RB: p.put(z>0,BU); p.put((i<.30)|~fl,RD)
            if N1: p.put(z>0,SKY); p.put(fl&(i<(2.0 if not long_ else 1.65)+.28*(3.14-z)),SP); p.put((i<.30+.28*(3.14-z))|~fl,GW); p.put(z>3.12,(150,150,144))
            for sd,T in (LG if long_ else SM).items():
                q=fl&(p.sg==sd)
                for a_,w_,rows in T: p.seam(q&((np.abs(s-a_+.07)<.012)|(np.abs(s-a_-w_-.07)<.012))&(z<3.04)&(z>1.58),.55); [louv(p,q&(s>a_)&(s<a_+w_)&(z>z0)&(z<z1),z,.10,.62,.34) for z0,z1 in rows]
                not long_ and [p.seam(q&(np.abs(s-c)<.014)&(z<3.04)&(z>1.58),.5) for c in DO[sd]]
            p.seam(fl&(np.abs(z-3.05)<.012),.6)
            if RB: k=ay/1.0; p.put(g&(z<2.44+.30*k)&(z>1.66+.42*k)&(ay<.95),(226,226,220))
            if long_:
                q=g&(ay<.52)&(z>1.78)&(z<2.62); louv(p,q,z,.12,.5,.5 if not RB else .42,rim={"cervenomodra":(212,212,206),"najbrt1_2":(206,164,92)}.get(LIV,(200,206,212)))
            else: [p.seam(g&(np.abs(ay-c)<.014)&(z>1.56)&(z<2.95),.5) for c in (.0,.47)]; [p.put(g&(np.abs(ay-.22)<.10)&(np.abs(z-2.60)<.035),(70,72,74)) for _ in (0,)]
            if CY and long_:                                                            # the mouth round the radiator
                e=.16*(ay/.8)**2; q=g&(ay<.76-.10*np.clip(2.2-z,0,1))&(z<2.58+e)&(z>1.62+.35*ay**2); p.put(q,(206,40,58)); p.put(g&(ay<.68)&(z<2.52+e)&(z>2.34+e*.5),(244,242,232)); q=g&(ay<.60)&(z<2.34)&(z>1.72+.30*ay**2); louv(p,q,z,.12,.5,.5,rim=(96,104,110)); p.put(g&(ay<.56)&(z<2.0-.10*np.cos(ay*9))&(z>1.72+.30*ay**2),PK)
                for c,w_ in ((.17,(244,244,240)),(.11,(40,140,200)),(.05,(20,22,24))): p.put(g&(np.hypot(ay-.74,z-2.84)<c),w_)
            if CY and not long_:                                                        # the laughing face
                p.put(g&(z<1.73),(232,232,220))
                for c,w_ in (((.17,.25),(24,24,26)),((.145,.225),(246,246,242))): p.put(g&(np.hypot((ay-.20)/c[0],(z-2.36)/c[1])<1),w_)
                p.put(g&(np.hypot((ay-.17)/.075,(z-2.34)/.12)<1),(18,18,20)); q=g&(z<2.06-.02*ay)&(z>1.66+.95*ay**2)&(ay<.62); p.put(q,(22,22,24)); p.put(q&(z<1.84)&(ay<.26),(214,44,52)); q=g&(z>1.94)&(z<2.03)&(ay<.52); p.put(q,(246,246,242))
                [MK.text(p,g,yy,z,-.50+k*.095,2.72,.14,c,w_,width=.085) for k,(c,w_) in enumerate(zip("CYKLOHRÁČEK",((60,160,80),(214,50,50),(60,110,200),(240,210,60),(150,60,160))*3))]
            q=g&(ay<.34)&(z>2.90); p.put(q,BK,.3); D=np.hypot(ay-.15,z-3.02); p.put(g&(D<.115),(228,230,222) if out==a else (196,198,192),.1)
            not (CY and long_) and cdlogo(p,g,yy,z,-.90,2.50 if CY else (2.58 if N2 else 2.80),.22,NAVY if N1 else WHITE); CY and long_ and cdlogo(p,g,yy,z,-.92,2.46,.18,WHITE)
            p.weather(3.1,light=0,dirt=.9)
        return f
    frame(.60,L-.50,1.44,1.05,1.50,G_,(150,150,142) if RB else tuple(int(c*1.15) for c in G_)); block("h1",1.06,4.34,1.04,1.50,3.14,hood(1.06,4.34,1.06),crown=.04,edge=.05); block("h2",6.90,13.24,1.04,1.50,3.14,hood(6.90,13.24,13.24),crown=.04,edge=.05)
    bx(2.5,3.9,-.60,.60,3.14,3.34,BU if RB else (SP if N2 else GW if N1 else OR),.6,.04)
    CT={"cervenomodra":RD,"najbrt2":NAVY,"najbrt1_2":(204,204,196),"cyklohracek":(92,150,206)}[LIV]
    def cab(p):
        z,u,l=p.z,p.u,p.l; side=p.w in(1,4); door=p.w in(0,3); al=p.ay<9; gl=(66,78,86)
        if RB: p.put(al,RD)
        if N1: p.put(al,SKY); p.put(z>3.02,CT)
        bands(p); CY and p.put(z>3.0,CT); CY and side and p.put((z>3.0)&(u<.2),OR)
        if side:
            fr=(222,222,214) if RB else (48,52,58)
            for a,b in ((.20,.72),(.84,1.36),(1.48,1.98)): p.put(rr(u,z,a-.035,b+.035,3.13,3.97,.08),fr,.4); p.put(rr(u,z,a,b,3.165,3.935,.06),gl,.08)
            p.c[(z>1.90)&(z<2.95)&(u>.08)&(u<l-.08)&(np.mod(z,.115)<.035)]*=.72
            for a,b in ((.16,.72),(.80,1.34),(1.42,1.96)): louv(p,rr(u,z,a,b,1.54,1.80,.02),z,.085,.55,.45)
            p.seam((np.abs(z-1.86)<.015),.55); cdlogo(p,al,u,z,.98,2.40,.21,WHITE)
            q=rr(u,z,.72,1.46,2.10,2.30,.02); c=(44,62,96) if RB else ((196,42,44) if N1 else None)
            if c: p.put(q,c); MK.text(p,q,u,z,.78,2.14,.12,NO,WHITE,width=.62,bold=.01)
            (not CY) and p.put(rr(u,z,.48,.64,2.80,2.98,.01),(40,150,84)) if not RB else None
        elif door:
            p.put(rr(u,z,.07,l-.05,2.93,3.96,.07),(226,226,218) if not N2 else (60,70,96),.4); p.put(rr(u,z,.10,l-.08,2.96,3.93,.05),gl,.08); p.seam((np.abs(u-.03)<.018)|(np.abs(u-l+.03)<.018)|(np.abs(z-1.78)<.015),.5); p.put(z<1.72,(96,96,90))
        else:                                                                           # the windscreens over the hoods, two panes
            for a,b in ((.16,l/2-.03),(l/2+.03,l-.16)): p.put(rr(u,z,a-.03,b+.03,3.17,3.97,.07),(40,42,46),.4); p.put(rr(u,z,a,b,3.20,3.94,.05),gl,.08); p.put(rr(u,z,a+.05,b-.05,3.72,3.92,.02),(150,156,154),.3)
        p.weather(3.9,light=0,dirt=.7)
    PL=[(4.30,1.04),(4.78,1.42),(6.95,1.42),(6.95,-1.04),(6.43,-1.42),(4.30,-1.42)]; prism("cab",PL,1.47,4.04,cab,lean=lambda z:1-.155*np.clip((z-2.98)/1.06,0,1)**1.1)
    RF={"cervenomodra":(188,62,48),"najbrt2":(40,54,112),"najbrt1_2":(140,136,126),"cyklohracek":(206,42,64)}[LIV]; trap(X(7.22),X(4.02),1.50,4.03,4.34,RF,.10,.62,tuple(int(c*1.03) for c in RF)); bx(4.06,7.18,-1.40,1.40,3.98,4.04,tuple(int(c*.55) for c in RF),.6)
    prim("cyl",(X(5.3),0,4.40),(.62,.62,.16),PK if CY else RF,.5); horn(X(4.7),.55,4.44,1); prim("cyl",(X(4.55),.30,4.46),(.07,.07,.26),(40,90,170),.5); prim("cyl",(X(7.34),-.45,3.85),(.25,.25,1.45),(38,38,40) if not N1 else (150,146,138),.6); prim("cyl",(X(7.34),-.45,3.25),(.36,.36,.24),(38,38,40) if not N1 else (150,146,138),.6)
    def lbox(p):                                                                        # the lamps stand in boxes of their own at the ends of the walkway
        z,u=p.z,p.u; p.put(p.ay<9,{"cervenomodra":RD,"najbrt2":SP,"najbrt1_2":GW,"cyklohracek":PK}[LIV]); e=1 if (L-p.x).mean()<L/2 else -1; g=(p.nx*e>.5)
        for zl,c in ((2.08,(232,232,222)),(1.78,(150,44,42))): D=np.hypot(u-p.l/2,z-zl); p.put(g&(D<.145),(34,35,37),.4); p.put(g&(D<.11),c,.1)
        zl=2.08 if e>0 else 1.78; k=np.array((0,0,1) if e>0 else (1,0,1)); p.k[g&(np.hypot(u-p.l/2,z-zl)<.17)]=k; p.k[~g&(np.abs(p.ny)>.5)&(np.abs(z-zl)<.14)&(p.sg*p.ny>0)]=k*.55
    for s0 in (.66,L-.80):
        for q in (-1,1): prism(f"lb{s0:.0f}{q}",[(s0,q*1.02),(s0+.14,q*1.02),(s0+.14,q*1.34),(s0,q*1.34)],1.56,2.28,lbox); bx(s0+.01,s0+.13,min(q*1.03,q*1.33),max(q*1.03,q*1.33),2.24,2.27,(60,60,62))
    for s in (3.44,11.10):
        lbogie(X(s),2.4,d=1.0,frame=(112,106,90) if RB else (78,78,76),beam=(.52,.84),y=1.08); c=(124,118,100) if RB else (86,86,84)
        for h,z0,z1 in ((1.30,.76,.98),(.86,.58,.78),(.42,.42,.60)): [bx(s-h,s+h,q*1.17-.05,q*1.17+.05,z0,z1,c,.7,.02) for q in (-1,1)]
    tk=(150,142,118) if RB else (76,78,78); bx(6.55,8.35,-1.27,1.27,.42,1.02,tk,.7,.05); [bx(a,a+.42,q*1.275-.01,q*1.275+.01,.74,.90,(50,50,48),.7) for a in (6.75,7.65) for q in (-1,1)]; [prim("cyl",(X(s),q*.98,.72),(.34,.50,.50),(120,118,110) if RB else (90,92,94),.5,axis="x") for s in (6.34,8.56) for q in (-1,1)]
    beams(G_,plough=((96,92,82) if RB else G_ if not N1 else (74,72,66),YEL),s=.50)
    for a,b in ((.78,1.50),(L-1.50,L-.70)):
        for q in (-1,1): bx(a,b,q*1.37-.09,q*1.37+.09,.60,1.50,G_,.6,.02); [(bx(a+.10,b-.14,q*1.465-.01,q*1.465+.01,z0,z0+.18,(24,24,26),.8),bx(a+.10,b-.14,q*1.47-.02,q*1.47+.02,z0-.03,z0+.01,YEL,.6)) for z0 in (1.10,.74)]
    def plate(p):
        z,u=p.z,p.u; p.put(p.ay<9,(214,216,210)); q=(np.abs(u-p.l/2)<p.l/2-.025)&(z>1.195)&(z<1.355); p.put(q,{"cervenomodra":(34,84,160),"najbrt1_2":(170,40,40)}.get(LIV,(28,34,52)),.4); p.l>.5 and MK.text(p,q,u,z,.08,1.215,.12,NO,WHITE,width=p.l-.16,bold=.012)
    for a in (.55,L-.50): prism(f"pl{a:.0f}",[(a,-.46),(a+.05,-.46),(a+.05,.46),(a,.46)],1.17,1.38,plate)
    for q,rs in ((1,((1.50,4.70),(7.15,13.1))),(-1,((1.50,4.10),(6.60,12.85)))):
        for a,b in rs: chain([(a,q*1.42,1.5),(a,q*1.42,2.48),(b,q*1.42,2.48),(b,q*1.42,1.5)],RL); chain([(a,q*1.42,1.97),(b,q*1.42,1.97)],RL,.032); n=max(1,round((b-a)/1.2)); [chain([(c,q*1.42,1.5),(c,q*1.42,2.48)],RL,.035) for c in np.linspace(a,b,n+1)[1:-1]]
    endrail(.64,1.50,2.50,RL,w=1.40,i=.95); [chain([(e,-.95,2.5),(e,.95,2.5)],RL,.04) for e in (.64,L-.64)]
    c=BU if RB else RL
    for a,b in ((1.3,2.3),(7.6,8.9),(9.1,10.9),(11.1,12.9)): [chain([(a,q*.92,3.16),(a,q*.92,3.27),(b,q*.92,3.27),(b,q*.92,3.16)],c,.035) for q in (-1,1)]
    [bx(a,a+.8,-.42,.42,3.17,3.25,(60,62,64),.7,.03) for a in (8.0,9.8,11.6)]
def lampbox(s0,q,y0,y1,z0,z1,col,zl,tail=None,r=.11,d=.14):
    """a housing at one corner of the platform with its lamp (and the red one at the height `tail`)"""
    def f(p):
        z,u=p.z,p.u; p.put(p.ay<9,col); e=1 if (L-p.x).mean()<L/2 else -1; g=(p.nx*e>.5); c=p.l/2
        for h,t in ((zl,(232,232,222)),)+(((tail,(150,44,42)),) if tail else ()): D=np.hypot(u-c,z-h); p.put(g&(D<r+.035),(34,35,37),.4); p.put(g&(D<r),t,.1)
        h=zl if e>0 or not tail else tail; k=np.array((0,0,1) if e>0 else (1,0,1)); p.k[g&(np.hypot(u-c,z-h)<max(.17,r))]=k; p.k[~g&(np.abs(p.ny)>.5)&(np.abs(z-h)<.14)&(p.sg*p.ny>0)]=k*.55
    prism(f"lb{s0:.1f}{q}",[(s0,q*y0),(s0+d,q*y0),(s0+d,q*y1),(s0,q*y1)],z0,z1,f); bx(s0+.01,s0+d-.01,min(q*y0,q*y1)+.01,max(q*y0,q*y1)-.01,z1-.03,z1-.005,col)
def plate(s0,w,z0,h,txt,col,rim=(214,216,210),e=1):
    """a number plate across an end, its face at s0"""
    def f(p): z,u=p.z,p.u; p.put(p.ay<9,rim); q=(np.abs(u-p.l/2)<p.l/2-.025)&(z>z0+.025)&(z<z0+h-.025); p.put(q,col,.4); p.l>.5 and MK.text(p,q,u,z,.08,z0+h*.22,h*.58,txt,WHITE,width=p.l-.16,bold=.012)
    prism(f"pl{s0:.1f}",[(s0,-w),(s0+.05,-w),(s0+.05,w),(s0,w)],z0,z0+h,f)
def c743():
    """743.204 solved on "CD 743 204 Decin 10 23" (long hood at the left, camera good to two pixels: 2.40 and 6.70 m are written on it) and "RD 250720 stanice
    Děčín hlavní nádraží, lokomotiva 743 204" (short hood at the left); roof and face with "20240207 České dráhy 743204"."""
    W_=(222,226,228); DK=(44,48,56); SL=(206,210,212); D_=(30,58,124)
    def bands(p,z): p.put(z>0,SKY); p.put(z<1.90,W_); p.put(z>2.80,D_)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out); g=~fl&(i<.5); yy=p.y*(1 if out<L/2 else -1); H=z<3.12
            if out>L/2:
                for c in (9.62,11.14): p.put((np.abs(s-c)<.035)&(z>1.68),(40,42,48))
                q=fl&(s>9.88)&(s<11.0)&(z>1.80)&(z<2.88); p.put(q,(92,112,140)); louv(p,q,z,.10,.5,.72); louv(p,q,s,.10,.5,.72)
                for sd,T in ((-1,((12.02,12.48),(11.46,11.92),(8.10,8.96))),(1,((5.95,6.40),(6.50,6.96),(8.0,8.46),(8.60,9.06)))):
                    for a_,b_ in T: louv(p,fl&(p.sg==sd)&(s>a_)&(s<b_)&(z>1.94)&(z<2.80),s,.085,.5,.66)
                [p.seam(fl&(np.abs(s-c)<.012)&(z>1.72)&(z<3.05),.55) for c in (6.45,7.0,7.5,7.98,8.5,9.1,11.97,12.52)]
                [p.put((z>3.12)&(p.ay>.72)&(s>a_)&(s<a_+.62),(20,38,84)) for a_ in (6.4,7.15,7.9,8.65,11.3)]
            else: p.put(fl&(s>1.17)&(s<1.96)&(z>1.76)&(z<2.10),(34,38,46)); p.seam(fl&((np.abs(s-1.15)<.012)|(np.abs(s-2.0)<.012))&(z>2.15)&(z<3.0),.55)
            p.seam(fl&(np.abs(z-3.04)<.012),.7); p.seam(g&((np.abs(p.ay-.52)<.012)|(np.abs(p.y)<.012))&(z<2.95),.7)
            MK.text(p,g,yy,z,-.86,3.02,.11,"743 204-0",WHITE,width=.56,bold=.015); cdlogo(p,g,yy,z,.36,3.01,.16,WHITE); p.weather(3.1,light=.03,dirt=.5)
        return f
    block("h1",.50,2.20,1.05,1.62,3.28,hood(.50,2.20,.50),crown=.06,edge=.24,rd=.28,d=3); block("h2",5.50,9.64,1.05,1.62,3.46,hood(5.50,9.64,13.80),crown=.06,edge=.32); block("h3",9.60,13.80,1.05,1.62,3.28,hood(9.60,13.80,13.80),crown=.06,edge=.24,rd=.28,d=3)
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; gl=(70,84,94); p.put(al,SKY); p.put(z<1.90,W_); p.put(z<1.66,NAVY); p.put(z>2.90,D_)
        if p.w in(1,4):
            for a,b in ((.15,.90),(1.02,1.66),(1.78,2.36)): p.put(rr(u,z,a-.05,b+.05,2.95,3.78,.04),SL,.35); p.put(rr(u,z,a,b,3.0,3.73,.03),gl,.08)
            cdlogo(p,al,u,z,.28,2.30,.32,WHITE); MK.text(p,al,u,z,.95,2.37,.18,"České dráhy",WHITE,width=1.16,bold=.012); MK.text(p,al,u,z,.95,2.26,.06,"Národní dopravce",WHITE,width=.70); MK.text(p,al,u,z,.50,1.745,.11,"CZ-ČD 92 54 2 743 204-0",(40,58,120),width=1.62,bold=.008)
        elif p.w in(0,3): p.put(z<1.86,(120,124,128)); p.put(rr(u,z,.06,l-.06,2.62,3.80,.04),gl,.08); p.seam((np.abs(u-.04)<.016)|(np.abs(u-l+.04)<.016),.5); D=np.hypot(u-l*.55,z-2.36); p.put(D<.10,(236,160,60)); p.put((D<.10)&(np.abs(z-2.36)<.03),WHITE)
        else:
            for a,b in ((.14,l/2-.04),(l/2+.04,l-.14)): p.put(rr(u,z,a,b,3.02,3.78,.05),gl,.08); p.put(rr(u,z,a+.05,b-.05,3.58,3.74,.02),(130,140,146),.3)
        p.weather(4,light=0,dirt=.5)
    prism("cab",[(2.15,1.05),(2.92,1.46),(5.47,1.46),(5.78,-1.05),(5.02,-1.46),(2.47,-1.46)],1.60,3.84,cab,lean=lambda z:1-.19*np.clip((z-2.92)/.92,0,1)); trap(X(6.05),X(1.85),1.42,3.82,4.04,D_,.16,.60,tuple(int(c*1.08) for c in D_)); bx(1.95,5.95,-1.24,1.24,3.77,3.83,(24,32,60),.6); bx(3.1,4.7,-.55,.55,4.03,4.20,W_,.5,.06)
    prim("cyl",(X(6.1),-.30,3.86),(.34,.34,.78),(196,200,202),.25); prim("cyl",(X(6.1),-.30,3.55),(.46,.46,.12),D_,.5); [(prim("cyl",(X(a),0,3.34),(.30,.38,.38),D_,.5,axis="x"),prim("cyl",(X(a-e*.16),0,3.34),(.03,.30,.30),(214,216,210),.15,axis="x")) for a,e in ((.72,1),(L-.66,-1))]; horn(X(12.9),.45,3.42,-1); [prim("cyl",(X(13.15),q*.30+.1,3.44),(.10,.26,.26),(214,216,216),.3,axis="x") for q in (-1,1)]
    box(X(13.72),X(.50),-1.22,1.22,.98,1.62,NAVY,.6,.02); [bx(a,b,q*1.34-.13,q*1.34+.13,1.13,1.60,NAVY,.6,.02) for q,T in ((1,((2.0,5.55),(8.95,12.4))),(-1,((2.0,5.40),(8.80,12.2)))) for a,b in T]
    [bx(a,b,q*1.33-.14,q*1.33+.14,1.60,1.69,(206,212,214),.5) for q,T in ((1,((2.05,2.95),(5.5,12.5))),(-1,((1.9,2.5),(4.95,12.1)))) for a,b in T]
    for q in (-1,1):
        prim("cyl",(X(7.15),q*1.16,1.27),(2.75,.52,.52),(150,154,156),.35,axis="x"); [prim("cyl",(X(c),q*1.16,1.27),(.05,.545,.545),(104,108,110),.4,axis="x") for c in (6.1,8.2)]; bx(5.85,8.45,q*1.10-.20,q*1.10+.20,.50,.98,(74,76,78),.6,.06)
        for a,b,c in ((.52,1.50,1),(L-1.55,L-.50,-1)): bx(a,b,q*1.38-.04,q*1.38+.04,.92,1.60,NAVY,.6,.02); m=(b+.28) if c>0 else (a-.28); [bx(m-.27,m+.27,q*1.33-.11,q*1.33+.11,h-.03,h,YEL,.6) for h in (.92,1.16,1.40,1.62)]; [bx(m-.27,m+.27,q*1.16-.05,q*1.16+.05,h-.25,h,(28,40,78),.7) for h in (1.16,1.40,1.62)]; m2=m-c*.55; bx(m2-.24,m2+.24,q*1.33-.10,q*1.33+.10,.56,.60,YEL,.6); [bx(m2+d-.015,m2+d+.015,q*1.33-.1,q*1.33+.1,.58,.94,NAVY,.6) for d in (-.23,.23)]
    for s in (3.76,10.46):
        lbogie(X(s),2.4,d=1.0,frame=(84,76,70),beam=(.52,.84),y=1.08); [bx(s-h,s+h,q*1.17-.05,q*1.17+.05,z0,z1,(92,84,76),.7,.02) for h,z0,z1 in ((1.35,.74,.96),(.9,.56,.76),(.45,.42,.58)) for q in (-1,1)]
    beams(NAVY,plough=(NAVY,YEL),s=.50); [lampbox(a,q,.66,1.02,1.48,1.84,NAVY,1.66,r=.14,d=.22) for a in (.34,L-.56) for q in (-1,1)]; [bx(a,a+.05,-.36,.36,1.55,2.12,(28,44,92),.6,.02) for a in (.43,L-.48)]
    Rl=(216,220,220)
    for q,T in ((1,((2.05,2.90),(5.60,8.95),(9.0,12.35))),(-1,((4.95,8.75),(8.80,12.15)))):
        for a,b in T: chain([(a,q*1.44,1.66),(a,q*1.44,2.66),(b,q*1.44,2.66),(b,q*1.44,1.66)],Rl); chain([(a,q*1.44,2.16),(b,q*1.44,2.16)],Rl,.035); n=max(1,round((b-a)/1.15)); [chain([(c,q*1.44,1.66),(c,q*1.44,2.66)],Rl,.035) for c in np.linspace(a,b,n+1)[1:-1]]
    for a,c in ((.44,1),(L-.44,-1)):
        for q in (-1,1): chain([(a,q*.45,1.66),(a,q*.45,2.62),(a,q*1.28,2.62),(a+c*.9,q*1.40,2.10),(a+c*1.05,q*1.42,.95)],Rl); chain([(a,q*1.28,2.62),(a,q*1.28,1.66)],Rl); chain([(a,q*.45,2.12),(a,q*1.28,2.12),(a+c*.95,q*1.40,2.02)],Rl,.035)
def c740():
    """740.832 solved on "740 832 Smichov" (the tall end with 832 at the left) and "20230326 Regiojet 740832" (the other side and end). The ends are bevelled."""
    G=(40,138,104); W_=(226,230,226); BK_=(36,38,42); RL=(214,166,44); BG=(104,118,132)
    V=lambda y,a: a+1.34*np.minimum(y,.62)+.72*np.clip(y-.62,0,1)
    def bands(p): z=p.z; p.put(z>0,W_); p.put((z>2.70)&(z<3.56),G); p.put((z>2.30)&(z<2.52),G)
    R={-1:[(.90,.33),(1.36,.34),(3.87,.34),(4.34,.32),(4.82,.32),(5.27,.34),(5.78,.32),(6.24,.31)],1:[(6.28,.35),(6.77,.37),(7.25,.35),(7.77,.36),(8.22,.38),(8.70,.38),(9.20,.35),(11.70,.38),(12.20,.33),(.95,.38),(2.0,.20)]}
    def hood(tall):
        def f(p):
            s,z,u,l=L-p.x,p.z,p.u,p.l; ay=p.ay; side=p.ay>1.0; fc=(np.abs(p.nx)>.3); bands(p); t=L-s
            if fc.any():                                                                # the face: a white V on green over a white foot
                p.put(z>0,G); p.put((z<V(ay,2.83))&(z>V(ay,2.47)),W_); p.put(z<1.70+1.20*np.minimum(ay,.62)+.55*np.clip(ay-.62,0,1),W_); p.put((ay>.62)&(z>3.56)&(z<V(ay,2.83)),W_)
                if (np.abs(p.nx)>.95).all():
                    yy=u-l/2; q=(np.abs(yy)<.24)&(z>3.69)&(z<4.02); p.put(q,(150,156,158)); q=(np.abs(yy)<.19)&(z>3.74)&(z<3.97); p.put(q,(40,42,44)); [p.put(np.hypot(yy-c,z-3.855)<.085,(226,228,222),.1) for c in (-.09,.09)]
                    if tall: q=(np.abs(yy)<.15)&(z>1.94)&(z<3.34); louv(p,q,z,.10,.55,.34)
                    else: p.seam((np.abs(np.abs(yy)-.27)<.01)&(z>1.7)&(z<3.5),.6)
                    for h,c in ((2.07,(232,232,222)),(1.82,(150,40,40))): D=np.hypot(np.abs(yy)-.50,z-h); p.put(D<.125,(150,154,152),.4); p.put(D<.10,c,.1)
                    h=1.82 if tall else 2.07; p.k[np.hypot(np.abs(yy)-.50,z-h)<.16]=(1,0,1) if tall else (0,0,1)
                else: h=1.82 if tall else 2.07; p.k[(np.abs(z-h)<.13)&(u<l)&(ay<.80)]=np.array((1,0,1) if tall else (0,0,1))*.5
            else:
                sg=1 if p.y.mean()>0 else -1; w=t if sg<0 else s
                for a,b in R[sg]:
                    if (w.min()<=a)&(w.max()>=a+b): q=(w>a)&(w<a+b)&(z>2.90)&(z<3.34); p.seam(q,.55); louv(p,q,z,.085,.55,.40)
                if tall:
                    if sg<0: [(p.seam(q,.5),louv(p,q,z,.085,.55,.40)) for q in ((t>6.71)&(t<7.03)&(z>1.96)&(z<3.35),(t>7.17)&(t<7.48)&(z>1.96)&(z<3.35))]
                    c=2.75 if sg<0 else L-10.72; d=np.abs(t-c); q=(d<.93)&(z>2.32)&(z<3.50); p.put(q,G); k=np.interp(z,[2.32,3.14],[.92,.63]); p.put(q&(z<3.14)&(d<k),W_); p.put(q&(d<k)&(z>2.84)&(z<2.94),G); louv(p,q,z,.11,.28,.70); p.seam((np.abs(d-.93)<.012)&(z>1.62)&(z<3.52),.5)
                    p.put((z>3.56)&(z<3.97)&(d<np.interp(z,[3.56,3.97],[.92,.68])),G)
                    for a in ((3.78,4.27,4.74,5.20,5.70,6.17,6.65,7.10,7.55) if sg<0 else tuple(L-v for v in (6.2,6.70,7.19,7.69,8.18,8.65,9.14,9.62))): p.seam((np.abs(t-a)<.012)&(z>1.62)&(z<3.54),.55)
                    MK.text(p,(z>3.5),u,z,(.22 if sg<0 else l-.72),3.70,.22,"832",(40,42,44),width=.50); D=np.hypot(t-1.53 if sg<0 else s-11.93,z-2.42); p.put(D<.17,(150,44,48)); p.put(D<.125,W_); p.put(D<.10,(150,44,48)); p.put(D<.045,W_)
                p.seam(np.abs(z-3.55)<.012,.6)
            p.weather(4,light=.05,dirt=.9)
        return f
    ln=lambda z:1-.41*np.clip((z-3.58)/.52,0,1)
    prism("h2",[(4.60,1.01),(12.62,1.01),(12.87,.62),(12.87,-.62),(12.62,-1.01),(4.60,-1.01)],1.58,4.10,hood(True),lean=ln); prism("h1",[(.95,1.01),(.73,.62),(.73,-.62),(.95,-1.01),(2.60,-1.01),(2.60,1.01)][::-1],1.58,4.10,hood(False),lean=ln)
    bx(.76,2.55,-.58,.58,4.08,4.12,W_,.7); bx(4.5,12.84,-.58,.58,4.08,4.12,(196,200,196),.7); bx(L-3.81,L-2.03,-.56,.56,4.10,4.33,(150,158,160),.6,.04); bx(5.4,7.6,-.46,.46,4.11,4.17,(120,124,124),.7)
    def cab(p):
        z,u,l=p.z,p.u,p.l; p.put(p.ay<9,G); gl=(72,84,88)
        if p.w in(1,4):
            for a,b in ((.16,.70),(.74,1.24),(1.28,1.82)): p.put(rr(u,z,a-.03,b+.03,2.71,3.49,.08),(34,36,38),.4); p.put(rr(u,z,a,b,2.74,3.46,.06),gl,.08)
            p.c[(z>1.66)&(z<2.56)&(np.mod(z,.115)<.03)&(u>.1)&(u<l-.1)]*=.72; q=rr(u,z,.60,1.52,2.08,2.26,.01); p.put(q,(176,52,54)); MK.text(p,q,u,z,.66,2.115,.12,"740 832-1",W_,width=.80,bold=.01); MK.text(p,z>0,u,z,.20,1.66,.09,"CZ-RJ 92 54 2 740 832-1",W_,width=1.10)
        elif p.w in(0,3): p.put(rr(u,z,.05,l-.05,2.70,3.46,.08),(34,36,38),.4); p.put(rr(u,z,.08,l-.08,2.73,3.43,.06),gl,.08); p.seam((np.abs(u-.03)<.014)|(np.abs(u-l+.03)<.014),.5)
        p.weather(3.7,light=.03,dirt=.7)
    prism("cab",[(2.20,1.01),(2.53,1.42),(4.60,1.42),(4.82,-1.01),(4.46,-1.42),(2.40,-1.42)],1.56,3.62,cab,lean=lambda z:1-.05*np.clip((z-2.7)/.9,0,1)); prismoid("roof",(2.28,4.74,1.50),(2.28,4.74,.62),3.58,4.13,(168,190,172))
    for y in (-.3,.25): horn(X(3.0 if y<0 else 4.0),y,4.22,1 if y<0 else -1)
    bx(.50,L-.50,-1.42,1.42,1.50,1.60,BK_,.6); [bx(a,b,q*1.38-.05,q*1.38+.05,z0,1.52,BK_,.6) for a,b,z0 in ((1.55,4.15,1.17),(9.5,12.0,1.17),(4.15,9.5,1.38)) for q in (-1,1)]; bx(.6,L-.6,-1.1,1.1,.98,1.52,(28,30,33),.8)
    [prim("cyl",(X(6.75),q*1.10,1.26),(2.8,.38,.38),(44,46,50),.5,axis="x") for q in (-1,1)]; bx(5.55,8.10,-1.28,1.28,.38,.98,BG,.6,.06)
    for c in (2.25+1.2,8.95+1.2):
        lbogie(X(c),2.4,d=1.0,frame=BG,beam=(.52,.84),y=1.08); [bx(c-h,c+h,q*1.17-.05,q*1.17+.05,z0,z1,tuple(int(v*1.06) for v in BG),.7,.02) for h,z0,z1 in ((1.35,.74,.96),(.9,.56,.76),(.45,.42,.58)) for q in (-1,1)]; [chain([(c-1.36,q*1.235,.74),(c-.9,q*1.235,.72),(c-.44,q*1.235,.42),(c+.44,q*1.235,.42),(c+.9,q*1.235,.72),(c+1.36,q*1.235,.74)],W_,.03) for q in (-1,1)]
    beams(BK_,plough=((70,60,40),YEL),s=.50); [plate(a,.46,1.28,.19,"740 832-1",(176,44,48)) for a in (.44,L-.49)]
    for q in (-1,1):
        for a,b in ((1.02,1.46),(12.14,12.58)): [bx(a,b,q*1.34-.10,q*1.34+.10,h-.03,h,(214,166,44),.6) for h in (.46,.84,1.18)]; [bx(d-.02,d+.02,q*1.34-.1,q*1.34+.1,.44,1.5,BK_,.7) for d in (a,b)]
        rs=((.95,1.50),(1.95,2.50),(4.75,11.95),(12.05,12.75)) if q>0 else ((.95,1.50),(4.50,4.95),(5.05,12.05),(12.1,12.75))
        for a,b in rs: chain([(a,q*1.42,1.60),(a,q*1.42,2.63),(b,q*1.42,2.63),(b,q*1.42,1.60)],RL); chain([(a,q*1.42,2.02),(b,q*1.42,2.02)],RL,.032); n=max(1,round((b-a)/1.25)); [chain([(c,q*1.42,1.60),(c,q*1.42,2.63)],RL,.035) for c in np.linspace(a,b,n+1)[1:-1]]
    endrail(.56,1.60,2.63,RL,w=1.38,i=.40)
def c730():
    """730.625 solved on "CZ Class 730 625 - 1 KDS obr.03" (nearly square), obr.02 and obr.05 for the ends and the two exhaust boxes, one on either side of the
    cab; the RegioJet panel of 2025 and the short hood's end after "RJP 730 625-1 Praha-Malešice". All show the same side; the other is taken as its mirror."""
    P_=(146,98,178); Y_=(236,196,44); K_=(38,36,42); W_=(226,228,226); T=lambda t:L-t
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); t=L-s; lg=out>L/2; i=np.abs(s-out); g=~fl&(i<.45); ay=p.ay; yy=p.y*(1 if out==a else -1); p.put(z>0,Y_)
            if lg: p.put((z>3.08)&(z<3.24)&(t<7.76-.9*(z-3.08))&(fl|(ay>.86+.5*np.abs(z-3.16))),K_); p.put(z<2.93,K_); p.put(z<2.74,P_)
            else: p.put(z<2.80,K_); p.put(z<2.64,P_); p.put(fl&(z>2.33)&(z<2.47)&(s>1.95),K_)
            p.put(z<1.64,K_); L_=lambda q:(p.seam(q,.72),louv(p,q,z,.085,.5,.58))
            if lg:
                [L_(fl&(t>c)&(t<c+w)&(z>z0)&(z<z1)) for c,w,z0,z1 in ((.82,.36,2.10,3.07),(1.30,.35,2.10,3.07),(7.79,.35,1.70,3.14),(8.27,.32,1.70,3.14))]
                [(louv(p,fl&(t>c)&(t<c+.68)&(z>1.69)&(z<2.94),z,.13,.35,.72),p.seam(fl&((np.abs(t-c)<.012)|(np.abs(t-c-.68)<.012))&(z>1.67)&(z<2.96),.5)) for c in (2.24,2.99)]; [p.seam(fl&(np.abs(t-c)<.011)&(z<3.28),.5) for c in (.74,1.24,1.70,3.80,4.87,5.83,6.76,7.72,8.18)]
                D=np.hypot(t-1.97,z-2.52); [p.put(fl&(D<r_),c) for r_,c in ((.17,(186,56,64)),(.13,(216,206,214)),(.10,(186,56,64)),(.05,(216,206,214)))]
                q=fl&(t>4.0)&(t<7.56)&(z>1.92)&(z<2.56); p.put(q,Y_); [(regiojet_word(p,q&(p.y*h>0),u,z,v,2.05,.36),MK.text(p,q&(p.y*h>0),u,z,v+2.1,1.94,.09,"POOL",(60,60,90),width=.36)) for h,v in ((1,L-7.20),(-1,4.36))]
            else: [L_(fl&(s>c)&(s<c+w)&(z>1.78)&(z<2.95)) for c,w in ((1.03,.38),(1.56,.36))]; [p.seam(fl&(np.abs(s-c)<.011)&(z<3.2),.5) for c in (1.47,1.98,2.5)]
            [L_(g&(yy>c)&(yy<c+.34)&(z>1.70)&(z<2.70)) for c in (-.42,.06)]; [p.seam(g&(np.abs(yy-c)<.011)&(z<2.74),.55) for c in (-.50,0,.48)]
            q=g&(np.abs(yy)<.27)&(z>3.02)&(z<3.36); p.put(q,P_); q=g&rr(yy,z,-.21,.21,3.06,3.32,.06); p.put(q,(36,38,40),.3); [p.put(g&(np.hypot(yy-c,z-3.19)<.10),(228,230,222),.1) for c in (-.10,.10)]; lg or regiojet_word(p,g,yy,z,-.86,3.14,.08)
            lamps(p,[(1,a) if out==a else (-1,b)],[(.84,1.80)],.115,tail=(.84,2.07)); p.weather(3.3,light=.02,dirt=.6)
        return f
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; p.put(al,Y_); p.put(z<2.86,K_); p.put(z<2.72,P_); p.put(z<1.60,K_); gl=(74,88,96); fr=(44,44,50)
        if p.w in(0,2):
            v=u if p.w==2 else l-u; p.put(rr(v,z,.15,.60,3.20,3.74,.07),fr,.4); p.put(rr(v,z,.18,.57,3.23,3.71,.05),gl,.08); p.seam(rr(v,z,.11,.65,1.62,3.80,.03)&~rr(v,z,.13,.63,1.64,3.78,.03),.5)
            for a,b,da in ((.95,1.44,.06),(1.51,2.13,-.06)): vv=v-da*(3.74-z)*0; p.put(rr(vv,z,a-.02,b+.02,3.20,3.77,.06),fr,.4); p.put(rr(vv,z,a+.01,b-.01,3.23,3.74,.05),gl,.08)
            p.c[(v>.92)&(v<2.18)&(z>2.0)&(z<2.66)&(np.mod(z,.12)<.035)]*=.74; louv(p,(v>1.30)&(v<1.62)&(z>1.72)&(z<1.90),z,.06,.5,.5); p.put((v>.03)&(v<.52)&(z>1.62)&(z<1.84),(166,120,196))
            a=1.13 if p.w==2 else l-1.99; q=rr(u,z,a,a+.86,2.73,2.93,.01); p.put(q,(218,212,206)); q=rr(u,z,a+.02,a+.84,2.75,2.91,.01); p.put(q,(184,46,54)); MK.text(p,q,u,z,a+.08,2.775,.12,"730 625-1",W_,width=.70,bold=.01)
        else: y=np.abs(u-l/2); p.put(rr(y,z,.66,1.28,3.20,3.78,.10),fr,.4); p.put(rr(y,z,.69,1.25,3.23,3.75,.08),gl,.08)
        p.weather(3.8,light=.02,dirt=.5)
    block("h1",1.0,3.12,1.08,1.51,3.36,hood(1.0,3.12,1.0),crown=.05,edge=.13); block("h2",5.28,13.32,1.08,1.51,3.47,hood(5.28,13.32,13.32),crown=.06,edge=.14)
    box_cab(3.09,5.31,1.42,1.48,3.84,cab,lean=lambda z:1-.15*np.clip((z-3.15)/.65,0,1)); prismoid("roof",(2.98,5.46,1.46),(2.90,5.52,.74),3.80,4.22,(160,124,198))
    [prismoid(f"ex{k}",(a,b,.64),(a+.05,b-.05,.58),3.40,4.15,P_) for k,(a,b) in enumerate(((2.28,3.06),(5.40,6.26)))]; [bx(a,a+.45,-.40,.40,4.14,4.22,(60,56,62),.7) for a in (2.45,5.60)]
    [bx(a,b,-.72,.72,3.48,h,(228,188,44),.6,.03) for a,b,h in ((T(1.74),T(.95),3.60),(T(3.56),T(2.15),3.68))]; bx(T(7.4),T(3.8),-.50,.50,3.50,3.56,(226,186,44),.6); [bx(a,a+.9,-.5,.5,3.39,3.45,(228,188,44),.6) for a in (1.2,)]; horn(X(1.5),.3,3.54,1); horn(X(13.0),-.3,3.64,-1)
    bx(.48,L-.48,-1.44,1.44,1.46,1.51,(52,46,60)); bx(.52,L-.52,-1.0,1.0,.94,1.47,(70,52,84),.8)
    for q in (-1,1):
        bx(T(12.3),T(1.6),q*1.39-.05,q*1.39+.05,1.14,1.47,P_,.6,.02); bx(T(8.48),T(5.5),q*1.385-.05,q*1.385+.05,.97,1.2,P_,.6,.02)
        for a,b in ((T(1.30),T(1.05)),(T(12.95),T(12.60))): bx(a,b,q*1.38-.06,q*1.38+.06,.50,1.47,P_,.6,.02)
        for a,b,hs in ((T(1.06),T(.58),(.46,.81,1.15)),(T(13.36),T(12.96),(.46,.81,1.15))): [bx(a,b,q*1.33-.11,q*1.33+.11,h-.03,h,YEL,.6) for h in hs]; bx(a,b,q*1.20-.03,q*1.20+.03,.46,1.46,P_,.7)
        a,b=(T(9.47),T(9.0)); [bx(a,b,q*1.40-.07,q*1.40+.07,h-.03,h,YEL,.6) for h in (.34,.70,1.06)]; [bx(d-.025,d+.025,q*1.41-.06,q*1.41+.06,.30,1.47,P_,.6) for d in (a,b)]; bx(a+.02,b-.02,q*1.34-.12,q*1.34+.101,1.08,1.45,(30,28,34),.8)
        [prim("cyl",(X(T(c)),q*1.0,.68),(.5,.46,.46),(44,56,76),.45,axis="x") for c in (5.72,8.27)]
        for a,b in ((T(8.53),T(1.2)),(1.22,2.96)): chain([(a,q*1.43,1.5),(a,q*1.43,2.62),(b,q*1.43,2.62),(b,q*1.43,1.5)],K_); chain([(a,q*1.43,1.95),(b,q*1.43,1.95)],K_,.032); n=max(1,round((b-a)/1.15)); [chain([(c,q*1.43,1.5),(c,q*1.43,2.62)],K_,.035) for c in np.linspace(a,b,n+1)[1:-1]]
        for c,e in ((.60,1),(L-.60,-1)): chain([(c,q*.50,1.5),(c,q*.56,2.66),(c,q*.98,2.66),(c+e*.10,q*1.36,2.05),(c+e*.10,q*1.38,.5)],K_); chain([(c,q*.50,1.98),(c+e*.10,q*1.37,1.98)],K_,.032)
    bx(T(8.02),T(6.05),-1.25,1.25,.22,.94,(62,60,66),.7,.05)
    for c in (3.54,10.60):
        lbogie(X(c),2.4,d=1.0,frame=(58,56,62),beam=(.52,.84),y=1.08); [bx(c-h,c+h,q*1.17-.05,q*1.17+.05,z0,z1,(64,62,70),.7,.02) for h,z0,z1 in ((1.5,.70,.90),(1.1,.54,.74),(.5,.36,.56)) for q in (-1,1)]; [chain([(c-1.52,q*1.235,.70),(c-1.1,q*1.235,.62),(c-.5,q*1.235,.36),(c+.5,q*1.235,.36),(c+1.1,q*1.235,.62),(c+1.52,q*1.235,.70)],W_,.032) for q in (-1,1)]
    beams(P_,plough=((74,74,78),YEL),s=.50); [plate(a,.50,1.22,.20,"730 625-1",(184,40,46)) for a in (.44,L-.49)]; [prim("cyl",(X(a),q*.66,1.40),(.10,.10,.24),(200,60,48),.5,axis="y") for a in (.46,L-.46) for q in (-1,1)]; bx(.60,.64,-.36,.36,1.52,2.04,K_,.6); bx(L-.64,L-.60,-.36,.36,1.52,2.04,K_,.6)
# ---- two axles
def c708():
    """708.014 solved on "708 014 CZ-RSZS Frydek-Mistek" (to a pixel: 5.10 m between the axles), the short hood's end after "CD 708 002". Like the 714 it has
    its doors on slanted corners, diagonally opposite; the roof is a visor longer at the top than at the eaves."""
    RD=(206,58,54); BU=(34,88,170); W_=(214,214,204); G_=(170,168,156)
    LV=[(3.75,.38,((2.28,2.61),(1.57,2.01))),(3.23,.39,((1.57,2.0),)),(2.59,.39,((2.06,2.58),(1.50,2.0))),(2.07,.35,((1.49,2.02),)),(1.55,.37,((2.06,2.56),(1.49,2.0))),(1.08,.38,((1.49,2.02),))]
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); i=np.abs(s-out); g=~fl&(i<.5); ay=p.ay; lg=out<L/2; yy=p.y*(1 if lg else -1); p.put(z>0,BU); p.put(g|(i<.07),RD); p.put(z<1.41,W_)
            if lg: [[louv(p,fl&(s>c)&(s<c+w)&(z>z0)&(z<z1),z,.08,.55,.48) for z0,z1 in rows] for c,w,rows in LV]; [p.seam(fl&(np.abs(s-c)<.011)&(z>1.44)&(z<2.72),.5) for c in (1.50,2.00,2.50,3.05,3.68,4.20)]
            else: louv(p,fl&(s>7.07)&(s<7.79)&(z>1.50)&(z<2.0),z,.09,.55,.36); D=np.hypot(s-8.18,z-2.10); p.put(fl&(D<.14),(220,214,206)); p.put(fl&(D<.11),(186,50,48)); p.put(fl&(D<.05),(220,214,206)); [p.seam(fl&(np.abs(s-c)<.011)&(z>1.44)&(z<2.72),.5) for c in (6.98,7.88)]
            k=ay/.98; p.put(g&(ay<.92)&(z<2.22+.28*k)&(z>1.60+.36*k),W_)
            if lg: louv(p,g&(ay<.46)&(z>1.62)&(z<2.34),z,.10,.5,.45)
            else: [p.seam(g&(np.abs(ay-c)<.011)&(z>1.45),.55) for c in (0,.46)]
            q=g&(np.abs(yy)<.22)&(z>2.52)&(z<2.74); p.put(q,BK,.3); [p.put(g&(np.hypot(yy-c,z-2.63)<.085),(228,230,222),.1) for c in (-.10,.10)]; p.weather(2.8,light=0,dirt=.5)
        return f
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; p.put(al,RD); gl=(74,88,96); p.seam(np.abs(z-1.70)<.012,.4)
        if p.w in(1,4):
            for a,b in ((.10,.76),(.79,1.42),(1.50,2.0)): p.put(rr(u,z,a-.02,b+.02,2.80,3.64,.09),(36,38,40),.4); p.put(rr(u,z,a+.01,b-.01,2.83,3.61,.07),gl,.08)
            D=np.hypot(u-1.03,z-2.25); p.put(D<.165,(226,222,214)); p.put(D<.135,(170,50,50)); p.put(D<.05,(226,222,214)); q=rr(u,z,.56,1.46,1.92,2.08,.01); p.put(q,(34,84,160)); MK.text(p,q,u,z,.64,1.95,.105,"708 014-6",W_,width=.74,bold=.01); MK.text(p,al,u,z,.18,1.755,.115,"92 54 2708 014-6",(40,24,26),width=1.62,bold=.012)
            [louv(p,rr(u,z,a,b,1.40,1.62,.02),z,.07,.5,.45) for a,b in ((.20,.76),(.80,1.34),(1.38,1.92))]
        elif p.w in(0,3): p.put(rr(u,z,.06,l-.06,2.66,3.62,.06),(36,38,40),.4); p.put(rr(u,z,.09,l-.09,2.69,3.59,.05),gl,.08); p.seam((np.abs(u-.03)<.014)|(np.abs(u-l+.03)<.014),.5); p.put(z<1.52,(120,120,112))
        else: p.put(rr(u,z,.12,l-.12,2.90,3.64,.07),(36,38,40),.4); p.put(rr(u,z,.15,l-.15,2.93,3.61,.05),gl,.08); p.put(rr(u,z,.20,l-.20,3.44,3.58,.02),(140,148,150),.3)
        p.weather(3.7,light=0,dirt=.4)
    block("h1",.90,4.34,.98,1.28,2.76,hood(.90,4.34,.90),crown=.03,edge=.04); block("h2",6.60,8.48,.98,1.28,2.72,hood(6.60,8.48,8.48),crown=.03,edge=.04)
    prism("cab",[(4.16,.98),(4.58,1.42),(6.66,1.42),(6.94,-.98),(6.51,-1.42),(4.44,-1.42)],1.31,3.74,cab,lean=lambda z:1-.155*np.clip((z-2.80)/.90,0,1))
    prismoid("roof",(4.20,6.90,1.34),(3.84,7.24,.86),3.68,4.04,(204,62,56)); prim("cyl",(X(5.95),0,4.10),(.95,.95,.16),(196,58,54),.5); horn(X(4.7),.3,4.12,1); prim("cyl",(X(5.0),.15,4.16),(.06,.06,.26),(40,90,170),.5)
    prim("cyl",(X(2.38),.45,3.44),(.21,.21,1.30),(38,38,40),.6); prim("cyl",(X(2.38),.45,2.86),(.27,.27,.16),(38,38,40),.6)
    bx(.60,L-.60,-1.42,1.42,1.20,1.28,G_,.7); bx(.64,L-.64,-.94,.94,.60,1.21,(92,90,82),.8)
    for q in (-1,1):
        for a,b,z0,c in ((3.72,5.44,.58,G_),(5.48,6.36,.58,(182,180,168)),(3.02,3.66,.56,(160,158,146)),(1.52,2.05,.84,G_),(7.45,8.02,.84,G_)): bx(a,b,q*1.30-.09,q*1.30+.09,z0,1.20,c,.7,.03)
        [bx(a,a+.5,q*1.395-.006,q*1.395+.006,.66,.78,(96,94,86),.7) for a in (5.7,)]
        bx(1.60,1.94,q*1.30-.07,q*1.30+.07,.46,.86,G_,.7); bx(7.52,7.9,q*1.30-.07,q*1.30+.07,.46,.86,G_,.7)
        for a,b,c in ((.76,1.46,1),(L-1.36,L-.66,-1)):
            bx(a,b,q*1.28-.13,q*1.28+.13,.50,.55,YEL,.6); [bx(b-.34 if c>0 else a,b if c>0 else a+.34,q*1.28-.12,q*1.28+.12,h-.03,h,(150,148,138),.7) for h in (.78,1.0)]; bx(a-.06 if c>0 else b,a if c>0 else b+.06,q*1.28-.14,q*1.28+.14,.38,1.20,G_,.7)
        RLc=(206,208,202)
        for pts in (((4.30,1.28),(4.30,2.32),(4.09,2.41),(1.89,2.41),(1.48,2.01),(1.48,1.0)),((6.72,1.28),(6.72,2.41),(7.58,2.41),(7.98,2.05),(7.98,1.0))): chain([(a,q*1.41,z) for a,z in pts],RLc)
        chain([(4.30,q*1.41,1.72),(1.50,q*1.41,1.72)],RLc,.032); chain([(6.72,q*1.41,1.72),(7.98,q*1.41,1.72)],RLc,.032); [chain([(a,q*1.41,1.28),(a,q*1.41,2.41)],RLc,.032) for a in (3.2,2.0,7.55)]
        for a,c in ((.62,1),(L-.62,-1)): chain([(a+c*.72,q*1.41,1.0),(a+c*.72,q*1.41,1.72),(a+c*.12,q*1.38,1.76),(a,q*1.30,2.36),(a,q*.72,2.36),(a,q*.72,1.28)],RLc)
    axles((2.175,7.275),y=1.12,col=(160,158,146)); beams(G_,plough=(G_,YEL),s=.50,z=(.40,1.20),w=1.40)
    [lampbox(a,q,.96,1.24,1.36,2.04,RD,1.86,1.56,r=.105,d=.13) for a in (.56,L-.69) for q in (-1,1)]; [plate(a,.42,1.60,.17,"708 014-6",(34,60,120)) for a in (.50,L-.55)]
def box_cab(s0,s1,w,z0,z1,fn,lean=None): prism("cab",[(s0,w),(s1,w),(s1,-w),(s0,-w)],z0,z1,fn,lean)                     # walls 0 left, 1 at s1, 2 right, 3 at s0
def c704():
    """704 with the cream band solved on "Tabor (49509029913)", square from the side (3.20 m wheelbase, 7.54 m over the buffers written on it); ends after
    "Lokomotivní depo Praha-Vršovice, lokomotiva 704.006-6" and "20250804 České dráhy 704014" (Najbrt 2). Najbrt 1.2 as described for 2026, no picture seen."""
    RC=LIV=="cervenokremova"; N2=LIV=="najbrt2"; R_=(126,34,50); CR_=(216,208,194); W_=(222,226,226); GR=(210,213,214); F_={"cervenokremova":(104,100,88),"najbrt2":(34,50,108),"najbrt1_2":(60,63,66)}[LIV]; DN=(30,46,104)
    def bands(p,z):
        if RC: p.put(z>0,R_); p.put((z>1.67)&(z<2.28),CR_)
        elif N2: p.put(z>0,SKY); p.put(z<1.74,W_); p.put(z>2.32,W_); p.put(z>2.47,DN)
        else: p.put(z>0,GR)
    F=(1.48,2.43); LV=[(.62,.36,[F]),(1.11,.36,[F]),(1.66,.36,[F]),(2.12,.36,[F]),(2.67,.36,[(1.48,1.93),(2.00,2.42)]),(3.13,.34,[(1.74,2.17)])]
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out); g=~fl&(i<.4); ay=p.ay; yy=p.y*(1 if out==a else -1); lg=out<L/2
            if LIV=="najbrt1_2" and lg: t=1.42+1.2*np.clip((i-.45)/2.6,0,1); p.put(fl&(i>.45)&(z<2.45),SKY); p.put(fl&(i>.45)&(z<t),NAVY)
            if lg:
                for a_,w_,rows in LV:
                    for z0,z1 in rows: q=fl&(s>a_)&(s<a_+w_)&(z>z0)&(z<z1); p.seam(q,.55 if RC else .9); louv(p,q,z,.085,.6,.40 if RC else .62)
                [p.seam(fl&(np.abs(s-c)<.012)&(z>1.40),.5) for c in (1.04,1.54,2.07,2.58,3.08)]; q=g&(ay<.50)&(z>1.50)&(z<2.34); p.put(q,(30,32,34)); louv(p,q,z,.10,.5,.6)
                MK.text(p,g,yy,z,-.88,2.40,.12,"704 007-4" if RC else "704 014-0",WHITE,width=.62,bold=.012); cdlogo(p,g,yy,z,-.90,2.02,.19,WHITE if not RC else R_)
            else:
                louv(p,fl&(s>6.04)&(s<6.38)&(z>1.88)&(z<2.33),z,.085,.6,.36 if not N2 else .62); D=np.hypot(s-6.56,z-2.08); p.put(fl&(D<.12),(112,60,48) if RC else (200,60,60)); p.put(fl&(D<.085),(80,40,34) if RC else (226,214,210)); p.seam(fl&(np.abs(s-5.95)<.012),.5)
                [louv(p,g&(yy>c)&(yy<c+.34)&(z>1.94)&(z<2.34),z,.075,.5,.5) for c in (-.42,.10)]; cdlogo(p,g,yy,z,-.90,2.10,.19,WHITE if not RC else R_); [p.seam(g&(np.abs(yy-c)<.012),.6) for c in (-.60,.0,.66)]; MK.text(p,g,yy,z,-.52,1.56,.13,"704 007-4" if RC else "704 014-0",(34,44,84) if not RC else WHITE,width=.66,bold=.012)
            p.weather(2.6,light=0,dirt=.9)
        return f
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; bands(p,z); fc=(206,206,200) if RC else (40,52,96); gl=(66,78,84); N2 and p.put(z>2.47,DN)
        if p.w in(0,2):
            v=u if p.w==0 else l-u                                                      # metres from the wall at the long hood
            for a,b in ((.20,.64),(.82,1.26),(1.33,1.77)): p.put(rr(v,z,a-.03,b+.03,2.44,3.37,.08),fc,.4); p.put(rr(v,z,a,b,2.47,3.34,.06),gl,.08)
            p.seam(rr(v,z,.14,.72,1.38,3.42,.03)&~rr(v,z,.165,.695,1.405,3.395,.03),.45); [p.put((np.abs(v-c)<.018)&(z>1.5)&(z<2.95),(200,202,200)) for c in (.10,.75)]
            p.c[(v>.85)&(v<1.86)&(z>1.72)&(z<2.22)&(np.mod(z,.10)<.03)]*=.78; c=1.17 if p.w==0 else l-1.52
            if RC: p.put((u>c)&(u<c+.35)&(z>1.92)&(z<2.18),(138,52,48))
            cdlogo(p,al,u,z,c+.03,1.96,.17,WHITE if LIV!="najbrt1_2" else NAVY)
            RC or MK.text(p,al,u,z,(.80 if p.w==0 else .12),1.52,.11,"CZ-ČD 98 54 4 704 014-0",(34,44,84),width=1.0)
        else:
            y=u-l/2; ay=np.abs(y); p.put((ay>.10)&rr(ay,z,.14,1.27,2.68,3.40,.07),fc,.4); p.put(rr(ay,z,.17,1.24,2.71,3.37,.05),gl,.08); p.put(rr(ay,z,.20,1.20,3.20,3.35,.02),(140,148,150),.3); p.put(rr(ay,z,1.06,1.32,2.16,2.60,.06),fc,.4); p.put(rr(ay,z,1.09,1.29,2.19,2.57,.05),gl,.08)
        p.weather(3.5,light=0,dirt=.7)
    block("h1",.52,3.90,.98,1.33,2.57,hood(.52,3.90,.52),crown=.03,edge=.05); block("h2",5.74,6.94,.98,1.33,2.57,hood(5.74,6.94,6.94),crown=.03,edge=.05); box_cab(3.86,5.78,1.39,1.33,3.50,cab)
    rf={"cervenokremova":(122,74,66),"najbrt2":DN,"najbrt1_2":(168,172,175)}[LIV]; bx(3.66,3.90,-.17,.17,2.58,3.50,R_ if RC else (DN if N2 else GR)); trap(X(6.10),X(3.42),1.52,3.48,3.73,rf,.05,.80,tuple(int(c*1.1) for c in rf)); bx(3.46,6.06,-1.46,1.46,3.44,3.49,tuple(int(c*.5) for c in rf)); horn(X(5.9),.45,3.80,-1); prim("cyl",(X(5.5),.1,3.84),(.06,.06,.26),(40,90,170),.5)
    for a,e,y in ((.64,1,-.30),(L-.72,-1,0)): prim("cyl",(X(a),y,2.74),(.16,.24,.24),DN if N2 else (70,72,70),.5,axis="x"); prim("cyl",(X(a-e*.09),y,2.74),(.02,.19,.19),(216,218,210),.15,axis="x")
    c=R_ if RC else (DN if N2 else RA); [chain([(a,q*.86,2.60),(a,q*.86,2.70),(b,q*.86,2.70),(b,q*.86,2.60)],c,.035) for a,b in ((.8,3.7),(5.95,6.8)) for q in (-1,1)]
    bx(.50,L-.50,-1.40,1.40,1.26,1.33,F_); bx(.55,L-.55,-.92,.92,.62,1.27,tuple(int(c*.55) for c in F_),.8); tk=(126,132,126) if RC else F_; bx(2.98,4.06,-1.33,1.33,.62,1.25,tk,.7,.03)
    for q in (-1,1):
        for a,b in ((1.40,1.94),(5.58,6.08)): bx(a,b,q*1.28-.08,q*1.28+.08,.98,1.27,F_,.7); bx(a if a<3 else a+.14,b-.14 if a<3 else b,q*1.28-.07,q*1.28+.07,.56,1.0,F_,.7)
        for h in (.42,.82,1.10): bx(4.10,4.56,q*1.27-.12,q*1.27+.12,h-.03,h,YEL if N2 or h>.5 else (196,160,60),.6)
        for a,b in ((.62,1.38),(6.10,6.86)): bx(a,b,q*1.26-.12,q*1.26+.12,.44,.48,(196,164,64),.6); prim("cyl",(X((a+b)/2),q*1.02,.72),(.42,.34,.34),tuple(int(c*.9) for c in F_),.6,axis="y")
        for a in (.55,L-.55): bx(a-.03,a+.03,q*1.33-.07,q*1.33+.07,.50,1.27,F_)
        Rl=(198,190,176) if RC else RA
        chain([(1.46,q*1.42,.95),(1.46,q*1.42,1.98),(1.95,q*1.42,2.46),(3.45,q*1.42,2.46),(3.52,q*1.42,2.38),(3.52,q*1.42,1.33)],Rl); chain([(1.46,q*1.42,1.68),(3.52,q*1.42,1.68)],Rl,.032); [chain([(a,q*1.42,1.33),(a,q*1.42,2.46)],Rl,.032) for a in (2.14,2.85)]
        for a,b in ((.58,.80),(5.84,6.05),(6.72,6.92)): chain([(a,q*1.41,1.33),(a,q*1.41,1.93),(b,q*1.41,1.93),(b,q*1.41,.96)],Rl)
    axles((2.17,5.37)); beams(F_,plough=(F_ if not RC else (92,92,90),YEL),s=.44,z=(.50,1.30),w=1.34)
    LB=(208,206,200) if not LIV=="najbrt1_2" else GR; [lampbox(a,q,.66,.98,1.36,(1.94 if a<3 or not N2 else 1.80),LB,1.78 if not N2 else 1.62,None if N2 else 1.50,r=.12,d=.10) for a in (.44,L-.55) for q in (-1,1)]
def c794():
    """794.010 after "Lokomotiva 794 010 - 9 obr.02" (nearly square, 7.88 and 3.50 m written on it), obr.04 and obr.06 for the ends."""
    W_=(226,226,218); DN=(34,50,104); RE=(186,46,42)
    def bands(p,z): p.put(z>0,SKY); p.put(z<1.74,W_); p.put(z>2.27,W_); p.put(z>2.42,DN)
    def lampface(p,g,s,e):
        ay,z=p.ay,p.z; D=np.hypot(ay-.90,z-1.6); p.put(g&(D<.165),(28,29,31),.4); p.put(g&(D<.125),(232,232,222) if e>0 else (200,200,192),.1); k=np.array((0,0,1) if e>0 else (1,0,1)); p.k[g&(D<.17)]=k
        p.k[p.flank&(np.abs(s-(.62 if e>0 else L-.46))<.26)&(np.abs(z-1.6)<.15)]=k*.55
    def hood(p):
        s,u,z,fl=coord(p); bands(p,z); g=~fl&(s<1.2); yy=p.y
        for a,b in ((.94,1.66),(1.72,2.42)): q=fl&(s>a)&(s<b)&(z>1.432)&(z<2.405); p.put(q,RE); louv(p,q,z,.13,.3,.8)
        q=fl&(s>2.66)&(s<3.12)&(z>1.558)&(z<1.989); p.put(q,(190,178,150)); louv(p,q,z,.09,.5,.5); [p.seam(fl&(np.abs(s-c)<.012)&(z<2.42),.5) for c in (.90,2.48,3.20,3.86,4.44)]; [p.put((z>2.48)&(p.ay>.55)&(s>a)&(s<a+.62),(24,34,70)) for a in (.95,1.65,2.6)]
        q=g&(yy>-.34)&(yy<.76)&(z>1.432)&(z<2.315); p.put(q,(28,30,33)); louv(p,q,yy,.09,.5,.7); cdlogo(p,g,yy,z,-.72,1.932,.20,WHITE); MK.text(p,g,yy,z,-.80,2.52,.11,"794 010-9",WHITE,width=.42,bold=.01); lampface(p,g,s,1); p.weather(2.9,light=.03,dirt=.7)
    def nose(p): s,u,z,fl=coord(p); bands(p,z); g=~fl&(s>7); cdlogo(p,g,-p.y,z,-.78,1.951,.20,WHITE); [p.seam(g&(np.abs(p.y-c)<.012)&(z<2.3),.55) for c in (-.25,.30)]; lampface(p,g,s,-1); p.weather(2.9,light=.03,dirt=.7)
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; bands(p,z); gl=(76,90,100); fc=(150,160,176)
        if p.w in(0,2):
            v=u if p.w==0 else l-u                                                      # metres from the wall at the long hood
            p.put(rr(v,z,.04,1.12,2.5,3.197,.04),fc,.4); [p.put(rr(v,z,a,b,2.53,3.16,.03),gl,.08) for a,b in ((.07,.56),(.60,1.08))]; p.put(rr(v,z,1.48,1.99,2.5,3.197,.04),fc,.4); p.put(rr(v,z,1.52,1.95,2.53,3.16,.03),gl,.08)
            p.seam(rr(v,z,1.43,2.10,1.272,3.221,.03)&~rr(v,z,1.455,2.075,1.286,3.197,.03),.5); p.put((v>1.45)&(v<2.08)&(z<1.377),(150,154,156)); [p.put((np.abs(v-c)<.02)&(z>1.346)&(z<2.735),(212,216,216)) for c in (1.39,2.13)]
            a=.10 if p.w==0 else l-1.14; cdlogo(p,al,u,z,a,1.97,.20,WHITE); MK.text(p,al,u,z,a+.42,2.007,.12,"České dráhy",WHITE,width=.66); MK.text(p,al,u,z,a-.02,1.4,.10,"CZ ČD 98 54 4 794 010-9",(34,40,64),width=1.10,bold=.006)
        else:
            y=np.abs(u-l/2); p.put(rr(y,z,.07,1.30,2.627,3.151,.05),(44,60,110),.4); p.put(rr(y,z,.10,1.27,2.649,3.122,.04),gl,.08); p.put(rr(y,z,.13,1.24,2.99,3.103,.02),(130,140,150),.3)
        p.weather(3.5,light=0,dirt=.6)
    block("h1",.65,4.64,1.08,1.33,2.58,hood,crown=.07,edge=.20,rd=.20,d=3); block("h2",6.70,7.50,1.08,1.33,2.58,nose,crown=.07,edge=.20,rd=.20,d=3); box_cab(4.56,6.74,1.42,1.24,3.29,cab,lean=lambda z:1-.05*np.clip((z-2.46)/.8,0,1))
    rf=(82,96,132); trap(X(7.04),X(4.12),1.50,3.27,3.55,rf,.10,.72,tuple(int(c*1.08) for c in rf)); bx(4.20,6.96,-1.42,1.42,3.23,3.28,(30,40,84)); prim("cyl",(X(2.60),.25,2.95),(.18,.18,.62),(176,180,182),.35); prim("cyl",(X(2.60),.25,3.28),(.20,.20,.05),(90,94,96),.5)
    [prim("cyl",(X(4.9+.16*k),.25,3.65),(.24,.14,.14),(70,72,74),.5,axis="x") for k in (0,1)]; prim("cyl",(X(5.3),0,3.63),(.05,.05,.24),(40,90,170),.5)
    for a,e in ((.74,1),(L-.52,-1)): prim("cyl",(X(a),0,2.58),(.22,.30,.30),(40,54,104),.5,axis="x"); prim("cyl",(X(a-e*.12),0,2.58),(.02,.24,.24),(212,214,206),.15,axis="x")
    [chain([(a,q*.80,2.58),(a,q*.80,2.74),(b,q*.80,2.74),(b,q*.80,2.58)],RA,.035) for a,b in ((1.0,1.5),(2.0,4.4)) for q in (-1,1)]
    bx(.46,L-.46,-1.42,1.42,1.24,1.33,DN); bx(.5,L-.5,-.92,.92,.62,1.25,(30,38,70),.8)
    for q in (-1,1):
        for a,b,z0,z1 in ((1.38,1.60,.52,1.24),(2.20,4.10,.66,1.22),(4.68,5.50,.90,1.23),(6.20,6.50,.52,1.24),(.48,.56,.46,1.40),(7.38,7.46,.46,1.40)): bx(a,b,q*1.33-.07,q*1.33+.07,z0,z1,DN,.6,.02)
        louvc=(66,80,120); [bx(a,a+.30,q*1.405-.006,q*1.405+.006,.90,1.14,louvc,.7) for a in (3.55,4.90)]
        for a,b,h in ((5.62,6.10,.94),(5.62,6.10,.56),(.60,1.34,.50),(6.54,7.34,.52)): bx(a,b,q*1.29-.11,q*1.29+.11,h-.035,h,(226,186,70),.6)
        for a in (.52,1.50,6.36,7.38): chain([(a,q*1.38,1.33),(a,q*1.38,2.02)],(214,218,218),.05)
    axles((2.22,5.72),y=1.14,col=(104,92,80)); beams(DN,plough=(DN,(226,186,70)),s=.46,z=(.44,1.33),w=1.40)
def prismoid(name,lo,hi,z0,z1,col,ro=.6):
    """a roof whose sides lean: lo, hi = the rectangles (s0, s1, half width) at its foot and its top"""
    a=[(X(lo[0]),-lo[2],z0),(X(lo[0]),lo[2],z0),(X(lo[1]),lo[2],z0),(X(lo[1]),-lo[2],z0)]; b=[(X(hi[0]),-hi[2],z1),(X(hi[0]),hi[2],z1),(X(hi[1]),hi[2],z1),(X(hi[1]),-hi[2],z1)]; P=Paint(np.zeros(1),np.zeros(1),np.ones(1),np.ones(1),np.zeros(1))
    def quad(k,q,f): p=Paint(*(np.array([v[i] for v in q],float) for i in (0,1,2)),np.ones(4),np.zeros(4)); p.put(p.z>-9,tuple(int(c*f) for c in col),ro); mesh(f"{name}{k}",np.array(q,float),np.array([[0,1,2,3]]),(p.k if MASK else p.c).reshape(-1,3),p.r.ravel(),False)
    quad(9,b,1.0); quad(8,a[::-1],.45); [quad(k,[a[(k+1)%4],a[k],b[k],b[(k+1)%4]],.94) for k in range(4)]
def c799():
    """799.035 solved on "Lokomotiva 799 035-1" (2.80 m wheelbase, 7.24 m over the buffers), the other side after "Lokomotiva 799", ends after "Outside -
    Usti nad Labem (40134416253)". The roof is a visor: its top is longer than its eaves."""
    OB=LIV=="oranzovomodra"; B_=(222,80,32) if OB else SKY; F_=(64,67,70) if OB else NAVY; RF=(94,168,226) if OB else (44,66,130); CW=(216,212,196)
    def bands(p,z): p.put(z>0,B_); OB or p.put(z<1.50,WHITE)
    def hood(a,b,out):
        def f(p):
            s,u,z,fl=coord(p); bands(p,z); i=np.abs(s-out); g=~fl&(i<.4); yy=p.y*(1 if out==a else -1); ft=out<L/2
            if OB and ft: p.put((g|fl&(i<.02))&(z<1.84),CW)
            p.seam(fl&(np.abs(z-1.84)<.012),.55); q=(fl&(p.sg==(1 if ft else -1))&(i>.14)&(i<.64)&(z>1.26)&(z<1.77)); p.put(q,(58,44,38) if OB else (40,56,84)); louv(p,q,z,.08,.4,.75)
            lamps(p,[(1,a) if out==a else (-1,b)],[(.52,1.56),(.76,1.56)],.115,tail=(.76,1.56)); cdlogo(p,g,yy,z,-.18,1.50,.20,(40,42,44) if OB else NAVY); p.weather(2.0,light=0,dirt=.8)
        return f
    def cab(p):
        z,u,l=p.z,p.u,p.l; al=p.ay<9; bands(p,z); OB or p.put(z>2.22,NAVY); fc=(34,36,38) if OB else (190,198,204); gl=(70,80,84)
        if p.w in(0,2):
            for a,b in ((.08,1.20),(1.30,1.84)): p.put(rr(u,z,a,b,2.22,3.09,.10),fc,.4); p.put(rr(u,z,a+.035,b-.035,2.255,3.055,.08),gl,.08)
            p.put(rr(u,z,.09,1.17,2.34,3.07,.03)&~rr(u,z,.115,1.145,2.365,3.045,.02),(206,210,208)); p.put((np.abs(u-.63)<.014)&(z>2.36)&(z<3.05),(200,204,202)); [p.put((np.abs(u-c)<.02)&(z>1.26)&(z<3.05),(32,33,35)) for c in (1.24,1.93)]; p.seam((u>1.27)&(u<1.90)&(np.abs(z-1.28)<.012),.5)
            q=rr(u,z,.18,1.08,1.77,2.00,.03); p.put(q,(236,234,228)); p.seam(q&~rr(u,z,.20,1.06,1.79,1.98,.02),.55); MK.text(p,q,u,z,.25,1.815,.145,"799 035-1" if OB else "799",(172,44,62),width=.76 if OB else .26,bold=.015); OB and p.put((u>.04)&(u<.48)&(z>1.22)&(z<1.45),(228,228,220))
        else:
            y=np.abs(u-l/2); p.put(rr(y,z,.05,1.26,2.24,3.06,.08),fc,.4); p.put(rr(y,z,.085,1.225,2.275,3.025,.06),gl,.08); p.put(rr(y,z,.12,1.18,2.86,3.0,.02),(130,138,140),.3)
        p.weather(3.1,light=0,dirt=.7)
    frame(.55,L-.55,1.38,1.06,1.17,F_,tuple(int(c*.8+10) for c in F_)); block("h1",1.10,2.72,1.0,1.17,1.88,hood(1.10,2.72,1.10),crown=.03,edge=.03); block("h2",4.66,6.10,1.0,1.17,1.88,hood(4.66,6.10,6.10),crown=.03,edge=.03)
    for a,b,h in ((1.13,2.10,2.10),(6.06,5.02,2.10)):                                    # the lids slope down to the ends
        n=8; [bx(a+(b-a)*k/n,a+(b-a)*(k+1)/n,-.98,.98,1.86,1.89+(h-1.89)*(k+.5)/n,tuple(int(c*(.94+.01*(k%2))) for c in B_),.6) for k in range(n)]
    bx(2.10,2.70,-.97,.97,1.86,2.21,B_,.6,.02); bx(4.66,5.02,-.97,.97,1.86,2.19,B_,.6,.02); bx(1.60,2.14,-.40,.40,2.02,2.16,(70,52,46) if OB else (40,60,110),.7)
    box_cab(2.69,4.68,1.34,1.17,3.16,cab); prismoid("roof",(2.69,4.70,1.46),(2.28,5.20,.84),3.12,3.60,RF); prim("cyl",(X(2.52),.18,3.20),(.16,.16,.75),(30,31,33),.6); [prim("cyl",(X(2.50),y,3.42),(.05,.17,.17),c,.3,axis="x") for y,c in ((-.1,(216,218,212)),(-.36,(180,50,44)))]
    axles((2.22,5.02),d=.95,y=1.10,col=(54,56,56)); bx(.60,L-.60,-.86,.86,.55,1.08,tuple(int(c*.62) for c in F_),.8); bx(1.85,5.40,-1.02,1.02,.44,.82,tuple(int(c*.85) for c in F_),.7,.02); bx(3.0,4.5,-1.0,1.0,.16,.32,(110,112,112),.7,.03)
    for q in (-1,1):
        for a,b in ((1.10,1.62),(5.58,6.06)): bx(a,b,q*1.28-.08,q*1.28+.08,.58,1.06,tuple(int(c*1.12) for c in F_),.7,.03)
        c=4.27 if q>0 else 3.02 if False else 4.27
        for a,b,hs in ((4.05,4.50,(.34,.64,.95)),(.66,1.06,(.32,.60,.89)),(6.10,6.44,(.32,.60,.89))): [bx(a,b,q*1.29-.11,q*1.29+.11,h-.03,h,(232,206,60),.6) for h in hs]; [bx(d-.02,d+.02,q*1.29-.11,q*1.29+.11,.28,1.1,F_,.7) for d in (a,b)]
        for a,b in ((.62,.84),(1.30,1.52),(5.78,6.0),(6.36,6.58)): chain([(a,q*1.30,1.17),(a,q*1.30,1.70),(b,q*1.30,1.70),(b,q*1.30,1.17)],(52,54,56),.04)
    beams(F_,plough=(F_,YEL),s=.48,z=(.44,1.17),w=1.34,rect=False)
def c703():
    """703.602 of RegioJet: shape solved on "703 602 Smichov" (square from the side), today's paint after "RegioJet 703 602-3"."""
    R_=(164,34,38); G_=(72,86,104); W_=(226,228,228)
    def bands(p,z): p.put(z>0,R_); p.put((z>1.95)&(z<2.10),W_)
    def hood(p):
        s,u,z,fl=coord(p); bands(p,z); g=~fl&(s<1.3); ay=p.ay
        for a,b in ((1.11,1.33),(1.55,1.78),(2.04,2.25),(2.47,2.69),(2.94,3.15),(3.36,3.58)): [louv(p,fl&(s>a)&(s<b)&(z>c)&(z<c+.21),z,.055,.5,.45) for c in (1.53,2.39)]; p.seam(fl&(z>1.34)&(z<2.72)&((np.abs(s-a+.08)<.010)|(np.abs(s-b-.08)<.010)),.62)
        q=g&(ay<.24)&(z>1.62)&(z<2.52); p.put(q,(54,30,32)); louv(p,q,z,.07,.5,.55); p.weather(2.9,light=0,dirt=.4)
        D=np.hypot(ay-.58,z-1.66); p.k[g&(D<.17)]=(0,0,1); p.k[fl&(s<.98)&(np.abs(z-1.66)<.15)]=(0,0,.55)
    def cab(p):
        z,u,l=p.z,p.u,p.l; bands(p,z); gl=(84,96,100); al=p.ay<9
        if p.w in(0,2):
            v=u if p.w==0 else l-u; p.put(rr(v,z,.54,1.88,2.20,2.98,.06),(44,40,42),.4); p.put(rr(v,z,.57,1.85,2.23,2.95,.04),gl,.08); p.put(rr(v,z,1.20,1.225,2.23,2.95,.0),(200,204,204)); MK.text(p,al,u,z,(.24 if p.w==0 else l-1.0),1.72,.10,"CZ-RJ 98 54 4 703 602-3",W_,width=.80,bold=.006)
        elif p.w==3: y=np.abs(u-l/2); p.put(rr(y,z,.84,1.24,2.22,2.98,.08),(44,40,42),.4); p.put(rr(y,z,.87,1.21,2.25,2.95,.06),gl,.08)
        else: y=np.abs(u-l/2); p.put(rr(y,z,.06,1.16,2.22,2.92,.06),(44,40,42),.4); p.put(rr(y,z,.09,1.13,2.25,2.89,.05),gl,.08); D=np.hypot(y-.95,z-1.62); p.put(D<.13,(120,40,42)); p.put(D<.10,(206,200,190),.1); p.k[D<.16]=(1,0,1)
        if p.w in(0,2): v=u if p.w==0 else l-u; p.k[(v>l-.14)&(np.abs(z-1.62)<.14)]=(.55,0,.55)
        p.weather(3.1,light=0,dirt=.4)
    block("h1",.71,4.14,.74,1.23,2.80,hood,crown=.07,edge=.12,rd=.10,d=4); box_cab(4.10,6.04,1.36,1.23,3.18,cab); block("roof",4.06,6.08,1.38,3.10,3.34,lambda p:(p.put(p.z>0,tuple(int(c*1.04) for c in R_)),p.weather(3,light=0,dirt=.3)),crown=.08,edge=.13,rd=.12,d=4)
    for q in (-1,1): [prim("cyl",(X(.70+.05*k),q*.58,1.66),(.06,.26-.02*k,.26-.02*k),c,.4,axis="x") for k,c in enumerate(((232,226,200),R_,R_))]; rod((X(.72),q*.70,2.82),(X(3.7),q*.70,2.76),.045,(46,40,44)); rod((X(.60),q*.35,2.84),(X(.72),q*.70,2.82),.045,(46,40,44)); bx(4.60,5.36,min(q*1.36,q*1.58),max(q*1.36,q*1.58),3.05,3.08,(140,34,38))
    prim("cyl",(X(.66),0,2.74),(.12,.30,.30),(120,122,122),.4,axis="x"); prim("cyl",(X(.59),0,2.74),(.02,.26,.26),(222,224,218),.15,axis="x"); bx(3.75,4.02,-.16,.16,2.80,3.30,(176,182,186),.5,.03); horn(X(3.1),.1,3.0,1)
    frame(.50,L-.68,1.38,.94,1.23,G_)
    def fr(p): s,u,z,fl=coord(p); p.put(z>0,G_); regiojet_word(p,fl,u,z,np.where(p.y>0,2.98,L-3.92),.97,.13,W_,W_); p.weather(3,light=0,dirt=.5)
    block("fr",2.80,4.06,1.40,.80,1.225,fr,crown=0,edge=.02); DG=tuple(int(c*.72) for c in G_); bx(1.0,5.9,-1.02,1.02,.46,.94,DG,.7,.02); bx(3.15,3.92,-1.30,1.30,.34,.74,(96,104,110),.7,.05)
    for q in (-1,1):
        for a,b in ((1.06,1.50),(5.62,6.04)): bx(a,b,q*1.30-.08,q*1.30+.08,.52,1.22,G_,.7,.03)
        for a,b in ((.52,1.04),(6.06,6.52)): [bx(a,b,q*1.26-.12,q*1.26+.12,h-.03,h,(104,114,124),.6) for h in (.26,.58,.90)]
        for a in (.58,1.16,6.44): chain([(a,q*1.26,1.23),(a,q*1.26,1.98),(a+.20 if a<6 else a-.3,q*1.26,1.98),(a+.20 if a<6 else a-.3,q*1.26,1.23)],(50,54,60),.045)
    def ch(p): s,u,z,fl=coord(p); p.put(z>0,G_); g=~fl; p.put(g,W_); p.put(g&(np.mod(p.ay+z*.9,.44)<.22),(186,38,44))
    for a,b in ((.46,.54),(L-.72,L-.64)): block(f"c{a:.1f}",a,b,1.36,.36,1.23,ch,crown=0,edge=.02)
    axles((2.16,5.06),y=1.10,col=(64,74,86)); beams(G_,stairs=None,s=.44,z=(1.14,1.22),w=1.34,rect=False)
if __name__=="__main__": show({"714":c714,"743_2":c743,"740":c740,"730":c730,"708":c708,"704":c704,"794":c794,"799":c799,"703":c703}[N],L)

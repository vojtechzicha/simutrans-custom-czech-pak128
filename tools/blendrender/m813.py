# Two-car units rebuilt by ŽOS Zvolen from the M 152.0: ZSSK 813.0 + 913 "Bageta" and KŽC 813.2 + 913.2 "Mravenec". 28.82 m a pair.
# A car has x=0 at the joint and its cab at +x, m = metres from the buffers, 14.41 m; u = metres from the middle of the old 12.9 m
# body, whose doors, windows and axles are those of m152.py. The low floor of the 913.2, both faces and the roofs after
# "SK Class 813 037-3, Trenčín", "913.042 Holic", "813.201 KŽC Praha Masarykovo nádraží 2019-03-25 01 / 05", "913 202 CZ-KZC
# Praha-Satalice", "813.201, Praha-Vysočany" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=14.41; N=.53; C=N+6.45                                            # buffers, middle of the old body
SK=FAM=="zssk/813"
SEC=section([(.33,1.30),(.64,1.47),(.95,1.53),(1.9,1.53),(2.5,1.515),(3.0,1.47)],3.45,2.25)
NZ,NB=([.33,.60,.95,1.30,1.90,2.95,3.05,3.25,3.40,3.45],[.14,.05,0,0,.03,.24,.27,.42,.62,.85]) if SK else ([.33,.60,.95,1.30,1.90,2.95,3.10,3.28,3.40,3.45],[.16,.05,0,0,.06,.34,.44,.66,.95,1.35])
def nose(z): return N+float(np.interp(z,NZ,NB))
DOOR=(4.74,5.65); WINS=[(-4.47,-3.15),(-2.94,-1.62),(-1.43,-.11),(.11,1.43),(1.62,2.94),(3.15,4.47)]
R_=(178,24,32); GR=(150,156,160); RG=(176,180,182); PB=(18,92,172); PR=(192,28,38); PW=(212,215,217); K=(24,26,30)
CAR=["813"]; TAIL=[False]
def drop(u):                                                        # how far the bands of the 913.2 come down round its low floor
    return .60*(np.clip((u+2.35)/.45,0,1)-np.clip((u-2.05)/.45,0,1))

def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; m=L-x; u=C-m; flank=p.flank; f=(p.nx>.30)&(m<1.9); control=CAR[0]=="913"; p.put(z>0,WHITE)    # u > 0 towards the cab
    if SK:
        p.put(z<5,R_); p.put(z<1.80,PW); p.put(z<1.10,GR); p.put(z>3.02,RG)
        doors=[(DOOR[0],DOOR[1])]+([] if control else [(-DOOR[1],-DOOR[0])]); wins=WINS+([(-5.95,-4.68)] if control else [])
        for s in (1,-1):
            q=p.side(s)
            for a,b in wins: p.win(q,u,a+.04,b-.04,1.98,2.80,.07,frame=.05,fcol=(40,42,46)); p.put(q&rr(u,z,a+.07,b-.07,2.47,2.52,.01),(120,124,128),.4)
            for a,b in doors: d=q&(u>a)&(u<b)&(z>.68)&(z<2.95); p.put(d,R_,.4); p.win(q,u,a+.24,b-.24,1.62,2.78,.10,frame=.03); p.seam(q&((np.abs(u-a)<.022)|(np.abs(u-b)<.022))&(z<2.95),.4); p.put(q&rr(u,z,a+.28,b-.28,1.22,1.46,.02),(222,186,40))
            p.win(q,u,5.80,6.14,1.98,2.84,.05,frame=.04,fcol=BLACK,lit=False); c=-s*(L-(C-3.9)); p.word(q,p.seen,c-.40,c+.40,1.26,1.56,(206,96,32),size=.12)
            p.put(q&(z>.92)&(z<1.0)&(noise(u,z,.10,11)>.66),(96,100,104))
        p.put(f&(z>1.84)&(z<3.02),R_); g=f&rr(ay,z,.07,1.27,1.96,2.88,.10); p.put(g,BLACK,.25); h=f&rr(ay,z,.11,1.22,2.01,2.83,.08); p.put(h,(58,68,78),.06); p.put(h&(z>2.38),(176,168,142),.3)
        for s in (-1,1): p.put(g&(np.abs(yy-s*.62-(2.86-z)*.30)<.018)&(z>2.2),(18,18,20))
        o=f&(np.hypot(ay/1.8,z-3.17)<.11); p.put((p.nx>.05)&(m<2)&(np.hypot(ay/1.8,z-3.17)<.115),(34,36,39),.3); p.put((p.nx>.05)&(m<2)&(np.hypot(ay-.10,z-3.17)<.075),(216,214,204),.1)
        lamps=((.80,(246,240,214),(226,52,44)),(1.08,(206,206,200),(206,206,200))); Z=1.60
        p.word(f,yy,-1.24,-.70,1.28,1.40,(40,42,46),size=.06,much=.46); p.put(f&(np.hypot(yy-.05,(z-1.54)*1.2)<.11)&(np.hypot(yy-.09,(z-1.50)*1.2)>.07),(206,96,32)); p.put(f&(z<1.18),GR); p.put((m<1.4)&(z<.56)&(z>.30),YEL); st=(m<1.4)&(z<.56)&(np.mod(np.where(flank,m,yy)+z,.44)<.22); p.put(st,K)
    else:
        dr=drop(u) if control else 0*u; zz=z+dr; p.put(z<5,PB); p.put(zz<2.96,K); p.put((z<2.96)&(z>1.9),K); p.put(zz<1.84,PW); p.put(zz<1.30,PR); p.put(z<.62,PR); p.put((z>3.02),PB)
        for s in (1,-1):
            q=p.side(s)
            if control:
                for a,b,lo in ((-5.75,-4.45,0),(-4.15,-2.75,0),(-1.85,-.92,.55),(.92,1.85,.55),(2.90,4.25,0)): p.win(q,u,a,b,1.98-lo,2.78,.07,frame=0); p.put(q&rr(u,z,a,b,2.44,2.50,.01),(74,78,84))
                a,b=-.76,.76; d=q&(u>a-.08)&(u<b+.08)&(z>.44)&(z<2.95); p.put(d,(206,210,212)); d=q&(u>a)&(u<b)&(z>.50)&(z<2.90); p.put(d,K,.3); [p.win(q,u,c-.27,c+.27,.95,2.74,.05,frame=0) for c in (-.38,.38)]; p.put(q&(np.abs(u)<.016)&(z<2.9)&(z>.5),(92,96,102)); p.put(q&(np.hypot(u-.12,z-1.5)<.05),(70,190,90))
            else:
                for a,b in WINS: p.win(q,u,a+.04,b-.04,1.98,2.78,.07,frame=0); p.put(q&rr(u,z,a+.04,b-.04,2.44,2.50,.01),(74,78,84))
                for a,b in (DOOR,(-DOOR[1],-DOOR[0])): p.put(q&(u>a-.07)&(u<b+.07)&(z>.68)&(z<2.96),(206,210,212)); p.put(q&(u>a)&(u<b)&(z>.70)&(z<2.93),K,.3); p.win(q,u,a+.20,b-.20,1.2,2.76,.06,frame=0); p.put(q&(np.hypot(u-a-.10,z-1.5)<.05),(70,190,90))
            w=q&poly(u,z,[(5.74,1.66),(6.02,1.66),(6.24,1.98),(6.10,2.88),(5.74,2.88)]); p.put(w,(40,48,56),.1)
            for off,col in ((-1.2,(28,110,190)),(-2.1,(200,44,56)),(-3.1,(70,74,80))): c=-s*(L-(C+off+(3.4 if not control else 4.9))); p.word(q,p.seen,c-.32,c+.32,1.42,1.72,col,size=.10,much=.42)
        b=(m<1.62-.30*np.clip(z-1.9,-1,1))&(z>1.80)&(z<3.05); p.put(b&flank&(m<1.05+.25*(z-1.8)),PB); p.put(f&(z>1.28),PW); V=1.94-.34*np.clip((1.05-ay)/.75,0,1); p.put(f&(z>V-.12),PB); p.put(f&(z>1.28)&(ay<.62-.55*np.clip((1.62-z)/.34,0,1)+.02),PB)
        ws=f&(ay<1.24-.05*(z-2))&(z>V+.04)&(z<2.94); p.put(ws,BLACK,.25); g=ws&(ay<1.17-.05*(z-2))&(z>V+.11)&(z<2.88); p.put(g,(58,70,82),.06); p.put(g&(z>2.50),(196,202,202),.25); p.put(g&(ay<.46)&(z>1.90)&(z<2.04)&(noise(p.y,z,.06,3)>.46),(232,98,40)); p.put(g&(ay<.018)&(z>2.1),(30,32,36))
        for s in (-1,1): p.put(ws&(np.abs(yy-s*.72+(2.90-z)*.55*s)<.020)&(z>2.40),(16,16,18))
        p.put((p.nx>.05)&(m<2)&(np.hypot(ay,z-3.22)<.085),(216,214,204),.1); lamps=((1.02,(246,240,214),(226,52,44)),); Z=1.56; p.word(f,yy,-.34,.34,1.42,1.56,(226,230,232),size=.06,much=.44)
        p.put(f&(z<1.28),(140,144,148)); p.put((m<1.5)&(z<.74)&(z>.42),PR); p.put(f&(ay>1.10)&(z<1.28),PR); p.put((m<1.4)&(z<.42),YEL)
    for Y,c1,c2 in lamps: D=np.hypot(ay-Y,z-Z); p.put(f&(D<.135),(26,27,30),.3); p.put(f&(D<.095),c2 if TAIL[0] else c1,.1)
    Y=.90 if SK else 1.02; D=np.hypot(ay-Y,z-Z); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.06)&(p.nx<=.30)&(np.abs(z-Z)<.13)&(m<1.4)]=(0,0,.5)
    rib=(z>3.08)&(m>1.9); p.c[rib&(np.abs(np.mod(p.y+.13,.26)-.13)<.028)]*=.76
    p.weather(3.06,light=.12 if SK else 0,soot=[(L-(C+3.4),-.3,1.4,.6,.45)] if not control else [],ends=(-1,L-1.7))
def cut(x,y,z):
    m=L-x; u=C-m; lo=np.where((m<1.34),.33,.885); d=((u>DOOR[0]-.02)&(u<DOOR[1]+.02))|((u<-DOOR[0]+.02)&(u>-DOOR[1]-.02)&(CAR[0]=="813")); lo=np.where(d&(np.abs(y)>1.25)&(m>=1.34),.66,lo)
    if CAR[0]=="913" and not SK: lo=np.where(np.abs(u)<1.95,.42,lo)
    return z<lo

def car(kind,tail=False):
    def f():
        CAR[0]=kind; TAIL[0]=tail; hull(SEC,lambda z:(L-nose(z),.26 if SK else .40,3.2 if SK else 2.8,.06 if SK else .12),lambda z:(.30,.03,8,0),paint,cut); X=lambda u:L-C+u; rc=RG if SK else PB; dk=tuple(int(c*.85) for c in rc)
        for k in range(4): a=.01+.073*k; box(a,a+.045,-1.30+.04*(k%2),1.30-.04*(k%2),.95,3.34-.04*(k%2),((46,48,52) if k%2 else (30,32,35)) if SK else ((150,156,160) if k%2 else (112,118,124)),.9)
        buffers(L,1,z=1.03,y=.875,rect=True,col=(44,45,48),reach=N-.04); hook(L-.08,1,1.0); hoses(L-N+.06,1); [axle(X(a)) for a in (-4.0,4.0)]
        box(.5,L-1.4,-1.15,1.15,.66,.95,(24,23,22)); low=kind=="913" and not SK; box(X(-2.6),X(2.6),-1.05,1.05,.34,.80,(38,37,36),.8,.05) if not low else box(X(-1.9),X(1.9),-1.40,1.40,.34,.46,(30,30,31),.8,.02)
        for s in (-1,1):
            if kind=="813": box(X(-2.5),X(1.6),s*1.42-.04,s*1.42+.04,.40,.90,GR if SK else (54,56,60),.6,.02); box(X(-5.2)-.5,X(-5.2)+.5,s*1.38-.12,s*1.38+.12,.50,.57,(70,70,70))
            box(X(5.2)-.5,X(5.2)+.5,s*1.38-.12,s*1.38+.12,.50,.57,(70,70,70)); box(L-N-.66,L-N-.56,s*1.62-.07,s*1.62+.07,2.0,2.5,(24,25,28),.5,.03)
        if SK:
            box(L-2.05,L-.98,-.62,.62,3.32,3.60,(206,209,210),.45,.06); [box(L-1.03,L-.97,y-.05,y+.05,3.40,3.54,(44,46,50),.6) for y in (-.45,-.27,-.09,.09,.27,.45)]; [horn(L-1.05,y,3.50) for y in (-.78,.78)]
            for u in (-4.2,-1.4,1.4) if kind=="913" else (-4.4,-2.2,0): box(X(u)-.25,X(u)+.25,-.16,.16,3.42,3.50,(160,163,165),.5,.02)
            if kind=="813": prim("cyl",(X(2.9),-.45,3.58),(.18,.18,.36),(112,84,62),.6)
        else:
            box(L-2.2,L-1.15,-.56,.56,3.30,3.58,rc,.45,.09); [box(L-1.62+.14*k,L-1.54+.14*k,-.44,.44,3.565,3.59,(20,30,54),.6) for k in range(3)]; box(.34,1.5,-1.1,1.1,3.30,3.54,rc,.45,.06)
            a,b=((-3.9,-.6) if kind=="813" else (.2,3.9)); box(X(a),X(b),-.92,.92,3.34,3.62,dk if kind=="913" else (196,206,214),.45,.08); [fan(X(a+.6+.8*k),0,3.63,.46) for k in range(int((b-a-.6)/.8))]
            if kind=="813": prim("cyl",(X(2.2),-.45,3.58),(.18,.18,.30),(92,90,88),.6)
        prim("cyl",(X(-2.8),.3,3.60),(.045,.045,.34),(206,208,208),.5)
    return f
if __name__=="__main__":
    run([(car("813"),L,False),(car("913",True),L,True)] if not os.environ.get("CHECK") or not os.environ.get("KIND") else [(car(os.environ["KIND"]),L,False)],
        check=dict(side=(L/2,1.9,16),photos=[("front",(L+5.4,-3.6,1.7),(L-2.0,-.1,1.9),38),("left",(L+5.4,3.6,1.7),(L-2.0,.1,1.9),38),("roof",(L+18,12,15),(L/2+.6,0,1.9),58)]))

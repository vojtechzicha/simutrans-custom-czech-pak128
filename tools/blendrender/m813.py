# Two-car units rebuilt by ŽOS Zvolen from the M 152.0: ZSSK 813.0 + 913 "Bageta" and KŽC 813.2 + 913.2 "Mravenec". 28.82 m a pair.
# A car has x=0 at the joint and its cab at +x, m = metres from the buffers, 14.41 m; u = metres from the middle of the old 12.9 m
# body, whose doors, windows and axles are those of m152.py. The low floor of the 913.2, both faces and the roofs after
# "SK Class 813 037-3, Trenčín", "913.042 Holic", "813.201 KŽC Praha Masarykovo nádraží 2019-03-25 01 / 05", "913 202 CZ-KZC
# Praha-Satalice", "813.201, Praha-Vysočany" (Wikimedia Commons); places along the sides solved again on 2 January 2027 on "913.042 Holic",
# "813.201, Praha-Čakovice" and "913 202 CZ-KZC Praha-Satalice": windows of the 913.2, skirts, logos, roof boxes.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=14.41; N=.53; C=N+6.45                                            # buffers, middle of the old body
SK=FAM=="zssk/813"
SEC=section([(.33,1.30),(.64,1.47),(.95,1.53),(1.9,1.53),(2.5,1.515),(3.0,1.47)],3.45,2.25)
NZ,NB=([.33,.60,.95,1.30,1.90,2.95,3.05,3.25,3.40,3.45],[.14,.05,0,0,.03,.24,.27,.42,.62,.85]) if SK else ([.33,.60,.95,1.30,1.90,2.95,3.10,3.28,3.40,3.45],[.16,.05,0,0,.06,.34,.44,.66,.95,1.35])
def nose(z): return N+float(np.interp(z,NZ,NB))
DOOR=(4.74,5.65); WINS=[(-4.47,-3.15),(-2.94,-1.62),(-1.43,-.11),(.11,1.43),(1.62,2.94),(3.15,4.47)]
R_=(178,24,32); GR=(150,156,160); RG=(176,180,182); PB=(18,92,172); PR=(192,28,38); PW=(212,215,217); K=(24,26,30)
CAR=["813"]; TAIL=[False]
def drop(u):                                                        # how far the bands of the 913.2 come down round its low floor
    return .60*(np.clip((u+3.31)/.68,0,1)-np.clip((u-1.89)/.79,0,1))
def sides(p,u):
    """each side: mask, metres from left to right as it is seen, e: a place u on the car is e*u there"""
    for s in (1,-1): yield p.side(s),-s*u,-s
ZS=(206,96,32)
def zssk(p,q,v,z,c,zc,r=.15,col=ZS):
    """ZSSK's sign: an open ring with a stroke that leans out of it"""
    a,b=v-c,z-zc; D=np.hypot(a,b); p.put(q&(np.abs(D-r)<r*.17)&~((a<0)&(b<-r*.1)&(b>-r*.95)),col); p.put(q&(np.abs(a-(b+r*.2)*.55)<r*.16)&(b>-r*.9)&(b<r*.55),col)
def winged(p,q,v,z,c,zc,w=.60,col=(70,74,80)):
    """KŽC's winged wheel"""
    a,b=np.abs(v-c),z-zc; p.put(q&(a<w/2)&(np.abs(b-.02)<.055*(1-a/w)),col); p.put(q&(np.hypot(v-c,b+.03)<.075),col); p.put(q&(a<.16)&(b>.05)&(b<.13),(120,124,130))
def pidsign(p,q,v,z,a,z0):
    """the ring of 1993 to 2021 in blue and red, three lines of words"""
    D=np.hypot(v-a-.15,z-z0-.15); p.put(q&(np.abs(D-.13)<.028)&(z>z0+.13),(40,84,160)); p.put(q&(np.abs(D-.13)<.028)&(z<=z0+.13),PR); p.put(q&(D<.075)&(np.abs(z-z0-.15)<.05),PR)
    for k,t in enumerate(("PRAŽSKÁ","INTEGROVANÁ","DOPRAVA")): MK.text(p,q,v,z,a+.36,z0+.21-.095*k,.065,t,(60,78,130),width=(.42,.66,.42)[k],slant=.15)
def esko(p,q,v,z,c,zc):
    """the S of Prague's suburban lines"""
    a,b=v-c,z-zc; p.put(q&(np.hypot(a,b)<.16),(28,92,170)); p.put(q&(np.hypot(a,b)<.11)&((np.abs(b)<.022)|(np.abs(np.abs(b)-.08)<.022)|((a<0)&(b>0)|(a>0)&(b<0))&(np.abs(np.abs(a)-.07)<.022)),(232,236,240))

def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; m=L-x; u=C-m; flank=p.flank; f=(p.nx>.30)&(m<1.9); control=CAR[0]=="913"; p.put(z>0,WHITE)    # u > 0 towards the cab
    if SK:
        p.put(z<5,R_); p.put(z<1.80,PW); p.put(z<1.10,GR); p.put(z>3.02,RG)
        doors=[(DOOR[0],DOOR[1])]+([] if control else [(-DOOR[1],-DOOR[0])]); wins=WINS+([(-5.95,-4.68)] if control else [])
        for s in (1,-1):
            q=p.side(s)
            for a,b in wins: p.win(q,u,a+.04,b-.04,1.98,2.80,.07,frame=.05,fcol=(40,42,46)); (a!=1.62 or not control) and p.put(q&rr(u,z,a+.07,b-.07,2.56,2.62,.01),(168,172,176),.4)
            for a,b in doors: d=q&(u>a)&(u<b)&(z>.68)&(z<2.95); p.put(d,R_,.4); p.win(q,u,a+.24,b-.24,1.62,2.78,.10,frame=.03); p.seam(q&((np.abs(u-a)<.022)|(np.abs(u-b)<.022))&(z<2.95),.4); v=-s*u; c0=-s*(a+b)/2; MK.digit(p,q,v,z,c0+.20,2,PW,1.12,1.44); [p.put(q&(np.abs(v-c0+x0)<.05)&(np.abs(z-1.17)<.05),(222,186,40)) for x0 in (.06,.20)]; p.put(q&(np.abs(v-c0+.13)<.12)&(np.abs(z-1.36)<.045),(206,150,150))
            p.win(q,u,5.80,6.14,1.98,2.84,.05,frame=.04,fcol=BLACK,lit=False); v=-s*u; c=-s*3.72; zssk(p,q,v,z,c,1.50); p.word(q,v,c-.20,c+.20,1.18,1.30,ZS,size=.05,much=.5); MK.text(p,q,v,z,-.75,1.40,.11,"SK-ZSSK 96 56 4 913 042-8" if control else "SK-ZSSK 95 56 7 813 042-3",(60,62,66),width=1.55)
            p.put(q&(z>.92)&(z<1.0)&(noise(u,z,.10,11)>.66),(96,100,104))
        p.put(f&(z>1.84)&(z<3.02),R_); g=f&rr(ay,z,.07,1.27,1.96,2.88,.10); p.put(g,BLACK,.25); h=f&rr(ay,z,.11,1.22,2.01,2.83,.08); p.put(h,(58,68,78),.06); p.put(h&(z>2.38),(176,168,142),.3)
        for s in (-1,1): p.put(g&(np.abs(yy-s*.62-(2.86-z)*.30)<.018)&(z>2.2),(18,18,20))
        o=f&(np.hypot(ay/1.8,z-3.17)<.11); p.put((p.nx>.05)&(m<2)&(np.hypot(ay/1.8,z-3.17)<.115),(34,36,39),.3); p.put((p.nx>.05)&(m<2)&(np.hypot(ay-.10,z-3.17)<.075),(216,214,204),.1)
        lamps=((.80,(246,240,214),(226,52,44)),(1.08,(206,206,200),(206,206,200))); Z=1.60
        MK.text(p,f,yy,z,-1.26,1.26,.13,CAR[0]+" 042-"+("8" if control else "3"),(40,42,46),width=.78,bold=.012); zssk(p,f,yy,z,.03,1.54,.13); p.put(f&(z<1.18),GR); p.put((m<1.4)&(z<.56)&(z>.30),YEL); st=(m<1.4)&(z<.56)&(np.mod(np.where(flank,m,yy)+z,.44)<.22); p.put(st,K)
    else:
        dr=drop(u) if control else 0*u; zz=z+dr; p.put(z<5,PB); p.put(zz<2.96,K); p.put((z<2.96)&(z>1.9),K); p.put(zz<1.90,PW); p.put(zz<1.24,PR); p.put(z<.62,PR); p.put((z>3.02),PB)
        for s in (1,-1):
            q=p.side(s)
            if control:
                for a,b,lo in ((-6.16,-4.91,0),(-4.57,-3.42,0),(-2.66,-1.41,.48),(1.22,1.93,.52),(2.72,3.99,0),(4.39,5.15,0)): p.win(q,u,a,b,1.98-lo,2.78-lo,.07,frame=.035,fcol=(52,55,60)); b-a>1 and p.put(q&rr(u,z,a,b,2.46-lo,2.52-lo,.01),(74,78,84))
                a,b=-.67,.98; d=q&(u>a-.13)&(u<b+.13)&(z>.44)&(z<2.95); p.put(d,(206,210,212)); d=q&(u>a)&(u<b)&(z>.50)&(z<2.90); p.put(d,K,.3); [p.win(q,u,c-.27,c+.27,.95,2.74,.05,frame=0) for c in (-.255,.565)]; p.put(q&(np.abs(u-.155)<.016)&(z<2.9)&(z>.5),(92,96,102)); [p.put(q&(np.hypot(u-c,z-1.5)<.05),(70,190,90)) for c in (.06,.26)]
            else:
                for a,b in WINS: p.win(q,u,a+.04,b-.04,1.98,2.78,.07,frame=.035,fcol=(52,55,60)); p.put(q&rr(u,z,a+.04,b-.04,2.46,2.52,.01),(74,78,84))
                for a,b in (DOOR,(-DOOR[1],-DOOR[0])): p.put(q&(u>a-.07)&(u<b+.07)&(z>.68)&(z<2.96),(206,210,212)); p.put(q&(u>a)&(u<b)&(z>.70)&(z<2.93),K,.3); p.win(q,u,a+.20,b-.20,1.2,2.76,.06,frame=0); p.put(q&(np.hypot(u-a-.10,z-1.5)<.05),(70,190,90))
            w=q&poly(u,z,[(5.74,1.66),(6.02,1.66),(6.24,1.98),(6.10,2.88),(5.74,2.88)]); p.put(w,(40,48,56),.1)
            v,e=-s*u,-s; S_,P_,K_=(1.34,-.27,-1.85) if not control else (3.82,-4.0,-5.38); W_=(226,232,240)
            esko(p,q,v,z,e*S_,1.56); pidsign(p,q,v,z,e*P_-.5,1.42); winged(p,q,v,z,e*K_,1.56); control or winged(p,q,v,z,e*-6.3,1.56,.34)
            A,B=((2.0,"Vlakem po Praze nejrychleji..."),(-2.3,"www.pid.cz & www.kzc.cz")) if not control else ((-4.4,"Bezbariérové cestování je náš cíl..."),(4.1,"www.pid.cz & www.kzc.cz")); MK.text(p,q,v,z,e*A[0]-.97,3.02,.10,A[1],W_,width=1.95,slant=.15); MK.text(p,q,v,z,e*B[0]-.6,3.02,.08,B[1],W_,width=1.2,slant=.15)
            MK.text(p,q,v,z,e*(0 if not control else -2.3)-.6,1.08 if not control else .80,.09,"CZ-KŽC 95 54 5 "+CAR[0]+" 201",W_,width=1.25)
            not control and p.put(q&(u>1.15)&(u<2.05)&(z>.48)&(z<.80)&(np.mod(u,.12)<.06),(96,20,24)); p.put(q&(np.hypot(u+6.0,z-2.72)<.10),(222,226,230)) if 0 else None
        b=(m<1.62-.30*np.clip(z-1.9,-1,1))&(z>1.80)&(z<3.05); p.put(b&flank&(m<1.05+.25*(z-1.8)),PB); p.put(f&(z>1.28),PW); V=1.94-.34*np.clip((1.05-ay)/.75,0,1); p.put(f&(z>V-.12),PB); p.put(f&(z>1.28)&(ay<.38+.55*np.clip((z-1.36)/.40,0,1)),PB)
        ws=f&(ay<1.24-.05*(z-2))&(z>V+.04)&(z<2.94); p.put(ws,BLACK,.25); g=ws&(ay<1.17-.05*(z-2))&(z>V+.11)&(z<2.88); p.put(g,(58,70,82),.06); p.put(g&(z>2.50),(196,202,202),.25); p.put(g&(ay<.46)&(z>1.90)&(z<2.04)&(noise(p.y,z,.06,3)>.46),(20,20,22)); MK.text(p,g,yy,z,-.42,1.91,.11,"Praha",(236,92,44),width=.5); p.put(g&(ay<.018)&(z>2.1),(30,32,36))
        for s in (-1,1): p.put(ws&(np.abs(yy-s*.72+(2.90-z)*.55*s)<.020)&(z>2.40),(16,16,18))
        p.put((p.nx>.05)&(m<2)&(np.hypot(ay,z-3.22)<.085),(216,214,204),.1); lamps=((1.02,(246,240,214),(226,52,44)),); Z=1.56; MK.text(p,f,yy,z,-.17,1.63,.08,"Klárka",(226,230,232),width=.34); MK.text(p,f,yy,z,-.36,1.44,.12,CAR[0]+" 201-1",(226,230,232),width=.72,slant=.15)
        p.put(f&(z<1.28),(140,144,148)); p.put((m<1.5)&(z<.74)&(z>.42),PR); p.put(f&(ay>1.10)&(z<1.28),PR); p.put((m<1.4)&(z<.42),YEL)
    for Y,c1,c2 in lamps: D=np.hypot(ay-Y,z-Z); p.put(f&(D<.135),(26,27,30),.3); p.put(f&(D<.095),c2 if TAIL[0] else c1,.1)
    Y=.90 if SK else 1.02; D=np.hypot(ay-Y,z-Z); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.06)&(p.nx<=.30)&(np.abs(z-Z)<.13)&(m<1.4)]=(0,0,.5)
    rib=(z>3.08)&(m>1.9); p.c[rib&(np.abs(np.mod(p.y+.13,.26)-.13)<.028)]*=.76
    p.weather(3.06,light=.12 if SK else 0,soot=[(L-(C+3.4),-.3,1.4,.6,.45)] if not control else [],ends=(-1,L-1.7))
def cut(x,y,z):
    m=L-x; u=C-m; lo=np.where((m<1.34),.33,.885); d=((u>DOOR[0]-.02)&(u<DOOR[1]+.02))|((u<-DOOR[0]+.02)&(u>-DOOR[1]-.02)&(CAR[0]=="813")); lo=np.where(d&(np.abs(y)>1.25)&(m>=1.34),.66,lo)
    if not SK: a,b,c_,d_=(-2.48,-2.05,1.89,2.28) if CAR[0]=="913" else (-2.88,-2.47,2.63,2.81); lo=np.where((u>a)&(u<d_),np.interp(u,[a,b,c_,d_],[.885,.42,.42,.885]),lo)
    return z<lo

def car(kind,tail=False):
    def f():
        CAR[0]=kind; TAIL[0]=tail; hull(SEC,lambda z:(L-nose(z),.26 if SK else .40,3.2 if SK else 2.8,.06 if SK else .12),lambda z:(.30,.03,8,0),paint,cut); X=lambda u:L-C+u; rc=RG if SK else PB; dk=tuple(int(c*.85) for c in rc)
        for k in range(4): a=.01+.073*k; box(a,a+.045,-1.30+.04*(k%2),1.30-.04*(k%2),.95,3.34-.04*(k%2),((46,48,52) if k%2 else (30,32,35)) if SK else ((150,156,160) if k%2 else (112,118,124)),.9)
        buffers(L,1,z=1.03,y=.875,rect=True,col=(44,45,48),reach=N-.04); hook(L-.08,1,1.0); hoses(L-N+.06,1); [axle(X(a)) for a in (-4.0,4.0)]
        box(.5,L-1.4,-1.15,1.15,.66,.95,(24,23,22)); low=kind=="913" and not SK; box(X(-2.6),X(2.6),-1.05,1.05,.34,.80,(38,37,36),.8,.05) if not low else box(X(-1.9),X(1.9),-1.40,1.40,.34,.46,(30,30,31),.8,.02)
        for s in (-1,1):
            if SK: box(X(-2.0),X(2.9),s*1.42-.04,s*1.42+.04,.40,.90,(188,191,192),.6,.02); [box(X(u_)-.01,X(u_)+.01,s*1.465-.005,s*1.465+.005,.42,.88,(96,98,100),.6) for u_ in (-.9,.6,1.9)]
            if kind=="813": box(X(-5.2)-.5,X(-5.2)+.5,s*1.38-.12,s*1.38+.12,.50,.57,(70,70,70))
            box(X(5.2)-.5,X(5.2)+.5,s*1.38-.12,s*1.38+.12,.50,.57,(70,70,70)); box(L-N-.66,L-N-.56,s*1.62-.07,s*1.62+.07,2.0,2.5,(24,25,28),.5,.03)
        if SK:
            box(.34,1.5,-1.1,1.1,3.30,3.54,rc,.45,.06)
            box(L-2.05,L-.98,-.62,.62,3.32,3.60,(206,209,210),.45,.06); [box(L-1.03,L-.97,y-.05,y+.05,3.40,3.54,(44,46,50),.6) for y in (-.45,-.27,-.09,.09,.27,.45)]; [horn(L-1.05,y,3.50) for y in (-.78,.78)]
            for u in (-4.2,-1.4,1.4) if kind=="913" else (-4.4,-2.2,0): box(X(u)-.25,X(u)+.25,-.16,.16,3.42,3.50,(160,163,165),.5,.02)
            if kind=="813": prim("cyl",(X(2.9),-.45,3.58),(.18,.18,.36),(112,84,62),.6)
        else:
            box(L-2.2,L-1.15,-.56,.56,3.30,3.58,rc,.45,.09); [box(L-1.62+.14*k,L-1.54+.14*k,-.44,.44,3.565,3.59,(20,30,54),.6) for k in range(3)]; box(.34,1.5,-1.1,1.1,3.30,3.54,rc,.45,.06)
            a,b=((-1.45,2.12) if kind=="813" else (.85,5.0)); box(X(a),X(b),-.92,.92,3.34,3.62,dk,.45,.08); [fan(X(a+.6+.8*k),0,3.63,.46) for k in range(int((b-a-.6)/.8))]
            if kind=="813": prim("cyl",(X(-3.2),-.45,3.58),(.18,.18,.30),(92,90,88),.6)
        prim("cyl",(X(-2.8),.3,3.60),(.045,.045,.34),(206,208,208),.5)
    return f
if __name__=="__main__":
    run([(car("813"),L,False),(car("913",True),L,True)] if not os.environ.get("CHECK") or not os.environ.get("KIND") else [(car(os.environ["KIND"]),L,False)],
        check=dict(side=(L/2,1.9,16),photos=[("front",(L+5.4,-3.6,1.7),(L-2.0,-.1,1.9),38),("left",(L+5.4,3.6,1.7),(L-2.0,.1,1.9),38),("roof",(L+18,12,15),(L/2+.6,0,1.9),58)]))

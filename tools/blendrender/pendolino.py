# ČD 680 Pendolino (Alstom, 2003-05), seven cars: cab cars 27.65 m, the five between them 25.9 m.
# A cab car has x=0 in the middle of its joint and its nose at +x. Places along the side from "Grygov, nádraží, jednotka 680.002"
# (windows at an equal 1.9 m, perspective taken out), face from "Odbočka Bezpráví, elektrická jednotka 680", nose and paint also
# from "20250808 České dráhy 682001", "ČD Class 680", "Praha-Holešovice, mytí Pendolina (2)"; the roof from above: "Praha, Vinohrady,
# Nuselské schody, Pendolino a železniční trať k Hostivaři" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=27.65; LM=25.9; G=.20
SEC=polysec([(1.14,.18),(1.22,.45),(1.30,.72),(1.36,1.0),(1.40,1.6),(1.38,2.2),(1.28,2.8),(1.15,3.24),(1.01,3.50),(.76,3.65),(.42,3.72),(0,3.74)])
NZ=[.18,.45,.70,.80,1.10,1.50,1.85,2.10,2.30,2.60,3.00,3.35,3.55,3.67,3.74]; NX=[26.55,26.80,27.02,27.46,27.60,27.56,27.38,27.14,26.86,26.36,25.70,25.10,24.62,24.05,23.0]
def nose(z): return float(pchip(NZ,NX,np.array([min(max(z,.18),3.74)]))[0])
def taper(x): return 1-.10*np.clip((x-23.2)/4.2,0,1)**1.6
SIL=(176,181,187); TQ=(18,136,164); AN=(50,54,60); GO=(234,184,28); RG=(150,155,160); EQ=(96,101,107); FRAME=(172,138,54)
WIN=[19.93-1.9*k for k in range(9)]; S=dict(tail=False,kind="E")
def band(p,x,a,b,ends):
    """the dark window band from a to b with its yellow line, turned down towards the joints at `ends`"""
    z=p.z; f=p.flank; p.put(f&(x>a)&(x<b)&(z>1.84)&(z<2.84),AN,.28); lo=np.full(x.shape,1.80)
    for e in ends: d=np.abs(x-e); lo=np.minimum(lo,np.interp(d,[.25,1.05],[1.18,1.80])); p.put(f&(d<1.05)&(z>lo)&(z<1.86),AN,.28)
    p.thin(f&(x>a-.1)&(x<b+.1)&(np.abs(z-lo)<.055),GO)
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; cab=S["kind"]=="E"; l=L if cab else LM; f=p.flank; p.put(z>0,SIL); p.put(z<1.0,TQ); p.put(z<.70,TQ); p.put((z>3.26)&(z<3.56),TQ); p.put(z>=3.56,RG)
    if cab: band(p,x,.45,20.74,(0,)); p.put(f&(x>20.70)&(x<20.86)&(z>1.76)&(z<2.86),GO)
    else: band(p,x,.45,l-.45,(0,l))
    wins=[(c,1.25) for c in WIN]+[(3.40,.36)] if cab else [(12.95+1.9*k,1.25) for k in range(-5,6)]
    for s in (1,-1):
        q=p.side(s); W=wins
        if S["kind"]=="683": W=[w for w in wins if not (w[0]>12 and w[0]<20)] if s>0 else [w for w in wins if w[0]<17]                 # the bistro
        for c,w in W: p.win(q,x,c-w/2,c+w/2,2.08,2.72,.13,frame=0)
        for c in (22.65,) if cab else ():
            p.seam(q&((np.abs(x-c+.46)<.02)|(np.abs(x-c-.46)<.02)|((np.abs(x-c)<.46)&((np.abs(z-.98)<.02)|(np.abs(z-3.10)<.02))))&(z>.96)&(z<3.12),.45); [p.put(q&(np.abs(x-h)<.035)&(z>1.0)&(z<2.5),(150,154,158)) for h in (c-.56,c+.56)]
        for e in (0,) if cab else (0,l):                                          # the narrow door right at the joint, in the blue of the sill, its window in the dark band
            d=np.abs(x-e); D=q&(d>.10)&(d<.86)&(z>.55)&(z<3.20); p.put(D&((z>2.86)|(z<1.16)),TQ); p.put(q&(d<.86)&(z>1.80)&(z<2.86),AN,.28); p.seam(q&((np.abs(d-.10)<.018)|(np.abs(d-.86)<.018))&(z>.55)&(z<3.20)|D&(z>3.17),.5); p.win(q,d,.30,.66,1.98,2.76,.06,frame=.03); p.put(q&(d<.10),(196,202,206))
        for a,w,n in ((6.0,.62,4),(8.9,.62,2),(11.9,.58,4),(14.6,.9,1),(15.9,.9,1),(17.2,.9,1),(18.5,.55,1)):                                       # the grilles in the skirt: long ones of several panels, single ones, two dark slots between
            for k in range(n): p.put(q&rr(x,z,a+k*w,a+k*w+w-.07,.33,.66,.02),(40,62,70),.7)
        for a in (8.62,10.5): p.put(q&(np.abs(x-a-(z-.5)*.3)<.07)&(z>.33)&(z<.66),(18,22,24))
    p.seam(f&(np.abs(z-.72)<.014)&(x>5.4),.6)
    if cab:
        zl=np.interp(x,[20.2,23.43],[3.30,2.62]); r=(x>20.2)&(x<=23.5); p.put(r&(z>zl),AN); p.put(r&(z>zl-.30)&(z<=zl),TQ); p.put((z>3.40)&(x>18.0)&(x<=20.25)&(ay<(x-18.0)*.46),AN)
        p.seam(f&(np.abs(x-22.19)<.02)&(z>2.7)&(z<3.2),.7)
        h=x>23.43; hi=pchip([23.43,23.68,24.5,25.5,26.5,27.2,27.65],[2.56,2.52,2.40,2.25,2.13,2.09,2.08],np.clip(x,23.43,27.65)); lo=pchip([23.43,23.68,24.5,25.5,26.5,27.2,27.65],[2.33,2.28,2.08,1.85,1.63,1.57,1.56],np.clip(x,23.43,27.65))
        p.put(h&(z>=hi),(58,62,68),.34); p.put(h&(z>lo)&(z<hi),GO,.34); p.put((x>23.43)&(x<23.70)&(z>lo),GO); p.put(h&(z<1.0)&(z>.70),TQ)
        for s in (1,-1): q=p.side(s)&(x<26.6); p.glass(q&poly(x,z,[(26.05,2.44),(25.1,2.46),(23.98,2.64),(23.98,3.24),(24.62,3.26),(25.2,3.0)]),False,(30,36,44)); p.put(q&(np.abs(x-24.55)<.03)&(z>2.5)&(z<3.25),(50,54,60))
        fr=(p.nx>.10)&(x>24.2); hw=np.interp(z,[2.28,3.36],[1.10,.92]); g=fr&(z>2.28)&(z<3.36)&(ay<hw); p.put(g,(30,34,40),.2); i=fr&rr(yy,z,-.99,.99,2.40,3.27,.14)&(ay<hw-.08); p.glass(i,False,(70,84,96)); p.put(i&(z>2.86)&(z<3.20),(104,118,128),.3); [p.put(i&(np.abs(yy-s*(.62-(z-2.4)*.45))<.028)&(z<2.95),(16,17,19)) for s in (-1,1)]
        n=fr&(x>26.0); e=n&poly(ay,z,[(.56,1.72),(.66,1.62),(1.02,1.66),(1.16,1.80),(1.10,1.96),(.74,1.98)]); p.put(e,(40,44,50),.15); D=np.hypot(ay-.90,z-1.80); p.put(n&(D<.105),(248,244,222) if not S["tail"] else (226,52,44),.08); p.k[n&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.16)&(np.abs(z-1.80)<.13)&(x>26.0)]=(0,0,.45)
        MK.cdlogo(p,n,-yy,z,-.17,1.70,.19,(22,140,166)); MK.text(p,n,-yy,z,-.40,1.33,.15,"682 001" if S["tail"] else "681 001",(22,140,166),width=.78); p.seam(n&((np.abs(ay-.72)<.014)&(z<1.50)&(z>.80)|(np.abs(z-1.52)<.012)&(ay<.72)),.6); p.put(n&rr(yy,z,-.10,.10,.80,.98,.02),(24,26,30),.6); p.seam(f&(np.abs(x-25.9)<.018)&(z<2.0),.6)
    for q,u,left in MK.both(p,x,l):                                              # ČD's sign with its words, the number, the class beside the door; 681 and 682 have sign and number the other way round
        TL=(30,140,164); BN=(214,218,220)
        def sign(a): MK.cdlogo(p,q,u,z,a,1.26,.38,TL)
        def num(a,t): MK.text(p,q,u,z,a,1.40,.15,t,TL,width=2.2)
        if cab and left: (sign(13.42),num(17.50,"CZ-ČD 93 54 6 682")) if S["tail"] else (num(14.85,"CZ-ČD 93 54 6 681"),sign(19.88))
        elif cab: sign(15.48); MK.text(p,q,u,z,16.20,1.34,.22,"České dráhy",TL,width=1.5); p.word(q,u,16.20,17.05,1.20,1.26,TL,size=.04,much=.5); num(10.1,"CZ-ČD 93 54 6 68"+"12"[S["tail"]])
        else: sign(6.6 if left else l-9.4); MK.text(p,q,u,z,7.35 if left else l-8.65,1.34,.22,"České dráhy",TL,width=1.5); num(10.2 if left else l-14.2,"CZ-ČD 93 54 6 0"+S["kind"][1:])
        for c in ((1.45,) if cab else (1.45,l-1.45)):
            a=l-c if left else c; MK.digit(p,q,u,z,a,1 if S["kind"]=="081" or cab and not S["tail"] else 2,BN,2.52,2.76); [p.put(q&(np.abs(u-a)<.055)&(np.abs(z-2.42+.11*k)<.04),(150,154,158)) for k in range(4)]
    p.weather(3.50,light=.10,ends=None,soot=[(12.5,0,4.5,.9,.16)],dirt=1)
def cut(x,y,z):
    l=L if S["kind"]=="E" else LM; a,b=3.5,(22.4 if S["kind"]=="E" else l-3.5); lo=np.maximum.reduce([np.interp(np.abs(x-c),[1.75,2.05],[.74,.18]) for c in (a,b)]); lo=np.where(x<a,.74,lo); lo=np.where(x>b,np.interp(x,[24.0,24.5],[.74,.18]) if S["kind"]=="E" else .74,lo); return z<np.maximum(lo,np.where((x>5.5)&(x<(20.4 if S["kind"]=="E" else l-5.5)),.26,.0))
def ends(X,s):
    box(min(X,X-s*.04),max(X,X-s*.04),-1.24,1.24,.74,2.75,(48,51,55),.8); box(min(X,X-s*.04),max(X,X-s*.04),-.98,.98,2.7,3.5,(48,51,55),.8); box(min(X+s*.01,X+s*.05),max(X+s*.01,X+s*.05),-.50,.50,.9,3.05,(120,124,128),.5); [box(min(X+s*(.02+.05*k),X+s*(.055+.05*k)),max(X+s*(.02+.05*k),X+s*(.055+.05*k)),-.72+.03*(k%2),.72-.03*(k%2),.8,3.22-.03*(k%2),(44,46,50) if k%2 else (24,25,28),.9) for k in range(3)]
def dome(x,l,w,z,h):
    """the smooth hump of the aerials behind the cab: centre, half length, half width, foot, height"""
    a=np.linspace(0,np.pi,25)[:,None]; b=np.linspace(0,np.pi,21)[None]; X=x-l*np.cos(a)*np.ones_like(b); R=np.sin(a)**.8; Y=w*R*np.cos(b); Z_=z+h*R*np.sin(b); c=np.zeros(X.shape+(3,)); c[:]=lin((58,62,68)); c[Z_>z+h*.80]=lin((84,88,93)); skin("dome",X,Y,Z_,c*(not MASK),np.full(X.shape,.35))
def roof(kind,l):
    box(.6,(18.0 if kind=="E" else l-.6),-.30,.30,3.72,3.76,(128,133,138),.7)
    a,b=(7.9,17.0) if kind=="E" else (8.2,17.7); m=b-2.6; trap(m,b,.92,3.50,4.10,EQ,.75,.34,(150,154,158)); trap(a,m,.88,3.50,4.00,tuple(int(c*.86) for c in EQ),.5,.30,(84,88,93))
    for X in np.arange(a+.7,m-.5,.30): box(X,X+.15,-.50,.50,4.0,4.012,(40,43,47),.7)
    for y in (-.62,.62): box(18.2 if kind!="E" else 2.0,l-1.2 if kind!="E" else 7.4,y-.04,y+.04,3.64,3.72,(104,108,112),.7)
def panto(x,e,up):
    pantograph(x,e,3.72,WIRE if up else None,col=FRAME,head=(70,68,62)); [insulator(x+e*d,y,3.70,4.02) for d in (1.5,) for y in (-.45,.45)]; rod((x+e*1.5,-.45,4.06),(x+e*1.5,.45,4.06),.06,(112,66,46)); [insulator(x-e*1.0,y,3.70,3.98,(70,72,76),.2) for y in (-.3,.3)]
def vehicle(kind,tail=False,pan=None):
    def f():
        S.update(kind=kind,tail=tail); cab=kind=="E"; l=L if cab else LM
        hull(SEC,(lambda z:(nose(z)+.02,.95,2.5,.10)) if cab else (lambda z:(l-G,.03,8,0)),lambda z:(G,.03,8,0),paint,cut,taper=taper if cab else None); ends(G,-1); ends(l-G,1) if not cab else None
        bogie(3.5,2.7); bogie(22.4,2.7); box(.5,24.5 if cab else l-.5,-1.05,1.05,.45,.95,(20,20,21)); roof(kind,l)
        for s in (-1,1): box(21.6,22.9,s*1.16-.05,s*1.16+.05,.74,.90,(28,110,130),.6)
        if cab:
            dome(23.0,2.2,.86,3.60,.36)
        if pan: panto(*pan)
    return f
if __name__=="__main__":
    E1=("E",False,(4.3,1,False)); M=lambda n,pan=None: (n,False,pan)
    run([(vehicle(*E1),L,False),(vehicle(*M("081",(LM-4.3,-1,True))),LM,False),(vehicle(*M("683")),LM,False),(vehicle(*M("084")),LM,False),(vehicle(*M("684")),LM,False),(vehicle(*M("082",(4.3,1,False))),LM,False),(vehicle("E",True,(4.3,1,False)),L,True)],
        check=dict(side=(L/2,2.0,29.4),photos=[("left",(L+7.0,6.4,1.9),(L-4.2,.3,1.9),30),("right",(L+11,-9,2.0),(L-7,-.3,1.9),34),("front",(L+14,1.6,1.8),(L-1,0,1.8),90),("roof",(L+13,14,17),(L/2+1,0,2),50),("gry",(L+5.6,8.6,2.1),(L-9.5,0,2.1),27)]))

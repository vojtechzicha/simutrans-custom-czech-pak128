# ÖBB 4746 Cityjet, Siemens Desiro ML, three cars: cab cars 24.67 m from the coupler to the joint, middle car 25.80 m.
# A cab car has x=0 at the joint and its cab at +x, m = metres from the coupler. Windows, doors and the nose line as measured for the
# first drawing; face, paint and roof after "94 81 4746 037-2 Krauselklauseviadukt 2026-03-03", "4746.054 Hausleiten 2020",
# "2017-11-16 (115) ÖBB 4746 013 at Bahnhof Wolkersdorf", "ÖBB 4746 (Cityjet) Mediapark Köln 2015-10-29-01" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=24.67; LM=25.80; G=.30
SEC=polysec([(1.34,.46),(1.40,.90),(1.41,1.4),(1.41,2.60),(1.385,3.15),(1.29,3.55),(1.10,3.84),(.84,3.98),(.5,4.03),(0,4.05)])
NZ=[.46,.92,1.55,2.00,2.30,2.80,3.30,3.60,3.80,3.95,4.05]; NX=[L-.62,L-.44,L-.34,L-.31,L-.36,L-.62,L-.95,L-1.22,L-1.50,L-1.95,L-2.9]
def nose(z): return float(pchip(NZ,NX,np.array([min(max(z,.46),4.05)]))[0])
RD=(190,24,26); RD1,RD2,RD3,RD4=(206,52,34),(222,84,34),(216,88,52),(200,46,44); ORG=(222,78,30); WT=(207,210,212); BL=(26,28,31); DO=(44,47,51); RF=(92,96,101)
E=dict(high=[(4.30,6.40),(19.20,21.30),(21.50,23.60)],band=(9.45,16.10),panes=[(9.60,11.40),(11.60,13.80),(14.00,15.95)],doors=[(7.20,8.75),(16.85,18.40)],logo=(4.45,5.35),script=(9.70,12.6))
M=dict(high=[(1.00,3.10),(3.30,5.45),(20.35,22.50),(22.70,24.80)],band=(8.50,17.30),panes=[(8.65,10.75),(10.95,13.05),(13.25,15.10),(15.30,17.15)],doors=[(6.25,7.80),(18.00,19.55)],logo=(1.1,2.0),script=None)
S=dict(cab=True,tail=False)
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; cab=S["cab"]; C=E if cab else M; m=L-x if cab else LM-x; f=p.flank
    p.put(z>0,WT); t=2.62-(.24*np.clip((4.0-m)/2.4,0,1) if cab else 0); [p.put(z<h,c) for h,c in ((t,RD1),(np.minimum(2.16,t),RD2),(1.72,RD3),(1.44,RD4))];          # four reds, the edge falls towards the cab: "94 81 4746 037-2 Krauselklauseviadukt" (4746 037 and 638)
    p.put(z<.95,(44,46,49)); p.put((z>3.90)&(ay<1.0),RF,.6)
    for s in (1,-1):
        q=p.side(s)
        for a,b in C["high"]: p.win(q,m,a+.05,b-.05,1.98,3.06,.10,frame=.07,fcol=BL); p.put(q&(np.abs(m-(a+b)/2)<.03)&(z>1.98)&(z<3.06),BL)
        a,b=C["band"]; p.put(q&rr(m,z,a,b,1.50,2.66,.06),BL,.3); [p.win(q,m,c+.04,d-.04,1.62,2.55,.05,frame=0) for c,d in C["panes"]]
        for a,b in C["doors"]:
            d=q&(m>a)&(m<b)&(z>.64)&(z<3.32); c=(a+b)/2; p.put(d,DO,.35); [p.win(q,m,u,v,1.16,3.08,.05,frame=0) for u,v in ((a+.14,c-.13),(c+.13,b-.14))]; p.put(d&(np.abs(m-c)<.055),(196,199,202)); p.seam(q&((np.abs(m-a)<.02)|(np.abs(m-b)<.02))&(z>.64)&(z<3.32),.5)
    p.put(f&(z>1.0)&(z<1.08)&(noise(x,z,.09,11)>.76),(214,200,196))
    if cab:
        p.glass(f&poly(m,z,[(2.02,2.42),(3.52,2.42),(3.52,3.34),(2.95,3.30),(2.45,3.04),(2.12,2.72)]),False,(34,38,44)); p.put(f&(np.abs(m-2.86)<.03)&(z>2.42)&(z<3.26),BL); p.seam(f&(np.abs(m-1.62)<.018),.6)
        fr=(p.nx>.05)&(x>L-3.1); hw=np.interp(z,[2.55,2.9,3.7,3.95,4.05],[1.00,1.02,.90,.74,.60]); o=fr&(z>2.60)&(ay<hw+.085); p.put(o,RD); g=fr&(z>2.66)&(ay<hw); p.put(g,(24,26,29),.22)
        i=g&(z>2.74)&(z<3.62)&(ay<hw-.08); p.glass(i,False,(70,84,96)); p.put(i&(z>3.02)&(z<3.14),(60,110,160),.3); p.put(i&(z>3.26)&(z<3.56),(112,122,130),.3); p.put(i&(np.abs(yy-.34+(z-2.7)*.38)<.028)&(z<3.35),(14,14,16)); p.put(g&(z>3.66)&(z<3.80)&(ay<.52)&(noise(yy,z,.06,3)>.45),(232,150,60)); p.put(g&(np.hypot(yy,(z-3.92)*1.6)<.11),(232,232,224),.1)
        p.put(fr&(z>2.25)&(z<=2.60),WT); MK.text(p,fr,-yy,z,-.32,2.33,.19,"ÖBB",(200,28,34),width=.64,bold=.03); p.put(fr&(z<=2.25),RD1); p.put(fr&(z<=2.06),RD2); p.put(fr&(z<1.62),RD3); p.put(fr&(z<1.40),RD4); MK.text(p,fr,-yy,z,-.18,1.70,.06,"SIEMENS",(150,40,34),width=.36)
        h=fr&poly(ay,z,[(.50,1.74),(1.14,1.72),(1.18,2.10),(.64,2.14)]); p.put(h,(32,35,40),.15); [p.put(fr&(np.hypot(ay-c,z-1.92)<.10),(k if not S["tail"] else t),.08) for c,k,t in ((.98,(248,244,222),(226,52,44)),(.75,(206,210,208),(150,40,40)))]
        D=np.hypot(ay-.96,z-1.92); p.k[fr&(D<.21)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.20)&(np.abs(z-1.92)<.13)&(x>L-1.9)]=(0,0,.45); p.put(fr&(ay<.52)&(z<1.60),(20,21,23),.7); p.seam(fr&(np.abs(z-1.64)<.014),.6); p.put(fr&(z<.95),(38,40,43))
    l=L if cab else LM
    for q,u,left in MK.both(p,x,l):                                          # u from the left end; f turns metres from the cab (or the front) into u
        g=lambda a,b: (a,b) if left else (l-b,l-a); RL=(200,26,34); W=(238,240,242); G=(150,155,160)
        a,_=g(4.34,5.06) if cab else g(1.05,1.77); MK.text(p,q,u,z,a,3.15,.25,"ÖBB",RL,width=.72,bold=.035)
        if cab:
            a,_=g(9.72,12.90); [MK.text(p,q,u+dx,z,a,2.90+dz,.47,"cityjet",G,width=3.18,bold=.06) for dx,dz in ((.045,0),(-.045,0),(0,.045),(0,-.045))]; MK.text(p,q,u,z,a,2.90,.47,"cityjet",WT,width=3.18,bold=.06)
            a,_=g(4.25,5.33); MK.text(p,q,u,z,a,1.66,.07,"Partner im",W,width=.44); MK.text(p,q,u,z,a+.50,1.62,.14,"VOR",W,width=.52,bold=.03)
            a,_=g(1.85,2.05); p.seam(q&rr(u,z,a,a+.26,1.56,1.82,.03)&~rr(u,z,a+.03,a+.23,1.59,1.79,.02),.5)
        for c,d in C["doors"]:
            a,b=g(c,d); k=(a+b)/2; h=q&(np.hypot(u-k+.40,z-2.84)<.13); p.put(h&((z>2.84)|(np.abs(np.abs(u-k+.40)-.07)<.03)),W)                # pram and bicycle on the leaves
            e=q; [p.put(e&(np.abs(np.hypot(u-k-.40-o,z-2.80)-.07)<.022),W) for o in (-.10,.10)]; p.put(e&(np.abs(z-2.89)<.018)&(np.abs(u-k-.40)<.10),W)
            MK.text(p,q,u,z,k-.58,1.58,.09,"ÖBB",RL,width=.30); MK.text(p,q,u,z,k+.24,1.56,.09,"VOR",W,width=.30)
            for o in (-.42,.42): p.put(q&(np.abs(u-k-o)<.15)&(np.abs(z-1.86)<.035),(120,130,190))
            o=a-.32 if (a+b)/2>l/2 else b+.32; [p.put(q&(np.abs(np.hypot(u-o,z-2.78)-.09*i)<.016)&(z>2.80),(176,180,184)) for i in (1,2)]
    p.weather(3.85,light=.10,dirt=1)
def cut(x,y,z):
    l=L if S["cab"] else LM; c=(3.57,L-4.3) if S["cab"] else (3.5,LM-3.5); lo=np.maximum.reduce([np.interp(np.abs(x-k),[1.7,2.1],[.98,.46]) for k in c]); return z<lo
def ends(X,s):
    box(min(X,X-s*.04),max(X,X-s*.04),-1.36,1.36,.55,3.45,(40,42,46),.8); box(min(X,X-s*.04),max(X,X-s*.04),-1.05,1.05,3.4,3.88,(40,42,46),.8)
    for k in range(4): a=X+s*(.01+.072*k); box(min(a,a+s*.05),max(a,a+s*.05),-1.16+.05*(k%2),1.16-.05*(k%2),.62,3.60-.05*(k%2),(48,50,54) if k%2==0 else (22,23,26),.9)
def roof(cab,pan):
    D=(74,78,83); T=(134,139,144); l=L if cab else LM
    B=[(18.0,21.6,1),(14.2,17.6,0),(8.4,13.6,1),(6.9,8.1,0)] if cab else [(1.2,4.2,1),(5.0,8.2,0),(9.0,13.6,1),(14.4,17.2,0),(18.0,20.6,1),(21.4,24.4,0)]
    for a,b,k in B: trap(a,b,.92,3.96,4.38,D,.35,.34,T if k else (98,103,108)); [box(u,u+.30,-.42,.42,4.378,4.39,(44,47,51),.7) for u in np.arange(a+.55,b-.7,.55)]
    if cab: trap(1.0,3.0,.80,3.96,4.25,D,.2,.25,T) if not pan else None
    for y in (-.96,.96): box(.5,21.8 if cab else l-.5,y-.03,y+.03,3.94,4.02,(64,67,71),.6)
    if pan: pantograph(4.4,1,3.98,WIRE); [insulator(6.3,y,3.95,4.30) for y in (-.45,.45)]; rod((6.3,-.45,4.34),(6.3,.45,4.34),.07,(112,66,46)); box(1.0,2.4,-.6,.6,3.96,4.22,D,.5,.04)
def vehicle(cab,tail=False,pan=False):
    def f():
        S.update(cab=cab,tail=tail); l=L if cab else LM
        hull(SEC,(lambda z:(nose(z)+.10,.78,2.6,.16)) if cab else (lambda z:(l-G,.03,8,0)),lambda z:(G,.03,8,0),paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(cab,pan)
        b=(3.57,L-4.3) if cab else (3.5,LM-3.5); [bogie(c,2.3) for c in b]; box(.4,l-(.4 if not cab else 1.4),-1.05,1.05,.60,1.0,(20,20,21)); box(5.9,l-(5.9 if not cab else 6.7),-1.22,1.22,.28,.52,(36,38,40),.8,.04)
        if cab:
            dome_=np.linspace(0,np.pi,21)[:,None]; c=np.linspace(0,np.pi,17)[None]; X=L-3.35-1.25*np.cos(dome_)*np.ones_like(c); R=np.sin(dome_)**.7; Y=.86*R*np.cos(c); Z_=3.92+.40*R*np.sin(c); K=np.zeros(X.shape+(3,)); K[:]=lin((40,43,47)); skin("visor",X,Y,Z_,K*(not MASK),np.full(X.shape,.4))
            plough(L-.40,1,(40,42,45),(44,46,50),wt=1.24,wb=1.06,top=.90,bottom=.14,lean=.12,depth=1.2,slope=.25)
            for s in (-1,1): box(L-1.0,L-.16,s*.84-.27,s*.84+.27,.95,1.56,(28,29,32),.6,.03); [box(L-.18,L-.14,s*.84-.25,s*.84+.25,1.00+.11*k,1.05+.11*k,(70,73,77),.5) for k in range(5)]
            box(L-1.0,L-.3,-.16,.16,1.0,1.22,(64,66,68),.5); box(L-.36,L-.02,-.30,.30,.86,1.30,(74,76,79),.45,.05)
    return f
if __name__=="__main__":
    run([(vehicle(True),L,False),(vehicle(False),LM,False),(vehicle(True,True,True),L,True)],
        check=dict(side=(L/2,2.0,26.6),photos=[("left",(L+5.6,5.0,1.8),(L-3.2,.3,2.2),30),("right",(L+5.6,-5.0,1.8),(L-3.2,-.3,2.2),30),("front",(L+14,.6,1.9),(L-1,0,2.1),105),("roof",(L+13,13,16),(L/2+1,0,2),52)]))

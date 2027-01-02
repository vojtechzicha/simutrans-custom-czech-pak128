# ČSD M 262.0 / M 262.1 "kredenc" (830, 831) of KŽC Doprava, 21.24 m over the buffers, a cab at either end, luggage behind the first.
# m = metres from the front buffers. Both sides solved from the row of seven equal windows on "Praha-Zličín, motorový vůz M 262.1168
# (1)" and "(4)", 2-3 cm; heights and face from "Hucín-Gemerský Milhosť", face and roof also from "1.M262 056 - pohled zepředu",
# "Praha Masarykovo nádraží, M262 (02)" (Wikimedia Commons); the red-yellow 830.180 from the picture at the head of kzc.cz.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK                                                   # marks after "831 183 Litomerice horny nadrazy", "831 105 Litomerice horny-nadrazy", "38. M262 056 - štítek s číslem"

L=21.24; N=.62
SEC=section([(.68,1.39),(.95,1.425),(3.0,1.425),(3.20,1.42)],3.76,2.25)
NZ=[.68,3.20,3.30,3.45,3.60,3.70,3.76]; NB=[0,0,.03,.20,.52,.95,1.6]
def end(z): return N+float(np.interp(z,NZ,NB))
W0,W1=2.10,2.92; WIN=[(7.70+1.652*k,8.67+1.652*k) for k in range(7)]
DOORS=[(6.55,7.30,1),(18.98,19.74,1),(4.11,5.17,2)]; CAB=(.90,1.38); CABR=(19.86,20.32)
RD=(142,18,26); CRM=(208,196,158); YELW=(228,172,26); LINE=(214,214,206); GRY=(98,106,114)
V=dict(roof=GRY,cab=None,house=(40,42,45))
def polomaceny(p,warn):
    z=p.z; p.put(z<5,CRM); p.put(z<2.05,LINE); p.put(z<1.98,RD); q=(np.minimum(p.x,L-p.x)<1.62)
    if warn: p.put(q&(z<2.34)&(z>2.05),YELW); p.put(q&(z<2.06)&(z>1.98),RD)
    return dict(roof=GRY,box=(150,154,156))
def yellowband(p,warn): z=p.z; r=(188,22,24); p.put(z<5,r); p.put((z<1.96)&(z>1.36),YELW); return dict(roof=(168,166,154),box=(178,174,156),red=r)
O=dict(V); WARN=[False]

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; p.put(z>0,CRM); O.update(dict(polomaceny=polomaceny,cervenozluta=yellowband)[LIV](p,WARN[0])); red=O.get("red",RD); p.put(z>3.22,O["roof"]); dark=tuple(int(c*.72) for c in red)
    for s in (1,-1):
        q=p.side(s)
        for a,b in WIN: p.win(q,m,a,b,W0,W1,.05,frame=.03,fcol=(52,42,38)); p.put(q&rr(m,z,a+.03,b-.03,2.46,2.50,.005),(70,58,52),.5)
        p.win(q,m,5.55,6.13,W0,W1,.05,frame=.03,fcol=(52,42,38))
        for a,b,n in DOORS:
            w=(b-a)/n; p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b)<.022)|(n==2)*(np.abs(m-(a+b)/2)<.02))&(z<3.10)&(z>.95),.4)
            for k in range(n): c=a+w*(k+.5); h=min(.26,w*.29); p.win(q,m,c-h,c+h,W0-.02,W1+.06,.04,frame=.03,fcol=(52,42,38),lit=n==1)
            p.put(q&(np.abs(m-a-(.02 if n==1 else .50))<.022)&(z>1.10)&(z<2.0),(196,198,198),.3)
        for a,b in (CAB,CABR): p.win(q,m,a,b,2.38,3.06,.05,frame=.03,fcol=(44,40,38),lit=False)
        if s==1: p.seam(q&((np.abs(m-1.68)<.022)|(np.abs(m-2.26)<.022))&(z<3.10)&(z>.95),.4); p.win(q,m,1.80,2.13,W0,3.0,.04,frame=.03,lit=False); p.put(q&(np.abs(m-1.64)<.022)&(z>1.10)&(z<2.0),(196,198,198),.3)
        else: p.win(q,m,1.80,2.78,2.34,3.04,.05,frame=.035,fcol=(44,40,38),lit=False); louvre(p,q&(m>5.28)&(m<5.48)&(z>1.10)&(z<1.84),z,.07,(44,10,14),dark)
        louvre(p,q&(m>17.3)&(m<17.6)&(z>1.25)&(z<1.60),z,.07,(44,10,14),dark)
        gold=YELW if LIV=="polomaceny" else red; u=m if s>0 else -m; at=lambda a,b:a if s>0 else -b; no="M 262 056" if LIV=="polomaceny" else "830 180-6"
        a=at(.95,2.15); MK.text(p,q,u,z,a,1.18,.17,no,gold if LIV=="polomaceny" else (232,196,60),width=1.15,bold=.015); a=at(11.2,12.05); p.put(q&rr(u,z,a,a+.85,1.38,1.59,.02),(206,204,198)); p.put(q&rr(u,z,a+.02,a+.83,1.40,1.57,.02),(190,24,30)); MK.text(p,q,u,z,a+.07,1.43,.11,no,(206,204,198),width=.70)
        c=at(11.62,11.62); p.put(q&(np.abs(u-c)<.10-.07*np.clip((1.78-z)/.12,0,1))&(z>1.68)&(z<1.92),(214,210,204)); p.put(q&(np.abs(u-c)<.075-.06*np.clip((1.78-z)/.12,0,1))&(z>1.71)&(z<1.90),(178,26,30)); p.put(q&(np.hypot(u-c,z-1.81)<.045),(226,224,218))
        for a in (7.47,18.78): c=at(a,a); MK.digit(p,q,u,z,c,2,(70,54,50) if LIV=="polomaceny" else (232,196,60),2.64,2.88)
        p.put(q&(np.abs(z-.96)<.012),dark); p.put(q&(z>1.02)&(z<1.07)&(noise(m,z,.11,11)>.82),gold)
    p.seam(flank&(np.abs(z-3.21)<.022),.5)
    for e in (1,-1):
        me=m if e>0 else x; f=(p.nx*e>.45)&(me<1.3); yy=p.y*e; tail=e<0
        for c0,c1 in ((.44,1.21),): w=f&rr(ay,z,c0,c1,2.38,3.06,.05); p.put(w,(52,44,40),.3); i=f&rr(ay,z,c0+.04,c1-.04,2.42,3.02,.04); p.glass(i,False,(56,66,76)); p.put(i&(z>2.84)&(yy>0),(150,146,130),.3); p.put(i&(z<2.54),(44,48,54),.35)
        w=f&rr(ay,z,0,.24,2.44,3.06,.04); p.put(w,(52,44,40),.3); p.glass(f&rr(ay,z,0,.20,2.48,3.02,.04),False,(50,60,70)); p.seam(f&(np.abs(ay-.34)<.02)&(z>1.2)&(z<3.15),.4); p.seam(f&(ay<.014)&(z>1.2)&(z<2.42),.35)
        for k in (-1,1): p.put(f&(np.abs(yy-k*.66-(z-2.35)*.45)<.018)&(z<2.72)&(z>2.34),(20,20,22))
        for Z,r,c1,c2 in ((1.79,.135,(246,240,214),(206,206,198)),(1.52,.105,(64,40,42),(226,52,44))): D=np.hypot(ay-.92,z-Z); p.put(f&(D<r+.035),red if Z>1.6 else (36,34,36),.3); p.seam(f&(np.abs(D-r-.03)<.014),.55); p.put(f&(D<r),c2 if tail else c1,.1)
        Zk=1.52 if tail else 1.79; D=np.hypot(ay-.92,z-Zk); p.k[f&(D<.17)]=(1,0,1) if tail else (0,0,1); p.k[(p.nx*e>.12)&(p.nx*e<=.45)&(ay>1.1)&(np.abs(z-Zk)<.13)]=np.array((1,0,1) if tail else (0,0,1))*.5
        gold=YELW if LIV=="polomaceny" else (232,196,60); MK.text(p,f,yy,z,-1.34,1.18,.15,"262 056" if LIV=="polomaceny" else "830 180",gold,width=.60,bold=.012)
    p.c[(z>3.3)&(np.abs(np.mod(x,1.30)-.6)<.025)]*=.82
    p.weather(3.24,light=.12,soot=[(L-6.0,.25,1.7,.6,.45),(L-3.0,-.2,1.3,.5,.3)],ends=(1.0,L-1.0))

def car(warn):
    def f():
        WARN[0]=warn; O.clear(); O.update(V); hull(SEC,lambda z:(L-end(z),.34,2.6,.10),lambda z:(end(z),.34,2.6,.10),paint,None); rc=tuple(int(c*1.04) for c in O["roof"]); red=O.get("red",RD); X=lambda a:L-a
        for e in (1,-1):
            x=L if e>0 else 0; at=lambda a:x-e*a; bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k)
            buffers(x,e,z=1.05,y=.875,rect=True,col=(50,50,52),reach=N-.02); hook(at(.08),e,1.02); hoses(at(N-.05),e)
            prim("cyl",(at(.86),0,3.46),(.30,.42,.42),rc,.5,axis="x"); prim("cyl",(at(.70),0,3.46),(.03,.40,.40),(54,56,58),.5,axis="x"); prim("cyl",(at(.685),0,3.46),(.02,.31,.31),(228,222,200),.1,axis="x")
            for y in (-.62,-.36,.0) if e>0 else (.3,.6): horn(at(1.9),y,3.82,e)
            for y in (-1.0,1.0): bx(.98,1.06,y-.04,y+.04,3.36,3.50,(44,46,50),.5)
            [bx(.60,.64,-.16,.16,.78+.05*k,.80+.05*k,(70,20,24),.6) for k in range(4)]
        bogie(X(3.55),3.0); bogie(X(17.35),2.5); box(1.0,L-1.0,-1.15,1.15,.70,1.0,(22,21,21))
        for a,b,h in ((5.9,7.4,.42),(7.7,9.0,.36),(9.4,11.4,.44),(11.8,13.0,.38),(13.3,14.6,.46)): box(X(b),X(a),-1.22,1.22,h,.80,(50,47,44),.8,.04)
        for a,b,n in DOORS:
            for s in (-1,1): box(X(b),X(a),s*1.33-.11,s*1.33+.11,.50,.56,(58,58,58)); box(X(b),X(a),s*1.455-.02,s*1.455+.02,.49,.57,YEL,.5)
        bxs=O["box"]; box(X(4.9),X(4.0),-.42,.42,3.70,4.00,bxs,.5,.06); prim("cyl",(X(3.2),.25,3.90),(.16,.16,.42),(92,86,80),.6); prim("cyl",(X(5.5),-.2,3.84),(.26,.26,.20),rc,.5)
        for a in np.arange(7.6,19.5,2.2): box(X(a)-.24,X(a)+.24,-.15,.15,3.73,3.83,rc,.5,.03)
        prim("cyl",(X(16.5),.3,3.9),(.05,.05,.35),(198,196,180),.5)
    return f
if __name__=="__main__":
    run([(car(False),L,False),(car(True),L,False)] if "CHECK" not in os.environ or not os.environ.get("KIND") else [(car(True),L,False)],
        check=dict(side=(L/2,2.0,24),photos=[("front",(L+6,-5.0,1.8),(L-2.6,-.1,2.0),40),("left",(L+6,5.0,1.8),(L-2.6,.1,2.0),40),("roof",(L+22,13,17),(L/2+1.5,0,1.9),64)]))

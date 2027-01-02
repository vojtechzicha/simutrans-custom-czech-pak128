# Tatra M 131.1 "Hurvínek" of MBM rail (Zubrnická museální železnice), 12.10 m over the buffers, two axles 6.5 m apart.
# m = metres from the front buffers. Doors, windows and wheels from the side drawing of M 131.1302 as measured for the first drawing;
# the plan (walls that run in from behind the doors to a flat face 2.2 m wide), face and roof after "M 131 1515 Luzna",
# the five windows and the marks checked on "M 131 132 Bahnhof Rybniste" and "M 131 1515 Luzna" (within 3 cm); M 131.1228 and the 132x have no small window
# beside the left door, as later ones do. Also "CSD M 131 1463 Luzna", "Lužná u Rakovníka, motorový vůz M 131.1238" and "M 131 132 Bahnhof Rybniste" (Wikimedia Commons).
# Each side is the other one turned round: from the left a door, five windows, a door and a small window.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=12.10; N=.46; J=2.36
SEC=section([(.85,1.47),(.98,1.49),(3.00,1.49),(3.06,1.50)],3.50,2.3)
NZ=[.85,3.06,3.14,3.28,3.40,3.47,3.50]; NB=[0,0,-.04,.05,.30,.70,1.2]
def end(z): return N+float(np.interp(z,NZ,NB))
def taper(x): m=np.minimum(x,L-x); return 1-(1-1.09/1.49)*np.clip((J-m)/(J-N),0,1)
LEFT=dict(D=[(.93,1.60),(9.95,10.66)],V=[(10.84,11.30)],W=[(2.61,3.62),(4.10,5.12),(5.61,6.61),(7.02,8.02),(8.45,9.45)])
RD=(128,20,28); LN=(222,220,210); ALU=(168,164,156); ROOF=(150,155,158); GOLD=(222,178,40)

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; p.put(z>0,RD); p.put(z>3.05,ROOF); dark=(86,14,20)
    for s in (1,-1):
        q=p.side(s); u=m if s==1 else x                                 # the right side is the left one turned round
        ln=q&(z>1.88)&(z<1.99)
        for a,b in LEFT["D"]: ln&=~((u>a-.10)&(u<b+.10))
        p.put(ln,LN)
        for a,b in LEFT["W"]: p.win(q,u,a+.02,b-.02,2.05,2.78,.05,frame=.035,fcol=ALU); p.put(q&rr(u,z,a+.05,b-.05,2.46,2.50,.005),ALU,.4)
        for a,b in LEFT["V"]: p.win(q,u,a,b,2.05,2.84,.05,frame=.035,fcol=ALU,lit=False)
        for a,b in LEFT["D"]: p.seam(q&((np.abs(u-a)<.02)|(np.abs(u-b)<.02))&(z<2.98)&(z>.9),.35); p.win(q,u,a+.10,b-.10,2.03,2.82,.05,frame=.03,fcol=ALU); p.put(q&(np.abs(u-b-.07)<.022)&(z>1.15)&(z<2.1),(190,188,182),.3)
        p.seam(q&((np.abs(u-J)<.014)|(np.abs(u-(L-J))<.014)),.6); w=p.seen+s*(L/2)
        MK.fit(p,q,u,z,6.63,7.01,1.60,1.76,"ČSD",GOLD,bold=.02); k=q&rr(u,z,6.44,7.16,1.27,1.50,.02); p.put(k,(196,192,184)); p.put(q&rr(u,z,6.47,7.13,1.30,1.47,.01),(150,26,32)); MK.fit(p,k,u,z,6.50,7.10,1.33,1.44,"M 131.1280",(226,222,210))
        for a in (3.13,8.97): MK.digit(p,q,u,z,a,2,GOLD,1.24,1.54)
        louvre(p,q&(np.abs(u-8.27)<.15)&(z>.92)&(z<1.37),z,.07,(50,8,12),dark)
    for e in (1,-1):
        me=m if e>0 else x; f=(p.nx*e>.50)&(me<.9); yy=p.y*e; tail=e<0; p.put(f&(z>1.88)&(z<1.99),LN)
        w=f&rr(ay,z,.44,1.02,2.03,2.90,.05); p.put(w,ALU,.3); i=f&rr(ay,z,.475,.985,2.065,2.865,.04); p.glass(i,False,(56,66,76)); p.put(i&(z>2.66)&(yy>0),(150,146,130),.3); p.put(i&(z<2.22),(44,48,54),.35)
        w=f&rr(ay,z,0,.20,2.48,2.90,.03); p.put(w,ALU,.3); p.glass(f&rr(ay,z,0,.165,2.51,2.87,.03),False,(50,60,70)); p.seam(f&(np.abs(ay-.33)<.018)&(z>2.46)&(z<2.98),.4)
        for k in (-1,1): p.put(f&(np.abs(yy-k*.60+(2.10-z)*.5*k)<.016)&(z>2.05)&(z<2.42),(200,200,196))
        for Z,r,c1,c2 in ((1.44,.125,(246,240,214),(206,206,198)),(1.72,.085,(50,40,42),(226,52,44))): D=np.hypot(ay-.84,z-Z); p.put(f&(D<r+.03),(150,148,142) if Z<1.6 else (40,36,38),.3); p.put(f&(D<r),c2 if tail else c1,.1)
        Zk=1.72 if tail else 1.44; D=np.hypot(ay-.84,z-Zk); key=(1,0,1) if tail else (0,0,1); p.k[f&(D<.17)]=key; p.k[(p.nx*e>.05)&(p.nx*e<=.50)&(me<.75)&(np.abs(z-Zk)<.13)]=np.array(key)*.5
        MK.fit(p,f,yy,z,-.72,-.40,1.72,1.82,"M 131.1280",GOLD); [MK.fit(p,f,yy,z,-.32,.32,a,a+.05,t,GOLD) for a,t in ((1.64,"VŮZ SMÍ BÝTI ZAŘAZEN"),(1.55,"JEN NA KONCI VLAKU"))]
    p.weather(3.08,light=.14,soot=[(L/2+1.5,.2,1.6,.6,.35)],ends=(.9,L-.9))

def car():
    hull(SEC,lambda z:(L-end(z),.10,4.5,.05),lambda z:(end(z),.10,4.5,.05),paint,None,taper=taper); rc=tuple(int(c*1.03) for c in ROOF); X=lambda m:L-m
    for e in (1,-1):
        x=L if e>0 else 0; at=lambda a:x-e*a; bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k)
        buffers(x,e,z=1.02,y=.875,col=(40,40,42),reach=N-.02); hook(at(.07),e,.98); hoses(at(N-.05),e,ys=(.40,))
        bx(N-.075,N+.02,-.40,.40,1.02,2.46,RD,.38,.015); bx(N-.082,N-.07,-.40,.40,1.88,1.99,LN,.5); bx(N-.085,N-.07,-.008,.008,1.06,2.42,(70,12,16),.6)
        prim("cyl",(at(.62),0,3.40),(.34,.46,.46),rc,.5,axis="x"); prim("cyl",(at(.44),0,3.40),(.03,.43,.43),(120,124,126),.4,axis="x"); prim("cyl",(at(.425),0,3.40),(.02,.34,.34),(226,222,204),.1,axis="x")
        horn(at(1.25),-.42,3.47,e); axle(at(2.80)); [prim("cyl",(at(N-.05),y*.84,1.20),(.12,.12,.12),(196,180,120),.3,axis="x") for y in (-1,1)]
        for s in (-1,1):
            a,b=(.85,1.43) if (s==1)==(e>0) else (1.52,2.10); y=s*(1.16 if a<1 else 1.26); bx(a-.05,b+.05,y-.13,y+.13,.44,.50,(70,62,54),.8); bx(a-.05,b+.05,y+s*.13-.015,y+s*.13+.015,.43,.51,YEL,.5); bx(a-.05,b+.05,y-.10,y+.10,.66,.71,(60,54,48),.8)
    box(.7,L-.7,-1.02,1.02,.64,.92,(24,23,23)); box(X(7.2),X(4.3),-.98,.98,.30,.78,(44,42,40),.8,.06); box(X(8.6),X(7.5),-1.20,1.20,.42,.84,(52,50,48),.8,.04); box(X(4.1),X(3.5),.50,1.22,.40,.80,(62,60,57),.8,.05)
    box(2.25,9.85,-.52,.52,3.44,3.56,rc,.5,.04); prim("cyl",(X(4.9),0,3.64),(.20,.20,.20),(128,132,134),.5); prim("cyl",(X(8.3),.5,3.56),(.13,.13,.24),(84,80,76),.6)
if __name__=="__main__":
    run([(car,L,False)],check=dict(side=(L/2,1.9,14),photos=[("front",(L+5.0,-4.0,1.7),(L-2.0,-.1,1.8),40),("left",(L+5.0,4.0,1.7),(L-2.0,.1,1.8),40),("roof",(L+15,10,13),(L/2+.6,0,1.8),60)]))

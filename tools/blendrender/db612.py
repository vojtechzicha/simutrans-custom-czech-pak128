# DB class 612 "RegioSwinger" (Adtranz / Bombardier), tilting unit of DB Regio; 51.75 m, two cars of 25.875 m.
# A car has x=0 at the joint and its cab at +x, m = metres from the coupler. Side layout measured for the first drawing on the
# broadside of 612 977 at Cheb; face, roof and paint after "BR-612-602-DB", "DB 612 143-8", "612 021 in Radeberg",
# "612 105 Langebrück" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
# Solved again on 2 January 2027 on "Cheb station 2022 2" (612 977) by the symmetry of the unit, scaled by the cut-outs over the bogies: windows
# 1.10 m wide every 1.73 m, eight in one car, six and one in the other, whose two front windows are the first class; red and letters after "Tanvald zastávka,
# RegioSwinger" and "Lučany nad Nisou, RegioSwinger" (612 110).

L=25.875
SEC=polysec([(1.22,.42),(1.34,.70),(1.40,1.05),(1.426,1.60),(1.42,2.18),(1.33,3.38),(1.24,3.64),(1.00,3.84),(.70,3.92),(0,3.95)])
NZ=[.42,.60,.95,1.30,1.75,2.20,3.30,3.56,3.76,3.88,3.95]; NB=[.78,.62,.48,.44,.48,.62,1.52,1.84,2.35,2.9,3.6]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.42),3.95)]))[0])
FRONT=[(3.28,4.38),(5.00,6.10)]; DOORS=[(6.86,7.92),(24.25,25.25)]; G0,G1=2.28,3.16
WIN={"A":[(10.08+1.735*k,11.18+1.735*k) for k in range(7)]+[(22.36,23.44)],"B":[(10.02+1.755*k,11.12+1.755*k) for k in range(6)]+[(22.15,23.22)]}
RD=(186,20,24); LG=(198,200,200); SV=(128,133,138); FOOT=(92,97,102)
CAR=["A"]; TAIL=[False]

def dbsign(p,q,u,z,a,z0,h,col=(204,24,30),back=(228,229,228)):
    w=h*1.42; b=q&(u>a)&(u<a+w)&(z>z0)&(z<z0+h); back and p.put(b,back); p.put(b&~((u>a+.10*h)&(u<a+w-.10*h)&(z>z0+.10*h)&(z<z0+.90*h)),col); MK.text(p,b,u,z,a+.24*h,z0+.22*h,h*.56,"DB",col,width=.94*h,bold=.05*h)
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; m=L-x; flank=p.flank; p.put(z>0,RD); p.put(z<1.17,LG); p.put(z<.92,FOOT); p.put(flank&(z>3.40)&(z<3.58)&(m>3.3),(212,214,214)); p.put((z>3.80)&(m>3.3),(112,117,122))
    if CAR[0]=="B": p.thin(flank&(z>3.38)&(z<3.60)&(m>3.2)&(m<6.80),YEL)
    for s in (1,-1):
        q=p.side(s)
        for k,(a,b) in enumerate(FRONT+WIN[CAR[0]]): p.win(q,m,a,b,G0,G1,.10,frame=.04); k in((8,) if CAR[0]=="A" else (0,6)) and p.put(q&rr(m,z,a+.03,b-.03,2.84,2.89,.01),(112,118,124),.4)
        for a,b in DOORS: d=q&(m>a)&(m<b)&(z>.92)&(z<3.44); p.put(d,LG,.4); p.win(q,m,a+.24,b-.24,2.06,3.12,.10,frame=.03); p.seam(q&((np.abs(m-a)<.024)|(np.abs(m-b)<.024))&(z<3.38),.35)
        p.put(q&poly(m,z,[(1.62,2.14),(2.95,2.14),(2.95,3.42),(2.52,3.34),(2.10,2.86)]),(22,24,27),.2); p.glass(q&poly(m,z,[(1.86,2.24),(2.32,2.24),(2.32,3.02),(2.20,2.86)]),False,(44,54,64)); p.glass(q&poly(m,z,[(2.40,2.24),(2.86,2.24),(2.86,3.32),(2.56,3.26),(2.40,3.06)]),False,(44,54,64)); None
        u=m if s>0 else -m; at=lambda a,b:a if s>0 else -b; W_=(224,226,228); A_=CAR[0]=="A"; a=at(11.9,13.3); MK.text(p,q,u,z,a,1.57,.27,"REGIO",W_,width=.90,bold=.02); dbsign(p,q,u,z,a+.98,1.55,.31,W_,None)
        for x,d in (((4.69,2),(22.10,2)) if A_ else ((4.69,1),(9.45,2),(21.0,2))): c=at(x,x); MK.digit(p,q,u,z,c,d,W_,2.76,3.10); [p.put(q&(np.abs(u-c)<.09)&(np.abs(z-h)<.05),W_) for h in (2.62,2.46,2.32)]
        if A_: p.put(q&rr(m,z,8.45,9.12,2.28,2.76,.04),(160,16,22)); p.seam(q&rr(m,z,8.43,9.14,2.26,2.78,.04)&~rr(m,z,8.46,9.11,2.29,2.75,.04),.5)
        else: p.put(q&rr(m,z,22.25,23.15,1.84,2.00,.05),(52,40,42)); [p.put(q&(np.abs(np.hypot(u-at(22.7,22.7)-k*.17,z-1.52)-.12)<.022),W_) for k in (-1,1)]; p.put(q&(np.abs(z-1.72)<.02)&(np.abs(u-at(22.7,22.7))<.15),W_)
        p.seam(q&(np.abs(m-2.95)<.016)&(z<3.4),.5); p.put(q&(z>.78)&(z<.88)&(noise(m,z,.12,11)>.70)&(m>8),(160,164,168))
    # the face: a silver surround that runs up into the roof, the black screen in it, lamps and the DB sign on red
    f=(p.nx>.10)&(m<3.6); hw=np.interp(z,[1.72,2.2,3.3,3.9],[1.02,1.14,1.02,.86]); u=f&(z>1.72)&(ay<hw); p.put(u,SV,.35); low=f&(z<1.72)&(z>1.62)&(ay<1.02); p.put(low,SV)
    ws=f&(z>1.98)&(z<3.60)&(ay<hw-.10); p.put(ws,BLACK,.22); g=ws&(ay<hw-.16)&(z>2.30)&(z<3.28); p.put(g,(58,70,82),.06); p.put(g&(z>2.94)&(z<3.24)&(ay<.80),(150,156,156),.25); MK.text(p,ws,yy,z,-.55,3.36,.15,"Dresden Hbf",(222,200,90),width=1.1); D=np.hypot(ay,z-2.13); p.put(ws&(D<.10),(206,206,198),.1); p.put(ws&(np.abs(yy+.22-(z-2.1)*.48)<.024)&(z<2.95),(15,15,17)); p.put(f&(z>3.66)&(ay<.24),(44,47,51))
    for Y,c1,c2,rd in ((.86,(246,240,214),(226,52,44),.115),(.60,(200,204,206),(150,60,56),.085)): D=np.hypot(ay-Y,z-1.43); p.put(f&(D<rd+.035),(56,42,44),.3); p.put(f&(D<rd),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.84,z-1.43); p.k[f&(D<.22)]=(0,0,1); p.k[(p.nx>.02)&(p.nx<=.10)&(np.abs(z-1.43)<.12)&(m<1.5)]=(0,0,.5); dbsign(p,f,yy,z,-.21,1.31,.28); MK.text(p,f,yy,z,-.27,1.18,.11,"612 110",(226,228,230),width=.54,bold=.012)
    p.put(f&(ay<np.interp(z,[.60,1.10],[.56,.70]))&(z>.58)&(z<1.10),(19,20,22),.7)
    p.weather(3.66,light=0,soot=[(L-9.0,0,2.0,.5,.35)],ends=(0,L-3.5))
def cut(x,y,z): m=L-x; return z<np.interp(m,[0,3.1,3.3,6.62,6.66,7.95,8.0,20.7,20.8,24.2,24.24,26],[.42,.42,.96,.96,.60,.60,.72,.72,.96,.96,.60,.60])
def car(key,tail):
    def f():
        CAR[0]=key; TAIL[0]=tail; hull(SEC,lambda z:(L-nose(z),.66,2.4,.20),lambda z:(.35,.03,8,0),paint,cut); X=lambda m:L-m; bx=lambda a,b,*r,**k:box(L-b,L-a,*r,**k)
        for k in range(4): box(.02+.085*k,.07+.085*k,-1.12-.03*(k%2),1.12+.03*(k%2),.95,3.52+.03*(k%2),(38,40,43) if k%2 else (60,62,66),.9)
        bogie(X(4.90),2.45); bogie(X(22.70),2.45); bx(1.5,25.3,-1.1,1.1,.60,1.0,(22,22,23))
        for a,b,h in ((7.9,10.2,.40),(10.5,13.4,.34),(13.7,15.6,.44),(15.9,18.2,.36),(18.4,20.2,.42)): bx(a,b,-1.28,1.28,h,.90,(72,75,79),.8,.04)
        box(L-1.1,L-.05,-.17,.17,.74,.94,(72,72,74),.5); box(L-.40,L-.02,-.32,.32,.62,1.06,(122,28,28),.6,.07); bx(.70,1.9,-.95,.95,.22,.50,(66,70,74),.6,.05)
        bx(3.60,7.40,-.78,.78,3.88,4.14,(88,93,98),.5,.07); [fan(X(a),0,4.15,.90) for a in (4.5,5.6,6.6)]; prim("cyl",(X(8.3),.35,4.02),(.26,.26,.26),(70,68,66),.6)
        for a,b in ((11.6,13.2),(16.0,17.4),(20.4,21.8)): bx(a,b,-.50,.50,3.90,4.00,(124,129,134),.5,.03)
        prim("cyl",(X(9.6),0,4.06),(.05,.05,.28),(40,44,52),.5); [box(L-2.62,L-2.40,y-.07,y+.07,3.86,3.96,(30,32,35),.5) for y in (-.12,.12)]
    return f
if __name__=="__main__":
    run([(car("A",False),L,False),(car("B",True),L,True)],check=dict(side=(L/2,2.1,28),photos=[("left",(L+6.2,4.6,1.7),(L-2.6,.3,2.1),36),("front",(L+6.5,-3.0,1.7),(L-2.0,-.1,2.1),42),("roof",(L+21,13,17),(L/2+2,0,2),60)]))

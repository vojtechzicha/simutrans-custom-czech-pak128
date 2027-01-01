# DB class 612 "RegioSwinger" (Adtranz / Bombardier), tilting unit of DB Regio; 51.75 m, two cars of 25.875 m.
# A car has x=0 at the joint and its cab at +x, m = metres from the coupler. Side layout measured for the first drawing on the
# broadside of 612 977 at Cheb; face, roof and paint after "BR-612-602-DB", "DB 612 143-8", "612 021 in Radeberg",
# "612 105 Langebrück" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=25.875
SEC=polysec([(1.22,.42),(1.34,.70),(1.40,1.05),(1.426,1.60),(1.42,2.18),(1.33,3.38),(1.24,3.64),(1.00,3.84),(.70,3.92),(0,3.95)])
NZ=[.42,.60,.95,1.30,1.75,2.20,3.30,3.56,3.76,3.88,3.95]; NB=[.78,.62,.48,.44,.48,.62,1.52,1.84,2.35,2.9,3.6]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.42),3.95)]))[0])
FRONT=[(3.55,4.75),(5.15,6.35)]; DOORS=[(6.85,7.80),(24.20,25.15)]; G0,G1=2.28,3.16
WIN={"A":[(8.40+1.90*k,9.65+1.90*k) for k in range(7)],"B":[(9.15+1.86*k,10.40+1.86*k) for k in range(6)]+[(21.85,23.10)]}
RD=(186,20,24); LG=(198,200,200); SV=(128,133,138); FOOT=(92,97,102)
CAR=["A"]; TAIL=[False]

def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; m=L-x; flank=p.flank; p.put(z>0,RD); p.put(z<1.28,LG); p.put(z<.86,FOOT); p.put(flank&(z>3.40)&(z<3.58)&(m>3.3),(212,214,214)); p.put((z>3.80)&(m>3.3),(112,117,122))
    if CAR[0]=="A": p.thin(flank&(z>3.38)&(z<3.60)&(m>3.4)&(m<12.0),YEL)
    for s in (1,-1):
        q=p.side(s)
        for a,b in FRONT+WIN[CAR[0]]: p.win(q,m,a,b,G0,G1,.10,frame=.04); p.put(q&rr(m,z,a+.03,b-.03,2.86,2.91,.01),(112,118,124),.4)
        for a,b in DOORS: d=q&(m>a)&(m<b)&(z>.66)&(z<3.38); p.put(d,LG,.4); p.win(q,m,a+.24,b-.24,2.06,3.12,.10,frame=.03); p.seam(q&((np.abs(m-a)<.024)|(np.abs(m-b)<.024))&(z<3.38),.35)
        p.put(q&poly(m,z,[(1.62,2.14),(2.95,2.14),(2.95,3.42),(2.52,3.34),(2.10,2.86)]),(22,24,27),.2); p.glass(q&poly(m,z,[(1.86,2.24),(2.32,2.24),(2.32,3.02),(2.20,2.86)]),False,(44,54,64)); p.glass(q&poly(m,z,[(2.40,2.24),(2.86,2.24),(2.86,3.32),(2.56,3.26),(2.40,3.06)]),False,(44,54,64)); p.seam(q&(np.abs(m-3.35)<.018),.55)
        c=-s*(L-(18.4 if CAR[0]=="A" else 12.6)); p.word(q,p.seen,c-.85,c+.85,1.58,1.94,(222,224,226),size=.12); p.put(q&(z>.98)&(z<1.10)&(noise(m,z,.12,11)>.68)&(m>3.4),(128,132,136))
    # the face: a silver surround that runs up into the roof, the black screen in it, lamps and the DB sign on red
    f=(p.nx>.10)&(m<3.6); hw=np.interp(z,[1.72,2.2,3.3,3.9],[1.02,1.14,1.02,.86]); u=f&(z>1.72)&(ay<hw); p.put(u,SV,.35); low=f&(z<1.72)&(z>1.62)&(ay<1.02); p.put(low,SV)
    ws=f&(z>1.98)&(z<3.60)&(ay<hw-.10); p.put(ws,BLACK,.22); g=ws&(ay<hw-.16)&(z>2.30)&(z<3.28); p.put(g,(58,70,82),.06); p.put(g&(z>2.94)&(z<3.24)&(ay<.80),(150,156,156),.25); p.put(ws&(ay<.62)&(z>3.34)&(z<3.52)&(noise(p.y,z,.06,3)>.46),(222,200,70)); D=np.hypot(ay,z-2.13); p.put(ws&(D<.10),(206,206,198),.1); p.put(ws&(np.abs(yy+.22-(z-2.1)*.48)<.024)&(z<2.95),(15,15,17)); p.put(f&(z>3.66)&(ay<.24),(44,47,51))
    for Y,c1,c2,rd in ((.86,(246,240,214),(226,52,44),.115),(.60,(200,204,206),(150,60,56),.085)): D=np.hypot(ay-Y,z-1.43); p.put(f&(D<rd+.035),(56,42,44),.3); p.put(f&(D<rd),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.84,z-1.43); p.k[f&(D<.22)]=(0,0,1); p.k[(p.nx>.02)&(p.nx<=.10)&(np.abs(z-1.43)<.12)&(m<1.5)]=(0,0,.5); b=f&rr(yy,z,-.22,.22,1.30,1.58,.04); p.put(b,(224,226,228)); p.put(b&rr(yy,z,-.18,.18,1.335,1.545,.03),RD); p.put(b&(np.abs(yy)<.13)&(np.abs(z-1.44)<.06)&(noise(p.y,z,.05,4)>.42),(224,226,228)); p.word(f,yy,-.30,.30,1.13,1.23,(224,226,228),size=.05,much=.44)
    p.put(f&(ay<np.interp(z,[.60,1.10],[.56,.70]))&(z>.58)&(z<1.10),(19,20,22),.7)
    p.weather(3.66,light=0,soot=[(L-9.0,0,2.0,.5,.35)],ends=(0,L-3.5))
def cut(x,y,z): m=L-x; return z<np.interp(m,[0,3.1,3.3,6.5,6.7,21.1,21.3,26],[.42,.42,.92,.92,.72,.72,.92,.92])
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

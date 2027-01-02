# Tatra T1 (1951, 13.3 m, 2.4 m wide), Tatra T2 as built (1957, 14.0 m) and its rebuild T2R, the red and cream museum cars of Prague. T1 and T2 take the
# current through a trolley pole, the T2R through an orange diamond pantograph. After "Muzeum MHD, Tatra T1 5001", "J36 488 ET 5001, B-Ende", "Střešovice, Tatra
# T1 - 5001, zezadu", "Muzeum MHD, Tatra T2 6002" and "- zezadu", "20230319 DPP 6003", "Praha, Tatra T2R č. 6003" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
K=FAM.split("/")[1]; T1=K=="t1"; B=13.3 if T1 else 14.0; G0=.325; LT=B+2*G0; HW=1.20 if T1 else 1.25
CR,RD,BR,GY=(226,216,184),(190,34,30),(74,48,36),(148,154,158) if T1 else (226,216,184) if K=="t2" else (118,126,130)
SEC=polysec([(HW-.05,.33),(HW-.015,.70),(HW,1.0),(HW,1.60),(HW-.05,2.46),(HW-.10,2.64),(HW-.24,2.82),(HW-.47,2.95),(.42,3.03),(0,3.06)])
NZ=[.33,.58,.70,.84,1.56,1.66,2.46,2.52,2.74,2.86,2.98,3.061]; NM=[.60,.14,.0,.05,.07,.10,.40,.36,.40,.62,1.0,1.8]
RZ=[.33,.58,.70,.84,1.60,2.50,2.66,2.84,2.98,3.061]; RM=[.60,.12,.0,.05,.08,.22,.30,.60,1.0,1.8]
nose=lambda z:(G0+float(pchip(NZ,NM,np.array([min(max(z,.33),3.06)]))[0]),1.00,2.3,.09)
tail=lambda z:(G0+float(pchip(RZ,RM,np.array([min(max(z,.33),3.06)]))[0]),1.05,2.1,.09)
W0,W1=1.72,2.44; BELT=1.58; LOW=.84
DOORS=[(1.16,2.44),(6.10,7.38),(B-2.44,B-1.16)] if T1 else [(.98,2.28),(6.35,7.65),(B-2.38,B-1.08)]
def split(a,b,n,g=.15): u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
RW=split(DOORS[0][1]+.14,DOORS[1][0]-.14,3)+split(DOORS[1][1]+.14,DOORS[2][0]-.14,3 if not T1 else 2); LW=split(1.22,B-1.30,8 if T1 else 9)
BOG=(3.45,9.85) if T1 else (3.8,10.2)
def cut(m,y,z):
    mm=m-G0; q=np.minimum(np.abs(mm-BOG[0]),np.abs(mm-BOG[1])); return ((z<.60)&(q<1.12-.3*np.clip((z-.45)/.15,0,1)))|(z<.70)&(np.abs(y)<.84)&((mm<1.15)|(mm>B-1.15))
def paint(p,m,k):
    mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); SL=(188,192,194); p.put(z>0,CR); p.put((z<BELT)&(z>LOW),RD); p.put((z>LOW-.07)&(z<LOW+.005),BR); p.put((z>BELT)&(z<BELT+.022),(150,140,120)); p.put(z>2.74,GY)
    for a,b in DOORS: leafdoor(p,R,mm,a,b,.36,2.52,CR,4,glass=(.30,2.38),joint=(70,64,56),pad=.075); p.put(R&(mm>a+.02)&(mm<b-.02)&(np.abs(z-1.40)<.07),CR)
    for s,l in ((R,RW),(Lf,LW)):
        for a,b in l: p.win(s,mm,a,b,W0,W1,.06,frame=.03,fcol=(150,146,132),lit=True); p.put(s&(mm>a)&(mm<b)&(np.abs(z-2.14)<.016),(196,192,176))
    K=="t2r" and [p.seam(Lf&rr(mm,z,8.3,9.5,.98,1.38,.04),.86),p.seam(Lf&rr(mm,z,8.35,9.45,1.02,1.34,.03)&(np.mod(z,.09)<.045),.6)]
    p.word(p.flank,np.where(p.y>0,mm,B-mm),4.6,5.2,1.14,1.28,(70,40,30),size=.07)
    d=mm; f=(d<1.2)&(p.nx>.10); yy=p.y; u=np.where(ay>.95,.95+d*.55,ay)                       # the front: two panes, a corner pane, the display in the brow
    w=f&(z>1.70)&(z<2.44)&(ay>.035)&(ay<.76-.10*np.clip((z-2.2)/.24,0,1)); fr=f&(z>1.66)&(z<2.48)&(ay<.80); p.put(fr,(176,178,176),.3); p.glass(w,False,(62,72,80)); p.put(w&(z>2.26),(128,138,142),.3); p.put(w&(z<1.90),(104,108,106),.4); [p.put(w&(np.abs(yy-s*.20-(z-1.7)*s*.5)<.018)&(z<2.1),(20,20,22)) for s in (-1,1)]
    c=(ay>.84)&(d<1.04)&(z>1.72)&(z<2.42-.28*np.clip((.52-d)/.3,0,1)); p.put((ay>.82)&(d<1.07)&(z>1.69)&(z<2.45-.28*np.clip((.52-d)/.3,0,1)),(176,178,176),.3); p.glass(c,False,(62,72,80))
    q=f&(ay<.66)&(z>2.55)&(z<2.76); p.put(q,(26,28,34),.3); p.put(q&(yy>-.60)&(yy<.28)&(z>2.60)&(z<2.71)&(noise(yy,z,.05,3)>.44),(226,228,226)); p.put(q&(yy>.38)&(yy<.58)&(z>2.59)&(z<2.72)&(noise(yy,z,.05,8)>.42),(226,228,226))
    lk=f&(z<1.5)&(z>.85); h=1.14
    if not T1: p.put(lk&(np.abs(z-h)<.050*np.clip(1.10-ay,0,1)),SL,.2)
    p.put(lk&(np.hypot(yy,z-h)<.17),SL,.2); light(p,1,lk,np.hypot(yy,z-h),.13); p.word(lk,yy,-.24,.24,.88,.98,(196,160,80),size=.06)
    e=B-mm; r=(e<1.05)&(p.nx<-.10)                                          # the rear: one wide pane between two narrow ones, a red lamp and its two small ones
    p.put((r|(e<.95))&(z>1.68)&(z<2.52)&(ay<1.24)&(e<.95),(176,174,160),.3); g=(e<.90)&(z>1.72)&(z<2.48)&~((np.abs(ay-.60)<.030)|(np.abs(ay-.95)<.030)); p.glass(g,True); p.put(g&(np.abs(z-1.95)<.018),(150,146,132))
    rk=(p.nx<-.3)&(z<1.6)&(e<.9); p.put(rk&(np.hypot(p.y,z-1.34)<.12),(176,26,26),.2)
    if K=="t2": q=r&(ay<.74)&(z>2.60)&(z<2.84); p.put(q,(24,26,31),.3); p.put(q&(z>2.65)&(z<2.79)&(ay<.68)&(np.abs(p.y-.34)>.06)&(noise(p.y,z,.05,5)>.44),(226,228,226))                     # 6002 shows its line at the rear too
    for zz in (.99,): light(p,-1,rk,np.hypot(ay-.66,z-zz),.085)
    p.weather(2.76,dirt=.5,light=.10,ends=(1.2,LT-1.2))
def roof(k,at,on):
    rc=(118,122,124)
    if K=="t2r": x=at(G0+4.1); box(x-1.15,x+1.15,-.55,.55,3.02,3.12,(96,102,106),.7,.03); diamond(x,3.10,TWIRE,col=(206,70,24),w=.76)
    else:
        x=at(G0+6.2); box(x-.9,x+.9,-.34,.34,3.02,3.10,rc,.7,.03); prim("cyl",(x,0,3.20),(.34,.34,.22),(70,72,74),.6); e=at(G0+11.9); rod((x,0,3.26),(e,0,TWIRE),.065,(150,152,150)); prim("cyl",(e,0,TWIRE),(.16,.16,.10),(60,62,64),.5,axis="y")
        rod((e+.05,0,TWIRE-.1),(at(LT-G0-.10),0,1.35),.012,(150,140,120))
    for s in (-1,1): trap(at(G0+10.9),at(G0+10.5),.20,3.00,3.08,rc,.06,.06) if s>0 else None
def below(k,at,on):
    coupler(at(G0-.02),1,.50,.9); coupler(at(LT-G0+.02),-1,.50,.9); box(at(G0+.62),at(G0+.54),-.95,.95,.14,.34,(66,64,60),.8)
    for s in (-1,1): rod((at(G0+.55),s*(HW-.05),2.30),(at(G0+.52),s*(HW+.16),2.20),.016,(150,150,146)); prim("cyl",(at(G0+.50),s*(HW+.18),2.16),(.17,.17,.04),(206,204,190),.4,axis="x")
taper=None if T1 else lambda m:1-.17*np.maximum(0,np.maximum(2.3-m+G0,m-G0-B+2.4))/HW              # the end doors of the T2 stand on a slanting wall like those of the T3 (seen on "Muzeum MHD, Tatra T2 6002, zezadu"; the angle is the T3's); none to be seen on the T1
go(rows(dict(cuts=(0,LT),sec=SEC,taper=taper,floor=(.34,.50,.84),front=nose,rear=tail,paint=paint,bogies=((G0+BOG[0],1.9,.70),(G0+BOG[1],1.9,.70)),roof=roof,below=below,cut=cut)))

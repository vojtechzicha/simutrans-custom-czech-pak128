# ČKD Tatra KT8D5 with a low middle section (KT8D5N, KT8D5R.N1, .N2, .N2P: 30.3 m, bogies 7.5 m apart, the joints over the two middle ones) and Tatra T6A5 (14.7 m).
# Brno, Prague and Plzeň have a cab and doors at both ends, Ostrava's KT8D5R.N1 run one way with a plain rear. Sides solved by perspective from "Ostrava, Tatra
# KT8D5R.N1 č. 1504" (left) and "č. 1500" (right), measure/kt8d5.py; faces after these, "KT8D5R.N2P 293, 289 Plzeň", "Brno tram 2022 09", "Tatra T6A5 na Moraváku" and "Brno, 140 let
# MHD (14), náměstí Svobody, Tatra T6A5" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); T6=N=="t6a5"; ONE=T6 or OP=="dpo"; B=14.7 if T6 else 30.3; G0=.35 if T6 else .47; KINK=1.13 if not T6 else 1.13; J=() if T6 else (11.4,18.9); CUTS=(0,*(G0+j for j in J),B+2*G0); BOG=(4.0,10.7) if T6 else (3.9,11.4,18.9,26.4); HW=1.24
SEC=polysec([(1.19,.33),(1.23,.70),(HW,1.0),(HW,1.60),(1.205,2.78),(1.20,2.90),(1.09,3.00),(.62,3.09),(0,3.12)])
NZ=[.33,.62,.66,.84,.88,1.55,1.66,2.88,2.94,3.02,3.121]; NM=[.40,.30,.0,.0,.04,.05,.09,.24,.26,.46,1.3]
nose=lambda z:(G0+float(pchip(NZ,NM,np.array([min(max(z,.33),3.12)]))[0]),.17,4.0,.03)
def taper(m):
    mm=m-G0; return 1-((.40*np.maximum(0,np.maximum(KINK-mm,mm-B+KINK))) if not T6 else .40*np.maximum(0,KINK-mm)+.22*np.maximum(0,mm-12.28))/HW                       # a flat front between two slanting walls, which begin where the first door ends: the face is 1.7 m wide
W0,W1=1.70,2.79; BELT,LOW=1.57,.70; DIP=(12.45,17.85); mir=lambda l:[(B-b,B-a) for a,b in l][::-1]
if T6: DR=[(1.17,2.50),(6.94,8.28),(12.32,13.62)]; DL=[]; PR=[(3.06,4.74),(4.92,6.60),(8.58,10.20),(10.40,12.02)]; PL=[(1.21,2.87),(3.08,4.83),(5.02,6.71),(6.89,8.52),(8.72,10.32),(10.54,12.12)]; PM=[]
else:
    D=[(1.17,2.42),(7.05,8.46)]; DR=D+[(14.45,15.85)]+mir(D); DL=[] if ONE else DR; W=[(3.06,4.78),(4.93,6.64),(8.70,10.42)]; PM=[(12.48,14.14),(16.16,17.82)]; PR=W+mir(W); PL=PR if not ONE else [(1.21,2.38),(3.04,4.76),(4.91,6.63),(6.88,8.42),(8.66,10.40)]; PL=PL if not ONE else PL+mir(PL)
def belt(m,hi=BELT,lo=1.13): return np.full_like(m,hi) if T6 else np.interp(m,[DIP[0],DIP[0]+.90,DIP[1]-.90,DIP[1]],[hi,lo,lo,hi])
def cut(m,y,z):
    mm=m-G0; q=np.minimum.reduce([np.abs(mm-b) for b in BOG]); return ((z<.64)&(q<1.16-.35*np.clip((z-.42)/.22,0,1)))|(z<.66)&(np.abs(y)<.86)&((mm<.9)|(mm>B-.9))
S=dict(door=(40,43,47),bump=(150,154,156),mask=(26,28,31),led=(206,216,84),frame=(26,28,31),ac=(212,216,217),pan=(198,160,34),nose=None,box=(70,74,78),over=None)
def body(livery):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); o=dict(S); b=belt(mm); o.update(livery(p,mm,b) or {}); ne=np.minimum(mm,B-mm)
        for s,DD,P in ((R,DR,PR),(Lf,DL,PL)):
            for a,c in P: p.win(s,mm,a,c,W0,W1,.07,frame=.035,fcol=o["frame"],lit=True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.38)<.016),(70,75,80))
            for a,c in PM+([(14.36,15.94)] if ONE and J and s is Lf else []):                                                  # the low windows, their outer lower corners cut off
                x=(mm-a) if a<B/2 else (c-mm); lo=np.interp(x,[0,.85],[1.70,1.26]) if a<14 or a>16 else np.full_like(mm,1.26); q=s&rr(mm,z,a-.035,c+.035,1.22,W1+.035,.08)&(z>lo-.04); p.put(q,o["frame"],.3); p.glass(s&rr(mm,z,a,c,1.26,W1,.07)&(z>lo),True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.38)<.016),(70,75,80))
            for a,c in DD:
                n=3 if c-a<1.25 else 4; o["over"] and p.put(s&(mm>a)&(mm<c)&(z>2.5)&(z<2.93),o["over"]); leafdoor(p,s,mm,a,c,.36,2.52,o["door"],n,glass=(.26,2.40),joint=(30,32,35),pad=.07); p.put(s&(mm>a+.02)&(mm<c-.02)&(np.abs(z-1.46)<.055),o["door"])
        o.get("marks") and ostrava(p,mm,sum(DR[1])/2,2.55,2.94)
        for e in (1,-1): face(p,mm,o,e)
        for j in (J): p.seam(p.flank&(np.abs(mm-j)<.30)&(z>.6),.9)
        for a in ((9.2,) if T6 else (6.0,24.3)): q=Lf&rr(mm,z,a,a+.55,1.0,1.3,.03); p.seam(q&(np.mod(z,.08)<.04),.7)
        rb=z>2.96; p.c[rb&(np.abs(np.mod(mm,1.60)-.8)<.014)]*=.88; p.weather(2.92,dirt=.8,light=.10,soot=[] if J else [(CUTS[-1]-G0-3.6,0,1.3,.7,.5)],ends=(1.3,CUTS[-1]-1.3))
    return paint
def face(p,mm,o,e):
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; cab=e>0 or not ONE; g=(p.nx*e>.45)&(d<.9); s=(d<KINK)&p.flank; G=(58,68,76)
    if cab:                                                                # the driver's window on the slanting wall, the flat windscreen with the display in its top
        q=s&(d>.20)&(d<1.04)&(z>1.66)&(z<2.88); p.put(q,o["frame"],.3); i=s&(d>.25)&(d<.99)&(z>1.71)&(z<2.83); p.glass(i,False,G); p.put(i&(np.abs(z-2.10)<.018),(150,154,156)); p.put(i&(z<2.08),(84,92,98),.3)
        w=(g|(d<.24)&(p.nx*e>.05))&(z>1.64)&(z<2.93); p.put(w,o["mask"],.3); i=g&rr(yy,z,-.74-.04*1,.78,1.69,2.90,.05); p.glass(i,False,G); p.put(i&(z>2.56),(28,31,33),.3); p.put(i&(z<1.92)&(ay<.66),(110,118,122),.3); led(p,i,yy,z,-.56,.56,2.60,2.86,bg=(28,31,33),col=o["led"]); [p.put(i&(np.abs(yy-k*.20-(z-1.69)*.50*k)<.020)&(z<2.30),(14,14,16)) for k in (-1,1)]
    else:
        q=(d<.98)&(z>1.66)&(z<2.84); p.put(q,o["frame"],.3); i=(d<.94)&(z>1.71)&(z<2.79)&~(s&(d<.24))&~(g&(ay>.74)); p.glass(i,True)
    p.put((g|(d<.40)&(p.nx*e>.05)|s&(d<.34))&(z>.66)&(z<.85),o["bump"],.5)
    zl=1.05; lk=g&(z<1.5)&(z>.84)
    if cab: p.put(lk&(np.hypot(ay-.60,z-zl)<.125),(60,63,66),.3); light(p,e,lk,np.hypot(ay-.60,z-zl),.098,off=(214,214,206) if e<0 else None); e<0 and [light(p,-1,s&(d<.5),np.hypot((d-.30)*1.2,z-.96),.09)]
    else: p.put(lk&(ay>.62)&(ay<.74)&(z>.94)&(z<1.34),(222,120,40)); light(p,-1,lk,np.hypot(ay-.66,z-1.02),.10)
    p.put(s&(d>.24)&(d<.34)&(z>1.10)&(z<1.26),(222,120,40)); p.put(s&(d>.24)&(d<.34)&(z>.92)&(z<1.08),(200,202,198)); tcorner(p,e,e,d+G0,zl if e>0 else 1.0,.60,1.12)
# ---------------------------------------------------------------- the liveries
def unifik(p,mm,b):
    DG,RD,WT=(66,74,76),(192,30,34),(214,216,217); z=p.z; p.put(z>0,RD); p.put(z>b-.13,WT); p.put(z>b,DG); p.put(z>2.86,(196,200,202)); p.put(z>2.97,(164,169,172)); p.put(z<.78,WT); return dict(door=(150,156,159),frame=(40,44,46),led=AMB if OP=="dpmb" else S["led"],ac=(216,210,190) if T6 else S["ac"],bump=(150,154,156) if T6 else (34,36,39),pan=(74,78,82) if T6 else S["pan"])
def dpob(p,mm,b):                                                          # the KT8 after 1500 with its ochre line and door heads, the T6A5 after 1108, 1111 and 1130 without them
    BL,OC,WT=(38,104,166) if not T6 else (30,100,178),(226,146,30),(214,216,214); z=p.z; p.put(z>0,WT); p.put(z>b+.02,BL); p.put(z>2.97,(60,96,138)); l=.66 if not T6 else .90; p.put(z<l,BL); T6 or p.put((z>=l)&(z<l+.14),OC); q=(mm<KINK)&(z<1.60)&(z>1.60-.15*np.clip((KINK-mm)/.9,0,1)); p.put(q,BL); p.word(p.nx>.5,p.y,-.24,.24,1.18,1.38,(30,70,130),size=.07)
    return dict(door=OC,over=None if T6 else OC,bump=BL if T6 else OC,frame=(26,30,34),box=(54,58,62))
def dpot(p,mm,b):
    TQ,TR,WT=(0,166,206),(56,182,216),(222,228,230); z=p.z; p.put(z>0,TQ); p.put(z>2.97,TR); l=b-.14*np.clip((KINK-np.minimum(mm,B-mm))/.95,0,1); p.put((z>l-.10)&(z<=l),WT); p.word(p.nx>.5,p.y,-.22,.22,1.22,1.38,WT,size=.07); p.word(p.flank,np.where(p.y>0,mm,B-mm),3.0,3.4,1.16,1.40,(22,50,80),size=.06); return dict(door=(44,48,52),bump=TQ,box=(40,150,180),marks=True,pan=(198,160,34))
def dppr(p,mm,b):
    GY,RD,WT=(176,179,180),(188,34,30),(222,222,218); z=p.z; p.put(z>0,RD); p.put(z>b-.09,WT); p.put(z>b,(34,37,40)); p.put(z>2.90,(150,154,156)); p.put(z<.80,GY); q=np.minimum(mm,B-mm)<.9; p.put(q&(z>1.34)&(z<BELT),WT); return dict(door=(160,164,166),led=AMB,bump=(208,210,208),mask=(26,28,31),pan=(170,136,36))
def pid(p,mm,b):
    GY,RD=(196,199,201),(196,30,38); z=p.z; f=p.flank; p.put(z>0,GY); ne=np.minimum(mm,B-mm); p.put(f&(ne>KINK)&(z>b)&(z<2.84),(30,33,36)); q=f&(((ne>2.46)&(ne<5.0))|((ne>8.50)&(ne<10.95))); p.put(q&((z<b)|(z>2.84)&(z<3.02)),RD)
    for e in (1,-1): d=mm if e>0 else B-mm; p.put((p.nx*e>.3)&(d<.9)&(p.y*e>.03)&(z<1.42),RD); p.put((d<1.0)&(z<.66)&(p.y*e>.03)&(p.nx*e>.3),RD)
    return dict(door=(40,43,47),led=(190,210,80),bump=(60,63,66),pan=(214,170,30))
def pmdp(p,mm,b):
    YE,GY,WT=(228,186,18),(100,110,118),(222,224,222); z=p.z; p.put(z>0,YE); p.put(z>b-.10,GY); p.put(z>2.86,YE); p.put(z>2.98,(150,154,158)); p.put((z>.68)&(z<.84),WT); return dict(door=YE,bump=WT,mask=(40,44,48),led=(190,210,80))
LIV_={"dpmbsedobilocervena":unifik,"dpomodrozluta":dpob,"dpotyrkysova":dpot,"dppcervenobiloseda":dppr,"pidsedocervena":pid,"pmdpzlutosedobila":pmdp}
def roof(o,down):
    def f(k,at,on):
        q=3.06; bx=o["box"]; pc=o["pan"]
        if k==0:
            x0,x1=at(G0+1.95),at(G0+.75); trap(x0,x1,.62,3.06,3.38 if not T6 else 3.50,o["ac"],.14,.14); [box(x0+.3+.18*i,x0+.40+.18*i,s*.56-.08,s*.56+.08,3.18,3.30,(36,38,40),.8) for i in range(4) for s in (-1,1)]
            P=at(G0+3.45)
            if down: box(P-.9,P+.9,-.5,.5,3.10,3.18,(90,94,98),.7,.02); [rod((P-.8,s*.34,3.24),(P+.8,s*.34,3.30),.03,pc) for s in (-1,1)]; prim("box",(P+.75,0,3.34),(.10,1.5,.05),(58,60,64),.6)
            else: pantograph(P,1,3.10,TWIRE,col=pc,w=.72,reach=1.35)
            rod((at(G0+.9),-1.0,2.98),(at(G0+2.8),-.70,3.12),.03,(60,62,64)); trap(at(G0+8.6),at(G0+6.2),.52,q,q+.28,bx,.25,.06)
            for m in (5.2,9.6): trap(at(G0+m+.35),at(G0+m-.35),.36,q,q+.10,(128,132,136),.05,.05)
        elif k==1: [trap(at(G0+m+.40),at(G0+m-.40),.50,q,q+.16,(128,132,136) if OP!="dpo" else o["box"],.05,.05) for m in (13.2,17.1)]
        else:
            trap(at(G0+24.2),at(G0+21.6),.52,q,q+.28,bx,.25,.06); [trap(at(G0+m+.35),at(G0+m-.35),.36,q,q+.10,(128,132,136),.05,.05) for m in (20.3,26.0)]
            not ONE and trap(at(G0+B-.75),at(G0+B-1.95),.62,3.06,3.38,o["ac"],.14,.14)
    return f
def below(k,at,on):
    L=CUTS[-1]; n=len(CUTS)-2
    if k==0: coupler(at(G0+.02),1,.52,.55 if not T6 else .9); box(at(G0+.66),at(G0+.58),-.95,.95,.14,.34,(74,72,68),.8)
    if k==n: coupler(at(L-G0-.02),-1,.52,.55 if not T6 else .9)
    for e,m in ((1,G0+.30),(-1,L-G0-.30)):
        if (e>0 and k==0) or (e<0 and k==n and not ONE):
            for s in (-1,1): box(at(m)-.06,at(m)+.06,s*1.16-.11,s*1.16+.11,2.00,2.42,(24,25,27),.5,.03); rod((at(m+e*.2),s*.86,2.98),(at(m),s*1.16,2.42),.022,(30,31,33))
def spec(down=False):
    o=dict(S)
    class P_:
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(LIV_[LIV](P_(),np.full(1,5.),np.full(1,1.)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,taper=taper,floor=(.34,.50,.80),paint=body(LIV_[LIV]),bogies=[(G0+b,1.9,.70) for b in BOG],roof=roof(o,down),below=below,cut=cut,gap=.44,bellow=(1.04,.62,2.98),bellowcol=(132,136,138))
if __name__=="__main__": go(rows(spec())+(rows(spec(True)) if T6 else []))

# The Astra family: Inekon LTM 10.08 and Škoda 03T (Astra, in Brno Anitra), Inekon T2001 and 01 Trio: two ends on a bogie each and a low middle section of 7.5 m that
# hangs between them; the Škoda 05T Vektra has one more bogie section of 4.33 m and a second hanging one. Measured on photographs (measure/ltm_astra.py, trio.py;
# Wikimedia Commons): "Ostrava, Škoda 03T2 Astra č. 1203" and "… č. 1207", "Inekon 01 Trio - 1" and "- back"; "Plzen main station 2017-05-22 08", "Prototyp Škoda 05T".
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); TRIO="trio" in N; V5="05t" in N; G0=.30; HW=1.23
J=(6.55,14.05,18.38,25.88) if V5 else (6.55,14.05) if not TRIO else (6.315,13.815); B=31.93 if V5 else 20.09 if not TRIO else 20.13; CUTS=(0,*(G0+j for j in J),B+2*G0); BOG=(3.9,16.21,B-3.7) if V5 else (3.9,B-3.7) if not TRIO else (3.8,B-3.8)
SEC=polysec([(1.17,.28),(1.215,.60),(HW,.95),(HW,2.60),(1.19,2.84),(1.00,3.07),(.80,3.15),(0,3.18)])
NZ=[.28,.50,.60,.80,.84,1.18,2.87,3.00,3.12,3.181]; NM=[.24,.10,.0,.0,.14,.15,.46,.60,.95,1.8]
if TRIO: NM=[.20,.08,.0,.0,.03,.06,.42,.62,1.05,1.9]
RM=[.20,.15,.0,.0,.12,.14,.42,.52,.85,1.8]
P_=lambda M,c=(.25,5.0,.50):lambda z:(G0+float(pchip(NZ,M,np.array([min(max(z,.28),3.18)]))[0]),*c)                   # a bumper 2.2 m wide, bent back half a metre at its ends
nose=P_(NM) if not TRIO else P_(NM,(.30,4.0,.42)); tail=nose if TRIO else P_(RM,(.85,4.0,.10))
mir=lambda l,c:[(2*c-b,2*c-a) for a,b in l][::-1]
CAB=(.66,1.60) if not TRIO else (.56,1.76); D1=(1.90,2.80); W1_=[(2.91,4.27),(4.40,J[0]-.48)]; C2=J[0]+3.75                                       # one end, the hanging section and its middle
ED=[(C2-3.02,C2-1.50),(C2+1.50,C2+3.02)]; EW=[(C2-1.40,C2-.06),(C2+.06,C2+1.40)]
if V5: s5=J[2]-J[0]; HD=[ED,[(a+s5,b+s5) for a,b in ED]]; HWN=[EW,[(a+s5,b+s5) for a,b in EW]]; MW=[(14.60,16.15),(16.28,17.83)]; RD=(B-2.14,B-1.26); RWN=[(25.88+.89,25.88+2.18),(25.88+2.35,25.88+3.81)]
else: HD=[ED]; HWN=[EW]; MW=[]; RD=(B-2.80,B-1.90) if TRIO else (17.95,18.83); RWN=mir(W1_,B/2) if TRIO else [(14.94,16.23),(16.40,17.86)]
DR=[D1]+[d for h in HD for d in h]+[RD]; LOWR=[w for h in HWN for w in h]; HIR=W1_+MW+RWN; HIL=[(1.84,2.79)]+W1_+MW+(mir([(1.84,2.79)]+W1_,B/2) if TRIO else RWN+[(B-2.14,B-1.26)])
LOWL=[w for h in HD for w in ([(h[0][0],h[0][1]),(h[0][1]+.15,h[0][1]+1.52),(h[0][1]+1.66,h[0][1]+3.04),(h[1][0],h[1][1])])]
W0,W1,L0,L1=(1.53,2.61,1.22,2.34) if not TRIO else (1.40,2.70,1.33,2.62)
def low(m): return np.logical_or.reduce([(m>a)&(m<b) for a,b in zip(J[::2],J[1::2])])                                                                  # the hanging, low sections
def cut(m,y,z): q=np.minimum.reduce([np.abs(m-G0-b) for b in BOG]); return (z<.40)&(q<1.25-.5*np.clip((z-.28)/.12,0,1))
S=dict(door=(40,43,47),over=None,band=None,frame=(24,26,29),led=(190,206,84),ac=(206,210,212),pan=(198,140,34),lamp=(28,30,33),bump=None,box=(58,61,65),rim=.10,bellow=(46,48,51),post=None)
def body(livery):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); o=dict(S); lo=low(mm); o.update(livery(p,mm,lo) or {})
        for s,H,LL in ((R,HIR,LOWR),(Lf,HIL,LOWL)):
            for a,c in H: p.win(s,mm,a,c,W0 if o["band"] is None or TRIO else 1.46,W1,.05,frame=.03,fcol=o["frame"],lit=True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.28)<.014),(52,56,60))
            for a,c in LL: p.win(s,mm,a,c,L0,L1,.05,frame=.03,fcol=o["frame"],lit=True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.16)<.014),(52,56,60))
        for a,c in DR:
            n=1 if c-a<1 else 2; w=(c-a)/n; o["over"] and p.put(R&(mm>a)&(mm<c)&(z>2.5)&(z<2.84),o["over"]); p.put(R&(mm>a-.045)&(mm<c+.045)&(z>.30)&(z<2.66),(26,28,31)); p.put(R&(mm>a)&(mm<c)&(z>.32)&(z<2.62),o["door"],.35)
            for i in range(n): p.win(R,mm,a+i*w+o["rim"],a+(i+1)*w-o["rim"],.58,2.50,.04,frame=0,lit=True)
            n==2 and p.put(R&(np.abs(mm-(a+c)/2)<.020)&(z>.32)&(z<2.62),(26,28,31))
        face(p,mm,o,1); face(p,mm,o,-1)
        rb=z>2.90; p.c[rb&(np.abs(np.mod(mm,1.30)-.6)<.012)]*=.90; p.weather(2.86,dirt=.6,light=.08,ends=(1.3,CUTS[-1]-1.3))
    return paint
def lean(z): return CAB[0]+(.36 if not TRIO else .42)*np.clip((z-1.25)/1.4,0,1)                       # the front edge of the cab window, which leans with the windscreen
def face(p,mm,o,e):
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; cab=e>0 or TRIO; g=(p.nx*e>.45)&(d<1.5); G=(58,68,76)
    if cab:                                                                # the cab window leans with the windscreen
        f=lean(z); q=p.flank&(d>f-.06)&(d<CAB[1]+.05)&(z>1.38)&(z<2.66); p.put(q,o["frame"],.3); i=p.flank&(d>f)&(d<CAB[1])&(z>1.44)&(z<2.61); p.glass(i,False,G)
        t=.98 if not TRIO else 1.00; w=g&rr(yy,z,-t,t,1.18,2.92,.07 if not TRIO else .16); p.put(w,(26,28,31),.3); i=g&rr(yy,z,-t+.05,t-.05,1.24,2.87,.05 if not TRIO else .13); p.glass(i,False,G); p.put(i&(z>2.52),(36,41,46),.3); p.put(i&(z<1.62)&(ay<.66),(112,122,126),.3)
        if e>0: led(p,i,yy,z,-.60,.60,2.56,2.84,bg=(36,41,46),col=o["led"]); p.put(i&(np.abs(yy-.10-(z-1.24)*.66)<.020)&(z<1.95),(14,14,16))
    else:
        w=(d<.60)&(p.nx*e>.15)&(z>1.50)&(z<2.66); p.put(w&g&(ay<1.06),o["frame"],.3); p.glass(g&(ay<1.0)&(z>1.56)&(z<2.60),True)
    if o["bump"] is not None: p.put((g|(d<1.84))&(z>.60)&(z<.80),o["bump"],.5)
    lz=1.06 if not TRIO else 1.00; lk=g&(z>.84)&(z<1.20)
    if cab and not TRIO: p.put(lk&(ay>.52)&(ay<.98)&(z>.96)&(z<1.16),o["lamp"],.3); light(p,e,lk,np.maximum(np.abs(ay-.70)*.8,np.abs(z-lz)),.085); p.put(lk&(ay>.85)&(ay<.94)&(z>.99)&(z<1.13),(222,120,40))
    elif cab: light(p,e,lk,np.hypot(ay-.72,z-lz),.085); p.put(lk&(np.hypot(ay-.84,z-lz-.02)<.055),(220,222,220))
    else: p.put(lk&(ay>.80)&(ay<1.0)&(z>.88),(44,40,40)); light(p,-1,lk,np.hypot(ay-.90,z-lz),.09)
    tcorner(p,e,e,d+G0,lz,.66,1.20)
# ---------------------------------------------------------------- the liveries; lo = on a low section
def dpob(p,mm,lo):
    BL,OC,WT=(44,110,190),(232,152,20),(218,220,220); z=p.z; p.put(z>0,WT); p.put((z>1.18)&(z<2.76)&p.flank,BL); p.put(z<.53,BL); p.put((z>=.53)&(z<.61),OC); d=mm; p.put((d<lean(z)-.12)&(z>.80),WT)
    p.put((p.nx>.45)&(mm<1)&(p.ay<.53)&(z>.95)&(z<1.17),BL); e=B-mm; p.put((e<.62)&(z>.80),WT); TRIO and p.put((p.nx>.4)&(mm<1)&(z<1.18)&(z>.94+.24*np.clip(p.ay/.9,0,1)**2)&(p.ay<.95),BL); return dict(door=OC,over=OC,bump=OC)
def dpmo(p,mm,lo):
    RD,NV,WT=(204,30,38),(40,44,120),(220,222,222); z=p.z; f=p.flank; p.put(z>0,WT); ne=np.minimum(mm,B-mm); a=lean(z)-.08; h=np.where(lo,1.26,1.32); p.put(f&(z>h)&(z<2.75)&(ne>a),(28,30,33),.3); p.put(f&(z>h-.07)&(z<=h)&(ne>a),RD); p.put(f&(z>=2.75)&(z<2.92)&(ne>a),RD)
    p.put((z>.59)&(z<.80),RD); p.put(z<=.59,NV); p.put((p.nx>.4)&(mm<1)&(z<1.18)&(z>.92+.26*np.clip(p.ay/.93,0,1)**2)&(p.ay<.95),RD); p.word(f,np.where(p.y>0,mm,B-mm),4.0,5.4,.92,1.12,RD,size=.09); return dict(door=(224,226,227),band=1,bellow=(140,146,150),ac=(168,174,178),led=(150,190,70),bump=RD)
def anitra(p,mm,lo):                                                       # Brno: a red band on the roof's edge, the red of the sides sweeping down to the bumper at both ends
    RD,WT=(196,28,36),(216,219,220); z=p.z; f=p.flank; ne=np.minimum(mm,B-mm); p.put(z>0,WT); p.put(z>3.00,(176,180,183)); h=np.where(lo,1.20,1.38); p.put(f&(z>2.74)&(z<3.02)&(ne>1.1),RD); p.put(f&(z>h)&(z<2.66)&(mm>lean(z)-.08),(28,30,33),.3); t=np.where(ne<2.9,.80+(h-.17-.80)*np.clip((ne-.45)/2.35,0,1),h-.17); p.put(f&(ne<2.9)&(mm<B/2)&(z>t+.17)&(z<=h)&(mm>.50),(28,30,33),.3); p.put(f&(z<t)&(z>.60),RD)          # the red ends in a slope to the bumper, a white line and the grey above it (1805)
    return dict(door=(70,74,78),band=1,bump=RD,led=AMB,bellow=(62,65,69))
def pmdp(p,mm,lo):
    YE,GB,WT=(232,190,20),(92,100,104),(226,227,222); z=p.z; f=p.flank; p.put(z>0,YE); ne=np.minimum(mm,B-mm); h=1.18; p.put(f&(z>h)&(z<2.68)&(mm>1.84)&(mm<B-.5),GB); p.put((z>.60)&(z<.82),WT); return dict(door=YE,bump=WT,led=(190,206,84))
def skoda(p,mm,lo):                                                        # the demonstrator: white, the hanging sections blue with a white wedge
    BU,WT=(24,92,168),(222,225,227); z=p.z; f=p.flank; p.put(z>0,WT)
    for a,b in zip(J[::2],J[1::2]): u=(mm-a) if True else 0; p.put(f&(mm>a)&(mm<b)&(z<2.95)&(z>.34),BU); p.put(f&(mm>b-3.4+2.4*np.clip((z-.34)/1.0,0,1)**1)&(mm<b)&(z<1.27),WT)
    p.put((mm<1.5)&(p.ay>.90)&(z>.84)&(z<2.95)&~f,BU); p.put(f&(mm<lean(z))&(z>.84)&(z<2.9),BU); p.put(f&(mm>B-5.8)&(z>2.70)&(z<2.95),BU); p.put((p.nx>.4)&(mm<1)&(z>.84)&(z<1.18),BU)
    p.word(f,np.where(p.y>0,mm-B+5.5,B-3.3-mm),0,2.2,.86,1.16,BU,size=.12); p.put(f&(np.hypot(np.where(p.y>0,mm-1.9,mm-3.9),z-1.0)<.22),BU); return dict(door=(214,218,220),bump=(200,204,206),bellow=(80,84,88))
LIV_={"dpomodrozluta":dpob,"dpmobilomodrocervena":dpmo,"dpmbbilocervena":anitra,"pmdpzlutoseda":pmdp,"skodabilomodra":skoda}
def roof(o):
    def f(k,at,on):
        q=3.12; bx=o["box"]
        if k==0:
            x0,x1=at(G0+2.25),at(G0+.60); trap(x0,x1,.56,q,3.46,o["ac"],.16,.16); [box(x0+.28+.11*i,x0+.33+.11*i,s*.50-.06,s*.50+.06,3.24,3.36,(50,53,56),.8) for i in range(7) for s in (-1,1)]
            pantograph(at(G0+3.90),1,3.18,TWIRE,col=o["pan"],w=.70,reach=1.30); box(at(G0+6.0),at(G0+5.2),-.62,.62,q,3.32,bx,.8,.04)
        L=[(7.1,8.5),(8.7,10.1),(10.3,11.6),(11.8,13.3),(14.6,15.8),(16.0,17.4)]+([(18.8,20.2),(20.4,21.8),(22.0,23.4),(23.6,25.0),(26.4,27.6),(27.9,29.2)] if V5 else [])
        for i,(a,b) in enumerate(L):
            if on(G0+(a+b)/2): h=(.22,.30,.18,.26)[i%4]; box(at(G0+b),at(G0+a),-.70 if i%2 else -.60,.60 if i%2 else .70,q,q+h,bx if i%3 else (96,100,104),.8,.04); [box(at(G0+b)+.15+.2*j,at(G0+b)+.20+.2*j,-.55,.55,q+h-.01,q+h+.015,(40,43,46),.9) for j in range(5)]
        if k==0: rod((at(G0+1.3),-.95,2.98),(at(G0+2.9),-.66,3.20),.025,(60,62,64))
    return f
def below(k,at,on):
    n=len(CUTS)-2
    for e,m in ((1,G0+.80),(-1,CUTS[-1]-G0-.80)):
        if (e>0 and k==0) or (e<0 and k==n and TRIO):
            for s in (-1,1): box(at(m)-.06,at(m)+.06,s*(HW+.17)-.11,s*(HW+.17)+.11,1.95,2.36,(24,25,27),.5,.03); rod((at(m),s*(HW-.06),2.72),(at(m),s*(HW+.17),2.36),.022,(30,31,33))
def spec():
    o=dict(S)
    class Q_:
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(LIV_[LIV](Q_(),np.full(1,5.),np.zeros(1,bool)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,rear=tail,paint=body(LIV_[LIV]),bogies=[(G0+b,1.9,.66) for b in BOG],roof=roof(o),below=below,cut=cut,gap=.42,bellow=(1.08,.36,3.00),bellowcol=o["bellow"],free=1.0)
if __name__=="__main__": go(rows(spec()))

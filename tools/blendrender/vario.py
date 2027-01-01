# The Pragoimex trams: Vario LF, LF plus, LFR, LF plus/o (one body of 15.1 m), LF2 and LF2 plus (two sections of 11.3 m), LF3 and LF3/2 (11.3 + 7.5 + 11.3 m),
# LF2/2 IN, EVO1 and EVO1/o (15.1 m), EVO2 (21.65 m). Bogies of the Varios stand 7.5 m apart and the joints hang over them, which gives all the lengths.
# Sides solved by perspective from "Ostrava, Vario LF2R.S č. 1402", "Ostrava, Vario LF3.E č. 1601", "Olomouc, Vario LF+O č. 108 and 107", "Olomouc, EVO 1 č. 214 and
# EVO 1o č. 121", "Most tram 2022 3", "Litvínov tram EVO2"; faces after "Ostrava, Vario LF3-2.E č. 1653", "Olomouc, EVO 1 č. 214", "Most tram 2024 2",
# "EVO2 373 Plzeň", "Plzeň, tramvaj VarioLF2 2 IN (01)", "Most, nádraží, tram 314 - Vario LF" and "- zezadu" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); G0=.50
EVO2=N=="evo2"; EVO1=N.startswith("evo1"); IN=N=="variolf2_2in"; LF3=N.startswith("variolf3"); LF2=IN or N.startswith(("variolf2","vario_lf2")); BACK=N.endswith("_o")                     # BACK: a pair coupled back to back, doors on both sides
BOTH=IN or N=="variolf3_s2"                                                # a cab at both ends
B=30.1 if LF3 else 22.6 if LF2 else 21.65 if EVO2 else 15.1; J=(11.3,18.8) if LF3 else (11.3,) if LF2 else (11.7,) if EVO2 else ()
BOG=(3.9,11.3,18.8,26.2) if LF3 else (3.9,11.3,18.7) if LF2 else (4.3,10.0,17.6) if EVO2 else (3.9,11.3); CUTS=(0,*(G0+j for j in J),B+2*G0)
EV=EVO1 or EVO2; ROOF=3.14 if EV else 3.08; HW=1.25 if EV else 1.24
SEC=polysec([(HW-.05,.30),(HW-.005,.60),(HW,1.0),(HW,2.46),(HW-.03,2.66),(HW-.13,2.86),(HW-.38,ROOF-.09),(.45,ROOF-.02),(0,ROOF)])
if EV or IN: NZ=[.30,.50,.66,1.25,1.34,2.72,2.90,3.04,ROOF+.001]; NM=[.10,.01,.0,.08,.11,.48,.56,.80,1.6]
else: NZ=[.30,.46,.70,.74,1.42,1.50,2.84,2.95,3.03,ROOF+.001]; NM=[.10,.01,.0,.04,.12,.14,.42,.60,.95,1.7]
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.30),ROOF)]))[0]),*((.95,2.5,.05) if not(EV or IN) else (.95,3.3,.08)))
BT=1.43 if not EV else 1.30; BL=1.06; W1=2.56 if not EV else 2.52                                                                                     # the line under the windows, the same over the low floor, their top
mir=lambda l:[(B-b,B-a) for a,b in l][::-1]
def split(a,b,w=1.14,g=.11):
    n=max(1,round((b-a+g)/(w+g))); u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
DIPS=[] if EV else [(5.62,B-5.62)]
D1=[(1.45,2.30)] if IN or EVO2 or FAM=="dp-most-litvinov/evo1" else [(1.45,2.80)]
if EVO2: DR=[(1.62,2.48),(6.35,7.70),(13.45,14.80),(19.35,20.55)]; DL=[]
elif EVO1: DR=[*D1,(7.70,9.05),(12.55,13.40)]; DL=[]
else: DR=[*D1,(6.95,8.30)]+([(14.38,15.72),(B-8.30,B-6.95)] if LF3 else [(B-8.30,B-6.95)] if LF2 else [])+([(B-2.75,B-1.42)] if not BOTH else []); DL=[]
if BOTH: DL=mir(DR)
if BACK: DL=list(DR)
def panes(D):
    """the windows between the doors, the joints and the steps of the floor"""
    st=[1.42]+[x for a,b in D for x in (a,b)]+[x for j in J for x in (j-.42,j+.42)]+[x for a,b in DIPS for x in (a-.02,b+.02)]+[B-1.42 if (B-1.42)>max([b for _,b in D] or [0]) else B]; st=sorted(st); out=[]
    for a,b in zip(st,st[1:]):
        c=(a+b)/2
        if any(x<=c<=y for x,y in D) or any(abs(c-j)<.42 for j in J) or b-a<.5: continue
        out+=split(a+.10,b-.10)
    return out
PR,PL=panes(DR),panes(DL)
def dip(m,hi,lo,k=.40): return np.full_like(m,hi) if not DIPS else np.minimum.reduce([np.interp(m,[a-k+.05,a+.05,b-.05,b+k-.05],[hi,lo,lo,hi]) for a,b in DIPS])
def skirt(m,hi,lo,k=.32):
    """the line over the skirt: high over the bogies, low between them"""
    return np.minimum.reduce([np.interp(m,[a+1.62,a+1.62+k,b-1.62-k,b-1.62],[hi,lo,lo,hi]) for a,b in zip(BOG,BOG[1:])]) if not EV else np.full_like(m,hi)
CP=lambda m: np.minimum.reduce([np.abs(m-b) for b in BOG])                  # the distance from the nearest bogie
def cut(m,y,z):
    mm=m-G0; q=CP(mm); return ((z<.44)&(q<1.28-.5*np.clip((z-.30)/.14,0,1)))
LN=dict(white=(214,217,219),black=(22,24,27))
# ---------------------------------------------------------------- what a livery sets
S=dict(band=(26,28,31),door=(40,43,47),leaf="glass",rim=.07,mask=(28,30,33),pod=None,apron=None,cap=None,post=None,led=(206,216,84),frame=(26,28,31),ac=(212,216,217),pan=(198,140,34),boxes=(104,108,112),mouth=False,lamps=None,bellow=None,hole=len(CUTS)==2 and not (EV or IN) and OP in("dpo","dpmo","dpmb"))
def body(livery,turned):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); o=dict(S); b=dip(mm,BT,BL); o.update(livery(p,mm,b) or {}); ne=np.minimum(mm,B-mm); lit=ne>1.30
        lo=b+.06; top=W1+.06
        for s,D,P in ((R,DR,PR),(Lf,DL,PL)):
            p.put(s&(z>b)&(z<top)&(ne>1.02),o["band"],.3)
            for a,c in P:
                f=.45 if not EV else 0; p.glass(s&rr(mm,z,a,c,BL,W1,.05)&(z>lo+.02),True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.20)<.016)&(z>lo),(44,48,52))
            for i,(a,c) in enumerate(D):
                n=1 if c-a<1.0 else 2; zt=2.46; zb=.36
                if o["leaf"]=="fold": leafdoor(p,s,mm,a,c,zb,zt,o["door"],2*n,glass=(.30,zt-.14),joint=(30,32,35),pad=.075)
                else:
                    q=s&(mm>a)&(mm<c)&(z>zb)&(z<zt); p.put(s&(mm>a-.05)&(mm<c+.05)&(z>zb-.02)&(z<zt+.06),(24,26,29)); p.put(q,o["door"],.35); w=(c-a)/n
                    for j in range(n): p.win(s,mm,a+j*w+o["rim"],a+(j+1)*w-o["rim"],zb+.16,zt-.10,.05,frame=0,lit=True)
                    n==2 and p.put(q&(np.abs(mm-(a+c)/2)<.022),(22,24,26))
        for e in ((1,-1)): face(p,mm,o,e,turned,1 if e>0 or not BOTH else 1)
        for j in J: p.put((np.abs(mm-j)<.36)&p.flank&(z>.34),o["bellow"] or p.c) if o["bellow"] is not None else None
        rb=z>2.74; p.c[rb&(np.abs(np.mod(mm,1.50)-.75)<.014)]*=.88; p.weather(2.72,dirt=.7,light=.10,soot=[(CUTS[-1]-G0-3.2,0,1.3,.7,.5)] if not J else [],ends=(1.3,CUTS[-1]-1.3))
    return paint
def face(p,mm,o,e,turned,cab):
    """a face: e = 1 at the front, -1 at the rear, which has the same shape"""
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.35)&(d<1.2); s=(d<1.24)|(p.nx*e>.2)&(d<1.5); u=np.where(ay>1.10,1.10+d*.9,ay); G=(58,68,76); evo=EV or IN
    zb,zt,hw=(1.47,2.80,.72) if not evo else (1.30,2.70,.80); real=e>0 or BOTH
    if not evo:
        q=s&(ay>.80)&(d<1.20)&(z>BT+.02)&(z<W1+.06); p.put(q,o["band"],.3); i=s&(ay>.84)&(d<1.10)&(z>BT+.08)&(z<W1-.02); p.glass(i,False,G); w=g&rr(yy,z,-hw-.05,hw+.05,zb-.05,zt+.05,.20); p.put(w,RUBB,.3); i=g&rr(yy,z,-hw,hw,zb,zt,.16); p.glass(i,False,G)
        k=g&rr(yy,z,-.72,.72,.98,1.60,.16)&(z<BT-.02); p.put(k,o["mask"],.3); p.put(g&(np.abs(z-.72)<.012),(40,42,46))
        p.put(g&(ay>.20)&(ay<.42)&(np.abs(z-.52)<.030),(28,30,32))
    else:
        q=s&(d<1.40)&(z>BT-.02+.10*IN)&(z<W1+.06); p.put(q&(ay>.80),o["band"],.3); i=s&(ay>.90)&(d<1.30)&(z>BT+.06+.1*IN)&(z<W1-.02); p.glass(i,False,G); w=g&rr(yy,z,-hw-.07,hw+.07,zb-.10,zt+.05,.14); p.put(w,(24,26,29),.3); i=g&rr(yy,z,-hw,hw,zb,zt,.12); p.glass(i,False,G)
        t=.72 if not IN else .84
        o["pod"] is not None and p.put(g&(ay<1.06)&(z>.70)&(z<zb-.06)|(s&(d<.62)&(z>.70)&(z<zb-.06)),o["pod"]); k=g&(ay<t+.10*np.clip((z-.74)/.5,0,1)-.10*np.clip((.90-z)/.14,0,1)**2)&(z>.76)&(z<zb-.02); p.put(k,o["mask"],.3)
        o["apron"] is not None and p.put((g|s&(d<.9))&(z<.70),o["apron"]); o["mouth"] and p.put(g&rr(yy,z,-.84,.84,.36,.66,.12),(24,25,27),.8)
    p.put(i&(z>zt-.34),(46,54,60),.3); p.put(i&(z<zb+.42)&(ay<.60),(110,120,124) if real and e>0 else (64,72,78),.3)
    o["hole"] and p.put(g&rr(yy,z,-.64,.64,.38,.60,.06),(26,27,29),.8)                                 # the opening for the coupler
    real and led(p,i,yy,z,-.58,.58,zt-.31,zt-.02,bg=(26,29,31),col=o["led"]); real and [p.put(i&(np.abs(yy-.10-(z-zb)*.62)<.020)&(z<zb+.80),(14,14,16))]
    ly,lz=o["lamps"] or ((.57,1.13) if not evo else (.90,.98) if not IN else (.74,.94)); lk=g&(d<1.0)
    a=e if not turned else -e                                              # the way the lamps shine: a car that runs backwards has its red ones at the cab
    for dz,c in ((0,(236,236,226)),(.155,(190,70,40) if not evo else (226,226,216))): p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.085),(60,63,66)); p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.066),c if e*1>0 or dz==0 else (120,30,30),.2)
    if BACK and e<0: return
    light(p,a,lk,np.hypot(ay-ly,z-lz),.085); tcorner(p,a,e,d+G0,lz,.66,1.18)
# ---------------------------------------------------------------- the liveries: b = the line under the windows at each point
def dpmo(p,mm,b):
    RD,NV,WT,GY=(200,28,38),(36,42,122),(216,218,220),(156,163,170); z=p.z; ne=np.minimum(mm,B-mm); p.put(z>0,WT)
    if EV:
        l=.70; cu=np.clip((1.75-ne)/.55,0,1); p.put(z>2.90,GY); p.put((z>2.70)&(z<=2.90),RD); q=(ne<1.25)&(z>2.50); p.put(q,GY); p.put(p.flank&(ne<1.40)&(ne>1.12)&(z>2.46)&(z<2.80),RD); p.put((z<l)&(z>l-.11),RD); p.put(z<=l-.11,NV)
        w=(ne<1.55)&(z<.76)&((1.55-ne)*.9+.34>z-.02*0); p.put(w&(ne<1.50),WT); p.put(p.flank&(ne<1.62)&(z<.76)&(np.abs((1.62-ne)*.95+.30-z)<.07),RD); p.word(p.flank,np.where(p.y>0,mm,B-mm),9.6,10.7,1.00,1.13,RD,size=.07)
        return dict(door=(222,224,226),mask=(150,157,164),pod=RD,cap=GY,mouth=True,lamps=(.92,.98),led=(70,230,130),ac=None)
    p.put(z>2.64,GY); p.put((z>2.60)&(z<=2.65),RD); p.put((z>b-.10)&(z<=b+.01),RD); l=skirt(mm,.80,.52); p.put((z<l)&(z>l-.12),RD); p.put(z<=l-.12,NV); p.put((ne<1.3)&(z<.72),NV); p.put((ne<1.3)&(z>.66)&(z<.78),RD)
    p.put((ne<1.24)&(z>BT+.01)&(z<2.60)&(p.ay>.66),(26,28,31)); p.word(p.nx>.5,p.y,-.34,.34,.82,.93,RD,size=.06); return dict(door=(224,226,228),mask=RD,led=(150,170,70),ac=None,frame=RD)
def most(p,mm,b):
    YE,RD=(232,198,26),(196,28,32); z=p.z; ne=np.minimum(mm,B-mm); p.put(z>0,YE)
    if EVO1: p.put(z>1.25,RD); p.put(z<.80,RD); return dict(door=YE,mask=(26,28,31),pod=YE,apron=RD,cap=RD,led=(236,150,60),lamps=(.72,.96),ac=None)
    if EVO2:
        p.put(z>2.74,RD); p.put(z<.74,RD); f=(ne<1.3)&(z>2.52); p.put(f,RD); p.put((p.nx>.25)&(p.ay<.98)&(z>2.5)&(mm<2.0),(28,30,34),.3); return dict(door=YE,mask=(26,28,31),pod=YE,apron=RD,led=(90,230,150),pan=(64,68,72),ac=None)
    GY=(84,88,93); p.put(z>2.62,GY); p.put((z>b-.24)&(z<2.76),RD); l=skirt(mm,.78,.36); p.put(z<l,RD); e=ne<1.24; p.put(e&(z>.40),YE); p.put(e&(z<.74),RD); p.put((ne<1.9-.6*np.clip((z-2.8)/.25,0,1))&(z>2.62),YE); p.put((p.flank)&(ne>.95)&(ne<1.32)&(z>1.05)&(z<2.64),RD)
    return dict(door=RD,mask=(28,30,33),led=(240,190,40))
def unifik(p,mm,b):
    DG,RD,WT=(66,74,76),(192,30,34),(214,216,217); z=p.z; ne=np.minimum(mm,B-mm); p.put(z>0,RD); p.put(z>2.62,(178,184,187)); p.put((z>b)&(z<2.64),DG); p.put((z>b-.10)&(z<=b),WT); l=skirt(mm,.64,.46); p.put(z<l,WT); p.put((ne<1.0)&(z>1.02)&(z<BT),WT); p.put((ne<1.3)&(z<.56),WT); return dict(band=DG,leaf="fold",door=(72,79,82),mask=(206,209,210),led=AMB)
def drak(p,mm,b):
    WT,RD=(218,220,221),(196,28,36); z=p.z; p.put(z>0,WT); ne=np.minimum(mm,B-mm); p.put((z>2.74)&(z<2.95)&(ne>1.3),RD); p.put(z>2.95,(170,174,177)); p.put((ne<1.5)&(z>2.72),WT); p.put((ne<1.45)&(z>2.50)&(p.ay>.95),RD); p.put(z<.74,RD)
    j=J[0]; q=p.flank&(mm<j); p.put(q&(mm>j-.95)&(z<2.95),RD); p.put(q&(mm>j-2.9+1.9*np.clip((z-.74)/.56,0,1))&(z<1.30),RD); p.put(p.flank&(mm>j)&(mm<j+.80+.5*np.clip((.62-z)/.3,0,1))&(z<2.95),RD); p.put(p.flank&(mm>j+1.3)&(mm<j+2.9-1.2*np.clip((z-.34)/.4,0,1))&(z<.74),WT)
    return dict(door=(206,210,212),mask=(208,211,213),pod=RD,apron=RD,led=(90,230,130),ac=None)
def pmdp(p,mm,b):
    YE,GY,WT=(226,174,18),(94,104,111),(222,224,222); z=p.z; ne=np.minimum(mm,B-mm); p.put(z>0,YE)
    if EVO2:
        p.put(z>2.90,WT); p.put((z>2.52)&(z<2.72)&(ne>1.3),GY); p.put((z<1.06)&(z>.84),WT); f=ne<1.45; p.put(f&(z>2.50)&(z>2.50+.35*(ne-1.1)),WT); p.put((p.nx>.3)&(p.ay<.78)&(z>2.72)&(z<2.92),YE); return dict(door=YE,mask=(26,28,31),pod=WT,apron=YE,led=(170,210,70),ac=None,bellow=None)
    if IN: p.put((z>BL-.14)&(z<b+.02)&(ne>.9),GY); p.put((z<.86)&(z>.66)&(ne>.55),WT); return dict(door=YE,mask=(26,28,31),pod=YE,apron=YE,led=(170,210,70),ac=None,leaf="glass",rim=.10)
    p.put((z>b-.14)&(z<=b),GY); l=skirt(mm,.66,.40); p.put((z>l)&(z<l+.16)&(ne>1.1),WT); p.put((ne<=1.1)&(z>.74)&(z<.90),WT); return dict(door=(98,106,112),mask=(28,30,33),led=(170,210,70))
def dpob(p,mm,b):                                                          # Ostrava before: blue and white with ochre half discs at the doors
    BU,WT,OC=(40,104,190),(214,217,219),(222,150,34); z=p.z; ne=np.minimum(mm,B-mm); p.put(z>0,WT); p.put(z>2.60,BU); D=DR if True else []
    for s,DD in ((p.side(-1),DR),)+(((p.side(1),DL),) if DL else ()):
        for i,(a,c) in enumerate(DD[1:-1] if len(DD)>2 else DD): x=(a+c)/2; r=np.hypot((mm-x)/1.0,(z-1.44)/1.0); p.put(s&(z<1.50)&(r<1.32)&(z>.3),OC); p.put(s&(z<1.50)&(r>1.32)&(r<1.56),WT); p.put(s&(z<1.10)&(r>=1.50)&(r<2.1),(108,148,206))
    if not DL:                                                             # the side without doors: a wave behind the cab, a blue bowl under the low windows, a hill with an ochre arc at the rear
        s=p.side(1); LB=(108,148,206); w=lambda a,c,t: s&(z<1.50)&(z<.34+t*np.clip(np.sin(np.pi*np.clip((mm-a)/(c-a),0,1)),0,1)**.8)
        p.put(w(1.0,4.6,.72),WT); p.put(w(1.2,4.3,.56),BU); lo=[x for a,c in DIPS for x in ([(a+c)/2] if c-a<6 else [a+2.0,c-2.0]+([(a+c)/2] if c-a>14 else []))]
        for x in lo: p.put(s&(z<1.50)&(((mm-x)/1.85)**2+((z-1.16)/.72)**2<1),BU)
        h=s&(mm>B-5.2)&(z<.34+.86*np.clip((mm-B+5.2)/3.4,0,1)**1.3*(1-.35*np.clip((mm-B+1.6)/1.6,0,1))); p.put(h,BU); g=.28+.70*np.clip((mm-B+4.3)/2.9,0,1)**1.2*(1-.40*np.clip((mm-B+1.4)/1.4,0,1)); p.put(s&(mm>B-4.0)&(np.abs(z-g)<.060),OC)
    len(CUTS)==2 and p.put((z>2.60)&(mm>5.9+1.2*(z-2.6))&(mm<11.0-1.2*(z-2.6)),WT)                                                                                     # the roof is white in the middle
    p.put(z<skirt(mm,.52,.40)*(p.side(-1)|(ne<1.2)),BU); p.put((ne<1.24)&(z>.4),WT); p.put((ne<1.24)&(z>BT-.02),BU); p.put((ne<1.24)&(z<.74),BU); p.put(p.flank&(ne<1.24)&(ne>.55+1.6*np.clip((z-.74)/1.0,0,1)**1.5*0+.0)&(z<.74+.72*np.clip((ne-.55)/.5,0,1)**2)&(z<1.44),BU); return dict(door=OC,mask=BU)
def dpot(p,mm,b):                                                          # Ostrava now: turquoise with a white line under the windows
    TQ,TR,WT=(0,166,206),(56,182,216),(222,228,230); z=p.z; p.put(z>0,TQ); p.put(z>2.66,TR); p.put((z>b-.075)&(z<=b)&(np.minimum(mm,B-mm)>.9),WT); p.put((np.minimum(mm,B-mm)<=.9)&(z>BT-.075)&(z<BT),WT)
    p.word(p.flank,np.where(p.y>0,mm,B-mm),4.7,5.3,1.14,1.28,(22,60,90),size=.06); ostrava(p,mm,sum(DR[1])/2,2.64,3.03,q=p.y<-.30); return dict(door=(44,48,52),mask=(26,28,31))
def silver(p,mm,b):                                                        # the LF2 plus as delivered: champagne silver, a copper band under the windows, grey skirt
    SI,CU,GY=(166,165,166),(132,94,68),(146,148,150); z=p.z; p.put(z>0,SI); p.put(z>2.72,(158,157,158)); p.put((z>2.60)&(z<=2.72),CU); ne=np.minimum(mm,B-mm); p.put((z>b-.20)&(z<=b)&(ne>1.0),CU); p.put(z<skirt(mm,.74,.52),GY); return dict(door=(128,98,76),mask=(150,149,150))
LIV_={"dpmobilomodrocervena":dpmo,"mostzlutocervena":most,"dpmbsedobilocervena":unifik,"dpmbbilocervena":drak,"pmdpzlutosedobila":pmdp,"dpomodrozluta":dpob,"dpotyrkysova":dpot,"stribrna":silver}
# ---------------------------------------------------------------- roof and ends
def acpod(at,c): x0,x1=at(G0+2.35),at(G0+1.05); trap(x0,x1,.62,ROOF-.06,ROOF+.24,c,.16,.18); [box(x0+.35+.17*i,x0+.45+.17*i,s*.50-.10,s*.50+.10,ROOF+.05,ROOF+.16,(30,32,34),.8) for i in range(4) for s in (-1,1)]
def roof(o,pan=True):
    def f(k,at,on):
        q=ROOF-.05; bx=o["boxes"]; M=(3.15 if not EV else 3.6)
        if pan and k==0: pantograph(at(G0+M),1,ROOF-.02,TWIRE,col=o["pan"],w=.72,reach=1.35)
        k==0 and o["ac"] and acpod(at,o["ac"])
        L=[(5.4,6.4),(6.55,7.7),(7.85,8.9)] if not EV else [(5.6,7.0),(7.15,8.6),(8.75,10.1)]
        if J: L+=[(J[0]+2.0,J[0]+3.1),(J[0]+3.25,J[0]+4.4)]+([(J[1]+1.9,J[1]+3.0),(J[1]+3.2,J[1]+4.3)] if len(J)>1 else [(J[0]+4.6,J[0]+5.8)])
        elif EV: L+=[(10.25,11.6)]
        for i,(a,b) in enumerate(L):
            if on(G0+(a+b)/2): h=(.24,.30,.22)[i%3]; trap(at(G0+b),at(G0+a),.62 if i%2 else .70,q,q+h,bx,.05,.05); [box(at(G0+b)+.12+.13*j,at(G0+b)+.17+.13*j,-.60,.60,q+h-.02,q+h+.012,tuple(int(v*.72) for v in bx),.8) for j in range(3)]
        k==0 and rod((at(G0+1.0),-1.0,2.90),(at(G0+2.9),-.72,ROOF),.03,(60,62,64))
    return f
def below(k,at,on):
    if not J and not EV: coupler(at(G0),1,.52,.9); 
    elif EV and not EVO2: coupler(at(G0+.2),1,.52,.6)
    if not J: coupler(at(CUTS[-1]-G0),-1,.52,.9)
    for e,m in ((1,G0+.62),(-1,CUTS[-1]-G0-.62)):
        if (e>0 and k==0) or (e<0 and k==len(CUTS)-2 and (BOTH or BACK)):
            for s in (-1,1): box(at(m)-.06,at(m)+.06,s*(HW+.16)-.11,s*(HW+.16)+.11,1.95,2.36,(24,25,27),.5,.03); rod((at(m),s*(HW-.10),2.66),(at(m),s*(HW+.16),2.36),.022,(30,31,33))
def spec(turned=False):
    lv=LIV_[LIV]; o=dict(S); probe={}
    class P_:                                                              # asks the livery for its settings without a body
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(lv(P_(),np.full(1,5.),np.full(1,1.)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,paint=body(lv,turned),bogies=[(G0+b,1.85,.66) for b in BOG],roof=roof(o,not(turned and False)),below=below,cut=cut,bellow=(1.06,.36,2.94),bellowcol=(112,116,119) if OP=="pmdp" or EVO2 else (40,42,45))
if __name__=="__main__":
    R_=rows(spec())
    if BACK: (mk,L,_),=rows(spec(True)); R_.append((mk,L,True))
    go(R_)

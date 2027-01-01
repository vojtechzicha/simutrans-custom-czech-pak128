# RegioNova: ČD 814.0 + 914, the Trio 814.2 + 014 + 814.2, GW Train Regio 814.5 + 914.5. Rebuilt M 152.0 bodies with new cabs.
# A car has x=0 at the joint and its cab at +x, 14.22 m with the buffers; the 014 has a joint at both ends, 13.97 m.
# Measured on "CZ Class 814 041 - 0 a 914 041 - 9 obr.01" (both cars square on, the cabs as a mirror pair, 1 px) and on
# "814 020 CZ-CD Odb Moravice", scaled to the 28.44 m of the unit; face from "Motorová jednotka 814 006-3" (Wikimedia Commons).
# The 914 has one more low window on its left side than on its right.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=14.22; N1=13.72; LM=13.97
NZ=[.20,.50,.95,1.40,1.70,2.05,2.50,3.05,3.25,3.38,3.43,3.45]; NB=[.20,.05,0,.01,.04,.12,.30,.56,.72,.95,1.20,1.55]
SEC=section([(.20,1.38),(.50,1.47),(.95,1.53),(1.9,1.53),(2.5,1.515),(3.00,1.47)],3.45,2.25)
def front(z): return N1-float(np.interp(z,NZ,NB)),.42,2.7,.14
def joint(z): return .10,.03,8,0
def taper(x): return 1-.05*np.clip((x-12.1)/1.5,0,1)**1.5
W814=[(10.75-1.44*k-1.21,10.75-1.44*k) for k in range(6)]; SMALL=(1.51,2.02); DI=(.48,1.21); DO=(11.15,11.88)
HIGH914={1:[(1.03,2.31),(2.65,3.85),(9.84,11.06),(11.39,11.88)],-1:[(1.03,2.31),(2.65,3.85),(9.84,11.06),(11.39,11.88)]}; LOW914={1:[(4.29,5.50),(8.24,9.43)],-1:[(4.29,5.50)]}; D914=(6.11,7.60)
HIGH014={1:[(1.0,2.25),(2.6,3.8),(9.9,11.1),(11.5,12.75)],-1:[(1.2,2.45),(2.85,4.05),(10.15,11.35),(11.7,12.95)]}; LOW014={1:[(4.3,5.5)],-1:[(8.45,9.65)]}; D014={1:(6.1,7.55),-1:(6.4,7.85)}
def sill(x,kind):
    if kind=="814": b=np.interp(x,[0,.44,.45,1.24,1.25,4.6,5.0,9.25,9.6,11.11,11.12,11.9,12.05,13.0,14],[.9,.9,.66,.66,.9,.9,.45,.45,.9,.9,.66,.66,.93,.24,.2])
    elif kind=="914": b=np.interp(x,[0,3.95,4.1,9.95,10.1,12.05,13.0,14],[.9,.9,.42,.42,.9,.93,.24,.2])
    else: b=np.interp(x,[0,3.95,4.1,9.85,10.0,14],[.9,.9,.42,.42,.9,.9])
    return b

Y1=(216,140,14); Y2=(226,184,52); GRN=(18,96,54); SILVER=(158,164,170); STAR=(226,182,36); SAND=(196,162,116); CURT=(74,24,26); VG=(62,156,48); GWG=(20,98,58); GWL=(84,172,66); GWO=(216,82,22)
V=dict(roof=(126,118,110),hood=None,panel=SILVER,cab=None,door=None,low=None,lip=YEL,frame=(146,152,156),logo=(40,60,110),light=.08,bellows=(44,46,50),number=(40,40,44),soot=.55)

def joined(p,k):
    """0 at the cab end .. L at the joint, for a design that runs alike on the cars of a unit"""
    return p.x
def logo(p,x,col,w=1.7,z0=1.28):
    for s in (1,-1): q=p.side(s); u=p.seen; c=-s*x; p.put(q&rr(u,p.z,c-w/2,c-w/2+.40,z0,z0+.30,.07),col); p.word(q,u,c-w/2+.5,c+w/2,z0+.02,z0+.24,col)
def regio(p,x,c1,c2,z0=1.30):
    for s in (1,-1): q=p.side(s); c=-s*x; p.word(q,p.seen,c-1.2,c,z0,z0+.32,c1,size=.11); p.word(q,p.seen,c,c+1.2,z0,z0+.32,c2,size=.11)

def konting(p,K):                                                   # 814 020, 914 117, 814 212: two yellows and a green hill on the motor car, a green bowl on the others
    x,z=p.x,p.z; p.put(z<5,Y2); inner=2.35-.35*((z-2.0)/1.0)**2; outer=11.05+.30*((z-1.9)/1.0)**2
    if K=="814": h=.86+1.06*np.cos(np.clip((x-7.3)/4.5,-1,1)*np.pi/2)**.8; g=(z<h)&(x>2.9)&(x<11.8)
    else: m=6.9; h=1.12+1.0*(np.abs(x-m)/4.6)**2.1; g=(z<np.minimum(h,2.1))&(x>2.3)&(x<(11.5 if K=="914" else 11.6))
    p.put(g&p.flank,GRN)
    p.put(x<inner,Y1)
    if K!="014": p.put((x>outer)|(~p.flank),Y1)
    else: p.put(x>LM-inner,Y1)
    logo(p,9.6 if K!="814" else 9.2,(222,228,222),1.0,1.16)
    if K!="814": regio(p,4.9 if K=="914" else 9.4,(60,62,66),(214,120,24),1.72)
    return dict(hood=(150,146,140),low=Y1,cab=Y1)
def wrap(p,K,f):
    """the wraps of 2012: yellow ends, a picture between the doors"""
    o=konting(p,K); m=p.flank&(p.x>(1.30 if K=="814" else .35))&(p.x<(11.05 if K=="814" else 11.95))&(p.z<3.0); f(p,m); return o
def loutky(p,K):                                                    # 814 166, the puppet museum of Chrudim: a dark stage with a red curtain
    def f(p,m):
        x,z=p.x,p.z; p.put(m,(40,24,24)); p.put(m&(np.sin(x*9)>.1)&((z>2.60+.14*np.sin(x*1.7))|(np.abs(np.mod(x,3.9)-1.9)>1.45)),(134,24,30)); p.put(m&(z<.98),(206,110,24))
        for k,c in enumerate(((40,110,60),(206,170,60),(60,90,160),(196,60,40),(210,190,170))): X=2.3+k*2.05; q=m&(np.abs(x-X)<np.interp(z,[.95,1.5,1.75],[.34,.20,.16]))&(z<1.72)&(z>1.0); p.put(q,c); p.put(m&(np.hypot(x-X,z-1.84)<.14),(214,176,140))
    return {**wrap(p,K,f),"door":(214,130,26)}
def hereret(p,K):                                                   # 914 177 Moravská Třebová: sand, a pyramid, the mummy of princess Hereret, orange foot and doors
    def f(p,m):
        x,z=p.x,p.z; p.put(m,SAND); p.put(m&(noise(x,z*3,.5,61)>.58),(206,176,132)); p.put(m&(z<1.02),(210,104,24)); p.put(m&(z<2.35-np.abs(x-9.0)*1.05)&(z>1.02),(126,84,56)); p.put(m&(z<2.35-np.abs(x-9.0)*1.05)&(z>1.02)&(np.mod(z,.22)<.06),(98,64,44))
        q=m&(np.hypot((x-10.5)/.42,(z-1.75)/.75)<1); p.put(q,(150,140,132)); p.put(q&(np.sin(z*26)>.2),(92,84,84)); q=m&(np.abs(x-3.4)<.3)&(z>1.1)&(z<2.0); p.put(q,(116,92,84)); p.word(m,p.seen if 0 else x,5.0,8.0,2.72,2.90,(70,50,36),size=.10)
    return {**wrap(p,K,f),"door":(220,112,26)}
def navy_foot(p,K): p.put(p.z<1.06,NAVY)
def najbrt2(p,K):                                                   # 814 212 Bojanovice, 814 068: white round the cab, sky from the door on
    x,z=p.x,p.z; p.put(z<5,SKY); p.put(z<1.83,NAVY); p.put(z<1.73,WHITE); p.put(p.flank&(z>2.95),WHITE)
    if K!="014": p.put((x>11.95)|(~p.flank),WHITE)
    navy_foot(p,K); logo(p,8.8 if K=="814" else 9.0,NAVY); regio(p,4.0 if K=="814" else 3.2,(36,112,186),NAVY); return dict(roof=NAVY,hood=NAVY,panel=SKY,low=NAVY,door=TBLUE,logo=WHITE,light=0,soot=.2)
def rop(p,K):                                                       # 814 190 Ostravice, 814 191: Najbrt 2 with a navy cab, yellow and sky sweeps, stars
    o=najbrt2(p,K); x,z=p.x,p.z; B=(24,42,112)
    if K!="014":
        e=10.9+.55*np.clip((2.0-z)/1.2,-1,1); c=(x>e)|(~p.flank); p.put(c,B); p.put(p.flank&(np.abs(x-e+.22)<.16),STAR); p.put(p.flank&(np.abs(x-e+.56)<.14),PANEL)
        q=p.flank&(x>12.9); p.put(q&(np.abs(x-(13.0+.45*(1.9-z)))<.10)&(z<1.9),PANEL)
        for X,Y,r in ((12.05,1.62,.15),(12.45,1.36,.17),(12.8,1.66,.13),(13.15,1.48,.12),(11.5,1.52,.13)): a=np.arctan2(z-Y,x-X); D=np.hypot(x-X,z-Y); p.put(p.flank&(D<r*(.66+.34*np.cos(a*5-np.pi/2))),STAR)
    p.put(p.flank&(z>1.50)&(z<1.64)&(x>2.4)&(x<10.2)&(noise(p.seen,z,.12,41)>.5),STAR); return {**o,"number":(230,234,238)}
def pardubicky(p,K):                                                # 914 041: white, a red line under the roof that frames the screen, yellow doors, navy foot
    x,z=p.x,p.z; p.put(z<5,WHITE); p.put(p.flank&(z>2.91)&(z<3.05),RED)
    if K!="014": f=(~p.flank)|(x>13.05); p.put(f&(z>1.38),RED)
    navy_foot(p,K); logo(p,10.6,NAVY,1.6); q=3.3
    for s in (1,-1): m=p.side(s); c=-s*q; p.put(m&(np.hypot(p.seen-c+1.05,z-1.44)<.17),(206,60,40)); p.word(m,p.seen,c-.8,c+1.1,1.32,1.58,(40,44,56),size=.10)
    return dict(roof=NAVY,hood=NAVY,panel=(196,200,204),low=NAVY,door=PK_DOOR,logo=NAVY,light=0,soot=.2)
def vysocina(p,K):                                                  # 814 041: the same with light green
    x,z=p.x,p.z; p.put(z<5,WHITE); p.put(p.flank&(z>2.91)&(z<3.05),VG)
    if K!="014": f=(~p.flank)|(x>13.05); p.put(f&(z>1.32),VG)
    navy_foot(p,K); regio(p,8.6 if K=="814" else 9.3,(36,112,186),NAVY)
    for s in (1,-1): m=p.side(s); c=-s*(3.9 if K=="814" else 3.2); p.put(m&rr(p.seen,z,c-.75,c+.75,1.28,1.66,.03),(30,70,150)); p.put(m&rr(p.seen,z,c-.75,c-.38,1.28,1.66,.03),VG)
    return dict(roof=NAVY,hood=NAVY,panel=(204,208,212),low=NAVY,door=VG,logo=NAVY,light=0,soot=.2)
def plzensky(p,K):                                                  # Poběžovice 2024: blue, white line under the roof, white round the screen, yellow doors, sweeps
    x,z=p.x,p.z; p.put(z<5,PL_BLUE); p.put(p.flank&(z>2.90)&(z<3.06),PL_WHITE)
    if K!="014": p.put((~p.flank)&(z>1.95),PL_WHITE); p.put(p.flank&(x>13.15-.35*(z-2))&(z>1.95),PL_WHITE); p.put((~p.flank)&(z<=1.95),PL_BLUE)
    p.put(p.flank&(z<1.0)&(x<12.1),SKIRT); q=p.flank&(z>1.0)&(z<2.0)
    for X in (9.9,3.2):
        for o,col in ((0,(52,150,84)),(.20,(236,184,40)),(-.20,(222,226,230))): p.put(q&band(x,z+o*.8,[X-1.4,X-.3,X+1.3],[1.10,1.25,2.0],.14),col)
    for s in (1,-1): p.word(p.side(s),p.seen,-s*6.6-1.1,-s*6.6+1.1,1.22,1.44,WHITE)
    return dict(roof=(22,62,138),hood=PL_WHITE,panel=(20,54,124),low=PL_BLUE,door=PL_DOOR,logo=WHITE,frame=(206,210,212),light=0,number=(226,230,234),soot=.25)
def pid(p,K):                                                       # 814 139, bmhd.cz 7 July 2025: grey, a red block beside each door, dark doors, red right part of the face
    x,z=p.x,p.z; p.put(z<5,PID_GREY); B=((8.0,11.1),(1.3,3.9)) if K=="814" else (((7.9,10.6),(3.2,5.9)) if K=="914" else ((7.9,10.6),(3.0,5.8)))
    for a,b in B: p.put(p.flank&(x>a)&(x<b)&(z<3.22),RED)
    p.put(p.flank&(z>1.92)&(z<2.86)&(x<11.95)&(x>.2),PIDBLACK); p.put(p.flank&(z>1.55)&(z<1.95)&(x>4.1)&(x<9.6),PIDBLACK) if K!="814" and 0 else None
    if K!="014": f=~p.flank; p.put(f&(p.y*1>.10)&(z<1.99),RED)
    for s in (1,-1): p.word(p.side(s),p.seen,-s*6.0-.5,-s*6.0+.5,1.20,1.62,RED,size=.13)
    return dict(roof=PID_ROOF,hood=PID_GREY,panel=PID_GREY,low=(84,88,92),door=PIDBLACK,logo=(226,228,230),light=.2,soot=.35)
def gwtr(p,K):                                                      # 814 501: orange, green cab and corners with a lime edge, grey panel
    x,z=p.x,p.z; p.put(z<5,GWO); e=10.9+.9*np.clip((2.3-z)/1.0,-.6,1); p.put((x>e-.25)&(z>1.22),GWL); p.put(((x>e)&(z>1.38))|((~p.flank)&(z>1.30)),GWG); i=2.6-.9*np.clip((2.3-z)/1.0,-.6,1); p.put((x<i+.25)&(z>1.22)&p.flank,GWL); p.put((x<i)&(z>1.38)&p.flank,GWG)
    for s in (1,-1): c=-s*(7.4 if K=="814" else 9.6); p.word(p.side(s),p.seen,c-1.9,c+1.9,1.14,1.72,(226,230,228),size=.22,much=.36)
    return dict(roof=(150,154,152),hood=GWG,panel=(170,174,178),low=GWO,door=GWG,logo=(30,32,36),lip=GWO,light=.12)
LIVERIES=dict(zlutozelena=konting,najbrt2=najbrt2,plzenskykraj=plzensky,pardubickykraj=pardubicky,vysocina=vysocina,pidsedocervena=pid,ropmoravskoslezsko=rop,loutky=loutky,hereret=hereret,oranzovozelena=gwtr)
O=dict(V); CAR=["814",False]

def paint(p):
    K,tail=CAR; x,z,ay=p.x,p.z,p.ay; flank=p.flank; f=(~flank)&(x>12); p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,K)); roof=O["roof"]
    p.put((z>3.05)|(z>3.0)&flank,roof)
    if K!="014":
        h=O["hood"]
        if h: p.put((z>3.0)&(x>12.55),h)
        if O["cab"]: p.put((z>2.7)&(x>12.05)&(z<3.2),O["cab"])
        p.put((x>12.05)&(z<.95)&(z<1.04),O["low"]); p.put(f&(z<.98),O["low"])
    for s in (1,-1):
        q=p.side(s)
        def win(a,b,lo=2.0,hi=2.76,bar=True):
            p.win(q,x,a+.05,b-.05,lo,hi,.07,frame=.055,fcol=O["frame"])
            if bar: p.put(q&rr(x,z,a+.07,b-.07,hi-.30,hi-.25,.01),O["frame"],.4)
        def door(a,b,lo,hi,gl,leaves):
            m=q&(x>a)&(x<b)&(z>lo)&(z<hi)
            if O["door"]: p.put(m,O["door"],.4)
            p.seam(q&((np.abs(x-a)<.022)|(np.abs(x-b)<.022))&(z<hi),.4); w=(b-a)/leaves
            for k in range(leaves): c=a+w*(k+.5); p.win(q,x,c-.19,c+.19,gl[0],gl[1],.08,frame=.03)
            if leaves>1: p.seam(q&(np.abs(x-(a+b)/2)<.02)&(z<hi)&(z>lo),.3)
        if K=="814":
            for k,(a,b) in enumerate(W814): win(a,b,bar=k>0)
            win(*SMALL,bar=False); door(*DI,.67,2.92,(1.62,2.74),1); door(*DO,.67,2.92,(1.62,2.74),1)
        else:
            H,Lw,D=(HIGH914,LOW914,D914) if K=="914" else (HIGH014,LOW014,D014[s])
            for a,b in H[s]: win(a,b,bar=b-a>1)
            for a,b in Lw[s]: win(a,b,1.58,2.62)
            door(*D,.44,2.76,(1.36,2.52),2)
        if K!="014": p.win(q,x,12.22,12.80,1.97,2.84,.16,frame=.045,fcol=BLACK,lit=False); p.seam(q&(np.abs(x-12.04)<.02),.45)
        p.put(q&(z>.98)&(z<1.06)&(x<12)&(noise(x,z,.10,11)>.66),(190,196,204) if O["low"]==NAVY else (110,112,114))
        p.seam(q&(np.abs(z-.90)<.012)&(x<12)&(x>1.25),.6)
    p.seam(flank&(np.abs(z-3.02)<.02),.6)
    if K!="014":
        lo,hi=2.05,3.05; hw=np.interp(z,[lo,hi],[1.30,1.22]); rad=.14; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(lo+rad-z,z-hi+rad),0); ws=(p.nx>.22)&(x>12.6)&(z>lo)&(z<hi)&(cx*cx+cz*cz<rad*rad); yy=p.y
        p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>lo+.06)&(z<hi-.06); p.put(g,(62,74,86),.06); p.put(g&(z>2.62),(150,148,140),.25); p.put(g&(z<2.24),(70,74,80),.4); p.put(ws&(np.abs(yy-.1-(z-lo)*1.6)<.03)&(z<2.35),(16,16,18))
        b=f&(z<2.0)&(z>1.42)&(ay<np.interp(z,[1.42,1.52,2.0],[1.04,1.14,1.20])); p.put(b,O["panel"],.3); p.seam(f&(np.abs(z-2.01)<.02)&(ay<1.2),.45)
        if LIV=="pidsedocervena": p.put(b&(yy>.10),RED)
        for Y,r in ((1.84,.10),(1.58,.085)): D=np.hypot(ay-.97,z-Y); p.put(f&(D<r+.03),(36,38,42),.3); up=Y>1.7; p.put(f&(D<r),((226,52,44) if up else (200,200,196)) if tail else (246,240,214),.1)
        p.k[f&(np.hypot(ay-.97,z-1.80)<.19)]=(0,0,1); p.k[(p.nx>.1)&(p.nx<=.84)&(ay>1.12)&(np.abs(z-1.8)<.12)&(x>12.6)]=(0,0,.5)
        p.put(f&rr(yy,z,-.24,.24,1.62,1.88,.08)&(noise(p.y,z,.085,5)>.30),O["logo"]); p.put(f&(yy<-.55)&(yy>-1.15)&(z>1.24)&(z<1.36)&(noise(p.y,z,.06,6)>.42),O["number"])
        p.put(f&(np.hypot(ay,z-3.20)<.10),(206,204,196),.1); p.put((z<.34)&(x>12.9),O["lip"],.45)
        for a in (.45,.62): p.put(f&(np.abs(ay-a-.05*np.sin(z*6))<.025)&(z>.42)&(z<.92),(20,20,22))
    else: pass
    rib=(z>3.06); p.c[rib&(np.abs(np.mod(p.y+.13,.26)-.13)<.028)]*=.74; p.c[rib&(np.abs(np.mod(x,1.2)-.6)<.03)]*=.86
    p.weather(3.02,light=O["light"],soot=[(9.3,-.2,1.6,.7,O["soot"]),(4.2,.3,1.6,.6,O["soot"]*.6),(6.5,0,4.5,.5,O["soot"]*.35)],ends=(.4,12.6))
def cut(x,y,z): return z<sill(x,CAR[0])

def make(kind,tail=False):
    def f():
        CAR[:]=[kind,tail]; O.clear(); O.update(V); mid=kind=="014"; l=LM if mid else L
        if mid: hull(SEC,lambda z:(LM-.10,.03,8,0),joint,paint,cut)
        else: hull(SEC,front,joint,paint,cut,taper=taper)
        roof=O["roof"]; rc=tuple(int(min(255,c*1.12)) for c in roof)
        for x,e in ((0,-1),)+(((LM,1),) if mid else ()):              # end wall and bellows
            for w,z0,z1 in ((2.96,.92,3.02),(2.6,3.02,3.28),(1.7,3.28,3.42)): box(min(x-e*.11,x-e*.13),max(x-e*.11,x-e*.13),-w/2,w/2,z0,z1,(40,42,46),.8)
            for k in range(4): box(min(x-e*.02*k,x-e*(.02*k+.02)),max(x-e*.02*k,x-e*(.02*k+.02)),-.62,.62,.95,3.05,O["bellows"] if k%2 else (70,72,76),.9)
        for X in (3.05,11.05) if not mid else (3.0,10.97):
            axle(X)
            for s in (-1,1):
                for q in (-.34,.34): prim("cyl",(X+q,s*1.14,.66),(.20,.20,.36),(64,58,52),.7)
        box(.2,l-(.2 if mid else 1.6),-1.2,1.2,.66,.95,(24,23,22)); box(4.3,9.4,-1.25,1.25,.30,.70,(34,33,32),.8,.05)
        if kind=="814":
            for s in (-1,1): box(3.9,4.55,s*1.25-.15,s*1.25+.15,.46,.86,(84,82,78),.7,.02); box(9.65,10.2,s*1.25-.15,s*1.25+.15,.48,.86,(74,72,68),.7,.02)
        if not mid:
            buffers(L,1,z=1.03,y=.875,col=(46,46,48),reach=.56); hook(L-.10,1,1.0)
            for s in (-1,1): box(12.42,12.52,s*1.66-.11,s*1.66+.11,2.25,2.62,(26,27,30),.5,.03)
            prim("cyl",(12.0,.25,3.58),(.035,.035,.34),(40,70,130),.5)
        for X,Y in ((2.1,.35),(5.3,-.35),(8.6,.35),(10.9,-.3)): box(X-.24,X+.24,Y-.13,Y+.13,3.41,3.50,rc,.5,.02)
        if kind=="814": prim("cyl",(4.1,-.45,3.48),(.20,.20,.24),(74,68,62),.6); box(6.5,7.3,-.45,.45,3.42,3.50,rc,.5,.02)
    return f
ROWSET={"ceske-drahy/814_2":[("814",False,L,False),("014",False,LM,False),("814",True,L,True)]}.get(FAM,[("914",False,L,False),("814",True,L,True),("814",False,L,False),("914",True,L,True)])
if __name__=="__main__":
    run([(make(k,t),m,turn) for k,t,m,turn in (ROWSET if "CHECK" not in os.environ else [("014" if os.environ.get("KIND")=="014" else os.environ.get("KIND","814"),False,L,False)])],
        check=dict(side=(7,1.9,16),photos=[("front",(L+6,4.2,1.7),(L-2.3,.1,1.9),40),("roof",(L+19,13,16),(7.3,0,1.9),58)]))

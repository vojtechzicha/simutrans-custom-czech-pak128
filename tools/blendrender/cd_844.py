# ČD 844 RegioShark (PESA LINK II, 2011-13). See stage.py and sheet.py.
# A section has x=0 at the joint, the nose at +x; the rear section is the front one turned round.
# LIVERY = najbrt2, pardubickykraj or plzenskykraj.
# No scale drawing was found, so it is measured on photographs: the windows, doors and seams of five views solved together
# (1.6 px), then camera, heights and nose outline of the two side-on ones with their known lens (2.5 px). Scale from the
# 17.04 m between the pivots written on the side; the coupler then ends at 22.05 m with its cover, 43.73 / 2 = 21.87 without.
# Wikimedia Commons: Liberec, RegioShark (04), (05) / CD 844 027 Decin Hauptbahnhof / I19 891 Bf Eger, 844 019 / Tršnice
# motorová jednotka 844 RegioShark (1) / Valasske Mezirici RegioShark (844 013 3) / Pesa Link - model Trako 2015 (the roof).
# Regional liveries: railcolornews.com 8 Dec 2020 (844 030, 031); zdopravy.cz, izeleznice.cz, zeleznicni-magazin.cz spring 2026 (844 012).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from stage import *
import marks as MK
from loco import cdlogo

C=dict(najbrt2=dict(roof=NAVY,body=SKY,line=WHITE,stripe=NAVY,low=WHITE,front=WHITE,skirt=NAVY,lip=YEL,door=TBLUE,panel=PANEL,mark=(236,240,244),cover=(176,24,30)),
       pardubickykraj=dict(roof=NAVY,body=WHITE,line=RED,stripe=NAVY,low=WHITE,front=WHITE,skirt=NAVY,lip=NAVY,door=PK_DOOR,panel=(226,229,232),mark=NAVY,cover=(44,46,52)),
       plzenskykraj=dict(roof=PL_WHITE,body=PL_BLUE,line=PL_BLUE,stripe=PL_BLUE,low=PL_BLUE,front=PL_BLUE,skirt=SKIRT,lip=SKIRT,door=PL_DOOR,panel=PL_BLUE,mark=(236,240,244),cover=(176,24,30)))[LIV]
# ---- shape: outline of the nose in the middle plane, then plan and lower edge
PX=[0,16.6,17.2,17.7,18.1,18.58,18.82,19.06,19.52,19.97,20.42,20.86,21.28,21.47,21.58,21.62]; PZ=[4.02,4.03,4.06,4.11,4.13,4.09,4.01,3.90,3.68,3.44,3.13,2.74,2.28,2.07,1.90,1.74]
def ztop(x): return pchip(PX,PZ,x)
def halfw(x): return 1.41*(1-np.clip((x-19.2)/2.42,0,1)**2.6)**(1/2.2)
def zbot(x): return np.interp(x,[0,1.75,1.95,15.15,15.35,19.02,19.2,19.9,20.45,20.5,21.38,21.50,21.62],[.97,.97,.44,.44,.97,.97,.80,.46,.42,1.34,1.34,1.46,1.70])
# ---- lines on the side
def hood(x): return pchip([0,17.4,18.3,19.1,19.6,20.2,20.6,20.9,21.1,21.3,21.5,21.62],[3.08,3.08,3.04,2.92,2.73,2.46,2.16,1.93,1.80,1.66,1.57,1.55],x)          # lower edge of the navy hood
def blue_end(z): return np.interp(z,[1.77,1.85,2.07,2.4,2.78,2.95],[18.45,18.70,18.92,19.0,19.06,19.1])
def wedge(z): return np.interp(z,[1.50,1.60,1.75,2.01,2.46,2.8],[19.42,19.60,19.74,19.88,20.22,20.55])                                      # the light front below the hood starts here
def skirt_top(x): return np.interp(x,[0,19.1,19.6,20.3,20.7],[.97,.95,.86,.75,.71])
CAB=[(16.45,17.13),(14.79,16.10),(12.94,14.26),(11.09,12.42)]; LOW=[(3.41,4.71),(5.23,6.54),(7.09,8.40)]; JOINT=[(.54,1.22),(1.55,2.86)]

def weather(c,x,y,z):
    big=noise(x,z+y,1.1,1); fine=noise(x,z+y*1.3,.11,2); streak=noise(x,z*.07,.10,4); roof=np.clip((z-3.15)/.3,0,1)*(x<18.6)
    k=.90+.13*big+.07*(fine-.5); k*=1-.13*np.clip(streak-.45,0,1)*(1-roof)*(z>.3); k*=1-.30*np.clip((1.15-z)/.9,0,1)*(.5+.8*fine)
    c*=k[...,None]; dust=(roof*(.02+.10*noise(x,y,.45,7)+.07*noise(x,y*.2,.12,8)))[...,None]; c=c*(1-dust)+lin((96,104,112))*dust
    if LIV=="plzenskykraj": light_roof(c,x,z,edge=3.12,dome=17.75,hollow=16.9)
    mud=(np.clip((.85-z)/.6,0,1)*.28*(.4+fine))[...,None]; return c*(1-mud)+lin((84,74,64))*mud, roof, fine

def paint(x,y,z,car):
    n=x.shape; c=np.zeros(n+(3,)); r=np.full(n,.38); k3=np.zeros(n+(3,)); ay=np.abs(y); side=ay>.55
    def put(m,col,ro=None):
        c[m]=lin(col); k3[m]=0
        if ro is not None: r[m]=ro
    def rr(x0,x1,z0,z1,rad):
        dx=np.maximum(np.maximum(x0+rad-x,x-x1+rad),0); dz=np.maximum(np.maximum(z0+rad-z,z-z1+rad),0); return dx*dx+dz*dz<=rad*rad
    class P: pass                                                            # what the lettering of marks.py asks for
    P.put=staticmethod(put); P.z=z
    c[:]=lin(C["roof"]); zh=hood(x); low=z<zh; zs=skirt_top(x); be=blue_end(np.clip(z,1.77,2.95)); we=wedge(np.clip(z,1.5,2.8))
    put(low,C["front"]); put(low&(x<we),C["stripe"]); put(low&(x<be)&(z>1.77),C["body"]); put(low&(x<18.0)&(z<=1.62),C["low"]); put(low&(x>=18.0)&(z<np.interp(x,[18.0,18.8,19.2,19.42,19.6],[1.62,1.58,1.53,1.50,1.50])),C["low"])
    line=(z>zh-.15)&low&(x<be); put(line,C["line"])
    if LIV=="pardubickykraj": q=(z>zh-.20)&(z<zh+.06)&(x<be)&side; put(q,RED); k3[q]=(0,1,0)
    put(z<zs,C["skirt"])
    if LIV=="plzenskykraj":
        for s in (1,-1):
            m=(np.sign(y)==s)&side&low&(z>1.0)
            def band(f,x0,x1,w0,w1,col):      # a line of changing width; f gives its height
                t=np.clip((x-x0)/(x1-x0),0,1); g=(f(x+.02)-f(x-.02))/.04; put(m&(x>x0)&(x<x1)&(np.abs(z-f(x))/np.sqrt(1+g*g)<(w0+(w1-w0)*t)/2),col)
            band(lambda d: pchip([12.5,13.1,14.5,16.5,18.5],[2.35,2.66,2.84,2.78,2.45],d),12.5,18.5,.20,.11,(222,226,230))
            band(lambda d: pchip([14.0,16.3,18.0,19.6],[2.62,2.42,2.06,1.52],d),14.0,19.6,.10,.22,(44,160,112)); band(lambda d: pchip([14.0,16.3,18.0,19.75],[2.20,2.02,1.66,1.10],d),14.0,19.75,.08,.30,(236,166,30))
            band(lambda d: pchip([.3,2.0,3.9],[2.86,2.46,1.85],d),.3,3.9,.16,.08,(236,166,30)); band(lambda d: pchip([.3,1.3,2.6],[2.62,2.16,1.35],d),.3,2.6,.20,.10,(44,160,112)); band(lambda d: pchip([1.3,2.9,5.0],[1.95,1.30,1.10],d),1.3,5.0,.08,.16,(222,226,230))
            u=-x if s==1 else x; at=lambda a,b,s=s:-b if s==1 else a; MK.text(P,m,u,z,at(5.95,7.65),2.32,.19,"PLZEŇSKÝ KRAJ",WHITE,width=1.66); put(m&(x>6.2)&(x<7.4)&(np.abs(z-2.62-.07*np.sin((x-6.2)/1.2*np.pi))<.03),WHITE); a=at(14.7,16.9); cdlogo(P,m,u,z,a,1.20,.34,WHITE); MK.text(P,m,u,z,a+.70,1.26,.24,"České dráhy",WHITE,width=1.3,bold=.012)
    for s in (1,-1):
        m=(np.sign(y)==s)&side
        def win(x0,x1,z0,z1):
            put(m&rr(x0,x1,z0,z1,.17),BLACK,.35); g=m&rr(x0+.05,x1-.05,z0+.05,z1-.05,.13); put(g,GLASS,.08); k3[g]=(1,0,0)
            if x1-x0<1: b=m&rr(x0+.06,x1-.06,z1-.34,z1-.30,.01); c[b]=lin((66,72,78))
        for a,b in CAB: win(a,b,1.87,2.78)
        for a,b in JOINT: win(a,b,1.72,2.62)
        for a,b in LOW: win(a,b,1.18,2.10)
        put(m&rr(6.3,7.45,2.60,2.78,.04),BLACK,.2); u=-x if s==1 else x; at=lambda a,b,s=s:-b if s==1 else a; MK.text(P,m,u,z,at(6.4,7.35),2.635,.11,"Karlovy Vary" if LIV=="najbrt2" else "Hlinsko" if LIV!="plzenskykraj" else "Domažlice",(226,110,44),width=.9)
        put(m&(x>8.73)&(x<10.30)&(z>.47)&(z<2.84),C["door"],.4)
        for a,b in ((8.93,9.36),(9.67,10.10)):
            g=m&rr(a,b,1.24,2.62,.12); put(g,GLASS,.1); k3[g]=(1,0,0)
            if LIV=="najbrt2": put(m&rr(a+.06,b-.06,.74,1.04,.03),(190,196,214))
        put(m&(np.abs(x-9.515)<.025)&(z>.47)&(z<2.84),BLACK); put(m&(np.abs(x-9.58)<.05)&(z>1.5)&(z<1.62),(80,200,90))
        put(m&rr(9.0,9.45,3.24,3.42,.03),(22,26,34),.6)                                                     # air intake over the door
        for X in np.arange(12.2,14.2,.16): put(m&(np.abs(x-X)<.04)&(z>.54)&(z<.84),(14,18,34) if C["skirt"]==NAVY else (34,35,38),.7)
        MK.text(P,m,u,z,at(4.9,6.5),.56,.12,"CZ-ČD 95 54 5 844 001-8",(184,192,210) if C["skirt"]==NAVY else (170,172,176),width=1.5)
        # cab side glass: the top is the hood
        fr=np.interp(z,[2.01,2.46,2.8],[19.88,20.20,20.5]); bt=np.interp(x,[19.0,19.88],[2.22,2.01]); re=np.interp(z,[2.2,2.9],[19.0,19.12]); put(m&(x>re)&(x<fr-.02)&(z>bt)&(z<zh-.03),GLASS,.08)
        if LIV!="plzenskykraj":
            K_=(44,48,62) if LIV=="pardubickykraj" else NAVY; a=at(11.55,13.85) if LIV=="najbrt2" else at(15.1,17.1); f_=2.25/2.0 if LIV=="najbrt2" else 1.; B_=(50,128,200); put(m&(u>a+.02*f_)&(u<a+.34*f_)&(z>1.24)&(z<1.52-.9*np.abs(u-a-.20*f_)),B_); MK.text(P,m,u,z,a+.22*f_,1.12,.27*f_,"egio" if 0 else "Regio",B_,width=.78*f_,bold=.02); MK.text(P,m,u,z,a+1.04*f_,1.12,.32*f_,"Shark",K_,width=.96*f_,bold=.045)
            a=at(1.45,3.25); cdlogo(P,m,u,z,a,1.11,.32,NAVY); MK.text(P,m,u,z,a+.64,1.16,.22,"České dráhy",NAVY,width=1.13,bold=.01)
        MK.digit(P,m,u,z,at(19.2,19.2),2,(232,236,240),1.62,1.82)
        if car==2 and LIV=="najbrt2": q=m&(x>14.6)&(x<17.3)&(z>2.68)&(z<2.94); put(q,YEL); k3[q]=(0,1,0)
    # ---- the face: windscreen over a half round panel in the hood
    f=x>18.55; up=f&(z>2.63)&(z<3.80); hw=np.interp(z,[2.63,3.38,3.70,3.80],[.84,.79,.74,.62]); put(up&(ay<hw),BLACK,.15)
    put(up&(ay<hw-.07)&(z>2.72)&(z<3.36),(58,70,82),.06); put(up&(ay<.66)&(z>2.86)&(z<3.02),(112,124,134),.1)
    put(up&(ay<.55)&(z>3.45)&(z<3.72),(46,30,28),.2); MK.text(P,up,y,z,-.46,3.51,.15,"Plzeň" if LIV=="plzenskykraj" else "Cheb" if LIV=="najbrt2" else "Chrudim",(232,120,70),width=.92); put(f&(np.hypot(y,(z-3.94)*2)<.11),(190,190,180),.1)
    pan=f&(z<=2.63)&(z>1.99)&((ay/.85)**2+((2.63-z)/.64)**2<1); put(pan,C["panel"])
    cdlogo(P,pan,y,z,-.28,2.23,.32,C["mark"]); MK.text(P,pan,y,z,-.33,2.06,.12,{"najbrt2":"844 001-8","pardubickykraj":"844 030-7"}.get(LIV,"844 012-5"),C["mark"],width=.66); put(pan&(ay>.42)&(ay<.64)&(z>2.30)&(z<2.48)&(np.sin(y*60)>.2),(20,30,60))
    top=np.interp(ay,[.27,.6,1.1],[1.53,1.68,1.93]); lam=(x>20.84+.55*np.abs(z-1.68))&(ay>.27)&(z<top)&(z>1.45); put(lam,(30,33,38),.1)
    for yy,zz,rad,col in ((.93,1.70,.105,(250,244,214) if car==1 else (226,52,44)),(.66,1.58,.075,(210,212,208))): put((x>20.86)&(np.hypot(ay-yy,z-zz)<rad),col,.1)
    k3[(x>20.86)&(np.hypot(ay-.93,z-1.69)<.17)]=(0,0,1)
    for d in (17.61,10.5,8.55): c[(np.abs(x-d)<.018)&side]*=.45
    c[(np.abs(z-3.62)<.016)&side&(x<17.6)]*=.5                                                              # lower edge of the roof fairings
    c[(ay<.62)&(z>3.85)&(x<17.0)]*=.62                                                                      # the walkway between them
    c,roof,fine=weather(c,x,y,z); return (k3 if MASK else c),np.clip(r+.25*roof+.1*fine,.03,1)

def body(car):
    x=np.r_[np.arange(.245,20.4,.028),np.arange(20.4,21.5,.014),21.62-.12*np.linspace(1,0,26)**2]; zt=ztop(x); zb=zbot(x); w=halfw(x)
    hc=np.minimum(.97,(zt-zb)*.8)*np.ones_like(x); nose=np.clip((x-18)/2,0,1); zs=zt-hc; p=2/(2.3-.1*nose); ns,nc=90,70; t=np.linspace(0,1,ns)[None]; th=np.linspace(0,np.pi/2,nc)[None]
    zA=zb[:,None]+(zs-zb)[:,None]*t; yA=w[:,None]*(1-.02*np.clip((.9-zA)/.6,0,1)**2); yB=yA[:,-1:]*np.cos(th)**p[:,None]; zB=zs[:,None]+hc[:,None]*np.sin(th)**p[:,None]
    zB=zB-.10*(np.clip((.64-yB)/.05,0,1)*np.clip((17.0-x)/.15,0,1)[:,None])
    yh=np.c_[yA,yB[:,1:]]; zh=np.c_[zA,zB[:,1:]]; Y=np.c_[-yh,yh[:,-2::-1]]; Z=np.c_[zh,zh[:,-2::-1]]; X=np.repeat(x[:,None],Y.shape[1],1)
    K,R=paint(X,Y,Z,car); skin("body",X,Y,Z,K,R)
    # below the nose: cheeks, coupler opening and skirt, wrapped round the front
    z=np.r_[np.linspace(.36,.69,24),np.linspace(.70,1.40,70),np.linspace(1.41,1.66,12)]; xf=np.interp(z,[.36,.50,.69,.72,.80,1.30,1.38,1.47,1.66],[20.98,21.12,21.22,21.42,21.53,21.53,21.48,21.46,21.45]); W=np.interp(z,[.36,.69,.72,.80,1.30,1.47,1.66],[1.22,1.27,1.32,1.34,1.34,1.26,1.16])
    a=np.linspace(-np.pi/2,np.pi/2,260); q=2/3.0; Y=W[:,None]*np.sign(np.sin(a))*np.abs(np.sin(a))**q; X=20.42+(xf-20.42)[:,None]*np.cos(a)**q; Z=np.repeat(z[:,None],len(a),1)
    K=np.zeros(X.shape+(3,)); K[:]=lin(C["front"]); ay=np.abs(Y); K[Z<.70]=lin(C["skirt"]); K[Z<.47]=lin(C["lip"])
    rib=(ay>.53)&(Z>.80)&(Z<1.32)&(X>21.05); K[rib]*=np.where(np.sin((Z[rib]-.80)/.104*2*np.pi)>.1,1,.62)[:,None]; hole=(ay<.50)&(Z>.76)&(Z<1.42); K[hole]=lin((12,12,13))
    K[(np.abs(ay-.52)<.02)&(Z>.72)]*=.6; K,_,_=weather(K,X,Y,Z); skin("front",X,Y,Z,K*(not MASK),np.where(hole,.7,.38))

RB=(28,50,104)
def equipment(c):
    if LIV!="plzenskykraj" or c[2]<c[0]+12: return c
    return (min(190,sum(c)/3*2.7),)*3
recolour[0]=equipment
def details(car):
    for wd,z0,z1 in ((2.74,1.0,3.15),(2.5,3.15,3.45),(2.1,3.45,3.70),(1.5,3.70,3.88)): prim("box",(.27,0,(z0+z1)/2),(.03,wd,z1-z0),(34,37,42),.8)      # the end wall, seen over the bellows
    for k in range(7): prim("box",(.02+.034*k,0,2.28),(.02,2.52-.05*(k%2),2.52),(146,156,158) if k%2==0 else (92,100,102),.5)      # the light grey bellows
    prim("box",(15.5,0,4.01),(1.9,1.05,.18),RB,.5,bev=.05); prim("box",(15.5,0,4.10),(1.5,.8,.03),(22,30,56),.6)                      # cooler behind the cab
    prim("cyl",(14.3,0,4.01),(.26,.26,.18),(196,198,196),.4)
    prim("box",(10.4,0,4.00),(2.4,1.1,.16),RB,.5,bev=.04)
    for X in np.arange(9.5,11.4,.3): prim("box",(X,0,4.085),(.12,.9,.02),(20,26,46),.6)
    prim("box",(6.1,0,4.02),(1.0,.9,.18),RB,.5,bev=.04)
    for X in (4.9,5.3): prim("cyl",(X,0,4.00),(.24,.24,.18),(196,198,196),.4)
    prim("box",(2.3,0,3.98),(1.5,1.0,.10),RB,.5,bev=.03)
    for X in np.arange(3.4,17,1.95): prim("box",(X,0,3.935),(.03,1.2,.008),(20,30,62),.6)
    bogie(0,2.64,True); bogie(17.04,2.1)
    prim("box",(9.0,0,.75),(13.6,2.3,.5),(20,20,21),.9); prim("box",(17.2,0,1.05),(4.4,2.3,.2),(20,20,21),.9); prim("box",(1.0,0,1.05),(1.9,2.3,.2),(20,20,21),.9); prim("box",(20.2,0,.85),(1.2,1.9,.6),(20,20,21),.9)
    for s in (-1,1):
        for X in (18.72,15.52): prim("box",(X,s*1.12,.64),(.42,.28,.5),(82,76,69),.7,bev=.04)
        prim("box",(17.46,s*1.25,.80),(.16,.10,.36),C["skirt"],.5)
    prim("box",(21.62,0,1.02),(.6,.24,.22),(70,70,70),.5); prim("box",(21.90,0,.98),(.32,.56,.46),C["cover"],.45,bev=.06); prim("box",(21.86,0,1.24),(.28,.40,.06),(150,152,152),.5)

section=lambda car: lambda: (body(car),details(car))
run([(section(1),21.865,False),(section(2),21.865,True)],
    check=dict(side=(18.5,2.1,9),photos=[("s14",(18.92,-8.25,1.82),(18.92-8.25*np.tan(.12),0,1.82+8.31*np.tan(.04)),26.2),("s21",(39,-3.6,2.3),(19.5,0,2.2),105),("s23",(26.6,2.6,1.9),(20.4,.35,2.0),25),("pk00",(29.5,-9.0,2.3),(16.5,0,2.1),42)]))

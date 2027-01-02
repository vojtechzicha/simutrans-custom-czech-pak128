# ČD 847 RegioFox (PESA LINK II), the first model in the new style and the pattern for the next. See stage.py and sheet.py.
# A section has x=0 at the joint, the nose at +x; the rear section is the front one turned round.
# LIVERY = najbrt2, pidsedocervena, plzenskykraj or pardubickykraj.
# Measured on the side drawing of vagonweb.cz (423 px = 44.465 m; the drawing itself is not used) and on photographs on
# Wikimedia Commons: Rakovník, RegioFox PID (02) / CZ 847 010 Nučice-1 / ČD class 847 on approach (p12, p4, p15 of CHECK).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from stage import *
import marks as MK
from loco import cdlogo

C=dict(najbrt2=dict(roof=NAVY,hood=NAVY,body=SKY,low=WHITE,skirt=NAVY,door=TBLUE,panel=PANEL),
       pardubickykraj=dict(roof=NAVY,hood=NAVY,body=WHITE,low=WHITE,skirt=NAVY,door=PK_DOOR,panel=PANEL),
       plzenskykraj=dict(roof=PL_WHITE,hood=PL_WHITE,body=PL_BLUE,low=PL_BLUE,skirt=SKIRT,door=PL_DOOR,panel=PL_BLUE),
       pidsedocervena=dict(roof=PID_ROOF,hood=PID_GREY,body=PID_GREY,low=PID_GREY,skirt=PID_GREY,door=PIDBLACK,panel=PID_GREY))[LIV]
# outline measured on the scale side drawing: the cab dome rises above the roof
PX=[0,16.6,17.0,17.4,17.85,18.35,18.86,19.39,19.71,20.03,20.44,20.86,21.08,21.29,21.45,21.58,21.66]; PZ=[3.74,3.74,3.80,3.97,4.14,4.20,4.17,3.98,3.78,3.55,3.16,2.70,2.30,1.86,1.50,1.25,.95]
ztop=lambda x: pchip(PX,PZ,x)
# bogie and the gap in the skirt for it: solved from two photographs against the windows (RegioFox at PESA factory,
# Bydgoszcz / Rakovník, RegioFox PID (02)); axles at 15.3 and 17.7, the first model had them 1.15 m too far back
def zbot(x): return np.interp(x,[0,1.95,2.15,14.5,14.7,18.7,18.95,21.3,21.64],[.86,.86,.33,.33,.92,.92,.40,.38,.55])
def halfw(x):
    t=np.clip((x-17.9)/3.74,0,1); w=1.41*(1-.11*t**2.0); s=np.clip((x-20.95)/.712,0,1); return w*(1-s**3.2)**(1/3.2)
ARCZ=[1.45,1.94,2.3,2.65,2.9,3.08,3.21,3.31,4.3]; ARCX=[20.85,20.60,20.35,20.04,19.78,19.55,19.25,18.5,18.4]   # edge of the navy hood on the side
SIDE={+1:dict(up=[(.71,2.13)],lo=[(2.50,3.18),(3.55,4.97),(5.33,6.78),(7.12,8.57)],disp=(5.6,6.5,2.13,2.30)),
      -1:dict(up=[(.68,2.13)],lo=[(2.47,3.18),(3.52,4.23),(7.10,8.54)],disp=(5.1,6.25,2.34,2.70))}
HI=[(11.11,11.82),(12.16,13.60),(13.93,15.38),(15.74,17.17)]
def paint(x,y,z,ny,car):
    n=x.shape; c=np.zeros(n+(3,)); r=np.full(n,.38); k3=np.zeros(n+(3,))
    def put(m,col,ro=None):
        c[m]=lin(col)
        if ro is not None: r[m]=ro
    def rr(x0,x1,z0,z1,rad):   # rounded rectangle on the side
        dx=np.maximum(np.maximum(x0+rad-x,x-x1+rad),0); dz=np.maximum(np.maximum(z0+rad-z,z-z1+rad),0); return dx*dx+dz*dz<=rad*rad
    class P: pass                                                            # what the lettering of marks.py asks for
    P.put=staticmethod(put); P.z=z
    ay=np.abs(y); arc=pchip(ARCZ,ARCX,np.clip(z,1.45,4.3)); side=ay>.55
    c[:]=lin(C["hood"]); roofed=z>3.30; put(roofed&(x<18.5),C["roof"])
    body=(z<3.30)&(x<arc); cabin=(x<arc-.05)&(z>1.45)&(z<3.24)&(x>19.22-.5*np.clip((2.2-z)/.75,0,1)**2)
    if LIV in("najbrt2","pardubickykraj"):
        put(body&(z>1.66),C["body"]); put(body&(z<=1.66)&(z>1.45),NAVY); put(z<=1.45,C["low"])
        if LIV=="najbrt2": put((z>3.23)&(z<3.31)&(x<arc+.03),WHITE)
        else: q=(z>3.20)&(z<3.46)&(x<18.45)&side; put(q,RED); k3[q]=(0,1,0)
        put((np.abs(x-arc)<.05)&(z>1.45)&(z<3.31)&side,WHITE); put(cabin,NAVY)
        put((z<=.84)&(x>2.0)&(x<14.7),NAVY)
    elif LIV=="plzenskykraj":
        put(body|(z<=1.47)|((x>=arc)&(z<1.80)&(ay<.70)),C["body"]); put((z<=1.0)&(x<17.75),C["skirt"])
        for s in (1,-1):
            m=(np.sign(y)==s)&side&body&(z>1.02)
            for f,lo,hi,sl in ((lambda d: 3.26-2.16*np.clip((16.1-d)/3.2,0,1)**1.6,12.9,16.1,lambda d: 2.16*1.6/3.2*np.clip((16.1-d)/3.2,0,1)**.6),
                               (lambda d: 3.26-2.16*np.clip((d-1.2)/4.2,0,1)**2,1.2,5.4,lambda d: 2.16*2/4.2*np.clip((d-1.2)/4.2,0,1))):
                t=(z-f(x))/np.sqrt(1+sl(x)**2); u=(x-lo)/(hi-lo)
                for off,col,u0,u1 in ((0,(52,150,84),0,1),(.25,(236,184,40),.12,.88),(-.25,(222,226,230),.15,.8)): put(m&(np.abs(t-off)<.085)&(u>u0)&(u<u1),col)
            u=-x if s==1 else x; at=lambda a,b,s=s:-b if s==1 else a; MK.text(P,m,u,z,at(14.15,16.9),1.27,.33,"PLZEŇSKÝ KRAJ",WHITE,width=2.7,bold=.02); MK.text(P,m,u,z,at(6.6,8.3),2.42,.19,"PLZEŇSKÝ KRAJ",WHITE,width=1.66)
            for dz,co in ((.20,(236,184,40)),(.13,(52,150,84)),(.06,WHITE)): t=(x-7.45)/.55; put(m&(np.abs(t)<1)&(np.abs(z-2.66-dz-.10*(1-t*t))<.028),co)
    else:                                                                    # PID
        put(body|(z<=1.47),C["body"])
        band=body&(z>1.79)&(z<3.26)&(x>10.72)
        red=side&(x>10.72)&(x<14.45)&(z<3.72); put(red,RED)
        put(band,PIDBLACK)
        for s in (1,-1):
            m=(np.sign(y)==s)&side&(x<8.72)
            put(m&(z>1.21)&(z<(2.21 if s==1 else 2.63)),PIDBLACK); put(m&(z>1.21)&(z<2.95)&(x<2.28)&(s==1),PIDBLACK)
            m=(np.sign(y)==s)&side
            u=-x if s==1 else x; at=lambda a,b,s=s:-b if s==1 else a; MK.text(P,m,u,z,at(14.85,15.70),1.14,.46,"pid",RED,width=.85,bold=.055); MK.text(P,m,u,z,at(6.0,8.5),2.96,.17,"Pražská integrovaná doprava",(168,26,40),width=2.4); [MK.text(P,m,u,z,at(19.3,20.0),h,.10,t,RED,width=.62) for h,t in ((1.00,"www.pid.cz"),(.86,"www.cd.cz"))]
            c_=at(5.0,5.0); D=np.hypot(u-c_,z-3.04); put(m&(D<.13),(40,44,60)); put(m&(D<.09)&((np.abs(z-3.04)<.02)|(np.abs(np.abs(z-3.04)-.065)<.02)),(226,230,234))
    for s in (1,-1):
        m=(np.sign(y)==s)&side; d=SIDE[s]
        def win(x0,x1,z0,z1):
            put(m&rr(x0-.05,x1+.05,z0-.05,z1+.05,.16),BLACK,.35); put(m&rr(x0,x1,z0,z1,.12),GLASS,.08); k3[m&rr(x0,x1,z0,z1,.12)]=(1,0,0)
            put(m&rr(x0+.06,x1-.06,z1-.30,z1-.26,.01)&(x1-x0>1),(70,76,82))
        for a,b in d["up"]: win(a,b,1.89,2.81)
        for a,b in d["lo"]: win(a,b,1.18,2.18)
        for a,b in HI: win(a,b,1.81,2.81)
        a,b,e,f=d["disp"]; put(m&rr(a,b,e,f,.04),BLACK,.2); u=-x if s==1 else x; at=lambda a,b,s=s:-b if s==1 else a; MK.text(P,m&rr(a,b,e,f,.02),u,z,at(a+.1,b-.1),e+.05,f-e-.10,"Trutnov" if LIV!="plzenskykraj" else "Plzeň hl.n.",(226,110,44),width=b-a-.2)
        put(m&(x>8.78)&(x<10.54)&(z>.36)&(z<(3.22 if C['door'] in (TBLUE,PIDBLACK) else 2.98)),C['door'],.4)
        for a,b in ((9.0,9.52),(9.80,10.32)): put(m&rr(a,b,1.18,2.62,.14),GLASS,.1); k3[m&rr(a,b,1.18,2.62,.14)]=(1,0,0); put(m&rr(a+.1,b-.1,.72,1.02,.03)&(LIV=='najbrt2'),(190,196,214))
        put(m&(np.abs(x-9.66)<.025)&(z>.36)&(z<3.2),BLACK)
        put(m&(np.abs(x-9.72)<.05)&(z>1.5)&(z<1.62),(80,200,90))
        put(m&rr(18.56,19.16,2.30,3.02,.10),GLASS,.08)
        put(m&(x>19.32)&(x<arc-.17)&(z>2.08)&(z<2.90)&(x<20.06),GLASS,.08)
        if LIV in("najbrt2","pardubickykraj"):
            if s==1: a=at(12.0,14.0); cdlogo(P,m,u,z,a,.98,.36,NAVY); MK.text(P,m,u,z,a+.74,1.04,.25,"České dráhy",NAVY,width=1.27,bold=.012)
            elif LIV=="najbrt2": a=at(14.0,16.0); MK.text(P,m,u,z,a+.28,1.02,.30,"Regio",(50,128,200),width=.80,bold=.02); MK.text(P,m,u,z,a+1.18,1.02,.33,"Fox",NAVY,width=.62,bold=.045); put(m&(np.abs(u-a-.12)<.10-.5*np.abs(z-1.24))&(z>1.10)&(z<1.44),(50,128,200))
            else: a=at(13.55,15.75); D=np.hypot(u-a-.16,z-1.21); q=m&(D<.17); put(q,(40,110,190)); put(q&(np.abs(u-a-.16)<.04),(236,190,40)); put(q&(np.abs(z-1.24)<.04),(206,50,44)); MK.text(P,m,u,z,a+.42,1.10,.23,"Pardubický kraj",(50,50,60),width=1.72)
            if LIV=="najbrt2": a=at(5.45,6.7); [put(m&(np.abs(z-2.84-k*.11-(u-a-.14)*.5*(1 if k else -1))<.045)&(np.abs(u-a-.14)<.13),WHITE) for k in (0,1)]; [MK.text(P,m,u,z,a+.36,2.96-.11*k,.07,t,WHITE,width=w) for k,(t,w) in enumerate((("VEŘEJNÁ DOPRAVA",.66),("KRÁLOVÉHRADECKÉHO",.78),("KRAJE",.24)))]
        if LIV=="plzenskykraj": a=at(7.0,8.5); cdlogo(P,m,u,z,a,.55,.28,(226,230,234)); MK.text(P,m,u,z,a+.58,.60,.19,"České dráhy",(226,230,234),width=.95)
        if LIV!="pidsedocervena": MK.digit(P,m,u,z,at(19.55,19.55),2,(232,236,240),1.66 if LIV!="plzenskykraj" else 1.52,1.86 if LIV!="plzenskykraj" else 1.72)
        else: MK.digit(P,m,u,z,at(19.2,19.2),2,(232,236,240),1.90,2.10)
        put(m&rr(18.3,18.62,.9,1.08,.03),BLACK); put(m&(np.abs(x-8.4)<.06)&(np.abs(z-.96)<.05),(200,40,40)); MK.text(P,m,u,z,at(4.6,6.2) if LIV!="plzenskykraj" else at(3.0,4.6),.52,.12,"CZ-ČD 95 54 5 847 045-2",(190,198,214) if C['skirt'] in (NAVY,SKIRT) else (70,72,76),width=1.5)
        if car==2 and LIV in("najbrt2","pidsedocervena"): q=m&(x>14.4)&(x<18.0)&(z>3.02)&(z<3.30); put(q,YEL); k3[q]=(0,1,0)   # drawn twice its height, or it is lost at 1 px = 0.3 m
    # front
    fr=(x>18.3); mw=np.interp(z,[1.72,2.17,2.7,3.3,3.8,4.0,4.15],[.66,.80,.90,.90,.78,.62,.40])
    dome=fr&(x>18.5)&(z>1.74)
    put(dome&(ay<mw),BLACK,.3)
    put(dome&(ay<mw-.08)&(z>2.50)&(z<3.46),(58,70,82),.06); put(dome&(ay<.62)&(z>2.62)&(z<2.95),(112,124,134),.1)
    put(dome&(ay<.62)&(z>3.52)&(z<3.80),(46,30,28),.2); MK.text(P,dome,y,z,-.50,3.58,.15,{"najbrt2":"Trutnov","pardubickykraj":"Hlinsko","plzenskykraj":"Radnice"}.get(LIV,"Smíchov"),(232,120,70),width=1.0); MK.text(P,dome&(ay<mw),y,z,-.24,2.27,.11,{"najbrt2":"847 045-2","pardubickykraj":"847 013-0","plzenskykraj":"847 069-2"}.get(LIV,"847 010-6"),(232,236,240),width=.48)
    put(dome&(np.hypot(y,(z-4.0)*2.2)<.10),(190,190,180),.1)
    panel=dome&(ay<.58)&(z>1.77)&(z<2.16); put(panel,C["panel"])
    if LIV=="pidsedocervena":
        put((panel|(fr&(x>20.3)&(z<1.47)&(ay<.58)))&(y>0),RED); cdlogo(P,dome,y,z,.15,1.87,.19,(236,240,244)); MK.text(P,panel,y,z,-.47,1.85,.23,"pid",RED,width=.36,bold=.02)
    elif LIV=="plzenskykraj": MK.text(P,panel,y,z,-.42,1.83,.13,"PLZEŇSKÝ KRAJ",(236,240,244),width=.84); [put(panel&(ay<.32)&(np.abs(z-h-.07*(1-(y/.32)**2))<.018),co) for h,co in ((2.06,(236,184,40)),(2.02,(52,150,84)),(1.98,(236,240,244)))]
    else: cdlogo(P,dome,y,z,-.22,1.85,.25,(236,240,244))
    put(fr&(x>20.4)&(ay<.63)&(z>1.47)&(z<1.72),(44,46,50),.3); put(fr&(x>20.4)&(np.abs(z-1.6)<.018)&(ay<.6),(120,122,126))
    lam=fr&(x>20.62+.5*np.clip(1.62-z,0,1))&(ay>.66)&(z>1.47)&(z<1.50+.36*np.clip((ay-.35)/.7,.5,1)); put(lam,(30,33,38),.1)
    col=(250,244,214) if car==1 else (226,52,44)
    for yy,cc in ((.82,(232,232,226)),(1.02,col)): put(fr&(x>20.3)&(np.hypot(ay-yy,z-1.63)<.09),cc,.1)
    k3[fr&(x>20.3)&(np.hypot(ay-.92,z-1.63)<.17)]=(0,0,1)
    put(fr&(x>21.0)&(ay<.54)&(z>.62)&(z<1.26),(12,12,13),.6)
    put(fr&(x>20.7)&(ay>.80)&(ay<1.03)&(z>.66)&(z<1.18),BLACK,.5)
    put(fr&(z<.37)&(x>20.2),YEL)
    # seams, dirt and fading
    for d in (18.5,10.75,8.6): c[(np.abs(x-d)<.018)&side]*=.45
    big=noise(x,z+y,1.1,1); fine=noise(x,z*1.0+y*1.3,.11,2); streak=noise(x,z*.07,.10,4)
    k=.90+.13*big+.07*(fine-.5); roof=np.clip((z-3.3)/.3,0,1)*(x<18.6)
    k*=1-.13*np.clip(streak-.45,0,1)*(1-roof)*(z>.3); k*=1-.30*np.clip((1.15-z)/.9,0,1)*(.5+.8*fine)
    c*=k[...,None]; dust=(roof*(.02+.10*noise(x,y,.45,7)+.07*noise(x,y*.2,.12,8)))[...,None]; c=c*(1-dust)+lin((96,104,112))*dust
    if LIV in("plzenskykraj","pidsedocervena"): light_roof(c,x,z,edge=3.28,dome=17.75,hollow=16.75)
    mud=(np.clip((.85-z)/.6,0,1)*.28*(.4+fine))[...,None]; c=c*(1-mud)+lin((84,74,64))*mud
    return (k3 if MASK else c),np.clip(r+.25*roof+.1*fine,0.03,1)
def body(car):
    x=np.r_[np.arange(.27,20.4,.028),np.arange(20.4,21.5,.014),21.66-.16*np.linspace(1,0,26)**2]; zt=ztop(x); zb=zbot(x); w=halfw(x)
    nose=np.clip((x-17.5)/2,0,1); hc=np.minimum(.72+.5*nose,(zt-zb)*.8); zs=zt-hc; p=2/(2.7-.3*nose)
    ns,nc=90,70; t=np.linspace(0,1,ns)[None]; th=np.linspace(0,np.pi/2,nc)[None]
    zA=zb[:,None]+(zs-zb)[:,None]*t; tum=1-.035*np.clip((zA-1.3)/1.9,0,1)**2-.03*np.clip((.9-zA)/.6,0,1)**2; yA=w[:,None]*tum
    w2=yA[:,-1:]; yB=w2*np.cos(th)**p[:,None]; zB=zs[:,None]+hc[:,None]*np.sin(th)**p[:,None]
    yh=np.c_[yA,yB[:,1:]]; zh=np.c_[zA,zB[:,1:]]; Y=np.c_[-yh,yh[:,-2::-1]]; Z=np.c_[zh,zh[:,-2::-1]]; X=np.repeat(x[:,None],Y.shape[1],1)
    C,R=paint(X,Y,Z,None,car)
    return skin("body",X,Y,Z,C,R)
RB=(28,50,104); RD=(22,36,74)
def equipment(c):
    """the roof equipment is drawn in the navy of Najbrt; the grey and aluminium ones of the others"""
    if LIV not in("pidsedocervena","plzenskykraj") or c[2]<c[0]+12: return c
    g=sum(c)/3; return (min(190,g*(2.7 if g>40 else 1.5)),)*3 if LIV=="plzenskykraj" else (g*.9+8,)*3
recolour[0]=equipment
def details(car):
    prim("box",(.13,0,2.2),(.30,2.56,2.7),(52,54,57),.9)
    for k in range(3): prim("box",(.05+.09*k,0,2.22),(.035,2.68,2.84),(70,72,75),.9)
    # cooling and exhaust block, tanks and fans behind the cab
    prim("box",(13.7,0,3.80),(4.1,1.9,.34),RB,.5,bev=.06); prim("box",(13.2,0,4.02),(2.5,1.5,.20),RD,.5,bev=.05)
    for X in (12.4,13.2,14.0): prim("cyl",(X,0,4.13),(.66,.66,.06),(22,26,42),.6); prim("cyl",(X,0,4.165),(.2,.2,.04),(90,96,110),.5)
    for X in (14.9,15.45): prim("box",(X,0,4.0),(.3,1.5,.1),(24,28,46),.6)
    for Y in (-.62,.62): prim("cyl",(16.25,Y,3.92),(1.0,.36,.36),RB,.35,axis="x")
    for Y in (-.75,-.25,.25,.75): prim("box",(13.7,Y,3.975),(3.9,.04,.02),(20,26,54),.6)
    prim("cyl",(11.15,.45,3.95),(.16,.16,.42),SILV,.35); prim("cyl",(11.0,.1,4.02),(.13,.13,.8),SILV,.35,axis="y"); prim("cyl",(11.15,-.35,3.9),(.16,.16,.36),SILV,.35)
    for X in (5.5,1.85) if car==1 else (8.3,5.6,1.9):
        prim("cyl",(X,-.2,3.90),(.16,.16,.36),(32,40,70),.6); prim("cyl",(X,-.2,4.10),(.50,.50,.07),(28,34,58),.6)
    for Y in (.15,.55): prim("cyl",(3.0,Y,3.92),(.95,.32,.32),RB,.35,axis="x")
    prim("box",(4.3,.3,3.82),(.5,.5,.16),RB,.5,bev=.03); prim("box",(7.3,-.3,3.80),(.7,.6,.12),RB,.5,bev=.03)
    for X in np.arange(1.2,11,1.4): prim("box",(X,0,3.745),(.03,1.9,.006),(24,38,92),.6)
    # running gear
    bogie(0,2.9,True); bogie(16.45,2.4)
    prim("box",(11.0,0,.9),(21,2.3,.5),(20,20,21),.9); prim("box",(8.35,0,.42),(12.1,2.4,.26),(28,28,30),.9)
    prim("box",(18.6,0,.42),(.9,1.5,.25),(36,34,32),.8)
    # coupler
    prim("box",(21.75,0,.95),(.5,.22,.2),(70,70,70),.5); prim("box",(22.02,0,.95),(.26,.40,.38),(120,120,118),.4,bev=.05); prim("cyl",(22.17,.08,.95),(.2,.2,.06),(40,40,40),.5,axis="x"); prim("box",(21.95,0,1.17),(.3,.34,.07),(214,178,60),.5)

section=lambda car: lambda: (body(car),details(car))
run([(section(1),22.2,False),(section(2),22.2,True)],
    check=dict(side=(18.5,2.1,9),photos=[("p12",(28.5,-9.5,1.7),(18.6,0,2.1),44),("p4",(27,-11.5,2.9),(19.0,0,2.3),52),("p15",(52,31,19),(14,0,2.0),92)]))

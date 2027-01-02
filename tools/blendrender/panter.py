# Škoda RegioPanter, InterPanter and Moravia: 7Ev, 10Ev, 15Ev, 18Ev, 19Ev, 20Ev, one body of 26.45 m in three cars.
# A cab car has x=0 in the middle of its joint and its cab at +x; the middle cars are alike at both ends. FAMILY says which unit it is, LIVERY the paint.
# Measured on "440001 cerhenice 2012" (square on, scale from 19.00 m between the pivots and 26.45 m over the car, written on the
# 530), the InterPanter's windows on "Brno - Svratka, náplavka, Štýřické nábřeží, viadukt, 2025-08, obr04", the front on "640.2 655
# bubenec" (telephoto, straight on), the nose also on "Front part of EMU class 530 Moravia"; the roof on "640.005 ČD roof 04, 08, 16".
# Paint: "441001cerhenice2012", "Czech Raildays 2012, 440 009-8", "Souprava ČD CZ Class 651 obr. 05", "Kouty nad Desnou vlak",
# "640 254-9 Masarykovo nádraží", "Regiopanter + VUZ 794", "JMK RegioPanter, Brno hl.n", "691 249 CZ-CD Zenklava", "ČD 690248-9,
# Ženklava", "Škoda 15 Ev pro Regiojet" (Wikimedia Commons); 640.111 on k-report.net, 26 November and 17 December 2026.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

L=26.45; OP,NUM=FAM.split("/"); IP=NUM.startswith("660"); OLD=NUM in("440","640","640_1") or IP or FAM in("ceske-drahy/650","arriva/650")      # OLD: round lamps, no white wedge behind the 440's cab
# ---- shape
SEC=polysec([(1.30,.55),(1.38,.85),(1.41,1.2),(1.41,2.85),(1.385,3.12),(1.30,3.32),(1.20,3.45),(1.11,3.55),(1.05,3.64),(.88,3.82),(.74,3.90),(.45,3.94),(0,3.96)])
ZN=[.55,.90,1.13,1.43,1.75,2.11,2.45,2.76,3.08,3.25,3.40,3.58,3.69,3.78,3.86,3.96]; XN=[25.20,25.33,25.36,25.31,25.23,25.13,25.03,24.92,24.76,24.68,24.58,24.45,24.38,24.28,24.14,23.85]
def nose(z): return float(pchip(ZN,XN,np.array([min(max(z,.55),3.96)]))[0])
WEDGE=not(NUM in("440","640","640_1"))
G=.38                                                               # from the end of the body to the middle of the joint
def back(z): return G if z<3.56 else (float(np.interp(z,[3.56,3.62,3.84,3.90,3.96],[21.2,21.6,23.25,23.5,23.8])) if WEDGE else float(np.interp(z,[3.56,3.84,3.90,3.96],[23.2,23.3,23.5,23.8])))
def taper(x): return 1-.055*np.clip((x-22.8)/2.5,0,1)**2
HE=([1.05,1.29,1.88,2.26,2.63,3.01,3.13,3.20],[25.03,24.97,24.81,24.67,24.51,24.33,24.13,23.85])                      # the edge between the hood and the side
def hood(z): return pchip(*HE,np.clip(z,1.05,3.20))
def e(z): return np.interp(z,[.5,1.53,2.20,3.38,3.70,3.95],[.52,.53,.60,.70,.757,.80])                                   # half width between the pillars of the face
# ---- windows: H high (over the bogies), W low, N narrow; D a door
HI=(1.99,3.02); LO=(1.43,2.38); DO=(.58,2.98)
HH=[("H",.84,2.13),("H",2.54,3.84),("H",4.27,5.57)]; CAB=("H",21.03,22.22); S4=[(10.25,11.52),(11.96,13.23),(13.66,14.93),(15.36,16.63)]
def W(l): return [("W",a,b) for a,b in l]
def cabcar(s,A):
    """windows and doors of a cab car, A = the one with the first pantograph, on its left side (s = 1: the cab at the left as seen) or the other"""
    if IP:
        if s>0 and A: return HH+[CAB,("N",19.97,20.60),("D",16.91,18.60),("W",15.33,16.60),("N",13.60,14.20)]+W([(11.92,13.19),(10.21,11.48),(8.52,9.79),(6.82,8.09)])
        return HH+[CAB,("N",19.97,20.60),("D",16.91,18.60)]+W([(15.31,16.58),(13.61,14.88),(11.92,13.19),(10.21,11.48),(8.52,9.79),(6.82,8.09)])
    j=[("N",6.67,7.31)] if NUM in("440","640","640_1") or (A and OLD) else W([(6.05,7.32)]); d=[("D",8.13,9.83),("D",16.98,18.68)]; f=[CAB]+W([(19.38,20.64)])
    if NUM=="690_0" and not A: d=d[1:]; j+=W([(8.35,9.62)])
    if A and s<0: return HH+W([(6.05,7.32)])+d+f+W(S4[3:])+[("N",10.25,10.85),("N",13.95,14.55)]
    return HH+j+d+f+W(S4)
MM=[("H",L-b,L-a) for _,a,b in HH]; M4=[(10.05,11.32),(11.74,13.01),(13.44,14.71),(15.13,16.40)]
def midcar(s):
    if IP: w=HH+MM+W([(6.02,7.28)])+[("D",8.09,9.79)]+W([(11.84,13.11),(13.52,14.79),(15.20,16.47),(16.88,18.15),(18.56,19.83)]); return w if s>0 else [(k,L-b,L-a) for k,a,b in w]
    return HH+MM+W([(6.05,7.32),(L-7.32,L-6.05)])+[("D",8.13,9.83),("D",L-9.83,L-8.13)]+W(M4[1:] if s<0 else M4)

# ---- paint. put(p,x,mid) lays the colours of the side and returns what the rest needs
ROOFG=(60,62,65); GREY12=(74,76,78); AC=(150,152,155); MAG=(222,44,84); JB=(24,24,27); ODR=(206,34,36); GREEN=(28,140,76); DUKG=(104,178,44); DUKY=(240,160,20); DUKB=(20,92,40)
RN=(30,40,78)                                                       # the navy of the roof, weathered ("640.005 ČD roof 01" to "19")
V=dict(roof=RN,box=(36,46,86),lid=(150,156,164),cap=NAVY,hood=WHITE,panel=PANEL,door=TBLUE,lip=YEL,chin=(20,34,78),logo=(236,240,244),num=(236,240,244),light=.14,frame=(22,24,28),band=None,cabw=None,lamp=None)
def words(p,x0,x1,z0,z1,col,size=.11,much=.42,both=True):
    """a line of lettering on both sides at the same place of the car"""
    p.word(p.flank if both is True else p.side(both),p.x,x0,x1,z0,z1,col,size=size,much=much)
def doors(p,x,cars,top,col,pad=.03):
    for s in (1,-1):
        for k,a,b in cars(s):
            if k=="D": p.put(p.side(s)&(x>a-pad)&(x<b+pad)&(p.z>.58)&(p.z<top),col)
def bands(p,x,mid,lo,hi,col):
    """a window band, high over the bogies and low between, for paint that follows it: lo, hi = (high, low)"""
    X=np.where(x>L/2,L-x,x) if mid else x; a=[5.62,6.15] ; c=[20.15,20.85]
    zl=np.interp(X,a+([] if mid else c),[lo[0],lo[1]]+([] if mid else [lo[1],lo[0]])); zh=np.interp(X,a+([] if mid else c),[hi[0],hi[1]]+([] if mid else [hi[1],hi[0]]))
    q=p.flank&(p.z>zl)&(p.z<zh); p.put(q,col,.28); return q
def panterword(p,x,a,b,z0,col,s="RegioPanter",h=.34):
    """"RegioPanter" with the panther's head before it, in the span a .. b from the joint"""
    for q,u,left in MK.both(p,x,L): panter1(p,q,u,*MK.at(L,a,b,left),z0,col,s,h)
def panter1(p,q,u,c,d,z0,col,s="RegioPanter",h=.34):
        z=p.z; p.put(q&(np.hypot((u-c-.22)/.24,(z-z0-.24)/.17)<1)&~((u>c+.30)&(z<z0+.16)),col); p.put(q&(np.hypot(u-c-.08,z-z0-.12)<.10),col); MK.text(p,q,u,z,c+.48,z0,h,s,col,width=d-c-.48,bold=.03)
def signs(p,x,mid,cars,col,z=1.05,w=.24,red=(206,40,44),col2=None):
    """a wheelchair and a pram or a bicycle at the foot of the door leaves, the red box beside each door"""
    for s in (1,-1):
        q=p.side(s); D=[(a,b) for k,a,b in cars(s) if k=="D"]; far=max([b for a,b in D] or [0])
        for a,b in D:
            e=1 if (a+b)/2>L/2 else -1; n=b if e>0 else a
            for k,c in enumerate((n-e*.36,n-e*1.20)):
                if k and b!=far and len(D)>1: continue
                f=q&(np.abs(x-c)<w/2)&(np.abs(p.z-z)<w/2); K=col2 if k and col2 else col; p.put(f&~((np.abs(x-c)<w/2-.045)&(np.abs(p.z-z)<w/2-.045)),K); p.put(q&(np.hypot(x-c,p.z-z)<w*.24),K)
            red and p.put(q&(np.abs(x-n-e*.34)<.07)&(np.abs(p.z-1.64)<.17),red)
def cdmarks(p,x,mid,A,back,cars):
    """ČD's marks: logo and name under the window behind the cab, the train's name under the high windows at the joints, the class beside them, signs on the doors ("440 009-8 (02)", "440.008", "CD 641 101")"""
    w=(232,236,240); n="InterPanter" if IP else "RegioPanter"
    for a,b in ((1.0,4.0),) if not mid else ((1.0,4.0),(L-4.0,L-1.0)): panterword(p,x,a,b,1.49,w,n)
    for c in (5.82,) if not mid else (5.82,L-5.82): MK.classes(p,x,L,c,2,w,back)
    if not mid: MK.cdname(p,x,L,21.17,23.12,1.48,w); MK.classes(p,x,L,20.82,(1,2) if A and NUM!="640_0" and not IP else 2,w,back); MK.greencross(p,x,L,24.10,1.85)
    signs(p,x,mid,cars,(206,212,224))
    if NUM=="640_1" and not mid:                                           # the regions that order the trains, above the windows between the doors ("Pardubice, hlavní nádraží, vlak 03", "CD 641 101")
        for q,u,left in MK.both(p,x,L):
            z=p.z
            if LIV=="najbrt2": p.put(q&poly(u,z,[(10.56,2.80),(10.85,2.96),(11.10,2.96),(10.86,2.80),(11.10,2.60),(10.85,2.60)]),w); p.word(q,u,11.18,12.1,2.66,2.92,w,size=.05,much=.50); p.put(q&(np.abs(np.hypot(u-13.35,z-2.77)-.15)<.03),w); p.put(q&(np.hypot(u-13.35,z-2.77)<.15)&((np.abs(u-13.35)<.02)|(np.abs(z-2.77)<.02)),w); MK.text(p,q,u,z,13.64,2.64,.27,"Pardubický kraj",w,width=1.97)
            else: p.put(q&(np.hypot((u-10.9)/.8,z-2.84)<.13),w); p.put(q&(np.abs(u-10.9)<.03)&(z>2.62)&(z<2.84),w); MK.text(p,q,u,z,13.4,2.68,.20,"Ústecký kraj",w,width=1.5)
def najbrt12(p,x,mid,cars,A):
    z=p.z; p.put(z>0,WHITE); p.put((z>1.225)&(z<3.17),SKY); p.put((z>1.225)&(z<1.375),TBLUE); p.put(z<.81,(72,73,74)); doors(p,x,cars,3.17,TBLUE)
    if not mid: p.put(p.flank&poly(x,z,[(22.96,3.17),(24.9,1.375),(25.3,1.225),(25.3,3.17)]),TBLUE)
    S["after"]=lambda: cdmarks(p,x,mid,A,SKY,cars)
    if A and not mid and NUM!="640_0": p.thin(p.flank&(z>3.00)&(z<3.15)&(x>18.72)&(x<22.95),YEL)
    return dict(roof=GREY12,box=(66,68,70),lid=(168,170,172),cap=GREY12,panel=(60,140,214),chin=(66,67,68))
def n2low(p,x,z,body):
    p.put(z>0,WHITE); p.put((z>1.21)&(z<3.17),body); p.put((z>1.21)&(z<1.31),TBLUE); p.put(z<1.01,TBLUE)
def najbrt2(p,x,mid,cars,A):
    z=p.z; n2low(p,x,z,SKY); doors(p,x,cars,3.17,TBLUE); S["after"]=lambda: cdmarks(p,x,mid,A,SKY,cars)
    yl=p.flank&(z>3.00)&(z<3.15)
    if IP:
        if mid=="662": X=x; p.thin(yl&np.where(p.sg>0,(x>11.84)&(x<18.2),(L-x>11.84)&(L-x<18.2)),YEL)
        if not mid and not A: p.thin(yl&(x>10.2)&(x<13.2),YEL)
    elif A and not mid: p.thin(yl&(x>18.72)&(x<23.0),YEL)
    return {}
def stroke(p,x,pts,w,col,z0=1.10):
    """a painted line through (x, z) points, the same on both sides"""
    z=p.z; d=np.full(x.shape,9.)
    for (a,b),(c,e_) in zip(pts[:-1],pts[1:]): t=np.clip(((x-a)*(c-a)+(z-b)*(e_-b))/((c-a)**2+(e_-b)**2),0,1); d=np.minimum(d,np.hypot(x-a-t*(c-a),z-b-t*(e_-b)))
    p.put(p.flank&(d<w/2)&(z>z0)&(z<3.15),col)
def pardubice(p,x,mid,cars,A):                                      # 640.111: navy hood, red line under the roof, white sides, yellow doors in navy frames
    z=p.z; p.put(z>0,WHITE); p.put(z>3.22,NAVY); p.put((z>1.23)&(z<1.36),NAVY); p.put(z<1.06,NAVY); doors(p,x,cars,3.12,NAVY,.24)
    red=p.flank&(((z>3.10)&(z<=3.24)&(x<(24.1 if not mid else 99)))|((not mid)&(x>hood(z)-.11)&(x<=hood(z)+.04)&(z>1.3)&(z<3.24))); p.thin(red,RED); p.seen_red=red
    def after():
        for a,b in ((1.0,4.0),(L-4.0,L-1.0)) if mid else ((1.0,4.0),): panterword(p,x,a,b,1.49,NAVY)
        for q,u,left in MK.both(p,x,L): MK.text(p,q,u,z,13.1 if left else L-15.6,2.60,.25,"Pardubický kraj",(60,64,72),width=2.1)
        for c in (5.82,L-5.82) if mid else (5.82,): MK.classes(p,x,L,c,2,NAVY,WHITE)
        if not mid: MK.cdname(p,x,L,21.17,23.12,1.48,NAVY); MK.classes(p,x,L,20.82,(1,2) if A else 2,NAVY,WHITE); MK.greencross(p,x,L,24.10,1.85)
        signs(p,x,mid,cars,(40,56,110))
    S["after"]=after
    if A and not mid: p.put(p.flank&(z>2.99)&(z<3.09)&(x>18.95)&(x<22.9),YEL)
    return dict(hood=NAVY,panel=WHITE,logo=NAVY,num=NAVY,door=PK_DOOR,chin=(18,34,80),lamp=WHITE,hoodpaint=lambda p,x: (p.put((p.nx>.10)&(p.ay<.99)&(x>24.4)&(p.z>1.04)&(p.z<2.18),WHITE),p.put((x>24.4)&(p.z>1.04)&(p.z<1.24),WHITE),p.thin(red,RED)))
# the strokes of the Plzeň livery: colour, width at either end, points (metres from the left end as the side is seen, height), read off both cars of "Regiopanter + VUZ 794"
PK_LEFT=[('Y',0.17,[(3.74,2.52),(4.28,2.7),(5.08,2.89),(5.97,2.98),(6.67,2.96)],0.03),
    ('G',0.15,[(2.11,1.39),(3.0,2.05),(4.18,2.52),(5.73,2.73),(6.75,2.67),(7.59,2.5)],0.15),
    ('W',0.14,[(3.21,1.83),(4.23,2.25),(5.07,2.48),(5.87,2.54),(6.26,2.54)],0.1),
    ('W',0.2,[(10.86,3.17),(9.54,2.04)],0.2),
    ('G',0.21,[(11.26,3.17),(9.59,1.59)],0.21),
    ('Y',0.05,[(11.51,3.08),(9.51,1.09)],0.17),
    ('W',0.22,[(15.06,3.13),(16.55,1.83)],0.14),
    ('G',0.2,[(15.45,3.15),(16.6,2.22)],0.2),
    ('Y',0.05,[(16.12,3.09),(16.5,2.83)],0.05),
    ('Y',0.16,[(23.97,3.2),(23.58,3.1),(22.63,2.46)],0.03),
    ('G',0.22,[(24.77,3.18),(24.08,2.93),(22.7,2.2),(21.55,1.2)],0.2),
    ('W',0.15,[(25.48,3.19),(24.1,2.69),(23.05,1.89),(22.13,1.2)],0.22),
    ('Y',0.07,[(12.79,3.11),(13.38,3.18),(13.89,3.09)],0.05),
    ('G',0.03,[(13.13,3.08),(13.72,3.04),(14.23,2.87)],0.07),
    ('W',0.03,[(12.46,2.9),(13.13,3.0),(13.9,2.91)],0.08)]
PK_RIGHT=[('G',0.16,[(6.84,3.17),(4.58,2.04),(3.38,1.54),(2.16,1.46)],0.04),
    ('Y',0.04,[(6.95,3.08),(5.28,1.94),(3.53,1.2)],0.18),
    ('W',0.18,[(6.28,3.18),(4.58,2.35),(4.22,2.15)],0.05),
    ('W',0.22,[(10.0,3.15),(10.75,2.54)],0.12),
    ('G',0.2,[(10.3,3.18),(11.52,2.5),(11.86,1.84)],0.16),
    ('Y',0.05,[(10.75,3.02),(11.8,2.1)],0.14),
    ('W',0.2,[(17.06,3.17),(16.12,2.55)],0.12),
    ('G',0.2,[(17.53,3.17),(15.26,1.75),(14.89,1.49)],0.16),
    ('Y',0.06,[(17.93,3.16),(16.86,2.3),(14.91,1.2)],0.2),
    ('G',0.06,[(19.22,2.73),(20.17,2.86),(21.4,2.85),(22.89,2.65),(23.91,2.27),(25.37,1.36)],0.1),
    ('Y',0.17,[(21.2,2.89),(22.9,2.83),(23.82,2.6),(24.56,2.16)],0.2),
    ('W',0.18,[(20.36,2.62),(21.02,2.62),(22.89,2.38),(23.63,2.08)],0.03),
    ('Y',0.07,[(13.06,3.15),(13.86,3.18),(14.35,3.08)],0.05),
    ('G',0.03,[(13.46,3.08),(14.16,3.05),(14.71,2.89)],0.07),
    ('W',0.03,[(12.8,2.9),(13.56,3.04),(14.26,2.92)],0.08)]
def taperstroke(p,q,u,pts,w0,w1,col):
    z=p.z; d=np.full(u.shape,9.); t_=np.zeros(u.shape); n=len(pts)-1
    for k,((a,b),(c,e_)) in enumerate(zip(pts[:-1],pts[1:])): t=np.clip(((u-a)*(c-a)+(z-b)*(e_-b))/((c-a)**2+(e_-b)**2),0,1); D=np.hypot(u-a-t*(c-a),z-b-t*(e_-b)); m=D<d; d=np.where(m,D,d); t_=np.where(m,(k+t)/n,t_)
    p.put(q&(d<(w0+(w1-w0)*t_)/2)&(z>1.10)&(z<3.17),col)
def idpk(p,x,mid,cars,A):                                           # Plzeňský kraj: white roof edge and hood on blue, yellow doors, strokes of green, yellow and white behind the windows
    z=p.z; C=dict(G=(44,150,92),Y=(236,180,36),W=(222,226,230)); W_=C["W"]; p.put(z>0,PL_WHITE); p.put((z<3.17),PL_BLUE); p.put(z<1.08,SKIRT)
    for q,u,left in MK.both(p,x,L):
        for c,w0,pts,w1 in PK_LEFT if left else PK_RIGHT: taperstroke(p,q,u,pts,w0,w1,C[c])
    def after():
        for q,u,left in MK.both(p,x,L):
            a=11.77 if left else 12.16; MK.text(p,q,u,z,a,2.56,.23,"PLZEŇSKÝ KRAJ",(14,28,90),width=2.35)
            if left: panter1(p,q,u,23.55,26.00,1.28,W_,h=.30)
            if FAM=="arriva/650": MK.text(p,q,u,z,3.35 if left else 21.7,1.42,.34,"arriva",W_,width=1.5,bold=.04)
        if FAM!="arriva/650": MK.cdname(p,x,L,21.20,23.15,1.43,W_)
        MK.classes(p,x,L,20.80,(1,2) if A else 2,W_,PL_BLUE); MK.classes(p,x,L,5.82,2,W_,PL_BLUE); MK.greencross(p,x,L,24.60,1.72); signs(p,x,mid,cars,(60,70,90))
    S["after"]=after
    if A: p.put(p.flank&(z>3.03)&(z<3.15)&(x>18.68)&(x<23.3),C["Y"])
    def face(p,n,yy,z):                                                     # the region's arcs and name under them, the number in dark figures
        for d,c in ((.00,(150,190,60)),(.035,(236,180,36)),(-.035,(226,232,234))): p.put(n&(np.abs(z-1.845+yy*yy*.55-d)<.017)&(np.abs(yy+d*2)<.30),c)
        MK.text(p,n,-yy,z,-.36,1.66,.10,"PLZEŇSKÝ KRAJ",(14,28,84),width=.72); MK.text(p,n,-yy,z,-.34,2.02,.11,"650 202-5",(40,52,90),width=.60)
    o=dict(hood=PL_WHITE,panel=PL_BLUE,door=PL_DOOR,chin=SKIRT,light=.2); return dict(o,face=face) if NUM=="650_2" else o
def person(p,q,u,a,hair,coat,h=1.0):
    """a drawn figure beside a door: head, hair, coat, 1.85 m from its waist up"""
    z=p.z; p.put(q&poly(u,z,[(a-.42,.66),(a-.40,1.55),(a-.14,1.98),(a+.16,1.98),(a+.42,1.60),(a+.46,.66)]),coat); p.put(q&(np.abs(u-a+.12)<.05)&(z>1.0)&(z<1.90),(30,24,34)); p.put(q&(np.hypot((u-a)/.15,(z-2.14)/.20)<1),(214,160,132)); p.put(q&(np.hypot((u-a)/.18,(z-2.26)/.17)<1)&(z>2.22),hair); p.put(q&(np.hypot(u-a+.30,z-1.18)<.09),(214,160,132))
def odis(p,x,mid,cars,A):                                           # 650.233, measured on "RegioPanter v barvách ODIS" (zdopravy.cz, 7 June 2025; odis.cz): red all over, white doors, a big ODIS over the windows, two drawn passengers, a dotted way
    z=p.z; p.put(z>0,ODR); w=(240,234,232); MR=(112,22,44)
    for q,u,left in MK.both(p,x,L):
        for pts in ([(2.26,1.70),(2.55,2.15),(3.24,2.80),(3.94,3.08),(4.85,3.16),(5.74,3.10),(6.49,2.75)],[(9.89,.95),(11.31,.90),(12.43,1.10),(15.02,1.36),(16.09,1.07)]):
            v=u if left else L-u; d=np.full(u.shape,9.)
            for (a,b),(c,e_) in zip(pts[:-1],pts[1:]): t=np.clip(((v-a)*(c-a)+(z-b)*(e_-b))/((c-a)**2+(e_-b)**2),0,1); d=np.minimum(d,np.hypot(v-a-t*(c-a),z-b-t*(e_-b)))
            p.put(q&(d<.028)&(np.mod(v+z,.24)<.14)&(z>.8),(240,190,190))
        a=11.74 if left else L-14.0; p.put((p.sg>0 if left else p.sg<0)&(np.abs(np.hypot((u-a-.26)/.22,(z-3.04)/.25)-.80)<.24)&(z>2.7),w); p.put(q&poly(u,z,[(a+.16,2.86),(a+.36,2.86),(a+.26,2.66)]),w); MK.text(p,(p.sg>0 if left else p.sg<0)&(z>2.7)&(z<3.4),u,z,a+.58,2.80,.50,"DIS",w,width=1.68,bold=.07)
        a=7.15 if left else L-10.2; MK.text(p,(p.sg>0 if left else p.sg<0)&(z>3.1)&(z<3.5),u,z,a+.9,3.24,.15,"v Moravskoslezském kraji",(244,214,212),width=2.1)
        a=9.95 if left else L-11.0; p.put(q&(np.abs(u-a-.16)<.16)&(np.abs(z-1.10)<.16),w); MK.text(p,q,u,z,a+.40,1.02,.16,"ODISapka",w,width=.62)
    def after():
        for q,u,left in MK.both(p,x,L): person(p,q,u,7.28 if left else L-7.28,(150,104,70),MR); person(p,q,u,18.86 if left else L-18.86,(186,84,58),(150,30,50))
        for q,u,left in MK.both(p,x,L):
            if left: panter1(p,q,u,22.95,25.40,1.34,w,h=.30)
            else: cdlogo(p,q,u,z,1.1,1.34,.34,w); MK.text(p,q,u,z,1.80,1.38,.25,"České dráhy",w,width=1.35)
        MK.cdname(p,x,L,21.17,23.14,1.46,w); MK.classes(p,x,L,20.90,2,w,ODR); MK.classes(p,x,L,5.82,2,w,ODR); MK.greencross(p,x,L,24.60,1.62); signs(p,x,mid,cars,(90,94,100))
    S["after"]=after
    return dict(hood=ODR,cap=ODR,panel=ODR,door=(222,225,228),chin=ODR,light=0,box=(34,50,96),roof=(30,46,92),lid=(130,140,158))
def pidgrey(p,x,mid,cars,A):                                        # PID since 2021, measured on "640 254-9 Masarykovo nádraží": grey, black high band at the ends and round the low windows, red from the first window to the door and behind the second one, over the roof edge too
    z=p.z; X=np.where(x>L/2,L-x,x) if mid else x; fl=p.flank; p.put(z>0,PID_GREY); K=(38,39,42); R_=(206,40,44); e_=(X>4.15)&(X<7.93) if mid else ((x>4.15)&(x<7.93))|((x>18.83)&(x<22.56))
    hi=(X<7.93) if mid else ((x<7.93)|(x>18.83)); p.put(fl&hi&(z>1.98)&(z<3.17),K,.25); p.put(fl&((X>10.0) if mid else (x>10.04)&(x<16.79))&(z>1.27)&(z<2.72),K,.25)
    p.put(fl&e_&(z<1.98),RED); p.put(e_&(z>=3.17)&(z<3.54),RED); doors(p,x,cars,3.17,(54,55,58),0)
    if A and not mid: p.put(fl&(x>18.83)&(x<22.56)&(z>3.17)&(z<3.30),YEL)
    def after():
        for q,u,left in MK.both(p,x,L):
            f=lambda a,b: MK.at(L,a,b,left); dk=(50,52,56)
            a,b=f(14.13,16.11); cdlogo(p,q,u,z,a,2.80,.26,dk); MK.text(p,q,u,z,a+.55,2.83,.21,"České dráhy",dk,width=1.45); a,b=f(10.43,13.24); MK.text(p,q,u,z,a,2.77,.16,"Pražská integrovaná doprava",R_,width=b-a)
            for c in ((3.0,) if not mid else (3.0,L-4.0)): MK.text(p,q,u,z,MK.at(L,c,c+1.0,left)[0],1.38,.42,"pid",R_,width=.85,bold=.05)
            if not mid: a,b=f(24.3,25.1); MK.text(p,q,u,z,a,1.45,.13,"www.pid.cz",R_,width=.72); MK.text(p,q,u,z,a,1.30,.13,"www.cd.cz",R_,width=.66)
        for s in (1,-1):                                                    # the class in white figures on top of the door leaves
            q=p.side(s); u=L-x if s>0 else x; D=[(a,b) for k,a,b in cars(s) if k=="D"]; far=max([b for a,b in D] or [0])
            for a,b in D:
                l,r_=(L-b,L-a) if s>0 else (a,b); first=A and not mid and b==far
                for c,d_ in ((((3*l+r_)/4,1),((l+3*r_)/4,2)) if first and s>0 else (((3*l+r_)/4,2),((l+3*r_)/4,1)) if first else (((l+3*r_)/4 if s>0 else (3*l+r_)/4,2),)): MK.digit(p,q,u,z,c,d_,(232,234,236),2.52,2.94)
        mid or MK.greencross(p,x,L,23.75,1.72); signs(p,x,mid,cars,(70,110,200),.92,.22)
    S["after"]=after; p.put(z<.62,(70,71,73))
    def face(p,n,yy,z): p.put(n&(yy>0),RED); cdlogo(p,n,-yy,z,-.44,1.68,.17,(236,238,240)); MK.text(p,n,-yy,z,.12,1.66,.20,"pid",R_,width=.34,bold=.02)
    return dict(hood=PID_GREY,cap=(112,114,116),panel=PID_GREY,door=(54,55,58),chin=(92,94,95),face=face,light=.24,roof=(70,72,74),box=(78,80,83),lid=(158,160,162),pid=True)
GRAPE=[(dx,dz) for k,dz in enumerate((.09,.0,-.09)) for dx in ([-.09,0,.09],[-.045,.045],[0])[k]]
def grape(p,q,u,z,a,b,col,k=1.): p.put(q&np.any([np.hypot(u-a-dx*k,z-b-dz*k)<.045*k for dx,dz in GRAPE],0),col)
def jmk(p,x,mid,cars,A):                                            # Jihomoravský kraj, measured on "Brno, Královo Pole, Budovcova, nádraží, jednotka 530 013": magenta roof edge, hood and doors, black blocks that follow the windows on white, the m of three stripes, wine names
    z=p.z; X=np.where(x>L/2,L-x,x) if mid else x; fl=p.flank; M=(206,36,74); DR=(176,34,62); NV=(44,50,84); p.put(z>0,WHITE); p.put(z>3.17,M); p.put(z<1.03,(30,31,33))
    def edge(v,a,c,u0,u1): return np.interp(X,a+([] if mid else c),[u0,u1]+([] if mid else [u1,u0]))
    p.put(fl&(z>edge(0,[5.26,6.25],[20.50,21.60],2.0,1.38))&(z<edge(0,[5.71,6.58],[20.05,20.95],3.17,2.57)),JB,.25)
    for c_ in (6.97,11.05) if mid else (6.97,11.05,15.75,19.89):
        for k in (-.13,0,.13): p.put(fl&(np.abs(X-c_-k)<.028)&(((z>2.57)&(z<2.98))|((z<1.38)&(z>1.05))),DR)
        p.put(fl&(np.abs(np.hypot((np.abs(X-c_)-.065)/.065,(z-2.98)/.07)-.8)<.35)&(z>2.97),DR)
    def after():
        for q,u,left in MK.both(p,x,L):
            f=lambda a,b: MK.at(L,a,b,left)
            a,b=f(12.07,14.42); grape(p,q,u,z,a+.15,2.96,DR); MK.text(p,q,u,z,a+.38,2.84,.25,WINE,DR,width=b-a-.38,bold=.03)
            a,b=f(12.76,14.02); e_=MK.text(p,q,u,z,a,1.10,.26,"m",(214,44,70),width=.20,bold=.03); MK.text(p,q,u,z,a+.24,1.10,.26,"oravia",NV,width=b-a-.24,bold=.03)
            for c in (0,1) if mid else (0,):
                a,b=f(.99,4.0) if not c else f(L-4.0,L-.99); grape(p,q,u,z,a+.18,1.60,DR,1.1); MK.text(p,q,u,z,a+.60,1.47,.17,"po vinařských tratích",NV,width=b-a-.60)
            if mid: continue
            a,b=f(16.92,18.68); p.put(q&(u>a)&(u<b)&(z>3.0)&(z<3.15),(70,150,70)); p.word(q,u,a+.1,b-.1,3.04,3.12,(226,236,226),size=.05,much=.45)
            a,b=f(21.64,22.26); p.put(q&(u>a)&(u<b)&(z>1.37)&(z<1.81),(30,60,150)); p.put(q&(np.abs(np.hypot(u-(a+b)/2,z-1.59)-.14)<.02)&(np.mod(np.arctan2(z-1.59,u-(a+b)/2),.5236)<.26),(240,204,60))
            a,b=f(22.36,23.20); p.word(q,u,a,b,1.52,1.72,(130,136,150),size=.05,much=.5); a,b=f(23.38,24.45); MK.text(p,q,u,z,a,1.60,.14,"Ministerstvo",NV,width=.72); MK.text(p,q,u,z,a,1.43,.14,"dopravy",NV,width=.45); p.put(q&poly(u,z,[(a+.62,1.42),(a+.95,1.76),(a+1.02,1.76),(a+.90,1.42)]),NV)
            a,b=f(22.56,22.96); k=q&poly(u,z,[(a,2.84),(b,2.84),(b,2.50),((a+b)/2,2.30),(a,2.50)]); p.put(k,(34,60,140)); p.put(k&(u>a+.05)&(u<b-.05)&(z>2.42)&(z<2.79),(226,222,224)); p.put(k&(u>a+.05)&(u<b-.05)&(z>2.42)&(z<2.79)&((np.floor(u/.07)+np.floor(z/.07))%2==0),(190,50,80))
        signs(p,x,mid,cars,(236,226,228),.98,.30)
    S["after"]=after
    def hp(p,x): p.put((x>23.4)&(p.z<1.31)&(p.z>1.0),WHITE); p.put(p.flank&(x>24.3)&(x<hood(p.z)+.02)&(p.z<1.93)&(p.z>1.03),WHITE)
    def face(p,n,yy,z):
        for k,(c,o) in enumerate((("j",(238,240,242)),("m",(226,40,62)),("k",(238,240,242)))): MK.text(p,n,-yy,z,-.27+.19*k,1.66,.24,c,o,width=.15,bold=.025)
        MK.text(p,n,-yy,z,-.34,2.02,.12,"530 013-2" if NUM=="530" else "550 002-0",(232,234,236),width=.62)
    return dict(hood=M,cap=(30,31,34),panel=(26,27,30),lamp=(26,27,30),door=M,chin=(34,35,37),hoodpaint=hp,face=face,roof=(104,107,110),box=(112,116,120),lid=(176,180,182),light=.0,frame=(18,19,22))
WINE="Rulandské bílé" if NUM=="530" else "Pálava"
def battery(p,x,mid,cars,A):                                        # the battery units: green by the cabs, navy by the joint, a chain of arcs between them
    z=p.z; n2low(p,x,z,GREEN); B=(22,48,122); fl=p.flank; e_=6.95+.30*np.sin(z*4.2); u=np.mod(x,.44)-.22; v=np.mod(z+.22*(np.floor(x/.44)%2),.44)-.22; ring=np.abs(np.hypot(u,v)-.15)<.045
    p.put(fl&(x<12.6+.08*np.sin(z*14))&(z>1.31)&(z<3.14)&ring,(20,66,112)); p.put(fl&(x<e_)&(z>1.31)&(z<3.17),B); doors(p,x,cars,3.17,TBLUE); w=(232,236,240)
    def after():
        LG=(120,206,130)
        for q,u,left in MK.both(p,x,L):
            a,b=MK.at(L,13.67,14.80,left); p.put(q&(np.abs(np.hypot(u-a-.18,z-2.97)-.13)<.04)&~((u>a+.18)&(z<2.95)),w); MK.text(p,q,u,z,a+.41,2.92,.13,"Moravskoslezský",w,width=.72); MK.text(p,q,u,z,a+.41,2.78,.12,"kraj",w,width=.24)
            a,b=MK.at(L,1.65,4.50,left); v="Jezdíme úsporně a ekologicky." if A else "Volíme elektrický pohon na baterie."; MK.text(p,q,u,z,a,1.54,.17,v,w,width=2.75); p.put(q&(z>1.50)&(z<1.74)&(u>a+.95)&(u<(a+1.85 if A else a+2.2))&(p.c[...,0]>.5),LG)      # the middle of the line is light green
            c=MK.at(L,1.05,1.05,left)[0]; [p.put(q&(np.abs(np.hypot(u-c-d,z-1.74-d*.7)-.10)<.03),LG) for d in (-.07,.07)]; p.put(q&(np.abs(u-c)<.16)&(np.abs(z-1.47)<.05),w)
        MK.cdname(p,x,L,21.17,23.12,1.48,w) if A else panterword(p,x,20.87,23.25,1.60,w,h=.30); MK.classes(p,x,L,20.84,(1,2) if A else 2,w,GREEN); MK.classes(p,x,L,5.82,2,w,B); MK.greencross(p,x,L,24.15,2.05); signs(p,x,mid,cars,(206,212,224))
    S["after"]=after
    if A: p.thin(fl&(z>3.00)&(z<3.15)&(x>18.72)&(x<23.0),YEL)
    return dict(panel=GREEN)
def dukmark(p,q,u,z,a,z0,h,col=(232,236,234)):
    """"DÚK" and its cross of four arrows, h high, its left end at a"""
    e_=MK.text(p,q,u,z,a,z0,h,"DÚK",col,wide=.66,bold=.05); c=e_+.95*h; d=z0+h*.45; r=h*.92
    for dx,dz,k in ((-1,0,(64,150,206)),(1,0,(236,140,44)),(0,1,(120,190,170)),(0,-1,(196,48,52))): t=(u-c)*dx+(z-d)*dz; n=np.abs((u-c)*dz)+np.abs((z-d)*dx); p.put(q&(t>.02)&(t<r)&(n<np.where(t>r*.45,(r-t)*.95,r*.20)),k)
def dukgreen(p,x,mid,cars,A):                                       # DÚK: lime, black round the high and the low windows with green between them, an orange line over the 1st class and under the windows at the joint ("RD261229 Stanice Děčín hlavní nádraží, vlaky linek U1, U28")
    z=p.z; X=np.where(x>L/2,L-x,x) if mid else x; fl=p.flank; G=(104,180,48); R_=(238,150,44); SIL=(190,194,196); K=(26,27,30); p.put(z>0,G); p.put(z<np.where((X>6.1)&(X<20.4),1.20,1.00),(78,80,84))
    low=(X>5.95) if mid else ((x>5.95)&(x<20.81)); p.put(fl&low&(z>1.40)&(z<2.98),K,.25); p.put(fl&(X<5.74)&(z>1.95)&(z<3.08),K,.25); p.put(fl&(X<5.95)&(z>1.44)&(z<1.90),R_)
    if not mid: p.put(fl&(x>21.30)&(z>2.0)&(z<3.14)&(x<hood(z)-.05),K,.25)
    doors(p,x,cars,3.02,SIL,0)
    def after():
        for q,u,left in MK.both(p,x,L):
            a,b=MK.at(L,2.0,3.2,left); p.word(q,u,a,b,1.58,1.74,(204,70,60),size=.05,much=.5)                     # small red words, not read
            if mid: a,b=MK.at(L,L-3.2,L-2.0,left); p.word(q,u,a,b,1.58,1.74,(204,70,60),size=.05,much=.5)
            else: dukmark(p,q,u,z,3.49 if left else L-5.03,1.40,.36)
        if not mid: MK.classes(p,x,L,21.05,1 if A else 2,(222,232,216),G,2.96,2)
        signs(p,x,mid,cars,(40,80,150),1.02)
    S["after"]=after
    if A and not mid: p.thin(fl&(z>3.19)&(z<3.33)&(x>18.68)&(x<23.3),R_)
    def hp(p,x):
        z=p.z; fr=(x>23.3); w=e(z)+.25; s=pchip([1.95,2.3,2.8,3.3,3.7,3.96],[25.9,25.05,24.62,24.25,23.9,23.6],np.clip(z,1.95,3.96)); p.put(fr&(x>s)&(z>1.95),SIL); p.put(fr&(p.ay<w)&(p.nx>.10)&(z>1.44),R_)
    def face(p,n,yy,z): dukmark(p,n,-yy,z,-.36,1.70,.20); p.put(n&(z<1.62),R_)
    return dict(hood=G,cap=(40,41,44),panel=(30,31,34),lamp=R_,door=SIL,chin=(66,68,70),hoodpaint=hp,face=face,roof=(94,97,100),box=(104,108,112),lid=(168,172,174),light=.0,frame=(18,19,22))
LIVERIES=dict(najbrt1_2=najbrt12,najbrt2=najbrt2,pardubickykraj=pardubice,plzenskykraj=idpk,odis=odis,pidsedocervena=pidgrey,jihomoravskykraj=jmk,cdzelenomodrobila=battery,dukzelenozluta=dukgreen)
O=dict(V); S=dict(A=True,mid=None)

def openings(p,x,cars):
    """windows and door leaves of both sides"""
    z=p.z
    for s in (1,-1):
        q=p.side(s)
        for k,a,b in cars(s):
            if k=="D":
                d=q&(x>a)&(x<b)&(z>DO[0])&(z<DO[1]); c=(a+b)/2
                if O["door"] is not None: p.put(d,O["door"],.35)
                for u,v in ((a+.16,c-.14),(c+.14,b-.16)): p.win(q,x,u,v,1.22,2.42,.16,frame=.03)
                p.seam(q&((np.abs(x-a)<.02)|(np.abs(x-b)<.02)|(np.abs(x-c)<.022))&(z>DO[0])&(z<DO[1]),.45); p.seam(q&(x>a-.25)&(x<b+.25)&(np.abs(z-3.02)<.022),.5)
            else: z0,z1=HI if k=="H" else LO; p.win(q,x,a,b,z0,z1,.13,frame=.045,fcol=O["frame"],vent=.30 if k=="H" else 0)
def marks(p,x):
    """numbers and notices along the sill, the seam of the cab"""
    z=p.z; p.put(p.flank&(z>1.09)&(z<1.17)&(noise(x,z,.11,11)>.72),(122,126,132)); p.put(p.flank&(z>.80)&(z<.92)&(x>12.1)&(x<14.6)&(noise(x,z,.09,12)>.52),(206,210,214) if O["chin"][0]<90 else (70,72,76))
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; cars=lambda s: cabcar(s,S["A"]); O.update(LIVERIES[LIV](p,x,None,cars,S["A"]))
    h=(z>=3.17)|(x>hood(z)); cap=(z>3.38)&(ay<e(z))&(x>23.3); p.put((x>hood(z))&(z>1.04)|((z>=3.17)&(x>23.31)),O["hood"])
    if O.get("hoodpaint"): O["hoodpaint"](p,x)
    p.put((z>3.53)&(x<21.9 if WEDGE else x<23.25),O["roof"]); openings(p,x,cars); marks(p,x); S.get("after") and S.pop("after")()
    fl=p.flank&(x>23)
    if NUM in("440","640","640_1") and LIV=="najbrt1_2": p.glass(fl&poly(x,z,[(24.30,3.04),(23.72,3.07),(23.70,2.42),(23.95,2.33),(24.50,2.33),(24.50,2.60)]),False,(40,48,58))
    else: p.put(fl&poly(x,z,[(24.30,3.17),(23.35,3.17),(23.35,2.93),(23.90,2.40),(24.68,2.40),(24.55,2.66)]),O["frame"],.25); p.glass(fl&poly(x,z,[(24.24,3.05),(23.60,3.05),(23.60,2.90),(24.00,2.50),(24.55,2.50),(24.46,2.68)]),False,(46,56,68))
    p.put(fl&(np.hypot(x-22.78,(z-2.90)*1.6)<.16),(20,21,24)); p.seam(p.flank&(np.abs(x-23.31)<.02),.5)
    # ---- the face between the pillars, top to bottom: cap with the third lamp, screen, panel, the coupler's opening
    f=(p.nx>.12)&(x>23.4); i=f&(ay<e(z)); p.put(cap,O["cap"]); p.put(cap&(z>3.42)&(z<3.70)&(ay<.33+.55*(z-3.42)),tuple(int(c*.45) for c in O["cap"]),.2); p.put(cap&(np.hypot(yy,(z-3.57)*1.25)<.115),(214,216,210),.1)
    w=i&(z>2.20)&(z<=3.38); p.put(w,(19,21,24),.25); g=w&(ay<e(z)-.07)&rr(yy,z,-.66,.66,2.38,3.27,.07); p.put(g,(66,80,92),.06); p.put(g&(z>2.62)&(z<2.90),(176,182,184),.2); p.put(g&(z>3.06)&(z<3.20)&(ay<.5),(38,42,46),.2); p.put(g&(z>3.08)&(z<3.18)&(ay<.42)&(noise(yy,z,.06,3)>.45),(226,132,60)); p.put(w&(np.abs(yy+.34-(2.9-z)*.45)<.026)&(z<2.95),(14,14,16))
    n=i&(z>1.53)&(z<=2.20); p.put(n,O["panel"]); p.seam(n&(np.abs(z-1.94)<.014),.6)
    if O.get("face"): O["face"](p,n,yy,z)
    else: p.put(n&rr(yy,z,-.15,.15,1.72,1.90,.05)&((ay>.09)|(z<1.76)|(z>1.86)|(np.abs(yy-.02)<.03)),O["logo"]); p.put(n&(ay<.30)&(z>1.57)&(z<1.66)&(noise(yy,z,.05,23)>.38),O["num"])
    p.put(i&(z<=1.53)&(z>.55),(17,18,20),.7)
    c=f&(ay>=e(z))&(ay<1.05); hs=O["lamp"] or O["hood"]
    if OLD:
        b=c&(z>1.50)&(z<2.17)&(ay<.98); p.put(b,hs); p.seam(c&((np.abs(z-1.50)<.012)|(np.abs(z-2.17)<.012))&(ay<.98),.7)
        for Z,c1,c2 in ((1.96,(232,234,230),(200,202,200)),(1.71,(248,244,220),(226,52,44))): D=np.hypot(ay-.77,z-Z); p.put(c&(D<.125),(60,64,70),.3); p.put(c&(D<.095),c2 if not S["A"] else c1,.08)
        Z0,Y0=1.71,.77
    else:
        b=c&poly(ay,z,[(e(1.53),1.47),(.99,1.62),(.99,2.18),(.59,2.18)]); p.put(b,hs); p.seam(c&(np.abs(ay-.99)<.012)&(z>1.62)&(z<2.18),.7); p.put(c&poly(ay,z,[(.60,1.58),(.91,1.67),(.91,2.05),(.64,1.83)]),(36,41,48),.15); D=np.hypot(ay-.75,z-1.765); p.put(c&(D<.095),(248,244,220) if S["A"] else (226,52,44),.08); Z0,Y0=1.765,.75
    D=np.hypot(ay-Y0,z-Z0); p.k[c&(D<.19)]=(0,0,1); p.k[(p.nx>.05)&(ay>1.0)&(np.abs(z-Z0)<.13)&(x>24.6)&(ay<1.32)]=(0,0,.45)
    p.put(c&rr(ay,z,.70,.78,1.36,1.43,.01),(204,84,40)); p.put((p.nx>.10)&(x>24.2)&(z<1.0),O["chin"])
    p.weather(3.18,light=O["light"],ends=(-1,23.0),dirt=.9)
def midpaint(p):
    x,z=p.x,p.z; O.update(LIVERIES[LIV](p,x,S["mid"],midcar,False)); p.put(z>3.53,O["roof"]); openings(p,x,midcar); marks(p,x); S.get("after") and S.pop("after")(); p.weather(3.18,light=O["light"],dirt=.9)
ARCH=lambda x,c: np.interp(np.abs(x-c),[1.35,1.95],[1.03,.55])
def cut(x,y,z): return z<np.maximum(ARCH(x,3.725),ARCH(x,L-3.725))

# ---- roof and underframe
def gangway_(X,s):
    """half of the joint: the end wall of the body at X and, towards s, the bellows as high as the body"""
    box(min(X,X-s*.03),max(X,X-s*.03),-1.38,1.38,.60,3.54,(30,32,36),.8)
    for k in range(5): a=X+s*(.01+.074*k); box(min(a,a+s*.05),max(a,a+s*.05),-1.24+.05*(k%2),1.24-.05*(k%2),.58,3.50-.05*(k%2),(46,48,52) if k%2==0 else (20,21,24),.9)
def under(x0,x1):
    box(x0+.1,x1-.1,-1.05,1.05,.62,1.02,(20,20,21)); box(5.95,x1-5.95 if x1-x0>25 and S["mid"] else 20.5,-1.24,1.24,.30,.66,(38,39,41),.8,.04)
    for a in np.arange(6.4,19.6,2.3): box(a,a+.08,-1.26,1.26,.30,.64,(22,22,24),.8)
def panto_gear(x):
    if OP=="ceske-drahy" and NUM.startswith("640"): [box(1.9,6.4,y-.06,y+.06,3.60,3.64,(214,176,40),.6) for y in (-1.00,1.00)]                                # yellow edges beside the pantograph
    for y in (-.45,.45): insulator(x+2.1,y,3.55,3.90); insulator(x+2.55,y,3.55,3.84,(120,122,118),.15)
    rod((x+2.1,-.45,3.94),(x+2.1,.45,3.94),.07,(112,66,46)); rod((x+.6,-.8,3.66),(x+2.6,-.8,3.66),.08,(60,62,66)); prim("cyl",(x+2.75,.05,3.80),(.34,.34,.34),(78,78,76),.6)
def equipment(kind):
    R,X,T=O["box"],trap,O["lid"]; d=tuple(int(c*.8) for c in R); ins=[(x,x+.9) for x in ()]
    if kind=="M":
        if IP: B=[(.25,1.75,1),(9.1,10.5,1),(10.75,15.0,0),(17.5,18.9,2),(19.05,22.8,1)]
        else: B=[(.25,1.75,1),(6.5,9.6,0),(9.9,11.3,1),(11.6,15.0,0),(15.3,16.6,2),(17.0,20.4,1),(L-1.75,L-.25,1)]
    elif S["A"]: B=[(19.7,23.05,1),(18.55,19.5,1),(17.0,18.3,0),(15.5,16.85,3),(11.8,15.3,0),(.65,2.3,1)]
    else: B=[(20.2,23.1,1),(19.1,20.1,1),(15.6,17.2,3),(12.3,15.6,0),(9.8,12.1,1),(1.0,2.6,1)]
    if NUM.startswith("690"): B=B+([(7.2,11.6,0)] if S["A"] and kind!="M" else [(3.4,8.9,0)]); 
    for a,b,k in B:
        if k==3: rod((a,.35,3.80),(b,.35,3.80),.42,R); box(a+.1,b-.1,-.75,-.1,3.55,3.86,R,.5,.04)
        elif k==2: X(a,b,.86,3.55,4.06,R,.12,.2,T); prim("cyl",(a+.35,.90,3.80),(.44,.44,.1),(150,154,158),.4,axis="y"); prim("cyl",(a+.35,-.90,3.80),(.44,.44,.1),(150,154,158),.4,axis="y")
        else:
            X(a,b,.98,3.55,4.13,R,.22,.42,T if k==1 else tuple(min(255,int(c*1.25)) for c in R)); n=int((b-a-.5)/.55)
            for i in range(n): u=a+.38+.55*i; box(u,u+.34,-.44,.44,4.128,4.140,d if k!=1 else tuple(int(c*.72) for c in T),.7)
    for y in (-1.02,1.02): box(.4,23.0 if kind!="M" else L-.4,y-.04,y+.04,3.56,3.61,tuple(int(c*.75) for c in O["roof"]),.6)
PAN2=NUM in("640_2","530") or IP; RAISE="B" if NUM=="530" else "A"
def cabunit(A,tail):
    def f():
        S.update(A=not tail,mid=None); O.clear(); O.update(V); hull(SEC,lambda z:(nose(z)+.20,.80,2.5,.10),lambda z:(back(z),.03,8,0),paint,cut,taper=taper)
        box(G,21.3 if WEDGE else 23.2,-1.10,1.10,3.46,3.585,O["roof"],.6); gangway_(G,-1); bogie(3.725,2.4); bogie(L-3.725,2.4); under(0,23.6); equipment("A")
        if A or PAN2: pantograph(4.7,1,3.56,WIRE if (RAISE=="A")==A else None); panto_gear(5.2)
        plough(25.52,1,O["chin"],O["lip"],wt=1.22,wb=1.05,top=.95,bottom=.18,lean=.16,depth=1.2,slope=.25,edge=.42)
        for s in (-1,1):
            box(24.9,25.62,s*.80-.21,s*.80+.21,.93,1.31,(24,25,27),.6,.03); [box(25.60,25.64,s*.80-.19,s*.80+.19,.97+.08*k,1.01+.08*k,(70,73,76),.5) for k in range(4)]
            prim("cyl",(24.10+.1*(s<0),-.42+.2*(s>0),4.02),(.30,.15,.15),(104,104,100),.35,axis="x"); box(23.7,24.1,-.5,-.1,3.90,3.99,(48,50,54),.5) if s>0 else None
        box(25.3,26.05,-.16,.16,.98,1.20,(64,66,68),.5); box(26.0,26.42,-.30,.30,.84,1.26,(96,98,98),.45,.05); box(25.55,25.80,-.38,.38,1.36,1.46,(52,54,56),.5); box(25.2,25.5,-.5,.5,.6,1.5,(14,15,16),.9)
    return f
def middle(kind):
    def f():
        S.update(A=True,mid=kind); O.clear(); O.update(V); hull(SEC,lambda z:(L-G,.03,8,0),lambda z:(G,.03,8,0),midpaint,lambda x,y,z:cut(x,y,z)|(z>3.56)); box(G,L-G,-1.12,1.12,3.46,3.585,O["roof"],.6); gangway_(G,-1); gangway_(L-G,1)
        bogie(3.725,2.4); bogie(L-3.725,2.4); under(0,L); equipment("M")
    return f
UNIT={"440":"AMB","640":"AMB","640_1":"AMB","640_2":"AMB","530":"AMMB","660_0":"AMB","660_1":"A662 064 662 B"}.get(NUM,"AB")
if __name__=="__main__":
    u=["A","662","064","662","B"] if NUM=="660_1" else list(UNIT); u=["662" if k=="M" and IP else k for k in u]
    run([(cabunit(True,False),L,False) if k=="A" else (cabunit(False,True),L,True) if k=="B" else (middle(k),L,False) for k in u],
        check=dict(side=(L/2,2.0,28.2),photos=[("s440",(11.36,35.75,1.6),(11.36,0,1.6),36.3),("left",(L+5.0,4.9,1.7),(L-3.2,.4,2.2),30),("front",(L+16,-.4,1.8),(L-1,0,2.1),110),("roof",(L+15,13,17),(L/2+3,0,2),58),("far",(L+13,-11,2.4),(L-9,0,2.1),42)]))

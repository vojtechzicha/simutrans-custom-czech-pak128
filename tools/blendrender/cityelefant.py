# ČD 471 + 071 + 971 CityElefant, Škoda Vagonka 1Ev, 26.4 m a car. x=0 in the middle of the joint, the cab at +x; the 071 is alike at both ends.
# Places of windows and doors: "Pardubice, hlavní nádraží, jednotka 471.038 (01)" (the 071 square on, scale from 26.4 m and the
# doors 7.0 m from either joint), "Sedlecké skály, City Elefant, přes Vltavu (03)" (971), "Praha, Žižkov, City Elefant pod viaduktem
# Nového spojení" and "471 081 CZ-CD Ostrava hlavni nadrazi" (471); the pantograph well: "Praha-Hostivař, City Elefant 20 let PID".
# Faces: the first units (to 027) have a framed windscreen and a square third lamp, the later ones a glazed mask.
# Paint: the same and "471 083 CZ-CD Jistebnik", "Czech Raildays 2012, ČD 471 (03)", "ČD CityElefant EMU in Prague", "ČD Class 471 EMU at
# Praha Bubny", "Praha-Smíchov, vůz 471", "471 main", "471 025 CZ-CD Ostrava" (Wikimedia Commons), 25 let PID: zdopravy.cz, 25 September 2017.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=26.4; G=.27
SEC=polysec([(1.35,.47),(1.41,.95),(1.41,3.08),(1.39,3.20),(1.33,3.60),(1.19,4.06),(1.04,4.30),(.76,4.50),(.42,4.60),(0,4.635)])
NZ=[.47,1.28,1.70,2.05,2.60,3.20,3.70,4.10,4.35,4.52,4.635]; NX=[25.60,25.83,25.86,25.83,25.74,25.58,25.40,25.16,24.90,24.60,24.0]
def nose(z): return float(pchip(NZ,NX,np.array([min(max(z,.47),4.635)]))[0])
OLDF=LIV in("odis","pid20let","pid25let","ledovec")
# ---- openings: (kind, middle, width); H high over the bogies, W lower deck, U upper deck, D door, C cab window, K cab door
Z=dict(H=(2.14,2.97),W=(1.13,1.99),U=(3.27,4.02),D=(.50,2.52),C=(2.16,2.98),K=(2.14,2.97))
def row(k,xs,w): return [(k,x,w) for x in xs]
def cars(car,s):
    """the openings of a car on its left side (s = 1, the cab at the left as seen) or its right"""
    if car=="071":
        o=row("D",(7.0,19.4),1.6)+row("W",(8.92,10.69,12.43,14.17,15.89,17.58),1.46)+row("U",[7.22+1.715*k for k in range(8)],1.40)+row("H",(2.56,4.23,22.17,23.84),1.46); return o+row("H",((1.25,) if s>0 else (25.15,)),.52)
    c=row("C",(24.62,),1.26)+([] if s>0 else row("K",(23.36,),.50))
    if car=="471": return c+row("D",(8.05,16.95),1.6)+row("W",(9.80,11.55,13.30,15.05),1.46)+row("W",(18.35,),.68)+row("U",(8.05,9.80,11.55,13.30,15.05),1.40)+row("U",(16.60,),.52)+row("H",(3.65,6.30) if s>0 else (2.55,5.55),1.46)+(row("H",(21.05,),1.50) if s>0 else [])
    return c+row("D",(7.0,17.6),1.6)+row("W",(8.79,10.54,12.29,14.04,15.79),1.46)+row("W",(19.0,),.68)+row("U",[7.26+1.745*k for k in range(8)],1.40)+row("H",(2.56,4.23,22.05),1.46)+(row("H",(1.25,),.52) if s>0 else [])
D1=lambda car: 8.05 if car=="471" else 7.0
D2=lambda car: dict([("471",16.95),("971",17.6),("071",19.4)])[car]

# ---- paint
LG=(204,207,209); CB=(66,128,186); CR=(206,32,34); DG=(72,76,82); IB=(34,104,182); ODR=(206,34,36); PB=(28,66,150); ROPN=(26,36,92); GOLD=(206,150,40)
V=dict(roof=LG,hood=LG,mask=DG,door=CR,frame=(26,28,31),chin=(62,65,70),lip=YEL,logo=(236,238,240),light=.20,top=(214,216,210),lamprow=None,face=None,well=(60,58,56),gang=(150,152,154))
O=dict(V); S=dict(car="471",tail=False)
def words(p,x0,x1,z0,z1,col,size=.11,much=.42,sides=(1,-1)):
    for s in sides: p.word(p.side(s),p.x,x0,x1,z0,z1,col,size=size,much=much)
def stripes(p,col,skirt): z=p.z; p.put((z>3.11)&(z<3.20),col); p.put((z>2.01)&(z<2.09),col); p.put((z>.91)&(z<1.05),col); p.put(z<.91,skirt)
def near(x,car): return np.minimum(np.abs(x),np.abs(L-x)) if car=="071" else x
def cervena(p,x,car):                                               # the CityElefant scheme of 2006: red between blue, swept to a point at the cab
    z=p.z; p.put(z>0,LG); p.put((z>3.20)&(z<4.08),CB); p.put((z>2.09)&(z<3.11),CR); p.put((z>1.05)&(z<2.01),CB); stripes(p,LG,DG)
    if car!="071":
        up=(z>3.15)&(z<4.14); lo=(z>.99)&(z<2.05); A=pchip([3.15,3.30,3.55,3.85,4.05,4.14],[25.0,24.75,24.1,23.1,21.6,20.4],np.clip(z,3.15,4.14)); B=pchip([3.15,3.30,3.55,3.85,4.05,4.14],[24.3,23.9,23.2,22.0,20.8,19.9],np.clip(z,3.15,4.14))
        p.put(up&(x>B-.26),LG); p.put(up&(x>B)&(x<A),CR); A=pchip([.99,1.08,1.25,1.50,1.80,2.05],[18.6,20.2,22.0,23.6,24.5,25.0],np.clip(z,.99,2.05)); B=pchip([.99,1.08,1.25,1.50,1.80,2.05],[17.9,18.9,20.5,22.1,23.4,24.3],np.clip(z,.99,2.05))
        p.put(lo&(x>B-.26),LG); p.put(lo&(x>B)&(x<A),CR); p.put((z>2.05)&(z<3.15)&(x>25.28-.5*np.abs(z-2.6)**2),LG); words(p,19.6,22.0,1.38,1.82,(238,240,242),.13) if car=="971" else words(p,19.2,21.6,1.38,1.82,(238,240,242),.13)
    words(p,12.3,13.5,2.72,2.92,(40,46,40),.05,.1); return {}
def pidgrey(p,x,car):                                               # PID since 2021: grey with black glazing, red by the doors next to the cab and the joints
    z=p.z; X=near(x,car); a,b=D1(car),D2(car); K=(36,37,40); p.put(z>0,PID_GREY); mid=(x>a)&(x<b); W=(1.95,1.2)
    p.put((z>3.22)&(z<4.08)&(x>a-.9)&(x<(b+.9 if car!="471" else b+.2)),K,.25); p.put((z>2.09)&(z<3.11)&~mid&(x<25.35 if car!="071" else True),K,.25); p.put((z>1.07)&(z<2.05)&mid,K,.25)
    for c,d in ((a-3.0,a-.8),(b+.8,b+3.1)): p.put((x>c)&(x<d)&(z<2.09),RED); p.put((x>c+(.3 if c>12 else 0))&(x<d+.35*(c>12))&(z>3.14)&(z<4.12)&((x<a-.9)|(x>(b+.9 if car!="471" else b+.2))),RED)
    if car=="471": p.thin((z>3.11)&(z<3.23)&(x>a+.9)&(x<b-.6),YEL)
    if car!="071": words(p,21.5,22.8,1.34,1.80,(214,60,58),.15); words(p,22.4,24.9,3.45,3.80,(70,74,80),.12)
    def face(p,f,yy,z): p.put(f&(z>1.32)&(z<2.05)&(yy>.04)&(yy<.70),RED); p.word(f&(z<2.0),-yy,-.02,.50,1.46,1.82,(0,0,0) if 0 else (214,60,58),size=.09,much=.40) if 0 else None; p.put(f&(yy<-.06)&(yy>-.56)&(z>1.50)&(z<1.80)&(noise(yy,z,.09,7)>.45),RED); p.put(f&rr(yy,z,.22,.54,1.55,1.73,.05)&((np.abs(yy-.38)>.09)|(z<1.60)|(z>1.68)),(238,240,242))
    return dict(roof=(188,191,190),hood=PID_GREY,mask=(30,31,34),maskfoot=2.05,door=(50,51,54),chin=(84,86,88),face=face,light=.26)
def najbrt1(p,x,car):                                               # 028-030, 061-075: white ends, the double-deck middle navy above, sky between the decks
    z=p.z; a,b=D1(car),D2(car); p.put(z>0,WHITE); m=(x>a-.95)&(x<b+.95); p.put((z>3.20)&m,NAVY); p.put((z>2.09)&(z<3.13),SKY); p.put((z>1.98)&(z<2.09),TBLUE); p.put(z<.91,(70,72,76)); p.put((z<.95)&m,TBLUE); w=(232,236,240)
    for c in (a,b): p.put((np.abs(x-c)<.95)&(z<3.13)&(z>.47),TBLUE)
    if car!="071": p.put((z>1.98)&(z<3.13)&(x>23.0),TBLUE); words(p,20.0,21.2,1.30,1.70,(40,120,190),.16); words(p,21.6,24.0,3.55,3.85,(44,80,140),.11)
    if car=="471": p.thin((z>3.11)&(z<3.23)&(x>a+.9)&(x<b-.6),YEL)
    words(p,11.6,14.4,2.60,2.84,w,.09); return dict(roof=NAVY,rooflight=(WHITE,a-.95,b+.95),hood=WHITE,mask=PANEL,door=TBLUE,chin=(62,65,70),light=.22)
def najbrt2(p,x,car):
    z=p.z; p.put(z>0,NAVY); p.put((z>2.09)&(z<3.11),SKY); p.put((z>1.05)&(z<1.98),WHITE); p.put((z>1.98)&(z<2.09),TBLUE); p.put((z>3.11)&(z<3.22),WHITE); p.put(z<1.05,TBLUE); a,b=D1(car),D2(car)
    for c in (a,b): p.put((np.abs(x-c)<.82)&(z<3.11)&(z>.47),TBLUE)
    if car!="071": p.put((x>25.25)&(z<1.98)&(z>.9),WHITE); words(p,20.0,21.2,1.30,1.70,(40,120,190),.16); words(p,21.6,24.0,3.50,3.82,(232,236,240),.11)
    if car=="471": p.thin((z>2.97)&(z<3.10)&(x>a+.9)&(x<b-.9),YEL)
    for c in ((4.9,2.6) if car!="071" else (4.9,L-4.9)): words(p,c-1.1,c+1.1,1.36,1.62,NAVY,.10)
    def hood(p,x): z=p.z; h=x>25.2; p.put(h&(z>2.0)&(z<3.11),SKY); p.put(h&(z>3.11)&(z<3.27),WHITE); p.put(h&(z<=2.0),WHITE)
    return dict(roof=NAVY,hood=NAVY,mask=PANEL,door=TBLUE,chin=(24,40,92),hoodpaint=hood,light=0,lidc=(40,58,108),gang=(70,76,90))
def odis(p,x,car):                                                  # 471.025 in 2026: red all over, white doors, pale drawings
    z=p.z; p.put(z>0,ODR); w=(238,226,224)
    if car!="071": words(p,20.9,22.7,1.25,1.95,w,.17); words(p,22.0,24.6,3.50,3.85,w,.10); words(p,17.9,19.6,3.45,3.80,w,.10)
    for c in (12.4,) if car=="471" else (9.4,15.0): words(p,c-1.2,c+1.2,2.30,2.52,w,.08)
    words(p,1.0,2.0,3.40,3.85,w,.15); words(p,4.2,5.6,1.20,1.80,(226,160,156),.14); q=p.flank&(np.abs(z-2.74-.16*np.sin(x*.9))<.022)&(np.mod(x,.34)<.2); p.put(q,(226,160,156)); return dict(roof=(178,40,42),hood=ODR,door=(216,220,222),chin=(66,68,72),light=.06,gang=(90,60,60))
def rop(p,x,car):                                                   # 471.081 "Karviná", 2012-14: yellow doors, big numbers, the cab navy behind a white and sky sweep
    z=p.z; a,b=D1(car),D2(car); UP=(64,104,156); p.put(z>0,(50,84,136)); p.put((z>3.20)&(z<4.12),UP); p.put((z>2.09)&(z<3.11),SKY); p.put((z>1.98)&(z<2.09),TBLUE); p.put((z>1.05)&(z<1.98),WHITE); p.put((z>3.11)&(z<3.20),WHITE); p.put(z<1.0,NAVY)
    for c0 in (1.2,a+1.2,b-4.4,b+1.1): p.put(p.flank&(x>c0)&(x<c0+3.2)&(z>2.30)&(z<3.55)&(noise(x*1.4,z*.55,.32,15)>.60),(214,222,232)); p.put(p.flank&(x>c0)&(x<c0+2.6)&(z>1.2)&(z<1.75)&(noise(x*1.5,z*.6,.26,16)>.60),(70,150,210)); p.put(p.flank&(x>c0)&(x<c0+2.2)&(z>.58)&(z<.88)&(noise(x*1.5,z*.6,.2,17)>.52),(90,166,220))
    words(p,a+1.2,b-1.2,2.18,2.56,GOLD,.16,.55)
    for c in (a,b): p.put((np.abs(x-c)<.82)&(z<3.11)&(z>.47),GOLD)
    if car!="071":
        e=pchip([.47,1.05,1.9,2.8,3.6,4.3,4.64],[25.5,24.7,23.2,22.2,21.6,21.1,20.9],np.clip(z,.47,4.635)); p.put(x>e-.55,SKY); p.put(x>e-.38,(222,226,232)); p.put(x>e,ROPN); words(p,e.mean()*0+22.5,24.6,3.50,3.84,(228,232,238),.11)
    return dict(roof=(50,80,128),hood=ROPN,mask=PANEL,door=(232,178,30),chin=(24,34,86),light=0,lidc=(70,92,130),gang=(80,84,92),roofkeep=True)
def ring(p,x,cx,cz,r0,r1,lim=None):
    d=np.hypot(x-cx,p.z-cz); q=(d>r0)&(d<r1)&p.flank
    return q if lim is None else q&(x>lim[0])&(x<lim[1])
def pid20(p,x,car):                                                 # 471.011 in 2012: white with a blue and a red arc behind the cab, blue and red bands towards the joints
    z=p.z; a,b=D1(car),D2(car); p.put(z>0,WHITE); R_=(200,30,38); m=(x<13.9) if car!="071" else ((x<8.6)|(x>17.8)); X=x if car!="071" else np.minimum(x,L-x)
    edge=19.1-np.sqrt(np.clip(4.62**2-(z+.2)**2,0,99)) if car!="071" else (8.4 if 1 else 0); q=(X<edge); p.put(q&(z>2.32)&(z<3.20),PB); p.put(q&(z<1.66),R_)
    if car!="071":
        p.put(ring(p,x,19.45,-2.27,4.35,5.0,(13.5,22.95))&(z<2.75)&(z>.45),R_); p.put(ring(p,x,19.1,-.2,3.72,4.42,(13.5,21.5))&(z>.45),PB); p.put((x>23.6)&(z>2.14)&(z<3.16),PB); words(p,21.2,22.4,1.25,1.85,(206,60,70),.14); words(p,22.9,23.8,1.5,1.86,(60,96,150),.1)
    else: p.put(ring(p,x,11.6,.1,2.3,2.95,(8.4,14.6))&(z>.9),PB); p.put(ring(p,x,14.4,-.6,2.9,3.6,(9.5,18.2))&(z>.9),R_)
    if car=="471": p.thin((z>3.16)&(z<3.28)&(x>a-.8)&(x<b-1.2),YEL)
    def hood(p,x): h=x>25.1; z=p.z; p.put(h&(z>2.05)&(z<3.20),PB); p.put(h&(z<=2.05),R_)
    return dict(roof=(112,115,119),hood=WHITE,door=(214,218,222),chin=(62,65,70),hoodpaint=hood,light=0,lamprow=3)
def pid25(p,x,car):                                                 # 471.018 in 2017: blue above, white, red along the bottom, grey round the doors
    z=p.z; a,b=D1(car),D2(car); R_=(204,28,34); p.put(z>0,WHITE); p.put(z>3.14,PB); p.put(z<1.52,R_)
    for c,q in ((a,-1),(b,1)): d=(x-c)*q; p.put((d>-.95-.28*(z-2))&(d<1.0-.1*(z-2)),(118,122,126))
    for c in (b-2.2,b-3.5): p.put(ring(p,x,c,1.35,.46,.60),PB)
    q=p.flank&(((np.abs(z-1.35-(x-(b-3.5))*1.0)<.07)&(x>b-3.5)&(x<b-2.8))|((np.abs(z-2.05)<.06)&(x>b-3.0)&(x<b-2.2))); p.put(q,PB); words(p,a+2.0,b-3.8 if b-a>10 else b-3.4,2.20,2.42,PB,.08)
    if car!="071": words(p,22.9,24.7,3.50,3.82,(228,232,238),.11); p.put(p.side(-1)&(np.hypot((x-23.3)*1.35,z-2.35)<.52)&(np.hypot((x-23.3)*1.35,z-2.35)>.22),(40,110,170))
    def hood(p,x): h=x>25.1; z=p.z; p.put(h&(z<=1.50),R_); p.put(h&(z>1.5)&(p.ay<1.02),WHITE); p.put(h&(z>1.5)&(z<3.14),WHITE)
    return dict(roof=(40,72,132),hood=PB,door=(104,108,112),chin=(150,34,38),hoodpaint=hood,light=0,lamprow=2,lidc=(54,80,128))
def iceberg(p,x,car):                                               # as delivered from 1997: white, blue through the single-deck windows, a red line, red doors
    z=p.z; a,b=D1(car),D2(car); p.put(z>0,(208,211,212)); p.put((z>2.09)&(z<3.11),IB); p.put(z<.91,DG); q=p.flank&((x<a-.95)|(x>b+.95)); p.put(q&(z>1.50)&(z<1.64),CR)
    if car=="471": p.thin((z>3.11)&(z<3.23)&(x>a+.9)&(x<b-.9),YEL)
    def hood(p,x): h=(x>25.1); z=p.z; p.put(h&(z>1.52)&(z<1.70)&(p.nx>.05),CR)
    return dict(roof=(196,199,200),hood=(208,211,212),door=CR,hoodpaint=hood,lamprow=3,light=.24)
LIVERIES=dict(cityelefantcervena=cervena,pidsedocervena=pidgrey,najbrt1=najbrt1,najbrt2=najbrt2,odis=odis,ropmoravskoslezsko=rop,pid20let=pid20,pid25let=pid25,ledovec=iceberg)

def openings(p,x,car):
    z=p.z
    for s in (1,-1):
        q=p.side(s)
        for k,c,w in cars(car,s):
            a,b=c-w/2,c+w/2; z0,z1=Z[k]
            if k=="D":
                d=q&(x>a)&(x<b)&(z>z0)&(z<z1); p.put(d,O["door"],.35)
                for u,v in ((a+.17,c-.13),(c+.13,b-.17)): p.win(q,x,u,v,1.05,2.24,.12,frame=.03,fcol=O["frame"])
                p.seam(q&((np.abs(x-a)<.022)|(np.abs(x-b)<.022)|(np.abs(x-c)<.022))&(z>z0)&(z<z1),.45); p.seam(q&(x>a-.3)&(x<b+.3)&(np.abs(z-z1-.05)<.02),.5); p.put(q&(np.abs(x-c-.08)<.04)&(np.abs(z-1.5)<.06),(190,196,198))
            elif k=="C": p.win(q,x,a,b,z0,z1,.09,frame=.045,fcol=(176,180,182),lit=False); p.put(q&(np.abs(x-c)<.022)&(z>z0)&(z<z1),(176,180,182))
            elif k=="K": p.win(q,x,a+.06,b-.06,z0,z1,.10,frame=.03,lit=False); p.seam(q&((np.abs(x-a+.05)<.018)|(np.abs(x-b-.05)<.018))&(z>1.05)&(z<3.05),.55); [p.put(q&(np.abs(x-h)<.03)&(z>1.0)&(z<2.35),(190,194,196)) for h in (a-.22,b+.22)]
            else: p.win(q,x,a,b,z0,z1,.14,frame=.04,fcol=O["frame"])
    p.seam(p.flank&(np.abs(z-2.44)<.012)&(z>2)&(x>1),.8); p.put(p.flank&(z>.94)&(z<1.02)&(noise(x,z,.10,11)>.72)&((x<5)|(x>20)),(110,114,118)); p.put(p.flank&(z>.62)&(z<.78)&(x>11.2)&(x<13.6)&(noise(x,z,.08,12)>.52),(206,210,214) if O["chin"][0]<110 and LIV not in("pidsedocervena",) else (76,78,82))
    for c in (1.15,L-1.15) if car=="071" else (1.15,24.6): louvre(p,p.flank&(x>c-.30)&(x<c+.30)&(z>3.50)&(z<3.92),z,.09,tuple(int(v*.35) for v in O["roof"]),tuple(int(v*.8) for v in O["roof"]))
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; car=S["car"]; p.put(z>0,WHITE); O.clear(); O.update(V); O.update(LIVERIES[LIV](p,x,car)); R_=O["roof"]
    if not O.get("roofkeep") or 1: p.put(z>4.14,R_)
    if "rooflight" in O: c,a,b=O["rooflight"]; p.put((z>4.14)&((x<a)|(x>b)),c)
    if car=="071": openings(p,x,car); p.weather(4.1,light=O["light"],dirt=1); return
    seam=25.30; h=(x>seam-.35*np.clip(z-3.2,0,2))&(x>23.5); p.put(h|((z>4.0)&(x>24.3)),O["hood"])
    if O.get("hoodpaint"): O["hoodpaint"](p,x)
    openings(p,x,car); p.seam(p.flank&(np.abs(x-seam)<.018)&(z<3.15),.55)
    f=(p.nx>.16)&(x>23.9)
    if OLDF:
        hw=np.interp(z,[2.1,3.15],[.96,.88]); w=f&(z>2.08)&(z<3.16)&(ay<hw); p.put(w,(22,24,27),.3); g=w&rr(yy,z,-.88,.88,2.16,3.08,.10); p.put(g,(66,80,88),.06); p.put(g&(z>2.62)&(z<2.96),(178,182,178),.2); p.put(g&(z<2.36)&(ay<.66),(34,38,36),.2); p.put(g&(z<2.33)&(z>2.20)&(ay<.52)&(noise(yy,z,.06,3)>.44),(170,206,70))
        for s in (-1,1): p.put(f&(np.abs(z-2.03)<.022)&(np.abs(yy-s*.5)<.30),(70,74,78))
        p.put(f&rr(yy,z,-.17,.17,3.58,3.90,.03),(84,88,92),.3); p.put(f&(np.hypot(yy,z-3.74)<.115),O["top"],.1); louvre(p,f&rr(yy,z,-.28,.28,4.06,4.24,.02),z,.05,(60,62,64),(150,152,152)) if LIV not in("odis",) else None
        n=O["lamprow"] or 2; Y=[.62,.84,1.06] if n==3 else [.82,1.06]; p.put(f&rr(yy,z,-.17,.17,1.82,1.97,.04)&((ay>.10)|(z<1.86)|(z>1.93)),(40,52,84) if O["hood"][0]>150 else O["logo"]); p.word(f,yy,-.95,-.45,1.80,1.92,(70,76,90) if O["hood"][0]>150 else O["logo"],size=.05)
        for k,y in enumerate(Y):
            last=k==len(Y)-1; D=np.hypot(ay-y,z-1.64); p.put(f&(D<.115),(44,46,50),.3); c=(226,52,44) if S["tail"] and last else (246,242,222) if (not S["tail"] and k==len(Y)-(2 if n==3 else 1)) else (150,154,156); p.put(f&(D<.085),c,.08)
        y0=Y[-1]
    else:
        hw=np.interp(z,[1.38,1.55,2.05,3.20,3.75,4.18],[.84,.97,1.05,1.00,.90,.74]); foot=O.get("maskfoot",1.38); m=f&(ay<hw)&(z>foot)&(z<4.18); p.put(m,O["mask"],.25)
        w=f&(ay<hw-.03)&(z>2.07)&(z<3.22); p.put(w,(20,22,25),.25); g=w&(ay<hw-.10)&(z>2.15)&(z<3.15); p.put(g,(64,78,90),.06); p.put(g&(z>2.72)&(z<3.02),(176,181,182),.2); p.put(g&(z<2.42)&(ay<.60),(30,34,34),.2); p.put(g&(z<2.37)&(z>2.24)&(ay<.48)&(noise(yy,z,.06,3)>.44),(226,140,60) if LIV!="cityelefantcervena" else (170,206,70)); p.put(w&(np.abs(yy+.22+(z-2.2)*.42)<.024)&(z<2.75),(14,14,16))
        p.put(f&(np.hypot(yy,z-3.68)<.20),tuple(int(c*.6) for c in O["mask"]),.2); p.put(f&(np.hypot(yy,z-3.68)<.145),O["top"],.1); louvre(p,f&rr(yy,z,-.34,.34,3.98,4.12,.02),z,.05,tuple(int(c*.4) for c in O["mask"]),tuple(int(c*.9) for c in O["mask"]))
        if O["face"]: O["face"](p,f,yy,z)
        else: p.put(f&rr(yy,z,-.18,.18,1.72,1.92,.05)&((ay>.11)|(z<1.77)|(z>1.87)|(np.abs(yy-.02)<.03)),O["logo"]); p.put(f&(ay<.36)&(z>1.50)&(z<1.61)&(noise(yy,z,.05,23)>.40),O["logo"])
        for y,c1,c2,r in ((1.08,(248,244,222),(226,52,44),.115),(.80,(150,154,158),(190,192,192),.10)): D=np.hypot(ay-y,z-1.64); p.put(f&(D<r+.03),(40,43,48),.3); p.put(f&(D<r),c2 if S["tail"] else c1,.08)
        y0=1.08
    D=np.hypot(ay-y0,z-1.64); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.16)&(ay<1.40)&(np.abs(z-1.64)<.13)&(x>25.0)]=(0,0,.45)
    p.put((x>24.9)&(z<1.0),O["chin"]); p.weather(4.1,light=O["light"],ends=(-1,24.2),soot=[(4.9,0,1.8,.9,.35)] if car=="471" else ())
def well(x): return np.interp(x,[2.2,3.1,6.9,7.5],[4.64,4.24,4.24,4.64])
def cut(car):
    B=(3.7,L-3.7) if car=="071" else (4.4,23.4)
    def f(x,y,z):
        lo=np.maximum.reduce([np.interp(np.abs(x-c),[1.75,2.15],[.95,.47]) for c in B]); lo=np.where(x<B[0],.95,lo); lo=np.where(x>B[1],.95 if car=="071" else np.interp(x,[24.9,25.2],[.95,1.28]),lo); o=z<lo
        return o|(z>well(x))&(x>2.2)&(x<7.5) if car=="471" else o
    return f

def ends(X,s):
    """the end wall with the gangway door, and the bellows"""
    box(min(X,X-s*.04),max(X,X-s*.04),-1.36,1.36,.60,4.02,(34,36,39),.8); box(min(X,X-s*.05),max(X,X-s*.05),-1.10,1.10,4.0,4.40,(34,36,39),.8); box(min(X+s*.02,X+s*.05),max(X+s*.02,X+s*.05),-.52,.52,.95,3.0,(62,65,69),.5); box(min(X+s*.05,X+s*.06),max(X+s*.05,X+s*.06),-.30,.30,1.9,2.75,(120,128,134),.3)
    for k in range(3): a=X+s*(.02+.075*k); box(min(a,a+s*.045),max(a,a+s*.045),-.72,.72,.85,.97,(40,42,45),.9); box(min(a,a+s*.045),max(a,a+s*.045),-.74,-.60,.9,3.15,(40,42,45) if k%2 else (62,64,67),.9); box(min(a,a+s*.045),max(a,a+s*.045),.60,.74,.9,3.15,(40,42,45) if k%2 else (62,64,67),.9); box(min(a,a+s*.045),max(a,a+s*.045),-.74,.74,3.05,3.18,(40,42,45) if k%2 else (62,64,67),.9)
def roofbox(x0,x1,dark=False,twin=True):
    """the raised air grilles on the roof"""
    c=O.get("lidc") or tuple(int(v*.94) for v in (O["hood"] if x0>17 and S["car"]!="071" and "rooflight" not in O else O["rooflight"][0] if "rooflight" in O else O["roof"])); trap(x0,x1,1.00,4.33,4.665,tuple(int(v*.84) for v in c),.10,.36,tuple(int(v*(.45 if dark else .84)) for v in c),low=4.36)
    for X in np.arange(x0+.28,x1-.28,.17): box(X,X+.07,-.50,.50,4.664,4.676,(28,29,31) if dark else tuple(int(v*.55) for v in c),.7)
def vehicle(car,tail=False):
    def f():
        S.update(car=car,tail=tail); O.clear(); O.update(V); m=car=="071"
        hull(SEC,(lambda z:(L-G,.03,8,0)) if m else (lambda z:(nose(z)+.02,.50,3.0,.12)),lambda z:(G,.03,8,0),paint,cut(car)); ends(G,-1)
        if m: ends(L-G,1); bogie(3.7,2.5); bogie(L-3.7,2.5); roofbox(.9,2.7); roofbox(L-2.7,L-.9); roofbox(4.0,5.3,twin=False) if 0 else None
        else: bogie(4.4,2.6); bogie(23.4,2.6); roofbox(20.9,23.3,True); roofbox(18.5,20.3); roofbox(.9,2.7) if car=="971" else None
        box(.5,L-.5 if m else 25.0,-1.05,1.05,.62,1.0,(20,20,21)); a,b=(6.1,L-6.1) if m else (6.8,21.0); box(a,b,-1.22,1.22,.24,.50,(38,39,41),.8,.04); [box(u,u+.08,-1.24,1.24,.24,.49,(20,21,22),.8) for u in np.arange(a+.8,b,2.1)]
        for X in np.arange(3.2,20,2.9): box(X,X+.04,-.9,.9,4.56,4.575,tuple(int(v*.7) for v in O["roof"]),.7) if car!="471" or X>8 else None
        if car=="471":
            W=O["well"]; box(2.5,7.4,-1.06,1.06,4.05,4.17,W,.8); quads([(2.25,-.95,4.60),(2.25,.95,4.60),(3.15,1.05,4.16),(3.15,-1.05,4.16)],[(0,1,2,3)],(44,45,47)); [quads([(2.3+.28*k,-.92,4.60-.13*k+.02),(2.3+.28*k,.92,4.60-.13*k+.02),(2.38+.28*k,.92,4.56-.13*k+.02),(2.38+.28*k,-.92,4.56-.13*k+.02)],[(0,1,2,3)],(92,94,96)) for k in range(3)]
            quads([(7.45,-.95,4.60),(7.45,.95,4.60),(6.95,1.05,4.16),(6.95,-1.05,4.16)],[(0,1,2,3)],(70,72,74)); pantograph(4.95,1,4.16,WIRE,reach=1.6); [insulator(6.5,y,4.16,4.50) for y in (-.5,.5)]; rod((6.5,-.5,4.54),(6.5,.5,4.54),.07,(112,66,46)); box(3.4,4.1,-.5,.1,4.17,4.44,(84,86,88),.5,.03); prim("cyl",(3.8,.55,4.34),(.32,.32,.32),(70,70,68),.6)
        if not m:
            c=O["chin"]; plough(25.95,1,(38,40,43),O["lip"],wt=1.24,wb=1.10,top=.66,bottom=.14,lean=.10,depth=1.0,slope=.2,edge=.46); box(25.0,25.55,-1.20,1.20,.66,1.27,(24,25,27),.9)
            for s in (-1,1): box(25.45,25.95,s*.80-.13,s*.80+.13,.92,1.14,(50,52,55),.7); box(25.90,26.22,s*.82-.30,s*.82+.30,.82,1.26,(62,64,67),.55,.05); box(25.0,25.45,s*1.22-.05,s*1.22+.05,.50,1.26,c,.6)
            box(25.5,26.1,-.14,.14,.94,1.14,(70,72,74),.5); box(26.05,26.36,-.24,.24,.84,1.22,(100,102,102),.45,.05); prim("cyl",(24.3,.0,4.72),(.30,.14,.14),(60,62,64),.5,axis="x")
            for s in (-1,1): box(25.28,25.50,s*1.50-.10,s*1.50+.10,2.10,2.46,(26,27,30),.5,.03)
    return f
if __name__=="__main__":
    run([(vehicle("471"),L,False),(vehicle("071"),L,False),(vehicle("971",True),L,True)],check=dict(side=(L/2,2.3,28.2),photos=[("left",(L+5.4,5.0,1.9),(L-3.4,.4,2.4),29),("right",(L+5.4,-5.0,1.9),(L-3.4,-.4,2.4),29),("far",(L+13,-15,3.2),(L-10,0,2.3),38),("roof",(L+13,14,17),(L/2+1,0,2.5),50),("sed",(L+34,-62,5),(L/2+1,0,2.4),74)]))

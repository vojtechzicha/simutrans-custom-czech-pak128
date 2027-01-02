# Leo Express 480, Stadler FLIRT, 90.18 m: cab cars 21.09 m from the coupler to the middle of the joint, three cars of 16.0 m, Jakobs bogies.
# A cab car has x=0 at the joint and its cab at +x, m = metres from the coupler; a middle car runs from its rear joint to its front one.
# The places of windows and doors along the car and the nose line after Stadler's data sheet FREx0711e; heights, band, lettering solved on photographs (measure/flirt.py, 2 January 2027); face, paint and roof after
# "480 001 Cerhenice 1, 2", "InnoTrans 2012 (8018510664)", "Vlak Leo Express v aktuálním brandu 2" (side on), "480 003 CZ-LE
# Ostrava-Svinov - Polanka nad Odrou", "Vlak Leo Express s novým logem" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=21.09; LM=16.0; G=.34
SEC=polysec([(1.36,.53),(1.42,.85),(1.44,1.3),(1.44,3.05),(1.42,3.42),(1.35,3.58),(1.02,3.93),(.90,4.0),(.6,4.05),(0,4.07)])
NZ=[.53,.90,1.45,1.90,2.27,2.70,3.05,3.50,3.84,3.98,4.06]; NX=[20.22,20.36,20.40,20.28,20.08,19.84,19.64,19.28,18.90,18.50,17.6]
def nose(z): return float(pchip(NZ,NX,np.array([min(max(z,.53),4.06)]))[0])
W0,WS,W1=1.73,2.05,2.87; WIN=[(5.89,7.36),(7.69,9.15),(11.58,13.04),(13.37,14.83),(15.18,16.64),(16.97,18.42),(18.76,20.22)]; DOOR=(10.12,11.19)
MID={"2":[(.82,2.28),(2.61,4.07),(4.43,5.89),(6.25,7.71),(7.97,9.43,1),(11.96,13.42),(13.75,15.21)],"3":[(1.0+1.79*i,2.46+1.79*i) for i in range(8)],"4":[(.82,2.29),(2.6,4.08),(6.59,8.05),(8.38,9.84),(10.17,11.63),(11.95,13.41),(13.76,15.22)]}
MDOOR={"2":(10.5,11.58),"3":None,"4":(4.44,5.51)}
BK=(30,32,36); GOLD=(186,154,104); OR=(232,124,30); W_=(222,224,226); BEIGE=(190,178,148); DECK=(112,115,117)
V=dict(cernozlata=dict(hood=GOLD,door=None,edge=(96,99,104),ring=W_,lip=YEL,lid=BEIGE),cerna=dict(hood=None,door=None,edge=OR,ring=None,lip=(44,46,50),lid=(150,152,154)),cernooranzova=dict(hood=OR,door=OR,edge=None,ring=W_,lip=(226,160,30),lid=BEIGE))[LIV]
S=dict(car="A",tail=False)
def text(p,x,a,b,z0,z1,col,size=.11,much=.42,lead=()):
    """lettering between x = a and b that reads from left to right on both sides; lead = [(from, to, z0, z1, colour)] pieces measured from its left end"""
    for s in (1,-1):
        q=p.side(s); u=(b-x) if s>0 else (x-a); p.put(q&(u>0)&(u<b-a)&(p.z>z0)&(p.z<z1)&(noise(u,p.z,size,9)>much),col) if col else None
        for c,d,e,f,k in lead: p.put(q&(u>c)&(u<d)&(p.z>e)&(p.z<f)&(noise(u,p.z,size*1.4,5)>.34),k)
def dots(p,x,a,b,L_):
    for s in (1,-1):
        u=(b-x) if s>0 else (x-a)
        for cu,cz,r,k in L_: p.put(p.side(s)&(np.hypot(u-cu,p.z-cz)<r),k)
D0,D1=.82,3.52
def door(p,x,a,b):
    z=p.z; f=p.flank&(x>a)&(x<b)&(z>D0)&(z<D1); c=(a+b)/2; w=.13 if LIV=="cerna" else .05
    if V["door"]: p.put(f,V["door"],.35)
    if V["edge"]: p.put(f&((x<a+w)|(x>b-w)|(z>D1-w)),V["edge"])
    p.win(p.flank,x,c-.31,c+.31,1.77,2.89,.10,frame=.04,fcol=(14,15,17)); p.seam(p.flank&((np.abs(x-a)<.02)|(np.abs(x-b)<.02))&(z>D0)&(z<D1),.5); LIV=="cernozlata" and p.put(f&(z>.86)&(z<1.20)&(x>a+.05)&(x<b-.05),W_)
BT=[1.80,1.95,2.25,2.60,3.13,3.79,4.39,5.11,5.80]; BG=[1.50,1.62,1.82,2.04,2.31,2.68,2.94,3.20,3.36]; BW=[1.49,1.58,1.76,1.95,2.23,2.49,2.71,2.92,3.07]; BL=[1.47,1.54,1.70,1.88,2.16,2.40,2.62,2.84,2.95]   # the band behind the cab: top of the gold, top and foot of the white line at m metres from the coupler
def band(p,x,m=None):
    """the gold band with its white line; on a cab car it has a knee over the first window and sweeps down to a point behind the cab"""
    z=p.z; f=p.flank
    if m is None: p.put(f&(z>3.07)&(z<3.38),GOLD); p.thin(f&(z>2.95)&(z<3.07),W_); return
    g,w,l=(np.interp(m,BT+[6.2],T+[e]) for T,e in ((BG,3.38),(BW,3.07),(BL,2.95))); q=f&(m>1.80); p.put(q&(z<g)&(z>=w),GOLD); p.thin(q&(z<w)&(z>l),W_)
GY=(118,122,126)
def eco(p,q,u,z,a,z0,word,seats,right):
    """"← Economy 222-237": the arrow and the seats orange, the word white"""
    b=a+1.35; c=b-.10 if right else a+.02; p.put(q&(np.abs(z-z0-.05)<.025)&(u>c-.02)&(u<c+.14),OR); p.put(q&(np.abs(z-z0-.05)<.07-.5*np.abs(u-(c+.12 if right else c)))&(np.abs(u-(c+.12 if right else c))<.14),OR); a+=0 if right else .24
    MK.text(p,q,u,z,a,z0,.11,word,W_,width=.58); MK.text(p,q,u,z,a+.64,z0,.11,seats,OR,width=.42)
def cls(p,q,u,z,c,s,n):
    """the class beside a door with n small signs under it"""
    MK.digit(p,q,u,z,c,int(s[0]),W_,2.62,2.88); len(s)>1 and p.put(q&(((np.abs(u-c-.17)<.085)&(np.abs(z-2.74)<.025))|((np.abs(u-c-.17)<.025)&(np.abs(z-2.74)<.085))),W_)
    for k in range(n): p.put(q&(np.abs(u-c)<.065)&(np.abs(z-2.49+.145*k)<.055),GY)
def leo(p,q,u,z,a,z0,k,wh=W_):
    """the logo since 2019: three dots and a stroke of orange, "leo" over "express"; a = its left end, k = size (1 = 4 m long)"""
    for c,d,r in ((.05,1.47,.115),(.34,1.25,.125),(.65,1.06,.125)): p.put(q&(np.hypot(u-a-c*k,z-z0-d*k)<r*k),OR)
    t=np.clip((u-a-.05*k)/(.66*k),0,1); p.put(q&(np.hypot(u-a-.05*k-t*.60*k,z-z0-.08*k-t*.48*k)<.125*k),OR)
    MK.text(p,q,u,z,a+1.02*k,z0+.90*k,.66*k,"leo",wh,width=1.14*k,bold=.07*k); MK.text(p,q,u,z,a+1.02*k,z0+.16*k,.60*k,"express",wh,width=2.95*k,bold=.07*k)
def names(p,x):
    """the lettering of a car: a window's distance from the cab is the same on either side"""
    z=p.z; car=S["car"]; tail=S["tail"]; l=L if car=="E" else LM
    for q,u,left in MK.both(p,x,l):
        f=lambda c: c if left else l-c                                                # c from the car's front
        if car=="E":
            d=f(11.19+.16) if left else f(10.12-.16)
            if tail: cls(p,q,u,z,d,"2",5); LIV=="cernozlata" and cls(p,q,u,z,f(16.80),"2",5)
            elif left: cls(p,q,u,z,d,"1",4)
            else: cls(p,q,u,z,d,"1+",1); cls(p,q,u,z,f(13.20) if LIV!="cernozlata" else f(11.38),"1",2 if LIV!="cernozlata" else 4); LIV=="cernozlata" and (cls(p,q,u,z,f(16.80),"1",4),cls(p,q,u,z,f(5.66),"1+",1))
        elif MDOOR[car]: a,b=MDOOR[car]; cls(p,q,u,z,f(b+.16) if left else f(a-.16),"2" if car=="4" else "1",4)
        if LIV=="cernozlata":
            if car=="E": a=5.05 if left else l-7.54; MK.text(p,q,u,z,a,1.21,.64,"LEO",W_,width=1.52,slant=.28,bold=.05); MK.text(p,q,u,z,a+1.68,1.21,.25,"EXPRESS",W_,width=2.35,slant=.28)
            if car!="3": a,b=(10.12,11.19) if car=="E" else MDOOR[car]; w=("ECONOMY","ECONOMY") if tail or car!="E" else ("BUSINESS","PREMIUM"); c=f(b) if left else f(a); c0=f(a) if left else f(b); MK.text(p,q,u,z,c0+.10,1.36,.11,w[1] if left else w[0],W_ if w[1]!="PREMIUM" or not left else GOLD,width=.80,slant=.2); MK.text(p,q,u,z,c+.38,1.36,.11,w[0] if left else w[1],W_ if w[1]!="PREMIUM" or left else GOLD,width=.80,slant=.2)
        elif LIV=="cerna":
            if car=="E": leo(p,q,u,z,(4.40 if left else l-7.60),1.14,.80); [eco(p,q,u,z,f(c) if left else f(d),3.01,w,n,k!=left) for c,d,w,n,k in ((7.66,9.05,"Economy" if tail else "Premium","222-237" if tail else "1-6",True),(11.62,13.05,"Economy" if tail else "Business","190-221" if tail else "7-25",False))]
            elif MDOOR[car]: a,b=MDOOR[car]; eco(p,q,u,z,max(.3,(f(a) if left else f(b))-2.2),3.01,"Economy","60-80",False); eco(p,q,u,z,(f(b) if left else f(a))+.75,3.01,"Economy","26-59",True)
        else:
            if car=="E":
                leo(p,q,u,z,3.44 if left else l-5.69,1.12,1.0); a=3.32 if left else l-5.78; MK.text(p,q,u,z,a,3.27,.10,"powered by",W_,width=.72); MK.text(p,q,u,z,a+.80,3.27,.19,"renfe",W_,width=.62,slant=.15)
                if tail: eco(p,q,u,z,f(7.66) if left else f(9.05),3.01,"Economy","222-237",not left); eco(p,q,u,z,f(11.62) if left else f(13.05),3.01,"Economy","190-221",left)
                else: eco(p,q,u,z,f(7.66) if left else f(8.75),3.04,"Premium","1-6",not left); eco(p,q,u,z,f(13.5) if left else f(15.0),2.97,"Business","7-25",left)
                if left:                                                      # the film over the blind place beside the joint
                    m=q&(u>18.85)&(u<19.78)&(z>1.38)&(z<2.42); p.put(m,W_); p.put(m&(noise(u,z,.07,21)>.5)&(u>18.90)&(u<19.73)&(z>1.43)&(z<2.37),BK); MK.text(p,q,u,z,18.85,2.92,.13,"Nejlevnější jízdenky",W_,width=1.45); MK.text(p,q,u,z,18.85,2.71,.13,"koupíte v aplikaci",OR,width=1.30)
            elif car in "24":
                if car=="2": a=.85 if left else 11.80; MK.text(p,q,u,z,a,1.15,.32,"Jízdenky na",W_,width=2.30,bold=.03); MK.text(p,q,u,z,a+2.40,1.15,.32,"le.cz",OR,width=.86,bold=.03)
                else: a=.85 if not left else 10.10; MK.text(p,q,u,z,a,1.15,.32,"Tickets on",W_,width=1.95,bold=.03); MK.text(p,q,u,z,a+2.10,1.15,.32,"leoexpress.com",OR,width=2.95,bold=.03)
                a,b=MDOOR[car]; eco(p,q,u,z,max(.3,(f(a) if left else f(b))-2.2),3.01,"Economy","60-80",False); eco(p,q,u,z,(f(b) if left else f(a))+.75,3.01,"Economy","26-59",True)
            else:
                Y,T,B=2.32,3.12,1.60                                                   # the map of the lines: Praha - Ostrava, above to Kraków and Lviv, below to Košice and Mukachevo
                def seg(a,b,c,d,dot=False): t=np.clip(((u-a)*(c-a)+(z-b)*(d-b))/((c-a)**2+(d-b)**2),0,1); m=q&(np.hypot(u-a-t*(c-a),z-b-t*(d-b))<.07); p.put(m&(np.mod(u+z,.30)<.15) if dot else m,OR)
                for g in ((1.0,Y,7.8,Y),(7.8,Y,8.7,T),(8.7,T,10.5,T),(10.5,T,11.95,T,True),(7.8,Y,8.7,B),(8.7,B,12.2,B),(12.2,B,14.8,B,True),(2.7,Y,2.7,3.1,True)): seg(*g)
                for c,d in ((1.0,Y),(2.7,Y),(4.3,Y),(6.05,Y),(7.8,Y),(8.7,T),(10.5,T),(11.95,T),(8.7,B),(10.6,B),(12.2,B),(13.2,B),(14.8,B)): p.put(q&(np.hypot(u-c,z-d)<.12),W_)
                for c,z0,h,w,t in ((.55,1.02,.30,1.0,"Praha"),(2.1,1.06,.19,1.25,"Ústí n. Orlicí"),(3.95,1.06,.19,.95,"Olomouc"),(5.7,1.06,.19,.75,"Přerov"),(7.15,1.02,.30,1.25,"Ostrava"),(8.6,1.06,.19,.6,"Tatry"),(9.95,1.06,.19,.8,"Prešov"),(11.15,1.02,.30,1.25,"Košice"),(12.6,1.08,.19,1.15,"Uzhhorod"),(14.1,1.10,.19,1.35,"Mukachevo"),(8.25,3.28,.19,1.0,"Katowice"),(9.85,3.30,.28,1.3,"Kraków"),(11.7,3.28,.19,.45,"Lviv"),(1.9,3.22,.19,.8,"Orlicko")): MK.text(p,q,u,z,c,z0,h,t,OR if t=="Orlicko" else W_,width=w,bold=.03 if h>.25 else 0)
                p.put(q&(np.abs(u-14.75)<.17)&(np.abs(z-3.30)<.15),OR)
    a,b={"E":(l-14.80,l-13.55),"2":(8.2,9.4),"3":(6.35,7.5),"4":(5.5,6.7)}[car]; d=p.flank&(x>a)&(x<b)&(z>3.14)&(z<3.34)&~((z<3.18)&(car=="3")); LIV!="cerna" and p.put(d,(150,146,128)); LIV=="cernozlata" and p.put(d&(z>3.19)&(z<3.29)&(x>a+.15)&(x<b-.15),(228,160,30))     # the displays
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; car=S["car"]; cab=car=="E"; f=p.flank; p.put(z>0,BK,.30); p.put((z>3.985)&(ay<.88),DECK,.6); m=L-x if cab else LM-x
    if cab: p.seam(f&rr(m,z,4.14,5.16,1.46,2.66,.14)&~rr(m,z,4.17,5.13,1.49,2.63,.12),.55)
    if LIV=="cernozlata": band(p,x,m if cab else None)
    if cab:
        for k,(a,b) in enumerate(WIN):
            q=p.side(-1) if k==6 else f; p.win(q,m,a+.04,b-.04,WS if k==0 or k==1 and not S["tail"] else W0,W1,.12,frame=.04,fcol=(54,56,59) if LIV=="cernooranzova" else (14,15,17),vent=.0)
        door(p,x,L-DOOR[1],L-DOOR[0])
        names(p,x)
        zb=np.interp(m,[.68,.95,1.20,1.60,1.95,2.35,2.62,2.80],[1.56,2.05,2.50,2.95,3.30,3.72,3.98,4.2]); h=((z>zb)&(m<2.95))|((p.nx>.05)&(x>17.4)&(z>1.98)&(ay<np.interp(z,[1.98,2.15,2.5,3.0,3.5,4.1],[.90,1.02,1.16,1.32,1.46,1.5])))
        if V["hood"]: p.put(h,V["hood"],.34)
        p.glass(f&poly(m,z,[(1.06,2.24),(1.84,2.04),(1.92,2.12),(1.92,3.00),(1.80,3.06),(1.62,2.96)]),False,(40,46,54)); p.win(f,m,2.14,2.62,2.14,3.02,.08,frame=.05,lit=False,fcol=(60,63,68)); p.seam(f&rr(m,z,2.04,2.74,2.02,3.14,.12)&~rr(m,z,2.07,2.71,2.05,3.11,.10),.5); p.seam(f&(np.abs(m-3.08)<.018),.6); p.seam(f&(np.abs(z-1.44)<.018)&(m<3.08),.6)
        # the face: screen with the display over it, lamps in the white ring, the split line, the buffers
        fr=(p.nx>.08)&(x>17.4); hw=np.interp(z,[2.20,2.5,3.5,3.86],[.62,.80,1.10,1.06]); g=fr&(z>2.20)&(z<3.90)&(ay<hw); p.put(g,(20,22,25),.22); i=g&(ay<hw-.09)&(z>2.29)&(z<3.52); p.glass(i,False,(70,80,88)); p.put(i&(z>3.16)&(z<3.48),(104,112,116),.3); p.put(i&(np.abs(yy-.06-(z-2.3)*-.42)<.028)&(z<3.1),(12,12,14))
        d=fr&rr(yy,z,-.66,.66,3.60,3.84,.03); p.put(d,(34,37,41),.3); p.put(d&(ay<.52)&(z>3.66)&(z<3.79)&(noise(yy,z,.06,3)>.45),(232,150,70)); p.put((z>3.90)&(x>17.9)&(ay<.34)&(x<18.75),(50,54,58),.2); p.put((z>3.90)&(np.hypot(yy,(x-18.5)*1.2)<.12),(232,232,224),.1)
        q=np.abs(yy/1.18)**2.6+np.abs((z-1.81)/.27)**2.2; q2=np.abs(yy/1.05)**2.6+np.abs((z-1.81)/.185)**2.2
        if V["ring"]: p.put(fr&(q<1),BK,.3); p.put(fr&(q<1)&(q2>1),V["ring"])
        D=np.hypot(ay-.75,z-1.82); p.put(fr&(D<.115),(248,244,222) if not S["tail"] else (226,52,44),.08); p.k[fr&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.18)&(np.abs(z-1.82)<.13)&(x>18.6)]=(0,0,.45); [MK.text(p,fr,-yy,z,-.44,1.74,.15,"LEO",W_,width=.34,slant=.25,bold=.02),MK.text(p,fr,-yy,z,-.06,1.74,.07,"EXPRESS",W_,width=.52,slant=.25)] if LIV=="cernozlata" else leo(p,fr,-yy,z,-.26,1.66,.17); p.seam(fr&(np.abs(z-1.46)<.016),.5)
        MK.greencross(p,x,L,L-2.55,1.30,.19)
    else:
        for w in MID[car]:
            q=f if len(w)<3 else p.side(1); a,b=LM-w[1],LM-w[0]; p.win(q,x,a+.04,b-.04,W0,W1,.12,frame=.04,fcol=(54,56,59) if LIV=="cernooranzova" else (14,15,17))
        if MDOOR[car]: a,b=MDOOR[car]; door(p,x,LM-b,LM-a)
        names(p,x)
        if LIV=="cerna" and car=="3":
            for s in (1,-1):
                u=(LM-x) if s>0 else x; q=p.side(s); o=(np.abs(u-6.3)<.13)&(z>.85)&(z<3.45)                 # "Kolin Procession (50508446496)": as high as the car
                for c in (7.75,9.95): o|=np.abs(np.hypot(u-c,z-1.78)-.90)<.13
                o|=(np.abs(z-1.78)<.10)&(np.abs(u-7.75)<.85); o&=~((z<1.66)&(z>1.15)&(u>8.3)&(u<8.75)); p.put(q&o,OR)
    p.put(f&(x<14)&(z>.92)&(z<1.0)&(noise(x,z,.09,11)>.74),(130,132,136)); p.weather(3.95,light=0,dirt=.8)
def cut(x,y,z):
    if S["car"]=="E": lo=np.interp(np.abs(x-16.0),[1.65,2.0],[.92,.53]); lo=np.where(x<1.9,np.interp(x,[1.45,1.85],[.98,.53]),lo)
    else: d=np.minimum(x,LM-x); lo=np.interp(d,[1.45,1.85],[.98,.53])
    return z<lo
def ends(X,s):
    box(min(X,X-s*.04),max(X,X-s*.04),-1.38,1.38,.60,3.40,(62,70,74),.7); box(min(X,X-s*.04),max(X,X-s*.04),-1.05,1.05,3.3,3.92,(40,44,48),.7)
    for k in range(4): a=X+s*(.02+.08*k); box(min(a,a+s*.055),max(a,a+s*.055),-1.18+.05*(k%2),1.18-.05*(k%2),.66,3.56-.05*(k%2),(54,58,62) if k%2==0 else (26,27,30),.9)
def roof(car):
    D=(50,53,57); l=V["lid"]; g=(138,141,143)
    if car=="E":
        for a,b,w,c,t in ((14.3,16.1,.80,g,(176,179,181)),(11.9,13.9,.78,D,l),(8.3,11.3,.80,D,(84,88,92)),(5.2,7.4,.78,D,l),(1.1,3.9,.80,D,(150,152,154))): trap(a,b,w,4.0,4.28,c,.18,.20,t)
        for s in (-1,1):                                                          # on the slope of the roof: two grey panes, the slots behind the cab, a grille and a dark flap towards the joint
            y=lambda z: 1.35-(z-3.58)*.943+.012
            def pane(a,b,z0,z1,c,r=.5,lean=.10): quads([(a,s*y(z0),z0),(b,s*y(z0),z0),(b-lean,s*y(z1),z1),(a-lean,s*y(z1),z1)],[(0,1,2,3) if s<0 else (3,2,1,0)],c,r)
            pane(12.05,13.05,3.63,3.86,(120,125,129)); pane(13.12,14.10,3.63,3.86,(120,125,129)); pane(5.9,6.75,3.63,3.88,(176,180,183) if LIV!="cernozlata" else (40,43,47)); pane(5.15,5.55,3.63,3.88,(18,19,21))
            for k in range(5): pane(16.35+.02*k,17.0+.02*k,3.64+.05*k,3.665+.05*k,(14,15,17))
        rod((4.2,.5,4.16),(5.0,.5,4.16),.16,(150,152,154)); [fan(u,0,4.29,.5) for u in (9.0,10.0)]
    else:
        for s in (-1,1): y=lambda z: 1.35-(z-3.58)*.943+.012; a=LM-5.6 if car=="2" else 5.0; [quads([(u,s*y(3.63),3.63),(v,s*y(3.63),3.63),(v-.1,s*y(3.88),3.88),(u-.1,s*y(3.88),3.88)],[(0,1,2,3) if s<0 else (3,2,1,0)],c,.5) for u,v,c in ((a,a+.85,(176,180,183) if LIV!="cernozlata" else (40,43,47)),(a-.75,a-.35,(18,19,21)))]
        trap(6.3,9.3,.80,4.0,4.28,D,.2,.2,l); box(10.2,11.6,-.55,.55,4.0,4.12,g,.5,.03) if car!="2" else None; box(3.2,5.2,-.5,.5,4.0,4.10,g,.5,.03) if car!="4" else None
        for y in (-.80,.80): box(.9,LM-.9,y-.03,y+.03,4.02,4.09,(84,87,90),.6)
    if car=="2": pantograph(14.1,-1,4.02,WIRE,reach=1.6); [insulator(11.6,y,4.0,4.3) for y in (-.4,.4)]
    if car=="4": pantograph(1.9,1,4.02,None,reach=1.6); [insulator(4.5,y,4.0,4.3) for y in (-.4,.4)]
def vehicle(car,tail=False):
    def f():
        S.update(car=car,tail=tail); cab=car=="E"; l=L if cab else LM
        hull(SEC,(lambda z:(nose(z)+.02,.72,2.3,.20)) if cab else (lambda z:(l-G,.03,8,0)),lambda z:(G,.03,8,0),paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(car); bogie(0,2.7,True)
        if not cab:
            # the other half of the front joint's bogie is drawn by the car ahead; its half here is mirrored
            for s in (-1,1): prim("cyl",(l-1.35,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(l-1.35,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y"); prim("box",(l-.80,s*1.03,.56),(1.6,.16,.20),DARK,.8,bev=.04); prim("box",(l-.18,s*1.06,.70),(.35,.2,.30),(54,50,46),.8,bev=.04)
            prim("box",(l-.68,0,.55),(1.35,1.7,.3),(24,22,21),.9); box(1.9,l-1.9,-1.2,1.2,.36,.60,(26,27,29),.8,.03); box(.4,l-.4,-1.0,1.0,.6,1.0,(20,20,21))
        else:
            bogie(16.0,2.6); box(.4,19.4,-1.0,1.0,.60,1.0,(20,20,21)); box(1.9,13.9,-1.2,1.2,.36,.60,(26,27,29),.8,.03); plough(20.25,1,(30,31,34),V["lip"],wt=1.30,wb=1.08,top=.56,bottom=.16,lean=.10,depth=1.0,slope=.1,edge=.44)
            for s in (-1,1): box(20.25,20.66,s*.92-.24,s*.92+.24,.86,1.20,(48,52,56),.5,.05); rod((18.75,s*1.30,3.25),(18.95,s*1.62,3.20),.07,(24,25,28)); box(18.85,19.03,s*1.66-.10,s*1.66+.10,2.72,3.10,(24,25,28),.5,.03)
            box(20.2,20.85,-.15,.15,.90,1.12,(62,64,66),.5); box(20.75,21.05,-.27,.27,.80,1.22,(84,86,88),.45,.05)
    return f
if __name__=="__main__":
    run([(vehicle("E"),L,False),(vehicle("2"),LM,False),(vehicle("3"),LM,False),(vehicle("4"),LM,False),(vehicle("E",True),L,True)],
        check=dict(side=(L/2,2.0,23),photos=[("left",(L+5.5,4.6,1.8),(L-3.0,.3,2.1),32),("right",(L+5.5,-4.6,1.8),(L-3.0,-.3,2.1),32),("front",(L+13,1.0,1.8),(L-1,0,2.0),100),("roof",(L+12,12,15),(L/2+1,0,2),52)]))

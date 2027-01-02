# RegioNova: ČD 814.0 + 914, the Trio 814.2 + 014 + 814.2, GW Train Regio 814.5 + 914.5. Rebuilt M 152.0 bodies with new cabs.
# A car has x=0 at the joint and its cab at +x, 14.22 m with the buffers; the 014 has a joint at both ends, 13.97 m.
# Measured on "CZ Class 814 041 - 0 a 914 041 - 9 obr.01" (both cars square on, the cabs as a mirror pair, 1 px) and on
# "814 020 CZ-CD Odb Moravice", scaled to the 28.44 m of the unit; heights, skirts, low windows and lettering solved again on 2 January 2027
# on "814 041 obr.01" and "obr.07" with the lens of the camera (the foot of the paint at .85 m, skirts at the joint down to .47); face from "Motorová jednotka 814 006-3" (Wikimedia Commons).
# The 914 has one more low window on its left side than on its right.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

L=14.22; N1=13.72; LM=13.97
NZ=[.20,.50,.95,1.40,1.70,2.05,2.50,3.05,3.25,3.38,3.43,3.45]; NB=[.20,.05,0,.01,.04,.12,.30,.56,.72,.95,1.20,1.55]
SEC=section([(.20,1.38),(.50,1.47),(.95,1.53),(1.9,1.53),(2.5,1.515),(3.00,1.47)],3.45,2.25)
def front(z): return N1-float(np.interp(z,NZ,NB)),.42,2.7,.14
def joint(z): return .10,.03,8,0
def taper(x): return 1-.05*np.clip((x-12.1)/1.5,0,1)**1.5
W814=[(10.75-1.44*k-1.21,10.75-1.44*k) for k in range(6)]; SMALL=(1.51,2.02); DI=(.48,1.21); DO=(11.15,11.88)
HIGH914={1:[(1.03,2.31),(2.65,3.85),(9.84,11.06),(11.39,11.88)],-1:[(1.03,2.31),(2.65,3.85),(9.84,11.06),(11.39,11.88)]}; LOW914={1:[(4.29,5.50),(8.24,9.43)],-1:[(4.29,5.50)]}; D914=(6.11,7.60)
HIGH014={1:[(1.0,2.25),(2.6,3.8),(9.9,11.1),(11.5,12.75)],-1:[(1.2,2.45),(2.85,4.05),(10.15,11.35),(11.7,12.95)]}; LOW014={1:[(4.3,5.5)],-1:[(8.45,9.65)]}; D014={1:(6.1,7.55),-1:(6.4,7.85)}
FOOT=.85
def sill(x,kind):
    """the lower edge of the skin: skirts at the joint, the middle part, the strip under the cab door, the apron"""
    cab=[11.11,11.12,12.1,12.5,12.9,13.05,14]; cz=[.84,.66,.64,.55,.31,.22,.2]
    if kind=="814": return np.interp(x,[0,.47,.48,1.21,1.22,1.84,2.02,4.66,4.74,8.96,9.17]+cab,[.47,.47,.66,.66,.47,.47,.84,.84,.36,.36,.84]+cz)
    if kind=="914": return np.interp(x,[0,2.06,2.35,3.68,4.04,9.69,9.85,11.36,11.37,12.3,12.6,12.9,13.05,14],[.47,.47,.86,.86,.47,.47,.86,.86,.73,.72,.58,.31,.22,.2])
    return np.interp(x,[0,2.06,2.35,3.68,4.04,LM-4.04,LM-3.68,LM-2.35,LM-2.06,14],[.47,.47,.86,.86,.47,.47,.86,.86,.47,.47])

Y1=(216,140,14); Y2=(226,184,52); GRN=(18,96,54); SILVER=(158,164,170); STAR=(226,182,36); SAND=(196,162,116); CURT=(74,24,26); VG=(62,156,48); GWG=(20,98,58); GWL=(84,172,66); GWO=(216,82,22)
V=dict(roof=(126,118,110),hood=None,panel=SILVER,cab=None,door=None,low=None,lip=YEL,frame=(146,152,156),logo=(40,60,110),light=.08,bellows=(44,46,50),number=(40,40,44),soot=.55)

def joined(p,k):
    """0 at the cab end .. L at the joint, for a design that runs alike on the cars of a unit"""
    return p.x
def sides(p,K):
    """each side: mask, metres from the left end as it is seen, a function that turns a span given from the joint into its left end there, left = True"""
    l=LM if K=="014" else L
    for q,u,left in MK.both(p,p.x,l): yield q,u,(lambda a,b,left=left:l-b if left else a),left
def regionova(p,q,u,z,a,z0=1.30,w=2.23,c1=(50,128,200),c2=(30,44,104),h=.29):
    """the sparks, "Regio" in light blue, "Nova" in dark: 2.23 m on 814 041"""
    k=w/2.23
    for x,y,r in ((.11,.30,.13),(.33,.37,.07),(.19,.05,.085)): D=np.abs(u-a-x*k); E=np.abs(z-z0-y*k); p.put(q&(np.abs(D-E)<.03*k)&(D<r*k*.8)&(E<r*k*.9),c1)
    MK.text(p,q,u,z,a+.30*k,z0,h*.86*k,"Regio",c1,width=.86*k,bold=.02); MK.text(p,q,u,z,a+1.25*k,z0,h*k,"Nova",c2,width=.98*k,bold=.045)
def pictos(p,q,u,z,a,col,z0=1.04,w=.37,n=3):
    """wheelchair, bicycle, pram in frames"""
    for k in range(n):
        c=a+k*.43+w/2; m=q&(np.abs(u-c)<w/2)&(np.abs(z-z0-w/2)<w/2); X,Y=u-c,z-z0-w/2; p.put(m&((np.abs(X)>w/2-.03)|(np.abs(Y)>w/2-.03)),col)
        if k==0: p.put(m&(np.abs(np.hypot(X-.02,Y+.05)-.08)<.022),col); p.put(m&(np.abs(X+.03)<.02)&(Y>-.03)&(Y<.10),col)
        if k==1: [p.put(m&(np.abs(np.hypot(X-e*.085,Y+.05)-.055)<.018),col) for e in (-1,1)]; p.put(m&(np.abs(Y-.03)<.016)&(np.abs(X)<.08),col)
        if k==2: p.put(m&(np.hypot(X,Y-.02)<.085)&(Y>-.0),col); [p.put(m&(np.hypot(X-e*.06,Y+.09)<.03),col) for e in (-1,1)]
def two(p,K,col):
    """the 2 in its frame on the door leaves"""
    c=dict([("814",11.515),("914",7.22),("014",6.45)])[K]
    for q,u,at,left in sides(p,K):
        for x in (c,)+((.845,) if K=="814" else ()): a=at(x-.14,x+.14)+.14; m=q&(np.abs(u-a)<.145)&(np.abs(p.z-1.27)<.165); p.put(m&~((np.abs(u-a)<.115)&(np.abs(p.z-1.27)<.135)),col); MK.digit(p,q,u,p.z,a,2,col,1.17,1.38)
def words(p,K,kraj=None,nova=True,sky=(50,128,200),dark=(30,44,104)):
    """České dráhy at the left end of the unit as it is seen, RegioNova at its right end, the region's sign behind the doors"""
    z=p.z
    for q,u,at,left in sides(p,K):
        if K!="014":
            if left or not nova: a=at(*((1.0,3.0) if K=="914" else (1.6,3.6))) if not nova else (at(11.36,11.93) if K=="914" else at(10.45,11.02)); cdlogo(p,q,u,z,a,1.24,.36,dark); MK.text(p,q,u,z,a+.73,1.30,.24,"České dráhy",dark,width=1.28,bold=.012); p.word(q,u,a+.74,a+1.45,1.16,1.24,dark,size=.05,much=.45)
            else: regionova(p,q,u,z,at(7.67,9.90) if K=="814" else at(8.95,11.18),c1=sky,c2=dark)
        if K!="814": pictos(p,q,u,z,at(4.24,5.53),dark)
        if kraj: kraj(q,u,at)
        a=at(5.82,7.25) if K=="814" else at(8.0,9.45); n=f"{K} 041-0" if K!="014" else "014 212-8"; c=(214,220,228) if K!="814" else dark; MK.text(p,q,u,z,a,.99 if K=="814" else .71,.11,"CZ-ČD 95 54 5",sky,width=.80); MK.text(p,q,u,z,a+.86,.99 if K=="814" else .71,.11,n,c,width=.56)
    two(p,K,dark)

def konting(p,K):                                                   # 814 020, 914 117, 814 212: two yellows and a green hill on the motor car, a green bowl on the others
    x,z=p.x,p.z; p.put(z<5,Y2); joint_=np.interp(z,[.8,1.4,1.9,2.5,3.1],[1.55,1.62,1.75,1.98,2.2]) if K=="814" else np.interp(z,[.5,1.9,2.4,3.1],[2.18,2.10,1.72,1.0]); cab=np.interp(z,[.8,1.9,3.1],[10.98,10.80,10.84]) if K=="814" else np.interp(z,[.8,1.4,1.9,2.4,3.1],[11.6,11.4,11.25,11.28,11.36])
    if K=="814": g=(z<.82+1.09*np.clip(1-((x-6.35)/4.65)**2,0,1)**.85)&(x>1.7)&(x<11)
    else: m=6.6 if K=="914" else LM/2; h=.97+.98*(np.abs(x-m)/(4.55 if K=="914" else LM/2-2.1))**2; g=z<np.minimum(h,2.0)
    p.put(g&p.flank,GRN); p.put(x<joint_,Y1)
    if K!="014": p.put((x>cab)|(~p.flank),Y1)
    else: p.put(x>LM-joint_,Y1)
    W_=(226,232,226)
    for q,u,at,left in sides(p,K):
        a=(at(9.0,9.65) if left else at(3.0,3.65)) if K=="814" else (at(10.0,10.65) if left else at(2.45,3.10)); cdlogo(p,q,u,z,a,1.10 if K=="814" else 1.06,.37,W_)
        a=at(5.3,7.1); MK.text(p,q,u,z,a,.99 if K=="814" else .72,.11,"CZ-ČD 95 54 5 "+K,W_,width=1.5)
        if not left and K!="814": a=at(7.75,9.45) if K=="914" else 8.6; MK.text(p,q,u,z,a,1.76,.20,"regio",(70,72,80),width=.66,slant=.15,bold=.015); MK.text(p,q,u,z,a+.70,1.76,.20,"nova",(216,118,20),width=.60,slant=.15,bold=.015); cdlogo(p,q,u,z,a+1.38,1.75,.15,(50,64,110))
    return dict(hood=(150,146,140),low=Y1,cab=Y1,doorlow=True,two=(70,60,40),face="cd" if LIV!="zlutozelena" else "regionova")
def wrap(p,K,f):
    """the wraps of 2012: yellow ends, a picture between the doors"""
    o=konting(p,K); m=p.flank&(p.x>(1.30 if K=="814" else .35))&(p.x<(11.05 if K=="814" else 11.95))&(p.z<3.0); f(p,m); return {**o,"doorlow":False}
def loutky(p,K):                                                    # 814 166, the puppet museum of Chrudim: a dark stage with a red curtain
    def f(p,m):
        x,z=p.x,p.z; p.put(m,(40,24,24)); p.put(m&(np.sin(x*9)>.1)&((z>2.60+.14*np.sin(x*1.7))|(np.abs(np.mod(x,3.9)-1.9)>1.45)),(134,24,30)); p.put(m&(z<.98),(206,110,24))
        for k,c in enumerate(((40,110,60),(206,170,60),(60,90,160),(196,60,40),(210,190,170))): X=2.3+k*2.05; q=m&(np.abs(x-X)<np.interp(z,[.95,1.5,1.75],[.34,.20,.16]))&(z<1.72)&(z>1.0); p.put(q,c); p.put(m&(np.hypot(x-X,z-1.84)<.14),(214,176,140))
    return {**wrap(p,K,f),"door":(214,130,26)}
def hereret(p,K):                                                   # 914 177 Moravská Třebová: sand, a pyramid, the mummy of princess Hereret, orange foot and doors
    def f(p,m):
        x,z=p.x,p.z; p.put(m,SAND); p.put(m&(noise(x,z*3,.5,61)>.58),(206,176,132)); p.put(m&(z<1.02),(210,104,24)); p.put(m&(z<2.35-np.abs(x-9.0)*1.05)&(z>1.02),(126,84,56)); p.put(m&(z<2.35-np.abs(x-9.0)*1.05)&(z>1.02)&(np.mod(z,.22)<.06),(98,64,44))
        q=m&(np.hypot((x-10.5)/.42,(z-1.75)/.75)<1); p.put(q,(150,140,132)); p.put(q&(np.sin(z*26)>.2),(92,84,84)); q=m&(np.abs(x-3.4)<.3)&(z>1.1)&(z<2.0); p.put(q,(116,92,84)); p.word(m,x,5.0,8.0,2.86,2.96,(70,50,36),size=.08)
    return {**wrap(p,K,f),"door":(220,112,26)}
def navy_foot(p,K): p.put(p.z<FOOT,NAVY)
def najbrt2(p,K,nova=True):                                                   # "814 094 CZ-CD Hlucin" (both cars from the side), "Motorová jednotka 814 v novém barevném provedení", 814 010: white corners, sky and navy from behind them on
    x,z=p.x,p.z; p.put(z<5,SKY); p.put(z<1.83,NAVY); p.put(z<1.73,WHITE); p.put(p.flank&(z>2.95),WHITE)
    if K!="014": p.put((x>12.93+.10*np.clip((3.0-z)/1.5,0,1))|(~p.flank),WHITE)
    navy_foot(p,K); words(p,K,nova=nova); return dict(roof=NAVY,hood=NAVY,panel=SKY,low=NAVY,door=TBLUE,logo=WHITE,light=0,soot=.2,two=(226,230,236))
def rop(p,K):                                                       # "814 190 5 Ostravice", "14.05.13 Ostravice 814.191": Najbrt 2 with a navy cab, a yellow and a sky sweep from the roof down to the apron, stars
    o=najbrt2(p,K,False); x,z=p.x,p.z; B=(24,42,112); pale=(96,164,214)
    for q,u,at,left in sides(p,K):
        if K=="914" and not left: MK.text(p,q&(z>1.95)&(z<2.95),u,z,at(7.75,9.75),1.98,.88,"260",pale,width=1.9,bold=.05)
        p.put(q&(np.abs(z-1.78)<.03)&(noise(u,z,.07,41)>.45)&(x<9.6),STAR); p.word(q,u,at(8.4,10.4),at(8.4,10.4)+2.0,1.25,1.62,(110,176,220),size=.10,much=.55)
    if K!="014":
        e=np.interp(z,[.2,.4,.9,1.4,1.9,2.4,3.05],[12.95,12.7,12.1,11.55,11.02,10.5,9.98]); p.put((x>e)|(~p.flank),B); p.put(p.flank&(x>e)&(x<e+.27),STAR); p.put(p.flank&(x>e+.27)&(x<e+.55),PANEL)
        for X,Y,r in ((11.95,2.0,.15),(12.15,1.52,.17),(12.55,1.25,.21),(13.05,1.34,.30)): a=np.arctan2(z-Y,x-X); D=np.hypot(x-X,z-Y); p.put((p.nx<.86)&(D<r*.62/np.cos((a-np.pi/2+np.pi/5)%(2*np.pi/5)-np.pi/5)*(1.0+.62*np.cos((a-np.pi/2)*5))),STAR)
    return {**o,"number":(230,234,238)}
def frame(p,K,col):
    """the coloured frame round the face: up to the corner window above, rounded at its foot, white below it"""
    if K!="014": x,z=p.x,p.z; e=np.interp(z,[1.12,1.9,2.6,3.08],[13.10,13.10,13.02,12.88]); p.put(((~p.flank)|(x>e))&(z>1.13+.25*np.clip(p.ay-1.30,0,1)),col)
def pardubicky(p,K):                                                # "CZ Class 814 041 - 0 a 914 041 - 9 obr.07", "07.07.19 Česká Třebová 814050": white, a red line under the roof that frames the face, yellow doors, navy foot
    x,z=p.x,p.z; p.put(z<5,WHITE); p.put(p.flank&(z>2.965)&(z<3.08),RED); frame(p,K,RED); navy_foot(p,K)
    def kraj(q,u,at):
        a=at(.95,4.05) if K=="914" else (at(2.3,5.4) if K=="814" else at(1.0,4.1)); D=np.hypot((u-a-.22),z-1.42); m=q&(D<.225); p.put(m,(40,110,190)); p.put(m&(np.abs(u-a-.22)<.05),(236,190,40)); p.put(m&(np.abs(z-1.45)<.05),(206,50,44)); p.put(m&(np.abs(u-a-.25)<.03)&(z<1.45),(206,50,44)); MK.text(p,q,u,z,a+.54,1.31,.28,"Pardubický kraj",(56,56,64),width=2.5)
    words(p,K,kraj); return dict(roof=NAVY,hood=NAVY,panel=(206,210,214),low=NAVY,door=PK_DOOR,logo=NAVY,light=0,soot=.2,number=NAVY)
def vysocina(p,K):                                                  # "814 041 obr.01, 02, 03": the same with light green, the region's sign on the side
    x,z=p.x,p.z; p.put(z<5,WHITE); p.put(p.flank&(z>2.965)&(z<3.08),VG); frame(p,K,VG); navy_foot(p,K)
    def kraj(q,u,at):
        a=at(3.66,5.11) if K=="814" else at(1.6,3.05); m=q&(z>1.14)&(z<1.64); p.put(m&(u>a)&(u<a+1.45),(30,70,160)); g=m&(u>a)&(u<a+.48); p.put(g,VG); [p.put(g&(np.abs((z-1.39-e*.10)-(u-a-.24)*.35)<.045)&(np.abs(u-a-.24)<.15),(236,240,238)) for e in (-1,1)]
        MK.text(p,q,u,z,a+.56,1.34,.14,"Kraj Vysočina",(236,240,242),width=.84); p.put(m&(np.abs(z-1.56-(u-a-1.0)*.12)<.022)&(np.abs(u-a-1.0)<.18),VG); MK.text(p,q,u,z,a+.68,1.21,.07,"VEŘEJNÁ DOPRAVA",(190,206,230),width=.70)
    words(p,K,kraj); return dict(roof=NAVY,hood=NAVY,panel=(212,216,218),low=NAVY,door=VG,logo=NAVY,light=0,soot=.2,number=NAVY)
def arcs(p,q,u,z,c,z0,w,h):
    """Plzeň's three hills: yellow above, green, white below, their crests moved to the left and right"""
    for dx,dy,k,col in ((.06,.10,1.0,(226,176,44)),(.16,.0,1.12,(44,140,84)),(-.14,-.16,.9,(228,232,236))):
        t=(u-c-dx*w)/(w/2*k); y=z0+h*(.90+dy*1.1)-h*.85*t*t; th=.030+.045*np.clip(1-t*t,0,1)*h/.5; p.put(q&(np.abs(t)<1)&(np.abs(z-y)<th)&(z>z0),col)
def plzensky(p,K):                                                  # "Poběžovice nádraží 2024 (3), (5)", "Nádraží Nemilkov 2023-07-30": blue, white under the roof and round the face, yellow doors, the hills and the region's name
    x,z=p.x,p.z; p.put(z<5,PL_BLUE); p.put(p.flank&(z>2.93)&(z<3.10),PL_WHITE)
    if K!="014": p.put(((~p.flank)|(x>12.96+.14*np.clip((3.0-z)/1.5,0,1)))&(z>FOOT),PL_WHITE)
    p.put(p.flank&(z<FOOT)&(x<12.1),SKIRT); W_=(228,232,236)
    for q,u,at,left in sides(p,K):
        if K=="814": a=at(8.2,10.2); arcs(p,q,u,z,at(3.2,6.4)+1.6,1.10,3.0,.78)
        else: a=at(9.9,11.9) if K=="914" else at(8.2,10.2); q2=q&(z<1.88); arcs(p,q2,u,z,at(.6,3.2)+1.3+(1.0 if not left else -1.0)*0,1.10,2.9,.78)
        MK.text(p,q,u,z,a,1.17,.21,"PLZEŇSKÝ KRAJ",W_,width=1.95,bold=.012); arcs(p,q,u,z,a+.98,1.44,1.25,.33)
    return dict(roof=(150,160,176),hood=(36,96,176),edge=PL_WHITE,panel=(22,60,140),low=(30,78,156),door=PL_DOOR,frame=(206,210,212),light=.05,number=NAVY,soot=.25,two=NAVY,face="plzen")
def pid(p,K):                                                       # 814 139, bmhd.cz 7 July 2025: grey, a red block beside each door, dark doors, red right part of the face
    x,z=p.x,p.z; p.put(z<5,PID_GREY); B=((8.0,11.1),(1.3,3.9)) if K=="814" else (((7.9,10.6),(3.2,5.9)) if K=="914" else ((7.9,10.6),(3.0,5.8)))
    for a,b in B: p.put(p.flank&(x>a)&(x<b)&(z<3.22),RED)
    p.put(p.flank&(z>1.92)&(z<2.86)&(x<11.95)&(x>.2),PIDBLACK); p.put(p.flank&(z>1.55)&(z<1.95)&(x>4.1)&(x<9.6),PIDBLACK) if K!="814" and 0 else None
    if K!="014": f=~p.flank; p.put(f&(p.y*1>.10)&(z<1.99),RED)
    for q,u,at,left in sides(p,K): MK.text(p,q,u,z,at(1.5,2.3) if K!="814" else at(5.5,6.4),1.30,.38,"pid",RED,width=.78,bold=.045)
    return dict(roof=PID_ROOF,hood=PID_GREY,panel=PID_GREY,low=(84,88,92),door=PIDBLACK,logo=(226,228,230),light=.2,soot=.35,two=(226,228,230),face="pid")
def gwtr(p,K):                                                      # 914 501 at Královec, "Wagon motorowy GW Train Regio - 28.04.2026": orange, dark green cab and corners fading into light green, light green doors, green panel
    x,z=p.x,p.z; p.put(z<5,GWO); Z=[.8,1.22,1.28,1.4,1.6,1.9,2.4,3.1]; e=np.interp(z,Z,[14,13.0,12.2,11.3,10.5,9.95,9.5,9.2]); d=np.interp(z,Z,[14,14,13.4,12.5,11.4,10.8,10.5,10.4])
    if K=="814": e,d=e+.7*(z>1.3),d+.5*(z>1.3)
    lime=(96,172,56); a,b=(3.45,2.1) if K=="914" else (2.1,1.25); f1=np.hypot(x/a,(3.05-z)/1.55); f2=np.hypot(x/b,(3.05-z)/1.12); p.put(p.flank&(f1<1),lime); p.put(p.flank&(f2<1),GWG)
    p.put((x>e)&p.flank,lime); p.put((x>d)&p.flank,GWG); f=~p.flank; p.put(f&(z>1.22),lime); p.put(f&(z>1.37),GWG); W_=(230,234,232)
    for q,u,at,left in sides(p,K):
        c=at(9.8,12.1) if K=="914" else at(8.6,10.9); MK.text(p,q,u,z,c,1.50,.34,"GW",W_,width=.66,slant=.2,bold=.05); MK.text(p,q,u,z,c+.86,1.50,.34,"TRAIN",W_,width=1.42,slant=.2,bold=.045); MK.text(p,q,u,z,c,1.22,.12,"ČLEN SKUPINY JIHOTRANS",W_,width=2.25)
        if K=="914":
            for a in (5.86,7.85): MK.digit(p,q,u,z,at(a-.1,a+.1)+.1,2,W_,2.02,2.26); p.put(q&(np.abs(u-at(a-.1,a+.1)-.1)<.06)&(z>1.62)&(z<1.94),W_)
    return dict(roof=(164,168,168),hood=(150,156,156),panel=(18,74,46),low=GWO,door=(104,178,52) if K=="914" else (70,146,54),face="gw",lip=GWO,light=.12,number=W_)
LIVERIES=dict(zlutozelena=konting,najbrt2=najbrt2,plzenskykraj=plzensky,pardubickykraj=pardubicky,vysocina=vysocina,pidsedocervena=pid,ropmoravskoslezsko=rop,loutky=loutky,hereret=hereret,oranzovozelena=gwtr)
O=dict(V); CAR=["814",False]

def paint(p):
    K,tail=CAR; x,z,ay=p.x,p.z,p.ay; flank=p.flank; f=(~flank)&(x>12); p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,K)); roof=O["roof"]
    p.put((z>3.08)|(z>3.05)&~flank,roof)
    if K!="014":
        h=O["hood"]
        if h: p.put((z>3.0)&(x>12.55),h)
        if O["cab"]: p.put((z>2.7)&(x>12.05)&(z<3.2),O["cab"])
        p.put((x>12.05)&(z<FOOT),O["low"]); p.put(f&(z<FOOT+.04),O["low"]); O.get("edge") and p.put(f&(z>3.0)&(ay>1.18-.9*(z-3.0)),O["edge"])
    for s in (1,-1):
        q=p.side(s)
        def win(a,b,lo=2.0,hi=2.74,bar=True):
            p.win(q,x,a+.05,b-.05,lo,hi,.07,frame=.055,fcol=O["frame"])
            if bar: h=lo+(hi-lo)*.47 if lo>1.7 else 2.14; p.put(q&rr(x,z,a+.07,b-.07,h,h+.05,.01),O["frame"],.4)
        def door(a,b,lo,hi,gl,leaves):
            m=q&(x>a)&(x<b)&(z>lo)&(z<hi)
            if O["door"]: p.put(m,O["door"],.4)
            elif O.get("doorlow"): p.put(m&~((p.c[...,1]>p.c[...,0]*1.5)|(z<1.0)&(leaves>1)),Y1,.4)
            p.seam(q&((np.abs(x-a)<.022)|(np.abs(x-b)<.022))&(z<hi),.4); w=(b-a)/leaves
            for k in range(leaves): c=a+w*(k+.5); p.win(q,x,c-.20,c+.20,gl[0],gl[1],.08,frame=.03)
            if leaves>1: p.seam(q&(np.abs(x-(a+b)/2)<.02)&(z<hi)&(z>lo),.3)
        if K=="814":
            for k,(a,b) in enumerate(W814): win(a,b,bar=k>0)
            win(*SMALL,bar=False); door(*DI,.67,2.92,(1.57,2.66),1); door(*DO,.67,2.92,(1.57,2.66),1)
        else:
            H,Lw,D=(HIGH914,LOW914,D914) if K=="914" else (HIGH014,LOW014,D014[s])
            for a,b in H[s]: win(a,b,bar=b-a>1)
            for n_,(a,b) in enumerate(Lw[s]): win(a,b,1.48,2.60,bar=a>7 or K=="014")
            door(*D,.47,2.73,(1.42,2.56),2)
        if K!="014": p.win(q,x,12.22,12.80,1.97,2.84,.16,frame=.045,fcol=BLACK,lit=False); p.seam(q&(np.abs(x-12.04)<.02),.45)
        p.put(q&(z>FOOT+.01)&(z<FOOT+.09)&(x<12)&(noise(x,z,.10,11)>.68),(110,114,122))
        p.seam(q&(np.abs(z-FOOT)<.012)&(x<12)&(x>1.25),.6)
    p.seam(flank&(np.abs(z-3.09)<.015),.6); O.get("two") and two(p,K,O["two"])
    if K!="014":
        lo,hi=2.05,3.05; hw=np.interp(z,[lo,hi],[1.30,1.22]); rad=.14; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(lo+rad-z,z-hi+rad),0); ws=(p.nx>.22)&(x>12.6)&(z>lo)&(z<hi)&(cx*cx+cz*cz<rad*rad); yy=p.y
        p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>lo+.06)&(z<hi-.06); p.put(g,(62,74,86),.06); p.put(g&(z>2.62),(150,148,140),.25); p.put(g&(z<2.24),(70,74,80),.4); p.put(ws&(np.abs(yy-.1-(z-lo)*1.6)<.03)&(z<2.35),(16,16,18))
        b=f&(z<2.0)&(z>1.42)&(ay<np.interp(z,[1.42,1.52,2.0],[1.04,1.14,1.20])); p.put(b,O["panel"],.3); p.seam(f&(np.abs(z-2.01)<.02)&(ay<1.2),.45)
        for Y,r in ((1.84,.10),(1.58,.085)): D=np.hypot(ay-.97,z-Y); p.put(f&(D<r+.03),(36,38,42),.3); up=Y>1.7; p.put(f&(D<r),((226,52,44) if up else (200,200,196)) if tail else (246,240,214),.1)
        p.k[f&(np.hypot(ay-.97,z-1.80)<.19)]=(0,0,1); p.k[(p.nx>.1)&(p.nx<=.84)&(ay>1.12)&(np.abs(z-1.8)<.12)&(x>12.6)]=(0,0,.5)
        k=O.get("face"); n={"814_0":"041-0","814_2":"212-2","814_5":"501-3"}[FAM.split("/")[1]]
        if k=="regionova": MK.text(p,f,yy,z,-.52,1.66,.15,"regio",(58,66,110),width=.44,slant=.15,bold=.012); MK.text(p,f,yy,z,-.05,1.66,.15,"nova",(206,120,30),width=.36,slant=.15,bold=.012); cdlogo(p,f,yy,z,.40,1.66,.12,(58,66,110))
        elif k=="gw": MK.text(p,f,yy,z,-.56,1.60,.22,"GW",(230,234,232),width=.32,slant=.2,bold=.02); MK.text(p,f,yy,z,-.12,1.60,.22,"TRAIN",(230,234,232),width=.66,slant=.2,bold=.02)
        elif k=="plzen": MK.text(p,f,yy,z,-.42,1.58,.13,"PLZEŇSKÝ KRAJ",(230,234,238),width=.84); arcs(p,f,yy,z,.02,1.74,.62,.15)
        elif k=="pid": p.put(b&(yy>.10),RED); cdlogo(p,f,yy,z,.26,1.60,.22,(236,238,240)); MK.text(p,f,yy,z,-.56,1.58,.28,"pid",RED,width=.42,bold=.03)
        else: cdlogo(p,f,yy,z,-.24,1.60,.27,O["logo"])
        MK.text(p,f,yy,z,-1.20,1.18,.13,K+" "+n,O["number"],width=.76)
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

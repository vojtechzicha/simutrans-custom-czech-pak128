# The ČSD M 152.0 family: 810, 809, their trailers 010 / 012 / 011, the rebuilt 811 and 816 and the Slovak 811 "Mandarinka",
# of ČD, GW Train Regio, KŽC, AŽD Praha, Railway Capital and Gepard Express.
# One body, 12.9 m, 13.97 m over the buffers, two axles 8 m apart; the trailer has the same end faces without plough and roof lamp.
# The side is solved from ten pairs of features on "811 444 Stachovice" (1 px), heights from the side drawing on vagonweb.cz
# (10 px = 1 m), the face from "810 578 5 in Lichkov", the roof from above on "Ostrava, 811 444-9" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

L=13.97; MID=L/2; H=6.45                                            # H = nose to middle
NZ=[.60,.88,1.86,1.93,2.92,2.97,3.20,3.34,3.41,3.44,3.45]; NB=[.03,0,0,.03,.14,.04,.05,.07,.09,.12,.17]
def nose(z): return float(np.interp(z,NZ,NB))
SEC=section([(.64,1.50),(.95,1.53),(1.9,1.53),(2.5,1.515),(3.00,1.47)],3.45,2.25)
def front(z): return MID+H-nose(z),.24,3.4,.06
def rear(z): return MID-H+nose(z),.24,3.4,.06
def taper(x): return 1-.045*np.clip((np.abs(x-MID)-5.65)/.8,0,1)     # the cabs are a little narrower
DOOR=(4.74,5.65); WINS=((3.15,4.47),(1.62,2.94),(.11,1.43)); SPLIT=1.82

CHERRY=(124,18,28); CREAM=(210,196,150); ROOFG=(128,130,128); BEAM=(66,68,70); SIGNAL=(216,156,26); FRAME=(146,152,156); ODS_B=(28,52,116); ODS_G=(194,198,200); ODS_Y=(226,172,26)
PIDB=(16,72,150); PIDR=(188,26,34); ORG=(216,78,18); GWG=(20,104,58); GWL=(84,172,66); GWO=(216,82,22); AZB=(20,36,112); AZY=(224,172,28); CRIM=(150,22,44); ZN_R=(190,50,22); GWY=(226,184,20)
V=dict(roof=ROOFG,visor=None,plough=BEAM,lip=YEL,skirt=BEAM,frame=FRAME,door=None,step=YEL,ac=None,box=(176,178,176),light=.10,stripes=None,house=None)

def both(p,f):
    """for a design that reads the same from both sides"""
    for s in (1,-1): f(p.side(s),p.seen+(MID if s==1 else -MID))
def body(p,up,lo,line=None,split=SPLIT,lw=.10):
    p.put(p.z<5,up); p.put(p.z<split,lo)
    if line: p.put((p.z<split)&(p.z>split-lw),line)
# the words measured on "811 444 Stachovice (cropped)", "Jindřichův Hradec, nádraží, 809.179", "810 543 Trutnov", "GW816 004 Vimperk", "Hvozdnický expres - 810.623-9", "2025 Hvozdnicky Express"
def cd_logo(p,col,x=-2.94,word=True,h=.33,z0=1.24):
    both(p,lambda q,v:(cdlogo(p,q,v,p.z,x,z0,h,col),word and (MK.text(p,q,v,p.z,x+1.75*h+.07,z0+.06,h*.72,"České dráhy",col,width=1.32,bold=.012),p.word(q,v,x+1.75*h+.08,x+1.75*h+.85,z0-.05,z0+.01,col,size=.04,much=.5))))
def gwt(p,q,v,a,z0,w,col):
    """GWTRAIN, a seventh as high as long"""
    h=w/7; MK.text(p,q,v,p.z,a,z0,h*.86,"GW",col,width=w*.27,slant=.2,bold=.05*w/3); MK.text(p,q,v,p.z,a+w*.30,z0,h,"TRAIN",col,width=w*.66,slant=.2,bold=.05*w/3)
def plate(p,x=-.30,z0=1.05,t="809 179-5"): both(p,lambda q,v:(p.put(q&rr(v,p.z,x-.35,x+.35,z0,z0+.17,.02),(170,26,30)),MK.text(p,q,v,p.z,x-.30,z0+.04,.09,t,(226,214,196),width=.60)))
def najbrt1(p,d): body(p,SKY,WHITE,NAVY); cd_logo(p,NAVY); plate(p); return dict(door=TBLUE,house=WHITE,logo=NAVY)            # 810 578, 810 493
def najbrt2(p,d): body(p,SKY,WHITE,NAVY); p.put(p.z>2.95,WHITE); cd_logo(p,NAVY); plate(p); return dict(roof=NAVY,plough=NAVY,skirt=NAVY,door=TBLUE,house=WHITE,light=0,logo=NAVY)
def msk(p,d):                                                       # 811 444: Najbrt 2 with the rings of the kraj
    o=najbrt2(p,d)
    GY_,RE,BL=(176,182,186),(196,34,40),(30,64,140)
    def rings(q,v):
        for x,c in ((-4.38,GY_),(-4.14,GY_),(-3.86,GY_),(-3.62,GY_),(-.78,GY_),(-.54,GY_),(-.26,RE),(-.02,RE),(1.62,BL),(1.86,BL),(2.14,RE),(2.38,RE),(2.95,GY_),(3.19,GY_),(3.47,GY_),(3.71,GY_)): p.put(q&(np.abs(np.hypot(v-x,p.z-1.38)-.10)<.032),c)
        p.put(q&(np.hypot(v-.72,p.z-1.36)<.17),RE); p.put(q&(np.hypot(v-.80,p.z-1.42)<.12),BL); p.word(q,v,.98,1.42,1.28,1.44,(150,156,160),size=.05)
    both(p,rings); return {**o,"ac":NAVY}
def cream(p,d,band=CREAM,doors=False):                              # Náchod, Zlín: cherry red, one band under the windows and round the faces
    p.put(p.z<5,CHERRY); b=(p.z<SPLIT-.02)&(p.z>1.14); p.put(b&(doors|(d<DOOR[0])|(d>DOOR[1])),band); cd_logo(p,(50,22,24),-3.42,False,.40,1.30); plate(p); return dict(roof=(150,152,149),door=CHERRY if not doors else None,plough=CHERRY,skirt=CHERRY,house=band,frame=(132,120,116),light=.16,logo=(60,24,24))
def unifik(p,d): return cream(p,d,(226,160,26),True)                # trainphotosczech 2021, 810 675: yellow right across the doors
def ods(p,d):                                                       # 810.565 Náchod, 810 667: pale grey, blue trapezium round the windows, yellow faces running to a point under the cab window
    z=p.z; p.put(z<5,ODS_G); p.put(p.flank&(z<2.97)&(z>SPLIT)&(d<5.75-.55*(2.97-z)*0-.5*(z-SPLIT)*0),ODS_B); p.put(p.flank&(z<2.97)&(z>1.0)&(d<DOOR[1]+.02)&(d>DOOR[0]-.02-.55*(z-1.0)*(z<SPLIT))&(d>DOOR[0]-.02),ODS_B); p.put(p.flank&(z<1.22)&(d<DOOR[1]+.02),ODS_G)
    f=~p.flank; p.put(f&(z<1.90)&(z>1.10),ODS_Y); p.put(p.flank&(d>5.78)&(z<1.90+(d-5.78)*1.9)&(z>1.10)&(z<2.9),ODS_Y); p.put(z<.98,ODS_B); cd_logo(p,ODS_B,-.35,False,.36,1.28); return dict(roof=(150,153,154),visor=ODS_G,plough=ODS_B,skirt=ODS_B,door=ODS_B,house=ODS_Y,light=.16,logo=ODS_B)
def half(p,d,lo=CHERRY): body(p,CREAM,lo); return dict(roof=(104,106,103),visor=CREAM,plough=lo,skirt=lo,house=lo,frame=(96,92,86),light=.04)
def polomaceny(p,d): o=half(p,d,(150,20,26)); both(p,lambda q,v:MK.text(p,q,v,p.z,-.55,1.30,.17,"M 152.0",SIGNAL,width=1.05,bold=.012)); return o                       # M 152 0002
def kzc(p,d): return {**polomaceny(p,d),"visor":(84,86,80),"emblem":SIGNAL}
def kzc_grey(p,d): return {**polomaceny(p,d),"plough":(112,114,114),"skirt":(112,114,114),"emblem":SIGNAL}
def kzc_line(p,d): o=polomaceny(p,d); p.put((p.z>1.40)&(p.z<1.70)&((~p.flank)|(d>DOOR[1])),SIGNAL); return {**o,"house":SIGNAL}
def rcas(p,d): o=half(p,d,(140,20,26)); both(p,lambda q,v:(MK.text(p,q,v,p.z,-3.9,1.34,.28,"R|C",WHITE,width=.62,slant=.2,bold=.04),MK.text(p,q,v,p.z,3.3,1.34,.28,"R|C",WHITE,width=.62,slant=.2,bold=.04))); plate(p,-.9,1.20,"810 623-6"); return {**o,"emblem":WHITE,"word":(("R|C",-.17,1.44,.19,.40,WHITE),)}          # Opava východ, Hvozdnický expres
def gepard(p,d): o=half(p,d,(140,20,26)); both(p,lambda q,v:p.put(q&rr(v,p.z,-1.6,-1.1,1.30,1.60,.02),(226,226,222))); plate(p,-.1,1.20,"810 405-1"); return {**o,"word":(("gepard",-.30,1.44,.17,.60,WHITE),("express",-.30,1.22,.17,.60,SIGNAL),("M 152 0405",-1.22,1.20,.11,.62,(226,214,196)))}
def znojmo(p,d):                                                    # 810.433, lokomotivy.net 14 March 2000: cream above, orange red below, chequered towards the cabs, striped plough
    z=p.z; body(p,CREAM,ZN_R); p.put(p.flank&(z>2.88),ZN_R); q=(z<1.80)&(z>1.32); ch=q&((~p.flank)&(p.ay>.35)|(d>1.9)); u=np.where(p.flank,d,p.ay); p.put(ch&((np.floor(u/.19)+np.floor(z/.16))%2==0),CREAM); both(p,lambda s,v:p.put(s&(np.abs(v)<.3)&(z>1.0)&(z<1.18),(230,214,170)))
    return dict(roof=(170,172,170),visor=ZN_R,plough=ZN_R,skirt=ZN_R,lip=ZN_R,house=None,stripes=CREAM,light=.16,logo=(40,26,24))
def visnova(p,d):                                                   # 810 233: cherry red all over, yellow rectangles between the lamps
    p.put(p.z<5,CHERRY); p.put((~p.flank)&(p.z>1.30)&(p.z<1.78)&(p.ay<1.25),SIGNAL); cd_logo(p,(226,214,186),-3.42,False,.40,1.30); return dict(roof=(140,142,139),door=CHERRY,plough=CHERRY,skirt=CHERRY,house=SIGNAL,frame=(132,120,116),light=.12,logo=(60,24,24))
def campaign(p,d):                                                  # 810 674 in 2009: orange with yellow flowers, the plough red
    z=p.z; p.put(z<5,ORG); rng=np.random.default_rng(5)
    def flowers(q,v):
        for k in range(26):
            x=rng.uniform(-6.2,6.2); y=rng.choice([1.2,1.45,1.66,2.9]) ; r=rng.uniform(.11,.20); a=np.arctan2(z-y,v-x); D=np.hypot(v-x,z-y); p.put(q&(D<r*(.72+.28*np.cos(a*8))),(236,200,34)); p.put(q&(D<r*.3),(240,232,200))
        p.word(q,v,-3.6,-1.6,1.36,1.72,(238,232,224),size=.15,much=.40); p.put(q&rr(v,z,.9,1.5,1.05,1.72,.2),(196,186,170)); p.put(q&rr(v,z,-4.5,-3.9,1.05,1.75,.2),(206,170,150)); p.put(q&(z<1.02),(150,26,26))
    both(p,flowers); f=~p.flank
    for x,y,r in ((.1,1.3,.12),(-.45,1.66,.10),(.5,1.72,.10)): a=np.arctan2(z-y,p.y-x); D=np.hypot(p.y-x,z-y); p.put(f&(D<r*(.72+.28*np.cos(a*8))),(236,200,34))
    return dict(roof=(150,142,126),door=(196,62,18),plough=(168,28,26),skirt=(150,36,26),house=(224,92,30),frame=(120,60,34),light=.12,logo=WHITE)
def pardubicky(p,d):                                                # 810 245 Ústí nad Orlicí 2022: white, red roof line and screen frame, yellow doors
    z=p.z; p.put(z<5,WHITE); p.put(p.flank&(z>2.90)&(z<3.05),RED); p.put((z<SPLIT)&(z>SPLIT-.07)&p.flank,NAVY); p.put(p.flank&(z<1.0),NAVY); f=(~p.flank)|(d>6.15); p.put(f&(z>1.84)&(z<2.99),RED); cd_logo(p,NAVY); both(p,lambda q,v:p.put(q&(np.hypot(v-.5,z-1.38)<.14),(196,40,40)))
    return dict(roof=NAVY,plough=NAVY,skirt=NAVY,door=PK_DOOR,house=WHITE,light=0,logo=NAVY)
def pid(p,d): z=p.z; p.put(z<5,PIDB); p.put(z<1.76,(206,210,212)); p.put(z<1.02,PIDR); cd_logo(p,PIDB); return dict(roof=PIDB,plough=PIDR,skirt=PIDR,door=PIDR,house=(206,210,212),light=0,logo=PIDB)
def gwtr(p,d):                                                      # 810 492, 810 543 Trutnov, 816 004: green cabs with a lime edge, orange between them, big white lettering
    z=p.z; p.put(z<5,GWO); w=d>4.62-1.0*(z-1.25); p.put(w&(z>1.24),GWL); p.put((d>4.86-1.0*(z-1.25))&(z>1.42),GWG); p.put(~p.flank&(z>1.42),GWG); both(p,lambda q,v:gwt(p,q,v,-2.95,1.03,5.75,(226,230,228)))
    return dict(roof=(142,146,144),visor=GWG,plough=GWO,skirt=GWO,door="as",house=GWG,lip=GWO,word=(("GWTRAIN",-.60,1.44,.20,1.20,(226,230,228)),),light=.12,ac=(150,160,150),box=(196,198,196))
def gwyellow(p,d): p.put(p.z<5,GWY); p.put(p.flank&(p.z>1.88)&(p.z<2.87)&(d<4.56),(26,26,28)); p.put(p.z<.98,(40,40,42)); both(p,lambda q,v:gwt(p,q,v,-2.0,1.14,4.0,(28,28,30))); return dict(roof=(134,136,134),visor=(28,28,30),plough=GWY,skirt=(44,44,46),house=GWY,word=(("GWTRAIN",-.60,1.44,.20,1.20,(28,28,30)),),frame=(40,40,42),light=.1)
def blonski(p,d): z=p.z; body(p,CRIM,(200,202,200)); p.put(z<1.02,(118,122,124)); return dict(roof=(146,148,147),plough=(118,122,124),skirt=(118,122,124),house=(200,202,200),frame=(120,108,110),lip=(190,160,60),light=.16)
def azd(p,d):                                                       # 810 435 Lovosice 2019, 810 141 Bříza 2023
    z=p.z; body(p,AZY,AZB); f=~p.flank; p.put(f&(z>2.97),AZB); p.put(f&(p.ay>.55)&(p.ay<1.5)&(np.abs(np.mod(z-1.30,.17)-.08)<.035)&(z<1.80)&(z>1.24),AZY); W_=(226,230,234)
    def words(q,v):                                                 # "05.07.19 Lovosice 810435", "Dětenice"
        MK.text(p,q,v,z,-2.9,1.34,.17,"AŽD - BEZPEČNĚ K CÍLI",W_,width=2.55,bold=.012); MK.text(p,q,v,z,.95,1.30,.30,"Švestková dráha",W_,width=2.3,slant=.2); p.put(q&rr(v,z,-.2,.5,1.34,1.50,.02),(30,40,140))
        for a in (-5.95,5.95): p.put(q&(np.abs(v-a)<.28)&(np.abs(np.mod(z-1.30,.17)-.08)<.035)&(z<1.80)&(z>1.24),AZY)
        for c in (-5.2,5.2): e=q&(np.abs(v-c)<.15)&(np.abs(z-1.62)<.17); p.put(e&~((np.abs(v-c)<.125)&(np.abs(z-1.62)<.145)),W_); MK.digit(p,q,v,z,c,2,W_,1.52,1.73)
    both(p,words)
    return dict(roof=(118,120,120),visor=AZB,plough=AZB,skirt=AZB,door=AZB,house=AZB,frame=(100,98,80),stripes=AZY,emblem=AZY,light=.06)
def mandarinka(p,d):                                                # RCAS 811 020, Litvínov and Moldava: orange, a white band with a V on the faces, grey foot
    z=p.z; O_=(214,84,16); p.put(z<5,O_); W=(208,210,206); hi=np.where(d>DOOR[0],1.58,1.40); p.put(p.flank&(z<hi)&(z>hi-.26),W); p.put(p.flank&(z<1.02),(150,154,154)); f=~p.flank; v=1.66-.55*np.clip((.62-p.ay)/.62,0,1); p.put(f&(z<v)&(z>v-.24),W); p.put(f&(z<1.0),(150,154,154))
    return dict(roof=(170,172,168),plough=(150,154,154),skirt=(150,154,154),house=(40,40,42),stripes=(40,40,42),emblem=(228,196,40),lip=(150,154,154),frame=(60,58,56),light=.16,new=True)
def mand_blonski(p,d): o=blonski(p,d); return {**o,"house":(40,40,42),"stripes":(206,170,40),"new":True}

LIVERIES={"ceske-drahy/809":dict(najbrt1=najbrt1,najbrt2=najbrt2,cervenokremova=cream,cervenozluta=unifik,ods=ods,polomaceny=polomaceny,oranzovakampan=campaign),
          "ceske-drahy/810":dict(najbrt1=najbrt1,najbrt2=najbrt2,cervenokremova=cream,pardubickykraj=pardubicky,pidcervenomodrobila=pid,ods=ods,polomaceny=polomaceny,cervenozluta=unifik,znojmoretz=znojmo,visnova=visnova,oranzovakampan=campaign),
          "ceske-drahy/811":dict(najbrt2=msk),"gw-train-regio/810":dict(oranzovozelena=gwtr,zlutocerna=gwyellow,blonski=blonski),"kzc/809":dict(najbrt1=lambda p,d:{**najbrt1(p,d),"logo":None}),
          "kzc/810":dict(polomaceny=kzc,polomacenysedy=kzc_grey,polomacenyzlutypruh=kzc_line),"azd-praha/810":dict(modrozluta=azd),"gepard-express/810":dict(polomacenygepard=gepard),
          "railway-capital/810":dict(polomacenyrc=rcas),"railway-capital/811":dict(oranzova=mandarinka,blonski=mand_blonski)}
O=dict(V); KIND=["car"]

def paint(p):
    d=np.abs(p.x-MID); z=p.z; p.put(z>0,WHITE); O.update(LIVERIES[FAM][LIV](p,d)); roof=O["roof"]; flank=p.flank; f=~flank; e=np.where(p.nx>0,1,-1); yy=p.y*e; ay=p.ay; trailer=KIND[0]=="trailer"; new=O.get("new")
    vis=O["visor"] or (SKY if LIV=="najbrt1" else None)
    shade=(z>3.05)|(z>3.0)&flank; p.put(shade,roof); fore=(z>2.965)&(d>H-.20)                              # the visor is the end of the roof
    if LIV=="najbrt2": vis=NAVY
    if vis is None and LIV in("cervenokremova","cervenozluta","visnova","oranzovakampan","blonski","oranzova","pardubickykraj","pidcervenomodrobila"): vis=dict(pardubickykraj=NAVY,pidcervenomodrobila=PIDB,blonski=CRIM,oranzova=(214,84,16),oranzovakampan=ORG).get(LIV,CHERRY)
    if vis: p.put(fore|((z>2.97)&(d>H-.30)),vis)
    for s in (1,-1):
        q=p.side(s); dr=q&(d>DOOR[0])&(d<DOOR[1])&(z>.68)&(z<2.93)
        if O["door"] and O["door"]!="as": p.put(dr,O["door"],.4)
        fr=O["frame"]
        for a,b in WINS: p.win(q,d,a+.05,b-.05,2.01,2.74,.07,frame=.055,fcol=fr); m=q&rr(d,z,a+.07,b-.07,2.45,2.50,.01); p.put(m,fr,.4)
        p.win(q,d,4.98,5.41,1.97,2.76,.11,frame=.035,fcol=BLACK,lit=not trailer); p.win(q,d,5.92,6.25,1.97,2.80,.05,frame=.04,fcol=BLACK,lit=False)
        for a in DOOR: p.seam(q&(np.abs(d-a)<.022)&(z<2.95),.4)
        p.put(q&(np.abs(d-5.76)<.022)&(z>1.0)&(z<1.9),(196,198,198),.3); p.put(q&(np.abs(d-4.90)<.05)&(z>1.10)&(z<1.50),(190,194,196) if O["door"] in (TBLUE,CHERRY,AZB) else (60,62,66))
        if FAM.startswith("ceske") and LIV in("najbrt1","najbrt2","cervenokremova","cervenozluta","visnova"):                     # the 2 in its frame, signs under it
            for c in (MID-5.2,-MID+5.2) if 0 else (-5.2,5.2): v=p.seen+(MID if s==1 else -MID); e=q&(np.abs(v-c)<.15)&(np.abs(z-1.62)<.17); p.put(e&~((np.abs(v-c)<.125)&(np.abs(z-1.62)<.145)),(214,218,222)); MK.digit(p,q,v,z,c,2,(214,218,222),1.52,1.73); [p.put(q&(np.abs(v-c-x)<.055)&(np.abs(z-h)<.05),(190,196,204)) for x in (-.075,.075) for h in (1.36,1.22)]
        p.put(q&(z>.92)&(z<1.0)&(d<4.6)&(noise(d,z,.10,11)>.66),(120,122,126) if O["skirt"]!=NAVY else (60,70,100))
    p.seam(flank&(np.abs(z-3.0)<.02),.55)
    # the face
    scr=f&(z>1.93)&(z<2.93); w=(ay>.055)&(ay<1.33); rad=.10; m=scr&rr(ay,z,.05,1.36,1.94,2.91,.14); p.put(m,BLACK,.3); g=f&rr(ay,z,.10,1.30,2.00,2.85,.10); p.glass(g,False,(58,68,78)); p.put(g&(z>2.58)&(yy>0),(150,146,128),.3); p.put(g&(z<2.16),(44,48,52),.3)
    for s in (-1,1): p.put(g&(np.abs(yy-s*.66-.35*(2.85-z))<.018)&(z>2.25),(20,20,22))
    if not trailer: o=f&(np.hypot(ay/1.75,z-3.19)<.13); p.put(o,(30,32,34),.3); p.put(f&(np.hypot(ay,z-3.19)<.075),(214,212,200),.1)
    hs=O["house"]
    if hs: p.put(f&rr(ay,z,.66,1.26,1.38,1.72,.05 if not new else .16),hs); p.seam(f&rr(ay,z,.66,1.26,1.36,1.38,.01),.6)
    for y,c1,c2 in ((.83,(246,240,212),(70,72,74)),(1.10,(206,206,200),(226,52,44))): D=np.hypot(ay-y,z-1.55); p.put(f&(D<.125),(26,27,30),.3); p.put(p.fr&(D<.088),c1,.1); p.put(p.re&(D<.088),c2,.1)
    D=np.hypot(ay-.97,z-1.55)                                            # a trailer shows its tail lamps only; from the side a lamp is the edge of its housing
    for end,key in ((p.nx>.1,(0,0,1)),(p.nx<-.1,(1,0,1))):
        if trailer and key[0]==0: continue
        p.k[end&(ay>1.22)&(np.abs(z-1.55)<.13)]=np.array(key)*.55; p.k[end&(np.abs(p.nx)>.30)&(D<.17)]=key
    if O.get("logo"): cdlogo(p,f,yy,z,-.24,1.42,.27,O["logo"])
    for t,a,z0,h,w_,c in O.get("word") or (): MK.text(p,f,yy,z,a,z0,h,t,c,width=w_,slant=.15 if t in("R|C","GWTRAIN") else 0,bold=.02)
    if O.get("emblem") and not O.get("word"): p.put(f&rr(yy,z,-.42,.42,1.38,1.64,.06)&(noise(p.y,z,.11,7)>.36),O["emblem"])
    if O.get("emblem2"): p.put(f&rr(yy,z,-.42,.42,1.20,1.36,.06)&(noise(p.y,z,.09,8)>.40),O["emblem2"])
    LIV!="polomacenygepard" and MK.text(p,f,yy,z,-1.20,1.17,.11,{"809":"809 179-5","811":"811 444-9"}.get(FAM.split("/")[1],"810 578-5"),(44,48,60) if sum(O["plough"])<200 and O["house"] in (WHITE,ODS_Y) else (214,204,180),width=.60); p.put(f&(z<.95),O["plough"])
    # ribs along the roof
    rib=z>3.06; p.c[rib&(np.abs(np.mod(p.y+.13,.26)-.13)<.028)]*=.72
    p.weather(3.02,light=O["light"],soot=[(MID-1.9,-.2,1.5,.6,.45),(MID+4.2,.3,1.0,.5,.25)],ends=(MID-H+.5,MID+H-.5))
def cut(x,y,z): d=np.abs(x-MID); return (z<.885)&~((d>DOOR[0]-.02)&(d<DOOR[1]+.02)&(np.abs(y)>1.3))
def apron(e):
    """the plough with its yellow edge"""
    N=70; z=np.linspace(.20,.92,N); w=np.interp(z,[.20,.38,.60,.92],[.98,1.10,1.32,1.38]); t=np.interp(z,[.2,.5,.92],[.10,.03,.02]); X0=MID+e*(H-.95)
    def pnt(p):
        p.put(p.z>0,O["plough"],.5)
        if O["stripes"]: p.put((np.mod(p.y+(.5*p.z if LIV!="znojmoretz" else 0),.34)<.17)&(p.z<.86)&(p.nx*e>.3),O["stripes"])
        p.put(p.z<.34,O["lip"],.45); p.weather(9)
    f=(lambda z:(MID+e*(H-float(np.interp(z,[.2,.5,.92],[.10,.03,.02]))),.55,2.6,.05)); b=lambda z:(X0,.02,6,0)
    hull((w,z),f if e>0 else b,b if e>0 else (lambda z:(MID-H+float(np.interp(z,[.2,.5,.92],[.10,.03,.02])),.55,2.6,.05)),pnt,cut=lambda x,y,z:(e*(x-X0)<.1)|(e*(x-X0)<.62-(z-.2)*.6),m=60,name="plough")

def car(kind="car"):
    def make():
        KIND[0]=kind; trailer=kind=="trailer"; O.clear(); O.update(V); hull(SEC,front,rear,paint,cut,taper=taper); roof=O["roof"]; rc=tuple(int(c*1.02) for c in roof); sk=O["skirt"]
        for e in (-1,1):
            x=MID+e*MID; buffers(x,e,z=1.03,y=.875,col=(46,46,48),reach=.52); hook(x-e*.08,e,1.0); axle(MID+e*4.0)
            for s in (-1,1):
                for q in (-.34,.34): prim("cyl",(MID+e*4.0+q,s*1.14,.66),(.20,.20,.36),(64,58,52),.7)
                box(MID+e*5.2-.5,MID+e*5.2+.5,s*1.34-.14,s*1.34+.14,.54,.60,(58,58,58)); box(MID+e*5.2-.5,MID+e*5.2+.5,s*1.50-.02,s*1.50+.02,.53,.61,O["step"],.5)
            if not trailer: apron(e)
            else: box(min(MID+e*(H-.1),MID+e*(H-.5)),max(MID+e*(H-.1),MID+e*(H-.5)),-1.3,1.3,.70,.95,(40,40,41))
            if not trailer and kind!="816": prim("cyl",(MID+e*5.3,.1,3.58),(.035,.035,.40),(40,70,130) if LIV.startswith("najbrt") else (80,82,84),.5)
        # under the floor and the side covers
        box(MID-5.9,MID+5.9,-1.15,1.15,.70,.95,(24,23,22)); box(MID-2.7,MID+2.7,-1.05,1.05,.34,.80,(38,36,34),.8,.05)
        if not trailer:
            for s in (-1,1): box(MID-1.65,MID+2.55,s*1.46-.03,s*1.46+.03,.44,.90,sk,.5,.02); box(MID-2.85,MID-1.75,s*1.25-.16,s*1.25+.16,.46,.86,(92,90,86),.7,.02)
        else:
            for s in (-1,1): box(MID-.9,MID+.7,s*1.25-.15,s*1.25+.15,.48,.86,(74,72,68),.7,.02)
        # on the roof
        for X,Y in ((-2.0,.35),(-.2,-.35),(1.6,.35)) if kind in("car","trailer") else (): box(MID+X-.22,MID+X+.22,Y-.12,Y+.12,3.42,3.50,rc,.5,.02)
        if not trailer: prim("cyl",(MID-4.3,-.5,3.50),(.17,.17,.22),(70,66,62),.6); prim("cyl",(MID+3.4,-.45,3.48),(.20,.20,.16),rc,.5)
        if kind in("811","816"):
            a=O["ac"]; box(MID-.45,MID+2.93,-1.05,1.05,3.38,3.62,a,.5,.05); box(MID+.75,MID+1.65,-1.06,1.06,3.39,3.64,O["box"],.45,.02)
            for y in (-.55,0,.55): fan(MID+1.2,y,3.65,.40)
            for X in (-1.2,-1.9,-2.6): box(MID+X-.14,MID+X+.14,-.8,-.55,3.38,3.47,(150,152,150),.4,.02)
    return make

ROWS_={"ceske-drahy/810":("car","trailer"),"ceske-drahy/811":("811","trailer"),"gw-train-regio/810":("car","816"),"kzc/810":("car","trailer"),"azd-praha/810":("car","trailer"),"railway-capital/811":("car","trailer")}
if __name__=="__main__":
    run([(car(k),L,False) for k in ROWS_.get(FAM,("car",))],
        check=dict(side=(MID,1.9,16),photos=[("front",(L+6,-4.2,1.7),(L-2.3,-.1,1.9),40),("roof",(L+19,13,16),(MID+.3,0,1.9),58)]))

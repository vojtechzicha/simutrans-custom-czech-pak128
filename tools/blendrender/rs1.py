# Stadler Regio-Shuttle RS1: ČD 840, 841, 841.2, 841.3, GW Train Regio 841.2, agilis and Die Länderbahn 650.
# One car with a cab at each end, 24.6 m between the noses, 25.5 m over the buffers; turned round it is the same.
# Measured on a broadside photograph, its perspective solved from the symmetry of the car (0.6 px): Commons "Světlá nad
# Sázavou, jednotka 841 222 (01)". Front: "840 010 Tanvald 1", "RS1 841 206 31. 10. 2023". Roof: the air photograph
# "Kirchehrenbach Agilis Luftbild -20230528-RM-155652". Liveries: see each function.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

L=25.5; N0,N1=.45,25.05; MID=L/2                                   # noses; d = metres from the nearer one
def depth(x): return np.minimum(x-N0,N1-x)
NZ=[.22,.49,.79,1.17,1.47,1.84,2.21,2.66,3.06,3.28,3.42,3.52,3.57,3.60]; NB=[.06,.01,0,.03,.105,.195,.31,.46,.61,.73,.96,1.28,1.60,2.2]
def nose(z): return pchip(NZ,NB,np.array([z]))[0]
SEC=section([(.24,1.36),(.50,1.42),(.90,1.45),(2.0,1.45),(2.6,1.41),(2.92,1.35)],3.60,2.7)
def front(z): return N1-nose(z),.42,2.9,.16
def rear(z): return N0+nose(z),.42,2.9,.16
def sill(d): return np.interp(d,[0,1.75,1.95,4.25,5.2],[.24,.24,.53,.53,.34])

# ---- colours that are only on this body
LK_RED=(176,22,24); DUK=(44,142,42); DUK_L=(196,204,202); HZL=(212,200,158); HZL_R=(162,20,42); LGREY=(190,194,197)
IDESKA=(16,76,62); IDESKA_L=(54,156,44); GW_OR=(226,92,22); GW_GR=(24,96,56); AG_S=(150,155,158); AG_D=(52,60,66); AG_L=(188,204,20)
VB_W=(200,203,203); VB_G=(20,120,92); VB_Y=(232,160,24); OP_Y=(232,148,14); OP_G=(28,140,52); OP_B=(34,34,112); EQ=(58,61,65)
TR_O=(222,92,14); OD_Y=(238,176,14); OD_G=(14,104,74); EGRO=(36,112,204); EGRO2=(30,58,150)
V=dict(roof=WHITE,pod=None,door=TBLUE,doorf=None,leafglass=(1,1),buff="rect",lip=YEL,eq=EQ,cap=None,rings=True,light=.20)     # what a livery may change

def side_lines(p,d):
    """-> where the flank, door modules, door leaves are"""
    return p.flank,(d>5.17)&(d<7.79),(d>5.61)&(d<7.31)&(p.z>.33)&(p.z<2.94)

# ---- liveries: each colours the bare body and returns what differs from V
def najbrt(p,d,roof):                                               # 840 010 Tanvald 1 (the first, with the light roof), 841.223; words after "20240210 České dráhy 841005"
    z=p.z; p.put(z<2.89,SKY); p.put(z<1.29,NAVY); p.put(z<1.06,WHITE); m=p.flank&(d>5.17)&(d<7.79); p.put(m&(z<3.32),TBLUE); p.put((~p.flank)&(z<1.33)&(z>1.10),NAVY)
    if roof==NAVY: p.put(p.flank&(z>2.85)&(z<2.94),WHITE)
    def after():
        for q,v,left in face2(p): cd(p,q,v,8.35,.66,NAVY,.30,1.65); spider(p,q,v,10.9,.68,(30,150,140),NAVY,.28,2.1)
        class2(p,(222,230,238))
    return dict(roof=roof,door=TBLUE,light=.2 if roof==WHITE else 0,after=after if LIV.startswith("najbrt") else None)
def town(p,d):                                                      # the wrapped 841: front, roof and sill stay Najbrt
    najbrt(p,d,WHITE); p.put(p.flank&(p.z<.92),WHITE); return dict(roof=WHITE)
def wrap(p): return p.flank&(p.z>np.where(depth(p.x)>7.79,.64,np.where(depth(p.x)>5.17,.36,.89)))&(p.z<3.37)                       # the films reach up to the roof: every photograph of 2018
def face2(p):
    """both sides as (points, v = metres from the left end as it is seen, 0 .. 25.5, left side?)"""
    f=lambda v: np.interp(v,[0,8.24,17.26,25.5],[-.45,7.79,17.71,25.95])                    # so that the door blocks lie at 5.17-7.79 and 17.71-20.33, as d counts them
    for s in (1,-1): yield p.side(s),f(L-p.x if s>0 else p.x),s>0
def cd(p,q,v,a,z0,col,h=.34,w=1.9,sub=True):
    """ČD's sign with České dráhy from a on"""
    cdlogo(p,q,v,p.z,a,z0,h,col); MK.text(p,q,v,p.z,a+1.75*h+.07,z0+h*.16,h*.72,"České dráhy",col,width=w-1.75*h-.07,bold=.012); sub and p.word(q,v,a+1.75*h+.08,a+1.75*h+.85,z0-.07,z0-.01,col,size=.04,much=.5)
def spider(p,q,v,a,z0,col,c2=None,h=.22,w=1.45):
    """RegioSpider: the little spider and the word"""
    z=p.z; e=np.hypot(v-a-.10,z-z0-h*.45); t=np.arctan2(z-z0-h*.45,v-a-.10); p.put(q&((e<.05)|(e<.13)&(np.abs(np.sin(t*3))<.35)),c2 or col); MK.text(p,q,v,z,a+.28,z0,h,"Regio",col,width=(w-.28)*.44); MK.text(p,q,v,z,a+.28+(w-.28)*.47,z0,h,"Spider",c2 or col,width=(w-.28)*.53,bold=.015)
def class2(p,col,back=None,d0=7.98):
    """the 2 in its frame beside the doors with the signs under it"""
    for q,v,left in face2(p):
        for c in (d0,25.5-d0) if d0>7.9 else (d0,25.5-d0): z=p.z; e=q&(np.abs(v-c)<.14)&(np.abs(z-2.28)<.19); p.put(e&~((np.abs(v-c)<.12)&(np.abs(z-2.28)<.17)),col); MK.digit(p,q,v,z,c,2,col,2.16,2.40); [p.put(q&(np.abs(v-c-x)<.05)&(np.abs(z-h)<.05),col) for x in (-.07,.07) for h in (2.0,1.86,1.72)]
def photo(p,m,cols,size=.25,seed=7):
    """a photograph on the film: patches of its colours"""
    n=noise(p.seen,p.z*1.15,size,seed); k=len(cols); [p.put(m&(n>=np.quantile(n,i/k)),c) for i,c in enumerate(cols)]
def blobs(p,m,cols,size,seed,much=.5):
    """patches of several colours, for photographs and drawings on a wrap"""
    for i,col in enumerate(cols): p.put(m&(noise(p.seen,p.z*1.2,size,seed+i)>much+.04*i),col)
def velkemezirici(p,d):                                             # 841 002, vlaky.net 5377 and trainphotosczech 2021: red, a red and white sunburst over both cab sections, white foot
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); R=(190,14,26); p.put(m,R); p.put(m&(z<1.04+.09*np.sin(u*.55)),WHITE)
    a=np.arctan2(z-1.0,d-1.2); p.put(m&(d<5.17)&(np.sin(a*15+1)>0)&(z>.98),WHITE)
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-1.9,c+2.4,2.60,2.86,WHITE,size=.13); p.put(q&band(u,z,[c+2.4,c+3.0,c+3.7],[1.3,2.55,1.5],.16),WHITE); p.word(q,u,c-3.0,c+1.6,1.06,1.24,WHITE,size=.10)
    return {**V,"door":(120,14,24)}
def jaromerice(p,d):                                                # 841 006, "Motorový vůz 841 006 - 0", pictures 02-07: castle at night at one end, Petr Dvorský's festival at the other, red doors, blue and cream between
    V=town(p,d); z=p.z; m=wrap(p); RD_,BL,CR_,BK_=(190,42,28),(28,58,124),(214,204,150),(26,24,26)
    for q,v,left in face2(p):
        w=q&m; p.put(w&(v<5.2),(30,62,136)); p.put(w&(v<5.2)&(z<2.35),BK_); k=w&(v<1.45)&(z>2.15)&(z<2.75-.35*np.abs(v-.9)); p.put(k,(206,176,120)); t=w&(np.abs(v-1.25)<.16)&(z>2.0)&(z<3.25); p.put(t,(206,150,104)); p.put(t&(np.mod(z,.42)<.16),(226,214,196)); p.put(w&(np.abs(v-1.25)<.22*(3.34-z)/.2)&(z>3.18),(70,52,48))
        k=w&(v>2.6)&(v<5.17)&(z>2.72)&(z<3.05+.10*np.sin(v*4)); p.put(k,(204,164,92)); p.put(k&(np.mod(v,.22)<.09)&(np.mod(z,.17)<.09),(96,70,50)); p.put(w&(v>2.6)&(v<5.17)&(z>2.99+.10*np.sin(v*4))&(z<3.14+.10*np.sin(v*4)),(140,58,40))
        r_=w&(v<3.1)&(z<1.44); p.put(r_&(noise(v,z*.35,.16,44)>.60),(190,122,46)); g=w&(v>3.1)&(v<5.17)&(z<1.50); p.put(g,CR_); p.put(g&(z<1.22),BL); p.put(w&(((v-4.62)/.17)**2+((z-1.22)/.24)**2<1),(64,120,70)); p.put(w&(v<1.4)&(z>1.02)&(z<1.24)&(v>.55),(220,222,222))
        c=w&(v>7.79)&(v<17.7); p.put(c,BL); p.put(c&(z>3.04),RD_); p.put(c&(z>2.39)&(z<3.04)&(v<8.95-.7*(z-2.39)),CR_); p.put(c&(z<1.29)&(z>1.10),CR_); p.put(w&(((v-10.0)/.30)**2+((z-2.86)/.34)**2<1),(60,122,76)); p.put(w&(((v-10.0)/.13)**2+((z-2.86)/.2)**2<1),(170,90,50))
        for a,b in ((13.9,14.9),(15.0,16.0),(16.1,16.9)): k=c&(v>a)&(v<b)&(z>2.50)&(z<3.12); p.put(k,CR_); photo(p,k&(z>2.56),((70,96,140),(150,130,104),(110,64,50),(60,76,52)),.22,int(a*7))
        e=w&(v>=20.33); p.put(e,(20,28,62)); p.put(e&(z>2.56)&(z<2.95)&(noise(v,z*.4,.30,45)>.5),(120,92,70)); p.put(e&(v<21.1-.25*(z-2.5))&(z>2.56),CR_); p.put(e&(z<2.55),BK_); k=w&(v>24.05)&(z<2.35)&(z>1.0); photo(p,k,((60,36,26),(120,76,44),(170,118,70)),.13,9); p.put(k&(np.hypot((v-24.45)*1.1,z-1.78)<.24),(196,150,120)); p.put(k&(np.hypot(v-24.45,(z-1.12)*.8)<.36),(28,26,30)); p.put(k&(z<1.22)&(z>1.02),(216,218,218))
    p.put(m&(d>5.17)&(d<7.79),RD_)
    def after():
        W_=(232,226,196)
        for q,v,left in face2(p):
            MK.text(p,q,v,z,5.55,3.06,.19,"Město Jaroměřice nad Rokytnou",W_,width=4.1,bold=.012); MK.text(p,q,v,z,10.5,2.66,.24,"- město umění a hudby",W_,width=3.2,bold=.015); MK.text(p,q,v,z,18.1,3.10,.17,"Muzeum",W_,width=.85); MK.text(p,q,v,z,18.4,2.90,.17,"Otokara Březiny",W_,width=1.5)
            MK.text(p,q,v,z,20.45,2.62,.32,"Dvorský",(60,120,190),width=1.0,bold=.03); MK.text(p,q,v,z,20.45,2.98,.22,"Peter",(220,120,60),width=.6); MK.text(p,q,v,z,20.45,1.12,.19,"Mezinárodní hudební festival Petra Dvorského",W_,width=3.5); cd(p,q,v,9.1,.72,WHITE,.34,2.1,False); spider(p,q,v,12.1,.76,WHITE)
        class2(p,(236,230,222))
    return {**V,"door":(28,27,30),"after":after}
def namest(p,d):                                                    # 841 008, pictures č. 1-8: blue and green torn across each other, green above the middle windows, blue below; photographs of the bridge; dark doors
    V=town(p,d); z=p.z; m=wrap(p); G,B=(18,124,74),(30,72,150); p.put(m,G)
    for q,v,left in face2(p):
        w=q&m; p.put(w&((v<2.4)|(v>23.1)),B); p.put(w&(z>2.5)&(v<5.17)&(np.mod(v*.8+z*1.5,2.2)<1.15),B); p.put(w&(v>7.79)&(v<17.7)&(z<1.9),B); p.put(w&(v>20.3)&(np.mod(v*.9-z*1.4,2.0)<1.1),B); p.put(w&(v<1.45)&(z<1.9)&(z>1.2),(150,112,60))
        k=w&(v>20.6)&(v<22.9)&(z>2.62)&(z<3.2)&(np.abs(v-21.78)>.06); photo(p,k,((60,80,120),(190,150,90),(200,196,186),(70,70,50)),.26,31); k=w&(v>20.6)&(v<23.0)&(z<1.40); photo(p,k,((226,228,224),(200,60,50),(120,160,70),(230,232,230)),.16,33)
        t=w&(np.abs(v-16.9)<.48*(z-2.44)/.85)&(z>2.44)&(z<3.29); p.put(t,(222,214,188)); p.put(t&(np.abs(v-16.9)<.34*(z-2.56)/.65)&(z>2.6)&(z<3.2),(170,150,140))
    def after():
        W_=(226,222,196)
        for q,v,left in face2(p):
            MK.text(p,q,v,z,1.7,3.06,.15,"Mikroregion Náměšťsko",W_,width=1.7); MK.text(p,q,v,z,2.5,2.78,.24,"www.namestsko.cz",W_,width=2.5,bold=.02); MK.text(p,q,v,z,8.3,3.02,.24,"U nás je hezky,",W_,width=2.6,bold=.02); MK.text(p,q,v,z,9.9,2.66,.28,"přijeďte se podívat",W_,width=4.6,bold=.025)
            k=q&(v>8.05)&(v<12.4)&(z>1.36)&(z<2.32)&(z<1.36+.35+.25*np.abs(np.sin(v*1.5))+.3*(np.abs(v-9.0)<.3)); photo(p,k,((96,92,84),(150,140,120),(70,60,54),(178,160,130)),.20,35); cd(p,q,v,8.2,.95,WHITE,.32,1.95,False); spider(p,q,v,12.6,.97,WHITE,None,.24,1.9)
            p.put(q&(np.hypot(v-3.4,z-1.20)<.15),(226,190,60)); p.put(q&(np.abs(v-4.35)<.24)&(np.abs(z-1.20)<.15),(206,70,50)); MK.text(p,q,v,z,3.05,.95,.07,"www.namestnosl.cz",WHITE,width=.7)
        class2(p,(226,232,226))
    return {**V,"door":(26,28,34),"after":after}
def chotebor(p,d):                                                  # 841 009, pictures 4-9: olive all over with a lime swoosh, the rocky gorge of the Doubrava at both ends, flowers beside one door, moss and rock beside the other
    V=town(p,d); z=p.z; m=wrap(p); OL,LI=(104,122,28),(150,184,32); p.put(m,OL); RO=((40,32,28),(86,70,56),(140,126,108),(190,184,176))
    for q,v,left in face2(p):
        w=q&m; k=w&(v<3.9+.35*np.sin(z*3)); photo(p,k,RO,.20,51); p.put(w&(np.abs(v-4.25-.3*(z-2))<.28),LI); k=w&(v>4.45)&(v<5.2); p.put(k,(40,48,24)); p.put(k&(noise(v,z,.10,52)>.68),(226,190,40))
        k=w&(v>17.7)&(v<20.1); photo(p,k&(z>2.0),((44,60,26),(84,104,44),(64,54,40),(112,128,60)),.24,53); photo(p,k&(z<=2.0),((96,92,84),(140,134,122),(70,66,60),(170,166,156)),.24,54); p.put(w&(np.abs(v-20.55+.55*(z-2.0))<.34),LI); k=w&(v>21.3-.35*(z-2)); photo(p,k,((36,26,24),(66,48,44),(96,70,70),(52,42,50)),.18,55); p.put(w&(v>20.2)&(z<1.10),WHITE)
    def after():
        for q,v,left in face2(p): cd(p,q,v,21.6,.98,(30,40,60),.22,1.2,False); [p.put(q&(np.hypot((v-a)*.8,z-1.10)<.09),c) for a,c in ((23.0,(120,160,50)),(23.4,(40,110,160)))]
        class2(p,(226,230,214))
    return {**V,"door":(92,110,24),"after":after}
def novemestonamorave(p,d):                                         # 841 010, photographs 3-8: one end turquoise with photographs in coloured rings, the other white with three biathletes and coloured discs; white between with magenta
    V=town(p,d); z=p.z; m=wrap(p); p.put(m,(216,220,222)); TQ,MG=(40,150,166),(196,40,96)
    for q,v,left in face2(p):
        w=q&m; e=w&(v<5.17); p.put(e,TQ); p.put(e&(noise(v,z,.9,61)>.55),(64,176,176)); p.put(e&(noise(v,z,.7,62)>.66),(70,110,70))
        for x,y,r_,c in ((3.0,1.75,.95,(214,110,50)),(2.9,2.85,.62,(110,70,130)),(4.5,2.9,.70,(196,60,110)),(1.3,2.9,.5,(190,60,120))): D=np.hypot(v-x,z-y); p.put(e&(D<r_),c); k=e&(D<r_*.86); photo(p,k,((120,130,120),(190,196,196),(84,96,80),(150,120,96)),.24,int(x*9))
        for x,y,r_,c in ((4.7,1.1,.30,(230,170,40)),(1.0,1.2,.35,MG),(4.1,1.2,.22,(140,60,120))): p.put(e&(np.hypot(v-x,z-y)<r_),c)
        g=w&(v>20.33); [p.put(g&(np.hypot(v-x,z-y)<r_),c) for x,y,r_,c in ((24.3,3.0,.55,(40,70,120)),(24.5,2.3,.60,(150,40,70)),(23.7,1.7,.62,(90,140,70)),(23.1,1.2,.55,(40,160,160)),(24.3,1.35,.50,(214,90,50)),(22.6,1.1,.35,(120,170,80)),(23.3,2.55,.32,(210,70,90)),(20.9,1.05,.35,MG))]
        for x,h,c in ((20.95,.82,(96,180,110)),(21.75,1.0,(232,130,60)),(22.65,1.25,(40,130,190))): b=w&(np.abs(v-x)<.13*h)&(z>2.5)&(z<2.35+.72*h)|w&(np.hypot(v-x-.06,z-2.40-.76*h)<.10*h)|w&(np.abs(z-2.40-.64*h)<.035)&(v>x-.55*h)&(v<x+.1); p.put(b,c)
        for k in range(3): p.put(w&(v>22.0)&(np.abs(z-1.42-.13*k-.10*np.sin((v-22)*.9))<.016),(236,238,240))
        for x,c in ((8.6,MG),(10.4,(210,40,50)),(12.6,(150,60,130)),(15.6,MG),(16.9,(40,150,166))): p.put(w&(np.hypot(v-x,(z-1.02)*1.0)<.28),c)
        p.put(w&(v>10.2)&(v<15.0)&(z>2.95)&(z<3.02),MG)
    p.put(m&(d>5.17)&(d<7.79)&(z>2.95),MG)
    def after():
        for q,v,left in face2(p):
            [p.put(q&(np.abs(v-a)<.36)&(np.abs(z-y)<.34)&(np.hypot(np.maximum(np.abs(v-a)-.2,0),np.maximum(np.abs(z-y)-.2,0))<.15),(36,90,150)) for a,y in ((20.0+.55,3.0),(1.1,1.95))]; [(MK.text(p,q,v,z,a-.26,y+.03,.22,"NM",WHITE,width=.52,bold=.02),MK.text(p,q,v,z,a-.26,y-.26,.22,"NM",WHITE,width=.52,bold=.02)) for a,y in ((20.55,3.0),(1.1,1.95))]
            cd(p,q,v,8.9,.68,NAVY,.26,1.5,False); spider(p,q,v,11.4,.70,NAVY); p.put(q&(v>21.0)&(v<22.9)&(z>.95)&(z<1.36),(232,234,236)); MK.text(p,q,v,z,21.1,1.18,.10,"SINGLETRACKY",(200,60,50),width=1.0); MK.text(p,q,v,z,21.1,1.04,.08,"V SRDCI VYSOČINY",(120,60,60),width=1.1)
        class2(p,(60,66,80))
    return {**V,"door":(34,36,42),"after":after}
def bystricenadpernstejnem(p,d):                                    # 841 011, pictures 01-10 and "841-011-0 Žďár": a drawn map: yellow, a green band of hills right over the windows, blue river and doors, little houses; a blue wave over one cab section
    V=town(p,d); z=p.z; m=wrap(p); Y,G,BL,BR=(226,204,20),(58,150,54),(30,104,180),(120,66,40); p.put(m,Y)
    for q,v,left in face2(p):
        w=q&m; c=w&(v>7.79)&(v<17.71); h=2.92+.16*np.sin(v*.8)+.07*np.sin(v*2.1+1); p.put(c&(z<h)&(z>2.2),G); p.put(c&(z<2.50+.06*np.sin(v*2)),(26,70,40)); p.put(c&(np.abs(v-13.4-.5*np.sin(z*5))<.16)&(z<h),BL); p.put(c&(v>10.9)&(v<11.5)&(z>2.72)&(z<2.90),(50,130,190)); p.put(c&(v>11.9)&(v<12.6)&(z>2.86)&(z<3.02),BR)
        for a,t,k in ((8.9,.34,(190,70,50)),(10.3,.52,(222,196,110)),(14.3,.30,BR),(15.6,.60,(92,70,64)),(16.3,.72,(104,82,76))): b=c&(np.abs(v-a)<.28)&(z>2.72)&(z<2.72+t); p.put(b,k); p.put(c&(np.abs(v-a)<.30*(2.72+t+.16-z)/.16)&(z>2.72+t),(70,48,50))
        f=c&(z<1.25)&(z>.66); p.put(f&(z<.98+.16*np.sin(v*1.1)),G); p.put(f&(z<.84+.07*np.sin(v*2.3)),(176,96,60)); [p.put(f&(np.abs(v-a)<w_)&(z>.92)&(z<1.10),k) for a,w_,k in ((10.7,.12,(60,60,70)),(11.6,.30,(110,40,40)),(13.0,.26,(60,90,160)),(13.7,.3,(214,120,50)))]
        e=w&(v>20.33); p.put(e&(z>2.62+.14*np.sin(v*2.0)),BL); p.put(e&(z<1.08+.08*np.sin(v*3)),G); p.put(e&(v>24.1)&(z>2.5),Y); k=w&(((v-24.45)/.20)**2+((z-1.85)/.28)**2<1); p.put(k,(40,60,120)); p.put(k&(noise(v,z,.1,63)>.5),(214,60,50)); e=w&(v<5.17); p.put(e&(z>2.95+.1*np.sin(v*1.7)),G); p.put(e&(z<1.14+.10*np.sin(v*2.1)),G); p.put(e&(np.abs(v-3.4)<.3)&(z>1.0)&(z<1.2),(190,70,50))
    p.put(m&(d>5.45)&(d<7.45)&(z<3.1),BL)
    def after():
        for q,v,left in face2(p): cd(p,q,v,8.0,.92,(232,236,238),.32,1.9,False); spider(p,q,v,15.1,.84,(236,240,242),None,.28,2.2); MK.text(p,q,v,z,20.6,2.98,.26,"BYSTŘICKÁ",(226,216,80),width=1.9,bold=.02); MK.text(p,q,v,z,21.1,2.80,.13,"infobystricenp.cz",WHITE,width=1.2)
        class2(p,(40,60,110))
    return {**V,"door":(28,102,182),"after":after}
def rodinnepasy(p,d):                                               # 841 012, pictures 1-14: gold, red door blocks, red lettering over the windows, an orange-red wave with the address below them
    V=town(p,d); z=p.z; m=wrap(p); GO,RE=(224,164,30),(196,44,30); p.put(m,GO); p.put(m&(d>5.17)&(d<7.79),RE)
    for q,v,left in face2(p):
        w=q&m; c=w&(v>7.79)&(v<17.71); p.put(c&(z<1.29)&(z<.95+.30*np.clip((v-10.5)/6,0,1)+.05*np.sin(v)),(214,84,26)); k=w&(np.hypot((v-15.4)/1.3,(z-2.88)/.36)<1); p.put(k,(244,236,214)); [p.put(w&(np.hypot(v-a,(z-2.86)*.95)<.24),(150,84,40)) for a in (16.6,17.1)]; [p.put(w&(np.hypot(v-a,z-2.80)<.11),(226,180,130)) for a in (16.6,17.1)]
        for a in (2.1,3.0,3.9,21.6,22.5,23.3): h=1.28+.10*np.sin(a*9); p.put(w&(np.abs(v-a)<.20)&(z<h)&(z>.9),(196,60,90) if int(a*10)%2 else (60,90,150)); p.put(w&(np.hypot(v-a,z-h-.10)<.11),(226,178,140))
        p.put(w&(z>3.18),(206,120,30))
    def after():
        for q,v,left in face2(p):
            MK.text(p,q,v,z,8.5,2.98,.24,"RODINNÉ PASY V KRAJI VYSOČINA",RE,width=5.3,bold=.02); MK.text(p,q,v,z,9.4,2.58,.18,"SLEVY A VÝHODY PRO RODINY S DĚTMI",(96,40,30),width=4.6,bold=.01); MK.text(p,q,v,z,13.0,1.00,.24,"www.vysocina.rodinnepasy.cz",(96,40,24),width=4.0,bold=.015); cd(p,q,v,8.2,.94,(250,240,214),.26,1.5,False); spider(p,q,v,10.2,.96,(250,240,214),None,.18,1.2)
            for a in (5.55,18.15): MK.text(p,q,v,z,a,3.10,.18,"RODINNÉ PASY",(240,206,150),width=1.7,bold=.015); MK.text(p,q,v,z,a+.2,2.94,.11,"Kraje Vysočina",(240,206,150),width=1.3)
        class2(p,(240,240,236))
    return {**V,"door":(190,40,28),"after":after}
def jihlava(p,d):                                                   # 841 013, "CD 841-013-6 v Pardubicích": pale grey with round white clouds and a row of red firs at one end, the other green; red signs and doors
    V=town(p,d); z=p.z; m=wrap(p); GR_,R=(188,186,182),(196,30,40); p.put(m,GR_); p.put(m&(p.x>MID)&(d<5.17),(146,186,36)); p.put(m&(d>7.79)&(z>2.45),R); p.put(m&(d>7.79)&(z>2.45)&(np.mod(p.seen,2.6)<1.15),GR_)
    e=m&(p.x<MID)&(d<5.17); [p.put(e&(np.hypot(d-a,z-h)<r_),(216,216,214)) for a,h,r_ in ((1.0,2.0,.55),(1.6,2.75,.35),(.9,2.9,.3))]; t=e&(z>1.38)&(z<1.66)&(np.abs(np.mod(d,.26)-.13)<.11*(1.66-z)/.28); p.put(t,R); p.put(e&(d>1.55)&(d<2.75)&(z>2.70)&(z<3.25),R); p.put(m&(p.x>MID)&(d<5.17)&(z>1.38)&(z<1.66)&(np.abs(np.mod(d,.26)-.13)<.11*(1.66-z)/.28),(90,140,30)); p.put(m&(d>5.17)&(d<7.79),(196,192,190))
    def after():
        for q,v,left in face2(p):
            a=1.62 if not left else 25.5-2.70; MK.text(p,q,v,z,a if (left and 0) else (23.0-.15 if left else 1.65),2.84,.30,"Jihlava",WHITE,width=1.0,bold=.03); cd(p,q,v,8.6,.68,NAVY,.28,1.6,False)
        class2(p,(70,72,76))
    return {**V,"door":R,"after":after}
def vysocina(p,d):                                                  # 841 014: violet blue and green slants, a town panorama along the windows
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); B=(42,52,142); G=(66,158,58); p.put(m,B); p.put(m&(np.mod(u+z*.9,6.4)<2.9),G); p.put(m&(z<1.35),G)
    w=m&(z>1.35)&(z<2.57)&((d>7.79)|(d<5.17)); p.put(w,(150,158,168)); q=w&(z<1.35+.42*(.6+.5*np.abs(np.mod(u*1.1,1)-.5)*2)); p.put(q,(196,176,140)); p.put(q&(np.mod(u*1.1,2)<1),(176,112,92)); p.put(q&(np.mod(u*1.1,3)<1),(206,196,172))
    p.put(m&(z<1.07),WHITE); return {**V,"door":(36,60,160)}
def trebic(p,d):                                                    # 841 003 in 2017 and 2018 (pictures 5 and 9, "Side view of train 841-003-7"): one half the Laguna pool in blue, the other the Alternátor centre in white with green cogs
    V=town(p,d); u,z=p.seen,p.z; x=p.x; m=wrap(p); BL,GN=(40,126,186),(24,150,80); A=x>MID                                       # Laguna at one end
    p.put(m,(222,224,222)); p.put(m&A,BL); p.put(m&A&(np.abs(z-3.24-.05*np.abs(np.sin(u*3.2)))<.022),(226,234,240)); k=m&A&(d<5.17)&(z<2.75)&(z>.9); p.put(k&(z>1.9),(120,176,206)); p.put(k&(z<2.35)&(z>1.35)&(d>2.0),(206,206,202)); p.put(k&(z<1.45),(84,136,60)); p.put(k&(z<1.35)&(d>3.3),(150,142,128)); p.put(k&(d<1.4)&(z<2.1),(70,96,70))
    k=m&A&(d>7.79)&(z<1.29); photo(p,k,((70,150,190),(200,170,140),(210,120,60),(60,110,170)),.35,71)
    e=m&~A; g=e&(d<1.35+.10*np.sign(np.sin(z*16))); p.put(g,GN); [p.put(g&(np.hypot(d-a,z-h)<.15),(226,232,228)) for a,h in ((.75,1.2),(1.1,1.75),(.85,2.9))]; p.put(e&(np.abs(d-2.35)<.10),GN); p.put(e&(np.abs(d-8.1)<.10)&(np.mod(z,.3)<.2),(206,46,50)); p.put(e&(d>11.9)&(d<12.3+.10*np.sign(np.sin(z*16))),GN); c=e&(d>5.17)&(d<7.79)&(z>2.95-.08*np.sign(np.sin(u*9))); p.put(c,(34,110,180))
    k=e&(np.abs(d-4.3)<.34)&(z<3.1)&(z>1.0); p.put(k&(z<2.5),(60,56,66)); p.put(k&(np.hypot(d-4.3,z-2.78)<.22),(230,190,150)); p.put(e&(d>2.6)&(d<4.0)&(z>2.86)&(z<3.14),(206,46,50))
    def after():
        for q,v,left in face2(p):
            o=0 if left else 25.5; a=lambda t,w: t if left else 25.5-t-w                      # Laguna at the left on the left side, at the right on the other
            MK.text(p,q,v,z,a(1.5,1.3),2.94,.24,"Užívejte si",(232,238,242),width=1.3); MK.text(p,q,v,z,a(5.6,2.0),3.04,.20,"www.laguna-trebic.cz",(200,222,236),width=2.0); cd(p,q,v,a(2.6,2.1),.98,(236,240,242),.36,2.1,False)
            MK.text(p,q,v,z,a(14.3,2.4),2.64,.36,"Alternátor",GN,width=2.4,bold=.03); MK.text(p,q,v,z,a(18.1,2.1),3.02,.15,"POZNÁVEJ ZÁBAVOU",(232,238,242),width=1.9); MK.text(p,q,v,z,a(21.6,1.25),2.93,.15,"www.alternator.cz",(240,236,234),width=1.2)
        class2(p,(70,90,110))
    return {**V,"door":(36,118,178) if 0 else (196,202,206),"door2":(36,118,178),"after":after}
def zdarnadsazavou(p,d):                                            # 841 004, Železničář 20/2014: dark teal, gold-edged stars with photographs, gold lettering
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,(12,50,66)); p.put(m&(noise(u,z,1.4,81)>.60),(18,72,88))
    for x,y,r in ((2.7,1.75,1.05),(9.0,1.70,.95),(11.6,1.9,1.10)):
        a=np.arctan2(z-y,d-x); D=np.hypot(d-x,z-y); e=r*(.74+.26*np.abs(np.cos(a*4))); g=m&(D<e); p.put(g,(214,166,52)); i=m&(D<e-.13); p.put(i,(122,142,84)); p.put(i&(noise(u,z,.30,82)>.52),(206,196,176)); p.put(i&(noise(u,z,.24,83)>.64),(156,72,44)); p.put(i&(z>y+.35),(150,184,206))
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-3.2,c+3.2,2.56,2.86,(226,176,48),size=.14); p.word(q,u,c-1.6,c+1.6,1.00,1.20,WHITE,size=.10)
    return {**V,"door":(14,44,58)}
def havlickuvbrod(p,d):                                             # 841 005, Železničář 20/2014: the town square as a panorama over a rust-brown band with a white name
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,(178,196,206)); k=np.floor(u/.62); h=2.05+.36*(np.abs(np.sin(k*12.9))); w=m&(z<h)&(z>1.45); hue=np.mod(np.abs(np.floor(k*7.7)),4)
    for i,c in enumerate(((222,190,140),(206,140,96),(214,206,186),(190,166,90))): p.put(w&(hue==i),c)
    p.put(w&(z>h-.16),(158,70,44)); p.put(w&(np.mod(u,.31)<.13)&(np.mod(z,.30)<.15)&(z<h-.2),(74,66,64)); p.put(m&(z<1.45),(122,44,24)); p.put(m&(z<1.45)&(z>1.37),(226,172,60))
    s_=m&(np.abs(d-3.0)<.34*np.interp(z,[.9,2.0,2.5,2.9],[1,.8,.5,.3]))&(z<2.8); p.put(s_,(96,98,92)); p.put(s_&(noise(u,z,.2,91)>.55),(150,152,142))
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-1.9,c+2.9,1.04,1.28,WHITE,size=.13)
    return {**V,"door":(112,42,26)}
def odeg(p,d):                                                      # 841 065 and sisters, DLB 650 069 Bílý Kostel: yellow cabs and door frames up to the roof, green foot and two green lines
    z=p.z; p.put(z<3.3,WHITE); cab=d<1.43+.46*(z-1.16)*(z>1.16); p.put(cab|(~p.flank),OD_Y); p.put(p.flank&(d>5.17)&(d<7.79),OD_Y); ray=p.flank&(d<5.17)&(z>2.6)&(np.mod(z-.06*d,.30)<.13); p.put(ray,OD_Y)
    p.put((~p.flank)&(z<1.0)|(d<1.43)&(z<.80),OD_G); p.put(p.flank&(z<.66),OD_G)
    for a,b in ((1.00,1.19),(.80,.86)): p.put(p.flank&(z>a)&(z<b),OD_G)
    return dict(after=words((9.0,2.58,.24,"ODEG",(40,60,50),1.1),(14.6,2.58,.24,"ODEG",(40,60,50),1.1)),roof=(196,200,202),door=OD_Y,lip=OD_G,light=.2)
def liberec(p,d):                                                   # IDOL, 840 005 at Vesec (zdopravy.cz, 30 June 2026): white, red doors, a red mask round the screen, red route lines and rings
    z=p.z; p.put(z<3.2,WHITE); p.put(p.flank&(z<.56),LK_RED); f=~p.flank; p.put(f&(p.ay<np.interp(z,[1.3,3.3],[1.20,1.36])),LK_RED); p.put(f&(z<1.30),WHITE); p.put(f&(z<.60),LK_RED); p.put(f&(z<1.30)&(z>1.16)&(p.ay<1.15),LK_RED)
    for s in (1,-1):
        q=p.side(s)
        for x,y,r in ((1.85,1.35,.36),(4.55,.98,.20),(9.3,2.72,.13),(11.3,.98,.16)): D=np.hypot(d-x,z-y); p.put(q&(D<r+.06),WHITE); p.put(q&(np.abs(D-r)<.045),LK_RED); p.put(q&(np.abs(d-x)<r*.38)&(np.abs(z-y)<r*.55),LK_RED)
        for a,b,c,e in ((2.2,1.22,2.75,.98),(2.75,.98,4.35,.98),(2.0,2.78,3.0,3.10),(3.0,2.78,4.6,2.78),(9.4,2.72,11.9,2.72),(8.2,.98,11.1,.98)):
            t=np.clip((d-a)/(c-a),0,1); p.put(q&(d>min(a,c))&(d<max(a,c))&(np.abs(z-(b+(e-b)*t))<.032),LK_RED)
    return dict(after=words((8.2,2.64,.17,"Liberecký kraj",LK_RED,1.35),(('d',3.0),.74,.24,"ČD",(60,64,70),1.5)),roof=(198,202,204),door=LK_RED,lip=YEL,light=.2)
def pardubicky(p,d):                                                # navy roof, red line, white body, yellow doors in navy, navy foot
    z=p.z; p.put(z<2.89,WHITE); p.thin(p.flank&(z>2.81)&(z<3.00),RED); p.put(z<.79,NAVY); p.put((~p.flank)&(z<1.09),NAVY); p.put(p.flank&(d>5.17)&(d<7.79)&(z<2.81),NAVY)
    return dict(after=words((8.5,.90,.30,"ČD",NAVY,1.75),(11.6,.94,.20,"Pardubický kraj",NAVY,1.9)),roof=NAVY,pod=(200,204,208),door=PK_DOOR,light=0)
def panels(p,d,body,panel,foot,roof):
    """HzL and DÚK: a slanted panel round each door, leaning to the right at the top on both sides"""
    z,u=p.z,p.seen; p.put(z<3.35,body); p.put(p.flank&(z<.83),foot)
    for s in (1,-1):
        for c in (N0+6.48,N1-6.48): v=(u-(-s*c)); p.put(p.side(s)&(v>-2.02+(z-1.81)*.62*(v<0))&(v<2.02+(z-1.81)*.62*(v>0))&(z<3.41),panel)
    p.put((z>=3.35)&(~p.flank),body); return dict(roof=roof)
def hzl(p,d):                                                       # Světlá nad Sázavou, jednotka 841 222 (01)
    o=panels(p,d,HZL,HZL_R,HZL_R,HZL); p.put((~p.flank)&(p.z<1.11),HZL_R); u=p.seen
    return {**o,"after":words((('d',2.75),.94,.36,"ČD",(38,42,60),1.95)),"door":(150,18,38),"lip":HZL_R,"eq":(120,26,36),"light":.18}
def dukzb(p,d):                                                     # CD 841 202 Ustek 10 24, RS1 841 206: the light mask has green corners
    o=panels(p,d,DUK,DUK_L,DUK_L,(196,202,202)); z=p.z; f=~p.flank; p.put(f&(p.ay<np.interp(z,[1.33,3.3],[1.18,1.32]))&(z>1.33),DUK_L); p.put(f&(z<.90),DUK_L); p.put((~p.flank)&(z>3.22),DUK_L); p.put(p.flank&(z>2.98),(196,202,202))
    for s in (1,-1): q=p.side(s)&(np.abs(d-8.3)<.34)&(z>1.44)&(z<2.55); p.put(q&(np.abs(np.hypot(d-8.3,(z-1.91))-.24)<.06),(28,34,36))
    return {**o,"after":words((('d',2.5),.98,.30,"ČD",WHITE,1.7)),"door":(186,194,193),"lip":DUK_L,"eq":(150,158,157),"light":.2}
def pid(p,d):                                                       # 841 224 at Benešov, 841 303 (zdopravy.cz, 20 April 2024 and 9 April 2025): a red block between cab and door, red right half of the face
    z=p.z; p.put(z<5,PID_GREY); p.put(p.flank&(d>1.43)&(d<5.17)&(z<3.26),RED); f=~p.flank; p.put(f&(p.y*np.sign(p.nx)>.02)&(z<1.76)&(p.ay<1.24),RED); p.put(f&(z<1.12),(150,156,158))
    return dict(after=words((8.4,.82,.42,"pid",RED,.75),(10.3,.86,.30,"ČD",(40,42,48),1.7),(8.7,2.64,.14,"www.pid.cz",RED,.95),(9.9,2.64,.14,"www.cd.cz",RED,.90)),roof=PID_ROOF,door=(66,70,74),light=.24)
def plain(p,d):                                                     # 841.225-227
    p.put(p.z<3.39,LGREY); p.put((~p.flank)&(p.z<1.07),(70,73,77))
    return dict(after=words((('d',2.5),.96,.34,"ČD",(44,48,56),1.85)),roof=LGREY,door=(176,181,185),light=.2)
def plzensky(p,d):                                                  # RS1 v na Karlovarském dolním nádraží: white C round the cab, grey foot
    z=p.z; p.put(z<3.11,PL_BLUE); c=(d<1.62-.5*np.clip((1.9-z)/1.0,0,1)**2)&(z>1.13); p.put(c&p.flank,PL_WHITE); p.put((~p.flank)&(z>1.21),PL_WHITE); p.put((~p.flank)&(z<1.65)&(p.ay<1.0),PL_BLUE); p.put(p.flank&(z<.85),SKIRT); p.put((~p.flank)&(z<.98),PL_BLUE)
    for s in (1,-1):
        q=p.side(s)&(z>.89)&(z<3.02)
        for off,col in ((0,(52,150,84)),(.24,(236,184,40)),(-.24,(222,226,230))): p.put(q&band(d,z+off*.9,[1.9,3.0,4.3,5.1],[1.1,1.3,2.0,3.1],.16)&(d<5.1),col)
    return dict(after=words((11.5,.96,.22,"Plzeňský kraj",WHITE,2.1)),roof=PL_WHITE,door=PL_DOOR,light=.24)
def ideska(p,d):                                                    # 841 277 at Třísov (railpictures.net 898014): teal all over, bright green doors, roof units and bars, white bar on the glass, big IDESKA by the cabs
    z,u=p.z,p.seen; p.put(z<5,IDESKA); W=(206,212,210)
    for s in (1,-1):
        q=p.side(s); a=-N1 if s==1 else N0; v=u-a                   # v = 0 at the end on the left as seen
        p.put(q&(v>8.2)&(v<13.4)&(z>.82)&(z<1.18),IDESKA_L); p.put(q&(v>10.6)&(v<16.6)&(z>2.56)&(z<2.88),IDESKA_L); p.put(q&poly(v,z,[(16.2,2.56),(17.0,2.56),(18.2,3.3),(17.4,3.3)]),IDESKA_L); p.put(q&(v>19.9)&(v<23.2)&(z>2.72)&(z<2.90),IDESKA_L)
    p.put(~p.flank&(z>3.2),IDESKA); return dict(after=words((2.0,.86,.44,"IDESKA",W,2.5),(21.0,.86,.44,"IDESKA",W,2.5)),roof=IDESKA,pod=IDESKA_L,door=IDESKA_L,light=0,bar=True)
def gwtr(p,d):                                                      # 841 276 at Mříč (railpictures.net 899608): orange up to the roof, green round the cab with a light green edge, white roof units
    z=p.z; p.put(z<5,GW_OR); w=1.35+.55*np.clip((z-1.0)/2.2,0,1)**1.4; c=(d<w)&(z>.98); p.put(c&p.flank,(70,176,70)); p.put((d<w-.42)&(z>1.12)&p.flank,GW_GR); p.put((~p.flank)&(z>1.16),GW_GR)
    return dict(after=words((('d',2.1),.90,.46,"GWTRAIN",WHITE,2.6),(11.4,.98,.18,"GW Train Regio",WHITE,1.8)),roof=GW_OR,pod=(200,203,203),door=GW_GR,lip=(206,62,20),light=.12)
def agilis(p,d):                                                    # VT 650 729, Burgkunstadt and the air photographs
    z=p.z; p.put(z<3.35,AG_S); c=d<1.9; p.put(c,AG_D); p.put(~p.flank,AG_D); f=~p.flank; p.put(f&(p.ay<1.34)&(z>1.20)&(z<3.30),AG_L); p.put(p.flank&(z>.79)&(z<1.03)&~c,AG_L); p.put(p.flank&(z<.63),(78,84,88))
    g=p.flank&(d>1.5)&(d<3.4)&(noise(d,z,.14,71)>.45+.25*(d-1.5))&(z>.89); p.put(g&~c,AG_D); p.put(p.flank&c&(d>1.0)&(noise(d,z,.16,72)>.72),AG_L)
    return dict(after=words((11.8,2.56,.34,"agilis",(52,60,66),1.5)),roof=(184,189,192),door=AG_L,lip=(50,54,58),light=.16)
def vogtland(p,d):                                                  # Falkenstein, Cheb: yellow doors in green portals, green line along the foot
    z=p.z; p.put(z<3.30,VB_W); p.put(p.flank&(z<.96)&(z>.65),VB_G); p.put(p.flank&(z<=.65),SKIRT); m=p.flank&(d>5.17)&(d<7.79); p.put(m&(z<3.11)&(z>.65),VB_G); p.put(p.flank&(d<1.5)&(z<.96),VB_G); p.put((~p.flank)&(z<.63),SKIRT)
    for s in (1,-1):
        c=-MID if s==1 else MID; q=p.side(s)
        for k in range(3): p.put(q&(p.seen>c-2.2)&(p.seen<c-1.6)&(np.abs(z-2.61-.11*k)<.035),VB_G)
    return dict(after=words((11.4,2.58,.26,"vogtlandbahn",(36,38,42),2.7)),roof=(196,200,201),door=VB_Y,buff="auto",lip=SKIRT,light=.2)
def oberpfalz(p,d):                                                 # 650DB (650 666 B W), Stadler Regio-Shuttle RS1.jpg
    z=p.z; p.put(z<3.35,OP_Y); p.put(z<.90,OP_G)
    for s in (1,-1):
        c=-MID if s==1 else MID; q=p.side(s)
        for k in range(3): p.put(q&(p.seen>c-1.7)&(p.seen<c-1.1)&(np.abs(z-2.61-.11*k)<.035),OP_B)
    return dict(after=words((11.9,2.58,.26,"oberpfalzbahn",OP_B,2.9)),roof=(200,202,200),door=OP_B,buff="auto",lip=OP_G,eq=(40,46,42),light=.2)
def egronet(p,d):                                                   # VT 072, Kraslice nádraží duben 2026 and Cheb 2024: light blue, darker to one end, people along the foot
    z,u=p.z,p.seen; p.put(z<3.53,EGRO); t=np.clip((MID+2-p.x)/8,0,1); w=p.flank&(noise(p.x,z,1.2,81)<t); p.put(w,EGRO2)
    q=p.flank&(z<1.29)&(z>.72)&(d>1.6); f=np.mod(u,.52); p.put(q&(np.abs(f-.26)<.11)&(z<.98+.3*noise(np.floor(u/.52)*7.1,0*z,1,83)),(226,150,30)); p.put(q&(np.abs(f-.26)<.11)&(np.mod(np.floor(u/.52),3)==1)&(z<1.16),(206,54,110)); p.put(q&(np.abs(f-.26)<.11)&(np.mod(np.floor(u/.52),4)==2)&(z<1.18),(224,228,232))
    return dict(after=words((10.4,2.58,.30,"EgroNet",WHITE,2.0),(('d',2.2),2.62,.20,"EgroNet",WHITE,1.4)),roof=(150,186,214),door=VB_Y,lip=EGRO,light=.1)
def trilex(p,d):                                                    # Trilex.jpg, 650 065: white, orange panels round the doors, dark grey foot
    z=p.z; p.put(z<3.35,VB_W); p.put(z<.74,(92,98,100)); m=p.flank&(d>4.6-.3*(z-1.81))&(d<8.4+.5*(z-1.81))&(z>1.24)&(z<2.63); p.put(m,TR_O); p.thin(p.flank&(z>.74)&(z<.85)&False,TR_O)
    p.put((~p.flank)&(z<.98),(84,90,92)); return dict(after=words((('d',8.6),2.60,.34,"trilex",TR_O,1.35),(('d',2.6),.98,.18,"Die Länderbahn",(120,126,128),1.7)),roof=(198,201,201),door=TR_O,lip=(70,74,77),light=.2)

WRAPS=("velkemezirici","jaromerice","namest","chotebor","novemestonamorave","bystricenadpernstejnem","rodinnepasy","jihlava","vysocina","trebic","zdarnadsazavou","havlickuvbrod")
LIVERIES=dict(najbrt1=lambda p,d:najbrt(p,d,WHITE),najbrt2=lambda p,d:najbrt(p,d,NAVY),velkemezirici=velkemezirici,jaromerice=jaromerice,namest=namest,chotebor=chotebor,novemestonamorave=novemestonamorave,
    bystricenadpernstejnem=bystricenadpernstejnem,rodinnepasy=rodinnepasy,jihlava=jihlava,vysocina=vysocina,trebic=trebic,zdarnadsazavou=zdarnadsazavou,havlickuvbrod=havlickuvbrod,odeg=odeg,libereckykraj=liberec,pardubickykraj=pardubicky,hzlkremovacervena=hzl,dukzelenobila=dukzb,
    pidsedocervena=pid,svetlesheda=plain,plzenskykraj=plzensky,ideska=ideska,oranzovozelena=gwtr,agilis=agilis,vogtlandbahn=vogtland,oberpfalzbahn=oberpfalz,egronet=egronet,trilex=trilex)
O=dict(V); CDS=("najbrt1","najbrt2","libereckykraj","pardubickykraj","hzlkremovacervena","dukzelenobila","pidsedocervena","svetlesheda","odeg")+WRAPS if FAM.startswith("ceske") else ()
def words(*W):
    """words set when the windows are in: (v from the left as seen or ('d', metres from either end), foot, height, text, colour, width)"""
    def after():
        for q,v,left in face2(p_[0]):
            for a,z0,h,t,c,w in W:
                for b in ((a[1],25.5-a[1]-w) if isinstance(a,tuple) else (a,)): cd(p_[0],q,v,b,z0,c,h,w) if t=="ČD" else MK.text(p_[0],q,v,p_[0].z,b,z0,h,t,c,width=w,bold=.05*h)
    return after
p_=[None]

def paint(p):
    p_[0]=p; d=depth(p.x); z=p.z; p.put(z>.05,WHITE); base=LIVERIES[LIV](p,d); O.update(base); roof=O["roof"]
    top=p.flank&(z>2.98)|(z>3.35); keep=np.zeros_like(top)
    if LIV in ("hzlkremovacervena","dukzelenobila","pardubickykraj","agilis"): keep=p.flank&(z<3.35) if LIV!="pardubickykraj" else p.flank&(z<3.00)
    if LIV in ("najbrt1","najbrt2"): keep=p.flank&(d>5.17)&(d<7.79)&(z<3.32)
    if LIV in WRAPS: keep=p.flank&(z<3.37)
    p.put(top&~keep,roof); f=~p.flank; cab=f&(z>3.20)
    if LIV in ("najbrt1",)+WRAPS: p.put(f&(z>2.81),WHITE)
    elif LIV=="najbrt2": p.put(f&(z>2.81),NAVY)
    elif LIV=="libereckykraj": p.put(cab&(p.ay<1.30)&(z<3.44),LK_RED)
    elif LIV=="oranzovozelena": p.put((d<1.9)&(z>2.9),GW_GR)
    elif LIV=="agilis": p.put((d<1.5)&(z>3.11),AG_D)
    elif LIV=="odeg": p.put((d<1.43+.5*(z-1.16))&(z>2.93),OD_Y)
    elif LIV=="egronet": p.put(cab,EGRO)
    for s in (1,-1):
        q=p.side(s)
        # cab window, the glazed bands with their slanted bars, doors
        c=poly(d,z,[(.74,3.00),(1.24,3.00),(1.24,2.20),(.40,2.20)]); p.put(q&c,BLACK,.35); p.glass(q&poly(d,z,[(.80,2.94),(1.18,2.94),(1.18,2.27),(.52,2.27)]),False)
        bars=((2.51,3.02),(4.49,4.11)); p.put(q&rr(d,z,1.43,5.14,1.45,2.56,.04),BLACK,.3); g=q&rr(d,z,2.08,5.06,1.52,2.49,.04)
        for a,b in bars: g&=np.abs(d-np.interp(z,[1.45,2.56],[b,a]))>.085
        p.glass(g); k=q&(np.abs(z-2.24)<.02)&(d>2.95)&(d<4.1); p.c[k]=lin((70,76,82))
        p.put(q&rr(d,z,7.85,30,1.29,2.39,.04),BLACK,.3); g=q&rr(d,z,7.94,30,1.36,2.32,.04)
        for a,b in ((8.29,8.70),(10.38,9.76),(11.17,11.67)): g&=np.abs(d-np.interp(z,[1.29,2.39],[b,a]))>.085
        p.glass(g); k=q&(np.abs(z-2.11)<.02)&(d>8.8)&(d<9.8); p.c[k]=lin((70,76,82))
        if O.get("bar"): b=q&rr(d,z,9.3,30,1.72,2.0,.02); p.put(b,(190,196,194),.3); p.put(q&rr(d,z,1.5,1.95,1.56,2.44,.02)&(np.mod(z,.3)<.17),(190,196,194),.3)
        leaf=q&(d>5.61)&(d<7.31)&(z>.36)&(z<2.78); p.put(leaf,O["door"],.35); O.get("door2") and p.put(leaf&(p.x>MID),O["door2"],.35)
        for a,b in ((5.85,6.23),(6.70,7.08)): p.win(q,d,a,b,.94,2.36,.05,frame=.03)
        p.put(q&(np.abs(d-6.46)<.045)&(z>.36)&(z<2.78),(30,32,36)); p.put(q&(np.abs(d-6.58)<.045)&(z>1.40)&(z<1.54),(90,190,90)); p.seam(leaf&((np.abs(d-5.64)<.025)|(np.abs(d-7.28)<.025)|(z>2.74)),.55)
        for a in (3.75,8.30): v=q&rr(d,z,a,a+.84,2.72,2.91,.02); p.c[v]*=np.where(np.sin(d[v]*70)>0,.62,.38)[:,None]
        p.put(q&(np.hypot(d-3.0,z-2.80)<.05),(60,62,66))
        for a in (1.43,5.17,7.79): p.seam((np.abs(d-a)<.018)&(p.flank|(z>3.11)),.45)
        p.put(q&(d>1.9)&(d<5)&(z>.59)&(z<.70)&(noise(d,z,.10,11)>.62),(120,122,126)); p.put(q&(z>.52)&(z<.63)&(d>8)&(noise(d,z,.12,12)>.66),(120,122,126))
    O.get("after") and O["after"]()
    # the face: heights and widths from "17.05.13 Lanškroun 841.016"; the screen widens upwards
    f=p.fr|p.re; ay=p.ay; e=np.where(p.nx>0,1,-1); yy=p.y*e; lo,hi=1.76,3.28; hw=np.interp(z,[lo,hi],[1.07,1.23]); rad=.13; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(lo+rad-z,z-hi+rad),0); ws=f&(z>lo)&(z<hi)&(cx*cx+cz*cz<rad*rad)
    p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>lo+.07)&(z<3.05); p.put(g,(62,74,86),.06); p.put(g&(z>2.78),(122,132,138),.15); p.put(g&(z<2.40)&(z>2.12)&(ay<.72),(88,112,136),.3); p.put(g&(z<=2.12),(74,80,87),.4)
    a,b=(1.86,2.04) if LIV in ("najbrt1",)+WRAPS else (3.09,3.24); q=ws&(ay<.58)&(z>a)&(z<b); p.put(q,(34,24,22),.2); p.put(q&(ay<.50)&(z>a+.03)&(z<b-.03)&(noise(p.y,z,.06,3)>.46),(230,120,40))
    if LIV!="ideska": p.put(f&(np.hypot(ay,z-(3.17 if a<3 else 3.36))<.08),(212,212,202),.1)
    p.put(ws&(np.abs(yy-.05-(z-lo)*.75)<.022)&(z<2.6),(16,16,18))                                                       # wiper
    dark=LIV in ("svetlesheda","hzlkremovacervena","dukzelenobila","pardubickykraj","pidsedocervena","odeg","trilex","vogtlandbahn","oberpfalzbahn","agilis")
    p.put(f&(yy<-.20)&(yy>-.64)&(z>1.48)&(z<1.64)&(np.sin(z*80)>0),(22,42,84) if not dark else (74,78,84)); c_=(36,40,60) if dark else (238,240,242); LIV in CDS and (cdlogo(p,f,yy,z,.30,1.48,.18,c_),MK.text(p,f,yy,z,-.66,1.685,.065,{"840":"840 010-2","841":"841 005-2","841_2":"841 201-7","841_3":"841 301-5"}.get(FAM.split("/")[1],""),c_,width=.46))
    p.lamp(.92,1.59,.10,ring=.04); p.put(f&(np.abs(ay-.92)<.085)&(z>1.39)&(z<1.47),(206,208,206),.1)
    eq=f&(ay<.96)&(z>.37)&(z<1.20)&~((ay>.66)&(z>1.08)); p.put(eq,(92,98,100) if FAM.endswith("841_3") else O["eq"],.6); p.seam(eq&(np.abs(z-.76)<.02),.5); p.put(eq&(z>1.02)&(ay<.62),(24,25,28)); p.put(f&(z<.38)&(ay<1.05),O["lip"],.45)
    for s in (-1,1): p.seam(p.flank&(p.sg==s)&(d<1.5)&(d>.4)&(np.abs(z-.84-.10*(d-.4))<.012),.7)
    p.seam((np.abs(z-2.88)<.010)&p.flank,.85); p.weather(3.09,light=O["light"],soot=[(N0+5.6,.55,1.0,.5,.35),(N1-5.6,-.55,1.0,.5,.35),(MID,0,2.2,.7,.12)],ends=(N0+1.4,N1-1.4))
def cut(x,y,z): return z<sill(depth(x))

def car():
    O.clear(); O.update(V); late=FAM.endswith("841_3"); hull(SEC,front,rear,paint,cut); roof=O["roof"]; pod=O["pod"] or tuple(int(min(255,c*1.03)) for c in roof); dark=sum(pod)<330
    if late: O["buff"]="auto"
    for e in (-1,1):
        X=MID+e*(MID-.45-6.1); box(X-1.75,X+1.75,-1.0,1.0,3.48,3.69,pod,.5,.06); box(X-1.5,X+1.5,-.86,.86,3.67,3.76,pod,.5,.03)     # air conditioning over the doors
        for k in range(6): fan(X-1.0+k*.40,(k-2.5)*.06*e,3.77,.30)
        for y in (-.62,.62): box(X-1.1,X+1.1,y-.05,y+.05,3.755,3.775,(40,42,46) if not dark else (12,16,30))
        if late: box(X-1.5,X+1.2,-.7,.7,3.74,3.98,(136,142,144),.5,.06); prim("cyl",(X+e*1.9,.3*e,3.78),(.22,.22,.34),(150,140,128),.4)
        horn(MID+e*(MID-2.25),.42*e,3.66,e); prim("cyl",(MID+e*(MID-1.95),-.25*e,3.66),(.10,.10,.16),(60,62,66),.5)
        x=MID+e*MID; n=MID+e*(N1-MID)
        if O["buff"]=="rect": buffers(x,e,z=1.04,y=.875,rect=True,col=(50,51,53),reach=.62); hook(x,e,1.0)
        else: auto_coupler(x,e,.98); box(min(n-e*.05,n-e*.30),max(n-e*.05,n-e*.30),-.74,.74,.62,1.14,(20,21,23),.8)
        bogie(MID+e*8.55,1.8); box(min(n-e*.4,n-e*1.5),max(n-e*.4,n-e*1.5),-1.2,1.2,.30,.9,(26,26,28))
    prim("cyl",(MID+2.6,-.3,3.64),(.42,.42,.16),pod,.5); box(MID+.9,MID+1.5,-.3,.15,3.59,3.625,(34,36,40)); box(MID-2.9,MID-2.3,.1,.5,3.59,3.67,pod,.5,.02)
    for X in (MID-4.6,MID,MID+4.6): box(X-.015,X+.015,-1.1,1.1,3.55,3.606,tuple(int(c*.6) for c in roof))
    box(5.7,L-5.7,-1.25,1.25,.30,.85,(20,20,21)); box(8.2,11.4,-1.3,1.3,.18,.42,(36,36,37),.8,.05); box(14.4,17.2,-1.3,1.3,.18,.42,(36,36,37),.8,.05); box(1.8,L-1.8,-1.2,1.2,.72,1.0,(18,18,19))

run([(car,L,False)],check=dict(side=(MID,2.0,27),photos=[("front",(L+9,-5.2,2.2),(L-2.5,-.2,2.0),50),("roof",(L+30,-26,46),(MID,0,2),95)]))

# Stadler Regio-Shuttle RS1: ČD 840, 841, 841.2, 841.3, GW Train Regio 841.2, agilis and Die Länderbahn 650.
# One car with a cab at each end, 24.6 m between the noses, 25.5 m over the buffers; turned round it is the same.
# Measured on a broadside photograph, its perspective solved from the symmetry of the car (0.6 px): Commons "Světlá nad
# Sázavou, jednotka 841 222 (01)". Front: "840 010 Tanvald 1", "RS1 841 206 31. 10. 2023". Roof: the air photograph
# "Kirchehrenbach Agilis Luftbild -20230528-RM-155652". Liveries: see each function.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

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
def najbrt(p,d,roof):                                               # 840 010 Tanvald 1 (the first, with the light roof), 841.223
    z=p.z; p.put(z<2.89,SKY); p.put(z<1.29,NAVY); p.put(z<1.06,WHITE); m=p.flank&(d>5.17)&(d<7.79); p.put(m&(z<3.32),TBLUE); p.put((~p.flank)&(z<1.33)&(z>1.10),NAVY)
    if roof==NAVY: p.put(p.flank&(z>2.85)&(z<2.94),WHITE)
    for s in (1,-1):
        u=p.seen; c=MID; q=p.side(s); a=(lambda v:-v) if s==1 else (lambda v:v)
        x0=a(c+(1 if s==1 else -1)*1.6); p.put(q&rr(u,z,x0-.30,x0+.30,.66,.92,.04),(190,30,34)); p.word(q,u,x0-3.2,x0-1.4,.68,.90,NAVY)
    return dict(roof=roof,door=TBLUE,light=.2 if roof==WHITE else 0)
def town(p,d):                                                      # the wrapped 841: front, roof and sill stay Najbrt
    najbrt(p,d,WHITE); p.put(p.flank&(p.z<.92),WHITE); return dict(roof=WHITE)
def wrap(p): return p.flank&(p.z>.89)&(p.z<2.98)
def blobs(p,m,cols,size,seed,much=.5):
    """patches of several colours, for photographs and drawings on a wrap"""
    for i,col in enumerate(cols): p.put(m&(noise(p.seen,p.z*1.2,size,seed+i)>much+.04*i),col)
def velkemezirici(p,d):                                             # 841 002, vlaky.net 5377 and trainphotosczech 2021: red, a red and white sunburst over both cab sections, white foot
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); R=(190,14,26); p.put(m,R); p.put(m&(z<1.04+.09*np.sin(u*.55)),WHITE)
    a=np.arctan2(z-1.0,d-1.2); p.put(m&(d<5.17)&(np.sin(a*15+1)>0)&(z>.98),WHITE)
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-1.9,c+2.4,2.60,2.86,WHITE,size=.13); p.put(q&band(u,z,[c+2.4,c+3.0,c+3.7],[1.3,2.55,1.5],.16),WHITE); p.word(q,u,c-3.0,c+1.6,1.06,1.24,WHITE,size=.10)
    return {**V,"door":(120,14,24)}
def jaromerice(p,d):                                                # 841 006, photographs in Havlíčkův Brod: night blue, ochre castle, red blocks at the doors
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,(24,52,112)); lo=m&(z<1.81); p.put(lo,(24,22,24)); p.put(m&(d<4.2)&(z<2.46)&(z>.89),(26,23,24))
    w=m&(z>2.42)&(z<2.81)&(noise(u,z*.3,.55,41)>.50); p.put(w,(186,140,78)); p.put(w&(np.sin(u*9)>.5)&(z<2.69),(104,72,44)); p.put(m&(z<1.37)&(z>.93)&(noise(u,z*.3,.30,44)>.55),(176,112,38))
    p.put(m&(d>5.0)&(d<7.95)&(z<2.93),(196,54,24)); return {**V,"door":(28,27,30)}
def namest(p,d):                                                    # 841 008: green and blue shreds, woods at one cab
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); G=(16,112,62); B=(26,62,146); p.put(m,G); p.put(m&(np.sin((u+z*.8)*1.15)+.5*np.sin((u-z*.6)*2.3)>.35),B)
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-3.4,c+3.0,2.54,2.83,WHITE,size=.12); p.word(q,u,c-3.0,c-1.2,1.00,1.20,WHITE)
    w=m&(d<4.6)&(p.x>MID); p.put(w,(44,64,30)); p.put(w&(noise(u,z,.35,47)>.5),(82,104,44)); p.put(w&(z>2.60),(62,104,166)); return {**V,"door":(26,28,32)}
def chotebor(p,d):                                                  # 841 009: lime above, the rocky gorge of the Doubrava below the windows
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); G=(150,188,20); p.put(m,G); lo=m&(z<1.55)&((d>7.9)|(d<5.0)); p.put(lo,(48,38,30)); p.put(lo&(noise(u,z,.22,51)>.52),(112,100,86)); p.put(lo&(noise(u*.6,z*2,.20,52)>.66),(186,190,188))
    w=m&(d<4.9)&(p.x<MID)&(noise(u,z,.9,53)>.42); p.put(w,(56,62,26)); p.put(w&(noise(u,z,.24,54)>.52),(120,112,84))
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.word(q,u,c-3.2,c+3.6,2.57,2.83,(24,30,20),size=.12)
    return {**V,"door":(128,160,24)}
def novemestonamorave(p,d):                                         # 841 010: a blue cab, big coloured rings on white, red signs over the doors
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,WHITE); e=p.x>MID; c=m&e&(d<5.1); p.put(c,(24,96,178)); p.put(c&(noise(u,z,.9,61)>.58),(22,150,190))
    for i,(x,y,r,col) in enumerate(((3.1,1.6,.62,(206,58,36)),(4.2,2.62,.50,(40,132,64)),(2.2,2.5,.36,(228,150,26)),(4.5,1.25,.42,(22,140,180)),(1.5,1.3,.34,(150,36,110)),(9.1,1.15,.34,(206,58,36)),(10.1,1.2,.26,(40,132,64)),(11.0,1.15,.36,(22,120,186)),(12.1,1.2,.28,(228,150,26)),(8.4,1.2,.24,(150,36,110)),(9.0,2.8,.26,(40,132,64)),(11.8,2.8,.24,(206,58,36)))):
        D=np.hypot(d-x,z-y); p.put(m&(D<r),col); p.put(m&(D<r*.68),WHITE if i%3 else (70,62,70)); p.put(m&(D<r*.4),col)
    r=m&(z>2.52)&(z<2.93); p.put(r&(d>5.3)&(d<6.9),(200,24,40)); p.put(r&(d>10.6)&(d<11.6),(200,24,40)); return {**V,"door":(34,36,42)}
def bystricenadpernstejnem(p,d):                                    # 841 011: a map, yellow plain, green hills over the windows, blue end and doors
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); Y=(212,198,18); G=(40,138,48); p.put(m,Y); h=2.58+.30*np.sin(u*.9)+.13*np.sin(u*2.3+1); p.put(m&(z<h)&(z>2.09),G); p.put(m&(z<h-.22)&(z>2.09)&(np.sin(u*.9+2)>.6),(26,112,50))
    p.put(m&(z<1.26+.10*np.sin(u*1.3))&(z>.89),G); p.put(m&(z<1.11)&(np.sin(u*.8)>.55),(30,104,184)); p.put(m&(z>2.55)&(np.hypot((np.mod(u,5.2)-2.6),(z-2.70)*3)<.55),(36,120,190))
    e=m&(d<2.6)&(p.x<MID); p.put(e&(z>1.81),(30,110,190)); return {**V,"door":(28,102,182)}
def rodinnepasy(p,d):                                               # 841 012: gold, burgundy round the doors, large figures
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,(222,158,34)); p.put(m&(d>4.95)&(d<8.0),(112,22,44)); p.put(m&(d>10.0)&(z>2.37),(112,22,44))
    for x,w in ((3.3,.55),(2.2,.42),(9.3,.5),(11.2,.45)): p.put(m&(np.abs(d-x)<w*np.interp(z,[.9,1.9,2.4,3.0],[1,.9,.55,.35])),(52,34,66)); p.put(m&(np.hypot(d-x,z-2.42)<.26),(214,160,130)); p.put(m&(np.hypot((d-x)*.8,z-2.05)<.20),(206,30,76))
    p.word(m,d,2.8,4.6,2.68,2.89,(112,22,44),size=.14); p.put(m&(z<1.09)&(d<4.9),WHITE); return {**V,"door":(104,20,42)}
def jihlava(p,d):                                                   # 841 013: one end green, one grey, red round the windows, white below
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); R=(186,20,44); p.put(m,WHITE); p.put(m&(z>1.26),R); p.put(m&(z>2.60)&(np.abs(np.mod(u,1.3)-.65)<.42-(z-2.60)*1.0),(226,120,110))
    e=m&(d<5.17); p.put(e&(p.x>MID),(146,186,36)); p.put(e&(p.x<MID),(168,166,160)); t=e&(p.x>MID)&(np.abs(d-2.2)<(2.0-z)*.5)&(z>1.16)&(z<1.91); p.put(t,(96,140,30)); p.put(e&(z>2.60)&(d>3.6),R)
    p.put(m&(d>5.17)&(d<7.79)&(z<2.79),(196,186,186)); return {**V,"door":(182,178,180)}
def vysocina(p,d):                                                  # 841 014: violet blue and green slants, a town panorama along the windows
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); B=(42,52,142); G=(66,158,58); p.put(m,B); p.put(m&(np.mod(u+z*.9,6.4)<2.9),G); p.put(m&(z<1.35),G)
    w=m&(z>1.35)&(z<2.57)&((d>7.79)|(d<5.17)); p.put(w,(150,158,168)); q=w&(z<1.35+.42*(.6+.5*np.abs(np.mod(u*1.1,1)-.5)*2)); p.put(q,(196,176,140)); p.put(q&(np.mod(u*1.1,2)<1),(176,112,92)); p.put(q&(np.mod(u*1.1,3)<1),(206,196,172))
    p.put(m&(z<1.07),WHITE); return {**V,"door":(36,60,160)}
def trebic(p,d):                                                    # 841 003, vlaky.net 5820: pale above with the red block of the town, photographs of the old town from the glass down to a white sill
    V=town(p,d); u,z=p.seen,p.z; m=wrap(p); p.put(m,(206,204,194)); lo=m&(z<1.95)&(z>1.02)&((d>7.79)|(d<5.17)); p.put(lo,(168,118,66)); p.put(lo&(noise(u,z,.62,71)>.52),(112,74,48)); p.put(lo&(noise(u*.8,z*1.6,.34,72)>.60),(206,182,140)); p.put(lo&(noise(u,z,.9,73)>.60),(36,88,150)); p.put(lo&(z<1.22)&(noise(u,z,.3,74)>.5),(74,92,44))
    for s in (1,-1): c=-MID if s==1 else MID; q=p.side(s); p.put(q&rr(u,z,c-3.9,c-2.5,2.52,2.90,.03),(196,24,44)); p.word(q,u,c-3.7,c-2.7,2.62,2.80,WHITE,size=.10); p.word(q,u,c-2.0,c+3.0,2.60,2.84,(40,62,92),size=.13)
    return {**V,"door":(196,194,182)}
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
    p.word(p.flank,d,8.6,11.6,2.55,2.81,(40,60,50),size=.13); return dict(roof=(196,200,202),door=OD_Y,lip=OD_G,light=.2)
def liberec(p,d):                                                   # IDOL, 840 005 at Vesec (zdopravy.cz, 30 June 2026): white, red doors, a red mask round the screen, red route lines and rings
    z=p.z; p.put(z<3.2,WHITE); p.put(p.flank&(z<.56),LK_RED); f=~p.flank; p.put(f&(p.ay<np.interp(z,[1.3,3.3],[1.20,1.36])),LK_RED); p.put(f&(z<1.30),WHITE); p.put(f&(z<.60),LK_RED); p.put(f&(z<1.30)&(z>1.16)&(p.ay<1.15),LK_RED)
    for s in (1,-1):
        q=p.side(s)
        for x,y,r in ((1.85,1.35,.36),(4.55,.98,.20),(9.3,2.72,.13),(11.3,.98,.16)): D=np.hypot(d-x,z-y); p.put(q&(D<r+.06),WHITE); p.put(q&(np.abs(D-r)<.045),LK_RED); p.put(q&(np.abs(d-x)<r*.38)&(np.abs(z-y)<r*.55),LK_RED)
        for a,b,c,e in ((2.2,1.22,2.75,.98),(2.75,.98,4.35,.98),(2.0,2.78,3.0,3.10),(3.0,2.78,4.6,2.78),(9.4,2.72,11.9,2.72),(8.2,.98,11.1,.98)):
            t=np.clip((d-a)/(c-a),0,1); p.put(q&(d>min(a,c))&(d<max(a,c))&(np.abs(z-(b+(e-b)*t))<.032),LK_RED)
        p.word(q,d,8.2,9.1,2.62,2.84,LK_RED,size=.10)
    return dict(roof=(198,202,204),door=LK_RED,lip=YEL,light=.2)
def pardubicky(p,d):                                                # navy roof, red line, white body, yellow doors in navy, navy foot
    z=p.z; p.put(z<2.89,WHITE); p.thin(p.flank&(z>2.81)&(z<3.00),RED); p.put(z<.79,NAVY); p.put((~p.flank)&(z<1.09),NAVY); p.put(p.flank&(d>5.17)&(d<7.79)&(z<2.81),NAVY)
    for s in (1,-1): c=-MID if s==1 else MID; p.word(p.side(s),p.seen,c-2.4,c+.4,.90,1.13,NAVY)
    return dict(roof=NAVY,pod=(200,204,208),door=PK_DOOR,light=0)
def panels(p,d,body,panel,foot,roof):
    """HzL and DÚK: a slanted panel round each door, leaning to the right at the top on both sides"""
    z,u=p.z,p.seen; p.put(z<3.35,body); p.put(p.flank&(z<.83),foot)
    for s in (1,-1):
        for c in (N0+6.48,N1-6.48): v=(u-(-s*c)); p.put(p.side(s)&(v>-2.02+(z-1.81)*.62*(v<0))&(v<2.02+(z-1.81)*.62*(v>0))&(z<3.41),panel)
    p.put((z>=3.35)&(~p.flank),body); return dict(roof=roof)
def hzl(p,d):                                                       # Světlá nad Sázavou, jednotka 841 222 (01)
    o=panels(p,d,HZL,HZL_R,HZL_R,HZL); p.put((~p.flank)&(p.z<1.11),HZL_R); u=p.seen
    for s in (1,-1): p.word(p.side(s),d,2.3,4.0,1.00,1.24,(38,40,44))
    return {**o,"door":(150,18,38),"lip":HZL_R,"eq":(120,26,36),"light":.18}
def dukzb(p,d):                                                     # CD 841 202 Ustek 10 24, RS1 841 206: the light mask has green corners
    o=panels(p,d,DUK,DUK_L,DUK_L,(196,202,202)); z=p.z; f=~p.flank; p.put(f&(p.ay<np.interp(z,[1.33,3.3],[1.18,1.32]))&(z>1.33),DUK_L); p.put(f&(z<.90),DUK_L); p.put((~p.flank)&(z>3.22),DUK_L); p.put(p.flank&(z>2.98),(196,202,202))
    for s in (1,-1): p.word(p.side(s),d,2.3,3.8,1.03,1.24,WHITE); q=p.side(s)&(np.abs(d-8.3)<.34)&(z>1.44)&(z<2.55); p.put(q&(np.abs(np.hypot(d-8.3,(z-1.91))-.24)<.06),(28,34,36))
    return {**o,"door":(186,194,193),"lip":DUK_L,"eq":(150,158,157),"light":.2}
def pid(p,d):                                                       # 841 224 at Benešov, 841 303 (zdopravy.cz, 20 April 2024 and 9 April 2025): a red block between cab and door, red right half of the face
    z=p.z; p.put(z<5,PID_GREY); p.put(p.flank&(d>1.43)&(d<5.17)&(z<3.26),RED); f=~p.flank; p.put(f&(p.y*np.sign(p.nx)>.02)&(z<1.76)&(p.ay<1.24),RED); p.put(f&(z<1.12),(150,156,158))
    for s in (1,-1): q=p.side(s); p.word(q,p.seen-np.round(p.seen/40),*((-MID-4.3,-MID-3.3) if s==1 else (MID-4.3,MID-3.3)),.84,1.16,RED,size=.12); p.word(q,d,10.0,11.5,.90,1.12,(40,42,48)); p.word(q,d,8.6,10.6,2.68,2.84,RED,size=.09)
    return dict(roof=PID_ROOF,door=(66,70,74),light=.24)
def plain(p,d):                                                     # 841.225-227
    p.put(p.z<3.39,LGREY); p.put((~p.flank)&(p.z<1.07),(70,73,77))
    for s in (1,-1): p.word(p.side(s),d,2.3,4.0,1.03,1.28,(44,48,56))
    return dict(roof=LGREY,door=(176,181,185),light=.2)
def plzensky(p,d):                                                  # RS1 v na Karlovarském dolním nádraží: white C round the cab, grey foot
    z=p.z; p.put(z<3.11,PL_BLUE); c=(d<1.62-.5*np.clip((1.9-z)/1.0,0,1)**2)&(z>1.13); p.put(c&p.flank,PL_WHITE); p.put((~p.flank)&(z>1.21),PL_WHITE); p.put((~p.flank)&(z<1.65)&(p.ay<1.0),PL_BLUE); p.put(p.flank&(z<.85),SKIRT); p.put((~p.flank)&(z<.98),PL_BLUE)
    for s in (1,-1):
        q=p.side(s)&(z>.89)&(z<3.02)
        for off,col in ((0,(52,150,84)),(.24,(236,184,40)),(-.24,(222,226,230))): p.put(q&band(d,z+off*.9,[1.9,3.0,4.3,5.1],[1.1,1.3,2.0,3.1],.16)&(d<5.1),col)
        c=-MID if s==1 else MID; p.word(q,p.seen,c-1.2,c+1.4,.96,1.18,WHITE)
    return dict(roof=PL_WHITE,door=PL_DOOR,light=.24)
def ideska(p,d):                                                    # 841 277 at Třísov (railpictures.net 898014): teal all over, bright green doors, roof units and bars, white bar on the glass, big IDESKA by the cabs
    z,u=p.z,p.seen; p.put(z<5,IDESKA); W=(206,212,210)
    for s in (1,-1):
        q=p.side(s); a=-N1 if s==1 else N0; v=u-a                   # v = 0 at the end on the left as seen
        p.put(q&(v>8.2)&(v<13.4)&(z>.82)&(z<1.18),IDESKA_L); p.put(q&(v>10.6)&(v<16.6)&(z>2.56)&(z<2.88),IDESKA_L); p.put(q&poly(v,z,[(16.2,2.56),(17.0,2.56),(18.2,3.3),(17.4,3.3)]),IDESKA_L); p.put(q&(v>19.9)&(v<23.2)&(z>2.72)&(z<2.90),IDESKA_L)
        for x,w in ((2.0,2.6),(20.0,2.6)): p.word(q,v,x,x+w,.84,1.32,W,size=.17,much=.40)
    p.put(~p.flank&(z>3.2),IDESKA); return dict(roof=IDESKA,pod=IDESKA_L,door=IDESKA_L,light=0,bar=True)
def gwtr(p,d):                                                      # 841 276 at Mříč (railpictures.net 899608): orange up to the roof, green round the cab with a light green edge, white roof units
    z=p.z; p.put(z<5,GW_OR); w=1.35+.55*np.clip((z-1.0)/2.2,0,1)**1.4; c=(d<w)&(z>.98); p.put(c&p.flank,(70,176,70)); p.put((d<w-.42)&(z>1.12)&p.flank,GW_GR); p.put((~p.flank)&(z>1.16),GW_GR)
    for s in (1,-1): p.word(p.side(s),d,2.2,4.6,.92,1.34,WHITE,size=.17,much=.40); p.word(p.side(s),d,10.6,11.8,.96,1.16,WHITE)
    return dict(roof=GW_OR,pod=(200,203,203),door=GW_GR,lip=(206,62,20),light=.12)
def agilis(p,d):                                                    # VT 650 729, Burgkunstadt and the air photographs
    z=p.z; p.put(z<3.35,AG_S); c=d<1.9; p.put(c,AG_D); p.put(~p.flank,AG_D); f=~p.flank; p.put(f&(p.ay<1.34)&(z>1.20)&(z<3.30),AG_L); p.put(p.flank&(z>.79)&(z<1.03)&~c,AG_L); p.put(p.flank&(z<.63),(78,84,88))
    g=p.flank&(d>1.5)&(d<3.4)&(noise(d,z,.14,71)>.45+.25*(d-1.5))&(z>.89); p.put(g&~c,AG_D); p.put(p.flank&c&(d>1.0)&(noise(d,z,.16,72)>.72),AG_L)
    for s in (1,-1): c0=-MID if s==1 else MID; p.word(p.side(s),p.seen,c0-1.2,c0+1.2,2.59,2.85,(52,60,66),size=.12)
    return dict(roof=(184,189,192),door=AG_L,lip=(50,54,58),light=.16)
def vogtland(p,d):                                                  # Falkenstein, Cheb: yellow doors in green portals, green line along the foot
    z=p.z; p.put(z<3.30,VB_W); p.put(p.flank&(z<.96)&(z>.65),VB_G); p.put(p.flank&(z<=.65),SKIRT); m=p.flank&(d>5.17)&(d<7.79); p.put(m&(z<3.11)&(z>.65),VB_G); p.put(p.flank&(d<1.5)&(z<.96),VB_G); p.put((~p.flank)&(z<.63),SKIRT)
    for s in (1,-1):
        c=-MID if s==1 else MID; q=p.side(s); p.word(q,p.seen,c-1.4,c+2.2,2.59,2.83,(36,38,42),size=.12)
        for k in range(3): p.put(q&(p.seen>c-2.2)&(p.seen<c-1.6)&(np.abs(z-2.61-.11*k)<.035),VB_G)
    return dict(roof=(196,200,201),door=VB_Y,buff="auto",lip=SKIRT,light=.2)
def oberpfalz(p,d):                                                 # 650DB (650 666 B W), Stadler Regio-Shuttle RS1.jpg
    z=p.z; p.put(z<3.35,OP_Y); p.put(z<.90,OP_G)
    for s in (1,-1):
        c=-MID if s==1 else MID; q=p.side(s); p.word(q,p.seen,c-.9,c+2.4,2.59,2.85,OP_B,size=.12)
        for k in range(3): p.put(q&(p.seen>c-1.7)&(p.seen<c-1.1)&(np.abs(z-2.61-.11*k)<.035),OP_B)
    return dict(roof=(200,202,200),door=OP_B,buff="auto",lip=OP_G,eq=(40,46,42),light=.2)
def egronet(p,d):                                                   # VT 072, Kraslice nádraží duben 2026 and Cheb 2024: light blue, darker to one end, people along the foot
    z,u=p.z,p.seen; p.put(z<3.53,EGRO); t=np.clip((MID+2-p.x)/8,0,1); w=p.flank&(noise(p.x,z,1.2,81)<t); p.put(w,EGRO2)
    q=p.flank&(z<1.29)&(z>.72)&(d>1.6); f=np.mod(u,.52); p.put(q&(np.abs(f-.26)<.11)&(z<.98+.3*noise(np.floor(u/.52)*7.1,0*z,1,83)),(226,150,30)); p.put(q&(np.abs(f-.26)<.11)&(np.mod(np.floor(u/.52),3)==1)&(z<1.16),(206,54,110)); p.put(q&(np.abs(f-.26)<.11)&(np.mod(np.floor(u/.52),4)==2)&(z<1.18),(224,228,232))
    for s in (1,-1): c=-MID if s==1 else MID; k=p.side(s); p.word(k,u,c-2.4,c+1.0,2.59,2.85,WHITE,size=.12); p.word(k,d,2.2,4.6,2.63,2.83,WHITE,size=.12); p.word(k,u,c-3.0,c+3.0,1.03,1.26,(60,170,70),size=.13,much=.6)
    return dict(roof=(150,186,214),door=VB_Y,lip=EGRO,light=.1)
def trilex(p,d):                                                    # Trilex.jpg, 650 065: white, orange panels round the doors, dark grey foot
    z=p.z; p.put(z<3.35,VB_W); p.put(z<.74,(92,98,100)); m=p.flank&(d>4.6-.3*(z-1.81))&(d<8.4+.5*(z-1.81))&(z>1.24)&(z<2.63); p.put(m,TR_O); p.thin(p.flank&(z>.74)&(z<.85)&False,TR_O)
    for s in (1,-1): p.word(p.side(s),d,8.5,10.4,2.63,2.89,TR_O,size=.12); p.word(p.side(s),d,2.6,4.2,1.00,1.16,(120,126,128))
    p.put((~p.flank)&(z<.98),(84,90,92)); return dict(roof=(198,201,201),door=TR_O,lip=(70,74,77),light=.2)

WRAPS=("velkemezirici","jaromerice","namest","chotebor","novemestonamorave","bystricenadpernstejnem","rodinnepasy","jihlava","vysocina","trebic","zdarnadsazavou","havlickuvbrod")
LIVERIES=dict(najbrt1=lambda p,d:najbrt(p,d,WHITE),najbrt2=lambda p,d:najbrt(p,d,NAVY),velkemezirici=velkemezirici,jaromerice=jaromerice,namest=namest,chotebor=chotebor,novemestonamorave=novemestonamorave,
    bystricenadpernstejnem=bystricenadpernstejnem,rodinnepasy=rodinnepasy,jihlava=jihlava,vysocina=vysocina,trebic=trebic,zdarnadsazavou=zdarnadsazavou,havlickuvbrod=havlickuvbrod,odeg=odeg,libereckykraj=liberec,pardubickykraj=pardubicky,hzlkremovacervena=hzl,dukzelenobila=dukzb,
    pidsedocervena=pid,svetlesheda=plain,plzenskykraj=plzensky,ideska=ideska,oranzovozelena=gwtr,agilis=agilis,vogtlandbahn=vogtland,oberpfalzbahn=oberpfalz,egronet=egronet,trilex=trilex)
O=dict(V)

def paint(p):
    d=depth(p.x); z=p.z; p.put(z>.05,WHITE); base=LIVERIES[LIV](p,d); O.update(base); roof=O["roof"]
    top=p.flank&(z>2.98)|(z>3.35); keep=np.zeros_like(top)
    if LIV in ("hzlkremovacervena","dukzelenobila","pardubickykraj","agilis"): keep=p.flank&(z<3.35) if LIV!="pardubickykraj" else p.flank&(z<3.00)
    if LIV in ("najbrt1","najbrt2"): keep=p.flank&(d>5.17)&(d<7.79)&(z<3.32)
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
        leaf=q&(d>5.61)&(d<7.31)&(z>.36)&(z<2.78); p.put(leaf,O["door"],.35)
        for a,b in ((5.85,6.23),(6.70,7.08)): p.win(q,d,a,b,.94,2.36,.05,frame=.03)
        p.put(q&(np.abs(d-6.46)<.045)&(z>.36)&(z<2.78),(30,32,36)); p.put(q&(np.abs(d-6.58)<.045)&(z>1.40)&(z<1.54),(90,190,90)); p.seam(leaf&((np.abs(d-5.64)<.025)|(np.abs(d-7.28)<.025)|(z>2.74)),.55)
        for a in (3.75,8.30): v=q&rr(d,z,a,a+.84,2.72,2.91,.02); p.c[v]*=np.where(np.sin(d[v]*70)>0,.62,.38)[:,None]
        p.put(q&(np.hypot(d-3.0,z-2.80)<.05),(60,62,66))
        for a in (1.43,5.17,7.79): p.seam((np.abs(d-a)<.018)&(p.flank|(z>3.11)),.45)
        p.put(q&(d>1.9)&(d<5)&(z>.59)&(z<.70)&(noise(d,z,.10,11)>.62),(120,122,126)); p.put(q&(z>.52)&(z<.63)&(d>8)&(noise(d,z,.12,12)>.66),(120,122,126))
    # the face: heights and widths from "17.05.13 Lanškroun 841.016"; the screen widens upwards
    f=p.fr|p.re; ay=p.ay; e=np.where(p.nx>0,1,-1); yy=p.y*e; lo,hi=1.76,3.28; hw=np.interp(z,[lo,hi],[1.07,1.23]); rad=.13; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(lo+rad-z,z-hi+rad),0); ws=f&(z>lo)&(z<hi)&(cx*cx+cz*cz<rad*rad)
    p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>lo+.07)&(z<3.05); p.put(g,(62,74,86),.06); p.put(g&(z>2.78),(122,132,138),.15); p.put(g&(z<2.40)&(z>2.12)&(ay<.72),(88,112,136),.3); p.put(g&(z<=2.12),(74,80,87),.4)
    a,b=(1.86,2.04) if LIV in ("najbrt1",)+WRAPS else (3.09,3.24); q=ws&(ay<.58)&(z>a)&(z<b); p.put(q,(34,24,22),.2); p.put(q&(ay<.50)&(z>a+.03)&(z<b-.03)&(noise(p.y,z,.06,3)>.46),(230,120,40))
    if LIV!="ideska": p.put(f&(np.hypot(ay,z-(3.17 if a<3 else 3.36))<.08),(212,212,202),.1)
    p.put(ws&(np.abs(yy-.05-(z-lo)*.75)<.022)&(z<2.6),(16,16,18))                                                       # wiper
    dark=LIV in ("svetlesheda","hzlkremovacervena","dukzelenobila","pardubickykraj","pidsedocervena","odeg","trilex","vogtlandbahn","oberpfalzbahn","agilis")
    p.put(f&(yy<-.20)&(yy>-.64)&(z>1.48)&(z<1.64)&(np.sin(z*80)>0),(22,42,84) if not dark else (74,78,84)); p.put(f&(yy>.30)&(yy<.58)&(z>1.48)&(z<1.66)&(noise(p.y,z,.07,5)>.25),(36,40,60) if dark else (238,240,242))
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

# Pragoimex Vario on the frame of the T3: LF, LFR.E, LFR.S, LF plus, LF plus/o, LF2, LF2 plus, LF3, LF3/2 (the EVOs and the Plzeň LF2/2 IN are in evo.py).
# Measured on photographs (measure/variolf.py, variolf23.py; Wikimedia Commons): "Ostrava (8522078608)" (1329), "Olomouc, Vario LF+O č. 108 and 107",
# "Ostrava, Vario LF2R.S č. 1402", "Vario LF3.E 1602", "Ostrava, Vario LF3.E č. 1601"; faces after "Olomouc tram 2022 06", "Ostrava, Vario LF3-2.E č. 1653".
# The scale along the car is set by the published bogie spacing of 7.5 m and the lengths of 22.6 and 30.1 m: then the car is the same seen from either end, within 5 cm.
# Like every T3 the body narrows towards its ends from the inner edge of the end doors on (17 cm a metre), so the face is only some 1.8 m wide.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); G0=.50
LF3=N.startswith("variolf3"); LF2=N.startswith(("variolf2","vario_lf2")); BACK=N.endswith("_o"); BOTH=N=="variolf3_s2"      # BACK: a pair coupled back to back, doors on both sides; BOTH: a cab at both ends
B=30.1 if LF3 else 22.6 if LF2 else 15.1; J=(11.3,18.8) if LF3 else (11.3,) if LF2 else (); BOG=(3.8,11.3,18.8,26.3) if LF3 else (3.8,11.3,18.8) if LF2 else (3.8,11.3); CUTS=(0,*(G0+j for j in J),B+2*G0)
ROOF=3.06; HW=1.24; M0,M1,TP=2.35,2.35,.17                                  # where the body begins to narrow before its front and its rear door, and how much a metre
def half(mm): return HW-TP*np.maximum(0,np.maximum(M0-mm,M1-B+mm))         # the half width at mm metres from the front
SEC=polysec([(HW-.05,.20),(HW-.005,.50),(HW,.90),(HW,2.36),(HW-.02,2.50),(HW-.08,2.68),(HW-.23,2.84),(HW-.48,2.96),(.45,ROOF-.02),(0,ROOF)])
NZ=[.20,.32,.50,.68,.74,1.05,1.36,1.44,2.62,2.74,2.88,2.98,ROOF-.02,ROOF+.001]; NM=[.14,.05,.01,.0,.03,.01,.04,.06,.25,.30,.46,.72,1.1,1.7]
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.20),ROOF)]))[0]),.60,2.5,.05)
BT=1.35; BL=1.055; W1=2.50                                                                                     # the line under the windows, the same over the low floor, their top
mir=lambda l:[(B-b,B-a) for a,b in l][::-1]                                 # everything is the same seen from either end
D1,D2,DL_=(.89,2.27),(6.85,8.25),(B-2.27,B-.89); MID=[(14.35,15.75),(21.85,23.25)] if LF3 else [(14.35,15.75)] if LF2 else []
DR=[D1,D2,*MID,DL_]; DIPS=(5.36,5.70,B-5.70,B-5.36)                                                 # the floor is low between these, and the windows reach lower
if BOTH: DR=[D1,D2,*MID]                                                                                         # no door beside the rear cab (1652)
DL=mir(DR) if BOTH else list(DR) if BACK else []
POST=[2.41,3.90,6.72,*((8.36,9.78,12.82,14.24) if LF2 else (8.36,9.78,13.42,15.05,16.68,20.32,21.74) if LF3 else ()),B-6.72,B-3.90,B-2.41]                                                   # the window posts of the side without doors
def panes(D):
    """the windows: between doors, joints, posts and the steps of the floor"""
    ends=[.94,B-.94]; cut_=[x for a,b in D for x in (a-.04,b+.04)]+[x for j in J for x in (j-.44,j+.44)]+[DIPS[0]+.10,DIPS[3]-.10]; st=sorted(ends+cut_+[x for x in POST if not any(abs(x-y)<.34 for y in cut_)]); out=[]
    for a,b in zip(st,st[1:]):
        c=(a+b)/2
        if any(x<=c<=y for x,y in D) or any(abs(c-j)<.44 for j in J) or b-a<.45 or a<ends[0]-.01 or b>ends[1]+.01: continue
        out.append((a+.045,b-.045))
    return out
PR,PL=panes(DR),panes(DL)
def dip(m,hi,lo): return np.interp(m,DIPS,[hi,lo,lo,hi])
def skirt(m,hi,lo,k=.34):
    """the line over the skirt: high over the bogies, low between them"""
    L=[(a+(1.28 if i==0 else 1.05),b-(1.28 if b==BOG[-1] else 1.05)) for i,(a,b) in enumerate(zip(BOG,BOG[1:]))]; return np.minimum.reduce([np.interp(m,[a-k/2,a+k/2,b-k/2,b+k/2],[hi,lo,lo,hi]) for a,b in L])
def cut(m,y,z): q=np.minimum.reduce([np.abs(m-G0-b) for b in BOG]); return (z<.27)&(q<1.32)                      # only the lowest part of the wheels shows
LN=dict(white=(214,217,219),black=(22,24,27))
# ---------------------------------------------------------------- what a livery sets
S=dict(band=(26,28,31),door=(40,43,47),leaf="glass",rim=.07,mask=(28,30,33),led=(206,216,84),frame=(26,28,31),post=None,ac=(212,216,217),pan=(198,140,34),boxes=(104,108,112),bellow=None,hole=not J and OP in("dpo","dpmo","dpmb"))
def body(livery,turned):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); o=dict(S); b=dip(mm,BT,BL); o.update(livery(p,mm,b) or {}); ne=np.minimum(mm,B-mm); top=W1
        for s,D,P in ((R,DR,PR),(Lf,DL,PL)):
            p.put(s&(z>b)&(z<top)&(ne>.74),o["band"],.3)
            for a,c in P: p.glass(s&rr(mm,z,a,c,BL+.05,W1-.07,.05)&(z>b+.05),True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-2.13)<.016)&(z>b+.05),(44,48,52))
            for a,c in D:
                zt=2.44; zb=.33
                if o["leaf"]=="fold": leafdoor(p,s,mm,a,c,zb,zt,o["door"],4,glass=(.30,zt-.14),joint=(30,32,35),pad=.075)
                else:
                    q=s&(mm>a)&(mm<c)&(z>zb)&(z<zt); p.put(s&(mm>a-.05)&(mm<c+.05)&(z>zb-.02)&(z<zt+.05),(24,26,29)); p.put(q,o["door"],.35); w=(c-a)/2
                    for j in (0,1): p.win(s,mm,a+j*w+o["rim"],a+(j+1)*w-o["rim"],zb+.16,zt-.10,.05,frame=0,lit=True)
                    p.put(q&(np.abs(mm-(a+c)/2)<.022),(22,24,26))
        for e in (1,-1): face(p,mm,o,e,turned)
        for j in J: p.put((np.abs(mm-j)<.38)&p.flank&(z>.30),o["bellow"]) if o["bellow"] is not None else None
        rb=z>2.66; p.c[rb&(np.abs(np.mod(mm,1.50)-.75)<.014)]*=.88; p.weather(2.64,dirt=.7,light=.10,soot=[(CUTS[-1]-G0-3.2,0,1.3,.7,.5)] if not J else [],ends=(1.3,CUTS[-1]-1.3))
    return paint
def face(p,mm,o,e,turned):
    """a face: e = 1 at the front, -1 at the rear, which has the same shape"""
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.35)&(d<.95); s=(d<1.1)|(p.nx*e>.2)&(d<1.2); G=(58,68,76); real=e>0 or BOTH; L1=.80
    q=s&(ay>.72)&(d<L1)&(z>BT+.02)&(z<W1); p.put(q,o["band"],.3); p.glass(s&(ay>.76)&(d<L1-.06)&(z>BT+.07)&(z<W1-.06),False,G)                                       # the window beside the driver
    o["post"] is not None and p.put(s&(ay>.63)&(ay<.74)&(z>BT)&(z<W1+.2)&(d<.6),o["post"])
    p.put(g&rr(yy,z,-.64,.64,1.37,2.74,.20),RUBB,.3); i=g&rr(yy,z,-.59,.59,1.42,2.69,.16); p.glass(i,False,G)
    k=g&rr(yy,z,-.62,.62,.92,1.60,.20)&(z<BT-.01); p.put(k,o["mask"],.3); p.put(g&(np.abs(z-.70)<.012),(40,42,46))
    p.put(i&(z>2.36),(46,54,60),.3); p.put(i&(z<1.82)&(ay<.50),(110,120,124) if real and e>0 else (64,72,78),.3)
    p.put(g&rr(yy,z,-.60,.60,.36,.58,.05),(26,27,29),.8) if o["hole"] else p.put(g&(ay>.20)&(ay<.42)&(np.abs(z-.50)<.028),(28,30,32))                                 # the opening for the coupler, or two slots
    real and led(p,i,yy,z,-.44,.44,2.38,2.64,bg=(26,29,31),col=o["led"]); real and p.put(i&(np.abs(yy-.08-(z-1.42)*.55)<.020)&(z<2.15),(14,14,16))
    lk=g&(d<.9); a=e if not turned else -e                                 # the way the lamps shine: a car that runs backwards has its red ones at the cab
    for ly,lz,c in ((.50,1.18,(190,70,40)),(.47,1.065,(236,236,226)),(.35,1.06,(206,208,202))): p.put(lk&(np.hypot(ay-ly,z-lz)<.070),(60,63,66)); p.put(lk&(np.hypot(ay-ly,z-lz)<.052),c if e>0 or lz<1.1 else (120,30,30),.2)
    if BACK and e<0: return
    light(p,a,lk,np.hypot(ay-.47,z-1.065),.080); tcorner(p,a,e,d+G0,1.065,.50,1.02)
# ---------------------------------------------------------------- the liveries: b = the line under the windows at each point
def ends(mm): return np.minimum(mm,B-mm)
def foot(mm,hi,lo): return skirt(mm,hi,lo,.30)
def dpmo(p,mm,b):                                                          # Olomouc, after 108
    RD,NV,WT,GY=(200,28,38),(36,42,122),(216,218,220),(156,163,170); z=p.z; ne=ends(mm); p.put(z>0,WT); p.put(z>2.56,GY); p.put((z>W1-.01)&(z<=2.57),RD); p.put((z>b-.10)&(z<=b+.01),RD)
    l=foot(mm,.715,.435); k=foot(mm,.575,.305); p.put(z<l,RD); p.put(z<=k,NV); f=ne<.80; p.put(f&(z<.86),WT); p.put(f&(z<.715),RD); p.put(f&(z<=.575),NV); p.put((ne<1.0)&(z>BT+.01)&(z<2.56)&(p.ay>.66),(26,28,31)); p.word(p.nx>.5,p.y,-.34,.34,.76,.88,RD,size=.06)
    return dict(door=(224,226,228),mask=RD,led=(150,170,70),ac=None,frame=RD)
def most(p,mm,b):                                                          # after 314
    YE,RD,GY=(236,204,26),(198,28,32),(96,100,106); z=p.z; ne=ends(mm); p.put(z>0,YE); p.put(z>2.56,GY); p.put((z>W1-.01)&(z<=2.58),RD); p.put(z>b-np.where((mm>DIPS[1]-.2)&(mm<DIPS[2]+.2),.12,.33),np.array(RD)); p.put(z>2.58,GY)
    p.put(z<foot(mm,.72,.10),RD); c=(mm<1.05-.35*np.clip((z-2.7)/.3,0,1))&(z>W1-.02); p.put(c,YE); p.put(c&(z<2.60)&(p.ay>.66),RD); p.put((B-mm<.75)&(z>W1-.02),YE); f=ne<.80; p.put(f&(z<1.02),YE); p.put(f&(z<.70),RD)
    return dict(door=RD,mask=(28,30,33),led=(240,190,40),hood=(74,77,81),long=True)
def unifik(p,mm,b):                                                        # Brno's "unifik"
    DG,RD,WT=(66,74,76),(192,30,34),(214,216,217); z=p.z; ne=ends(mm); p.put(z>0,RD); p.put(z>2.56,(178,184,187)); p.put((z>b)&(z<2.58),DG); p.put((z>b-.10)&(z<=b),WT); p.put(z<foot(mm,.60,.42),WT); p.put((ne<.85)&(z>.95)&(z<BT),WT); p.put((ne<1.1)&(z<.56),WT); return dict(band=DG,leaf="fold",door=(72,79,82),mask=(206,209,210),led=AMB)
def pmdp(p,mm,b):                                                          # Plzeň, after 368; its roof is yellow, the sky only shines on it there
    YE,GY,WT=(232,178,18),(88,96,103),(222,224,222); z=p.z; ne=ends(mm); p.put(z>0,YE); p.put((z>b-.13)&(z<=b)&(ne>.70),GY); p.put((z>W1-.01)&(z<2.56)&(ne>.70),GY)
    l=foot(mm,.70,.10); p.put((z>l)&(z<l+np.where(l<.3,.24,.17)),WT); f=ne<.80; p.put(f&(z>.10)&(z<1.1),YE); p.put(f&(z>.70)&(z<.87),WT); return dict(door=(98,106,112),mask=(28,30,33),led=(170,210,70),hood=(120,126,131),long=True)
RIB=([.75,1.19,1.67,2.30,3.03,3.55,3.85,4.18,4.38,4.49],[.90,.58,.62,.75,.89,.95,.96,.90,.80,.70],[.05,.12,.31,.50,.65,.62,.47,.41,.50,.70])           # the wave on the driver's side of the Ostrava paint: m, its upper and its lower edge
WF=([1.20,1.30,1.50,1.91,2.38,3.12,4.03,4.72],[1.35,1.25,1.07,.91,1.05,1.12,1.04,.84]); WM=([.96,1.41,1.89,2.38,2.88,3.35,3.75],[.20,.30,.44,.61,.80,.92,.93])   # the driver's side of 1401 (measure/ostrava_wave.py): metres from the front,
WR=([2.30,2.41,2.54,2.75,3.10,3.45,3.90,4.20,4.60,4.81],[1.40,1.21,1.07,.96,.93,1.0,1.12,1.11,.95,.80])                                                               # from the middle of a bowl, from the rear
def hills(q):
    """the blue wave of the door side after 1652: hills before the first door, at every joint and at the rear, valleys at the doors"""
    M,Z=[.3,2.3,3.13,3.86,4.84,5.92,6.6],[1.0,1.09,1.13,1.05,.76,.38,.20]
    for j in J: M+=[j-2.87,j-1.77,j-1.19,j-.58,j,j+.57,j+1.06,j+1.78,j+2.34,j+3.05]; Z+=[.20,.45,.70,.93,.97,.94,.86,.62,.42,.20]
    return np.interp(q,M+[B-6.97,B-6.0,B-4.97,B-4.26,B-3.33,B],Z+[.20,.43,.78,1.01,1.13,1.13])
def dpob(p,mm,b):                                                          # Ostrava before: blue and white with ochre round the doors; the door side after 1652, the driver's side of the LF after 1329, of the LF2 and LF3 after 1401
    BU,WT,OC=(40,104,190),(214,217,219),(226,156,32); z=p.z; ne=ends(mm); p.put(z>0,WT); p.put(z>W1+.02,BU)
    for s,D,q in ((p.side(-1),DR,mm),)+(((p.side(1),DL,B-mm),) if DL else ()):
        p.put(s&(z<hills(q)),BU); p.put(s&(z>BL)&(z<W1+.1)&(z>1.9)&(b<BT-.05),BU)
        for a,c in (D[1:] if q is mm and (BOTH or not D[-1][1]>B-1.6) else D[1:-1] if q is mm else D[:-1]): x=(a+c)/2; p.put(s&(z<BL+.02)&(z>.42+.63*(np.abs(mm-x)/1.93)**2),OC)
        a,c=D1; p.put(s&(q>a-.14)&(q<c+.14)&(z>.20)&(z<2.60),WT); p.put(s&(z>=W1)&(z<W1+.42*np.sqrt(np.clip(1-((q-1.83)/1.40)**2,0,1))),WT)          # a white frame round the first door, an arch over it
    OFF=bool(J) and not DL
    if OFF:
        s=p.side(1); d=np.minimum.reduce([np.abs(mm-c) for c in (7.55,15.05,22.55)[:len(J)+1]]); e=B-mm                                              # the driver's side of an LF2 or LF3
        p.put(s&(z<np.where(mm<4.72,np.interp(mm,*WF),np.where(e<4.81,np.interp(e,*WR),np.interp(d,*WM)))),BU); p.put(s&(z>BL)&(z<W1+.1)&(z>1.9)&(b<BT-.05),BU); p.put(s&(z<BL+.02)&(z>.40+.63*(d/1.90)**2),OC)
        for x in (1.83,B-4.10): p.put(s&(z>=W1)&(z<W1+.42*np.sqrt(np.clip(1-((mm-x)/1.40)**2,0,1))),WT)                                                # white arches over the driver's window and before the rear
    elif not DL:
        s=p.side(1); u=(mm>.75)&(mm<4.49); p.put(s&u&(z<np.interp(mm,RIB[0],RIB[1]))&(z>np.interp(mm,RIB[0],RIB[2])),BU)                        # the wave
        for x in [(DIPS[1]+DIPS[2])/2]: p.put(s&(z<BL+.02)&(((mm-x)/1.88)**2+((z-BL-.02)/.66)**2<1),BU)              # a bowl under the low windows
        e=mm-(B-15.1); h=np.interp(e,[9.19,9.71,10.23,11.07,11.90,12.63,13.57,15.1],[.20,.47,.71,.88,.93,.86,.74,.60]); p.put(s&(e>9.19)&(z<h),BU)                  # the hill at the rear
        g=np.interp(e,[10.86,11.48,12.11,12.63,13.15,13.57],[.48,.66,.77,.80,.74,.55]); p.put(s&(e>10.86)&(e<13.57)&(np.abs(z-g)<.065),OC)
    not J and p.put((z>W1+.02)&(mm>4.9+1.0*(z-2.5))&(mm<11.9-1.2*(z-2.5)),(206,210,212))                                                       # the roof is white in the middle
    f=ne<.72; p.put(f&(z<BT)&(z>.70),WT); p.put(f&(z<.70),BU); p.put(f&(z>=BT-.02),BU); p.put(p.flank&(z<BT)&(ne>.72-.42*np.clip((1.0-z)/.3,0,1)**1.5)&(ne<(.95 if not DL else .72)),BU)
    if OFF: p.put(p.side(1)&(z>.70)&(z<BT)&(B-mm<np.interp(z,[.70,.78,.95,1.35],[.90,1.40,1.75,1.95])),WT)                                      # the white of the rear comes round the corner
    return dict(door=OC,mask=BU,post=BU)
def dpot(p,mm,b):                                                          # Ostrava now: turquoise with a white line under the windows, after 1402
    TQ,TR,WT=(0,166,206),(56,182,216),(222,228,230); z=p.z; p.put(z>0,TQ); p.put(z>2.60,TR); p.put((z>b-.085)&(z<=b),WT)
    p.word(p.flank,np.where(p.y>0,mm,B-mm),4.7,5.3,1.02,1.17,(22,60,90),size=.06); ostrava(p,mm,sum(DR[1])/2,2.56,2.95,q=p.y<-.30); return dict(door=(44,48,52),mask=(26,28,31),long=LF2)
def silver(p,mm,b):                                                        # the LF2 plus as delivered: champagne silver, a copper band under the windows, grey skirt
    SI,CU,GY=(166,165,166),(132,94,68),(146,148,150); z=p.z; p.put(z>0,SI); p.put(z>2.64,(158,157,158)); p.put((z>W1)&(z<=2.64),CU); ne=ends(mm); p.put((z>b-.20)&(z<=b)&(ne>.8),CU); p.put(z<foot(mm,.72,.50),GY); return dict(door=(128,98,76),mask=(150,149,150))
LIV_={"dpmobilomodrocervena":dpmo,"mostzlutocervena":most,"dpmbsedobilocervena":unifik,"pmdpzlutosedobila":pmdp,"dpomodrozluta":dpob,"dpotyrkysova":dpot,"stribrna":silver}
# ---------------------------------------------------------------- roof and ends
def acpod(at,c,long):
    """the air conditioner over the cab: the small one of the older cars or the long one with slots"""
    if not long: trap(at(G0+1.45),at(G0+.85),.34,ROOF-.06,ROOF+.07,(70,74,78),.02,.02); trap(at(G0+1.55),at(G0+.75),.46,ROOF+.06,ROOF+.20,c,.12,.12); return
    x0,x1=at(G0+2.0),at(G0+.55); trap(x0,x1,.58,ROOF-.06,ROOF+.22,c,.16,.16); [box(x0+.20+.17*i,x0+.30+.17*i,s*.50-.06,s*.50+.06,ROOF+.05,ROOF+.14,(30,32,34),.8) for i in range(6) for s in (-1,1)]
def roof(o):
    def f(k,at,on):
        q=ROOF-.05; bx=o["boxes"]; k==0 and pantograph(at(G0+3.70),1,ROOF-.02,TWIRE,col=o["pan"],w=.72,reach=1.35); k==0 and o["ac"] and acpod(at,o["ac"],o.get("long"))
        if o.get("hood"): trap(at(G0+9.4),at(G0+5.65),.60,q,q+.27,o["hood"],.22,.30)                                                        # one long rounded hood
        else:
            L=[(5.05,6.4,.13),(6.45,7.5,.25),(7.6,8.2,.17),(8.35,9.6,.23)]+([(12.7,13.7,.24),(13.8,14.8,.22),(14.9,15.8,.20)] if LF2 else [(12.6,13.7,.24),(13.8,14.9,.22),(20.2,21.3,.24),(21.4,22.5,.22)] if LF3 else [])
            for i,(a,b,h) in enumerate(L):
                if on(G0+(a+b)/2): trap(at(G0+b),at(G0+a),.62 if i%2 else .68,q,q+h,bx,.05,.05); [box(at(G0+b)+.12+.13*j,at(G0+b)+.17+.13*j,-.56,.56,q+h-.02,q+h+.012,tuple(int(v*.72) for v in bx),.8) for j in range(3)]
        k==0 and rod((at(G0+1.0),-.85,2.84),(at(G0+2.9),-.72,ROOF),.03,(60,62,64))
    return f
def below(k,at,on):
    if not J: coupler(at(G0),1,.47,.9); coupler(at(CUTS[-1]-G0),-1,.47,.9)
    for e,m in ((1,G0+.40),(-1,CUTS[-1]-G0-.40)):
        if (e>0 and k==0) or (e<0 and k==len(CUTS)-2 and (BOTH or BACK)):
            for s in (-1,1): box(at(m)-.06,at(m)+.06,s*1.22-.11,s*1.22+.11,1.95,2.34,(24,25,27),.5,.03); rod((at(m+e*.25),s*.94,2.62),(at(m),s*1.22,2.34),.022,(30,31,33))
def spec(turned=False):
    lv=LIV_[LIV]; o=dict(S)
    class P_:                                                              # asks the livery for its settings without a body
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(lv(P_(),np.full(1,5.),np.full(1,1.)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,taper=lambda m:half(m-G0)/HW,paint=body(lv,turned),bogies=[(G0+b,1.90,.66) for b in BOG],roof=roof(o),below=below,cut=cut,gap=.41,bellow=(1.06,.30,2.92),floor=(.34,.50,.82),bellowcol=(40,42,45))
if __name__=="__main__":
    R_=rows(spec())
    if BACK: (mk,L,_),=rows(spec(True)); R_.append((mk,L,True))
    go(R_)

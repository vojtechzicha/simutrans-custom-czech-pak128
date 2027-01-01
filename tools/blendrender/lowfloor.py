# The low-floor trams of Škoda and Stadler: 13T (Brno) and 14T (Prague) of Porsche's drawing (30.25 m: 6.2 + 6.8 + 4.25 + 6.8 + 6.2, the second and fourth section hang),
# 15T ForCity Alfa (31.4 m on pivoting bogies, two of them under the joints), 39T, 40T, 45T ForCity Smart, 52T ForCity Plus and the Tango NF2 "nOVA". Sections and windows
# solved by perspective from "Škoda 13T u Masné", "Ostrava, Škoda 39T ForCity Smart č. 1753", "40T 385 Plzeň", "52T Barrandov", doors and bogies of the 39T and the Tango
# after the side photo "20230422 Skoda 39T DPO Vystaviste" and the type sketch "Stadler DPO nOVA"; faces after "Škoda 14T 9150 s nátěrem PID", "Tramvaje na Zenklově (3)",
# "Brno tram 1901 on 2025-10-28", "Praha, Radlice, Radlická, 15T III", "Škoda 15T 9201 on line 3", "Šalina 1760 na Celní 1", "Praha, Smíchov, Dvorecký most, tramvaj
# Škoda 52T", "Stadler Tango NF2 1717", "Ostrava, Stadler Tango NF2 č. 1739" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); K={"13t":"por","14t":"por","15t":"alfa","15t4":"alfa","39t_forcitysmart":"smart","40t":"smart","45t":"smart","52t":"plus","tangonf2":"tango"}[N]; G0=.30
mir=lambda l:[(B-b,B-a) for a,b in l][::-1]
SPEC={                                                                     # length, joints, bogies, doors on the right of the front half or all of them, a cab at both ends
 "por":(30.25,(6.2,13.0,17.25,24.05),(4.05,15.12,26.2),[(2.08,2.98),(6.92,8.32),(10.88,12.28)],None,False),
 "alfa":(31.4,(10.95,20.45),(3.2,10.95,20.45,28.2),[(4.75,6.05),(8.0,9.3),(12.75,14.05)],None,False),
 "39t_forcitysmart":(26.6,(12.4,),(4.9,14.8,21.9),[(1.50,2.90),(6.95,8.40),(9.95,11.40),(16.85,18.35),(23.85,25.30)],1,False),
 "40t":(29.14,(9.3,19.84),(5.4,11.9,17.24,23.74),[(2.45,3.80),(7.15,8.50)],13.90,True),
 "45t":(31.0,(10.75,20.25),(4.5,12.9,18.1,26.5),[(1.95,2.75),(7.15,8.50)],14.83,True),
 "plus":(31.99,(10.15,14.05,17.94,21.84),(3.0,12.1,19.89,28.99),[(4.55,5.90),(7.95,9.30)],15.32,False),
 "tango":(24.9,(13.8,),(4.8,11.5,20.1),[(1.55,3.05),(7.30,8.80),(15.65,17.15),(21.55,23.00)],1,False)}
B,J,BOG,DR,mid,BOTH=SPEC.get(N) or SPEC[K]
if mid!=1: DR=DR+([(mid,B-mid)] if mid else [])+mir(DR)
DL=DR if BOTH else []; CUTS=(0,*(G0+j for j in J),B+2*G0); HW=1.23 if K in("por","alfa") else 1.25; TOP={"por":3.22,"alfa":3.32,"smart":3.42,"plus":3.44,"tango":3.40}[K]
SEC=polysec([(HW-.07,.26),(HW-.02,.60),(HW,1.0),(HW,2.35),(HW-.05,2.72),(HW-.17,2.98),(HW-.40,3.13),(0,TOP)]) if K=="por" else polysec([(HW-.06,.26),(HW-.01,.60),(HW,1.0),(HW,2.55),(HW-.06,2.86),(HW-.16,3.08),(HW-.36,3.24),(HW-.60,TOP-.01),(0,TOP)]) if K=="alfa" else polysec([(HW-.06,.26),(HW-.01,.60),(HW,1.0),(HW,2.55),(HW-.07,2.90),(HW-.17,3.18),(HW-.28,TOP-.07),(HW-.38,TOP-.01),(0,TOP)])
NZ,NM,PLAN={"por":([.26,.45,.75,1.28,1.36,2.88,3.02,3.14,3.221],[.22,.08,.0,.12,.30,.92,1.05,1.45,2.3],(1.25,2.9,.14)),
 "alfa":([.26,.50,.72,1.10,1.18,2.92,3.10,3.24,3.321],[.12,.02,.0,.12,.18,.92,1.05,1.35,2.2],(.95,3.3,.13)),
 "smart":([.26,.50,.72,1.02,1.12,2.95,3.16,3.32,3.421],[.12,.02,.0,.10,.14,.66,.78,1.00,1.7],(1.65,3.6,.07)),
 "plus":([.26,.50,.72,1.02,1.12,2.95,3.16,3.34,3.441],[.12,.02,.0,.07,.11,.55,.74,1.08,1.9],(1.30,3.0,.10)),
 "tango":([.26,.50,.80,.98,1.10,3.00,3.16,3.30,3.401],[.16,.06,.0,.05,.18,.50,.60,.85,1.5],(.85,3.8,.07))}[K]
TM={"por":[.15,.05,.0,.06,.10,.34,.46,.75,1.7],"alfa":None,"smart":None,"plus":None,"tango":[.10,.03,.0,.04,.10,.26,.36,.60,1.3]}[K]
if K=="smart" and not BOTH: TM=[.10,.02,.0,.06,.09,.34,.46,.70,1.5]
mk=lambda M:lambda z:(G0+float(pchip(NZ,M,np.array([min(max(z,.26),TOP)]))[0]),*PLAN)
nose=mk(NM); tail=mk(TM) if TM else nose
def split(a,b,w=1.25,g=.13): n=max(1,round((b-a+g)/(w+g))); u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
CABW={"por":3.15,"alfa":2.05,"smart":2.95,"plus":2.55,"tango":2.62}[K]                 # where the saloon windows begin on a side without a door there
def panes(D):
    lo=CABW; hi=B-(CABW if BOTH else .95 if K!="alfa" else .9); st=sorted([lo,hi]+[x for d in D for x in d if True]+[x for j in J for x in (j-.44,j+.44)]); out=[]
    for a,b in zip(st,st[1:]):
        c=(a+b)/2
        if c<lo or c>hi or any(x<=c<=y for x,y in D) or any(abs(c-j)<.44 for j in J) or b-a<.55: continue
        out+=split(a+.09,b-.09)
    return out
PR,PL=panes(DR),panes(DL)
HANG=[(J[0],J[1]),(J[2],J[3])] if K=="por" else []
def low(m): return np.logical_or.reduce([(m>a)&(m<b) for a,b in HANG]) if HANG else np.zeros_like(m,bool)
def cut(m,y,z): q=np.minimum.reduce([np.abs(m-G0-b) for b in BOG]); return (z<.36)&(q<1.15-.4*np.clip((z-.26)/.10,0,1))
S=dict(band=(24,26,29),b0=1.20,b1=2.66,w0=1.28,w1=2.50,door=(28,30,33),rim=.07,mid=None,frame=(24,26,29),led=AMB,ac=None,pan=(198,160,34),bellow=(128,130,130),gear=(62,66,70),cover=None,dz=(.32,2.56),dark=None)
def ends_of(mm):
    """how far from the nearer end of its section a point is"""
    c=[0,*J,B]; return np.minimum.reduce([np.abs(mm-x) for x in c])
def body(livery):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; R,Lf=p.side(-1),p.side(1); o=dict(S); lo=low(mm); o.update(livery(p,mm,lo) or {}); ne=np.minimum(mm,B-mm); sh=np.where(lo,-.20,0) if K=="por" else 0
        for s,DD,P in ((R,DR,PR),(Lf,DL,PL)):
            for a,c in P: w1=o["w1"]+(-.16 if K=="por" and low(np.array([(a+c)/2]))[0] else 0); d_=-.22 if w1!=o["w1"] else 0; p.win(s,mm,a,c,o["w0"]+d_,w1,.05,frame=.03,fcol=o["frame"],lit=True); p.put(s&(mm>a)&(mm<c)&(np.abs(z-w1+.36)<.014),(54,58,62))
            for a,c in DD:
                n=1 if c-a<1 else 2; z0,z1=o["dz"]; w=(c-a)/n; p.put(s&(mm>a-.045)&(mm<c+.045)&(z>z0-.02)&(z<z1+.05),(22,24,27)); p.put(s&(mm>a)&(mm<c)&(z>z0)&(z<z1),o["door"],.3)
                for i in range(n): p.win(s,mm,a+i*w+o["rim"],a+(i+1)*w-o["rim"],z0+.14,z1-.08,.04,frame=0,lit=True)
                n==2 and p.put(s&(np.abs(mm-(a+c)/2)<(.035 if o["mid"] else .020))&(z>z0)&(z<z1),o["mid"] or (20,22,24))
        if o["cover"] is not None:                                         # the covers of the bogies, a black gap over them
            for b in BOG:
                if any(abs(b-j)<.5 for j in J): continue
                q=p.flank&(np.abs(mm-b)<1.38); p.put(q&(z<.66)&~(np.abs(mm-b)<1.26)&(z>.30),(22,24,26)); p.put(q&(z>=.62)&(z<.70)&(np.abs(mm-b)<1.30),(22,24,26)); p.put(q&(z<.62)&(np.abs(mm-b)<1.24),o["cover"])
        FACE[K](p,mm,o,1); FACE[K](p,mm,o,-1)
        rb=z>TOP-.06; p.put(rb&(ay<HW-.46),o["dark"] or o["gear"]); p.c[(z>2.72)&(np.abs(np.mod(mm,1.9)-.9)<.012)]*=.90; p.weather(2.90,dirt=.55,light=.06,ends=(1.3,CUTS[-1]-1.3))
    return paint
G=(58,68,76)
def pre(p,mm,e): z=p.z; d=mm if e>0 else B-mm; return z,p.ay,d,p.y*e,(p.nx*e>.45)&(d<1.7),e>0 or BOTH
def glassy(p,g,yy,z,hw,z0,z1,r,o,real,dz=.34,frame=(22,24,27),pad=.05):
    """a windscreen: frame, glass, the display under its upper edge, desk and wiper"""
    p.put(g&rr(yy,z,-hw-pad,hw+pad,z0-pad,z1+pad,r+pad),frame,.25); i=g&rr(yy,z,-hw,hw,z0,z1,r); p.glass(i,False,G); p.put(i&(z>z1-dz),(30,34,38),.25)
    if real: p.put(i&(z<z0+.30)&(p.ay<hw*.72),(108,118,122),.3); led(p,i,yy,z,-hw*.66,hw*.66,z1-dz+.02,z1-.03,bg=(30,34,38),col=o["led"]); p.put(i&(np.abs(yy-.08-(z-z0)*.70)<.022)&(z<z0+.85),(12,12,14))
    return i
def lamps(p,g,ay,z,d,e,y,zz,r=.085,slim=False):
    D=np.hypot((ay-y)*(.55 if slim else 1),z-zz); light(p,e,g,D,r); tcorner(p,e,e,d+G0,zz,.66,1.22)
LIM=DR[0][0]-.06                                                          # the cab's side ends where the first door begins
def room(p,d,e): return (d<LIM)|(~p.side(-1) if not BOTH else False)
def f_por(p,mm,o,e):
    z,ay,d,yy,g,real=pre(p,mm,e)
    if e>0:
        q=p.flank&(d<2.02); f=(d>.66+.36*np.clip((z-1.7)/1.2,0,1))&(d<1.52+.44*np.clip((z-1.5)/1.0,0,1))&(z<2.92-.33*(d-.95))&(z>1.50+.26*np.clip((1.5-d)/.9,0,1)); p.glass(q&f,False,G); p.put(q&f&(np.abs(d-1.35-.1*(z-2))<.014),(22,24,27))
        o.get("stripe") and p.put((ay>.99)&(ay<1.09)&(d<1.5)&(z>.74)&(z<3.0),o["stripe"])                     # a red line down the corner post
        glassy(p,g,yy,z,.96,1.42,2.84,.10,o,True)
        for i,c in enumerate(((228,228,220),(214,214,206),(226,140,50))): p.put(g&(np.hypot(ay-.90,z-.94-.125*i)<.075),(70,74,78)); p.put(g&(np.hypot(ay-.90,z-.94-.125*i)<.058),c,.2)
        p.put(g&(np.abs(z-.74)<.010),(70,72,74))
    else: p.put(g&(ay<1.04)&(z>1.46)&(z<2.66),(24,26,29),.3); p.glass(g&(ay<.98)&(z>1.52)&(z<2.60),True); [p.put(g&(np.hypot(ay-.92,z-.94-.13*i)<.062),c,.2) for i,c in enumerate(((190,30,34),(226,140,50)))]
    lamps(p,g,ay,z,d,e,.90,.94,.075)
def f_alfa(p,mm,o,e):
    z,ay,d,yy,g,real=pre(p,mm,e); q=p.flank&(d<1.98)&(z>1.24)&(z<2.72)&(d>.34+.42*np.clip((z-1.2)/1.5,0,1)); p.put(q,(22,24,27),.3); p.glass(q&(d>.50+.42*np.clip((z-1.2)/1.5,0,1))&(d<1.20)&(z>1.36)&(z<2.60),False,G)
    if e>0: p.put(p.side(-1)&(d>1.28)&(d<1.98)&(z>.72)&(z<1.24)&((np.abs(d-1.30)<.014)|(np.abs(d-1.96)<.014)),(60,62,64))
    p.put((g|(d<.95)&(p.nx*e>.02))&(z>1.02)&(z<3.22)&(ay<1.16),o["outline"] if e>0 else (26,28,31)); glassy(p,g,yy,z,.94,1.34,3.06,.16,o,e>0,frame=(20,22,24),pad=.06); p.put(g&rr(yy,z,-1.00,1.00,1.10,1.40,.12),(20,22,24),.25)
    if e>0 and o.get("yellow") is not None: p.put(g&(ay<.62)&(z>.98)&(z<1.14),o["yellow"])
    p.put(g&(ay>.56)&(ay<1.06)&(z>.86)&(z<1.04),(44,47,50),.2); p.put((g|(d<.6)&(p.nx*e>.2))&(ay<1.0)&(z>.60)&(z<.66),(26,28,30)); lamps(p,g,ay,z,d,e,.84,.95,.08)
def f_smart(p,mm,o,e):
    z,ay,d,yy,g,real=pre(p,mm,e)
    if not real:
        p.put((g|(d<.9)&(p.nx*e>.05))&(z>1.18)&(z<2.72),(24,26,29),.3); p.glass(g&(ay<1.0)&(z>1.30)&(z<2.60),True); p.put(g&(ay>.74)&(ay<1.06)&(z>.98)&(z<1.18),(24,26,29)); lamps(p,g,ay,z,d,e,.90,1.06,.075); return
    L=o["line"](d); s=((p.nx*e>.02)&(d<2.9)|(p.flank&(d<2.9)))&room(p,d,e); q=s&(z>L)&(z<2.72)&((d>o["post"])|g); p.put(q,(22,24,27),.3)
    cw=p.flank&(d>.72+.16*np.clip((z-1.3)/1.3,0,1))&(d<(2.12 if N!="45t" else 1.72))&(z>1.34)&(z<2.60)&(d<np.where(room(p,d,e),9,0)); p.glass(cw,False,G); p.put(cw&(np.abs(z-1.98)<.016),(22,24,27))
    p.put(g&(ay<1.06)&(z>L)&(z<1.20),(22,24,27),.3); p.put(g&(z>2.84)&(ay<1.02),o["cap"],.3); p.put((d<1.25-.9*np.clip((3.3-z)/.5,0,1))&(z>2.96)&(ay<.98),o["cap"],.3); glassy(p,g,yy,z,.95,1.20,2.90,.10,o,real)
    for i in range(2): p.put(g&(np.hypot(ay-.82,z-1.00-.0*i-.13*i)<.058),(228,230,224) if e>0 else (190,40,36),.2)
    lamps(p,g,ay,z,d,e,.82,1.02,.075)
def f_plus(p,mm,o,e):
    z,ay,d,yy,g,real=pre(p,mm,e); q=p.flank&(d>.62+.20*np.clip((z-1.2)/1.5,0,1))&(d<2.56)&(z>1.16)&(z<2.72)&room(p,d,e); p.put(q,(22,24,27),.3); p.glass(q&(d>.86)&(d<1.70)&(z>1.30)&(z<2.60),False,G)
    p.put(g&rr(yy,z,-1.03,1.03,.94,3.60,.20),(20,23,27),.25); p.put((d<1.5-1.0*np.clip((3.35-z)/.45,0,1))&(z>3.0)&(ay<1.0),(20,23,27),.25); glassy(p,g,yy,z,.94,1.26,2.98,.14,o,e>0,frame=(20,23,27))
    p.put(g&(ay>.48)&(ay<.96)&(z>1.02)&(z<1.15),(12,13,15),.2); lamps(p,g,ay,z,d,e,.70,1.08,.085,True)
def f_tango(p,mm,o,e):
    z,ay,d,yy,g,real=pre(p,mm,e)
    if e<0: p.put((g|(d<.75)&(p.nx*e>.05))&(z>1.20)&(z<2.76),(24,26,29),.3); p.glass(g&(ay<1.02)&(z>1.32)&(z<2.64),True); lamps(p,g,ay,z,d,e,.94,1.04,.08); return
    q=p.flank&(d>.62+.24*np.clip((z-1.1)/1.6,0,1))&(d<2.62)&(z>1.16)&(z<2.74)&room(p,d,e); p.put(q,(22,24,27),.3); p.glass(q&(d>.80+.24*np.clip((z-1.1)/1.6,0,1))&(d<2.0)&(z>1.28)&(z<2.62),False,G)
    p.put(g&(ay<.84)&(z>1.10)&(z<3.34),(20,23,27),.25); p.put((d<1.2)&(z>3.12)&(ay<.80),(20,23,27),.25); glassy(p,g,yy,z,.76,1.24,3.06,.12,o,True,frame=(20,23,27))
    p.put(g&(z<1.14-.10*np.clip(1-ay/.5,0,1)*0)&(z>.90+.10*np.clip((ay-.3)/.6,0,1))&(ay<.98),(214,222,226)); p.put(g&(ay>.44)&(ay<.92)&(z>.98)&(z<1.12),(36,40,44),.2); lamps(p,g,ay,z,d,e,.74,1.05,.085,True)
FACE=dict(por=f_por,alfa=f_alfa,smart=f_smart,plus=f_plus,tango=f_tango)
# ---------------------------------------------------------------- the liveries
def dpo(p,mm,lo):                                                          # Ostrava: turquoise, a white line under the black band that sinks to the front
    TQ,TR,WT=(0,166,206),(40,176,212),(222,228,230); z=p.z; p.put(z>0,TQ); p.put(z>2.72,TR); f=p.flank; ln=(lambda d:np.interp(d,[.5,2.9],[.98,1.20])) if K=="smart" else (lambda d:np.interp(d,[.3,1.6],[.96,1.18])); l=ln(mm); p.put(f&(z>l)&(z<2.68),(24,26,29),.3); p.put((z>l-.075)&(z<=l),WT)
    ostrava(p,mm,sum(DR[1])/2,2.74,3.36)
    p.word(f,np.where(p.y>0,mm,B-mm),4.4,4.9,.86,1.02,(22,60,90),size=.05); return dict(line=ln,post=0.,cap=(24,27,30),door=(222,226,228),rim=.085,cover=TQ,pan=(70,74,78) if K=="smart" else (226,140,34),led=(226,232,226) if K=="smart" else (250,120,40),bellow=(150,153,154) if K=="smart" else (56,62,66),ac=(206,210,212) if K=="tango" else None,gear=(66,72,78),dz=(.32,2.56))
def pmdp(p,mm,lo):                                                         # Plzeň's 40T
    YE,WT=(232,196,18),(226,228,224); z=p.z; p.put(z>0,YE); ne=np.minimum(mm,B-mm); ln=lambda d:np.interp(d,[.5,2.6],[.98,1.20]); l=ln(ne); p.put(p.flank&(z>l)&(z<2.74),(24,26,29),.3); p.put((z>l-.085)&(z<=l),WT); p.put(p.flank&(z<.36),(176,180,182)); return dict(line=ln,post=0.,cap=(24,27,30),door=YE,rim=.14,cover=(190,194,196),bellow=(150,153,154),pan=(214,170,30),led=(250,160,40),dark=(70,74,78))
def drak(p,mm,lo):                                                         # Brno: white sections framed in red
    WT,RD=(220,222,223),(200,26,32); z=p.z; f=p.flank; p.put(z>0,WT); en=ends_of(mm); ne=np.minimum(mm,B-mm); c=np.minimum.reduce([np.abs(mm-x) for x in J]); hi=2.72 if K=="smart" else 2.80
    p.put(f&(z>(1.18 if K=="smart" else 1.30))&(z<2.66)&(c>.62)&(ne>(CABW-.1 if K=="por" else .9)),(24,26,29),.3) if K=="smart" else None
    p.put(f&(z>hi)&(z<TOP-.05),RD); p.put(f&(c<.62+.42*np.clip((.95-z)/.5,0,1)**2+.42*np.clip((z-2.45)/.4,0,1)**2),RD); p.put(f&(z<.60),RD)
    if K=="smart":
        ln=lambda d:np.full_like(d,1.06); e=ne<1.3; p.put(e&(z<.74),RD); p.put((p.nx*np.where(mm<B/2,1,-1)>.3)&(ne<1.2)&(z>.94)&(z<1.06),RD); return dict(line=ln,post=.95,cap=RD,door=(30,32,35),cover=RD,bellow=(120,122,122),led=(90,230,150),pan=(226,186,40),gear=(150,154,157))
    g=(mm<2.1); p.put(f&g&(z<.60)&(z>.30)&(mm<1.5-1.0*np.clip((.6-z)/.3,0,1)),WT); p.put((mm<1.9)&(z<.74)&~f,RD); p.put((mm<2.3)&(z>hi)&(mm<1.1),WT); q=(mm>B-1.2)&~f; p.put(q&(z<.74),RD)
    return dict(stripe=RD,door=(212,215,217),rim=.10,bellow=(118,120,120),led=(150,210,110),pan=(226,186,40),gear=(96,100,104),w0=1.50,frame=(26,28,31),dz=(.34,2.52))
def silver(p,mm,lo):                                                       # Prague's 14T as delivered: a silver cab and roof, red sides
    SI,RD=(168,174,180),(204,34,28); z=p.z; f=p.flank; p.put(z>0,SI); p.put(f&(z<2.66)&(mm>np.where(p.y>0,3.05,2.02)),RD); p.put(f&(mm>B-.55),SI); return dict(door=(120,126,132),rim=.10,bellow=(176,172,154),led=(190,220,60),pan=(226,186,40),gear=(74,78,82),w0=1.50,dz=(.34,2.52))
def pid(p,mm,lo):
    GY,RD=(204,207,209),(206,26,36); z=p.z; f=p.flank; ne=np.minimum(mm,B-mm); p.put(z>0,GY)
    if K=="por":
        h=np.where(lo,1.16,1.36); p.put(f&(z>h)&(z<2.66)&(mm>2.02),(24,26,29),.3); bl=lambda a,b:p.put(f&(mm>a)&(mm<b)&((z<h)|(z>=2.66)),RD); [bl(a,b) for a,b in ((2.02,4.75),(8.45,10.75),(19.5,21.8),(B-4.4,B-1.2))]
        for e in (1,-1): d=mm if e>0 else B-mm; p.put((p.nx*e>.3)&(d<1.5)&(p.y*e>.06)&(z<1.36),RD)
        return dict(door=(30,32,35),bellow=(150,148,138),led=AMB,pan=(226,186,40),gear=(110,114,118),w0=1.50,dz=(.34,2.52))
    p.put(f&(z>1.18)&(z<2.72)&(ne>.8),(24,26,29),.3); bl=lambda a,b:p.put(f&(mm>a)&(mm<b)&((z<1.18)|((z>=2.72)&(z<TOP-.05))),RD); bl(5.1,J[0]); bl(J[1],J[2]); bl(J[3],B-5.1)
    for e in (1,-1): d=mm if e>0 else B-mm; p.put((p.nx*e>.3)&(d<1.5)&(p.y*e>.0)&(p.y*e<.58)&(z<.92),RD)
    return dict(door=(28,30,33),cover=GY,led=(250,150,50),pan=(120,100,56),bellow=(70,73,76),gear=(150,154,157))
def alfa(w):
    def f_(p,mm,lo):
        RD,SI=(204,34,28),(178,182,186) if w=="a" else (222,224,225); z=p.z; f=p.flank; p.put(z>0,(28,30,33),.3); p.put(z<1.20,SI); p.put(z<.74,RD); p.put(f&(z>2.80)&(z<2.88),(200,203,205)); ne=np.minimum(mm,B-mm); p.put((p.nx*np.where(mm<B/2,1,-1)>.25)&(ne<1.3)&(z>.80)&(z<1.06),SI); p.put((ne<1.1)&(z<.80),RD)
        return dict(door=(26,28,31),mid=RD,rim=.05,b1=2.7,cover=RD,outline=RD if w=="a" else (236,190,30),yellow=None if w=="a" else (236,190,30),led=(250,150,50),pan=(200,160,40),bellow=(140,142,142),gear=(44,47,50),dz=(.34,2.66))
    return f_
LIV_={"dpotyrkysova":dpo,"pmdpzlutosedobila":pmdp,"dpmbbilocervena":drak,"dppstribrnocervenocerna":silver,"pidsedocervena":pid,"dppstribrnocervena":alfa("a"),"dppbilocervena":alfa("b")}
# ---------------------------------------------------------------- roof
def roof(o):
    def f(k,at,on):
        q=TOP-.03; gr=tuple(int(c*.72) for c in o["gear"]); P={"por":3.9,"alfa":4.6,"smart":4.2,"plus":4.4,"tango":3.75}[K]
        if k==0:
            pantograph(at(G0+P),1,TOP,TWIRE,col=o["pan"],w=.70,reach=1.30)
            if o["ac"]: trap(at(G0+2.5),at(G0+1.05),.66,q,q+.20,o["ac"],.08,.08)
            elif K=="por": trap(at(G0+2.9),at(G0+1.5),.62,q,q+.16,(150,154,158),.10,.10)
        a=P+1.2
        while a<B-1.8:
            b=a+(1.5,2.1,1.2,1.8)[int(a*3)%4]
            if b<B-1.2 and on(G0+a) and on(G0+b) and all(abs(j-a)>.45 and abs(j-b)>.45 and not a<j<b for j in J): h=(.10,.16,.07,.13)[int(a*5)%4]; box(at(G0+b),at(G0+a),-.72 if int(a*7)%2 else -.60,.60 if int(a*7)%2 else .72,q,q+h,gr if int(a*7)%3 else tuple(int(c*.9) for c in o["gear"]),.8,.03); [box(at(G0+b)+.2+.22*j,at(G0+b)+.26+.22*j,-.5,.5,q+h-.01,q+h+.012,(36,39,42),.9) for j in range(4)]
            a=b+.18
    return f
def below(k,at,on):
    n=len(CUTS)-2; col=(24,25,27)
    for e,m in ((1,G0+(.72 if K!="por" else .50)),(-1,CUTS[-1]-G0-.72)):
        if (e>0 and k==0) or (e<0 and k==n and BOTH):
            for s in (-1,1):
                box(at(m)-.06,at(m)+.06,s*(HW+.16)-.10,s*(HW+.16)+.10,1.95,2.42,col,.5,.03); rod((at(m),s*(HW-.08),2.74),(at(m),s*(HW+.16),2.42),.025,col)
                if K=="por" and s<0: rod((at(m)-.7,s*.75,3.12),(at(m)+.12,s*(HW+.10),3.02),.05,col); rod((at(m)+.12,s*(HW+.10),3.02),(at(m),s*(HW+.16),2.42),.05,col)                    # the long arm of the mirror
def spec():
    o=dict(S)
    class Q_:
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(LIV_[LIV](Q_(),np.full(1,5.),np.zeros(1,bool)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,rear=tail,paint=body(LIV_[LIV]),bogies=[(G0+b,1.85,.62) for b in BOG],roof=roof(o),below=below,cut=cut,bellow=(1.10,.36,TOP-.14),bellowcol=o["bellow"],free=1.9)
if __name__=="__main__": go(rows(spec()))

"""The makes that need no face of their own: one parametric face and tail, a row of measures a make. Heights are metres above the road; e = measured down from the roof edge (G.EDGE).
F (front): lo = lower edge of the windscreen in the middle / at the corner, w = its half width, top = its upper edge below the roof edge, e = how round its corners are (small = round), disp = half width of the display (0 = none) and its height,
  mask = (z, half width) black down to there under the screen, bar = (z, half height, half width, colour) the grille, badge = ("dot" | "text" | "star", z), lamp = (y0, y1, z0, z1, rise, colour, LED line), fog = (y, z), plate, chin = upper edge of the bumper, post = pillars in black
B (back): win = (half width, top, bottom below the roof edge, round) or None, black = everything above e - this is black, lamp = ("v" | "r" | "h", y0, y1, z0, z1): a strip, round lamps one over another, a flat cluster; grille = (u0, u1, z0, z1), bump = upper edge of the bumper, plate"""
from busface import *
SI=(174,179,183); DK=(26,28,31)
def gen(p,m,z,y,ay,g,o,G):
    F=G.F; E=G.EDGE; f=m<F.get("deep",1.05); top=E+F.get("rim",.04); p.put(f&(z<top),o["nose"]); p.put((m<F.get("deep",1.05)+.25)&(z>top),o["cap"]); a=np.clip(ay/1.2,0,1); lo=F["lo"][0]+(F["lo"][1]-F["lo"][0])*a**2; hi=E-F.get("top",.05)-.16*a**F.get("e",7); w=F.get("w",1.17)
    ws=f&(z>lo)&(z<hi)&(ay<w); p.put(ws,BLK,.3); d=F.get("disp",.88); dz=F.get("dz",.26); p.glass(ws&(z>lo+.05)&(z<(E-F.get("top",.05)-.10-dz if d else hi-.05))&(ay<w-.05)&(p.nx>.12),False,F.get("tint",(30,36,42))); p.put(ws&(z<lo+.19)&(ay<w-.25),(16,17,19),.4)
    low=(m<F.get("deep",.75))&(z<lo+.01); mk=F.get("mask"); ms=low&(z>mk[0]+.10*(ay/mk[1])**2)&(ay<mk[1]) if mk else None; mk and p.put(ms,BLK,.3); o["mask"] and p.put(low&(z>.60),o["mask"]); p.put((m<.75)&(z<o.get("chinz",F.get("chin",.56))),o["chin"]); o["half"] and p.put(low&(y>.02)&(~ms if mk else True),o["half"])
    b=F.get("bar"); b and p.put(g&(np.abs(z-b[0]-F.get("bow",.06)*a**2)<b[1])&(ay<b[2]),b[3],.25); stripe(p,low&(np.abs(z-F.get("str",.96))<.06),y,o); k=F.get("badge")
    if k: k[0]=="dot" and p.put(g&(np.hypot(y,z-k[1])<.06),SI,.2); k[0]=="star" and p.put(g&(np.abs(np.hypot(y,z-k[1])-.095)<.022),SI,.2); k[0]=="text" and p.put(g&(ay<.34)&(np.abs(z-k[1])<.040)&(noise(y,z*0,.085,7)>.36),(206,210,213) if b and sum(b[3])<200 else (110,116,121),.2)
    if d: dots(p,g,y,z,-d,d,E-F.get("top",.05)-.06-dz,E-F.get("top",.05)-.06,o["led"],seed=3)
    q=F.get("upper")                                                           # the upper windscreen of a double-decker
    if q: v=f&(z>q[0])&(z<q[1])&(ay<w); p.put(v,BLK,.3); p.glass(v&(z>q[0]+.05)&(z<q[1]-.05)&(ay<w-.05)&(p.nx>.1),True)
    y0,y1,z0,z1,rs,c,led=F["lamp"]; s=rs*(ay-y0); pod=g&(ay>y0+.25*np.abs(z-(z0+z1)/2-s))&(ay<y1)&(z>z0+s*.6)&(z<z1+s); p.put(pod,c,.25); led and p.put(pod&(z>z1+s-.05),(212,218,222),.2); ym=(y0+y1)/2+.08; zm=(z0+z1)/2+rs*(ym-y0)*.8; p.put(pod&(np.hypot(ay-y0-.13,z-(z0+z1)/2-rs*.1)<.06),(118,124,129) if sum(c)>300 else (176,182,187),.2); light(p,1,g,np.hypot((ay-ym)*.9,z-zm),.10)
    tcorner(p,1,1,m,zm+.02,.82,1.22,.11,near=.5); u=F.get("fog",(.96,.44)); p.put(g&(np.hypot(ay-u[0],z-u[1])<.05),(170,175,179)); plate(p,g,ay,z,F.get("plate",.50)); wz=F["lo"][0]; p.put(g&(np.abs(y-.05+(z-wz-.05)*1.3)<.016)&(z<wz+.58)&(z>wz+.02),(12,12,13))
def gen_back(p,x,z,u,ay,g,o,G):
    B=G.K; E=G.EDGE; p.put(g|(x<.14),o["rpanel"]); p.put((x<.5)&(z>E),o["rtop"]); k=B.get("black"); k and p.put(g&(z>E-k)&(z<E-.03)&(ay<B.get("bw",1.20)),BLK,.35); w=B.get("win"); o["rframe"] and not k and sum(o["rframe"])<150 and p.put(g&(z>1.6)&(z<E),o["rframe"])
    if w: q=rr(u,z,-w[0],w[0],E-w[2],E-w[1],w[3] if len(w)>3 else .12); k or p.put(g&q,BLK,.35); p.glass(g&rr(u,z,-w[0]+.06,w[0]-.06,E-w[2]+.07,E-w[1]-.07,.08),True); G.F.get("disp",.88) and dots(p,g,u,z,.32,.80,E-w[1]-.40,E-w[1]-.16,o["led"],seed=8)
    o["half"] and p.put(g&(u<0)&(z<(E-k if k else E-w[2]-.06 if w else 2.0)),o["half"]); r=B.get("grille"); r and louvre(p,g&(u>r[0])&(u<r[1])&(z>r[2])&(z<r[3]),z,.085,tuple(int(c*.50) for c in o["rpanel"]),tuple(int(c*.84) for c in o["rpanel"])); b=B.get("bump",.58); p.put(g&(z<o.get("rbumpz",b)),o["rbump"]); p.seam(g&(np.abs(z-b-.02)<.013),.6)
    t,y0,y1,z0,z1=B["lamp"]; zm=(z0+z1)/2; ym=(y0+y1)/2
    if t=="r": p.put(g&(ay>y0)&(ay<y1)&(z>z0)&(z<z1),(112,116,120) if B.get("grey",True) else o["rpanel"],.25); n=3; [p.put(g&(np.hypot(ay-ym,z-z0-(i+.5)*(z1-z0)/n)<.075),c,.2) for i,c in enumerate(((196,200,203),(206,124,42),(206,40,34)))]; zm=z0+2.5*(z1-z0)/n
    else: q=(g|(x<.14))&(ay>y0)&(ay<y1)&(z>z0)&(z<z1); p.put(q,(70,22,24) if t=="v" else (150,30,30),.25); p.put(q&(ay>y0+.04)&(ay<y1-.02)&(z>z0+.06)&(z<z1-.06),(156,28,30),.25); t=="h" and p.put(q&(ay<y0+(y1-y0)*.35),(196,200,203),.2)
    light(p,-1,g,np.hypot(ay-ym,(z-zm)*(.7 if t=="v" else 1)),.11,red=(224,42,36)); tcorner(p,-1,-1,x,zm,.90,1.28,.13,near=.45); plate(p,g,ay,z,B.get("plate",.80)); p.put(g&(np.hypot(ay-1.04,z-E+.10)<.05),(190,36,34))
def make(base="uw",H=2.95,bz=1.20,gt=None,f=None,b=None,rake=.34,bow=(.34,3.2,.12),rnd=.08,**k):
    """a type: H = height of the roof, bz = lower edge of the glazing, rake = how far the windscreen leans back at the roof edge, rnd = how round the roof's edge is"""
    E=H-.17; gt=gt or E-.04; d=dict(TYPES[base],ROOF=H,SEC=[(1.20,.30),(1.25,.45),(1.275,.75),(1.275,E-.16),(1.275-rnd*.25,E),(1.275-rnd*1.4,H-.07),(1.275-rnd*4.2,H-.03)],EDGE=E,BZ=bz,GT=gt,W=(bz+.10,gt-.12),drv=(.68,1.95,bz-.02),hop=gt-.56,
        nose=[(.30,.11),(.50,.03),(.80,0),(1.10,.04),(bz+.55,.05+rake*.30),(E-.45,rake*.78),(E,rake),(H-.06,rake+.22),(H+.01,rake+.62)],bow=bow,tail=[(.30,.07),(.60,0),(E-.5,.05),(E,.16),(H-.05,.26),(H+.01,.52)],round=(.17,4.6,.03),face=gen,back=gen_back,F=f,K=b,hatch=(),end=(.62,.62),
        mir=lambda c,z=E:ears(c,out=1.41,fwd=.05,z=(z-.98,z-.38),arm=(.55,1.16,z-.10),size=(.18,.26))); d.update(k); return d
V=lambda z0=.80,z1=1.50:("v",1.06,1.24,z0,z1)
# ---- MAN: the city buses of 2018 ("MAN NL 280 Lion's City 12C EfficientHybrid", "Man Lion's City 12C RTCA"), the ones before ("Horní Počernice, autobus 354", "Depo Hostivař, autobus ČSAD Benešov"), Lion's Intercity, Regio ("BL LK MAN 780"), Coach
# ---- Mercedes: Citaro O 530 and Conecto ("Autobus 1071 Veolia", "13-07-28-Ústí-32", "Brno, Autotec 2008, Mercedes-Benz Conecto"), Citaro C2, Intouro / Integro, Tourismo
# ---- Scania Citywide and Interlink
TYPES["il"]=make(H=3.40,bz=1.70,rake=.50,f=dict(lo=(1.06,1.14),w=1.17,disp=.70,mask=(.72,.66),badge=("dot",.88),lamp=(.70,1.22,.62,.90,.10,(60,64,68),True)),b=dict(win=(1.02,.10,.92),lamp=("r",1.02,1.20,.84,1.50),bump=.62,plate=1.00))
# ---- Iveco coaches: Evadys, Evadys H, Magelys PRO, Arway; Karosa Axer and Recreo; Otokar Vectio
TYPES["vec"]=make(H=3.04,bz=1.10,gt=2.84,rake=.44,f=dict(lo=(1.04,1.12),w=1.16,mask=(.80,.70),badge=("text",.90),lamp=(.64,1.22,.64,.82,.26,(70,74,79),True)),b=dict(win=(1.02,.10,.90),lamp=V(.80,1.40),bump=.58,plate=.86))
# ---- coaches: Setra GT-HD and HD, the double-decker S 531 DT, Irizar, Neoplan, VDL Futura, Beulas
TYPES["tl"]=make(H=3.78,bz=1.96,rake=.88,bow=(.50,2.6,.18),rnd=.06,f=dict(lo=(1.02,1.14),w=1.19,disp=.50,dz=.20,e=8,bar=(.76,.055,.70,DK),badge=("text",.92),lamp=(.58,1.24,.62,.80,.28,(70,74,79),True)),b=dict(win=(.98,.16,1.00,.08),lamp=V(.82,1.60),bump=.66,plate=.96))
TYPES["fut"]=make(H=3.70,bz=1.90,rake=.80,bow=(.50,2.6,.18),f=dict(lo=(1.04,1.18),w=1.18,disp=.50,dz=.20,e=4,bar=(.78,.05,.50,(120,125,129)),badge=("dot",.94),lamp=(.62,1.23,.62,.84,.36,(186,191,195),True)),b=dict(win=(.96,.14,1.00,.2),lamp=V(.82,1.56),bump=.66,plate=.96))
TYPES["bl"]=make(H=3.70,bz=1.94,rake=.80,bow=(.52,2.6,.18),f=dict(lo=(1.08,1.24),w=1.18,disp=.50,dz=.20,e=4,bar=(.80,.05,.60,(60,64,68)),badge=("dot",.96),lamp=(.62,1.23,.64,.86,.30,SI,True)),b=dict(win=(.94,.14,1.00,.25),lamp=("r",1.00,1.20,.86,1.56),bump=.66,plate=.96))
# ---- midibuses: Isuzu NovoCiti and Citibus, BMC, Temsa MD9, VDL MidCity, Solaris Alpino, Rošero First, Dekstra and Stratos
TYPES["bmc"]=make(H=2.96,bz=1.14,gt=2.68,rake=.38,f=dict(lo=(1.04,1.10),w=1.14,disp=.84,mask=(.82,.72),badge=("dot",.90),lamp=(.64,1.20,.62,.82,.22,(60,64,69),True)),b=dict(black=1.10,win=(1.02,.10,.86),lamp=V(.78,1.42),bump=.56,plate=.84),narrow=0.97,wd=0.9)
# ---- minibuses on a van: a bonnet, the cab, the built or the factory body
_van=dict(deep=2.5,lo=(1.30,1.34),w=.92,disp=.44,dz=.16,e=5,bar=(.86,.12,.46,(36,39,43)),badge=("star",.90),lamp=(.60,.92,.74,1.00,.12,SI,True),plate=.50,chin=.64)
TYPES["cyt"]=make(H=2.92,bz=1.30,gt=2.58,rake=.62,bow=(.50,2.6,.16),rnd=.10,f=dict(lo=(1.32,1.38),w=.98,deep=1.75,disp=.62,dz=.20,e=4,bar=(.84,.09,.52,(40,43,47)),badge=("text",.86),lamp=(.62,1.06,.72,1.00,.10,SI,False),plate=.50,chin=.60),b=dict(win=(.92,.14,.96,.2),lamp=("r",.94,1.12,.72,1.36),bump=.56,plate=.80),end=(.50,.50),nose=[(.30,.10),(.50,.02),(.92,.02),(1.12,.22),(1.28,.62),(2.22,1.16),(2.58,1.36),(2.80,1.72),(2.93,2.30)],drv=(1.38,2.02,1.26),narrow=0.9,wd=0.78)
TYPES["spr"]=make(H=2.80,bz=1.26,gt=2.36,rake=1.30,bow=(.34,3.0,.12),rnd=.12,f=_van,b=dict(win=(.78,.16,.90),lamp=("v",.88,1.00,.84,1.50),bump=.56,plate=1.00),end=(.34,.34),nose=[(.30,.10),(.50,.02),(.90,.0),(1.10,.10),(1.20,.55),(1.32,.95),(2.20,1.62),(2.52,1.92),(2.70,2.30),(2.81,2.9)],drv=(1.75,2.55,1.24),van=True,narrow=0.8,wd=0.7)
TYPES["sprb"]=dict(TYPES["spr"],nose=[(.30,.10),(.50,.02),(.90,.0),(1.10,.10),(1.20,.50),(1.32,.85),(2.05,1.40),(2.20,1.20),(2.70,1.30),(2.81,1.6)])
TYPES["vw"]=make(H=1.96,bz=1.10,gt=1.66,rake=1.10,bow=(.30,3.0,.10),rnd=.14,f=dict(_van,lo=(1.12,1.16),w=.84,disp=0,lamp=(.56,.88,.66,.84,.10,SI,True),bar=(.74,.06,.40,(36,39,43)),badge=("dot",.80)),b=dict(win=(.74,.12,.62),lamp=("v",.80,.92,.80,1.34),bump=.50,plate=.80),end=(.30,.30),nose=[(.30,.10),(.46,.02),(.72,.0),(.92,.12),(1.04,.58),(1.12,.94),(1.62,1.46),(1.80,1.86),(1.97,2.7)],drv=(1.75,2.40,1.08),van=True,narrow=0.75,wd=0.66)
# ---- single types: Bozankaya SNG 12T of Prague, Ekova Electron 12 and Unvi Urbis DD of Ostrava, Volvo 7900, Škoda 21Tr (their family.yaml names what the photographs show)
TYPES["boz"]=make(H=3.02,bz=1.02,gt=2.84,rake=.30,f=dict(lo=(.98,1.02),w=1.19,top=.03,mask=(.66,1.18),badge=("text",.90),lamp=(.70,1.16,.70,.84,.10,DK,True),plate=.48,chin=.50),b=dict(black=1.16,win=(1.06,.10,.90),lamp=V(.80,1.44),bump=.58,plate=.90))
TYPES["eko"]=make(H=3.02,bz=1.06,gt=2.66,rake=.30,f=dict(lo=(1.02,1.06),w=1.18,top=.05,mask=(.92,1.14),badge=("dot",.84),lamp=(.74,1.18,.62,.84,.08,SI,True),plate=.50),b=dict(win=(1.04,.14,.94),lamp=("r",1.02,1.20,.78,1.42),bump=.58,plate=.90,grille=(-.6,.6,1.1,1.4)))
TYPES["urb"]=make(H=4.02,bz=2.52,rake=.50,bow=(.40,2.9,.14),f=dict(lo=(1.10,1.16),w=1.17,top=1.52,disp=.80,dz=.24,upper=(2.52,3.76),badge=("dot",.88),lamp=(.68,1.20,.62,.86,.16,SI,True)),b=dict(win=(1.02,.12,1.20),lamp=V(.80,1.60),bump=.62,plate=.96,grille=(-.7,.7,1.3,1.8)),deck=(1.16,2.04))
TYPES["tr21"]=make(H=2.94,bz=1.30,gt=2.60,rake=.22,bow=(.24,3.8,.08),rnd=.06,f=dict(lo=(1.14,1.16),w=1.18,top=.10,disp=.80,badge=("dot",.96),lamp=(.74,1.12,.66,.82,0,SI,False),plate=.48),b=dict(win=(1.06,.14,.92),lamp=("r",1.02,1.20,.78,1.40),bump=.58,plate=.86))
# door mirrors of a van's cab, beside the front edge of its door (on the big buses they hang before the screen)
def door(w,at=1.45,z=1.42): return lambda c:ears(c,out=w+.15,fwd=-at,z=(z,z+.52),arm=(at+.10,w-.10,z+.30),size=(.16,.22))
for k_,w_,a_,z_ in (("spr",1.00,1.90,1.36),("sprb",1.00,1.90,1.36),("vw",.95,1.72,1.08)): TYPES[k_]["mir"]=door(w_,a_,z_)
for k_,w_ in (("cbus",1.18),("neoc",1.20),("bmc",1.20),("md9",1.20)):                     # narrow midibuses: the arms stay at their wall
    if TYPES[k_].get("narrow",1)<1: TYPES[k_]["mir"]=(lambda w:lambda c:ears(c,out=w+.13,fwd=.05,z=(1.86,2.42),arm=(.55,w-.06,2.62),size=(.16,.24)))(w_)
for k_ in ("vw",): TYPES[k_]["sdisp"]=False                                 # a plain minibus: no route displays

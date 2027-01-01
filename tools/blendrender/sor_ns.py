# The SOR NS body: NS 12, NS 18, the gas NSG 12 and NSG 18, the electric NS 12 (ENS 12) and NS 18. 12.0 and 18.75 m long, 2.55 wide, 2.995 high; axles 2.70 m
# and 5.90 m apart, the joint at 11.1 m. Doors, windows and the paint of each town after Wikimedia Commons: "SOR NS 12, Libchavy 01-03", "SOR NS12 back" (Třinec),
# "Opava, SOR NSG 12 č. 178", "Plzeňský autobus SOR NS12", "Hradec Králové, SOR NS 18, July 2024", "Hradec Králové, Lipová, konečná",
# "SOR NS 12 Hradec Kralove", "SOR NS 12 DPMHK Pod Strani", "SOR ENS 12 bus - Prague III", "SOR NS 12 electric na třídě T. G. Masaryka, Frýdek-Místek", "SOR NSG 12 - Baška,
# u cihelny", "SOR NS 12 7732, Brno, Pálavské náměstí", "Brno, Staré Brno, Mendlovo nám., SOR NS 12 č. 7737", "SOR NS 12 Electric Olomouc 2024 2", "SOR NS 18, Libchavy 02",
# "Prototyp SOR NS 18", "Plzeňský autobus SOR NS 18", "Liberec I-Staré Město - náhradní autobusová doprava .. Průmyslová škola", "Trams in Liberec (8)"; busphoto.eu 851713 and 851715
# (Třebíč), 879161 (Ústí); the press pictures of ČEZ of the electric cars of Kladno (August 2024) and Opava (February 2026).
# Chomutov's paint after its trolleybus 109 (transphoto.org 2336159) and Urbino 324 (busphoto.eu 665058).
# Not seen on a photograph: the NSG of Chomutov, the rears of Most, Prague's 5998 and Zlín; Karviná, Krnov, Havířov, Jihlava and Karlovy Vary follow the earlier drawings.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bus import *
OP,N=FAM.split("/"); ART="18" in N; EL="electric" in N or N=="ens_12"; GAS="nsg" in N; LOW=FAM in("dpmhk/sor_ns_12_electric","dpmo/sor_ns_12_electric") or LIV=="zelenametaliza"; TALL=EL and not LOW      # the electric cars of 2018 have a flat roof, those since 2024 a tall one
B,J=(18.75,(11.10,)) if ART else (12.0,())
AX=[(2.70,"s"),(8.60,"t")] if not ART else [(2.70,"s"),(8.60,"t"),(15.35,"t")]; A0=AX[0][0]
DR=[(.52,1.76),(4.83,6.16),(9.47,10.80)] if not ART else [(.52,1.76),(4.80,6.10),(12.65,13.95),(16.20,17.50)]
ROOF=2.83; SEC=polysec([(1.18,.30),(1.25,.44),(1.275,.72),(1.275,2.44),(1.255,2.60),(1.18,2.73),(1.03,2.80),(.5,2.825),(0,ROOF)])
NZ=[.30,.50,.78,1.05,1.60,2.20,2.55,2.72,ROOF+.001]; NM=[.13,.04,.0,.03,.09,.20,.34,.50,.92]
def nose(z): return (float(pchip(NZ,NM,np.array([min(max(z,.30),ROOF)]))[0]),.46,3.0,.10)
def tail(z): return (float(np.interp(z,[.30,.60,1.4,2.6,ROOF],[.07,.0,.02,.10,.13])),.20,4.5,.03)
sm=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
def lift(m,y,z):                                                            # the dome over the windscreen and the raised edge round the engine at the rear; the battery roofs
    w=sm((z-2.42)/.36)
    if LOW: return w*.165
    if TALL: return sm((z-2.55)/.25)*(.165+.265*sm((m-.25)/.85))
    return w*(.165*sm((3.35-m)/1.65)+.165*sm((m-(B-1.45))/.55)*np.maximum(sm((np.abs(y)-.90)/.16),sm((m-(B-.42))/.16)))
BZ,GT=1.14,2.60                                                             # the lower and the upper edge of the black window band
def split(a,b,w=1.16,g=.07): n=max(1,round((b-a+g)/(w+g))); u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
ST=[j for j in J]; WR=[]; WL=[(.60,1.92)]
for a,b in zip([1.84]+[d[1]+.10 for d in DR[1:]],[d[0]-.10 for d in DR[1:]]+[B-.62]): 
    cuts=[a]+[x for j in J if a<j<b for x in (j-.34,j+.34)]+[b]; [WR.extend(split(p,q)) for p,q in zip(cuts[::2],cuts[1::2]) if q-p>.4]
cuts=[2.06]+[x for j in J for x in (j-.34,j+.34)]+[B-.92]; [WL.extend(split(p,q,1.20)) for p,q in zip(cuts[::2],cuts[1::2])]
# ---------------------------------------------------------------- what a livery sets
WT,GY=(214,217,219),(198,202,204)
S=dict(low=[(.56,(186,28,34)),(9,WT)],roof=WT,cant=None,strip=(186,28,34),cap=(20,21,23),arch=WT,smile=(186,190,193),chin=(186,28,34),lamps=(192,196,199),pod=None,door=(30,32,35),
       rtop=(20,21,23),rframe=(20,21,23),rpanel=WT,rbump=(186,28,34),foot=None,led=AMBER,extra=None,rim=(164,168,171),face2023=False,sill=None,bar=(214,178,30),mirror=(26,27,29),half=None,arch_line=None,ahead=True,top=GT,rails=True,mark=None,cantline=None,grille=(14,15,17))
LINE=[.30,.60,1.20,1.80,2.30,2.60,2.76,2.88,3.01]; LM=[.30,.36,.37,.40,.49,.74,1.12,1.48,1.76]
if TALL: LINE=[.30,.60,1.20,1.80,2.30,2.60,2.85,3.10,3.27]; LM=[.30,.36,.37,.40,.49,.66,.84,1.06,1.34]                         # the strip up the pillar and over the roof, its middle
def paint(o):
    def f(p,m,k):
        z,ay,y=p.z,p.ay,p.y; R,Lf=p.side(-1),p.side(1); fl=p.flank; x=B-m; top=o["roof"]
        p.put(z>-9,top,.35); cant=o["cant"] or top; bands(p,z<BZ+.01,z,o["low"]); p.put((z>=BZ)&(z<2.74)&(ay>1.1),cant)
        blk=(8,9,10); p.put((fl|(m<1.2))&(z>BZ)&(z<o["top"]),blk,.42); o["cantline"] and p.put((ay>1.0)&(z>2.60)&(z<2.72),o["cantline"]); o["sill"] and p.put(fl&(z>BZ-.07)&(z<BZ+.05),o["sill"])
        d0=np.hypot(m-A0,z-WD/2); front=(fl|(m<1.2))&(z<=BZ)&(m<A0+.42)&(d0>.78)&(z>.56); front&=o["ahead"]; p.put(front,blk,.42); o["arch"] and p.put(fl&(d0<.78)&(m<A0+.64)&(z>.56),o["arch"]); o["arch_line"] and p.put(fl&(d0>.70)&(d0<.82)&(m<A0+.50)&(z>.50),o["arch_line"]); p.seam(fl&(rings(AX,m,z)<.635),.35)
        o["extra"] and o["extra"](p,m,x,z,R,Lf)
        for s,W in ((R,WR),(Lf,WL)):
            for i,(a,b) in enumerate(W):
                cab=s is Lf and i==0; z0=1.06 if cab else 1.24; p.glass(s&rr(m,z,a,b,z0,2.36,.05),not cab); cab or p.put(s&(m>a)&(m<b)&(np.abs(z-2.02)<.014),(50,53,56))
        for a,b in DR:
            plugdoor(p,R,m,a,b,.34,2.42,o["door"],rim=.085,bot=.14); o["foot"] and p.put(R&(m>a+.02)&(m<b-.02)&(z<.52),o["foot"]); o["rails"] and p.put(R&(np.abs(np.abs(m-(a+b)/2)-.10)<.026)&(z>.58)&(z<2.34),(206,208,210))
            for c,e in ((a,1),(b,-1)): w=(b-a)/2; p.put(R&(np.abs(z-(1.34-.95*(e*(m-c)-.16)))<.030)&(e*(m-c)>.16)&(e*(m-c)<w-.10),o["bar"])
        a,b=WR[0]; dots(p,R,-m,z,-b+.06,-a-.10,2.14,2.36,o["led"],seed=6)
        # the engine tower in the left rear corner and its grilles
        if not EL: louvre(p,Lf&(x>.16)&(x<.66)&(z>1.30)&(z<2.52),z,.09,(14,15,17),(58,62,65)); louvre(p,R&(x>.16)&(x<.48)&(z>1.30)&(z<2.52),z,.09,(14,15,17),(58,62,65))
        # ---- the front
        g=(p.nx>.28)&(m<1.3)&(z<2.72); c=pchip(LINE,LM,np.clip(z,.30,3.01)); cap=(m<c)&(m<1.9); p.put(cap&(z>2.30),o["cap"],.25)
        p.put(cap&(z<=2.72),blk,.35); w=cap&rr(y,z,-1.19,1.19,1.10,2.66,.18); p.glass(w&(z>1.16),False,(30,36,42)); p.put(w&(z<1.34)&(ay<.9),(16,17,19),.4)
        dots(p,g,y,z,-.86,.86,2.24,2.56,o["led"],seed=3); p.put(g&(np.abs(y+.05-(z-1.2)*1.1)<.016)&(z<1.7)&(z>1.16),(12,12,13))
        v=.76+.34*np.clip(ay/1.16,0,1)**1.7; q=(m<c)&(z<v+.02)                                                                    # below the curved line of the nose
        p.put(q,o["chin"]); o["half"] and p.put(q&(y>.14),o["half"]); o["mark"] and o["mark"](p,q,y,z); lm=q&(ay>.66+.16*(v-z))&(z>.52); p.put(lm,o["lamps"],.25); low=q&(z<.50+.10*np.clip((ay-.60)/.5,0,1))&~((ay>.50)&(ay<.66)); p.put(low,(22,23,25),.5); p.put((m<c)&(np.abs(z-v)<.045),o["smile"],.25)
        p.put(g&(ay<.27)&(z>.36)&(z<.47),(206,208,206)); light(p,1,g,np.hypot((ay-.93)*.8,z-.74),.10); tcorner(p,1,1,m,.74,.80,1.12,.10,near=.5); p.put(g&(ay<.07)&(np.abs(z-.98)<.05),(168,172,175))
        st=np.abs(m-c)<np.interp(z,[2.4,2.62,2.8,2.9],[.068,.11,.16,.13]); p.put(st&((ay>1.02)|(z>2.74))&(z>.34),o["strip"])
        # ---- the rear
        g=(p.nx<-.45)&(x<.9); u=-y                                                                                                   # u: + is the right as one stands behind the bus (its right side, y < 0)
        p.put(g|(x<.10)&(z<2.72),o["rframe"]); p.put((x<.46)&(z>2.72)&(z>ROOF-.02),o["rtop"]); p.put(g&(z>2.62),o["rtop"])
        vr=1.30+.14*np.clip(ay/.95,0,1)**2; win=g&(ay<1.0)&(z>vr)&(z<2.58); p.put(win,blk,.35); p.glass(g&rr(u,z,-.92 if EL else -.20,.94,1.56,2.50,.06),True); EL or louvre(p,g&(u>-.90)&(u<-.32)&(z>1.62)&(z<2.48),z,.10,(14,15,17),(62,66,70))
        dots(p,g,u,z,.34,.84,2.16,2.42,o["led"],seed=8); p.put(g&(z<=vr)&(z>.62),o["rpanel"]); lt=g&(ay>.99)&(z>.64)&(z<1.44); p.put(lt,o["lamps"],.3); p.put(g&(z<=.62),o["rbump"]); o["half"] and p.put(g&(u>-.97)&(u<-.10)&(z<vr),o["half"]); p.put((x<.55)&(z<=.62)&(ay>.88)&(g|fl),(24,25,27),.6)
        p.put(g&(ay<.27)&(z>.70)&(z<.82),(206,208,206)); light(p,-1,g,np.hypot(ay-1.10,z-1.06),.13,red=(214,40,34)); tcorner(p,-1,-1,x,1.06,.95,1.28,.12,near=.5); [p.put(g&(np.hypot(ay-1.10,z-q)<.085),(150,26,26),.2) for q in (.80,1.30)]; p.put(g&(np.hypot(ay-1.02,z-2.68)<.06),(190,36,34))
        well=(not EL)&(m>B-1.5)&(x>.40)&(ay<.92)&(z>2.6); p.put(well,(44,46,48),.9); p.c[well]*=(.55+.45*(np.mod(m[well],.22)<.12))[...,None]
        p.weather(2.74,dirt=.55,light=.10 if sum(top)>560 else 0,soot=[(B-.9,-.5,.7,.5,.35)] if not EL else ())
    return f
# ---------------------------------------------------------------- what stands on the roof: (from, to, half width, height, kind)
def roof(o,parts):
    pod=o["pod"] or o["roof"]
    def f(k,at,on):
        for a,b,w,h,kind in parts:
            if not on((a+b)/2): continue
            if callable(pod): col=pod((a+b)/2)
            else: col=pod
            z0=ROOF-.05; x0,x1=at(b),at(a)
            if kind=="ac": trap(x0,x1,w,z0,ROOF+h,col,.22,.20,low=z0+.07); [box(x0+(x1-x0)*q-.30,x0+(x1-x0)*q+.30,-w+.30,w-.30,ROOF+h-.01,ROOF+h+.015,tuple(int(c*.52) for c in col),.7) for q in (.28,.72)]
            elif kind=="gas": trap(x0,x1,w,z0,ROOF+h,col,.55,.16,low=z0+.18)
            elif kind=="flat": box(x0,x1,-w,w,ROOF+h-.10,ROOF+h+.012,tuple(int(c*.93) for c in col),.6,.02); [box(x0+(x1-x0)*q/3-.014,x0+(x1-x0)*q/3+.014,-w+.04,w-.04,ROOF+h,ROOF+h+.018,tuple(int(c*.66) for c in col),.7) for q in (1,2)]
            else: box(x0,x1,-w,w,z0,ROOF+h,(70,73,76),.7,.03)
        for m in ((7.6,) if not (GAS or EL) else ())+((14.9,) if ART else ()):
            if on(m): box(at(m)-.28,at(m)+.28,-.30,.30,ROOF-.02,ROOF+.06,tuple(int(c*.86) for c in (pod(m) if callable(pod) else o["roof"])),.6,.03)
    return f
AC=[(4.15,6.95,.86,.20,"ac")]
_T=[(1.75,4.1,.90,.445,"flat"),(4.2,6.5,.90,.445,"flat"),(6.6,8.9,.90,.445,"flat"),(9.0,10.6,.82,.49,"ac")]; _L=[(2.2,4.6,.88,.185,"flat"),(4.7,7.1,.88,.185,"flat"),(7.2,9.6,.88,.185,"flat"),(9.8,11.2,.80,.21,"ac")]
PARTS={"sor_ns_12":AC,"sor_ns_18":[(4.0,6.5,.86,.20,"ac"),(12.3,14.5,.82,.20,"ac")],"sor_nsg_12":[(1.85,5.9,1.04,.50,"gas"),(5.75,7.8,.92,.28,"ac")],"sor_nsg_18":[(2.6,4.6,.86,.20,"ac"),(5.2,10.5,1.04,.48,"gas"),(12.6,14.8,.86,.20,"ac")],
       "ens_12":_T,"sor_ns_12_electric":_L if LOW else _T,"sor_ns_18_electric":[(1.75,4.1,.90,.445,"flat"),(4.2,6.5,.90,.445,"flat"),(6.6,8.3,.82,.49,"ac"),(8.5,10.4,.90,.445,"flat"),(12.0,14.2,.90,.445,"flat"),(14.4,16.0,.82,.49,"ac")]}
# ---------------------------------------------------------------- the towns
RD=(196,26,34); BK=(20,21,23); SI=(186,190,193)
def columns(spans,col):
    """the red columns of Prague's buses, up the side and across the roof"""
    def e(p,m,x,z,R,Lf):
        for a,b in spans: p.put((m>a)&(m<b)&(z<BZ)&p.flank,col); p.put((m>max(a,2.35))&(m<b)&(z>=(2.72 if TALL else 2.64)),col)
    return e
def pida():                                                                # PID since 2021: grey, the red columns, one half of the nose and of the rear red, black up to the roof
    G=(200,203,205); sp=[(1.75,3.75),(7.60,9.47)] if not ART else [(1.75,3.75),(6.45,8.00),(14.30,16.20)]
    return dict(low=[(9,G)],roof=(206,209,210),arch=RD,cant=(26,27,29),top=2.68,strip=(204,207,209),chin=G,smile=(176,180,183),extra=columns(sp,RD),rpanel=G,rbump=G,half=RD,foot=None,rails=not EL,
                pod=lambda m:RD if any(a<m<b for a,b in sp) else (206,209,210))
def pidb():                                                                # the tricolour: blue roof, white band, red below
    BL,W=(28,70,140),(216,218,220); return dict(low=[(.86,RD),(9,W)],roof=BL,cap=BL,strip=(204,207,209),arch=W,chin=W,smile=SI,rtop=BL,rframe=BL,rpanel=W,rbump=RD,foot=RD)
def dpp(): return dict(low=[(.86,RD),(9,WT)],strip=RD,arch=WT,chin=RD,smile=SI,foot=RD,rpanel=WT,rbump=RD)
def brno(): return dict(low=[(.84,RD),(9,WT)],strip=RD,arch=None,chin=RD,smile=WT,rpanel=(22,23,25),rbump=RD,led=GREEN_LED,foot=RD)
def hradec():                                                              # a yellow line over the red, which follows the wheel arch
    R_,Y=(206,34,26),(236,180,14); return dict(low=[(1.07,R_),(9,Y)],strip=R_,arch=R_,arch_line=Y,chin=Y,smile=SI,foot=R_,rpanel=Y,rbump=R_,rtop=BK,led=AMBER)
def trinec(): L=(140,198,30); return dict(low=[(.70,L),(9,WT)],strip=L,chin=WT,smile=L,rtop=L,rframe=L,rpanel=WT,rbump=L,pod=L,led=WHITE_LED,rails=False)
def opava(): return dict(low=[(.84,RD),(9,WT)],cantline=RD,strip=RD,arch=WT,chin=RD,smile=WT,led=GREEN_LED,rpanel=WT,rbump=RD,rframe=WT,rtop=WT,rails=False)
def ribbon(p,m,x,z,R,Lf):                                                  # Opava's electric cars: a red ribbon in waves with a loop, and one more over the roof
    c=(200,30,38); w=.15
    for s,f in ((R,1),(Lf,1)):
        v=s&(z>.34); M=[1.95,2.7,3.4,4.0,4.6]; Z=[.62,1.22,.96,.66,1.30]; p.put(v&band(m,z,M,Z,w)&(z<2.5),c); p.put(v&(np.abs(np.hypot((m-4.55)*.95,z-1.72)-.42)<w*.6),c)
        p.put(v&band(m,z,[4.9,5.7,6.6,7.5,8.6,9.6,10.7,11.6],[1.42,.92,.70,.98,1.22,.94,.66,1.30],w),c)
    p.put((z>2.66)&(p.ay>.5)&(np.abs(z-2.92-.16*np.sin((m-2.2)*1.35))<.075)&(m>1.5)&(m<8.5),c)
def opava_e(): return dict(low=[(9,WT)],strip=WT,chin=WT,smile=WT,extra=ribbon,led=GREEN_LED,rframe=WT,rtop=WT,rbump=(196,199,201),rails=False)
def olomouc():                                                             # white between red lines, a navy skirt
    N_=(34,40,112); return dict(low=[(.62,N_),(.76,RD),(9,WT)],sill=RD,strip=RD,arch=WT,arch_line=RD,chin=N_,smile=SI,led=GREEN_LED,cantline=RD,rpanel=WT,rbump=N_,rails=False)
def plzen():                                                               # a red edge over the windows, white with a red line, dark red at the bottom
    D=(150,24,40); return dict(low=[(.66,D),(1.05,WT),(9,RD)],cantline=RD,strip=RD,arch=RD,chin=RD,smile=SI,foot=D,rpanel=WT,rbump=RD)
def usti():                                                                # white even under the driver's window, the red climbing to the windows at the rear
    r_=(206,38,32); a=(7.0,7.65) if not ART else (14.0,14.65)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(z<BZ)&(z<.68+.5*np.clip((m-a[0])/(a[1]-a[0]),0,1)),r_)
    return dict(low=[(.68,r_),(9,WT)],top=2.44,cant=WT,strip=r_,arch=None,ahead=False,chin=WT,smile=WT,lamps=(34,36,39),extra=e,rpanel=r_,rbump=r_)
def liberec():
    G,O_=(20,104,82),(222,156,30); return dict(low=[(.58,G),(.92,O_),(9,WT)],strip=O_,arch=WT,chin=G,smile=O_,rtop=G,rframe=G,rpanel=WT,rbump=O_,led=WHITE_LED,rails=False)
def kladno():                                                              # red under the windows, sweeping up at the tail, white skirt; red lamps in a white nose
    r_=(212,36,30)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(x<.46)&(z>.56)&(x>.04),WT); p.put(p.flank&(np.abs(x-.62+.30*np.clip((z-.7)/1.9,0,1))<.10)&(z>.56)&(z<2.55),r_)
    return dict(low=[(.56,WT),(9,r_)],strip=WT,arch=r_,chin=WT,smile=WT,lamps=r_,extra=e,rbump=BK)
def trebic():
    r_=(204,34,36)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(m<A0)&(z<.60),r_)
    return dict(extra=e,low=[(.84,WT),(9,r_)],strip=r_,arch=r_,chin=WT,smile=r_,led=WHITE_LED,rpanel=r_,rbump=BK,rails=False)
def most(): Y=(238,196,20); return dict(low=[(.38,(44,46,48)),(9,Y)],strip=Y,arch=Y,chin=RD,smile=SI,led=GREEN_LED,rframe=Y,rtop=Y,rpanel=WT,rbump=RD,foot=Y)
def zlin(): Y,N_=(232,150,24),(24,72,164); return dict(low=[(.80,N_),(9,Y)],roof=(236,160,34),strip=N_,arch=Y,chin=N_,smile=SI,led=GREEN_LED,rpanel=Y,rbump=N_,foot=N_)
def jihlava(): C,r_,g_=(224,213,188),(200,42,34),(58,64,70); return dict(low=[(.50,g_),(.86,r_),(9,C)],roof=(228,218,196),cantline=r_,strip=r_,arch=C,chin=r_,smile=C,rpanel=C,rbump=r_)
def vary():
    N_,GR,TQ=(18,118,206),(70,178,96),(20,190,204)
    def e(p,m,x,z,R,Lf):                                                   # patches of triangles behind the front wheel and before the tail
        for a,n in ((3.75,4),(9.7,3)):                                       # larger than they are, or they would melt into the blue
            for i in range(n): u=(m-a-i*.56)/.56; p.put(p.flank&(z<1.02)&(z>.36)&(np.abs(u)<(1.02-z)/1.3+.05)&(z<1.02-.05*(i%3)),(GR,TQ)[i%2])
    return dict(low=[(.80,N_),(9,WT)],strip=WT,arch=WT,chin=N_,smile=WT,lamps=(206,209,211),extra=e,rpanel=WT,rbump=N_)
def chomutov():                                                            # a light blue band under a grey line, a blue nose with the city's green dachshund
    b_=(34,132,214)
    def e(p,m,x,z,R,Lf): p.word(R,-m,-9.3,-8.95,.95,1.12,(70,170,70),size=.2,much=.1)
    def dog(p,q,y,z): p.put(q&((np.abs(z-.70-.04*np.sin(y*9))<.055)&(y>.16)&(y<.60)|(np.hypot(y-.20,z-.76)<.085)|(np.abs(y-.52)<.035)&(np.abs(z-.63)<.07)|(np.abs(y-.27)<.035)&(np.abs(z-.63)<.07)),(66,176,62))
    return dict(low=[(.78,b_),(.92,(168,174,178)),(9,WT)],strip=b_,arch=None,chin=WT,smile=b_,mark=dog,rpanel=WT,rbump=b_)
def karvina():                                                             # black from the roof down to the wheels, the city's name in white on it
    W=(222,225,227)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(z<=BZ+.02)&(z>.66),(8,9,10),.42); [letters(p,s,u,z,a,.70,.50,"KARVINA",W,w) for s,u,a,w in ((R,-m,-7.90,.40),(Lf,m,3.9,.86))]
    return dict(low=[(9,W)],roof=W,cantline=W,strip=W,arch=None,chin=W,smile=W,lamps=(34,36,39),extra=e,led=WHITE_LED,rframe=W,rtop=W,rpanel=W,rbump=W)
def chevrons(p,m,x,z,R,Lf):                                                # Krnov: pairs of a yellow and a blue chevron
    Y,b_=(232,172,20),(40,84,160)
    for s in (R,Lf):
        for a,c,h in ((4.1,.80,.24),(5.4,.70,.18),(7.1,.82,.24),(9.1,.74,.20),(10.9,.80,.24),(3.3,1.75,.34),(7.0,1.85,.30)):
            for q,col in ((0,Y),(.38,b_)): d=np.abs(z-c); p.put(s&(d<h)&(np.abs(m-a-q-d*.8)<.15),col)
def krnov(): return dict(low=[(9,WT)],strip=WT,chin=(26,27,29),smile=SI,sill=BK,extra=chevrons,rpanel=WT,rbump=WT,rframe=WT,rtop=WT)
def skyline(p,m,x,z,R,Lf):                                                 # Frýdek-Místek: the drawn town along the lower side, black and sky blue on white
    q=p.flank&(z<BZ)&(m>1.8); n=noise(np.floor(m/.16)*.16,np.floor(z/.11)*.11,.19,41); k=noise(m,z,1.0,44); p.put(q&(n>.56)&(z<.55+.62*k+.1),(40,44,50)); p.put(q&(noise(np.floor(m/.22)*.22,np.floor(z/.09)*.09,.25,52)>.70),(66,150,186))
def frydek_e(): return dict(low=[(9,WT)],strip=WT,chin=WT,smile=WT,extra=skyline,led=WHITE_LED,rframe=WT,rtop=WT,rpanel=WT,rbump=WT,rails=False)
def frydek_g():
    G,sk,gr=(196,200,203),(122,178,206),(62,150,84); return dict(low=[(.98,sk),(1.05,(60,64,68)),(9,G)],roof=G,strip=G,arch=sk,chin=G,smile=SI,led=WHITE_LED,rframe=(206,210,212),rtop=(200,204,206),rpanel=(212,215,217),rbump=gr,rails=False)
def green():                                                               # the first electric cars of Frýdek-Místek and Havířov, green metallic
    D,L=(22,104,52),(34,150,70); return dict(low=[(.98,L),(1.06,(14,66,36)),(9,L)],roof=(28,116,60),strip=D,arch=L,chin=D,smile=SI,rpanel=L,rbump=(14,70,36),foot=L,rails=False)
def havirov():
    b_,d_=(52,140,206),(18,108,182)
    def e(p,m,x,z,R,Lf):                                                   # the three arches of the city and its motto
        for s,u,a in ((R,-m,-7.6),(Lf,m,3.7)):
            [p.put(s&(np.abs(np.hypot(u-a-i*.42,z-.66)-.24)<.055)&(z>.66),(214,217,219)) for i in range(3)]; p.word(s,u,a+1.5,a+3.3,.70,.90,(232,196,44),size=.07)
    return dict(low=[(9,d_)],roof=b_,strip=b_,cap=BK,arch=d_,chin=d_,smile=d_,lamps=(34,36,39),extra=e,led=WHITE_LED,rframe=b_,rtop=b_,rpanel=d_,rbump=d_,rails=False)
def breclav(): A,b_=(232,150,24),(28,56,160); return dict(low=[(.80,b_),(9,A)],roof=(236,160,34),strip=A,arch=A,chin=A,smile=A,lamps=(226,150,30),led=GREEN_LED,rpanel=A,rbump=b_)      # BORS, by the register and the operator's other buses
TOWN={"borszlutomodra":breclav,"trinecbilozelena":trinec,"dpmhkcervenozlutobila":hradec,"pidsedocervena":pida,"pidcervenomodrobila":pidb,"dppcervenobila":dpp,"dpmbbilocervena":brno,"mdpobilocervena":opava,"mdpobilagrafika":opava_e,"dpmobilomodrocervena":olomouc,
      "pmdpcervenocernobila":plzen,"dpmulbilocervena":usti,"dpmljzelenobila":liberec,"kladnobilocervena":kladno,"trebicbilocervena":trebic,"mostzlutocervena":most,"dszozlutomodra":zlin,"jihlavakremovocervena":jihlava,"dpkvbilomodra":vary,
      "dpchjbilomodra":chomutov,"karvinabilocerna":karvina,"krnovbila":krnov,"frydekmistekpolep":frydek_e if EL else frydek_g,"zelenametaliza":green,"havirovmodra":havirov}
def spec():
    o={**S,**TOWN[LIV]()}; return dict(cuts=(0,*J,B),sec=SEC,front=nose,rear=tail,lift=lift,paint=paint(o),axles=AX,rim=o["rim"],roof=roof(o,PARTS[N]),mirrors=ears(o["mirror"]),bellow=(1.10,.42,2.74),bellowcol=(140,143,145))
if __name__=="__main__": go(rows(spec()))

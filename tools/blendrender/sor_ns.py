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
OP,N=FAM.split("/"); ART="18" in N or "33tr" in N; TR="tr" in N or "tns" in N; EL="electric" in N or N=="ens_12" or TR; GAS="nsg" in N; LOW=FAM in("dpmhk/sor_ns_12_electric","dpmo/sor_ns_12_electric") or LIV=="zelenametaliza"; TALL=EL and not LOW      # the electric cars of 2018 have a flat roof, those since 2024 a tall one
B,J=(18.75,(11.10,)) if ART else (12.0,())
AX=[(2.70,"s"),(8.60,"t")] if not ART else [(2.70,"s"),(8.60,"t"),(15.35,"t")]; A0=AX[0][0]
DR=[(.52,1.76),(4.83,6.16),(9.47,10.80)] if not ART else [(.52,1.76),(4.80,6.10),(12.65,13.95),(16.20,17.50)]
ROOF=2.83; SEC=polysec([(1.18,.30),(1.25,.44),(1.275,.72),(1.275,2.44),(1.255,2.60),(1.18,2.73),(1.03,2.80),(.5,2.825),(0,ROOF)])
NZ=[.30,.50,.78,1.05,1.60,2.20,2.55,2.72,ROOF+.001]; NM=[.13,.04,.0,.03,.09,.20,.34,.50,.92]
def nose(z): return (float(pchip(NZ,NM,np.array([min(max(z,.30),ROOF)]))[0]),.46,3.0,.10)
def tail(z): return (float(np.interp(z,[.30,.60,1.4,2.6,ROOF],[.07,.0,.02,.10,.13])),.20,4.5,.03)
sm=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
FAIR=(11.2,.6) if ART else (7.0,.60) if "tns" in N else (6.15,.60)                                          # where the tall fairing of a trolleybus ends, and over what length
def lift(m,y,z):                                                            # the dome over the windscreen and the raised edge round the engine at the rear; the battery roofs
    w=sm((z-2.42)/.36)
    if LOW: return w*.165
    if TR: return sm((z-2.55)/.25)*(.165+.265*sm((m-.25)/.85))*(1-sm((m-FAIR[0])/FAIR[1]))+w*.10*sm((m-(B-.5))/.2)          # the fairing of a trolleybus ends behind the poles
    if TALL: return sm((z-2.55)/.25)*(.165+.265*sm((m-.25)/.85))
    return w*(.165*sm((3.35-m)/1.65)+.165*sm((m-(B-1.45))/.55)*np.maximum(sm((np.abs(y)-.90)/.16),sm((m-(B-.42))/.16)))
BZ,GT=1.14,2.60                                                             # the lower and the upper edge of the black window band
def split(a,b,w=1.16,g=.07): n=max(1,round((b-a+g)/(w+g))); u=(b-a+g)/n; return [(a+i*u,a+(i+1)*u-g) for i in range(n)]
ST=[j for j in J]; WR=[]; WL=[(.60,1.92)]
for a,b in zip([1.84]+[d[1]+.10 for d in DR[1:]],[d[0]-.10 for d in DR[1:]]+[B-.62]): 
    cuts=[a]+[x for j in J if a<j<b for x in (j-.34,j+.34)]+[b]; [WR.extend(split(p,q)) for p,q in zip(cuts[::2],cuts[1::2]) if q-p>.4]
cuts=[2.06]+[x for j in J for x in (j-.34,j+.34)]+[B-.92]; [WL.extend(split(p,q,1.20)) for p,q in zip(cuts[::2],cuts[1::2])]
from busliv import *
from types import SimpleNamespace
LINE=[.30,.60,1.20,1.80,2.30,2.60,2.76,2.88,3.01]; LM=[.30,.36,.37,.40,.49,.74,1.12,1.48,1.76]
if TALL: LINE=[.30,.60,1.20,1.80,2.30,2.60,2.85,3.10,3.27]; LM=[.30,.36,.37,.40,.50,.72,1.10,1.58,2.10]                         # the strip up the pillar and over the roof, its middle
def paint(o):
    def f(p,m,k):
        z,ay,y=p.z,p.ay,p.y; R,Lf=p.side(-1),p.side(1); fl=p.flank; x=B-m; top=o["roof"]
        p.put(z>-9,top,.35); cant=o["cant"] or top; bands(p,z<BZ+.01,z,o["low"]); p.put((z>=BZ)&(z<2.74)&(ay>1.1),cant)
        blk=(8,9,10); p.put((fl|(m<1.2))&(z>BZ)&(z<(o["top"] or GT)),blk,.42); o["cantline"] and p.put((ay>1.0)&(z>2.60)&(z<2.72),o["cantline"]); o["sill"] and p.put(fl&(z>BZ-.07)&(z<BZ+.05),o["sill"])
        d0=np.hypot(m-A0,z-WD/2); front=(fl|(m<1.2))&(z<=BZ)&(m<A0+.42)&(d0>.78)&(z>.56); front&=o["ahead"]; p.put(front,blk,.42); o["arch"] and p.put(fl&(d0<.78)&(m<A0+.64)&(z>.56),o["arch"]); o["arch_line"] and p.put(fl&(d0>.70)&(d0<.82)&(m<A0+.50)&(z>.50),o["arch_line"]); p.seam(fl&(rings(AX,m,z)<.635),.35)
        o["extra"] and o["extra"](p,m,x,z,R,Lf)
        for s,W in ((R,WR),(Lf,WL)):
            for i,(a,b) in enumerate(W):
                cab=s is Lf and i==0; z0=1.06 if cab else 1.24; p.glass(s&rr(m,z,a,b,z0,2.36,.05),not cab); cab or p.put(s&(m>a)&(m<b)&(np.abs(z-2.02)<.014),(50,53,56))
        for a,b in DR:
            plugdoor(p,R,m,a,b,.34,2.42,o["door"],rim=.085,bot=.14); o["foot"] and p.put(R&(m>a+.02)&(m<b-.02)&(z<.52),o["foot"]); o["rails"] and p.put(R&(np.abs(np.abs(m-(a+b)/2)-.10)<.026)&(z>.58)&(z<2.34),(206,208,210))
            for c,e in ((a,1),(b,-1)): w=(b-a)/2; p.put(R&(np.abs(z-(1.34-.95*(e*(m-c)-.16)))<.030)&(e*(m-c)>.16)&(e*(m-c)<w-.10),o["bar"])
        a,b=WR[0]; dots(p,R,-m,z,-b+.06,-a-.10,2.14,2.36,o["led"],seed=6)
        o["late"] and o["late"](p,m,x,z,R,Lf)
        # the engine tower in the left rear corner and its grilles
        if not EL: louvre(p,Lf&(x>.16)&(x<.66)&(z>1.30)&(z<2.52),z,.09,(14,15,17),(58,62,65)); louvre(p,R&(x>.16)&(x<.48)&(z>1.30)&(z<2.52),z,.09,(14,15,17),(58,62,65))
        # ---- the front
        g=(p.nx>.28)&(m<1.3)&(z<2.72); c=pchip(LINE,LM,np.clip(z,.30,LINE[-1])); cap=(m<c)&(m<2.15); p.put(cap&(z>2.30),o["cap"],.25)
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
_TR=[(7.3,9.5,.88,.14,"flat"),(9.7,11.1,.80,.20,"ac")]; _TA=[(12.0,13.6,.88,.14,"flat"),(13.8,16.2,.84,.24,"ac"),(16.4,17.6,.80,.12,"flat")]
PARTS={"32tr":_TR,"32tr_battery":_TR,"tns_12":_TR,"tns_12_battery":_TR,"33tr":_TA,"tns_18":_TA,"sor_ns_12":AC,"sor_ns_18":[(4.0,6.5,.86,.20,"ac"),(12.3,14.5,.82,.20,"ac")],"sor_nsg_12":[(1.85,5.9,1.04,.50,"gas"),(5.75,7.8,.92,.28,"ac")],"sor_nsg_18":[(2.6,4.6,.86,.20,"ac"),(5.2,10.5,1.04,.48,"gas"),(12.6,14.8,.86,.20,"ac")],
       "ens_12":_T,"sor_ns_12_electric":_L if LOW else _T,"sor_ns_18_electric":[(1.75,4.1,.90,.445,"flat"),(4.2,6.5,.90,.445,"flat"),(6.6,8.3,.82,.49,"ac"),(8.5,10.4,.90,.445,"flat"),(12.0,14.2,.90,.445,"flat"),(14.4,16.0,.82,.49,"ac")]}
def spec():
    G=SimpleNamespace(B=B,J=J,AX=AX,A0=A0,DR=DR,BZ=BZ,GT=GT,ART=ART,EL=EL,GAS=GAS,TALL=TALL,ROOF=ROOF,HW=HW)
    o={**S,**TOWN[LIV](G)}; return dict(cuts=(0,*J,B),sec=SEC,front=nose,rear=tail,lift=lift,paint=paint(o),axles=AX,rim=o["rim"],roof=roof(o,PARTS[N]),mirrors=ears(o["mirror"]),bellow=(1.10,.42,2.74),bellowcol=(140,143,145))
if __name__=="__main__": go(rows(spec()))

"""The paint of every bus and trolleybus, written for no particular body. A town is a function of the body G (what a body script hands over: BZ, GT the lower and upper
edge of the window band, A0 the front axle, AX, DR the doors, B the length, J the joints, ART, EL, TALL, ROOF, HW) and returns what differs from S. m = metres from
the front, x from the rear, z above the road; R and Lf are the sides with and without doors.

Keys: low = [(upper edge, colour)] bands of the lower body from the bottom; roof; cant = the edge over the windows (None = the roof's colour); cantline = a thin line there; sill = a line
under the windows; strip = the frame of the windscreen; cap = the roof over it; arch = the front wheel arch; chin, smile, lamps = nose, its upper line, the lamps' surround; half = one half of
nose and tail (Prague); rtop, rframe, rpanel, rbump = tail: over the window, round it, under it, bumper; foot = the lower edge of the doors; door; pod = what stands on the roof (a colour or a
function of m); led = the displays; rim; mirror; extra(p, m, x, z, R, Lf) = everything that is no band, late = the same over the glass and the doors; mark(p, q, y, z) = a badge on the nose; pole = the trolley poles and sleeve = (how much of them, colour)."""
import numpy as np
from railcar import *
from loco import *
from bus import AMBER,GREEN_LED,WHITE_LED,rings
WT,GY=(214,217,219),(198,202,204)
S=dict(low=[(.56,(186,28,34)),(9,WT)],roof=WT,cant=None,strip=(186,28,34),cap=(20,21,23),arch=WT,smile=(186,190,193),chin=(186,28,34),lamps=(192,196,199),pod=None,door=(30,32,35),
       rtop=(20,21,23),rframe=(20,21,23),rpanel=WT,rbump=(186,28,34),foot=None,led=AMBER,extra=None,late=None,rim=(164,168,171),face2023=False,sill=None,bar=(214,178,30),mirror=(26,27,29),half=None,arch_line=None,ahead=True,top=None,rails=True,mark=None,cantline=None,grille=(14,15,17))
RD=(196,26,34); BK=(20,21,23); SI=(186,190,193)
def belt(G,m,y):
    """the lower edge of the glazing at m metres from the front; some buses have another one on the door side"""
    b=np.interp(m,G.bz[0],G.bz[1]) if getattr(G,"bz",None) else G.BZ
    return np.where(y<0,np.interp(m,*G.bzR),b) if getattr(G,"bzR",None) else b
def pidsign(p,s,u,z,a,z0,col,k=1.):
    """the word pid in its round letters, 0.47 m long, z0 = the line they stand on"""
    u,z=(u-a)/k,(z-z0)/k; ring=lambda c:(np.abs(np.hypot((u-c)/.078,(z-.085)/.085)-1)<.34); p.put(s&(ring(.09)|ring(.38)|((np.abs(u-.018)<.024)&(z>-.075)&(z<.16))|((np.abs(u-.452)<.024)&(z>0)&(z<.25))|((np.abs(u-.235)<.024)&(((z>0)&(z<.165))|((z>.20)&(z<.25))))),col)
def columns(G,spans,col):
    """the red columns of Prague's buses, up the side and across the roof"""
    def old(p,m,x,z,R,Lf):
        for a,b in spans: p.put((m>a)&(m<b)&(z<G.BZ)&p.flank,col); p.put((m>max(a,2.35))&(m<b)&(z>=(2.72 if G.TALL else 2.64)),col)
    def e(p,m,x,z,R,Lf):                                                      # measured buses: the whole panel up to the glass, on from the edge of the roof, a red "pid" behind each and the white line of words over the windows
        for a,b in spans:
            p.put((m>a)&(m<b)&(z<belt(G,m,p.y)+.01)&p.flank,col); p.put((m>a)&(m<b)&(z>=G.EDGE),col)
            for s_,u in ((R,-m),(Lf,m)):
                pidsign(p,s_,u,z,-b-.56 if s_ is R else b+.09,float(np.min(belt(G,np.array([b+.3]),np.array([-1. if s_ is R else 1.]))))-.31,col)
        for a,b in ((spans[0][1]+.1,spans[0][1]+2.6),*(((spans[1][1],spans[1][1]+1.5),) if len(spans)>1 else ())):
            for s_,u in ((R,-m),(Lf,m)): p.word(s_&(m>a)&(m<b),u,-99,99,G.EDGE-.16,G.EDGE-.08,(176,178,180),size=.07)
    return e if getattr(G,"WR",None) else old
def reds(G):
    """where Prague's red columns stand: behind the first door, over the other axles"""
    if hasattr(G,"reds"): return G.reds
    if not hasattr(G,"kind"): return [(1.75,3.75),(7.60,9.47)] if not G.ART else [(1.75,3.75),(6.45,8.00),(14.30,16.20)]                # the SOR NS
    D=sorted(G.DR); a=D[0][1]+.02; out=[(a,min([a+2.0]+[d[0]-.02 for d in D[1:]]))]
    if getattr(G,"narrow",1)<.95 and G.B<8.6: return [(a,min(a+1.5,G.AX[1][0]-.55))]                                                # a minibus: one column behind its door
    for m,_ in G.AX[1:]: lo=max([m-.95]+[d[1]+.02 for d in D if d[1]<m]); hi=min([m+.95]+[d[0]-.02 for d in D if d[0]>m]); out.append((lo,hi))
    return out
def pida(G):                                                                # PID since 2021: grey, the red columns, one half of the nose and of the rear red, black up to the roof
    g_=(200,203,205); sp=reds(G)
    return dict(body=g_,nose=g_,mask=None,corner=g_,low=[(9,g_)],roof=(206,209,210),arch=None if getattr(G,"kind","") in("dek","ros","spr") else RD,**({} if getattr(G,"WR",None) else dict(cant=(26,27,29),top=2.68)),strip=(204,207,209),chin=g_,smile=(176,180,183),extra=columns(G,sp,RD),rpanel=g_,rbump=g_,half=RD,foot=None,rails=not G.EL,
                **(dict(pod_ac=(206,209,210)) if getattr(G,"kind","") in("icn","icn25","man3","novo","mil") else {}),pod=lambda m:RD if any(a<m<b for a,b in sp) else (206,209,210))
def pidb(G):                                                                # the tricolour: blue roof, white band, red below
    BL,W=(28,70,140),(216,218,220); uw=getattr(G,"kind","") in("uw","man2"); U=dict(pillar=BL) if uw else {}      # "4SJ 9579 (1)": the whole bumper of the Urbanway is red, its pillars are blue
    return dict(U,body=W,nose=W,corner=W,cant=BL,low=[(lowz(G),RD),(9,W)],roof=BL,cap=BL,strip=(204,207,209),arch=W,chin=RD if getattr(G,"WR",None) else W,smile=SI,rtop=BL,rframe=BL,rpanel=W,rbump=RD,foot=RD)
def lowz(G): return {"nb":.765,"uw":.765,"ew":.76,"sc":.733,"cit":.77,"cn":.99 if getattr(G,"HF",0) else .937}.get(getattr(G,"kind",""),.86)                # where the lower colour ends: at the dark moulding of the Urbanway, at the top of the lamps of the SOR NB
def dpp(G,c=RD): return dict(body=WT,nose=WT,corner=WT,low=[(lowz(G),c),(9,WT)],strip=c,arch=WT,chin=c,smile=SI,foot=c,rpanel=WT,rbump=c)
def brno(G): return dict(low=[(.84,RD),(9,WT)],strip=RD,arch=None,chin=RD,smile=WT,rpanel=(22,23,25),rbump=RD,led=GREEN_LED,foot=RD)
def hradec(G):                                                              # a yellow line over the red, which follows the wheel arch
    R_,Y=(206,34,26),(236,180,14)
    if getattr(G,"kind","")=="cit": return dict(body=WT,nose=WT,corner=WT,low=[(.77,R_),(9,Y)],strip=WT,chin=R_,rframe=WT,rtop=WT,rpanel=Y,rbump=R_,tailtop=WT,cap=WT,arch=None,led=AMBER,foot=None,rails=False,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<1.28)&(z>.30)&(m<2.74-.95*(1.26-z)),R_))      # "Hradec Králové, městský autobus Citelis", "… DPMHK (01)": a red wedge before the front wheel, white over the slanting edge at the tail
    if hasattr(G,"kind"): return dict(body=WT,nose=WT,corner=WT,low=[(.84 if G.kind=="nb" else .74,R_),(9,Y)],strip=WT,chin=R_,rframe=WT,rtop=WT,rpanel=Y,rbump=R_,arch=None,led=AMBER,foot=None,rails=False)           # a broad yellow band on the other bodies, a narrow one over more red on the SOR NB ("Hradec Králové, Škoda 31Tr SOR (01)", (03))
    return dict(low=[(1.07,R_),(9,Y)],strip=R_,arch=R_,arch_line=Y,chin=Y,smile=SI,foot=R_,rpanel=Y,rbump=R_,rtop=BK,led=AMBER)
def trinec(G): L=(140,198,30); return dict(low=[(.70,L),(9,WT)],strip=L,chin=WT,smile=L,rtop=L,rframe=L,rpanel=WT,rbump=L,pod=L,led=WHITE_LED,rails=False)
def opava(G): return dict(low=[(.84,RD),(9,WT)],cantline=RD,strip=RD,arch=WT,chin=RD,smile=WT,led=GREEN_LED,rpanel=WT,rbump=RD,rframe=WT,rtop=WT,rails=False)
def ribbon(p,m,x,z,R,Lf):                                                  # Opava's electric cars: a red ribbon in waves with a loop, and one more over the roof
    c=(200,30,38); w=.15
    for s,f in ((R,1),(Lf,1)):
        v=s&(z>.34); M=[1.95,2.7,3.4,4.0,4.6]; Z=[.62,1.22,.96,.66,1.30]; p.put(v&band(m,z,M,Z,w)&(z<2.5),c); p.put(v&(np.abs(np.hypot((m-4.55)*.95,z-1.72)-.42)<w*.6),c)
        p.put(v&band(m,z,[4.9,5.7,6.6,7.5,8.6,9.6,10.7,11.6],[1.42,.92,.70,.98,1.22,.94,.66,1.30],w),c)
    p.put((z>2.66)&(p.ay>.5)&(np.abs(z-2.92-.16*np.sin((m-2.2)*1.35))<.075)&(m>1.5)&(m<8.5),c)
def opava_e(G): return dict(low=[(9,WT)],strip=WT,chin=WT,smile=WT,extra=ribbon,led=GREEN_LED,rframe=WT,rtop=WT,rbump=(196,199,201),rails=False)
def olomouc(G):                                                             # white between red lines, a navy skirt
    N_=(34,40,112); return dict(low=[(.62,N_),(.76,RD),(9,WT)],sill=RD,strip=RD,arch=WT,arch_line=RD,chin=N_,smile=SI,led=GREEN_LED,cantline=RD,rpanel=WT,rbump=N_,rails=False)
def plzen(G):                                                               # a red edge over the windows, white with a red line, dark red at the bottom
    D=(150,24,40); return dict(low=[(.66,D),(1.05,WT),(9,RD)],cantline=RD,strip=RD,arch=RD,chin=RD,smile=SI,foot=D,rpanel=WT,rbump=RD)
def usti(G):                                                                # white even under the driver's window, the red climbing to the windows at the rear
    r_=(206,38,32); a=(7.0,7.65) if not G.ART else (14.0,14.65)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(z<G.BZ)&(z<.68+.5*np.clip((m-a[0])/(a[1]-a[0]),0,1)),r_)
    return dict(low=[(.68,r_),(9,WT)],top=2.44,cant=WT,strip=r_,arch=None,ahead=False,chin=WT,smile=WT,lamps=(34,36,39),extra=e,rpanel=r_,rbump=r_)
def liberec(G):
    G,O_=(20,104,82),(222,156,30); return dict(low=[(.58,G),(.92,O_),(9,WT)],strip=O_,arch=WT,chin=G,smile=O_,rtop=G,rframe=G,rpanel=WT,rbump=O_,led=WHITE_LED,rails=False)
def kladno(G):                                                              # red under the windows, sweeping up at the tail, white skirt; red lamps in a white nose
    r_=(212,36,30)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(x<.46)&(z>.56)&(x>.04),WT); p.put(p.flank&(np.abs(x-.62+.30*np.clip((z-.7)/1.9,0,1))<.10)&(z>.56)&(z<2.55),r_)
    return dict(low=[(.56,WT),(9,r_)],strip=WT,arch=r_,chin=WT,smile=WT,lamps=r_,extra=e,rbump=BK)
def trebic(G):
    r_=(204,34,36)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(m<G.A0)&(z<.60),r_)
    return dict(extra=e,low=[(.84,WT),(9,r_)],strip=r_,arch=r_,chin=WT,smile=r_,led=WHITE_LED,rpanel=r_,rbump=BK,rails=False)
def most(G): Y=(238,196,20); return dict(low=[(.38,(44,46,48)),(9,Y)],strip=Y,arch=Y,chin=RD,smile=SI,led=GREEN_LED,rframe=Y,rtop=Y,rpanel=WT,rbump=RD,foot=Y)
def zlin(G): Y,N_=(232,150,24),(24,72,164); return dict(low=[(.80,N_),(9,Y)],roof=(236,160,34),strip=N_,arch=Y,chin=N_,smile=SI,led=GREEN_LED,rpanel=Y,rbump=N_,foot=N_)
def jihlava(G): C,r_,g_=(224,213,188),(200,42,34),(58,64,70); return dict(low=[(.50,g_),(.86,r_),(9,C)],roof=(228,218,196),cantline=r_,strip=r_,arch=C,chin=r_,smile=C,rpanel=C,rbump=r_)
def vary(G):
    N_,GR,TQ=(18,118,206),(70,178,96),(20,190,204)
    def e(p,m,x,z,R,Lf):                                                   # patches of triangles behind the front wheel and before the tail
        for a,n in ((3.75,4),(9.7,3)):                                       # larger than they are, or they would melt into the blue
            for i in range(n): u=(m-a-i*.56)/.56; p.put(p.flank&(z<1.02)&(z>.36)&(np.abs(u)<(1.02-z)/1.3+.05)&(z<1.02-.05*(i%3)),(GR,TQ)[i%2])
    return dict(low=[(.80,N_),(9,WT)],strip=WT,arch=WT,chin=N_,smile=WT,lamps=(206,209,211),extra=e,rpanel=WT,rbump=N_)
def chomutov(G):                                                            # a light blue band under a grey line, a blue nose with the city's green dachshund
    b_=(34,132,214)
    def e(p,m,x,z,R,Lf): p.word(R,-m,-9.3,-8.95,.95,1.12,(70,170,70),size=.2,much=.1)
    def dog(p,q,y,z): p.put(q&((np.abs(z-.70-.04*np.sin(y*9))<.055)&(y>.16)&(y<.60)|(np.hypot(y-.20,z-.76)<.085)|(np.abs(y-.52)<.035)&(np.abs(z-.63)<.07)|(np.abs(y-.27)<.035)&(np.abs(z-.63)<.07)),(66,176,62))
    return dict(low=[(.78,b_),(.92,(168,174,178)),(9,WT)],strip=b_,arch=None,chin=WT,smile=b_,mark=dog,rpanel=WT,rbump=b_)
def karvina(G):                                                             # black from the roof down to the wheels, the city's name in white on it
    W=(222,225,227)
    def e(p,m,x,z,R,Lf): p.put(p.flank&(z<=G.BZ+.02)&(z>.66),(8,9,10),.42); [letters(p,s,u,z,a,.70,.50,"KARVINA",W,w) for s,u,a,w in ((R,-m,-7.90,.40),(Lf,m,3.9,.86))]
    return dict(low=[(9,W)],roof=W,cantline=W,strip=W,arch=None,chin=W,smile=W,lamps=(34,36,39),extra=e,led=WHITE_LED,rframe=W,rtop=W,rpanel=W,rbump=W)
def chevrons(p,m,x,z,R,Lf):                                                # Krnov: pairs of a yellow and a blue chevron
    Y,b_=(232,172,20),(40,84,160)
    for s in (R,Lf):
        for a,c,h in ((4.1,.80,.24),(5.4,.70,.18),(7.1,.82,.24),(9.1,.74,.20),(10.9,.80,.24),(3.3,1.75,.34),(7.0,1.85,.30)):
            for q,col in ((0,Y),(.38,b_)): d=np.abs(z-c); p.put(s&(d<h)&(np.abs(m-a-q-d*.8)<.15),col)
def krnov(G): return dict(low=[(9,WT)],strip=WT,chin=(26,27,29),smile=SI,sill=BK,extra=chevrons,rpanel=WT,rbump=WT,rframe=WT,rtop=WT)
def skyline(G): # Frýdek-Místek: the drawn town along the lower side, black and sky blue on white
    def e(p,m,x,z,R,Lf):
        q=p.flank&(z<G.BZ)&(m>1.8); n=noise(np.floor(m/.16)*.16,np.floor(z/.11)*.11,.19,41); k=noise(m,z,1.0,44); p.put(q&(n>.56)&(z<.55+.62*k+.1),(40,44,50)); p.put(q&(noise(np.floor(m/.22)*.22,np.floor(z/.09)*.09,.25,52)>.70),(66,150,186))
    return e
def frydek_e(G): return dict(low=[(9,WT)],strip=WT,chin=WT,smile=WT,extra=skyline(G),led=WHITE_LED,rframe=WT,rtop=WT,rpanel=WT,rbump=WT,rails=False)
def frydek_g(G):
    G,sk,gr=(196,200,203),(122,178,206),(62,150,84); return dict(low=[(.98,sk),(1.05,(60,64,68)),(9,G)],roof=G,strip=G,arch=sk,chin=G,smile=SI,led=WHITE_LED,rframe=(206,210,212),rtop=(200,204,206),rpanel=(212,215,217),rbump=gr,rails=False)
def green(G):                                                               # the first electric cars of Frýdek-Místek and Havířov, green metallic
    D,L=(22,104,52),(34,150,70); return dict(low=[(.98,L),(1.06,(14,66,36)),(9,L)],roof=(28,116,60),strip=D,arch=L,chin=D,smile=SI,rpanel=L,rbump=(14,70,36),foot=L,rails=False)
def havirov(G):
    b_,d_=(52,140,206),(18,108,182)
    def e(p,m,x,z,R,Lf):                                                   # the three arches of the city and its motto
        for s,u,a in ((R,-m,-7.6),(Lf,m,3.7)):
            [p.put(s&(np.abs(np.hypot(u-a-i*.42,z-.66)-.24)<.055)&(z>.66),(214,217,219)) for i in range(3)]; p.word(s,u,a+1.5,a+3.3,.70,.90,(232,196,44),size=.07)
    return dict(low=[(9,d_)],roof=b_,strip=b_,cap=BK,arch=d_,chin=d_,smile=d_,lamps=(34,36,39),extra=e,led=WHITE_LED,rframe=b_,rtop=b_,rpanel=d_,rbump=d_,rails=False)
def breclav(G): A,b_=(232,150,24),(28,56,160); return dict(low=[(.80,b_),(9,A)],roof=(236,160,34),strip=A,arch=A,chin=A,smile=A,lamps=(226,150,30),led=GREEN_LED,rpanel=A,rbump=b_)      # BORS, by the register and the operator's other buses
def pardubice(G):                                                          # a red line over the windows, a big red panel between the axles on white
    r_=(206,34,36); a,b=G.A0+.62,(G.AX[-1][0] if not G.ART else G.B-2.0)-.10
    def e(p,m,x,z,R,Lf): p.put(p.flank&(z<G.BZ)&(z>.50)&(m>a)&(m<b),r_)
    return dict(low=[(9,WT)],cantline=r_,strip=WT,arch=WT,chin=r_,smile=WT,extra=e,rpanel=(22,23,25),rbump=r_,rails=False)
def teplice(G):                                                            # yellow over blue, the yellow roof edge
    Y,b_=(232,196,30),(34,52,132); return dict(low=[(.74,b_),(9,Y)],roof=Y,cantline=Y,strip=b_,arch=Y,chin=b_,smile=Y,rpanel=Y,rbump=b_,foot=b_,rails=False)
def budejovice(G):
    r_=(184,24,34); return dict(low=[(9,r_)],roof=(190,30,40),strip=r_,arch=r_,chin=r_,smile=SI,lamps=(30,32,35),led=WHITE_LED,rframe=r_,rtop=r_,rpanel=r_,rbump=r_,rails=False)
def hradec26(G):                                                           # the design of 2026: red in front, an upright yellow stripe, white behind; a crowned G on the windows
    R_,Y=(200,28,30),(240,190,24); a=G.AX[1][0]-1.25
    def e(p,m,x,z,R,Lf):
        v=p.flank|(z>2.6); p.put(v&(m>a)&((z<G.BZ)|(z>2.62)),WT); p.put(v&(m>a)&(m<a+.55)&((z<G.BZ)|(z>2.62)),Y)
        for s,u in ((R,-m),(Lf,m)): c=(a+.25)*(1 if s is Lf else -1); d=np.hypot(u-c,z-1.78); p.put(s&(d<.34)&(d>.21)&~((u-c>.06)&(z>1.78)&(z<1.95)),(226,229,231)); p.put(s&(np.abs(u-c)<.24)&(np.abs(z-2.27)<.07),Y)
    return dict(low=[(9,R_)],roof=(190,36,36),strip=R_,arch=R_,chin=R_,smile=SI,late=e,rpanel=WT,rbump=R_,rails=False,pod=lambda m:WT if m>a+.5 else (190,36,36))
def white(G): return dict(low=[(9,WT)],body=WT,nose=WT,corner=WT,strip=WT,arch=None,ahead=False,chin=WT,smile=WT,lamps=(34,36,39),rpanel=WT,rbump=WT,rframe=(20,21,23),rails=False)
def purple(G):                                                             # DPP's anniversary of the trolleybuses: purple all over, white lettering on the side
    V=(104,84,172)
    def e(p,m,x,z,R,Lf): [p.word(s,u,a,a+4.2,.62,.98,(220,222,226),size=.13,much=-.1) for s,u,a in ((R,-m,-9.0),(Lf,m,4.2))]
    return dict(low=[(9,V)],roof=(112,94,178),body=V,nose=V,corner=V,strip=V,arch=V,chin=V,smile=SI,rpanel=V,rbump=V,rframe=V,rtop=V,extra=e,rails=False)
def duk_(G): g,r=(70,156,46),(92,172,66); return dict(body=g,nose=g,corner=g,low=[(9,g)],roof=r,cant=r,strip=g,cap=r,chin=g,arch=None,foot=None,rpanel=g,rbump=g,rframe=g,rtop=r,rails=False,smile=(170,174,177))
TOWN={"dukzelena":duk_,"borszlutomodra":breclav,"trinecbilozelena":trinec,"dpmhkcervenozlutobila":hradec,"pidsedocervena":pida,"pidcervenomodrobila":pidb,"dppcervenobila":dpp,"dpmbbilocervena":brno,"mdpobilocervena":opava,"mdpobilagrafika":opava_e,"dpmobilomodrocervena":olomouc,
      "pmdpcervenocernobila":plzen,"dpmulbilocervena":usti,"dpmljzelenobila":liberec,"kladnobilocervena":kladno,"trebicbilocervena":trebic,"mostzlutocervena":most,"dszozlutomodra":zlin,"jihlavakremovocervena":jihlava,"dpkvbilomodra":vary,
      "dpchjbilomodra":chomutov,"karvinabilocerna":karvina,"krnovbila":krnov,"frydekmistekpolep":lambda G:(frydek_e if G.EL else frydek_g)(G),"zelenametaliza":green,"dpmpbilocervena":pardubice,"bila":white,"mestskacervenobila":dpp,"bilofialova":lambda G:dpp(G,(104,84,172)),"fialova":purple,"mdtzlutomodra":teplice,"dpmcbcervena":budejovice,"dpmhkcervenozlutobilasvisla":hradec26,"havirovmodra":havirov}

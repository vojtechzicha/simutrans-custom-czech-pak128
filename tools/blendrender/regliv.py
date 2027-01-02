"""The paints of the regional buses (Crossway, SOR CN / BN / C / ICN, Setra, ...), one function of the body G a livery -> what differs from busliv.S. Described after the photographs named in the history of
tools/busrender (iredo_models.py, idsjmk.py, zlk.py, plk.py, kvkraj.py, jhkraj.py, odis.py, regions.py). Heights are metres above the road, G.BZ is the lower edge of the windows, k(G) the height of the panel under them.
A mark by which one tells a bus is drawn larger than it is, so that it can be seen at normal zoom."""
from busliv import *
from buslogo import both, letters, W_
def t(c):
    c=((c>>16)&255,(c>>8)&255,c&255) if isinstance(c,int) else c; r=np.array(c,float); g=r.mean(); r=g+(r-g)*.90; q=np.clip(r*.86+4,0,255); return tuple(int(v) for v in (q if g<200 else q*.99))
WH=(244,244,242); K=(20,21,23)
level=lambda G,m:np.interp(m,G.bz[0],G.bz[1]) if getattr(G,"bz",None) else G.BZ       # the lower edge of the windows at m metres from the front
sm=lambda q:(lambda v:v*v*(3-2*v))(np.clip(q,0,1))
def P(body=WH,roof=None,low=(),chin=None,nose=None,rear=None,rbump=None,extra=None,**k):
    """body, roof, low = bands from below [(upper edge, colour)], chin = the front bumper, rear = the panel under the rear window"""
    b=t(body); l=[(z,t(c)) for z,c in low]; d=dict(body=b,roof=t(roof or body),low=l+[(9,b)],nose=t(nose or body),strip=b,corner=None,arch=None,foot=None,rails=False,chin=t(chin) if chin else l[0][1] if l else b,rpanel=t(rear or body),rbump=t(rbump) if rbump else l[0][1] if l else t(rear or body),rframe=t(rear or body),extra=extra)
    d["rtop"]=d["roof"]; d["cant"]=d["roof"]; d["cap"]=d["roof"]; d["pod"]=d["roof"]
    for a in("sill","cant","cantline","cap","pod","pod_ac","rtop","rframe","fstripe"):
        if a in k: k[a]=t(k[a]) if k[a] is not None and not callable(k[a]) else k[a]
    d.update(k); return d
_loco_letters=letters; FITW=[None]
def letters(p,q,u,z,u0,z0,h,text,col,wide=.62,slant=0,gap=1):
    """loco.letters, but a word never gets wider than the place its mark has between axle and door: first the letters get narrower, then lower"""
    W=FITW[0]
    if W:
        k=5*W/((5+gap)*len(text)*h)
        if k<wide: wide=max(k,.50); h2=min(h,5*W/((5+gap)*len(text)*wide)); z0+=(h-h2)/2; h=h2
    return _loco_letters(p,q,u,z,u0,z0,h,text,col,wide,slant,gap)
def mark(f):
    """a decoration f(p, mask, u = metres along the side as one reads it, z, a = its left end) put at from .. to metres from the front on both sides; it ends before the rear wheel, on the door side before the next door"""
    def g(G,a,b):
        D=[d for d,_ in G.DR if d>a]; r=min([x for x,*_ in G.AX if x>a+1] or [G.B])-.62; b=min(b,r) if a<r-1 else b; lim=(min(D)-.12) if D else G.B-.4; e=[q for o,q in G.DR if o<=a<q]; ar=e[0]+.10 if e else a; br=min(ar+b-a,lim,r) if e else min(b,lim)      # a door where the mark would begin: it moves behind it
        def h(p,m,x,z,R,Lf): G.w=FITW[0]=b-a; f(p,Lf,m,z,a,G); G.w=FITW[0]=br-ar; f(p,R,-m,z,-br,G); FITW[0]=None
        return h
    return g
mid=lambda G:G.A0+.75                                                         # just behind the front wheel
def and_(*F): return lambda *q:[f(*q) for f in F if f]
# ---- white buses and their small marks
def bila(G): return P()
def bilapk(G): return P(extra=mark(lambda p,s,u,z,a,G:p.put(s&rr(u,z,a,a+.45,.62,.84,.05),(0,104,176)))(G,G.DR[0][1]+.25,G.DR[0][1]+.7))
def bilosediva(G): return P(low=[(.68,(120,123,126))])
def arrivabila(G): return P(extra=mark(lambda p,s,u,z,a,G:p.word(s,u,a,a+1.5,.72,.98,(60,170,210),size=.09))(G,mid(G),mid(G)+1.5))
FIG=[(.68,.98),(.67,1.05),(1.09,1.09),(1.51,1.13),(1.87,1.21),(1.87,1.15),(1.58,.95),(1.53,.67),(1.35,.26),(1.14,.27),(1.20,.63),(1.06,.65),(.87,.31),(.68,.31),(.94,.78),(1.02,.94)]
def inside(u,z,P):
    """the points within a polygon"""
    o=np.zeros(u.shape,bool)
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]): c=((y0>z)!=(y1>z)); o^=c&(u<(x1-x0)*(z-y0)/((y1-y0) or 1e-9)+x0)
    return o
def transdev(G):                                                              # "TransdevSorMoravskyBeroun2" (84-1012), 82-1001: the red man with his arc between the wheels, the small word behind the front door
    c=(204,40,52); a0=max(G.A0+.78,1.5); a0=next((d[1]+.12 for d in G.DR if 0<d[0]-a0<.9),a0); D=[d[0] for d in G.DR if d[0]>a0+.3]; r=min([G.AX[1][0]-.75]+D); w=1.87; k=min(1.,max(.55,(r-a0-.1)/w),max(.55,(G.BZ-.28)/1.15))
    def f(p,s,u,z,a,G):
        v=(z-.26)/k+.26; x=(u-a)/k; an=np.degrees(np.arctan2(v-.76,x-.69))%360; s=s&(z<level(G,np.abs(u))); p.put(s&(np.abs(np.hypot(x-.69,v-.76)-.625)<.072)&(an>68)&(an<236),c); p.put(s&(np.hypot(x-1.37,v-1.33)<.10),c); p.put(s&inside(x,v,FIG),c)
    def g(p,s,u,z,a,G): p.word(s,u,a,a+.85,1.13,1.28,c,size=.09)
    return P(extra=and_(mark(f)(G,a0,a0+w*k),mark(g)(G,1.62,2.47) if G.A0>2.2 else (lambda *q:None)))
def cds(G):                                                                   # all over yellow, CDS in red, NÁCHOD in black
    def f(p,s,u,z,a,G): (letters(p,s,u,z,a,.98,.38,"CDS",(204,30,30),.96),letters(p,s,u,z,a+1.52,1.00,.32,"NACHOD",(30,60,160),.66)) if G.kind=="ros" else (letters(p,s,u,z,a,.91,.26,"CDS",(204,30,30),1.02),letters(p,s,u,z,a+1.10,.91,.24,"NACHOD",(30,60,160),.72)) if G.kind=="spr" else (letters(p,s,u,z,a,.72,.42,"CDS",(204,30,30),.70,0),letters(p,s,u,z,a+1.24,.72,.34,"NACHOD",(44,58,130),.66,0)) if G.w>2.5 else letters(p,s,u,z,a,.66,.46,"CDS",(204,30,30),.84)      # "Hronov, Čapkova, autobus CDS"
    return P((252,200,8),extra=(lambda p,m,x,z,R,Lf:(f(p,Lf,m,z,2.95,G),f(p,R,-m,z,-6.02,G))) if G.kind=="ros" else (lambda p,m,x,z,R,Lf:(f(p,Lf,m,z,2.60,G),f(p,R,-m,z,-5.40,G))) if G.kind=="spr" else mark(f)(G,mid(G),mid(G)+2.9))      # the Rošero: 4H4 3234 at Náchod
def ptransport(G):                                                            # golden yellow, red skirt, a red sweep over the front half, pinstripes, red unit
    R_=(206,30,28)
    def f(p,m,x,z,R,Lf): e=.50+.55*sm((m-.3)/(G.A0+1.6)); q=p.flank&(z<G.BZ-.1); p.put(q&(np.abs(z-e)<.10)&(m<G.A0+2.6),t(R_)); e2=.48+.45*sm((m-G.A0-2.2)/3.0); p.put(q&(np.abs(z-e2)<.07)&(m>G.A0+2.0)&(m<G.A0+5.4),t(R_)); p.put(p.flank&(np.abs(z-G.BZ+.16)<.035),t(R_))
    return dict(P((248,178,28),low=[(.52,R_)],pod=R_,chin=R_,extra=f),mirror=t((248,200,28)),swap=[(lambda p,m,x:(p.nx>.3)&(m<1.3)&(p.z<.76+.42*np.clip(p.ay/1.2,0,1)**2),t((248,178,28)),t(R_))])      # the red bumper climbs to the corners, yellow mirrors: "Vysočany, Poděbradská, U Elektry, autobus P-transport"
def buslinezelena(G): return P((66,170,66),extra=mark(lambda p,s,u,z,a,G:p.put(s&(np.abs(z-.58-.42*sm((u-a)/2.8))<.05+.05*np.clip((u-a)/2.8,0,1))&(u>a)&(u<a+2.8),W_))(G,G.B-3.4,G.B-.6))
def buslinezlutozelena(G): return P((198,212,42),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<level(G,m))&(np.abs(z-.60-(level(G,m)-.84)*sm((m-.5*G.B)/(.42*G.B)))<.075)&(m>.5*G.B)&(x>.3),t((84,134,40))))      # BusLine, once OverLine: a dark green stroke on lime, climbing over the rear half
def arrivatyrkys(G):                                                          # turquoise, cream mask round the front corner, a thin yellow line at bumper height
    return P((66,172,178),nose=(240,232,206),extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(m<1.15)&(z<G.BZ),t((240,232,206))),p.put(p.flank&(np.abs(z-.58)<.045)&(m>1.15),t((244,200,40)))))
def zdar(G):
    B_,R_=(36,84,170),(206,30,34)                                              # "Autobus na Palackého třídě": a red band under the windows, three blue strokes leaning to the tail, a red and blue flash on the nose
    def f(p,m,x,z,R,Lf):
        b=level(G,m); q=p.flank&(z<b-.02); p.put(q&(z>b-.25)&(m>1.5)&(x>.25),t(R_)); d=x-.10-1.25*np.clip((z-.35)/(G.BZ-.35),0,1); p.put(q&(z<b-.25)&(d<.55)&((d<.16)|((d>.24)&(d<.38))|(d>.46)),t(B_))
    n=lambda a,b:lambda p,m,x:(m<1.2)&(p.nx>.3)&(np.abs(p.z-(.88 if G.kind=="cn" else 1.04))<.10)&(p.y>a)&(p.y<b)
    return dict(P(rear=B_,rbump=WH,extra=f),swap=[(n(-.10,.62),t(WH),t(R_)),(n(.70,.98),t(WH),t(B_))])
def dvurkralove(G):                                                           # green waist band and skirt, between them the town's photographs as fields of colour: lions, the arcaded square, glass baubles
    g=(66,166,56)
    def f(p,m,x,z,R,Lf):
        v=level(G,m); u=m/G.B; q=p.flank&(z>.62)&(z<v-.20); d=(np.floor(m/.26)+np.floor(z/.22))%2==0; h=(z-.62)/np.maximum(v-.82,.2)
        for a,b,c,e in ((.30,.50,(192,138,72),(112,76,42)),(.75,.985,(200,154,72),(122,78,48))): w=q&(u>a)&(u<b); p.put(w,t(c),.2); p.put(w&d,t(e),.2)
        w=q&(u>.50)&(u<.75); p.put(w,t((224,204,162)),.2); p.put(w&d,t((206,176,126)),.2); p.put(w&(h>.66),t((134,174,216)),.2); p.put(w&(h>.38)&(h<=.66),t((176,82,54)),.2); p.put(p.flank&(z>v-.20)&(z<v-.01),t(g))
    return P(low=[(.62,g)],chin=g,rbump=g,extra=f)
# ---- Jihomoravský kraj
def idsjmk(G): return P(roof=(225,27,34),low=[(.50+.28*(G.BZ>1.05),(154,152,148))],led=GREEN_LED,cap=(225,27,34),pod=(232,234,234))
def bds(G):                                                                   # Břežanská dopravní společnost, 1BE 9994 (by the earlier drawing's notes): yellow, a blue ribbon with a white line that climbs over the rear axle and runs on to the tail, down across it, and once across the nose
    N,Y=(44,58,156),(248,192,34); a=G.AX[-1][0]
    def f(p,m,x,z,R,Lf):
        k=sm((m-a+2.9)/2.5); b=level(G,m); c=.52+(b-.72)*k; w=.05+.11*k; q=p.flank&(z<b-.02)&(m>a-2.9)&(x>.12); p.put(q&(np.abs(z-c)<w),t(N)); p.put(q&(np.abs(z-c+.02)<.028)&(k>.3),W_)
    return dict(P(Y,extra=f,rbump=N),swap=[(lambda p,m,x:(m<1.2)&(p.nx>.3)&(np.abs(p.z-1.0-.13*np.tanh(-p.y/.3))<.10),t(Y),t(N)),(lambda p,m,x:(x<.6)&(p.nx<-.3)&(p.z<1.95)&(p.z>.55)&(np.abs(-p.y+.65-1.68*(1.95-p.z))<.34),t(Y),t(N))])
def dopaz(G):                                                                 # a belt of red and blue squares
    def f(p,m,x,z,R,Lf): q=p.flank&(z>.66)&(z<.98)&(m>.9)&(m<G.B-.5); i=np.floor(m/.26).astype(int); r=(z>.82).astype(int); p.put(q&((i+r)%2==0)&(np.floor(m/1.5)%2==0),t((206,40,44))); p.put(q&((i+r)%2==0)&(np.floor(m/1.5)%2==1),t((44,84,180)))
    return P(extra=f)
def kyjov(G): B_=(44,92,188); return P(sill=B_,extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(z<G.BZ)&(z>.62)&(x<2.6-1.9*(z-.62)/(G.BZ-.62)),t(B_)),p.put(p.flank&(z<G.BZ)&(m<1.6-1.0*(z-.4))&(z<.9),t((30,50,120)))))
def psota(G): Y_=(246,196,20); return P(low=[(.84,Y_)],chin=Y_,rbump=Y_,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z>level(G,m)-.16)&(z<level(G,m)-.01),t(Y_)))
def zelena(G): return P((60,176,60),pod=(232,233,232))
def tisnov(G):                                                                # ČSAD Tišnov: on the low-entry buses light blue over navy right under the windows, over the doors too (7B2 3125, 5B3 4318); on the high-floor ones navy under the moulding, light blue above it (5B3 4314, 4B5 3307)
    N,L_=(38,58,160),(62,160,222); k=getattr(G,"kind","")
    if getattr(G,"HF",0):
        z0={"cn":.99,"irb":1.09}.get(k,1.165); w=G.B-1.45
        def f(p,m,x,z,R,Lf): r=np.minimum.reduce([np.hypot(m-a,z-.48) for a in (G.AX[0][0],G.AX[1][0])]); p.put(p.flank&(z<z0-.02)&((z>z0-.02-.125*np.clip((m-.6)/1.5,.05,1)) if k=="cn" else (z>z0-.12)&(m>2.95-1.1*(z-z0)))&(m<w)&(r>.60)|p.flank&(k=="cn")&(r>.60)&(r<.70)&(z>.80)&(z<z0-.02),t(N)); p.put(p.flank&(z>z0+.02)&(z<z0+.13)&(m>(2.5 if k=="cn" else 4.25)+1.6*(z-z0))&(m<G.B-.55),t(L_))
        return P(extra=f)
    def l(p,m,x,z,R,Lf): b=level(G,m); q=p.flank&(m>2.05+.35*(b-z)*-1)&(x>.20); p.put(q&(z>b-.14)&(z<b-.005),t(L_)); p.put(q&(z>b-.30)&(z<b-.165),t(N))
    return P(late=l)
def adosa(G):
    """"SOR C12, Adosa a.s. (42103500344)": orange over dark brown at the height of the front windows' sill, straight on under the raised ones, and behind the rear wheel three strokes up to the glass"""
    O,D=t((224,142,48)),t((110,70,42)); z0=min(level(G,np.array([G.A0+.9]))[0],level(G,np.array([G.B-1.2]))[0])-.02
    def f(p,m,x,z,R,Lf):
        q=p.flank&(z<level(G,m)-.02); [p.put(q&(m>G.A0-.9)&(x>.95)&(z>z0-a)&(z<=z0-b),c) for a,b,c in ((.20,.0,O),(.42,.20,D))]; h=x-.95-.30*(z-z0+.42)
        [p.put(q&(z>z0-.42)&(h>a)&(h<b),c) for a,b,c in ((.0,.20,D),(.26,.44,O),(.50,.64,D))]
    return P(extra=f)
RIB=(54,152,206)
def ribbon_(G):
    """the VYDOS ribbon, off "Irisbus Crossway VYDOS BUS" (8B5 7042): from the nose up to the driver's window, again from behind the front wheel up to the rear, where it folds over; heights squeezed to the belt of the body"""
    k=(G.BZ-.30)/1.387; B=G.B; a=G.A0
    def f(p,m,x,z,R,Lf):
        v=.30+(z-.30)/k; q=p.flank&(z<level(G,m)-.01); w=.060+.030*np.clip(m/B,0,1); p.put(q&(m<a-.45)&(np.abs(v-np.interp(m,[.2,1.0,a-.4],[1.02,1.12,1.34]))<.055),t(RIB))
        p.put(q&(m>a+.85)&(m<B-1.9)&(np.abs(v-np.interp(m,[a+.85,a+3.2,B-3.2,B-1.9],[.62,.90,1.12,1.20]))<w),t(RIB)); p.put(q&inside(m,v,[(B-2.0,1.10),(B-2.0,1.28),(B-1.45,1.56),(B-1.15,1.56),(B-1.35,1.18)]),t(RIB)); p.put(q&inside(m,v,[(B-1.38,1.16),(B-1.18,1.56),(B-.45,1.60),(B-.45,1.48),(B-1.0,1.46)]),t((30,112,170)))
    return f
def front_(G):
    def e(p,m,x,z,G): q=(m<.6)&(p.nx>.25)&(p.ay>.72); p.put(q&(np.abs(z-(.98 if getattr(G,"HF",0) else .90))<.045),t(RIB))
    return e
def vydos(G):
    N_=(52,44,120); h=min(.30,.30*(G.BZ-.30)/1.0)
    def w(p,s,u,z,a,G): W_w=G.w; c=min(h,W_w/5.2); e=_loco_letters(p,s,u,z,a,G.BZ-.10-c,c,"VYDOS",t(N_),.60); _loco_letters(p,s,u,z,e,G.BZ-.10-c,c,"BUS",t(RIB),.60)
    return P(extra=and_(ribbon_(G),mark(w)(G,G.A0+1.0,G.A0+3.4)),ends=front_(G))
def cdbus(G):                                                                 # the former VYDOS buses: the same ribbon under the name of ČD Bus
    def w(p,s,u,z,a,G): c=min(.40,.42*(G.BZ-.30),G.w/2.9); e=_loco_letters(p,s,u,z,a,G.BZ-.10-c,c,"CD",t((22,58,128)),.66); _loco_letters(p,s,u,z,e,G.BZ-.10-c,c,"BUS",t((34,44,84)),.62)      # "ČD Bus": both words dark, white mirrors
    return dict(vydos(G),mirror=t(WH),extra=and_(ribbon_(G),mark(w)(G,G.A0+1.0,G.A0+3.0)))
# ---- Zlínský and Olomoucký kraj
def idsjmkman(G): R_=(225,27,34); return P(roof=(224,226,226),low=[(.50+.28*(G.BZ>1.05),(154,152,148))],cant=R_,cantline=R_,led=GREEN_LED,cap=(224,226,226),pod=(224,226,226),**(dict(ends=lambda p,m,x,z,G:p.put((m<.3)&(p.nx>.3)&(p.ay<.60)&(z>.505)&(z<.735),BLK_)) if G.kind=="man2" and G.BZ>1.3 else {}))      # the dark panel of 6J9 5212     # the MANs: light roof, red only along its edge
def idzk(G):                                                                  # violet roof, combs of navy strokes at both ends of the lower body
    V=(176,132,222)
    def f(p,m,x,z,R,Lf): [p.put(p.flank&(z<G.BZ-.05)&(z>.42+.5*(d/2.4))&(d>.25)&(d<2.4)&(np.mod(d,.26)<.11),t((40,48,110))) for d in (x,np.abs(m-G.A0-2.1)+.25)]
    return P(roof=V,cap=V,pod=(232,233,232),extra=f)
def tqm(G):                                                                   # yellow, a red and a blue stripe leaning back across the lower side, their foot right behind the front wheel
    R_,N=(222,38,32),(44,56,168); w=min(1.75,(G.AX[1][0]-G.A0)*.29)
    def f(p,m,x,z,R,Lf):
        a=m-G.A0-.62-1.9*(z-.34); q=p.flank&(z<level(G,m)-.02); p.put(q&(a>0)&(a<w),t(R_)); p.put(q&(a>w+.25)&(a<2*w+.25),t(N)); b=-p.y*1.0+.30-.9*(z-.62); n=(m<.8)&(z>.60)&(z<1.02); p.put(n&(b>0)&(b<.42),t(R_)); p.put(n&(b>.62)&(b<1.04),t(N))
    def l(p,s,u,z,a,G): h=min(.34,G.BZ-.74); letters(p,s,u,z,a,G.BZ-.12-h,h,"TQM",t((40,52,150)) and (40,52,150),.80,0)
    return P((246,202,12),led=WHITE_LED,extra=and_(f,lambda p,m,x,z,R,Lf:(l(p,Lf,m,z,G.A0+.52,G),l(p,R,-m,z,-(G.A0+1.55),G))))      # "Opava, Janská, SOR C 10,5 společnosti TQM (01)": the name over the foot of the stripes
def rvs(G): return P((244,230,160),roof=(246,234,176),low=[(.80,(48,132,220))],chin=(244,230,160),rbump=(244,230,160))
def krodos(G):                                                                # "Zlín, Malenovice, ZPS, autobus Krodos Bus": a blue band under the windows, round the tail too, white over and under it; the name in navy and white behind the front wheel
    def f(p,m,x,z,R,Lf):
        p.put(p.flank&(z>.72)&(z<level(G,m)-.04),t((74,156,230))); h=min(.36,G.BZ-.86)
        for s,u,a in both(R,Lf,m,G.A0+.55,G.A0+2.35,G): letters(p,s,u,z,a,.80,h,"KRODOS",(24,40,92),.70,0)
    return dict(P(extra=f,rear=(74,156,230),rbump=WH,rframe=WH,rtop=WH),swap=[(lambda p,m,x:(x<.7)&(p.z>1.74),t((74,156,230)),t(WH))])
def zgroup(G):                                                                # "Kroměříž, Crossway (2 generace)" (7Z7 0104, places off measure/crossway_2024.py): a navy hill and a green one before it behind the front wheel; over the rear axle a tall thin green ring from the skirt to the roof, navy above, green below, a white tree, a navy hill down to the corner
    V,N=(38,140,66),(44,50,100); a0,a1=G.A0,G.AX[1][0]; c=a1+1.45; top=getattr(G,"GT",2.85)
    def l(p,m,x,z,R,Lf):
        q=p.flank&(z>.28); w=q&(z<level(G,m)); s=lambda u:np.clip(u,-1,1); p.put(w&(z<.30+.87*np.cos(s((m-a0-1.90)/1.55)*np.pi/2)**1.2)&(m>a0+.45)&(m<a0+3.4),N); p.put(w&(z<.25+.62*np.cos(s((m-a0-2.45)/1.1)*np.pi/2)**.8)&(np.abs(m-a0-2.45)<1.1),V)
        zc=(top+.35)/2; k=np.hypot((m-c)/1.12,(z-zc)/(top-zc)); p.put(q&(z<.25+1.15*np.cos(s((m-c-.9)/1.5)*np.pi/2))&(m>c)&(m<G.B-.1)&(z<level(G,m)),N); p.put(q&(z<.25+1.10*np.cos(s((m-c+.75)/1.0)*np.pi/2))&(np.abs(m-c+.75)<1.0)&(z<level(G,m)),V)
        p.put(q&(k<.88)&(z>1.25),N,.3); p.put(q&(k<.88)&(z>1.25)&(z<1.9-.9*(m-c+1)),V,.3); p.put(q&(k<1)&(k>.88),V,.3); [p.put(q&(k<.88)&(np.abs(m-c-d*(z-.45)*.55)<.085)&(z<1.45),W_) for d in(-1,0,1)]
    return P(late=l)
def retrobus(G): return P((248,166,32))
def retroblue(G): return P((246,164,28),roof=(90,152,214),rframe=K)                                                   # the light blue roof of the coach's earlier paint
def retroblack(G): return P((246,164,28),roof=(32,32,36),rframe=K)                                                     # black from the windows up
def retrole(G):                                                               # the black of the glazing hangs lower between and behind the axles
    a,b=G.AX[0][0],G.AX[-1][0]
    return P((246,168,28),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z>G.BZ-.34)&(z<G.BZ+.1)&(((m>a+.95)&(m<b-.8))|((m>b+.8)&(x>.45))),t(K)))
def bors(G): B_=(46,76,150); return P((238,158,36),roof=(236,236,232),low=[(.66,B_)],cant=B_,chin=B_,rbump=B_,extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(np.abs(z-min(1.24,G.BZ-.18))<.045)&(m>1.6),t(B_)),p.put((x<.5)&(p.y<-.45)&(p.ay<1.05)&(z<1.95),t(B_))))            # amber under the windows, a blue strip over them, white roof, blue skirt
def borsjmk(G):                                                                # amber with the roof, the royal blue lower body, a blue block under the screen on the kerb side and one at the rear left
    A_,B_=(246,168,28),(40,56,180); return P(A_,low=[(.30+(G.BZ-.30)*.60,B_)],chin=B_,rbump=B_,led=GREEN_LED,extra=lambda p,m,x,z,R,Lf:(p.put((m<.8)&(p.y<-.35)&(z<1.0),t(B_)),p.put((x<.5)&(p.y>.35)&(z<1.5),t(B_))))
def borstown(G):                                                               # BORS on the Břeclav town buses: amber, a blue band under the windows from behind the front axle and round the rear, a blue bumper
    A_,B_=(246,168,28),(40,56,180); return P(A_,chin=B_,rbump=B_,led=GREEN_LED,extra=lambda p,m,x,z,R,Lf:p.put(((p.flank&(m>G.A0+.55))|(x<.5))&(z>level(G,m)-.30)&(z<level(G,m)-.01),t(B_)))
def whitebelt(G): z=getattr(G,"rub",None) or 1.06; return P(extra=lambda p,m,x,z_,R,Lf:p.put(p.flank&(np.abs(z_-z)<.05),t((60,64,70))))
def tisnovlow(G): return P(extra=lambda p,m,x,z,R,Lf:[p.put(p.flank&(np.abs(z-c)<.085)&(m>G.A0+.55)&(x>.25),t(q)) for c,q in ((1.10,(76,166,224)),(.94,(36,60,156)))])
def dukz(G): return P((68,174,72),roof=(84,188,86))
def vvautobusy(G): N=(34,46,110); return P(low=[(.92,N)],rear=N,rbump=N,cantline=None,extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(np.abs(z-.98)<.04),t((96,160,226))),p.put((x<.9)&(z<G.EDGE),t(N))))
# ---- Ústecký, Liberecký, Jihočeský, Karlovarský, Plzeňský kraj, Vysočina
def star(p,q,u,z,c,zc,r):
    """DÚK's four arrows: blue left, orange right, green up, red down"""
    a,b=u-c,z-zc
    for k,l,c_ in ((-a,b,(64,132,200)),(a,b,(236,140,40)),(b,a,(120,200,90)),(-b,a,(206,44,40))): p.put(q&(k>.10*r)&(k<r)&(np.abs(l)<np.where(k>.5*r,r-k,.20*r)),c_)
def duk(G):                                                                   # off 105 in "Rumburk, Komenského, autobus DÚK" and the picture of the side: all green; the star and the kraj's name behind the front wheel, a white slogan between the rear door and the rear wheel, on the tail the star under two lines
    W=(236,246,232); a,b=mid(G),G.AX[-1][0]
    def f(p,m,x,z,R,Lf):
        for s,u,c in both(R,Lf,m,a,a+2.3,G): star(p,s,u,z,c+.42,1.00,.36); [p.word(s,u,c+.92,c+2.0-.2*i,1.14-.17*i,1.25-.17*i,W,size=.08) for i in range(3)]
        for s,u,c in both(R,Lf,m,b+.75,G.B-.4,G): p.word(s&(z<level(G,m)),u,c,c+2.2,min(1.12,G.BZ-.28),min(1.34,G.BZ-.06),W,size=.11)
    def e(p,m,x,z,G):
        k=(x<.30)&(p.nx<-.5); u=-p.y; star(p,k,u,z,-.30,.92,.24); [p.word(k,u,-.02,.72-.1*i,.98-.13*i,1.06-.13*i,W,size=.07) for i in range(2)]; [p.word(k,u,-.72+.1*i,.72-.1*i,1.50-.16*i,1.60-.16*i,W,size=.08) for i in range(2)]
    return P((70,178,46),roof=(98,190,68),extra=f,ends=e)
def idol(G):                                                                  # the red ring with "idol", the name of the kraj with its stripes
    def f(p,s,u,z,a,G): c=(206,34,42); r=np.hypot(u-a-.36,z-.76); p.put(s&(r<.33)&(r>.20),c); p.put(s&(np.hypot(u-a-.36,z-.76)<.07),c); p.word(s,u,a+.85,a+2.6,.80,1.02,c,size=.10); [p.put(s&(u>a+.85)&(u<a+2.6-.3*i)&(np.abs(z-.66+.10*i)<.032),c) for i in range(3)]
    return P(extra=mark(f)(G,mid(G),mid(G)+2.6))
def busem(G):                                                                 # the big blue word between the axles, partly on the glass, its birds left of it
    def l(p,m,x,z,R,Lf):
        for s,u,a in both(R,Lf,m,G.A0+.9,G.A0+5.1,G): h=.95; q=s&(u>a+.7)&(u<a+4.2)&(z>.66)&(z<1.98); [letters(p,s&(z>G.BZ),u,z,a+.85+du,.74+dz,h,"BUSEM",W_,.76) for du,dz in ((.05,0),(-.05,0),(0,.05),(0,-.05))]; letters(p,s,u,z,a+.85,.74,h,"BUSEM",(34,72,160),.76); [p.put(s&(np.abs(z-1.62+.22*i-np.abs(u-a-.30-.14*i)*.7)<.055)&(np.abs(u-a-.30-.14*i)<.24),(226,120,30)) for i in range(3)]
    return P(late=l)
def gwbus(G):
    B_,R_=(46,110,196),(206,36,40); N=lambda p,s,u,z,a,G:letters(p,s,u,z,a,.62,G.BZ-.74,"GW" if G.w<1.9 else "GWBUS",R_,.84)
    return P(low=[(.52,B_)],extra=and_(lambda p,m,x,z,R,Lf:(p.put(p.flank&(np.abs(z-.58)<.028),t(B_)),[p.put(p.flank&(z<G.BZ)&(np.abs(x-.55-d-.35*(z-.5))<.07),t(c)) for d,c in ((0,B_),(.26,R_),(.52,B_))]),None if G.kind=="mil" else mark(N)(G,mid(G),mid(G)+2.4)))             # the MANs have no red lettering on any picture
def ideska(G):                                                                # petrol green, a bright stroke over the glass above the rear axle, white lettering
    g=(20,112,108); L_=(110,196,60); r=G.AX[-1][0]
    def l(p,m,x,z,R,Lf): p.put(p.flank&(np.abs(z-G.GT+.20-.25*np.clip((m-r+2.2)/2.2,0,1))<.09)&(m>r-2.2)&(m<r+.6),t(L_)); p.put(p.flank&(z<1.8)&(z>.45)&(x>.18)&(x<.42),t(L_))
    return P(g,roof=(24,120,116),late=l,extra=mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,.56,G.BZ-.72,"IDESKA",W_,.80 if G.w>2 else .60))(G,mid(G),mid(G)+2.7))
def vdv(G):                                                                   # fields of green and light green chevrons on the lower side and on the front corner
    def f(p,m,x,z,R,Lf):
        r=G.AX[-1][0]; d=max([b for a,b in G.DR if b<r]+[G.A0+2.2]); q=p.flank&(z<G.BZ-.04)&(z>.36)&(((m>d+.25)&(m<r-.62))|((m>r+.62)&(x>.12))|(m<.55)); i=np.mod(np.floor((m+np.abs(z-.74)*.9)/.24),3); p.put(q&(i==0),t((86,164,56))); p.put(q&(i==1),t((170,206,96)))
    return P(extra=f,fstripe=(128,188,76))
def icom(G): N=(28,62,160); return P(low=[(.84,N)],chin=N,rbump=N,led=GREEN_LED,extra=mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,.90,max(G.BZ-.94,.30),"ICOM",N,.84))(G,G.AX[-1][0]-1.0,G.AX[-1][0]+.9))
def karlovarskykraj(G):                                                       # the kraj's sign: a narrow blue and a taller red wedge, two dark lines of words
    def f(p,s,u,z,a,G): h=G.BZ-.50; p.put(s&(z>.44)&(z<.44+h*.72)&(np.abs(u-a-.16-(z-.44)*-.22)<.04+.16*(z-.44)/h),(28,86,170)); p.put(s&(z>.44)&(z<.44+h)&(np.abs(u-a-.42-(z-.44)*.34)<.05+.20*(z-.44)/h),(206,34,42)); [p.word(s,u,a+.95,a+2.5-.3*i,.84-.24*i,1.00-.24*i,(46,49,54),size=.075) for i in range(2)]
    return P(extra=mark(f)(G,mid(G),mid(G)+2.5))
def arc(p,q,m,z,P0,P1,P2,col,w=.115):
    """three stripes side by side along a curve from P0 to P2 that leans towards P1"""
    k=np.linspace(0,1,26)[:,None]; C=(1-k)**2*np.array(P0)+2*k*(1-k)*np.array(P1)+k*k*np.array(P2); T=np.gradient(C,axis=0); T/=np.hypot(*T.T)[:,None]+1e-9; lo,hi=C.min(0)-.4,C.max(0)+.4
    i=np.nonzero((q&(m>lo[0])&(m<hi[0])&(z>lo[1])&(z<hi[1])).ravel())[0]
    if not len(i): return
    M,Z=np.broadcast_to(m,q.shape).ravel()[i],np.broadcast_to(z,q.shape).ravel()[i]; D=np.hypot(M[:,None]-C[:,0],Z[:,None]-C[:,1]); n=D.argmin(1); d=(M-C[n,0])*-T[n,1]+(Z-C[n,1])*T[n,0]; ok=(n>0)&(n<25)
    for e,c in enumerate(col): g=np.zeros(q.size,bool); g[i[ok&(d>(e-1.5)*w)&(d<=(e-.5)*w)]]=True; p.put(g.reshape(q.shape),c)
def plzenskykraj(G):                                                          # off the Crossways at Stod and Kralovice, the Setra 8P2 9547, the MAN 8P2 9629, the Dekstra at Rokycany: white above, blue up to the windows, bundles of yellow, green and white arcs round the wheels, the lower leaves of the doors yellow; on the nose blue between white corners, on the tail blue up to the window
    B_,Y,g_,W=(20,92,190),(238,214,36),(44,156,74),(206,220,236); A0,Ar,B=G.AX[0][0],G.AX[-1][0],G.B; K3=[t(c) for c in (Y,g_,W)]; D=[d for d in G.DR if d[0]>.9]; dy=G.kind in("dek","ros"); zd=.58 if dy else .40
    def f(p,m,x,z,R,Lf):
        b=level(G,m); p.put((p.flank|(m<1.0))&(p.ay>1.0)&(z<b+.01)&(m>.5)&(x>.25),t(B_)); q=p.flank&(z<b-.02)&(z>.30); bf=float(level(G,np.array([A0+1.2]))[0]); br=float(level(G,np.array([Ar]))[0])
        for s in (Lf,R):
            s=s&q; A1=G.AX[1][0]; h=min(br-.34,1.50)                          # the places off 8P2 9547 (measure/setra400.py)
            if A0>2: arc(p,s,m,z,(A0-1.75,.70),(A0-1.35,bf-.22),(A0-.45,bf-.02),K3)
            arc(p,s,m,z,(A0+(.40 if A0>2 else .75),bf+.05),(A0+1.20,bf-.26),(A0+1.95,.48),K3); A1-A0>4.6 and arc(p,s,m,z,(A1-1.15,float(level(G,np.array([A1-1.2]))[0])+.04),(A1-1.72,br-.45),(A1-1.90,.62),K3[::-1])
            arc(p,s,m,z,(Ar-1.20,h-.04),(Ar+.25,h+.28),(Ar+1.40,.50),K3[::-1]); B-Ar>2.9 and arc(p,s,m,z,(B-1.75,.74),(B-.95,.84),(B-.25,min(1.42,br-.05)),K3)
    w=lambda p,s,u,z,a,G:p.word(s,u,a,a+1.05,G.BZ-.34,G.BZ-.20,t((226,234,244)),size=.07); H=G.BZ+(.16 if dy else .50); nose=lambda p,m,x:(p.ay<(.50 if dy else np.interp(p.z,[.486,.94],[.62,.84]) if G.kind=="man2" else .80))&(m<(1.1 if dy else .9))&(p.z<1.46)
    return P(low=[(G.BZ+.01,B_)],chin=WH,nose=WH,rear=B_,rbump=B_,extra=and_(f,mark(w)(G,A0+2.0,A0+3.1)),swap=[(lambda p,m,x:(x<.6)&(p.z>H),t(B_),t(WH)),(nose,t(WH),t(B_))]+([] if dy else [(lambda p,m,x:(p.ay<(.62 if G.kind=="man2" else .80))&(m<.5)&(p.z<.8),t(WH),t(B_))]),
             ends=lambda p,m,x,z,G:p.word((x<.3)&~p.flank,-p.y,-.52,.52,H-.34,H-.20,t((226,234,244)),size=.07),late=lambda p,m,x,z,R,Lf:[p.put(R&(m>a+.07)&(m<b-.07)&(np.abs(m-(a+b)/2)>.03)&(z>zd)&(z<G.BZ-.04),t((214,196,44))) for a,b in D if a>A0+1.6])
# ---- Moravskoslezský kraj
RING=dict(red=((238,178,158),(204,40,52),(186,64,54)),green=((168,214,138),(74,164,70),(112,190,92)),kraj=((166,172,173),(204,40,52),(44,92,176)))      # outer, middle, inner band
def ring(G,c):                                                                # the kraj's ring behind the rear axle: an outer and two inner bands cut into segments, open at the lower front ("Dolní Lomná, autobus", 84-1012; on the Crossway 51-1006)
    C=RING[c]; sor=getattr(G,"kind","")=="cn"; a1=G.AX[1][0]; r0,z0,R=(a1+.57,1.40,.84) if sor else (G.AX[-1][0]+.85,1.45,1.0) if getattr(G,"kind","")=="sc" else (G.AX[-1][0]+.80,1.48,.95) if getattr(G,"kind","") in("icn","icn25") else (a1+1.05,1.18,.78)      # the Scania off 42-0008
    def l(p,m,x,z,R_,Lf):
        v=p.z-z0; d=np.hypot(m-r0,v)/R; an=np.degrees(np.arctan2(v,m-r0))%360; q=p.flank&~((an>184)&(an<258))&(np.abs(np.mod(an+15,30)-15)*d*R>.9)
        [p.put(q&(d>e)&(d<f),t(k),.25) for (e,f),k in zip(((.58,1.0),(.41,.57),(.24,.40)),C)]
    return l
def odisbila(G): return P(late=ring(G,"kraj"))
def odiszelkruh(G): return P(late=ring(G,"green"))
def odiscervkruh(G): return P(late=ring(G,"red"))
def odiscerveno(G):                                                           # signal red, a line of folk ornament under the windows, the big white ODIS
    R_=(224,26,34); return P(R_,extra=and_(lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ-.06)&(z>G.BZ-.20)&(np.mod(m,.24)<.13),W_),mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,.44,G.BZ-.72,"ODIS",W_,.86))(G,mid(G),mid(G)+2.3)))
BLK_=(20,21,23)
def csad3(G):                                                                 # 3ČSAD ("SOR CNG12 č. 628 in Zlatník", 43-1106, the Crossway 51-1006): green up to the moulding, a white bonnet, green under the crease of the nose, ČSAD and its round sign above the front wheel (left) and behind the front door (right)
    g,d=(87,166,57),(28,128,58); z1={"cn":.937,"cw":1.05,"sc":.733,"irb":.98,"uw":.75,"nb":.765,"cit":.77}.get(getattr(G,"kind",""),.80)
    def f(p,s,u,z,a,G): h=max(G.BZ-z1,.38); b=z1; letters(p,s,u,z,a,b+h*.22,h*.60,"CSAD",d,.72); p.put(s&(np.abs(np.hypot(u-a-h*2.25,z-b-h*.50)-h*.27)<h*.07),d); p.put(s&(np.abs(u-a-h*2.25)<h*.05)&(np.abs(z-b-h*.5)<h*.24),d)
    return P(low=[(z1,g)],chin=g,rbump=g,undercrease=True,**(dict(cap=BLK_) if getattr(G,"kind","")=="sc" and getattr(G,"vee",None) else {}),extra=mark(f)(G,*((3.35,4.75) if getattr(G,"kind","")=="sc" else (max(1.95,G.A0-.45),max(1.95,G.A0-.45)+2.7*max(G.BZ-z1,.36)))))
def csad3zel(G): v=csad3(G); return dict(v,late=ring(G,"green"))
def csadzelena(G): g=(38,114,46); return P(g,roof=(48,128,56),extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(z<G.BZ)&(x<2.4)&(noise(m,z,.35,5)>.58),t((70,168,68))),p.put(Lf&(np.abs(m-G.A0-1.3)<.10)&(z>.52)&(z<.98),W_)))
def transdevruh(G): v=transdev(G); return dict(v,late=ring(G,"red"))
# ---- towns
def cervena(G): return P((214,30,38))
def pribramcw(G): return P((214,30,38),low=[(.66,(30,30,32))],chin=(214,30,38),rbump=(30,30,32))                          # the Crossway: red with a black skirt
def pribramcc(G): R_=(214,30,38); return P((34,35,38),roof=R_,nose=R_,rear=R_,low=[(.50,(120,122,124))],chin=R_,rbump=R_,cap=R_,rframe=R_)          # black between skirt and windows
def tesinsc(G):                                                                # the Scania: yellow roof, white lower body with yellow patches
    Y_=(246,214,24); return P(roof=Y_,cap=Y_,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ-.06)&(noise(np.floor(m/.24)*.24,np.floor(z/.24)*.24,.24,9)>.60),t(Y_)))
def tesin(G): return P(extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(np.abs(z-G.BZ+.15)<.085),t((240,192,32))))
def prerov(G): return P((30,156,215),roof=(42,168,224),led=GREEN_LED,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ)&(np.abs(z-.44-.60*sm((x-.6)/2.6))<.06)&(x>.5)&(x<3.2),W_))
def smsm(G,body=WH): return P(body,extra=mark(lambda p,s,u,z,a,G:([p.put(s&(np.abs(np.hypot(u-a-.28,z-.76)-.10-.07*i)<.04),c) for i,c in enumerate(((206,44,40),(236,150,40),(70,160,70)))],p.word(s,u,a+.7,a+1.7,.66,.92,(60,64,68) if sum(body)>600 else W_,size=.10)))(G,G.DR[0][1]+.35,G.DR[0][1]+2.0))
def litomerice(G):                                                            # a sandy skyline along the lower side
    def f(p,m,x,z,R,Lf): h=.44+.34*noise(np.floor(m/.42)*.42,0*z,.3,17); p.put(p.flank&(z<h)&(m>1.4)&(z<G.BZ),t((206,180,130))); p.put(p.flank&(z<G.BZ-.02)&(np.abs(m-G.A0+.72)<.16),t((204,152,60)))
    return P(extra=f)
def comett(G): return P(chin=(216,216,216))
def dppx(G,roof=WH): return dict(dpp(G),**(dict(low=[(.70,RD),(1.21,WT),(9,RD)],rband=RD) if getattr(G,"kind","") in("irb","cw") else {}),sill=None if getattr(G,"kind","")=="cn" else RD,bonnet=(22,24,28) if G.B<9 else None,roof=t(roof),cant=t(roof),cap=t(roof),rtop=t(roof),pod=t(roof),arch=None,foot=None,extra=None)
def veolia(G): z=getattr(G,"rub",None) or 1.06; return P((214,28,34),roof=(224,34,38),low=[(z,(160,164,168))],chin=(160,164,168),rbump=(160,164,168))          # red, silver-grey below the belt line
def arrivacity(G): return P((206,34,42),extra=mark(lambda p,s,u,z,a,G:p.word(s,u,a,a+1.5,.66,.96,W_,size=.10))(G,mid(G),mid(G)+1.5))
def stenbus(G): return P((66,178,186),low=[(.72,(246,200,20))],sill=(246,200,20))
def krnovbila(G): return P(low=[(.62,(44,92,180))],sill=(206,40,44))
def cartour(G): return P(roof=WH,low=[(9,(198,200,202))],nose=WH,rear=WH,rbump=(198,200,202),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z>G.BZ-.72)&(z<G.BZ+.01),t((204,76,44))))        # a red-orange band under the windows over a silver-grey lower body
def bruntal(G): return P(extra=mark(lambda p,s,u,z,a,G:([p.put(s&(u>a)&(u<a+1.5)&(np.abs(z-.98+.11*i-.05*np.sin((u-a)*4))<.045),c) for i,c in enumerate(((30,140,140),(80,170,70),(110,180,226)))],p.word(s,u,a,a+1.5,.46,.64,(34,46,104),size=.09)))(G,mid(G),mid(G)+1.5),late=ring(G,"green"))
def havirov(G): return P((36,126,206),roof=(66,150,222),led=GREEN_LED)
def njred(G): return P((214,30,38),chin=(214,30,38))
def cervenocerna(G): return P((214,30,38),chin=(214,30,38),mask=(20,21,23))
def csad3box(G): v=csad3zel(G); return dict(v,pod=t((87,166,57)))
def icomzelena(G): return P((176,214,160),roof=(84,84,170),pod=(84,84,170))
# ---- the towns and coaches of the last round
def word(text,c,h=.5,wide=.84,lo=.46): return mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,lo,h,text,c,wide))
def decin(G): return P(extra=mark(lambda p,s,u,z,a,G:p.put(s&rr(u,z,a,a+.34,.58,1.00,.08),(200,34,40)))(G,G.DR[0][1]+.3,G.DR[0][1]+.7))
def sorzelena(G): g=(36,110,66); return P(nose=g,low=[(.60,g)],rear=g,rbump=g,sill=(120,190,90),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(np.abs(z-.66)<.045),t((120,190,90))))
def hklinka(G): R_,Y_,g=(206,34,38),(246,196,20),(46,176,58); return P(Y_,roof=WH,low=[(.74,R_)],cant=g,sill=g,nose=K,cap=K,chin=R_,rear=Y_,rbump=R_,rframe=K,pod=WH)       # green over the windows, yellow over red below
def dppcervena(G): return P((200,24,32),extra=mark(lambda p,s,u,z,a,G:(p.put(s&(np.abs(z-.98)<.03)&(u>a)&(u<a+3.6),(226,186,90)),letters(p,s,u,z,a,1.06,.34,"DPP",(226,186,90),.84)))(G,mid(G),mid(G)+3.6))
def flixbus(G): g=(112,206,24); return P(g,roof=(34,36,38),cap=(34,36,38),pod=(34,36,38),extra=mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,.80,.66,"FLIXBUS",W_,.80))(G,mid(G)+.3,mid(G)+4.3))
def litour(G): return P((200,26,36),extra=mark(lambda p,s,u,z,a,G:letters(p,s,u,z,a,1.00,.42,"LITOUR",W_,.84))(G,mid(G)+.6,mid(G)+3.4))
def svetlezelena(G): return P((196,232,206))
def sedameta(G): return P((120,124,132))
def autoexpres(G): g=(30,120,60); return P(extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ)&(x<3.2-2.4*np.clip((z-.3)/(G.BZ-.3),0,1)),t(g)))
def tyrkysova(G): return P((30,140,150),roof=(36,150,160))
def tourbus(G): return P((92,176,224)) if G.kind=="lr" else P((92,176,224),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(np.abs(z-G.BZ+.34)<.05),W_))
def tmaveseda(G): return P((74,77,84))
def arrivaexpress(G): return P(extra=mark(lambda p,s,u,z,a,G:(p.word(s,u,a,a+1.7,1.00,1.34,(40,150,190),size=.11),[p.put(s&(np.abs(z-.84+.10*i)<.03)&(u>a)&(u<a+3.2-.5*i),(40,150,190)) for i in range(2)]))(G,mid(G)+.4,mid(G)+3.6))
def zgroupzelena(G): g=(50,170,90); return P(extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ)&(z<.42+.70*np.exp(-((m-G.B*.52)/2.2)**2)+.10*noise(np.floor(m/.3)*.3,0*z,.3,9)),t(g)))
def bezova(G): return P((176,166,150))
def ekobus(G):
    def f(p,m,x,z,R,Lf): i=np.floor(m/.5).astype(int)%4; q=p.flank&(z>.44)&(z<1.0)&(m>1.4); [p.put(q&(i==n)&(z<.62+.12*n),t(c)) for n,c in enumerate(((90,170,220),(140,196,70),(44,110,180),(190,216,110)))]
    return P(extra=f)
def autokarem(G): return P((238,104,40))
def modra(G): return P((54,46,160))
def stribrna(G): return P((172,175,182),extra=None)
def csadvsetin(G):                                                            # a grey stripe over a green one under the windows, round the front and the rear, the dark sign of ČSAD on them
    g,s=(31,148,74),(150,155,158)
    def f(p,m,x,z,R,Lf): q=p.flank&(m>1.9)&(x>2.1); p.put(q&(z>1.16)&(z<1.38),t(s)); p.put(q&(z>.92)&(z<1.16),t(g)); p.put(p.flank&(np.abs(m-G.A0-2.9)<.42)&(z>.88)&(z<1.42),t((20,70,62)))
    return P(extra=f,fstripe=g)
def kadcerno(G): return P((36,38,42),roof=WH,low=[(.74,WH)],rear=WH,rbump=WH,chin=WH,cap=(36,38,42),pod=(214,216,218))               # black from the roof edge to the tops of the arches, white skirt and roof
def cervenypruh(G): return P(low=[(.40,(206,30,34))],extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ-.02)&(z>.62),t((206,30,34))),chin=WH)
def transisere(G):
    """off 811 of Transisere at Chambery: yellow between the windows and the moulding with a black swoosh that widens behind the front door, blue under it, a white skirt; the tail assumed the same"""
    Y,B_=(250,204,20),(48,116,204)
    def ends(p,m,x,z,G): p.put((m<.66)&(z>.872)&(z<1.07)&~(p.flank&(m>.5)),t(B_)); p.put((m<.66)&(z>1.33+.12*np.clip((p.ay-.55)/.65,0,1)**1.5)&(z<1.47),(9,10,11),.3); q=x<.24; p.put(q&(z>.72)&(z<1.10)&(p.ay<.98),t(B_)); p.put(q&(z>1.10)&(z<1.93)&(p.ay<.98)&~((z>1.75)&(z<1.89)&(-p.y>0)&(p.ay<.86)),t(Y))
    return P(low=[(.86,WH),(1.12,B_),(9,Y)],nose=Y,chin=WH,rpanel=WH,rbump=WH,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<1.74)&(z>np.interp(m,[1.42,2.2,2.9,4.5,8.],[1.74,1.58,1.47,1.39,1.36])),(9,10,11),.35),ends=ends)
def girardot(G): return P((120,206,44),extra=lambda p,m,x,z,R,Lf:[p.put(p.flank&(np.abs(z-.72-.20*i)<.035)&(m>1.6),W_) for i in range(3)])
def ptbila(G):                                                                # a red band over an orange one behind three slanting strokes, a thin dark red line under them
    def f(p,m,x,z,R,Lf):
        s=m-3.0-1.2*(z-.9); q=p.flank&(x>.75)&(s>0)&((s>1.5)|(np.mod(s,.50)<.25)); [p.put(q&(z>G.BZ-a)&(z<G.BZ-b),t(c)) for a,b,c in ((.42,.02,(206,32,54)),(.84,.42,(242,164,52)),(1.06,.92,(168,34,56)))]
    return P(extra=f)
def tad(G):                                                                   # "Janské Lázně, kolonáda, autobusová zastávka, autobus TAD" (7H7 5030): TAD in blue behind the front door, a thin red line along the lockers, a globe of red dots before the tail
    def l(p,m,x,z,R,Lf):
        q=p.flank&(z>.72); d=np.hypot(x-2.9,(z-1.62)*1.05); p.put(q&(d<1.12)&(np.mod(m,.26)<.13+.05*(d<.8))&(np.mod(z+.05*m,.22)<.11+.04*(d<.8)),t((222,70,76))); p.put(p.flank&(np.abs(z-.64)<.035)&(m>.9)&(x>.4),t((206,44,44)))
        for s,u,a in both(R,Lf,m,2.05,4.3,G): letters(p,s,u,z,a,1.02,.62,"TAD",(28,70,170),.78,0)
    return P(late=l)
def kadzelena(G): g=(64,160,56); return P(low=[(.94,g)],rbump=g,rear=g)
def chrudimmd9(G): return P(late=lambda p,m,x,z,R,Lf:p.put(p.flank&(z>G.GT-.26)&(z<G.GT)&(np.mod(m,.62)<.30)&(m>2.0),W_),extra=None)
def benesov(G): return P((248,190,20),roof=WH,low=[(.50,(34,60,140))],rear=(34,60,140),rbump=(34,60,140))
def jhradec(G): return P((34,64,170),low=[(G.BZ-.02,(34,64,170))],sill=(246,214,30),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ)&(z>.60)&(m>1.5)&(x>.5),t((246,214,30))),cantline=(246,214,30),rear=(34,64,170))
def kromeriz(G): return P(low=[((.63 if G.kind=="man3" else .82),(206,30,36))],rbump=(206,30,36),led=GREEN_LED,**(dict(roof=(70,74,78),cantline=WH,cap=(20,22,25),pod=(60,64,68)) if getattr(G,"slash",False) else {}),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(np.abs(z-G.BZ)<.04),W_))
def stib(G): C,S_=(200,86,40),(176,182,190); return P(S_,roof=(190,195,202),low=[(.535,C),(.625,S_),(.714,C)],chin=C,rbump=C)      # STIB of Brussels off the Volvo 7AJ 8231: silver over a copper foot with a silver line in it
def litomysl(G): return P(low=[(.78,(200,34,40))])
def icommodra(G): V=(92,86,190); return P(low=[(.72,V)],rear=V,rbump=V,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ)&(z>.72)&(noise(m,z,.16,5)>.40+.5*(z-.72)),t(V)))
def ricany(G): g=(96,196,56); return P(low=[(.72,g)],chin=g,rbump=g,rear=WH,fstripe=g,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z<G.BZ-.03)&(z<.86+.16*np.sin(m*1.15+2.2)),t(g)))      # a green lower body with a waving upper edge
def sokolov(G): return P(extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(z>.66)&(z<.84)&(m>1.5),t((110,180,226))),p.put(p.flank&(m>G.A0+.9)&(m<G.A0+1.3)&(z>.88)&(z<1.12),t((206,40,44)))))
def poulicka(G): return P((214,28,34),pod=(214,28,34))
def mhdusti(G): return P(extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(np.abs(z-.62)<.05)&(m>1.4),t((206,40,44))))
VAL=[("V",0.,0,[(0,1),(.42,0),(.84,1)]),("A",1.02,14,[(0,0),(.42,1),(.84,0)]),("A",1.02,14,[(.18,.38),(.66,.38)]),("L",2.10,0,[(.05,.72),(.05,0),(.50,0)]),("M",2.75,-24,[(0,0),(.12,.72),(.40,.28),(.68,.72),(.80,0)]),("E",3.95,0,[(.55,.95),(.05,.95),(.05,.10),(.55,.10)]),("E",3.95,0,[(.05,.52),(.48,.52)]),("Z",4.70,20,[(0,.86),(.55,.86),(0,.10),(.55,.10)])]
def strokes(p,q,u,z,u0,z0,h,L,w,col):
    """letters as thin lines: L = (name, place, turned by degrees, points), everything in heights h"""
    for _,a,t_,P in L:
        c,s=np.cos(np.radians(t_)),np.sin(np.radians(t_)); P=[(u0+h*(a+.35+(x-.35)*c-(y-.5)*s),z0+h*(.5+(x-.35)*s+(y-.5)*c)) for x,y in P]
        for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]): dx,dy=x1-x0,y1-y0; k=np.clip(((u-x0)*dx+(z-y0)*dy)/(dx*dx+dy*dy),0,1); p.put(q&(np.hypot(u-x0-k*dx,z-y0-k*dy)<w),col)
def valmez(G):                                                                # "Vozový park MHD Valašské Meziříčí": red, VALMEZ in thin dancing letters on the glass, the town's shield before the front wheel
    def l(p,m,x,z,R,Lf):
        w=min(5.35,G.B-4.3)
        for s,u,a in both(R,Lf,m,G.B*.415,G.B*.415+w,G): strokes(p,s&(z>G.BZ),u,z,a,G.BZ+.12,w/5.35,VAL,.055,W_)
        for s,u,a in both(R,Lf,m,1.05,1.50,G): p.put(s&(z>.52)&(z<1.0)&(np.abs(u-a-.225)<.21*np.clip((z-.50)/.2,0,1))&~((np.abs(u-a-.225)<.14)&(z>.66)&(z<.93)),W_)
    return P((214,28,34),pod=(214,28,34),late=l)
def valassko(G):                                                              # meadows over a dark forest, yellow figures with red scarves from the folk songs, blue sky at the roof edge and round the rear
    M_,F_,B_=(78,168,60),(36,122,48),(74,156,216)
    def f(p,m,x,z,R,Lf):
        q=p.flank&(z<G.BZ+.02); p.put(q&(z>.72)&(noise(np.floor(m/.3)*.3,np.floor(z/.2)*.2,.3,8)>.62),t((52,136,50)))
        for a in (.24,.50,.74): p.put(q&(np.abs(m-G.B*a)<.22)&(z>.46),t((242,216,36))); p.put(q&(np.abs(m-G.B*a-.34)<.12)&(z>.62)&(z<1.04),t((200,52,44)))
    return P(M_,roof=WH,low=[(.72,F_)],cant=B_,nose=K,chin=F_,rear=M_,rbump=F_,rframe=B_,rtop=B_,led=GREEN_LED,pod=WH,extra=f)
def pribramcon(G): R_=(214,26,40); D=mark(lambda p,s,u,z,a,G:(p.put(s&rr(u,z,a,a+.30,.78,1.16,.03)&((np.mod(u-a,.10)>.045)|(z<.84)),W_),p.word(s,u,a+.36,a+1.25,.90,1.06,W_,size=.07),p.put(s&(np.abs(u-a-1.40)<.018)&(z>.78)&(z<1.18),W_))); return P(R_,low=[(.724,(34,36,39))],chin=R_,rbump=R_,rear=R_,extra=D(G,3.78,5.25),ends=lambda p,m,x,z,G:p.word((x<.3)&~p.flank,-p.y,-.55,.35,1.06,1.20,W_,size=.07))      # 4SV 3588 and 3591: red over a black skirt, nose and tail all red, the town's arms and name
def znojmosor(G): return P((216,32,36),roof=(222,42,44),pod=(232,233,232),led=GREEN_LED)                      # the two older SORs: red all over, a white roof unit
def znojmo(G): R_=(206,28,36); return P(R_,roof=R_,cap=R_,pod=(232,233,232),fstripe=WH,rear=WH,rbump=R_,led=GREEN_LED,**(dict(nose=WH,chin=WH,panel=t(R_)) if getattr(G,"kind","")=="cio" else {}),extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(z>level(G,m)-.27)&(z<level(G,m)-.01),t(WH)))   # red, a white band under the glazing, the white rear panel
def pmdpcb(G): R_=(214,40,44); return P(low=[(.62,R_)],cantline=R_)
def ikea(G):                                                                  # a forest in the lower half and over the windows' edges, IKEA's blue and yellow in the middle
    def f(p,m,x,z,R,Lf): q=p.flank&(z<G.BZ); n=noise(np.floor(m/.2)*.2,np.floor(z/.24)*.24,.2,7); p.put(q,t((70,84,58))); p.put(q&(n>.55),t((110,124,70))); p.put(q&(n<.30),t((44,54,42))); c=G.B*.52; p.put(q&(np.abs(m-c)<.95)&(z>.52)&(z<1.10),t((0,82,150))); p.put(q&(((m-c)/.78)**2+((z-.81)/.20)**2<1),t((250,206,0)))
    return P(extra=f,chin=(70,84,58))
def fashion(G):                                                               # orange front and front part of the roof and side, dark navy behind with a broken line of white words, white rear roof
    O_=(242,110,30); D_=(58,62,86); c=G.B*.44
    def f(p,m,x,z,R,Lf): p.put((z>G.EDGE-.02)&(m<c),t(O_)); p.put(p.flank&(z<G.BZ)&(m<G.A0+.75-.9*(z-.5)),t(O_)); p.put(p.flank&(np.abs(z-.94)<.07)&(m>G.A0+1.3)&(noise(np.floor(m/.24)*.24,0*z,.24,5)>.42),t((214,218,224)))
    return P(D_,roof=WH,nose=O_,cap=O_,chin=O_,rear=D_,rbump=D_,rframe=D_,cant=D_,pod=lambda m:t(O_) if m<c else t(WH),extra=f)
def cernametal(G): return P((52,54,58))
def fialova(G): return P((124,70,178))
def vinova(G): return P((126,28,44))
def zlutostribrna(G):                                                          # RegioJet's yellow with silver locker doors between the axles (the register's words, no photograph seen)
    v=rjzluta(G); a,b=G.AX[0][0]+.72,G.AX[1][0]-.72; return dict(v,extra=lambda p,m,x,z,R,Lf:p.put(p.flank&(m>a)&(m<b)&(z<1.60)&(z>.45)&~(R&(m>G.DR[1][0]-.05)&(m<G.DR[1][1]+.05)),t((186,190,194))))
def studentagency(G):
    """the Irizar PB of Student Agency (182): the firm's name between bars in dark red over the rear axles, a grey line along the side"""
    Y=(250,190,16); w=.245; K=t((146,34,40)); L=w*14.6
    def word(p,m,x,z,R,Lf):
        for s,u,a in ((Lf,m,G.B-5.9),(R,-m,-(G.B-2.3))):
            for d in (0,7.55,14.5): p.put(s&(u>a+d*w)&(u<a+d*w+.07)&(z>1.84)&(z<2.30),K)
            letters(p,s,u,z,a+.55*w,1.88,.38,"STUDENT",K,w/(1.2*.38)); letters(p,s,u,z,a+8.2*w,1.88,.38,"AGENCY",K,w/(1.2*.38))
    return P(Y,late=word,mirror=t(Y),line=t((150,150,140)))
def rjzluta(G):
    """RegioJet's orange-yellow off 326 (9AY 5821), 269 and 286: two red bars, REGIO in red and JET in blue, behind the windows of the double-decker, over the rear axles of the Irizars; yellow mirrors and wheel covers"""
    Y=(252,180,24); dt=G.kind=="dt"; x0,x1,z0,h=(.55,3.35,2.30,.44) if dt else (3.75,6.95,1.36,.36); w=(x1-x0-.40)/8.
    def word(p,m,x,z,R,Lf):
        for s,u,a in ((Lf,m,G.B-x1),(R,-m,-(G.B-x0))): [p.put(s&(u>a+i*.17)&(u<a+i*.17+.09)&(z>z0)&(z<z0+h),t((206,44,48))) for i in (0,1)]; letters(p,s,u,z,a+.42,z0,h,"REGIO",t((206,44,48)),w/(1.2*h)); letters(p,s,u,z,a+.42+5*w,z0,h,"JET",t((52,66,142)),w/(1.2*h))
    return P(Y,late=word,mirror=t(Y),rim=t(Y),trimline=t((136,140,146)),wing=False,cap=(26,28,31) if dt else None) if dt else P(Y,late=word,mirror=t(Y))
def expressvys(G): return P(extra=mark(lambda p,s,u,z,a,G:(p.put(s&(np.hypot(u-a-.3,z-1.06)<.20),(96,170,70)),p.word(s,u,a+.7,a+2.4,.92,1.20,(70,76,82),size=.10)))(G,mid(G),mid(G)+2.4))
def modrametal(G): return P((44,84,156))
def dpoold(G):                                                                # "Czech Raildays 2012, SOR EBN 10,5 (02)": the orange line under the moulding falls before the front wheel to the nose; the red motto on the white edge of the roof
    B_,O_=(44,120,206),(245,162,30)
    if getattr(G,"kind","")!="cn": return P((238,238,236),roof=(238,238,236),low=[(.80,B_),(.92,O_)],cant=B_,chin=B_,fstripe=O_,rbump=B_,pod=(85,150,220))
    def f(p,m,x,z,R,Lf):
        q=p.flank|(p.nx>.2)&(m<.9); h=np.interp(m,[.5,1.0,1.75,2.1],[.665,.72,.915,.925]); p.put(q&(z<h)&(m>.45),t(B_)); p.put(q&(z>=h-.085)&(z<h)&(m>.45),t(O_)); [p.word(s&(z>2.40)&(z<2.52),u,a,a+2.3,2.41,2.51,(178,44,56),size=.07) for s,u,a in ((R,-m,-8.0),(Lf,m,5.7))]
    def e(p,m,x,z,G): q=(m<.55)&(p.nx>.25); p.put(q&(z>=.585)&(z<.665),t(O_))
    return P((238,238,236),roof=(238,238,236),low=[(.925,B_)],chin=B_,chinz=.60,fstripe=None,rbump=B_,pod=(85,150,220),extra=f,ends=e)
def dpotq(G): return P((0,173,214),roof=(68,193,228),sill=(236,238,238),pod=(0,173,214))
def bilocerna(G): return P(mask=(20,21,23),rear=(24,25,27))
def dpo21(G): B_=(44,118,210); return P((238,238,236),low=[(.72,B_),(.86,(245,162,30))],cant=B_,sill=B_,fstripe=(245,162,30),chin=B_,rbump=B_,pod=(172,176,180),door=(232,156,36))
def csadmetal(G):
    """3CSAD's green metallic (594 of Frydek-Mistek, by the register's words): dark green all over, the brighter leaves over the rear corner, a large white 1 behind the front wheel of the off side"""
    C,L=(38,114,46),t((70,168,68)); return P(C,roof=(48,128,56),extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(x<1.70)&(x>.20)&(z>.42)&(z<level(G,m)-.04)&(1.9-x>(z-.3)*.75),L),p.put(Lf&(z>.45)&(z<1.12)&(np.abs(m-G.AX[0][0]-1.35)<.085),W_),p.put(Lf&(z>.86)&(z<1.08)&(np.abs(m-G.AX[0][0]-1.20+(z-.97)*-.9)<.06),W_)))
def urbis(G):
    """off 7992: turquoise all over, the silver line of the body, the skyline of Ostrava as a thin white line between the decks"""
    C=(0,173,214); X=[0,.25,.25,.5,.5,.9,.9,1.1,1.1,1.35,1.35,1.6,1.6,1.85,1.85,2.0,2.0,2.35,2.35,2.6]; Z=[2.22,2.22,2.78,2.78,2.40,2.40,2.74,2.74,2.36,2.36,2.62,2.62,2.42,2.42,2.98,2.98,2.48,2.48,2.26,2.26]
    def l(p,m,x,z,R,Lf):
        for q,u in ((Lf,m-3.05),(R,(G.B-.75)-m)):
            h=np.interp(u,X,Z); k=np.abs(h-np.interp(u+.05,X,Z))>.1; lo=np.minimum(np.minimum(h,np.interp(u+.05,X,Z)),np.interp(u-.05,X,Z)); hi=np.maximum(np.maximum(h,np.interp(u+.05,X,Z)),np.interp(u-.05,X,Z)); p.put(q&(u>0)&(u<2.6)&(z>lo-.035)&(z<hi+.035),W_)
            b=u-2.6; p.put(q&(b>0)&(b<2.5)&((np.abs(z-2.34)<.035)|(np.abs(z-2.34-.50*np.clip(1-((b-1.25)/1.25)**2,0,1))<.040)),W_); c=u-5.1; p.put(q&(c>0)&(c<3.3)&(np.abs(z-2.34-.22*(np.mod(c,1.1)<.35)-.12*(np.mod(c,1.1)>.8))<.035),W_)
    return P(C,roof=C,late=l,led=(236,238,240))
def alpino(G): r,b=(205,30,38),(43,51,122); return P(low=[(.70,b),(.84,r)],arch_line=t(r),sill=r,cantline=r,fstripe=t(r),chin=b,rbump=b,led=GREEN_LED,late=lambda p,m,x,z,R,Lf:p.put(p.flank&(x<.16)&(z>.84)&(z<2.5),t(r)))      # off 551: red arches over the wheels, red lines under and over the windows and up the tail
def dukns(G): return dict(P((74,172,44),roof=(98,190,68)),smile=(170,174,177))
def sebus(G): V_=(130,92,180); return P(low=[(1.0,V_)],chin=V_,rear=V_,rbump=V_,cant=V_)                                   # white over violet
def olympia(G):                                                               # the shopping centre's shuttle: pink with the film over the windows, magenta bumpers, light blue and magenta drawings
    M=(196,42,144); S_=(142,196,228); F_=(192,108,156)
    def f(p,m,x,z,R,Lf):
        door=np.zeros(m.shape,bool)
        for a,b in G.DR: door|=R&(m>a-.05)&(m<b+.05)
        w=p.flank&(z>G.BZ-.02)&(z<G.GT)&(m>1.9)&~door; p.put(w,t(F_)); p.put(w&(np.mod(m,1.3)<.09),t((204,122,170))); q=p.flank&~door
        p.put(q&(np.abs(m-7.9-.5*z)<.28),t(S_)); p.put(q&(np.abs(z-.95-.22*np.sin(m*1.7))<.07)&(m>1.6)&(m<7.2),t(M)); p.put(q&(np.abs(z-2.05-.25*np.sin(m*1.3+1))<.07)&(m>2.2)&(m<7.0),t(M))
    return P((230,134,186),roof=(238,226,234),chin=M,rbump=M,led=GREEN_LED,late=f)
def cartourgreen(G):                                                          # dark green to the drive axle, silver behind it, two pale arcs over the front wheel
    SV=(178,182,186)
    def f(p,m,x,z,R,Lf):
        s=p.flank&(z<G.BZ); e=9.0+.24*z; p.put(s&(m>e),t(SV)); p.put(p.flank&(z>G.GT+.02)&(m>e),t(SV)); p.put((z>G.EDGE)&(m>e+.4),t((194,198,200)))
        for r in (3.1,2.1): p.put(s&(np.abs(np.hypot(m-1.3,(z-.5)*2.2)-r)<.14)&(m>1.5),t((98,146,130)))
    return P((30,98,76),roof=(42,126,96),rear=SV,rbump=SV,extra=f)
def arrivacoach(G):                                                           # Arriva turquoise, a pale slash from the roof down to the front wheel
    return P((22,162,178),roof=(44,180,196),extra=lambda p,m,x,z,R,Lf:(p.put((p.flank|(z>G.EDGE))&(np.abs(m-2.25-.36*(z-.3))<.17),t((226,240,244))),mark(lambda p,s,u,z,a,G:p.word(s,u,a,a+1.8,1.06,1.40,W_,size=.12))(G,5.4,7.2)(p,m,x,z,R,Lf)))
def zelzgroup(G): return P((88,200,64),roof=(98,208,74),pod=(98,208,74))
def dszocw(G):                                                                # "Iveco Crossway LE LINE 12M 907": blue up to 1.15 m and under the crease of the nose, the company's sign on the yellow, its name in orange on the blue between the wheels
    Y_,B_=(246,166,28),(36,92,178); z1=min(1.15,G.BZ-.30)
    def f(p,m,x,z,R,Lf):
        for s,u,a in both(R,Lf,m,G.A0+1.15,G.A0+2.35,G):
            [p.word(s,u,a+.1*i,a+1.2-.1*i,.98-.15*i,1.06-.15*i,(214,150,60),size=.07) for i in range(3)]; d=np.hypot((u-a-.6)/1.5,z-(z1+G.BZ)/2); p.put(s&(d<.11)&(d>.065),(150,70,30))
    return P(Y_,roof=(250,180,52),low=[(z1,B_)],chin=B_,rbump=B_,undercrease=True,led=GREEN_LED,extra=f)
REG=dict(sebusfialovobila=sebus,olympia=olympia,zelenoseda=cartourgreen,decinbila=decin,sorzelenametaliza=sorzelena,dpmhkzelenalinka=hklinka,dppcervena=dppcervena,flixbuszelena=flixbus,litourcervena=litour,svetlezelena=svetlezelena,sedametaliza=sedameta,autoexpres=autoexpres,tyrkysova=tyrkysova,tourbusmodra=tourbus,tmaveseda=tmaveseda,arrivaexpress=arrivaexpress,
    zgroupzelena=zgroupzelena,bezovametaliza=bezova,ekobus=ekobus,autokaremoranzova=autokarem,modra=modra,stribrnametaliza=stribrna,stribrna=stribrna,stribrnajicin=stribrna,csadvsetin=csadvsetin,kadcernobila=kadcerno,bilacervenypruh=cervenypruh,transisere=transisere,girardotzelena=girardot,ptransportbila=ptbila,
    tad=tad,kadzelena=kadzelena,chrudimbila=chrudimmd9,benesovzlutomodra=benesov,jhmodrozluta=jhradec,kromerizbilocervena=kromeriz,kromerizcervenobila=kromeriz,stibsedohneda=stib,litomysl=litomysl,icommodra=icommodra,ricanyzelena=ricany,sokolovbilomodra=sokolov,poulickacervena=poulicka,mhdusti=mhdusti,
    valmezcervena=valmez,valassko=valassko,znojmocervena=znojmo,pmdpcervenobila=pmdpcb,ikea=ikea,fashionarena=fashion,cernametaliza=cernametal,fialovametaliza=fialova,vinovametaliza=vinova,zlutostribrna=zlutostribrna,expressvysocina=expressvys,modrametaliza=modrametal,dpomodrozluta=dpoold,dpotyrkysova=dpotq,
    bilocerna=bilocerna,mdtzlutomodra=lambda G:P((246,204,26),low=[(.90,(38,68,166))]),dszozlutomodra=dszocw,dpmobilomodrocervena=lambda G:P(low=[(.66,(43,51,122)),(.90,(213,26,31))],led=GREEN_LED),
    kladnobilocervena=lambda G:P(low=[(.80,(214,30,38))]),ivecopredvadeci=lambda G:P(cantline=(34,150,214),sill=(34,150,214),fstripe=(34,150,214),extra=lambda p,m,x,z,R,Lf:[p.put(p.flank&(np.abs(m-c)<.14)&(np.abs(z-.72)<.12),t((240,120,60))) for c in (G.A0-.8,G.A0+1.0,G.B*.5,G.AX[-1][0]+1.0)]),dpmhkcervenozlutobila=lambda G:dict(hradec(G)),bors=breclav,cervenocerna=cervenocerna,icom=icom,icomzelena=icomzelena,**{"3csadbilozelenazelenybox":csad3box},veoliacervenoseda=veolia,arrivacitycervena=arrivacity,tyrkysovozluta=stenbus,krnovbila=krnovbila,cartourbilooranzova=cartour,bruntalbila=bruntal,havirovmodra=havirov,novyjicincervena=njred,transdevbila=transdev,bila=bila,bilapk=bilapk,bilosediva=bilosediva,arrivabila=arrivabila,transdev=transdev,cds=cds,ptransport=ptransport,buslinezelena=buslinezelena,buslinezlutozelena=buslinezlutozelena,arrivatyrkysova=arrivatyrkys,zdarbilomodra=zdar,dvurkralove=dvurkralove,idsjmk=idsjmk,bdszlutomodra=bds,dopazbarevna=dopaz,
    kyjovbilomodra=kyjov,psotabilozluta=psota,zelena=zelena,tisnovbilomodra=tisnov,adosabilohneda=adosa,vydosbilomodra=vydos,cdbusbilomodra=cdbus,idzk=idzk,tqmzluta=tqm,rvskremovomodra=rvs,krodosmodrobila=krodos,bilazelenomodra=zgroup,retrobuszluta=retrobus,vvautobusymodra=vvautobusy,dukzelena=duk,idol=idol,
    zluta=lambda G:P((246,200,20)),cervena=cervena,busem=busem,gwbus=gwbus,ideska=ideska,vdv=vdv,karlovarskykraj=karlovarskykraj,plzenskykraj=plzenskykraj,bilazelenykruh=odiszelkruh,bilacervenykruh=odiscervkruh,odiscervenocerna=odiscerveno,**{"3csadbilozelena":csad3,"3csadzelena":csadzelena},
    pribramcervena=cervena,pribramcervenocerna=pribramcc,ceskytesinbilozluta=tesin,arrivamodra=prerov,smsmbila=smsm,smsmcervena=lambda G:smsm(G,(214,30,38)),litomericebila=litomerice,comettbila=comett,mestskacervenobila=lambda G:dict(dppx(G),sill=None),dpmcbcervena=cervena)
def tris(p,q,u,z,u0,z0,w,flip=False):
    """Karlovy Vary's cluster of triangles, w wide, its left lower corner at u0, z0: one large and smaller ones, green to one side, blue to the other"""
    v=((u0+w-u) if flip else (u-u0))/w; h=(z-z0)/w; a,b=((38,150,92),(40,140,214)) if not flip else ((40,140,214),(38,150,92))
    for P_,c in (([(.02,.10),(.02,.92),(.50,.52)],a),([(.54,.50),(.54,.98),(.84,.74)],b),([(.10,.02),(.52,.44),(.52,.02)],b),([(.58,.20),(.58,.44),(.78,.32)],a),([(.82,.50),(.82,.72),(.98,.61)],a),([(.62,.00),(.62,.14),(.80,.07)],b)): p.put(q&inside(v,h,P_),c)
def dpkv(G):                                                                  # off 160 in "Jáchymov, náměstí Republiky, zastávka u radnice" and "Karlovy Vary, terminál (01)": blue up to the height of the wheel arches and under the crease of the nose, clusters of green and blue triangles on the corners of the front, behind the front wheel, at the rear of the side and on the tail
    B_=(44,136,222); z1=.95 if getattr(G,"kind","") in("cw","irb") else .74; a=mid(G); b=G.AX[-1][0]+.80
    def f(p,m,x,z,R,Lf):
        for s,u,c in both(R,Lf,m,a,a+1.5,G): tris(p,s&(z<level(G,m)),u,z,c+.2,.55,1.15)
        for s,u,c in both(R,Lf,m,b,G.B-.3,G): tris(p,s,u,z,c,.60,1.25,True)
    def e(p,m,x,z,G):
        n=(m<.55)&(p.nx>.45)&(z>.66)&(z<1.20); y=p.y; tris(p,n&(y<-.48),y,z,-1.10,.70,.62); tris(p,n&(y>.48),y,z,.48,.70,.62,True)
        k=(x<.30)&(p.nx<-.5)&(z>.85)&(z<1.72); tris(p,k,-y,z,-.42,.84,.84)
    return P(low=[(z1,B_)],chin=B_,rbump=B_,undercrease=True,extra=f,ends=e)
def dpmb(G): return P(low=[(.74,(216,36,28))],chin=(216,36,28),rbump=(216,36,28),led=GREEN_LED,extra=lambda p,m,x,z,R,Lf:G.HF is False and G.kind=="cw" and p.put(p.flank&(np.abs(z-G.BZ-.06)<.05)&(m>max(b for a,b in G.DR if b<G.AX[1][0])),RD))
def dpmp(G): R_=(210,30,43); return P(chin=(216,216,216),fstripe=R_,extra=lambda p,m,x,z,R,Lf:(p.put(p.flank&(z>.66)&(z<.90),t(R_)),p.put(p.flank&(z>G.GT)&(z<G.EDGE),t(R_))),cant=R_)
FAMLIV={"mhd-frydek-mistek/crossway_le_city_12m/3csadzelena":csadmetal,"dpmo/solaris_alpino_8_6/dpmobilomodrocervena":alpino,"regiojet/irizar_pb/zluta":studentagency,"regiojet/irizar_i8/zlutostribrna":zlutostribrna,"odis/magelys_pro_12_2m/bila":lambda G:P(),"odis/lions_coach_l/bila":lambda G:P(),"mhd-pribram/conecto_lf/pribramcervenocerna":pribramcon,"mhd-pribram/crossway_le_city_12m/pribramcervenocerna":pribramcw,**{f"idsjmk/{k}/borszlutomodra":borstown for k in ("citywide_lf_12m_cng","citywide_ii_lf_11_5m_cng")},**{f"idsjmk/{k}/borszlutomodra":borsjmk for k in ("crossway_le_line_12m","crossway_line_12m","interlink_ld_14_7m")},"idol/zelena":lambda G:P((60,176,60)),"idsok/irizar_i6s_15_4m/arrivamodra":arrivacoach,"idzk/crossway_le_line_13m/zelena":zelzgroup,"mhd-cesky-tesin/scania_citywide_lf_10_9m/ceskytesinbilozluta":tesinsc,"dpp/36tr/fialova":fialova,"idsok/beulas_aura/retrobuszluta":retroblue,"idsok/magelys_pro_12_8m/retrobuszluta":retroblack,"idsok/irisbus_crossway_le_12m/retrobuszluta":retrole,
  "odis/sor_cn_12/borszlutomodra":bors,"iredo/sor_cn_12/bors":bors,"praha/sor_bn_10_5/bila":whitebelt,"idzk/sor_cn_12/zelena":dukz,"mhd-znojmo/sor_bng_10_5/znojmocervena":znojmosor,"mhd-znojmo/sor_bn_9_5/znojmocervena":znojmosor,
  **{f"{k}/idsjmk":idsjmkman for k in ("brno/lions_city_nl283","idsjmk/lions_city_le_el293","idsjmk/lions_intercity_le_12","idsjmk/lions_intercity_le_12_hybrid")},"dpkv/dpkvbilomodra":dpkv,"dpo/21tr/dpomodrozluta":dpo21,"dpo/scaniaunviurbisdd/dpotyrkysova":urbis,"dpmp/citybus_12m/dpmpbilocervena":lambda G:dict(dpmp(G),chin=(24,25,27)),"regiojet/zluta":rjzluta,"dpmb/dpmbbilocervena":dpmb,"dpmp/dpmpbilocervena":dpmp,"dpmp/bila":bila,"odis/3csadbilozelena":csad3zel,"odis/bila":odisbila,"odis/transdev":transdevruh,"dpp/crossway_le_city_12m/dppcervenobila":lambda G:dppx(G,(38,87,173)),"dpp/dppcervenobila":dppx}
def paint_of(fam,liv,G):
    """the paint of a family's livery: one of its own, the operator's, the common one, a town's"""
    f=FAMLIV.get(f"{fam}/{liv}") or FAMLIV.get(f"{fam.split('/')[0]}/{liv}") or TOWN.get(liv) if liv in("pidsedocervena","pidcervenomodrobila","borszlutomodra") else FAMLIV.get(f"{fam}/{liv}") or FAMLIV.get(f"{fam.split('/')[0]}/{liv}") or REG.get(liv) or TOWN[liv]
    o=f(G)
    if fam.startswith("odis/") or liv=="3csadbilozelena": o["led"]=GREEN_LED if fam.startswith("mhd-frydek-mistek/") and "crossway" in fam else WHITE_LED                  # every photograph of a bus of the kraj (42-1003, 51-1006, 51-1108, 22-1035, 43-1106, 82-1001, 42-0008, 52-0004) shows a white display
    if f"{fam}/{liv}"=="odis/sor_icng_12/transdev": o.update(roof=t((66,70,74)),cant=t((66,70,74)),cap=(28,30,33),rtop=t((66,70,74)),pod=t(WH),chin=BLK_)      # 64-1101
    if getattr(G,"kind","")=="sc" and fam.startswith("duk/"): o["panel"]=BLK_; o["led"]=WHITE_LED                     # 528, 555: black between the lamps
    return o

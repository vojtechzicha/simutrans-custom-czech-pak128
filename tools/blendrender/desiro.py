# Siemens Desiro Classic (VT 642): Arriva vlaky, ČD, DB Regio, Die Länderbahn (trilex).
# Half a unit has x=0 at the Jakobs bogie and its cab at +x, m = metres from the coupler, 20.85 m. Doors, windows, bogies and roof
# equipment after the maker's data sheet "Dieselmechanischer Triebzug DESIRO VT 642"; nose, face, paint and roof after
# "Tanvald (IMG 20220722 175815)", "Zittau 642.037", "642DB (642 073 B W)", "(642 112 A W)", "642 013 in Praha-Libeň",
# "Elbe-Labe-Sprinter Decin" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=20.85
SEC=polysec([(1.20,.30),(1.34,.50),(1.40,.95),(1.415,1.5),(1.40,2.3),(1.33,2.95),(1.14,3.38),(.80,3.60),(0,3.70)])
NZ=[.30,.45,.80,1.20,1.60,2.05,2.50,2.90,3.20,3.45,3.60,3.70]; NB=[1.05,.72,.48,.36,.34,.46,.80,1.28,1.82,2.45,3.1,4.0]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.30),3.70)]))[0])
HI=[(5.45,6.80),(7.10,8.44)]; LO=[(12.31,13.40),(13.70,15.06),(15.36,16.70),(17.00,18.34),(18.64,19.74)]; DOOR=(10.33,11.81)
H0,H1,G0=1.95,2.95,1.28                                             # window over the cab bogie, its top, foot of the windows of the low floor
ROOFG=(138,143,148); AB=(20,136,170); AN=(54,60,68); DBR=(186,20,24); DBW=(198,200,200); DUKG=(64,152,48); SKG=(66,70,76); ORA=(222,98,22); TRG=(70,152,60)
V=dict(roof=ROOFG,hood=ROOFG,band=(50,54,60),door=(176,180,184),skirt=SKG,chin=SKG,lip=(66,70,76),logo=(196,28,32),ac=(104,109,115),mirror=BLACK,low=None,light=0,led=(214,206,70),recess=(18,19,21))
def words(p,a,z0,z1,w,col,size=.11,much=.4,sides=(1,-1)):
    for s in sides: c=-s*(L-a); p.word(p.side(s),p.seen,c-w/2,c+w/2,z0,z1,col,size=size,much=much)
def arriva(p,m):
    z=p.z; p.put(z<5,AB)
    for off,w,col in ((-.50,.44,(118,166,206)),(.04,.56,(214,218,222))): c=5.65+(z-.8)*-.30+off+.3; p.put(p.flank&(np.abs(m-c)<w/2)&(z>.62)&(z<3.35),col)
    words(p,8.6,1.28,1.74,1.3,(222,228,232)); return dict(roof=AN,hood=AN,band=AN,door=(150,156,160),skirt=(40,43,48),chin=(40,43,48),lip=(170,186,40),logo=(222,228,232),ac=(70,76,84),stripe=True)
def crystal(p,m):                                                   # 642.336: cut glass over the blue
    z=p.z; p.put(z<5,AB); q=p.flank&(z>.62)&(z<3.3); a=noise(m*1.0+z*.9,z*1.4-m*.5,.95,21); b=noise(m*1.1-z*1.0,z*1.3+m*.4,.60,22)
    p.put(q&(a>.62),(70,160,190)); p.put(q&(a>.72),(178,212,224)); p.put(q&(a>.80),(232,240,242)); p.put(q&(b>.80),(22,104,146)); p.put(q&(m<4.6)&(m>2.2),AB); words(p,4.9,1.05,1.75,1.6,(232,238,242),.14)
    return dict(roof=AN,hood=AN,band=AN,door=(206,210,212),skirt=(40,43,48),chin=(40,43,48),lip=(170,186,40),logo=(222,228,232),ac=(70,76,84))
def db(p,m): z=p.z; p.put(z<5,DBR); p.put(z<.86,DBW); words(p,7.4,1.32,1.62,1.1,(222,224,226)) if FAM!="arriva/642" else words(p,8.2,1.28,1.74,1.3,(222,224,226)); return dict(band=(66,70,76),logo=(196,28,32) if FAM!="arriva/642" else (222,224,226))
def vvo(p,m):
    z=p.z; db(p,m); p.put(p.flank&(z>3.02)&(z<3.16)&(m>3.0),(222,224,226)); p.put((z>1.14)&(z<1.48)&(m<10.3),(222,224,226)); words(p,7.4,1.10,1.90,2.0,(226,228,230),.22,.30,(-1,)); return dict(band=(66,70,76))
def duk(p,m):                                                       # 642 401, 402: green with a white sweep from the roof behind the cab to the lower front corner
    z=p.z; p.put(z<5,DUKG); p.put(z<.84,(206,210,210)); e=pchip([.80,1.2,1.8,2.5,3.3,3.7],[2.3,2.9,3.8,4.6,5.3,5.6],np.clip(z,.80,3.70)); p.put(p.flank&(np.abs(m-e)<.30+.10*(z-.8)),(210,214,214)); words(p,8.2,1.28,1.66,1.1,(224,228,228))
    return dict(roof=(160,164,166),hood=DUKG,band=(40,96,36),door=(190,194,194),low=DUKG,logo=(222,226,228))
def trilex(p,m):
    z=p.z; p.put(z<5,WHITE); p.put(z>3.02,ORA); p.put(z<1.02,ORA); e=pchip([.9,1.3,1.9,2.5,3.05],[1.9,1.55,1.75,2.35,3.3],np.clip(z,.9,3.05)); p.put((m<e+.16)&(z<3.2),ORA); q=p.flank&(m>3.2)&(m<9.6)&(np.abs(z-1.44)<.05); p.put(q,(120,126,132)); words(p,7.9,1.58,1.82,1.3,(70,76,84),.1)
    return dict(roof=(158,162,166),hood=(50,54,60),band=(74,79,86),door=ORA,skirt=(84,88,94),chin=ORA,logo=ORA,lip=ORA,pale=True)
def trilexgreen(p,m):                                               # before the redesign of 2020-23: white sides, green foot, an orange line
    z=p.z; p.put(z<5,WHITE); p.put(z<.98,TRG); p.put((z>.98)&(z<1.14),ORA); e=pchip([.9,1.3,1.9,2.5,3.05],[2.1,1.7,1.9,2.5,3.5],np.clip(z,.9,3.05)); p.put((m<e)&(z>1.14)&(z<3.1),WHITE); words(p,8.0,1.44,1.84,1.8,TRG,.13)
    return dict(roof=(158,162,166),hood=(46,49,54),band=(56,60,66),door=(206,210,212),skirt=(50,110,46),chin=TRG,logo=ORA,lip=TRG,low=None,light=.1)
LIVERIES={"arriva/642":dict(arrivamodra=arriva,crystalvalley=crystal,dbcervena=db),"ceske-drahy/642":dict(dukzelenobila=duk),"db-regio/642":dict(dbcervena=db,vvo=vvo),"die-landerbahn/642":dict(trilex=trilex,trilexzelena=trilexgreen)}[FAM]
O=dict(V); TAIL=[False]

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; yy=p.y; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m))
    hx=pchip([1.9,2.4,2.9,3.3,3.55,3.7],[.9,1.35,2.15,3.1,4.0,4.6],np.clip(z,1.9,3.7))                                          # the hood over the screen, its edge runs back into the roof
    p.put(z>3.34,O["roof"]); p.put((m<hx)&(z>2.95),O["hood"]); p.put(z<.58,O["skirt"])
    b=flank&(z>H0-.13)&(z<H1+.10)&(m>4.55)&(m<10.15); low=flank&(z>G0-.06)&(z<H1+.10)&(m>11.95)&(m<20.1); 
    st=p.c.copy(); p.put(b|low,O["band"],.35)
    if O.get("stripe"): c=5.65+(z-.8)*-.30+.34; w=b&(np.abs(m-c)<.28); p.put(w,(214,218,222)); p.put(b&(np.abs(m-c+.54)<.22),(118,166,206))
    if LIV=="crystalvalley": p.c[b|low]=p.c[b|low]*.6+st[b|low]*.4
    for s in (1,-1):
        q=p.side(s)
        cb=poly(m,z,[(2.15,H0-.10),(4.75,H0-.10),(4.75,H1+.10),(3.95,H1+.10),(3.00,2.62)]); p.put(q&cb,(40,44,50) if not O.get("pale") else (60,64,70),.3)
        p.glass(q&poly(m,z,[(2.45,H0),(3.55,H0),(3.55,2.74),(3.02,2.44)]),False,(44,54,64)); p.glass(q&rr(m,z,3.72,4.36,H0,H1-.02,.16),False,(44,54,64))
        for a,b_ in HI+[(8.76,9.28 if s==1 else 9.85)]: p.win(q,m,a,b_,H0,H1,.10,frame=.04); p.put(q&rr(m,z,a+.03,b_-.03,2.56,2.61,.01),(104,110,116),.4) if b_-a>1 else None
        for a,b_ in LO: p.win(q,m,a,b_,G0+.02,H1,.05,frame=.03)
        a,b_=DOOR; d=q&(m>a)&(m<b_)&(z>.50)&(z<3.06); p.put(d,O["door"],.35)
        for k in (0,1): c=a+(b_-a)*(k+.5)/2; p.win(q,m,c-.19,c+.19,.98,2.86,.06,frame=.03)
        p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b_)<.022)|(np.abs(m-(a+b_)/2)<.02))&(z>.5)&(z<3.06),.4); p.seam(q&(np.abs(m-4.95)<.018),.55)
        p.put(q&(z>.64)&(z<.74)&(noise(m,z,.11,11)>.68)&(m>5),(150,154,158)); v=q&(m>7.0)&(m<8.9)&(z>.34)&(z<.56); louvre(p,v,m,.10,(30,32,35),O["skirt"])
    if LIV in("dbcervena","vvo") and FAM=="db-regio/642" and not TAIL[0]: p.thin(flank&(z>H1+.12)&(z<H1+.26)&(m>5.5)&(m<8.3),YEL)
    # the face: the screen, the display glass with the lamps under it, the coupler recess
    ro=np.interp(z,[1.05,1.9,2.5,3.1],[1.00,1.14,1.20,1.10]); f=(p.nx>.02)&(m<3.6)&(ay<ro); top=f&(z>1.96)&(m<hx-.10)&(z<3.10-.30*(ay/1.15)**2); p.put(top,BLACK,.2); g=top&(ay<ro-.10)&(z>2.04)&(z<3.02-.30*(ay/1.15)**2); p.put(g,(58,70,82),.06); p.put(g&(z>2.60)&(z<2.84)&(ay<.84),(170,174,170),.25); p.put(g&(z<2.22),(40,46,54),.3)
    bot=f&(z>1.10)&(z<=1.96); p.put(bot,BLACK,.2); p.put(bot&(z>1.17)&(z<1.89)&(ay<ro-.05),(28,33,39),.08); p.put(bot&(ay<.56)&(z>1.56)&(z<1.76)&(noise(p.y,z,.06,3)>.46),O["led"]); p.put(f&(np.abs(z-1.96)<.022),(70,74,80))
    p.put(top&(np.abs(yy-.05-(z-2.0)*.55)<.024)&(z<2.72),(14,14,16))
    for Y,c1,c2,rd in ((.80,(246,240,214),(226,52,44),.105),(.54,(196,200,202),(150,154,156),.075)): D=np.hypot(ay-Y,z-1.30); p.put(f&(D<rd+.03),(52,57,63),.3); p.put(f&(D<rd),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.78,z-1.30); p.k[f&(D<.22)]=(0,0,1); p.k[(p.nx>.02)&(ay>=ro)&(ay<1.25)&(np.abs(z-1.3)<.12)&(m<1.6)]=(0,0,.5); p.put(f&rr(yy,z,-.24,.24,1.18,1.44,.03),O["logo"]) if LIV in("dbcervena","vvo") and FAM=="db-regio/642" else p.word(f,yy,-.34,.34,1.18,1.42,O["logo"],size=.07,much=.42)
    if LIV in("dbcervena","vvo") and FAM=="db-regio/642": p.put(f&(np.hypot(yy*.8,z-1.31)>.06)&(np.hypot(yy*.8,z-1.31)<.10),(226,228,230))
    n=f&(z>.98)&(z<=1.10)&(ay<.80); p.put(n,O["hood"] if O["low"] is None else O["low"]); p.put(n&(ay<.34)&(noise(p.y,z,.06,6)>.45),(222,226,228)); r=(p.nx>.02)&(ay<np.interp(z,[.55,.98],[.66,.80]))&(z>.55)&(z<=.98)&(m<2); p.put(r,O["recess"],.7); p.put((m<3.4)&(z<.55)&(p.nx>.02),O["chin"]); p.put((m<3.4)&(z<.38)&(p.nx>.15),O["lip"])
    p.weather(3.14,light=O["light"],soot=[(L-11.6,.35,1.6,.5,.35)],ends=(-1,L-4.4))
def cut(x,y,z): m=L-x; lo=np.interp(m,[0,3.0,3.25,5.85,6.1,18.3,18.55,21],[.30,.30,.92,.92,.34,.34,.92,.92]); return z<lo

def half(tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.80,2.3,.24),lambda z:(.14,.03,8,0),paint,cut); rc=O["ac"]; X=lambda m:L-m; bx=lambda a,b,*r,**k:box(L-b,L-a,*r,**k)
        for k in range(2): box(.01+.07*k,.05+.07*k,-1.28+.04*k,1.28-.04*k,.80,3.46-.04*k,(38,40,43) if k%2 else (60,62,66),.9)
        bogie(L-4.65,1.9); axle(.95); box(0,.5,-1.0,1.0,.55,.85,(30,30,31)) if not tail else None; bx(1.9,20.6,-1.15,1.15,.60,.95,(22,22,23)); bx(6.3,17.6,-1.2,1.2,.24,.46,(40,42,44),.8,.03)
        box(L-.95,L-.06,-.17,.17,.66,.86,(74,74,76),.5); box(L-.34,L-.02,-.30,.30,.58,.94,(96,97,98) if LIV!="arrivamodra" else (30,31,34),.5,.05)
        for a,b in ((5.40,8.20),(13.94,16.84)):
            bx(a,b,-1.02,1.02,3.50,3.80,rc,.5,.10); [fan(X(a+.55+.62*k),0,3.81,.42) for k in range(int((b-a-.4)/.62))]; [bx(a+.15,b-.15,s*.86-.08,s*.86+.08,3.78,3.83,tuple(int(c*.72) for c in rc),.6) for s in (-1,1)]
        for a,b in ((9.2,10.6),(18.3,19.6)): bx(a,b,-.72,.72,3.62,3.74,rc,.5,.05)
        prim("cyl",(X(11.6),.45,3.86),(.20,.20,.42),(64,62,60),.6); prim("cyl",(X(3.6),0,3.80),(.05,.05,.30),(40,44,52),.5); bx(2.55,2.85,-.14,.14,3.50,3.60,(40,42,46),.3)
    return f
if __name__=="__main__":
    run([(half(False),L,False),(half(True),L,True)],check=dict(side=(L/2,2.0,22.5),photos=[("left",(L+6.0,4.6,1.6),(L-2.6,.3,1.9),36),("front",(L+6.5,-2.6,1.7),(L-2.0,-.1,1.9),42),("roof",(L+19,12,15),(L/2+1.5,0,2),62)]))

# Stadler GTW 2/6 (1st generation): ČD 848, Arriva vlaky 848. Cab car, short power module, cab car; 38.66 m over the couplers.
# A cab car has x=0 in the middle of its joint and the cab at +x, m = metres from the coupler, 17.30 m; the module is 4.06 m.
# Doors, windows and the nose line after the maker's side drawing and "Unterwesterwaldbahn bei Girod 2020a" as measured for the
# first drawing; colours and face after "Stadler ČD 848 Olomouc hlavní nádraží", "Stadler 848 ČD, Domašov nad Bystřicí",
# "848 422 Veseli nad Moravou", "StMuUhH848" (Wikimedia Commons); Jeseníky and Konicko after ČD's side views (dopravacek.eu, 1 June 2026).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=17.30; LM=4.06
SEC=polysec([(1.38,.39),(1.48,.75),(1.50,1.25),(1.50,2.62),(1.43,3.05),(1.07,3.60),(.84,3.78),(0,3.85)])
NZ=[.39,.60,.90,1.27,1.69,2.20,2.80,3.38,3.62,3.78,3.85]; NB=[.80,.68,.60,.57,.66,.92,1.28,1.72,2.02,2.45,3.1]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.39),3.85)]))[0])
WIN=[(3.75,5.18),(5.30,6.75),(9.00,10.43),(10.56,11.99),(12.12,13.55),(13.68,15.11),(15.24,16.67)]; DOOR=(7.05,8.60); B0,B1=1.28,2.62
AB=(20,136,170); AG=(74,80,90); PINK=(204,72,98); JBL=(30,36,48); JRED=(196,40,62); W=(210,213,216); OKB=(22,52,110); OKY=(224,164,24)
V=dict(roof=NAVY,hood=NAVY,door=TBLUE,band=(22,24,28),pane=True,panel=SKY,low=WHITE,logo=(226,230,234),lip=YEL,plough=(70,74,78),cover=(150,24,26),vent=(60,64,72),light=0,pil=None)
def words(p,a,z0,z1,w,col,size=.11): 
    for s in (1,-1): c=-s*(L-a); p.word(p.side(s),p.seen,c-w/2,c+w/2,z0,z1,col,size=size)
def najbrt2(p,m,mod,tail):
    z=p.z; p.put(z<5,SKY); p.put(z>3.0,WHITE); p.put(z<B0,NAVY); p.put(z<1.10,WHITE)
    if not mod: words(p,4.9,.76,1.0,1.9,NAVY); words(p,12.6,.72,1.02,.7,(44,110,70)); words(p,14.4,.78,.98,1.1,NAVY)
    return dict(roof=NAVY,hood=NAVY,shoulder=3.16)
def arriva(p,m,mod,tail):
    z=p.z; p.put(z<5,AB); 
    if not mod: c=4.35+(z-.6)*.42; p.put(p.flank&(np.abs(m-c)<.27)&(z<3.4),W); words(p,11.6,.74,1.14,1.5,W,.13)
    return dict(roof=AB,hood=AB,door=(120,126,136),band=None,panel=AG,low=AB,cab=AG,shoulder=9,vent=(18,104,132))
def jmk(p,m,mod,tail):                                              # 848 422: pink roof and hood, black below the white band, coral doors
    z=p.z; p.put(z<5,JBL); p.put((z>B1)&(z<3.10),W); p.put((z<B0)&(z>1.06),W); p.put(z>=3.10,PINK)
    if not mod: words(p,12.6,.72,.96,1.6,W); words(p,4.6,1.10,1.24,1.4,(60,110,60)); words(p,11.4,2.76,2.98,.9,PINK)
    return dict(roof=PINK,hood=PINK,door=JRED,panel=PINK,low=JBL,logo=W,shoulder=3.10,vent=(96,102,110))
def idpk(p,m,mod,tail):
    z=p.z; p.put(z<5,PL_BLUE); p.put(z>3.02,PL_WHITE); p.put(z<.78,SKIRT)
    if not mod:
        q=p.flank&(z>.80)&(z<3.0)
        for off,col in ((0,(52,150,84)),(.22,(236,184,40)),(-.22,(222,226,230))): p.put(q&band(m,z+off*.9,[3.4,4.4,5.6,6.9],[.95,1.15,2.0,3.2],.16),col); p.put(q&band(m,z+off*.9,[10.5,12.5,15.0,17.0],[.95,1.05,1.9,3.1],.16),col)
        words(p,9.9,.90,1.14,1.5,W)
    return dict(roof=PL_WHITE,hood=PL_WHITE,door=PL_DOOR,band=(24,40,72),panel=PL_BLUE,low=PL_BLUE,shoulder=3.02,light=.2,vent=(170,174,178),pil=PL_WHITE)
def region(kind):
    """Jeseníky and Konicko: one end blue with yellow doors, the other yellow with blue doors, a landscape under the windows between the doors"""
    def f(p,m,mod,tail):
        x,z=p.x,p.z; J=kind=="J"; A,B=(OKY,OKB) if tail else (OKB,OKY)
        if mod:
            p.put(z<5,(96,150,110) if J else (22,20,20)); q=p.flank&(z>1.2)&(z<2.9)
            if J: p.put(z>2.7,(206,190,110)); p.put(q&(noise(x,z,.5,5)>.5),(150,186,150)); p.word(p.flank,x,.5,3.5,2.15,2.55,(226,226,190),size=.15)
            else: p.word(p.flank,x,.4,3.6,2.35,2.80,(222,222,216),size=.16); p.put(p.flank&(np.hypot(x-2.1,z-1.7)<.55),(200,160,110)); p.put(p.flank&(np.abs(x-2.1)<.16)&(z<2.0)&(z>1.0),(140,50,30))
        else:
            p.put(z<5,A); t=np.clip((m-8.7)/8.0,0,1)[...,None]*.85; c0=p.c.copy(); p.put(z<5,(150,160,160) if J else ((96,98,94) if not tail else (128,104,58))); p.c[:]=c0*(1-t)+p.c*t; p.skin=p.c.copy()
            q=p.flank&(m>8.75)&(z<1.52); cols=(((92,140,48),(40,84,34),(190,200,190)) if not tail else ((176,186,190),(104,120,110),(70,90,60))) if J else (((104,120,70),(52,60,34),(170,176,170)) if not tail else ((120,84,40),(56,40,24),(190,150,90)))
            p.put(q,cols[0]); p.put(q&(z<.95+.35*noise(m,0*z,1.3,9)),cols[1]); p.put(q&(noise(m,z*1.5,.28,11)>.66),cols[2])
        p.put(p.flank&(z<.60)&(z>.44),(206,210,212) if mod else (A if 0 else (190,196,198))) if mod else None
        if not mod: words(p,3.9,.84,1.10,1.5,W)
        return dict(roof=A if not mod else ((170,164,110) if J else (30,30,32)),hood=A,door=B,panel=A,low=A,shoulder=9,band=None if 0 else (26,28,34),vent=(60,70,80) if not mod else ((120,140,120) if J else (44,44,46)))
    return f
LIVERIES=dict(najbrt2=najbrt2,arrivamodra=arriva,jihomoravskykraj=jmk,plzenskykraj=idpk,jeseniky=region("J"),konicko=region("K"))
O=dict(V); TAIL=[False]

def glassband(p,m,a,b):
    """the black band of the windows"""
    if O["band"]: p.put(p.flank&(p.z>B0)&(p.z<B1)&(m>a)&(m<b),O["band"],.3)
def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m,False,TAIL[0])); flank=p.flank; f=(p.nx>.28)&(m<3.3); yy=p.y; cab=m<3.3
    if O["shoulder"]<5: p.put(z>O["shoulder"],O["roof"])
    else: p.put(z>3.5,O["roof"])
    if hasattr(p,"skin"): p.c[z>3.5]=p.skin[z>3.5]
    if LIV=="najbrt2": p.put(cab&(z>B0)&(z<3.02),SKY); p.put((m<3.0)&(z>3.24),NAVY)
    if LIV=="jihomoravskykraj": e=pchip([1.0,1.28,2.0,2.62,3.1],[.9,1.35,1.75,2.25,3.1],np.clip(z,1.0,3.1)); p.put((m<e)&(z>1.06),PINK)
    if LIV=="plzenskykraj": e=pchip([1.28,2.0,2.62,3.1],[1.1,1.6,2.15,3.0],np.clip(z,1.28,3.1)); p.put((m<e)&(z>1.75)&(p.nx<.80),PL_WHITE)
    glassband(p,m,3.45,17.1)
    for s in (1,-1):
        q=p.side(s); None if O["band"] else (p.put(q&(z>B0)&(z<B1)&(((m>3.70)&(m<6.80))|((m>8.95)&(m<16.72))),(22,24,28),.3),p.put(q&(z>B0-.10)&(z<B1+.04)&(m>1.30)&(m<3.60)&(m>1.30+.72*np.clip(z-1.2,0,2)),O["cab"]))
        for a,b in WIN: p.win(q,m,a+.03,b-.03,B0+.08,B1-.08,.03,frame=0)
        c=poly(m,z,[(1.20,B0),(3.42,B0),(3.42,B1),(2.45,B1),(1.72,2.02)]); p.put(q&c,(20,22,26),.2); i=poly(m,z,[(1.50,B0+.16),(3.32,B0+.16),(3.32,B1-.09),(2.50,B1-.09),(1.86,2.02)]); p.glass(q&i,False,(52,62,72)); p.put(q&(np.abs(m-2.62)<.03)&i,(18,20,23))
        a,b=DOOR; d=q&(m>a)&(m<b)&(z>.50)&(z<2.76); p.put(d,O["door"],.35)
        for k in (0,1): c_=a+(b-a)*(k+.5)/2; p.win(q,m,c_-.23,c_+.23,1.02,2.56,.05,frame=.03)
        p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b)<.022)|(np.abs(m-(a+b)/2)<.02))&(z>.5)&(z<2.76),.4); p.put(q&(np.abs(m-(a+b)/2-.06)<.045)&(z>1.5)&(z<1.63),(90,190,90))
        p.seam(q&(np.abs(m-3.47)<.016),.55); p.put(q&(z>.46)&(z<.55)&(noise(m,z,.11,11)>.68),(140,146,152))
    # the face: a screen that runs into the roof, lamps in the panel under it
    hw=np.interp(z,[1.80,2.6,3.5],[1.08,1.06,.98]); ws=(m<3.3)&(p.nx>.05)&(z>1.80)&(z<3.52)&(ay<hw); p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>1.88)&(z<3.02); p.put(g,(58,70,82),.06); p.put(g&(z>2.48)&(z<2.98)&(ay<.9),(160,164,160),.25); p.put(g&(z<2.34)&(z>2.06)&(ay<.72),(100,122,146),.3); p.put(g&(z<=2.06),(58,62,68),.4)
    p.put(ws&(ay<.66)&(z>3.10)&(z<3.34),(28,24,24),.2); p.put(ws&(ay<.52)&(z>3.14)&(z<3.30)&(noise(p.y,z,.06,3)>.46),(232,98,40)); p.put(ws&(np.abs(yy-.05-(z-1.85)*.42)<.024)&(z<2.75),(16,16,18))
    b=f&(z>1.24)&(z<1.79)&(ay<1.30); p.put(b,O["panel"],.35); p.put(f&(z<1.24)&(z>.42),O["low"])
    if LIV=="najbrt2": p.put(f&(z<1.24)&(z>1.10),NAVY)
    r=f&(ay<.56)&(z>.62)&(z<1.22); p.put(r,(18,19,21),.7)
    for Y,c1,c2 in ((.62,(246,240,214),(206,206,202)),(.92,(204,206,204),(226,52,44))): D=np.hypot(ay-Y,z-1.50); p.put(f&(D<.115),(28,30,34),.3); p.put(f&(D<.085),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.80,z-1.50); p.k[f&(D<.21)]=(0,0,1); p.k[(p.nx>.06)&(p.nx<=.28)&(np.abs(z-1.5)<.13)&(m<2)]=(0,0,.5); p.put(f&rr(yy,z,-.28,.28,1.34,1.60,.08)&(noise(p.y,z,.085,5)>.30),O["logo"])
    if LIV in("najbrt2","jeseniky","konicko"): p.word((z>3.2)&(z<3.6)&(m<2.6),yy,-1.20,-.80,3.24,3.50,(224,228,230),size=.1)
    p.weather(3.16,light=O["light"],soot=[(2.5,0,2.0,.7,.30)],ends=(-1,L-3.0))
def module(p):
    x,z=p.x,p.z; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,x,True,False)); p.put(z>min(O["shoulder"],3.5),O["roof"]); q=p.flank
    if O["band"] and LIV not in("jeseniky","konicko"): p.put(q&(z>B0)&(z<B1),O["band"],.35)
    louvre(p,q&(x>2.55)&(x<3.55)&(z>1.25)&(z<2.95),z,.11,tuple(int(c*.45) for c in O["vent"]),O["vent"]); louvre(p,(z>3.18)&(z<3.52)&(x>.5)&(x<3.5),x,.12,tuple(int(c*.5) for c in O["vent"]),O["vent"]); p.seam(q&((np.abs(x-1.3)<.018)|(np.abs(x-2.4)<.018)),.5)
    p.weather(3.16,light=O["light"],soot=[(2.0,0,1.3,.8,.55)])
def cut(x,y,z): m=L-x; return z<np.interp(m,[0,3.1,3.3,5.6,5.8,20],[.39,.39,.78,.78,.42,.42])
def bellows(x0,x1,n=3):
    for k in range(n): a=x0+(x1-x0)*k/n; box(a,a+(x1-x0)/n*.6,-1.36+.04*(k%2),1.36-.04*(k%2),.62,3.52-.04*(k%2),(36,38,41) if k%2 else (62,64,68),.9)

def cabcar(tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.62,2.5,.18),lambda z:(.15,.03,8,0),paint,cut); roof=O["roof"]; rc=tuple(int(min(255,c*1.1)) for c in roof)
        bellows(0,.15,2); box(.10,.16,-1.4,1.4,.6,3.5,(38,40,44),.8); bogie(L-4.30,2.1); plough(L-.62,1,O["plough"],O["lip"],wt=1.15,wb=1.05,top=.44,bottom=.20,lean=0,depth=1.0,slope=0,edge=.28)
        box(L-.95,L-.10,-.20,.20,.84,1.06,(70,70,72),.5); box(L-.42,L-.02,-.34,.34,.72,1.16,O["cover"],.5,.07); box(1.0,L-1.6,-1.2,1.2,.50,.9,(22,22,23)); box(1.2,10.6,-1.25,1.25,.30,.52,(34,35,36),.8,.03)
        for a,b in ((6.4,8.4),(12.2,14.2)): box(L-b,L-a,-.80,.80,3.74,3.96,rc,.5,.07); [box(L-b+.3+.5*k,L-b+.6+.5*k,-.55,.55,3.955,3.975,tuple(int(c*.5) for c in rc),.7) for k in range(3)]
        prim("cyl",(L-3.6,.4,3.98),(.05,.05,.34),(50,60,90),.5); box(L-4.9,L-4.3,-.3,.3,3.82,3.92,rc,.5,.02)
    return f
def power():
    O.clear(); O.update(V); hull(SEC,lambda z:(LM-.15,.03,8,0),lambda z:(.15,.03,8,0),module,lambda x,y,z:z<.60); bellows(0,.15,2); bellows(LM-.15,LM,2); O_=O["roof"]; rc=tuple(int(min(255,c*1.1)) for c in O_)
    bogie(LM/2,2.0); box(.3,LM-.3,-1.1,1.1,.55,.95,(24,24,24)); box(.45,1.9,-.85,.85,3.76,3.98,rc,.5,.06); [fan(x,0,3.99,.5) for x in (.85,1.5)]; prim("cyl",(2.45,.4,3.98),(.26,.26,.34),(92,86,78),.5); prim("cyl",(2.45,-.4,3.98),(.26,.26,.34),(92,86,78),.5); box(2.8,3.6,-.7,.7,3.78,3.94,rc,.5,.05)
if __name__=="__main__":
    run([(cabcar(False),L,False),(power,LM,False),(cabcar(True),L,True)],check=dict(side=(L/2,2.0,19),photos=[("front",(L+6.3,-4.4,1.7),(L-2.4,-.3,2.0),38),("left",(L+6.3,4.4,1.7),(L-2.4,.3,2.0),38),("roof",(L+18,12,15),(L/2+1.5,0,2),62)]))

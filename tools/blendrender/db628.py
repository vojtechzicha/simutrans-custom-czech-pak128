# DB class 628.2 + 928.2: Arriva vlaky and GW Train Regio 845 + 945, RegioJet 628.2.
# A car has x=0 at the joint and its cab at +x; m = metres from the buffers of its cab, 22.7 m. Side layout measured on the
# broadside photograph of 945.205 at Kačice for the first drawing, checked on "Arriva 845 301 Decin hln"; face after
# "845.114-7 Návarov" and "České Budějovice station 2024 5", roof after "Praha-Strašnice zastávka, vlak Arriva, z lávky (01)".
# Paints, lettering and the skirts of the cab end read again on 2 January 2027: "Arriva 845 301 Decin hln", "První klimatizovaná jednotka 845 u Arrivy", "Arriva 845 317 Nova Hut",
# "13.05.18 Leopoldov 845101", "Praha-Hostivař, Sp 1515 Arriva (04)"; "Station Most 2024 1", "Station Plasy 2024 4", "Chomutov město, koleje (005)"; "REGIOJET 628 307 Uporiny",
# "RJ 628 304 Decin hln", "628 302 Usti", "Bratislava hlavná stanica november 2019a". Not seen: 845.118 without stripes, the red units with Arriva's stickers.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=22.7; N=.58
SEC=section([(.60,1.36),(.94,1.39),(1.3,1.42),(2.5,1.42),(3.30,1.37)],4.02,2.6)
NZ=[.60,.94,1.25,1.55,1.75,2.05,3.30,3.55,3.75,3.90,3.98,4.02]; NB=[.16,.12,.04,0,.05,.13,.60,.72,.95,1.30,1.70,2.3]
def nose(z): return N+float(np.interp(z,NZ,NB))
WIN=[(6.70+1.72*k,7.90+1.72*k) for k in range(8)]; VEST=(3.75,4.90); DOOR=(1.90,2.82); IN=(20.55,21.45)
AB=(24,130,164); AN=(54,60,68); MASK_=(86,92,104); LM=(170,186,40); PALE=(104,160,206); TQ=(0,104,116); CRM=(206,204,184); DBR=(186,20,24); DBG=(168,172,174); DBM=(84,88,92)
GWG=(20,98,58); GWL=(70,156,62); GWO=(216,82,22); DUKG=(64,152,48); RJY=(226,172,16); RJG=(58,62,68); DUKL=(196,204,202)
V=dict(roof=(150,154,154),dome=None,face=None,box=None,ring=None,sign=None,onepane=False,mask=MASK_,low=None,door=AN,lip=LM,ac=0,band=None,wfr=(40,42,46),logo=(228,232,234),house=(28,29,32),light=.10,soot=.45,plough=(44,46,50),shoulder=None)
def nf(z): return N+np.interp(z,NZ,NB)
def skirt(x,y,z): m=L-x; return z<np.interp(m,[0,3.2,3.55,40],[.61,.61,.94,.94])
def stripe(p,m,off,w,col): c=4.60+(p.z-.95)*.46+off; p.put(p.flank&(np.abs(m-c)<w/2)&(p.z<3.55),col)
def sides(p,m):
    """each side: mask, metres from left to right as it is seen, at(a, b) = where a span given in m begins there, left = the cab stands at the left"""
    for s in (1,-1): yield p.side(s),(m if s>0 else -m),(lambda a,b,s=s:a if s>0 else -b),s>0
ACY=(24,108,120)
def arr(p,q,u,z,a,z0,k,col):
    """Arriva since 2018: the A of strokes, the name, the small line under it"""
    c,d=u-a-.18*k,z-z0; p.put(q&(d>-.02*k)&(d<.34*k)&(np.abs(np.abs(c)-(.34*k-d)*.50)<.030*k),col); p.put(q&(np.abs(d-.10*k-np.abs(c)*.35)<.028*k)&(np.abs(c)<.20*k),col)
    MK.text(p,q,u,z,a+.45*k,z0+.06*k,.26*k,"arriva",col,width=1.0*k,bold=.018*k); p.word(q,u,a+.75*k,a+1.45*k,z0-.10*k,z0-.02*k,col,size=.045*k,much=.45)
def arrold(p,q,u,z,a,z0,k,ring,col):
    """Arriva until 2018: the turning ring, ARRIVA leaning"""
    D=np.hypot(u-a-.17*k,z-z0-.14*k); p.put(q&(np.abs(D-.14*k)<.030*k),ring); p.put(q&(np.abs((u-a-.17*k)-(z-z0-.14*k)*.9)<.030*k)&(D<.13*k),ring); MK.text(p,q,u,z,a+.42*k,z0,.27*k,"ARRIVA",col,width=1.05*k,slant=.22,bold=.03*k); p.word(q,u,a+.75*k,a+1.4*k,z0-.13*k,z0-.05*k,col,size=.045*k,much=.45)
def rjs(p,q,u,z,a,z0,w,blue=(44,56,130),red=(196,34,34)):
    """|| REGIOJET, w long"""
    h=w/5.6; [p.put(q&(z>z0)&(z<z0+h)&(np.abs(u-a-x-(z-z0)*.2)<h*.12),red) for x in (h*.15,h*.55)]; MK.text(p,q,u,z,a+h*1.1,z0,h,"REGIO",red,width=w*.50,slant=.15,bold=.045*h/.3); MK.text(p,q,u,z,a+h*1.1+w*.52,z0,h,"JET",blue,width=w*.27,slant=.15,bold=.045*h/.3)
def second(p,m,col,c=5.35,z1=2.95,door=False):
    """the 2 with small signs, beside the first window or on the lower half of the door"""
    z=p.z
    for q,u,at,left in sides(p,m):
        a=at(c-.1,c+.1)+.1
        if door: p.put(q&(np.abs(u-a)<.24)&(np.abs(z-1.36)<.22)&~((np.abs(u-a)<.215)&(np.abs(z-1.36)<.195)),col); MK.digit(p,q,u,z,a,2,col,1.23,1.49); [p.put(q&(np.abs(u-a-X)<.03)&(np.abs(z-h)<.05),col) for X in (-.17,.17) for h in (1.28,1.44)]
        else: MK.digit(p,q,u,z,a,2,col,z1-.30,z1); [p.put(q&(np.abs(u-a)<.10)&(np.abs(z-z1+.42+.16*k)<.05),col) for k in range(2)]
def esko(p,q,u,z,c,zc):
    a,b=u-c,z-zc; p.put(q&(np.hypot(a,b)<.20),(28,92,170)); p.put(q&(np.hypot(a,b)<.14)&((np.abs(b)<.028)|(np.abs(np.abs(b)-.10)<.028)|((a<0)&(b>0)|(a>0)&(b<0))&(np.abs(np.abs(a)-.09)<.028)),(232,236,240))
def arriva(p,m):
    z=p.z; p.put(z<5,AB); p.put(p.flank&(z>1.90)&(z<3.10)&(m>2.9)&(m<22.3),AN); stripe(p,m,-.52,.54,PALE); stripe(p,m,.04,.66,(222,226,228))
    for q,u,at,left in sides(p,m): arr(p,q,u,z,at(10.0,11.5),1.34,1.05,(226,231,234)); esko(p,q,u,z,at(6.1,6.1),2.62)
    return dict(ac=1,low=AB,face="arriva",sign=(226,230,234),onepane=True)
def arriva_plain(p,m):
    p.put(p.z<5,AB)
    for q,u,at,left in sides(p,m): arr(p,q,u,p.z,at(10.0,11.5),1.34,1.05,(226,231,234))
    return dict(mask=AB,door=AB,ac=1,low=AB,face="arriva",sign=(226,230,234),onepane=True)
def limetka(p,m):                                                   # turquoise; a cream sweep from the roof over the first window down under the door, lime in front of it, lime doors
    z=p.z; p.put(z<5,TQ); e=np.interp(z,[.60,.72,1.0,1.45,2.0,2.6,3.3,4.0],[.2,1.0,1.9,2.95,3.75,4.2,4.6,4.9]); p.put(m<e,CRM); i=np.interp(z,[1.08,1.15,1.3,1.7,2.0,3.0,3.4,4.0],[.3,.72,.98,1.28,1.42,1.62,1.76,1.95]); p.put((m<i)&(z>1.10),LM)
    f=(p.nx>.30)&(m<2.9); p.put(f&(z>1.12),LM); W_=(216,224,222)
    for q,u,at,left in sides(p,m): arrold(p,q,u,z,at(13.9,15.5),1.50,1.1,W_,W_)
    second(p,m,(206,216,214)); return dict(dome=(56,58,66),mask=(44,48,56),door=LM,logo=(30,34,36),low=LM,face="arrold")
def dbr(p,m):
    z=p.z; p.put(z<5,DBR); p.put(z<1.22,DBG); p.put((z>3.34),DBG); p.put((z>3.34)&(m<2.95),DBR)
    for q,u,at,left in sides(p,m): dbsign(p,q,u,z,at(11.5,12.1),1.40,.44)
    second(p,m,(226,226,222)); return dict(mask=DBM,door=DBG,logo=DBR,low=DBR,lip=(60,62,64),face="db")
def dbsign(p,q,u,z,a,z0,h):
    """DB: red letters in a red frame on white"""
    w=h*1.42; b=q&(u>a)&(u<a+w)&(z>z0)&(z<z0+h); p.put(b,(228,229,228)); p.put(b&~((u>a+.10*h)&(u<a+w-.10*h)&(z>z0+.10*h)&(z<z0+.90*h)),(204,24,30)); MK.text(p,b,u,z,a+.24*h,z0+.22*h,h*.56,"DB",(204,24,30),width=.94*h,bold=.05*h)
def gwsides(p,m,body,band,cab):
    """GW Train: the cab in one colour, a band of another round it, the same as a quarter of a circle at the joint"""
    z=p.z; x=p.x; p.put(z<5,body); Z=[.6,1.22,1.27,1.36,1.5,1.7,2.0,2.6,3.3,4.0]; e=np.interp(z,Z,[-1,-1,.8,1.7,2.9,3.7,4.6,5.7,6.3,6.6]); d=np.interp(z,Z,[-1,-1,-1,-1,-1,2.6,4.1,4.9,5.1,5.3]); p.put((m<e),band); p.put((m<d)|(z>1.62)&(m<1.9),cab)
    p.put(np.hypot(x/3.9,(3.4-np.minimum(z,3.4))/2.05)<1,band); p.put(np.hypot(x/2.35,(3.4-np.minimum(z,3.4))/1.45)<1,cab)
    W_=(228,232,230); h=.74
    for q,u,at,left in sides(p,m): a=at(8.75,14.2); MK.text(p,q,u,z,a,1.20,h*.86,"GW",W_,width=1.45,slant=.2,bold=.10); MK.text(p,q,u,z,a+1.62,1.20,h,"TRAIN",W_,width=3.55,slant=.2,bold=.10); MK.text(p,q,u,z,a,1.06,.08,"www.gwtrain.cz",W_,width=1.0)
    second(p,m,W_,5.25)
def gwtr(p,m): gwsides(p,m,GWO,GWL,GWG); return dict(mask=GWG,door=GWO,low=GWL,lip=(70,72,74),roof=(150,156,154),face="gw",box=GWO,wfr=(40,42,46))
def duk_gw(p,m): gwsides(p,m,DUKG,GWG,GWO); return dict(mask=GWO,door=DUKG,low=GWG,lip=(70,72,74),ac=2,roof=(160,164,162),face="gw",box=DUKG)
def rjk(p,m,body,foot,door):
    """RegioJet: a dark window band that runs on round the cab, a silver frame round the mask, the yellow beam of the lamps that sweeps up to the door under the cab window"""
    z=p.z; p.put(z<5,body); p.put(p.flank&(z>1.88)&(z<3.20)&(m<22.3),RJB); p.put(p.flank&(z<1.06),foot); c=p.flank&(m<1.92); p.put(c&(z>1.0)&(z<1.9),body); g=np.interp(m,[.5,.72,.95,1.2,1.5,1.8,1.95],[1.10,1.12,1.20,1.38,1.60,1.74,1.78]); t=np.interp(m,[.5,.9,1.2,1.5,1.9],[1.56,1.58,1.64,1.74,1.88]); y=(m<1.95)&(z>g)&(z<t); p.put(y&(p.ay<1.5),RJY); p.put((m<1.92)&(z>=t)&(z<3.20)&p.flank,RJB)
    sl=(m<nf(z)+.30)&(z>1.60)&(z<3.95); p.put(sl,(196,200,204)); p.put((m<1.92)&(z<1.06),foot); W_=(226,230,232)
    for q,u,at,left in sides(p,m):
        a=at(5.02,6.62); D=(np.abs(u-a-.22)*1.45+np.abs(z-2.52))<.34; body!=RJY and [p.put(q&D&w,c_) for w,c_ in (((z>2.66),(60,150,70)),((z<2.38),(190,50,50)),((np.abs(z-2.52)<=.14)&(u<a+.2),(60,120,180)),((np.abs(z-2.52)<=.14)&(u>=a+.2),(230,170,40)))]
        if body!=RJY: [MK.text(p,q,u,z,a+.56,2.68-.17*k,.13,t_,W_,width=w_) for k,(t_,w_) in enumerate((("DOPRAVA",.72),("ÚSTECKÉHO",.90),("KRAJE",.50)))]
        if left: rjs(p,q,u,z,at(16.1,18.5),1.34,2.35)
        p.put(q&(np.abs(m-6.35)<.10)&(z>1.12)&(z<1.86),(62,66,72))
    return dict(mask=(44,47,54),door=door,low=RJY,lip=(70,72,74),logo=(190,36,44),face="rj",dome=(54,57,63) if body!=RJY else (150,154,156),box=foot,ring=(196,200,202))
RJB=(48,50,54)
def rj_duk(p,m): return rjk(p,m,(96,164,66),(84,88,94),RJY)
def rj(p,m): return rjk(p,m,RJY,(140,142,142),(122,124,126))
LIVERIES={"arriva/845":dict(arrivamodra=arriva,arrivamodrabezpruhu=arriva_plain,tyrkysovokremova=limetka,dbcervena=dbr),"gw-train-regio/845":dict(oranzovozelena=gwtr,dukzelenooranzova=duk_gw),"regiojet/628_2":dict(dukzelenozluta=rj_duk,regiojetzluta=rj)}[FAM]
O=dict(V); TAIL=[False]

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m)); cab=m<2.9; f=(p.nx>.30)&(m<2.9); yy=p.y
    p.put((z>3.34)&(ay<1.0)&(m>2.95),O["roof"]); O["dome"] and p.put((z>3.34)&(m<nf(np.minimum(z,3.98))+.35)&(ay<1.22),O["dome"]); O["face"]=="rj" and p.put((z>3.34)&(ay<1.0)&(m<2.96)&(m>=nf(np.minimum(z,3.98))+.35),O["roof"])
    for s in (1,-1):
        q=p.side(s); fr=O["wfr"]
        def win(a,b,bar=True): p.win(q,m,a,b,2.04,3.02,.09,frame=.05,fcol=fr); p.put(q&rr(m,z,a+.03,b-.03,2.68,2.73,.01),(120,124,128),.4) if bar else None
        for a,b in WIN: win(a,b)
        win(*VEST)
        for a,b in (DOOR,)+((IN,) if s==1 else ()):
            d=q&(m>a)&(m<b)&(z>.60)&(z<3.20); p.put(d,O["door"],.4); p.win(q,m,a+.20,b-.20,2.0,3.02,.08,frame=.03); (not O["onepane"] or a>9) and p.win(q,m,a+.22,b-.22,1.12,1.72,.06,frame=.03); p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b)<.022))&(z<3.2),.4)
        if s==-1: p.win(q,m,20.9,21.35,2.04,3.02,.08,frame=.05,fcol=fr,lit=True)
        p.win(q,m,1.05,1.70,2.05,3.10,.14,frame=.05,fcol=BLACK,lit=False)
        g=q&(z>3.20)&(z<3.25)&(m<3.3)&(m>.9); p.put(g,(40,42,46)); p.put(q&(z>.98)&(z<1.07)&(noise(m,z,.11,11)>.70),(128,134,138)); p.seam(q&(np.abs(m-3.1)<.016),.7)
    O["sign"] and second(p,m,O["sign"],(DOOR[0]+DOOR[1])/2,door=True)
    # the face: a mask with the windscreen over a beam with the lamps
    p.put(f&(z>1.62)&(z<3.44)&(ay<1.33),O["mask"]); 
    if O["low"]: p.put(f&(z<1.60)&(z>(1.20 if O["face"] in("arrold","rj","gw") else .6)),O["low"]); p.put(f&(z<1.08)&(ay<1.02),(34,35,38))
    if O["face"]=="rj": p.put(f&(z>1.60)&(z<1.72),(196,200,204)); p.put(f&(z>1.60)&(ay>1.30),(196,200,204))
    p.seam(f&(np.abs(z-1.60)<.018),.6); hw=np.interp(z,[2.06,3.28],[1.24,1.17]); rad=.13; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(2.06+rad-z,z-3.28+rad),0); ws=f&(z>2.06)&(z<3.28)&(cx*cx+cz*cz<rad*rad); p.put(ws,BLACK,.25)
    g=ws&(ay<hw-.07)&(z>2.13)&(z<3.21); p.put(g,(60,72,84),.06); p.put(g&(z>2.72)&(z<3.02),(176,182,186),.25); p.put(g&(z>3.02),(26,28,32),.2); p.put(g&(z>3.05)&(z<3.17)&(ay<.55)&(noise(p.y,z,.06,3)>.46),(232,150,40)); p.put(g&(ay<.02),(30,32,36)); p.put(g&(z<2.32),(50,56,62),.4)
    for s in (-1,1): p.put(ws&(np.abs(yy-s*.62-(z-2.1)*.35*s)<.02)&(z<2.72),(18,18,20))
    D=np.hypot(ay,z-1.87); p.put(f&(D<.13),(28,29,32),.3); p.put(f&(D<.09),(232,230,214) if not TAIL[0] else (150,150,146),.1); p.put(f&(np.hypot(np.abs(yy-.92)-.11,z-1.74)<.07),(30,32,36)); MK.text(p,f,yy,z,-1.18,1.72,.12,{"arriva/845":"845 103-1","gw-train-regio/845":"845 411-8"}.get(FAM,"628 302-1"),(222,226,228),width=.66,bold=.01)
    for Y,c1,c2 in ((.76,(246,240,214),(226,52,44)),(1.03,(200,200,194),(200,200,194))) if O["face"] not in("gw","rj") else ((.90,(246,240,214),(226,52,44)),): D=np.hypot(ay-Y,z-1.38); p.put(f&(D<.125),O["ring"] or (24,25,28),.3); p.put(f&(D<.09),c2 if TAIL[0] else c1,.1)
    k=O["face"]; k=="arriva" and arr(p,f,yy,z,-.50,1.28,.68,(226,231,234)); k=="arrold" and arrold(p,f,yy,z,-.50,1.30,.66,ACY,(30,34,38)); k=="rj" and rjs(p,f,yy,z,-.60,1.28,1.22); k=="db" and dbsign(p,f,yy,z,-.22,1.24,.30)
    if k=="gw": MK.text(p,f,yy,z,-.56,1.30,.20,"GW",(226,230,228),width=.32,slant=.2,bold=.02); MK.text(p,f,yy,z,-.18,1.30,.23,"TRAIN",(226,230,228),width=.72,slant=.2,bold=.02)
    D=np.hypot(ay-.86,z-1.38); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.08)&(p.nx<=.30)&(np.abs(z-1.38)<.12)&(m<2)]=(0,0,.5)
    r=(z>3.50)&(m>2.95); p.c[r&(np.abs(np.mod(x,.22)-.11)<.04)]*=.80; p.c[r&(np.abs(ay-.34)<.03)]*=.75                       # ribs across, a smooth strip in the middle
    p.weather(3.40,light=O["light"],soot=[(L-13.5,.3,1.8,.6,O["soot"]),(L-8.5,-.2,2.2,.6,O["soot"]*.6)],ends=(0,L-2.6))

def make(motor=True,tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.34,2.7,.14),lambda z:(.28,.04,8,0),paint,skirt); roof=O["roof"]; rc=tuple(int(min(255,c*1.12)) for c in roof); X=lambda m:L-m; bx=lambda a,b,*r,**k:box(L-b,L-a,*r,**k)
        buffers(L,1,z=1.05,y=.875,rect=True,col=(48,49,52),reach=N-.06); hook(L-.08,1,1.0); plough(L-N-.10,1,O["plough"],O["lip"],wt=1.28,wb=1.0,top=.94,bottom=.24,depth=.9,edge=.36); hoses(L-N-.04,1)
        if O["box"]: [box(L-N-.02,L-.18,y_*.875-.20,y_*.875+.20,.86,1.18,O["box"],.5,.03) for y_ in (-1,1)]
        bogie(L-3.8,1.9); bogie(L-18.9,1.9); bx(.8,1.6,-1.2,1.2,.7,.98,(30,30,31)); bx(3.0,22.2,-1.15,1.15,.74,1.0,(22,22,22))
        for k in range(4): box(.02+.065*k,.055+.065*k,-.95-.03*(k%2),.95+.03*(k%2),1.0,3.36+.03*(k%2),(40,42,45) if k%2 else (62,64,68),.9)
        for a,b,h in ((6.2,8.0,.42),(8.3,10.6,.34),(10.9,12.2,.46),(12.5,14.6,.36),(14.9,16.4,.44)) if motor else ((7.0,8.4,.5),(10.0,12.4,.46),(13.2,14.4,.5)): bx(a,b,-1.28,1.28,h,1.0,(54,53,51),.8,.04)
        for a in np.arange(4.3,21.5,2.15): prim("cyl",(X(a),0,4.05),(.36,.36,.10),rc,.5)
        if motor: prim("cyl",(X(13.4),.42,4.08),(.24,.24,.24),(90,82,74),.6); bx(12.3,13.0,-.5,.2,3.98,4.12,rc,.5,.03)
        if O["ac"]:
            bx(2.25,3.55,-.62,.62,3.90,4.16,(176,180,182) if LIV!="arrivamodra" else (150,160,168),.5,.06); bx(8.8,11.6,-.78,.78,3.96,4.24,(176,180,182),.5,.06)
            for a in (9.3,10.0,10.7): fan(X(a),0,4.25,.42)
            if O["ac"]==2: bx(15.6,18.0,-.78,.78,3.96,4.24,(196,200,200),.5,.06); [fan(X(a),0,4.25,.42) for a in (16.1,16.8,17.5)]
        for s in (-1,1): box(L-1.25,L-1.15,s*1.56-.08,s*1.56+.08,2.2,2.6,(24,25,28),.5,.03)
        prim("cyl",(X(2.4),.5,4.05),(.05,.05,.35),(40,70,130),.5)
    return f
if __name__=="__main__":
    rows=[(make(),L,False),(make(False,True),L,True)]+([(make(True,True),L,True)] if FAM=="gw-train-regio/845" else [])
    run(rows,check=dict(side=(L/2,2.0,24),photos=[("front",(L+6.5,4.6,1.7),(L-2.4,.2,2.1),40),("roof",(L+21,13,18),(L/2+1.5,0,2),62)]))

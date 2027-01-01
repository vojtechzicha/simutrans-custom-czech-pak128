# DB class 628.2 + 928.2: Arriva vlaky and GW Train Regio 845 + 945, RegioJet 628.2.
# A car has x=0 at the joint and its cab at +x; m = metres from the buffers of its cab, 22.7 m. Side layout measured on the
# broadside photograph of 945.205 at Kačice for the first drawing, checked on "Arriva 845 301 Decin hln"; face after
# "845.114-7 Návarov" and "České Budějovice station 2024 5", roof after "Praha-Strašnice zastávka, vlak Arriva, z lávky (01)".
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=22.7; N=.58
SEC=section([(.94,1.38),(1.3,1.42),(2.5,1.42),(3.30,1.37)],4.02,2.6)
NZ=[.94,1.25,1.55,1.75,2.05,3.30,3.55,3.75,3.90,3.98,4.02]; NB=[.12,.04,0,.05,.13,.60,.72,.95,1.30,1.70,2.3]
def nose(z): return N+float(np.interp(z,NZ,NB))
WIN=[(6.70+1.72*k,7.90+1.72*k) for k in range(8)]; VEST=(3.75,4.90); DOOR=(1.90,2.82); IN=(20.55,21.45)
AB=(24,130,164); AN=(54,60,68); MASK_=(86,92,104); LM=(170,186,40); PALE=(104,160,206); TQ=(0,112,112); CRM=(206,204,184); DBR=(186,20,24); DBG=(168,172,174); DBM=(84,88,92)
GWG=(20,98,58); GWL=(70,156,62); GWO=(216,82,22); DUKG=(64,152,48); RJY=(226,172,16); RJG=(58,62,68); DUKL=(196,204,202)
V=dict(roof=(150,154,154),cabroof=None,mask=MASK_,low=None,door=AN,lip=LM,ac=0,band=None,wfr=(40,42,46),logo=(228,232,234),house=(28,29,32),light=.10,soot=.45,plough=(44,46,50),shoulder=None)
def stripe(p,m,off,w,col): c=4.60+(p.z-.95)*.46+off; p.put(p.flank&(np.abs(m-c)<w/2)&(p.z<3.55),col)
def word(p,a,z0,z1,w,col,size=.13,much=.40):
    for s in (1,-1): c=-s*(L-a); p.word(p.side(s),p.seen,c-w/2,c+w/2,z0,z1,col,size=size,much=much)
def arriva(p,m):
    p.put(p.z<5,AB); p.put(p.flank&(p.z>1.90)&(p.z<3.10)&(m>2.9)&(m<22.3),AN); stripe(p,m,-.52,.50,PALE); stripe(p,m,.04,.62,(214,218,222)); word(p,12.6,1.20,1.62,1.9,(222,228,232)); word(p,1.4,1.34,1.62,.5,(222,228,232))
    return dict(shoulder=AB,cabroof=AB,ac=1)
def arriva_plain(p,m): p.put(p.z<5,AB); word(p,12.6,1.20,1.62,1.9,(222,228,232)); return dict(shoulder=AB,cabroof=AB,mask=AB,door=AB,ac=1)
def limetka(p,m):                                                   # 845 104, 845 101: turquoise, lime cab, a cream sweep behind the door, black mask
    z=p.z; p.put(z<5,TQ); e=3.10+.55*np.clip((z-1.4)/1.8,0,1)**1.5; p.put((m<e+.55),CRM); p.put((m<e-.55)|((~p.flank)&(m<3)),LM); word(p,11.8,1.24,1.66,1.9,(222,226,220)); return dict(shoulder=CRM,cabroof=(54,60,70),mask=(38,42,48),door=(206,204,184),logo=(30,34,36),low=LM)
def dbr(p,m): z=p.z; p.put(z<5,DBR); p.put(z<1.22,DBG); p.put((z>3.34),DBG); word(p,11.8,1.40,1.66,.5,(226,228,228)); return dict(shoulder=DBG,cabroof=DBR,mask=DBM,door=DBG,logo=DBR,low=DBR,lip=(60,62,64))
def gwtr(p,m):                                                      # 845 411 Most, 845 412 České Budějovice: dark green cab, a lime edge, orange from the lower corner back
    z=p.z; p.put(z<5,GWO); b=1.55+.95*np.clip((m-1.2)/2.2,0,1.6)**1.3; p.put((z>b-.42)&(m<5.6),GWL); p.put((z>b)&(m<5.6)&(m<2.5+(3.9-z)*-1.2+1.9),GWG); f=(~p.flank)&(m<3); p.put(f&(z>1.22),GWL); p.put(f&(z>1.62),GWG); word(p,12.2,1.14,1.72,4.4,(226,230,228),size=.22,much=.34)
    r=p.flank&(m>21.0-(3.3-z)*.5); p.put(r&(z>1.3),GWG); return dict(shoulder=None,cabroof=GWG,mask=GWG,door=GWO,low=GWL,lip=(70,72,74),house=(26,27,30),roof=(146,150,148))
def duk_gw(p,m):                                                    # 845 407-410, 845 404: the other way round for the Ústecký kraj
    z=p.z; p.put(z<5,DUKG); b=1.35+1.0*np.clip((m-1.2)/2.4,0,1.6)**1.3; p.put((z>b-.40)&(m<5.4),GWG); p.put((z>b)&(m<4.6),GWO); f=(~p.flank)&(m<3); p.put(f,GWO); p.put(f&(z<1.30),GWG); r=p.flank&(m>20.8-(3.3-z)*.5); p.put(r,GWG); p.put(r&(m>21.3-(3.3-z)*.5),GWO); word(p,12.2,1.14,1.66,3.6,(226,230,228),size=.2,much=.36)
    return dict(shoulder=DUKG,cabroof=GWO,mask=GWO,door=GWO,low=GWO,lip=YEL,ac=2,roof=(160,164,162))
def rj_duk(p,m):                                                    # 628 302 Ústí 2021, 628 307 Úpořiny: green, dark window band, yellow round the cab, dark mask over a yellow beam
    z=p.z; p.put(z<5,DUKG); p.put(p.flank&(z>3.10)&(z<3.40),(104,172,62)); p.put(p.flank&(z>1.90)&(z<3.12)&(m<22.3),RJG); p.put(p.flank&(z<1.06),(62,66,70)); e=3.0+.45*np.clip((z-1.2)/2,0,1); p.put((m<e+.24)&p.flank,(214,218,216)); p.put((m<e)|((~p.flank)&(m<3)),RJY)
    word(p,12.0,1.28,1.66,2.4,(200,40,44),size=.14); word(p,5.6,2.3,2.7,.9,(226,230,228)); return dict(shoulder=None,cabroof=RJY,mask=(46,50,56),door=RJY,low=RJY,lip=(70,72,74),logo=(190,36,44))
def rj(p,m): z=p.z; p.put(z<5,RJY); p.put(p.flank&(z>1.90)&(z<3.12)&(m>2.95),RJG); word(p,12.0,1.20,1.66,3.0,(60,62,66),size=.16); return dict(shoulder=RJY,cabroof=RJY,mask=RJG,door=RJY,low=RJY,lip=(70,72,74),logo=(40,44,48),ac=1)
LIVERIES={"arriva/845":dict(arrivamodra=arriva,arrivamodrabezpruhu=arriva_plain,tyrkysovokremova=limetka,dbcervena=dbr),"gw-train-regio/845":dict(oranzovozelena=gwtr,dukzelenooranzova=duk_gw),"regiojet/628_2":dict(dukzelenozluta=rj_duk,regiojetzluta=rj)}[FAM]
O=dict(V); TAIL=[False]

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m)); cab=m<2.9; f=(p.nx>.30)&(m<2.9); yy=p.y
    sh=O["shoulder"]; p.put(z>3.34,sh or O["roof"]); p.put((z>3.34)&(ay<1.04),O["roof"]); p.put((z>3.42)&(m<2.95),O["cabroof"]); p.put((z>3.34)&(m<2.95)&(m<2.95),O["cabroof"])
    for s in (1,-1):
        q=p.side(s); fr=O["wfr"]
        def win(a,b,bar=True): p.win(q,m,a,b,2.04,3.02,.09,frame=.05,fcol=fr); p.put(q&rr(m,z,a+.03,b-.03,2.68,2.73,.01),(120,124,128),.4) if bar else None
        for a,b in WIN: win(a,b)
        win(*VEST)
        for a,b in (DOOR,)+((IN,) if s==1 else ()):
            d=q&(m>a)&(m<b)&(z>.94)&(z<3.20); p.put(d,O["door"],.4); p.win(q,m,a+.20,b-.20,2.0,3.02,.08,frame=.03); p.win(q,m,a+.22,b-.22,1.12,1.72,.06,frame=.03); p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b)<.022))&(z<3.2),.4)
        if s==-1: p.win(q,m,20.9,21.35,2.04,3.02,.08,frame=.05,fcol=fr,lit=True)
        p.win(q,m,1.05,1.70,2.05,3.10,.14,frame=.05,fcol=BLACK,lit=False)
        g=q&(z>3.20)&(z<3.25)&(m<3.3)&(m>.9); p.put(g,(40,42,46)); p.put(q&(z>.98)&(z<1.07)&(noise(m,z,.11,11)>.66),(206,210,212)); p.seam(q&(np.abs(m-3.1)<.016),.7)
    # the face: a mask with the windscreen over a beam with the lamps
    p.put(f&(z>1.62)&(z<3.44)&(ay<1.33),O["mask"]); 
    if O["low"]: p.put(f&(z<1.60)&(z>.94),O["low"])
    p.seam(f&(np.abs(z-1.60)<.018),.6); hw=np.interp(z,[2.06,3.28],[1.24,1.17]); rad=.13; cx=np.maximum(ay-(hw-rad),0); cz=np.maximum(np.maximum(2.06+rad-z,z-3.28+rad),0); ws=f&(z>2.06)&(z<3.28)&(cx*cx+cz*cz<rad*rad); p.put(ws,BLACK,.25)
    g=ws&(ay<hw-.07)&(z>2.13)&(z<3.21); p.put(g,(60,72,84),.06); p.put(g&(z>2.72)&(z<3.02),(176,182,186),.25); p.put(g&(z>3.02),(26,28,32),.2); p.put(g&(z>3.05)&(z<3.17)&(ay<.55)&(noise(p.y,z,.06,3)>.46),(232,150,40)); p.put(g&(ay<.02),(30,32,36)); p.put(g&(z<2.32),(50,56,62),.4)
    for s in (-1,1): p.put(ws&(np.abs(yy-s*.62-(z-2.1)*.35*s)<.02)&(z<2.72),(18,18,20))
    D=np.hypot(ay,z-1.87); p.put(f&(D<.13),(28,29,32),.3); p.put(f&(D<.09),(232,230,214) if not TAIL[0] else (150,150,146),.1); p.put(f&(np.hypot(np.abs(yy-.92)-.11,z-1.74)<.07),(30,32,36)); p.put(f&(yy<-.42)&(yy>-1.12)&(np.abs(z-1.76)<.055)&(noise(p.y,z,.06,6)>.42),(222,226,228) if sum(O["mask"])<420 else (44,48,56))
    for Y,c1,c2 in ((.76,(246,240,214),(226,52,44)),(1.03,(200,200,194),(200,200,194))): D=np.hypot(ay-Y,z-1.38); p.put(f&(D<.125),(24,25,28),.3); p.put(f&(D<.09),c2 if TAIL[0] else c1,.1)
    p.word(f,yy,-.46,.46,1.26,1.50,O["logo"],size=.085,much=.38); D=np.hypot(ay-.86,z-1.38); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.08)&(p.nx<=.30)&(np.abs(z-1.38)<.12)&(m<2)]=(0,0,.5)
    r=(z>3.50)&(m>2.95); p.c[r&(np.abs(np.mod(x,.22)-.11)<.04)]*=.80; p.c[r&(np.abs(ay-.34)<.03)]*=.75                       # ribs across, a smooth strip in the middle
    p.weather(3.40,light=O["light"],soot=[(L-13.5,.3,1.8,.6,O["soot"]),(L-8.5,-.2,2.2,.6,O["soot"]*.6)],ends=(0,L-2.6))

def make(motor=True,tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.34,2.7,.14),lambda z:(.28,.04,8,0),paint,None); roof=O["roof"]; rc=tuple(int(min(255,c*1.12)) for c in roof); X=lambda m:L-m; bx=lambda a,b,*r,**k:box(L-b,L-a,*r,**k)
        buffers(L,1,z=1.05,y=.875,rect=True,col=(48,49,52),reach=N-.06); hook(L-.08,1,1.0); plough(L-N-.10,1,O["plough"],O["lip"],wt=1.28,wb=1.0,top=.94,bottom=.24,depth=.9,edge=.36); hoses(L-N-.04,1)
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

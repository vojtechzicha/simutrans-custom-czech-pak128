# The oldest trams: the horse cars of Prague (Brill 1875, Ringhoffer 1876 and the open summer car of 1885) and Brno (1869) with their horses, the two electric cars of
# František Křižík (1891), the Ringhoffer two-axle car of 1908-1925 and the "Trabuko" with its trailer. Drawn after "Muzeum MHD, tramvaj 275", "Tram vůz 240 1",
# "J36 499 Triebwagen 2222", "J36 454 Triebwagen 88", "J36 453 Pferdebahnsommerwagen", "Horse tram Prague 2015 Stromovka 01", "Horse-drawn tram in Prague, 1875",
# "Brno, 140 let MHD (42)", "150 let MHD Brno 20190831 123427 130" (Wikimedia Commons). Lengths are estimated against the horses, doors and the gauge in them.
# No photograph was found of Křižík's cars and the Trabuko: they keep the shape and colours of their earlier drawings.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); GOLD=(206,170,84); WOOD=(150,98,48); IRON=(44,42,40)
def flat(x): return lambda z:(x,.03,6,0)
def block(x0,x1,w,z0,z1,paint,front=None,rear=None,name="b",lean=0): hull(polysec([(w-lean,z0),(w,z0+.25),(w,z1-.02),(w-.03,z1),(0,z1+.001)]),front or flat(x1),rear or (lambda z:(x0,.03,6,0)),paint,None,dx=.03,m=50,name=name)
def axles(L,wb,d=.78,frame=IRON,w=.86):
    for s in (-1,1):
        for x in (L/2-wb/2,L/2+wb/2): prim("cyl",(x,s*.76,d/2),(d,d,.10),(96,90,84),.5,axis="y"); prim("cyl",(x,s*.82,d/2),(d*.62,d*.62,.05),(62,58,55),.6,axis="y"); box(x-.14,x+.14,s*w-.08,s*w+.08,d/2-.10,d/2+.16,frame,.8)
        box(L/2-wb/2-.45,L/2+wb/2+.45,s*w-.05,s*w+.05,.56,.68,frame,.85)
    box(L/2-wb/2-.3,L/2+wb/2+.3,-.62,.62,.40,.70,(30,29,28),.95)
def arch(x0,x1,w,z,col,h=.34,edge=None,ex=3.0,depth=.55):
    """the roof, a flat arch with rounded ends"""
    def paint(p): p.put(p.z>0,col); edge and p.put(p.z<z+.075,edge); p.c[np.abs(np.mod(p.x,1.05)-.5)<.014]*=.90; p.weather(z+.05,dirt=.3,light=.06,ends=None) if False else None
    hull(polysec([(w-.04,z),(w,z+.03),(w-.02,z+.08),(w*.80,z+h*.62),(w*.45,z+h*.92),(0,z+h)]),lambda q:(x1,depth,ex,0),lambda q:(x0,depth,ex,0),paint,None,dx=.05,m=40,name="roof")
def person(x,y,z,i):
    c=((52,60,84),(120,52,44),(70,74,70),(168,160,146),(44,44,48),(96,74,52),(140,120,64))[i%7]; prim("cyl",(x,y,z+.28),(.36,.36,.58),c,.9); prim("cyl",(x,y,z+.70),(.21,.21,.24),(206,166,136),.7); i%3!=1 and prim("cyl",(x,y,z+.84),(.30,.30,.07),(40,38,38),.9)
def coup(L,z=.52):
    for x,e in ((L-.20,1),(.20,-1)): box(min(x,x+e*.34),max(x,x+e*.34),-.06,.06,z-.05,z+.05,IRON,.7); prim("cyl",(x+e*.34,0,z),(.20,.20,.08),(70,66,62),.6,axis="x")
# ---------------------------------------------------------------- horses
def horse(x,y,col,dark,step=0):
    def paint(p): p.put(p.z>0,col,.75); p.c[:]*=(.86+.20*np.clip((p.z-.95)/.6,0,1))[:,None] if p.c.ndim==2 else 1; p.put(np.abs(p.x-x-.42)<.045,(40,32,28)); p.put((np.abs(p.x-x+.10)<.030),(40,32,28))
    hull(polysec([(0,.93),(.17,.96),(.27,1.08),(.30,1.26),(.25,1.45),(.14,1.56),(0,1.58)]),lambda z:(x+.82-.30*((z-1.28)/.33)**2,.45,2.0,0),lambda z:(x-.82+.26*((z-1.30)/.33)**2,.40,2.0,0),paint,None,dx=.04,m=24,name="horse")
    rod((x+.58,y,1.36),(x+1.00,y,1.98),0.310,col); rod((x+.60,y,1.56),(x+.96,y,2.10),0.140,dark); rod((x+.98,y,2.00),(x+1.34,y,1.72),0.196,col); prim("box",(x+1.33,y,1.72),(.12,.14,.14),dark,.8); [rod((x+.97,y+s*.06,2.08),(x+.98,y+s*.07,2.20),0.056,dark) for s in (-1,1)]
    for i,(dx,s) in enumerate(((.55,1),(.55,-1),(-.58,1),(-.58,-1))): q=(.14,-.10,-.12,.13)[(i+step)%4]; rod((x+dx,y+s*.15,1.10),(x+dx+q*.5,y+s*.15,.56),0.156,col); rod((x+dx+q*.5,y+s*.15,.56),(x+dx+q*.25-.02,y+s*.15,.10),0.100,dark if i%2 else col); prim("box",(x+dx+q*.25,y+s*.15,.05),(.15,.12,.10),(40,34,30),.9)
    rod((x-.78,y,1.44),(x-.95,y,1.10),0.110,dark); rod((x-.95,y,1.10),(x-.93,y,.66),0.100,dark)
    for s in (-1,1): rod((x+.44,y+s*.30,1.20),(x-1.25,y+s*.26,.98),.022,(52,40,32))
def shifted(f,y):
    """hull() stands on the middle line, so a horse beside it is built there and moved"""
    import bpy
    before=set(bpy.data.objects); f(); 
    for o in set(bpy.data.objects)-before: o.location.y+=y
BAY,BLACK,GREY,CHEST=((124,74,42),(44,32,26)),((54,46,44),(28,25,25)),((196,192,186),(120,116,112)),((150,88,46),(70,42,28))
def team(L,rows):
    def make():
        for j,r in enumerate(rows):
            x=L-1.45-j*2.35
            for (c,d),y in zip(r,((0,) if len(r)==1 else (.44,-.44))): shifted(lambda:horse(x,0,c,d,j+(y>0)),y)
            if len(r)==2: rod((x+.9,0,1.05),(0,0,.80),.040,WOOD)
    return make,L,False
# ---------------------------------------------------------------- cars with open platforms
def horsecar(L,side,low,roofc,wins,line=GOLD,frame=WOOD,top=(236,226,196),w=1.02,pl=1.05,wb=1.75,pole=False,num=None,clere=True,lit=True):
    def make():
        X0,X1=.28,L-.28; a,b=X0+pl,X1-pl; axles(L,wb); box(X0+.08,X1-.08,-w+.06,w-.06,.64,.76,IRON,.9); coup(L)
        def saloon(p):
            z=p.z; m=p.x-a; l=b-a; f=p.flank; p.put(z>0,side); p.put(z<1.06,low); line and p.put(f&((np.abs(z-1.09)<.014)|(np.abs(z-1.60)<.014)),line); p.put(z>1.66,top if top else side); u=(l-.24)/wins
            for i in range(wins):
                for s in (1,-1): p.win(p.side(s),m,.12+i*u+.06,.12+(i+1)*u-.06,1.74,2.36,.05,frame=.045,fcol=frame,lit=lit)
            e=(np.abs(p.nx)>.5); p.put(e&(z>.8),WOOD); p.put(e&(z>1.55)&(z<2.30)&(p.ay>.10)&(p.ay<.78),(34,36,40),.3); p.weather(2.6,dirt=.5,light=.05,ends=None) if False else None
        block(a,b,w,.72,2.52,saloon,name="saloon",lean=.05)
        for e in (1,-1):
            def dash(p):
                z=p.z; p.put(z>0,side); line and p.put((np.abs(z-.86)<.014)|(np.abs(z-1.52)<.014),line); num and p.word(p.nx*e>.5,p.y*e,-.16,.16,1.08,1.34,line or (230,220,190),size=.07)
            x=X1 if e>0 else X0; hull(polysec([(w-.06,.72),(w-.04,1.58),(w-.07,1.60)]),(lambda z:(X1,.42,3.2,0)) if e>0 else (lambda z:(X0+.46,.03,6,0)),(lambda z:(X1-.46,.03,6,0)) if e>0 else (lambda z:(X0,.42,3.2,0)),dash,None,dx=.03,m=40,name="dash")
            for s in (-1,1): rod((x-e*.16,s*(w-.16),1.55),(x-e*.16,s*(w-.16),2.55),.050,IRON); box(min(x-e*.55,x-e*1.0),max(x-e*.55,x-e*1.0),s*w-.10,s*w+.10,.38,.44,IRON,.9)
            rod((x-e*.34,.30,1.0),(x-e*.34,.30,1.72),.025,(96,90,70)); prim("cyl",(x-e*.34,.30,1.74),(.34,.34,.05),(120,100,60),.5)
        arch(X0-.02,X1+.02,w+.10,2.52,roofc,edge=side if roofc!=side else None)
        clere and box(a+.25,b-.25,-.46,.46,2.78,3.00,tuple(int(c*.93) for c in roofc),.8,.05)
        prim("cyl",(X1-.18,0,2.96),(.26,.26,.20),(60,58,54),.6,axis="x")
        if pole: mast(L)
    return make,L,False
def mast(L,z=2.95): x=L*.50; prim("cyl",(x,0,z+.14),(.24,.24,.30),(70,68,66),.6); e=.45; rod((x,0,z+.25),(e,0,TWIRE),.055,(88,86,84)); prim("cyl",(e,0,TWIRE),(.15,.15,.10),(60,62,64),.5,axis="y")
def opencar(L,side,roofc,bays,line=GOLD,post=None,w=1.04,pl=.95,wb=1.9,pole=False,people=False,valance=None):
    def make():
        X0,X1=.28,L-.28; a,b=X0+pl,X1-pl; post_=post or side; axles(L,wb); box(X0+.08,X1-.08,-w+.05,w-.05,.64,.76,IRON,.9); coup(L); u=(b-a)/bays
        for s in (-1,1):
            box(a,b,s*w-.035,s*w+.035,.74,1.28,side,.5); line and [box(a+.06,b-.06,s*(w+.038)-.006,s*(w+.038)+.006,q-.012,q+.012,line,.4) for q in (.82,1.20)]; box(X0+.5,X1-.5,s*(w+.14)-.10,s*(w+.14)+.10,.40,.46,IRON,.9)
            for i in range(bays+1): rod((a+i*u,s*w,.76),(a+i*u,s*w,2.50),.055,post_)
        for i in range(bays):
            x=a+(i+.5)*u; box(x-.20,x+.20,-w+.12,w-.12,1.10,1.18,WOOD,.7); box(x-.03,x+.03,-w+.12,w-.12,1.18,1.68,WOOD,.7)
            if people: [person(x+(.14 if j%2 else -.14),y,1.18,i*3+j) for j,y in enumerate((-.72,-.24,.24,.72)) if (i*5+j*3)%7!=3]
        for e in (1,-1):
            def dash(p): z=p.z; p.put(z>0,side); line and p.put((np.abs(z-.86)<.014)|(np.abs(z-1.46)<.014),line); line and p.word(p.nx*e>.5,p.y*e,-.16,.16,1.04,1.28,line,size=.07)
            x=X1 if e>0 else X0; hull(polysec([(w-.06,.72),(w-.04,1.52),(w-.07,1.54)]),(lambda z:(X1,.30,4.0,0)) if e>0 else (lambda z:(X0+.34,.03,6,0)),(lambda z:(X1-.34,.03,6,0)) if e>0 else (lambda z:(X0,.30,4.0,0)),dash,None,dx=.03,m=40,name="dash")
            for s in (-1,1): rod((x-e*.10,s*(w-.10),1.50),(x-e*.10,s*(w-.10),2.55),.055,post_)
            if valance: box(min(x,x-e*.05),max(x,x-e*.05),-w+.05,w-.05,2.44,2.66,valance,.7)
            people and person(x-e*.55,-.3*e,.95,3 if e>0 else 1)
        arch(X0-.06,X1+.06,w+.10,2.50,roofc,h=.30,edge=post_ if valance is None else valance,ex=5.0,depth=.20); prim("cyl",(X1-.16,0,2.92),(.28,.28,.22),(52,50,48),.6,axis="x")
        if pole: mast(L,2.78)
    return make,L,False
# ---------------------------------------------------------------- the electric cars of Ringhoffer
def motor(lit):
    L=9.6; X0,X1=.35,L-.35; w=1.10; pl=1.55; RD,CR=(188,30,32),(228,218,188)
    def make():
        a,b=X0+pl,X1-pl; axles(L,3.0,.80,w=.92); box(X0+.3,X1-.3,-w+.06,w-.06,.70,.82,IRON,.9); coup(L,.56); [box(x-.05,x+.05,-.95,.95,.14,.30,(66,62,58),.9) for x in (X0+.25,X1-.25)]
        def paint(p):
            z,ay=p.z,p.ay; f=p.flank; m=X1-p.x; ne=np.minimum(m,X1-X0-m); p.put(z>0,RD); p.put(z>1.74,CR); p.put(f&(ne>pl)&(z<1.10),CR); p.put(z<.88,(34,32,31)); p.put((np.abs(z-1.70)<.016)|(np.abs(z-(1.13))<.014)&((ne>pl)|~f),GOLD); n=5; l=X1-X0-2*pl; u=(l-.10)/n
            for i in range(n):
                for s in (1,-1): p.win(p.side(s),m,pl+.05+i*u+.07,pl+.05+(i+1)*u-.07,1.84,2.52,.05,frame=.05,fcol=WOOD,lit=lit)
            for e in (1,-1):                                               # the platform: a doorway with a wooden gate, then the glazed front
                d=m if e>0 else X1-X0-m; q=f&(d>.78)&(d<1.48); p.put(q&(z>.90)&(z<2.54),(38,32,28),.8); p.put(q&(z>.90)&(z<1.52),(112,70,36),.6); p.put(f&(np.abs(d-.76)<.03)|f&(np.abs(d-1.50)<.03),CR)
                g=(d<.74); v=(z>1.84)&(z<2.52); c=g&v&~((np.abs(ay-.42)<.055)|(np.abs(ay-.95)<.045)&(d<.5)); p.put(g&(z>1.78)&(z<2.58),WOOD); p.glass(c,lit and e<0)
                k=(p.nx*e>.3)&(z<1.74)&(z>1.0)&(d<.8); p.word(k,p.y*e,-.26,.26,1.50,1.66,GOLD,size=.06) if e>0 else None
                if e>0: p.put(k&(np.hypot(p.y,z-1.30)<.17),(176,178,176),.2); light(p,1,k,np.hypot(p.y,z-1.30),.13)
                else: light(p,-1,k,np.hypot(ay-.72,z-1.18),.08); tcorner(p,-1,-1,d+.35,1.18,.6,1.1)
            p.weather(2.6,dirt=.6,light=.05,ends=(1.2,L-1.2))
        hull(polysec([(w-.10,.74),(w-.02,1.02),(w,1.25),(w,2.60),(w-.03,2.66),(0,2.661)]),lambda z:(X1,.62,2.7,0),lambda z:(X0,.62,2.7,0),paint,None,dx=.03,m=70)
        arch(X0-.06,X1+.06,w+.06,2.66,(206,206,198),h=.30,edge=CR,ex=2.7,depth=.66); box(X0+1.9,X1-1.9,-.50,.50,2.88,3.10,(190,190,182),.8,.05)
        for s in (-1,1): box(X0+1.7,X1-1.7,s*.98-.03,s*.98+.03,2.74,2.98,(232,214,150),.6)
        box(X1-.62,X1-.28,-.17,.17,2.92,3.26,(26,27,29),.5,.02); mast(L,3.05)
        for s in (-1,1): [rod((x,s*(w+.02),.95),(x,s*(w+.02),2.45),.020,(120,104,60)) for x in (X1-.78,X1-1.50,X0+.78,X0+1.50)]; [box(x-.30,x+.30,s*(w+.06)-.12,s*(w+.06)+.12,.38,.44,IRON,.9) for x in (X1-1.14,X0+1.14)]
    return make,L,False
def trabuko(trailer):
    L=12.1; X0,X1=.35,L-.35; w=1.13; RD,CR=(112,22,26),(226,212,172)
    def make():
        axles(L,3.6,.80,w=.94); box(X0+.5,X1-.5,-w+.08,w-.08,.62,.76,IRON,.9); coup(L,.56)
        def paint(p):
            z,ay=p.z,p.ay; f=p.flank; m=X1-p.x; B_=X1-X0; p.put(z>0,RD); p.put(z>1.68,CR); p.put(z>2.56,(164,166,164)); p.put(z<.72,(40,34,32)); p.put(np.abs(z-1.68)<.02,(60,30,28)); n=10; u=(B_-2.5)/n
            for i in range(n):
                for s in (1,-1): p.win(p.side(s),m,1.25+i*u+.10,1.25+(i+1)*u-.10,1.80,2.46,.06,frame=.03,fcol=(96,70,44),lit=True)
            for s in (1,-1):
                for x in (1.30,B_-2.20): q=p.side(s)&(m>x)&(m<x+.90); p.seam(q&((np.abs(m-x)<.02)|(np.abs(m-x-.90)<.02)|(np.abs(m-x-.45)<.014))&(z>.74)&(z<2.52),.45)
            for e in (1,-1):
                d=m if e>0 else B_-m; c=(d<.95)&(z>1.80)&(z<2.44)&~((np.abs(ay-.50)<.05)|(np.abs(ay-.98)<.04)); p.glass(c,e<0); k=(p.nx*e>.3)&(z<1.6)&(d<.8)
                if e>0: p.put(k&(np.abs(p.y)<.34)&(z>2.5),RD); p.put(k&(np.hypot(p.y,z-1.22)<.17),(176,178,176),.2); light(p,1,k,np.hypot(p.y,z-1.22),.13)
                else: light(p,-1,k,np.hypot(ay-.74,z-1.10),.08); tcorner(p,-1,-1,d+.35,1.10,.6,1.1)
            p.weather(2.6,dirt=.5,light=.05,ends=(1.2,L-1.2))
        hull(polysec([(w-.08,.64),(w-.01,.95),(w,1.25),(w-.01,2.10),(w-.06,2.52),(w-.16,2.70),(w*.55,2.90),(0,2.96)]),lambda z:(X1-.24*max(0,z-1.7),1.15,2.3,.05),lambda z:(X0+.24*max(0,z-1.7),1.15,2.3,.05),paint,None,dx=.03,m=70)
        block(X0+1.9,X1-1.9,.52,2.84,3.06,lambda p:p.put(p.z>0,(150,152,150)),name="clere")
        if not trailer: [box(x-.35,x+.35,-.30,.30,3.06,3.20,(120,122,120),.8,.03) for x in (X1-3.0,X1-4.1)]; mast(L,3.05)
    return make,L,False
GR,BL,DG=(66,110,44),(44,96,158),(36,58,42)
TEAMS=[team(2.6,[(BAY,)]),team(2.6,[(BAY,BLACK)]),team(4.9,[(BAY,BLACK),(BLACK,GREY)])]
R_={"dpp/ringhoffer":lambda:[motor(True)],"dpp/trabuko":lambda:[trabuko(False),trabuko(True)],
 "dpp/krizik_1891":lambda:[opencar(7.4,(84,122,44),(186,188,186),6,line=None,post=(70,112,40),pole=True),horsecar(5.8,(84,122,44),(228,216,170),(160,162,162),5,line=None,pole=True,top=(176,118,60),clere=False,lit=False),opencar(7.4,(84,122,44),(186,188,186),6,line=None,post=(70,112,40),pole=True,people=True),horsecar(5.8,(84,122,44),(228,216,170),(160,162,162),5,line=None,pole=True,top=(176,118,60),clere=False)],
 "dpp/konka":lambda:TEAMS+[horsecar(6.3,BL,(222,214,186),(158,160,162),4,num="6",lit=False),horsecar(6.3,GR,(226,214,172),(164,166,166),3,num="2",lit=False),opencar(6.6,DG,(206,206,198),5,post=(44,62,46),valance=(224,230,220)),opencar(6.6,DG,(206,206,198),5,post=(44,62,46),valance=(224,230,220),people=True),horsecar(6.3,BL,(222,214,186),(158,160,162),4,num="6"),horsecar(6.3,GR,(226,214,172),(164,166,166),3,num="2")],
 "dpmb/konka":lambda:TEAMS+[horsecar(6.5,(34,70,150),(34,70,150),(232,222,188),4,num="6",top=(206,170,112))]}[FAM]()
if __name__=="__main__": go(R_)

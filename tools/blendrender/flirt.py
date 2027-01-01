# Leo Express 480, Stadler FLIRT, 90.18 m: cab cars 21.09 m from the coupler to the middle of the joint, three cars of 16.0 m, Jakobs bogies.
# A cab car has x=0 at the joint and its cab at +x, m = metres from the coupler; a middle car runs from its rear joint to its front one.
# Windows, doors and the nose line after Stadler's data sheet FREx0711e (as measured for the first drawing); face, paint and roof after
# "480 001 Cerhenice 1, 2", "InnoTrans 2012 (8018510664)", "Vlak Leo Express v aktuálním brandu 2" (side on), "480 003 CZ-LE
# Ostrava-Svinov - Polanka nad Odrou", "Vlak Leo Express s novým logem" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=21.09; LM=16.0; G=.34
SEC=polysec([(1.36,.53),(1.42,.85),(1.44,1.3),(1.44,2.70),(1.40,3.15),(1.28,3.50),(1.08,3.82),(.92,3.98),(.6,4.04),(0,4.06)])
NZ=[.53,.90,1.45,1.90,2.27,2.70,3.05,3.50,3.84,3.98,4.06]; NX=[20.22,20.36,20.40,20.28,20.08,19.84,19.64,19.28,18.90,18.50,17.6]
def nose(z): return float(pchip(NZ,NX,np.array([min(max(z,.53),4.06)]))[0])
WIN=[(5.89,7.36,1.80),(7.69,9.15,1.80),(11.58,13.04,1.57),(13.37,14.83,1.57),(15.18,16.64,1.57),(16.97,18.42,1.57),(18.76,20.22,1.57)]; DOOR=(10.12,11.19)
MID={"2":[(.82,2.28),(2.61,4.07),(4.43,5.89),(6.25,7.71),(7.97,9.43,1),(11.96,13.42),(13.75,15.21)],"3":[(1.0+1.79*i,2.46+1.79*i) for i in range(8)],"4":[(.82,2.29),(2.6,4.08),(6.59,8.05),(8.38,9.84),(10.17,11.63),(11.95,13.41),(13.76,15.22)]}
MDOOR={"2":(10.5,11.58),"3":None,"4":(4.44,5.51)}
BK=(30,32,36); GOLD=(186,154,104); OR=(232,124,30); W_=(222,224,226); BEIGE=(190,178,148); DECK=(112,115,117)
V=dict(cernozlata=dict(hood=GOLD,door=None,edge=(96,99,104),ring=W_,lip=YEL,lid=BEIGE),cerna=dict(hood=None,door=None,edge=OR,ring=None,lip=(44,46,50),lid=(150,152,154)),cernooranzova=dict(hood=OR,door=OR,edge=None,ring=W_,lip=(226,160,30),lid=BEIGE))[LIV]
S=dict(car="A",tail=False)
def text(p,x,a,b,z0,z1,col,size=.11,much=.42,lead=()):
    """lettering between x = a and b that reads from left to right on both sides; lead = [(from, to, z0, z1, colour)] pieces measured from its left end"""
    for s in (1,-1):
        q=p.side(s); u=(b-x) if s>0 else (x-a); p.put(q&(u>0)&(u<b-a)&(p.z>z0)&(p.z<z1)&(noise(u,p.z,size,9)>much),col) if col else None
        for c,d,e,f,k in lead: p.put(q&(u>c)&(u<d)&(p.z>e)&(p.z<f)&(noise(u,p.z,size*1.4,5)>.34),k)
def dots(p,x,a,b,L_):
    for s in (1,-1):
        u=(b-x) if s>0 else (x-a)
        for cu,cz,r,k in L_: p.put(p.side(s)&(np.hypot(u-cu,p.z-cz)<r),k)
def door(p,x,a,b):
    z=p.z; f=p.flank&(x>a)&(x<b)&(z>.80)&(z<3.03); c=(a+b)/2; w=.13 if LIV=="cerna" else .05
    if V["door"]: p.put(f,V["door"],.35)
    if V["edge"]: p.put(f&((x<a+w)|(x>b-w)|(z>3.03-w)),V["edge"])
    p.win(p.flank,x,c-.24,c+.24,1.60,2.58,.10,frame=.04,fcol=(14,15,17)); p.seam(p.flank&((np.abs(x-a)<.02)|(np.abs(x-b)<.02))&(z>.8)&(z<3.03),.5); p.put(f&(z>.86)&(z<1.20),W_ if LIV=="cernozlata" else (V["door"] or BK))
def band(p,x,m=None):
    """the gold band with its white line; on a cab car it sweeps down to a point behind the cab"""
    z=p.z; f=p.flank
    if m is None: p.put(f&(z>2.96)&(z<3.32),GOLD); p.thin(f&(z>2.82)&(z<2.96),W_); return
    s=np.clip((9.4-m)/6.4,0,1); top=3.32-1.72*s**2.1; t=.36*(1-s)+.05; q=f&(m>3.0); p.put(q&(z<top)&(z>top-t),GOLD); p.thin(q&(z<top-t)&(z>top-t-.13*(1-.5*s)),W_)
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; car=S["car"]; cab=car=="E"; f=p.flank; p.put(z>0,BK,.30); p.put((z>3.985)&(ay<.88),DECK,.6); m=L-x if cab else LM-x
    if cab: p.put(f&rr(m,z,4.16,5.20,1.32,2.38,.06),(38,41,46),.4) if LIV!="cernooranzova" else None
    if LIV=="cernozlata": band(p,x,m if cab else None)
    if cab:
        for a,b,z0 in WIN: p.win(f,m,a+.04,b-.04,z0,2.59,.12,frame=.04,fcol=(14,15,17),vent=.0)
        door(p,x,L-DOOR[1],L-DOOR[0])
        if LIV=="cernozlata": text(p,x,L-8.0,L-3.9,1.05,1.40,None,lead=[(0,1.55,1.02,1.80,W_),(1.65,4.1,1.06,1.40,W_)])
        elif LIV=="cerna": text(p,x,L-7.9,L-5.5,0,0,None,lead=[(.5,1.3,1.30,1.72,W_),(.45,2.3,.96,1.26,W_)]); dots(p,x,L-7.9,L-5.5,[(.10,1.66,.07,OR),(.28,1.46,.07,OR),(.22,1.06,.08,OR)])
        else:
            text(p,x,L-6.5,L-2.45,0,0,None,size=.13,lead=[(1.15,2.35,1.98,2.78,W_),(1.05,4.05,1.10,1.84,W_)]); dots(p,x,L-6.5,L-2.45,[(.18,2.66,.12,OR),(.52,2.38,.14,OR),(.90,2.14,.13,OR)])
            for s in (1,-1): u=(L-2.45-x) if s>0 else (x-L+6.5); p.put(p.side(s)&(u>.05)&(u<.95)&(np.abs(z-1.16-(u-.05)*.66)<.13),OR)
        zb=np.interp(m,[.68,.95,1.60,2.50,3.80,4.3],[1.56,2.20,3.00,3.62,4.06,4.20]); h=((z>zb)&(m<4.3))|((p.nx>.05)&(x>17.4)&(z>1.98)&(ay<np.interp(z,[1.98,2.15,2.5,3.0,3.5,4.1],[.90,1.02,1.16,1.32,1.46,1.5])))
        if V["hood"]: p.put(h,V["hood"],.34)
        p.glass(f&poly(m,z,[(1.30,1.86),(2.16,1.72),(2.16,2.86),(1.86,2.86)]),False,(40,46,54)); p.win(f,m,2.44,2.86,1.86,2.92,.08,frame=.04,lit=False,fcol=(60,63,68)); p.seam(f&(np.abs(m-3.08)<.018),.6)
        # the face: screen with the display over it, lamps in the white ring, the split line, the buffers
        fr=(p.nx>.08)&(x>17.4); hw=np.interp(z,[2.20,2.5,3.5,3.86],[.62,.80,1.10,1.06]); g=fr&(z>2.20)&(z<3.90)&(ay<hw); p.put(g,(20,22,25),.22); i=g&(ay<hw-.09)&(z>2.29)&(z<3.52); p.glass(i,False,(70,80,88)); p.put(i&(z>3.16)&(z<3.48),(104,112,116),.3); p.put(i&(np.abs(yy-.06-(z-2.3)*-.42)<.028)&(z<3.1),(12,12,14))
        d=fr&rr(yy,z,-.66,.66,3.60,3.84,.03); p.put(d,(34,37,41),.3); p.put(d&(ay<.52)&(z>3.66)&(z<3.79)&(noise(yy,z,.06,3)>.45),(232,150,70)); p.put((z>3.90)&(x>17.9)&(ay<.34)&(x<18.75),(50,54,58),.2); p.put((z>3.90)&(np.hypot(yy,(x-18.5)*1.2)<.12),(232,232,224),.1)
        q=np.abs(yy/1.18)**2.6+np.abs((z-1.81)/.27)**2.2; q2=np.abs(yy/1.05)**2.6+np.abs((z-1.81)/.185)**2.2
        if V["ring"]: p.put(fr&(q<1),BK,.3); p.put(fr&(q<1)&(q2>1),V["ring"])
        D=np.hypot(ay-.75,z-1.82); p.put(fr&(D<.115),(248,244,222) if not S["tail"] else (226,52,44),.08); p.k[fr&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.18)&(np.abs(z-1.82)<.13)&(x>18.6)]=(0,0,.45); p.word(fr,yy,-.46,.46,1.72,1.90,W_,size=.06,much=.40); p.seam(fr&(np.abs(z-1.46)<.016),.5)
        p.put(f&(np.abs(x-(L-3.7))<.10)&(np.abs(z-1.42)<.09),(40,150,90))
    else:
        for w in MID[car]:
            q=f if len(w)<3 else p.side(1); a,b=LM-w[1],LM-w[0]; p.win(q,x,a+.04,b-.04,1.57,2.59,.12,frame=.04,fcol=(14,15,17))
        if MDOOR[car]: a,b=MDOOR[car]; door(p,x,LM-b,LM-a)
        if LIV=="cernooranzova" and car in "24": a,b=(LM-4.3,LM-.9) if car=="2" else (.9,4.3); text(p,x,a,b,1.10,1.36,W_,size=.09); text(p,x,a,b,0,0,None,size=.07,lead=[(2.2,3.4,1.08,1.38,OR)])
        if LIV=="cernooranzova" and car=="3":
            for s in (1,-1):
                u=(LM-x) if s>0 else x; q=p.side(s); T=2.05
                for (a,b),(c,d) in zip([(.6,T),(8.6,T),(9.6,2.92),(8.6,T),(9.6,1.26)],[(8.6,T),(9.6,2.92),(12.6,2.92),(9.6,1.26),(15.2,1.26)]): t=np.clip(((u-a)*(c-a)+(z-b)*(d-b))/((c-a)**2+(d-b)**2),0,1); p.put(q&(np.hypot(u-a-t*(c-a),z-b-t*(d-b))<.085),OR)
                for cu,cz in ((1.8,T),(3.9,T),(6.0,T),(7.9,T),(10.6,2.92),(12.3,2.92),(11.3,1.26),(13.1,1.26),(14.7,1.26)): p.put(q&(np.hypot(u-cu,z-cz)<.14),W_)
                for a,b in ((1.3,2.4),(3.3,4.5),(5.4,6.5),(10.8,11.9),(12.7,13.6)): p.put(q&(u>a)&(u<b)&(z>.90)&(z<1.10)&(noise(u,z,.08,8)>.42),W_)
        if LIV=="cerna" and car=="3":
            for s in (1,-1):
                u=(LM-x) if s>0 else x; q=p.side(s); o=np.zeros(x.shape,bool); o|=(np.abs(u-6.75)<.10)&(z>1.0)&(z<3.1); o|=(np.abs(np.hypot(u-7.9,(z-1.62)*1.15)-.62)<.10); o|=(np.abs(z-1.62)<.08)&(np.abs(u-7.9)<.6); o|=(np.abs(np.hypot(u-9.5,(z-1.62)*1.15)-.62)<.10); p.put(q&o,OR)
    p.put(f&(x<14)&(z>.92)&(z<1.0)&(noise(x,z,.09,11)>.74),(130,132,136)); p.weather(3.95,light=0,dirt=.8)
def cut(x,y,z):
    if S["car"]=="E": lo=np.interp(np.abs(x-16.0),[1.65,2.0],[.92,.53]); lo=np.where(x<1.9,np.interp(x,[1.45,1.85],[.98,.53]),lo)
    else: d=np.minimum(x,LM-x); lo=np.interp(d,[1.45,1.85],[.98,.53])
    return z<lo
def ends(X,s):
    box(min(X,X-s*.04),max(X,X-s*.04),-1.38,1.38,.60,3.40,(62,70,74),.7); box(min(X,X-s*.04),max(X,X-s*.04),-1.05,1.05,3.3,3.92,(40,44,48),.7)
    for k in range(4): a=X+s*(.02+.08*k); box(min(a,a+s*.055),max(a,a+s*.055),-1.18+.05*(k%2),1.18-.05*(k%2),.66,3.56-.05*(k%2),(54,58,62) if k%2==0 else (26,27,30),.9)
def roof(car):
    D=(50,53,57); l=V["lid"]; g=(138,141,143)
    if car=="E":
        for a,b,w,c,t in ((14.3,16.1,.80,g,(176,179,181)),(11.9,13.9,.78,D,l),(8.3,11.3,.80,D,(84,88,92)),(5.2,7.4,.78,D,l),(1.1,3.9,.80,D,(150,152,154))): trap(a,b,w,4.0,4.28,c,.18,.20,t)
        for s in (-1,1): quads([(12.1,s*1.30,3.47),(14.2,s*1.30,3.47),(14.2,s*1.03,3.90),(12.1,s*1.03,3.90)],[(0,1,2,3) if s<0 else (3,2,1,0)],(108,113,117),.5); [quads([(u,s*1.305,3.47),(u+.06,s*1.305,3.47),(u+.06,s*1.035,3.905),(u,s*1.035,3.905)],[(0,1,2,3) if s<0 else (3,2,1,0)],BK,.5) for u in (12.6,13.15,13.7)]
        rod((4.2,.5,4.16),(5.0,.5,4.16),.16,(150,152,154)); [fan(u,0,4.29,.5) for u in (9.0,10.0)]
    else:
        trap(6.3,9.3,.80,4.0,4.28,D,.2,.2,l); box(10.2,11.6,-.55,.55,4.0,4.12,g,.5,.03) if car!="2" else None; box(3.2,5.2,-.5,.5,4.0,4.10,g,.5,.03) if car!="4" else None
        for y in (-.80,.80): box(.9,LM-.9,y-.03,y+.03,4.02,4.09,(84,87,90),.6)
    if car=="2": pantograph(14.1,-1,4.02,WIRE,reach=1.6); [insulator(11.6,y,4.0,4.3) for y in (-.4,.4)]
    if car=="4": pantograph(1.9,1,4.02,None,reach=1.6); [insulator(4.5,y,4.0,4.3) for y in (-.4,.4)]
def vehicle(car,tail=False):
    def f():
        S.update(car=car,tail=tail); cab=car=="E"; l=L if cab else LM
        hull(SEC,(lambda z:(nose(z)+.02,.72,2.3,.20)) if cab else (lambda z:(l-G,.03,8,0)),lambda z:(G,.03,8,0),paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(car); bogie(0,2.7,True)
        if not cab:
            # the other half of the front joint's bogie is drawn by the car ahead; its half here is mirrored
            for s in (-1,1): prim("cyl",(l-1.35,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(l-1.35,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y"); prim("box",(l-.80,s*1.03,.56),(1.6,.16,.20),DARK,.8,bev=.04); prim("box",(l-.18,s*1.06,.70),(.35,.2,.30),(54,50,46),.8,bev=.04)
            prim("box",(l-.68,0,.55),(1.35,1.7,.3),(24,22,21),.9); box(1.9,l-1.9,-1.2,1.2,.36,.60,(26,27,29),.8,.03); box(.4,l-.4,-1.0,1.0,.6,1.0,(20,20,21))
        else:
            bogie(16.0,2.6); box(.4,19.4,-1.0,1.0,.60,1.0,(20,20,21)); box(1.9,13.9,-1.2,1.2,.36,.60,(26,27,29),.8,.03); plough(20.25,1,(30,31,34),V["lip"],wt=1.30,wb=1.08,top=.56,bottom=.16,lean=.10,depth=1.0,slope=.1,edge=.44)
            for s in (-1,1): box(20.25,20.66,s*.92-.24,s*.92+.24,.86,1.20,(48,52,56),.5,.05); rod((18.75,s*1.30,3.25),(18.95,s*1.62,3.20),.07,(24,25,28)); box(18.85,19.03,s*1.66-.10,s*1.66+.10,2.72,3.10,(24,25,28),.5,.03)
            box(20.2,20.85,-.15,.15,.90,1.12,(62,64,66),.5); box(20.75,21.05,-.27,.27,.80,1.22,(84,86,88),.45,.05)
    return f
if __name__=="__main__":
    run([(vehicle("E"),L,False),(vehicle("2"),LM,False),(vehicle("3"),LM,False),(vehicle("4"),LM,False),(vehicle("E",True),L,True)],
        check=dict(side=(L/2,2.0,23),photos=[("left",(L+5.5,4.6,1.8),(L-3.0,.3,2.1),32),("right",(L+5.5,-4.6,1.8),(L-3.0,-.3,2.1),32),("front",(L+13,1.0,1.8),(L-1,0,2.0),100),("roof",(L+12,12,15),(L/2+1,0,2),52)]))

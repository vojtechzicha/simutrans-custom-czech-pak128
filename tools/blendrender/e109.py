# ČD 380, Škoda 109E, 18.0 m. Outline and wheels off vagonWEB's side drawing CD_380-a; the side - doors, rails, ribs, the panel in the middle, bands - solved
# from the camera of "380 012 Vrsovice1" (2.50 m wheelbase, 8.70 m between the bogies, written on the locomotive), which corrected the drawing: doors 1.40 to
# 2.02 m, ribs 1.66 to 3.15 m with ends that lean towards the cab at the foot. Faces and paints after "20260628 380 013 Najbrt ČeBu", "380 016 CD Polanka nad
# Odrou vyhybna", "Czech Raildays 2012, ČD 380, 380 011-7 (01)", "380 018-2 Praha hl.n., 2019 (01)" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=18.0; O={}
SEC=polysec([(1.43,.82),(1.455,1.1),(1.47,1.8),(1.47,3.0),(1.43,3.28),(1.27,3.52),(.98,3.72),(.6,3.84),(0,3.90)])
PZ=[.82,1.37,1.94,2.45,2.94,3.35,3.60,3.74,3.84,3.90]; PM=[.44,.46,.52,.68,.90,1.06,1.18,1.32,1.56,2.0]; D0=(.42,3.0,.13)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
def edge(z): return 2.80-.29*(3.15-z)                                                     # where the ribs begin, metres from the buffers
def cd109e(p,m,u,f):
    z=p.z; B_=(30,104,190); S_=(192,195,197); cab=m<edge(z); p.put(z>0,S_); p.put((z>3.15)|cab&(z>2.50),B_); p.put(~cab&(z<1.66)|(z<1.34),B_)
    return dict(roof=(44,122,206),logo=(216,50,40),mid=(186,189,191),rib=(150,153,156),flogo=(216,50,40),plough=(198,200,202),beam=B_)
def n2(p,m,u,f): z=p.z; p.put(z>0,SKY); p.put(z<1.75,WHITE); p.put(z<1.34,NAVY); p.put(z>3.17,WHITE); p.put(z>=3.32,NAVY); return dict(roof=(44,70,140),logo=WHITE,mid=SKY,rib=tuple(int(c*.80) for c in SKY),flogo=WHITE,plough=(232,176,34),beam=NAVY)
PAINT=dict(cd109e=cd109e,najbrt2=n2)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(PAINT[LIV](p,m,u,f)); old=LIV=="cd109e"
    r=f&(m>edge(z))&(z>1.66)&(z<3.15); k=np.mod(z-1.66,.1656); p.c[r&(k<.055)]*=.66 if old else .80; p.c[r&(k>.10)]*=1.05; np.clip(p.c,0,1,out=p.c); p.seam(f&(np.abs(m-edge(z))<.025)&(z>1.66)&(z<3.15),.7)
    w=np.interp(z,[1.90,2.84],[.95,1.26]); q=f&(np.abs(u-L/2)<w)&(z>1.90)&(z<2.84); p.put(q,O["mid"]); p.seam(q&((np.abs(np.abs(u-L/2)-w)<.02)|(z<1.93)),.75)
    if old: cdlogo(p,q,u,z,L/2-.47,2.24,.50,O["logo"]); MK.text(p,q,u,z,L/2-.47,1.97,.15,"380 012-5",O["logo"],width=.95); MK.text(p,f,u,z,12.28,1.49,.10,"CZ-ČD 91 54 7 380 012-5",WHITE,width=1.35); p.put(f&(np.abs(np.hypot(u-2.80,z-1.45)-.105)<.03)|f&(np.hypot(u-2.80,z-1.45)<.05),WHITE); MK.text(p,f,u,z,2.98,1.37,.17,"ŠKODA",WHITE,width=.58,bold=.03)
    else: cdlogo(p,q,u,z,L/2-.90,2.28,.32,WHITE); MK.text(p,q,u,z,L/2-.28,2.32,.20,"České dráhy",WHITE,width=1.14); MK.text(p,f,u,z,11.9,1.50,.13,"CZ-ČD 91 54 7 380 013-3",(40,48,70),width=2.0)
    d=f&rr(m,z,1.40,2.03,1.59,3.15,.06); p.seam(d&~rr(m,z,1.435,1.995,1.63,3.11,.05),.5); p.win(f,m,1.51,1.93,2.62,3.10,.12,frame=.04,lit=False); [p.put(f&(np.abs(m-c)<.03)&(z>1.16)&(z<2.80),(196,199,200)) for c in (1.25,2.17)]; [p.put(f&rr(m,z,1.50,1.84,a,a+.16,.02),(28,29,30)) for a in (.92,1.29)]
    gr=(38,46,64)                                                                        # the roof, the same from either side: two grilles, a grey cover, six tall arched ones, blank, two grilles
    for a,b in ((3.0,4.05),(4.12,5.17),(12.9,13.97),(14.07,15.2)): q=(z>3.34)&(z<3.64)&(u>a)&(u<b)&(p.ay>.9); p.put(q,gr,.7)
    for c in np.arange(6.82,10.8,.68): p.put((z>3.42)&(z<3.895)&(p.ay>.30)&(u>c)&(u<c+.60),gr,.7)
    p.put((z>3.50)&(u>5.24)&(u<6.35)&(p.ay>.2),(150,152,148))
    for e,m_,g,yy in ends(p,L,2.4,.20):
        ay=p.ay; s_=p.nx*e>.08; hw=np.interp(z,[2.54,3.44],[1.02,1.34]); w=s_&(m_<1.6)&(z>2.52)&(z<3.44)&(ay<hw); p.put(w,(24,26,29),.25); i=w&(ay<hw-.07)&(z>2.59)&(z<3.37); p.glass(i,False,(62,74,82)); p.put(i&(z>3.12),(154,162,162),.3); p.put(i&(z<2.76),(44,50,56),.3); p.put((w|g&(z>2.28))&(np.abs(yy+.02-(z-2.3)*.45)<.03)&(z<3.1),(12,12,14))
        p.put(s_&(z>3.56)&(z<3.78)&(ay<.20)&(m_<1.9),(52,54,56),.3); p.put(s_&(np.hypot(ay,z-3.66)<.085)&(m_<1.9),(232,232,222),.1); p.put(g&(np.abs(z-2.42)<.02)&(ay<1.08)&(ay>.40),(206,209,210)); [p.put(g&(np.abs(ay-.46)<.02)&(z>1.95)&(z<2.16),(60,62,66))]; LIV=="najbrt2" and p.put(g&(np.abs(yy+.02)<.40)&(z>2.20)&(z<2.42),NAVY); cdlogo(p,g,yy,z,-.26,1.92,.28,O["flogo"])
        q=g&rr(yy,z,-.42,.42,1.57,1.74,.02); p.put(q,(206,34,38)); MK.text(p,q,yy,z,-.37,1.595,.12,"380 012-5" if old else "380 013-3",WHITE,width=.74,bold=.015)
        q=(p.nx*e>.0)&(m_<1.2); le=q&(ay>.78)&(ay<1.32)&(z>1.48+.05*(ay-.78))&(z<1.90+.06*(ay-.78)); p.put(le,(32,35,38),.18); p.put(q&(ay>.83)&(ay<1.27)&(z>1.54)&(z<1.86),(124,130,134),.12); light(p,e,q,np.hypot(ay-.96,z-1.70),.12); p.put(q&(np.hypot(ay-1.18,z-1.70)<.10),(176,182,182),.1); corner(p,e,1.70,L=L)
    p.weather(3.3,dirt=.8)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,lambda x,y,z:z<np.interp(np.minimum(x,L-x),[1.85,3.25],[.82,1.10]),dx=.03); rf=O["roof"]
    box(3.0,L-3.0,-1.42,1.42,.96,1.12,(52,54,56),.7,.02)
    for X in (L/2-4.35,L/2+4.35): lbogie(X,2.5,d=1.25,frame=(64,63,61),beam=(.58,.88),y=1.10)
    under(L/2-1.9,L/2+1.9,.36,.98,1.28,(66,67,68),3)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); bc=O["beam"]
        bx(.36,.62,-1.43,1.43,1.10,1.38,bc,.5,.04); bx(.44,.70,-1.38,1.38,.66,1.12,(50,52,54),.7,.03); [bx(.10,.40,s*.90-.34,s*.90+.34,.80,1.24,(54,56,58),.7,.06) for s in (-1,1)]; [bx(.0,.12,s*.90-.32,s*.90+.32,.86,1.18,(42,43,44),.6,.05) for s in (-1,1)]
        hook(at(.12),e,1.02); hoses(at(.34),e,ys=(.28,.42),z0=.48,z1=1.0); pl=O["plough"]; plough(at(.52),e,pl,tuple(int(c*.8) for c in pl),wt=1.20,wb=1.02,top=.46,bottom=.17,lean=.04,depth=.7,slope=.5); [bx(.62,1.12,s*1.34-.07,s*1.34+.07,.30,1.12,(40,42,44),.7,.02) for s in (-1,1)]; steps(at(.87),1.36,(.36,.60,.84),(190,193,194),.42)
        [prim("cyl",(at(1.9),s*.55,3.98),(.24,.16,.16),(96,100,106),.5,axis="x") for s in (-1,1)]; pantograph(at(3.5),-e,3.90,WIRE if e>0 else None,col=(96,60,54),upper=(104,108,112)); pantograph(at(5.5),e,3.90,None,col=(96,60,54),upper=(104,108,112),reach=1.4)
    box(6.6,L-6.6,-.26,.26,3.86,3.96,tuple(int(c*.9) for c in rf),.6,.03)
    busbar([(4.4,.3),(6.2,.3),(L/2,.2),(L-6.2,.3),(L-4.4,.3)],(150,104,70),(4.12,4.34))
if __name__=="__main__": show(loco,L)

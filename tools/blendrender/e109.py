# ČD 380, Škoda 109E, 18.0 m. Outline, doors, ribs, roof and wheels off vagonWEB's side drawing CD_380-a (10 px = 1 m); faces and paints after "20260628
# 380 013 Najbrt ČeBu", "Czech Raildays 2012, ČD 380, 380 011-7 (01)", "380 018-2 Praha hl.n., 2019 (01)", "380.002-6 Škoda 109E 1" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
L=18.0; O={}
SEC=polysec([(1.43,.82),(1.455,1.1),(1.47,1.8),(1.47,3.0),(1.43,3.28),(1.27,3.52),(.98,3.72),(.6,3.84),(0,3.90)])
PZ=[.82,1.37,1.94,2.45,2.94,3.35,3.60,3.74,3.84,3.90]; PM=[.44,.46,.52,.68,.90,1.06,1.18,1.32,1.56,2.0]; D0=(.42,3.0,.13)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
def cd109e(p,m,u,f):
    z=p.z; B_=(36,112,206); S_=(192,195,197); p.put(z>0,S_); p.put((z>3.24)|(z>2.46)&(m<3.02+.12*(z-2.46)),B_); p.put(z<1.80,B_); p.put((m<2.78)&(z>1.36)&(z<2.46),S_); p.put(z<1.36,B_); return dict(roof=(48,118,200),logo=(206,44,38),mid=(206,206,204),rib=(150,153,156),flogo=(206,44,38),num=True,plough=(198,200,202),beam=B_)
def n2(p,m,u,f): z=p.z; p.put(z>0,SKY); p.put(z<1.92,WHITE); p.put(z<1.34,NAVY); p.put((z>3.26)&(z<3.40),WHITE); p.put(z>=3.40,NAVY); return dict(roof=(44,70,140),logo=WHITE,mid=SKY,rib=tuple(int(c*.80) for c in SKY),flogo=WHITE,num=True,plough=(232,176,34),beam=NAVY)
PAINT=dict(cd109e=cd109e,najbrt2=n2)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(PAINT[LIV](p,m,u,f)); lo=1.82 if LIV=="cd109e" else 1.94
    r=f&(m>3.02+.12*(3.3-z))&(z>lo)&(z<3.24); k=np.mod(z-lo,.20); p.c[r&(k<.055)]*=.66; p.c[r&(k>.12)]*=1.05; np.clip(p.c,0,1,out=p.c)
    w=np.interp(z,[1.9,3.1],[.80,1.08]); q=f&(np.abs(u-L/2)<w)&(z>2.0)&(z<3.10); p.put(q,O["mid"]); p.seam(q&((np.abs(np.abs(u-L/2)-w)<.02)|(z<2.03)),.75); cdlogo(p,q,u,z,L/2-.46,2.38,.56,O["logo"]); p.word(q,u,L/2-.48,L/2+.50,2.12,2.28,O["logo"],size=.06)
    d=f&rr(m,z,1.95,2.64,1.20,3.26,.06); p.seam(d&~rr(m,z,1.985,2.605,1.24,3.22,.05),.5); p.win(f,m,2.06,2.40,2.66,3.18,.12,frame=.04,lit=False); [p.put(f&(np.abs(m-c)<.03)&(z>1.15)&(z<2.8),(186,189,190)) for c in (1.84,2.74)]; [p.put(f&rr(m,z,2.08,2.46,a,a+.16,.02),(28,29,30)) for a in (.92,1.50)]
    p.word(f,u,3.4,4.3,1.50,1.66,WHITE if LIV=="cd109e" else NAVY,size=.06); p.word(f,u,10.6,14.8,1.14,1.24,(200,206,214),size=.05,much=.5)
    for c in np.arange(3.3,L-3.3,1.0): p.put((z>3.50)&(z<3.70)&(x>c)&(x<c+.9)&(np.abs(x-L/2)>2.1)&(np.mod(x,.15)<.085),(40,54,84) if LIV=="najbrt2" else (34,78,140))
    for e,m_,g,yy in ends(p,L,2.4,.20):
        ay=p.ay; s_=p.nx*e>.08; hw=np.interp(z,[2.44,3.5],[1.02,1.40]); w=s_&(m_<1.6)&(z>2.42)&(z<3.52)&(ay<hw); p.put(w,(24,26,29),.25); i=w&(ay<hw-.07)&(z>2.50)&(z<3.45); p.glass(i,False,(62,74,82)); p.put(i&(z>3.12),(154,162,162),.3); p.put(i&(z<2.70),(44,50,56),.3); p.put(w&(np.abs(yy-.15+(z-2.5)*.55)<.03)&(z<3.2),(12,12,14))
        p.put(s_&(z>3.56)&(z<3.78)&(ay<.20)&(m_<1.9),(52,54,56),.3); p.put(s_&(np.hypot(ay,z-3.66)<.085)&(m_<1.9),(232,232,222),.1); p.put(g&(np.abs(z-2.32)<.018)&(ay<1.1)&(ay>.45),(196,199,200)); cdlogo(p,g,yy,z,-.28,1.96,.32,O["flogo"])
        q=g&rr(yy,z,-.36,.36,1.60,1.78,.02); p.put(q,(184,30,34)); p.word(q,yy,-.31,.31,1.63,1.75,WHITE,size=.05,much=.4)
        q=(p.nx*e>.0)&(m_<1.2); le=q&(ay>.78)&(ay<1.32)&(z>1.48+.05*(ay-.78))&(z<1.90+.06*(ay-.78)); p.put(le,(32,35,38),.18); p.put(q&(ay>.83)&(ay<1.27)&(z>1.54)&(z<1.86),(124,130,134),.12); light(p,e,q,np.hypot(ay-.96,z-1.70),.12); p.put(q&(np.hypot(ay-1.18,z-1.70)<.10),(176,182,182),.1); corner(p,e,1.70,L=L)
    p.weather(3.3,dirt=.8)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,lambda x,y,z:z<np.interp(np.minimum(x,L-x),[2.6,3.3],[.80,1.22]),dx=.03); rf=O["roof"]
    box(3.0,L-3.0,-1.42,1.42,1.02,1.24,(52,54,56),.7,.02)
    for X in (L/2-4.35,L/2+4.35): lbogie(X,2.5,d=1.25,frame=(64,63,61),beam=(.58,.88),y=1.10)
    under(L/2-1.9,L/2+1.9,.36,1.04,1.28,(66,67,68),3)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); bc=O["beam"]
        bx(.36,.62,-1.43,1.43,1.10,1.38,bc,.5,.04); bx(.44,.70,-1.38,1.38,.66,1.12,(50,52,54),.7,.03); [bx(.10,.40,s*.90-.34,s*.90+.34,.80,1.24,(54,56,58),.7,.06) for s in (-1,1)]; [bx(.0,.12,s*.90-.32,s*.90+.32,.86,1.18,(42,43,44),.6,.05) for s in (-1,1)]
        hook(at(.12),e,1.02); hoses(at(.34),e,ys=(.28,.42),z0=.48,z1=1.0); pl=O["plough"]; plough(at(.52),e,pl,tuple(int(c*.8) for c in pl),wt=1.20,wb=1.02,top=.46,bottom=.17,lean=.04,depth=.7,slope=.5); [bx(.62,1.12,s*1.34-.07,s*1.34+.07,.30,1.12,(40,42,44),.7,.02) for s in (-1,1)]; steps(at(.87),1.36,(.36,.60,.84),(190,193,194),.42)
        [prim("cyl",(at(1.9),s*.55,3.98),(.24,.16,.16),(96,100,106),.5,axis="x") for s in (-1,1)]; pantograph(at(3.5),-e,3.90,WIRE if e>0 else None,col=(96,60,54),upper=(104,108,112)); pantograph(at(5.5),e,3.90,None,col=(96,60,54),upper=(104,108,112),reach=1.4)
    trap(7.1,L-7.1,1.22,3.60,4.10,rf,.06,.30,tuple(int(c*.92) for c in rf)); [box(7.25+k*.72,7.83+k*.72,s*1.06-.12,s*1.06+.12,3.74,3.98,tuple(int(c*.45) for c in rf),.6) for k in range(5) for s in (-1,1)]
    busbar([(4.4,.3),(6.2,.3),(L/2,.2),(L-6.2,.3),(L-4.4,.3)],(150,104,70),(4.12,4.34))
if __name__=="__main__": show(loco,L)

# ČD 242, Škoda S 499.02 "Plecháč", 16.44 m. Body, louvre, small windows and wheels off vagonWEB's side drawing 242-a (10 px = 1 m), checked on "CZ
# Class 242 238 - 4 obr.03"; faces, hood with the big lamp and paints after the same, "obr.01", "CD242 212-9 Strakonice", "Plech237", "20240210 České dráhy 242235" (Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
L=16.44; O={}
SEC=polysec([(1.42,.86),(1.45,1.0),(1.455,3.20),(1.42,3.40),(1.28,3.64),(1.0,3.85),(.6,3.98),(0,4.05)])
PZ=[.86,1.40,1.47,1.60,2.0,2.35,2.46,3.24,3.38,3.48,3.75,3.95,4.05]; PM=[.44,.44,.62,.55,.48,.54,.62,.88,.74,.60,.66,.95,1.7]; D0=(.95,2.35,.16)
def nose(z): return float(pchip(PZ,PM,np.array([z]))[0])
SW=[(4.2,5.2),(5.4,6.4),(7.2,8.2),(8.4,9.4),(10.1,11.1),(11.3,12.3)]
def redcream(p,m,u,f): z=p.z; R_=(190,40,36); p.put(z>0,(222,213,174)); p.put(z<2.14,R_); return dict(roof=(132,132,126),num=WHITE,plate=True,logo=WHITE,flogo=(44,44,44),beam=R_,ws=(196,192,172),louv=(96,90,80),band=(222,213,174),panto=(112,98,88),old=True)
def n2(p,m,u,f): z=p.z; p.put(z>0,SKY); p.put(z>3.28,WHITE); p.put(z<2.14,WHITE); p.put(z<1.47,NAVY); return dict(roof=NAVY,num=(28,40,84),logo=NAVY,flogo=WHITE,beam=NAVY,ws=WHITE,louv=(74,84,92),band=SKY,panto=(84,86,90))
def n12(p,m,u,f):
    z=p.z; w=(216,215,206); p.put(z>0,SKY); p.put(f&(m<3.3+.5*(z-1.2)/2),NAVY); p.put(m<1.66,w); p.put(f&(m>1.66)&(m<2.7)&(z>1.4),(28,34,52)); p.put(z<1.47,(64,64,64)); return dict(roof=(112,104,94),num=(190,34,38),plate=True,logo=WHITE,flogo=(28,48,112),beam=(64,64,64),ws=SKY,louv=(72,66,58),band=SKY,panto=(84,86,90))
PAINT=dict(cervenokremova=redcream,najbrt2=n2,najbrt1_2=n12)
def paint(p):
    x,z=p.x,p.z; f=p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(PAINT[LIV](p,m,u,f)); p.put(z>3.42,O["roof"]); p.seam(np.abs(z-3.43)<.02,.6)
    q=f&(u>3.1)&(u<13.35)&(z>2.24)&(z<3.04); p.put(q,O["band"]); p.seam(q&((z<2.27)|(z>3.01)),.6); q=f&(u>3.17)&(u<13.28)&(z>2.29)&(z<2.99); p.put(q,O["louv"],.6); p.c[q&(np.mod(u,.16)<.06)]*=.60
    for a,b in SW: p.win(f,u,a,b,3.14,3.36,.05,frame=.03,fcol=(40,42,46),lit=False)
    d=f&(m>1.72)&(m<2.64)&(z>1.48)&(z<3.34); p.seam(d&~((m>1.76)&(m<2.60)&(z>1.52)&(z<3.30)),.5); p.win(f,m,1.90,2.46,2.50,3.22,.06,frame=.04,lit=False); [p.put(f&(np.abs(m-c)<.03)&(z>1.0)&(z<3.1),(216,218,218)) for c in (1.60,2.76)]; [p.put(f&rr(m,z,1.9,2.5,a,a+.14,.02),(28,29,30)) for a in (1.0,1.24)]
    for h in (1,-1): q=f&(p.y*h>0); cdlogo(p,q,u,z,3.3,1.62,.34,O["logo"]); p.word(q,u,4.1,5.6,1.70,1.90,O["logo"],size=.08)
    p.word(f,u,7.0,9.4,1.12,1.24,(206,208,206),size=.055,much=.45)
    for e,m_,g,yy in ends(p,L,2.0,.22):
        ay=p.ay
        for s in (-1,1): w=g&(yy*s>.05)&(ay<1.20)&(z>2.46)&(z<3.26); p.put(w,O["ws"]); i=w&(yy*s>.12)&(ay<1.10)&(z>2.54)&(z<3.18); p.put(i,(26,28,30)); i=i&(yy*s>.145)&(ay<1.075)&(z>2.565)&(z<3.155); p.glass(i,False,(66,78,84)); p.put(i&(z>2.94),(152,162,160),.3); p.put(i&(np.abs(yy-s*.6+(z-2.6)*.5*s)<.022),(14,14,16))
        LIV=="najbrt2" and p.put(g&(np.abs(z-2.40)<.018)&(ay<1.15),(206,210,212)); cdlogo(p,g,yy,z,-.24,2.14,.27,O.get("flogo",O["logo"]))
        for y in (.62,.88): D=np.hypot(ay-y,z-1.84); p.put(g&(D<.14),(70,72,72),.35); y==.88 and p.put(g&(D<.10),(178,42,36) if e<0 else (186,190,186),.1)
        light(p,e,g,np.hypot(ay-.62,z-1.84),.105,off=(196,198,190),key=False); k=.62 if e>0 else .88; p.k[g&(np.hypot(ay-k,z-1.84)<.18)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,1.84,y0=1.0,y1=1.36,L=L)
        if O.get("plate"): q=g&rr(yy,z,-.38,.38,1.55,1.73,.02); p.put(q,(184,30,34)); p.word(q,yy,-.33,.33,1.58,1.70,WHITE,size=.05,much=.4)
        else: p.word(g,yy,-.36,.36,1.54,1.70,O["num"],size=.055,much=.42)
    p.weather(3.4,light=0,dirt=1.0)
def make():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); rf=O["roof"]; P_=O["panto"]
    for X in (L/2-4.0,L/2+4.0): lbogie(X,2.8,frame=(66,65,63),beam=(.54,.82),y=1.06)
    box(L/2-1.5,L/2+.1,-1.2,1.2,.38,.84,(58,60,60),.8,.05); box(L/2+1.1,L/2+1.5,-1.2,1.2,.46,.84,(58,60,60),.8,.05)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,O["beam"],tank=1.3,step=2.2,z=(.72,1.30))
        prim("cyl",(at(1.00),0,3.80),(.95,.66,.66),rf,.45,axis="x"); prim("cyl",(at(.515),0,3.80),(.03,.60,.60),tuple(int(c*.55) for c in rf),.5,axis="x"); prim("cyl",(at(.50),0,3.80),(.03,.46,.46),(206,210,204),.12,axis="x"); [prim("cyl",(at(.72),s*.48,3.66),(.05,.17,.17),(40,42,44),.5,axis="x") for s in (-1,1)]; prim("cyl",(at(2.3),.3,4.25),(.05,.05,.45),(60,62,64),.5)
        (diamond if O.get("old") else pantograph)(at(4.05),*(() if O.get("old") else (e,)),4.05,WIRE if e<0 else None,col=P_)
    box(3.0,L-3.0,-.84,.84,3.94,4.02,tuple(int(c*.70) for c in rf),.8); busbar([(6.0,.25),(7.2,.25),(8.6,-.2),(10.3,-.2)],P_ if O.get("old") else (96,98,100),(4.04,4.36)); [insulator(a,b,4.03,4.44,(120,60,48),.24) for a,b in ((6.9,-.4),(7.9,.45),(9.3,.4))]; prim("cyl",(8.3,-.45,4.28),(.8,.26,.26),(146,148,146),.5,axis="x")
if __name__=="__main__": show(make,L)

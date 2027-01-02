# ČD 151, Škoda E 499.2 "Krysa", 16.74 m. Louvres, windows and doors solved on "CD 151 023 Lüfterseite Dampflokfest 2025" and "CD 151 023 Gegenseite
# Dampflokfest 2025", the faces after the same and "20230319 České dráhy 151007", "CD 151 006 Praha hln 02 25 4" (Wikimedia Commons).
# m = metres from the nearer buffers, u = metres from the left end as the side is seen; the big louvres are on the right side (y < 0).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=16.74; O={}
SEC=polysec([(1.44,.72),(1.465,1.0),(1.47,3.26),(1.43,3.40),(1.24,3.62),(1.0,3.84),(.9,3.88),(0,3.95)])
PZ=[.72,1.50,1.95,2.48,2.60,3.40,3.62,3.84,3.95]; PM=[.60,.50,.38,.30,.33,1.06,1.34,1.85,2.3]; D0=(.34,3.2,.09)
def nose(z): return float(np.interp(z,PZ,PM))
def n2(p,m,u,f,fa): z=p.z; p.put(z>0,SKY); p.put(z<1.96,WHITE); p.put(z<1.50,NAVY); return dict(roof=(70,80,104),logo=WHITE,num=(30,34,44),ws=(210,214,217),beam=NAVY)
def n12(p,m,u,f,fa):
    z=p.z; w=(214,217,219); p.put(z>0,SKY); p.put(f&(m<3.0+.5*(z-1)/2.4),NAVY); p.put(f&(m<1.80),w); p.put(fa|(m<1.1),w); p.put(fa&(z>2.44),SKY); p.put(z<1.30,(62,64,67)); return dict(roof=(136,136,130),logo=(30,32,36),side=WHITE,num=(30,32,36),ws=(200,206,210),beam=(62,64,67))
def csd(p,m,u,f,fa): z=p.z; p.put(z>0,(222,212,170)); p.put(z<1.95,(18,104,86)); return dict(roof=(150,152,146),logo=(40,40,40),num=(196,36,42),plate=True,ws=(196,190,160),beam=(18,104,86),lid=(176,176,166))
def fakulta(p,m,u,f,fa):                                                # 151.006 of the transport faculty in Pardubice
    B=(44,58,150); z=p.z; p.put(z>0,B); r=np.hypot(m-.3,(z-1.85)*1.2); t=np.arctan2(z-1.85,np.maximum(m-.2,.01)); q=(m<4.3)&(z>1.0); k=np.sin(t*13+.6); p.put(q&(k>.55)&(r>.45+.8*noise(t*3,0*t,.5,4)),(214,218,228)); p.put(q&(k<-.62)&(r>.6),(196,52,64)); p.put(fa&(z<2.46)&(z>1.5)&(np.abs(p.y)>.75),(200,206,222)); p.put(fa&(z<1.92),(206,211,224)); [p.put(f&(np.abs(z-1.45-.38*np.sin((u+d)*.5)*np.exp(-((m-5)/5)**2))<.022)&(m>3),c) for d,c in ((0,(214,218,228)),(.6,(206,120,90)))]
    letters(p,f,u,z,5.6,2.92,.34,"JEDEME V TOM SPOLU",WHITE,.56); return dict(roof=(74,86,140),logo=WHITE,num=(196,36,42),plate=True,ws=(196,202,214),beam=(206,211,224),face=(40,46,70))
NO=dict(najbrt2="151 007",csdzelenokremova="151 023-9",fakulta="151 006").get(LIV,"151"); PAINT=dict(najbrt2=n2,najbrt1_2=n12,csdzelenokremova=csd,fakulta=fakulta)
def paint(p):
    x,z=p.x,p.z; f=p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); m1=L-x; fa=(np.abs(p.nx)>.5)&(z<3.42); O.clear(); O.update(PAINT[LIV](p,m,u,f,fa)); p.put((z>3.40)&(m>1.55)|(z>3.56),O["roof"])
    for zz in np.arange(2.08,3.36,.16): p.seam(f&(m>3.15)&(np.abs(z-zz)<.020),.80)
    R_,Z_=f&(p.y<0),f&(p.y>0); fr=(150,154,156)
    for a,b,c,d in ((4.05,7.37,2.42,3.34),(12.08,13.92,2.42,3.34)):
        p.put(R_&(m1>a)&(m1<b)&(z>c)&(z<d),fr); g=max(1,round((b-a)/1.7)); w=(b-a)/g
        for k in range(g):
            for z0,z1 in ((c+.05,(c+d)/2-.03),((c+d)/2+.03,d-.05)): q=R_&(m1>a+w*k+.05)&(m1<a+w*(k+1)-.05)&(z>z0)&(z<z1); p.put(q,(48,47,45),.6); p.c[q&(np.mod(m1,.17)<.06)]*=.6
    q=R_&(m1>8.08)&(m1<11.5)&(z>2.50)&(z<3.32); p.put(q,(46,45,43),.7); p.put(q&(np.mod(z,.135)<.05),(150,148,136))
    q=R_&(m1>6.42)&(m1<7.3)&(z>2.06)&(z<2.28)|Z_&(m1>4.39)&(m1<5.34)&(z>2.06)&(z<2.52); p.put(q,(60,58,54),.7); p.put(q&(np.mod(z,.10)<.04),(150,148,136))
    for a,b in ((4.39,5.2),(7.66,8.45),(9.56,10.44),(12.85,13.8)): p.win(Z_,m1,a,b,2.74,3.24,.05,frame=.04,fcol=(40,41,43),lit=False)
    d=f&rr(m,z,1.95,2.85,1.50,3.34,.05); p.seam(d&~rr(m,z,1.99,2.81,1.54,3.30,.04),.5); p.win(f,m,2.12,2.68,2.56,3.24,.07,frame=.04,lit=False); [p.put(f&(np.abs(m-c)<.03)&(z>1.45)&(z<3.0),(190,193,193)) for c in (1.84,2.96)]; [p.put(f&rr(m,z,2.1,2.7,a,a+.16,.02),(30,31,32)) for a in (1.02,1.26)]
    c=O.get("side",O["logo"]); cdlogo(p,Z_,u,z,6.0,2.06,.40,c); MK.fit(p,Z_,u,z,6.85,8.4,2.14,2.35,"České dráhy",c,bold=.02) if LIV!="csdzelenokremova" else None; cdlogo(p,R_,u,z,3.2,2.02,.36,c); MK.fit(p,R_,u,z,3.95,5.4,2.1,2.3,"České dráhy",c,bold=.02) if LIV!="csdzelenokremova" else None
    if O.get("plate"): q=f&rr(u,z,7.9,8.8,1.98,2.18,.02); p.put(q,(184,30,34)); MK.fit(p,q,u,z,7.97,8.73,2.01,2.14,NO,WHITE,bold=.01)
    MK.fit(p,f,u,z,4.0,6.3,1.13,1.23,"CZ-ČD 91 54 7 "+NO,(196,200,200))
    for e,m_,g,yy in ends(p,L,2.4,.40):
        ay=p.ay; out=np.interp(z,[2.60,3.36],[1.34,1.12])
        for s in (-1,1): w=(ay<out)&(yy*s>.045)&(z>2.56)&(z<3.38)&(m_<1.5)&(p.nx*e>.2); p.put(w,O["ws"]); i=w&(ay<out-.06)&(yy*s>.10)&(z>2.62)&(z<3.32); p.put(i,(26,28,30)); i=i&(ay<out-.08)&(z>2.64)&(z<3.30)&(yy*s>.12); p.glass(i,False,(66,78,84)); p.put(i&(z>3.06),(152,162,160),.3); p.put(i&(np.abs(yy-s*.66+(z-2.66)*-.5*s)<.022)&(z<3.04),(14,14,16))
        p.put(g&(np.abs(z-2.46)<.018)&(ay<1.1),(176,180,180)); cdlogo(p,g,yy,z,-.30,2.04,.34,O.get("face") or O["logo"])
        for y in (.80,1.10): D=np.hypot(ay-y,z-1.78); p.put(g&(D<.15),(60,62,62),.35); y==1.10 and p.put(g&(D<.115),(178,42,36) if e<0 else (176,180,176),.1)
        light(p,e,g,np.hypot(ay-.80,z-1.78),.115,off=(196,198,190),key=False); k=.80 if e>0 else 1.10; p.k[g&(np.hypot(ay-k,z-1.78)<.18)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,1.78,y0=1.28,y1=1.47,L=L)
        if O.get("plate"): q=g&rr(yy,z,-.42,.42,1.68,1.88,.02); p.put(q,(184,30,34)); MK.fit(p,q,yy,z,-.37,.37,1.71,1.85,NO,WHITE,bold=.012)
        else: MK.fit(p,g,yy,z,-.36,.36,1.70,1.86,NO,O["num"],bold=.015)
    p.weather(3.4,light=.04,dirt=.9)
def cut(x,y,z): m=np.minimum(x,L-x); return z<np.interp(m,[5.9,6.5],[.98,.72])
def make():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,cut,dx=.03); rf=O["roof"]; lid=O.get("lid",tuple(int(c*1.12) for c in rf)); P_=(84,86,90)
    for X in (L/2-4.15,L/2+4.15): lbogie(X,3.2,frame=(66,65,63),beam=(.56,.86),y=1.06)
    box(L/2-1.7,L/2+1.7,-1.2,1.2,.42,.80,(44,46,46),.8,.05)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,O["beam"],tank=1.35,step=2.4,z=(.66,1.05))
        bx(.86,1.30,-.34,.34,3.46,3.72,O["roof"] if LIV!="csdzelenokremova" else (222,212,170),.4,.08); [prim("cyl",(at(.845),y,3.59),(.04,.24,.24),(214,216,208),.1,axis="x") for y in (-.16,.16)]; horn(at(1.7),.55,3.95,e); horn(at(1.7),.75,3.92,e)
        pantograph(at(4.0),e,3.94,WIRE if e<0 else None,col=P_)
    a,b=6.0,10.6; dark=(38,40,42)
    for s in (-1,1):
        quads([(a,s*1.42,3.46),(b,s*1.42,3.46),(b-.25,s*.84,4.10),(a+.25,s*.84,4.10)],[(0,1,2,3) if s<0 else (3,2,1,0)],dark)
        for c in np.linspace(a+.05,b-.05,5): rod((c,s*1.43,3.47),(c+(.22 if c<8.2 else -.22)*(abs(c-8.3)/2.3),s*.85,4.11),.07,lid)
        for t in np.linspace(.12,.9,5): rod((a+.25*t,s*(1.43-.58*t),3.47+.64*t),(b-.25*t,s*(1.43-.58*t),3.47+.64*t),.05,(110,112,112))
    box(a+.25,b-.25,-.86,.86,3.9,4.11,rf,.6,.02); busbar([(5.0,.3),(5.8,.3)],z=(3.94,4.26)); busbar([(10.9,-.3),(11.7,-.3)],z=(3.94,4.26))
if __name__=="__main__": show(make,L)

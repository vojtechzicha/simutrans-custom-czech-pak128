# Die Länderbahn 223, Siemens ER 20 "Hercules", 19.28 m. Doors, louvres, the white cab band and the nose from "Lokomotiva v Domažlicích (2)", its camera
# solved with the bogies 10.36 m apart and the 2.70 m wheelbase; faces after "Lokomotiva v Domažlicích", "Station Pilsen 2024 6" (Wikimedia Commons).
# s = metres from cab 1, m = metres from the nearer buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=19.28; BL=(38,114,162); W_=(230,232,231); YE=(240,172,42); BK=(30,31,33)
SEC=polysec([(1.415,.88),(1.435,1.2),(1.435,3.40),(1.40,3.58),(1.25,3.84),(1.02,4.05),(.70,4.19),(0,4.26)])
PZ=[.88,1.41,2.2,2.7,3.0,3.42,3.74,4.05,4.19,4.26]; PM=[.56,.52,.48,.52,.60,.80,1.08,1.62,2.1,2.6]; D0=(.42,3.0,.13)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
band=lambda z: np.interp(z,[.9,1.41,1.97,3.56,3.60],[1.14,1.16,1.22,1.76,3.42])
def alex(p,q,u,z,u0,z0,h):
    for k,w in enumerate((.9,.75,.6)): p.put(q&(u>u0+(.9-w)*h*.6)&(u<u0+h*.62)&(np.abs(z-z0-h*(.16+.24*k))<.07*h),W_)
    letters(p,q,u,z,u0+.85*h,z0,h,"alex",W_,.60,.14)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); s=L-x; u=np.where(p.y>0,L-x,x); ay=p.ay
    p.put(z>0,BL); p.put((z>1.41)&(z<1.80),(214,216,214)); p.put((z>=1.80)&(z<1.97),YE); p.put(z>3.56,W_); p.put((m<band(z))&(z>1.41),W_)
    dome=(m<3.42)&(ay<np.interp(z,[3.4,3.8,4.05,4.19],[1.20,1.12,.98,2])); p.put(dome&(z>3.60),BL); p.put((m>=3.42)&(z>4.10),(150,154,156)); p.seam((np.abs(m-3.42)<.02)&(z>3.56)|f&(np.abs(z-3.575)<.018),.6); p.put((z<1.41),(30,86,124))
    for a,b in ((3.47,4.78),(4.90,6.21),(11.76,13.13),(13.17,14.46)): q=f&(s>a)&(s<b)&(z>1.56)&(z<3.46); p.c[q&(np.mod(s,.12)<.055)]*=.38; p.c[q]*=.85
    for a in (7.59,8.97,10.35,11.7): p.seam(f&(np.abs(s-a)<.016)&(z>1.45)&(z<3.5),.6)
    d=f&rr(m,z,2.63,3.22,1.56,3.50,.05); p.seam(d&~rr(m,z,2.665,3.185,1.60,3.46,.04),.5); [p.put(f&(np.abs(m-c)<.03)&(z>1.1)&(z<3.1),(196,198,196)) for c in (2.56,3.29)]; p.win(f,m,1.84,2.48,2.74,3.40,.10,frame=.05,lit=False)
    alex(p,f&(z>2.05),u,z,8.0,2.28,.86); [p.put(f&(s>a)&(s<a+.34)&(z>3.66)&(z<3.74),(60,64,68)) for a in (9.7,10.25,10.8,11.35,11.9)]
    p.word(f,u,5.2,7.9,1.18,1.28,(200,206,208),size=.05,much=.5); p.word(f,u,11.2,12.6,1.16,1.32,(200,206,208),size=.06,much=.45)
    for e,m_,g,yy in ends(p,L,2.0,.22):
        h=(p.nx*e>.10)&(m_<1.9); fr=h&(ay<1.17); p.put(fr&(z>1.41),BL); w=fr&(z>2.72)&(z<3.64)&(ay<1.12); p.put(w,(24,26,29),.25); i=w&(z>2.79)&(z<3.57)&(ay<1.06); p.glass(i,False,(62,74,82)); p.put(i&(z>3.28),(150,158,160),.3); p.put(i&(z<2.95),(44,50,56),.3); p.put(w&(yy<-.10)&(yy>-.92)&(z>3.36)&(z<3.56),(36,34,32)); p.word(w,yy,-.86,-.16,3.41,3.51,(236,160,48),size=.05,much=.45); p.put(w&(np.abs(yy-.35+(z-2.8)*.5)<.028)&(z<3.3),(12,12,14))
        p.put(fr&rr(yy,z,-.24,.24,2.44,2.70,.03),BK,.3); p.put(fr&(np.hypot(ay,z-2.57)<.09),(232,232,222),.1); alex(p,fr&(z>2.05),yy,z,-.66,2.08,.27); MK.fit(p,fr,yy,z,-.17,.17,1.68,1.84,"223",W_,bold=.015)
        le=fr&(ay>.66)&(z>1.54)&(z<1.88); p.put(le,BK,.2); p.put(le&(np.hypot(ay-.80,z-1.71)<.115),(180,184,184),.1); p.put(le&(np.hypot(ay-1.03,z-1.71)<.10),(190,192,188),.1); light(p,e,fr,np.hypot(ay-.90,z-1.71),.12); corner(p,e,1.71,y0=1.18,y1=1.42,L=L); p.put(h&(z<1.41),BK)
    p.weather(3.6,dirt=.9)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03)
    box(1.2,L-1.2,-1.35,1.35,.74,.92,(52,54,56),.8,.02)
    for X in (L/2-5.18,L/2+5.18): lbogie(X,2.7,d=1.10,frame=(58,58,57),beam=(.54,.82),y=1.08)
    box(L/2-2.9,L/2+2.9,-1.28,1.28,.34,.92,(64,66,66),.7,.08); [box(L/2+a,L/2+a+.04,s*1.285-.01,s*1.285+.01,.38,.88,(40,41,42)) for a in (-1.5,0,1.5) for s in (-1,1)]
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,BK,plough=None,z=(.72,1.38),depth=(.48,.72),reach=.46); plough(at(.58),e,(54,56,58),(40,42,44),wt=1.30,wb=1.08,top=.72,bottom=.16,lean=.06,depth=.9,slope=.5); steps(at(2.93),1.36,(.34,.58),(70,72,74)); horn(at(2.9),.35,4.28,e); horn(at(2.9),-.35,4.28,e)
    at=lambda s:L-s; rg=lambda a,b,*r,**k:box(at(b),at(a),*r,**k); rg(3.9,5.1,-.62,.62,4.20,4.25,(70,74,78),.7,.02); rg(5.5,5.9,-.35,.35,4.2,4.34,(58,60,62),.6,.03); rg(9.44,12.28,-.92,.92,4.06,4.28,(120,124,126),.6,.05); [prim("cyl",(at(a),0,4.285),(1.1,1.1,.03),(46,48,50),.7) for a in (10.15,11.55)]; [rg(a,a+.9,-.5,.5,4.22,4.28,(140,144,146),.6,.03) for a in (13.2,14.4)]
if __name__=="__main__": show(loco,L)

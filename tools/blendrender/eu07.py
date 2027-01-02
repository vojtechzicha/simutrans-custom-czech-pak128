# PKP Intercity EU07 (Pafawag / HCP 4E), 15.915 m. Doors, windows and louvres solved on "EU07-188", the face, lamps and roof after "2023-01-01 Locomotive
# EU07-331 at Lublin Główny", "EU07-302 z TLK Zefir na Dębinie" and "EU07-092 Kraków Główny - Maj 2023" (Wikimedia Commons). Places of the bogies estimated.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=15.915; S_=(190,193,195); B_=(36,54,160); OR=(228,92,40); DK=(66,66,66)
SEC=polysec([(1.45,1.20),(1.475,1.5),(1.48,3.30),(1.43,3.42),(1.22,3.62),(.8,3.79),(0,3.87)])
PZ=[1.20,1.52,2.45,2.60,3.30,3.42,3.62,3.79,3.87]; PM=[.50,.50,.46,.50,.64,.60,.84,1.25,2.1]; D0=(.30,3.0,.15)
def nose(z): return float(np.interp(z,PZ,PM))
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); s=L-x; u=np.where(p.y>0,L-x,x); p.put(z>0,S_); p.put(f&(z>3.24),B_)
    c=L*.5-1.6; d=np.where(u<c,c-u-.4,u-c-3.3); q=f&(z>1.56)&(z<2.30); k=np.clip(d/2.2,0,1); p.put(q&(d>0)&(((np.mod(u,.20)-.10)**2+(np.mod(z,.20)-.10)**2<(.02+.15*k)**2)|(k>.95)),B_); p.put(q&(m<2.5),B_); p.put(f&(z>1.44)&(z<1.56),(226,222,204)); p.put(f&(z<1.44),(150,150,146))
    e=letters(p,f,u,z,c-.2,1.62,.66,"iC",OR,.62,.12); E_=np.hypot((u-e-.30-.12*(z-1.95))/.30,(z-1.95)/.33); p.put(f&(E_<1)&(E_>.62)&~((u>e+.38)&(np.abs(z-1.95)<.12)),B_); MK.fit(p,f,u,z,c+1.4,c+3.1,1.67,1.87,"PKP INTERCITY",(44,56,120),slant=.15,bold=.02)
    for zz in (1.86,2.16,2.46): p.seam(f&(np.abs(z-zz)<.015),.8)
    for a,b,lv in ((2.80,3.24,0),(3.74,5.12,1),(5.66,6.08,0),(6.78,8.10,1),(8.50,9.84,1),(10.50,10.92,0),(11.30,12.76,1)):
        if lv: q=f&(s>a)&(s<b)&(z>2.50)&(z<3.16); p.put(q,(52,52,52),.7); p.put(q&(np.mod(z,.115)<.045),(128,130,128))
        else: p.win(f,s,a,b,2.52,3.16,.07,frame=.04,lit=False)
    d=f&rr(m,z,1.66,2.38,1.48,3.24,.05); p.seam(d&~rr(m,z,1.695,2.345,1.52,3.20,.04),.5); p.win(f,m,1.80,2.24,2.48,3.12,.06,frame=.04,lit=False); p.win(f,m,.72,1.38,2.50,3.14,.05,frame=.04,lit=False); [p.put(f&(np.abs(m-c_)<.032)&(z>1.1)&(z<2.9),(206,208,206)) for c_ in (1.56,2.48)]
    p.put(z>3.34,DK); p.seam(np.abs(z-3.35)<.02,.6)
    for e_,m_,g,yy in ends(p,L,1.7,.16):
        ay=p.ay; h=(p.nx*e_>.05)&(m_<.9)&(z<3.34); p.put(h,B_); p.put(h&(z>2.24)&(z<2.37)&(ay>.42),(226,228,228)); p.put(h&(z<1.52),(186,186,178)); p.put(g&(ay<.36)&(z>1.98)&(z<2.42),(28,30,34)); [p.put(g&(np.hypot(yy-a,z-b)<.09),(16,17,18),.25) for a,b in ((-.16,2.18),(.16,2.26),(.02,2.08))]
        for a,b in ((.07-.34,.27),): w=g&rr(yy,z,-.27,.27,2.64,3.26,.05); p.put(w,(40,44,70),.3); i=g&rr(yy,z,-.23,.23,2.68,3.22,.04); p.glass(i,False,(64,76,84)); p.put(i&(z>3.0),(150,160,160),.3)
        for s_ in (-1,1): w=h&rr(yy*s_,z,.36,1.27,2.64,3.24,.06); p.put(w,(40,44,70),.3); i=h&rr(yy*s_,z,.40,1.23,2.68,3.20,.05); p.glass(i,False,(64,76,84)); p.put(i&(z>2.98),(150,160,160),.3); p.put(i&(z<2.82),(44,50,56),.3); p.put(i&(np.abs(yy*s_-.62+(z-2.7)*.35)<.026),(12,12,14))
        for a,r_ in ((1.0,.25),): D=np.hypot(ay-a,z-1.78); q=h&(D<r_); p.put(q,(46,48,54),.4); p.put(h&(D<r_-.045),(206,206,196),.15); p.put(h&(np.hypot(ay-a+.09,z-1.78)<.085),(160,38,34),.1); p.put(h&(np.hypot(ay-a-.08,z-1.78)<.10),(226,228,218),.1)
        a=1.08 if e_>0 else .91; light(p,e_,h,np.hypot(ay-a,z-1.78),.10,off=(206,208,200),key=False); p.k[h&(np.hypot(ay-a,z-1.78)<.17)]=(0,0,1) if e_>0 else (1,0,1); corner(p,e_,1.78,y0=1.25,y1=1.46,L=L); MK.fit(p,g,yy,z,-.36,.36,1.72,1.88,"EU07-331",(222,224,222),bold=.012); letters(p,h,yy,z,.56,2.235,.15,"iC",OR,.62,.12)
    p.weather(3.3,dirt=1.0)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); P_=(112,46,46)
    box(.75,L-.75,-1.36,1.36,1.02,1.22,(70,68,64),.8,.02)
    for X in (L/2-3.95,L/2+3.95): lbogie(X,3.05,d=1.25,frame=(70,68,64),beam=(.58,.88),y=1.12)
    box(L/2-1.6,L/2+1.6,-1.22,1.22,.40,1.02,(78,78,74),.8,.05)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,(150,148,142),plough=None,z=(.74,1.50),depth=(.46,.62),reach=.46); plough(at(.50),e,(118,112,104),(92,88,82),wt=1.28,wb=1.12,top=.72,bottom=.17,lean=.05,depth=.35,slope=.4); steps(at(2.02),1.42,(.38,.62,.86,1.1),(74,72,68),.5)
        prim("cyl",(at(.98),0,3.72),(.62,.50,.50),DK,.5,axis="x"); prim("cyl",(at(.66),0,3.72),(.03,.46,.46),(150,150,146),.4,axis="x"); prim("cyl",(at(.645),0,3.72),(.03,.36,.36),(232,232,222),.1,axis="x"); [horn(at(1.05),s*.46,3.82,e) for s in (-1,1)]
        bx(1.0,2.4,-.42,.42,3.84,4.06,(74,74,74),.6,.08); diamond(at(4.3),3.86,WIRE if e<0 else None,col=P_,head=(150,142,110))
    [box(6.3+k*1.15,7.3+k*1.15,-.78,.78,3.80,4.02,(104,106,106),.6,.03) for k in range(3)]; [box(6.3+k*.23,6.38+k*.23,-.66,.66,4.02,4.04,(40,41,42),.6) for k in range(15)]; busbar([(5.3,.55),(6.1,.9),(9.9,.9),(10.6,.55)],P_,(3.86,4.16))
if __name__=="__main__": show(loco,L)

# PKP Intercity EP09 (Pafawag 104E), 16.74 m. Doors, windows and louvres solved on "PKP Intercity EP09-047, Kraków Główny, 2024 (01)" and "EP09-027 …
# (02)", the face after the same, the old paint of EP09-046 after "6.07.2024, Katowice, EP09-046", "EP09-046 przejazdem przez stację Pyskowice (2024)"
# and "2025-02-19 EP09 (historical livery)" (Wikimedia Commons). The places of the bogies are estimated.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=16.74; O={}
SEC=polysec([(1.43,.98),(1.465,1.3),(1.48,1.6),(1.47,3.40),(1.43,3.52),(1.12,3.82),(1.0,3.86),(0,3.90)])
PZ=[.98,1.48,2.30,2.6,3.46,3.54,3.80,3.90]; PM=[.56,.54,.44,.52,.86,.94,1.16,1.5]; D0=(.16,5.5,.05)
def nose(z): return float(np.interp(z,PZ,PM))
S_=(196,199,200); B_=(36,56,176); OR=(228,92,40); GY=(120,124,128)
def ic(p,m,u,f):
    z=p.z; p.put(z>0,S_); p.put(f&(z>3.30),B_); p.put(z<1.44,GY); c=L*.5-2.5; d=np.where(u<c,c-u-.5,u-c-3.6); q=f&(z>1.52)&(z<2.34); k=np.clip(d/2.2,0,1); p.put(q&(d>0)&(((np.mod(u,.20)-.10)**2+(np.mod(z,.20)-.10)**2<(.02+.15*k)**2)|(k>.95)),B_); p.put(q&(m<2.9),B_); p.put(~f&(z>1.46)&(z<3.52),B_)
    e=letters(p,f,u,z,c-.2,1.58,.74,"iC",OR,.62,.12); D=np.hypot((u-e-.34-.12*(z-1.95))/.34,(z-1.95)/.37); p.put(f&(D<1)&(D>.64)&~((u>e+.42)&(np.abs(z-1.95)<.14)),B_); MK.fit(p,f,u,z,c+1.5,c+3.3,1.66,1.88,"PKP INTERCITY",(44,56,120),slant=.15,bold=.02); return dict(roof=(152,156,158),beam=(140,144,147),num=WHITE,logo=True,lamp=(206,209,210),panto=(150,52,44),plough=(150,154,156),bar=(196,200,202))
def rodzyn(p,m,u,f): z=p.z; Y_=(236,154,30); BR=(112,44,34); p.put(z>0,Y_); p.put((z>1.50)&(z<2.26),BR); p.put(~f&(z<1.50),(206,54,34)); MK.fit(p,f,u,z,4.9,5.5,1.9,2.1,"PKP",(214,200,180),bold=.02); MK.fit(p,f,u,z,11.4,12.6,1.9,2.1,"EP09-046",(214,200,180),bold=.02); return dict(roof=(126,128,128),beam=(206,54,34),num=(228,222,212),lamp=(198,194,186),panto=(120,48,42),plough=(40,42,44),bar=(160,80,50),round=True)
PAINT=dict(intercity=ic,rodzyn=rodzyn)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(PAINT[LIV](p,m,u,f)); p.put(z>3.50,O["roof"]); p.seam((np.abs(z-3.51)<.02),.55)
    for c in (4.12,6.2,8.37,L-6.2,L-4.12):
        a=np.abs(x-c)<.21; p.put(f&a&(z>2.50)&(z<3.20),(44,45,46),.6); p.put(f&a&(z>2.53)&(z<3.17)&(np.mod(z,.10)<.045)&(np.abs(c-6.2)>.1),(150,152,150))
    d=f&rr(m,z,1.77,2.44,1.50,3.42,.05); p.seam(d&~rr(m,z,1.805,2.405,1.54,3.38,.04),.5); p.win(f,m,.98,1.52,2.52,3.28,.06,frame=.04,fcol=(206,208,208) if LIV=="intercity" else (40,41,42),lit=False); [p.put(f&(np.abs(m-c)<.032)&(z>1.1)&(z<3.2),(214,217,217)) for c in (1.68,2.54)]
    p.word(f,u,6.0,7.4,1.20,1.32,(206,210,212),size=.05,much=.5); p.put(f&(np.abs(z-1.46)<.025)&(LIV=="intercity"),WHITE)
    for e,m_,g,yy in ends(p,L,1.9,.30):
        ay=p.ay
        for s in (-1,1): w=g&rr(yy*s,z,.08,1.26,2.60,3.40,.09); p.put(w,(24,25,27),.3); i=g&rr(yy*s,z,.13,1.21,2.65,3.35,.08); p.glass(i,False,(64,76,84)); p.put(i&(z>3.08),(150,160,160),.3); p.put(i&(z<2.82),(44,50,56),.3); p.put(i&(np.abs(yy*s-.55-(z-2.6)*.5)<.026)&(z<3.1),(12,12,14))
        p.put(g&(np.abs(z-2.10)<.022)&(ay<.55),O["bar"])
        for s in (-1,1):
            q=g&(rr(yy*s,z,.60,1.14,1.56,1.90,.12) if "round" not in O else (np.hypot(yy*s-.86,z-1.80)<.27)); p.put(q,O["lamp"],.3); p.put(g&(np.hypot(yy*s-.99,z-(1.73 if "round" not in O else 1.80))<.10),(190,194,190),.1); p.put(g&(np.hypot(yy*s-.74,z-(1.73 if "round" not in O else 1.80))<.085),(168,40,36),.1)
        zl=1.73 if "round" not in O else 1.80; a=.99 if e>0 else .74; light(p,e,g,np.hypot(ay-a,z-zl),.10,off=(190,194,188),key=False); p.k[g&(np.hypot(ay-a,z-zl)<.17)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,zl,y0=1.25,y1=1.46,L=L)
        MK.fit(p,g,yy,z,-.42,.42,*((1.56,1.74) if "round" not in O else (2.06,2.26)),"EP09-047" if LIV=="intercity" else "EP09-046",O["num"],bold=.012)
        O.get("logo") and letters(p,g,yy,z,.62,2.06,.26,"iC",OR,.62,.12)
    p.weather(3.4,dirt=.9)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,lambda x,y,z:z<np.interp(np.minimum(x,L-x),[2.3,2.7],[.90,1.16]),dx=.03); rf=O["roof"]; P_=O["panto"]
    for X in (L/2-4.3,L/2+4.3): lbogie(X,2.85,frame=(92,88,78) if LIV=="intercity" else (66,65,63),beam=(.56,.84),y=1.08)
    under(L/2-2.3,L/2+2.3,.38,1.0,1.28,(84,84,80),3)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,O["beam"],plough=None,z=(.56,1.46),depth=(.52,.72),reach=.50); plough(at(.56),e,O["plough"],tuple(int(c*.8) for c in O["plough"]),wt=1.34,wb=1.16,top=.60,bottom=.16,lean=.04,depth=.3,slope=.4); steps(at(2.1),1.38,(.38,.62,.86),(70,72,74))
        bx(.94,1.55,-.42,.42,3.66,4.24,rf,.5,.10); prim("cyl",(at(.93),0,3.99),(.05,.42,.42),(190,190,184) if LIV=="rodzyn" else (170,174,176),.4,axis="x"); prim("cyl",(at(.90),0,3.99),(.04,.28,.28),(232,232,220),.1,axis="x"); [horn(at(1.52),s*.70,3.97,e) for s in (-1,1)]
        bx(1.7,2.75,-.75,.75,3.86,4.20,(64,68,72),.7,.05); pantograph(at(4.3),-e,3.88,WIRE if e<0 else None,col=P_,upper=(104,106,108))
    for c in np.arange(3.2,L-3.1,.42): [prim("cyl",(c,s*1.16,3.92),(.10,.10,.12),(178,180,178),.6) for s in (-1,1)]
    busbar([(5.4,.3),(7.0,.3),(L/2,-.2),(L-7.0,.3),(L-5.4,.3)],(150,104,70),(3.90,4.24)); [box(L/2+a,L/2+a+1.1,-.7,.7,3.88,4.04,tuple(int(c*.85) for c in rf),.6,.03) for a in (-2.3,1.1)]; [insulator(a,b,3.9,4.30,(190,190,184),.22) for a,b in ((7.6,.55),(9.3,-.55))]
if __name__=="__main__": show(loco,L)

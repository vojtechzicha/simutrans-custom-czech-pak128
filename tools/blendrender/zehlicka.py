# The centre-cab Škodas "Žehlička": ČD 111, 113 and 210, 14.4 m. Every measure off the maker's type drawing of the 113 (E 426.0, vlaky.net): 14400 over
# the buffers, frame 13160 long and 1500 high, bogies 6300 apart, wheelbase 2800, wheels 1050; hoods, louvres and paints after "111006", "Cd111-033-7a",
# "Lokomotiva řady 210", "Žehlička v Tišnově", "Loko113001", "E 426.003 in Tábor" (Commons) and 111 011 on zeleznicnipoklady.cz.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=14.4; NUM=FAM.split("/")[1]; O={}; CR=(222,212,166)
def scheme(body,band=None,cab=CR,frame=(40,41,43),vee=True,z=(2.10,2.42),**k): return dict(dict(body=body,band=band,cab=cab,frame=frame,vee=vee,bz=z,rail=(206,208,206),roof=(150,142,116) if cab==CR else tuple(int(c*.72) for c in cab)),**k)
LV=dict(najbrt2=dict(najbrt=True,body=SKY,cab=NAVY,frame=NAVY,rail=(214,217,218),roof=NAVY,win=WHITE),
        najbrt1_2=dict(trap=True,body=(212,215,216),cab=(212,215,216),frame=(62,64,67),rail=(214,217,218),roof=(150,152,148),win=(60,62,66)),
        modrokremova=scheme((26,74,156),CR),cervenozluta=scheme((182,26,32),(232,178,40),cab=(232,206,120)),oranzovokremova=scheme((220,72,28),(226,214,180),cab=(226,206,160),vee=False,rail=(226,178,34),z=(2.16,2.38)),
        zelenokremova=scheme((26,98,74),(216,218,200),frame=(112,106,94)),csdzelenokremova=scheme((20,84,54),None,vee=False,frame=(122,118,106),rail=(216,218,214)))
# the number on the plates, where the paint is known from one locomotive
NO={("111","csdzelenokremova"):"E 458.1011",("111","najbrt1_2"):"111 010",("113","oranzovokremova"):"E426 0001",("113","zelenokremova"):"113 003-8",("113","csdzelenokremova"):"E 426.0002",("210","modrokremova"):"210 021-2",("210","cervenozluta"):"210 059"}.get((NUM,LIV),NUM)
def bands(p,z,m=None):
    o=O
    if o.get("najbrt"): p.put(z>0,SKY); p.put(z<1.95,WHITE); p.put((z>2.62)&(z<2.82),WHITE); p.put(z>=2.82,NAVY)
    else: p.put(z>0,o["body"]); o.get("band") and p.put((z>o["bz"][0])&(z<o["bz"][1]),o["band"])
def hood(e):
    X0,X1=(L-5.93,L-1.23) if e>0 else (1.23,5.93); at=lambda a:(L-a if e>0 else a)
    def paint(p):
        x,z=p.x,p.z; m=(L-x) if e>0 else x; f=p.flank; fr=p.nx*e>.5; yy=p.y*e; ay=p.ay; bands(p,z)
        if O.get("trap"): q=f&(z>1.62)&(z<2.80)&(m>1.7+(z-1.62)*.6); p.put(q,SKY); p.put(q&(z>2.25),NAVY)
        for a,b in ((2.30,2.84),(2.96,3.50),(3.62,4.16),(4.26,4.82)): louvre(p,f&(m>a)&(m<b)&(z>2.45)&(z<2.85),z,.085,tuple(int(c*.35) for c in (SKY if O.get("najbrt") else O["body"])),tuple(int(c*.92) for c in (WHITE if O.get("najbrt") else O["body"])))
        w=f&(m>1.52)&(m<1.90)&(z>2.48)&(z<2.80); p.put(w,(34,36,38),.3)
        g=fr&rr(yy,z,-.28,.28,2.56,2.84,.05); p.put(g,(34,36,38),.3); [p.put(g&(np.hypot(yy-s*.13,z-2.70)<.10),(220,222,214),.1) for s in (-1,1)]
        if O.get("vee"): [p.put(fr&(np.abs(z-zz)<.042)&(ay<w_+(z-zz)*.5),O["band"]) for zz,w_ in ((2.02,.66),(1.88,.52),(1.74,.38))]; p.put(fr&(z>O["bz"][0])&(z<O["bz"][1]),O["band"])
        if LIV=="csdzelenokremova" and NUM=="113": p.put(fr&(z>2.10)&(z<2.34),(232,92,36))            # the warning stripe of 113.002 (Železničář 11/2023)
        if LIV=="oranzovokremova": [p.put(fr&(np.abs(z-zz)<.032)&(ay<w_+(z-zz)*.8),O["band"]) for zz,w_ in ((2.06,.72),(1.94,.56))]
        p.seam(fr&((np.abs(ay-.55)<.012)|(ay<.012))&(z>1.55)&(z<2.5),.6); cdlogo(p,fr,yy,z,-.92,2.54,.26,WHITE if not O.get("trap") else (28,48,112))
        for zz in (1.98,1.70): D=np.hypot(ay-.96,z-zz); p.put(fr&(D<.135),(52,54,54),.35); zz==1.70 and p.put(fr&(D<.095),(180,42,36) if e<0 else (92,40,38),.1)
        light(p,e,fr,np.hypot(ay-.96,z-1.98),.10,off=(190,192,186),key=False); k=1.98 if e>0 else 1.70; p.k[fr&(np.hypot(ay-.96,z-k)<.17)]=(0,0,1) if e>0 else (1,0,1); p.k[f&(m<1.55)&(np.abs(z-k)<.13)]=np.array((0,0,1) if e>0 else (1,0,1))*.45
        p.weather(2.9,light=.04,dirt=1.0)
    S=polysec([(1.20,1.49),(1.22,1.6),(1.23,2.86),(1.18,2.94),(0,2.97)]); fa=lambda z:(1.30-.07*(z-1.5)/1.45)
    hull(S,(lambda z:(L-fa(z),.06,6,0)) if e>0 else (lambda z:(5.95,.03,8,0)),(lambda z:(fa(z),.06,6,0)) if e<0 else (lambda z:(L-5.95,.03,8,0)),paint,None,dx=.03)
    bd=SKY if O.get("najbrt") or O.get("trap") else O["body"]; top=NAVY if O.get("najbrt") else tuple(int(c*.9) for c in O["body"]); wl=WHITE if O.get("najbrt") else bd
    for s in (-1,1):                                                             # the sloping boxes beside the hood, lower part white with Najbrt
        A,B,C=at(2.15),at(3.60),at(4.98); y0,y1=s*1.18,s*1.46; o=(0,1,2,3) if (s<0)==(e<0) else (3,2,1,0); zA,zB=1.84,2.44
        zc=1.95; quads([(A,y1,1.49),(C,y1,1.49),(C,y1,zc),(A+(B-A)*(zc-zA)/(zB-zA),y1,zc)],[o],wl)
        quads([(A,y1,1.49),(A+.001,y1,1.49),(A+(B-A)*(zc-zA)/(zB-zA),y1,zc),(A,y1,zA)],[o],wl); quads([(A+(B-A)*(zc-zA)/(zB-zA),y1,zc),(C,y1,zc),(C,y1,zB),(B,y1,zB)],[o],bd)
        r=(3,2,1,0) if (s<0)==(e<0) else (0,1,2,3); quads([(A,y0,zA),(A,y1,zA),(B,y1,zB),(B,y0,zB)],[r],bd); quads([(B,y0,zB),(B,y1,zB),(C,y1,zB),(C,y0,zB)],[r],bd); quads([(A,y0,1.49),(A,y1,1.49),(A,y1,zA),(A,y0,zA)],[r],wl)
        for a,b,z0,z1 in ((3.66,4.20,1.60,2.34),(4.32,4.86,1.60,2.34),(2.98,3.46,1.58,1.92)):
            c=(a+b)/2; box(min(at(a),at(b)),max(at(a),at(b)),y1-.006 if s>0 else y1-.012,y1+.012 if s>0 else y1+.006,z0,z1,tuple(int(v*.50) for v in bd),.7); [box(min(at(a),at(b)),max(at(a),at(b)),y1-.02,y1+.02,zz,zz+.035,tuple(int(v*.95) for v in (wl if zz<1.95 else bd)),.6) for zz in np.arange(z0+.04,z1-.02,.085)]
        a,b=5.02,5.90; box(min(at(a),at(b)),max(at(a),at(b)),min(y0,y1),max(y0,y1),1.49,1.95,wl,.5); box(min(at(a),at(b)),max(at(a),at(b)),min(y0,y1),max(y0,y1),1.95,2.90,bd,.5); [box(min(at(5.14),at(5.78)),max(at(5.14),at(5.78)),y1-.02,y1+.02,zz,zz+.045,tuple(int(v*(.50 if k%2 else .95)) for v in (wl if zz<1.95 else bd)),.6) for k,zz in enumerate(np.arange(1.64,2.84,.055))]
    [box(min(at(a),at(b)),max(at(a),at(b)),-.9,.9,2.96,3.03,top,.6,.02) for a,b in ((1.55,2.7),(2.85,4.0),(4.2,5.6))]
def cab():
    X0,X1=5.90,8.50; CC=O["cab"]; W_=O.get("win",CC)
    def paint(p):
        z,f=p.z,p.flank; u=np.where(p.y>0,X1-p.x,p.x-X0); fr=~f; bands(p,z); LIV in("modrokremova","cervenozluta","oranzovokremova") and p.put(z<2.9,O["body"]); up=z>2.90; p.put(up,CC); O.get("trap") and p.put((z<2.8)&f,SKY)
        for a,b in ((.14,.55),(1.38,1.88),(1.98,2.44)): q=f&(u>a)&(u<b)&(z>2.98)&(z<3.62); p.put(q,W_); p.glass(f&(u>a+.05)&(u<b-.05)&(z>3.03)&(z<3.57),False,(70,82,88))
        d=f&(u>.66)&(u<1.28)&(z>1.56)&(z<3.64); p.seam(d&~((u>.70)&(u<1.24)&(z>1.6)&(z<3.6)),.5); p.glass(f&(u>.76)&(u<1.18)&(z>2.86)&(z<3.54),False,(64,76,82)); [p.put(f&(np.abs(u-c)<.03)&(z>1.5)&(z<2.9),(206,208,206)) for c in (.60,1.34)]; (None if O.get("najbrt") else (p.put(f&(u>1.46)&(u<2.24)&(z>2.34)&(z<2.55),(216,212,206)),p.put(f&(u>1.485)&(u<2.215)&(z>2.365)&(z<2.525),(178,32,38)),MK.fit(p,f,u,z,1.54,2.16,2.39,2.50,NO,WHITE,bold=.012)))
        for s in (-1,1): q=fr&rr(p.y*s,z,.07,1.16,3.0,3.62,.05); p.put(q,W_); i=fr&rr(p.y*s,z,.12,1.11,3.05,3.57,.04); p.glass(i,False,(70,82,88)); p.put(i&(z>3.36),(150,160,160),.3)
        cdlogo(p,f,u,z,1.62,2.56,.24,WHITE); p.weather(3.7,dirt=.7)
    S=polysec([(1.44,1.49),(1.46,1.7),(1.46,2.92),(1.30,3.72),(0,3.74)]); en=lambda z:.16*np.clip((z-2.92)/.8,0,1); hull(S,lambda z:(X1-en(z),.05,6,0),lambda z:(X0+en(z),.05,6,0),paint,None,dx=.03)
    rf=O["roof"]; box(X0+.02,X1-.02,-1.42,1.42,3.73,3.88,rf,.6,.04)
def make():
    O.clear(); O.update(LV[LIV]); fr=O["frame"]; R_=O["rail"]; box(.69,L-.69,-1.47,1.47,.98,1.50,fr,.6,.02); box(.9,L-.9,-1.475,1.475,1.44,1.49,tuple(min(255,int(c*1.3)) for c in fr),.6); [box(1.2+1.5*k,1.23+1.5*k,s*1.475-.01,s*1.475+.01,1.0,1.46,tuple(int(c*.7) for c in fr),.7) for k in range(9) for s in (-1,1)]
    hood(1); hood(-1); cab()
    def side(p):                                                                # the frame's sides: lines and, on 113 001, the operator's name
        z,f=p.z,p.flank; u=np.where(p.y>0,L-p.x,p.x); p.put(z>0,fr); [p.put(f&(np.abs(u-1.2-1.5*k)<.014),tuple(int(c*.7) for c in fr)) for k in range(9)]; p.put(z>1.455,tuple(min(255,int(c*1.3)) for c in fr))
        if LIV=="oranzovokremova": p.put(f&((np.abs(z-1.40)<.012)|(np.abs(z-1.05)<.012)),(206,208,208)); cdlogo(p,f,u,z,4.55,1.07,.33,WHITE); MK.fit(p,f,u,z,5.25,6.75,1.16,1.34,"České dráhy",WHITE,bold=.02)
    hull(polysec([(1.476,.99),(1.484,1.0),(1.484,1.485),(1.476,1.495)]),lambda z:(L-.69,.02,8,0),lambda z:(.69,.02,8,0),side,None,dx=.03,name="frame")
    for X in (L/2-3.15,L/2+3.15): lbogie(X,2.8,d=1.05,frame=(62,60,57),beam=(.48,.76),y=1.05)
    box(L/2-.9,L/2+.9,-1.15,1.15,.40,.98,(52,52,52),.8,.05); steps(L/2+.35,1.44,(.42,.66,.90),YEL,.45)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,fr,width=1.40,depth=(.66,.90),z=(.62,1.50),reach=.64,tank=1.45,plough=O.get("plough",YEL)); steps(at(1.15),1.36,(.40,.66,.92,1.18),YEL,.45)
        numplate(at(.60),e,.38,1.27,.18,NO,(178,32,38))
        for s in (-1,1):                                                         # handrails of the platform
            rod((at(.74),s*1.30,1.5),(at(.74),s*1.30,2.28),.05,R_); rod((at(.74),s*1.30,2.28),(at(.74),s*.42,2.28),.05,R_); rod((at(.74),s*.42,2.28),(at(.74),s*.42,1.5),.05,R_); rod((at(.74),s*1.30,1.9),(at(.74),s*.42,1.9),.04,R_); rod((at(.74),s*1.30,2.28),(at(1.12),s*1.42,1.5),.05,R_); rod((at(1.85),s*1.44,1.5),(at(1.75),s*1.44,2.34),.05,R_)
    horn(8.3,.95,3.98,1); pantograph(7.55,-1,3.88,WIRE,col=(84,70,62),reach=1.45)
if __name__=="__main__": show(make,L)

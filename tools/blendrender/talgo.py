# Talgo VI of Leo Express, articulated, 3.365 m high and 2.94 m wide, one pair of wheels under every joint. Openings off the vagonWEB drawings T6-00..12
# (the intermediate cars are 13.14 m, drawn at 13.1 so that the couplings fall on whole lengths of 6), paint after the photographs "Talgo VI of Leo
# Express" (Wikimedia Commons). a = carunits / 6 of a car from its front as in the old tables, u = metres from the left as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
W_=(222,223,220); RF=(160,165,168); SH=(140,145,149); OG=(224,100,22); TX=(50,53,56); SK=(40,43,46); GN=(70,160,60)
KIND=["TG6","TA6","TC6","TB6","TB6R","TB6Z"]; ML=dict(TG6=12.2,TB6Z=12.4); NEXT=dict(TG6=True,TB6Z=False)
WIN4=[(1.31,1.85),(2.13,2.66),(2.94,3.42),(3.70,4.23)]; WIN6=[(1.15,1.55),(1.73,2.15),(2.50,2.91),(3.25,3.66),(4.01,4.43),(4.76,5.17)]; WZ=[(1.74,2.44),(2.64,3.33),(3.53,4.18)]
SEC=section([(.44,1.40),(.86,1.455),(2.60,1.47),(2.92,1.43)],3.365,2.6)
def leo(p,q,u,z,u0,z0,h):
    """three orange dots, the slash under them, "leo" over "express"; h = the height of it all"""
    for a,b in ((.07,.88),(.28,.74),(.49,.60)): p.put(q&(np.hypot(u-u0-a*h,z-z0-b*h)<h*.083),OG)
    a=(u-u0)/h; b=(z-z0)/h; p.put(q&(np.abs(b-.10-a*.62)<.085)&(a>.0)&(a<.56),OG); letters(p,q,u,z,u0+h*.72,z0+h*.50,h*.46,"leo",TX,.62); letters(p,q,u,z,u0+h*.72,z0,h*.42,"express",TX,.60)
def paint(p,k,L):
    x,z,f=p.x,p.z,p.flank; m=L-x; c=m/L*6; u=np.where(p.y>0,m,x); left=p.y>0; ay=p.ay; p.put(z>0,W_); p.put(z<.86,SK); p.put(z>2.96,RF); p.put((z>2.86)&(z<2.98),SH); K6=L/6; at=lambda a,b: np.where(left,a,L-b)
    p.put(~f,(34,35,38)); q=f&(z>.9)
    if k in("TA6","TB6","TC6","TB6R","TB6Z"):
        W=WIN6 if k=="TB6R" else WZ if k=="TB6Z" else WIN4; p.seam(f&(np.abs(z-1.42)<.012),.8)
        for a,b in W: p.win(f,m,a*K6,b*K6,1.52,2.46,.12,frame=.05,fcol=(30,32,35),lit=True)
        d={"TA6":(4.66,5.22),"TB6":(4.66,5.22),"TB6Z":(.72,1.26)}.get(k)
        if d: a,b=d[0]*K6,d[1]*K6; p.put(f&(m>a)&(m<b)&(z<2.86)&(z>.46),OG,.4); e=np.minimum(m-a,b-m); p.put(f&(e>-.03)&(e<.04)&(z<2.86),(96,46,20)); g=(a+b)/2; p.win(f,m,g-.26,g+.26,1.55,2.5,.16,frame=.04,fcol=(34,35,37),lit=True)
        if k=="TB6": leo(p,q,u,z,at(.35,2.05),1.28,.56)
        if k=="TC6": letters(p,q,u,z,at(9.85,12.0),1.86,.44,"BISTRO",OG,.62)
        if k=="TB6R":                                                       # the network map over the windows, as read
            r=u/K6; li=lambda a,b,za,zb: p.put(q&(r>a)&(r<b)&(np.abs(z-(za+(zb-za)*(r-a)/(b-a)))<.085),OG,.4); li(.64,3.64,2.0,2.0); li(3.60,3.86,2.0,2.58); li(3.60,3.86,2.0,1.40); li(3.84,5.2,2.58,2.58); li(3.84,5.45,1.40,1.40); [p.put(q&(np.hypot((r-s)*K6,z-w)<.11),(84,88,100)) for s,w in ((.66,2.0),(1.41,2.0),(2.16,2.0),(2.91,2.0),(3.60,2.0),(4.4,2.58),(5.18,2.58),(4.5,1.40),(5.43,1.40))]; [p.word(q&(r>.3),r*K6,s*K6-.55,s*K6+.55,2.66,2.84,c,size=.07) for s,c in ((.66,TX),(1.41,TX),(2.16,OG),(2.91,TX),(4.1,TX),(5.3,TX))]; [p.word(q,r*K6,s*K6-.5,s*K6+.5,1.08,1.24,c,size=.065) for s,c in ((2.9,TX),(3.6,OG),(4.5,TX),(5.3,TX))]
        if k=="TB6Z": [[p.put(q&left&(m>4.78*K6)&(m<5.22*K6)&(z>a)&(z<b),(176,181,184)),p.put(q&left&(m>4.78*K6)&(m<5.22*K6)&(z>a)&(z<b)&(np.mod(z,.11)<.045),(118,123,127))] for a,b in ((1.2,2.02),(2.14,2.9))]
    else:
        leo(p,q&left,u,z,.95,.98,1.66); leo(p,q&~left,u,z,L-5.62,.98,1.62); p.put(q&(c>5.05)&(c<5.86)&(rr(m,z,5.08*K6,5.84*K6,1.30,1.90,.28)),GN); p.word(q,m,5.2*K6,5.75*K6,1.5,1.7,(226,234,224),size=.05)
        for a,b,z0,z1,y_ in ((.60,.92,2.28,2.9,0),(2.85,3.47,2.25,2.9,0),(3.63,3.93,2.25,2.9,0),(2.45,2.80,2.36,2.9,1),(3.02,3.57,2.25,2.9,1),(3.78,4.22,2.02,2.9,1)): g=q&(left==bool(y_))&(m>a*K6)&(m<b*K6)&(z>z0)&(z<z1); p.put(g,(172,177,180)); p.put(g&(np.mod(z,.11)<.045),(112,117,121))
        d=q&rr(m,z,4.47*K6,4.92*K6,1.0,2.84,.05); p.seam(d&~rr(m,z,4.50*K6,4.89*K6,1.04,2.80,.04),.55)
    e={"TG6":1,"TB6Z":-1}.get(k)
    if e:                                                                  # the free end: an orange frame round a white face with the gangway door
        s=p.nx*e>.05; mm=(L-x) if e>0 else x; yy=p.y*e; near=mm<1.5; p.put(near&((mm<.62)|s),W_); r=near&(((mm<.95)&(ay>1.16))|s&(z>2.66)|(z>2.90)&(mm<.95)); p.put(r&(z>.86),OG); p.put(near&s&(z<.90),SK); g=s&(p.nx*e>.6)
        p.put(g&rr(yy,z,-.40,.40,.95,2.62,.06),(128,134,139),.5); p.put(g&rr(yy,z,-.24,.24,1.72,2.48,.06),(36,40,44),.2); [p.put(g&rr(yy,z,a-.20,a+.20,1.66,2.46,.06),(40,48,54),.2) for a in (-.72,.72)]
        light(p,e,s&(z<1.5),np.hypot(ay-.84,z-1.18),.13); corner(p,e,1.18,.98,1.5,.13,1.0,L)
    p.weather(2.96,dirt=.7,light=.1,soot=[],ends=(.5,L-.5))
def car(k):
    L=ML.get(k,13.1)
    def make():
        fr=.42 if k=="TG6" else .16; re=.42 if k=="TB6Z" else .16; t=lambda z: float(np.interp(z,[2.9,3.25,3.365],[0,.05,.3])); E=lambda f:(.30,2.6,.03) if f else (.05,5,0)
        hull(SEC,lambda z:(L-fr-t(z),*E(k=="TG6")),lambda z:(re+t(z),*E(k=="TB6Z")),lambda p:paint(p,k,L),None); box(.9,L-.9,-1.30,1.30,.36,.50,(30,31,33),.9); BL=(28,29,31)
        for e in (1,-1):
            at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**w: box(min(at(a),at(b)),max(at(a),at(b)),*r,**w)
            if (k=="TG6" and e>0) or (k=="TB6Z" and e<0): buffers(at(0),e,z=1.05,y=.875,rect=True,col=(48,49,51),reach=.42); hook(at(.06),e,1.02); hoses(at(.25),e); bx(.30,.55,-1.25,1.25,.56,.94,(46,48,51),.7,.04); lx=at(2.35); [prim("cyl",(lx,s*.78,.45),(.90,.90,.14),(104,98,92),.45,axis="y") for s in (-1,1)]; box(lx-.75,lx+.75,-1.05,1.05,.42,.78,(44,45,47),.8,.05); continue
            [bx(.04*j,.04*j+.04,-1.30-.03*(j%2),1.30+.03*(j%2),.72,2.95+.03*(j%2),BL if j%2 else (46,47,50),.95) for j in range(5)]
            if e<0: [prim("cyl",(0,s*.80,.45),(.90,.90,.14),(104,98,92),.45,axis="y") for s in (-1,1)]; [box(-.52,.52,s*1.02-.12,s*1.02+.12,.34,.74,(44,45,47),.8,.05) for s in (-1,1)]; [prim("cyl",(0,s*1.05,.45),(.30,.30,.10),(86,84,80),.6,axis="y") for s in (-1,1)]
        for c in ((L*.3,L*.7) if k!="TG6" else (L*.25,L*.5,L*.72)): box(c-1.0,c+1.0,-.72,.72,3.33,3.43,(138,143,147),.6,.04); fan(c,0,3.44,.62,(70,74,78))
        r=np.random.default_rng(len(k)*7); x=1.9
        while x<L-2.4: w=r.uniform(.7,1.5); [box(x,x+w,s*1.15-.18,s*1.15+.18,.28,.46,(52,54,57),.8,.03) for s in (-1,1)]; x+=w+r.uniform(.3,.8)
    return make,L
if __name__=="__main__":
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0; L=ML.get(KIND[i],13.1); run([(*car(k),False) for k in KIND[i:]],check=dict(side=(L/2,2.0,L+2.4),photos=[("front",(L+7,-6.5,2.0),(L-3.4,-.1,1.7),40),("left",(L+7,6.5,2.0),(L-3.4,.1,1.7),40),("face",(L+13,0,2.0),(L-1,0,1.8),100),("rear",(-7,-6.5,2.0),(3.4,-.1,1.7),40)]))

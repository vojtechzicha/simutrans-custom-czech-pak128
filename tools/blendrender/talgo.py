# Talgo VI of Leo Express, articulated, 3.365 m high and 2.94 m wide, one pair of wheels under every joint. Openings off the vagonWEB drawings T6-00..12
# (the intermediate cars are 13.14 m, drawn at 13.1 so that the couplings fall on whole lengths of 6), paint after the photographs "Talgo VI of Leo
# Express" (Wikimedia Commons). a = carunits / 6 of a car from its front as in the old tables, u = metres from the left as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
W_=(222,223,220); RF=(160,165,168); SH=(140,145,149); OG=(224,100,22); TX=(50,53,56); SK=(40,43,46); GN=(70,160,60)
KIND=["TG6","TA6","TC6","TB6","TB6R","TB6Z"]; ML=dict(TG6=12.2,TB6Z=12.4); NEXT=dict(TG6=True,TB6Z=False)
SEC=section([(.44,1.40),(.86,1.455),(2.60,1.47),(2.92,1.43)],3.365,2.6)
def bold(p,q,u,z,a,b,z0,h,t,col,fat=.045):
    """lettering as heavy as Leo Express writes it, from a to b"""
    for d,e in ((0,0),(fat,0),(0,fat),(fat,fat)): letters(p,q,u-d,z-e,a,z0,h,t,col,(b-a)/len(t)*5/6/h)
def leo(p,q,u,z,u0,z0,k):
    """three orange dots, the slash under them, "leo" over "express"; k = size, 1 on the generator car ("Talgo VI Bratislava-Petržalka 1")"""
    for a,b in ((.13,1.40),(.48,1.19),(.81,.99)): p.put(q&(np.hypot(u-u0-a*k,z-z0-b*k)<k*.135),OG)
    a=(u-u0)/k; b=(z-z0)/k; t=np.clip(((a-.11)*.80+(b-.09)*.45)/(.80**2+.45**2),0,1); p.put(q&(np.hypot(a-.11-t*.80,b-.09-t*.45)<.105),OG); f=.05*k; bold(p,q,u,z,u0+1.30*k,u0+2.72*k,z0+.84*k,.80*k,"leo",TX,f); bold(p,q,u,z,u0+1.27*k,u0+4.66*k,z0+.05*k,.76*k,"express",TX,f)
def louvre_(p,g,z): p.put(g,(196,198,196)); p.put(g&(np.mod(z,.115)<.05),(96,100,104))
def paint(p,k,L):
    x,z,f=p.x,p.z,p.flank; m=L-x; u=np.where(p.y>0,m,x); left=p.y>0; ay=p.ay; p.put(z>0,W_); p.put(z<.97,SK); p.put(z>3.10,RF); p.seam(np.abs(z-3.10)<.014,.7)
    p.put(~f,(34,35,38)); q=f&(z>.97)
    if k in("TA6","TB6","TC6","TB6R","TB6Z"):
        d=m if k=="TB6Z" else x                                            # metres from the end with the door
        W=[] if k=="TB6R" else [(2.75+2.0*i,4.30+2.0*i) for i in range(3 if k=="TB6Z" else 4)]
        for a,b in W: p.win(f,d,a,b,1.78,2.48,.12,frame=.04,fcol=(44,46,48),lit=True)
        if k=="TB6R":
            for a in (1.87,3.49,5.16,6.77,8.43,9.73): p.win(f,x,a,a+.87,1.75,2.47,.10,frame=.04,fcol=(44,46,48),lit=True)
        if k in("TA6","TB6","TB6Z"):
            g=f&rr(d,z,.63,1.77,.60,2.90,.16); p.put(f&rr(d,z,.59,1.81,.56,2.94,.18),(150,92,58)); p.put(g,OG,.4); p.win(f,d,.86,1.50,1.95,2.45,.14,frame=.035,fcol=(38,36,36),lit=True); p.put(g&(np.abs(d-1.60)<.05)&(np.abs(z-1.72)<.12),(214,214,210))
            p.win(f,d,.22,.58,1.80,2.36,.15,frame=.05,fcol=(26,27,30),lit=True)
            for h in (f&left,f&~left): v=u[h&(np.abs(d-.42)<.12)]; len(v) and letters(p,h,u,z,v.mean()-.11,2.56,.34,"1" if k=="TA6" else "2",(146,148,150),.60)
            for h in (f&left,f&~left): v=u[h&(np.abs(d-3.35)<.5)]; len(v) and (p.word(h,u,v.mean()-.60,v.mean()+.05,2.66,2.80,TX,size=.05,much=.5),p.word(h,u,v.mean()+.10,v.mean()+.60,2.66,2.80,OG,size=.05,much=.5))
        if k in("TA6","TB6"): p.win(f,d,11.10,11.58,1.98,2.36,.08,frame=.04,fcol=(60,62,64),lit=False)
        if k=="TB6": leo(p,q&~left,u,z,10.30,1.12,.46); leo(p,q&left,u,z,.50,1.12,.46)
        if k=="TC6": bold(p,q&~left,u,z,10.75,12.6,1.88,.44,"BISTRO",OG,.03); bold(p,q&left,u,z,.5,2.35,1.88,.44,"BISTRO",OG,.03)
        if k=="TB6R":                                                       # the network map, measured on "Talgo VI Bratislava-Petržalka 3"
            K_=(56,62,74); li=lambda a,b,za,zb: p.put(q&(u>a)&(u<b)&(np.abs(z-(za+(zb-za)*(u-a)/(b-a)))<.062*(1.4 if za!=zb else 1)),OG,.4); li(1.56,7.9,2.09,2.09); li(7.9,8.42,2.09,2.71); li(7.9,8.42,2.09,1.54); li(8.4,9.5,2.71,2.71); li(8.4,9.51,1.54,1.54); p.put(q&(np.abs(u-6.39)<.062)&(z>1.52)&(z<2.09),OG)
            [p.put(q&(np.hypot(u-a,z-1.54)<.045),OG) for a in np.arange(9.7,10.8,.185)]; [p.put(q&(np.hypot(u-a,z-1.52)<.045),OG) for a in (6.58,6.70,6.82)]; [p.put(q&(np.hypot(u-4.78,z-b)<.045),OG) for b in (2.24,2.37,2.50)]
            [p.put(q&(np.hypot(u-a,z-b)<.105),c) for a,b,c in ((1.56,2.09,K_),(3.11,2.09,K_),(4.78,2.09,K_),(6.39,2.09,K_),(7.9,2.09,K_),(8.4,2.71,K_),(9.5,2.71,K_),(8.4,1.54,K_),(9.51,1.54,K_),(10.95,1.54,K_),(6.39,1.52,K_),(7.04,1.52,OG),(4.78,2.69,OG))]
            for a,b,c,h,o in ((1.43,2.17,2.60,.14,0),(2.73,3.48,2.60,.21,0),(4.92,5.49,2.60,.14,1),(6.12,6.65,2.60,.14,0),(7.38,7.99,2.60,.14,0),(8.24,8.82,2.88,.14,0),(9.68,11.04,2.61,.21,0),(5.17,6.47,1.13,.22,0),(6.94,7.86,1.13,.14,1),(8.26,8.67,1.14,.14,0),(9.24,9.77,1.14,.14,0),(10.18,11.07,1.14,.14,0)): p.word(q,u,a,b,c,c+h,OG if o else TX,size=.05 if h<.2 else .07,much=.56)
        if k=="TB6Z": [louvre_(p,q&left&(x>1.24)&(x<2.18)&(z>a)&(z<b),z) for a,b in ((1.25,2.05),(2.15,2.95))]
    else:                                                                  # the generator car, its right side measured on "Talgo VI Bratislava-Petržalka 1", the other by the drawing
        for h,U in ((q&~left,u),(q&left,L-u)):                              # U = metres from the joint
            for a,b,c,e in (((4.22,4.85,2.29,2.92),(5.20,6.56,2.29,2.92),(7.14,8.02,1.75,2.92),(10.31,10.93,2.30,2.93)) if h is not None and not (h&left).any() else ((3.3,4.1,2.02,2.9),(4.45,5.6,2.25,2.9),(6.0,6.7,2.36,2.9))): louvre_(p,h&(U>a)&(U<b)&(z>c)&(z<e),z)
            p.seam(h&rr(U,z,2.18,3.06,1.31,2.96,.06)&~rr(U,z,2.21,3.03,1.34,2.93,.05),.6)
        p.seam(q&~left&rr(u,z,5.16,6.62,1.27,3.0,.06)&~rr(u,z,5.19,6.59,1.30,2.97,.05),.6)
        leo(p,q&~left,u,z,6.75,1.32,1.0); leo(p,q&left,u,z,.92,1.32,1.0)
        g=q&(z>1.32)&(z<1.97)&np.where(left,rr(u,z,L-1.89,L+1,1.32,1.97,.30),rr(u,z,-1,1.89,1.32,1.97,.30)); p.put(g,GN)
        for h,a in ((q&~left,.24),(q&left,L-1.35)): p.word(h,u,a,a+1.05,1.66,1.80,(232,240,230),size=.05,much=.5); p.word(h,u,a,a+1.10,1.42,1.60,(232,240,230),size=.06,much=.58)
        for h,a in ((q&~left,1.56),(q&left,L-.28)): p.put(h&(np.abs(np.hypot(u-a,z-1.64)-.11)<.035),(232,240,230))
    e={"TG6":1,"TB6Z":-1}.get(k)
    if e:                                                                  # the free end, "Talgo VI Bratislava-Petržalka 4": an orange frame, white face, grey door, two windows, twin lamps
        s=p.nx*e>.05; mm=(L-x) if e>0 else x; yy=p.y*e; near=mm<1.5; p.put(near&((mm<.62)|s),W_); p.put(near&(((mm<.66)&(ay>1.20))|s&((z>3.02)|(ay>1.26)|(z<1.35))|(z>2.95)&(mm<.66)),OG); g=s&(p.nx*e>.6)
        p.put(g&rr(yy,z,-.42,.42,1.05,3.02,.05),(136,142,150),.5); p.put(g&rr(yy,z,-.15,.15,1.95,2.72,.10),(40,44,48),.2); [p.put(g&rr(yy,z,a-.37,a+.37,2.17,2.90,.08),(44,46,50),.2) for a in (-.84,.84)]
        letters(p,g,-yy,z,-1.12,1.86,.20,"le.cz",OG,.8); p.put(g&(np.abs(-yy-.83)<.36)&(z>1.86)&(z<2.08),GN); p.put(g&rr(ay,z,.62,1.04,1.60,1.80,.10),(196,190,188))
        light(p,e,s&(z<1.9),np.hypot(ay-.74,z-1.70),.10); corner(p,e,1.70,.98,1.9,.13,1.5,L)
    p.weather(3.10,dirt=.7,light=.1,soot=[],ends=(.5,L-.5))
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

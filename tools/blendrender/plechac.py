# ČD 242, Škoda S 499.02 "Plecháč", 16.44 m. Lengths off vagonWEB's side drawing 242-a, checked and the heights solved on photographs from their cameras: "CZ
# Class 242 238 - 4 obr.03" (nearly square-on), "20250803 České dráhy 242207", "20240210 České dráhy 242235", which put the small windows, the louvre, the
# windscreens and the edge of the roof 5 to 15 cm higher than the drawing. Paints: red and cream after these and "20180719 České dráhy 242 234", Najbrt 2 after
# 242 238 and "CD242 212-9 Strakonice", Najbrt 1.2 after "Plech237" and "Elektrická lokomotiva 242.236-8 - Brno" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=16.44; O={}
SEC=polysec([(1.42,.91),(1.45,1.04),(1.455,3.30),(1.43,3.47),(1.30,3.68),(1.0,3.87),(.6,3.99),(0,4.05)])
PZ=[.91,1.44,1.51,1.62,1.95,2.42,2.56,3.34,3.43,3.51,3.76,3.95,4.05]; PM=[.44,.44,.62,.55,.48,.54,.62,.88,.74,.60,.66,.95,1.7]; D0=(.95,2.35,.16)
def nose(z): return float(pchip(PZ,PM,np.array([z]))[0])
SW=[(4.40,5.34),(5.56,6.50),(7.19,8.12),(8.33,9.28),(10.0,10.97),(11.14,12.12)]
RIM,LAMP=(70,72,72),(.60,.88)
def redcream(p,m,u,f): z=p.z; R_=(196,46,40); p.put(z>0,(222,213,174)); p.put(z<2.13,R_); return dict(roof=(138,136,128),num=WHITE,plate=(1.55,"242 235-0"),logo=WHITE,flogo=(34,34,34),beam=R_,ws=(176,178,172),louv=(84,74,64),band=(222,213,174),panto=(112,98,88),old=True,rail=(206,200,172),vent=(160,164,162),jack=(206,120,112))
def n2(p,m,u,f):
    z=p.z; p.put(z>0,SKY); p.put(z>3.31,WHITE); p.put(z<2.13,WHITE); p.put(z<np.interp(m,[2.83,3.3],[1.46,1.56]),NAVY)
    return dict(roof=(46,70,136),num=(28,40,84),logo=NAVY,flogo=WHITE,beam=NAVY,ws=WHITE,louv=(62,76,92),band=SKY,panto=(84,86,90),rail=SKY,vent=WHITE,jack=(70,120,196),text="242 238-4")
def n12(p,m,u,f):
    z=p.z; w=(214,216,214); DK=(62,62,58); e=3.30+.10*(2.6-z); p.put(z>0,w); p.put(f&(m>np.interp(z,[1.5,2.5,3.4],[2.36,2.05,1.95]))&(z<3.45),(24,36,84)); p.put(f&(m>e)&(z>1.67)&(z<3.45),SKY); p.put(z<1.54,DK)
    return dict(roof=(108,98,86),num=WHITE,plate=(1.55,"242 237-6"),logo=WHITE,flogo=(28,48,112),beam=DK,ws=SKY,louv=(80,70,60),band=SKY,panto=(84,86,90),rail=w,vent=(122,124,122),jack=(128,82,58),bandm=e)
PAINT=dict(cervenokremova=redcream,najbrt2=n2,najbrt1_2=n12)
def paint(p):
    x,z=p.x,p.z; f=p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(PAINT[LIV](p,m,u,f)); p.put(z>3.46,O["roof"]); p.seam(np.abs(z-3.47)<.02,.6)
    q=f&(u>3.05)&(u<L-3.05)&(z>2.13)&(z<2.99); p.put(q&(m>O.get("bandm",0)),O["band"]); p.seam(q&((z<2.16)|(z>2.96)),.6); q=f&(u>3.13)&(u<L-3.13)&(z>2.18)&(z<2.93); p.put(q,O["louv"],.6); p.c[q&(np.mod(u,.16)<.06)]*=.60; p.c[q&(z>2.80)]*=.72
    for a,b in SW: p.win(f,u,a,b,3.08,3.42,.07,frame=.03,fcol=(40,42,46),lit=False)
    d=f&(m>1.72)&(m<2.64)&(z>1.58)&(z<3.40); p.seam(d&~((m>1.76)&(m<2.60)&(z>1.62)&(z<3.36)),.5); p.win(f,m,1.93,2.42,2.58,3.32,.06,frame=.04,lit=False); [p.put(f&(np.abs(m-c)<.03)&(z>(1.72 if c<2 else .95))&(z<3.34),(222,224,224)) for c in (1.66,2.72)]; [p.put(f&rr(m,z,1.94,2.46,a,a+.14,.02),(28,29,30)) for a in (1.08,1.32)]
    R=(190,40,38)
    if LIV=="cervenokremova": cdlogo(p,f,u,z,4.05,1.46,.36,WHITE); q=f&rr(u,z,7.98,8.70,1.60,1.79,.02); p.put(q,R); MK.text(p,q,u,z,8.03,1.635,.12,"242 235-0",WHITE,width=.62); MK.text(p,f,u,z,8.95,1.02,.10,"CZ ČD 91 54 7 242 235-0",WHITE,width=2.2)
    if LIV=="najbrt2": cdlogo(p,f,u,z,4.56,1.67,.34,NAVY); MK.text(p,f,u,z,5.25,1.73,.22,"České dráhy",NAVY,width=1.28); p.put(f&(u>8.07)&(u<8.34)&(z>1.16)&(z<1.27),R); MK.text(p,f,u,z,8.55,1.12,.11,"CZ-ČD 91 54 7",WHITE,width=.76); MK.text(p,f,u,z,9.38,1.08,.20,"242 238-4",WHITE,width=.98,bold=.02); p.put(f&(np.hypot(u-13.5,z-1.92)<.13),(206,60,56))
    if LIV=="najbrt1_2": cdlogo(p,f,u,z,4.55,1.74,.34,WHITE); q=f&rr(u,z,7.90,8.56,1.76,1.94,.02); p.put(q,R); MK.text(p,q,u,z,7.95,1.79,.12,"242 237-6",WHITE,width=.56); MK.text(p,f,u,z,8.0,1.34,.11,"CZ ČD 91 54 7 242 237-6",WHITE,width=1.9)
    for e,m_,g,yy in ends(p,L,2.0,.22):
        ay=p.ay; c=(p.nx*e>.05)&(m_<1.5); p.put(c&(ay>1.27)&(ay<1.40)&(z>2.58)&(z<3.36),O["vent"])
        for s in (-1,1): w=g&(yy*s>.05)&(ay<1.22)&(z>2.57)&(z<3.41); p.put(w,O["ws"]); i=w&(yy*s>.13)&(ay<1.12)&(z>2.68)&(z<3.32); p.put(i,(26,28,30)); i=i&(yy*s>.155)&(ay<1.095)&(z>2.705)&(z<3.295); p.glass(i,False,(66,78,84)); p.put(i&(z>3.10),(152,162,160),.3); p.put(i&(np.abs(yy-s*.52-(z-3.0)*.6)<.022),(14,14,16))
        p.put(g&(np.abs(z-2.46)<.02)&(ay<1.15),O["rail"]); p.seam(g&(np.abs(z-2.425)<.018)&(ay<1.15),.7); cdlogo(p,g,yy,z,-.24,2.19 if LIV!="najbrt1_2" else 2.10,.25,O["flogo"])
        for y in LAMP: D=np.hypot(ay-y,z-1.87); p.put(g&(D<.14),RIM if LIV=="najbrt1_2" else (150,150,144),.35); y==LAMP[1] and p.put(g&(D<.10),(178,42,36) if e<0 else (186,190,186),.1)
        light(p,e,g,np.hypot(ay-LAMP[0],z-1.87),.105,off=(196,198,190),key=False); k=LAMP[0] if e>0 else LAMP[1]; p.k[g&(np.hypot(ay-k,z-1.87)<.18)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,1.87,y0=1.0,y1=1.36,L=L)
        if "plate" in O: a,t=O["plate"]; q=g&rr(yy,z,-.40,.40,a,a+.18,.02); p.put(q,(222,214,206)); q=g&rr(yy,z,-.375,.375,a+.02,a+.16,.01); p.put(q,(170,28,36)); MK.text(p,q,yy,z,-.33,a+.03,.12,t,WHITE,width=.66,bold=.012)
        else: MK.text(p,g,yy,z,-.44,1.53,.17,O["text"],O["num"],width=.88,bold=.02)
    p.weather(3.46,light=0,dirt=1.0)
def make():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); rf=O["roof"]; P_=O["panto"]
    for X in (L/2-4.0,L/2+4.0): lbogie(X,2.8,frame=(66,65,63),beam=(.54,.82),y=1.06)
    box(L/2-1.5,L/2+.1,-1.2,1.2,.38,.84,(58,60,60),.8,.05); box(L/2+1.1,L/2+1.5,-1.2,1.2,.46,.84,(58,60,60),.8,.05)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); front_end(at,bx,e,O["beam"],tank=1.3,step=2.2,z=(.72,1.30))
        prim("cyl",(at(1.00),0,3.80),(.95,.66,.66),rf,.45,axis="x"); prim("cyl",(at(.515),0,3.80),(.03,.60,.60),tuple(int(c*.55) for c in rf),.5,axis="x"); prim("cyl",(at(.50),0,3.80),(.03,.47,.47),(44,48,52),.10,axis="x"); [prim("cyl",(at(.72),s*.48,3.66),(.05,.17,.17),(40,42,44),.5,axis="x") for s in (-1,1)]; prim("cyl",(at(2.3),.3,4.25),(.05,.05,.45),(60,62,64),.5)
        (diamond if O.get("old") else pantograph)(at(4.05),*(() if O.get("old") else (e,)),4.05,WIRE if e<0 else None,col=P_)
    [box(X-.26,X+.26,s*1.49-.07,s*1.49+.07,.84,.91,O["jack"],.7,.02) for X in (L/2-4.0,L/2+4.0) for s in (-1,1)]
    box(3.0,L-3.0,-.84,.84,3.94,4.02,tuple(int(c*.70) for c in rf),.8); busbar([(6.0,.25),(7.2,.25),(8.6,-.2),(10.3,-.2)],P_ if O.get("old") else (96,98,100),(4.04,4.36)); [insulator(a,b,4.03,4.44,(120,60,48),.24) for a,b in ((6.9,-.4),(7.9,.45),(9.3,.4))]; prim("cyl",(8.3,-.45,4.28),(.8,.26,.26),(146,148,146),.5,axis="x")
if __name__=="__main__": show(make,L)

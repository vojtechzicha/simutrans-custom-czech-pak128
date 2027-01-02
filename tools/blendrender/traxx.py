# Bombardier TRAXX, 18.9 m: RegioJet 386.2 (MS2e), 388.2 and 1388 (TRAXX 3), European Sleeper 186 (F140 MS). Every measure off the nearly square-on
# side view "386 202 Regiojet Praha-Smichov 2018 19"; faces after "20250808 Regiojet 386202", "RegioJet Pool Bombardier TRAXX MS3", "20260601 Regiojet
# 1388219", the roof after "386 202 Regiojet pantographs 06"; the Lineas and Railpool paints after the photographs named at them (Wikimedia Commons).
# m = metres from the nearer buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=18.9; OP,NUM=FAM.split("/"); T3=NUM=="388_2"; O={}
SEC=polysec([(1.45,1.38),(1.475,1.6),(1.49,2.2),(1.48,3.30),(1.435,3.46),(1.14,3.79),(1.0,3.84),(0,3.87)])
PZ=[1.38,1.75,2.24,2.77,3.31,3.68,3.80,3.87]; PM=[.37,.41,.50,.69,.98,1.20,1.36,1.9] if not T3 else [.37,.44,.56,.78,1.08,1.30,1.46,2.0]; D0=(.24,4.2,.07) if not T3 else (.36,3.3,.14)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
slant=lambda z: np.interp(z,[1.38,1.9,2.24,2.8,3.38],[.74,.80,.94,1.19,1.50])                # from here back the side has its own colour
SL=(184,190,195); YE=(244,180,24); DK=(72,77,86)
def rj(p,m,u,f): p.put(p.z>0,YE); regiojet_word(p,f,u,p.z,3.42,2.20,.94); LIV=="zlutapool" and letters(p,f,u,p.z,10.7,2.08,.36,"POOL",(62,62,72),.66,.16); return dict(pillar=SL,front=YE,line=(206,52,40) if T3 and LIV=="zluta" else None,sill=(58,60,64),roof=DK,plough=(236,170,28),logo="rj")
def lineas(p,m,u,f):                                                            # 186 291, "European Sleeper LINEAS 186 291 Train Charter Services 27 march 2024"
    z=p.z; N_=(25,28,50); TE=(44,182,182); MB=(50,68,142); LB=(106,150,214); x=p.x; s=L-x; p.put(z>0,N_)                                        # s = metres from cab 1
    q=f&(s>4.8)&(s<15.2); h=1.72+1.25*np.abs(((s*.42+.18*noise(s,0*z,.9,5))%1)-.5)*np.clip((s-4.8)/2,0,1)*np.clip((15.2-s)/2,0,1)*1.9; p.put(q&(z<h),MB); p.put(q&(z<h)&(z>h-.20),LB); p.put(q&(s>6.6)&(s<12.8)&(z<1.74),LB); a=(s-9.9)/2.4; arc=1.84+.95*np.sqrt(np.clip(1-a*a,0,1)); b=q&(np.abs(a)<1); p.put(b&(np.abs(z-arc)<.05)|b&(z<arc)&(z>1.8)&(np.mod(s,.5)<.08),(18,22,40)); p.put(f&(s>13.0)&(s<15.0)&(z<1.5+.9*np.abs(((s*1.1)%1)-.5)),(18,20,36))
    for k,(zz,a0,t) in enumerate(((2.72,7.0,"DECARBONIZING"),(2.46,7.3,"BORDERLESS"),(2.20,8.0,"PERFORMANCE"))): u0=np.where(p.y>0,a0,L-a0-2.3); r=f&(u>u0)&(u<u0+2.3)&(np.abs(z-zz)<.13); p.put(r,(56,180,212)); letters(p,r,u,z,u0+.10,zz-.09,.18,t,WHITE,(.72,.92,.86)[k])
    c2=s>15.3; p.put(c2&(s>16.0),MB); p.put(c2&(noise(s,z,.9,21)>.56),(38,48,104)); p.put((s>17.2)&(noise(s,z,.6,9)>.60),(84,108,190)); p.put((s<1.5)&(z>2.5)&(p.ay>1.2),(96,114,166)); p.put((s<3.3)&(z>3.4),(84,100,150))
    for zz in (1.84,2.11,2.38): p.put((s<4.6+(zz-2.1)*2)&(np.abs(z-zz)<.085)&((s<3.0)|(np.mod(s,.3)<.3-.28*np.clip((s-3)/1.6,0,1))),TE)
    letters(p,f,u,z,np.where(p.y>0,3.3,L-4.9),2.74,.34,"LINEAS",WHITE,.66); letters(p,f,u,z,np.where(p.y>0,13.7,L-15.9),1.92,.28,"train charter",WHITE,.50); letters(p,f,u,z,np.where(p.y>0,1.0,L-2.1),1.50,.22,"186 291",WHITE,.66); return dict(pillar=None,front=None,sill=(36,38,48),roof=(74,86,126),plough=(44,46,52),logo="lineas",cab=(70,84,136))
def railpool(p,m,u,f):                                                          # 186 289, "20250805 Railpool 186289 European Sleeper"
    S_=(200,204,206); z=p.z; p.put(z>0,S_); s=L-p.x; p.put(f&(s>3.12)&(s<4.95),(62,140,206)); letters(p,f,u,z,np.where(p.y>0,L-6.6,2.0),1.50,.30,"RAILPOOL",(150,156,162),.64); return dict(pillar=S_,front=S_,sill=(88,92,96),roof=(168,172,174),plough=(118,121,124),logo=None)
PAINT=dict(zluta=rj,zlutapool=rj,lineas=lineas,railpool=railpool)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); ay=p.ay; O.clear(); O.update(PAINT[LIV](p,m,u,f)); pi=O["pillar"]
    if pi: q=(m<slant(z))&(z<=3.40)|(z>3.40)&(m<3.36); p.put(q,pi); O.get("line") and p.put((np.abs(m-slant(z)-.03)<.035)&(z<3.40)&(ay>1.2)|f&(np.abs(z-3.40)<.03)&(m>1.5)&(m<3.36),O["line"])
    else: p.put((z>3.42)&(m<3.36),O["cab"])
    r=(z>3.40)&(m>=3.36); p.put(r,O["roof"]); p.seam(r&(z<3.44),.55); [p.put(r&(m>a)&(m<b)&(z>3.50)&(z<3.70)&(np.mod(m,.12)<.07),tuple(int(c*.5) for c in O["roof"])) for a,b in ((3.55,5.1),(5.25,7.0))]; p.seam(r&(np.abs(m-7.42)<.02),.5)
    d=f&rr(m,z,2.27,2.96,1.50,3.37,.05); p.seam(d&~rr(m,z,2.305,2.925,1.54,3.33,.04),.5); [p.put(f&(np.abs(m-c)<.03)&(z>1.3)&(z<3.3),(188,190,190)) for c in (2.14,3.06)]; w=f&(m<2.07)&(m>1.48+.0*(z))&(z>2.66)&(z<3.34)&(m-1.48>(2.92-z)*.9); p.put(w,(36,38,41),.3); g=f&(m<2.02)&(m>1.53)&(z>2.71)&(z<3.29)&(m-1.55>(2.92-z)*.9); p.glass(g,False,(62,74,82)); p.put(g&(z>3.06),(148,158,162),.3); p.put(f&(np.abs(m-.66-.1*(z-1.5))<.028)&(z>1.45)&(z<2.5),(190,192,190))
    for e,m_,g,yy in ends(p,L,2.0,.30):
        s_=p.nx*e>.10; fr=s_&(ay<1.30)&(m_<1.7); O["front"] and p.put(fr&(z<3.84)&(ay<(1.22 if T3 else 1.25)),O["front"])
        if LIV=="lineas" and e<0: p.put(fr&(np.abs(yy-.1+(z-2.0)*1.1)<.20),(222,228,234))
        lo=2.18 if not T3 else 2.28+.34*(ay/1.15)**2; mk=fr&(z>lo)&(z<3.90)&(ay<(1.25 if not T3 else 1.20)); p.put(mk,(24,26,29),.25)
        hw=1.14 if not T3 else 1.10; i=mk&(ay<hw)&(ay>.05)&(z>2.60+(0 if not T3 else .12))&(z<3.44); p.glass(i,False,(62,74,82)); p.put(i&(z>3.14),(154,162,162),.3); p.put(i&(z<2.84),(44,50,56),.3); [p.put(mk&(np.abs(yy-s*.12-(z-2.6)*s*.35)<.026)&(z<3.2)&(z>2.5),(12,12,14)) for s in (-1,1)]
        zc=2.44; p.put(fr&(np.hypot(ay,z-zc)<.10),(226,228,220),.1); T3 and MK.fit(p,fr,yy,z,-.30,.30,3.57,3.70,"1388 219" if LIV=="zlutapool" else "388",(206,210,212)) if LIV=="zlutapool" else MK.fit(p,fr,yy,z,-.12,.12,3.57,3.70,"388",(206,210,212))
        if not T3:
            le=fr&(ay>.56)&(ay<1.12)&(z>1.46)&(z<1.78); p.put(le,(32,35,38),.18); p.put(le&(np.hypot(ay-.72,z-1.62)<.115),(176,182,182),.1); p.put(le&(np.hypot(ay-.97,z-1.62)<.10),(160,166,168),.1); light(p,e,fr,np.hypot(ay-.72,z-1.62),.11); corner(p,e,1.62,L=L)
        else:
            q=(p.nx*e>.05)&(m_<1.3); c=np.interp(z,[1.56,2.24],[1.17,1.24]); le=q&(np.abs(ay-c)<.21)&(z>1.56)&(z<2.24); p.put(le,(34,37,40),.18); p.put(q&(np.abs(ay-c)<.16)&(z>1.62)&(z<2.19),(128,134,138),.12); light(p,e,q,np.hypot(ay-1.18,z-1.78),.12); p.put(q&(np.hypot(ay-1.22,z-2.05)<.10),(182,188,188),.1); corner(p,e,1.78,L=L); O.get("line") and p.put(g&(z<1.44),O["line"])
        if O["logo"]=="rj": regiojet_word(p,g,yy,z,-.52 if not T3 else -.42,1.94 if not T3 else 1.86,.17)
        elif O["logo"]=="lineas" and e>0: letters(p,g,yy,z,-.56,1.84,.22,"LINEAS",WHITE,.66)
    p.weather(3.4,dirt=.8)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); so,rf=O["sill"],O["roof"]; P_=(96,100,106)
    box(.50,L-.50,-1.455,1.455,.92,1.39,so,.6,.03); [box(1.15+k*2.35,1.45+k*2.35,s*1.447-.02,s*1.447+.02,1.10,1.28,(24,25,26)) for k in range(8) for s in (-1,1)]; [box(a,a+b,s*1.457-.004,s*1.457+.004,1.16,1.22,(196,198,198)) for a,b in ((3.6,.8),(6.0,.4),(8.7,1.6),(13.4,.5),(15.0,.3)) for s in (-1,1)]
    for X in (L/2-5.22,L/2+5.22): lbogie(X,2.6,d=1.25,frame=(58,57,56),beam=(.56,.84),y=1.10)
    under(L/2-2.75,L/2+2.75,.36,.92,1.28,(56,58,60),4); [prim("cyl",(L/2+a,s*1.22,.62),(.5,.34,.34),(150,152,152),.5,axis="x") for a in (-1.2,1.4) for s in (-1,1)]
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); be=tuple(int(c*.72) for c in so)
        bx(.34,.60,-1.38,1.38,.74,1.40,be,.6,.04); [bx(.0,.14,s*.90-.33,s*.90+.33,.86,1.20,(58,60,62),.6,.05) for s in (-1,1)]; [bx(.12,.36,s*.90-.17,s*.90+.17,.88,1.18,(40,41,42),.6,.04) for s in (-1,1)]; hook(at(.12),e,1.02); hoses(at(.28),e,ys=(.24,.36),z0=.48,z1=1.0); pl=O["plough"]; plough(at(.52),e,pl,tuple(int(c*.8) for c in pl),wt=1.34,wb=1.0,top=.60,bottom=.17,lean=.05,depth=.9,slope=.55); steps(at(2.6),1.34,(.36,.60,.82),(70,72,74)); horn(at(2.3),.5,3.95,e)
        pantograph(at(3.9),-e,3.87,WIRE if e<0 else None,col=P_); pantograph(at(6.2),e,3.87,None,col=P_,reach=1.5)
    trap(7.45,L-7.45,1.10,3.74,3.95,tuple(int(c*1.08) for c in rf),.05,.16); busbar([(4.9,-.3),(7.9,-.3),(L/2,.25),(L-7.9,.25),(L-4.9,.25)],(150,104,70),(3.97,4.28)); [insulator(a,b,3.95,4.34,(122,58,50),.24) for a,b in ((8.3,.5),(L-8.4,-.5))]
if __name__=="__main__": show(loco,L,rows=[(loco,L,False)]*2)

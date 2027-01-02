# Siemens EuroSprinter "Taurus": ES64U4 (19.58 m) = ÖBB and ČD 1216, PKP Intercity EU44; ES64U2 (19.28 m) = ÖBB 1116.
# The nose, the arch of the cab roof, door, window and sill off the square-on side view "EU44-005, Warsaw West (1)"; faces and paints after "1216 226
# Prague main station 01", "1216 226-1 in Wien Hauptbahnhof, 2019 (01)", "EU44-008, Warszawa Wschodnia", "20250808 ÖBB 1216230", "Railjet na nádraží v
# Brně", "Lokomotiva ES64U4 řady 1216 v nátěru Českých drah (1)" and "CityjetTaurus" (Wikimedia Commons).
# m = metres from the nearer buffers, u = metres from the left end as the side is seen, t = metres from the end where a railjet is coupled.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
U2=FAM.endswith("/1116"); L=19.28 if U2 else 19.58; TURN=[False]; O={}
SEC=polysec([(1.46,1.44),(1.495,1.8),(1.50,2.9),(1.465,3.35),(1.37,3.66),(1.17,3.93),(.90,4.11),(.5,4.23),(0,4.28)])
PZ=[1.44,1.87,2.25,2.56,3.0,3.35,3.70,3.94,4.08,4.20,4.28]; PM=[.55,.67,.76,.85,1.03,1.25,1.55,1.77,1.96,2.20,2.60] if not U2 else [.58,.66,.73,.80,.95,1.14,1.42,1.66,1.88,2.16,2.60]; D0=(.55,2.8,.12)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
arch=lambda z: np.interp(z,[1.41,1.87,2.69,3.31,3.5,3.62],[.94,1.13,1.44,1.94,2.44,4.05])       # where the cab roof comes down to the lamps
RED_=(206,30,36); GR=(70,73,77); W_=(232,234,234)
def obb(p,q,u,z,u0,z0,h,col):
    """the letters ÖBB with the slash over the O"""
    e=letters(p,q,u,z,u0,z0,h,"OBB",col,.74); p.put(q&(np.abs(u-u0-h*.60-(z-z0-h*1.02)*.8)<h*.09)&(z>z0+h*.95)&(z<z0+h*1.20),col)
def red(p,m,u,z,f,t): p.put(z>0,RED_); p.put((z>3.66)&(m>4.05),tuple(int(c*.9) for c in RED_)); obb(p,f,u,z,L-7.1,2.02,.86,W_); return dict(sole=GR,flogo=W_,roof=(168,40,42))
def cityjet(p,m,u,z,f,t):
    w=(226,224,216); p.put(z>0,w); b=np.interp(m,[.5,1.3,2.5,4.0,6.0],[2.28,2.40,2.66,2.44,2.38]); p.put(z<b,RED_); p.put((z>3.62)&(m>4.05),(98,104,112)); p.put((z>3.95)&(p.ay<.95),(38,40,46)); MK.fit(p,f,u,z,L-8.6,L-5.6,2.66,3.18,"cityjet",(74,76,82),bold=.05)
    return dict(sole=(180,32,38),flogo=W_,mask=(28,29,34),roof=(92,98,106),low=(168,26,34))
def rj(p,m,u,z,f,t):
    C=(146,26,42); p.put(z>0,C); b=np.interp(t,[0,4,8,12,15.4,19.6],[2.30,2.28,2.20,1.98,1.70,1.44]); p.put(f&(z<b),(74,77,84)); p.put(f&(z>b)&(z<b+.20)&(t<16.2),(222,42,38)); letters(p,f,u,z,np.where(p.y>0,8.2,8.0),2.44,.80,"railjet",(186,104,114),.66,.12); p.word(f,u,L-6.2,L-4.3,2.9,3.06,(214,190,194),size=.07)
    return dict(sole=(62,64,70),flogo="railjet",fl=(226,196,200),top=(64,30,40),roof=(128,34,46),win=(30,26,32))
def cdrj(p,m,u,z,f,t):
    S_=SKY; N_=(20,46,108); W_=(208,212,214); p.put(z>0,S_); b=np.interp(t,[0,3.4,7,11,14.6],[2.50,2.46,2.16,1.74,1.44]); p.put(f&(z<b),W_); p.put(f&(z>b)&(z<b+.13)&(t<14.8),N_); r=np.interp(t,[13.4,15.2,16.8,19.6],[1.40,1.72,2.14,2.34]); p.put(f&(z<r)&(t>13.6),N_); p.put((~f)|(m<arch(z))&(z<3.75),N_); p.put(z>3.66,S_)
    cdlogo(p,f,u,z,4.5,2.78,.34,W_); letters(p,f,u,z,5.2,2.78,.36,"railjet",W_,.66,.12); cdlogo(p,f,u,z,L-7.2,2.60,.34,W_); MK.fit(p,f,u,z,L-6.5,L-5.0,2.66,2.88,"České dráhy",W_,bold=.02); return dict(sole=(58,62,70),flogo="railjet",fl=W_,top=(50,70,126),roof=(36,106,176),win=(30,32,40),plough=(214,172,34),hood=(50,70,126))
def n2(p,m,u,z,f,t):
    p.put(z>0,SKY); p.put(z<2.02,W_); p.put((m<arch(z))&(z>3.3)|(z>3.62),NAVY); cdlogo(p,f,u,z,6.6,2.50,.46,W_); MK.fit(p,f,u,z,7.6,9.6,2.57,2.86,"České dráhy",W_,bold=.03); return dict(sole=NAVY,flogo="cd",fl=W_,roof=NAVY,plough=(226,178,34))
def pkp(p,m,u,z,f,t):
    S_=(196,203,210); B_=(34,72,180); OR=(232,92,34); p.put(z>0,S_); h=(m<arch(z)+.02)&(p.ay>1.02)|(z>3.62)&(m<4.05); p.put(h&(m<4.05),B_); p.put(f&(m>4.1)&(z>3.42)&(z<3.53),OR); p.put(f&(m>4.1)&(z>=3.53),(150,154,158)); p.put(f&(z<1.55),W_)
    c=L*.5-1.1
    if LIV=="intercitypruh":
        d=np.minimum(np.abs(u-c-1.0)-1.5,99); q=f&(m>4.1)&(z>1.76)&(z<2.76); k=np.clip(d/3.2,0,1); p.put(q&(d>0)&((noise(u,z*5,.28,3)<.25+k*.95)|(k>.9)),B_)
    e=letters(p,f,u,z,c-.2,1.80,.98,"iC",OR,.62,.12); q=f&(u>e-.05)&(u<e+.95)&(z>1.80)&(z<2.78); D=np.hypot((u-e-.42-.12*(z-2.3))/.42,(z-2.29)/.49); p.put(q&(D<1)&(D>.66)&~((u>e+.5)&(np.abs(z-2.29)<.18)),B_); MK.fit(p,f,u,z,c+2.4,c+5.0,2.0,2.24,"PKP INTERCITY",B_,slant=.15,bold=.02)
    return dict(sole=(74,77,81),flogo="ic",roof=(150,153,156),hood=None,face=S_)
PAINT={("obb","obbcervena"):red,("obb","cityjet"):cityjet,("obb","railjet"):rj,("ceske-drahy","railjet"):cdrj,("ceske-drahy","najbrt2"):n2,("pkp-intercity","intercity"):pkp,("pkp-intercity","intercitypruh"):pkp}
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); t=L-x if TURN[0] else x; ay=p.ay; O.clear(); O.update(PAINT[(FAM.split("/")[0],LIV)](p,m,u,z,f,t))
    for zz in (3.60,): p.seam(f&(m>4.05)&(np.abs(z-zz)<.018),.6)
    for c in np.arange(4.4,L-4.4,1.35): p.put((z>3.70)&(z<3.90)&(x>c)&(x<c+1.15)&(np.mod(x,.16)<.085)&(ay>1.0),(56,59,63))
    fl=(ay>1.18)&(m<4); q=fl&(z>2.58)&(z<3.44)&(m<2.84)&(m>arch(z)+.04); p.put(q,O.get("win",(34,36,39)),.3); g=fl&(z>2.66)&(z<3.37)&(m<2.77)&(m>arch(z)+.13); p.glass(g&(np.abs(m-2.20)>.04),False,(62,74,82)); p.put(g&(z>3.14)&(np.abs(m-2.20)>.04),(146,156,160),.3)
    d=f&rr(m,z,3.02,3.70,1.55,3.45,.05); p.seam(d&~rr(m,z,3.055,3.665,1.59,3.41,.04),.5); [p.put(f&(np.abs(m-c)<.032)&(z>1.25)&(z<3.1),(176,180,182)) for c in (2.92,3.80)]; [p.put(f&(np.hypot(m-3.16,(z-c)*.9)<.10)&(m>3.10),tuple(int(v*.45) for v in RED_) if FAM.startswith("obb") else (90,96,104)) for c in (2.44,1.82)]
    for e,m_,g,yy in ends(p,L,2.6,.16):
        s_=p.nx*e>.05; "top" in O and p.put(s_&(z>2.50)&(ay<1.22)&(m_<2.6),O["top"]); "mask" in O and p.put(s_&(z>2.44)&(ay<1.26)&(m_<2.7),O["mask"]); "low" in O and p.put(g&(z<2.3)&(ay<1.12),O["low"]); "face" in O and p.put(s_&(ay<1.06)&(z<3.9)&(m_<2.4),O["face"])
        hw=np.interp(z,[2.56,3.72],[1.24,1.02]); w=s_&(m_<2.2)&rr(yy,z,-1.3,1.3,2.54,3.76,.2)&(ay<hw); p.put(w,(24,26,29),.25); i=w&(ay<hw-.06)&(z>2.62)&(z<3.69); p.glass(i,False,(60,72,80)); p.put(i&(z>3.34),(150,158,158),.3); p.put(i&(z<2.80),(42,48,54),.3); [p.put(w&(np.abs(yy-s*.14-(z-2.6)*s*.28)<.026)&(z<3.3),(12,12,14)) for s in (-1,1)]
        p.put(s_&(z>3.80)&(z<4.04)&(ay<.15)&(m_<2.4),(52,54,56),.3); p.put(s_&(np.hypot(ay,z-3.92)<.085)&(m_<2.4),(232,232,222),.1); p.put(g&(np.abs(z-2.44)<.02)&(ay<1.25),(52,54,58))
        q=(p.nx*e>.0)&(m_<1.5); c=np.interp(z,[1.58,2.26],[1.26,1.16]); le=q&(np.abs(ay-c)<.17)&(z>1.56)&(z<2.28); p.put(le,(30,32,35),.18); p.put(q&(np.abs(ay-c)<.12)&(z>1.62)&(z<2.22),(112,118,122),.12); light(p,e,q&(ay>.9),np.hypot(ay-1.24,z-1.74),.12); p.put(q&(np.hypot(ay-1.19,z-2.06)<.10),(172,178,180),.1); corner(p,e,1.74,L=L)
        l=O.get("flogo")
        if l=="railjet": letters(p,g,yy,z,-.58,1.92,.26,"railjet",O["fl"],.64,.12)
        elif l=="cd": cdlogo(p,g,yy,z,-.28,1.92,.32,NAVY)
        elif l=="ic": letters(p,g,yy,z,-.45,1.82,.40,"iC",(232,92,34),.64,.12); MK.fit(p,g,yy,z,-.45,.45,1.64,1.76,"PKP INTERCITY",(34,72,180),slant=.15)
        elif l: obb(p,g,yy,z,-.42,1.72,.38,l)
    p.weather(3.62,dirt=.8)
def loco():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,lambda x,y,z:(z>3.97)&(np.minimum(x,L-x)>4.05),dx=.03); so,rf=O["sole"],O["roof"]; AL=(150,154,157); RI=(146,50,44)
    box(.52,L-.52,-1.46,1.46,.94,1.45,so,.6,.03); [box(2.0+k*1.95,2.25+k*1.95,s*1.452-.02,s*1.452+.02,1.10,1.28,(28,29,30)) for k in range(9) for s in (-1,1)]; [box(4.2+k*1.9,4.2+k*1.9+.7,s*1.462-.004,s*1.462+.004,1.30,1.35,(196,198,198)) for k in range(6) for s in (-1,1)]
    for X in (L/2-4.95,L/2+4.95): lbogie(X,3.0,frame=(62,61,59),beam=(.58,.88),y=1.10)
    under(L/2-2.6,L/2+2.6,.36,.96,1.30,(70,72,73),4)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); be=tuple(int(c*.9) for c in so)
        bx(.40,.66,-1.40,1.40,.66,1.46,be,.6,.05); [bx(.18,.44,s*.92-.36,s*.92+.36,.80,1.28,(62,64,67),.7,.06) for s in (-1,1)]; [bx(.0,.12,s*.90-.33,s*.90+.33,.86,1.16,(44,45,46),.6,.05) for s in (-1,1)]; [bx(.39,.45,s*1.34-.05,s*1.34+.05,.74,1.34,(36,37,39),.6) for s in (-1,1)]
        hook(at(.12),e,1.02); hoses(at(.30),e,ys=(.24,.36),z0=.46,z1=1.0); pl=O.get("plough",(96,98,99)); plough(at(.62),e,pl,tuple(int(c*.8) for c in pl),wt=1.26,wb=1.05,top=.66,bottom=.17,lean=.05,depth=.9,slope=.5); steps(at(3.36),1.34,(.36,.60,.84),(70,72,74))
        bx(3.98,4.08,-1.02,1.02,3.90,4.10,rf,.6); bx(3.98,4.08,-.62,.62,4.08,4.24,rf,.6); horn(at(3.5),.4,4.33,e)
        for a in (4.3,5.0): insulator(at(a),.62,3.96,4.24)
    dk=tuple(int(c*.72) for c in AL); box(4.05,L-4.05,-1.10,1.10,3.90,3.965,dk,.7); trap(7.9,L-7.9,1.02,3.95,4.10,AL,.10,.18,tuple(int(c*1.08) for c in AL)); [roofgrid(L/2+a,L/2+b,.80,(4.02,4.13),AL) for a,b in ((-1.7,-.2),(.2,1.7))]
    P_=(88,92,98); z0=3.97; pantograph(5.25,-1,z0,WIRE,col=P_); pantograph(L-5.25,1,z0,None,col=P_)
    if not U2: pantograph(7.4,1,z0,None,col=P_,reach=1.3); pantograph(L-7.4,-1,z0,None,col=P_,reach=1.3)
    busbar([(6.5,-.3),(8.4,-.3),(L/2,.25),(L-8.4,.25),(L-6.5,.25)],(150,104,70),(4.0,4.34)); [insulator(a,b,4.02,4.42,RI,.24) for a,b in ((8.6,.5),(L-8.6,-.5))]
def turned(): TURN[0]=True; loco(); TURN[0]=False
if __name__=="__main__": show(loco,L,rows=[(loco,L,False),(turned,L,False)])

# Siemens Viaggio Comfort sets: ČD railjet (Bmpz 893, 891, ARbmpz 892, Afmpz 890), InterJet (Bdmpz 896, Bmpz 895, Bbmpz 897, Ampz 894) and ComfortJet
# (Bdmpz 883, Bmpz 885, Bbmpz 884, BRmpz 882, Ampz 881, Afmpz 880 with the face of the Vectron), ÖBB railjet. 26.4 m.
# The order of doors, display, window band and lettering solved by perspective (equal window bays of 2.02 m) from "9 CD Afmpz890 73 54 80-91 005-9 Graz
# Hbf 030316", "Graz Hbf 2023 1" and "ČD ComfortJet test train"; faces after "Siemens AG Viaggio Comfort "Railjet CD" (15330014110)", "Česke Drahy
# 8091 001 in Judendorf-Straßengel" and "L04 873 Innotrans 2024, Steuerwagen 80-90 019" (Wikimedia Commons).
# Colours and the differences between the sets (January 2027): the blue is that of every Najbrt 2 coach (measured beside coaches in "ComfortJet at Brno
# hlavní nádraží, 2026-12-20" and "ComfortJet, Brno hl.n"), the ribbed roof and the hood a steel blue; ComfortJet off the side-on "Afmpz880 Sedlec" and
# "Test of ČD ComfortJet at Copenhagen Central Station 05, 12"; InterJet (separate windows, one door a side) off photographs on railcolornews.com
# (6 January 2022), looked at only, its bays solved by perspective.
# c = metres from the end on the cab car's side, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
from coach import skirts
L=26.4; WE=.16; OBB=FAM.startswith("obb"); O={}
SEC=section([(.92,1.395),(1.25,1.412),(3.20,1.412),(3.46,1.38)],4.05,2.7)
S_,N_,W_=SKY,(20,46,108),(208,212,214); BK=(24,26,30); STEEL=(66,90,140)                     # the blue of every Najbrt 2 train; roof and hood
# ---------------------------------------------------------------- the cars: doors, window bands (from, to, bays), single windows, display, yellow line, lettering (kind, from, z, height)
ECO=dict(doors=[(1.05,2.15)],bands=[(4.3,23.3,9)],disp=(3.3,3.75),logo=(23.5,),words=[(4.6,2.2),(21.3,2.2)],cdl=8.6)
CARS=dict(eco=ECO,
    end=dict(doors=[(1.05,2.15)],bands=[(4.3,18.2,7)],ones=[(19.9,21.4)],disp=(3.3,3.75),logo=(21.9,),words=[(4.6,2.2)],cdl=8.6,loco=True,bike=18.9),
    # ComfortJet: one window band, the name on the white of every car
    c883=dict(doors=[(24.6,25.7)],bands=[(3.0,21.5,9)],cdl=19.2,cj=4.9,loco=True,bike=23.1,scr=True),
    c885=dict(doors=[(.7,1.8)],bands=[(3.2,23.4,10)],cdl=5.0,cj=19.4,scr=True),
    c881=dict(doors=[(.7,1.8)],bands=[(2.85,23.6,13)],cdl=5.0,cj=19.4,yellow=(1.9,25.9),scr=True),
    c884=dict(doors=[(5.4,6.5)],bands=[(7.6,24.0,8)],ones=[(1.3,2.6)],disp=(4.0,4.65),cdl=18.0,cj=2.2,wheel=8.55),
    c882=dict(doors=[(6.2,7.3)],bands=[(8.3,12.2,2),(13.0,24.2,5)],disp=(4.6,5.2),words=[(16.9,3.4)],cdl=2.0,cj=21.2),
    c880=dict(doors=[(6.37,7.45),(25.0,26.05)],bands=[(8.1,22.3,9)],disp=(4.8,5.45),cdl=19.9,cj=9.1,yellow=(7.6,24.9),cab=True),
    # InterJet: separate windows, one door a side, at the end towards the first class
    i894=dict(doors=[(.7,1.85)],ones=[(2.68+2*i,4.18+2*i) for i in range(11)],cdl=19.5,ij=2.75,scr=True,yellow=(2.0,25.9),loco0=True),
    i897=dict(doors=[(6.4,7.5)],ones=[(8.5,9.9)]+[(11.25+1.85*i,12.65+1.85*i) for i in range(7)],disp=(4.8,5.3),cdl=9.0,ij=19.6),
    i895=dict(doors=[(.7,1.85)],ones=[(4.0+1.95*i,5.5+1.95*i) for i in range(10)],cdl=19.5,ij=4.1,scr=True),
    i896=dict(doors=[(.7,1.85)],ones=[(4.0+2*i,5.5+2*i) for i in range(9)],cdl=19.5,ij=4.1,scr=True,loco=True),
    bistro=dict(doors=[(6.2,7.4)],bands=[(8.4,12.3,2),(13.1,24.3,5)],disp=(4.6,5.2),logo=(3.9,),words=[(8.5,1.0),(16.9,3.4)],cdl=2.2,yellow=(7.6,12.4)),
    cabcar=dict(doors=[(6.42,7.57),(24.85,25.95)],bands=[(8.2,23.4,8)],disp=(4.88,5.50),logo=(4.35,),words=[(8.6,2.1),(22.5,1.2)],cdl=16.4,yellow=(7.7,24.7),cab=True),
    two=dict(doors=[(.75,1.85),(24.55,25.65)],bands=[(3.9,22.3,9)],disp=(3.0,3.45),logo=(22.4,),words=[(4.2,2.2)],cdl=8.6),
    first=dict(doors=[(.75,1.85),(24.55,25.65)],bands=[(3.9,22.3,9)],disp=(3.0,3.45),logo=(22.4,),words=[(4.2,1.2)],cdl=8.6,yellow=(2.0,24.4)),
    bike=dict(doors=[(.75,1.85),(7.3,8.5)],bands=[(9.3,23.6,7)],ones=[(4.2,6.0)],disp=(6.4,6.85),words=[(9.6,2.2)],cdl=13.0,bike=2.6,logo=()),
    last=dict(doors=[(.75,1.85),(24.55,25.65)],bands=[(3.9,22.3,9)],disp=(3.0,3.45),logo=(22.4,),words=[(4.2,2.2)],cdl=8.6,loco=True))
# the cars of each family in the order of the sheet: (car, True = the cab's side is at the rear)
T_,F_=True,False
ROW={"ceske-drahy/railjet":[("end",T_)]+[("eco",T_)]*4+[("bistro",T_),("cabcar",T_),("cabcar",F_),("bistro",F_)]+[("eco",F_)]*4+[("end",F_)],
     "ceske-drahy/interjet":[(k,T_) for k in ("i896","i895","i895","i897","i894")]+[(k,F_) for k in ("i894","i897","i895","i895","i896")],
     "ceske-drahy/comfortjet":[("c883",T_),("c881",T_),("c884",T_),("c885",T_),("c882",T_),("c880",T_),("c880",F_)],
     "obb/railjet":[(k,t) for t in (T_,F_) for k in ("oend","two","obist","otwo","ocab")]}[FAM]
CARS["first1"]=dict(ECO,yellow=(2.3,25.3),words=[(4.6,1.2),(22.0,1.2)]); CARS["rest"]={k:v for k,v in CARS["bistro"].items() if k!="yellow"}
_n=lambda k,**o:{**{a:b for a,b in CARS[k].items() if a!="yellow"},**o}; CARS["oend"]=_n("two",loco=True,bike=23.2,logo=()); CARS["otwo"]=_n("two",words=[(4.2,1.2)]); CARS["obist"]=_n("bistro"); CARS["ocab"]=_n("cabcar",doors=[(6.42,7.57)])
VEC=FAM.endswith("comfortjet")
if VEC: PZ=[.92,1.5,2.28,2.6,2.85,3.2,3.5,3.75,3.92,4.05]; PM=[.60,.58,.58,.70,.84,1.10,1.42,1.84,2.25,3.1]
else: PZ=[.92,1.5,2.0,2.4,2.7,3.1,3.5,3.8,3.95,4.05]; PM=[.60,.64,.74,.90,1.10,1.44,1.84,2.25,2.60,3.4]
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
def arch(z): return np.interp(z,[1.1,2.3,2.8,3.2,3.42,3.56],[1.15,1.32,1.58,2.02,2.55,3.3])        # where the front ends and its white edge begins
def cd(p,K,c,u,z,f,at):
    """Najbrt blue over white, navy line between; on the cab car a wave"""
    p.put(z>0,S_); p.put(z<1.92,N_); p.put(z<1.75,W_); p.put(f&(z>3.37),W_); t=LIV; y=K.get("yellow"); y and p.thin(f&(z>3.19)&(z<3.35)&(c>y[0])&(c<y[1]),(236,186,36)); return dict(roof=STEEL,edge=3.54,door=N_,skirt=(186,190,192),band=BK,low=N_,wd=N_,ld=S_)
def rj(p,K,c,u,z,f,at):
    """ÖBB railjet: bright red over the maroon window band, dark grey below"""
    R=(172,26,36); M_=(118,20,32); G=(56,58,66); p.put(z>0,R); k=f&(z<3.10)&(z>1.9); p.put(k&(z<2.98),M_); p.put(z<1.92,(206,38,40)); p.put(z<1.76,G); letters(p,f&(z>1.0),u,z,at(10.4,3.6),1.14,.46,"railjet",(92,94,102),.9,.12)
    return dict(roof=(66,69,75),edge=3.54,door=None,skirt=(150,152,154),band=(26,24,30),low=G,wd=(196,40,42),ld=(190,192,196))
def paint(p,K,turn,lead):
    x,z,f=p.x,p.z,p.flank; c=x if turn else L-x; u=np.where(p.y>0,L-x,x); same=(p.y>0)!=turn; at=lambda a,w: np.where(same,a,L-a-w); ay=p.ay; O.clear(); cab=K.get("cab"); O.update((rj if OBB else cd)(p,K,c,u,z,f,at)); ed=O["edge"]
    far=~f&((c>L/2) if cab else True); p.put(far&(z<3.9),(38,40,43)); OBB or p.put(~f&(z<3.9)&((c>L/2)&bool(K.get("loco"))|(c<L/2)&bool(K.get("loco0"))),(52,70,122)); p.put(z>ed,O["roof"]); p.seam(np.abs(z-ed)<.016,.62); rb=z>ed+.03; p.c[rb&(np.mod(ay+.04,.17)<.045)]*=.76
    if cab: front(p,c,u,z,f,turn,ed,same)
    for a,b in K["doors"]:
        q=f&(c>a)&(c<b)&(z<3.24); O["door"] and p.put(q,O["door"],.35); p.put(q&((np.minimum(c-a,b-c)<.04)|(z>3.20)),(20,24,44)); m=(a+b)/2; p.put(f&rr(c,z,m-.17,m+.17,1.35,2.98,.12),(22,24,28),.15); p.put(f&rr(c,z,m-.06,m+.06,2.55,2.75,.02),(210,214,216))
    for a,b,n in K.get("bands",()):
        p.put(f&rr(c,z,a,b,2.02,3.0,.14),O["band"],.18); g=np.linspace(a+.06,b-.06,n+1); [p.glass(f&rr(c,z,i+.06,j-.06,2.10,2.92,.07),True) for i,j in zip(g[:-1],g[1:])]
    for a,b in K.get("ones",()): p.put(f&rr(c,z,a,b,2.02,3.0,.14),O["band"],.18); p.glass(f&rr(c,z,a+.10,b-.10,2.10,2.92,.07),True)
    if "disp" in K: a,b=K["disp"]; p.put(f&rr(c,z,a,b,2.28,2.86,.04),(22,24,28),.2); b-a>.42 and p.put(f&rr(c,z,a+.08,b-.08,2.52,2.72,.01),(214,120,40))
    for a in K.get("logo",()):
        if OBB: letters(p,f,u,z,at(a,1.8),2.60 if len(K["doors"])>1 else 2.98,.26,"railjet",O["ld"],.62,.12)
        elif FAM.endswith("railjet"): z0=2.96 if cab else 2.98; cdlogo(p,f&same,u,z,a,z0,.24,(226,230,234)); cdlogo(p,f&~same,u,z,L-a-1.75,z0,.24,(226,230,234)); letters(p,f,u,z,at(a,1.75)+.42,z0,.24,"railjet",(226,230,234),.62,.12)
    if "cj" in K:                                                          # Comfort light blue, Jet dark and taller
        a=K["cj"]; letters(p,f,u,z,at(a,2.75),1.24,.36,"Comfort",(70,148,204),.60); letters(p,f,u,z,at(a,2.75)+1.82,1.24,.46,"Jet",N_,.58)
    if "ij" in K: a=K["ij"]; letters(p,f,u,z,at(a,1.5),1.28,.36,"Inter",(36,108,186),.50); letters(p,f,u,z,at(a,1.5)+1.0,1.28,.44,"Jet",N_,.46)             # "L01 957 Bf Eger, Interjet-Wagenzug, Endwagen", "Rail Business Days 2022, Interjet 01"
    if K.get("scr"): k=3.05 if K["doors"][0][0]<5 else L-3.05; p.put(f&rr(c,z,k-.13,k+.13,1.40,1.70,.02),(26,27,30),.2); p.put(f&rr(c,z,k-.10,k+.10,1.54,1.66,.01),(214,130,40))      # the display under the navy line, the brake handle below it
    if not OBB:                                                            # the grille in the roof over the doors at the end ("ČD ComfortJet coach, Děčín hl.n")
        for a,b in K["doors"]:
            e_=min(a,L-b)
            if e_<2 and not (cab and a<8): q=rb&(np.abs((c if a<L/2 else L-c)-2.15)<.78)&(ay>.66)&(ay<1.12); p.put(q,(150,160,180)); g=q&(np.abs((c if a<L/2 else L-c)-2.15)<.70)&(ay>.71)&(ay<1.07); p.put(g,(66,76,100)); p.c[g&(np.mod(c,.12)<.05)]*=.8
    if "wheel" in K: k=K["wheel"]; p.put(f&(np.abs(np.hypot(c-k,z-2.34)-.17)<.04),(228,232,234)); p.put(f&(np.hypot(c-k,z-2.78)<.07),(228,232,234)); p.put(f&(np.abs(c-k)<.04)&(z>2.34)&(z<2.72),(228,232,234))
    for a,w in K.get("words",()): p.word(f&(z>1.30)&(z<1.60),np.where(same,u,u-(L-2*a-w)),a,a+w,1.34,1.56,O["wd"],size=.085,much=.6)
    if not OBB: a=K["cdl"]; [cdlogo(p,f&(same==s),u,z,a if s else L-a-2.1,1.30,.34,N_) for s in (True,False)]; p.word(f,np.where(same,u,u-(L-2*a-2.1)),a+.65,a+2.1,1.36,1.58,S_,size=.075)
    if "bike" in K:                                                        # the white bicycle: wheels, frame, saddle, handlebar
        k,zc,WB=K["bike"],2.30,(228,232,234); [p.put(f&(np.abs(np.hypot(c-k-e*.40,z-zc)-.25)<.045),WB) for e in (-1,1)]
        for a,b,g,h in ((-.40,0,-.12,.40),(-.12,.40,.26,.40),(.26,.40,-.02,0),(-.02,0,-.40,0),(.40,0,.22,.56),(-.24,.48,0,.48),(.12,.58,.32,.58)): vx,vz=g-a,h-b; t=np.clip(((c-k-a)*vx+(z-zc-b)*vz)/(vx*vx+vz*vz),0,1); p.put(f&(np.hypot(c-k-a-t*vx,z-zc-b-t*vz)<.045),WB)
    for a in ([3.05] if not cab else [])+[L-3.05]: p.put(f&rr(c,z,a-.11,a+.11,1.08,1.34,.02),(190,32,34))
    p.weather(ed,dirt=.9,soot=[(L*.3,0,4,.9,.14)],ends=(1.2,L-1.2))
def front(p,c,u,z,f,turn,ed,same):
    e=-1 if turn else 1; ay=p.ay; yy=p.y*e; m=c; hood=(118,18,28) if OBB else (50,70,126); rim=(210,212,214) if not OBB else (196,30,36); a=arch(z)
    if OBB: R=(186,28,36); w=f&(m<6.42); p.put(w,R); p.put(w&(z<np.interp(m,[1.2,2.6,4.2,5.6],[1.0,1.36,1.86,2.3]))&(z<np.interp(m,[4.0,5.2,6.42],[2.3,1.95,1.92])),(210,50,34)); p.put(w&(z<np.interp(m,[4.6,5.4,6.42],[.9,1.45,1.76])),(56,58,66)); hood=(34,36,40)
    else:
        w=f&(m<6.42); p.put(w&(z<3.37),S_); hi=np.interp(m,[1.7,2.4,3.3,4.4,5.4,6.42],[.9,1.18,1.56,1.80,1.90,1.92]); lo=np.interp(m,[3.9,4.05,4.4,5.0,5.8,6.42],[1.02,1.20,1.45,1.62,1.72,1.75]); p.put(w&(z<hi),N_); p.put(w&(m>3.9)&(z<lo)&(z>1.02),W_)
    p.put((m<3.1)&(z>ed-.02)|(m<a)&(m<3.4),hood); ring=(m>=a)&(m<a+(.24 if not VEC else .20))&(ay>.95)&(z<3.56); p.put(ring,rim); p.put(f&(z>3.37)&(z<ed)&(m>2.4),rim if not OBB else (196,28,34))
    b=f&(m>a+.24)&(m<3.35)&(z>2.34+.12*(m-1.3))&(z<3.26); p.put(b,BK,.15); t=f&(m>3.48)&(m<4.35)&(z<3.25)&(z>2.72)&((z-2.72)>(m-3.48)*.62); p.put(t,BK,.15); g=b&(m>2.1)&(m<2.95)&(z>2.50)&(z<3.14); p.glass(g,False,(60,72,80))
    s=p.nx*e>.05; OBB and p.put(s&(m<2.9)&(z<2.42),(186,28,36)); OBB and p.put(s&(m<2.9)&(z>2.42)&(ay>1.10),(196,30,36))
    if VEC:
        p.put(s&(m<2.9)&(z>2.24)&(z<2.60),(206,210,212)); q=s&(m<1.6)&(z<2.24); p.put(q&(ay<1.36),(30,96,168)); [p.put(q&(ay<.86)&(np.abs(z-k)<.045),(18,38,86)) for k in (1.46,1.62,1.78,1.94,2.10)]; cdlogo(p,s,yy,z,-.26,2.30,.24,N_); p.word(s,yy,.34,.92,2.34,2.50,N_,size=.06)
        hw=np.interp(z,[2.64,3.72],[1.22,1.00]); w=s&(m<2.4)&(z>2.64)&(z<3.72)&(ay<hw); p.put(w,BK,.2); i=w&(ay<hw-.07)&(ay>.03)&(z>2.72)&(z<3.64); p.glass(i,False,(62,74,82)); p.put(i&(z>3.36),(140,150,154),.3); p.put(s&(z>3.76)&(z<3.97)&(ay<.24)&(m<2.9),(206,210,212)); zl,yl=1.78,1.12; le=s&(m<1.6)&(ay>.92)&(ay<1.34)&(z>1.50)&(z<2.20)
    else:
        hw=np.interp(z,[2.42,3.62],[1.24,1.02]); w=s&(m<2.3)&(z>2.42)&(z<3.62)&(ay<hw); p.put(w,BK,.2); i=w&(ay<hw-.07)&(z>2.62)&(z<3.54); p.glass(i,False,(62,74,82)); p.put(i&(z>3.26),(140,150,154),.3); [p.put(w&(np.abs(yy-k*.14-(z-2.5)*k*.30)<.028)&(z<3.25),(12,12,14)) for k in (-1,1)]; p.put(s&(np.abs(z-2.40)<.022)&(ay<1.36)&(m<2),(16,18,22))
        letters(p,s&(m<1.6),yy,z,-.36,1.96,.22,"railjet",(226,230,234),.62,.12); OBB or cdlogo(p,s&(m<1.6),yy,z,-.76,1.96,.22,(226,230,234)); p.word(s&(m<1.6),yy,-1.0,-.2,1.34,1.48,(214,218,222),size=.06); zl,yl=1.72,1.14; le=s&(m<1.6)&(ay>np.interp(z,[1.42,2.22],[1.0,.94]))&(ay<1.33)&(z>1.42)&(z<2.22)
    p.put(le,(28,30,33),.2); p.put(le&(np.hypot(ay-yl,z-zl-.24)<.10),(168,174,178),.1); light(p,e,s&(m<1.9)&(ay>.8),np.hypot(ay-yl,z-zl),.13); light(p,e,s&(m<3),np.hypot(ay,z-3.84),.10,red=(60,62,66),key=False); corner(p,e,zl,1.02,1.45,.14,1.9,L)
def car(K,turn):
    def make():
        cab=K.get("cab"); x0,x1=WE,L-WE; E=(0.02,6,0); N=lambda z: (nose(z),.58,2.9,.13)
        fr=(lambda z:(L-N(z)[0],*N(z)[1:])) if cab and not turn else (lambda z:(x1-float(np.interp(z,[3.6,4.05],[0,.05])),.10,3.0,0)); re=(lambda z:N(z)) if cab and turn else (lambda z:(x0+float(np.interp(z,[3.6,4.05],[0,.05])),.10,3.0,0))
        hull(SEC,fr,re,lambda p:paint(p,K,turn,not turn),None); X=lambda c:(c if turn else L-c); bc=lambda a,b,*r,**k: box(min(X(a),X(b)),max(X(a),X(b)),*r,**k); sk=O["skirt"]; rf=O["roof"]; cbuf=K.get("loco")
        skirts(L,3.7,sk); bc(1.3 if cab else .3,L-.3,-1.33,1.33,.86,.93,sk if not cab else O["low"],.8); [(bc(a+.02,b-.02,s*1.39-.02,s*1.39+.02,.72,.94,O["door"] or O["low"],.4),bc(a+.02,b-.02,s*1.38-.02,s*1.38+.02,.46,.72,sk,.5)) for a,b in K["doors"] for s in (-1,1)]
        for q in (.34,.66): bc(L*q-1.5,L*q+1.5,-.62,.62,4.03,4.09,tuple(int(v*.86) for v in rf),.6,.03)
        for Xb in (3.7,L-3.7): lbogie(Xb,2.5,d=.92,frame=(64,62,60),beam=(.44,.70),y=1.03,sand=False)
        for s in (-1,1): [box(Xb-.55,Xb+.55,s*1.30-.03,s*1.30+.03,.62,.93,sk,.6,.05) for Xb in (3.7,L-3.7)]
        for end in (0,1):                                                  # 0 = the cab's side
            if cab and end==0: continue
            a=lambda d:(d if end==0 else L-d); e=1 if (end==0)!=turn else -1; RB=(30,31,33)
            if cbuf and end==1 or K.get("loco0") and end==0:
                bc(a(.10),a(.3),-.70,.70,1.0,3.3,(44,45,48),.9); [rod((X(a(.125)),s*.76,1.02),(X(a(.125)),s*.76,3.28),.25,RB,.95,12) for s in (-1,1)]; rod((X(a(.125)),-.82,3.3),(X(a(.125)),.82,3.3),.25,RB,.95,12); buffers(X(a(0)),e,z=1.05,y=.875,rect=True,col=(48,49,51),reach=.35); hook(X(a(.06)),e,1.02); hoses(X(a(.2)),e)
            else: [bc(a(.0+k*.05),a(.05+k*.05),-1.31-.02*(k%2),1.31+.02*(k%2),1.05,3.42,RB if k%2 else (44,45,48),.95) for k in range(4)]; bc(a(0),a(.2),-1.05,1.05,3.4,3.78,RB,.95); bc(a(0),a(.3),-.3,.3,.7,1.1,(40,40,42),.8)
        if cab:
            e=-1 if turn else 1; DK=(54,56,60); bc(.42,1.25,-1.38,1.38,.60,.94,DK,.7,.05); [bc(.14,.60,s*.90-.36,s*.90+.36,.82,1.28,(58,60,63),.7,.06) for s in (-1,1)]; [bc(0,.12,s*.88-.34,s*.88+.34,.84,1.18,(44,45,46),.6,.05) for s in (-1,1)]; hook(X(.10),e,1.02); hoses(X(.30),e,ys=(.24,.36),z0=.46,z1=1.0)
            pl=(226,178,34) if not OBB else (58,58,62); bc(.85,1.25,-1.22,1.22,.34,.62,DK,.7,.05); plough(X(.52),e,pl,(40,42,46),wt=1.22,wb=1.05,top=.50,bottom=.17,lean=.05,depth=.8,slope=.5); horn(X(2.9),.3,4.10,e)
    return make
if __name__=="__main__":
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0
    run([(car(CARS[k],t),L,False) for k,t in ROW[i:]],check=dict(side=(L/2,2.3,L+2.4),photos=[("front",(L+9,-7.5,2.2),(L-5.5,-.1,2.1),32),("left",(L+9,7.5,2.2),(L-5.5,.1,2.1),32),("face",(L+13,0,2.0),(L-1,0,2.2),100),("roof",(L+14,12,16),(L/2+.8,0,2),45)]))

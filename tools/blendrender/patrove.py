# Double-deckers: Görlitz DDm (ČD Bdmteeo 294, 296), Škoda 13Ev (ČD 396, 297, 298), Bombardier "Wiesel" (ÖBB 86-33, 26-33). 26.8 m (86-33 27.1).
# Openings in metres off the vagonWEB side drawings; shape and paint after "Praha, Braník, vůz Bmto", "750 716 80-72 003 CZ-CD Ostrava bánské nádraží
# VOK", "Škoda 13Ev 86-72-004, Frenštát pod Radhoštěm", "20251026 Bf Marchegg ÖBB 86-33 000", "86-33 112-2 in Wien Hauptbahnhof, 2019 (01)" and "2017-09-14
# (101) ÖBB 86-33 and ÖBB 26-33 at Bahnhof Neulengbach" (Wikimedia Commons).
# m = metres from the front of the car (its cab, if it has one), u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
from coach import door,RUB,klass,bicycle
from taurus import obb
WE=.25; row=lambda a,n,d,w: [(round(a+i*d,2),round(a+i*d+w,2)) for i in range(n)]
GOR=dict(L=26.8,up=row(8.38,6,1.698,1.28),low=row(8.49,6,1.698,1.24),mid=[(2.20,3.43),(23.19,24.44),(25.01,25.75)],doors=[(6.57,8.13),(18.67,20.23)],kind="gor",span=(5.0,21.9),bog=(3.45,23.35),num=(5.6,21.07),logo=3.93,grille=(.85,1.75))      # "Kolín, patrový vůz Bdmteeo", lit at night
EV=dict(L=26.8,up=row(8.35,6,1.80,1.50),low=[(8.60,9.70),(10.05,11.50),(11.90,13.30),(13.70,15.05),(15.50,16.85),(17.25,18.40)],mid=[(2.35,3.50),(3.95,5.05),(21.85,22.95),(23.35,24.45),(24.85,25.95)],doors=[(6.40,7.95),(18.95,20.55)],kind="ev",span=(5.2,22.1),bog=(3.45,23.35),
    vent=[(7.20,8.25),(19.45,20.75)],num=(5.30,21.55),hatch=[(2.9,5.9),(22.8,26.0)],rings=[(8.3,9.5),(9.9,10.8),(11.2,12.5),(16.4,17.3),(17.8,18.7)],logo=(1.5,3.5),eu=21.95)      # "86-72 003 750 719 CZ-CD Ostrava": three cars from the side, six windows below and above in every one
WI=dict(L=26.8,up=[(6.3,7.65),(8.2,9.55),(10.0,11.4),(11.8,13.15),(13.6,14.9),(15.4,16.8),(17.2,18.6),(19.1,20.5),(3.4,4.5),(22.3,23.4)],mid=[(1.8,3.2),(3.4,4.5),(22.3,23.4)],low=[(8.2,9.55),(10.0,11.4),(11.8,13.15),(13.6,14.9),(15.4,16.8),(17.2,18.6)],doors=[(6.0,7.9),(18.9,20.8)],kind="wi",span=(5.9,20.9),bog=(3.3,23.5))
WC=dict(L=27.1,up=[(6.6,7.9),(8.5,9.8),(10.3,11.6),(12.1,13.4),(13.9,15.3),(15.7,17.0),(17.5,18.8),(19.4,20.8),(22.6,23.7)],mid=[(3.5,4.5),(22.6,23.7)],low=[(8.5,9.8),(10.3,11.6),(12.1,13.4),(13.9,15.3),(15.7,17.0),(17.5,18.8)],doors=[(6.3,8.2),(19.2,21.1)],kind="wi",span=(6.2,21.2),bog=(3.4,23.9),cab=True)
E3=dict(EV,cab=True,up=[(8.7,10.2),(10.5,12.0),(12.35,13.95),(14.2,15.75),(16.05,17.5),(17.75,19.1)],low=[(9.05,10.15),(10.70,12.10),(12.60,14.00),(14.40,15.80),(16.20,17.60),(18.00,19.00)],mid=[(22.30,23.35),(23.70,24.75),(25.05,26.05)],doors=[(6.70,8.30),(19.60,21.10)],
    vent=[(6.2,7.5),(19.6,20.7)],num=(3.6,21.8),hatch=[(2.7,5.9),(22.4,25.2)],rings=[(8.9,9.8),(10.5,11.8),(14.6,15.6),(16.4,17.6)],logo=(23.3,25.4),eu=5.6,first=(12.35,16.0))
ROWS_={"ceske-drahy/coach_patrove":[dict(GOR,bike=(6.57,8.13)),GOR],"ceske-drahy/13ev":[E3,dict(E3,turn=True),EV,dict(EV,bike=(18.95,20.55))],"obb/dosto":[WC,WI]}[FAM]
SECS=dict(gor=polysec([(1.37,.42),(1.39,.9),(1.39,3.16),(1.33,3.42),(1.20,3.78),(.98,4.14),(.66,4.44),(.34,4.58),(0,4.63)]),ev=polysec([(1.37,.42),(1.40,.9),(1.40,2.98),(1.36,3.26),(1.22,3.82),(1.04,4.18),(.72,4.48),(.36,4.60),(0,4.63)]),wi=polysec([(1.37,.42),(1.39,.9),(1.39,3.05),(1.35,3.30),(1.22,3.92),(1.02,4.24),(.70,4.50),(.35,4.61),(0,4.63)]))
NOSE=dict(ev=([.42,.95,1.3,2.0,2.4,3.0,3.5,4.0,4.3,4.5,4.63],[.62,.52,.52,.62,.82,1.18,1.58,2.06,2.48,2.95,3.9],.60,2.8,.16),wi=([.42,1.25,2.29,3.0,3.85,4.25,4.5,4.63],[.44,.42,.42,.78,1.24,1.52,1.80,2.4],.42,3.0,.12))
UP=dict(gor=(3.28,3.90),ev=(3.26,3.96),wi=(3.28,3.96)); MID=dict(gor=(1.86,2.86),ev=(2.03,2.86),wi=(1.90,2.72)); LOW=dict(gor=(.90,1.70),ev=(1.02,1.80),wi=(1.04,1.78)); O={}; LG=(206,210,213)
def nose(K,z): a=NOSE[K]; return float(np.interp(z,a[0],a[1]))
def gorlitz(p,S,m,u,f):
    z=p.z; p.put(z>0,NAVY); p.put(z<3.16,LG); p.put(z<3.06,SKY); p.put(z<2.02,NAVY); p.put(z<1.86,LG); p.put(z<.62,(46,48,53)); return dict(door=NAVY,roof=NAVY,edge=4.0,ends=SKY,wf=RUB,rib=True)
EVB,EVR,EVN=(34,124,202),(26,86,160),(26,58,112)                              # the brighter blue of the 13Ev
def ev13(p,S,m,u,f):
    z=p.z; p.put(z>0,EVR); p.put(f&(z<3.20),LG); p.put(f&(z<3.08),EVB); p.put(f&(z<2.00),EVN); p.put(f&(z<1.80),LG); p.put(f&(z<.94),EVN)
    if "first" in S: a,b=S["first"]; p.thin(f&(z>2.90)&(z<3.05)&(m>a)&(m<b),(236,186,36))
    for a,b in S["vent"]: p.put(f&rr(m,z,a,b,3.34,3.74,.05)|(z>3.34)&(z<3.74)&(m>a)&(m<b),(22,66,116))
    for a,b in S["hatch"]:                                                 # the big hatches of the air conditioning at both ends of the roof
        q=(z>3.86)&(m>a)&(m<b); p.put(q,(22,72,138)); p.seam((z>3.86)&((np.abs(m-a)<.05)|(np.abs(m-b)<.05)|(np.abs(m-(a+b)/2)<.04)|(np.abs(z-3.90)<.05))&(m>a-.05)&(m<b+.05),.55)
    for a,b in S["rings"]:
        n=round((b-a)/.31); [p.put(f&(np.abs(np.hypot(m-a-.155-k*.31,z-2.54)-.10)<.045),(206,84,140) if k==n-1 else (40,70,140) if k==1 and n>3 else (150,186,216)) for k in range(n)]
    a,b=S["logo"]; [cdlogo(p,g,u,z,c,1.24,.34,(40,52,92)) or p.word(g,u,c+.74,c+2.0,1.32,1.52,(40,52,92),size=.07) for g,c in ((f&(p.y>0),a),(f&(p.y<0),S["L"]-b))]
    a=S["eu"]; p.put(f&(m>a)&(m<a+.60)&(z>1.24)&(z<1.64),(32,64,152)); p.word(f,m,a+1.9,a+3.4,1.20,1.64,(54,66,100),size=.08,much=.46)
    return dict(door=(24,50,104),roof=EVR,edge=3.20,ends=EVN,wf=(18,26,40))
def cshuttle(p,S,m,u,f):
    z=p.z; G=(178,182,186); p.put(z>0,G); red=u<11.7+3.6*np.clip((z-.5)/3.6,0,1); p.put(red&(z<4.12),(198,30,36)); p.put(z<.62,(58,60,64)); p.put(z>4.12,(150,154,158)); return dict(door=(226,228,228),roof=(150,154,158),edge=4.12,ends=(74,77,80),wf=(44,47,50))
def cjet(p,S,m,u,f):
    z=p.z; p.put(z>0,(224,226,225)); p.put(f&(z<2.26),(200,30,32)); p.put(f&(z<1.84),(216,78,34)); p.put(f&(z<1.00),(200,30,32)); p.put(z<.60,(46,48,51)); p.put(z>4.14,(164,168,171)); a,b=S["up"][0][0]-.15,S["up"][7][1]+.15; p.put(f&rr(m,z,a,b,3.10,4.14,.1),(30,32,35),.3); a,b=S["low"][0][0]-.15,S["low"][-1][1]+.15; p.put(f&rr(m,z,a,b,.92,1.90,.08),(58,62,66),.35)
    return dict(door=(54,58,62),roof=(164,168,171),edge=4.14,ends=(74,77,80),wf=(30,32,35),seal=True)
def paint(p,S,turn):
    L,K=S["L"],S["kind"]; x,z,f=p.x,p.z,p.flank; m=x if turn else L-x; u=np.where(p.y>0,L-x,x); same=(p.y>0)!=turn; ay=p.ay; O.clear(); O.update((gorlitz if K=="gor" else ev13 if K=="ev" else cjet if LIV=="cityjet" else cshuttle)(p,S,m,u,f)); ed=O["edge"]; cab=S.get("cab"); e0=NOSE[K] if cab else None
    far=~f&(m>L/2 if cab else True); p.put(far&(z<ed+.2),O["ends"]); p.put(far&(ay<.74)&(z>1.0)&(z<3.3),(36,37,39),.8); p.seam(np.abs(z-ed)<.016,.6); lo=~((m>S["span"][0])&(m<S["span"][1]))
    if O.get("rib"): p.c[(z>4.0)&(np.abs(np.mod(x,1.9)-.95)<.02)]*=.8
    for a,b in S["doors"]:
        q=f&(m>a-.03)&(m<b+.03)&(z<2.64); p.put(q,(22,24,32)); c=(a+b)/2; h=(b-a)/2
        for s in (-1,1):
            d=f&rr(m,z,c+min(0,s*h)+.02,c+max(0,s*h)-.02,.44,2.60,.02); p.put(d,O["door"],.4); p.put(f&rr(m,z,c+s*h/2-h*.26,c+s*h/2+h*.26,1.06,2.38,.10),(20,21,23),.2); p.glass(f&rr(m,z,c+s*h/2-h*.20,c+s*h/2+h*.20,1.12,2.32,.08),True)
        O.get("seal") and p.put(q&(np.abs(m-c)<.05),(190,194,196)); O.get("seal") and p.put(q&(z<.56),(222,184,32))
    for k,zz in ((S["up"],UP[K]),(S["mid"],MID[K]),(S["low"],LOW[K])):
        for a,b in k: p.win(f,m if k is not S["up"] or K=="wi" else m-np.where(m<(a+b)/2,1,-1 if K=="gor" else .12)*(z-zz[0])*(.45 if K=="ev" else .28),a+.04,b-.04,*zz,.08,frame=.05,fcol=O["wf"],lit=True); k is S["mid"] and K=="gor" and p.put(f&(m>a+.06)&(m<b-.06)&(np.abs(z-zz[1]+.28)<.03),(158,163,166))
    num=(224,228,230)
    if K!="wi":
        wall=SKY if K=="gor" else EVB
        for g,left in ((f&(p.y>0),not turn),(f&(p.y<0),turn)):              # left = this side is seen with the front of the car at its left
            for n,c in enumerate(S["num"]): klass(p,g,u,c if left else L-c,1 if "first" in S and n==0 else 2,num,wall,z1=2.98 if K=="gor" else 2.84)
            if K=="gor":
                c=S["logo"]; cdlogo(p,g,u,z,c if left else L-c-.6,1.22,.38,NAVY); a,b=S["grille"]; a,b=(a,b) if left else (L-b,L-a); q=g&(u>a)&(u<b)&(z>1.02)&(z<1.56); p.put(q,(70,70,68)); p.seam(q&(np.mod(z,.12)<.05),.7)
    elif LIV=="cityjet": letters(p,f&(z<3.06),u,z,10.3,2.44,.56,"cityjet",(146,150,154),.66,.12); obb(p,f&same,u,z,3.3 if not cab else 4.9,2.78,.28,(200,30,34)); obb(p,f&~same,u,z,L-4.3 if not cab else L-5.9,2.78,.28,(200,30,34))
    else:
        for s in (True,False): cityshuttle_word(p,f&(same==s)&(u>1.2),u,z,1.85 if not(cab and s) else 2.55,1.04,.82)
        for c in (9.77,17.0): k=c+(.33 if cab else 0); p.put(f&(np.abs(m-k)<.09)&(z>1.04)&(z<1.78),(44,52,132))          # the blue strips of the 2nd class
        red=u<11.7+3.6*np.clip((z-.5)/3.6,0,1)
        for c in ([] if cab else [2.2])+[L-2.2]: g=f&(np.abs(m-c)<.50)&(z>3.40)&(z<3.84); p.put(g,np.where(red[g][:,None],(146,24,32),(150,154,158)) if False else (150,154,158)); p.put(g&red,(146,24,32)); p.seam(g&(np.mod(z,.11)<.045),.72)
        for c in (4.0,L-4.0): p.put((z>4.20)&(np.abs(m-c)<.55)&(ay>.42)&(ay<1.0),(112,116,120))
        if not cab:                                                         # the other side: the tall louvre of the machine room and its window ("2018-03-01 (420) ÖBB 50 81 26-33 229-7")
            g=f&~same&rr(u,z,.78,1.62,1.02,2.62,.04); p.put(g,(176,26,34)); p.seam(g&(np.mod(z,.26)<.05),.6); g=f&~same&rr(u,z,.80,1.60,2.70,3.10,.04); p.put(g,(128,20,28)); p.win(f&~same,u,2.38,3.22,1.90,2.72,.08,frame=.05,fcol=O["wf"],lit=True)
        q=f&same&(u>15.4)&(u<17.9)
        if not cab or True:                                                 # the weasel of the Wiesel on the grey
            a,b=u-16.6,z-2.50; w=(((a-.1)/1.25)**2+(b/.60)**2<1+.35*np.sin(a*5.5))&q; p.put(w,(104,118,138)); p.put(w&(np.abs(b+.02-.18*np.sin(a*2.6))<.15)&(np.abs(a)<.86),(196,112,54)); p.put(w&(np.hypot(a-.86,b-.24)<.19),(196,112,54)); letters(p,f&same,u,z,13.85,2.06,.28,"WIESEL",(84,92,106),.66); p.put(f&same&(m>L-9.6)&(m<L-8.1)&(z>.62)&(z<1.0),(104,118,138)); cab or bicycle(p,f&same,(m-8.88)/.42,(z-1.40)/.42,(226,228,228),t=.10)
        obb(p,f&~same,u,z,15.6 if cab else 14.6,2.28,.50,(200,30,34))
    if "bike" in S: a,b=S["bike"]; c=a+.40; x_=(m-c)/.30; y_=(z-.84 if K=="gor" else z-.84)/.30; q=f&(np.abs(x_)<1)&(np.abs(y_)<1); p.put(q&((np.abs(x_)>.84)|(np.abs(y_)>.84)),num); bicycle(p,q,x_,y_,num,t=.10)
    cab and (face_ev if K=="ev" else face_wi)(p,S,m,u,f,turn)
    p.weather(ed,dirt=.9,soot=[(L*.3,0,4,.9,.14)],ends=(.9,L-.9))
def face_ev(p,S,m,u,f,turn):
    e=-1 if turn else 1; z,ay,yy=p.z,p.ay,p.y*e; s=(p.nx*e>.05)&(m<4); n=np.interp(z,*NOSE["ev"][:2]); d=m-n; near=m<5.2
    q=f&near&(m>0)&(m<5.2); p.put(s&(z>1.28),EVB); a=np.interp(z,[2.2,2.6,3.06,3.3],[.30,.42,.86,1.6]); mask=(d<a)&(ay<1.38)&(z>np.interp(ay,[.9,1.06,1.4],[2.26,2.40,3.02]))|(z>3.20); p.put(mask&near,EVR); p.put((m<5.0)&(d>=a-.06)&(z>3.06)&(z<3.20),LG)
    p.put(f&(d<1.1)&(z>1.92)&(z<2.08),EVB); w=(d<1.7)&near&(z<1.94)&(z>1.24); p.put(w&(f|(ay>.75)&(z<1.64)),LG); p.put(s&(z>1.24)&(z<1.80)&(ay<1.18-(1.80-z)*.55)&(z<1.84-ay*.10),(120,125,130)); p.put((s|f&(d<1.3))&(z<1.26),(30,38,70))
    hw=np.interp(z,[2.36,3.9],[1.02,.84]); g=s&(z>2.36+.10*ay**2)&(z<3.86)&(ay<hw); p.put(g,(20,22,25),.2); i=g&(ay<hw-.08)&(z>2.52)&(z<3.76); p.glass(i,False,(58,70,78)); p.put(i&(z>3.52),(40,42,44),.3); p.put(i&(z>3.58)&(z<3.70)&(np.abs(yy)<.5)&(np.mod(yy,.11)<.07),(206,92,40)); p.put(s&(np.abs(yy-.12-(z-2.5)*.55)<.025)&(z>2.45)&(z<3.3),(12,12,14))
    cdlogo(p,s&(z<2.4),yy,z,-.30,1.99,.34,(228,232,234)); p.word(s,yy,-.42,.42,1.85,1.95,(222,226,230),size=.05,much=.6)
    le=(m<2.4)&(d<.62)&(z>1.62+.10*(1.3-ay))&(z<2.02)&(ay>.84); p.put(le,(34,38,46),.15); light(p,e,(m<2.2)&(ay>.7),np.hypot(ay-1.10,z-1.84),.13); corner(p,e,1.84,1.0,1.45,.14,2.4,S["L"]); light(p,e,(m<3.4)&s,np.hypot(ay,z-4.06),.12,red=(54,60,84),key=False); p.put(s&(np.abs(ay-.62)<.16)&(np.abs(z-4.02)<.07),(20,26,52))
    c=f&rr(m,z,2.42,2.80,2.16,2.98,.05); p.put(c,(30,32,36),.3); p.glass(f&rr(m,z,2.48,2.74,2.22,2.92,.04),False,(60,70,78))
def face_wi(p,S,m,u,f,turn):
    e=-1 if turn else 1; z,ay,yy=p.z,p.ay,p.y*e; cj=LIV=="cityjet"; s=(p.nx*e>.05)&(m<3); n=np.interp(z,*NOSE["wi"][:2]); d=m-n; RD=(200,30,34); BK=(28,30,33); BN=(72,76,81); OBBW=(226,228,228)
    if cj: p.put((d<.34)&(z>2.24)&(z<4.3),RD); p.put(s&(ay<1.12)&(z>2.30)|(z>3.9)&(d<.9)&(ay<1.0),BK); p.put(s&(z<2.28),OBBW); p.put(s&(z<1.88),RD); c=f&rr(m,z,1.05,2.60,2.36,3.34,.12)
    else: p.put(s&(z<2.28),RD); p.put((d<.42)&(z>3.20)&(z<4.12),RD); p.put(s&(z>3.20)&(z<4.12),RD); p.put((d<.46+.25*(z-2.2))&(z>2.26)&(z<3.22)&(m<2.7),BN); p.put((z>4.12)&(m<2.6),(150,154,158)); p.put(f&(m<2.65)&(z>2.30)&(z<3.20),BN); c=f&rr(m,z,1.62,2.56,2.38,3.12,.06)
    p.put(c,(26,28,31),.25); p.glass(c&(z>2.46)&(z<3.26)&(d>.2),False,(60,72,80))
    hw=np.interp(z,[2.36,3.18],[1.20,1.06]); g=s&(z>2.36)&(z<3.18)&(ay<hw); p.put(g,(22,24,27),.2); i=g&(ay<hw-.07)&(z>2.44)&(z<3.12); p.glass(i,False,(62,74,82)); p.put(i&(z>2.98),(138,148,152),.3); [p.put(g&(np.abs(yy-k*.34-(z-2.4)*k*.5)<.025)&(z<2.9),(12,12,14)) for k in (-1,1)]
    obb(p,s&(z<2.4),yy,z,-.27,1.96 if cj else 1.80,.20,RD if cj else OBBW); p.put(s&(ay>.62)&(ay<1.24)&(np.abs(z-1.56)<.13),(34,36,39),.3); light(p,e,s,np.hypot((ay-1.06)*.8,z-1.56),.12); light(p,e,s&(ay<.95),np.hypot((ay-.76)*.8,z-1.56),.08,white=(126,30,34),key=False); corner(p,e,1.54,.95,1.42,.14,1.5,S["L"]); light(p,e,(m<2.3)&s,np.hypot(ay,(z-3.48)*1.2),.13,red=(60,62,64),key=False)
def car(S):
    turn=S.get("turn",False)
    def make():
        L,K=S["L"],S["kind"]; cab=S.get("cab"); E=(.42,3.0,0); N=NOSE.get(K); t=lambda z: float(np.interp(z,[4.2,4.55,4.63],[0,.06,.3])); pl=lambda z: (WE+t(z),.16,3.0,0); ns=lambda z:(nose(K,z),*N[2:]); X=lambda m:(m if turn else L-m); bm=lambda a,b,*r,**k: box(min(X(a),X(b)),max(X(a),X(b)),*r,**k)
        fr=lambda z:(L-(ns(z) if cab and not turn else pl(z))[0],*(ns(z) if cab and not turn else pl(z))[1:]); re=lambda z: ns(z) if cab and turn else pl(z); a0,a1=S["span"]; cut=lambda x,y,z: (z<1.0-.0*x)&(((x if turn else L-x)<a0+.5*(z-.42))|((x if turn else L-x)>a1-.5*(z-.42)))
        hull(SECS[K],fr,re,lambda p:paint(p,S,turn),cut,dx=.03); bm(a0+.1,a1-.1,-1.3,1.3,.36,.60,(30,31,33),.9); bm(1.0 if cab else .3,L-.3,-1.30,1.30,.90,1.02,(40,42,45),.9); RB=(30,31,33)
        for Xb in S["bog"]: lbogie(X(Xb),2.5,d=.92,frame=(62,60,57),beam=(.44,.70),y=1.03,sand=False)
        for end in (0,1):
            if cab and end==0: continue
            at=lambda d:(d if end==0 else L-d); e=1 if (end==0)!=turn else -1; bm(at(.10),at(.3),-.66,.66,1.0,3.24,(58,59,62),.9); [rod((X(at(.125)),q*.74,1.02),(X(at(.125)),q*.74,3.26),.25,RB,.95,12) for q in (-1,1)]; rod((X(at(.125)),-.80,3.28),(X(at(.125)),.80,3.28),.25,RB,.95,12); buffers(X(at(0)),e,z=1.05,y=.875,rect=True,col=(48,49,51),reach=.5); hook(X(at(.06)),e,1.02); hoses(X(at(.2)),e)
        if cab:
            e=-1 if turn else 1; DK=(40,44,58) if K=="ev" else (52,54,57); bm(.44,.95,-1.28,1.28,.60,1.06,DK,.7,.05); [bm(.14,.60,q*.92-.36,q*.92+.36,.80,1.26,(62,64,67),.7,.06) for q in (-1,1)]; [bm(0,.12,q*.90-.34,q*.90+.34,.84,1.18,(46,47,49),.6,.05) for q in (-1,1)]; hook(X(.10),e,1.02); hoses(X(.28),e,ys=(.24,.36,.48),z0=.44,z1=1.0)
            pc=(226,178,34) if K=="ev" else (66,68,71); plough(X(.58),e,pc,(40,42,46),wt=1.20,wb=1.02,top=.58,bottom=.18,lean=.05,depth=.8,slope=.5); K=="ev" and horn(X(3.4),.4,4.66,e)
        if K=="ev": [bm(a+.3,b-.3,-.52,.52,4.54,4.66,(20,66,128),.5,.05) for a,b in S["hatch"]]
        elif K=="wi": [bm(c-1.3,c+1.3,-.60,.60,4.54,4.68,tuple(int(v*.82) for v in O["roof"]),.5,.05) for c in (4.3 if not cab else L*.5,L-3.4)]
        else: [bm(c-.35,c+.35,-.16,.16,4.60,4.70,tuple(int(v*.75) for v in O["roof"]),.6,.03) for c in np.arange(3.0,L-2,2.9)]
    return make
if __name__=="__main__":
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0; L=ROWS_[i]["L"]
    run([(car(S),S["L"],False) for S in ROWS_[i:]],check=dict(side=(L/2,2.3,L+2.4),photos=[("front",(L+9,-7.5,2.2),(L-5.5,-.1,2.3),32),("left",(L+9,7.5,2.2),(L-5.5,.1,2.3),32),("face",(L+13,0,2.0),(L-1,0,2.4),100),("roof",(L+14,12,16),(L/2+.8,0,2),45)]))

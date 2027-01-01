# Siemens-Duewag RegioSprinter (DB 654, ČD number 818): GW Train Regio, AŽD Praha, Die Länderbahn CZ.
# Cab module, short middle module, cab module: 10.20 + 4.40 + 10.20 m with half a joint each, 24.80 m over the buffers. A module has
# x=0 at its joint; m = metres from the buffers of its cab, s = m - .41 from the front of its body. Windows, doors and axles measured
# for the first drawing on "RegioSprinter v Karlových Varech" and "GW Train RegioSprinter" (agreeing within .1 m), dimensions from
# baureihe654.de; face and paint after "654 002 Strakonice", "818 247", "818 010 Třebívlice", "VT 42 Louny" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

L=10.20; LM=4.40; B=.41
SEC=polysec([(1.26,.28),(1.40,.48),(1.485,.95),(1.47,1.8),(1.40,2.80),(1.24,3.12),(1.00,3.30),(0,3.37)])
NZ=[.28,.45,.85,1.20,1.45,3.08,3.22,3.32,3.37]; NB=[.62,.50,.42,.41,.46,.82,.92,1.15,1.6]
def nose(z): return float(np.interp(z,NZ,NB))
WIN=[(3.05,4.80,1.58,2.78),(6.62,9.45,1.08,2.80)]; DOOR=(4.95,6.45)
GWG=(16,84,62); GWL=(70,156,62); GWO=(216,82,22); AZG=(62,158,52); AZY=(222,206,62); NAV=(30,44,98); VBG=(62,160,58); VBB=(28,62,138); VBY=(228,172,30)
V=dict(door=None,roof=None,cab=(150,154,156),house=None,logo=(226,230,228),led=(150,220,90),foot=None)
def word(p,a,z0,z1,w,col,size=.12,much=.4):
    for s in (1,-1): c=-s*(L-a); p.word(p.side(s),p.seen,c-w/2,c+w/2,z0,z1,col,size=size,much=much)
def gwtr(p,s,mid):                                                  # dark green cab, a lime crescent, orange
    z=p.z; p.put(z<5,GWO)
    if not mid:
        lo=pchip([.3,1.2,2.2,3.2,3.9,4.35],[.86,.86,.95,1.28,2.1,3.40],np.clip(s,.3,4.35)); up=pchip([.3,1.2,2.0,2.7,3.2,3.45],[1.20,1.20,1.32,1.75,2.55,3.40],np.clip(s,.3,3.45))
        p.put((z>lo)&(s<4.35),GWL); p.put((z>up)&(s<3.45),GWG); word(p,3.2+B,1.00,1.46,2.9,(228,232,230),.17,.36)
    return dict(door=(30,70,54),roof=GWO,house=GWO if KIND[0]==0 else (196,198,198),cab=GWG,hood=GWG,logo=(228,232,230))
def azd(p,s,mid):                                                   # 818 010, 818 008: green, a yellow band over the windows that turns down the corners, a navy disc behind the cab
    z=p.z; p.put(z<5,AZG); p.put(p.flank&(z>2.84)&(z<3.20),AZY)
    if not mid: p.put((s<1.0+.0*z)&(p.ay>1.16)&(z>.5)&(z<3.20),AZY); p.put((s<.50)&(p.ay>1.20)&(z>.5),AZY); d=np.hypot(s-2.30,z-1.72); p.put(p.flank&(d<.78),NAV); word(p,2.30+B,1.52,1.94,1.1,(226,230,232),.10,.45)
    return dict(door=NAV,roof=AZG,house=(58,130,52),cab=(160,164,166),hood=AZG)
def vogt(p,s,mid):                                                  # VT 42: blue over the windows and down the corner, a yellow line from the corner to the door
    z=p.z; p.put(z<5,VBG); p.put(p.flank&(z>2.84),VBB)
    if not mid: e=pchip([.3,1.2,2.0,2.84,3.3],[.95,.75,.85,1.25,2.0],np.clip(z,.3,3.3)); p.put(p.flank&(s<e),VBB); q=(z>.86)&(z<1.14)&(s<4.95); p.put(q,VBY); word(p,3.6+B,1.24,1.46,1.3,(36,52,96),.08); word(p,2.3+B,1.24,1.50,.5,(222,226,224),.09)
    return dict(door=VBB,roof=VBB,house=None,cab=(34,40,52),hood=VBG,foot=VBG)
LIVERIES=dict(oranzovozelena=gwtr,svestkovadraha=azd,vogtlandbahn=vogt)
O=dict(V); TAIL=[False]; KIND=[0]

def sides(p,s,mid):
    m,z=s,p.z
    for sg in (1,-1):
        q=p.side(sg)
        for a,b,z0,z1 in ([(.24,3.86,1.08,2.80)] if mid else WIN): p.put(q&rr(m,z,a-.06,b+.06,z0-.07,z1+.07,.06),(24,26,29),.3); p.win(q,m,a,b,z0,z1,.05,frame=0); p.put(q&(np.abs(z-2.42)<.022)&(m>a)&(m<b),(70,76,82)); [p.put(q&(np.abs(m-c)<.025)&(z>z0)&(z<z1),(24,26,29)) for c in ((a+b)/2,)] if b-a>2 else None
        if mid: continue
        a,b=DOOR; d=q&(m>a)&(m<b)&(z>.46)&(z<2.92); p.put(d,(26,28,32),.3)
        for k in (0,1): c=a+(b-a)*(k+.5)/2; p.win(q,m,c-.28,c+.28,1.12,2.80,.05,frame=0); p.put(q&rr(m,z,c-.28,c+.28,.52,1.08,.04),O["door"])
        p.seam(q&((np.abs(m-a)<.02)|(np.abs(m-b)<.02)|(np.abs(m-(a+b)/2)<.02))&(z>.46)&(z<2.92),.4)
        c=poly(m,z,[(.34,1.20),(.60,1.02),(1.10,1.00),(1.72,1.36),(1.72,2.80),(1.00,2.80),(.78,2.5)]); p.put(q&c,BLACK,.25); p.glass(q&poly(m,z,[(.48,1.30),(.68,1.16),(1.06,1.14),(1.60,1.48),(1.60,2.70),(1.08,2.70),(.90,2.48)]),False,(52,62,72)); louvre(p,q&(m>2.06)&(m<2.16)&(z>1.7)&(z<2.7),z,.10,(30,32,35),(70,74,78))
        louvre(p,q&(m>2.6)&(m<3.5)&(z>.44)&(z<.80),z,.08,(36,38,40),(92,70,52) if LIV=="oranzovozelena" else (48,104,46)); p.seam(q&(np.abs(m-1.84)<.014),.6)
def paint(p):
    x,z,ay,yy=p.x,p.z,p.ay,p.y; s=L-x-B; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,s,False)); p.put((z>3.12)&(s>1.3),O["roof"]); p.put((z>3.12)&(s<=(4.35 if LIV=="oranzovozelena" else 1.3)),GWL if LIV=="oranzovozelena" else O["hood"]); p.put((z>3.12)&(s<=(3.45 if LIV=="oranzovozelena" else 1.3)),O["hood"]); sides(p,s,False)
    f=(p.nx>.30)&(s<2.2); hw=np.interp(z,[1.42,3.14],[1.20,1.08])
    if LIV=="svestkovadraha": p.put(f&(ay<1.16),AZG)
    if LIV=="vogtlandbahn": p.put(f&(ay<1.24),VBG); p.put(f&(ay>1.24)&(z>.5),VBB); p.put(f&(z>.86)&(z<1.10),VBY)
    ws=f&(z>1.42)&(z<3.16)&(ay<hw); p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>1.48)&(z<3.10); p.put(g,(66,82,90),.06); p.put(g&(z>2.76),(30,33,37),.2); p.put(g&(z>2.84)&(z<3.00)&(ay<.55)&(noise(p.y,z,.06,3)>.46),O["led"]); p.put(g&(z<1.76),(84,96,102),.3); p.put(g&(z>2.28)&(z<2.72)&(ay>.10)&(ay<.96),(136,148,150),.25); p.put(g&(ay<.03)&(z>1.9),(34,37,41))
    for k in (-1,1): p.put(ws&(np.abs(yy-k*(1.02-(z-1.40)*.62))<.025)&(z<2.1),(16,16,18))
    Y,Z=(1.06,1.07) if KIND[0]==2 and FAM=="gw-train-regio/818" else (.80,1.62)
    h=f&rr(ay,z,Y-.17,Y+.17,Z-.09,Z+.09,.03); p.put(h,(200,202,200) if Z<1.3 else (40,44,48)); p.put(f&rr(ay,z,Y-.11,Y+.11,Z-.055,Z+.055,.03),(226,52,44) if TAIL[0] else (246,240,214),.1); p.k[f&rr(ay,z,Y-.19,Y+.19,Z-.16,Z+.16,.03)]=(0,0,1); p.k[(p.nx>.05)&(p.nx<=.30)&(np.abs(z-Z)<.12)&(s<1.2)]=(0,0,.5)
    p.word(f,yy,-.48,.40,1.24,1.38,O["logo"],size=.07,much=.42); p.word(f,yy,-1.18,-.70,1.25,1.36,O["logo"],size=.06,much=.45); louvre(p,f&(yy>.66)&(yy<1.12)&(z>1.21)&(z<1.39),z,.06,(26,44,34),(74,150,70))
    if KIND[0]==0: p.put(f&(ay<.70)&(z>.72)&(z<1.18),(20,21,23),.7); p.put(f&(ay<.70)&(z>.72)&(z<1.18)&(noise(p.y,z,.10,12)>.60),(86,84,78),.7)
    else: p.put(f&(ay<.34)&(z>.60)&(z<1.16),(20,21,23),.7)
    p.weather(3.14,light=0,soot=[(L-2.9,-.2,1.4,.6,.55)],ends=(-1,L-1.6))
def module(p):
    p.put(p.z>0,WHITE); O.update(LIVERIES[LIV](p,p.x,True)); p.put(p.z>3.12,O["roof"]); sides(p,p.x-.15,True); p.weather(3.14,light=0,soot=[],ends=(-1,99))

def joint(x0,x1):
    for k in range(2): a=x0+(x1-x0)*k/2; box(a+.01,a+(x1-x0)*.40,-1.36+.05*k,1.36-.05*k,.50,3.20-.05*k,(38,40,43) if k else (60,62,66),.9)
def cab(kind,tail=False):
    def f():
        KIND[0]=kind; TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.42,3.0,.13),lambda z:(.15,.02,8,0),paint,None); X=lambda m:L-B-m; bx=lambda a,b,*r,**k:box(X(b),X(a),*r,**k); joint(0,.15); rc=tuple(int(min(255,c*1.06)) for c in O["roof"])
        axle(X(2.60)); bx(3.5,5.0,-.92,.92,.22,.60,(38,38,40),.8,.03); bx(.6,9.5,-1.2,1.2,.26,.50,(24,24,25)); box(L-B-.45,L-B+.02,-1.02,1.02,.16,.42,(38,40,43),.7,.03); box(L-B-.02,L-B+.06,-1.05,1.05,.14,.28,(30,31,33),.6,.02)
        if kind==0: buffers(L,1,z=1.02,y=.875,rect=False,col=(30,31,33),reach=B+.08); hook(L-.12,1,.95); [prim("cyl",(L-.16,k*.42,.66),(.07,.07,.44),(206,160,40) if j else (24,24,26),.6) for k in (-1,1) for j in (0,)]; hoses(L-B+.05,1)
        else: box(L-.62,L-.05,-.14,.14,.78,.98,(60,60,62),.5); box(L-.36,L-.02,-.26,.26,.60,1.14,(150,142,122) if FAM=="gw-train-regio/818" else (44,45,48),.7,.09)
        bx(.62,1.55,-.55,.55,3.33,3.41,O["cab"] if O["cab"]!=GWG else (150,146,136),.5,.02); [bx(.80+.10*k,1.30,-.03,.03,3.40+.07*k,3.48+.07*k,(26,26,28),.5) for k in range(4)]
        prim("cyl",(X(2.65),-.20,3.50),(.28,.28,.42),(70,72,74),.6); prim("cyl",(X(2.1),.55,3.44),(.16,.16,.22),(200,202,200),.5)
        if O["house"]:
            if kind==0: bx(5.3,9.2,-.80,.80,3.30,3.66,O["house"],.5,.10); bx(5.5,9.0,-.60,.60,3.645,3.675,(84,88,92),.7,0); [fan(X(c),0,3.68,.44) for c in (6.1,7.0,7.9)]
            else: bx(7.6,9.3,-.60,.60,3.32,3.50,O["house"],.5,.05)
        else: bx(8.2,9.2,-.45,.45,3.34,3.44,rc,.5,.03); bx(5.4,6.2,-.45,.45,3.34,3.42,tuple(int(c*.7) for c in rc),.6,.02)
        for k in (-1,1): box(L-B-.62,L-B-.52,k*1.60-.07,k*1.60+.07,2.05,2.50,(24,25,28),.5,.03); box(L-B-.62,L-B-.56,k*1.28,k*1.60+.03*k,2.86,2.90,(30,31,34),.5) if k>0 else box(L-B-.62,L-B-.56,-1.63,-1.28,2.86,2.90,(30,31,34),.5); box(L-B-.60,L-B-.56,k*1.60-.02,k*1.60+.02,2.48,2.90,(30,31,34),.5)
    return f
def middle(kind):
    def f():
        KIND[0]=kind; O.clear(); O.update(V); hull(SEC,lambda z:(LM-.15,.02,8,0),lambda z:(.15,.02,8,0),module,None); joint(0,.15); joint(LM-.15,LM); axle(.85); axle(LM-.85); box(.3,LM-.3,-1.15,1.15,.26,.55,(28,28,29)); 
        if O["house"]: box(.7,LM-.7,-.75,.75,3.30,3.60 if kind==0 else 3.48,O["house"],.5,.08); [fan(x,0,3.62 if kind==0 else 3.50,.42) for x in (1.5,2.2,2.9)]
        else: box(1.6,2.8,-.45,.45,3.34,3.43,tuple(int(c*.8) for c in O["roof"]),.5,.03)
    return f
def unit(k): return [(cab(k),L,False),(middle(k),LM,False),(cab(k,True),L,True)]
if __name__=="__main__":
    rows={"azd-praha/818":unit(0),"die-landerbahn-cz/654":unit(2),"gw-train-regio/818":unit(0)+unit(2)}[FAM]
    if "CHECK" in os.environ and os.environ.get("KIND"): rows=unit(int(os.environ["KIND"]))
    run(rows,check=dict(side=(L/2,1.9,11.6),photos=[("front",(L+5.0,-3.4,1.7),(L-1.9,-.1,1.75),38),("left",(L+5.0,3.4,1.7),(L-1.9,.1,1.75),38),("roof",(L+14,9,12),(L/2+1,0,1.8),62)]))

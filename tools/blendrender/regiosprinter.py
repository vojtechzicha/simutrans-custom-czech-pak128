# Siemens-Duewag RegioSprinter (DB 654, ČD number 818): GW Train Regio, AŽD Praha, Die Länderbahn CZ.
# Cab module, short middle module, cab module: 10.20 + 4.40 + 10.20 m with half a joint each, 24.80 m over the buffers. A module has
# x=0 at its joint; m = metres from the buffers of its cab, s = m - .41 from the front of its body. Windows, doors and axles measured
# for the first drawing on "RegioSprinter v Karlových Varech" and "GW Train RegioSprinter" (agreeing within .1 m), dimensions from
# baureihe654.de; face and paint after "654 002 Strakonice", "818 247", "818 010 Třebívlice", "VT 42 Louny" (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
# Checked and lettered on 2 January 2027 on "Nádraží Kralovice u Rakovníka, vlak Die Länderbahn", "Rakovník, vlak Švestkové dráhy" and
# "GW Train RegioSprinter": solved by their symmetry, doors and windows right within .1 m.

L=10.20; LM=4.40; B=.41
SEC=polysec([(1.26,.28),(1.40,.48),(1.485,.95),(1.47,1.8),(1.40,2.80),(1.24,3.12),(1.00,3.30),(0,3.37)])
NZ=[.28,.45,.85,1.20,1.45,3.08,3.22,3.32,3.37]; NB=[.62,.50,.42,.41,.46,.82,.92,1.15,1.6]
def nose(z): return float(np.interp(z,NZ,NB))
WIN=[(3.05,4.80,1.58,2.78),(6.62,9.45,1.08,2.80)]; DOOR=(4.95,6.45)
GWG=(16,84,62); GWL=(70,156,62); GWO=(216,82,22); AZG=(62,158,52); AZY=(222,206,62); NAV=(30,44,98); VBG=(62,160,58); VBB=(28,62,138); VBY=(228,172,30)
V=dict(door=None,roof=None,cab=(150,154,156),house=None,logo=(226,230,228),led=(150,220,90),foot=None,face=None,esko=False)
def both(p,s):
    """each side: mask, metres from left to right as it is seen, at(a, b) = where a span given from the front begins there, left = the cab stands at the left"""
    for k in (1,-1): yield p.side(k),(s if k>0 else -s),(lambda a,b,k=k:a if k>0 else -b),k>0
W_=(228,232,230)
def gwt(p,q,u,z,a,z0,w,col=W_): h=w/7; MK.text(p,q,u,z,a,z0,h*.86,"GW",col,width=w*.27,slant=.2,bold=.05*w/3); MK.text(p,q,u,z,a+w*.30,z0,h,"TRAIN",col,width=w*.66,slant=.2,bold=.05*w/3)
def second(p,q,u,z,a,col,z1=2.80):
    """the tall 2 with its signs behind the cab"""
    MK.digit(p,q,u,z,a,2,col,z1-.34,z1); [p.put(q&(np.abs(u-a)<.11)&(np.abs(z-z1+.50+.17*k)<.06),col) for k in range(3)]
def gwtr(p,s,mid):                                                  # dark green cab, a lime crescent, orange
    z=p.z; p.put(z<5,GWO)
    if not mid:
        lo=pchip([.3,1.2,2.2,3.2,3.9,4.35],[.86,.86,.95,1.28,2.1,3.40],np.clip(s,.3,4.35)); up=pchip([.3,1.2,2.0,2.7,3.2,3.45],[1.20,1.20,1.32,1.75,2.55,3.40],np.clip(s,.3,3.45))
        p.put((z>lo)&(s<4.35),GWL); p.put((z>up)&(s<3.45),GWG)
        for q,u,at,left in both(p,s): gwt(p,q,u,z,at(1.46,4.79),.89,3.33); second(p,q,u,z,at(2.66,2.66),W_); MK.text(p,q,u,z,at(2.25,2.85),1.58,.08,"Jihočeský kraj",W_,width=.58); p.put(q&(np.hypot(u-at(2.55,2.55),z-1.76)<.07),W_)
    return dict(door=(30,70,54),roof=GWO,house=GWO if KIND[0]==0 else (196,198,198),cab=GWG,hood=GWG,logo=W_,face="gw")
def azd(p,s,mid):                                                   # 818 010, 818 008: green, yellow over the windows up to the roof and down the corners, a plum behind the cab
    z=p.z; p.put(z<5,AZG); p.put(p.flank&(z>2.86)&(z<3.24),AZY)
    if not mid:
        e=pchip([.6,1.2,2.0,2.84,3.24],[.30,.36,.60,1.02,1.7],np.clip(z,.6,3.24)); p.put((s<e)&(p.ay>1.16)&(z>.72)&(z<3.24),AZY)
        for q,u,at,left in both(p,s):
            c=at(2.52,2.52); D=np.hypot(u-c,z-1.11); p.put(q&(D<.80),W_); p.put(q&(D<.775),NAV); MK.text(p,q,u,z,c-.60,1.18,.30,"Švestková",W_,width=1.18,slant=.3); MK.text(p,q,u,z,c-.28,.76,.28,"dráha",W_,width=.72,slant=.3); second(p,q,u,z,at(2.77,2.77),W_)
            c=at(4.05,4.05); k=1 if 1 else 0; p.put(q&(np.hypot((u-c)/.15,(z-1.36)/.22)<1),NAV); p.put(q&(np.abs(z-1.34-(u-c+.45)*.55)<.022)&(u>c-.5)&(u<c),W_); p.put(q&(np.hypot(u-c-.02,z-1.36)<.045),(150,190,70))
    return dict(door=NAV,roof=AZG,house=(58,130,52),cab=(160,164,166),hood=AZG,face="azd")
def vogt(p,s,mid):                                                  # VT 39, VT 42: blue over the windows and down the corner to the foot, a yellow line from the face to the door
    z=p.z; p.put(z<5,VBG); p.put(p.flank&(z>2.84),VBB); K_=(28,40,62)
    if mid: return dict(door=VBB,roof=VBB,house=None,cab=(34,40,52),hood=VBG,foot=VBG)
    q=(z>.66)&(z<.96)&(s<4.92); p.put(q,VBY); e=pchip([.3,.7,1.2,2.0,2.84,3.3],[.52,.36,.40,.66,1.12,2.0],np.clip(z,.3,3.3)); p.put(p.flank&(s<e),VBB)
    for q,u,at,left in both(p,s):
        a=at(3.0,4.75); [p.put(q&(np.abs(z-1.14-.075*k)<.024)&(u>a+k*.02)&(u<a+.24+k*.02),(40,110,200)) for k in range(3)]; MK.text(p,q,u,z,a+.34,1.13,.17,"Die Länderbahn",K_,width=1.38,slant=.15,bold=.02)
        a=at(1.90,2.74); D=(np.abs(u-a-.17)*1.1+np.abs(z-1.28))<.20; [p.put(q&D&w,c_) for w,c_ in (((z>1.34),(60,150,70)),((z<1.22),(190,50,50)),((np.abs(z-1.28)<=.06)&(u<a+.17),(60,120,180)),((np.abs(z-1.28)<=.06)&(u>=a+.17),(230,170,40)))]; [MK.text(p,q,u,z,a+.40,1.36-.13*k,.085,t,W_,width=w) for k,(t,w) in enumerate((("DOPRAVA",.34),("ÚSTECKÉHO",.44),("KRAJE",.25)))]
    return dict(door=VBB,roof=VBB,house=None,cab=(34,40,52),hood=VBG,foot=VBG,face="dlb",esko=True)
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
    if LIV=="vogtlandbahn": p.put(f&(ay<1.24),VBG); p.put(f&(z>.66)&(z<.96),VBY); p.put(f&(ay>1.24)&(z>.3),VBB); p.put(f&(np.abs(ay-.95)<.09)&(np.abs(z-.81)<.08),(150,26,28))
    if O["esko"]:
        for q,u,at,left in both(p,s): c=at(7.45,7.45); a_,b_=u-c,z-2.32; D=np.hypot(a_,b_); p.put(q&(D<.19),W_); p.put(q&(D<.165),(28,92,170)); p.put(q&(D<.12)&((np.abs(b_)<.026)|(np.abs(np.abs(b_)-.09)<.026)|((a_<0)&(b_>0)|(a_>0)&(b_<0))&(np.abs(np.abs(a_)-.08)<.026)),W_); [p.put(q&(np.abs(np.hypot(u-c-k*.13,z-1.78)-.09)<.02),W_) for k in (-1,1)]; p.put(q&(np.abs(z-1.95)<.018)&(np.abs(u-c)<.11),W_)
    ws=f&(z>1.42)&(z<3.16)&(ay<hw); p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>1.48)&(z<3.10); p.put(g,(66,82,90),.06); p.put(g&(z>2.76),(30,33,37),.2); MK.text(p,g,yy,z,-.55,2.85,.13,{"gw-train-regio/818":"NOVÉ ÚDOLÍ","azd-praha/818":"MOST"}.get(FAM,"RAKOVNÍK"),O["led"],width=1.1 if FAM!="azd-praha/818" else .5); p.put(g&(z<1.76),(84,96,102),.3); p.put(g&(z>2.28)&(z<2.72)&(ay>.10)&(ay<.96),(136,148,150),.25); p.put(g&(ay<.03)&(z>1.9),(34,37,41))
    for k in (-1,1): p.put(ws&(np.abs(yy-k*(1.02-(z-1.40)*.62))<.025)&(z<2.1),(16,16,18))
    Y,Z=(1.06,1.07) if KIND[0]==2 and FAM=="gw-train-regio/818" else (.80,1.62)
    h=f&rr(ay,z,Y-.17,Y+.17,Z-.09,Z+.09,.03); p.put(h,(200,202,200) if Z<1.3 else (40,44,48)); p.put(f&rr(ay,z,Y-.11,Y+.11,Z-.055,Z+.055,.03),(226,52,44) if TAIL[0] else (246,240,214),.1); p.k[f&rr(ay,z,Y-.19,Y+.19,Z-.16,Z+.16,.03)]=(0,0,1); p.k[(p.nx>.05)&(p.nx<=.30)&(np.abs(z-Z)<.12)&(s<1.2)]=(0,0,.5)
    MK.text(p,f,yy,z,-1.16,1.24,.11,{"gw":"818 247-9","azd":"818 008-5","dlb":"VT 39"}[O["face"]],W_,width=.52 if O["face"]!="dlb" else .32); O["face"]=="gw" and gwt(p,f,yy,z,-.50,1.24,.95); O["face"]=="azd" and (MK.text(p,f,yy,z,-.44,1.24,.13,"AŽD",W_,width=.26,bold=.01),MK.text(p,f,yy,z,-.08,1.23,.15,"Míša",W_,width=.34,slant=.3)); O["face"]=="dlb" and MK.text(p,f,yy,z,-.14,1.25,.10,"Mars",W_,width=.28); louvre(p,f&(yy>.66)&(yy<1.12)&(z>1.21)&(z<1.39),z,.06,(26,44,34),(74,150,70))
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
            if kind==0 and not tail: bx(7.2,9.72,-.82,.82,3.28,3.66,O["house"],.5,.10); bx(4.7,7.2,-.76,.76,3.28,3.58,(44,46,48),.7,.03); [fan(X(c),0,3.59,.46) for c in (5.3,6.0,6.7)]
            elif kind==0: bx(8.6,9.72,-.82,.82,3.28,3.66,O["house"],.5,.10)
            else: bx(7.6,9.3,-.60,.60,3.32,3.50,O["house"],.5,.05)
        else: bx(8.2,9.2,-.45,.45,3.34,3.44,rc,.5,.03); bx(5.4,6.2,-.45,.45,3.34,3.42,tuple(int(c*.7) for c in rc),.6,.02)
        for k in (-1,1): box(L-B-.62,L-B-.52,k*1.60-.07,k*1.60+.07,2.05,2.50,(24,25,28),.5,.03); box(L-B-.62,L-B-.56,k*1.28,k*1.60+.03*k,2.86,2.90,(30,31,34),.5) if k>0 else box(L-B-.62,L-B-.56,-1.63,-1.28,2.86,2.90,(30,31,34),.5); box(L-B-.60,L-B-.56,k*1.60-.02,k*1.60+.02,2.48,2.90,(30,31,34),.5)
    return f
def middle(kind):
    def f():
        KIND[0]=kind; O.clear(); O.update(V); hull(SEC,lambda z:(LM-.15,.02,8,0),lambda z:(.15,.02,8,0),module,None); joint(0,.15); joint(LM-.15,LM); axle(.85); axle(LM-.85); box(.3,LM-.3,-1.15,1.15,.26,.55,(28,28,29)); 
        if O["house"]: box(.22,LM-.22,-.80,.80,3.28,3.60 if kind==0 else 3.48,O["house"],.5,.08); [fan(x,0,3.62 if kind==0 else 3.50,.42) for x in (1.5,2.2,2.9)]
        else: box(1.6,2.8,-.45,.45,3.34,3.43,tuple(int(c*.8) for c in O["roof"]),.5,.03)
    return f
def unit(k): return [(cab(k),L,False),(middle(k),LM,False),(cab(k,True),L,True)]
if __name__=="__main__":
    rows={"azd-praha/818":unit(0),"die-landerbahn-cz/654":unit(2),"gw-train-regio/818":unit(0)+unit(2)}[FAM]
    if "CHECK" in os.environ and os.environ.get("KIND"): rows=unit(int(os.environ["KIND"]))
    run(rows,check=dict(side=(L/2,1.9,11.6),photos=[("front",(L+5.0,-3.4,1.7),(L-1.9,-.1,1.75),38),("left",(L+5.0,3.4,1.7),(L-1.9,.1,1.75),38),("roof",(L+14,9,12),(L/2+1,0,1.8),62)]))

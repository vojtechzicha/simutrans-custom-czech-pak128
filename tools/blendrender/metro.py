# The Prague metro: 81-71M (lines A and B) and M1 (line C), each a fixed set of five cars.
# A cab car has x=0 at its joint and its cab at +x; an intermediate car is the same at both ends. X = metres from the joint behind the car.
# 81-71M: doors, windows and heights measured on a broadside of three cars ("Spojka do depa Hostivar, most manipulacni trati"), its mask after
# "Metro 3349, Zlicin" and "Skoda 81-71M"; the two pale first sets after the pictures of metro.cz, 30 July 2014. M1: after "Depo Kacerov, dve
# soupravy M1", "Metro M1 on test track", "Strizkov, vlaky metra ve stanici" (roofs), the adverts after "Vodafone metro", "Siemens M1 train, Budejovicka,
# Emirates advertisement" and "Praha, Prosek, stanice metra, reklamni vlak (T), II (T)" (Komercni banka), all Wikimedia Commons.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

M1=FAM.endswith("m1"); CAR=[19.521,19.206,19.206,19.206,19.521] if M1 else [19.398,19.21,19.21,19.21,19.398]; G=.20; S=dict(k=0,cab=True,tail=False)
MID=19.206/2; DW,PITCH=(1.75,4.5) if M1 else (1.38,4.6); DOORS=[MID+PITCH*q for q in (-1.5,-.5,.5,1.5)]; PAN=[MID+PITCH*q for q in (-1,0,1)]
RED=(206,34,38); GREY=(126,130,135); PALE=(212,215,214); WT=(220,222,222); K=(28,30,33)
SIL=(178,182,186); OR=(236,76,44); DP=(98,102,107); VOD=(222,36,30); EMI=(168,26,42); SC=(214,40,44)
if M1:
    SEC=polysec([(1.18,.62),(1.31,.82),(1.355,1.15),(1.355,2.75),(1.325,3.05),(1.24,3.30),(1.08,3.48),(.80,3.59),(.4,3.64),(0,3.65)])
    PZ=[.62,.85,1.2,1.55,2.0,2.6,3.1,3.4,3.58,3.65]; PM=[.36,.16,.06,.10,.24,.44,.63,.80,1.15,1.7]; D0=(.62,3.0,.14)
else:
    SEC=polysec([(1.29,.66),(1.345,.80),(1.355,1.5),(1.35,2.75),(1.31,3.02),(1.22,3.24),(1.02,3.44),(.72,3.56),(.36,3.62),(0,3.63)])
    PZ=[.66,1.2,1.6,2.4,3.1,3.42,3.56,3.63]; PM=[.10,.05,.06,.13,.24,.40,.70,1.2]; D0=(.42,3.4,.10)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
W1,W2=(248,244,222),(226,52,44)
def lamp(p,y,z0,r=.085):
    f=p.nx>.05; D=np.hypot(p.ay-y,p.z-z0); p.put(f&(D<r),W2 if S["tail"] else W1,.08); p.k[f&(D<.19)]=(0,0,1); p.k[(p.nx>.03)&(p.ay>1.12)&(p.ay<1.36)&(np.abs(p.z-z0)<.13)]=(0,0,.45)
def sign(p,g,z0,z1,w,s,col=(232,48,62)): MK.text(p,g,p.y,p.z,-w,z0,z1-z0,s,col,width=2*w)
def em(p,g,y,z,zc,h,col): p.put(g&(np.abs(y)<h*1.1*np.clip((z-zc+h*.75)/(h*1.5),0,1))&(z>zc-h*.75)&(z<zc+h*.6),col)
def wing(p,g,y,z,zc,h,col,back):
    """the metro's sign: a triangle on its tip with an M cut into it and a stroke on either side"""
    em(p,g,y,z,zc,h,col); p.put(g&(np.abs(z-zc-h*.18)<h*.42)&((np.abs(np.abs(y)-h*.30)<h*.09)|(np.abs(y)<h*.24)&(np.abs(z-zc-h*.42+np.abs(y)*0-(np.abs(y)-h*.12)*1.2)<h*.12)),back)
def onpanel(p,X,c): return np.where(p.y>0,c-X,X-c)                                        # metres from the middle of a panel, left to right as the side is seen
def palm(p,f,v,a,z0,h):
    for d,k in ((-.10,1.0),(.10,.84)): p.put(f&(np.abs(v-a-d)<.035)&(p.z>z0)&(p.z<z0+h*k),WT); p.put(f&(np.hypot(v-a-d,(p.z-z0-h*k)*1.1)<.17),WT)
    p.put(f&(np.abs(v-a)<.28)&(p.z>z0-.02)&(p.z<z0+.05),WT)
def emirates(p,f,X,c,k):
    """what stands on the red train: palms, the red square with the airline's emblem and name, the Burj Khalifa, a falcon, a camel, a jeep in the dunes"""
    z=p.z; v=onpanel(p,X,c)
    if k!=1:
        p.put(f&(np.abs(v-.42)<.46)&(z>.98)&(z<1.90),(222,40,46)); MK.text(p,f,v,z,.06,1.08,.20,"Emirates",WT,width=.74); e=v-.42
        p.put(f&((np.abs(np.hypot(e+.02,(z-1.45)*1.1)-.11)<.035)|(np.abs(z-1.57)<.025)&(np.abs(e-.02)<.14)|(np.abs(z-1.66)<.02)&(np.abs(e+.03)<.08)|(np.abs(e-.07-(z-1.6)*.2)<.03)&(z>1.5)&(z<1.84)),WT)
        palm(p,f,v,-.55,.92,.66)
        q=f&(np.abs(v-1.18)<.16)&(z>1.2)&(z<1.80)&(np.mod(z,.12)<.05); p.put(q&(v<1.24+.08*np.sin(z*37)),(232,196,200))
    else:
        for w,t in ((.14,1.18),(.11,1.36),(.075,1.56),(.04,1.72),(.02,1.92)): p.put(f&(np.abs(v+.75)<w)&(z>.90)&(z<t),WT)
        p.put(f&(np.abs(v-.05)<.05)&(z>1.40)&(z<1.74)|f&(np.abs(v-.05)<.10)&(z>1.56)&(z<1.64),WT)
        b=v-.62; p.put(f&((np.hypot(b/1.6,(z-1.52+.10*np.cos(np.clip(b,-.25,.25)*14)))<.13)|(np.abs(np.abs(b)-.14)<.03)&(z>1.08)&(z<1.5)|(np.abs(b+.24)<.035)&(z>1.44)&(z<1.78)|(np.abs(z-1.76)<.04)&(np.abs(b+.28)<.08)),WT)
        d=v-1.15; p.put(f&(z>.92)&(np.abs(z-.94-.16*np.clip(1-np.abs(d)/.32,0,1))<.05),WT)
def jeep(p,f,X,c):
    z=p.z; v=onpanel(p,X,c); h=.92+.42*np.clip(1-np.abs(v-.30)/.55,0,1)**1.3; p.put(f&(np.abs(v)<.84)&(z>1.10)&(z<h),WT); b=v+.34
    p.put(f&(np.abs(b)<.34)&(z>1.24)&(z<1.44),WT); p.put(f&(np.abs(b+.03)<.22)&(z>1.44)&(z<1.60)&~((np.abs(np.abs(b+.03)-.10)<.07)&(z>1.47)&(z<1.57)),WT); [p.put(f&(np.hypot(b-s*.20,z-1.22)<.07),WT) for s in (-1,1)]
# ---- 81-71M
def mask81(p,m):
    z,ay,y=p.z,p.ay,p.y; a=m<.46; p.put(a,(200,203,205)); p.put(a&(z<1.14),WT); p.put((m<1.3)&(z>3.38)&(p.nx>.02)|(z>3.46)&(m<.9),(88,92,97)); f=(p.nx>.05)&(m<1.2); low=1.24+.14*(ay/1.1)**2-.10
    g=f&(ay<1.13)&(z>low)&(z<3.40); p.put(g,K,.25); i=g&(ay<1.05)&(z>1.74)&(z<3.02); p.glass(i,False,(64,74,82)); p.put(i&(z>2.66)&(z<2.90),(104,114,120),.3); p.put(i&(z<1.96)&(ay<.8),(34,38,42)); p.put(i&(np.abs(y-.34+(z-1.74)*.55)<.026)&(z<2.5),(12,12,14)); sign(p,g,3.07,3.29,.74,"Smíchovské nádraží")
    wing(p,g,y,z,1.60,.13,(226,228,230),K); MK.text(p,f,y,z,-1.02,.88,.15,"3349",(70,74,78),width=.40); p.put(g&(ay>.52)&(ay<.88)&(z>1.33)&(z<1.50),(58,62,66),.2); lamp(p,.76,1.415); p.put(f&(np.abs(z-1.14)<.018),(150,154,156))
def body81(p,X,m):
    x,z,f=p.x,p.z,p.flank; cab=S["cab"]; pale=LIV=="bilocervena"; side=f|(np.abs(p.ny)>.1); p.put(z>0,GREY if not pale else PALE); p.put(z<1.63,WT if not pale else PALE); p.put(z>3.24,(168,172,176) if not pale else PALE); p.put(z>3.40,(92,96,101))
    rib=f&((np.abs(z-2.14)<.022)|(np.abs(z-2.40)<.022)|(np.abs(z-2.66)<.022)); p.put(rib,(160,164,168) if not pale else (232,234,233)); [p.seam(f&(np.abs(z-q)<.018),.84) for q in (.96,1.12,1.28,1.72 if pale else 1.0)]
    p.put((z>3.05)&(z<3.24),RED); p.put((z>2.98)&(z<3.05),WT)
    if not pale: p.thin(side&(z>1.37)&(z<1.53)&(m>(2.35 if cab else -9)),RED)
    if not pale and cab: q=np.interp(m,[1.95,2.35],[1.04,1.37]); p.thin(f&(z>q)&(z<q+.16)&(m>.46)&(m<=2.35),RED)
    for c in DOORS:
        q=f&(np.abs(X-c)<DW/2); u=X-c; p.put(q&(z>.86)&(z<1.64),WT if not pale else PALE); p.put(f&p.rr(X,c-DW/2,c+DW/2,1.64,2.95,.12)|q&(z>1.64)&(z<2.0),RED); p.thin(q&(z>1.37)&(z<1.53)&(np.abs(u)>.12),RED)
        for s in (-1,1): p.win(f,X,c+s*.345-.145,c+s*.345+.145,1.86,2.74,.13,frame=0)             # a little smaller than real, or the red frame is lost
        p.put(q&(np.abs(u)<.045)&(z>.86)&(z<2.95),(34,36,39)); p.seam(f&(np.abs(np.abs(u)-DW/2)<.022)&(z>.86)&(z<2.9),.55); p.put(f&(np.abs(u)<.10)&(z>2.97)&(z<3.10),(70,26,28))
    for c in PAN: p.win(f,X,c-.84,c+.84,1.98,2.84,.15,frame=.045); p.put(f&(np.abs(X-c)<.82)&(np.abs(z-2.62)<.028),(206,209,210)); p.put(f&(np.abs(X-c)<.022)&(z>2.62)&(z<2.84),(206,209,210))
    for c in (.80,)+(() if cab else (2*MID-.80,)): p.win(f,X,c-.27,c+.27,1.98,2.86,.16,frame=.045)
    if cab: d=f&p.rr(m,.55,1.13,.92,2.92,.08); p.put(d,(98,102,107)); p.seam(d&~p.rr(m,.59,1.09,.96,2.88,.07),.5); p.win(f,m,.68,1.0,1.72,2.72,.08,frame=.05,lit=False); mask81(p,m)
# ---- M1
def face1(p,m):
    z,ay,y=p.z,p.ay,p.y; f=(p.nx>.05)&(m<2); c=SIL; p.put((m<.62)&(z<1.62),c); hw=np.interp(z,[1.58,1.72,2.2,3.0,3.42,3.5],[1.10,1.24,1.23,1.14,1.02,.9]); g=f&(ay<hw)&(z>1.58)&(z<3.46); p.put(g,K,.22); i=g&(ay<hw-.07)&(z>1.68)&(z<3.02); p.glass(i,False,(64,74,82)); p.put(i&(z>2.70)&(z<2.92),(110,120,126),.3); p.put(i&(z<2.05)&(ay<.9),(36,40,44)); p.put(i&(np.abs(y-.05+(z-1.7)*-.5)<.028)&(z<2.7),(12,12,14)); sign(p,g,3.08,3.32,.26,"Háje")
    em(p,f,y,z,1.34,.15,RED); p.put(f&(ay>.80)&(ay<1.22)&(z>1.24)&(z<1.52),(40,43,46),.2); lamp(p,1.0,1.38,.10); p.put(f&(ay<.62)&(z<.90)&(z>.70),(36,38,41),.6)
    e=.36+np.interp(z,PZ,PM); p.put(p.flank&(m>e)&(m<e+.27)&(z>1.56)&(z<3.34),SC); q=p.flank&(m>.62)&(m<1.52); p.put(q&((np.abs(z-1.10+.10*(m-.6))<.075)|(np.abs(z-.84)<.05)),(30,32,35))
def letters(p,f,u,z):
    """KB, read from the left on both sides"""
    for s in (1,-1):
        q=p.side(s)&(z>1.28)&(z<1.60); v=(-u if (s>0) else u)*1.0; h=np.abs(z-1.44); p.put(q&((np.abs(v-.04)<.045)|(v>.04)&(v<.26)&(np.abs(h-(v-.06)*.85)<.05)),K); b=q&(v>.36)&(v<.60); p.put(b&((v<.45)|(v>.54)&(h>.025)|(h>.11)|(h<.04)),K)
def people(p,f,X,c,w):
    """the red and black figures of Komercni banka: legs under the windows, heads on the roof's edge"""
    n=6; u=(X-c+w/2)/w*n; i=np.floor(u); t=u-i-.5; col=(i<3); on=f&(np.abs(X-c)<w/2); legs=on&(p.z>.98)&(p.z<1.94)&(np.abs(np.abs(t)-.17)<.11)|on&(p.z>1.62)&(p.z<1.94)&(np.abs(t)<.27); head=on&((p.z>3.04)&(p.z<3.20)&(np.abs(t)<.34)|(np.hypot(t*w/n,p.z-3.28)<.115))
    for g in (legs,head): p.put(g&col,(204,40,44)); p.put(g&~col,(24,25,28))
def body1(p,X,m):
    x,z,f=p.x,p.z,p.flank; cab=S["cab"]; ad=LIV if LIV!="stribrnocervena" else None; base={"vodafone":VOD,"emirates":EMI}.get(ad,SIL); own=(X<2*MID-1.95) if cab else X>-9           # the cab end keeps its paint under an advert
    p.put(z>0,SIL); p.put(z<.84,(120,124,128)); p.put(own&(z>.84),base); p.put(z>3.46,(140,145,149)); p.put(z>3.58,(122,127,131)); b=f&(z>1.95)&(z<3.03)&((m>.92) if cab else (X>-9)); p.put(b,K,.25)
    stripe=ad in(None,"komercnibanka"); p.thin(f&(z>1.52)&(z<1.79)&((m>1.7) if cab else (X>-9)),OR) if stripe else None; p.thin(f&(z>1.52)&(z<1.79)&(m>1.7)&~own,OR) if cab else None
    for c in DOORS:
        u=X-c; q=f&(np.abs(u)<DW/2)&(z>1.06)&(z<3.27); dp={"vodafone":(226,228,228),"emirates":EMI}.get(ad,DP); p.put(q&(z<1.95),dp); p.put(q&(z>3.03)&(z<3.27),dp if ad!="komercnibanka" else DP); p.thin(q&(z>1.52)&(z<1.79),OR) if stripe else None; p.put(q&(z>1.95)&(z<3.03),K,.25)
        for s in (-1,1):
            p.win(f,X,c+s*.44-.31,c+s*.44+.31,2.02,2.98,.05,frame=0); p.put(q&(np.abs(u-s*.06)<.022)&(z>1.95),SC)
            if ad=="vodafone": p.put(f&(np.hypot(X-c-s*.44,z-1.72)<.10),VOD)
        if ad=="emirates" and c==DOORS[-1]: jeep(p,f,X,c)
        p.put(q&(np.abs(u)<.035),(30,32,35)); p.seam(f&(np.abs(np.abs(u)-DW/2)<.022)&(z>1.06)&(z<3.27),.5)
    for c in PAN:
        for s in (-1,1): p.win(f,X,c+s*.62-.50,c+s*.62+.50,2.02,2.92,.10,frame=.035,fcol=(118,122,126))
        w=PITCH-DW
        if ad=="vodafone": p.put(f&(np.hypot(X-c,z-1.52)<.27),WT); p.put(f&(np.hypot(X-c,z-1.52)<.13),VOD); [p.put(f&(np.abs(np.hypot(X-c-d,z-zc)-r)<.05),WT) for d,zc,r in ((-.85,1.28,.20),(.9,1.18,.15))]; MK.text(p,f,onpanel(p,X,c),z,-.46,.98,.17,"vodafone",WT,width=.92,bold=.02)
        if ad=="emirates":                                                               # the white line along the roof's edge can't be read on the photograph
            emirates(p,f,X,c,PAN.index(c)); p.put((p.ay>.9)&(np.abs(X-c)<1.25)&(z>3.24)&(z<3.46)&(np.mod(X-c,.19)<.085)&(np.mod(X-c,1.14)<.95),WT)
        if ad=="komercnibanka":
            p.put(f&(np.abs(X-c)<w/2)&(z>.92)&(z<1.95),(226,228,228)); p.put((np.abs(X-c)<w/2)&(z>3.03)&(z<3.46),(214,217,218)) if c!=PAN[1] else None
            if c!=PAN[1]: people(p,f,X,c,w-.3)
            else: sq=f&(np.abs(X-c-.40*np.where(p.y>0,1,-1))<.20); p.put(sq&(z>1.44)&(z<1.64),(206,34,40)); p.put(sq&(z>1.24)&(z<1.44),K); letters(p,f,X-c,z)
    for c in (1.12,)+(() if cab else (2*MID-1.12,)): p.win(f,X,c-.48,c+.48,2.02,2.92,.10,frame=.035,fcol=(118,122,126))
    if cab:
        d=f&(m>.98)&(m<1.80)&(z>1.0)&(z<3.20); p.put(d&(z<1.95),SIL); p.thin(f&(m>1.02)&(m<1.75)&(z>1.52)&(z<1.52+.27*np.clip((m-1.0)/.7,0,1)),OR); p.win(f,m,1.06,1.70,1.98,3.06,.06,frame=.04,lit=False); p.seam(f&((np.abs(m-.98)<.02)|(np.abs(m-1.80)<.02))&(z>1.0)&(z<3.2),.5); p.put(f&(np.abs(m-1.96)<.028)&(z>1.15)&(z<2.75),(170,174,177)); em(p,f,m-2.06,z,2.72,.14,(226,228,230)); face1(p,m)
def paint(p):
    X=p.x; m=CAR[S["k"]]-X; z=p.z; (body1 if M1 else body81)(p,X,m)
    e=(np.abs(p.nx)>.6)&((X<1) if S["cab"] else True); p.put(e&(p.ay<.46)&(z>.95)&(z<2.9),(70,74,78)); p.win(e,p.y,-.26,.26,1.9,2.7,.06,lit=False); p.weather(3.25,light=.03,dirt=1.0)
def cut(x,y,z): return z<.6
def vehicle(k,tail=False):
    def f():
        l=CAR[k]; cab=k in(0,4); S.update(k=k,cab=cab,tail=tail); front=(lambda z:(l-nose(z)+.02,*D0)) if cab else (lambda z:(l-G-.18*max(0,(z-3.3)/.35),.16,3.5,.03)); hull(SEC,front,lambda z:(G+.18*max(0,(z-3.3)/.35),.16,3.5,.03),paint,cut); b0=MID-6.3; b1=MID+6.3
        for c in (b0,b1):
            bogie(c,2.1)
            for s in (-1,1): prim("box",(c,s*1.27,.30),(.62,.16,.07),(182,150,40),.6); prim("box",(c,s*1.16,.38),(.9,.10,.16),(60,58,55),.7)
        box(.5,l-.6,-1.1,1.1,.55,.80,(28,28,30)); q=(54,57,60)
        for a,b,w in ((b0+2.0,b0+3.4,0),(b0+3.9,b0+6.6,1),(b0+7.0,b0+8.3,1),(b0+8.7,b1-1.9,0)):
            for s in (-1,1): box(a,b,s*.85-.33,s*.85+.33,.24,.70,q,.8,.04) if w else prim("cyl",((a+b)/2,s*.9,.46),(b-a,.40,.40),(66,69,72),.7,axis="x")
        for e,X in ((-1,0),)+(((1,l),) if not cab else ()): prim("cyl",(X-e*.24,0,.72),(.48,.24,.24),(58,60,62),.6,axis="x"); [rod((X-e*.20,y,.95),(X-e*.0,y,.70),.05,(24,24,26)) for y in (-.5,.5)]; box(min(X,X-e*.20),max(X,X-e*.20),-.42,.42,1.0,1.06,(60,62,64))
        if cab:
            if M1: prim("cyl",(l-.10,0,.80),(.42,.26,.26),(120,123,126),.5,axis="x"); [rod((l-.15,s*.16,.66),(l+.02,s*.16,.66),.07,(70,72,74)) for s in (-1,1)]; [(rod((l-1.0,s*1.16,3.20),(l-.62,s*1.48,3.12),.07,(30,32,35)),box(l-.70,l-.56,s*1.48-.08,s*1.48+.08,2.46,3.10,(26,28,31),.5,.03)) for s in (-1,1)]
            else: prim("cyl",(l-.14,0,.84),(.50,.40,.40),(168,171,176),.5,axis="x"); prim("cyl",(l+.0,0,.80),(.28,.28,.28),(40,42,44),.6,axis="x"); [box(l-.42,l-.31,s*1.42-.08,s*1.42+.08,2.14,2.86,(26,28,31),.5,.03) for s in (-1,1)]; [rod((l-.50,s*1.25,2.86),(l-.36,s*1.44,2.80),.06,(30,32,35)) for s in (-1,1)]
            box(l-1.7,l-.95,-.9,.9,.34,.62,(34,36,38),.8)
        if M1: [box(x-.62,x+.62,-.42,.42,3.63,3.715,(150,154,158),.5,.02) for x in np.arange(2.6,l-2.2,3.55)]; [box(x-.50,x+.50,-.32,.32,3.715,3.725,(98,103,107),.6) for x in np.arange(2.6,l-2.2,3.55)]
        else: [(box(x-.30,x+.30,s*.60-.17,s*.60+.17,3.52,3.66,(112,116,121),.6,.03),box(x+.28,x+.31,s*.60-.13,s*.60+.13,3.55,3.64,(40,43,46),.7)) for x in np.arange(2.9,l-2.4,1.25) for s in (-1,1)]
    return f
if __name__=="__main__":
    L=CAR[0]; run([(vehicle(k,k==4),CAR[k],k==4) for k in range(5)],check=dict(side=(L/2,1.9,22),photos=[("left",(L+4.6,4.4,1.8),(L-3.0,.3,1.9),30),("right",(L+4.6,-4.4,1.8),(L-3.0,-.3,1.9),30),("roof",(L+10,11,13),(L/2+1,0,2),50)]))

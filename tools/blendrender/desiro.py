# Siemens Desiro Classic (VT 642): Arriva vlaky, ČD, DB Regio, Die Länderbahn (trilex).
# Half a unit has x=0 at the Jakobs bogie and its cab at +x, m = metres from the coupler, 20.85 m. Doors, windows, bogies and roof
# equipment after the maker's data sheet "Dieselmechanischer Triebzug DESIRO VT 642"; nose, face, paint and roof after
# "Tanvald (IMG 20220722 175815)", "Zittau 642.037", "642DB (642 073 B W)", "(642 112 A W)", "642 013 in Praha-Libeň",
# "Elbe-Labe-Sprinter Decin" (Wikimedia Commons).
# Solved again on 2 January 2027: doors, windows, seam and roof on "642 343 D-DLB Liberec - Machnin" (both halves from the side, every
# edge equally far from the joint, 16.00 m between the pivots), checked on "642 013 in Praha-Libeň", "Tanvald (IMG 20220722 175815)" and
# "Nádraží Liberec, Siemens Desiro na lince RE2 (01)" (.1-.2 m). Paints also after "HOLEŠOVICE 20220826 175603", railcolornews.com 5 Jan 2023
# (642 336), railway-news.com March 2022 (642 591, VVO), zeleznicni-magazin.cz and zdopravy.cz 17 July 2024 (the green units of ČD).
# The left side has a blank panel where the right one has its third low window. Not seen again: trilex with the green foot.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

L=20.85
SEC=polysec([(1.20,.30),(1.34,.50),(1.40,.95),(1.415,1.5),(1.40,2.3),(1.33,2.95),(1.14,3.38),(.80,3.60),(0,3.70)])
NZ=[.30,.45,.80,1.20,1.60,2.05,2.50,2.90,3.20,3.45,3.60,3.70]; NB=[1.05,.72,.48,.36,.34,.46,.80,1.28,1.82,2.45,3.1,4.0]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.30),3.70)]))[0])
HI=[(4.55,5.85),(6.15,7.45),(7.75,9.05)]; LO=[(12.78,13.85),(14.17,15.42),(15.72,17.00),(17.30,18.55),(18.88,20.00)]; DOOR=(10.90,12.35)
H0,H1,G0=1.95,2.95,1.28                                             # window over the cab bogie, its top, foot of the windows of the low floor
ROOFG=(138,143,148); AB=(20,136,170); AN=(54,60,68); DBR=(186,20,24); DBW=(198,200,200); DUKG=(64,152,48); SKG=(66,70,76); ORA=(222,98,22); TRG=(70,152,60)
V=dict(roof=ROOFG,hood=ROOFG,band=(50,54,60),door=(176,180,184),skirt=SKG,chin=SKG,lip=(66,70,76),logo=(196,28,32),ac=(104,109,115),mirror=BLACK,low=None,light=0,led=(214,206,70),recess=(18,19,21),sill=None,dglass=.85,two=(6.0,6.0),twoc=(222,226,230),face=None,num=(226,230,234),noband=False,chip=None)
def sides(p,m):
    """each side: mask, metres from left to right as it is seen, at(a, b) = where a span given in m begins there, left = the cab stands at the left"""
    for s in (1,-1): yield p.side(s),(m if s>0 else -m),(lambda a,b,s=s:a if s>0 else -b),s>0
def arr(p,q,u,z,a,z0,k,col):
    """Arriva since 2018: the A of strokes, the name, the small line under it"""
    c,d=u-a-.18*k,z-z0; p.put(q&(d>-.02*k)&(d<.34*k)&(np.abs(np.abs(c)-(.34*k-d)*.50)<.030*k),col); p.put(q&(np.abs(d-.10*k-np.abs(c)*.35)<.028*k)&(np.abs(c)<.20*k),col)
    MK.text(p,q,u,z,a+.45*k,z0+.06*k,.26*k,"arriva",col,width=1.0*k,bold=.018*k); p.word(q,u,a+.75*k,a+1.45*k,z0-.10*k,z0-.02*k,col,size=.045*k,much=.45)
def esko(p,q,u,z,c,zc):
    a,b=u-c,z-zc; p.put(q&(np.hypot(a,b)<.20),(226,232,236)); p.put(q&(np.hypot(a,b)<.17),(28,92,170)); p.put(q&(np.hypot(a,b)<.12)&((np.abs(b)<.026)|(np.abs(np.abs(b)-.09)<.026)|((a<0)&(b>0)|(a>0)&(b<0))&(np.abs(np.abs(a)-.08)<.026)),(232,236,240))
def dbsign(p,q,u,z,a,z0,h,col=(204,24,30),back=(228,229,228)):
    w=h*1.42; b=q&(u>a)&(u<a+w)&(z>z0)&(z<z0+h); back and p.put(b,back); p.put(b&~((u>a+.10*h)&(u<a+w-.10*h)&(z>z0+.10*h)&(z<z0+.90*h)),col); MK.text(p,b,u,z,a+.24*h,z0+.22*h,h*.56,"DB",col,width=.94*h,bold=.05*h)
def triple(p,q,u,z,a,z0,h,col=ORA):
    """trilex: three leaning bars"""
    for k in range(3): c=z0+h*(.16+.34*k); p.put(q&(np.abs(z-c)<h*.10)&(u>a+(z-z0)*.25)&(u<a+h*1.05+(z-z0)*.25),col)
def shard(p,q,u,z,a,b,w,light=(132,186,206),mid=(70,142,172),dark=(18,86,118)):
    """one crystal from a to b: a facet in light, one in shade, a dark edge, a point at the end"""
    a,b=np.array(a,float),np.array(b,float); n=np.hypot(*(b-a)); d=(b-a)/n; t=(u-a[0])*d[0]+(z-a[1])*d[1]; s_=(u-a[0])*-d[1]+(z-a[1])*d[0]; h=w/2*np.clip((n-t)/(n*.3),0,1); m=q&(t>0)&(t<n)&(np.abs(s_)<h); p.put(m,mid); p.put(m&(s_>h*.15),light); p.put(m&(s_<-h*.55),dark); p.put(m&(np.abs(s_-h*.15)<.022)&(t>n*.35),(214,230,236))
def crystals(p,q,u,z,c,z0,k,seed,n=14,**col):
    rng=np.random.default_rng(seed)
    for _ in range(n): t=rng.uniform(.25,2.9); l=rng.uniform(.45,1.25)*k; x=c+rng.uniform(-.55,.55)*k; y=z0+rng.uniform(0,.25)*k; shard(p,q,u,z,(x,y),(x+np.cos(t)*l,y+np.sin(t)*l),rng.uniform(.20,.50)*k,**col)
def arriva(p,m):
    z=p.z; p.put(z<5,AB)
    for off,w,col in ((-.64,.60,(118,166,206)),(0,.62,(214,218,222))): c=np.interp(z,[.95,1.85,3.05],[5.40,5.87,6.20])+off; p.put(p.flank&(np.abs(m-c)<w/2)&(z>.62)&(z<3.35),col)
    for q,u,at,left in sides(p,m): arr(p,q,u,z,at(6.96,8.61),1.20,1.14,(226,231,234)); esko(p,q,u,z,at(9.8,9.8),1.36)
    return dict(roof=AN,hood=AN,band=AN,door=(150,156,160),skirt=(40,43,48),chin=(40,43,48),lip=(170,186,40),ac=(70,76,84),face="arriva",two=(7.6,6.0))
def crystal(p,m):                                                   # 642.336: crystals round the cab and the doors, the invitation, the glass towns
    z=p.z; p.put(z<5,AB); W_=(230,236,240)
    for q,u,at,left in sides(p,m):
        q=q&(z>.70)&(z<3.42); crystals(p,q&(z<1.9),u,z,at(2.3,2.3),.75,1.25,5,16); crystals(p,q&(z<1.84),u,z,at(3.9,3.9),.95,.95,8,13); crystals(p,q&(z>1.9),u,z,at(3.9,3.9),2.0,.9,3,7,dark=(28,34,40),mid=(64,84,94),light=(122,144,154)); crystals(p,q&(z<1.84),u,z,at(10.35,10.35),.85,.9,11,13); crystals(p,q&(z>1.9),u,z,at(10.45,10.45),1.95,.95,12,8,dark=(28,34,40),mid=(64,84,94),light=(122,144,154)); crystals(p,q,u,z,at(12.95,12.95),.80,.9,14,10); crystals(p,q&(z>2.2),u,z,at(12.9,12.9),2.5,.9,15,6)
        a=at(6.35,7.95); MK.text(p,q,u,z,a+.18,1.53,.15,"Welcome to",W_,width=1.05,slant=.2); MK.text(p,q,u,z,a,1.18,.26,"CRYSTAL",W_,width=1.6); MK.text(p,q,u,z,a+.14,.84,.26,"VALLEY",W_,width=1.3); MK.text(p,q,u,z,at(5.6,8.6),3.16,.15,"Vítejte v Křišťálovém údolí",(176,210,224),width=3.0,slant=.15)
        for t,x,y in (("Nový Bor",5.2,1.62),("Skalice",5.3,1.28),("Lindava",8.5,1.32),("Zákupy",8.7,.86),("Kunratice u Cvikova",8.35,1.60)): w=.075*len(t); MK.text(p,q,u,z,at(x,x+w),y,.09,t,W_,width=w)
    return dict(roof=AN,hood=AN,band=(34,38,42),door=(206,210,212),skirt=(40,43,48),chin=(40,43,48),lip=(170,186,40),ac=(70,76,84),dglass=1.20,face="arriva",keep=True,plus=(30,128,150))
def db(p,m):
    z=p.z; p.put(z<5,DBR); p.put(z<.87,DBW); W_=(222,224,226); ar=FAM=="arriva/642"
    for q,u,at,left in sides(p,m):
        if ar: arr(p,q,u,z,at(4.05,5.65),1.18,1.12,W_); left and esko(p,q,u,z,at(10.62,10.62),2.55)
        elif LIV=="dbcervena": a=at(6.1,7.7); MK.text(p,q,u,z,a,1.20,.28,"REGIO",W_,width=1.02,bold=.02); dbsign(p,q,u,z,a+1.12,1.18,.33,W_,None); c=at(3.35,3.35); b=q&(np.abs(u-c)<.15-.10*np.clip((1.30-z)/.22,0,1))&(z>1.08)&(z<1.56); p.put(b,(226,228,226)); p.put(b&(np.mod(z,.12)<.05),(40,120,70))
    return dict(band=(66,70,76),face="arriva" if ar else "db",dglass=.72)
def vvo(p,m):                                                       # 642 591: a white line over the windows, a white band that climbs a little towards the cab, white along the sill, VVO
    z=p.z; db(p,m); W_=(226,228,230); p.put(p.flank&(z>3.05)&(z<3.20)&(m>3.9),W_); c=1.40-.05*np.clip(m-4,0,8)/8; p.put((np.abs(z-c)<.14)&(m<10.8),W_); p.put((z>.70)&(z<.95),W_)
    for q,u,at,left in sides(p,m): a=at(4.5,6.9); h_=(z-.98)/.84; b=q&(h_>0)&(h_<1); w=b&((np.abs(np.abs(u-a-.36)-h_*.30)<.085)|(np.abs(np.abs(u-a-1.14)-h_*.30)<.085)|(np.abs(np.hypot((u-a-1.95)/.40,(h_-.5)/.5)-.80)<.20)); p.put(w,W_); p.put(w&(np.abs(z-c)<.14),(206,60,62))
    return dict(band=(58,62,68),face="db",dglass=.72)
def duk(p,m):                                                       # 642 401-406 of ČD: green, a white line along the roof, round the green hood and back along the sill, every window by itself, green foot
    z=p.z; p.put(z<5,DUKG); W_=(222,226,228); e=EDGE(z); p.put(p.flank&(z>3.14)&(z<3.44),W_); p.put((m<e)&(z<3.44)&(z>.70),W_); p.put((z>.70)&(z<.92),W_)
    for q,u,at,left in sides(p,m):
        a=at(4.7,5.7); MK.text(p,q,u,z,a,1.38,.26,"DÚK",W_,width=.75,bold=.02); MK.text(p,q,u,z,at(6.4,7.9),1.40,.17,"České dráhy",W_,width=1.0)
        if left: c=at(16.36,16.36); D=np.hypot(u-c,z-2.0); p.put(q&(np.abs(D-.42)<.09)&(z<2.0),W_); p.put(q&((np.hypot(u-c+.16,z-2.42)<.08)|(np.hypot(u-c-.16,z-2.42)<.08)),W_)
    return dict(roof=(150,156,160),hood=DUKG,door=(206,210,212),low=DUKG,skirt=DUKG,chin=(96,102,106),lip=(70,74,78),logo=(222,226,228),dglass=1.20,face="duk",noband=True,twoc=None)
def EDGE(z): return pchip([.70,.87,1.43,2.06,2.81,3.24,3.44],[.90,.98,1.27,1.82,2.51,3.21,4.0],np.clip(z,.70,3.44))    # where the line round the hood ends, off "642 343 D-DLB"
def trilex(p,m):
    z=p.z; p.put(z<5,WHITE); p.put((z>3.14)&(z<3.46),ORA); p.put((m<EDGE(z))&(z<3.46),ORA); p.put((z>.70)&(z<.87),ORA); g=(118,126,132)
    for q,u,at,left in sides(p,m):
        p.put(q&(m>1.4)&(m<9.95)&(np.abs(z-1.06)<.055),g); p.put(q&(m>6.55)&(m<9.95)&(np.abs(z-1.34)<.055),g); a=at(4.6,6.25); triple(p,q,u,z,a,1.20,.32); MK.text(p,q,u,z,a+.46,1.24,.26,"trilex",(52,56,64),width=1.05,slant=.15,bold=.025)
        p.put(q&(np.abs(m-10.36)<.10)&(z>1.95)&(z<2.95),(206,206,196)); p.word(q,u,at(12.8,14.9),at(12.8,14.9)+2.1,1.00,1.10,(120,130,120),size=.07,much=.5)
    return dict(roof=(128,134,140),hood=(50,54,60),band=(74,79,86),door=ORA,skirt=(84,88,94),chin=(84,88,94),logo=ORA,lip=(84,88,94),pale=True,dglass=1.20,face="trilex",ac=(112,118,124))
def trilexgreen(p,m):                                               # before the redesign of 2020-23: white sides, green foot, an orange line
    z=p.z; p.put(z<5,WHITE); p.put(z<.98,TRG); p.put((z>.98)&(z<1.14),ORA)
    for q,u,at,left in sides(p,m): a=at(7.0,9.0); triple(p,q,u,z,a,1.34,.38); MK.text(p,q,u,z,a+.55,1.38,.32,"trilex",TRG,width=1.35,slant=.15,bold=.03)
    return dict(roof=(158,162,166),hood=(46,49,54),band=(56,60,66),door=(206,210,212),skirt=(50,110,46),chin=TRG,logo=ORA,lip=TRG,low=None,light=.1,face="trilex")
LIVERIES={"arriva/642":dict(arrivamodra=arriva,crystalvalley=crystal,dbcervena=db),"ceske-drahy/642":dict(dukzelenobila=duk),"db-regio/642":dict(dbcervena=db,vvo=vvo),"die-landerbahn/642":dict(trilex=trilex,trilexzelena=trilexgreen)}[FAM]
O=dict(V); TAIL=[False]

def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; flank=p.flank; yy=p.y; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m))
    hx=pchip([1.9,2.4,2.9,3.3,3.55,3.7],[.9,1.35,2.15,3.1,4.0,4.6],np.clip(z,1.9,3.7))                                          # the hood over the screen, its edge runs back into the roof
    line=LIV in("trilex","dukzelenobila"); p.put(z>(3.46 if line else 3.38),O["roof"]); p.put((m<hx)&(z>2.95),O["hood"]); p.put(z<.70,O["skirt"]); pale=O.get("pale"); nob=O["noband"]
    b=flank&(z>H0-.13)&(z<H1+.10)&(m>(4.45 if pale else 3.9))&(m<np.where(p.sg>0,10.05 if not LIV.startswith("arrivam") else 10.9,10.48)); low=flank&(z>G0-.06)&(z<H1+.10)&(m>12.70)&(m<20.08)
    if nob: b=b&False; low=low&False
    st=p.c.copy(); p.put(b|low,O["band"],.35)
    if O.get("keep"): w=(b|low)&(np.abs(st-np.array(O["band"])/1.).sum(-1)*0+1>0); k_=w&((m<4.45)|(m>9.5)&(m<10.9)|(m>12.3)&(m<13.6)); p.c[k_]=st[k_]*.55+p.c[k_]*.45
    for s in (1,-1):
        q=p.side(s)
        g_=(44,54,64); tri=[(2.05,H0),(2.68,H0),(2.68,2.62)]
        if not nob: cb=poly(m,z,[(1.92,H0-.13),(3.55 if pale else 4.1,H0-.13),(3.55 if pale else 4.1,H1+.10),(3.50,H1+.10),(2.60,2.76)]); k0=p.c.copy(); p.put(q&cb,(40,44,50) if not pale else (60,64,70),.3); O.get("keep") and p.c.__setitem__(q&cb,p.c[q&cb]*.5+k0[q&cb]*.5)
        else: p.put(q&poly(m,z,[(1.95,H0-.06),(2.76,H0-.06),(2.76,2.80)]),BLACK,.3); p.put(q&rr(m,z,2.80,3.48,H0-.06,H1,.14),BLACK,.3)
        p.glass(q&poly(m,z,tri),False,g_); p.glass(q&rr(m,z,2.86,3.42,H0,H1-.06,.14),False,g_)
        fr_=dict(frame=.04) if not nob else dict(frame=.05,fcol=BLACK)
        for k,(a,b_) in enumerate(HI): p.win(q,m,a,b_,H0,H1,.10,**fr_); k!=1 and p.put(q&rr(m,z,a+.03,b_-.03,2.56,2.61,.01),(104,110,116),.4)
        a,b_=(9.42,9.98) if s==1 else (9.32,10.42); p.win(q,m,a,b_,H0,H1,.10,**fr_)
        for k,(a,b_) in enumerate(LO): (k!=2 or s<0) and p.win(q,m,a,b_,G0+.02,H1,.05,**(dict(frame=.03) if not nob else dict(frame=.05,fcol=BLACK)))
        a,b_=DOOR; d=q&(m>a)&(m<b_)&(z>.40)&(z<3.06); p.put(d,O["door"],.35)
        for k in (0,1): c=a+(b_-a)*(k+.5)/2; p.win(q,m,c-.21,c+.21,O["dglass"],2.90,.06,frame=.03)
        p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b_)<.022)|(np.abs(m-(a+b_)/2)<.02))&(z>.4)&(z<3.06),.4); p.seam(q&(np.abs(m-4.0)<.018),.55)
        if O.get("plus"): X=np.mod(m*1.0+.5*np.floor(z/.2),.42)-.21; Y=np.mod(z,.2)-.1; p.put(d&(z<1.12)&((np.abs(X)<.018)&(np.abs(Y)<.06)|(np.abs(Y)<.018)&(np.abs(X)<.06)),O["plus"])
        p.put(q&(z>.58)&(z<.67)&(noise(m,z,.11,11)>.70)&(m>6.8),(150,154,158)); v=q&(s<0)&(m>7.4)&(m<9.1)&(z>.34)&(z<.62); louvre(p,v,m,.10,(30,32,35),O["skirt"])
    if (FAM=="db-regio/642" or LIV=="dukzelenobila") and not TAIL[0]: w=flank&(z>H1+.11)&(z<H1+.25)&(m>4.5)&(m<(7.5 if LIV!="dukzelenobila" else 5.9)); p.thin(w,YEL)
    if O["twoc"]:                                                         # the 2 between the windows and behind the door
        for q,u,at,left in sides(p,m):
            for x in (O["two"][0 if left else 1],14.01): a=at(x-.1,x+.1)+.1; MK.digit(p,q,u,z,a,2,O["twoc"],2.60,2.90); [p.put(q&(np.abs(u-a)<.08)&(np.abs(z-h)<.04),O["twoc"]) for h in (2.48,2.36)]
    # the face: the screen, the display glass with the lamps under it, the coupler recess
    ro=np.interp(z,[1.05,1.9,2.5,3.1],[1.00,1.14,1.20,1.10]); f=(p.nx>.02)&(m<3.6)&(ay<ro); top=f&(z>1.96)&(m<hx-.10)&(z<3.10-.30*(ay/1.15)**2); p.put(top,BLACK,.2); g=top&(ay<ro-.10)&(z>2.04)&(z<3.02-.30*(ay/1.15)**2); p.put(g,(58,70,82),.06); p.put(g&(z>2.60)&(z<2.84)&(ay<.84),(170,174,170),.25); p.put(g&(z<2.22),(40,46,54),.3)
    bot=f&(z>1.10)&(z<=1.96); p.put(bot,BLACK,.2); p.put(bot&(z>1.17)&(z<1.89)&(ay<ro-.05),(28,33,39),.08); MK.text(p,bot,yy,z,-.55,1.58,.17,{"arriva/642":"Liberec","db-regio/642":"Dresden","ceske-drahy/642":"Rumburk"}.get(FAM,"Zittau"),O["led"],width=1.1); p.put(f&(np.abs(z-1.96)<.022),(70,74,80))
    p.put(top&(np.abs(yy-.05-(z-2.0)*.55)<.024)&(z<2.72),(14,14,16))
    for Y,c1,c2,rd in ((.80,(246,240,214),(226,52,44),.105),(.54,(196,200,202),(150,154,156),.075)): D=np.hypot(ay-Y,z-1.30); p.put(f&(D<rd+.03),(52,57,63),.3); p.put(f&(D<rd),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.78,z-1.30); p.k[f&(D<.22)]=(0,0,1); p.k[(p.nx>.02)&(ay>=ro)&(ay<1.25)&(np.abs(z-1.3)<.12)&(m<1.6)]=(0,0,.5); k=O["face"]; k=="arriva" and arr(p,f,yy,z,-.42,1.22,.58,(226,231,234)); k=="db" and dbsign(p,f,yy,z,-.20,1.19,.28); k=="trilex" and triple(p,f,yy,z,-.20,1.17,.28); k=="duk" and MK.text(p,f,yy,z,-.28,1.20,.20,"DÚK",(226,230,232),width=.56,bold=.015)
    n=f&(z>.98)&(z<=1.10)&(ay<.80); p.put(n,O["hood"] if O["low"] is None else O["low"]); MK.text(p,n,yy,z,-.30,1.00,.085,{"arriva/642":"642 347","db-regio/642":"642 159","ceske-drahy/642":"642 401"}.get(FAM,"642 316"),(222,226,228) if sum(O["hood"])<420 else (60,64,70),width=.60); r=(p.nx>.02)&(ay<np.interp(z,[.55,.98],[.66,.80]))&(z>.55)&(z<=.98)&(m<2); p.put(r,O["recess"],.7); p.put((m<3.4)&(z<.55)&(p.nx>.02),O["chin"]); p.put((m<3.4)&(z<.38)&(p.nx>.15),O["lip"])
    p.weather(3.14,light=O["light"],soot=[(L-11.6,.35,1.6,.5,.35)],ends=(-1,L-4.4))
def cut(x,y,z): m=L-x; lo=np.interp(m,[0,3.72,3.95,6.45,6.70,18.75,18.95,21],[.30,.30,.92,.92,.34,.34,.92,.92]); return z<lo

def half(tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.80,2.3,.24),lambda z:(.14,.03,8,0),paint,cut); rc=O["ac"]; X=lambda m:L-m; bx=lambda a,b,*r,**k:box(L-b,L-a,*r,**k)
        for k in range(2): box(.01+.07*k,.05+.07*k,-1.28+.04*k,1.28-.04*k,.80,3.46-.04*k,(38,40,43) if k%2 else (60,62,66),.9)
        bogie(L-4.85,1.9); axle(.95); box(0,.5,-1.0,1.0,.55,.85,(30,30,31)) if not tail else None; bx(1.9,20.6,-1.15,1.15,.60,.95,(22,22,23)); bx(6.9,18.2,-1.2,1.2,.24,.46,(40,42,44),.8,.03)
        box(L-.95,L-.06,-.17,.17,.66,.86,(74,74,76),.5); box(L-.34,L-.02,-.30,.30,.58,.94,(96,97,98) if LIV!="arrivamodra" else (30,31,34),.5,.05)
        for a,b in ((5.80,8.80),(14.30,17.20)):
            bx(a-.8,b+1.1,-.98,.98,3.50,3.70,tuple(int(c*.96) for c in rc),.5,.09); bx(a,b,-1.02,1.02,3.50,3.80,rc,.5,.10); [fan(X(a+.55+.62*k),0,3.81,.42) for k in range(int((b-a-.4)/.62))]; [bx(a+.15,b-.15,s*.86-.08,s*.86+.08,3.78,3.83,tuple(int(c*.72) for c in rc),.6) for s in (-1,1)]
        for a,b in ((11.2,12.3),(18.9,19.9)): bx(a,b,-.60,.60,3.62,3.74,rc,.5,.05)
        prim("cyl",(X(10.5),.45,3.90),(.20,.20,.42),(64,62,60),.6); prim("cyl",(X(3.6),0,3.80),(.05,.05,.30),(40,44,52),.5); bx(2.55,2.85,-.14,.14,3.50,3.60,(40,42,46),.3)
    return f
if __name__=="__main__":
    run([(half(False),L,False),(half(True),L,True)],check=dict(side=(L/2,2.0,22.5),photos=[("left",(L+6.0,4.6,1.6),(L-2.6,.3,1.9),36),("front",(L+6.5,-2.6,1.7),(L-2.0,-.1,1.9),42),("roof",(L+19,12,15),(L/2+1.5,0,2),62)]))

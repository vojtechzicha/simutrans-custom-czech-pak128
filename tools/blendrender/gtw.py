# Stadler GTW 2/6 (1st generation): ČD 848, Arriva vlaky 848. Cab car, short power module, cab car; 38.66 m over the couplers.
# A cab car has x=0 in the middle of its joint and the cab at +x, m = metres from the coupler, 17.30 m; the module is 4.06 m.
# Doors, windows and the nose line after the maker's side drawing and "Unterwesterwaldbahn bei Girod 2020a" as measured for the
# first drawing; colours and face after "Stadler ČD 848 Olomouc hlavní nádraží", "Stadler 848 ČD, Domašov nad Bystřicí",
# "848 422 Veseli nad Moravou", "StMuUhH848" (Wikimedia Commons); Jeseníky and Konicko after ČD's side views (dopravacek.eu, 1 June 2026).
# Checked and lettered on 2 January 2027 on "848 203 Horní Lideč", "StMuUhH848" and "848 422 Veselí nad Moravou" (doors and windows right within .1 m; doors rise to
# 2.97 m, no cut-outs over the bogies, flat roof, louvres at the right end of the module on either side); the Plzeň units after zdopravy.cz, September 2026 (848 416).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

L=17.30; LM=4.06
SEC=polysec([(1.38,.34),(1.48,.75),(1.50,1.25),(1.50,2.62),(1.43,3.05),(1.07,3.60),(.84,3.78),(0,3.85)])
NZ=[.34,.60,.90,1.27,1.69,2.20,2.80,3.38,3.62,3.78,3.85]; NB=[.80,.68,.60,.57,.66,.92,1.28,1.72,2.02,2.45,3.1]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.34),3.85)]))[0])
WIN=[(3.75,5.18),(5.30,6.75),(9.00,10.43),(10.56,11.99),(12.12,13.55),(13.68,15.11),(15.24,16.67)]; DOOR=(7.05,8.60); B0,B1=1.28,2.62
AB=(20,136,170); AG=(78,80,94); PINK=(204,72,98); JBL=(30,36,48); JRED=(196,40,62); W=(210,213,216); OKB=(22,64,144); OKY=(224,164,24)
V=dict(roof=NAVY,hood=NAVY,door=TBLUE,band=(22,24,28),pane=True,panel=SKY,low=WHITE,logo=(226,230,234),lip=YEL,plough=(70,74,78),cover=(150,24,26),vent=(60,64,72),light=0,pil=None,sep=None,two=None,bike=False,face=None,num=None,visor=None)
def sides(p,m):
    """each side: mask, metres from left to right as it is seen, at(a, b) = where a span given in m begins there, left = the cab stands at the left"""
    for s in (1,-1): yield p.side(s),(m if s>0 else -m),(lambda a,b,s=s:a if s>0 else -b),s>0
def arr(p,q,u,z,a,z0,k,col):
    """Arriva since 2018: the A of strokes, the name, the small line under it"""
    c,d=u-a-.18*k,z-z0; p.put(q&(d>-.02*k)&(d<.34*k)&(np.abs(np.abs(c)-(.34*k-d)*.50)<.030*k),col); p.put(q&(np.abs(d-.10*k-np.abs(c)*.35)<.028*k)&(np.abs(c)<.20*k),col)
    MK.text(p,q,u,z,a+.45*k,z0+.06*k,.26*k,"arriva",col,width=1.0*k,bold=.018*k); p.word(q,u,a+.75*k,a+1.45*k,z0-.10*k,z0-.02*k,col,size=.045*k,much=.45)
def flower(p,q,u,z,c,zc,r,cols):
    """the five petals of the Olomouc region on a stalk"""
    for k,col in enumerate(cols):
        t=np.pi/2+.25+k*2*np.pi/5; X,Y=u-c,z-zc; a=X*np.cos(t)+Y*np.sin(t); b=-X*np.sin(t)+Y*np.cos(t); p.put(q&(np.hypot((a-r*.55)/(r*.5),b/(r*.19))<1),col)
    p.put(q&(np.abs(u-c-.02)<r*.09)&(z<zc)&(z>zc-r*1.2),cols[0])
def arcs(p,q,u,z,c,z0,w,h,col=(228,232,236)):
    for k,(dx,y) in enumerate(((0,.95),(.05,.68),(-.05,.42))): t=(u-c-dx*w)/(w*.5); p.put(q&(np.abs(t)<1)&(np.abs(z-z0-h*(y-.38*t*t))<h*.075),col)
DB_=(24,44,104); W_=(228,232,236)
def najbrt2(p,m,mod,tail):
    z=p.z; p.put(z<5,SKY); p.put(z>3.0,WHITE); p.put(z<B0,NAVY); p.put(z<1.00,WHITE)
    if not mod:
        for q,u,at,left in sides(p,m):
            a=at(2.35,3.25); flower(p,q,u,z,a+.16,.78,.17,(DB_,)*5); MK.text(p,q,u,z,a+.20,.50,.12,"OLKRAJ.CZ",DB_,width=.62); MK.text(p,q,u,z,at(4.2,6.3),.66,.25,"Jedeme v tom spolu...",DB_,width=2.05,slant=.12); MK.digit(p,q,u,z,at(3.25,3.35),2,DB_,.84,1.00)
            if left and not tail or not left and tail: a=at(9.8,10.8); flower(p,q,u,z,a+.18,.84,.19,((40,150,80),(230,60,50),(236,170,40),(60,150,200),(40,150,80))); MK.text(p,q,u,z,a+.24,.56,.11,"Olomoucký kraj",DB_,width=.80)
            else: a=at(13.9,15.9); cdlogo(p,q,u,z,a,.62,.33,DB_); MK.text(p,q,u,z,a+.70,.67,.23,"České dráhy",DB_,width=1.25)
    return dict(roof=NAVY,hood=NAVY,shoulder=3.26,num="15",two=(W_,9.15),bike=(W_,9.78),face="cd")
def arriva(p,m,mod,tail):
    z=p.z; p.put(z<5,AB)
    if not mod:
        for off,w,col in ((-.53,.50,(58,160,196)),(0,.56,W)): c=np.interp(z,[.34,1.28,2.6,3.5],[4.30,4.80,5.30,5.55])+off; p.put(p.flank&(np.abs(m-c)<w/2)&(z<3.8),col)
        for q,u,at,left in sides(p,m): arr(p,q,u,z,at(12.0,13.72),.74,1.18,(226,232,236))
    else: g=(112,122,130); q=p.flank&(z>2.28)&(z<3.2); e=noise(p.x,z,.35,9); p.put(q&(np.hypot((p.x-LM/2)/.85,(z-2.75)/.45)<.72+.5*(e-.5)),g); [MK.text(p,q_,u,z,at(1.3,2.7),.74,.20,"Zlínský kraj",W_,width=1.25,bold=.012) for q_,u,at,left in sides(p,m)]
    return dict(roof=AB,hood=AB,door=(84,86,100),dframe=(188,194,198),band=None,sep=AG,panel=AG,low=AB,cab=AG,shoulder=9,vent=(18,104,132),two=(W_,9.0,6.88),face="arriva")
def jmk(p,m,mod,tail):                                              # 848 422: pink roof and hood, black below the white band, coral doors with a pram and a bicycle, red lines beside them
    z=p.z; p.put(z<5,JBL); p.put((z>B1)&(z<3.14),W); p.put((z<B0)&(z>1.04),W); p.put(z>=3.14,PINK); R_=(206,46,60); K_=(44,48,60)
    if not mod:
        for q,u,at,left in sides(p,m):
            a=at(12.6,14.1); MK.text(p,q,u,z,a+.28,2.74,.24,"Liščí vrch",R_,width=1.15); [p.put(q&(np.hypot(u-a-.10-X,z-2.78-Y)<.055),R_) for X,Y in ((-.07,.16),(.07,.16),(0,.08),(0,0))]; MK.text(p,q,u,z,at(12.2,14.2),1.08,.14,"...po vinařských tratích",K_,width=1.9); MK.text(p,q,u,z,at(4.8,6.2),.82,.12,"jihomoravský kraj",W_,width=1.25)
            for x in (6.72,9.25): [p.put(q&(np.abs(u-at(x,x)-k*.09)<.022)&(z>1.04)&(z<1.78),R_) for k in (-1,0,1)]; MK.text(p,q,u,z,at(x-.13,x+.13),2.72,.26,"m",R_,width=.26,bold=.02)
            arr(p,q,u,z,at(15.4,16.2),.64,.55,W_)
    else: [(MK.text(p,q,u,z,at(.75,1.25),1.98,.20,"jiho",W_,width=.45),MK.text(p,q,u,z,at(.75,1.25)+.50,1.98,.20,"m",R_,width=.17,bold=.02),MK.text(p,q,u,z,at(.75,1.25)+.70,1.98,.20,"oravský kraj",W_,width=1.35)) if left else (MK.text(p,q,u,z,-3.3,1.98,.20,"jiho",W_,width=.45),MK.text(p,q,u,z,-2.8,1.98,.20,"m",R_,width=.17,bold=.02),MK.text(p,q,u,z,-2.6,1.98,.20,"oravský kraj",W_,width=1.35)) for q,u,at,left in sides(p,m)]
    return dict(roof=PINK,hood=PINK,door=JRED,panel=PINK,low=JBL,logo=W,shoulder=3.14,vent=(150,156,164),face="jmk",pict=(236,214,214))
def idpk(p,m,mod,tail):                                             # 848 416: blue, white roof and pillars, a blue visor over the screen, every window by itself, the hills over the windows in front of and behind the door
    z=p.z; p.put(z<5,PL_BLUE); p.put(z>3.10,PL_WHITE); p.put(z<.74,SKIRT); C3=((232,178,50),(52,164,92),PL_WHITE)
    def sweep(q,a,b,lo,hi):
        """three strokes that climb from a at lo to b at hi, flattening out"""
        for k,col in enumerate(C3): t=np.clip((m-b+k*.0)/(a-b),0,1); y=lo+(hi-lo)*(1-t**2.0)-k*.17; p.put(q&(m>b-.05-k*.10)&(m<a-k*.42)&(np.abs(z-y)<.045+.02*(1-t))&(z>lo-.5),col)
    if not mod:
        sweep(p.flank&(z>2.66)&(z<3.10),6.9,4.1,2.62,3.05); sweep(p.flank&(z>2.66)&(z<3.10),13.2,10.9,2.62,3.05); sweep(p.flank&(z>.76)&(z<1.26),16.9,12.6,.66,1.22)
        for q,u,at,left in sides(p,m): a=at(3.75,5.15); MK.text(p,q,u,z,a,.82,.15,"PLZEŇSKÝ KRAJ",W_,width=1.3); arcs(p,q,u,z,a+.65,.99,.95,.26); a=at(5.6,6.7); p.put(q&(np.abs(u-a-.08-.10*(z-1.0))<.05)&(z>.86)&(z<1.20),W_); MK.text(p,q,u,z,a+.28,1.05,.11,"INTEGROVANÁ",W_,width=.72); MK.text(p,q,u,z,a+.28,.90,.11,"DOPRAVA",W_,width=.48)
    else:
        for q,u,at,left in sides(p,m): arcs(p,q,u,z,at(1.9,1.9),1.95,.85,.32); MK.text(p,q,u,z,at(1.9,1.9)-.45,1.78,.11,"PLZEŇSKÝ KRAJ",W_,width=.9)
    return dict(roof=PL_WHITE,hood=PL_WHITE,door=PL_DOOR,band=None,sep="each",cab=PL_BLUE,panel=PL_BLUE,low=SKIRT,shoulder=3.10,light=.2,vent=(40,88,170),pil=PL_WHITE,face="plzen",visor=PL_BLUE)

def bands(p,q,z,stops):
    """a picture's sky: (height, colour) from above"""
    for (a,c0),(b,c1) in zip(stops,stops[1:]):
        for k in range(8): t=k/8; h=a+(b-a)*t; p.put(q&(z<=h),tuple(int(x*(1-t)+y*t) for x,y in zip(c0,c1)))
def wood(p,q,m,z,base,amp,seed,cols,wd=.5):
    """the edge of a wood: crowns of two greens over a base line"""
    h=base+amp*(.35+.65*noise(m,0*z,wd,seed)+.25*noise(m,0*z,wd*.3,seed+1)); p.put(q&(z<h),cols[0]); p.put(q&(z<h)&(noise(m,z*1.4,.16,seed+2)>.56),cols[1])
def scene(p,q,m,z,kind):
    """the eight pictures under the windows, from the door (8.75) to the joint (17.1), off ČD's side views"""
    lo=.34
    if kind=="meadow": bands(p,q,z,[(1.6,(214,224,232)),(1.25,(176,198,206))]); wood(p,q,m,z,1.16,.16,3,((70,112,108),(56,96,92)),1.4); wood(p,q,m,z,1.00,.16,5,((36,78,40),(58,104,48))); p.put(q&(z<1.0),(92,150,46)); p.put(q&(z<.62+.1*noise(m,z,.9,8)),(124,176,62)); p.put(q&(np.abs(m-12.4+.9*(1-z))<.05+.42*np.clip(1.0-z,0,1)),(206,198,166)); [(p.put(q&(np.hypot(m-x,z-.86)<.07),c),p.put(q&(np.hypot(m-x,(z-.68)*1.3)<.11),(52,44,44))) for x,c in ((11.9,(200,60,50)),(12.35,(230,230,226)),(12.8,(40,60,110)))]
    if kind=="spa": bands(p,q,z,[(1.6,(206,206,190)),(1.25,(170,182,170))]); wood(p,q,m,z,1.12,.24,13,((58,84,52),(44,66,44)),1.8); wood(p,q,m,z,.82,.22,15,((54,98,38),(88,132,52))); [p.put(q&(np.abs(m-x)<w)&(z>.82)&(z<h),c) for x,w,h,c in ((12.2,.42,1.16,(226,224,214)),(12.9,.30,1.08,(214,208,194)),(11.6,.24,1.06,(232,228,218)))]; p.put(q&(z<.62),(70,118,40)); p.put(q&(np.hypot(m-13.6,(z-.6)*2)<.3),(170,196,204))
    if kind=="lake": bands(p,q,z,[(1.6,(196,200,196)),(1.15,(124,132,124)),(.8,(74,88,66))]); wood(p,q,m,z,.96,.18,23,((58,72,52),(78,92,66)),1.9); e=np.hypot((m-12.6)/1.9,(z-.78)/.26); p.put(q&(e<1),(122,112,90)); p.put(q&(e<.84),(70,104,128)); p.put(q&(e<.84)&(z>.84),(112,146,168)); p.put(q&(z<.5),(60,74,48))
    if kind=="ski": bands(p,q,z,[(1.6,(96,148,206)),(1.2,(176,206,230))]); wood(p,q,m,z,1.02,.24,33,((54,76,100),(206,220,234)),.35); p.put(q&(z<1.02-.05*(m-12)),(232,238,244)); p.put(q&(z<.74+.12*noise(m,z,1.1,35)),(196,212,230)); [(p.put(q&(np.hypot(m-x,(z-.80)*.8)<.10),c),p.put(q&(np.abs(z-.66-(m-x)*.3)<.02)&(np.abs(m-x)<.24),(40,40,60))) for x,c in ((11.7,(206,50,44)),(12.25,(236,190,50)))]
    if kind=="castle": bands(p,q,z,[(1.6,(126,172,214)),(1.1,(204,220,232))]); p.put(q&(np.abs(m-11.3)<.34)&(z<1.40),(214,206,194)); p.put(q&(z<1.40+.22*(1-np.abs(m-11.3)/.42))&(np.abs(m-11.3)<.42)&(z>1.38),(150,90,70)); wood(p,q&((m<10.7)|(m>11.8)),m,z,.90,.42,43,((52,92,38),(86,126,58))); wood(p,q,m,z,.78,.16,45,((62,100,46),(44,80,36))); p.put(q&(z<.80),(162,164,138)); p.put(q&(z<.52),(136,142,110))
    if kind=="sunset": bands(p,q,z,[(1.6,(238,190,104)),(1.15,(232,148,58)),(.85,(150,88,34)),(.4,(84,52,24))]); h=.98+.05*np.sin(m*1.1)+.04*noise(m,0*z,.35,53); p.put(q&(z<h),(128,76,30)); p.put(q&(np.abs(m-12.3)<.05)&(z<1.30)&(z>.9),(112,66,28)); p.put(q&(np.abs(m-12.6)<.16)&(z<1.14)&(z>.9),(112,66,28)); p.put(q&(z<.80+.05*np.sin(m*1.7)),(168,104,42)); p.put(q&(z<.62+.05*np.sin(m*1.3+1)),(106,62,26))
    if kind=="tower": bands(p,q,z,[(1.6,(232,232,220)),(1.1,(250,240,206)),(.9,(214,184,124))]); p.put(q&(z<.80+.06*noise(m,0*z,1.2,63)),(70,56,38)); p.put(q&(z<.60),(150,132,84)); p.put(q&(np.abs(m-12.9)<.22)&(z<1.20)&(z>.7),(84,70,48)); p.put(q&(np.hypot(m-12.9,(z-1.20)*1.2)<.20),(84,70,48)); p.put(q&(np.hypot(m-11.5,z-1.08)<.08),(50,42,34)); p.put(q&(np.abs(m-11.5)<.07)&(z<1.04)&(z>.84),(50,42,34)); [p.put(q&(np.abs(np.hypot(m-x,z-.82)-.12)<.028),(50,42,34)) for x in (11.28,11.72)]
    if kind=="smithy": bands(p,q,z,[(1.6,(56,40,26)),(.9,(26,20,16))]); [p.put(q&(np.hypot((m-x)/w,(z-y)/h)<1),c) for x,y,w,h,c in ((12.2,.95,.9,.34,(84,54,28)),(11.6,.9,.22,.18,(190,128,54)),(12.5,1.12,.16,.13,(214,160,84)),(13.4,.8,.5,.20,(98,62,30)),(13.5,.84,.14,.10,(226,176,96)),(10.4,.7,.5,.2,(66,46,28)))]
def region(kind):
    """Jeseníky and Konicko: one end blue with yellow doors, the other yellow with blue doors, a picture under the windows between the doors, a white ribbon through all three cars"""
    def f(p,m,mod,tail):
        x,z=p.x,p.z; J=kind=="J"; A,B=(OKY,OKB) if tail else (OKB,OKY); I=(20,64,140)
        if mod:
            if J:
                for a,c in ((9,(232,178,62)),(3.1,(222,196,108)),(2.6,(190,206,160)),(2.1,(136,176,150)),(1.7,(96,150,128)),(1.25,(66,122,108)),(.8,(46,96,90))): p.put(z<a+.10*(noise(x,0*z,.9,int(a*10))-.5)*(a<9),c)
            else: p.put(z<9,(20,18,20))
            for q,u,at,left in sides(p,m):
                c=at(LM/2,LM/2)-.35; MK.text(p,q,u,z,c-1.25,2.44,.52,"JESENÍKY" if J else "KONICKO",(236,238,232),width=2.5,bold=.06)
                if J: MK.text(p,q,u,z,c-.6,2.20,.12,"hory na dotek",(226,232,222),width=1.2)
                else:
                    a=q&((np.abs(u-c)<.66)&(z<1.7)&(z>.9)|(np.hypot(u-c,z-1.7)<.66)&(z>=1.7)); p.put(a,(206,216,222)); p.put(a&(z<1.50),(196,120,70)); p.put(a&(z<1.28),(222,196,160)); p.put(a&(np.abs(u-c)<.13)&(z<2.16),(190,96,54)); p.put(a&(np.abs(u-c)<.05)&(z<2.30),(120,70,50)); p.put(a&(z<1.02),(150,140,130))
                r_=q&(np.abs(z-.72-.10*(u-c)*(1 if left else -1)*0)<.19); p.put(r_,(216,220,220)); MK.text(p,q,u,z,c-1.1,.64,.17,"www.olkraj.cz",I,width=1.25,slant=.12); p.put(q&(np.abs(u-c-.45)<.12)&(np.abs(z-.72)<.13),(236,176,30)); MK.text(p,q,u,z,c+.66,.66,.15,"IDSOK",I,width=.5)
            return dict(roof=(226,172,52) if J else (24,22,24),hood=A,door=B,shoulder=3.4,vent=(150,180,150) if J else (44,44,48),band=None)
        p.put(z<5,A); t=np.clip((m-8.9)/7.6,0,1)[...,None]; c0=p.c.copy(); G=((118,130,122),(196,166,104)) if J else ((96,108,110),(172,150,104)); p.put(z<5,G[1 if tail else 0]); g_=p.c.copy(); e=np.clip((m-16.1)/1.0,0,1)[...,None]; p.put(z<5,(214,196,130) if J else (26,24,26)); p.c[:]=(c0*(1-t)+g_*t)*(1-e)+p.c*e; p.skin=p.c.copy()
        P={("J",False):("meadow","ski"),("J",True):("lake","spa"),("K",False):("castle","smithy"),("K",True):("tower","sunset")}[kind,tail]
        for q,u,at,left in sides(p,m):
            scene(p,q&(m>8.72)&(z<1.50),m,z,P[0 if left else 1])
            if left: c=np.interp(m,[5.6,7.0,8.7,11.5,14,16,17.3],[1.12,1.04,.94,.62,.52,.58,.70]); w=np.interp(m,[5.6,7.0,8.7,11.5,14,17.3],[0,.03,.06,.08,.13,.18])
            else: c=np.interp(m,[5.6,7.0,8.7,11.0,13.5,15.5,17.3],[.80,.86,.98,1.16,1.14,.98,.78]); w=np.interp(m,[5.6,7.0,8.7,11.0,13.5,17.3],[0,.03,.06,.09,.16,.18])
            r_=q&(np.abs(z-c)<w)&(z<1.50); p.put(r_,(216,220,220)); not left and MK.text(p,q,u,z,at(13.5,15.9),1.00,.20,"Jedeme v tom spolu...",I,width=2.1,slant=.12)
            if left: a=at(3.75,5.85); cdlogo(p,q,u,z,a,.66,.38,W_); MK.text(p,q,u,z,a+.78,.72,.26,"České dráhy",W_,width=1.35,bold=.012)
            else: a=at(3.7,4.9); flower(p,q,u,z,a+.18,.84,.20,((60,170,90),(230,60,50),(236,170,40) if not tail else (250,250,240),(70,170,220),(60,170,90))); MK.text(p,q,u,z,a+.28,.60,.13,"Olomoucký kraj",W_,width=.95)
        return dict(roof=A,hood=A,door=B,panel=A,low=A,shoulder=9,band=None,sep=(26,30,38),cab=(26,30,38),num="26" if J else "16",two=(W_,9.1),bike=(W_,9.9) if 1 else None,face="cd",vent=(60,70,80))
    return f
LIVERIES=dict(najbrt2=najbrt2,arrivamodra=arriva,jihomoravskykraj=jmk,plzenskykraj=idpk,jeseniky=region("J"),konicko=region("K"))
O=dict(V); TAIL=[False]

def glassband(p,m,a,b):
    """the black band of the windows"""
    if O["band"]: p.put(p.flank&(p.z>B0)&(p.z<B1)&(m>a)&(m<b),O["band"],.3)
def paint(p):
    x,z,ay=p.x,p.z,p.ay; m=L-x; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,m,False,TAIL[0])); flank=p.flank; f=(p.nx>.28)&(m<3.3); yy=p.y; cab=m<3.3
    if O["shoulder"]<5: p.put(z>O["shoulder"],O["roof"])
    else: p.put(z>3.5,O["roof"])
    if hasattr(p,"skin"): p.c[z>3.5]=p.skin[z>3.5]
    if LIV=="najbrt2": p.put(cab&(z>B0)&(z<3.02),SKY); p.put((m<3.0)&(z>3.26),NAVY)
    if LIV=="jihomoravskykraj": e=pchip([1.0,1.28,2.0,2.62,3.1],[.9,1.35,1.75,2.25,3.1],np.clip(z,1.0,3.1)); p.put((m<e)&(z>1.06),PINK)
    if LIV=="plzenskykraj": e=pchip([1.28,2.0,2.62,3.1],[1.1,1.6,2.15,3.0],np.clip(z,1.28,3.1)); p.put((m<e)&(z>1.0)&(p.nx<.86)&~((p.nx>.28)&(z<1.79)&(ay<1.2)),PL_WHITE); p.put((z<1.28)&(z>.74)&(m<3.4)&(m>1.5),PL_BLUE)
    glassband(p,m,3.45,17.1)
    for s in (1,-1):
        q=p.side(s); sep=O["sep"]; BK=(22,24,28)
        if sep=="each": [p.put(q&rr(m,z,a-.05,b+.02,B0-.02,B1+.02,.08),BK,.3) for a,b in WIN]
        elif sep: [p.put(q&(z>B0-.02)&(z<B1+.02)&(m>a)&(m<b),c_,.3) for a,b,c_ in ((6.3,7.10,sep),(8.55,9.1,sep),(3.55 if not LIV=="arrivamodra" else 3.40,6.66,BK),(9.06,16.86,BK)) if sep!=(26,30,38) or c_==BK]; LIV=="arrivamodra" and p.put(q&(z>B0-.02)&(z<B1+.04)&(m>1.28)&(m<3.60)&(m>1.28+.72*np.clip(z-1.25,0,2)),O["cab"])
        for a,b in WIN: p.win(q,m,a+.03,b-.03,B0+.06,B1-.06,.03,frame=0)
        c=poly(m,z,[(1.20,B0),(3.42,B0),(3.42,B1),(2.45,B1),(1.72,2.02)]); p.put(q&c,(20,22,26),.2); i=poly(m,z,[(1.50,B0+.16),(3.32,B0+.16),(3.32,B1-.09),(2.50,B1-.09),(1.86,2.02)]); p.glass(q&i,False,(52,62,72)); p.put(q&(np.abs(m-2.62)<.03)&i,(18,20,23))
        a,b=DOOR; d=q&(m>a)&(m<b)&(z>.38)&(z<2.97); p.put(d,O["door"],.35); O.get("dframe") and p.put(d&~((m>a+.05)&(m<b-.05)&(z<2.92)),O["dframe"])
        for k in (0,1): c_=a+(b-a)*(k+.5)/2; p.win(q,m,c_-.24,c_+.24,1.18,2.72,.05,frame=.03); O.get("pict") and (p.put(q&(np.abs(np.hypot(m-c_,z-.76)-.10)<.02),O["pict"]),p.put(q&(np.hypot(m-c_,z-.98)<.06),O["pict"]))
        p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b)<.022)|(np.abs(m-(a+b)/2)<.02))&(z>.38)&(z<2.97),.4); p.put(q&(np.abs(m-(a+b)/2-.06)<.045)&(z>1.5)&(z<1.63),(90,190,90))
        p.seam(q&(np.abs(m-3.47)<.016),.55); p.put(q&(z>.40)&(z<.48)&(noise(m,z,.11,11)>.72),(128,134,140)); p.seam(q&rr(m,z,8.55,10.3,3.40,3.62,.02)&~rr(m,z,8.60,10.25,3.43,3.59,.02),.5); louvre(p,q&rr(m,z,8.60,10.25,3.43,3.59,.02),m,.09,tuple(int(c*.55) for c in O["roof"]),O["roof"])
    for q,u,at,left in sides(p,m):
        if O["two"]:
            for c in O["two"][1:]: a=at(c,c); MK.digit(p,q,u,z,a,2,O["two"][0],2.10,2.36); p.put(q&(np.abs(u-a)<.13)&(np.abs(z-2.23)<.18)&~((np.abs(u-a)<.11)&(np.abs(z-2.23)<.16)),O["two"][0]); [p.put(q&(np.abs(u-a)<.08)&(np.abs(z-h)<.04),O["two"][0]) for h in (1.95,1.83)]
        if O["bike"]: a=at(O["bike"][1],O["bike"][1]); [p.put(q&(np.abs(np.hypot(u-a-e*.19,z-1.72)-.135)<.024),O["bike"][0]) for e in (-1,1)]; p.put(q&(np.abs(z-1.98)<.022)&(np.abs(u-a)<.16),O["bike"][0]); p.put(q&(np.abs((u-a)-(z-1.72)*.45)<.022)&(z>1.72)&(z<2.08),O["bike"][0]); p.put(q&(np.abs((u-a)+(z-1.98)*.5)<.022)&(z>1.72)&(z<1.98),O["bike"][0])
        if O["num"]: MK.text(p,(p.sg==(1 if left else -1))&(z>3.28)&(z<3.74)&(m<3.2),u,z,at(2.15,2.75),3.32,.34,O["num"],W_,width=.50,bold=.03)
    # the face: a screen that runs into the roof, lamps in the panel under it
    hw=np.interp(z,[1.80,2.6,3.5],[1.08,1.06,.98]); ws=(m<3.3)&(p.nx>.05)&(z>1.80)&(z<3.52)&(ay<hw); p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>1.88)&(z<3.02); p.put(g,(58,70,82),.06); p.put(g&(z>2.48)&(z<2.98)&(ay<.9),(160,164,160),.25); p.put(g&(z<2.34)&(z>2.06)&(ay<.72),(100,122,146),.3); p.put(g&(z<=2.06),(58,62,68),.4)
    p.put(ws&(ay<.66)&(z>3.10)&(z<3.34),(28,24,24),.2); p.put(ws&(ay<.52)&(z>3.14)&(z<3.30)&(ay>9),(232,98,40)); MK.text(p,ws,yy,z,-.50,3.15,.14,{"ceske-drahy/848":"Senice","arriva/848":"Vsetín" if LIV=="arrivamodra" else ("Břeclav" if LIV!="plzenskykraj" else "Domažlice")}[FAM],(232,98,40),width=1.0); O["visor"] and p.put((m<2.9)&(z>3.50)&(ay<1.0),O["visor"]); p.put(ws&(np.abs(yy-.05-(z-1.85)*.42)<.024)&(z<2.75),(16,16,18))
    b=f&(z>1.24)&(z<1.79)&(ay<1.30); p.put(b,O["panel"],.35); p.put(f&(z<1.24)&(z>.42),O["low"])
    if LIV=="najbrt2": p.put(f&(z<1.24)&(z>1.00),NAVY)
    if LIV=="jihomoravskykraj": p.put(f&(z<1.24)&(z>1.04),W)
    r=f&(ay<.56)&(z>.62)&(z<1.22); p.put(r,(18,19,21),.7)
    for Y,c1,c2 in ((.62,(246,240,214),(206,206,202)),(.92,(204,206,204),(226,52,44))): D=np.hypot(ay-Y,z-1.50); p.put(f&(D<.115),(28,30,34),.3); p.put(f&(D<.085),c2 if TAIL[0] else c1,.1)
    D=np.hypot(ay-.80,z-1.50); p.k[f&(D<.21)]=(0,0,1); p.k[(p.nx>.06)&(p.nx<=.28)&(np.abs(z-1.5)<.13)&(m<2)]=(0,0,.5); k=O["face"]; k=="cd" and cdlogo(p,f,yy,z,-.26,1.34,.30,W_); k=="arriva" and arr(p,f,yy,z,-.36,1.38,.50,W_); k=="plzen" and (MK.text(p,f,yy,z,-.36,1.33,.11,"PLZEŇSKÝ KRAJ",W_,width=.72),arcs(p,f,yy,z,0,1.44,.55,.17)); k=="jmk" and (MK.text(p,f,yy,z,-.30,1.36,.19,"j",(60,80,150),width=.14,bold=.02),MK.text(p,f,yy,z,-.09,1.36,.19,"m",(250,240,240),width=.18,bold=.03),MK.text(p,f,yy,z,.16,1.36,.19,"k",(60,80,150),width=.14,bold=.02))
    p.weather(3.16,light=O["light"],soot=[(2.5,0,2.0,.7,.30)],ends=(-1,L-3.0))
def module(p):
    x,z=p.x,p.z; p.put(z>0,WHITE); O.update(LIVERIES[LIV](p,LM-x,True,False)); p.put(z>min(O["shoulder"],3.5),O["roof"]); q=p.flank
    if O["band"] and LIV not in("jeseniky","konicko","jihomoravskykraj"): p.put(q&(z>B0)&(z<B1),O["band"],.35)
    q2=p.side(1)&(x>.17)&(x<1.10)|p.side(-1)&(x>LM-1.10)&(x<LM-.17); louvre(p,q2&(z>1.10)&(z<2.95),z,.11,tuple(int(c*.45) for c in O["vent"]),O["vent"]); louvre(p,(z>3.34)&(z<3.64)&(x>.45)&(x<3.6)&(np.abs(x-2.02)>.06),x,.10,(70,74,80),(150,154,160)); p.seam(q&((np.abs(x-1.15)<.018)|(np.abs(x-2.03)<.018)|(np.abs(x-2.91)<.018)),.5)
    p.weather(3.16,light=O["light"],soot=[(2.0,0,1.3,.8,.55)])
def cut(x,y,z): m=L-x; return z<np.interp(m,[0,20],[.34,.34])
def bellows(x0,x1,n=3):
    for k in range(n): a=x0+(x1-x0)*k/n; box(a,a+(x1-x0)/n*.6,-1.36+.04*(k%2),1.36-.04*(k%2),.62,3.52-.04*(k%2),(36,38,41) if k%2 else (62,64,68),.9)

def cabcar(tail=False):
    def f():
        TAIL[0]=tail; O.clear(); O.update(V); hull(SEC,lambda z:(L-nose(z),.62,2.5,.18),lambda z:(.15,.03,8,0),paint,cut); roof=O["roof"]; rc=tuple(int(min(255,c*1.1)) for c in roof)
        bellows(0,.15,2); box(.10,.16,-1.4,1.4,.6,3.5,(38,40,44),.8); bogie(L-4.30,2.1); plough(L-.62,1,O["plough"],O["lip"],wt=1.15,wb=1.05,top=.44,bottom=.20,lean=0,depth=1.0,slope=0,edge=.28)
        box(L-.95,L-.10,-.20,.20,.84,1.06,(70,70,72),.5); box(L-.42,L-.02,-.34,.34,.72,1.16,O["cover"],.5,.07); box(1.0,L-1.6,-1.2,1.2,.50,.9,(22,22,23)); box(1.2,10.6,-1.25,1.25,.30,.52,(34,35,36),.8,.03)
        for a,b in ((8.6,10.2),): box(L-b,L-a,-.50,.50,3.82,3.88,rc,.5,.02)
        prim("cyl",(L-3.6,.4,3.98),(.05,.05,.34),(50,60,90),.5); box(L-4.9,L-4.3,-.3,.3,3.82,3.92,rc,.5,.02)
    return f
def power():
    O.clear(); O.update(V); hull(SEC,lambda z:(LM-.15,.03,8,0),lambda z:(.15,.03,8,0),module,lambda x,y,z:z<.60); bellows(0,.15,2); bellows(LM-.15,LM,2); O_=O["roof"]; rc=tuple(int(min(255,c*1.1)) for c in O_)
    bogie(LM/2,2.0); box(.3,LM-.3,-1.1,1.1,.55,.95,(24,24,24)); box(.45,1.9,-.85,.85,3.76,3.98,rc,.5,.06); [fan(x,0,3.99,.5) for x in (.85,1.5)]; prim("cyl",(2.45,.4,3.98),(.26,.26,.34),(92,86,78),.5); prim("cyl",(2.45,-.4,3.98),(.26,.26,.34),(92,86,78),.5); box(2.8,3.6,-.7,.7,3.78,3.94,rc,.5,.05)
if __name__=="__main__":
    run([(cabcar(False),L,False),(power,LM,False),(cabcar(True),L,True)],check=dict(side=(L/2,2.0,19),photos=[("front",(L+6.3,-4.4,1.7),(L-2.4,-.3,2.0),38),("left",(L+6.3,4.4,1.7),(L-2.4,.3,2.0),38),("roof",(L+18,12,15),(L/2+1.5,0,2),62)]))

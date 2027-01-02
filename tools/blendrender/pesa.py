# Pesa: Elf.eu (RegioJet 654 + 954, 655 + 055 + 955), InterRegio200 (RegioJet 666, 667), Elf 2 (Koleje Śląskie 21WEa, 22WEd).
# A cab car has x=0 at its joint and its cab at +x, m = metres from the coupler; a middle car m = metres from its front joint.
# Windows, doors, bogies, roof boxes and nose lines after vagonWEB's side drawings 654-duk-a, 655-pid-a, 22WEd-a, 21WEa-a and, for the
# InterRegio200, Pesa's broadside at speed (zdopravy.cz, June 2026), as measured for the first drawings. Faces, paint and roofs after
# "EMU 654-001 RegioJet", "Pesa Elf.eu 654 005 Decin 10 23", "655 podbaba1", "21WEa-003", "21WEa-002, Pesa Bydgoszcz, 2017-06-17",
# "22WEd KŚ Bielsko-Biała 1", "20221216 21WEa of Koleje Śląskie 01" (Wikimedia Commons) and zdopravy.cz, 2 July and 21 August 2026 (666, 667).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

NUM=FAM.split("/")[1]; T={"654":"eu","655":"eu","666":"ir","667":"ir","21wea":"e2","22wed":"e2"}[NUM]; G=.34 if T=="e2" else .30
CAR={"654":[25.85,25.85],"655":[25.8,23.9,25.8],"666":[26.5,26.0,26.0,26.5],"667":[26.5,26.0,26.5],"21wea":[22.0,16.5,22.0],"22wed":[22.0,16.45,16.45,22.0]}[NUM]
if T=="eu":
    SEC=polysec([(1.34,.60),(1.41,1.0),(1.41,2.90),(1.37,3.22),(1.24,3.52),(1.06,3.74),(.98,3.80),(.88,3.98),(.72,4.13),(.46,4.24),(0,4.28)])
    PZ=[.60,1.3,1.7,2.1,2.5,2.8,3.0,3.2,3.4,3.6,3.8,4.0,4.15,4.28]; PM=[.66,.66,.76,.88,1.0,1.1,1.2,1.3,1.46,1.62,1.82,2.06,2.35,2.9]; TOP=3.80; BACK=([3.80,4.05,4.28],[6.1,5.1,4.2]); D0=(.70,2.5,.12)
elif T=="ir":
    SEC=polysec([(1.34,.55),(1.42,1.0),(1.425,1.7),(1.42,2.85),(1.36,3.20),(1.22,3.50),(1.04,3.74),(.96,3.82),(.84,3.96),(.62,4.08),(.3,4.13),(0,4.14)])
    PZ=[.55,.8,1.2,1.6,1.9,2.2,2.6,3.0,3.4,3.7,3.9,4.05,4.14]; PM=[.66,.56,.50,.55,.68,.92,1.34,1.88,2.52,3.05,3.55,4.1,4.9]; TOP=3.82; BACK=([3.82,4.0,4.14],[7.4,6.2,5.2]); D0=(1.05,2.2,.20)
else:
    SEC=polysec([(1.36,.55),(1.43,1.0),(1.44,1.6),(1.44,2.85),(1.40,3.25),(1.27,3.60),(1.04,3.86),(.78,3.98),(.4,4.04),(0,4.05)])
    PZ=[.55,.8,1.39,1.8,2.1,2.5,3.0,3.5,3.8,4.05]; PM=[.70,.54,.58,.80,1.05,1.42,1.95,2.68,3.35,4.6]; TOP=9; BACK=None; D0=(1.10,2.2,.16)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
def skinx(l,y,z):
    """x of the nose's surface at the half width y"""
    w=float(np.interp(z,SEC[1],SEC[0])); D,n,B=D0; u=min(.999,y/w); a=np.arcsin(u**(n/2)); return l-nose(z)+.10-D*(1-np.cos(a)**(2/n))-B*u*u
# ---- openings in m: (a, b, foot, top); doors (a, b)
HI,LO=(2.02,2.84),(1.40,2.28)
def fill(gaps):
    o=[]
    for a,b in gaps:
        n=int((b-a+.5)//1.8); t=n*1.3+(n-1)*.5; o+=[(a+(b-a-t)/2+1.8*i,a+(b-a-t)/2+1.8*i+1.3) for i in range(n)]
    return o
def layout(k):
    l=CAR[k]; cab=k in(0,len(CAR)-1)
    if NUM=="654" or (NUM=="655" and cab):
        lo=[(8.05,9.4),(11.75,13.1),(13.4,14.2),(16.8,18.1),(18.5,19.8)]; h=((5.45,6.1),(6.4,7.7),(20.2,21.6),(21.9,23.2),(23.6,25.0))
        if NUM=="655" and k: lo=[(8.05,9.4),(11.7,13.1,-1),(13.45,14.85),(15.3,16.65),(17.0,18.45),(18.75,20.1)]; h=h[1:]             # 955, "655 podbaba1" and "podbaba2"
        return [(w[0],w[1],*HI) for w in h]+[(w[0],w[1],*LO,*w[2:]) for w in lo],[(9.65,11.4)]
    if NUM=="655": return [(a,b,*HI) for a,b in ((1.0,2.2),(2.7,3.9),(4.4,5.6),(18.2,19.5),(19.9,21.2),(21.7,22.9))]+[(a,b,*LO) for a,b in ((6.0,7.4),(9.8,10.9),(11.4,12.5),(13.0,14.2),(16.5,17.9))],[(7.75,9.5),(14.5,16.2)]
    if T=="ir":
        h,w=(1.86,2.72),(1.28,2.16); d=(10.8,12.0) if cab else (l-7.6,l-6.4)
        if cab: o=[(6.2,7.4,*h),(7.7,8.7,*h),(9.1,10.4,*w)]+[(12.4+1.6*i,13.6+1.6*i,*w) for i in range(5)]+[(20.5+1.75*i,21.7+1.75*i,*h) for i in range(3)]
        else: o=[(1.0+1.75*i,2.2+1.75*i,*h) for i in range(7)]+[(d[0]-5.0+1.6*i,d[0]-3.8+1.6*i,*w) for i in range(3)]+[(d[1]+.4,d[1]+1.6,*w),(d[1]+2.0,d[1]+3.2,*h),(d[1]+3.75,d[1]+4.95,*h)]
        return o,[d]
    w=(1.60,2.74)
    if cab: d=[(9.7,11.4)]+([(17.0,18.7)] if NUM=="22wed" else []); g=[(6.9,9.4)]+([(11.7,16.7),(19.0,21.45)] if NUM=="22wed" else [(11.7,21.45)])
    else: d=[(3.6,5.3),(11.2,12.9)]; g=[(.55,3.3),(5.6,10.9),(13.2,l-.55)]
    return [(a,b,*w) for a,b in fill(g)],d
S=dict(k=0,cab=True,tail=False); O={}
LIME=(112,186,34); ELY=(238,170,26); GR=(206,209,211); AZ=(22,112,184); IRY=(238,158,16); SILV2=(190,195,199)
def text(p,m,a,b,z0,z1,col,size=.10,much=.40,sides=(1,-1)):
    for s in sides: q=p.side(s); u=(m-a) if (s>0)==S["cab"] or 0 else (b-m); p.put(q&(m>a)&(m<b)&(p.z>z0)&(p.z<z1)&(noise(u,p.z,size,9)>much),col)
def sides(p,m):
    """both sides as (points, u from the left end as it is seen, left side?, metres from the cab or the front -> u); m = metres from the cab"""
    l=CAR[S["k"]]
    for s in (1,-1): left=s>0; yield p.side(s),(m if left else l-m),left,(lambda a,b=0,left=left: a if left else l-a-b)
def rj(p,m,a,w,z0,h,c1=(200,34,36),c2=(30,60,140),slant=0.):
    """|| REGIOJET w metres long, a = its end nearer to the cab; the last three letters in c2"""
    for q,u,left,f in sides(p,m):
        o=f(a,w); z=p.z; t=w*.022; [p.put(q&(np.abs(u-o-k*w-slant*(z-z0))<t)&(z>z0)&(z<z0+h),c1) for k in (.025,.10)]; k=w*.84/9.4; MK.text(p,q,u,z,o+w*.16,z0,h,"REGIO",c1,width=k*5.8,slant=slant,bold=.03); MK.text(p,q,u,z,o+w*.16+k*6.0,z0,h,"JET",c2,width=k*3.4,slant=slant,bold=.03)
def classes(p,m,a,b,col=(232,234,236),one=False,z0=2.72,z1=2.96):
    """the figures on the two leaves of a door: 1 on the one towards the cab"""
    for q,u,left,f in sides(p,m): MK.digit(p,q,u,p.z,f(a+(b-a)*.28),1 if one else 2,col,z0,z1); MK.digit(p,q,u,p.z,f(a+(b-a)*.72),2,col,z0,z1)
def signs(p,m,a,b,col,z=(1.02,)):
    for q,u,left,f in sides(p,m): [p.put(q&(np.hypot(u-f(a+(b-a)*k),p.z-c)<.075),col) for k in (.28,.72) for c in z]
def quarter(m,z,c,r,zb,h): return (m<c)&(z>zb)&(((c-m)/r)**2+((z-zb)/h)**2<1)

def dukgreen(p,x,m):                                                # 654: lime, a black band with yellow REGIOJET strips, the face framed in yellow
    z=p.z; f=p.flank; cab=S["cab"]; p.put(z>0,LIME); p.put(z<.86,(66,69,72)); q=f&(z>1.30)&(z<2.92)&(m>4.82+(z-1.28)*.33); p.put(q,(30,32,35),.28)
    for a,b in ((4.82,7.6),(20.2,25.6)): p.put(f&(z>1.28)&(z<1.78)&(m>a+(z-1.28)*.33*(a<6))&(m<b),ELY)
    def after():
        rj(p,m,5.45,1.35,1.40,.26,(150,34,40),(60,40,84)); rj(p,m,22.0,1.35,1.40,.26,(150,34,40),(60,40,84)); classes(p,m,9.65,11.4,(60,64,68)); signs(p,m,9.65,11.4,(70,80,90),(1.05,))
        for q,u,left,g in sides(p,m):                                                # the kraj's sign and words behind the face
            a=g(2.75,.95); [p.put(q&(np.hypot(u-a-.14-dx,z-1.50-dz)<.085),c) for dx,dz,c in ((0,.12,(60,150,80)),(-.09,0,(50,120,190)),(.09,0,(230,170,40)),(0,-.12,(200,50,60)))]; [MK.text(p,q,u,z,a+.34,1.58-.13*k,.09,t,(232,238,226),width=w) for k,(t,w) in enumerate((("DOPRAVA",.46),("ÚSTECKÉHO",.58),("KRAJE",.34)))]
            MK.text(p,q,u,z,g(3.60,.40),.98,.13,"pesa",(70,120,40),width=.40)
    return dict(after=after,door=(176,180,183),frame=ELY,panel=ELY,field=(24,26,29),lamp=(24,26,29),skirt=(64,67,71),roof=(78,82,86),box=(62,66,70),lid=(112,117,121),hood=LIME,sweep=SILV2,cabw=True)
def pid(p,x,m):                                                     # 655: PID grey, black glazing that steps down between the bogies, red by the doors
    z=p.z; f=p.flank; cab=S["cab"]; K=(33,35,38); p.put(z>0,PID_GREY); p.put(z<.72,(66,69,72)); r=(11.5,16.75) if cab else (9.55,14.45); p.put(f&(m>r[0])&(m<r[1])&(z>.72),RED); p.put((m>r[0])&(m<r[1])&(z>3.2)&(z<3.74),RED)
    hi=(m<9.6)|(m>20.1) if cab else (m<7.7)|(m>16.25); arch=np.ones_like(hi) if not cab else (m>4.08)|(((4.08-m)/2.0)**2+((z-1.90)/1.38)**2<1)     # the band ends at the cab in a quarter of an ellipse
    p.put(f&hi&arch&(z>1.90)&(z<3.28),K,.25); p.put(f&~hi&(z>1.28)&(z<2.52),K,.25); R_=(206,44,48); W=(226,228,230)
    if cab: p.put(f&(m>5.8)&(m<9.6)&(z>3.30)&(z<3.44),YEL) if S["tail"] else None
    def after():
        for a,b in layout(S["k"])[1]:
            classes(p,m,a,b,W,one=S["tail"]); signs(p,m,a,b,(150,154,158),(1.10,1.30,2.20))
        if not cab: return
        rj(p,m,4.85,1.68,1.38,.31,(34,36,40),(34,36,40))
        for q,u,left,g in sides(p,m):
            a=g(16.9,1.0); MK.text(p,q,u,z,a if left else a+.15,2.90,.42,"pid",R_,width=.80,bold=.05); c=g(18.6); p.put(q&(np.hypot(u-c,z-3.04)<.16),(30,44,70)); MK.text(p,q,u,z,c-.06,2.95,.18,"S",W,width=.12)
            a=g(2.45,.92); MK.text(p,q,u,z,a+.22 if not left else a,1.50,.10,"www.pid.cz",R_,width=.72); MK.text(p,q,u,z,a,1.34,.10,"www.regiojet.cz",R_,width=.95); MK.text(p,q,u,z,g(3.62,.38),.98,.12,"pesa",(130,134,138),width=.38)
            p.put(q&(np.abs(u-g(14.0))<.16)&(np.abs(z-2.72)<.12),(28,30,32))
    return dict(after=after,door=(40,42,45),frame=PID_GREY,panel=PID_GREY,field=(24,26,29),lamp=(24,26,29),skirt=(64,67,71),roof=(120,124,127),box=(88,92,96),lid=(150,154,157),hood=PID_GREY,sweep=None,cabw=True,redface=True,light=.1,num="655 001" if not S["tail"] else "955 001")
def rjyellow(p,x,m):                                                # 666, 667: RegioJet yellow, black band, silver edge along the screen
    z=p.z; f=p.flank; p.put(z>0,IRY); p.put(z<.62,(40,42,45)); p.put((z>3.60)&(m>(7.2 if S["cab"] else -1)),(78,82,86)); s=5.15+(z-1.7)*-.35 if S["cab"] else -9
    p.put(f&(z>1.70)&(z<3.02)&(m>s),(31,33,36),.28)
    for a,b,z0,z1,*_ in layout(S["k"])[0]:
        if z0<1.5: p.put(f&rr(m,z,a-.13,b+.13,z0-.12,1.8,.05),(31,33,36),.28)
    if S["cab"]: rjlogo(p,m,6.0,7.9,1.18,1.52); text(p,m,15.6,17.6,2.78,2.96,(222,224,226),.08) if not S["tail"] else None
    else: text(p,m,13.4,15.2,2.78,2.96,(222,224,226),.08)
    return dict(door=(176,180,183),roof=(78,82,86),box=(64,68,72),lid=(118,123,127),hood=IRY,skirt=(40,42,45),frame=None)
def silesia(p,x,m):                                                 # Koleje Śląskie: azure nose, roof edge and sill on white, black band, yellow doors in azure frames
    z=p.z; f=p.flank; cab=S["cab"]; p.put(z>0,WHITE); p.put(z>3.34,AZ); p.put((z<1.12)&(z>.80),AZ); p.put(z<=.80,(58,61,65)); p.put(f&(z>1.42)&(z<2.92)&(m>(6.6 if cab else 0)),(34,37,41),.28)
    for a,b in layout(S["k"])[1]: p.put(f&(m>a-.16)&(m<b+.16)&(z>.62)&(z<3.34),AZ)
    if cab:
        for c,k in ((5.25,(238,184,40)),(5.55,(70,160,90)),(5.85,(30,90,170))): p.put(f&(np.abs(m-c-(z-2.1)*.22)<.10)&(z>1.45+.18*(c-5.25))&(z<2.95-.25*(c-5.25)),k)
        text(p,m,3.5,4.4,1.28,1.62,(60,64,70),.13); text(p,m,7.0,9.2,1.18,1.32,(90,100,112),.07)
    return dict(door=(234,180,30),roof=(150,156,162),box=(134,140,146),lid=(190,195,199),hood=AZ,skirt=(44,47,50),mask=(44,48,53),cabdoor=(200,203,206),light=0)
def stars(p,x,m):                                                   # 21WEa-001 "Niebo nad Beskidami", December 2022: a starry sky, pale ground low on the cars
    z=p.z; f=p.flank; cab=S["cab"]; t=np.clip(noise(m,z,1.7,41)*.7+noise(m,z,.6,42)*.3,0,1)[...,None]; c0=lin((22,24,52)); c1=lin((70,62,112)); c2=lin((70,116,130)); p.put(z>0,(22,24,52)); w=np.clip((t-.45)/.35,0,1); p.c[:]=c0*(1-w)+c1*w; w=np.clip((noise(m,z,1.1,43)[...,None]-.66)/.25,0,1)*.8; p.c[:]=p.c*(1-w)+c2*w
    g=f&(z<1.15+1.25*noise(m,0*z,2.6,44)+.35*noise(m,z,.5,45))&(m>(4.9 if cab else .4))&(z>.62); p.put(g,(150,172,186)); p.put(g&(noise(m,z,.45,46)>.62),(196,206,210)); p.put(g&(noise(m,z,.38,47)>.74),(96,122,144)); p.put(f&(noise(x,z,.085,48)>.93)&(z>1.5),(222,226,236)); p.put(f&(z>1.50)&(z<2.84)&(m>(6.8 if cab else .3)),(26,28,38),.28)
    return dict(door=(40,44,78),roof=(46,48,72),box=(70,72,92),lid=(104,108,126),hood=None,skirt=(30,32,46),mask=(28,30,44),cabdoor=(34,36,64),light=0)
LIV_={"654":dict(dukzelenozluta=dukgreen),"655":dict(pidsedocervena=pid),"666":dict(zluta=rjyellow),"667":dict(zluta=rjyellow),"21wea":dict(bilomodra=silesia,niebonadbeskidami=stars),"22wed":dict(bilomodra=silesia)}[NUM]

def lamp(p,f,y,z0,r,c1,c2,key=False):
    D=np.hypot(p.ay-y,p.z-z0); p.put(f&(D<r+.035),(38,41,46),.3); p.put(f&(D<r),c2 if S["tail"] else c1,.08)
    if key: p.k[f&(D<max(r,.19))]=(0,0,1); p.k[(p.nx>.03)&(p.ay>1.16)&(p.ay<1.42)&(np.abs(p.z-z0)<.13)&key]=(0,0,.45)
W1,W2,OFF=(248,244,222),(226,52,44),(188,192,194)
def face_eu(p,x,m):
    z,ay,yy=p.z,p.ay,p.y; f=(p.nx>.06)&(m<4.2); hw=np.interp(z,[2.0,2.25,3.5,4.0,4.2],[.84,.94,.92,.80,.62]); fr=f&(ay<hw+.13)&(z>1.62); p.put(fr|((z>3.95)&(m<3.3)&(ay<hw+.13)),O["frame"])
    if O["sweep"]: e=pchip([2.3,2.8,3.3,3.8,4.28],[.9,1.35,2.1,3.3,6.0],np.clip(z,2.3,4.28)); p.put((m<e)&(z>2.45)&(ay>=hw+.13),O["sweep"])
    if O.get("redface"): p.put(fr&(yy>.06)&((z<2.06)|(ay>hw)),RED); p.put(f&(yy>hw)&(z>1.62)&(z<4.1)&(ay<hw+.16),RED)
    g=f&(ay<hw)&(z>2.04)&(z<4.16); p.put(g,O["field"],.22); i=g&(ay<hw-.10)&(z>2.34)&(z<3.50); p.glass(i,False,(70,83,94)); p.put(i&(z>2.92)&(z<3.34),(124,134,140),.3); p.put(i&(np.abs(yy-.50+(z-2.3)*-.10)<.026)&(z<3.2),(14,14,16)); p.put(g&(z>3.58)&(z<3.74)&(ay<.52)&(noise(yy,z,.06,3)>.45),(226,140,60)); MK.text(p,g,yy,z,-.36,2.11,.13,O.get("num","1 654 001"),(226,228,230),width=.72)
    if O.get("redface"): MK.text(p,f,yy,z,-.44,1.74,.22,"pid",RED,width=.36,bold=.02); MK.text(p,f,yy,z,.12,1.72,.11,"REGIOJET",(240,240,242),width=.44)
    for c in (.74,): lamp(p,f,c,1.83,.085,OFF,OFF)
    b=f&(z>1.22)&(z<=1.62)&(ay<1.02); p.put(b,O["lamp"],.3); p.put(b&(ay>.44)&(ay<.98)&(z>1.29)&(z<1.56),(58,66,74),.15); D=np.hypot(ay-.76,z-1.43); p.put(b&(D<.115),W2 if S["tail"] else W1,.08); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.14)&(np.abs(z-1.43)<.13)&(m<2.2)]=(0,0,.45); p.put(f&(ay<.54)&(z<=1.22)&(z>.6),(20,21,23),.7)
def face_ir(p,x,m):
    z,ay,yy=p.z,p.ay,p.y; f=(p.nx>.05)&(m<5.2); hw=np.interp(z,[1.9,2.3,3.0,3.6,4.0,4.14],[.70,.82,.92,.86,.70,.5]); e=f&(z>2.35)&(ay<hw+.12)|(z>3.95)&(m<5.0)&(ay<hw+.10); p.put(e,SILV2); g=(f|(z>3.9)&(m<4.6))&(z>1.90)&(ay<hw); p.put(g,(27,29,32),.22); i=g&(ay<hw-.08)&(z>2.34)&(z<3.52); p.glass(i,False,(70,83,94)); p.put(i&(z>2.98)&(z<3.36),(104,116,124),.3); p.put(i&(np.abs(yy-.10+(z-2.3)*-.42)<.028)&(z<3.1),(14,14,16)); p.put(g&(z>3.62)&(z<3.78)&(ay<.46)&(noise(yy,z,.06,3)>.45),(232,150,60))
    b=(m<3.1)&(z>1.38)&(z<1.92-.12*np.clip(m-1.2,0,2))&(z>1.38+.22*np.clip(m-1.2,0,2)); p.put(b&((p.nx>.05)|p.flank),(27,29,32),.25); D=np.hypot(ay-.98,z-1.62); p.put(f&(D<.10),W2 if S["tail"] else W1,.08); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.18)&(np.abs(z-1.62)<.13)&(m<2.4)]=(0,0,.45)
    p.put(f&(ay<.60)&(z<1.38),(20,21,23),.7); p.put(p.flank&quarter(m,z,5.0,2.5,2.04,1.06)&(m<5.0-.3*(z-2.04)),(30,33,37),.2); p.put(p.flank&quarter(m,z,4.75,1.9,2.14,.84)&(m>3.5)&(m<4.7-.3*(z-2.04)),(48,56,64),.1); p.put(p.flank&(np.abs(m-4.15)<.03)&(z>2.1)&(z<3.0),(30,33,37))
def face_e2(p,x,m):
    z,ay,yy=p.z,p.ay,p.y; fl=p.flank; M=O["mask"]; edge=pchip([.62,1.0,1.4,1.9,2.5,3.0,3.34],[4.1,3.25,2.80,2.58,2.62,2.90,3.5],np.clip(z,.62,3.34))
    if O["hood"]: p.put((m<edge)|(z>3.34)&(m<5),O["hood"])
    f=(p.nx>.05)&(m<5); hw=np.interp(z,[1.25,1.8,2.2,2.35,3.4,3.9,4.05],[.66,.64,.76,.86,.84,.66,.5]); g=(f|(z>3.8)&(m<4.4))&(ay<hw)&(z>1.25); p.put(g,M,.3); i=g&(z>2.36)&(z<3.34)&(ay<hw-.07); p.glass(i,False,(68,80,90)); p.put(i&(z>2.86)&(z<3.20),(100,112,120),.3); p.put(i&(np.abs(yy-.2+(z-2.3)*-.3)<.028)&(z<3.0),(14,14,16)); p.put(g&(z>3.42)&(z<3.60)&(ay<.46)&(noise(yy,z,.06,3)>.45),(232,150,60)); p.word(g,yy,-.34,.34,1.98,2.10,(226,228,230),size=.05,much=.4); p.word(g,yy,-.30,.30,1.80,1.92,(226,228,230),size=.05,much=.4)
    for c in (.50,): p.put(f&rr(ay,z,c-.14,c+.14,1.44,1.74,.06),(70,78,86),.12)
    e=f&(((ay-.98)/.24)**2+((z-1.93-(ay-.98)*-.35)/.14)**2<1); p.put(e,(70,78,86),.12); D=np.hypot(ay-.96,z-1.93); p.put(f&(D<.10),W2 if S["tail"] else W1,.08); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.18)&(np.abs(z-1.93)<.13)&(m<2.4)]=(0,0,.45); p.put(f&(ay<1.06)&(ay>.0)&(z<1.22)&(z>.62),(22,24,26),.6)
    q=fl&quarter(m,z,3.36,1.22,2.06,1.20); p.put(q,(36,40,45),.2); p.put(fl&quarter(m,z,3.26,1.02,2.16,1.0),(50,58,66),.1); d=fl&rr(m,z,3.46,4.26,.80,3.10,.08); p.put(d,O["cabdoor"]); p.seam(d&~rr(m,z,3.50,4.22,.84,3.06,.06),.55); p.win(fl,m,3.64,4.08,2.16,2.86,.06,frame=.05,lit=False); [p.put(fl&(np.abs(m-c)<.03)&(z>.95)&(z<2.5),(150,154,158)) for c in (3.38,4.34)]
def paint(p):
    x=p.x; l=CAR[S["k"]]; m=l-x; z=p.z; f=p.flank; O.clear(); O.update(LIV_[LIV](p,x,m))
    if S["cab"]: {"eu":face_eu,"ir":face_ir,"e2":face_e2}[T](p,x,m)
    w,d=layout(S["k"])
    for a,b,z0,z1,*o in w: p.win(p.side(o[0]) if o else f,m,a+.03,b-.03,z0,z1,.11,frame=.04,fcol=(62,64,67) if T=="eu" else (24,26,29),vent=.28 if (T!="eu" and z1>2.3) else 0)
    for a,b in d:
        z1=2.94 if T!="ir" else 2.74; q=f&(m>a)&(m<b)&(z>.60)&(z<z1); c=(a+b)/2; p.put(q,O["door"],.35)
        for u,v in (((a+.15,c-.12),(c+.12,b-.15)) if T!="ir" else ((a+.28,b-.28),)): p.win(f,m,u,v,1.24,2.56,.10,frame=.035)
        p.seam(f&((np.abs(m-a)<.02)|(np.abs(m-b)<.02)|((np.abs(m-c)<.02)&(T!="ir"))|((np.abs(z-z1)<.02)&(m>a)&(m<b)))&(z>.6)&(z<z1+.02),.5)
    if S["cab"] and T=="eu":
        q=f&quarter(m,z,3.98,1.72,2.02,1.30); p.put(q,(34,37,41),.2); p.put(f&quarter(m,z,3.88,1.50,2.12,1.10),(50,58,66),.1); p.put(f&(np.abs(m-3.48-(z-2.1)*.12)<.045)&(z>2.1)&(z<3.1)&q,(150,156,160) if NUM=="655" else (34,37,41)); p.win(f,m,4.36,4.80,2.26,3.14,.06,frame=.045,lit=False,fcol=(62,64,67))   # the seam of the nose at 4.08 m: both photographs of the 955
    if S["cab"]: p.seam(f&(np.abs(m-4.08)<.017)&(z>.6),.6) if T=="eu" else None
    O.get("after") and O["after"]()
    p.put(f&(z>.98)&(z<1.06)&(noise(x,z,.09,11)>.76)&(m>5),(120,124,128)); roofz=3.42 if T=="eu" else 3.5
    if T=="eu": p.put((z>3.70)&(z<=3.82)&(m>6.0),O["roof"],.6)
    if T=="e2": p.put((z>3.95)&(p.ay<.9)&(m>4.6),O["roof"],.6)
    p.weather(roofz,light=O.get("light",0),dirt=.9)
def bog(k):
    l=CAR[k]; cab=k in(0,len(CAR)-1)
    if T=="eu": return [l-5.15,l-22.35] if cab else [3.6,l-3.6]
    if T=="ir": return [l-5.0,3.7] if cab else [3.7,l-3.7]
    return [l-5.45] if cab else []
def cut(x,y,z):
    k=S["k"]; l=CAR[k]; lo=np.full(x.shape,.55); 
    for c in bog(k): lo=np.maximum(lo,np.interp(np.abs(x-c),[1.75,2.15],[.98,.55]))
    if T=="e2": lo=np.maximum(lo,np.interp(x,[1.5,1.9],[1.0,.55])); lo=np.maximum(lo,np.interp(l-x,[1.5,1.9],[1.0,.55])) if not S["cab"] else lo
    return z<lo
def ends(X,s):
    top=3.34; box(min(X,X-s*.04),max(X,X-s*.04),-1.36,1.36,.58,top,(38,40,44),.8); box(min(X,X-s*.04),max(X,X-s*.04),-1.02,1.02,top-.1,3.72 if T!="e2" else 3.90,(38,40,44),.8)
    for k in range(4): a=X+s*(.01+(G-.04)/4*k); w=(G-.05)/4*.75; box(min(a,a+s*w),max(a,a+s*w),-1.18+.05*(k%2),1.18-.05*(k%2),.62,3.52-.05*(k%2),(50,53,57) if k%2==0 else (23,24,27),.9)
ROOF={"eu":([(6.4,8.4,1),(9.2,10.3,0),(10.4,11.9,1),(13.7,17.8,0),(18.2,19.7,1),(19.8,20.9,0)],[(.7,2.2,1),(2.7,4.8,0),(5.3,8.1,1),(9.7,13.2,0),(15.5,18.3,1),(19.1,21.2,0),(21.7,23.2,1)]),
      "ir":([(7.6,9.8,1),(10.3,12.2,0),(12.8,17.0,0),(17.5,19.0,1),(19.6,22.4,0),(23.0,25.4,1)],[(4.8,7.9,1),(8.4,12.4,0),(13.0,15.2,1),(15.8,20.4,0),(21.0,22.8,1),(23.2,25.1,0)]),
      "e2":([(7.0,8.0,1),(8.1,11.8,0),(12.6,15.2,1),(15.3,18.3,0),(19.0,21.0,1)],[(4.8,9.0,0),(9.6,11.6,1)])}[T]
def roof(k):
    l=CAR[k]; cab=S["cab"]; z0=TOP-.04 if T!="e2" else 3.96; R=O["box"]; l_=O["lid"]; pan={"654":1,"655":2,"666":1,"667":1,"21wea":1,"22wed":1}[NUM]==k
    if T!="e2": box(G,l-(6.3 if T=="eu" else 7.5) if cab else l-G,-1.02,1.02,TOP-.10,TOP+.015,O["roof"],.6)
    for a,b,q in ROOF[0 if cab else 1]:
        if pan and T=="eu" and a>19: continue
        if pan and T=="ir" and a<5: continue
        if T=="e2" and not cab and pan and a<9: continue
        trap(l-b,l-a,.84 if T!="e2" else .90,z0,z0+(.42 if T!="e2" else .30),R,.22,.30,l_ if q else tuple(min(255,int(c*1.25)) for c in R)); [box(u,u+.28,-.40,.40,z0+(.418 if T!="e2" else .298),z0+(.43 if T!="e2" else .31),tuple(int(c*.62) for c in R),.7) for u in np.arange(l-b+.45,l-a-.55,.55)]
    if T=="eu" and not (cab and pan) and cab: trap(.7,2.1,.66,z0,z0+.36,R,.2,.25,l_); trap(2.5,4.4,.8,z0,z0+.38,R,.2,.3,l_)
    for y in (-.98,.98): box(.5,l-7.6 if cab else l-.5,y-.03,y+.03,z0+.02,z0+.10,tuple(int(c*.8) for c in O["roof"]),.6) if T!="e2" else None
    if pan:
        if T=="eu": pantograph(4.4,-1,z0+.02,WIRE); [insulator(2.5,y,z0,z0+.34) for y in (-.45,.45)]; rod((2.5,-.45,z0+.38),(2.5,.45,z0+.38),.07,(112,66,46)); trap(.7,2.0,.66,z0,z0+.36,R,.2,.25,l_)
        elif T=="ir": pantograph(l-2.4,-1,z0+.02,WIRE); [insulator(l-4.9,y,z0,z0+.34) for y in (-.45,.45)]
        else: pantograph(l-2.5,-1,z0+.06,WIRE); [insulator(l-5.0,y,z0,z0+.34) for y in (-.45,.45)]; box(l-7.6,l-5.6,-.6,.6,z0,z0+.22,R,.5,.04)
def vehicle(k,tail=False):
    def f():
        l=CAR[k]; cab=k in(0,len(CAR)-1); S.update(k=k,cab=cab,tail=tail); front=(lambda z:(l-nose(z)+.10,*D0)) if cab else (lambda z:(l-G,.03,8,0))
        rear=(lambda z:(G if z<TOP+.005 else l-float(np.interp(z,*BACK)),.03,8,0)) if cab else (lambda z:(G,.03,8,0))
        sec=SEC if cab or T=="e2" else tuple(a[SEC[1]<=TOP+.005] for a in SEC); hull(sec,front,rear,paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(k)
        for c in bog(k): bogie(c,2.7)
        if T=="e2":
            bogie(0,2.7,True)
            if not cab:
                for s in (-1,1): prim("cyl",(l-1.35,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(l-1.35,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y"); prim("box",(l-.80,s*1.03,.56),(1.6,.16,.20),DARK,.8,bev=.04)
                prim("box",(l-.68,0,.55),(1.35,1.7,.3),(24,22,21),.9)
        b=sorted(bog(k)); lo,hi=(b[0]+2.3,b[1]-2.3) if len(b)==2 else (2.1,l-7.8) if cab else (2.1,l-2.1); box(.4,l-(1.5 if cab else .4),-1.05,1.05,.62,1.0,(20,20,21)); box(lo,hi,-1.22,1.22,.28,.60,(40,42,45) if T!="ir" else (36,38,41),.8,.04)
        if cab:
            sk=O["skirt"]; X=l
            if T=="eu":
                plough(X-.72,1,sk,tuple(int(c*.8) for c in sk),wt=1.30,wb=1.16,top=.84,bottom=.16,lean=.10,depth=1.3,slope=.15,edge=.24)
                for s in (-1,1): box(X-1.5,X-.44,s*.86-.22,s*.86+.22,.84,1.20,(26,27,30),.6,.03); [box(X-.46,X-.42,s*.86-.20,s*.86+.20,.88+.08*j,.92+.08*j,(72,75,79),.5) for j in range(4)]
                box(X-1.3,X-.4,-.17,.17,.92,1.14,(62,64,66),.5); box(X-.46,X-.02,-.30,.30,.80,1.24,(150,153,156) if NUM=="655" else (88,91,95),.45,.07); [prim("cyl",(X-2.75,s*.20,4.30),(.28,.15,.15),(70,72,74),.4,axis="x") for s in (-1,1)]
            elif T=="ir":
                plough(X-.85,1,(44,46,49),(34,36,39),wt=1.10,wb=.95,top=.62,bottom=.18,lean=.1,depth=1.0,slope=.15)
                for s in (-1,1): [box(skinx(X,.66+.085*j,1.0)-.10,skinx(X,.66+.085*j,1.0)+.015,s*(.66+.085*j)-(.045 if j%2 else .03),s*(.66+.085*j)+(.045 if j%2 else .03),.64,1.28,(30,32,35) if j%2 else (84,87,91),.5) for j in range(5)]
                box(X-1.3,X-.4,-.17,.17,.92,1.14,(62,64,66),.5); box(X-.42,X-.02,-.30,.30,.78,1.24,(70,72,75),.45,.05)
            else:
                plough(X-.90,1,sk,tuple(int(c*.8) for c in sk),wt=1.20,wb=1.02,top=.62,bottom=.18,lean=.1,depth=1.0,slope=.15)
                for s in (-1,1): [rod((skinx(X,.56,.8)+.01,s*.56,.70+.10*j),(skinx(X,1.02,.8)+.01,s*1.02,.70+.10*j),.045,(74,77,81)) for j in range(5)]
                box(X-1.3,X-.4,-.17,.17,.86,1.08,(62,64,66),.5); box(X-.46,X-.02,-.28,.28,.74,1.16,(66,69,73),.45,.05); [prim("cyl",(X-4.4,s*.16,4.14),(.26,.14,.14),(50,52,55),.4,axis="x") for s in (-1,1)]
    return f
if __name__=="__main__":
    n=len(CAR); L=CAR[0]; run([(vehicle(k,k==n-1),CAR[k],k==n-1) for k in range(n)],check=dict(side=(L/2,2.2,28.5),photos=[("left",(L+5.6,5.0,1.8),(L-3.2,.3,2.2),30),("right",(L+5.6,-5.0,1.8),(L-3.2,-.3,2.2),30),("front",(L+14,.6,1.9),(L-1,0,2.1),105),("roof",(L+13,13,16),(L/2+1,0,2),52)]))

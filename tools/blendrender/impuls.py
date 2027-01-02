# Newag Impuls: 45WE and 31WE (Koleje Dolnośląskie), Impuls 2 31WEbc (Koleje Śląskie).
# A unit turned round looks the same, so U = metres from the cab on the left end as its right side is seen; a cab car has x=0 at its
# joint and its cab at +x. Joints, doors, windows, roof boxes, the nose lines and the yellow wave after vagonWEB's side drawings
# 45WE-a, 31WE-v2-a and 31WEbc-a, as measured for the first drawings; faces, lamps, paint and roofs after "45WE-019", "45WE-024 Wroclaw Glowny",
# "31WE-005", "31WE-021", the operator's own picture of 31WEbc-002 (kolejeslaskie.pl), "31WE-022 Jelenia Gora", "31WEbc-001 Katowice", "31WEbc-017 Katowice" (Wikimedia Commons, see the yaml files).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

NUM=FAM.split("/")[1]; T=2 if NUM=="31webc" else 1; G=.30
J={"45we":[0,21.5,37.45,53.35,69.25,90.8],"31we":[0,21.5,37.45,53.35,74.9],"31webc":[0,21.65,37.95,54.25,75.9]}[NUM]; XE=J[-1]; N=len(J)-1
CAR=[round(b-a,3) for a,b in zip(J[:-1],J[1:])]
mir=lambda q:[(XE-b,XE-a) for a,b in q]
END=[(6.4,7.6),(8.1,9.6),(10.0,11.5),(11.9,13.4),(13.8,15.2),(17.6,19.1),(19.5,20.7)]
if NUM=="45we":
    a=END+[(22.4,23.6),(24.1,25.4),(27.8,29.3),(29.7,31.2),(31.6,33.1),(33.5,35.0),(35.4,36.6)]; WIN=a+[(38.3,39.5),(39.9,41.4),(43.75,45.05),(45.75,47.05),(49.4,50.9),(51.3,52.5)]+mir(a)
    DOOR=[(15.6,17.3),(25.8,27.5),(41.7,43.4),(47.4,49.1),(63.3,65.0),(73.5,75.2)]; BOX=[(4.9,6.7,0),(8.5,12.0,1),(12.1,16.3,0),(17.7,19.8,1),(27.8,32.0,0),(42.9,47.1,0),(58.8,63.0,0),(71.0,73.1,1),(74.5,78.7,0),(78.8,82.3,1),(84.1,85.9,0)]
elif NUM=="31we":
    a=END+[(22.4,23.6),(24.1,25.4),(27.9,29.3),(29.7,31.2),(33.5,35.0),(35.4,36.6)]; WIN=a+mir(a)
    DOOR=[(15.6,17.3),(25.8,27.5),(31.5,33.2),(41.7,43.4),(47.4,49.1),(57.6,59.3)]; BOX=[(4.9,6.7,0),(8.0,13.8,0),(14.0,16.5,1),(17.1,20.2,1),(27.8,32.0,0),(35.3,36.8,1),(38.1,39.6,1),(42.9,47.1,0),(54.7,57.8,1),(58.4,60.9,1),(61.1,66.9,0),(68.2,70.0,0)]
else:
    a=[(5.35,6.0),(6.25,7.55),(7.95,9.15),(11.55,12.90),(13.20,13.90),(14.30,15.50),(18.0,19.1),(19.55,20.85),(22.6,23.7),(24.3,25.4),(27.9,29.0),(29.6,30.1),(30.8,31.7),(34.3,35.4),(36.0,37.1)]; WIN=a+mir(a)
    DOOR=[(9.4,11.1),(15.9,17.6),(25.7,27.4),(32.2,33.9),(42.0,43.7),(48.5,50.2),(58.3,60.0),(64.8,66.5)]; BOX=[(4.6,6.3,1),(8.9,11.7,0),(11.9,16.1,1),(16.5,18.6,0),(19.5,20.6,1),(28.1,32.3,1),(33.4,35.5,0),(35.8,37.3,1),(38.6,40.1,1),(40.4,42.5,0),(43.6,47.8,1),(55.3,56.4,1),(57.3,59.4,0),(59.8,64.0,1),(64.2,67.0,0),(69.6,71.3,1)]
# the black edge of the yellow wave, its upper side: metres from the cab and height; the 45WE solved on "10.05.18 Lichkov 45WE-019" from its joints and doors (everything within 0.1 m), the 31WE after "31WE-021, 2016-05-06"
W45=[(.64,.52),(1.2,.73),(1.73,.96),(2.34,1.22),(2.83,1.40),(3.42,1.56),(4.26,1.67),(4.98,1.68),(5.66,1.65),(6.73,1.51),(7.87,1.27),(9.09,1.09),(10.4,1.0),(11.81,.98),(13.6,1.03),(15.0,1.21),(15.86,1.38),(17.28,1.84),(19.19,2.20),(21.5,2.60),(24.17,2.79),(25.55,2.72),(29.29,2.32),(31.14,1.91),(32.43,1.55),(34.85,1.23),(37.0,1.29),(39.49,1.67),(40.89,2.2),(42.99,2.67),(45.4,2.82),
     (47.0,2.6),(48.6,1.95),(50.0,1.5),(51.5,1.26),(53.6,1.12),(55.51,1.32),(57.48,1.83),(59.54,2.36),(60.98,2.56),(63.61,2.80),(66.16,2.67),(69.39,1.95),(71.64,1.54),(74.28,1.24),(76.5,1.03),(78.5,.98),(80.4,1.0),(82.0,1.13),(84.0,1.48),(85.8,1.68),(86.6,1.67),(87.4,1.56),(88.5,1.22),(89.1,.96),(89.6,.73),(90.2,.52)]
W31=[q for q in W45 if q[0]<19.3]+[(21.5,2.52),(24.0,2.78),(26.5,2.82),(29.0,2.62),(31.3,2.15),(33.0,1.60),(35.0,1.18),(37.45,1.06),(39.6,1.25),(41.5,1.75),(43.6,2.4),(46.0,2.78),(48.5,2.80),(51.0,2.60),(53.35,2.30),(55.5,2.05),(57.7,1.70),(59.6,1.30),(61.5,1.06)]+[(74.9-a,b) for a,b in W45[13::-1] if 74.9-a>62]
WV=np.array(W45 if NUM=="45we" else W31,float); wave=lambda U: pchip(WV[:,0],WV[:,1],np.clip(U,WV[0,0],WV[-1,0]))
SEC=polysec([(1.16,.34),(1.34,.58),(1.43,1.0),(1.447,1.5),(1.447,2.85),(1.41,3.20),(1.30,3.48),(1.13,3.67),(1.05,3.74),(.93,3.88),(.70,4.00),(.36,4.06),(0,4.07)]); TOP=3.74
if T==1: PZ=[.34,.55,1.35,1.6,1.95,2.3,2.65,3.2,3.56,3.75,3.95,4.07]; PM=[.50,.39,.35,.46,.72,1.0,1.28,1.76,2.12,2.38,2.78,3.4]; BACK=([3.74,3.95,4.07],[5.3,4.7,4.3]); D0=(.95,2.3,.16)
else:    PZ=[.34,.55,1.35,1.9,2.5,3.0,3.4,3.7,3.95,4.07]; PM=[.68,.57,.55,.68,1.03,1.35,1.80,2.30,3.0,3.7]; BACK=([3.74,3.95,4.07],[5.0,4.5,4.2]); D0=(1.05,2.3,.16)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
def skinx(l,y,z):
    w=float(np.interp(z,SEC[1],SEC[0])); D,n,B=D0; u=min(.999,y/w); a=np.arcsin(u**(n/2)); return l-nose(z)+.10-D*(1-np.cos(a)**(2/n))-B*u*u
S=dict(k=0,cab=True,tail=False); KDY=(238,182,22); INK=(29,31,34); AZ=(30,126,198); YD=(238,186,26)
W1,W2=(248,244,222),(226,52,44)
def lens(p,m,q0,q1,z0,rise,h,x0):
    """the slanted lamp: a dark lens that runs from the face round the corner, higher and further back"""
    q=p.ay+.55*np.clip(m-x0,0,9); t=np.clip((q-q0)/(q1-q0),0,1); H=h*np.sin(np.pi*t**.75)**.6; return (q>q0)&(q<q1)&(np.abs(p.z-z0-rise*t)<H)&(m<2.6)
def lamp(p,m,y,z0,r):
    f=p.nx>.05; D=np.hypot(p.ay-y,p.z-z0); p.put(f&(D<r),W2 if S["tail"] else W1,.08); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(p.ay>1.16)&(p.ay<1.42)&(np.abs(p.z-z0)<.13)&(m<2.4)]=(0,0,.45)
def sides(p,m):
    """both sides as (points, u from the left end as it is seen, left side?, g(a, w) = left end there of a mark w long whose end nearer to the cab (or the front) is a)"""
    l=CAR[S["k"]]
    for t in (1,-1): left=t>0; yield p.side(t),(m if left else l-m),left,(lambda a,w=0,left=left: a if left else l-a-w)
def swoosh(p,q,u,z,a,z0,k,col=(206,44,52)):
    """the red eagle's wing behind KD: a thin arc, a dot inside, the lower tail; k = its height"""
    x=(u-a)/k; y=(z-z0)/k; d=np.hypot((x-.10)/1.0,(y-.5)/.62); p.put(q&(x>.10)&(np.abs(d-1)<.055+.05*np.clip(1-y,0,1))&(x<1.25),col); p.put(q&(np.hypot((x-.13)/2.2,y-.73)<.055),col); p.put(q&(np.abs(y-.17-.06*(x-.5))<.05*np.clip((x-.05)*2,0,1))&(x>.05)&(x<.95),col)
def kd(p,q,u,z,a,z0,h):
    """KD and the wing, 3.55 times as long as high"""
    x=(u-a)/h; y=(z-z0)/h; e=(y>=0)&(y<=1); v=np.abs(y-.5); p.put(q&e&((x>0)&(x<.20)|(x>.16)&(x<.86)&(np.abs(x-.24-v*1.0)<.135)),INK); X=(x-1.12)/.72; Y=(y-.5)/.5; p.put(q&e&((x>1.02)&(x<1.24)|(x>=1.12)&(X**2+Y**2<1)&~((X/.62)**2+(Y/.62)**2<1)),INK); swoosh(p,q,u,z,a+2.12*h,z0,h)
def dolno(p,m,U):                                                  # Koleje Dolnośląskie: white over a yellow wave with a black edge
    z=p.z; f=p.flank; cab=S["cab"]; k=S["k"]; l=CAR[k]; w=wave(U); p.put(z>0,WHITE); side=(p.ay>.6)&(m>.55)|(m>1.6) if cab else z>0; p.put(side&(z<w-.07),KDY); p.put(side&(np.abs(z-w+.07)<.075),INK); p.put((z<.66)&(m>(2.6 if cab else -9)),(52,54,57)); p.put(f&(np.abs(z-.90)<.014)&(z<w-.15),(190,130,40))
    def after():
        N="45WE-019" if NUM=="45we" else "31WE-021"
        for q,u,left,g in sides(p,m):
            a=g(10.3,2.7) if cab else g(l/2-1.4,2.7); MK.text(p,q,u,z,a,2.87,.14,"Koleje Dolnośląskie",(60,64,70),width=2.06,bold=.015); swoosh(p,q,u,z,a+2.10,2.80,.34)
            a=g(11.19,1.0) if cab else g(8.1 if k!=2 or NUM=="31we" else 7.45,1.0); MK.text(p,q,u,z,a,1.29,.14,N,(70,74,80),width=.98,bold=.01); p.word(q,u,a,a+1.0,1.15,1.21,(110,114,120),size=.04,much=.5)
            for a,b in DOOR:                                                         # the large 2 on the leaf on the left, signs on the right one; the doors are the same counted from either end
                lo,hi=(a,b) if cab else (a-J[k],b-J[k])
                if lo<0 or hi>l: continue
                if 1:
                    c=(lo+hi)/2; c=c if left else l-c; n,t=c-.43,c+.43; D=(206,209,212)
                    p.put(q&(np.abs(u-n)<.27)&(np.abs(z-1.06)<.36)&~((np.abs(u-n)<.245)&(np.abs(z-1.06)<.335)),D); MK.digit(p,q,u,z,n,2,D,.80,1.32); p.put(q&(np.abs(u-t)<.27)&(np.abs(z-1.06)<.36)&~((np.abs(u-t)<.245)&(np.abs(z-1.06)<.335)),D)
                    for x0,z0 in ((-.11,1.24),(.11,1.24),(-.11,1.02),(.11,1.02),(0,.82)): p.put(q&(np.abs(u-t-x0)<.08)&(np.abs(z-z0)<.07),(150,154,158))
                    for h,v in ((n,1.62),(t,1.62)): p.put(q&(np.abs(u-h)<.06)&(np.abs(z-v)<.10),D)
                    for x0 in (-.16,0,.16): p.put(q&(np.abs(u-t-x0)<.06)&(np.abs(z-2.80)<.06),(150,154,158))
            if not cab: continue
            kd(p,q,u,z,g(3.70,2.34),2.08,.66); a=g(2.62,.66); p.put(q&(np.abs(u-a-.09)<.085)&(np.abs(z-.98)<.12)&(np.abs(u-a-.09)<(z-.84)*.9),INK); MK.text(p,q,u,z,a+.22,1.00,.10,"DOLNY",INK,width=.42,bold=.012); MK.text(p,q,u,z,a+.22,.87,.10,"ŚLĄSK",INK,width=.42,bold=.012)
            a=g(1.72,.62); MK.text(p,q,u,z,a+.16,1.61,.10,"IMPULS",(60,64,70),width=.46,slant=.15); p.put(q&(np.abs(u-a-.09)<.014)&(z>1.56)&(z<1.84),(60,64,70)); p.put(q&(np.abs(z-1.66)<.014)&(u>a-.04)&(u<a+.20),(60,64,70))
            for a,b in ((3.72,4.55),(4.68,5.05)): p.put(q&(m>a)&(m<b)&(z>3.30)&(z<3.56),(190,194,197)); p.put(q&(m>a+.05)&(m<b-.05)&(z>3.33)&(z<3.53)&(np.mod(z,.05)<.026),(70,74,80))     # the grilles in the edge of the roof
    return dict(after=after,door=(31,33,36),dglass=True,roof=(60,63,67),box=(66,69,73),lid=(138,143,147),hood=WHITE,chin=WHITE,skirt=(38,40,43),panel=WHITE,num=("45WE-019","A" if not S["tail"] else "E") if NUM=="45we" else ("31WE-021","A" if not S["tail"] else "D"))
AR2=([.95,1.0,1.11,1.40,1.71,2.02,2.45,2.89,3.2,3.40],[2.95,2.40,1.75,1.25,1.10,1.10,1.35,1.78,2.25,2.62])                          # front edge of the white on the Impuls 2
def silesia(p,m,U):                                                 # Koleje Śląskie: azure nose, roof edge and sill, white body, black bands, yellow doors in azure
    z=p.z; f=p.flank; cab=S["cab"]; k=S["k"]; l=CAR[k]; p.put(z>0,WHITE); p.put(z>3.40,AZ); p.put((z<.95)&(z>.72),AZ); p.put(z<=.72,(50,53,57)); K=(33,36,40)
    for a,b,c in ((5.19,9.25,1.67),(11.25,15.76,1.16),(17.74,25.56,1.16),(27.54,32.07,1.16),(34.03,41.9,1.16),(43.85,48.37,1.16),(50.35,58.17,1.16),(60.15,64.66,1.16),(66.65,70.71,1.67)): p.put(f&(U>a)&(U<b)&(z>c)&(z<(3.05 if c>1.5 else 2.92)),K,.28)
    for a,b in DOOR: p.put(f&(U>a-.15)&(U<b+.15)&(z>.60)&(z<3.41),AZ)
    def after():
        D=(238,240,242); SA=((238,184,40),(70,160,70),(30,104,184),(44,40,52))
        for q,u,left,g in sides(p,m):
            if cab:
                for n,c in enumerate(SA): a=g(3.80,1.30)+.325*n; z0,z1=1.47+.275*n,2.28+.28*n; t=np.clip((z-z0)/(z1-z0),0,1); p.put(q&(u>a+.24*t**2.4-.02)&(u<a+.29-.27*(1-t)**3.0+.02*t)&(z>z0)&(z<z1),c)
                a=g(6.18,2.1); [p.put(q&(np.abs(u-a-.06-.10*n-.28*(z-1.32))<.034)&(z>1.20)&(z<1.44),c) for n,c in enumerate(SA)]; MK.text(p,q,u,z,a+.58,1.22,.20,"Koleje Śląskie",(44,48,54),width=1.45,bold=.015)
                a=g(1.05,.90); MK.text(p,q,u,z,a+.18,.76,.11,"IMPULS 2",D,width=.70,slant=.15,bold=.012); p.put(q&(np.abs(u-a-.10)<.016)&(z>.68)&(z<.98),D); p.put(q&(np.abs(z-.81)<.014)&(u>a-.04)&(u<a+.18),D)
                for c in (2.60,3.62): p.put(q&(np.abs(m-c)<.028)&(z>1.0)&(z<2.35),(168,173,177))
                for c in (1.32,2.05): p.put(q&(np.abs(m-3.0)<.07)&(np.abs(z-c)<.07),(120,124,128))
        for q,u,left,g in sides(p,m):
            for a,b in DOOR:
                lo,hi=(a,b) if cab else (a-J[k],b-J[k])
                if lo<0 or hi>l: continue
                for c in (lo-.075,hi+.075): c=g(c); MK.digit(p,q,u,z,c,2,D,2.42,2.70); p.put(q&(np.abs(u-c)<.06)&(np.abs(z-2.27)<.06),D); p.put(q&(np.abs(u-c)<.06)&(np.abs(z-2.13)<.05),(40,60,120))
            c=g(13.55 if cab else l/2); p.put(q&(np.abs(u-c)<.36)&(np.abs(z-2.66)<.12),(90,70,40)); MK.text(p,q,u,z,c-.30,2.42,.08,"31WEbc",D,width=.60)
    return dict(after=after,door=YD,dglass=False,roof=(150,156,162),box=(150,156,161),lid=(198,203,206),hood=AZ,chin=AZ,skirt=(38,40,43),panel=AZ,num="31WEbc-002 "+("A" if not S["tail"] else "B"))
LIV_=dict(bilozluta=dolno,bilomodra=silesia); O={}
def face1(p,m):
    z,ay,yy=p.z,p.ay,p.y; fl=p.flank; f=(p.nx>.05)&(m<4.4); p.put((m<1.75)&(z<3.6),WHITE); p.put((z>3.70)&(m<5.3),WHITE)
    hw=np.interp(z,[1.70,1.78,1.95,2.2,2.6,3.1,3.45,3.66],[.30,.50,.66,.79,.92,1.01,1.05,1.20]); g=(f|(m<3.1)&(z>3.3))&(z>1.72)&(z<3.66)&(ay<hw); p.put(g,(26,28,31),.22)
    p.put((z>3.56-.02*np.clip(m-2.4,0,3))&(z<3.74)&(m<4.6),(28,30,33))                                                       # the black brow under the white cap
    i=g&(ay<hw-.09)&(z>2.16)&(z<3.34); p.glass(i,False,(66,78,88)); p.put(i&(z>2.86)&(z<3.22),(108,120,128),.3); p.put(i&(np.abs(yy-.15+(z-2.2)*-.45)<.028)&(z<2.95),(14,14,16)); p.put(g&(z>3.40)&(z<3.56)&(ay<.52)&(noise(yy,z,.06,3)>.45),(232,150,60)); n=O.get("num",("45WE-019","A")); MK.text(p,g,yy,z,-.36,1.96,.12,n[0]+n[1],(226,228,230),width=.72,bold=.012); MK.text(p,g,yy,z,-.17,1.85,.06,"newag",(226,228,230),width=.34)
    p.put((z>3.80)&(z<4.0)&(ay<.40-.5*(z-3.8))&(m<3.3),(34,37,41),.2); p.put((z>3.86)&(z<3.95)&(ay<.10)&(m<3.3),(214,218,220))
    p.put(lens(p,m,.56,1.98,1.52,.44,.155,.75),(32,35,39),.15); lamp(p,m,.98,1.67,.105)
    b=f&(ay<1.0-.28*(1.34-z))&(z>.62)&(z<1.34); p.put(b,(20,21,23),.7); kd(p,f,yy,z,-.40,1.44,.20); p.put(f&(np.abs(ay-.56)<.05)&(np.abs(z-1.70)<.05),(40,42,45))
    c=lambda d: 1.42+d+1.20*np.clip((z-1.87)/1.11,0,1)**1.25; p.put(fl&(m<3.36)&(z>1.88)&(z<3.0)&(m>c(0)),(28,30,33),.2); p.put(fl&(m<3.26)&(z>1.97)&(z<2.91)&(m>c(.12)),(54,63,71),.1); p.put(fl&(np.abs(m-2.62)<.03)&(z>1.97)&(z<2.90),(28,30,33))
    p.seam(fl&(np.abs(m-3.42)<.018)&(z>.6),.6)
def face2(p,m):
    z,ay,yy=p.z,p.ay,p.y; fl=p.flank; f=(p.nx>.05)&(m<4.4); e=pchip(*AR2,np.clip(z,.95,3.40)); p.put((m<e)|(z>3.40)&(m<5.2)|(z<.95)&(m<3.2),AZ)
    hw=np.interp(z,[1.62,1.72,1.9,2.2,2.7,3.2,3.7,4.0],[.34,.56,.70,.84,.96,1.03,1.02,.84]); g=(f|(z>3.5)&(m<4.0))&(z>1.62)&(ay<hw); p.put(g,(26,28,31),.22); i=g&(ay<hw-.09)&(z>2.12)&(z<3.22); p.glass(i,False,(66,78,88)); p.put(i&(z>2.84)&(z<3.12),(104,116,124),.3); p.put(i&(np.abs(yy-.10+(z-2.2)*-.45)<.028)&(z<2.85),(14,14,16))
    p.put(g&(z>3.34)&(z<3.52)&(ay<.52),(44,40,34)); p.put(g&(z>3.36)&(z<3.50)&(ay<.48)&(noise(yy,z,.06,3)>.45),(240,160,50)); D=np.hypot(ay,(z-3.74)*1.5); p.put(g&(D<.13),W2 if S["tail"] else W1,.08); MK.text(p,g,yy,z,-.44,1.88,.12,O.get("num",""),(226,228,230),width=.88,bold=.012); MK.text(p,g,yy,z,-.17,1.78,.06,"newag",(226,228,230),width=.34)
    p.put(lens(p,m,.68,1.95,1.50,.44,.17,.85),(32,35,39),.15); lamp(p,m,1.02,1.66,.12)
    p.put(f&(ay<.74-.30*(1.26-z))&(z>.62)&(z<1.26),(20,21,23),.7)
    q=fl&poly(m,z,[(2.50,3.08),(2.34,3.10),(1.36,2.42),(1.42,2.02),(2.26,2.14),(2.46,2.5)]); p.put(q,(28,30,33),.2); p.put(fl&poly(m,z,[(2.42,3.0),(2.32,3.02),(1.46,2.40),(1.50,2.11),(2.20,2.22),(2.38,2.52)]),(54,63,71),.1)
    p.seam(fl&(np.abs(m-2.60)<.018)&(z>.72)&(z<3.4),.6); d=fl&rr(m,z,2.70,3.54,1.02,3.30,.05); p.seam(d&~rr(m,z,2.73,3.51,1.05,3.27,.04),.55); p.win(fl,m,2.90,3.26,2.44,3.05,.08,frame=.05,lit=False)
def paint(p):
    x=p.x; k=S["k"]; l=CAR[k]; m=l-x; z=p.z; f=p.flank; cab=S["cab"]; u=m if k==0 or cab else J[k]+m; U=np.where(p.y<0,u,XE-u); O.clear(); O.update(LIV_[LIV](p,m,U))
    near=lambda a,b: any(b>lo-.5 and a<hi+.5 for lo,hi in (((0,l),(XE-l,XE)) if cab else ((J[k],J[k+1]),(XE-J[k+1],XE-J[k]))))
    if cab: (face1 if T==1 else face2)(p,m)
    short=(6.4,19.5,22.4,35.4,38.3,51.3) if T==1 else (19.55,22.6,36.0)                # the small windows beside the joints
    for a,b in WIN:
        if not near(a,b): continue
        h=min(a,XE-b); e=any(abs(h-v)<.25 for v in short)
        if T==1: p.win(f,U,a-.02,b+.02,1.76 if e else 1.61,2.63,.10,frame=.06,fcol=(26,28,31),vent=.34 if e or 8<h<11 else 0)
        else: z0,z1=(1.77,2.78) if h<9.3 else (1.62,2.50) if e else (1.24,2.32); p.win(f,U,a+.03,b-.03,z0,z1,.11,frame=.05,fcol=(66,69,73),vent=.38 if h not in (7.95,14.30) else 0)
    for a,b in DOOR:
        if not near(a,b): continue
        q=f&(U>a)&(U<b)&(z>.58)&(z<2.98); c=(a+b)/2; p.put(q,O["door"],.35)
        for s,t in ((a+.14,c-.12),(c+.12,b-.14)):
            p.win(f,U,s,t,1.56,2.66,.10,frame=.035 if T==2 else .0)
        p.seam(f&((np.abs(U-a)<.02)|(np.abs(U-b)<.02)|(np.abs(U-c)<.02)|((np.abs(z-2.98)<.02)&(U>a)&(U<b)))&(z>.58)&(z<3.0),.5)
    O.get("after") and O["after"]()
    p.put(f&(z>.74)&(z<.82)&(noise(x,z,.09,11)>.76)&(m>5),(120,124,128) if T==1 else (190,200,214)); p.put((z>3.56)&(z<=3.76)&(m>(5.0 if cab else -9)),O["roof"] if T==1 else AZ,.6) if T==1 else None; p.put((z>3.70)&(z<=3.76)&(m>5.1),O["roof"],.6)
    p.weather(3.5,light=.04,dirt=.9)
BOG=5.5 if T==1 else 5.2
def cut(x,y,z):
    k=S["k"]; l=CAR[k]; cab=S["cab"]; lo=np.full(x.shape,.56)
    if cab: lo=np.where(l-x<2.5,.34,.56); lo=np.maximum(lo,np.interp(np.abs(x-l+BOG),[1.8,2.2],[1.0,.34]))
    lo=np.maximum(lo,np.interp(x,[1.5,1.9],[1.0,.34])); lo=np.maximum(lo,np.interp(l-x,[1.5,1.9],[1.0,.34])) if not cab else lo
    return z<lo
def ends(X,s):
    g=(112,118,124)
    box(min(X,X-s*.04),max(X,X-s*.04),-1.38,1.38,.62,3.40,(44,46,50),.8); box(min(X,X-s*.04),max(X,X-s*.04),-1.04,1.04,3.3,3.70,(44,46,50),.8)
    for k in range(4): a=X+s*(.01+(G-.04)/4*k); w=(G-.05)/4*.75; box(min(a,a+s*w),max(a,a+s*w),-1.24+.05*(k%2),1.24-.05*(k%2),.66,3.50-.05*(k%2),g if k%2==0 else (48,51,55),.9)
def roof(k):
    l=CAR[k]; cab=S["cab"]; z0=TOP-.02; R,L_=O["box"],O["lid"]; j0=J[k] if not(cab and k) else None
    box(G,l-5.2 if cab else l-G,-1.05,1.05,TOP-.10,TOP+.015,O["roof"],.6)
    for a,b,q in BOX:
        if k==N-1: a,b=XE-b,XE-a                                                      # the rear cab car is drawn with its cab in front
        else: a,b=a-J[k],b-J[k]
        if a<0 or b>l: continue
        x0,x1=l-b,l-a; c=L_ if q else tuple(min(255,int(v*1.22)) for v in R); trap(x0,x1,.88,z0,z0+.44,R if not q else tuple(int(v*.9) for v in L_),.20,.28,c)
        for u in np.arange(x0+.45,x1-.55,.55): box(u,u+.28,-.42,.42,z0+.435,z0+.452,tuple(int(v*.62) for v in R),.7)
        if b-a>3.5: [fan((x0+x1)/2+d,0,z0+.47,.62) for d in (-.9,.9)]
    for y in (-1.0,1.0): box(.4,l-(5.4 if cab else .4),y-.03,y+.03,z0+.01,z0+.09,tuple(int(v*.8) for v in O["roof"]),.6)
    up=k==N-2; low=k==1
    if up or low: pantograph(l-14.55 if up else l-1.45,1 if up else -1,z0+.02,WIRE if up else None,col=(112,62,52) if T==1 else (96,100,106))
    if not cab or True:                                                                # the high voltage line over the joints
        for X,e in ((G+.05,1),)+(() if cab else ((l-G-.05,-1),)):
            if (up or low) and ((e>0)==up) : continue
            for y in (-.34,.34): insulator(X+e*.25,y,z0,z0+.34); rod((X-e*.25,y,z0+.38),(X+e*1.0,y,z0+.38),.07,(112,62,48)); insulator(X+e*.9,y,z0,z0+.34)
def vehicle(k,tail=False):
    def f():
        l=CAR[k]; cab=k in(0,N-1); S.update(k=k,cab=cab,tail=tail); front=(lambda z:(l-nose(z)+.10,*D0)) if cab else (lambda z:(l-G,.03,8,0))
        rear=(lambda z:(G if z<TOP+.005 else l-float(np.interp(z,*BACK)),.03,8,0)) if cab else (lambda z:(G,.03,8,0))
        sec=SEC if cab else tuple(a[SEC[1]<=TOP+.005] for a in SEC); hull(sec,front,rear,paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(k); bogie(0,2.7,True)
        if cab: bogie(l-BOG,2.7); box(2.1,l-BOG-2.3,-1.24,1.24,.28,.60,(40,42,45),.8,.04); box(.4,l-1.6,-1.05,1.05,.60,1.0,(20,20,21))
        else:
            for s in (-1,1): prim("cyl",(l-1.35,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(l-1.35,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y"); prim("box",(l-.80,s*1.03,.56),(1.6,.16,.20),DARK,.8,bev=.04)
            prim("box",(l-.68,0,.55),(1.35,1.7,.3),(24,22,21),.9); box(2.1,l-2.1,-1.24,1.24,.28,.60,(40,42,45),.8,.04); box(.4,l-.4,-1.05,1.05,.60,1.0,(20,20,21))
        if cab:
            X=l; plough(X-.95,1,O["skirt"],(30,32,34),wt=1.12,wb=.98,top=.50,bottom=.17,lean=.08,depth=1.0,slope=.15)
            for s in (-1,1): [rod((skinx(X,.40,.9)+.005,s*.40,.74+.11*j),(skinx(X,.84 if T==1 else .58,.9)+.005,s*(.84 if T==1 else .58),.74+.11*j),.045,(72,75,79)) for j in range(5)]
            box(X-1.3,X-.35,-.17,.17,.86,1.08,(58,60,62),.5); box(X-.42,X-.02,-.30,.30,.74,1.18,(40,42,45) if T==1 else (128,131,134),.5,.06)
            if T==2: [box(X-.46,X-.30,s*.44-.10,s*.44+.10,.80,1.14,(206,208,208),.5,.02) for s in (-1,1)]; trap(l-5.1,l-3.8,.60,3.94,4.15,(120,125,130),.2,.15,(166,171,175)); [prim("cyl",(l-3.75,s*.50,4.06),(.26,.14,.14),(190,193,195),.35,axis="x") for s in (-1,1)]
    return f
if __name__=="__main__":
    L=CAR[0]; run([(vehicle(k,k==N-1),CAR[k],k==N-1) for k in range(N)],check=dict(side=(L/2,2.2,24.5),photos=[("left",(L+5.6,5.0,1.8),(L-3.2,.3,2.2),30),("right",(L+5.6,-5.0,1.8),(L-3.2,-.3,2.2),30),("front",(L+14,.6,1.9),(L-1,0,2.1),105),("roof",(L+13,13,16),(L/2+1,0,2),52)]))

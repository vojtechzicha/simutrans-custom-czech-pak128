# Newag Impuls: 45WE and 31WE (Koleje Dolnośląskie), Impuls 2 31WEbc (Koleje Śląskie).
# A unit turned round looks the same, so U = metres from the cab on the left end as its right side is seen; a cab car has x=0 at its
# joint and its cab at +x. Joints, doors, windows, roof boxes, the nose lines and the yellow wave after vagonWEB's side drawings
# 45WE-a, 31WE-v2-a and 31WEbc-a, as measured for the first drawings; faces, lamps, paint and roofs after "45WE-019", "45WE-024 Wroclaw Glowny",
# "31WE-005", "31WE-021", "31WE-022 Jelenia Gora", "31WEbc-001 Katowice", "31WEbc-017 Katowice" (Wikimedia Commons, see the yaml files).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *

NUM=FAM.split("/")[1]; T=2 if NUM=="31webc" else 1; G=.30
J={"45we":[0,21.5,37.45,53.35,69.25,90.8],"31we":[0,21.5,37.45,53.35,74.9],"31webc":[0,21.65,37.95,54.25,75.9]}[NUM]; XE=J[-1]; N=len(J)-1
CAR=[round(b-a,3) for a,b in zip(J[:-1],J[1:])]
mir=lambda q:[(XE-b,XE-a) for a,b in q]
END=[(6.4,7.6),(8.1,9.6),(10.0,11.5),(11.9,13.4),(13.8,15.2),(17.6,19.1),(19.5,20.7)]
if NUM=="45we":
    a=END+[(22.4,23.6),(24.1,25.4),(27.8,29.3),(29.7,31.2),(31.6,33.1),(33.5,35.0),(35.4,36.6)]; WIN=a+[(38.3,39.5),(39.9,41.4),(46.3,47.1),(49.4,50.9),(51.3,52.5)]+mir(a)
    DOOR=[(15.6,17.3),(25.8,27.5),(41.7,43.4),(47.4,49.1),(63.3,65.0),(73.5,75.2)]; BOX=[(4.9,6.7,0),(8.5,12.0,1),(12.1,16.3,0),(17.7,19.8,1),(27.8,32.0,0),(42.9,47.1,0),(58.8,63.0,0),(71.0,73.1,1),(74.5,78.7,0),(78.8,82.3,1),(84.1,85.9,0)]
elif NUM=="31we":
    a=END+[(22.4,23.6),(24.1,25.4),(27.9,29.3),(29.7,31.2),(33.5,35.0),(35.4,36.6)]; WIN=a+mir(a)
    DOOR=[(15.6,17.3),(25.8,27.5),(31.5,33.2),(41.7,43.4),(47.4,49.1),(57.6,59.3)]; BOX=[(4.9,6.7,0),(8.0,13.8,0),(14.0,16.5,1),(17.1,20.2,1),(27.8,32.0,0),(35.3,36.8,1),(38.1,39.6,1),(42.9,47.1,0),(54.7,57.8,1),(58.4,60.9,1),(61.1,66.9,0),(68.2,70.0,0)]
else:
    a=[(5.2,5.7),(6.2,7.3),(7.9,9.1),(11.6,12.7),(13.3,13.8),(14.5,15.4),(18.0,19.1),(19.7,20.8),(22.6,23.7),(24.3,25.4),(27.9,29.0),(29.6,30.1),(30.8,31.7),(34.3,35.4),(36.0,37.1)]; WIN=a+mir(a)
    DOOR=[(9.4,11.1),(15.9,17.6),(25.7,27.4),(32.2,33.9),(42.0,43.7),(48.5,50.2),(58.3,60.0),(64.8,66.5)]; BOX=[(4.6,6.3,1),(8.9,11.7,0),(11.9,16.1,1),(16.5,18.6,0),(19.5,20.6,1),(28.1,32.3,1),(33.4,35.5,0),(35.8,37.3,1),(38.6,40.1,1),(40.4,42.5,0),(43.6,47.8,1),(55.3,56.4,1),(57.3,59.4,0),(59.8,64.0,1),(64.2,67.0,0),(69.6,71.3,1)]
WAVE=dict(a45=[[0.7,0.7,0.7,0.7,1.1,1.29,1.48,1.66,1.7,1.7,1.7,1.6,1.6,1.44,1.34,1.24,1.18,1.1,1.02,0.93,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.9,1,1.1,1.1,1.22,1.32,1.42,1.52,1.62,1.73,1.84,1.96,2.03,2.09,2.16,2.3,2.35,2.4,2.44,2.51,2.57,2.61,2.64,2.67,2.7,2.66,2.61,2.56,2.51,2.46,2.4,2.34,2.3,2.16,2.02,1.88,1.77,1.63,1.49,1.36,1.27,1.18,1.1,1.02,1,1,1,1,1.06,1.1,1.18,1.28,1.38,1.48,1.6,1.75,2,2.12,2.25,2.38,2.5,2.6,2.7,2.7,2.7,2.7,2.64,2.54,2.42,2.3,2.17,2.05,1.85,1.6,1.52,1.4,1.32,1.22,1.12,1.09,1.02,1,1,1,1,1.07,1.15,1.23,1.3,1.44,1.58,1.72,1.83,1.97,2.11,2.24,2.32,2.38,2.43,2.49,2.54,2.59,2.64,2.69,2.68,2.65,2.62,2.6,2.53,2.47,2.4,2.38,2.31,2.19,2.12,2.05,2,1.89,1.78,1.67,1.56,1.46,1.36,1.26,1.17,1.08,1,0.92,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.98,1.07,1.15,1.2,1.3,1.4,1.5,1.6,1.7,1.7,1.7,1.7,1.55,1.36,1.18,0.9,0.7,0.7,0.7]],a31=[[0.7,0.7,0.7,0.7,1.1,1.29,1.48,1.66,1.7,1.7,1.7,1.6,1.6,1.44,1.34,1.24,1.18,1.1,1.02,0.93,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.9,1.02,1.06,1.1,1.22,1.32,1.42,1.52,1.62,1.73,1.84,1.96,2.03,2.09,2.16,2.3,2.35,2.4,2.44,2.51,2.57,2.61,2.64,2.67,2.7,2.7,2.7,2.7,2.7,2.65,2.56,2.47,2.4,2.26,2.12,1.98,1.86,1.76,1.66,1.56,1.44,1.31,1.17,1.03,0.98,0.95,0.91,0.9,0.9,0.9,0.93,0.96,0.99,1.08,1.22,1.36,1.5,1.6,1.7,1.8,1.9,2.04,2.18,2.32,2.42,2.51,2.59,2.68,2.7,2.7,2.7,2.7,2.69,2.66,2.62,2.6,2.55,2.48,2.41,2.39,2.32,2.2,2.13,2.07,2,1.77,1.6,1.6,1.58,1.48,1.38,1.28,1.2,1.09,1.05,1,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.9,0.97,1.05,1.13,1.2,1.28,1.38,1.48,1.6,1.7,1.7,1.7,1.7,1.59,1.4,1.21,0.9,0.7,0.7,0.7]])["a45" if NUM=="45we" else "a31"]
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
def kd(p,m):
    """KD and the red swoosh, read from the left on both sides"""
    for s in (1,-1):
        q=p.side(s)&(m>3.8)&(m<6.25); r=(m-3.82) if s>0 else (6.22-m); h=p.z-2.42; a=np.abs(h)
        k=(a<.46)&((r>0)&(r<.20)|(r>.18)&(r<.74)&(np.abs(a-.05-(r-.2)*.82)<.125)); e=(r-1.10)
        d=(a<.46)&(r>.90)&(r<1.12)|(e>0)&((e/.58)**2+(h/.46)**2<1)&~((e/.36)**2+(h/.28)**2<1); p.put(q&(k|d),INK)
        c=((r-1.72)/.66)**2+(h/.46)**2; p.put(q&(r>1.84)&(c<1)&(c>.55),(206,44,52)); p.put(q&(r>1.84)&(r<2.15)&(np.abs(h-.02)<.05),(206,44,52))
def dolno(p,m,U):                                                  # Koleje Dolnośląskie: white over a yellow wave with a black edge
    z=p.z; f=p.flank; cab=S["cab"]; w=np.interp(U,.5*np.arange(len(WAVE[0])),WAVE[0]); w=np.where(cab&(m<4.0),np.interp(m,[1.75,2.4,3.0,3.5,4.0],[.34,.88,1.30,1.55,1.68]),w)
    p.put(z>0,WHITE); side=f|(m>2.2) if cab else z>0; p.put(side&(z<w-.10)&(m>(1.9 if cab else -9)),KDY); p.put(side&(np.abs(z-w-.02)<.085)&(m>(1.7 if cab else -9)),INK); p.put((z<.66)&(m>(2.6 if cab else -9)),(52,54,57))
    if cab: kd(p,m); p.word(f,m,2.95,3.45,.98,1.34,(60,54,40),size=.09)
    for a,b in ((8.0,10.6),(XE-10.6,XE-8.0)) if cab else ((J[S["k"]]+5.2,J[S["k"]]+7.9),): p.word(f,U,a,b,3.02,3.16,(120,126,134),size=.09,much=.45)
    return dict(door=(31,33,36),dglass=True,roof=(60,63,67),box=(66,69,73),lid=(138,143,147),hood=WHITE,chin=WHITE,skirt=(38,40,43),panel=WHITE)
def silesia(p,m,U):                                                 # Koleje Śląskie: azure nose, roof edge and sill, white body, black band, yellow doors in azure
    z=p.z; f=p.flank; cab=S["cab"]; p.put(z>0,WHITE); p.put(z>3.33,AZ); p.put((z<1.12)&(z>.78),AZ); p.put(z<=.78,(50,53,57)); p.put(f&(z>1.50)&(z<2.86)&(m>(5.05 if cab else -9)),(33,36,40),.28)
    for a,b in DOOR: p.put(f&(U>a-.16)&(U<b+.16)&(z>.60)&(z<3.34),AZ)
    if cab:
        for c,k in ((4.05,(240,190,36)),(4.36,(74,166,84)),(4.67,(26,104,184))): p.put(f&(np.abs(m-c-(z-2.1)*.20)<.115)&(z>1.38+.30*(c-4.05))&(z<2.90-.10*(c-4.05)),k)
        p.word(f,m,6.3,8.3,1.20,1.36,(84,94,106),size=.08)
    return dict(door=YD,dglass=False,roof=(150,156,162),box=(150,156,161),lid=(198,203,206),hood=AZ,chin=AZ,skirt=(38,40,43),panel=AZ)
LIV_=dict(bilozluta=dolno,bilomodra=silesia); O={}
def face1(p,m):
    z,ay,yy=p.z,p.ay,p.y; fl=p.flank; f=(p.nx>.05)&(m<4.4); p.put((m<1.75)&(z<3.6),WHITE); p.put((z>3.70)&(m<5.3),WHITE)
    hw=np.interp(z,[1.70,1.78,1.95,2.2,2.6,3.1,3.45,3.66],[.30,.50,.66,.79,.92,1.01,1.05,1.20]); g=(f|(m<3.1)&(z>3.3))&(z>1.72)&(z<3.66)&(ay<hw); p.put(g,(26,28,31),.22)
    p.put((z>3.56-.02*np.clip(m-2.4,0,3))&(z<3.74)&(m<4.6),(28,30,33))                                                       # the black brow under the white cap
    i=g&(ay<hw-.09)&(z>2.16)&(z<3.34); p.glass(i,False,(66,78,88)); p.put(i&(z>2.86)&(z<3.22),(108,120,128),.3); p.put(i&(np.abs(yy-.15+(z-2.2)*-.45)<.028)&(z<2.95),(14,14,16)); p.put(g&(z>3.40)&(z<3.56)&(ay<.52)&(noise(yy,z,.06,3)>.45),(232,150,60)); p.word(g,yy,-.34,.34,1.94,2.07,(226,228,230),size=.05,much=.4)
    p.put((z>3.80)&(z<4.0)&(ay<.40-.5*(z-3.8))&(m<3.3),(34,37,41),.2); p.put((z>3.86)&(z<3.95)&(ay<.10)&(m<3.3),(214,218,220))
    p.put(lens(p,m,.56,1.98,1.52,.44,.155,.75),(32,35,39),.15); lamp(p,m,.98,1.67,.105)
    b=f&(ay<1.0-.28*(1.34-z))&(z>.62)&(z<1.34); p.put(b,(20,21,23),.7); p.word(f,yy,-.36,.06,1.44,1.62,INK,size=.06,much=.35); p.word(f,yy,.10,.34,1.46,1.62,(206,44,52),size=.06,much=.4); p.put(f&(np.abs(ay-.56)<.05)&(np.abs(z-1.70)<.05),(40,42,45))
    q=fl&(m<3.50)&(z>1.98)&(z<3.16)&(m>1.78+1.02*np.clip((z-1.98)/1.18,0,1)**1.35); p.put(q,(28,30,33),.2); q=fl&(m<3.08)&(z>2.06)&(z<3.06)&(m>1.94+1.0*np.clip((z-1.98)/1.18,0,1)**1.35); p.put(q,(54,63,71),.1)
    p.seam(fl&(np.abs(m-3.18)<.018)&(z>.6),.6); p.word(fl,m,1.9,2.5,1.72,1.84,(70,74,80),size=.07)
def face2(p,m):
    z,ay,yy=p.z,p.ay,p.y; fl=p.flank; f=(p.nx>.05)&(m<4.4); e=pchip([.34,.7,1.0,1.4,1.8,2.2,2.6,3.0,3.33],[3.9,3.4,2.72,2.18,1.98,2.06,2.34,2.55,2.66],np.clip(z,.34,3.33)); p.put((m<e)|(z>3.33)&(m<5.2),AZ)
    hw=np.interp(z,[1.62,1.72,1.9,2.2,2.7,3.2,3.7,4.0],[.34,.56,.70,.84,.96,1.03,1.02,.84]); g=(f|(z>3.5)&(m<4.0))&(z>1.62)&(ay<hw); p.put(g,(26,28,31),.22); i=g&(ay<hw-.09)&(z>2.12)&(z<3.22); p.glass(i,False,(66,78,88)); p.put(i&(z>2.84)&(z<3.12),(104,116,124),.3); p.put(i&(np.abs(yy-.10+(z-2.2)*-.45)<.028)&(z<2.85),(14,14,16))
    p.put(g&(z>3.34)&(z<3.52)&(ay<.52),(44,40,34)); p.put(g&(z>3.36)&(z<3.50)&(ay<.48)&(noise(yy,z,.06,3)>.45),(240,160,50)); D=np.hypot(ay,(z-3.74)*1.5); p.put(g&(D<.13),W2 if S["tail"] else W1,.08); p.word(g,yy,-.36,.36,1.84,1.97,(226,228,230),size=.05,much=.4)
    p.put(lens(p,m,.68,1.95,1.50,.44,.17,.85),(32,35,39),.15); lamp(p,m,1.02,1.66,.12)
    p.put(f&(ay<.74-.30*(1.26-z))&(z>.62)&(z<1.26),(20,21,23),.7)
    q=fl&(m<2.58)&(z>1.94)&(z<3.14)&(m>1.34+.86*np.clip((z-1.94)/1.2,0,1)**1.3); p.put(q,(28,30,33),.2); q=fl&(m<2.48)&(z>2.04)&(z<3.04)&(m>1.50+.84*np.clip((z-1.94)/1.2,0,1)**1.3); p.put(q,(54,63,71),.1)
    d=fl&rr(m,z,2.66,3.42,.80,3.08,.06); p.seam(d&~rr(m,z,2.70,3.38,.84,3.04,.05),.55); p.win(fl,m,2.84,3.24,2.14,2.86,.06,frame=.05,lit=False)
def paint(p):
    x=p.x; k=S["k"]; l=CAR[k]; m=l-x; z=p.z; f=p.flank; cab=S["cab"]; u=m if k==0 or cab else J[k]+m; U=np.where(p.y<0,u,XE-u); O.clear(); O.update(LIV_[LIV](p,m,U))
    near=lambda a,b: any(b>lo-.5 and a<hi+.5 for lo,hi in (((0,l),(XE-l,XE)) if cab else ((J[k],J[k+1]),(XE-J[k+1],XE-J[k]))))
    if cab: (face1 if T==1 else face2)(p,m)
    for a,b in WIN:
        if near(a,b): p.win(f,U,a+(.05 if T==1 else .03),b-(.05 if T==1 else .03),1.82 if T==1 else 1.66,2.62 if T==1 else 2.72,.11,frame=.10 if T==1 else .04,fcol=(26,28,31),vent=.26 if b-a>1 else 0)
    for a,b in DOOR:
        if not near(a,b): continue
        q=f&(U>a)&(U<b)&(z>.58)&(z<2.98); c=(a+b)/2; p.put(q,O["door"],.35)
        for s,t in ((a+.14,c-.12),(c+.12,b-.14)):
            p.win(f,U,s,t,1.56,2.66,.10,frame=.035 if T==2 else .0)
            if T==1: p.word(f,U,s,t,.84,1.34,(150,154,158),size=.10,much=.55)
        p.seam(f&((np.abs(U-a)<.02)|(np.abs(U-b)<.02)|(np.abs(U-c)<.02)|((np.abs(z-2.98)<.02)&(U>a)&(U<b)))&(z>.58)&(z<3.0),.5)
    p.put(f&(z>.94)&(z<1.02)&(noise(x,z,.09,11)>.76)&(m>5),(120,124,128)); p.put((z>3.56)&(z<=3.76)&(m>(5.0 if cab else -9)),O["roof"] if T==1 else AZ,.6) if T==1 else None; p.put((z>3.70)&(z<=3.76)&(m>5.1),O["roof"],.6)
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

"""Pragoimex EVO1 (also EVO1/o with doors on both sides, coupled back to back) and EVO2: the upright box that followed the Vario; and its forerunner, the
Vario LF2/2 IN of Plzeň with a cab and doors at both ends. Measured on photographs, measure/evo1.py, evo2.py and lf22in.py (Commons): "EVO 1 Olomouc", "Olomouc, EVO 1 č. 214 and EVO 1o č. 121", "Olomouc, EVO 1 č. 215 - Selfie Made King by MrDheo", "Litvínov tram EVO2", "Most tram 2022 3", "Plzeň, tramvaj VarioLF2 2 IN (02)", "Vario LF (2-2) In 366 Plzeň".
The rear of an EVO has the shape of the front, its display and its wiper too."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); E2=N=="evo2"; IN=N=="variolf2_2in"; BACK=N.endswith("_o"); G0=.50
if E2: B,HW,ROOF=21.65,1.28,3.40; J=(12.2,); BOG=(4.2,10.3,18.3); DR=[(1.95,2.85),(6.52,8.05),(14.78,16.33),(19.78,21.20)]; SEAM=[1.73,2.94,4.69,6.41,8.15,9.91,14.70,16.45,17.96,19.62]; GAP=0
elif IN: B,HW,ROOF=22.6,1.24,3.60; J=(11.3,); BOG=(3.8,11.3,18.8); DR=[(1.56,2.50),(6.92,8.38),(14.22,15.68),(20.10,21.04)]; SEAM=[1.42,4.10,5.56,9.5,13.1,17.04,18.5,21.18]; GAP=0
else: B,HW,ROOF=15.1,1.24,3.30; J=(); BOG=(4.35,10.75); DR=[(2.24,3.06),(5.49,6.89),(11.87,13.31)]; SEAM=[1.73,3.20,4.30,5.44,6.92,8.07,9.60,10.70,11.77,13.37]; GAP=.92
CUTS=(0,*(G0+j for j in J),B+2*G0); DL=list(DR) if BACK or IN else []
BT,WT,R0,R1=(1.26,2.74,.59,.74) if not IN else (1.40,2.90,.73,.91)                                                  # belt, window top, the red line over the skirt
SEC=polysec([(HW-.05,.20),(HW-.01,.45),(HW,.80),(HW,2.70),(HW-.02,2.90),(HW-.07,3.06),(HW-.17,ROOF-.12),(HW-.36,ROOF-.02),(.45,ROOF),(0,ROOF)] if not IN else [(HW-.05,.20),(HW-.01,.45),(HW,.80),(HW,2.86),(HW-.03,3.02),(HW-.12,3.24),(HW-.28,3.43),(HW-.50,3.55),(.45,ROOF-.01),(0,ROOF)])
NZ=[.20,.30,.55,.72,1.05,1.30,1.45,2.90,3.05,3.18,ROOF-.05,ROOF+.001]; NM=[.14,.06,.01,.0,.0,.03,.05,.20,.24,.34,.62,1.3]
if IN: NZ=[.20,.30,.55,.70,1.05,1.42,2.90,3.05,3.25,3.45,3.55,ROOF+.001]; NM=[.14,.06,.01,.0,.0,.06,.24,.27,.36,.58,.85,1.6]
def belt(mm): return np.interp(mm,[5.50,5.62,16.98,17.10],[BT,1.09,1.09,BT]) if IN else np.full_like(mm,BT)      # the windows of the IN reach lower over its low floor
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.20),ROOF)]))[0]),1.05,2.5,.07)
def opening(mm): return np.minimum.reduce([np.abs(mm-b) for b in BOG])      # the skirt is open at the bogies, a cover hangs before them
Z0=.20 if not E2 else .27                                                  # the foot of the skirt; the EVO2 has hatches at its bogies instead of openings
def cut(m,y,z): q=opening(m-G0); return (z<Z0)|(z<.56)&(q<GAP-.10*np.clip((.56-z)/.3,0,1))
DT=2.66 if not IN else 2.82                                                # the top of the doors
S=dict(door=(214,217,219),pod=None,mask=(150,157,164),led=(70,230,130),cover=(36,42,122),boxes=(104,108,112),pan=(198,140,34),bellow=(140,140,136),mouth=True,face=(26,28,31),ac=None,lower=(224,140,40))
def body(livery,turned):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; ne=np.minimum(mm,B-mm); o=dict(S); o.update(livery(p,mm,ne) or {})
        for s,D in ((p.side(-1),DR),(p.side(1),DL)):
            bb=belt(mm); p.put(s&(z>bb)&(z<WT)&(ne>.5),(24,26,29),.3); e1=B-1.73 if not E2 else B-.38                  # the EVO2 has windows up to its rear corner
            st=sorted(x for x in [x for d in D for x in d]+[x for x in SEAM if not any(a-.35<x<c+.35 for a,c in D)]+[x for j in J for x in (j-.42,j+.42)]+[1.73,e1] if 1.73<=x<=e1)
            for a,c in zip(st,st[1:]):
                if c-a<.4 or any(a>=d[0]-.01 and c<=d[1]+.01 for d in D) or any(abs((a+c)/2-j)<.42 for j in J): continue
                p.glass(s&rr(mm,z,a+.06,c-.06,float(belt(np.array([(a+c)/2]))[0])+.06,WT-.07,.03),True); p.put(s&(mm>a+.06)&(mm<c-.06)&(np.abs(z-2.30)<.014),(46,50,54))
            for a,c in D:
                n=1 if c-a<1.05 else 2; w=(c-a)/n; p.put(s&(mm>a-.06)&(mm<c+.06)&(z>.33)&(z<WT),(22,24,27)); p.put(s&(mm>a)&(mm<c)&(z>.35)&(z<DT),o["door"],.35)
                for j in range(n): p.win(s,mm,a+j*w+.10,a+(j+1)*w-.10,.56,DT-.16,.04,frame=0,lit=True)
                n==2 and p.put(s&(np.abs(mm-(a+c)/2)<.022)&(z>.35)&(z<DT),(22,24,26))
            for b in (BOG if E2 else ()): p.seam(s&(np.abs(mm-b)<1.0)&(np.abs(z-.60)<.014)|s&(np.abs(np.abs(mm-b)-1.0)<.014)&(z<.60),.80)
            for x in SEAM: p.seam(s&(np.abs(mm-x)<.014)&((z>R1)&(z<BT)|(z>WT)&(z<ROOF-.05)),.82)
        for e in (1,-1): (face_in if IN else face)(p,mm,o,e,turned)
        for j in J: p.put((np.abs(mm-j)<.37)&(z>.30),o["bellow"])
        p.weather(2.95,dirt=.7,light=.10,ends=(1.3,CUTS[-1]-1.3))
    return paint
def face_in(p,mm,o,e,turned):
    """the face of the 2/2 IN: one black panel from the bumper up into the windscreen, three lamps one above the other"""
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.42)&(d<1.2); s=d<1.42; G=(58,68,76); w=.67+.09*np.clip((z-.70)/.7,0,1)
    q=s&(z>BT)&(z<WT)&(ay>.74); p.put(q,(24,26,29),.3); p.glass(s&(ay>.90)&(d<1.34)&(z>BT+.07)&(z<WT-.10),False,G); p.put(g&(ay<w+.02)&(z>.68+.10*np.clip((ay-w+.16)/.16,0,1)**2)&(z<WT),o["mask"],.3)
    i=g&rr(yy,z,-.74,.74,1.46,WT-.04,.08); p.glass(i,False,G); p.put(i&(z>2.50),(36,42,48),.3); p.put(i&(z<1.85)&(ay<.55),(96,106,110),.3); led(p,i,yy,z,-.56,.56,2.56,2.82,bg=(24,27,29),col=o["led"]); p.put(i&(np.abs(yy-.05-(z-1.42)*.55)<.020)&(z<2.20),(14,14,16))
    lk=g&(d<.8)
    for lz,c in ((1.15,(170,34,32)),(1.03,(206,208,202)),(.91,(238,238,230))): p.put(lk&(np.hypot(ay-.62,z-lz)<.055),c,.2)
    lz=.91 if e>0 else 1.15; light(p,e,lk,np.hypot(ay-.62,z-lz),.075); tcorner(p,e,e,d+G0,lz,.50,1.12)
def face(p,mm,o,e,turned):
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.42)&(d<1.2); s=d<1.5; G=(58,68,76); hw=.84 if not E2 else .88; cab=e>0 or not E2
    bl=BT+.10*np.clip((1.73-d)/1.2,0,1); q=s&(z>bl)&(z<WT-.02); cab and p.put(q&(ay>.80),(24,26,29),.3); cab and p.glass(s&(ay>.93)&(d<1.62)&(z>bl+.05)&(z<WT-.10),False,G)      # the driver's side windows, whose lower edge climbs to the windscreen
    if o["pod"] is not None: p.put(s&(d<.34)&(z>.67)&(z<bl),o["pod"])
    k=g&(ay<.74+.10*np.clip((z-.80)/.42,0,1)-.16*np.clip((.98-z)/.2,0,1)**2)&(z>.80)&(z<1.36); p.put(k,o["mask"],.3); o.get("wide") and p.put(s&(d<.40)&(p.nx*e>.25)&(ay<1.06)&(z>.68)&(z<1.38),o["mask"],.3)      # the lamps stand in the black panel
    o["mouth"] and p.put(g&rr(yy,z,-.88,.88,.31,.66,.16),(22,23,25),.8); o.get("bumper") and p.put(g&rr(yy,z,-.95,.95,.31,.66,.14),o["bumper"])
    p.put(g&rr(yy,z,-hw-.05,hw+.05,1.34,2.94,.10),o["face"],.3); i=g&rr(yy,z,-hw+.02,hw-.02,1.42,2.88,.08); p.glass(i,not cab,G if cab else (77,77,77)); p.put(i&(z>2.50),(40,46,52),.3) if cab else None; cab and p.put(i&(z<1.80)&(ay<.60),(104,114,118) if e>0 else (66,74,80),.3)
    if cab: led(p,i,yy,z,-.60,.60,2.56,2.86,bg=(24,27,29),col=o["led"]); p.put(i&(np.abs(yy+.02-(z-1.36)*.62)<.020)&(z<2.25),(14,14,16))
    ly,lz=(.88,1.08) if cab else (.80,1.08); lk=g|(s&(d<.55)); a=e if not turned else -e
    for dz,c in ((0,(236,236,226) if a>0 else (150,40,36)),(-.20,o["lower"] if a>0 else (150,40,36))): p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.075),(60,63,66)); p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.056),c,.2)
    if BACK and e<0: return
    light(p,a,lk&(p.nx*e>.2),np.hypot(ay-ly,z-lz),.085); tcorner(p,a,e,d+G0,lz,.66,1.18)
# ---------------------------------------------------------------- the liveries
def sweep(p,ne,top,x0,x1,lo=.20,k=1.4):
    """the line that runs along the skirt and falls to the bumper between x0 and x1 metres from the end"""
    return np.where(ne>x0,top,top-(top-lo)*np.clip((x0-ne)/(x0-x1),0,1)**k)
def dpmo(p,mm,ne):
    RD,NV,WH,GY=(200,28,38),(36,42,122),(216,218,220),(156,163,170); z=p.z; p.put(z>0,WH); p.put(z>3.18,GY); p.put((z>3.00)&(z<=3.20),RD)
    c=(p.ay<1.0)&(ne<1.0); p.put(c&(z>2.70),GY); r=np.hypot(np.clip(.92-ne,0,9)*.9,np.clip(z-2.66,0,9)); q=p.flank&(ne<.92)&(z>2.70); p.put(q,GY); p.put(q&(r<.53),RD); p.put(q&(r<.34),WH)
    l=sweep(p,ne,.75,1.15,.30); p.put(z<l,RD); l=sweep(p,ne,.58,1.05,.48); p.put(z<l,NV); p.put((np.abs(p.nx)>.5)&(z<.70),WH)
    f=p.flank&(mm<1.72)&(mm>.72); h=noise(mm*1.,z*0,.075,5); p.put(f&(z>.74)&(z<.88+.22*np.clip(h-.35,0,1)*2*(mm>.95)),RD)                              # the skyline of Olomouc
    for s,L in ((p.side(1),[(7.1,8.0)] if not BACK else [(4.2,4.95),(8.75,9.55)]),(p.side(-1),[(4.2,4.95),(8.75,9.55)])): [p.word(s,mm,a,b,.93,1.07,RD,size=.07) for a,b in L]
    p.word(p.nx>.5,p.y,-.30,.30,.92,1.03,(226,228,230),size=.06); return dict(pod=RD)
def hood(p,ne,band,front,inner=None,r0=.34,r1=.68,x=.95):
    """the coloured roof band of a side, which turns down round its front end to the corner of the windscreen; beyond it the front colour"""
    z=p.z; c=(p.ay<1.0)&(ne<1.0)&(z>WT-.06); p.put(c,front); r=np.hypot(np.clip(x-ne,0,9)*.95,np.clip(z-WT+.04,0,9)); q=p.flank&(ne<x)&(z>WT-.04); p.put(q,front); p.put(q&(r<r1),band); inner is not None and p.put(q&(r<r0),inner)
def most(p,mm,ne):
    YE,RD=(232,198,26),(196,28,32); z=p.z; p.put(z>0,YE)
    if not E2: p.put(z>BT,RD); p.put(z<.80,RD); return dict(door=YE,mask=(26,28,31),wide=True,led=(236,150,60),cover=RD,mouth=False,lower=(226,226,216))
    p.put(z>3.03,RD); f=mm<1.0; hood(p,np.where(f,mm,9.),RD,(28,30,34),YE); p.put(z<np.where(ne<.34,.67,.78),RD); return dict(door=YE,mask=(26,28,31),pod=YE,led=(90,230,150),pan=(64,68,72),cover=RD,mouth=False,lower=(226,226,216),boxes=(70,73,78),ac=(206,209,211))
def drak(p,mm,ne):
    WH,RD=(220,222,223),(200,26,34); z=p.z; p.put(z>0,WH); p.put((z>3.03)&(z<3.37),RD); p.put(z>=3.37,(168,172,175)); hood(p,np.where(mm<1.0,mm,9.),RD,WH,WH); j=J[0]; f=p.flank
    p.put(f&(mm<j)&(z<np.where(mm>1.15,.62,.62-.5*np.clip((1.15-mm)/.35,0,1)**.7))&(mm>.8),RD)                                            # the skirt begins behind the white corner of the bumper
    p.put(f&(mm<j)&(mm>j-.80),RD); p.put(f&(mm<j-.5)&(mm>j-2.4)&(z<BT)&(((j-.80-mm)/1.5)**2+((z-.62)/.64)**2>1)&(mm>j-.80-1.5),WH); p.put(f&(mm<=j-.80)&(mm>j-2.3)&(z<BT)&(z<.62+.64*(1-np.sqrt(np.clip(1-((mm-(j-2.3))/1.5)**2,0,1)))),RD)      # the red grows out of the skirt up to the bellows
    p.put(f&(mm>j)&(mm<j+.72-.62*np.clip((1.0-z)/.75,0,1)**1.6)&(z<3.37),RD); p.put(f&(mm>j+2.2-.35*np.clip((.62-z)/.35,0,1))&(z<.62),RD); p.put((ne<.5)&(mm>j)&(z<.62),RD)
    p.word(p.nx>.5,p.y,-.24,.24,.86,.99,RD,size=.06); return dict(door=(208,211,213),mask=(212,215,216),pod=RD,led=(90,230,130),mouth=False,bumper=RD,lower=(226,226,216),boxes=(70,73,78),ac=(206,209,211),bellow=(150,146,138))
def pmdp(p,mm,ne):
    YE,GY,WH=(230,178,18),(92,100,107),(222,224,222); z=p.z; p.put(z>0,YE); p.put(z>3.25,WH); p.put((z>WT-.02)&(z<2.98),GY); f=np.where(mm<1.15,mm,9.); c=(p.ay<1.05)&(f<1.15)&(z>WT-.06); p.put(c,WH); q=p.flank&(f<1.15)&(z>WT-.04); r=np.hypot(np.clip(1.15-f,0,9)*.95,np.clip(z-WT+.04,0,9)); p.put(q,WH); p.put(q&(r<.55),YE); p.put(q&(r<.27),GY)
    p.put((p.nx>.3)&(p.ay<.86)&(z>2.90)&(z<3.20),YE); p.put((z<1.08)&(z>.86)&(ne>.3),WH); p.put((z<.34)&(mm>1.73),GY); p.word(p.nx>.5,p.y,-.20,.20,.84,.98,YE,size=.06); return dict(door=YE,mask=(26,28,31),pod=WH,led=(170,210,70),mouth=False,lower=(226,226,216),boxes=(120,124,128),ac=(206,209,211),bellow=(150,150,146))
def plzen_in(p,mm,ne):
    YE,GY,WH=(232,178,18),(88,96,104),(222,224,222); z=p.z; p.put(z>0,YE); p.put((z>3.50)&(ne>1.6)&(p.ay<.66),(150,152,148)); h=(mm<5.56)|(mm>17.04); p.put(h&(z>1.08)&(z<=BT),GY); p.put((z>.73)&(z<.91)&((p.ay>.70)|(ne>.3)),WH); return dict(door=YE,mask=(24,26,29),led=(170,210,70),mouth=False,boxes=(150,152,150),bellow=(150,150,146))
LIV_={"dpmobilomodrocervena":dpmo,"mostzlutocervena":most,"dpmbbilocervena":drak,"pmdpzlutosedobila":plzen_in if IN else pmdp}
# ---------------------------------------------------------------- roof, ends and covers
BOX=[(5.0,6.3,.27),(6.35,7.5,.33),(7.55,9.7,.30),(9.75,11.05,.36),(11.1,13.9,.20)] if not (E2 or IN) else [(4.7+.97*i,5.60+.97*i,(.24,.28)[i%2]) for i in range(7)]+[(13.3,14.3,.26),(14.4,15.7,.24)] if not IN else []
def roof(o):
    def f(k,at,on):
        q=ROOF-.06; bx=o["boxes"]; k==0 and pantograph(at(G0+(3.6 if not E2 else 3.3)),1,ROOF-(.02 if not IN else .10),TWIRE,col=o["pan"],w=.72,reach=1.35)
        if k==0 and o["ac"]: trap(at(G0+2.25),at(G0+.95),.74,q,q+.15,o["ac"],.14,.10); [box(at(G0+2.05-.55*i),at(G0+1.70-.55*i),s*.36-.17,s*.36+.17,q+.13,q+.162,(96,100,104),.8) for i in (0,1) for s in (-1,1)]      # the air conditioner of the cab
        for i,(a,b,h) in enumerate(BOX):
            if on(G0+(a+b)/2): trap(at(G0+b),at(G0+a),.66,q,q+h+.05,bx if i%2 else tuple(int(v*.9) for v in bx),.04,.04); [box(at(G0+b)+.14+.13*j,at(G0+b)+.19+.13*j,-.56,.56,q+h+.03,q+h+.062,tuple(int(v*.70) for v in bx),.8) for j in range(3)]
        if E2 and on(G0+16.2): prim("cyl",(at(G0+16.3),.2,q+.14),(.44,.44,.20),(214,217,219),.4)                                 # the dome of the antenna
        for b in BOG:
            if GAP and on(G0+b): [box(at(G0+b+.84),at(G0+b-.84),s*(HW-.06)-.05,s*(HW-.06)+.05,.14,.47,o["cover"],.45,.05) for s in (-1,1)]
    return f
def below(k,at,on):
    if not BACK and not E2 and not IN: coupler(at(G0+.25),1,.48,.5)
    if not J: coupler(at(CUTS[-1]-G0-.10*(not BACK)),-1,.48,.9 if BACK else .5)
    for e,m in ((1,G0+.70),(-1,CUTS[-1]-G0-.70)):
        if (e>0 and k==0) or (e<0 and k==len(CUTS)-2 and (BACK or IN)):
            for s in (-1,1): box(at(m-e*.45)-.07,at(m-e*.45)+.07,s*(HW+.10)-.12,s*(HW+.10)+.12,1.98,2.40,(24,25,27),.5,.03); rod((at(m),s*(HW-.06),2.84),(at(m-e*.45),s*(HW+.10),2.40),.022,(30,31,33))
def spec(turned=False):
    lv=LIV_[LIV]; o=dict(S)
    class P_:                                                              # asks the livery for its settings without a body
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(lv(P_(),np.full(1,5.),np.full(1,1.)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,paint=body(lv,turned),bogies=[(G0+b,1.90,.66) for b in BOG],roof=roof(o),below=below,cut=cut,gap=.37 if E2 else .31,bellow=(1.10,.30,3.12),bellowcol=o["bellow"])
if __name__=="__main__":
    R_=rows(spec())
    if BACK: (mk,L,_),=rows(spec(True)); R_.append((mk,L,True))
    go(R_)

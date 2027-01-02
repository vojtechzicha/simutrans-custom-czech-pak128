"""Pragoimex EVO1 (also EVO1/o with doors on both sides, coupled back to back) and EVO2: the upright box that followed the Vario.
Measured on photographs, measure/evo1.py and evo2.py (Commons): "EVO 1 Olomouc", "Olomouc, EVO 1 č. 214 and EVO 1o č. 121", "Olomouc, EVO 1 č. 215 - Selfie Made King by MrDheo", "Litvínov tram EVO2".
The rear of an EVO has the shape of the front, its display and its wiper too."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OP,N=FAM.split("/"); E2=N=="evo2"; BACK=N.endswith("_o"); G0=.50
if E2: B,HW,ROOF=21.65,1.28,3.40; J=(11.7,); BOG=(4.35,10.0,17.6); DR=[(1.62,2.48),(6.35,7.70),(13.45,14.80),(19.35,20.55)]; SEAM=[1.55,2.9,4.1,5.1,9.0,10.3,15.9,17.2,18.4]; GAP=.92
else: B,HW,ROOF=15.1,1.24,3.30; J=(); BOG=(4.35,10.75); DR=[(2.24,3.06),(5.49,6.89),(11.87,13.31)]; SEAM=[1.73,3.20,4.30,5.44,6.92,8.07,9.60,10.70,11.77,13.37]; GAP=.92
CUTS=(0,*(G0+j for j in J),B+2*G0); DL=list(DR) if BACK else []
BT,WT,R0,R1=1.26,2.74,.59,.74                                                  # belt, window top, the red line over the skirt
SEC=polysec([(HW-.05,.20),(HW-.01,.45),(HW,.80),(HW,2.70),(HW-.02,2.90),(HW-.07,3.06),(HW-.17,ROOF-.12),(HW-.36,ROOF-.02),(.45,ROOF),(0,ROOF)])
NZ=[.20,.30,.55,.72,1.05,1.30,1.45,2.90,3.05,3.18,ROOF-.05,ROOF+.001]; NM=[.14,.06,.01,.0,.0,.03,.05,.20,.24,.34,.62,1.3]
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.20),ROOF)]))[0]),.80,2.7,.08)
def opening(mm): return np.minimum.reduce([np.abs(mm-b) for b in BOG])      # the skirt is open at the bogies, a cover hangs before them
def cut(m,y,z): q=opening(m-G0); return (z<.56)&(q<GAP-.10*np.clip((.56-z)/.3,0,1))
S=dict(door=(214,217,219),pod=None,mask=(150,157,164),led=(70,230,130),cover=(36,42,122),boxes=(104,108,112),pan=(198,140,34),bellow=(112,116,119),mouth=True,face=(26,28,31))
def body(livery,turned):
    def paint(p,m,k):
        mm=m-G0; z,ay=p.z,p.ay; ne=np.minimum(mm,B-mm); o=dict(S); o.update(livery(p,mm,ne) or {})
        for s,D in ((p.side(-1),DR),(p.side(1),DL)):
            p.put(s&(z>BT)&(z<WT)&(ne>.5),(24,26,29),.3); st=[1.73 if not E2 else 1.0]+sorted([x for d in D for x in d]+[x for x in SEAM if not any(a-.35<x<c+.35 for a,c in D)]+[x for j in J for x in (j-.42,j+.42)])+[B-1.73 if not E2 else B-1.0]; st=sorted(x for x in st if st[0]<=x<=B-1.0)
            for a,c in zip(st,st[1:]):
                if c-a<.4 or any(a>=d[0]-.01 and c<=d[1]+.01 for d in D) or any(abs((a+c)/2-j)<.42 for j in J): continue
                p.glass(s&rr(mm,z,a+.06,c-.06,BT+.06,WT-.07,.03),True); p.put(s&(mm>a+.06)&(mm<c-.06)&(np.abs(z-2.30)<.014),(46,50,54))
            for a,c in D:
                n=1 if c-a<1.05 else 2; w=(c-a)/n; p.put(s&(mm>a-.06)&(mm<c+.06)&(z>.33)&(z<WT),(22,24,27)); p.put(s&(mm>a)&(mm<c)&(z>.35)&(z<2.66),o["door"],.35)
                for j in range(n): p.win(s,mm,a+j*w+.10,a+(j+1)*w-.10,.56,2.50,.04,frame=0,lit=True)
                n==2 and p.put(s&(np.abs(mm-(a+c)/2)<.022)&(z>.35)&(z<2.66),(22,24,26))
            for x in SEAM: p.seam(s&(np.abs(mm-x)<.014)&((z>R1)&(z<BT)|(z>WT)&(z<ROOF-.05)),.82)
        for e in (1,-1): face(p,mm,o,e,turned)
        for j in J: p.put((np.abs(mm-j)<.34)&(z>.30),o["bellow"])
        p.weather(2.95,dirt=.7,light=.10,ends=(1.3,CUTS[-1]-1.3))
    return paint
def face(p,mm,o,e,turned):
    z,ay=p.z,p.ay; d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.42)&(d<1.2); s=d<1.5; G=(58,68,76); hw=.84 if not E2 else .88
    bl=BT+.10*np.clip((1.73-d)/1.2,0,1); q=s&(z>bl)&(z<WT-.02); p.put(q&(ay>.80),(24,26,29),.3); i=s&(ay>.93)&(d<1.62)&(z>bl+.05)&(z<WT-.10); p.glass(i,False,G)      # the driver's side windows, whose lower edge climbs to the windscreen
    if o["pod"] is not None: p.put(s&(d<.34)&(z>.68)&(z<bl),o["pod"])
    k=g&(ay<.74+.10*np.clip((z-.80)/.42,0,1)-.16*np.clip((.98-z)/.2,0,1)**2)&(z>.80)&(z<1.36); p.put(k,o["mask"],.3)
    o["mouth"] and p.put(g&rr(yy,z,-.88,.88,.31,.66,.16),(22,23,25),.8)
    p.put(g&rr(yy,z,-hw-.05,hw+.05,1.34,2.94,.10),o["face"],.3); i=g&rr(yy,z,-hw+.02,hw-.02,1.42,2.88,.08); p.glass(i,False,G); p.put(i&(z>2.50),(40,46,52),.3); p.put(i&(z<1.80)&(ay<.60),(104,114,118) if e>0 else (66,74,80),.3)
    led(p,i,yy,z,-.60,.60,2.56,2.86,bg=(24,27,29),col=o["led"]); p.put(i&(np.abs(yy+.02-(z-1.36)*.62)<.020)&(z<2.25),(14,14,16))
    ly,lz=.88,1.08; lk=g|(s&(d<.55)); a=e if not turned else -e
    for dz,c in ((0,(236,236,226) if a>0 else (150,40,36)),(-.20,(224,140,40))): p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.085),(60,63,66)); p.put(lk&(np.hypot(ay-ly,z-lz-dz)<.066),c,.2)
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
def most(p,mm,ne):
    YE,RD=(232,198,26),(196,28,32); z=p.z; p.put(z>0,YE)
    if not E2: p.put(z>BT,RD); p.put(z<.80,RD); return dict(door=YE,mask=(26,28,31),pod=YE,led=(236,150,60),cover=RD,mouth=False)
    p.put(z>3.02,RD); p.put(z<R1,RD); p.put(p.flank&(ne<.95)&(z>WT),RD); p.put((p.nx>.25)&(p.ay<1.02)&(z>2.70)&(mm<2.0),(28,30,34),.3); return dict(door=YE,mask=(26,28,31),pod=YE,led=(90,230,150),pan=(64,68,72),cover=RD,mouth=False)
def drak(p,mm,ne):
    WH,RD=(218,220,221),(196,28,36); z=p.z; p.put(z>0,WH); p.put((z>2.96)&(z<3.16)&(ne>1.0),RD); p.put(z>3.16,(170,174,177)); p.put((ne<1.2)&(z>2.96),WH); p.put((ne<1.1)&(z>WT)&(p.ay>.95),RD); p.put(z<R1,RD)
    j=J[0]; q=p.flank&(mm<j); p.put(q&(mm>j-.95)&(z<3.16),RD); p.put(q&(mm>j-2.9+1.9*np.clip((z-.74)/.56,0,1))&(z<BT),RD); p.put(p.flank&(mm>j)&(mm<j+.80+.5*np.clip((.62-z)/.3,0,1))&(z<3.16),RD); p.put(p.flank&(mm>j+1.3)&(mm<j+2.9-1.2*np.clip((z-.34)/.4,0,1))&(z<R1),WH)
    return dict(door=(206,210,212),mask=(208,211,213),pod=RD,led=(90,230,130),cover=RD,mouth=False)
def pmdp(p,mm,ne):
    YE,GY,WH=(226,174,18),(94,104,111),(222,224,222); z=p.z; p.put(z>0,YE); p.put(z>3.10,WH); p.put((z>WT)&(z<2.96)&(ne>1.0),GY); p.put((z<1.06)&(z>.84),WH); f=ne<1.25; p.put(f&(z>WT+.35*(ne-.9)),WH); p.put((p.nx>.3)&(p.ay<.78)&(z>2.94)&(z<3.14),YE); return dict(door=YE,mask=(26,28,31),pod=WH,led=(170,210,70),cover=YE,mouth=False)
LIV_={"dpmobilomodrocervena":dpmo,"mostzlutocervena":most,"dpmbbilocervena":drak,"pmdpzlutosedobila":pmdp}
# ---------------------------------------------------------------- roof, ends and covers
BOX=[(5.0,6.3,.27),(6.35,7.5,.33),(7.55,9.7,.30),(9.75,11.05,.36),(11.1,13.9,.20)] if not E2 else [(5.6,7.0,.27),(7.15,8.6,.33),(8.75,10.3,.30),(13.0,14.4,.30),(14.5,16.0,.34),(16.1,18.6,.22)]
def roof(o):
    def f(k,at,on):
        q=ROOF-.06; bx=o["boxes"]; k==0 and pantograph(at(G0+3.6),1,ROOF-.02,TWIRE,col=o["pan"],w=.72,reach=1.35)
        for i,(a,b,h) in enumerate(BOX):
            if on(G0+(a+b)/2): trap(at(G0+b),at(G0+a),.62,q,q+h+.05,bx if i%2 else tuple(int(v*.9) for v in bx),.04,.04); [box(at(G0+b)+.14+.13*j,at(G0+b)+.19+.13*j,-.56,.56,q+h+.03,q+h+.062,tuple(int(v*.70) for v in bx),.8) for j in range(3)]
        for b in BOG:
            if on(G0+b): [box(at(G0+b+.84),at(G0+b-.84),s*(HW-.06)-.05,s*(HW-.06)+.05,.14,.47,o["cover"],.45,.05) for s in (-1,1)]
    return f
def below(k,at,on):
    if not BACK and not E2: coupler(at(G0+.25),1,.48,.5)
    if not J: coupler(at(CUTS[-1]-G0-.10*(not BACK)),-1,.48,.9 if BACK else .5)
    for e,m in ((1,G0+.70),(-1,CUTS[-1]-G0-.70)):
        if (e>0 and k==0) or (e<0 and k==len(CUTS)-2 and BACK):
            for s in (-1,1): box(at(m-e*.45)-.07,at(m-e*.45)+.07,s*(HW+.10)-.12,s*(HW+.10)+.12,1.98,2.40,(24,25,27),.5,.03); rod((at(m),s*(HW-.06),2.84),(at(m-e*.45),s*(HW+.10),2.40),.022,(30,31,33))
def spec(turned=False):
    lv=LIV_[LIV]; o=dict(S)
    class P_:                                                              # asks the livery for its settings without a body
        z=ay=y=nx=np.zeros(1); flank=np.zeros(1,bool); side=lambda s,e:np.zeros(1,bool); put=word=glass=win=seam=lambda *a,**k:None
    o.update(lv(P_(),np.full(1,5.),np.full(1,1.)) or {})
    return dict(cuts=CUTS,sec=SEC,front=nose,paint=body(lv,turned),bogies=[(G0+b,1.90,.66) for b in BOG],roof=roof(o),below=below,cut=cut,bellow=(1.10,.30,3.12),bellowcol=o["bellow"])
if __name__=="__main__":
    R_=rows(spec())
    if BACK: (mk,L,_),=rows(spec(True)); R_.append((mk,L,True))
    go(R_)

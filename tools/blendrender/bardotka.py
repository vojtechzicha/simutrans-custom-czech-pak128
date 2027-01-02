# KŽC 749 and 751 "Bardotka" (ČKD T 478.1 / 478.2), 16.50 m. The cab - nose, windscreen, visor, door, windows, heights - off the square side view
# "T478.2065 in Praha-Vršovice 2" (wheelbase 2.40 m, bogies 9.0 m apart), the windows and louvres solved on "T478.1006 in Praha-Vršovice"; faces and
# paints after these, "T478.1215", "RD 250817 stanice Mšeno, lokomotiva T 478.2065" (Wikimedia Commons) and the notes in the family.yaml.
# s = metres from cab 1, m = metres from the nearer buffers, u = metres from the left end as the side is seen. The louvres stand at cab 2 on both sides.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=16.5; O={}
SEC=polysec([(1.47,1.69),(1.50,2.1),(1.50,3.50),(1.46,3.62),(1.30,3.82),(1.0,3.98),(.5,4.07),(0,4.10)])
PZ=[1.69,2.50,2.62,2.80,2.84,3.58,3.60,3.80,3.94,4.04,4.10]; PM=[.44,.18,.24,.52,.58,.72,.46,.42,.62,1.15,2.4]
def end(z): x=float(np.interp(z,PZ,PM)); return (x,.78,2.6,.13) if z<2.83 else ((x,.55,2.6,.12) if z<3.59 else (x,.70,2.6,.12))
LG=(198,203,203); SG=(84,92,98); YE=(238,182,40); WR=(122,30,42)
LV=dict(vinovosediva=dict(body=WR,roof=(176,180,178),frame=(172,176,175),under=(150,154,154),pilot=WR,mark=YE),cervenosediva=dict(body=(184,32,42),roof=(170,174,172),frame=(78,84,88),under=(84,88,90),pilot=(200,40,40),mark=YE,nose=YE,chev=WHITE),
        modrobila=dict(body=(52,128,196),roof=(48,86,160),frame=(38,40,42),under=(52,54,55),pilot=(206,46,36),mark=(60,62,64),low=(222,222,214),chev=(238,182,40)),cervenozluta=dict(body=(206,62,34),roof=(176,178,172),frame=(188,40,36),under=(84,86,86),pilot=(196,42,36),mark=(60,50,46),band=YE,chev=(238,182,40)))
def paint(p):
    o=O; x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); s=L-x; u=np.where(p.y>0,L-x,x); ay=p.ay; p.put(z>0,o["body"])
    if "low" in o: p.put((z<2.82)&(z>np.interp(m,[1.15,2.7],[1.6,2.06])),o["low"])
    if "band" in o: p.put((z>1.98)&(z<2.58),o["band"])
    if "nose" in o: p.put((z<1.95)&(m<1.85),o["nose"])
    p.put(z>3.60,o["roof"]); p.seam(np.abs(z-3.605)<.02,.6); p.seam((np.abs(m-2.69)<.025),.5)
    for zz in np.arange(1.84,3.5,.155): p.seam(f&(m>2.72)&(np.abs(z-zz)<.018),.80)
    for a,b in ((5.43,5.96),(6.96,7.53),(9.21,9.75),(10.71,11.21)): p.win(f,s,a,b,2.92,3.44,.05,frame=.04,fcol=(40,42,44),lit=False)
    q=f&(s>11.93)&(s<13.70)&(z>2.06)&(z<3.34); p.seam(q&((s<11.97)|(s>13.66)|(z<2.10)|(z>3.30)),.5); p.c[q&(np.mod(z,.14)<.07)]*=.35
    q=(s>5.0)&(s<12.0)&(z>3.66)&(z<3.84); p.put(q,tuple(int(c*.72) for c in o["roof"])); p.put(q&(np.mod(z-3.66,.09)<.045)&(np.mod(s,1.0)<.90),(24,25,26))
    wf=(206,210,210); p.win(f,m,1.13,1.76,2.96,3.54,.07,frame=.035,fcol=(44,46,48),lit=False); p.win(f,m,1.92,2.44,2.96,3.54,.08,frame=.04,fcol=wf,lit=False); d=f&rr(m,z,1.84,2.54,1.72,3.58,.05); p.seam(d&~rr(m,z,1.87,2.51,1.75,3.55,.04),.5); [p.put(f&(np.abs(m-c)<.032)&(z>1.72)&(z<3.05),wf if "low" not in o else (52,128,196)) for c in (1.80,2.60)]
    q=f&rr(s,z,7.9,8.7,2.16,2.36,.02); p.put(q,(184,34,38)); [MK.fit(p,q&(p.y*h>0),u,z,a,a+.68,2.195,2.325,NO,WHITE) for h,a in ((1,L-8.64),(-1,7.96))]; q=f&rr(s,z,5.0,5.5,2.30,2.58,.03); p.put(q,(34,36,38)); [MK.fit(p,q&(p.y*h>0),u,z,a,a+.40,2.36,2.52,"KŽC",WHITE,bold=.01) for h,a in ((1,L-5.45),(-1,5.05))]; D_=np.hypot(s-3.2,z-2.9); p.put(f&(D_<.13),(206,60,54)); p.put(f&(D_<.08),(232,230,226))
    for e,m_,g,yy in ends(p,L,1.6,.22):
        h=(p.nx*e>.05)&(m_<1.35); w=h&(z>2.84)&(z<3.59)&(ay<1.34); p.put(w,o["low"] if 0 else o["body"]); i=w&(z>2.88)&(z<3.56)&(ay<1.28); p.put(i,(30,32,34),.3)
        for s_ in (-1,1): j=i&(yy*s_>.05)&(ay<1.23)&(z>2.92)&(z<3.52); p.glass(j,False,(62,74,82)); p.put(j&(z>3.32),(150,160,162),.3); p.put(j&(z<3.04),(44,50,56),.3); p.put(j&(np.abs(yy*s_-.30-(z-2.92)*.7)<.026)&(z<3.38),(12,12,14))
        c=o["mark"]; n=h&(z<2.6); R=np.hypot(yy,z-2.22); p.put(n&(R<.11),c); p.put(n&(np.abs(z-2.24-.12*np.abs(yy)/.4)<.035+.05*np.clip(1-ay/.5,0,1))&(ay<.48),c); p.put(n&(ay<.06)&(z>1.98)&(z<2.5),c)
    p.weather(3.6,dirt=.9)
NO={"modrobila":"T478.2065","cervenosediva":"T478.1215","vinovosediva":"T478.1006","cervenozluta":"T478.1033"}.get(LIV,"T478")
def frame(p):
    z,f=p.z,p.flank; x=p.x; u=np.where(p.y>0,L-x,x); p.put(z>0,O["frame"]); lc=(196,200,200) if sum(O["frame"])<330 else (70,74,76); MK.fit(p,f,u,z,7.2,9.2,1.42,1.53,"CZ-KŽC 92 54 2 7"+FAM[-2:],lc); [p.put(f&(np.abs(x-c)<.14)&(z>1.42)&(z<1.58),(28,30,32)) for c in (2.2,L-2.2)]
    for e,m_,g,yy in ends(p,L,1.1,.25):
        ay=p.ay; q=g&rr(yy,z,-.40,.40,1.38,1.60,.02); p.put(q,(192,34,38)); MK.fit(p,q,yy,z,-.35,.35,1.415,1.565,NO,WHITE,bold=.015); D_=np.hypot(ay-.74,z-1.49); p.put(g&(D_<.14),(170,174,174),.3); p.put(g&(D_<.11),(224,224,212),.1); light(p,e,g,D_,.11,off=(150,42,38) if e<0 else (206,206,196),key=True); p.k[g&(D_<.18)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,1.49,y0=1.2,y1=1.5,L=L)
def loco():
    O.clear(); O.update(LV[LIV]); rf=O["roof"]; dr=tuple(int(c*.72) for c in rf); un=O["under"]
    hull(SEC,lambda z:(L-end(z)[0],*end(z)[1:]),lambda z:end(z),paint,None,dx=.03)
    hull(polysec([(1.44,1.22),(1.49,1.28),(1.49,1.69),(0,1.695)]),lambda z:(L-.56,.34,3,.05),lambda z:(.56,.34,3,.05),frame,None,dx=.03,name="frame"); box(.75,L-.75,-1.35,1.35,1.66,1.695,O["frame"],.7)
    for X in (L/2-4.5,L/2+4.5): lbogie(X,2.4,d=1.0,frame=tuple(int(c*.92) for c in un),beam=(.56,.86),y=1.06)
    box(6.4,10.0,-1.22,1.22,.42,1.22,un,.7,.05); [prim("cyl",(a,s*1.0,.78),(.62,.60,.50),tuple(min(255,int(c*1.25)) for c in un),.5,axis="y") for a in (6.0,10.45) for s in (-1,1)]; [box(a,a+.05,s*1.225-.01,s*1.225+.01,.48,1.16,(40,42,42)) for a in (7.3,8.2,9.1) for s in (-1,1)]
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); ch=O.get("chev",WHITE)
        for s in (-1,1): prim("cyl",(at(.34),s*.875,1.05),(.52,.24,.24),(70,72,74),.5,axis="x"); bx(.03,.10,s*.875-.34,s*.875+.34,.82,1.28,(226,228,226),.5,.03); bx(.0,.05,s*.875-.30,s*.875+.30,.86,1.24,(36,38,40),.6,.03)
        hook(at(.14),e,1.02); hoses(at(.42),e,ys=(.24,.40),z0=.45,z1=1.1); plough(at(.60),e,O["pilot"],ch,wt=1.42,wb=1.02,top=.84,bottom=.20,lean=.10,depth=.55,slope=.55); steps(at(2.20),1.36,(.42,.72,1.02),YEL,.56); [rod((at(a),s*1.43,.40),(at(a),s*1.43,1.3),.05,(58,60,60)) for a in (1.88,2.52) for s in (-1,1)]
        prim("cyl",(at(.66),0,3.90),(.60,.46,.46),O["body"] if LIV=="modrobila" else rf,.5,axis="x"); prim("cyl",(at(.345),0,3.90),(.04,.46,.46),(196,200,198),.4,axis="x"); prim("cyl",(at(.325),0,3.90),(.03,.37,.37),(230,230,220),.1,axis="x"); [horn(at(1.05),s*.32,4.20,e) for s in (-1,1)]; [rod((at(1.1),s*.32,4.0),(at(1.1),s*.32,4.18),.05,(80,82,82)) for s in (-1,1)]
    X=lambda s:L-s; trap(X(12.0),X(5.0),1.06,3.84,4.14,dr,.12,.35,tuple(int(c*.9) for c in dr)); [box(X(5.6+k*.85)-.34,X(5.6+k*.85)+.34,-.55,.55,4.13,4.16,(44,46,47),.7) for k in range(7)]; box(X(4.3),X(3.8),-.22,.22,4.06,4.30,(48,48,48),.7,.05); prim("cyl",(X(3.3),0,4.22),(.08,.08,.30),(60,60,60),.6)
if __name__=="__main__": show(loco,L)

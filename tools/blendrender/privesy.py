# The old railcar trailers: KŽC Bix 020 and bar car RBix (18.5 m), KŽC Bmx 050 and Amx (24.72 m), MBM Blm 5-2243 (12.2 m). Openings off the side drawings
# on kzc.cz (72.3 px/m) and vlaky.net; shape, ends, roof and steps after "Olomouc, hlavní nádraží, 020.222", "020.260" and "050.113", "Rudná u Prahy, Bix 035",
# "Slezský železniční spolek, výletní vlak, Orlová, vůz řady 050" (Wikimedia Commons). Bmx measured anew on 2 January 2027 on "Bmx 765 KŽC Olomouc
# 2019-03-26 01" and "05": ten windows 1.89 m apart, the doors nearer to the ends than the drawing had them, wine red, skirts pulled down at the ends.
# m = metres from the front, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
from coach import door,running,digit
CR,RD,RF=(218,211,178),(168,32,40),(150,151,148); DKR=(64,26,28); ALU=(160,163,160); YE=(222,180,36); PX=1338/18.5
_w=lambda l: [(a/PX,b/PX) for a,b in l]
BIX=dict(L=18.5,z0=.72,top=3.80,wall=3.34,hw=1.45,N=.40,rnd=(.95,3.0,.10),roof=([3.34,3.50,3.66,3.76,3.80],[0,.06,.40,.95,1.7]),win=_w([(107,141),(173,240),(279,346),(470,537),(579,646),(691,758),(800,867),(991,1058),(1097,1164),(1196,1230)]),doors=_w([(383,445),(895,957)]),wz=(2.09,2.96),bog=2.97)
BMX=dict(L=24.72,z0=.80,top=4.00,wall=3.26,hw=1.45,N=.50,rnd=(1.0,2.9,.10),roof=([3.26,3.46,3.70,3.88,3.97,4.00],[0,.05,.34,.90,1.5,2.2]),win=[(.79,1.61)]+[(3.18+i*1.89,4.54+i*1.89) for i in range(10)]+[(23.11,23.93)],doors=[(1.76,2.70),(22.02,22.96)],wz=(2.12,3.14),bog=3.91)
KIND={"kzc/bix":["bix","rbix"],"kzc/bmx":["bmx"],"mbm-rail/blm":["blm"]}[FAM]
def old(p,K,k):
    L=K["L"]; x,z,f,ay=p.x,p.z,p.flank,p.ay; m=L-x; mm=np.minimum(x,m); w=K["wall"]; p.put(z>0,CR); p.put(z<1.87,RD); p.put(z>w+.02,RF); big=k=="bmx"; RW=(140,28,46); YL=(216,184,72); big and (p.put(z<=w+.02,(212,208,190)),p.put(z<2.05,RW),p.put(z>w+.02,(126,127,129)))
    if k=="rbix": p.put((z>w-.20)&(z<=w+.02),RD)
    if big: p.put((z>w-.02)&(z<=w+.06),RW); p.thin((z>1.11)&(z<1.17),(212,208,190))
    for s,left in ((f&(p.y>0),True),(f&(p.y<0),False)):
        u=m if left else x; fl=lambda l:[w_ if left else (L-w_[1],L-w_[0]) for w_ in l]; z0,z1=K["wz"]
        for a,b in K["win"]: p.win(s,m,a+.02,b-.02,z0,z1,.10,frame=.045,fcol=(62,60,58) if big else (70,62,52),lit=True); p.put(s&(m>a+.06)&(m<b-.06)&(np.abs(z-z1+(.42 if big else .28))<.022),ALU)
        for a,b in K["doors"]: d=s&(m>a)&(m<b)&(z<3.12); p.seam(d&((np.minimum(m-a,b-m)<.04)|(z>3.08)),.45); big or p.put(s&(m>a+.04)&(m<b-.04)&(z>1.87)&(z<3.08),CR); p.win(s,m,(a+b)/2-.24,(a+b)/2+.24,z0,z1,.06,frame=.035,fcol=ALU,lit=True); p.put(d&(z<1.02)&(z>.9),YE)
        if big:
            [digit(p,s,u,z,c,2,(70,30,36),2.46,2.78) for c in (2.88,L-2.88)]; c=12.36; letters(p,s,u,z,c-.26,1.70,.20,"CSD",YL,.72); p.put(s&(np.abs(u-c+.18)<.05)&(np.abs(z-1.945)<.025),YL); p.word(s,u,c-.64,c+.64,1.44,1.57,YL,size=.05,much=.62); p.word(s,u,c-.14,c+.14,1.24,1.36,YL,size=.05,much=.62); [p.word(s,u,a,b,.92,1.02,YL,size=.045,much=.5) for a,b in ((3.3,5.3),(9.4,15.6))]; continue
        if k=="rbix": letters(p,s,u,z,7.9,w-.17,.15,"BAROVY VUZ",(228,172,70),.80)
        p.word(s,u,L/2-2.6,L/2+1.4,1.36,1.46,(214,196,150),size=.05,much=.55)
    for e in (1,-1):                                                        # the rounded ends: a door in the middle, big panes round the corners
        mk=m if e>0 else x; yy=p.y*e; g=(p.nx*e>.05)&(mk<2.2); near=mk<1.6; z0,z1=K["wz"]; fl=(p.nx*e>.55)
        if not big:
            c=near&(z>z0-.04)&(z<z1+.10)&(ay>.44)&(mk<1.28); p.put(c,(70,62,52)); i=near&(z>z0)&(z<z1+.06)&(ay>.49)&(mk<1.23)&~((np.abs(mk-.98)<.05)&(ay>1.3)); p.glass(i,True); p.put(g&(ay<.36)&(z>.95)&(z<3.16),CR); p.put(g&(ay<.36)&(z>.95)&(z<1.87),RD); p.seam(g&(np.abs(ay-.36)<.025)&(z>.95)&(z<3.16),.45); p.put(g&(ay<.24)&(z>z0+.02)&(z<z1),(58,66,72),.2)
            lz,ly=1.72,.98
        else:
            p.put(g&(ay<.56)&(z>.96)&(z<3.34),(140,28,34)); p.seam(g&((np.abs(ay-.56)<.03)|(ay<.02))&(z>.96)&(z<3.34),.35); p.put(g&(np.abs(ay-.28)<.15)&(z>1.95)&(z<2.92),(50,56,62),.2); p.put(g&(np.abs(ay-.60)<.02)&(z>1.2)&(z<3.4),(44,44,46)); lz,ly=1.70,1.02
        p.put(g&fl&(np.hypot(ay-ly,z-lz)<.17),(150,154,156),.3); p.put(g&fl&(np.hypot(ay-ly,z-lz)<.12),(206,208,204),.1); p.put(g&fl&(np.hypot(ay-ly,z-1.36)<.07),(140,26,30))
    rb=z>w+.06; p.c[rb&(np.abs(np.mod(x,1.55)-.8)<.018)]*=.82; p.weather(w,dirt=.95,light=.08,soot=[(L*.35,0,3,.8,.2)],ends=(.9,L-.9))
def trailer(k):
    K=BMX if k=="bmx" else BIX; L=K["L"]
    def make():
        R_=lambda z: float(np.interp(z,*K["roof"])); hull(section([(K["z0"],K["hw"]-.03),(1.2,K["hw"]),(K["wall"]-.25,K["hw"]),(K["wall"],K["hw"]-.03)],K["top"],2.3),lambda z:(L-K["N"]-R_(z),*K["rnd"]),lambda z:(K["N"]+R_(z),*K["rnd"]),lambda p:old(p,K,k),None); box(.9,L-.9,-1.30,1.30,.58,.74,(38,39,40),.9)
        for s in (-1,1):
            for a,b in K["doors"]: A,B=L-b,L-a; box(A+.04,B-.04,s*1.30-.10,s*1.30+.13,.62,.80,(40,40,41),.8); [box(A+.03,B-.03,s*1.34-.12,s*1.34+.12,z,z+.05,YE,.7) for z in (.36,.64)]
        for e in (1,-1): at=lambda a:(L-a if e>0 else a); buffers(at(0),e,z=1.02,y=.875,rect=False,col=(52,50,50),reach=K["N"]+.1); hook(at(.06),e,1.0); hoses(at(.25),e)
        for c in np.arange(2.9,L-2.4,1.9) if k!="bmx" else (3.42,L-1.50): prim("cyl",(c,0,K["top"]+.05),(.30,.30,.16),(128,129,126),.6); prim("cyl",(c,0,K["top"]+.14),(.40,.40,.04),(112,113,110),.6)
        if k=="bmx":
            [trap(c-.28,c+.28,.30,K["top"]-.06,K["top"]+.10,(112,113,112),.12,.10,(84,85,84)) for c in (8.9,17.05)]
            for e in (1,-1): c=L-2.3 if e>0 else 2.3; q_=e*1.02; [box(c-.66,c+.66,q_-.26,q_+.26,3.66,3.74,(118,119,118),.7),box(c-.60,c+.60,q_-.20,q_+.20,3.74,3.77,(46,46,47),.8)]           # the louvre on the shoulder of the roof, one a side
            for e in (1,-1): a,b=(L-1.70,L-.62) if e>0 else (.62,1.70); box(a,b,-1.36,1.36,.44,.84,(112,22,37),.5,.10)
        running(L,K["bog"],(50,51,52),True,seed=len(k)+4,wb=2.3 if k!="bmx" else 2.5)
    return make,L
# ---------------------------------------------------------------- the Blm: eight-cornered, the doors in the walls that run in to the ends
BL=12.2; BN=.475; BJ=1.95
def blm(p):
    x,z,f,ay=p.x,p.z,p.flank,p.ay; m=BL-x; B=(138,30,38); p.put(z>0,B); p.put(z>2.99,(140,143,145)); p.put(z<.96,(44,44,46)); dk=(84,18,24)
    for a,b in ((2.01,3.14),(3.44,4.52),(4.85,5.92),(6.16,7.24),(7.56,8.64),(8.95,10.03)): p.win(f,m,a+.03,b-.03,1.90,2.74,.05,frame=.045,fcol=dk,lit=True); p.put(f&(m>a+.06)&(m<b-.06)&(np.abs(z-2.46)<.02),dk)
    for a,b in ((.97,1.62),(10.43,11.08)): d=f&rr(m,z,a,b,.98,2.90,.03); p.put(d&~rr(m,z,a+.04,b-.04,1.02,2.86,.03),dk); p.win(f,m,a+.12,b-.12,1.95,2.72,.05,frame=.035,fcol=dk,lit=True); p.put(f&(np.abs(m-(a-.07 if a<5 else b+.07))<.022)&(z>1.1)&(z<2.5),(196,196,190))
    for c in (1.83,10.33,4.68,7.40): p.seam(f&(np.abs(m-c)<.016)&(z<1.84),.7)
    p.seam(f&(np.abs(z-1.84)<.014),.72); p.word(f,np.where(p.y>0,m,x),5.0,7.2,1.42,1.60,(206,172,50),size=.07)
    for e in (1,-1): g=(p.nx*e>.6); p.put(g&(ay<.40)&(z>1.0)&(z<2.92),(122,26,34)); p.seam(g&(np.abs(ay-.40)<.02)&(z>1.0)&(z<2.92),.45); p.put(g&(np.abs(ay-.0)<.22)&(z>1.95)&(z<2.68),(60,68,74),.2); p.put(g&(np.abs(ay-.72)<.17)&(z>1.95)&(z<2.68),(60,68,74),.2); p.put(g&(np.hypot(ay-.9,z-1.25)<.07),(150,30,30))
    rb=z>3.02; p.c[rb&(np.abs(np.mod(x,1.1)-.55)<.016)]*=.82; p.weather(2.99,dirt=.95,light=.05,soot=[(BL-6.9,0,2.5,.5,.35)],ends=(.7,BL-.7))
def blmcar():
    t=lambda x: 1-(1-.66)*np.clip((BJ-np.minimum(x,BL-x))/(BJ-BN),0,1); E=lambda z: float(np.interp(z,[2.99,3.12,3.28],[-.05,.02,.5])); hull(section([(.88,1.47),(1.0,1.49),(2.92,1.49),(2.99,1.50)],3.28,2.1),lambda z:(BL-BN-E(z),.06,5,0),lambda z:(BN+E(z),.06,5,0),blm,None,taper=t)
    box(.5,BL-.5,-1.0,1.0,.72,.90,(40,41,42),.9); [box(.55,BL-.55,s*1.16-.05,s*1.16+.05,.66,.90,(44,45,46),.8) for s in (-1,1)]
    for X in (2.85,9.35):
        for s in (-1,1): prim("cyl",(BL-X,s*.76,.47),(.94,.94,.14),(108,102,95),.45,axis="y"); prim("cyl",(BL-X,s*.84,.47),(.66,.66,.05),(78,74,70),.6,axis="y"); box(BL-X-.24,BL-X+.24,s*1.05-.10,s*1.05+.10,.32,.66,(56,54,52),.7,.03); [rod((BL-X-.75,s*1.1,.76),(BL-X,s*1.1,.62),.05,(66,64,62)),rod((BL-X+.75,s*1.1,.76),(BL-X,s*1.1,.62),.05,(66,64,62))]
    for e in (1,-1): at=lambda a:(BL-a if e>0 else a); buffers(at(0),e,z=1.0,y=.875,rect=False,col=(50,50,50),reach=.5); hook(at(.08),e,1.0); hoses(at(.3),e)
    for s in (-1,1): [box(c-.36,c+.36,s*1.24-.14,s*1.24+.10,z,z+.05,(70,68,64),.8) for c in (1.3,BL-1.3) for z in (.38,.66)]
    prim("cyl",(BL-6.9,.35,3.42),(.16,.16,.36),(66,66,66),.7); prim("cyl",(BL-6.9,.35,3.62),(.26,.26,.05),(58,58,58),.7); [prim("cyl",(c,0,3.32),(.24,.24,.12),(112,115,117),.6) for c in (2.6,4.6,8.6,10.0)]; box(4.0,6.2,-.9,.9,.50,.70,(52,52,53),.8,.04)
if __name__=="__main__":
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0; R_=[(blmcar,BL) if k=="blm" else trailer(k) for k in KIND]; L=R_[i][1]
    run([(a,b,False) for a,b in R_[i:]],check=dict(side=(L/2,2.0,L+2.4),photos=[("front",(L+7.5,-7,2.1),(L-4.2,-.1,1.9),36),("left",(L+7.5,7,2.1),(L-4.2,.1,1.9),36),("face",(L+13,0,2.0),(L-1,0,2.0),100),("roof",(L+14,12,16),(L/2+.8,0,2),55)]))

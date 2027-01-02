# ÖBB CityShuttle, the "Schlieren" cars 21-73 and their cab car 80-73, 26.4 m. Openings off the vagonWEB side drawings Bmpz-l-2173 and Bmpz-s-8073
# (10 px = 1 m), face, doors, lettering and the edge of the red field after "2017-09-12 (145) ÖBB 80-73 008-9 am Hauptbahnhof St. Pölten" and "(148)
# ÖBB 21-73 834-0" (Wikimedia Commons). The red covers the left half of either side as it is seen. m = metres from the front, u = from the left.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
from coach import running,door,window,RUB
from taurus import obb
L=26.4; WE=.25; R_=(198,30,36); G_=(178,182,186); DG=(70,74,79); RF=(150,154,158); WH=(226,228,228)
SEC=section([(.80,1.395),(1.25,1.412),(3.10,1.412),(3.40,1.385)],4.05,2.3)
WINS=[(3.40+2.035*i,4.70+2.035*i,"d") for i in range(10)]; DR=[(1.93,2.90),(23.50,24.47)]          # solved on "2018-01-04 (307) ÖBB 50 81 21-73 071-9"
CWIN=[(4.30,5.55,"d")]+[(7.47+2.035*i,8.77+2.035*i,"d") for i in range(8)]; CDR=[(5.95,6.92),(23.50,24.47)]
def nose(z): return float(np.interp(z,[.8,1.25,2.12,3.32,3.62,3.85,3.98,4.05],[.42,.42,.44,.84,1.02,1.28,1.58,2.0]))
def paint(p,cab):
    x,z,f=p.x,p.z,p.flank; m=L-x; u=np.where(p.y>0,m,x); p.put(z>0,G_); red=u<12.2+2.3*np.clip((z-.87)/2.6,0,1); p.put(red,R_); p.put(z>3.40,RF); p.seam(np.abs(z-3.40)<.02,.6); p.put(f&(z<.94),DG)
    g=~f&((m>L/2) if cab else True); p.put(g&(z<3.5),(74,77,80)); p.put(g&(p.ay<.42)&(z>1.0)&(z<3.1),(112,114,116),.6)
    for q,left in ((f&(p.y>0),True),(f&(p.y<0),False)):
        fl=lambda l:[w if left else (round(L-w[1],2),round(L-w[0],2))+tuple(w[2:]) for w in l]
        for a,b in fl(CDR if cab else DR): door(p,q,u,a,b,"plug",WH,(58,61,64),z1=3.24,win=(2.0,2.98))
        for w in fl(CWIN if cab else WINS): window(p,q,u,w,(2.02,3.10),.05,RUB)
        a,b=(.9,1.4); window(p,q&((u<L/2) if not cab else (m>L/2)),u if not cab else L-m,(.80,1.50,"t") if not cab else (24.68,25.18,"t"),(2.30,3.04),.04,RUB)
        for c in (fl([(WINS[0][1]+.34,0),(WINS[8][1]+.34,0)]) if not cab else []): k=c[0] if left else c[1]; p.put(q&(np.abs(u-k)<.085)&(z>2.16)&(z<2.83),(44,52,132))          # the blue strips of the 2nd class
        g=q&rr(u,z,7.5,8.75,1.08,1.36,.05); cab or (p.put(g,(150,26,34)),p.seam(g&(np.mod(u,.12)<.05),.7))
        if not cab: obb(p,q,u,z,.90,1.40,.38,WH); cityshuttle_word(p,q,u,z,3.42,1.02)
        elif left: obb(p,q,u,z,3.18,2.26,.40,WH); cityshuttle_word(p,q,u,z,2.55,1.04)
        else: obb(p,q,u,z,.90,1.40,.38,WH); cityshuttle_word(p,q,u,z,3.42,1.02)
    if cab:
        s=(p.nx>.05)&(m<2.4); ay=p.ay; yy=p.y; n=np.interp(z,[.8,1.25,2.12,3.32,3.62,3.85,3.98,4.05],[.42,.42,.44,.84,1.02,1.28,1.58,2.0]); p.put((m<n+1.15)&(z>3.34)&(m<2.9)&((ay<1.30)|(z>3.5)),R_); p.put(s&(z<3.5),R_)
        band=(m<n+.46+.10*(z-2.1))&(z>2.16)&(z<3.34); p.put(band,DG); w=s&(z>2.24)&(z<3.28)&(ay>.05)&(ay<np.interp(z,[2.24,3.28],[1.22,1.06])); p.put(w,(24,26,29),.25); i=w&(ay>.10)&(ay<np.interp(z,[2.24,3.28],[1.17,1.01]))&(z>2.29)&(z<3.23); p.glass(i,False,(64,76,84)); p.put(i&(z>2.98),(146,156,158),.3); p.put(s&(np.abs(yy-.55-(z-2.3)*.5)<.025)&(z>2.24)&(z<2.9),(14,14,16))
        c=f&rr(m,z,2.0,2.52,2.20,3.02,.05); p.put(c,(36,38,41),.3); p.glass(f&rr(m,z,2.06,2.46,2.26,2.96,.04),False,(62,74,82))
        obb(p,s&(p.nx>.5),yy,z,-.28,1.86,.20,WH); p.word(s&(p.nx>.5),yy,-.42,.42,1.58,1.70,(226,214,212),size=.05)
        light(p,1,s,np.hypot(ay-1.10,z-1.50),.155); light(p,1,s&(p.nx>.5),np.hypot(ay-.80,z-1.48),.09,white=(150,30,34),key=False); light(p,1,s|(m<2.2)&(z>3.5),np.hypot(ay,z-3.68),.17); corner(p,1,1.50,1.0,1.42,.14,1.5,L); p.put(s&(p.nx>.5)&(ay<.5)&(z>1.18)&(z<1.44),(92,30,32),.6)
    p.weather(3.40,dirt=.9,soot=[(L*.3,0,4,.9,.16)],ends=(.8,L-.8))
def car(cab):
    def make():
        E=([.8,3.36,3.55,3.78,3.95,4.02,4.05],[0,0,.08,.26,.6,1.0,1.5]); d=lambda z: float(np.interp(z,*E)); hull(SEC,(lambda z:(L-nose(z),.50,3.0,.12)) if cab else (lambda z:(L-WE-d(z),.40,2.8,0)),lambda z:(WE+d(z),.40,2.8,0),lambda p:paint(p,cab),None); RB=(30,31,33)
        box(.4,L-.5,-1.32,1.32,.72,.82,(52,54,57),.8)
        for s in (-1,1):
            for a,b in (CDR if cab else DR): A,B=L-b,L-a; box(A+.03,B-.03,s*1.385-.02,s*1.385+.02,.58,.82,WH,.5); [box(A+.05,B-.05,s*1.28-.10,s*1.28+.10,z,z+.05,(78,78,76),.7) for z in (.34,.56)]
        for e in ((1,-1) if not cab else (-1,)):
            at=lambda a:(L-a if e>0 else a); box(min(at(.10),at(.35)),max(at(.10),at(.35)),-.66,.66,1.0,3.24,(58,59,62),.9); [rod((at(.125),q*.74,1.02),(at(.125),q*.74,3.26),.25,RB,.95,12) for q in (-1,1)]; rod((at(.125),-.80,3.28),(at(.125),.80,3.28),.25,RB,.95,12); buffers(at(0),e,z=1.05,y=.875,rect=True,col=(48,49,51),reach=.5); hook(at(.06),e,1.02); hoses(at(.2),e)
        if cab: box(L-.75,L-.40,-1.30,1.30,.62,1.16,(56,58,61),.7,.04); buffers(L,1,z=1.05,y=.90,rect=True,col=(54,55,57),reach=.42); hook(L-.1,1,1.02); hoses(L-.25,1,ys=(.22,.34,.46),z0=.44,z1=1.0); plough(L-.55,1,(70,72,74),(48,50,52),wt=1.15,wb=1.0,top=.60,bottom=.20,lean=.05,depth=.6,slope=.5); [rod((L-.30,s*1.24,1.3),(L-.30,s*1.24,2.0),.045,R_) for s in (-1,1)]
        for c in np.arange(4.2,L-4.0,2.6): [prim("cyl",(c,q*.42,4.05),(.24,.24,.12),(120,124,128),.5) for q in (-1,1)]
        running(L,4.0,(48,50,53),True,seed=7 if cab else 9,wb=2.5)
    return make
if __name__=="__main__":
    i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0
    run([(car(c),L,False) for c in (True,False)[i:]],check=dict(side=(L/2,2.3,L+2.4),photos=[("front",(L+9,-7.5,2.2),(L-5.5,-.1,2.1),32),("left",(L+9,7.5,2.2),(L-5.5,.1,2.1),32),("face",(L+13,0,2.0),(L-1,0,2.2),100),("roof",(L+14,12,16),(L/2+.8,0,2),45)]))

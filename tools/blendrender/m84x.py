# ČD 842 "Kvatro", 843 "Rakev", 854 "Hydra", the 851 of KŽC (M 286.1) and the cars that run with them: trailers 054 (Bdtn 756/757) and 043 (Btn 753),
# control cars 954 (Bfbrdtn 794), 954.2 (ABfbrdtn 795) and 943 (Bftn 791).
# m = metres from the front buffers. Sides solved from rows of equal windows (0.4-2 px) and scaled to the published lengths:
# "ČD Class 842 024-2 in Plzeňský Kraj", "843 010 CZ-CD Novy Bor - Skalice u Ceske Lipy", "854 016 Mlada Boleslav", "ČD Class 854 in Brno",
# "Slavkov u Brna, nádraží, 054.217", "954 202 MSV Brno", "80-29 003 Bftn CD Ostrava-Kuncice"; roof "843 021 ČD roof 01" and "04";
# gangway end of the 854 "854 027 Originallackierung-Rückseite" (Wikimedia Commons). Not seen: the 043 square on, its windows follow the 943.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK
from loco import cdlogo

ROUND=lambda z0,top,p:section([(z0,1.42),(z0+.35,1.44),(2.6,1.44),(3.30,1.40)],top,p)
S842=ROUND(.98,3.98,2.3); S854=ROUND(.95,3.90,2.2)
S843=polysec([(1.42,.98),(1.44,1.3),(1.44,3.24),(1.38,3.32),(1.04,3.76),(.86,3.92),(.80,3.92),(.78,3.62),(0,3.62)])
# ends: how far the face falls back at each height, then depth, exponent and bow of the plan
ENDS=dict(c842=([.98,2.1,2.25,3.25,3.45,3.65,3.85,3.95,3.98],[0,0,.03,.14,.28,.55,1.0,1.5,2.0],.34,2.8,.08),
          c843=([.98,2.05,3.25,3.62,3.92],[0,.02,.20,.30,.42],.26,2.5,.06),
          c943=([.98,2.1,3.25,3.45,3.65,3.85,3.95,3.98],[0,.01,.13,.22,.42,.85,1.35,1.9],.30,3.0,.06),
          c854=([.95,2.05,3.25,3.36,3.5,3.65,3.8,3.87,3.90],[0,0,.10,.13,.28,.55,1.0,1.45,2.1],.36,2.3,.22),
          coach=([.95,3.28,3.5,3.7,3.84,3.90],[0,0,.12,.36,.8,1.3],.48,2.6,0),flat=([.98,3.3,3.6,3.98],[0,0,.03,.12],.10,4.0,0))
# from the buffer faces to the end wall where there is no cab: two coupled cars stand much closer than their buffers look. Solved on joints, "Slavkov u Brna,
# nadrazi, 054.217" and "Brno, hlavni nadrazi, vuz 054.236" (054), "80-29 003 Bftn" and "80-29 002 CD Ostrava-Kuncice" (943 + 043: 0.76-0.9 m between the sides)
WALL=dict(coach=.22,flat=.30)
ENDS["g854"]=ENDS["c851"]=ENDS["g851"]=ENDS["c854"]
A_,B_=dict(z=(2.02,2.92)),dict(z=(2.15,3.09))                        # glass of the 842 / 843 group and of the 854 group
# marks seen on both sides (2 January 2027): "842 033-3 at Nemotice", "CD842 030-9 Plsen", "Hulín 842.011", "842.021-8 Rajnochovice", "842 005 Ostrava"; "843.009 Košťálov", "843 010 CZ-CD Novy Bor", "843.030 Košťálov"; "854.015 Česká-Skalice",
# "854 004-9 in Praha-Čakovice", "12.05.14 Turnov 854.032"; "80-29.007 Košťálov"; "Liberec, vůz Btn"; the 054 and 954 as above. ČD stands at the left end of a side as it is seen, on either side.
W842=[(8.50,9.74),(10.10,11.29),(11.69,12.87),(13.28,14.47),(14.86,16.06),(18.62,19.81),(20.26,21.41),(21.86,23.05),(4.53,5.72)]
W843=[(3.07,4.33),(4.68,6.0),(10.12,11.35),(11.72,12.93),(13.35,14.51),(14.94,16.13),(16.51,17.74)]
W854=[(10.8,12.15),(12.65,14.0),(14.5,15.8),(16.3,17.65),(18.05,19.4),(20.0,21.3),(2.78,4.1),(5.55,6.85)]
W054=[(3.22,4.43),(4.87,6.1),(6.55,7.76),(8.22,9.45),(9.91,11.13),(11.61,12.85),(13.28,14.53),(14.98,16.19),(16.65,17.84),(18.29,19.49),(19.95,21.15)]
R=lambda L,l:[(L-b,L-a) for a,b in l]
W954=R(24.5,[(2.1,3.23),(3.75,4.93),(5.46,6.72),(7.22,8.44),(8.98,10.16),(10.7,11.93),(12.44,13.66),(14.17,15.3)])
W943=[(3.06,4.28),(4.65,5.79),(7.58,8.76),(9.11,10.28),(10.65,11.82),(14.64,15.76),(16.19,17.26),(17.69,18.74)]
# doors: (from, to, leaves, passengers' door)
CARS={"842":dict(L=25.2,n=.65,sec=S842,ends=("c842","c842"),W=W842,N=[(6.37,6.76)],D=[(7.2,8.07,1,1),(16.51,18.06,2,1),(2.75,3.92,2,0),(1.5,2.15,1,0),(23.05,23.70,1,0)],C=[(.84,1.33)],piv=17.2,**A_),
      "843":dict(L=25.2,n=.65,sec=S843,ends=("c843","c843"),W=W843,N=[(20.2,20.9)],W1=[(6.35,7.60)],N2=[(6.45,6.95)],D=[(8.08,9.59,2,1),(18.40,19.0,1,1),(22.3,23.5,2,1)],C=[(.84,1.42),(1.88,2.32)],piv=17.2,**A_),
      "854":dict(L=24.79,n=.55,sec=S854,ends=("c854","g854"),W=W854,N=[],N1=[(8.35,8.80)],plain=(2.78,10.8,20.0),D=[(9.45,10.30,1,1),(22.0,22.95,1,1),(7.0,8.15,2,0),(1.0,1.62,1,0)],C=[(23.05,23.55)],piv=17.2,**B_),
      "054":dict(L=24.5,n=.6,sec=S854,ends=("coach","coach"),W=W054,N=[(2.18,2.67),(21.83,22.32)],D=[(.96,1.83,1,1),(22.67,23.54,1,1)],C=[],piv=17.2,**B_),
      "954":dict(L=24.5,n=.55,sec=S854,ends=("c854","coach"),W=W954,N=[(3.37,4.64)],D=[(7.22,8.53,2,1),(22.70,23.55,1,1)],C=[(1.46,1.88)],piv=17.2,**B_),
      "943":dict(L=19.7,n=.65,sec=S842,ends=("c943","flat"),W=W943,N=[(12.7,13.04)],D=[(6.18,7.09,1,1),(13.35,14.27,1,1),(1.75,2.40,1,0)],C=[(.90,1.50)],piv=13.0,**A_),
      "043":dict(L=19.7,n=.65,sec=S842,ends=("flat","flat"),W=[(1.50,2.70)]+W943[:-1]+[(17.69,18.74)],N=[(12.7,13.04)],D=[(6.18,7.09,1,1),(13.35,14.27,1,1)],C=[],piv=13.0,**A_)}
CARS["954.2"]=dict(CARS["954"]); CARS["851"]=dict(CARS["854"],ends=("c851","g851"))      # the M 286.1 the 854 was made from: same sides, solved again on "Radosov M286" (3 cm)

CHERRY=(132,18,30); CREAM=(210,196,150); UMBRA=(92,92,90); STONE=(150,148,136); FRAME=(146,152,156)
K=dict(); O=dict()
def lines(p):
    """colours of the walls by height; returns what the livery says about the rest"""
    z=p.z; b=K["sec"] is S854; kind=K["kind"]; s=(1.96,1.79) if b else (1.90,1.74)
    if LIV.startswith("najbrt"):
        p.put(z<5,SKY); p.put(z<s[0],NAVY); p.put(z<s[1],WHITE); two=LIV=="najbrt2"
        if two: p.put(p.flank&(z>(3.20 if b else 3.22))&(z<3.34),WHITE)
        return dict(roof=NAVY if two else UMBRA,dome=(NAVY if two else None) if b else SKY,door=TBLUE,plough=NAVY if two else (60,62,64),house=WHITE,logo=NAVY if kind not in("943",) else WHITE,light=0 if two else .06,soot=.25 if two else .4,ac=(206,208,208) if not b else (54,58,64),num=WHITE)
    if kind=="851": p.put(z<5,CHERRY); p.put((z<3.16)&(z>2.02),CREAM); p.put((z<1.36)&(z>1.27),CREAM); return dict(roof=(164,160,148),dome=None,door=None,plough=CHERRY,house=None,logo=(214,168,40),light=.14,soot=.5,ac=None,num=(214,168,40))
    if LIV=="polomaceny": p.put(z<5,CHERRY); p.put((z<3.18)&(z>2.0),CREAM); p.put(z<1.05,(34,32,32)); return dict(roof=(150,150,146),dome=None,door=CHERRY if 0 else None,plough=(48,48,50),house=CHERRY,logo=(214,168,40),light=.10,soot=.45,ac=None,num=(214,168,40))
    p.put(z<5,CHERRY); c=(1.98,1.27) if b else (1.84,1.20); p.put((z<c[0])&(z>c[1]),CREAM)
    return dict(roof=(168,165,152) if b else ((118,110,96) if kind=="842" else STONE),dome=None if b else CHERRY,door=CHERRY,plough=CHERRY,house=CREAM,logo=(34,30,30),light=.14,soot=.5,ac=(196,194,182),num=(34,30,30))

def face(p,end,f,m):
    """the face of a cab; f = the points that look that way, yy = to the right as seen"""
    z,ay=p.z,p.ay; yy=p.y if end>0 else -p.y; t=K["ends"][0 if end>0 else 1]; body=lambda w: f&w
    glass=lambda w:(p.put(w,BLACK,.3))
    def pane(y0,y1,z0,z1,rad=.10,both=True,g=(60,70,80)):
        u=ay if both else yy; w=f&rr(u,z,y0,y1,z0,z1,rad); p.put(w,BLACK,.3); i=f&rr(u,z,y0+.05,y1-.05,z0+.05,z1-.05,rad); p.glass(i,False,g); p.put(i&(z>z1-.32)&(yy>0),(150,146,130),.3); p.put(i&(z<z0+.20),(46,50,54),.35); return w
    hl=(z>3.36)
    if t=="c842":
        pane(.52,1.28,2.10,3.14); w=f&rr(ay,z,0,.42,1.55,3.22,.08); p.seam(w&~rr(ay,z,0,.39,1.58,3.19,.06),.45); pane(-.24,.24,2.22,3.06); p.put(f&rr(ay,z,0,.64,1.90,2.16,.04),(22,22,24),.7)
        L_=[(1.08,1.80,.11),(1.08,1.52,.11)]
    elif t=="c843":
        p.put(f&rr(ay,z,0,.50,1.72,3.24,.06),(28,29,32),.5); pane(.55,1.30,2.14,3.16); pane(-.26,.26,2.24,3.04); p.put(f&rr(ay,z,0,.64,1.86,2.10,.04),(20,20,22),.7); o=f&rr(ay,z,0,.34,3.38,3.58,.10); p.put(o,(26,28,30),.3); p.put(f&(np.hypot(ay,z-3.48)<.07),(214,212,200),.1)
        L_=[(.80,2.03,.10),(1.04,2.03,.10)]
    elif t=="c943":
        pane(.10,1.28,2.16,3.18); o=f&rr(ay,z,0,.36,3.34,3.56,.10); p.put(o,(34,36,38),.3); p.put(f&(np.abs(ay-.16)<.10)&(z>3.38)&(z<3.52),(196,194,184),.15); L_=[(.80,1.86,.11),(1.06,1.86,.11)]
    elif t=="c854":
        for y0,y1 in ((-.62,.62),): pane(y0,y1,2.24,3.14)
        w=(p.nx*end>.06)&(m<1.02)&rr(ay,z,.72,1.46,2.24,3.14,.10); p.put(w,BLACK,.3); i=(p.nx*end>.06)&(m<.98)&rr(ay,z,.77,1.45,2.29,3.09,.10); p.glass(i,False,(60,70,80)); p.put(i&(z>2.82)&(yy>0),(150,146,130),.3); L_=[(.72,1.58,.105),(.98,1.58,.105)]
    elif t=="g854":
        pane(.62,1.34,2.24,3.14); p.put(f&(ay<.52)&(z>1.10)&(z<3.28),O["dr"],.5); pane(.18,.46,2.05,3.10,.12); p.put(f&(ay<.12)&(z>1.6)&(z<3.28),(24,24,26),.8); L_=[(.80,1.58,.105),(1.05,1.58,.105)]
    elif t in("c851","g851"):                                           # M 286.1008: screens that run round the corners, a single lamp on either side
        g=(p.nx*end>.02)&(m<1.25); w=g&rr(ay,z,.46,1.46,2.14,3.06,.12); p.put(w,(26,28,31),.3); i=g&rr(ay,z,.51,1.45,2.19,3.01,.10); p.glass(i,False,(60,72,82)); p.put(i&(z>2.74)&(yy>0),(150,146,130),.3); p.put(i&(z<2.36),(46,50,54),.35)
        if t=="c851": pane(-.25,.25,2.48,3.06); p.seam(f&(np.abs(ay-.36)<.016)&(z>1.1)&(z<3.15),.45); p.seam(f&(ay<.014)&(z>1.1)&(z<2.42),.45)
        else: pane(.07,.32,2.10,3.06,.12); p.put(f&(np.abs(ay-.41)<.024)&(z>1.1)&(z<3.3),(24,24,26),.8); p.seam(f&(ay<.016)&(z>1.1)&(z<3.2),.4)
        D=np.hypot(ay-.86,z-1.62); p.seam(f&(D<.19)&(D>.165),.6); p.put(f&(D<.13),(70,70,72),.3); p.put(f&(D<.10),(226,52,44) if K["tailend"](end) else (246,240,214),.1); q=f&(yy<-.52)&(yy>-1.1); MK.text(p,f,yy,z,-1.24,1.86,.12,"M 286.1008",O["num"],width=.74,bold=.012); return [(.86,1.62)]
    elif t=="coach":
        p.put(f&(ay<.72)&(z>1.0)&(z<3.25),(38,36,38),.8); p.put(f&(ay<.42)&(z>1.05)&(z<3.05),(92,92,92),.6); p.put(f&(ay<.28)&(z>2.0)&(z<2.9),(40,46,52),.2); p.put(f&(np.abs(ay-1.15)<.07)&(z>1.44)&(z<1.60),(190,30,34),.1); return [(1.15,1.52)]
    else: p.put(f&(ay<.72)&(z>1.0)&(z<3.25),(38,36,38),.8); p.put(f&(ay<.40)&(z>1.05)&(z<3.05),(96,98,100),.6); p.put(f&(ay<.26)&(z>2.0)&(z<2.9),(40,46,52),.2); p.put(f&(np.abs(ay-1.15)<.07)&(z>1.44)&(z<1.60),(190,30,34),.1); return [(1.15,1.52)]
    if O["house"] and t in("c854","g854"): p.put(f&rr(ay,z,L_[0][0]-.16,L_[1][0]+.18,1.42,1.74,.04),O["house"]); p.seam(f&rr(ay,z,L_[0][0]-.16,L_[1][0]+.18,1.395,1.42,.01),.5)
    for i,(Y,Z,r) in enumerate(L_):
        D=np.hypot(ay-Y,z-Z); p.put(f&(D<r+.035),(24,25,28),.3); red=(i==1 if t!="c842" else i==0); lit=(246,240,214) if not K["tailend"](end) else (226,52,44); p.put(f&(D<r),lit if red==K["tailend"](end) else (196,196,190),.1)
    naj=LIV.startswith("najbrt"); no={"842":"842 030-9","843":"843 010-0","943":"80-29 007","854":"854 015-5","954":"954 102-0","954.2":"954 202-8"}[K["kind"]]
    if t=="c842":                                                       # ČD on the right above the lamps in the older paints, in the middle of the white today
        c=NAVY if LIV=="najbrt1" else WHITE; MK.text(p,f,yy,z,-1.26,1.93,.14,no,c if naj else (236,226,206),width=.72,bold=.012)
        cdlogo(p,f,yy,z,*((-.25,1.33,.29,NAVY) if LIV=="najbrt2" else (.70,1.90,.25,c if naj else (236,226,206))))
    elif t=="c843": MK.text(p,f,yy,z,-1.26,1.765 if naj else 1.66,.11,no,WHITE if naj else (40,34,34),width=.72,bold=.012); cdlogo(p,f,yy,z,-.25,1.32,.29,O["logo"])
    elif t=="c943": MK.text(p,f,yy,z,-1.20 if naj else -1.2,1.765 if naj else 1.70,.12,no,WHITE if naj else (40,34,34),width=.66,bold=.012); cdlogo(p,f,yy,z,-.25,1.36,.28,NAVY if naj else O["logo"])
    else: MK.text(p,f,yy,z,-1.10,1.82 if naj else 1.80,.13,no,WHITE if naj else (40,34,34),width=.72,bold=.012); cdlogo(p,f,yy,z,-.25,1.34 if naj else 1.38,.28,O["logo"])
    if t in("c842","c854","g854"): return [(np.mean([a[0] for a in L_]),np.mean([a[1] for a in L_]))]
    return [(np.mean([a[0] for a in L_]),L_[0][1])]

def paint(p):
    x,z=p.x,p.z; L=K["L"]; m=L-x; flank=p.flank; b=K["sec"] is S854; z0,z1=K["z"]; p.put(z>0,WHITE); O.clear(); O.update(lines(p)); O["dr"]=CHERRY if LIV=="polomaceny" else (O["door"] or CHERRY); roof=O["roof"]; gut=3.28
    top=(z>3.34)|((z>3.28)&flank&(not (LIV=="najbrt2"))); p.put(top,roof)
    for i,t in enumerate(K["ends"]):
        me=m if i==0 else x
        if t in("c842","c843","c943") and O["dome"]: reach=dict(c842=1.95,c843=1.40,c943=2.05)[t]; p.put((me<reach-.5*np.clip((3.9-z)/.6,0,1)*(t!="c843"))&(z>3.24),O["dome"])
        if t in("c854","g854"): p.put((me<1.9)&(z>3.34)&(z<3.40)&(LIV!="polomaceny"),O["roof"])
    for s in (1,-1):
        q=p.side(s)
        for a,b_ in K["W"]+(K.get("W1",[]) if s>0 else []): p.win(q,m,a+.06,b_-.06,z0,z1,.07,frame=.05,fcol=FRAME); a in K.get("plain",()) or a==6.35 or p.put(q&rr(m,z,a+.08,b_-.08,z1-.36,z1-.31,.01),FRAME,.4)
        for a,b_ in K["N"]+K.get("N1" if s>0 else "N2",[]): p.win(q,m,a+.05,b_-.05,z0,z1,.07,frame=.05,fcol=FRAME,lit=True)
        for a,b_,n,pas in K["D"]:
            bot=.62 if pas and K["sec"] is not S854 else (.80 if pas and K["kind"] in("054",) else 1.02); d=q&(m>a)&(m<b_)&(z>bot)&(z<3.20)
            if pas and O["door"]: p.put(d,O["door"],.4)
            elif pas and LIV=="polomaceny" and K["kind"]!="851": p.put(d,CHERRY,.4)
            p.seam(q&((np.abs(m-a)<.022)|(np.abs(m-b_)<.022))&(z<3.2)&(z>bot),.4); w=(b_-a)/n
            for k in range(n): c=a+w*(k+.5); p.win(q,m,c-min(.19,w*.3),c+min(.19,w*.3),1.95 if pas else 2.05,z1,.09,frame=.03,lit=bool(pas))
            if n>1: p.seam(q&(np.abs(m-(a+b_)/2)<.02)&(z<3.2)&(z>bot),.35)
            if not pas: p.put(q&(np.abs(m-b_-.09)<.022)&(z>1.1)&(z<2.0),(200,202,202),.3)
        for a,b_ in K["C"]: p.win(q,m,a,b_,z0+.06,z1+.02,.10,frame=.045,fcol=BLACK,lit=False)
        # lettering along the sill, logo, louvres
        p.put(q&(z>1.02)&(z<1.10)&(noise(m,z,.11,11)>.66),(118,122,126) if LIV.startswith("najbrt") else (196,180,150)); kind=K["kind"]; naj=LIV.startswith("najbrt")
        u=m if s>0 else L-m; at=lambda a:a if s>0 else L-a; col=NAVY if naj else (34,30,30) if LIV!="polomaceny" else (214,168,40); zc=1.50 if K["sec"] is not S854 else 1.56
        left,right={"842":(4.1,21.5) if naj else (5.0,20.3),"843":(4.2,17.72),"854":(3.3,19.9),"851":(3.3,19.9),"054":(4.45,20.05),"954":(5.2,21.7),"954.2":(5.2,21.7),"943":(3.2,17.45),"043":(3.06,16.64)}[kind]; a=at(left if s>0 else right)
        if kind=="851": MK.text(p,q,u,z,at(12.4)-.55,1.58,.17,"M 286.1008",col,width=1.1)
        elif not(kind=="842" and LIV=="najbrt1"):
            long=(naj and kind!="043") or kind=="843"; h=.36 if long else .42; cdlogo(p,q,u,z,a,zc-h/2,h,col)
            if long: MK.text(p,q,u,z,a+.74,zc-.11,.25,"České dráhy",col,width=1.33,bold=.012); p.word(q,u,a+.75,a+1.55,zc-.24,zc-.16,col,size=.05,much=.45)
        n={"842":"95 54 5 842 033-3","843":"95 54 5 843 010-0","854":"95 54 5 854 015-5","054":"50 54 21-29 217","954":"50 54 80-29 102","954.2":"50 54 80-29 202","943":"50 54 80-29 007","043":"50 54 24-29 007"}.get(kind)
        if n and not(kind=="842" and LIV!="najbrt2") and LIV!="polomaceny": c={"842":9.3,"843":15.8,"854":13.6,"054":9.5,"954":17.5,"954.2":17.5,"943":16.0,"043":4.6}[kind]; MK.text(p,q,u,z,at(c)-.75,1.13,.10,"CZ-ČD "+n,NAVY if naj else (226,214,190),width=1.5)
        for a_,b_,nl,pas in K["D"]:                                        # the 2 in its frame and small signs under it on the doors; beside the last window on the 054
            if not pas or kind=="851" or LIV=="polomaceny": continue
            w_=(226,230,236) if naj else (236,222,196); c=at((a_+b_)/2)+(.25*(b_-a_) if nl>1 else 0); top=1.74 if K["sec"] is not S854 else 1.80
            if kind=="054": c=at(2.93 if a_<9 else L-2.93); MK.digit(p,q,u,z,c,2,w_,2.50,2.80); p.put(q&(np.abs(u-c)<.09)&(np.abs(z-2.40)<.06),w_); continue
            e=q&(np.abs(u-c)<.13)&(z<top)&(z>top-.33); p.put(e&~((np.abs(u-c)<.105)&(z<top-.025)&(z>top-.305)),w_); MK.digit(p,q,u,z,c,2,w_,top-.28,top-.06); [p.put(q&(np.abs(u-c-X)<.045)&(np.abs(z-top+.42+.13*k)<.045),w_) for X in (-.06,.06) for k in range(3 if top<1.8 else 2)]
        if K["kind"] in("842","843","943"): v={"842":(11.4,11.8),"843":(14.7,15.2),"943":(10.2,10.6)}[K["kind"]]; w=q&(m>v[0])&(m<v[1])&(z>1.2)&(z<1.72); p.put(w&(np.mod(z,.09)<.045),(120,124,128) if LIV.startswith("najbrt") else (110,100,84))
        if kind in("842","854") and (not naj or (LIV=="najbrt1" and kind=="842")) and LIV!="polomaceny": c=12.75 if kind=="842" else 16.6; p.put(q&rr(m,z,c-.3,c+.3,1.50,1.68,.02),(160,40,30)); MK.text(p,q,u,z,at(c)-.26,1.55,.09,kind+" 005-1",(232,218,200),width=.52)
        if K["kind"]=="954.2": w=q&(m>17.56)&(m<22.4)&(z>3.14)&(z<3.30); p.thin(w,YEL)
        g={"854":[(1.55,4.75),(21.6,23.0)],"851":[(2.4,5.2)],"054":[(.95,1.95)],"954":[(23.0,23.85)],"954.2":[(23.0,23.85)]}.get(K["kind"],[])
        for a,b_ in g: w=q*0+((p.sg==s)&(m>a)&(m<b_)&(z>3.40)&(z<3.68)); w=w.astype(bool); louvre(p,w,z,.095); p.seam((p.sg==s)&(np.abs(z-3.54)<.3)&((np.abs(m-a)<.03)|(np.abs(m-b_)<.03)),.5)
        if K["kind"]=="843":
            for e_ in (m,x): w=(p.sg==s)&(e_>1.45)&(e_<2.25)&(z>3.42)&(z<3.70); louvre(p,w,z,.08)
    p.seam(flank&(np.abs(z-3.31)<.018),.55)
    for i,end in ((0,1),(1,-1)):
        me=m if end>0 else x; f=(p.nx*end>.42)&(me<1.6)&(z<3.95); tl=K["tailend"](end)
        for Y,Z in face(p,end,f,me):
            D=np.hypot((p.ay-Y)*.8,z-Z); key=(1,0,1) if tl else (0,0,1)
            if K["lamps"]=="one": key=(0,0,1)
            if tl or K["lamps"] in("one","cabs"): p.k[f&(D<.18)]=key; p.k[(p.nx*end>.10)&(p.nx*end<=.42)&(p.ay>1.15)&(np.abs(z-Z)<.13)]=np.array(key)*.5
    # roof: ribs along the shoulders, seams across
    dome=np.zeros_like(x,bool)
    for i,t in enumerate(K["ends"]):
        if t in("c842","c843","c943"): dome|=(m if i==0 else x)<2.0
    if K["sec"] is S842: r=(z>3.34)&~dome&(p.ay>.35); arc=np.arctan2(z-3.0,p.ay); p.c[r&(np.sin(arc*58)>.35)]*=.66
    elif K["sec"] is S843: r=(z>3.34)&(z<3.76)&(p.ay>1.0)&~dome; p.c[r&(np.sin(z*75)>.3)]*=.68; p.put((p.ay<.79)&(z>3.5)&~dome&(z<3.70),(44,46,50),.9)
    else: p.c[(z>3.34)&(np.abs(np.mod(x,1.45)-.7)<.03)]*=.84
    p.weather(3.30,light=O["light"],soot=[(L-10.6,.35,1.8,.6,O["soot"]),(L-15.2,-.3,2.0,.6,O["soot"]*.8),(L*.5,0,L*.4,.5,O["soot"]*.3)] if K["kind"] in("842","843","854","851") else [(L*.3,0,3.5,.9,O["soot"]*.35),(L*.7,0,3.5,.9,O["soot"]*.35)],ends=(1.0,L-1.0))
def cut(x,y,z):
    L=K["L"]; m=L-x; z0=K["sec"][1][0]; b=np.full_like(x,z0)
    return z<b
def skirts():
    """the walls come down at the doors of the 842 / 843 group"""
    for a,b,n,pas in K["D"]:
        if pas and K["sec"] is not S854:
            for s in (-1,1):
                box(K["L"]-b-.03,K["L"]-a+.03,s*1.42-.03,s*1.42+.03,.60,1.02,O["dr"] if O["door"] else CHERRY,.45); box(K["L"]-b,K["L"]-a,s*1.34-.12,s*1.34+.12,.50,.56,(56,56,56)); box(K["L"]-b,K["L"]-a,s*1.47-.02,s*1.47+.02,.49,.57,YEL,.5)
        elif pas:
            for s in (-1,1): box(K["L"]-b,K["L"]-a,s*1.34-.10,s*1.34+.10,.50,.56,(62,60,58)); box(K["L"]-b,K["L"]-a,s*1.34-.10,s*1.34+.10,.76,.82,(62,60,58)); (K["kind"]=="054" and box(K["L"]-b,K["L"]-a,s*1.41-.03,s*1.41+.03,.78,1.0,O["dr"],.45))

def car(kind,tail=None):
    """tail None = a car with lamps at both ends, False / True = a control car whose cab leads / trails"""
    def make():
        K.clear(); K.update(CARS[kind],kind=kind); L=K["L"]; t0,t1=K["ends"]; n0,n1=(WALL.get(t,K["n"]) for t in (t0,t1))
        if kind in("054","043"): K["tailend"]=lambda e:e<0; K["lamps"]="tail"
        elif tail is None: K["tailend"]=lambda e:e<0; K["lamps"]="cabs"
        else: K["tailend"]=lambda e:(tail if e>0 else True); K["lamps"]="one" ;
        def shape(t,z): a=ENDS[t]; return float(np.interp(z,a[0],a[1])),a[2],a[3],a[4]
        def fr(z): d,D,k,B=shape(t0,z); return L-n0-d,D,k,B
        def re(z): d,D,k,B=shape(t1,z); return n1+d,D,k,B
        hull(K["sec"],fr,re,(lambda p:(paint(p),tail is not None and p.k.__setitem__((p.x<3)&(p.k[...,2]>0)&(p.nx<-.05),0))),None); roof=O["roof"]; rc=tuple(int(min(255,c*1.1)) for c in roof); blue=(40,80,150) if LIV.startswith("najbrt") else (88,88,88)
        for i,(t,e) in enumerate(((t0,1),(t1,-1))):
            n=(n0,n1)[i]; X=lambda m:(L-m if e>0 else m); bx=lambda a,b,*r,**k:box(min(X(a),X(b)),max(X(a),X(b)),*r,**k); xe=X(0)
            rect=kind not in("954","954.2") or True; buffers(xe,e,z=1.05,y=.875,rect=t!="flat" and t!="coach",col=(50,51,53),reach=n-.02); hook(xe-e*.08,e,1.02)
            if t in("c851","g851"):
                bx(n+.02,n+1.1,-1.30,1.30,.52,1.0,tuple(int(c*.92) for c in CHERRY),.45,.10); hoses(X(n-.04),e)
                rim=CHERRY; d=tuple(int(c*.96) for c in roof); prim("cyl",(X(1.55),0,3.62),(1.55,1.26,.64),d,.5,axis="x"); prim("cyl",(X(.76),0,3.62),(.07,1.32,.70),rim,.45,axis="x"); prim("cyl",(X(.715),0,3.62),(.03,1.18,.56),(40,42,46),.6,axis="x"); prim("cyl",(X(.70),0,3.62),(.03,.40,.40),(128,132,134),.35,axis="x"); prim("cyl",(X(.685),0,3.62),(.02,.33,.33),(226,222,206),.1,axis="x"); [prim("cyl",(X(.70),y,3.62),(.03,.22,.22),(20,21,23),.5,axis="x") for y in (-.40,.40)]
            elif t in("c842","c843","c943","c854","g854"):
                plough(X(n+.02),e,O["plough"],YEL,top=.96,bottom=.22,depth=1.0,edge=.44 if "854" in t else .36); hoses(X(n-.04),e); bx(n+.05,n+.7,-1.25,1.25,.72,1.0,(30,30,31))
            else:
                g=(n+.02)/7; [bx(g*k,g*k+g,-.68-.03*(k%2),.68+.03*(k%2),1.05,3.28+.03*(k%2),(34,35,37) if k%2 else (54,55,58),.9) for k in range(7)]      # the rubber gangway reaches the buffer faces, two of them touch
            if t=="c842":
                d=O["dome"]; bx(.80,1.30,-.30,.30,3.60,3.94,d,.4,.05); prim("cyl",(X(.79),0,3.78),(.03,.34,.20),(28,30,32),.3,axis="x"); prim("cyl",(X(.775),0,3.78),(.02,.14,.14),(216,214,202),.1,axis="x"); bx(1.75,2.95,-.52,.52,3.90,4.14,O["ac"],.45,.05)
                for s in (-1,1): horn(X(1.5),s*.72,3.90,e);
                prim("cyl",(X(1.15),.45,4.05),(.03,.03,.5),blue,.5)
                for s in (-1,1): box(min(X(.95),X(1.07)),max(X(.95),X(1.07)),s*1.58-.10,s*1.58+.10,2.30,2.72,(24,25,28),.5,.03)
            if t in("c843","c943"):
                if t=="c843": bx(n+.43,1.50,-.83,.83,3.55,3.925,O["dome"],.4,.02)
                for s in (-1,1): horn(X(1.25),s*.30,4.0 if t=="c843" else 3.98,e); box(min(X(.98),X(1.10)),max(X(.98),X(1.10)),s*1.56-.10,s*1.56+.10,2.45,2.85,(24,25,28),.5,.03)
            if t in("c854","g854"):
                d=tuple(int(c*.92) for c in roof); prim("cyl",(X(1.36),0,3.47),(1.10,.90,.90),d,.5,axis="x"); prim("cyl",(X(.80),0,3.47),(.03,.78,.78),(40,42,46),.5,axis="x"); prim("cyl",(X(.78),0,3.62),(.03,.40,.40),(20,22,24),.3,axis="x"); prim("cyl",(X(.76),0,3.62),(.02,.24,.24),(226,222,206),.1,axis="x")
                if t=="c854" and O["ac"]: bx(1.25,2.55,-.66,.66,3.86,4.10,O["ac"],.5,.06); [bx(1.32+.13*k,1.38+.13*k,-.55,.55,4.10,4.115,(36,38,42)) for k in range(9)]
                if t=="g854": bx(.42,.75,-1.22,1.22,3.26,3.44,(66,68,70),.6,.04)
            bogie(X((L-K["piv"])/2),2.4)
        skirts(); box(3.0,L-3.0,-1.1,1.1,.72,1.0,(22,21,21))
        c=L/2; rng=np.random.default_rng(3); u=c-K["piv"]/2+2.0
        while u<c+K["piv"]/2-2.6:                                     # engines, batteries and tanks between the bogies
            w=rng.uniform(.9,2.0); h=rng.uniform(.30,.48)
            for s in (-1,1): g=int(rng.uniform(44,74)); box(u,u+w,s*.98-.30,s*.98+.30,h,1.0,(g,g-2,g-5),.8,.03)
            u+=w+rng.uniform(.15,.5)
        if kind=="843":                                                # resistors and converters in the trough of the roof
            for a,b_ in ((3.0,5.0),(5.2,7.2),(7.4,9.4)): box(L-b_,L-a,-.62,.62,3.64,3.96,(52,50,46),.9); [box(L-b_+.12+.24*k,L-b_+.20+.24*k,-.56,.56,3.95,3.985,(112,106,96),.6) for k in range(8)]
            for a,b_ in ((12.2,13.4),(17.2,19.0),(19.6,21.4)): box(L-b_,L-a,-.55,.55,3.64,3.94,(84,86,88),.7,.04)
            prim("cyl",(L-15.2,.2,3.85),(.26,.26,.42),(92,84,74),.6); prim("cyl",(L-10.8,-.2,3.85),(.26,.26,.42),(92,84,74),.6)
        elif kind in("842","854","851"):
            tp=3.98 if kind=="842" else 3.90
            for a,y in ((10.6,.25),(15.2,-.25)): prim("cyl",(L-a,y,tp+.04),(.26,.26,.24),(96,86,74),.6)
            box(L-9.2,L-8.4,-.4,.4,tp-.03,tp+.08,rc,.5,.03); box(L-17.4,L-16.6,-.35,.35,tp-.03,tp+.08,rc,.5,.03)
        else:
            tp=3.98 if K["sec"] is S842 else 3.90
            for a in np.arange(4.5,L-3,4.2): box(a-.28,a+.28,.15,.45,tp-.04,tp+.06,rc,.5,.02)
    return make

ROWSET={"ceske-drahy/842":[("842",None,False),("054",None,False),("954",True,True),("954",False,False),("954.2",True,True),("954.2",False,False)],
        "ceske-drahy/843":[("843",None,False),("043",None,False),("943",True,True),("943",False,False)],"ceske-drahy/854":[("854",None,False)],"kzc/851":[("851",None,False)]}
if __name__=="__main__":
    rows=[(k,t,u) for k,t,u in ROWSET[FAM]]
    if "KIND" in os.environ: rows=[(os.environ["KIND"],None if os.environ["KIND"] in("842","843","854","851","054","043") else False,False)]
    L0=CARS[rows[0][0]]["L"]
    run([(car(k,t),CARS[k]["L"],u) for k,t,u in rows],check=dict(side=(L0/2,2.0,27),photos=[("front",(L0+7,-5.5,1.8),(L0-3.0,-.1,2.1),42),("left",(L0+7,6.5,1.9),(L0-3.4,.2,2.1),42),("roof",(L0+26,16,22),(L0/2+1,0,2),70),("rear",(-8,6.0,2.2),(3.0,0,2.2),42)]))

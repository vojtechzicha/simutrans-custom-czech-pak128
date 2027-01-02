# ČKD Tatra T3 and all that was made of it: T3, T3SUCS, T3R.P, T3R.PV, T3R.EV, T3R, T3G, T3P, T3M.2-DVC, T3M.3, T3M.04, and its elder brother T2 / T2R.
# Body 14.0 m, 2.5 m wide, 3.05 m high, bogies 6.4 m apart. Doors, windows and the 0.65 m between two coupled cars off the view straight from above
# "Ostrava, Tatra T3R.P 1008+991 from top", the left side solved by perspective from "Historická Tatra T3 752 v Ostravě - pohled zleva"; face after
# "Ostrava, Tatra T3R.P č. 949" and "Historická Tatra T3SUCS 987 v Ostravě"; paints after the photographs named at each (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
PLF=FAM.endswith(("plf","slf")); K3=FAM=="dpmb/k3r_n"; B=28.65 if K3 else 15.1 if PLF else 14.0; G0=.325 if not (PLF or K3) else .50 if PLF else .35; J=(10.2,18.45) if K3 else (); LT=B+2*G0                                                   # coupled, each car takes 14.65 m; mm = metres from the front of the body
SEC=polysec([(1.20,.33),(1.235,.70),(1.25,1.0),(1.25,1.65),(1.205,2.50),(1.16,2.66),(1.04,2.82),(.80,2.94),(.42,3.02),(0,3.05)])
NZ=[.33,.60,.74,.84,1.60,1.72,2.50,2.64,2.84,2.98,3.05]; NM=[.55,.14,.02,.06,.08,.12,.47,.52,.66,1.0,1.7]
ANG=FAM in("dpmb/t3r","dpmb/k3r_n")                                                     # the angular face of the Brno T3R
if ANG: NZ=[.33,.60,.74,.90,1.55,1.66,2.50,2.62,2.82,2.98,3.05]; NM=[.40,.10,.02,.04,.08,.12,.40,.44,.56,.92,1.6]
M0,M1,TP=2.2,2.5,.17                                                          # the body narrows from the inner edge of the end doors to its ends, 17 cm a metre: seen from above on 1008 + 991, measured in measure/tatra3.py
def taper(m): mm=m-G0; return 1-TP*np.maximum(0,np.maximum(M0-mm,M1-B+mm))/1.25
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.33),3.05)]))[0]),*((.56,3.0,.04) if not ANG else (.46,3.0,.12)))
def dip(mm,hi,lo,k=.55): return hi if DIP is None else np.interp(mm,[DIP[0]-.15,DIP[0]-.15+k,DIP[1]+.15-k,DIP[1]+.15],[hi,lo,lo,hi])       # a line that goes down with the floor
W0,W1=1.73,2.54; BELT=1.65; LOW=.735                                         # windows, the belt under them, the line over the skirt
DOORS=[(.76,2.14),(6.80,8.17),(11.50,12.86)]; RW=[(2.25,3.59),(3.73,5.05),(5.20,6.64),(8.34,9.75),(9.91,11.32)]
LW=[(1.24,2.62),(2.78,4.12),(4.25,5.58),(5.73,7.05),(7.21,8.52),(8.69,10.0),(10.17,11.46),(11.66,12.74)]; LR=LL=[]; DIP=None; BOG=(3.8,10.2)
if PLF:                                                                    # the low floor in the middle: 1.1 m longer, windows and door reaching down (a7 "Liberec tram 2022 7", a6 "Liberec tram 2022 3")
    DOORS=[(.78,2.14),(6.86,8.24),(12.32,13.70)]; RW=[(2.30,3.62),(3.74,5.06),(9.98,11.0),(11.12,12.16)]; LR=[(5.30,6.66),(8.42,9.76)]; LW=[(1.24,2.62),(2.78,4.10),(4.24,5.24),(9.86,11.1),(11.26,12.5),(12.66,13.84)]; LL=[(5.42,6.80),(6.92,8.18),(8.30,9.68)]; DIP=(5.0,10.1); BOG=(3.8,11.3)
if K3:                                                                     # two halves of a T3 with a low middle section between them, K3R-N
    h=lambda l:[(28.65-b,28.65-a) for a,b in l][::-1]; DOORS=[(.78,2.14),(6.42,7.78),(13.65,15.0),(20.87,22.23),(26.05,27.43)]; RW=[(2.30,3.62),(3.74,5.06),(5.14,6.30),(7.94,9.55)]; RW=RW+[(19.1,20.72),(22.37,23.55),(23.63,24.90)]; LR=[(11.9,13.5),(15.15,16.75)]; LW=[(1.24,2.62),(2.78,4.12),(4.25,5.58),(5.73,7.05),(7.21,8.52),(8.69,9.60)]; LW=LW+h(LW); LL=[(11.9,13.42),(13.56,15.09),(15.23,16.75)]; DIP=(11.75,16.9); BOG=(3.8,10.2,18.45,24.85)
def arch(mm,z): return (z<.60)&(np.minimum.reduce([np.abs(mm-b) for b in BOG])<1.10-.3*np.clip((z-.45)/.15,0,1))
S=dict(frame=(198,200,198),doors="fold",roofcol=(92,96,98),led=True,lamps="round",bumper=None,louvre=True)                                        # what a livery may change
def body(livery):
    def paint(p,m,k):
        mm=m-G0; z,ay,f=p.z,p.ay,p.flank; R=p.side(-1); Lf=p.side(1); o=dict(S); o.update(livery(p,mm) or {}); seen=np.where(p.y>0,mm,B-mm)
        end=(mm<1.3)|(mm>B-1.3); fr=mm<B/2; ne=np.minimum(mm,B-mm)
        for a,b in DOORS:
            if a<1: q=R&(mm<b+.1)
            else: q=R
            (leafdoor if o["doors"]=="fold" else leafdoor)(p,q,mm,a,b,.36,2.56,o["door"],4,glass=(.30,2.42),frame=o.get("doorframe"),joint=(34,36,40),pad=.082); p.put(q&(mm>a+.02)&(mm<b-.02)&(np.abs(z-1.42)<.07),o["door"]); p.put(q&(mm>a)&(mm<b)&(z<.43),(206,176,60))
        for s,l in ((R,LR),(Lf,LL)):
            for a,b in l:                                                  # the low windows, their lower corners cut off at the ends of the low floor
                c=.34*np.clip(.5-(mm-a),0,.5)*2*(a<DIP[0]+.6)+.34*np.clip(.5-(b-mm),0,.5)*2*(b>DIP[1]-.6); q=s&rr(mm,z,a,b,.86,W1+.03,.10)&(z>.86+c); p.put(q,RUBB,.4); p.glass(s&rr(mm,z,a+.05,b-.05,.92,W1,.08)&(z>.93+c),True); p.put(s&(mm>a+.05)&(mm<b-.05)&(np.abs(z-2.26)<.018),o["frame"])
        for s,l in ((R,RW),(Lf,LW)):
            for a,b in l: p.win(s,mm,a+.03,b-.03,W0,W1,.06,frame=.035,fcol=RUBB,lit=True); p.put(s&(mm>a+.05)&(mm<b-.05)&(np.abs(z-2.26)<.018),o["frame"]); p.put(s&(np.abs(mm-(a+b)/2)<.016)&(z>2.26)&(z<W1),o["frame"])
        if o["louvre"]: l0=7.1 if not PLF else 11.2; q=Lf&rr(mm,z,l0,l0+1.4,.90,1.42,.05); p.seam(q,.86); p.seam(Lf&rr(mm,z,l0+.1,l0+1.3,.98,1.34,.03)&(np.mod(z,.09)<.045),.6)
        (ends_ang if ANG else ends)(p,mm,o)
        rb=z>2.72; p.c[rb&(np.abs(np.mod(mm,1.55)-.8)<.014)]*=.86; p.weather(2.70,dirt=.8,light=.10,soot=[(LT-G0-3.3,0,1.3,.7,.55)],ends=(1.3,LT-1.3))
    return paint
def ends(p,mm,o):
    """the wrapped windscreen, the display over it, lamps and bumper; the rear is the same face with one pane and red lamps"""
    z,ay=p.z,p.ay; bp=o.get("bumper")
    for e in (1,-1):
        d=mm if e>0 else B-mm; s=(d<1.10)&(p.nx*e>.02)|(d<.95); yy=p.y*e; n=np.interp(z,NZ,NM); v=d; w=rr(v,z,-9,.98,1.68,2.51,.20)&(d<1.2); p.put(w,RUBB); i=rr(v,z,-9,.92,1.74,2.45,.16)&(d<1.2)&~((d>.48)&(d<.54)&(ay>.90)); p.glass(i,False,(62,72,80)); p.put(i&(z>2.24)&(ay<1.0),(138,148,152),.3); p.put(i&(z<1.86)&(ay<.85),(40,46,52),.3)
        p.put(w&(d<.75)&(np.abs(ay-.695)<.024)&(z>1.70)&(z<2.54),RUBB)                     # the two posts of the windscreen
        if e>0: [p.put(i&(np.abs(yy-k*.22-(z-1.75)*k*.42)<.020)&(z<2.20),(12,12,14)) for k in (-1,1)]
        g=(p.nx*e>.5); dz=(2.64,2.84)
        if o["led"] and not FAM.endswith("dvc"): q=g&(d<1.2)&(ay<(.62 if e>0 else .30))&(z>dz[0])&(z<dz[1]); p.put(q,(20,21,23),.25); led(p,q,yy,z,(-.60 if e>0 else -.28),(.60 if e>0 else .28),dz[0]-.03,dz[1]+.03,bg=(20,21,23),col=o.get("ledcol",(214,206,92)))
        if bp is not None: p.put((d<1.15)&(z>.74)&(z<.87),bp,.4)
        p.put((p.nx*e>.15)&(d<1.3)&(ay<.84)&(z<.70),(30,31,33),.8)
        zl=1.10; lk=(p.nx*e>.3)&(z<1.4)&(d<.8)
        p.put(lk&(np.hypot(ay-.545,z-zl)<.135),(150,154,156),.3)
        if e>0: light(p,1,lk,np.hypot(ay-.545,z-zl),.10); p.put(lk&(np.hypot((ay-.90)*1.3,z-zl)<.075),(222,120,40),.2); tcorner(p,1,1,d+G0,zl)
        else: p.put(lk&(np.hypot(ay-.545,z-zl)<.135),(70,24,26)); light(p,-1,lk,np.hypot(ay-.545,z-zl),.11); tcorner(p,-1,-1,d+G0,zl)
        fn=o.get("face"); fn and fn(p,g&(d<1.0),yy,z,e)
def ends_ang(p,mm,o):
    """the angular masks of Brno's T3R and K3R-N: a raked windscreen in a red frame, rectangular lamps, a dark cab window behind"""
    z,ay=p.z,p.ay; RD,WT=(192,30,34),(214,216,217)
    for e in (1,-1):
        d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.40)&(d<1.3); s=(d<1.08)
        p.put(s&(d>.60)&(z>1.60)&(z<2.60),(52,58,62),.3); p.glass(s&(d>.66)&(d<1.02)&(z>1.68)&(z<2.52)&p.flank,False,(58,68,76))
        q=(g|(d<.62))&(z>1.30); p.put(q,RD); w=g&rr(yy,z,-.99,.99,1.34,2.78,.06); p.put(w,(40,44,47),.3); i=g&rr(yy,z,-.94,.94,1.52,2.74,.05); p.glass(i,False,(62,72,80)); p.put(i&(z>2.42),(34,38,40),.3); p.put(i&(z<1.84)&(ay<.8),(112,120,124),.3)
        e>0 and led(p,i,yy,z,-.66,.66,2.44,2.70,bg=(34,38,40),col=AMB); e>0 and p.put(i&(np.abs(yy-.10-(z-1.52)*.70)<.022)&(z<2.3),(14,14,16))
        p.put((g|(d<.62))&(z>1.05)&(z<1.34),WT); p.put((g|(d<.70))&(z<=1.05)&(z>.70),RD); p.put((g|(d<.95))&(z<=.70),WT)
        lk=g&(z<1.32)&(z>1.06)&(ay>.44)&(ay<.92); p.put(lk,(70,74,78),.2); light(p,e,lk,np.maximum(np.abs(ay-.68)*.55,np.abs(z-1.19)),.095); tcorner(p,e,e,d+G0,1.19,.70,1.15,.10)
# ---------------------------------------------------------------- the liveries: each paints the walls and returns what differs
def zones(p,mm,roof,up,mid,low,line=None,lw=.09,cant=2.64):
    """roof, round the windows, the white field, the skirt and the line over it"""
    z=p.z; p.put(z>0,mid); b=dip(mm,BELT,.82); l=dip(mm,LOW,.46); p.put(z>b,up); p.put(z<l,low); line and p.put((z>l-.02)&(z<l+lw),line); p.put(z>cant,roof)
def dpo(p,mm):                                                             # Ostrava: blue, white, orange doors
    BL=(30,96,166); zones(p,mm,BL,BL,(214,217,219),BL,BL,.10); p.word(p.flank,np.where(p.y>0,mm,B-mm),9.0,9.9,1.2,1.4,(40,60,90),size=.08); return dict(door=(226,150,30),face=logo_dpo,bumper=BL,frame=(150,154,158))
def logo_dpo(p,g,y,z,e): p.put(g&(np.abs(np.hypot(y+.20,z-1.34)-.07)<.028)|g&(np.abs(y+.13)<.018)&(z>1.27)&(z<1.48)|g&(np.abs(np.hypot(y,z-1.34)-.07)<.028)|g&(np.abs(y+.07)<.018)&(z>1.16)&(z<1.40),(24,40,90)); p.put(g&(np.abs(np.hypot(y-.20,z-1.34)-.07)<.028),(60,160,210))
def dpmo(p,mm):                                                            # Olomouc: white between red lines, blue skirt, red doors, silver roof
    RD=(196,30,40); zones(p,mm,(150,156,164),RD,(216,218,220),(34,44,120),RD,.10,2.58); return dict(door=RD,bumper=RD,face=lambda p,g,y,z,e: p.word(g,y,-.30,.34,1.28,1.42,RD,size=.06,much=.35),ledcol=(170,190,120))
def dpmlj(p,mm):                                                           # Liberec: green round the windows, white, an orange line, green skirt, orange doors
    GR=(24,104,78); zones(p,mm,(176,182,178),GR,(214,216,212),GR,(214,140,44),.07,2.62); p.put((p.z>2.62)&(p.z<2.74),GR); return dict(door=(216,140,44),bumper=(30,34,34),frame=(170,176,172))
def most(p,mm):                                                            # Most: yellow ends, red and black between, yellow doors
    Y,RD=(232,196,30),(196,32,34); z=p.z; zones(p,mm,(74,76,78),RD,Y,RD,None); e=np.minimum(mm,B-mm); p.put((e<1.12)&(z>LOW),Y); p.put((z>2.64)&(e<1.5),Y); return dict(door=Y,bumper=(70,76,88),ledcol=(120,210,120))
def dppr(p,mm):                                                            # Prague red and cream: cream roof ends, pillars and skirt, grey roof between
    CR,RD=(224,214,182),(188,34,30); zones(p,mm,(112,114,113),CR,RD,CR,None,cant=2.66); e=np.minimum(mm,B-mm); p.put((p.z>2.60)&(e<1.9-.5*np.clip((p.z-2.7)/.3,0,1)),CR); p.word(p.flank,np.where(p.y>0,mm,B-mm),4.6,5.3,1.10,1.34,(224,214,186),size=.07); return dict(door=(150,154,156) if not PLF else (74,78,82),bumper=(34,35,37),frame=(198,200,196),ledcol=AMB)
def dppw(p,mm):                                                            # wine and silver; the low-floor car has silver rays round its middle and a V on its nose
    SI,WI=(172,176,181),(146,26,46); zones(p,mm,(146,150,156),SI,WI,SI,None,cant=2.62); z=p.z
    if PLF:
        w=3.9*np.clip((z-.34)/1.25,0,1); p.put(p.flank&(np.abs(mm-7.55)<w)&(z<BELT)&(np.mod(z-.42,.21)<.085),SI)                     # silver stripes that run to a point under the low floor
        e=np.minimum(mm,B-mm); p.put((e<.75)&(z<BELT)&(z>LOW)&(np.hypot(p.ay-.66,z-1.10)>.36+.20*(z<1.0)),SI)
    return dict(door=(96,100,106),bumper=(44,46,50),frame=(196,199,203),ledcol=AMB)
def unifik(p,mm):                                                          # Brno: light grey roof, dark grey window band, a white line under it, red, white skirt
    DG,RD,WT=(70,74,80),(184,28,38),(214,216,217); zones(p,mm,(162,166,169),DG,RD,WT,None,cant=2.62); p.put((p.z>1.53)&(p.z<BELT),WT)
    if ANG: e=np.minimum(mm,B-mm); z=p.z; l=1.53-.48*np.clip((2.3-e)/1.5,0,1); p.put((e<2.3)&(z>l)&(z<BELT),DG*1 if False else (70,74,80)); p.put((e<2.3)&(z>l-.0)&(z<l+.17),WT); p.put((e<2.3)&(z<=l)&(z>LOW),RD)
    return dict(door=(150,155,159) if FAM.endswith(("t3g","t3p")) else (62,66,71),bumper=(34,36,38),ledcol=AMB)
def pmdp(p,mm):                                                            # Plzeň: yellow, a grey window band, the white line dipping with the floor
    YE,GB,WT=(222,170,18),(92,102,108),(218,220,218); z=p.z; p.put(z>0,YE); b=dip(mm,1.55,.80); e=np.minimum(mm,B-mm); p.put((z>b)&(z<2.60)&(e>1.06),GB); l=dip(mm,.62,.40); p.put((z>l-.0)&(z<l+.16),WT); return dict(door=(108,116,121),bumper=(60,64,68),ledcol=AMB)
LIV_={"dppcervenokremova":dppr,"dppvinovostribrna":dppw,"dpmbsedobilocervena":unifik,"pmdpzlutosedobila":pmdp,"dpomodrozluta":dpo,"dpmobilomodrocervena":dpmo,"dpmljzelenobila":dpmlj,"mostzlutocervena":most}
# ---------------------------------------------------------------- roof
def roof(single,ac=None,res=False,plate=None,pan=None):
    """single arm or diamond, the air conditioning of the cab (its colour), the brake resistors of the T3M, the old lit number box"""
    def f(k,at,on):
        rc=(70,74,78); pc=pan or (170,136,36)
        if K3: [trap(at(m+G0+.9),at(m+G0-.9),.46,3.00,3.22,(122,128,132),.10,.08) for m in (6.6,13.2,15.6,21.2,23.6) if on(m+G0)]
        if k: return
        for m in ((1.9,5.7,8.2,11.6) if not PLF else (1.9,5.4,12.6))[:3 if K3 else 4]: trap(at(m+G0+.36),at(m+G0-.36),.34,3.00,3.10,rc,.08,.10)
        x=at(G0+3.35); (pantograph(x,1,3.02,TWIRE,col=pc,w=.72,reach=1.35) if single else diamond(x,3.02,TWIRE,col=pc,w=.70))
        if ac:
            x0,x1=at(G0+1.75),at(G0+.95); FAM=="dpp/t3r_p" and trap(x0-.05,x1+.05,.48,2.96,3.06,(188,34,30),.06,.06); trap(x0,x1,.44,2.98,3.18,ac,.10,.12)
        if res: box(at(G0+10.9),at(G0+9.4),-.52,.52,3.02,3.24,(128,132,134),.7,.04)
        if plate: box(at(G0+.74),at(G0+.62),-.22,.22,2.86,3.10,plate,.4,.02)
        if PLF: box(at(G0+8.6),at(G0+6.2),-.50,.50,3.02,3.20,(124,128,130),.7,.04)
        rod((at(G0+.9),-1.0,2.84),(at(G0+2.9),-.70,3.03),.035,(60,62,64))
    return f
def below(k,at,on):
    if k==0: coupler(at(G0-.02),1,.50,.9)
    if k==len(J): coupler(at(LT-G0+.02),-1,.50,.9)
    for s in (-1,1) if k==0 else (): box(at(G0+.66),at(G0+.58),s*1.26-.11,s*1.26+.11,1.92,2.24,(24,25,27),.5,.02)
def spec():
    op,n=FAM.split("/"); lv=LIV_[LIV]; W_=(206,210,212); single=n in("t3","t3r","t3r_ev","t3r_slf","k3r_n") or (op,n) in(("dpmb","t3r_pv"),("pmdp","t3r_plf"))
    ac={("dpo","t3"):W_,("dpmo","tatra_t3rp"):(120,126,132),("dpp","t3r_p"):W_,("dpmb","t3r_pv"):W_,("dpmb","t3r_ev"):W_,("dpmb","t3r"):W_,("dpmb","k3r_n"):W_,("dplj","t3r_plf"):W_,("dplj","t3r_slf"):W_,("dplj","t3r_pv"):W_,("pmdp","t3r_plf"):W_}.get((op,n))
    return dict(cuts=(0,*(G0+j for j in J),LT),sec=SEC,front=nose,taper=taper,floor=(.34,.50,.84),paint=body(lv),bogies=[(G0+b,1.9,.70) for b in BOG],roof=roof(single,ac,n=="t3m2_dvc",(44,74,140) if n=="t3m2_dvc" else None),below=below,cut=lambda m,y,z: arch(m-G0,z)|(z<.72)&(np.abs(y)<.84)&((m-G0<1.2)|(m-G0>B-1.2)))
if __name__=="__main__": go(rows(spec()))

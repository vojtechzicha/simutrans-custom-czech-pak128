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
if ANG: NZ=[.33,.84,.88,1.14,1.18,1.45,1.54,2.92,2.98,3.05]; NM=[.02,-.16,-.19,-.19,-.17,-.15,-.06,.20,.22,1.1]                   # measure/t3r_face.py: it stands 19 cm before the round one
if K3: NZ=[.33,.60,.76,1.10,1.13,1.30,1.47,2.98,3.02,3.05]; NM=[.06,.01,.0,.0,.03,.06,.12,.42,.44,1.2]                            # measure/k3rn.py
M0,M1,TP=2.2,2.5,.17                                                          # the body narrows from the inner edge of the end doors to its ends, 17 cm a metre: seen from above on 1008 + 991, measured in measure/tatra3.py
def taper(m): mm=m-G0; return 1-TP*np.maximum(0,np.maximum(M0-mm,M1-B+mm))/1.25
def nose(z): return (G0+float(pchip(NZ,NM,np.array([min(max(z,.33),3.05)]))[0]),*((.56,3.0,.04) if not ANG else (.20,2.6,.16)))
def dip(mm,hi,lo,k=None):
    k=k or (.85 if K3 else .55); return hi if DIP is None else np.interp(mm,[DIP[0]-.15,DIP[0]-.15+k,DIP[1]+.15-k,DIP[1]+.15],[hi,lo,lo,hi])       # a line that goes down with the floor
W0,W1=1.73,2.54; BELT=1.65; LOW=.735                                         # windows, the belt under them, the line over the skirt
DOORS=[(.76,2.14),(6.80,8.17),(11.50,12.86)]; RW=[(2.25,3.59),(3.73,5.05),(5.20,6.64),(8.34,9.75),(9.91,11.32)]
LW=[(1.24,2.62),(2.78,4.12),(4.25,5.58),(5.73,7.05),(7.21,8.52),(8.69,10.0),(10.17,11.46),(11.66,12.74)]; LR=LL=[]; DIP=None; BOG=(3.8,10.2)
if PLF:                                                                    # the low floor in the middle: 1.1 m longer, windows and door reaching down (a7 "Liberec tram 2022 7", a6 "Liberec tram 2022 3")
    DOORS=[(.78,2.14),(6.86,8.24),(12.32,13.70)]; RW=[(2.30,3.62),(3.74,5.06),(9.98,11.0),(11.12,12.16)]; LR=[(5.30,6.66),(8.42,9.76)]; LW=[(1.24,2.62),(2.78,4.10),(4.24,5.24),(9.86,11.1),(11.26,12.5),(12.66,13.84)]; LL=[(5.42,6.80),(6.92,8.18),(8.30,9.68)]; DIP=(5.0,10.1); BOG=(3.8,11.3)
if K3:                                                                     # two halves of a T3 with a low middle section between them, K3R-N
    h=lambda l:[(28.65-b,28.65-a) for a,b in l][::-1]; DOORS=[(.76,2.14),(6.80,8.17),(13.65,15.0),(20.48,21.85),(26.51,27.89)]; RW=[(2.25,3.59),(3.73,5.05),(5.20,6.64),(8.34,9.60)]; RW=RW+h(RW); LR=[(11.9,13.5),(15.15,16.75)]; LW=[(1.26,2.75),(3.00,4.16),(4.34,5.45),(5.60,6.72),(6.85,8.17),(8.33,9.46)]; LW=LW+[(10.85,11.98),(16.67,17.80)]+h(LW); LL=[(12.14,13.44),(13.56,15.09),(15.21,16.51)]; DIP=(12.2,16.45); BOG=(3.8,10.2,18.45,24.85)
def arch(mm,z): return np.zeros_like(mm,bool) if K3 else (z<.60)&(np.minimum.reduce([np.abs(mm-b) for b in BOG])<1.10-.3*np.clip((z-.45)/.15,0,1))
S=dict(frame=(198,200,198),doors="fold",roofcol=(92,96,98),led=True,lamps="round",bumper=None,louvre=True)                                        # what a livery may change
def body(livery):
    def paint(p,m,k):
        mm=m-G0; z,ay,f=p.z,p.ay,p.flank; R=p.side(-1); Lf=p.side(1); o=dict(S); o.update(livery(p,mm) or {}); seen=np.where(p.y>0,mm,B-mm)
        end=(mm<1.3)|(mm>B-1.3); fr=mm<B/2; ne=np.minimum(mm,B-mm)
        for a,b in DOORS:
            if a<1: q=R&(mm<b+.1)
            else: q=R
            (leafdoor if o["doors"]=="fold" else leafdoor)(p,q,mm,a,b,.36,2.56,o["door"] if a<1 else o.get("door2",o["door"]),4,glass=(.30,2.42),frame=o.get("doorframe"),joint=(34,36,40),pad=.082); p.put(q&(mm>a+.02)&(mm<b-.02)&(np.abs(z-1.42)<.07),o["door"]); p.put(q&(mm>a)&(mm<b)&(z<.43),(206,176,60))
        for s,l in ((R,LR),(Lf,LL)):
            for a,b in l:                                                  # the low windows, their lower corners cut off at the ends of the low floor
                c=.34*np.clip(.5-(mm-a),0,.5)*2*(a<DIP[0]+.6)+.34*np.clip(.5-(b-mm),0,.5)*2*(b>DIP[1]-.6); y=1.28 if K3 and s is Lf else .86; q=s&rr(mm,z,a,b,y,W1+.03,.10)&(z>y+c); p.put(q,RUBB,.4); p.glass(s&rr(mm,z,a+.05,b-.05,y+.06,W1,.08)&(z>y+.07+c),True); p.put(s&(mm>a+.05)&(mm<b-.05)&(np.abs(z-2.26)<.018),o["frame"])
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
    """the angular masks of Brno: a leaning windscreen in a red frame, its foot a dark strip, a white band with the lamps, a red bumper; the T3R is open round the coupler, the K3R-N has a white apron"""
    z,ay=p.z,p.ay; RD,WT,DG=(192,30,34),(214,216,217),(44,49,52); zb,zs,zg=(.77,1.10,1.44) if K3 else (.86,1.16,1.46)                # the bumper from zb to zs, the lamps up to zg
    for e in (1,-1):
        d=mm if e>0 else B-mm; yy=p.y*e; g=(p.nx*e>.40)&(d<1.0); s=(d<.80)
        q=s&(z>zg-.10)&(z<2.58); p.put(q&~g,DG,.3); p.glass(s&~g&(d>.16+.20*np.clip((z-1.5)/1.1,0,1))&(d<.72)&(z>1.56)&(z<2.52)&p.flank,False,(58,68,76))          # the window beside the driver
        w=.89-.12*np.clip((z-1.5)/1.45,0,1); p.put((g|(d<.20+.25*np.clip((z-1.5)/1.45,0,1)))&(z>zg-.16),RD); p.put(g&(ay<w-.05)&(z>zg-.16)&(z<2.95),DG,.3); i=g&(ay<w-.08)&(z>zg+.10)&(z<2.92); p.glass(i,False,(62,72,80)); p.put(i&(z>2.56),(34,38,40),.3); p.put(i&(z<1.90)&(ay<.66),(112,120,124),.3)
        if e>0: led(p,i,yy,z,-.56,.56,2.60,2.84,bg=(34,38,40),col=AMB); p.put(i&(np.abs(yy+.10+(z-1.54)*.55)<.022)&(z<2.3),(14,14,16))
        p.put((g|(d<.30))&(z>zs)&(z<zg-.10*K3),WT); p.put((g|(d<.36))&(z<=zs)&(z>zb),RD); p.put((g|(d<.80))&(z<=zb),WT)
        zl=(zs+zg)/2-.05*K3; lk=g&(z<zg-.04)&(z>zs+.02)
        if K3: p.put(lk&(ay>.34)&(ay<.80),(70,74,78),.2); light(p,e,lk,np.maximum(np.abs(ay-.58)*.5,np.abs(z-zl)),.085); tcorner(p,e,e,d+G0,zl,.50,1.05,.10)
        else: p.put(lk&(np.hypot(ay-.52,z-zl)<.12),(62,66,69),.2); light(p,e,lk,np.hypot(ay-.52,z-zl),.095); p.put(lk&(np.abs(ay-.72)<.05)&(np.abs(z-zl)<.09),(222,120,40)); tcorner(p,e,e,d+G0,zl,.50,1.05,.10)
# ---------------------------------------------------------------- the liveries: each paints the walls and returns what differs
def zones(p,mm,roof,up,mid,low,line=None,lw=.09,cant=2.64,steps=True):
    """roof, round the windows, the white field, the skirt and the line over it"""
    z=p.z; p.put(z>0,mid); b=dip(mm,BELT,.82 if not K3 else 1.26) if steps else np.full_like(mm,BELT); l=dip(mm,LOW,.46 if not K3 else LOW) if steps else np.full_like(mm,LOW); p.put(z>b,up); p.put(z<l,low); line and p.put((z>l-.02)&(z<l+lw),line); p.put(z>cant,roof)
def dpo(p,mm):                                                             # Ostrava: blue, white, orange doors
    BL=(30,96,166); zones(p,mm,BL,BL,(214,217,219),BL,BL,.10); p.put((p.z>2.84)&(mm>1.4)&(mm<5.9),(50,54,60),.8); p.word(p.flank,np.where(p.y>0,mm,B-mm),9.0,9.9,1.2,1.4,(40,60,90),size=.08); return dict(door=(226,150,30),face=logo_dpo,bumper=BL,frame=(150,154,158))
def logo_dpo(p,g,y,z,e): p.put(g&(np.abs(np.hypot(y+.20,z-1.34)-.07)<.028)|g&(np.abs(y+.13)<.018)&(z>1.27)&(z<1.48)|g&(np.abs(np.hypot(y,z-1.34)-.07)<.028)|g&(np.abs(y+.07)<.018)&(z>1.16)&(z<1.40),(24,40,90)); p.put(g&(np.abs(np.hypot(y-.20,z-1.34)-.07)<.028),(60,160,210))
def dpmo(p,mm):                                                            # Olomouc: white between red lines, blue skirt, red doors, silver roof
    RD=(196,30,40); zones(p,mm,(150,156,164),RD,(216,218,220),(34,44,120),RD,.10,2.58); return dict(door=RD,bumper=RD,face=lambda p,g,y,z,e: p.word(g,y,-.30,.34,1.28,1.42,RD,size=.06,much=.35),ledcol=(170,190,120))
def dpmlj(p,mm):                                                           # Liberec: green round the windows, white, an orange line, green skirt, orange doors
    GR=(24,104,78); zones(p,mm,GR,GR,(214,216,212),GR,(214,140,44),.07,2.78); p.put((p.z>2.50)&(p.z<=2.78),(214,216,212)); return dict(door=(216,140,44),bumper=(30,34,34),frame=(170,176,172))      # the roof green over a white band (31, 22, 48, 67)
def most(p,mm):                                                            # Most: yellow ends, red and black between, the front door yellow, the others red (257)
    Y,RD=(232,196,30),(196,32,34); z=p.z; zones(p,mm,(74,76,78),RD,Y,RD,None); e=np.minimum(mm,B-mm); p.put((e<1.12)&(z>LOW),Y); p.put((z>2.64)&(e<1.5),Y); return dict(door=Y,door2=RD,bumper=(70,76,88),ledcol=(120,210,120))
def dppr(p,mm):                                                            # Prague red and cream: cream roof ends, pillars and skirt, grey roof between, its ends reach the third window (8155 + 8179)
    CR,RD=(224,214,182),(188,34,30); zones(p,mm,(112,114,113),CR,RD,CR,None,cant=2.66); e=np.minimum(mm,B-mm); p.put((p.z>2.60)&((e<1.9-.5*np.clip((p.z-2.7)/.3,0,1))|(p.z<2.95)&((mm<3.95)|(mm>(11.15 if PLF else 10.1)))),CR); p.word(p.flank,np.where(p.y>0,mm,B-mm),4.6,5.3,1.10,1.34,(224,214,186),size=.07); return dict(door=(150,154,156) if not PLF else (74,78,82),bumper=(34,35,37),frame=(198,200,196),ledcol=AMB)
def dppw(p,mm):                                                            # wine and silver; the low-floor car has silver rays round its middle and a V on its nose
    SI,WI=(182,179,173),(150,28,44); zones(p,mm,(160,158,154),SI,WI,SI,None,cant=2.62,steps=False); z=p.z; p.put((z>2.64)&((mm>3.95)|(z>2.95)&(mm>1.9))&(mm<(11.15 if PLF else 10.1)),(108,108,110))                     # its roof is dark in the middle (8257 + 8509)
    if PLF:
        w=3.9*np.clip((z-.34)/1.25,0,1); p.put(p.flank&(np.abs(mm-7.55)<w)&(z<BELT)&(np.mod(z-.42,.21)<.085),SI)                     # silver stripes that run to a point under the low floor
        e=np.minimum(mm,B-mm); p.put((e<.75)&(z<BELT)&(z>LOW)&(np.hypot(p.ay-.66,z-1.10)>.36+.20*(z<1.0)),SI)
    return dict(door=(96,100,106),bumper=(44,46,50),frame=(196,199,203),ledcol=AMB)
def unifik(p,mm):                                                          # Brno: light grey roof, dark grey window band, a white line under it, red, white skirt
    DG,RD,WT=(70,74,80),(184,28,38),(214,216,217); zones(p,mm,(162,166,169),DG,RD,WT,None,cant=2.62); b=dip(mm,BELT,1.26) if K3 else BELT; p.put((p.z>b-.13)&(p.z<b),WT)
    if K3:                                                                 # the white line falls from the third window to the lamps, the grey follows it
        e=np.minimum(mm,B-mm); z=p.z; u=1.66-.35*np.clip((2.0-e)/2.0,0,1); l=u-.155; n=e<2.05; p.put(n&(z>u)&(z<2.62),DG); p.put(n&(z>l)&(z<=u),WT); p.put(n&(z<=l)&(z>LOW),RD)
    return dict(door=(150,155,159) if FAM.endswith(("t3g","t3p")) else (196,200,203) if FAM.endswith("t3r_pv") else (62,66,71),bumper=(34,36,38),ledcol=AMB)
def pmdp(p,mm):                                                            # Plzeň: yellow, a grey window band, the white line dipping with the floor
    YE,GB,WT=(222,170,18),(92,102,108),(218,220,218); z=p.z; p.put(z>0,YE); b=dip(mm,1.55,.80); e=np.minimum(mm,B-mm); p.put((z>b)&(z<2.60)&(e>1.06),GB); l=dip(mm,.62,.40); p.put((z>l-.0)&(z<l+.16),WT); return dict(door=(108,116,121),bumper=(60,64,68),ledcol=AMB)
LIV_={"dppcervenokremova":dppr,"dppvinovostribrna":dppw,"dpmbsedobilocervena":unifik,"pmdpzlutosedobila":pmdp,"dpomodrozluta":dpo,"dpmobilomodrocervena":dpmo,"dpmljzelenobila":dpmlj,"mostzlutocervena":most}
# ---------------------------------------------------------------- roof
HATCH={"dpomodrozluta":(34,88,150),"dppcervenokremova":(104,106,105),"dppvinovostribrna":(112,112,113),"dpmbsedobilocervena":(150,154,157),"pmdpzlutosedobila":(196,150,18),"dpmobilomodrocervena":(138,144,152),"dpmljzelenobila":(22,92,69),"mostzlutocervena":(68,70,72)}
RES={k:(5.1,9.2,.45,.30,(62,65,68)) for k in ("t3g","t3p")}|{"t3m2_dvc":(5.8,8.4,.42,.38,(158,160,158)),"t3m3":(5.8,8.4,.53,.29,(64,66,68)),"t3m_04":(5.8,8.4,.53,.29,(56,58,60))}         # resistors on the roof: from, to, half width, height (1604; the T3M after 8077 and Liberec's 67 from behind)
def roof(single,ac=None,res=False,plate=None,pan=None):
    """single arm or diamond, the air conditioning of the cab (its colour), the brake resistors of the T3M, the old lit number box"""
    def f(k,at,on):
        rc=(70,74,78); pc=pan or (170,136,36)
        if ANG:                                                            # the red brow of the angular masks, square above the rounded roof
            for on_,x,e in ((k==0,at(G0+(.16 if K3 else .02)),1),(k==(2 if K3 else 0),at(LT-G0-(.16 if K3 else .02)),-1)): on_ and trap(min(x-e*.55,x-e*.06),max(x-e*.55,x-e*.06),.80,2.84,3.08,(192,30,34),.05,.05)
        if K3: [trap(at(m+G0+.9),at(m+G0-.9),.46,3.00,3.22,(122,128,132),.10,.08) for m in (6.6,13.2,15.6,21.2,23.6) if on(m+G0)]
        if k: return
        for m in ((2.2,7.74,12.4) if not PLF else (2.2,13.3))[:1 if K3 else 3]: trap(at(m+G0+.24),at(m+G0-.24),.38,2.99,3.07,HATCH.get(LIV,rc),.04,.05)          # three hatches in the colour of the roof, from above on 1008 and 991
        x=at(G0+3.35); (pantograph(x,1,3.02,TWIRE,col=pc,w=.72,reach=1.35) if single else diamond(x,3.02,TWIRE,col=pc,w=.70))
        if ac:
            x0,x1=(at(G0+1.75),at(G0+.95)) if not ANG else (at(G0+2.05),at(G0+.70)); FAM in("dpp/t3r_p","dpp/t3r_plf") and trap(x0-.05,x1+.05,.48,2.96,3.06,(188,34,30),.06,.06); trap(x0,x1,.44,2.98,3.18,ac,.10,.12)
        if res: a,b,w,h,c=res; trap(at(G0+b),at(G0+a),w,3.00,3.00+h,c,.05,.06)
        if FAM=="dpo/t3sucs": box(at(G0+2.6),at(G0+2.3),-.64,-.36,2.90,3.34,HATCH[LIV],.5,.02)          # the blue box beside the pantograph of 987
        if plate: trap(at(G0+1.95),at(G0+1.35),.54,2.98,3.24,plate,.16,.03)          # the panel behind the number of 8077
        if PLF: trap(at(G0+8.7),at(G0+4.6),.74,2.94,3.24,(88,90,92),.10,.16)                                        # the long dark cover of the low-floor cars (8257, Liberec 48)
        rod((at(G0+.9),-1.0,2.84),(at(G0+2.9),-.70,3.03),.035,(60,62,64))
    return f
def below(k,at,on):
    if k==0: coupler(at(G0-.02),1,.50,.9)
    if k==len(J): coupler(at(LT-G0+.02),-1,.50,.9)
    for s in (-1,1) if k==0 else (): box(at(G0+.66),at(G0+.58),s*1.26-.11,s*1.26+.11,1.92,2.24,(24,25,27),.5,.02)
def spec():
    op,n=FAM.split("/"); lv=LIV_[LIV]; W_=(206,210,212); single=n in("t3","t3r","t3r_ev","t3r_slf","k3r_n") or (op,n) in(("dpmb","t3r_pv"),("pmdp","t3r_plf")) or op=="dplj"
    ac={("dpo","t3"):W_,("dpo","t3sucs"):W_,("dpmo","tatra_t3rp"):(120,126,132),("dpp","t3r_p"):W_,("dpp","t3r_plf"):W_,("dpmb","t3r_pv"):W_,("dpmb","t3g"):W_,("dpmb","t3p"):W_,("dpmb","t3r_ev"):W_,("dpmb","t3r"):W_,("dpmb","k3r_n"):W_,("dplj","t3r_plf"):W_,("dplj","t3r_slf"):W_,("dplj","t3r_pv"):W_,("pmdp","t3r_plf"):W_}.get((op,n))
    return dict(cuts=(0,*(G0+j for j in J),LT),sec=SEC,front=nose,taper=taper,floor=(.34,.50,.84),paint=body(lv),bogies=[(G0+b,1.9,.70) for b in BOG],roof=roof(single,ac,RES.get(n) or (op,n)==("dpp","t3r_p") and (7.2,10.0,.50,.20,(128,130,132)),(122,128,128) if n=="t3m2_dvc" else None),below=below,cut=lambda m,y,z: arch(m-G0,z)|(not K3)&(z<.72)&(np.abs(y)<(.84 if not ANG else .66))&((m-G0<1.2)|(m-G0>B-1.2)))
if __name__=="__main__": go(rows(spec()))

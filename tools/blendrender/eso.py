# The Škoda 16.8 m family: ČD 162, 163, 362 (Eso, Peršing), 371 (Bastard), RegioJet 162 and 362.2, ZSSK 361.1, ŽSR 362.
# Body, doors, louvres, wheels and roof off the square-on "RegioJet, lokomotiva, profil" (162 114; 16.80 / 8.30 / 3.20 m are painted on its frame);
# face after "RegioJet, lokomotiva, čelně", roof after "RJ 162 120 roof", portholes solved on "20240209 České dráhy 362172" and "162 035 Chomutov", the
# windows of the 371 on "CD 371 003 Dresden Hauptbahnhof 12 24" (Wikimedia Commons). Cab 1 is at +x; the louvres are on its left side (y > 0), the
# portholes on the right. m = metres from the nearer buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK

L=16.8; OP,NUM=FAM.split("/"); B371=NUM=="371"; BLK=(30,31,34); O={}
SEC=polysec([(1.43,1.22),(1.465,1.27),(1.47,3.44),(1.44,3.53),(1.20,3.76),(.97,3.98),(.90,4.00),(0,4.03)])
PZ=[1.22,2.18,2.52,2.62,3.45,3.53,3.76,3.98,4.03]; PM=[.43,.30,.27,.28,.48,.52,1.45,2.50,2.75]; D0=(.16,5.0,.03)
def nose(z): return float(np.interp(z,PZ,PM))
HOLES=[3.35,4.85]; WIN371=[(3.56,4.52,2.62,3.32),(6.4,7.45,2.92,3.28),(9.25,10.3,2.92,3.28),(11.95,12.95,2.48,3.34)]; BIG371=[(2.75,5.9),(10.9,14.05)]
FR=lambda p,z0,z1,c,sel=True: p.put(sel&(p.z>z0)&(p.z<z1),c)
def najbrt2(p,m,u,f,fa): p.put(p.z>0,SKY); FR(p,0,1.94,WHITE,f); FR(p,0,1.86,WHITE,fa); return dict(roof=(66,76,104),frame=NAVY,beam=NAVY,ws=WHITE,logo=WHITE,num=(30,34,44),ribs=True,lid=(88,96,112))
def najbrt12(p,m,u,f,fa):
    z=p.z; p.put(z>0,SKY); w=(214,217,219); p.put(f&(m<1.98),NAVY); p.put(f&(m<1.98+.55*(z-1.2)/2.3+.25),NAVY); p.put(f&(m<1.27),w); FR(p,0,2.16,w,fa); return dict(roof=(138,138,132),frame=(60,62,65),beam=(60,62,65),ws=(150,190,222),logo=(30,32,36),side=WHITE,num=(30,32,36),plough=YEL,lid=(176,176,170))
def belt(top,band,low=None,z0=1.66,z1=2.16,fz=None,**k):
    def f_(p,m,u,f,fa): p.put(p.z>0,top); FR(p,0,z0,low or top); FR(p,z0,z1,band); fz and FR(p,0,fz[0],low or top,fa); fz and FR(p,*fz,band,fa); return dict(dict(logo=band,num=(206,200,180)),**k)
    return f_
GREEN,CREAM,YELB=(24,84,52),(214,206,168),(232,172,28)
def es4991(p,m,u,f,fa):                                                # 362.001 in the colours of 1980
    OR_=(228,76,24); z=p.z; p.put(z>0,OR_); q=f&(m>2.45)&(z>2.26)&(z<3.46); p.put(q,WHITE); p.put(f&(m>2.60)&(z>2.38)&(z<3.36),(28,66,130)); FR(p,2.24,3.50,(28,66,130),fa); FR(p,1.58,2.24,(186,190,194),fa); FR(p,0,1.58,(28,66,130),fa); return dict(roof=OR_,frame=(38,60,92),beam=(28,56,110),ws=WHITE,num=(190,30,34),plate=True,panto=(190,64,30),lid=(206,84,40),post=OR_,louv=(118,112,100))
def runczech(p,m,u,f,fa):
    z=p.z; p.put(z>0,(24,30,40)); n=noise(u,z,1.5,5); p.put(f&(u>5)&(n>.52),(20,54,70)); p.put((z>3.5)&(m>4.2)&(m<8.5),(30,78,100)); return dict(roof=(44,52,62),frame=(26,30,36),beam=(26,30,36),ws=(58,66,78),logo=WHITE,num=WHITE,louv=(24,30,38),lid=(40,66,80))
def giant(p,q,u):
    """the letters over the whole side of 162 115 with the portholes, one by one by their places on a photograph, "20230321 Regiojet 162115" """
    z=p.z; R_,B_=(196,40,44),(40,68,146); k=(z-1.33)/1.97
    for a,b,c,d in ((2.16,2.57,2.75,3.08),(2.88,3.25,3.42,3.76)): p.put(q&(z>1.33)&(z<3.30)&(u>a+(c-a)*k)&(u<b+(d-b)*k),R_)
    for t,a,b,z0 in (("R",4.07,5.30,1.79),("E",5.52,6.62,1.79),("G",6.90,8.16,1.79),("O",9.31,10.60,1.79),("J",10.80,11.40,1.36),("E",11.87,13.0,1.79),("T",13.10,14.35,1.79)): MK.fit(p,q,u,z,a,b,z0,3.24,t,R_ if a<10.7 else B_,slant=.19)
    p.put(q&(z>1.79)&(z<3.24)&(np.abs(u-8.68-.19*(z-1.79))<.20),R_)
def rjyellow(p,m,u,f,fa): p.put(p.z>0,(236,166,18)); regiojet_word(p,f&(p.y>0),u,p.z,2.9,1.46,.66); giant(p,f&(p.y<0),u) if NUM=="162" else regiojet_word(p,f&(p.y<0),u,p.z,5.2,1.70,.92); return dict(roof=(86,90,96),frame=(40,43,48),beam=(38,40,44),ws=(236,166,18),rj=True,louv=(132,92,22) if NUM=="162" else (34,34,36),panto=(112,48,44),num=(150,150,150),lid=(108,112,118))
def csd88(p,m,u,f,fa):                                                  # 362.212, the blue with the yellow belt of 1988
    B=(28,78,176); z=p.z; p.put(z>0,B); FR(p,1.60,2.18,YELB); p.put(z>3.50,(206,196,172)); regiojet_word(p,f,u,z,3.1,1.70,.38); letters(p,f,u,z,6.1,1.70,.30,"POOL",(60,64,80),.6); return dict(roof=(206,196,172),frame=B,beam=B,ws=YELB,num=(196,34,40),plate=True,louv=(176,178,180),panto=(226,172,30),plough=YEL,lid=(226,220,204),rj=True)
def fnm(p,m,u,f,fa):                                                    # 362.220, as it ran for the Ferrovie Nord Milano
    G=(38,134,62); z=p.z; p.put(z>0,G); lo=np.where(m<1.9,1.55,2.05); p.put(f&(z<lo),(178,182,186)); p.put(f&(np.abs(z-lo)<.07),(28,44,104)); p.put(f&(np.abs(m-1.9)<.06)&(z>1.5)&(z<2.1),(28,44,104)); FR(p,0,1.72,(178,182,186),fa); FR(p,1.72,1.84,(28,44,104),fa); return dict(roof=(186,192,196),frame=(28,40,92),beam=(176,38,36),ws=(206,210,212),louv=(186,190,192),panto=(176,44,42),num=WHITE,chev=True,lid=(206,210,212))
def yellowgrey(p,m,u,f,fa): Y=(240,184,24); p.put(p.z>0,Y); FR(p,0,1.70,(58,62,68),f); FR(p,2.20,3.5,(64,68,74),fa); FR(p,1.24,1.66,(186,190,192),fa); return dict(roof=(84,88,94),frame=(44,47,52),beam=(44,47,52),ws=(64,68,74),num=(190,32,36),plate=True,louv=(36,37,40),lid=(112,116,120))
def es217(p,m,u,f,fa):                                                  # 362.217 as ES 499.1002: blue-violet, white front with the red V
    B=(44,48,132); z=p.z; p.put(z>0,B); FR(p,1.66,2.30,(216,218,222),f); w=(222,223,225); p.put(fa&(z<3.46)&(p.ay<1.36),w); p.put(fa&(z>1.96+.24*p.ay/1.3)&(z<2.20)&(p.ay<1.30),(200,34,34)); p.put(fa&(np.hypot(p.y,(z-1.80))<.075),(200,34,34)); return dict(roof=(170,174,180),frame=B,beam=B,ws=w,num=(190,32,36),plate=True,panto=(184,40,44),louv=(96,98,118),plough=B,lid=(150,154,164),post=B)
def zssk(p,m,u,f,fa):
    R_=(188,28,40); z=p.z; p.put(z>0,R_); FR(p,0,2.06,(216,216,212)); FR(p,0,1.98,(216,216,212),fa); corp=LIV=="korporatni"
    if corp: q=f&(u>8.6)&(m>1.97); p.put(q,R_); e=u-13.9-(z-1.25)*.5; p.put(f&(m>1.97)&(u>13.2)&(e<.45)&(e>-.1),(216,216,212)); D=np.hypot(u-11.2,(z-1.98)*1.0); p.put(q&(D<.70)&(D>.44)&~((u>11.2)&(z<1.9)),(222,222,220)); p.put(q&(np.abs(u-11.35-(z-1.9)*.4)<.13)&(z>1.45)&(z<2.35),(222,222,220)); p.put(f&(m>1.97)&(z>3.38)&(z<3.46),(222,222,220))
    return dict(roof=(150,152,152),frame=(128,131,133),beam=(128,131,133),ws=(222,222,220),num=(34,36,40),louv=(132,20,30),logo=(222,222,220) if not corp else None,ring=True,lid=(176,178,178),plough=(196,150,40))
def pepin(p,m,u,f,fa):                                                  # 371 005 (Commons: CD 371 005 Decin 10 24, 20240207 Ceske drahy 371005): raspberry red, cream with a yellow line in it
    R_=(158,22,48); p.put(p.z>0,R_); FR(p,1.24,2.27,(218,203,156)); FR(p,1.97,2.16,(222,166,28)); return dict(roof=(176,170,146),frame=R_,beam=R_,ws=(186,40,44),num=(190,32,36),plate=True,logo=(34,32,30),louv=(96,88,70),lid=(112,106,90))
PAINT={"najbrt2":najbrt2,"najbrt1_2":najbrt12,"zelenokremova":belt(GREEN,CREAM,fz=(1.66,2.18),roof=(104,106,102),frame=(38,40,42),beam=GREEN,ws=GREEN,panto=(206,160,34)),"zelenozluta":belt((28,78,48),YELB,fz=(1.66,2.18),roof=(104,106,102),frame=(38,40,42),beam=(28,78,48),ws=(28,78,48),panto=(206,160,34)),
       "modrokremova":belt((26,54,122),CREAM,fz=(1.66,2.18),roof=(104,108,112),frame=(36,40,48),beam=(26,54,122),ws=(26,54,122),panto=(206,160,34)),"modrobezova":belt((26,46,112),(178,168,122),fz=(1.66,2.18),roof=(98,102,108),frame=(36,40,48),beam=(26,46,112),ws=(26,46,112),panto=(206,160,34)),
       "modrozluta":belt((50,142,206),YELB,z0=1.72,z1=2.22,fz=(1.68,2.20),roof=(160,166,170),frame=(50,142,206),beam=(50,142,206),ws=YELB,num=(190,32,36),plate=True,panto=(206,110,40),lid=(176,180,182)),"rjzelenozluta":belt((36,104,54),YELB,z0=1.72,z1=2.24,fz=(1.64,2.22),roof=(164,166,158),frame=(36,100,52),beam=(36,100,52),ws=YELB,num=(190,32,36),plate=True,panto=(226,182,40),lid=(182,184,176)),
       "es4991":es4991,"runczech":runczech,"csdmodrozluta":csd88,"fnmzelenosediva":fnm,"zlutosediva":yellowgrey,"modrobila":es217,"cervenobila":zssk,"korporatni":zssk,"cervenozluta":pepin,"zluta":rjyellow}

def cdlogo(p,q,u,z,u0,z0,h,col):
    a=(u-u0)/h; b=(z-z0)/h; fr=rr(a,b,0,1.75,0,1,.3)&~rr(a,b,.15,1.60,.15,.85,.18); C=(np.hypot(a-.55,b-.5)<.27)&~((np.hypot(a-.55,b-.5)<.13)|(a>.62)&(np.abs(b-.5)<.12)); D=(a>.85)&(a<1.38)&(b>.23)&(b<.77)&~((a>.99)&(a<1.24)&(b>.36)&(b<.64)); p.put(q&(fr|C|D),col)
# the locomotive each paint was read off, as far as it is known; else only its class
NO={("ceske-drahy/162","najbrt1_2"):"162 054-1",("ceske-drahy/162","zelenokremova"):"162 035",("ceske-drahy/163","zelenozluta"):"163 004",("ceske-drahy/362","najbrt2"):"362 172",("ceske-drahy/362","es4991"):"362 001",("ceske-drahy/362","modrozluta"):"362 078",("ceske-drahy/362","runczech"):"362 027",
    ("ceske-drahy/371","najbrt2"):"371 003",("ceske-drahy/371","cervenozluta"):"371 005-0",("regiojet/162","zluta"):"162 115"}.get((FAM,LIV),{"361_1":"361","362_2":"362"}.get(NUM,NUM))
def paint(p):
    x,z=p.x,p.z; f=p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); fa=(np.abs(p.nx)>.5)&(z<3.53); O.clear(); O.update(dict(plough=YEL,panto=(92,96,102),louv=(38,40,44)),**PAINT["rj"+LIV if "rj"+LIV in PAINT and OP=="regiojet" else LIV](p,m,u,f,fa)); corner=(np.abs(p.nx)<=.5)&~f&(m<1)&(z<3.53)
    O.get("post") and p.put(corner,O["post"]); p.put(z>3.52,O["roof"]); p.seam((np.abs(z-3.53)<.03),.6); ribs=f&(m>.35)&((m<1.2)|(m>2.1))
    for zz in np.arange(1.36,3.5,.215): q=ribs&(np.abs(z-zz)<.022)&((m<1.2)&(z<2.55)|(m>2.1)); p.seam(q&((z<2.45)|(p.y<0)|B371|(m<2.5)),.80)
    L1=f&(p.y>0)
    if not B371:
        q=L1&(m>2.62)&(z>2.44)&(z<3.34); p.seam(L1&(m>2.56)&(z>2.40)&(z<3.38)&~q,.62); p.put(q,O["louv"],.6); p.c[q&(np.mod(u,.15)<.055)]*=.55; R_=f&(p.y<0)
        for c in HOLES: D=np.hypot(m-c,z-2.90); p.put(R_&(D<.34),(40,42,46),.4); p.glass(R_&(D<.29),False,(54,64,72)); p.put(R_&(D<.29)&(z>2.96),(96,108,116),.2)
    else:
        for a,b in BIG371: q=L1&(u>a)&(u<b)&(z>2.05)&(z<3.34); p.put(q,O["louv"],.6); p.c[q&(np.mod(u,.16)<.06)]*=.6; p.c[q&(np.abs(np.mod(z,.43)-.2)<.02)]*=.5
        for a,b,c,d in WIN371: p.win(f&(p.y<0),u,a,b,c,d,.05,frame=.04,lit=False)
    if LIV=="runczech": b_=f&(noise(u,z,1.7,5)>.50)&(u>6)&(u<13.5); p.put(b_,(26,92,124)); MK.text(p,f,u,z,2.9,2.82,.38,"NA ZÁVODY",WHITE,wide=.64); MK.text(p,f,u,z,2.9,2.22,.38,"BEZPEČNĚ A VÝHODNĚ",WHITE,wide=.60); MK.fit(p,f,u,z,2.9,6.2,1.60,1.94,"RunCzech",(206,160,60),bold=.04); p.put(f&(m>.9)&(m<1.2)&(np.mod(z,.22)<.11)&(z>1.5)&(z<2.5),(196,200,204)); cdlogo(p,f,u,z,11.6,1.56,.50,WHITE)
    d=f&(m>1.30)&(m<1.97)&(z>1.45)&(z<3.42); p.seam(d&~((m>1.34)&(m<1.93)&(z>1.49)&(z<3.38)),.45); p.win(f,m,1.40,1.84,2.70,3.34,.04,frame=.03,lit=False)
    p.win(f,m,.60,.98,2.68,3.36,.08,frame=.045,fcol=(34,36,40),lit=False); [p.put(f&(np.abs(m-c)<.022)&(z>1.5)&(z<2.5),(190,192,190)) for c in (1.24,2.03)]
    c=O.get("side",O.get("logo")); NJ=LIV.startswith("najbrt")
    if OP=="ceske-drahy" and LIV in("zelenozluta","zelenokremova","modrokremova","modrozluta"):   # a black ČD on the belt and the number on a plate, as on 162 054
        cdlogo(p,f,u,z,np.where(p.y>0,3.9,5.4),1.74,.36,(34,35,38)); q=f&rr(u,z,L/2-.45,L/2+.45,1.84,2.03,.01); p.put(q,(138,36,46)); MK.fit(p,q,u,z,L/2-.38,L/2+.38,1.875,2.0,NO,WHITE); c=None
    if c is not None and OP=="ceske-drahy" and LIV!="runczech": a0=6.9 if B371 else 3.1; cdlogo(p,f&(p.y>0),u,z,a0,1.56 if LIV!="najbrt2" else 2.02,.36,c); NJ and MK.fit(p,f&(p.y>0),u,z,a0+.78,a0+2.2,1.64 if LIV!="najbrt2" else 2.1,1.82 if LIV!="najbrt2" else 2.29,"České dráhy",c,bold=.015); cdlogo(p,f&(p.y<0),u,z,5.4,2.02 if LIV=="najbrt2" else 1.56,.36,c); NJ and MK.fit(p,f&(p.y<0),u,z,6.18,7.6,2.1 if LIV=="najbrt2" else 1.64,2.29 if LIV=="najbrt2" else 1.82,"České dráhy",c,bold=.015)
    if O.get("plate"): q=f&rr(u,z,L/2-.45,L/2+.45,1.86 if LIV not in("es4991",) else 1.9,2.04,.02); p.put(q,(184,30,34)); MK.fit(p,q,u,z,L/2-.38,L/2+.38,1.89,2.01,NO,WHITE)
    for e,m_,g,yy in ends(p,L,2.0,.45):
        ay=p.ay; g=g&(z<3.53)
        for s in (-1,1): w=g&rr(yy*s,z,.05,1.30,2.56,3.42,.05); p.put(w,O["ws"]); i=g&rr(yy*s,z,.115,1.235,2.62,3.36,.05); p.put(i,(26,28,30)); i=g&rr(yy*s,z,.135,1.215,2.64,3.34,.04); p.glass(i,False,(66,78,84)); p.put(i&(z>3.06),(150,160,158),.3); p.put(g&(np.abs(yy-s*.62+(z-2.66)*-.55*s)<.022)&(z>2.6)&(z<3.0),(14,14,16))
        p.put(g&rr(yy,z,-.24,.24,2.26,2.50,.04),(36,38,42),.3); D=np.minimum(np.hypot(yy-.11,z-2.38),np.hypot(yy+.11,z-2.38)); p.put(g&(D<.085),(206,208,200),.1); p.seam(g&(np.abs(z-2.18)<.014),.6)
        for y in (.82,1.10): D=np.hypot(ay-y,z-1.45); p.put(g&(D<.135),(36,37,40),.35); y==1.10 and p.put(g&(D<.095),(176,38,34) if e<0 else (120,40,38),.1)
        light(p,e,g,np.hypot(ay-.82,z-1.45),.095,off=(206,206,196),key=False); k=.82 if e>0 else 1.10; p.k[g&(np.hypot(ay-k,z-1.45)<.17)]=(0,0,1) if e>0 else (1,0,1); globals()["corner"](p,e,1.45,y0=1.30,y1=1.47,L=L)
        if O.get("plate"): q=g&rr(yy,z,-.36,.36,1.36,1.54,.02); p.put(q,(184,30,34)); MK.fit(p,q,yy,z,-.31,.31,1.385,1.515,NO,WHITE,bold=.01)
        else: MK.fit(p,g,yy,z,-.34,.34,1.38,1.52,NO,O["num"],bold=.012)
        if OP=="ceske-drahy" and O.get("logo") is not None and LIV!="runczech": cdlogo(p,g,yy,z,-.27,1.80 if LIV!="najbrt2" else 1.88,.28,O["logo"])
        if O.get("rj"): regiojet_word(p,g,yy,z,.10,1.90,.16)
        if O.get("ring"): D=np.hypot(yy,(z-2.06-.06)*1.2); p.put(g&(np.abs(D-.15)<.025),WHITE)
        if LIV=="runczech": cdlogo(p,g,yy,z,-.27,1.75,.28,WHITE)
        if LIV=="cervenozluta": MK.fit(p,g,yy,z,-1.12,-.66,1.64,1.78,"Pepin",(40,38,38),slant=.2,bold=.01)
        p.put(g&(np.abs(ay-1.34)<.02)&(z>1.7)&(z<2.3),(196,198,198))
    p.weather(3.52,light=.05 if sum(O["roof"])>420 else 0,dirt=1.0)
def make():
    hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); fr,rf,lid=O["frame"],O["roof"],O.get("lid",(100,104,108)); P_=O["panto"]; dk=tuple(int(c*.62) for c in rf)
    box(.44,L-.44,-1.44,1.44,.89,1.225,fr,.6,.02); [box(m,m+.34,s*1.442-.006,s*1.442+.006,1.0,1.12,(22,23,24)) for m in (1.35,L-1.69) for s in (-1,1)]; [box(3.6+1.35*k,3.95+1.35*k,s*1.445-.004,s*1.445+.004,1.08,1.14,(188,190,188)) for k in range(8) for s in (-1,1)]
    for X in (L/2-4.15,L/2+4.15): lbogie(X,3.2,frame=(64,63,61),beam=(.58,.86),y=1.06); [prim("box",(X,s*1.38,.92),(.72,.10,.20),(58,60,62),.6,bev=.02) for s in (-1,1)]
    box(L/2-1.35,L/2+1.35,-1.25,1.25,.40,.90,(38,39,40),.8,.06); [prim("cyl",(a,s*1.02,.66),(.52,.46,.46),(72,74,74),.55,axis="y") for a in (1.05,L-1.05) for s in (-1,1)]
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k); be=O["beam"]
        bx(.40,.66,-1.40,1.40,.62,1.235,be,.6,.03); buffers(at(0),e,z=1.05,y=.875,rect=True,col=(44,46,48),reach=.42); hook(at(.08),e,1.02); hoses(at(.34),e,ys=(.30,.46),z0=.45,z1=.95); pl=O["plough"]
        for s in (-1,1): bx(.34,.62,s*.72-.50,s*.72+.50,.20,.56,pl,.5,.03); O.get("chev") and [bx(.325,.345,s*.72-.45+.24*k,s*.72-.35+.24*k,.24,.52,(24,24,26),.5) for k in range(4)]
        steps(at(1.62),1.36,(.42,.66),YEL); bx(.36,.50,-.9,.9,1.60-.35,1.64-.35,tuple(int(c*.8) for c in be),.6); z1=4.01
        if (e>0)==(OP!="zssk") or NUM in("163","162"): roofgrid(min(at(1.20),at(2.20)),max(at(1.20),at(2.20)),.60,(3.66,4.10),(54,57,61)) if not(OP=="regiojet" and e<0) else None
        [horn(at(2.95),y,4.18,e) for y in (.55,.80)]; [prim("box",(at(a),s*1.20,3.775),(.95,.02,.26),lid,.5) for a in () for s in (-1,1)]
        for a in (3.55,5.05):                                                         # the skylights on the slopes of the roof
            for s in (-1,1): X0=at(a); quads([(X0-.50,s*1.335,3.645),(X0+.50,s*1.335,3.645),(X0+.50,s*1.085,3.885),(X0-.50,s*1.085,3.885)],[(0,1,2,3) if s<0 else (3,2,1,0)],lid)
        pantograph(at(4.15 if e<0 else 4.35),e,4.02,WIRE if e<0 else None,col=P_,upper=P_)
    a,b=6.35,10.40; g=(168,170,168) if not LIV.startswith("najbrt1") else (190,190,184); dark=(40,42,44)                                # the resistor block with its louvres
    for s in (-1,1):
        quads([(a,s*1.44,3.56),(b,s*1.44,3.56),(b,s*.86,4.15),(a,s*.86,4.15)],[(0,1,2,3) if s<0 else (3,2,1,0)],dark)
        for c in (a+.04,(a+b)/2,b-.04)+(() if B371 else (a+1.0,b-1.0)): quads([(c-.06,s*1.455,3.57),(c+.06,s*1.455,3.57),(c+.06,s*.875,4.165),(c-.06,s*.875,4.165)],[(0,1,2,3) if s<0 else (3,2,1,0)],rf if LIV!="najbrt1_2" else g)
        for t in np.linspace(.10,.92,6): rod((a,s*(1.45-.585*t),3.565+.595*t),(b,s*(1.45-.585*t),3.565+.595*t),.045,tuple(int(c*.8) for c in lid))
    box(a,b,-.88,.88,4.0,4.165,rf,.6,.02); [box(c-.02,c+.02,-.86,.86,4.16,4.175,dk,.7) for c in np.linspace(a+.5,b-.5,6)]; [box(c-.04,c+.04,-1.40 if 0 else -.9,.9,3.9,4.16,rf,.6) for c in (a,b)]
    busbar([(5.2,.35),(6.1,.35)],(150,104,70),(4.03,4.34)); busbar([(10.65,-.35),(11.5,-.35),(11.5,.3)],(150,104,70),(4.03,4.34)); [insulator(c,y,4.02,4.40,(128,58,46),.24) for c,y in ((5.6,-.3),(11.05,.45))]; prim("cyl",(6.0,-.45,4.18),(.44,.26,.26),(150,48,44),.5,axis="x")
if __name__=="__main__": show(make,L,rows=[(make,L,False)]*(6 if NUM=="362_2" else 1))

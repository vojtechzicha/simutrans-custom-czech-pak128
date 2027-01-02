"""Dekstra (Stratos) LE 37 and LF 38 on the Iveco Daily: lengths, overhangs, axles and widths off the table in cs.wikipedia "SKD Stratos" (LE 37: 7.765 = .995 + 4.350 + 2.420, 2.340 wide; LF 38: 7.560 = .995 + 4.350 + 2.215, 2.150 wide) and busportal.cz (the long LE 37: 8.480 on 4.750 m); door side "Rokycany, Jiráskova, autobus (01)", off side "Žebice, autobus v zastávce (01)", face "Žebice, zastávka s autobusem" (1214; both of the long version: only with it roof, belt and window heights agree with the Rošero on the same Daily, whose wheelbase is known). Tyres 225/75 R 16. WB = wheelbase tried."""
import os
from solve import solve,report,onplane
WB=float(os.environ.get("WB","4.75")); LN=WB+.995+(2.735 if WB>4.6 else 2.42); O=[]; HW=1.17
G_={1:lambda X,Y:(90+X/1.8,230+Y/1.8),2:lambda X,Y:(200+X/1.15,240+Y/1.15),3:lambda X,Y:(420+X/3.6,240+Y/3.6),4:lambda X,Y:(160+X/2.6,220+Y/2.6)}
V=lambda p:2 if p==4 else p
def wheel(p,X,Y,b,m,s,e): x,y=G_[p](X,Y); k=e+"LR"[s<0]+".y"; O.append((V(p),x,y,m,k,.365)); b and O.append((V(p),x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((V(p),*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((V(p),*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((V(p),*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(p,k,X,Y): O.append((V(p),*G_[p](X,Y),k+".m",0,k+".z"))
wheel(1,1507,590,665,.995,-1,"wF"); wheel(1,545,567,640,.995+WB,-1,"wB"); edge(1,"bz",-1,(380,320),(600,322),(1130,330)); edge(1,"gt",-1,(100,82),(500,70),(1130,57)); edge(1,"mo",-1,(385,442),(700,452),(1130,460)); edge(1,"sk",-1,(170,562),(450,577),(1135,605))
for n,a,b in (("dA",(1340,140),(1340,605)),("dB",(1135,335),(1138,600)),("dC",(375,140),(378,560)),("dD",(155,130),(158,560)),("gE",(95,90),(95,320)),("p1",(750,75),(750,325))): joint(1,n,a,b,-1)
wheel(2,107,405,466,.995,1,"wF"); wheel(2,882,437,500,.995+WB,1,"wB"); edge(2,"bz",1,(400,233),(700,234),(1300,236)); edge(2,"gt",1,(400,40),(1000,33),(1310,31)); edge(2,"mo",1,(290,322),(700,326),(1305,332)); edge(2,"sk",1,(300,433),(600,440),(790,450),(1310,452))
for n,a,b in (("gE",(1312,35),(1308,330)),("j1",(287,240),(287,430)),("q1",(575,45),(575,230)),("q2",(860,42),(860,230)),("q3",(1155,40),(1165,230))): joint(2,n,a,b,1)
joint(2,LN-.05,(1380,60),(1378,420),1); joint(1,LN-.05,(52,300),(52,530),-1); mid(4,"h1",140,610); mid(4,"h2",95,720); mid(4,"h3",80,800); mid(4,"h4",75,990); mid(4,"ws",300,525)
wheel(3,1020,1060,1210,.995,1,"wF"); edge(3,"mo",1,(1115,830),(1360,812)); edge(3,"bz",1,(1360,598))
for k,(R,L) in dict(l2=((85,785),(710,735)),g1=((150,768),(655,762)),g2=((230,895),(505,885)),pt=((250,1015),(443,1008)),pb=((250,1065),(443,1055)),f2=((130,1010),(640,985)),bo=((75,1140),(745,1125)),w0=((215,580),(1050,545)),w1=((400,110),(1130,110))).items(): pair(3,k,R,L)
GUESS={"wFL.y":1.0,"wFR.y":-1.0,"wBL.y":1.05,"wBR.y":-1.05,**dict(bz=1.25,gt=2.5,mo=.80,sk=.30,dA=1.6,dB=2.5,dC=.995+WB+.5,dD=LN-.6,gE=LN-.3,p1=4.,j1=1.8,q1=3.4,q2=5.3,q3=7.2)}
for k,(m,y,z) in dict(h1=(.10,0,1.15),h2=(.02,0,.95),h3=(.0,0,.75),h4=(.05,0,.3),ws=(.75,0,1.4),l1=(.55,.95,1.0),l2=(.15,.62,.85),g1=(.10,.55,.85),g2=(.05,.35,.62),pt=(.02,.26,.5),pb=(.02,.26,.38),f1=(.35,.90,.55),f2=(.15,.62,.45),bo=(.25,.9,.28),w0=(.95,.90,1.35),w1=(1.7,.85,2.55)).items(): GUESS.update({k+".m":m,k+".z":z,**({k+"L.y":y,k+"R.y":-y} if y else {})})
PH={1:(1284,745,(-4.,28.,1.6,-1.7,0.,1.5),3594),2:(1623,871,(4.5,-26.,1.6,.0,0.,1.5),3594),3:(1237,821,(-22.,-16.,1.6,-.95,0.,1.5),3594)}
import glob; PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"Rokycany__Jir*autobus__01*")[0],2:glob.glob(PIC+"*ebice__autobus_v_zastávce__01*")[0],3:glob.glob(PIC+"*ebice__zastávka_s_autobusem*")[0]}; CUTS,SHIFT=[float(os.environ.get("CUT","8.48"))],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.02),("h3.m",.0),("h4.m",.03),("w0L.y",.93),("w1L.y",.90),("gE",LN-.45) if False else ("boL.y",.95),("wFL.y",1.04),("wFR.y",-1.04),("wBL.y",1.06),("wBR.y",-1.06)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=float(os.environ.get('FD','.02'))); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,s: [onplane(c[V(p)],F[V(p)],(PH[V(p)][0]/2,PH[V(p)][1]/2),*G_[p](*q),HW=HW,side=s) for q in Q]
    print("tail",S(2,((1380,30),(1410,440),(1385,0),(1000,3),(500,3)),1)); print("cab window",S(4,((345,625),(500,590),(630,580),(495,205),(620,152),(760,150),(580,110)),1)); print("screen pillar",S(4,((345,480),(460,290),(520,170),(600,65)),.9)); print("door glass R",S(1,((1160,150),(1315,310),(1160,330),(1315,500),(165,165),(365,300),(1500,345),(1340,335)),-1)); print("arch",S(2,((790,445),(800,390),(880,335),(960,400)),1),S(4,((455,1020),(440,870),(340,780),(200,830)),1)); print("mirror",S(4,((300,475),(345,620)),1.25))

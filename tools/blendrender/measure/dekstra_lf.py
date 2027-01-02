"""Dekstra LF 38: 7.560 = .995 + 4.350 + 2.215 m, 2.150 wide (cs.wikipedia "SKD Stratos"); off side and face "Brno, Stránice, nám. Míru, Dekstra LF 38 č. 7519 (2021-10-12; 01)" (Canon EOS 1100D at 55 mm: 4755 px at 1920 wide)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.075; G=lambda X,Y:(360+X/1.35,380+Y/1.35)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"L.y",.365)); O.append((1,x,G(X,b)[1],m,e+"L.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(783,905,1052,.995,"wF"); wheel(1497,808,915,5.345,"wB"); edge("gt",(1015,112),(1365,133),(1600,145),(1730,152)); edge("mo",(885,692),(1030,680),(1380,652),(1770,622)); edge("sk",(890,920),(1035,903),(1380,848),(1560,815),(1750,785)); edge("bz",(1380,483),(1600,472),(1735,465)); edge("bl",(1028,620),(1150,610))
for n,a,b in (("gE",(1732,150),(1735,465)),("j1",(1022,115),(1028,900)),("j2",(1368,135),(1380,845)),("k0",(1150,120),(1150,610)),("p2",(1595,145),(1607,470)),(7.50,(1745,200),(1772,620))): joint(n,a,b)
for k,(R,L) in dict(l2=((75,655),(497,652)),g1=((88,630),(465,620)),pt=((163,830),(317,832)),pb=((162,875),(315,880)),fg=((45,790),(560,792)),bo=((45,870),(660,885)),w1=((275,100),(840,95)),w0=((160,487),(690,470)),h2=((110,540),(520,535))).items(): pair(k,R,L)
GUESS={"wFL.y":1.02,"wBL.y":1.0,**dict(bz=1.45,bl=1.0,gt=2.5,mo=.85,sk=.3,gE=7.2,j1=2.3,j2=4.3,k0=3.0,p2=6.1)}
for k,(m,y,z) in dict(l2=(.15,.70,.98),g1=(.10,.60,1.0),pt=(.02,.26,.5),pb=(.02,.26,.38),fg=(.25,.85,.55),bo=(.3,.95,.3),w1=(1.8,.9,2.5),w0=(1.0,.92,1.45),h2=(.2,.7,1.25)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1280,(-9.,-6.,1.6,.95,0.,1.5),4755)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/*Dekstra_LF_38*")[0]}; CUTS,SHIFT=[7.56],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.02),("wFL.y",1.02),("wBL.y",1.0),("w0L.y",.93),("w1L.y",.90)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.05); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,s=1: [onplane(c[1],F[1],(960,640),*G(*q),HW=HW,side=s) for q in Q]
    print("cab glass",S(((1015,497),(900,520),(815,570),(880,105),(960,106)))); print("roof",S(((1000,48),(1400,80),(1700,98),(1735,130)),.9)); print("panes",S(((1150,130),(1595,470),(1380,260),(1015,300)))); print("mirror",S(((830,435),(900,555)),1.2))

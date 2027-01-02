"""Iveco Daily of 2006 as a high van (.996 + 3.950 + 2.066 = 7.012 m, 1.996 wide, tyres .69 m): door side "Most, 1. nám., Iveco Daily, DALE (01)" (1920 px). The bus is square to the camera, nose and tail come from the other vans."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=.998; G=lambda X,Y:(60+X,260+Y)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"R.y",.34)); O.append((1,x,G(X,b)[1],m,e+"R.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,-1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,-1,z)) for q in Q]
def mid(k,X,Y): O.append((1,*G(X,Y),k+".m",0,k+".z"))
wheel(1468,800,920,.996,"wF"); wheel(395,742,850,4.946,"wB"); edge("bz",(40,483),(260,483),(405,484)); edge("gt",(50,265),(400,238),(755,212)); edge("mo",(30,637),(275,645),(650,662),(1170,687),(1305,690)); edge("sk",(20,725),(285,745)); edge("rs",(85,150),(700,78),(950,57))
for n,a,b in (("dA",(1065,160),(1065,770)),("dB",(768,150),(762,400)),("p1",(410,240),(405,480)),("p2",(275,255),(265,480)),("pE",(42,268),(35,480)),("cA",(1425,505),(1425,640))): joint(n,a,b)
mid("n1",1800,690); mid("n2",1795,620); mid("n3",1740,500); mid("n4",1575,440); mid("n5",1390,262); mid("n6",1010,55); mid("t1",25,360); mid("t2",80,150); mid("t3",20,690)
GUESS={"wFR.y":-.93,"wBR.y":-.95,**dict(bz=1.40,gt=2.25,mo=.80,sk=.45,rs=2.6,dA=2.5,dB=3.7,p1=5.0,p2=5.5,pE=6.8,cA=1.2)}
for k,(m,z) in dict(n1=(.0,.6),n2=(.03,.85),n3=(.2,1.2),n4=(.85,1.45),n5=(1.6,2.1),n6=(3.,2.75),t1=(6.95,1.8),t2=(6.8,2.6),t3=(7.0,.6)).items(): GUESS.update({k+".m":m,k+".z":z})
PH={1:(1920,1482,(2.8,7.,1.6,3.2,0.,1.5),1900)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Most__1__nám___Iveco_Daily*01*")[0]}; CUTS,SHIFT=[7.012],0.
TIE=[("wFR.y",-.94),("wBR.y",-.96),("n1.m",.0),("t3.m",7.0)]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,s=-1: [onplane(c[1],F[1],(960,741),*G(*q),HW=HW,side=s) for q in Q]
    print("cab window",S(((1095,270),(1092,455),(1160,468),(1300,495),(1420,480),(1275,275)))); print("lamp",S(((1635,530),(1690,630),(1780,600),(1740,550)),-.8)); print("arches",S(((1310,690),(1470,640),(1600,800))))

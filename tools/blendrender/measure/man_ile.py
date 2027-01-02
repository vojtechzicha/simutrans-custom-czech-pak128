"""MAN Lion's Intercity LE 12 (12.280 m = 2.775 + 6.105 + 3.400 m; LE 13, LE 14; 2.55 wide): off side and nose "(20260422 175706124) Magdeburg Wednesday afternoon" (BK-BB 722) (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.275; G=lambda X,Y:(170+X/1.18,300+Y/1.18)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"L.y",.49)); O.append((1,x,G(X,b)[1],m,e+"L.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1140,820,950,2.775,"wF"); wheel(1662,705,780,8.88,"wB"); edge("bz",(1095,605),(1250,595),(1480,583),(1700,572),(1800,568)); edge("sk",(705,977),(1005,912),(1245,850),(1475,787),(1640,748)); edge("gt",(840,98),(1010,142),(1250,207),(1480,265),(1640,305),(1800,347))
for n,a,b in (("c0",(706,130),(706,975)),("q1",(1010,145),(1010,690)),("q2",(1250,210),(1250,595)),("q3",(1377,240),(1377,588)),("q4",(1478,268),(1478,583)),("q5",(1583,292),(1583,578)),("q6",(1633,302),(1633,745)),("q7",(1717,325),(1717,570)),(12.16,(1803,360),(1803,690))): joint(n,a,b)
for k,X,Y in (("s1",706,752),("s2",1005,690),("s3",1060,625),("s4",1040,690)): x,y=G(X,Y); O.append((1,x,y,k+".m",1,k+".z"))
for k,(R,L) in dict(bk=((188,655),(675,675)),cb=((205,697),(492,733)),gg=((190,735),(505,780)),gb=((200,832),(470,877)),l1=(None,(706,732)),l3=(None,(640,858)),l2=(None,(478,875)),pt=((272,865),(368,882)),pb=((272,905),(368,917)),fg=(None,(600,937)),bo=((172,885),(640,977)),tb=((205,160),(675,125)),c1=((165,735),(706,767))).items(): pair(k,R,L)
GUESS={"wFL.y":1.2,"wBL.y":1.2,**dict(bz=1.45,gt=2.9,sk=.30,c0=.35,q1=2.0,q2=3.6,q3=4.9,q4=6.2,q5=7.7,q6=8.5,q7=10.)}
for k,(m,z) in dict(s1=(.35,1.0),s2=(2.0,1.1),s3=(2.3,1.4),s4=(2.1,1.1)).items(): GUESS.update({k+".m":m,k+".z":z})
for k,(m,y,z) in dict(bk=(.15,1.0,1.12),cb=(.05,.75,1.02),gg=(.04,.78,.90),gb=(.02,.62,.62),l1=(.35,1.25,.98),l3=(.3,1.1,.66),l2=(.06,.62,.60),pt=(.01,.26,.60),pb=(.01,.26,.48),fg=(.25,1.05,.45),bo=(.35,1.2,.32),tb=(.5,1.15,2.8),c1=(.35,1.25,.9)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-3.7,-3.6,1.6,.72,0.,1.5),1350)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/*Magdeburg*")[0]}; CUTS,SHIFT=[float(os.environ.get("CUT","12.28"))],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("boL.y",1.20),("l1L.y",1.26),("l3L.y",1.10),("fg.m",.2)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.2); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,s=1: [onplane(c[1],F[1],(960,720),*G(*q),HW=HW,side=s) for q in Q]
    print("louvres",S(((1757,585),(1795,680)))); print("roof",S(((690,40),(840,40),(1330,185),(1590,260),(1800,340)),.9)); print("mirror",S(((720,160),(795,390)),1.4)); print("driver",S(((745,265),(995,300),(890,290))))

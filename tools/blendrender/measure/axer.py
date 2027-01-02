"""Karosa / Irisbus Axer 12M: Irisbus' sheet of 2003 gives 11.990 m = 2.355 + 6.270 + 3.365, 2.500 wide, 3.165 high; doors, panes, heights and both ends off its drawing (155.8 px a metre on the cut). Nose and door side "Deauville … Irisbus Axer n°4528" (4407) (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.25; G=lambda X,Y:(100+X/1.1,80+Y/1.1)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"R.y",.49)); 0
def joint(n,a,b): [O.append((1,*G(*q),n,-1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,-1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(645,935,1100,2.355,"wF"); wheel(133,745,835,8.625,"wB"); edge("bz",(25,530),(330,527),(760,530)); edge("gt",(30,360),(440,235),(1000,35)); edge("mo",(25,640),(170,655),(350,680),(760,765)); edge("sk",(105,790),(235,845),(540,975),(775,1075),(960,1160))
for n,a,b in (("dA",(972,200),(968,1160)),("dB",(773,520),(778,1080)),("dC",(222,525),(232,845)),("dD",(178,520),(178,815))): joint(n,a,b)
for k,(R,L) in dict(l1=((1160,1003),(1790,935)),l2=((1241,1022),(1755,963)),l3=((1167,1093),(1787,1022)),l4=((1238,1105),(1753,1033)),g1=((1340,960),(1695,920)),g2=((1378,1003),(1650,970)),pt=((1453,1010),(1618,990)),pb=((1453,1055),(1618,1038)),sc=((980,625),(1788,615)),jo=((970,925),(1790,880)),bo=((985,1165),(1775,1045)),tb=((1060,45),(1745,118))).items(): pair(k,R,L)
O.append((1,*G(1530,828),"st.m",0,"st.z"))
GUESS={"wFR.y":-1.17,"wBR.y":-1.17,"st.m":.03,"st.z":1.0,**dict(bz=1.7,gt=2.85,mo=1.15,sk=.37,dA=.35,dB=1.35,dC=5.8,dD=7.1)}
for k,(m,y,z) in dict(l1=(.3,1.05,.72),l2=(.15,.85,.70),l3=(.3,1.0,.5),l4=(.15,.85,.5),g1=(.05,.55,.80),g2=(.05,.45,.68),pt=(.01,.26,.65),pb=(.01,.26,.53),sc=(.2,1.24,1.5),jo=(.2,1.24,.9),bo=(.25,1.15,.35),tb=(.3,1.05,3.0)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1280,(-4.,2.6,1.6,2.0,0.,1.5),1700)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Deauville*4528*")[0]}; CUTS,SHIFT=[11.99],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("bz",1.785),("mo",1.146),("sk",.385),("pt.m",.01),("boL.y",1.18),("scL.y",1.24),("joL.y",1.24),("wFR.y",-1.17),("wBR.y",-1.17)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,**k: [onplane(c[1],F[1],(960,640),*G(*q),HW=HW,**k) for q in Q]
    print("door panels",S(((773,510),(942,592),(770,668),(938,686),(770,867),(940,915)),side=-1)); print("louvre",S(((25,645),(65,745)),side=-1))

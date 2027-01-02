"""Isuzu NovoCiti Life: the drawing in Isuzu's sheet (7.863 m = 1.940 + 4.259 + 1.664; 222.6 px a metre on the cut), face and off side checked on "Kolín, Polepská, autobus Isuzu" (5SC 0874, the face before 2022) (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.16
G=lambda X,Y:(760+X/2.7,490+Y/2.7)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"L.y",.42)); O.append((1,x,G(X,b)[1],m,e+"L.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def spot(k,X,Y): O.append((1,*G(X,Y),k+".m",1,k+".z"))
wheel(1108,958,1090,1.940,"wF"); wheel(1630,885,990,6.199,"wB"); edge("gt",(810,112),(1325,172),(1740,213)); edge("sk",(850,1050),(1025,1015),(1180,1000),(1580,930),(1760,908)); edge("bz",(1210,715),(1430,700),(1565,690)); joint(7.80,(1748,300),(1768,880)); joint("c0",(848,735),(850,1035))
for k,X,Y in (("a1",855,732),("a2",990,675),("a3",1085,637),("a4",1110,640),("a5",1200,712),("b1",1580,688),("b2",1680,602),("b3",1750,600),("g1",1695,648),("g2",1760,870),("m1",850,405),("m2",925,540)): spot(k,X,Y)
for k,(R,L) in dict(bk=((60,800),(835,737)),g1_=((70,850),(840,812)),g2_=((75,920),(790,895)),g3_=((240,978),(530,978)),l1=((137,908),(685,900)),l2=((100,893),(733,884)),pt=((315,1000),(482,1000)),pb=((315,1045),(482,1043)),fg=((90,1003),(762,1000)),bo=((95,1052),(840,1052)),tb=((50,165),(790,110)),dt=((215,195),(500,182))).items(): pair(k,R,L)
O.append((1,*G(395,840),"v0.m",0,"v0.z")); O.append((1,*G(395,912),"v1.m",0,"v1.z")); O.append((1,*G(395,978),"v2.m",0,"v2.z"))
GUESS={"wFL.y":1.1,"wBL.y":1.1,"v0.m":.03,"v0.z":.95,"v1.m":.02,"v1.z":.78,"v2.m":.01,"v2.z":.62,**dict(gt=2.62,sk=.28,bz=1.0,c0=.35)}
for k,(m,z) in dict(a1=(.35,1.05),a2=(1.2,1.2),a3=(1.8,1.28),a4=(1.95,1.28),a5=(2.7,1.0),b1=(5.8,1.05),b2=(6.9,1.3),b3=(7.7,1.3),g1=(7.1,1.1),g2=(7.7,.45),m1=(.2,2.0),m2=(.5,1.6)).items(): GUESS.update({k+".m":m,k+".z":z})
for k,(m,y,z) in dict(bk=(.25,1.1,1.1),g1_=(.25,1.1,.9),g2_=(.15,.95,.72),g3_=(.01,.4,.63),l1=(.1,.8,.78),l2=(.15,.95,.82),pt=(.01,.26,.58),pb=(.01,.26,.47),fg=(.2,1.0,.55),bo=(.25,1.05,.40),tb=(.35,1.05,2.6),dt=(.2,.4,2.45)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-9.,-6.,1.6,.95,0.,1.5),2400)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Kolín__Polep*")[0]}; CUTS,SHIFT=[7.863],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("boL.y",1.10),("v2.m",.0)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); print({k:v.round(2).tolist() for k,v in R[1].items()})

"""Mercedes-Benz Citaro C2: lengths, axles, doors, panes, belt and both ends off the drawings in the maker's sheets of 2019 (K 10.633 = 2.805 + 4.398 + 3.430, 171.4 px a metre; LE Ü 12.170, 148.6; GÜ 18.125, 100.9; front and rear 585 px a metre). Checked on "Skalka, Citaro na lince 138" (1920 px), 12.135 m = 2.805 + 5.900 + 3.430."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.275; G=lambda X,Y:(400+X/1.25,200+Y/1.25)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"R.y",.48)); O.append((1,x,G(X,b)[1],m,e+"R.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,-1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,-1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(622,925,1062,2.805,"wF"); wheel(150,725,832,8.705,"wB"); edge(1.144,(340,655),(520,685)); edge(2.73,(45,350),(400,245),(1000,110)); edge(.286,(335,850),(540,940),(740,1018))
for n,a,b in ((.525,(1058,280),(1012,1120)),(1.90,(765,320),(743,1010)),("dC",(350,365),(330,850)),("dD",(252,385),(237,812))): joint(n,a,b)
for k,(R,L) in dict(sb=((1188,835),(1805,825)),ce=((1325,847),(1700,840)),l0=((1098,950),(1795,920)),l1=((1300,1048),(1705,1020)),fo=((1240,1078),(1738,1030)),pt=((1455,1060),(1605,1043)),pb=((1450,1110),(1605,1085)),bo=((1075,1138),(1775,1075)),dt=((1270,155),(1690,225)),tb=((1140,55),(1755,178))).items(): pair(k,R,L)
GUESS={"wFR.y":-1.2,"wBR.y":-1.2,"dC":5.6,"dD":7.0}
for k,(m,y,z) in dict(sb=(.25,1.15,1.05),ce=(.1,.65,1.03),l0=(.4,1.22,.80),l1=(.1,.75,.55),fo=(.25,.92,.47),pt=(.01,.26,.49),pb=(.01,.26,.38),bo=(.4,1.2,.33),dt=(.3,.9,2.72),tb=(.4,1.1,2.86)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-5.,4.5,1.6,2.35,0.,1.5),2000)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Skalka__Citaro*")[0]}; CUTS,SHIFT=[float(v) for v in os.environ.get("CUT","12.135").split(",")],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("boL.y",1.20),("wFR.y",-1.2),("wBR.y",-1.2)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); print({k:v.round(2).tolist() for k,v in R[1].items()})

"""Iveco Evadys of 2025: nose off "Busworld Europe 2025, Brussels (20251003-P1051901)" (1920 px); the body as the one of 2016 (measure/evadys.py)."""
import glob
from solve import solve,report,onplane
O=[]; HW=1.275; G=lambda X,Y:(400+X/1.55,90+Y/1.55)
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(k,X,Y): O.append((1,*G(X,Y),k+".m",0,k+".z"))
for k,(R,L) in dict(bo=((535,1695),(1735,1580)),bk=((505,1150),(1752,1135)),l1=((545,1318),(1745,1290)),l2=((935,1530),(1555,1472)),l3=((890,1395),(1572,1385)),pt=((1135,1562),(1400,1540)),pb=((1138,1635),(1400,1608)),gt=((935,1432),(1562,1392)),gb=((935,1505),(1562,1470)),nm=((1085,1340),(1445,1325)),gl=((530,1035),(1750,1028)),tb=((610,85),(1620,185))).items(): pair(k,R,L)
mid("v0",1215,1222); mid("v1",1230,1420); mid("v2",1250,1655)
O+=[(1,*G(75,1310),9.67,-1,.0),(1,*G(530,1690),"cr.m",-1,"cr.z"),(1,*G(500,1150),"c2.m",-1,"c2.z")]
GUESS={"v0.m":.04,"v0.z":1.18,"v1.m":.02,"v1.z":.80,"v2.m":.05,"v2.z":.42,"cr.m":.35,"cr.z":.34,"c2.m":.35,"c2.z":1.28}
for k,(m,y,z) in dict(bo=(.35,1.2,.33),bk=(.35,1.24,1.27),l1=(.35,1.2,1.02),l2=(.06,.65,.66),l3=(.1,.7,.88),pt=(.01,.26,.58),pb=(.01,.26,.46),gt=(.06,.65,.80),gb=(.05,.65,.68),nm=(.03,.37,.95),gl=(.3,1.2,1.52),tb=(.4,1.05,3.1)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-4.,1.2,1.6,1.8,0.,1.5),1500)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Busworld_Europe_2025*P1051901*")[0]}; CUTS,SHIFT=[12.962],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("boL.y",1.20),("bkL.y",1.24),("pt.z",.58),("tb.z",3.05),("bo.z",.34),("glL.y",1.23)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); print({k:v.round(2).tolist() for k,v in R[1].items()})

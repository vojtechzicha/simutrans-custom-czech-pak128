"""Iveco Streetway 12M / 18,75M: axles, doors, panes and roof off the drawings in Iveco's brochure "Streetway" (p. 9: 2.70 / 5.90 / 3.40; 2.68 / 5.90 / 6.76 / 3.41 m), the off side off its p. 11; the face here, off "Předváděcí vůz Iveco Streetway 12M v Pardubicich" (1920 px)."""
from solve import solve,report,onplane
O=[]; HW=1.27
G_={1:lambda X,Y:(180+X/1.25,120+Y/1.25)}
def wheel(p,X,Y,b,m,s): x,y=G_[p](X,Y); k=("wF" if m<5 else "wB")+"R.y"; O.append((p,x,y,m,k,.46)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,663,958,1108,2.70,-1); wheel(1,180,848,945,8.60,-1)
for n,a,b in ((.475,(968,320),(990,1095)),(1.836,(757,320),(770,1025)),(4.765,(432,450),(432,930)),(6.16,(322,440),(325,905))): joint(1,n,a,b,-1)
edge(1,2.72,-1,(200,405),(450,312),(750,190),(960,110)); edge(1,.34,-1,(560,975),(430,938),(330,908))
for k,(R,L) in dict(wb=((990,828),(1830,810)),wm=((1200,848),(1600,830)),la=((1008,882),(1835,868)),li=((1285,1020),(1705,990)),lt=((1290,985),(1705,955)),l1=((1160,958),(1790,922)),l2=((1225,973),(1747,940)),pt=((1437,1040),(1605,1028)),pb=((1437,1093),(1603,1078)),fg=((1180,1077),(1785,1028)),bo=((1215,1103),(1700,1070)),dt=((1005,85),(1785,145)),db=((1075,230),(1790,272)),di=((1140,95),(1520,98))).items(): pair(1,k,R,L)
GUESS={"wFR.y":-1.2,"wBR.y":-1.2}
for k,(m,y,z) in dict(wb=(.3,1.24,1.0),wm=(.05,.6,.95),la=(.3,1.22,.85),li=(.05,.6,.55),lt=(.05,.6,.63),l1=(.12,.95,.66),l2=(.08,.8,.62),pt=(.0,.26,.5),pb=(.0,.26,.38),fg=(.15,.98,.43),bo=(.08,.8,.33),dt=(.3,1.1,2.85),db=(.3,1.1,2.4),di=(.25,.8,2.8)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1215,(-4.5,4.2,1.6,-2.3,0.,1.5),1600)}
import glob; PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"*Streetway_12M_v_Pardub*")[0]}; CUTS,SHIFT=[12.0],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n!="diL.y"]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})

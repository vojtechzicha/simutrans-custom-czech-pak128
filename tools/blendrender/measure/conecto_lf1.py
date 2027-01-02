"""Mercedes-Benz Conecto LF of 2007-2014 on the axles of the Citaro (11.950 m = 2.705 + 5.845 + 3.400, 2.55 wide): nose and off side "DOD PROBO BUS 2014, autobus Mercedes-Benz Conecto" (1SP 7500) (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.275; G=lambda X,Y:(180+X/1.17,340+Y/1.17)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"L.y",.48)); O.append((1,x,G(X,b)[1],m,e+"L.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def spot(k,X,Y): O.append((1,*G(X,Y),k+".m",1,k+".z"))
wheel(1045,765,885,2.705,"wF"); wheel(1640,672,752,8.55,"wB"); edge("bz",(735,545),(900,543),(1190,540),(1580,540),(1805,538)); edge("gt",(620,40),(950,115),(1500,245),(1805,316)); edge("sk",(605,885),(970,830),(1130,800),(1590,713)); joint(11.88,(1810,325),(1810,662))
for n,a,b in (("q0",(603,140),(603,885)),("q1",(903,215),(903,770)),("q2",(1186,280),(1186,790)),("q3",(1400,330),(1400,745)),("q4",(1590,372),(1590,540))): joint(n,a,b)
for k,X,Y in (("s1",490,620),("s2",600,648),("s3",662,638),("s4",735,545)): spot(k,X,Y)
for k,(R,L) in dict(lo=((52,712),(515,758)),li=(None,(380,785)),lt=(None,(428,728)),fo=((92,768),(400,812)),pt=((185,795),(283,810)),pb=((187,833),(283,845)),sf=((68,630),(430,655)),sc=((58,592),(462,592)),tb=((150,112),(530,47)),bu=((50,735),(600,777)),bo=((52,825),(600,885)),dt=((125,130),(520,65)),db=((105,210),(500,165))).items(): pair(k,R,L)
O.append((1,*G(231,741),"st.m",0,"st.z"))
GUESS={"wFL.y":1.2,"wBL.y":1.2,"st.m":.02,"st.z":.75,**dict(bz=1.25,gt=2.72,sk=.28,q0=.35,q1=1.8,q2=3.6,q3=5.5,q4=7.6)}
for k,(m,z) in dict(s1=(.3,1.1),s2=(.35,.9),s3=(.8,.9),s4=(1.2,1.25)).items(): GUESS.update({k+".m":m,k+".z":z})
for k,(m,y,z) in dict(lo=(.35,1.2,.78),li=(.08,.7,.60),lt=(.1,.85,.82),fo=(.15,.85,.50),pt=(.01,.26,.55),pb=(.01,.26,.44),sf=(.12,.9,1.02),sc=(.2,1.1,1.15),tb=(.4,1.1,2.8),bu=(.35,1.25,.60),bo=(.35,1.2,.3),dt=(.35,1.0,2.7),db=(.3,1.0,2.4)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-4.6,-5.2,1.6,.75,0.,1.5),1900)}; FILES={1:glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/DOD_PROBO*Conecto*")[0]}; CUTS,SHIFT=[11.95],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("boL.y",1.20),("wFL.y",1.2),("wBL.y",1.2),("buL.y",1.25),("li.m",.08),("lt.m",.15)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,s=1: [onplane(c[1],F[1],(960,720),*G(*q),HW=HW,side=s) for q in Q]
    print("driver",S(((610,195),(862,230),(862,470),(610,470)))); print("louvre",S(((1745,315),(1785,520)))); print("slides",S(((933,240),(1170,325),(1200,300),(1390,360))))

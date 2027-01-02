"""Irisbus Arway 12M: Irisbus' sheet of 2005 gives 11.991 m = 2.498 + 6.200 + 3.293, 2.500 wide, 3.454 high with the air conditioning. Nose and door side "Most, 1. nám., Arway, Kavka" (6U4 4846), tail and door side "IrisbusArwayb" (3C3 7535 of ČSAD Jihotrans) (1920 px). The tail is the Evadys H's too."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.25; A1=2.498; A2=A1+float(os.environ.get("WB","6.2")); LN=A2+3.293
G_={1:lambda X,Y:(90+X/1.22,60+Y/1.22),2:lambda X,Y:(170+X/1.16,50+Y/1.16)}
def wheel(p,X,Y,b,m,s,e): x,y=G_[p](X,Y); k=e+"LR"[s<0]+".y"; O.append((p,x,y,m,k,.50)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(p,k,X,Y): O.append((p,*G_[p](X,Y),k+".m",0,k+".z"))
wheel(1,152,1080,1245,A2,-1,"wB"); edge(1,"bz",-1,(25,653),(240,660),(460,671),(605,676)); edge(1,"mo",-1,(65,833),(190,855),(460,893),(610,935)); edge(1,"sk",-1,(75,1100),(245,1168),(468,1255),(690,1350))
for n,a,b in (("dA",(697,440),(697,1355)),("dB",(615,330),(612,1310)),("dC",(257,310),(247,1170)),("dD",(210,315),(190,1145))): joint(1,n,a,b,-1)
wheel(2,1330,1088,1245,A2,-1,"wB"); wheel(2,1725,945,1035,A1,-1,"wF"); edge(2,"bz",-1,(822,675),(1085,685),(1435,698),(1770,716)); edge(2,"mo",-1,(1085,912),(1235,890),(1430,860),(1620,836)); edge(2,"gt",-1,(790,70),(1200,255),(1500,385),(1780,510)); edge(2,"sk",-1,(820,1302),(1085,1235),(1265,1160),(1500,1070))
for n,a,b in (("dC",(1497,455),(1502,1070)),("dD",(1418,420),(1432,1095)),("dB",(1765,550),(1775,945)),("tE",(820,660),(820,1302))): joint(2,n,a,b,-1)
for p,Q in {1:dict(la=((720,1135),None),lb=((935,1135),(1640,1135)),lc=((935,1210),(1640,1205)),fo=((785,1315),None),pt=((1172,1272),(1408,1270)),pb=((1172,1335),(1408,1335)),cr=((940,1085),(1620,1095)),bk=((700,840),None),hd=((945,1100),(1630,1100)),tb=((745,75),(1700,92))),
 2:dict(w1=((715,30),(90,175)),w2=((650,440),(70,505)),k1=((732,965),(25,922)),k2=((723,1045),(33,990)),k3=((710,1088),(40,1024)),k4=((695,1138),(50,1064)),q1=((418,1043),(260,1030)),q2=((415,1100),(260,1085)),bu=((728,1165),(25,1090)),pn=((728,575),(28,618)),bb=((735,1320),(40,1205)),fo2=((665,1220),(52,1135)))}.items():
    for k,(R,L) in Q.items(): pair(p,("T" if p==2 else "")+k,R,L)
mid(1,"v0",1290,930); mid(1,"v1",1290,1100); mid(1,"st",1290,1192); mid(1,"v2",1290,1370)
GUESS={"wFR.y":-1.18,"wBR.y":-1.18,"v0.m":.05,"v0.z":1.2,"v1.m":.02,"v1.z":.85,"st.m":.0,"st.z":.68,"v2.m":.05,"v2.z":.32,**dict(bz=1.80,mo=1.2,gt=3.05,sk=.36,dA=.35,dB=1.3,dC=6.9,dD=7.8,tE=LN-.1)}
for k,(m,y,z) in dict(la=(.25,1.18,.80),lb=(.1,.75,.80),lc=(.1,.75,.64),fo=(.2,1.05,.45),pt=(.01,.26,.53),pb=(.01,.26,.41),cr=(.05,.72,.90),bk=(.4,1.24,1.38),hd=(.05,.72,.87),tb=(.4,1.0,3.15),Tw1=(LN-.3,1.05,3.1),Tw2=(LN-.1,.95,2.1),Tk1=(LN-.02,1.05,1.05),Tk2=(LN-.02,1.03,.92),Tk3=(LN-.02,1.01,.80),Tk4=(LN-.02,.98,.68),Tq1=(LN,.26,.90),Tq2=(LN,.26,.78),Tbu=(LN-.03,1.08,.62),Tpn=(LN-.03,1.08,1.85),Tbb=(LN-.08,1.15,.38),Tfo2=(LN-.03,.95,.5)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-6.,2.2,1.6,1.9,0.,1.5),1800),2:(1920,1437,(16.5,4.,1.6,2.25,0.,1.5),1700)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"Most__1__nám___Arway*")[0],2:glob.glob(PIC+"IrisbusArwayb*")[0]}; CUTS,SHIFT=[float(v) for v in os.environ.get("CUT","11.991").split(",")],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("laR.y",-1.12),("foR.y",-1.03),("bkR.y",-1.24),("la.m",.2),("fo.m",.2),("bk.m",.35),("pt.m",.01),("Tq1.m",LN-.01),("wFR.y",-1.17),("wBR.y",-1.17),("TbbL.y",1.17),("sk",.36)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k: [onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("louvre R",S(2,((865,880),(925,885),(948,1030),(868,1040)),side=-1)); print("door belt",S(1,((620,675),(690,900),(632,1235),(672,1000)),side=-1)); print("panes R",S(2,((855,680),(970,400),(1215,400),(1615,560)),side=-1))

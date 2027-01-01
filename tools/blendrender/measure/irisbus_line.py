"""Irisbus Crossway, high floor: off side and face of the 12M "Kuřim, autobusový terminál, Irisbus Crossway 12M (4B5 3307)", door side of the 12,8M with two double doors "Nádraží Veleslavín, Crossway Exprescar" (1920 px). Irisbus's sheet IRIUS110705208 (10,6M: 10.655 m = 2.063 + 5.300 + 3.292); the 12,8M is 12.760 m with a wheelbase of 6.965, so the front overhang of the long ones is 2.503 m; 12M with 6.200 m."""
from solve import solve,report,onplane
O=[]; HW=1.275
G_={1:lambda X,Y:(440+X/1.35,580+Y/1.35),2:lambda X,Y:(270+X/1.16,280+Y/1.16)}
def wheel(p,X,Y,b,m,s,e): x,y=G_[p](X,Y); k=e+"LR"[s<0]+".y"; O.append((p,x,y,m,k,.475)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,815,683,798,2.503,1,"wF"); wheel(1,1541,638,732,"a12",1,"wB")
for n,a,b in (("L1",(740,145),(745,397)),("L2",(945,160),(946,400)),("L3",(1155,175),(1155,403)),("Lr",(1818,186),(1828,409))): joint(1,n,a,b,1)
edge(1,"bz",1,(760,398),(1200,403),(1800,409)); edge(1,"top",1,(505,85),(1000,120),(1500,156),(1800,180)); edge(1,"sk",1,(940,720),(1200,705),(1470,688)); edge(1,"mo",1,(500,542),(720,539),(1160,530),(1480,522))
wheel(2,988,705,818,2.503,-1,"wF"); wheel(2,240,605,682,"a128",-1,"wB")
for n,a,b in (("D1a",(1448,165),(1438,815)),("D1b",(1110,195),(1106,775)),("D2a",(405,272),(405,662)),("D2b",(283,280),(277,650)),("R1",(745,190),(745,410)),("R2",(563,210),(563,412)),("Rr",(50,262),(45,415))): joint(2,n,a,b,-1)
edge(2,"bz",-1,(60,415),(270,414),(600,411),(1090,408)); edge(2,"top",-1,(60,253),(600,178),(1000,120),(1380,62)); edge(2,"sk",-1,(440,665),(650,695),(880,735)); edge(2,"mo",-1,(120,502),(450,520),(1000,550),(1090,557))
for p,Q in {1:dict(wb=((62,462),(486,480)),wt=((100,90),(478,78)),cr=((52,538),(498,520)),ci=((97,590),(355,608)),hi=((95,605),(357,628)),ho=((52,603),(466,632)),li=((95,645),(357,672)),lo=((52,642),(466,672)),pt=((185,695),(267,700)),pb=((185,722),(267,727)),fo=((57,685),(410,722))),
 2:dict(wb=((1440,500),(1795,497)),hi=((1548,675),None),ho=((1443,678),None),li=((1548,720),None),lo=((1443,717),None),ci=((1545,648),(1795,628)),cr=((1442,570),None),pt=((1620,748),(1690,738)),pb=((1620,786),(1690,776)),fo=((1483,778),None))}.items():
    for k,(R,L) in Q.items(): pair(p,k,R,L)
GUESS={"wFL.y":1.2,"wFR.y":-1.2,"wBL.y":1.2,"wBR.y":-1.2,**dict(a12=8.8,a128=9.5,D1a=.42,D1b=1.9,D2a=7.1,D2b=8.5,R1=3.9,R2=5.5,Rr=12.5,L1=1.9,L2=3.4,L3=5.,Lr=11.8,bz=1.65,top=3.05,sk=.3,mo=1.15)}
for k,(m,y,z) in dict(wb=(.33,1.27,1.4),wt=(.5,1.2,3.),cr=(.35,1.3,1.2),ci=(.1,.8,.85),hi=(.09,.8,.78),ho=(.29,1.24,.78),li=(.09,.8,.62),lo=(.29,1.24,.62),pt=(.1,.25,.55),pb=(.1,.25,.42),fo=(.14,1.02,.45)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-9.,-7.5,1.6,3.,0.,1.5),3716),2:(1920,1393,(-3.,8.,1.6,4.5,0.,1.5),2100)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:PIC+"Kuřim__autobusový_terminál__Irisbus_Crossway_12M__4B5_3307__jpg.jpg",2:PIC+"Nádraží_Veleslavín__Crossway_Exprescar_jpg.jpg"}; import os; CUTS,SHIFT=[float(os.environ.get("CUT","12.0"))],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("a12",8.703),("a128",9.468)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.08); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k:[onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("wedge",S(1,((500,520),(620,458),(740,398)),side=1)); print("grille L",S(1,((1728,515),(1805,497),(1805,620),(1728,635)),side=1)); print("grille R",S(2,((52,480),(68,480),(72,525),(54,522)),side=-1)); print("hoppers",S(2,((575,232),(733,207),(577,258),(733,240),(92,285),(175,278),(92,305),(175,300)),side=-1)); print("Tišnov stripes",S(1,((1070,505),(1048,530),(1815,492),(1815,513),(890,540),(872,563),(1480,522),(1480,545)),side=1)); print("door tops",S(2,((1448,168),(405,272)),side=-1)); print("unit",S(2,((325,188),(345,155),(690,130)),side=-.6))

"""Karosa C 955 Récréo on the chassis of the Axer (2.355 / 8.625 m, 11.990 m, measure/axer.py): door side and nose "Karosa Recreo Autobusová doprava StiBus" (5C4 8399, 1014 px), off side and tail "Praha, Na Knížecí, Karosa C 955, PROBO BUS" (1S2 7307, 1920 px)."""
import glob,os
from solve import solve,report,onplane
O=[]; HW=1.25; A1=2.355; A2=A1+float(os.environ.get("WB","6.27")); LN=A2+3.365
G_={1:lambda X,Y:(130+X/2.45,290+Y/2.45),2:lambda X,Y:(330+X/1.3,280+Y/1.3)}
def wheel(p,X,Y,b,m,s,e): x,y=G_[p](X,Y); k=e+"LR"[s<0]+".y"; O.append((p,x,y,m,k,.49)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,800,822,965,A1,-1,"wF"); wheel(1,205,705,800,A2,-1,"wB"); edge(1,"bz",-1,(55,472),(440,468),(920,470)); edge(1,"mo",-1,(55,585),(350,607),(640,640),(925,672)); edge(1,"sk",-1,(40,690),(170,735),(390,790),(690,865),(905,920)); edge(1,"gt",-1,(70,305),(440,245),(900,160))
for n,a,b in (("dA",(1115,130),(1140,965)),("dB",(930,180),(945,930)),("dC",(345,275),(355,780)),("dD",(280,290),(280,770)),("q1",(890,160),(875,460)),("q2",(630,200),(630,460)),("q3",(432,245),(430,465)),("q4",(165,290),(160,465))): joint(1,n,a,b,-1)
for k,(R,L) in dict(l1=((1240,830),(1738,758)),l3=((1290,830),None),gr=((1425,805),(1680,768)),pt=((1510,845),(1630,822)),sc=((1140,540),(1745,508)),jo=((1135,775),(1750,710)),bo=((1150,968),(1765,830)),tb=((1130,100),(1685,140))).items(): pair(1,k,R,L)
wheel(2,738,710,825,A2,1,"vB"); wheel(2,155,612,690,A1,1,"vF"); edge(2,"bz",1,(40,404),(600,405),(1248,408)); edge(2,"mo",1,(85,514),(580,560),(1240,625)); edge(2,"gt",1,(190,245),(690,172),(1240,100)); edge(2,"sk",1,(190,655),(630,742),(820,780),(1240,800))
for n,a,b in (("e1",(1245,100),(1240,395)),("e2",(985,130),(985,395)),("e3",(700,170),(695,400)),("tE",(1265,60),(1252,815))): joint(2,n,a,b,1)
for k,(R,L) in dict(T1=((1768,510),(1322,522)),T2=((1768,690),(1322,748)),w1=((1745,120),(1413,100)),w2=((1742,345),(1420,332)),pt=((1642,633),(1540,640)),pb=((1642,672),(1540,682)),bt=((1772,700),(1255,752)),bb=((1765,760),(1260,820)),tl=((1755,165),(1395,125))).items(): pair(2,"T"+k,R,L)
GUESS={"wFR.y":-1.17,"wBR.y":-1.17,"vFL.y":1.17,"vBL.y":1.17,**dict(bz=1.785,mo=1.146,sk=.385,gt=2.85,dA=.35,dB=1.3,dC=6.,dD=7.,q1=1.7,q2=3.2,q3=4.7,q4=9.,e1=LN-.4,e2=LN-2.,e3=LN-3.5,tE=LN-.3)}
for k,(m,y,z) in dict(l1=(.2,.95,.75),l3=(.2,.8,.75),gr=(.05,.5,.85),pt=(.01,.26,.65),sc=(.2,1.24,1.5),jo=(.2,1.24,.95),bo=(.25,1.15,.36),tb=(.3,1.05,2.95),TT1=(LN-.03,1.1,1.4),TT2=(LN-.03,1.1,.75),Tw1=(LN-.15,1.,2.9),Tw2=(LN-.03,1.,2.0),Tpt=(LN-.01,.26,1.0),Tpb=(LN-.01,.26,.88),Tbt=(LN-.02,1.2,.7),Tbb=(LN-.02,1.2,.45),Ttl=(LN-.15,1.1,2.8)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1014,730,(-4.5,3.,1.6,2.1,0.,1.5),900),2:(1920,1440,(17.5,-6.5,1.6,.95,0.,1.5),1800)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"Karosa_Recreo*")[0],2:glob.glob(PIC+"Praha__Na_Kn*C_955__PROBO*")[0]}; CUTS,SHIFT=[LN],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("bz",1.785),("mo",1.146),("sk",.385),("pt.m",.01),("Tpt.m",LN-.01),("scL.y",1.24),("joL.y",1.24),("boL.y",1.18),("TbtL.y",1.2),("wFR.y",-1.17),("wBR.y",-1.17),("vFL.y",1.17),("vBL.y",1.17)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); print({k:v.round(2).tolist() for k,v in R[1].items()})

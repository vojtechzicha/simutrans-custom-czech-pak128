"""Irisbus / Iveco Magelys Pro: the maker's sheets give 12.200 and 12.765 m = 2.619 + 6.321 / 6.886 + 3.260, 2.55 wide, 3.62 high with the unit; doors, belt and heights off the drawings (137.3 px a metre). Nose "Irisbus Magelys Pro (vue avant) - Pullman Savoyard (Lavours)", tail "Irisbus Magelys Pro (vue arrière) - LysExpress (Annecy)" (1920 px). W1, W2 = the wheelbases tried."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.275; A1=2.619; W1,W2=[float(v) for v in os.environ.get("WB","6.886,6.321").split(",")]; LN=A1+W2+3.26
G_={1:lambda X,Y:(60+X,290+Y),2:lambda X,Y:(120+X/1.07,290+Y/1.07)}
def wheel(p,X,Y,b,m,e): x,y=G_[p](X,Y); O.append((p,x,y,m,e+"L.y",.50)); O.append((p,x,G_[p](X,b)[1],m,e+"L.y",.0))
def joint(p,n,a,b): [O.append((p,*G_[p](*q),n,1,None)) for q in (a,b)]
def edge(p,z,*Q): [O.append((p,*G_[p](*q),None,1,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(p,k,X,Y): O.append((p,*G_[p](X,Y),k+".m",0,k+".z"))
def spot(p,k,X,Y): O.append((p,*G_[p](X,Y),k+".m",1,k+".z"))
wheel(1,1040,810,940,A1,"wF"); wheel(1,1632,700,793,A1+W1,"wB"); edge(1,2.09,(1035,395),(1350,402),(1790,412)); edge(1,"rf",(900,20),(1200,75),(1700,180)); edge(1,"sk",(740,928),(880,897),(1120,846),(1340,803)); edge(1,"mo",(888,567),(1140,551),(1690,523))
for k,X,Y in (("s1",735,705),("s2",888,510),("s3",960,430),("s4",1035,395)): spot(1,k,X,Y)
mid(1,"st",362,745); mid(1,"v0",400,702); mid(1,"v1",370,900)
wheel(2,823,790,905,A1+W2,"wB"); wheel(2,170,705,780,A1,"wF"); edge(2,2.09,(190,450),(620,437),(1335,410)); edge(2,"mo",(75,547),(620,560),(1335,583)); edge(2,"rf",(310,200),(900,100),(1320,28)); edge(2,"sk",(215,742),(755,820),(910,850),(1130,880)); joint(2,"tE",(1338,410),(1345,888))
for k,X,Y in (("g1",950,600),("g2",1100,855),("g3",1115,605),("g4",1318,862)): spot(2,k,X,Y)
for p,Q in {1:dict(la=((150,768),(650,798)),lb=((182,808),(588,835)),lc=((163,855),(632,893)),ch=((205,707),(668,704)),ct=((165,745),(617,775)),ov=((208,710),(552,727)),pt=((307,848),(432,853)),pb=((307,880),(432,886)),bo=((145,888),(722,932)),gl=((140,508),(690,548))),
 2:dict(k1=((1779,610),(1418,633)),k2=((1779,645),(1421,674)),k3=((1779,680),(1422,714)),k4=((1757,740),(1455,777)),jo=((1770,565),(1427,583)),w1=((1752,105),(1410,128)),w2=((1715,262),(1510,248)),nm=((1755,432),(1445,420)),q1=((1565,668),(1478,670)),q2=((1565,700),(1478,705)),bb=((1790,800),(1462,880)))}.items():
    for k,(R,L) in Q.items(): pair(p,("T" if p==2 else "")+k,R,L)
mid(2,"Tv",1605,290)
GUESS={"wFL.y":1.2,"wBL.y":1.2,"st.m":.02,"st.z":.92,"v0.m":.05,"v0.z":1.1,"v1.m":.05,"v1.z":.35,"Tv.m":LN-.05,"Tv.z":2.5,**dict(rf=3.35,mo=1.49,sk=.34,tE=LN-.35)}
for k,(m,z) in dict(s1=(.4,1.2),s2=(1.3,1.65),s3=(1.9,1.95),s4=(2.7,2.09),g1=(LN-2.6,1.3),g2=(LN-1.7,.45),g3=(LN-1.6,1.3),g4=(LN-.5,.45)).items(): GUESS.update({k+".m":m,k+".z":z})
for k,(m,y,z) in dict(la=(.35,1.15,.82),lb=(.15,.95,.72),lc=(.25,1.1,.5),ch=(.15,.95,1.1),ct=(.3,1.1,.95),ov=(.08,.65,1.0),pt=(.01,.26,.62),pb=(.01,.26,.5),bo=(.4,1.2,.34),gl=(.35,1.15,1.6),Tk1=(LN-.05,1.15,1.15),Tk2=(LN-.05,1.15,1.0),Tk3=(LN-.05,1.15,.85),Tk4=(LN-.02,1.0,.68),Tjo=(LN-.05,1.15,1.45),Tw1=(LN-.25,1.1,3.1),Tw2=(LN-.08,.7,2.6),Tnm=(LN-.02,1.0,2.0),Tq1=(LN,.26,1.0),Tq2=(LN,.26,.88),Tbb=(LN-.05,1.1,.42)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-6.5,-5.5,1.6,.95,0.,1.5),1900),2:(1920,1440,(19.,-7.5,1.6,11.6,0.,1.5),1900)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"*Magelys_Pro__vue_avant*Pullman*")[0],2:glob.glob(PIC+"*Magelys_Pro__vue_arri*LysExpress*")[0]}; CUTS,SHIFT=[float(v) for v in os.environ.get("CUT","12.765").split(",")],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("Tq1.m",LN-.01),("boL.y",1.20),("TbbL.y",1.12),("wFL.y",1.2),("wBL.y",1.2)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k: [onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("outline nose",S(1,((135,650),(160,400),(200,240),(300,70),(400,20),(560,5)),side=0.)); print("top lamp, rear pillar",S(2,((1315,50),(1350,145),(1405,130),(1365,390)),side=1)); print("mirror",S(1,((640,110),(740,325)),side=1.3))

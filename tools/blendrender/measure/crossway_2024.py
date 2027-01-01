"""Iveco Crossway LE with the face of 2024: "Iveco Crossway HYB, Busworld Europe 2023, Brussels (P1140188)" (door side), "Kroměříž, Crossway (2 generace)" (off side), "Vyškov, Iveco Crossway LE (2 generace)" (front) (1920 px). The body behind the face is that of 2013; 2.725 / 8.755 m. The show bus may be the 13M: tied to 9.67 m the belt came out at 1.52 instead of 1.47 m, so the heights of the face are taken from the 12 m solution, times 1.012 (its belt 1.453)."""
from solve import solve,report,onplane
O=[]; HW=1.275
G_={1:lambda X,Y:(90+X/1.04,270+Y/1.04),11:lambda X,Y:(1480+X/2.6,380+Y/2.6),2:lambda X,Y:(200+X/1.33,480+Y/1.33),3:lambda X,Y:(780+X/2.2,280+Y/2.2)}
def wheel(p,X,Y,b,m,s): x,y=G_[p](X,Y); k=("wF" if m<5 else "wB")+"LR"[s<0]+".y"; O.append((p,x,y,m,k,.475)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,q,k,R=None,L=None): [v and O.append((p,*G_[q](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,1050,612,712,2.725,-1); wheel(1,290,560,636,8.755,-1)
for n,a,b in (("D1a",(1468,185),(1470,685)),("D1b",(1297,180),(1290,665)),("R1",(1182,135),(1173,655)),("R2",(930,155),(917,640)),("R3",(707,180),(700,630)),("D2a",(600,235),(592,605)),("D2b",(440,240),(437,602)),("R6",(212,215),(205,588))): joint(1,n,a,b,-1)
edge(1,"bz",-1,(30,407),(430,406),(700,405),(1285,404))
wheel(2,1160,672,806,2.725,1); wheel(2,1642,590,692,8.755,1); edge(2,"bz",1,(1240,406),(1500,399),(1810,390))
for n,a,b in (("J1",(1077,500),(1077,735)),("J3",(1382,405),(1385,680)),("J4",(1503,400),(1503,655))): joint(2,n,a,b,1)
for k,R,L in (("bc",(100,970),(880,1000)),("bk",(505,1055),(795,1040)),("gb",(145,855),None),("lo",(160,1138),None),("li",(465,1232),(810,1210)),("lb",(470,1345),(808,1302)),("tt",(505,1250),(775,1245)),("tu",(480,1300),(805,1280)),("pt",(588,1317),(723,1305)),("pb",(588,1380),(723,1365)),("bo",(110,1425),None)): pair(1,11,k,R,L)
for k,R,L in (("bc",(195,572),(870,545)),("bk",(365,603),(660,603)),("lo",(203,665),(860,635)),("li",(310,710),(665,698)),("lb",(322,757),(655,752)),("tt",(350,708),(655,708)),("tu",(330,733),(655,733)),("pt",(409,740),(551,738)),("pb",(409,782),(551,780)),("bo",(215,783),(860,787))): pair(2,2,k,R,L)
for k,R,L in (("bc",(245,990),(1378,992)),("bk",(570,1055),(1090,1055)),("lo",(250,1117),(1372,1130)),("li",(520,1200),(1135,1200)),("lb",(543,1288),(1112,1285)),("tt",(525,1215),(1135,1213)),("tu",(535,1240),(1125,1240)),("pt",(707,1258),(947,1258)),("pb",(707,1318),(947,1315)),("bo",(265,1325),(1360,1320)),("st",(275,155),(1350,160)),("gl",(300,885),(1370,880)),("dt",(445,237),(1205,240)),("db",(445,350),(1205,352)),("Ro",(330,95),(1290,100))): pair(3,3,k,R,L)
GUESS={"wFL.y":1.2,"wFR.y":-1.2,"wBL.y":1.2,"wBR.y":-1.2,**dict(D1a=.45,D1b=1.38,R1=1.95,R2=3.5,R3=5.,D2a=5.86,D2b=7.19,R6=9.55,J1=1.9,J3=5.,J4=6.5,bz=1.47)}
for k,(m,y,z) in dict(bc=(.4,1.25,1.05),bk=(.08,.62,.9),gb=(.35,1.2,1.3),lo=(.3,1.2,.75),li=(.1,.68,.6),lb=(.12,.64,.42),tt=(.08,.66,.58),tu=(.08,.66,.52),pt=(.02,.26,.5),pb=(.02,.26,.37),bo=(.35,1.2,.33),st=(.45,1.15,2.95),gl=(.25,1.2,1.3),dt=(.35,.85,2.75),db=(.3,.85,2.5),Ro=(.6,1.05,3.05)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1280,(-3.,12.,1.6,4.5,0.,1.4),2560),2:(1920,1440,(-5.,-5.5,1.6,2.5,0.,1.4),1553),3:(1920,1440,(-7.5,1.,1.6,0.,0.,1.5),1553)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; import glob; FILES={1:glob.glob(PIC+"*P1140188*")[0],2:PIC+"Kroměříž__Crossway__2_generace__jpg.jpg",3:PIC+"Vyškov__Iveco_Crossway_LE__2_generace__jpg.jpg"}; CUTS,SHIFT=[12.05],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("wFL.y","wFR.y",1),("wBL.y","wBR.y",1)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM and n[0]!="w"]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.06); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k:[onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("wedge",S(2,((932,582),(1222,406),(895,540),(875,545)),side=1)); print("roof units HYB",S(1,((600,112),(610,92),(875,62),(1215,28),(1290,55),(90,165),(105,140),(215,128),(285,140)),side=-.8)); print("grille R",S(1,((30,432),(105,435),(105,555),(30,532)),side=-1)); print("Z-Group",S(2,((1218,585),(1312,474),(1358,545),(1250,700),(1345,545),(1415,675),(1700,95),(1660,300),(1690,500),(1785,290),(1725,600)),side=1))

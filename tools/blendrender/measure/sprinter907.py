"""Mercedes-Benz Sprinter of 2018 (907), extra long: 7.367 m = 1.026 + 4.325 + 2.016, 2.020 wide, tyres .70 m. Nose and off side "E-Mercus, Busworld Europe 2025, Brussels (20251002-P1051651)" and "Mercedes-Benz Sprinter City 35 GR-225-QX" (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.01
G_={1:lambda X,Y:(200+X/1.15,260+Y/1.15),2:lambda X,Y:(290+X/1.4,200+Y/1.4)}
def wheel(p,X,Y,b,m,e): x,y=G_[p](X,Y); O.append((p,x,y,m,e+"L.y",.35)); O.append((p,x,G_[p](X,b)[1],m,e+"L.y",.0))
def joint(p,n,a,b): [O.append((p,*G_[p](*q),n,1,None)) for q in (a,b)]
def edge(p,z,*Q): [O.append((p,*G_[p](*q),None,1,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,797,975,1138,1.026,"wF"); wheel(1,1605,738,858,5.351,"wB"); wheel(2,832,938,1120,1.026,"wF"); wheel(2,1560,780,893,5.351,"wB")
edge(1,"bz",(1190,505),(1410,482),(1690,455)); edge(1,"sk",(940,952),(1150,885),(1400,808),(1505,772)); edge(1,"mo",(935,855),(1150,800),(1415,665),(1550,635)) if False else None; edge(1,"gt",(1090,118),(1400,165),(1690,212))
edge(2,"bz2",(1155,527),(1395,513),(1560,505)); edge(2,"sk2",(960,985),(1140,940),(1390,870),(1518,838)); edge(2,"gt2",(1105,110),(1350,155),(1540,195)); joint(2,"p0",(1105,115),(1155,525)); joint(1,"c1",(1130,350),(1140,600))
for k,(a,b) in dict(h0=((755,500),(810,455)),h1=((910,210),(945,185))).items(): O.append((1,*G_[1](*a),k+".m",k+".y",k+".z")); O.append((2,*G_[2](*b),k+".m",k+".y",k+".z"))
for p,Q in {1:dict(l1=(None,(662,643)),l2=(None,(385,757)),g1=((48,662),(390,690)),g2=((95,848),(300,868)),pt=((85,942),(222,965)),pb=((85,1000),(222,1022)),fo=(None,(497,912)),w0=((265,495),(755,502)),w1=((480,235),(908,210)),i1=((85,862),(315,893)),i2=((140,918),(285,938)),bo=((25,930),(655,1040))),
 2:dict(l1=(None,(725,597)),l2=(None,(455,695)),g1=((88,600),(425,635)),g2=((110,755),(345,778)),pt=((115,880),(272,910)),pb=((115,938),(272,965)),fo=(None,(563,858)),w0=((290,440),(805,462)),w1=((475,212),(945,187)),i1=((118,795),(370,818)),i2=((160,848),(335,870)),d1=((535,78),(905,40)),d2=((495,172),(895,142)))}.items():
    for k,(R,L) in Q.items(): pair(p,k,R,L)
GUESS={"wFL.y":.95,"wBL.y":.97,"h0.y":.83,"h1.y":.76,**dict(bz=1.40,bz2=1.25,sk=.33,sk2=.30,gt=2.35,gt2=2.30,p0=2.5,c1=2.45)}; GUESS.update({"h0.m":.95,"h0.z":1.45,"h1.m":1.6,"h1.z":2.1})
for k,(m,y,z) in dict(l1=(.60,.92,1.16),l2=(.10,.50,.90),g1=(.10,.50,1.08),g2=(.05,.33,.72),pt=(.01,.26,.50),pb=(.01,.26,.39),fo=(.15,.72,.55),w0=(.95,.83,1.45),w1=(1.62,.75,2.12),i1=(.03,.40,.66),i2=(.03,.28,.55),bo=(.30,.92,.30),d1=(1.75,.62,2.65),d2=(1.55,.66,2.35)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-3.2,-3.3,1.6,.85,0.,1.5),1700),2:(1920,1080,(-2.8,-2.6,1.6,.85,0.,1.5),1500)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"E_Mercus*")[0],2:glob.glob(PIC+"Mercedes_Benz_Sprinter_City_35_GR*")[0]}; CUTS,SHIFT=[float(os.environ.get("CUT","7.367"))],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("wFL.y",.95),("wBL.y",.97),("pt.m",.01),("l1L.y",.93),("w0L.y",.83)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    O[:]=[o for o in O if o]; R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k: [onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("outline",S(2,((30,860),(80,600),(200,490),(290,440),(470,210),(495,172),(530,75),(910,30),(1060,40)),side=.5)); print("cab window",S(2,((860,520),(905,490),(1022,490),(1100,440),(1095,205),(990,215)),side=1)); print("posts",S(2,((1155,520),(1345,300),(1525,300),(1720,490)),side=1)); print("roof 1",S(1,((800,65),(1035,28),(1180,70),(1560,125),(1690,165)),side=.8))

"""Irisbus Evadys H (11.995 and 12.793 m = 2.535 + 6.200 / 6.965 + 3.293; 2.55 wide): heights, doors and panes off the drawings in Irisbus' sheet of 2010 (139.9 px a metre), nose and off side "Irisbus Evadys H 12,8" (9C3 6312 of StiBus). Iveco Evadys of 2016: "Charvonnex … Iveco Evadys n°1913", its rear axle a2 comes out free (1920 px)."""
import os,glob
from solve import solve,report,onplane
O=[]; HW=1.275
G_={1:lambda X,Y:(200+X/1.18,60+Y/1.18),2:lambda X,Y:(200+X/1.2,110+Y/1.2)}
def wheel(p,X,Y,b,m,e): x,y=G_[p](X,Y); O.append((p,x,y,m,e+"L.y",.50)); O.append((p,x,G_[p](X,b)[1],m,e+"L.y",.0))
def joint(p,n,a,b): [O.append((p,*G_[p](*q),n,1,None)) for q in (a,b)]
def edge(p,z,*Q): [O.append((p,*G_[p](*q),None,1,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(p,k,X,Y): O.append((p,*G_[p](X,Y),k+".m",0,k+".z"))
def spot(p,k,X,Y): O.append((p,*G_[p](X,Y),k+".m",1,k+".z"))
wheel(1,1137,1050,1215,2.535,"wF"); wheel(1,1638,925,1042,9.50,"wB"); edge(1,1.80,(1085,636),(1400,640),(1775,645)); edge(1,"gt",(890,215),(1180,292),(1500,366),(1765,428)); edge(1,"mo",(900,850),(1085,828),(1425,800),(1610,783)); edge(1,"sk",(893,1170),(1065,1120),(1215,1082),(1590,972)); edge(1,"rf",(880,118),(1400,262),(1765,378))
for k,X,Y in (("s1",897,770),("s2",1000,690),("s3",1085,636)): spot(1,k,X,Y)
mid(1,"v0",415,828); mid(1,"v1",415,975); mid(1,"v2",412,1033); mid(1,"v3",428,1165)
wheel(2,1215,955,1110,"a1","uF"); wheel(2,1675,890,990,"a2","uB"); edge(2,"cz",(1315,545),(1550,582),(1797,615)); edge(2,"ct",(965,125),(1440,312),(1780,425)); edge(2,"cm",(990,712),(1400,722),(1797,733)); edge(2,"ck",(985,1053),(1160,1025),(1280,1005),(1650,940))
for k,X,Y in (("c1",985,712),("c2",1060,640),("c3",1165,573),("c4",1315,545)): spot(2,k,X,Y)
mid(2,"u0",528,838); mid(2,"u1",528,897); mid(2,"u2",528,1042)
for p,Q in {1:dict(l1=((57,915),(827,933)),l2=((78,966),(802,985)),l3=((98,1030),(768,1050)),l4=((88,1120),(797,1147)),sc=((50,755),(897,760)),cr=((180,962),(685,965)),pt=((325,1103),(498,1103)),pb=((325,1145),(498,1153)),bo=((75,1140),(885,1172)),tb=((150,165),(850,145))),
 2:dict(e1=((182,855),(895,850)),e2=((183,890),(912,890)),e3=((268,945),(795,950)),e4=((203,1005),(885,1010)),ch=((265,840),(795,838)),cs=((175,770),(985,715)),qt=((440,987),(605,993)),qb=((440,1020),(605,1030)),bu=((190,1035),(985,1055)),tt=((235,100),(905,60)),gr=((275,990),(800,990)))}.items():
    for k,(R,L) in Q.items(): pair(p,k,R,L)
GUESS={"wFL.y":1.2,"wBL.y":1.2,"uFL.y":1.2,"uBL.y":1.2,"a1":2.6,"a2":8.8,**dict(gt=2.95,mo=1.2,sk=.36,rf=3.2,cz=1.80,ct=3.0,cm=1.2,ck=.36)}
for k,(m,z) in dict(s1=(.35,1.35),s2=(1.3,1.6),s3=(2.0,1.8),c1=(.35,1.2),c2=(1.3,1.5),c3=(2.2,1.75),c4=(3.2,1.8),v0=(.05,1.2),v1=(.02,.85),v2=(.0,.72),v3=(.05,.35),u0=(.05,1.1),u1=(.02,.95),u2=(.05,.45)).items(): GUESS.update({k+".m":m,k+".z":z})
for k,(m,y,z) in dict(l1=(.3,1.1,.98),l2=(.2,1.05,.85),l3=(.15,.95,.68),l4=(.2,1.05,.45),sc=(.35,1.25,1.3),cr=(.08,.7,.85),pt=(.01,.26,.55),pb=(.01,.26,.44),bo=(.35,1.2,.36),tb=(.4,1.1,2.95),e1=(.3,1.1,1.05),e2=(.25,1.1,.92),e3=(.15,.85,.78),e4=(.2,1.05,.6),ch=(.1,.8,1.1),cs=(.35,1.25,1.3),qt=(.01,.26,.65),qb=(.01,.26,.54),bu=(.35,1.2,.45),tt=(.4,1.0,3.1),gr=(.05,.8,.65)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1280,(-7.5,-6.,1.6,.9,0.,1.5),2200),2:(1920,1280,(-5.5,-5.,1.6,.85,0.,1.5),1900)}
PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"Irisbus_Evadys_H_12*")[0],2:glob.glob(PIC+"Charvonnex*")[0]}; CUTS,SHIFT=[float(v) for v in os.environ.get("CUT","12.793").split(",")],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.01),("qt.m",.01),("boL.y",1.20),("buL.y",1.20),("wFL.y",1.2),("wBL.y",1.2),("uFL.y",1.2),("uBL.y",1.2),("a1",float(os.environ.get("FA","2.606")))]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k: [onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("louvre H",S(1,((1730,755),(1770,905)),side=1)); print("rear end 2016",S(2,((1797,620),(1800,900)),side=1)); print("AC H",S(1,((215,105),(420,38),(820,45),(1330,240)),side=.3)); print("mirror",S(1,((890,290),(978,440)),side=1.4))

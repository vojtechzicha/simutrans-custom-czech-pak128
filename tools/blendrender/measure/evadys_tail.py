"""Iveco Evadys of 2016 on the Crossway 13M's chassis (2.605 / 9.67, 12.962 m): tail and off side "Maubeuge … Iveco Evadys n°39 (vue arrière gauche)" (1920 px)."""
import glob
from solve import solve,report,onplane
O=[]; HW=1.275; A1,A2,LN=2.605,9.67,12.962; G=lambda X,Y:(180+X/1.15,180+Y/1.15)
def wheel(X,Y,b,m,e): x,y=G(X,Y); O.append((1,x,y,m,e+"L.y",.50)); O.append((1,x,G(X,b)[1],m,e+"L.y",.0))
def joint(n,a,b): [O.append((1,*G(*q),n,1,None)) for q in (a,b)]
def edge(z,*Q): [O.append((1,*G(*q),None,1,z)) for q in Q]
def pair(k,R=None,L=None): [v and O.append((1,*G(*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
def mid(k,X,Y): O.append((1,*G(X,Y),k+".m",0,k+".z"))
wheel(648,843,980,A2,"wB"); wheel(148,755,845,A1,"wF"); edge("bz",(1050,446),(600,478),(190,505)); edge("mo",(50,610),(560,637),(1045,658)); edge("gt",(70,330),(590,212),(1075,98)); edge("sk",(45,767),(330,828),(580,885),(790,930)); joint("tE",(1075,45),(1045,950)); joint("p1",(965,125),(945,450))
for k,(R,L) in dict(w1=((1695,105),(1155,55)),w2=((1675,345),(1210,308)),w3=((1705,240),(1165,190)),l1=((1738,615),(1120,605)),l2=((1660,830),(1205,842)),pt=((1503,795),(1362,795)),pb=((1503,830),(1362,832)),bt=((1640,838),(1232,842)),bb=((1665,930),(1205,945)),bo=((1740,925),(1185,945)),pn=((1725,430),(1142,412)),tl=((1695,90),(1150,40)),gp=((1620,788),(1268,790))).items(): pair(k,R,L)
mid("v0",1452,350); mid("v1",1440,20)
GUESS={"wFL.y":1.2,"wBL.y":1.2,"bz":1.80,"mo":1.2,"gt":3.0,"sk":.36,"tE":LN-.35,"p1":LN-1.3,"v0.m":LN-.05,"v0.z":2.1,"v1.m":LN-.3,"v1.z":3.25}
for k,(m,y,z) in dict(w1=(.25,1.,3.1),w2=(.08,.9,2.15),w3=(.15,1.,2.6),l1=(.12,1.18,1.35),l2=(.05,.9,.75),pt=(.01,.26,.9),pb=(.01,.26,.78),bt=(.02,.8,.74),bb=(.02,.85,.42),bo=(.12,1.15,.40),pn=(.08,1.15,1.85),tl=(.25,1.05,3.1),gp=(.02,.7,.9)).items(): GUESS.update({k+".m":LN-m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1280,(18.5,-5.5,1.6,.95,0.,1.5),1900)}; FILES={1:[f for f in glob.glob("/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/Maubeuge*") if "arri" in f][0]}; CUTS,SHIFT=[LN],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",LN-.01),("bz",1.80),("wFL.y",1.2),("wBL.y",1.2),("boL.y",1.16)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[:-3]+"R.y" in NM]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda Q,**k: [onplane(c[1],F[1],(960,640),*G(*q),HW=HW,**k) for q in Q]
    print("louvre",S(((968,575),(1035,650)),side=1)); print("panes",S(((945,450),(965,125),(740,440),(755,175),(590,212)),side=1)); print("AC",S(((300,220),(470,150),(590,152)),side=.4))

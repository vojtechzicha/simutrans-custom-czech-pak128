"""Iveco E-Way 12m: Iveco's sheet DTHQEWAY12102019 (12.060 m, 2.715 / 6.120 / 3.225, width 2.550; doors, panes, face and tail off its drawings). Checked on the face and off side of "Steiermarkbahn Iveco E-Way beim Bahnhof Gleisdorf" and the tail and door side of "DSZO E-Way" (912 of Zlín) (1920 px)."""
from solve import solve,report,onplane
O=[]; HW=1.275
G_={1:lambda X,Y:(480+X/1.7,560+Y/1.7),4:lambda X,Y:(360+X/1.25,60+Y/1.25)}
def wheel(p,X,Y,b,m,s): x,y=G_[p](X,Y); k=("wF" if m<5 else "wB")+"LR"[s<0]+".y"; O.append((p,x,y,m,k,.47)); b and O.append((p,x,G_[p](X,b)[1],m,k,.0))
def joint(p,n,a,b,s): [O.append((p,*G_[p](*q),n,s,None)) for q in (a,b)]
def edge(p,z,s,*Q): [O.append((p,*G_[p](*q),None,s,z)) for q in Q]
def pair(p,k,R=None,L=None): [v and O.append((p,*G_[p](*v),k+".m",k+w+".y",k+".z")) for v,w in ((L,"L"),(R,"R"))]
wheel(1,1032,633,748,2.715,1); wheel(1,1572,580,672,8.835,1)
edge(1,"bz",1,(800,430),(1200,422),(1720,412)); edge(1,"gt",1,(800,125),(1730,207)); edge(1,"cr",1,(780,572),(980,557),(1200,540),(1530,517),(1730,502)); edge(1,"sk",1,(780,710),(990,690),(1110,672),(1530,625))
for n,a,b in ((11.09,(1150,440),(1130,1395)),(9.69,(1355,525),(1337,1285)),(7.27,(1537,618),(1531,1170)),(5.83,(1612,652),(1606,1125))): joint(4,n,a,b,-1)
wheel(4,1402,1178,1300,8.835,-1); edge(4,"bz",-1,(1345,915),(1535,900),(1720,888)); edge(4,"gt",-1,(1140,325),(1745,670))
for p,Q in {1:dict(l1=((168,532),(695,560)),l2=((173,565),(683,595)),fg=((163,630),(683,663)),pt=((335,655),(460,662)),pb=((335,685),(460,692)),bo=((142,660),(770,712))),
 4:dict(r1=((788,1030),(58,945)),r2=((783,1145),(50,1035)),rt=((825,265),(92,360)),wb=((655,515),(190,540)),rr=((712,1368),(75,1222)))}.items():
    for k,(R,L) in Q.items(): pair(p,k,R,L)
GUESS={"wFL.y":1.2,"wBL.y":1.2,"wBR.y":-1.2,**dict(bz=1.2,gt=2.24,cr=.76,sk=.30)}
for k,(m,y,z) in dict(l1=(.25,.97,.95),l2=(.22,.95,.8),fg=(.25,1.,.5),pt=(.02,.26,.5),pb=(.02,.26,.38),bo=(.35,1.2,.33),r1=(12.,.98,1.13),r2=(12.,.98,.93),rt=(11.95,.97,2.40),wb=(11.95,.68,2.02),rr=(12.05,1.05,.45)).items(): GUESS.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z})
PH={1:(1920,1440,(-17.,-9.,1.6,2.5,0.,1.5),3000),4:(1920,1440,(15.5,2.5,1.6,11.5,0.,1.5),1553)}
import glob; PIC="/private/tmp/claude-501/s/041360261984/scratchpad/ph/big/"; FILES={1:glob.glob(PIC+"*beim_Bahnhof_Gleisdorf*")[0],4:glob.glob(PIC+"DSZO_E_Way*")[0]}; CUTS,SHIFT=[12.06],0.
NM={n for o in O for n in o if isinstance(n,str)}; TIE=[("pt.m",.03),("boL.y",1.20),("l1L.y",.98),("r1L.y",.98),("wbL.y",.68),("r1.m",12.02)]+[(n,n[:-3]+"R.y",1) for n in sorted(NM) if n.endswith("L.y") and n[0]!="w" and n[:-3]+"R.y" in NM ]
if __name__=="__main__":
    R=solve(O,GUESS,PH,HW=HW,tie=TIE,verbose=1,fdev=.3); report(O,R[0],R[2],R[3],R[4]); F,c,d=R[:3]; print({k:v.round(2).tolist() for k,v in c.items()})
    S=lambda p,Q,**k:[onplane(c[p],F[p],(PH[p][0]/2,PH[p][1]/2),*G_[p](*q),HW=HW,**k) for q in Q]
    print("honeycomb",S(4,((1030,290),(945,400),(945,540),(1080,930),(1140,940)),side=-1)); print("blue",S(4,((1130,1180),(1340,1100),(1450,1060),(1530,1045)),side=-1))

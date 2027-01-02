"""Tatra K3R-N of Brno: "Tatra K3R-N 1753, Brno, Komenského náměstí" (left side and face): two halves of a T3 (bogies 6.4 m apart, the second one under the joint, 10.2 m from the nose) and a low section between them; 2.50 m wide.
Read with two rulers: lengths with the joint at 10.2 m (this solution), heights with the windows of the T3 (sill 1.73, top 2.54), which puts the belt at 1.66/1.50, the red skirt line at .72, the bumper between .77 and 1.09 and the windscreen between 1.49 and 2.98 m; the 20 mm lens does not let both agree closer than 10 %."""
from cam import *
C=Cam(28.65,1.25,.03); C.pic(1,"bk3b.jpg",(1920,1277),(249,421,1.8466),(-5.,-5.,1.7,2.,0.,1.6),focal(20,23.7,3008,2982,1920))
for k,Q,g in (("bl",[(960,591),(1250,564),(1545,534)],1.62),("rl",[(960,637),(1250,604),(1545,571)],1.45),("sl",[(1000,868),(1250,798),(1545,703)],.75),("sk",[(820,1033),(1245,900),(1545,790)],.33),("re",[(800,277),(1100,308),(1545,357)],2.6),("ws",[(1100,559),(1240,547),(1430,533)],1.72),("wt",[(1120,325),(1250,345),(1430,368)],2.52)): C.edge(1,k,1,*Q,guess=g)
for k,x,y,g in (("w1a",834,836,1.9),("w1b",1030,1034,3.3),("w2a",1060,1062,3.5),("w2b",1178,1182,4.9),("w3a",1195,1197,5.),("w3b",1290,1291,6.3),("w4a",1302,1303,6.5),("w4b",1382,1383,7.6),("w5a",1391,1392,7.8),("w5b",1472,1472,8.9),("w6a",1481,1481,9.),("w6b",1540,1540,9.7),("kn",940,940,2.6)): C.joint(1,k,1,(x,360),(y,530),guess=g)
C.joint(1,9.85,1,(1561,380),(1559,750))
C.pair(1,sb=((108,663),(612,667),(.1,.9,1.35)),st=((200,172),(612,160),(.4,.9,2.75)),bt=((90,797),(560,812),(.0,.95,1.02)),bb=((95,905),(520,930),(.0,.95,.68))); C.mid(1,nu=((283,780),(0.,1.12)))
# no rail of its own shows; the foot of the skirt lies at .33 m
globals().update(C.out([("nu.m",.0),("sk",.33)])); SHIFT=.35
if __name__=="__main__": C.run(cab=(1,1,(630,745),(630,800),(760,300),(755,640)),line=(1,1,(625,750),(780,668),(890,620),(940,593),(625,803),(780,725),(945,640)),low=(1,1,(1590,540),(1615,535),(1645,595),(1735,590),(1755,525)),skirt0=(1,1,(560,1070),(700,1055)),pan=(1,0,(700,130),(1025,150)),ac=(1,0,(285,85),(660,100)))

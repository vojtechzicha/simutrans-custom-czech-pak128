"""ČKD Tatra KT8D5R.N1: "Ostrava, Tatra KT8D5R.N1 č. 1504" (left side) and "… č. 1500" (door side and face). The joints stand 7.5 m apart over the two middle bogies, in the middle of 30.3 m. On both pictures the rear section stands a little askew (a curve), so only the first two sections count."""
from cam import *
C=Cam(30.3,1.24,.03); C.pic(1,"kt1504.jpg",(1280,650),(166,247,1.846),(-4.,-14.,1.7,9.,-1.,1.5),focal(23,23.5,5568,5058,1280)); C.pic(2,"kt1500.jpg",(1280,800),(281,368,2.315),(-30.,10.,1.7,3.,0.,1.5),focal(85,23.5,5568,5059,1280))
for k,Q in {"ws":[(545,334),(690,334),(1100,335)],"wt":[(545,194),(690,199),(850,206),(1108,221)],"sl":[(440,458),(640,451),(860,443),(1135,432)],"re":[(700,175),(1100,198)]}.items(): C.edge(1,k,1,*Q,guess=dict(ws=1.66,wt=2.7,sl=.76,re=3.)[k])
for k,Q in {"ws":[(885,459),(805,460),(735,460),(645,461)],"wt":[(885,210),(805,219),(733,227),(645,240),(585,246)],"bl":[(880,479),(725,480),(580,480)],"dh":[(713,212),(443,243)],"df":[(713,727),(443,702)]}.items(): C.edge(2,k,-1,*Q,**({} if k in("ws","wt") else {"guess":dict(bl=1.56,dh=2.92,df=.33)[k]}))
W=[(1.98,3.12),(3.60,5.20),(5.36,6.98),(7.14,8.64),(8.82,10.45)]
for i,((a,b),(x,y)) in enumerate(zip(W,((350,475),(540,697),(710,850),(869,980),(996,1108)))): C.joint(1,f"l{i}a",1,(x,200),(x,320),guess=a); C.joint(1,f"l{i}b",1,(y,215),(y,320),guess=b)
for a,x in ((12.52,1229),(14.10,1318),(14.28,1330),(15.97,1405),(16.20,1418),(17.78,1490)): C.joint(1,f"m{a}",1,(x,255),(x,320),guess=a)
C.joint(1,11.4,1,(1166,210),(1166,455)); C.joint(1,18.9,1,(1534,232),(1534,425)); C.joint(2,11.4,-1,(552,225),(549,640)); C.joint(2,18.9,-1,(322,258),(322,628))
for (a,b),(x,y) in zip([(1.95,3.15),(7.20,8.60),(14.42,15.88)],((985,922),(715,660),(445,404))): C.joint(2,f"d{a}",-1,(x,360),(x,600),guess=a); C.joint(2,f"d{a}b",-1,(y,360),(y,600),guess=b)
for a,x in ((3.60,888),(5.20,810),(5.36,800),(6.98,733),(8.82,648),(10.45,585)): C.joint(2,f"w{a}",-1,(x,270),(x,440),guess=a)
C.pair(2,la=((1190,605),(1460,605),(.1,.68,1.08)),sb=((1157,458),(1498,461),(.14,.97,1.66)),st=((1127,180),(1486,187),(.33,.97,2.84))); C.mid(2,lo=((1325,560),(0.,1.25)))
C.cut[3]=(178.7,311.3,4.948); K=lambda q: C.xy(3,q)                                 # the nose of 1504 on a cut of its own
for k,l,r in (("la",(372,800),(135,785)),("sb",(443,572),(160,563)),("st",(513,133),(190,136))): C.O+=[(1,*K(l),k+".m",k+"L.y",k+".z"),(1,*K(r),k+".m",k+"R.y",k+".z")]
C.O+=[(1,*K((254,735)),"lo.m",0,"lo.z"),(1,*K((848,600)),"d1.95",1,None),(1,*K((848,1040)),"d1.95",1,None)]                                   # the side bends where the first door begins
# the track ahead of 1500 is a curve: no rails from that picture
C.rail(1,1,(0,519.3,2.9688),(0,220),(300,198),(700,165),(1300,120),(1800,75))
globals().update(C.out([("lo.m",.0)])); SHIFT=.47; ZS=.29                  # the feet of the wheels stand at z = .29: that is the ground
if __name__=="__main__":
    C.run()
    from solve import solve,onplane
    R=solve(C.O,C.G,C.PH,HW=C.HW,tie=C.tie,fdev=C.fdev)
    for n,side,Q in (("wheel hubs",.78,((1240,1055),(1722,1035))),("gap in the skirt",1,((1283,1018),(1310,940),(1840,918),(1862,988))),("kink, skirt front",1,((848,1040),(470,930),(512,1050))),("feet of the wheels",.76,((1240,1127),(1722,1100))),("louvre",1,((1637,743),(1723,803),(583,735),(627,820))),("plate",1,((977,635),(1108,737)))): print(n,[onplane(R[1][1],R[0][1],(640,325),*K(q),HW=1.24,side=side) for q in Q])
    k1=lambda q:(q[0]/1.0156/1.5,q[1]/1.0156/1.5); print("joint bogies, wheels",[onplane(R[1][1],R[0][1],(640,325),*k1(q),HW=1.24,side=.78) for q in ((1143,770),(1235,762),(1467,748),(1525,745))]); print("joint edges",[onplane(R[1][1],R[0][1],(640,325),*k1(q),HW=1.24,side=1) for q in ((1194,650),(1237,650),(1503,640),(1532,640),(1800,640))])

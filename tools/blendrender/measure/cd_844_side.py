"""How the 844 was measured without a scale drawing, step 1: where windows, doors and seams are along the side.

Pixel positions read off five photographs (k = how much the picture was enlarged), solved together. Needs numpy, scipy.
For another train: put in its own features and pictures; a length written on the side gives the scale."""
# d (m from the joint) of the features on the side, from several photographs: each maps the side line by x=(a d+b)/(c d+1);
# the rear section is the front one turned round, so its features sit at -d. Scale: pivots 17.04 m apart (written on the side).
import numpy as np; from scipy.optimize import least_squares
N=["Jn0","Jn1","Jw0","Jw1","L1a","L1b","L2a","L2b","L3a","L3b","Da","Db","W1a","W1b","W2a","W2b","W3a","W3b","Wna","Wnb","seam","w1","w2","j"]
ix={n:i for i,n in enumerate(N)}
P={
"s2":dict(k=1.8447,pts={"Jn0":435,"Jn1":455,"Jw0":467,"Jw1":511,"L1a":530,"L1b":578,"L2a":598,"L2b":651,"L3a":673,"L3b":731,"Da":748,"Db":822,"W1a":863,"W1b":935,"W2a":967,"W2b":1047,"W3a":1081,"W3b":1171,"Wna":1197,"Wnb":1247,"seam":1285,"w1":1222,"w2":1390,"j":424,"-j":411,"-Jn0":400,"-Jn1":382,"-Jw0":371,"-Jw1":337,"-L1a":323,"-L1b":290,"-L2a":276,"-L2b":246,"-L3a":234,"-L3b":206,"-Da":197,"-Db":165}),
"s10":dict(k=1.7117,pts={"Jn0":490,"Jn1":510,"Jw0":522,"Jw1":565,"L1a":585,"L1b":632,"L2a":651,"L2b":702,"L3a":724,"L3b":779,"Da":793,"Db":866,"W1a":903,"W1b":970,"W2a":998,"W2b":1071,"W3a":1103,"W3b":1183,"Wna":1207,"Wnb":1251,"seam":1284,"w1":1243,"w2":1390,"j":482,"-j":467,"-Jn0":456,"-Jn1":437,"-Jw0":426,"-Jw1":390,"-L1a":375,"-L1b":341,"-L2a":328,"-L2b":295,"-L3a":281,"-L3b":252,"-Da":243,"-Db":209,"-W1a":192,"-W1b":165,"-W2a":155,"-W2b":129,"-W3a":118,"-W3b":94}),
"s14":dict(k=1.484,pts={"W2a":14,"W2b":242,"W3a":332,"W3b":572,"Wna":637,"Wnb":768,"seam":858,"w1":603,"w2":967}),
"s15":dict(k=1.445,pts={"-Jw1":295,"-Jw0":583,"-Jn1":657,"-Jn0":808,"-j":873,"j":986,"Jn0":1055,"Jn1":1212,"Jw0":1284,"Jw1":1586}),
"s18":dict(k=.9516,pts={"seam":-549,"Wnb":-592,"Wna":-648,"W3b":-674,"W3a":-770,"W2b":-804,"W2a":-885,"W1b":-914,"W1a":-984,"Db":-1022,"Da":-1091,"L3b":-1104,"L3a":-1155,"w2":-430,"w1":-680}),
}
d0=dict(Jn0=.6,Jn1=1.4,Jw0=1.8,Jw1=3.3,L1a=3.9,L1b=5.4,L2a=5.9,L2b=7.4,L3a=7.9,L3b=9.3,Da=9.6,Db=11.2,W1a=12,W1b=13.3,W2a=13.9,W2b=15.3,W3a=15.8,W3b=17.1,Wna=17.4,Wnb=18.1,seam=18.6,w1=15.8,w2=18.2,j=.3)
S14=P.pop('s14'); names=list(P); nd=len(N)
def unpack(v): return v[:nd],{p:v[nd+3*i:nd+3*i+3] for i,p in enumerate(names)}
def res(v):
    d,c=unpack(v); r=[]
    for p in names:
        a,b,e=c[p]
        for n,x in P[p]["pts"].items():
            s=-1 if n[0]=="-" else 1; D=s*d[ix[n.lstrip("-")]]; w=.35 if n in("w1","w2") else 1
            r.append(w*((a*D+b)/(e*D+1)-x)/P[p]["k"]/ (1 if p in("s2","s10","s18") else 3))
    r.append(60*((d[ix["w1"]]+d[ix["w2"]])/2-17.04)); return np.array(r)
v0=[d0[n] for n in N]
for p in names:
    X=np.array([(-1 if n[0]=="-" else 1)*d0[n.lstrip("-")] for n in P[p]["pts"]]); y=np.array(list(P[p]["pts"].values()),float)
    A=np.c_[X,np.ones(len(X)),-X*y]; v0+=list(np.linalg.lstsq(A,y,rcond=None)[0])
s=least_squares(res,v0,loss="soft_l1",x_scale="jac",max_nfev=4000); d,c=unpack(s.x)
print("rms photo px",np.sqrt(np.mean(res(s.x)[:-1]**2)).round(2))
for a,b in (("Jn0","Jn1"),("Jw0","Jw1"),("L1a","L1b"),("L2a","L2b"),("L3a","L3b"),("Da","Db"),("W1a","W1b"),("W2a","W2b"),("W3a","W3b"),("Wna","Wnb"),("w1","w2")): print(a[:-1],"%.2f - %.2f  width %.2f"%(d[ix[a]],d[ix[b]],d[ix[b]]-d[ix[a]]))
print("seam %.2f  half joint %.2f"%(d[ix["seam"]],d[ix["j"]]))
for p in names:
    a,b,e=c[p]; w=[]
    for n,x in P[p]["pts"].items():
        D=(-1 if n[0]=="-" else 1)*d[ix[n.lstrip("-")]]; w.append((round(abs((a*D+b)/(e*D+1)-x)/P[p]["k"],1),n))
    print(p,"worst",sorted(w,reverse=True)[:3])
pts=[(n,x) for n,x in S14["pts"].items() if n[0]!="w"]
f=lambda v:[(v[0]*(d[ix[n]]-15)+v[1])/(v[2]*(d[ix[n]]-15)+1)-x for n,x in pts]
r=least_squares(f,[165,330,0.],x_scale=[100,100,.01]); a,b,e=r.x; print("s14 residuals px",np.round(f(r.x),1))
inv=lambda x:15+(b-x)/(e*x-a); loc=lambda D:(a-b*e)/(e*(D-15)+1)**2
print("s14 px per m on the side: seam %.0f, pivot %.0f, W2 %.0f"%(loc(d[ix["seam"]]),loc(17.04),loc(d[ix["W2a"]])),"wheels at",[round(float(inv(x)),2) for x in (603,967)])
for x,n in ((1160,"cab glass rear top"),(1140,"cab glass rear bottom"),(1390,"glass front / white wedge top"),(1335,"glass front bottom"),(1480,"cheek rear top"),(1445,"cheek rear bottom"),(1530,"lamp rear"),(1510,"skirt front"),(1605,"nose tip"),(1598,"cheek front"),(1690,"cover")): print("  side-plane d of",n,"%.2f"%inv(x))

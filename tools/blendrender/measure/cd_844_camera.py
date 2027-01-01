"""How the 844 was measured, step 2: camera, heights and nose outline from two side-on photographs with a known lens
(EXIF on Wikimedia Commons). Prints the outline points used in cd_844.py."""
import numpy as np; from scipy.optimize import least_squares
D0=dict(Jn0=.53,Jn1=1.19,Jw0=1.51,Jw1=2.78,L1a=3.32,W2a=12.60,W2b=13.89,W3a=14.40,W3b=15.68,Wna=16.02,Wnb=16.68,seam=17.15)
Z=["wt","wb","jt","jb","lt","lb","ct","cb","st","sb","wl","sk"]; z0=[2.85,1.85,2.55,1.65,2.1,1.15,3.1,2.95,1.73,1.59,.9,.33]
HW=1.41; WY=.83
A=[]  # photo, x, y, kind, d-name or value, z-name or value, plane
def a(p,x,y,d,z,pl=HW): A.append((p,x,y,d,z,pl))
for n,x0,x1,t0,t1,b0,b1 in (("W3",332,572,248,243,421,424),("Wn",637,768,239,237,415,416),("W2",14,242,262,258,428,430)):
    a(0,x0,t0,n+"a","wt"); a(0,x1,t1,n+"b","wt"); a(0,x0,b0,n+"a","wb"); a(0,x1,b1,n+"b","wb")
for y,z in ((172,"ct"),(205,"cb"),(436,"st"),(465,"sb"),(597,"wl")): a(0,858,y,"seam",z)
a(0,603,760,"w1",0.,WY); a(0,967,763,"w2",0.,WY)
for s,n,x0,x1,t,b in ((-1,"Jw",583,295,1161,1361),(-1,"Jn",808,657,1152,1357),(1,"Jn",1055,1212,1148,1354),(1,"Jw",1284,1586,1144,1349)):
    for m,x in (("0",x0),("1",x1)): a(1,x,t,(s,n+m),"jt"); a(1,x,b,(s,n+m),"jb")
for x,y,z in ((870,1053,"ct"),(870,1085,"cb"),(870,1343,"st"),(870,1378,"sb"),(870,1526,"wl"),(1000,1046,"ct"),(1000,1079,"cb"),(1000,1340,"st"),(1000,1373,"sb"),(1000,1521,"wl")): a(1,None,y,(x,),z)
a(1,672,1703,"-j",0.,WY); a(1,1213,1700,"+j",0.,WY); a(1,1700,1258,"L1a","lt"); a(1,1700,1468,"L1a","lb"); a(1,None,1645,(560,),"sk"); a(1,None,1638,(1340,),"sk")
F=[.729*1280*1.484,.729*1280*1.445]; C=[(950,371),(925,1298)]
def rot(y,p,r):
    cy,sy,cp,sp,cr,sr=np.cos(y),np.sin(y),np.cos(p),np.sin(p),np.cos(r),np.sin(r)
    Ry=np.array([[cy,sy,0],[-sy,cy,0],[0,0,1]]); Rp=np.array([[1,0,0],[0,cp,sp],[0,-sp,cp]]); Rr=np.array([[cr,0,sr],[0,1,0],[-sr,0,cr]]); return Rr@Rp@Ry
def proj(cam,i,P):
    q=rot(*cam[3:])@(np.asarray(P,float)-cam[:3]); return C[i][0]+F[i]*q[0]/q[1],C[i][1]-F[i]*q[2]/q[1]      # x right = +d, y away, z up
def full(v): return v[0],dict(zip(Z,v[1:13])),v[13],v[14],[v[15:21],v[21:27]],v[27:]
free=[k for k,o in enumerate(A) if o[1] is None]
def res(v):
    S,z,wb,jb,cam,ds=full(v); r=[]
    for k,(p,x,y,d,zz,pl) in enumerate(A):
        if isinstance(d,str) and d in D0: X=D0[d]*S
        elif d=="w1": X=17.04-wb/2
        elif d=="w2": X=17.04+wb/2
        elif d=="-j": X=-jb/2
        elif d=="+j": X=jb/2
        elif len(d)==2: X=d[0]*D0[d[1]]*S
        else: X=ds[free.index(k)]; x=d[0]
        u,w=proj(cam[p],p,(X,-pl,z[zz] if isinstance(zz,str) else zz)); r+=[(u-x)/2,(w-y)/2]
    return np.array(r)
v0=[1.03]+z0+[2.1,2.6]+[17.5,-10.5,1.6,-.15,0,0]+[0,-9,1.6,0,0,0]+[0. for _ in free]
s=least_squares(res,v0,loss="soft_l1",x_scale="jac",max_nfev=5000); S,z,wb,jb,cam,_=full(s.x)
if __name__=="__main__":
    print("rms px %.2f"%(2*np.sqrt(np.mean(res(s.x)**2))),"scale of d %.3f"%S); print({k:round(float(v),2) for k,v in z.items()}); print("wheelbase end %.2f middle %.2f"%(wb,jb)); print("cameras",[np.round(c,2).tolist() for c in cam])
    def centre(x,y):   # where the ray through x,y meets the middle plane of the train
        R=rot(*cam[0][3:]); q=R.T@np.array([(x-C[0][0])/F[0],1,-(y-C[0][1])/F[0]]); t=(0-cam[0][1])/q[1]; P=cam[0][:3]+t*q; return P[0],P[2]
    def side(x,y,pl=HW):
        R=rot(*cam[0][3:]); q=R.T@np.array([(x-C[0][0])/F[0],1,-(y-C[0][1])/F[0]]); t=(-pl-cam[0][1])/q[1]; P=cam[0][:3]+t*q; return round(float(P[0]),2),round(float(P[2]),2)
    out=[(260,98),(420,86),(580,77),(700,68),(820,61),(860,57),(900,50),(940,45),(980,41),(1020,40),(1060,43),(1100,55),(1140,71),(1180,86),(1220,104),(1260,121),(1300,142),(1340,166),(1380,192),(1420,222),(1460,256),(1500,293),(1540,333),(1575,370),(1597,400),(1604,425),(1600,455),(1575,490)]
    print("outline (middle plane):",[tuple(round(float(q),2) for q in centre(*p)) for p in out]); print("coupler cover end",np.round(centre(1690,575),2),"cheek front",np.round(centre(1598,600),2))
    for n,p in dict(glass_rear_top=(1160,200),glass_rear_bot=(1140,340),glass_front_top=(1392,283),glass_front_bot=(1318,378),wedge_low=(1230,482),stripe_end=(1100,470),blue_round=(1120,370),blue_end=(1147,225),lamp_rear=(1530,440),lamp_top=(1555,402),lamp_bot=(1560,492),cheek_rear=(1447,640),cheek_top=(1500,493),cheek_front_bot=(1595,655),skirt_top_rear=(1170,605),skirt_front=(1515,715),skirt_bot=(1400,728),seam=(858,300)).items(): print("  ",n,side(*p))

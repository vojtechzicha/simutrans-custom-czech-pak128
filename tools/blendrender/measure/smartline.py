"""The places along the ForCity Smart trams and the Tango.
39T: read straight off "20230422 Skoda 39T DPO Vystaviste - U hradu 01" (4409 px), a view square to the door side: its doors are equally wide (107 px) at both ends of the tram, 1 m = 69.9 px of the cut, nose at 1898, tail at 45.
40T ("40T 385 Plzeň", "40T 398 Plzeň") and 45T ("Škoda 45T v Brně na zastávce Osová"): the same from either end and with the doors of the 39T; the line m = (p u + q)/(r u + 1) is solved with that.
Tango ("Ostrava, Stadler Tango NF2 č. 1724"): against the places of the type sketch."""
import numpy as np
from scipy.optimize import least_squares
from line import fit
px=lambda x:(1898-x)/69.92
for n,(a,b) in dict(d1=(1793,1692),d2=(1427,1320),d3=(1222,1115),bellows=(1087,1026),d4=(760,654),d5=(290,181),cover1=(1640,1475),cover2=(970,805),cover3=(500,338)).items(): print("39T",n,round(px(a),2),round(px(b),2),"middle",round(px((a+b)/2),2))
H=lambda y:.26+(247-y)/69.92; print("39T heights: belt %.2f door head %.2f groove %.2f roof %.2f"%(H(185),H(82),H(50),H(15)))
def sym(name,B,U,W=1.53):
    """U = {d2: (front, rear), ja, jb: the bellows before and behind the first joint, d3, j2a, j2b, d4}; unknown p, q, r"""
    x0=U["d3"][0]; k=300.; f=lambda t,u:(t[0]*(u-x0)/k+t[1])/(t[2]*(u-x0)/k+1)
    def res(t):
        m=lambda u:f(t,np.array(u,float)); d2,d3,d4=m(U["d2"]),m(U["d3"]),m(U["d4"]) if "d4" in U else None; r=[(d2[1]-d2[0]-W)*3,(d3[1]-d3[0]-W)*3,d3.mean()-B/2]
        if d4 is not None: r+=[(d4[1]-d4[0]-W)*3,d4.mean()+d2.mean()-B]
        if "j2" in U: r.append(m(U["j1"]).mean()+m(U["j2"]).mean()-B)
        return r
    best=min((least_squares(res,t) for t in ([-8,B/2,.3],[8,B/2,-.3],[8,B/2,.3],[-8,B/2,-.3])),key=lambda s:s.cost); print(name,"residuals",np.round(res(best.x),2)); [print("  ",k_,np.round(f(best.x,np.array(v,float)),2),"middle",round(float(f(best.x,np.array(v,float)).mean()),2)) for k_,v in U.items()]; return lambda u:f(best.x,u)
def at(y0,*E):
    """x of steep edges where they cross the belt line"""
    return [a[0]+(b[0]-a[0])*(y0(a[0])-a[1])/(b[1]-a[1]) for a,b in E]
b1=lambda x:np.interp(x,[1010,1255,1400,1510,1665,1720],[852,805,780,762,737,727]); b2=lambda x:np.interp(x,[893,1018,1115,1200,1320,1410],[797,775,760,750,737,727])
sym("40T 385",29.,dict(d2=at(b1,((1246,455),(1270,990)),((1325,465),(1363,970))),j1=at(b1,((1336,365),(1373,970)),((1371,385),(1402,965))),d3=at(b1,((1519,500),(1540,890)),((1559,505),(1579,880))),j2=at(b1,((1653,465),(1670,875)),((1668,465),(1687,868))),d4=at(b1,((1679,525),(1690,858)),((1706,528),(1719,852))),cover1=(1070,1224),cover2=(1434,1508),cover3=(1605,1652),d1=(828,1008),cover4=(1738,1768)))
sym("40T 398",29.,dict(d2=at(b2,((1022,400),(1040,960)),((1073,405),(1091,950))),j1=at(b2,((1081,315),(1100,960)),((1101,315),(1118,955))),d3=at(b2,((1204,440),(1218,898)),((1238,445),(1248,892))),j2=at(b2,((1309,390),(1325,878)),((1326,392),(1338,876))),d4=at(b2,((1336,470),(1345,876)),((1358,472),(1368,868))),d1=(797,893)))
sym("45T 1761",31.,dict(d2=(985,860),j1=(738,680),d3=(447,373),d4=(116,68),cover1=(1290,1060),cover2=(625,495),cover3=(335,245),d1=(1524,1390),nose=(1858,1800)))
fit([("c1a",3.55,1037),("c1b",6.05,1203),("c2a",10.25,1434),("c2b",12.75,1536),("j1",13.55,1567),("j2",14.05,1597),("c3a",18.85,1727),("c3b",21.35,1787)],name="Tango, places of the sketch:")

"""The 13T once more along its side, by things that are equally wide: the two hanging sections, their windows, the four bellows, the windows of the front and the middle section ("Škoda 13T u Masné", 2816 px). The nose stands at m = 0, the end at 30.25 m."""
import numpy as np
from scipy.optimize import least_squares
A=lambda x:(x/1.254+249)*2816/1920; R=lambda x:1408+x/1.5391; x0=A(506); k=500.
f=lambda t,u:(t[0]*(np.asarray(u,float)-x0)/k+t[1])/(t[2]*(np.asarray(u,float)-x0)/k+1); w=lambda t,a,b:float(f(t,b)-f(t,a))
E=dict(bel=[(R(133),R(240)),(R(905),R(970)),(R(1250),R(1300)),(R(1620),R(1655))],hang=[(R(240),R(905)),(R(1300),R(1620))],win3=[(R(300),R(873)),(R(1330),R(1600))],win=[(A(656),A(796)),(A(808),A(930)),(R(1008),R(1117)),(R(1120),R(1224))],third=[(R(300),R(508)),(R(508),R(703)),(R(703),R(873)),(R(1330),R(1420)),(R(1420),R(1510)),(R(1510),R(1600))])
def res(t):
    r=[]
    for n,L in E.items(): v=np.array([w(t,*q) for q in L]); r+=list((v-v.mean())*(2 if n!="hang" else 3))
    return r+[(f(t,R(1835))-t[3])*1.,(t[3]-29.95)*3,(w(t,*E["bel"][0])-.80)*.5]
s=least_squares(res,[3.,2.,-.1,29.95]); t=s.x; print("residuals",np.round(res(t),2))
for n,L in E.items(): print(n,[tuple(np.round(f(t,q),2)) for q in L],"widths",[round(w(t,*q),2) for q in L])
print("front section begins",np.round(f(t,A(500)),2),"door seam",np.round(f(t,A(617)),2),"bogie gap in the skirt?",np.round(f(t,[A(610),A(880)]),2))

"""symw.go(name, total length, pairs of places that mirror each other about the middle, known=[(px, m)], show): a side seen slantwise, solved by its symmetry"""
import numpy as np
from scipy.optimize import least_squares
def go(name,T,pairs,known,show):
    m=lambda q,X:(q[0]*X+q[1])/(q[2]*X+1)
    res=lambda q:[(m(q,a/1000)+m(q,b/1000)-T)*4 for a,b in pairs]+[(m(q,a/1000)-v)*w for a,v,w in known]
    best=min((least_squares(res,[s*T,0,c]) for s in (1,-1) for c in (-.3,0,.3)),key=lambda S:S.cost); q=best.x
    print(name,"cost",round(best.cost,3))
    for k,v in show.items(): print("  ",k,[round(min(float(m(q,x/1000)),T-float(m(q,x/1000))),2) for x in v])

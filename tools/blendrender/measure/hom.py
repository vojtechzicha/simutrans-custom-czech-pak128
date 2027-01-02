import numpy as np
def hom(src,dst):
    A=[]
    for (x,y),(u,v) in zip(src,dst): A+=[[x,y,1,0,0,0,-u*x,-u*y,-u],[0,0,0,x,y,1,-v*x,-v*y,-v]]
    h=np.linalg.svd(np.array(A,float))[2][-1].reshape(3,3)
    def f(*p): q=np.c_[np.array(p,float),np.ones(len(p))]@h.T; return [(round(a/c,2),round(b/c,2)) for a,b,c in q]
    return f

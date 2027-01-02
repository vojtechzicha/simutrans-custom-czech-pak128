"""Where the body of a coach stands on a photograph: for rect.py. KEY: fam, row = the sheet and its row, side = a (the left one, its front at the left) or b, f = the picture, c = cuts (x0, y0, scale) as grid.py
prints them, p = places read on them: (cut, x, y, metres from the left buffers, height above the rail). Nothing else is assumed; windows and doors come out of the straightened picture."""
E,T,S=.20,3.38,.92                                                            # the end wall behind the buffer faces, the edge of the roof, the foot of the wall
def ends(L,lt,lb,rt,rb): return [(*lt,E,T),(*lb,E,S),(*rt,L-E,T),(*rb,L-E,S)]                # left top, left bottom, right top, right bottom, each (cut, x, y)
P=dict(
 bmz245=dict(fam="ceske-drahy/coach_uicz/najbrt1",row=3,side="a",f="bmz245",c=[(268,845,1.2142),(3264,973,1.5184)],p=ends(26.4,(0,115,374),(0,110,1138),(1,443,407),(1,440,1043)),eq=[(3.43,5.34,7.26,9.17,11.09,12.99,14.89,16.77,18.66,20.53,22.40),(4.57,6.47,8.37,10.27,12.17,14.13,15.94,17.90,19.79,21.66,23.56)],sym=[(.70,25.98),(1.87,25.05),(2.13,24.79),(2.74,24.06)]),
 wlz=dict(fam="ceske-drahy/coach_uicz/najbrt2",row=5,side="a",f="wlz",c=[(192,385,.6494),(3456,770,1.218)],p=[(0,333,266,E,3.34),(0,333,850,E,S),(1,303,420,26.4-E,3.34),(1,303,823,26.4-E,S)]),
 wlz2=dict(fam="ceske-drahy/coach_uicz/najbrt2",row=5,side="b",f="wlz2",c=[(0,1094,1.0215),(2995,720,.5787)],p=ends(26.4,(0,205,403),(0,205,680),(1,435,238),(1,435,731))),
 wrmz=dict(fam="ceske-drahy/coach_uicz/najbrt2",row=4,side="a",f="wrmz",L=26.9,c=[(153,971,.8326),(3302,1022,1.1173)],p=ends(26.9,(0,505,218),(0,505,694),(1,395,232),(1,395,653))),
 ampz_a=dict(fam="ceske-drahy/coach_uicz/najbrt2",row=0,side="b",f="ampz_a",c=[(499,563,.4092),(2764,972,.9205)],p=ends(26.4,(0,362,116),(0,362,503),(1,585,160),(1,585,462))),
 bmz241=dict(fam="ceske-drahy/coach_uicz/najbrt2",row=2,side="b",f="bmz241",c=[(1920,563,.4444),(691,1228,1.0732)],p=[(1,128,108,E,1.96),(1,128,228,E,S),(0,272,113,26.4-E,T),(0,272,536,26.4-E,S)]),
 bcmz=dict(fam="ceske-drahy/coach_obb/najbrt2",row=12,side="a",f="bcmz",c=[(153,432,.3274),(3456,1152,.8824)],p=[(0,50,80,E,3.34),(0,50,528,E,S),(1,172,118,26.4-E,3.34),(1,172,345,26.4-E,S)]),
 bmz234=dict(fam="ceske-drahy/coach_obb/najbrt2",row=2,side="b",f="bmz234",c=[(2227,255,.3683),(230,818,.8594)],p=ends(26.4,(1,75,237),(1,75,550),(0,185,133),(0,185,540))),
 wlee=dict(fam="ceske-drahy/coach_bautzen/najbrt2",row=4,side="b",f="wlee",c=[(1056,28,.5518),(192,432,1.5278)],p=ends(26.4,(1,50,148),(1,50,432),(0,237,167),(0,237,525))),
)

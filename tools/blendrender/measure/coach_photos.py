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
 bee273=dict(fam="ceske-drahy/coach_y70/najbrt2",row=3,side="a",f="bee273",L=24.5,c=[(153,360,.9763),(1612,503,1.6967)],p=ends(24.5,(0,78,178),(0,78,458),(1,262,212),(1,262,445))),
 bee272=dict(fam="ceske-drahy/coach_y70/najbrt2",row=2,side="a",f="bee272",L=24.5,c=[(96,28,.5518),(1612,503,1.3866)],p=[(0,72,150,E,3.34),(0,72,567,E,S),(1,228,173,24.5-E,3.34),(1,228,365,24.5-E,S)]),
 apee=dict(fam="ceske-drahy/coach_uicy/najbrt2",row=1,side="b",f="apee",L=24.5,c=[(921,54,.679),(384,378,2.037)],p=[(1,197,238,E,3.34),(1,197,375,E,1.96),(0,213,157,24.5-E,3.34),(0,213,375,24.5-E,1.96)]),
 arm829=dict(fam="ceske-drahy/coach_bautzen/najbrt2",row=2,side="b",f="arm829",c=[(1344,191,.7366),(134,486,1.913)],p=[(1,113,160,E,3.34),(1,113,437,E,S),(0,263,131,26.4-E,3.34),(0,263,535,26.4-E,S)]),
 ab349=dict(fam="ceske-drahy/coach_y70/najbrt2",row=1,side="a",f="ab349",L=24.5,c=[(96,604,1.2717),(1536,662,1.5789)],p=ends(24.5,(0,150,155),(0,150,453),(1,163,208),(1,163,430))),
 bds2=dict(fam="ceske-drahy/coach_y70/najbrtbd2",row=5,side="a",f="bds2",L=24.5,c=[(0,360,1.0662),(1651,503,1.6967)],p=[(0,78,168,E,3.34),(0,78,493,E,S),(1,383,200,24.5-E,3.34),(1,383,461,24.5-E,S)]),
 aee145=dict(fam="ceske-drahy/coach_y70/najbrt2",row=0,side="a",f="aee145",L=24.5,c=[(38,259,.8824),(1651,503,1.6967)],p=[(0,65,125,E,3.35),(0,65,525,E,S),(1,308,133,24.5-E,3.35),(1,308,377,24.5-E,S)]),
 bdpee2=dict(fam="ceske-drahy/coach_studenka/najbrt2",row=0,side="a",f="bdpee2",L=24.5,c=[(1228,72,.4825),(19,547,1.6377)],p=[(1,85,143,E,3.34),(1,85,285,E,1.96),(0,243,82,24.5-E,3.34),(0,243,343,24.5-E,1.96)]),
 bdt=dict(fam="ceske-drahy/coach_studenka/najbrt2",row=4,side="a",f="bdt",L=24.5,c=[(96,0,.5176),(1612,357,1.1765)],p=[(0,368,163,E,3.34),(0,368,487,E,S),(1,163,165,24.5-E,3.34),(1,163,487,24.5-E,S)]),
 abpee=dict(fam="ceske-drahy/coach_studenka/najbrt2",row=1,side="a",f="abpee",L=24.5,c=[(0,270,1.2222),(1728,410,2.2603)],p=[(0,88,140,E,3.34),(0,88,525,E,S),(1,380,194,24.5-E,3.34),(1,380,497,24.5-E,S)]),
 bdm267=dict(fam="ceske-drahy/coach_honecker/najbrt2",row=2,side="a",f="bdm267",c=[(0,142,.5795),(1440,427,1.1599)],p=[(0,62,298,E,3.30),(0,62,430,E,S),(1,402,332,26.4-E,3.30),(1,402,460,26.4-E,S)]),
 dd294=dict(fam="ceske-drahy/coach_patrove/najbrt2",row=0,side="a",f="dd294",L=26.8,c=[(288,547,1.4048),(960,604,1.6389)],p=[(0,108,190,E,3.16),(0,108,297,E,1.86),(1,868,146,26.8-E,3.16),(1,868,222,26.8-E,1.86)]),
 ev2=dict(fam="ceske-drahy/13ev/najbrt2",row=2,side="a",f="dd13b",L=26.8,c=[(384,531,1.9667)],p=[(0,145,256,E,3.20),(0,145,357,E,1.92),(0,903,222,26.8-E,3.20),(0,903,354,26.8-E,1.92)]),
 ev3=dict(fam="ceske-drahy/13ev/najbrt2",row=3,side="a",f="dd13b",L=26.8,c=[(153,554,2.2373)],p=[(0,112,257,E,3.20),(0,112,350,E,1.92),(0,667,240,26.8-E,3.20),(0,667,350,26.8-E,1.92)]),
 ev1=dict(fam="ceske-drahy/13ev/najbrt2",row=0,side="b",f="dd13b",L=26.8,c=[(806,495,1.6923),(1267,495,1.6923)],p=[(0,82,256,E,3.20),(0,82,377,E,1.92),(1,50,240,19.0,3.20),(1,50,376,19.0,1.92)]),
)

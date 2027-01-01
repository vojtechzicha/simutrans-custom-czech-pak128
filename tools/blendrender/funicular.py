# The cars of the Petřín funicular in Prague: Vagónka Studénka 1985 (12.1 x 2.40 m, cream and teal) and Doppelmayr / Garaventa 2026 (12.3 x 2.45 m, a white shell
# round black ends). The height of the body, 3.0 m, is measured against its width on the fronts. They are drawn level, because the game draws every vehicle level
# on a slope. After "Prague 07-2016 Petrin Funicular", "J21 958 Laurenziberg-Standseilbahn, Wagen 1", "J36 386 Wagen 1, talfahrend", "Praha, Malá Strana, Petřín,
# Nebozízek, stojící lanovka", "Praha, Malá Strana, Petřín, provoz na lanové dráze"; "Petrin Funicular 2026 2", "Lanová dráha na Petřín (2026-09-22) 01" to "05"
# (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tram import *
OLD=FAM.endswith("1985"); L=12.1 if OLD else 12.3; HW=1.20 if OLD else 1.225; B0,B1=.62,3.64
SEC=polysec([(HW-.10,B0),(HW-.02,B0+.14),(HW,.95),(HW,3.34),(HW-.03,3.50),(HW-.12,3.60),(HW-.30,B1),(0,B1+.02)]) if OLD else polysec([(HW-.34,.52),(HW-.14,.70),(HW-.03,.98),(HW,1.30),(HW,3.30),(HW-.04,3.48),(HW-.14,3.59),(HW-.32,B1),(0,B1+.02)])
Z_=[.50,.66,.82,1.70,1.80,3.40,3.52,3.60,3.67]; M_=[.16,.05,.02,.02,.03,.17,.21,.30,1.0] if OLD else [.50,.16,.03,.02,.03,.20,.26,.42,1.3]
end=lambda z:(float(pchip(Z_,M_,np.array([min(max(z,.50),3.67)]))[0]),.26 if OLD else .42,4.5 if OLD else 3.4,.02 if OLD else .07)
CR,TE=(222,212,184),(18,98,92); WT,BK=(220,223,225),(20,22,25); G=(62,72,80)
def logo(p,g,y,z,z0,r=.19): d=np.hypot(y,z-z0); p.put(g&(d<r)&(d>r*.62),(226,230,230)); p.put(g&(np.abs(z-z0-y*.55)<.030)&(d<r*1.25),(226,230,230))                             # the ring and the arrow of the transport company
def paint(p):
    z,ay=p.z,p.ay; m=L-p.x; f=p.flank; ne=np.minimum(m,L-m)
    if OLD:
        p.put(z>0,CR); p.put(f&(z<1.00)&(ne>.55),TE); n=9; a0,u=1.30,(L-2.60)/9
        for s in (1,-1):
            for i in range(n):                                             # nine panels between the doors of the two cabs, a black joint between every two
                a=a0+i*u; p.put(p.side(s)&(m>a+.02)&(m<a+u-.02)&(z>1.80)&(z<3.38),TE); p.win(p.side(s),m,a+.10,a+u-.10,1.90,3.30,.03,frame=0,lit=True); p.put(p.side(s)&(np.abs(m-a-u/2)<.016)&(z>1.88)&(z<3.32),TE)
            for i in range(n+1): p.put(p.side(s)&(np.abs(m-a0-i*u)<.050)&(z>1.02)&(z<3.40),(26,28,30))
            for e in (1,-1): d=m if e>0 else L-m; q=p.side(s)&(d>.36)&(d<1.22); p.put(q&(z>1.72)&(z<3.40),TE); p.glass(q&(d>.46)&(d<1.12)&(z>1.86)&(z<3.28),False,G); p.put(q&(np.abs(z-2.96)<.02)&(d>.46)&(d<1.12),TE); p.seam(q&((np.abs(d-.37)<.014)|(np.abs(z-1.04)<.014))&(z>.9),.6); p.put(q&(np.abs(d-1.08)<.03)&(z>1.42)&(z<1.52),(120,122,120))
    else:
        p.put(z>0,WT); n=10; a0,u=.72,(L-1.44)/10
        t=ne-np.interp(z,Z_,M_); q=f&(z>1.50)&(z<3.38)&(t>.44); p.put(q,BK,.25)
        for s in (1,-1):
            for i in range(n): p.win(p.side(s),m,a0+i*u+(.05 if i%2 else .10),a0+(i+1)*u-(.10 if i%2 else .05),1.56,3.34,.02,frame=0,lit=True)
            for k in range(4): c=L/8+k*L/4; d=p.side(s)&(np.abs(m-c)<.72); p.seam(d&(np.abs(np.abs(m-c)-.70)<.016)&(z>.80)&(z<1.52),.55); p.put(d&(z>1.50)&(z<3.40)&((np.abs(np.abs(m-c)-.70)<.035)|(np.abs(m-c)<.035)),BK,.25); p.put(d&(z>.86)&(z<.95),(236,238,238))
    for e in (1,-1):
        d=m if e>0 else L-m; y=p.y*e; g=(p.nx*e>.5)&(d<1.0)
        if OLD:
            p.put(g&rr(y,z,-1.08,1.08,.76,3.46,.10),TE); w=g&rr(y,z,-1.07,1.07,1.76,3.45,.09); p.put(w,(24,26,28),.3); i=g&rr(y,z,-1.02,1.02,1.80,3.41,.07)&(np.abs(ay-.40)>.030); p.glass(i,False,(92,104,112)); p.put(i&(z<2.22),(186,182,164),.4); p.put(i&(np.abs(y-.16-(z-1.80)*.75)<.020)&(z<2.35),(20,20,22))
            logo(p,g,y,z,1.38); p.put(g&(np.abs(y-.52)<.07)&(z>1.28)&(z<1.48)&(noise(y,z,.045,5)>.34),(226,206,60)); q=g&(z>.78)&(z<1.06)&(ay>.58)&(ay<1.04); p.put(q,(122,124,122),.2); p.put(q&(ay>.88),(132,46,42),.2)
            ly,lz,r=(.72,.92,.11); k=ly if e>0 else .95
        else:
            b=(d<1.0)&(p.nx*e>.25)&rr(y,z,-1.03,1.03,.88,4.2,.20); p.put(b,BK,.18); p.put((d<1.05)&(z>3.46)&(ay<.96),BK,.2); i=g&rr(y,z,-.97,.97,1.78,3.30,.08); p.glass(i,True); p.put(i&(np.abs(z-2.06)<.020),(150,156,160))
            logo(p,g,y-.28,z,1.26); p.put(g&(np.abs(y+.78)<.055)&(z>2.86)&(z<3.08),(226,230,230)); ly,lz,r=(.80,1.22,.075); k=ly
        light(p,e,g,np.hypot(ay-k,z-lz),r); tcorner(p,e,e,d,lz,.70,1.20)
    p.weather(3.50,dirt=.5,light=.06,ends=(.8,L-.8))
def make():
    hull(SEC,lambda z:(L-end(z)[0],*end(z)[1:]),end,paint,None,dx=.03,m=70)
    dk=(38,40,42); box(.42,L-.42,-.98,.98,.34,B0+.06,dk,.85,.03)
    for x in (2.3,L-2.3): tbogie(x,1.15,.60,y=.92)
    for e,x in ((1,L-.16),(-1,.16)): box(min(x,x-e*.55),max(x,x-e*.55),-.96,.96,.26,.58,(52,55,58) if OLD else (28,30,33),.7,.03)
    if OLD:
        for s in (-1,1): box(.9,L-.9,s*(HW-.10)-.09,s*(HW-.10)+.09,.48,.72,TE,.7,.02)
        for y in (-.64,-.32,0,.32,.64): box(1.5,L-1.5,y-.045,y+.045,B1-.01,B1+.13,(212,203,178),.7,.02); [box(x-.05,x+.05,y-.05,y+.05,B1,B1+.14,(96,74,62),.8) for x in (1.5,L-1.5)]
        for x in (1.15,L-1.15): prim("cyl",(x,0,B1+.07),(.22,.22,.14),(60,62,62),.6)
    else:
        box(1.0,L-1.0,-.90,.90,B1-.02,B1+.03,(74,78,82),.8)
        for x in (2.15,L-2.15): trap(x-1.0,x+1.0,.78,B1,B1+.26,(28,30,33),.16,.10); [box(x-.8+.32*i,x-.66+.32*i,-.60,.60,B1+.25,B1+.275,(64,68,72),.8) for i in range(6)]
        trap(L/2-1.9,L/2+1.9,.70,B1,B1+.16,(128,133,137),.10,.10)
        for s in (-1,1): [box(c-.68,c+.68,s*(HW-.04)-.10,s*(HW-.04)+.10,.60,.66,(206,209,211),.5) for c in (L/8+k*L/4 for k in range(4))]
if __name__=="__main__": go([(make,L,False)])

# ČD 754, 750 and 750.7 "Brejlovec" (ČKD T 478.3 / 478.4), 16.54 m. Every length off the side view "CZ Class 754 019 - 8 obr.01" (its evenly spaced
# portholes and the buffers fix the scale; it gives back the 2.40 m wheelbase and the 9.00 m written on the locomotive); faces after "1.BREJLOVEC 754
# 042 - 0", "Brno-hlavní-nádraží-brejlovec2026", "754 066 depot Brno", paints after these and "20190112-České-dráhy-750707", "CD 754-012 Kyjov-Zastávka",
# "CD 754 023 Dampflokfest 2025", "26.09.22 Brno hl.n. 754075", "Lokomotiva 754 013-1 v Bučovicích" (Wikimedia Commons).
# s = metres from cab 1, m = metres from the nearer buffers, u = metres from the left end as the side is seen. The louvres stand at cab 2 on both sides.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK
L=16.54; NUM=FAM.split("/")[1]; O={}
SEC=polysec([(1.49,1.64),(1.50,2.0),(1.50,3.50),(1.45,3.64),(1.28,3.90),(1.0,4.08),(.5,4.19),(0,4.22)])
def end(z):
    if z<2.87: return float(np.interp(z,[1.64,2.86],[.92,.73])),.66,2.4,.10
    if z<3.90: return .49,.22,5,.07
    return float(np.interp(z,[3.90,3.98,4.08,4.19,4.22],[.54,.80,1.25,2.0,2.5])),.5,3,.12
LG=(206,210,208); DK=(70,73,74); YE=(238,186,40)
def two(up,low,frame=DK,roof=None,flash=None,stripes=True,win=(232,234,232),**k): return dict(dict(up=up,low=low,frame=frame,roof=roof or up,flash=flash,stripes=stripes,win=win,logo=(36,38,40)),**k)
LV=dict(najbrt2=dict(nb=2,frame=NAVY,roof=NAVY,win=(222,226,228),logo=WHITE,stripes=False,skirt=NAVY),najbrt1_2=dict(nb=1,cab=(212,215,214),frame=DK,roof=(118,114,106),win=SKY,logo=(28,46,110),stripes=False,skirt=DK),najbrt1=dict(nb=1,cab=(232,234,234),frame=DK,roof=(206,208,206),win=SKY,logo=(28,46,110),stripes=False,skirt=DK),
        cervenozluta=two((172,30,40),(172,30,40),roof=(150,34,40),band=(YE,1.98,2.70),logo=None),modrokremova=two((38,92,170),(38,92,170),frame=(34,58,118),roof=(36,62,124),band=((226,216,176),1.98,2.78),logo=None),
        zelenobila=two((34,88,70),LG,roof=(44,82,70)),modrobilablesk=two((44,92,176),(230,231,228),frame=(36,82,166),roof=(52,86,150),flash=YE),celocervena=two((172,26,46),(172,26,46),frame=(82,88,92),stripes=False,skirt=(168,28,44),logo=WHITE),
        cervenobilablesk=two((208,58,40),(230,231,226),roof=(176,58,44),flash=YE),cernobilablesk=two((44,46,50),(196,200,202),roof=(52,54,57),flash=YE),zelenobilablesk=two((34,92,80),(214,216,212),roof=(62,98,90),flash=YE),cervenobila=two((188,34,42),(228,229,226),roof=(160,42,46)),
        zelenosediva=two((38,92,66),(190,195,192),roof=(84,92,86)))
def paint(p):
    o=O; x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); s=L-x; u=np.where(p.y>0,L-x,x); ay=p.ay
    if o.get("nb")==2: p.put(z>0,SKY); p.put(z<1.98,(222,226,228)); p.put((z>3.46)&(z<3.56)&(m>2.4),(222,226,228)); p.put((z>=3.56)|(m<2.4)&(z>3.50),NAVY)
    elif o.get("nb")==1: p.put(z>0,SKY); p.put(f&(m<2.75+.45*(3.5-z)/1.9),NAVY); p.put(m<2.39,o["cab"]); p.put(z>3.56,o["roof"])
    else:
        p.put(z>0,o["up"]); p.put(z<2.86,o["low"]); p.put(z>3.72,o["roof"])
        if "band" in o: c,a,b=o["band"]; p.put((z>a)&(z<b),c)
        if o["flash"]: a=2.86-.867*(m-2.51); b=2.56-.867*(m-3.60); lo=z<2.86; p.put(lo&(z>2.56)&(z>a)&(m>2.44),o["flash"]); p.put(lo&(z>a)&(z<b),o["flash"]); p.put(lo&(z<1.95)&(z<b),o["flash"])
    for zz in np.arange(1.78,2.84,.15): p.seam(f&(m>2.45)&(np.abs(z-zz)<.018),.82)
    p.seam((np.abs(m-2.39)<.025)&(z>1.64),.5)
    for c in (3.23,4.67,6.12,7.56,9.03,10.53): D_=np.hypot(s-c,z-3.13); p.put(f&(D_<.27),(214,218,218),.3); p.glass(f&(D_<.225),False,(54,62,68))
    for a,b in ((11.61,12.76),(12.83,13.98)): q=f&(s>a)&(s<b)&(z>2.18)&(z<3.46); p.seam(q&((s<a+.03)|(s>b-.03)|(z<2.21)|(z>3.43)),.5); p.c[q&(np.mod(z,.13)<.055)]*=.45
    q=f&(s>5.47)&(s<11.23)&(z>3.54)&(z<3.90); p.put(q,tuple(int(c*.75) for c in o["roof"])); p.put(q&(np.mod(z-3.54,.12)<.065),(24,25,26))
    for a,b in (((5.56,6.06),) if NUM!="750_7" else ((5.5,6.1),(9.25,9.8),(10.1,10.7))): hi=2.2 if NUM!="750_7" else 2.55; q=f&(s>a+.25*np.clip(z-1.8,0,2)*(NUM=="750_7"))&(s<b)&(z>1.76)&(z<hi); p.seam(q,.9); p.c[q&(np.mod(z,.10)<.05)]*=.45
    wf=(214,218,218); p.win(f,m,.74,1.07,2.94,3.52,.06,frame=.035,fcol=wf,lit=False); p.win(f,m,1.11,1.58,2.94,3.52,.06,frame=.035,fcol=wf,lit=False); p.win(f,m,1.76,2.23,2.90,3.52,.06,frame=.035,fcol=wf,lit=False); d=f&rr(m,z,1.69,2.30,1.66,3.58,.05); p.seam(d&~rr(m,z,1.72,2.27,1.69,3.55,.04),.5); [p.put(f&(np.abs(m-c)<.032)&(z>1.66)&(z<3.0),(206,210,210)) for c in (1.62,2.36)]
    lo=o["logo"]
    if lo: cdlogo(p,f,u,z,np.where(p.y>0,3.6,L-5.5),2.10,.46,lo)
    if o.get("nb"): [MK.fit(p,f&(p.y*h>0),u,z,a,a+1.5,2.2,2.42,"České dráhy",WHITE,bold=.02) for h,a in ((1,4.6),(-1,L-4.5))]
    q=f&rr(s,z,7.9,8.75,2.14,2.34,.02); p.put(q,(184,34,38)); [MK.fit(p,q&(p.y*h>0),u,z,a,a+.73,2.175,2.305,NO,WHITE) for h,a in ((1,7.96),(-1,L-8.69))]; D_=np.hypot(m-1.98,z-2.36); p.put(f&(D_<.13),(196,52,50)); p.put(f&(D_<.07),(232,230,226))
    for e,m_,g,yy in ends(p,L,1.5,.22):
        bx_=(z>2.86)&(z<3.90)&(m_<.80)&(p.nx*e>.05); p.put(bx_,o["win"]); k=np.where(ay<1.5,ay/1.5,1); t=3.70-.08*k**2; b=3.04; p.put(bx_&(z>b-.05)&(z<t+.04)&(ay<1.30),(28,30,32),.3)
        for s_ in (-1,1): i=bx_&(z>b)&(z<t-.02)&(yy*s_>.045)&(ay<1.25); p.glass(i,False,(62,74,82)); p.put(i&(z>3.44),(150,160,162),.3); p.put(i&(z<3.20),(44,50,56),.3); p.put(i&(np.abs(yy*s_-.28-(z-3.0)*.75)<.028)&(z<3.5),(12,12,14))
        n=g&(z<2.84); lo and cdlogo(p,n,yy,z,-.33,2.16,.38,lo)
        p.put(n&rr(yy,z,-.14,.14,1.84,1.98,.02),(40,42,44)) if "up" in o else None; p.put(n&(np.abs(z-2.78)<.018)&(ay<.9),(196,200,200))
    p.weather(3.6,dirt=.9)
NO={("ceske-drahy/754","modrobilablesk"):"754 019-8",("ceske-drahy/754","zelenobilablesk"):"754 023-0",("ceske-drahy/754","zelenobila"):"754 031",("ceske-drahy/754","celocervena"):"754 066",("ceske-drahy/754","cervenobilablesk"):"754 012",("ceske-drahy/754","cernobilablesk"):"754 018",
    ("ceske-drahy/754","cervenozluta"):"754 044",("ceske-drahy/754","modrokremova"):"754 013-1",("ceske-drahy/754","najbrt1"):"754 068",("ceske-drahy/754","najbrt2"):"754 075",("ceske-drahy/754","cervenobila"):"754 061",("ceske-drahy/750_7","najbrt1_2"):"750 707"}.get((FAM,LIV),"750" if "750" in FAM else "754")
def frame(p):
    z,f=p.z,p.flank; x=p.x; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); p.put(z>0,O["frame"]); [(MK.fit(p,f,u,z,a,a+.72,1.43,1.54,"EL.TOPENÍ",(222,224,222)),MK.fit(p,f,u,z,a+.12,a+.58,1.28,1.38,"3000V",(222,224,222))) for a in (L-1.50,)] if "750" not in FAM else None; MK.fit(p,f,u,z,7.6,9.5,1.34,1.45,"CZ-ČD 92 54 2 "+NO,(206,210,212)); [p.put(f&(np.abs(x-c)<.10)&(z>1.32)&(z<1.48),(30,32,34)) for c in (3.0,5.6,11.2,13.6)]
    for e,m_,g,yy in ends(p,L,1.0,.25):
        ay=p.ay; q=g&rr(yy,z,-.50,.50,1.27,1.53,.02); p.put(q,(192,34,38)); MK.fit(p,q,yy,z,-.43,.43,1.31,1.49,NO,WHITE,bold=.02)
        for a,c in ((.70,(226,226,214)),(.98,(150,40,36) if e<0 or NUM!="750_7" else (222,224,220))): D_=np.hypot(ay-a,z-1.40); p.put(g&(D_<.135),(176,180,180),.3); p.put(g&(D_<.10),c,.1)
        light(p,e,g,np.hypot(ay-.70,z-1.40),.10,off=(206,206,196),key=False); a=.70 if e>0 else .98; p.k[g&(np.hypot(ay-a,z-1.40)<.17)]=(0,0,1) if e>0 else (1,0,1); corner(p,e,1.40,y0=1.2,y1=1.5,L=L)
def skirt(p):
    z=p.z
    if O["stripes"]: c=np.where(p.flank,np.minimum(p.x,L-p.x)+.06,p.y+.07); p.put(z>0,(224,226,222)); p.put(np.mod(c,.28)<.14,(30,31,32)); p.put(z<.42,YE)
    else: p.put(z>0,O["skirt"]); p.put((z<.42)&((~p.flank)|(LIV=="celocervena")),YE if LIV!="celocervena" else (224,224,220))
def loco():
    O.clear(); O.update(LV[LIV]); rf=O["roof"]; dr=tuple(int(c*.62+22) for c in rf)
    hull(SEC,lambda z:(L-end(z)[0],*end(z)[1:]),lambda z:end(z),paint,None,dx=.03)
    hull(polysec([(1.44,1.14),(1.50,1.20),(1.50,1.64),(0,1.645)]),lambda z:(L-.43,.28,3,.05),lambda z:(.43,.28,3,.05),frame,None,dx=.03,name="frame"); box(.56,L-.56,-1.36,1.36,1.60,1.645,tuple(int(c*.9) for c in O["frame"]),.7)
    S2=polysec([(1.34,.27),(1.40,.5),(1.43,1.15)]); hull(S2,lambda z:(L-.50,.30,3,.06),lambda z:(L-1.66,.04,8,0),skirt,None,dx=.03,name="sk1"); hull(S2,lambda z:(1.66,.04,8,0),lambda z:(.50,.30,3,.06),skirt,None,dx=.03,name="sk2")
    for X in (L/2-4.5,L/2+4.5): lbogie(X,2.4,d=1.0,frame=(88,90,88),beam=(.56,.86),y=1.06)
    box(6.3,10.3,-1.22,1.22,.42,1.14,(66,68,68),.7,.05); [prim("cyl",(a,s*1.0,.74),(.62,.62,.50),(96,98,98),.5,axis="y") for a in (5.95,10.65) for s in (-1,1)]; [box(a,a+.05,s*1.225-.01,s*1.225+.01,.48,1.10,(40,42,42)) for a in (7.3,8.3,9.3) for s in (-1,1)]
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k)
        buffers(at(0),e,z=1.05,y=.875,rect=True,col=(44,46,48),reach=.52); hook(at(.12),e,1.02); hoses(at(.38),e,ys=(.28,.44),z0=.5,z1=1.05); [rod((at(.50),s*.62,1.64),(at(.50),s*.62,1.92),.04,(206,210,210)) for s in ()]
        for s in (-1,1): rod((at(1.75),s*1.44,.42),(at(1.72),s*1.44,1.2),.05,(60,62,62)); rod((at(2.45),s*1.44,.42),(at(2.42),s*1.44,1.2),.05,(60,62,62))
        steps(at(2.08),1.36,(.44,.72,1.0),YEL,.62)
        prim("cyl",(at(.86),0,4.10),(.80,.50,.50),O["win"] if O.get("nb")==1 else dr,.5,axis="x"); prim("cyl",(at(.455),0,4.10),(.04,.58,.58),O["win"] if "up" in O or O.get("nb") else (200,200,196),.4,axis="x"); prim("cyl",(at(.43),0,4.10),(.03,.46,.46),(228,230,222),.1,axis="x"); [horn(at(.72),s*.50,4.20,e) for s in (-1,1)]; [rod((at(.80),s*.50,4.02),(at(.80),s*.50,4.18),.05,(80,82,82)) for s in (-1,1)]
    X=lambda s:L-s; trap(X(11.23),X(5.47),1.12,3.92,4.34,dr,.25,.35,tuple(int(c*.8) for c in dr)); [box(X(5.9+k*.62)-.24,X(5.9+k*.62)+.24,-.66,.66,4.33,4.36,(40,42,43),.7) for k in range(9)]
    box(X(4.5),X(3.9),-.26,.26,4.18,4.44,(50,50,50),.7,.05); prim("cyl",(X(3.55),.0,4.28),(.10,.10,.30),(60,60,60),.6); [prim("cyl",(X(s),0,4.23),(.78,.78,.10),(118,106,84),.7) for s in (11.89,12.99)]
if __name__=="__main__": show(loco,L)

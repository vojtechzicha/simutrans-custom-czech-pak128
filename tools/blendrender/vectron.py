# Siemens Vectron MS: ČD 193 and 384, Leo Express, RegioJet, ZSSK 193, PKP Intercity 5370 / 193 / 1293.
# Every measure off one square-on photograph with the lengths written on the locomotive, "20251107 ČD 384 022 StMuUH side view" (18.98 m over the
# buffers, 9.50 m between the bogies, 3.00 m wheelbase); faces after "20260915.Bahnhof Bad Schandau.CZ Class 384.-013", "DRAIL 193 681 Dresden
# Hauptbahnhof", "20250808 České dráhy 193294" and "193975"; roof after "193 206 Praha Smichov spolecne nadrazi 04", "193 214 ELL 2016-09-06
# Smichov 1, 7" (Wikimedia Commons). m = metres from the nearer buffers, u = metres from the left end as the side is seen.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import marks as MK

L=18.98; FAMN,OPN=FAM.split("/")[1],FAM.split("/")[0]
SEC=polysec([(1.41,1.20),(1.495,1.27),(1.505,2.2),(1.48,2.8),(1.425,3.10),(1.24,3.38),(1.0,3.54),(.72,3.61),(0,3.64)])
PZ=[1.20,1.5,2.2,2.5,2.73,3.05,3.3,3.49,3.59,3.64]; PM=[.53,.51,.50,.57,.64,.82,1.0,1.22,1.50,2.1]; D0=(.58,3.3,.15)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
NV=(24,48,124); SK=(40,140,206); SI=(214,217,219); WH=(222,225,227); FIN=(226,228,229); GR=(66,69,71); O={}
ln=lambda m,xs,zs: np.interp(m,xs,zs)
def cd_logo(p,q,u,z,u0,z0,h,col,w=None):
    """ČD in its rounded frame, h high, its left end at u0"""
    w=w or h*1.75; a=(u-u0)/w; b=(z-z0)/h; fr=rr(a*1.75,b,0,1.75,0,1,.32)&~rr(a*1.75,b,.14,1.61,.14,.86,.20); C=(np.hypot((a*1.75-.55),(b-.5))<.28)&~((np.hypot((a*1.75-.55),(b-.5))<.15)|(a*1.75>.62)&(np.abs(b-.5)<.12)); D=(a*1.75>.85)&(a*1.75<1.40)&(b>.22)&(b<.78)&~((a*1.75>.98)&(a*1.75<1.27)&(b>.35)&(b<.65)); p.put(q&(fr|C|D),col)
def cd384(p,m,u,z,f):
    p.put(z>0,WH); p.put(f&(z>2.86)&(z<3.12),NV)
    hi=ln(m,[.3,.6,.9,1.2,1.6],[2.14,2.50,2.84,3.06,3.12]); lo=ln(m,[.3,.55,.8,1.1,1.45,1.9],[1.2,1.75,2.16,2.52,2.76,2.86]); rt=u>L-3.6; p.put(f&(m<2.4)&(z<hi)&(z>lo),NV); p.put(f&rt&(z>2.72)&(z<hi),NV)
    for k,(zz,a) in enumerate(((2.66,10.6),(2.39,9.1),(2.12,9.9),(1.85,7.7),(1.58,9.6),(1.33,8.3))): p.put(f&(u>a)&(u<L-.5)&(np.abs(z-zz)<.072),NV)
    a=(u-12.0)/2.5; b=(z-1.27)/1.56; ring=rr(a*1.6,b,0,1.6,0,1,.34)&~rr(a*1.6,b,.16,1.44,.13,.87,.22); D=(a*1.6>.80)&(a*1.6<1.28)&(b>.24)&(b<1.05)&~((a*1.6>.93)&(a*1.6<1.14)&(b>.36)&(b<.64)); C=(np.hypot(a*1.6-.52,b-.5)<.27)&~((np.hypot(a*1.6-.52,b-.5)<.13)|(a*1.6>.60)&(np.abs(b-.5)<.12)); g=f&(ring|D|C); st=np.zeros_like(f)
    for zz in (2.66,2.39,2.12,1.85,1.58,1.33): st|=np.abs(z-zz)<.072
    p.put(g,WH); p.put(g&~st,NV); cd_logo(p,f,u,z,3.55,1.45,.42,NV); MK.fit(p,f,u,z,4.45,6.0,1.50,1.74,"České dráhy",NV,bold=.02)
    return dict(top=WH,low=NV,vee=NV,fin=FIN,strip=WH,lid=(74,77,80),plough=(212,172,30))
def rsl(p,m,u,z,f):
    p.put(z>0,SI); c1=ln(m,[.5,.9,1.3,1.8,2.5,3.4],[2.26,2.38,2.62,2.88,3.05,3.12]); c2=ln(m,[.9,1.02,1.2,1.45,1.9,2.5,3.2],[1.2,1.45,1.86,2.26,2.60,2.78,2.86]); p.put(f&(z>c2),SK); p.put((z>c1)&(m<3.6),NV); cd_logo(p,f,u,z,8.2,1.62,.46,NV); MK.fit(p,f,u,z,9.2,10.95,1.68,1.95,"České dráhy",NV,bold=.02)
    return dict(top=NV,low=SK,vee=SK,fin=FIN,strip=NV,lid=(74,77,80))
def ell(p,m,u,z,f):
    p.put(z>0,WH); p.put(z<2.06,SK); e=ln(z,[1.2,2.0,2.3,2.7,2.88,3.1],[1.30,1.42,1.62,2.0,2.5,3.5]); p.put(f&(z>2.88),NV); p.put((m<e),NV); q=f&(z<2.06)&(z>1.25)&(m<1.30+.5*np.clip((z-1.2)/.86,0,1))&(m>1.02); p.put(q,SK)
    sky=f&(u>3.6)&(u<11.2)&(z<1.28+.36*noise(u,0*z,.34,61)**1.3+.34*(noise(u,0*z,.13,62)>.80)); p.put(sky,(28,78,160)); MK.fit(p,f,u,z,7.3,12.7,2.34,2.62,"We connect people and places",NV,slant=.2,bold=.015); [MK.fit(p,f,u,z,a,b,1.76,1.90,t,(28,78,160)) for a,b,t in ((4.2,4.8,"Praha"),(6.0,6.85,"Dresden"),(7.9,8.5,"Berlin"),(9.5,10.4,"Hamburg"))]; cd_logo(p,f,u,z,3.6,2.30,.42,NV); MK.fit(p,f,u,z,4.45,5.85,2.36,2.57,"České dráhy",SK,bold=.015); p.put(f&(u>12.4)&(u<13.1)&(z>1.46)&(z<1.92)&(np.mod(u,.24)<.15),NV); [MK.fit(p,f,u,z,13.2,13.2+w,zz,zz+.13,t,NV) for t,w,zz in (("EUROPEAN",.95,1.79),("LOCOMOTIVE",1.18,1.62),("LEASING",.82,1.45))]
    return dict(top=NV,low=NV,vee=NV,fin=FIN,strip=NV,lid=(78,82,86))
def rslbila(p,m,u,z,f): p.put(z>0,WH); return dict(top=WH,low=WH,vee=WH,fin=WH,strip=WH,lid=(54,62,62),mark=(30,32,34))
def vuz(p,m,u,z,f):                                                       # 193.902 for the 60 years of the research institute, 2025
    B1,B2=(40,104,186),(24,52,130); p.put(z>0,B2); p.put(f&(m<1.5),B1); a=ln(z,[1.2,1.7,2.3,2.8,3.12],[.98,1.10,1.42,1.95,2.45]); p.put((f|(z>3.0))&(m>a)&(m<a+.55+.1*(z-1.2)),WH); p.put(f&(m>3.5)&(u<L/2+1.2)&(z<1.9),(30,64,146))
    for lo,hi,sl in ((2.55,2.95,.30),): p.put(f&(np.abs(m-lo-.28-(z-1.24)*.16)<.20)&(m<3.6),WH)
    letters(p,f&(p.y>0),u,z,3.35,1.34,1.62,"UZ",WH,.74,.10); letters(p,f&(p.y<0),u,z,L-7.75,1.34,1.62,"VUZ",WH,.70,.10); D=np.hypot((u-L*.5-(4.2*np.where(p.y>0,1,-1)))/1.5,z-2.1); p.put(f&(np.abs(D-.72)<.03),(196,206,224)); [MK.fit(p,f&(p.y*h>0),u,z,a,a+2.9,2.18,2.34,"VÝZKUMNÝ ÚSTAV ŽELEZNIČNÍ",(206,214,228)) for h,a in ((1,8.0),(-1,8.0))]
    return dict(top=(28,31,36),low=B2,vee=B2,fin=(34,38,46),strip=(30,34,42),lid=(66,70,74))
def vanoce(p,m,u,z,f):                                                    # 193.577, December 2026: a knitted jumper with snowflakes
    D,LB=(24,50,118),(118,182,222); p.put(z>0,D); w=2.74+.06*np.sign(np.sin(u*9)); p.put((z>w),LB); p.put(f&(np.abs(z-w+.05)<.05),WH); p.put(f&(z>1.28)&(z<1.34)|f&(z>1.44)&(z<1.50),LB)
    for c in (1.55,5.0,7.0,12.0,13.6,15.2,17.4):
        a=u-c; b=z-2.10; r=np.hypot(a,b); t=np.arctan2(b,a); p.put(f&(r<.40)&((np.abs(np.sin(t*3))*r<.045)|(np.abs(r-.24)<.035)&(np.abs(np.sin(t*3))<.5)),WH)
    cd_logo(p,f,u,z,8.7,1.70,.84,WH); return dict(top=LB,low=D,vee=D,fin=(36,62,132),strip=(150,198,228),lid=(74,78,82))
def leo(p,m,u,z,f):
    W_,OG=(228,229,227),(232,104,26); p.put(z>0,W_); c=ln(m,[.5,.72,.95,1.25,1.7,2.4],[2.20,2.42,2.78,2.98,3.06,3.08]); p.put((z>c)&(m<3.55),OG); m1=L-p.x; q=f&(m1>3.55)&(m1<7.25); s=np.where(p.y>0,m1,10.8-m1)
    for a,b in ((3.75,2.86),(3.92,2.62),(4.12,2.38)): p.put(q&(np.hypot(s-a,(z-b)*.8)<.105),OG)
    p.put(q&(np.abs(s-3.98-(z-1.55)*.45)<.10)&(z>1.38)&(z<1.98),OG); letters(p,q,s,z,4.42,2.18,.72,"leo",(40,42,46),.60); letters(p,q,s,z,4.42,1.32,.72,"express",(40,42,46),.50); p.put(f&rr(m,z,2.20,2.84,1.30,3.06,.06),OG)
    return dict(top=OG,low=(30,32,35),vee=(30,32,35),fin=(38,40,43),strip=(26,28,30),lid=(70,74,78),under=(146,148,150),mark=(232,104,26),mask=(26,28,31))
def railpool(p,m,u,z,f): p.put(z>0,(166,171,175)); x=p.x; p.put(f&(x>2.95)&(x<4.20),(36,136,208)); letters(p,f,u,z,8.0,1.9,.62,"RAILPOOL",(70,76,82),.62); return dict(top=(166,171,175),low=(36,38,41),vee=(36,38,41),fin=(44,46,49),strip=(30,32,34),lid=(76,80,84),mark=(190,194,196),mask=(30,32,35))
def regiojet(p,m,u,z,f):
    Y=(238,170,22); SG=(156,162,168); p.put(z>0,Y); c=ln(m,[.5,.8,1.1,1.5,2.0],[2.22,2.46,2.84,3.06,3.12]); p.put((z>c)&(m<3.55),SG); regiojet_word(p,f,u,z,3.6,1.72,1.02); p.put(f&(u>13.5)&(u<14.1)&(z>1.40)&(z<1.74)&(np.mod(u,.2)<.12),(36,38,42)); [MK.fit(p,f,u,z,14.2,14.2+w,zz,zz+.10,t,(36,38,42)) for t,w,zz in (("EUROPEAN",.78,1.64),("LOCOMOTIVE",.95,1.52),("LEASING",.66,1.40))]
    return dict(top=SG,low=Y,vee=Y,fin=Y,strip=(150,156,162),lid=(72,80,88),mark=(190,40,40))
def zssk(p,m,u,z,f):                                                      # "Držíme Slovensko v pohybe"
    R_=(200,30,34); p.put(z>0,R_); p.put((z>3.13)&(m<2.1),(40,44,48)); m1=L-p.x
    for k in range(9): a=(k-4)*.5; y=2.1+a*np.clip((8.6-m1)/6.5,-.35,1)*.55+.36*np.sin((m1-2.0)*.62+k*.10)*np.clip((m1-6)/5,0,1); p.put(f&(np.abs(z-y)<.020+.012*(k%3==0))&(m1>.9)&(m1<15.5)&(z>1.26)&(z<np.where(m1>10.6,2.10,3.05)),(236,206,206))
    D=np.hypot(m1-7.9,(z-2.15)*.92); p.put(f&(D<.66),R_); v=np.where(p.y>0,u-7.9,u-L+7.9); w=(z-2.15)*.92; an=np.degrees(np.arctan2(w,v)); p.put(f&(np.abs(D-.54)<.075)&~((an>95)&(an<165)),WH); p.put(f&(v>-.62)&(v<.10)&(w>.34+.10*np.clip(-v,0,1))&(w<.34+.62*(v+.62)),WH); [(MK.fit(p,f&(p.y*h>0),u,z,a,a+4.0,2.58,2.84,"DRŽÍME SLOVENSKO",WH,slant=.12,bold=.02),MK.fit(p,f&(p.y*h>0),u,z,a+.95,a+2.95,2.20,2.46,"V POHYBE",WH,slant=.12,bold=.02)) for h,a in ((1,11.3),(-1,3.4))]
    return dict(top=(40,44,48),low=R_,vee=(30,32,35),fin=(36,38,42),strip=(34,37,40),lid=(66,70,76),mark=WH)
BL=(64,154,216); IC=(224,84,36)
def iclogo(p,q,u,z,u0,z0,h): letters(p,q,u,z,u0,z0,h,"iC",IC,.70,.12)
def baltic(p,m,u,z,f):
    p.put(z>0,BL); e=ln(z,[1.2,2.0,2.7,3.1],[1.25,1.36,1.62,2.0]); w=f&(m>e); p.put(w,(224,228,231)); cl=noise(u,z*1.7,1.1,33); g=np.clip((u-7.5)/3,0,1)*np.clip((15.6-u)/2.5,0,1); k=w&(cl*g>.42); p.put(k,(150,178,216)); p.put(w&(cl*g>.58),(96,128,196)); N2=(36,54,130)
    BB=(20,82,184); MK.iccc(p,w,u,z,3.05,2.08,.62,name=(50,60,90)); [letters(p,w,u-d,z,6.1,2.06,.70,"BALTIC",BB,.60,.24) for d in (0,.05)]; [letters(p,w,u-d,z,9.7,2.06,.70,"EXPRESS",BB,.56,.24) for d in (0,.05)]; MK.fit(p,w,u,z,7.3,11.9,1.68,1.90,"MORZE AŻ DO CZECH",(26,70,160),bold=.03)
    for c in (1.66,L-1.66): MK.upright(p,w,u,z,c,1.68,2.62,.17,"CARGOUNIT",(40,44,60)); [p.put(w&(np.abs(z-zc-s_*(.10-np.abs(u-c)*.7))<.035)&(np.abs(u-c)<.15),(204,48,44)) for zc,s_ in ((1.50,-1),(2.80,1))]
    return dict(top=BL,low=BL,vee=BL,fin=BL,strip=(56,140,204),lid=(64,68,72),mark=(36,54,130))
def adriatic(p,m,u,z,f):
    LB=(106,178,222); p.put(z>0,LB); w=f&(u>3.3)&(u<L-3.1); p.put(w,(212,224,232)); t=np.clip((u-3.3)/3.6,0,1); yl=w&(t<1)&(z<2.5-1.1*t+.35*noise(u,z,.5,8)); p.put(yl,(238,196,70)); p.put(w&(z<1.95-1.0*t+.3*noise(u,z,.4,9))&(t<.9),(232,142,56)); p.put(w&(u>3.5)&(u<4.3)&(z>2.25)&(z<2.95),(70,150,206)); p.put(f&(u>3.0)&(u<3.3)&(z<2.2),(236,206,90)); p.put(w&(z<1.42)&(u>6.4),(150,196,224)); N2=(36,60,150)
    letters(p,w,u,z,4.9,1.92,.84,"ADRIATIC",N2,.56,.06); letters(p,w,u,z,9.9,1.92,.84,"EXPRESS",N2,.54,.06); iclogo(p,w,u,z,13.9,1.86,1.0); p.word(w,u,8.0,12.0,1.50,1.68,N2,size=.08,much=.48); p.put(w&(z<1.34)&(u>11),(236,206,90))
    return dict(top=LB,low=LB,vee=LB,fin=LB,strip=(96,166,212),lid=(70,74,78),mark=(36,60,150))
def krajina(p,m,u,z,f):                                                   # Cargounit 6193 274: teal hills under a dark sky
    t=np.clip((z-1.2)/1.95,0,1)[...,None]; a,b,c=lin((16,96,104)),lin((44,178,138)),lin((14,44,48)); p.put(z>0,(16,96,104)); p.c[:]=np.where(t<.45,a+(b-a)*t/.45,b+(c-b)*np.clip((t-.45)/.55,0,1)); h=1.62+.50*noise(u,0*z,1.9,71)+.16*noise(u,0*z,.5,72); p.put(f&(np.abs(z-h)<.06)&(m>1.0),(14,62,66)); h2=1.40+.34*noise(u,0*z,1.2,73)+.18*(noise(u,0*z,.22,74)>.62); p.put(f&(z<h2)&(m>1.6),(10,72,80)); p.put(f&(z<1.30),(20,120,160))
    letters(p,f,u,z,4.3,2.20,.56,"CARGOUNIT",WH,.60); [p.put(f&(np.abs(np.abs(u-a_)-.16+np.abs(z-2.48)*.28)<.06)&(np.abs(z-2.48)<.46)&((u<a_) if s<0 else (u>a_)),(208,52,46)) for a_,s in ((4.1,-1),(7.9,1))]; letters(p,f,u,z,11.6,2.62,.28,"THREE SEAS",WH,.66); letters(p,f,u,z,11.6,2.24,.28,"INVESTMENT",WH,.60)
    return dict(top=(20,54,58),low=(24,110,112),vee=(38,150,124),fin=(30,128,118),strip=(22,70,74),lid=(52,58,60),mark=(206,60,48))
def europa(p,m,u,z,f):                                                    # ELL 193 428 "Kierunek EUROPA!"
    N2=(26,58,138); p.put(z>0,N2); g=f&(u>9.9)&(u<13.5)&(noise(u,z,.9,15)>.46); p.put(g&((np.floor(u/.16)+np.floor(z/.16))%2==0),(86,140,206)); MK.iccc(p,f,u,z,3.1,2.05,.66,line=(190,204,228),name=WH); [letters(p,f,u-d,z,6.0,2.50,.34,"Kierunek",WH,.62) for d in (0,.03)]; [letters(p,f,u-d,z,6.0,1.72,.66,"EUROPA!",WH,.64) for d in (0,.06)]
    for k in range(12): an=k*np.pi/6; p.put(f&(np.hypot(u-8.9-3.1*np.cos(an),z-2.12-.82*np.sin(an))<.085),(232,188,50))
    for k,(t,w) in enumerate((("WILNO",.72),("BERLIN",.80),("BUDAPESZT",1.28),("MONACHIUM",1.34),("BRATYSŁAWA",1.42),("PRAGA",.74),("WIEDEŃ",.86))): MK.fit(p,f,u,z,14.0,14.0+w,2.76-.235*k,2.91-.235*k,t,WH,bold=.02)
    return dict(top=N2,low=N2,vee=N2,fin=(32,66,148),strip=(40,74,152),lid=(70,74,78),under=(96,99,102))
def gmp(p,m,u,z,f): p.put(z>0,(212,215,217)); return dict(top=(212,215,217),low=(212,215,217),vee=(212,215,217),fin=(212,215,217),strip=(212,215,217),lid=(64,68,72),mark=(34,36,38))
PAINT={("ceske-drahy","cd384"):cd384,("ceske-drahy","vectronrsl"):rsl,("ceske-drahy","vectron"):ell,("ceske-drahy","rslbila"):rslbila,("ceske-drahy","vuz"):vuz,("ceske-drahy","vanoce"):vanoce,("leo-express","bilooranzova"):leo,("leo-express","railpool"):railpool,("regiojet","zluta"):regiojet,("zssk","pohyb"):zssk,
       ("pkp-intercity","balticexpress"):baltic,("pkp-intercity","adriaticexpress"):adriatic,("pkp-intercity","cargounitkrajina"):krajina,("pkp-intercity","kierunekeuropa"):europa,("pkp-intercity","gmpbila"):gmp}

# what stands on the face, as it is seen: on the left, in the middle, on the right
FM=dict(vectron=("Matěj","cd","193 294"),vectronrsl=("","cd","193 575"),rslbila=("","","193 569"),vuz=("","cd","193 902"),vanoce=("","cd","193 577"),cd384=("","cd","384 022"),bilooranzova=("","leo","193 226"),railpool=("","railpool","193 198"),
        zluta=("","regiojet",""),pohyb=("","zssk","193 029-6"),balticexpress=("5370 076-9","ic","6193 326"),adriaticexpress=("5370 095","ic","6193 491"),cargounitkrajina=("5370 072","cargounit","6193 274"),kierunekeuropa=("","ic","193 428"),gmpbila=("","","1293 206"))
def marks(p,f,yy,z):
    a,b,c=FM[LIV]; k=O.get("mark",WH); a and MK.fit(p,f,yy,z,-1.02,-1.02+.075*len(a),2.04,2.15,a,k,bold=.008); c and MK.fit(p,f,yy,z,1.03-.062*len(c),1.03,2.04,2.15,c,k,bold=.008)
    if b=="cd": cd_logo(p,f,yy,z,-.21,1.95,.235,k)
    elif b=="ic": MK.iccc(p,f,yy,z,-.25,2.02,.17,line=k,name=k)
    elif b=="regiojet": regiojet_word(p,f,yy,z,-.52,2.0,.14)
    elif b=="zssk": D=np.hypot(yy,z-2.07); p.put(f&(D<.10)&(D>.065),WH); p.put(f&(np.abs(yy+.06)<.05)&(z>2.12)&(z<2.18),WH)
    elif b=="leo": MK.fit(p,f,yy,z,-.16,.16,2.0,2.18,"leo",k,bold=.01)
    elif b: MK.fit(p,f,yy,z,-.34,.34,2.03,2.13,b.upper(),k,bold=.008)
def face(p):
    z,ay=p.z,p.ay
    for e,m,f,yy in ends(p,L,2.6):
        sur=(p.nx*e>.16)&(m<2.4); p.put(sur&(z>2.25),O["top"]); "mask" in O and p.put(f&(z>2.25)&(z<3.56)&(ay<1.30),O["mask"]); p.put(f&(z<=2.25)&(z>1.88),O["low"]); p.put(f&(z<=1.88)&(ay<1.06),O["fin"]); hw=np.interp(z,[2.38,3.3],[1.245,1.10]); g=f&(z>2.40)&(z<3.28)&(ay<hw); p.put(g,(24,26,29),.25); i=g&(ay<hw-.05)&(ay>.045)&(z>2.45)&(z<3.23); p.glass(i,False,(62,73,82)); p.put(i&(z>2.96),(158,162,158),.3); p.put(i&(z<2.60),(44,50,56),.3)
        for s in (-1,1): p.put(g&(np.abs(yy-s*.10-(z-2.4)*s*.62)<.026)&(z<3.0),(12,12,14))
        p.put(f&(z>3.33)&(z<3.53)&(ay<.34),(44,47,50),.3); D=np.hypot(yy,z-3.43); p.put(f&(D<.085),(232,232,222),.1); p.put(f&(np.abs(z-2.33)<.022)&(ay<1.15),tuple(int(c*.72) for c in O["strip"]))
        for zz in (1.42,1.57,1.72): p.put(f&(np.abs(z-zz-.05*(ay-.5))<.022)&(ay<1.05),(26,28,30)); 
        v=f&(z<1.95)&(ay<np.interp(z,[1.22,1.90],[.24,.70])); p.put(v,O["vee"]); p.seam(f&(np.abs(ay-np.interp(z,[1.22,1.90],[.24,.70]))<.018)&(z<1.90),.5); marks(p,f,yy,z)
        q=f|((p.nx*e>.0)&(m<1.3)); le=q&(ay>1.02)&(ay<1.49)&(z>1.26+.10*(1.45-ay))&(z<1.97); p.put(le,(30,33,36),.18); inn=q&(ay>1.07)&(ay<1.44)&(z>1.32+.10*(1.45-ay))&(z<1.91); p.put(inn,(120,128,132),.12); light(p,e,q&(ay>1.0),np.hypot(ay-1.24,z-1.48),.13); p.put(q&(np.hypot(ay-1.20,z-1.76)<.10),(170,176,178),.1); corner(p,e,1.48,L=L)
def paint(p):
    x,z,f=p.x,p.z,p.flank; m=np.minimum(x,L-x); u=np.where(p.y>0,L-x,x); O.clear(); O.update(dict(mark=(226,229,231)),**PAINT[(OPN,LIV)](p,m,u,z,f))
    mach=(m>3.50)&(z>3.10); p.put(mach,O["lid"]); p.put(mach&(np.abs(z-3.11)<.02),(30,32,34)); p.seam(mach&((np.abs(m-6.1)<.02)|(np.abs(m-7.55)<.02)),.5)
    for a,b in ((3.7,4.9),(5.0,6.2)): p.put(mach&(m>a)&(m<b)&(z>3.18)&(z<3.34)&(np.mod(m,.11)<.06),(26,28,30))
    O.get("top") is not None and p.put((z>3.12)&(m<3.50),O["top"]); face(p)
    d=f&rr(m,z,2.20,2.84,1.30,3.12,.06); p.seam(d&~rr(m,z,2.235,2.805,1.34,3.09,.05),.55); p.win(f,m,2.32,2.72,2.36,2.96,.05,frame=.03,lit=False); p.seam(f&(np.abs(m-1.34)<.014),.72); p.seam(f&(np.abs(m-3.50)<.012),.78); p.put(f&(m>2.04)&(m<2.12)&(z>1.32)&(z<2.72),(168,171,173)); p.put(f&(m>2.92)&(m<3.0)&(z>1.32)&(z<2.72),(168,171,173)); p.put(f&(np.abs(m-.86)<.028)&(z>1.42)&(z<2.02),(168,171,173)); p.put(f&rr(m,z,3.16,3.30,2.66,2.94,.03),(150,154,157))
    p.weather(3.12,dirt=.8)
def loco():
    RED_=(176,40,40); ARM=(150,154,158); hull(SEC,lambda z:(L-nose(z)+.02,*D0),lambda z:(nose(z)-.02,*D0),paint,None,dx=.03); lid=O["lid"]; gr=O.get("under",GR); lo=tuple(int(c*.72) for c in gr)
    box(.52,L-.52,-1.47,1.47,.78,1.215,gr,.6,.03); [box(1.9+k*2.53,1.9+k*2.53+.22,s*1.462-.02,s*1.462+.02,.92,1.08,(28,29,30)) for k in range(7) for s in (-1,1)]
    for k in range(9): g=noise(np.array([k*1.7]),np.array([.3]),.5,7)[0]; [box(3.6+k*1.45,3.6+k*1.45+.35+.5*g,s*1.475-.004,s*1.475+.004,1.0,1.06,(190,192,192)) for s in (-1,1)]
    for X in (L/2-4.75,L/2+4.75): lbogie(X,3.0,frame=(62,61,59),beam=(.56,.84),y=1.10)
    under(L/2-2.55,L/2+2.55,.36,.80,1.30,(74,76,77),4)
    for e in (1,-1):
        at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k:box(min(at(a),at(b)),max(at(a),at(b)),*r,**k)
        bx(.30,.62,-1.36,1.36,.72,1.20,tuple(int(c*.86) for c in gr),.6,.05)
        for s in (-1,1): bx(.10,.34,s*.92-.37,s*.92+.37,.78,1.20,(52,53,54),.7,.07); bx(.0,.10,s*.92-.33,s*.92+.33,.84,1.14,(40,41,42),.6,.05); bx(.46,.56,s*1.40-.03,s*1.40+.03,.84,.98,(214,160,30)); rod((at(.34),s*.34,.86),(at(.26),s*.30,.46),.06,(24,24,26))
        hook(at(.10),e,1.0); rod((at(.30),-.24,.98),(at(.16),-.26,.60),.07,(190,40,36)); rod((at(.30),.24,.98),(at(.16),.26,.60),.07,(206,170,40)); pl=O.get("plough",(150,152,152))
        if pl[0]>200: [bx(.50,.62,a,b,.16,.42,pl,.5,.02) for a,b in ((-1.15,-.45),(-.22,.22),(.45,1.15))]; bx(.60,.95,-1.1,1.1,.36,.74,(38,39,40),.7)
        else: plough(at(.48),e,pl,tuple(int(c*.8) for c in pl),wt=1.18,wb=1.02,top=.62,bottom=.16,lean=.06,depth=.7,slope=.5)
        steps(at(2.52),1.30,(.34,.56,.76)); [prim("cyl",(at(1.75),s*.45,3.70),(.16,.16,.16),(178,180,180),.5) for s in (-1,1)]
    z0=3.60; box(3.55,L-3.55,-1.0,1.0,3.50,3.56,lid,.6); trap(7.55,L-7.55,1.12,3.50,3.68,lid,.10,.18,tuple(int(c*1.10) for c in lid)); [roofgrid(a,b,.86,(3.52,3.60),lid) for a,b in ((3.75,4.9),(5.05,6.2),(L-4.9,L-3.75),(L-6.2,L-5.05))]
    pantograph(3.95,-1,z0,WIRE,col=RED_,upper=ARM); pantograph(5.95,1,z0,None,col=RED_,upper=ARM); pantograph(L-5.95,-1,z0,None,col=RED_,upper=ARM); pantograph(L-4.0,1,z0,None,col=RED_,upper=ARM)
    busbar([(7.9,.18),(9.1,.18),(10.3,-.10),(11.3,-.10)],(150,104,70),(3.66,4.02)); [insulator(a,b,3.66,4.05,(120,60,50),.24) for a,b in ((8.3,-.5),(9.6,-.55),(10.8,.5))]; prim("box",(9.5,.55,3.80),(.9,.34,.22),(110,112,112),.5,bev=.03)
if __name__=="__main__": show(loco,L)

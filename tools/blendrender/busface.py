"""The faces and tails of the bus bodies. face(p, m, z, y, ay, g, o, G): g = the points that look forward; back(p, x, z, u, ay, g, o, G): x from the rear, u to the right as one stands behind it."""
from citybody import *
def lampbar(p,a,g,y,z,y0,z0,w,h): light(p,a,g,np.hypot((np.abs(y)-y0)/w,(z-z0)/h),1)
def plate(p,g,ay,z,z0=.48,w=.27,h=.055): p.put(g&(ay<w)&(np.abs(z-z0)<h),(206,208,206))
# ---------------------------------------------------------------- SOR NB (and the trolleybuses on it): after "Brno, Autotec 2008, SOR NB 18 III", "SOR NB 12 TransExpo 2016 (01)", "SOR NB 12 in Kielce - rear", "Ostrava - Flickr - Infodad (83)"
def stripe(p,q,y,o):
    """the stripe across the nose: one colour, or parts (from, to, colour) with y to the left of the bus"""
    f=o["fstripe"]
    if f: [p.put(q&(y>a)&(y<b),c) for a,b,c in ([(-2,2,f)] if isinstance(f[0],(int,float)) else f)]
def nb(p,m,z,y,ay,g,o,G):                                                     # off 3685 of Prague, 1326 and Brno 7013 (measure/sor_nb.py)
    body=o.get("body") or WT; black=o.get("mask") is None or sum(o["mask"])<150              # the panel under the windscreen: black, or in the colour of the nose
    f=(m<.66)&(z<2.68); p.put(f,body); zs=.947+.040*np.clip((1.27-ay)/.45,0,1); edge=(ay<1.268-.16*np.clip((z-2.32)/.25,0,1)**2)&(z<2.575+.03*(1-(ay/1.12)**2)); ws=f&edge&(z>(zs if black else 1.13)); p.put(ws,BLK,.3)
    p.glass(f&(ay<1.20-.14*np.clip((z-2.28)/.28,0,1)**2)&(z>1.23)&(z<2.52),False,(30,36,42)); dots(p,g,y,z,-.95,.95,2.24,2.50,o["led"],seed=3); p.put((m<1.25)&(z>2.575+.03*(1-(ay/1.12)**2)),o["roof"])
    low=f&(z<(zs if black else 1.13)); wedge=o["corner"] or (o["band"] or body) if black else o["corner"] or o["nose"]; p.put(low,wedge); p.put(low&(z<.765),o["chin"]); o["half"] and p.put(low&(y>.10),o["half"])
    t=np.interp(z,[.675,.701,.99],[.45,.60,.815]); mk=g&(ay<t)&(z>.675+.02*(ay/.60)**2)&(z<(1.0 if black else 1.02)); p.put(mk,BLK if black else o["nose"],.35); black or p.seam(mk&((ay>t-.03)|(z<.725)),.72); o["band"] and not black and p.put(g&(z>1.02)&(z<1.13)&(ay<1.25),o["band"])
    r_=mk&(ay<t-.06)&(z<.93)&(z>.74); black and p.put(r_&(np.abs(z-.86-.02)<.05),(44,47,51)); p.put(g&(ay<.085)&(np.abs(z-.80)<.035),(182,186,189)); stripe(p,g&(np.abs(z-.90)<.06),y,o)
    w=(m<.50)&(ay>.775)&(ay<1.21)&(z>.588)&(z<.768); p.put(w,(70,74,78),.25); p.put(w&(ay>.79)&(ay<1.195)&(z>.603)&(z<.753),(196,201,204),.2); light(p,1,w,np.hypot((ay-.98)*.9,z-.68),.078); tcorner(p,1,1,m,.68,.80,1.24,.11,near=.55)
    p.put(g&(np.hypot(ay-1.03,z-.468)<.037),(60,64,68)); p.put(g&(ay>.68)&(ay<.95)&(np.abs(z-.46)<.037),(176,181,185),.2); plate(p,g,ay,z,.455,.262,.06); p.put(g&(np.abs(y+.1-(z-1.2)*1.2)<.016)&(z<1.60)&(z>1.16),(12,12,13))
def nb_back(p,x,z,u,ay,g,o,G):                                                # off "SOR NB 12 in Kielce - rear" and Brno 7113
    f=x<.14; p.put(g|f,o["rpanel"]); fr=o["rframe"] if sum(o["rframe"])>150 else o["rpanel"]; p.put((x<.14)&(z>1.45),fr); p.put((x<.5)&(z>2.47),o["rtop"] if sum(o["rtop"])>150 else fr); win=g&rr(u,z,-1.10,1.10,1.675,2.43,.04); p.put(win,BLK,.35); p.glass(win&(u>-.45 if not G.EL else u>-9)&(ay<1.06)&(z>1.72)&(z<2.39),True); dots(p,g,u,z,.42,.86,1.99,2.30,o["led"],seed=8)
    G.EL or p.seam(win&(u>-.86)&(u<-.62)&(z>1.82)&(z<2.38)&(np.mod(z,.06)<.03),.3); [p.put((x<.36)&(np.abs(z-v)<.016)&(np.mod(u+9.55,.62)>.07)&((ay<1.06)|(ay>1.14)),tuple(int(c*.42) for c in fr)) for v in (1.60,1.53,1.455)]
    p.seam(g&(np.abs(ay-1.118)<.010)&(z>.66)&(z<1.37),.55); p.seam(g&(np.abs(z-1.366)<.010)&(ay<1.12),.55); p.seam(g&(ay<.42)&(z>.95)&(z<1.17)&((z>1.155)|(ay>.40-.25*np.clip((1.0-z)/.05,0,1))),.72); o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<1.665),o["half"])
    p.put((g|f)&(z<.655),o["rbump"]); o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<.655),o["half"]); p.seam((g|f)&(np.abs(z-.655)<.010),.6); lt=(x<.26)&(ay>1.135)&(ay<1.274)&(z>.67)&(z<1.325); p.put(lt,(206,208,210),.3); p.put(lt&(((z>1.0)&(z<1.165))|(z<.835)),(190,32,36),.3); p.seam(lt&(np.abs(np.mod(z-.67,.164)-.0)<.012),.5); light(p,-1,lt,np.hypot((ay-1.19)*.7,(z-1.08)*.8),.10,red=(214,40,34)); tcorner(p,-1,-1,x,1.08,.95,1.30,.14,near=.45)
    plate(p,g,ay,z,1.05,.265,.055); p.put((g|f)&(np.hypot(ay-1.09,z-2.53)<.062),(186,34,34))

# ---------------------------------------------------------------- Iveco Urbanway: after "Iveco Urbanway 18M Hybrid bus, Praha", "... back side, Praha", "Autobus IVECO", "IvecoUrbanwayJihlava"
def uw(p,m,z,y,ay,g,o,G):                                                     # off the front view of Iveco's sheet DTUR092020 and Zlín 680, Prague 5515 (measure/urbanway.py)
    f=m<.42; p.put(f&(z<2.74),o["nose"]); ws=(m<.36)&(z>1.126)&(z<2.713)&(ay<1.235-.05*np.clip((z-2.3)/.4,0,1)); o.get("pillar") and p.put(f&(z>1.126)&(z<2.80),o["pillar"]); p.put(ws,BLK,.3); p.glass(ws&(z>1.20)&(z<2.30)&(ay<1.205)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.98,.98,2.37,2.64,o["led"],seed=3); p.put(f&(z>2.713),o["cap"])
    p.put(f&(z<.50+.12*np.clip((ay-.6)/.6,0,1))&((ay>.64+.12*np.clip((z-.28)/.35,0,1)) if o.get("pods") else True),o["chin"]); o.get("podfoot") and p.put(f&(z<.42)&(ay>.64),o["podfoot"]); stripe(p,f&(np.abs(z-o.get("fz",.72))<.07),y,o); o["corner"] and p.put(f&(ay>.66)&(z>.58)&(z<1.10),o["corner"]); o["half"] and p.put(f&(y>.03)&(y<.90)&(z<1.126),o["half"])
    zc=.79+.336*(ay/1.24)**2; p.seam(f&(np.abs(z-zc)<.014)&(z<1.12),.72); o.get("crescent") and p.put(f&(z<zc+.01)&(z>zc-.17),o["crescent"]); zg=1.065-.19*(1-(ay/.84)**2); gr=g&(ay<.84)&(z>zg)&(z<1.065); p.put(gr,(150,154,158),.25); p.put(g&(ay<.33)&(z>.91)&(z<1.03)&(noise(y,z*0,.08,7)>.36),(54,57,61),.2)
    pod=(m<.42)&(ay<1.195)&(z>.655)&(z<1.04)&(ay>.80+.25*np.clip((z-.74)/.30,0,1)); p.put(pod,(150,155,159),.25); p.put(pod&(z<.74+.07)&(z>.68)&(ay>.83),(64,68,72),.25); p.put(pod&(z>.70)&(z<.79)&(ay>.85)&(ay<1.16),(196,201,204),.2); light(p,1,pod,np.hypot((ay-.93)*.8,z-.745),.075); tcorner(p,1,1,m,.76,.80,1.22,.11,near=.45)
    p.put(g&(np.hypot(ay-1.02,z-.47)<.05),(160,165,169)); p.put(g&(z<.54)&(ay<.72-.30*np.clip((z-.28)/.26,0,1)),(26,27,29),.5); plate(p,g,ay,z,.36,.265,.058); p.put(g&(np.abs(y+.55+(z-1.20)*1.9*-1)<.018)&(z<1.50)&(z>1.16),(12,12,13))
def uw_back(p,x,z,u,ay,g,o,G):                                                # off the rear views of the sheets and Prague 5518
    f=x<.16; p.put(g|f,o["rpanel"]); p.put((x<.45)&(z>2.79),o["rtop"]); w=1.07-.44*np.clip((2.10-z)/.27,0,1); fr=g&(z>1.83)&(z<2.79)&(ay<w); p.put(fr,(38,40,43),.35); p.put(fr&(z<2.16)&(z>1.90)&(ay<1.0-.42*np.clip((2.10-z)/.27,0,1)),o["rframe"] if o["rframe"]!=o["rpanel"] else (74,77,80),.3)
    o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<1.83+.33*np.clip((ay-.63)/.44,0,1)),o["half"]); p.glass(g&(z>2.20)&(z<2.764)&(ay<.625+.095*np.clip((z-2.2)/.56,0,1)),True); dots(p,g,u,z,.26,.60,2.38,2.66,o["led"],seed=8); p.put(g&(ay<.20)&(z>1.94)&(z<2.02)&(noise(u,z*0,.06,7)>.36),(150,154,158),.2)
    louvre(p,g&rr(u,z,.56,.97,1.00,1.74,.12),z,.075,tuple(int(c*.52) for c in o["rpanel"]),tuple(int(c*.80) for c in o["rpanel"])); p.put((g|f)&(z<.50),o["rbump"]); p.seam(g&(np.abs(z-.68)<.012)&(ay<.84),.70); p.seam((g|f)&(np.abs(z-.52)<.010)&(ay>.84),.72)
    c=np.interp(z,[.66,.78,.92,1.07,2.35],[.80,.92,1.01,1.05,1.05]); d=np.interp(z,[.66,.78,.92,1.07,1.25,1.32,2.35],[.92,1.06,1.15,1.20,1.22,1.16,1.14]); lt=(x<.22)&(ay>c)&(ay<d)&(z>.66)&(z<2.35); p.put(lt,(120,20,26),.3); p.put(lt&(z<1.25)&(ay>c+.05),(168,30,34),.25); light(p,-1,lt,np.hypot((ay-1.12)*.8,(z-1.05)*.6),.12,red=(214,40,34)); tcorner(p,-1,-1,x,1.05,.92,1.26,.15,near=.45); plate(p,g,ay,z,.60,.265,.06)
# ---------------------------------------------------------------- Irisbus Citelis: after "Brno, Autotec, Škoda 25Tr", "Skoda 25TrBT 026", "Plzeň Škoda 25Tr trolleybus 523", "Trollpol08"
def poly(u,z,P):
    """the points within a polygon"""
    o=np.zeros(u.shape,bool)
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]): o^=((y0>z)!=(y1>z))&(u<(x1-x0)*(z-y0)/((y1-y0) or 1e-9)+x0)
    return o
def cit(p,m,z,y,ay,g,o,G):                                                    # off "Předváděcí Citelis 12M", "Hradec Králové, městský autobus Citelis" (measure/citelis.py)
    f=(m<.525)|(m<.62)&~p.flank; p.put(f&(z<2.74),o["nose"]); ws=(m<.58)&(z>1.135)&(z<2.715)&(ay<1.215-.08*np.clip((z-1.9)/.8,0,1)**2); p.put(ws,BLK,.3); p.glass(ws&(z>1.20)&(z<2.40)&(ay<1.16)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.84,.84,2.44,2.64,o["led"],seed=3); p.put((m<1.2)&(z>2.72),o["cap"])
    p.put(f&(z<.757),o["chin"]); o.get("chinfoot") and p.put(f&(z<.56),o["chinfoot"]); stripe(p,f&(np.abs(z-.80)<.06),y,o); o["corner"] and p.put(f&(ay>.70)&(z>.58)&(z<1.10),o["corner"]); o["half"] and p.put(f&(y>.03)&(y<.92)&(z<1.135),o["half"]); p.put(f&(np.abs(z-.757)<.013)&(ay<.80),(48,51,55))
    pod=(m<.52)&poly(ay,z,[(1.27,1.09),(1.0,1.078),(.69,.675),(.72,.655),(.98,.655),(1.27,.74)]); p.put(pod,(104,109,113),.25); p.put((m<.52)&poly(ay,z,[(1.24,1.065),(1.01,1.055),(.735,.69),(.97,.678),(1.24,.76)]),(192,197,201),.2); [p.put(pod&(np.hypot(ay-a,z-b)<r),(126,132,138)) for a,b,r in ((1.04,.81,.062),(.86,.755,.055))]; p.put(pod&(np.hypot(ay-1.08,z-.96)<.05),(206,140,60))
    light(p,1,pod,np.hypot(ay-.95,z-.78),.10); tcorner(p,1,1,m,.82,.82,1.24,.12,near=.52); p.put(g&(np.hypot(y,z-.69)<.062),(186,190,194),.2); p.put(g&(np.hypot(ay-.955,z-.43)<.05),(164,168,172)); plate(p,g,ay,z,.435,.27,.058); p.put(g&(np.abs(y-.06+(z-1.20)*1.6)<.016)&(z<1.55)&(z>1.15),(12,12,13))
def cit_back(p,x,z,u,ay,g,o,G):                                                # off the two tails of 2006 and of the Plzeň bus
    f=x<.34; p.put((x<.62)&(ay>.55)|(x<.985)&p.flank&(z>.79)|g|f,o["rpanel"]); p.put((x<.9)&(z>1.95+.52*np.clip(.98-x,0,.5))&(p.flank|f|g),o["rframe"]); p.put((x<.9)&(z>2.79),o["rtop"]); p.put(p.flank&(x<.985)&(x>.48)&(np.abs(z-np.interp(x,[.52,.985],[2.19,1.95]))<.016),(38,40,43))
    o.get("tailtop") and p.put((x<.98)&(z>1.30+.34*np.clip(.80-x,0,.7)),o["tailtop"]); o.get("tailside") and p.put((x<.98)&(z>.955)&((ay>.915)|p.flank)&(p.flank|f|g|(x<.62)),o["tailside"])
    win=(x<.36)&(ay<.975)&(z>2.076)&(z<2.785); p.put(win,BLK,.35); p.glass(win&(ay<.89)&(z>2.19)&(z<2.765),True); dots(p,g,u,z,.30,.84,2.36,2.60,o["led"],seed=8); p.put((x<.3)&(ay<.93)&(z>1.985)&(z<2.076),(26,27,29),.4); o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<1.98),o["half"])
    p.seam(g&(ay<.92)&(np.abs(z-1.146)<.011),.60); p.seam(g&(np.abs(ay-.915)<.011)&(z>1.146)&(z<1.98),.60); [p.put(g&(u>.20)&(u<.866)&(z>a)&(z<b),(40,42,45)) for a,b in ((1.908,1.968),(1.809,1.868))]; [p.put(g&(np.abs(ay-.34)<.085)&(np.abs(z-1.06)<.018),(34,36,39))]
    p.put((x<.62)&(z<.747),o["rbump"]); o.get("chinfoot") and p.put((x<.62)&(z<.56),o["chinfoot"]); p.seam((x<.9)&(np.abs(z-.955)<.011),.58); p.seam((g|f)&(np.abs(z-.747)<.010),.6)
    for a,c,d in ((.915,(214,110,44),(196,36,38)),(.714,(196,36,38),(196,36,38)),(.513,(196,36,38),(206,208,210))): p.put(g&(np.hypot(ay-a,z-.85)<.064)&(u<0),c,.2); p.put(g&(np.hypot(ay-a,z-.85)<.064)&(u>0),d,.2)
    light(p,-1,g|f,np.hypot(ay-.80,z-.85),.10,red=(214,40,34)); tcorner(p,-1,-1,x,.85,.80,1.24,.15,near=.50); plate(p,g,ay,z,.835,.27,.057); p.put(g&(np.abs(ay-.935)<.055)&(np.abs(z-.60)<.030),(170,36,36))
# ---------------------------------------------------------------- Iveco Streetway: after "Iveco Streetway 12M", "Předváděcí vůz Iveco Streetway 12M v Pardubicích", "Iveco Streetway 12M v Obstavná plocha Letňany", "5127 linka 167" (the rear)
def sw(p,m,z,y,ay,g,o,G):                                                     # off "Předváděcí vůz Iveco Streetway 12M v Pardubicich" and Prague 4157 (measure/streetway.py): a slender black band with three lamps on each side under a broad light panel
    f=(m<.42)|(m<.60)&~p.flank; p.put(f&(z<2.80),o["nose"]); lo=.905+.065*(ay/1.25)**2; scr=(m<.36)&(z>lo)&(z<2.80)&(ay<1.245-.05*np.clip((z-2.4)/.4,0,1)); p.put(scr,BLK,.3); p.glass(scr&(z>1.12)&(z<2.37)&(ay<1.19)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.82,.82,2.44,2.70,o["led"],seed=3); p.put((m<1.2)&(z>2.80),o["cap"])
    t=np.clip((ay-.655)/.62,0,1); a,b=.495+.265*t**1.3,.588+.255*t; bd=(m<.50)&(z>a)&(z<b)&(ay<1.27); o["half"] and p.put(f&(y>.03)&(y<.92)&(z<lo),o["half"]); p.put(f&(z<.46),o["chin"]); stripe(p,f&(np.abs(z-.66)<.05)&(ay<.9),y,o); p.put(bd,(18,20,22),.3)
    [p.put(bd&(np.hypot(ay-q,z-h)<.048),(196,202,206),.2) for q,h in ((.80,.60),(.96,.655),(1.12,.715))]; light(p,1,bd,np.hypot((ay-.88)*.8,z-.625),.085); tcorner(p,1,1,m,.68,.80,1.24,.11,near=.48); p.put(g&(ay<.34)&(np.abs(z-.72)<.045)&(noise(y,z*0,.075,7)>.38),(70,74,78),.2)
    p.put((m<.5)&(np.hypot(ay-.95,z-.385)<.045),(176,181,184)); plate(p,g,ay,z,.375,.26,.06); p.put(g&(np.abs(y-.25-(z-1.0)*1.9)<.016)&(z<1.30)&(z>.98),(12,12,13))
def sw_back(p,x,z,u,ay,g,o,G):                                                 # off "5127 linka 167" and the brochure: black with a louvre from the tower down to the lid, tall lamps at the corners
    f=x<.20; p.put(f,o["rpanel"]); p.put((x<.5)&(z>2.86),o["rtop"]); fr=g&rr(u,z,-1.12,1.12,1.52,2.88,.10); p.put(fr,BLK,.35); p.glass(g&rr(u,z,-.16,1.02,1.70,2.46,.06),True); louvre(p,g&(u>-1.02)&(u<-.24)&(z>1.66)&(z<2.60),z,.09,(14,15,17),(50,54,58)); dots(p,g,u,z,.30,.90,2.52,2.76,o["led"],seed=8)
    o.get("rear_band") and p.put(g&(np.abs(z-1.42)<.06)&(ay<1.0),o["rear_band"]); o["half"] and p.put(f&(u<.10)&(u>-.84)&(z<1.52),o["half"]); p.put(f&(z<.60),o["rbump"]); p.put(g&(np.abs(z-.60)<.012),(40,42,45)); p.seam(g&(np.abs(ay-.98)<.010)&(z>.60)&(z<1.52),.62)
    lt=(x<.22)&(ay>1.04)&(ay<1.24)&(z>.84)&(z<1.43); p.put(lt,(150,28,28),.3); p.put(lt&(np.abs(z-1.0)<.05),(206,208,210),.2); light(p,-1,lt,np.hypot(ay-1.13,(z-1.16)*.7),.12,red=(214,40,34)); tcorner(p,-1,-1,x,1.16,.95,1.28,.15,near=.45); plate(p,g,ay,z,.80,.27,.06); p.put(g&(np.hypot(ay-1.02,z-2.80)<.045),(190,36,34))
# ---------------------------------------------------------------- SOR EBN with the face of 2012: after "SOR EBN 11 (1) Travelarz", "SOR bus EBN 11, Spielvogel 2014", "SOR EBN 9.5 (401)", "Hranice, zastávka Masarykovo nám." (the rear)
def ebn(p,m,z,y,ay,g,o,G):                                                    # off 403 of Hradec Králové and Prague 4001 (measure/sor_ebn.py): a black field from the silver line up, a light smile with SOR's sign in it
    f=(m<.50)|(m<1.0)&~p.flank; p.put(f&(z<2.50),o["nose"]); zl=.545+.165*(ay/1.22)**2; blk=f&(z>zl+.09)&(z<2.49)&(ay<1.20-.11*np.clip((z-1.0)/1.5,0,1)); p.put(blk,BLK,.3); p.glass(blk&(z>1.16)&(z<2.05)&(ay<1.06)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.86,.86,2.10,2.36,o["led"],seed=3)
    p.put((m<1.5)&(z>2.50),o["cap"]); p.put(f&(z<zl),o["chin"]); p.put(f&(z>=zl)&(z<zl+.09),o.get("line") or SILVER,.25); o["sill"] and p.put(blk&(z>1.0)&(z<1.12)&(ay<1.10),o["sill"]); q=(ay/.75)**2; p.put(g&(ay<.75)&(z>.74+.184*q)&(z<.89+.035*q),o.get("smile") or SILVER,.25); p.put(g&(ay<.13)&(np.abs(z-.875)<.055),(206,210,213),.2)
    o["half"] and p.put(f&(y>.03)&(y<.92)&(z<zl),o["half"]); [p.put((m<.5)&(np.hypot(ay-a,z-.515)<.056),(206,212,216),.2) for a in (.87,1.01)]; light(p,1,g|(m<.5),np.hypot((ay-.95)*.8,z-.515),.085); tcorner(p,1,1,m,.53,.80,1.22,.10,near=.45); p.put(g&(np.hypot(ay-.975,z-.36)<.045),(164,168,172)); plate(p,g,ay,z,.38,.27,.06); p.put(g&(np.abs(y-.10+(z-1.05)*1.5)<.016)&(z<1.42)&(z>1.0),(12,12,13))
def ebn_back(p,x,z,u,ay,g,o,G):                                                # off 633 of Hranice: a dark lid in a grey rim, round lamps down the corners, the grille of the batteries high in the side walls
    f=x<.16; p.put(g|f,o["rpanel"]); p.put(f&(z>1.70),o["rframe"] if sum(o["rframe"])>150 else o["rpanel"]); p.put((x<.5)&(z>2.50),o["rtop"] if sum(o["rtop"])>150 else o["roof"]); p.put((g|f)&(z<.70),o["rbump"]); o["half"] and p.put((g|f)&(u<.10)&(u>-.84),o["half"])
    w=np.interp(z,[.72,.80,1.08,2.37],[.62,.84,1.08,1.15]); p.put(g&(z>.70)&(z<2.39)&(ay<w+.03),(128,133,137),.3); lid=g&(z>.735)&(z<2.36)&(ay<w-.015); p.put(lid,BLK,.3); p.glass(lid&(z>1.45)&(z<2.28)&(ay<.95),True); dots(p,g,u,z,.44,.90,1.98,2.26,o["led"],seed=8)
    for q,c in ((1.27,(206,126,44)),(1.11,(196,36,38)),(.64,(206,208,210)),(.51,(196,36,38))): p.put((x<.24)&(np.hypot(ay-1.17,z-q)<.055),c,.2)
    light(p,-1,g|(x<.24),np.hypot(ay-1.13,z-1.11),.10,red=(214,40,34)); tcorner(p,-1,-1,x,1.11,.95,1.28,.13,near=.45); p.put((x<.3)&(np.hypot(ay-1.08,z-2.50)<.055),(186,34,34)); plate(p,g,ay,z,.52,.27,.06)
    v=p.flank&(x>.75)&(x<1.21)&(z>1.95)&(z<2.25); p.put(v,(18,19,21),.5); p.put(v&(np.mod(z,.075)<.03),(62,66,70),.5)
# ---------------------------------------------------------------- Temsa Avenue Electron: Škoda E'City 36BB and 36Tr
def tm(p,m,z,y,ay,g,o,G):                                                     # off Prague 509 (1) and Ostrava 3758 (measure/skoda_36tr.py): the black of the screen ends in a V over the emblem, slanting black lamps, the front of the roof cover
    f=(m<.42)|(m<.62)&~p.flank; p.put(f&(z<2.84),o["nose"]); v=np.interp(ay,[0,.16,1.02,1.16],[.70,.735,.935,1.0]); scr=f&(z>v)&(z<2.83); p.put(scr,BLK,.3); p.glass(scr&(z>1.07)&(z<2.28)&(ay<1.19)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.84,.84,2.38,2.62,o["led"],seed=3); p.put((m<.95)&(z>2.86),o["cap"])
    o["half"] and p.put(f&(y>.03)&(y<1.0)&(z<v),o["half"]); p.put(f&(z<.33),o["chin"]); o.get("chinz") and p.put(f&(z<o["chinz"]),o["chin"]); lens=f&(ay<.62)&(z>.475+.13*(ay/.62)**2)&(z<.64+.03*(ay/.62)**2); o["fstripe"] and p.put(lens,o["fstripe"] if not isinstance(o["fstripe"],list) else SILVER)
    pod=(m<.55)&poly(ay,z,[(.585,.625),(.80,.55),(1.06,.64),(1.26,.84),(1.02,.79)]); p.put(pod,(20,22,25),.3); [p.put(pod&(np.hypot(ay-a,z-b)<.050),(200,206,210),.2) for a,b in ((.965,.70),(.82,.64),(1.09,.765))]; light(p,1,pod,np.hypot((ay-.92)*.8,z-.685),.085); tcorner(p,1,1,m,.72,.80,1.24,.11,near=.48)
    p.put((m<.5)&(np.hypot(ay-1.08,z-.42)<.045),(200,205,208)); plate(p,g,ay,z,.355,.28,.06); p.put(g&(np.hypot(y,z-.755)<.075),(150,155,159),.2); p.put(g&(np.abs(y+.10-(z-.98)*2.0)<.016)&(z<1.28)&(z>.98),(12,12,13))
def tm_back(p,x,z,u,ay,g,o,G):                                                 # off 509 (7): the window black up to the roof, a hexagon in the colour of the body, black below it with the lamps, the bumper
    f=x<.24; p.put((x<.45)&(z<2.88),BLK,.35); p.put((x<.20)&(z>2.66),o["rtop"]); hx=f&poly(ay,z,[(1.30,1.95),(.79,1.61),(-.1,1.61),(-.1,.705),(.578,.705),(1.30,1.37)]); p.put(hx,o["rpanel"]); o["half"] and p.put(hx&(u<.10)&(u>-.84),o["half"]); p.glass(g&(ay<1.02)&(z>1.86)&(z<2.52),True); dots(p,g,u,z,.26,.62,2.18,2.46,o["led"],seed=8)
    [p.put(g&(np.hypot(ay-.96,z-2.50)<.045),(186,36,34),.2)]; bm=f&(z<np.interp(ay,[0,.45,1.05,1.3],[.655,.62,.53,.53])); p.put(bm,o["rbump"]); lt=(x<.22)&(ay>.46)&(ay<1.06)&(np.abs(z-.665+.14*(ay-.46))<.050); p.put(lt,(190,195,199),.25); p.put(lt&(ay<.80),(196,36,38),.2); light(p,-1,g,np.hypot((ay-.72)*.8,z-.63),.085,red=(214,40,34)); tcorner(p,-1,-1,x,.62,.80,1.28,.12,near=.45)
    p.put((x<.2)&(np.hypot(ay-1.03,z-.47)<.045),(150,30,34)); plate(p,g,ay,z,.97,.27,.06)
# ---------------------------------------------------------------- Solaris Urbino III, Trollino, Škoda 26Tr - 28Tr: after "85th anniversary of trolleybuses in Sofia - Škoda 27Tr Solaris III", "Bus SolarisUrbino15 Plzen.501", "Škoda 26Tr Solaris III - Stara Zagora 1047" (the rear)
SILVER=(168,173,177)
def sol3(p,m,z,y,ay,g,o,G):                                                   # off the front view of the catalogue "Trollino" and 3721 (measure/solaris3.py): the foot of the screen slants, 1.01 m on the door side, 1.22 on the driver's
    f=(m<.478)|(m<.60)&~p.flank; p.put(f&(z<2.82),o["nose"]); lo=np.interp(y,[-.68,-.468,-.274,-.08,.115,.70],[1.007,1.098,1.147,1.176,1.205,1.224]); p.put((m<.478)&(z>=lo)&(z<2.82),BLK,.3); scr=(m<.56)&(z>=lo)&(z<2.80)&(ay<1.27-.10*np.clip((z-2.5)/.3,0,1)); p.put(scr,BLK,.3); p.glass(scr&(z>lo+.07)&(z<2.32)&(ay<1.18)&(p.nx>.2),False,(30,36,42)); p.put(scr&(z<lo+.14)&(ay<1.0),(16,17,19),.4)
    o.get("horn") and p.put(scr&(z>2.34)&(ay>1.02-.09*np.clip((z-2.34)/.4,0,1)),o["horn"]); dots(p,g,y,z,-.88,.88,2.40,2.66,o["led"],seed=3); p.put((m<1.0)&(z>2.80),o["cap"]); o["half"] and p.put(f&(y>.03)&(y<.92)&(z<lo),o["half"]); o["corner"] and p.put(f&(ay>1.02)&(z>.83)&(z<lo),o["corner"])
    t=np.clip((ay-.62)/.65,0,1); a,b=.60+.06*t,.72+.106*t; p.put(f&(z<a),o["chin"]); o["fstripe"] and stripe(p,f&(z>=b-.01)&(z<b+.085)&(ay<1.0),y,o); p.put((m<.50)&(z>=a)&(z<b),SILVER,.25); o.get("podcol") and p.put((m<.50)&(z>=a)&(z<b)&(ay>.62),o["podcol"],.25); [p.put(g&(np.hypot(ay-q,z-(a+b)/2)<r),(112,118,123) if not o.get("podcol") else (188,194,198),.2) for q,r in ((.73,.048),(.86,.052),(1.01,.055),(1.14,.036))]
    light(p,1,g,np.hypot((ay-.98)*.9,z-.69),.085); tcorner(p,1,1,m,.73,.80,1.24,.10,near=.48); p.put(g&(ay<.20)&(np.abs(z-.66)<.022)&(noise(y,z*0,.05,7)>.4),(70,74,78)); plate(p,g,ay,z,.43,.27,.058); p.put(g&(np.abs(y-.25-(z-1.28)*1.9)<.016)&(z<1.52)&(z>1.24),(12,12,13))
def sol3_back(p,x,z,u,ay,g,o,G):                                               # off 3721 (03), (04), (05)
    f=x<.20; p.put(f,o["rframe"]); p.put((x<.5)&(z>2.80),o["rtop"]); win=(x<.14)&(ay<1.205-.05*np.clip((z-2.5)/.24,0,1)**2)&(z>1.374)&(z<2.745); p.put(win,BLK,.35); p.glass(win&(ay<1.06)&(z>1.44)&(z<2.34),True); dots(p,g,u,z,-.26,.26,2.40,2.62,o["led"],seed=8); [p.put(g&(np.hypot(ay-1.06,z-q)<.055),(206,40,34) if q>2.5 else (198,120,50),.2) for q in (2.62,2.45)]
    w=(x<.16)&(ay<1.215); t=np.clip((ay-.55)/.6,0,1); p.put(w&(z>.80)&(z<1.374),o["rpanel"]); o["half"] and p.put(w&(u<.10)&(u>-.84)&(z<1.374),o["half"]); p.put(w&(z>.70)&(z<.80+.07*t),o.get("rstripe") or SILVER,.25); p.put(f&(z<.69),o["rbump"]); p.seam(g&(np.abs(z-.69)<.010),.6)
    if G.EL: [p.put(g&(u>a)&(u<b)&(z>c)&(z<d),(24,26,29)) for a,b,c,d in ((-.25,.12,1.10,1.24),(.65,1.07,1.10,1.24),(-.25,.12,.94,1.08),(.29,1.07,.93,1.08))]
    elif getattr(G,"tower",False): louvre(p,g&(ay<.60)&(z>.94)&(z<1.28),z,.085,tuple(int(c*.50) for c in o["rpanel"]),tuple(int(c*.82) for c in o["rpanel"]))
    [p.put(g&(np.hypot(ay-q,z-.78)<.050),c,.2) for q,c in ((.72,(206,208,210)),(.83,(206,126,44)),(.94,(196,36,38)),(1.11,(196,36,38)))]; light(p,-1,g,np.hypot(ay-1.05,z-.78),.095,red=(214,40,34)); tcorner(p,-1,-1,x,.80,.90,1.28,.12,near=.45); plate(p,g,ay,z,.53,.27,.058)
# ---------------------------------------------------------------- Solaris Urbino IV: after "Solaris Urbino 12 IV CNG, linka 1, DP České Budějovice", "RadniceBusJihlava", "MHD Jihlava, autobus"
def sol4(p,m,z,y,ay,g,o,G):                                                   # off the front view of Solaris's catalogue of 2020 and Plzeň 592: the black field under the screen ends in a slanting line, .83 m on the door side, 1.04 on the driver's
    f=(m<.395)|(m<.62)&~p.flank; lo=np.interp(y,[-.84,1.26],[.83,1.037]); gl=np.interp(y,[-1.19,1.19],[1.065,1.25]); p.put(f&(z<lo),o["nose"]); scr=(m<.58)&(z>=lo)&(z<2.83)&(ay<1.275-.20*np.clip((z-2.35)/.47,0,1)); p.put(scr,BLK,.3); p.glass(scr&(z>gl)&(z<2.34)&(ay<1.19)&(p.nx>.2),False,(30,36,42)); dots(p,g,y,z,-.92,.92,2.49,2.76,o["led"],seed=3); p.put((m<1.3)&(z>2.83),o["cap"])
    o["half"] and p.put(f&(y>.03)&(y<.92)&(z<lo),o["half"]); o["fstripe"] and stripe(p,f&(np.abs(z-.66)<.05)&(ay<.62),y,o); o["corner"] and p.put(f&(ay>1.0)&(z>.72)&(z<lo),o["corner"]); p.put(f&(z<.535),o["chin"]); o["chin2"] and p.put(f&(z<.535)&(ay<.62),o["chin2"])
    t=(ay-.60)/.64; pod=(m<.52)&(ay>.60)&(ay<1.245)&(z>.47+.085*t)&(z<.565+.135*t); p.put(pod,(18,19,21),.3); [p.put(pod&(np.hypot(ay-a,z-b)<.052),(190,196,200),.2) for a,b in ((1.087,.614),(.90,.59))]; light(p,1,pod,np.hypot((ay-.99)*.8,z-.60),.085); tcorner(p,1,1,m,.62,.80,1.24,.11,near=.5); p.put(f&(ay<.62)&(z>.51)&(z<.56),(22,24,27),.3)
    p.put((m<.5)&(ay>.72)&(ay<1.18)&(z>.36)&(z<.46),(34,37,40),.3); p.put(g&(np.hypot(ay-1.0,z-.43)<.045),(176,181,184)); plate(p,g,ay,z,.42,.28,.07); p.put(g&((y/.20)**2+((z-.755)/.06)**2<1),(150,155,159),.2); p.put(g&(np.abs(y+.30-(z-.98)*2.4)<.016)&(z<1.24)&(z>.96),(12,12,13))
def sol4_back(p,x,z,u,ay,g,o,G):                                               # off the rear view of the same catalogue and Plzeň 598
    f=x<.20; p.put(f,o["rpanel"]); p.put((x<.22)&(z>1.37)&(z<2.74),BLK,.35); p.put((x<.5)&(z>2.73),o["rtop"]); zc=np.interp(ay,[0,.74,1.25],[1.63,1.63,1.37]); up=f&(z>zc)&(z<2.72)&(ay<1.245); p.put(up,BLK,.35); p.glass(g&(u>-.10)&(u<1.13)&(z>1.74)&(z<2.24),True); dots(p,g,u,z,.30,.94,2.32,2.58,o["led"],seed=8); [p.put(g&(ay>.84)&(ay<1.10)&(np.abs(z-2.62)<.028),(186,36,34),.2)]
    low=f&(z<=zc); p.put(low,o["rpanel"]); o["half"] and p.put(low&(u<.10)&(u>-.84),o["half"]); p.seam(f&(np.abs(z-zc)<.016),.55); p.put(f&(z<.655),o["rbump"]); p.seam(g&(np.abs(z-.41)<.012),.6)
    bx=(x<.18)&(ay>.64)&(ay<1.22)&(z>.652)&(z<.77); p.put(bx,(22,24,27),.3); [p.put(bx&(np.hypot(ay-q,z-.708)<.050),c,.2) for q,c in ((.71,(206,208,210)),(.85,(206,126,44)),(.98,(196,36,38)),(1.115,(196,36,38)))]; light(p,-1,g,np.hypot(ay-1.05,z-.71),.095,red=(214,40,34)); tcorner(p,-1,-1,x,.72,.90,1.28,.12,near=.45)
    p.put(g&(ay>.81)&(ay<1.15)&(np.abs(z-.53)<.028),(30,32,35)); plate(p,g,ay,z,.578,.27,.06); p.put(g&((u/.17)**2+((z-1.03)/.05)**2<1),(150,155,159),.2)
# ---------------------------------------------------------------- Iveco Crossway since 2013: after "Iveco Crossway LE Line 12M, Arriva autobusy, Všechovice, fotka 1-6", "Iveco Crossway LE LINE 12M 907 DSZO"
def cw(p,m,z,y,ay,g,o,G):                                                     # every number off the six pictures of 2TF 5303 (measure/crossway_le_line.py)
    zr=z; z=np.interp(z,HIZ,LEZ) if G.HF else z; h=0; q=np.clip((z-2.62-h)/.30,0,1); e=.30+.07*np.clip((z-1.25)/1.6,0,1); p.put((m<e+.10)&(z<2.96+h)&(z>1.0),o["nose"]); p.put((m<.46)&(zr<level(G,m)),o["nose"]); lo=1.22+.05*(ay/1.28)**4; ws=(m<e)&(z>lo)&(z<2.91+h)&(ay<1.31-.03*np.clip((z-1.25)/1.4,0,1)-.24*q**2.2)
    p.put(ws,BLK,.3); p.glass(ws&(z>lo+.05)&(z<2.44+h)&(p.nx>.12),False,(30,36,42)); dots(p,g,y,z,-.93,.90,2.49+h,2.73+h,o["led"],seed=3); p.put((m<1.2)&(z>2.95+h),o["cap"]); p.put(ws&(np.abs(y+.60+(z-1.32)*1.9*np.sign(-1))<.02)&(z<1.52)&(z>1.24),(12,12,13))
    f=m<.46; o["half"] and p.put(f&(y>0)&(y<.90)&(z<lo),o["half"]); p.put(f&(z<(np.where(ay<.86,.545+.19*(ay/.87)**2.2,.735+.30*np.clip((ay-.86)/.40,0,1)) if o.get("undercrease") else o.get("chinz",.50))),o["chin"]); o["half"] and p.put(f&(y>0)&(y<.90)&(z<.55),o["half"]); stripe(p,f&(np.abs(z-1.02)<.07),y,o)
    zb=.545+.19*(ay/.87)**2.2; p.put(g&(ay<.88)&(z>zb)&(z<.715+.02*(ay/.87)**2),(128,133,137),.25); p.put(g&(ay<.325)&(np.abs(z-.66)<.05)&(noise(y,z*0,.08,7)>.34),(212,215,218),.2); zc=.735+.30*np.clip((ay-.86)/.40,0,1); p.seam((m<.5)&(ay>.86)&(np.abs(z-zc)<.014),.72)
    tri=(m<.34)&(ay>.80)&(ay<1.225)&(z>.70)&(z<.70+.19*(ay-.80)/.42); p.put(tri,(150,155,159),.25); pod=(m<.34)&(ay>.84)&(ay<1.19)&(z>.525)&(z<.685); p.put(pod,(70,74,78),.25); p.put(pod&(ay>.87)&(ay<1.165)&(z>.55)&(z<.665),(188,193,197),.2); light(p,1,pod,np.hypot((ay-1.0)*.8,z-.605),.075); tcorner(p,1,1,m,.70 if G.HF else .61,.84,1.24,.11,near=.45)
    p.put(g&(np.hypot(ay-1.06,z-.44)<.045),(160,165,169)); plate(p,g,ay,z,.43,.265,.06)
def cw_ears(col,up=0):
    """measured: the left mirror hangs at the corner pillar, the right one in front of the screen on an arm from the roof edge"""
    def f(at):
        box(at(.57),at(.35),1.33,1.50,2.08+up,2.50+up,col,.45,.05); box(at(.62),at(.40),1.24,1.42,2.50+up,2.64+up,(26,27,29),.5,.03); box(at(-.14),at(-.32),-1.49,-1.27,2.08+up,2.62+up,col,.45,.05)
        rod((at(.55),-1.20,2.55+up),(at(-.10),-1.34,2.70+up),.055,(26,27,29)); rod((at(-.10),-1.34,2.70+up),(at(-.22),-1.38,2.62+up),.06,(26,27,29))
    return f
def cw_back(p,x,z,u,ay,g,o,G):
    h=(G.EDGE-2.88)*(z>1.7); Z=z-h; f=x<.27; p.put(f,o["rpanel"]); p.put((x<.27)&(Z>2.93),o["rtop"]); w=np.interp(Z,[2.12,2.17,2.31,2.6,2.85,2.90],[.84,.94,1.03,1.085,1.10,1.06]); win=g&(Z>2.125)&(Z<2.895)&(ay<w); o["half"] and p.put(f&(u<0)&(u>-.96)&(Z<2.05),o["half"]); p.put(win,BLK,.35); p.glass(win&(Z>2.17)&(Z<2.85)&(ay<w-.05),True); dots(p,g,u,Z,.30,.78,2.50,2.74,o["led"],seed=8)
    p.seam(g&(np.abs(Z-2.04+.03*(ay/.9)**2)<.016)&(ay<.96),.72); p.seam(g&(Z>1.88)&(Z<1.96)&(ay<1.08),.80); p.seam(f&(np.abs(z-1.72)<.012)&(ay>1.12),.70); p.put(g&(z<o.get("rbumpz",.50)),o["rbump"]); p.seam(g&(np.abs(z-.655)<.014),.66)
    a=np.interp(z,[.66,.78,.92,1.05,1.25,1.43],[.84,.97,1.05,1.09,1.11,1.10]); b=np.interp(z,[.66,.78,.99,1.2,1.43],[.89,1.07,1.22,1.27,1.17]); lt=(x<.27)&(ay>a)&(ay<b)&(z>.66)&(z<1.43); p.put(lt,(92,20,24),.3); p.put(lt&(ay>a+.045)&(ay<b-.03),(158,28,32),.25); light(p,-1,lt,np.hypot((ay-1.16)*.8,(z-1.10)*.6),.115,red=(214,40,34)); tcorner(p,-1,-1,x,1.10,.95,1.28,.15,near=.45)
    p.put(g&(np.hypot(ay-.91,(Z-2.915)*1.7)<.10),(150,34,38),.2); plate(p,g,ay,z,.775,.28,.065)
# ---------------------------------------------------------------- Crossway since 2024: after "Iveco Bus Crossway Line 13 GNV (2024) - BreizhGo 01"; its rear is that of 2013
def cw24(p,m,z,y,ay,g,o,G):                                                    # off the show bus in Brussels, Kroměříž 7Z7 0104, Vyškov 3BK 3318 (measure/crossway_2024.py)
    zr=z; z=np.interp(z,HIZ,LEZ) if G.HF else z; f=m<.56; p.put(f&(z<2.98),o["nose"]); lo=np.interp(ay,[0,.57,1.26],[.918,.918,1.05]); ws=(m<.46)&(z>lo)&(z<2.885+.02*(1-(ay/1.2)**2))&(ay<1.27-.10*np.clip((z-2.62)/.27,0,1)**2); p.put(ws,BLK,.3)
    p.glass(ws&(z>1.29)&(z<2.38)&(ay<1.20)&(p.nx>.12),False,(30,36,42)); dots(p,g,y,z,-.82,.82,2.42,2.66,o["led"],seed=3); p.put((m<1.2)&(z>2.92),o["cap"] if sum(o["cap"])>120 else o["roof"]); p.seam(g&(np.abs(z-1.20)<.008)&(ay<1.1),1.9); p.seam(g&(np.abs(z-1.02-.05*(ay/1.2)**2)<.010)&(ay<1.15),1.8)
    o["sill"] and p.put(f&(z<lo)&(z>lo-.10),o["sill"]); o["half"] and p.put(f&(y>.03)&(y<.92)&(z<lo),o["half"]); k=np.interp(ay,[0,.60,.66,1.0,1.24],[.50,.50,.43,.55,.72]); p.put(f&(z<k),o["chin"]); stripe(p,f&(np.abs(z-.80)<.06),y,o)
    p.put(g&(ay<.60)&(z>.507)&(z<.577),(20,22,25),.3); p.put(g&(ay<.36)&(z>.655)&(z<.765)&(noise(y,z*0,.085,7)>.36)&((np.abs(z-.71)>.03)|(noise(y,z*0,.04,3)>.5)),(74,78,82),.2)
    a=(ay-.60)/.625; pod=(m<.46)&(ay>.60)&(ay<1.225)&(z>.432+.27*a**1.2)&(z<.612+.165*a); p.put(pod,(24,26,29),.3); p.put(pod&(z>.49+.22*a)&(ay<1.13)&(ay>.66),(188,194,199),.2); light(p,1,pod,np.hypot((ay-.86)*.8,z-.60),.085); tcorner(p,1,1,m,.66,.76,1.22,.13,near=.48)
    plate(p,g,ay,z,.42,.252,.061); p.put(g&(np.abs(y-.05+(z-1.22)*1.5)<.016)&(z<1.60)&(z>1.10),(12,12,13))
def cw24_ears(col,up=0):
    """long arms from the corners of the roof, the mirrors hang far before the screen"""
    def f(at):
        for k,q in ((-1,-.16),(1,.30)): box(at(q+.09),at(q-.09),k*1.40-.10,k*1.40+.10,1.90+up,2.40+up,col,.5,.05); rod((at(.52),k*1.20,2.66+up),(at(q),k*1.40,2.56+up),.075,(26,27,29)); rod((at(q),k*1.40,2.56+up),(at(q),k*1.40,2.38+up),.09,(26,27,29))
    return f
# ---------------------------------------------------------------- Irisbus Crossway 2006-2013: after "Ostrava, ÚAN, autobusy ČSAD Karviná a DPO": the windscreen in a frame of the body's colour, the bumper's edge as a wide V, lamps in two grey boxes
IRH,IRL=[.28,.311,.442,.585,.75,.84,1.12,1.356,1.687,2.93,3.25],[.28,.354,.483,.51,.672,.695,1.037,1.21,1.463,2.80,3.07]      # the same places on the high floor and on the LE (measure/irisbus_line.py)
def irb(p,m,z,y,ay,g,o,G):                                                    # off 1151 of Jíloviště, 6B9 6624, Prague 3517 (measure/irisbus_le.py); the high floor: the same face higher up
    z=np.interp(z,IRH,IRL) if G.HF else z; f=m<.62; p.put(f&(z<2.97),o["nose"]); ws=(m<.50)&(z>1.20+.03*(ay/1.25)**2)&(z<2.84)&(ay<1.245-.10*np.clip((z-2.55)/.29,0,1)**2-.07*np.clip((1.42-z)/.22,0,1)**2); p.put(ws,BLK,.3)
    p.glass(ws&(z>1.27)&(z<2.79)&(ay<1.20)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.86,.86,2.43,2.68,o["led"],seed=3); p.put((m<1.2)&(z>2.90),o["cap"] if sum(o["cap"])>120 else o["roof"]); zc=np.interp(ay,[0,.3,.6,.80,1.05,1.30],[.600,.610,.645,.695,.850,1.037])
    o["sill"] and p.put(f&(z>1.06)&(z<1.20),o["sill"]); low=f&(z<np.minimum(zc,.70)); p.put(low,o["chin"]); stripe(p,f&(np.abs(z-.94)<.05),y,o); o["half"] and p.put(f&(y>.03)&(y<.92)&(z<1.20),o["half"]); p.seam(f&(np.abs(z-zc)<.013)&(ay>=.78),.66); p.put(g&(np.abs(z-zc+.006)<.019)&(ay<.79),(22,24,27),.4)
    p.put(g&(np.hypot(y,z-.83)<.070),(186,190,194),.2); pod=(m<.46)&(ay>.80)&(ay<1.245)&(z>.505)&(z<.672); p.put(pod,(64,68,72),.25); p.put(pod&(ay>.815)&(ay<1.23)&(z>.52)&(z<.657),(194,199,203),.2); light(p,1,pod,np.hypot((ay-1.0)*.9,z-.588),.072); tcorner(p,1,1,m,.588,.84,1.25,.11,near=.50)
    p.put(g&(np.hypot(ay-1.02,z-.39)<.045),(164,168,172)); plate(p,g,ay,z,.42,.255,.064); p.put(g&(np.abs(y-.05+(z-1.18)*1.3)<.016)&(z<1.65)&(z>1.16),(12,12,13))
def irb_back(p,x,z,u,ay,g,o,G):                                                # off 1151 "zezadu" and Prague 3518
    z=np.interp(z,IRH,IRL) if G.HF else z; f=x<.20; p.put(g|f,o["rpanel"]); p.put((x<.5)&(z>3.00),o["rtop"] if sum(o["rtop"])>120 else o["roof"]); p.put((g|f)&(z>1.50),o["rframe"] if sum(o["rframe"])>120 else o["rpanel"]); o.get("rband") and p.put((g|f)&(z>1.36)&(z<1.72),o["rband"]); win=g&(z>2.054)&(z<2.985)&(ay<np.interp(z,[2.054,2.09,2.16,2.25,2.9,2.985],[.90,1.0,1.07,1.10,1.07,1.02])); p.put(win,BLK,.35); p.glass(win&(z>2.14)&(z<2.90)&(ay<1.02),True)
    dots(p,g,u,z,.44,.86,2.42,2.70,o["led"],seed=8); [p.put(g&(np.hypot(ay-.80,z-2.92)<.040),(170,36,36))]; o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<2.0),o["half"]); p.seam(g&(np.abs(z-1.93+.05*(ay/1.1)**2)<.016)&(ay<1.12),.74); p.seam(g&(np.abs(z-1.72)<.011)&(ay<1.10),.60)
    b=.70-.07*np.clip((ay-.55)/.5,0,1)*(ay<1.10); p.put((g|f)&(z<b),o["rbump"]); p.seam((g|f)&(np.abs(z-.70)<.011),.55); c=np.interp(z,[.70,.77,.88,.975,1.06,1.15,1.72],[1.03,1.064,1.11,1.14,1.152,1.167,1.10]); p.seam(g&(np.abs(ay-c+.075)<.010)&(z>.70)&(z<1.72),.66)
    for q,k in ((.771,(190,32,36)),(.877,(190,32,36)),(.975,(206,208,210)),(1.063,(206,208,210)),(1.151,(190,32,36))): p.put((x<.24)&(np.hypot(ay-np.interp(q,[.77,1.15],[1.075,1.167]),z-q)<.050),k,.2)
    light(p,-1,g,np.hypot(ay-1.10,z-.83),.10,red=(214,40,34)); tcorner(p,-1,-1,x,.90,.90,1.28,.16,near=.45); plate(p,g,ay,z,.925,.262,.062)
# ---------------------------------------------------------------- SOR CN, BN, C: after "Benátecká Vrutice, autobus SOR" (the side with the hump), "DOD PROBO BUS 2014, autobus SOR CN 10,5", "2E6 0661 (2)" (the rear)
def cn(p,m,z,y,ay,g,o,G):                                                     # the low-entry SOR: measure/sor_cn.py
    if G.HF: z=np.interp(z,[.28,.379,.467,.605,.99,1.25,1.715,2.61,2.95],[.25,.306,.395,.530,.935,1.0,1.47,2.355,2.70])      # the high-floor C: the same face higher up (measure/sor_c.py)
    fl=p.flank&(ay>1.15); f=(m<.95)&(z<2.50)&(~fl|(m<.62)); body=o["nose"]; p.put(f,body); sl=np.maximum(1.0,1.15+.31*np.clip((m-.53)/.99,0,1)); p.put((m<1.0)&fl&((m<.62)|(y>0))&(z>sl)&(z<2.36),BLK,.35); p.glass((m>.58)&(m<1.40)&fl&(y>0)&(z>sl+.09)&(z<2.26),False); cr=np.interp(ay,[0,.30,.53,.72,.80,1.3],[.530,.540,.582,.86,.925,.935]); up=f&(z>=cr)&(z<1.01); dn=f&(z<cr)
    ws=f&(z>1.0)&(z<2.43+.03*(1-(ay/1.1)**2))&(ay<1.262-.17*np.clip((z-2.2)/.22,0,1)**2); p.put(ws,BLK,.3); p.glass(ws&(z>1.14)&(z<2.38)&(ay<1.20-.15*np.clip((z-2.1)/.28,0,1)**2)&(p.nx>.12),False,(30,36,42)); dots(p,g,y,z,-.92,.92,2.12,2.36,o["led"],seed=3); p.put((m<1.4)&(z>2.43+.03*(1-(ay/1.1)**2)),o["cap"] if o.get("cap_") else o["roof"])
    k=o.get("bonnet") or (o["mask"] if o.get("mask") else body); p.put(up,k); p.put(dn,o["chin"]); o["corner"] and o["corner"]!=o.get("body") and p.put(dn&(ay>.66)&(z>.43),o["corner"]); stripe(p,dn&(z>cr-.14),y,o); o["half"] and p.put((up|dn)&(y>.02)&(y<.92),o["half"]); p.seam(f&(np.abs(z-cr)<.012)&(ay<1.24),.62)
    lit=sum(k)>200; p.seam(up&(np.abs(z-.735+.05*(ay/.5)**2)<.014)&(ay<.47),.66 if lit else 1.9); p.put(g&(ay<.085)&(np.abs(z-.72)<.035),(188,192,195) if not lit else (128,132,136))
    w=(m<.50)&(ay>.685)&(ay<1.125)&(z>.445)&(z<.612); p.put(w,(74,78,82),.25); p.put(w&(ay>.70)&(ay<1.11)&(z>.458)&(z<.600),(196,201,204),.2); light(p,1,w,np.hypot((ay-.86)*.9,z-.53),.070); tcorner(p,1,1,m,.53,.78,1.22,.11,near=.55)
    p.put(g&(np.hypot(ay-.96,z-.306)<.035),(60,64,68)); p.put(g&(ay>.62)&(ay<.88)&(np.abs(z-.306)<.032),(176,181,185),.2); plate(p,g,ay,z,.395,.265,.06); p.put(g&(np.abs(y-.05+(z-1.10)*1.3)<.016)&(z<1.5)&(z>1.02),(12,12,13))
def cn_back(p,x,z,u,ay,g,o,G):                                                # off "SOR BN 9.5 in Kielce - rear", "Lukovany, SOR C 12 … (02)" (measure/sor_c.py), "DOD PROBO BUS 2014, SOR BN 10,5, zezadu"
    z=p.z-np.interp(p.z,[.5,1.0,1.3],[.05,.055,.055 if G.HF else 0. if getattr(G,"hump",None) else -.195]) if G.HF or not getattr(G,"hump",None) else p.z; f=x<.16; p.put(g|f,o["rpanel"]); fr=o["rframe"] if sum(o["rframe"])>150 else o["rpanel"]; p.put(f&(z>1.70),fr); p.put((x<.5)&(z>2.66),o["rtop"] if sum(o["rtop"])>150 else o["roof"])
    win=g&(ay<1.06)&(z>1.93)&(z<2.62); p.put(win,BLK,.35); p.glass(win&(ay<1.02)&(z>1.965)&(z<2.585),True); dots(p,g,u,z,.44,.86,2.18,2.50,o["led"],seed=8); [p.put((x<.36)&(np.abs(z-v)<.014)&(np.mod(u+9.60,.74)>.07),tuple(int(c*.48) for c in fr)) for v in (1.735,1.80,1.865)]; p.put(g&(ay<.10)&(np.abs(z-1.80)<.05),(150,154,158),.2)
    o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<1.70),o["half"]); p.seam(g&(np.abs(z-1.675)<.010)&(ay<1.05),.55); p.seam(g&(np.abs(ay-1.045)<.010)&(z>.95)&(z<1.68),.55); p.put((g|f)&(z<.95),o["rbump"]); o["half"] and p.put((g|f)&(u<.10)&(u>-.84)&(z<.95),o["half"]); p.seam((g|f)&(np.abs(z-.95)<.011),.5)
    p.put(g&(ay<.46-.14*np.clip((.90-z)/.2,0,1))&(z>.72)&(z<.95),(30,32,35),.4); plate(p,g,ay,z,.82,.24,.06); lt=(x<.26)&(ay>1.055)&(ay<1.262)&(z>.965)&(z<1.39); p.put(lt,(206,208,210),.3); p.put(lt&(z>1.10)&(z<1.25),(190,32,36),.3); p.seam(lt&((np.abs(z-1.10)<.012)|(np.abs(z-1.25)<.012)),.5); light(p,-1,lt,np.hypot((ay-1.16)*.7,(z-1.175)*.8),.10,red=(214,40,34)); tcorner(p,-1,-1,x,1.175+(.055 if G.HF else 0),.95,1.30,.14,near=.45)
    p.put((g|f)&(np.hypot(ay-.97,z-2.72)<.058),(186,34,34)); p.put(g&(np.abs(ay-.98)<.07)&(np.abs(z-.50)<.035),(170,36,36))
# ---------------------------------------------------------------- SOR ICN: after "SOR ICN 10,5, Letohrad 01 03", "Zličín, SOR ICN 9,5", "Lysá nad Labem, Masarykova, zastávka Pošta, autobus (01)" (the rear)
def icn(p,m,z,y,ay,g,o,G):
    f=m<1.0; top=G.EDGE+.05; p.put(f&(z<top),o["nose"]); lo=.98+.16*(ay/1.2)**2; ws=f&(z>lo)&(z<top-.08-.14*(ay/1.2)**6)&(ay<1.22); p.put(ws,BLK,.3); p.glass(ws&(z>lo+.20)&(z<top-.44)&(ay<1.17)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.84,.84,top-.44,top-.18,o["led"],seed=3); p.put((m<1.25)&(z>top),o["cap"])
    p.put((m<.72)&(np.abs(z-lo+.045)<.045),(150,155,159),.25); p.put((m<.72)&(z<o.get("chinz",.50)),o["chin"]); o["half"] and p.put((m<.72)&(y>.02)&(z<lo-.09),o["half"]); zl=.76+.22*(ay-.90); pod=g&(((ay-.92)/.32)**2+((z-zl)/.125)**2<1); p.put(pod,(160,165,169),.25); p.put(pod&(np.hypot(ay-.78,z-.70)<.07),(226,229,230),.2); light(p,1,g,np.hypot((ay-1.01)*.95,z-.79),.10); tcorner(p,1,1,m,.80,.82,1.20,.11,near=.5)
    p.put(g&(np.hypot(y,z-.82)<.055),(120,125,129),.2); p.put(g&(np.hypot(ay-.94,z-.46)<.05),(170,175,178)); plate(p,g,ay,z,.50); p.put(g&(np.abs(y-.05+(z-1.1)*1.3)<.016)&(z<1.7)&(z>1.05),(12,12,13))
def icn_back(p,x,z,u,ay,g,o,G):
    top=G.EDGE; p.put(g|(x<.14),o["rpanel"]); p.put((x<.5)&(z>top),o["rtop"]); w=g&(z>top-1.08-.05*(1-ay))&(z<top-.06)&(ay<1.06); p.put(w,BLK,.35); p.glass(w&(z>top-.72)&(z<top-.14)&(ay<1.0),True); louvre(p,w&(z<top-.76)&(ay<.98),z,.095,(12,13,14),(44,47,50)); dots(p,g,u,z,.40,.84,top-.52,top-.28,o["led"],seed=8); o["half"] and p.put(g&(u<0)&(z<top-1.12),o["half"])
    p.seam(g&(np.abs(z-.72)<.014),.62); p.put(g&(z<o.get("rbumpz",.50)),o["rbump"]); lt=g&(ay>1.07-.10*np.clip((.98-z)/.18,0,1))&(ay<1.18)&(z>.82)&(z<1.40); p.put(lt,(150,26,28),.3); light(p,-1,g,np.hypot(ay-1.12,(z-1.10)*.6),.105,red=(214,40,34)); tcorner(p,-1,-1,x,1.10,.95,1.28,.14,near=.45); [p.put(g&(np.hypot(ay-1.10,z-q)<.055),(180,36,34),.2) for q in (.58,top-.02)]; plate(p,g,ay,z,.84)
# ---------------------------------------------------------------- Setra LE business: after "326-os busz, Fóti út", "326-os busz (RFW-453)", "760-as busz, Etyek": the glazing ends in a wide curve over the rear wheel
def se4(p,m,z,y,ay,g,o,G):
    f=m<1.0; top=G.EDGE+.05; p.put(f&(z<top),o["nose"]); lo=1.10+.06*(ay/1.2)**2; ws=f&(z>lo)&(z<top-.06-.10*(ay/1.2)**8)&(ay<1.22); p.put(ws,BLK,.3); p.glass(ws&(z>lo+.05)&(z<top-.46)&(ay<1.17)&(p.nx>.15),False,(30,36,42)); p.put(ws&(z<lo+.20)&(ay<.95),(16,17,19),.4); dots(p,g,y,z,-.92,.92,top-.42,top-.14,o["led"],seed=3); p.put((m<1.2)&(z>top),o["cap"])
    p.put((m<.72)&(z<o.get("chinz",.46)),o["chin"]); stripe(p,(m<.72)&(np.abs(z-.98)<.05),y,o); o["half"] and p.put((m<.72)&(y>.02)&(z<lo),o["half"]); p.put(g&(ay<.42)&(np.abs(z-.84)<.035)&(noise(y,z*0,.085,7)>.36),(126,131,135),.2)
    five=G.kind=="se5"; zl=.80+.10*(ay-.9); pod=g&(ay>(.74 if five else .70)+.5*np.abs(z-zl))&(ay<1.24)&(np.abs(z-zl)<(.105 if five else .155)); p.put(pod,(66,70,74) if five else (176,181,185),.25); five or p.put(pod&(z>zl+.07),(226,150,50),.25); light(p,1,g,np.hypot((ay-1.0)*.95,z-.76),.105); tcorner(p,1,1,m,.80,.82,1.22,.12,near=.5); p.put(g&(np.hypot(ay-.97,z-.50)<.055),(178,183,186)); plate(p,g,ay,z,.56); p.put(g&(np.abs(y-.05+(z-1.2)*1.3)<.016)&(z<1.75)&(z>1.15),(12,12,13))
def se4_back(p,x,z,u,ay,g,o,G):
    top=G.EDGE; p.put(g|(x<.14),o["rpanel"]); p.put((x<.5)&(z>top),o["rtop"]); p.put(g&rr(u,z,-1.06,1.06,top-.92,top-.06,.12),BLK,.35); p.glass(g&rr(u,z,-.98,.98,top-.80,top-.16,.08),True); p.put(g&(np.hypot(ay-.92,z-top+.18)<.06),(200,40,36),.2); dots(p,g,u,z,-.20,.24,top-.66,top-.46,o["led"],seed=8); o["half"] and p.put(g&(u<0)&(z<top-.96),o["half"])
    p.seam(g&(np.abs(z-top+1.16)<.012),.62); louvre(p,g&(u>.40)&(u<.86)&(z>.98)&(z<1.50),z,.08,tuple(int(c*.50) for c in o["rpanel"]),tuple(int(c*.84) for c in o["rpanel"])); p.put(g&(z<o.get("rbumpz",.62)),o["rbump"]); p.seam(g&(np.abs(z-.64)<.014),.6); lt=(g|(x<.22))&(ay>1.05-.30*np.clip((.90-z)/.16,0,1))&(ay<1.26)&(z>.74)&(z<1.36); p.put(lt,(120,24,26),.25); p.put(lt&(np.abs(z-1.18)<.06),(70,26,28),.2)
    light(p,-1,g,np.hypot(ay-1.14,z-1.04),.12,red=(224,42,36)); tcorner(p,-1,-1,x,1.04,.95,1.28,.16,near=.5); plate(p,g,ay,z,.92)
# ---------------------------------------------------------------- the types
TYPES={"nb":dict(ROOF=2.81,SEC=[(1.20,.30),(1.255,.45),(1.275,.75),(1.275,2.42),(1.265,2.53),(1.21,2.64),(1.08,2.73),(.86,2.78)],nose=[(.30,.06),(.45,0),(.95,0),(1.20,.03),(1.8,.12),(2.45,.25),(2.58,.29),(2.70,.44),(2.79,.80)],bow=(.40,3.0,.10),
                 tail=[(.30,.04),(.60,0),(2.40,.02),(2.58,.06),(2.70,.14),(2.79,.40)],round=(.22,3.5,.06),BZ=.985,GT=2.405,W=(1.355,2.375),drv=(.68,1.66,1.30),first=1.66,end=(.55,.72),EDGE=2.405,hop=2.06,door=("plug",.30,2.27),face=nb,back=nb_back,hatch=(3.4,),soot=(),
                 mir=lambda c:nb_ears(c)),
 "uw":dict(ROOF=2.93,SEC=[(1.19,.30),(1.25,.45),(1.275,.75),(1.275,2.46),(1.25,2.64),(1.15,2.78),(.95,2.87)],nose=[(.30,.12),(.50,.03),(.80,0),(1.15,.05),(2.0,.16),(2.60,.26),(2.78,.36),(2.90,.56),(2.94,.80)],bow=(.34,3.2,.09),tail=[(.30,.08),(.60,0),(1.6,.02),(2.5,.12),(2.80,.22),(2.94,.42)],round=(.24,4.0,.05),
           BZ=1.16,GT=2.66,W=(1.27,2.46),drv=(.66,2.0,1.10),first=1.98,end=(.60,1.20),EDGE=2.68,hop=2.10,door=("plug",.34,2.46),face=uw,back=uw_back,hatch=(7.6,),mir=lambda c:ears(c,out=1.40,fwd=.10,z=(1.78,2.44),arm=(.40,1.16,2.70),size=(.18,.26)))}
TYPES["nc"]=dict(TYPES["nb"],hatch=(4.9,14.4))
TYPES["cw"]=dict(TYPES["uw"],ROOF=3.06,SEC=[(1.20,.30),(1.255,.45),(1.275,.75),(1.275,2.74),(1.26,2.88),(1.16,2.99),(.94,3.03)],nose=[(.30,.16),(.40,.03),(.55,0),(.80,.01),(1.22,.035),(1.72,.065),(2.3,.125),(2.75,.18),(2.94,.25),(3.02,.50),(3.07,.95)],bow=(.24,7.,.10),tail=[(.30,.06),(.45,.02),(.70,.0),(2.1,.0),(2.79,.05),(2.95,.11),(3.02,.30),(3.07,.62)],round=(.12,8.,.03),
                 BZ=1.16,GT=2.87,W=(1.27,2.72),drv=(.70,2.0,1.10),EDGE=2.88,hop=2.26,face=cw,back=cw_back,end=(.62,.62),hatch=(7.6,),grille=(2.10,.62,.58,1.20),mir=cw_ears)
LEZ,HIZ=[.30,.353,.48,.525,.685,.725,1.25,3.10],[.29,.34,.46,.614,.782,.893,1.43,3.28]      # the same places of the face on the LE and on the high-floor LINE (measure/crossway_line_13.py)
_up=lambda L:[(float(np.interp(z,LEZ,HIZ)),x) for z,x in L]
_H=dict(ROOF=3.24,SEC=[(1.20,.30),(1.255,.45),(1.275,.75),(1.275,2.92),(1.26,3.06),(1.16,3.17),(.94,3.21)],GT=3.05,W=(1.88,2.90),EDGE=3.06,hi=1.77,hop=2.44,crease=1.165,door=("plug",.32,2.62))      # the high-floor Crossway LINE
TYPES["cw"]["high"]=dict(_H,nose=_up(TYPES["cw"]["nose"]),tail=_up(TYPES["cw"]["tail"]),mir=lambda c:cw_ears(c,.18))
TYPES["cw24"]=dict(TYPES["cw"],nose=[(.30,.10),(.45,.03),(.60,0),(.92,0),(1.27,.05),(1.8,.10),(2.4,.19),(2.88,.28),(2.98,.38),(3.04,.60),(3.07,1.0)],bow=(.30,4.,.08),face=cw24,mir=lambda c:cw24_ears(c))
TYPES["cw24"]["high"]=dict(TYPES["cw"]["high"],nose=_up(TYPES["cw24"]["nose"]),mir=lambda c:cw24_ears(c,.18))
TYPES["irb"]=dict(TYPES["cw"],nose=[(.30,.10),(.48,.02),(.70,0),(1.05,.02),(1.25,.035),(2.0,.11),(2.8,.27),(2.95,.36),(3.02,.55),(3.07,1.0)],bow=(.34,4.,.08),tail=[(.30,.04),(.60,0),(1.2,.03),(1.9,.04),(2.8,.10),(2.97,.16),(3.05,.36)],round=(.20,4.,.05),BZ=1.463,GT=2.845,W=(1.50,2.66),EDGE=2.855,face=irb,back=irb_back,mir=lambda c:irb_ears(c))
TYPES["irb"]["high"]=dict(ROOF=3.12,SEC=[(1.20,.30),(1.255,.45),(1.275,.75),(1.275,2.87),(1.26,2.97),(1.16,3.06),(.94,3.10)],nose=[(min(float(np.interp(z,IRL,IRH)),3.13),x+.06) for z,x in TYPES["irb"]["nose"]],tail=[(float(np.interp(z,IRL,IRH)),x) for z,x in TYPES["irb"]["tail"]],
    BZ=1.687,GT=2.89,W=(1.73,2.72),EDGE=2.90,hi=1.687,hop=0,door=("plug",.30,2.52),crease=1.098,mir=lambda c:irb_ears(c,.13))
TYPES["cnC"]=dict(TYPES["uw"],ROOF=2.96,SEC=[(1.20,.30),(1.25,.45),(1.265,.75),(1.265,2.62),(1.245,2.78),(1.14,2.89),(.92,2.93)],nose=[(.30,.08),(.50,.02),(.80,0),(1.08,.04),(1.8,.17),(2.5,.33),(2.78,.43),(2.90,.62),(2.97,1.02)],bow=(.30,3.4,.10),tail=[(.30,.02),(.60,0),(.84,0),(.86,.06),(2.5,.09),(2.80,.17),(2.97,.42)],round=(.15,4.8,.03),
                 BZ=1.70,GT=2.76,W=(1.80,2.66),drv=(.56,1.95,1.46),EDGE=2.78,hop=2.34,pane=1.35,face=cn,back=cn_back,end=(.34,.34),hatch=(4.6,8.0),rub=1.08,old=False,grilleL=(1.10,.25,.92,1.34),mir=lambda c:ears(c,out=1.40,fwd=.02,z=(1.86,2.44),arm=(.50,1.16,2.66),size=(.17,.26)))
TYPES["cn"]=dict(TYPES["cnC"],ROOF=2.66,SEC=[(1.19,.28),(1.245,.43),(1.2625,.75),(1.2625,2.36),(1.24,2.46),(1.15,2.56),(.95,2.62)],nose=[(.26,.08),(.42,.0),(.90,.0),(1.02,.03),(1.5,.20),(2.0,.40),(2.42,.57),(2.52,.68),(2.60,.90),(2.65,1.25)],bow=(.46,3.,.10),tail=[(.28,.05),(.50,.0),(.90,.0),(.92,.02),(2.3,.06),(2.42,.10),(2.55,.20),(2.64,.45)],round=(.26,3.,.06),
                 BZ=1.47,GT=2.355,W=(1.51,2.32),drv=None,EDGE=2.355,hop=0,face=cn,back=cn_back,hatch=(8.9,),grilleL=None,door=("plug",.28,2.33),mir=lambda c:cn_ears(c))
TYPES["icn"]=dict(TYPES["uw"],ROOF=3.02,SEC=[(1.20,.30),(1.25,.45),(1.27,.75),(1.27,2.68),(1.25,2.84),(1.15,2.95),(.92,2.99)],nose=[(.30,.10),(.50,.02),(.76,0),(1.05,.05),(1.7,.17),(2.4,.36),(2.78,.52),(2.93,.74),(3.03,1.15)],bow=(.40,2.9,.14),tail=[(.30,.08),(.62,0),(1.9,.02),(2.7,.12),(2.90,.22),(3.03,.50)],round=(.18,4.4,.03),
                  BZ=1.30,GT=2.70,W=(1.40,2.60),drv=(.66,1.95,1.20),EDGE=2.84,hop=2.20,pane=1.35,face=icn,back=icn_back,end=(.92,.92),hatch=(4.4,),rub=.96,grille=(1.02,.36,.70,1.30),mir=lambda c:ears(c,out=1.42,fwd=.06,z=(1.96,2.56),arm=(.55,1.16,2.80),size=(.17,.26)))
TYPES["icn25"]=dict(TYPES["icn"])
TYPES["se4"]=dict(TYPES["uw"],ROOF=3.10,SEC=[(1.20,.30),(1.25,.45),(1.275,.75),(1.275,2.80),(1.255,2.95),(1.15,3.04),(.92,3.07)],nose=[(.30,.10),(.50,.02),(.80,0),(1.10,.04),(1.8,.17),(2.5,.33),(2.86,.44),(3.00,.64),(3.11,1.05)],bow=(.36,3.1,.12),tail=[(.30,.06),(.60,0),(2.0,.03),(2.8,.14),(2.98,.25),(3.11,.52)],round=(.18,4.5,.03),
                  BZ=1.14,GT=2.90,W=(1.26,2.76),drv=(.66,2.0,1.20),EDGE=2.92,hop=2.30,pane=1.45,face=se4,back=se4_back,end=(1.6,1.6),hatch=(3.2,),grille=(1.55,.55,.56,1.10),grilleL=(1.9,.9,.60,.98),bzf=lambda x0,r0,B:([0,r0-.35,r0+.45,r0+1.15,B-1.35,B-.95,B-.62,B],[1.14,1.14,1.24,1.48,1.95,2.32,2.90,2.95]),mir=lambda c:ears(c,out=1.42,fwd=.06,z=(1.92,2.54),arm=(.55,1.16,2.80),size=(.18,.26)))
TYPES["se5"]=dict(TYPES["se4"])
# ---------------------------------------------------------------- the Urbanway on its own measures (measure/urbanway.py); the types above only borrowed its old ones
def uw_ears(col):
    """the right mirror hangs before the corner of the screen, the left one beside the pillar"""
    def f(at):
        box(at(.02),at(-.16),-1.42,-1.18,1.98,2.45,col,.5,.05); rod((at(.34),-1.14,2.60),(at(-.06),-1.30,2.52),.07,(26,27,29)); rod((at(-.06),-1.30,2.56),(at(-.07),-1.30,2.44),.07,(26,27,29))
        box(at(.40),at(.20),1.26,1.47,1.98,2.44,col,.5,.05); rod((at(.40),1.18,2.50),(at(.28),1.36,2.50),.06,(26,27,29))
    return f
TYPES["uw"]=dict(TYPES["uw"],ROOF=2.83,SEC=[(1.17,.27),(1.225,.42),(1.25,.72),(1.25,2.42),(1.235,2.60),(1.16,2.73),(.98,2.80)],nose=[(.28,.10),(.40,.02),(.90,0),(1.15,.05),(1.7,.12),(2.3,.21),(2.6,.28),(2.72,.36),(2.80,.56),(2.85,.90)],bow=(.24,5.,.10),
    tail=[(.28,.05),(.45,.02),(1.0,0),(2.3,0),(2.6,.05),(2.78,.10),(2.85,.30)],round=(.14,6.,.03),BZ=1.24,GT=2.60,W=(1.31,2.35),EDGE=2.61,drv=None,door=("plug",.28,2.30),rub=.735,hatch=(),mir=uw_ears)
def nb_ears(col):
    """SOR's mirrors: the right one hangs from a frame at the corner of the roof, the left one sits low beside the pillar"""
    def f(at):
        box(at(.10),at(-.08),-1.52,-1.28,1.86,2.44,col,.5,.05); rod((at(.62),-1.16,2.56),(at(.02),-1.40,2.58),.05,(26,27,29)); rod((at(.02),-1.40,2.58),(at(.01),-1.40,2.42),.05,(26,27,29))
        box(at(.86),at(.66),1.34,1.54,1.88,2.44,col,.5,.05); rod((at(.72),1.18,2.54),(at(.76),1.42,2.54),.05,(26,27,29)); rod((at(.76),1.42,2.54),(at(.76),1.42,2.42),.05,(26,27,29))
    return f
def cn_ears(col,up=0):
    """SOR's mirrors on the low-entry buses: both hang from frames at the slanting pillars (measure/sor_cn.py)"""
    def f(at):
        for k in (-1,1): e=.45*(k>0); box(at(.28+e),at(.08+e),k*1.38-.12,k*1.38+.12,1.82+up,2.24+up,col,.5,.05); rod((at(.95),k*1.10,2.37+up),(at(.20+e),k*1.36,2.37+up),.05,(26,27,29)); rod((at(.20+e),k*1.36,2.37+up),(at(.18+e),k*1.38,2.22+up),.05,(26,27,29))
    return f
TYPES["cn"]["high"]=dict(ROOF=2.90,SEC=[(1.19,.29),(1.245,.44),(1.2625,.76),(1.2625,2.62),(1.24,2.72),(1.15,2.81),(.95,2.87)],nose=[(.28,.08),(.48,.0),(.95,.0),(1.27,.03),(1.75,.20),(2.25,.40),(2.67,.57),(2.77,.68),(2.85,.90),(2.90,1.25)],
    tail=[(.29,.05),(.52,.0),(.95,.0),(.97,.02),(2.55,.06),(2.67,.10),(2.80,.20),(2.89,.45)],BZ=1.715,GT=2.61,W=(1.755,2.57),EDGE=2.61,hi=1.715,mir=lambda c:cn_ears(c,.25))      # the high-floor SOR C: measure/sor_c.py
def irb_ears(col,u=0):
    """the mirrors of the Irisbus: the left one beside the pillar, the right one on an arm far in front of the screen"""
    def f(at):
        box(at(.52),at(.16),1.34,1.53,2.06+u,2.50+u,col,.5,.05); rod((at(.50),1.18,2.60+u),(at(.34),1.43,2.48+u),.06,(26,27,29)); box(at(-.10),at(-.28),-1.50,-1.28,2.00+u,2.56+u,col,.5,.05); rod((at(.40),-1.18,2.66+u),(at(-.16),-1.38,2.66+u),.06,(26,27,29)); rod((at(-.16),-1.38,2.66+u),(at(-.18),-1.39,2.54+u),.06,(26,27,29))
    return f
def cit_ears(col):
    """the right mirror hangs from an arm before the corner of the screen, the left one beside the pillar"""
    def f(at):
        box(at(-.18),at(-.34),-1.42,-1.21,1.98,2.50,col,.5,.05); rod((at(.34),-1.14,2.52),(at(-.24),-1.32,2.55),.05,(26,27,29)); rod((at(.34),-1.14,2.46),(at(-.24),-1.32,2.50),.05,(26,27,29)); box(at(.46),at(.28),1.26,1.42,1.98,2.40,col,.5,.05); rod((at(.52),1.15,2.48),(at(.36),1.34,2.40),.05,(26,27,29))
    return f
TYPES["cit"]=dict(TYPES["uw"],ROOF=2.95,SEC=[(1.17,.28),(1.225,.42),(1.25,.74),(1.25,2.62),(1.235,2.72),(1.15,2.84),(.94,2.91)],nose=[(.30,.08),(.48,.0),(.80,.0),(1.12,.03),(2.0,.14),(2.70,.27),(2.84,.38),(2.92,.62),(2.95,.95)],bow=(.42,3.,.03),tail=[(.42,.04),(.52,.0),(.95,.01),(1.15,.02),(2.08,.04),(2.62,.14),(2.80,.23),(2.90,.42),(2.95,.75)],round=(.42,3.2,.03),
    BZ=1.27,GT=2.635,W=(1.31,2.40),EDGE=2.64,drv=None,door=("plug",.27,2.40),rub=.77,hatch=(4.2,8.4),face=cit,back=cit_back,mir=cit_ears,lift=None)
def sol3_ears(col):
    """the right mirror on a long arm in front of the screen, the left one hangs beside the pillar"""
    def f(at):
        box(at(-.26),at(-.42),-1.50,-1.28,1.96,2.36,col,.5,.05); rod((at(.36),-1.20,2.50),(at(-.24),-1.38,2.46),.05,(26,27,29)); rod((at(.36),-1.20,2.42),(at(-.24),-1.38,2.40),.05,(26,27,29)); box(at(.56),at(.38),1.33,1.53,1.96,2.42,col,.5,.05); rod((at(.50),1.20,2.56),(at(.46),1.43,2.44),.06,(26,27,29))
    return f
def sol4_ears(col):
    """two horns from the corners of the roof"""
    def f(at):
        for k,d in ((-1,0.),(1,-.20)): rod((at(.42),k*1.20,2.66+d),(at(-.05),k*1.37,2.64+d),.10,(26,27,29)); rod((at(-.05),k*1.37,2.64+d),(at(-.30),k*1.39,2.46+d),.11,(26,27,29)); box(at(-.16),at(-.36),k*1.40-.10,k*1.40+.10,2.0+d,2.50+d,col,.5,.05)
    return f
TYPES["sol3"]=dict(TYPES["uw"],ROOF=2.85,SEC=[(1.20,.33),(1.255,.45),(1.275,.75),(1.275,2.56),(1.245,2.68),(1.19,2.78),(1.02,2.83)],nose=[(.33,.05),(.45,.0),(.70,.0),(.97,.035),(1.86,.12),(2.40,.19),(2.71,.23),(2.80,.34),(2.85,.60)],bow=(.30,3.2,.06),tail=[(.36,.04),(.48,.0),(.70,.0),(.90,.01),(2.60,.05),(2.76,.09),(2.85,.35)],round=(.20,4.5,.03),
    BZ=1.23,GT=2.35,W=(1.30,2.31),EDGE=2.60,drv=None,door=("plug",.33,2.33),rub=None,crease=.77,hatch=(4.9,8.3),bellowcol=(140,144,148),hop=0,face=sol3,back=sol3_back,mir=sol3_ears)
TYPES["sol4"]=dict(TYPES["uw"],ROOF=2.97,SEC=[(1.20,.31),(1.255,.42),(1.275,.72),(1.275,2.36),(1.235,2.55),(1.195,2.73),(1.15,2.88),(1.0,2.95)],nose=[(.30,.04),(.42,.0),(.70,.01),(.95,.03),(2.38,.05),(2.75,.11),(2.85,.16),(2.93,.50),(2.97,1.1)],bow=(.34,3.2,.06),tail=[(.38,.03),(.55,.0),(1.3,.0),(1.62,.05),(2.70,.03),(2.85,.12),(2.97,.35)],round=(.20,4.5,.03),
    BZ=1.18,GT=2.36,W=(1.34,2.30),EDGE=2.73,drv=None,door=("plug",.32,2.35),rub=None,crease=None,trap=True,hatch=(),bellowcol=(140,144,148),hop=0,face=sol4,back=sol4_back,mir=sol4_ears)
TYPES["ebn"]=dict(TYPES["cn"],ROOF=2.62,BZ=.965,GT=2.36,W=(1.34,2.25),EDGE=2.37,rub=.945,door=("plug",.28,2.33),hatch=(),face=ebn,back=ebn_back)
def tm_ears(col):
    """horns from the corners of the roof, the door side's far in front"""
    def f(at):
        rod((at(.40),-1.22,2.62),(at(-.10),-1.38,2.62),.10,(26,27,29)); box(at(-.06),at(-.24),-1.52,-1.28,1.98,2.56,col,.5,.05); rod((at(.50),1.24,2.50),(at(.34),1.40,2.50),.09,(26,27,29)); box(at(.44),at(.26),1.29,1.52,1.92,2.48,col,.5,.05)
    return f
TYPES["tm"]=dict(TYPES["uw"],ROOF=3.19,SEC=[(1.20,.28),(1.255,.42),(1.275,.72),(1.275,2.84),(1.265,2.90),(1.24,3.00),(1.17,3.10),(1.0,3.17)],nose=[(.28,.07),(.42,.0),(.72,.0),(1.0,.02),(2.0,.08),(2.80,.15),(2.90,.14),(3.02,.22),(3.12,.42),(3.19,.95)],bow=(.34,3.2,.05),tail=[(.36,.06),(.50,.0),(.72,.03),(1.6,.0),(2.0,.03),(2.66,.06),(2.88,.10),(3.05,.16),(3.19,.45)],round=(.22,4.,.03),
    BZ=1.16,GT=2.86,W=(1.25,2.24),EDGE=2.87,drv=None,door=("plug",.29,2.28),rub=None,crease=None,hatch=(),hop=0,exz=(2.55,2.82),face=tm,back=tm_back,mir=tm_ears)
def sw_ears(col):
    """a two-part mirror before the door, the other one beside the pillar"""
    def f(at):
        box(at(.00),at(-.18),-1.46,-1.22,1.92,2.42,col,.5,.05); box(at(.16),at(-.06),-1.42,-1.20,2.42,2.62,(26,27,29),.5,.04); rod((at(.36),-1.18,2.56),(at(.0),-1.30,2.56),.07,(26,27,29)); box(at(.50),at(.32),1.28,1.48,1.84,2.36,col,.5,.05); rod((at(.50),1.18,2.48),(at(.42),1.38,2.38),.06,(26,27,29))
    return f
TYPES["sw"]=dict(TYPES["uw"],ROOF=2.90,SEC=[(1.20,.32),(1.25,.44),(1.27,.74),(1.27,2.70),(1.25,2.78),(1.17,2.85),(1.0,2.885)],nose=[(.32,.06),(.44,.0),(.62,.04),(.92,.06),(1.3,.08),(2.0,.16),(2.60,.25),(2.80,.30),(2.87,.45),(2.90,.90)],bow=(.32,3.2,.06),tail=[(.36,.05),(.55,.0),(1.4,.0),(1.6,.03),(2.70,.05),(2.84,.10),(2.90,.35)],round=(.18,4.5,.03),
    BZ=1.345,GT=2.72,W=(1.42,2.35),EDGE=2.73,drv=None,door=("plug",.33,2.40),rub=None,crease=None,hatch=(),hop=0,face=sw,back=sw_back,mir=sw_ears)
# ---------------------------------------------------------------- Iveco E-Way (Heuliez): off Iveco's sheet, "Steiermarkbahn Iveco E-Way beim Bahnhof Gleisdorf" and "DSZO E-Way" (measure/eway.py)
def ew(p,m,z,y,ay,g,o,G):
    """the black of the screen runs down to a broad flat V, slanting black lamps at the corners, a dark intake with the plate"""
    f=(m<.46)|(m<.60)&~p.flank; p.put(f&(z<2.64),o["nose"]); v=np.interp(ay,[0,.73,1.22],[.775,.775,.93]); scr=(m<.42)&(z>v)&(z<2.64)&(ay<1.25); p.put(scr,BLK,.3); p.glass(scr&(z>1.12)&(z<2.23)&(ay<1.21)&(p.nx>.15),False,(30,36,42)); dots(p,g,y,z,-.86,.86,2.28,2.56,o["led"],seed=3); p.put((m<.95)&(z>2.66),o["cap"])
    o["half"] and p.put(f&(y>.03)&(y<.92)&(z<v),o["half"]); p.put(f&(z<.56)&((ay>.66)|(z<.44)),o["chin"]); stripe(p,f&(np.abs(z-.62)<.05)&(ay<.62),y,o); p.put(f&(ay<.60+.25*(.45-z))&(z<.45)&(z>.28),(26,28,31),.5)
    pod=(m<.52)&poly(ay,z,[(1.10,.92),(1.14,.70),(.72,.46),(.67,.49),(.84,.60),(.90,.72),(.89,.83)]); p.put(pod,(20,22,25),.3); [p.put(pod&(np.hypot(ay-a,z-b)<.048),(200,206,210),.2) for a,b in ((1.0,.79),(.98,.66))]; light(p,1,pod,np.hypot((ay-.99)*.9,z-.73),.085); tcorner(p,1,1,m,.75,.84,1.24,.11,near=.45)
    p.put((m<.5)&(np.hypot(ay-1.0,z-.42)<.045),(196,201,204)); plate(p,g,ay,z,.325,.25,.055); p.put(g&(ay<.20)&(np.abs(z-.86)<.03)&(noise(y,z*0,.06,7)>.4),(170,175,179),.2); p.put(g&(np.abs(y+.10-(z-1.02)*2.0)<.016)&(z<1.30)&(z>1.0),(12,12,13))
def ew_back(p,x,z,u,ay,g,o,G):
    """a window that narrows downwards between two fins of the roof, black under it, tall lamps, and on both sides the honeycomb in front of the tail"""
    c=p.flank&poly(x,z,[(.94,2.38),(.50,2.36),(.27,2.18),(.25,1.93),(.60,1.20),(.94,1.20)]); p.put(c,BLK,.4); h=.17; i=np.round((x-.25)/h); j=(z-1.2)/(h*1.1)+.5*np.mod(i,2); d=np.maximum(np.abs((x-.25)/h-i),np.abs(j-np.round(j))); p.put(c&(d>.38),(58,62,67),.35)
    f=x<.24; p.put(f,o["rpanel"]); p.put((x<.45)&(z>2.45),o["rtop"]); w=np.interp(z,[1.65,1.74,2.02,2.68],[.44,.60,.68,.77]); bw=f&(z>1.65)&(z<2.68)&(ay<w); p.put(bw,BLK,.35); p.glass(bw&(z>2.04)&(z<2.62)&(ay<w-.05),True); dots(p,g,u,z,.18,.56,2.22,2.46,o["led"],seed=8); p.put(g&(ay<.20)&(np.abs(z-1.86)<.035)&(noise(u,z*0,.06,7)>.4),(170,175,179),.2)
    o["half"] and p.put(f&(u<.10)&(u>-.84)&(z<1.65),o["half"]); p.seam(g&(np.abs(ay-.90)<.010)&(z>1.38)&(z<2.0),.6); p.put((x<.30)&(z<.66),o["rbump"]); p.seam((x<.30)&(np.abs(z-.66)<.012),.5)
    lt=(x<.28)&poly(ay,z,[(.94,1.40),(1.07,1.38),(1.14,1.02),(1.12,.80),(.95,.66),(.85,.66),(.86,1.05)]); p.put(lt,(22,24,27),.3); p.put(lt&(np.hypot(ay-.99,z-.86)<.060),(206,208,210),.2); light(p,-1,lt,np.hypot(ay-.99,z-1.08),.085,red=(214,40,34)); tcorner(p,-1,-1,x,1.05,.90,1.28,.15,near=.45)
    p.put(g&(np.hypot(ay-.97,z-2.40)<.055),(186,40,36),.2); p.put((x<.3)&(np.hypot(ay-1.02,z-.44)<.045),(170,36,36)); plate(p,g,ay,z,.50,.27,.06)
def ew_ears(col):
    """short arms from the corners of the roof"""
    def f(at):
        for k in (-1,1): rod((at(.34),k*1.20,2.44),(at(-.04),k*1.40,2.42),.09,(26,27,29)); box(at(.02),at(-.16),k*1.40-.11,k*1.40+.11,1.88,2.40,col,.5,.05)
    return f
TYPES["ew"]=dict(TYPES["uw"],ROOF=2.84,SEC=[(1.20,.30),(1.255,.42),(1.275,.72),(1.275,2.40),(1.26,2.62),(1.20,2.72),(1.02,2.81)],nose=[(.30,.03),(.45,.0),(.62,.0),(1.0,.05),(2.2,.16),(2.62,.23),(2.72,.28),(2.80,.50),(2.84,.95)],bow=(.32,3.2,.05),tail=[(.38,.05),(.48,.0),(.66,.0),(.68,.08),(1.4,.05),(2.3,.08),(2.55,.16),(2.70,.30),(2.84,.62)],round=(.24,4.,.03),
    BZ=1.21,GT=2.39,W=(1.24,2.17),EDGE=2.40,drv=None,door=("plug",.30,2.26),rub=None,crease=.76,hatch=(),hop=0,face=ew,back=ew_back,mir=ew_ears)

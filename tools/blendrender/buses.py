# Every city bus and trolleybus that is no SOR NS: one script, the body by FAMILY from bus_data.USE, the measures in busface.TYPES, the paint from the palette there or from busliv.TOWN.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from busface import *
import busliv, buslogo, regliv
from busface import TYPES
from bus_data import PAL,VAR,USE,EXTRA
from bodies import city
def main():
    face,vs,pal=(EXTRA.get(FAM) or USE.get(f"{FAM}/{LIV}") or EXTRA[f"{FAM}/{LIV}"])[:3]; kind="".join(c for c in face if c.isalpha()); R_=[]; lens=[]
    for v in (vs if len(set(vs))>1 else vs[:1]):
        V=city(v,dict(VAR[v])); V.update(PARTS.get(FAM,{})); T=dict(TYPES[face if face in TYPES else kind]); poles=V.pop("poles",None); rack=V.pop("rack",None); V["AX"]=[(m,"s" if i==0 or (i==2 and False) else "t") for i,m in enumerate(V["AX"])]; V["parts"]=list(V["parts"])+([(rack[0],rack[1],.82,rack[2],"rack")] if rack else [])
        G=body({**T,**V,"kind":kind,"EL":poles is not None or T.get("EL",False),**TUNE.get(v,{})}); o=convert(PAL[pal],G,buslogo.D) if pal in PAL else {**S,**dict(body=None,nose=None,mask=None,corner=None,band=None,fstripe=None,chin2=None,pod_ac=None),**(regliv.paint_of(FAM,LIV,G) if pal=="reg" else busliv.TOWN[LIV](G))}
        o["nose"]=o["nose"] or o["low"][-1][1]; o.update(FIX.get((pal,kind),{})); f_=PHOTO.get((pal,kind)) or (_pid4 if kind=="sol" and LIV=="pidsedocervena" else None); setattr(_w4,"roof",o["pod"] if not callable(o["pod"]) else o["roof"]); f_ and not (f_ is PHOTO.get(("ch_sol","sol")) and G.EDGE<2.7) and o.update(f_(G)); o.update(ONE.get(f"{FAM}/{LIV}",{})); pal=="dpmb_27tr" and o.update(extra=lambda p,m,x,z,R,Lf,G=G:buslogo.black27(p,m,x,z,R,Lf,G)); R_+=rows(spec(G,o))
    go(R_)
# corrections of single bodies and palettes after photographs
TUNE={}
_KB,_KG,_KT,_W=[tone(c) for c in ((20,144,234),(58,162,104),(6,176,204),(246,246,246))]
FIX={("kv_uw","uw"):dict(fstripe=[(-1.3,-.85,_KT),(-.85,-.55,_KG),(-.55,-.42,_W),(-.42,.42,_KB),(.42,.55,_W),(.55,.85,_KG),(.85,1.3,_KT)]),
     ("kv_uw18","uw"):dict(fstripe=[(-1.3,-.35,_KG),(-.35,-.18,_W),(-.18,.60,_KB),(.60,1.3,_W)]),
     ("cheb_uw","uw"):dict(fstripe=[(-.40,-.22,tone((214,32,48))),(-.10,.35,tone((214,32,48)))]),
     ("tabor_uwc","uw"):dict(fstripe=[(-1.3,0,(24,25,27)),(0,1.3,tone((245,96,28)))])}
# ---------------------------------------------------------------- the Urbanway's paints held against photographs (Commons): what the palettes had wrong
_N,_R,_Y,_G,_DR=[tone(c) for c in ((32,44,84),(214,34,44),(240,160,32),(16,130,98),(168,28,40))]; _GR=tone((176,178,180))
def _dpmp(G):                                                                 # "Iveco Urbanway 12M CNG 224, Pardubice": all white, the dark red band lies under the moulding with slanting gaps and the crest, grey girders before the tail
    def e(p,m,x,z,R,Lf):
        q=p.flank&(z>.49)&(z<.72)&(m>1.15); g=np.zeros_like(m,bool)
        for a,b in ((4.05,4.30),(5.35,5.60),(5.95,6.20),(G.B-5.2,G.B-4.95),(G.B-2.35,G.B-1.15)): s=(z-.60)*.9; g=g|((m>a+s)&(m<b+s))
        p.put(q&~g,_DR); p.put(p.flank&(np.abs(z-.475)<.018)&(m>1.15)&~g,(70,72,76)); c=p.flank&(np.hypot(m-5.78,z-.62)<.13); p.put(c,_DR); p.put(c&(np.hypot(m-5.78,z-.62)<.05),_W)
        t_=p.flank&(z>.49)&(z<.72)&(m>G.B-2.3)&(m<G.B-1.2); p.put(t_&(np.abs(np.mod(m,.36)-.18-(z-.60)*.75)<.035)|t_&(np.abs(np.mod(m,.36)-.18+(z-.60)*.75)<.035),_GR)
    return dict(low=[(9,_W)],chin=_W,rbump=_W,extra=e,cantline=_DR,cant=_W,fz=.66,fstripe=[(-.74,-.13,_DR),(.13,.74,_DR),(-.06,.06,_DR)])
def _lb(G): return dict(low=[(.55,_G),(.82,_Y),(9,_W)],pods=True,podfoot=_G,chin=_Y,chinfoot=_G,rbump=_Y,cantline=_G,cant=_W)      # Liberec 531, 535: the yellow pods stand on the green foot, a green line along the roof edge
def _mlb(G):                                                                  # "Mladá Boleslav, náměstí Republiky, autobus MHD 33" and "Jičínská (02)": white gutter under the red roof, black pillars round the screen, red nose on a navy bumper
    return dict(low=[(.75,_N),(1.0,_R),(9,_W)],cantline=_W,nose=_R,chin=_N,rbump=_N,cap=(20,22,27),pillar=(17,18,21),pod_ac=None)
def _tabor(G): return dict(low=[(9,_W)],chin=_W,rbump=_W,fz=.66,fstripe=[(-.05,.30,(26,27,29)),(.30,.72,tone((226,70,30)))])      # "Tábor, Sídl. Nad Lužnicí, linka 10": white all over, Comett's sign on the nose
def _kladno(G):                                                               # "Kněževes (PZ), Na Staré silnici, autobus 319" (8857): the red band right under the windows runs on over the nose along its crease, the rest is white
    c=tone((222,32,40)); return dict(low=[(1.04,_W),(9,c)],chin=_W,rbump=_W,crescent=c,extra=lambda p,m,x,z,R,Lf:[p.put(p.flank&(np.hypot(m-a,z-.98)<.16),(150,34,40)) for a in (4.35,)])
def _pmdp(G):                                                                 # "20190201 Pilsen 2279" (577), 583, 535: a red band along the roof edge, black mask between white corners, the yellow number and the city's arms on the black panel
    Y=(232,190,30)
    def e(p,m,x,z,R,Lf):
        p.put((p.ay>1.05)&(z>G.GT)&(z<G.GT+.17),_DR2); [p.put(s&(m>2.52)&(m<2.90)&(z>1.17)&(z<1.33),Y) for s in (R,Lf)]; [p.put(s&(m>2.94)&(m<3.20)&(z>1.06)&(z<1.34),(206,160,140)) for s in (R,Lf)]
    return dict(mask=None,corner=_W,chin=_R,rframe=_W,late=e)
_DR2=tone((196,30,40))
def _most(G): return dict(corner=_W,mask=None,low=[(.755,tone((246,206,20))),(9,_W)])                                # "SOR NB 18 in Litvínov" (198): white corners over the lamps
_MY=tone((246,206,20))
def _mostcit(G): return dict(low=[(.77,_MY),(9,_W)],tailside=_MY,rframe=_MY,rpanel=_W)                              # "Litvínov - Smetanova ul - autobus MHD" (118): the sides of the tail yellow, its lid and the strip of the lamps white
def _rw(G): return dict(low=[(.77,_R),(9,_W)],chin=_R,rbump=_R)                                                     # "Opava, Irisbus Citelis 12M č. 150": red up to the moulding and the crease of the nose
def _jicit(G): f=tone((67,74,82)); c=tone((239,229,204)); return dict(low=[(.47,f),(.79,_R),(9,c)],chin=_R,chinfoot=f,rbump=_R,cantline=_R,cant=c)      # "CitelisJihlava" (208)
def _lbcit(G): return dict(low=[(.55,_G),(.82,_Y),(9,_W)],chin=_Y,chinfoot=_G,rbump=_Y,cantline=_G,cant=_W)          # "Liberec, Fügnerova, autobus 704 na lince 12"
# ---------------------------------------------------------------- the Solaris after photographs
from citybody import wedges
_K=(20,21,23)
def _w4(line=None,left=True,rear=8.2,**k):                                     # the new generation: wedges in the colour of the roof on the black cornice
    def f(G):
        def l(p,m,x,z,R,Lf): wedges(p,m,z,x,R,Lf,G,_w4.roof,line,left,rear)
        return dict(k,late=l,_roof=True)
    return f
def _tq(G): return dict(podcol=_K,fstripe=None)                                 # "Trolejbus ŠKODA 26Tr DPO 3734": black housings of the lamps, the grille silver
def _old(G):                                                                  # "Czech Raildays 2013, Škoda 26Tr Solaris, DPO, 3721": the red motto on the white edge of the roof on both sides, orange round the rear lamps
    o_=tone((245,162,30))
    def l(p,m,x,z,R,Lf):
        for s,u,a in ((R,-m,-9.3),(Lf,m,6.95)): p.word(s&(z>2.42)&(z<2.56),u,a,a+2.35,2.43,2.55,(178,44,56),size=.07)
    return dict(late=l,rstripe=o_)
def _line(p,m,z,G,c): d=np.any([(p.y<0)&(m>a-.04)&(m<b+.04) for a,b in G.DR],axis=0); p.put(p.flank&~d&(z>_lv(G,m,p)-.075)&(z<_lv(G,m,p)+.01),c)
def _lv(G,m,p): return np.where(p.y<0,np.interp(m,*G.bzR),np.interp(m,*G.bz)) if getattr(G,"bzR",None) else G.BZ
_OB,_OR=tone((43,51,122)),tone((213,26,31))
def _dpmo3(G): return dict(low=[(.77,_OB),(.94,_OR),(9,_W)],sill=None,cantline=_OR,cant=_W,arch_line=_OR,rframe=_OR,late=lambda p,m,x,z,R,Lf:_line(p,m,z,G,_OR))      # "Olomouc, Solaris Urbino III 12 č. 622", "… 18 č. 410"
def _dpmo4(G):                                                                # "Olomouc, Solaris Urbino IV 12 č. 665": a navy cornice, the wedges edged red
    f=_w4(line=_OR)(G); g=f["late"]; return dict(low=[(.50,_OB),(.64,_OR),(9,_W)],sill=None,cant=tone((34,42,78)),arch_line=_OR,chin=_OB,chin2=_OR,late=lambda p,m,x,z,R,Lf:(g(p,m,x,z,R,Lf),_line(p,m,z,G,_OR)))
def _pid4(G):                                                                 # "DPP Škoda-Solaris 24m" (401), 414, "Solaris Urbino 10,5 IV, linka 101" (2326): the cornice black, the wedges grey, red where a column stands
    if G.EDGE<2.7: return {}
    sp=busliv.reds(G); g=(206,209,210)
    def l(p,m,x,z,R,Lf):
        wedges(p,m,z,x,R,Lf,G,g,rear=min(8.2,(G.J[0]-1.0) if G.J else 8.2)); q=(p.ay>1.02)&(z>2.36)&(z<2.80)
        for a,b in sp: w=q&(m>a)&(m<b)&(m<9.3); p.put(w&(((p.y>0)&(m>2.58)&(m<7.9))|((p.y<0)&(m>4.95)&(m<8.0))),tone((222,46,44)))
    return dict(cant=(9,10,11),cantline=None,late=l)
def _pisek(G):                                                                # "SOR EBN 8 na AN v Písku": the three arches of the stone bridge over the windows, PÍSEK between the wheels, the town's arms in a ring at the rear
    Y_,B_=tone((244,196,26)),(20,110,190); from_=2.85; gap=1.05
    def l(p,m,x,z,R,Lf):
        for s,u,a in ((Lf,m,from_),(R,-m,-(G.DR[1][0]-.15) if G.B<9 else -6.0)):
            n=3 if s is Lf or G.B>9 else 1
            for i in range(n): d=np.hypot(u-a-.5-i*gap,(z-.97)*1.0); q=s&(z>.965)&(d<.53); p.put(q,Y_,.35); p.put(q&(d<.40)&(d>.19),B_,.35)
            buslogo.letters(p,s,u,z,a+.05 if s is Lf else a+.10,.46,.36,"PISEK",B_,.62)
        d=np.hypot((m-G.B+.66),(z-1.25)*.95); q=p.flank&(d<.62); p.put(q&(z>.965),Y_,.35); p.put(q&(d>.555),B_,.35)
    return dict(low=[(9,Y_)],chin=Y_,rbump=Y_,cant=Y_,roof=Y_,nose=Y_,line=Y_,smile=SILVER,late=l,extra=None,pod=Y_)
def _tmdpo(G): return dict(low=[(9,tone((0,173,214)))],cant=(9,10,11),cantline=None,sill=None,late=lambda p,m,x,z,R,Lf:_line(p,m,z,G,_W),fstripe=_W,cap=tone((68,193,228)),rtop=tone((68,193,228)),rpanel=tone((0,173,214)),rbump=tone((0,173,214)))      # Ostrava 3747, 3758, 3742: turquoise under a white line, the cornice black, the roof cover turquoise
def _tmopa(G):                                                                # "Trolejbus ŠKODA 36Tr Opava" (331): red below with a wave over the arches, a red band under the white roof, red pillar at the tail
    r=tone((200,16,28))
    def l(p,m,x,z,R,Lf):
        h=.66+.20*np.exp(-((np.minimum.reduce([np.abs(m-a) for a,*_ in G.AX])-.0)/.85)**4); d=np.any([(p.y<0)&(m>a-.03)&(m<b+.03) for a,b in G.DR],axis=0); p.put(p.flank&~d&(z<h),r); p.put((p.ay>1.0)&(z>2.72)&(z<2.90)&(m>.45),r); p.put(p.flank&(x<.42)&(z<2.9),r)
    return dict(low=[(9,_W)],cant=(9,10,11),cantline=None,late=l,extra=None,chin=r,chinz=.50,nose=_W,rbump=r,rpanel=_W,fstripe=None,cap=tone((246,246,246)))
def _demosw(G):                                                               # "Předváděcí vůz Iveco Streetway 12M v Pardubicich" (199) and the off side of the brochure: the black sweeps down between the wheels, an orange stroke falls from the roof and runs forward along it, STREETWAY on the cornice
    o_=(226,92,44)
    def l(p,m,x,z,R,Lf):
        for s,M,Z in ((R,[1.84,2.3,3.2,3.9,7.2,7.9,8.9,9.5,11.0],[1.13,1.2,1.2,.74,.74,1.17,1.2,1.1,1.1]),(Lf,[1.8,2.4,3.2,3.9,6.3,7.2,9.3,9.9,11.5],[1.18,1.22,1.2,.80,.80,1.2,1.2,.88,.88])):
            d=np.any([(p.y<0)&(m>a-.03)&(m<b+.03) for a,b in G.DR],axis=0) if s is R else np.zeros_like(m,bool); w=s&~d&(z<1.36)&(z>np.interp(m,M,Z))&(rings(G.AX,m,z)>.66)&(m>1.84); p.put(w,BLK,.4)
            k=np.clip((z-1.34)/1.38,0,1); up=s&(z>1.30)&(z<2.72)&(m>8.35+.75*k**1.5)&(m<8.75+.95*k**1.1); q=np.clip((m-3.4)/5.2,0,1); fo=s&~d&(m>3.4)&(m<8.8)&(np.abs(z-1.10-.26*q**1.6)<.045+.085*q); p.put((up|fo)&~d,o_,.35)
            a=(-7.9 if s is R else 3.4); buslogo.letters(p,s,-m if s is R else m,z,a,2.44,.20,"STREETWAY",_W,1.25)
    return dict(low=[(9,_W)],extra=None,late=l,rear_band=None,rpanel=_W,rbump=_W,cant=_W,cap=(24,25,27))
def _tnb(G):                                                                  # Ostrava 3912: a light blue edge of the roof all round, blue over the windscreen (the owner's variant B of October 2026: the roof itself is white)
    c=tone((40,140,210)); return dict(late=lambda p,m,x,z,R,Lf:p.put((z>G.EDGE-.01)&(z<G.EDGE+.16)&(p.ay>.95),c),swap=[(lambda p,m,x:(m<1.6)&(p.nx>.12)&(p.z>G.GT-.20),tone(k),c) for k in ((238,238,238),(246,246,246))])
PHOTO={("demo_sw","sw"):_demosw,("dpo_tnb","nb"):_tnb,("dpo_tm","tm"):_tmdpo,("mdpo_tm","tm"):_tmopa,("pi_ebn","ebn"):_pisek,("dpmo_sol3","sol"):_dpmo3,("dpmo_sol4","sol"):_dpmo4,("pid:pa","sol"):_pid4,("most_dpp18","sol"):lambda G:_w4()(G) if G.EDGE>2.7 else {},("dpo_tq","sol"):_tq,("dpo_old","sol"):_old,("mdpo_26tr","sol"):lambda G:dict(podcol=_K,low=[(.84,tone((200,16,28))),(9,_W)],arch_line=tone((200,16,28))),**{(k,"sol"):(lambda G,c=c:dict(arch_line=tone(c))) for k,c in (("pmdp_26tr",(28,70,60)),("pmdp_27tr",(28,70,60)),("pmdp_u3",(220,48,44)))},
       ("dpo_tq4","sol"):_w4(left=False,rear=11.8),("pmdp_nu","sol"):_w4(line=tone((28,70,60))),("ji_sol4","sol"):_w4(line=_R),("cb_sol4","sol"):_w4(cant=(9,10,11),arch_line=None,chin=tone((220,32,38)),chin2=None),**{(k,"sol"):_w4() for k in ("pmdp_u4","lb_sol4","ul_sol4","ch_sol")},
       ("most_cit","cit"):_mostcit,("mdpo_cit","cit"):_rw,("hb_uw","cit"):_rw,("ji_cit","cit"):_jicit,("lb_cit","cit"):_lbcit,("dpmp_uw","cit"):lambda G:_dpmp(G),("dpmp_uw","uw"):_dpmp,("pmdp_nb","nb"):_pmdp,("most_nb","nb"):_most,("kladno_uw","uw"):_kladno,("lb_uw","uw"):_lb,("dpmlb_uw","uw"):_mlb,("tabor_uwc","uw"):_tabor,**{(k,"uw"):(lambda G:dict(pods=True)) for k in ("dpmb_uw","mdpo_uw","hb_uw","most_uw","ul_uw")}}
ONE={"pid/sor_nb_18/pidcervenomodrobila":dict(mask=(216,218,220))}                  # "Sor city NB 18 PID" (Arriva 9939): the nose is white under the screen
_TOP=(.55,2.25,.62,.26,"ac"); _H12=(5.65,10.46,1.05,.42,"gas"); _D12=(11.14,11.90,.98,.20,"dark")
PARTS={"mdpo/urbanway_12m":dict(parts=(_TOP,_H12,_D12)),"mdpo/urbanway_10_5m":dict(parts=((.45,1.55,.62,.26,"ac"),(1.65,5.9,1.05,.42,"gas"),(9.60,10.36,.98,.20,"dark"))),"dplj/urbanway_12m_cng":dict(parts=(_TOP,_H12,_D12)),
       "mhd-tabor/urbanway_12m_cng":dict(parts=((.95,6.3,1.05,.42,"gas"),(6.45,8.9,.95,.18,"ac"),_D12))}
if __name__=="__main__": main()

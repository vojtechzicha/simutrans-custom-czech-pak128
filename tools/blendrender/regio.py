# The regional buses and coaches: one script, the measures of every family in reg_data.py, the faces in busface.py, the paints in regliv.py.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from busmakes import *
from reg_data import REG_USE
from reg_hand import REG_HAND
ALL={**REG_USE,**REG_HAND}
import regliv
from bodies import BODIES,VARIANT,sorcn,sorc,irisle,irisline,crossway,MEASURED,city
def measured(fc,V,hf):
    """a body with a table of its own in bodies.py and a face in busface.py: the same way as buses.py"""
    T=dict(TYPES[V.pop("type",fc)]); V=city({k:v for k,v in V.items() if v is not None},{}); V["AX"]=[(m,"s" if i==0 else "t") for i,m in enumerate(V["AX"])]; G=body({**T,**V,"kind":fc,"HF":hf})
    o={**S,**dict(body=None,nose=None,mask=None,corner=None,band=None,fstripe=None,chin2=None,pod_ac=None),**regliv.paint_of(FAM,LIV,G)}; o["nose"]=o["nose"] or o["body"]; o["mirror"]=o["body"] if getattr(G,"mirbody",False) and o["mirror"]==S["mirror"] else o["mirror"]; return rows(spec(G,o))
def one(q):
    if MEASURED.get(q[0]) and (V:=MEASURED[q[0]](FAM,q[1],len(q[3]),q[6])): return measured(q[0],V,q[7])
    fc,B,AX,DR,AC,h,gas,hf=q; hf=hf or (fc=="irb" and "/irisbus_crossway_1" in "/"+FAM.split("/")[1]); T=dict(TYPES[fc if fc in TYPES else "cw"]); r0=AX[1]; md=[b for a,b in DR if 2.5<b<r0]; x0=(max(md) if md else r0-2.0)+.12
    if hf: T.update(T.get("high",{})); z1=T.get("hi",1.47); bz=([0,.28,2.25],[1.10,1.14,z1]) if fc in("cw","cw24") else ([0,9],[z1,z1])
    else: lo,z1=T["BZ"],T.get("hi",1.41); bz=([0,.30,.95,1.75,x0,max(x0+.5,r0-.25)],[lo-.17,lo-.16,lo-.10,lo,lo,z1]) if fc in("cw","cw24","irb") else T["bzf"](x0,r0,B) if "bzf" in T else ([0,9],[lo,lo])
    if fc=="cn": bz=([0,.18,1.75,2.0],[1.36,1.40,1.67,1.70]); z1=1.70; T["old"]=hf; d=[q for q in DR if 2.5<q[1]<r0]; flat=hf or FAM=="mhd-havirov/sor_bng_10_5"; T["hump"]=None if flat or not d else (d[-1][0]-.15,d[-1][1]+.05,.20)
    elif fc in("icn","icn25"): bz=([0,.25,1.75],[1.06,1.10,1.30]); z1=1.30
    if fc not in("cw","cw24","irb","cn","icn","icn25","se4","se5"): bz=None; z1=T["BZ"]                # the makes of busmakes.py: one straight edge
    if fc in("lc","lr","gt","gt5","to","ev","iz","iz8","tl","fut","bl","mb","il"): bz=([0,.35,1.85,2.45],[1.20,1.26,1.26+.45*(z1-1.26),z1]); T["drv"]=(.72,1.95,1.50)      # coaches: the driver's window drops below the passengers' line
    q_=(crossway(FAM,B,len(DR),gas) if fc in("cw","cw24") and not hf else None) or BODIES.get(("cw" if fc=="cw24" else fc,B,len(DR),"gas" if gas else "",("pro" if "crossway_pro" in FAM else "high") if hf else ""))                      # measured on photographs
    if fc=="cn": q_=(sorc(FAM,gas,(AC or (0,0))) if hf else sorcn(FAM,len(DR),gas,(*(AC or (0,0)),.95 if gas else .80,.50 if gas else .17))); bare=not AC
    if fc=="cn": z1=1.715 if hf else 1.47
    if fc=="irb": q_=irisline(B,False,DR[1][1]-DR[1][0]>1.1) if hf else irisle(FAM,B,len(DR))
    if q_:
        q_={**q_,**VARIANT.get(f"{FAM}/{LIV}",{})}
        B,AX=q_["B"],q_["AX"]; DR=tuple(d[:2] for d in q_["DR"]); T["leaves"]={d[0]:d[2] for d in q_["DR"]}; bz=q_["bz"]; T.update(WR=q_["R"],WL=q_["L"],SR=q_["SR"],SL=q_["SL"],slide=q_.get("slide",(2.32,2.57)),hop=0,sash=q_.get("drv"),**(dict(hump=q_["hump"],rear=q_["rear"],band=q_["band"],cnd="full" if FAM=="dpp/sor_bn_12" else "panel",film="all" if "_12_3" in FAM else "roof" if f"{FAM}/{LIV}"=="odis/sor_cn_12/transdev" else None) if fc=="cn" else {}),sash_end=q_["L"][0][1],sash_sill=1.80 if hf else 1.53,drv=None,GR=q_.get("grille"),VL=q_.get("vent"),pro="crossway_pro" in FAM,**(dict(mir=lambda c:ears(c,out=1.42,fwd=.02,z=(2.25,2.78),arm=(.35,1.18,3.02),size=(.12,.20))) if "crossway_pro" in FAM else {}),**({"reds":list(q_["pid"])} if "pid" in q_ else {}),bzR=q_.get("bzR")); AC=q_["AC"][:2]; W_AC,h=q_["AC"][2:]; AC=() if fc=="cn" and bare else AC
    parts=[] if not AC else [(*AC,W_AC if q_ else .98 if gas else .90,h+(0 if q_ else .06 if gas else .02),"gas" if gas and fc=="cn" else "fair" if gas else "ac")]+[(a,b,w,h_,"fair") for a,b,w,h_ in (q_ or {}).get("EXTRA",())]; T.pop("high",None); T.pop("bzf",None)
    G=body({**T,"B":B,"J":(),"AX":[(m,"s" if i==0 else "t") for i,m in enumerate(AX)],"DR":DR,"parts":parts,"kind":fc,"bz":bz,"HF":hf,**({"BZ":z1} if (hf and fc in("cw","cw24","irb","cn")) or fc in("cn","icn","icn25") else {})}); o={**S,**dict(body=None,nose=None,mask=None,corner=None,band=None,fstripe=None,chin2=None,pod_ac=None),**regliv.paint_of(FAM,LIV,G)}
    if fc=="cn" and len(o["low"])==2 and .55<o["low"][0][0]<1.15: o["low"]=[(.99 if hf else .937,o["low"][0][1]),o["low"][1]]      # the painters follow the moulding
    if T.get("deck"):                                                       # the lower deck of a double-decker
        z0,z1_=T["deck"]; la=o.get("late")
        def late(p,m,x,z,R,Lf,la=la):
            p.put(p.flank&(z>z0-.08)&(z<z1_+.08)&(m>.5)&(x>3.6),BLK,.42); p.glass(p.flank&(z>z0)&(z<z1_)&(m>2.3)&(x>3.8)&(np.mod(m,1.45)>.07),True); la and la(p,m,x,z,R,Lf)
        o["late"]=late
    o["nose"]=o["nose"] or o["body"]; return rows(spec(G,o))
go([x for q in ALL[f"{FAM}/{LIV}"] for x in one(q)])

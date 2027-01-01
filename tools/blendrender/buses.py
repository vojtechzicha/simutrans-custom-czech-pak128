# Every city bus and trolleybus that is no SOR NS: one script, the body by FAMILY from bus_data.USE, the measures in busface.TYPES, the paint from the palette there or from busliv.TOWN.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from busface import *
import busliv, buslogo, regliv
from busmakes import TYPES
from bus_data import PAL,VAR,USE,EXTRA
def main():
    face,vs,pal=(EXTRA.get(FAM) or USE.get(f"{FAM}/{LIV}") or EXTRA[f"{FAM}/{LIV}"])[:3]; kind="".join(c for c in face if c.isalpha()); R_=[]; lens=[]
    for v in (vs if len(set(vs))>1 else vs[:1]):
        V=dict(VAR[v]); T=dict(TYPES[face if face in TYPES else kind]); poles=V.pop("poles",None); rack=V.pop("rack",None); V["AX"]=[(m,"s" if i==0 or (i==2 and False) else "t") for i,m in enumerate(V["AX"])]; V["parts"]=list(V["parts"])+([(rack[0],rack[1],.82,rack[2],"rack")] if rack else [])
        G=body({**T,**V,"kind":kind,"EL":poles is not None or T.get("EL",False),**TUNE.get(v,{})}); o=convert(PAL[pal],G,buslogo.D) if pal in PAL else {**S,**dict(body=None,nose=None,mask=None,corner=None,band=None,fstripe=None,chin2=None,pod_ac=None),**(regliv.paint_of(FAM,LIV,G) if pal=="reg" else busliv.TOWN[LIV](G))}
        o["nose"]=o["nose"] or o["low"][-1][1]; o.update(FIX.get((pal,kind),{})); pal=="dpmb_27tr" and o.update(extra=lambda p,m,x,z,R,Lf,G=G:buslogo.black27(p,m,x,z,R,Lf,G)); R_+=rows(spec(G,o))
    go(R_)
# corrections of single bodies and palettes after photographs
TUNE={}
_KB,_KG,_KT,_W=[tone(c) for c in ((20,144,234),(58,162,104),(6,176,204),(246,246,246))]
FIX={("kv_uw","uw"):dict(fstripe=[(-1.3,-.85,_KT),(-.85,-.55,_KG),(-.55,-.42,_W),(-.42,.42,_KB),(.42,.55,_W),(.55,.85,_KG),(.85,1.3,_KT)]),
     ("kv_uw18","uw"):dict(fstripe=[(-1.3,-.35,_KG),(-.35,-.18,_W),(-.18,.60,_KB),(.60,1.3,_W)]),
     ("cheb_uw","uw"):dict(fstripe=[(-.40,-.22,tone((214,32,48))),(-.10,.35,tone((214,32,48)))]),
     ("tabor_uwc","uw"):dict(fstripe=[(-1.3,0,(24,25,27)),(0,1.3,tone((245,96,28)))])}
if __name__=="__main__": main()

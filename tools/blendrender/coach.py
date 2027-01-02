# Coaches hauled by locomotives, drawn from the tables in coach_data.py (openings in metres off side drawings in scale). One model for all: the body of
# the type (UIC-Z, UIC-Y, UIC-X), its windows, doors, ventilators or air conditioning, bogies, gangways; the liveries as rules (ČD, RegioJet, MÁV,
# PKP, ZSSK) or as bands from the table. The end walls stand 0.25 m behind the buffer faces and the rubber gangways reach them (see m84x.py).
# u = metres from the left end as the side is seen, m = metres from the front buffers, s = from the nearer ones.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loco import *
import coach_data as CD_
W_=.25                                                                     # end wall behind the buffer faces
SECS=dict(z=section([(.92,1.395),(1.25,1.412),(3.10,1.412),(3.40,1.385)],4.05,2.7),y=section([(.92,1.40),(1.25,1.412),(3.05,1.412),(3.32,1.385)],4.05,2.3),x=section([(.92,1.395),(1.25,1.412),(3.05,1.412),(3.35,1.385)],4.05,2.2),db=section([(.92,1.395),(1.25,1.412),(3.05,1.412),(3.40,1.38)],4.05,2.5))
ENDS=dict(z=([.92,3.45,3.8,4.0,4.05],[0,0,.04,.16,.5],.26,3.2,0),y=([.92,3.28,3.5,3.7,3.9,4.0,4.05],[0,0,.12,.34,.72,1.1,1.6],.46,2.6,0),x=([.92,3.30,3.55,3.75,3.92,4.01,4.05],[0,0,.12,.36,.78,1.2,1.7],.42,2.7,0),db=([.92,3.42,3.75,3.98,4.05],[0,0,.06,.24,.7],.30,3.0,0))
t_=lambda c,k=.90: tuple(int(v*k) for v in (((c>>16)&255,(c>>8)&255,c&255) if isinstance(c,int) else c))          # a colour off a table: the light brightens it
RUB=(30,32,35); ALU=(158,163,166); FROST=(150,160,166); YELL=(232,186,34)
def klass(p,q,u,c,d,col,back,z1=3.21):
    """the class as it stands on the coaches of today: the figure with two rows of small signs under it, a column 30 cm wide"""
    digit(p,q,u,p.z,c,d,col,z1-.46,z1); m=tuple(int(.55*a+.45*b) for a,b in zip(col,back))
    for k in (.56,.72): p.put(q&(np.abs(u-c)<.15)&(np.abs(u-c)>.02)&(np.abs(p.z-z1+k)<.055),m)
def door(p,q,a,a0,a1,style,col,joint=(44,47,52),z0=.92,z1=3.16,win=(2.0,2.94),lit=True):
    """a door from a0 to a1 along a: plug and swing one leaf, fold two halves, dbl two leaves"""
    if style in("fold","wing"): p.put(q&(a>a0)&(a<a1)&(p.z<1.16),(30,31,33),.8); z0=1.16 if style=="fold" else 1.08      # the steps begin under it
    d=q&(a>a0)&(a<a1)&(p.z>z0-.02)&(p.z<z1); col is not None and p.put(d,col,.4); e=np.minimum(a-a0,a1-a); p.put(d&((e<.045)|(p.z>z1-.045)),joint); c=(a0+a1)/2; h=(a1-a0)/2
    if style=="dbl": p.put(d&(np.abs(a-c)<.03),joint); [p.win(q,a,x-h*.26,x+h*.26,*win,.12,frame=.035,fcol=RUB,lit=lit) for x in (c-h/2,c+h/2)]
    elif style=="fold": p.put(d&(np.abs(a-c)<.022),joint); [p.win(q,a,x-h*.25,x+h*.25,*win,.08,frame=.03,fcol=RUB,lit=lit) for x in (c-h/2,c+h/2)]
    elif style=="wing": p.win(q,a,c-h*.40,c+h*.40,win[0]-.02,win[1]+.08,.10,frame=.035,fcol=RUB,lit=lit)          # the narrow swing door of the old Y coaches
    else: p.win(q,a,c-h*.52,c+h*.52,win[0]-.1,win[1],.14,frame=.035,fcol=RUB,lit=lit)
def window(p,q,a,w,z,frame=.05,fcol=RUB,frost=FROST,bar=None):
    """one window of a table"""
    a0,a1,k=w[:3]; z0,z1=(w[3],w[4]) if len(w)>4 and w[3] is not None else z
    if k=="h": z0=max(z0,z1-.55)
    if k in("f","v") and len(w)<5: z0=z0+(.12 if k=="f" else 0)
    p.win(q,a,a0+.03,a1-.03,z0,z1,.09,frame=frame,fcol=fcol,lit=k not in "fex"); i=q&rr(a,p.z,a0+.03,a1-.03,z0,z1,.09)
    if k in "fe": p.put(i,frost,.3)
    if k=="v": p.put(i&(p.z>z0+.5),frost,.3)
    if k=="x": p.put(i,(58,64,70),.2)
    b=bar or fcol
    if k=="m": p.put(i&(np.abs(a-(a0+a1)/2)<.05),b)
    if k=="t": p.put(i&(np.abs(p.z-(z1-.30))<.032),ALU if sum(fcol)>150 or fcol==RUB else (74,80,92),.4)
    if k=="p": p.put(i&(np.abs(a-(a1-.44))<.035),b)
    if k in "de": p.put(i&(np.abs(p.z-(z0+z1)/2)<.040),ALU if k=="d" else fcol,.4)                # the upper half slides down
def digit(p,q,u,z,c,d,col,z0=2.14,z1=2.80):
    """the class: 1 or 2, drawn in strokes"""
    h=z1-z0; w=h*.30; t=.055
    if d==1: p.put(q&(np.abs(u-c-.03)<t)&(z>z0)&(z<z1),col); p.put(q&(np.abs((z1-z)-(c-u)*1.1-.02)<t*1.2)&(u<c+.02)&(u>c-w),col)
    else: k=z1-w; p.put(q&(np.abs(np.hypot(u-c,z-k)-w+.03)<t)&((z>k)|(u>c)&(z>k-w*.7)),col); p.put(q&(np.abs((u-c+w*.9)-(z-z0)*(w*1.55/(h-w)))<t*1.25)&(z>z0)&(z<k-w*.4),col); p.put(q&(np.abs(u-c)<w)&(z>z0)&(z<z0+2*t),col)
CD_MAX=[26.4]
def text(p,q,u,z,m,col):
    """a mark of a table: solid, strokes of lettering or a small picture"""
    a,b,z0,z1=m[:4]; o=m[5] if len(m)>5 else {}; w=q&(u>a)&(u<b)&(z>z0)&(z<z1)
    if "bitmap" in o and FAM.startswith("mav"):
        k=max(0,.85-a)-max(0,b-CD_MAX[0]+.85); a,b=a+k,b+k; c,d=(a+b)/2,(z0+z1)/2; h=min((z1-z0)/2,.42); d=min(d,2.70)
        if (b-a)/(z1-z0)>3.2: [p.put(q&(np.abs(np.hypot(u-c-e*h*1.5,z-d+h*.2)-h*.78)<.055),col) for e in (-1,1)]; p.put(q&(np.abs(z-d-h*.5)<.05)&(np.abs(u-c)<h*1.1),col); p.put(q&(np.abs(np.abs(u-c)-h*.6-(d+h*.5-z)*.7)<.05)&(np.abs(z-d)<h*.5),col)
        elif (b-a)/(z1-z0)<1.4: [p.put(q&(np.abs(u-c-e*.3)<.07)&(np.abs(z-d)<h),col) for e in (-1,1)]; p.put(q&(np.abs(u-c+.3)<.20)&(z>d+h*.2)&(z<d+h),col); p.put(q&(np.abs(u-c-.3)<.14)&(z>d),col)
        else: p.put(q&rr(u,z,a,b,z0+h*.5,z0+h,.06),col); p.put(q&(np.hypot(u-a-.35,z-z0-h*1.35)<.2),col); [p.put(q&(np.abs(u-k)<.06)&(z>z0)&(z<z0+h*.6),col) for k in (a+.1,b-.1)]
        return
    if "bitmap" in o:
        R_=o["bitmap"]; n=max(map(len,R_)); fi=np.clip((z1-z)/(z1-z0)*len(R_)-.5,0,len(R_)-1); fj=np.clip((u-a)/(b-a)*n-.5,0,n-1); i=np.minimum(fi.astype(int),len(R_)-2) if len(R_)>1 else 0*fi.astype(int); j=np.minimum(fj.astype(int),n-2)
        for c,v in o["legend"].items():                                     # smooth outlines out of the coarse table
            M=np.array([[float(x==c) for x in r.ljust(n,".")] for r in R_]); M=np.vstack([M,M[-1:]]) if len(R_)==1 else M; k=np.ones((3,3)); g=np.pad(M,1,mode="edge"); M=sum(g[1+e:g.shape[0]-1+e,1+d:g.shape[1]-1+d]*(1.0 if e==d==0 else .34 if e*d==0 else .12) for e in (-1,0,1) for d in (-1,0,1))/2.84
            y,x=fi-i,fj-j; p.put(w&((M[i,j]*(1-y)*(1-x)+M[i+1,j]*y*(1-x)+M[i,j+1]*(1-y)*x+M[i+1,j+1]*y*x)>.44),t_(v))
    elif "text" in o: p.word(w,u,a,b,z0+.04,z1-.04,col,size=max(.06,(z1-z0)*.28),much=.44)
    else: p.put(w&(rr(u,z,a,b,z0,z1,.07)),col)
# ---------------------------------------------------------------- the types
def spec():
    """(name or data) of every row -> dict: L, prof, openings of both sides, equipment"""
    o=[]
    if FAM in CD_.ROWS and FAM.startswith("ceske"):
        for id in CD_.ROWS[FAM]:
            base,_,turn=id.partition("-"); T=CD_.CD[base]; o.append(dict(T,kind="cd",name=base,turn=turn,prof=T["roofp"],wz=T.get("wz",(2.10,3.02)),bog=3.7))
    elif FAM in CD_.ROWS:
        for id in CD_.ROWS[FAM]:
            t,ex=CD_.RJ_CARS[id]; T=dict(CD_.RJ[t],**ex); T.setdefault("doors",[(.5,1.4),(24.98,25.88)]); T["roof"] in("euro","astra") and T.setdefault("ribs",CD_.RIBJ); b=T.get("band",(1.95,3.10)); o.append(dict(T,L=26.4,kind="rj",name=id,prof={"euro":"z","db":"db","astra":"z","ux":"x"}[T["roof"]],wz=(b[0]+.12,b[1]-.12),bog=3.7,vents=T["roof"]=="ux",ac=[]))
    else:
        for i,T in sorted(CD_.COACH[FAM].items()): T=dict(T,**CD_.MORE.get((FAM,i),{})); o.append(dict(T,cls=1 if T.get("one") or any(b[2] in(0xebc40f,0xf2cf0a) for P in (v[i] for k,v in CD_.PAINT.items() if k==(FAM,LIV) and i in v) for b in P.get("bands",())) else 2,kind="tab",row=i,name=f"{FAM}{i}",prof="y" if T["L"]<25 else ("x" if T.get("roof_end_m",0)>.5 else "z"),wz=T.get("win_z",(1.95,3.05)),bog=T.get("bogies",(3.55,))[0]))
    return o
def sides(S):
    """windows and doors of side a (y > 0) and b, both from the left as seen"""
    L=S["L"]; f=lambda l:[(round(L-w[1],2),round(L-w[0],2))+tuple(w[2:]) for w in l]; win=[tuple(w) for w in S["win"]]; dr=[tuple(d) for d in S["doors"]]
    if S["kind"]=="cd" and S.get("turn")=="rear": win,dr=f(win),f(dr)
    return (win,dr),(list(S.get("winb") or f(win)),list(S.get("doorsb") or f(dr)))
def extras(S,a):
    """the numbers of the class, the framed signs and the lift door of one side, from its left as seen; None = the coach has not been measured for them"""
    L=S["L"]; k="" if a else "b"; num=(S.get("numo") if LIV=="obb" and S.get("numo") else S.get("num")) if S["kind"]=="cd" or "texts" in S else None; n=None if num is None else list(num) if a else list(S.get("numb") or [round(L-c,2) for c in num])
    g=list(S.get("signs",())); g=g if a else list(S.get("signsb") or [(L-w[1],L-w[0],*w[2:]) for w in g]); l=S.get("liftdoor"); l=l and (l if a else (L-l[1],L-l[0])); return n,g,l
def bicycle(p,q,x,y,col,t=.065):
    """two wheels, the frame, saddle and handlebar; x, y = -1 .. 1 across the sign"""
    seg=lambda a,b,c,d: p.put(q&(np.hypot(x-a-np.clip(((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2),0,1)*(c-a),y-b-np.clip(((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2),0,1)*(d-b))<t),col)
    [p.put(q&(np.abs(np.hypot(x-e*.47,y+.22)-.27)<.06),col) for e in (-1,1)]; seg(-.47,-.22,-.18,.22); seg(-.18,.22,.30,.22); seg(-.10,-.22,.30,.22); seg(-.47,-.22,-.10,-.22); seg(.47,-.22,.24,.46); seg(.24,.46,.42,.50); seg(-.10,-.22,-.24,.40); seg(-.36,.42,-.12,.42)
def poly(p,q,u,z,pts,col):
    """a figure given by its corners (metres along the side, height)"""
    w=q&(u>min(a for a,_ in pts))&(u<max(a for a,_ in pts)); U,Z=u[w],z[w]; N=np.zeros(len(U),bool)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]): N^=((y0>Z)!=(y1>Z))&(U<(x1-x0)*(Z-y0)/(y1-y0+1e-9)+x0)
    o=np.zeros(w.shape,bool); o[w]=N; p.put(o,col)
def sign(p,q,u,z,a,b,k,zc=2.78,col=(214,218,221)):
    """a pictogram in a white frame: wheel(chair), bike, cup"""
    c=(a+b)/2; w=(b-a)/2; x=(u-c)/w; y=(z-zc)/w; fr=q&(np.maximum(np.abs(x),np.abs(y))<1)&(np.maximum(np.abs(x),np.abs(y))>.84); p.put(fr,col)
    if k=="wheel": p.put(q&(np.abs(np.hypot(x-.02,y+.24)-.36)<.10)&((y<-.1)|(x<-.1)),col); p.put(q&(np.abs(x+.10)<.10)&(y>-.25)&(y<.40),col); p.put(q&(np.hypot(x+.10,y-.56)<.14),col); p.put(q&(np.abs(y+.22)<.09)&(x>-.1)&(x<.36),col)
    elif k=="bike": bicycle(p,q,x,y,col)
    elif k=="bed": p.put(q&(np.abs(y+.15)<.11)&(np.abs(x)<.66),col); p.put(q&(np.abs(x+.62)<.08)&(y>-.5)&(y<.45),col); p.put(q&(np.abs(x-.62)<.08)&(y>-.5)&(y<.05),col); p.put(q&(np.hypot(x+.32,y-.22)<.19),col)
    elif k=="food":                                                         # knife and fork crossed, as on the WRmz 817
        for e in (1,-1): t=(x*e+y)/1.414; n=(y-x*e)/1.414*e; p.put(q&(np.abs(n)<.085)&(np.abs(t)<.84),col); p.put(q&(t>.16)&(t<.84)&(np.abs(n)<(.15 if e<0 else .20))&((e<0)|(t<.40)|(np.abs(np.mod(n+.20,.133)-.066)<.040)),col)
    elif k=="case": p.put(q&(np.abs(x)<.56)&(y>-.56)&(y<.28),col); p.put(q&(np.abs(x)<.24)&(y>.28)&(y<.52)&~((np.abs(x)<.13)&(y<.41)),col)
    elif k=="seat": p.put(q&(np.hypot(x-.02,y-.58)<.16),col); p.put(q&(np.abs(x+.36-(y+.1)*-.25)<.09)&(y>-.45)&(y<.45),col); p.put(q&(np.abs(y+.38)<.09)&(x>-.34)&(x<.30),col); p.put(q&(np.abs(x-.02)<.17)&(y>-.28)&(y<.38),col); p.put(q&(np.abs(x-.32)<.08)&(y>-.66)&(y<-.28),col)
    elif k=="pram": p.put(q&(np.hypot(x-.02,y-.02)<.50)&(y>.02)&~((x>.05)&(y>.10)),col); p.put(q&(np.abs(x-.02)<.50)&(np.abs(y+.06)<.14),col); p.put(q&(np.abs(y-.34-(x+.50)*-.5)<.07)&(x<-.34)&(x>-.72),col); [p.put(q&(np.abs(np.hypot(x-c_,y+.50)-.16)<.07),col) for c_ in (-.28,.34)]
    elif k=="cup": p.put(q&(np.abs(x+.05)<.34)&(y>-.50)&(y<.04),col); p.put(q&(np.abs(np.hypot(x-.34,y+.20)-.15)<.06),col); p.put(q&(np.abs(y+.62)<.06)&(np.abs(x)<.56),col); p.put(q&(np.abs(x+.05-.09*np.sin(y*9))<.07)&(y>.16)&(y<.66),col)
# ---------------------------------------------------------------- the liveries: a function paints the walls and returns what the rest needs
def najbrt(p,S,f,u,m):
    z=p.z; n1=LIV in("najbrt1","najbrtbd1"); inv=S.get("inv"); bd=LIV.startswith("najbrtbd"); p.put(z>0,SKY)
    if LIV=="najbrtwrbila": p.put(z>0,(226,229,231)); p.put((z>1.80)&(z<1.93),NAVY); return dict(roof=(128,130,128),edge=3.34,door=TBLUE,skirt=(56,58,62),ends=(226,229,231),logo=NAVY,num=NAVY,wf=RUB,first=3.19)
    if inv: p.put((z>1.96)&(z<3.34),(15,35,82))                            # sleepers, couchettes, bistros: the wall in the dark blue of the roof
    else: p.put(z<1.96,NAVY)
    p.put(z<1.79,(206,210,213) if not bd else SKY); inv and p.put((z<1.96)&(z>1.79),SKY)
    n1 or p.put((z>3.20)&(z<3.34),(206,210,213))
    return dict(roof=(104,104,98) if n1 else NAVY,edge=3.34 if not n1 else 3.26,door=TBLUE if not bd else TBLUE,skirt=(56,58,62) if S.get("skirt")!="grey" else (122,126,128),ends=S.get("endcol") or ((15,35,82) if inv else SKY),plain=n1,wall=(15,35,82) if inv else SKY,apron=S["apcol"] if S.get("apcol") else (26,44,98) if (FAM.endswith("uicz") or S.get("skirt")=="navy") and not n1 and S.get("skirt")!="grey" else None,logo=NAVY if not bd else (224,228,230),num=(224,228,230),wf={"w":(206,210,212),"k":(20,21,23),"b":(32,100,168)}.get(S.get("frame"),RUB),first=3.20)
def zelenobila(p,S,f,u,m):                                                 # ČD of the 1990s: green round the windows, pale below
    z=p.z; G=(34,92,66); p.put(z>0,G); p.put((z<1.90)&f,(206,208,196)); p.put((z<1.06)&f,G); return dict(roof=(122,124,118),edge=3.30,door=G,skirt=(50,52,52),ends=G,logo=(44,60,52),num=(222,224,214),wf=(156,162,160),first=3.14)
def obb(p,S,f,u,m):                                                       # the coaches ČD took over in ÖBB colours ("Bmz 232 ČD 2019 00"): light above, grey below, a red line along the sole bar, red roof, the ČD logo in black
    z=p.z; p.put(z>0,(206,204,199)); p.put(z<1.86,(160,168,171)); p.put(z<1.10,(184,34,42)); return dict(roof=(172,58,54),edge=3.44,door=(198,197,193),joint=(96,98,100),skirt=(66,69,73),ends=(128,130,130),logo=(30,32,36),num=(228,230,232),wf=(20,21,23),first=3.24)
def regiojet(p,S,f,u,m):
    z=p.z; Y=(238,170,24); B=(40,44,48); b0,b1=S.get("band",(1.95,3.10)); as_=S["roof"]=="astra"; e=3.66 if as_ else {"z":3.62,"db":3.40,"x":3.34}[S["prof"]]; p.put(z>0,Y); p.put((z>b0)&(z<b1),B); p.put(~f&(p.ay<1.17),B); p.put(~f&(z>b0)&(z<b1),B); p.put((z>e)&as_,(92,97,101)); p.seam((z>3.1)&(z<e)&as_&(np.mod(z,.13)<.02),.8)
    rf=dict(dark=(86,91,95),light=(160,166,169),red=(146,32,38))["red" if LIV=="zlutacervenastrecha" else S["rc"]]; rf=(68,76,86) if as_ else rf; return dict(roof=rf,edge=e,door=(160,166,170),skirt=(62,66,70) if S["skirt"]=="dark" else (134,140,143),ends=Y,keep=True,logo=None,num=(224,226,226),wf=(26,28,31),first=None,rj=True,frost=(132,142,148))
def leo(p,S,f,u,m):
    """DB's InterCity without its red stripe, orange doors; measured on "20260724 Leo Express Intercity 1 Wagen Avmmz 106.1" and "Bpmmbz 285.3" """
    z=p.z; p.put(z>0,(200,198,188)); p.put(f&(z>1.44)&(z<1.76),(186,184,176)); O_=(226,104,34); K=(50,52,56); a=S.get("leo",2.82); q=f
    p.put(q&(u>a-.02)&(u<a+.48)&(np.abs(z-1.22-(u-a)*.66)<.060),O_); [p.put(q&(np.hypot(u-a-b,z-c)<.068),O_) for b,c in ((.02,1.90),(.20,1.84),(.38,1.72))]
    letters(p,q,u,z,a+.52,1.66,.30,"leo",K,.66,0,1); letters(p,q,u,z,a+.52,1.22,.32,"express",K,.50,0,1)
    if S.get("cls")==1: p.word(q&(p.y>0),u,5.4,6.95,1.40,1.60,K,size=.06,much=.5)
    p.word(q,u,19.4,21.4,1.50,1.66,O_,size=.055,much=.45); e=np.minimum(u,S["L"]-u); S.get("cls")==1 and p.thin(q&(u>.18)&(u<.42)&(z>2.45)&(z<3.20),YELL)
    for k,c in S.get("leogear",()):
        for h in (f&(p.y>0),f&(p.y<0)):
            if k=="grille": g=h&rr(u,z,c[0],c[1],1.28,1.62,.08); p.put(g,(84,76,62)); p.seam(g&(np.mod(u,.12)<.05),.7)
            if k=="screen": p.put(h&rr(u,z,c[0],c[1],1.26,1.66,.03),(150,150,146)); p.put(h&rr(u,z,c[0]+.07,c[1]-.07,1.34,1.58,.02),(34,32,36))
            if k=="wheel": sign(p,h,u,z,c-.20,c+.20,"wheel",2.30,K)
    return dict(roof=(106,110,120),edge=3.42,door=(226,104,34),skirt=(140,144,146),apron=(178,177,168),low=(188,186,178),ends=(190,190,184),wall=(200,198,188),logo=None,num=(58,61,64),wf=RUB,frost=(112,124,130),first=None)
def dbic(p,S,f,u,m):                                                       # DB InterCity, as the open coaches still run for RegioJet
    z=p.z; p.put(z>0,(200,203,203)); p.put(f&(z>1.66)&(z<1.86),(186,28,34)); return dict(roof=(92,97,100),edge=3.42,door=(200,203,203),skirt=(126,130,133),ends=(200,203,203),logo=None,num=(58,61,64),wf=RUB,first=None)
def nightjet2(p,S,f,u,m):                                                  # Nightjet since 2024: black band, the red stripe wider at the ends, blue doors with white bars
    z=p.z; B=(34,38,92); L=S["L"]; e=np.minimum(u,L-u); p.put(z>0,B); p.put(f&(z>1.90)&(z<3.14)&(u>1.7)&(u<L-1.7),(24,25,29)); p.put(f&(z>1.70-.34*np.clip((3.4-e)/2.0,0,1))&(z<1.84),(196,48,48))
    p.word(f,u,7.0,9.4,1.24,1.44,(206,208,216),size=.08,much=.54); p.word(f,u,18.0,20.6,1.22,1.46,(206,208,216),size=.09,much=.54); return dict(roof=(150,153,156),edge=3.42,door=B,joint=(206,208,212),skirt=(66,69,73),ends=(40,42,52),logo=None,num=(206,208,216),wf=(24,25,29),first=None,bars=True)
def _obb(p,q,u,z,x,z0=1.38,h=.33): letters(p,q,u,z,x,z0,h,"OBB",(206,44,44),.78); [p.put(q&(np.hypot(u-x-d,z-z0-h*1.16)<.035),(206,44,44)) for d in (.07,.17)]
def njet(p,S,f,u,m):
    """Nightjet 2016, measured on "Nightjet Bmz 21-91 115-5", "ÖBB Bmz 21-91 177", "ÖBB Bcmz 59-91 210", "ÖBB (BTEX) Bvcmbz 59-90 019" (Bruxelles-Midi): the red line with a thin grey one under the windows"""
    z=p.z; B=(36,44,116); R=(206,44,44); G=(150,154,162); p.put(z>0,B); p.put(f&(z>1.79)&(z<1.93),R); p.put(f&(z>1.71)&(z<1.785),G)
    for q,k in ((f&(p.y>0),"texts"),(f&(p.y<0),"textsb")):
        for t,a,b in S.get(k) or S.get("texts",()):
            if t=="obb": _obb(p,q,u,z,a)
            elif t=="nightjet": letters(p,q,u,z,a,1.16,.50,"nightjet",(138,142,172),(b-a)/8/.50*.83)
            elif t=="grille": g=q&rr(u,z,a,b,1.24,1.56,.07); p.put(g,(56,58,74)); p.seam(g&(np.mod(u,.17)<.085),.7)
            elif t=="beige": g=q&rr(u,z,a,b,1.27,1.50,.05); p.put(g,(150,146,134)); p.seam(g&(np.mod(u,.17)<.085),.75)
            elif t=="hatch": p.put(q&rr(u,z,a,b,1.20,1.56,.07)&~rr(u,z,a+.04,b-.04,1.24,1.52,.05),(88,92,128))
            elif t=="wheel": sign(p,q,u,z,a,b,"wheel")
            else: p.word(q,u,a,b,1.46,1.63,(206,210,222),size=.065,much=.52)
    return dict(roof=(176,181,184),edge=3.42,door=(196,200,204),joint=(66,70,92),skirt=(66,69,73),apron=(122,125,127),ends=(52,54,62),wall=B,logo=None,num=(206,210,222),big=True,wf=S.get("wfr",RUB),frost=(132,140,156),first=None,overdoor=[(1.79,1.93,(0xCE<<16)|0x2C2C),(1.71,1.785,0x969AA2)],low=B)
def obbic(p,S,f,u,m):
    """the grey and red of ÖBB's InterCity coaches, measured on "ÖBB Bmpz 29-91 135, abgestellt im Bahnhof Lienz", compared with "ÖBB 19-91.5 Matzleinsdorf" and "ADbmpsz Wien Hbf" """
    z=p.z; p.put(z>0,(198,200,199)); p.put(z>1.90,(142,147,150)); p.put(z>3.28,(184,190,194)); p.put(z<1.13,(184,42,44))
    for q,k in ((f&(p.y>0),"texts"),(f&(p.y<0),"textsb")):
        for t,a,b in S.get(k) or S.get("texts",()):
            if t=="obb": _obb(p,q,u,z,a,1.36,.34)
            elif t=="grille": g=q&rr(u,z,a,b,1.24,1.60,.08); p.put(g,(52,55,58)); p.put(g&rr(u,z,a+.05,b-.05,1.29,1.55,.05)&(np.mod(u,.15)<.085),(168,172,172))
            elif t=="blue": p.put(q&(u>a)&(u<b)&(z>1.99)&(z<2.11),(44,44,120))
    return dict(roof=(184,62,58),edge=3.42,door=(198,200,199),joint=(50,53,57),skirt=(66,69,73),apron=(92,97,100),ends=(104,108,112),wall=(198,200,199),logo=None,num=(232,234,234),big=True,wf=(26,27,30),frost=(108,120,124),first=3.24,foot_=(104,108,112),overdoor=[(1.90,3.2,0x8E9396),(.94,1.13,0xB82A2C)],low=(150,154,156))
def rdc(p,S,f,u,m):
    """RDC's blue couchettes, measured on "20260724 Leo Express Liegewagen Bvcmz 248.5 LE 235" (white round the doors) and, for European Sleeper, on "20260407 Frankreich Paris Nord European Sleeper … 61805071109-1" """
    z=p.z; es=FAM.startswith("european"); B=(34,80,186) if not es else (28,76,150); W=(216,220,224); p.put(z>0,B); L=S["L"]
    for a in (7.4,15.16) if not es else (9.6,): letters(p,f,u,z,a,1.34,.30,"RDC",W,.72,0,1); p.word(f,u,a+.95,a+2.5,1.38,1.54,W,size=.055,much=.52)
    k=21.5 if S.get("sleeper") is None else 20.6; p.put(f&(np.abs(z-1.40)<.035)&(u>k-.3)&(u<k-.05),W); letters(p,f,u,z,k,1.34,.24,"Liegewagen" if S.get("sleeper") is None else "Schlafwagen",W,.56,0,1); g=f&rr(u,z,12.7,13.7,1.24,1.52,.08); p.put(g,(40,44,58)); p.seam(g&(np.mod(u,.12)<.05),.6)
    o=dict(roof=(146,147,141) if not es else (164,162,152),edge=3.42,door=B,joint=W if not es else (20,46,92),skirt=(52,54,58),low=B,ends=(30,64,150) if not es else (22,58,118),wall=B,logo=None,num=None,wf=(84,88,96) if not es else (168,170,166),first=None)
    return o if es else dict(o,dframe=(W,.17))
def euroex(p,S,f,u,m):
    """Euro-Express, wine red with cream lines that run on over the doors; measured on "European Sleeper w Euro Express Bvcmz 248.3 118-9" and "232-1", "Rotterdam CS 2025 06" """
    z=p.z; R=(138,30,68); C=(226,218,196); p.put(z>0,R); B=((3.33,3.45),(1.79,1.93),(1.71,1.745),(1.31,1.345),(1.01,1.27))
    for a,b in B: p.put(f&(z>a)&(z<b),C)
    if S.get("www"):                                                       # the name between the lines
        for a in S["www"]: letters(p,f,u,z,a+.46,1.33,.36,"Euro-Express",C,.50,.14); letters(p,f,u,z,a,1.36,.14,"www",C,.62,.14)
    return dict(roof=(128,34,68),edge=3.46,door=R,joint=(70,20,38),skirt=(58,56,56),low=R,ends=(118,26,60),wall=R,logo=None,num=None,wf=(104,24,52),frost=(150,140,146),first=None,overdoor=[(a,b,0xE2DAC4) for a,b in B[1:]])
SWOOSH=((2.1,3.50,.03),(3.0,3.06,.07),(4.3,2.64,.09),(4.9,2.48,.10),(6.3,2.16,.10),(8.1,2.04,.14),(9.3,2.03,.15),(10.6,2.12,.15),(11.9,2.31,.15),(12.9,2.49,.15),(13.8,2.69,.15),(14.5,2.85,.15),(15.2,3.13,.16),(16.1,3.31,.17),(16.9,3.41,.17),(17.5,3.34,.17),(17.78,3.05,.17),(17.69,2.68,.17),(17.48,2.20,.17),(17.47,1.88,.17),(17.95,1.66,.16),(18.6,1.74,.15),(19.5,1.98,.13),(20.1,2.20,.11),(21.3,2.58,.09),(22.0,2.82,.08),(22.7,3.08,.06),(23.8,3.50,.03))       # Euro-Express' ribbon: metres from the left, height, width
def euronew(p,S,f,u,m):
    """Euro-Express' new paint, read off the photograph of 56 80 50-71 118-9 (bahnbilder.de 1444474, 24 April 2026): a cream ribbon behind the windows that rolls over once, a crescent, stars, paler skies above it"""
    z=p.z; R=np.array((184,28,100.)); C=(238,228,182); p.put(z>0,tuple(R)); K=np.array(SWOOSH); t=np.arange(len(K)); T=np.linspace(0,len(K)-1,240); K=np.c_[[np.interp(T,t,np.convolve(np.r_[2*k[0]-k[1],k,2*k[-1]-k[-2]],(.12,.76,.12),"valid")) for k in K.T]].T
    w=f&(z>.95)&(z<3.52); U,Z=u[w],z[w]; D=np.full(len(U),9.); N=np.zeros(len(U),bool); best=np.zeros(len(U))
    def on(k): o=np.zeros(w.shape,bool); o[w]=k; return o
    for a,b in zip(K[:-1],K[1:]):
        d=b-a; q=np.clip(((U-a[0])*d[0]+(Z-a[1])*d[1])/(d[0]**2+d[1]**2),0,1); e=np.hypot(U-a[0]-q*d[0],Z-a[1]-q*d[1]); k=e<D; D[k]=e[k]; best[k]=a[2]+q[k]*d[2]
    n=int(np.argmax(np.where((K[:,0]>16)&(K[:,0]<17.6),K[:,1],0))); P=np.r_[K[n:,:2],[[23.8,3.6],[16.9,3.6]]]     # the pale sky: right of the roll, above the ribbon
    for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)): N^=((y0>Z)!=(y1>Z))&(U<(x1-x0)*(Z-y0)/(y1-y0+1e-9)+x0)
    pale=np.array((232,178,198.)); g=np.where(N,1-np.clip((U-18.4)/5.2,0,1)*.85,0); up=Z>np.interp(U,K[:n,0],K[:n,1]); g=np.where(~N&up&(U>11)&(U<17.3),np.clip(1-D/.75,0,1)*np.clip((U-11)/3,0,1)*.75,g); g=np.where(~N&~up&(U<13),.55*np.clip(1-np.hypot((U-8.6)/3.6,(Z-1.55)/.95),0,1),g)
    c=R+(pale-R)*g[:,None]; c=np.round(c/6)*6
    for v in np.unique(c,axis=0): p.put(on((c==v).all(1)),tuple(v))
    p.put(on(D<best/2),C); o=np.hypot(u-7.04,z-2.37); i=np.hypot(u-7.54,z-2.53); p.put(f&(o<.83)&(i>.812),C)
    for a,b,k in ((8.37,3.20,.13),(8.60,2.85,.19),(8.55,2.42,.10),(8.27,2.27,.09),(4.65,2.45,.12),(10.3,2.55,.11),(12.3,2.90,.16),(13.95,2.50,.12),(14.25,2.18,.08),(15.7,2.55,.17),(16.15,2.0,.14),(20.25,2.0,.12),(20.9,1.90,.08),(21.3,1.68,.22)):
        h=np.arctan2(u-a,z-b); p.put(f&(np.hypot(u-a,z-b)<k*(.42+.58*np.abs(((h*5/(2*np.pi))%1)-.5)*2)**1.0),C)
    for d in (0,.035): letters(p,f,u-d,z,1.74,1.30,.42,"COUCHETTE",C,.55); letters(p,f,u-d,z,9.9,1.33,.40,"www.Euro-Express.eu",C,.52)
    for d in (0,.03): letters(p,f,-z-d,u,-3.08,23.36,.22,"COUCHETTE",C,.66)                                                                                # the name once more, standing, beside the last window
    p.put(f&(z<1.0),(176,24,60)); n=S["row"]==1; return dict(roof=(168,170,172) if n else (134,46,86),edge=3.50,door=tuple(R),joint=(84,20,52),skirt=(58,56,56),low=(176,24,60),ends=(158,26,88),wall=tuple(R),logo=None,num=None,wf=(150,152,156) if n else (134,18,58),frost=(160,176,172),first=None)
def alex(p,S,f,u,m):
    """alex: the grey Z1 coaches ("Alex in Feldmoching - 2025-12 - p01") and the blue ABvmz ("Praha hlavní nádraží, Alex (01)", "Alex in Feldmoching - 2025-12 - p04"): an orange line, a pale lower body, three strokes and the name"""
    z=p.z; b=S["row"]==2; U=(28,116,150) if b else (116,119,122); W=(214,214,208); O_=(240,158,42); D=(46,58,74); p.put(z>0,U); p.put(f&(z<1.86),W); p.put(f&(z>1.78)&(z<1.93),O_); p.put(f&(z<1.02),U if b else (84,87,90)); p.put(f&(z>3.30),(206,209,210))
    for a in S.get("alex",(4.75,)):
        for k in (0,.13,.26): p.put(f&(np.abs(z-1.28-k)<.035)&(u>a)&(u<a+.34-k*.25),D if k else U if b else D)
        [letters(p,f,u-d,z,a+.46,1.22,.50,"alex",D,.52) for d in (0,.05)]
    if "fst" in S: a,b_=S["fst"]; p.thin(f&(z>3.16)&(z<3.29)&(m>a)&(m<b_),YELL)
    return dict(roof=(176,180,182),edge=3.44,door=U,joint=(40,44,50),skirt=(70,73,76),apron=(40,110,130) if b else (84,87,90),low=U,ends=(168,172,174) if not b else U,wall=U,logo=None,num=(226,228,228),wf=(176,178,178),frost=(150,160,164),first=None,overdoor=[(1.78,1.93,0xF09E2A)])
def steel(p,S,f,u,m):
    """the type P sleeper of Budd's stainless steel, measured on "20240722 … Schlafwagen 61 81 70 70 004-0 WLABee D-TRAIN 2": smooth round the windows, ribbed below, a yellow line, blue frames round the doors"""
    z=p.z; p.put(z>0,(186,188,186)); p.put(f&(z>3.28)&(z<3.36),(222,186,50)); q=f&(z<1.94)&(z>1.02); p.put(q,(178,180,178)); p.seam(q&(np.mod(z,.115)<.045),.66); p.put(f&(z<1.02),(38,46,78))
    return dict(roof=(112,106,96),edge=3.36,door=(206,206,200),joint=(36,50,110),dframe=((36,50,110),.09),skirt=(44,45,48),low=(150,152,150),ends=(150,150,146),wall=(186,188,186),logo=None,num=None,wf=(44,46,50),frost=(160,166,168),first=None)
def csd(p,S,f,u,m):
    """ČSD green, black sole bar with yellow lettering, aluminium window frames; measured on "RD 250817 stanice Mšeno, vůz KŽC 20-41 322" and "82-40 334" """
    z=p.z; G=(58,86,62); Y=(216,188,58); p.put(z>0,G); p.put(z<1.12,(34,36,35)); k=S.get("stripe"); L=S["L"]
    for a,b in ((3.95,5.9),(9.2,11.0),(11.3,14.9)): p.word(f,u,a,b,.98,1.08,Y,size=.045,much=.5)
    c=S.get("csd",12.32); letters(p,f,u,z,c-.25,1.62,.20,"CSD",Y,.72); p.put(f&(np.abs(u-c+.17)<.05)&(np.abs(z-1.865)<.025),Y); p.word(f,u,c-.62,c+.62,1.38,1.50,Y,size=.05,much=.62); p.word(f,u,c-.16,c+.16,1.20,1.31,Y,size=.05,much=.62)
    if k=="red": p.put(f&(m>1.55)&(m<12.1)&(z>3.14)&(z<3.28),(178,36,40)); p.word(f&(m>5.1)&(m<6.3),u,0,L,2.42,2.72,(216,186,40),size=.10)
    return dict(roof=(168,168,160),edge=3.40,door=G,joint=(34,48,35),skirt=(46,48,46),ends=G,wall=G,logo=None,num=Y,wf=(176,180,176),frost=(148,156,150),first=None,line=k=="yellow")
def table(p,S,f,u,m):
    T=CD_.PAINT[FAM,LIV][S["row"]]; z=p.z; a=p.y>0; p.put(z>0,t_(T["body"])); L=S["L"]
    for b in T.get("bands",()):
        z0,z1,c=b[:3]; o=b[3] if len(b)>3 else {}
        if "px" in o: h=.15*o["px"]; k=.15*o.get("below",0); z0,z1=(z1-k-h,z1-k) if z1 is not None else (z0+k,z0+k+h)
        q=f&(z>z0)&(z<z1); s=o.get("side"); q=q&a if s=="a" else q&~a if s=="b" else q
        if "x" in o: x0,x1=o["x"]; x0=-9 if x0 is None else x0; x1=99 if x1 is None else x1; w=u if s else np.where(a,u,L-u); q=q&(w>x0)&(w<x1)
        p.put(q,t_(c))
        if o.get("over",True): S.setdefault("over",[])
    g=lambda k,d: t_(T[k]) if T.get(k) is not None else d
    return dict(roof=g("roof",(120,124,126)),edge=min(S.get("eaves_m",3.40),3.42),door=g("door",t_(T["body"])),skirt=g("under",(50,52,55)),apron=(146,149,152) if FAM=="obb/nightjet" else None,ends=g("ends",t_(T["body"])),logo=None,num=None,wf=g("window_frame",RUB),frost=g("frost",FROST),first=None,marks=T.get("marks",()),joint=g("door_frame",(44,47,52)),overdoor=[b for b in T.get("bands",()) if not(len(b)>3 and b[3].get("over") is False)])
def _side(T,key,a):                                                        # the bands of one side out of the old pixel rows
    return [(b[3].get("x"),b[2]) for b in T["bands"] if len(b)>3 and b[3].get("below")==key and "px" in b[3] and b[3].get("side","a")==a]
FORK=[(.20,1.61),(.52,1.61),(1.03,2.49),(1.12,2.54),(1.47,3.08),(1.40,3.15),(1.33,3.12),(1.10,2.69),(1.03,2.68),(1.29,3.10),(1.23,3.16),(1.16,3.12),(.93,2.69),(.86,2.68),(1.11,3.11),(1.04,3.16),(.97,3.12),(.64,2.56),(.67,2.46)]
KNIFE=[(.84,1.63),(.98,1.60),(1.13,1.65),(1.27,1.88),(1.46,2.16),(2.05,3.13),(1.82,3.13),(1.58,3.01),(1.43,2.84),(1.20,2.43),(1.28,2.36),(.92,1.79)]
MUG=[(22.50,1.90),(23.13,1.91),(23.02,1.52),(22.92,1.36),(22.79,1.25),(22.27,1.24),(22.24,1.33)]
def dining(p,q,u,z,n,e,r):
    """MÁV's restaurant car, read off "61 55 88-71 004-1 WRRmz" in Keszthely and "001-7" (bahnbilder.de 1416057, 1380044): a big fork and knife at one end, a cup at the other; the same figures on the other side, which was not seen"""
    W=(214,217,214); B=(34,74,140); d=24.15 if n else 0; c=-18.76 if n else 0; at=(lambda a,b:(26.4-b,26.4-a)) if n else (lambda a,b:(a,b)); g=q&rr(u,z,.90+d,1.46+d,1.16,2.24,.02); p.seam(g,.82); poly(p,q,u,z,[(a+d,b) for a,b in FORK],W); poly(p,q,u,z,[(a+d,b) for a,b in KNIFE],W); p.put(q&(np.abs(u-1.18-d)<.035)&(z>1.08)&(z<2.35),(222,142,44))
    poly(p,q,u,z,[(a+c,b) for a,b in MUG],W); p.put(q&(np.abs(np.hypot((u-23.04-c)/.17,(z-1.67)/.25)-.84)<.18)&(u>22.98+c),W); poly(p,q,u,z,[(21.93+c,1.18),(23.14+c,1.18),(23.06+c,1.05),(21.97+c,1.05)],W)
    for a,b in (at(3.52,3.83),at(22.77,23.06)):                            # the boards with small signs
        i=q&rr(u,z,a,b,2.10,2.92,.05); p.put(i,(206,210,212)); i=q&rr(u,z,a+.035,b-.035,2.135,2.885,.03); p.put(i,(30,34,44) if a>3.3 and a<4 else B); m=(a+b)/2; p.put(i&(np.abs(np.abs(u-m)-.045)<.02)&(z>2.58)&(z<2.84),W); [p.put(i&(np.abs(np.abs(u-m)-.07)<.045)&(np.abs(z-k)<.045),(160,166,176)) for k in (2.28,2.44)]
    letters(p,q,u,z,e+(7.9 if n else 5.02),1.52,.24,"Etkezokocsi",B,.62,.30); [p.word(q,u,e+a,e+b,3.12,3.21,B,size=.05,much=.5) for a,b in ((6.1,7.4),(8.1,9.1),(10.0,11.8),(12.5,14.2))]; letters(p,q,u,z,r-1.28,1.20,.30,"U",(26,92,160),.66); letters(p,q,u,z,r-1.03,1.20,.30,"E",(40,150,186),.66)
def bigbike(p,q,u,z,a):
    """the bicycle on MÁV's Bbdpmz, over wall and window, its frame a green tick ("61 55 84-91 400-1", mavcsoport.hu gallery)"""
    d=0 if a else 18.98; W=(216,220,220); seg=lambda c,x0,y0,x1,y1,t,k: p.put(q&(np.hypot(u-d-x0-c*(x1-x0),z-y0-c*(y1-y0))<t),k)
    line=lambda x0,y0,x1,y1,t,k: seg(np.clip(((u-d-x0)*(x1-x0)+(z-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1),x0,y0,x1,y1,t,k)
    for c in (2.79,4.55): p.put(q&(np.abs(np.hypot(u-d-c,z-1.79)-.55)<.062),W); p.put(q&(np.hypot(u-d-c,z-1.79)<.10),W)
    line(2.79,1.79,3.05,2.24,.045,W); line(4.55,1.79,4.28,2.20,.045,W); line(4.55,1.79,4.15,1.68,.045,W); line(3.14,2.55,4.06,2.56,.055,W); line(3.14,2.55,3.24,2.97,.05,W); line(3.24,2.98,3.44,2.99,.05,W); line(4.06,2.56,4.12,2.72,.05,W); line(3.84,2.75,4.17,2.78,.065,W); line(3.50,2.08,3.71,1.69,.075,(34,176,66)); line(3.71,1.69,4.00,2.24,.06,(34,176,66)); line(4.00,2.24,4.26,2.43,.045,(34,176,66))
def mav(p,S,f,u,m):
    """MÁV IC, measured on "H-START Bmz 61 55 21-91 001-3", "WLABmz 71-91 104-4 Split", "Bcmz 50-91 100-7" and "Budapest-Déli Bpmz 20-91 412-3": blue ends that run up over the roof, a swoosh
    that is cut off on the left and rounded on the right, seen so on either side. `swoosh` = where the blue ends stop at the foot of the windows, (side a), (side b)"""
    z=p.z; B,Q,W,K=(26,72,146),(48,166,202),(206,209,206),(30,34,44); p.put(z>0,B); ic=S["wz"][1]<2.9; top=2.83 if ic else 3.12; night=FAM.endswith("nocni")
    for n,q in enumerate((f&(p.y>0),f&(p.y<0))):
        e,r=S["swoosh"][n]; dn=S.get("dining"); st=S.get("stretch",1.); E=lambda o,zz,uu: o+np.interp(z,zz,uu)
        l1=E(e,[.92,1.95,2.83,3.13,3.4],[-.55,0,.50,.66,.92]); l2=E(e,[1.17,1.95,2.83,3.13,3.25,3.31],st*np.array([1.32,1.78,2.35,2.6,2.85,3.3])); l3=E(e,[1.33,1.95,2.83,3.13,3.25],st*np.array([2.45,2.82,3.32,3.6,4.15])); l4=E(e,[1.51,1.95,2.83,3.13,3.19],st*np.array([4.15,4.37,4.88,5.1,5.5]))
        r1=E(r,[.92,1.95,2.83,3.13,3.4],[-.6,0,.53,.72,.95]); r2=E(r,[1.10,1.21,1.39,1.68,1.95,2.83,3.13,3.31],[-3.27,-2.71,-2.32,-2.02,-1.9,-1.37,-1.2,-1.0]); r3=E(r,[1.28,1.35,1.51,1.72,1.95,2.83,3.25],[-3.88,-3.52,-3.21,-2.96,-2.78,-2.25,-1.95]); r4=E(r,[1.47,1.54,1.72,1.95,2.83,3.19],[-4.84,-4.59,-4.36,-4.22,-3.89,-3.75])
        p.put(q&(z<3.44)&(u>l1)&(u<r1),W); p.put(q&(z>1.10)&(z<3.31)&(u>l2)&(u<r2),B); p.put(q&(z>1.28)&(z<3.25)&(u>l3)&(u<r3),Q); p.put(q&(z>1.47)&(z<3.19)&(u>l4)&(u<r4),W)
        a,b=S["band"][n]; p.put(q&(z>1.93)&(z<top)&(u>(l1 if dn else np.maximum(a,l1) if e>4 and not S.get("full") else a))&(u<(r1 if dn else np.minimum(b,r1) if r<22 and not S.get("full") else b)),K); dn and dining(p,q,u,z,n,e,r)
        if S.get("says"): p.word(q,u,e+4.75,e+4.75+len(S["says"])*.17,1.55,1.80,(52,58,74),size=.06,much=.5)
        c=e+(.62 if ic else .5); g=(222,190,44); p.put(q&(np.abs(np.hypot(u-c,z-1.30)-.13)<.045),g); p.put(q&(np.abs(z-1.30)<.035)&(u>c-.30)&(u<c+.18),g); p.word(q,u,c+.24,c+1.15,1.20,1.42,(28,44,104),size=.07,much=.62)
        for x,k in zip(S["num"] if n==0 else S.get("numb") or S["num"],(0,1)): klass(p,q,u,x,S.get("cls",2),(226,228,228),K,z1=min(3.02,S["wz"][1]+.02))
        for x0,k in (S.get("bed") or {}).get(n,()):                                # the white bed: leaning legs, mattress, pillow
            v=u-x0-(z-1.0)*.62; w=S["bed"]["w"]
            if k=="double": p.put(q&(v>0)&(v<w)&(z>1.42)&(z<1.85),W); p.put(q&(np.abs(z-1.60)<.03)&(v>.62)&(v<w-.14),B); p.put(q&(np.abs(v-.52)<.05)&(z>1.56)&(z<1.79),B); p.put(q&((np.abs(v-.10)<.11)|(np.abs(v-w+.10)<.11))&(z>1.0)&(z<1.85),W)
            else: p.put(q&(v>0)&(v<w)&(z>1.40)&(z<1.62),W); p.put(q&((np.abs(v-.10)<.11)|(np.abs(v-w+.10)<.11))&(z>1.0)&(z<1.62),W); p.put(q&(v>w-.62)&(v<w-.02)&(z>1.67)&(z<1.90),W)
    rn=(z>3.3)&((u<2.9+(z-3.4)*.3)|(S["L"]-u<1.95-(z-3.4)*.3))              # the roof ends are blue, the edge slanting the way the bands do
    return dict(roof=(138,144,150),edge=3.44,door=Q,skirt=(66,72,80),apron=(74,80,88),ends=B,wall=B,logo=None,num=(),numb=(),wf=K,frost=(112,122,134),first=None,marks=(),ends_over=B,keep=True,roofend=(rn,B),low=B,late=bigbike if S.get("bigbike") else None)
def iclogo(p,q,u,z,a,z0=1.12,h=.56,out=(104,116,150)):
    """PKP Intercity's logo: a leaning orange iC, two more C in outline, the name beside it; a = its left end, 2.6 m long"""
    o=(226,84,34); v=u-a-(z-z0)*.28; y=(z-z0)/h; p.put(q&(v>.02)&(v<.17)&(z>z0)&(z<z0+h*.74),o); p.put(q&(v>.05)&(v<.19)&(z>z0+h*.84)&(z<z0+h),o)
    for c,t,col in ((.26,.15,o),(.62,.045,out),(.92,.045,out)):
        w=.40; r=rr(v,y,c,c+w,0,1,.18)&~rr(v,y,c+t,c+w+.3,t/h*1.0,1-t/h*1.0,.12); p.put(q&r&(z>z0)&(z<z0+h),col)
    p.word(q,u,a+1.42,a+2.62,z0+.02,z0+.20,(52,60,104),size=.055,much=.48)
def pkp(p,S,f,u,m):
    """measured on "170A, Bydgoszcz Główna", "407A", "Wagon507a", "308A, Świnoujście, 2017-07-01"; the black between the windows after "2024-12-26 PKP IC WRmnouz" and "Bmnouz 61 55 21-70 185-3, 2026-08-21" """
    T=CD_.PAINT[FAM,LIV][S["row"]]; z=p.z; L=S["L"]; e=np.minimum(u,L-u); a=S.get("iclogo",3.0); ga,gb=a-.28,a+2.94; gap=(u<ga+(z-1.2)*.3)|(u>gb+(z-1.2)*.3)
    if FAM.endswith("nocni"):                                              # night cars: ultramarine, a white belt with the orange line in its lower part
        U=(60,64,168); p.put(z>0,U); p.put(f&(z>1.06)&(z<1.87)&(e>.85),(208,214,228)); p.put(f&(z>1.20)&(z<1.34)&(e>.85)&gap,(228,92,44)); iclogo(p,f,u,z,a)
        [p.word(f,u,k,k+1.0,3.27,3.37,(214,218,232),size=.045,much=.55) for k in np.arange(2.7,L-3.5,3.4)]
        return dict(roof=(146,146,138),edge=3.42,door=(204,209,222),skirt=(132,148,154),apron=(132,148,154),letterbox=(70,74,84),ends=U,wall=U,low=(204,209,222),logo=None,num=None,wf=(66,68,76),frost=(140,146,158),first=None)
    old=S["row"]==5; G=(190,196,214) if old else (204,208,213); p.put(z>0,G); top=next(b[2] for b in T["bands"] if len(b)>3 and b[3].get("px")==1 and not b[3].get("below"))
    band=next((b[3]["x"] for b in T["bands"] if len(b)>3 and b[3].get("px")==3),None); p.thin(f&(z>3.09)&(z<3.20)&(u>1.56)&(u<L-1.56),t_(top,1.05))
    if band: p.put(f&rr(u,z,band[0]-.02,band[1]+.02,1.88,3.06,.24),(38,38,43))
    p.put(f&(z>1.07)&(z<1.78)&(e>1.5),(224,226,230)); p.put(f&(z>1.20)&(z<1.33)&(e>1.5)&gap,(48,54,140)); iclogo(p,f,u,z,a)
    if S.get("cls",0)==0: p.word(f,u,3.4,L-3.6,3.11,3.18,(236,228,226),size=.05,much=.60)
    return dict(roof=(150,154,152) if old else (172,177,180),edge=3.24,door=(50,58,148),skirt=(118,134,138) if old else (146,151,154),apron=(122,138,142) if old else (152,157,160),letterbox=(196,128,48),low=G,ends=(160,164,170),wall=G,logo=None,num=(44,72,160),big=True,wf=(38,38,43),frost=(112,118,128),first=None)
def zssk(p,S,f,u,m):
    T=CD_.PAINT[FAM,LIV][S["row"]]; z=p.z; R=(178,32,36); W=(216,217,213); p.put(z>0,W); p.put(z>1.74,R); p.put(z<1.10,(150,150,146)); first=next((b[3]["x"] for b in T["bands"] if b[2]==0xf2cf0a),None)
    if first: a,b=first; w=np.where(p.y>0,u,S["L"]-u); S["first"]="all"; S["fx"]=(a,b); p.thin(f&(z>3.20)&(z<3.35)&(w>a)&(w<b),YELL)
    
    return dict(roof=t_(T["roof"],.86),edge=3.42,door=R,foot_=(150,156,160),wall=R,apron=(158,160,158),skirt=(44,45,47),ends=W,logo=None,num=None,wf=(204,207,209),frost=(164,170,174),first=None,marks=T["marks"],foot=(150,150,146),keep=True)
LIVS=dict(vinovokremova=euroex,euroexpressmesic=euronew,rdcmodra=rdc,alex=alex,nerezova=steel,nightjet=njet,obbsedocervena=obbic,sedooranzova=leo,dbic=dbic,nightjet2=nightjet2,csdzelena=csd,mavic=mav,intercity=pkp,modrobila=pkp,cervenobilasiva=zssk,najbrt1=najbrt,najbrt2=najbrt,najbrtbd1=najbrt,najbrtbd2=najbrt,najbrtwrbila=najbrt,zelenobila=zelenobila,obb=obb,zluta=regiojet,zlutacervenastrecha=regiojet)
# ---------------------------------------------------------------- the cab of the "sysel" (295, 395): upright face, big windscreen raked a little, rounded hood
SYN=([.92,2.20,3.19,3.45,3.70,3.90,4.0,4.05],[.50,.53,1.03,1.16,1.36,1.62,1.84,2.10],.34,3.2,.10)
def sysel(p,S,m,u,f,n1):
    e=-1 if S["turn"]=="rear" else 1; z,ay,yy=p.z,p.ay,p.y*e; s=(p.nx*e>.05)&(m<2.6); n=np.interp(z,SYN[0],SYN[1]); HD=(34,56,118)
    JT=1.46; p.put((m<JT)&(z>1.0),SKY); p.seam((np.abs(m-JT)<.018)&f&(z>.9)&(z<3.6),.45); p.put((m<JT+1.0)&(z>3.24+np.clip(m-.6,0,2)*.18)&((ay<.92)|(m>1.05))&(m<JT),HD); p.put((m<JT)&(z>3.24)&(ay>=.92),SKY)
    c=f&rr(m,z,.72,1.28,2.16,2.94,.10); p.put(c,(26,28,32),.25); p.glass(f&rr(m,z,.77,1.23,2.21,2.89,.09),False,(64,76,86))
    p.put(s&(z<2.18)&(p.nx*e>.35)&(ay<.98),(206,210,213)); p.put(s&(z<1.24),(226,178,34)); p.put(s&(z<1.15),(40,43,48)); hw=np.interp(z,[2.24,3.17],[1.24,1.12]); w=s&(z>2.24)&(z<3.17)&(ay<hw)&(m<1.5); p.put(w,(24,26,29),.2); i=w&(ay<hw-.07)&(z>2.30)&(z<3.11); p.glass(i,False,(66,78,88)); p.put(i&(z>2.90),(148,158,162),.3); [p.put(w&(np.abs(yy-k*.42-(z-2.3)*k*.25)<.022)&(z<2.95),(12,12,14)) for k in (-1,1)]
    cdlogo(p,s&(p.nx*e>.5)&(z<2.18),yy,z,-.30,1.66,.34,NAVY); g=s&(z<2.25); [p.put(g&(np.hypot(ay-1.03,z-c)<.165),(24,26,29),.3) for c in (1.50,1.86)]; p.put(g&(np.hypot(ay-1.03,z-1.50)<.11),(150,34,34) if e<0 else (214,214,206),.2); light(p,e,g,np.hypot(ay-1.03,z-1.86),.12); light(p,e,(m<2.2)&(z>3.3)&s,np.hypot(ay,z-3.62),.15,red=(176,182,186),key=False); corner(p,e,1.86,.95,1.43,.14,1.4,S["L"])
# ---------------------------------------------------------------- the body
def infirst(S,m):
    f=S.get("first")
    if not f: return np.zeros_like(m,bool)
    if f=="all": return m>-9
    o=np.zeros_like(m,bool)
    for a,b in f: o|=(m>a)&(m<b)
    return o
def paint(p,S,O):
    x,z,f=p.x,p.z,p.flank; L=S["L"]; u=np.where(p.y>0,L-x,x); m=(L-x) if S.get("turn")!="rear" else x; lv=LIVS.get(LIV,table); O.clear(); O.update(lv(p,S,f,u,m)); ed=O["edge"]
    O.get("keep") or p.put(~f&(z<ed+.1),O["ends"]); p.put(z>ed,O["roof"]); "roofend" in O and p.put(O["roofend"][0]&(z>ed-.02),O["roofend"][1]); p.seam(np.abs(z-ed)<.016,.62); S.get("cab") and sysel(p,S,m,u,f,LIV=="najbrt1"); wf=O["wf"]; fr=O.get("frost",FROST); fw=.05 if wf==RUB or S["kind"]=="tab" else .075
    if O["first"]: q=f&infirst(S,m)&(z>O["first"])&(z<O["first"]+.15)&(x>W_+.3)&(x<L-W_-.3); p.thin(q,YELL)
    O.get("line") and p.thin(f&(z>3.13)&(z<3.28)&(x>1.55)&(x<L-1.55),YELL)
    for q,(win,dr) in zip((f&(p.y>0),f&(p.y<0)),sides(S)):
        win=sorted(win)
        for d in dr:
            st=d[3] if len(d)>3 else S.get("door","plug"); k=d[2] if len(d)>2 else None; lift=S.get("lift") is not None and S["doors"].index(S["doors"][S["lift"]])==dr.index(d) if S["kind"]=="cd" else False
            door(p,q,u,d[0],d[1],"dbl" if k=="double" or st=="dbl" else st,None if len(d)>4 else O["door"],O.get("joint",(44,47,52)),z1=min(3.16,ed-.06)); O.get("rj") and p.put(q&(u>d[0]+.05)&(u<d[1]-.05)&(z>1.12)&(z<1.90),(238,170,24)); "dframe" in O and p.put(q&(u>d[0]-O["dframe"][1])&(u<d[1]+O["dframe"][1])&(z<min(3.16,ed-.06)+O["dframe"][1])&~((u>d[0]-.02)&(u<d[1]+.02)&(z<min(3.16,ed-.06)+.02)),O["dframe"][0]); "letterbox" in O and (p.put(q&rr(u,z,(d[0]+d[1])/2-.30,(d[0]+d[1])/2+.30,1.40,1.74,.03),(30,30,34)),p.put(q&rr(u,z,(d[0]+d[1])/2-.24,(d[0]+d[1])/2+.24,1.50,1.66,.02),O["letterbox"])); "low" in O and [p.put(q&(u>d[0]+.04)&(u<d[1]-.04)&(z>b[0])&(z<b[1])&~rr(u,z,(d[0]+d[1])/2-.27,(d[0]+d[1])/2+.27,1.98,2.96,.1),t_(b[2])) for b in O.get("overdoor",())]; O.get("bars") and [p.put(q&(np.abs(u-c)<.05)&(z>.95)&(z<3.1),(212,214,218)) for c in (d[0]+.10,d[1]-.10)]; lift and p.put(q&rr(u,z,(d[0]+d[1])/2-.2,(d[0]+d[1])/2+.2,1.35,1.75,.04),(28,84,168))
        # numerals of the class beside the outer windows, signs on the window band
        side_a=bool((q&(p.y>0)).any()); ns,sg,ld=extras(S,side_a if S.get("turn")!="rear" else not side_a)
        if ld: a,b=ld; p.put(q&(u>a)&(u<b)&(z>1.45)&(z<3.10),O["door"],.35); p.seam(q&(u>a-.03)&(u<b+.03)&(z>1.42)&(z<3.13)&~((u>a)&(u<b)&(z>1.45)&(z<3.10)),.55); p.win(q,u,(a+b)/2-.27,(a+b)/2+.27,2.18,2.90,.07,frame=.035,fcol=(26,28,32),lit=True)
        for w in sg: sign(p,q,u,z,*w)
        if ns is not None and O["num"]:
            one=S.get("cls")==1
            for c in ns: d=1 if one or S["name"][0]=="A" and infirst(S,np.array([c if (side_a!=(S.get("turn")=="rear")) else L-c]))[0] else 2; digit(p,q,u,z,c,d,O["num"],*S["numz"]) if "numz" in S else digit(p,q,u,z,c,d,O["num"],2.50,3.12) if LIV=="obb" or O.get("big") else klass(p,q,u,c,d,O["num"],O.get("wall",SKY)); LIV=="obb" and p.put(q&(np.abs(u-c)<.20)&(z>2.16)&(z<2.36),(52,44,140))
        elif O["num"] and len(win)>3 and not O.get("rj"):
            for e,(a,b) in enumerate(((win[0][1],win[1][0]),(win[-2][1],win[-1][0]))):
                c=(a+b)/2; near=lambda c: S.get("cab") and bool(((q&(np.abs(u-c)<.2))&(m<3.2)).any()) or any(min(abs(c-(x0+x1)/2),abs(L-c-(x0+x1)/2))<.75 for x0,x1,_ in S.get("picto",()))
                if b-a>=.34 and not near(c): digit(p,q,u,z,c,1 if S.get("cls")==1 or bool((infirst(S,np.array([m[q&(np.abs(u-c)<.2)].mean() if (q&(np.abs(u-c)<.2)).any() else -99.])))[0]) else 2,O["num"],*((2.46,3.10) if b-a>.46 else (2.58,3.02)))
        for w in win: window(p,q,u,w,S["wz"],fw,wf,fr)
        for a,b,k in S.get("picto",()):
            a,b=(a,b) if (S.get("turn")=="rear")==(q is not None and bool((q&(p.y>0)).any())) else (L-b,L-a); c=(a+b)/2
            if k=="bike": [p.put(q&(np.abs(np.hypot(u-c-e*.24,z-2.42)-.17)<.035),(222,226,230)) for e in (-1,1)]; p.put(q&(np.abs(z-2.52-.25*np.abs(u-c))<.03)&(np.abs(u-c)<.28),(222,226,230))
            elif k=="kids":                                                # an elephant and a boy on violet seats round the window, a white bubble ("Praha-Libeň, oddíly pro cestující s dětmi")
                for e,skin,shirt in ((-1,(96,150,206),(196,60,60)),(1,(222,170,130),(150,176,60))): x0=c+e*.95; p.put(q&rr(u,z,x0-.34,x0+.34,1.40,2.24,.12),(140,76,160)); p.put(q&rr(u,z,x0-e*.10-.24,x0-e*.10+.24,1.52,1.96,.10),shirt); p.put(q&(np.hypot(u-x0+e*.10,z-2.12)<.22),skin)
                p.put(q&(np.hypot(u-c,z-1.52)<.24),(232,234,236))
            else: p.put(q&rr(u,z,c-.2,c+.2,2.2,2.6,.04),(28,84,168))
        O.get("late") and O["late"](p,q,u,z,side_a)
        for M in O.get("marks",()):
            s=M[5].get("side") if len(M)>5 else None; yy=bool((q&(p.y>0)).any())
            if s=="a" and not yy or s=="b" and yy: continue
            M=M if s or yy else (L-M[1],L-M[0])+tuple(M[2:])
            if M[2] in(2.2,2.25,2.5) and M[3]-M[2]>.55 and M[1]-M[0]<.45 and M[4] is not None: digit(p,q,u,z,(M[0]+M[1])/2,S.get("cls",2),t_(M[4]),*((2.56,3.08) if FAM.startswith("zssk") else (2.10,2.84))); continue
            if FAM.startswith("zssk"):                                     # the signs on the white: ZSSK's bird, bicycle, family, "1 plus", the display
                c=(M[0]+M[1])/2; K=(40,42,46)
                if M[4]==15229982: x_,y_=(u-c)/.30,(z-1.50)/.30; o=(206,74,48); p.put(q&(np.abs(np.hypot(x_,y_)-.80)<.20)&~((x_>.15)&(y_<-.1)),o); p.put(q&(np.hypot(x_+.35,y_-.55)<.32),o); p.word(q,u,c-.42,c+.42,1.10,1.20,o,size=.05,much=.5); continue
                if M[4]==4869458: bicycle(p,q&(np.abs(u-c)<.46)&(np.abs(z-1.46)<.40),(u-c)/.44,(z-1.46)/.44,K,t=.085); continue
                if M[4]==3422012: p.put(q&rr(u,z,c-.30,c+.30,1.36,1.64,.03),K); p.put(q&(np.abs(u-c)<.24)&(np.abs(z-1.50)<.07)&(np.mod(u,.10)<.06),(214,120,44)); continue
                if M[2]==2.5: klass(p,q,u,c,S.get("cls",2),(222,224,222),(178,32,36),z1=3.16); continue
            if M[4]==0xf26522: a,zb=M[0],M[2]+.06; h=min(.5,M[3]-zb); o=t_(M[4]); p.put(q&(np.abs(u-a-.08-(z-zb)*.12)<.075)&(z>zb)&(z<zb+h*1.05),o); R=np.hypot(u-a-.52-(z-zb)*.12,z-zb-h/2); p.put(q&(R<h/2+.02)&(R>h/2-.13)&(u-a-.52<h*.28),o); continue
            text(p,q&~_doors(u,dr),u,z,M,t_(M[4]) if M[4] is not None else WHITE)
        for k,ca,cb in S.get("black",()):                                  # the big black and red signs on the white of ZSSK
            c=ca if side_a else cb; K=(40,42,46)
            if c is None: continue
            if k=="family":
                for d_,h_ in ((-.20,.62),(.20,.58),(0,.36)): w_=q&(np.abs(u-c-d_)<.075+.05*(z<1.14+h_*.55)*(d_>0)); p.put(w_&(z>1.14)&(z<1.14+h_*.78),K); p.put(q&(np.hypot(u-c-d_,z-1.14-h_*.90)<.062),K)
            elif k=="1plus": R_=(178,36,40); p.put(q&(u-c-(z-1.1)*.22>0)&(u-c-(z-1.1)*.22<.62)&(z>1.12)&(z<1.68),R_); digit(p,q,u-(z-1.1)*.22,z,c+.33,1,(222,224,222),1.18,1.62); letters(p,q,u-(z-1.1)*.18,z,c+.78,1.22,.36,"plus",R_,.34,.09)
        if S.get("louv"): a,b=S["louv"]; a,b=(a,b) if side_a else (L-b,L-a); g=q&(u>a)&(u<b)&(z>1.0)&(z<1.60); p.put(g,(170,172,168)); p.seam(g&(np.mod(z,.10)<.045),.6)
        if S.get("grille"): a,b=S["grille"]; a,b=(a,b) if side_a else (L-b,L-a); g=q&(u>a+.07)&(u<b-.07)&(z>1.30)&(z<1.64); p.put(g,(92,94,94) if S.get("grillecol") is None else (212,150,22) if S["grillecol"]=="yellow" else (176,178,174) if S["grillecol"]=="light" else (38,46,62) if S["grillecol"]=="dark" else (148,140,124)); p.seam(g&(np.mod(u,.17)<.085),.72); p.seam(q&(u>a-.03)&(u<b+.03)&(z>1.20)&(z<1.74)&~(q&(u>a)&(u<b)&(z>1.23)&(z<1.71)),.82)
        if O["logo"]:
            lx=S.get("logo",(5.6,5.6)); lx=lx if isinstance(lx,tuple) else (lx,L-lx-2.1); lx=lx[0 if side_a else 1]
            if lx is not None: cdlogo(p,q,u,z,lx,1.24,.38,O["logo"]); O.get("plain") or S.get("logoonly") or p.word(q,u,lx+.82,lx+2.15,1.34,1.56,O["logo"],size=.075,much=.38)
            p.word(q,u,13.0,16.4,1.04,1.13,(112,118,126) if O["logo"]==NAVY else (196,200,204),size=.05,much=.55)
        if S.get("word") and O["logo"]: wx=S.get("wordx",(9.6,12.0)) if side_a else S.get("wordxb",S.get("wordx",(9.6,12.0))); wx and p.word(q,u,*wx,1.28,1.60,O["logo"],size=.095,much=.40)
        if O.get("obb"): p.put(q&rr(u,z,11.7,12.7,1.42,1.78,.06),O["obb"])
        if O.get("rj"):
            regiojet_word(p,q,u,z,18.9 if S.get("marks") else 19.4,1.32,.34,wide=.50); w={"business":(3.4,6.0),"relax":(3.4,5.0),"lowcost":(3.4,5.6),"kids":(3.4,4.8),"night":(3.4,5.4),"bistro":(3.4,5.2)}.get(S.get("word")); w and p.word(q,u,2.65,2.65+(w[1]-w[0])*.55,1.14,1.32,(72,62,38),size=.07,much=.6)
            for a,b in (S.get("num",()) if bool((q&(p.y>0)).any()) else S.get("numb",S.get("num",()))): klass(p,q,u,(a+b)/2,1 if S.get("numcol")=="1" else 2,(196,202,204),(40,44,48),z1=2.98)
            for M in S.get("marks",()): p.put(q&rr(u,z,M[0],M[1],M[2],M[3],.03),t_(M[4]))
            S.get("bike") and [sign(p,q,u,z,c-.26,c+.26,"bike",1.50,(66,70,74)) for c in [(d[0]+d[1])/2 for d in dr][:1 if side_a else None][-1:]]
    if S.get("roof") in("astra","euro"): p.put((z>ed+.02)&(np.abs(np.minimum(x,L-x)-.95)<.72),(168,172,174))
    for e in (1,-1):                                                       # end walls
        if S.get("cab") and e==(-1 if S["turn"]=="rear" else 1): continue
        g=(p.nx*e>.5); ay=p.ay; p.put(g&(ay<.74)&(z>1.0)&(z<3.32),(34,35,37),.8); p.put(g&(ay<.42)&(z>1.02)&(z<3.1),(96,98,100),.6); p.put(g&(np.abs(ay-1.14)<.07)&(z>1.42)&(z<1.60),(176,32,36),.1)
    rb=(z>ed+.06); p.c[rb&(np.abs(np.mod(x,1.9)-.95)<.022)]*=.80; rib=S.get("ribs"); w_=np.arctan2(z-2.9,p.ay)
    if rib: a,b,n=rib; u_=np.minimum(x,L-x); k=rb&(p.ay>.10)&(u_>a+(1.25-p.ay)*-.55)&(np.mod(w_*n/1.1,1)<.30); p.c[k]*=b
    S["prof"] in "xy" and S.get("kind")!="cd" and p.c.__setitem__(rb&(p.ay>.25)&(np.sin(np.arctan2(z-3.0,p.ay)*46)>.55),p.c[rb&(p.ay>.25)&(np.sin(np.arctan2(z-3.0,p.ay)*46)>.55)]*.86)
    lr=sum(O["roof"])>400; p.weather(ed,light=.14 if lr else 0,dirt=.9,soot=[(L*.3,0,4,.9,.16),(L*.72,0,4,.9,.16)],ends=(.8,L-.8))
def _doors(u,dr):
    o=np.zeros_like(u,bool)
    for d in dr: o|=(u>d[0])&(u<d[1])
    return o
def running(L,X0,skirt,boxes=True,seed=1,wb=2.5,frame=(62,60,57)):
    """bogies and what hangs under the floor"""
    for X in (X0,L-X0): lbogie(X,wb,d=.92,frame=frame,beam=(.44,.70),y=1.03,sand=False)
    box(X0+1.9,L-X0-1.9,-1.08,1.08,.66,.93,(24,24,25),.9); r=np.random.default_rng(seed); u=X0+2.2
    while boxes and u<L-X0-3.6:
        w=r.uniform(.9,2.3); h=r.uniform(.34,.52); g=int(r.uniform(-8,10)); c=tuple(max(20,v+g) for v in skirt); [box(u,u+w,q*1.02-.30,q*1.02+.30,h,.93,c,.8,.03) for q in (-1,1)]; u+=w+r.uniform(.2,.8)
def skirts(L,X0,col,deep=True):
    """smooth panels between the bogies, slanted at their ends; the SGP and Siemens coaches have them down to 25 cm above the rail, with dark louvres"""
    a,b=X0+1.30,L-X0-1.30; dk=tuple(int(v*.55) for v in col); foot=.25 if deep else .42; n=12
    for q in (-1,1):
        for k in range(n): z=.91-k*(.91-foot)/n; box(a+k*1.35/n,b-k*1.35/n,q*(1.36-k*.010)-.03,q*(1.36-k*.010)+.03,z-(.91-foot)/n-.004,z,col,.6)
        for c in np.arange(a+1.9,b-1.9,2.3): box(c-.02,c+.02,q*1.372-.006,q*1.372+.006,foot+.08,.90,dk,.8); [box(c+.40,c+1.60,q*1.372-.006,q*1.372+.006,z,z+.07,dk,.8) for z in ((.44,.60) if deep else (.56,.68))]
    box(a+1.4,b-1.4,-1.2,1.2,foot+.05,.9,(30,31,32),.9)
def coach(S,extra=None):
    def make():
        O={}; L=S["L"]; E=ENDS[S["prof"]]; d=lambda z: float(np.interp(z,E[0],E[1])); cab=S.get("cab"); ce=0 if not cab else -1 if S["turn"]=="rear" else 1; ny=lambda z: (float(np.interp(z,SYN[0],SYN[1])),*SYN[2:]); hull(SECS[S["prof"]],lambda z:(L-ny(z)[0],*ny(z)[1:]) if ce==1 else (L-W_-d(z),*E[2:]),lambda z:ny(z) if ce==-1 else (W_+d(z),*E[2:]),lambda p:paint(p,S,O),None)
        rf=O["roof"]; dk=tuple(int(c*.72) for c in rf); gr=tuple(int(c*.45) for c in rf)
        box(W_+.1,L-W_-.1,-1.33,1.33,.84,.925,O["skirt"],.8)
        for q,(win,dr) in zip((1,-1),sides(S)):                             # the doors reach below the floor, with their steps
            for D in dr:
                a,b=(L-D[1],L-D[0]) if q>0 else D[:2]
                if len(D)>4: [box(a+.05,b-.05,q*1.34-.08,q*1.34+.08,z,z+.05,(176,150,56),.7) for z in (.42,.70)]; continue
                st=D[3] if len(D)>3 else S.get("door","plug"); zf=S.get("doorfoot",.58 if st=="plug" else .80)
                st in("fold","wing") and [box(a+.05,b-.05,q*(1.27-.05*k)-.12,q*(1.27-.05*k)+.12,z,z+.045,(70,70,66),.7) or box(a+.05,b-.05,q*(1.39-.05*k)-.012,q*(1.39-.05*k)+.012,z,z+.05,(206,172,52),.6) for k,z in enumerate((.90,.62,.36))]
                if st in("fold","wing"): continue
                box(a+.03,b-.03,q*1.385-.02,q*1.385+.02,zf,.93,O.get("foot_",O["door"]),.5); [box(a+.05,b-.05,q*1.30-.10,q*1.30+.10,z,z+.05,(78,78,76),.7) for z in ((.34,) if zf<.7 else (.34,.58))]; zf<.7 and [box(u0,u1,q*1.37-.02,q*1.37+.02,.60,.92,O.get("low",(66,68,70)),.7) for u0,u1 in ((a-.30,a),(b,b+.30))]; box(a+.06,b-.06,q*1.30-.11,q*1.30+.115,zf-.045,zf,(206,172,52),.6)
        for e in (1,-1):
            at=lambda a:(L-a if e>0 else a); bx=lambda a,b,*r,**k: box(min(at(a),at(b)),max(at(a),at(b)),*r,**k)
            if e==ce:
                bx(.44,.90,-1.28,1.28,.62,1.14,(40,43,48),.7,.05); buffers(at(0),e,z=1.05,y=.875,rect=True,col=(54,56,58),reach=.46); hook(at(.08),e,1.02); hoses(at(.28),e,ys=(.24,.36,.48),z0=.44,z1=1.0); plough(at(.56),e,(226,178,34),(44,46,50),wt=1.2,wb=1.02,top=.58,bottom=.18,lean=.05,depth=.7,slope=.5); horn(at(2.3),.5,4.06,e); continue
            RB=(30,31,33); box(min(at(.10),at(W_+.1)),max(at(.10),at(W_+.1)),-.66,.66,1.0,3.24,(58,59,62),.9); box(min(at(.085),at(.10)),max(at(.085),at(.10)),-.40,.40,1.08,3.05,(108,110,111),.6)
            for q in (-1,1): rod((at(.125),q*.74,1.02),(at(.125),q*.74,3.26),.25,RB,.95,12)
            rod((at(.125),-.80,3.28),(at(.125),.80,3.28),.25,RB,.95,12); box(min(at(.02),at(.3)),max(at(.02),at(.3)),-.72,.72,.94,1.05,(70,70,68),.8); buffers(at(0),e,z=1.05,y=.875,rect=S["prof"]!="x",col=(48,49,51),reach=W_+.25); hook(at(.06),e,1.02); hoses(at(.2),e)
            for q in (-1,1): rod((at(.20),q*1.18,1.15),(at(.20),q*1.18,2.9),.04,(150,154,156))
        for it in S.get("top",()):                                          # measured: (kind, from, to, half width, y) in metres from the front
            k,a,b,w,y=(*it,0)[:5]; xa,xb=(L-b,L-a) if S.get("turn")!="rear" else (a,b)
            if k=="louvre": box(xa,xb,y-w,y+w,4.0,4.075,gr,.8,.02); [box(xa+.06,xb-.06,y-w+v,y-w+v+.05,4.07,4.09,dk,.7) for v in np.arange(.08,2*w-.08,.16)]
            elif k=="hatch": box(xa,xb,y-w,y+w,3.96,4.06,dk,.5,.02)
            elif k=="fan": fan((xa+xb)/2,y,4.06,min(xb-xa,2*w),gr)
            elif k=="box": trap(xa,xb,w,3.94,4.20,tuple(int(c*.90) for c in rf),.20,.18)
            elif k=="vent": box(xa,xb,y-w,y+w,3.85,4.10,dk,.5,.02)
            elif k=="bump": prim("cyl",((xa+xb)/2,y,4.06),(2*w,2*w,.12),dk,.5)
        for a,b in (S.get("ac") or ()) if S["kind"]!="cd" else ():
            e=1.95 if S["prof"] in "xy" else .6; w=b-a; a=min(max(a,e),L-e-w); b=a+w; xa,xb=L-b,L-a; trap(xa-.25,xb+.25,.78,3.98,4.16,dk,.3,.30,gr); [fan(xa+(xb-xa)*k,0,4.17,.62,gr) for k in (.28,.72)]
        for it in S.get("items",()) if not S.get("smooth") else (): box(L-it[1],L-it[0],-it[2],it[2],4.0,4.02+it[3],dk,.6,.05)
        if S.get("roof")=="sleeper" and not S.get("smooth"): box(4.0,L-4.0,-.42,.42,4.0,4.16,dk,.6,.05)
        if S.get("roof")=="ac" and not S.get("smooth"): [(trap(c-1.25,c+1.25,.78,3.98,4.16,dk,.3,.30,gr),fan(c-.55,0,4.17,.62,gr),fan(c+.55,0,4.17,.62,gr)) for c in (L*.42,L*.62)]
        if S.get("vents") and not S.get("top") or S["kind"]=="tab" and S.get("roof") is None and not S.get("smooth"):
            for c in np.arange(3.1,L-2.9,1.9): [prim("cyl",(c,q*.42,4.06),(.22,.22,.13),tuple(int(v*.82) for v in rf),.5) for q in (-1,1)]
        sk=bool(S.get("apron")) if "apron" in S else S["L"]>25 and S["prof"] in("z","db") and FAM!="ceske-drahy/coach_bautzen" and not(FAM=="mav/ic" and S["row"]>2) and not(FAM=="zssk/vozy_z" and S["row"]>1) and FAM!="zssk/wlabmee"
        sk=sk if S.get("apron") is None else S["apron"]; sk and skirts(L,S["bog"],O.get("apron") or O["skirt"],deep=S["kind"]=="cd" or "apron" in S); running(L,S["bog"],O["skirt"],boxes=not sk,seed=len(S["name"])+int(L*10)+S.get("row",0)*7); extra and extra(S,O)
    return make
if __name__=="__main__":
    R_=spec(); i=int(os.environ.get("ROWS","0").split(",")[0] or 0) if "CHECK" in os.environ else 0; L=R_[i]["L"]
    run([(coach(S),S["L"],False) for S in (R_[i:] if i else R_)],check=dict(side=(L/2,2.3,L+2.4),photos=[("front",(L+9,-7.5,2.2),(L-5.5,-.1,2.1),32),("left",(L+9,7.5,2.2),(L-5.5,.1,2.1),32),("face",(L+13,0,2.0),(L-1,0,2.2),100),("roof",(L+14,12,16),(L/2+.8,0,2),45)]))

# CRRC Sirius, class 665 (RegioJet, built for Leo Express): six sections on Jakobs bogies, 111.2 m.
# A cab car has x=0 at its joint and its cab at +x; X = metres along the whole unit from the nose of section 1, seen on the side where
# section 1 is at the left. Windows, doors, lettering, roof boxes and the nose line after vagonWEB's side drawing 665-rj-1..6 (10 px = 1 m) as
# measured for the first drawings; face, paint and roof after "RegioJet CRRC 665 001", "20250806 Regiojet 665002", and the pictures of 665.002
# in plain grey of spring 2024; the nose line and the cab window measured on its broadside from the hill at Decin (Wikimedia Commons).
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

G=.30; J=[0,22.0,38.8,55.6,72.4,89.2,111.2]; XE=J[-1]; CAR=[22.0,16.8,16.8,16.8,16.8,22.0]; N=6; JD=[1.0,214.5,382.5,550.5,718.5,886.5,1100.0]
dx=lambda q: float(np.interp(q,JD,J)); sp=lambda L:[(dx(a),dx(b)) for a,b in L]
WIN=sp([(44,55),(62,73),(80,91),(98,109),(116,127),(155,166),(173,184),(227,238),(245,256),(263,274),(281,292),(299,310),(341,352),(359,370),(395,406),(413,424),(431,442),(449,460),(467,478),(509,520),(527,538),(563,574),(581,592),(599,610),(617,628),(641,652),(659,670),(677,688),(695,706),
        (731,742),(749,760),(791,802),(809,820),(827,838),(845,856),(863,874),(917,928),(935,946),(974,985),(992,1003),(1010,1021),(1028,1039),(1046,1057)])
DOOR=sp([(140.5,151.5),(325,335),(493,503),(767,777),(949.5,960.5)]); WORD=sp([(88,107),(260,288),(428,456),(656,684),(824,852),(996,1025)]); LOGO=sp([(191,209),(893,911)])
SEC=polysec([(1.20,.62),(1.36,.80),(1.42,1.1),(1.43,1.6),(1.42,2.6),(1.37,3.05),(1.25,3.42),(1.04,3.72),(.74,3.92),(.38,4.01),(0,4.03)])
PZ=[.62,.80,1.0,1.4,1.86,2.15,2.4,2.93,3.46,3.78,4.03]; PM=[.55,.36,.30,.30,.38,.55,.76,1.24,1.88,2.50,3.70]; D0=(.92,2.6,.10)
def nose(z): return float(pchip(PZ,PM,np.array([min(max(z,PZ[0]),PZ[-1])]))[0])
S=dict(k=0,cab=True,tail=False); GREY=LIV=="seda"; BODY=(84,93,104); BAND=(33,37,42); Y=(246,172,20); W1,W2=(248,244,222),(226,52,44); WH=(232,236,238)
LT=(214,219,224) if GREY else WH
screen=lambda z: np.interp(z,[1.98,2.10,2.25,2.6,3.1,3.5,3.75,3.86],[.20,.44,.60,.78,.87,.83,.62,.30])   # half width of the windscreen
def lens(t): return .68+1.85*t,1.86+1.14*t,.46*np.sin(np.pi*np.clip(t,0,1)**.72),.48*np.sin(np.pi*(1-(1-np.clip(t,0,1))**.6))
def eye(m,z,g=0):
    """the slanted cab window: its point low in front, blunt and high at the rear; g = how much larger"""
    t=(m-.68)/1.85; _,c,u,d=lens(t); return (t>-g/2)&(t<1+g/3)&(z<c+u+g)&(z>c-d-g)
def arc(p,m,E):
    """the yellow arc: between 9 and 34 cm from the upper edge of the cab window E, measured on the skin"""
    P=np.c_[p.x[E],p.y[E],p.z[E]]; P=P[::max(1,len(P)//1500)]; C=(m<2.95)&(p.z>1.9)&(p.z<3.6)&~E&(p.z>1.90+1.14*(m-.68)/1.85); q=np.c_[p.x[C],p.y[C],p.z[C]]; d=np.concatenate([np.sqrt(((w[:,None]-P[None])**2).sum(-1)).min(1) for w in np.array_split(q,max(1,len(q)//2000))]); o=np.zeros(m.shape,bool); o[C]=(d>.09)&(d<.34); return o
def sides(p,m):
    """both sides: points, u from the left end as seen, left side?, and f(a, w) = the left end there of a mark w long whose end nearer to the cab (or the front) lies at a"""
    l=CAR[S["k"]]
    for t in (1,-1): left=t>0; yield p.side(t),(m if left else l-m),left,(lambda a,w=0,left=left: a if left else l-a-w)
def regiojet(p,m,a,w,z0,h,col,slant=.22):
    """|| REGIOJET, w metres long, its end nearer to the cab at a"""
    for q,u,left,f in sides(p,m): o=f(a,w); z=p.z; [p.put(q&(np.abs(u-o-k*w-slant*(z-z0))<w*.019)&(z>z0-.05)&(z<z0+h*1.08),col) for k in (.018,.082)]; MK.text(p,q,u,z,o+w*.15,z0,h,"REGIOJET",col,width=w*.82,slant=slant,bold=.04)
def icons(p,q,u,z,a,z0,col,d=.46):
    """wifi, seat, snowflake"""
    c=a+.20; e=np.hypot(u-c,z-z0); [p.put(q&(np.abs(e-.11*k)<.022)&(z>z0+.5*np.abs(u-c)),col) for k in (1,2,3)]; p.put(q&(e<.035),col)
    c+=d; p.put(q&(np.abs(u-c)<.15)&(np.abs(z-z0-.15)<.17)&~((np.abs(u-c)<.115)&(np.abs(z-z0-.15)<.135)),col); p.put(q&(((u-c)/.06)**2+((z-z0-.15)/.09)**2<1),col)
    c+=d; [p.put(q&(np.abs((u-c)*np.cos(t)+(z-z0-.15)*np.sin(t))<.020)&(np.hypot(u-c,z-z0-.15)<.17),col) for t in (0,np.pi/3,2*np.pi/3)]
def word(p,m,a,w,t,ic,col,z0=3.0,h=.34):
    """the class of the section in slanting letters, w metres long, with the three signs before it"""
    for q,u,left,f in sides(p,m): o=f(a,w+(1.50 if ic else 0)); ic and icons(p,q,u,p.z,o,z0,col); MK.text(p,q,u,p.z,o+(1.50 if ic else 0),z0,h,t,col,width=w,slant=.22,bold=.03)
def face(p,m):
    z,ay,yy=p.z,p.ay,p.y; f=(p.nx>.05)&(m<5); hw=screen(z); g=(f|(z>3.3)&(m<4.2))&(z>1.98)&(z<3.86)&(ay<hw); p.put(g,(40,46,52),.2)
    i=g&(ay<hw-.05)&(z>2.04); p.glass(i,False,(58,68,77)); p.put(i&(z>2.84)&(z<2.90),(150,158,164),.3); p.put(i&(z>3.36)&(z<3.54)&(ay<.46),(30,33,37)); p.put(i&(z>3.40)&(z<3.50)&(ay<.40)&(noise(yy,z,.06,3)>.45),(232,150,60)); [p.put(i&(np.abs(yy+.10+c+(z-2.1)*-.42)<.03)&(z<2.95),(14,14,16)) for c in (0,.12)]
    q=ay+.55*np.clip(m-.62,0,9); t=np.clip((q-.60)/.72,0,1); e=(q>.60)&(q<1.32)&(np.abs(z-1.88-.10*t)<.155*np.sin(np.pi*t**.8)**.55)&(m<2); p.put(e,(104,114,122),.12); D=np.hypot(ay-.90,z-1.91); p.put(f&(D<.10),W2 if S["tail"] else W1,.08); p.k[f&(D<.20)]=(0,0,1); p.k[(p.nx>.03)&(ay>1.14)&(ay<1.42)&(np.abs(z-1.92)<.13)&(m<2.4)]=(0,0,.45)
    F=(ay/.97)**2.5+(np.clip(z-.86,0,9)/.89)**2.5; p.put(f&(np.abs(F-1)<.075)&(m<2),(30,34,38)); p.put(f&(ay<.012)&(z<1.74),(40,45,51)); MK.text(p,f,yy,z,-.30,1.80,.13,"665 00"+("1-4" if not GREY else "2-2"),WH,width=.60,bold=.015)
    b=f&(z>1.1)&(z<1.5); [p.put(b&(np.abs(yy-k-.2*(z-1.22))<.014)&(z>1.17)&(z<1.43),WH) for k in (.15,.20)]; MK.text(p,b,yy,z,.27,1.20,.20,"REGIOJET",WH,width=.54,slant=.1,bold=.02)
    p.put((np.abs(m-3.32)<.022)&(z>.6),(52,58,66)) if GREY else None
def paint(p):
    x=p.x; k=S["k"]; l=CAR[k]; m=l-x; z=p.z; f=p.flank; cab=S["cab"]
    if cab: a,b=(m,XE-m) if not S["tail"] else (XE-m,m)                    # the unit turned round is not the same: section 1 is relax, section 6 business
    else: a=b=J[k]+m
    U=a; X=a; p.put(z>0,BODY); p.put(z<.80,(58,64,72)); hb=f&(z>1.54)&(z<2.70)&(m>(4.15 if cab else -9)); p.put(hb,BAND if not GREY else (42,47,54),.25)
    near=lambda a,b: b>J[k]-.2 and a<J[k+1]+.2
    if not GREY:
        st=f&(z>1.10)&(z<1.52)
        if cab:
            p.put(st&(m>3.55),Y); up=(z>1.10)&(z<3.34)&(f|(z>3.0)); [p.put(up&(m>u)&(m<u+.44),Y) for u in (2.72,3.62)]; p.put(arc(p,m,(np.abs(p.ny)>.22)&(p.ay>screen(z)+.20)&eye(m,z))&(p.ay>screen(z)+.05),Y)
        else: p.put(st,Y)
    for a,b in WIN:
        if near(a,b): p.win(f,U,a-.11,b+.11,1.62,2.58,.10,frame=.04,fcol=(50,54,59))
    for a,b in DOOR:
        if not near(a,b): continue
        q=f&(U>a)&(U<b)&(z>.62)&(z<2.95); c=(a+b)/2; p.put(q,Y if not GREY else (92,101,112)); p.put(q&((U<a+.10)|(U>b-.10)|(z>2.85)),(206,140,14)) if not GREY else p.put(q&((U<a+.13)|(U>b-.13)|(z>2.82)|(z<.72)),Y); p.win(f,U,c-.25,c+.25,1.50,2.62,.10,frame=.035); p.seam(f&((np.abs(U-a)<.02)|(np.abs(U-b)<.02))&(z>.62)&(z<2.95),.5)
    if cab: regiojet(p,m,4.20,2.70,2.97,.40,LT) if not GREY else regiojet(p,m,4.30,2.45,2.86,.34,LT); face(p,m); q=(np.abs(p.ny)>.22)&(p.ay>screen(z)+.20); p.put(q&eye(m,z,.05),(28,31,35),.2); p.put(q&eye(m,z,-.03),(50,58,66),.1); p.put(q&(np.abs(m-2.05)<.022)&eye(m,z,0),(28,31,35)); p.put(f&rr(m,z,1.75,2.4,1.34,1.66,.02),(206,210,212)) if not GREY else None
    if not GREY:
        if cab:
            T=S["tail"]; word(p,m,*((8.64,1.10,"relax") if not T else (7.80,1.90,"business")),True,WH); regiojet(p,m,19.15,1.78,1.97,.27,WH,0.); T and word(p,m,18.0,1.55,"standard",False,WH)
        else: word(p,m,4.3,1.75 if k!=3 else 1.9,"low cost" if k!=3 else "standard",True,(198,203,208))
        for a,b in DOOR:                                                               # beside every door, away from the cab: the seats with an arrow, small signs, the class
            if not near(a,b): continue
            a,b=(a-J[k],b-J[k]) if not S["tail"] else (XE-b,XE-a); o=b+.28
            for q,u,left,g in sides(p,m):
                c=g(o); p.put(q&(np.abs(u-c)<.20)&(np.abs(z-2.90)<.018),WH); [p.put(q&(np.abs(u-c-e*.17)<.03)&(np.abs(z-2.90)<.05),WH) for e in (-1,1)]; p.word(q,u,c-.20,c+.20,2.68,2.80,WH,size=.05,much=.45); [p.put(q&(np.abs(u-c)<.05)&(np.abs(z-2.52+.10*n)<.035),(150,156,162)) for n in range(4)]
                p.put(q&(np.abs(u-c)<.13)&(np.abs(z-2.02)<.13)&~((np.abs(u-c)<.10)&(np.abs(z-2.02)<.10)),(170,176,182)); MK.digit(p,q,u,z,c,1 if S["tail"] else 2,WH,1.62,1.88)
                for e in (-.10,.12): p.put(q&(np.abs(u-g((a+b)/2)-e)<.075)&(np.abs(z-1.76)<.10),(226,230,232))
        a=12.10 if cab else 8.6; p.put(f&(np.abs(m-a)<.42)&(np.abs(z-2.88)<.10),(40,44,48)); p.put(f&(np.abs(m-a)<.38)&(np.abs(z-2.88)<.065),(150,152,138))
    p.seam((np.abs(m-3.32)<.016)&(z>.62),.72) if cab and not GREY else None; p.weather(3.25,light=0,dirt=.8); p.put(f&(z>.84)&(z<.92)&(noise(x,z,.09,11)>.78)&(m>5),(120,126,132))
BOG=5.0
def cut(x,y,z):
    k=S["k"]; l=CAR[k]; lo=np.full(x.shape,.62); lo=np.maximum(lo,np.interp(np.abs(x-l+BOG),[1.8,2.2],[1.0,.62])) if S["cab"] else np.maximum(lo,np.interp(l-x,[1.5,1.9],[1.0,.62])); return z<np.maximum(lo,np.interp(x,[1.5,1.9],[1.0,.62]))
def ends(X,s):
    box(min(X,X-s*.04),max(X,X-s*.04),-1.34,1.34,.70,3.10,(36,39,43),.8); box(min(X,X-s*.04),max(X,X-s*.04),-.94,.94,3.0,3.72,(36,39,43),.8)
    for k in range(4): a=X+s*(.01+(G-.04)/4*k); w=(G-.05)/4*.75; box(min(a,a+s*w),max(a,a+s*w),-1.20+.05*(k%2),1.20-.05*(k%2),.72,3.34-.05*(k%2),(54,58,63) if k%2==0 else (24,26,29),.9)
BOX=sp([(60,98),(108,154),(160,182),(232,270),(284,314),(330,362),(400,440),(452,482),(498,536),(566,606),(628,658),(670,700),(734,772),(820,850),(858,880),(988,1018),(1026,1050),(930,972)])
def roof(k):
    l=CAR[k]; cab=S["cab"]; z0=3.90
    for n,(a,b) in enumerate(BOX):
        a,b=(XE-b,XE-a) if S["tail"] else (a-J[k],b-J[k])
        if a<(4.6 if cab else .5) or b>l-.4: continue
        if k==3 and a<4: continue                                                     # the lowered pantograph
        hi=(a+b)/2; c=(78,86,96) if n%2 else (66,73,82); trap(l-b,l-a,.82,z0-.02,z0+.34,c,.22,.30,tuple(int(v*1.28) for v in c)); [box(u,u+.28,-.40,.40,z0+.33,z0+.348,(44,49,55),.7) for u in np.arange(l-b+.45,l-a-.55,.55)]
    for y in (-.88,.88): box(.5,l-(5.0 if cab else .5),y-.03,y+.03,z0-.05,z0+.03,(64,70,78),.6)
    if k==5: pantograph(1.95,-1,3.96,WIRE,col=(132,58,50)); [insulator(4.2,y,3.9,4.3) for y in (-.4,.4)]; rod((4.2,-.4,4.33),(4.2,.4,4.33),.07,(112,62,48))
    if k==3: pantograph(l-1.9,1,3.96,None,col=(132,58,50))
    if cab: [prim("cyl",(l-4.3,y,4.06),(.16,.16,.16),(60,66,73),.5) for y in (-.42,.42)]; rod((l-4.8,0,4.0),(l-4.95,0,4.24),.07,(50,54,60))
def vehicle(k,tail=False):
    def f():
        l=CAR[k]; cab=k in(0,5); S.update(k=k,cab=cab,tail=tail); front=(lambda z:(l-nose(z)+.10,*D0)) if cab else (lambda z:(l-G,.03,8,0)); hull(SEC,front,lambda z:(G,.03,8,0),paint,cut); ends(G,-1); ends(l-G,1) if not cab else None; roof(k); bogie(0,2.7,True)
        if cab: bogie(l-BOG,2.7); box(2.1,l-BOG-2.3,-1.22,1.22,.30,.66,(40,42,45),.8,.04); box(.4,l-1.6,-1.05,1.05,.66,1.0,(20,20,21)); plough(l-.95,1,(214,84,30),(196,70,24),wt=1.16,wb=.84,top=.66,bottom=.18,lean=.18,depth=1.5,slope=.9); rod((l-.16,-.30,.86),(l-.02,-.34,.82),.07,(170,172,174))
        else:
            for s in (-1,1): prim("cyl",(l-1.35,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(l-1.35,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y"); prim("box",(l-.80,s*1.03,.56),(1.6,.16,.20),DARK,.8,bev=.04)
            prim("box",(l-.68,0,.55),(1.35,1.7,.3),(24,22,21),.9); box(2.1,l-2.1,-1.22,1.22,.30,.66,(40,42,45),.8,.04); box(.4,l-.4,-1.05,1.05,.66,1.0,(20,20,21))
    return f
if __name__=="__main__":
    L=CAR[0]; run([(vehicle(k,k==5),CAR[k],k==5) for k in range(6)],check=dict(side=(L/2,2.2,25),photos=[("left",(L+5.6,5.0,1.8),(L-3.2,.3,2.2),30),("right",(L+5.6,-5.0,1.8),(L-3.2,-.3,2.2),30),("front",(L+14,.6,1.9),(L-1,0,2.1),105),("roof",(L+13,13,16),(L/2+1,0,2),52)]))

# Alstom Coradia LINT 41 (ČR 846, DB 648) and LINT 27 (832) of Leo Express and Arriva vlaky.
# m = metres from the coupler face of the cab. The LINT 41 is two halves, x=0 in the middle of the shared bogie, the rear one turned
# round; the LINT 27 has a cab at each end. Windows, doors and bogies after the broadside photographs measured for the first
# drawing (41.81 and 27.26 m over the couplers), the face after "Alstom Coradia LINT in Leo Express livery", "LINT 27 ONVes" and
# "Linty v UH 2" (Wikimedia Commons). Foot line, lettering and the big "leo" read again on 2 January 2027 on "Letohrad, železniční stanice 01",
# "Ústí nad Orlicí railway station 2022 (1)", "Ústí nad Orlicí, LINT 27", "Staré Město (UH), železniční most přes Salašku (2)". Not seen: the BRB unit.
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from railcar import *
import marks as MK

SEC=section([(.34,1.18),(.60,1.31),(1.00,1.372),(2.2,1.375),(3.0,1.34),(3.42,1.27)],4.05,2.5)
NZ=[.34,.60,.85,1.10,1.45,1.84,2.40,3.00,3.40,3.70,3.90,4.00,4.05]; NB=[.78,.56,.43,.38,.42,.57,.95,1.45,1.86,2.28,2.75,3.20,4.0]
def nose(z): return float(pchip(NZ,NB,np.array([min(max(z,.34),4.05)]))[0])
CZ=[1.50,1.62,1.95,2.45,3.02,3.34,3.47]; CM=[.50,.80,1.12,1.62,2.35,3.00,3.60]                      # lower edge of the hood on the side of the cab
def hood(z): return pchip(CZ,CM,np.clip(z,1.5,3.47))
K41=dict(L=20.905,W={1:[(3.75,5.30),(5.80,7.35),(7.80,8.75),(11.75,13.30),(13.80,15.35),(15.85,17.40),(18.25,19.95)]},D=[(9.80,11.30)],b=4.40,box=[(4.2,7.6)],ex=[8.3],ac=[(11.0,15.0)],low=(6.0,18.5),grille=(5.8,7.3))
K27=dict(L=27.26,W={1:[(3.90,5.50),(5.95,7.35),(7.75,8.40),(10.70,12.30),(12.80,14.45),(14.95,16.60),(18.85,19.50),(19.90,21.30),(21.75,23.35)]},D=[(8.75,10.25),(17.00,18.50)],b=4.40,box=[(5.0,8.4)],ex=[9.0],ac=[(16.0,22.6)],low=(6.0,21.26),grille=None)
ONE="832" in FAM; K=K27 if ONE else K41; L=K["L"]

ANTH=(44,48,56); OR=(222,98,24); ABLUE=(20,128,176); LIME=(160,190,34); BRB_B=(24,42,112); BRB_S=(190,186,174); BRB_Y=(214,176,50)
V=dict(body=WHITE,hood=ANTH,foot=(46,49,54),door=OR,lip=OR,roof=(120,126,132),pod=(112,120,130),capt=ANTH,panel=ANTH,logo=(226,230,232),dot=OR,leo=False,word=None,foot_z=1.02,light=.05,line=None)
LIV_=dict(bilooranzova=dict(foot_z=.76,leo="leo-express" in FAM,logo=(226,230,232) if "leo-express" in FAM else (70,76,84)),
          arrivamodra=dict(body=ABLUE,door=(178,184,188),word=(228,232,234),dot=(226,230,232)),
          modrostribrnazluta=dict(body=BRB_S,hood=BRB_B,foot=BRB_B,door=BRB_Y,lip=BRB_B,capt=BRB_Y,panel=BRB_S,logo=(50,54,60),line=(206,208,206),roof=(126,132,142)))[LIV]
O={**V,**LIV_}; TAIL=[False]
def leosign(p,q,u,z,a,z0,k,col):
    """Leo Express: a mane of three orange strokes, "leo" over "express"; k = 1: 1.35 m wide"""
    for x,y,w,h in ((.10,.62,.045,.06),(.17,.46,.045,.05),(.28,.36,.04,.04)): c,d=u-a-x*k,z-z0-y*k; p.put(q&(np.hypot(c,d)<w*k),OR)
    c,d=u-a-.16*k,z-z0-.06*k; p.put(q&(np.abs(d-c*.9)<.055*k)&(np.abs(c)<.15*k),OR)
    MK.text(p,q,u,z,a+.42*k,z0+.40*k,.27*k,"leo",col,width=.42*k,bold=.02*k); MK.text(p,q,u,z,a+.42*k,z0+.02*k,.25*k,"express",col,width=.95*k,bold=.015*k)
def arriva(p,q,u,z,a,z0,k,col):
    """Arriva since 2018: the A of strokes, the name, the small line under it"""
    c,d=u-a-.18*k,z-z0; p.put(q&(d>-.02*k)&(d<.34*k)&(np.abs(np.abs(c)-(.34*k-d)*.50)<.030*k),col); p.put(q&(np.abs(d-.10*k-np.abs(c)*.35)<.028*k)&(np.abs(c)<.20*k),col)
    MK.text(p,q,u,z,a+.45*k,z0+.06*k,.26*k,"arriva",col,width=1.0*k,bold=.018*k); p.word(q,u,a+.75*k,a+1.45*k,z0-.10*k,z0-.02*k,col,size=.045*k,much=.45)
def kraj(p,q,u,z,a,z0,k=1.):
    D=np.hypot(u-a-.13*k,z-z0-.10*k); m=q&(D<.13*k); p.put(m,(50,100,170)); p.put(m&(np.abs(u-a-.13*k)<.03*k),(232,186,40)); p.put(m&(np.abs(z-z0-.11*k)<.03*k),(206,60,44)); MK.text(p,q,u,z,a+.32*k,z0,.19*k,"Pardubický kraj",(70,70,78),width=1.18*k)

def paint(p):
    x,z=p.x,p.z; ay=p.ay; M=[(L-x,1)]+([(x,-1)] if ONE else []); flank=p.flank; p.put(z>0,O["body"]); FZ=O["foot_z"]; mm=np.minimum(L-x,x) if ONE else L-x; p.put(z<FZ+(.95-FZ)*np.clip((3.1-mm)/2.4,0,1),O["foot"]); p.put(z>3.46,O["hood"])
    if O["line"]: p.put(flank&(z>3.34)&(z<3.48),O["line"])
    p.put((z>3.86),O["roof"])
    for m,e in M:
        near=m<4.2; f=near&(p.nx*e>.02); fr=near&(p.nx*e>.45); h=near&(z>1.50)&(m<hood(z))
        p.put(h,O["hood"]); p.put(near&(z>3.40)&(m<4.0),O["capt"]); p.put(near&(z>3.40)&(z<3.62)&(m>2.6)&(O["capt"]!=O["hood"]),O["hood"])
        p.put(near&(z<.82),O["foot"])
    for s in (1,-1):
        q=p.side(s)
        for a,b in K["W"][1]: m=L-x; p.win(q,m,a,b,1.76,3.24,.05,frame=.05)
        for a,b in K["D"]:
            m=L-x; d=q&(m>a)&(m<b)&(z>.60)&(z<3.28); p.put(d,O["door"],.35); w=(b-a)/2
            for k in (0,1): c=a+w*(k+.5); p.win(q,m,c-.17,c+.17,1.0,3.02,.05,frame=.03)
            p.seam(q&((np.abs(m-a)<.02)|(np.abs(m-b)<.02)|(np.abs(m-(a+b)/2)<.02))&(z<3.28)&(z>.60),.4); p.put(q&(np.abs(m-(a+b)/2-.07)<.05)&(z>1.5)&(z<1.64),(90,190,90))
        for m,e in M:
            n=m<4.2; hz=hood(z); w=q&n&(z>1.93)&(z<3.20)&(m<2.84)&(m>hz+.10); p.put(w,BLACK,.3); p.glass(q&n&(z>1.99)&(z<3.12)&(m<2.78)&(m>hz+.20)&(np.abs(m-2.28)>.03),False); p.seam(q&(np.abs(m-3.22)<.018)&(z<3.5),.5)
            if O["leo"]: leosign(p,q,-m if s*e<0 else m,z,-3.05 if s*e<0 else 1.75,1.12,1.22,(50,46,66))
        if K["grille"] and s==1: a,b=K["grille"]; louvre(p,q&(L-x>a)&(L-x<b)&(z>1.20)&(z<1.56),x,.10,(132,136,140),(172,176,180))
        if O["word"]:
            u=-s*x; [arriva(p,q,u,z,-s*(L-a if e_>0 else a)-.72,1.30,1.05,O["word"]) for a,e_ in ((4.52,1),)+(((4.52,-1),) if ONE else ())]
        if O["leo"]: u=-s*x; [kraj(p,q,u,z,-s*(L-a if e_>0 else a)-.72,1.28) for a,e_ in ((4.52,1),)+(((4.52,-1),) if ONE else ())]
        if O["leo"] and (s==1 or ONE):                                # the huge wordmark over the windows behind the door
            v=-s*x+s*(L-14.6) if not ONE else -s*(x-13.63)+(0 if 1 else 0); ZC,RZ,RX=1.87,.90,.78; ring=lambda X:(np.hypot((v-X)/RX,(z-ZC)/RZ)<1)&(np.hypot((v-X)/(RX-.30),(z-ZC)/(RZ-.26))>1)
            m_=(np.abs(v+1.15)<.15)&(z>1.0)&(z<3.40)|ring(0)&~((v>.1)&(z<1.74)&(z>1.44))|(np.abs(z-1.87)<.13)&(np.abs(v)<.62)|ring(2.02)
            p.put(m_&q,OR,.4)
        p.put(q&(z>FZ-.16)&(z<FZ-.06)&(noise(x,z,.11,11)>.70),(118,122,126)); p.seam(q&(np.abs(z-FZ)<.014),.6)
    for m,e in M:
        f=(m<4.2)&(p.nx*e>.02); yy=p.y*e; tl=TAIL[0] or e<0
        hw=np.interp(z,[1.96,2.4,3.4],[1.04,1.03,.94]); ws=f&(z>1.96)&(z<3.44)&(ay<hw); p.put(ws,BLACK,.25); g=ws&(ay<hw-.07)&(z>2.30)&(z<3.36); p.put(g,(58,70,82),.06); p.put(g&(z>2.72)&(z<3.20)&(ay<.72),(150,160,166),.2); p.put(g&(z<2.72)&(z>2.48)&(ay<.60),(40,62,130),.35)
        p.put(ws&(ay<.55)&(z>2.06)&(z<2.24),(30,24,24),.2); MK.text(p,ws,yy,z,-.44,2.09,.12,"KRÁLÍKY" if O["leo"] else "Vsetín",(232,100,48),width=.88); p.put(ws&(np.abs(yy-.15-(3.35-z)*.55)<.022)&(z>2.5),(16,16,18))
        b=f&(z>1.47)&(z<1.96)&(ay<np.interp(z,[1.47,1.96],[.96,1.05])); p.put(b,O["panel"],.3); p.seam(f&(np.abs(z-1.47)<.014)&(ay<.96),.5); O["leo"] and leosign(p,b,yy,z,-.46,1.55,.62,O["logo"]); O["word"] and arriva(p,b,yy,z,-.44,1.62,.60,O["logo"])
        r=f&(z>.84)&(z<1.46)&(ay<.88); p.put(r,(16,17,20),.7); O["leo"] and [MK.text(p,f,yy,z,Y,1.12,.17,"86",(44,44,52),width=.22,bold=.015) for Y in (-1.22,1.0)]
        for Z,c1,c2 in ((1.80,(246,240,214),(226,52,44)),(1.60,(210,212,208),(206,208,204))): D=np.hypot(ay-.86,z-Z); p.put(f&(D<.10),(28,30,34),.3); p.put(f&(D<.075),c2 if tl else c1,.1)
        D=np.hypot(ay-.86,z-1.75); key=(1,0,1) if ONE and e<0 else (0,0,1); p.k[f&(D<.18)]=key; p.k[(m<1.9)&(ay>1.16)&(np.abs(z-1.72)<.12)&(p.nx*e>.05)&(p.nx*e<.5)]=np.array(key)*.5
        p.put((m<3)&(np.hypot(ay,z-3.62)<.09)&(p.nx*e>.02),(206,206,198),.1)
    p.weather(3.50,light=O["light"],soot=[(L-K["ex"][0],.3,1.5,.6,.5),(L*.45,0,4,.5,.2)],ends=(3.5,L-3.5) if ONE else (-1,L-3.5))
def sill(x):
    m=L-x; b=np.interp(m,[0,3.0,3.15,5.75,5.9,40],[.34,.34,.95,.95,.44,.44])
    return np.maximum(b,np.interp(x,[0,3.0,3.15,5.75,5.9,40],[.34,.34,.95,.95,.44,.44]) if ONE else np.interp(x,[0,2.35,2.5,40],[.95,.95,.44,.44]))

def make(tail=False):
    def f():
        TAIL[0]=tail; fr=lambda z:(L-nose(z),.72,2.3,.20); re=(lambda z:(nose(z),.72,2.3,.20)) if ONE else (lambda z:(.25,.03,8,0)); hull(SEC,fr,re,paint,cut=lambda x,y,z:z<sill(x)); pod=O["pod"]
        for e in (1,-1) if ONE else (1,):
            X=lambda m:L-m if e>0 else m; bx=lambda a,b,*r,**k:box(min(X(a),X(b)),max(X(a),X(b)),*r,**k)
            bogie(X(K["b"]),2.1); plough(X(.30),e,O["lip"],O["lip"],wt=1.02,wb=.98,top=.45,bottom=.29,lean=0,depth=.9,slope=0); auto_coupler(X(.02),e,1.05,(96,98,100)); bx(1.1,2.9,-1.0,1.0,.40,.8,(22,22,23))
            for s in (-1,1): bx(2.28,2.42,s*1.58-.11,s*1.58+.11,1.95,2.42,(24,25,28),.5,.03)
        if not ONE:
            bogie(0,2.7,True)
            for k in range(5): box(.02+.045*k,.045+.045*k,-1.18+.03*(k%2),1.18-.03*(k%2),.95,3.70-.03*(k%2),(40,42,46) if k%2 else (66,68,72),.9)
            box(.21,.25,-1.3,1.3,.95,3.5,(38,40,44),.8)
        box(.4 if not ONE else 1.5,L-1.5,-1.12,1.12,.60,1.0,(22,22,22)); a,b=K["low"]; box(L-b+.3,L-a-.3,-1.15,1.15,.34,.62,(34,35,36),.8,.04)
        for a,b in K["box"]+K["ac"]:
            box(L-b,L-a,-.88,.88,3.88,4.27,pod,.5,.10); [box(L-b+.4+.75*k,L-b+.9+.75*k,-.62,.62,4.265,4.285,tuple(int(c*.55) for c in pod),.7) for k in range(int((b-a-.7)/.75))]
        for m in K["ex"]: prim("cyl",(L-m,.45,4.12),(.20,.20,.44),(88,82,76),.5); box(L-m-.9,L-m-.3,-.6,.1,3.98,4.16,pod,.5,.04)
        box(L-10.2,L-9.4,-.4,.4,4.0,4.12,pod,.5,.03); horn(L-3.55,-.45,4.10,1); prim("cyl",(L-3.75,.35,4.15),(.10,.10,.18),(60,62,66),.5)
        if ONE: horn(3.55,.45,4.10,-1)
    return f
if __name__=="__main__":
    run([(make(),L,False)] if ONE else [(make(False),L,False),(make(True),L,True)],
        check=dict(side=(L/2,2.0,27 if ONE else 22),photos=[("front",(L+6.5,-4.6,1.7),(L-2.2,-.35,2.1),38),("roof",(L+20,14,17),(L/2+2,0,2),62)]))

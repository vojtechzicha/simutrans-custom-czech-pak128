"""The decorations of single towns, drawn larger than they are so that they can be seen: {name in the palette: function(p, m, x, z, R, Lf, G)}. u = along the side as one reads it."""
from busliv import *
W_=(216,219,221)
def both(R,Lf,m,a,b,G):
    """(side, u, start) of something between a and b metres from the front, read from left to right on both sides"""
    return ((R,-m,-b),(Lf,m,a))
def arches(p,m,x,z,R,Lf,G):                                                # Havířov: three white arches and the yellow motto
    for s,u,a in both(R,Lf,m,G.A0+.9,G.A0+3.3,G): [p.put(s&(np.abs(np.hypot(u-a-.25-i*.42,z-.62)-.24)<.055)&(z>.62),W_) for i in range(3)]; p.word(s,u,a+1.35,a+2.9,.66,.88,(232,196,44),size=.07)
def mosaic(p,m,x,z,R,Lf,G):                                                # Trutnov: squares that thicken towards the rear, and the town's name
    f=m/G.B; q=p.flank&(z<G.BZ+.25)&(z>.55); n=noise(np.floor(m/.25)*.25,np.floor(z/.22)*.22,.25,31); p.put(q&(n>.86-.42*np.clip((f-.30)/.65,0,1)),(206,214,218)); p.put(q&(noise(np.floor(m/.25)*.25,np.floor(z/.22)*.22,.25,37)>.90-.25*np.clip((f-.35)/.6,0,1)),(20,104,160))
    for s,u,a in both(R,Lf,m,G.A0+.75,G.A0+2.6,G): letters(p,s,u,z,a,.62,.36,"MHD",W_,.5)
def over_words(p,m,x,z,R,Lf,G): [p.word(s,u,a,a+G.B*.62,G.GT+.02,G.GT+.16,(40,43,47),size=.07) for s,u,a in both(R,Lf,m,G.B*.2,G.B*.82,G)]
def landmarks(p,m,x,z,R,Lf,G): q=p.flank&(x<2.6)&(x>.5)&(z>G.BZ+.05)&(z<2.35); p.put(q&(np.abs(z-G.BZ-.30-.45*noise(np.floor(m/.24)*.24,0*z,.3,11))<.035),W_); p.put(q&(noise(np.floor(m/.2)*.2,z*0,.2,13)>.72)&(z<G.BZ+.7),W_)
def nj(p,m,x,z,R,Lf,G): [p.word(s,u,a,a+1.9,1.55,1.80,W_,size=.09) for s,u,a in both(R,Lf,m,G.B-2.7,G.B-.8,G)]
def swoosh(p,m,x,z,R,Lf,G):                                                # Arriva: a white sweep rising to the rear
    a=G.B-3.6; c=.45+.62*sm_(np.clip((m-a)/3.3,0,1)); p.put(p.flank&(m>a)&(np.abs(z-c)<.05+.10*np.clip((m-a)/3,0,1))&(z<G.BZ),W_)
sm_=lambda q:q*q*(3-2*q)
def bricks(p,m,x,z,R,Lf,G): q=p.flank&(z<G.BZ)&(m>1.9); r_=np.floor(z/.2); n=noise(np.floor((m+r_*.37)/.55)*.55,r_*.2,.3,19); p.put(q&(n>.52),(34,48,108)); p.put(q&(n<.36),(76,150,198)); p.put(q&(np.mod(z,.2)<.03),W_)
def mark(p,m,x,z,R,Lf,G): p.put(Lf&(np.hypot(m-G.A0+1.1,z-.82)<.20),W_)
def demo(p,m,x,z,R,Lf,G):
    O_=(226,120,34); c=np.interp(m,[5,8.6,10.2,G.B],[G.BZ+.10,G.BZ+.18,2.45,2.50]); w=np.interp(m,[5,9,10.5,G.B],[.10,.20,.34,.40]); p.put(p.flank&(m>5)&(np.abs(z-c)<w),O_); p.put(p.flank&(m>5)&(np.abs(z-c)<w)&(np.mod(m+z,.34)<.07),(236,200,160))
def krnov_(p,m,x,z,R,Lf,G): q=z<G.BZ-.02; chevrons(p,m,x,z,R&q,Lf&q)                     # the arrows end below the windows
def wave(p,m,x,z,R,Lf,G): p.put(p.flank&(z<.66+.40*np.maximum.reduce([np.exp(-((m-a)/1.05)**2) for a,_ in G.AX])),(188,28,36))
def cab(p,m,x,z,R,Lf,G): p.put(Lf&(m<G.A0-.55)&(z>.70)&(z<G.BZ+.1),(8,9,10),.42)
def jh(p,m,x,z,R,Lf,G):                                                    # Jindřichův Hradec: the town's sign behind the front wheel
    for s,u,a in both(R,Lf,m,G.A0+.8,G.A0+1.5,G): p.put(s&(np.hypot(u-a-.35,z-.82)<.24),(214,34,40)); p.put(s&(np.hypot(u-a-.35,z-.82)<.13),W_)
def bridge(p,m,x,z,R,Lf,G):                                                # Písek: the blue arches of the stone bridge along the lower side
    b_=(36,74,160); q=p.flank&(z<G.BZ-.05)&(m>G.A0+.7)&(m<G.AX[-1][0]-.7); t=np.mod(m-G.A0-.7,1.05)-.52; p.put(q&(z<.96)&~((np.hypot(t,(z-.38)*1.0)<.42)&(z<.84)),b_)
def patches(p,m,x,z,R,Lf,G):
    for a,n in ((G.A0+1.0,4),(G.B-2.1,3)):
        for i in range(n): u=(m-a-i*.56)/.56; p.put(p.flank&(z<1.02)&(z>.36)&(np.abs(u)<(1.02-z)/1.3+.05)&(z<1.02-.05*(i%3)),((70,178,96),(20,190,204))[i%2])
def cheb(p,m,x,z,R,Lf,G):                                                  # Cheb: CH in red beside its red cross, a grey line under the windows
    r_=(200,34,40); p.put(p.flank&(np.abs(z-.62)<.03)&(m>1.9),(120,124,128))
    for s,u,a in both(R,Lf,m,G.A0+.75,G.A0+1.9,G): letters(p,s,u,z,a,.66,.40,"CH",r_,.55)
def cross(p,m,x,z,R,Lf,G): q=Lf&(m>G.B-2.2)&(m<G.B-1.1); d=np.abs(m-G.B+1.65); h=np.abs(z-1.72); p.put(q&((d<.11)&(h<.38)|(h<.11)&(d<.38)),(200,34,40))
def brod(p,m,x,z,R,Lf,G): [p.put(s&(u>a)&(u<a+1.1)&(z>.74)&(z<1.0),(66,58,62)) for s,u,a in both(R,Lf,m,G.A0+.8,G.A0+1.9,G)]
def band28(p,m,x,z,R,Lf,G):                                                # DPMP 28Tr: the thin red band low on the side, broken at the front wheel and round the emblem in the middle
    mid=(G.AX[0][0]+G.AX[1][0])/2+.6; q=p.flank&(z>.56)&(z<.90)&(m>.55)&~((m>G.A0+.55)&(m<G.A0+1.45))&~((np.abs(m-mid)>.32)&(np.abs(m-mid)<.72)); p.put(q,(188,34,46))
def redtail(p,m,x,z,R,Lf,G): p.put(p.flank&(z<G.BZ)&(m>15.4+1.0*np.clip((z-.30)/(G.BZ-.30),0,1)),(200,46,40))      # Ústí, Solaris IV: the lower body red behind a slant
def black27(p,m,x,z,R,Lf,G):                                               # DPMB 27Tr: the black band up to the roof edge over the front half of the front section and over the rear one
    J=G.J[0]; p.put(p.flank&(z>G.GT-.02)&(z<G.EDGE)&((m<J*.5-.9*(z-G.GT))|(m>J+1.2)),(9,10,11))

D={"dpmp_28tr_decal":band28,"ul_sol4_decal":redtail,"havirov_logo":arches,"trutnov":mosaic,"chr_lettering":over_words,"hranice":landmarks,"nj_marks":nj,"arriva_swoosh":swoosh,"fm_bricks":bricks,"csad_mark":mark,"demo_swoosh":demo,"krnov":krnov_,"mdpo_wave":wave,"dszo_cab":cab,"jh_side":jh,"pisek":bridge,"kv_patches":patches,"cheb_side":cheb,"cheb_cross":cross,"brod_logo":brod}

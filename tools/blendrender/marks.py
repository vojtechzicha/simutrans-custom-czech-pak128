"""Words, logos, class numbers and signs for units and railcars: the same marks as on the coaches, set by metres along the car.

A car has its cab at +x and is L long. `both(p, x, L)` gives each side as (q, u, left): q = its points, u = metres from the left end as that side is seen,
left = True for the left side of the car (its cab at the left). at(L, a, b, left) turns a span given from the joint (x) into the u of that side."""
import numpy as np
from loco import letters,cdlogo,FONT
ACC={"Č":"Cv","č":"cv","ě":"ev","š":"sv","ř":"rv","ž":"zv","ň":"nv","Š":"Sv","Ž":"Zv","Ř":"Rv","á":"a/","é":"e/","í":"i/","ý":"y/","ú":"u/","ó":"o/","ů":"uo","Á":"A/","É":"E/","Í":"I/","Ě":"Ev","Ú":"U/","Ň":"Nv","Ů":"Uo","Ó":"O/","Ý":"Y/","ő":"o/","ś":"s/","Ś":"S/","Ł":"L-","ł":"l-","Ż":"Z.","ż":"z.","Ń":"N/","Ć":"C/","Ę":"E,","ę":"e,","Ą":"A,","ć":"c/","ń":"n/","ą":"a,","ö":"o:","ü":"u:","ä":"a:","Ö":"O:"}
def text(p,q,u,z,u0,z0,h,s,col,width=None,wide=.5,slant=0,bold=0):
    """a word from u0 on, capitals h high, `width` metres long if given, with its accents; bold = metres it is thickened by"""
    n=len(s); wide=width/(n*1.2-.2)/h if width else wide; cell=h*wide*1.2; base="".join(ACC.get(c,c)[0] for c in s)
    for d in ((0,bold) if bold else (0,)):
        letters(p,q,u-d,z,u0,z0,h,base,col,wide,slant)
        for k,c in enumerate(s):
            if c in ACC:
                m=ACC[c][1]; x=u-d-slant*(z-z0)-u0-k*cell-cell*.42; y=(z-z0)/h-(1.10 if c.isupper() else .88); w=cell*.30
                g={"v":(np.abs(y-.02-np.abs(x)/w*.10)<.065)&(np.abs(x)<w),"/":(np.abs(x-y*w*2.2)<w*.5)&(np.abs(y)<.12),"o":(np.abs(x)<w*.6)&(np.abs(y)<.09),":":(np.abs(np.abs(x)-w*.7)<w*.35)&(np.abs(y)<.06),",":(np.abs(x-w)<w*.4)&(np.abs((z-z0)/h+.08)<.07),".":(np.abs(x)<w*.35)&(np.abs(y)<.07),"-":(np.abs((z-z0)/h-.5-(x+w*.9)/w*.10)<.055)&(np.abs(x+w*.9)<w)}[m]
                p.put(q&g,col)
    return u0+n*cell
def fit(p,q,u,z,a,b,z0,z1,s,col,slant=0,bold=0):
    """a word set into the box a .. b, z0 .. z1"""
    text(p,q,u,z,a,z0,z1-z0,s,col,width=b-a,slant=slant,bold=bold)
def upright(p,q,u,z,uc,z0,z1,w,s,col):
    """a word that runs up the side, its middle at uc, w = height of its letters"""
    text(p,q,z,-(u-uc),z0,-w/2,w,s,col,width=z1-z0)
def iccc(p,q,u,z,u0,z0,h,orange=(224,84,36),line=(70,80,100),name=None):
    """PKP Intercity's logo: an orange iC, two C's in outline behind it, the name below"""
    k=letters
    for d in (1.30,1.78): k(p,q,u,z,u0+d*h,z0,h,"C",line,.62,.20)
    for d in (0,.06*h): k(p,q,u-d,z,u0,z0,h,"iC",orange,.62,.20)
    name and text(p,q,u,z,u0+.55*h,z0-.36*h,.21*h,"PKP INTERCITY",name,width=2.1*h,slant=.15)
def both(p,x,L):
    for s in (1,-1): q=p.side(s); yield q,(np.where(p.sg>0,L-x,x)),s>0
def at(L,a,b,left): return (L-b,L-a) if left else (a,b)
def cdname(p,x,L,a,b,z0,col,h=.36,cap=.26,lx=None):
    """ČD's logo and "České dráhy" in the span a .. b (from the joint), the logo on the left on either side"""
    for q,u,left in both(p,x,L):
        c,d=at(L,a,b,left); z=p.z; w=1.75*h; cdlogo(p,q,u,z,c,z0,h,col); text(p,q,u,z,c+w+.10,z0+(h-cap)*.45,cap,"České dráhy",col,width=d-c-w-.10)
def digit(p,q,u,z,c,d,col,z0=2.14,z1=2.80):
    """the class: 1 or 2, drawn in strokes"""
    h=z1-z0; w=h*.30; t=min(.055,h*.13)
    if d==1: p.put(q&(np.abs(u-c-.03)<t)&(z>z0)&(z<z1),col); p.put(q&(np.abs((z1-z)-(c-u)*1.1-.02)<t*1.2)&(u<c+.02)&(u>c-w),col)
    else: k=z1-w; p.put(q&(np.abs(np.hypot(u-c,z-k)-w+.03)<t)&((z>k)|(u>c)&(z>k-w*.7)),col); p.put(q&(np.abs((u-c+w*.9)-(z-z0)*(w*1.55/(h-w)))<t*1.25)&(z>z0)&(z<k-w*.4),col); p.put(q&(np.abs(u-c)<w)&(z>z0)&(z<z0+2*t),col)
def klass(p,q,u,c,d,col,back,z1=3.06,rows=3,h=.42):
    """the class as it stands beside a window today: the figure, under it rows of two small signs, 30 cm wide; d = (1, 2): both figures, one above the other"""
    z=p.z; D=d if isinstance(d,tuple) else (d,)
    for k in D: digit(p,q,u,z,c,k,col,z1-h,z1); z1-=h+.08
    m=tuple(int(.55*a+.45*b) for a,b in zip(col,back))
    for k in range(rows): p.put(q&(np.abs(u-c)<.15)&(np.abs(u-c)>.02)&(np.abs(z-z1+.03+.16*k)<.055),m)
def classes(p,x,L,c,d,col,back,z1=3.06,rows=3,sides=(1,1)):
    """the class at x = c (from the joint) on both sides"""
    for (q,u,left),k in zip(both(p,x,L),sides): k and klass(p,q,u,L-c if left else c,d,col,back,z1,rows)
def doorsign(p,x,L,c,col,z=1.16,n=1,w=.20):
    """small framed signs on a door leaf: filled squares w wide at x = c"""
    for q,u,left in both(p,x,L):
        for k in range(n): a=(L-c if left else c)+(k-(n-1)/2)*(w+.06); p.put(q&(np.abs(u-a)<w/2)&(np.abs(p.z-z)<w/2)&~((np.abs(u-a)<w/2-.05)&(np.abs(p.z-z)<w/2-.05)),col); p.put(q&(np.hypot(u-a,p.z-z)<w*.22),col)
def greencross(p,x,L,c,z,w=.17):
    for q,u,left in both(p,x,L): a=u-(L-c if left else c); b=p.z-z; p.put(q&(np.abs(a)<w/2)&(np.abs(b)<w/2),(20,130,70)); p.put(q&((np.abs(a)<.025)&(np.abs(b)<.06)|(np.abs(b)<.025)&(np.abs(a)<.06)),(236,240,238))

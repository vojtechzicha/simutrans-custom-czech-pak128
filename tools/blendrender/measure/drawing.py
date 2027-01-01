"""drawing.py PICTURE a0X wheelbase_px_from a1X METRES overhang ground [r,g,b [tolerance]]: reads a side drawing of a maker's data sheet (cut out as a picture, door side, front to the right): every pane of the glass colour and every dark field as metres from the nose and above the road.
a0X, a1X = pixels of the front and the next axle, METRES = the wheelbase between them, overhang = nose to front axle."""
import sys,numpy as np
from PIL import Image
from scipy import ndimage
def panes(f,a0,a1,wb,ov,g,col=(177,194,188),tol=14,least=60,flip=None):
    im=np.asarray(Image.open(f).convert("RGB")).astype(int); s=abs(a0-a1)/wb; d=1 if a0>a1 else -1; nose=a0+d*ov*s; L,n=ndimage.label((np.abs(im-np.array(col)).max(2)<tol)); O=[]
    for i,q in enumerate(ndimage.find_objects(L)):
        y,x=q
        if (x.stop-x.start)*(y.stop-y.start)<least or (L[q]==i+1).sum()<least*.6 or x.stop-x.start<.12*s: continue
        a,b=sorted((d*(nose-x.start)/s,d*(nose-x.stop)/s)); O.append((round(a,2),round(b,2),round((g-y.stop)/s,2),round((g-y.start)/s,2)))
    return sorted(O),s
def level(f,x,a0,a1,wb,g,dark=90):
    """the dark fields in one column of pixels, as heights"""
    im=np.asarray(Image.open(f).convert("L")).astype(int); s=abs(a0-a1)/wb; c=im[:,int(x)]<dark; y=np.nonzero(np.diff(np.r_[0,c.astype(int),0]))[0]; return [(round((g-b)/s,2),round((g-a)/s,2)) for a,b in zip(y[::2],y[1::2]) if b-a>3]
if __name__=="__main__":
    f=sys.argv[1]; a=list(map(float,sys.argv[2:7])); c=tuple(map(int,sys.argv[7].split(","))) if len(sys.argv)>7 else (177,194,188); t=int(sys.argv[8]) if len(sys.argv)>8 else 14
    P,s=panes(f,*a[:2],a[2],a[3],a[4],c,t); print(f,"%.1f px/m"%s); print("\n".join(f"  {p[0]:6.2f} {p[1]:6.2f}   z {p[2]:.2f} {p[3]:.2f}" for p in P))

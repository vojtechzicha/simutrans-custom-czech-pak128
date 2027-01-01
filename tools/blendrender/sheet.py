"""Sprite sheets of vehicles modelled in Blender, in the soft style of OpenTTD's CZTR set.

    python tools/blendrender/sheet.py [family ...] [--preview DIR] [--check DIR] [--jobs N]

family = 847, ceske-drahy/847, 847/najbrt2 or ceske-drahy/847/najbrt2; the table is families.py.

Renders a model (one Blender script each) in the eight directions, averages it down to the pak's
pixels and writes <family>/sprites/<livery>.png with soft (half transparent) edges and a light ground
shadow, and <livery>@2x.png, the same at double size, which the fork shows when zoomed in. Needs Blender 5 (`blender` on the PATH) and a Metal GPU; a run takes about 15 s. Two runs on
one machine give the same sheet; another Blender version may not, so commit the sheet.

Scale, the same for everything (owner, January 2027): 1 px = 1/4.889 m across and up. Along the track a vehicle is squeezed to
`length` = metres x 0.661, rounded (a section of the 847 is 22.2 m and 15 long, a 24.5 m coach 16, a 26.4 m one 17, a 12 m bus 8).
kit.length() works it out and the family.yaml must say the same.
"""
import argparse,os,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import yaml
from families import FAMILIES
from kit import PPM,length,share
from PIL import Image

HERE=Path(__file__).resolve().parent; ROOT=HERE.parent.parent
SS=8*PPM; r2=2**.5
STEP=[(-4,-2),(0,-2*r2),(4,-2),(4*r2,0),(4,2),(0,2*r2),(-4,2),(-4*r2,0)]      # px per carunit, columns w nw n ne e se s sw
GROUND=[(59,89.5),(64,81.7),(69,89.5),(60.5,92),(59,89.5),(64,88.7),(69,89.5),(60.5,92)]   # middle of an 8-unit vehicle on the rails
LANE=[(58,85),(74,89),(84,96),(66,106),(46,96),(50,90),(66,86),(65,92)]                  # the same for a bus in its lane, as the road vehicles of pak128.cs stand
KEY=(231,255,255); GLASS=(0x4D,0x4D,0x4D); HEAD=(0xFF,0xFF,0x53); TAIL=(0xFF,0x21,0x1D)

def middle(length,c):
    """how far the middle of a vehicle of this length lies from that of one 8 long. Every vehicle is drawn in the middle of its cell, or the long ones would not fit
    in it; build.py (`centred: true`) moves the picture back by the same pixels"""
    return round((4-length/2)*STEP[c][0]),round((4-length/2)*STEP[c][1])
def average(a,c,length,k,ground=GROUND,mid=(0,0)):
    """premultiplied picture -> mean over each pixel of the cell (128 x 128, or k times that)"""
    H,W=a.shape[:2]; n=128*k; q=SS/PPM/k; st=STEP[c]; gx=(ground[c][0]+(4-length/2)*st[0]-mid[0])*k; gy=(ground[c][1]+(4-length/2)*st[1]-mid[1])*k
    I=np.zeros((H+1,W+1,a.shape[2])); I[1:,1:]=a.cumsum(0,dtype=np.float64).cumsum(1)
    def s(v,n): v=np.clip(v,0,n); i=np.minimum(np.floor(v).astype(int),n-1); return i,v-i
    xi,xf=s(W/2+(np.arange(n+1)-gx)*q,W); yi,yf=s(H/2+(np.arange(n+1)-gy)*q,H); xf=xf[None,:,None]; yf=yf[:,None,None]
    J=I[yi][:,xi]*(1-yf)*(1-xf)+I[yi+1][:,xi]*yf*(1-xf)+I[yi][:,xi+1]*(1-yf)*xf+I[yi+1][:,xi+1]*yf*xf
    return (J[1:,1:]-J[:-1,1:]-J[1:,:-1]+J[:-1,:-1])/(q*q)

def png16(f):
    """a 16 bit RGBA png as floats; Pillow reads only 8 bits of it, which is enough here"""
    return np.asarray(Image.open(f).convert("RGBA")).astype(np.float32)/255

def cell(a,m,c,length,lamp,thin,k,ground=GROUND,mid=(0,0)):
    o=average(a,c,length,k,ground,mid); al=o[...,3]; rgb=o[...,:3]/np.maximum(al,1e-3)[...,None]*255
    solid=al>.9
    p=np.where(solid[...,None],rgb,0); n=np.zeros_like(p); w=np.zeros(al.shape+(1,))        # a little sharper
    for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)): n+=np.roll(p,(dy,dx),(0,1)); w+=np.roll(solid,(dy,dx),(0,1))[...,None]
    rgb=np.where(solid[...,None]&(w>0),rgb+.35/k*(rgb-n/np.maximum(w,1)),rgb)
    m=average(m,c,length,k,ground,mid)
    out=np.dstack([rgb,np.where(solid,255,np.where(al<.06,0,al*255))]).clip(0,255).round().astype(np.uint8)
    def put(w,colour): out[w]=(*colour,255)
    put(solid&((m[...,0]-m[...,2] if lamp=="both" else m[...,0])>(.62 if k==1 else .85)),GLASS)
    if thin and c not in (1,5):                                                # one unbroken row of full colour, two at double size
        line=m[...,1]; best=line>.5 if k==2 else np.zeros_like(solid)
        for x in range(128*k):
            if line[:,x].max()>.22: best[line[:,x].argmax(),x]=True
        put(best&solid,tuple(int(v*(.9 if c==4 else 1)) for v in thin))
    both=lamp=="both"                                                          # then tail lamps are blue and red in the mask
    for lp,colour in ((m[...,2]-m[...,0],HEAD),(np.minimum(m[...,0],m[...,2]),TAIL)) if both else ((m[...,2].copy(),HEAD if lamp=="head" else TAIL),):
        for _ in range(2 if lamp else 0):                                      # a pixel a lamp, four at double size
            y,x=np.unravel_index(lp.argmax(),lp.shape)
            if lp[y,x]<.2: break
            put(np.s_[y:y+k,x:x+k],colour); lp[max(0,y-2*k):y+3*k,max(0,x-2*k):x+3*k]=0
    return out

def colour(f):
    a=png16(f); dark=(a[...,:3].max(-1)<.03)&(a[...,3]<.97)
    a[...,3]=np.where(dark,a[...,3]*.5,a[...,3])                                # CZTR's shadow is light
    blue=np.clip((a[...,2:3]-a[...,0:1]-.12)/.2,0,1); a[...,:3]*=(.87,.91,.91); a[...,0:1]*=1-.28*blue   # blues without the purple
    a[...,:3]*=a[...,3:4]; return a

def build(name,liv,tmp):
    """-> the sheet, the sheet at double size"""
    f=FAMILIES[name]; rows=len(f["metres"]); d=Path(tmp); thin=f["liveries"][liv]; has=range(rows)
    if isinstance(thin,dict): has=thin.get("rows",has); thin=thin.get("thin")
    Y=yaml.safe_load((ROOT/f"vehicle-{f.get('mode','rail')}"/name/"family.yaml").read_text(encoding="utf-8")); said={v["row"]:int(v["fields"]["length"]) for v in Y["vehicles"]}
    if not Y.get("centred"): sys.exit(f"{name}: family.yaml needs `centred: true`")
    want=[length(m) for m in f["metres"]]; at=want; scale={}
    if f.get("joints"):                                                          # a unit whose joints fall between whole lengths: one scale for all of it, each section at its true place
        M=f["metres"]; want=list(share(M,f.get("unit"))); u=f.get("unit",rows); at=[]
        for i in range(rows):
            j=i//u*u; q=sum(want[j:j+u])/sum(M[j:j+u]); at.append(2*(q*(sum(M[j:i])+M[i]/2)-sum(want[j:i])))
            if length(sum(M[j:j+u]))!=sum(want[j:j+u]): sys.exit(f"{name}: {sum(M[j:j+u])} m are {length(sum(M[j:j+u]))}, not {want[j:j+u]}")
        scale={"SQUEEZE":str(round(q*4*r2/PPM,5))}
    if any(want[r]!=l for r,l in said.items()): sys.exit(f"{name}: length in family.yaml is {said}, {f['metres']} m are {want}")
    def render(views):
        """both passes of the given [(row, column)], the colours and the masks at the same time"""
        cols=",".join(map(str,sorted({c for _,c in views}))); rs=",".join(map(str,sorted({r for r,_ in views}))); jobs=[]
        for kind,env,samples in (("c",{},"32"),("m",{"MASK":"1"},"8")):
            (d/kind).mkdir(parents=True,exist_ok=True)
            jobs.append(subprocess.Popen(["blender","-b","-P",str(HERE/f["script"]),"--",str(d/kind),cols,str(SS),samples],env={**os.environ,"FAMILY":name,"LIVERY":liv,"ROWS":rs,**scale,**env},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True))
        for j in jobs:
            log=j.communicate()[0]
            if j.returncode or "Traceback" in log: sys.exit(log[-3000:])
    def bad(r,c):
        """a busy graphics card has returned noise, black squares and flat silhouettes without an error: the two passes must show the same outline (sound ones differ by 0.2-0.6 %, a little more on small pictures, which are mostly edge)"""
        try: a,m=[png16(d/k/f"c{r+1}_{c}.png") for k in "cm"]
        except OSError: return True
        o=m[...,3]>.99; n=o.sum(); solid=a[...,3]>.97
        if a.shape!=m.shape or n<400 or n>.6*o.size or (solid&(m[...,3]<.01)).sum()>.015*n or (a[...,:3].max(-1)[o]<.004).mean()>.5: return True      # a black square, a black vehicle
        y=a[...,:3].mean(-1)[o]; h=np.bincount((y*255).astype(int),minlength=256)                                            # a flat silhouette: one colour all over, or no shadow
        if y.std()<.03 or h.max()>.6*n or ((a[...,3]>.02)&(m[...,3]<.01)).sum()<.01*n: return True
        return (o&(a[...,3]<.97)).sum()>max(.025*n,3.4*n**.5,min(300,5.5*n**.5)) or ((a[...,:3].max(-1)>.12)&(m[...,3]<.01)&(a[...,3]>.3)).sum()>.015*n
    todo=[(r,c) for r in has for c in range(8)]
    for turn in range(4):
        render(todo); todo=[v for v in todo if bad(*v)]
        if not todo: break
        print(f"{name}/{liv}: {len(todo)} views came out damaged, again",flush=True)
    else: sys.exit(f"{name}/{liv}: views stay damaged: {todo}")
    sheets=[np.zeros((128*k*rows,1024*k,4),np.uint8) for k in (1,2)]
    for r in has:
        for c in range(8):
            a=colour(d/"c"/f"c{r+1}_{c}.png"); m=png16(d/"m"/f"c{r+1}_{c}.png"); m[...,:3]*=m[...,3:4]
            for k,s in zip((1,2),sheets): n=128*k; s[r*n:r*n+n,c*n:c*n+n]=cell(a,m,c,at[r],f["lamps"][r],thin,k,LANE if f.get("mode") in ("bus","trolleybus") else GROUND,middle(want[r],c))
    for s in sheets: s[s[...,3]==0]=(*KEY,0)
    return [Image.fromarray(s,"RGBA") for s in sheets]

def main():
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("family",nargs="*",help="family or family/livery"); ap.add_argument("--preview"); ap.add_argument("--check"); ap.add_argument("--keep",help="folder for the big renders"); ap.add_argument("--jobs",type=int,default=2,help="liveries at a time; with more the graphics card returns damaged pictures more often (they are found and repeated)"); A=ap.parse_args()
    todo=[(n,l) for n,f in FAMILIES.items() for l in f["liveries"] if not A.family or {n,n.split("/")[1],f"{n}/{l}",f"{n.split('/')[1]}/{l}"}&set(A.family)]
    if not todo: sys.exit("no such family: "+" ".join(A.family))
    def one(t):
        n,l=t
        if A.check:
            d=Path(A.check).resolve()/n/l; d.mkdir(parents=True,exist_ok=True)
            r=subprocess.run(["blender","-b","-P",str(HERE/FAMILIES[n]["script"]),"--",str(d)],env={**os.environ,"FAMILY":n,"LIVERY":l,"CHECK":"1"},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
            if r.returncode or "Traceback" in r.stdout: sys.exit(r.stdout[-3000:])
            return print(d)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(A.preview)/n if A.preview else ROOT/f"vehicle-{FAMILIES[n].get('mode','rail')}"/n/"sprites"; out.mkdir(parents=True,exist_ok=True)
            for im,x in zip(build(n,l,Path(A.keep)/n/l if A.keep else tmp),("","@2x")): im.save(out/f"{l}{x}.png")
            print(out/f"{l}.png",flush=True)
    with ThreadPoolExecutor(A.jobs) as ex: list(ex.map(one,todo))
if __name__=="__main__": main()

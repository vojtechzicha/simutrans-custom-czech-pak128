"""Sprite sheets of vehicles modelled in Blender, in the soft style of OpenTTD's CZTR set.

    python tools/blendrender/sheet.py [family ...] [--preview DIR] [--check DIR]

Renders a model (one Blender script each) in the eight directions, averages it down to the pak's
pixels and writes <family>/sprites/<livery>.png with soft (half transparent) edges and a light ground
shadow, and <livery>@2x.png, the same at double size, which the fork shows when zoomed in. Needs Blender 5 (`blender` on the PATH) and a Metal GPU; a run takes about 15 s. Two runs on
one machine give the same sheet; another Blender version may not, so commit the sheet.

Scale, the same for every train (owner, January 2027: all match the 847): 1 px = 1/3.667 m across and up. Along
the track a vehicle is squeezed to `length` = metres x 11 / 22.2, rounded (a section of the 847 is 22.2 m and 11
long, a 24.5 m coach 12, a 26.4 m one 13). kit.length() works it out and the family.yaml must say the same.
"""
import argparse,os,subprocess,sys,tempfile
from pathlib import Path
import numpy as np
import yaml
from kit import PPM,length
from PIL import Image

HERE=Path(__file__).resolve().parent; ROOT=HERE.parent.parent
# One entry per family: the script, metres of each sheet row (over the couplers, for a unit to the middle of the joint), its
# lamps (head, tail or None) and per livery the colour of the thin line that is kept in full colour (None = no line)
YELLOW=(236,186,36); RED=(206,34,32)
FAMILIES={"847":dict(script="cd_847.py",metres=(22.2,22.2),lamps=("head","tail"),out="vehicle-rail/ceske-drahy/847/sprites",
                     liveries=dict(najbrt2=YELLOW,pidsedocervena=YELLOW,plzenskykraj=None,pardubickykraj=RED)),
          "844":dict(script="cd_844.py",metres=(21.865,21.865),lamps=("head","tail"),out="vehicle-rail/ceske-drahy/844/sprites",
                     liveries=dict(najbrt2=YELLOW,pardubickykraj=RED,plzenskykraj=None))}
SS=8*PPM; r2=2**.5
STEP=[(-4,-2),(0,-2*r2),(4,-2),(4*r2,0),(4,2),(0,2*r2),(-4,2),(-4*r2,0)]      # px per carunit, columns w nw n ne e se s sw
GROUND=[(59,89.5),(64,81.7),(69,89.5),(60.5,92),(59,89.5),(64,88.7),(69,89.5),(60.5,92)]   # middle of an 8-unit vehicle on the rails
KEY=(231,255,255); GLASS=(0x4D,0x4D,0x4D); HEAD=(0xFF,0xFF,0x53); TAIL=(0xFF,0x21,0x1D)

def average(a,c,length,k):
    """premultiplied picture -> mean over each pixel of the cell (128 x 128, or k times that)"""
    H,W=a.shape[:2]; n=128*k; q=SS/PPM/k; st=STEP[c]; gx=(GROUND[c][0]+(4-length/2)*st[0])*k; gy=(GROUND[c][1]+(4-length/2)*st[1])*k
    I=np.zeros((H+1,W+1,a.shape[2])); I[1:,1:]=a.cumsum(0,dtype=np.float64).cumsum(1)
    def s(v,n): v=np.clip(v,0,n); i=np.minimum(np.floor(v).astype(int),n-1); return i,v-i
    xi,xf=s(W/2+(np.arange(n+1)-gx)*q,W); yi,yf=s(H/2+(np.arange(n+1)-gy)*q,H); xf=xf[None,:,None]; yf=yf[:,None,None]
    J=I[yi][:,xi]*(1-yf)*(1-xf)+I[yi+1][:,xi]*yf*(1-xf)+I[yi][:,xi+1]*(1-yf)*xf+I[yi+1][:,xi+1]*yf*xf
    return (J[1:,1:]-J[:-1,1:]-J[1:,:-1]+J[:-1,:-1])/(q*q)

def png16(f):
    """a 16 bit RGBA png as floats; Pillow reads only 8 bits of it, which is enough here"""
    return np.asarray(Image.open(f).convert("RGBA")).astype(np.float32)/255

def cell(a,m,c,length,lamp,thin,k):
    o=average(a,c,length,k); al=o[...,3]; rgb=o[...,:3]/np.maximum(al,1e-3)[...,None]*255
    solid=al>.9
    p=np.where(solid[...,None],rgb,0); n=np.zeros_like(p); w=np.zeros(al.shape+(1,))        # a little sharper
    for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)): n+=np.roll(p,(dy,dx),(0,1)); w+=np.roll(solid,(dy,dx),(0,1))[...,None]
    rgb=np.where(solid[...,None]&(w>0),rgb+.35/k*(rgb-n/np.maximum(w,1)),rgb)
    m=average(m,c,length,k)
    out=np.dstack([rgb,np.where(solid,255,np.where(al<.06,0,al*255))]).clip(0,255).round().astype(np.uint8)
    def put(w,colour): out[w]=(*colour,255)
    put(solid&(m[...,0]>(.62 if k==1 else .85)),GLASS)
    if thin and c not in (1,5):                                                # one unbroken row of full colour, two at double size
        line=m[...,1]; best=line>.5 if k==2 else np.zeros_like(solid)
        for x in range(128*k):
            if line[:,x].max()>.22: best[line[:,x].argmax(),x]=True
        put(best&solid,tuple(int(v*(.9 if c==4 else 1)) for v in thin))
    lp=m[...,2].copy()
    for _ in range(2):                                                         # a pixel a lamp, four at double size
        y,x=np.unravel_index(lp.argmax(),lp.shape)
        if lp[y,x]<.2: break
        put(np.s_[y:y+k,x:x+k],HEAD if lamp=="head" else TAIL); lp[max(0,y-2*k):y+3*k,max(0,x-2*k):x+3*k]=0
    return out

def colour(f):
    a=png16(f); dark=(a[...,:3].max(-1)<.03)&(a[...,3]<.97)
    a[...,3]=np.where(dark,a[...,3]*.5,a[...,3])                                # CZTR's shadow is light
    blue=np.clip((a[...,2:3]-a[...,0:1]-.12)/.2,0,1); a[...,:3]*=(.87,.91,.91); a[...,0:1]*=1-.28*blue   # blues without the purple
    a[...,:3]*=a[...,3:4]; return a

def build(name,liv,tmp):
    """-> the sheet, the sheet at double size"""
    f=FAMILIES[name]; rows=len(f["metres"]); jobs=[]; d=Path(tmp)
    said=[int(v["fields"]["length"]) for v in sorted(yaml.safe_load((ROOT/f["out"]).parent.joinpath("family.yaml").read_text(encoding="utf-8"))["vehicles"],key=lambda v:v["row"])]
    want=[length(m) for m in f["metres"]]
    if sorted(set(said))!=sorted(set(want)): sys.exit(f"{name}: length in family.yaml is {said}, {f['metres']} m are {want}")
    for kind,env,samples in (("c",{},"32"),("m",{"MASK":"1"},"8")):
        (d/kind).mkdir(parents=True,exist_ok=True)
        jobs.append(subprocess.Popen(["blender","-b","-P",str(HERE/f["script"]),"--",str(d/kind),"all",str(SS),samples],env={**os.environ,"LIVERY":liv,**env},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True))
    for j in jobs:
        log=j.communicate()[0]
        if j.returncode or "Traceback" in log: sys.exit(log[-3000:])
    sheets=[np.zeros((128*k*rows,1024*k,4),np.uint8) for k in (1,2)]
    for r in range(rows):
        for c in range(8):
            a=colour(d/"c"/f"c{r+1}_{c}.png"); m=png16(d/"m"/f"c{r+1}_{c}.png"); m[...,:3]*=m[...,3:4]
            for k,s in zip((1,2),sheets): n=128*k; s[r*n:r*n+n,c*n:c*n+n]=cell(a,m,c,want[r],f["lamps"][r],f["liveries"][liv],k)
    for s in sheets: s[s[...,3]==0]=(*KEY,0)
    return [Image.fromarray(s,"RGBA") for s in sheets]

def main():
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("family",nargs="*",help="family or family/livery"); ap.add_argument("--preview"); ap.add_argument("--check"); ap.add_argument("--keep",help="folder for the big renders"); A=ap.parse_args()
    todo=[(n,l) for n,f in FAMILIES.items() for l in f["liveries"] if not A.family or n in A.family or f"{n}/{l}" in A.family]
    if A.check:
        for n,l in todo:
            d=Path(A.check).resolve()/l; d.mkdir(parents=True,exist_ok=True)
            subprocess.run(["blender","-b","-P",str(HERE/FAMILIES[n]["script"]),"--",str(d)],env={**os.environ,"LIVERY":l,"CHECK":"1"},check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        return
    for n,l in todo:
        with tempfile.TemporaryDirectory() as t:
            out=Path(A.preview)/n if A.preview else ROOT/FAMILIES[n]["out"]; out.mkdir(parents=True,exist_ok=True)
            for im,x in zip(build(n,l,Path(A.keep)/l if A.keep else t),("","@2x")): im.save(out/f"{l}{x}.png"); print(out/f"{l}{x}.png")
if __name__=="__main__": main()

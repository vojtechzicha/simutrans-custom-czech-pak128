"""rect.py OUT.png KEY … : photographs of coaches straightened to a side view, above the same side of the model; both 70 pixels a metre, a line every metre from the left buffers.
The side of a coach is flat, so four places of it fix the picture: the ends of the body at the sole bar and at the roof edge (coach_photos.py; `auto` is off: nothing comes from the tables).
rect.py --model FAMILY[/LIVERY] [rows] renders the model views into $MODEL first (needs Blender)."""
import os,subprocess,sys,fcntl,tempfile,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); sys.path[:0]=[H,B]; D=os.environ.get("PHOTOS","photos"); MO=os.environ.get("MODEL",os.path.join(tempfile.gettempdir(),"coach-models")); F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf",14)
K=70; X0=.4; ZT=4.8                                                         # the strip begins 40 cm before the buffers and ends 4.8 m above the rail
def homo(P):
    """P = (x, y, u, z) … -> matrix that turns (u, z) into the picture"""
    A=[]; n=max(abs(v) for p in P for v in p[:2])
    for x,y,u,z in P: x,y=x/n,y/n; A+=[[u,z,1,0,0,0,-x*u,-x*z,-x],[0,0,0,u,z,1,-y*u,-y*z,-y]]
    M=np.linalg.svd(np.array(A,float))[2][-1].reshape(3,3); return np.diag([n,n,1])@M
def straight(key):
    from coach_photos import P
    d=P[key]; im=Image.open(f"{D}/{d['f']}.jpg").convert("RGB"); M=homo(d["p"]); q=M@np.array([(p[2],p[3],1.) for p in d["p"]]).T; off=np.abs((q[:2]/q[2]).T-np.array([p[:2] for p in d["p"]])).max()
    S=np.array([[1/K,0,-X0],[0,-1/K,ZT],[0,0,1]]); T=M@S; T=T/T[2,2]; return im.transform((1960,350),Image.PERSPECTIVE,T.ravel()[:8],Image.BICUBIC),d,off
def model(fam,rows=None,env=None):
    from families import FAMILIES
    f,l=fam.rsplit("/",1) if fam.count("/")==2 else (fam,next(iter(FAMILIES[fam]["liveries"]))); o=f"{MO}/{f}/{l}"; os.makedirs(o,exist_ok=True); s=os.path.join(tempfile.gettempdir(),"sheet-slots"); os.makedirs(s,exist_ok=True); k=open(s+"/0","w"); fcntl.flock(k,fcntl.LOCK_EX)
    r=subprocess.run(["nice","-n","10","blender","-b","-P",f"{B}/{FAMILIES[f]['script']}","--",o,"all","24"]+([rows] if rows else []),env={**os.environ,"FAMILY":f,"LIVERY":l,"ORTHO":"1",**(dict(ROWS=rows) if rows else {})},capture_output=True,text=True)
    if "Traceback" in r.stdout+r.stderr: sys.exit((r.stdout+r.stderr)[-2500:])
    print(o)
def grid(i,t,zero=0):
    d=ImageDraw.Draw(i)
    for m in range(0,28): x=(m+X0)*K; d.line([(x,0),(x,i.height)],fill=(255,0,0) if m%5==0 else (150,120,60),width=1); d.text((x+2,i.height-17),str(m),fill=(255,230,0),font=F)
    d.text((4,2),t,fill=(255,255,0),font=F); return i
if __name__=="__main__":
    if sys.argv[1]=="--model": [model(*a.split(":")) for a in sys.argv[2:]]; sys.exit()
    R=[]
    for key in sys.argv[2:]:
        i,d,off=straight(key); R.append(grid(i,f"{key}  {d['f']}  side {d['side']}  {off:.1f} px off")); q=f"{MO}/{d['fam']}/o{d['row']}_{d['side']}.png"
        if os.path.exists(q): m=Image.open(q).convert("RGBA"); g=Image.new("RGB",m.size,(112,124,106)); g.paste(m,(0,0),m); R.append(grid(g,d["fam"]+f" row {d['row']}"))
    O=Image.new("RGB",(1960,sum(r.height+4 for r in R))); y=0
    for r in R: O.paste(r,(0,y)); y+=r.height+4
    O.save(sys.argv[1]); print(O.size)

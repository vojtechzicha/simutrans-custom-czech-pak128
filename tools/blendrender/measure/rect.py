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
def warp(d):
    """the last distortion along the coach: eq = lists of places that lie at equal distances (the windows), sym = pairs that lie at equal distances from the two ends -> u true of u read"""
    L=d.get("L",26.4); eq,sym=d.get("eq",[]),d.get("sym",[])
    if not eq and not sym: return lambda u:u,0.
    f=lambda p,u: ((1+p[0])*(u-L/2)+p[1])/(1+p[2]*(u-L/2))+L/2
    def r(p): return np.array([30*v for e in eq for v in np.diff(f(p,np.array(e,float)),2)]+[20*(f(p,a)+f(p,b)-L) for a,b in sym]+[40*(f(p,d.get('ends',(E_,L-E_))[1])-f(p,d.get('ends',(E_,L-E_))[0])-L+2*E_),1.5*(f(p,d.get('ends',(E_,L-E_))[0])-E_),1.5*(f(p,d.get('ends',(E_,L-E_))[1])-L+E_)])
    E_=.20; p=np.zeros(3)
    for _ in range(40):
        q=r(p); J=np.stack([(r(p+np.eye(3)[i]*1e-5)-q)/1e-5 for i in range(3)],1); p=p-np.linalg.lstsq(J,q,rcond=None)[0]
    return lambda u:f(p,np.asarray(u,float)),np.abs(r(p)).max()/30
def straight(key,tune=True):
    from coach_photos import P
    d=dict(P[key]); d["p"]=[(d["c"][i][0]+x/d["c"][i][2],d["c"][i][1]+y/d["c"][i][2],u,z) for i,x,y,u,z in d["p"]] if len(d["p"][0])==5 else d["p"]; w,bad=warp(d) if tune else ((lambda u:u),0.)
    im=Image.open(f"{D}/{d['f']}.jpg").convert("RGB"); M=homo(d["p"])
    if tune and (d.get("eq") or d.get("sym")):                              # the same picture with the true places along the coach
        L=d.get("L",26.4); g=np.linspace(0,L,9); q=M@np.array([(u,z,1.) for u in g for z in (1.,3.)]).T; q=(q[:2]/q[2]).T; M=homo([(*q[2*i+j],float(w(g[i])),z) for i in range(9) for j,z in enumerate((1.,3.))])
    S=np.array([[1/K,0,-X0],[0,-1/K,ZT],[0,0,1]]); T=M@S; T=T/T[2,2]; return im.transform((1960,350),Image.PERSPECTIVE,T.ravel()[:8],Image.BICUBIC),d,bad
def edges(im,z=2.62,h=.10,least=26):
    """places where the picture changes sharply along a line at height z: (metres, darker or brighter)"""
    a=np.asarray(im.convert("L")).astype(float); y=int((ZT-z)*K); g=np.convolve(a[y-int(h*K):y+int(h*K)].mean(0),[1,1,1],"same")/3; d=np.concatenate([np.zeros(2),g[4:]-g[:-4],np.zeros(2)]); o=[]; i=0
    while i<len(d):
        if abs(d[i])>least:
            j=i
            while j+1<len(d) and d[j+1]*d[i]>0 and abs(d[j+1])>least*.5: j+=1
            k=i+int(np.argmax(np.abs(d[i:j+1]))); o.append((round(k/K-X0,2),"+" if d[k]>0 else "-")); i=j+1
        else: i+=1
    return o
def model(fam,rows=None,env=None):
    from families import FAMILIES
    f,l=fam.rsplit("/",1) if fam.count("/")==2 else (fam,next(iter(FAMILIES[fam]["liveries"]))); o=f"{MO}/{f}/{l}"; os.makedirs(o,exist_ok=True); s=os.path.join(tempfile.gettempdir(),"sheet-slots"); os.makedirs(s,exist_ok=True); k=open(s+"/0","w"); fcntl.flock(k,fcntl.LOCK_EX)
    v=FAMILIES[f]["liveries"][l]; v=v.get("rows") if isinstance(v,dict) else None; rows=rows or (",".join(map(str,v)) if v else None)
    r=subprocess.run(["nice","-n","10","blender","-b","-P",f"{B}/{FAMILIES[f]['script']}","--",o,"all","24"],env={**os.environ,"FAMILY":f,"LIVERY":l,"ORTHO":"1",**(dict(ROWS=rows) if rows else {})},capture_output=True,text=True)
    if "Traceback" in r.stdout+r.stderr: sys.exit("\n".join([l for l in (r.stdout+r.stderr).split("\n") if "line " in l or "Error" in l][-6:]))
    print(o)
def grid(i,t,zero=0):
    d=ImageDraw.Draw(i)
    for m in range(0,28): x=(m+X0)*K; d.line([(x,0),(x,i.height)],fill=(255,0,0) if m%5==0 else (150,120,60),width=1); d.text((x+2,i.height-17),str(m),fill=(255,230,0),font=F)
    d.text((4,2),t,fill=(255,255,0),font=F); return i
if __name__=="__main__":
    if sys.argv[1]=="--edges":                                               # --edges KEY [z …]: what stands where, before and after the tuning
        for z in [float(v) for v in sys.argv[3:]] or [2.62]: print(z,"read",*[f"{u}{k}" for u,k in edges(straight(sys.argv[2],False)[0],z)]); print(z,"true",*[f"{u}{k}" for u,k in edges(straight(sys.argv[2])[0],z)])
        sys.exit()
    if sys.argv[1]=="--model": [model(*a.split(":")) for a in sys.argv[2:]]; sys.exit()
    R=[]
    for key in sys.argv[2:]:
        i,d,off=straight(key); R.append(grid(i,f"{key}  {d['f']}  side {d['side']}  {off:.1f} px off")); q=f"{MO}/{d['fam']}/o{d['row']}_{d['side']}.png"
        if os.path.exists(q): m=Image.open(q).convert("RGBA"); g=Image.new("RGB",m.size,(112,124,106)); g.paste(m,(0,0),m); R.append(grid(g,d["fam"]+f" row {d['row']}"))
    O=Image.new("RGB",(1960,sum(r.height+4 for r in R))); y=0
    for r in R: O.paste(r,(0,y)); y+=r.height+4
    O.save(sys.argv[1]); print(O.size)

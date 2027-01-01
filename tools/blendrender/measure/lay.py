"""lay.py FAMILY/LIVERY MODULE OUT.png [photo..]: renders the bus from the cameras of a measuring module and lays it over the photographs: the picture, the model in its place, and the model's edges drawn on the picture."""
import importlib,json,os,subprocess,sys,tempfile,numpy as np
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); sys.path[:0]=[H,B]; from solve import solve; from families import FAMILIES
fam,mod,out=sys.argv[1:4]; M=importlib.import_module(mod); R=M.cams([int(x) for x in sys.argv[4:] if x.isdigit()]) if hasattr(M,"cams") else solve(M.O,M.GUESS,M.PH,tie=M.TIE,HW=getattr(M,"HW",1.275)); F,c,d=R[:3]; k,l=fam.rsplit("/",1); S=[int(x) if x.isdigit() else x for x in sys.argv[4:]] or sorted(M.PH); cuts=getattr(M,"CUTS",[FAMILIES[k]["metres"][0]]); sh=getattr(M,"SHIFT",0.)                    # CUTS = where the rows end, SHIFT = the nose lies so far before m = 0 of the readings
with tempfile.TemporaryDirectory() as t:
    json.dump({f"p{p}":[getattr(M,"ROW",{}).get(p,0),cuts[getattr(M,"ROW",{}).get(p,0)],[float(v)+(sh if i==0 else 0) for i,v in enumerate(c[p])],float(F[p]),*M.PH[p][:2]] for p in S},open(t+"/c.json","w"))
    import fcntl; d_=os.path.join(tempfile.gettempdir(),"sheet-slots"); os.makedirs(d_,exist_ok=True); lock=open(d_+"/0","w"); fcntl.flock(lock,fcntl.LOCK_EX)      # one job at a time on the graphics card
    r=subprocess.run(["blender","-b","-P",f"{B}/{FAMILIES[k]['script']}","--",t,"all","29","24"],env={**os.environ,"FAMILY":k,"LIVERY":l,"CAMS":t+"/c.json"},capture_output=True,text=True)
    if "Traceback" in r.stdout+r.stderr: sys.exit((r.stdout+r.stderr)[-2500:])
    T=[]
    for p in S:
        im=Image.open(t+f"/p{p}.png").convert("RGBA"); ph=Image.open(M.FILES[p]).convert("RGB").resize(im.size,Image.LANCZOS); a=np.array(im); al=a[...,3]>200; ys,xs=np.nonzero(al); x0,x1,y0,y1=max(0,xs.min()-25),min(im.width,xs.max()+25),max(0,ys.min()-25),min(im.height,ys.max()+25)
        over=ph.copy(); over.paste(im.convert("RGB"),(0,0),Image.fromarray((al*255).astype(np.uint8))); g=np.asarray(im.convert("RGB").filter(ImageFilter.GaussianBlur(1)).convert("L")).astype(float); g[~al]=-60; e=np.hypot(*np.gradient(g))>17; edge=np.array(ph).astype(float)*.80+40; edge[e]=(255,0,200)
        T.append([q.crop((x0,y0,x1,y1)) for q in (ph,over,Image.fromarray(edge.clip(0,255).astype(np.uint8)))])
    w=max(q[0].width for q in T); O=Image.new("RGB",(w,sum(3*q[0].height for q in T))); y=0
    for q in T:
        for i in q: O.paste(i,(0,y)); y+=i.height
    O.save(out); print(O.size)

"""tlay.py FAMILY/LIVERY MODULE OUT.png PHOTO[:row,row] …: a tram from the cameras of a measuring module laid over the photographs, section by section: the picture, the model in its place, the model's edges drawn on the picture. SHIFT of the module = where the nose stands in the model (half the coupling)."""
import importlib,json,os,subprocess,sys,tempfile,numpy as np,fcntl
from PIL import Image,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(H); sys.path[:0]=[H,B]; from solve import solve; from families import FAMILIES
fam,mod,out,*A=sys.argv[1:]; M=importlib.import_module(mod); F,c,d=(M.settle()[0] if hasattr(M,"settle") else solve(M.O,M.GUESS,M.PH,tie=M.TIE,HW=M.HW,fdev=getattr(M,"FDEV",.05)))[:3]; k,l=fam.rsplit("/",1); E=np.cumsum([0,*FAMILIES[k]["metres"]]); SH=getattr(M,"SHIFT",0.); S=[(int(a.split(":")[0]),[int(x) for x in a.split(":")[1].split(",")] if ":" in a else [0]) for a in A] or [(p,[0]) for p in sorted(M.PH)]
with tempfile.TemporaryDirectory() as t:
    json.dump({f"p{p}_{r}":[r,float(E[r+1]),[float(v)+(SH if i==0 else -getattr(M,"ZS",0.) if i==2 else 0) for i,v in enumerate(c[p])],float(F[p]),*M.PH[p][:2]] for p,R in S for r in R},open(t+"/c.json","w"))
    D=os.path.join(tempfile.gettempdir(),"sheet-slots"); os.makedirs(D,exist_ok=True); lock=open(D+"/0","w"); fcntl.flock(lock,fcntl.LOCK_EX)      # one job at a time on the graphics card
    r=subprocess.run(["blender","-b","-P",f"{B}/{FAMILIES[k]['script']}","--",t,"all","29","24"],env={**os.environ,"FAMILY":k,"LIVERY":l,"CAMS":t+"/c.json"},capture_output=True,text=True)
    if "Traceback" in r.stdout+r.stderr: sys.exit((r.stdout+r.stderr)[-2500:])
    T=[]
    for p,R in S:
        ph=Image.open(M.FILES[p]).convert("RGB"); im=None
        for r_ in sorted(R,key=lambda r_:-abs(E[r_]+.1-c[p][0]-SH)):                                    # the far sections first
            q=Image.open(t+f"/p{p}_{r_}.png").convert("RGBA"); im=q if im is None else Image.alpha_composite(im,q)
        ph=ph.resize(im.size,Image.LANCZOS); a=np.array(im); al=a[...,3]>200; ys,xs=np.nonzero(al); x0,x1,y0,y1=max(0,xs.min()-25),min(im.width,xs.max()+25),max(0,ys.min()-25),min(im.height,ys.max()+25)
        over=ph.copy(); over.paste(im.convert("RGB"),(0,0),Image.fromarray((al*255).astype(np.uint8))); g=np.asarray(im.convert("RGB").filter(ImageFilter.GaussianBlur(1)).convert("L")).astype(float); g[~al]=-60; e=np.hypot(*np.gradient(g))>17; edge=np.array(ph).astype(float)*.80+40; edge[e]=(255,0,200)
        T.append([q.crop((x0,y0,x1,y1)) for q in (ph,over,Image.fromarray(edge.clip(0,255).astype(np.uint8)))])
    n=len(T); w=[max(i.width for i in q) for q in T]; O=Image.new("RGB",(sum(w),max(3*q[0].height for q in T))); x=0
    for q,b in zip(T,w):
        y=0
        for i in q: O.paste(i,(x,y)); y+=i.height
        x+=b
    O.thumbnail((1950,2400)); O.save(out); print(O.size)

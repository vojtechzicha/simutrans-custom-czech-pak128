"""grid.py OUT.png WIDTH KEY x0 y0 x1 y1: a cut of a photograph (shares of its size) enlarged to WIDTH, with a grid; prints the photograph's size and (x0, y0, scale) for Cam.pic: pixel of the photograph = x0 + pixel of the cut / scale"""
import os,sys
from PIL import Image,ImageDraw,ImageFont
out,w,k,*c=sys.argv[1:]; im=Image.open(os.path.join(os.environ.get("PHOTOS","photos"),k+".jpg")).convert("RGB"); W,H=im.size; a,b,x,y=[float(v) for v in c] if c else (0,0,1,1); x0,y0=int(a*W),int(b*H); im=im.crop((x0,y0,int(x*W),int(y*H))); s=min(int(w)/im.width,1400/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); d=ImageDraw.Draw(im)
try: F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf",13)
except OSError: F=None
for i in range(0,im.width,50): d.line((i,0,i,im.height),fill=(255,255,0) if i%100==0 else (130,130,0)); i%100==0 and d.text((i+2,1),str(i),fill=(255,0,0),font=F)
for i in range(0,im.height,50): d.line((0,i,im.width,i),fill=(255,255,0) if i%100==0 else (130,130,0)); i%100==0 and d.text((2,i+1),str(i),fill=(255,0,0),font=F)
im.save(out); print(k,(W,H),(x0,y0,round(s,4)),"cut",im.size)

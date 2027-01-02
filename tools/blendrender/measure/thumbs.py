"""thumbs.py OUT.png "Commons file name" … (or category:NAME[:most]): small pictures side by side with their names, to choose the photographs to measure"""
import io,sys,time
from PIL import Image,ImageDraw,ImageFont
from photo import ask,category,get
T=[]
for a in sys.argv[2:]:
    if a.startswith("category:"): _,c,*n=a.split(":"); T+=category(c)[0][:int(n[0]) if n else 12]
    else: T.append(a)
T=T[:40]; q=ask(prop="imageinfo",iiprop="url|size",iiurlwidth=640,titles="|".join("File:"+t for t in T)); C=[]; F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf",13)
for p in sorted(q["pages"].values(),key=lambda p:p["title"]):
    i=p.get("imageinfo")
    if not i or not i[0].get("thumburl"): print("missing",p["title"]); continue
    try: im=Image.open(io.BytesIO(get(i[0]["thumburl"]))).convert("RGB")
    except Exception as e: print(p["title"],e); continue
    im.thumbnail((388,330)); c=Image.new("RGB",(392,350),(20,20,20)); c.paste(im,(0,18)); ImageDraw.Draw(c).text((2,1),p["title"][5:][:56],fill=(255,255,0),font=F); C.append(c); print(p["title"][5:],i[0]["width"],i[0]["height"]); time.sleep(.15)
O=Image.new("RGB",(1960,350*((len(C)+4)//5)))
for n,c in enumerate(C): O.paste(c,(392*(n%5),350*(n//5)))
O.save(sys.argv[1])

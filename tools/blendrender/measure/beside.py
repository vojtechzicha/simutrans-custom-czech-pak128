"""beside.py OUT.png LIST [first last]: whole trams, coupled as in the game, beside photographs, to compare the paint. A line of LIST is family/livery|KEY[@x0,y0,x1,y1]|KEY…, KEY = a picture of $PHOTOS. Door side, off side and two diagonals of the sheet at double size."""
import os,sys,yaml
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..")); D=os.environ.get("PHOTOS","photos"); F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf",15); V={3:(5.66,0),7:(-5.66,0),4:(4,2),0:(-4,-2),5:(0,2.83),1:(0,-2.83),2:(4,-2),6:(-4,2)}; MODE=os.environ.get("MODE","vehicle-tram")
def whole(k,l,c,zoom):
    y=yaml.safe_load(open(f"{R}/{MODE}/{k}/family.yaml")); vs=[v for v in y["vehicles"] if not v.get("liveries") or l in v["liveries"]]; i=Image.open(f"{R}/{MODE}/{k}/sprites/{l}@2x.png").convert("RGBA"); L=[v["fields"]["length"] for v in vs]; P=[0.]
    for a,b in zip(L,L[1:]): P.append(P[-1]+(a+b)/2)
    W=Image.new("RGBA",(1400,1000)); J=[]
    for v,p in zip(vs,P): cc=(c+4)%8 if v.get("reverse") else c; J.append((700-V[c][0]*p*2-128,500-V[c][1]*p*2-128,i.crop((cc*256,v["row"]*256,cc*256+256,v["row"]*256+256))))
    for x,y_,t in sorted(J,key=lambda q:q[1]): W.alpha_composite(t,(round(x),round(y_)))
    b=W.getchannel("A").point(lambda a:255*(a>60)).getbbox(); W=W.crop((b[0]-3,b[1]-3,b[2]+3,b[3]+3)); return W.resize((W.width*zoom,W.height*zoom),Image.NEAREST)
L=[l.strip().split("|") for l in open(sys.argv[2]) if l.strip() and l[0]!="#"]
if len(sys.argv)>4: L=L[int(sys.argv[3]):int(sys.argv[4])]
rows=[]
for f,*ph in L:
    k,l=f.rsplit("/",1); a,b,c,d=(whole(k,l,q,3 if q in(3,7) else 2) for q in (3,7,4,0)); w=max(a.width,c.width+d.width+10); g=Image.new("RGB",(w,20+a.height+b.height+max(c.height,d.height)+10),(112,124,106)); y=18
    for t in (a,b): g.paste(t,(0,y),t); y+=t.height+4
    g.paste(c,(0,y),c); g.paste(d,(c.width+10,y),d); ImageDraw.Draw(g).text((2,0),f,fill=(255,255,255),font=F); cells=[g]; room=1970-w
    for q in ph:
        n,_,cut=q.partition("@"); i=Image.open(f"{D}/{n}.jpg").convert("RGB")
        if cut: u=[float(v) for v in cut.split(",")]; i=i.crop((int(u[0]*i.width),int(u[1]*i.height),int(u[2]*i.width),int(u[3]*i.height)))
        s=min((room/len(ph)-6)/i.width,520/i.height); i=i.resize((max(1,int(i.width*s)),max(1,int(i.height*s))),Image.LANCZOS); t=Image.new("RGB",(i.width,i.height+18),(112,124,106)); t.paste(i,(0,18)); ImageDraw.Draw(t).text((2,0),n,fill=(255,255,0),font=F); cells.append(t)
    r=Image.new("RGB",(1980,max(t.height for t in cells)+6),(112,124,106)); x=0
    for t in cells: r.paste(t,(x,0)); x+=t.width+6
    rows.append(r)
O=Image.new("RGB",(1980,sum(r.height for r in rows))); y=0
for r in rows: O.paste(r,(0,y)); y+=r.height
O.save(sys.argv[1]); print(O.size)

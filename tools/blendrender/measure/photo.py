"""photo.py KEY="Commons file name" …: fetches photographs of Wikimedia Commons, at most 2560 pixels wide, as $PHOTOS/KEY.jpg (to look at and to measure; nothing of them goes into the art).
photo.py --list "Category" …: the files and subcategories of a category."""
import io,json,os,sys,time,urllib.error,urllib.parse,urllib.request
D=os.environ.get("PHOTOS","photos"); API="https://commons.wikimedia.org/w/api.php?"
def get(u):
    for _ in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"photo-lookup/1.0"}),timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(min(int(e.headers.get("retry-after") or 5),20)+1)
    sys.exit("Commons is busy")
def ask(**k): return json.loads(get(API+urllib.parse.urlencode(dict(action="query",format="json",**k))))["query"]
def category(c): r=ask(list="categorymembers",cmtitle="Category:"+c,cmlimit=500,cmtype="file|subcat")["categorymembers"]; return [x["title"][5:] for x in r if x["ns"]==6],[x["title"][9:] for x in r if x["ns"]==14]
def fetch(names,width=2560,out=None):
    """{key: title} -> the files"""
    os.makedirs(out or D,exist_ok=True); T=list(names.items()); R={}
    for i in range(0,len(T),40):
        q=ask(prop="imageinfo",iiprop="url|size",iiurlwidth=width,titles="|".join("File:"+t for _,t in T[i:i+40])); back={n["to"]:n["from"] for n in q.get("normalized",[])}; P={back.get(p["title"],p["title"])[5:]:p.get("imageinfo") for p in q["pages"].values()}
        for k,t in T[i:i+40]:
            f=P.get(t); 
            if not f: print("not on Commons:",t); continue
            b=get(f[0]["thumburl"] if f[0]["width"]>width else f[0]["url"]); R[k]=os.path.join(out or D,k+".jpg"); open(R[k],"wb").write(b); time.sleep(.3)
    return R
if __name__=="__main__":
    if sys.argv[1]=="--list":
        for c in sys.argv[2:]: f,s=category(c); print(f"== {c}: {len(f)}"); [print("  ",x) for x in f]; s and print("   subcategories:",", ".join(s)); time.sleep(.5)
    else: [print(*fetch(dict([a.split("=",1)])).values(),flush=True) for a in sys.argv[1:]]

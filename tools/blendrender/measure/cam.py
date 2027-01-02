"""The common part of the scripts that find the marks on a nose or tail from photographs of a bus whose side is known.

C=Cam(length, half width); C.pic(p, "glob of the photograph", (width, height), (x0, y0, scale) of the cut it was read from, camera (m, y, z, yaw, pitch, roll: y > 0 = the door side), focal length); then, in pixels of the cut,
wheel / edge / joint (known or free places on a side, 1 = driver's, -1 = doors), pair(p, name=(right, left, (m, y, z) guessed)), mid(p, name=(point, (m, z))), spot(p, side, name=(point, (m, z))). globals().update(C.out()) gives what solve.py and lay.py want; C.run() prints the places. The lens stands in the camera data of most pictures (focal(mm, sensor width in mm, pixels across the uncropped picture, pixels across it as read)): give it and fdev=.03."""
import glob,os
from solve import solve,report,onplane
PIC=__import__("os").environ.get("PHOTOS","photos")+"/"
def focal(mm,sensor,full,cropped,read): """focal length in pixels of the picture as read: mm on a sensor so wide, full = pixels across the whole frame, cropped = across the published picture, read = across the one measured"""; return mm/sensor*full*read/cropped
class Cam:
    def __init__(s,B,hw=1.275,fdev=.3): s.fdev=fdev; s.B,s.HW,s.O,s.G,s.PH,s.F,s.cut,s.tie=B,hw,[],{},{},{},{},[]
    def pic(s,p,pat,size,cut,cam,f): s.F[p]=sorted(glob.glob(PIC+pat))[0]; s.PH[p]=(*size,cam,f); s.cut[p]=cut
    def xy(s,p,q): x0,y0,k=s.cut[p]; return x0+q[0]/k,y0+q[1]/k
    def free(s,n,v): isinstance(n,str) and s.G.setdefault(n,v); return n
    def wheel(s,p,hub,foot,m,side,name,r=.50,track=1.20,guess=3.):
        k=name+"LR"[side<0]+".y"; s.free(m,guess); s.G.setdefault(k,side*track); s.tie.append((k,side*track)); x,y=s.xy(p,hub); s.O.append((p,x,y,m,k,r)); foot is not None and s.O.append((p,x,s.xy(p,(hub[0],foot))[1],m,k,.0))
    def edge(s,p,z,side,*Q,guess=1.): s.free(z,guess); s.O+=[(p,*s.xy(p,q),None,side,z) for q in Q]
    def joint(s,p,m,side,a,b,guess=1.): s.free(m,guess); s.O+=[(p,*s.xy(p,q),m,side,None) for q in (a,b)]
    def pair(s,p,**K):
        for k,(R,L,(m,y,z)) in K.items():
            s.G.update({k+".m":m,k+"L.y":y,k+"R.y":-y,k+".z":z}); s.O+=[(p,*s.xy(p,q),k+".m",k+w+".y",k+".z") for q,w in ((L,"L"),(R,"R")) if q]; R and L and s.tie.append((k+"L.y",k+"R.y",1))
            if not(R and L): s.tie.append((k+("L" if L else "R")+".y",y if L else -y)); s.G.pop(k+("R" if L else "L")+".y")
    def mid(s,p,**K):
        for k,(q,(m,z)) in K.items(): s.G.update({k+".m":m,k+".z":z}); s.O.append((p,*s.xy(p,q),k+".m",0,k+".z"))
    def spot(s,p,side,**K):
        for k,(q,(m,z)) in K.items(): s.G.update({k+".m":m,k+".z":z}); s.O.append((p,*s.xy(p,q),k+".m",side,k+".z"))
    def rail(s,p,side,cut,*Q,gauge=1.435):
        """the track it stands on, read on a cut of its own (x0, y0, scale): the ground and the scale across it"""
        for i,(x,y) in enumerate(Q): n=f"rail{p}{'LR'[side<0]}{i}.m"; s.G[n]=-1.; s.O.append((p,cut[0]+x/cut[2],cut[1]+y/cut[2],n,side*gauge/2,0.))
    def out(s,ties=()): s.tie=list(ties)+s.tie; return dict(FDEV=s.fdev,O=s.O,GUESS=s.G,PH=s.PH,FILES=s.F,CUTS=[float(v) for v in os.environ.get("CUT",str(s.B)).split(",")],SHIFT=0.,HW=s.HW,TIE=s.tie)
    def run(s,**planes):
        R=solve(s.O,s.G,s.PH,HW=s.HW,tie=s.tie,verbose=1,fdev=s.fdev); report(s.O,R[0],R[2],R[3],R[4]); print({k:v.round(2).tolist() for k,v in R[1].items()})
        for n,(p,side,*Q) in planes.items(): print(n,[onplane(R[1][p],R[0][p],(s.PH[p][0]/2,s.PH[p][1]/2),*s.xy(p,q),HW=s.HW,side=side) for q in Q])

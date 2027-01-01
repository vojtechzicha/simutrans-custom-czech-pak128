# ČD 847 RegioFox (PESA LINK), a 3D model of our own. Run through sheet.py, which calls
#   blender -b -P cd_847.py -- OUTDIR F [cols|all] [px per m] [samples]
# F = scale along the track (the game's vehicles are shorter than they are wide and high).
# Metres; a car has x=0 at the joint, the nose at +x and z=0 on the rail top; car 2 is car 1 turned round.
# LIVERY = najbrt2, pidsedocervena, plzenskykraj or pardubickykraj.
# MASK=1 renders the masks instead: red = passengers' glass, green = the thin line along the roof edge, blue = lamps.
# CHECK=1 renders car 1 straight from the side (side.png) and from the places of three photographs on
# Wikimedia Commons (Rakovník, RegioFox PID (02) / CZ 847 010 Nučice-1 / ČD class 847 on approach).
# Measured on the side drawing of vagonweb.cz (423 px = 44.465 m); the drawing itself is not used.
import bpy,sys,os,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import lin,noise,pchip,light_roof
MASK="MASK" in os.environ; LIV=os.environ.get("LIVERY","najbrt2")
A=sys.argv[sys.argv.index("--")+1:]; OUT=A[0]; F=float(A[1]); COLS=[int(c) for c in A[2].split(",")] if len(A)>2 and A[2]!="all" else list(range(8))
SS=float(A[3]) if len(A)>3 else 88/3; SAMPLES=int(A[4]) if len(A)>4 else 48; RES=int(28*SS/2)*2
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
NAVY=(14,44,112); SKY=(36,112,186); WHITE=(204,208,213); GLASS=(24,29,36); BLACK=(17,18,21); YEL=(226,178,40); DARK=(70,64,58); SILV=(150,152,152); TBLUE=(18,34,80)
RED=(214,40,38); PIDBLACK=(25,26,29); SKIRT=(62,63,66)
C=dict(najbrt2=dict(roof=NAVY,hood=NAVY,body=SKY,low=WHITE,skirt=NAVY,door=TBLUE,panel=(44,140,212)),
       pardubickykraj=dict(roof=NAVY,hood=NAVY,body=WHITE,low=WHITE,skirt=NAVY,door=(226,184,24),panel=(44,140,212)),
       plzenskykraj=dict(roof=(214,217,220),hood=(214,217,220),body=(22,80,172),low=(22,80,172),skirt=SKIRT,door=(238,180,28),panel=(22,80,172)),
       pidsedocervena=dict(roof=(198,201,199),hood=(206,209,207),body=(206,209,207),low=(206,209,207),skirt=(206,209,207),door=PIDBLACK,panel=(206,209,207)))[LIV]
# outline measured on the scale side drawing: the cab dome rises above the roof
PX=[0,16.6,17.0,17.4,17.85,18.35,18.86,19.39,19.71,20.03,20.44,20.86,21.08,21.29,21.45,21.58,21.66]; PZ=[3.74,3.74,3.80,3.97,4.14,4.20,4.17,3.98,3.78,3.55,3.16,2.70,2.30,1.86,1.50,1.25,.95]
ztop=lambda x: pchip(PX,PZ,x)
def zbot(x): return np.interp(x,[0,1.95,2.15,12.9,13.1,17.5,17.8,21.3,21.64],[.86,.86,.33,.33,.92,.92,.40,.38,.55])
def halfw(x):
    t=np.clip((x-17.9)/3.74,0,1); w=1.41*(1-.11*t**2.0); s=np.clip((x-20.95)/.712,0,1); return w*(1-s**3.2)**(1/3.2)
ARCZ=[1.45,1.94,2.3,2.65,2.9,3.08,3.21,3.31,4.3]; ARCX=[20.85,20.60,20.35,20.04,19.78,19.55,19.25,18.5,18.4]   # edge of the navy hood on the side
SIDE={+1:dict(up=[(.71,2.13)],lo=[(2.50,3.18),(3.55,4.97),(5.33,6.78),(7.12,8.57)],disp=(5.6,6.5,2.13,2.30)),
      -1:dict(up=[(.68,2.13)],lo=[(2.47,3.18),(3.52,4.23),(7.10,8.54)],disp=(5.1,6.25,2.34,2.70))}
HI=[(11.11,11.82),(12.16,13.60),(13.93,15.38),(15.74,17.17)]
def paint(x,y,z,ny,car):
    n=x.shape; c=np.zeros(n+(3,)); r=np.full(n,.38); k3=np.zeros(n+(3,))
    def put(m,col,ro=None):
        c[m]=lin(col)
        if ro is not None: r[m]=ro
    def rr(x0,x1,z0,z1,rad):   # rounded rectangle on the side
        dx=np.maximum(np.maximum(x0+rad-x,x-x1+rad),0); dz=np.maximum(np.maximum(z0+rad-z,z-z1+rad),0); return dx*dx+dz*dz<=rad*rad
    ay=np.abs(y); arc=pchip(ARCZ,ARCX,np.clip(z,1.45,4.3)); side=ay>.55
    c[:]=lin(C["hood"]); roofed=z>3.30; put(roofed&(x<18.5),C["roof"])
    body=(z<3.30)&(x<arc); cabin=(x<arc-.05)&(z>1.45)&(z<3.24)&(x>19.22-.5*np.clip((2.2-z)/.75,0,1)**2)
    if LIV in("najbrt2","pardubickykraj"):
        put(body&(z>1.66),C["body"]); put(body&(z<=1.66)&(z>1.45),NAVY); put(z<=1.45,C["low"])
        if LIV=="najbrt2": put((z>3.23)&(z<3.31)&(x<arc+.03),WHITE)
        else: q=(z>3.20)&(z<3.46)&(x<18.45)&side; put(q,RED); k3[q]=(0,1,0)
        put((np.abs(x-arc)<.05)&(z>1.45)&(z<3.31)&side,WHITE); put(cabin,NAVY)
        put((z<=.84)&(x>2.0)&(x<13.1),NAVY)
    elif LIV=="plzenskykraj":
        put(body|(z<=1.47)|((x>=arc)&(z<1.80)&(ay<.70)),C["body"]); put((z<=1.0)&(x<17.75),C["skirt"])
        for s in (1,-1):
            m=(np.sign(y)==s)&side&body&(z>1.02)
            for f,lo,hi,sl in ((lambda d: 3.26-2.16*np.clip((16.1-d)/3.2,0,1)**1.6,12.9,16.1,lambda d: 2.16*1.6/3.2*np.clip((16.1-d)/3.2,0,1)**.6),
                               (lambda d: 3.26-2.16*np.clip((d-1.2)/4.2,0,1)**2,1.2,5.4,lambda d: 2.16*2/4.2*np.clip((d-1.2)/4.2,0,1))):
                t=(z-f(x))/np.sqrt(1+sl(x)**2); u=(x-lo)/(hi-lo)
                for off,col,u0,u1 in ((0,(52,150,84),0,1),(.25,(236,184,40),.12,.88),(-.25,(222,226,230),.15,.8)): put(m&(np.abs(t-off)<.085)&(u>u0)&(u<u1),col)
            put(m&(z>1.26)&(z<1.60)&(x>14.5)&(x<16.9)&(noise(x,z,.10,9)>.40),WHITE)
            put(m&(z>2.42)&(z<2.66)&(x>6.1)&(x<8.5)&(noise(x,z,.08,13)>.42),WHITE); put(m&(np.abs(z-2.78-.10*np.sin((x-6.3)/2*np.pi))<.05)&(x>6.3)&(x<8.3),(236,184,40))
    else:                                                                    # PID
        put(body|(z<=1.47),C["body"])
        band=body&(z>1.79)&(z<3.26)&(x>10.72)
        red=side&(x>10.72)&(x<14.45)&(z<3.72); put(red,RED)
        put(band,PIDBLACK)
        for s in (1,-1):
            m=(np.sign(y)==s)&side&(x<8.72)
            put(m&(z>1.21)&(z<(2.21 if s==1 else 2.63)),PIDBLACK); put(m&(z>1.21)&(z<2.95)&(x<2.28)&(s==1),PIDBLACK)
            m=(np.sign(y)==s)&side
            put(m&(z>1.18)&(z<1.62)&(x>14.75)&(x<15.7)&(noise(x,z,.11,9)>.42),RED); put(m&(z>2.9)&(z<3.14)&(x>6.5)&(x<8.4)&(noise(x,z,.08,13)>.45),(40,44,60))
    for s in (1,-1):
        m=(np.sign(y)==s)&side; d=SIDE[s]
        def win(x0,x1,z0,z1):
            put(m&rr(x0-.05,x1+.05,z0-.05,z1+.05,.16),BLACK,.35); put(m&rr(x0,x1,z0,z1,.12),GLASS,.08); k3[m&rr(x0,x1,z0,z1,.12)]=(1,0,0)
            put(m&rr(x0+.06,x1-.06,z1-.30,z1-.26,.01)&(x1-x0>1),(70,76,82))
        for a,b in d["up"]: win(a,b,1.89,2.81)
        for a,b in d["lo"]: win(a,b,1.18,2.18)
        for a,b in HI: win(a,b,1.81,2.81)
        a,b,e,f=d["disp"]; put(m&rr(a,b,e,f,.04),BLACK,.2); put(m&rr(a+.1,b-.1,e+.07,f-.07,.01)&(noise(x,z,.05,5)>.5),(210,96,30))
        put(m&(x>8.78)&(x<10.54)&(z>.36)&(z<(3.22 if C['door'] in (TBLUE,PIDBLACK) else 2.98)),C['door'],.4)
        for a,b in ((9.0,9.52),(9.80,10.32)): put(m&rr(a,b,1.18,2.62,.14),GLASS,.1); k3[m&rr(a,b,1.18,2.62,.14)]=(1,0,0); put(m&rr(a+.1,b-.1,.72,1.02,.03)&(LIV=='najbrt2'),(190,196,214))
        put(m&(np.abs(x-9.66)<.025)&(z>.36)&(z<3.2),BLACK)
        put(m&(np.abs(x-9.72)<.05)&(z>1.5)&(z<1.62),(80,200,90))
        put(m&rr(18.56,19.16,2.30,3.02,.10),GLASS,.08)
        put(m&(x>19.32)&(x<arc-.17)&(z>2.08)&(z<2.90)&(x<20.06),GLASS,.08)
        if LIV in("najbrt2","pardubickykraj"):
            put(m&(z>.96)&(z<1.26)&(x>14.55)&(x<15.15),(44,128,204) if LIV=="najbrt2" else NAVY); put(m&(z>1.0)&(z<1.2)&(x>15.2)&(x<16.5)&(noise(x,z,.09,9)>.42),NAVY)
        put(m&rr(18.3,18.62,.9,1.08,.03),BLACK); put(m&(np.abs(x-8.4)<.06)&(np.abs(z-.96)<.05),(200,40,40)); put(m&(z>.52)&(z<.64)&(x>3)&(x<8.3)&(noise(x,z,.12,11)>.6),(170,180,205) if C['skirt'] in (NAVY,SKIRT) else (70,72,76))
        if car==2 and LIV in("najbrt2","pidsedocervena"): q=m&(x>14.4)&(x<18.0)&(z>3.02)&(z<3.30); put(q,YEL); k3[q]=(0,1,0)   # drawn twice its height, or it is lost at 1 px = 0.3 m
    # front
    fr=(x>18.3); mw=np.interp(z,[1.72,2.17,2.7,3.3,3.8,4.0,4.15],[.66,.80,.90,.90,.78,.62,.40])
    dome=fr&(x>18.5)&(z>1.74)
    put(dome&(ay<mw),BLACK,.3)
    put(dome&(ay<mw-.08)&(z>2.50)&(z<3.46),(58,70,82),.06); put(dome&(ay<.62)&(z>2.62)&(z<2.95),(112,124,134),.1)
    put(dome&(ay<.62)&(z>3.52)&(z<3.80),(46,30,28),.2); put(dome&(ay<.52)&(z>3.58)&(z<3.74)&(noise(y,z,.06,3)>.45),(226,120,70))
    put(dome&(np.hypot(y,(z-4.0)*2.2)<.10),(190,190,180),.1)
    panel=dome&(ay<.58)&(z>1.77)&(z<2.16); put(panel,C["panel"])
    if LIV=="pidsedocervena":
        put((panel|(fr&(x>20.3)&(z<1.47)&(ay<.58)))&(y>0),RED); put(dome&(np.abs(y-.29)<.13)&(z>1.89)&(z<2.05),(236,240,244)); put(panel&(np.abs(y+.29)<.16)&(z>1.88)&(z<2.06)&(noise(y,z,.07,3)>.4),RED)
    elif LIV=="plzenskykraj": put(panel&(ay<.40)&(z>1.84)&(z<1.95)&(noise(y,z,.05,3)>.35),(236,240,244)); put(panel&(ay<.34)&(z>2.01)&(z<2.07),(120,180,80))
    else: put(dome&(ay<.21)&(z>1.89)&(z<2.05),(236,240,244))
    put(fr&(x>20.4)&(ay<.63)&(z>1.47)&(z<1.72),(44,46,50),.3); put(fr&(x>20.4)&(np.abs(z-1.6)<.018)&(ay<.6),(120,122,126))
    lam=fr&(x>20.62+.5*np.clip(1.62-z,0,1))&(ay>.66)&(z>1.47)&(z<1.50+.36*np.clip((ay-.35)/.7,.5,1)); put(lam,(30,33,38),.1)
    col=(250,244,214) if car==1 else (226,52,44)
    for yy,cc in ((.82,(232,232,226)),(1.02,col)): put(fr&(x>20.3)&(np.hypot(ay-yy,z-1.63)<.09),cc,.1)
    k3[fr&(x>20.3)&(np.hypot(ay-.92,z-1.63)<.17)]=(0,0,1)
    put(fr&(x>21.0)&(ay<.54)&(z>.62)&(z<1.26),(12,12,13),.6)
    put(fr&(x>20.7)&(ay>.80)&(ay<1.03)&(z>.66)&(z<1.18),BLACK,.5)
    put(fr&(z<.37)&(x>20.2),YEL)
    # seams, dirt and fading
    for d in (18.5,10.75,8.6): c[(np.abs(x-d)<.018)&side]*=.45
    big=noise(x,z+y,1.1,1); fine=noise(x,z*1.0+y*1.3,.11,2); streak=noise(x,z*.07,.10,4)
    k=.90+.13*big+.07*(fine-.5); roof=np.clip((z-3.3)/.3,0,1)*(x<18.6)
    k*=1-.13*np.clip(streak-.45,0,1)*(1-roof)*(z>.3); k*=1-.30*np.clip((1.15-z)/.9,0,1)*(.5+.8*fine)
    c*=k[...,None]; dust=(roof*(.02+.10*noise(x,y,.45,7)+.07*noise(x,y*.2,.12,8)))[...,None]; c=c*(1-dust)+lin((96,104,112))*dust
    if LIV in("plzenskykraj","pidsedocervena"): light_roof(c,x,z,edge=3.28,dome=17.75,hollow=16.75)
    mud=(np.clip((.85-z)/.6,0,1)*.28*(.4+fine))[...,None]; c=c*(1-mud)+lin((84,74,64))*mud
    return (k3 if MASK else c),np.clip(r+.25*roof+.1*fine,0.03,1)
mat=bpy.data.materials.new("m"); mat.use_nodes=True; nt=mat.node_tree; bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
a=nt.nodes.new("ShaderNodeAttribute"); a.attribute_name="Col"; nt.links.new(a.outputs["Color"],bs.inputs["Base Color"])
if MASK:
    em=nt.nodes.new("ShaderNodeEmission"); nt.links.new(a.outputs["Color"],em.inputs["Color"]); nt.links.new(em.outputs[0],next(n for n in nt.nodes if n.type=="OUTPUT_MATERIAL").inputs["Surface"])
b=nt.nodes.new("ShaderNodeAttribute"); b.attribute_name="Ro"; nt.links.new(b.outputs["Fac"],bs.inputs["Roughness"]); bs.inputs["Specular IOR Level"].default_value=.35
root=bpy.data.objects.new("root",None); sc.collection.objects.link(root)
def mesh(name,V,Q,C,R,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],Q.tolist()); me.update()
    at=me.attributes.new("Col","FLOAT_COLOR","POINT"); at.data.foreach_set("color",np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
    at=me.attributes.new("Ro","FLOAT","POINT"); at.data.foreach_set("value",np.asarray(R,np.float32))
    me.polygons.foreach_set("use_smooth",[smooth]*len(me.polygons)); me.materials.append(mat)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); o.parent=root; return o
def body(car):
    x=np.r_[np.arange(.27,20.4,.028),np.arange(20.4,21.5,.014),21.66-.16*np.linspace(1,0,26)**2]; zt=ztop(x); zb=zbot(x); w=halfw(x)
    nose=np.clip((x-17.5)/2,0,1); hc=np.minimum(.72+.5*nose,(zt-zb)*.8); zs=zt-hc; p=2/(2.7-.3*nose)
    ns,nc=90,70; t=np.linspace(0,1,ns)[None]; th=np.linspace(0,np.pi/2,nc)[None]
    zA=zb[:,None]+(zs-zb)[:,None]*t; tum=1-.035*np.clip((zA-1.3)/1.9,0,1)**2-.03*np.clip((.9-zA)/.6,0,1)**2; yA=w[:,None]*tum
    w2=yA[:,-1:]; yB=w2*np.cos(th)**p[:,None]; zB=zs[:,None]+hc[:,None]*np.sin(th)**p[:,None]
    yh=np.c_[yA,yB[:,1:]]; zh=np.c_[zA,zB[:,1:]]; Y=np.c_[-yh,yh[:,-2::-1]]; Z=np.c_[zh,zh[:,-2::-1]]; X=np.repeat(x[:,None],Y.shape[1],1)
    C,R=paint(X,Y,Z,None,car); nx,nv=X.shape; i=np.arange(nx*nv).reshape(nx,nv); Q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    return mesh("body",np.c_[X.ravel(),Y.ravel(),Z.ravel()],Q,C.reshape(-1,3),R.ravel())
def prim(kind,c,s,col,ro=.6,axis=None,bev=0):
    if kind=="box": bpy.ops.mesh.primitive_cube_add(size=1,location=c)
    else: bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=28,location=c,rotation={None:(0,0,0),"x":(0,math.pi/2,0),"y":(math.pi/2,0,0)}[axis])
    o=bpy.context.object; o.scale=s if axis is None else ((s[2],s[1],s[0]) if axis=="x" else s); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if bev: m=o.modifiers.new("b","BEVEL"); m.width=bev; m.segments=2; bpy.ops.object.modifier_apply(modifier="b")
    me=o.data; n=len(me.vertices); P=np.zeros(n*3); me.vertices.foreach_get("co",P); P=P.reshape(-1,3); g=.8+.4*noise(P[:,0]+P[:,2],P[:,1],.3,21)
    at=me.attributes.new("Col","FLOAT_COLOR","POINT"); at.data.foreach_set("color",np.c_[lin(equipment(col))*g[:,None]*(not MASK),np.ones(n)].astype(np.float32).ravel())
    at=me.attributes.new("Ro","FLOAT","POINT"); at.data.foreach_set("value",np.full(n,ro,np.float32)); me.materials.clear(); me.materials.append(mat); o.parent=root; return o
RB=(28,50,104); RD=(22,36,74)
def equipment(c):
    """the roof equipment is drawn in the navy of Najbrt; the grey and aluminium ones of the others"""
    if LIV not in("pidsedocervena","plzenskykraj") or c[2]<c[0]+12: return c
    g=sum(c)/3; return (min(190,g*(2.7 if g>40 else 1.5)),)*3 if LIV=="plzenskykraj" else (g*.9+8,)*3
def details(car):
    prim("box",(.13,0,2.2),(.30,2.56,2.7),(52,54,57),.9)
    for k in range(3): prim("box",(.05+.09*k,0,2.22),(.035,2.68,2.84),(70,72,75),.9)
    # cooling and exhaust block, tanks and fans behind the cab
    prim("box",(13.7,0,3.80),(4.1,1.9,.34),RB,.5,bev=.06); prim("box",(13.2,0,4.02),(2.5,1.5,.20),RD,.5,bev=.05)
    for X in (12.4,13.2,14.0): prim("cyl",(X,0,4.13),(.66,.66,.06),(22,26,42),.6); prim("cyl",(X,0,4.165),(.2,.2,.04),(90,96,110),.5)
    for X in (14.9,15.45): prim("box",(X,0,4.0),(.3,1.5,.1),(24,28,46),.6)
    for Y in (-.62,.62): prim("cyl",(16.25,Y,3.92),(1.0,.36,.36),RB,.35,axis="x")
    for Y in (-.75,-.25,.25,.75): prim("box",(13.7,Y,3.975),(3.9,.04,.02),(20,26,54),.6)
    prim("cyl",(11.15,.45,3.95),(.16,.16,.42),SILV,.35); prim("cyl",(11.0,.1,4.02),(.13,.13,.8),SILV,.35,axis="y"); prim("cyl",(11.15,-.35,3.9),(.16,.16,.36),SILV,.35)
    for X in (5.5,1.85) if car==1 else (8.3,5.6,1.9):
        prim("cyl",(X,-.2,3.90),(.16,.16,.36),(32,40,70),.6); prim("cyl",(X,-.2,4.10),(.50,.50,.07),(28,34,58),.6)
    for Y in (.15,.55): prim("cyl",(3.0,Y,3.92),(.95,.32,.32),RB,.35,axis="x")
    prim("box",(4.3,.3,3.82),(.5,.5,.16),RB,.5,bev=.03); prim("box",(7.3,-.3,3.80),(.7,.6,.12),RB,.5,bev=.03)
    for X in np.arange(1.2,11,1.4): prim("box",(X,0,3.745),(.03,1.9,.006),(24,38,92),.6)
    # running gear
    def bogie(X,wb,half=False):
        for s in (-1,1):
            for d in ((wb/2,) if half else (-wb/2,wb/2)):
                prim("cyl",(X+d,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(X+d,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y")
            prim("box",(X+(wb/4+.12 if half else 0),s*1.03,.56),(wb/2+.25 if half else wb+.5,.16,.20),DARK,.8,bev=.04); prim("box",(X+(.18 if half else 0),s*1.06,.70),(.35 if half else .7,.2,.30),(54,50,46),.8,bev=.04)
            for d in ((.45,) if half else (-.45,.45)): prim("cyl",(X+d,s*1.06,.78),(.22,.22,.34),(78,74,68),.6)
            prim("box",(X+(.13 if half else 0),s*1.1,.30),(.25 if half else .5,.1,.16),(40,37,34),.8)
        prim("box",(X+(wb/4 if half else 0),0,.55),(wb/2 if half else wb,1.7,.3),(24,22,21),.9)
    bogie(0,2.9,True); bogie(15.3,2.4)
    prim("box",(11.0,0,.9),(21,2.3,.5),(20,20,21),.9); prim("box",(7.5,0,.42),(10.4,2.4,.26),(28,28,30),.9)
    prim("box",(18.6,0,.42),(.9,1.5,.25),(36,34,32),.8)
    # coupler
    prim("box",(21.75,0,.95),(.5,.22,.2),(70,70,70),.5); prim("box",(22.02,0,.95),(.26,.40,.38),(120,120,118),.4,bev=.05); prim("cyl",(22.17,.08,.95),(.2,.2,.06),(40,40,40),.5,axis="x"); prim("box",(21.95,0,1.17),(.3,.34,.07),(214,178,60),.5)
def clear():
    for o in list(root.children): bpy.data.objects.remove(o,do_unlink=True)
# ---- ground (shadow only), light, camera
if not MASK: bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.12)); bpy.context.object.is_shadow_catcher=True
def sun(travel,e,ang,shadow=True,col=(1,1,1)):
    from mathutils import Vector
    l=bpy.data.lights.new("s","SUN"); l.energy=e; l.angle=ang; l.color=col; l.use_shadow=shadow; o=bpy.data.objects.new("s",l); o.rotation_euler=Vector(travel).to_track_quat("-Z","Y").to_euler(); sc.collection.objects.link(o)
sun((-3.3,-.7,-4),2.5,.05,True,(1,.97,.91)); sun((-.75,1.5,-.55),1.15,.6,False,(.93,.96,1))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.84,.90,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.52
cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; cam.ortho_scale=RES/SS; co=bpy.data.objects.new("c",cam); co.location=(0,-100*math.cos(math.radians(30)),50); co.rotation_euler=(math.radians(60),0,0); cam.clip_end=400; sc.collection.objects.link(co); sc.camera=co
sc.render.engine="CYCLES"; p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="METAL"; p.get_devices()
for d in p.devices: d.use=d.type=="METAL"
sc.cycles.device="GPU"; sc.cycles.samples=SAMPLES; sc.cycles.use_denoising=False; sc.cycles.max_bounces=3
sc.render.resolution_x=sc.render.resolution_y=RES; sc.render.film_transparent=True; sc.view_settings.view_transform="Raw" if MASK else "Standard"
sc.render.image_settings.file_format="PNG"; sc.render.image_settings.color_mode="RGBA"; sc.render.image_settings.color_depth="16"
if "CHECK" in os.environ:
    clear(); body(1); details(1); root.scale=(1,1,1); from mathutils import Vector
    sc.render.resolution_x,sc.render.resolution_y=1400,700
    co.location=(18.5,-60,2.1); co.rotation_euler=(math.radians(90),0,0); cam.ortho_scale=9; sc.render.filepath=OUT+"/side.png"; bpy.ops.render.render(write_still=True)
    cam.type="PERSP"; cam.lens=50
    for nm,loc,tgt,lens in (("p12",(28.5,-9.5,1.7),(18.6,0,2.1),44),("p4",(27,-11.5,2.9),(19.0,0,2.3),52),("p15",(52,31,19),(14,0,2.0),92)):
        co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); cam.lens=lens; sc.render.filepath=f"{OUT}/{nm}.png"; bpy.ops.render.render(write_still=True)
    sys.exit()
STEP=[(-4,-2),(0,-2.828),(4,-2),(5.657,0),(4,2),(0,2.828),(-4,2),(-5.657,0)]
for car in (1,2):
    clear(); body(car); details(car)
    for c in COLS:
        dx,dy=STEP[c]; an=math.atan2(-2*dy,dx)+(math.pi if car==2 else 0)
        root.rotation_euler=(0,0,an); root.scale=(F,1,1); L=22.2; root.location=(-math.cos(an)*F*L/2,-math.sin(an)*F*L/2,0)   # the car's middle at the picture's middle
        sc.render.filepath=f"{OUT}/c{car}_{c}.png"; bpy.ops.render.render(write_still=True)

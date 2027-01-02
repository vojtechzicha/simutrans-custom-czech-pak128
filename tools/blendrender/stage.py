"""What every Blender model of a vehicle shares: the scale, light and camera of the new style, materials, running gear
and the render loop. Import it in the model's script (`from stage import *`); sheet.py runs that script in Blender:

    blender -b -P <model>.py -- OUTDIR [cols|all] [px per m] [samples]

FAMILY and LIVERY in the environment = what is drawn, ROWS = only these sheet rows, MASK=1 renders
the masks (red = passengers' glass, green = a thin line kept in full colour, blue = lamps, blue and red = tail lamps of a car with lamps at both ends), CHECK=1 the views that check the shape.

A model is in metres: x along the vehicle with the front at +x, y to its left, z up from the rail top. It ends in
`run(cars, check)`, cars = [(make, metres, turned)], one per sheet row: `make()` builds the car, x = 0 at its rear end;
`turned` = the car travels with its +x end at the back (the rear half of a unit)."""
import bpy,sys,os,math,numpy as np
from mathutils import Vector
from kit import lin,noise,squeeze

MASK="MASK" in os.environ; LIV=os.environ.get("LIVERY",""); FAM=os.environ.get("FAMILY",""); ROWS=[int(r) for r in os.environ.get("ROWS","").split(",") if r]
A=sys.argv[sys.argv.index("--")+1:]; OUT=A[0]; COLS=[int(c) for c in A[1].split(",")] if len(A)>1 and A[1]!="all" else list(range(8))
SS=float(A[2]) if len(A)>2 else 88/3; SAMPLES=int(A[3]) if len(A)>3 else 48; RES=int(28*SS/2)*2
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene

# ---- materials: one for all, colour and roughness sit on the points
mat=bpy.data.materials.new("m"); mat.use_nodes=True; nt=mat.node_tree; bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
a=nt.nodes.new("ShaderNodeAttribute"); a.attribute_name="Col"; nt.links.new(a.outputs["Color"],bs.inputs["Base Color"])
if MASK:
    em=nt.nodes.new("ShaderNodeEmission"); nt.links.new(a.outputs["Color"],em.inputs["Color"]); nt.links.new(em.outputs[0],next(n for n in nt.nodes if n.type=="OUTPUT_MATERIAL").inputs["Surface"])
b=nt.nodes.new("ShaderNodeAttribute"); b.attribute_name="Ro"; nt.links.new(b.outputs["Fac"],bs.inputs["Roughness"]); bs.inputs["Specular IOR Level"].default_value=.35
root=bpy.data.objects.new("root",None); sc.collection.objects.link(root)
def mesh(name,V,Q,C,R,smooth=True):
    me=bpy.data.meshes.new(name); n=len(Q); me.vertices.add(len(V)); me.vertices.foreach_set("co",np.asarray(V,np.float32).ravel())
    me.loops.add(n*4); me.loops.foreach_set("vertex_index",np.asarray(Q,np.int32).ravel()); me.polygons.add(n); me.polygons.foreach_set("loop_start",np.arange(0,n*4,4,dtype=np.int32)); me.update(calc_edges=True)
    at=me.attributes.new("Col","FLOAT_COLOR","POINT"); at.data.foreach_set("color",np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
    at=me.attributes.new("Ro","FLOAT","POINT"); at.data.foreach_set("value",np.asarray(R,np.float32))
    me.polygons.foreach_set("use_smooth",[smooth]*len(me.polygons)); me.materials.append(mat)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); o.parent=root; return o

def skin(name,X,Y,Z,C,R):
    """a body from a grid of points (stations along x, points round the section), colours and roughness alike"""
    nx,nv=X.shape; i=np.arange(nx*nv).reshape(nx,nv); Q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    return mesh(name,np.c_[X.ravel(),Y.ravel(),Z.ravel()],Q,C.reshape(-1,3),R.ravel())

recolour=[lambda c:c]      # a livery may change the colours of the small parts: recolour[0]=function

def prim(kind,c,s,col,ro=.6,axis=None,bev=0):
    """a box (centre, size) or a cylinder: size (diameter, diameter, height), lying along "y" as it is, along "x" (length, d, d)"""
    if kind=="box": bpy.ops.mesh.primitive_cube_add(size=1,location=c)
    else: bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=1,vertices=28,location=c,rotation={None:(0,0,0),"x":(0,math.pi/2,0),"y":(math.pi/2,0,0)}[axis])
    o=bpy.context.object; o.scale=s if axis is None else ((s[2],s[1],s[0]) if axis=="x" else s); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if bev: m=o.modifiers.new("b","BEVEL"); m.width=bev; m.segments=2; bpy.ops.object.modifier_apply(modifier="b")
    me=o.data; n=len(me.vertices); P=np.zeros(n*3); me.vertices.foreach_get("co",P); P=P.reshape(-1,3); g=.8+.4*noise(P[:,0]+P[:,2],P[:,1],.3,21)
    at=me.attributes.new("Col","FLOAT_COLOR","POINT"); at.data.foreach_set("color",np.c_[lin(recolour[0](col))*g[:,None]*(not MASK),np.ones(n)].astype(np.float32).ravel())
    at=me.attributes.new("Ro","FLOAT","POINT"); at.data.foreach_set("value",np.full(n,ro,np.float32)); me.materials.clear(); me.materials.append(mat); o.parent=root; return o
DARK=(70,64,58)
def bogie(X,wb,half=False):
    """a two-axle bogie, centre X, wheelbase wb; half = the front half of one shared by two cars (Jakobs) at the car's end"""
    for s in (-1,1):
        for d in ((wb/2,) if half else (-wb/2,wb/2)):
            prim("cyl",(X+d,s*.76,.425),(.85,.85,.13),(104,97,90),.5,axis="y"); prim("cyl",(X+d,s*.98,.43),(.34,.34,.26),(92,86,80),.6,axis="y")
        prim("box",(X+(wb/4+.12 if half else 0),s*1.03,.56),(wb/2+.25 if half else wb+.5,.16,.20),DARK,.8,bev=.04); prim("box",(X+(.18 if half else 0),s*1.06,.70),(.35 if half else .7,.2,.30),(54,50,46),.8,bev=.04)
        for d in ((.45,) if half else (-.45,.45)): prim("cyl",(X+d,s*1.06,.78),(.22,.22,.34),(78,74,68),.6)
        prim("box",(X+(.13 if half else 0),s*1.1,.30),(.25 if half else .5,.1,.16),(40,37,34),.8)
    prim("box",(X+(wb/4 if half else 0),0,.55),(wb/2 if half else wb,1.7,.3),(24,22,21),.9)

# ---- ground (shadow only), light and camera: the same for every vehicle, so that they match in one train
if not MASK: bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.12)); bpy.context.object.is_shadow_catcher=True
def sun(travel,e,ang,shadow=True,col=(1,1,1)):
    l=bpy.data.lights.new("s","SUN"); l.energy=e; l.angle=ang; l.color=col; l.use_shadow=shadow; o=bpy.data.objects.new("s",l); o.rotation_euler=Vector(travel).to_track_quat("-Z","Y").to_euler(); sc.collection.objects.link(o)
sun((-3.3,-.7,-4),2.5,.05,True,(1,.97,.91)); sun((-.75,1.5,-.55),1.15,.6,False,(.93,.96,1))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.84,.90,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.52
cam=bpy.data.cameras.new("c"); cam.type="ORTHO"; cam.ortho_scale=RES/SS; co=bpy.data.objects.new("c",cam); co.location=(0,-100*math.cos(math.radians(30)),50); co.rotation_euler=(math.radians(60),0,0); cam.clip_end=400; sc.collection.objects.link(co); sc.camera=co
sc.render.engine="CYCLES"; p=bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type="METAL"; p.get_devices()
for d in p.devices: d.use=d.type=="METAL"
sc.cycles.device="GPU"; sc.cycles.samples=SAMPLES; sc.cycles.use_denoising=False; sc.cycles.max_bounces=3
sc.render.resolution_x=sc.render.resolution_y=RES; sc.render.film_transparent=True; sc.view_settings.view_transform="Raw" if MASK else "Standard"
sc.render.image_settings.file_format="PNG"; sc.render.image_settings.color_mode="RGBA"; sc.render.image_settings.color_depth="16"; sc.render.image_settings.compression=0; sc.render.use_persistent_data=True

STEP=[(-4,-2),(0,-2.828),(4,-2),(5.657,0),(4,2),(0,2.828),(-4,2),(-5.657,0)]
def clear():
    for o in list(root.children): bpy.data.objects.remove(o,do_unlink=True)

def run(cars,check=None):
    """check = dict(side=(x, z, width) of a straight side view in metres, photos=[(name, camera, target, lens)])"""
    if "CAMS" in os.environ:                                                # the cameras solved by measure/solve.py: {name: [row, metres from the front to this row's end, [m, side, z, yaw, pitch, roll], f, width, height]}
        import json; from mathutils import Matrix; last=None; cam.type="PERSP"; cam.sensor_fit="HORIZONTAL"; cam.sensor_width=36
        for name,(r,b_,c,f,W,H) in json.load(open(os.environ["CAMS"])).items():
            if r!=last: clear(); cars[r][0](); root.scale=(1,1,1); root.rotation_euler=(0,0,0); root.location=(0,0,0); last=r
            cy,cp,cr=(math.cos(q) for q in c[3:6]); sy,sp,sr=(math.sin(q) for q in c[3:6])
            R=np.array([[cr,0,sr],[0,1,0],[-sr,0,cr]])@np.array([[1,0,0],[0,cp,sp],[0,-sp,cp]])@np.array([[cy,sy,0],[-sy,cy,0],[0,0,1]])*np.array([-1,-1,1]); k=min(1,1600/W)      # m runs backwards in the scene, and left is +y
            co.matrix_world=Matrix([[R[0][i],R[2][i],-R[1][i],(b_-c[0],-c[1],c[2])[i]] for i in range(3)]+[[0,0,0,1]]); cam.lens=f/W*36; sc.render.resolution_x,sc.render.resolution_y=int(W*k),int(H*k); sc.render.filepath=f"{OUT}/{name}.png"; bpy.ops.render.render(write_still=True)
        return
    if "CHECK" in os.environ:
        cars[0][0](); root.scale=(1,1,1); sc.render.resolution_x,sc.render.resolution_y=1400,700
        def shot(name): sc.render.filepath=f"{OUT}/{name}.png"; bpy.ops.render.render(write_still=True)
        x,z,w=check["side"]; co.location=(x,-60,z); co.rotation_euler=(math.radians(90),0,0); cam.ortho_scale=w; shot("side")
        cam.type="PERSP"
        for name,loc,target,lens in check.get("photos",()):
            co.location=loc; co.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); cam.lens=lens; shot(name)
        return
    if "ORTHO" in os.environ:                                               # every row straight from side a (the left one, its front at the left), side b and from above, 70 pixels a metre (measure/rect.py)
        for n,(make,metres,turned) in enumerate(cars):
            if ROWS and n not in ROWS: continue
            clear(); make(); root.scale=(1,1,1); root.rotation_euler=(0,0,0); root.location=(0,0,0); cam.ortho_scale=28
            for name,loc,rot,h in (("a",(metres-13.6,60,2.3),(90,0,180),5),("b",(13.6,-60,2.3),(90,0,0),5),("t",(metres-13.6,0,60),(0,0,180),3.6)):
                sc.render.resolution_x,sc.render.resolution_y=1960,int(h*70); co.location=loc; co.rotation_euler=[math.radians(v) for v in rot]; sc.render.filepath=f"{OUT}/o{n}_{name}.png"; bpy.ops.render.render(write_still=True)
        return
    for n,(make,metres,turned) in enumerate(cars,1):
        if ROWS and n-1 not in ROWS: continue
        clear(); make(); F=float(os.environ.get("SQUEEZE",0)) or squeeze(metres); n_=min(RES,int((metres+9)*SS/2)*2); sc.render.resolution_x=sc.render.resolution_y=n_; cam.ortho_scale=n_/SS      # a short car needs a smaller picture
        for c in COLS:
            dx,dy=STEP[c]; an=math.atan2(-2*dy,dx)+(math.pi if turned else 0)
            root.rotation_euler=(0,0,an); root.scale=(F,1,1); root.location=(-math.cos(an)*F*metres/2,-math.sin(an)*F*metres/2,0)   # the car's middle at the picture's middle
            sc.render.filepath=f"{OUT}/c{n}_{c}.png"; bpy.ops.render.render(write_still=True)

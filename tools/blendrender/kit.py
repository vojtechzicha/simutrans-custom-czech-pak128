"""What the Blender models share. Plain numpy, no bpy."""
import numpy as np

# ---- the scale of every train (owner, January 2027: all match the 847)
PPM=11/3                                  # pixels at normal zoom for a metre across and up
def length(metres):
    """`length` of a vehicle in the yaml: a section of the 847 is 22.2 m and 11 long, a 24.5 m coach 12, a 26.4 m one 13"""
    return round(metres*11/22.2)
def squeeze(metres):
    """how much shorter than wide and high it is drawn, so that it fills exactly its `length`"""
    return round(length(metres)*4*2**.5/(metres*PPM),5)

# ---- paint, shared so that all trains of a livery match. Darker than the RAL values: the light brightens it.
NAVY=(14,44,112); SKY=(36,112,186); WHITE=(204,208,213); TBLUE=(18,34,80); PANEL=(44,140,212)   # Najbrt 2: roof and stripe, window band, lower body, doors, front panel
RED=(214,40,38); PK_DOOR=(226,184,24)                                                              # Pardubicky kraj: NAVY and WHITE with these
PL_BLUE=(22,80,172); PL_WHITE=(214,217,220); PL_DOOR=(238,180,28); SKIRT=(62,63,66)                # Plzensky kraj
PID_GREY=(206,209,207); PID_ROOF=(198,201,199); PIDBLACK=(25,26,29)                                # PID since 2021, with RED
GLASS=(24,29,36); BLACK=(17,18,21); YEL=(226,178,40); SILV=(150,152,152)                          # every train

def lin(c): c=np.asarray(c,float)/255; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)

def noise(x,y,s,seed):
    r=np.random.default_rng(seed).random((257,257)); X=(x/s+500)%256; Y=(y/s+500)%256; i=X.astype(int); j=Y.astype(int); fx=X-i; fy=Y-j; fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy)
    return (r[i,j]*(1-fx)+r[i+1,j]*fx)*(1-fy)+(r[i,j+1]*(1-fx)+r[i+1,j+1]*fx)*fy
def pchip(xs,ys,x):
    xs=np.array(xs,float); ys=np.array(ys,float); h=np.diff(xs); d=np.diff(ys)/h; m=np.zeros(len(xs))
    for k in range(1,len(xs)-1):
        if d[k-1]*d[k]>0: w1=2*h[k]+h[k-1]; w2=h[k]+2*h[k-1]; m[k]=(w1+w2)/(w1/d[k-1]+w2/d[k])
    m[0]=d[0]; m[-1]=d[-1]; i=np.clip(np.searchsorted(xs,x)-1,0,len(h)-1); t=(x-xs[i])/h[i]
    return (2*t**3-3*t**2+1)*ys[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*ys[i+1]+(t**3-t**2)*h[i]*m[i+1]

def light_roof(c,x,z,edge,dome,hollow):
    """Use it for every livery with a white or light grey roof. Colours c (linear) of the points x, z are changed in place.

    Gloss shows the shape of dark paint, light paint is near white everywhere: on navy the cab dome of the RegioFox was
    25 % lighter than the roof behind it, on white 7 %, which is nothing at the size of the game. So the roof behind a dome
    is greyer, as on a real train, and darkest in the hollow where the soot of the exhaust collects (owner, January 2027:
    "looked really good"). Strengthening light and shadow in the finished picture was tried: it only bleached the white.
    edge = height of the roof edge, dome = where the dome starts to rise above the roof, hollow = its foot (m)."""
    t=np.clip((dome-x)/.85,0,1); t=t*t*(3-2*t)
    c*=(1-np.clip((z-edge)/.22,0,1)*(.30*t+.20*np.exp(-((x-hollow)/.45)**2)))[...,None]

"""13T and 14T along their sides. The front section is known from skoda14_side.py (the scale is its wheelbase); "Škoda 13T u Masné" (2816 px, left side) and "Škoda 14T 9150 s nátěrem PID" (3998 px, door side) give the rest: the two hanging sections are equally long, all bellows .76 m wide.
skoda13.py, one slanting picture with everything free, came out 15 % too long in front: never trust the length from one slanting picture."""
from symline import solve
A=lambda x:(x/1.254+249)*2816/1920; R=lambda x:1408+x/1.5391
fix=dict(k=1.355,s1=2.58,w1b=3.87,w2a=4.0,w2b=5.28,j1a=5.68,j1b=6.44)
L=dict(k=A(505),s1=A(619),w1b=A(797),w2a=A(808),w2b=A(930),j1a=R(133),j1b=R(240),j2a=R(905),j2b=R(970),j3a=R(1250),j3b=R(1300),j4a=R(1620),j4b=R(1655),e=R(1835))
D=dict(k=1018,j1a=592,j1b=545,j2a=304,j2b=277,j3a=184,j3b=170,j4a=79,j4b=70)
G=dict(j2a=12.5,j2b=13.3,j3a=16.8,j3b=17.6,j4a=23.6,j4b=24.4,e=29.9)
ex=lambda P:[(P["j2a"]-P["j1b"])-(P["j4a"]-P["j3b"])]+[P[f"j{i}b"]-P[f"j{i}a"]-.76 for i in(2,3,4)]
h=solve({"13T":L},G,ex,fix); print("  13T: windows of the hanging sections",[h("13T",R(x)) for x in (300,508,703,873,1330,1600)],"middle",[h("13T",R(x)) for x in (1008,1117,1224)])
h=solve({"13T":L,"14T":D},G,ex,fix); g=lambda x:h("14T",x)
for n,(a,b) in dict(door1=(1012,905),door2=(517,440),door3=(365,307),door4=(163,133),door5=(104,82),door6=(32,18),red1=(905,722),red2=(437,360),red3=(133,104),red4=(42,20)).items(): print("  14T",n,g(a),g(b))

"""The doors of the 14T along its side ("Škoda 14T 9150 s nátěrem PID", 3998 px), by the bellows of skoda13.py with the two hanging sections made equally long (joints 7.2, 14.0, 18.6, 25.4 m). Pixels of the cut (859, 1197, 1.0377), read at the lower edge of the black band."""
from line import fit
P=[("k",2.10,1018),("j1a",6.80,592),("j1b",7.60,545),("j2a",13.60,304),("j2b",14.40,277),("j3a",18.20,184),("j3b",19.00,170),("j4a",25.00,79),("j4b",25.80,70),("end",30.10,18)]
h=fit(P,name="14T, bellows:")
for n,(a,b) in dict(door1=(1012,905),door2=(517,440),door3=(365,307),door4=(163,133),door5=(104,82),door6=(32,18),red1=(905,722),red2=(437,360),red3=(133,104),red4=(42,20)).items(): print(n,round(float(h(a)),2),round(float(h(b)),2))
for n,x in dict(handle2=476,handle3=332,handle4=147,handle5=93).items(): print(n,round(float(h(x)),2))

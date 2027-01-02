"""The doors of the 15T: "Praha, Radlice, Radlická, 15T III" (9201, the front section from its door side), with the places of symline.py.
The two doors of a section stand 3.1 m apart (4.74 and 7.84 m; 13.55 and 16.68 m), the last of the front section ends 2.45 m before the joint; the middle section is the same from either end, so its doors are at 14.15 and 17.25 m, 2.43 m from the joints too."""
from line import fit
h=fit([("k",1.00,1152),("c1b",3.34,778),("c2a",9.65,152),("j1a",10.61,66)],name="15T front section, door side:")
for n,(a,b) in dict(cab_door=(1032,905),pillar=(905,858),door1=(690,518),door2=(350,225)).items(): print(n,round(float(h(a)),2),round(float(h(b)),2))
h=fit([("j1b",11.44,485),("c2b",12.28,441),("c3a",19.11,232),("j2a",19.98,210)],name="15T middle section, \"Praha, Radlice, Radlická, 15T\":")
for n,(a,b) in dict(door3=(412,364),door4=(305,268)).items(): print(n,round(float(h(a)),2),round(float(h(b)),2))

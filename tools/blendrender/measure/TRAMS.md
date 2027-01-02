# How the trams were measured

Since 2 January 2027 (owner: "have you put the same level of detail to trams? if not, could you check?"). All trams were first drawn in one go on 1 January,
from photographs looked at; now every body is solved from photographs like the buses, and every paint is held beside a photograph of that town's own tram.

| Body | Script | Measured in | Photographs (Wikimedia Commons) | Not seen |
| --- | --- | --- | --- | --- |
| EVO1, EVO1/o | `evo.py` | `evo1.py` | "EVO 1 Olomouc", "Olomouc, EVO 1 č. 214 and EVO 1o č. 121", "… č. 215 - Selfie Made King by MrDheo"; Most: "Station Most tram 2024 2", "Most tram 2024 2" | the roof from above |
| EVO2 | `evo.py` | `evo2.py` | "Litvínov tram EVO2", "Most tram 2022 3"; rear "Horní Hanychov, výstupní zastávka, EVO2" (Liberec); roof "Nové sady 2026-05-27"; Brno "EVO2 1822, Brno, Náměstí Míru 02", "Brno, EVO 2 č. 1825", "Brno tram 2022 09"; Plzeň "EVO2 v Plzni 20190910", "EVO2-PMDP" | the rear in the towns' own paints |
| Vario LF2/2 IN | `evo.py` | `lf22in.py` | "Plzeň, tramvaj VarioLF2 2 IN (02)", "Vario LF (2-2) In 366 Plzeň" | the roof from above |
| Vario LF, LFR, LF plus, LF plus/o | `vario.py` | `variolf.py` | "Ostrava (8522078608)", "Olomouc, Vario LF+O č. 108 and 107", "Most, nádraží, tram 314 - Vario LF odjíždí", "VarioLFplus v Plzni 20191212 191137450" | |
| Vario LF2, LF2 plus, LF3, LF3/2 | `vario.py` | `variolf23.py`, `ostrava_wave.py` | "Ostrava, Vario LF2R.S č. 1402", "Vario LF3.E 1602", "Ostrava, Vario LF3.E č. 1601", "Vario LF32.E 1652", "Ostrava, Vario LF3" (1401) | the LF2 in blue and yellow: drawn like the LF3 |
| T3, T3SUCS, T3R.P, T3R.PV, T3R.EV, T3G, T3P, T3M | `t3.py` | `tatra3.py` | "Historická Tatra T3 752 v Ostravě - pohled zleva", "Historická Tatra T3SUCS 987 v Ostravě", "Ostrava, Tatra T3R.P č. 949", "Ostrava, Tatra T3R.P 1008+991 from top" | the T3P (the picture Commons calls so shows 1560, a T3R.EV in its own paint); the T3R.EV in today's paint is 1531 on "Brno, tramvaj T3R.EV" pictures; Liberec after 22, 31, 47, 48 and 67, roof green over a white band, single-arm pantographs |
| T3R with the angular face | `t3.py` | `t3r_face.py` | "Tatra T3R na Veveří", "Tatra T3R, -1663+1664, DP Brno (42138844334)" and "(42856611291)" | |
| K3R-N | `t3.py` | `k3rn.py` | "Tatra K3R-N 1753, Brno, Komenského náměstí", "Brno, Tatra K3R-N č. 1753" | the door side close |
| T3R.PLF, T3R.SLF | `t3.py` | (body of the T3) | "Hradčanská, Tatra T3R.PLF z Letné", "TT Anděl - Hlubočepy, Na Knížecí, Tatra T3R.PFL", "Liberec tram 2022 7" and "3", "Pilsen tram 2024 5" | the low middle was compared by eye, not measured |
| T1, T2, T2R | `t1.py` | (by eye) | "Muzeum MHD, Tatra T1 5001", "Střešovice, Tatra T1 - 5001, zezadu", "Muzeum MHD, Tatra T2 6002" and "- zezadu", "Praha, Tatra T2R č. 6003" | the angle of the T2's slanting doors is the T3's |
| KT8D5R.N1 and its sisters | `kt8.py` | `kt8d5.py` | "Ostrava, Tatra KT8D5R.N1 č. 1504" and "1500", "KT8D5R.N2P 293, 289 Plzeň", "Tatra KT8D5N 1735, Brno, Bystrcká", "DPP Tatra KT8D5R.N2P at Výtoň" | |
| T6A5 | `kt8.py` | `t6a5.py` | "Tatra T6A5 na Moraváku", "Ostrava, Tatra T6A5 1111", "1130+1129", "č. 1108" | the rear close |
| LTM 10.08, 03T (Astra, Anitra), 05T | `astra.py` | `ltm_astra.py` | "Ostrava, Škoda 03T2 Astra č. 1203" and "1207", "Brno, Mendlovo náměstí, Škoda 03T č. 1805", "Astra 308 Bolevec", "Prototyp Škoda 05T" | the 05T only on one small picture; the driver's side of the Astra |
| T2001, 01 Trio | `astra.py` | `trio.py` | "Inekon 01 Trio - 1" and "- back" | Ostrava's in blue and yellow (the one found wears an advert) |
| 13T, 14T | `lowfloor.py` | `skoda14_side.py`, `porsche_line.py` (`skoda13.py` only for the nose) | "2011-06-11-praha-by-RalfR-087", "Škoda 13T u Masné", "Škoda 14T 9150 s nátěrem PID", "Brno tram 1901 on 2025-10-28" | the 14T in its first paint from the door side |
| 39T, 40T, 45T | `lowfloor.py` | `smart39.py`, `skoda40.py`, `smartline.py` | "20230422 Skoda 39T DPO Vystaviste - U hradu 01", "Ostrava, Škoda 39T ForCity Smart č. 1752" and "1753", "40T 385 Plzeň", "40T 398 Plzeň", "Škoda 45T v Brně na zastávce Osová", "Škoda 45T 1761, Brno, Západní brána 02" | |
| 15T, 15T4 | `lowfloor.py` | `skoda15.py`, `skoda15_doors.py`, `symline.py` | "DPP 9205, Jindřišská, 2019 (01)", "Škoda 15T na Palmovce", "Praha, Radlice, Radlická, 15T III" and "15T" | the 15T4 in its own paint |
| 52T | `lowfloor.py` | `skoda52.py`, `symline.py` | "Narodní Třída - Škoda 52T", "Škoda 52T, Hlubočepy", "Praha, Smíchov, Dvorecký most, tramvaj Škoda 52T" | |
| Tango NF2 | `lowfloor.py` | `tango.py`, `smartline.py` | "Ostrava, Stadler Tango NF2 č. 1704", "1708", "1724" | the rear |
| Horse cars, Ringhoffer, Křižík, Trabuko, funicular | `historic.py`, `funicular.py` | (by eye) | named in the scripts | **Křižík's cars and the Trabuko: no photograph**; the closed horse car of Brno (only the open no. 6 is preserved); all lengths of the historic cars are estimated |

What the check found on 2 January 2027:

- **Every T3 and every Vario narrows towards its ends**, from the inner edge of the end doors on by 17 cm a metre (10 degrees): the face is only some 1.8 to 2.0 m wide and the end doors stand at an angle ("Ostrava, Tatra T3R.P 1008+991 from top"). `taper` in `tram.py`.
- **The scale along the car is loose on a long lens**: heights fit, doors seem to fit, everything is 4 % off. Set it with a published length between two things seen: the bogies, a module, the whole car. A car that is the same from either end must come out so.
- On a curve the sections don't stand in one line: fit every section by itself (`line.py`).
- The rails before a tram give the ground and the scale across (`Cam.rail`, 1.435 m).
- **The same holds for every type with a cab in front of its first door**: the KT8D5 and T6A5 have a flat face 1.7 m wide between two walls that slant by 22 degrees, the ForCity Smarts and the Tango one only 1.3 m wide.
- **Never take a length from one slanting picture.** The 13T came out 15 % too long in front from one, until a view from the side showed its wheels. What sets the length: a wheelbase, a published bogie spacing, two joints, or a tram that is the same from either end (`symline.py`).
- **The lens stands in the camera data** (`extmetadata` of Commons, `focal()` in `cam.py`). Without it a solution can fit to 1 px and still be a third off.
- Bellows are .75 to .9 m wide (`gap`), twice what was drawn.
- What had been wrong: the last window row of the T6A5 (six windows, not seven) and its ochre line, the doors of EVO1, EVO2, 15T and 52T (up to 1 m), the joints of 45T (.55 m) and 52T (1 m), the door beside the rear cab of the LF3/2, the wave of Ostrava's blue and yellow Varios, the belt of the Plzeň Astra, the paint of the 45T, the noses of most.

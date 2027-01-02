# How the trams were measured

Since 2 January 2027 (owner: "have you put the same level of detail to trams? if not, could you check?"). All trams were first drawn in one go on 1 January,
from photographs looked at; now every body is solved from photographs like the buses, and every paint is held beside a photograph of that town's own tram.

| Body | Script | Measured in | Photographs (Wikimedia Commons) | Not seen |
| --- | --- | --- | --- | --- |
| EVO1, EVO1/o | `evo.py` | `evo1.py` | "EVO 1 Olomouc", "Olomouc, EVO 1 č. 214 and EVO 1o č. 121", "… č. 215 - Selfie Made King by MrDheo"; Most: "Station Most tram 2024 2", "Most tram 2024 2" | the roof from above |
| EVO2 | `evo.py` | `evo2.py` | "Litvínov tram EVO2", "Most tram 2022 3"; rear "Horní Hanychov, výstupní zastávka, EVO2" (Liberec); roof "Nové sady 2026-05-27"; Brno "EVO2 1822, Brno, Náměstí Míru 02", "Brno, EVO 2 č. 1825", "Brno tram 2022 09"; Plzeň "EVO2 v Plzni 20190910", "EVO2-PMDP" | the rear in the towns' own paints |
| Vario LF2/2 IN | `evo.py` | `lf22in.py` | "Plzeň, tramvaj VarioLF2 2 IN (02)", "Vario LF (2-2) In 366 Plzeň" | the roof from above |
| Vario LF, LFR, LF plus, LF plus/o | `vario.py` | `variolf.py` | "Ostrava (8522078608)", "Olomouc, Vario LF+O č. 108 and 107", "Most, nádraží, tram 314 - Vario LF odjíždí", "VarioLFplus v Plzni 20191212 191137450" | |
| Vario LF2, LF2 plus, LF3, LF3/2 | `vario.py` | `variolf23.py` | "Ostrava, Vario LF2R.S č. 1402", "Vario LF3.E 1602", "Ostrava, Vario LF3.E č. 1601", "Vario LF32.E 1652" | the driver's side of the LF2 and LF3 in blue and yellow |

What the check found on 2 January 2027:

- **Every T3 and every Vario narrows towards its ends**, from the inner edge of the end doors on by 17 cm a metre (10 degrees): the face is only some 1.8 to 2.0 m wide and the end doors stand at an angle ("Ostrava, Tatra T3R.P 1008+991 from top"). `taper` in `tram.py`.
- **The scale along the car is loose on a long lens**: heights fit, doors seem to fit, everything is 4 % off. Set it with a published length between two things seen: the bogies, a module, the whole car. A car that is the same from either end must come out so.
- On a curve the sections don't stand in one line: fit every section by itself (`line.py`).
- The rails before a tram give the ground and the scale across (`Cam.rail`, 1.435 m).

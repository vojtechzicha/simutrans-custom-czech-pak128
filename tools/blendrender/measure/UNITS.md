# How the units, railcars and locomotives were checked

On 2 January 2027, after the coaches (owner: "continue with EMUs/DMUs and the last locos"). Every unit, railcar and locomotive drawn on 1 January was rendered
straight from both sides and from the front, and held beside photographs: windows, doors, heights, paint, class, lettering, number plates. All photographs are
from Wikimedia Commons unless said; their names stand at the head of each script.

## The method

1. `rect.py --model FAMILY/LIVERY` gives the straight views; `sheet.py … --check DIR` the front.
2. A side that shows both halves of a two-ended vehicle is solved by its symmetry: `symw.py` (places only).
3. A whole camera: `symcam.py`. `Cam.solve` takes fixed points (wheels on the rail, buffers) and pairs that mirror each other; `solve_named` lets any coordinate be a
   name ("zt", "-w") that is solved along with the camera: one height shared by both ends, one half width shared by both edges of a face. `where(x, y, lateral)` then
   reads any place to a few centimetres. Examples: `loco_708.py` (to one pixel), `loco_743.py`, `loco_740.py`, `loco_380.py`.
4. What holds the solution: the wheelbase and the distance of the bogies, which Czech locomotives carry on the frame ("2,40 m", "6,70 m"); the points on the centre
   line of a face. What lets it slip: one lens for two photographs that is not known (a phone has 26 mm = 1442 px at 1920 x 1440: give it as `f`), a
   negative half width (a mirrored solution: fix it), a far corner that is bevelled.
5. **Never read heights with the scale of the lengths** unless the picture is square to the side: a side seen 30 degrees off is 15 % too tall that way (794, 708).

## What was found

- **Drawings mislead.** Side drawings had the doors of the 380 0.5 m too far back and its ribs slanting the wrong way, the upper half of the 242 15 cm too low,
  the window rows of several units up to half a window off. The maker's type drawing of the 113 was right.
- **Every small lettering of the first version was noise.** Now `marks.py` sets real words: `text`, `fit` (a word into a box), `upright`, `iccc` (PKP Intercity's logo). Letters
  that no photograph makes readable stay strokes; no text is invented. A number stands only where a photograph or the notes give it, else the class.
- **Shunters with a cab between hoods** (708, 714, 743.2, 740) have their doors on slanted corners, diagonally opposite: both sides look alike, each turned round.

| Vehicles | What had been wrong | Not seen |
| --- | --- | --- |
| 809 to 816, 010 to 012, KŽC, GWTR, AŽD, Gepard | lettering, class signs, plates | |
| RegioNova 814, 814.2, 814.5, Zvolen rebuilds 813 | foot, skirts, window height, face, Plzeň's arcs, Ostravice, GW Train's paint of April 2026; the 913.2's windows | 814.139 in PID colours only on bmhd.cz |
| 842, 843, 854 and trailers, 851 | which side has the odd window, ČD at the left end of each side | |
| Regio-Shuttle 840, 841, 650 | lettering and sweeps of the town and kraj wraps | the far sides of several wraps; Velké Meziříčí, Žďár, Havlíčkův Brod, Vysočina |
| LINT 832, 846, 648; 628, 845; Desiro 642; GTW 848; RegioSprinter 818, 654; DB 612; 830, 831; M 131.1 | window rows, doors and seams of the Desiro solved anew, no cut-outs in the GTW's foot, white band and 1st class of the 612, the disc of the RegioSprinter; the M 131.1 had a window beside its left door that 1228, 1280 and 132x lack | the 648 of Leo Express without its logo; Arriva's 845.118; trilex with green foot |
| 847, 844 | lettering only, the shape had been measured | |
| Panter, CityElefant, Pendolino, FLIRT, Desiro ML, Elf, InterRegio, Impuls, Sirius | window rows and doors solved on photographs, lettering, class | 471.025 in red, 471.018 "25 let PID", the 550's wine name, Sirius' left side, the InterRegio's other end |
| metro 81-71M, M1 | displays, the winged M, the Emirates train's palms, tower, camel and jeep | the line along the Emirates train's roof can't be read |
| Vectron 193, 384, 5370 | ZSSK's emblem and "DRŽÍME SLOVENSKO V POHYBE", "MORZE AŻ DO CZECH", the seven cities of 193 428, "We connect people and places", faces with name, logo, number | the small line of the Adriatic Express |
| 242, 380 | see above; Najbrt 1.2 of the 242 (white up to the middle of the door), roof grilles of the 380 | 380.017 wears Kometa Brno, no sheet yet |
| 162, 163, 362, 371, 361.1 | RegioJet's letters over the whole porthole side, a black ČD on the belt paints, "Pepin"; the 371.005 is raspberry red with the yellow line inside the cream (it was light red, the line above the cream) | |
| 151, 111, 113, 210, Taurus, TRAXX, EP09, EU07, ER20, 749, 750, 751, 754 | lettering and plates; no belt across the cab of the 113.001 and the blue and red 210; ČD on the frame of 113.001 | |
| 714 | everything: cab 4.30 to 6.95 m with slanted door corners, tall louvred leaves, lamps in boxes of their own, both faces of the Cyklohráček | |
| 743.2, 704, 794, 799, 703, 740, 708, 730 | the whole body: each rebuilt on one or two photographs; the 799's roof is a visor longer at the top, the 730's cab stood 0.6 m too far forward and has an exhaust box on either side | 704 in Najbrt 1.2, 799 in Najbrt 2 (painted like the 704), the left side of the 730 |

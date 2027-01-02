# How the coaches were measured

Since 2 January 2027 (owner: "yes, start with coaches", after the trams). The coaches had been drawn on 1 January, about half of them with windows measured on
photographs; roofs, aprons, doors, logos, signs and many whole types still came from the old pixel drawings. Now every type is held beside a photograph.

**The method** is simpler than for a bus, because the side of a coach is flat: a photograph is straightened from four places of the body and laid above the straight
view of the model, both 70 px a metre with a metre grid.

1. `rect.py --model FAMILY[/LIVERY]` renders every row straight from both sides and from above (`ORTHO` in `stage.py`, some seconds a coach).
2. `coach_photos.py` holds the readings: two cuts of the photograph with a pixel grid, in them the corners of the body or the edges of a door with their metres.
3. `rect.py OUT.png KEY …` puts photograph and model together. Look at everything: windows, doors, roof, apron, class, lettering, signs, colours.
4. The far half of a slanting photograph is stretched by a wrong corner. Equal windows settle it: `warp` in `rect.py` (`eq`, `sym`) finds the last distortion from places that
   must lie at equal distances or mirror each other. Two photographs from either end check each other (the sleeper of ÖBB).
5. One place measured for one operator serves the others: the same bodies run for ČD, ÖBB, RegioJet, ZSSK, MÁV, Leo Express.

| Coaches | Photographs (Wikimedia Commons unless said) | What had been wrong | Not seen |
| --- | --- | --- | --- |
| ČD Ampz 143, 146, Bmz 241, 245 | named in `coach_photos.py` (`ampz_a`, `bmz241`, `bmz245`) | boxes with fans on the roof that don't exist; the ribs, the grille, the logo's place | the Bmz 241's left end |
| ČD WRmz 815, WLABmz 826 | `wrmz`, `wlz`, `wlz2` in `coach_photos.py` | windows and doors of both sides | |
| ČD Bmz 226, 232, 234, 235, 229, 224, ABmz 346, Amz 138 | "Bmz 232 ČD 2019 00", "Bmz229Usti", "ČD Bmz 226 61 54 21-91 514-6", "CD Bmz 51 81 21-70 539-7 A-CD Brno hl n" | the grid by up to 15 cm, frosted lavatory windows (they are clear and open at the top), roof boxes, folding doors that are narrow swing doors | 224, 235, Amz 138 and ABmz 346 from outside: drawn on the same measured body |
| ČD Bdmz 223, Bdmpz 227, Bhmpz 228 | none found | | **all three from the drawings only** |
| ČD WRmz 817 | "A CD WRmz with EC 274 Metropolitan, Nové Zámky - Bratislava", "Nové Zámky train station 04"; the dining side on ÖBB's sister "61 81 88-90 203-4 Bg1" | everything: doors, windows, the sign of 1.3 m, a line of text that is not there | the dining side in ČD's paint |
| ČD Bcmz 834, WLABmee 823 | "Vůz Bcmz", "Hlavak-vuz WLABmee" | windows, doors, two units on the roof | the other side of both |
| ČD Bdmpee 233, ARmpee 829, 832, Bbdgmee 236 | "Czech Raildays 2013, Bdmpee233 ČD (02)", "20260628 CZ-ČD 61 54 85-71 102-7 ARmpee829 ČeBu 01", pictures on cd.cz, "Kolín, vlak Jan Jesenius, vůz Bbdgmee (01)" | windows, class, signs, units on the roof, the half-high kitchen windows and the words of the white bistro car | the other side of the ARmpee |
| ČD Honecker coaches, Y types, Studénka coaches, Sysel | "Masarykovo nádraží, vůz Bdmtee (01)", "Bdmtee267 20-82 002-7", "Bdmtee263 Brno hlavní nádraží", "ČD Aee 140 61 54 19-70 013-8", "ČD Apee 139 61 54 10-70 009-5", "Bpee237Usti", "Bee272AUsti", "Vrsovice-vuz Beer", "Brno (091)", "ČD Class AB coach 1", "CD-vuz BDs", "Praha-Radotín, vůz BDs", "2018-02-09 (344) Frankenfels - Südböhmen", "Czech Raildays 2015, ABpee347 ČD (04)", "14-06-04-olomouc-RalfR-43", "Bfhpvee295 na Smíchově", "Brno, Královo Pole, železniční stanice, vůz 80-30 002 (02)" | roofs, folding doors, logos, signs; the Sysel's cab 1.5 m further back | Bd 264, the other side of the BDs 449, the ends of the Bdtee 276, the Bdt 279's roof |
| ČD Görlitz double-deckers, 13Ev | "Kolín, patrový vůz Bdmteeo", "ČD Bdmteeo296 50 54 26-18 110-1", "750 716 80-72 003 CZ-CD Ostrava banske nadrazi VOK", "86-72 003 750 719 CZ-CD Ostrava" | windows of both decks, rings, hatches, the blue of the 13Ev | |
| ČD railjet, InterJet, ComfortJet, ÖBB railjet | "L01 957 Bf Eger, Interjet-Wagenzug, Endwagen", "Rail Business Days 2022, Interjet 01", "ČD ComfortJet coach, Děčín hl.n" | InterJet had no name, the display stood in the blue, the grille in the roof was missing; the windows were right | the Bbmpz 897 |
| ZSSK | "ZSSK Bdghmeer 61 56 28-70 028-3", "Budapest-Nyugati SK-ZSSK Bpeer 61 56 29-70 007-6", "ZSSK Aeer 61 56 19-70 044-1", "ZSSK Bmpz 61 56 22-70 006-5", "ZSSK WLABmee 62 56 71-90 005-2" | roof boxes, every other window of the Bpeer fixed, "1 plus", bicycle, family sign, the light foot of the doors | the other sides |
| MÁV | "H-START Bmz 61 55 21-91 001-3", "Budapest-Déli H-START Bpmz 61 55 20-91 412-3", "H-START WLABmz 61 55 71-91 104-4 Split", "Budapest-Keleti H-START Bcmz 61 55 50-91 100-7" | the whole swoosh (straight wedges instead of curves), the blue ends of the roof, the beds on the night cars, the ribbed roof | Bbdpmz and WRRmz; the sleeper 71-91.0 (the one photographed is the 71-91.1) |
| ÖBB InterCity, Nightjet | "ÖBB Bmpz 29-91 135, abgestellt im Bahnhof Lienz", "Nightjet Bmz 21-91 115-5", "ÖBB Bmz 21-91 177", "A-ÖBB 73 81 59-91 102-8 Bcmz Leoben", "ÖBB (BTEX) Bvcmbz 59-90 019", "ÖBB WLABmz 72-90 004", "Nightjet WLABmz 72-90 036-7", "Schlafwagen D-ÖBB 61 80 72-90 040-9", "OEBB WLABmz173-1 61 80 72-90 035-9" | the Bmpz has nine wide windows, not ten; the pairs of the sleeper stand 3.9 m apart, not 3.4; no class, no lettering, ventilators that don't exist | the other side of the Bvcmbz |
| ÖBB CityShuttle, Wiesel | "2018-01-04 (307) ÖBB 50 81 21-73 071-9", "2017-09-28 (493) ÖBB 50 81 26-33 507-6", "2018-03-01 (420) ÖBB 50 81 26-33 229-7" | windows by .2 m, lettering, blue strips of the 2nd class, louvres, one side wears ÖBB instead of the weasel | the cab cars were compared by eye |
| RegioJet | "RegioJet, vagon 01", "vagon 02", "vagon, profil", "Regiojet Astra Bmpz 013 Praha Smichov 01" and "02", "RJ SBB Am 1", "Brno-Židenice 30 Nov 2019 a", "Ostrava station 2026 2" | the yellow reaches .12 m higher up the roof, no boxes on it, dark ends with yellow corners, lettering and class twice too big | the ex-DB cars with narrow windows (Bm100, Ap100, Ap200), the couchettes' sides |
| Leo Express | "20260724 Leo Express Intercity 1 Wagen Avmmz 106.1", "… Bpmmbz 285.3", "… Liegewagen Bvcmz 248.5", "20260501 LeoExpress Talgo VI Bratislava-Petržalka 1" to "4" | logo, grilles, ribbed roof; the Talgo's windows are 1.55 m wide, not 1.2, its doors stand at the end of the car | the Talgo's 1st class and bistro car |
| European Sleeper | "European Sleeper w Euro Express Bvcmz 248.3 118-9" and "232-1", "56 80 50-71 118-9" in the new paint (bahnbilder.de 1444474), "Rotterdam CS 2025 06", "20240722 … Schlafwagen 61 81 70 70 004-0 WLABee D-TRAIN 2", "20260407 Frankreich Paris Nord European Sleeper … 61805071109-1" | rounded roof ends, wider windows that slide, the cream bands run over the doors, the corridor side of the steel sleeper; the ribbon, crescent, stars and words of Euro-Express' new paint, which the old drawing had as two straight lines | the other side of the new paint and the 202 with the silver roof; the compartment side of the steel sleeper; the Am |
| alex | "Praha hlavní nádraží, Alex (01)", "Alex in Feldmoching - 2025-12 - p01" and "p04", "Alex nach Prag auf Bahnstrecke Schwandorf–Furth i W" | logo (two boxes), the blue | the ABvmz close, the lavatory side |
| PKP Intercity | "170A, Bydgoszcz Główna", "308A, Świnoujście, 2017-07-01", "Koper-Capodistria PL-PKPIC Bmnouz 61 55 21-70 185-3", "Gestrande trein in Wien Süßenbrunn 2026", "2024-12-26 PKP IC WRmnouz", "305Ad-Chopin" (square from the side) | class line twice too thick, logo half the size, lower edge of the roof, the sleeper's windows, sashes and door | the kitchen side of the restaurant cars |
| KŽC | "RD 250817 stanice Mšeno, vůz KŽC 20-41 322" and "82-40 334", "Bmx 765 KŽC Olomouc 2019-03-26 01" and "05", "Rudná u Prahy, Bix 035" | doors, sliding windows, yellow lettering; on the Bmx windows and doors by up to 1 m, its wine red | RBDs and A |

What the check found:

- **Roofs were invented.** Most air-conditioned coaches have nothing on the roof but ribs; the boxes with two fans had come from the old pixel drawings. The roof is what the game shows most.
- **Lettering was drawn about twice too large and class numbers too**, and often in the wrong place; on many coaches it was missing.
- **Lavatory windows are dark like the others** and open at the top; only some old ones are milky.
- Doors: plug doors reach down to .58 m and take the colour of the body below the sill with them, folding and swing doors end above the steps.
- **Count the windows from both ends.** On a photograph from one end the last one merges with the door: the couchette 248 was first counted with ten, two photographs of its sisters showed eleven.
- **Trust equal distances more than corners.** With four corners alone the middle of a coach can be 1 m off.

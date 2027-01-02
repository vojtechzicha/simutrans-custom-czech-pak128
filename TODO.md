# TODO

Open work only. What ships is listed in [`README.md`](README.md); livery colours
are in [`liveries.md`](liveries.md). Last checked 2026-10-20, trains 2027-01-01.

## Art still borrowed or shared

Sheets that show another type's drawing. Other identical sheets in the repo are
deliberate: the same body under another package or operator (DPP / Praha, DPMP /
Kolín NovoCiti), the RegioPanter 440 / 640 / 640.1, 840 / 841, T3G / T3P,
T3R.PV / T3R.EV. Their
`family.yaml` comments say so.


## Still in the old style

Everything will become a 3D model in the style of the ČD 847 (`CLAUDE.md`, "Trains and trams: the new style"); the order is
the owner's. Later the other vehicles, stations and buildings follow.

- [x] ČD **847** RegioFox, all four liveries (1 January 2027).
- [x] ČD **844** RegioShark, all three liveries (1 January 2027).
- [x] Every diesel unit and railcar of every operator, 46 families (1 January 2027; table in `CLAUDE.md`).
- [x] Every electric and battery unit, 29 families, and the Prague metro (1 January 2027).
- [x] Every locomotive, 44 families, and every coach and control car, 38 families (1 January 2027).
- [x] Every tram, 68 families (1 January 2027); all measured again on photographs on 2 January 2027, `tools/blendrender/measure/TRAMS.md`.
- [x] Everything above drawn again a third larger, 470 sheets (1 January 2027, the owner: "committing to larger scale").
- [ ] Platforms for the longer trains, in the owner's save: 101 metro and 14 railway platforms done, 31 metro platforms and many at railway stations can only
  grow with new track. The owner rebuilds Vyškov, Hradec Králové hl. n., Staré Město and Masarykovo nádraží.
- [x] Every bus and trolleybus, city, regional and coaches, 649 families (1 January 2027, the owner: "Finish all buses").
- [ ] Buses, photographs wanted: the last column of `tools/blendrender/measure/BUSES.md` (the Jetliner C, the tails of the Futura, Interlink, Tourliner and
  Ekova, Ostrava's own 21Tr), and the NSG of Chomutov, the NS of Karviná and Krnov.
- [x] The two cars of the Petřín funicular (1 January 2027): no rail vehicle is left in the old style.
- [ ] Trams, better sources wanted: photographs of Křižík's cars and the Trabuko, lengths of the historic cars, a side view of
  the 15T, 45T and 52T, the door side of a turquoise Vario LF and LF3 (do they carry the "!!!" too?).
- [ ] Historic liveries of locomotives and coaches that the set doesn't have yet: left out on purpose in January 2027 (the owner: only
  liveries in use today, for now). Also left out: the wraps of PKP EU44 that could not be shown to be in use.

## Missing types and liveries

- [ ] Havířovsko III (kraj contract, Transdev Slezsko): 4 hydrogen SOR NSF 12 + 9
  CNG buses in the red ODIS scheme from 12/2027 on the Havířov – Ostrava lines.
  They go into `VZ-ODIS-bus` once the CNG type is known.
- [ ] ODIS Českotěšínsko II: check the final fleet after 13 Dec 2026 (the tender
  estimated about 38 buses; `VZ-ODIS-bus` has the red SOR ICNG 12,3 / 10,5 and
  Crossway LE LINE 12M NP 2025 already).


## Re-check against new photos

- [ ] DPMHK **32Tr**: no photo of the left side yet (checked 2026-10-20; the right
  side and the 33Tr's both sides match the drawing).
- [ ] GW Train Regio: further IDESKA repaints of the Šumava RS1s, 841 278 (TRD
  silver, at Hranice since April 2026, due for IDESKA), and whether 841 275 has the
  IDESKA decals yet (the drawing of `oranzovozelena` shows them).

## Build limitations

- [ ] No `bidirectional=1` support in this Simutrans build: single-ended
  modelling of bidirectional trams (Most EVO2) and push-pull trains.

## Left out on purpose

Not open work; listed so nobody adds them by accident.

- Advertising and promo wraps on any vehicle, except the standing Fashion Arena
  livery of Prague line 238.
- Pardubický kraj: the subcontract stand-ins in other operators' paint (Wrocław and
  brown SOR CN, Alto Adige and ICOM Crossways). CAR-TOUR's two Setra S 415 LE on
  BusLine KHK line 611109 are the white `bilapk` object, which names CAR-TOUR.
- PID regional: the Vehixel vans (Lutan, Martin Uher) and the trikolóra Rošero First
  (ČSAD Benešov) are registered but were not seen in service in October 2026.
- ČD diesel units: delivery-state schemes of second-hand RS1s (NEB, BWEGT, OSB,
  BSB), the retro 854.021 / 1969 854.225 museum schemes, and ČD 812 (sold to AŽD
  in 2026).
- ČD electric units: the 1997–2006 471 "ledovec" scheme (left service 2024), kraj
  decals on the Najbrt 2 640.2 / 650.2, and the withdrawn 451/452, 460/560 and 470.
- Arriva: the Škoda 26Ev (from December 2028) and the Plzeň BEMU (from 2030,
  no design published).
- Narrow-gauge trains (Gepard Express at Jindřichův Hradec, Osoblaha): pak128.cs
  has no narrow-gauge track.

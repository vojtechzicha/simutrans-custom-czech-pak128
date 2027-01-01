# simutrans-custom-czech-pak128

A custom Czech addon set for [Simutrans (Extended)](https://www.simutrans.com/) pak128.
Ships Czech rail, bus, tram, trolleybus and metro vehicles in real-world 2026
liveries, plus rail stations, rail signals and city industries.

A new generation of the art began in January 2027: 3D models rendered in Blender, in a
soft, photo-like style inspired by OpenTTD's CZTR set, and sharp when zoomed in. Trains
go first, the ČD 847 RegioFox was the first of them; the rest of the set will follow.
The older sheets match the pak128.CS art conventions (see
[How the art is made](#how-the-art-is-made)).

The addon prefix `VZ-` is used on every shipped `.pak` so the set never collides with
the upstream pak being shadowed. Where a VZ set replaces upstream vehicles, the
upstream paks are uninstalled and savegames are migrated by object name.

> **Status:** everything listed below is on `main` and builds into one pak per
> operator and transport mode. What is still open is tracked in [`TODO.md`](TODO.md).

## What's in the set

### České dráhy (`VZ-CeskeDrahy-rail.pak`)

Every ČD locomotive, unit and loco-hauled coach type in service in September 2026,
in every regular livery (no advertising wraps or one-off specials), plus the older
locomotive types a savegame still runs.

| Family | Liveries |
| --- | --- |
| ČD řada 111 ("Tyristorka", shunting electric) | Najbrt 2, Najbrt 1.2 |
| ČD řada 113 ("Žehlička", Tábor–Bechyně) | oranžovo-krémová, zeleno-krémová |
| ČD řada 151 ("Krysa") | Najbrt 1.2 |
| ČD řada 162 ("Peršing") | Najbrt 2, Najbrt 1.2, zeleno-krémová |
| ČD řada 163 ("Peršing") | Najbrt 2, Najbrt 1.2, zeleno-žlutá |
| ČD řada 193 (Siemens Vectron MS) | ČD Vectron, ČD Vectron RS Lease |
| ČD řada 210 ("Jezevec") | Najbrt 2, modro-krémová, červeno-žlutá |
| ČD řada 242 ("Plecháč") | červeno-krémová |
| ČD řada 362 ("Eso", incl. the 362.2 rebuilds) | Najbrt 2, Najbrt 1.2, modro-krémová |
| ČD řada 371 ("Bastard") | Najbrt 2, Najbrt 1.2, červeno-žlutá |
| ČD řada 380 (Škoda 109E) | ČD 109E, Najbrt 2 |
| ČD řada 384 (Siemens Vectron MS 230) | ČD 230 km/h |
| ČD řada 440 (RegioPanter, 3 kV; renumbered 640.1 in 2021–22) | Najbrt 1.2, Najbrt 2 |
| ČD řada 471 (CityElefant) + 071 + 971 | CityElefant bílo-modro-červená, PID šedo-červená, Najbrt 1, Najbrt 2, ledovec, 20 let PID, 25 let PID, ODIS červená, ROP Moravskoslezsko |
| ČD řada 530 / 550 (Moravia, owned by Jihomoravský kraj) | Jihomoravský kraj |
| ČD řada 640, 640.1 (RegioPanter) | Najbrt 1.2, Najbrt 2; 640.1 also Pardubický kraj |
| ČD řada 640.2 (RegioPanter) | Najbrt 2, PID šedo-červená |
| ČD řada 642 (Siemens Desiro Classic) | DÚK zeleno-bílá |
| ČD řada 650 (RegioPanter) | Najbrt 1.2, Najbrt 2 |
| ČD řada 650.2 (RegioPanter) | Najbrt 2, Plzeňský kraj, ODIS červená |
| ČD řada 660.0, 660.1 (InterPanter) | Najbrt 2 |
| ČD řada 680 (Pendolino) | stříbrno-tyrkysová (Kotas) |
| ČD řada 690.0 / 690.2 (battery RegioPanter) | ČD zeleno-modro-bílá |
| ČD řada 704 (ČKD T 238.0 shunter) | červeno-krémová, Najbrt 2, Najbrt 1.2 |
| ČD řada 714 ("Velká krava") | červeno-modrá, Najbrt 2, Najbrt 1.2 |
| ČD řada 743.2 (CZ LOKO EffiShunter 1000M) | Najbrt 2 |
| ČD řada 750 ("Brejlovec") | zeleno-šedá, Najbrt 1.2 |
| ČD řada 750.7 ("Brejlovec", CZ LOKO rebuild) | Najbrt 2, Najbrt 1.2 |
| ČD řada 754 ("Brejlovec") | Najbrt 2, Najbrt 1.2, Najbrt 1, červeno-žlutá, modro-krémová |
| ČD řada 794 (CZ LOKO shunter) | Najbrt 2 |
| ČD řada 799 ("Adéla" depot shunter) | oranžovo-modrá, Najbrt 2 |
| ČD řada 809 ("Šukafon") | Najbrt 1, Najbrt 2, červeno-krémová, červeno-žlutá, ČD 1994, ČSD krémovo-červená, oranžový polep |
| ČD řada 810 ("Šukafon") + 010 trailer | Najbrt 1, Najbrt 2, červeno-krémová; 810 also in Pardubický kraj and PID červeno-modro-bílá, ČD 1994, ČSD krémovo-červená, červeno-žlutá, Znojmo - Retz, višňová, oranžový polep |
| ČD řada 811 (RegioMouse) + 012 trailer | Najbrt 2, Moravskoslezský kraj |
| ČD řada 814.0 (RegioNova) | žluto-zelená, Najbrt 2, Plzeňský kraj, Pardubický kraj, Kraj Vysočina, PID šedo-červená, ROP Moravskoslezsko, polepy Loutky Chrudim a Hereret |
| ČD řada 814.2 (RegioNova Trio) | žluto-zelená, Najbrt 2, PID šedo-červená |
| ČD řada 840 (Stadler RegioSpider) | Najbrt 1, Liberecký kraj |
| ČD řada 841 (Stadler RegioSpider) | Najbrt 1, twelve wraps of Kraj Vysočina and its towns, ODEG |
| ČD řada 841.2 (Stadler RegioSpider) | DÚK zeleno-bílá, HzL krémovo-červená, Pardubický kraj, PID šedo-červená, Najbrt 2, světle šedá |
| ČD řada 841.3 (Stadler RegioSpider) | PID šedo-červená, Liberecký kraj |
| ČD řada 842 ("Kvatro") + 054 / 954 trailers | Najbrt 1, Najbrt 2, červeno-krémová; trailers Najbrt 2, červeno-krémová |
| ČD řada 843 ("Rakev") + 043 / 943 trailers | Najbrt 1, Najbrt 2, červeno-krémová |
| ČD řada 844 (PESA RegioShark), **new style** | Najbrt 2, Pardubický kraj, Plzeňský kraj |
| ČD řada 847 (PESA RegioFox), **new style** | Najbrt 2, PID šedo-červená, Plzeňský kraj, Pardubický kraj |
| ČD řada 848 (Stadler GTW 2/6) | Najbrt 2 with Olomoucký kraj decals, polepy Jeseníky a Konicko |
| ČD řada 854 ("Hydra") | Najbrt 2, červeno-krémová, ČSD krémovo-červená |
| ČD řada 1216 (Siemens Taurus; the railjet pair runs cab-first) | Najbrt 2, railjet |
| ČD coaches built for ČD, UIC-Z: Ampz 143, Ampz 146, Bmz 241, Bmz 245, WRmz 815, WLABmz 826 | Najbrt 2 |
| ČD ex-ÖBB coaches: Bmz 226 / 232 / 234 / 235 / 229 / 224, Bdmz 223, Bdmpz 227, Bhmpz 228, ABmz 346, Amz 138, WRmz 817, Bcmz 834 | Najbrt 2; Bmz 232 also ÖBB šedo-červená |
| ČD rebuilt Bautzen coaches: Bbdgmee 236, Bdmpee 233, ARmpee 829 / 832, WLABmee 823 | Najbrt 2 |
| ČD "honecker" coaches: Bdmtee 281, 275, 267 | Najbrt 2 |
| ČD UIC-Y coaches: Aee 140, Apee 139, Bee 238, Bpee 237; Aee 145, AB 349, Bee 272 / 273, Bd 264, BDs 449 | Najbrt 2; BDs 449 also Najbrt BD 2 / BD 1 |
| ČD Studénka coaches: Bdpee 231, ABpee 347, Bdtee 276, Bdt 279 / 280, "sysel" driving trailers Bfhpvee 295 / ABfhpvee 395 | Najbrt 2, Najbrt 1 |
| ČD double-deck coaches: Görlitz Bdmteeo 294 / 296, Škoda 13Ev set (ABfbdmteeo 396 + Bdmteeo 297 / 298) | Najbrt 2 |
| ČD ComfortJet, 9-car set incl. Afmpz 880 driving trailer and BRmpz 882 (CZR art) | ComfortJet |
| ČD railjet (7-car) and InterJet (5-car), each also turned round (CZR art, ported 1:1) | railjet, InterJet |

All multiple units, diesel, electric and battery, are 3D models in the new style, and so will be every
ČD train made or changed from now on. The older sheets, locomotives and coaches, are rendered from box
models or repainted (the Eso / Peršing / Bastard and Brejlovec locomotives on TommPa9's drawings). The 151, 242 and 380 keep
TommPa9's hand-drawn pak128.cs sheets as they are. The railjet, InterJet and
ComfortJet coaches are CZR art ported 1:1.

### Other rail operators

- **Leo Express** (`VZ-LeoExpress-rail.pak`) — the whole group as of 2026, drawn
  from scratch (the units are 3D models): Stadler FLIRT 480 (black-gold, black, black-orange), Coradia
  LINT 41 (846) and LINT 27 (832) of Leo Express Tenders, LINT 41 (648) of
  Leo Express Slovensko in BRB colours, the Talgo VI set, Siemens Vectron MS
  193 (Leo Express 7193 226 and Railpool silver-blue), ex-DB IC coaches
  Avmmz 106.5 / Bpmmz 284.5 / Bpmmbz 285.3 and the hired RDC couchette
  Bvcmz 248.5. Locomotives and coaches couple freely (`prev/next: any`).
- **Arriva vlaky** (`VZ-Arriva-rail.pak`) — every Arriva train in Czech
  passenger service in 2026 (3D models, `tools/blendrender/`): 845 + 945 ex-DB 628.2 (Arriva blue with the
  roof AC, the plain blue of unit 118, turquoise-cream, DB red), 642 Siemens Desiro Classic (Arriva blue,
  Crystal Valley, DB red), 846 / 832 Coradia LINT 41 / 27 of Zlínský kraj
  (Arriva blue, the early white-orange), 848 Stadler GTW 2/6 (Arriva blue,
  Jihomoravský kraj, Plzeňský kraj) and the 650 RegioPanter of line P1
  (Plzeňský kraj). Units of any livery couple in
  multiple (`couple_liveries: prev|next`).
- **RegioJet** (`VZ-RegioJet-rail.pak`, `VZ-RegioJet-bus.pak`) — the September
  2026 fleet plus confirmed arrivals, drawn from scratch (units: 3D models,
  `tools/blendrender/`; locomotives and coaches: `tools/railrender/regiojet.py`;
  buses: `tools/busrender/rj_buses.py`):
  - Locomotives: TRAXX 386.2 and 388.2 / 1388 (RegioJet yellow and RegioJet
    Pool), 162 (the two different sides), the 362.2 rebuilds in their ČSD
    blue-yellow, FNM green-grey, RegioJet 2011 and yellow-grey retro schemes,
    the ELL Vectron 193 in RegioJet yellow (2014–2024), and the depot shunters
    703.602, 740.832 and 730.625 in the colours they really wear.
  - Units: Pesa Elf.eu 654 (DÚK, Ústecký kraj) and 655 (PID), CRRC 665 Sirius
    (R23, also in its plain grey of 2024), RegioPanter 650.2 / 640.2 and the ex-DB 628.2 (DÚK, the yellow of Slovakia), Pesa
    InterRegio 200 666 / 667 (R9, from 12/2026).
  - Coaches: 22 car types by their RJ codes (ex-ÖBB Ampz / ABmz / Bmz, ex-SBB
    Amz / Bmpz, ex-DB Avmz / Avmmz / Bmpz / Apmmz / Bpmz, the Astra Bmpz and the
    UIC-X couchettes), each drawn from its vagonWEB scale drawing so the window
    rhythm, doors and roof tell them apart; foil-wrapped ex-ÖBB cars also with
    the red ÖBB roof.
  - Coach buses: Irizar i8 (incl. the ex-DB batch with silver lockers), Setra
    S 531 DT double-decker and the Irizar PB (2006–2026).
- **GW Train Regio** (`VZ-GWTrainRegio-rail.pak`) — every GWTR train in 2026
  (3D models, `tools/blendrender/`): 845 + 945 ex-DB 628.2
  and the twin-motor 845 + 845 pairs (GWTR orange-green, DÚK green-orange),
  818 Siemens-Duewag RegioSprinter in both front versions (ex-RTB with
  buffers, ex-Vogtlandbahn with a centre coupler), all drawn from scratch;
  841.2 Regio-Shuttle RS1 (Plzeňský kraj, IDESKA, orange-green with the IDESKA
  decals), 810 (orange-
  green, the yellow-black "Jarek", Błoński), the rebuilt 816 and the RegioNova 814.5 +
  914.5.
- **Other operators on Czech track** — every passenger train that runs in the
  Czech Republic in the 2025/2026 timetable and is not ČD, Arriva, RegioJet, Leo
  Express or GW Train Regio, in its real 2026 liveries (one pak per operator, e.g.
  `VZ-KZC-rail.pak`, `VZ-OBB-rail.pak`). Foreign operators only with the vehicles
  that really cross the border.
  - Czech: **KŽC** (813.2 + 913.2 in PID colours, 810 / 809 / 830 / 831 / 851
    railcars, the 830 also red-yellow, 749 / 751 locomotives, ČSD green Y coaches, Bmx / Amx, Bix / RBix),
    **AŽD Praha** (818 RegioSprinter "Švestková dráha", 810 + 010),
    **Die Länderbahn CZ** (654 RegioSprinter in vogtlandbahn colours),
    **Railway Capital** (810, 811 + 011), **Gepard Express** (810) and
    **MBM rail** (M 131.1 "Hurvínek", Blm, 708).
  - German and Austrian: **Die Länderbahn** (trilex Desiro 642 in today's and the green scheme, vogtlandbahn and
    oberpfalzbahn Regio-Shuttle RS1, the alex ER 20 and the Bavorský expres
    coaches), **agilis** (RS1), **DB Regio** (642 in DB red and VVO colours, 612
    RegioSwinger) and **ÖBB** (1216 railjet / red, 1116, Wiesel double-deck and
    CityShuttle push-pull sets, 4746 Cityjet, IC and Nightjet coaches, and the
    7-car railjet both ways round: locomotive leading, or the Afmpz cab car
    leading with a turned 1216 pushing at the tail).
  - Slovak, Polish and Hungarian: **ZSSK** (813 + 913, 361.1, day and sleeping
    coaches), **ŽSR** (362 in the 1990s blue-beige), **MÁV** (IC and night coaches), **PKP Intercity** (EU44, EP09, EU07,
    leased Vectrons, day and night coaches), **Koleje Dolnośląskie** (Impuls 45WE
    and 31WE to Lichkov), **Koleje Śląskie** (Impuls 2 31WEbc, Elf 2 22WEd and
    21WEa to Bohumín, the 21WEa also in the starry "Niebo nad Beskidami") and **European Sleeper** (LINEAS Traxx 186 and its coaches).
  - Narrow-gauge trains (Gepard Express at Jindřichův Hradec, Osoblaha) are left
    out: pak128.cs has no narrow-gauge track.
  - All multiple units are 3D models (`tools/blendrender/`), locomotives and coaches were
    rendered with `tools/railrender/` (see `tools/railrender/ops.py`
    for the list of model scripts; the ÖBB 1216 / 1116 and PKP EU44 Taurus come from
    `taurus.py`).

### City transport

- **DP Most a Litvínov (DPmML)** — SOR NB 12, NS 12, NB 18 and NS 18, Irisbus
  Citelis 12M and 18M, Iveco Urbanway 18M and the Iveco E-Way 12M demonstrator
  (buses); Pragoimex EVO2, EVO1, VarioLFR.S and Vario LF plus, Tatra T3M.3
  (trams). Most žluto-červená (the E-Way in Iveco demonstrator colours).
- **DP Ostrava (DPO)** — full city fleet across all three urban modes (introduces
  the `vehicle-trolleybus/` mode): 13 bus families, 12 tram families, 9 trolleybus
  families. Verified against the 2025–2026 active roster; real-world retirement
  dates set on the handful of types that have left service. The Urbino 12 / 18 III
  CNG of 2015 have their own objects.
- **DP města Pardubic (DPMP)** — the full active 2026 bus and trolleybus fleet:
  Irisbus Citybus 12M, Irisbus Citelis 12M (diesel + CNG), Iveco Crossway LE
  City 12M (diesel + hybrid), Iveco Urbanway 12M (diesel + CNG), Iveco Streetway
  12M, Isuzu NovoCiti Life, SOR BN 9,5, and Škoda 26Tr, 28Tr, 30Tr and 32Tr
  trolleybuses, in the DPMP white-red scheme (32Tr in its black-front variant).
- **DP města Hradce Králové (DPMHK)** — the active September 2026 bus and
  trolleybus fleet, drawn from scratch with a box renderer (`tools/busrender/`),
  with night-lit windows only when loaded: Škoda 30Tr (plus the battery and
  diesel-generator cars), 31Tr, and the new 32Tr and 33Tr; SOR NS 12 (diesel and
  electric), NS 18, Iveco Urbanway 12M (diesel and Hybrid), Urbanway 18M Hybrid,
  Irisbus Citelis 18M, and the one-off SOR EBN 9,5 (Zelená linka) and EBN 11.
  Liveries: the classic DPMHK red-yellow-white (white-front and SOR NS
  black-front executions) and the 2026 vertical design with the crowned G.
- **Královéhradecký kraj (IREDO)**: the regional buses running in October 2026,
  in the four operator liveries (BusLine KHK white, Transdev white with the red
  figure, CDS Náchod yellow, P-transport yellow-red) plus the legacy BusLine
  greens. They cover the SOR CN / C / ICN, Iveco and Irisbus Crossway, Setra LE
  business, Evadys, Arway, Irizar i4, Dekstra, Rošero, NovoCiti Life and
  Sprinter. The town lines are included: SOR EBN e-buses in Náchod, Rychnov and
  Vrchlabí, the Dvůr Králové photo wrap and the Vrchlabí Citywide BEV, all in
  `VZ-IREDO-bus.pak`. Towns outside IREDO have their own paks: Trutnov (Arriva
  blue with the mosaic: 26BB, NBG 18, NB 12 and reserves), Špindlerův Mlýn,
  Jičín, Nová Paka and Kostelec nad Orlicí.
- **Pardubický kraj (IREDO)**: the regional buses of BusLine Pardubicko, ARRIVA
  autobusy, ZDAR, UMBRELLA and CAR-TOUR (October 2026) in the same
  `VZ-IREDO-bus.pak`. They are white without the Královéhradecký sticker, on the SOR CN
  10,5 / 12 / 12,3, ICN 10,5, Crossway LE LINE 10,8M / 12M / 14,5M, Setra S 415 LE,
  Rošero First, Dekstra LE 37 and NovoCiti Life, and CAR-TOUR's Citaro C2 LE Ü,
  Setra S 419 UL and white-orange Intouro, and BusLine's Feniksbus Suburban P. There are also Arriva's
  turquoise-cream CN 10,5, ZDAR's white-blue-red and the BORS and PID SOR CN 12.
  The integrated town lines of Chrudim (SOR NB 12 in three liveries, Urbanway 12M
  CNG, Conecto LF, TEMSA MD9 LE) and Přelouč (SOR BN 8,5) are in it too. Ústí nad
  Orlicí, Litomyšl (Rošero First) and Polička (Iveco Daily) have their own paks.
- **Moravskoslezský kraj (ODIS)**: the regional buses running in October 2026
  (`VZ-ODIS-bus.pak`; the town fleets have their own paks, see below), each with
  the kraj ring over the rear axle in its operator's colours:
  - Transdev Morava, white with the red figure: SOR CN 12, CNG 12, CN 10,5,
    CNG 10,5, CN 9,5, C 12, ICNG 12 and Iveco Crossway LE LINE 12M.
  - Transdev Slezsko, 3ČSAD white-green: SOR CNG 12 and CNG 10,5, Crossway
    LE CITY 12M NP, Scania Citywide LE 12M and Suburban LE 15M CNG, Dekstra LE 37
    L CNG and Urbanway 10,5M CNG. White with the green or red ring: Crossway LE
    LINE 12M NP and Citywide LE 15M / 13,7M CNG. The red ODIS scheme of the
    contracts from 12/2025: SOR ICNG 12,3 and 10,5 (Českotěšínsko II from
    12/2026), Crossway LE LINE 12M NP (2025) and Rošero First CNG. Two SOR CNG 12
    carry a green CNG box.
  - Z-Group bus, white: Setra S 415 LE business, SOR CNG 12 and CNG 10,5,
    Crossway LE CITY 12M NP, Scania Citywide LE 12M and Suburban LE 12,6M CNG and
    MAN Lion's City Ü CNG, plus the ex-BORS SOR CN 12 in yellow-blue.
- **DP hl. m. Prahy (DPP) and DP města Brna (DPMB)** — the complete active
  September 2026 bus, tram and trolleybus fleets of both cities as VZ families,
  replacing the upstream CZR/CZ Praha and Brno paks. Placeholder art was redrawn
  (several types from scratch), wrong liveries were repainted, and every sprite
  sits at the native lane/track position with night-lit windows only when loaded:
  - DPP trams: Škoda 52T ForCity Plus (5 sections), 15T, 15T4, 14T (PID and
    original), Tatra KT8D5.RN2P (PID and classic), T3R.P and T3R.PLF (red-cream
    and wine-silver), T3R.PV, T3M.2-DVC; mixed T3 sets such as T3R.PLF + T3R.P.
    Museum trams, ported 1:1 from pak128.cs: Tatra T1, T2 and T2R, Ringhoffer
    (1908), Ringhoffer Trabuko with its trailer, Křižík 1891 and the horse
    tramway (Konka).
  - DPP buses: Iveco Streetway 12M/18M, Urbanway 18M Hybrid, SOR NB 12, NB 18,
    BN 12, ENS 12 (with its tram-style charging pantograph), ICN 9,5, Škoda
    E'City 36BB, Solaris Urbino 8,9 LE and 10,5, Iveco Crossway LE 12,8M and
    LE CITY 14,5M (3 axles).
  - DPP trolleybuses: SOR TNS 12 and TNS 18, Škoda-Solaris 24m, Bozankaya SNG
    12T, Škoda 36Tr.
  - DPP metro and funicular (`VZ-DPPraha-rail.pak`): the five-car 81-71M (lines A, B;
    also the two white first sets) and M1 (line C; also the Vodafone, Emirates and
    Komerční banka trains), both 3D models, and the Petřín funicular
    cars of 1985 (Vagónka Studénka) and 2026 (Doppelmayr/Garaventa).
  - DPMB trams: Škoda 45T and Pragoimex EVO2 (drawn from scratch), 13T, 03T6
    Anitra, Pars nova K3R-N, KT8D5R.N2 and KT8D5N, VarioLFR.E and VarioLF2R.E,
    T6A5, T3G, T3P, T3R, T3R.PV and T3R.EV; the horse tramway (Konka) as a
    museum port.
  - DPMB buses: Iveco Urbanway 12M (diesel and CNG) and 18M CNG, SOR NBG 12,
    NS 12, ICN 9,5, Irisbus Citelis 12M CNG, Iveco Crossway LE CITY 12M NP,
    LE CITY 14,5M and LE LINE 12M, Solaris Urbino 18.
  - DPMB trolleybuses: Škoda 26Tr, 27Tr, 31Tr, 32Tr and SOR TNS 12.
  - DPP also: SOR BN 8,5, NS 18, the NB 12 in PID grey-red, the BN 12 in DPP
    red-white, the driving-school Iveco Crossway PRO 10,8M / 12M and the
    Mercedes-Benz Tourismo RHD (DPP red) and Tourismo 15 RHD coaches.
- **Plzeňské městské dopravní podniky (PMDP)** (`VZ-PMDP-tram.pak`): the Plzeň
  trams in PMDP yellow-grey-white: Škoda 40T ForCity Smart (40T0 / 40T1 / 40T2),
  Pragoimex EVO2, VarioLFR.S / VarioLF plus and VarioLF2/2 IN, Tatra KT8D5R.N2P
  and T3R.PLF, plus the older Škoda 03T Astra (PMDP yellow-grey) and 05T Vektra
  (Škoda white-blue).
- **Prague city lines, other operators (`VZ-Praha-bus.pak`, `VZ-Praha-water.pak`)**
  — every type and livery seen on PID city lines 100–299 / 900s in September
  2026 for Arriva City, ČSAD Střední Čechy, ČSAD Polkost, ABOUT ME, Stenbus,
  ARANEA, Martin Uher and Vega Tour. One package for all of them; the operator
  appears only in the livery name. SOR NB 12, NS 12, NS 18, NC 18, BN 8,5 / 9,5 /
  10,5 / 12, CN 9,5 and ICN 9,5; Iveco Urbanway, Streetway and E-Way 12M,
  Crossway LE 12M / 12,8M and LE City 12M; MAN Lion's City 12C (and
  EfficientHybrid), L, NL 293 and Lion's Intercity LE 12; Scania Citywide LF;
  BMC Neocity 8,5 and Procity 10,6; TEMSA MD9 LE; Erduman Sprinter 519;
  Isuzu NovoCiti Life; Dekstra LF 38, Stratos LE 37, Rošero First, Solaris
  Urbino 8,9 LE. Liveries: PID grey-red, PID red-blue-white, city red-white,
  white, Veolia red-grey, turquoise and the Fashion Arena scheme of line 238.
  The PID ferries are the Pražské Benátky Naomi boats (P1, P5, P6) and Baba
  (P2), and PPS's Holka 2 (P4).
- **PID regional lines (`VZ-PID-bus.pak`)** — the buses of the suburban and
  regional PID contracts around Prague (October 2026), in PID grey-red and the old
  red-blue-white, for the types not already in `VZ-Praha`: Iveco Crossway LE LINE
  10,8M / 12M / 12M NP / 14,5M, LINE 12M, LE CITY 12M and 12M NP; Irisbus Crossway
  12M and LE 10,8M / 12M; Setra S 415 / S 418 LE business; SOR CN 9,5 / 10,5 / 12 /
  12,3, CNG 12 / 12,3, ICN 10,5 / 12, C 9,5 / 10,5, NB 18, NBG 12 / 18; Iveco
  Urbanway 12M CNG and Crossway LE LINE 13M; Setra S 510 / S 515 LE and S 419 UL;
  MAN Lion's Intercity LE 14, Lion's City 18C, Lion's City G and the electric Lion's
  City 10E; Mercedes-Benz
  Citaro C2 GÜ, C2 K and Integro II L; Solaris Urbino 18 III and IV and 15 III LE; Scania
  Citywide LE 12M / 15M, Citywide II LE 12,1M and Suburban LE 15M CNG; Rošero First XL, Dekstra LE 37
  (and L CNG), Stratos LE 37 and Irisbus Crossway LE 12,8M.
- **Brno city lines, other operators (`VZ-Brno-bus.pak`)** — BDS-BUS on lines 48
  and 74: MAN NL 283 Lion's City, Iveco Crossway LE City 12M and SOR CN 12 in
  the IDS JMK scheme, Iveco Urbanway 12M in white.
- **Jihomoravský kraj (`VZ-IDSJMK-bus.pak`)** — the regional buses of IDS JMK (December
  2026) of BDS-BUS, ČSAD Tišnov, ČSAD Hodonín, ČSAD Kyjov Bus, ČSAD Ústí nad Orlicí, ZDS
  Psota, BORS Břeclav, ADOSA, Tourbus and others, in the IDS JMK white-grey with the red
  roof and in the operators' own paints: Iveco Crossway LE LINE 10,8M / 12M / 12M NP / 12M
  Hybrid / 14,5M, LE CITY 13M, LINE 12M / 13M and PRO 12M; Setra S 415 / S 418 LE business,
  S 515 LE and hybrid; SOR CN 9,5 / 10,5 / 12 / 12,3, CNG 12, ICN 12, C 9,5 / 10,5 / 12, CG 12
  and NSG 12; MAN Lion's Intercity LE 12 and EfficientHybrid, Lion's City LE (EL 293), Lion's
  City 12C EfficientHybrid and Lion's Regio L; Scania Citywide LF 12M CNG, Citywide II LF 11,5M CNG, Citywide Suburban
  LE 12,6M CNG and Interlink LD 14,7M; Rošero First, Urbanway 12M CNG, Citelis 12M, Conecto LF
  and Citaro O 530. **MHD Znojmo** (`VZ-MHDZnojmo-bus.pak`): Conecto LF II, NOVO Citi Life, SOR
  BNG 10,5, BN 9,5 and BN 8,5 in the town's red. **MHD Vyškov** (`VZ-MHDVyskov-bus.pak`): the
  VYDOSbus Crossway LE LINE 12M.
- **Coaches of long-distance lines in Jihomoravský kraj** — in the pak of the operator's kraj:
  `VZ-IDSOK-bus.pak` (Olomoucký: Irizar i6S, MAN Lion's Coach L, Iveco Magelys PRO 12,8M,
  Irisbus Evadys H 12M), `VZ-IDZK-bus.pak` (Zlínský:
  Iveco Evadys 13M, Mercedes-Benz Tourismo RH, Setra S 415 GT-HD, MAN Lion's Coach and Lion's Coach L,
  Neoplan Tourliner and Jetliner C), and in
  `VZ-IDSJMK-bus.pak` the Irisbus Evadys H and Crossway, VDL Futura2 and Peugeot Expert;
  STUDENT AGENCY's Mercedes-Benz Sprinter Tourer is in `VZ-RegioJet-bus.pak`.
- **Olomoucký kraj (`VZ-IDSOK-bus.pak`)** — besides the coaches the regional types no other
  pak has: Iveco Crossway LE LINE 12M NP / 13M, LE CITY 12M NP / 14,5M, Scania Citywide
  Suburban LE 15M, SOR CNG 12,3, SOR CN 12 in the pink of Olympia Olomouc, Irisbus Crossway
  12M, Beulas Aura, Karosa C 955 Récréo and an Erduman Iveco Daily. **MHD Zábřeh**
  (`VZ-MHDZabreh-bus.pak`): Crossway LE CITY 10,8M.
- **DSZO Zlín - Otrokovice (`VZ-DSZO-trolleybus.pak`, `VZ-DSZO-bus.pak`)** — the whole fleet of
  December 2026 in the yellow-blue: Škoda 24Tr, 25Tr, 26Tr, 27Tr, 30Tr, 32Tr, 33Tr and 35Tr; SOR
  NS 12, Iveco Urbanway 12M / 18M, Irisbus Citelis 10,5M / 18M, Crossway LE LINE 12M, Rošero First XL.
- **FlixBus (`VZ-FlixBus-bus.pak`)** — Mercedes-Benz Tourismo RHD M/2.
- **ČD Bus (`VZ-CDBus-bus.pak`)** — buses that replace trains, white with the light-blue
  ribbon: Irisbus Crossway LE 12M and 12,8M, SOR C 12.
- **Other city (MHD) fleets** — the active September 2026 rosters of 16 more
  towns, imported from the older pak128_czr sets and completed. Placeholder and
  wrong-livery art was repainted, missing types were drawn from the closest body,
  and every sprite sits at the native lane position with night-lit windows only
  when loaded:
  - DPMO Olomouc: Solaris Urbino 12/18 (gen. III and IV), Alpino 8.6,
    SOR NS 12 electric; trams T3R.P, VarioLF, VarioLF plus/o, EVO1, EVO1/o,
    Inekon 01 Trio.
  - MDPO Opava: Irisbus Citelis, Iveco Urbanway 10,5/12M CNG, SOR NSG 12 and
    NS 12 electric; Škoda 26Tr, 32Tr and 36Tr trolleybuses.
  - Frýdek-Místek, Třinec, Český Těšín, Nový Jičín, Studénka, Krnov, Hranice
    and Přerov (contracted MHD, town or operator schemes).
  - The rest of the ODIS region, so every Moravskoslezský kraj town with MHD
    has its own pak (October 2026 rosters, `tools/busrender/odis_town.py`):
    - Havířov, in the blue city scheme: Iveco Streetway 12M / 18M CNG,
      Urbanway 12M CNG, Citelis 12M CNG, SOR NSG 12 / NSG 18 / NBG 18 /
      BNG 10,5 / CNG 10,5, Scania Citywide LF 12M and LE 15M CNG, Dekstra
      LF 38 CNG and Rošero First CNG. The 2018 SOR NS 12 electric is green
      metallic.
    - Karviná: SOR NS 12 and NS 12 electric in the city's white-black,
      Urbanway 12M CNG (3ČSAD white-green and white), Streetway 12M CNG and
      Citywide LF 12M CNG.
    - Orlová: Urbanway 12M CNG, SOR BN 9,5, Stratos LF 38 CNG, Dekstra LF 38
      CNG, Crossway LE LINE 10,8M and Irisbus Crossway LE 12M in 3ČSAD
      white-green, plus the white Isuzu NovoCiti Life.
    - Bruntál: the SOR CNG 12 in the Bruntál scheme.
  - Kladno, DPMLB Mladá Boleslav, Kolín, Příbram, Benešov and Tábor.

### Stations, signals and industries

- **Narrow platforms + track crossings** (`VZ-Stations-rail.pak`) — concrete slabs,
  paving blocks, gravel with Sudop edge — each plain, with a crossing, and as the
  end of a crossing; crossing-only tiles in concrete, rubber and wood (sprites
  generated by `tools/gen_platforms.py`).
- **Stops and stations with a look of their own** — Prague (`VZ-StationsPraha-rail`,
  `-road`, `-tram`), Brno (`VZ-StationsBrno-*`), Jihomoravský kraj (`VZ-StationsJMK-*`) and Olomoucký kraj (`VZ-StationsOLK-*`):
  platform canopies with their uncovered platforms, bus stations, tram stops and, for
  Brno and the kraj, station buildings (Brno hl.n. with its clock tower, Brno-Královo Pole,
  Břeclav, Znojmo, Kyjov, Lednice, Boskovice, Židlochovice, ÚAN Zvonařka).
- **Bus layover bays** (`VZ-Stations-road.pak`, simutrans-122.0 fork): a dead-end turning area with two bays, two bays side by side on
  one side of a road, and one bay on each side (`tools/gen_layover.py`).
- **Rail signals** (`VZ-Signals-rail.pak`) — Czech D1 signals in three styles (AŽD 70,
  SSSR, SSSR dwarf), each with main, automatic block (red / green / yellow), shunt,
  presignal, choose (with a yellow aspect for a diverging route), long, platform (P)
  and entry (LT) objects told apart by the real D1 plate colours, the hradlo block
  posts (automatic AŽD 70 with a relay cabinet, manual SSSR with the block hut), plus
  the D3 lichoběžníková tabulka and Místo zastavení board, built from the pak128.cs art
  (`tools/gen_signals.py`). They replace the pak128.cs AŽD / SSSR signals; the
  mechanical ČSD semaphores stay as a backup pak in `legacy/rail-signals-mechanic/`.
  P, LT, hradlo and autoblock need the simutrans-122.0 fork, so this pak is built
  with the fork's makeobj (`MAKEOBJ_FORK_PATH`); without it the build skips the pak
  and keeps the installed copy.
- **Supermarkets** (city industries, `VZ-Supermarkets-city.pak`) — 14 Czech
  chains as consumer industries in three size classes: 1×1 stores (Žabka, Tesco
  Expres, Albert, COOP), 1×2 supermarkets (Lidl, Penny, Billa, Norma, Tesco) and
  2×2 hypermarkets (Kaufland, Globus, Albert Hypermarket, Tesco Hypermarket,
  Makro). Four rotations, summer and snow, shop windows and signs lit at night;
  sprites generated by `tools/gen_shops.py`.
- **Restaurants** (city industries, `VZ-Restaurants-city.pak`) — Sarlock's
  Simutrans Fried Chicken from pak128.cs, art ported 1:1 by
  `tools/factory_extract.py`, with a 1×2 supermarket's passenger and mail demand
  instead of its own (50 passengers). It is "Simutrans Fried Chicken (VZ)" in the
  game, next to the native one, which stays installed.

## How the art is made

**Trains, the new style (since January 2027):** every new or changed train is a 3D model of our own,
rendered in Blender by `tools/blendrender/`. Look inspired by CZTR ("Czech realistic replacement", OpenTTD),
shape measured on scale drawings and checked against photographs, all trains in one scale (that of the
ČD 847), soft edges, ground shadow, lit windows, and a second sheet at double size for zooming in. How to
make one is in [`CLAUDE.md`](CLAUDE.md), "Trains: the new style". Buses, trams, trolleybuses, ships, stations
and buildings will move to this style later; until then they are made as follows, and so were the older
train sheets that are still in the set.

- **Rendered** from box models in the pak128 projection: `tools/busrender/` (road),
  `tools/tramrender/` (trams) and `tools/shiprender/` (the PID ferries); older trains in
  `tools/railrender/`, by the rules in its `style.py`.
- **Repainted** from upstream pak128.CS art with the zone painter in
  `tools/railpaint/`, which keeps the original shading (the Eso / Peršing / Bastard
  and Brejlovec locomotives). Not used for trains any more.
- **Generated** by `tools/gen_platforms.py`, `tools/gen_shops.py` and
  `tools/gen_signals.py` (stations, supermarkets, signals).
- **Ported 1:1** from upstream objects that a savegame uses, with the upstream
  credit kept (e.g. TommPa9's 151 / 242 / 380, the CZR railjet coaches).

Change the generators and regenerate; never edit a generated sheet by hand. Before
a redrawn set ships, it is compared before/after with the art it replaces.

## Requirements

- Python 3.7+
- [`pyyaml`](https://pypi.org/project/PyYAML/) and [`Pillow`](https://pypi.org/project/pillow/)
  (`pip install pyyaml pillow`); Pillow derives the unlit empty-vehicle images
  (see "Night-lit windows" in [`CLAUDE.md`](CLAUDE.md))
- `makeobj` from a matching Simutrans build, on `PATH` or pointed to by
  `MAKEOBJ_PATH` (see [Configuration](#configuration)). Only the makeobj of the
  simutrans-122.0 fork from January 2027 or later adds the sheets at double size
  (`<livery>@2x.png`); others build the same paks without them
- Only to make train sheets: [Blender](https://www.blender.org/) 5 on `PATH`, numpy, and a Mac
  with a Metal GPU (`tools/blendrender/`). The finished sheets are in the repo, a build doesn't need it

## Configuration

`build.py` auto-loads a `.env` file from the project root on startup. Copy the
template and edit:

```sh
cp .env.example .env
```

Variables:

| Variable | Purpose |
| --- | --- |
| `MAKEOBJ_PATH` | Absolute path to the matching Simutrans `makeobj` binary. If unset, the build runs `makeobj` from `PATH`. |
| `MAKEOBJ_FORK_PATH` | Optional. The simutrans-122.0 fork's makeobj (PR #4), needed only for sets marked `makeobj: fork` (the signals). Without it those paks are skipped and the installed copy is kept. |
| `PAK_TARGET_DIR` | Optional. Absolute path to your Simutrans pakset / addons directory. When set, the build syncs `dist/VZ-*.pak` and their translations there after each successful run (see [Install step](#install-step)). Leave it unset in scratch or review checkouts. |

Variables already set in the process environment take precedence over `.env`.
`.env` is git-ignored; `.env.example` is the template that's committed.

## Install step

If `PAK_TARGET_DIR` points to an existing directory, after a successful build
`build.py` syncs the freshly built files into it:

1. Scans the target for `VZ-*.pak` files and `text/<lang>.VZ-*.tab` translations
   with **no matching file in `dist/`** (orphans — likely paks from a deleted
   family or a renamed agency-mode group). Legacy tab names at the pak root from
   older versions are always orphans. Paks this machine cannot build (a
   `makeobj: fork` set without `MAKEOBJ_FORK_PATH`) are never treated as orphans.
2. If any orphans exist, prints the list and prompts before deleting them.
   Pass `-y` (or `--yes`) to auto-confirm. Answer `n` (the default) to keep them.
3. Copies every `dist/VZ-*.pak` into the target and every translation into its
   `text/` folder, overwriting same-named files. Sets marked `install: false` are
   built into `dist/hold/` and never installed.

If `PAK_TARGET_DIR` is unset, missing, or you pass `--no-install`, the install
step is skipped. The orphan check compares against your own `dist/` only, so
don't run an install from a checkout that is missing sets others have shipped:
build with `--no-install` and copy your pak and its tabs instead.

## Building

```sh
python build.py                # build every agency-mode pak
python build.py --clean        # wipe build/ and dist/ first
python build.py <path>         # narrow to the agency-mode pak that contains
                               # <path> (family.yaml, family dir, or agency dir)
python build.py --no-install   # skip the post-build install step
python build.py -y             # auto-confirm orphan deletion during install

# Windows
.\build.ps1                    # same arguments
```

Each run also auto-prunes any stale `VZ-*.pak` in `dist/` that no longer matches
a current agency-mode group (for instance, legacy per-livery paks).

Final `.pak` files land in `dist/` — one per agency × transport mode, e.g.
`VZ-CeskeDrahy-rail.pak` — with their translations in `dist/text/`
(`en.VZ-…tab`, `cz.VZ-…tab`). Copy the paks into your pak128.CS folder and the tabs
into its `text/` subfolder; Simutrans only reads loose translations from there.

## How the build works

`.dat`, `.tab`, and `.pak` files are **generated** from one `family.yaml` per
vehicle family. The build script groups families by `(agency, transport-mode)`,
expands every livery into a shared `build/VZ-<Agency>-<mode>/` directory, and
calls `makeobj` once per group to produce `dist/VZ-<Agency>-<mode>.pak`.

**Do not hand-edit `.dat` or `.tab` files** — edit the `family.yaml` or the per-livery
PNG instead. The full schema, naming convention, sprite layout, and multi-vehicle
consist rules are documented in [`CLAUDE.md`](CLAUDE.md).

## Directory layout

```
simutrans-custom-czech-pak128/
├── build.py, build.ps1        # build entry points
├── CLAUDE.md                  # full project conventions / schema reference
├── TODO.md                    # open work
├── vehicle-rail/              # one root per transport mode: vehicle-rail, -bus,
│   └── <agency>/<family>/     #   -tram, -trolleybus, -water
│       ├── family.yaml        # data model: base + liveries
│       └── sprites/<color>.png      # and <color>@2x.png, the same at double size
├── names/                     # Czech / English names and Build window cards of other authors' objects
├── station-rail/<set>/        # station.yaml + sprites (rail stops)
├── signal-rail/signals/       # signal.yaml + sprites
├── industry-city/<set>/       # industry.yaml + sprites (city industries)
├── tools/                     # what makes the sprites: blendrender/ (3D models, all new trains),
│                              #   renderers, painters and generators
├── legacy/                    # committed backup paks kept outside the VZ set
├── build/                     # generated source trees (git-ignored)
└── dist/                      # final .pak files and text/*.tab (git-ignored)
```

The agency level is purely organizational: the build walks every
`vehicle-*/.../family.yaml` regardless of depth and groups by the `agency:` field.
An air root (`vehicle-air/`) would work the same way.

## Naming convention

**Pak filename** (one per agency × transport-mode): `VZ-<Agency>-<mode>.pak` —
for example `dist/VZ-CeskeDrahy-rail.pak`.

**Object basename** (inside the pak, for `name=`, sprite refs, and per-livery
PNGs in the build dir): `VZ-<Agency>-<Type>-<Color>` — for example
`VZ-CeskeDrahy-814_0-zlutozelena`.

- **Agency** — PascalCase operator name (`CeskeDrahy`, `RegioJet`, `LeoExpress`, `DPPraha`, …); stations, signals and industries use their `group:` (`Stations`, `Signals`, `Supermarkets`, `Restaurants`)
- **mode** — the root folder without its prefix (`rail`, `bus`, `tram`, `trolleybus`, `water`; `city` for `industry-city/`)
- **Type** — class designation; dots replaced with underscores (`814.0` → `814_0`)
- **Color** — livery name in Czech without diacritics (`zlutozelena`, `najbrt2`, …)

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). In short: edit `family.yaml` or PNGs, never
the generated `.dat` / `.tab` files; keep PNGs at 128×128 per tile, RGB
`(231, 255, 255)` for transparency; use the `VZ-` prefix on everything shipped.

## License

Released under the [Artistic License 1.0](LICENSE), the convention for Simutrans
paksets.

Each generated object carries the **original upstream credit first** (set via
`family.copyright` in YAML — e.g. `Sim` — or per livery where one livery uses
someone else's art) plus `vojtechzicha`, comma-separated, so attribution is
preserved end-to-end through the build. Art drawn from scratch here is credited
to `vojtechzicha` alone.

## Acknowledgements

- The Simutrans and Simutrans Extended teams for the engine and the tooling
- Upstream pak128 / pak128.CS / pak128_czr artists whose work is credited per
  object via the `copyright=` field in each generated `.dat`

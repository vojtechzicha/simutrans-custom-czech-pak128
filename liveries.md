# ČD livery — color reference

Background color and zone-by-zone RAL/RGB/hex values for the liveries shipped by this addon set. RAL → RGB conversions from [rgb.to/ral](https://rgb.to/ral); Najbrt details from [Wikipedia (cs)](https://cs.wikipedia.org/wiki/Najbrt_(korpor%C3%A1tn%C3%AD_styl_%C4%8CD)) and standard **TNŽ 280070**.

Simutrans pak128 transparent background is `RGB(231, 255, 255)` (see CLAUDE.md) — keep it distinct from any body grey.

These are the colours of the paint. A 3D model (new trains, `tools/blendrender/`) takes darker ones, because its light brightens them: compare the result with photographs, not the numbers. Najbrt 2, PID, Plzeňský and Pardubický kraj as used on the 847 are in `tools/blendrender/kit.py`; take them from there and add new liveries there, so that the trains match.

---

## Najbrt 2 (`najbrt2`) — 2011+ corporate

Post-2011 inverted scheme: dark-blue roof + frame, light-grey body, light-blue window band.

| Zone                            | RAL    | Name              | RGB (decimal)    | Hex     |
| ------------------------------- | ------ | ----------------- | ---------------- | ------- |
| Roof                            | 5003   | Saphirblau        | `31, 56, 85`     | #1F3855 |
| Stripe / doors / frame          | 5003   | Saphirblau        | `31, 56, 85`     | #1F3855 |
| Window band — general / 2nd cl. | 5015   | Himmelblau        | `0, 124, 176`    | #007CB0 |
| Window band — 1st class         | 1003   | Signalgelb        | `249, 168, 0`    | #F9A800 |
| Window band — 2nd class (alt.)  | 7035   | Lichtgrau         | `203, 208, 204`  | #CBD0CC |
| Body / lower                    | 7035   | Lichtgrau         | `203, 208, 204`  | #CBD0CC |

The "white" body is RAL 7035 light grey, not pure white.

---

## Najbrt 1 (`najbrt1`) — 2008–2011 original corporate

First-generation scheme. Light body with grey roof and dark-blue lower stripe; window band is the same blue used in Najbrt 2.

| Zone                            | RAL    | Name              | RGB (decimal)    | Hex     |
| ------------------------------- | ------ | ----------------- | ---------------- | ------- |
| Roof                            | 7022   | Umbragrau         | `76, 74, 68`     | #4C4A44 |
| Body / upper                    | 7035   | Lichtgrau         | `203, 208, 204`  | #CBD0CC |
| Window band — general / 2nd cl. | 5015   | Himmelblau        | `0, 124, 176`    | #007CB0 |
| Window band — 1st class         | 1003   | Signalgelb        | `249, 168, 0`    | #F9A800 |
| Lower stripe / doors / frame    | 5003   | Saphirblau        | `31, 56, 85`     | #1F3855 |

Differences vs. Najbrt 2:
- Roof: warm grey (7022) instead of dark blue.
- Dark blue (5003) sits at the bottom as a stripe, not on roof/frame.
- The cab front carried trapezoidal blue accents; Najbrt 2 dropped these in favor of a continuous side band.

---

## RegioNova žlutozelená (`zlutozelena`) — original 814/914 livery

Original livery of the 814 RegioNova DMU, designed by **Konting** at the time of the 2005 rebuild. The official paint specification is not publicly documented — values below are best-match standard RAL shades by visual reference. Adjust freely against reference photos.

| Zone                       | RAL    | Name              | RGB (decimal)    | Hex     |
| -------------------------- | ------ | ----------------- | ---------------- | ------- |
| Body — green               | 6018   | Gelbgrün (žlutozelená) | `97, 153, 59` | #61993B |
| Front warning panel — yellow | 1023 | Verkehrsgelb (dopravní) | `247, 181, 0` | #F7B500 |
| Roof                       | 7022   | Umbragrau         | `76, 74, 68`     | #4C4A44 |
| Window frames / skirt grey | 7035   | Lichtgrau         | `203, 208, 204`  | #CBD0CC |
| Doors / underframe (black) | 9005   | Tiefschwarz       | `10, 10, 10`     | #0A0A0A |

Notes:
- RAL 6018 is the Czech standard "žlutozelená" and is the closest match to the 814 body color in photos.
- The front yellow on Czech rolling stock is typically RAL 1023 (traffic yellow); some sources for related ČD vehicles use RAL 1003 (signal yellow) instead — they're close.
- Reference photos: [vagonweb 814+914 gallery](https://www.vagonweb.cz/fotogalerie/CZ/CD_814,914.php), [atlaslokomotiv 814](https://www.atlaslokomotiv.net/loko-814.html).

---

## Regional liveries — one name, several designs

A regional livery is the kraj's design for one vehicle type, so the same slug can
look different on different classes. The zones below come from photo research
(September 2026); the shipped values are in each family's painter notes.

## Plzeňský kraj (`plzenskykraj`)

IDPK design: **royal-blue body** with **yellow doors**, the kraj's three-arc logo
(yellow / green / white) and thin green / yellow / white swooshes on the lower
side, and a dark anthracite skirt.

- **814 + 914** (6 units, Český les, since 2023): blue roof and body, a white
  cantrail band and white window frames, white cab hood / windscreen surround,
  dark-blue headlight mask, blue lower front, yellow bottom strip.
- **844** (7 units, 2026) and **847** (10 units): white roof and cab hood (847:
  bare-aluminium roof equipment), blue sides with the arc motif and swooshes,
  blue lower front, grey skirt.
- **650.2 RegioPanter** (13 units, Plzeň, since 2021): the design chosen by a
  public poll in 2017, the same one Arriva's ex-ČD 650s carry on line P1. White
  cant rail and cab hood, dark-blue roof boxes, royal-blue body, yellow doors,
  long green / white / yellow swooshes, a yellow bar over the 1st class, mid-blue
  front panel with the kraj emblem, dark-grey skirt, yellow anti-climber.

| Zone          | RGB (approx.)     | Hex     |
| ------------- | ----------------- | ------- |
| Royal blue    | `21–31, 78–86, 158–168` | #1F4E9E |
| Door yellow   | `242, 194, 0`     | #F2C200 |
| Swoosh green  | `18–68, 160–165, 71–122` | #44A547 |
| Skirt         | `58–95, 63–97, 66–99` | #3A3F42 |

---

## Pardubický kraj (`pardubickykraj`)

"modro-bílá s červeným proužkem a žlutými dveřmi" — **white body, navy (dark
blue) roof and bottom band, a thin red strip along the roof edge, yellow doors**,
the kraj emblem and lettering in navy.

- **814 + 914** (from 2018): the red strip continues down the cab as a red frame
  round the windscreen and headlight mask; light-grey mask, navy lower front,
  yellow bottom strip.
- **841.2** RS1 (11 cars, 2023–24), **844** (2 units) and **847** (7 units): navy
  roof (white A/C boxes on the RS1), red cantrail line, white body, yellow doors
  (in navy frames on the RS1), navy bottom line and lower front.
- **810** (2019) is a different application, see below.

| Zone          | RGB (approx.)     | Hex     |
| ------------- | ----------------- | ------- |
| Navy          | `24–38, 51–58, 95–128` | #26365F |
| Red           | `216–228, 47–64, 40–46` | #D8342E |
| White         | `236, 238, 239`   | #ECEEEF |
| Door yellow   | `230–246, 190–210, 0–30` | #F2CF1A |

### Pardubický kraj on the 810 (2019)

Eight 810s modernised by DPOV in 2019 (810 245, 810 094, …) got a different application: **light-grey body top to bottom** (no sky-blue band), **dark-blue roof, cab visor and underframe**, a **red strip under the roof edge**, a **red windscreen surround**, a dark-blue stripe under the windows and **yellow doors**. Shipped: grey `210, 215, 218`, blue `30, 56, 104`, red `222, 36, 42`, yellow `246, 192, 0`. No 010 trailer wore it, so the set has no 010 in it.

---

## Kraj Vysočina (`vysocina`)

Only on the RegioNova, and only on three single cars (814 041, 814 048, 914 018),
each coupled to a Pardubický kraj partner — a pure Vysočina set in the game is an
idealisation. The layout is the Pardubický kraj RegioNova one (white body,
dark-blue roof, bottom band and lower front, yellow bottom strip) with the
roof-edge strip, the windscreen frame and the **doors in light green**
(≈ RAL 6018, `109, 190, 69` #6DBE45), the VDV arrow emblem and a large
"RegioNova" wordmark.

---

## PID šedo-červená (`pidsedocervena`)

The PID unified visual style as applied to ČD trains. The rolling-stock application is a simplified two-color version of the broader PID manual: **light-grey body with red vertical door bands** plus a thin red strip running along the top edge of the bodyside. The blue (RAL 5005) and white (RAL 9010) zones from the full PID design manual are used on buses and trams — trains get only grey + red. Validated against [unit 814 139-2 (bmhd.cz)](https://static.bmhd.cz/data-mhdfoto/f/2025/07/07/686bfe1f34a1d__P1290884.JPG).

| Zone                       | RAL    | Name              | RGB (decimal)    | Hex     |
| -------------------------- | ------ | ----------------- | ---------------- | ------- |
| Body                       | 7035   | Lichtgrau         | `203, 208, 204`  | #CBD0CC |
| Door pillars (vertical) + top-edge strip | 3020 | Verkehrsrot | `204, 6, 5` | #CC0605 |
| Roof                       | 7016   | Anthrazitgrau     | `41, 49, 51`     | #293133 |
| Under-frame (black)        | 9005   | Tiefschwarz       | `10, 10, 10`     | #0A0A0A |

Where the red goes depends on the class: on the 847 one red stripe beside each door (and one right of centre on the fronts), on the RS1 (841.2 / 841.3) a red block over the short end section behind each cab, on the RegioNova red bands at the doors. On the RegioPanter 640.2 (ROPID 2025 rules: RAL 7038 grey, RAL 3020 red, RAL 9005 black window band and doors, RAL 7022 roof gear) one red block stands on the car-end side of each door, from the cant down to the skirt with the black window band crossing it, and the front is grey on the left and red on the right of centre with the white ČD logo. On the 471 CityElefant the inner half of every single-deck end section is red over its full height, the upper and lower decks sit in continuous black window bands, and the cab front has a black mask with one vertical red band right of centre.

The signature element is the **full-height red vertical band at every door position** — wraps from below the windows down to the skirt, doors included. The folder/livery name `pidsedocervena` ("grey-red") is accurate for the train application.

Reference: [pid.cz — Veřejná doprava v Praze bude mít novou podobu](https://pid.cz/verejna-doprava-praze-bude-mit-novou-podobu/) (full design manual; trains use the simplified grey+red subset).

---

## DÚK zeleno-bílá (`dukzelenobila`)

DÚK ("Doprava Ústeckého kraje") regional design: **bright green body** with
**light-grey / near-white** panels.

- **642** Desiro Classic (6 ČD units at Děčín since 2024): green body and window
  band, light-grey roof, a diagonal white swoosh down each cab side, a white
  floor-level stripe, white door leaves, green cab dome and front number strip,
  dark-grey skirts.
- **841.2** RS1 (13 cars since 2023): the HzL layout idea in DÚK colours —
  yellow-green body, **light-grey slanted parallelogram panels round each door**,
  a light-grey bottom band and roof, light-grey front mask with green corners.

| Zone              | RGB (shipped)                    | Hex     |
| ----------------- | -------------------------------- | ------- |
| Green (642 / RS1) | `58, 166, 74` / `92, 178, 74`    | #3AA64A |
| Light grey        | `220–228, 224–231, 226–232`      | #DCE0E2 |

---

## HzL krémovo-červená (`hzlkremovacervena`) — 841.2, historical

The Hohenzollerische Landesbahn scheme the 22 ex-HzL RS1s ran in with ČD logos
from 2021 until their repaint (last cars mid-2024): **cream body**, **raspberry-red
slanted panels round each door** and red doors, a **red bottom band**, red lower
front. Cream `232, 224, 196`, red `184, 36, 60`.

---

## IDESKA (`ideska`) — GW Train Regio 841.2, from 12/2025

Jihočeský kraj IDS scheme on the Šumava RS1s (841 277, 272, 279): **teal body**
`30, 107, 92`, **bright-green doors and roof boxes** `61, 160, 52`, black window
frames, plain teal ends with a yellow strip on the bottom fairing. The side design
reads the same from either side **as seen**, so each cab end has the low band on
one side and the hook on the other: a low green band from the nose at the
screen-left end, a white-green road "E" and the white IDESKA wordmark on each end
section, a lower bar rising from the bottom just right of the left door, a white
bar across the middle windows, an upper bar turning up into the roofline just left
of the right door, and a green hook under the roofline at the screen-right end.
Since summer 2026 the orange GWTR cars 271, 273 and 276 (`oranzovozelena`) carry the
same decal set (bars, window bar, E, IDESKA in place of the big GW TRAIN).

---

## Liberecký kraj (`libereckykraj`) — 840, from 2026

IDOL red-white: **white body**, **red doors**, a **red bottom band sweeping up into
red cab fronts** (red below the windscreen, thin red windscreen frame), thin red
"route-map" lines and red ring pictograms. Eight wrap variants exist; the sprite
shows the common base. Red `200, 32, 30` (≈ RAL 3020).

---

## Světle šedá (`svetlesheda`) — 841.2

Plain light grey (`210, 214, 217`) on 841.225–227 since 2025, roof included; dark
lower front, yellow skirt edge, dark ČD lettering.

---

## Červeno-žlutá (`cervenozluta`) — 809 281

ČSD "unifik 88": the 810-family red-cream layout with a **golden-yellow band**
(`235, 185, 50`) instead of cream, **crossing the doors**, on red `160, 32, 44`.
Only 809 281 (repainted 2006) still runs in it.

---

## Najbrt on the Panter family (RegioPanter 440 / 640 / 650, InterPanter 660)

On the Škoda Panter body Najbrt 2 is a **sky-blue body** (RAL 5015) between a
**near-white cant rail** and a **sapphire waist line**, then a light-grey stripe
and a **sapphire valance**; **sapphire doors**, a light-grey roof with **sapphire
roof boxes**, a light-grey GRP cab hood slanting back past the cab-side window, a
sapphire visor over the black windscreen, a sky-blue front panel with the white
ČD logo, sapphire skirt and a yellow anti-climber. A yellow stripe under the cant
marks the 1st class. The InterPanter wears the same scheme with one door per side.

## Najbrt 1.2 (`najbrt1_2`) — Panter as delivered, 2011–13

The first RegioPanters (640.001–003, 650.001–004 and ten of the twelve 440 /
640.1) still carry the transitional scheme they were delivered in. It is Najbrt 2
with five differences: **dark-grey roof boxes** (RAL 7022), a **dark-grey cap**
above the windscreen, a **sapphire diagonal wedge** under the cab-side window, and
a **wide light-grey lower band without the sapphire valance**; the lower front
corners are dark grey on some photos and sapphire on others.

## Najbrt on the 471 CityElefant

The double-decker splits the corporate colours by deck. **Najbrt 1** (028–030,
061–075): light-grey roof and upper deck (no dark band), a sky-blue band from under
the upper windows down to the lower deck, a thin sapphire stripe, light-grey lower
deck, **dark-grey skirt**, sapphire doors, a sapphire block round the cab door and
a sky-blue cab mask. **Najbrt 2** (076–083): **sapphire roof and upper-deck zone**,
a thin light line that also crosses the front above the windscreen, the sky-blue
band (now including the cab-side window), sapphire stripe, light-grey lower deck,
**sapphire skirt** and doors.

## CityElefant bílo-modro-červená (`cityelefantcervena`) — 471, 2006 scheme

The scheme the 471 got with the CityElefant name in 2006 (units 031–060 and the
older units repainted at overhaul; all seven CityElefant-liveried Bohumín units
still wear it). Silver-white body and roof; on the double-deck middle, from the top:
**light-blue** band with the upper windows, thin white line, **red** band between
the decks, white line, light-blue band with the lower windows, white line and a
**dark blue-grey skirt**. **Red doors**. Behind each cab the stack starts in a
curved swoosh ending in a red crescent, with the white "CityElefant" wordmark; the
cab front has a dark-grey mask round the windscreen. The original 1997–2006
"ledovec" (white with a royal-blue band, left service 2024) is not modelled.

| Zone        | RGB (shipped)      | Hex     |
| ----------- | ------------------ | ------- |
| Light blue  | `90, 143, 196`     | #5A8FC4 |
| Red         | `210, 71, 47`      | #D2472F |
| Silver      | `213, 215, 212`    | #D5D7D4 |
| Skirt       | `78, 90, 100`      | #4E5A64 |
| Cab mask    | `86, 91, 97`       | #565B61 |

## Stříbrno-tyrkysová (`cdpendolino`) — 680 Pendolino

Patrik Kotas's design, the only livery the 680 has ever worn (renewed in film at
the 2017–18 modernisation). **Silver-grey body**, an **anthracite window band**
edged below by a **thin yellow line** that turns up at the band ends, a
**turquoise cant-rail stripe**, a **turquoise lower band and skirt**, grey roof with
dark pantograph wells. The cab cars have an anthracite "helmet" (cab roof and
windscreen surround) and a broad yellow band sweeping forward across the nose with
the headlights, silver below it and a turquoise lower nose.

| Zone        | RGB (shipped)      | Hex     |
| ----------- | ------------------ | ------- |
| Silver      | `208, 212, 218`    | #D0D4DA |
| Turquoise   | `34, 166, 190`     | #22A6BE |
| Yellow      | `240, 194, 30`     | #F0C21E |
| Anthracite  | —                  | #3F454D |

## ČD zeleno-modro-bílá (`cdzelenomodrobila`) — 690.0 / 690.2 battery RegioPanter

The four battery units of 2024 (690.247–250, Ostrava – Veřovice). Each car is
**green at its cab end** and **sapphire at its inner end**, joined by a band of
interlocking loops, so a unit reads green – loops – navy | navy – loops – green.
Below that it is Najbrt 2: sapphire line, light-grey stripe, sapphire valance and
doors; light-grey roof with navy battery boxes, white cant rail, a yellow stripe
over the 1st class, and a two-tone green front panel under a sapphire visor.

The 15 units of the 690.0 (2026) wear the same scheme with a black-navy front panel
under the windscreen where the 690.2 is green (photos of 690 / 691 004, InnoTrans 2026).

## Jihomoravský kraj (`jihomoravskykraj`) — Moravia 530 / 550

The Moravia units owned by Jihomoravský kraj (operated by ČD) all wear one JMK
scheme: **magenta** (Pantone 1787 C, #FB5271) roof shoulders running into the cab
corners, and magenta doors; a white / light-grey body with a **black window band**
and a black skirt; over each bogie the black rises to the roof band above a tall
white panel, stepping down in 30° diagonals. The cab face is black with the white
number and the "jmk" logo, the plough edge yellow. No ČD logo and no 1st class.

## Najbrt 2 on the PESA units (844 / 847) and the GTW (848)

Same corporate colours, different split: light cantrail line (yellow over the
1st class), sky-blue window band, sapphire stripe, **light-grey lower band** and a
**sapphire bottom band** rising at the cab ends; sky-blue ČD panel and black
windscreen band on the fronts. The 848 adds a white stripe between the sapphire
roof and the sky band and carries Olomoucký kraj decals.

---

## Červeno-krémová (`cervenokremova`) — ČD 1990s scheme

The same idea on every class: **cherry-red body with one cream band at lamp
level**, running round the cab fronts, doors red. On the 842/843/943/043, 854 and
its 954/054 trailers the band sits just below the windows and is about a quarter
of the side height; the roof is light grey / stainless.

### On the 810 / 010 — ČD 1998 variant

Not the 1970s ČSD scheme with cream round the windows. The **window band, pillars, windscreen surround, doors and lower body are cherry red**; a **cream band about 600 mm high runs just below the windows**, round the whole car and across the cab fronts at lamp level (it stops at the doors). Roof light grey; plough edge yellow. Reference: 810 245 (2008), Btax 780 048.

| Zone            | RGB (shipped)      | Hex     |
| --------------- | ------------------ | ------- |
| Red             | `178, 30, 40`      | #B21E28 |
| Cream band      | `234, 222, 184`    | #EADEB8 |
| Roof            | `168, 168, 163`    | #A8A8A3 |

---

## PID červeno-modro-bílá (`pidcervenomodrobila`) — old PID scheme

The **older** PID design in horizontal zones (not the newer vertical grey-red `pidsedocervena`), carried by 810 263 (2021) and 810 289: **blue roof, visor and window band** (down to just below the sills), **white lower body** with the lamps, **red doors, bottom edge and underframe skirts**, red buffer beam, yellow plough edge. No 010 trailer wore it, so the set has no 010 in it.

| Zone            | RGB (shipped)      | Hex     |
| --------------- | ------------------ | ------- |
| Blue            | `22, 92, 172`      | #165CAC |
| White           | `236, 236, 236`    | #ECECEC |
| Red             | `218, 34, 44`      | #DA222C |

---

## Najbrt on the locomotives

The 3D models keep their colours in `tools/blendrender/kit.py` and in the paint functions of
each script (layouts checked on Commons photos of the 362, 2024–2026); the values here are those
of the paint itself, before the light of the renderer. On a locomotive the light blue reads lighter than the RAL 5015
of the units, so it has its own value.

| Zone | Colour | RGB |
| --- | --- | --- |
| Najbrt 2 upper body and cab front above the stripe; Najbrt 1.2 / 1 lower trapezoid | loco light blue (`LOCO_SKY`) | `60, 148, 214` |
| Najbrt 2 stripe at headlight level, running round both fronts | white | `236, 240, 242` |
| Najbrt 2 lower body; Najbrt 1.2 / 1 upper trapezoid | RAL 5003 sapphire (`SAPPHIRE`, shared with the units) | `30, 52, 94` |
| Najbrt 1.2 frame and roof | grey (`N12_GREY`) | `112, 116, 118` |
| Najbrt 1 body, frame and roof | white (`N1_WHITE`) | `232, 236, 238` |
| Solebar, bogies, buffer beam (all schemes) | near black (`FRAME`) | `38, 40, 43` |

- **Najbrt 2** (`najbrt2`): light blue above the white stripe, sapphire below it
  down to the solebar; grey roof gear; black windscreen surround; dark-blue ČD
  logo mid-body.
- **Najbrt 1.2** (`najbrt1_2`, "lichoběžníky"): light-grey body with a grey frame
  and roof; on each side a big sapphire trapezoid over a light-blue one, rising
  from the solebar towards one end over about the middle half of the side.
- **Najbrt 1** (`najbrt1`): as Najbrt 1.2 on a white body, frame and roof.

The older loco schemes (red-cream 704, blue-cream and red-yellow 210 / 754,
red-blue 714, orange-blue 799, green-yellow 163) are defined in the same file.

---

## DPO tyrkysová (`dpotyrkysova`) — DP Ostrava trams

DPO's design manual gives the turquoise as Pantone 312 C / RAL 5012 (screen `#1DD3FF`). Sunlit sides on photos of the Škoda 39T sample at the same hue. The roof fairings are the same paint and look lighter from above, so the roof is drawn as a sunlit tint of the body colour. Sides are one flat colour in every view, and the rounded shoulder gets one in-between step. Source of truth: `tools/busrender/dpo_palette.py` (chosen 2026-10-18 for the 39T). The trams are 3D models since January 2027 and take a darker `00A6CE`, because their light brightens it. Every turquoise tram carries the three exclamation marks of the city in white over its second door.

| Zone        | RGB              | Hex     |
| ----------- | ---------------- | ------- |
| Body        | `0, 173, 214`    | #00ADD6 |
| Roof        | `68, 193, 228`   | #44C1E4 |
| White line  | `236, 238, 238`  | #ECEEEE |
| Door frames | `228, 230, 230`  | #E4E6E6 |
| Front mask  | `26, 28, 30`     | #1A1C1E |

Since 2026-10-20 every DPO turquoise sheet (trams, buses and trolleybuses) uses this palette; the earlier dark teal roof `#007B94` is gone. The old blue-yellow scheme (`dpomodrozluta`) keeps its photographed roofs: medium blue on the Urbinos, white on the Trollino 12/15 and the SOR EBN 10.5.

---

## Havířov modrá (`havirovmodra`) — MHD Havířov, 2022+

The city scheme of the 2024–2033 contract: one azure blue over the whole body, roof, A/C units and CNG fairings included. Black window band, black glazed doors. The white city logo (three linked arches over HAVÍŘOV) sits on the lower side behind the middle door on the door side and at mid-length on the other side, with the yellow script slogan "město pro život" after it, reading left to right. As with the DPO turquoise, the roof is drawn as a sunlit tint of the body colour. Source of truth: `tools/busrender/odis_town.py`.

| Zone          | RGB              | Hex     |
| ------------- | ---------------- | ------- |
| Body          | `21, 133, 216`   | #1585D8 |
| Roof          | `63, 168, 238`   | #3FA8EE |
| Logo          | `246, 246, 246`  | #F6F6F6 |
| Slogan        | `220, 203, 16`   | #DCCB10 |

## Karviná bílo-černá (`karvinabilocerna`) — MHD Karviná SOR NS 12, 2023+

White roof and roof edge, gloss black `#16171A` from the roof edge down to just below the wheel-arch tops (windows, pillars and panels all black), white skirt, white lower front with black LED lamp pods, white rear. The white "karviná" wordmark is on the black.

## Bruntál bílá (`bruntalbila`) — MHD Bruntál

Plain white. The kraj ring sits over the rear axle in greens (`#C6DA9A`, `#A8CB6E`, `#8DBE50`), see-through pale `#DAE8BC` on the glass, and only its rear arc shows below the windows. Behind the front axle is the BRUNTÁL logo: teal `#25695D`, green `#3AA235` and light-blue `#1BA0C4` bands, then navy `#27225F` lettering.

---

## ODIS regional schemes — Moravskoslezský kraj (`VZ-ODIS-bus`)

The kraj sets no body colour for its regional contracts; each operator keeps its own scheme. Every bus carries the kraj's "základní grafický prvek" (the ring) on both sides over the rear axle, 1.5–2.3 m across, in colours that suit the scheme. Since 12/2025 new contracts get the uniform red ODIS scheme instead. Source of truth: `tools/busrender/odis.py`.

**The ring** (kraj design manual ch. 7.2 / 8.1): up to three concentric bands of twelve 30° segments. On the buses the outer band is open at the lower front quadrant, the middle band runs from the lower rear over the top to the upper front, and the inner band covers the upper half. Drawn 2.1 m across, centred 0.4 m behind the rear axle and 1.4 m up; on the glass it is tinted towards the glass so the window band still reads. Two outer tones alternate per segment, standing in for the white dividing lines.

| Colourway | Outer band | Middle | Inner | Used by |
| --------- | ---------- | ------ | ----- | ------- |
| kraj (manual) | `#B0B1B3` / `#9C9EA2` | `#C4241F` | `#084686` | Z-Group bus (`bila`) |
| reds | `#E8B49C` / `#E0927C`, top segment `#D8473F` | `#D8473F` | `#9C3B3B` | Transdev Morava (`transdev`), Transdev Slezsko Hlučínsko (`bilacervenykruh`) |
| greens | `#A8DA88` / `#7CC464` | `#22B14C` | `#1C8A3C` | Transdev Slezsko (`3csadbilozelena`, `bilazelenykruh`) |

### Transdev Morava (`transdev`)

White with a black window band and the big red Transdev figure `#D81E2C` (the IREDO `transdev` figure). On the door side it ends 0.4 m ahead of the middle door; on the other side it starts 1 m behind the front axle. On the 2018–19 SOR CN cars the step under the raised rear windows is painted black, so the band reads as one stripe.

### 3ČSAD bílo-zelená (`3csadbilozelena`) — Transdev Slezsko

The colours of the former ČSAD Havířov, Karviná and Frýdek-Místek: white body and roof, black window band, green skirt `#22B14C` up to row 2 (row 3 on the Crossway LE CITY, where the green also rises to the windows behind the front door) with a dark pinstripe `#2A2C2E` over it, green lower front and rear. The MHD sheets of Frýdek-Místek, Karviná and Orlová use the same green without the ring.

### White with a coloured ring (`bila`, `bilazelenykruh`, `bilacervenykruh`)

Plain white `#F4F4F2` with a black window band and the ring. Z-Group bus uses the kraj colourway (`bila`). Transdev Slezsko prints it green in Havířovsko (`bilazelenykruh`, also the ex-Bruntál Transdev Morava SOR CNG 12) and salmon-red in Hlučínsko (`bilacervenykruh`).

### ODIS červeno-černá (`odiscervenocerna`) — the kraj scheme from 12/2025

| Zone | RGB | Hex |
| ---- | --- | --- |
| Body, pods | `220, 6, 18` | #DC0612 |
| Roof (lit from above) | `230, 38, 44` | #E6262C |
| Ornament line, ODIS logo | `244, 244, 242` | #F4F4F2 |

Black window band and a black band under the windscreen. The white folk-ornament line runs one row under the windows (dotted at this scale, broken by the doors), and the big white ODIS logo sits two rows lower: between the front axle and the middle door on the door side, at mid-length on the other side. No ring.

### One-offs in `VZ-ODIS-bus`

- `3csadbilozelenazelenybox`: 3ČSAD white-green with the bright green CNG pod `#5CC43E` (side `#46A830`) of Transdev Slezsko's two 2014 SOR CNG 12; the A/C box behind it stays white.
- `borszlutomodra`: Z-Group's ex-BORS Břeclav SOR CN 12 63-1401. Royal blue `#355188` skirt up to the rub strip, amber `#E69928` belt under the windows, a blue strip over them, yellow front mask over a blue bumper. The kraj ring added in 2025 looks pale blue (`#DCE8F2` / `#B8D0E6`, middle `#8CB4DC`, inner `#5E8AC4`) on the only photo, so this one is unverified.

# pak128.cs motorway and street signs taken out (2026-12-23 and 28)

The twelve motorway signs of pak128.cs (`Autobahn_*`, `autobahn_*`) are replaced by the four signs of `signal-road/dalnice`
(`VZ-Signs-road.pak`), at the owner's request, and since 28 December 2026 `NoEntry`, `OneWay`, `RoundAbout` and their `_Zn` twins by the
four of `signal-road/ulice` in the same pak.

| File | What |
| --- | --- |
| `infrastructure.road_signs.orig.pak`, `road_signs.all.orig.pak`, `compat.orig.tab` | the files as they were installed |
| `infrastructure.road_signs.pak` | without the 8 `Autobahn_*` signs and the 6 street signs, 18 objects left |
| `road_signs.all.pak` | without the 4 `autobahn_*` signs and `NoEntry`, 10 objects left |
| `compat.tab` | with 18 pairs old name / new name at the end; the game reads it when it loads a save |

Both paks keep their file names, because `Minimum80` and `RoadClosed` are in both and the later file wins. All other
objects are byte for byte the original ones:

    python ../../tools/pak_drop.py infrastructure.road_signs.orig.pak infrastructure.road_signs.pak Autobahn_{Classic,Modern}_{Entrance,Exit}{,_Zn} {NoEntry,OneWay,RoundAbout}{,_Zn}
    python ../../tools/pak_drop.py road_signs.all.orig.pak road_signs.all.pak autobahn_{classic,modern}_{entrance,exit} NoEntry

Install by copying the two paks and `compat.tab` into `PAK_TARGET_DIR` together with `VZ-Signs-road.pak`; build.py doesn't touch
non-VZ files. Without the pairs in `compat.tab` a save loses its old motorway signs for good. Which old sign became which: Modern ->
Motorway, Classic -> Expressway (road for motor vehicles), all lowercase ones -> Motorway.
The street signs: `NoEntry` showed both posts and became `OneWay-NoEntry`, `NoEntry_Zn` `NoEntry`; `OneWay` and `RoundAbout` keep
their names. All of them did the same in the game (`single_way`).

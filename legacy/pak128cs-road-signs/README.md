# pak128.cs motorway signs taken out (2026-12-23)

The twelve motorway signs of pak128.cs (`Autobahn_*`, `autobahn_*`) are replaced by the four signs of `signal-road/dalnice`
(`VZ-Signs-road.pak`), at the owner's request.

| File | What |
| --- | --- |
| `infrastructure.road_signs.orig.pak`, `road_signs.all.orig.pak`, `compat.orig.tab` | the files as they were installed |
| `infrastructure.road_signs.pak` | without the 8 `Autobahn_*` signs, 24 objects left |
| `road_signs.all.pak` | without the 4 `autobahn_*` signs, 11 objects left |
| `compat.tab` | with 12 pairs old name / new name at the end; the game reads it when it loads a save |

Both paks keep their file names, because `NoEntry`, `Minimum80` and `RoadClosed` are in both and the later file wins. All other
objects are byte for byte the original ones:

    python ../../tools/pak_drop.py infrastructure.road_signs.orig.pak infrastructure.road_signs.pak Autobahn_{Classic,Modern}_{Entrance,Exit}{,_Zn}
    python ../../tools/pak_drop.py road_signs.all.orig.pak road_signs.all.pak autobahn_{classic,modern}_{entrance,exit}

Install by copying the two paks and `compat.tab` into `PAK_TARGET_DIR` together with `VZ-Signs-road.pak`; build.py doesn't touch
non-VZ files. Without the pairs in `compat.tab` a save loses its old motorway signs for good. Which old sign became which: Modern ->
Motorway, Classic -> Expressway (road for motor vehicles), all lowercase ones -> Motorway.

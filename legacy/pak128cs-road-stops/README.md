# pak128.CS road stops (patched)

`infrastructure.road_stops.orig.pak` is the pakset's own road-stop pak as installed (2016). `infrastructure.road_stops.pak` is the same file with one fix, and the one to install. Object names stay the same, so saves that use these stops keep loading.

The fix: `Zast._BUS_TSK_(novy_IS)_s_pristreskem_(modernim)_(link._doprava)_P` (the modern TSK shelter with the new-style označník, near kerb) had a disc of about 820 pixels in `#DEFFFF` behind the sign and bin in its layout 3 and layout 7 front images. `#DEFFFF` is one step off the transparent key `#E7FFFF`, so the game drew it as a pale circle. `tools/pak_erase.py` removes that colour inside each disc's rectangle and re-encodes those two images the way makeobj does. The sign, the bin, the shelter and the markings are untouched. A scan of every image in the road, tram, CZR and ODIS stop paks found no other such blob.

Rebuild (from this folder):

```
N="Zast._BUS_TSK_(novy_IS)_s_pristreskem_(modernim)_(link._doprava)_P"
python ../../tools/pak_erase.py infrastructure.road_stops.orig.pak step1.pak "$N" 3 front 44 88 86 128 --colour DEFFFF
python ../../tools/pak_erase.py step1.pak infrastructure.road_stops.pak "$N" 7 front 50 86 92 128 --colour DEFFFF
rm step1.pak
```

Install: copy `infrastructure.road_stops.pak` over the one in the pakset folder (`PAK_TARGET_DIR`).

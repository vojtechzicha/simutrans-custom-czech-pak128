# VTPsim's TSK 1970 bus stops (patched)

`FewBusStops1.orig.pak` is VTPsim's add-on as installed in the pakset since 2017: the Prague TSK
1970 bus stop with the glass shelter, the red-white pole and the bin, one object per kerb
(`Zast._BUS_TSK_s_pristreskem_(1970)_L` / `_P`). `FewBusStops1.pak` is the same file with one fix,
and the one to install. The object names stay the same, so saves that use the stop keep loading.

The fix: the `_P` object's layout 7 front image (shelter, bin and pole) carried a half-disc of
327 pixels in `#DEFFFF`, one step off the transparent key `#E7FFFF`. The game drew it as a solid
pale shape beside the pole, glowing white at night. `tools/pak_erase.py` removes it and re-encodes
that one image the way makeobj does. Every other byte of the pak is unchanged. The pole's white
patches use the same colour; they lie outside the erased rectangle and stay as they are.

Rebuild (from this folder):

```
python ../../tools/pak_erase.py FewBusStops1.orig.pak FewBusStops1.pak \
    "Zast._BUS_TSK_s_pristreskem_(1970)_P" 7 front 70 88 128 128 --colour DEFFFF
```

Install: copy `FewBusStops1.pak` over the one in the pakset folder (`PAK_TARGET_DIR`).

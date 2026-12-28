"""The ordinary road stops of the Kraj Vysočina (VZ-StationsVYS-road), after the list of the Vysočina timetable session (stations.md of 28 December 2026, orders 1 and 2): the round VDV sign alone and
with the village shelters of iredo_road.py and zlk_road.py, and the town stops of Jihlava and Třebíč with their two uprights. The signs are in signs.py, with their photographs."""
from __future__ import annotations

import signs
from iredo_road import SHELTERS, village
from pak_road import litter
from zlk_road import tiled


def _sign(name):
    return lambda tile: signs.post(tile, name)


def _jihlava(tile):
    return signs.post(tile, "jihlava") + litter(tile, signs.head(tile, off=0.17), 0.10, (120, 126, 130), z=0.2)


MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"vdv_{_g}{_e}"] = village(_sign("vdv"), None, _g, _x)
    for _n, (_f, _g) in {**SHELTERS, "tiled": (tiled, "verge")}.items():
        MODELS[f"vdv_{_n}{_e}"] = village(_sign("vdv"), _f, _g, _x)
    for _t, _s in (("jihlava", _jihlava), ("trebic", _sign("trebic"))):
        MODELS[f"vys_{_t}{_e}"] = village(_s, None, "paving", _x)
        MODELS[f"vys_{_t}_glass{_e}"] = village(_s, SHELTERS["glass"][0], "paving", _x)

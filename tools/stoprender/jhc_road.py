"""The ordinary road stops of the Jihočeský kraj (VZ-StationsJHC-road), after the list of the Jihočeský timetable session (stops_regular.md of 28 December 2026: 86 village stops seen on street view, looked at only, and photographs on
Wikimedia Commons): the round sign with the empty white middle, as it stands since the summer of 2026, alone and with the village shelters of iredo_road.py and zlk_road.py; its own are the light grey glass shelter with the blue line
and the masonry hut with an open porch."""
from __future__ import annotations

import numpy as np

import signs
from bus import EDGE
from core import Solid, sd_profile
from iredo_road import SHELTERS, box, flat_glass, inside, part, patch, village
from metro import noisy, side
from msk_road import tinted
from pak_road import nocut
from zlk_road import tiled


def sign(tile):
    return signs.post(tile, "jhc")


_grey = tinted(flat_glass, {(62, 56, 54): (206, 210, 212)})


def glass(tile):
    """The standard shelter of the kraj and of České Budějovice: thin white-grey posts, clear glass with a bright blue strip at head height, a nearly flat roof of light sheet, the long light board with the stop's name on its front edge
    (street view of Mahouš, July 2022)"""
    b0, b1 = 0.36, 0.80
    if not inside(tile, b0, b1):
        return []

    def name(ctx):
        t = (np.abs(ctx.z - 11.5) < 0.36) & (np.abs(ctx.a - 0.58) < 0.110) & (np.mod(ctx.a, 0.013) < 0.009)
        return np.where(t[:, None], np.array((52, 58, 74), float), np.array((244, 246, 246), float))
    return _grey(tile) + nocut([box(tile, (b0, 0.0225, 6.3), (b1, 0.0295, 7.1), (36, 116, 214)), box(tile, (0.455, EDGE - 0.004, 10.4), (0.705, EDGE + 0.003, 12.6), mat=name)]
                               + [box(tile, (a - 0.0025, 0.030, 6.3), (a + 0.0025, 0.098, 7.1), (36, 116, 214)) for a in (b0, b1)])


def porch(tile):
    """The masonry hut with an open porch: two plastered side walls under one flat roof that rises to the road, the front wall set back between them with its door, a small window and a bench on each side, the name over the door (street view
    of Protivín, Záboří)"""
    b0, b1, m = 0.33, 0.81, 0.57
    if not inside(tile, b0 - 0.03, b1 + 0.03):
        return []

    def rz(c):
        return 9.4 + 2.4 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def plaster(ctx):
        out = noisy((238, 230, 208), ctx, 8)
        return np.where((ctx.z < 1.7)[:, None], noisy((150, 138, 126), ctx, 12), out)

    def inner(ctx):
        out = plaster(ctx)
        s = np.abs(ctx.a - m)
        out = np.where(((s < 0.042) & (ctx.z < 7.4))[:, None], np.array((112, 70, 48), float), out)
        w = (np.abs(s - 0.125) < 0.030) & (ctx.z > 4.6) & (ctx.z < 7.2)
        out = np.where(w[:, None], np.array((76, 90, 100), float), out)
        return np.where(((np.abs(ctx.z - 8.3) < 0.5) & (s < 0.070))[:, None], np.where((np.mod(ctx.a, 0.013) < 0.008)[:, None], np.array((40, 44, 60), float), np.array((246, 246, 242), float)), out)

    def sheet(ctx):
        out = noisy((150, 146, 140), ctx, 8)
        out = np.where((np.mod(ctx.a, 0.022) < 0.007)[:, None], out - 18, out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((96, 66, 52), float), out)
    S = [patch(tile, b0 - 0.03, b1 + 0.03), box(tile, (b0, 0.0, 0), (b1, 0.052, 9.8), mat=inner), Solid(lambda p: sd_profile(p, b0 - 0.026, b1 + 0.026, -0.008, EDGE + 0.002, rz, 1.1), mat=sheet, part=side(tile))]
    for a in (b0 + 0.010, b1 - 0.010):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.011, a + 0.011, 0.0, 0.124, lambda c: 0 * np.asarray(c), 9.6), mat=plaster, **part(tile)))
    return nocut(S + [box(tile, (m + s * 0.128 - 0.056, 0.056, 2.2), (m + s * 0.128 + 0.056, 0.080, 2.9), (150, 104, 66)) for s in (-1, 1)])


KINDS = {**{k: SHELTERS[k] for k in ("timber", "leaning", "masonry", "plastered", "curved", "nameplate")}, "tiled": (tiled, "verge"), "glass": (glass, "paving"), "porch": (porch, "verge")}
MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"jhc_{_g}{_e}"] = village(sign, None, _g, _x)
    for _n, (_f, _g) in KINDS.items():
        MODELS[f"jhc_{_n}{_e}"] = village(sign, _f, _g, _x)


# České Budějovice, the city network: the two posts, alone and with the standard shelter
for _p in ("dpmcb", "dpmcb_led"):
    def _sign(tile, _p=_p):
        return signs.post(tile, _p)
    for _x in (False, True):
        MODELS[f"{_p}_sign" + ("_bs" if _x else "")] = village(_sign, None, "paving", _x)
        MODELS[f"{_p}_shelter" + ("_bs" if _x else "")] = village(_sign, glass, "paving", _x)

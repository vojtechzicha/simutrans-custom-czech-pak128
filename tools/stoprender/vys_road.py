"""The ordinary road stops of the Kraj Vysočina (VZ-StationsVYS-road), after the list of the Vysočina timetable session (stations.md of 28 December 2026, orders 1 and 2): the round VDV sign alone and
with the village shelters of iredo_road.py and zlk_road.py, and the town stops of Jihlava and Třebíč with their two uprights. The signs are in signs.py, with their photographs."""
from __future__ import annotations

import numpy as np

import signs
from core import TW, ZW, Solid, sd_box
from iredo_road import SHELTERS, inside, patch, village
from metro import noisy, side
from pak_road import litter, nocut
from zlk_road import board, tiled


def gabled(tile):
    """The closed masonry hut of the villages: cream walls on a stone foot, a doorway and a window to the road, under a tiled roof whose gable of dark boards faces the road (photos Černov, bus stop; Hojkov, autobusová zastávka (2018-08-02; 01); Kadolec - náves, zastávka)"""
    b0, b1, m, H = 0.36, 0.78, 0.57, 8.6
    if not inside(tile, b0 - 0.04, b1 + 0.04):
        return []
    w = (b1 - b0) / 2

    def rise(p):
        return H + 5.4 * np.clip(1 - np.abs(p[0] / TW - m) / (w + 0.030), 0, 1)

    def wall(ctx):
        out = noisy((242, 228, 184), ctx, 7)
        f, s = ctx.c > 0.112, ctx.a - m
        out = np.where((f & (np.abs(s + 0.075) < 0.040) & (ctx.z < 7.0))[:, None], np.array((66, 52, 44), float), out)
        out = np.where((f & (np.abs(s - 0.095) < 0.046) & (ctx.z > 3.2) & (ctx.z < 6.8))[:, None], np.array((112, 74, 50), float), out)
        out = np.where((f & (np.abs(s - 0.095) < 0.036) & (ctx.z > 3.7) & (ctx.z < 6.3))[:, None], np.array((86, 100, 108), float), out)
        out = np.where((ctx.z < 1.7)[:, None], noisy((150, 142, 132), ctx, 16), out)
        return np.where((ctx.z > H)[:, None], np.where((np.mod(ctx.a, 0.022) < 0.006)[:, None], np.array((74, 52, 42), float), np.array((98, 70, 54), float)), out)

    def tile_(ctx):
        out = noisy((186, 92, 62), ctx, 13)
        out = np.where((np.mod(ctx.z, 1.3) < 0.4)[:, None], out - 22, out)
        return np.where((np.abs(ctx.n[:, 1]) > 0.7)[:, None], np.array((92, 62, 46), float), out)
    body = Solid(lambda p: np.maximum(np.maximum(sd_box(p, (b0, 0.0, 0), (b1, 0.116, 20)), (p[2] / ZW - rise(p) + 0.2) * ZW * 0.6), -200), mat=wall, part=side(tile))
    roof = Solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - m) - w - 0.030) * TW, np.maximum(-0.008 * TW - p[1], p[1] - 0.134 * TW)), np.maximum(rise(p) - p[2] / ZW, p[2] / ZW - rise(p) - 1.0) * ZW * 0.55), mat=tile_, part=side(tile))
    return nocut([patch(tile, b0 - 0.04, b1 + 0.04), body, roof, board(tile, m, 0.118, 9.2)])


def _sign(name):
    return lambda tile: signs.post(tile, name)


def _jihlava(tile):
    return signs.post(tile, "jihlava") + litter(tile, signs.head(tile, off=0.17), 0.10, (120, 126, 130), z=0.2)


MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"vdv_{_g}{_e}"] = village(_sign("vdv"), None, _g, _x)
    for _n, (_f, _g) in {**SHELTERS, "tiled": (tiled, "verge"), "gabled": (gabled, "verge")}.items():
        MODELS[f"vdv_{_n}{_e}"] = village(_sign("vdv"), _f, _g, _x)
    for _t, _s in (("jihlava", _jihlava), ("trebic", _sign("trebic"))):
        MODELS[f"vys_{_t}{_e}"] = village(_s, None, "paving", _x)
        MODELS[f"vys_{_t}_glass{_e}"] = village(_s, SHELTERS["glass"][0], "paving", _x)

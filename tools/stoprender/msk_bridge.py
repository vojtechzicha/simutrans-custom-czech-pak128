"""The closed footbridge of Ostrava-Vítkovice (1967) as pieces of the station (owner, 28 December 2026: "it needs to go from the building"): it leaves the building at the first floor
(stations_msk.vitkovice_bridge), crosses platform 1 and its track (`over`), crosses the next track and ends in the stair hall on the island (`stairs`); the island's other half is on the far track
(`stairs_back`). The parts meet at the tiles' edges, in the middle of the tile along the track.

Photographs: Ostrava-Vítkovice (GM-00-076), (GM-00-084), (GM-00-085), (GM-00-086), (GM-00-087). Heights below are the drawn ones, in screen px (`px`), whatever a set's stretch."""
from __future__ import annotations

import numpy as np

import core
from core import Solid, TW, ZW, sd_box
from metro import noisy, side
from rail import PLAT_Z, platform

DECK, WALL, HW = 33.0, 12.6, 0.135                         # walkway height, wall height, half its width
BLUE, DARK, CREAM, WHITE, ROOF, TILE = (56, 124, 176), (40, 62, 92), (232, 224, 200), (222, 224, 220), (104, 110, 118), (226, 172, 48)


def px(z):
    """the model height that is drawn z px high"""
    return z / core.STRETCH[1]


def windows(s, z):
    """the wall of the corridor from its place along the bridge and its drawn height over the walkway: a light parapet, a band of panes in blue steel"""
    pane = (z > 5.2) & (z < 11.4)
    out = np.where(pane[:, None], np.array((150, 178, 192), float), np.array(WHITE, float))
    out = np.where((pane & (np.mod(s, 0.0625) < 0.009) | (np.abs(z - 5.0) < 0.6))[:, None], np.array(BLUE, float), out)
    return np.where(((z < 0.8) | (z > 11.8))[:, None], np.array(BLUE, float), out)


def milky(s, z):
    """the glazing of the stair hall: milky panes in a dark blue grid"""
    return np.where(((np.mod(s, 0.050) < 0.008) | (np.mod(z, 4.4) < 1.0))[:, None], np.array(DARK, float), np.array(CREAM, float))


def _roof(lo, hi, part):
    def mat(ctx):
        return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy(ROOF, ctx, 6), np.array(BLUE, float))
    return Solid(lambda p: sd_box(p, lo, hi), mat=mat, part=part, snow=True)


def corridor(c0, c1, part="front"):
    """the closed way across the track from c0 to c1"""
    a0, a1 = 0.5 - HW, 0.5 + HW

    def wall(ctx):
        return windows(np.where(np.abs(ctx.a - 0.5) > HW - 0.004, ctx.c, ctx.a), ctx.z * core.STRETCH[1] - DECK)
    return [Solid(lambda p: sd_box(p, (a0, c0, px(DECK - 2.6)), (a1, c1, px(DECK))), (92, 94, 98), part=part, snow=False),
            Solid(lambda p: sd_box(p, (a0, c0, px(DECK)), (a1, c1, px(DECK + WALL))), mat=wall, part=part, snow=False),
            _roof((a0 - 0.008, c0, px(DECK + WALL)), (a1 + 0.008, c1, px(DECK + WALL + 1.5)), part)]


def columns(cs, part, a=(0.5 - HW + 0.020, 0.5 + HW - 0.020)):
    return [Solid(lambda p, a_=a_, c=c: sd_box(p, (a_ - 0.011, c - 0.011, PLAT_Z), (a_ + 0.011, c + 0.011, px(DECK - 2.6))), BLUE, part=part, snow=False) for a_ in a for c in cs]


def over(canopy):
    """platform 1 with its roof, the footbridge passing over platform and track"""
    def model(tile):
        return canopy(tile) + corridor(0.0, 1.0) + columns((0.06, 0.30), side(tile))
    model.__dict__.update(canopy.__dict__)
    model.rooflights = None
    return model


def _hall(tile, base):
    """half of the stair hall on the island: its glazed upper floor, the stairs along the platform over a wall of yellow tiles"""
    sp = side(tile)
    w, x0, x1, b1 = 0.250, 0.05, 0.50, 0.5 + HW + 0.02          # half width, the stairs' foot and head, the hall's end
    zp = PLAT_Z * core.STRETCH[1]

    def line(p):                                               # drawn height of the steps
        return zp + (DECK - zp) * np.clip((p[0] / TW - x0) / (x1 - x0), 0, 1)

    def z_(p):
        return p[2] / ZW * core.STRETCH[1]

    def steps(p):
        lo = np.maximum(np.maximum(x0 * TW - p[0], p[0] - x1 * TW), np.maximum(-p[1], p[1] - (w - 0.012) * TW))
        return np.maximum(lo, np.maximum(z_(p) - line(p), line(p) - 2.4 - z_(p)) * 0.36)

    def step_mat(ctx):
        out = noisy((172, 174, 176), ctx, 5)
        return np.where((np.mod(ctx.a - x0, 0.026) < 0.009)[:, None], out - 48, out)

    def tiled(p):
        lo = np.maximum(np.maximum((x0 + 0.03) * TW - p[0], p[0] - (x1 + 0.02) * TW), np.maximum(-p[1], p[1] - (w - 0.004) * TW))
        return np.maximum(lo, np.maximum(z_(p) - line(p) + 1.4, -z_(p)) * 0.36)

    def tile_mat(ctx):
        out = noisy(TILE, ctx, 6)
        return np.where((np.mod(ctx.z * core.STRETCH[1], 2.6) < 0.7)[:, None], out - 26, out)

    def cheek(p):                                              # the milky side wall that follows the stairs, open at the foot
        lo = np.maximum(np.maximum((x0 + 0.10) * TW - p[0], p[0] - x1 * TW), np.abs(p[1] - (w - 0.004) * TW) - 0.45)
        return np.maximum(lo, np.maximum(z_(p) - line(p) - 10.0, line(p) + 0.6 - z_(p)) * 0.36)

    def cheek_mat(ctx):
        z = ctx.z * core.STRETCH[1] - zp - (DECK - zp) * np.clip((ctx.a - x0) / (x1 - x0), 0, 1)
        out = milky(ctx.a, z)
        return np.where((z > 9.0)[:, None], np.array(BLUE, float), out)

    def rail(p):
        lo = np.maximum(np.maximum((x0 - 0.01) * TW - p[0], p[0] - (x0 + 0.11) * TW), np.abs(p[1] - (w - 0.004) * TW) - 0.45)
        return np.maximum(lo, np.minimum(np.abs(z_(p) - line(p) - 6.0) - 0.7, np.maximum((np.abs(np.mod(p[0] / TW, 0.030) - 0.015) - 0.003) * TW, np.abs(z_(p) - line(p) - 3.0) - 3.2)) * 0.36)

    def wall(ctx):
        return milky(np.where(ctx.c > w - 0.004, ctx.a, ctx.c), ctx.z * core.STRETCH[1] - DECK)
    top = px(DECK + WALL)
    S = [platform(tile, base=base, tactile=False),
         Solid(steps, mat=step_mat, part=sp, snow=False), Solid(tiled, mat=tile_mat, part=sp, snow=False), Solid(cheek, mat=cheek_mat, part=sp, snow=False), Solid(rail, BLUE, part=sp, snow=False),
         Solid(lambda p: sd_box(p, (x1, 0.0, px(DECK - 2.6)), (b1, w, px(DECK))), (92, 94, 98), part=sp, snow=False),
         Solid(lambda p: sd_box(p, (x1 - 0.06, 0.0, px(DECK)), (b1, w, top)), mat=wall, part=sp, snow=False), _roof((x1 - 0.075, 0.0, top), (b1 + 0.010, w + 0.010, px(DECK + WALL + 1.5)), sp)]
    return S + columns((w - 0.025,), sp, (0.545, b1 - 0.020))


def stairs(base, back=False):
    """the island's half beside the track the footbridge crosses; back: the other half, whose track it does not cross"""
    def model(tile):
        return _hall(tile, base) + ([] if back else corridor(0.240, 1.0))
    model.island = True
    return model

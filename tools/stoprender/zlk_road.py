"""The ordinary road stops of the Zlínský kraj (group StationsZLK, road): the sign of IDZK alone or with the village
shelters of the kraj, and the city stop of Zlín and Otrokovice (DSZO). Put together by `village` of iredo_road.py, which also
lends the glass, tilted, arched and timber shelters.

After Wikimedia Commons photographs looked at on 2026-12-22 (48 stops from the categories "Bus shelters in Zlín / Vsetín /
Uherské Hradiště / Kroměříž District" and "Bus stop signs in Zlín Region"); the files are named per part.
"""
from __future__ import annotations

import numpy as np

from bus import EDGE, SIGN_C
from core import Solid, TW, sd_box, sd_profile
from iredo_road import GLASS, TUBE, arched, box, disc, flat_glass, inside, part, patch, tilted, timber, village
from metro import ends, noisy, side
from pak_road import INK, PAVE_Z, SIGNW, litter, nocut, square

IDZK_BLUE, CASE_BLUE = (24, 78, 186), (36, 48, 170)
DSZO_BLUE = (26, 66, 158)
TILES = (166, 74, 56)


# ----------------------------------------------------------------- signs
def idzk_post(tile, a=0.18, c=SIGN_C):
    """The sign of IDZK: a blue square with a white field and the blue Z whose diagonal is striped, on one galvanised tube; at chest
    height the tall case with a dark blue head over white timetables (photos Označník IDZK; Tlumačov (ZL), zastávka Holešovská
    směr Otrokovice)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a - 0.03 <= a + 0.03 <= a1:
        return []
    hw, r, z0 = 0.034, 1.9, 12.4

    def sign(ctx):
        s, z = (ctx.a - a) / hw, (ctx.z - z0) / r
        out = np.tile(np.array(IDZK_BLUE, float), (ctx.z.size, 1))
        field = (np.abs(s) < 0.68) & (np.abs(z) < 0.70)
        out = np.where(field[:, None], np.array(SIGNW, float), out)
        bar_ = field & (np.abs(np.abs(z) - 0.42) < 0.13) & (np.abs(s) < 0.48)
        diag = field & (np.abs(s - z * 0.8) < 0.20) & (np.abs(z) < 0.42)
        return np.where((bar_ | diag)[:, None], np.array(IDZK_BLUE, float), out)

    def case(ctx):
        z = ctx.z
        out = np.tile(np.array(CASE_BLUE, float), (z.size, 1))
        sheet = (np.abs(ctx.a - a) < 0.014) & (((z > 4.0) & (z < 5.4)) | ((z > 5.8) & (z < 7.2)))
        out = np.where(sheet[:, None], np.array((226, 230, 236), float), out)
        return np.where(((np.abs(z - 8.0) < 0.22) & (np.abs(ctx.a - a) < 0.012))[:, None], np.array((206, 212, 232), float), out)
    return nocut([box(tile, (a - 0.0045, c - 0.0045, 0), (a + 0.0045, c + 0.0045, 13.8), TUBE),
                  box(tile, (a - hw, c - 0.005, z0 - r), (a + hw, c + 0.009, z0 + r), mat=sign), box(tile, (a - 0.019, c - 0.005, 3.6), (a + 0.019, c + 0.009, 8.6), mat=case)])


def dszo_post(tile, a=0.18, c=SIGN_C - 0.002):
    """Zlín and Otrokovice (DSZO): the blue frame of two posts, the blue square with bus and trolleybus on top, the white plate
    with the name and the line numbers, the large timetable case, a blue foot panel, a grey bin beside it (photos Zlín, zastávka
    Poliklinika, sloupek; Otrokovice, zastávka Kvítkovice, Zlínská (01); Zlín, Malenovice, zastávka U Mlýna, zastávkový sloupek)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a - 0.03 <= a + 0.08 <= a1:
        return []
    hw = 0.030

    def mat(ctx):
        s, z = ctx.a - a, ctx.z
        out = np.tile(np.array(DSZO_BLUE, float), (z.size, 1))
        out = square(ctx, out, a, 13.0, 1.5, hw)
        plate = (z > 8.9) & (z < 11.2) & (np.abs(s) < hw - 0.003)
        out = np.where(plate[:, None], np.array(SIGNW, float), out)
        out = np.where((plate & (np.abs(z - 10.7) < 0.22) & (np.abs(s) < hw * 0.6))[:, None], np.array(INK, float), out)
        num = plate & (z < 10.2) & (np.mod(z, 0.62) < 0.34) & (np.mod(s + hw, 0.015) > 0.006)
        out = np.where(num[:, None], np.array((44, 62, 128), float), out)
        case = (z > 4.4) & (z < 8.0) & (np.abs(s) < hw - 0.005)
        out = np.where(case[:, None], np.array((228, 230, 230), float), out)
        return np.where((case & (np.mod(z, 0.95) < 0.35))[:, None], np.array((178, 184, 190), float), out)
    S = [box(tile, (a - hw, c - 0.006, 4.0), (a + hw, c + 0.006, 14.5), mat=mat), box(tile, (a - hw, c - 0.005, 0), (a + hw, c + 0.005, 2.0), DSZO_BLUE)]
    for s in (-1, 1):
        S.append(box(tile, (a + s * (hw - 0.004) - 0.004, c - 0.006, 0), (a + s * (hw - 0.004) + 0.004, c + 0.006, 5.0), DSZO_BLUE))
    return nocut(S + litter(tile, a + 0.062, c - 0.006, (150, 156, 160), z=0.4))


# ----------------------------------------------------------------- shelters
def board(tile, a, c, z, text=(60, 62, 66), w=0.075, h=0.85):
    """the village's name on a white board"""
    def mat(ctx):
        out = np.tile(np.array((242, 242, 238), float), (ctx.z.size, 1))
        ink = (np.abs(ctx.z - z) < h * 0.36) & (np.abs(ctx.a - a) < w * 0.78) & (np.mod(ctx.a, 0.012) < 0.008)
        return np.where(ink[:, None], np.array(text, float), out)
    return box(tile, (a - w, c - 0.003, z - h), (a + w, c + 0.004, z + h), mat=mat)


def tiled(tile):
    """The walled hut of Slovácko and Valašsko: cream plastered back and sides, open in front, under a gable roof of red tiles with
    a timber eave, a brown bench, the name on a board (photos Bylnice, zastávka rozcestí 1; Chvalčov, zastávka Lhotka; Němetice,
    zastávka; Němčice (KM), zastávka; Hostětín, zastávka)"""
    b0, b1, ridge = 0.34, 0.80, 0.066
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 13.8 - 4.6 * np.abs(np.asarray(c) - ridge) / 0.080

    def plaster(ctx):
        out = noisy((236, 226, 196), ctx, 8)
        return np.where((ctx.z < 1.8)[:, None], noisy((168, 150, 132), ctx, 10), out)

    def tiles(ctx):
        up = ctx.n[:, 2] > 0.2
        out = noisy(TILES, ctx, 14)
        out = np.where((np.mod(ctx.c, 0.016) < 0.005)[:, None], out - 22, out)
        return np.where(up[:, None], out, np.array((120, 78, 52), float))
    S = [patch(tile, b0 - 0.03, b1 + 0.03), box(tile, (b0, 0.0, 0), (b1, 0.014, 9.6), mat=plaster),
         Solid(lambda p: sd_profile(p, b0 - 0.026, b1 + 0.026, -0.010, EDGE, rz, 0.9), mat=tiles, part=side(tile))]
    for a in (b0 + 0.007, b1 - 0.007):                   # the gable walls up into the roof
        S.append(Solid(lambda p, a=a: np.maximum(sd_profile(p, a - 0.008, a + 0.008, 0.0, 0.112, lambda c: 0 * c, 9.2), -200), mat=plaster, **part(tile)))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.008, a + 0.008, 0.004, 0.128, lambda c: rz(c) - 3.0, 3.0), mat=plaster, **part(tile)))
    S += [box(tile, (b0 - 0.020, EDGE - 0.010, 8.6), (b1 + 0.020, EDGE - 0.002, 9.5), (118, 74, 48)), box(tile, (b0 + 0.03, 0.018, 2.4), (b1 - 0.03, 0.044, 3.0), (126, 82, 54)),
          board(tile, (b0 + b1) / 2, EDGE + 0.001, 10.0)]
    return nocut(S)


def block(tile):
    """The flat-roofed waiting house of the 1970s: a light plastered block with an open ochre bay and two tall windows, a thin
    roof plate reaching over the pavement, the name on the wall (photos Bánov, zastávka náměstí 1; Tupesy, zastávka; Drslavice
    (UH), zastávka směr UB)"""
    b0, b1 = 0.30, 0.84
    if not inside(tile, b0, b1):
        return []

    def wall(ctx):
        out = noisy((232, 226, 212), ctx, 7)
        front = ctx.c > 0.092
        for s0 in (0.60, 0.70):
            w = front & (ctx.a > s0) & (ctx.a < s0 + 0.060) & (ctx.z > 2.4) & (ctx.z < 8.0)
            out = np.where((w & (np.abs(ctx.a - s0 - 0.030) > 0.003))[:, None], np.array((92, 112, 126), float), out)
        return np.where((ctx.z < 1.0)[:, None], out - 46, out)

    def bay(ctx):
        return np.where((ctx.c < 0.006)[:, None], noisy((226, 220, 206), ctx, 7), noisy((206, 146, 88), ctx, 10))   # cream outside

    def top(ctx):
        return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((150, 146, 140), ctx, 8), np.array((116, 84, 64), float))
    S = [patch(tile, b0 - 0.03, b1 + 0.03), box(tile, (0.545, 0.0, 0), (b1, 0.098, 10.0), mat=wall), box(tile, (b0, 0.0, 0), (0.56, 0.014, 10.0), mat=bay),
         box(tile, (b0, 0.0, 0), (b0 + 0.018, 0.098, 10.0), mat=wall), box(tile, (b0 - 0.030, -0.004, 10.0), (b1 + 0.030, EDGE, 11.0), mat=top, snow=True),
         box(tile, (b0 + 0.04, 0.018, 2.4), (0.52, 0.044, 3.0), (110, 74, 50)), board(tile, 0.69, 0.100, 9.1, text=(40, 74, 150), h=0.62)]
    return nocut(S)


def steel_box(col, sheet=(232, 234, 232), name=None):
    """The steel box in one strong colour: posts and low panels in it, milky panes above, a flat light roof with a deep edge and
    the old round stop sign on it (photos Zádveřice, zastávka směr Vizovice, green; Bystřička, zastávka OÚ and Doubravy, yellow;
    Bořenovice, zastávka, blue)"""
    def shelter(tile):
        b0, b1 = 0.36, 0.80
        if not inside(tile, b0, b1):
            return []
        dark = tuple(int(v * 0.86) for v in col)
        S = [box(tile, (b0 - 0.018, 0.006, 9.6), (b1 + 0.018, EDGE, 11.4), sheet, snow=True), box(tile, (b0, 0.016, 4.6), (b1, 0.020, 9.6), (206, 216, 206), glass=0.42),
             box(tile, (b0, 0.014, 1.0), (b1, 0.022, 4.6), dark)]
        for a in np.linspace(b0, b1, 4):
            S.append(box(tile, (a - 0.006, 0.010, PAVE_Z), (a + 0.006, 0.026, 9.8), col))
        for a in (b0, b1):
            S += [box(tile, (a - 0.003, 0.020, 4.6), (a + 0.003, 0.094, 9.6), (206, 216, 206), glass=0.42), box(tile, (a - 0.004, 0.018, 1.0), (a + 0.004, 0.096, 4.6), dark),
                  box(tile, (a - 0.006, 0.090, PAVE_Z), (a + 0.006, 0.104, 9.8), col)]
        S.append(box(tile, (b0 + 0.05, 0.036, 2.6), (b1 - 0.05, 0.064, 3.2), (136, 98, 66)))
        return nocut(S + [disc(tile, b0 + 0.10, EDGE + 0.004, 11.0, r=2.7)])
    return shelter


STEEL = {"green": (26, 142, 96), "yellow": (232, 190, 40), "blue": (44, 92, 176)}
SHELTERS = {"glass": (flat_glass, "paving"), "tilted": (tilted, "paving"), "arched": (arched, "paving"), "timber": (timber, "verge"), "tiled": (tiled, "verge"),
            "block": (block, "verge"), **{"steel_" + k: (steel_box(v), "paving") for k, v in STEEL.items()}}
MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"idzk_{_g}{_e}"] = village(idzk_post, None, _g, _x)
    for _n, (_f, _g) in SHELTERS.items():
        MODELS[f"idzk_{_n}{_e}"] = village(idzk_post, _f, _g, _x)
    MODELS["dszo" + _e] = village(dszo_post, None, "paving", _x)
    MODELS["dszo_glass" + _e] = village(dszo_post, lambda t: flat_glass(t, True), "paving", _x)

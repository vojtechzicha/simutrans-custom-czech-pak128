"""Bus stations of the Jihočeský kraj (group StationsJHC): Tábor, and the ordinary roof of six towns in three colours. After the list of the Jihočeský timetable session (stations_road.md nos. 7 and 8; 28 December 2026) and the photographs on
Wikimedia Commons named per model; street views were looked at only."""
from __future__ import annotations

import numpy as np

import bus
import signs
from bus import EDGE, every
from core import Solid, sd_box, sd_capsule, sd_profile
from hkk import bar
from metro import ends, noisy, side
from pak_road import nocut
from zlk_st import clear


def slope(post, beam, sheet, base, band, bench, rail=None):
    def model(tile):
        """One row of square steel posts with two slanting arms, on them one slope of corrugated sheet, higher towards the lane (photos Dačice, bus station; Autobusové nádraží, Prachatice (01); Kaplice, Tržní, bus station (2025) 01)"""
        a0, a1, sp = *ends(tile, 0.02), side(tile)

        def rz(c):
            return 12.8 + 2.8 * np.clip(np.asarray(c) / EDGE, 0, 1)

        def top(ctx):
            out = noisy(sheet, ctx, 6)
            out = np.where((np.mod(ctx.a, 0.026) < 0.010)[:, None], out - 14, out)
            return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(beam, float), out)
        S = [bus.platform(tile, base, band, joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.008, rz, 0.8), mat=top, part=sp), bar(tile, (a0, EDGE + 0.002, 14.4), (a1, EDGE + 0.010, 16.2), beam)]
        P = []
        for a in every(tile, 1 / 2, 1 / 4):
            P += [bar(tile, (a - 0.012, 0.044, bus.PLAT_Z), (a + 0.012, 0.068, 12.4), post), Solid(lambda p, a=a: sd_capsule(p, (a, 0.056, 10.4), (a, 0.128, 14.4), 0.8), post, sp, snow=False), Solid(lambda p, a=a: sd_capsule(p, (a, 0.056, 10.4), (a, 0.006, 12.8), 0.8), post, sp, snow=False)]
        if rail:
            P += [bar(tile, (a0 + 0.02, 0.004, z - 0.22), (a1 - 0.02, 0.009, z + 0.22), rail) for z in (3.4, 5.2)]
        return S + nocut(P) + bus.furniture(tile, bench=bench)
    return model


GREY, LIGHT, DARK, BROWN = (166, 172, 176), (186, 190, 190), (56, 62, 74), (122, 62, 48)
MODELS = {
    "jhc_bus_tabor": signs.signed(clear(slope(LIGHT, (196, 52, 46), (178, 182, 182), (170, 166, 160), (170, 166, 160), (150, 116, 80), rail=(150, 156, 160)), (196, 200, 200)), "tabor"),
    "jhc_bus_dark": signs.signed(clear(slope(DARK, DARK, (74, 80, 92), (164, 160, 154), (164, 160, 154), (120, 92, 70), rail=(56, 62, 74)), (96, 102, 112)), "jhc"),
    "jhc_bus_light": signs.signed(clear(slope(GREY, GREY, (182, 186, 186), (172, 168, 162), (178, 86, 74), (140, 104, 74)), (200, 204, 204)), "jhc"),
    "jhc_bus_brown": signs.signed(clear(slope(BROWN, BROWN, (160, 160, 156), (168, 162, 154), (168, 162, 154), (140, 100, 70), rail=BROWN), (180, 180, 176)), "jhc"),
}

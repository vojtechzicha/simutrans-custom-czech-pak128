"""Bus stations of the Jihočeský kraj (group StationsJHC): Tábor, and the ordinary roof of six towns in three colours. After the list of the Jihočeský timetable session (stations_road.md nos. 7 and 8; 28 December 2026) and the photographs on
Wikimedia Commons named per model; street views were looked at only."""
from __future__ import annotations

import numpy as np

import bus
import signs
from bus import EDGE, every
from core import TW, ZW, Solid, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
import core
from kvk import bar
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


# ---------------------------------------------------------------------- the sail roofs
def sails(cloth, frame, base, n, wall):
    def model(tile):
        """České Budějovice, the bus station on the roof of the Mercury centre: a row of pointed folds of light cloth side by side, each about a bus wide, its outer end pulled up, hung on a grey steel frame, behind them the low hall with its glass front, bright blue railings (photos Autobusové
        nádraží České Budějovice (01); Autobusové nádraží OC Mercury České Budějovice; Nátěr IDESKA); its sister in Český Krumlov is white, each fold ends in a grey cap, behind it a low concrete wall with timber benches, all in granite setts (photos Český Krumlov, autobusové nádraží (1); Boehmisch
        Krumau 2021-06-05 Autobusove nadrazi obr 01)"""
        a0, a1, sp = *ends(tile, 0.0), side(tile)

        def h(a, c):
            u = np.clip(c / EDGE, 0, 1)
            t = 1 - np.abs(np.mod(a * n, 1.0) - 0.5) * 2                                  # 0 in the valley between two folds, 1 on the ridge
            return 11.4 + 1.6 * u + t ** 1.4 * (1.6 + 5.2 * u ** 1.5)

        def fold(p):
            a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
            t = 1 - np.abs(np.mod(a * n, 1.0) - 0.5) * 2
            out = EDGE * (0.86 + 0.16 * t)
            k = np.abs(z - h(a, c)) - 0.55
            return np.maximum(np.maximum((a0 - a) * TW, (a - a1) * TW), np.maximum(np.maximum(-c, c - out) * TW, k * ZW * 0.34))

        def mat(ctx):
            t = 1 - np.abs(np.mod(ctx.a * n, 1.0) - 0.5) * 2
            o = noisy(cloth, ctx, 3)
            half = np.mod(ctx.a * n, 1.0) < 0.5
            o = np.where(half[:, None], o, o - 22)                                      # the two slopes of a fold
            o = np.where((t < 0.10)[:, None], o - 30, o)
            return np.where((ctx.c > EDGE * (0.84 + 0.16 * t))[:, None], o - 16, o)
        S = [bus.platform(tile, base, (206, 198, 160) if wall == "hall" else (182, 176, 166), joints=0.03), Solid(fold, mat=mat, part=sp)]
        P = []
        for i in range(n):
            a = (i + 0.5) / n
            if a0 < a < a1:
                P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.100, 0.0070, bus.PLAT_Z, h(np.array(a), 0.100) - 0.3), frame, sp, snow=False)]
                if wall == "wall":
                    P += [Solid(lambda p, a=a: sd_cyl_z(p, a, EDGE - 0.006, 0.0095, float(h(np.array(a), EDGE)) - 0.4, float(h(np.array(a), EDGE)) + 1.0), (120, 126, 132), sp, snow=False)]
                else:
                    P += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.030, 15.0), (a, 0.120, 19.4), 0.45), frame, sp, snow=False)]
        if wall == "hall":
            top = 4.4 if tile.near else 9.6

            def hall(ctx):
                o = noisy((198, 202, 204), ctx, 4)
                g = (ctx.z > 3.4) & (ctx.z < 7.8)
                o = np.where(g[:, None], np.array((58, 70, 82), float), o)
                return np.where((g & (np.mod(ctx.a, 0.060) < 0.007))[:, None], np.array((170, 176, 180), float), o)
            P += [bar(tile, (a0, 0.000, bus.PLAT_Z), (a1, 0.012, top), mat=hall)] + [bar(tile, (a0 + 0.04, 0.128, z - 0.24), (a0 + 0.36, 0.133, z + 0.24), (44, 92, 196)) for z in (3.6, 5.2)]
        else:
            P += [bar(tile, (a0 + 0.02, 0.006, bus.PLAT_Z), (a1 - 0.02, 0.020, 5.2), (176, 172, 164)), bar(tile, (a0 + 0.10, 0.022, 3.4), (a1 - 0.10, 0.040, 4.0), (150, 108, 70))]
        return S + nocut(P) + ([] if wall == "wall" else bus.furniture(tile, bench=(120, 128, 136)))
    return model


def strakonice(tile):
    """Strakonice, the terminal beside the station: one big flat roof with a wide dark grey sloping edge of sheet over the lanes, on heavy raw concrete pillars that widen towards the top, black boards with white numbers, benches with orange seats (photos Strakonice, autobusové nádraží (1); Strakonice, nové
    autobusové nádraží 01)"""
    far = core.Tile(tile.layout & 7)
    a0, a1 = ends(far, 0.0)
    CONC, sp = (190, 184, 174), side(far)
    S = [bus.platform(far, (150, 150, 150), (196, 194, 188), joints=0.045)]

    def pillar(p, a):
        x, c, z = p[0] / TW - a, p[1] / TW - 0.050, p[2] / ZW
        w = 0.022 + 0.034 * np.clip(z / 17.0, 0, 1)
        return np.maximum(np.maximum((np.abs(x) - w) * TW, (np.abs(c) - 0.020) * TW) * 0.95, np.maximum(bus.PLAT_Z - z, z - 17.2) * ZW)
    for a in every(far, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: pillar(p, a), mat=lambda ctx: noisy(CONC, ctx, 9), part=sp))
        S.append(Solid(lambda p, a=a: sd_box(p, (a + 0.070, 0.090, 10.0), (a + 0.125, 0.095, 13.4)), mat=lambda ctx, a=a: np.where(((np.abs(np.abs(ctx.a - a - 0.0975) - 0.008) < 0.005) & (np.abs(ctx.z - 11.7) < 1.1))[:, None], np.array((244, 244, 240), float), np.array((30, 32, 36), float)), part=sp, snow=False))
    S += bus.furniture(far, bench=(226, 122, 48), legs=(120, 122, 124))
    out = S + mirrored(S, part="front")

    def slab(ctx):
        up = ctx.n[:, 2] > 0.7
        return np.where(up[:, None], noisy((128, 130, 132), ctx, 7), np.where((np.mod(ctx.a, 0.10) < 0.007)[:, None], np.array((70, 74, 78), float), np.array((92, 96, 102), float)))
    out.append(Solid(lambda p: sd_box(p, (0.0, 0.0, 17.0), (1.0, 1.0, 20.0)), mat=slab, part="front"))
    return out


MODELS.update({
    "jhc_bus_mercury": signs.signed(clear(sails((226, 222, 210), (136, 142, 146), (188, 184, 174), 3, "hall"), (238, 236, 226), panes=True), "number", _1=(30, 62, 140)),
    "jhc_bus_krumlov": signs.signed(clear(sails((244, 245, 245), (150, 156, 160), (166, 162, 156), 3, "wall"), (248, 249, 249), panes=True), "jhc"),
    "jhc_bus_pisek": signs.signed(clear(slope(LIGHT, (150, 156, 160), (182, 186, 186), (198, 196, 190), (190, 92, 76), (140, 104, 74)), (200, 204, 204)), "jhc"), "jhc_bus_strakonice": strakonice})
road_ = lambda m, **k: (setattr(m, "road", True), setattr(m, "rooflights", k))
road_(strakonice, lo=0.06, hi=0.60, zmin=16.0, tint=(176, 178, 180))

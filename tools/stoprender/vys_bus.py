"""Bus stations and big stops of the Kraj Vysočina (group StationsVYS) and the platform of Jihlava město, after the list of the Vysočina timetable session (stations.md of 28 December 2026) and the photographs named
per model. -L the far kerb, -P the near one, where back walls are only a low foot, so the bus shows."""
from __future__ import annotations

import numpy as np

import bus
from bus import EDGE, KERB, every, setts
from core import Solid, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side
from pak_road import nocut
from rail import CAN_C, open_platform, platform
import signs

PZ = bus.PLAT_Z
GLASS = (190, 208, 212)


def bar(tile, lo, hi, col=None, mat=None, glass=0.0, snow=False):
    return Solid(lambda p: sd_box(p, lo, hi), col or (160, 160, 160), side(tile), glass, mat, snow)


def rods(tile, a, c, r, z0, z1, col):
    return Solid(lambda p: sd_cyl_z(p, a, c, r, z0, z1), col, side(tile), snow=False)


def tree(tile, a, c):
    """a young tree in its timber frame"""
    def leaves(p):
        from core import TW, ZW
        return np.sqrt(((p[0] - a * TW) / 1.0) ** 2 + ((p[1] - c * TW) / 1.0) ** 2 + ((p[2] - 17.0 * ZW) / 1.5) ** 2) - 3.6
    S = [rods(tile, a, c, 0.004, PZ, 14.0, (112, 88, 66)), Solid(leaves, mat=lambda ctx: noisy((86, 128, 62), ctx, 44), part=side(tile), snow=True)]
    for da in (-0.026, 0.026):
        S.append(bar(tile, (a + da - 0.004, c - 0.004, PZ), (a + da + 0.004, c + 0.004, 7.6), (188, 140, 86)))
    S.append(bar(tile, (a - 0.030, c - 0.004, 6.4), (a + 0.030, c + 0.004, 7.4), (188, 140, 86)))
    return nocut(S)


YELLOW_PAVE, RED_BAND, SETTS = (198, 172, 130), (166, 84, 72), (128, 126, 122)


def zdar_wall(tile):
    """Žďár nad Sázavou, the pavement along the wall: a long thin flat roof with a grey edge on square grey concrete pillars before a dark tiled wall, yellow-brown paving with a red strip, lanes in grey setts (photo
    Autobusové a vlakové nádraží, 2022; vlakemjednoduse.cz, September 2024, 14 and 17, looked at only)"""
    a0, a1 = ends(tile, 0.02)

    def wall(ctx):
        out = noisy((82, 74, 72), ctx, 8)
        out = np.where(((np.mod(ctx.a, 0.030) < 0.005) | (np.mod(ctx.z, 1.6) < 0.3))[:, None], out + 16, out)
        door = (np.abs(ctx.a - 0.70) < 0.075) & (ctx.z < 9.0) & (ctx.z > PZ)
        return np.where(door[:, None], np.where((np.mod(ctx.a - 0.625, 0.050) < 0.007)[:, None], np.array((186, 190, 190), float), np.array((104, 126, 132), float)), out)
    roof = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((164, 164, 160), ctx, 6), np.array((132, 134, 136), float))
    S = [bus.platform(tile, YELLOW_PAVE, RED_BAND, joints=0.03), setts(tile, KERB, 0.31, SETTS), bar(tile, (a0, -0.005, 0), (a1, 0.014, 3.0 if tile.near else 13.6), mat=wall),
         bar(tile, (a0, -0.01, 13.6), (a1, EDGE, 14.9), mat=roof, snow=True)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.016, 0.092, PZ), (a + 0.016, 0.116, 13.7), (166, 168, 168)))
    return S + signs.stand(tile, "number", _1=(70, 74, 80)) + bus.furniture(tile, bench=(146, 84, 66))


def zdar_island(tile):
    """Žďár nad Sázavou, the islands: a long row of dark grey steel shelters with glass backs under one thin, softly curved roof, red-brown benches (the same photographs)"""
    a0, a1 = ends(tile, 0.04)
    dark = (74, 80, 88)

    def rz(c):
        return 11.0 + 2.0 * np.sqrt(np.clip(1 - ((np.asarray(c) - 0.070) / 0.092) ** 2, 0, 1))
    roof = lambda ctx: np.where(((np.mod(ctx.a, 1 / 8) < 0.010) | (ctx.c > EDGE - 0.010) | (ctx.c < 0.010))[:, None], np.array(dark, float), noisy((150, 156, 160), ctx, 5))
    S = [bus.platform(tile, YELLOW_PAVE, RED_BAND, joints=0.03), setts(tile, KERB, 0.31, SETTS), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, rz, 0.8), mat=roof, part=side(tile), glass=0.10)]
    S.append(bar(tile, (a0, 0.010, PZ + 0.8), (a1, 0.014, 10.6), GLASS, glass=0.55))
    for z in (PZ + 1.0, 10.4):
        S.append(bar(tile, (a0, 0.008, z - 0.35), (a1, 0.016, z + 0.35), dark))
    for a in every(tile, 1 / 8, 1 / 16):
        S.append(bar(tile, (a - 0.005, 0.006, PZ), (a + 0.005, 0.018, 11.8), dark))
    for a in every(tile, 1 / 4, 1 / 8):
        S.append(bar(tile, (a - 0.004, 0.012, 9.6), (a + 0.004, 0.124, 10.6), dark))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (a - 0.12, 0.030, PZ + 1.8), (a + 0.12, 0.056, PZ + 2.4), (146, 84, 66)))
    return nocut(S[3:]) + S[:3] + signs.stand(tile, "number", _1=(70, 74, 80))


def jihlava_mesto_bus(tile):
    """Jihlava město, the forecourt: pale paving with dark strips, a dark steel shelter like a flat Y (one wall in the middle of the island, a wing rising to each side, here the half over this kerb), timber benches,
    young trees in timber frames (vlakemjednoduse.cz, July 2026, 05 and 14, looked at only)"""
    dark = (62, 66, 72)
    a0, a1 = ends(tile, 0.02)

    def rz(c):
        return 10.4 + 2.4 * np.clip(np.asarray(c) / EDGE, 0, 1)
    S = [bus.platform(tile, (196, 194, 188), (98, 98, 98), joints=0.03)]
    if a0 <= 0.14 and 0.66 <= a1:
        S += nocut([Solid(lambda p: sd_profile(p, 0.16, 0.64, -0.005, EDGE + 0.004, rz, 0.9), mat=lambda ctx: np.where((np.mod(ctx.a - 0.16, 0.12) < 0.008)[:, None], np.array((92, 98, 104), float), noisy(dark, ctx, 4)), part=side(tile)),
                    bar(tile, (0.18, 0.0, PZ), (0.62, 0.012, 3.6 if tile.near else 10.6), mat=lambda ctx: np.where(((ctx.z > 3.4) & (np.mod(ctx.a - 0.18, 0.11) > 0.010))[:, None], np.array((132, 152, 160), float), np.array(dark, float))),
                    bar(tile, (0.22, 0.020, PZ + 1.7), (0.58, 0.050, PZ + 2.4), (176, 122, 78))])
        for a in (0.19, 0.40, 0.61):
            S += nocut([Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.0, EDGE - 0.02, lambda c: rz(c) - 0.8, 1.0), dark, side(tile), snow=False), bar(tile, (a - 0.007, 0.0, PZ), (a + 0.007, 0.016, 10.4), dark)])
    if a0 <= 0.76 and 0.90 <= a1:
        S += tree(tile, 0.82, 0.045)
    return S + signs.stand(tile, "plain", _1=(52, 56, 62))


def trebic_terminal(tile):
    """Třebíč, the terminal at the railway station: shelters with a flat V-shaped roof, a dark steel edge, translucent panels and timber ribs on two dark posts with a long bench between them, young trees, blue tube
    railings behind (photo Třebíč, žel. st., stanoviště 1 - 5, 2016; vlakemjednoduse.cz, August 2021, 05, looked at only)"""
    dark, blue = (62, 66, 74), (34, 92, 186)
    a0, a1 = ends(tile, 0.02)
    cm = 0.066

    def rz(c):
        return 11.2 + 1.7 * np.abs(np.asarray(c) - cm) / 0.076

    def pane(ctx):
        out = noisy((196, 204, 198), ctx, 4)
        out = np.where((np.mod(ctx.a - 0.20, 0.0633) < 0.012)[:, None], np.array((168, 122, 80), float), out)
        edge = (ctx.a < 0.214) | (ctx.a > 0.646) | (ctx.c < 0.002) | (ctx.c > EDGE - 0.004) | (np.abs(ctx.c - cm) < 0.006)
        return np.where((edge | (ctx.n[:, 2] < 0.4))[:, None], np.array(dark, float), out)
    S = [bus.platform(tile, (176, 170, 160), None, joints=0.03), setts(tile, KERB, 0.31, (168, 156, 128))]
    R = [bar(tile, (a0, 0.000, z - 0.3), (a1, 0.006, z + 0.3), blue) for z in (4.2, 6.4)] + [bar(tile, (a - 0.004, 0.0, PZ), (a + 0.004, 0.007, 6.7), blue) for a in every(tile, 1 / 8, 1 / 16)]
    if a0 <= 0.18 and 0.68 <= a1:
        R += [Solid(lambda p: sd_profile(p, 0.20, 0.66, -0.010, EDGE + 0.004, rz, 0.9), mat=pane, part=side(tile)), bar(tile, (0.29, 0.054, PZ + 1.8), (0.57, 0.080, PZ + 2.5), (176, 126, 82))]
        for a in (0.28, 0.58):
            R.append(bar(tile, (a - 0.009, cm - 0.009, PZ), (a + 0.009, cm + 0.009, 11.3), dark))
    S += nocut(R)
    if a0 <= 0.76 and 0.92 <= a1:
        S += tree(tile, 0.83, 0.050)
    return S + signs.stand(tile, "trebic_stand")


def havlickuv_brod_bus(tile):
    """Havlíčkův Brod, Dopravní terminál: long islands under one light, slightly curved roof reaching to one side, on a single row of grey steel posts with short arms of light timber, a wall of steel mesh with a long
    bench, orange stand posts with the round sign, orange bins (photos Terminál Havlíčkův Brod 05; Terminál autobusů (Havlíčkův Brod) 01)"""
    grey, wood = (150, 158, 162), (208, 166, 110)
    a0, a1 = ends(tile, 0.03)

    def rz(c):
        c = np.asarray(c)
        return 11.4 + 2.6 * np.clip(c / EDGE, 0, 1) - 3.6 * (np.clip(c / EDGE, 0, 1) - 0.5) ** 2 + 0.9
    sheet = lambda ctx: np.where(((np.mod(ctx.a, 1 / 10) < 0.008) | (ctx.c > EDGE - 0.008) | (ctx.n[:, 2] < 0.4))[:, None], np.array((168, 176, 180), float), noisy((218, 222, 220), ctx, 4))
    mesh = lambda ctx: np.where(((np.mod(ctx.a, 0.016) < 0.006) | (np.mod(ctx.z, 1.2) < 0.4))[:, None], np.array((124, 132, 136), float), np.array((172, 180, 182), float))
    S = [bus.platform(tile, (168, 166, 160), (170, 78, 68), joints=0.03)]
    R = [Solid(lambda p: sd_profile(p, a0, a1, -0.006, EDGE + 0.004, rz, 0.8), mat=sheet, part=side(tile)), bar(tile, (a0, 0.004, PZ + 0.8), (a1, 0.009, 4.2 if tile.near else 9.0), mat=mesh, glass=0.35)]
    for a in every(tile, 1 / 4, 1 / 8):
        R += [bar(tile, (a - 0.008, 0.0, PZ), (a + 0.008, 0.018, 11.2), grey), Solid(lambda p, a=a: sd_capsule(p, (a, 0.012, 9.4), (a, 0.092, float(rz(0.092)) - 1.2), 0.75), wood, side(tile), snow=False)]
    for a in every(tile, 1 / 2, 1 / 4):
        R.append(bar(tile, (a - 0.13, 0.024, PZ + 1.8), (a + 0.13, 0.050, PZ + 2.4), (150, 104, 66)))
    b = signs.head(tile, off=0.24)
    if a0 <= b <= a1:
        R += [bar(tile, (b - 0.016, 0.070, PZ), (b + 0.016, 0.092, PZ + 4.2), (234, 126, 40)), bar(tile, (b - 0.017, 0.069, PZ + 3.4), (b + 0.017, 0.093, PZ + 4.0), (120, 64, 30))]
    return S + nocut(R) + signs.stand(tile, "vdv_orange")


def nove_mesto_bus(tile):
    """Nové Město na Moravě, Dopravní terminál: the hall's roof goes on over the stands as a long flat frame of grey steel with a perforated edge on slim posts, blue railings behind (photo Overview of train station
    Nové Město na Moravě, 2018)"""
    a0, a1 = ends(tile, 0.02)
    grey = (128, 134, 140)
    edge = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], np.where((np.mod(ctx.a, 1 / 6) < 0.012)[:, None], np.array(grey, float), noisy((184, 190, 192), ctx, 5)),
                                np.where(((np.mod(ctx.a, 0.020) < 0.009) & (np.mod(ctx.z, 1.1) < 0.5))[:, None], np.array((88, 92, 98), float), np.array(grey, float)))
    S = [bus.platform(tile, (178, 170, 156), (168, 84, 74), joints=0.03), bar(tile, (a0, -0.008, 12.8), (a1, EDGE, 15.2), mat=edge, snow=True)]
    R = [rods(tile, a, c, 0.0065, PZ, 12.9, (92, 98, 104)) for a in every(tile, 1 / 3, 1 / 6) for c in (0.016, 0.124)]
    R += [bar(tile, (a0, 0.002, z - 0.3), (a1, 0.008, z + 0.3), (40, 98, 190)) for z in (4.0, 6.0)]
    return S + nocut(R) + signs.stand(tile, "number", _1=(70, 74, 80)) + bus.furniture(tile)


# ----------------------------------------------------------------- Jihlava město, the island platform
JM_BASE, JM_LINE = (192, 190, 184), (228, 192, 60)


def jihlava_mesto_rail(tile):
    """Jihlava město (June 2026): a thin, wide, flat slab with a sharp dark grey edge on round dark grey posts; lift and stairs in boxes of the building's orange tiles at the platform's end (vlakemjednoduse.cz, July 2026,
    53, 64 and 79, looked at only)"""
    a0, a1 = ends(tile, 0.04)
    slab = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((172, 174, 174), ctx, 5), np.array((70, 74, 80), float))
    S = [platform(tile, JM_BASE, line=JM_LINE), Solid(lambda p: sd_box(p, (a0, -0.01, 14.6), (a1, CAN_C, 16.0)), mat=slab, part=side(tile))]
    P = [rods(tile, a, 0.012, 0.0145, 1.0, 14.7, (60, 64, 70)) for a in every(tile, 1 / 2, 1 / 4)]

    def terra(ctx):
        out = noisy((202, 98, 64), ctx, 8)
        out = np.where(((np.mod(ctx.z, 1.3) < 0.3) | (np.mod(ctx.a + ctx.c, 0.030) < 0.004))[:, None], out + 14, out)
        return np.where((ctx.n[:, 2] > 0.6)[:, None], np.array((150, 78, 56), float), out)
    if tile.end_a0:
        P.append(bar(tile, (a0 + 0.08, -0.01, 1.0), (a0 + 0.22, 0.085, 14.6), mat=terra))
        P.append(bar(tile, (a0 + 0.22, 0.070, 1.0), (a0 + 0.62, 0.085, 5.4), mat=terra))
    else:
        for a in every(tile, 1 / 2, 0.0):
            if 0.15 < a < 0.85:
                P.append(bar(tile, (a - 0.10, 0.006, 3.4), (a + 0.10, 0.034, 4.1), (112, 78, 56)))
    return S + nocut(P)


for _m in (zdar_wall, zdar_island, jihlava_mesto_bus, trebic_terminal, havlickuv_brod_bus, nove_mesto_bus):
    _m.road = True
    _m.rooflights = {"lo": 0.22, "hi": 0.50, "zmin": 13.0}
jihlava_mesto_rail.rooflights = {"lo": 0.26, "hi": 0.44, "zmin": 13.0}
jihlava_mesto_rail.island = True

MODELS = {"vys_zdar_wall": zdar_wall, "vys_zdar_island": zdar_island, "vys_jm_bus": jihlava_mesto_bus, "vys_trebic_bus": trebic_terminal, "vys_hb_bus": havlickuv_brod_bus, "vys_nmnm_bus": nove_mesto_bus,
          "vys_jm_rail": jihlava_mesto_rail, "vys_jm_rail_open": open_platform(base=JM_BASE, line=JM_LINE, post=(60, 64, 70), kind="led")}

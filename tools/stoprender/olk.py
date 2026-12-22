"""Stops and platforms of the Olomoucký kraj (group StationsOLK), on the helpers of
brno.py: the canopies of Olomouc hl.n., Přerov, Zábřeh na Moravě and Hranice na
Moravě with their uncovered platforms, the bus stations of Šumperk, Přerov, Olomouc
and Mohelnice and
the tram stop in front of Olomouc hl.n.

After Wikimedia Commons photographs looked at on 2026-12-22, named per model. The
choice of stations is the Olomoucký timetable session's list of the same day.
"""
from __future__ import annotations

import numpy as np

import bus
import tram
from brno import B_EDGE, BPZ, bus_sign, paved, v_canopy
from core import Solid, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side
from rail import SODIUM, every, open_platform

# Olomouc hl.n. (2013-16): V roofs on matt white posts, dark blue edges (photos Olomouc
# hlavní nádraží nástupiště, 2024)
OL_BASE = (180, 176, 168)
olomouc_canopy = v_canopy((234, 236, 236), (40, 54, 98), (204, 206, 204), (150, 154, 158), OL_BASE)
olomouc_open = open_platform(base=OL_BASE, post=(150, 156, 160), kind="cobra", head=SODIUM)
# Přerov: the cast-iron columns of 1868 and 1892-93 in dark green, put back in the
# rebuilding of 2009-14 (photos Přerov nádraží 2026, Nádraží v Přerově 2026)
PR_BASE = (178, 152, 130)
prerov_canopy = v_canopy((48, 96, 78), (44, 86, 70), (122, 112, 96), (96, 96, 94), PR_BASE, twin=True, line=(224, 194, 74))
prerov_open = open_platform(base=PR_BASE, line=(224, 194, 74), post=(48, 96, 78), kind="cobra", head=SODIUM)
# Zábřeh na Moravě: cream posts and underside, blue edges (photos Nádraží Zábřeh na
# Moravě, 2023 (01) and (02), nádraží 02)
ZB_BASE = (176, 172, 164)
zabreh_canopy = v_canopy((208, 198, 174), (44, 62, 144), (218, 208, 184), (154, 150, 142), ZB_BASE, line=(224, 200, 96))
zabreh_open = open_platform(base=ZB_BASE, line=(224, 200, 96), post=(170, 174, 176), kind="cobra", head=SODIUM)
# Hranice na Moravě: riveted dark brown steel, bare sheet, worn pavers (photos Hranice na
# Moravě, 2021 (1), Nástupiště Hranice na Moravě)
HR_BASE = (150, 134, 114)
hranice_canopy = v_canopy((86, 74, 64), (78, 66, 58), (166, 164, 154), (134, 114, 94), HR_BASE, tactile=False, line=(214, 180, 60))
hranice_open = open_platform(base=HR_BASE, tactile=False, line=(214, 180, 60), post=(206, 206, 198), kind="globe", head=SODIUM)


# ----------------------------------------------------------------- bus stations
def sumperk_bus(tile):
    """Šumperk (2021): roofs of dark blue steel ribs under a planted top, rising from the
    back to a high edge over the lane, on thick light concrete columns (photos AN
    Šumperk, Autobusové nádr. Šumperk)"""
    blue, conc = (52, 66, 126), (202, 200, 194)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (164, 148, 138), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 12.2 + 4.6 * np.clip(c / B_EDGE, 0, 1)

    def top(ctx):
        up = ctx.n[:, 2] > 0.3
        plants = noisy((112, 130, 78), ctx, 26)
        rim = up & ((ctx.c < 0.012) | (ctx.c > B_EDGE - 0.014))
        out = np.where(up[:, None], plants, noisy((92, 104, 150), ctx, 5))
        out = np.where((~up & (np.mod(ctx.a, 0.05) < 0.012))[:, None], np.array(blue, float), out)
        return np.where(rim[:, None], np.array(blue, float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 1.4), mat=top, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.010, 15.8), (a1, B_EDGE, 18.6)), blue, part=sp))
    for ar in bus.every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.022, 0.050, BPZ), (ar + 0.022, 0.080, 13.6)), conc, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.010, ar + 0.010, 0.0, B_EDGE, lambda c: rz(c) - 1.4, 1.4), blue, part=sp))
    return S + bus_sign(tile) + bus.furniture(tile)


def prerov_bus(tile):
    """Přerov (2009): white frames of square columns and a deep white edge beam, brown
    timber underside on blue brackets, blue railings and blue framed stand boards
    (photos Přerov, autobusové nádraží (1), Autobusové nádraží Přerov (02), (04))"""
    white, blue, wood = (236, 238, 238), (40, 88, 160), (146, 94, 60)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (156, 146, 140), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 13.2 + 2.6 * np.clip(c / B_EDGE, 0, 1)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        return np.where(up[:, None], noisy((176, 182, 186), ctx, 5), noisy(wood, ctx, 9))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.012, 14.4), (a1, B_EDGE, 17.2)), white, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, 12.2), (a1, 0.012, 14.4)), white, part=sp))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.012, 0.030, BPZ), (ar + 0.012, 0.050, 13.6)), white, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.045, 10.2), (ar, 0.118, 14.8), 0.55), blue, part=sp))
    for z in (4.2, 6.4):
        S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.006, z - 0.3), (a1, 0.014, z + 0.3)), blue, part=sp, snow=False))
    for ar in bus.every(tile, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.004, 0.004, BPZ), (ar + 0.004, 0.016, 6.6)), blue, part=sp, snow=False))
    if a0 <= 0.2 <= a1:
        c = bus.SIGN_C

        def board(ctx):
            z = ctx.z
            inner = np.abs(ctx.a - 0.2) < 0.022
            paper = inner & (((z > 9.6) & (z < 12.8)) | ((z > 4.6) & (z < 8.4)))
            out = np.where(paper[:, None], np.array((232, 232, 226), float), np.array(blue, float))
            num = (np.abs(ctx.a - 0.2) < 0.007) & (z > 10.2) & (z < 12.2)
            return np.where(num[:, None], np.array((40, 40, 44), float), out)
        for q in (Solid(lambda p: sd_box(p, (0.170, c - 0.008, 9.2), (0.230, c + 0.008, 13.2)), mat=board, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (0.170, c - 0.008, 4.2), (0.230, c + 0.008, 8.8)), mat=board, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (0.168, c - 0.005, 0), (0.174, c + 0.005, 13.2)), blue, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (0.226, c - 0.005, 0), (0.232, c + 0.005, 13.2)), blue, part=sp, snow=False)):
            q.nocut = True
            S.append(q)
    return S + bus.furniture(tile)


def olomouc_bus(tile):
    """Olomouc: shallow winged roofs of grey trapezoidal sheet on blue steel, one row of blue
    posts in the middle of the island, thin outer struts, white number cubes over the stands
    (photos Olomouc, autobusové nádraží, nástupiště a budova; stání 1 - 3; Aut. nádraží
    Olomouc)"""
    blue = (38, 74, 156)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (148, 136, 128), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 13.2 + 1.6 * np.clip(c / B_EDGE, 0, 1)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((112, 120, 134), ctx, 6), noisy((86, 92, 108), ctx, 6))
        return np.where((np.mod(ctx.a, 0.028) < 0.010)[:, None], out - 13, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.010, 13.7), (a1, B_EDGE, 15.4)), blue, part=sp))
    for ar in bus.every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.013, 0.0, BPZ), (ar + 0.013, 0.018, 12.6)), blue, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.009, ar + 0.009, 0.0, B_EDGE, lambda c: rz(c) - 1.4, 1.4), blue, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.006, 0.112, BPZ), (ar + 0.006, 0.122, 13.4)), blue, part=sp))
        cube = Solid(lambda p, ar=ar: sd_box(p, (ar + 0.012, 0.084, 9.4), (ar + 0.044, 0.112, 12.0)), mat=_cube(ar + 0.028), part=sp, snow=False)
        S.append(cube)
    return S + bus.furniture(tile, bench=(196, 198, 196))


def _cube(a):
    def mat(ctx):
        num = (np.abs(ctx.a - a) < 0.006) & (np.abs(ctx.z - 10.7) < 0.9)
        return np.where(num[:, None], np.array((44, 58, 120), float), np.array((244, 246, 248), float))
    return mat


def mohelnice_bus(tile):
    """Mohelnice (2021-22): one thick flat roof of bare concrete with a light sheet edge and
    grasses on top, on square concrete columns, timber benches (photos Mohelnice, autobusové
    nádraží (2) and (3))"""
    conc, rim = (178, 170, 158), (208, 210, 208)
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)
    S = [bus.platform(tile, (172, 166, 158), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]
    zb, zt = 13.0, 16.0

    def slab(ctx):
        up = ctx.n[:, 2] > 0.7
        grass = noisy((142, 148, 104), ctx, 30)
        out = np.where(up[:, None], grass, noisy(conc, ctx, 7))
        edge = (up & (ctx.c > B_EDGE - 0.016)) | (~up & (ctx.z > zt - 1.8) & (ctx.n[:, 2] > -0.5))
        return np.where(edge[:, None], np.array(rim, float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, zb), (a1, B_EDGE, zt)), mat=slab, part=sp))
    for ar in bus.every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.018, 0.050, BPZ), (ar + 0.018, 0.084, zb)), conc, part=sp))
    return S + bus_sign(tile) + bus.furniture(tile, bench=(176, 124, 72))


for _m in (sumperk_bus, prerov_bus, olomouc_bus, mohelnice_bus):
    _m.road = True
    _m.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0}
mohelnice_bus.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0, "glass": 0.5, "tint": (150, 156, 116)}


# ----------------------------------------------------------------- tram stop
def olomouc_tram(tile):
    """Olomouc, Hlavní nádraží (2010): glass roofs on dark steel ribs that rise towards the
    track, on squat dark columns, the yellow stop pillar on the kerb (photos Olomouc,
    Hlavní nádraží, tramvaje; nádražní budova z tramvajové zastávky)"""
    steel, glass, yellow = (84, 96, 96), (150, 178, 176), (232, 190, 44)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [paved(tile, (150, 146, 142), edge=(196, 192, 184))]

    def rz(c):
        return 12.6 + 2.8 * np.clip(c / 0.33, 0, 1)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, 0.33, rz, 0.5), glass, part=sp, glass=0.5, snow=False))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.006, ar + 0.006, 0.0, 0.33, lambda c: rz(c) - 0.8, 1.2), steel, part=sp))
    for cc in (0.004, 0.13, 0.322):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.007, float(rz(cc)) - 0.9), (a1, cc + 0.007, float(rz(cc)) + 0.5)), steel,
                       part=sp))
    for ar in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.018, 0.10, tram.PLAT_Z), (ar + 0.018, 0.135, 12.8)), (112, 116, 114), part=sp))
    if a0 <= 0.24 <= a1:
        def pillar(ctx):
            panel = (ctx.z > 3.6) & (ctx.z < 8.6) & (np.abs(ctx.a - 0.24) < 0.016)
            out = np.where(panel[:, None], np.array((238, 238, 232), float), np.array(yellow, float))
            return np.where((ctx.z > 10.2)[:, None], np.array((36, 40, 46), float), out)
        q = Solid(lambda p: sd_box(p, (0.218, 0.292, tram.PLAT_Z), (0.262, 0.312, 12.0)), mat=pillar, part=sp, snow=False)
        q.nocut = True
        S.append(q)
    return S


olomouc_tram.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0}


MODELS = {f"olk_{k}": v for k, v in dict(
    olomouc_canopy=olomouc_canopy, olomouc_open=olomouc_open, prerov_canopy=prerov_canopy, prerov_open=prerov_open,
    zabreh_canopy=zabreh_canopy, zabreh_open=zabreh_open, hranice_canopy=hranice_canopy, hranice_open=hranice_open,
    sumperk_bus=sumperk_bus, prerov_bus=prerov_bus, olomouc_bus=olomouc_bus, mohelnice_bus=mohelnice_bus,
    olomouc_tram=olomouc_tram).items()}

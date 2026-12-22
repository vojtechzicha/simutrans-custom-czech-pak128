"""Platforms and bus stations of the Zlínský kraj (group StationsZLK), on the helpers of rail.py, brno.py, bus.py,
pak_road.py and hkk.py: the platform roofs of Vsetín, Uherský Brod, Otrokovice, Staré Město u Uherského Hradiště,
Valašské Meziříčí and Hulín, each with its uncovered platform, and the bus stations of Zlín, Uherské Hradiště, Uherský Brod,
Kroměříž, Holešov, Rožnov pod Radhoštěm and Otrokovice.

After the list of the Zlínský timetable session of 2026-12-22 (stations.md in its registers folder) and the
photographs named per model (Wikimedia Commons, for Vsetín also vlakemjednoduse.cz of May 2024).
"""
from __future__ import annotations

import numpy as np

import bus
from brno import v_canopy
from bus import EDGE, KERB, SIGN_C, every, setts, stop_marking
from core import Solid, TW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import _post, bar
from metro import ends, noisy, side
from pak_road import SIGNW, nocut, road, vz, wing
from rail import CAN_C, PLAT_Z, SODIUM, YELLOW, benches, edge_sign, open_platform, platform, stairs
from rail import every as revery


def island(model):
    model.island = True
    model.rooflights = {}
    return model


# ----------------------------------------------------------------- Vsetín
VS_WHITE, VS_WOOD = (236, 234, 228), (196, 138, 88)
VS_BASE = (178, 178, 176)


def vsetin(tile):
    """Vsetín (2024): a white folded roof with a deep smooth edge on pale posts, and under it long boxes of horizontal
    timber battens (photos Vsetín, Nástupiště (říjen 2026); vlakemjednoduse.cz 2024-05 nos. 115, 119, 132, 148, 157)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=VS_BASE, tactile=True, line=YELLOW)]

    def rz(c):
        return 13.4 + 2.4 * np.clip((c - 0.05) / (CAN_C - 0.05), 0, 1)

    def panels(ctx):
        out = noisy(VS_WHITE, ctx, 4)
        up = ctx.n[:, 2] > 0.5
        out = np.where((up & (ctx.c < CAN_C - 0.022))[:, None], out - 26, out)
        return np.where((up & (np.mod(ctx.a, 1 / 4) < 0.006))[:, None], out - 14, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.4), mat=panels, part=sp))
    S.append(bar(tile, (a0, CAN_C - 0.012, 15.0), (a1, CAN_C + 0.003, 17.6), VS_WHITE, snow=True))
    for ar in revery(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (ar - 0.012, -0.012, PLAT_Z), (ar + 0.012, 0.012, 13.6), (206, 200, 190)))

    def battens(p):
        d = np.maximum(sd_box(p, (0.32, -0.02, PLAT_Z), (0.68, 0.090, 12.4)), -sd_box(p, (0.33, -0.05, PLAT_Z), (0.67, 0.082, 13)))
        u = np.mod(p[2] / 1.1547, 1.15)
        return np.maximum(d, np.abs(u - 0.575) - 0.36)
    if a0 <= 0.32 and a1 >= 0.68:
        S += [bar(tile, (0.335, -0.01, PLAT_Z), (0.665, 0.076, 12.2), (92, 74, 60)), Solid(battens, VS_WOOD, part=sp, snow=False)]
    return S + benches(tile, (132, 62, 54), (120, 124, 128), at=(0.13, 0.87), c=0.055) + edge_sign(tile, (0.5,), z=(12.6, 14.8))


island(vsetin)
vsetin_open = open_platform(base=VS_BASE, line=YELLOW, post=(184, 188, 190), kind="led", bench=(132, 62, 54))


# ----------------------------------------------------------------- Uherský Brod
UB_GLASS, UB_GREEN, UB_FRAME = (58, 152, 182), (154, 200, 74), (138, 142, 142)
UB_BASE = (160, 148, 138)


def _brod_panes(tile, rz, width, thick=0.6, alpha=0.28):
    """panes of blue glass, here and there a green one"""
    a0, a1 = ends(tile, 0.03)
    S = []
    for k in range(6):
        lo, hi = max(a0, k / 6), min(a1, (k + 1) / 6 - 0.008)
        for j, (c0, c1) in enumerate(((0.0, width * 0.48), (width * 0.50, width))):
            col = UB_GREEN if (k * 2 + j) % 7 == 3 else UB_GLASS
            S.append(Solid(lambda p, lo=lo, hi=hi, c0=c0, c1=c1: sd_profile(p, lo, hi, c0, c1, rz, thick), col, side(tile), alpha, None, True))
    return S


def brod_rail(tile):
    """Uherský Brod, the platform shared by trains and buses (2016): blue and here and there green glass on a grey steel
    lattice, square grey posts (photos Uherský Brod, nádraží, terminál; autobusové nádraží (1), (3))"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.03)

    def rz(c):
        return 12.6 + 4.2 * np.clip(c / CAN_C, 0, 1)
    S = [platform(tile, base=UB_BASE, line=YELLOW)] + _brod_panes(tile, lambda c: rz(c) + 1.0, CAN_C)
    for ar in revery(tile, 1 / 6, 0.0, gap=0.0) or []:
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, 0.0, CAN_C, lambda c: rz(c) - 0.4, 1.3), UB_FRAME, part=sp, snow=False))
    S += [bar(tile, (a0, CAN_C - 0.010, 16.4), (a1, CAN_C + 0.002, 18.4), UB_FRAME), bar(tile, (a0, -0.01, 12.0), (a1, 0.022, 13.8), UB_FRAME),
          bar(tile, (a0, CAN_C * 0.49 - 0.006, 13.6), (a1, CAN_C * 0.49 + 0.006, 15.4), UB_FRAME)]
    for ar in revery(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (ar - 0.014, -0.014, PLAT_Z), (ar + 0.014, 0.014, 12.4), (156, 158, 156)))
    return S + benches(tile, (120, 122, 122), (90, 94, 98), at=(0.5,), c=0.06) + edge_sign(tile, (0.5,), z=(11.6, 14.0))


island(brod_rail)
brod_open = open_platform(base=UB_BASE, line=YELLOW, post=(150, 154, 156), kind="led", bench=(120, 122, 122))


# ----------------------------------------------------------------- Otrokovice, Staré Město
def arched(base, sheet, beam, post, wall):
    def model(tile):
        """The roofs of the corridor rebuild of about 2000: light corrugated sheet curved in a flat arch from a strong dark
        blue beam to the edge, round steel posts, low light walls round the stairs (photos Otrokovice, nádraží (5); nástupiště
        u staniční budovy; Staré Město u Uherského Hradiště, 2. nástupiště)"""
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)

        def rz(c):
            return 13.6 + 2.6 * np.sin(np.pi / 2 * np.clip(c / CAN_C, 0, 1))

        def cor(ctx):
            out = noisy(sheet, ctx, 5)
            out = np.where((np.mod(ctx.a, 0.030) < 0.011)[:, None], out - 16, out)
            return np.where((ctx.c < 0.030)[:, None], np.array(beam, float), out)
        S = [platform(tile, base=base, line=(222, 188, 84)), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.9), mat=cor, part=sp),
             bar(tile, (a0, CAN_C - 0.010, 15.6), (a1, CAN_C + 0.002, 17.6), beam), bar(tile, (a0, -0.012, 11.8), (a1, 0.026, 14.2), beam)]
        for ar in revery(tile, 1 / 2, 1 / 4):
            S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.016, PLAT_Z, 12.2), post, part=sp))
        return (S + stairs(tile, None, wall, a=(0.37, 0.63), z1=5.4, wall=wall, wall_z=5.0, step=1.0) + benches(tile, (70, 88, 140), (90, 94, 98), at=(0.12, 0.88), c=0.055)
                + edge_sign(tile, (0.5,), z=(11.4, 13.8)))
    return island(model)


BEAM = (42, 66, 140)
OT_BASE, SM_BASE = (170, 166, 160), (170, 138, 122)
otrokovice = arched(OT_BASE, (176, 180, 184), BEAM, (150, 152, 150), (220, 214, 196))
stare_mesto = arched(SM_BASE, (164, 170, 176), (52, 96, 160), (118, 124, 130), (224, 218, 200))
otrokovice_open = open_platform(base=OT_BASE, line=(222, 188, 84), post=(150, 152, 150), kind="cobra", head=SODIUM, bench=(70, 88, 140))
stare_mesto_open = open_platform(base=SM_BASE, line=(222, 188, 84), post=(118, 124, 130), kind="cobra", head=SODIUM, bench=(70, 88, 140))

# ----------------------------------------------------------------- Valašské Meziříčí, Hulín
VM_BASE, HU_BASE = (178, 160, 130), (184, 166, 142)
_vm = v_canopy((74, 62, 58), (98, 56, 46), (128, 120, 104), (112, 92, 82), VM_BASE, fascia=(108, 62, 50), rise=2.8, z0=13.0, tactile=False)


def valmez(tile):
    """Valašské Meziříčí: the riveted V roofs of 1937-39, dark posts that spread into the brackets, brown edges, corrugated
    sheet, platforms of light slabs (photos Valašské Meziříčí, nádraží 2, 5; panoramio (1))"""
    return _vm(tile) + benches(tile, (150, 96, 66), (74, 62, 58), at=(0.16, 0.84), c=0.055) + edge_sign(tile, (0.5,), z=(10.6, 12.8), col=(38, 42, 120))


island(valmez)
valmez_open = open_platform(base=VM_BASE, tactile=False, post=(120, 122, 120), kind="mushroom", head=SODIUM, bench=(150, 96, 66))
_hu = v_canopy((186, 178, 162), (172, 164, 148), (150, 142, 126), (150, 146, 136), HU_BASE, fascia=(196, 188, 170), rise=2.2, z0=13.4, line=(226, 182, 96))


def hulin(tile):
    """Hulín, platform 3: a plain concrete roof on one row of round concrete posts, a concrete wall round the stairs (photo
    Hulín, nádraží 2)"""
    conc = (188, 182, 168)
    return (_hu(tile) + stairs(tile, None, conc, a=(0.36, 0.64), z1=5.4, wall=conc, wall_z=5.0, step=1.0) + benches(tile, (140, 104, 76), (110, 108, 102), at=(0.12, 0.88), c=0.055)
            + edge_sign(tile, (0.5,), z=(10.8, 13.0)))


island(hulin)
hulin_open = open_platform(base=HU_BASE, line=(226, 182, 96), post=(168, 168, 164), kind="cobra", head=SODIUM, bench=(140, 104, 76))


# ----------------------------------------------------------------- bus stations with V roofs of corrugated sheet
def clear(model, colour, panes=False):
    """a wide rooflight band in the roof's own colour: on the near kerb the bus stands right under the roof; panes: a roof of
    small pieces, which core.rooflights would otherwise take for ribs and leave as they are"""
    road(model)
    model.rooflights = {"lo": 0.28, "hi": 0.57, "zmin": 14.0, "tint": tuple(int(v + (255 - v) * 0.30) for v in colour)}
    if panes:
        model.rooflights["min_area"] = 0.008
    return model


def number_post(tile, a, col, c=SIGN_C):
    """the stand number on a white box over a timetable"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []

    def mat(ctx):
        out = np.tile(np.array((238, 238, 234), float), (ctx.z.size, 1))
        dig = (np.abs(ctx.z - 11.4) < 0.9) & (np.abs(ctx.a - a) < 0.017) & (np.mod(ctx.a - a, 0.017) > 0.005)
        return np.where(dig[:, None], np.array((40, 58, 120), float), out)
    return nocut([bar(tile, (a - 0.006, c - 0.006, 0.6), (a + 0.006, c + 0.004, 13.0), col), bar(tile, (a - 0.026, c - 0.008, 10.0), (a + 0.026, c + 0.007, 13.0), SIGNW, mat=mat),
                  bar(tile, (a - 0.018, c - 0.007, 4.4), (a + 0.018, c + 0.006, 8.4), (206, 206, 200))])


def v_bus(post, top, soffit, fascia, base, railing, bench, steel=None, lane=None, fz=1.8, doc=""):
    def model(tile):
        sp, rz = side(tile), vz(12.8, 3.4)
        a0, a1 = ends(tile, 0.02)
        st = steel or post

        def sheet(ctx):
            up = ctx.n[:, 2] > 0.3
            out = np.where(up[:, None], noisy(top, ctx, 7), noisy(soffit, ctx, 6))
            return np.where((np.mod(ctx.a, 0.028) < 0.010)[:, None], out - 16, out)
        S = [bus.platform(tile, base, joints=0.03), wing(tile, rz, sheet), bar(tile, (a0, EDGE - 0.008, 15.4), (a1, EDGE, 15.4 + fz), fascia, snow=True)]
        if lane is not None:
            S.append(setts(tile, KERB, 0.31, lane))
        for a in every(tile, 1 / 2, 1 / 4):
            S.append(bar(tile, (a - 0.013, 0.0, bus.PLAT_Z), (a + 0.013, 0.020, 13.0), post))
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.008, a + 0.008, 0.0, EDGE - 0.01, lambda c: rz(c) - 1.3, 1.3), st, part=sp))
            S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.012, 10.0), (a, 0.070, 13.8), 0.6), st, part=sp))
        if railing is not None:
            for z in (3.8, 5.6):
                S.append(bar(tile, (a0, 0.004, z - 0.3), (a1, 0.011, z + 0.3), railing))
            for a in every(tile, 1 / 6, 1 / 12):
                S.append(bar(tile, (a - 0.004, 0.003, bus.PLAT_Z), (a + 0.004, 0.012, 5.8), railing))
        return S + number_post(tile, 0.14, st) + bus.furniture(tile, bench=bench)
    model.__doc__ = doc
    return clear(model, top)


zlin_bus = v_bus((150, 156, 164), (150, 92, 74), (118, 120, 122), (126, 132, 138), (164, 158, 148), (214, 176, 64), (124, 82, 60),
                 doc="""Zlín (1988): long V roofs of corrugated sheet, rust-red from above, on light grey steel posts with arms, yellow tube
railings along the islands, stand numbers on white boxes (photos Zlín, autobusové nádraží; nástupiště; od nádraží)""")
hradiste_bus = v_bus((66, 112, 164), (150, 154, 156), (172, 168, 158), (196, 198, 196), (178, 166, 152), (206, 170, 84), (150, 110, 74), lane=(150, 140, 132),
                     doc="""Uherské Hradiště: grey V roofs on blue posts, letters of the platforms (A to E), a yellow railing, paved
lanes (photo Uherské Hradiště, autobusové nádraží)""")
kromeriz_bus = v_bus((44, 108, 178), (142, 158, 176), (104, 132, 168), (206, 210, 214), (176, 162, 148), (166, 62, 60), (96, 70, 56), steel=(198, 204, 210),
                     doc="""Kroměříž: V roofs of blue-grey corrugated sheet on bright blue posts with white-grey arms, red tube hoops
(photos Kroměříž, autobusové nádraží (1); Autobusové nádraží Kroměříž)""")
roznov_bus = v_bus((232, 200, 48), (118, 112, 108), (112, 116, 120), (108, 60, 46), (178, 164, 150), (226, 194, 52), (128, 78, 54), fz=3.0,
                   doc="""Rožnov pod Radhoštěm: V roofs with a deep edge of dark red-brown boards on yellow posts, a yellow
railing and yellow bench legs (photo Autobusové nádraží Rožnov pod Radhoštěm 01)""")


# ----------------------------------------------------------------- Uherský Brod, Holešov, Otrokovice
def brod_bus(tile):
    """Uherský Brod, the bus stands of the terminal (2016): the blue and green glass roof on a grey steel lattice, a dark red
    strip along the lane, blue number signs (photos Uherský Brod, autobusové nádraží (1), (3))"""
    sp, rz = side(tile), vz(12.6, 4.2)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, UB_BASE, joints=0.03), setts(tile, KERB, 0.31, (126, 62, 58))] + _brod_panes(tile, lambda c: rz(c) + 1.0, EDGE, alpha=0.55 if tile.near else 0.28)
    for a in every(tile, 1 / 6, 0.0):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.0, EDGE, lambda c: rz(c) - 0.4, 1.3), UB_FRAME, part=sp, snow=False))
    S += [bar(tile, (a0, EDGE - 0.006, 16.6), (a1, EDGE, 18.6), UB_FRAME), bar(tile, (a0, 0.0, 12.0), (a1, 0.018, 13.8), UB_FRAME)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (a - 0.013, 0.0, bus.PLAT_Z), (a + 0.013, 0.020, 12.6), (156, 158, 156)))
    return S + _post(tile, 0.12, (110, 114, 118), (34, 62, 130)) + bus.furniture(tile, bench=(120, 122, 122))


def holesov_bus(tile):
    """Holešov (2018): one long narrow roof of flat grey panels with cross strips of glass, white boxed posts with big yellow
    numbers, screens of upright turquoise glass, a cobbled bay, a red strip along the kerb (photo Holešov, autobusové
    nádraží (4))"""
    sp, rz = side(tile), vz(13.8, 2.2)
    white, turq = (238, 236, 230), (92, 188, 184)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (150, 140, 134), joints=0.03, band=(140, 66, 60)), setts(tile, KERB, 0.33, (124, 120, 118)), stop_marking(tile, (224, 222, 214))]
    for k in range(3):
        lo, hi = max(a0, k / 3 + 0.030), min(a1, (k + 1) / 3 - 0.030)
        S.append(Solid(lambda p, lo=lo, hi=hi: sd_profile(p, lo, hi, 0.0, EDGE, rz, 1.4), (150, 154, 158), part=sp))
        S.append(Solid(lambda p, k=k: sd_profile(p, max(a0, k / 3 - 0.030), min(a1, k / 3 + 0.030), 0.0, EDGE - 0.004, lambda c: rz(c) + 0.5, 0.5), (176, 216, 214), sp, 0.4, None, True))
    S += [bar(tile, (a0, EDGE - 0.007, 15.6), (a1, EDGE, 18.0), (112, 118, 124)), bar(tile, (a0, 0.0, 13.0), (a1, 0.016, 15.0), (112, 118, 124))]
    for a in every(tile, 1 / 2, 1 / 4):
        def num(ctx, a=a):
            out = noisy(white, ctx, 4)
            dig = (np.abs(ctx.z - 9.0) < 1.2) & (np.abs(ctx.a - a) < 0.011) & (np.abs(ctx.n[:, 1]) > 0.7) & ~((np.abs(ctx.a - a) < 0.005) & (np.abs(np.abs(ctx.z - 9.0) - 0.5) < 0.25))
            return np.where(dig[:, None], np.array((226, 176, 40), float), out)
        S.append(bar(tile, (a - 0.020, 0.040, bus.PLAT_Z), (a + 0.020, 0.070, 14.6), white, mat=num))
        S.append(bar(tile, (a - 0.012, 0.0, 13.4), (a + 0.012, EDGE - 0.02, 14.6), white))
    lo, hi = max(a0, 0.32), min(a1, 0.68)

    def slats(p):
        u = np.mod(p[0] / TW, 0.030)
        return np.maximum(sd_box(p, (lo, 0.012, bus.PLAT_Z + 0.8), (hi, 0.018, 11.6)), (np.abs(u - 0.015) - 0.0125) * TW)
    if hi - lo > 0.1:
        S.append(Solid(slats, turq, sp, 0.35, None, False))
    return S + _post(tile, 0.12, (60, 64, 70)) + bus.furniture(tile, bench=(206, 176, 118))


def otrokovice_bus(tile):
    """Otrokovice, the bus and trolleybus terminal before the station: one row of round grey posts carries a roof of
    turquoise-blue glass laid in steps over grey steel, the stand lane is dark red with the yellow marking (photos Otrokovice,
    žel. st., autobusový a trolejbusový terminál; autobusové nástupiště levé)"""
    sp, rz = side(tile), vz(12.8, 3.4)
    glass, steel = (40, 142, 172), (146, 152, 156)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (166, 162, 154), joints=0.03, band=(168, 78, 66)), setts(tile, KERB, 0.49, (134, 74, 78)), stop_marking(tile, (230, 206, 40))]
    for k in range(5):                       # panes like steps, each a little above the next
        c0, c1 = k * EDGE / 5, (k + 1) * EDGE / 5 + 0.004
        zc = float(rz((c0 + c1) / 2)) + 1.0
        S.append(Solid(lambda p, c0=c0, c1=c1, zc=zc: sd_box(p, (a0, c0, zc), (a1, c1, zc + 0.5)), glass, sp, 0.30, None, True))
        S.append(bar(tile, (a0, c1 - 0.007, zc - 0.2), (a1, c1 - 0.002, zc + 0.7), (28, 98, 128)))
    for a in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.0, EDGE - 0.004, lambda c: rz(c) - 0.6, 1.2), steel, part=sp, snow=False))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.040, 0.015, bus.PLAT_Z, 13.4), steel, part=sp))
    return S + _post(tile, 0.12, (120, 124, 128)) + bus.furniture(tile, bench=(96, 100, 106))


clear(brod_bus, UB_GLASS, True)
clear(holesov_bus, (150, 154, 158), True)
clear(otrokovice_bus, (40, 142, 172), True)

MODELS = {
    "zlk_vsetin": vsetin, "zlk_vsetin_open": vsetin_open, "zlk_brod": brod_rail, "zlk_brod_open": brod_open, "zlk_otrokovice": otrokovice, "zlk_otrokovice_open": otrokovice_open,
    "zlk_stare_mesto": stare_mesto, "zlk_stare_mesto_open": stare_mesto_open, "zlk_valmez": valmez, "zlk_valmez_open": valmez_open, "zlk_hulin": hulin, "zlk_hulin_open": hulin_open,
    "zlkr_zlin": zlin_bus, "zlkr_hradiste": hradiste_bus, "zlkr_brod": brod_bus, "zlkr_kromeriz": kromeriz_bus, "zlkr_holesov": holesov_bus, "zlkr_roznov": roznov_bus,
    "zlkr_otrokovice": otrokovice_bus,
}

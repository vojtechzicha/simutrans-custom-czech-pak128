"""Railway platforms and bus stations of the Moravskoslezský kraj (group StationsMSK), on the parts of rail.py, brno.py and bus.py.
After the list of the Moravskoslezský timetable session of 2026-12-23 (stations.md) and the Wikimedia Commons photographs named per model."""
from __future__ import annotations

import numpy as np

import bus
from brno import v_canopy
from bus import EDGE, KERB, every, setts
from core import STRETCH, Solid, TW, ZW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import bar
from metro import ends, noisy, side, wall_part
from pak_road import both, nocut
from rail import CAN_C, PLAT_Z, YELLOW, benches, edge_sign, open_platform, platform, stairs
import msk_bridge
import signs
from zlk_st import clear, v_bus

# ----------------------------------------------------------------- platforms
TR_BLUE = (36, 104, 176)
TR_BASE = (182, 176, 168)
_trinec = v_canopy(TR_BLUE, TR_BLUE, (150, 154, 158), (74, 76, 82), TR_BASE, rise=2.0, z0=13.6, line=YELLOW)


def trinec(tile):
    """Třinec: a bright blue steel frame with wide box posts in one row under a shallow roof of ribbed sheet, black on top, a blue edge; pale paving
    with a yellow line on ribbed concrete panels (photos Třinec, železniční stanice 01; Třinec-nádraží2015; Třinec, nádraží, nástupiště (01))"""
    S = _trinec(tile)
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.014, -0.014, PLAT_Z), (a + 0.014, 0.014, 13.8), TR_BLUE))
    return S + edge_sign(tile, (0.5,), z=(10.0, 12.2)) + benches(tile, (150, 152, 154), (90, 94, 98), at=(0.12, 0.88), c=0.055)


OP_BASE = (184, 166, 138)
opava = v_canopy((74, 82, 88), (112, 118, 122), (168, 172, 174), (156, 160, 162), OP_BASE, rise=2.4, z0=13.4, line=YELLOW)
FM_BASE = (172, 168, 160)
frydek = v_canopy((44, 74, 62), (50, 66, 58), (108, 104, 98), (92, 94, 94), FM_BASE, rise=2.8, z0=12.8, line=YELLOW)


def opava_wing(tile):
    """Opava východ, platform 3 beside the bus stands: a tilted wing of white steel ribs and glass on grey round posts (photo Opava východ, z Janské
    ulice)"""
    a0, a1 = ends(tile, 0.04)
    sp = side(tile)

    def rz(c):
        return 12.0 + 5.0 * np.clip(c / CAN_C, 0, 1)
    S = [platform(tile, base=OP_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, 0.0, CAN_C, rz, 0.5), (198, 212, 216), part=sp, glass=0.45)]
    for a in np.arange(1 / 24, 1, 1 / 12):
        if a0 <= a <= a1:
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.004, a + 0.004, -0.01, CAN_C + 0.012, lambda c: rz(c) - 0.6, 1.3), (232, 236, 238), part=sp, snow=False))
    for c in (0.0, CAN_C):
        S.append(Solid(lambda p, c=c: sd_box(p, (a0, c - 0.006, float(rz(c)) - 0.5), (a1, c + 0.006, float(rz(c)) + 0.7)), (214, 218, 220), part=sp))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.09, 0.011, PLAT_Z, float(rz(0.09))), (150, 156, 160), part=sp, snow=False))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.09, 9.0), (a, 0.20, float(rz(0.20))), 0.5), (150, 156, 160), part=sp, snow=False))
    return S + benches(tile, (150, 152, 154), (90, 94, 98), at=(0.5,), c=0.05)


opava_wing.rooflights = {}

# ----------------------------------------------------------------- Havířov
H_WHITE, H_SAND = (238, 238, 234), (206, 192, 166)


def _havirov(tile):
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)

    def roof(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((226, 226, 222), ctx, 4), np.array(H_WHITE, float))
        return np.where((np.mod(ctx.a, 0.125) < 0.004)[:, None], out - 18, out)

    def rz(c):                                              # the plate's outer edges turned up a little
        return 14.0 + 1.0 * np.clip((c - 0.09) / 0.05, 0, 1) + 0.6 * np.clip((0.03 - c) / 0.03, 0, 1)
    S = [bus.platform(tile, H_SAND, joints=0.05), setts(tile, KERB, 0.31, (186, 184, 178))]
    for lo, hi, g in ((0.0, 0.040, 0), (0.040, 0.078, 1), (0.078, EDGE, 0)):
        S.append(Solid(lambda p, lo=lo, hi=hi: sd_profile(p, a0, a1, lo, hi, rz, 0.9), (96, 196, 116) if g else H_WHITE, mat=None if g else roof, part=sp, glass=0.35 if g else 0.0))
    for a in np.arange(1 / 16, 1, 1 / 8):                   # the ribs over the green glass
        if a0 <= a <= a1:
            S.append(bar(tile, (a - 0.004, 0.038, 13.8), (a + 0.004, 0.080, 14.9), H_WHITE))
    for a in every(tile, 1 / 3, 1 / 6):                     # leaning supports: a dark leg, a white arm reaching forward
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a - 0.018, 0.030, bus.PLAT_Z), (a, 0.046, 9.4), 1.25), (92, 92, 94), part=sp, snow=False))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.046, 9.0), (a + 0.016, 0.125, 14.0), 0.95), H_WHITE, part=sp, snow=False))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.046, 9.0), (a - 0.004, 0.018, 14.0), 0.85), H_WHITE, part=sp, snow=False))

    def cases(ctx):
        inner = (np.abs(ctx.z - 6.0) < 2.0) & (np.mod(ctx.a - 0.44, 0.060) > 0.006) & (np.abs(ctx.n[:, 1]) > 0.6)
        return np.where(inner[:, None], np.array((214, 220, 222), float), np.array((44, 46, 48), float))
    if a0 <= 0.43 and 0.57 <= a1:
        S.append(bar(tile, (0.44, 0.052, 3.4), (0.56, 0.060, 8.6), None, mat=cases))
    return S + signs.stand(tile, "odis") + bus.furniture(tile, bench=(120, 92, 70))


def havirov(tile):
    """Havířov, the terminal of 2020-21 before the station: long thin white roofs turned up at the edges on leaning supports, a dark leg with
    white arms like a tree, strips of green glass over the platform, sand-coloured slabs, black-framed timetable cases (photo Havířov, přestupní
    terminal 01)"""
    return _havirov(tile)


def havirov_gate(tile):
    """Havířov, the entrance: the roof folds over the lane as a white beam with a dark face and the name in thin white letters (photo Havířov,
    přestupní terminal 04)"""
    S = _havirov(tile)
    S += mirrored(S, part="front")

    def face(ctx):
        out = np.array(H_WHITE, float) + (ctx.n1[:, None] - 0.5) * 4
        f = np.abs(ctx.n[:, 0]) > 0.6
        out = np.where(f[:, None], np.array((58, 60, 64), float), out)
        txt = f & (np.abs(ctx.z - 16.6) < 0.8) & (ctx.c > 0.32) & (ctx.c < 0.68) & (np.mod(ctx.c - 0.32, 0.052) < 0.030)
        return np.where(txt[:, None], np.array((250, 250, 250), float), out)
    S += nocut([Solid(lambda p: sd_box(p, (0.40, 0.10, 15.0), (0.56, 0.90, 18.2)), mat=face, part="front")])
    return S


# ----------------------------------------------------------------- Ostrava-Svinov
def svinov_bus(tile):
    """Ostrava-Svinov, the bus terminal on the square of grey fan-laid setts: a very long flat glass roof on slim round steel posts with short
    spreading arms (photos Ostrava, Svinov, autobusový terminál u nádraží; Stanice Ostrava-Svinov 2026)"""
    a0, a1 = ends(tile, 0.02)
    sp, steel = side(tile), (164, 172, 178)
    S = [bus.platform(tile, (158, 158, 156), joints=0.030), setts(tile, KERB, 0.31, (112, 112, 112)),
         Solid(lambda p: sd_box(p, (a0, 0.0, 14.6), (a1, EDGE, 15.1)), (176, 206, 206), part=sp, glass=0.45)]
    for a in np.arange(1 / 32, 1, 1 / 16):
        if a0 <= a <= a1:
            S.append(bar(tile, (a - 0.0025, 0.0, 14.2), (a + 0.0025, EDGE, 15.3), steel))
    for c in (0.004, 0.070, EDGE - 0.004):
        S.append(bar(tile, (a0, c - 0.004, 14.0), (a1, c + 0.004, 15.3), steel, snow=True))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.066, 0.008, bus.PLAT_Z, 14.4), steel, part=sp, snow=False))
        for da, c in ((-0.05, 0.014), (0.05, 0.014), (-0.05, 0.126), (0.05, 0.126)):
            S.append(Solid(lambda p, a=a, da=da, c=c: sd_capsule(p, (a, 0.066, 11.2), (a + da, c, 14.2), 0.40), steel, part=sp, snow=False))
    return S + signs.stand(tile, "odis") + bus.furniture(tile, bench=(108, 112, 116))


# ----------------------------------------------------------------- more platforms (parts 2 and 3 of the list)
VI_BASE, VI_TURQ = (150, 148, 144), (52, 168, 174)
vitkovice = v_canopy(VI_TURQ, (110, 184, 206), (92, 94, 98), (86, 88, 92), VI_BASE, fascia=(120, 192, 214), rise=1.2, z0=14.0, tactile=False)
SU_BASE = (190, 182, 170)
suchdol = v_canopy((178, 178, 174), (206, 206, 202), (186, 186, 182), (134, 132, 130), SU_BASE, fascia=(214, 214, 210), rise=2.4, z0=13.0, line=YELLOW)
ST_BASE = (176, 172, 164)
studenka = v_canopy((66, 70, 76), (196, 200, 202), (150, 146, 142), (150, 150, 148), ST_BASE, fascia=(214, 218, 220), rise=1.4, z0=13.8, line=YELLOW)
HL_BASE, HL_BLUE = (118, 116, 116), (34, 82, 172)
ostrava_hl = v_canopy(HL_BLUE, HL_BLUE, (120, 84, 62), (156, 106, 72), HL_BASE, fascia=HL_BLUE, rise=1.6, z0=13.6, tactile=False)
HA_BASE = (204, 200, 192)
havirov_rail = v_canopy((70, 74, 80), (222, 224, 222), (228, 228, 224), (206, 208, 206), HA_BASE, fascia=(232, 234, 232), rise=0.6, z0=14.6, line=YELLOW)
BO_BASE, BO_GREEN = (186, 184, 178), (34, 88, 64)


def _bohumin(with_stairs):
    def model(tile):
        """Bohumín: a gabled roof of grey sheet with its ridge along the island on two rows of dark green iron posts; the stairs to the subway inside a green iron railing with round wheel
        ornaments (photo Nádraží Bohumín nástupiště 1)"""
        a0, a1 = ends(tile, 0.04)
        sp, cp = side(tile), 0.175

        def rz(c):
            return 16.6 - 3.6 * np.clip(c / CAN_C, 0, 1)

        def sheet(ctx):
            out = np.where((ctx.n[:, 2] > 0.2)[:, None], noisy((150, 156, 160), ctx, 6), noisy((112, 118, 116), ctx, 5))
            out = np.where((np.mod(ctx.a, 0.030) < 0.010)[:, None], out - 14, out)
            return np.where((ctx.c < 0.012)[:, None], np.array((116, 122, 124), float), out)
        S = [platform(tile, base=BO_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp),
             bar(tile, (a0, CAN_C - 0.008, 12.4), (a1, CAN_C + 0.002, 13.9), BO_GREEN, snow=True)]
        for a in every(tile, 1 / 3, 1 / 6):
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, cp, 0.010, PLAT_Z, 14.4), BO_GREEN, part=sp, snow=False))
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, cp, 0.016, PLAT_Z, PLAT_Z + 1.4), BO_GREEN, part=sp, snow=False))
            for d in (-0.07, 0.07):
                S.append(Solid(lambda p, a=a, d=d: sd_capsule(p, (a, cp, 11.4), (a, cp + d, float(rz(cp + d)) - 0.2), 0.45), BO_GREEN, part=sp, snow=False))
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.0, CAN_C, lambda c: rz(c) - 1.1, 1.1), BO_GREEN, part=sp, snow=False))
        if with_stairs:
            return S + stairs(tile, (74, 128, 100), BO_GREEN, a=(0.20, 0.80), cw=0.115, z1=6.6, glass=0.30, step=0.10)
        return S + benches(tile, (112, 82, 60), (60, 66, 64), at=(0.34, 0.67), c=0.05)
    model.island = True
    model.rooflights = {}
    return model


MO_BASE = (176, 172, 160)


def mosnov(tile):
    """Mošnov, Ostrava Airport (2015): one island between two stub tracks under a closed hall: walls of glass in dark grey steel leaning outwards on a concrete foot, a band of black shades along them, a
    low light grey metal roof on one row of square stainless steel posts (photos of the list, entry 18; the outside was not seen)"""
    a0, a1 = ends(tile, 0.02)
    sp, wp = side(tile), wall_part(tile)
    lean = lambda z: 0.900 + 0.060 * np.clip(z / 20.0, 0, 1)                                     # noqa: E731

    def wall(t):
        def fn(p):
            a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
            return np.maximum(np.maximum(np.maximum(a0 - a, a - a1), np.abs(c - lean(z)) - t) * TW * 0.9, np.maximum(2.6 - z, z - 20.0) * 0.9)
        return fn

    def rz(c):
        return 21.6 - 1.4 * np.clip(c / 0.96, 0, 1)

    def sheet(ctx):
        out = np.where((ctx.n[:, 2] > 0.2)[:, None], noisy((190, 194, 196), ctx, 4), noisy((120, 124, 128), ctx, 4))
        return np.where((np.mod(ctx.a, 0.0625) < 0.005)[:, None], out - 18, out)
    S = [platform(tile, base=MO_BASE, line=YELLOW), Solid(lambda p: sd_box(p, (a0, 0.885, 0.0), (a1, 0.915, 2.8)), (186, 184, 178), part=wp, snow=False),
         Solid(wall(0.004), (150, 186, 200), part=wp, glass=0.62, snow=False),
         Solid(lambda p: np.maximum(wall(0.007)(p), np.maximum(10.6 - p[2] / ZW, p[2] / ZW - 14.6)), (52, 54, 58), part=wp, snow=False)]
    for a in np.arange(0, 1.01, 1 / 8):
        b = min(max(a, a0 + 0.006), a1 - 0.006)
        S.append(Solid(lambda p, b=b: np.maximum(wall(0.012)(p), (np.abs(p[0] / TW - b) - 0.0055) * TW), (74, 80, 86), part=wp, snow=False))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, 0.975, rz, 1.1), mat=sheet, part="front"))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (a - 0.016, 0.0, PLAT_Z), (a + 0.016, 0.028, 20.6), (186, 190, 192)))
    return S + benches(tile, (90, 96, 100), (90, 96, 100), at=(0.5,), c=0.06)


mosnov.island = True
mosnov.rooflights = {"min_area": 0.01}


# ----------------------------------------------------------------- more bus stations
def _stand(tile, base, lane=None, joints=0.034):
    return [bus.platform(tile, base, joints=joints)] + ([setts(tile, KERB, 0.31, lane)] if lane else [])


def bruntal(tile):
    """Bruntál (2015): one huge silver-white ring roof, long and rounded like a boat: a thick rounded rim of light grey metal, under it the white hull with dark curved ribs, on a few short
    slanting supports; a round-ended waiting room of white panels and glass, an island of sand yellow paving with dark red strips (photo Autobusové nádraží Bruntál 2026)"""
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)

    def cut(a, w):                                           # the plan: half an ellipse at each end of the island
        k = np.ones_like(a) * w
        if tile.end_a0:
            k = np.minimum(k, w * np.sqrt(np.clip(1 - (np.clip(0.46 - a, 0, 0.46) / 0.46) ** 2, 0, 1)))
        if tile.end_a1:
            k = np.minimum(k, w * np.sqrt(np.clip(1 - (np.clip(a - 0.54, 0, 0.46) / 0.46) ** 2, 0, 1)))
        return k

    def rim(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip(np.abs(z - 15.2) / 1.7, 0, 1)
        d = c - cut(a, EDGE) + 0.022 * t ** 2
        return np.maximum(np.maximum(d, np.maximum(a0 - a, a - a1)) * TW * 0.55, np.maximum(np.abs(z - 15.2) - 1.7, -0.02 * TW - p[1]) * 0.9)

    def hull(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip((13.6 - z) / 5.2, 0, 1)
        d = c - cut(a, EDGE - 0.030) * np.sqrt(np.clip(1 - t ** 2 * 0.80, 0, 1))
        return np.maximum(np.maximum(d, np.maximum(a0 - a, a - a1)) * TW * 0.5, np.maximum(8.4 - z, z - 14.0) * 0.9)

    def metal(ctx):
        out = np.where((ctx.n[:, 2] > 0.75)[:, None], noisy((186, 190, 194), ctx, 4), noisy((214, 218, 222), ctx, 4))
        return np.where((np.mod(ctx.a, 0.125) < 0.005)[:, None], out - 22, out)

    def white(ctx):
        out = noisy((240, 240, 238), ctx, 3)
        return np.where((np.mod(ctx.a + 0.0625, 0.25) < 0.012)[:, None], np.array((70, 74, 80), float), out)
    S = _stand(tile, (214, 190, 142), (128, 128, 128)) + [Solid(rim, mat=metal, part=sp), Solid(hull, mat=white, part=sp, snow=False)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.045, bus.PLAT_Z), (a + 0.030, 0.075, 9.6), 1.0), (120, 126, 132), part=sp, snow=False))
        S.append(bar(tile, (a - 0.012, KERB - 0.070, bus.PLAT_Z), (a + 0.012, KERB - 0.002, bus.PLAT_Z + 0.12), (150, 62, 56)))
    if a0 <= 0.32 and 0.68 <= a1:
        S.append(bar(tile, (0.34, 0.0, bus.PLAT_Z), (0.66, 0.060, 8.6), None, mat=lambda ctx: np.where(((np.abs(ctx.z - 5.6) < 2.0) & (np.mod(ctx.a, 0.054) > 0.006))[:, None], np.array((112, 142, 156), float), np.array((240, 240, 238), float))))
    return S


def karvina_bus(tile):
    """Karviná hl.n.: long wave-shaped roofs of ribbed grey sheet, the edge going up and down like a sine wave, on single round pale concrete posts with forked arms, blue benches, tall narrow blue
    pillars for the timetables (photo Karviná hlavní nádraží a autobusové nádraží (01))"""
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)
    wave = lambda a: 13.4 + 1.5 * np.cos(2 * np.pi * 2 * np.asarray(a))                          # noqa: E731

    def sheet(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        return np.maximum(np.maximum(np.maximum(a0 - a, a - a1), np.maximum(-c, c - EDGE)) * TW, np.maximum(wave(a) - z, z - wave(a) - 0.9) * ZW * 0.75)

    def mat(ctx):
        out = noisy((150, 154, 156), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.022) < 0.009)[:, None], out - 24, out)
        return np.where((ctx.c > EDGE - 0.006)[:, None], np.array((196, 200, 202), float), out)
    S = _stand(tile, (176, 150, 138)) + [Solid(sheet, mat=mat, part=sp)]
    for a in every(tile, 1 / 2, 0.0) + ([0.03] if tile.end_a0 else []) + ([0.97] if tile.end_a1 else []):
        b = min(max(a, a0 + 0.012), a1 - 0.012)
        S.append(Solid(lambda p, b=b: sd_cyl_z(p, b, 0.060, 0.013, bus.PLAT_Z, 14.0), (214, 212, 204), part=sp, snow=False))
        for c in (0.010, 0.130):
            S.append(Solid(lambda p, b=b, c=c: sd_capsule(p, (b, 0.060, 11.6), (b, c, 14.2), 0.6), (214, 212, 204), part=sp, snow=False))
    for a in (0.25, 0.75):
        if a0 <= a - 0.06 and a + 0.06 <= a1:
            S += [bar(tile, (a - 0.055, 0.044, 3.6), (a + 0.055, 0.068, 4.2), (40, 82, 176)), bar(tile, (a - 0.055, 0.042, 4.4), (a + 0.055, 0.046, 5.8), (40, 82, 176))]
    return S


def _blue_v(railing, base):
    return v_bus((34, 84, 172), (196, 194, 184), (214, 210, 196), (34, 84, 172), base, railing, (96, 78, 66), steel=(34, 84, 172), sign="odis",
                 doc="""Nový Jičín, Kopřivnice and Třinec: narrow islands, each under its own roof: square royal blue posts in one row with blue arms to both sides, a shallow V of ribbed sheet, at Nový Jičín
with yellow tube railings (photos Nový Jičín, autobusové nádraží (1); Kopřivnice, autobusové nádraží (1))""")


def _arched(posts_c, ads):
    def model(tile):
        """Ostrava ÚAN and Krnov: a long roof of milky plastic in a shallow arch with a royal blue edge and blue ribs on light grey round steel posts; at Krnov two arches side by side like a flying gull, ball
        lamps between them (photos Ostrava, ÚAN, stání 2, 3, 4; Krnov, autobusové nádraží (1))"""
        a0, a1 = ends(tile, 0.02)
        sp, BL = side(tile), (30, 70, 178)

        def rz(c):
            return 12.6 + 2.4 * np.sin(np.pi * np.clip(0.06 + 0.90 * c / EDGE, 0, 1))

        def pane(ctx):
            out = noisy((230, 232, 226), ctx, 3)
            return np.where(((np.mod(ctx.a, 1 / 16) < 0.007) | (ctx.c < 0.008) | (ctx.c > EDGE - 0.010))[:, None], np.array(BL, float), out)
        S = _stand(tile, (160, 140, 134) if ads else (166, 164, 160)) + [Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, rz, 0.7), mat=pane, part=sp)]
        for c in (0.004, EDGE - 0.004):
            S.append(bar(tile, (a0, c - 0.005, float(rz(c)) - 0.7), (a1, c + 0.005, float(rz(c)) + 0.7), BL, snow=True))
        for a in every(tile, 1 / 2, 1 / 4):
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, posts_c, 0.009, bus.PLAT_Z, float(rz(posts_c))), (176, 182, 186), part=sp, snow=False))
            S.append(Solid(lambda p, a=a: sd_capsule(p, (a, posts_c, 9.6), (a, 0.110 if posts_c < 0.07 else 0.030, 13.4), 0.45), (176, 182, 186), part=sp, snow=False))
            if not ads:
                S.append(Solid(lambda p, a=a: sd_capsule(p, (a + 0.09, 0.030, 10.6), (a + 0.09, 0.030, 10.6), 1.3), (246, 246, 232), part=sp, snow=False))
        if ads and tile.end_a0:
            S.append(bar(tile, (0.030, 0.030, 2.2), (0.046, 0.115, 9.4), None, mat=lambda ctx: np.where(((np.abs(ctx.n[:, 0]) > 0.6) & (np.abs(ctx.z - 5.8) < 2.9) & (np.abs(ctx.c - 0.072) < 0.034))[:, None], np.array((206, 62, 58), float), np.array(BL, float))))
        return S + bus.furniture(tile, bench=(120, 92, 70))
    return model


DIGITS = {"1": (".#.", "##.", ".#.", ".#.", "###"), "2": ("##.", "..#", ".#.", "#..", "###"), "4": ("#.#", "#.#", "###", "..#", "..#"), "5": ("###", "#..", "##.", "..#", "##.")}


def numbered(tile, digit, col, a, faces, top=12.0):
    """a pillar's material: `digit`, 3 x 5 cells of 1 x 2 screen pixels, on the broad face the viewer sees. It is laid out on the pixel grid of the finished picture (each column one step up or
    down, the middle one level with the left), so it stays sharp in both road directions and reads from left to right. faces: the pillar's c range, both edges at half a pixel (k + 0.5) / 64"""
    grid = np.array([[ch == "#" for ch in row] for row in DIGITS[digit]])

    def screen(ac, cc, z):
        c = 1 - cc if tile.near else cc
        u, v = (c, ac) if tile.orient == 0 else (ac, c)
        return (u - v) * 64, (u + v) * 32 - z * STRETCH[1]

    def mat(ctx):
        broad = ctx.n[:, 0 if tile.orient == 0 else 1] > 0.6
        x, y = screen(ctx.a, ctx.c, ctx.z)
        x0, y0 = screen(a, faces[0] if tile.near else faces[1], top)
        k = np.floor(x - x0 + 1.5).astype(int)
        step = np.where(k > 1, 1, 0) * (-1 if tile.orient == 0 else 1)
        r = np.floor((np.floor(y) - np.floor(y0) - step) / 2).astype(int)
        on = broad & (k >= 0) & (k < 3) & (r >= 0) & (r < 5) & grid[np.clip(r, 0, 4), np.clip(k, 0, 2)]
        return np.where(on[:, None], np.array((250, 250, 250), float), np.array(col, float))
    return mat


def _jablunkov(cols):
    def model(tile):
        """Jablunkov: the flat white ring roof with white panels on its edge, dark underneath, on many thin white posts and a few thick coloured pillars with a big white number (photo Jablunkov AN (březen
        2024)); drawn straight, one kerb of the ring"""
        a0, a1 = ends(tile, 0.02)
        sp = side(tile)

        def edge(ctx):
            out = np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((196, 198, 198), ctx, 4), np.array((244, 244, 242), float))
            return np.where(((np.mod(ctx.a, 1 / 12) < 0.004) & (ctx.n[:, 2] < 0.6))[:, None], out - 40, out)
        S = _stand(tile, (150, 146, 142)) + [Solid(lambda p: sd_box(p, (a0, 0.0, 14.0), (a1, EDGE, 16.6)), mat=edge, part=sp)]
        for a in every(tile, 1 / 4, 1 / 8):
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.118, 0.0065, bus.PLAT_Z, 14.2), (240, 240, 238), part=sp, snow=False))
        faces = (5.5 / 64, 7.5 / 64)
        for a, (col, digit) in ((0.25, cols[0]), (0.75, cols[1])):
            if a0 <= a - 0.04 and a + 0.04 <= a1:
                S.append(bar(tile, (a - 2.5 / 64, faces[0], bus.PLAT_Z), (a + 2.5 / 64, faces[1], 14.2), None, mat=numbered(tile, digit, col, a, faces, 10.4 if tile.near else 12.0)))
        return S + [bar(tile, (0.40, 0.030, 3.6), (0.60, 0.056, 4.2), (96, 92, 90))] * (a0 <= 0.40 and 0.60 <= a1)
    return model


def rymarov(tile):
    """Rýmařov: long roofs with light timber boards underneath and an edge of glass between dark steel fins on dark blue-grey posts, the ends coming down to the ground as a leaning curved leg, wind screens
    of glass with frosted dots (photos Autobusové nádraží Rýmařov; Rýmařov AN)"""
    a0, a1 = ends(tile, 0.02)
    sp, ST = side(tile), (72, 86, 104)

    def rz(c):
        return 12.8 + 2.6 * np.clip(c / EDGE, 0, 1)

    def top(ctx):
        out = np.where((ctx.n[:, 2] > 0.2)[:, None], noisy((112, 120, 130), ctx, 5), noisy((214, 176, 118), ctx, 8))
        return np.where((np.mod(ctx.a, 0.0625) < 0.005)[:, None], out - 16, out)
    S = _stand(tile, (164, 162, 158)) + [Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE - 0.030, rz, 0.9), mat=top, part=sp),
                                         Solid(lambda p: sd_profile(p, a0, a1, EDGE - 0.030, EDGE, rz, 0.4), (170, 204, 212), part=sp, glass=0.45),
                                         bar(tile, (a0, EDGE - 0.036, 14.0), (a1, EDGE - 0.028, 15.4), (206, 166, 108), snow=True)]
    for a in np.arange(1 / 48, 1, 1 / 24):
        if a0 <= a <= a1:
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.0022, a + 0.0022, EDGE - 0.034, EDGE + 0.002, lambda c: rz(c) - 0.3, 0.9), ST, part=sp, snow=False))
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.007, 0.040, bus.PLAT_Z), (a + 0.007, 0.054, 13.6), ST))
        S.append(bar(tile, (a - 0.055, 0.045, 3.0), (a + 0.055, 0.048, 10.4), (206, 220, 222), glass=0.55))
    for end, x0, x1 in ((tile.end_a0, 0.030, 0.105), (tile.end_a1, 0.970, 0.895)):
        if end:
            S += [Solid(lambda p, x0=x0, x1=x1: sd_capsule(p, (x0, 0.050, 0.5), ((x0 + x1) / 2 - (x1 - x0) * 0.22, 0.050, 8.4), 1.2), ST, part=sp), Solid(lambda p, x0=x0, x1=x1: sd_capsule(p, ((x0 + x1) / 2 - (x1 - x0) * 0.22, 0.050, 8.4), (x1, 0.050, 13.6), 1.2), ST, part=sp)]
    return S + bus.furniture(tile, bench=(186, 142, 92))


def tesin_bus(tile):
    """Český Těšín (2022): a long flat anthracite roof slab with a light grey edge on square dark grey posts, under it blocks of orange-red brick and a glazed waiting room in black frames, brown slatted
    benches (after the list's description of the street view; no free photograph of the finished terminal)"""
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)
    S = _stand(tile, (166, 164, 160), (196, 194, 188)) + [Solid(lambda p: sd_box(p, (a0, 0.0, 14.0), (a1, EDGE, 15.6)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((74, 78, 84), ctx, 5), np.array((206, 210, 212), float)), part=sp)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.010, 0.106, bus.PLAT_Z), (a + 0.010, 0.124, 14.0), (72, 76, 82)))

    def brick(ctx):
        out = noisy((190, 88, 58), ctx, 10)
        return np.where((np.mod(ctx.z, 0.9) < 0.25)[:, None], out + 16, out)
    if a0 <= 0.24 and 0.82 <= a1:
        S += [bar(tile, (0.26, 0.0, bus.PLAT_Z), (0.46, 0.060, 14.0), None, mat=brick),
              bar(tile, (0.46, 0.0, bus.PLAT_Z), (0.80, 0.056, 12.4), None, mat=lambda ctx: np.where(((np.mod(ctx.a - 0.46, 0.068) < 0.008) | (np.abs(ctx.z - 12.0) < 0.5) | (np.abs(ctx.z - 7.6) < 0.3))[:, None], np.array((40, 42, 46), float), np.array((126, 152, 162), float)))]
    return S


def hranecnik(tile):
    """Ostrava-Hranečník: broad flat roofs of milky glass in a royal blue steel grid, tilted a little upwards, on two rows of thick round blue posts, brown slatted benches (after the list's description of the
    street view)"""
    a0, a1 = ends(tile, 0.02)
    sp, BL = side(tile), (32, 84, 178)

    def rz(c):
        return 13.4 + 1.8 * np.clip(c / EDGE, 0, 1)

    def grid(ctx):
        out = noisy((222, 230, 228), ctx, 3)
        return np.where(((np.mod(ctx.a, 1 / 12) < 0.007) | (np.mod(ctx.c, EDGE / 2) < 0.006) | (ctx.c > EDGE - 0.007))[:, None], np.array(BL, float), out)
    S = _stand(tile, (168, 164, 160)) + [Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, rz, 0.8), mat=grid, part=sp), bar(tile, (a0, EDGE - 0.006, 14.6), (a1, EDGE + 0.001, 16.2), BL, snow=True)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.088, 0.014, bus.PLAT_Z, 14.4), BL, part=sp, snow=False))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.0, EDGE, lambda c: rz(c) - 1.0, 1.0), BL, part=sp, snow=False))
    return S + bus.furniture(tile, bench=(130, 90, 62))


def ostrava_band(tile):
    """Ostrava hl.n., the forecourt: a very long flat roof with a thick rounded band of silver metal for its edge, dark brown metal underneath, on single thick round steel posts, red-brown and grey paving
    (photos 2025 Ostrava hlavní nádraží; Ostrava station 2026 1)"""
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)

    def band(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        return np.maximum(np.maximum(a0 - a, a - a1) * TW, np.hypot((c - EDGE + 0.024) * TW, (z - 15.0) * ZW) - 2.15)

    def metal(ctx):
        out = noisy((198, 204, 208), ctx, 5)
        return np.where((np.mod(ctx.a, 0.125) < 0.004)[:, None], out - 30, out)
    S = _stand(tile, (168, 128, 114)) + [Solid(lambda p: sd_box(p, (a0, 0.0, 14.2), (a1, EDGE - 0.024, 15.6)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((150, 150, 148), ctx, 6), np.array((86, 70, 62), float)), part=sp), Solid(band, mat=metal, part=sp)]
    for a in every(tile, 1.0, 0.5):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.066, 0.017, bus.PLAT_Z, 14.4), (176, 182, 188), part=sp, snow=False))
    return S + bus.furniture(tile, bench=(96, 84, 76))


MODELS = {
    "msk_trinec": trinec, "msk_trinec_open": open_platform(base=TR_BASE, line=YELLOW, post=(150, 154, 158), kind="cobra", bench=(150, 152, 154)),
    "msk_opava": opava, "msk_opava_open": open_platform(base=OP_BASE, line=YELLOW, post=(150, 154, 158), kind="led", bench=(90, 94, 98)), "msk_opava_wing": opava_wing,
    "msk_frydek": frydek, "msk_frydek_open": open_platform(base=FM_BASE, line=YELLOW, post=(120, 126, 124), kind="cobra", bench=(110, 86, 66)),
    "msk_havirov": clear(havirov, (238, 238, 234)), "msk_havirov_gate": clear(havirov_gate, (238, 238, 234)), "msk_svinov_bus": clear(svinov_bus, (190, 212, 212)),
}
MODELS.update({
    "msk_vitkovice": vitkovice, "msk_vitkovice_open": open_platform(base=VI_BASE, tactile=False, post=(150, 156, 160), kind="cobra", bench=(60, 128, 136)),
    "msk_suchdol": suchdol, "msk_suchdol_open": open_platform(base=SU_BASE, line=YELLOW, post=(150, 156, 160), kind="cobra", bench=(112, 86, 66)),
    "msk_bohumin": _bohumin(False), "msk_bohumin_stairs": _bohumin(True), "msk_bohumin_open": open_platform(base=BO_BASE, line=YELLOW, post=(150, 156, 160), kind="led", bench=(112, 82, 60)),
    "msk_studenka": studenka, "msk_studenka_open": open_platform(base=ST_BASE, line=YELLOW, post=(150, 156, 160), kind="cobra", bench=(46, 84, 150)),
    "msk_ostrava": ostrava_hl, "msk_ostrava_open": open_platform(base=HL_BASE, tactile=False, post=(150, 156, 160), kind="cobra", bench=(60, 84, 140)),
    "msk_havirov_rail": havirov_rail, "msk_havirov_rail_open": open_platform(base=HA_BASE, line=YELLOW, post=(120, 126, 132), kind="led", bench=(120, 92, 70)),
    "msk_vitkovice_over": msk_bridge.over(vitkovice), "msk_vitkovice_stairs": msk_bridge.stairs(VI_BASE), "msk_vitkovice_stairs_back": msk_bridge.stairs(VI_BASE, back=True),
    "msk_mosnov": mosnov,
    "msk_bruntal": clear(bruntal, (186, 190, 194)), "msk_karvina": clear(karvina_bus, (150, 154, 156)), "msk_blue_v": _blue_v((226, 184, 48), (166, 160, 154)), "msk_blue_v_plain": _blue_v(None, (150, 148, 146)),
    "msk_uan": clear(_arched(0.036, True), (230, 232, 226)), "msk_krnov": clear(_arched(0.070, False), (230, 232, 226)), "msk_jablunkov_a": clear(_jablunkov((((206, 48, 44), "1"), ((232, 130, 40), "2"))), (196, 198, 198)),
    "msk_jablunkov_b": clear(_jablunkov((((60, 150, 80), "4"), ((40, 84, 180), "5"))), (196, 198, 198)), "msk_rymarov": clear(rymarov, (112, 120, 130)), "msk_tesin": clear(tesin_bus, (74, 78, 84)), "msk_hranecnik": clear(hranecnik, (222, 230, 228)),
    "msk_ostrava_band": clear(ostrava_band, (150, 150, 148)),
})


def frydek_bus(tile):
    """Frýdek-Místek, the bus station until the new terminal at the railway station: the wide roof of dark grey ribbed sheet on thick round steel columns with a barrel of clear plastic along its crown, brown-grey block paving, slatted benches, blue bins
    (photo 2021 Frýdek Bus station)"""
    dark, a0, a1 = (72, 76, 82), *ends(tile, 0.02)

    def sheet(ctx):
        out = noisy((104, 108, 114), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.026) < 0.010)[:, None], out - 16, out)
        crown = ctx.c < 0.030
        out = np.where(crown[:, None], np.where((np.mod(ctx.a, 1 / 16) < 0.010)[:, None], np.array((92, 96, 102), float), np.array((206, 216, 220), float)), out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(dark, float), out)
    S = [bus.platform(tile, (164, 152, 144), (166, 92, 82), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, -0.004, bus.EDGE + 0.004, lambda c: 15.2 - 1.2 * np.clip(np.asarray(c) / bus.EDGE, 0, 1) + 1.3 * np.sqrt(np.clip(1 - (np.asarray(c) / 0.030) ** 2, 0, 1)), 0.9), mat=sheet, part=side(tile))]
    S += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.070, 0.0125, bus.PLAT_Z, 14.4), dark, part=side(tile), snow=False) for a in every(tile, 1 / 2, 1 / 4)]
    return S + bus.furniture(tile, bench=(122, 100, 80))


MODELS["msk_frydek_bus"] = clear(frydek_bus, (150, 154, 160))
for _k in ("msk_frydek_bus", "msk_bruntal", "msk_karvina", "msk_uan", "msk_krnov", "msk_jablunkov_a", "msk_jablunkov_b", "msk_rymarov", "msk_tesin", "msk_hranecnik", "msk_ostrava_band"):
    MODELS[_k] = signs.signed(MODELS[_k], "odis")
for _k in ("msk_blue_v", "msk_uan", "msk_blue_v_plain", "msk_tesin", "msk_havirov", "msk_ostrava_band"):
    MODELS[_k + "_bs"] = both(MODELS[_k])                                       # one road tile with a stand on each kerb
for _k in ("msk_trinec", "msk_opava", "msk_frydek", "msk_opava_wing"):
    MODELS[_k].island = _k != "msk_opava_wing"
trinec.rooflights = {}

"""Railway platforms and bus stations of the Moravskoslezský kraj (group StationsMSK), on the parts of rail.py, brno.py and bus.py.
After the list of the Moravskoslezský timetable session of 2026-12-23 (stations.md) and the Wikimedia Commons photographs named per model."""
from __future__ import annotations

import numpy as np

import bus
from brno import v_canopy
from bus import EDGE, KERB, every, setts
from core import Solid, TW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import bar
from metro import ends, noisy, side
from pak_road import nocut
from rail import CAN_C, PLAT_Z, YELLOW, benches, edge_sign, open_platform, platform
from zlk_st import clear, number_post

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
    return S + number_post(tile, 0.24, (52, 54, 56)) + bus.furniture(tile, bench=(120, 92, 70))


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
    return S + number_post(tile, 0.40, (80, 84, 88)) + bus.furniture(tile, bench=(108, 112, 116))


MODELS = {
    "msk_trinec": trinec, "msk_trinec_open": open_platform(base=TR_BASE, line=YELLOW, post=(150, 154, 158), kind="cobra", bench=(150, 152, 154)),
    "msk_opava": opava, "msk_opava_open": open_platform(base=OP_BASE, line=YELLOW, post=(150, 154, 158), kind="led", bench=(90, 94, 98)), "msk_opava_wing": opava_wing,
    "msk_frydek": frydek, "msk_frydek_open": open_platform(base=FM_BASE, line=YELLOW, post=(120, 126, 124), kind="cobra", bench=(110, 86, 66)),
    "msk_havirov": clear(havirov, (238, 238, 234)), "msk_havirov_gate": clear(havirov_gate, (238, 238, 234)), "msk_svinov_bus": clear(svinov_bus, (190, 212, 212)),
}
for _k in ("msk_trinec", "msk_opava", "msk_frydek", "msk_opava_wing"):
    MODELS[_k].island = _k != "msk_opava_wing"
trinec.rooflights = {}

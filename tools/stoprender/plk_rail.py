"""Railway platforms of the Plzeňský kraj (group StationsPLK), on the parts of rail.py and brno.py. After the list of the Plzeň timetable session
of 2026-12-22 (stations_rail.md) and the photographs named per model."""
from __future__ import annotations

import numpy as np

from brno import v_canopy
from core import Solid, TW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import bar
from metro import ends, noisy, side
from rail import CAN_C, PLAT_Z, YELLOW, benches, edge_sign, open_platform, platform
from rail import every

TEAL, BROWN = (34, 104, 92), (124, 84, 60)
PL_BASE = (194, 182, 160)


def island(model):
    model.island = True
    model.rooflights = {}
    return model


@island
def plzen(tile):
    """Plzeň hl.n.: wide islands under a folded roof of grey seamed sheet, a low saddle in the middle between two rows of teal-green cast iron columns, both edges
    rising again outside them; sand-grey slabs, a dark grooved strip with a yellowish line, brown benches (the kraj's aerial view of 2025; Bahnhof Pilsen,
    Tschechien)"""
    sp, cc = side(tile), 0.150
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=PL_BASE, line=(214, 188, 96))]

    def rz(c):
        return 13.0 + np.where(c < cc, 1.7 * (1 - c / cc), 2.2 * (c - cc) / (CAN_C - cc))

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.2
        out = np.where(up[:, None], noisy((146, 152, 156), ctx, 5), noisy((132, 84, 64), ctx, 6))
        out = np.where((np.mod(ctx.a, 0.036) < 0.007)[:, None], out - 18, out)
        return np.where((up & (np.abs(ctx.c - cc) < 0.012))[:, None], np.array((112, 116, 118), float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.006, 14.7), (a1, CAN_C + 0.002, 16.3)), (58, 74, 70), part=sp))
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, cc, 0.0095, PLAT_Z, 13.2), TEAL, part=sp, snow=False))
        for z in (PLAT_Z, 6.4, 11.0):
            S.append(Solid(lambda p, a=a, z=z: sd_cyl_z(p, a, cc, 0.015, z, z + 0.8), TEAL, part=sp, snow=False))
        for d in (-0.062, 0.062):
            S.append(Solid(lambda p, a=a, d=d: sd_capsule(p, (a, cc, 10.6), (a, cc + d, 13.2), 0.40), TEAL, part=sp, snow=False))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.0, CAN_C, lambda c: rz(c) - 1.1, 1.1), TEAL, part=sp, snow=False))
    return S + benches(tile, BROWN, (190, 194, 196), at=(0.34, 0.67), c=0.05) + edge_sign(tile, (0.5,), z=(10.4, 12.4), c=cc + 0.02)


@island
def plzen_head(tile):
    """Plzeň hl.n., the head platform between the dead-end tracks: a long half-round barrel roof of dark green steel and sheet, light along the crown, on two rows of
    square posts; small grey setts between pale slabs (the list's description after vlakemjednoduse.cz)"""
    sp, G, cp = side(tile), (40, 78, 62), 0.215
    a0, a1 = ends(tile, 0.04)

    def base(ctx):
        out = noisy((206, 200, 188), ctx, 7)
        mid = ctx.c < 0.20
        out = np.where(mid[:, None], noisy((146, 146, 144), ctx, 16), out)
        return np.where((ctx.c > 0.352)[:, None], np.array((196, 190, 178), float), out)
    S = platform(tile, base=(206, 200, 188), tactile=False)
    S.mat = base
    S = [S]

    def rz(c):
        return 11.4 + 5.0 * np.sqrt(np.clip(1 - (c / (CAN_C - 0.01)) ** 2, 0, 1))

    def sheet(ctx):
        out = noisy((58, 104, 84), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.0625) < 0.006)[:, None], out - 16, out)
        return np.where((ctx.c < 0.045)[:, None], np.array((196, 214, 206), float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C - 0.012, rz, 0.7), mat=sheet, part=sp))
    for z in (10.2, 11.6):
        S.append(bar(tile, (a0, cp - 0.004, z - 0.3), (a1, cp + 0.004, z + 0.3), G))
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.010, cp - 0.010, PLAT_Z), (a + 0.010, cp + 0.010, 12.4), G))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.0, CAN_C - 0.012, lambda c: rz(c) - 0.8, 0.9), G, part=sp, snow=False))
    return S + benches(tile, BROWN, (60, 64, 66), at=(0.34, 0.67), c=0.05)


K_BLUE, K_BASE = (30, 74, 178), (170, 160, 148)
klatovy = v_canopy(K_BLUE, K_BLUE, (196, 198, 198), (120, 130, 150), K_BASE, fascia=K_BLUE, rise=2.8, z0=13.0, tactile=False, line=(222, 190, 62))
R_TEAL, R_BASE = (26, 66, 88), (172, 172, 170)
rokycany = v_canopy(R_TEAL, R_TEAL, (150, 154, 156), (146, 152, 156), R_BASE, rise=2.0, z0=13.6, line=YELLOW)
H_RED, H_BASE = (138, 28, 40), (206, 202, 192)
horazdovice = v_canopy(H_RED, H_RED, (156, 158, 160), (128, 122, 120), H_BASE, fascia=H_RED, rise=2.6, z0=13.0, line=(226, 170, 64))
S_BASE, ANTH = (198, 192, 180), (54, 58, 62)


def slovany(tile):
    """Plzeň-Slovany (2023): an outer platform of large pale slabs, a slim anthracite shelter with glass walls and a flat roof planted with yellow and red-brown stonecrop,
    a brown slatted bench, the dark blue board (the kraj's presentation of 2025, page 2)"""
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=S_BASE, line=YELLOW)]
    b0, b1, c0, c1, zt = 0.22, 0.78, 0.030, 0.165, PLAT_Z + 9.6
    if a0 <= b0 - 0.02 and b1 + 0.02 <= a1:
        def green(ctx):
            k = np.mod(np.floor(ctx.a / 0.016) * 7 + np.floor(ctx.c / 0.013) * 5 + np.floor(ctx.a * 41 + ctx.c * 67), 6)
            out = noisy((172, 158, 62), ctx, 26)
            out = np.where((k < 2)[:, None], noisy((150, 84, 58), ctx, 22), out)
            out = np.where((k == 3)[:, None], noisy((122, 132, 66), ctx, 20), out)
            rim = (ctx.a - b0 < -0.008) | (ctx.a - b1 > 0.008) | (ctx.c < c0 + 0.002) | (ctx.c > c1 - 0.002) | (ctx.n[:, 2] < 0.5)
            return np.where(rim[:, None], np.array(ANTH, float), out)
        S.append(Solid(lambda p: sd_box(p, (b0 - 0.018, c0 - 0.012, zt), (b1 + 0.018, c1 + 0.012, zt + 1.3)), mat=green, part=side(tile)))
        S += [bar(tile, (b0, c0 - 0.002, PLAT_Z + 0.8), (b1, c0 + 0.002, zt), (196, 212, 214), glass=0.6)]
        for a in (b0, b1):
            S.append(bar(tile, (a - 0.002, c0, PLAT_Z + 0.8), (a + 0.002, c1 - 0.03, zt), (196, 212, 214), glass=0.6))
        for a in np.linspace(b0, b1, 5):
            S.append(bar(tile, (a - 0.005, c0 - 0.005, PLAT_Z), (a + 0.005, c0 + 0.005, zt), ANTH))
        for a in np.linspace(b0, b1, 3):
            S.append(bar(tile, (a - 0.005, c1 - 0.005, PLAT_Z), (a + 0.005, c1 + 0.005, zt), ANTH))
        S.append(bar(tile, (b0 + 0.06, c0 + 0.024, PLAT_Z + 1.6), (b1 - 0.06, c0 + 0.052, PLAT_Z + 2.2), (134, 88, 60)))
    return S


slovany.rooflights = {}
_o = dict(line=YELLOW)
MODELS = {
    "plk_plzen": plzen, "plk_plzen_open": open_platform(base=PL_BASE, line=(214, 188, 96), post=(150, 156, 160), kind="cobra", bench=BROWN), "plk_plzen_head": plzen_head,
    "plk_klatovy": klatovy, "plk_klatovy_open": open_platform(base=K_BASE, tactile=False, line=(222, 190, 62), post=(150, 156, 160), kind="cobra", bench=BROWN),
    "plk_rokycany": rokycany, "plk_rokycany_open": open_platform(base=R_BASE, post=(150, 156, 160), kind="led", bench=(44, 84, 140), **_o),
    "plk_horazdovice": horazdovice, "plk_horazdovice_open": open_platform(base=H_BASE, line=(226, 170, 64), post=(150, 156, 160), kind="led", bench=(150, 40, 44)),
    "plk_slovany": slovany, "plk_slovany_open": open_platform(base=S_BASE, post=ANTH, kind="led", bench=(134, 88, 60), **_o),
}
MODELS["plk_slovany_open"].island = False

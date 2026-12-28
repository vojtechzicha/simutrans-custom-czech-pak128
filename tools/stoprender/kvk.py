"""Railway platforms of the Karlovarský kraj (group StationsKVK): Cheb and both roofs of Karlovy Vary, horní nádraží. After the list of the Karlovarský timetable session of 28 December 2026 (stations_rail.md, nos. 2, 3, 6) and the photographs
named per model; the albums of atlasdrah.net were looked at only."""
from __future__ import annotations

import numpy as np

from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from brno import v_canopy
from metro import ends, noisy, side
from pak_road import nocut
from rail import SODIUM, CAN_C, PLAT_Z, YELLOW, benches, every, open_platform, platform

GREY, BLUE, RED = (196, 202, 206), (30, 84, 170), (216, 40, 42)


def bar(tile, lo, hi, col=None, mat=None, glass=0.0, snow=False, part=None):
    return Solid(lambda p: sd_box(p, lo, hi), col or (160, 160, 160), part or side(tile), glass, mat, snow)


CHEB_BASE, KV_BASE = (188, 180, 164), (190, 182, 168)


def cheb(tile):
    """Cheb: a wide, slightly crooked butterfly roof with a strong blue edge on pairs of light grey steel posts that open like a V, a bright red triangle where they meet the roof (photo Cheb nádraží srpen 2022 (1); album 10990)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.2

    def rz(c):
        return z0 + 3.2 * np.clip((np.asarray(c) + 0.02) / (CAN_C + 0.02), 0, 1)

    def sheet(ctx):
        out = noisy((152, 164, 174), ctx, 5)
        out = np.where((np.mod(ctx.a, 1 / 12) < 0.008)[:, None], out - 18, out)
        edge = (ctx.c > CAN_C - 0.016) | (tile.end_a0 & (ctx.a < a0 + 0.014)) | (tile.end_a1 & (ctx.a > a1 - 0.014))
        return np.where((edge | (ctx.n[:, 2] < 0.4))[:, None], np.array(BLUE, float), out)
    def edge_(ctx):
        """the triangles sit under the roof, where the player never sees them, so the edge shows them"""
        u = np.abs(np.mod(ctx.a, 0.25) - 0.125)
        return np.where(((ctx.n[:, 2] < 0.5) & (u < 0.050 * np.clip((ctx.z - z0 - 1.9) / 2.4, 0, 1)))[:, None], np.array(RED, float), np.array(BLUE, float))
    S = [platform(tile, base=CHEB_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.0), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.006, z0 + 1.9), (a1, CAN_C + 0.004, z0 + 4.7), mat=edge_)]
    V = []
    for a in every(tile, 1 / 2, 1 / 4):
        for s in (-1, 1):
            V.append(Solid(lambda p, a=a, s=s: sd_capsule(p, (a + s * 0.010, 0.012, PLAT_Z), (a + s * 0.085, 0.040, z0 - 0.2), 0.85), GREY, sp, snow=False))

        def tri(p, a=a):
            x, z = np.abs(p[0] / TW - a), p[2] / ZW
            return np.maximum(np.maximum((x - 0.085) * TW, np.abs(p[1] / TW - 0.044) * TW - 0.6), np.maximum((z - z0 - 0.6) * ZW, (z0 - 4.2 + x / 0.085 * 4.0 - z) * ZW * 0.5))
        V.append(Solid(tri, RED, sp, snow=False))
    return S + nocut(V) + benches(tile, (136, 96, 66), (70, 74, 78), at=(0.0, 0.5, 1.0), c=0.05)


def kv_new(tile):
    """Karlovy Vary, the platforms of 2017: a thin flat roof of light grey steel on plain round posts, a field of open slats in it, sand-grey paving (album 10967, 33 and 37)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)

    def sheet(ctx):
        out = noisy((198, 200, 200), ctx, 4)
        slat = (np.abs(ctx.a - 0.5) < 0.26) & (ctx.c > 0.10) & (ctx.c < 0.24)
        out = np.where(slat[:, None], np.where((np.mod(ctx.a, 0.026) < 0.012)[:, None], np.array((112, 116, 120), float), np.array((226, 228, 228), float)), out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((164, 168, 170), float), out)
    S = [platform(tile, base=KV_BASE, line=YELLOW), bar(tile, (a0, -0.01, 14.2), (a1, CAN_C, 15.4), mat=sheet, snow=True)]
    P = [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.014, 0.0095, PLAT_Z, 14.4), (188, 192, 194), sp, snow=False) for a in every(tile, 1 / 3, 1 / 6)]
    if tile.end_a0:
        P += [bar(tile, (a0 + 0.06, 0.0, PLAT_Z), (a0 + 0.20, 0.090, 14.2), (238, 238, 236)), bar(tile, (a0 + 0.075, 0.088, PLAT_Z), (a0 + 0.165, 0.092, 9.6), (120, 138, 148))]
    return S + nocut(P) + benches(tile, (120, 122, 124), (70, 74, 78), at=(0.5,), c=0.05)


def kv_iron(tile):
    """Karlovy Vary, the protected iron roof over the dead-end track: a hall-like roof on two rows of blue-grey cast iron columns with ornamental brackets, dark grey sheet with a raised lantern along the crown, globe lamps, a blue railing on
    the far side (photo Karlovy Vary, Památkově chráněný přístřešek (3), December 2026; album 10967, 18 and 31)"""
    a0, a1 = ends(tile, 0.04)
    iron, blue = (128, 152, 166), (36, 96, 178)
    c_in, c_out, cm = 0.300, 0.760, 0.530                                         # the column rows: on the platform and beyond the track; the crown between them
    z0, zr = 13.6, 18.0

    def rz(c):
        return zr - (zr - z0) * np.abs(np.asarray(c) - cm) / 0.335

    def sheet(ctx):
        out = noisy((92, 98, 106), ctx, 6)
        out = np.where((np.mod(ctx.a, 1 / 16) < 0.008)[:, None], out - 16, out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((116, 66, 52), float), out)
    front = "front"
    S = [platform(tile, base=KV_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, cm - 0.335, cm + 0.335, rz, 0.9), mat=sheet, part=front),
         bar(tile, (a0 + 0.01, cm - 0.060, zr - 0.4), (a1 - 0.01, cm + 0.060, zr + 1.5), (110, 74, 60), part=front), Solid(lambda p: sd_profile(p, a0, a1, cm - 0.090, cm + 0.090, lambda c: zr + 2.6 - 10.0 * np.abs(np.asarray(c) - cm), 0.7), mat=sheet, part=front)]
    P = []
    for c, sgn, prt in ((c_in, 1, side(tile)), (c_out, -1, "back" if tile.near else "front")):
        for a in every(tile, 1 / 3, 1 / 6):
            P += [Solid(lambda p, a=a, c=c: sd_cyl_z(p, a, c, 0.0085, 1.0, float(rz(c)) - 0.6), iron, prt, snow=False), Solid(lambda p, a=a, c=c: sd_cyl_z(p, a, c, 0.014, 1.0, 3.6), iron, prt, snow=False)]
            for da in (-0.060, 0.060):
                P.append(Solid(lambda p, a=a, c=c, da=da: sd_capsule(p, (a, c, 9.6), (a + da, c, float(rz(c)) - 0.9), 0.5), iron, prt, snow=False))
        P.append(bar(tile, (a0, c - 0.005, float(rz(c)) - 1.5), (a1, c + 0.005, float(rz(c)) - 0.6), iron, part=prt))
    P += [bar(tile, (a0, c_out + 0.030, z - 0.3), (a1, c_out + 0.036, z + 0.3), blue, part="back" if tile.near else "front") for z in (3.0, 5.0)] + [bar(tile, (a - 0.004, c_out + 0.029, 0), (a + 0.004, c_out + 0.037, 5.3), blue, part="back" if tile.near else "front") for a in every(tile, 1 / 10, 1 / 20)]
    return S + nocut(P) + benches(tile, (128, 92, 62), (60, 64, 68), at=(0.5,), c=0.08)


ML_BASE, SO_BASE = (184, 172, 160), (182, 176, 166)
ML_DARK, SO_GREEN = (70, 76, 84), (38, 92, 70)


def marianske(tile):
    """Mariánské Lázně, the island: a long wing roof of dark sheet in a soft double curve on pairs of dark grey cast iron columns with ring and capital, honey-brown boards underneath, a strip of glass along the crown, the blue board across its
    end (photo Mariánské Lázně, Ostrovní nástupiště, 2021)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.6

    def rz(c):
        t = np.clip(np.asarray(c) / CAN_C, 0, 1)
        return z0 + 2.0 * np.sqrt(np.clip(1 - (t / 0.5) ** 2, 0, 1)) + 1.9 * np.clip((t - 0.45) / 0.55, 0, 1) ** 1.6

    def sheet(ctx):
        out = noisy((102, 110, 120), ctx, 5)
        out = np.where((np.mod(ctx.a, 1 / 14) < 0.008)[:, None], out - 16, out)
        gl = (ctx.c < 0.050) & (ctx.n[:, 2] > 0.3)
        out = np.where(gl[:, None], np.where((np.mod(ctx.a, 1 / 14) < 0.010)[:, None], np.array(ML_DARK, float), np.array((168, 190, 204), float)), out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((172, 118, 70), float), out)
    S = [platform(tile, base=ML_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.9), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.005, z0 + 0.7), (a1, CAN_C + 0.003, z0 + 2.9), ML_DARK)]
    P = []
    for a in every(tile, 1 / 3, 1 / 6):
        P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.055, 0.0080, PLAT_Z, z0 + 0.4), ML_DARK, sp, snow=False), Solid(lambda p, a=a: sd_cyl_z(p, a, 0.055, 0.0135, PLAT_Z, PLAT_Z + 2.2), ML_DARK, sp, snow=False),
              Solid(lambda p, a=a: sd_cyl_z(p, a, 0.055, 0.0135, z0 - 1.6, z0 - 0.7), ML_DARK, sp, snow=False)]
        P += [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.055, z0 - 2.4), (a + s * 0.055, 0.055, z0 + 0.4), 0.6), ML_DARK, sp, snow=False) for s in (-1, 1)]
    for on, e in ((tile.end_a0, a0), (tile.end_a1, a1)):
        if on:
            P.append(bar(tile, (e - 0.006, 0.0, z0 - 3.4), (e + 0.006, 0.115, z0 - 0.8), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 + 2.1) < 0.75) & (ctx.c < 0.100) & (np.mod(ctx.c, 0.020) < 0.013))[:, None], np.array((244, 246, 248), float), np.array(BLUE, float))))
    return S + nocut(P) + benches(tile, (150, 104, 66), (60, 64, 70), at=(0.0, 0.5, 1.0), c=0.05)


sokolov = v_canopy(SO_GREEN, SO_GREEN, (120, 128, 126), (108, 122, 118), SO_BASE, fascia=SO_GREEN, rise=2.2, z0=13.4, tactile=False, line=YELLOW)

cheb.island = kv_new.island = marianske.island = sokolov.island = True
cheb.rooflights = kv_new.rooflights = marianske.rooflights = {"zmin": 13.0}
kv_iron.rooflights = {"zmin": 13.0, "lo": 0.30, "hi": 0.62}

# Nové Sedlo u Lokte: two wide old islands of asphalt and slabs, a thin butterfly roof of dark sheet on light blue steel posts and arms (atlasdrah.net, May 2023, looked at only)
NS_BLUE, NS_BASE = (124, 172, 210), (152, 148, 142)
nove_sedlo = v_canopy(NS_BLUE, NS_BLUE, (150, 156, 158), (92, 94, 98), NS_BASE, fascia=(104, 108, 112), rise=2.2, z0=13.4, tactile=False, line=YELLOW)
MODELS = {"kvk_ns": nove_sedlo, "kvk_ns_open": open_platform(base=NS_BASE, line=YELLOW, post=(150, 156, 160), kind="cobra", head=SODIUM), "kvk_cheb": cheb, "kvk_cheb_open": open_platform(base=CHEB_BASE, line=YELLOW, post=(170, 176, 180), kind="led"), "kvk_kv": kv_new, "kvk_kv_open": open_platform(base=KV_BASE, line=YELLOW, post=(196, 200, 202), kind="led"), "kvk_kv_iron": kv_iron,
          "kvk_ml": marianske, "kvk_ml_open": open_platform(base=ML_BASE, line=YELLOW, post=ML_DARK, kind="led"), "kvk_so": sokolov, "kvk_so_open": open_platform(base=SO_BASE, line=YELLOW, post=SO_GREEN, kind="cobra")}

"""Railway platforms of the Liberecký kraj (group StationsLBK), after the list of the Liberecký timetable session (stations_rail.md nos. 1 and 5, 28 December 2026) and the photographs on Wikimedia Commons named per model."""
from __future__ import annotations

import numpy as np

from core import Solid, sd_capsule, sd_cyl_z, sd_profile
from kvk import bar
from metro import ends, noisy, side
from pak_road import nocut
from rail import CAN_C, PLAT_Z, YELLOW, benches, every, open_platform, platform

IRON, TILE, SHEET = (196, 204, 200), (182, 166, 140), (116, 118, 120)


def liberec(stairs=False):
    def model(tile):
        """Liberec, the old iron roofs beside the island building: slender ringed columns painted grey-white, a long dark roof that rises towards the track, in the middle a higher part with a strip of glass; a floor of small ochre tiles; on the piece with the stairs
        the blue-grey railing with crossed bars and its stone posts (photos Liberec station 2022 4; Liberec - nádraží (stav květen 2025) (3) and (5))"""
        a0, a1, sp = *ends(tile, 0.04), side(tile)
        z0 = 12.6

        def rz(c):
            c = np.asarray(c)
            return np.where(c < 0.045, z0 + 3.4, z0 + 1.9 * np.clip((c - 0.045) / (CAN_C - 0.045), 0, 1))

        def sheet(ctx):
            out = noisy(SHEET, ctx, 6)
            out = np.where((np.mod(ctx.a, 1 / 6) < 0.008)[:, None], out - 14, out)
            glass = (ctx.c < 0.052) & (ctx.n[:, 2] < 0.5) & (ctx.z < z0 + 3.0)
            return np.where(glass[:, None], np.where((np.mod(ctx.a, 0.055) < 0.008)[:, None], np.array((150, 158, 162), float), np.array((214, 228, 230), float)), np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((86, 84, 84), float), out))
        S = [platform(tile, base=TILE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, 0.044, CAN_C, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, -0.002, z0 - 0.2), (a1, 0.046, z0 + 3.6), mat=sheet), bar(tile, (a0, CAN_C - 0.006, z0 + 1.0), (a1, CAN_C + 0.003, z0 + 2.7), (92, 90, 90))]
        P = []
        for a in every(tile, 1 / 3, 1 / 6):
            P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.118, 0.0070, PLAT_Z, z0 + 1.4), IRON, sp, snow=False), Solid(lambda p, a=a: sd_cyl_z(p, a, 0.118, 0.0120, PLAT_Z, PLAT_Z + 1.6), IRON, sp, snow=False), Solid(lambda p, a=a: sd_cyl_z(p, a, 0.118, 0.0115, z0 - 1.6, z0 - 0.7), IRON, sp, snow=False)]
            P += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.118, z0 - 1.2), (a, 0.060, z0 + 0.2), 0.5), IRON, sp, snow=False)]
        for on, e in ((tile.end_a0, a0), (tile.end_a1, a1)):
            if on:
                P.append(bar(tile, (e - 0.006, 0.0, z0 - 1.8), (e + 0.006, 0.090, z0 + 0.2), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 + 0.8) < 0.6) & (ctx.c < 0.080) & (np.mod(ctx.c, 0.018) < 0.012))[:, None], np.array((244, 246, 248), float), np.array((34, 58, 124), float))))
        if stairs:
            def cross(ctx):
                u, v = np.mod(ctx.a, 0.085) / 0.085, (ctx.z - PLAT_Z) / 4.2
                x = (np.abs(u - v) < 0.12) | (np.abs(u + v - 1) < 0.12) | (v > 0.88) | (v < 0.10) | (u < 0.10)
                return np.where(x[:, None], np.array((74, 90, 108), float), np.array((186, 180, 164), float))
            P += [bar(tile, (0.18, 0.078, PLAT_Z), (0.82, 0.083, PLAT_Z + 4.2), mat=cross), bar(tile, (0.18, -0.005, PLAT_Z), (0.82, 0.072, PLAT_Z + 0.15), (54, 54, 58))]
            P += [bar(tile, (a - 0.014, 0.070, PLAT_Z), (a + 0.014, 0.092, PLAT_Z + 5.0), (206, 190, 158)) for a in (0.18, 0.82)]
            return S + nocut(P)
        return S + nocut(P) + benches(tile, (150, 154, 156), (110, 114, 118), at=(0.0, 0.5, 1.0), c=0.05)
    model.island = True
    model.rooflights = {"zmin": 13.0}
    return model


def liberec5(tile):
    """Liberec, platform 5: grey steel columns with brackets, the roof in two low waves with light brown timber underneath, whose colour is drawn on its edge, a blue tube railing, the blue board Liberec standing on the end of the roof (photo RD 190714 stanice Liberec, nástupiště 5)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0, GREY, WOOD = 13.0, (120, 130, 142), (190, 134, 80)

    def rz(c):
        return z0 + 1.5 * np.abs(np.sin(np.clip(np.asarray(c) / CAN_C, 0, 1) * np.pi * 0.95 + 0.4))

    def sheet(ctx):
        out = noisy((150, 152, 152), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.035) < 0.010)[:, None], out - 12, out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(WOOD, float), out)
    S = [platform(tile, base=(176, 170, 162), line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.9), mat=sheet, part=sp),
         bar(tile, (a0, CAN_C - 0.006, z0 - 0.3), (a1, CAN_C + 0.004, z0 + 1.7), mat=lambda ctx: np.where((np.mod(ctx.a, 0.055) < 0.008)[:, None], np.array(WOOD, float) - 26, np.array(WOOD, float)))]
    P = []
    for a in every(tile, 1 / 3, 1 / 6):
        P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.095, 0.0085, PLAT_Z, z0 + 0.8), GREY, sp, snow=False), Solid(lambda p, a=a: sd_capsule(p, (a, 0.095, z0 - 1.6), (a, 0.150, z0 + 0.4), 0.5), GREY, sp, snow=False)]
    for on, e, s in ((tile.end_a0, a0, 1), (tile.end_a1, a1, -1)):
        if on:
            P += [bar(tile, (e + s * 0.02 - 0.005, 0.0, z0 + 1.9), (e + s * 0.02 + 0.005, 0.085, z0 + 4.6), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 - 3.2) < 0.6) & (ctx.c < 0.075) & (np.mod(ctx.c, 0.018) < 0.012))[:, None], np.array((244, 246, 248), float), np.array((34, 58, 124), float)))]
    if not (tile.end_a0 or tile.end_a1):
        P += [bar(tile, (0.2, 0.070, PLAT_Z + k), (0.8, 0.075, PLAT_Z + k + 0.4), (84, 112, 190)) for k in (1.4, 2.8, 4.2)] + [bar(tile, (a - 0.005, 0.069, PLAT_Z), (a + 0.005, 0.076, PLAT_Z + 4.6), (84, 112, 190)) for a in (0.2, 0.4, 0.6, 0.8)]
    return S + nocut(P) + benches(tile, (118, 124, 130), (84, 90, 96), at=(0.0, 1.0), c=0.05)


liberec5.island = True
liberec5.rooflights = {"zmin": 13.0}


def lipa(tile):
    """Česká Lípa hlavní nádraží: a thick flat roof with a smooth grey metal edge on one row of dark round columns, pale paving (photos Česká Lípa hlavní nádraží 05-2023 (1); Česká Lípa nové vlakové nádraží 5)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.2

    def sheet(ctx):
        out = noisy((138, 142, 144), ctx, 5)
        rim = (ctx.c > CAN_C - 0.016) | (tile.end_a0 & (ctx.a < a0 + 0.014)) | (tile.end_a1 & (ctx.a > a1 - 0.014))
        return np.where(((ctx.n[:, 2] > 0.35) & rim)[:, None], np.array((190, 198, 202), float), np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((164, 172, 178), float), out))
    S = [platform(tile, base=(196, 192, 184), line=YELLOW), bar(tile, (a0, -0.01, z0), (a1, CAN_C, z0 + 2.0), mat=sheet), bar(tile, (a0 + 0.02, 0.0, z0 - 0.9), (a1 - 0.02, CAN_C - 0.03, z0), (112, 94, 78))]
    P = [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.050, 0.0110, PLAT_Z, z0), (48, 52, 58), sp, snow=False) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P) + benches(tile, (52, 54, 60), (52, 54, 60), at=(0.0, 0.5, 1.0), c=0.07)


lipa.island = True
lipa.rooflights = {"zmin": 13.0}
MODELS = {"lbk_liberec": liberec(), "lbk_liberec_stairs": liberec(True), "lbk_liberec5": liberec5, "lbk_liberec_open": open_platform(base=(176, 170, 162), line=YELLOW, post=(150, 156, 160), kind="cobra", bench=(118, 124, 130)),
          "lbk_lipa": lipa, "lbk_lipa_open": open_platform(base=(196, 192, 184), line=YELLOW, post=(70, 74, 80), kind="led", bench=(52, 54, 60))}


def chrastava(tile):
    """Chrastava (June 2026): a nearly flat roof of light laminated timber, each column a tree with four slanting arms, a thin dark edge, glass at the stairs, dark blue boards; after dated photographs on Mapy.com, looked at only by the timetable session and described in its list"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0, W = 13.4, (214, 160, 96)

    def sheet(ctx):
        out = noisy((132, 134, 134), ctx, 5)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((74, 72, 72), float), out)
    S = [platform(tile, base=(190, 188, 182), line=YELLOW), bar(tile, (a0, -0.01, z0 + 0.8), (a1, CAN_C, z0 + 1.7), mat=sheet), bar(tile, (a0 + 0.01, -0.01, z0 - 0.4), (a1 - 0.01, CAN_C - 0.006, z0 + 0.8), W)]
    P = []
    for a in every(tile, 1 / 2, 1 / 4):
        P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.075, 0.0130, PLAT_Z, 8.0), W, sp, snow=False)] + [Solid(lambda p, a=a, da=da, c=c: sd_capsule(p, (a, 0.075, 7.4), (a + da, c, z0), 0.75), W, sp, snow=False) for da, c in ((-0.10, 0.155), (0.10, 0.155), (-0.10, 0.020), (0.10, 0.020))]
    return S + nocut(P) + benches(tile, (150, 154, 156), (90, 94, 98), at=(0.0, 0.5, 1.0), c=0.05)


def winged(edge, post, top, base):
    def model(tile):
        """Semily: a long winged roof rising from one row of dark square posts, anthracite outside with a pale underside (photos Semily - nádraží po rekonstrukci (stav září 2024) (2); Semily nádraží 2024 (1)); in white on round black posts Hrádek nad Nisou (October 2026, dated photographs described in the list)"""
        a0, a1, sp = *ends(tile, 0.04), side(tile)
        z0 = 12.6

        def rz(c):
            return z0 + 2.8 * np.clip(np.asarray(c) / CAN_C, 0, 1)

        def sheet(ctx):
            out = noisy(top, ctx, 5)
            out = np.where((np.mod(ctx.a, 0.07) < 0.008)[:, None], out - 12, out)
            return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(edge, float), out)
        S = [platform(tile, base=base, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.9), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.006, z0 + 2.0), (a1, CAN_C + 0.003, z0 + 3.8), edge)]
        P = [bar(tile, (a - 0.012, 0.022, PLAT_Z), (a + 0.012, 0.046, z0 + 0.8), post) for a in every(tile, 1 / 2, 1 / 4)]
        for on, e in ((tile.end_a0, a0), (tile.end_a1, a1)):
            if on:
                P.append(bar(tile, (e - 0.006, 0.0, z0 - 1.6), (e + 0.006, 0.090, z0 + 0.4), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 + 0.6) < 0.6) & (ctx.c < 0.080) & (np.mod(ctx.c, 0.018) < 0.012))[:, None], np.array((244, 246, 248), float), np.array((34, 58, 124), float))))
        return S + nocut(P) + benches(tile, (150, 154, 156), (84, 88, 94), at=(0.0, 0.5, 1.0), c=0.07)
    model.island = True
    model.rooflights = {"zmin": 13.0}
    return model


chrastava.island = True
chrastava.rooflights = {"zmin": 13.0}
PALE = (194, 192, 186)
MODELS.update({"lbk_chrastava": chrastava, "lbk_semily": winged((60, 66, 76), (52, 58, 68), (92, 98, 106), PALE), "lbk_hradek": winged((240, 242, 242), (40, 42, 46), (204, 208, 210), PALE),
               "lbk_pale_open": open_platform(base=PALE, line=YELLOW, post=(110, 116, 122), kind="led", bench=(150, 154, 156))})

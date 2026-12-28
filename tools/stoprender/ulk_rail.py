"""Railway platforms of the Ústecký kraj (group StationsULK): Ústí nad Labem hl. n., Děčín hl. n., Most and its relatives, Teplice v Čechách, Lovosice and Roudnice nad Labem. After the list of the Ústecký timetable session (stations_rail.md, nos. 2, 4,
6, 8, 11, 13; 28 December 2026) and the photographs named per model; the albums of atlasdrah.net were looked at only."""
from __future__ import annotations

import numpy as np

from brno import v_canopy
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from kvk import bar
from metro import ends, noisy, side
from pak_road import nocut
from rail import CAN_C, EDGE, PLAT_Z, SODIUM, YELLOW, benches, every, open_platform, platform

UL_BLUE, UL_BASE = (34, 66, 142), (196, 178, 166)
DE_GREEN, DE_BASE = (30, 84, 66), (190, 186, 172)
ANTH, LO_BASE, ORANGE = (66, 70, 76), (200, 200, 196), (222, 168, 72)


def usti(tile):
    """Ústí nad Labem hl. n.: a roof like a bird's wings on pairs of strong dark blue posts, thin blue ribs rising to both sides in a soft curve, along the middle a blue steel band with rows of big oval holes that let the light through; the
    red-brown boards of its underside show along the raised edge (atlasdrah.net 13000, 10 and 20, September 2019)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.4

    def rz(c):
        return z0 + 3.0 * np.clip(np.asarray(c) / CAN_C, 0, 1) ** 1.7

    def sheet(ctx):
        out = noisy((98, 104, 112), ctx, 5)
        out = np.where((np.mod(ctx.a, 1 / 12) < 0.010)[:, None], np.array(UL_BLUE, float), out)
        band = ctx.c < 0.070
        out = np.where(band[:, None], np.array(UL_BLUE, float), out)
        u, v = np.mod(ctx.a, 1 / 12) - 1 / 24, ctx.c - 0.037
        hole = band & ((u / 0.030) ** 2 + (v / 0.021) ** 2 < 1)
        out = np.where(hole[:, None], np.array((214, 224, 232), float), out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((58, 62, 70), float), out)

    def boards(ctx):
        return np.where((np.mod(ctx.a, 0.030) < 0.006)[:, None], np.array((112, 58, 40), float), noisy((158, 88, 58), ctx, 8))
    S = [platform(tile, base=UL_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.010, z0 + 1.9), (a1, CAN_C + 0.002, z0 + 3.3), mat=boards), bar(tile, (a0, CAN_C - 0.008, z0 + 3.3), (a1, CAN_C + 0.004, z0 + 4.0), (58, 62, 70))]
    P = []
    for a in every(tile, 1 / 3, 1 / 6):
        for da in (-0.018, 0.018):
            P.append(Solid(lambda p, a=a + da: sd_cyl_z(p, a, 0.020, 0.0085, PLAT_Z, z0 + 0.3), UL_BLUE, sp, snow=False))
        P += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.020, z0 - 3.4), (a, 0.120, z0 + 0.5), 0.55), UL_BLUE, sp, snow=False)]
    return S + nocut(P) + benches(tile, (52, 60, 74), (44, 110, 196), at=(0.0, 0.5, 1.0), c=0.05)


def decin(tile):
    """Děčín hl. n.: an umbrella, one row of strong dark green steel posts and on them a shallow barrel whose ribs hang down at both sides, between them yellowish clear sheet; everything else dark green (photo Děčín hlavní nádraží (2026)-5)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.0

    def rz(c):
        return z0 + 4.6 * np.sqrt(np.clip(1 - (np.clip(np.asarray(c), 0, 1) / (CAN_C + 0.012)) ** 2, 0, 1)) - 0.4

    def sheet(ctx):
        out = noisy((206, 200, 160), ctx, 6)
        rib = (np.mod(ctx.a, 1 / 10) < 0.018) | (np.abs(ctx.c - 0.115) < 0.006) | (ctx.c < 0.016) | (np.abs(ctx.n[:, 2]) < 0.10)
        return np.where(rib[:, None], np.array(DE_GREEN, float), out)
    S = [platform(tile, base=DE_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.008, z0 - 0.8), (a1, CAN_C + 0.004, z0 + 1.0), DE_GREEN)]
    P = []
    for a in every(tile, 1 / 3, 1 / 6):
        P += [bar(tile, (a - 0.011, 0.0, PLAT_Z), (a + 0.011, 0.018, z0 + 2.8), DE_GREEN), Solid(lambda p, a=a: sd_capsule(p, (a, 0.012, z0 - 2.0), (a, 0.130, z0 + 1.4), 0.65), DE_GREEN, sp, snow=False)]
    return S + nocut(P) + benches(tile, (50, 150, 140), (34, 96, 88), at=(0.0, 0.5, 1.0), c=0.05)


def anthracite(tile):
    """Lovosice (2024) and Roudnice nad Labem (2023): broad flat anthracite posts in one row, on them a thick angular roof like a shallow V, cut straight at its end; the high platform with the light ribbed edge, big pale slabs, an orange line
    (photos RD - stanice Lovosice, rychlik; Roudnice nad Labem nádraží.1 (2025))"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 12.8

    def rz(c):
        return z0 + 2.6 * np.clip(np.asarray(c) / CAN_C, 0, 1)

    def sheet(ctx):
        out = noisy((124, 128, 134), ctx, 4)
        out = np.where((np.mod(ctx.a, 1 / 6) < 0.006)[:, None], out - 16, out)
        rim = (ctx.c < 0.014) | (ctx.c > CAN_C - 0.016) | (tile.end_a0 & (ctx.a < a0 + 0.016)) | (tile.end_a1 & (ctx.a > a1 - 0.016))
        return np.where((rim | (ctx.n[:, 2] < 0.35))[:, None], np.array(ANTH, float), out)

    def soffit(ctx):
        return np.where((ctx.z > z0 + 3.0)[:, None], np.array(ANTH, float), np.where((np.mod(ctx.a, 1 / 6) < 0.012)[:, None], np.array(ANTH, float), np.array((198, 202, 206), float)))
    S = [platform(tile, base=LO_BASE, line=ORANGE), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.7), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.006, z0 + 2.0), (a1, CAN_C + 0.004, z0 + 4.4), mat=soffit)]
    P = [bar(tile, (a - 0.022, 0.0, PLAT_Z), (a + 0.022, 0.018, z0 + 0.4), ANTH) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P) + benches(tile, (62, 66, 72), (62, 66, 72), at=(0.5,), c=0.05)


def _skin(post, top, base, line, soffit=(196, 190, 170), edge=None, rise=2.8, bench=(150, 108, 72)):
    """no. 8: the butterfly on one row of square posts, corrugated grey-yellowish sheet, a thin dark edge (photo Station Most 2024 1; atlasdrah.net 13300, 13348, 13357, 13346)"""
    roof = v_canopy(post, post, soffit, top, base, fascia=edge or post, rise=rise, z0=13.2, tactile=False, line=line)

    def model(tile):
        return roof(tile) + benches(tile, bench, (70, 74, 78), at=(0.5,), c=0.05)
    model.__doc__ = _skin.__doc__
    model.island, model.rooflights = True, {}
    return model


MO_BLUE, MO_BASE = (38, 48, 84), (186, 172, 158)
BI_RUST, BI_BASE = (128, 66, 46), (172, 134, 112)
SKINS = {"most": _skin(MO_BLUE, (150, 148, 134), MO_BASE, YELLOW), "bilina": _skin(BI_RUST, (148, 138, 124), BI_BASE, None), "zalezly": _skin((168, 174, 178), (156, 158, 154), (176, 172, 164), YELLOW), "chomutov": _skin((104, 72, 54), (150, 144, 130), (176, 168, 156), YELLOW),
         "teplice": _skin((40, 66, 132), (152, 152, 146), (190, 180, 164), (222, 206, 140), soffit=(224, 226, 224), edge=(232, 230, 222))}
LT_GREEN, LT_BASE = (34, 82, 60), (170, 116, 92)
SKINS["litomerice"] = _skin(LT_GREEN, (142, 146, 132), LT_BASE, (236, 232, 220), soffit=(176, 170, 146), bench=(60, 132, 84))                    # no. 17, atlasdrah.net 13090, 6
usti.island = decin.island = anthracite.island = True
usti.rooflights = decin.rooflights = anthracite.rooflights = {"zmin": 13.0}

MODELS = {"ulk_usti": usti, "ulk_usti_open": open_platform(base=UL_BASE, line=YELLOW, post=(150, 154, 158), kind="cobra", head=SODIUM, bench=(44, 110, 196)), "ulk_decin": decin,
          "ulk_decin_open": open_platform(base=DE_BASE, line=YELLOW, post=DE_GREEN, kind="cobra", head=SODIUM, bench=(50, 150, 140)), "ulk_anthracite": anthracite, "ulk_anthracite_open": open_platform(base=LO_BASE, line=ORANGE, post=(170, 176, 180), kind="led", bench=(62, 66, 72)),
          **{f"ulk_v_{k}": v for k, v in SKINS.items()}, "ulk_v_most_open": open_platform(base=MO_BASE, tactile=False, line=YELLOW, post=(176, 174, 168), kind="globe", head=SODIUM, bench=(150, 108, 72)),
          "ulk_v_bilina_open": open_platform(base=BI_BASE, tactile=False, post=(150, 150, 146), kind="cobra", head=SODIUM, bench=(150, 108, 72)), "ulk_v_zalezly_open": open_platform(base=(176, 172, 164), tactile=False, line=YELLOW, post=(168, 174, 178), kind="led"),
          "ulk_v_chomutov_open": open_platform(base=(176, 168, 156), tactile=False, line=YELLOW, post=(150, 150, 146), kind="cobra", head=SODIUM), "ulk_v_litomerice_open": open_platform(base=LT_BASE, tactile=False, line=(236, 232, 220), post=(150, 150, 146), kind="cobra", head=SODIUM, bench=(60, 132, 84), fence=LT_GREEN), "ulk_v_teplice_open": open_platform(base=(190, 180, 164), tactile=False, line=(222, 206, 140), post=(150, 154, 158), kind="cobra", head=SODIUM)}

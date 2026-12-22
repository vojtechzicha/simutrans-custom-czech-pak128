"""Railway platforms of the Pardubický kraj (group StationsPAK), on the helpers of rail.py
and brno.py: the roofs of Pardubice hl.n. (and in grey Pardubice-Rosice nad Labem), Česká
Třebová, Choceň, Svitavy, Ústí nad Orlicí and Letohrad and the timber shelters of Brandýs nad
Orlicí, each with its uncovered platform.

After the photographs named per model (Wikimedia Commons, for Brandýs zdopravy.cz of July
2023), looked at on 2026-12-22. The choice of stations is the Pardubický timetable session's
list of the same day (stations.md in its registers folder).
"""
from __future__ import annotations

import numpy as np

from brno import v_canopy
from core import Solid, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side
from rail import CAN_C, PLAT_Z, SODIUM, YELLOW, benches, edge_sign, every, flat_canopy, open_platform, platform, stairs

BRICK = (164, 82, 66)              # the brick-red ceramic of Pardubice hl.n.


def island(model, **lights):
    model.island = True
    model.rooflights = lights
    return model


# ----------------------------------------------------------------- Pardubice hl.n., Rosice
def folded(post, panel, base, wall):
    """The folded roof: smooth panels, a flat strip in the middle, both sides rising gently to a
    sharp edge, one row of H-section posts, stairs between low walls"""
    def model(tile):
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)
        S = [platform(tile, base=base, line=YELLOW)]

        def rz(c):
            return 13.4 + 2.2 * np.clip((c - 0.075) / (CAN_C - 0.075), 0, 1)

        def panels(ctx):
            up = ctx.n[:, 2] > 0.3
            out = noisy(panel, ctx, 3)
            out = np.where(up[:, None], out - 10, out)
            j = (np.mod(ctx.a, 0.125) < 0.005) | (np.abs(ctx.c - 0.075) < 0.004)
            return np.where(j[:, None], out - 22, out)
        S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.0), mat=panels, part=sp))
        S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 15.0), (a1, CAN_C + 0.002, 17.2)), panel, part=sp))
        for ar in every(tile, 1 / 3, 1 / 6):
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.013, -0.014, PLAT_Z), (ar + 0.013, 0.014, 13.6)), post, part=sp))
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.006, 0.0, 12.7), (ar + 0.006, 0.075, 13.5)), post, part=sp))

        def tiled(ctx):
            out = noisy(wall, ctx, 6)
            return np.where((np.mod(ctx.z, 0.9) < 0.22)[:, None], out + 16, out)
        st = stairs(tile, None, wall, a=(0.36, 0.64), z1=5.2, wall=wall, wall_z=4.8, step=1.0)
        for q in st[1:]:
            q.mat = tiled
        return S + st + benches(tile, (150, 104, 64), wall, at=(0.12, 0.88), c=0.055) + edge_sign(tile, (0.5,), z=(10.4, 12.6))
    return island(model)


PCE_BASE = (170, 170, 170)
TEAL = (26, 146, 146)
pardubice_canopy = folded(TEAL, (232, 233, 230), PCE_BASE, BRICK)
pardubice_open = open_platform(base=PCE_BASE, line=YELLOW, post=(150, 154, 158), kind="led", bench=(150, 104, 64))
rosice_canopy = folded((186, 190, 194), (206, 208, 210), PCE_BASE, (176, 174, 168))
rosice_open = open_platform(base=PCE_BASE, line=YELLOW, post=(186, 190, 194), kind="led", bench=(150, 104, 64))


# ----------------------------------------------------------------- Česká Třebová
CT_TEAL, CT_CREAM = (38, 104, 122), (232, 222, 190)
CT_BASE = (146, 142, 136)
_ct = v_canopy(CT_TEAL, CT_TEAL, (150, 122, 92), (132, 124, 112), CT_BASE, fascia=(204, 206, 202), rise=2.6, z0=13.0, tactile=False)


def ceska_trebova(tile):
    """Česká Třebová: the riveted roofs of 1921-24, strong teal steel spreading into the
    brackets, boards underneath, a light edge; near the platform's end the cream lift house with
    its higher top through the roof (photos nádraží - panoramio (1), (3), III. nástupiště)"""
    sp = side(tile)
    S = _ct(tile)
    if tile.end_a0 or tile.end_a1:
        def house(ctx):
            out = noisy(CT_CREAM, ctx, 5)
            door = (np.abs(ctx.a - 0.5) < 0.045) & (ctx.z < 9.2) & (np.abs(ctx.n[:, 1]) > 0.7)
            return np.where(door[:, None], np.array((168, 148, 118), float), out)
        q = Solid(lambda p: sd_box(p, (0.39, -0.01, PLAT_Z), (0.61, 0.085, 20.6)), mat=house, part=sp)
        q.nocut = True
        S.append(q)
    return S + edge_sign(tile, (0.24, 0.76), z=(10.2, 12.6))


island(ceska_trebova)
ceska_trebova_open = open_platform(base=CT_BASE, tactile=False, post=(150, 154, 156), kind="cobra", head=SODIUM)


# ----------------------------------------------------------------- Choceň
CH_BLUE = (62, 122, 188)
CH_BASE = (178, 164, 152)


def chocen(tile):
    """Choceň (2005): two curved wings of ribbed light sheet over a thick blue beam, lowest in
    the middle, each rising in an arch that flattens towards the edge; plain grey round posts,
    white walls round the stairs (photos Choceň railway station 2022, nádraží, 2022 (02), (03))"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=CH_BASE, line=YELLOW)]

    def wing(c):
        return 13.4 + 4.2 * np.sin(np.pi / 2 * np.clip(c / CAN_C, 0, 1))

    def ribbed(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((206, 204, 194), ctx, 4), noisy((196, 188, 168), ctx, 4))
        return np.where((np.mod(ctx.a, 0.034) < 0.012)[:, None], out - 20, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, wing, 0.8), mat=ribbed, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.008, 17.0), (a1, CAN_C + 0.002, 18.6)), (214, 216, 214), part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, -0.012, 11.6), (a1, 0.030, 14.4)), CH_BLUE, part=sp))
    for ar in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.016, PLAT_Z, 11.8), (172, 174, 174), part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.01, 12.6), (ar, 0.16, 15.6), 0.5), CH_BLUE, part=sp))
    white = (232, 232, 226)
    return S + stairs(tile, None, white, a=(0.36, 0.64), z1=5.2, wall=white, wall_z=4.8, step=1.0) + edge_sign(tile, (0.5,), z=(12.4, 14.8))


island(chocen)
chocen_open = open_platform(base=CH_BASE, line=YELLOW, post=(176, 178, 176), kind="mushroom", head=SODIUM)


# ----------------------------------------------------------------- Svitavy
SV_STEEL, SV_SHEET = (104, 60, 46), (206, 134, 92)
SV_BASE = (182, 172, 156)


def svitavy(tile):
    """Svitavy: a low barrel vault of translucent orange-brown sheets on a brown steel frame of
    small triangular trusses, square posts in two rows, white walls round the stairs (photos
    Svitavy, 2. nástupiště; nádraží 03, 2023)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=SV_BASE, tactile=False)]

    def vault(c):
        return 14.2 + 3.4 * np.sqrt(np.clip(1 - (c / (CAN_C + 0.004)) ** 2, 0, 1))

    def sheet(ctx):
        out = noisy(SV_SHEET, ctx, 7)
        return np.where((np.mod(ctx.a, 1 / 12) < 0.007)[:, None], out - 34, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vault, 0.7), mat=sheet, part=sp))

    def truss(ctx):
        """chords and zigzag painted on the edge beam"""
        out = noisy(SV_STEEL, ctx, 4)
        t = np.abs(np.mod(ctx.a, 0.06) / 0.06 * 2 - 1)
        hole = (ctx.z > 12.6) & (ctx.z < 14.0) & (np.abs((ctx.z - 12.6) / 1.4 - t) > 0.34)
        return np.where(hole[:, None], np.array((168, 122, 84), float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.014, 12.0), (a1, CAN_C, 14.8)), mat=truss, part=sp))
    for ar in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.010, 0.205, PLAT_Z), (ar + 0.010, 0.225, 12.6)), SV_STEEL, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.0, 12.4), (ar + 0.005, CAN_C, 13.4)), SV_STEEL, part=sp))
    white = (226, 224, 216)
    return S + stairs(tile, None, white, a=(0.36, 0.64), z1=5.0, wall=white, wall_z=4.6, step=1.0) + edge_sign(tile, (0.5,), z=(9.2, 11.6))


island(svitavy, tint=(226, 162, 108))
svitavy_open = open_platform(base=SV_BASE, tactile=False, post=(160, 162, 160), kind="cobra", head=SODIUM)


# ----------------------------------------------------------------- Ústí nad Orlicí
UO_BASE = (184, 180, 172)


def usti(tile):
    """Ústí nad Orlicí (2012-16): a wide flat light roof with a deep white edge, dark boards
    crosswise underneath, thin grey round posts in pairs, the concrete stair walls (photos Ústí
    nad Orlicí, nádraží 07; Nádraží Ústí nad Orlicí po rekonstrukci)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    grey, white = (150, 154, 158), (226, 228, 226)
    S = [platform(tile, base=UO_BASE, line=YELLOW)]
    S += flat_canopy(tile, z=14.4, thick=1.2, soffit=(98, 88, 78), top=(178, 180, 180), fascia=white, fascia_h=1.6, col=grey,
                     col_c=0.05, col_r=0.008, step=1 / 3)
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 13.6), (a1, CAN_C + 0.002, 16.2)), white, part=sp))
    for ar in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.20, 0.008, PLAT_Z, 14.4), grey, part=sp))
    conc = (196, 194, 188)
    return (S + stairs(tile, (176, 200, 204), grey, a=(0.34, 0.66), z1=7.4, glass=0.45, wall=conc, wall_z=4.6)
            + benches(tile, (92, 76, 62), at=(0.12, 0.88)) + edge_sign(tile, (0.5,), z=(10.8, 13.0)))


island(usti)
usti_open = open_platform(base=UO_BASE, line=YELLOW, post=(170, 174, 176), kind="led", bench=(92, 76, 62))


# ----------------------------------------------------------------- Brandýs nad Orlicí
BR_ANTH, BR_WOOD = (62, 66, 70), (156, 106, 64)
BR_BASE = (186, 186, 184)


def brandys(tile):
    """Brandýs nad Orlicí (2021-23): the long timber shelter along the back of the outer
    platform: a flat roof with a deep anthracite edge over light boards, a wall of upright and
    slanted brown slats with benches before it, thin light posts (photos zdopravy.cz, July 2023)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    s0, s1 = a0 + 0.02, a1 - 0.02
    S = [platform(tile, base=BR_BASE, line=YELLOW)]

    def roof(ctx):
        down = ctx.n[:, 2] < -0.7
        return np.where(down[:, None], noisy((206, 170, 122), ctx, 8), noisy(BR_ANTH, ctx, 4))
    S.append(Solid(lambda p: sd_box(p, (s0, 0.0, 11.2), (s1, 0.20, 13.4)), mat=roof, part=sp))

    def slats(p):
        d = sd_box(p, (s0, 0.022, PLAT_Z + 0.8), (s1, 0.036, 11.2))
        u = np.mod(p[0] / 64.0 + 0.10 * np.sin(p[0] / 64.0 * 21) * (p[2] / 30.0), 0.040)
        return np.maximum(d, (np.abs(u - 0.02) - 0.014) * 64.0 * 0.6)
    S.append(Solid(slats, BR_WOOD, part=sp, snow=False))
    for ar in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.175, PLAT_Z), (ar + 0.005, 0.187, 11.2)), (196, 198, 200), part=sp))
    return S + benches(tile, BR_WOOD, BR_ANTH, at=(0.30, 0.70), c=0.072, w=0.075, back=False) + edge_sign(tile, (0.5,), z=(8.4, 10.6), c=0.19)


brandys.rooflights = {}
brandys_open = open_platform(base=BR_BASE, line=YELLOW, post=BR_ANTH, kind="led", bench=BR_WOOD, fence=BR_ANTH)
brandys_open.island = False


# ----------------------------------------------------------------- Letohrad
LE_BASE = (194, 192, 186)
LE_DARK = (62, 66, 72)
letohrad_canopy = v_canopy(LE_DARK, LE_DARK, (164, 88, 58), (104, 108, 112), LE_BASE, rise=5.4, z0=11.8, line=YELLOW)
letohrad_open = open_platform(base=LE_BASE, line=YELLOW, post=(176, 180, 182), kind="led", bench=(96, 100, 104))

MODELS = {
    "pak_pardubice": pardubice_canopy, "pak_pardubice_open": pardubice_open,
    "pak_rosice": rosice_canopy, "pak_rosice_open": rosice_open,
    "pak_ceska_trebova": ceska_trebova, "pak_ceska_trebova_open": ceska_trebova_open,
    "pak_chocen": chocen, "pak_chocen_open": chocen_open,
    "pak_svitavy": svitavy, "pak_svitavy_open": svitavy_open,
    "pak_usti": usti, "pak_usti_open": usti_open,
    "pak_brandys": brandys, "pak_brandys_open": brandys_open,
    "pak_letohrad": letohrad_canopy, "pak_letohrad_open": letohrad_open,
}

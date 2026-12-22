"""Platforms and bus stations of the Královéhradecký kraj (group StationsHKK), on the helpers of rail.py, brno.py,
bus.py and pak_road.py: the platform roofs of Hradec Králové hl.n., Jaroměř, Týniště nad Orlicí and Svoboda nad
Úpou, each with its uncovered platform, and the terminals of Hradec Králové, Trutnov, Jaroměř, Nová Paka and
Svoboda nad Úpou.

After the list of the Hradec timetable session of 2026-12-22 (stations.md in its registers folder) and the
Wikimedia Commons photographs named per model.
"""
from __future__ import annotations

import numpy as np

import bus
from brno import v_canopy
from bus import EDGE, KERB, SIGN_C, every, setts, stop_marking
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side
from pak_road import litter, nocut, pointed_roof, road, square, vz, wing
from rail import CAN_C, PLAT_Z, SODIUM, YELLOW, benches, edge_sign, open_platform, platform, stairs
from rail import every as revery

WHITE = (240, 240, 238)


def bar(tile, lo, hi, col, snow=False, mat=None, glass=0.0):
    return Solid(lambda p: sd_box(p, lo, hi), col, side(tile), glass, mat, snow)


# ----------------------------------------------------------------- railway platforms
HK_TURQ = (66, 160, 142)
HK_BASE = (152, 150, 144)
_hk = v_canopy(HK_TURQ, HK_TURQ, (96, 98, 92), (122, 120, 110), HK_BASE, fascia=(222, 214, 190), rise=2.4, z0=13.2,
                         tactile=False, line=(214, 184, 78))


def hradec_canopy(tile):
    """Hradec Králové hl.n., islands 2 and 3: one row of turquoise steel posts, arms rising gently to both sides, a thin
    pale edge (photos Hradec Králové hlavní nádraží 2026; prosinec 2026); to be replaced by 2031"""
    return (_hk(tile) + stairs(tile, None, HK_TURQ, a=(0.36, 0.64), z1=5.6, wall=(206, 198, 178), wall_z=4.6)
            + benches(tile, (150, 116, 80), HK_TURQ, at=(0.12, 0.88), c=0.055) + edge_sign(tile, (0.5,), z=(10.6, 12.8)))


hradec_canopy.island = True
hradec_canopy.rooflights = {}
hradec_open = open_platform(base=HK_BASE, tactile=False, line=(214, 184, 78), post=(150, 154, 156), kind="cobra", head=SODIUM)

JA_YELLOW, JA_GREY = (232, 194, 92), (112, 118, 124)
JA_BASE = (196, 188, 174)


def jaromer(tile):
    """Jaroměř (2021): a butterfly roof with a wide sand-yellow edge, dark grey panels, one row of grey steel posts
    that fork into a V with salmon-red brackets, square yellow posts and glass railings round the stairs, a glazed
    lift box (photos Jaroměř - nádraží po modernizaci, … 2)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=JA_BASE, tactile=True, line=(236, 188, 84))]

    def rz(c):
        return 13.0 + 2.8 * np.clip(c / CAN_C, 0, 1)

    def panels(ctx):
        out = noisy((134, 138, 144), ctx, 5)
        out = np.where((np.mod(ctx.a, 1 / 12) < 0.006)[:, None], out - 16, out)
        rim = (ctx.c > CAN_C - 0.020) | ((ctx.a < a0 + 0.018) & bool(tile.end_a0)) | ((ctx.a > a1 - 0.018) & bool(tile.end_a1))
        return np.where(rim[:, None], np.array(JA_YELLOW, float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.0), mat=panels, part=sp))
    S.append(bar(tile, (a0, CAN_C - 0.010, 14.4), (a1, CAN_C + 0.003, 17.2), JA_YELLOW, snow=True))
    for ar in revery(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (ar - 0.011, -0.012, PLAT_Z), (ar + 0.011, 0.012, 9.0), JA_GREY))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.0, 8.8), (ar, 0.070, 13.2), 0.75), JA_GREY, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.05, 12.4), (ar, 0.16, 14.0), 0.5), (196, 98, 82), part=sp))
    for ar in revery(tile, 1, 0.34) + revery(tile, 1, 0.66):
        S.append(bar(tile, (ar - 0.008, 0.108, PLAT_Z), (ar + 0.008, 0.124, 13.6), JA_YELLOW))
    S += stairs(tile, (196, 214, 214), (150, 156, 160), a=(0.36, 0.64), z1=5.6, glass=0.45)
    return S + benches(tile, (92, 96, 102), (150, 154, 158), at=(0.13, 0.87), c=0.055) + edge_sign(tile, (0.5,), z=(10.6, 12.8))


jaromer.island = True
jaromer.rooflights = {}
jaromer_open = open_platform(base=JA_BASE, line=(236, 188, 84), post=(180, 184, 186), kind="led", bench=(92, 96, 102))

TY_BLUE, TY_BRICK = (38, 62, 128), (158, 82, 66)
TY_BASE = (166, 164, 160)
_ty = v_canopy(TY_BLUE, TY_BLUE, (120, 128, 142), (138, 142, 148), TY_BASE, fascia=TY_BLUE, rise=1.8, z0=13.4, line=(232, 190, 76))


def tyniste(tile):
    """Týniště nad Orlicí: strong dark blue steel, one row of square posts, a slightly tilted ribbed roof, red-brick
    boxes round the stairs and the lift, blue railings of upright bars (photo ŽST Týniště, staniční budovy po
    rekonstrukci)"""
    def brick(ctx):
        out = noisy(TY_BRICK, ctx, 9)
        return np.where((np.mod(ctx.z, 1.0) < 0.25)[:, None], out + 20, out)
    st = stairs(tile, None, TY_BLUE, a=(0.34, 0.66), z1=6.0, wall=TY_BRICK, wall_z=5.2, step=0.04)
    for q in st[1:]:
        if q.color == TY_BRICK:
            q.mat = brick
    return _ty(tile) + st + benches(tile, (70, 88, 140), TY_BLUE, at=(0.12, 0.88), c=0.055) + edge_sign(tile, (0.5,), z=(10.6, 12.8))


tyniste.island = True
tyniste.rooflights = {}
tyniste_open = open_platform(base=TY_BASE, line=(232, 190, 76), post=TY_BLUE, kind="led", bench=(70, 88, 140))

SV_WOOD, SV_PINK, SV_ZINC = (172, 106, 58), (178, 60, 92), (178, 188, 196)
SV_BASE = (170, 160, 150)


def _wave(c, w, z0=11.6, rise=5.4):
    return z0 + rise * np.clip(c / w, 0, 1) ** 1.8


def _ribs(tile, w, z, h, step, col=SV_WOOD):
    """the ends of the close timber ribs, seen below the roof's edge"""
    a0, a1 = ends(tile, 0.02)

    def f(p):
        u = np.mod(p[0] / TW, step)
        return np.maximum(sd_box(p, (a0, w - 0.050, z - h), (a1, w - 0.004, z)), (np.abs(u - step / 2) - step * 0.27) * TW)
    return Solid(f, col, part=side(tile), snow=False)


def svoboda_rail(tile):
    """Svoboda nad Úpou, the railway side of the terminal (2009): the roof like a wave on galvanised posts, close brown
    timber ribs curving up to the edge, a dark stone wall behind (photos kusé zakončení trati a autobusové
    nádraží; Svoboda Nadrazni bus)"""
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=SV_BASE, tactile=False, line=YELLOW)]

    def top(ctx):
        out = noisy((150, 134, 118), ctx, 7)
        out = np.where((np.mod(ctx.a, 1 / 14) < 0.022)[:, None], noisy(SV_WOOD, ctx, 8), out)
        return np.where((ctx.c > CAN_C - 0.014)[:, None], np.array((206, 200, 192), float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, lambda c: _wave(c, CAN_C), 0.9), mat=top, part=side(tile)))
    S.append(_ribs(tile, CAN_C, 17.4, 2.6, 1 / 14))
    S.append(bar(tile, (a0, 0.0, PLAT_Z), (a1, 0.020, 4.4 if tile.near else 9.6), (96, 78, 74), mat=lambda ctx: stone(ctx)))
    for ar in revery(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.135, 0.013, PLAT_Z, 13.4), SV_ZINC, part=side(tile)))
    return S + benches(tile, (150, 100, 62), (90, 92, 96), at=(0.25, 0.75), c=0.055) + edge_sign(tile, (0.5,), z=(9.6, 11.8))


def stone(ctx):
    out = noisy((98, 78, 72), ctx, 16)
    j = (np.mod(ctx.z, 1.7) < 0.3) | (np.mod(ctx.a + 0.03 * np.mod(np.floor(ctx.z / 1.7), 2), 0.06) < 0.006)
    return np.where(j[:, None], out - 18, out)


svoboda_rail.rooflights = {}
svoboda_open = open_platform(base=SV_BASE, tactile=False, line=YELLOW, post=SV_ZINC, kind="cobra", head=SODIUM, bench=(150, 100, 62))


# ----------------------------------------------------------------- stand posts
def hk_post(tile, head, band, a=0.18, c=SIGN_C, frame=(196, 200, 202)):
    """the tall flat steel frame of Hradec Králové: a coloured square with the white letter of the stand, a yellow
    strip, line numbers, a white timetable panel (photos SOR NS 18, July 2024; Terminál hromadné dopravy 05)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []

    def mat(ctx):
        out = np.tile(np.array((236, 234, 222), float), (ctx.z.size, 1))
        out = np.where((ctx.z > 9.2)[:, None], np.array(band, float), out)
        out = np.where((ctx.z > 10.6)[:, None], np.array(head, float), out)
        letter = (np.abs(ctx.z - 12.2) < 0.95) & (np.abs(ctx.a - a) < 0.011) & ~((np.abs(ctx.z - 12.2) < 0.5) & (ctx.a > a) & (np.abs(ctx.z - 12.2) > 0.15))
        out = np.where(letter[:, None], np.array(WHITE, float), out)
        lines = (ctx.z < 9.0) & (ctx.z > 6.6) & (np.mod(ctx.z, 0.8) < 0.2)
        return np.where(lines[:, None], out - 40, out)
    return nocut([bar(tile, (a - 0.034, c - 0.004, 0.6), (a - 0.026, c + 0.006, 14.2), frame),
                  bar(tile, (a - 0.027, c - 0.004, 3.4), (a + 0.027, c + 0.006, 13.8), WHITE, mat=mat)])


def wing_mast(tile, a, c, h, twin=True):
    """a white mast with small wing-shaped reflectors"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    S = [Solid(lambda p: sd_capsule(p, (a, c, 0.5), (a, c, h), 0.75), WHITE, part=side(tile), snow=False)]
    for s in ((-1, 1) if twin else (1,)):
        S.append(Solid(lambda p, s=s: sd_capsule(p, (a, c, h - 4.0), (a + s * 0.055, c, h - 2.2), 0.55), WHITE, part=side(tile), snow=False))
    return nocut(S)


# ----------------------------------------------------------------- Hradec Králové
def hradec_terminal(tile):
    """Hradec Králové, Terminál hromadné dopravy (2008): white shells on steel lattice arches, one per tile, narrow glazed
    strips between them, white columns with a collar, slim white masts, lanes of red-brown paving, stop posts with a
    blue head (photos autobusové nádraží, pohled z dálky; Terminál hromadné dopravy 01, 05, 08)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.0)

    def zv(a):
        return 14.0 + 7.0 * np.sin(np.pi * np.clip((a - 0.04) / 0.92, 0, 1)) ** 0.8

    def shell(p):
        a, z = p[0] / TW, p[2] / ZW
        d = sd_box(p, (0.03, -0.01, 12), (0.97, EDGE, 24))
        return np.maximum(d, (np.abs(z - zv(a)) - 0.5) * 0.62)

    def white(ctx):
        out = noisy((236, 236, 232), ctx, 4)
        return np.where((np.mod(ctx.a, 0.115) < 0.006)[:, None], out - 26, out)

    def truss(p):
        """the lattice arch at the front edge"""
        a, z = p[0] / TW, p[2] / ZW
        t = zv(a) - 0.5 - z
        d = sd_box(p, (0.03, EDGE - 0.012, 12), (0.97, EDGE - 0.002, 24))
        chord = np.minimum(np.abs(t) - 0.35, np.abs(t - 2.2) - 0.35)
        u = np.mod(a, 0.07)
        web = np.maximum(np.abs(u - 0.035 * (1 + 0.0 * t) - (np.clip(t, 0, 2.2) / 2.2 - 0.5) * 0.05) * TW - 0.35, np.abs(t - 1.1) - 1.1)
        return np.maximum(d, np.minimum(chord * 0.62, web * 0.7))
    S = [bus.platform(tile, (188, 180, 170), joints=0.03), setts(tile, KERB, 0.5, (142, 88, 78)),
         Solid(shell, mat=white, part=sp), Solid(truss, (178, 180, 180), part=sp, snow=False),
         Solid(lambda p: sd_box(p, (-0.01, 0.0, 14.2), (0.035, EDGE - 0.01, 14.8)), (178, 206, 218), sp, 0.4, None, False),
         Solid(lambda p: sd_box(p, (0.965, 0.0, 14.2), (1.01, EDGE - 0.01, 14.8)), (178, 206, 218), sp, 0.4, None, False)]
    for a in (0.03, 0.97):
        if a0 <= a <= a1:
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.075, 0.022, bus.PLAT_Z, 14.0), (226, 224, 218), part=sp))
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.075, 0.029, 12.2, 13.6), (168, 168, 164), part=sp))
    return S + hk_post(tile, (40, 82, 164), (236, 206, 66), 0.20) + wing_mast(tile, 0.80, 0.118, 12.6) + bus.furniture(tile, bench=(92, 92, 96))


def hradec_square(tile):
    """Hradec Králové, the stands on Riegrovo náměstí: low flat fully glazed shelters on thin pale steel frames, tall white
    twin masts with small wings, white mosaic islands, purple-brown granite setts, the post with the dark red letter
    square (photos hlavní nádraží, autobusový terminál; SOR NS 18, July 2024)"""
    sp, z = side(tile), bus.PLAT_Z
    S = [bus.platform(tile, (212, 210, 204), joints=0.018), setts(tile, KERB, 0.5, (118, 94, 92))]
    a0, a1 = ends(tile, 0.02)
    b0, b1, c0, c1, zt = 0.30, 0.74, 0.030, 0.118, 11.6
    frame, glass = (222, 224, 220), (196, 214, 210)
    if a0 <= b0 and b1 <= a1:
        S += [bar(tile, (b0 - 0.02, c0 - 0.012, zt), (b1 + 0.02, c1 + 0.016, zt + 0.7), (212, 226, 224), glass=0.30, snow=True),
              bar(tile, (b0 - 0.02, c1 + 0.008, zt - 0.2), (b1 + 0.02, c1 + 0.017, zt + 0.9), frame),
              bar(tile, (b0, c0 - 0.002, z + 0.6), (b1, c0 + 0.002, zt), glass, glass=0.55),
              bar(tile, (b0 - 0.002, c0, z + 0.6), (b0 + 0.002, c1, zt), glass, glass=0.55), bar(tile, (b1 - 0.002, c0, z + 0.6), (b1 + 0.002, c1, zt), glass, glass=0.55),
              bar(tile, (b0 + 0.05, c0 + 0.016, z + 1.8), (b1 - 0.05, c0 + 0.042, z + 2.4), (150, 154, 156)),
              bar(tile, (b1 - 0.10, c0 + 0.004, z + 2.0), (b1 - 0.02, c0 + 0.008, z + 7.6), (196, 44, 52))]
        for a in np.linspace(b0, b1, 5):
            S.append(bar(tile, (a - 0.005, c0 - 0.005, z), (a + 0.005, c0 + 0.005, zt), frame))
            S.append(bar(tile, (a - 0.004, c0, zt - 0.4), (a + 0.004, c1 + 0.01, zt), frame))
        for a in (b0, b1):
            S.append(bar(tile, (a - 0.006, c1 - 0.006, z), (a + 0.006, c1 + 0.006, zt), frame))
    return S + hk_post(tile, (140, 40, 48), (236, 206, 66), 0.16) + wing_mast(tile, 0.88, 0.075, 25.0) + litter(tile, 0.80, color=(96, 100, 104))


# ----------------------------------------------------------------- Trutnov
def trutnov_bus(tile):
    """Trutnov, the bus station: long tilted glass wings on one row of round grey steel posts, a dark spine and close
    white-grey fins under the glass, rising to the lane; wind screens of upright white bars, grey granite setts
    (photo autobusové nádraží (stav květen 2025))"""
    sp, rz = side(tile), vz(12.4, 5.0)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (176, 170, 160), joints=0.03), setts(tile, KERB, 0.36, (148, 146, 140)),
         wing(tile, lambda c: rz(c) + 1.2, (178, 208, 212), 0.5, 0.35)]
    for a in (every(tile, 1 / 7, 1 / 14) if tile.near else every(tile, 1 / 14, 1 / 28)):      # fewer where they cover the bus
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.007, a + 0.007, 0.0, EDGE, lambda c: rz(c) - 0.2, 1.3), (222, 226, 224), part=sp, snow=False))
    S.append(bar(tile, (a0, 0.045, 12.4), (a1, 0.070, 14.2), (72, 78, 84)))
    S.append(bar(tile, (a0, EDGE - 0.005, 17.0), (a1, EDGE + 0.001, 18.6), (206, 214, 214)))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.058, 0.015, bus.PLAT_Z, 13.0), (136, 146, 156), part=sp))
    lo, hi = max(a0, 0.32), min(a1, 0.68)

    def bars(p):
        u = np.mod(p[0] / TW, 0.024)
        return np.maximum(sd_box(p, (lo, 0.026, bus.PLAT_Z), (hi, 0.034, 9.4)), (np.abs(u - 0.012) - 0.005) * TW)
    S.append(Solid(bars, WHITE, part=sp, snow=False))
    return S + _post(tile, 0.12) + bus.furniture(tile, bench=(150, 108, 70))


def _post(tile, a, col=(64, 68, 74), plate=(36, 92, 176), c=SIGN_C, z=11.0):
    """a slim stand post with a small square"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    return nocut([bar(tile, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, z), col),
                  bar(tile, (a - 0.022, c - 0.006, z - 3.0), (a + 0.022, c + 0.007, z), plate, mat=lambda ctx: square(ctx, np.tile(np.array(plate, float), (ctx.z.size, 1)), a, z - 1.5, 1.4, 0.022))])


# ----------------------------------------------------------------- Jaroměř
def jaromer_bus(tile):
    """Jaroměř, the bus terminal (2020): orange-brown laminated timber fins close together under clear glass, dark steel
    posts and beam towards the lane, round concrete columns with a concrete beam at the back, on whose end the letters
    JAROMĚŘ stand (photos Jaroměř, autobusové nádraží (1), (4), (6))"""
    sp, rz = side(tile), vz(13.6, 3.4)
    wood, conc = (204, 124, 62), (212, 206, 190)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (198, 182, 156), joints=0.03, band=(176, 84, 70)), wing(tile, lambda c: rz(c) + 1.9, (206, 222, 222), 0.4, 0.55)]
    for a in (every(tile, 1 / 6, 1 / 12) if tile.near else every(tile, 1 / 11, 1 / 22)):      # fewer where they cover the bus
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.013, a + 0.013, 0.0, EDGE, lambda c: rz(c) - 0.4, 2.2), wood, part=sp, snow=False))
    S += [bar(tile, (a0, 0.0, 12.6), (a1, 0.026, 15.6), conc, snow=True), bar(tile, (a0, 0.100, 14.0), (a1, 0.112, 15.6), (66, 70, 78))]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.016, 0.020, bus.PLAT_Z, 12.8), conc, part=sp))
        S.append(bar(tile, (a - 0.009, 0.100, bus.PLAT_Z), (a + 0.009, 0.112, 14.2), (66, 70, 78)))
    if tile.end_a0:
        def letters(p):
            u = np.mod(p[0] / TW - 0.06, 0.058)
            return np.maximum(sd_box(p, (0.06, 0.004, 15.6), (0.466, 0.012, 19.4)), (u - 0.040) * TW)
        S += nocut([Solid(letters, (246, 246, 244), part=sp, snow=False)])
    for z in (3.8, 5.4):
        S.append(bar(tile, (max(a0, 0.56), 0.010, z - 0.25), (min(a1, 0.96), 0.016, z + 0.25), (60, 62, 68)))
    return S + _post(tile, 0.14) + bus.furniture(tile, bench=(58, 56, 58))


# ----------------------------------------------------------------- Nová Paka
def nova_paka(tile):
    """Nová Paka, the bus terminal (2021): a thin sharply pointed concrete slab with a dark metal edge on pairs of dark
    V-shaped posts, a round hole with a young tree growing through it at the tip, under the slab a glass waiting room
    with a band of upright pale boards, granite setts (photos Nova Paka Kotikova bus terminal a; Autobusový terminál
    Nová Paka)"""
    sp, dark = side(tile), (62, 60, 70)
    a0, a1 = ends(tile, 0.02)
    roof = pointed_roof(tile, dark, (190, 186, 178), z=13.4, dip=0.6, thick=1.2)
    end = tile.end_a0 or tile.end_a1
    ah = 0.42 if tile.end_a0 else 0.58
    if end:
        base = roof[0].fn
        roof[0].fn = lambda p: np.maximum(base(p), 0.052 * TW - np.hypot(p[0] - ah * TW, p[1] - 0.070 * TW))
    S = [bus.platform(tile, (190, 186, 178), joints=0.05), setts(tile, KERB, 0.5, (156, 154, 150))] + roof

    def room(ctx):
        out = np.where((ctx.z > 8.6)[:, None], noisy((206, 162, 108), ctx, 8), noisy((92, 112, 118), ctx, 5))
        slats = (ctx.z > 8.6) & (np.mod(ctx.a + ctx.c, 0.016) < 0.005)
        out = np.where(slats[:, None], out - 34, out)
        mull = (ctx.z < 8.6) & (np.mod(ctx.a, 0.075) < 0.006)
        out = np.where(mull[:, None], np.array(dark, float), out)
        return np.where((ctx.z > 11.8)[:, None], np.array(dark, float), out)
    lo, hi = (0.60 if tile.end_a0 else -0.01), (0.40 if tile.end_a1 else 1.01)
    if hi - lo > 0.2 and tile.near:              # seen from behind: clear glass, so the bus in the bay shows
        S += [bar(tile, (lo, 0.0, bus.PLAT_Z), (hi, 0.004, 9.4), (150, 172, 176), glass=0.62), bar(tile, (lo, 0.0, 9.4), (hi, 0.010, 11.4), (206, 162, 108), mat=room),
              bar(tile, (lo, 0.0, bus.PLAT_Z), (hi, 0.008, 3.2), dark)]
    elif hi - lo > 0.2:
        S.append(bar(tile, (lo, 0.0, bus.PLAT_Z), (hi, 0.082, 13.6), dark, mat=room))
    for a in ([0.26 if tile.end_a0 else 0.74] if end else []) + ([0.80, 0.30] if not end else []):
        for s in (-1, 1):
            S.append(Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.112, bus.PLAT_Z), (a + s * 0.050, 0.112, 13.6), 0.85), dark, part=sp, snow=False))
    if end:
        S.append(Solid(lambda p: sd_capsule(p, (ah, 0.070, bus.PLAT_Z), (ah, 0.070, 14.0), 0.35), (110, 84, 62), part=sp, snow=False))
        crown = Solid(lambda p: (np.sqrt(((p[0] - ah * TW) / 3.6) ** 2 + ((p[1] - 0.070 * TW) / 3.6) ** 2 + ((p[2] - 17.0 * ZW) / 4.4) ** 2) - 1) * 2.4,
                      mat=lambda ctx: noisy((96, 142, 72), ctx, 34), part=sp)
        S += nocut([crown])
    return S + _post(tile, 0.10 if not tile.end_a0 else 0.50, dark, (240, 240, 240), z=9.0) + bus.furniture(tile, bench=(178, 104, 66))


# ----------------------------------------------------------------- Svoboda nad Úpou
def svoboda_bus(tile):
    """Svoboda nad Úpou, the bus side of the terminal: the wave roof of close brown timber ribs on tall galvanised posts, a
    dark stone wall with timetable cases and benches, small red plates with the stand numbers (photo Svoboda
    Nadrazni bus, 2021)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)

    def top(ctx):
        out = noisy((150, 134, 118), ctx, 7)
        out = np.where((np.mod(ctx.a, 1 / 14) < 0.022)[:, None], noisy(SV_WOOD, ctx, 8), out)
        return np.where((ctx.c > EDGE - 0.010)[:, None], np.array((206, 200, 192), float), out)

    def cases(ctx):
        out = stone(ctx)
        on = (np.abs(np.mod(ctx.a, 1 / 3) - 1 / 6) < 0.075) & (ctx.z > 4.6) & (ctx.z < 8.6) & (ctx.c > 0.012)
        return np.where(on[:, None], np.array((226, 226, 216), float), out)
    S = [bus.platform(tile, SV_BASE, joints=0.03),
         Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, lambda c: _wave(c, EDGE, 12.0, 4.6), 0.9), mat=top, part=sp),
         _ribs(tile, EDGE, 17.0, 0.9 if tile.near else 2.4, 1 / 14), bar(tile, (a0, 0.0, bus.PLAT_Z), (a1, 0.018, 3.4 if tile.near else 10.0), (96, 78, 74), mat=cases)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.100, 0.014, bus.PLAT_Z, 14.4), SV_ZINC, part=sp))
        S += nocut([bar(tile, (a - 0.016, 0.112, 10.4), (a + 0.016, 0.118, 12.6), (188, 40, 48))])
    return S + bus.furniture(tile, bench=(128, 92, 66))


def svoboda_arch(tile):
    """Svoboda nad Úpou, the wide timber barrel over the bus lane on tall round galvanised posts with a dark pink-red edge
    and thin tie rods (photos nové autobusové nádraží, 2009; Svoboda Nadrazni bus)"""
    a0, a1 = ends(tile, 0.02)
    k = 0.10

    def arch(c):
        return 17.4 + 6.0 * np.sin(np.pi * np.clip((c - k) / (1 - 2 * k), 0, 1))

    def top(ctx):
        out = noisy((198, 188, 172), ctx, 6)
        out = np.where((np.mod(ctx.a, 1 / 8) < 0.010)[:, None], out - 24, out)
        rim = (ctx.a < a0 + 0.030) & bool(tile.end_a0) | (ctx.a > a1 - 0.030) & bool(tile.end_a1)
        return np.where(rim[:, None], np.array(SV_WOOD, float), out)
    S = [Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, KERB, bus.PLAT_Z)), SV_BASE, "back"),
         Solid(lambda p: sd_box(p, (a0, 1 - KERB, -1), (a1, 1.01, bus.PLAT_Z)), SV_BASE, "back"),
         Solid(lambda p: sd_profile(p, a0, a1, k, 1 - k, arch, 1.0), mat=top, part="front")]
    for q in S[:2]:
        q.ground = True
    for c in (k, 1 - k):
        S.append(Solid(lambda p, c=c: sd_box(p, (a0, c - 0.012, 15.6), (a1, c + 0.012, 18.2)), SV_PINK, "front"))
        for a in every(tile, 1 / 2, 1 / 4):
            S.append(Solid(lambda p, a=a, c=c: sd_cyl_z(p, a, c, 0.017, 1.0, 16.0), SV_ZINC, part="back" if c < 0.5 else "front"))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, k, 17.0), (a, 1 - k, 17.0), 0.25), (206, 210, 212), "front", snow=False))
    return S


svoboda_arch.road = True
svoboda_arch.rooflights = {"lo": 0.06, "hi": 0.60, "zmin": 14.0}

for _m in (hradec_terminal, hradec_square, trutnov_bus, jaromer_bus, nova_paka, svoboda_bus):
    road(_m)
svoboda_bus.rooflights = {"lo": 0.28, "hi": 0.60, "zmin": 14.0, "glass": 0.70, "tint": (206, 178, 150)}       # the wave stands low over the bus

MODELS = {
    "hkk_hradec": hradec_canopy, "hkk_hradec_open": hradec_open, "hkk_jaromer": jaromer, "hkk_jaromer_open": jaromer_open,
    "hkk_tyniste": tyniste, "hkk_tyniste_open": tyniste_open, "hkk_svoboda": svoboda_rail, "hkk_svoboda_open": svoboda_open,
    "hkkr_hradec_terminal": hradec_terminal, "hkkr_hradec_square": hradec_square, "hkkr_trutnov": trutnov_bus, "hkkr_jaromer": jaromer_bus,
    "hkkr_nova_paka": nova_paka, "hkkr_svoboda": svoboda_bus, "hkkr_svoboda_arch": svoboda_arch,
}

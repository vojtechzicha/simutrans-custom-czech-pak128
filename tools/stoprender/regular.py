"""Everyday railway platforms of Czech country stations (group Stations): the raised slab with the
ribbed concrete edge of the new rebuilds, the one on concrete consoles, and the low gravel one, each
open or with one of the usual shelters.

After the list of the Hradec timetable session of 2026-12-22 (stations_regular_rail.md, kinds 4-9) and
the Wikimedia Commons photographs named per part. Every slab has its open object, so shelter tiles
and open tiles join without a seam (the rule of rail.open_platform).
"""
from __future__ import annotations

import numpy as np

from brno import v_canopy
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_profile
from metro import ends, noisy, side
from rail import EDGE, PLAT_Z, SIGN_BLUE, SODIUM, YELLOW, benches, every, lamps, name_board, platform_furniture

C_EDGE = 0.5 - EDGE
LOW_Z = 1.2
NARROW_Z = 2.0
CONC = (194, 192, 184)


# ----------------------------------------------------------------- slabs
def slab(tile, kind):
    """The platform on the far side. "ribbed": light blocks, a smooth lip over a recessed wall with a rib about
    every metre (photo Hronov, Ostrovní nástupiště); "console": thick slabs on short consoles with dark gaps
    between them (photos Moravská Třebová, nástupiště; zastávka Vítanov); "low": gravel behind a concrete block
    edge"""
    a0, a1 = ends(tile, 0.04)
    sp = side(tile)
    z = LOW_Z if kind == "low" else PLAT_Z
    base = {"ribbed": (190, 190, 186), "console": (168, 160, 150), "low": (156, 146, 130)}[kind]

    def top(ctx):
        out = noisy(base, ctx, 24 if kind == "low" else 8)
        if kind != "low":
            j = (np.mod(ctx.a, 0.04) < 0.004) | (np.mod(ctx.c, 0.04) < 0.004)
            out = np.where(j[:, None], out - 12, out)
        lip = ctx.c > C_EDGE - (0.018 if kind == "low" else 0.030)
        out = np.where(lip[:, None], noisy((206, 204, 196) if kind == "ribbed" else CONC, ctx, 6), out)
        if kind != "low":
            line = (ctx.c > C_EDGE - 0.050) & (ctx.c < C_EDGE - 0.042)
            out = np.where(line[:, None], np.array(YELLOW, float), out)
        if kind == "ribbed":
            strip = (ctx.c > C_EDGE - 0.074) & (ctx.c < C_EDGE - 0.054)
            out = np.where((strip & (np.mod(ctx.a, 0.010) < 0.005))[:, None], out + 16, out)
        return out
    if kind == "low":
        return [Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, C_EDGE, z)), mat=top, part=sp)]
    lip_t = 0.6 if kind == "ribbed" else 0.9
    S = [Solid(lambda p: sd_box(p, (a0, -0.01, z - lip_t), (a1, C_EDGE, z)), mat=top, part=sp)]
    dark = (150, 148, 142) if kind == "ribbed" else (60, 58, 56)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, C_EDGE - 0.016, z - lip_t)), dark, part=sp, snow=False))
    step, w = (0.050, 0.010) if kind == "ribbed" else (0.062, 0.026)

    def ribs(p):
        u = np.mod(p[0] / TW, step)
        return np.maximum(sd_box(p, (a0, C_EDGE - 0.030, -1), (a1, C_EDGE - 0.003, z - lip_t)), (np.minimum(u, step - u) - w / 2) * TW)
    S.append(Solid(ribs, (200, 198, 190) if kind == "ribbed" else (166, 162, 154), part=sp, snow=False))
    return S


def narrow_slab(tile):
    """The narrow old platform of the country halts: two rows of big brown-grey slabs with rough edges on low concrete blocks, dark gaps between them, nothing but grass behind (Luhov and Záhořice, atlasdrah.net 11112 and 11107 in
    the list of the Karlovarský timetable session)"""
    a0, a1 = ends(tile, 0.04)
    sp, c0, z = side(tile), C_EDGE - 0.135, NARROW_Z

    def top(ctx):
        k = np.floor(ctx.a / 0.125) + 7 * np.floor((ctx.c - c0) / 0.068)
        out = noisy((172, 162, 146), ctx, 18) + ((np.mod(k * 37, 5) - 2) * 4)[:, None]
        j = (np.mod(ctx.a, 0.125) < 0.006) | (np.abs(ctx.c - c0 - 0.068) < 0.003)
        out = np.where(j[:, None], np.array((106, 100, 88), float), out)
        return np.where(((ctx.c > C_EDGE - 0.012) & ~j)[:, None], noisy((192, 184, 168), ctx, 12), out)

    def blocks_(p):
        u = np.mod(p[0] / TW, 0.125)
        return np.maximum(sd_box(p, (a0, c0 + 0.012, -1), (a1, C_EDGE - 0.006, z - 0.7)), (np.minimum(u, 0.125 - u) - 0.018) * TW)
    return [Solid(lambda p: sd_box(p, (a0, c0, z - 0.75), (a1, C_EDGE, z)), mat=top, part=sp), Solid(lambda p: sd_box(p, (a0, c0 + 0.010, -1), (a1, C_EDGE - 0.022, z - 0.7)), (66, 62, 56), part=sp, snow=False), Solid(blocks_, (150, 142, 128), part=sp, snow=False)]


def white_slab(tile):
    """The platform of the AŽD line: low, on short consoles, its edge slab and the consoles painted bright white, cream-grey blocks with a strip of brick-red ones along the middle (Podsedice, September 2024)"""
    a0, a1 = ends(tile, 0.04)
    sp, c0, z = side(tile), 0.010, LOW_Z

    def top(ctx):
        out = noisy((196, 186, 168), ctx, 9)
        out = np.where(((np.mod(ctx.a, 0.022) < 0.004) | (np.mod(ctx.c, 0.022) < 0.004))[:, None], out - 14, out)
        mid = (c0 + C_EDGE) / 2 + 0.02
        out = np.where((np.abs(ctx.c - mid) < 0.030)[:, None], noisy((186, 88, 72), ctx, 10), out)
        return np.where((ctx.c > C_EDGE - 0.052)[:, None], np.array((248, 248, 244), float), out)
    S = [Solid(lambda p: sd_box(p, (a0, c0, -1), (a1, C_EDGE - 0.020, z - 0.5)), (150, 146, 138), part=sp, snow=False), Solid(lambda p: sd_box(p, (a0, c0, z - 0.8), (a1, C_EDGE, z)), mat=top, part=sp)]
    return S + [Solid(lambda p, a=a: sd_box(p, (a - 0.012, C_EDGE - 0.022, -1), (a + 0.012, C_EDGE - 0.004, z - 0.7)), (240, 240, 236), part=sp, snow=False) for a in every(tile, 1 / 6, 1 / 12)]


def fence(tile, col, z0):
    """the tube railing along the back"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [Solid(lambda p, z=z: sd_box(p, (a0, 0.004, z - 0.25), (a1, 0.011, z + 0.25)), col, part=sp, snow=False) for z in (z0 + 2.0, z0 + 3.9)]
    for ar in every(tile, 1 / 7):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.004, 0.003, z0), (ar + 0.004, 0.012, z0 + 4.1)), col, part=sp, snow=False))
    return S


# ----------------------------------------------------------------- shelters
def sign(tile, m, w, c, z0, z1, t=0.004, col=SIGN_BLUE):
    def mat(ctx):
        on = (np.abs(ctx.z - (z0 + z1) / 2) < (z1 - z0) * 0.24) & (np.abs(ctx.a - m) < w * 0.80) & (np.mod(ctx.a, 0.020) < 0.0135)
        return np.where(on[:, None], np.array((242, 242, 242), float), np.array(col, float))
    return Solid(lambda p: sd_box(p, (m - w, c - t, z0), (m + w, c + t, z1)), mat=mat, part=side(tile), snow=False)


def box(tile, lo, hi, col=None, mat=None, glass=0.0, snow=False):
    return Solid(lambda p: sd_box(p, lo, hi), col if mat is None else (200, 200, 200), side(tile), glass, mat, snow)


def fits(tile, b0, b1):
    a0, a1 = ends(tile, 0.04)
    return a0 <= b0 and b1 <= a1


def precast(paint):
    def model(tile, z):
        """The precast shelter: three walls, each a smooth frame round a sunken panel of coarse pebbles, a flat roof
        with a deep plain edge, the blue board standing on its front edge; weathered grey or repainted light
        (photos Chvaleč - železniční zastávka; Zastávka Prostřední Lipka)"""
        b0, b1, c0, c1 = 0.33, 0.67, 0.020, 0.140
        if not fits(tile, b0, b1):
            return []
        frame, panel = ((172, 170, 162), (134, 128, 116)) if paint == "grey" else ((222, 222, 218), (202, 202, 196))

        def wall(ctx):
            out = noisy(frame, ctx, 9)
            across = np.abs(ctx.n[:, 0]) > 0.7
            s = np.where(across, (ctx.c - c0) / (c1 - c0), (ctx.a - b0) / (b1 - b0))
            inner = (s > 0.17) & (s < 0.83) & (ctx.z > z + 1.4) & (ctx.z < z + 7.6)
            grain = noisy(panel, ctx, 34 if paint == "grey" else 18)
            return np.where(inner[:, None], np.where((np.mod(ctx.a + ctx.c, 0.012) < 0.004)[:, None], grain - 18, grain), out)
        S = [box(tile, (b0, c0, z), (b1, c0 + 0.014, z + 9.0), mat=wall), box(tile, (b0, c0, z), (b0 + 0.016, c1, z + 9.0), mat=wall),
             box(tile, (b1 - 0.016, c0, z), (b1, c1, z + 9.0), mat=wall),
             Solid(lambda p: sd_box(p, (b0 - 0.012, c0 - 0.010, z + 9.0), (b1 + 0.012, c1 + 0.014, z + 10.8)), mat=lambda ctx: noisy(frame, ctx, 9), part=side(tile)),
             box(tile, (b0 + 0.04, c0 + 0.016, z + 1.5), (b1 - 0.06, c0 + 0.044, z + 2.1), (92, 72, 58) if paint == "grey" else (62, 64, 68))]
        S.append(sign(tile, (b0 + b1) / 2, 0.115, c1 + 0.012, z + 10.6, z + 13.4, col=SIGN_BLUE if paint == "grey" else (30, 44, 104)))
        return S + ([box(tile, (b0 + 0.05, c0 + 0.015, z + 4.6), (b0 + 0.10, c0 + 0.018, z + 7.2), (232, 232, 226))])
    return model


def glazed(frame, roof, board_on_roof):
    def model(tile, z):
        """The glass shelter of the corridor halts: steel posts, glass at the back and the ends, a thin roof arched a
        little from front to back; light sky-blue with the name board on the roof's front edge (photos
        Pardubice-Opočínek, Pardubice-Svítkov), or dark grey posts under a pink-brown roof with the board on posts
        of its own (Krasíkov, železniční zastávka)"""
        b0, b1, c0, c1 = 0.26, 0.74, 0.024, 0.150
        if not fits(tile, b0, b1):
            return []
        zt = z + 9.6

        def rz(c):
            u = np.clip((c - c0) / (c1 + 0.03 - c0), 0, 1)
            return zt + 1.5 * np.sin(np.pi * np.clip(0.18 + 0.82 * u, 0, 1))

        def sheet(ctx):
            out = noisy(roof, ctx, 5)
            rim = (ctx.c > c1 + 0.020) | (np.abs(ctx.a - b0 + 0.02) < 0.008) | (np.abs(ctx.a - b1 - 0.02) < 0.008)
            return np.where(rim[:, None], np.array(frame if board_on_roof else (40, 62, 140), float), out)
        glass = (198, 214, 206)
        S = [Solid(lambda p: sd_profile(p, b0 - 0.02, b1 + 0.02, c0 - 0.012, c1 + 0.030, rz, 0.7), mat=sheet, part=side(tile)),
             box(tile, (b0, c0 - 0.002, z + 0.6), (b1, c0 + 0.002, zt), glass, glass=0.55)]
        for a in (b0, b1):
            S.append(box(tile, (a - 0.002, c0, z + 0.6), (a + 0.002, c1, zt), glass, glass=0.55))
            S.append(box(tile, (a - 0.007, c1 - 0.007, z), (a + 0.007, c1 + 0.007, zt + 0.6), frame))
        for a in np.linspace(b0, b1, 5):
            S.append(box(tile, (a - 0.006, c0 - 0.006, z), (a + 0.006, c0 + 0.006, zt + 0.5), frame))
        S += [box(tile, (b0, c0 - 0.004, zt - 0.5), (b1, c0 + 0.004, zt + 0.2), frame), box(tile, (b0, c1 - 0.004, zt - 0.2), (b1, c1 + 0.004, zt + 0.6), frame),
              box(tile, (b0 + 0.05, c0 + 0.020, z + 1.7), (b1 - 0.16, c0 + 0.050, z + 2.3), (128, 82, 62)),
              box(tile, (b0 + 0.20, c0 + 0.003, z + 4.8), (b0 + 0.28, c0 + 0.006, z + 7.6), (234, 234, 228))]
        if board_on_roof:
            S.append(sign(tile, 0.47, 0.17, c1 + 0.026, zt + 1.2, zt + 3.9))
        else:
            S.append(sign(tile, 0.88, 0.085, 0.030, z + 6.2, z + 8.8))
            S += [box(tile, (a - 0.004, 0.026, z), (a + 0.004, 0.034, z + 9.0), (170, 174, 176)) for a in (0.82, 0.94)]
        return S
    return model


def masonry(tile, z):
    """The rendered box with one wide opening in a brick-red frame, the blue board on the wall above it, a dark brown
    roof edge reaching forward (photos Platěnice train stop; Bořice-zastávka2025)"""
    b0, b1, c0, c1 = 0.31, 0.69, 0.006, 0.130
    if not fits(tile, b0, b1):
        return []

    def wall(ctx):
        out = noisy((240, 216, 166), ctx, 7)
        front = ctx.c > c1 - 0.004
        s, h = np.abs(ctx.a - 0.47), ctx.z - z
        out = np.where((front & (s < 0.090) & (h < 7.2))[:, None], np.array((186, 84, 62), float), out)
        return np.where((front & (s < 0.074) & (h < 6.2))[:, None], np.array((70, 62, 52), float), out)
    S = [box(tile, (b0, c0, z), (b1, c1, z + 10.6), mat=wall),
         Solid(lambda p: sd_box(p, (b0 - 0.006, c0 - 0.004, z + 10.6), (b1 + 0.006, c1, z + 11.1)), (150, 142, 132), part=side(tile)),
         Solid(lambda p: sd_box(p, (b0 - 0.020, c1 - 0.004, z + 9.9), (b1 - 0.01, c1 + 0.034, z + 11.4)), (84, 62, 52), part=side(tile)),
         sign(tile, 0.47, 0.080, c1 + 0.003, z + 7.5, z + 9.7)]
    return S


def hut(kind):
    def model(tile, z):
        """The waiting hut: a light cabin under a single-pitch roof that sticks out to the track, a doorway and a small
        window, dark brown boards with a red-brown roof edge or grey corrugated sheet with visible roof beams; the board
        beside it on two posts (photos Dolni Orlice (train station) A.; Vendolí zastávka 03)"""
        b0, b1, c0, c1 = 0.33, 0.63, 0.012, 0.112
        if not fits(tile, b0, 0.94):
            return []
        wood = kind == "boards"

        def rz(c):
            return z + 8.4 + 2.2 * np.clip(c / 0.15, 0, 1)

        def wall(ctx):
            out = noisy((118, 88, 64) if wood else (176, 182, 184), ctx, 9)
            j = (np.mod(ctx.z, 0.7) < 0.18) if wood else (np.mod(ctx.a + ctx.c, 0.014) < 0.006)
            out = np.where(j[:, None], out - 24, out)
            front, h = ctx.c > c1 - 0.004, ctx.z - z
            out = np.where((front & (np.abs(ctx.a - 0.545) < 0.030) & (h < 7.4))[:, None], np.array((38, 34, 32), float), out)
            out = np.where((front & (np.abs(ctx.a - 0.42) < 0.040) & (h > 3.8) & (h < 7.0))[:, None], np.array((226, 226, 206), float), out)
            sidew = (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.c - 0.062) < 0.020) & (h > 4.2) & (h < 7.0)
            return np.where(sidew[:, None], np.array((74, 82, 86), float), out)
        S = [Solid(lambda p: np.maximum(sd_box(p, (b0, c0, z), (b1, c1, z + 12)), (p[2] / ZW - rz(p[1] / TW)) * ZW * 0.8), (200, 200, 200), side(tile), 0.0, wall, False),
             Solid(lambda p: sd_profile(p, b0 - 0.016, b1 + 0.016, c0 - 0.010, c1 + 0.045, rz, 0.8),
                   mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((132, 104, 92) if wood else (158, 162, 162), ctx, 7),
                                            np.array((138, 58, 50) if wood else (126, 130, 132), float)), part=side(tile)),
             sign(tile, 0.82, 0.085, 0.030, z + 6.4, z + 9.0, col=(64, 156, 190) if wood else (30, 44, 104))]
        S += [box(tile, (a - 0.004, 0.026, z), (a + 0.004, 0.034, z + 9.2), (170, 174, 176)) for a in (0.76, 0.88)]
        return S
    return model


def teal_sheet(tile, z, col=(40, 142, 132)):
    """The shelter of the line Plzeň - Klatovy: a frame of teal-green square tubes, back and sides of light grey corrugated sheet laid flat with a gap below, one thin roof
    sloping to the back, a teal bench, the big blue name board on the front edge and a small one over it (atlasdrah.net 12174 and 12169 in the list of the Plzeň
    timetable session)"""
    b0, b1, c0, c1 = 0.28, 0.72, 0.024, 0.130
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []

    def rz(c):
        return z + 8.6 + 1.5 * np.clip((c - c0) / (c1 - c0), 0, 1.2)

    def sheet(ctx):
        return np.where((np.mod(ctx.z - z, 0.66) < 0.26)[:, None], noisy((196, 202, 202), ctx, 5) - 26, noisy((196, 202, 202), ctx, 5))
    S = [Solid(lambda p: sd_profile(p, b0 - 0.018, b1 + 0.018, c0 - 0.014, c1 + 0.026, rz, 0.7), mat=lambda ctx: np.where((np.mod(ctx.a, 0.018) < 0.007)[:, None], np.array((158, 166, 168), float), noisy((184, 190, 192), ctx, 5)), part=side(tile)),
         box(tile, (b0, c0 - 0.003, z + 1.3), (b1, c0 + 0.003, z + 8.4), mat=sheet)]
    for a in (b0, b1):
        S += [box(tile, (a - 0.003, c0, z + 1.3), (a + 0.003, c1 - 0.03, z + 8.6), mat=sheet), box(tile, (a - 0.006, c1 - 0.006, z), (a + 0.006, c1 + 0.006, z + 10.0), col)]
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.006, c0 - 0.007, z), (a + 0.006, c0 + 0.006, z + 8.8), col))
    return S + [box(tile, (b0, c1 - 0.005, z + 9.4), (b1, c1 + 0.005, z + 10.1), col), box(tile, (b0 + 0.05, c0 + 0.014, z + 1.8), (b1 - 0.05, c0 + 0.042, z + 2.4), col),
                sign(tile, 0.50, 0.150, c1 + 0.020, z + 10.8, z + 13.4), sign(tile, 0.42, 0.055, c1 + 0.020, z + 13.7, z + 15.0)]


def blue_edge(tile, z):
    """The shelter of the corridor halts west of Prague: light grey posts, a back of corrugated sheet with a band of glass, a wind break in front, a low roof with a deep royal
    blue edge all round, blue seats, the name board on the roof (atlasdrah.net 12113 Klabava and 12117 Doubravka in the same list)"""
    b0, b1, c0, c1, col, blue = 0.20, 0.80, 0.024, 0.150, (190, 194, 196), (32, 66, 170)
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []

    def back(ctx):
        out = noisy((206, 210, 210), ctx, 4)
        out = np.where((np.mod(ctx.a, 0.014) < 0.005)[:, None], out - 24, out)
        return np.where((np.abs(ctx.z - z - 5.4) < 1.5)[:, None], np.array((120, 146, 160), float), out)
    S = [box(tile, (b0 - 0.02, c0 - 0.014, z + 9.4), (b1 + 0.02, c1 + 0.026, z + 11.2), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((176, 182, 186), ctx, 5), np.array(blue, float)), snow=True),
         box(tile, (b0, c0 - 0.003, z + 0.6), (b1, c0 + 0.003, z + 9.4), mat=back), box(tile, (b0 - 0.003, c0, z + 0.6), (b0 + 0.003, c1, z + 9.4), mat=back), box(tile, (b0, c1 - 0.003, z + 0.6), (b0 + 0.12, c1 + 0.003, z + 9.4), mat=back)]
    for a in np.linspace(b0, b1, 6):
        S.append(box(tile, (a - 0.005, c0 - 0.006, z), (a + 0.005, c0 + 0.005, z + 9.5), col))
    for a in (b0, b0 + 0.12, 0.56, b1):
        S.append(box(tile, (a - 0.005, c1 - 0.005, z), (a + 0.005, c1 + 0.005, z + 9.5), col))
    for a in np.arange(0.40, 0.72, 0.040):
        S.append(box(tile, (a - 0.013, c0 + 0.016, z + 1.8), (a + 0.013, c0 + 0.040, z + 2.6), blue))
    return S + [sign(tile, 0.56, 0.150, c1 + 0.020, z + 11.5, z + 14.0)]


def panel_hut(paint):
    def model(tile, z):
        """The light cabin of flat panels with a closed room: a thin flat roof that sticks out, a door between two rows of narrow upright windows, the name board on the roof's front
        edge (Dubová Lhota, Lomnička, Všenice in the list of the Plzeň timetable session; photo Zastávka Lomnička)"""
        b0, b1, c0, c1 = 0.26, 0.74, 0.008, 0.120
        if not fits(tile, b0, b1):
            return []

        def wall(ctx):
            out = noisy(paint, ctx, 6)
            front, h, s = ctx.c > c1 - 0.004, ctx.z - z, np.abs(ctx.a - 0.5)
            out = np.where((np.mod(ctx.a + ctx.c, 0.060) < 0.004)[:, None], out - 22, out)
            out = np.where((front & (s < 0.028) & (h < 7.4))[:, None], np.array((92, 84, 78), float), out)
            win = (front & (s > 0.046) & (s < 0.215) & (np.mod(s - 0.046, 0.034) < 0.022)) | ((np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.c - 0.064) < 0.022))
            return np.where((win & (h > 3.6) & (h < 7.2))[:, None], np.array((66, 76, 84), float), out)
        return [box(tile, (b0, c0, z), (b1, c1, z + 9.0), mat=wall),
                Solid(lambda p: sd_box(p, (b0 - 0.022, c0 - 0.012, z + 9.0), (b1 + 0.022, c1 + 0.034, z + 10.1)), (186, 184, 178), part=side(tile)), sign(tile, 0.5, 0.110, c1 + 0.036, z + 9.9, z + 12.5)]
    return model


def anthracite(tile, z):
    """The newest shelter of the railway: anthracite steel, a flat roof with light timber boards underneath, clear glass, one bench, a railing of upright bars beside it, the dark blue
    name board on two dark posts (Dýšina in the list of the Plzeň timetable session, atlasdrah.net 15298)"""
    b0, b1, c0, c1, col = 0.27, 0.69, 0.020, 0.140, (62, 68, 76)
    if not fits(tile, b0, 0.95):
        return []

    def slab_(ctx):
        out = np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((104, 110, 118), ctx, 5), np.array(col, float))
        return np.where((ctx.z < z + 9.9)[:, None], np.array((204, 160, 104), float), out)
    glass = (190, 208, 212)
    S = [box(tile, (b0 - 0.022, c0 - 0.014, z + 9.2), (b1 + 0.022, c1 + 0.030, z + 11.2), mat=slab_, snow=True), box(tile, (b0, c0 - 0.002, z + 0.7), (b1, c0 + 0.002, z + 9.2), glass, glass=0.60)]
    for a in (b0, b1):
        S.append(box(tile, (a - 0.002, c0, z + 0.7), (a + 0.002, c1 - 0.02, z + 9.2), glass, glass=0.60))
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.006, c0 - 0.006, z), (a + 0.006, c0 + 0.006, z + 9.3), col))
    for a in (b0, b1):
        S.append(box(tile, (a - 0.006, c1 - 0.006, z), (a + 0.006, c1 + 0.006, z + 9.3), col))
    S += [box(tile, (b0 + 0.06, c0 + 0.022, z + 1.8), (b1 - 0.14, c0 + 0.050, z + 2.4), (190, 146, 94)), sign(tile, 0.85, 0.085, 0.030, z + 6.4, z + 9.0, col=(26, 40, 92))]
    return S + [box(tile, (a - 0.005, 0.025, z), (a + 0.005, 0.035, z + 9.2), col) for a in (0.785, 0.915)]


def leaning_sheet(tile, z):
    """The shelter of the line to Radnice: a grey steel frame whose back wall leans backwards while the front posts rake forwards, walls and roof of bare corrugated sheet, the roof rising to the track, the blue name board on
    its front edge (Břasy, Dolní Stupno; atlasdrah.net 12142 in the list of the Plzeň timetable session)"""
    b0, b1, c0, c1, col = 0.28, 0.72, 0.034, 0.118, (118, 124, 128)
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []

    def rz(c):
        return z + 8.2 + 2.6 * np.clip((c + 0.004) / 0.160, 0, 1.1)

    def sheet(ctx):
        out = noisy((176, 180, 180), ctx, 7)
        return np.where((np.mod(ctx.a, 0.016) < 0.006)[:, None], out - 26, out)

    def back(p):
        c = c0 - 0.0030 * (p[2] / ZW - z)
        return np.maximum(np.abs(p[1] / TW - c) * TW - 0.45, sd_box(p, (b0, -0.03, z + 0.6), (b1, 0.10, z + 8.4)))
    S = [Solid(back, mat=sheet, part=side(tile), snow=False), Solid(lambda p: sd_profile(p, b0 - 0.016, b1 + 0.016, -0.006, c1 + 0.044, rz, 0.8), mat=sheet, part=side(tile)), box(tile, (b0 + 0.03, c0 + 0.006, z + 1.9), (b1 - 0.03, c0 + 0.034, z + 2.6), (132, 98, 68))]
    for a in (b0 + 0.004, 0.5, b1 - 0.004):
        S += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.076, z), (a, c1 + 0.030, z + 10.0), 0.6), col, part=side(tile), snow=False), Solid(lambda p, a=a: sd_capsule(p, (a, 0.076, z), (a, 0.012, z + 8.4), 0.6), col, part=side(tile), snow=False)]
    return S + [sign(tile, 0.5, 0.110, c1 + 0.044, z + 10.6, z + 13.2)]


def arched_sheet(tile, z):
    """The long shelter of the line to Cheb: back and sides of light grey corrugated sheet laid flat between blue-grey posts, a field of glass here and there, a low arched translucent roof with blue-grey ribs, the name board on its
    edge (Pňovany zastávka, Vochov; atlasdrah.net 12090)"""
    b0, b1, c0, c1, col = 0.16, 0.84, 0.020, 0.136, (112, 132, 150)
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []
    cm = (c0 + c1) / 2

    def rz(c):
        return z + 8.4 + 2.0 * np.sqrt(np.clip(1 - ((np.asarray(c) - cm) / 0.082) ** 2, 0, 1))

    def sheet(ctx):
        out = np.where((np.mod(ctx.z - z, 0.7) < 0.26)[:, None], noisy((214, 216, 212), ctx, 5) - 26, noisy((214, 216, 212), ctx, 5))
        return np.where(((np.abs(ctx.a - 0.5) < 0.085) & (ctx.z > z + 3.0) & (np.abs(ctx.n[:, 0]) < 0.6))[:, None], np.array((150, 172, 182), float), out)
    roof = lambda ctx: np.where((np.mod(ctx.a - b0, 0.085) < 0.009)[:, None], np.array(col, float), noisy((214, 224, 224), ctx, 4))
    S = [Solid(lambda p: sd_profile(p, b0 - 0.014, b1 + 0.014, cm - 0.078, cm + 0.078, rz, 0.6), mat=roof, part=side(tile), glass=0.15), box(tile, (b0, c0 - 0.003, z + 0.8), (b1, c0 + 0.003, z + 8.8), mat=sheet)]
    for a in (b0, b1):
        S.append(box(tile, (a - 0.003, c0, z + 0.8), (a + 0.003, c1 - 0.02, z + 8.8), mat=sheet))
    for a in np.linspace(b0, b1, 5):
        S += [box(tile, (a - 0.005, c0 - 0.007, z), (a + 0.005, c0 + 0.006, z + 9.2), col), box(tile, (a - 0.005, c1 - 0.005, z), (a + 0.005, c1 + 0.005, z + 9.2), col)]
    return S + [box(tile, (b0 + 0.06, c0 + 0.014, z + 1.8), (b1 - 0.06, c0 + 0.040, z + 2.4), (150, 110, 74)), sign(tile, 0.5, 0.120, c1 + 0.014, z + 10.0, z + 12.4)]


def red_tiles(tile, z):
    """Železná Ruda-Alžbětín, the Czech platforms: glass on anthracite posts under a low red roof of sheet shaped like tiles (photo Železná Ruda-Alžbětín, česká nástupiště (říjen 2026))"""
    b0, b1, c0, c1, col = 0.24, 0.76, 0.022, 0.128, (66, 72, 80)
    if not fits(tile, b0 - 0.03, b1 + 0.03):
        return []
    cm = (c0 + c1) / 2

    def rz(c):
        return z + 11.8 - 2.4 * np.abs(np.asarray(c) - cm) / 0.08

    def roof(ctx):
        out = noisy((196, 58, 52), ctx, 9)
        out = np.where(((np.mod(ctx.a, 0.022) < 0.007) | (np.mod(ctx.c, 0.020) < 0.004))[:, None], out - 24, out)
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((130, 42, 42), float), out)
    glass = (190, 208, 212)
    S = [Solid(lambda p: sd_profile(p, b0 - 0.028, b1 + 0.028, cm - 0.084, cm + 0.084, rz, 0.9), mat=roof, part=side(tile)), box(tile, (b0, c0 - 0.002, z + 0.7), (b1, c0 + 0.002, z + 9.0), glass, glass=0.58)]
    for a in (b0, b1):
        S.append(box(tile, (a - 0.002, c0, z + 0.7), (a + 0.002, c1 - 0.02, z + 9.0), glass, glass=0.58))
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.007, c0 - 0.007, z), (a + 0.007, c0 + 0.007, z + 9.4), col))
    for a in (b0, 0.5, b1):
        S.append(box(tile, (a - 0.007, c1 - 0.007, z), (a + 0.007, c1 + 0.007, z + 9.4), col))
    return S + [box(tile, (b0 + 0.05, c0 + 0.016, z + 1.8), (b1 - 0.05, c0 + 0.044, z + 2.4), (176, 124, 78))]


def long_canopy(tile, z):
    """The platform roof of the newest rebuilds: a long thin flat canopy of light grey steel on slim posts, glass walls on a concrete foot, running on from tile to tile (photo Pačejov, nádraží, 2024)"""
    a0, a1 = ends(tile, 0.05)
    col = (176, 182, 184)
    top = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], np.where((np.mod(ctx.a, 1 / 6) < 0.010)[:, None], np.array((150, 156, 158), float), noisy((204, 208, 206), ctx, 4)), np.array(col, float))
    S = [box(tile, (a0, -0.006, z + 10.6), (a1, 0.170, z + 11.9), mat=top, snow=True), box(tile, (a0 + 0.01, 0.014, z), (a1 - 0.01, 0.034, z + 2.8), (186, 184, 178)), box(tile, (a0 + 0.01, 0.022, z + 2.8), (a1 - 0.01, 0.026, z + 10.6), (182, 202, 208), glass=0.60)]
    for a in np.arange(1 / 12, 1.0, 1 / 6):
        if a0 + 0.02 < a < a1 - 0.02:
            S += [box(tile, (a - 0.005, 0.018, z), (a + 0.005, 0.030, z + 10.7), col), box(tile, (a - 0.004, 0.028, z + 9.8), (a + 0.004, 0.150, z + 10.7), col)]
    if tile.end_a0 or tile.end_a1:
        S.append(sign(tile, 0.5, 0.095, 0.172, z + 8.0, z + 10.4, col=(26, 40, 92)))
    else:
        S.append(box(tile, (0.34, 0.046, z + 1.8), (0.66, 0.074, z + 2.4), (150, 110, 74)))
    return S


def white_box(front=(240, 240, 236), sides=None, edge=(206, 204, 198), double=False):
    def model(tile, z):
        """The small white box, the commonest shelter of the Karlovarský kraj: narrow and upright, plastered, a big opening to the track, the thin flat roof leaning a little back and sticking out in front, the blue board over the opening
        (Luhov, Hroznětín zastávka, Nejdek zastávka; atlasdrah.net 11112, 11073, 11095 in the list of the Karlovarský timetable session)"""
        c0, c1 = 0.012, 0.122
        S = []
        for b0, b1 in (((0.28, 0.485), (0.515, 0.72)) if double else ((0.37, 0.63),)):
            if not fits(tile, b0 - 0.02, b1 + 0.02):
                return []
            m, hw = (b0 + b1) / 2, (b1 - b0) / 2 - 0.028

            def wall(ctx, m=m, hw=hw):
                f = ctx.c > c1 - 0.004
                out = np.where((f | (sides is None))[:, None] if sides is not None else np.ones((ctx.z.size, 1), bool), noisy(front, ctx, 6), noisy(sides or front, ctx, 6))
                h, s = ctx.z - z, np.abs(ctx.a - m)
                out = np.where((h < 0.9)[:, None], out - 26, out)
                door = f & (s < hw) & (h < 8.2) & (h > 0.3)
                out = np.where(door[:, None], np.where((h > 5.4)[:, None], np.array((150, 150, 146), float), np.array((196, 196, 190), float)), out)
                return np.where((door & (np.abs(h - 2.6) < 0.45))[:, None], np.array((92, 58, 44), float), out)

            def roof(c):
                return z + 10.8 + 0.8 * np.clip((c - c0) / (c1 - c0), 0, 1.3)
            S += [box(tile, (b0, c0, z), (b1, c1, z + 10.8), mat=wall), Solid(lambda p, b0=b0, b1=b1, roof=roof: sd_profile(p, b0 - 0.016, b1 + 0.016, c0 - 0.010, c1 + 0.030, roof, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((178, 176, 170), ctx, 7), np.array(edge, float)), part=side(tile)),
                  sign(tile, m + (0.0 if double else 0.012), min(hw, 0.072), c1 + 0.003, z + 8.5, z + 10.5)]
        return S
    return model


def cut_corners(tile, z):
    """The white shelter round Cheb: a smooth white box under a thin flat concrete roof that sticks out on all sides, the wide opening with its two upper corners cut off at a slant, the big blue board on two short legs on the roof
    (Pomezí nad Ohří, Stebnice, Salajna; atlasdrah.net 11046 in the same list)"""
    b0, b1, c0, c1 = 0.30, 0.70, 0.016, 0.126
    if not fits(tile, b0 - 0.05, b1 + 0.05):
        return []

    def wall(ctx):
        out = noisy((242, 242, 238), ctx, 6)
        h, s = ctx.z - z, np.abs(ctx.a - 0.5)
        hole = (ctx.c > c1 - 0.004) & (s < 0.095) & (h < 7.4) & (h + (s - 0.095) * 95 < 5.8 + 0.0) | (ctx.c > c1 - 0.004) & (s < 0.076) & (h < 7.4)
        out = np.where(hole[:, None], np.where((np.abs(h - 2.5) < 0.6)[:, None], np.array((44, 40, 40), float), np.array((132, 130, 126), float)), out)
        return np.where(((h < 0.8) & ~hole)[:, None], out - 24, out)
    S = [box(tile, (b0, c0, z), (b1, c1, z + 9.6), mat=wall), Solid(lambda p: sd_box(p, (b0 - 0.042, c0 - 0.018, z + 9.6), (b1 + 0.042, c1 + 0.040, z + 10.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((196, 194, 188), ctx, 7), np.array((222, 220, 214), float)), part=side(tile)),
         sign(tile, 0.5, 0.150, c1 + 0.030, z + 11.8, z + 14.6)]
    return S + [box(tile, (a - 0.004, c1 + 0.028, z + 10.8), (a + 0.004, c1 + 0.034, z + 12.0), (150, 154, 156)) for a in (0.42, 0.58)]


def split_blocks(tile, z):
    """The shelter of split concrete blocks: an open box of rough brown-grey blocks whose joints show, a low roof with a dark brown wave-tile edge, the blue board across it (Kfely, Vodná, Mírová; atlasdrah.net 11021 in the same list)"""
    b0, b1, c0, c1 = 0.35, 0.65, 0.012, 0.118
    if not fits(tile, b0 - 0.03, b1 + 0.03):
        return []

    def rough(ctx):
        out = noisy((176, 142, 96), ctx, 26)
        r = np.floor((ctx.z - z) / 1.0)
        return np.where(((np.mod(ctx.z - z, 1.0) < 0.22) | (np.mod(ctx.a + ctx.c + 0.02 * np.mod(r, 2), 0.040) < 0.005))[:, None], np.array((128, 104, 74), float), out)
    tile_edge = lambda ctx: np.where((np.mod(ctx.a, 0.014) < 0.006)[:, None], np.array((98, 58, 44), float), noisy((132, 80, 60), ctx, 8))
    S = [box(tile, (b0, c0, z), (b1, c0 + 0.014, z + 8.6), mat=rough), box(tile, (b0, c0, z), (b0 + 0.018, c1, z + 8.6), mat=rough), box(tile, (b1 - 0.018, c0, z), (b1, c1, z + 8.6), mat=rough),
         Solid(lambda p: sd_box(p, (b0 - 0.022, c0 - 0.010, z + 8.6), (b1 + 0.022, c1 + 0.028, z + 10.2)), mat=tile_edge, part=side(tile)), sign(tile, 0.5, 0.075, c1 + 0.030, z + 8.0, z + 10.6),
         box(tile, (b0 + 0.04, c0 + 0.020, z + 2.0), (b1 - 0.10, c0 + 0.046, z + 2.6), (112, 62, 48))]
    return S


def braced(frame, fill):
    def model(tile, z):
        """The timber-framed shelter with crossed braces that show on its back wall, filled with light sheet or boards, one roof sloping to the back (Žírovice-Seníky teal, Záhořice grey-blue, Louka u Mariánských Lázní brown; atlasdrah.net
        11028, 11107, 11016 in the same list)"""
        b0, b1, c0, c1 = 0.35, 0.65, 0.014, 0.118
        if not fits(tile, b0 - 0.03, b1 + 0.03):
            return []

        def back(ctx):
            out = noisy(fill, ctx, 6)
            out = np.where((np.mod(ctx.a + ctx.c, 0.015) < 0.004)[:, None], out - 16, out)
            s, h = (ctx.a - 0.5) / 0.15, (ctx.z - z - 1.0) / 7.4
            beam = (np.abs(np.abs(s) - (1 - h)) < 0.13) | (np.abs(h - 0.02) < 0.07) | (np.abs(h - 0.98) < 0.07) | (np.abs(h - 0.50) < 0.05) | (np.abs(s) > 0.92)
            return np.where((beam & (np.abs(ctx.n[:, 0]) < 0.6))[:, None], np.array(frame, float), out)

        def rz(c):
            return z + 9.0 + 1.8 * np.clip((c - c0) / (c1 - c0), 0, 1.25)
        S = [box(tile, (b0, c0, z + 0.6), (b1, c0 + 0.006, z + 9.0), mat=back), Solid(lambda p: sd_profile(p, b0 - 0.020, b1 + 0.020, c0 - 0.014, c1 + 0.026, rz, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((150, 156, 152), ctx, 6), np.array(frame, float)), part=side(tile))]
        for a in (b0, b1):
            S += [box(tile, (a - 0.008, c1 - 0.008, z), (a + 0.008, c1 + 0.008, z + 10.6), frame), box(tile, (a - 0.007, c0 - 0.004, z), (a + 0.007, c0 + 0.010, z + 9.0), frame), box(tile, (a - 0.003, c0, z + 4.4), (a + 0.003, c1, z + 9.0), mat=back)]
        return S + [box(tile, (b0, c1 - 0.004, z + 8.4), (b1, c1 + 0.004, z + 10.4), fill), sign(tile, 0.5, 0.108, c1 + 0.008, z + 8.5, z + 10.5), box(tile, (b0 + 0.03, c0 + 0.014, z + 2.0), (b1 - 0.03, c0 + 0.042, z + 2.6), tuple(int(v * 0.8) for v in frame))]
    return model


def green_passage(tile, z):
    """The glazed stair house of the corridor Planá - Cheb: a long narrow glass box on a cream concrete foot, dark blue-grey posts, a thin roof with a teal-green edge sloping along it, teal handrails, the stairs going down at its end (Dolní
    Žandov, Valy, Lipová, Lázně Kynžvart; atlasdrah.net 11003 in the same list); it runs on from tile to tile"""
    a0, a1 = ends(tile, 0.06)
    c0, c1, post, teal = 0.022, 0.128, (62, 78, 90), (32, 122, 104)
    roof = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], np.where((np.mod(ctx.a, 1 / 8) < 0.010)[:, None], np.array((120, 142, 138), float), noisy((160, 178, 174), ctx, 5)), np.array(teal, float))
    S = [Solid(lambda p: sd_box(p, (a0 - 0.012, c0 - 0.016, z + 10.0), (a1 + 0.012, c1 + 0.020, z + 11.2)), mat=roof, part=side(tile))]
    for c in (c0, c1):
        S += [box(tile, (a0, c - 0.006, z), (a1, c + 0.006, z + 2.4), (232, 222, 192)), box(tile, (a0, c - 0.002, z + 2.4), (a1, c + 0.002, z + 10.0), (176, 204, 204), glass=0.62), box(tile, (a0, c - 0.004, z + 5.0), (a1, c + 0.004, z + 5.5), teal)]
        for a in np.arange(1 / 16, 1.0, 1 / 8):
            if a0 < a < a1:
                S.append(box(tile, (a - 0.005, c - 0.006, z + 2.0), (a + 0.005, c + 0.006, z + 10.1), post))
    for e, a in ((tile.end_a0, a0), (tile.end_a1, a1)):
        if e:
            S += [box(tile, (a - 0.006, c - 0.007, z), (a + 0.006, c + 0.007, z + 10.1), post) for c in (c0, c1)]
    return S + [box(tile, (a0 + 0.02, c0 + 0.010, z), (a1 - 0.02, c1 - 0.010, z + 0.25), (74, 74, 72))]


def timber_brick(tile, z):
    """The shelter of the halt Vlkov-Osová, opened in 2024: a one-slope roof with an edge of red-brown boards on timber posts, a brick-red back wall with a white panel in it, a white box beside it (photo Vlkov - Osová 2025; by day on vlakemjednoduse.cz, looked at only)"""
    b0, b1, c0, c1, T, B = 0.28, 0.64, 0.012, 0.118, (142, 72, 46), (156, 70, 54)
    if not fits(tile, b0, 0.92):
        return []

    def rz(c):
        return z + 9.4 + 1.6 * np.clip(np.asarray(c) / 0.15, 0, 1)

    def back(ctx):
        out = noisy(B, ctx, 8)
        out = np.where((np.mod(ctx.z, 0.8) < 0.22)[:, None], out - 18, out)
        return np.where(((np.abs(ctx.a - 0.52) < 0.055) & (ctx.z - z > 1.0) & (ctx.z - z < 8.4) & (np.abs(ctx.n[:, 1]) > 0.7))[:, None], np.array((232, 232, 226), float), out)

    def roof(ctx):
        edge = np.where((np.mod(ctx.a + ctx.c, 0.018) < 0.005)[:, None], np.array(T, float) - 26, np.array(T, float))
        return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((112, 104, 98), ctx, 6), edge)
    S = [box(tile, (b0, c0, z), (b1, c0 + 0.014, z + 9.4), mat=back), Solid(lambda p: sd_profile(p, b0 - 0.016, b1 + 0.016, c0 - 0.006, c1 + 0.030, rz, 1.7), mat=roof, part=side(tile))]
    S += [box(tile, (a - 0.007, c - 0.006, z), (a + 0.007, c + 0.006, z + 9.8), T) for a in (b0 + 0.004, b1 - 0.004) for c in (c0 + 0.006, c1)] + [box(tile, (b0 + 0.03, c0 + 0.02, z + 2.0), (b0 + 0.15, c0 + 0.045, z + 2.7), (120, 80, 56))]
    return S + [box(tile, (b1 + 0.022, c0, z), (b1 + 0.085, c0 + 0.050, z + 5.4), (228, 230, 230)), sign(tile, 0.84, 0.075, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (120, 126, 132)) for a in (0.79, 0.89)]


def logs(tile, z):
    """The open shelter of dark brown logs under a low roof on the raised platform of Harrachov, a table and benches in it (photo Harrachov (IMG 20220722 185554))"""
    b0, b1, c0, c1, D = 0.24, 0.66, 0.014, 0.124, (92, 64, 48)
    if not fits(tile, b0, 0.92):
        return []

    def rz(c):
        return z + 11.6 - 2.6 * np.abs(np.asarray(c) - 0.068) / 0.080

    def log(ctx):
        out = noisy(D, ctx, 9)
        return np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], out - 22, out)

    def roof(ctx):
        out = noisy((104, 92, 84), ctx, 9)
        out = np.where((np.mod(ctx.c, 0.018) < 0.005)[:, None], out - 16, out)
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((82, 56, 42), float), out)
    S = [box(tile, (b0, c0, z), (b1, c0 + 0.008, z + 4.0), mat=log), box(tile, (b0, c0, z + 7.6), (b1, c0 + 0.008, z + 9.4), mat=log), Solid(lambda p: sd_profile(p, b0 - 0.022, b1 + 0.022, c0 - 0.022, c1 + 0.034, rz, 0.9), mat=roof, part=side(tile))]
    for a in (b0, b1 - 0.010):
        S += [box(tile, (a, c0, z), (a + 0.010, c1 - 0.03, z + 4.0), mat=log)] + [box(tile, (a, c - 0.006, z), (a + 0.010, c + 0.006, z + 9.6), D) for c in (c0 + 0.006, c1)]
    S += [box(tile, (a - 0.006, c1 - 0.006, z), (a + 0.006, c1 + 0.006, z + 9.4), D) for a in (b0 + 0.14, b0 + 0.28)] + [box(tile, (b0 + 0.05, c0 + 0.03, z + 2.0), (b1 - 0.06, c0 + 0.056, z + 2.7), (150, 108, 74))]
    return S + [sign(tile, 0.80, 0.090, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (120, 126, 132)) for a in (0.74, 0.86)]


def concrete_shell(tile, z):
    """The shelter of Spálov: one bent sheet of concrete, the back wall curves into the roof, which rises and reaches out towards the track, the cross wall inside has a big round hole; yellow now, the name on two posts on the roof (photos Spálov (žel. zast. - 1) and (- 2), 2018, apricot then)"""
    b0, b1, Y, F = 0.30, 0.66, (238, 204, 104), (206, 148, 84)
    if not fits(tile, b0, b1):
        return []
    P0 = [(0.020, 0.0), (0.016, 4.2), (0.022, 7.2), (0.044, 8.9), (0.088, 10.3), (0.158, 12.0)]

    def sheet(p):
        y, h, d = p[1], (p[2] / ZW - z) * ZW, None
        for (c0, h0), (c1, h1) in zip(P0, P0[1:]):
            ax, ay, bx, by = c0 * TW, h0 * ZW, c1 * TW, h1 * ZW
            t = np.clip(((y - ax) * (bx - ax) + (h - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)
            e = np.hypot(y - ax - t * (bx - ax), h - ay - t * (by - ay)) - 0.55
            d = e if d is None else np.minimum(d, e)
        return np.maximum(d, np.maximum(b0 * TW - p[0], p[0] - b1 * TW))

    def roofline(c):
        return np.interp(c, [q[0] for q in P0[1:]], [q[1] for q in P0[1:]])

    def cross(p):
        c, h = p[1] / TW, p[2] / ZW - z
        wall = np.maximum(np.maximum((np.abs(p[0] / TW - 0.52) - 0.010) * TW, np.maximum((0.018 - c) * TW, (c - 0.112) * TW)), np.maximum(-h, h - roofline(c)) * ZW * 0.8)
        return np.maximum(wall, 2.0 - np.hypot((c - 0.070) * TW, (h - 5.4) * ZW))

    def paint_(ctx):
        out = noisy(Y, ctx, 6)
        return np.where((ctx.z - z < 2.6)[:, None], noisy(F, ctx, 6), out)
    return [Solid(sheet, mat=paint_, part=side(tile)), Solid(cross, mat=paint_, part=side(tile)), box(tile, (0.34, 0.040, z + 2.0), (0.49, 0.064, z + 2.7), (150, 106, 72)), sign(tile, 0.46, 0.090, 0.120, z + 13.2, z + 16.0)] + [box(tile, (a - 0.004, 0.118, z + 11.0), (a + 0.004, 0.124, z + 13.4), (120, 126, 132)) for a in (0.41, 0.51)]


def wood_slats(tile, z):
    """The shelter of the stop Teplička, opened in 2024: honey-brown upright wooden slats under a thin flat dark roof on wooden posts (atlasdrah.net, October 2024, looked at only)"""
    b0, b1, c0, c1, W = 0.27, 0.63, 0.010, 0.116, (206, 132, 60)
    if not fits(tile, b0, 0.92):
        return []

    def slats(ctx):
        out = noisy(W, ctx, 8)
        return np.where((np.mod(ctx.a + ctx.c, 0.011) < 0.004)[:, None], out - 34, out)
    S = [box(tile, (b0, c0, z), (b1, c0 + 0.007, z + 10.0), mat=slats), box(tile, (b0, c0, z), (b0 + 0.007, c1 - 0.02, z + 10.0), mat=slats), box(tile, (b1 - 0.09, c1 - 0.024, z), (b1, c1 - 0.017, z + 10.0), mat=slats), box(tile, (b1 - 0.007, c0, z), (b1, c1 - 0.018, z + 10.0), mat=slats)]
    S += [box(tile, (b0 - 0.022, c0 - 0.010, z + 10.0), (b1 + 0.022, c1 + 0.022, z + 10.9), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((84, 86, 90), ctx, 5), np.array((176, 108, 50), float)))] + [box(tile, (a - 0.006, c1 - 0.006, z), (a + 0.006, c1 + 0.006, z + 10.0), W) for a in (b0 + 0.006, b0 + 0.13)]
    S += [box(tile, (b0 + 0.07, c0 + 0.02, z + 2.0), (b0 + 0.21, c0 + 0.046, z + 2.7), (70, 66, 64)), box(tile, (b0 + 0.05, c0 + 0.007, z + 5.4), (b0 + 0.11, c0 + 0.010, z + 7.6), (236, 236, 230)), box(tile, (b0 + 0.14, c0 + 0.007, z + 5.4), (b0 + 0.20, c0 + 0.010, z + 7.6), (236, 236, 230))]
    return S + [sign(tile, 0.81, 0.080, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (90, 94, 98)) for a in (0.755, 0.865)]


def blue_wall(tile, z):
    """The shelter of the stop Velký Luh: a wall of strong blue corrugated steel, one roof leaning up and forward from it, no side walls, blue benches and a blue railing (atlasdrah.net, May 2023, looked at only)"""
    b0, b1, B = 0.24, 0.66, (32, 104, 200)
    if not fits(tile, b0, 0.92):
        return []

    def rib(ctx):
        out = noisy(B, ctx, 5)
        return np.where((np.mod(ctx.a, 0.016) < 0.006)[:, None], out - 20, out)

    def rz(c):
        return z + 9.4 + 3.2 * np.clip(np.asarray(c) / 0.14, 0, 1)
    S = [box(tile, (b0, 0.010, z), (b1, 0.018, z + 9.6), mat=rib), Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, 0.000, 0.142, rz, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.4)[:, None], np.array(B, float), noisy((120, 150, 186), ctx, 6)), part=side(tile))]
    S += [Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.016, 0.120, lambda c: rz(c) - 1.0, 1.0), B, side(tile), snow=False) for a in np.linspace(b0 + 0.02, b1 - 0.02, 4)]
    S += [box(tile, (a - 0.045, 0.026, z + 1.9), (a + 0.045, 0.052, z + 2.5), B) for a in (0.33, 0.45, 0.57)]
    return S + [box(tile, (0.70, 0.008, z + h), (0.98, 0.013, z + h + 0.5), B) for h in (1.6, 3.8)] + [box(tile, (a - 0.003, 0.008, z), (a + 0.003, 0.013, z + 4.2), B) for a in (0.70, 0.79, 0.88, 0.97)] + [sign(tile, 0.82, 0.080, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (120, 126, 132)) for a in (0.765, 0.875)]


def dark_hut(tile, z):
    """The closed hut of the line Číčenice - Volary: black-brown horizontal boards, the doorway wider at the foot than at the top, a one-slope roof that rises to the track with a light metal edge, over the door a green-blue board with pale yellow letters (photo Ovesné u Prachatic)"""
    b0, b1, c0, c1, D = 0.33, 0.61, 0.008, 0.108, (82, 62, 52)
    if not fits(tile, b0, b1):
        return []

    def rz(c):
        return z + 8.4 + 2.4 * np.clip(np.asarray(c) / 0.14, 0, 1)

    def wall(ctx):
        out = noisy(D, ctx, 9)
        out = np.where((np.mod(ctx.z, 0.9) < 0.26)[:, None], out - 22, out)
        h = ctx.z - z
        door = (ctx.c > c1 - 0.004) & (np.abs(ctx.a - 0.47) < 0.066 - 0.0042 * h) & (h < 7.2)
        return np.where(door[:, None], np.array((26, 22, 20), float), out)

    def board_(ctx):
        on = (np.abs(ctx.z - z - 8.4) < 0.42) & (np.mod(ctx.a, 0.018) < 0.011) & (np.abs(ctx.a - 0.47) < 0.075)
        return np.where(on[:, None], np.array((240, 232, 168), float), np.array((34, 108, 116), float))
    return [Solid(lambda p: np.maximum(sd_box(p, (b0, c0, z), (b1, c1, z + 12)), (p[2] / ZW - rz(p[1] / TW)) * ZW * 0.8), mat=wall, part=side(tile)), box(tile, (0.38, c1 + 0.001, z + 7.4), (0.56, c1 + 0.005, z + 9.4), mat=board_),
            Solid(lambda p: sd_profile(p, b0 - 0.018, b1 + 0.018, c0 - 0.008, c1 + 0.034, rz, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((186, 190, 190), float), noisy((112, 108, 102), ctx, 8)), part=side(tile))]


def gable_hut(tile, z):
    """The log hut of the Šumava stops: dark brown round-edged boards, a low gable roof with its gable to the track, a wide square opening almost over the whole front, a bench inside, in the gable a white six-cornered direction board (by the words of the Jihočeský list)"""
    b0, b1, c0, c1, D, m_ = 0.36, 0.60, 0.004, 0.120, (108, 74, 54), 0.48
    if not fits(tile, b0, 0.90):
        return []
    H = z + 7.6

    def rise(p):
        return H + 3.6 * np.clip(1 - np.abs(p[0] / TW - m_) / 0.150, 0, 1)

    def wall(ctx):
        out = noisy(D, ctx, 9)
        out = np.where((np.mod(ctx.z, 1.2) < 0.34)[:, None], out - 24, out)
        f, h = ctx.c > c1 - 0.004, ctx.z - z
        out = np.where((f & (np.abs(ctx.a - m_) < 0.088) & (h < 6.4))[:, None], np.array((36, 28, 24), float), out)
        u, v = np.abs(ctx.a - m_) / 0.050, np.abs(ctx.z - H - 1.0) / 0.9
        return np.where((f & (v < 1) & (u + 0.35 * v < 1))[:, None], np.array((236, 236, 228), float), out)
    body = Solid(lambda p: np.maximum(sd_box(p, (b0, c0, z), (b1, c1, z + 14)), (p[2] / ZW - rise(p) + 0.2) * ZW * 0.7), mat=wall, part=side(tile))
    roof = Solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - m_) - 0.150) * TW, np.maximum(-0.006 * TW - p[1], p[1] - 0.146 * TW)), np.maximum(rise(p) - p[2] / ZW, p[2] / ZW - rise(p) - 0.9) * ZW * 0.6), mat=lambda ctx: np.where((ctx.c > 0.144)[:, None], np.array((84, 58, 44), float), noisy((112, 104, 96), ctx, 9)), part=side(tile))
    return [body, roof, sign(tile, 0.80, 0.080, 0.030, z + 6.0, z + 9.0)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (110, 84, 66)) for a in (0.75, 0.85)]


def red_timber(tile, z):
    """The shelter of Veselí nad Lužnicí zastávka: red steel posts, beams of brown glued timber, a one-slope dark roof, a back of clear glass over a low concrete wall (by the words of the Jihočeský list)"""
    a0, a1 = 0.10, 0.90
    if not fits(tile, a0, a1):
        return []
    R, T = (196, 46, 44), (164, 104, 62)

    def rz(c):
        return z + 9.6 + 2.6 * np.clip(np.asarray(c) / 0.15, 0, 1)
    S = [Solid(lambda p: sd_profile(p, a0, a1, 0.0, 0.156, rz, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.4)[:, None], np.array(T, float), noisy((84, 84, 88), ctx, 5)), part=side(tile)), box(tile, (a0 + 0.01, 0.006, z), (a1 - 0.01, 0.018, z + 2.6), (196, 194, 188)), box(tile, (a0 + 0.01, 0.010, z + 2.6), (a1 - 0.01, 0.014, z + 9.4), (190, 208, 212), glass=0.6)]
    for a in np.linspace(a0 + 0.02, a1 - 0.02, 5):
        S += [box(tile, (a - 0.006, 0.012, z), (a + 0.006, 0.024, z + 9.8), R), Solid(lambda p, a=a: sd_profile(p, a - 0.007, a + 0.007, 0.010, 0.140, lambda c: rz(c) - 1.4, 1.3), T, side(tile), snow=False)]
    return S + [box(tile, (a - 0.05, 0.034, z + 1.9), (a + 0.05, 0.058, z + 2.5), (150, 156, 160)) for a in (0.30, 0.50, 0.70)] + [sign(tile, 0.50, 0.090, 0.020, z + 6.4, z + 8.8)]


def dark_box(tile, z):
    """The shelter of the new stop Závišín: a black-grey box of sheet metal under a low gable roof, one half open to the track, the other closed with a pale panel (atlasdrah.net, June 2025, looked at only)"""
    b0, b1, c0, c1, D = 0.26, 0.62, 0.006, 0.122, (56, 60, 68)
    if not fits(tile, b0, 0.92):
        return []

    def rz(c):
        return z + 9.4 + 1.7 * np.clip(1 - np.abs(np.asarray(c) - 0.064) / 0.072, 0, 1)

    def wall(ctx):
        out = noisy(D, ctx, 4)
        out = np.where((np.mod(ctx.a + ctx.c, 0.040) < 0.004)[:, None], out - 14, out)
        f = ctx.c > c1 - 0.004
        out = np.where((f & (ctx.a > 0.47) & (ctx.a < 0.60) & (ctx.z - z < 9.0))[:, None], np.array((198, 200, 200), float), out)
        return np.where((f & (ctx.a < 0.455) & (ctx.a > b0 + 0.012) & (ctx.z - z < 8.8))[:, None], np.where(((np.abs(ctx.z - z - 6.0) < 1.2) & (np.abs(ctx.a - 0.36) < 0.030))[:, None], np.array((226, 226, 220), float), np.array((34, 36, 42), float)), out)
    S = [Solid(lambda p: np.maximum(sd_box(p, (b0, c0, z), (b1, c1, z + 13)), (p[2] / ZW - rz(p[1] / TW)) * ZW * 0.8), mat=wall, part=side(tile)), Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, c0 - 0.010, c1 + 0.014, rz, 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((44, 48, 54), float), noisy((84, 88, 96), ctx, 5)), part=side(tile))]
    return S + [box(tile, (0.29, c1 + 0.002, z + 1.9), (0.44, c1 + 0.014, z + 2.5), (120, 86, 62)), sign(tile, 0.80, 0.080, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (90, 94, 98)) for a in (0.745, 0.855)]


def blue_hut(tile, z):
    """The plain box of strong dark blue steel sheet, wide open to the track, under a one-slope corrugated roof, the blue board beside it on two posts (photo Overview of train station Rácovice near Rácovice, Třebíč District, 2025)"""
    b0, b1, c0, c1, B = 0.27, 0.57, 0.012, 0.112, (34, 74, 138)
    if not fits(tile, b0, 0.92):
        return []

    def rz(c):
        return z + 9.0 + 1.6 * np.clip(np.asarray(c) / 0.15, 0, 1)

    def wall(ctx):
        out = noisy(B, ctx, 5)
        out = np.where((np.mod(ctx.a + ctx.c, 0.016) < 0.005)[:, None], out - 16, out)
        front = (ctx.c > c1 - 0.004) & (np.abs(ctx.a - 0.42) < 0.100) & (ctx.z - z < 8.0)
        return np.where(front[:, None], np.array((26, 38, 62), float), out)

    def roof(ctx):
        out = noisy((74, 98, 134), ctx, 6)
        out = np.where((np.mod(ctx.a, 0.022) < 0.008)[:, None], out - 18, out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((58, 100, 168), float), out)
    return [Solid(lambda p: np.maximum(sd_box(p, (b0, c0, z), (b1, c1, z + 12)), (p[2] / ZW - rz(p[1] / TW)) * ZW * 0.8), mat=wall, part=side(tile)), Solid(lambda p: sd_profile(p, b0 - 0.014, b1 + 0.014, c0 - 0.008, c1 + 0.026, rz, 0.8), mat=roof, part=side(tile)),
            sign(tile, 0.76, 0.090, 0.030, z + 6.0, z + 9.2)] + [box(tile, (a - 0.004, 0.028, z), (a + 0.004, 0.034, z + 6.2), (48, 96, 160)) for a in (0.70, 0.82)]


def steel_hut(paint, windows=False, board=True):
    def model(tile, z):
        """The closed cabin of steel panels pressed into big flat pyramids: one doorway in the front, a one-slope roof rising to the track with a bent front edge; on the line Tábor - Bechyně a big blue name board on it and blue arrows beside the door, elsewhere dark red with a band of windows
        (photo Třebelice, železniční zastávka; atlasdrah.net 11930 and 11859 in the list); beside it the yellow grit bin"""
        m, h, c0, c1 = 0.50, 0.135, 0.016, 0.112
        if not fits(tile, m - h - 0.02, m + h + 0.10):
            return []

        def wall(ctx):
            u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.a, ctx.c)
            zz = ctx.z - z
            fu, fz = np.mod(u, 0.058) / 0.058, np.mod(zz, 3.4) / 3.4
            k = np.where(fz > fu, np.where(fz > 1 - fu, 10, -4), np.where(fz > 1 - fu, 2, -14))
            out = noisy(paint, ctx, 3) + k[:, None]
            f = ctx.c > c1 - 0.004
            if windows:
                out = np.where(((zz > 4.4) & (zz < 7.6) & (np.mod(u, 0.045) > 0.005))[:, None], np.array((150, 166, 170), float), out)
            out = np.where((f & (np.abs(ctx.a - m) < 0.034) & (zz < 7.8))[:, None], np.array((44, 46, 50), float), out)
            if board:
                out = np.where((f & (np.abs(np.abs(ctx.a - m) - 0.085) < 0.034) & (zz > 5.0) & (zz < 6.6))[:, None], np.array((34, 70, 160), float), out)
            return out
        top = tuple(int(v * 0.86) for v in paint)
        S = [box(tile, (m - h, c0, z), (m + h, c1, z + 9.0), mat=wall), Solid(lambda p: sd_profile(p, m - h - 0.016, m + h + 0.016, c0 - 0.008, c1 + 0.024, lambda c: z + 9.0 + 7.0 * (np.asarray(c) - c0), 0.8), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(paint, float) - 30, noisy(top, ctx, 6)), part=side(tile))]
        S.append(box(tile, (m + h + 0.030, 0.050, z), (m + h + 0.080, 0.085, z + 2.4), (232, 192, 44)))
        return S + ([sign(tile, m, 0.095, c1 + 0.014, z + 10.0, z + 12.6)] if board else [])
    return model


def concrete_hood(paint):
    def model(tile, z):
        """The plain concrete hood in one piece: floor, back, a thick roof and side walls that lean forward to the top, a bench inside (Velká Turná, Skály; atlasdrah.net 12055 and 11858 in the list; photo Hoštice u Volyně 8, painted all over)"""
        m, h, H = 0.50, 0.120, 9.0
        if not fits(tile, m - h - 0.02, m + h + 0.02):
            return []

        def shell(p):
            a, c, zz = p[0] / TW - m, p[1] / TW, p[2] / ZW - z
            front = 0.078 + 0.046 * np.clip(zz / H, 0, 1)
            outer = np.maximum(np.maximum((np.abs(a) - h) * TW, np.maximum(0.014 - c, c - front) * TW * 0.9), np.maximum(-zz, zz - H) * ZW)
            inner = np.maximum(np.maximum((np.abs(a) - h + 0.016) * TW, (0.030 - c) * TW), np.maximum(0.5 - zz, zz - H + 1.3) * ZW)
            return np.maximum(outer, -inner)
        S = [Solid(shell, mat=lambda ctx: noisy(paint, ctx, 9) * np.where((np.abs(ctx.a - m) < h - 0.012) & (ctx.c > 0.024) & (ctx.z - z < H - 1.0) & (ctx.z - z > 0.3), 0.62, 1.0)[:, None], part=side(tile), snow=True)]
        return S + [box(tile, (m - h + 0.02, 0.032, z + 1.8), (m + h - 0.02, 0.050, z + 2.3), (124, 92, 66))]
    return model


def stairs(flat=False, half=False, stone=False):
    def shelter(tile, z):
        """The roofed stairs and ramps of the corridor Tábor - Veselí: white-grey concrete foot walls, on them dark blue steel posts with clear glass and a white arched roof (Planá nad Lužnicí, Sezimovo Ústí) or a flat one with a strong blue edge
        (Chotoviny); the piece runs on from tile to tile. half: one half of it, whole on an island (atlasdrah.net 11760, 11759, 11756, looked at only)"""
        a0, a1 = ends(tile, 0.06)
        c0, c1, blue = 0.0 if half else 0.022, 0.108 if half else 0.128, (36, 58, 122)
        mid, w = (0.0, c1 + 0.012) if half else ((c0 + c1) / 2, (c1 - c0) / 2 + 0.014)
        top = z + 10.0
        rz = (lambda c: top + 0.0 * np.asarray(c)) if flat else (lambda c: top + 2.6 * np.sqrt(np.clip(1 - ((np.asarray(c) - mid) / (w * 1.04)) ** 2, 0, 1)))

        def sheet(ctx):
            out = np.where((np.mod(ctx.a, 1 / 8) < 0.010)[:, None], np.array((196, 200, 202), float), noisy((176, 184, 190) if flat else (232, 234, 234), ctx, 5))
            return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array((34, 70, 164) if flat else (214, 218, 220), float), out)
        S = [Solid(lambda p: sd_profile(p, a0 - 0.012, a1 + 0.012, max(0.0, mid - w), mid + w, rz, 1.5 if flat else 0.9), mat=sheet, part=side(tile))]
        for c in ((c1,) if half else (c0, c1)):
            foot = (lambda ctx: np.where(((np.mod(ctx.z, 1.0) < 0.2) | (np.mod(ctx.a + 0.022 * np.floor(ctx.z), 0.044) < 0.005))[:, None], np.array((116, 112, 106), float), noisy((156, 150, 142), ctx, 14))) if stone else (lambda ctx: noisy((222, 220, 212), ctx, 4))
            S += [box(tile, (a0, c - 0.006, z), (a1, c + 0.006, z + (3.6 if stone else 2.8)), mat=foot), box(tile, (a0, c - 0.002, z + 2.8), (a1, c + 0.002, top), (206, 216, 218) if stone else (180, 202, 210), glass=0.40 if stone else 0.62), box(tile, (a0, c - 0.004, top - 0.7), (a1, c + 0.004, top + 0.2), blue)]   # stone: grey blocks under frosted glass (photo Ostrov nad Oslavou, nádraží, 2019)
            for a in np.arange(1 / 12, 1.0, 1 / 6):
                if a0 < a < a1:
                    S.append(box(tile, (a - 0.006, c - 0.006, z + 2.4), (a + 0.006, c + 0.006, top + 0.1), blue))
            for e, a in ((tile.end_a0, a0), (tile.end_a1, a1)):
                if e:
                    S.append(box(tile, (a - 0.006, c - 0.007, z), (a + 0.006, c + 0.007, top + 0.1), blue))
        for e, a in ((tile.end_a0, a0 - 0.010), (tile.end_a1, a1 + 0.010)):                 # the blue sign over the way in
            if e:
                S.append(box(tile, (a - 0.004, max(0.0, mid - 0.034), top - 1.9), (a + 0.004, mid + 0.034, top - 0.2), (30, 92, 176)))
        return S + [box(tile, (a0 + 0.02, c0 + (0 if half else 0.010), z), (a1 - 0.02, c1 - 0.010, z + 0.25), (74, 74, 72))]
    return shelter


def blue_box(tile, z):
    """The box of the Elbe line, all in strong royal blue: a steel frame, blue sheet at the back up to the waist and glass above it, one end closed with finely perforated sheet, the front open, a flat roof with a blue edge and the name board
    standing on it (Oleško, Choratice, Nové Kopisty and sixteen more; atlasdrah.net 13231, 13244, 13234 in the list of the Ústecký timetable session)"""
    b0, b1, c0, c1, blue = 0.34, 0.66, 0.016, 0.122, (34, 82, 186)
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []

    def perforated(ctx):
        out = noisy(blue, ctx, 5)
        return np.where(((np.mod(ctx.c, 0.014) < 0.006) & (np.mod(ctx.z, 0.9) < 0.40))[:, None], out + 44, out)

    def top(ctx):
        return np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((168, 176, 186), ctx, 5), np.array(blue, float))
    S = [box(tile, (b0, c0 - 0.003, z), (b1, c0 + 0.003, z + 3.6), blue), box(tile, (b0, c0 - 0.002, z + 3.6), (b1, c0 + 0.002, z + 9.4), (182, 206, 220), glass=0.55), box(tile, (b0 - 0.003, c0, z), (b0 + 0.003, c1, z + 9.4), mat=perforated),
         box(tile, (b1 - 0.002, c0, z + 3.4), (b1 + 0.002, c1, z + 9.4), (182, 206, 220), glass=0.55), box(tile, (b1 - 0.003, c0, z), (b1 + 0.003, c1, z + 3.4), blue), box(tile, (b0 - 0.014, c0 - 0.012, z + 9.4), (b1 + 0.014, c1 + 0.014, z + 10.5), mat=top),
         box(tile, (b0 + 0.04, c0 + 0.010, z + 2.2), (b1 - 0.05, c0 + 0.038, z + 2.8), (150, 112, 76)), sign(tile, (b0 + b1) / 2, 0.100, c1 + 0.006, z + 10.8, z + 13.4)]
    for a in (b0, (b0 + b1) / 2, b1):
        S.append(box(tile, (a - 0.005, c0 - 0.005, z), (a + 0.005, c0 + 0.005, z + 9.6), blue))
    return S + [box(tile, (a - 0.005, c1 - 0.005, z), (a + 0.005, c1 + 0.005, z + 9.6), blue) for a in (b0, b1)] + [box(tile, ((b0 + b1) / 2 + s * 0.075 - 0.003, c1 + 0.003, z + 10.2), ((b0 + b1) / 2 + s * 0.075 + 0.003, c1 + 0.007, z + 11.0), blue) for s in (-1, 1)]


def leaning_hut(paint):
    def model(tile, z):
        """The hut of line 131: long and low, both end walls leaning outwards, so the front is wider at the top than at the floor, a doorway without a door in the middle and one square opening on each side, a thin flat white-edged roof with the
        name board standing on it (Koštov, Stadice; atlasdrah.net 13457 and 13458 in the same list)"""
        m, h0, h1, c0, c1, H = 0.50, 0.150, 0.195, 0.014, 0.118, 9.2
        if not fits(tile, m - h1 - 0.02, m + h1 + 0.02):
            return []

        def hut_(p):
            a, c, zz = p[0] / TW, p[1] / TW, p[2] / ZW - z
            half = h0 + (h1 - h0) * np.clip(zz / H, 0, 1)
            return np.maximum(np.maximum((np.abs(a - m) - half) * TW * 0.9, np.maximum(c0 - c, c - c1) * TW), np.maximum(-zz, zz - H) * ZW)

        def wall(ctx):
            out = noisy(paint, ctx, 6)
            h, s, f = ctx.z - z, np.abs(ctx.a - m), ctx.c > c1 - 0.004
            out = np.where((h < 0.8)[:, None], out - 30, out)
            out = np.where((f & (s < 0.032) & (h < 7.2))[:, None], np.array((62, 64, 66), float), out)
            return np.where((f & (np.abs(s - 0.095) < 0.030) & (h > 3.2) & (h < 6.8))[:, None], np.array((72, 78, 82), float), out)

        def top(ctx):
            return np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((150, 148, 144), ctx, 7), np.array((240, 240, 236), float))
        return [Solid(hut_, mat=wall, part=side(tile)), box(tile, (m - h1 - 0.012, c0 - 0.008, z + H), (m + h1 + 0.012, c1 + 0.020, z + H + 0.9), mat=top), sign(tile, m, 0.085, c1 + 0.008, z + H + 1.0, z + H + 3.4)]
    return model


def azd_glass(tile, z):
    """The shelter of the line Čížkovice - Obrnice: a light grey steel frame, a flat roof slanting a little, glass, one white panel with a black display (Podsedice; atlasdrah.net 18581 in the same list)"""
    b0, b1, c0, c1, grey = 0.33, 0.67, 0.018, 0.124, (186, 192, 196)
    if not fits(tile, b0 - 0.02, b1 + 0.02):
        return []

    def panel(ctx):
        out = noisy((242, 242, 240), ctx, 3)
        d = (np.abs(ctx.a - 0.60) < 0.040) & (np.abs(ctx.z - z - 6.6) < 1.0)
        return np.where(d[:, None], np.array((34, 36, 40), float), out)

    def roof(c):
        return z + 9.8 + 1.0 * np.clip((np.asarray(c) - c0) / (c1 - c0), 0, 1.2)
    S = [box(tile, (b0, c0 - 0.002, z + 0.8), (0.54, c0 + 0.002, z + 9.2), (188, 208, 214), glass=0.6), box(tile, (0.54, c0 - 0.003, z + 0.4), (b1, c0 + 0.003, z + 9.4), mat=panel), box(tile, (b0 + 0.04, c0 + 0.010, z + 2.2), (0.55, c0 + 0.036, z + 2.8), (150, 112, 76)),
         Solid(lambda p: sd_profile(p, b0 - 0.014, b1 + 0.014, c0 - 0.012, c1 + 0.016, roof, 0.7), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((196, 202, 204), ctx, 4), np.array(grey, float)), part=side(tile))]
    for a in (b0, b1):
        S += [box(tile, (a - 0.002, c0, z + 0.8), (a + 0.002, c1, z + 9.2), (188, 208, 214), glass=0.6)] + [box(tile, (a - 0.004, c - 0.004, z), (a + 0.004, c + 0.004, z + 10.2), grey) for c in (c0, c1)]
    return S


SHELTERS = {"open": None, "blue_box": blue_box, "leaning_blue": leaning_hut((158, 196, 214)), "leaning_yellow": leaning_hut((240, 224, 150)), "azd_glass": azd_glass, "precast_grey": precast("grey"), "precast_light": precast("light"),
            "glass_blue": glazed((66, 160, 216), (206, 224, 232), True), "glass_brown": glazed((70, 76, 86), (222, 166, 134), False),
            "masonry": masonry, "boards": hut("boards"), "sheet": hut("sheet"), "teal": teal_sheet, "blue_edge": blue_edge,
            "steel_blue": lambda t, z: teal_sheet(t, z, (36, 84, 176)), "panel_yellow": panel_hut((238, 220, 156)), "panel_white": panel_hut((212, 214, 210)), "anthracite": anthracite,
            "leaning_sheet": leaning_sheet, "arched_sheet": arched_sheet, "red_tiles": red_tiles, "long_canopy": long_canopy,
            "white_box": white_box(), "yellow_box": white_box(sides=(240, 206, 96), edge=(112, 128, 126)), "double_box": white_box(edge=(150, 74, 56), double=True), "cut_corners": cut_corners, "split_blocks": split_blocks,
            "braced_teal": braced((34, 134, 114), (238, 230, 204)), "braced_blue": braced((104, 126, 146), (238, 230, 204)), "braced_brown": braced((112, 76, 52), (214, 210, 200)), "green_passage": green_passage,
            "stairs_arched": stairs(), "stairs_flat": stairs(flat=True), "stairs_island": stairs(half=True), "stairs_stone": stairs(stone=True), "stairs_stone_island": stairs(half=True, stone=True),
            "glass_grey": glazed((64, 70, 80), (128, 134, 142), True), "sheet_blue": blue_hut, "timber_brick": timber_brick, "dark_box": dark_box, "dark_hut": dark_hut, "gable_hut": gable_hut, "red_timber": red_timber, "wood_slats": wood_slats, "blue_wall": blue_wall, "logs": logs, "concrete_shell": concrete_shell, "railing_blue": None, "railing_blue_glass": glazed((52, 120, 200), (122, 172, 214), True), "steel_hut_grey": steel_hut((192, 196, 196)), "steel_hut_red": steel_hut((142, 54, 46), windows=True, board=False), "concrete_hood": concrete_hood((186, 184, 176)), "concrete_hood_green": concrete_hood((78, 146, 74))}
_ULK = ("blue_box", "leaning_blue", "leaning_yellow", "azd_glass")
_KVK = ("white_box", "yellow_box", "double_box", "cut_corners", "split_blocks", "braced_teal", "braced_blue", "braced_brown")
_ONE = {"leaning_sheet": "low", "arched_sheet": "console", "red_tiles": "ribbed", "long_canopy": "ribbed", "green_passage": "console", "stairs_arched": "console", "stairs_flat": "console", "stairs_island": "ribbed", "stairs_stone": "console", "stairs_stone_island": "ribbed", "glass_grey": "ribbed", "timber_brick": "ribbed", "dark_box": "ribbed", "dark_hut": "low", "gable_hut": "low", "red_timber": "ribbed", "wood_slats": "ribbed", "blue_wall": "ribbed", "logs": "ribbed", "concrete_shell": "low", "railing_blue": "ribbed", "railing_blue_glass": "ribbed", "steel_hut_grey": "low", "steel_hut_red": "low", "concrete_hood": "low", "concrete_hood_green": "low", "leaning_blue": "low", "leaning_yellow": "low", "azd_glass": "white"}          # drawn on one slab only


def stop(kind, shelter):
    def model(tile):
        z = LOW_Z if kind in ("low", "white") else PLAT_Z
        post, lamp = ((170, 174, 178), "led") if kind == "ribbed" else ((158, 160, 158), "cobra")
        if kind == "narrow":                                                      # the shelter stands in the grass behind the slabs, two or three old slabs before it
            S, z = narrow_slab(tile), 0.0
            if SHELTERS[shelter] is not None and fits(tile, 0.30, 0.70):
                S.append(Solid(lambda p: sd_box(p, (0.36, 0.0, -1), (0.64, C_EDGE - 0.135, 0.5)), mat=lambda ctx: noisy((150, 142, 126), ctx, 20), part=side(tile)))
        else:
            S = white_slab(tile) if kind == "white" else slab(tile, kind)
        if kind == "console":
            S += fence(tile, (146, 138, 128), z)
        if shelter in ("railing_blue", "railing_blue_glass"):                     # the line Liberec - Tanvald - Železný Brod: a bright mid-blue tube railing with upright bars (photos Jablonec nad Nisou IMG 9044; Tanvald - stacja kolejowa)
            a0, a1 = ends(tile, 0.04)
            S += fence(tile, (62, 132, 206), z) + [box(tile, (a - 0.002, 0.005, z), (a + 0.002, 0.010, z + 3.9), (62, 132, 206)) for a in np.arange(1 / 42, 1.0, 1 / 21) if a0 < a < a1]
        if shelter not in ("long_canopy", "green_passage", "stairs_arched", "stairs_flat", "stairs_island", "stairs_stone", "stairs_stone_island") and (kind != "narrow" or shelter == "open"):
            S += lamps(tile, post, SODIUM, lamp, at=(0.12,)) if lamp == "cobra" else lamps(tile, post, kind=lamp, at=(0.12,))
        if SHELTERS[shelter] is not None:
            return S + SHELTERS[shelter](tile, z)
        if tile.end_a0 or tile.end_a1:
            S += name_board(tile, a=0.60)
        if kind == "narrow":
            return S
        return S + platform_furniture(tile, (134, 98, 70) if kind != "ribbed" else (96, 100, 104), a=0.36)
    return model


# post and beams, edge, top, underside
BUTTERFLY = {"teal": ((158, 164, 166), (28, 132, 122), (112, 146, 142), (150, 156, 154)), "blue": ((176, 182, 186), (34, 62, 140), (134, 142, 152), (156, 160, 164)),
             "grey": ((92, 96, 102), (84, 88, 94), (142, 146, 148), (150, 152, 152)), "red": ((150, 48, 44), (150, 48, 44), (156, 150, 144), (158, 152, 146))}


def butterfly(kind, look):
    """a long V-shaped roof of ribbed sheet over the ordinary platform, whole on an island, one tile after the other without a seam: the rebuilt main lines of the Plzeň region (Kozolupy
    teal, Pňovany and Křimice blue, Holoubkov and Kařízek grey, Horažďovice předměstí red; photo Klatovy, nádraží, nástupiště (2)); its ends go on as Platform-Ribbed-Open or -Console-Open"""
    post, edge, top, soffit = BUTTERFLY[look]
    roof = v_canopy(post, post, soffit, top, (170, 170, 166), fascia=edge, rise=2.4, z0=13.2)

    def model(tile):
        S = slab(tile, kind) + roof(tile)[1:]                                     # without the canopy's own platform
        return S + benches(tile, (134, 98, 70) if kind != "ribbed" else (96, 100, 104), (70, 74, 78), at=(0.5,), c=0.05)
    model.island = True
    model.rooflights = {}
    return model


_NEW = ("steel_blue", "panel_yellow", "panel_white", "anthracite")
COMBOS = ([("ribbed", s) for s in SHELTERS if s not in ("sheet", "sheet_blue") and s not in _NEW[:3] + _ULK and s not in _ONE and s not in _KVK] + [("console", s) for s in SHELTERS if s != "anthracite" and s not in _ONE and s not in _KVK]
          + [("low", s) for s in ("open", "precast_grey", "precast_light", "masonry", "boards", "sheet", "teal", "glass_blue", "steel_blue", "panel_yellow", "panel_white")]
          + [(k, s) for s, k in _ONE.items()] + [("narrow", s) for s in ("open",) + _KVK] + [("console", s) for s in ("white_box", "cut_corners", "split_blocks")] + [("low", s) for s in ("white_box", "cut_corners", "split_blocks", "braced_brown", "blue_box")] + [("white", "open"), ("ribbed", "blue_box"), ("console", "concrete_hood"), ("ribbed", "concrete_hood"), ("low", "sheet_blue")])
MODELS = {f"reg_{k}_{s}": stop(k, s) for k, s in COMBOS}
MODELS.update({f"reg_{k}_roof_{c}": butterfly(k, c) for k in ("ribbed", "console") for c in BUTTERFLY})

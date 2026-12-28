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


SHELTERS = {"open": None, "precast_grey": precast("grey"), "precast_light": precast("light"),
            "glass_blue": glazed((66, 160, 216), (206, 224, 232), True), "glass_brown": glazed((70, 76, 86), (222, 166, 134), False),
            "masonry": masonry, "boards": hut("boards"), "sheet": hut("sheet"), "teal": teal_sheet, "blue_edge": blue_edge,
            "steel_blue": lambda t, z: teal_sheet(t, z, (36, 84, 176)), "panel_yellow": panel_hut((238, 220, 156)), "panel_white": panel_hut((212, 214, 210)), "anthracite": anthracite,
            "leaning_sheet": leaning_sheet, "arched_sheet": arched_sheet, "red_tiles": red_tiles, "long_canopy": long_canopy}
_ONE = {"leaning_sheet": "low", "arched_sheet": "console", "red_tiles": "ribbed", "long_canopy": "ribbed"}          # drawn on one slab only


def stop(kind, shelter):
    def model(tile):
        z = LOW_Z if kind == "low" else PLAT_Z
        post, lamp = ((170, 174, 178), "led") if kind == "ribbed" else ((158, 160, 158), "cobra")
        S = slab(tile, kind)
        if kind == "console":
            S += fence(tile, (146, 138, 128), z)
        if shelter != "long_canopy":
            S += lamps(tile, post, SODIUM, lamp, at=(0.12,)) if lamp == "cobra" else lamps(tile, post, kind=lamp, at=(0.12,))
        if SHELTERS[shelter] is not None:
            return S + SHELTERS[shelter](tile, z)
        if tile.end_a0 or tile.end_a1:
            S += name_board(tile, a=0.60)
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
COMBOS = ([("ribbed", s) for s in SHELTERS if s not in ("sheet", "teal") + _NEW[:3] and s not in _ONE] + [("console", s) for s in SHELTERS if s != "anthracite" and s not in _ONE]
          + [("low", s) for s in ("open", "precast_grey", "precast_light", "masonry", "boards", "sheet", "teal", "glass_blue", "steel_blue", "panel_yellow", "panel_white")]
          + [(k, s) for s, k in _ONE.items()])
MODELS = {f"reg_{k}_{s}": stop(k, s) for k, s in COMBOS}
MODELS.update({f"reg_{k}_roof_{c}": butterfly(k, c) for k in ("ribbed", "console") for c in BUTTERFLY})

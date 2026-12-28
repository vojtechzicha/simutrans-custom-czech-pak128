"""More station houses of the Ústecký kraj (group StationsULK) on stationkit.py: Chomutov, Roudnice nad Labem, Litoměřice město, Ústí nad Labem západ, Louny, Ústí nad Labem-Střekov, Postoloprty, Obrnice and Prackovice nad Labem. After the list of
the Ústecký timetable session (stations_rail.md, nos. 9, 12, 16, 17, 19, 24, 27, 34, 35; 28 December 2026), photographs on Wikimedia Commons and the albums of atlasdrah.net named per model (looked at only)."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_hkk import corners
from stations_kvk import arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import clipped_roof
from village import flat, m, sheet_metal, tiles

PLACE, GRAVEL = (176, 170, 160), (172, 166, 156)


def mirror(flip):
    """(a, b) of a piece, or of its mirror image"""
    return (lambda a, b: (1 - b, 1 - a)) if flip else (lambda a, b: (a, b))


def strips(xa, xb, ya, yb, col, w=0.018, bands=(), base=None):
    """corner strips and level bands"""
    cs = corners(xa, xb, col, w, ya=ya, yb=yb)

    def f(ctx, out):
        out = cs(ctx, out)
        for z, h in bands:
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - z) < h), col)
        return out if base is None else base(ctx, out)
    return f


def pediment(rot, xc, hw, y, H, rise, wall, edge, t=0.030, over=0.018, window=None):
    """a flat triangular gable over a front, with its edge boards"""
    def tri(p):
        return np.maximum(np.maximum((np.abs(p[0] / TW - xc) - hw) * TW, (np.abs(p[1] / TW - y) - t / 2) * TW), np.maximum(H - 0.6 - p[2] / ZW, p[2] / ZW - H - rise * (1 - np.abs(p[0] / TW - xc) / hw)) * ZW * 0.6)

    def cap(p):
        k = p[2] / ZW - H - rise * (1 - np.abs(p[0] / TW - xc) / (hw + over))
        return np.maximum(np.maximum((np.abs(p[0] / TW - xc) - hw - over) * TW, (np.abs(p[1] / TW - y) - t / 2 - over) * TW), np.maximum(-k, k - 0.7) * ZW * 0.6)

    def mat(ctx):
        out = flat(wall, 4)(ctx)
        if window:
            d = np.hypot((ctx.x - xc) * TW, (ctx.z - H - rise * 0.36) * ZW)
            out = paint(out, (np.abs(ctx.n[:, 1]) > 0.6) & (d < 2.3), window)
        return out
    return [rot.solid(tri, mat=mat), rot.solid(cap, edge, snow=True)]


# ----------------------------------------------------------------- Chomutov
C_WHITE, C_TRIM, C_RED = (232, 228, 226), (250, 250, 248), sheet_metal((190, 44, 66))


def _chomutov_veranda(rot):
    return track_roof(rot, 0.0, 1.0, 0.36, m(4.3), depth=0.155, sheet=(176, 48, 64), post=(84, 58, 48), n=5, drop=0.9)


def chomutov_low(rot, snow, a, b, n):
    return block(rot, snow, a, b, 0.36, 0.68, m(4.9), C_WHITE, C_RED, trim=C_TRIM, glass=(98, 88, 90), floors=((m(1.1), m(3.1)),), n=n, w=0.046, shape="x", rise=m(1.7), over=0.0, nside=0, frame=0.007, socle=(188, 182, 178), socle_z=m(0.6), noise=4, extra=strips(a, b, 0.36, 0.68, C_TRIM, 0.0, ((m(4.5), 0.5),)))


def chomutov_wing(rot, snow):
    """Chomutov (1870s), a one-storey wing: white-grey plaster under a bright raspberry-red sheet roof, along the tracks a veranda with a red roof on dark brown cast iron columns (atlasdrah.net 13100, 1 and 10, September 2022)"""
    return chomutov_low(rot, snow, 0.0, 1.0, 7) + _chomutov_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, GRAVEL)


def chomutov_end(flip):
    def model(rot, snow):
        """Chomutov, an end: a two-storey block with round-arched windows on the ground floor and a raspberry-red hipped roof"""
        X = mirror(flip)
        a, b = X(0.30, 0.96)
        xs = [a + (b - a) * (i + 0.5) / 5 for i in range(5)]

        def low(ctx, out):
            for f in ("S", "N"):
                out = arches(ctx, out, xs, 0.050, m(0.8), m(2.5), (98, 88, 90), C_TRIM, face=f)
            return out
        S = block(rot, snow, a, b, 0.32, 0.74, m(9.0), C_WHITE, C_RED, trim=C_TRIM, glass=(98, 88, 90), floors=((m(5.4), m(7.4)),), xs=xs, w=0.044, shape="hip", rise=m(2.0), ridge=0.45, nside=3, frame=0.008, socle=(188, 182, 178), socle_z=m(0.6), noise=4,
                  extra=strips(a, b, 0.32, 0.74, C_TRIM, 0.016, ((m(4.4), 0.5), (m(8.6), 0.6)), low))
        return S + [chimney(rot, (a + b) / 2, 0.50, m(9.8), m(12.0), (214, 206, 200))] + chomutov_low(rot, snow, *X(0.0, 0.30), 2) + _chomutov_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, GRAVEL)
    return model


def chomutov_middle(rot, snow):
    """Chomutov, the middle: a three-storey block with a flat triangular gable to the square and a raspberry-red hipped roof, the blue board over the round-arched doors"""
    a, b, H = 0.16, 0.84, m(12.4)
    xs = [a + (b - a) * (i + 0.5) / 5 for i in range(5)]

    def low(ctx, out):
        for f in ("S", "N"):
            out = arches(ctx, out, xs, 0.050, 0, m(2.6), (92, 80, 80), C_TRIM, face=f)
        return out
    S = block(rot, snow, a, b, 0.32, 0.74, H, C_WHITE, C_RED, trim=C_TRIM, glass=(98, 88, 90), floors=((m(5.2), m(7.2)), (m(8.9), m(10.5))), xs=xs, w=0.044, shape="hip", rise=m(2.0), ridge=0.45, nside=3, frame=0.008, noise=4,
              extra=strips(a, b, 0.32, 0.74, C_TRIM, 0.016, ((m(4.4), 0.5), (m(8.2), 0.4), (m(12.0), 0.6)), low))
    S += pediment(rot, 0.5, 0.21, 0.742, H, m(1.9), C_WHITE, C_TRIM, window=(120, 108, 108)) + [board(rot, 0.41, 0.59, 0.742, m(3.6), m(4.5)), chimney(rot, 0.30, 0.48, H + m(0.6), H + m(2.8), (214, 206, 200))]
    return S + chomutov_low(rot, snow, 0.0, a, 1) + chomutov_low(rot, snow, b, 1.0, 1) + _chomutov_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, GRAVEL)


# ----------------------------------------------------------------- Roudnice nad Labem
R_PINK, R_WIN, R_GREEN = (226, 154, 132), (92, 98, 104), (28, 78, 66)


def roudnice_block(rot, snow):
    """Roudnice nad Labem (1930s), the block of flats: salmon-pink plaster, four storeys stepped back at one side, open corner loggias with thin railings, a flat roof with a thin edge (photo Roudnice nad Labem nádraží (2024))"""
    S = []
    for a, b, y0, y1, H, n, k in ((0.10, 0.56, 0.30, 0.72, m(11.0), 4, 3), (0.50, 0.94, 0.34, 0.76, m(14.0), 4, 4)):
        def loggia(ctx, out, a=a, b=b, k=k):
            c = (np.abs(ctx.n[:, 0]) > 0.7) & (ctx.y > y1_ - 0.10) | (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.x < a + 0.085)
            for i in range(1, k):
                z = m(0.9 + 3.4 * i)
                out = paint(out, c & (ctx.z > z) & (ctx.z < z + m(2.1)), (132, 84, 72))
                out = paint(out, c & (ctx.z > z) & (ctx.z < z + m(1.0)) & ((np.mod(ctx.x + ctx.y, 0.020) < 0.005) | (np.abs(ctx.z - z - m(0.95)) < 0.25)), (210, 214, 212))
            return out
        y1_ = y1
        S += block(rot, snow, a, b, y0, y1, H, R_PINK, None, trim=(240, 238, 230), glass=R_WIN, floors=[(m(1.2 + 3.4 * i), m(2.8 + 3.4 * i)) for i in range(k)], n=n, w=0.052, nside=3, shape=None, frame=0.006, noise=5, extra=loggia)
        S += [gutter(rot, a - 0.010, b + 0.010, y0 - 0.010, y1 + 0.010, H, m(0.3), (150, 96, 82)), flat_roof(rot, a - 0.01, b + 0.01, y0 - 0.01, y1 + 0.01, H + m(0.3) - 0.2, (146, 142, 138))]
    return S + track_roof(rot, 0.0, 1.0, 0.30, m(4.2), depth=0.13, sheet=(88, 90, 94), post=R_GREEN, n=5, drop=0.4) + apron(rot, 0.5, 0.5, PLACE, (198, 198, 194))


def roudnice_wing(rot, snow):
    """Roudnice nad Labem, a further piece of the hall, without the entrance"""
    return roudnice_hall(rot, snow, False)


def roudnice_hall(rot, snow, entry=True):
    """Roudnice nad Labem, the long low hall: a tall band of windows in narrow dark green steel frames, along the tracks a flat dark roof on green steel posts (atlasdrah.net 13229, 24, April 2024)"""
    y0, y1, H = 0.33, 0.70, m(6.2)

    def w(ctx, out):
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(1.6)) & (ctx.z < m(5.2)) & (np.mod(ctx.x, 0.25) > 0.045)
        out = paint(out, g, (120, 142, 146))
        out = paint(out, g & ((np.mod(ctx.x, 0.050) < 0.007) | (np.mod(ctx.z, m(0.9)) < 0.3)), R_GREEN)
        d = seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.075) & (ctx.z < m(2.8))
        return paint(out, d, (52, 66, 62)) if entry else out
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, R_PINK, None, floors=(), xs=[], shape=None, nside=0, extra=w, noise=5) + [gutter(rot, 0.0, 1.0, y0 - 0.010, y1 + 0.010, H, m(0.3), (150, 96, 82)), flat_roof(rot, -0.02, 1.02, y0 - 0.01, y1 + 0.01, H + m(0.3) - 0.2, (146, 142, 138))]
    if entry:
        S += [rot.solid(box(0.34, 0.66, y1, y1 + 0.09, m(3.0), m(3.4)), (196, 192, 186), snow=True), board(rot, 0.40, 0.60, y1 + 0.082, m(3.4), m(4.4))]
    return S + track_roof(rot, 0.0, 1.0, 0.33, m(4.2), depth=0.15, sheet=(88, 90, 94), post=R_GREEN, n=5, drop=0.4) + apron(rot, 0.5, 0.5, PLACE, (198, 198, 194))


# ----------------------------------------------------------------- Litoměřice město
L_SAND, L_TILE = (228, 200, 130), tiles((172, 92, 68), dark=0.86)


def litomerice_wing(rot, snow, a=0.0, b=1.0, n=6):
    """Litoměřice město (1950s), a two-storey wing: sand-yellow plaster, plain white windows, a red tile roof, to the tracks a low part in ochre (atlasdrah.net 13090, 11, September 2022)"""
    S = block(rot, snow, a, b, 0.42, 0.72, m(7.6), L_SAND, L_TILE, trim=(248, 246, 236), glass=(112, 124, 132), floors=((m(1.4), m(3.0)), (m(4.9), m(6.5))), n=n, w=0.058, shape="x", rise=m(2.1), over=0.0, nside=0, frame=0.008, socle=(190, 172, 132), socle_z=m(0.7), noise=4)
    S += block(rot, snow, a, b, 0.32, 0.42, m(3.9), (214, 172, 96), None, trim=(248, 246, 236), glass=(96, 106, 112), floors=((m(1.2), m(2.8)),), n=n, w=0.050, shape=None, nside=0, frame=0.006, noise=4) + [rot.solid(box(a, b, 0.31, 0.43, m(3.9), m(4.2)), (150, 146, 138), snow=True)]
    return S + (apron(rot, 0.5, 0.5, (178, 172, 164), (170, 128, 106)) if b - a > 0.99 else [])


def litomerice_middle(rot, snow):
    """Litoměřice město, the middle: a projecting block with three wide windows of glass blocks under the blue board, below them a broad flat canopy slab over wide grey steps and glass doors"""
    a, b, y1, H = 0.20, 0.80, 0.80, m(8.6)

    def w(ctx, out):
        f = seen(ctx, "S")
        for x in (0.32, 0.50, 0.68):
            g = f & (np.abs(ctx.x - x) < 0.070) & (ctx.z > m(4.9)) & (ctx.z < m(6.7))
            out = paint(paint(out, g, (216, 224, 220)), g & ((np.mod(ctx.x - x + 0.070, 0.0233) < 0.004) | (np.mod(ctx.z - m(4.9), m(0.6)) < 0.25)), (150, 160, 158))
        d = f & (np.abs(ctx.x - 0.5) < 0.085) & (ctx.z < m(3.2)) & (ctx.z > m(0.9))
        out = paint(paint(out, d, (78, 98, 104)), d & (np.abs(np.mod(ctx.x - 0.415, 0.0425) - 0.0) < 0.005), (232, 236, 232))
        return paint(out, f & (np.abs(ctx.z - m(2.2)) < m(0.3)) & (np.abs(np.abs(ctx.x - 0.5) - 0.17) < 0.045), (112, 124, 132))
    S = litomerice_wing(rot, snow, 0.0, a, 1) + litomerice_wing(rot, snow, b, 1.0, 1)
    S += block(rot, snow, a, b, 0.36, y1, H, L_SAND, None, floors=(), xs=[], shape=None, nside=0, extra=w, noise=4) + [gutter(rot, a - 0.012, b + 0.012, 0.35, y1 + 0.012, H, m(0.35), (240, 220, 164)), flat_roof(rot, a - 0.01, b + 0.01, 0.35, y1 + 0.01, H + m(0.35) - 0.2, (150, 144, 134))]
    S += [rot.solid(box(0.16, 0.84, y1 - 0.01, y1 + 0.105, m(3.7), m(4.2)), (206, 184, 128), snow=True), board(rot, 0.40, 0.60, y1 + 0.002, m(7.0), m(7.9))] + [rot.solid(box(0.28 - 0.02 * i, 0.72 + 0.02 * i, y1, y1 + 0.035 + 0.026 * i, 0, m(0.9 - 0.3 * i)), (156, 156, 154), snow=True) for i in range(3)]
    return S + track_roof(rot, 0.0, 1.0, 0.36, m(4.1), depth=0.10, sheet=(120, 124, 116), post=(34, 78, 58), n=4, drop=0.3) + apron(rot, 0.5, 0.5, (178, 172, 164), (170, 128, 106))


# ----------------------------------------------------------------- Ústí nad Labem západ
Z_PEACH, Z_TRIM = (238, 218, 200), (216, 190, 166)


def zapad_low(rot, snow, a=0.0, b=1.0, n=7):
    """Ústí nad Labem západ, the low side wing under the flat brown canopy on slim dark iron posts (photo Staniční budova Ústí nad Labem západ (prosinec 2026))"""
    S = block(rot, snow, a, b, 0.36, 0.68, m(4.3), Z_PEACH, None, trim=(246, 244, 238), glass=(104, 92, 84), floors=((m(1.1), m(2.8)),), n=n, w=0.050, shape=None, nside=1, frame=0.006, socle=(182, 164, 146), socle_z=m(0.6), noise=4) + [gutter(rot, a, b, 0.35, 0.69, m(4.3), m(0.3), (132, 96, 78)), flat_roof(rot, a - 0.02, b + 0.02, 0.35, 0.69, m(4.6) - 0.2, (142, 128, 118))]
    return S + (_zapad_canopy(rot) + apron(rot, 0.5, 0.5, PLACE, (150, 146, 142)) if b - a > 0.99 else [])


def _zapad_canopy(rot):
    return track_roof(rot, 0.0, 1.0, 0.36, m(4.1), depth=0.155, sheet=(128, 92, 74), post=(58, 58, 62), n=6, drop=0.5) + [rot.solid(box(0.08, 0.92, 0.200, 0.206, m(0.95), m(1.15)), (44, 46, 50))]


def zapad_house(rot, snow):
    """Ústí nad Labem západ (1950s): a plain three-storey house in pale peach-beige with thin beige lines, ten window axes in groups of three, four and three, a flat brown gable roof far out with grey chimneys, the blue board between the upper
    floors (the same photograph)"""
    a, b, H = 0.05, 0.95, m(10.8)
    xs = [0.105, 0.175, 0.245, 0.385, 0.462, 0.538, 0.615, 0.755, 0.825, 0.895]
    S = block(rot, snow, a, b, 0.36, 0.70, H, Z_PEACH, sheet_metal((126, 98, 82)), trim=(248, 246, 240), glass=(108, 104, 104), floors=((m(1.1), m(2.8)), (m(4.9), m(6.5)), (m(8.2), m(9.7))), xs=xs, w=0.040, shape="x", rise=m(1.7), over=0.030, nside=2, frame=0.006, socle=(182, 164, 146), socle_z=m(0.6), noise=4,
              extra=strips(a, b, 0.36, 0.70, Z_TRIM, 0.0, ((m(4.2), 0.3), (m(7.6), 0.3), (m(10.4), 0.4))))
    S += [chimney(rot, x, 0.53, H + m(0.8), H + m(2.6), (168, 164, 158)) for x in (0.16, 0.38, 0.62, 0.84)] + [track_board(rot, 0.40, 0.60, 0.36, m(6.7), m(7.7)), board(rot, 0.41, 0.59, 0.702, m(3.4), m(4.2))]
    return S + zapad_low(rot, snow, 0.0, a, 1) + zapad_low(rot, snow, b, 1.0, 1) + _zapad_canopy(rot) + apron(rot, 0.5, 0.5, PLACE, (150, 146, 142))


# ----------------------------------------------------------------- Louny
N_GREY, N_TRIM, N_ROOF = (212, 210, 208), (240, 238, 234), sheet_metal((124, 88, 76))


def _louny_veranda(rot):
    return track_roof(rot, 0.0, 1.0, 0.37, m(4.2), depth=0.155, sheet=(128, 90, 76), post=(58, 54, 54), n=6, drop=0.8)


def louny_middle(rot, snow):
    """Louny (repaired), a piece of the long two-storey house: light grey plaster with white-grey strips, brown window frames, a brown sheet roof, along the tracks a brown timber veranda on dark cast iron columns (atlasdrah.net 13290, 5 and 29,
    September 2024)"""
    S = block(rot, snow, 0.0, 1.0, 0.37, 0.70, m(7.8), N_GREY, N_ROOF, trim=N_TRIM, glass=(112, 78, 62), floors=((m(1.1), m(2.9)), (m(5.1), m(6.7))), n=7, w=0.044, shape="x", rise=m(1.9), over=0.0, nside=0, frame=0.008, socle=(176, 172, 168), socle_z=m(0.6), noise=4, extra=strips(0, 1, 0.37, 0.70, N_TRIM, 0.0, ((m(4.4), 0.5), (m(7.5), 0.4))))
    return S + [chimney(rot, x, 0.53, m(8.8), m(10.8), (150, 90, 74)) for x in (0.22, 0.72)] + [track_board(rot, 0.41, 0.59, 0.21, m(2.8), m(3.6))] + _louny_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, (188, 182, 172))


def louny_end(flip):
    def model(rot, snow):
        """Louny, an end: the taller block with its hipped brown roof, on its outer side the small one-storey pavilion with a flat gable and a cream board edge"""
        X = mirror(flip)
        a, b = X(0.0, 0.60)
        S = block(rot, snow, a, b, 0.33, 0.73, m(8.8), N_GREY, N_ROOF, trim=N_TRIM, glass=(112, 78, 62), floors=((m(1.1), m(2.9)), (m(5.3), m(7.1))), n=4, w=0.044, shape="hip", rise=m(2.0), ridge=0.4, nside=3, frame=0.008, socle=(176, 172, 168), socle_z=m(0.6), noise=4,
                  extra=strips(a, b, 0.33, 0.73, N_TRIM, 0.018, ((m(4.4), 0.5), (m(8.5), 0.5))))
        S += [chimney(rot, (a + b) / 2, 0.53, m(9.8), m(12.0), (150, 90, 74))]
        c, d = X(0.60, 0.96)
        S += block(rot, snow, c, d, 0.24, 0.66, m(3.7), N_GREY, N_ROOF, trim=N_TRIM, glass=(112, 78, 62), floors=((m(1.1), m(2.7)),), n=3, w=0.050, shape="y", rise=m(1.8), over=0.022, nside=2, frame=0.007, socle=(176, 172, 168), socle_z=m(0.6), noise=4, extra=strips(c, d, 0.24, 0.66, N_TRIM, 0.018))
        S += pediment(rot, (c + d) / 2, (d - c) / 2, 0.236, m(3.7), m(1.8), N_GREY, (234, 222, 190), t=0.010)
        e, f = X(0.0, 0.60)
        return S + track_roof(rot, e, f, 0.33, m(4.2), depth=0.115, sheet=(128, 90, 76), post=(58, 54, 54), n=4, drop=0.7) + apron(rot, 0.5, 0.5, PLACE, (188, 182, 172))
    return model


# ----------------------------------------------------------------- Ústí nad Labem-Střekov
S_YEL, S_PINK, S_WHITE, S_ROOF = (246, 214, 124), (214, 124, 108), (250, 246, 232), sheet_metal((72, 78, 88))


def _strekov(rot, snow, a, b, y0, y1, H, n, floors, **k):
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]

    def fields(ctx, out):
        near = np.abs(out - np.array(S_YEL, float)).max(1) < 8
        z = ctx.z
        on = near & (np.abs(ctx.n[:, 2]) < 0.5) & (((z > m(0.8)) & (z < m(3.7))) | ((z > m(7.9)) & (z < H - m(0.6))))
        out = np.where(on[:, None], flat(S_PINK, 4)(ctx), out)
        c = np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b))
        q = (np.abs(ctx.n[:, 1]) > 0.7) & (c < 0.022) & (np.abs(ctx.n[:, 2]) < 0.5)
        out = paint(out, q & (np.mod(z, m(0.9)) < m(0.62)), (238, 196, 96))
        for zz in (m(3.9), m(7.7), H - m(0.3)):
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(zz - z) < 0.45) & (zz < H), S_WHITE)
        return out
    return block(rot, snow, a, b, y0, y1, H, S_YEL, S_ROOF, trim=S_WHITE, glass=(96, 74, 66), floors=floors, xs=xs, w=0.044, frame=0.008, socle=(186, 172, 150), socle_z=m(0.6), noise=4, extra=fields, **k)


def _strekov_veranda(rot):
    return track_roof(rot, 0.0, 1.0, 0.37, m(4.2), depth=0.155, sheet=(82, 88, 96), post=(92, 70, 58), n=6, drop=0.8)


def strekov_wing(rot, snow):
    """Ústí nad Labem-Střekov (1870s, repaired until 2026), a two-storey wing: warm yellow with salmon-pink fields and white strips under an anthracite sheet roof, a long low veranda along the tracks (photos RD 260405 Stanice Ústí nad
    Labem-Střekov; 20251004 UL-Střekov(trainStation))"""
    return _strekov(rot, snow, 0.0, 1.0, 0.37, 0.70, m(7.6), 7, ((m(1.1), m(2.9)), (m(4.9), m(6.6))), shape="x", rise=m(1.9), over=0.0, nside=0) + _strekov_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, (196, 194, 190))


def strekov_middle(rot, snow):
    """Ústí nad Labem-Střekov, the middle or an end block: three storeys, a flat gable with a carved dark brown board edge, round-arched doors to the street (the same photographs)"""
    a, b, H = 0.18, 0.82, m(10.8)
    S = _strekov(rot, snow, a, b, 0.33, 0.75, H, 4, ((m(4.9), m(6.6)), (m(8.3), m(9.7))), shape="x", rise=m(1.6), over=0.030, nside=3)

    def doors(ctx):
        return arches(ctx, flat(S_PINK, 4)(ctx), (0.36, 0.50, 0.64), 0.066, 0, m(2.4), (92, 64, 52), S_WHITE)
    S += [rot.solid(box(0.28, 0.72, 0.748, 0.756, 0, m(3.7)), mat=doors)] + pediment(rot, 0.5, 0.20, 0.752, H - m(0.2), m(2.2), S_YEL, (92, 62, 50), window=(96, 74, 66)) + pediment(rot, 0.5, 0.20, 0.328, H - m(0.2), m(2.2), S_YEL, (92, 62, 50), window=(96, 74, 66))
    S += _strekov(rot, snow, 0.0, a, 0.37, 0.70, m(7.6), 1, ((m(1.1), m(2.9)), (m(4.9), m(6.6))), shape="x", rise=m(1.9), over=0.0, nside=0) + _strekov(rot, snow, b, 1.0, 0.37, 0.70, m(7.6), 1, ((m(1.1), m(2.9)), (m(4.9), m(6.6))), shape="x", rise=m(1.9), over=0.0, nside=0)
    return S + [track_board(rot, 0.41, 0.59, 0.215, m(2.8), m(3.6))] + _strekov_veranda(rot) + apron(rot, 0.5, 0.5, PLACE, (196, 194, 190))


def strekov_pavilion(rot, snow):
    """Ústí nad Labem-Střekov, the one-storey pavilion at the end: white fields between dark brown timber framing, a flat gable and an anthracite roof (the same photographs)"""
    a, b, y0, y1, H = 0.04, 0.80, 0.28, 0.72, m(4.0)

    def frame(ctx, out):
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - a, ctx.y - y0)
        w = np.where(np.abs(ctx.n[:, 1]) > 0.7, (b - a) / 5, (y1 - y0) / 3)
        u = np.mod(s, w) / w
        v = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(0.6))
        t = (u < 0.07) | (u > 0.93) | (np.abs(ctx.z - m(0.8)) < 0.5) | (np.abs(ctx.z - m(2.3)) < 0.4) | (np.abs(ctx.z - m(3.8)) < 0.6)
        k = np.floor(s / w)
        x = (np.mod(k, 2) == 0) & (ctx.z < m(2.3)) & (np.abs(np.where(np.mod(k, 4) == 0, u, 1 - u) - (ctx.z - m(0.8)) / m(1.5)) < 0.08)
        glass = np.abs(out - np.array((96, 74, 66), float)).max(1) < 14
        return np.where((v & (t | x) & ~glass)[:, None], np.array((84, 54, 42), float), out)
    S = block(rot, snow, a, b, y0, y1, H, (248, 246, 240), S_ROOF, trim=(84, 54, 42), glass=(96, 74, 66), floors=((m(2.4), m(3.6)),), n=5, w=0.044, shape="y", rise=m(2.4), over=0.030, nside=3, frame=0.004, socle=(168, 160, 150), socle_z=m(0.6), noise=3, extra=frame)
    for y in (y0 - 0.028, y1 + 0.028):
        S += pediment(rot, (a + b) / 2, (b - a) / 2 + 0.012, y, H, m(2.4), (112, 76, 58), (84, 54, 42), t=0.006, over=0.010)
    S += [board(rot, 0.33, 0.51, y1 + 0.032, m(3.9), m(4.7))]
    return S + apron(rot, 0.5, 0.5, PLACE, (196, 194, 190))


# ----------------------------------------------------------------- Postoloprty
P_YEL, P_OCH, P_RED = (250, 212, 98), (226, 150, 52), tiles((180, 78, 58), dark=0.86)


def postoloprty_tall(rot, snow):
    """Postoloprty (facade 2018), the three-storey block: bright yellow with ochre-orange corner strips and bands, a flat gable to the tracks and red roofs, before it a long low cream waiting hall (atlasdrah.net 13291, 12, September 2024)"""
    a, b, H = 0.14, 0.70, m(10.4)                                       # seen from the street the lower part joins on the left
    S = block(rot, snow, a, b, 0.36, 0.76, H, P_YEL, P_RED, trim=(252, 246, 224), glass=(96, 84, 78), floors=((m(1.1), m(2.9)), (m(4.9), m(6.6)), (m(8.3), m(9.6))), n=4, w=0.046, shape="y", rise=m(2.4), over=0.026, nside=3, frame=0.008, socle=(176, 132, 84), socle_z=m(0.7), noise=4,
              extra=strips(a, b, 0.36, 0.76, P_OCH, 0.030, ((m(4.0), 0.6), (m(7.6), 0.5))))
    S += block(rot, snow, 0.08, 0.96, 0.17, 0.36, m(3.9), (246, 232, 186), None, trim=(252, 250, 240), glass=(104, 110, 114), floors=((m(1.1), m(2.8)),), n=5, w=0.066, shape=None, nside=1, frame=0.007, socle=(176, 150, 110), socle_z=m(0.6), noise=4) + [rot.solid(box(0.06, 0.98, 0.14, 0.37, m(3.9), m(4.3)), (132, 78, 62), snow=True)]
    S += [track_board(rot, 0.32, 0.52, 0.36, m(6.9), m(7.8)), board(rot, 0.33, 0.51, 0.762, m(3.4), m(4.3))]
    return S + block(rot, snow, 0.0, a, 0.40, 0.72, m(7.4), P_YEL, P_RED, trim=(252, 246, 224), glass=(96, 84, 78), floors=((m(1.1), m(2.9)), (m(5.0), m(6.4))), n=1, w=0.046, shape="x", rise=m(1.9), over=0.0, nside=0, frame=0.008, noise=4, extra=strips(0.0, a, 0.40, 0.72, P_OCH, 0.0, ((m(4.0), 0.6),))) + apron(rot, 0.5, 0.5, PLACE, GRAVEL)


def postoloprty_low(rot, snow):
    """Postoloprty, the lower two-storey part: a second small gable at its far end, along the tracks a veranda on dark red brick-clad pillars (the same album)"""
    S = block(rot, snow, 0.30, 1.0, 0.40, 0.72, m(7.4), P_YEL, P_RED, trim=(252, 246, 224), glass=(96, 84, 78), floors=((m(1.1), m(2.9)), (m(5.0), m(6.4))), n=6, w=0.046, shape="x", rise=m(1.9), over=0.0, nside=0, frame=0.008, socle=(176, 132, 84), socle_z=m(0.7), noise=4, extra=strips(0.30, 1.0, 0.40, 0.72, P_OCH, 0.0, ((m(4.0), 0.6),)))
    S += block(rot, snow, 0.05, 0.34, 0.37, 0.75, m(8.0), P_YEL, P_RED, trim=(252, 246, 224), glass=(96, 84, 78), floors=((m(1.1), m(2.9)), (m(5.2), m(6.8))), n=2, w=0.046, shape="y", rise=m(2.0), over=0.022, nside=2, frame=0.008, socle=(176, 132, 84), socle_z=m(0.7), noise=4, extra=strips(0.05, 0.34, 0.37, 0.75, P_OCH, 0.022, ((m(4.0), 0.6),)))
    S += [chimney(rot, x, 0.56, m(8.6), m(10.6), (214, 206, 196)) for x in (0.56, 0.76, 0.84)] + [rot.solid(box(0.05, 1.0, 0.22, 0.40, m(3.7), m(4.1)), (112, 72, 60), snow=True)]
    return S + [rot.solid(box(x - 0.016, x + 0.016, 0.232, 0.262, 0, m(3.7)), mat=lambda ctx: np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], np.array((122, 58, 48), float), np.array((150, 70, 58), float))) for x in (0.08, 0.22, 0.40, 0.58, 0.76, 0.94)] + apron(rot, 0.5, 0.5, PLACE, GRAVEL)


# ----------------------------------------------------------------- Obrnice, Prackovice
def obrnice(rot, snow):
    """Obrnice: a heavy three-storey junction house in dirty ochre, the middle standing forward under a flat gable whose dark roof reaches far out, the upper windows boarded up; to the tracks two broad dark red bands and a veranda along the
    whole front on light posts (atlasdrah.net 13373, 2, 10 and 18, September 2022)"""
    och, dark = (196, 160, 104), (72, 56, 50)

    def dirt(ctx, out):
        n = np.abs(out - np.array(och, float)).max(1) < 12
        out = np.where((n & seen(ctx, "N") & (((ctx.z > m(4.2)) & (ctx.z < m(6.9))) | ((ctx.z > m(8.0)) & (ctx.z < m(10.4)))))[:, None], flat((138, 66, 58), 9)(ctx), out)
        return np.where((n & (ctx.z < m(1.6)))[:, None], flat((178, 128, 100), 16)(ctx), out)
    kw = dict(trim=(176, 142, 92), glass=dark, frame=0.006, nside=2, noise=13, extra=dirt, socle=(142, 130, 116), socle_z=m(0.7))
    F = ((m(1.0), m(2.8)), (m(4.8), m(6.3)), (m(8.2), m(9.6)))
    S = block(rot, snow, 0.04, 0.96, 0.36, 0.70, m(10.8), och, sheet_metal((88, 80, 76)), floors=F, n=8, w=0.040, shape="x", rise=m(1.3), over=0.030, **kw)
    S += block(rot, snow, 0.31, 0.69, 0.34, 0.76, m(11.2), och, sheet_metal((88, 80, 76)), floors=F, n=3, w=0.042, shape="y", rise=m(2.2), over=0.045, **kw)
    S += [chimney(rot, x, 0.52, m(11.6), m(13.2), (150, 92, 74)) for x in (0.18, 0.82)] + [track_board(rot, 0.41, 0.59, 0.185, m(2.8), m(3.6))]
    return S + track_roof(rot, 0.0, 1.0, 0.35, m(4.1), depth=0.155, sheet=(104, 92, 84), post=(206, 204, 198), n=7, drop=0.9) + apron(rot, 0.5, 0.5, (168, 162, 150), (150, 146, 142))


def prackovice(rot, snow):
    """Prackovice nad Labem: a villa of the 1910s under a big broken gable roof of dark red sheet, the upper floor in grey rough plaster, the ground floor white on a stone foot, beside it a low yellow waiting hall with a hipped red roof
    (atlasdrah.net 13220, 8, April 2024)"""
    a, b, y0, y1, H = 0.06, 0.66, 0.30, 0.74, m(6.4)
    red = tiles((142, 58, 50), dark=0.86)

    def two(ctx, out):
        n = np.abs(out - np.array((238, 236, 230), float)).max(1) < 10
        return np.where((n & (ctx.z > m(3.6)))[:, None], flat((158, 152, 146), 12)(ctx), out)

    def gable(ctx):
        out = flat((158, 152, 146), 12)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        for x, z, w in ((0.29, m(7.4), 0.030), (0.43, m(7.4), 0.030), (0.36, m(10.0), 0.022)):
            out = paint(out, f & (np.abs(ctx.x - x) < w) & (np.abs(ctx.z - z) < m(0.65)), (236, 234, 226))
            out = paint(out, f & (np.abs(ctx.x - x) < w - 0.006) & (np.abs(ctx.z - z) < m(0.5)), (92, 100, 106))
        return out
    S = block(rot, snow, a, b, y0, y1, H, (238, 236, 230), None, trim=(248, 248, 242), glass=(92, 100, 106), floors=((m(1.2), m(2.8)), (m(4.3), m(5.6))), n=4, w=0.050, shape=None, nside=3, frame=0.007, socle=(148, 138, 126), socle_z=m(0.8), noise=5, extra=two)
    S += clipped_roof(rot, snow, a, b, y0, y1, H, m(6.4), gable, red) + [chimney(rot, 0.36, 0.52, H + m(5.2), H + m(7.6), (196, 188, 176)), track_board(rot, 0.27, 0.45, y0, m(3.1), m(4.0))]
    S += block(rot, snow, 0.66, 0.96, 0.32, 0.66, m(3.5), (244, 216, 124), red, trim=(252, 248, 232), glass=(88, 82, 78), floors=((m(1.1), m(2.6)),), n=3, w=0.050, shape="hip", rise=m(1.9), ridge=0.3, over=0.026, nside=3, frame=0.007, socle=(148, 138, 126), socle_z=m(0.6), noise=4)
    return S + apron(rot, 0.5, 0.5, (168, 162, 150), GRAVEL)


MODELS = {"ulk_chomutov_left": chomutov_end(True), "ulk_chomutov_right": chomutov_end(False), "ulk_chomutov_wing": chomutov_wing, "ulk_chomutov_middle": chomutov_middle, "ulk_roudnice_block": roudnice_block, "ulk_roudnice_hall": roudnice_hall, "ulk_roudnice_wing": roudnice_wing,
          "ulk_litomerice_middle": litomerice_middle, "ulk_litomerice_wing": litomerice_wing, "ulk_zapad_house": zapad_house, "ulk_zapad_low": zapad_low, "ulk_louny_left": louny_end(True), "ulk_louny_middle": louny_middle, "ulk_louny_right": louny_end(False),
          "ulk_strekov_middle": strekov_middle, "ulk_strekov_wing": strekov_wing, "ulk_strekov_pavilion": strekov_pavilion, "ulk_postoloprty_tall": postoloprty_tall, "ulk_postoloprty_low": postoloprty_low, "ulk_obrnice": obrnice, "ulk_prackovice": prackovice}

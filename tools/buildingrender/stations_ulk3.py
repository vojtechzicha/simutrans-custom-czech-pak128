"""The other station buildings of the Ústecký kraj (group StationsULK): Březno u Chomutova, Litvínov, Kadaň, Litoměřice horní nádraží, Rumburk, Varnsdorf, Děčín východ, Podbořany and Kryry, Rybniště, Benešov nad Ploučnicí, Hněvice and Hrobce, Břvany, the pavilion of Varnsdorf's bus station; and three houses
of the owner's map from the second Jihočeský list: Sezimovo Ústí, Sepekov (StationsJHC) and Březnice (StationsSTC). After the lists of the timetable sessions (registers/ULK/2026-12-22/stations_rail.md nos. 14, 15, 18, 22, 23, 25, 36; stations_road.md no. 15; JHC/2026-12-28/stations_rail.md no. 38) and the photographs
on Wikimedia Commons named per model; atlasdrah.net was looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_jhc4 import shingles, toothed
from stations_kvk2 import timbered, windows
from stations_lbk2 import arched, rubble, then
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import brick_rows, clipped_roof, end_gables, planks
from stations_ulk2 import strips
from stations_vys import _Turned
from stations_vys3 import cross_gable, post
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (174, 170, 160), (180, 176, 168), (84, 92, 100)
KW = dict(glass=PANE, frame=0.007, noise=4)
TWO = ((m(1.1), m(2.8)), (m(4.5), m(6.1)))


def round_window(axis, c, z, r, col=PANE, rim=None):
    def f(ctx, out):
        u, n = (ctx.x, ctx.n[:, 1]) if axis == "x" else (ctx.y, ctx.n[:, 0])
        d = np.hypot((u - c) * TW, (ctx.z - z) * ZW)
        on = np.abs(n) > 0.7
        if rim:
            out = paint(out, on & (d < r + 1.0), rim)
        return paint(out, on & (d < r), col)
    return f


# ------------------------------------------------------ on the owner's map
def brezno(rot, snow):
    """Březno u Chomutova: grey-beige, two storeys between two end blocks that turn their gables with a round window to the track, before it a veranda under a red-brown sheet roof between two pavilions of round arches (photos Březno u Chomutova nádraží; Březno u Chomutova nádraží 1)"""
    W, T, R, y0, y1, H = (208, 200, 182), (228, 222, 206), sheet_metal((124, 66, 58)), 0.42, 0.78, m(7.2)
    kw = dict(trim=T, socle=(158, 150, 138), socle_z=m(0.6), shape=None, floors=TWO, **KW)
    S = block(rot, snow, 0.10, 0.90, y0 + 0.02, y1 - 0.02, H, W, None, xs=tuple(0.29 + 0.0525 * i for i in range(9)), w=0.030, nside=3, extra=strips(0.10, 0.90, y0 + 0.02, y1 - 0.02, T, 0.0, ((m(3.9), 0.6),)), **kw) + end_gables(rot, snow, 0.10, 0.90, y0 + 0.02, y1 - 0.02, H, m(1.9), W, R, 0.020)
    for a, b in ((0.06, 0.25), (0.75, 0.94)):
        c = (a + b) / 2
        S += block(rot, snow, a, b, y0, y1, H + m(0.3), W, None, xs=(c - 0.035, c + 0.035), w=0.030, nside=3, extra=strips(a, b, y0, y1, T, 0.010, ((m(3.9), 0.6),)), **kw) + cross_gable(rot, snow, a, b, y0, y1, H + m(0.3), m(2.0), lambda ctx, c=c: round_window("x", c, H + m(1.0), 1.5, rim=T)(ctx, flat(W, 4)(ctx)), R, 0.026)
    for a, b in ((0.01, 0.10), (0.90, 0.99)):
        c = (a + b) / 2
        S += [rot.solid(box(a, b, y0 - 0.15, y0 + 0.24, 0, m(4.1)), mat=lambda ctx, c=c: arched((c,), ((0, m(2.2)),), 0.046, T, y0 - 0.13, y0 + 0.22, 3)(ctx, windows((c,), 0.046, m(0.8), m(2.2), T, ys=row(3, y0 - 0.13, y0 + 0.22))(ctx, flat(W, 5)(ctx)))), rot.solid(box(a - 0.008, b + 0.008, y0 - 0.16, y0 + 0.25, m(4.1), m(4.5)), (150, 78, 66), snow=True)]
    S += track_roof(rot, 0.10, 0.90, y0, m(4.2), depth=0.15, sheet=(142, 72, 62), post=(120, 74, 64), n=7, drop=0.6)
    return S + [chimney(rot, x, 0.60, H + m(1.3), H + m(2.8), (186, 178, 166)) for x in (0.34, 0.45, 0.56, 0.67)] + [track_board(rot, 0.41, 0.59, y0 - 0.154, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sezimovo(rot, snow):
    """Sezimovo Ústí, the flat ochre-beige block of the 1970s: a one-storey hall with big windows under a broad plain edge, a two-storey part behind it, a tall square chimney, blue railings along the ramp (atlasdrah.net, August 2020, looked at only)"""
    W, T, y0, y1, H = (206, 178, 132), (246, 246, 242), 0.30, 0.74, m(3.7)

    def hall(ctx):
        out = windows((0.12, 0.23, 0.34), 0.082, m(0.9), m(2.8), T, ys=(0.38, 0.50, 0.62))(ctx, flat(W, 5)(ctx))
        d = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.47) < 0.050) & (ctx.z < m(2.8))
        return paint(paint(out, d, T), d & (np.mod(ctx.x - 0.42, 0.033) > 0.006), PANE)
    S = [rot.solid(box(0.05, 0.56, y0, y1, 0, H), mat=hall), rot.solid(box(0.03, 0.58, y0 - 0.02, y1 + 0.02, H, H + m(1.0)), mat=flat(W, 4), snow=True), flat_roof(rot, 0.03, 0.58, y0 - 0.02, y1 + 0.02, H + m(1.0) - 0.4, (142, 138, 130))]
    S += block(rot, snow, 0.56, 0.95, y0 + 0.03, y1 - 0.02, m(7.0), W, None, trim=T, floors=((m(1.0), m(2.6)), (m(4.2), m(5.8))), n=4, w=0.062, nside=2, shape=None, socle=(166, 146, 112), socle_z=m(0.5), **KW) + [gutter(rot, 0.55, 0.96, y0 + 0.02, y1 - 0.01, m(6.9), m(0.45), (186, 160, 118)), flat_roof(rot, 0.55, 0.96, y0 + 0.02, y1 - 0.01, m(7.35) - 0.6, (142, 138, 130))]
    B_ = (52, 96, 176)
    S += [rot.solid(box(0.30, 0.54, y1 + 0.03, y1 + 0.12, 0, m(0.45)), (186, 182, 172), snow=True)] + [rot.solid(box(0.30, 0.54, y, y + 0.004, z, z + 0.45), B_) for y in (y1 + 0.03, y1 + 0.118) for z in (m(0.9), m(1.35))] + [rot.solid(box(x - 0.003, x + 0.003, y1 + 0.118, y1 + 0.122, 0, m(1.4)), B_) for x in np.linspace(0.30, 0.54, 6)]
    return S + [chimney(rot, 0.62, 0.50, m(7.0), m(9.4), (150, 96, 74), 0.022), track_board(rot, 0.18, 0.40, y0 - 0.024, H + m(0.05), H + m(0.95)), rot.solid(box(0.08, 0.30, y1 + 0.02, y1 + 0.028, H + m(0.05), H + m(0.95)), (34, 70, 162))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def breznice(rot, snow):
    """Březnice, the flat modern station: two storeys, grey-beige, over the ground floor a long slab like a balcony on pillars, a strip of red brick at the end, narrow tall windows in the end wall (atlasdrah.net, June 2025, looked at only)"""
    W, SL, BR, y0, y1, H = (210, 202, 182), (190, 182, 164), (150, 84, 66), 0.40, 0.76, m(7.2)

    def w(ctx):
        out = flat(W, 5)(ctx)
        out = windows(row(9, 0.06, 0.94), 0.066, m(4.6), m(6.2), (246, 246, 240))(ctx, out)
        out = windows(row(7, 0.06, 0.94), 0.090, m(0.8), m(2.9), (150, 112, 84))(ctx, out)
        s = np.abs(ctx.n[:, 0]) > 0.7
        out = paint(out, s & ((np.abs(ctx.y - 0.54) < 0.010) | (np.abs(ctx.y - 0.62) < 0.010)) & (ctx.z > m(1.5)) & (ctx.z < m(5.6)), PANE)
        e = (np.abs(ctx.n[:, 1]) > 0.7) & ((ctx.x < 0.06) | (ctx.x > 0.94))
        return np.where(e[:, None], brick_rows(BR)(ctx, flat(BR, 8)(ctx)), out)
    S = [rot.solid(box(0.03, 0.97, y0, y1, 0, H), mat=w), gutter(rot, 0.02, 0.98, y0 - 0.012, y1 + 0.012, H, m(0.45), SL), flat_roof(rot, 0.02, 0.98, y0 - 0.012, y1 + 0.012, H + m(0.45) - 0.6, (140, 136, 128))]
    S += [rot.solid(box(0.0, 1.0, y0 - 0.14, y0, m(3.5), m(4.1)), SL, snow=True)] + [rot.solid(box(x - 0.011, x + 0.011, y0 - 0.13, y0 - 0.108, 0, m(3.5)), (196, 178, 140)) for x in np.linspace(0.03, 0.97, 7)]
    return S + [track_board(rot, 0.42, 0.60, y0 - 0.144, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sepekov(rot, snow):
    """Sepekov, repaired: one storey, pale grey, two parts with their gables to the track and dark red roof edges, between them a lower part with an open waiting place, dark grey roofs (atlasdrah.net, June 2025, looked at only)"""
    W, RD, R, y0, y1 = (222, 222, 218), (142, 38, 46), tiles((70, 74, 80), dark=0.86), 0.34, 0.74
    kw = dict(trim=(128, 52, 50), socle=(140, 140, 140), socle_z=m(0.6), shape=None, **KW)
    S = [rot.solid(box(0.36, 0.72, y0 + 0.10, y1 - 0.04, 0, m(3.3)), mat=lambda ctx: windows((0.42, 0.47, 0.52), 0.032, m(2.0), m(2.8), (128, 52, 50))(ctx, paint(flat(W, 4)(ctx), (ctx.n[:, 1] < -0.7) & (np.abs(ctx.x - 0.64) < 0.050) & (ctx.z < m(2.6)), (70, 72, 76)))), rot.solid(gable_roof(0.34, 0.74, y0 + 0.02, y1, m(3.2), m(5.0), 1.4, "x"), mat=season_snow(R, snow, 0.5))]
    for a, b, d in ((0.08, 0.38, 0.0), (0.70, 0.94, 0.02)):
        c = (a + b) / 2
        S += block(rot, snow, a, b, y0 + d, y1 - d, m(3.9), W, None, floors=((m(1.1), m(2.5)),), n=2, w=0.044, nside=3, **kw) + cross_gable(rot, snow, a, b, y0 + d, y1 - d, m(3.9), m(2.8), lambda ctx, c=c: windows((c - 0.012, c + 0.012), 0.016, m(4.9), m(5.6), (150, 148, 144))(ctx, flat(W, 4)(ctx)), R, 0.034)
        S += [rot.solid(gable_roof(a - 0.036, b + 0.036, y0 + d - 0.040, y0 + d - 0.030, m(3.9) - m(2.8) * 0.034 / ((b - a) / 2) - 0.6, m(6.7) + 0.7, 2.4, "y"), RD)]
    S += [rot.solid(box(0.56, 0.72, y0 + 0.02, y0 + 0.03, m(2.7), m(3.2)), RD)]
    return S + clock_board(rot, 0.23, y0 - 0.004, m(3.3), m(4.1)) + apron(rot, 0.5, 0.5, STREET, TRACK)


def clock_board(rot, c, y, z0, z1):
    """the blue name board with a small blue clock under it"""
    return [track_board(rot, c - 0.080, c + 0.080, y, z0, z1), rot.solid(box(c - 0.022, c + 0.022, y - 0.006, y, z0 - m(0.75), z0 - m(0.08)), mat=lambda ctx: paint(np.tile(np.array((34, 70, 162), float), (ctx.z.size, 1)), np.hypot((ctx.x - c) * TW, (ctx.z - z0 + m(0.42)) * ZW) < 1.1, (246, 246, 246)))]


# -------------------------------------------------------- Litvínov, Kadaň
def litvinov(rot, snow):
    """Litvínov, rebuilt in 2022: a compact two-storey house of smooth white panels with thin black lines, few tall dark windows set irregularly, a dark anthracite sheet roof, on the ground floor at the corner a glazed waiting room in black frames, a black clock on the gable (atlasdrah.net, September 2022, looked at only)"""
    W, D, R, a, b, y0, y1, H = (244, 242, 234), (44, 46, 50), sheet_metal((62, 66, 74)), 0.18, 0.82, 0.36, 0.72, m(7.0)

    def w(ctx):
        out = flat(W, 3)(ctx)
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where((s & ((np.mod(u, 0.052) < 0.0035) | (np.mod(ctx.z, m(1.75)) < 0.25)))[:, None], out - 20, out)
        x = np.abs(ctx.n[:, 1]) > 0.7
        for c, z0, z1 in ((0.30, 4.4, 6.0), (0.42, 4.4, 6.0), (0.51, 4.4, 6.0), (0.66, 4.4, 6.0), (0.26, 1.3, 2.9), (0.35, 1.3, 2.9)):
            out = paint(out, x & (np.abs(ctx.x - c) < 0.016) & (ctx.z > m(z0)) & (ctx.z < m(z1)), (66, 74, 82))
        for c, z0, z1 in ((0.46, 4.4, 6.0), (0.60, 4.4, 6.0), (0.62, 1.2, 2.8)):
            out = paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.y - c) < 0.018) & (ctx.z > m(z0)) & (ctx.z < m(z1)), (66, 74, 82))
        g = ((x & (ctx.x > 0.44)) | ((ctx.n[:, 0] > 0.7) & (ctx.y < 0.52))) & (ctx.z < m(3.3)) & (ctx.n[:, 1] < 0.5)
        out = paint(out, g, D)
        out = paint(out, g & (np.mod(u, 0.046) > 0.008) & (ctx.z > m(0.25)) & (ctx.z < m(2.9)), (106, 128, 142))
        return paint(out, x & (np.abs(np.abs(ctx.x - 0.62 - (ctx.z - m(1.4)) * 0.004)) < 0.003) & (ctx.z > m(0.6)) & (ctx.z < m(2.2)) & (ctx.n[:, 1] > 0), D)
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=w), rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + m(1.5), "x"), mat=lambda ctx: round_window("y", 0.54, H + m(0.45), 1.9, (246, 246, 246), D)(ctx, flat(W, 3)(ctx))), rot.solid(gable_roof(a - 0.008, b + 0.008, y0 - 0.010, y1 + 0.010, H - 0.2, H + m(1.9), 1.5, "x"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, x, 0.54, H + m(1.0), H + m(2.4), (74, 78, 84)) for x in (0.40, 0.62)] + [track_board(rot, 0.62, 0.80, y0 - 0.004, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, (208, 202, 190))


def kadan_box(rot, snow):
    """Kadaň, the new station: a long box of white-grey metal cassettes on square white pillars with one band of windows, on its roof the free-standing dark letters KADAŇ, the ground floor behind the pillars ochre-yellow (atlasdrah.net, May 2023, looked at only)"""
    W, OC, y0, y1, z0, z1 = (232, 234, 234), (222, 162, 66), 0.32, 0.72, m(3.5), m(7.6)

    def box_(ctx):
        out = flat(W, 3)(ctx)
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where((s & ((np.mod(u, 0.040) < 0.004) | (np.mod(ctx.z - z0, m(0.68)) < 0.25)))[:, None], out - 22, out)
        g = s & (np.abs(ctx.z - m(5.6)) < m(0.85)) & (np.abs(ctx.x - 0.5) < 0.42)
        return paint(paint(out, g & (np.abs(ctx.n[:, 1]) > 0.7), (190, 196, 198)), g & (np.abs(ctx.n[:, 1]) > 0.7) & (np.mod(ctx.x, 0.056) > 0.006) & (np.abs(ctx.z - m(5.6)) < m(0.7)), (96, 116, 132))
    S = [rot.solid(box(0.02, 0.98, y0, y1, z0, z1), mat=box_), flat_roof(rot, 0.02, 0.98, y0, y1, z1 - 0.3, (176, 176, 172)), rot.solid(box(0.06, 0.94, y0 + 0.12, y1 - 0.06, 0, z0), mat=lambda ctx: windows((0.18, 0.34, 0.66, 0.82), 0.090, m(0.5), m(2.7), (90, 94, 98))(ctx, flat(OC, 5)(ctx)))]
    S += [rot.solid(box(x - 0.016, x + 0.016, y, y + 0.032, 0, z0), (242, 242, 238)) for x in np.linspace(0.05, 0.95, 6) for y in (y0 + 0.01, y1 - 0.042)]
    return S + [letters(rot, 0.26, 0.74, y, z1 + 0.2, z1 + m(1.5), (52, 56, 62), pitch=0.098, duty=0.62) for y in (y0 + 0.03,)] + apron(rot, 0.5, 0.5, STREET, (208, 202, 190))


def kadan_hall(rot, snow):
    """Kadaň, the low flat part beside the box: ochre-yellow plaster, a dark roof edge, a glazed waiting hall (the same pictures)"""
    OC, y0, y1, H = (222, 162, 66), 0.36, 0.70, m(3.6)

    def w(ctx):
        out = flat(OC, 5)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.30) < 0.20) & (ctx.z > m(0.3)) & (ctx.z < m(3.1))
        out = paint(paint(out, g, (72, 76, 82)), g & (np.mod(ctx.x, 0.058) > 0.007), (112, 134, 146))
        return windows((0.64, 0.80), 0.070, m(1.1), m(2.6), (90, 94, 98))(ctx, out)
    return [rot.solid(box(0.0, 0.92, y0, y1, 0, H), mat=w), rot.solid(box(0.0, 0.95, y0 - 0.05, y1 + 0.03, H, H + m(0.5)), (74, 78, 84), snow=True), flat_roof(rot, 0.0, 0.95, y0 - 0.05, y1 + 0.03, H + m(0.5) - 0.4, (136, 136, 132)), track_board(rot, 0.56, 0.74, y0 - 0.054, H - 0.4, H + m(0.6))] + apron(rot, 0.5, 0.5, STREET, (208, 202, 190))


# ------------------------------------------------ Litoměřice horní nádraží
LH_Y, LH_T, LH_P, LH_G, LH_R = (244, 208, 96), (232, 230, 222), (222, 140, 116), (40, 142, 130), (94, 98, 104)


def _lh(a, b):
    return strips(a, b, 0.42, 0.76, LH_T, 0.016, ((m(3.8), 0.7),))


def litomerice_end(rot, snow):
    """Litoměřice horní nádraží, the high end: warm yellow with white-grey strips and salmon-pink arches over the windows, three storeys, a clipped gable on carved brackets to the track, a dark grey roof, the veranda with teal posts and edge, a gabled pavilion at the outer side (atlasdrah.net, April 2024, looked at only)"""
    R, y0, y1, H = sheet_metal(LH_R), 0.42, 0.76, m(9.8)
    fl = ((m(1.1), m(2.6)), (m(4.5), m(5.9)), (m(7.6), m(8.9)))
    a, b = 0.34, 0.80
    xs = row(3, a, b)
    S = block(rot, snow, a, b, y0, y1, H, LH_Y, None, trim=LH_T, floors=fl, xs=xs, w=0.050, nside=3, shape=None, socle=(158, 150, 138), socle_z=m(0.6), extra=then(arched(xs, ((0, m(5.9)), (0, m(8.9))), 0.050, LH_P, y0, y1, 3), _lh(a, b)), **KW)
    S += clipped_roof(rot, snow, a, b, y0, y1, H, m(2.6), lambda ctx: round_window("x", (a + b) / 2, H + m(0.9), 1.6, rim=LH_T)(ctx, flat(LH_Y, 4)(ctx)), R, over=0.044, at=0.6, depth=0.07, t=1.4)
    S += block(rot, snow, 0.80, 1.0, y0 + 0.02, y1 - 0.02, m(6.8), LH_Y, None, trim=LH_T, floors=((m(1.1), m(2.6)), (m(4.5), m(5.7))), n=2, w=0.044, nside=0, shape=None, **KW) + [rot.solid(gable_roof(0.80, 1.0, y0 - 0.01, y1 + 0.01, m(6.6), m(8.8), 1.4, "x"), mat=season_snow(R, snow, 0.5))]
    c = 0.17
    S += block(rot, snow, 0.05, 0.30, y0 - 0.12, y1 - 0.08, m(4.0), LH_Y, None, trim=LH_T, floors=((m(1.1), m(2.5)),), n=1, w=0.070, nside=3, shape=None, socle=(158, 150, 138), socle_z=m(0.6), extra=then(arched((c,), ((0, m(2.5)),), 0.070, LH_P), strips(0.05, 0.30, y0 - 0.12, y1 - 0.08, LH_T, 0.016)), **KW) + cross_gable(rot, snow, 0.05, 0.30, y0 - 0.12, y1 - 0.08, m(4.0), m(2.0), flat(LH_Y, 4), R, 0.030)
    S += track_roof(rot, 0.30, 1.0, y0, m(3.9), depth=0.15, sheet=LH_G, post=LH_G, n=5, drop=0.7)
    return S + [chimney(rot, 0.57, 0.60, H + m(1.8), H + m(3.4), (184, 96, 72))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def litomerice_middle(rot, snow):
    """Litoměřice horní nádraží, the two-storey middle with a small gable (the same picture)"""
    R, y0, y1, H = sheet_metal(LH_R), 0.44, 0.74, m(6.8)
    xs = row(6, 0.0, 1.0)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, LH_Y, None, trim=LH_T, floors=((m(1.1), m(2.6)), (m(4.5), m(5.7))), xs=xs, w=0.050, nside=0, shape=None, socle=(158, 150, 138), socle_z=m(0.6), extra=then(arched(xs, ((0, m(5.7)),), 0.050, LH_P), strips(0.0, 1.0, y0, y1, LH_T, 0.0, ((m(3.8), 0.7),))), **KW) + [rot.solid(gable_roof(0.0, 1.0, y0 - 0.03, y1 + 0.03, m(6.6), m(8.8), 1.4, "x"), mat=season_snow(R, snow, 0.5))]
    S += cross_gable(rot, snow, 0.40, 0.60, y0 - 0.008, y1 + 0.008, H, m(1.8), lambda ctx: round_window("x", 0.5, H + m(0.7), 1.5, rim=LH_T)(ctx, flat(LH_Y, 4)(ctx)), R, 0.024)
    return S + track_roof(rot, 0.0, 1.0, 0.42, m(3.9), depth=0.15, sheet=LH_G, post=LH_G, n=6, drop=0.7) + [rot.solid(box(0.0, 1.0, 0.42, 0.445, m(3.5), m(4.0)), LH_G)] + [chimney(rot, x, 0.60, H + m(1.4), H + m(3.0), (184, 96, 72)) for x in (0.22, 0.78)] + [track_board(rot, 0.41, 0.59, 0.266, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------------ Rumburk
RU_Y, RU_T, RU_F = (246, 222, 128), (226, 196, 98), (222, 176, 132)


def _ru(a, b, y0, y1, H):
    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        out = strips(a, b, y0, y1, RU_T, 0.012, ((m(3.9), 0.7), (m(4.3), 0.4), (H - m(0.35), 0.8)))(ctx, out)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, s & (ctx.z > H - m(0.8)) & (ctx.z < H - m(0.45)) & (np.mod(u, 0.020) < 0.009), RU_T)
    return f


RU = dict(trim=(250, 248, 236), socle=RU_F, socle_z=m(0.9), shape=None, **KW)


def _ru_gable(rot, snow, a, b, y0, y1, H, rise, extra=None):
    """the flat gable with its toothed edge, a wall that stands before the roof"""
    c, hw = (a + b) / 2, (b - a) / 2

    def top(x):
        s = np.abs(x - c) / hw
        return H + np.where(s < 0.16, rise + m(0.5), rise * np.clip(1 - (s - 0.16) / 0.84, 0, 1) + m(0.3))

    def wall(p):
        thin = np.minimum(np.abs(p[1] / TW - y0 - 0.008), np.abs(p[1] / TW - y1 + 0.008)) - 0.020      # a wall at each front, the low dark roof between them
        return np.maximum(np.maximum(np.maximum((a * TW - p[0]), p[0] - b * TW), thin * TW), np.maximum(H - 0.4 - p[2] / ZW, p[2] / ZW - top(p[0] / TW)) * ZW * 0.7)

    def mat(ctx):
        out = flat(RU_Y, 4)(ctx)
        out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > top(ctx.x) - m(0.35)), RU_T)
        out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > top(ctx.x) - m(0.75)) & (ctx.z < top(ctx.x) - m(0.4)) & (np.mod(ctx.x, 0.024) < 0.011), RU_T)
        return out if extra is None else extra(ctx, out)
    return [rot.solid(wall, mat=mat, snow=True), rot.solid(gable_prism(a, b, y0 + 0.02, y1 - 0.02, H - 0.2, H + rise, "y"), mat=season_snow(sheet_metal((92, 84, 82)), snow, 0.5))]


def rumburk_middle(rot, snow):
    """Rumburk, repaired 2019-22, the middle: strong lemon yellow on a pale ochre-pink foot, a flat gable with toothed brickwork, a round white clock and the blue board, below it a grey stone doorway with three doors and a flat dark canopy (photos Rumburk, nádraží (1) and (2))"""
    y0, y1, H, a, b = 0.40, 0.76, m(8.0), 0.20, 0.80
    S = block(rot, snow, 0.0, 1.0, y0 + 0.02, y1 - 0.02, m(7.6), RU_Y, None, floors=TWO, xs=(0.06, 0.14, 0.86, 0.94), w=0.040, nside=0, extra=_ru(0.0, 1.0, y0 + 0.02, y1 - 0.02, m(7.6)), **RU) + [flat_roof(rot, 0.0, 1.0, y0 + 0.02, y1 - 0.02, m(7.6) - 0.3, (92, 84, 82))]
    S += block(rot, snow, a, b, y0 - 0.012, y1 + 0.012, H, RU_Y, None, floors=((m(4.6), m(6.2)),), xs=(0.31, 0.50, 0.69), w=0.060, nside=0, extra=_ru(a, b, y0 - 0.012, y1 + 0.012, H), **RU)
    ck = lambda ctx, out: clock(ctx, clock(ctx, out, 0.5, H + m(1.0), 3.0, "S"), 0.5, H + m(1.0), 3.0, "N")
    S += _ru_gable(rot, snow, a, b, y0, y1, H, m(2.2), ck)
    S += [rot.solid(box(0.32, 0.68, y1 + 0.012, y1 + 0.030, 0, m(3.5)), mat=lambda ctx: np.where(((np.abs(np.mod(ctx.x - 0.32, 0.12) - 0.06) < 0.042) & (ctx.z < m(2.9)) & (ctx.z > m(0.4)))[:, None], np.array((70, 78, 86), float), flat((152, 150, 146), 6)(ctx))), rot.solid(box(0.29, 0.71, y1 + 0.012, y1 + 0.085, m(3.5), m(3.9)), (74, 74, 78), snow=True), rot.solid(box(0.30, 0.70, y1 + 0.012, y1 + 0.09, 0, m(0.35)), (176, 172, 164))]
    S += [rot.solid(box(0.0, 1.0, y0 - 0.15, y0, m(3.5), m(4.0)), (206, 186, 110), snow=True)] + [rot.solid(box(x - 0.014, x + 0.014, y0 - 0.145, y0 - 0.117, 0, m(3.5)), RU_Y) for x in row(4)]
    return S + [rot.solid(box(0.41, 0.59, y1 + 0.013, y1 + 0.022, m(4.05), m(4.55)), (34, 70, 162)), track_board(rot, 0.41, 0.59, y0 - 0.154, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def rumburk_wing(rot, snow):
    """Rumburk, the quiet part with small paired windows, to the tracks an open waiting passage with a flat roof (the same photographs)"""
    y0, y1, H = 0.42, 0.74, m(7.6)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, RU_Y, None, floors=TWO, xs=(0.09, 0.16, 0.34, 0.41, 0.59, 0.66, 0.84, 0.91), w=0.036, nside=0, extra=_ru(0.0, 1.0, y0, y1, H), **RU) + [flat_roof(rot, 0.0, 1.0, y0, y1, H - 0.3, (92, 84, 82))]
    S += [rot.solid(box(0.0, 1.0, 0.25, y0, m(3.5), m(4.0)), (206, 186, 110), snow=True)] + [rot.solid(box(x - 0.014, x + 0.014, 0.255, 0.283, 0, m(3.5)), RU_Y) for x in row(4)]
    return S + [chimney(rot, x, 0.60, H, H + m(1.7), (178, 82, 62)) for x in (0.25, 0.75)] + [rot.solid(box(x - 0.07, x + 0.07, 0.36, 0.385, m(0.4), m(0.55)), (150, 106, 72)) for x in (0.25, 0.75)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def rumburk_end(rot, snow):
    """Rumburk, the end with the same flat gable (the same photographs)"""
    y0, y1, H = 0.40, 0.76, m(7.8)
    S = block(rot, snow, 0.14, 0.86, y0, y1, H, RU_Y, None, floors=TWO, xs=(0.24, 0.41, 0.59, 0.76), w=0.044, nside=4, extra=_ru(0.14, 0.86, y0, y1, H), **RU) + [flat_roof(rot, 0.14, 0.86, y0, y1, H - 0.3, (92, 84, 82))] + _ru_gable(rot, snow, 0.14, 0.86, y0, y1, H, m(2.0), round_window("x", 0.5, H + m(1.0), 1.8, rim=RU_T))
    S += [rot.solid(box(0.0, 1.0, 0.25, y0, m(3.5), m(4.0)), (206, 186, 110), snow=True)] + [rot.solid(box(x - 0.014, x + 0.014, 0.255, 0.283, 0, m(3.5)), RU_Y) for x in row(4)]
    S += block(rot, snow, 0.0, 0.14, y0 + 0.02, y1 - 0.02, m(7.4), RU_Y, None, floors=TWO, n=1, w=0.040, nside=0, **RU) + block(rot, snow, 0.86, 1.0, y0 + 0.02, y1 - 0.02, m(7.4), RU_Y, None, floors=TWO, n=1, w=0.040, nside=0, **RU) + [flat_roof(rot, 0.0, 0.16, y0 + 0.02, y1 - 0.02, m(7.4) - 0.3, (92, 84, 82)), flat_roof(rot, 0.84, 1.0, y0 + 0.02, y1 - 0.02, m(7.4) - 0.3, (92, 84, 82))]
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------- Varnsdorf, Děčín východ
def varnsdorf(rot, snow):
    """Varnsdorf, what stands of the old station since 2020: a three-storey block in pale orange-yellow with strong ochre-orange corner strips, bands and frames, a flat roof edge, a small brown veranda (photo Varnsdorf budova nadrazi, March 2024)"""
    W, T, a, b, y0, y1, H = (248, 212, 142), (222, 146, 44), 0.18, 0.82, 0.32, 0.78, m(10.4)
    fl = ((m(1.1), m(2.9)), (m(4.7), m(6.2)), (m(7.8), m(9.1)))
    S = block(rot, snow, a, b, y0, y1, H, W, None, trim=T, floors=fl, n=6, w=0.044, nside=4, shape=None, socle=(196, 150, 84), socle_z=m(0.6), extra=strips(a, b, y0, y1, T, 0.026, ((m(3.8), 1.0), (m(7.0), 0.7), (H - m(0.5), 1.3))), **KW)
    for x0, x1 in ((a - 0.012, a + 0.13), (b - 0.13, b + 0.012)):
        S += [rot.solid(box(x0, x1, y0 - 0.014, y1 + 0.014, 0, H + m(0.5)), mat=lambda ctx, x0=x0, x1=x1: strips(x0, x1, y0 - 0.014, y1 + 0.014, T, 0.024, ((m(3.8), 1.0), (m(7.0), 0.7), (H - m(0.1), 1.6)))(ctx, windows(((x0 + x1) / 2 - 0.025, (x0 + x1) / 2 + 0.025), 0.030, m(4.7), m(6.2), T, ys=row(4, y0, y1))(ctx, windows(((x0 + x1) / 2 - 0.025, (x0 + x1) / 2 + 0.025), 0.030, m(7.8), m(9.1), T, ys=row(4, y0, y1))(ctx, windows(((x0 + x1) / 2,), 0.060, m(1.1), m(2.9), T, ys=row(4, y0, y1))(ctx, flat(W, 4)(ctx))))), snow=True), flat_roof(rot, x0 - 0.010, x1 + 0.010, y0 - 0.026, y1 + 0.026, H + m(0.5) - 0.2, (128, 122, 116))]
    S += [flat_roof(rot, a, b, y0, y1, H - 0.3, (128, 122, 116))] + track_roof(rot, 0.40, 0.60, y0, m(3.6), depth=0.10, sheet=(108, 78, 62), post=(112, 76, 58), n=3, drop=0.7)
    return S + [chimney(rot, x, 0.55, H, H + m(1.8), (184, 104, 76)) for x in (0.40, 0.60)] + [track_board(rot, 0.41, 0.59, y0 - 0.004, m(3.8), m(4.6))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def decin_vychod(rot, snow):
    """Děčín východ, the house in use: long, two storeys, pale cream-yellow with white corner blocks and bands, a darker yellow ground floor under the veranda on slim light grey posts, a dark grey hipped roof with six brick-red chimneys (photo Děčín východ 2024 (1))"""
    W, Y, T, a, b, y0, y1, H = (244, 236, 200), (238, 210, 126), (250, 250, 244), 0.04, 0.96, 0.42, 0.76, m(7.2)

    def low(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.7)) & (np.linalg.norm(out - np.array(W, float), axis=1) < 24), Y)
    S = block(rot, snow, a, b, y0, y1, H, W, sheet_metal((98, 102, 108)), trim=(120, 84, 62), floors=TWO, n=10, w=0.034, nside=3, shape="hip", rise=m(2.0), ridge=0.7, over=0.024, socle=(160, 152, 140), socle_z=m(0.6), extra=then(low, toothed(a, b, y0, y1, T, 0.022), strips(a, b, y0, y1, T, 0.0, ((m(3.9), 0.7),))), **KW)
    S += track_roof(rot, 0.08, 0.92, y0, m(3.8), depth=0.15, sheet=(132, 134, 136), post=(188, 192, 194), n=9, drop=0.7)
    for x0, x1 in ((0.0, 0.08), (0.92, 1.0)):
        c = (x0 + x1) / 2
        S += [rot.solid(box(x0, x1, y0 - 0.15, y0 + 0.02, 0, m(4.0)), mat=lambda ctx, c=c: arched((c,), ((0, m(2.2)),), 0.036, T)(ctx, windows((c,), 0.036, m(0.8), m(2.2), T, ys=(y0 - 0.07,))(ctx, flat(Y, 4)(ctx)))), rot.solid(box(x0 - 0.004, x1 + 0.004, y0 - 0.16, y0 + 0.02, m(4.0), m(4.3)), T, snow=True)]
    return S + [chimney(rot, x, 0.59, H + m(1.2), H + m(3.0), (190, 86, 64)) for x in np.linspace(0.18, 0.82, 6)] + [track_board(rot, 0.41, 0.59, y0 - 0.154, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------- Podbořany and Kryry, Rybniště, Benešov
def podborany(done):
    def model(rot, snow):
        """The brick houses of the line Plzeň - Žatec: two storeys of dark red brick with yellow corner blocks and frames, above them an attic of dark red timber under clipped roofs; Podbořany repaired in 2025 with a sandstone ground floor, Kryry with its long veranda on yellow posts (photos Podbořany, Nádražní čp. 357, nádraží and
        (01); Kryry 2011-04-02 Nádraží)"""
        B_, Q, D, ST_ = (126, 62, 56) if done else (150, 70, 56), (232, 200, 116), (128, 32, 42), (196, 176, 148)
        R = sheet_metal((62, 66, 74) if done else (156, 152, 146))
        a, b, y0, y1, H, A = 0.30, 0.86, 0.38, 0.74, m(7.0), m(8.4)
        tm = timbered((150, 44, 52), (96, 22, 32), pitch=0.045, rows=(m(0.7),))

        def ex(ctx, out):
            out = brick_rows(B_)(ctx, out)
            if done:
                low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.8)) & (np.linalg.norm(out - np.array(B_, float), axis=1) < 30)
                out = np.where(low[:, None], rubble(ST_, (166, 148, 122))(ctx, flat(ST_, 6)(ctx)), out)
            return toothed(a, b, y0, y1, Q, 0.024)(ctx, out)
        S = block(rot, snow, a, b, y0, y1, H, B_, None, trim=Q, floors=TWO, n=4, w=0.044, nside=2, shape=None, socle=(150, 142, 130), socle_z=m(0.6), extra=ex, **KW)
        S += [rot.solid(box(a - 0.010, b + 0.010, y0 - 0.010, y1 + 0.010, H, A), mat=lambda ctx: tm(ctx, H, m(1.4)))] + clipped_roof(_Turned(rot), snow, y0 - 0.010, y1 + 0.010, a - 0.010, b + 0.010, A, m(2.4), lambda ctx: windows((), 0, 0, 0, ys=(0.53, 0.59))(ctx, tm(ctx, A, m(2.0))), R, over=0.040, at=0.45, depth=0.09, t=1.4)
        S += block(rot, snow, 0.46, 0.70, y0 - 0.022, y1 + 0.022, H, B_, None, trim=Q, floors=TWO, n=2, w=0.044, nside=0, shape=None, extra=ex, **KW) + [rot.solid(box(0.45, 0.71, y0 - 0.032, y1 + 0.032, H, A), mat=lambda ctx: tm(ctx, H, m(1.4)))]
        S += clipped_roof(rot, snow, 0.45, 0.71, y0 - 0.032, y1 + 0.032, A, m(2.5), lambda ctx: windows((0.555, 0.605), 0.026, A + m(0.2), A + m(1.0), Q)(ctx, tm(ctx, A, m(2.0))), R, over=0.036, at=0.5, depth=0.07, t=1.4)
        x0, x1 = (0.04, 0.30) if done else (0.02, 0.98)
        lw = ST_ if done else (150, 44, 52)
        S += block(rot, snow, 0.04, 0.30, y0 - 0.02 if not done else y0 + 0.06, y1 - 0.06, m(3.6), lw, None, trim=Q, floors=((m(1.0), m(2.7)),), n=2, w=0.050, nside=2, shape=None, extra=toothed(0.04, 0.30, y0 + (0.06 if done else -0.02), y1 - 0.06, Q, 0.020), **KW) + [rot.solid(gable_roof(0.02, 0.32, y0 + 0.02 - (0 if done else 0.05), y1 - 0.03, m(3.5), m(4.8), 1.3, "x"), mat=season_snow(R, snow, 0.5))]
        S += track_roof(rot, x0, x1, y0, m(3.8), depth=0.15, sheet=(70, 74, 82) if done else (164, 158, 150), post=(236, 196, 60) if not done else (92, 60, 54), n=4 if done else 9, drop=0.8)

        def name(ctx):
            out = np.tile(np.array((226, 206, 150), float), (ctx.z.size, 1))
            return paint(out, (np.abs(ctx.z - m(5.4)) < m(0.22)) & (np.mod(ctx.y, 0.018) < 0.011) & (np.abs(ctx.y - 0.56) < 0.085), (56, 44, 40))
        S += [rot.solid(box(b + 0.0, b + 0.006, 0.46, 0.66, m(4.9), m(5.9)), mat=name)]
        return S + [chimney(rot, x, 0.56, A + m(1.6), A + m(3.4), (164, 86, 68)) for x in (0.40, 0.76)] + [track_board(rot, 0.49, 0.67, y0 - (0.026 if done else 0.154), m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def rybniste(rot, snow):
    """Rybniště, rebuilt, trains again since January 2025: long, pale yellow-ochre, two storeys, a deep veranda on ornate dark grey cast iron columns with dark brown beams, a dark grey roof (photos Opravené nádraží v Rybništi; Rybniště Bahnhof lub 2024-05-04 img01 and img02)"""
    W, T, D, R, a, b, y0, y1, H = (236, 212, 160), (250, 244, 226), (62, 66, 72), sheet_metal((92, 96, 102)), 0.03, 0.97, 0.44, 0.78, m(7.4)
    kw = dict(trim=T, socle=(176, 168, 154), socle_z=m(0.4), **KW)

    def caps(ctx, out):
        on = (np.abs(ctx.n[:, 1]) > 0.7) & np.any([(np.abs(ctx.x - c) < 0.030) & (np.abs(ctx.z - z - m(0.3)) < m(0.13)) for c in row(9, a, b) for z in (m(2.8), m(6.1))], axis=0)
        return paint(out, on, T)
    S = block(rot, snow, a, b, y0, y1, H, W, None, floors=TWO, n=9, w=0.034, nside=3, shape=None, extra=then(caps, strips(a, b, y0, y1, T, 0.0, ((m(4.2), 0.5), (H - m(0.3), 0.8)))), **kw) + end_gables(rot, snow, a, b, y0, y1, H, m(2.0), W, R, 0.030)
    S += track_roof(rot, 0.0, 1.0, y0, m(4.4), depth=0.20, sheet=(78, 82, 88), post=D, n=0, drop=1.2)
    for x in row(5):
        S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y0 - 0.180, 0.0085, 0, m(3.6)), D), rot.solid(box(x - 0.018, x + 0.018, y0 - 0.192, y0 - 0.168, m(3.0), m(3.5)), D), rot.solid(box(x - 0.010, x + 0.010, y0 - 0.186, y0 - 0.174, 0, m(0.6)), D)]
    return S + [chimney(rot, x, 0.61, H + m(1.3), H + m(2.8), (190, 170, 140)) for x in (0.28, 0.72)] + [track_board(rot, 0.41, 0.59, y0 - 0.204, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, (206, 198, 180))


def benesov(rot, snow):
    """Benešov nad Ploučnicí, rebuilt 2022-24: strong yellow with white-grey corner strips and bands, small cross gables, a low white veranda glazed in fine panes along the platform (photos Benešov nad Ploučnicí nádraží 2024 (1) and (2); the track side partly by the list's words)"""
    W, T, R, a, b, y0, y1, H = (246, 212, 84), (222, 224, 222), sheet_metal((138, 142, 146)), 0.08, 0.92, 0.42, 0.78, m(7.0)
    kw = dict(trim=(250, 250, 246), socle=(200, 200, 196), socle_z=m(0.6), **KW)
    S = block(rot, snow, a, b, y0, y1, H, W, None, floors=TWO, n=8, w=0.038, nside=3, shape=None, extra=strips(a, b, y0, y1, T, 0.018, ((m(3.9), 0.9), (H - m(0.2), 0.6))), **kw) + end_gables(rot, snow, a, b, y0, y1, H, m(2.6), W, R, 0.026)
    for c in (0.28, 0.72):
        S += cross_gable(rot, snow, c - 0.075, c + 0.075, y0 - 0.008, y1 + 0.008, H, m(1.6), lambda ctx, c=c: round_window("x", c, H + m(0.55), 1.3, rim=T)(ctx, flat(W, 4)(ctx)), R, 0.022)

    def panes(ctx):
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(u, 0.024) > 0.007) & (ctx.z > m(1.0)) & (ctx.z < m(3.0)) & (np.mod(ctx.z, m(0.7)) > 0.5)
        return paint(flat((246, 246, 242), 3)(ctx), g, (118, 138, 148))
    S += [rot.solid(box(0.24, 0.76, y0 - 0.12, y0, 0, m(3.4)), mat=panes), rot.solid(box(0.225, 0.775, y0 - 0.135, y0, m(3.4), m(3.75)), (150, 154, 158), snow=True)]
    return S + [chimney(rot, x, 0.60, H + m(1.9), H + m(3.4), (196, 190, 180)) for x in (0.42, 0.58)] + [track_board(rot, 0.41, 0.59, y0 - 0.139, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# -------------------------------------------------------------- Hněvice, Břvany
def hnevice(rot, snow):
    """Hněvice and Hrobce: long, two storeys, grey-beige, under a very big tiled roof, high plain gables at the ends with small windows, dormers low in the roof, at one side a low hall under a hipped roof (photos Hněvice, nádraží (1); Hrobce, nádraží II)"""
    W, R, y0, y1, H = (218, 204, 176), tiles((142, 90, 72), dark=0.86), 0.36, 0.76, m(6.8)
    kw = dict(trim=(240, 236, 222), socle=(164, 154, 138), socle_z=m(0.8), **KW)
    tri = lambda ctx, out: windows((), 0, H + m(0.9), H + m(2.1), (240, 236, 222), ys=(0.50, 0.56, 0.62))(ctx, out)
    S = block(rot, snow, 0.28, 0.96, y0, y1, H, W, None, floors=((m(1.1), m(2.8)), (m(4.3), m(5.8))), n=8, w=0.036, nside=4, shape=None, extra=strips(0.28, 0.96, y0, y1, (236, 226, 202), 0.0, ((m(3.7), 0.5),)), **kw) + end_gables(rot, snow, 0.28, 0.96, y0, y1, H, m(4.8), W, R, 0.018, tri)
    for x in (0.42, 0.62, 0.82):
        for y, s in ((y0 + 0.055, -1), (y1 - 0.055, 1)):
            S += [rot.solid(box(x - 0.036, x + 0.036, min(y, y - s * 0.09), max(y, y - s * 0.09), H + m(0.6), H + m(1.9)), mat=lambda ctx, x=x: windows((x - 0.014, x + 0.014), 0.022, H + m(0.9), H + m(1.6), (240, 236, 222))(ctx, flat((190, 170, 140), 4)(ctx))), rot.solid(box(x - 0.046, x + 0.046, min(y + s * 0.01, y - s * 0.12), max(y + s * 0.01, y - s * 0.12), H + m(1.9), H + m(2.15)), (128, 82, 66), snow=True)]
    S += block(rot, snow, 0.04, 0.28, y0 - 0.02, y1 - 0.08, m(3.8), W, R, floors=((m(1.1), m(2.7)),), n=3, w=0.042, nside=3, shape="hip", rise=m(3.0), ridge=0.2, over=0.030, **kw)
    return S + [chimney(rot, x, 0.56, H + m(3.9), H + m(6.0), (170, 104, 80)) for x in (0.44, 0.76)] + [track_board(rot, 0.08, 0.24, y0 - 0.024, m(2.9), m(3.7)), track_board(rot, 0.54, 0.72, y0 - 0.004, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def brvany(rot, snow):
    """Břvany: a brick villa with pale strips under a high mansard of dark slates, a round corner turret, along the track a long veranda between low ends (photo Břvany 2020-04-23 Nádražní budova; the turret by the list's words)"""
    B_, T, SL, y0, y1, H = (168, 92, 72), (226, 204, 168), shingles((92, 70, 68)), 0.40, 0.76, m(6.8)
    a, b = 0.24, 0.80
    S = block(rot, snow, a, b, y0, y1, H, B_, None, trim=(246, 244, 236), floors=((m(1.1), m(2.8)), (m(4.4), m(6.0))), n=6, w=0.040, nside=3, shape=None, socle=(150, 140, 126), socle_z=m(0.6), extra=then(brick_rows(B_), strips(a, b, y0, y1, T, 0.014, ((m(3.7), 0.7), (m(4.1), 0.5), (m(6.3), 0.6)))), **KW)

    def mansard(p):
        z = (p[2] / ZW - H) / m(3.2)
        s = 0.030 - 0.054 * np.clip(z, 0, 1)
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.8, np.maximum(-z, z - 1) * m(3.2) * ZW)
    att = lambda ctx: windows((0.36, 0.44, 0.60, 0.68), 0.030, H + m(1.0), H + m(2.1), (240, 236, 226), ys=(0.52, 0.64))(ctx, SL(ctx))
    # on the leaning slates a window is found by position, not by the wall's direction
    def slates(ctx):
        out = SL(ctx)
        g = (ctx.z > H + m(1.0)) & (ctx.z < H + m(2.2)) & (np.abs(ctx.n[:, 1]) > 0.5) & np.any([np.abs(ctx.x - c) < 0.018 for c in (0.36, 0.44, 0.60, 0.68)], axis=0)
        return paint(out, g, (206, 214, 218))
    S += [rot.solid(mansard, mat=season_snow(slates, snow, 0.3))] + block(rot, snow, a + 0.030, b - 0.030, y0 + 0.030, y1 - 0.030, H + m(3.1), B_, SL, floors=(), n=1, nside=0, shape="hip", rise=m(1.5), ridge=0.6, over=0.006, noise=3)

    def turret(p, z0, z1, r0, r1):
        z = p[2] / ZW
        return np.maximum((np.hypot(p[0] / TW - b, p[1] / TW - y1) - (r0 + (r1 - r0) * np.clip((z - z0) / (z1 - z0), 0, 1))) * TW * 0.9, np.maximum(z0 - z, z - z1) * ZW)
    S += [rot.solid(lambda p: turret(p, 0, m(8.4), 0.066, 0.066), mat=lambda ctx: paint(brick_rows(B_)(ctx, flat(B_, 7)(ctx)), (np.mod(np.arctan2(ctx.y - y1, ctx.x - b), 0.8) < 0.34) & ((np.abs(ctx.z - m(5.2)) < m(0.8)) | (np.abs(ctx.z - m(7.4)) < m(0.5))), PANE)), rot.solid(lambda p: turret(p, m(8.4), m(12.0), 0.084, 0.003), mat=season_snow(SL, snow, 0.4))]
    for x0, x1 in ((0.04, 0.24), (0.80, 0.96)):
        S += block(rot, snow, x0, x1, y0 - 0.02, y1 - 0.12, m(3.6), B_, None, trim=T, floors=((m(1.1), m(2.6)),), n=2, w=0.040, nside=2, shape=None, extra=then(brick_rows(B_), toothed(x0, x1, y0 - 0.02, y1 - 0.12, T, 0.018)), **KW) + [rot.solid(gable_roof(x0 - 0.02, x1 + 0.02, y0 - 0.05, y1 - 0.09, m(3.5), m(5.0), 1.3, "x"), mat=season_snow(sheet_metal((116, 112, 110)), snow, 0.5))]
    S += track_roof(rot, 0.10, 0.92, y0 - 0.02, m(3.8), depth=0.13, sheet=(116, 112, 110), post=(84, 110, 92), n=8, drop=0.8)
    return S + [chimney(rot, x, 0.58, H + m(3.6), H + m(5.8), (226, 218, 204)) for x in (0.38, 0.58)] + [track_board(rot, 0.42, 0.60, y0 - 0.154, m(3.1), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def varnsdorf_pavilion(rot, snow):
    """Varnsdorf, the pavilion of the new bus station: low, flat, light grey and rust-brown sheet with a glazed waiting room (photo Varnsdorf autobus nádraží, July 2023)"""
    y0, y1, H = 0.34, 0.70, m(3.8)

    def w(ctx):
        G, RB = flat((196, 200, 202), 3)(ctx), flat((142, 78, 58), 6)(ctx)
        out = np.where((ctx.x < 0.52)[:, None], G, RB)
        out = np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.x + ctx.y, 0.036) < 0.004))[:, None], out - 18, out)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.x > 0.60) & (ctx.x < 0.94) & (ctx.z > m(0.2)) & (ctx.z < m(3.1)) | (ctx.n[:, 0] > 0.7) & (np.abs(ctx.y - 0.52) < 0.13) & (ctx.z < m(3.1))
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(paint(out, g, (58, 62, 68)), g & (np.mod(u, 0.056) > 0.007), (112, 134, 146))
    return [rot.solid(box(0.06, 0.94, y0, y1, 0, H), mat=w), gutter(rot, 0.05, 0.95, y0 - 0.01, y1 + 0.01, H, m(0.3), (70, 74, 80)), flat_roof(rot, 0.05, 0.95, y0 - 0.01, y1 + 0.01, H + m(0.3) - 0.5, (138, 138, 136))] + apron(rot, 0.5, 0.5, (168, 164, 156), (168, 164, 156))


MODELS = {"ulk_brezno": brezno, "jhc_sezimovo": sezimovo, "stc_breznice": breznice, "jhc_sepekov": sepekov, "ulk_litvinov_house": litvinov, "ulk_kadan_box": kadan_box, "ulk_kadan_hall": kadan_hall, "ulk_lh_end": litomerice_end, "ulk_lh_middle": litomerice_middle, "ulk_rumburk_middle": rumburk_middle, "ulk_rumburk_wing": rumburk_wing,
          "ulk_rumburk_end": rumburk_end, "ulk_varnsdorf": varnsdorf, "ulk_decin_vychod": decin_vychod, "ulk_podborany": podborany(True), "ulk_kryry": podborany(False), "ulk_rybniste": rybniste, "ulk_benesov": benesov, "ulk_hnevice": hnevice, "ulk_brvany": brvany, "ulk_varnsdorf_pavilion": varnsdorf_pavilion}

"""The smaller station buildings of the Plzeňský kraj (group StationsPLK), one tile each: orders 27-34 and 44-51 of the Plzeň timetable session's list (stations_rail.md). Drawn after the photographs on Wikimedia Commons named
per model and the albums of atlasdrah.net (their number beside the name), which were looked at only. Frame of stations.py: x along the track, street at large y, platforms at small y, so seen from the tracks the small x is on the right."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_hkk import corners
from stations_olk import flat_roof
from stations_pak import track_board
from stations_plk import BROWNT, DARK, ORANGE, PANE, REDT, STREET, TRACK, WHITE, WINE
from stations_regular import attic, brick_rows, clipped_roof, end_gables, planks, side_attic
from village import flat, gable_prism, gable_roof, hip_prism, m, season_snow, sheet_metal, tiles

FL2 = ((m(1.0), m(2.7)), (m(4.5), m(6.1)))
FL3 = FL2 + ((m(7.6), m(9.0)),)
GREYS = sheet_metal((126, 130, 134))


def both(*fs):
    def f(ctx, out):
        for g in fs:
            out = g(ctx, out)
        return out
    return f


def round_window(x, z, r=2.0, rim=WHITE):
    def f(ctx, out):
        d = np.hypot((ctx.x - x) * TW, (ctx.z - z) * ZW)
        on = np.abs(ctx.n[:, 1]) > 0.7
        return paint(paint(out, on & (d < r + 0.9), rim), on & (d < r), PANE)
    return f


def base(rot, y0=0.5, street=STREET, track=TRACK):
    return apron(rot, y0, y0, street, track)


def blovice(rot, snow):
    """Blovice (repaired 2021; album 12073): yellow with broad dark red strips, two three-storey blocks with flat gables and a round window, low parts between and beside them (photo Blovice, nádraží (1))"""
    Y, R, roof, y0, y1 = (240, 216, 150), (146, 42, 44), tiles((112, 66, 62)), 0.34, 0.68
    kw = dict(trim=WHITE, glass=PANE, socle=(168, 158, 146), socle_z=m(0.4), frame=0.006, bands=((m(3.6), m(4.0), R),))
    S = block(rot, snow, 0.05, 0.95, y0, y1, m(6.7), Y, roof, floors=FL2, xs=(0.10, 0.50, 0.90), w=0.040, shape="x", rise=m(1.9), over=0.024, extra=corners(0.05, 0.95, R, 0.018, ya=y0, yb=y1), nside=2, **kw)
    for c in (0.30, 0.70):
        S += block(rot, snow, c - 0.115, c + 0.115, y0 - 0.02, y1 + 0.02, m(9.4), Y, roof, floors=FL3, xs=(c - 0.05, c + 0.05), w=0.036, shape="y", rise=m(2.2), over=0.030, nside=0,
                   gable=both(lambda ctx, out: paint(out, (np.abs(ctx.x - c) > 0.0), Y), round_window(c, m(10.0), 1.6, R)), extra=corners(c - 0.115, c + 0.115, R, 0.018), **kw)
    S += [track_board(rot, 0.62, 0.78, y0 - 0.021, m(3.4), m(4.2)), chimney(rot, 0.50, 0.52, m(8.0), m(10.2), (150, 86, 72))]
    return S + base(rot)


def holoubkov(rot, snow):
    """Holoubkov (album 12110): yellow with white corner strips, bright red-brown roofs, a narrow three-storey block, a joint, a broad two-storey part with its own gable and a round window, a low waiting room, dark red plinth"""
    Y, y0, y1 = (242, 204, 104), 0.34, 0.68
    kw = dict(trim=WHITE, glass=PANE, socle=(126, 44, 48), socle_z=m(0.6), frame=0.007)
    S = block(rot, snow, 0.08, 0.60, y0, y1, m(7.0), Y, ORANGE, floors=FL2, xs=(0.13, 0.21, 0.55), w=0.044, rise=m(2.2), over=0.028, nside=2, extra=corners(0.08, 0.60, WHITE, 0.018, ya=y0, yb=y1), bands=((m(3.7), m(4.0), WHITE),), **kw)
    S += block(rot, snow, 0.26, 0.48, y0 - 0.03, y1 + 0.03, m(7.4), Y, ORANGE, floors=FL2, xs=(0.37,), w=0.070, shape="y", rise=m(2.4), over=0.030, nside=0, gable=round_window(0.37, m(8.3), 1.6), extra=corners(0.26, 0.48, WHITE, 0.018), **kw)
    S += block(rot, snow, 0.58, 0.76, y0 - 0.02, y1 + 0.02, m(9.8), Y, ORANGE, floors=FL3, xs=(0.64, 0.70), w=0.030, shape="y", rise=m(2.0), over=0.028, nside=0, extra=corners(0.58, 0.76, WHITE, 0.016), **kw)
    S += block(rot, snow, 0.76, 0.96, y0 + 0.03, y1 - 0.02, m(3.7), Y, ORANGE, floors=((m(1.0), m(2.5)),), n=2, w=0.040, rise=m(1.6), over=0.022, nside=1, **kw)
    S.append(track_board(rot, 0.29, 0.45, y0 - 0.031, m(3.4), m(4.2)))
    return S + base(rot)


def karizek(rot, snow):
    """Kařízek (album 12107): light blue with darker blue strips and plinth, a high narrow block with a plain gable and a round window between two-storey wings, dark roofs with a pale edge, a glazed porch in front"""
    B, D, roof, y0, y1 = (190, 218, 238), (118, 166, 204), tiles((86, 88, 96)), 0.32, 0.68
    kw = dict(trim=(240, 246, 250), glass=PANE, socle=D, socle_z=m(0.8), frame=0.005)
    S = block(rot, snow, 0.12, 0.90, y0 + 0.02, y1 - 0.02, m(7.2), B, roof, floors=FL2, xs=(0.18, 0.28, 0.38, 0.84), w=0.040, rise=m(2.6), over=0.026, nside=2, extra=corners(0.12, 0.90, D, 0.014, ya=y0 + 0.02, yb=y1 - 0.02), **kw)
    S += block(rot, snow, 0.52, 0.76, y0 - 0.02, y1 + 0.02, m(10.0), B, roof, floors=FL3, xs=(0.60, 0.68), w=0.034, shape="y", rise=m(2.6), over=0.026, nside=0, gable=round_window(0.64, m(11.0), 1.5), extra=corners(0.52, 0.76, D, 0.016), **kw)
    S += block(rot, snow, 0.22, 0.52, y0 - 0.075, y0 + 0.02, m(3.4), B, roof, floors=((m(0.8), m(2.7)),), n=4, w=0.052, rise=m(0.9), over=0.016, nside=0, **kw)
    S += [track_board(rot, 0.56, 0.72, y0 - 0.021, m(3.4), m(4.2)), chimney(rot, 0.34, 0.50, m(9.2), m(11.4), (148, 150, 156))]
    return S + base(rot)


BR, CREAM = (112, 58, 50), (242, 222, 160)


def _brick_house(rot, snow, x0, x1, g0, g1, lower, brick, stone, roof, xs, gx, gable=None, socle=(150, 146, 138), H=m(7.2), G=m(7.6), rise=m(2.4), grise=m(2.2)):
    y0, y1 = 0.34, 0.68

    def up(a, b, side):
        cs = corners(a, b, stone, 0.018, ya=y0, yb=y1) if side else corners(a, b, stone, 0.018)

        def f(ctx, out):
            keep = np.abs(out - np.array(lower, float)).max(axis=1) < 6
            v = np.abs(ctx.n[:, 2]) < 0.5
            out = np.where((keep & v & (ctx.z > m(3.9)))[:, None], np.array(brick, float) + (ctx.n1[:, None] - 0.5) * 9, out)
            return cs(ctx, brick_rows(brick)(ctx, out))
        return f
    kw = dict(trim=stone, glass=PANE, socle=socle, socle_z=m(0.8), frame=0.012, bands=((m(3.6), m(4.0), stone), (H - m(0.4), H, stone)))
    S = block(rot, snow, x0, x1, y0, y1, H, lower, roof, floors=FL2, xs=xs, w=0.040, shape=None, nside=2, extra=up(x0, x1, True), **kw)
    S += end_gables(rot, snow, x0, x1, y0, y1, H, rise, brick, roof, 0.028, side_attic(0.51, H + m(0.9)))
    S += block(rot, snow, g0, g1, y0 - 0.025, y1 + 0.025, G, lower, roof, floors=FL2, xs=gx, w=0.040, shape="y", rise=grise, over=0.032, nside=0, extra=up(g0, g1, False), gable=gable or (lambda ctx, out: paint(out, np.ones(ctx.z.size, bool), brick)), **kw)
    return S, y0, y1


def pnovany(rot, snow):
    """Pňovany (album 12091): red-brown brick over a cream ground floor, cream corner blocks and frames, an orange-red roof with a broad middle gable and a round window, beside it an open veranda on dark red posts and a low brick
    pavilion"""
    S, y0, y1 = _brick_house(rot, snow, 0.34, 0.92, 0.50, 0.76, CREAM, BR, CREAM, tiles((158, 90, 66)), (0.40, 0.46, 0.80, 0.86), (0.57, 0.63, 0.69),
                             gable=both(lambda ctx, out: paint(out, np.ones(ctx.z.size, bool), CREAM), round_window(0.63, m(8.6), 1.5)))
    S += block(rot, snow, 0.05, 0.16, y0 - 0.02, y1 - 0.06, m(3.7), BR, tiles((158, 90, 66)), trim=CREAM, glass=PANE, floors=((m(1.0), m(2.6)),), n=1, w=0.050, shape="y", rise=m(1.3), over=0.020, nside=1, extra=both(brick_rows(BR), corners(0.05, 0.16, CREAM, 0.012)))
    S += block(rot, snow, 0.16, 0.34, y0 + 0.08, y1 - 0.06, m(3.5), BR, tiles((158, 90, 66)), trim=CREAM, glass=PANE, floors=((m(1.0), m(2.6)),), n=2, w=0.040, rise=m(0.9), over=0.0, nside=0, extra=brick_rows(BR))
    S += track_roof(rot, 0.16, 0.34, y0 + 0.08, m(3.6), depth=0.10, sheet=(158, 90, 66), post=(124, 44, 42), n=3, drop=0.5)
    S += [track_board(rot, 0.55, 0.71, y0 - 0.026, m(3.4), m(4.2)), chimney(rot, 0.44, 0.50, m(8.4), m(10.6), (150, 72, 58))]
    return S + base(rot)


def horni_briza(rot, snow):
    """Horní Bříza (album 12314): a ground floor of cream blocks, striped red-brown brick above with white stone corners, bands and rich window frames, a broad middle gable with a double window, orange-red tiles, low verandas on
    green-brown posts, a plain white annex"""
    stone, brick, roof = (238, 230, 208), (142, 86, 66), tiles((182, 92, 64))
    S, y0, y1 = _brick_house(rot, snow, 0.18, 0.80, 0.35, 0.63, (222, 212, 186), brick, stone, roof, (0.225, 0.30, 0.68, 0.755), (0.42, 0.56), gable=both(lambda ctx, out: brick_rows(brick)(ctx, paint(out, np.ones(ctx.z.size, bool), brick)),
                             attic(0.49, m(8.8), trim=stone, w=0.030, h=m(1.0))))
    S += block(rot, snow, 0.02, 0.16, y0 + 0.05, y1 - 0.03, m(3.4), (240, 240, 236), GREYS, trim=(160, 164, 168), glass=PANE, floors=((m(1.0), m(2.4)),), n=1, w=0.060, shape="flat", nside=1)
    S += track_roof(rot, 0.64, 0.95, y0, m(3.6), depth=0.12, sheet=(182, 92, 64), post=(96, 96, 72), n=4, drop=0.9)
    S += block(rot, snow, 0.80, 0.94, y0 + 0.03, y1 - 0.03, m(3.6), (222, 212, 186), roof, trim=stone, glass=PANE, floors=((m(1.0), m(2.6)),), n=1, w=0.050, rise=m(1.5), over=0.020, nside=1)
    S += [chimney(rot, x, 0.50, m(8.6), m(11.0), (160, 82, 66)) for x in (0.26, 0.72)] + [track_board(rot, 0.41, 0.57, y0 - 0.026, m(3.4), m(4.2))]
    return S + base(rot)


def krimice(rot, snow):
    """Plzeň-Křimice (album 12086): a big villa in ochre-yellow plaster with fields of dark brown brick between the windows, two storeys and an attic under a grey roof with cut-off gables, a long low waiting hall with an orange-red roof"""
    O, B, roof, y0, y1, H = (238, 194, 96), (112, 64, 52), tiles((138, 134, 128)), 0.32, 0.70, m(7.4)

    def fields(ctx, out):
        v = np.abs(ctx.n[:, 2]) < 0.5
        keep = np.abs(out - np.array(O, float)).max(axis=1) < 8
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        low = (ctx.z > m(0.8)) & (ctx.z < m(3.3))
        up = (ctx.z > m(4.4)) & (ctx.z < m(6.2)) & (np.mod(s, 0.105) > 0.030)
        out = np.where((keep & v & (low | up))[:, None], np.array(B, float) + (ctx.n1[:, None] - 0.5) * 10, out)
        return brick_rows(B)(ctx, out)
    kw = dict(trim=(150, 74, 56), glass=PANE, socle=(148, 142, 134), socle_z=m(0.8), frame=0.005)
    S = block(rot, snow, 0.12, 0.60, y0, y1, H, O, roof, floors=FL2, xs=(0.18, 0.28, 0.44, 0.54), w=0.044, shape=None, nside=2, extra=fields, **kw)
    gab = lambda ctx: attic(0.36, H + m(1.5), w=0.030, h=m(1.2), trim=(150, 74, 56))(ctx, flat(O, 6)(ctx))
    S += clipped_roof(rot, snow, 0.12, 0.60, y0, y1, H, m(4.6), gab, roof, over=0.034, at=0.62, depth=0.10)
    S += block(rot, snow, 0.60, 0.97, y0 + 0.05, y1 - 0.05, m(3.8), (240, 214, 150), REDT, trim=(150, 74, 56), glass=PANE, floors=((m(1.0), m(2.7)),), n=4, w=0.046, rise=m(2.0), over=0.026, nside=1, socle=(148, 142, 134), socle_z=m(0.6))
    S += [chimney(rot, 0.36, 0.44, m(11.2), m(13.6), (168, 92, 72)), track_board(rot, 0.28, 0.44, y0 - 0.001, m(3.4), m(4.2))]
    return S + base(rot)


def blizejov(rot, snow):
    """Blížejov: lemon yellow with white corner blocks and rich white window frames, the gables clad in ochre-brown boards with a carved ornament under the ridge, dark brown tiles (photo Blížejov nádraží 2024)"""
    L, W, y0, y1, H, G = (246, 226, 74), (250, 250, 246), 0.33, 0.69, m(7.4), m(7.6)
    wood = lambda z0: (lambda ctx: paint(planks((172, 122, 48))(ctx), (ctx.z > z0 + m(1.9)) & (np.mod(ctx.x * 60 + ctx.y * 60 + ctx.z, 2.2) < 1.0), (118, 78, 34)))
    kw = dict(trim=W, glass=PANE, floors=FL2, w=0.040, socle=(168, 164, 156), socle_z=m(0.7), frame=0.012, bands=((m(3.6), m(4.0), W), (H - m(0.35), H, W)))
    S = block(rot, snow, 0.12, 0.88, y0, y1, H, L, BROWNT, xs=(0.18, 0.27, 0.73, 0.82), shape=None, nside=2, extra=corners(0.12, 0.88, W, 0.018, ya=y0, yb=y1), **kw)
    S += end_gables(rot, snow, 0.12, 0.88, y0, y1, H, m(3.2), wood(H), BROWNT, 0.040, side_attic(0.51, H + m(1.0), trim=W))
    S += block(rot, snow, 0.35, 0.65, y0 - 0.03, y1 + 0.03, G, L, BROWNT, xs=(0.42, 0.50, 0.58), shape="y", rise=m(2.8), over=0.040, nside=0, extra=corners(0.35, 0.65, W, 0.018),
               gable=lambda ctx, out: attic(0.5, G + m(0.9), trim=W, w=0.026)(ctx, wood(G)(ctx)), **kw)
    S += [chimney(rot, x, 0.51, m(9.0), m(11.6), (170, 92, 70)) for x in (0.24, 0.76)] + [track_board(rot, 0.41, 0.59, y0 - 0.031, m(3.4), m(4.2))]
    return S + base(rot)


def radnice(rot, snow):
    """Radnice (album 12143): a tall house in pale yellow with white corner blocks and bands under one very broad flat gable, seven window axes, a thin flat cream canopy that runs on over an open waiting hall to a low annex"""
    Y, y0, y1, H = (246, 222, 142), 0.34, 0.70, m(8.2)
    fl = ((m(1.0), m(2.8)), (m(4.6), m(6.1)), (m(7.0), m(7.9)))
    S = block(rot, snow, 0.06, 0.62, y0, y1, H, Y, BROWNT, trim=WHITE, glass=PANE, floors=fl, n=7, w=0.034, socle=(120, 104, 96), socle_z=m(0.6), frame=0.006, bands=((m(3.7), m(4.1), WHITE), (m(6.5), m(6.8), WHITE)), shape="y", rise=m(2.6), over=0.034,
              nside=3, extra=corners(0.06, 0.62, WHITE, 0.018, ya=y0, yb=y1), gable=attic(0.34, H + m(0.8), trim=WHITE, w=0.05, h=m(0.7)))
    S += [rot.solid(box(0.04, 0.96, y0 - 0.115, y0 + 0.01, m(3.5), m(3.9)), (244, 236, 208), snow=True), rot.solid(box(0.62, 0.96, y0, y1 - 0.06, m(3.5), m(3.9)), (244, 236, 208), snow=True), rot.solid(box(0.62, 0.82, y1 - 0.09, y1 - 0.07, 0, m(3.5)), (238, 214, 140))]
    S += block(rot, snow, 0.82, 0.96, y0 + 0.02, y1 - 0.07, m(3.4), (240, 210, 120), GREYS, trim=WHITE, glass=PANE, floors=((m(1.2), m(2.5)),), n=1, w=0.06, shape=None, nside=1)
    S += [rot.solid(box(x - 0.008, x + 0.008, y0 - 0.108, y0 - 0.092, 0, m(3.5)), (240, 226, 178)) for x in (0.08, 0.30, 0.62, 0.78, 0.94)]
    S += [chimney(rot, 0.20, 0.52, m(9.0), m(12.4), (176, 88, 66)), track_board(rot, 0.26, 0.42, y0 - 0.001, m(4.1), m(4.6) + 1.4)]
    return S + base(rot)


def pacejov(rot, snow):
    """Pačejov: light yellow with cream strips and wine-red roof edges, a three-storey part with its gable to the tracks and a two-storey wing across, dark red windows, the name in letters (photo Pačejov, nádraží, 2024)"""
    Y, C, roof, y0, y1 = (246, 224, 150), (252, 242, 214), sheet_metal((150, 44, 60)), 0.32, 0.70
    kw = dict(trim=(150, 60, 62), glass=PANE, socle=(170, 160, 148), socle_z=m(0.6), frame=0.004)
    S = block(rot, snow, 0.14, 0.62, y0 + 0.04, y1 - 0.02, m(7.0), Y, roof, floors=FL2, xs=(0.20, 0.30, 0.40, 0.50), w=0.040, rise=m(2.2), over=0.034, nside=2, extra=corners(0.14, 0.62, C, 0.016, ya=y0 + 0.04, yb=y1 - 0.02), bands=((m(3.6), m(3.9), C),), **kw)
    S += block(rot, snow, 0.58, 0.86, y0 - 0.02, y1 + 0.02, m(9.6), Y, roof, floors=FL3, xs=(0.66, 0.78), w=0.038, shape="y", rise=m(2.6), over=0.036, nside=2, extra=corners(0.58, 0.86, C, 0.018, ya=y0 - 0.02, yb=y1 + 0.02), bands=((m(3.6), m(3.9), C),), **kw)
    S += [track_board(rot, 0.28, 0.44, y0 + 0.039, m(3.3), m(4.1)), chimney(rot, 0.32, 0.52, m(8.8), m(11.0), (168, 92, 74))]
    return S + base(rot)


def plasy_tower(rot, snow):
    """Plasy, the water tower (album 12317): a square block of dark red brick with sand-coloured corner strips and two round-arched doors, on it a whole floor of dark red-brown upright boards under a low roof with two brick chimneys, at its
    foot a tiny snack hut with a red-brown tent roof"""
    B, S_, W, x0, x1, y0, y1 = (164, 78, 62), (226, 196, 140), (94, 48, 40), 0.24, 0.72, 0.30, 0.68

    def brick(ctx):
        out = brick_rows(B)(ctx, flat(B, 9)(ctx))
        f = np.abs(ctx.n[:, 1]) > 0.7
        s = np.where(f, np.minimum(np.abs(ctx.x - x0), np.abs(ctx.x - x1)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
        out = paint(out, (s < 0.022) | (f & (np.abs(ctx.x - 0.48) < 0.020)) | (ctx.z > m(7.4)), S_)
        for c in (0.36, 0.60):
            d = np.hypot((ctx.x - c) * TW, (ctx.z - m(2.1)) * ZW)
            inside = ((np.abs(ctx.x - c) < 0.034) & (ctx.z < m(2.1))) | (d < 0.034 * TW)
            ring = ((np.abs(ctx.x - c) < 0.052) & (ctx.z < m(2.1))) | (d < 0.052 * TW)
            out = paint(paint(out, f & ring & (ctx.z > m(1.4)), S_), f & inside, (84, 52, 42))
        return paint(out, ctx.z < m(0.5), (140, 128, 116))
    S = [rot.solid(box(x0, x1, y0, y1, 0, m(7.8)), mat=brick), rot.solid(box(x0 - 0.008, x1 + 0.008, y0 - 0.008, y1 + 0.008, m(7.8), m(11.0)), mat=lambda ctx: paint(planks(W)(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.abs(ctx.x - 0.48) - 0.12) < 0.018) & (np.abs(ctx.z - m(9.6)) < m(0.6)), (52, 30, 28)))]
    S.append(rot.solid(gable_prism(x0 - 0.04, x1 + 0.04, y0 - 0.04, y1 + 0.04, m(10.9), m(12.2), "x"), mat=season_snow(tiles((116, 92, 84)), snow, 0.5)))
    S += [chimney(rot, x, 0.49, m(11.2), m(14.0), (170, 86, 66)) for x in (0.40, 0.62)]
    S += [rot.solid(box(0.80, 0.94, 0.40, 0.56, 0, m(2.3)), (232, 216, 178)), rot.solid(hip_prism(0.775, 0.965, 0.375, 0.585, m(2.3), m(4.0)), mat=season_snow(tiles((176, 88, 62)), snow, 0.5))]
    return S + base(rot)


def kozolupy(rot, snow):
    """Kozolupy (album 12088): cream with ochre strips, a three-storey gabled block and a two-storey wing under red-brown roofs, at both ends flat pavilions of the 1950s with large windows in ochre frames, the old name in dark red letters"""
    C, O, roof, y0, y1 = (250, 240, 200), (226, 178, 70), tiles((146, 72, 58)), 0.34, 0.68
    kw = dict(trim=O, glass=PANE, socle=(120, 112, 104), socle_z=m(0.7), frame=0.006)
    S = block(rot, snow, 0.28, 0.66, y0, y1, m(7.0), C, roof, floors=FL2, xs=(0.34, 0.42, 0.50, 0.58), w=0.036, rise=m(2.2), over=0.026, nside=0, bands=((m(3.7), m(4.0), O),), extra=corners(0.28, 0.66, O, 0.014, ya=y0, yb=y1), **kw)
    S += block(rot, snow, 0.62, 0.82, y0 - 0.02, y1 + 0.02, m(9.4), C, roof, floors=FL3, xs=(0.68, 0.76), w=0.032, shape="y", rise=m(2.4), over=0.028, nside=2, bands=((m(3.7), m(4.0), O),), extra=corners(0.62, 0.82, O, 0.016, ya=y0 - 0.02, yb=y1 + 0.02), **kw)
    for a, b in ((0.03, 0.28), (0.82, 0.97)):
        S += block(rot, snow, a, b, y0 - 0.04, y1 + 0.03, m(5.0), C, GREYS, floors=((m(1.0), m(2.9)),), n=3 if b < 0.5 else 1, w=0.055, shape="flat", nside=2, bands=((m(3.5), m(3.75), O),), extra=lambda ctx, out: paint(out, seen(ctx, "W") & (np.abs(ctx.z - m(4.4)) < 0.9) & (np.mod(ctx.y, 0.030) < 0.019) & (np.abs(ctx.y - 0.5) < 0.12), (170, 44, 48)), **kw)
    S.append(track_board(rot, 0.09, 0.23, y0 - 0.041, m(4.0), m(4.8)))
    return S + base(rot)


def oselin(rot, snow):
    """Ošelín (album 12101), new with the corridor: a long low house under one sloping roof with a dark red-brown edge, a coral-red wall with white doors to the tracks, dark red-brown boards, a white end with the name in letters, a small flat tower"""
    R, y0, y1 = (214, 92, 74), 0.36, 0.66

    def wall(ctx):
        out = flat((240, 240, 236), 5)(ctx)
        n = np.abs(ctx.n[:, 1]) > 0.7
        out = np.where((n & (ctx.x < 0.70))[:, None], flat(R, 7)(ctx), out)
        out = np.where((n & (ctx.x < 0.34))[:, None], planks((128, 58, 48))(ctx), out)
        out = paint(out, n & (ctx.x > 0.36) & (ctx.x < 0.68) & (np.mod(ctx.x - 0.36, 0.080) < 0.036) & (ctx.z < m(2.3)), (246, 246, 244))
        out = paint(out, n & (ctx.x > 0.10) & (ctx.x < 0.30) & (ctx.z > m(1.0)) & (ctx.z < m(2.4)) & (np.mod(ctx.x, 0.05) > 0.008), PANE)
        out = paint(out, n & (ctx.x > 0.735) & (ctx.x < 0.915) & (np.abs(ctx.z - m(2.7)) < 1.1) & (np.mod(ctx.x, 0.028) < 0.019), (196, 60, 52))
        return paint(out, ctx.z < 0.9, (150, 146, 140))

    def slope(p):
        z = p[2] / ZW
        t = m(3.3) + m(1.2) * np.clip((0.70 - p[1] / TW) / 0.40, 0, 1)
        d = np.maximum(np.maximum((0.05 - p[0] / TW) * TW, (p[0] / TW - 0.95) * TW), np.maximum((0.27 - p[1] / TW) * TW, (p[1] / TW - 0.70) * TW))
        return np.maximum(d, np.maximum(t - z, z - t - m(0.4)) * ZW * 0.8)
    S = [rot.solid(box(0.08, 0.93, y0, y1, 0, m(3.7)), mat=wall), rot.solid(slope, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((156, 152, 148), 6)(ctx), np.array((112, 52, 44), float)), snow=True),
         rot.solid(box(0.50, 0.68, 0.46, 0.62, m(3.6), m(6.0)), mat=lambda ctx: np.where((ctx.x > 0.60)[:, None], np.array((238, 238, 234), float), np.array(R, float))), rot.solid(box(0.495, 0.685, 0.455, 0.625, m(6.0), m(6.2)), (170, 168, 162), snow=True)]
    return S + base(rot)


def hamry(rot, snow):
    """Hamry-Hojsova Stráž (album 12154): a mountain villa in pale pink with darker bands, two storeys, brown windows, a big hipped red-brown roof with a small eight-sided turret, beside it a low part with a carved dark timber porch and a
    small pavilion"""
    P, D, W, roof, y0, y1 = (250, 204, 192), (232, 152, 142), (104, 66, 52), tiles((128, 62, 56)), 0.32, 0.70
    kw = dict(trim=(226, 150, 140), glass=(74, 56, 52), socle=(148, 142, 136), socle_z=m(0.8), frame=0.005)
    S = block(rot, snow, 0.52, 0.94, y0, y1, m(7.2), P, roof, floors=FL2, xs=(0.60, 0.73, 0.86), w=0.070, shape="hip", rise=m(3.6), ridge=0.25, over=0.040, nside=2, bands=((m(3.6), m(3.9), D), (m(6.7), m(7.2), D)), mullion=0.010, **kw)
    S += [rot.solid(lambda p: sd_cyl_z(p, 0.84, y0 + 0.06, 0.055, m(6.4), m(9.6)), mat=lambda ctx: paint(flat(P, 5)(ctx), (np.abs(ctx.z - m(8.8)) < m(0.5)) & (np.mod(np.arctan2(ctx.y - y0 - 0.06, ctx.x - 0.84), 0.785) > 0.25), (74, 56, 52)))]

    def cap(p):
        z = p[2] / ZW
        r = 0.072 * (1 - np.clip((z - m(9.6)) / m(2.2), 0, 1)) * TW
        return np.maximum(np.hypot(p[0] - 0.84 * TW, p[1] - (y0 + 0.06) * TW) - r, (m(9.6) - z) * ZW) * 0.8
    S.append(rot.solid(cap, mat=season_snow(roof, snow, 0.4)))
    S += block(rot, snow, 0.20, 0.52, y0 + 0.08, y1 - 0.03, m(3.7), P, roof, floors=((m(0.9), m(2.6)),), n=3, w=0.050, rise=m(2.2), over=0.0, nside=0, **kw)
    S += track_roof(rot, 0.20, 0.52, y0 + 0.08, m(3.7), depth=0.11, sheet=(128, 62, 56), post=W, n=4, drop=0.7)
    S.append(rot.solid(box(0.20, 0.52, y0 - 0.026, y0 - 0.016, m(2.5), m(3.0)), mat=lambda ctx: paint(planks(W)(ctx), np.mod(ctx.x, 0.080) < 0.018, (150, 98, 70))))
    S += block(rot, snow, 0.05, 0.21, y0, y1 - 0.06, m(3.8), P, roof, floors=((m(1.1), m(2.8)),), xs=(0.13,), w=0.090, shape="hip", rise=m(2.2), over=0.026, nside=1, mullion=0.012, **kw)
    S += [chimney(rot, 0.68, 0.52, m(10.0), m(12.4), (222, 170, 158)), track_board(rot, 0.56, 0.70, y0 - 0.001, m(3.5), m(4.3))]
    return S + base(rot)


def flat_1970s(wall, edge, upper=6):
    def model(rot, snow):
        """The flat station of the 1970s: a smooth two-storey box with a row of large square windows upstairs, beside it a long low hall with a glass front under a thin flat canopy that comes far forward on steel posts (Stod, album 12186;
        photo Chlumčany u Dobřan, nádraží, 2022)"""
        y0, y1 = 0.36, 0.72

        def house(ctx):
            out = flat(wall, 6)(ctx)
            f = np.abs(ctx.n[:, 1]) > 0.7
            u = np.mod(ctx.x - 0.10, 0.40 / upper)
            out = paint(out, f & (ctx.x > 0.10) & (ctx.x < 0.50) & (u > 0.011) & (u < 0.40 / upper - 0.011) & (ctx.z > m(4.6)) & (ctx.z < m(6.3)), (96, 112, 124))
            out = paint(out, f & (ctx.x > 0.12) & (ctx.x < 0.50) & (np.mod(ctx.x, 0.075) > 0.012) & (ctx.z > m(0.6)) & (ctx.z < m(2.9)), (70, 82, 92))
            side_ = (np.abs(ctx.n[:, 0]) > 0.7) & (np.mod(ctx.y - y0, 0.12) > 0.055) & (np.abs(ctx.z - m(5.4)) < m(0.8))
            return paint(out, side_, (96, 112, 124))

        def hall(ctx):
            out = flat(wall, 6)(ctx)
            f = np.abs(ctx.n[:, 1]) > 0.7
            out = paint(out, f & (ctx.z > m(0.5)) & (ctx.z < m(2.9)), (74, 92, 102))
            return paint(out, f & (np.mod(ctx.x, 0.065) < 0.009) & (ctx.z < m(2.9)), (188, 188, 182))
        S = [rot.solid(box(0.06, 0.54, y0, y1, 0, m(7.4)), mat=house), gutter(rot, 0.055, 0.545, y0 - 0.005, y1 + 0.005, m(7.4), m(0.4), edge), flat_roof(rot, 0.055, 0.545, y0 - 0.005, y1 + 0.005, m(7.8) - 0.2, (142, 140, 134)),
             rot.solid(box(0.54, 0.97, y0 + 0.03, y1 - 0.06, 0, m(3.4)), mat=hall), rot.solid(box(0.03, 0.98, y0 - 0.12, y0 + 0.02, m(3.3), m(3.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((158, 156, 150), 6)(ctx), np.array(edge, float)), snow=True),
             rot.solid(box(0.54, 0.98, y0 + 0.02, y1 - 0.05, m(3.3), m(3.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((158, 156, 150), 6)(ctx), np.array(edge, float)), snow=True)]
        S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y0 - 0.095, 0.006, 0, m(3.3)), (120, 122, 122)) for x in (0.08, 0.26, 0.44, 0.62, 0.80, 0.95)]
        S.append(track_board(rot, 0.62, 0.78, y0 - 0.122, m(3.9), m(4.8)))
        return S + base(rot)
    return model


MODELS = {"plk_blovice": blovice, "plk_holoubkov": holoubkov, "plk_karizek": karizek, "plk_pnovany": pnovany, "plk_horni_briza": horni_briza, "plk_krimice": krimice, "plk_blizejov": blizejov, "plk_radnice": radnice, "plk_pacejov": pacejov,
          "plk_plasy_tower": plasy_tower, "plk_kozolupy": kozolupy, "plk_oselin": oselin, "plk_hamry": hamry, "plk_flat_pink": flat_1970s((226, 158, 146), (120, 122, 120)), "plk_flat_beige": flat_1970s((232, 214, 176), (122, 98, 76), 7)}

"""Station houses of the Karlovarský kraj on stationkit.py: the ordinary ones that repeat (group Stations), in the skins seen. After the list of the Karlovarský timetable session of 28 December 2026 (stations_rail.md, nos. 14, 19, 22, 23)
and the albums of atlasdrah.net named there, which were looked at only. Frame of stations.py: x along the track, street at large y, platforms at small y."""
from __future__ import annotations

import numpy as np

from core import TW, ZW
from stationkit import apron, block, chimney, paint, track_roof
from stations import box
from stations_hkk import corners
from stations_pak import track_board
from stations_regular import PANE, STREET, TRACK, attic, end_gables, planks, side_attic
from village import flat, m, sheet_metal, tiles

WHITE = (248, 248, 244)
FL2 = ((m(1.0), m(2.8)), (m(4.7), m(6.3)))


def pavilion_house(wall, trim, roof, sheet, post, glass=PANE, socle=(178, 172, 160), chim=(176, 112, 92), corner=True, gable=None):
    def model(rot, snow):
        """No. 14, the house of the line Karlovy Vary - Mariánské Lázně of 1898: a plain two-storey block of six axes with its eaves to the track, before its ground floor a pent roof on thin posts over the whole length, at each end a low square
        pavilion that carries the same roof on (Teplá, Loket, Karlovy Vary-Březová, Vlkovice)"""
        y0, y1, H = 0.35, 0.69, m(7.3)
        cs = corners(0.20, 0.80, trim, 0.016, ya=y0, yb=y1) if corner else None
        kw = dict(trim=trim, glass=glass, socle=socle, socle_z=m(0.6), frame=0.007)
        S = block(rot, snow, 0.20, 0.80, y0, y1, H, wall, roof, floors=FL2, n=6, w=0.040, shape=None, nside=2, extra=cs, bands=((m(3.7), m(4.0), trim),), **kw)
        S += end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(2.5), gable or wall, roof, 0.030, side_attic(0.52, H + m(0.9), trim=trim))
        for a, b in ((0.03, 0.20), (0.80, 0.97)):
            S += block(rot, snow, a, b, y0 - 0.085, y1 - 0.09, m(3.5), wall, roof, floors=((m(1.0), m(2.5)),), n=2, w=0.036, shape="x", rise=m(1.1), over=0.014, nside=1, extra=corners(a, b, trim, 0.012) if corner else None, **kw)
        S += track_roof(rot, 0.19, 0.81, y0, m(3.9), depth=0.125, sheet=sheet, post=post, n=6, drop=0.8)
        S += [chimney(rot, x, 0.52, m(9.0), m(10.9), chim) for x in (0.30, 0.44, 0.58, 0.72)] + [track_board(rot, 0.42, 0.58, y0 - 0.128, m(2.9), m(3.7))]
        return S + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def twin_veranda(wall, low, trim, roof, sheet, post, arches=None, glass=PANE, caps=None, boxes=False, rounds=False):
    def model(rot, snow):
        """No. 22, the house of the old main line: a two-storey middle with its eaves to the track between two three-storey end blocks whose flat gables with wide eaves face the track, along the whole ground floor a veranda on iron posts
        (Kynšperk nad Ohří, Merklín, Ostrov nad Ohří, Stráž nad Ohří, Tršnice, Dasnice)"""
        y0, y1, H, E = 0.36, 0.70, m(7.3), m(8.7)

        def dress(xa, xb):
            cs = corners(xa, xb, trim, 0.018, pitch=m(0.9) if arches else None)

            def f(ctx, out):
                v = np.abs(ctx.n[:, 2]) < 0.5
                keep = np.abs(out - np.array(wall, float)).max(axis=1) < 7
                out = np.where((keep & v & (ctx.z < m(3.7)))[:, None], np.array(low, float) + (ctx.n1[:, None] - 0.5) * 5, out)
                if arches:
                    n = np.abs(ctx.n[:, 1]) > 0.7
                    u = np.mod(ctx.x - xa, 0.088) - 0.044
                    d = np.hypot(u * TW, (ctx.z - m(2.4)) * ZW)
                    out = paint(out, n & (ctx.z >= m(2.4)) & (d < 0.031 * TW) & (d > 0.021 * TW), arches)
                if caps:
                    n = np.abs(ctx.n[:, 1]) > 0.7
                    out = paint(out, n & (np.abs(ctx.z - m(6.7)) < 0.5) & (np.mod(ctx.x - xa, 0.088) > 0.020) & (np.mod(ctx.x - xa, 0.088) < 0.068), caps)
                return cs(ctx, out)
            return f
        bands = ((m(3.7), m(4.0), trim),)
        kw = dict(trim=WHITE if glass == PANE else trim, glass=glass, socle=(168, 162, 152), socle_z=m(0.6), frame=0.006, bands=bands)
        S = block(rot, snow, 0.28, 0.72, y0, y1, H, wall, roof, floors=FL2, xs=(0.325, 0.413, 0.50, 0.587, 0.675), nside=0, w=0.036, rise=m(2.4), over=0.02, extra=dress(0.28, 0.72), **kw)
        for c in (0.17, 0.83):
            def gab(ctx, out, c=c):
                if rounds:
                    d = np.hypot((ctx.x - c) * TW, (ctx.z - E - m(0.9)) * ZW)
                    on = np.abs(ctx.n[:, 1]) > 0.7
                    return paint(paint(out, on & (d < 2.6), WHITE), on & (d < 1.7), PANE)
                return attic(c, E + m(0.9), trim=kw["trim"], w=0.026, h=m(0.8), col=glass)(ctx, out)
            S += block(rot, snow, c - 0.125, c + 0.125, y0 - 0.02, y1 + 0.02, E, wall, roof, floors=FL2, xs=(c - 0.052, c + 0.052), nside=3, w=0.036, shape="y", rise=m(2.2), over=0.040, gable=gab, extra=dress(c - 0.125, c + 0.125), **kw)
        S += track_roof(rot, 0.03, 0.97, y0 - 0.02, m(4.0), depth=0.130, sheet=sheet, post=post, n=7, drop=0.7)
        if boxes:
            S += [rot.solid(box(a, b, y0 - 0.145, y0 - 0.02, 0, m(3.3)), mat=lambda ctx: np.where(((np.mod(ctx.x + ctx.y, 0.026) < 0.006) | (np.mod(ctx.z, m(0.9)) < 0.8) | (ctx.z < m(0.9)))[:, None], np.array((236, 234, 228), float), np.array((150, 172, 182), float))) for a, b in ((0.05, 0.16), (0.84, 0.95))]
        S += [chimney(rot, x, 0.53, m(8.8), m(10.9), (176, 104, 82)) for x in (0.38, 0.50, 0.62)] + [track_board(rot, 0.42, 0.58, y0 - 0.152, m(3.0), m(3.8))]
        return S + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def tall_middle(wall, trim, roof, glass=PANE, socle=(150, 142, 132), low=None, veranda=None, vsheet=(150, 74, 56)):
    def model(rot, snow):
        """No. 19, the compact tall house of the lines Rakovník - Bečov and Tršnice - Luby: two full storeys and a third in the roof, five axes, the three middle ones under one broad flat gable to the track with a small round panel at its top
        (Toužim, Chyše, Žlutice, Luby u Chebu)"""
        y0, y1, H, G = 0.33, 0.71, m(7.7), m(9.7)

        def dress(xa, xb, side_):
            cs = corners(xa, xb, trim, 0.015, ya=y0, yb=y1) if side_ else corners(xa, xb, trim, 0.013)

            def f(ctx, out):
                if low is not None:
                    keep = np.abs(out - np.array(wall, float)).max(axis=1) < 7
                    out = np.where((keep & (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.9)))[:, None], np.array(low, float) + (ctx.n1[:, None] - 0.5) * 5, out)
                return cs(ctx, out)
            return f
        kw = dict(trim=trim, glass=glass, socle=socle, socle_z=m(0.9), frame=0.006, bands=((m(3.8), m(4.1), trim), (m(7.2), m(7.5), trim)))
        S = block(rot, snow, 0.20, 0.80, y0, y1, H, wall, roof, floors=FL2, xs=(0.255, 0.745), nside=2, w=0.042, shape=None, extra=dress(0.20, 0.80, True), **kw)
        S += end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(3.6), wall, roof, 0.036, side_attic(0.52, H + m(1.3), trim=trim, col=glass, w=0.040))

        def panel(ctx, out):
            d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - G - m(1.5)) * ZW)
            on = np.abs(ctx.n[:, 1]) > 0.7
            return paint(paint(out, on & (d < 2.4), trim), on & (d < 1.4), tuple(int(v * 0.86) for v in wall))
        S += block(rot, snow, 0.315, 0.685, y0 - 0.02, y1 + 0.02, G, wall, roof, floors=FL2 + ((m(8.1), m(9.4)),), xs=(0.39, 0.50, 0.61), nside=0, w=0.042, shape="y", rise=m(2.7), over=0.038, extra=dress(0.315, 0.685, False), gable=panel, **kw)
        S += [chimney(rot, x, 0.52, m(10.8), m(12.8), (168, 92, 72)) for x in (0.28, 0.72)]
        if veranda:
            S += track_roof(rot, 0.14, 0.86, y0 - 0.02, m(4.1), depth=0.130, sheet=vsheet, post=veranda, n=5, drop=0.6)
        S.append(track_board(rot, 0.41, 0.59, y0 - (0.152 if veranda else 0.021), m(3.1) if veranda else m(3.7), m(3.9) if veranda else m(4.5)))
        return S + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def head_and_wing(wall, trim, roof, post, shingles=None):
    def model(rot, snow):
        """No. 23, the house of the Ore Mountains line: a two-storey head with its gable to the track and beside it a one-storey wing with an open veranda on timber posts and a small gable at its far end, wide eaves, dark blue-grey sheet
        roofs; the weather side clad in shingles (Pernink, Horní Blatná, Nové Hamry)"""
        y0, y1, H = 0.30, 0.72, m(7.0)
        kw = dict(trim=trim, glass=PANE, socle=(140, 136, 130), socle_z=m(0.7), frame=0.007)

        def side_(ctx, out):
            out = corners(0.56, 0.90, trim, 0.016, ya=y0, yb=y1)(ctx, out)
            if shingles is None:
                return out
            on = ctx.n[:, 0] > 0.7
            sh = flat(shingles, 12)(ctx)
            sh = np.where(((np.mod(ctx.z, 1.1) < 0.3) | (np.mod(ctx.y + 0.01 * np.floor(ctx.z / 1.1), 0.022) < 0.004))[:, None], sh - 26, sh)
            return np.where((on & (ctx.z > m(1.0)))[:, None], sh, out)
        S = block(rot, snow, 0.56, 0.90, y0, y1, H, wall, roof, floors=FL2, xs=(0.625, 0.73, 0.835), nside=3, w=0.042, shape="y", rise=m(3.4), over=0.044, gable=attic(0.73, H + m(1.3), trim=trim, w=0.034, h=m(0.9)), extra=side_, **kw)
        S += block(rot, snow, 0.20, 0.56, y0 + 0.10, y1 - 0.02, m(3.5), wall, roof, floors=((m(1.0), m(2.6)),), n=4, w=0.044, nside=0, shape=None, **kw)
        S += end_gables(rot, snow, 0.20, 0.57, y0 + 0.10, y1 - 0.02, m(3.5), m(2.5), wall, roof, 0.0)
        S += block(rot, snow, 0.06, 0.24, y0 + 0.01, y1 - 0.02, m(3.5), wall, roof, floors=((m(1.0), m(2.6)),), n=1, w=0.060, nside=2, shape="y", rise=m(2.6), over=0.036, extra=corners(0.06, 0.24, trim, 0.013), **kw)
        S += track_roof(rot, 0.24, 0.56, y0 + 0.10, m(3.6), depth=0.110, sheet=(98, 108, 122), post=post, n=4, drop=0.5)
        S.append(rot.solid(box(0.25, 0.55, y0 + 0.004, y0 + 0.012, m(0.2), m(1.1)), mat=lambda ctx: paint(planks(post)(ctx), np.mod(ctx.x, 0.075) < 0.030, (168, 158, 140))))
        S += [chimney(rot, 0.73, 0.56, m(9.4), m(11.6), (186, 180, 172)), track_board(rot, 0.65, 0.81, y0 - 0.001, m(3.4), m(4.2))]
        return S + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


BLACK, SLATE = tiles((74, 74, 80), dark=0.86), sheet_metal((104, 114, 128))
MODELS = {
    "kvk_pavilion_yellow": pavilion_house((248, 212, 92), WHITE, sheet_metal((92, 98, 104)), (150, 72, 54), (136, 52, 44)),
    "kvk_pavilion_cream": pavilion_house((244, 234, 204), (232, 222, 194), sheet_metal((106, 110, 116)), (112, 116, 120), (108, 44, 44), glass=(112, 46, 44)),
    "kvk_pavilion_white": pavilion_house((246, 236, 190), WHITE, BLACK, (64, 66, 72), (92, 74, 60)),
    "kvk_pavilion_ochre": pavilion_house((216, 156, 70), (196, 134, 58), tiles((112, 78, 68), dark=0.86), (106, 80, 68), (98, 70, 54), glass=(92, 64, 48), corner=False),
    "kvk_twin_lemon": twin_veranda((244, 220, 128), (232, 184, 74), (222, 164, 56), sheet_metal((92, 96, 102)), (96, 102, 106), (92, 72, 64), arches=(204, 142, 44)),
    "kvk_twin_yellow": twin_veranda((250, 212, 92), (246, 204, 84), (250, 240, 206), sheet_metal((104, 106, 108)), (128, 136, 128), (92, 54, 46), glass=(108, 50, 44)),
    "kvk_twin_greybeige": twin_veranda((216, 208, 192), (208, 200, 184), (246, 242, 230), sheet_metal((92, 100, 98)), (84, 98, 96), (84, 96, 94)),
    "kvk_twin_white": twin_veranda((240, 228, 206), (232, 214, 172), (182, 116, 98), sheet_metal((82, 86, 92)), (78, 82, 86), (72, 74, 78), arches=(168, 92, 74), caps=(134, 66, 56)),
    "kvk_twin_greygreen": twin_veranda((198, 208, 200), (190, 200, 192), (248, 250, 248), tiles((92, 82, 78), dark=0.86), (96, 92, 90), (92, 88, 86), rounds=True),
    "kvk_twin_orange": twin_veranda((222, 146, 74), (238, 218, 176), (196, 118, 60), tiles((134, 122, 114), dark=0.86), (134, 122, 112), (138, 98, 72), boxes=True),
    "kvk_tall_lemon": tall_middle((248, 226, 118), (252, 250, 236), tiles((150, 72, 58), dark=0.86)),
    "kvk_tall_white": tall_middle((242, 236, 220), (226, 216, 196), tiles((122, 62, 54), dark=0.86), glass=(84, 60, 52), socle=(132, 126, 120)),
    "kvk_tall_orange": tall_middle((246, 184, 78), WHITE, sheet_metal((92, 96, 102)), low=(238, 234, 222), veranda=(128, 44, 42)),
    "kvk_head_yellow": head_and_wing((248, 228, 140), WHITE, SLATE, (134, 92, 58), shingles=(196, 136, 72)), "kvk_head_orange": head_and_wing((242, 176, 84), (248, 228, 186), SLATE, (112, 80, 60)),
}

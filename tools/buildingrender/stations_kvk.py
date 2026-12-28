"""Station houses of the Karlovarský kraj on stationkit.py: the ordinary ones that repeat (group Stations), in the skins seen, and the big stations in pieces (group StationsKVK). After the list of the Karlovarský timetable session of 28 December 2026 (stations_rail.md, nos. 14, 19, 22, 23)
and the albums of atlasdrah.net named there, which were looked at only. Frame of stations.py: x along the track, street at large y, platforms at small y."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, board, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter
from stations_olk import flat_roof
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


# ----------------------------------------------------------------- Cheb
BRICK, SAND_T, REDBR = (142, 64, 52), (232, 206, 138), (128, 58, 46)


def cheb_tower(rot, snow):
    """Cheb (Josef Danda, 1962), the seven-storey block set end-on to the square: dark red-brown brick, its narrow front without windows, a blue-white clock at the top, a metal sculpture and the blue board, on two thick pale columns before
    the glass entrance; the long sides rows of windows between narrow brick ribs; a flat roof with a thin edge and white letters (photos Cheb vlakové nádraží 1; Cheb, nádraží, čelně; album 10990, 16 and 17)"""
    x0, x1, y0, y1, H = 0.32, 0.68, 0.16, 0.74, m(18.6)

    def brick(ctx):
        out = flat(BRICK, 9)(ctx)
        out = np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], out - 9, out)
        long_ = np.abs(ctx.n[:, 0]) > 0.7
        inn = long_ & (ctx.y > y0 + 0.07) & (ctx.y < y1 - 0.07) & (ctx.z > m(4.6)) & (ctx.z < H - m(1.4))
        u, v = np.mod(ctx.y - y0 - 0.07, 0.0400), np.mod(ctx.z - m(4.6), m(2.1))
        out = paint(out, inn & (u > 0.011) & (v > m(0.8)), (70, 84, 98))
        out = paint(out, inn & (u > 0.011) & (v <= m(0.8)), (198, 172, 140))
        n = ctx.n[:, 1] < -0.7                                          # towards the tracks the same rows of windows
        w = n & (ctx.x > x0 + 0.05) & (ctx.x < x1 - 0.05) & (ctx.z > m(6.5)) & (ctx.z < H - m(1.4))
        ux = np.mod(ctx.x - x0 - 0.05, 0.0433)
        out = paint(out, w & (ux > 0.011) & (v > m(0.8)), (70, 84, 98))
        out = paint(out, w & (ux > 0.011) & (v <= m(0.8)), (198, 172, 140))
        out = clock(ctx, out, 0.50, H - m(2.6), 5.0, dial=(214, 226, 240), rim=(44, 70, 130))
        sc = seen(ctx, "S") & (np.abs(ctx.x - 0.50) < 0.045) & (np.abs(ctx.z - m(6.6)) < 2.6) & (np.abs(np.sin(ctx.x * 95) * 2.0 + ctx.z - m(6.6)) < 0.8)
        return paint(out, sc, (52, 48, 48))
    S = [rot.solid(box(x0, x1, y0, y1, m(3.9), H), mat=brick), rot.solid(box(x0 - 0.012, x1 + 0.012, y0 - 0.012, y1 + 0.016, H, H + m(0.5)), (176, 94, 74), snow=True), flat_roof(rot, x0 - 0.010, x1 + 0.010, y0 - 0.010, y1 + 0.014, H + m(0.5) - 0.2, (150, 146, 140))]
    glass = lambda ctx: paint(np.where((np.mod(ctx.x + ctx.y, 0.045) < 0.007)[:, None], np.array((206, 208, 204), float), np.array((82, 104, 118), float)), seen(ctx, "S") & (ctx.z > m(2.4)) & (np.sin(ctx.x * 130) > 0.2), (196, 88, 60))
    S += [rot.solid(box(x0 + 0.02, x1 - 0.02, y0, y1 - 0.09, 0, m(3.9)), mat=glass), board(rot, 0.41, 0.59, y1 + 0.001, m(4.1), m(5.0))]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 - 0.035, 0.024, 0, m(3.9)), (228, 226, 218)) for x in (x0 + 0.045, x1 - 0.045)]
    S.append(letters(rot, 0.41, 0.59, y0 + 0.02, H + m(0.5), H + m(1.9), (250, 250, 250), pitch=0.045, duty=0.62))
    S += [rot.solid(lambda p: sd_cyl_z(p, 0.50, 0.46, 0.004, H, H + m(3.4)), (120, 122, 126))]
    for a, b in ((0.0, x0), (x1, 1.0)):
        S += _cheb_low(rot, a, b)
    return S + apron(rot, 0.5, 0.5, (184, 172, 156), (184, 176, 160))


def _cheb_low(rot, a, b):
    y0, y1, H = 0.36, 0.66, m(4.6)

    def wall(ctx):
        out = flat(SAND_T, 6)(ctx)
        out = np.where(((np.mod(ctx.x + ctx.y, 0.030) < 0.003) | (np.mod(ctx.z, 2.0) < 0.25))[:, None], out - 12, out)
        f, n = seen(ctx, "S"), seen(ctx, "N")
        u = np.mod(ctx.x, 0.125)
        w = (f | n) & (ctx.z > m(0.9)) & (ctx.z < m(2.7))
        out = paint(out, w & (u > 0.030) & (u < 0.110), REDBR)
        out = paint(out, w & (u > 0.037) & (u < 0.103) & (ctx.z > m(1.1)) & (ctx.z < m(2.5)), (92, 108, 120))
        out = paint(out, n & (ctx.z < m(0.8)), (164, 188, 202))
        return paint(out, (ctx.z > m(3.3)) & (ctx.z < m(4.1)), (112, 130, 142))
    return [rot.solid(box(a, b, y0, y1, 0, H), mat=wall), rot.solid(box(a, b, y0 - 0.02, y1 + 0.03, m(4.1), H + 0.6), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((150, 146, 140), 6)(ctx), np.array(REDBR, float)), snow=True),
            rot.solid(box(a, b, y1, y1 + 0.075, m(2.9), m(3.2)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], np.array((158, 152, 146), float), np.array(REDBR, float)), snow=True)]


def cheb_wing(rot, snow):
    """Cheb, a piece of the long low wings: a red-brown roof edge, a strip of glass under it, a ground floor of yellow-cream tiles with red frames; towards the tracks a pale blue foot (the same photographs)"""
    return _cheb_low(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, (184, 172, 156), (184, 176, 160))


# ----------------------------------------------------------------- Karlovy Vary
SILVER, BGLASS = (196, 200, 202), (92, 148, 158)


def kv_upper(piece):
    """Karlovy Vary, horní nádraží (2017): a low curved shell of silver-grey ribbed sheet whose walls lean back like a sliced ring, a narrow strip of blue-grey windows right under the round roof edge, in the middle a slightly hollow front of
    blue-green glass with the doors and the blue board; towards the tracks a light wall with windows under a flat grey roof (photo Karlovy Vary Horní nádraží hala 1; album 10967, 33, 35 and 37)"""
    def model(rot, snow):
        yc, ry, H = 0.54, 0.30, m(7.6)
        flip = piece == "right"
        X = lambda x: 1 - x if flip else x

        def shell(p):
            x, y, z = X(p[0] / TW), p[1] / TW, p[2] / ZW
            e = np.clip((0.42 - x) / 0.36, 0, 1.4) if piece != "middle" else 0 * x                          # the round end
            q = np.sqrt(((y - yc) / ry) ** 2 + e ** 2)
            return np.maximum(np.maximum((q - 1.0) * ry * TW * 0.9, (z - H * np.sqrt(np.clip(1.04 - q ** 2 * 0.86, 0, 1))) * ZW * 0.6), -p[2])

        def skin_(ctx):
            x, h = X(ctx.x), ctx.z / H
            out = flat(SILVER, 6)(ctx)
            ang = np.where(x < 0.42, np.arctan2((ctx.y - yc) / ry, np.maximum((0.42 - x) / 0.36, 1e-3)) * 0.16, x)
            out = np.where((np.mod(ang, 0.030) < 0.006)[:, None], out - 26, out)
            out = paint(out, (h > 0.62) & (h < 0.80) & (ctx.y > yc) & (np.mod(ang, 0.060) > 0.008), (112, 146, 166))
            if piece == "middle":
                g = (ctx.y > yc) & (np.abs(ctx.x - 0.5) < 0.36) & (h < 0.84)
                out = paint(out, g, BGLASS)
                out = paint(out, g & ((np.mod(ctx.x - 0.5, 0.090) < 0.007) | (np.mod(ctx.z, m(1.5)) < 0.5)), (198, 214, 216))
                out = paint(out, g & (np.abs(ctx.x - 0.5) < 0.11) & (ctx.z < m(2.6)), (58, 72, 80))
            return out
        S = [rot.solid(shell, mat=skin_, snow=True)]
        S[0].ground = True                                              # no shadow on itself: the ring is only roughly a distance
        a, b = (0.16, 1.0) if piece == "left" else (0.0, 0.84) if flip else (0.0, 1.0)
        wall = lambda ctx: paint(paint(flat((226, 226, 222), 5)(ctx), seen(ctx, "N") & (ctx.z > m(1.0)) & (ctx.z < m(2.6)), (104, 128, 142)), seen(ctx, "N") & (np.mod(ctx.x, 0.0625) < 0.012), (226, 226, 222))
        S += [rot.solid(box(a + 0.04, (b - 0.04) if flip else b, 0.25, 0.40, 0, m(3.7)), mat=wall), rot.solid(box(a, b, 0.09, 0.40, m(3.7), m(4.15)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], np.where((np.mod(ctx.x, 0.026) < 0.011)[:, None], np.array((150, 154, 156), float), np.array((206, 208, 208), float)), np.array((170, 174, 176), float)), snow=True)]
        S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.115, 0.007, 0, m(3.7)), (186, 190, 192)) for x in (0.25, 0.75)]
        if piece == "middle":
            S.append(board(rot, 0.41, 0.59, yc + ry * 0.90, m(3.4), m(4.3)))
        return S + apron(rot, 0.5, 0.5, (188, 184, 176), (190, 182, 168))
    return model


def kv_lower_hall(rot, snow):
    """Karlovy Vary, dolní nádraží, the hall over the road: a two-storey glass box of narrow upright panes between grey concrete bands on slim posts, on the flat roof the grey letters of the name (album 10968, 15 and 19)"""
    y0, y1, z0, H = 0.30, 0.76, m(4.0), m(12.4)

    def w(ctx):
        out = flat((186, 188, 188), 5)(ctx)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > z0 + m(1.0)) & (ctx.z < H - m(1.5))
        s = ctx.x + ctx.y
        out = paint(out, g, (96, 120, 134))
        return paint(out, g & ((np.mod(s, 0.0312) < 0.006) | (np.abs(ctx.z - m(8.0)) < 0.6)), (196, 202, 204))
    S = [rot.solid(box(0.02, 0.98, y0, y1, z0, H), mat=w), gutter(rot, 0.01, 0.99, y0 - 0.01, y1 + 0.01, H, m(0.3), (204, 206, 204)), flat_roof(rot, 0.0, 1.0, y0 - 0.02, y1 + 0.02, H + m(0.3) - 0.2, (152, 150, 146)), rot.solid(box(0.02, 0.98, y0 + 0.02, y0 + 0.20, 0, z0), (128, 126, 122))]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 - 0.03, 0.009, 0, z0), (172, 172, 168)) for x in (0.08, 0.29, 0.50, 0.71, 0.92)]
    S += [letters(rot, 0.18, 0.80, y1 - 0.03, H + m(0.5), H + m(1.7), (112, 114, 118), pitch=0.034, duty=0.60), rot.solid(box(0.0, 1.0, y1 + 0.06, y1 + 0.13, m(3.1), m(3.5)), (180, 178, 172), snow=True), rot.solid(box(0.0, 1.0, y1 + 0.12, y1 + 0.127, m(3.5), m(4.4)), (92, 96, 100))]
    return S + apron(rot, 0.5, 0.5, (142, 140, 136), TRACK)


def kv_lower_wing(end):
    def model(rot, snow):
        """Karlovy Vary, dolní nádraží, the long office wing of white panels with grey bands between the ribbon windows, along its foot a gallery under a flat dark steel canopy on black posts with the big blue board; the last piece has the end
        wall with its few windows (photo Karlovy Vary dolní nádraží, Staniční budova, 2021; album 10968, 06)"""
        y0, y1, H = 0.36, 0.70, m(12.0)
        x1 = 0.92 if end else 1.0

        def w(ctx):
            out = flat((238, 238, 234), 4)(ctx)
            out = np.where(((np.mod(ctx.x + ctx.y, 0.125) < 0.004) | (np.mod(ctx.z, m(1.5)) < 0.25))[:, None], out - 12, out)
            f = np.abs(ctx.n[:, 1]) > 0.7
            for z in (m(4.5), m(7.3)):
                b = f & (ctx.z > z) & (ctx.z < z + m(1.4)) & (ctx.x < x1 - 0.05)
                out = paint(paint(out, b, (146, 148, 150)), b & (np.mod(ctx.x, 0.125) > 0.030), (92, 112, 130))
            out = paint(out, f & (np.abs(ctx.z - m(10.5)) < 1.6) & (np.mod(ctx.x, 0.25) < 0.035), (92, 112, 130))
            e = end & (ctx.n[:, 0] > 0.7) & ((np.abs(ctx.y - 0.47) < 0.055) | (np.abs(ctx.y - 0.62) < 0.030)) & ((np.abs(ctx.z - m(6.2)) < m(0.8)) | (np.abs(ctx.z - m(9.2)) < m(0.8)))
            return paint(out, e, (92, 112, 130))
        S = [rot.solid(box(0.0, x1, y0, y1, 0, H), mat=w), gutter(rot, 0.0, x1, y0 - 0.006, y1 + 0.006, H, m(0.25), (214, 212, 206)), flat_roof(rot, -0.02, x1 + 0.02, y0 - 0.02, y1 + 0.02, H + m(0.25) - 0.2, (150, 148, 144)), *([rot.solid(box(0.62, 0.80, 0.44, 0.60, H, H + m(1.5)), (150, 78, 66), snow=True)] if end else [])]
        S += [rot.solid(box(0.0, x1, y0 - 0.16, y0, m(3.4), m(3.8)), (74, 66, 62), snow=True)] + [rot.solid(box(x - 0.006, x + 0.006, y0 - 0.150, y0 - 0.138, 0, m(3.4)), (48, 48, 52)) for x in (0.10, 0.35, 0.60, 0.85)]
        S += [rot.solid(box(0.0, x1, y0 - 0.170, y0 - 0.164, m(0.7), m(1.2)), (48, 48, 52)), track_board(rot, 0.36, 0.64, y0 - 0.164, m(3.7), m(4.7))]
        return S + apron(rot, 0.5, 0.5, (168, 164, 156), (166, 160, 150))
    return model


# ----------------------------------------------------------------- Mariánské Lázně, Františkovy Lázně, Sokolov, Aš
def arc_attic(rot, xc, r, y, z0, rise, color, t=0.022, mat=None):
    """a wall with a round top standing on a roof's edge"""
    def f(p):
        x, z = p[0] / TW - xc, p[2] / ZW
        top = z0 + rise * np.sqrt(np.clip(1 - (x / r) ** 2, 0, 1))
        return np.maximum(np.maximum((np.abs(x) - r) * TW, (np.abs(p[1] / TW - y) - t / 2) * TW), np.maximum(z - top, z0 - 0.5 - z) * ZW * 0.6)
    return rot.solid(f, color, mat=mat, snow=True) if mat else rot.solid(f, color, snow=True)


def arches(ctx, out, xs, w, z0, spring, color, frame, face="S", bars=0.0):
    """round-arched openings: straight to `spring`, a half circle above"""
    f = seen(ctx, face)
    for x in xs:
        u = np.abs(ctx.x - x)
        for grow, col in ((0.008, frame), (0.0, color)):
            k = w / 2 + grow
            on = f & (u < k) & (ctx.z > z0) & (ctx.z < spring + np.sqrt(np.clip(1 - (u / k) ** 2, 0, 1)) * k * TW / ZW * 0.9)
            out = paint(out, on, col)
        if bars:
            out = paint(out, f & (u < 0.003) & (ctx.z > z0) & (ctx.z < spring + w * TW / ZW * 0.42), frame)
    return out


ML_WHITE, ML_SAND, ML_GLASS, ML_ROOF = (246, 244, 236), (214, 204, 182), (62, 68, 78), (112, 118, 126)
ML_Y0, ML_Y1 = 0.36, 0.70


def _ml_wall(x0, x1, H, sills, top=0.0):
    """a ground floor of sand-coloured block bands, light plaster above, a moulding between the floors"""
    def f(ctx, out):
        low = ctx.z < m(4.0)
        glass = np.abs(out - np.array(ML_GLASS, float)).sum(1) < 40
        out = np.where((low & ~glass & (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.z, m(0.8)) < m(0.16)))[:, None], out - 20, out)
        for z in sills:
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - z) < 0.55), (222, 216, 200))
        return out
    return f


def _ml_block(rot, snow, x0, x1, H, floors, n, nside=3, y0=ML_Y0, y1=ML_Y1, w=0.036):
    S = block(rot, snow, x0, x1, y0, y1, H, ML_WHITE, None, trim=(232, 228, 214), glass=ML_GLASS, floors=floors, n=n, w=w, shape=None, nside=nside, bands=((0, m(4.0), ML_SAND),), extra=_ml_wall(x0, x1, H, (m(4.2), H - m(1.0))), frame=0.006, noise=4)
    return S + [gutter(rot, x0 - 0.014, x1 + 0.014, y0 - 0.014, y1 + 0.014, H - m(0.2), m(0.5), (250, 248, 242)), flat_roof(rot, x0, x1, y0, y1, H + m(0.3) - 0.2, ML_ROOF)]


def _ml_lean(rot, x0, x1):
    return track_roof(rot, x0, x1, ML_Y0, m(4.4), depth=0.150, sheet=(84, 90, 98), post=(62, 66, 72), n=4, drop=0.9)


def ml_wing(rot, snow, x0=0.0, x1=1.0, lean=True):
    """Mariánské Lázně (1905, repaired), a piece of the two-storey wings: rows of dark windows over a ground floor of sand-coloured blocks, a low roof behind a small balustrade; along the platform a lean-to of dark sheet
    (photos Mariánské Lázně, staniční budova; Mariánské Lázně train station (from north-west))"""
    H = m(8.6)
    S = _ml_block(rot, snow, x0, x1, H, ((m(1.2), m(3.1)), (m(5.1), m(7.0))), max(2, int(round((x1 - x0) * 8))))
    for y in (ML_Y0 - 0.006, ML_Y1 - 0.006):
        S.append(rot.solid(box(x0, x1, y, y + 0.012, H + m(0.3), H + m(1.0)), mat=lambda ctx: np.where(((np.mod(ctx.x, 0.025) < 0.011) & (ctx.z < H + m(0.8)) & (np.abs(ctx.n[:, 1]) > 0.7))[:, None], np.array((196, 192, 180), float), np.array((250, 248, 242), float)), snow=True))
    return S + (_ml_lean(rot, x0, x1) if lean else []) + (apron(rot, 0.5, 0.5, STREET, TRACK) if x0 == 0.0 and x1 == 1.0 else [])


def ml_end(flip):
    def model(rot, snow):
        """Mariánské Lázně, an end of the station: the square three-storey corner block with a round-arched door, a small half-round gable towards the tracks, and the beginning of the wing (the same photographs)"""
        X = (lambda a, b: (1 - b, 1 - a)) if flip else (lambda a, b: (a, b))
        x0, x1 = X(0.34, 0.90)
        H = m(12.6)
        S = _ml_block(rot, snow, x0, x1, H, ((m(1.2), m(3.1)), (m(5.1), m(7.0)), (m(8.8), m(10.6))), 4, y0=ML_Y0 - 0.03, y1=ML_Y1 + 0.05, w=0.038)
        S += ml_wing(rot, snow, *X(0.0, 0.34)) + [arc_attic(rot, (x0 + x1) / 2, 0.085, y, H + m(0.3), m(1.7), ML_WHITE) for y in (ML_Y0 - 0.022, ML_Y1 + 0.040)]
        for a in (x0 + 0.03, x1 - 0.03):
            S.append(rot.solid(box(a - 0.028, a + 0.028, ML_Y1 - 0.01, ML_Y1 + 0.052, H + m(0.3), H + m(1.2)), ML_WHITE, snow=True))
        d = (x0 + x1) / 2
        S.append(rot.solid(box(d - 0.030, d + 0.030, ML_Y1 + 0.050, ML_Y1 + 0.055, 0, m(3.2)), mat=lambda ctx: arches(ctx, np.broadcast_to(np.array(ML_SAND, float), (ctx.z.size, 3)).copy(), (d,), 0.044, 0, m(2.2), (92, 66, 50), (232, 226, 210))))
        return S + track_board_ml(rot, *X(0.45, 0.80)) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def track_board_ml(rot, a, b):
    """the black letters MARIÁNSKÉ LÁZNĚ on the end block, towards the tracks"""
    y = ML_Y0 - 0.034
    return [rot.solid(box(a, b, y, y + 0.004, m(7.5), m(8.3)), mat=lambda ctx: np.where(((np.mod(ctx.x - a, 0.026) < 0.018) & (ctx.n[:, 1] < -0.5))[:, None], np.array((44, 44, 48), float), np.array(ML_WHITE, float)))]


def ml_hall(rot, snow):
    """Mariánské Lázně, the middle: the high hall with a half-round window in its gable, under it the tall dark window of many panes, a black awning over three dark brown doors, between two slim corner towers (the same photographs; album 10999, 12)"""
    x0, x1, y0, y1, H = 0.18, 0.82, ML_Y0 - 0.02, ML_Y1 + 0.06, m(13.0)

    def wall(ctx):
        out = flat(ML_WHITE, 4)(ctx)
        low = ctx.z < m(4.4)
        out = np.where((low & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], flat(ML_SAND, 4)(ctx) - np.where(np.mod(ctx.z, m(0.8)) < m(0.16), 20, 0)[:, None], out)
        for f in ("S", "N"):
            o = seen(ctx, f)
            big = o & (np.abs(ctx.x - 0.5) < 0.135) & (ctx.z > m(5.4)) & (ctx.z < m(11.6))
            out = paint(out, o & (np.abs(ctx.x - 0.5) < 0.150) & (ctx.z > m(5.1)) & (ctx.z < m(11.9)), (226, 220, 204))
            out = paint(out, big, ML_GLASS)
            out = paint(out, big & ((np.abs(np.mod(ctx.x - 0.5 + 0.045, 0.090) - 0.045) < 0.003) & (np.abs(ctx.x - 0.5) > 0.02) | (np.mod(ctx.z - m(5.4), m(1.55)) < 0.35)), (178, 178, 172))
            for x in (0.265, 0.735):
                out = paint(out, o & (np.abs(ctx.x - x) < 0.020) & ((np.abs(ctx.z - m(6.6)) < m(1.0)) | (np.abs(ctx.z - m(10.0)) < m(0.9))), ML_GLASS)
            for x in (0.215, 0.315, 0.685, 0.785):
                out = np.where((o & (np.abs(ctx.x - x) < 0.007) & (ctx.z > m(4.4)))[:, None], out - 16, out)
        for x in (0.38, 0.50, 0.62):
            out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - x) < 0.036) & (ctx.z < m(2.9)), (84, 58, 44))
        return out

    def gable(ctx):
        out = flat(ML_WHITE, 4)(ctx)
        r = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(0.4)) * ZW)
        out = paint(out, (np.abs(ctx.n[:, 1]) > 0.6) & (r < 9.6) & (ctx.z > H + m(0.4)), (226, 220, 204))
        g = (np.abs(ctx.n[:, 1]) > 0.6) & (r < 8.0) & (ctx.z > H + m(0.5))
        return paint(paint(out, g, ML_GLASS), g & (np.abs(np.sin(3 * np.arctan2((ctx.z - H) * ZW, (ctx.x - 0.5) * TW))) < 0.16), (200, 198, 190))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=wall), gutter(rot, x0 - 0.014, x1 + 0.014, y0 - 0.014, y1 + 0.014, H - m(0.2), m(0.5), (250, 248, 242)), flat_roof(rot, x0, x1, y0, y1, H + m(0.3) - 0.2, ML_ROOF)]
    S += [arc_attic(rot, 0.5, 0.185, y, H + m(0.3), m(3.6), ML_WHITE, mat=gable) for y in (y0 + 0.010, y1 - 0.010)]
    S.append(rot.solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - 0.5) - 0.165) * TW, (np.abs(p[1] / TW - (y0 + y1) / 2) - (y1 - y0) / 2 + 0.02) * TW), (p[2] / ZW - H - m(0.3) - m(2.7) * np.sqrt(np.clip(1 - ((p[0] / TW - 0.5) / 0.170) ** 2, 0, 1))) * ZW * 0.6), mat=flat(ML_ROOF, 6), snow=True))
    for x in (0.235, 0.765):
        for y in (y0 + 0.030, y1 - 0.030):
            S += [rot.solid(box(x - 0.045, x + 0.045, y - 0.032, y + 0.032, H + m(0.3), H + m(1.9)), ML_WHITE, snow=True), rot.solid(box(x - 0.052, x + 0.052, y - 0.038, y + 0.038, H + m(1.9), H + m(2.3)), (232, 226, 210), snow=True)]
    S += [rot.solid(box(0.31, 0.69, y1, y1 + 0.085, m(3.6), m(3.9)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], np.where((np.mod(ctx.x, 0.032) < 0.005)[:, None], np.array((52, 54, 60), float), np.array((150, 176, 190), float)), np.array((44, 46, 52), float)), snow=True), board(rot, 0.41, 0.59, y1 + 0.002, m(4.1), m(4.9))]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 + 0.078, 0.004, 0, m(3.6)), (44, 46, 52)) for x in (0.325, 0.675)]
    return S + ml_wing(rot, snow, 0.0, 0.18) + ml_wing(rot, snow, 0.82, 1.0) + _ml_lean(rot, 0.18, 0.82) + apron(rot, 0.5, 0.5, STREET, TRACK)


FL_PINK, FL_SAND, FL_WOOD, FL_ROOF = (232, 134, 116), (222, 208, 176), (96, 60, 44), (92, 104, 122)
FL_Y0, FL_Y1 = 0.38, 0.68


def _fl_bands(x0, x1, H, quoin):
    def f(ctx, out):
        side_ = np.abs(ctx.n[:, 2]) < 0.5
        for z, h in ((m(4.3), 0.7), (m(5.0), 0.4), (H - m(0.5), 1.0)):
            out = paint(out, side_ & (np.abs(ctx.z - z) < h), FL_SAND)
        return quoin(ctx, out)
    return f


def fl_middle(rot, snow):
    """Františkovy Lázně after the repair of 2025: the two-storey middle of seven axes, salmon-pink with sand-coloured bands and frames, below an arcade of seven round arches with brown glazed doors under a dark sheet awning with the white
    letters; on the roof a round clock in a small gable, many small pink chimneys (photo Františkovy Lázně vlakové nádraží červenec 2026)"""
    H = m(9.6)
    xs = [(i + 0.5) / 7 for i in range(7)]

    def extra(ctx, out):
        out = _fl_bands(0, 1, H, lambda c, o: o)(ctx, out)
        low = seen(ctx, "S") & (ctx.z < m(4.2))
        out = np.where(low[:, None], np.array(FL_SAND, float) - np.where(np.mod(ctx.z, m(0.7)) < m(0.13), 16, 0)[:, None], out)
        out = arches(ctx, out, xs, 0.092, 0, m(2.2), (124, 80, 48), (196, 178, 140))
        g = seen(ctx, "S") & (ctx.z > m(1.0)) & (np.abs(np.mod(ctx.x * 7, 1) - 0.5) < 0.24) & (ctx.z < m(3.0))
        return paint(out, g & (np.abs(np.mod(ctx.x * 7, 1) - 0.5) > 0.03), (232, 190, 110))
    S = block(rot, snow, 0.0, 1.0, FL_Y0, FL_Y1, H, FL_PINK, None, trim=FL_SAND, glass=(92, 76, 70), floors=((m(5.9), m(8.0)),), xs=xs, w=0.048, shape=None, frame=0.010, extra=extra, noise=4)
    S += [gutter(rot, 0.0, 1.0, FL_Y0 - 0.018, FL_Y1 + 0.018, H - m(0.2), m(0.5), FL_SAND)] + fl_roof(rot, snow, 0.0, 1.0, FL_Y0, FL_Y1, H + m(0.3), m(1.5))

    def face(ctx):
        out = flat(FL_PINK, 4)(ctx)
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.7)) * ZW)
        f = np.abs(ctx.n[:, 1]) > 0.6
        out = paint(out, f & (d < 6.6), FL_SAND)
        out = paint(out, f & (d < 4.9), (250, 250, 248))
        return paint(out, f & (((np.abs(ctx.x - 0.5) * TW < 0.45) & (ctx.z > H + m(1.7)) & (d < 3.8)) | ((np.abs(ctx.z - H - m(1.7)) * ZW < 0.45) & (ctx.x > 0.5) & (d < 3.0))), (50, 50, 54))
    S.append(arc_attic(rot, 0.5, 0.075, FL_Y1 + 0.004, H + m(0.3), m(3.1), FL_PINK, t=0.040, mat=face))
    S.append(rot.solid(box(0.395, 0.605, FL_Y1 - 0.016, FL_Y1 + 0.022, H + m(0.3), H + m(0.8)), FL_SAND, snow=True))
    S += [rot.solid(box(0.0, 1.0, FL_Y1, FL_Y1 + 0.090, m(4.2), m(4.5)), (72, 76, 84), snow=True), letters(rot, 0.27, 0.73, FL_Y1 + 0.088, m(4.5), m(5.6), (250, 250, 250), pitch=0.028, duty=0.64), rot.solid(box(0.215, 0.250, FL_Y1 + 0.084, FL_Y1 + 0.092, m(4.5), m(5.6)), (240, 112, 36))]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, FL_Y1 + 0.082, 0.004, 0, m(4.2)), (64, 68, 76)) for x in (0.0715, 0.357, 0.643, 0.9285)]
    S += track_roof(rot, 0.0, 1.0, FL_Y0, m(4.2), depth=0.140, sheet=(82, 88, 96), post=(60, 64, 70), n=6, drop=0.5)
    return S + apron(rot, 0.5, 0.5, STREET, (196, 190, 178))


def fl_roof(rot, snow, x0, x1, y0, y1, H, rise, hip=False, chim=(0.10, 0.28, 0.72, 0.90)):
    from stationkit import hip_prism, gable_prism, season_snow
    sheet = season_snow(sheet_metal(FL_ROOF), snow, 0.5)
    S = [rot.solid(hip_prism(x0 - 0.012, x1 + 0.012, y0 - 0.012, y1 + 0.012, H, H + rise, 0.4 * (x1 - x0)) if hip else gable_prism(x0, x1, y0 - 0.014, y1 + 0.014, H, H + rise, "x"), mat=sheet)]
    for t in chim:
        x = x0 + t * (x1 - x0)
        S += [chimney(rot, x, (y0 + y1) / 2 + 0.05, H + m(0.4), H + rise + m(0.9), (226, 140, 122), w=0.012), rot.solid(box(x - 0.015, x + 0.015, (y0 + y1) / 2 + 0.036, (y0 + y1) / 2 + 0.064, H + rise + m(0.9), H + rise + m(1.1)), FL_SAND, snow=True)]
    return S


def fl_end(flip):
    def model(rot, snow):
        """Františkovy Lázně, one of the two blocks that stand forward beside the middle: sand-coloured corners, a group of three windows above, two round-arched ones below with a coat of arms between them, and the low joint towards the end of
        the station (the same photograph)"""
        X = (lambda a, b: (1 - b, 1 - a)) if flip else (lambda a, b: (a, b))
        x0, x1 = X(0.0, 0.52)
        y0, y1, H = FL_Y0 - 0.02, FL_Y1 + 0.09, m(10.4)
        xc = (x0 + x1) / 2
        quoin = corners(x0, x1, FL_SAND, 0.045, ya=y0, yb=y1)

        def extra(ctx, out):
            out = _fl_bands(x0, x1, H, quoin)(ctx, out)
            f = seen(ctx, "S")
            out = paint(out, f & (np.abs(ctx.x - xc) < 0.105) & (ctx.z > m(5.5)) & (ctx.z < m(8.7)), FL_SAND)
            for dx in (-0.062, 0.0, 0.062):
                out = paint(out, f & (np.abs(ctx.x - xc - dx) < 0.020) & (ctx.z > m(5.9)) & (ctx.z < m(8.2)), (92, 76, 70))
            out = paint(out, f & (np.hypot((ctx.x - xc) * TW, (ctx.z - m(3.9)) * ZW) < 3.0), FL_SAND)
            b = seen(ctx, "N")                                          # towards the tracks two rows of three framed windows
            for dx in (-0.150, 0.0, 0.150):
                for z0, z1 in ((m(1.2), m(3.2)), (m(5.9), m(8.0))):
                    out = paint(out, b & (np.abs(ctx.x - xc - dx) < 0.034) & (ctx.z > z0 - 0.9) & (ctx.z < z1 + 0.9), FL_SAND)
                    out = paint(out, b & (np.abs(ctx.x - xc - dx) < 0.024) & (ctx.z > z0) & (ctx.z < z1), (92, 76, 70))
            return arches(ctx, out, (xc - 0.075, xc + 0.075), 0.072, m(0.9), m(2.3), FL_WOOD, FL_SAND)
        S = block(rot, snow, x0, x1, y0, y1, H, FL_PINK, None, trim=FL_SAND, glass=(92, 76, 70), floors=((m(1.3), m(3.2)), (m(5.9), m(8.0))), xs=[], w=0.046, nside=2, shape=None, frame=0.010, extra=extra, noise=4, socle=FL_SAND, socle_z=m(0.6))
        S += [gutter(rot, x0 - 0.014, x1 + 0.014, y0 - 0.014, y1 + 0.014, H - m(0.2), m(0.5), FL_SAND)] + fl_roof(rot, snow, x0, x1, y0, y1, H + m(0.3), m(1.4), hip=True, chim=(0.25, 0.75))
        a, b = X(0.52, 0.96)
        S += block(rot, snow, a, b, FL_Y0 + 0.02, FL_Y1 - 0.02, m(4.0), FL_PINK, None, trim=FL_SAND, glass=(92, 76, 70), floors=((m(1.1), m(2.8)),), n=3, w=0.050, nside=1, shape=None, frame=0.010, extra=corners(a, b, FL_SAND, 0.02, ya=FL_Y0 + 0.02, yb=FL_Y1 - 0.02), noise=4)
        S += [gutter(rot, a - 0.01, b + 0.01, FL_Y0 + 0.008, FL_Y1 - 0.008, m(3.9), m(0.4), FL_SAND)] + fl_roof(rot, snow, a, b, FL_Y0 + 0.02, FL_Y1 - 0.02, m(4.3), m(1.2), hip=True, chim=(0.5,))
        return S + track_roof(rot, *X(0.0, 0.10), y0, m(4.2), depth=0.120, sheet=(82, 88, 96), post=(60, 64, 70), n=2, drop=0.5) + apron(rot, 0.5, 0.5, STREET, (196, 190, 178))
    return model


SO_BROWN, SO_LIGHT = (152, 108, 90), (204, 190, 186)


def so_middle(rot, snow, x0=0.0, x1=1.0, entry=True):
    """Sokolov after the repair of 2018, a piece of the long two-storey middle: fields of cocoa brown and light grey-violet by turns, plain white windows, a dark grey roof; before the ground floor towards the tracks a flat canopy with a white
    edge on dark posts (photo Sokolov nádražní budova, 2018)"""
    y0, y1, H = 0.37, 0.69, m(7.6)

    def extra(ctx, out):
        f = np.abs(ctx.n[:, 1]) > 0.7
        frame = (out.min(1) > 232) | (np.abs(out - np.array((74, 86, 100), float)).sum(1) < 30)
        out = np.where((f & ~frame & (np.mod(ctx.x + 0.25, 0.5) < 0.25))[:, None], out + (np.array(SO_LIGHT, float) - np.array(SO_BROWN, float)), out)
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.8)), (142, 134, 130))
        if entry:
            d = seen(ctx, "S") & (np.abs(ctx.x - 0.375) < 0.10) & (ctx.z < m(2.9))
            out = paint(paint(out, d, (238, 238, 236)), d & (np.mod(ctx.x - 0.275, 0.050) > 0.008) & (ctx.z < m(2.7)), (92, 108, 120))
        return out
    S = block(rot, snow, x0, x1, y0, y1, H, SO_BROWN, tiles((92, 96, 104), dark=0.88), trim=(246, 246, 244), floors=((m(1.3), m(2.9)), (m(4.7), m(6.3))), n=int(round((x1 - x0) * 8)), w=0.040, rise=m(2.4), over=0.0, nside=0, frame=0.007, extra=extra, noise=4)
    S += [rot.solid(box(x0, x1, y0 - 0.150, y0, m(3.4), m(3.75)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((150, 148, 146), 6)(ctx), np.array((240, 240, 236), float)), snow=True), rot.solid(box(x0, x1, y0 - 0.146, y0 - 0.136, 0, m(1.1)), (140, 98, 84))]
    S += [rot.solid(box(x - 0.005, x + 0.005, y0 - 0.146, y0 - 0.136, 0, m(3.4)), (72, 66, 66)) for x in np.arange(x0 + 0.08, x1, 0.21)]
    return S + (apron(rot, 0.5, 0.5, STREET, TRACK) if x1 - x0 > 0.99 else [])


def so_end(flip):
    def model(rot, snow):
        """Sokolov, an end of the station: the three-storey brown block with its low hipped roof and the blue board on the end wall (the same photograph; album 10982, 14 and 17)"""
        X = (lambda a, b: (1 - b, 1 - a)) if flip else (lambda a, b: (a, b))
        a, b = X(0.40, 0.94)
        y0, y1, H = 0.31, 0.75, m(10.8)

        def extra(ctx, out):
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.8)), (142, 134, 130))
            e = seen(ctx, "W" if flip else "E") & (np.abs(ctx.y - 0.53) < 0.085) & (np.abs(ctx.z - m(4.1)) < 1.5)
            return paint(paint(out, e, (32, 58, 140)), e & (np.abs(ctx.z - m(4.1)) < 0.8) & (np.abs(ctx.y - 0.53) < 0.070) & (np.mod(ctx.y, 0.022) < 0.015), (244, 244, 244))
        S = block(rot, snow, a, b, y0, y1, H, SO_BROWN, tiles((92, 96, 104), dark=0.88), trim=(246, 246, 244), floors=((m(1.3), m(2.9)), (m(4.9), m(6.5)), (m(8.2), m(9.8))), n=4, w=0.042, shape="hip", rise=m(2.2), over=0.022, ridge=0.35, nside=3, frame=0.007, extra=extra, noise=4)
        S.append(chimney(rot, (a + b) / 2, 0.47, H + m(1.0), H + m(3.0), (170, 120, 100)))
        return S + so_middle(rot, snow, *X(0.0, 0.40), entry=False) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


CONCRETE = (196, 194, 188)


def as_house(rot, snow):
    """Aš (2023): two flat boxes pushed into each other, the higher one of bare light concrete, open to the square like a frame with a glass wall in it, the lower one of red-orange brick with a dark glass door
    (photo Aš - železniční stanice Aš, 2026-07, obr01)"""
    H, h = m(6.4), m(4.3)

    def conc(ctx):
        out = flat(CONCRETE, 5)(ctx)
        out = np.where(((np.mod(ctx.z, m(2.1)) < 0.25) | (np.mod(ctx.x + ctx.y, 0.12) < 0.004))[:, None], out - 12, out)
        g = seen(ctx, "S") & (ctx.x > 0.125) & (ctx.x < 0.555) & (ctx.z < H - m(0.8))
        out = paint(out, g, (88, 108, 118))
        out = paint(out, g & (np.mod(ctx.x - 0.125, 0.0717) < 0.007), (60, 66, 72))
        return paint(out, seen(ctx, "N") & (ctx.z > m(4.6)) & (ctx.z < m(5.6)) & (np.abs(ctx.x - 0.34) < 0.18), (88, 108, 118))

    def brick(ctx):
        out = flat((196, 98, 62), 8)(ctx)
        out = np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], out - 10, out)
        d = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.70) < 0.10) & (ctx.z < m(3.4))
        return paint(paint(out, d, (58, 62, 68)), d & (np.mod(ctx.x, 0.066) < 0.006), (104, 112, 118))
    S = [rot.solid(box(0.08, 0.60, 0.34, 0.66, 0, H), mat=conc), rot.solid(box(0.055, 0.115, 0.66, 0.76, 0, H), CONCRETE), rot.solid(box(0.565, 0.60, 0.66, 0.76, 0, H), CONCRETE), rot.solid(box(0.055, 0.60, 0.34, 0.76, H - m(0.7), H), mat=conc, snow=True),
         flat_roof(rot, 0.07, 0.59, 0.36, 0.74, H - 0.2, (158, 156, 150)), rot.solid(box(0.36, 0.95, 0.26, 0.60, 0, h), mat=brick), gutter(rot, 0.355, 0.955, 0.255, 0.605, h, m(0.2), (128, 72, 54)), flat_roof(rot, 0.36, 0.95, 0.26, 0.60, h + m(0.2) - 0.2, (132, 128, 124))]
    S += [rot.solid(box(0.18, 0.26, 0.44, 0.52, H, H + m(1.0)), (150, 154, 158), snow=True), board(rot, 0.62, 0.78, 0.604, m(3.5), m(4.1))]
    return S + apron(rot, 0.5, 0.5, (198, 192, 180), (190, 186, 176))


def as_tower(rot, snow):
    """Aš, the square concrete tower, open on one side, with its white clock, at the end of the long thin dark roof over the bus stands (photo Aš - železniční stanice Aš, hodinová věž, 2026-07, obr01)"""
    x0, x1, y0, y1, H, t = 0.56, 0.74, 0.44, 0.62, m(11.0), 0.030

    def conc(ctx):
        out = flat(CONCRETE, 5)(ctx)
        return np.where((np.mod(ctx.z, m(2.4)) < 0.25)[:, None], out - 12, out)

    def face(ctx):
        out = flat((236, 240, 242), 2)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - (x0 + x1) / 2, ctx.y - (y0 + y1) / 2) * TW
        z = (ctx.z - H + m(2.4)) * ZW
        out = paint(out, (np.maximum(np.abs(s), np.abs(z)) > 5.3), (150, 176, 188))
        out = paint(out, (np.abs(s) < 0.5) & (z > -0.4) & (z < 4.0), (40, 42, 46))
        return paint(out, (np.abs(z) < 0.5) & (s > -0.4) & (s < 3.2), (40, 42, 46))
    S = [rot.solid(box(x0, x0 + t, y0, y1, 0, H), mat=conc), rot.solid(box(x1 - t, x1, y0, y1, 0, H), mat=conc), rot.solid(box(x0, x1, y0, y1, H - m(0.6), H), mat=conc, snow=True), rot.solid(box(x0 + 0.006, x1 - 0.006, y0 + 0.010, y1 - 0.010, H - m(4.3), H - m(0.6)), mat=face)]
    S += [rot.solid(box(0.0, 1.0, 0.24, 0.48, m(3.7), m(4.0)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((112, 116, 122), 5)(ctx), np.array((66, 70, 76), float)), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.36, 0.008, 0, m(3.7)), (72, 76, 82)) for x in (0.12, 0.42, 0.90)]
    S += [rot.solid(box(0.18, 0.34, 0.33, 0.365, m(0.9), m(1.15)), (150, 112, 74)), rot.solid(box(0.04, 0.10, 0.345, 0.352, m(2.3), m(3.2)), mat=lambda ctx: paint(np.broadcast_to(np.array((58, 62, 70), float), (ctx.z.size, 3)).copy(), (np.abs(ctx.z - m(2.75)) < 0.8) & (np.abs(ctx.x - 0.07) < 0.018), (244, 244, 244)))]
    return S + apron(rot, 0.5, 0.5, (198, 192, 180), (190, 186, 176))


BLACK, SLATE = tiles((74, 74, 80), dark=0.86), sheet_metal((104, 114, 128))
MODELS = {
    "kvk_ml_wing": ml_wing, "kvk_ml_left": ml_end(True), "kvk_ml_right": ml_end(False), "kvk_ml_hall": ml_hall, "kvk_fl_middle": fl_middle, "kvk_fl_left": fl_end(True), "kvk_fl_right": fl_end(False), "kvk_so_middle": so_middle, "kvk_so_left": so_end(True),
    "kvk_so_right": so_end(False), "kvk_as_house": as_house, "kvk_as_tower": as_tower,
    "kvk_cheb_tower": cheb_tower, "kvk_cheb_wing": cheb_wing, "kvk_kv_left": kv_upper("left"), "kvk_kv_middle": kv_upper("middle"), "kvk_kv_right": kv_upper("right"), "kvk_kvd_hall": kv_lower_hall, "kvk_kvd_wing": kv_lower_wing(False), "kvk_kvd_end": kv_lower_wing(True),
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

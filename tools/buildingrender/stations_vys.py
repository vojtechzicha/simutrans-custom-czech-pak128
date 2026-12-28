"""Station buildings of the Kraj Vysočina (group StationsVYS) on stationkit.py, after the list of the Vysočina timetable session (stations.md of 28 December 2026) and the Wikimedia Commons
photographs named per model. Frame of stations.py: x along the track, street at large y, platforms at small y."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stationkit import apron, block, board, chimney, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import PANE, STREET, TRACK, brick_rows, clipped_roof, planks
from village import flat, gable_prism, gable_roof, linden, m, season_snow, sheet_metal, tiles


class _Turned:
    """a Rot whose model has x and y changed over, for a part built the other way round"""

    def __init__(self, rot):
        self.rot = rot

    def solid(self, fn, color=(160, 160, 160), mat=None, **k):
        def f(p):
            return fn((p[1], p[0], p[2]))

        def turned(ctx):
            c = type(ctx)(ctx.y, ctx.x, ctx.z, ctx.n[:, [1, 0, 2]], ctx.n1, ctx.n2)
            return mat(c)
        return self.rot.solid(f, color, mat=turned if mat is not None else None, **k)


def half_timber(field, wood, z0):
    """boards of one colour between dark timbers"""
    def f(ctx):
        out = flat(field, 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, (np.mod(s - 0.02, 0.060) < 0.011) | (np.mod(ctx.z - z0, m(1.35)) < 0.9), wood)
    return f


def red_attic(wall, quoin, attic, roof, brick=False, canopy=None, sheet=(96, 100, 106), socle=(150, 142, 130), band=None):
    """One house of the Jihlava lines of 1887 in six skins: two storeys with stone-like pale corners, above them a tall attic of boards or half-timber under a wide roof with cut-off gable ends, in the
    middle a broad cross gable (photos Rantířov - železniční stanice, obr01; Počátky-Žirovnice - železniční stanice 01; Třešť, železniční stanice, budova (1); Telč (71574); Pacov ŽST; Stanice
    Batelov)"""
    def model(rot, snow):
        x0, x1, y0, y1, H, K = 0.12, 0.88, 0.34, 0.69, m(7.4), m(6.3)          # K: where the boards of the attic begin
        g0, g1, G = 0.325, 0.675, m(7.7)
        fl = ((m(1.1), m(2.8)), (m(4.4), m(6.0)))

        def corners(xa, xb, ya, yb, side):
            def f(ctx, out):
                if brick:
                    out = brick_rows(wall)(ctx, out)
                v = np.abs(ctx.n[:, 2]) < 0.5
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - ya), np.abs(ctx.y - yb)) if side else 9)
                out = paint(out, v & (s < 0.024) & (np.mod(ctx.z, m(0.8)) < m(0.6)) & (ctx.z > m(0.7)), quoin)
                up = v & (ctx.z > K)
                return np.where(up[:, None], attic(K)(ctx), out)
            return f

        def windowed(mat, axis, c, z, w=0.034, h=m(0.6)):
            def f(ctx):
                out = mat(ctx)
                s, n = (ctx.x, ctx.n[:, 1]) if axis == "x" else (ctx.y, ctx.n[:, 0])
                on = (np.abs(n) > 0.7) & (np.abs(ctx.z - z) < h)
                return paint(paint(out, on & (np.abs(s - c) < w + 0.008), (244, 242, 236)), on & (np.abs(s - c) < w) & (np.abs(s - c) > 0.005) & (np.abs(ctx.z - z) < h - 0.8), PANE)
            return f
        kw = dict(trim=(246, 242, 232), glass=PANE, floors=fl, w=0.042, socle=socle, socle_z=m(0.8), shape=None, bands=((m(3.5), m(3.8), band or quoin),))
        S = block(rot, snow, x0, x1, y0, y1, H, wall, roof, xs=(0.175, 0.265, 0.735, 0.825), nside=2, extra=corners(x0, x1, y0, y1, True), **kw)
        # the long roof with its cut-off ends, the boarded attic showing in them
        S += clipped_roof(_Turned(rot), snow, y0, y1, x0, x1, H, m(2.9), windowed(attic(K), "x", 0.515, H + m(0.75)), roof, over=0.030, at=0.60, depth=0.09, t=1.3)
        S += block(rot, snow, g0, g1, y0 - 0.055, y1 + 0.055, G, wall, roof, xs=(0.44, 0.56), nside=0, doors=((0.50, 0.040, m(2.6)),), extra=corners(g0, g1, y0, y1, False), **kw)
        S += clipped_roof(rot, snow, g0, g1, y0 - 0.055, y1 + 0.055, G, m(2.9), windowed(attic(K), "x", 0.5, G + m(0.75)), roof, over=0.030, at=0.62, depth=0.08, t=1.3)
        S.append(chimney(rot, 0.24, 0.55, m(8.6), m(11.4), (168, 96, 76)))
        if canopy:
            S += track_roof(rot, 0.06, 0.94, y0 - 0.055, m(3.9), depth=0.135, sheet=sheet, post=canopy, n=6, drop=0.6)
        S.append(track_board(rot, 0.41, 0.59, y0 - (0.192 if canopy else 0.056), m(3.0) if canopy else m(3.3), m(3.8) if canopy else m(4.1)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def _boards(col):
    return lambda z0: planks(col)


def _timbered(field, wood):
    return lambda z0: half_timber(field, wood, z0)


# ----------------------------------------------------------------- the big stations, in pieces side by side along the track
def openings(ctx, out, face, lo, hi, z0, z1, pitch, gap, glass, frame=None, start=0.0):
    """a row of panes on one face of a wall: from lo to hi, every `pitch`, `gap` of it wall or frame"""
    s = ctx.x if face in "SN" else ctx.y
    on = seen(ctx, face) & (s > lo) & (s < hi) & (ctx.z > z0) & (ctx.z < z1)
    u = np.mod(s - lo - start, pitch)
    if frame is not None:
        out = paint(out, on, frame)
    return paint(out, on & (u > gap / 2) & (u < pitch - gap / 2) & (ctx.z > z0 + 0.5) & (ctx.z < z1 - 0.5), glass)


TERRA, ANTH, DGLASS = (202, 98, 64), (72, 76, 82), (58, 68, 78)


def _terracotta(ctx):
    out = flat(TERRA, 9)(ctx)
    r_ = np.floor(ctx.z / 1.25)
    j = (np.mod(ctx.z, 1.25) < 0.25) | (np.mod(ctx.x + ctx.y + 0.016 * np.mod(r_, 2), 0.032) < 0.004)
    out = np.where(j[:, None], out + 13, out)
    return paint(out, ctx.z < m(0.35), (74, 72, 72))


def jihlava_mesto(piece):
    """Jihlava město (June 2026): a long flat box of terracotta-orange tiles on a dark foot, tall dark glazing below, a ribbon of windows above, a dark grey louvred box on the roof, the round logo and white
    letters at one end; between the floors a very thin dark grey canopy that goes on by itself with a big round hole (photos on vlakemjednoduse.cz of July 2026, 05, 14, 20,
    64, 79, looked at only)"""
    def model(rot, snow):
        y0, y1, H, zc = 0.300, 0.640, m(8.4), m(4.0)
        S = []
        if piece != "canopy":
            x0, x1 = (0.05, 1.0) if piece == "letters" else (0.0, 0.94)

            def wall(ctx):
                out = _terracotta(ctx)
                out = openings(ctx, out, "S", 0.16 if piece == "letters" else 0.0, x1 - (0.04 if piece == "middle" else 0.0), m(0.35), m(3.5), 0.071, 0.012, DGLASS, (44, 46, 50))
                out = openings(ctx, out, "S", 0.42 if piece == "letters" else 0.0, 1.0 if piece == "letters" else 0.86, m(5.2), m(6.7), 0.1429, 0.020, DGLASS, (44, 46, 50))
                out = openings(ctx, out, "N", 0.12, 0.90, m(5.3), m(6.2), 0.20, 0.09, DGLASS)
                out = openings(ctx, out, "N", 0.30, 0.62, m(0.4), m(3.0), 0.08, 0.02, DGLASS, (44, 46, 50))
                if piece == "letters":
                    logo = seen(ctx, "S") & (np.abs(np.hypot((ctx.x - 0.115) * TW, (ctx.z - m(6.0)) * ZW) - 3.0) < 0.75)
                    out = paint(out, logo, (246, 246, 244))
                    txt = seen(ctx, "S") & (np.abs(ctx.z - m(6.0)) < 1.1) & (ctx.x > 0.185) & (ctx.x < 0.395) & (np.mod(ctx.x, 0.0185) < 0.0125)
                    out = paint(out, txt, (246, 246, 244))
                return out
            S += [rot.solid(box(x0, x1, y0, y1, 0, H), mat=wall), gutter(rot, x0, x1, y0, y1, H, m(0.2), (150, 78, 56)), flat_roof(rot, x0 - 0.012, x1 + 0.012, y0 - 0.012, y1 + 0.012, H + m(0.15), (156, 156, 152))]
            if piece == "middle":
                louvre = lambda ctx: np.where((np.mod(ctx.z, 1.1) < 0.45)[:, None], np.array((58, 62, 68), float), np.array((94, 98, 104), float))
                S += [rot.solid(box(0.30, 0.84, 0.40, 0.56, H, H + m(2.3)), mat=louvre), rot.solid(box(0.31, 0.83, 0.41, 0.55, H + m(2.3), H + m(2.4)), (128, 130, 132), snow=True)]
        # the canopy: over the pavement on the street side, on by itself in the last piece
        ya, yb = (y1, 0.90) if piece != "canopy" else (0.300, 0.90)
        cx0, cx1 = (0.05 if piece == "letters" else 0.0), (1.0 if piece != "canopy" else 0.95)

        def slab(p):
            d = sd_box(p, (cx0, ya, zc), (cx1, yb, zc + m(0.55)))
            return np.maximum(d, 0.115 * TW - np.hypot(p[0] - 0.50 * TW, p[1] - 0.56 * TW)) if piece == "canopy" else d
        S.append(rot.solid(slab, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((168, 170, 170), 5)(ctx), np.array(ANTH, float)), snow=True))
        if piece != "canopy":                                               # platform 1 has the roof too
            S.append(rot.solid(box(cx0, cx1, 0.10, y0, zc, zc + m(0.55)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((168, 170, 170), 5)(ctx), np.array(ANTH, float)), snow=True))
        for x in (0.25, 0.75):
            for y in ((yb - 0.045, 0.135) if piece != "canopy" else (yb - 0.045, 0.355)):
                S.append(rot.solid(lambda p, x=x, y=y: sd_cyl_z(p, x, y, 0.012, 0, zc), (60, 64, 70)))
        if piece == "canopy":
            gabion = lambda ctx: np.where(((np.mod(ctx.x * 31 + np.floor(ctx.z / 1.3) * 0.4, 1) < 0.3) | (np.mod(ctx.z, 1.3) < 0.3))[:, None], np.array((112, 108, 102), float), flat((166, 160, 150), 26)(ctx))
            S += [rot.solid(box(0.10, 0.66, 0.330, 0.365, 0, m(1.7)), mat=gabion), rot.solid(box(0.16, 0.36, 0.60, 0.63, m(0.45), m(0.6)), (138, 92, 60)), rot.solid(box(0.62, 0.82, 0.60, 0.63, m(0.45), m(0.6)), (138, 92, 60))]
        return S + apron(rot, 0.5, 0.5, (190, 188, 182), (186, 184, 178))
    return model


HB_WALL, HB_STONE = (178, 196, 208), (152, 126, 104)


def havlickuv_brod(piece):
    """Havlíčkův Brod (1975): a wide glass wall with irregular thin white and yellow-green bars under a white, sagging roof edge, between two higher plain end walls of pale grey-blue; a thin ribbed canopy on
    pale posts along the whole front, brown-beige stone and dark glass below; to the left the long low wing (photos Havlickuv Brod railway station, Czechia, 2021; Havlíčkův Brod, nádražní budova; the ribbed
    track side: Havlíčkův Brod (49555707072))"""
    def model(rot, snow):
        S, y0, y1 = [], 0.27, 0.65
        ribs = lambda ctx, out: paint(paint(out, seen(ctx, "N") & (ctx.z > m(1.0)), (118, 116, 106)), seen(ctx, "N") & (ctx.z > m(1.0)) & (np.mod(ctx.x, 0.040) < 0.014), (176, 172, 158))

        def low(ctx, out):
            """the ground floor: stone and glass"""
            f = seen(ctx, "S") & (ctx.z < m(3.2))
            out = paint(out, f, HB_STONE)
            return paint(out, f & (ctx.z > m(0.3)) & (np.mod(ctx.x, 0.25) > 0.13) & (np.mod(ctx.x, 0.0625) > 0.010), (48, 54, 62))
        if piece == "glass":
            H = m(9.6)

            def wall(ctx):
                out = low(ctx, flat((206, 208, 206), 5)(ctx))
                g = seen(ctx, "S") & (ctx.z > m(3.5)) & (ctx.z < m(9.0))
                out = paint(out, g, (66, 86, 112))
                k = np.floor(ctx.x / 0.0417)
                u = np.mod(ctx.x, 0.0417)
                out = paint(out, g & (u < 0.008), (214, 220, 222))
                out = paint(out, g & (u < 0.013) & (np.mod(k * 7, 5) < 1.5) & (ctx.z > m(4.2 + 0.5)) & (ctx.z < m(8.4)), (196, 206, 76))
                out = paint(out, g & (np.abs(ctx.z - m(5.4) - 1.6 * np.mod(k * 3, 4)) < 0.4), (188, 198, 204))
                return ribs(ctx, out)

            def edge(p):                                                    # the roof's front edge hangs a little lower in the middle
                sag = 2.2 * (1 - ((p[0] / TW - 0.5) / 0.5) ** 2)
                q = (p[0], p[1], p[2] + sag * ZW)
                return sd_box(q, (0.0, y1 - 0.02, H - m(0.1)), (1.0, y1 + 0.055, H + m(0.75))) * 0.9
            S += [rot.solid(box(0, 1, y0, y1, 0, H), mat=wall), flat_roof(rot, -0.022, 1.022, y0 - 0.01, y1 + 0.01, H, (150, 150, 146)), rot.solid(box(0, 1, y0 - 0.012, y0 + 0.012, H, H + m(0.5)), (214, 214, 208), snow=True),
                  rot.solid(edge, mat=lambda ctx: np.where((ctx.n[:, 2] < -0.3)[:, None], np.array((112, 62, 52), float), np.array((238, 240, 240), float)), snow=True)]
            S.append(board(rot, 0.36, 0.64, y1 + 0.002, m(3.25), m(3.95), bg=(60, 60, 64)))
        else:
            left = piece == "left"
            x0, x1 = (0.68, 1.0) if left else (0.0, 0.32)

            def slab(ctx):
                out = flat(HB_WALL, 5)(ctx)
                return out
            S += [rot.solid(box(x0, x1, y0 - 0.02, y1 + 0.075, 0, m(10.7)), mat=slab), gutter(rot, x0, x1, y0 - 0.02, y1 + 0.075, m(10.7), m(0.3), (206, 214, 220)), flat_roof(rot, x0, x1, y0 - 0.02, y1 + 0.075, m(11.0) - 0.2, (150, 152, 152))]
            if not left:
                S.append(board(rot, 0.06, 0.28, y1 + 0.075, m(9.0), m(9.9)))
            wx0, wx1, wH = (0.0, 0.68, m(6.8)) if left else (0.32, 0.92, m(4.4))

            def wing(ctx):
                out = flat((200, 200, 194), 5)(ctx)
                f = np.abs(ctx.n[:, 1]) > 0.7
                for a, b in ((m(0.9), m(2.8)), (m(4.2), m(6.0))):
                    if b < wH:
                        row_ = f & (ctx.z > a - 1.6) & (ctx.z < b)
                        out = paint(out, row_, (98, 150, 156))
                        out = paint(out, row_ & (ctx.z > a), (70, 84, 98))
                        out = paint(out, row_ & (np.mod(ctx.x, 0.0667) < 0.016), (214, 214, 208))
                return out
            S += [rot.solid(box(wx0, wx1, y0 + 0.03, y1 - 0.05, 0, wH), mat=wing), gutter(rot, wx0, wx1, y0 + 0.02, y1 - 0.04, wH, m(0.3), (222, 222, 216)), flat_roof(rot, wx0 - 0.02, wx1 + 0.02, y0, y1 - 0.02, wH + m(0.25), (138, 138, 134))]
        # the canopy over the pavement
        yc = 0.86
        cx0, cx1 = {"left": (0.40, 1.0), "glass": (0.0, 1.0), "right": (0.0, 0.62)}[piece]
        S.append(rot.solid(box(cx0, cx1, y1 + 0.03, yc, m(3.75), m(4.05)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.030) < 0.009)[:, None], np.array((142, 146, 148), float), np.array((196, 200, 202), float)), snow=True))
        S.append(rot.solid(box(cx0, cx1, yc - 0.006, yc + 0.004, m(3.65), m(4.15)), (232, 234, 234)))
        for x in (0.1667, 0.5, 0.8333):
            if cx0 < x < cx1:
                S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, yc - 0.02, 0.007, 0, m(3.8)), (214, 218, 218)))
        return S + apron(rot, 0.5, 0.5, (176, 160, 144), TRACK)
    return model


JI_WALL, JI_BAND, JI_ROOF = (236, 190, 100), (202, 114, 66), (88, 80, 78)


def jihlava(piece):
    """Jihlava (hlavní nádraží): long, three storeys of yellow-ochre with orange-brown cornices, small windows in grey stone frames, a very low dark roof with many chimneys; in the middle a slightly projecting part,
    seven windows wide, with a flat triangular gable, a porch of small glazed barrel vaults with a blue edge; along the tracks a lean-to with a brown timber underside on slim posts (photos Jihlava hlavní nádraží
    (srpen 2024); Jihlava nadrazi; the street side on vlakemjednoduse.cz, May 2022, looked at only)"""
    def model(rot, snow):
        y0, y1, H = 0.33, 0.68, m(11.2)
        fl = ((m(1.0), m(2.7)), (m(4.6), m(6.2)), (m(8.0), m(9.5)))
        bands = ((m(3.5), m(3.9), JI_BAND), (m(7.1), m(7.45), JI_BAND), (m(10.5), m(11.2), JI_BAND))
        kw = dict(trim=(206, 200, 188), glass=PANE, floors=fl, w=0.034, socle=(170, 160, 146), socle_z=m(0.6), bands=bands, frame=0.008)
        roof = sheet_metal(JI_ROOF)
        if piece == "end":
            S = block(rot, snow, 0.0, 1.0, y0, y1, H, JI_WALL, roof, n=7, rise=m(1.7), over=0.0, **kw)
            S += block(rot, snow, 0.0, 1.0, y1, y1 + 0.085, m(3.3), JI_WALL, roof, n=5, w=0.060, floors=((m(1.0), m(2.4)),), trim=(206, 200, 188), glass=PANE, shape="flat", back=False, nside=1)
            S += [chimney(rot, x, 0.50, m(12.0), m(14.2), (186, 116, 84)) for x in (0.18, 0.50, 0.82)]
        else:
            S = block(rot, snow, 0.0, 1.0, y0, y1, H, JI_WALL, roof, n=8, rise=m(1.7), over=0.0, **kw)
            S += block(rot, snow, 0.09, 0.91, y1 - 0.02, y1 + 0.045, H + m(0.7), JI_WALL, roof, n=7, shape=None, back=False, nside=0, **kw)
            S.append(rot.solid(box(0.08, 0.92, y1 - 0.09, y1 + 0.052, H + m(0.5), H + m(0.85)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], np.array(JI_ROOF, float), np.array(JI_BAND, float)), snow=True))
            S.append(rot.solid(gable_prism(0.27, 0.73, y1 - 0.06, y1 + 0.056, H + m(0.7), H + m(2.5), "y"), mat=lambda ctx: np.where((seen(ctx, "S") & (np.abs(ctx.x - 0.5) / 0.23 + (ctx.z - H - m(0.7)) / m(1.8) < 0.74))[:, None], np.array(JI_WALL, float),
                                                                                                                            np.where((np.abs(ctx.n[:, 1]) > 0.7)[:, None], np.array(JI_BAND, float), np.array(JI_ROOF, float))), snow=True))
            S.append(board(rot, 0.42, 0.58, y1 + 0.045, m(7.0), m(7.8)))

            def vaults(p):                                                  # three small barrel vaults over the entrance
                x, y, z = p
                u = np.mod(x / TW - 0.32, 0.12) - 0.06
                top = m(3.3) + m(1.0) * np.sqrt(np.clip(1 - (u / 0.058) ** 2, 0, 1))
                d = sd_box(p, (0.32, y1 + 0.045, m(3.0)), (0.68, y1 + 0.165, m(4.5)))
                return np.maximum(d, (z / ZW - top) * ZW * 0.6)
            S.append(rot.solid(vaults, mat=lambda ctx: np.where((ctx.y > y1 + 0.155)[:, None], np.where((np.mod(ctx.z, 1.2) < 0.4)[:, None], np.array((44, 96, 184), float), np.array((168, 194, 210), float)), np.array((182, 202, 214), float)), snow=True))
            S.append(rot.solid(box(0.325, 0.675, y1 + 0.155, y1 + 0.168, m(3.0), m(3.5)), (40, 88, 178)))
            for x in (0.326, 0.44, 0.56, 0.674):
                S.append(rot.solid(box(x - 0.006, x + 0.006, y1 + 0.150, y1 + 0.164, 0, m(3.1)), (56, 84, 140)))
            for a, b in ((0.0, 0.31), (0.69, 1.0)):
                S += block(rot, snow, a, b, y1, y1 + 0.085, m(3.3), JI_WALL, roof, n=2, w=0.060, floors=((m(1.0), m(2.4)),), trim=(206, 200, 188), glass=PANE, shape="flat", back=False, nside=1)
            S += [chimney(rot, x, 0.50, m(12.0), m(14.2), (186, 116, 84)) for x in (0.14, 0.86)]
        S += track_roof(rot, 0.0, 1.0, y0, m(4.1), depth=0.165, sheet=(110, 106, 102), post=(70, 64, 60), n=4, drop=0.8)
        if piece != "end":
            S.append(track_board(rot, 0.42, 0.58, y0 - 0.167, m(3.2), m(4.0)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


SV_RED, SV_CREAM = (164, 74, 62), (238, 228, 200)


def svetla(right):
    """Světlá nad Sázavou, one of two mirrored halves: red brick with cream corner blocks, window frames and bands on a sandstone foot, a shallow projecting part with a low gable of brown boards, a grey metal roof
    (photos Světlá nad Sázavou, nádražní budova, z ulice; Před stanicí 132, after the repair of 2021-24)"""
    def model(rot, snow):
        X = (lambda a, b: (1 - b, 1 - a)) if right else (lambda a, b: (a, b))
        y0, y1, H = 0.33, 0.68, m(7.8)
        fl = ((m(0.9), m(3.0)), (m(4.8), m(6.6)))
        kw = dict(trim=SV_CREAM, glass=(66, 76, 88), floors=fl, w=0.046, socle=(206, 178, 138), socle_z=m(0.6), frame=0.013, bands=((m(3.7), m(4.4), SV_CREAM), (H - m(0.7), H, SV_CREAM)))

        def corners(edges):
            def f(ctx, out):
                keep = np.all(np.abs(out - np.array(SV_RED, float)) < 9, axis=1)
                out = np.where(keep[:, None], brick_rows(SV_RED)(ctx, out), out)
                s = np.min([np.abs(ctx.x - e) for e in edges], axis=0)
                on = (np.abs(ctx.n[:, 1]) > 0.7) & (s < 0.020) & (np.mod(ctx.z, m(0.75)) < m(0.6)) | (np.abs(ctx.n[:, 0]) > 0.7) & (np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)) < 0.020) & (np.mod(ctx.z, m(0.75)) < m(0.6))
                return paint(out, on & (ctx.z > m(0.6)), SV_CREAM)
            return f
        roof = sheet_metal((116, 120, 126))
        a, b = X(0.06, 1.0)
        c = [X(v, v)[0] for v in (0.13, 0.225, 0.70, 0.79, 0.88, 0.965)]
        S = block(rot, snow, a, b, y0, y1, H, SV_RED, roof, xs=c, nside=2, rise=m(1.9), over=0.022, extra=corners(X(0.06, 0.06)[:1]), **{**kw, "w": 0.040})
        g0, g1 = X(0.30, 0.62)
        boards_ = lambda ctx, out: np.where((np.abs(ctx.n[:, 1]) > 0.7)[:, None], planks((104, 74, 52))(ctx), out)
        S += block(rot, snow, g0, g1, y0 - 0.03, y1 + 0.03, H + m(0.3), SV_RED, roof, xs=(g0 + 0.09, g1 - 0.09), nside=0, shape="y", rise=m(1.7), over=0.028, gable=boards_, extra=corners((g0, g1)), **kw)
        S.append(chimney(rot, X(0.72, 0.72)[0], 0.52, m(8.6), m(11.0), (176, 92, 74)))
        if not right:
            S.append(board(rot, 0.80, 0.985, y1 + 0.002, m(3.6), m(4.5)))
            S.append(track_board(rot, 0.78, 0.98, y0 - 0.002, m(3.6), m(4.5)))
        return S + apron(rot, 0.5, 0.5, (158, 152, 144), (166, 160, 150))
    return model


def zdar(piece):
    """Žďár nad Sázavou: the hall of the 1950s in pale grey plaster, a tall frame with seven window strips between flat pillars, below them the low part with its pale yellow edge and the blue mosaic of the sea floor on
    both sides of the doors; wings in pale yellow with flat roofs (photos Hala Č.D. ve Žďáru nad Sázavou, 2016; Žďár nad Sázavou, nádraží, mozaika, 2026)"""
    def model(rot, snow):
        y0, y1 = 0.30, 0.67
        if piece == "wing":
            S = block(rot, snow, 0.0, 1.0, y0 + 0.02, y1 - 0.02, m(7.2), (240, 224, 172), flat((150, 150, 146)), trim=(248, 246, 236), glass=PANE, floors=((m(1.1), m(2.9)), (m(4.6), m(6.2))), n=6, w=0.082, socle=(176, 170, 158),
                      socle_z=m(0.7), shape="flat", nside=2, frame=0.008)
            S += track_roof(rot, 0.0, 1.0, y0 + 0.02, m(3.9), depth=0.15, sheet=(140, 140, 138), post=(120, 122, 124), n=4, drop=0.2)
            return S + apron(rot, 0.5, 0.5, (182, 164, 138), TRACK)
        H = m(11.0)

        def wall(ctx):
            out = flat((218, 216, 210), 5)(ctx)
            f = seen(ctx, "S")
            fr = f & (ctx.x > 0.10) & (ctx.x < 0.90) & (ctx.z > m(4.4)) & (ctx.z < m(9.9))
            out = paint(out, fr, (236, 234, 228))
            u = np.mod(ctx.x - 0.115, 0.110)
            pane = fr & (ctx.x > 0.115) & (ctx.x < 0.885) & (u > 0.014) & (u < 0.096) & (ctx.z < m(9.5))
            out = paint(out, pane, (92, 108, 114))
            out = paint(out, pane & ((np.abs(u - 0.055) < 0.004) | (np.abs(ctx.z - m(6.0)) < 0.35) | (np.abs(ctx.z - m(7.9)) < 0.35)), (206, 208, 204))
            out = openings(ctx, out, "N", 0.10, 0.90, m(4.8), m(9.0), 0.114, 0.034, (92, 108, 114))
            out = openings(ctx, out, "N", 0.20, 0.80, m(0.3), m(2.8), 0.10, 0.03, (70, 80, 88))
            return paint(out, ctx.z > H - m(0.45), (238, 226, 178))
        S = [rot.solid(box(0.02, 0.98, y0, y1, 0, H), mat=wall), flat_roof(rot, 0.0, 1.0, y0 - 0.02, y1 + 0.02, H - 0.2, (158, 158, 154)), rot.solid(box(0.0, 1.0, y1 - 0.02, y1 + 0.014, H - m(0.25), H + m(0.15)), (238, 232, 204), snow=True)]

        def mosaic(ctx):
            out = flat((44, 118, 186), 30)(ctx)
            c = np.sin(ctx.x * 60) * np.cos(ctx.z * 1.1 + ctx.x * 22)
            out = paint(out, c > 0.45, (78, 176, 196))
            out = paint(out, c < -0.62, (24, 72, 148))
            out = paint(out, (np.sin(ctx.x * 95 + 2) * np.sin(ctx.z * 1.7 + 1) > 0.80), (232, 146, 62))
            out = paint(out, np.sin(ctx.x * 41 + 4) * np.sin(ctx.z * 1.3) > 0.88, (226, 214, 120))
            door = np.abs(ctx.x - 0.5) < 0.115
            out = paint(out, door, (206, 210, 208))
            out = paint(out, door & (np.mod(ctx.x - 0.5, 0.0575) > 0.008) & (ctx.z < m(2.6)), (62, 72, 80))
            return paint(out, (ctx.z < 0.8) & ~door, (150, 146, 138))
        S += [rot.solid(box(0.10, 0.90, y1, y1 + 0.035, 0, m(3.4)), mat=mosaic), rot.solid(box(0.08, 0.92, y1 - 0.01, y1 + 0.085, m(3.4), m(4.0)), (240, 226, 176), snow=True),
              board(rot, 0.40, 0.60, y1 + 0.076, m(4.0), m(4.9))]
        for x in (0.088, 0.912):
            S.append(rot.solid(box(x - 0.008, x + 0.008, y1, y1 + 0.080, 0, m(3.4)), (238, 228, 188)))
        S += track_roof(rot, 0.0, 1.0, y0, m(3.9), depth=0.17, sheet=(140, 140, 138), post=(120, 122, 124), n=4, drop=0.2)
        return S + apron(rot, 0.5, 0.5, (182, 164, 138), TRACK)
    return model


TR_WALL, TR_STRIP, TR_ROOF = (242, 206, 132), (222, 170, 88), (172, 62, 52)


def trebic(piece):
    """Třebíč: light ochre plaster with darker strips, bands and foot, a two-storey block with red sheet gables on all sides, long one-storey wings under a low red roof, a timber lean-to on dark brown posts along the
    whole track side (photos on vlakemjednoduse.cz of August 2021, 35 and 42, looked at only; the shape: Train station in Třebíč, 2009)"""
    def model(rot, snow):
        y0, y1 = 0.36, 0.67
        roof = sheet_metal(TR_ROOF)

        def strips(edges, H):
            def f(ctx, out):
                v = np.abs(ctx.n[:, 2]) < 0.5
                s = np.min([np.abs(ctx.x - e) for e in edges], axis=0)
                return paint(out, v & ((np.abs(ctx.n[:, 1]) > 0.7) & (s < 0.013) | (ctx.z > H - m(0.45))), TR_STRIP)
            return f
        kw = dict(trim=(236, 226, 200), glass=(62, 68, 76), socle=(196, 142, 78), socle_z=m(0.7), frame=0.004)
        if piece == "wing":
            H = m(4.3)

            def glazed(ctx, out):
                out = strips((0.0, 0.25, 0.5, 0.75, 1.0), H)(ctx, out)
                return openings(ctx, out, "S", 0.035, 0.215, m(0.7), m(3.5), 0.045, 0.008, (74, 92, 104), (58, 62, 68))
            S = block(rot, snow, 0.0, 1.0, y0, y1, H, TR_WALL, roof, floors=((m(1.3), m(2.9)),), xs=(0.345, 0.405, 0.60, 0.66, 0.85, 0.91), w=0.032, rise=m(1.3), over=0.0, extra=glazed, nside=2, bands=((m(3.3), m(3.5), TR_STRIP),), **kw)
        else:
            H = m(7.6)
            S = block(rot, snow, 0.14, 0.86, y0, y1, H, TR_WALL, roof, floors=((m(1.3), m(2.9)), (m(4.7), m(6.4))), xs=(0.20, 0.26, 0.74, 0.80), w=0.032, rise=m(3.0), over=0.020, extra=strips((0.14, 0.32, 0.68, 0.86), H), nside=2,
                      bands=((m(3.7), m(4.0), TR_STRIP),), **kw)
            S += block(rot, snow, 0.32, 0.68, y0 - 0.02, y1 + 0.035, H + m(0.2), TR_WALL, roof, floors=((m(1.3), m(2.9)), (m(4.7), m(6.4))), xs=(0.40, 0.50, 0.60), w=0.032, shape="y", rise=m(3.2), over=0.024, nside=0,
                       extra=strips((0.32, 0.68), 99), bands=((m(3.7), m(4.0), TR_STRIP),), **kw)
            sz = lambda p: np.hypot(p[0] - 0.5 * TW, (p[2] / ZW - m(8.0)) * ZW)
            S.append(rot.solid(lambda p: np.maximum(sd_box(p, (0.475, y1 + 0.030, m(7.5)), (0.525, y1 + 0.041, m(8.5))), sz(p) - 3.2), (28, 84, 168)))
            S += [chimney(rot, x, 0.50, m(9.6), m(12.4), (176, 74, 58)) for x in (0.26, 0.76)]
            for a, b in ((0.0, 0.14), (0.86, 1.0)):
                S += block(rot, snow, a, b, y0, y1, m(4.3), TR_WALL, roof, floors=((m(1.3), m(2.9)),), n=1, w=0.032, rise=m(1.3), over=0.0, nside=0, bands=((m(3.3), m(3.5), TR_STRIP),), **kw)
        S += track_roof(rot, 0.0, 1.0, y0 - (0.02 if piece != "wing" else 0), m(3.8), depth=0.165, sheet=(164, 66, 54), post=(92, 58, 42), n=5, drop=0.9)
        if piece != "wing":
            S.append(track_board(rot, 0.41, 0.59, y0 - 0.187, m(3.0), m(3.9)))
        return S + apron(rot, 0.5, 0.5, STREET, (184, 182, 176))
    return model


def nove_mesto(rot, snow):
    """Nové Město na Moravě: the old two-storey house in pale blue-grey under a tall dark brown gable roof, round its foot the modern flat hall of dark grey glazed tiles with light joints, the white letters of the name
    on a band of grey perforated steel (photos Nové Město na Moravě, nádraží, 2018 (3); Overview of train station Nové Město na Moravě)"""
    roof = tiles((92, 62, 54), dark=0.86)
    S = block(rot, snow, 0.20, 0.72, 0.36, 0.64, m(8.0), (212, 218, 228), roof, trim=(150, 156, 166), glass=(56, 60, 68), floors=((m(4.7), m(6.1)),), xs=(0.28, 0.36, 0.56, 0.64), w=0.034, rise=m(4.0), over=0.030, nside=2, frame=0.004,
              extra=lambda ctx, out: openings(ctx, out, "E", 0.44, 0.56, m(8.6), m(9.7), 0.06, 0.026, (56, 60, 68)))
    S += [chimney(rot, x, 0.50, m(11.0), m(13.2), (188, 120, 96)) for x in (0.32, 0.46, 0.60)]

    def dark(ctx):
        out = flat((70, 74, 80), 6)(ctx)
        j = (np.mod(ctx.z, 1.3) < 0.28) | (np.mod(ctx.x + ctx.y + 0.02 * np.mod(np.floor(ctx.z / 1.3), 2), 0.040) < 0.005)
        out = np.where(j[:, None], np.array((116, 120, 126), float), out)
        out = openings(ctx, out, "S", 0.40, 0.72, 0.2, m(2.8), 0.08, 0.010, (48, 60, 72), (34, 36, 40))
        return openings(ctx, out, "N", 0.30, 0.70, 0.2, m(2.8), 0.08, 0.014, (48, 60, 72), (34, 36, 40))
    S += [rot.solid(box(0.08, 0.94, 0.30, 0.76, 0, m(3.3)), mat=dark), rot.solid(box(0.06, 0.98, 0.27, 0.86, m(3.3), m(3.7)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((206, 208, 208), 5)(ctx), np.array((176, 180, 184), float)), snow=True)]
    S.append(rot.solid(box(0.36, 0.98, 0.853, 0.863, m(3.1), m(4.6)), mat=lambda ctx: np.where(((np.mod(ctx.x, 0.012) < 0.005) & (np.mod(ctx.z, 1.0) < 0.5))[:, None], np.array((84, 88, 94), float), np.array((120, 124, 130), float))))
    S.append(letters(rot, 0.41, 0.93, 0.866, m(3.4), m(4.25), (250, 250, 250), pitch=0.030, duty=0.62))
    S.append(board(rot, 0.36, 0.56, 0.641, m(6.5), m(7.3)))
    for x in (0.42, 0.66, 0.92):
        S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.835, 0.006, 0, m(3.3)), (66, 70, 76)))
    return S + apron(rot, 0.5, 0.5, (178, 168, 152), TRACK)


MODELS = {
    "vys_attic_rantirov": red_attic((128, 46, 50), (228, 208, 164), _timbered((206, 156, 74), (86, 46, 42)), sheet_metal((120, 110, 104)), brick=True),
    "vys_attic_pocatky": red_attic((124, 38, 42), (230, 206, 158), _timbered((198, 146, 66), (92, 50, 40)), sheet_metal((150, 66, 56)), canopy=(112, 60, 46), sheet=(156, 84, 62)),
    "vys_attic_batelov": red_attic((200, 118, 98), (236, 220, 184), _boards((84, 50, 46)), tiles((74, 76, 82), dark=0.86), brick=True, canopy=(108, 58, 44), sheet=(78, 84, 88)),
    "vys_attic_trest": red_attic((238, 230, 204), (234, 190, 162), _boards((58, 52, 52)), tiles((196, 104, 70), dark=0.86), canopy=(66, 78, 74), sheet=(112, 118, 116)),
    "vys_attic_telc": red_attic((236, 206, 130), (222, 218, 208), _boards((92, 66, 50)), tiles((84, 84, 88), dark=0.86)),
    "vys_jm_letters": jihlava_mesto("letters"), "vys_jm_middle": jihlava_mesto("middle"), "vys_jm_canopy": jihlava_mesto("canopy"),
    "vys_hb_left": havlickuv_brod("left"), "vys_hb_glass": havlickuv_brod("glass"), "vys_hb_right": havlickuv_brod("right"),
    "vys_jihlava_end": jihlava("end"), "vys_jihlava_middle": jihlava("middle"), "vys_svetla_left": svetla(False), "vys_svetla_right": svetla(True), "vys_zdar_hall": zdar("hall"), "vys_zdar_wing": zdar("wing"),
    "vys_trebic_block": trebic("block"), "vys_trebic_wing": trebic("wing"), "vys_nove_mesto": nove_mesto,
    "vys_attic_pacov": red_attic((228, 146, 78), (246, 244, 240), lambda z0: flat((210, 204, 206), 5), sheet_metal((92, 104, 122))),
}

"""Buildings at the stations of the Ústecký kraj (group StationsULK) on stationkit.py, after the lists of the Ústecký timetable session (28 December 2026) and the photographs named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, board, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter
from stations_hkk import corners
from stations_kvk import arc_attic, arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import end_gables
from village import flat, m, sheet_metal, tiles

STONE, BLACK = (222, 200, 152), (46, 48, 54)


def _sandstone(ctx):
    out = flat(STONE, 9)(ctx)
    row = np.floor(ctx.z / 1.25)
    s = np.where(np.abs(ctx.n[:, 1]) > np.abs(ctx.n[:, 0]), ctx.x, ctx.y)
    return np.where(((np.mod(ctx.z, 1.25) < 0.25) | (np.mod(s + row * 0.021, 0.052) < 0.005))[:, None], out - 22, out)


def zatec_terminal(rot, snow):
    """Žatec, the bus terminal (2015): low blocks of pale yellow sandstone with passages between them under one thin black flat roof with the white name along its edge, out of which a windowless round drum of the same stone rises (photos Žatec
    autobusové nádraží; Žatec, autobusové nádraží (1), August 2026)"""
    H = m(4.2)

    def wall(ctx):
        out = _sandstone(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        d = f & (np.abs(ctx.x - 0.46) < 0.050) & (ctx.z < m(2.8))
        out = paint(out, d, (112, 42, 44))
        w = f & (np.abs(ctx.x - 0.86) < 0.060) & (ctx.z > m(0.8)) & (ctx.z < m(2.8))
        return paint(out, w, (74, 86, 96))
    S = [rot.solid(box(a, b, 0.32, 0.62, 0, H), mat=wall) for a, b in ((0.06, 0.22), (0.34, 0.60), (0.74, 0.96))]
    S += [rot.solid(box(0.0, 1.0, 0.24, 0.74, H, H + m(0.55)), BLACK, snow=True), flat_roof(rot, 0.0, 1.0, 0.24, 0.74, H + m(0.55) - 0.2, (92, 92, 96)), letters(rot, 0.18, 0.72, 0.742, H - 0.1, H + m(0.5), (244, 244, 244), pitch=0.022, duty=0.66)]
    S += [rot.solid(lambda p: np.maximum(sd_cyl_z(p, 0.60, 0.46, 0.135, 0, m(8.0)), 0 * p[0] - 200), mat=_sandstone), rot.solid(lambda p: sd_cyl_z(p, 0.60, 0.46, 0.125, m(8.0) - 0.4, m(8.0) + 0.1), (150, 148, 142), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.715, 0.006, 0, H), BLACK) for x in (0.04, 0.28, 0.67, 0.97)]
    return S + apron(rot, 0.5, 0.5, (176, 170, 160), (170, 166, 158))


# ----------------------------------------------------------------- Most
DGLASS, OCHRE, CREAMSTONE = (62, 74, 90), (206, 164, 92), (214, 204, 180)


def _grid(ctx, pitch, storey, light=(150, 160, 170), glass=DGLASS):
    """a metal and glass front with light window lines"""
    out = flat(glass, 5)(ctx)
    s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
    out = np.where((np.mod(s, pitch) < pitch * 0.16)[:, None], np.array(light, float) - 26, out)
    out = np.where((np.mod(ctx.z, storey) < storey * 0.30)[:, None], np.array((44, 52, 64), float), out)
    return np.where((np.mod(ctx.z - storey * 0.30, storey) < 0.30)[:, None], np.array(light, float), out)


def most_tower(rot, snow):
    """Most (Josef Danda, 1970s), the town's landmark: the tower of fourteen storeys, dark grey-blue glass and metal with light window lines, narrow light end walls, flat (atlasdrah.net 13300, 13, September 2022, looked at only)"""
    x0, x1, y0, y1, H = 0.21, 0.79, 0.17, 0.50, m(17.9)                       # as tall as its cell allows

    def w(ctx):
        out = _grid(ctx, 0.040, m(1.24))
        end = np.abs(ctx.n[:, 0]) > 0.7
        out = np.where((end & (np.abs(ctx.y - (y0 + y1) / 2) > 0.045))[:, None], flat((206, 206, 200), 5)(ctx), out)
        return np.where((ctx.z > H - m(1.3))[:, None], np.array((70, 76, 86), float), out)
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=w), gutter(rot, x0 - 0.004, x1 + 0.004, y0 - 0.004, y1 + 0.004, H, m(0.3), (92, 98, 106)), flat_roof(rot, x0 - 0.01, x1 + 0.01, y0 - 0.01, y1 + 0.01, H + m(0.3) - 0.2, (120, 122, 126)), rot.solid(box(0.40, 0.58, 0.28, 0.42, H, H + m(0.8)), (104, 108, 114), snow=True)]
    S += [rot.solid(box(0.0, 1.0, 0.24, 0.70, 0, m(3.0)), mat=lambda ctx: _ochre(ctx)), flat_roof(rot, -0.02, 1.02, 0.22, 0.72, m(3.0) - 0.1, (150, 146, 140))]
    return S + apron(rot, 0.5, 0.5, (184, 178, 168), (176, 168, 158))


def _ochre(ctx):
    out = flat(OCHRE, 9)(ctx)
    out = np.where((np.mod(ctx.z, 1.0) < 0.26)[:, None], out - 20, out)
    w = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(1.0)) & (ctx.z < m(2.6)) & (np.mod(ctx.x, 0.125) > 0.045)
    return paint(out, w, (70, 82, 94))


def most_hall(rot, snow):
    """Most, the huge hall beside the tower: one glass wall to the square, narrow aluminium uprights from the pavement to the roof, brownish glass, above them a wide sloping light metal edge that juts out, the blue board over a flat canopy at
    the doors (vlakemjednoduse.cz, 2019, looked at only)"""
    y0, y1, H = 0.30, 0.74, m(9.4)

    def w(ctx):
        out = flat((112, 98, 82), 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where((np.mod(ctx.z, m(2.3)) < 0.4)[:, None], np.array((150, 152, 150), float), out)
        out = np.where((np.mod(s, 0.0417) < 0.008)[:, None], np.array((206, 210, 212), float), out)
        return paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.10) & (ctx.z < m(2.6)), (54, 58, 64))

    def edge(p):
        z, y = p[2] / ZW, p[1] / TW
        k = np.clip((z - H) / m(1.9), 0, 1)
        return np.maximum(np.maximum(-p[0], p[0] - TW), np.maximum(np.maximum(y0 - 0.02 - 0.05 * k - y, y - y1 - 0.02 - 0.06 * k) * TW * 0.9, np.maximum(H - z, z - H - m(1.9)) * ZW))
    S = [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=w), rot.solid(edge, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((158, 158, 154), 5)(ctx), np.where((np.mod(ctx.x, 0.05) < 0.005)[:, None], np.array((196, 200, 202), float), np.array((220, 224, 224), float))), snow=True)]
    S += [rot.solid(box(0.30, 0.70, y1, y1 + 0.10, m(2.9), m(3.3)), (214, 216, 214), snow=True), board(rot, 0.41, 0.59, y1 + 0.09, m(3.3), m(4.4))] + [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 + 0.090, 0.006, 0, m(2.9)), (190, 194, 196)) for x in (0.32, 0.68)]
    return S + apron(rot, 0.5, 0.5, (184, 178, 168), (176, 168, 158))


def most_block(rot, snow):
    """Most, the long three-storey block along the tracks: dark glass under a thin red line, a ground floor of yellow-ochre brick tiles, a pale sandstone end wall"""
    y0, y1, H = 0.32, 0.68, m(10.4)

    def w(ctx):
        out = _grid(ctx, 0.0417, m(3.3))
        end = np.abs(ctx.n[:, 0]) > 0.7
        out = np.where(end[:, None], flat(CREAMSTONE, 6)(ctx), out)
        out = np.where((ctx.z < m(3.5))[:, None], _ochre(ctx), out)
        return np.where((ctx.z > H - m(0.45))[:, None], np.array((196, 52, 48), float), out)
    return [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=w), gutter(rot, 0.0, 1.0, y0 - 0.004, y1 + 0.004, H, m(0.25), (92, 98, 106)), flat_roof(rot, -0.02, 1.02, y0 - 0.01, y1 + 0.01, H + m(0.25) - 0.2, (134, 134, 134)), *track_roof(rot, 0.0, 1.0, y0, m(3.7), depth=0.13, sheet=(150, 148, 138), post=(38, 48, 84), n=4, drop=0.4),
            track_board(rot, 0.40, 0.60, y0 - 0.135, m(3.0), m(4.0))] + apron(rot, 0.5, 0.5, (184, 178, 168), (176, 168, 158))


# ----------------------------------------------------------------- Děčín
DSTONE, DROOF, DGREEN = (206, 180, 148), tiles((184, 88, 64), dark=0.86), (36, 108, 84)


def _stone(ctx, out):
    side_ = np.abs(ctx.n[:, 2]) < 0.5
    s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
    r = np.floor(ctx.z / 1.4)
    near = np.abs(out - np.array(DSTONE, float)).max(1) < 14
    return np.where((side_ & near & ((np.mod(ctx.z, 1.4) < 0.25) | (np.mod(s + r * 0.024, 0.060) < 0.004)))[:, None], out - 16, out)


def _veranda(rot, a, b, y0):
    return track_roof(rot, a, b, y0, m(4.6), depth=0.155, sheet=(170, 92, 70), post=DGREEN, n=max(2, int(round((b - a) * 5))), drop=1.0)


def decin_block(rot, snow, gable=False):
    """Děčín hl. n. (1850s), a middle or end block: warm grey-beige sandstone, three low storeys, stone cornices and small square attic windows under a flat hipped red tile roof, a veranda on dark green cast iron columns along the tracks
    (photo Děčín hlavní nádraží (2021); atlasdrah.net 13200, 19)"""
    x0, x1, y0, y1, H = 0.12, 0.88, 0.32, 0.72, m(10.6)
    xs = [0.21, 0.355, 0.50, 0.645, 0.79]

    def extra(ctx, out):
        out = _stone(ctx, out)
        for z in (m(4.4), m(8.1), m(10.2)):
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - z) < 0.45), (228, 208, 180))
        for f in ("S", "N"):
            out = arches(ctx, out, xs, 0.060, m(0.3), m(2.4), (48, 76, 72), (228, 208, 180), face=f)
        return out
    S = block(rot, snow, x0, x1, y0, y1, H, DSTONE, DROOF, trim=(228, 208, 180), glass=(66, 78, 82), floors=((m(5.0), m(7.2)), (m(8.7), m(9.7))), xs=xs, w=0.044, shape="hip", rise=m(1.8), ridge=0.4, nside=3, frame=0.007, extra=extra, noise=9)
    if gable:
        S.append(rot.solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - 0.5) - 0.20) * TW, (np.abs(p[1] / TW - y1) - 0.022) * TW), np.maximum(H - 0.5 - p[2] / ZW, p[2] / ZW - H - m(2.0) * (1 - np.abs(p[0] / TW - 0.5) / 0.20)) * ZW * 0.6), mat=lambda ctx: _stone(ctx, flat(DSTONE, 9)(ctx)), snow=True))
        S.append(board(rot, 0.36, 0.64, y1 + 0.002, m(4.6), m(5.4)))
    S += [chimney(rot, x, 0.52, H + m(0.6), H + m(2.8), (196, 110, 84)) for x in (0.30, 0.70)]
    for a, b in ((0.0, x0), (x1, 1.0)):
        S += _decin_low(rot, snow, a, b)
    return S + _veranda(rot, 0.0, 1.0, y0) + apron(rot, 0.5, 0.5, (176, 170, 160), (180, 174, 162))


def _decin_low(rot, snow, a, b):
    y0, y1, H = 0.35, 0.68, m(6.8)
    n = max(1, int(round((b - a) * 7)))
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]

    def extra(ctx, out):
        out = _stone(ctx, out)
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(4.3)) < 0.45), (228, 208, 180))
        for f in ("S", "N"):
            out = arches(ctx, out, xs, 0.064, m(0.2), m(2.4), (48, 76, 72), (228, 208, 180), face=f)
        return out
    return block(rot, snow, a, b, y0, y1, H, DSTONE, DROOF, trim=(228, 208, 180), glass=(66, 78, 82), floors=((m(4.8), m(6.0)),), xs=xs, w=0.050, shape="x", rise=m(1.9), over=0.0, nside=0, frame=0.007, extra=extra, noise=9)


def decin_wing(rot, snow):
    """Děčín hl. n., a piece of the long two-storey wings: round-arched windows and doors one beside the other, above them a plain floor with small windows, red tiles, the green iron veranda (the same photographs)"""
    return _decin_low(rot, snow, 0.0, 1.0) + _veranda(rot, 0.0, 1.0, 0.35) + apron(rot, 0.5, 0.5, (176, 170, 160), (180, 174, 162))


# ----------------------------------------------------------------- Teplice
TCREAM, TRED, TROOF = (244, 236, 210), (188, 92, 66), (68, 70, 76)


def _brows(ctx, out, xs, w, z0, spring, face):
    """round-arched windows under brick-red arches"""
    f = seen(ctx, face)
    for x in xs:
        u = np.abs(ctx.x - x)
        for k, col in ((w / 2 + 0.014, TRED), (w / 2, (84, 70, 62))):
            top = spring + np.sqrt(np.clip(1 - (u / k) ** 2, 0, 1)) * k * TW / ZW * 0.9
            on = f & (u < k) & (ctx.z < top) & (ctx.z > (spring - m(0.3) if col == TRED else z0))
            out = paint(out, on, col)
    return out


def _teplice(rot, snow, a, b, H, y0, y1, rows, n, twin=0.0, roof=True):
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]

    def extra(ctx, out):
        side_ = np.abs(ctx.n[:, 2]) < 0.5
        out = paint(out, side_ & (ctx.z > H - m(0.9)) & (ctx.z < H - m(0.5)) & (np.mod(ctx.x + ctx.y, 0.026) < 0.013), TRED)
        for z in (m(4.4), m(8.3)):
            out = paint(out, side_ & (np.abs(ctx.z - z) < 0.35) & (ctx.z < H - m(1.0)), (214, 200, 168))
        for f in ("S", "N"):
            for z0, sp in rows:
                out = _brows(ctx, out, xs, 0.048, z0, sp, f)
        return out
    S = block(rot, snow, a, b, y0, y1, H, TCREAM, sheet_metal(TROOF) if roof else None, trim=TCREAM, glass=(84, 70, 62), floors=(), xs=[], shape="x" if roof else None, rise=m(1.5), over=0.006, nside=0, extra=extra, noise=4, socle=(206, 194, 168), socle_z=m(0.7))
    return S


def teplice_wing(rot, snow):
    """Teplice v Čechách (1858, repaired outside until 2024), a two-storey wing: cream-white walls, a brick-red arch over every window like an eyebrow, a frieze of small arches, a dark flat roof (photo Teplice v Čechách (train station)
    IMG 2580, February 2024)"""
    return _teplice(rot, snow, 0.0, 1.0, m(8.8), 0.36, 0.70, ((m(0.6), m(2.5)), (m(5.0), m(6.7))), 7) + track_roof(rot, 0.0, 1.0, 0.36, m(4.6), depth=0.14, sheet=(96, 84, 76), post=(74, 68, 64), n=5, drop=0.8) + apron(rot, 0.5, 0.5, (178, 172, 164), (170, 164, 156))


def teplice_low(rot, snow):
    """Teplice v Čechách, an end: the one-storey part with the same red arches"""
    return _teplice(rot, snow, 0.0, 0.94, m(5.2), 0.38, 0.68, ((m(0.6), m(2.7)),), 6) + track_roof(rot, 0.0, 0.94, 0.38, m(4.4), depth=0.14, sheet=(96, 84, 76), post=(74, 68, 64), n=5, drop=0.8) + apron(rot, 0.5, 0.5, (178, 172, 164), (170, 164, 156))


def teplice_middle(rot, snow):
    """Teplice v Čechách, the middle: three storeys between two towers with flat gables, a round clock in the left one and a rose window in the right one, before it a stone porch of three open arches with a balcony and two statues, above it the
    letters of the name (ČT24, March 2024, looked at only)"""
    y0, y1 = 0.32, 0.70
    S = _teplice(rot, snow, 0.24, 0.76, m(12.6), y0 + 0.02, y1 - 0.02, ((m(0.6), m(2.5)), (m(5.2), m(7.0)), (m(9.2), m(10.4))), 5)
    for k, (a, b) in enumerate(((0.02, 0.25), (0.75, 0.98))):
        H, xc = m(14.0), (a + b) / 2
        rows = ((m(0.6), m(2.5)), (m(5.2), m(7.0)))

        def wall(ctx, xc=xc, k=k, H=H):
            out = flat(TCREAM, 4)(ctx)
            side_ = np.abs(ctx.n[:, 2]) < 0.5
            for z in (m(4.4), m(8.3)):
                out = paint(out, side_ & (np.abs(ctx.z - z) < 0.35), (214, 200, 168))
            for f in ("S", "N"):
                for z0, sp in rows:
                    out = _brows(ctx, out, (xc - 0.050, xc + 0.050), 0.046, z0, sp, f)
                d = np.hypot((ctx.x - xc) * TW, (ctx.z - m(11.0)) * ZW)
                o = seen(ctx, f)
                out = paint(out, o & (d < 4.6), TRED)
                out = paint(out, o & (d < 3.4), (248, 248, 244) if k == 0 else (92, 78, 74))
                if k == 0:
                    out = paint(out, o & (d < 2.8) & (((np.abs(ctx.x - xc) * TW < 0.45) & (ctx.z > m(11.0))) | ((np.abs(ctx.z - m(11.0)) * ZW < 0.45) & (ctx.x > xc))), (40, 40, 44))
                else:
                    out = paint(out, o & (d < 3.4) & (np.abs(np.sin(3 * np.arctan2((ctx.z - m(11.0)) * ZW, (ctx.x - xc) * TW))) < 0.22), (226, 216, 190))
            return out

        def head(p, xc=xc, a=a, b=b, H=H):
            return np.maximum(np.maximum((np.abs(p[0] / TW - xc) - (b - a) / 2) * TW, np.maximum((y0 - 0.01) * TW - p[1], p[1] - (y1 + 0.03) * TW)), np.maximum(-p[2] / ZW, p[2] / ZW - H - m(1.5) * (1 - np.abs(p[0] / TW - xc) / ((b - a) / 2))) * ZW * 0.6)
        S += [rot.solid(head, mat=lambda ctx, wall=wall: np.where((ctx.n[:, 2] > 0.35)[:, None], flat(TROOF, 5)(ctx), wall(ctx)), snow=True)]

    def porch(ctx):
        out = flat((222, 208, 178), 6)(ctx)
        return arches(ctx, out, (0.39, 0.50, 0.61), 0.074, 0, m(2.5), (72, 60, 54), (240, 230, 204))
    S += [rot.solid(box(0.32, 0.68, y1, y1 + 0.09, 0, m(4.3)), mat=porch), rot.solid(box(0.31, 0.69, y1 - 0.01, y1 + 0.10, m(4.3), m(5.0)), mat=lambda ctx: np.where(((np.mod(ctx.x, 0.024) < 0.010) & (np.abs(ctx.n[:, 1]) > 0.7))[:, None], np.array((196, 182, 152), float), np.array((236, 226, 200), float)), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 + 0.07, 0.010, m(5.0), m(6.9)), (214, 204, 182)) for x in (0.345, 0.655)] + [rot.solid(box(0.34, 0.66, y1 - 0.018, y1 - 0.012, m(8.3), m(9.0)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.022) < 0.014)[:, None], np.array((92, 62, 52), float), np.array(TCREAM, float)))]
    return S + track_roof(rot, 0.0, 1.0, y0 - 0.01, m(4.6), depth=0.14, sheet=(96, 84, 76), post=(74, 68, 64), n=5, drop=0.8) + apron(rot, 0.5, 0.5, (178, 172, 164), (170, 164, 156))


# ----------------------------------------------------------------- Ústí nad Labem hl. n.
UGLASS, UPANEL, UYELLOW = (44, 82, 92), (206, 214, 208), (240, 208, 118)


def usti_entrance(rot, snow):
    """Ústí nad Labem hl. n., the entrance: a wide doorway under a glass field with a big white clock without a face, only hands and marks, the long blue board, pale grey-green stone panels beside it, above a full band of dark blue-green glass
    (photo Usti nad Labem Hlavni nadrazi vchod; vlakemjednoduse.cz, September 2019)"""
    y0, y1, H = 0.30, 0.74, m(10.2)

    def w(ctx):
        out = flat(UPANEL, 4)(ctx)
        out = np.where(((np.mod(ctx.x + ctx.y, 0.090) < 0.004) | (np.mod(ctx.z, m(1.7)) < 0.25))[:, None], out - 14, out)
        g = (ctx.z > m(4.9)) & (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < H - m(0.4))
        out = paint(out, g, UGLASS)
        out = paint(out, g & ((np.mod(ctx.x + ctx.y, 0.060) < 0.005) | (np.mod(ctx.z, m(1.5)) < 0.25)), (120, 150, 156))
        f = seen(ctx, "S")
        d = f & (np.abs(ctx.x - 0.5) < 0.20) & (ctx.z < m(3.5))
        out = paint(paint(out, d, (58, 62, 66)), d & (np.abs(np.abs(ctx.x - 0.5) - 0.075) < 0.010), (150, 152, 152))
        q = np.hypot((ctx.x - 0.5) * TW, (ctx.z - m(7.5)) * ZW)
        an = np.arctan2((ctx.z - m(7.5)) * ZW, (ctx.x - 0.5) * TW)
        mark = (q > 6.2) & (q < 8.6) & (np.abs(np.sin(6 * an)) < 0.30)
        hand = ((np.abs(ctx.x - 0.5) * TW < 0.7) & (ctx.z > m(7.5)) & (q < 6.0)) | ((np.abs(ctx.z - m(7.5)) * ZW < 0.7) & (ctx.x > 0.5) & (q < 4.4))
        out = paint(out, f & (mark | hand), (250, 252, 252))
        n = seen(ctx, "N")
        out = np.where((n & ~g)[:, None], flat(UYELLOW, 5)(ctx), out)
        return paint(out, n & (ctx.z > m(1.4)) & (ctx.z < m(3.4)) & (np.mod(ctx.x, 0.125) < 0.030), (76, 88, 98))
    S = [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=w), gutter(rot, 0.0, 1.0, y0 - 0.005, y1 + 0.005, H, m(0.3), (150, 156, 158)), flat_roof(rot, -0.02, 1.02, y0 - 0.01, y1 + 0.01, H + m(0.3) - 0.2, (146, 146, 144)), board(rot, 0.29, 0.71, y1 + 0.002, m(3.6), m(4.8))]
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.4), depth=0.13, sheet=(98, 104, 112), post=(34, 66, 142), n=4, drop=-1.0) + apron(rot, 0.5, 0.5, (178, 170, 162), (196, 178, 166))


def usti_wing(end):
    def model(rot, snow):
        """Ústí nad Labem hl. n., the wing (a slight curve in life, drawn straight because the piece repeats): pale grey-green stone panels below, a full band of dark blue-green glass above; the last piece joins the older house in warm yellow plaster"""
        y0, y1, H = 0.30, 0.74, m(9.4)
        x1 = 0.62 if end else 1.0

        def hall(p):
            return np.maximum(np.maximum(-p[0], p[0] - x1 * TW), np.maximum(np.maximum(y0 * TW - p[1], p[1] - y1 * TW), np.maximum(-p[2] / ZW, p[2] / ZW - H) * ZW))

        def w(ctx):
            out = flat(UPANEL, 4)(ctx)
            out = np.where(((np.mod(ctx.x, 0.090) < 0.004) | (np.mod(ctx.z, m(1.7)) < 0.25))[:, None], out - 14, out)
            south = ctx.n[:, 1] > 0.5
            g = south & (ctx.z > m(4.6)) & (ctx.z < H - m(0.4))
            out = paint(paint(out, g, UGLASS), g & ((np.mod(ctx.x, 0.060) < 0.005) | (np.mod(ctx.z, m(1.5)) < 0.25)), (120, 150, 156))
            n = seen(ctx, "N")
            out = np.where(n[:, None], flat(UYELLOW, 5)(ctx), out)
            out = paint(out, n & (ctx.z > m(1.4)) & (ctx.z < m(3.4)) & (np.mod(ctx.x, 0.125) < 0.030), (76, 88, 98))
            return np.where((ctx.n[:, 2] > 0.6)[:, None], flat((146, 146, 144), 5)(ctx), out)
        S = [rot.solid(hall, mat=w, snow=True)]
        if end:
            S += block(rot, snow, 0.62, 0.97, 0.33, 0.72, m(7.6), UYELLOW, tiles((120, 84, 72), dark=0.86), trim=(250, 238, 206), floors=((m(1.0), m(2.8)), (m(4.6), m(6.3))), n=3, w=0.046, shape="x", rise=m(2.0), over=0.012, nside=2, socle=(134, 96, 78), socle_z=m(0.8), frame=0.007)
        return S + track_roof(rot, 0.0, x1, y0, m(4.4), depth=0.13, sheet=(98, 104, 112), post=(34, 66, 142), n=4, drop=-1.0) + apron(rot, 0.5, 0.5, (178, 170, 162), (196, 178, 166))
    return model


# ----------------------------------------------------------------- Lovosice
LRED, LWHITE = (170, 74, 56), (246, 246, 242)


def _ceramic(ctx):
    out = flat(LRED, 9)(ctx)
    s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
    return np.where(((np.mod(ctx.z, 1.1) < 0.22) | (np.mod(s, 0.022) < 0.003))[:, None], out - 18, out)


def lovosice_hall(rot, snow):
    """Lovosice (Josef Danda, 1968; rebuilt until April 2026), the tall hall: a high glass wall of large panes between two brick-red tiled pillars, framed by a smooth white frame that widens upwards, behind it a low barrel roof, grey letters on the
    white beam (novinky.cz, April 2026, looked at only)"""
    x0, x1, y0, y1, H = 0.12, 0.88, 0.28, 0.72, m(11.0)

    def w(ctx):
        out = _ceramic(ctx)
        for f in ("S", "N"):
            o = seen(ctx, f)
            g = o & (np.abs(ctx.x - 0.5) < 0.255) & (ctx.z < H - m(1.6))
            out = paint(out, g, (92, 116, 128))
            out = paint(out, g & ((np.mod(ctx.x - 0.5 + 0.0425, 0.085) < 0.005) | (np.mod(ctx.z, m(2.4)) < 0.3)), (190, 200, 204))
        return paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.085) & (ctx.z < m(2.6)), (48, 54, 60))

    def frame(p):
        x, z = np.abs(p[0] / TW - 0.5), p[2] / ZW
        out_ = 0.355 + 0.045 * np.clip(z / H, 0, 1.2)
        ring = np.maximum(x - out_, np.maximum(0.320 + 0.030 * np.clip(z / H, 0, 1.2) - x, z * 0 - 1))
        beam = np.maximum(x - out_, (H - m(1.4) - z) * ZW / TW)
        d = np.minimum(ring, beam) * TW * 0.8
        return np.maximum(np.maximum(d, np.maximum((y1 - 0.02) * TW - p[1], p[1] - (y1 + 0.075) * TW)), np.maximum(-z, z - H - m(0.4)) * ZW)
    S = [rot.solid(box(x0, x1, y0, y1, 0, H - m(0.6)), mat=w), rot.solid(frame, LWHITE, snow=True)]
    S.append(rot.solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - 0.5) - 0.37) * TW, (np.abs(p[1] / TW - (y0 + y1) / 2) - 0.215) * TW), (p[2] / ZW - H + m(0.6) - m(1.5) * np.sqrt(np.clip(1 - ((p[0] / TW - 0.5) / 0.375) ** 2, 0, 1))) * ZW * 0.6), mat=flat((150, 152, 154), 6), snow=True))
    S += [rot.solid(box(0.36, 0.64, y1 + 0.074, y1 + 0.080, H - m(1.1), H - m(0.3)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.036) < 0.024)[:, None], np.array((104, 110, 116), float), np.array(LWHITE, float))), rot.solid(box(0.31, 0.34, y1 + 0.074, y1 + 0.080, H - m(1.1), H - m(0.3)), (236, 112, 40))]
    for a, b in ((0.0, x0), (x1, 1.0)):
        S += _lovosice_low(rot, a, b)
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.2), depth=0.13, sheet=(104, 108, 114), post=(66, 70, 76), n=4, drop=-0.8) + apron(rot, 0.5, 0.5, (190, 186, 178), (200, 200, 196))


def _lovosice_low(rot, a, b):
    y0, y1, H = 0.34, 0.68, m(4.6)

    def w(ctx):
        out = _ceramic(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(0.9)) & (ctx.z < m(2.9)) & (np.mod(ctx.x, 0.125) > 0.040)
        return paint(out, g, (76, 92, 102))
    return [rot.solid(box(a, b, y0, y1, 0, H), mat=w), gutter(rot, a, b, y0 - 0.004, y1 + 0.004, H, m(0.25), (216, 214, 208)), flat_roof(rot, a - 0.02, b + 0.02, y0 - 0.01, y1 + 0.01, H + m(0.25) - 0.2, (150, 148, 144)), rot.solid(box(a, b, y1, y1 + 0.080, m(3.2), m(3.55)), LWHITE, snow=True)]


def lovosice_wing(rot, snow):
    """Lovosice, a piece of the long low wings of brick-red ceramic tiles, flat, a thin white canopy slab along the front"""
    return _lovosice_low(rot, 0.0, 1.0) + track_roof(rot, 0.0, 1.0, 0.34, m(4.2), depth=0.13, sheet=(104, 108, 114), post=(66, 70, 76), n=4, drop=-0.8) + apron(rot, 0.5, 0.5, (190, 186, 178), (200, 200, 196))


# ----------------------------------------------------------------- Žatec
ZCREAM, ZTRIM, ZROOF = (240, 214, 150), (250, 238, 202), (62, 64, 72)


def _zatec_block(rot, snow, a, b, y0, y1, H, n, gable, floors=None):
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]

    def extra(ctx, out):
        side_ = np.abs(ctx.n[:, 2]) < 0.5
        for z in (m(4.3), m(5.0)):
            out = paint(out, side_ & (np.abs(ctx.z - z) < 0.35), ZTRIM)
        return arches(ctx, out, xs, 0.050, m(0.4), m(2.4), (82, 62, 52), ZTRIM, face="N")
    kw = dict(trim=ZTRIM, glass=(96, 74, 62), n=n, w=0.040, nside=2, extra=extra, socle=(204, 190, 160), socle_z=m(0.6), frame=0.007, noise=4)
    S = block(rot, snow, a, b, y0, y1, H, ZCREAM, sheet_metal(ZROOF), floors=floors or ((m(1.2), m(2.9)), (m(5.5), m(7.4))), shape="y" if gable else "x", rise=m(2.2), over=0.022 if gable else 0.0, **kw)
    return S


def _zatec_veranda(rot):
    return track_roof(rot, 0.0, 1.0, 0.36, m(4.4), depth=0.155, sheet=(70, 72, 78), post=(38, 84, 70), n=6, drop=0.8)


def zatec_end(flip):
    def model(rot, snow):
        """Žatec (about 1870, repaired until August 2026), an end: a two-storey block with a flat gable and a small round window, cream-yellow with lighter strips, a black sheet roof, dark brown windows, the veranda on slim dark green cast iron
        columns (photos Žatec, nádraží (1) and (5), August 2026)"""
        X = (lambda a, b: (1 - b, 1 - a)) if flip else (lambda a, b: (a, b))
        a, b = X(0.42, 0.96)
        xc, H = (a + b) / 2, m(9.0)
        S = _zatec_block(rot, snow, a, b, 0.34, 0.74, H, 3, True)
        for y in (0.74 + 0.002, 0.34 - 0.006):
            S.append(rot.solid(lambda p, y=y: np.maximum(np.hypot(p[0] - xc * TW, (p[2] / ZW - H - m(0.9)) * ZW) - 2.2, np.abs(p[1] - (y + 0.002) * TW) - 0.4), (84, 66, 56)))
        return S + _zatec_block(rot, snow, *X(0.0, 0.42), 0.36, 0.71, m(8.4), 3, False) + _zatec_veranda(rot) + apron(rot, 0.5, 0.5, (168, 162, 152), (196, 192, 184))
    return model


def zatec_middle(entrance):
    def model(rot, snow):
        """Žatec, the long two-storey middle with its row of upright windows; the piece with the entrance has a two-storey pavilion with rounded ends before it, one very wide round-arched window with a wheel-like grille over the door, a balustrade on
        its flat roof and the blue board (the same photographs)"""
        S = _zatec_block(rot, snow, 0.0, 1.0, 0.36, 0.71, m(8.4), 7, False)
        S += [chimney(rot, x, 0.53, m(9.6), m(11.4), (226, 206, 160)) for x in (0.24, 0.76)]
        if entrance:
            Hp = m(7.0)

            def pav(p):
                x, y = p[0] / TW - 0.5, p[1] / TW
                dx, dy = np.maximum(np.abs(x) - 0.19, 0), np.maximum(y - 0.71, 0)
                return np.maximum(np.maximum((np.hypot(dx, dy) - 0.105) * TW, (0.68 - y) * TW), np.maximum(-p[2] / ZW, p[2] / ZW - Hp) * ZW)

            def wall(ctx):
                out = flat(ZCREAM, 4)(ctx)
                out = np.where((np.abs(ctx.z - m(4.2)) < 0.4)[:, None], np.array(ZTRIM, float), out)
                f, u = ctx.n[:, 1] > 0.6, np.abs(ctx.x - 0.5)
                r = np.hypot(u * TW, (ctx.z - m(3.6)) * ZW)
                fan = f & (r < 8.6) & (ctx.z > m(3.6))
                out = paint(out, f & (r < 10.0) & (ctx.z > m(3.5)), ZTRIM)
                out = paint(out, fan, (82, 92, 104))
                out = paint(out, fan & (np.abs(np.sin(3 * np.arctan2((ctx.z - m(3.6)) * ZW, (ctx.x - 0.5) * TW))) < 0.16), (60, 46, 40))
                out = paint(out, f & (u < 0.040) & (ctx.z < m(2.8)), (78, 56, 46))
                return np.where((ctx.n[:, 2] > 0.6)[:, None], flat((150, 148, 144), 5)(ctx), out)

            def rail_(p):
                return np.maximum(np.maximum(pav((p[0], p[1], 0 * p[2] + ZW)), -pav((p[0], p[1], 0 * p[2] + ZW)) - 1.4), np.maximum(Hp - 0.2 - p[2] / ZW, p[2] / ZW - Hp - m(0.9)) * ZW)
            S += [rot.solid(pav, mat=wall, snow=True), rot.solid(rail_, mat=lambda ctx: np.where(((np.mod(ctx.x + ctx.y, 0.022) < 0.009) & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], np.array((206, 186, 142), float), np.array(ZTRIM, float)), snow=True), board(rot, 0.42, 0.58, 0.712, m(8.6), m(9.6))]
        else:
            S.append(track_board(rot, 0.41, 0.59, 0.36 - 0.158, m(2.9), m(3.7)))
        return S + _zatec_veranda(rot) + apron(rot, 0.5, 0.5, (168, 162, 152), (196, 192, 184))
    return model


MODELS = {"ulk_zatec_terminal": zatec_terminal, "ulk_most_tower": most_tower, "ulk_most_hall": most_hall, "ulk_most_block": most_block, "ulk_decin_block": decin_block, "ulk_decin_middle": lambda rot, snow: decin_block(rot, snow, True), "ulk_decin_wing": decin_wing,
          "ulk_teplice_middle": teplice_middle, "ulk_teplice_wing": teplice_wing, "ulk_teplice_low": teplice_low, "ulk_usti_entrance": usti_entrance, "ulk_usti_wing": usti_wing(False), "ulk_usti_end": usti_wing(True),
          "ulk_lovosice_hall": lovosice_hall, "ulk_lovosice_wing": lovosice_wing, "ulk_zatec_left": zatec_end(True), "ulk_zatec_right": zatec_end(False), "ulk_zatec_middle": zatec_middle(False), "ulk_zatec_entrance": zatec_middle(True)}

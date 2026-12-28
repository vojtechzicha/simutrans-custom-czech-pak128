"""Railway station buildings of the Liberecký kraj (group StationsLBK), after the list of the Liberecký timetable session (registers/LBK/2026-12-28/stations_rail.md, 28 December 2026) and the photographs on Wikimedia Commons named per model.
First those that stand on the owner's map: Liberec, Česká Lípa, Turnov, Mimoň, Nový Bor, Doksy, Staré Splavy."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_jhc import Clip
from stations_kvk import arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import end_gables, side_attic
from stations_ulk2 import mirror, pediment, strips
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (172, 168, 160), (170, 164, 156), (84, 92, 100)

# ----------------------------------------------------------------- Liberec
LI, LI_LIGHT, LI_WIN, LI_ROOF = (216, 208, 190), (232, 226, 212), (110, 74, 62), tiles((92, 90, 92), dark=0.84)


def _shed(rot, a, b):
    """the long low white part along the tracks with its brown windows"""
    def w(ctx):
        out = flat((236, 234, 228), 4)(ctx)
        g = seen(ctx, "N") & (np.mod(ctx.x, 0.125) > 0.030) & (np.mod(ctx.x, 0.125) < 0.095) & (ctx.z > m(1.4)) & (ctx.z < m(3.0))
        return paint(paint(out, g, (122, 74, 58)), g & (np.abs(np.mod(ctx.x, 0.125) - 0.0625) < 0.004), (236, 234, 228))
    return [rot.solid(box(a, b, 0.235, 0.36, 0, m(4.0)), mat=w), rot.solid(box(a, b, 0.225, 0.37, m(4.0), m(4.5)), (112, 112, 114), snow=True)]


def _li_wall(H, rows, xs, zc):
    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        for z in zc:
            out = paint(out, s & (np.abs(ctx.z - z) < 0.45), LI_LIGHT)
        return out
    return f


def liberec_gable(rot, snow):
    """Liberec, one of the two big blocks at the ends: five rows of small brown windows, a tall pointed gable with small steps to either side, slate roof with many chimneys (photos Liberec - nádraží (stav květen 2025) (1) and (2); Liberec, nádraží, z
    Žitavské)"""
    a, b, y0, y1, H, R = 0.0, 1.0, 0.34, 0.80, m(12.6), m(6.2)
    F = ((m(1.0), m(2.6)), (m(4.0), m(5.6)), (m(7.0), m(8.6)), (m(9.8), m(11.3)))

    def tri(ctx, out):
        g = np.zeros(len(ctx.z), bool)
        for c, z in ((-0.13, m(1.2)), (0.0, m(1.2)), (0.13, m(1.2)), (-0.055, m(3.4)), (0.055, m(3.4))):
            g |= (np.abs(ctx.x - 0.5 - c) < 0.022) & (np.abs(ctx.z - H - z) < m(0.65))
        return paint(out, g, LI_WIN)
    S = block(rot, snow, a + 0.02, b - 0.02, y0, y1, H, LI, None, trim=LI_LIGHT, glass=LI_WIN, floors=F, n=7, w=0.050, nside=3, shape=None, frame=0.006, noise=4, socle=(170, 160, 142), socle_z=m(0.7), extra=_li_wall(H, F, None, (m(3.3), m(9.2))))
    hw = 0.36
    S += [rot.solid(gable_prism(0.5 - hw, 0.5 + hw, y0, y1, H - 0.3, H + R, "y"), mat=lambda ctx: tri(ctx, flat(LI, 4)(ctx))), rot.solid(gable_roof(0.5 - hw - 0.01, 0.5 + hw + 0.01, y0 + 0.02, y1 - 0.02, H, H + R + 0.6, 1.4, "y"), mat=season_snow(LI_ROOF, snow, 0.5)),
          gutter(rot, a + 0.012, b - 0.012, y0 - 0.010, y1 + 0.010, H - 0.6, m(0.5), LI_LIGHT), flat_roof(rot, a + 0.012, b - 0.012, y0 - 0.010, y1 + 0.010, H + m(0.5) - 0.8, (96, 94, 96))]
    S += [rot.solid(box(0.5 + s * hw - 0.028, 0.5 + s * hw + 0.028, y - 0.016, y + 0.016, H, H + m(1.5)), LI_LIGHT, snow=True) for s in (-1, 1) for y in (y0 + 0.016, y1 - 0.016)]
    S += [chimney(rot, x, y, H + m(1.0), H + m(4.6), (150, 108, 92), 0.016) for x, y in ((0.27, 0.50), (0.36, 0.62), (0.66, 0.46), (0.76, 0.60))]
    return S + _shed(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, TRACK)


def liberec_link(rot, snow):
    """Liberec, the lower link between the gables: three rows of windows, a slate roof with a row of dormers and chimneys"""
    y0, y1, H = 0.40, 0.76, m(9.2)
    F = ((m(1.0), m(2.7)), (m(4.0), m(5.6)), (m(6.9), m(8.3)))
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, LI, LI_ROOF, trim=LI_LIGHT, glass=LI_WIN, floors=F, n=8, w=0.046, nside=0, shape="x", rise=m(3.2), over=0.0, frame=0.006, noise=4, socle=(170, 160, 142), socle_z=m(0.7), extra=_li_wall(H, F, None, (m(3.3), H - m(0.4))))
    for x in (0.14, 0.38, 0.62, 0.86):
        for y in (0.68, 0.48):
            S.append(rot.solid(box(x - 0.034, x + 0.034, y - 0.034, y + 0.034, H + m(0.2), H + m(2.7)), mat=lambda ctx, x=x: np.where(((np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.022) & (ctx.z > H + m(0.9)) & (ctx.z < H + m(2.2)))[:, None], np.array(LI_WIN, float), np.array((150, 146, 142), float)), snow=True))
    S += [chimney(rot, x, 0.58, H + m(2.4), H + m(5.0), (150, 108, 92), 0.015) for x in (0.26, 0.50, 0.74)]
    return S + _shed(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, TRACK)


def liberec_middle(rot, snow):
    """Liberec, the middle with the entrance: a narrower gable with small steps, an ornament and a round window, tall arched doors under a dark canopy to the street"""
    y0, y1, H, R = 0.37, 0.80, m(11.0), m(5.0)
    F = ((m(4.2), m(5.9)), (m(7.2), m(8.8)))

    def f(ctx, out):
        out = _li_wall(H, F, None, (m(3.6), H - m(0.4)))(ctx, out)
        return arches(ctx, out, (0.34, 0.45, 0.55, 0.66), 0.070, m(0.1), m(2.4), (92, 62, 50), LI_LIGHT)

    def tri(ctx):
        out = flat(LI, 4)(ctx)
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.4)) * ZW)
        out = paint(paint(out, d < 4.4, LI_LIGHT), d < 3.0, (92, 62, 50))
        return paint(out, (np.abs(np.abs(ctx.x - 0.5) - 0.10) < 0.012) | (np.abs(ctx.z - H - m(3.0)) < 0.5), LI_LIGHT)
    S = block(rot, snow, 0.0, 1.0, 0.40, 0.76, m(9.2), LI, LI_ROOF, trim=LI_LIGHT, glass=LI_WIN, floors=((m(4.0), m(5.6)), (m(6.9), m(8.3))), xs=[0.07, 0.17, 0.83, 0.93], w=0.046, nside=0, shape="x", rise=m(3.2), over=0.0, frame=0.006, noise=4, socle=(170, 160, 142), socle_z=m(0.7),
              extra=_li_wall(m(9.2), F, None, (m(3.3), m(8.8))))
    S += block(rot, snow, 0.24, 0.76, y0, y1, H, LI, None, trim=LI_LIGHT, glass=LI_WIN, floors=F, n=5, w=0.048, nside=2, shape=None, frame=0.007, noise=4, socle=(170, 160, 142), socle_z=m(0.7), extra=f)
    hw = 0.215
    S += [rot.solid(gable_prism(0.5 - hw, 0.5 + hw, y0, y1, H - 0.3, H + R, "y"), mat=tri), rot.solid(gable_roof(0.5 - hw - 0.03, 0.5 + hw + 0.03, y0 + 0.02, y1 - 0.02, H - 0.2, H + R + 0.6, 1.4, "y"), mat=season_snow(LI_ROOF, snow, 0.5))]
    for k in range(3):                                                                    # the small steps of the gable
        for s in (-1, 1):
            x, z = 0.5 + s * hw * (1 - k / 3), H + R * k / 3
            S += [rot.solid(box(x - 0.022, x + 0.022, y - 0.014, y + 0.014, z - 0.5, z + m(1.3)), LI_LIGHT, snow=True) for y in (y0 + 0.014, y1 - 0.014)]
    S += [rot.solid(box(0.485, 0.515, y1 - 0.030, y1, H + R - 0.5, H + R + m(1.6)), LI_LIGHT, snow=True), rot.solid(box(0.28, 0.72, y1 - 0.02, y1 + 0.085, m(3.4), m(3.8)), (72, 68, 70), snow=True)]
    return S + _shed(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Česká Lípa hlavní nádraží
SLAT, SLAT_DK, EDGE, DARK = (190, 126, 80), (152, 96, 60), (150, 158, 162), (46, 50, 56)


def lipa(high):
    def model(rot, snow):
        """Česká Lípa hlavní nádraží, the hall of 2023: a wedge of a roof with a smooth grey edge that rises to a sharp corner at one end, the walls under it folded and clad in brown timber slats whose direction changes from field to field, tall dark glass fronts,
        one white wall (photos Česká Lípa nové vlakové nádraží 1 and 3); high: the piece with the high corner and the open space with the stairs under it, seen from the street on the left"""
        R = Clip(rot)
        y0, y1 = 0.24, 0.84
        zt = (lambda x: m(8.4) - (m(8.4) - m(5.9)) * x) if high else (lambda x: m(5.9) - (m(5.9) - m(4.0)) * x)
        x0, x1 = (0.05, 1.2) if high else (-0.2, 0.94)

        def slope(p):
            return zt(p[0] / TW)

        def roof(p):
            z = p[2] / ZW
            k = np.maximum(slope(p) - z, z - slope(p) - 2.6) * ZW * 0.6
            q = 0.10 * np.clip((0.30 - p[0] / TW) / 0.25, 0, 1) if high else 0.0                      # the sharp corner is drawn out towards the street
            return np.maximum(np.maximum((x0 * TW - p[0]) * 1.0, p[0] - x1 * TW), np.maximum(np.maximum(y0 * TW - p[1], p[1] - (y1 + q) * TW), k))

        def slats(ctx, out, on, phase):
            f = np.floor((ctx.x + 0.6 * ctx.z / 64.0) / 0.17)
            u = np.where(np.mod(f + phase, 2) < 1, ctx.x * 64 + ctx.z * 0.9, ctx.x * 64 - ctx.z * 0.9)
            c = np.where((np.mod(u, 2.6) < 0.9)[:, None], np.array(SLAT_DK, float), np.array(SLAT, float) + (np.mod(f, 3) - 1)[:, None] * 9)
            return np.where(on[:, None], c, out)

        def rmat(ctx):
            top = ctx.n[:, 2] > 0.4
            out = np.where(top[:, None], flat((126, 132, 136), 5)(ctx), np.array(EDGE, float))
            low = ~top & (ctx.z < zt(ctx.x) + 1.3)
            return slats(ctx, out, low, 0)

        def wall(ctx):
            out = slats(ctx, flat(SLAT, 4)(ctx), np.ones(len(ctx.x), bool), 1)
            s = np.abs(ctx.n[:, 1]) > 0.7
            g = s & (((ctx.x > 0.62) if high else ((ctx.x > 0.16) & (ctx.x < 0.86))) & (ctx.z > 0.4) & (ctx.z < zt(ctx.x) - m(0.9)))
            out = paint(out, g, (110, 132, 142))
            out = paint(out, g & ((np.mod(ctx.x, 0.070) < 0.010) | (np.abs(ctx.z - m(2.6)) < 0.35)), DARK)
            return paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.47) < 0.06), (236, 236, 232)) if high else out
        a, b = (0.40, 1.2) if high else (-0.2, 0.90)

        def body(p):
            return np.maximum(sd_box(p, (a * TW, (y0 + 0.07) * TW, 0), (b * TW, (y1 - 0.09) * TW, 60 * ZW)) if False else np.maximum(np.maximum(a * TW - p[0], p[0] - b * TW), np.maximum((y0 + 0.07) * TW - p[1], p[1] - (y1 - 0.09) * TW)), (p[2] / ZW - slope(p) - 0.4) * ZW * 0.6)
        S = [R.solid(body, mat=wall), R.solid(roof, mat=rmat, snow=True)]
        if high:
            S += [R.solid(lambda p, x=x, y=y: np.maximum(sd_cyl_z(p, x, y, 0.010, 0, m(8.4)), (p[2] / ZW - slope(p) - 0.4) * ZW * 0.6), DARK) for x in (0.12, 0.28) for y in (0.34, 0.74)]
            S += [R.solid(box(0.12, 0.36, 0.44, 0.62, 0, 0.3), (70, 70, 72)), R.solid(box(0.10, 0.38, 0.425, 0.435, 0, m(1.1)), (160, 166, 168)), R.solid(box(0.10, 0.38, 0.625, 0.635, 0, m(1.1)), (160, 166, 168)), board(R, 0.70, 0.96, y1 + 0.006, zt(0.83) - 0.2, zt(0.83) + m(1.0), t=0.010)]
        return S + [track_board(R, 0.55, 0.80, y0 - 0.006, zt(0.7) - 0.2, zt(0.7) + m(0.9))] + apron(rot, 0.5, 0.5, (176, 174, 168), (188, 186, 180))
    return model


# ----------------------------------------------------------------- Turnov
TU, TU_RED, TU_ROOF = (240, 236, 222), (222, 104, 62), tiles((98, 88, 86), dark=0.86)
KW = dict(glass=PANE, frame=0.007, noise=4)


def turnov_end(flip):
    def model(rot, snow):
        """Turnov, a pavilion at the end of the long white house: two storeys, square, broad orange-red strips at the corners and between the windows, a flat hipped dark roof with three chimneys, towards the middle the beginning of the low part (photos Turnov, Staniční
        budova; Turnov train station, Czechia (panoramatic view); Train station with Arriva train, Turnov, Czechia)"""
        X = mirror(flip)
        a, b = X(0.10, 0.80)
        H = m(9.0)

        def f(ctx, out):
            out = strips(a, b, 0.34, 0.76, TU_RED, 0.040, ((m(4.3), 0.5),))(ctx, out)
            return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.mod(ctx.x - a, (b - a) / 4) - 0) < 0.012) & (ctx.z > m(4.8)) & (ctx.z < m(7.8)), TU_RED)
        S = block(rot, snow, a, b, 0.34, 0.76, H, TU, TU_ROOF, trim=(250, 250, 246), floors=((m(1.0), m(3.0)), (m(5.0), m(7.0))), n=4, w=0.050, nside=3, shape="hip", rise=m(1.9), ridge=0.35, over=0.026, socle=(190, 180, 162), socle_z=m(0.7), extra=f, cornice=(250, 248, 240), **KW)
        S += [chimney(rot, (a + b) / 2 + d, 0.54, H + m(0.6), H + m(3.2), (128, 78, 66)) for d in (-0.12, 0.0, 0.12)]
        return S + _tu_low(rot, snow, *X(0.80, 1.0)) + _tu_veranda(rot, *X(0.10, 1.0)) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def _tu_low(rot, snow, a, b):
    n = max(1, int(round((b - a) * 8)))
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]

    def f(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & np.any([np.abs(ctx.x - x - (b - a) / n / 2) < 0.018 for x in xs], axis=0) & (ctx.z > m(0.7)), TU_RED)
    return block(rot, snow, a, b, 0.38, 0.74, m(4.8), TU, TU_ROOF, trim=(250, 250, 246), floors=((m(1.0), m(3.2)),), xs=xs, w=0.052, nside=0, shape="x", rise=m(2.4), over=0.0, socle=(190, 180, 162), socle_z=m(0.7), extra=f, **KW)


def _tu_veranda(rot, a, b):
    return track_roof(rot, a, b, 0.37, m(4.0), depth=0.155, sheet=(104, 96, 94), post=(150, 62, 48), n=max(2, int((b - a) * 5)), drop=0.7)


def turnov_middle(rot, snow):
    """Turnov, the low middle of the long house: orange-red upright strips between the windows, a dark roof with a row of small roof windows"""
    S = _tu_low(rot, snow, 0.0, 1.0)
    for x in (0.10, 0.30, 0.50, 0.70, 0.90):
        for y in (0.665, 0.455):
            S.append(rot.solid(box(x - 0.030, x + 0.030, y - 0.016, y + 0.016, m(5.6), m(6.4)), mat=lambda ctx: np.where((np.abs(ctx.n[:, 1]) > 0.7)[:, None], np.array(PANE, float), np.array((110, 100, 98), float)), snow=True))
    return S + _tu_veranda(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, TRACK)


def turnov_yellow(rot, snow):
    """Turnov, the lemon-yellow part beside it: a row of white windows upstairs, a flat gable with a white edge and three narrow windows, the board Turnov, a brown-red canopy on thin posts, a passage to the street (photo Turnov nádraží (2))"""
    Y, a, b, y0, y1, H = (246, 230, 130), 0.04, 0.96, 0.36, 0.74, m(7.0)

    def f(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.74) < 0.07) & (ctx.z < m(3.0)), (74, 70, 70))
    S = block(rot, snow, a, b, y0, y1, H, Y, tiles((104, 100, 98), dark=0.86), trim=(252, 252, 246), floors=((m(4.6), m(6.2)),), n=7, w=0.066, nside=2, shape="x", rise=m(2.2), over=0.016, socle=(214, 200, 150), socle_z=m(0.6), extra=f, **KW)
    S += [s for y in (y1 + 0.004, y0 - 0.004) for s in pediment(rot, 0.40, 0.24, y, H, m(2.6), Y, (250, 250, 246), t=0.022, over=0.008)]
    S += [rot.solid(box(0.40 + d - 0.012, 0.40 + d + 0.012, y0 - 0.034, y1 + 0.034, H + m(0.5), H + m(1.5)), PANE) for d in (-0.05, 0.0, 0.05)]
    return S + track_roof(rot, 0.0, 1.0, y0, m(3.9), depth=0.155, sheet=(128, 74, 62), post=(150, 62, 48), n=6, drop=0.7) + [track_board(rot, 0.32, 0.48, y0 - 0.032, H - m(0.5), H + m(0.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Mimoň
BRICK, STONE = (172, 78, 54), (232, 214, 176)


def _brick(ctx, out, on):
    k = np.mod(ctx.z, 1.0) < 0.26
    return np.where((on & k)[:, None], out - 16, out)


def mimon(rot, snow):
    """Mimoň: red brick with cream frames, round arches below, at one end a block a storey higher with a boarded top storey of dark brown timber under a wide flat gable, its end wall white; at the other end a smaller timber gable (photo Mimoň žst. 2024 (1))"""
    y0, y1, H, T, W = 0.36, 0.74, m(7.6), m(9.4), (100, 66, 48)

    def f(xs, H, a, b, z2):
        def g(ctx, out):
            s = np.abs(ctx.n[:, 2]) < 0.5
            out = _brick(ctx, out, s)
            for z in (m(4.1), H - m(0.3)):
                out = paint(out, s & (np.abs(ctx.z - z) < 0.5), STONE)
            for face in ("S", "N"):
                out = arches(ctx, out, xs, 0.056, m(0.7), m(2.4), PANE, STONE, face=face)
            return out
        return g
    x1 = [0.09, 0.19, 0.29, 0.39, 0.49]
    x2 = [0.62, 0.75, 0.88]
    kw = dict(trim=STONE, socle=(170, 150, 130), socle_z=m(0.5), **KW)
    S = block(rot, snow, 0.03, 0.56, y0, y1, H, BRICK, tiles((108, 64, 54), dark=0.86), floors=((m(4.8), m(6.5)),), xs=x1, w=0.044, nside=2, shape="x", rise=m(2.0), over=0.026, extra=f(x1, H, 0.03, 0.56, 0), **kw)
    S += [s for y in (y1 + 0.006, y0 - 0.006) for s in pediment(rot, 0.12, 0.10, y, H, m(1.6), W, (70, 46, 36), t=0.05, over=0.022)]

    def white(ctx, out):
        out = f(x2, T, 0.55, 0.97, 0)(ctx, out)
        return paint(out, seen(ctx, "E") & (ctx.z < m(5.4)), (236, 236, 230))
    S += block(rot, snow, 0.55, 0.97, y0 - 0.025, y1 + 0.025, T, BRICK, None, floors=((m(4.8), m(6.6)),), xs=x2, w=0.050, nside=2, shape=None, extra=white, **kw)

    def timber(ctx):
        out = flat(W, 6)(ctx)
        g = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.abs(np.mod(ctx.x - 0.55, 0.14) - 0.07) < 0.026, np.abs(np.mod(ctx.y, 0.14) - 0.07) < 0.024) & (ctx.z > T + m(0.4)) & (ctx.z < T + m(1.5))
        return paint(out, g & (np.abs(ctx.n[:, 2]) < 0.5), (178, 190, 192))
    S += [rot.solid(box(0.54, 0.98, y0 - 0.035, y1 + 0.035, T, T + m(1.9)), mat=timber)]
    S += [rot.solid(gable_prism(0.54, 0.98, y0 - 0.035, y1 + 0.035, T + m(1.8), T + m(4.0), "y"), mat=flat(W, 6)), rot.solid(gable_roof(0.50, 1.0, y0 - 0.075, y1 + 0.075, T + m(1.5), T + m(4.4), 1.6, "y"), mat=season_snow(tiles((108, 64, 54), dark=0.86), snow, 0.5))]
    return S + [chimney(rot, x, 0.55, H + m(1.0), H + m(3.2), (150, 82, 62)) for x in (0.26, 0.44)] + [track_board(rot, 0.30, 0.46, y0 - 0.004, m(3.5), m(4.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Nový Bor
NB = (246, 238, 200)


def bor(rot, snow):
    """Nový Bor: a pale cream house of two storeys, at both ends a narrow part a little higher that turns its gable to the street and to the track, dark roof, low flat wings on both sides (photo Nový Bor, nádraží (1))"""
    y0, y1, H, T = 0.38, 0.72, m(7.0), m(8.2)
    R = tiles((92, 92, 96), dark=0.86)
    kw = dict(trim=(252, 252, 246), socle=(200, 192, 170), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.28, 0.72, y0, y1, H, NB, R, floors=((m(1.0), m(2.8)), (m(4.4), m(6.0))), n=4, w=0.050, nside=0, shape="x", rise=m(1.8), over=0.010, **kw)
    for a, b in ((0.10, 0.30), (0.70, 0.90)):
        xc = (a + b) / 2
        S += block(rot, snow, a, b, y0 - 0.03, y1 + 0.03, T, NB, R, floors=((m(1.0), m(2.8)), (m(4.6), m(6.2))), n=1, w=0.056, nside=2, shape="y", rise=m(2.2), over=0.030, gable=lambda ctx, out, xc=xc: paint(out, (np.abs(ctx.x - xc) < 0.014) & (np.abs(ctx.z - T - m(0.6)) < m(0.55)), PANE), **kw)
    for a, b in ((0.0, 0.10), (0.90, 1.0)):
        S += bor_wing(rot, snow, a, b)
    return S + [chimney(rot, 0.5, 0.55, H + m(1.0), H + m(2.8), (150, 100, 84)), board(rot, 0.42, 0.58, y1 + 0.006, m(3.2), m(4.0)), track_board(rot, 0.42, 0.58, y0 - 0.004, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def bor_wing(rot, snow, a=0.0, b=1.0):
    """Nový Bor, one of the long low flat wings"""
    n = max(1, int(round((b - a) * 6)))
    S = block(rot, snow, a, b, 0.42, 0.72, m(3.9), NB, None, trim=(252, 252, 246), floors=((m(1.0), m(2.7)),), n=n, w=0.062, nside=1 if b - a > 0.5 else 0, shape=None, socle=(200, 192, 170), socle_z=m(0.6), **KW)
    S += [gutter(rot, a - (0.01 if b - a > 0.5 else 0), b, 0.41, 0.73, m(3.8), m(0.4), (120, 120, 122)), flat_roof(rot, a, b, 0.41, 0.73, m(4.2) - 0.8, (132, 130, 128))]
    return S + (apron(rot, 0.5, 0.5, STREET, TRACK) if b - a > 0.5 else [])


# ----------------------------------------------------------------- Doksy
DO, DO_ROOF = (242, 208, 118), tiles((84, 84, 92), dark=0.86)


def doksy(rot, snow):
    """Doksy: a yellow house of two storeys with pale strips, at both ends a part a storey higher whose clipped gable faces the street and the track, dark roofs, a grey foot, on the track side a long flat canopy (photos Doksy nádraží od silnice; Doksy nádraží 1)"""
    y0, y1, H, T = 0.38, 0.74, m(7.0), m(9.0)
    P_ = (250, 230, 168)
    kw = dict(trim=(250, 248, 238), socle=(132, 132, 134), socle_z=m(0.8), **KW)
    S = block(rot, snow, 0.32, 0.68, y0, y1, H, DO, DO_ROOF, floors=((m(1.2), m(3.0)), (m(4.6), m(6.2))), n=4, w=0.046, nside=0, shape="x", rise=m(1.8), over=0.010, extra=strips(0.32, 0.68, y0, y1, P_, 0.0, ((m(3.8), 0.5),)), **kw)
    for a, b in ((0.05, 0.34), (0.66, 0.95)):
        xc = (a + b) / 2
        S += block(rot, snow, a, b, y0 - 0.04, y1 + 0.04, T, DO, DO_ROOF, floors=((m(1.2), m(3.0)), (m(4.8), m(6.4))), n=1, w=0.066, nside=3, shape="y", rise=m(2.8), over=0.034, extra=strips(a, b, y0 - 0.04, y1 + 0.04, P_, 0.020, ((m(3.8), 0.5),)),
                   gable=lambda ctx, out, xc=xc: paint(out, (np.abs(ctx.x - xc) < 0.026) & (np.abs(ctx.z - T - m(0.4)) < m(0.6)), PANE), **kw)
    S += [chimney(rot, 0.46, 0.56, H + m(1.0), H + m(2.8), (176, 92, 72)), board(rot, 0.42, 0.58, y1 + 0.006, m(3.4), m(4.2))]
    return S + [rot.solid(box(0.05, 0.95, 0.205, y0, m(3.6), m(4.1)), (190, 188, 180), snow=True)] + [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.225, 0.007, 0, m(3.6)), (120, 122, 124)) for x in np.linspace(0.10, 0.90, 6)] + [track_board(rot, 0.42, 0.58, 0.200, m(3.5), m(4.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def doksy_annex(rot, snow):
    """Doksy, the second yellow house beside it: two storeys under a dark mansard roof with dormers"""
    a, b, y0, y1, H = 0.22, 0.78, 0.36, 0.74, m(6.4)
    kw = dict(trim=(250, 248, 238), socle=(132, 132, 134), socle_z=m(0.8), **KW)
    S = block(rot, snow, a, b, y0, y1, H, DO, None, floors=((m(1.2), m(2.8)), (m(4.2), m(5.6))), n=4, w=0.046, nside=3, shape=None, extra=strips(a, b, y0, y1, (250, 230, 168), 0.020, ((m(3.5), 0.5),)), **kw)

    def mansard(p):
        z = (p[2] / ZW - H) / m(2.8)
        s = 0.020 - 0.050 * np.clip(z, 0, 1)
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.8, np.maximum(-z, z - 1) * m(2.8) * ZW)
    S.append(rot.solid(mansard, mat=season_snow(DO_ROOF, snow, 0.3), snow=False))
    S += [s for s in block(rot, snow, a + 0.03, b - 0.03, y0 + 0.03, y1 - 0.03, H + m(2.7), DO, DO_ROOF, floors=(), n=1, nside=0, shape="hip", rise=m(1.1), ridge=0.4, over=0.006, noise=3)]
    for x in (0.34, 0.50, 0.66):
        for y in (y0 + 0.02, y1 - 0.02):
            S.append(rot.solid(box(x - 0.034, x + 0.034, y - 0.022, y + 0.022, H + m(0.4), H + m(2.0)), mat=lambda ctx, x=x: np.where(((np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.022) & (ctx.z < H + m(1.7)))[:, None], np.array(PANE, float), np.array((238, 232, 214), float)), snow=True))
    return S + [chimney(rot, 0.40, 0.55, H + m(2.8), H + m(4.8), (176, 92, 72))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Staré Splavy
def splavy(rot, snow):
    """Staré Splavy: one storey, its broad gable to the street, yellow above and grey-blue below, dark red doors and roof edge, behind it an open waiting hall on dark red posts (photo Staré Splavy, železniční zastávka, budova)"""
    Y, B_, D, a, b, H = (244, 224, 112), (112, 116, 138), (142, 40, 46), 0.10, 0.52, m(4.2)

    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        out = paint(out, s & (ctx.z < m(1.5)), B_)
        for x, w, z in ((0.18, 0.028, 2.4), (0.36, 0.040, 2.4), (0.45, 0.026, 2.4)):
            out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - x) < w) & (ctx.z < m(z)), D)
        return out
    R = tiles((136, 58, 54), dark=0.86)
    S = block(rot, snow, a, b, 0.36, 0.78, H, Y, None, trim=(130, 60, 58), floors=((m(2.7), m(3.4)),), n=4, w=0.040, nside=3, shape=None, extra=f, **KW)
    S += [rot.solid(gable_prism(a, b, 0.36, 0.78, H - 0.2, H + m(2.6), "y"), mat=lambda ctx: paint(flat(Y, 4)(ctx), np.abs(ctx.x - 0.31) * 40 + np.abs(ctx.z - H - m(1.5)) < 1.3, D)), rot.solid(gable_roof(a - 0.04, b + 0.04, 0.32, 0.82, H - m(0.5), H + m(3.1), 1.8, "y"), mat=season_snow(R, snow, 0.5)),
          board(rot, 0.20, 0.42, 0.786, H - m(0.2), H + m(0.7))]
    S += [rot.solid(gable_roof(0.56, 0.97, 0.36, 0.72, m(3.0), m(4.8), 1.6, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(box(0.58, 0.95, 0.61, 0.625, 0, m(2.8)), (150, 92, 66))]
    S += [rot.solid(box(x - 0.007, x + 0.007, y - 0.007, y + 0.007, 0, m(3.4)), D) for x in (0.60, 0.72, 0.84, 0.94) for y in (0.40, 0.68)]
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- the one-storey brick house of the line Liberec - Česká Lípa (group Stations)
def brick_small(rot, snow):
    """Red brick, one storey, flat brick arches, white windows, a sandstone foot: one end turns its gable to the track, beside it a wing along the track (photos Velký Valtinov; Pertoltice pod Ralskem)"""
    B_, R = (178, 84, 60), tiles((112, 78, 68), dark=0.86)
    kw = dict(trim=(246, 244, 236), socle=(178, 160, 132), socle_z=m(0.6), **KW)

    def f(ctx, out):
        return _brick(ctx, out, np.abs(ctx.n[:, 2]) < 0.5)

    def tri(ctx):
        out = _brick(ctx, flat(B_, 6)(ctx), np.ones(len(ctx.x), bool))
        out = paint(out, (np.abs(ctx.x - 0.32) < 0.030) & (np.abs(ctx.z - H - m(0.9)) < m(0.8)), (246, 244, 236))
        return paint(out, (np.abs(ctx.x - 0.32) < 0.022) & (np.abs(ctx.z - H - m(0.9)) < m(0.65)), PANE)
    H = m(4.4)
    S = block(rot, snow, 0.46, 0.92, 0.38, 0.70, H, B_, None, floors=((m(1.2), m(3.0)),), n=3, w=0.050, nside=2, shape=None, extra=f, **kw) + end_gables(rot, snow, 0.46, 0.92, 0.38, 0.70, H, m(2.3), B_, R, 0.028)
    S += block(rot, snow, 0.14, 0.50, 0.32, 0.76, H, B_, None, floors=((m(1.2), m(3.0)),), n=2, w=0.052, nside=2, shape=None, extra=f, **kw)
    S += [rot.solid(gable_prism(0.14, 0.50, 0.32, 0.76, H - 0.2, H + m(2.7), "y"), mat=tri), rot.solid(gable_roof(0.10, 0.54, 0.29, 0.79, H - m(0.4), H + m(3.2), 1.6, "y"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, 0.66, 0.54, H + m(1.6), H + m(3.4), (226, 214, 190)), chimney(rot, 0.40, 0.56, H + m(1.8), H + m(3.8), (226, 214, 190)), track_board(rot, 0.23, 0.41, 0.316, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def brick_timber(roof, porch):
    def model(rot, snow):
        """Two storeys of dark red brick with ochre sandstone corners, frames and bands, above them a low storey of dark brown timber under a wide half-hipped roof, a broad timber gable over the slightly raised middle, a glazed timber porch (Křižany, Karlov pod Ještědem, Zdislava, Rynoltice; photos Nádraží Rynoltice
        2022 (5) and (7))"""
        from stations_regular import clipped_roof
        a, b, y0, y1, H, B_, ST_, W = 0.16, 0.84, 0.35, 0.74, m(7.6), (160, 84, 62), (222, 192, 130), (78, 54, 42)
        xs = [0.25, 0.42, 0.58, 0.75]

        def f(ctx, out):
            s = np.abs(ctx.n[:, 2]) < 0.5
            out = _brick(ctx, out, s)
            u = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
            out = np.where((s & (u < np.where(np.mod(ctx.z, m(1.0)) < m(0.5), 0.034, 0.020)))[:, None], np.array(ST_, float), out)
            for z in (m(3.9), H - m(0.3)):
                out = paint(out, s & (np.abs(ctx.z - z) < 0.5), ST_)
            return out
        S = block(rot, snow, a, b, y0, y1, H, B_, None, trim=ST_, floors=((m(1.1), m(2.9)), (m(4.6), m(6.4))), xs=xs, w=0.044, nside=2, shape=None, socle=(196, 174, 132), socle_z=m(0.6), extra=f, **KW)

        def timber(ctx):
            out = flat(W, 5)(ctx)
            u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
            return np.where((np.mod(u, 0.030) < 0.005)[:, None], out - 14, out)
        S += [rot.solid(box(a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, H, H + m(1.4)), mat=timber)]
        T = H + m(1.4)
        S += [rot.solid(gable_prism(a, b, y0, y1, T - 0.2, T + m(2.2), "x"), mat=timber), rot.solid(gable_roof(a - 0.055, b + 0.055, y0 - 0.055, y1 + 0.055, T - m(0.5), T + m(2.7), 1.5, "x"), mat=season_snow(roof, snow, 0.5))]

        def tri(ctx):
            out = timber(ctx)
            for d in (-0.05, 0.0, 0.05):
                out = paint(out, (np.abs(ctx.x - 0.5 - d) < 0.015) & (np.abs(ctx.z - T - m(0.1)) < m(0.6)), (170, 184, 188))
            return out
        S += [rot.solid(box(0.34, 0.66, y0 - 0.022, y1 + 0.022, H, T), mat=tri), rot.solid(gable_prism(0.34, 0.66, y0 - 0.022, y1 + 0.022, T - 0.2, T + m(2.0), "y"), mat=tri), rot.solid(gable_roof(0.285, 0.715, y0 - 0.070, y1 + 0.070, T - m(0.5), T + m(2.5), 1.5, "y"), mat=season_snow(roof, snow, 0.5))]
        if porch:
            S += [rot.solid(box(0.38, 0.56, y0 - 0.095, y0, 0, m(2.9)), mat=lambda ctx: np.where(((ctx.z > m(1.0)) & (ctx.z < m(2.6)) & (np.mod(ctx.x + ctx.y, 0.045) > 0.009))[:, None], np.array((168, 186, 190), float), np.array(W, float))), rot.solid(box(0.365, 0.575, y0 - 0.110, y0, m(2.9), m(3.3)), (150, 70, 56), snow=True)]
        return S + [chimney(rot, 0.30, 0.55, T + m(1.6), T + m(3.4), (168, 92, 70)), chimney(rot, 0.72, 0.55, T + m(1.6), T + m(3.4), (168, 92, 70)), track_board(rot, 0.40, 0.58, y0 - (0.115 if porch else 0.004), m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


# ----------------------------------------------------------------- Tanvald, Železný Brod, Jablonec, Frýdlant, Jablonné, Hrádek, Chrastava, Semily
def posts(rot, x0, x1, y0, z, sheet, post, n, depth=0.155, drop=0.7):
    return track_roof(rot, x0, x1, y0, z, depth=depth, sheet=sheet, post=post, n=n, drop=drop)


def fancy_gable(rot, snow, a, b, y0, y1, H, rise, wall, wood, roof, over=0.045):
    """a cross gable with a carved timber triangle"""
    def tri(ctx):
        out = flat(wood, 5)(ctx)
        xc = (a + b) / 2
        return paint(out, (np.abs(ctx.x - xc) < 0.040) & (ctx.z < H + rise * 0.45), wall)
    return [rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + rise - 0.4, "y"), mat=tri), rot.solid(gable_roof(a - over, b + over, y0 - over, y1 + over, H - m(0.4), H + rise + 1.0, 1.4, "y"), mat=season_snow(roof, snow, 0.5))]


def tanvald(flip):
    def model(rot, snow):
        """Tanvald, half of the house: two storeys, pale pink plaster with salmon-red brick frames, bands and corners, gables with dark red-brown carved timber, a grey roof, a canopy on brown timber posts, a low wing at the end (photo Tanvald - stacja kolejowa, 2026); the two halves share the bigger middle gable"""
        X = mirror(flip)
        PK, SA, W, R = (240, 206, 192), (204, 108, 82), (112, 54, 44), sheet_metal((132, 134, 138))
        H, y0, y1 = m(7.8), 0.38, 0.73
        a, b = X(0.22, 1.0)
        xs = [a + (b - a) * (i + 0.5) / 7 for i in range(7)]
        cs = strips(a, b, y0, y1, SA, 0.018, ((m(4.0), 0.6), (H - m(0.3), 0.6), (m(0.9), 0.4)))
        kw = dict(trim=SA, socle=(168, 140, 126), socle_z=m(0.5), **KW)
        C = Clip(rot)
        S = block(C, snow, a, b, y0, y1, H, PK, R, floors=((m(1.1), m(2.9)), (m(4.8), m(6.5))), xs=xs, w=0.040, nside=2, shape="x", rise=m(1.8), over=0.022, extra=cs, **kw)
        for (c, d), t in ((X(0.28, 0.52), m(8.2)), (X(0.84, 1.16), m(8.6))):
            S += block(C, snow, c, d, y0 - 0.024, y1 + 0.024, t, PK, None, floors=((m(1.1), m(2.9)), (m(4.8), m(6.5))), n=2, w=0.040, nside=0, shape=None, extra=strips(c, d, y0 - 0.024, y1 + 0.024, SA, 0.018, ((m(4.0), 0.6),)), **kw) + fancy_gable(C, snow, c, d, y0 - 0.024, y1 + 0.024, t, m(2.4), PK, W, R)
        S += block(rot, snow, *X(0.05, 0.22), 0.42, 0.70, m(3.8), PK, R, floors=((m(1.1), m(2.7)),), n=2, w=0.044, nside=1, shape="x", rise=m(1.2), over=0.014, extra=strips(*X(0.05, 0.22), 0.42, 0.70, SA, 0.016), **kw)
        return S + posts(rot, *X(0.24, 1.0), y0 - 0.02, m(3.9), (120, 122, 128), (112, 66, 48), 5, depth=0.140) + apron(rot, 0.5, 0.5, STREET, (176, 170, 162))
    return model


def brod(kind):
    def model(rot, snow):
        """Železný Brod: a very long house of two storeys, pale green-white above with olive-yellow strips, to the tracks a bright lime-yellow ground floor on a foot of dark bricks, a red-brown roof, along the whole front a veranda on iron posts with a white ornamental railing (photo Železný Brod, nádráží, 2021); the end piece has the
        closed corner"""
        G, OL, LI_, R = (228, 236, 222), (190, 178, 84), (190, 214, 92), tiles((132, 74, 62), dark=0.86)
        end, flip = kind != "middle", kind == "right"
        X = mirror(flip)
        a, b = X(0.06, 1.0) if end else (0.0, 1.0)
        y0, y1, H = 0.38, 0.74, m(7.4)
        xs = [a + (b - a) * (i + 0.5) / 7 for i in range(7)]

        def f(ctx, out):
            s = np.abs(ctx.n[:, 2]) < 0.5
            t = seen(ctx, "N") & (ctx.z < m(3.8)) & (np.abs(out - np.array(G, float)).sum(1) < 40)
            out = paint(out, t, LI_)
            for x in (a, (a + b) / 2, b):
                out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.030) & (ctx.z > m(4.0)) & (np.abs(out - np.array(G, float)).sum(1) < 40), OL)
            return paint(out, s & (ctx.z < m(0.7)), (92, 70, 62))
        C = Clip(rot)
        S = block(rot, snow, a, b, y0, y1, H, G, None, trim=(246, 248, 242), floors=((m(1.1), m(2.9)), (m(4.8), m(6.3))), xs=xs, w=0.044, nside=2 if end else 0, shape=None, extra=f, **KW)
        S += [C.solid(gable_prism(a - (0.0 if end else 0.1), b + (0.0 if end else 0.1), y0, y1, H - 0.2, H + m(2.0), "x"), mat=flat(G, 4)), C.solid(gable_roof((a if not end or flip else a - 0.03) - (0 if end else 0.2), (b if not end or not flip else b + 0.03) + (0 if end else 0.2) + (0.2 if end and not flip else 0), y0 - 0.035, y1 + 0.035, H - m(0.4), H + m(2.6), 1.5, "x"), mat=season_snow(R, snow, 0.5))]
        S += posts(rot, *((0.0, 1.0) if not end else X(0.06, 1.0)), y0, m(3.9), (134, 78, 66), (150, 156, 150), 6)
        S += [rot.solid(box(max(0.0, a), min(1.0, b), 0.222, 0.227, 0, m(1.1)), mat=lambda ctx: np.where(((np.mod(ctx.x, 0.030) < 0.008) | (ctx.z > m(0.95)))[:, None], np.array((246, 248, 244), float), np.array((178, 184, 172), float)))]
        if end:
            c, d = X(0.06, 0.24)
            S += [rot.solid(box(c, d, 0.225, y0, 0, m(3.6)), mat=lambda ctx: paint(paint(flat(LI_, 4)(ctx), ctx.z < m(0.7), (92, 70, 62)), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - (c + d) / 2) < 0.055) & (ctx.z > m(1.1)) & (ctx.z < m(2.9)), (64, 72, 76)))]
        return S + [chimney(rot, 0.5, 0.56, H + m(1.6), H + m(3.4), (150, 84, 66))] + ([track_board(rot, 0.42, 0.58, 0.212, m(3.6), m(4.4))] if not end else []) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def jablonec(rot, snow):
    """Jablonec nad Nisou: two storeys, seven axes, cream-yellow with dark red-brown corner strips, bands and window frames, a small gabled part in the middle, a dark roof with a light edge, a canopy on brown timber posts, at one end a low wing (photo Jablonec nad Nisou IMG 9044, 2023)"""
    Y, B_, R = (242, 222, 164), (132, 62, 48), tiles((86, 82, 84), dark=0.86)
    a, b, y0, y1, H = 0.22, 0.95, 0.36, 0.74, m(7.6)
    kw = dict(trim=B_, socle=(140, 124, 112), socle_z=m(0.6), **KW)
    S = block(rot, snow, a, b, y0, y1, H, Y, None, floors=((m(1.1), m(2.9)), (m(4.8), m(6.4))), n=7, w=0.044, nside=3, shape=None, extra=strips(a, b, y0, y1, B_, 0.018, ((m(3.9), 0.5), (H - m(0.3), 0.5))), **kw) + end_gables(rot, snow, a, b, y0, y1, H, m(3.0), Y, R, 0.034)
    xc = (a + b) / 2
    S += [rot.solid(gable_prism(xc - 0.11, xc + 0.11, y0 - 0.004, y1 + 0.004, H - 0.2, H + m(2.4), "y"), mat=lambda ctx: paint(paint(flat(Y, 4)(ctx), np.abs(ctx.z - H - m(0.1)) < 0.6, B_), (np.abs(ctx.x - xc) < 0.022) & (np.abs(ctx.z - H - m(0.9)) < m(0.55)), PANE)), rot.solid(gable_roof(xc - 0.14, xc + 0.14, y0 - 0.030, y1 + 0.030, H - m(0.3), H + m(2.9), 1.3, "y"), mat=season_snow(R, snow, 0.5))]
    S += block(rot, snow, 0.05, 0.22, 0.40, 0.70, m(3.9), Y, R, floors=((m(1.1), m(2.8)),), n=2, w=0.044, nside=2, shape="x", rise=m(1.5), over=0.018, extra=strips(0.05, 0.22, 0.40, 0.70, B_, 0.016), **kw)
    return S + posts(rot, a, b, y0, m(3.9), (118, 100, 92), (112, 72, 52), 6) + [track_board(rot, 0.50, 0.66, 0.205, m(3.6), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


FR, FR_ROOF, FR_W = (244, 245, 243), tiles((58, 60, 66), dark=0.84), (62, 56, 54)


def frydlant(rot, snow):
    """Frýdlant v Čechách, the middle: white walls, almost black roofs, two storeys with a bigger gable at one end and a smaller one beside it, both on carved brackets (photo Frýdlant v Čechách železniční stanice (září 2026))"""
    y0, y1, H = 0.38, 0.74, m(7.6)
    kw = dict(trim=(222, 224, 222), socle=(170, 168, 162), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.0, 1.0, 0.40, 0.72, m(3.9), FR, FR_ROOF, floors=((m(1.1), m(2.8)),), n=8, w=0.044, nside=0, shape="x", rise=m(1.7), over=0.0, **kw)
    S += block(rot, snow, 0.12, 0.90, y0, y1, H, FR, FR_ROOF, floors=((m(1.1), m(2.8)), (m(4.8), m(6.4))), n=7, w=0.042, nside=2, shape="x", rise=m(2.0), over=0.028, **kw)
    for c, d, rise, t in ((0.14, 0.42, m(3.0), H + m(0.3)), (0.58, 0.76, m(2.0), H)):
        S += block(rot, snow, c, d, y0 - 0.022, y1 + 0.022, t, FR, None, floors=((m(1.1), m(2.8)), (m(4.8), m(6.4))), n=2, w=0.042, nside=0, shape=None, **kw)
        S += [rot.solid(gable_prism(c, d, y0 - 0.022, y1 + 0.022, t - 0.2, t + rise - 0.5, "y"), mat=lambda ctx, xc=(c + d) / 2, t=t: paint(flat(FR, 4)(ctx), (np.abs(ctx.x - xc) < 0.016) & (np.abs(ctx.z - t - m(0.9)) < m(0.55)), PANE)), rot.solid(gable_roof(c - 0.045, d + 0.045, y0 - 0.075, y1 + 0.075, t - m(0.45), t + rise + 1.0, 1.4, "y"), mat=season_snow(FR_ROOF, snow, 0.5))]
    return S + posts(rot, 0.0, 1.0, y0, m(4.0), (62, 64, 70), (44, 44, 48), 7) + [track_board(rot, 0.44, 0.58, 0.205, m(3.6), m(4.4)), chimney(rot, 0.50, 0.56, H + m(1.4), H + m(2.8), (196, 150, 90))] + apron(rot, 0.5, 0.5, STREET, (190, 186, 178))


def frydlant_wing(flip):
    def model(rot, snow):
        """Frýdlant v Čechách, a long low wing with the dark canopy on thin black posts (the same photograph)"""
        X = mirror(flip)
        a, b = X(0.06, 1.0)
        kw = dict(trim=(222, 224, 222), socle=(170, 168, 162), socle_z=m(0.6), **KW)
        C = Clip(rot)
        S = block(rot, snow, a, b, 0.40, 0.72, m(3.9), FR, None, floors=((m(1.1), m(2.8)),), n=7, w=0.044, nside=2, shape=None, **kw)
        S += [C.solid(gable_prism(a, b, 0.40, 0.72, m(3.8), m(5.4), "x"), mat=flat(FR, 4)), C.solid(gable_roof(a - 0.03, b + 0.03, 0.375, 0.745, m(3.6), m(6.0), 1.4, "x"), mat=season_snow(FR_ROOF, snow, 0.5))]
        return S + posts(rot, a, b, 0.38, m(4.0), (62, 64, 70), (44, 44, 48), 6) + apron(rot, 0.5, 0.5, STREET, (190, 186, 178))
    return model


def jablonne(kind):
    def model(rot, snow):
        """Jablonné v Podještědí: a very long house of two storeys, red brick with cream bands and frames, round-arched windows below, brown hipped roofs, a slightly higher block at each end and a flat timbered gable in the middle, on the track side a dark veranda between two low brick pavilions with blind arches (photos Jablonné v
        Podještědí - nádraží (stav březen 2025); Jablonné v Podještědí, 2022)"""
        X = mirror(kind == "right")
        R = tiles((118, 70, 58), dark=0.86)
        y0, y1, H, T = 0.38, 0.73, m(7.8), m(8.8)
        kw = dict(trim=STONE, socle=(178, 150, 126), socle_z=m(0.5), **KW)

        def dec(xs, H):
            def g(ctx, out):
                s = np.abs(ctx.n[:, 2]) < 0.5
                out = _brick(ctx, out, s)
                for z in (m(4.1), H - m(0.4)):
                    out = paint(out, s & (np.abs(ctx.z - z) < 0.55), STONE)
                for face in ("S", "N"):
                    out = arches(ctx, out, xs, 0.052, m(0.7), m(2.5), PANE, STONE, face=face)
                return out
            return g
        if kind == "middle":
            xs = [0.08, 0.20, 0.80, 0.92]
            S = block(rot, snow, 0.0, 1.0, y0, y1, H, BRICK, R, floors=((m(4.9), m(6.6)),), xs=xs, w=0.042, nside=0, shape="x", rise=m(2.0), over=0.0, extra=dec(xs, H), **kw)
            xm = [0.37, 0.50, 0.63]
            S += block(rot, snow, 0.28, 0.72, y0 - 0.02, y1 + 0.02, H + m(0.3), BRICK, None, floors=((m(4.9), m(6.6)),), xs=xm, w=0.044, nside=0, shape=None, extra=dec(xm, H + m(0.3)), **kw)
            S += fancy_gable(rot, snow, 0.28, 0.72, y0 - 0.02, y1 + 0.02, H + m(0.3), m(2.2), (150, 96, 70), (120, 72, 54), R, 0.032)
            S += posts(rot, 0.0, 1.0, y0, m(3.9), (94, 78, 72), (92, 62, 50), 6) + [track_board(rot, 0.42, 0.58, 0.215, m(3.5), m(4.3)), board(rot, 0.42, 0.58, y1 + 0.028, m(3.4), m(4.1))]
        else:
            a, b = X(0.05, 0.62)
            c, d = X(0.62, 1.0)
            xs = [c + (d - c) * (i + 0.5) / 3 for i in range(3)]
            x2 = [a + (b - a) * (i + 0.5) / 4 for i in range(4)]
            S = block(rot, snow, c, d, y0, y1, H, BRICK, R, floors=((m(4.9), m(6.6)),), xs=xs, w=0.042, nside=0, shape="x", rise=m(2.0), over=0.0, extra=dec(xs, H), **kw)
            S += block(rot, snow, a, b, y0 - 0.03, y1 + 0.03, T, BRICK, R, floors=((m(4.9), m(6.8)),), xs=x2, w=0.048, nside=2, shape="hip", rise=m(2.2), ridge=0.35, over=0.040, extra=dec(x2, T), **kw)
            e, f_ = X(0.08, 0.40)

            def pav(ctx):
                out = _brick(ctx, flat(BRICK, 6)(ctx), np.ones(len(ctx.x), bool))
                for i in range(3):
                    x = e + (f_ - e) * (i + 0.5) / 3
                    on = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.034) & (ctx.z > m(0.8)) & (ctx.z < m(2.6))
                    out = paint(paint(out, on, STONE), on & (np.abs(ctx.x - x) < 0.024) & (ctx.z < m(2.4)), (150, 66, 46))
                return out
            S += [rot.solid(box(e, f_, 0.215, y0, 0, m(3.6)), mat=pav), rot.solid(gable_roof(e - 0.02, f_ + 0.02, 0.200, y0 + 0.05, m(3.5), m(4.9), 1.4, "x"), mat=season_snow(R, snow, 0.5))]
            S += posts(rot, *X(0.42, 1.0), y0, m(3.9), (94, 78, 72), (92, 62, 50), 4) + [chimney(rot, X(k, k)[0], 0.55, T + m(1.0), T + m(3.2), (178, 92, 66)) for k in (0.24, 0.44)]
        return S + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def long_arched(wall, stone, roof, gable=False):
    def model(rot, snow):
        """A long house of two storeys with sandstone frames, bands and corners and arched doors and windows on the ground floor: Hrádek nad Nisou, cream-white with ochre stone under a grey metal roof; Chrastava, salmon-pink under a dark roof, a gable in the middle with a clock (both repaired in 2026, after dated photographs
        described in the list)"""
        a, b, y0, y1, H = 0.05, 0.95, 0.37, 0.74, m(7.8)
        xs = [a + (b - a) * (i + 0.5) / 8 for i in range(8)]

        def f(ctx, out):
            out = strips(a, b, y0, y1, stone, 0.020, ((m(4.0), 0.6), (H - m(0.3), 0.6)))(ctx, out)
            for face in ("S", "N"):
                out = arches(ctx, out, xs, 0.050, m(0.3), m(2.5), PANE, stone, face=face)
            return out
        S = block(rot, snow, a, b, y0, y1, H, wall, roof, trim=stone, floors=((m(4.8), m(6.5)),), xs=xs, w=0.044, nside=2, shape="hip" if not gable else "x", rise=m(2.2), ridge=0.7, over=0.028, socle=(170, 160, 144), socle_z=m(0.5), extra=f, **KW)
        if gable:
            def tri(ctx, out):
                r = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(1.3)) * ZW)
                return paint(paint(out, r < 3.6, (72, 70, 72)), r < 2.8, (248, 248, 244))
            S += block(rot, snow, 0.36, 0.64, y0 - 0.02, y1 + 0.02, H + m(0.5), wall, roof, trim=stone, floors=((m(4.8), m(6.5)),), n=3, w=0.042, nside=0, shape="y", rise=m(2.8), over=0.026, socle=(170, 160, 144), socle_z=m(0.5), extra=lambda ctx, out: arches(ctx, arches(ctx, strips(0.36, 0.64, y0 - 0.02, y1 + 0.02, stone, 0.020, ((m(4.0), 0.6),))(ctx, out), (0.42, 0.50, 0.58), 0.050, m(0.1), m(2.6), (92, 62, 50), stone, face="S"), (0.42, 0.50, 0.58), 0.050, m(0.1), m(2.6), (92, 62, 50), stone, face="N"), gable=tri, **KW)
        else:
            S += [chimney(rot, x, 0.55, H + m(1.2), H + m(3.2), (190, 120, 90)) for x in (0.32, 0.68)]
        return S + [track_board(rot, 0.42, 0.58, y0 - 0.026, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, (190, 186, 178))
    return model


def semily(rot, snow):
    """Semily: two storeys, ochre-yellow, a gable at both ends with a small toothed edge, red-brown roof, brown windows, a dark veranda along the front (photo Semily - nádraží po rekonstrukci (stav září 2024) (1))"""
    Y, BR, R = (246, 208, 108), (112, 66, 44), tiles((134, 66, 52), dark=0.86)
    y0, y1, H, T = 0.38, 0.73, m(7.2), m(8.4)
    kw = dict(trim=BR, socle=(196, 176, 130), socle_z=m(0.4), glass=PANE, frame=0.006, noise=4)
    S = block(rot, snow, 0.30, 0.72, y0, y1, H, Y, R, floors=((m(1.1), m(2.8)), (m(4.7), m(6.2))), n=6, w=0.036, nside=0, shape="x", rise=m(1.9), over=0.012, **kw)
    for a, b in ((0.06, 0.34), (0.68, 0.94)):
        xc = (a + b) / 2
        S += block(rot, snow, a, b, y0 - 0.04, y1 + 0.04, T, Y, R, floors=((m(1.1), m(2.8)), (m(4.9), m(6.5))), n=2, w=0.038, nside=2, shape="y", rise=m(2.8), over=0.036, gable=lambda ctx, out, xc=xc: paint(out, (np.abs(ctx.x - xc) < 0.018) & (np.abs(ctx.z - T - m(0.7)) < m(0.45)), PANE), **kw)
    return S + posts(rot, 0.08, 0.98, y0 - 0.02, m(3.9), (84, 74, 72), (112, 62, 46), 6, depth=0.145) + [track_board(rot, 0.42, 0.56, 0.205, m(3.6), m(4.4))] + apron(rot, 0.5, 0.5, STREET, (190, 188, 182))


# ----------------------------------------------------------------- the halls of the bus stations
def lipa_an(rot, snow):
    """Česká Lípa, the bus station: a long block of two storeys, pale blue-grey, flat roof, square white windows upstairs, the ground floor set back behind square posts with a glazed front, the name in red capitals (photo Autobusové nádraží Česká Lípa (2025))"""
    G, H = (196, 208, 222), m(7.6)

    def up(ctx):
        out = flat(G, 4)(ctx)
        s = np.abs(ctx.n[:, 1]) > 0.7
        g = s & (np.abs(np.mod(ctx.x, 0.2) - 0.1) < 0.050) & (ctx.z > m(5.0)) & (ctx.z < m(6.7))
        out = paint(out, g, (250, 250, 250))
        out = paint(out, g & (np.abs(np.mod(ctx.x, 0.2) - 0.1) < 0.040) & (np.abs(np.mod(ctx.x, 0.2) - 0.1) > 0.003) & (ctx.z > m(5.2)) & (ctx.z < m(6.5)), PANE)
        t = seen(ctx, "S") & (np.abs(ctx.z - m(4.1)) < m(0.35)) & (np.abs(ctx.x - 0.5) < 0.40) & (np.mod(ctx.x, 0.030) < 0.020)
        return paint(out, t, (206, 40, 44))

    def low(ctx):
        out = flat((160, 172, 186), 4)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(0.4)) & (ctx.z < m(3.1)) & (np.mod(ctx.x, 0.05) > 0.007)
        return paint(out, g, (98, 118, 130))
    S = [rot.solid(box(0.0, 1.0, 0.34, 0.70, 0, m(3.4)), mat=low), rot.solid(box(0.0, 1.0, 0.32, 0.78, m(3.4), H), mat=up), gutter(rot, 0.0, 1.0, 0.31, 0.79, H - 0.2, m(0.4), (176, 188, 202)), flat_roof(rot, 0.0, 1.0, 0.31, 0.79, H + m(0.4) - 0.8, (140, 140, 140))]
    S += [rot.solid(box(x - 0.012, x + 0.012, 0.745, 0.770, 0, m(3.4)), G) for x in (0.1, 0.3, 0.5, 0.7, 0.9)] + [rot.solid(box(0.44, 0.56, 0.55, 0.56, H + m(0.4), H + m(1.8)), mat=lambda ctx: np.where((ctx.x < 0.5)[:, None], np.array((206, 40, 44), float), np.array((40, 84, 170), float)))]
    return S + apron(rot, 0.5, 0.5, (176, 172, 164), (176, 172, 164))


def lipa_an_wing(rot, snow):
    """Česká Lípa, the bus station, the wing at its right end with corner windows and the bright red railing before it (the same photograph)"""
    G, H = (196, 208, 222), m(7.6)

    def w(ctx):
        out = flat(G, 4)(ctx)
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        g = s & (((ctx.z > m(4.7)) & (ctx.z < m(6.9))) | ((ctx.z > m(0.8)) & (ctx.z < m(3.0)) & (np.abs(ctx.n[:, 1]) > 0.7)))
        g &= (ctx.x > 0.10) | (np.abs(ctx.n[:, 0]) > 0.7)
        return paint(paint(out, g, (250, 250, 250)), g & (np.mod(u, 0.075) > 0.012) & (np.mod(ctx.z, m(1.1)) > m(0.12)), PANE)
    S = [rot.solid(box(0.0, 0.66, 0.30, 0.80, 0, H), mat=w), gutter(rot, 0.0, 0.67, 0.29, 0.81, H - 0.2, m(0.4), (176, 188, 202)), flat_roof(rot, 0.0, 0.67, 0.29, 0.81, H + m(0.4) - 0.8, (140, 140, 140))]
    S += [rot.solid(box(0.10, 0.92, 0.905, 0.913, z, z + 0.5), (206, 40, 44)) for z in (2.0, 4.0)] + [rot.solid(box(x - 0.005, x + 0.005, 0.904, 0.914, 0, 4.4), (206, 40, 44)) for x in np.linspace(0.12, 0.90, 5)] + [rot.solid(lambda p, x=x: np.sqrt((p[0] - x * TW) ** 2 + (p[1] - 0.86 * TW) ** 2 + (p[2] - 1.0) ** 2) - 3.2, (84, 118, 66), snow=True) for x in (0.74, 0.82, 0.90)]
    return S + apron(rot, 0.5, 0.5, (176, 172, 164), (176, 172, 164))


def bor_an(rot, snow):
    """Nový Bor, the hall of the bus station: one storey under one big slanted roof with a very deep dark brown edge that runs up to a point, on it the white capitals NOVÝ BOR, walls of grey stone chips, high windows, a covered corner on two square pillars (photo Nový Bor, autobusové nádraží (2))"""
    def zt(p):
        return m(7.4) - m(3.6) * np.clip((p[0] / TW - 0.10) / 0.82, 0, 1) - m(1.2) * np.clip(np.abs(p[1] / TW - 0.80) / 0.5, 0, 1)

    def roof(p):
        z, h = p[2] / ZW, zt(p)
        return np.maximum(np.maximum(np.maximum(0.07 * TW - p[0], p[0] - 0.95 * TW), np.maximum(0.28 * TW - p[1], p[1] - 0.86 * TW)), np.maximum(h - m(1.5) - z, z - h) * ZW * 0.6)

    def rm(ctx):
        out = np.where((ctx.n[:, 2] > 0.5)[:, None], flat((112, 96, 86), 7)(ctx), np.array((74, 52, 42), float))
        k = (m(7.4) - m(3.6) * np.clip((ctx.x - 0.10) / 0.82, 0, 1)) - ctx.z
        return paint(out, seen(ctx, "S") & (np.abs(k - m(0.75)) < m(0.42)) & (ctx.x > 0.14) & (ctx.x < 0.50) & (np.mod(ctx.x, 0.048) < 0.034) & (np.abs(ctx.x - 0.325) > 0.014), (244, 244, 240))

    def wall(ctx):
        out = flat((158, 156, 150), 13)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.mod(ctx.x - 0.36, 0.17) - 0.085) < 0.050) & (ctx.z > m(0.8)) & (ctx.z < m(3.6)) & (ctx.x > 0.36)
        return paint(paint(out, g, (60, 52, 48)), g & (np.abs(np.mod(ctx.x - 0.36, 0.17) - 0.085) < 0.042), (112, 134, 146))
    S = [rot.solid(roof, mat=rm, snow=True), rot.solid(lambda p: np.maximum(np.maximum(np.maximum(0.32 * TW - p[0], p[0] - 0.90 * TW), np.maximum(0.33 * TW - p[1], p[1] - 0.78 * TW)), np.maximum(-p[2] / ZW, p[2] / ZW - zt(p) + m(0.8)) * ZW * 0.6), mat=wall)]
    S += [rot.solid(lambda p, x=x: np.maximum(np.maximum(np.abs(p[0] / TW - x) - 0.026, np.abs(p[1] / TW - 0.76) - 0.026) * TW, np.maximum(-p[2] / ZW, p[2] / ZW - zt(p) + m(0.8)) * ZW * 0.6), (170, 168, 162)) for x in (0.14, 0.26)]
    return S + [rot.solid(box(0.10, 0.32, 0.36, 0.78, 0, m(0.9)), (150, 148, 142))] + apron(rot, 0.5, 0.5, (176, 172, 164), (176, 172, 164))


def doksy_an(rot, snow):
    """Doksy, the bus station rebuilt until February 2026: a low waiting house of brown timber slats under a flat roof with an open part, beside it a lawn with a gravel path and a pergola of dark steel with slats (after pictures from the air on the page named in the list, looked at only)"""
    W, D = (158, 108, 72), (56, 60, 66)

    def slat(ctx):
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where((np.mod(u, 0.022) < 0.007)[:, None], np.array(W, float) - 34, flat(W, 6)(ctx))
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.30) < 0.05) & (ctx.z > m(1.0)) & (ctx.z < m(2.6)), PANE)
    S = [rot.solid(box(0.10, 0.44, 0.40, 0.66, 0, m(3.0)), mat=slat), rot.solid(box(0.07, 0.66, 0.36, 0.70, m(3.0), m(3.5)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((132, 134, 134), 5)(ctx), np.array(D, float)), snow=True)]
    S += [rot.solid(box(x - 0.007, x + 0.007, y - 0.007, y + 0.007, 0, m(3.0)), D) for x in (0.54, 0.64) for y in (0.38, 0.68)] + [rot.solid(box(0.47, 0.62, 0.42, 0.45, m(0.4), m(0.55)), W)]
    S += [rot.solid(box(0.70, 0.98, 0.10, 0.95, 0, 0.7), mat=lambda ctx: np.where((np.abs(ctx.x - 0.84 - 0.05 * np.sin(ctx.y * 9)) < 0.030)[:, None], flat((196, 184, 158), 9)(ctx), flat((98, 146, 72), 12)(ctx)))]
    S += [rot.solid(box(x - 0.006, x + 0.006, y - 0.006, y + 0.006, 0, m(2.8)), D) for x in (0.74, 0.94) for y in (0.30, 0.50, 0.70)] + [rot.solid(box(0.72, 0.96, y - 0.005, y + 0.005, m(2.7), m(2.95)), (150, 104, 70)) for y in np.linspace(0.28, 0.72, 9)]
    S += [rot.solid(box(0.06, 0.94, 0.955, 0.965, 0, m(1.7)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.020) < 0.005)[:, None], np.array((150, 88, 50), float), np.array((190, 118, 68), float)))]
    return S + apron(rot, 0.5, 0.5, (194, 190, 180), (194, 190, 180))


def tanvald_snack(rot, snow):
    """Tanvald, Terminál, the round light blue snack house under a white pointed tent roof (photo Bus and train terminal II, Tanvald)"""
    def tent(p):
        r = np.hypot(p[0] / TW - 0.5, p[1] / TW - 0.55)
        z = p[2] / ZW
        h = m(4.4) + m(3.6) * np.clip(1 - r / 0.33, 0, 1) ** 1.7
        return np.maximum((r - 0.33) * TW, (np.abs(z - h) - 0.8) * ZW * 0.45)

    def blue(ctx):
        out = flat((126, 152, 212), 4)(ctx)
        an = np.arctan2(ctx.y - 0.55, ctx.x - 0.5)
        out = paint(out, (np.abs(an - 1.2) < 0.17) & (ctx.z < m(2.8)), (186, 188, 192))
        return paint(out, (np.abs(an - 1.9) < 0.42) & (np.abs(ctx.z - m(3.3)) < m(0.28)) & (np.mod(an, 0.085) < 0.055), (52, 60, 92))
    S = [rot.solid(lambda p: sd_cyl_z(p, 0.5, 0.55, 0.245, 0, m(4.4)), mat=blue), rot.solid(tent, mat=flat((236, 238, 238), 4), snow=True), rot.solid(lambda p: sd_cyl_z(p, 0.5, 0.55, 0.020, m(7.4), m(9.2)), (84, 88, 94))]
    return S + apron(rot, 0.5, 0.5, (196, 180, 148), (196, 180, 148))


MODELS = {"lbk_tanvald_left": tanvald(False), "lbk_tanvald_right": tanvald(True), "lbk_brod_left": brod("left"), "lbk_brod_middle": brod("middle"), "lbk_brod_right": brod("right"), "lbk_jablonec": jablonec, "lbk_frydlant": frydlant, "lbk_frydlant_left": frydlant_wing(False), "lbk_frydlant_right": frydlant_wing(True),
          "lbk_jablonne_left": jablonne("left"), "lbk_jablonne_middle": jablonne("middle"), "lbk_jablonne_right": jablonne("right"), "lbk_hradek_house": long_arched((248, 242, 224), (214, 176, 110), sheet_metal((140, 144, 148))), "lbk_chrastava_house": long_arched((238, 168, 142), (226, 204, 164), tiles((84, 80, 84), dark=0.86), True), "lbk_semily_house": semily,
          "lbk_kind10_orange": brick_timber(tiles((188, 100, 66), dark=0.86), True), "lbk_kind10_grey": brick_timber(sheet_metal((128, 130, 132)), False), "lbk_lipa_an": lipa_an, "lbk_lipa_an_wing": lipa_an_wing, "lbk_bor_an": bor_an, "lbk_tanvald_snack": tanvald_snack, "lbk_doksy_an": doksy_an,
          "lbk_liberec_gable": liberec_gable, "lbk_liberec_link": liberec_link, "lbk_liberec_middle": liberec_middle, "lbk_lipa_high": lipa(True), "lbk_lipa_low": lipa(False), "lbk_turnov_left": turnov_end(False), "lbk_turnov_right": turnov_end(True), "lbk_turnov_middle": turnov_middle,
          "lbk_turnov_yellow": turnov_yellow, "lbk_mimon": mimon, "lbk_bor": bor, "lbk_bor_wing": bor_wing, "lbk_doksy": doksy, "lbk_doksy_annex": doksy_annex, "lbk_splavy": splavy, "lbk_brick_small": brick_small}

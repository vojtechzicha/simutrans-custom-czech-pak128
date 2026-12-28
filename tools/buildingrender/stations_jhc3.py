"""Station houses of the Jihočeský kraj, third part: Strakonice, České Velenice, Protivín, Český Krumlov (group StationsJHC) and two kinds that serve several stations (group Stations). After the list of the Jihočeský timetable session (stations_rail.md
nos. 5, 7, 11, 14-16; 28 December 2026) and the photographs on Wikimedia Commons named per model; atlasdrah.net and vlakemjednoduse.cz were looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, board, chimney, letters, paint, seen, track_roof
from stations import box, gutter
from stations_jhc import Clip
from stations_kvk import arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_ulk2 import mirror, pediment, strips
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (174, 170, 160), (170, 164, 156), (84, 92, 100)
KW = dict(glass=PANE, frame=0.007, noise=4)

# ----------------------------------------------------------------- Strakonice
ST_W, ST_Y, ST_DY, ST_ROOF = (244, 242, 234), (246, 220, 120), (236, 184, 62), tiles((214, 98, 58), dark=0.86)


def _st(a, b):
    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        g = s & (ctx.z < m(4.0))
        out = np.where((g & ~(np.abs(out - np.array(PANE)).sum(1) < 30) & ~(out.min(1) > 246))[:, None], np.where((np.mod(ctx.z, 2.4) < 0.5)[:, None], np.array(ST_DY, float) - 26, np.array(ST_DY, float)), out)
        out = paint(out, s & (np.abs(ctx.z - m(4.1)) < 0.5), ST_Y)
        e = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), 9.0) if a is not None else np.full(len(ctx.x), 9.0)
        return paint(out, s & (e < 0.024) & (ctx.z > m(4.1)), ST_Y)
    return f


def strakonice(flip):
    def model(rot, snow):
        """Strakonice (repaired 2019-20), half of the house: a higher gabled end part and half of the long middle, white upstairs with yellow corner strips and window frames, the ground floor deep yellow with grooves like stone, bright orange-red tiles, a veranda on
        dark iron columns along the tracks (photo Železniční stanice Strakonice (srpen 2024))"""
        X = mirror(flip)
        a, b = X(0.06, 0.40)
        c, d = X(0.40, 1.0)
        xs = [c + (d - c) * (i + 0.5) / 5 for i in range(5)]
        H, T = m(8.0), m(9.2)
        kw = dict(trim=(250, 248, 240), socle=(176, 168, 150), socle_z=m(0.5), **KW)
        F = ((m(1.0), m(2.9)), (m(5.0), m(6.8)))
        S = block(rot, snow, c, d, 0.38, 0.72, H, ST_W, ST_ROOF, floors=F, xs=xs, w=0.046, nside=0, shape="x", rise=m(2.2), over=0.0, extra=_st(None, None), **kw)
        S += block(rot, snow, a, b, 0.34, 0.76, T, ST_W, ST_ROOF, floors=F, n=3, w=0.046, nside=3, shape="y", rise=m(3.0), over=0.026, extra=_st(a, b),
                   gable=lambda ctx, out: paint(paint(out, (np.abs(ctx.x - (a + b) / 2) < 0.040) & (np.abs(ctx.z - T - m(0.7)) < m(0.9)), ST_Y), (np.abs(np.abs(ctx.x - (a + b) / 2) - 0.018) < 0.011) & (np.abs(ctx.z - T - m(0.7)) < m(0.6)), PANE), **kw)
        S += [chimney(rot, X(0.70, 0.70)[0], 0.55, H + m(1.4), H + m(3.2), (196, 96, 70))]
        return S + track_roof(rot, *X(0.10, 1.0), 0.36, m(3.9), depth=0.150, sheet=(186, 200, 206), post=(62, 66, 72), n=5, drop=0.5) + apron(rot, 0.5, 0.5, STREET, (188, 186, 180))
    return model


def strakonice_roof(rot, snow):
    """Strakonice, the roof of the terminal beside the house: a folded edge of light grey metal panels on slanting raw concrete walls (the same photograph; Nádraží Strakonice 2022 (3))"""
    def zt(x):
        return m(6.2) - m(1.4) * x

    def roof(p):
        x, z = p[0] / TW, p[2] / ZW
        k = np.maximum(zt(x) - m(1.2) * np.clip(1 - np.abs(p[1] / TW - 0.52) / 0.3, 0.4, 1) - z, z - zt(x) - 0.6) * ZW * 0.6
        return np.maximum(np.maximum(0.03 * TW - p[0], p[0] - 0.99 * TW), np.maximum(np.maximum(0.22 * TW - p[1], p[1] - 0.86 * TW), k))

    def panel(ctx):
        top = ctx.n[:, 2] > 0.5
        e = np.where(np.abs(ctx.n[:, 1]) > np.abs(ctx.n[:, 0]), ctx.x, ctx.y)
        return np.where(top[:, None], flat((150, 154, 156), 5)(ctx), np.where((np.mod(e, 0.09) < 0.007)[:, None], np.array((152, 158, 162), float), np.array((200, 206, 208), float)))

    def slant(x0, s):
        def f(p):
            x = p[0] / TW - x0 - s * p[2] / ZW * 0.004
            return np.maximum(np.maximum((np.abs(x) - 0.045) * TW * 0.95, (np.abs(p[1] / TW - 0.55) - 0.20) * TW), np.maximum(-p[2] / ZW, p[2] / ZW - zt(p[0] / TW) + 1.0) * ZW * 0.7)
        return f
    S = [rot.solid(roof, mat=panel, snow=True)] + [rot.solid(slant(x, s), mat=flat((176, 172, 164), 9)) for x, s in ((0.24, 1), (0.74, -1))]
    return S + [rot.solid(box(0.40, 0.60, 0.50, 0.53, 0, m(0.5)), (92, 78, 66)), rot.solid(box(0.36, 0.40, 0.45, 0.62, 0, m(3.2)), (206, 208, 206))] + apron(rot, 0.5, 0.5, (178, 176, 170), (188, 186, 180))


# ----------------------------------------------------------------- České Velenice
VE, VE_ROOF, VE_TILE = (228, 204, 146), sheet_metal((192, 62, 52)), (236, 222, 180)


def _ve(ctx, out, a=None, b=None):
    s = np.abs(ctx.n[:, 2]) < 0.5
    t = seen(ctx, "N") & (ctx.z < m(3.6)) & (np.abs(out - np.array(PANE)).sum(1) > 40)
    out = np.where(t[:, None], np.where(((np.mod(ctx.z, 1.0) < 0.24) | (np.mod(ctx.x, 0.03) < 0.004))[:, None], np.array(VE_TILE, float) - 18, np.array(VE_TILE, float)), out)
    out = paint(out, s & (np.abs(ctx.z - m(4.2)) < 0.5), (240, 222, 174))
    if a is not None:
        e = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), np.minimum(np.abs(ctx.y - 0.36), np.abs(ctx.y - 0.76)))
        out = np.where((s & (e < 0.030) & (np.mod(ctx.z, m(0.9)) < m(0.72)) & ~t)[:, None], np.array((216, 188, 128), float), out)
    return out


def velenice_wing(flip):
    def model(rot, snow):
        """České Velenice, a wing: a little higher block with a hipped bright red metal roof and rusticated corners, beside it the lower long part, sand-yellow, the ground floor on the track side in cream glazed tiles (photos Železniční stanice České Velenice (září 2026); České
        Velenice - nádraží, 2024-03, obr01)"""
        X = mirror(flip)
        a, b = X(0.03, 0.50)
        c, d = X(0.50, 1.0)
        xs = [c + (d - c) * (i + 0.5) / 5 for i in range(5)]
        F = ((m(1.1), m(3.0)), (m(5.0), m(6.8)))
        kw = dict(trim=(238, 226, 196), socle=(150, 128, 104), socle_z=m(0.6), **KW)
        S = block(rot, snow, c, d, 0.39, 0.73, m(7.8), VE, VE_ROOF, floors=F, xs=xs, w=0.048, nside=0, shape="x", rise=m(1.9), over=0.0, extra=_ve, **kw)
        S += block(rot, snow, a, b, 0.36, 0.76, m(8.8), VE, VE_ROOF, floors=F, n=5, w=0.046, nside=3, shape="hip", rise=m(2.2), ridge=0.3, over=0.024, extra=lambda ctx, out: _ve(ctx, out, a, b), cornice=(240, 222, 174), **kw)
        return S + [chimney(rot, X(0.62, 0.62)[0], 0.55, m(8.8), m(12.0), (176, 92, 70), 0.012)] + apron(rot, 0.5, 0.5, STREET, (188, 184, 176))
    return model


def velenice_middle(rot, snow):
    """České Velenice, the middle: to the street a tall flat-topped entrance block with three high windows of glass bricks over a dark red-brown clinker porch with three wooden doors, the board and the letters NÁDRAŽÍ, behind it the higher hipped roof (photo České Velenice - nádraží,
    2024-03, obr01; vlakemjednoduse.cz, July 2020)"""
    H, T = m(8.8), m(11.0)
    F = ((m(1.1), m(3.0)), (m(5.0), m(6.8)))
    kw = dict(trim=(238, 226, 196), socle=(150, 128, 104), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.0, 1.0, 0.36, 0.72, H, VE, None, floors=F, n=9, w=0.046, nside=0, shape=None, extra=_ve, **kw)
    S += block(rot, snow, 0.0, 1.0, 0.36, 0.72, H - 0.2, VE, VE_ROOF, n=0, xs=[], nside=0, shape="hip", rise=m(2.6), ridge=0.4, over=0.012, noise=3)

    def front(ctx):
        out = flat(VE, 4)(ctx)
        s = seen(ctx, "S")
        for x in (0.39, 0.50, 0.61):
            on = s & (np.abs(ctx.x - x) < 0.040) & (ctx.z > m(5.2)) & (ctx.z < m(9.6))
            out = paint(out, s & (np.abs(ctx.x - x) < 0.048) & (ctx.z > m(5.0)) & (ctx.z < m(9.8)), (206, 178, 122))
            out = np.where(on[:, None], np.where(((np.mod(ctx.z, 1.5) < 0.4) | (np.mod(ctx.x - x, 0.020) < 0.004))[:, None], np.array((104, 112, 112), float), np.array((150, 164, 160), float)), out)
        cl = s & (np.abs(ctx.x - 0.5) < 0.185) & (ctx.z < m(4.6))
        out = np.where(cl[:, None], np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], np.array((104, 58, 46), float), np.array((128, 72, 56), float)), out)
        for x in (0.39, 0.50, 0.61):
            out = paint(out, s & (np.abs(ctx.x - x) < 0.036) & (ctx.z < m(3.4)), (150, 104, 64))
            out = paint(out, s & (np.abs(ctx.x - x) < 0.028) & (ctx.z > m(1.0)) & (ctx.z < m(3.2)), (92, 98, 100))
        e = np.minimum(np.abs(ctx.x - 0.27), np.abs(ctx.x - 0.73))
        return np.where((s & (e < 0.034) & (np.mod(ctx.z, m(0.9)) < m(0.72)))[:, None], np.array((214, 186, 126), float), out)
    S += [rot.solid(box(0.27, 0.73, 0.70, 0.82, 0, T), mat=front), gutter(rot, 0.255, 0.745, 0.69, 0.835, T - 0.2, m(0.5), (240, 222, 174)), flat_roof(rot, 0.255, 0.745, 0.69, 0.835, T + m(0.5) - 0.8, (150, 110, 92)),
          board(rot, 0.42, 0.58, 0.824, m(4.7), m(5.4)), *([] if letters is None else [letters(rot, 0.41, 0.59, 0.824, m(9.95), m(10.6), (92, 62, 48))])]
    return S + [chimney(rot, 0.18, 0.55, H + m(0.8), H + m(4.0), (176, 92, 70), 0.012), track_board(rot, 0.40, 0.60, 0.352, m(4.4), m(5.2))] + apron(rot, 0.5, 0.5, STREET, (188, 184, 176))


# ----------------------------------------------------------------- Protivín
PR, PR_RED, PR_YEL, PR_ROOF = (232, 230, 224), (168, 62, 46), (238, 198, 98), tiles((84, 82, 86), dark=0.86)


def _pr(H, xs, posts):
    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        for face in ("S", "N"):
            for z0, sp in ((m(1.0), m(2.6)), (m(5.0), m(6.4))):
                out = arches(ctx, out, xs, 0.050, z0, sp, PANE, PR_RED, face=face)
                for x in xs:
                    fr = seen(ctx, face) & (np.abs(np.abs(ctx.x - x) - 0.030) < 0.008) & (ctx.z > z0) & (ctx.z < sp)
                    out = paint(out, fr, PR_YEL)
        out = paint(out, s & (np.abs(ctx.z - m(4.2)) < 0.6), PR_YEL)
        out = paint(out, s & (np.abs(ctx.z - m(3.75)) < 0.35), PR_RED)
        out = paint(out, s & (ctx.z > H - m(1.1)) & ((ctx.z > H - m(0.6)) | (np.mod(u, 0.036) < 0.018)), PR_RED)
        out = paint(out, s & (ctx.z < m(0.8)), PR_RED)
        for x in posts:
            out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.020), PR_RED)
        return paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.minimum(np.abs(ctx.y - 0.37), np.abs(ctx.y - 0.74)) < 0.024), PR_RED)
    return f


def _pr_veranda(rot, a, b):
    return track_roof(rot, a, b, 0.37, m(4.0), depth=0.155, sheet=(96, 94, 98), post=(66, 80, 98), n=max(3, int((b - a) * 6)), drop=0.7) + [rot.solid(box(a, b, 0.214, 0.222, m(3.3), m(3.7)), (140, 50, 42))]


def protivin_end(flip):
    def model(rot, snow):
        """Protivín, an end: two storeys, white-grey plaster between brick-red corner strips and a red foot, a toothed brick cornice, yellow window frames under red arches, a yellow band between the floors, a dark roof, a long veranda on blue-grey iron columns (photos Protivín Vlaková stanice;
        Protivín, nádraží (1); Protivín, train station building 01)"""
        X = mirror(flip)
        a, b = X(0.08, 1.0)
        xs = [a + (b - a) * (i + 0.5) / 6 for i in range(6)]
        H = m(8.0)
        S = block(rot, snow, a, b, 0.37, 0.74, H, PR, None, floors=(), xs=[], nside=0, shape=None, extra=_pr(H, xs, (a, (a + b) / 2, b)), noise=4)
        from stations_regular import end_gables
        S += end_gables(rot, snow, a, b, 0.37, 0.74, H, m(2.6), PR, PR_ROOF, 0.0 if False else 0.026, lambda ctx, out: paint(out, np.abs(ctx.n[:, 0]) > 0.7, PR)) if False else [rot.solid(gable_prism(a, b, 0.37, 0.74, H - 0.2, H + m(2.2), "x"), mat=flat(PR, 4)), Clip(rot).solid(gable_roof(a - 0.026, b + 0.026, 0.344, 0.766, H - m(0.3), H + m(2.8), 1.6, "x"), mat=season_snow(PR_ROOF, snow, 0.5))]
        S += [chimney(rot, X(k, k)[0], 0.555, H + m(1.6), H + m(3.4), (168, 78, 58)) for k in (0.36, 0.72)]
        return S + _pr_veranda(rot, a, b) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def protivin_middle(rot, snow):
    """Protivín, the middle, a little higher: a broad low gable with a round yellow window over three white doors (vlakemjednoduse.cz, February 2025)"""
    H = m(8.0)
    xs = [0.09, 0.19, 0.81, 0.91]
    S = block(rot, snow, 0.0, 1.0, 0.37, 0.74, H, PR, PR_ROOF, floors=(), xs=[], nside=0, shape="x", rise=m(2.6), over=0.0, extra=_pr(H, xs, ()), noise=4)
    T, xm = m(8.8), [0.37, 0.50, 0.63]

    def f(ctx, out):
        out = _pr(T, xm, (0.27, 0.73))(ctx, out)
        for x in xm:
            out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - x) < 0.026) & (ctx.z < m(2.2)), (246, 246, 242))
        return out
    S += block(rot, snow, 0.26, 0.74, 0.34, 0.78, T, PR, None, floors=(), xs=[], nside=0, shape=None, extra=f, noise=4)

    def tri(ctx):
        out = flat(PR, 4)(ctx)
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - T - m(0.8)) * ZW)
        return paint(paint(out, d < 4.2, PR_YEL), d < 2.4, PANE)
    S += [rot.solid(gable_prism(0.26, 0.74, 0.34, 0.78, T - 0.2, T + m(2.4), "y"), mat=tri), rot.solid(gable_roof(0.225, 0.775, 0.305, 0.815, T - m(0.4), T + m(3.0), 1.8, "y"), mat=season_snow(PR_ROOF, snow, 0.5)), board(rot, 0.41, 0.59, 0.786, m(3.7), m(4.5))]
    S += [rot.solid(gable_roof(0.245, 0.755, 0.800, 0.812, T - m(0.7), T + m(2.3), 1.6, "y"), PR_RED)]
    return S + _pr_veranda(rot, 0.0, 1.0) + [track_board(rot, 0.41, 0.59, 0.212, m(3.8), m(4.6))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Český Krumlov
def krumlov(rot, snow):
    """Český Krumlov: a long house of two storeys, pale lime-yellow with white frames and strips, windows with round tops upstairs, dark red-brown tiles, along the tracks a veranda with a bright red-brown roof on dark red posts, its end closed with a glazed timber wall (photo Český Krumlov
    staniční budova (srpen 2024))"""
    Y, W, a, b, y0, y1, H = (238, 234, 172), (250, 250, 244), 0.04, 0.96, 0.38, 0.72, m(7.6)
    xs = [a + (b - a) * (i + 0.5) / 8 for i in range(8)]

    def f(ctx, out):
        out = strips(a, b, y0, y1, W, 0.018, ((m(3.9), 0.5), (H - m(0.3), 0.6)))(ctx, out)
        for face in ("S", "N"):
            out = arches(ctx, out, xs, 0.044, m(4.6), m(5.9), PANE, W, face=face)
        return out
    S = block(rot, snow, a, b, y0, y1, H, Y, None, trim=W, floors=((m(1.1), m(2.8)),), xs=xs, w=0.044, nside=2, shape=None, socle=(178, 170, 150), socle_z=m(0.6), extra=f, **KW)
    from stations_regular import end_gables
    S += end_gables(rot, snow, a, b, y0, y1, H, m(3.0), Y, tiles((128, 66, 56), dark=0.86), 0.030) + [chimney(rot, x, 0.55, H + m(2.0), H + m(4.0), (182, 92, 70)) for x in (0.32, 0.66)]
    S += track_roof(rot, 0.02, 0.98, y0, m(4.0), depth=0.165, sheet=(182, 78, 58), post=(122, 40, 42), n=7, drop=0.7)
    S += [rot.solid(box(0.02, 0.035, 0.225, y0, 0, m(3.6)), mat=lambda ctx: np.where(((ctx.z > m(1.2)) & (np.mod(ctx.y, 0.04) > 0.010))[:, None], np.array((150, 172, 178), float), np.array((122, 40, 42), float)))]
    return S + [letters(rot, 0.34, 0.66, y1 + 0.004, m(6.9), m(7.4), (50, 48, 48)), track_board(rot, 0.42, 0.58, 0.208, m(3.5), m(4.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def krumlov_box(rot, snow):
    """Český Krumlov, the signal box before the house: ochre-yellow, a band of windows under a wide flat dark red roof (the same photograph)"""
    Y, a, b, y0, y1, H = (232, 184, 92), 0.30, 0.66, 0.30, 0.60, m(5.2)

    def f(ctx):
        out = flat(Y, 5)(ctx)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(3.0)) & (ctx.z < m(4.6))
        out = paint(out, g, (124, 146, 154))
        out = paint(out, g & ((np.mod(u, 0.075) < 0.010) | (ctx.z < m(3.2))), (112, 42, 42))
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.5)), (150, 84, 66))
        return paint(out, seen(ctx, "N") & (np.abs(ctx.x - 0.50) < 0.07) & (ctx.z > m(1.0)) & (ctx.z < m(2.6)), (236, 240, 236))
    return [rot.solid(box(a, b, y0, y1, 0, H), mat=f), rot.solid(box(a - 0.07, b + 0.07, y0 - 0.07, y1 + 0.07, H, H + m(0.6)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((134, 64, 58), 6)(ctx), np.array((112, 38, 40), float)), snow=True),
            rot.solid(box(0.70, 0.90, 0.40, 0.62, 0, m(3.2)), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.y, 0.03) < 0.006)[:, None], np.array((82, 62, 52), float), np.array((104, 80, 66), float))), rot.solid(gable_roof(0.68, 0.92, 0.37, 0.65, m(3.0), m(4.8), 1.5, "x"), mat=season_snow(tiles((128, 66, 56), dark=0.86), snow, 0.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- the ordinary houses
def small_middle(wall, strip, roof, door, socle=(172, 166, 152)):
    def model(rot, snow):
        """A narrow middle of two storeys with a gable to the track, on both sides wings of one storey with lower roofs, windows and doors with round tops (the line České Budějovice - Želnava, 1891; photo Zlatá Koruna železniční stanice 2019; atlasdrah.net 11954, 11959, 11964, 11977 in the list)"""
        y0, y1, H, T = 0.37, 0.71, m(4.2), m(6.4)
        kw = dict(trim=strip, socle=socle, socle_z=m(0.5), **KW)

        def f(xs, a, b, up):
            def g(ctx, out):
                out = strips(a, b, y0 - (0.02 if up else 0), y1 + (0.02 if up else 0), strip, 0.018, ((H - m(0.2), 0.45),))(ctx, out)
                for face in ("S", "N"):
                    out = arches(ctx, out, xs, 0.046, m(1.0), m(2.5), PANE, strip, face=face)
                    if up:
                        out = arches(ctx, out, (0.5,), 0.056, m(0.1), m(2.5), door, strip, face=face)
                        out = arches(ctx, out, (0.47, 0.53), 0.034, m(4.9), m(5.9), PANE, strip, face=face)
                return out
            return g
        S = []
        for a, b in ((0.06, 0.37), (0.63, 0.94)):
            xs = (a + 0.10, a + 0.21)
            S += block(rot, snow, a, b, y0, y1, H, wall, roof, floors=(), xs=[], nside=0, shape="x", rise=m(2.2), over=0.022, extra=f(xs, a, b, False), **kw)
        S += block(rot, snow, 0.36, 0.64, y0 - 0.02, y1 + 0.02, T, wall, roof, floors=(), xs=[], nside=0, shape="y", rise=m(2.4), over=0.032, extra=f((0.41, 0.59), 0.36, 0.64, True), **kw)
        return S + [chimney(rot, 0.40, 0.55, T + m(0.4), T + m(2.8), (178, 104, 82)), track_board(rot, 0.41, 0.59, y0 - 0.024, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def two_villas(wall, strip, roof, board_, veranda):
    def model(rot, snow):
        """Two separate, almost square blocks of two storeys with wide low roofs and a gable on every side, between them a low part with a timber veranda (the line České Budějovice - Linz, 1871; photo Rybník železniční stanice 09-2026 (01); atlasdrah.net 11827 in the list)"""
        y0, y1, H = 0.35, 0.73, m(6.8)
        kw = dict(trim=strip, socle=(170, 160, 142), socle_z=m(0.6), **KW)
        S = block(rot, snow, 0.34, 0.66, 0.40, 0.68, m(3.8), wall, roof, floors=((m(1.0), m(2.7)),), n=4, w=0.046, nside=0, shape="x", rise=m(1.6), over=0.0, **kw)
        for a, b in ((0.05, 0.36), (0.64, 0.95)):
            xc, yc = (a + b) / 2, (y0 + y1) / 2
            S += block(rot, snow, a, b, y0, y1, H, wall, None, floors=((m(1.0), m(2.7)), (m(4.2), m(5.8))), n=2, w=0.046, nside=2, shape=None, extra=strips(a, b, y0, y1, strip, 0.024, ((m(3.5), 0.6),)), **kw)

            def tri(ctx, xc=xc, yc=yc):
                u = np.where(np.abs(ctx.n[:, 1]) > np.abs(ctx.n[:, 0]), ctx.x - xc, ctx.y - yc)
                return paint(flat(wall, 4)(ctx), (np.abs(u) < 0.014) & (np.abs(ctx.z - H - m(0.7)) < m(0.4)), PANE)
            S += [rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + m(1.7), "x"), mat=tri), rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + m(1.7), "y"), mat=tri)]
            S += [rot.solid(gable_roof(a - 0.036, b + 0.036, y0 - 0.036, y1 + 0.036, H - m(0.4), H + m(2.1), 1.4, ax), mat=lambda ctx, r=season_snow(roof, snow, 0.5): np.where((ctx.n[:, 2] < 0.25)[:, None], np.array(board_, float), r(ctx))) for ax in "xy"]
            S.append(chimney(rot, xc, yc, H + m(1.6), H + m(3.4), (178, 104, 82)))
        S += [s for y, d in ((0.34, -1), (0.74, 1)) for s in ([rot.solid(box(0.35, 0.65, min(y, y - d * 0.07), max(y, y - d * 0.07), m(3.0), m(3.5)), veranda[0], snow=True)] + [rot.solid(box(x - 0.007, x + 0.007, y - 0.007, y + 0.007, 0, m(3.0)), veranda[1]) for x in (0.40, 0.50, 0.60)])]
        return S + [track_board(rot, 0.42, 0.58, 0.336, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def pisek_an(rot, snow):
    """Písek, the house of the bus station: two storeys, flat roof, pale yellow with one brick-red bay in the middle, in it the glass entrance and PÍSEK in white letters above, a lower red-brown part at the right (photo Písek, autobusové nádraží po rekonstrukci, May 2026)"""
    Y, B_, H = (244, 224, 150), (178, 82, 60), m(7.4)
    F = ((m(1.2), m(2.8)), (m(4.6), m(6.2)))
    kw = dict(trim=(246, 246, 240), socle=(150, 146, 138), socle_z=m(0.5), **KW)
    S = block(rot, snow, 0.04, 0.80, 0.34, 0.76, H, Y, None, floors=F, xs=[0.10, 0.19, 0.28, 0.60, 0.68, 0.75], w=0.050, nside=3, shape=None, **kw)

    def bay(ctx):
        out = flat(B_, 6)(ctx)
        g = seen(ctx, "S") & (np.abs(ctx.x - 0.44) < 0.070) & (ctx.z < m(3.2))
        out = paint(paint(out, g, (60, 62, 66)), g & (np.mod(ctx.x, 0.035) > 0.007) & (ctx.z < m(3.0)), (120, 144, 156))
        g = seen(ctx, "S") & (np.abs(np.abs(ctx.x - 0.44) - 0.035) < 0.022) & (ctx.z > m(4.6)) & (ctx.z < m(6.2))
        out = paint(out, g, PANE)
        return paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.44) < 0.075) & (np.abs(ctx.z - m(3.9)) < m(0.32)) & (np.mod(ctx.x - 0.365, 0.031) < 0.021), (246, 246, 242))
    S += [rot.solid(box(0.34, 0.54, 0.33, 0.785, 0, H + m(0.7)), mat=bay), rot.solid(box(0.34, 0.54, 0.33, 0.785, H + m(0.7) - 0.1, H + m(0.8)), (150, 146, 140), snow=True), gutter(rot, 0.035, 0.805, 0.335, 0.765, H - 0.3, m(0.35), (206, 200, 184)), flat_roof(rot, 0.035, 0.805, 0.335, 0.765, H - 0.2, (140, 138, 134))]
    S += block(rot, snow, 0.80, 0.97, 0.36, 0.72, m(4.0), (150, 74, 58), None, floors=((m(1.2), m(2.8)),), n=2, w=0.050, nside=2, shape=None, **kw) + [flat_roof(rot, 0.80, 0.97, 0.36, 0.72, m(4.0) - 0.4, (140, 138, 134))]
    return S + apron(rot, 0.5, 0.5, (190, 188, 182), (190, 188, 182))


W_ = (252, 250, 242)
MODELS = {"jhc_pisek_an": pisek_an, "jhc_strakonice_left": strakonice(False), "jhc_strakonice_right": strakonice(True), "jhc_strakonice_roof": strakonice_roof, "jhc_velenice_left": velenice_wing(False), "jhc_velenice_right": velenice_wing(True), "jhc_velenice_middle": velenice_middle,
          "jhc_protivin_left": protivin_end(False), "jhc_protivin_right": protivin_end(True), "jhc_protivin_middle": protivin_middle, "jhc_krumlov": krumlov, "jhc_krumlov_box": krumlov_box,
          "jhc_smid_cream": small_middle((246, 236, 200), W_, tiles((206, 104, 66), dark=0.86), (140, 40, 44)), "jhc_smid_yellow": small_middle((246, 226, 104), W_, tiles((120, 72, 60), dark=0.86), (150, 52, 44)), "jhc_smid_ochre": small_middle((240, 202, 110), (252, 242, 206), tiles((202, 98, 62), dark=0.86), (226, 222, 210)),
          "jhc_villas_yellow": two_villas((238, 212, 140), W_, tiles((132, 76, 62), dark=0.86), (112, 48, 42), ((122, 104, 90), (122, 48, 42))), "jhc_villas_cream": two_villas((244, 234, 204), (250, 246, 230), tiles((142, 80, 62), dark=0.86), (84, 56, 44), ((128, 86, 66), (84, 56, 44)))}

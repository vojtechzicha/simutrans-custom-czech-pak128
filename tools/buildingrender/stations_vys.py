"""Station buildings of the Kraj Vysočina (group StationsVYS) on stationkit.py, after the list of the Vysočina timetable session (stations.md of 28 December 2026) and the Wikimedia Commons
photographs named per model. Frame of stations.py: x along the track, street at large y, platforms at small y."""
from __future__ import annotations

import numpy as np

from stationkit import apron, block, chimney, paint, track_roof
from stations_pak import track_board
from stations_regular import PANE, STREET, TRACK, brick_rows, clipped_roof, planks
from village import flat, m, sheet_metal, tiles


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


MODELS = {
    "vys_attic_rantirov": red_attic((128, 46, 50), (228, 208, 164), _timbered((206, 156, 74), (86, 46, 42)), sheet_metal((120, 110, 104)), brick=True),
    "vys_attic_pocatky": red_attic((124, 38, 42), (230, 206, 158), _timbered((198, 146, 66), (92, 50, 40)), sheet_metal((150, 66, 56)), canopy=(112, 60, 46), sheet=(156, 84, 62)),
    "vys_attic_batelov": red_attic((200, 118, 98), (236, 220, 184), _boards((84, 50, 46)), tiles((74, 76, 82), dark=0.86), brick=True, canopy=(108, 58, 44), sheet=(78, 84, 88)),
    "vys_attic_trest": red_attic((238, 230, 204), (234, 190, 162), _boards((58, 52, 52)), tiles((196, 104, 70), dark=0.86), canopy=(66, 78, 74), sheet=(112, 118, 116)),
    "vys_attic_telc": red_attic((236, 206, 130), (222, 218, 208), _boards((92, 66, 50)), tiles((84, 84, 88), dark=0.86)),
    "vys_attic_pacov": red_attic((228, 146, 78), (246, 244, 240), lambda z0: flat((210, 204, 206), 5), sheet_metal((92, 104, 122))),
}

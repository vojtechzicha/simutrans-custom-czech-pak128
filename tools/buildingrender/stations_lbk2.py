"""The smaller stations of the Liberecký kraj (group StationsLBK) that do not stand on the owner's map yet, and the kinds of house that repeat along its lines. After the list of the Liberecký timetable session (registers/LBK/2026-12-28/stations_rail.md, nos. 21-30, 34-36, 38, 40-42, 44, 45, 47, 48) and the
photographs on Wikimedia Commons named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW
from stationkit import apron, block, chimney, letters, paint, seen, track_roof
from stations import box, gutter, row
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


def rubble(base, joint):
    """walls of squared stone"""
    def f(ctx, out):
        body = (np.abs(ctx.n[:, 2]) < 0.5) & (np.linalg.norm(out - np.array(base, float), axis=1) < 24)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        k = np.floor(ctx.z / m(0.55))
        j = (np.mod(ctx.z, m(0.55)) < 0.36) | (np.mod(u + 0.023 * np.mod(k * 1.7, 2.0), 0.046) < 0.0045)
        shade = 14 * np.mod(np.floor((u + 0.023 * np.mod(k * 1.7, 2.0)) / 0.046) * 0.37 + k * 0.61, 1.0) - 7
        return np.where((body & j)[:, None], np.array(joint, float), np.where(body[:, None], out + shade[:, None], out))
    return f


def then(*fs):
    def f(ctx, out):
        for g in fs:
            out = g(ctx, out)
        return out
    return f


# ----------------------------------------------------------------- Kořenov
K_W, K_L = (206, 198, 176), (222, 196, 134)


def korenov_middle(rot, snow):
    """Kořenov, the station of the cog railway, the middle: two storeys, grey-beige, a flat triangular gable near each end of the roof, a white strip round the doors on the track side (photos Kořenov nádraží (2024); Kořenov, staniční budova (1))"""
    R, y0, y1, H = sheet_metal((130, 130, 128)), 0.36, 0.74, m(7.6)

    def low(ctx, out):
        on = seen(ctx, "N") & (ctx.z < m(3.6)) & (np.linalg.norm(out - np.array(K_W, float), axis=1) < 30) & (ctx.x > 0.14) & (ctx.x < 0.78)
        return paint(out, on, (244, 244, 240))
    S = block(rot, snow, 0.02, 0.98, y0, y1, H, K_W, R, trim=(232, 226, 210), floors=TWO, n=9, w=0.040, nside=3, shape="hip", rise=m(1.7), ridge=0.8, over=0.020, socle=(150, 144, 134), socle_z=m(0.4), doors=((0.36, 0.030, m(2.7)), (0.64, 0.030, m(2.7))), door=(110, 76, 58), extra=then(strips(0.02, 0.98, y0, y1, (222, 214, 194), 0.012, ((m(3.8), 0.5),)), low), **KW)
    for a, b in ((0.08, 0.28), (0.72, 0.92)):
        S += cross_gable(rot, snow, a, b, y0 - 0.010, y1 + 0.010, H, m(1.3), flat(K_W, 4), R, 0.016)
    return S + [chimney(rot, x, 0.55, H + m(1.2), H + m(2.6), (190, 180, 164)) for x in (0.36, 0.50, 0.64)] + [track_board(rot, 0.42, 0.58, y0 - 0.004, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def korenov_wing(rot, snow):
    """Kořenov, the long low ochre-yellow wing under a grey sheet roof, one at either side (the same photographs)"""
    y0, y1, H = 0.38, 0.72, m(3.8)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, K_L, None, trim=(240, 232, 206), floors=((m(1.0), m(2.7)),), n=8, w=0.044, nside=2, shape=None, socle=(150, 144, 134), socle_z=m(0.4), doors=((0.565, 0.028, m(2.6)),), door=(110, 76, 58), **KW)
    return S + end_gables(rot, snow, 0.0, 1.0, y0, y1, H, m(1.5), K_L, sheet_metal((130, 130, 128)), 0.018) + [chimney(rot, x, 0.55, H + m(0.9), H + m(2.4), (178, 112, 88)) for x in (0.28, 0.72)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------------- Harrachov
def harrachov(rot, snow):
    """Harrachov: one storey and a high attic, ochre-orange walls, a very steep grey metal roof, a dark boarded gable, a foot of grey stone (by the list's words; the owner's street pictures of October 2026 were looked at by the timetable session)"""
    W, R, y0, y1, H = (222, 156, 82), sheet_metal((122, 128, 134)), 0.36, 0.70, m(4.0)
    D = planks((86, 62, 50))
    kw = dict(trim=(240, 232, 214), socle=(140, 138, 134), socle_z=m(1.0), **KW)
    S = block(rot, snow, 0.12, 0.88, y0, y1, H, W, None, floors=((m(1.4), m(3.0)),), xs=(0.19, 0.29, 0.71, 0.81), w=0.050, nside=2, shape=None, **kw) + end_gables(rot, snow, 0.12, 0.88, y0, y1, H, m(5.0), D, R, 0.036, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.53) - 0.030) < 0.018) & (np.abs(ctx.z - H - m(1.4)) < m(0.6)), (226, 220, 204)))
    S += block(rot, snow, 0.37, 0.63, y0 - 0.04, y1 + 0.04, H, W, None, floors=((m(1.4), m(3.0)),), n=2, w=0.060, nside=0, shape=None, **kw) + cross_gable(rot, snow, 0.37, 0.63, y0 - 0.04, y1 + 0.04, H, m(4.2), lambda ctx: paint(D(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.abs(ctx.x - 0.5) - 0.026) < 0.018) & (np.abs(ctx.z - H - m(1.3)) < m(0.6)), (226, 220, 204)), R, 0.034)
    return S + [chimney(rot, 0.27, 0.53, H + m(4.0), H + m(6.0), (166, 100, 80)), track_board(rot, 0.42, 0.58, y0 - 0.044, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# -------------------------------------------------------------- Martinice, Hodkovice
def martinice(rot, snow):
    """Martinice v Krkonoších, the museum station: dark red-brown sandstone, a head of three storeys with timber gables, a lower middle and a second gabled part, a long dark veranda, the name in black on white (photo Martinice v Krkonoších - nádraží (stav září 2024))"""
    B_, R, D = (128, 84, 72), tiles((92, 70, 64), dark=0.86), (74, 56, 48)
    st = rubble(B_, (98, 64, 56))
    kw = dict(trim=(160, 118, 98), socle=(116, 104, 96), socle_z=m(0.6), shape=None, extra=st, **KW)
    T = planks((92, 68, 54))
    S = block(rot, snow, 0.28, 0.76, 0.42, 0.72, m(6.4), B_, None, floors=((m(1.1), m(2.8)), (m(4.2), m(5.6))), n=5, w=0.040, nside=0, **kw) + [rot.solid(gable_roof(0.26, 0.78, 0.396, 0.744, m(6.2), m(8.6), 1.6, "x"), mat=season_snow(R, snow, 0.5))]
    S += block(rot, snow, 0.04, 0.30, 0.36, 0.76, m(9.6), B_, None, floors=((m(1.1), m(2.8)), (m(4.2), m(5.8)), (m(7.2), m(8.6))), n=2, w=0.044, nside=3, **kw) + cross_gable(rot, snow, 0.04, 0.30, 0.36, 0.76, m(9.6), m(2.6), T, R, 0.036)
    S += block(rot, snow, 0.74, 0.96, 0.38, 0.75, m(6.8), B_, None, floors=TWO, n=2, w=0.044, nside=3, **kw) + cross_gable(rot, snow, 0.74, 0.96, 0.38, 0.75, m(6.8), m(2.4), T, R, 0.032)
    S += track_roof(rot, 0.27, 0.97, 0.38, m(3.7), depth=0.12, sheet=(84, 72, 68), post=D, n=7, drop=0.9)

    def name(ctx):
        out = np.tile(np.array((240, 240, 236), float), (ctx.z.size, 1))
        return paint(out, (np.abs(ctx.z - m(4.0)) < m(0.16)) & (np.mod(ctx.x, 0.020) < 0.013) & (np.abs(ctx.x - 0.17) < 0.085), (28, 28, 30))
    S += [rot.solid(box(0.07, 0.27, 0.352, 0.360, m(3.6), m(4.4)), mat=name)]
    return S + [chimney(rot, x, 0.57, z, z + m(1.7), (150, 84, 68)) for x, z in ((0.42, m(7.9)), (0.60, m(7.9)), (0.22, m(11.2)))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def hodkovice(rot, snow):
    """Hodkovice nad Mohelkou: two storeys of almost black stone with paler joints, the end gables plastered pale grey with a small round window, a small gable over the track side, a long red-brown timber veranda, at one end the low annex with a red sheet roof and an orange corner (photos Nádraží Hodkovice nad Mohelkou,
    budova, 2013; Hodkovice nad Mohelkou 2017-04 01)"""
    B_, G, R, V = (74, 70, 72), (214, 210, 200), sheet_metal((116, 114, 112)), (150, 66, 58)
    a, b, y0, y1, H = 0.24, 0.97, 0.38, 0.72, m(7.0)

    def f(ctx, out):
        body = np.linalg.norm(out - np.array(B_, float), axis=1) < 24
        end = (np.abs(ctx.n[:, 0]) > 0.7) & body
        return np.where(end[:, None], flat(G, 5)(ctx), rubble(B_, (132, 126, 122))(ctx, out))
    S = block(rot, snow, a, b, y0, y1, H, B_, None, trim=(226, 222, 212), floors=((m(1.1), m(2.8)), (m(4.6), m(6.2))), n=8, w=0.040, nside=2, shape=None, socle=(120, 114, 108), socle_z=m(0.5), extra=f, **KW)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.6), G, R, 0.024, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.hypot((ctx.y - 0.55) * TW, (ctx.z - H - m(0.9)) * ZW) < 2.4), PANE))
    S += cross_gable(rot, snow, 0.52, 0.70, y0 - 0.006, y1 + 0.006, H, m(1.6), lambda ctx: rubble(B_, (132, 126, 122))(ctx, flat(B_, 6)(ctx)), R, 0.018)
    S += track_roof(rot, 0.24, 0.97, y0, m(3.9), depth=0.14, sheet=(164, 58, 54), post=V, n=9, drop=1.2) + [rot.solid(box(0.24, 0.97, y0 - 0.136, y0 - 0.130, m(0.35), m(1.0)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.014) < 0.006)[:, None], np.array(V, float), np.array((108, 92, 88), float)))]
    S += block(rot, snow, 0.03, 0.24, y0 - 0.10, y1 - 0.04, m(3.2), (206, 202, 194), None, trim=(240, 238, 230), floors=((m(1.1), m(2.4)),), n=2, w=0.056, nside=3, shape=None, extra=strips(0.03, 0.24, y0 - 0.10, y1 - 0.04, (214, 116, 62), 0.026), **KW) + [rot.solid(gable_roof(0.012, 0.25, y0 - 0.12, y1 - 0.02, m(3.1), m(4.3), 1.2, "x"), mat=season_snow(sheet_metal((176, 58, 52)), snow, 0.5))]
    return S + [chimney(rot, x, 0.55, H + m(1.9), H + m(3.5), (160, 150, 140)) for x in (0.40, 0.84)] + [track_board(rot, 0.76, 0.92, y0 - 0.146, m(3.3), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------- the line Martinice - Rokytnice
def clipped_veranda(wall, quoin, roof, veranda=True):
    def model(rot, snow):
        """The small house of the line Martinice - Rokytnice: one storey and an attic, a broad half-hipped gable in the middle, corner blocks and strips, a sheet roof, at one end a glazed timber veranda (photo Poniklá-nádraží 0456, 2016; Jablonec nad Jizerou, Hrabačov, Hradsko)"""
        y0, y1, H, R = 0.36, 0.70, m(4.0), sheet_metal(roof)
        kw = dict(trim=quoin, socle=(156, 148, 136), socle_z=m(0.6), shape=None, **KW)
        S = block(rot, snow, 0.16, 0.84, y0 + 0.02, y1 - 0.02, H, wall, None, floors=((m(1.2), m(2.9)),), xs=(0.23, 0.33, 0.67, 0.77), w=0.048, nside=2, extra=strips(0.16, 0.84, y0 + 0.02, y1 - 0.02, quoin, 0.016), **kw)
        S += clipped_roof(_Turned(rot), snow, y0 + 0.02, y1 - 0.02, 0.16, 0.84, H, m(2.8), flat(wall, 4), R, over=0.030, at=0.55, depth=0.08, t=1.4)
        S += block(rot, snow, 0.38, 0.64, y0 - 0.03, y1 + 0.03, m(5.6), wall, None, floors=((m(1.2), m(2.9)), (m(4.1), m(5.3))), n=2, w=0.050, nside=0, extra=strips(0.38, 0.64, y0 - 0.03, y1 + 0.03, quoin, 0.016), **kw) + clipped_roof(rot, snow, 0.38, 0.64, y0 - 0.03, y1 + 0.03, m(5.6), m(2.8), flat(wall, 4), R, over=0.036, at=0.55, depth=0.08, t=1.4)
        if veranda:
            def glass(ctx):
                u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
                w = (np.mod(u, 0.034) > 0.007) & (ctx.z > m(1.2)) & (ctx.z < m(2.9)) & (np.abs(ctx.n[:, 2]) < 0.5)
                return paint(flat((226, 190, 96), 5)(ctx), w, (112, 124, 130))
            S += [rot.solid(box(0.05, 0.36, y0 - 0.08, y0 + 0.02, 0, m(3.2)), mat=glass), rot.solid(box(0.035, 0.375, y0 - 0.10, y0 + 0.03, m(3.2), m(3.6)), (152, 74, 62), snow=True)]
        return S + [chimney(rot, 0.72, 0.53, m(6.0), m(8.0), (172, 96, 76)), track_board(rot, 0.43, 0.59, y0 - 0.034, m(3.2), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def rokytnice(rot, snow):
    """Rokytnice nad Jizerou, the big one of the line: two storeys, beige, two half-hipped gables, an open timber veranda with the name on its edge (photo Rokytnice-nad-Jizerou-nádraží DSC3682, 2019)"""
    W, R, y0, y1, H = (222, 210, 182), sheet_metal((126, 120, 116)), 0.37, 0.72, m(6.6)
    kw = dict(trim=(196, 180, 150), socle=(150, 142, 132), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, 0.12, 0.88, y0, y1, H, W, None, floors=TWO, xs=(0.18, 0.26, 0.42, 0.50, 0.58, 0.82), w=0.042, nside=3, extra=strips(0.12, 0.88, y0, y1, (200, 184, 152), 0.014, ((m(3.8), 0.5),)), **kw)
    S += clipped_roof(_Turned(rot), snow, y0, y1, 0.12, 0.88, H, m(3.0), flat(W, 4), R, over=0.030, at=0.55, depth=0.09, t=1.4)
    S += block(rot, snow, 0.62, 0.80, y0 - 0.024, y1 + 0.024, H + m(0.6), W, None, floors=TWO, n=2, w=0.040, nside=0, **kw) + clipped_roof(rot, snow, 0.62, 0.80, y0 - 0.024, y1 + 0.024, H + m(0.6), m(2.4), flat(W, 4), R, over=0.030, at=0.55, depth=0.08, t=1.4)
    S += track_roof(rot, 0.08, 0.92, y0 - 0.024, m(3.6), depth=0.13, sheet=(138, 130, 124), post=(104, 72, 54), n=8, drop=0.8)
    return S + [chimney(rot, 0.34, 0.55, H + m(2.0), H + m(4.0), (172, 100, 80)), letters(rot, 0.36, 0.62, y0 - 0.156, m(3.0), m(3.6), (238, 238, 232), pitch=0.024)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ---------------------------------------------------------------- Raspenava
def raspenava(rot, snow):
    """Raspenava: two storeys, beige with brick-red corner strips and bands, gables of red-brown boards, long low wings and a long dark veranda (photo Raspenava, železniční stanice (1), 2016)"""
    W, T, B_, R = (226, 212, 176), (150, 72, 60), planks((112, 58, 50)), sheet_metal((104, 104, 104))
    y0, y1, H = 0.40, 0.74, m(7.0)
    S = block(rot, snow, 0.20, 0.72, y0, y1, H, W, None, trim=(238, 230, 208), floors=((m(1.1), m(2.8)), (m(4.6), m(6.1))), n=7, w=0.036, nside=3, shape=None, socle=(146, 138, 128), socle_z=m(0.6), extra=strips(0.20, 0.72, y0, y1, T, 0.014, ((m(3.9), 0.7), (H - m(0.2), 0.7))), **KW) + end_gables(rot, snow, 0.20, 0.72, y0, y1, H, m(2.6), B_, R, 0.032)
    for a, b in ((0.0, 0.20), (0.72, 1.0)):
        S += block(rot, snow, a, b, y0 + 0.02, y1 - 0.02, m(3.6), W, None, trim=(238, 230, 208), floors=((m(1.1), m(2.6)),), n=3 if b == 1.0 else 2, w=0.040, nside=2, shape=None, extra=strips(a, b, y0 + 0.02, y1 - 0.02, T, 0.012), **KW) + [rot.solid(gable_roof(a, b, y0, y1, m(3.5), m(5.0), 1.3, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(a, b, y0 + 0.02, y1 - 0.02, m(3.5), m(4.7), "x"), mat=B_)]
    S += track_roof(rot, 0.10, 1.0, y0, m(3.7), depth=0.14, sheet=(92, 88, 88), post=(78, 62, 56), n=9, drop=0.9)
    return S + [chimney(rot, x, 0.57, H + m(1.8), H + m(3.4), (170, 92, 74)) for x in (0.34, 0.58)] + [track_board(rot, 0.38, 0.54, y0 - 0.146, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------- round red arches (Česká Lípa - Litoměřice)
def arched(xs, floors, w, red, y0=None, y1=None, nside=0):
    """over every window a round head of glass under a brick-red arch"""
    ys = row(nside, y0, y1) if nside else ()

    def f(ctx, out):
        r = w / 2 * TW
        for axis, cs in (("x", xs), ("y", ys)):
            u, face = (ctx.x, np.abs(ctx.n[:, 1]) > 0.7) if axis == "x" else (ctx.y, np.abs(ctx.n[:, 0]) > 0.7)
            for c in cs:
                for _, zt in floors:
                    d = np.hypot((u - c) * TW, (ctx.z - zt) * ZW)
                    up = face & (ctx.z > zt - 0.3)
                    out = paint(out, up & (d < r + 2.6), red)
                    out = paint(out, up & (d < r + 0.7), (246, 246, 240))
                    out = paint(out, up & (d < r), PANE)
        return out
    return f


def _frieze(y, H, red):
    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, s & (ctx.z > H - m(0.45)) & (np.abs(np.mod(u, 0.030) - 0.015) > 0.006), red)
    return f


AR = (178, 84, 62)


def arches_block(rot, snow, a, b, y0, y1, H, wall, strip, roof, xs, low=None, gable_rise=m(2.2), nside=2):
    """one storeyed block of the kind, a gable to the track and to the street"""
    fl = ((m(1.2), m(2.5)), (m(4.6), m(5.7)))
    q = [strips(a, b, y0, y1, strip, 0.018, ((m(3.8), 0.8),)), _frieze(y0, H, AR), arched(xs, fl, 0.044, AR, y0, y1, nside)]

    def tint(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.7)) & (np.linalg.norm(out - np.array(wall, float), axis=1) < 26), low) if low else out
    S = block(rot, snow, a, b, y0, y1, H, wall, None, trim=(246, 246, 240), floors=fl, xs=xs, w=0.044, nside=nside, shape=None, socle=(164, 156, 144), socle_z=m(0.5), extra=then(tint, *q), **KW)

    def tri(ctx):
        out = flat(wall, 4)(ctx)
        c = (a + b) / 2
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.hypot((ctx.x - c) * TW, (ctx.z - H - m(0.7)) * ZW) < 1.8), AR)
    return S, tri


def yellow_arches(wall, strip, roof):
    def model(rot, snow):
        """The kind of the line Česká Lípa - Litoměřice: two storeys, a middle under its own gable to the track, round brick-red arches over every window, strips at the corners, a frieze under the red-brown roof (photos Blíževedly (Bleiswedel) - nádraží (stav duben 2024) (1); Stvolínky (Drum) - nádraží (stav duben
        2024) (1))"""
        y0, y1, H, R = 0.35, 0.71, m(6.9), tiles(roof, dark=0.86)
        S, _ = arches_block(rot, snow, 0.17, 0.83, y0, y1, H, wall, strip, roof, (0.27, 0.73))
        S += end_gables(rot, snow, 0.17, 0.83, y0, y1, H, m(2.2), wall, R, 0.030)
        T, tri = arches_block(rot, snow, 0.36, 0.64, y0 - 0.026, y1 + 0.026, H + m(0.3), wall, strip, roof, (0.445, 0.555), nside=0)
        S += T + cross_gable(rot, snow, 0.36, 0.64, y0 - 0.026, y1 + 0.026, H + m(0.3), m(2.2), tri, R, 0.028)
        return S + [chimney(rot, 0.27, 0.53, H + m(1.6), H + m(3.2), (172, 96, 76)), track_board(rot, 0.42, 0.58, y0 - 0.030, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def zahradky(rot, snow):
    """Zahrádky u České Lípy, the long one of the kind: two gabled blocks, orange-yellow above, cream below, between them a lower middle with an open turquoise timber veranda, red roofs (photo Zahrádky u České Lípy, 2022)"""
    W, L_, T, R, V = (228, 164, 82), (240, 230, 198), (244, 220, 166), (184, 72, 58), (74, 160, 152)
    y0, y1, H = 0.36, 0.74, m(7.0)
    S = block(rot, snow, 0.30, 0.70, y0 + 0.05, y1 - 0.05, m(5.6), W, tiles(R, dark=0.86), trim=(246, 246, 240), floors=((m(1.1), m(2.8)), (m(4.0), m(5.0))), n=4, w=0.042, nside=0, shape="x", rise=m(2.0), over=0.0, **KW)
    for a, b in ((0.04, 0.32), (0.68, 0.96)):
        c = (a + b) / 2
        T_, tri = arches_block(rot, snow, a, b, y0, y1, H, W, T, R, (c - 0.055, c + 0.055), low=L_, nside=3)
        S += T_ + cross_gable(rot, snow, a, b, y0, y1, H, m(2.6), tri, tiles(R, dark=0.86), 0.030)
    S += track_roof(rot, 0.32, 0.68, y0 + 0.05, m(3.7), depth=0.14, sheet=(176, 78, 64), post=V, n=6, drop=0.8) + [rot.solid(box(0.32, 0.68, y0 - 0.088, y0 - 0.080, z0, z1), V) for z0, z1 in ((m(0.35), m(0.9)), (m(2.8), m(3.2)))]
    return S + [chimney(rot, x, 0.55, m(7.0), m(8.8), (172, 96, 76)) for x in (0.42, 0.58)] + [track_board(rot, 0.42, 0.58, y0 - 0.094, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------- white with a timber veranda
def timber_veranda(two, roof, ver, glazed):
    def model(rot, snow):
        """White houses with a big timber veranda: Smržovka dolní nádraží, two storeys, red roof, red-brown veranda with the name; Stráž nad Nisou, one storey, grey roof, light brown veranda glazed at its end (photo Stráž nad Nisou, nádraží, 2012; the colours by the list's words)"""
        W, R, y0, y1 = (242, 242, 236), tiles(roof, dark=0.86), 0.38, 0.72
        H = m(6.8) if two else m(3.8)
        S = block(rot, snow, 0.18, 0.80, y0, y1, H, W, None, trim=(214, 210, 200), floors=TWO if two else ((m(1.1), m(2.7)),), n=5, w=0.046, nside=3, shape=None, socle=(150, 144, 136), socle_z=m(0.6), **KW) + end_gables(rot, snow, 0.18, 0.80, y0, y1, H, m(2.9), W, R, 0.032, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.55) - 0.026) < 0.016) & (np.abs(ctx.z - H - m(0.9)) < m(0.45)), PANE))
        S += track_roof(rot, 0.12, 0.86, y0, m(3.8), depth=0.16, sheet=tuple(int(v * 0.92) for v in roof), post=ver, n=7, drop=1.0) + [rot.solid(box(0.12, 0.86, y0 - 0.158, y0 - 0.150, m(2.7), m(3.2)), ver), rot.solid(box(0.12, 0.86, y0 - 0.156, y0 - 0.150, m(0.3), m(1.0)), mat=planks(ver, 0.014))]
        if glazed:
            S += [rot.solid(box(0.12, 0.30, y0 - 0.152, y0, 0, m(3.1)), mat=lambda ctx: paint(flat(ver, 5)(ctx), (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y), 0.036) > 0.007) & (ctx.z > m(1.1)) & (ctx.z < m(2.7)), (116, 128, 134)))]
        return S + [chimney(rot, 0.60, 0.55, H + m(2.0), H + m(4.0), (172, 96, 76)), track_board(rot, 0.42, 0.60, y0 - 0.164, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


# --------------------------------------------------------------------- Svor
def svor(rot, snow):
    """Svor: three storeys, rusty orange-red with pale bands, the two ends higher under tent-shaped roofs of rusty pale sheet, the name in dark letters on a white field, brown shutters below (photos Svor budova; Svor, nádraží (1), 2022)"""
    W, T, y0, y1 = (196, 108, 72), (226, 190, 158), 0.36, 0.74

    def rust(ctx):
        out = sheet_metal((186, 176, 164))(ctx)
        u = ctx.x * 1.0 + ctx.y * 0.83                     # streaks that run down the sheets, thinner towards the top
        k = np.clip(np.sin(u * 131) * 0.5 + np.sin(u * 47 + 1.3) * 0.5 + 0.25 - 0.05 * (ctx.z - m(9.6)), 0, 1)
        return out + (np.array((178, 112, 82), float) - out) * (0.75 * k)[:, None]
    fl = ((m(1.2), m(2.8)), (m(4.3), m(5.8)), (m(7.3), m(8.7)))

    def shut(ctx, out):
        on = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.0)) & (np.abs(out - np.array(PANE, float)).max(axis=1) < 3)
        return paint(out, on, (112, 62, 46))
    kw = dict(trim=T, socle=(152, 142, 130), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.24, 0.76, y0 + 0.02, y1 - 0.02, m(9.2), W, rust, floors=fl, n=6, w=0.038, nside=0, shape="x", rise=m(2.4), over=0.0, extra=then(strips(0.24, 0.76, y0 + 0.02, y1 - 0.02, T, 0.0, ((m(3.7), 0.8), (m(6.7), 0.5))), shut), **kw)
    for a, b in ((0.05, 0.33), (0.67, 0.95)):
        S += block(rot, snow, a, b, y0 - 0.01, y1 + 0.01, m(9.6), W, rust, floors=fl, n=2, w=0.044, nside=3, shape="hip", rise=m(3.8), ridge=0.16, over=0.030, extra=then(strips(a, b, y0 - 0.01, y1 + 0.01, T, 0.0, ((m(3.7), 0.8), (m(6.7), 0.5))), shut), **kw)

    def name(ctx):
        out = np.tile(np.array((236, 230, 216), float), (ctx.z.size, 1))
        return paint(out, (np.abs(ctx.z - m(6.5)) < m(0.26)) & (np.mod(ctx.x - 0.42, 0.042) < 0.022) & (np.abs(ctx.x - 0.5) < 0.078), (62, 50, 46))
    S += [rot.solid(box(0.41, 0.59, y, y + 0.006, m(6.1), m(6.9)), mat=name) for y in (y0 + 0.014, y1 - 0.020)]
    return S + [chimney(rot, x, 0.55, m(11.0), m(13.2), (196, 170, 140)) for x in (0.42, 0.58)] + [track_board(rot, 0.72, 0.90, y0 - 0.014, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------------ Skalice
def skalice(rot, snow):
    """Skalice u České Lípy: the ground floor of grey plaster, the upper floor and the gable of ochre-yellow boards with dark brown laths between them, a broad gable in the middle, a grey roof, at one side a long open lean-to on brown posts (photo Skalice N1, 2012)"""
    G, Y, D, R = (178, 172, 160), (214, 184, 112), (92, 58, 44), sheet_metal((112, 110, 108))
    y0, y1, H, K = 0.37, 0.71, m(6.6), m(3.5)

    def lath(ctx, out=None):
        b_ = flat(Y, 5)(ctx) if out is None else np.where((np.linalg.norm(out - np.array(G, float), axis=1) < 26)[:, None], flat(Y, 5)(ctx), out)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        near = np.linalg.norm(b_ - np.array(Y, float), axis=1) < 26
        return paint(b_, near & (np.mod(u, 0.020) < 0.0055), D)

    def f(ctx, out):
        up = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > K)
        out = np.where(up[:, None], lath(ctx, out), out)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - K) < 0.7), D)
    kw = dict(trim=(238, 234, 220), socle=(150, 144, 134), socle_z=m(0.5), shape=None, extra=f, **KW)
    S = block(rot, snow, 0.14, 0.86, y0, y1, H, G, None, floors=((m(1.1), m(2.7)), (m(4.3), m(5.8))), xs=(0.20, 0.29, 0.71, 0.80), w=0.044, nside=3, **kw) + end_gables(rot, snow, 0.14, 0.86, y0, y1, H, m(2.6), lath, R, 0.030)
    S += block(rot, snow, 0.36, 0.64, y0 - 0.035, y1 + 0.035, H, G, None, floors=((m(1.1), m(2.7)), (m(4.3), m(5.8))), n=2, w=0.050, nside=0, **kw) + cross_gable(rot, snow, 0.36, 0.64, y0 - 0.035, y1 + 0.035, H, m(2.9), lath, R, 0.034)
    S += track_roof(rot, 0.02, 0.36, y0, m(3.4), depth=0.13, sheet=(112, 110, 108), post=D, n=4, drop=0.8)
    return S + [chimney(rot, 0.26, 0.54, H + m(1.8), H + m(3.8), (176, 104, 80)), track_board(rot, 0.41, 0.59, y0 - 0.039, m(6.5), m(7.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------- Jilemnice, Josefův Důl
def jilemnice(rot, snow):
    """Jilemnice: a small yellow house with a broad gable near one end, red sheet roofs, at the other end an open waiting corner under a flat roof (photo Jilemnice, train station, 2026)"""
    W, R, y0, y1, H = (236, 206, 116), sheet_metal((172, 62, 54)), 0.37, 0.70, m(3.9)
    kw = dict(trim=(248, 244, 226), socle=(160, 150, 136), socle_z=m(0.5), shape=None, **KW)
    S = block(rot, snow, 0.26, 0.86, y0 + 0.02, y1 - 0.02, H, W, None, floors=((m(1.1), m(2.7)),), xs=(0.33, 0.43, 0.80), w=0.048, nside=2, **kw) + end_gables(rot, snow, 0.26, 0.86, y0 + 0.02, y1 - 0.02, H, m(2.9), W, R, 0.034)
    S += block(rot, snow, 0.50, 0.76, y0 - 0.03, y1 + 0.03, m(5.2), W, None, floors=((m(1.1), m(2.7)), (m(4.0), m(5.0))), n=2, w=0.052, nside=0, **kw) + cross_gable(rot, snow, 0.50, 0.76, y0 - 0.03, y1 + 0.03, m(5.2), m(2.6), flat(W, 4), R, 0.036)
    S += [rot.solid(box(0.08, 0.26, y1 - 0.10, y1 - 0.06, 0, m(2.9)), W), rot.solid(box(0.08, 0.10, y0 + 0.04, y1 - 0.06, 0, m(2.9)), W), rot.solid(box(0.05, 0.27, y0 - 0.01, y1 - 0.03, m(2.9), m(3.35)), (148, 144, 138), snow=True), post(rot, 0.10, y0 + 0.015, m(2.9), (120, 76, 58))]
    return S + [chimney(rot, x, 0.535, H + m(1.8), H + m(3.8), (168, 92, 74)) for x in (0.36, 0.46)] + [track_board(rot, 0.55, 0.71, y0 - 0.034, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def josefuv_dul(rot, snow):
    """Josefův Důl: a low white house of two gabled parts under rusty red sheet roofs, at the corner a glazed porch of black boards that carries the name (photo Josefův Důl (okres Jablonec nad Nisou), nádražní budova, 2016)"""
    W, R, D = (238, 236, 228), sheet_metal((178, 74, 58)), (52, 48, 46)
    y0, y1, H = 0.38, 0.72, m(3.9)
    kw = dict(trim=(180, 172, 160), socle=(150, 142, 130), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, 0.14, 0.86, y0 + 0.03, y1 - 0.03, H, W, None, floors=((m(1.1), m(2.7)),), n=6, w=0.044, nside=2, **kw) + end_gables(rot, snow, 0.14, 0.86, y0 + 0.03, y1 - 0.03, H, m(2.6), W, R, 0.026)
    S += block(rot, snow, 0.14, 0.40, y0 - 0.03, y1 + 0.03, H, W, None, floors=((m(1.1), m(2.7)),), n=2, w=0.050, nside=3, **kw) + cross_gable(rot, snow, 0.14, 0.40, y0 - 0.03, y1 + 0.03, H, m(3.0), flat(W, 4), R, 0.028)

    def porch(ctx):
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(u, 0.046) > 0.010) & (ctx.z > m(1.1)) & (ctx.z < m(2.4))
        return paint(planks(D, 0.012)(ctx), g, (118, 130, 134))
    S += [rot.solid(box(0.70, 0.93, y0 - 0.10, y0 + 0.06, 0, m(3.1)), mat=porch), rot.solid(box(0.685, 0.945, y0 - 0.115, y0 + 0.07, m(3.1), m(3.4)), (150, 70, 58), snow=True), letters(rot, 0.73, 0.90, y0 - 0.112, m(2.5), m(3.0), (238, 238, 232), pitch=0.022)]
    return S + [chimney(rot, 0.58, 0.55, H + m(1.7), H + m(3.4), (176, 104, 82))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------- two-storey houses with a gable to the track
def strip_house(wall, strip, roof, gable, porch=None, arch=False, socle=(152, 146, 138)):
    def model(rot, snow):
        """Two storeys, strips and frames in a second colour, the broad gable of dark boards at the end, sometimes a small glazed porch: Višňová and Černousy white with brick red, Mníšek u Liberce orange-yellow with a dark red porch (photos Višňová (Liberec District), železniční stanice, staniční budova (1), 2025; RD 240608
        stanice Mníšek u Liberce)"""
        R, y0, y1, H, a, b = sheet_metal(roof), 0.36, 0.73, m(7.2), 0.18, 0.82
        f = strips(a, b, y0, y1, strip, 0.018, ((m(3.8), 0.9), (H - m(0.25), 0.8)))

        def heads(ctx, out):
            if not arch:
                return out
            on = (np.abs(ctx.n[:, 2]) < 0.5) & np.any([(np.abs(np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, 9) - c) < 0.034) & (np.abs(ctx.z - z - m(0.35)) < m(0.22)) for c in row(4, a, b) for z in (m(2.8), m(6.1))], axis=0)
            return paint(out, on, strip)
        S = block(rot, snow, a, b, y0, y1, H, wall, None, trim=(224, 204, 170), floors=TWO, n=4, w=0.050, nside=3, shape=None, socle=socle, socle_z=m(0.7), extra=then(f, heads), **KW)
        S += end_gables(rot, snow, a, b, y0, y1, H, m(3.0), planks(gable), R, 0.044, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.545) - 0.030) < 0.014) & (np.abs(ctx.z - H - m(0.9)) < m(0.45)), (220, 216, 204)))
        if porch:
            x0, x1 = porch[1]

            def p_(ctx):
                u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
                return paint(flat(porch[0], 5)(ctx), (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(u, 0.040) > 0.009) & (ctx.z > m(1.1)) & (ctx.z < m(2.6)), (120, 132, 136))
            S += [rot.solid(box(x0, x1, y0 - 0.09, y0, 0, m(3.0)), mat=p_), rot.solid(box(x0 - 0.014, x1 + 0.014, y0 - 0.105, y0, m(3.0), m(3.35)), tuple(int(v * 0.8) for v in roof), snow=True)]
        return S + [chimney(rot, x, 0.545, H + m(2.1), H + m(3.9), (182, 108, 84)) for x in (0.36, 0.64)] + [track_board(rot, 0.52, 0.70, y0 - 0.004, m(3.3), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def nove_mesto(rot, snow):
    """Nové Město pod Smrkem since the repair: pale grey-white with dark grey strips, a dark blue-grey roof, two storeys, the middle under a gable (photo NoveMesto-Bahnhof-1, 2017, for the shape; the colours by the list's words, April 2026)"""
    W, T, R = (232, 232, 226), (92, 96, 102), sheet_metal((78, 88, 102))
    y0, y1, H = 0.37, 0.72, m(7.0)
    kw = dict(trim=T, floors=TWO, shape=None, socle=(120, 122, 124), socle_z=m(0.7), **KW)
    S = block(rot, snow, 0.12, 0.88, y0, y1, H, W, None, xs=(0.19, 0.28, 0.72, 0.81), w=0.044, nside=3, extra=strips(0.12, 0.88, y0, y1, T, 0.014, ((m(3.8), 0.6),)), **kw) + end_gables(rot, snow, 0.12, 0.88, y0, y1, H, m(2.8), W, R, 0.030)
    S += block(rot, snow, 0.36, 0.64, y0 - 0.03, y1 + 0.03, H, W, None, n=2, w=0.048, nside=0, extra=strips(0.36, 0.64, y0 - 0.03, y1 + 0.03, T, 0.014, ((m(3.8), 0.6),)), **kw) + cross_gable(rot, snow, 0.36, 0.64, y0 - 0.03, y1 + 0.03, H, m(2.9), lambda ctx: paint(flat(W, 4)(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.abs(ctx.x - 0.5) - 0.024) < 0.014) & (np.abs(ctx.z - H - m(0.9)) < m(0.45)), PANE), R, 0.030)
    return S + [chimney(rot, x, 0.545, H + m(2.0), H + m(3.7), (150, 146, 140)) for x in (0.28, 0.72)] + [track_board(rot, 0.41, 0.59, y0 - 0.034, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sychrov(rot, snow):
    """Sychrov: bright blue with white corner strips and frames, one tall narrow part with its gable to the track, beside it a lower part with a small flat porch, red-brown roofs (photo Nádraží Sychrov, budova, 2013, for the shape: it was grey then; the blue by the list's words, October 2026)"""
    B_, T, R = (72, 134, 200), (246, 246, 242), tiles((142, 72, 60), dark=0.86)
    y0, y1, H = 0.36, 0.74, m(8.4)
    kw = dict(trim=T, socle=(164, 158, 150), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.20, 0.52, y0, y1, H, B_, None, floors=((m(1.1), m(2.8)), (m(4.4), m(6.0))), n=2, w=0.052, nside=3, shape=None, extra=strips(0.20, 0.52, y0, y1, T, 0.016), **kw) + cross_gable(rot, snow, 0.20, 0.52, y0, y1, H, m(3.2), lambda ctx: paint(flat(B_, 4)(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.abs(ctx.x - 0.36) - 0.028) < 0.018) & (np.abs(ctx.z - H - m(0.7)) < m(0.6)), PANE), R, 0.036)
    S += block(rot, snow, 0.52, 0.84, y0 + 0.05, y1 - 0.03, m(4.4), B_, None, floors=((m(1.1), m(2.8)),), n=3, w=0.050, nside=2, shape=None, extra=strips(0.52, 0.84, y0 + 0.05, y1 - 0.03, T, 0.014), **kw) + [rot.solid(gable_roof(0.50, 0.87, y0 + 0.02, y1, m(4.3), m(6.4), 1.4, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(0.52, 0.84, y0 + 0.05, y1 - 0.03, m(4.3), m(6.0), "x"), mat=flat(B_, 4))]
    S += track_roof(rot, 0.54, 0.90, y0 + 0.05, m(3.3), depth=0.11, sheet=(150, 82, 68), post=T, n=4, drop=0.6)
    return S + [chimney(rot, 0.36, 0.60, H + m(2.2), H + m(4.0), (120, 104, 96)), track_board(rot, 0.27, 0.45, y0 - 0.004, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------ Liberec, island building
def liberec_island(rot, snow):
    """Liberec, the building between the platforms: long and low, cream plaster with big round-arched windows and doors in dark frames, a foot of stone, a flat roof (photo Liberec III-Jeřáb - ostrovní budova libereckého železničního nádraží (stav září 2025) (1))"""
    W, y0, y1, H = (232, 224, 200), 0.30, 0.70, m(4.6)
    xs = tuple((i + 0.5) / 7 for i in range(7))
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, W, None, trim=(110, 88, 74), floors=((m(0.9), m(2.7)),), xs=xs, w=0.066, nside=2, shape=None, socle=(150, 144, 136), socle_z=m(0.7), extra=then(arched(xs, ((0, m(2.7)),), 0.066, (206, 194, 164), y0, y1, 2), strips(0.0, 1.0, y0, y1, (214, 202, 172), 0.0, ((H - m(0.4), 0.8),))), **KW)
    return S + [gutter(rot, 0.0, 1.0, y0 - 0.012, y1 + 0.012, H - 0.2, m(0.35), (150, 146, 138)), flat_roof(rot, 0.0, 1.0, y0 - 0.012, y1 + 0.012, H + m(0.35) - 0.6, (138, 134, 128))] + apron(rot, 0.5, 0.5, TRACK, TRACK)


def liberec_island_middle(rot, snow):
    """Liberec, the higher middle of the island building: a red-brown hipped roof and two flat gables (the same photograph; Liberec - nádraží - zadní (čtvrté a páté) nástupiště (stav květen 2026) (1))"""
    W, R, y0, y1, H = (232, 224, 200), tiles((134, 78, 64), dark=0.86), 0.28, 0.72, m(5.8)
    xs = tuple((i + 0.5) / 7 for i in range(7))
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, W, R, trim=(110, 88, 74), floors=((m(0.9), m(2.9)),), xs=xs, w=0.070, nside=2, shape="hip", rise=m(2.6), ridge=0.7, over=0.018, socle=(150, 144, 136), socle_z=m(0.7), extra=then(arched(xs, ((0, m(2.9)),), 0.070, (206, 194, 164), y0, y1, 2), strips(0.0, 1.0, y0, y1, (214, 202, 172), 0.014, ((H - m(0.5), 0.8),))), **KW)
    for a, b in ((0.14, 0.36), (0.64, 0.86)):
        S += cross_gable(rot, snow, a, b, y0 - 0.008, y1 + 0.008, H, m(1.5), flat(W, 4), R, 0.018)
    return S + [chimney(rot, x, 0.5, H + m(1.8), H + m(3.4), (172, 100, 80)) for x in (0.42, 0.58)] + apron(rot, 0.5, 0.5, TRACK, TRACK)


# --------------------------------------------------- Jesenný, Desná, Rychnov
def jesenny(rot, snow):
    """Jesenný: yellow, two storeys, four windows with red-brown shutters above and stone frames below, a big brown shingle roof cut off at the ends with a flat gable in its middle (photo Jesenný (žel. zast. - 1), 2018)"""
    W, SH, R, y0, y1, H = (230, 204, 116), (142, 58, 50), tiles((112, 76, 68), dark=0.86), 0.36, 0.70, m(6.6)
    xs = (0.27, 0.42, 0.58, 0.73)

    def f(ctx, out):
        s = np.abs(ctx.n[:, 1]) > 0.7
        for c in xs:
            out = paint(out, s & (np.abs(np.abs(ctx.x - c) - 0.036) < 0.011) & (ctx.z > m(4.4)) & (ctx.z < m(5.9)), SH)
            out = paint(out, s & (np.abs(np.abs(ctx.x - c) - 0.030) < 0.007) & (ctx.z > m(0.9)) & (ctx.z < m(2.9)), (160, 152, 140))
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(3.9)) < 0.5), (210, 180, 92))
    S = block(rot, snow, 0.18, 0.82, y0, y1, H, W, None, trim=(236, 230, 214), floors=((m(1.0), m(2.8)), (m(4.5), m(5.8))), xs=xs, w=0.046, nside=2, shape=None, socle=(150, 144, 138), socle_z=m(0.9), extra=f, **KW)
    S += clipped_roof(_Turned(rot), snow, y0, y1, 0.18, 0.82, H, m(3.9), flat(W, 4), R, over=0.044, at=0.36, depth=0.10, t=1.5)
    S += [rot.solid(gable_prism(0.36, 0.64, y0 - 0.026, y1 + 0.026, H + m(0.4), H + m(2.0), "y"), mat=lambda ctx: paint(flat(W, 4)(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.5) < 0.044) & (np.mod(ctx.x - 0.456, 0.029) > 0.005) & (ctx.z > H + m(0.6)) & (ctx.z < H + m(1.3)), PANE)), rot.solid(gable_roof(0.325, 0.675, y0 - 0.044, y1 + 0.044, H + m(0.25), H + m(2.5), 1.4, "y"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, 0.66, 0.53, H + m(2.6), H + m(4.6), (150, 90, 74)), track_board(rot, 0.41, 0.59, y0 - 0.004, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def desna(rot, snow):
    """Desná, on the cog railway: a block of two storeys and seven windows, pale lemon yellow below, beige-apricot above, a nearly flat roof, along the front a red-brown canopy on brown iron posts with the name on its edge (photo Desná (IMG 20220722 183357))"""
    U, L_, y0, y1, H = (234, 200, 156), (238, 218, 140), 0.40, 0.74, m(7.2)

    def f(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.7)) & (np.linalg.norm(out - np.array(U, float), axis=1) < 26), L_)
    S = block(rot, snow, 0.08, 0.92, y0, y1, H, U, None, trim=(170, 104, 72), floors=((m(1.1), m(2.7)), (m(4.6), m(6.2))), n=7, w=0.044, nside=3, shape=None, socle=(160, 152, 140), socle_z=m(0.4), extra=f, **KW)
    S += [rot.solid(gable_roof(0.055, 0.945, y0 - 0.035, y1 + 0.035, H, H + m(1.0), 1.2, "x"), mat=season_snow(sheet_metal((122, 92, 84)), snow, 0.5)), rot.solid(gable_prism(0.08, 0.92, y0, y1, H - 0.2, H + m(0.7), "x"), mat=flat(U, 4))]
    S += track_roof(rot, 0.02, 0.98, y0, m(3.9), depth=0.16, sheet=(168, 84, 66), post=(104, 62, 52), n=6, drop=0.8) + [rot.solid(box(0.42, 0.58, y0 - 0.172, y0 - 0.164, m(3.1), m(3.8)), (70, 52, 48)), letters(rot, 0.43, 0.57, y0 - 0.175, m(3.2), m(3.7), (240, 238, 230), pitch=0.026)]
    return S + [chimney(rot, x, 0.57, H + m(0.5), H + m(2.0), (178, 104, 82)) for x in (0.26, 0.50, 0.74)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def rychnov(rot, snow):
    """Rychnov u Jablonce nad Nisou: ochre, the upper floor partly of light boards, a gable at both ends, a veranda on dark red posts (photo Nádraží Rychnov u Jablonce nad Nisou, 2013, for the shape; the colours by the list's words, November 2026)"""
    W, B_, R, y0, y1 = (224, 182, 106), planks((226, 208, 164)), tiles((104, 78, 72), dark=0.86), 0.39, 0.74
    kw = dict(trim=(244, 238, 220), socle=(160, 150, 138), socle_z=m(0.5), **KW)
    S = block(rot, snow, 0.24, 0.72, y0 + 0.03, y1 - 0.03, m(6.4), W, None, floors=((m(1.1), m(2.7)), (m(4.2), m(5.6))), n=5, w=0.042, nside=0, shape=None, extra=lambda ctx, out: np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(3.7)) & (np.linalg.norm(out - np.array(W, float), axis=1) < 26))[:, None], B_(ctx), out), **kw) + [rot.solid(gable_roof(0.22, 0.74, y0, y1, m(6.2), m(8.4), 1.5, "x"), mat=season_snow(R, snow, 0.5))]
    for a, b, h in ((0.03, 0.34, m(7.6)), (0.70, 0.96, m(6.6))):
        S += block(rot, snow, a, b, y0 - 0.01, y1 + 0.01, h, W, None, floors=((m(1.1), m(2.7)), (m(4.4), m(5.8))), n=2, w=0.050, nside=3, shape=None, **kw) + cross_gable(rot, snow, a, b, y0 - 0.01, y1 + 0.01, h, m(2.8), flat(W, 4), R, 0.030)
    S += track_roof(rot, 0.34, 0.98, y0 - 0.01, m(3.6), depth=0.13, sheet=(112, 92, 86), post=(126, 44, 46), n=8, drop=0.8)
    return S + [chimney(rot, 0.18, 0.57, m(10.0), m(11.6), (176, 104, 82)), track_board(rot, 0.10, 0.27, y0 - 0.014, m(3.3), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------------- halt hut
def rising_hut(wall, roof, edge):
    def model(rot, snow):
        """The halt hut whose one-sided roof rises steeply to the track and reaches far over the platform, a doorway and an open window (Syřenov, Oldřichov v Hájích, Hajniště, Sedlejovice; photo Train station, Sedlejovice, Sychrov 02, 2014, from afar, the rest by the list's words)"""
        x0, x1, y0, y1 = 0.30, 0.70, 0.36, 0.58

        def top(y):
            return m(4.3) - m(2.0) * np.clip((y - (y0 - 0.14)) / (y1 + 0.03 - y0 + 0.14), 0, 1)

        def body(p):
            return np.maximum(np.maximum(np.maximum(x0 * TW - p[0], p[0] - x1 * TW), np.maximum(y0 * TW - p[1], p[1] - y1 * TW)), np.maximum(-p[2] / ZW, p[2] / ZW - top(p[1] / TW) + 0.4) * ZW * 0.8)

        def slab(p):
            z = top(p[1] / TW)
            return np.maximum(np.maximum(np.maximum((x0 - 0.035) * TW - p[0], p[0] - (x1 + 0.035) * TW), np.maximum((y0 - 0.14) * TW - p[1], p[1] - (y1 + 0.03) * TW)), np.maximum(z - m(0.12) - p[2] / ZW, p[2] / ZW - z - m(0.18)) * ZW * 0.8)

        def w(ctx):
            out = flat(wall, 5)(ctx)
            n = seen(ctx, "N")
            out = paint(out, n & (np.abs(ctx.x - 0.60) < 0.045) & (ctx.z < m(2.3)), (58, 52, 48))
            out = paint(out, n & (np.abs(ctx.x - 0.42) < 0.070) & (ctx.z > m(1.1)) & (ctx.z < m(2.2)), (72, 66, 60))
            return np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.35)))[:, None], np.array((150, 144, 134), float), out)
        r = lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat(roof, 7)(ctx), np.array(edge, float))
        return [rot.solid(body, mat=w), rot.solid(slab, mat=r, snow=True)] + [rot.solid(box(x - 0.006, x + 0.006, y0 - 0.125, y0 - 0.113, 0, top(y0 - 0.12) - 0.3), edge) for x in (0.31, 0.69)] + [track_board(rot, 0.40, 0.60, y0 - 0.142, m(3.55), m(4.2))] + apron(rot, 0.5, 0.42, (150, 152, 120), TRACK)
    return model


# ------------------------------------------------------------ bus stations
def jilemnice_hall(rot, snow):
    """Jilemnice, the hall of the bus station: long, low, yellow-beige with a flat dark roof and a higher glazed middle with the town's name (photos Jilemnice Autobusove nadrazi, 2025; Jilemnice Ke Stadionu, 2019)"""
    W, y0, y1, H = (222, 200, 150), 0.34, 0.70, m(3.4)
    D = (98, 86, 80)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, W, None, trim=(240, 234, 216), floors=((m(1.1), m(2.5)),), xs=(0.07, 0.17, 0.27, 0.73, 0.83, 0.93), w=0.070, nside=2, shape=None, socle=(160, 150, 136), socle_z=m(0.5), **KW)
    S += [rot.solid(box(-0.01, 1.01, y0 - 0.05, y1 + 0.05, H, H + m(0.45)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((124, 118, 114), 6)(ctx), np.array(D, float)), snow=True)]

    def mid(ctx):
        out = flat((232, 218, 180), 4)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.5) < 0.13) & (ctx.z < m(4.0)) & (np.mod(ctx.x - 0.37, 0.052) > 0.008)
        return paint(out, g, PANE)
    S += [rot.solid(box(0.35, 0.65, y0 - 0.02, y1 + 0.02, 0, m(5.2)), mat=mid), rot.solid(box(0.335, 0.665, y0 - 0.04, y1 + 0.04, m(5.2), m(5.5)), (206, 200, 186), snow=True)]
    for y, d in ((y1 + 0.022, 1), (y0 - 0.022, -1)):
        S.append(letters(rot, 0.40, 0.60, y + d * 0.004, m(4.2), m(4.95), (40, 110, 84), pitch=0.022))
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


def jablonec_house(rot, snow):
    """Jablonec nad Nisou, the cream house at the edge of the old bus station: three floors, flat roof, one end rounded, a small porch and the departure display over it (photo AN Jablonec nad Nisou, budova, 2013)"""
    W, y0, y1, H, x0, x1, r = (224, 200, 160), 0.32, 0.72, m(9.4), 0.06, 0.94, 0.17

    def plan(p, g=0.0):
        x, y = p[0] / TW, p[1] / TW
        qx, qy = np.maximum(x0 + r - x, 0), np.maximum(y - (y1 - r), 0)
        d = np.maximum(np.maximum(x0 - x, x - x1), np.maximum(y0 - y, y - y1))
        return (np.where((x < x0 + r) & (y > y1 - r), np.hypot(qx, qy) - r, d) - g) * TW

    def w(ctx):
        out = flat(W, 4)(ctx)
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.45, ctx.x, ctx.y)
        for z0, z1 in ((m(0.9), m(1.9)), (m(3.4), m(5.2)), (m(6.4), m(8.2))):
            g = s & (ctx.z > z0) & (ctx.z < z1) & (np.abs(np.mod(u - 0.04, 0.095) - 0.0475) < 0.026)
            out = paint(paint(out, g, (246, 246, 240)), g & (np.abs(np.mod(u - 0.04, 0.095) - 0.0475) < 0.021) & (ctx.z > z0 + 0.5) & (ctx.z < z1 - 0.5), PANE)
        return paint(out, s & (np.abs(ctx.z - m(9.1)) < 0.6), (140, 104, 84))
    S = [rot.solid(lambda p: np.maximum(plan(p), np.maximum(-p[2] / ZW, p[2] / ZW - H) * ZW), mat=w), rot.solid(lambda p: np.maximum(plan(p, 0.012), np.maximum(H - p[2] / ZW, p[2] / ZW - H - m(0.35)) * ZW), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((140, 136, 130), 6)(ctx), np.array((126, 96, 80), float)), snow=True)]
    S += [rot.solid(box(0.52, 0.62, y1, y1 + 0.05, 0, m(2.7)), mat=lambda ctx: paint(flat((236, 212, 186), 4)(ctx), (ctx.n[:, 1] > 0.7) & (np.abs(ctx.x - 0.57) < 0.026) & (ctx.z < m(2.2)), PANE)), rot.solid(box(0.51, 0.63, y1, y1 + 0.06, m(2.7), m(2.95)), (150, 146, 140), snow=True)]
    S += [rot.solid(box(0.51, 0.63, y1 + 0.002, y1 + 0.016, m(5.3), m(6.3)), mat=lambda ctx: paint(np.tile(np.array((34, 36, 38), float), (ctx.z.size, 1)), (np.mod(ctx.z, 1.2) < 0.5) & (np.mod(ctx.x, 0.016) < 0.009) & (np.abs(ctx.x - 0.57) < 0.05), (236, 170, 60)))]
    return S + apron(rot, 0.5, 0.5, STREET, STREET)


def lomnice_kiosk(rot, snow):
    """Lomnice nad Popelkou: the low white-grey house of the bus station with a dark red edge under its flat roof and shop windows (photo Lomnice nad Popelkou, autobusové nádraží, budova, 2013)"""
    W, y0, y1, H = (222, 218, 208), 0.36, 0.70, m(3.4)

    def w(ctx):
        out = flat(W, 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        g = f & (ctx.z > m(1.0)) & (ctx.z < m(2.7)) & ((np.abs(ctx.x - 0.36) < 0.070) | (np.abs(ctx.x - 0.74) < 0.070) | (np.abs(ctx.x - 0.88) < 0.030)) & (np.mod(ctx.x, 0.046) > 0.006)
        out = paint(paint(out, g, PANE), f & (np.abs(ctx.x - 0.55) < 0.050) & (ctx.z < m(2.7)) & (np.abs(ctx.x - 0.55) > 0.004), (62, 60, 62))
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.4)), (168, 162, 152))
    S = [rot.solid(box(0.08, 0.94, y0, y1, 0, H), mat=w), rot.solid(box(0.06, 0.96, y0 - 0.04, y1 + 0.04, H, H + m(0.25)), (152, 48, 46), snow=True), rot.solid(box(0.08, 0.94, y0 - 0.01, y1 + 0.01, H + m(0.25), H + m(1.0)), (196, 192, 184)), flat_roof(rot, 0.08, 0.94, y0 - 0.01, y1 + 0.01, H + m(1.0) - 0.5, (140, 136, 130))]
    return S + apron(rot, 0.5, 0.5, STREET, STREET)


MODELS = {"lbk_jilemnice_an": jilemnice_hall, "lbk_jablonec_an": jablonec_house, "lbk_lomnice_an": lomnice_kiosk, "lbk_korenov_middle": korenov_middle, "lbk_korenov_wing": korenov_wing, "lbk_harrachov": harrachov, "lbk_martinice": martinice, "lbk_hodkovice": hodkovice, "lbk_clipped_cream": clipped_veranda((240, 232, 206), (224, 186, 92), (176, 178, 176)), "lbk_clipped_white": clipped_veranda((240, 240, 232), (226, 192, 104), (166, 72, 60)),
          "lbk_clipped_plain": clipped_veranda((236, 224, 192), (214, 198, 160), (172, 132, 112), False), "lbk_rokytnice": rokytnice, "lbk_raspenava": raspenava, "lbk_arches_cream": yellow_arches((242, 234, 206), (226, 168, 72), (132, 80, 62)), "lbk_arches_yellow": yellow_arches((236, 214, 126), (244, 244, 238), (120, 78, 64)), "lbk_zahradky": zahradky,
          "lbk_smrzovka_dolni": timber_veranda(True, (176, 72, 58), (138, 66, 48), False), "lbk_straz": timber_veranda(False, (128, 126, 124), (176, 124, 78), True), "lbk_svor": svor, "lbk_skalice": skalice, "lbk_jilemnice": jilemnice, "lbk_josefuv_dul": josefuv_dul,
          "lbk_strips_white": strip_house((238, 234, 222), (142, 52, 50), (98, 82, 80), (92, 48, 46), ((186, 44, 46), (0.42, 0.52)), True), "lbk_strips_white_plain": strip_house((222, 218, 206), (142, 60, 54), (104, 92, 88), (92, 54, 48), None, True), "lbk_mnisek": strip_house((236, 176, 88), (176, 84, 56), (118, 122, 126), (104, 74, 56), ((150, 44, 42), (0.68, 0.90)), True),
          "lbk_nove_mesto": nove_mesto, "lbk_sychrov": sychrov, "lbk_island": liberec_island, "lbk_island_middle": liberec_island_middle, "lbk_jesenny": jesenny, "lbk_desna": desna, "lbk_rychnov": rychnov, "lbk_hut_white": rising_hut((240, 238, 230), (112, 92, 82), (140, 74, 56)), "lbk_hut_grey": rising_hut((182, 180, 172), (108, 106, 104), (112, 84, 66))}

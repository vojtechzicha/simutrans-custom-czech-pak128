"""The smaller stations of the Jihočeský kraj (group StationsJHC): Kubova Huť, Vimperk, Horní Dvořiště, Bechyně, Lipno nad Vltavou, Třeboň lázně, Číčenice, Kaplice, Padařov, and Lipka as a skin. After the list of the Jihočeský timetable session (registers/JHC/2026-12-28/stations_rail.md, nos. 22-31) and the
photographs on Wikimedia Commons named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, chimney, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_kvk2 import windows
from stations_lbk2 import then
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


def shingles(col):
    def f(ctx):
        out = flat(col, 9)(ctx)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        k = np.floor(ctx.z / 1.3)
        return np.where(((np.mod(ctx.z, 1.3) < 0.4) | (np.mod(u + 0.008 * np.mod(k, 2), 0.016) < 0.003))[:, None], out - 18, out)
    return f


def toothed(a, b, y0, y1, col, w=0.022):
    """corner blocks, long and short in turn"""
    q = strips(a, b, y0, y1, col, w)

    def f(ctx, out):
        c = q(ctx, out)
        return np.where((np.mod(ctx.z, m(0.8)) < m(0.5))[:, None], c, out)
    return f


def kubova_hut(both):
    def model(rot, snow):
        """Kubova Huť, the highest station of the country: one storey, a broad middle part with its gable to the track, a low wing on each side, one with an open veranda on timber posts, pale ochre-yellow with cream corner strips, a brown tiled roof, the end wall against the weather clad in black-brown shingles (photos Kubova Huť,
        žst.; Zastavka Kubova Hut). Lipka, two stops lower, has both gables in shingles"""
        W, T, SH, R = (240, 214, 140), (248, 240, 214), shingles((74, 58, 50)), tiles((146, 82, 60), dark=0.86)
        y0, y1, H = 0.35, 0.74, m(4.6)
        kw = dict(trim=T, socle=(158, 150, 138), socle_z=m(0.6), shape=None, floors=((m(1.2), m(2.9)),), **KW)

        def side(ctx, out):
            on = (ctx.n[:, 0] > 0.7) | (both & (ctx.n[:, 0] < -0.7))
            return np.where((on & (np.linalg.norm(out - np.array(W, float), axis=1) < 26))[:, None], SH(ctx), out)
        S = block(rot, snow, 0.12, 0.90, y0 + 0.05, y1 - 0.05, m(3.8), W, None, xs=(0.20, 0.76, 0.84), w=0.042, nside=2, extra=side, **kw)
        S += [rot.solid(gable_prism(0.12, 0.90, y0 + 0.05, y1 - 0.05, m(3.7), m(6.2), "x"), mat=lambda ctx: np.where(((ctx.n[:, 0] > 0.7) | (both & (ctx.n[:, 0] < -0.7)))[:, None], SH(ctx), flat(W, 4)(ctx))), rot.solid(gable_roof(0.085, 0.935, y0 + 0.015, y1 - 0.015, m(3.55), m(6.9), 1.5, "x"), mat=season_snow(R, snow, 0.5))]
        S += block(rot, snow, 0.30, 0.68, y0, y1, H, W, None, n=2, w=0.060, nside=2, extra=strips(0.30, 0.68, y0, y1, T, 0.016), **kw)
        tri = lambda ctx: windows((0.455, 0.525), 0.026, H + m(0.5), H + m(1.5), T)(ctx, SH(ctx) if both else flat(W, 4)(ctx))
        S += cross_gable(rot, snow, 0.30, 0.68, y0, y1, H, m(3.4), tri, R, 0.040)
        S += track_roof(rot, 0.06, 0.30, y0 + 0.05, m(3.6), depth=0.11, sheet=(132, 78, 60), post=(112, 78, 56), n=3, drop=0.7)
        return S + [chimney(rot, 0.49, 0.545, H + m(2.6), H + m(4.6), (170, 100, 78)), track_board(rot, 0.40, 0.58, y0 - 0.004, m(3.3), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def vimperk(rot, snow):
    """Vimperk, repaired in 2022: two storeys, seven windows, cream walls with pale salmon-brown strips and frames, a bright wine-red metal roof, before it a much wider low ground floor under one continuous wine-red roof, an open veranda on slim dark red columns between two closed rooms (photos Železniční stanice Vimperk (srpen
    2024); Vimperk, nádraží (1))"""
    W, T, R_ = (244, 226, 196), (222, 176, 146), (168, 42, 50)
    R, y0, y1, H = sheet_metal(R_), 0.42, 0.76, m(7.0)
    kw = dict(trim=T, socle=(172, 164, 152), socle_z=m(0.5), shape=None, **KW)
    S = block(rot, snow, 0.20, 0.80, y0, y1, H, W, None, floors=TWO, n=7, w=0.036, nside=2, extra=strips(0.20, 0.80, y0, y1, T, 0.012, ((m(3.9), 0.5),)), **kw) + end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(2.6), W, R, 0.028, lambda ctx, out: windows((), 0, H + m(0.6), H + m(1.4), T, ys=(0.565, 0.615))(ctx, out))
    for a, b in ((0.02, 0.22), (0.78, 0.98)):
        S += block(rot, snow, a, b, y0 - 0.14, y0 + 0.16, m(3.5), W, None, floors=((m(1.1), m(2.6)),), n=1, w=0.080, nside=2, extra=strips(a, b, y0 - 0.14, y0 + 0.16, T, 0.012), **kw)
    S += [rot.solid(gable_prism(0.0, 1.0, y0 - 0.17, y0 + 0.01 + 0.18, m(3.45), m(5.1), "x"), mat=lambda ctx: np.where((np.abs(ctx.n[:, 0]) > 0.7)[:, None], flat(W, 4)(ctx), season_snow(R, snow, 0.5)(ctx)), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y0 - 0.135, 0.0075, 0, m(3.5)), (120, 34, 40)) for x in (0.36, 0.50, 0.64)] + [rot.solid(box(x - 0.08, x + 0.08, y0 - 0.05, y0 - 0.025, m(0.4), m(0.55)), (150, 104, 70)) for x in (0.43, 0.57)]
    return S + [chimney(rot, x, 0.60, H + m(1.8), H + m(3.4), (178, 110, 86)) for x in (0.32, 0.62)] + [track_board(rot, 0.41, 0.59, y0 - 0.174, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------- Horní Dvořiště
HD_W, HD_R, HD_T = (238, 238, 232), (170, 52, 48), (204, 198, 188)


def _hd_veranda(rot, y0):
    return track_roof(rot, 0.0, 1.0, y0, m(3.8), depth=0.16, sheet=(156, 158, 160), post=(140, 146, 152), n=6, drop=0.6)


def dvoriste_mansard(rot, snow):
    """Horní Dvořiště, the border station, the end towards České Budějovice: two storeys, white, under a high dark red mansard roof with white dormers with small triangular gables, dark red sills, big brick chimneys (photos Horní Dvořiště train station building 2019 01 and 02)"""
    a, b, y0, y1, H = 0.06, 0.94, 0.38, 0.78, m(7.4)
    R = tiles((138, 50, 46), dark=0.86)
    S = block(rot, snow, a, b, y0, y1, H, HD_W, None, trim=HD_T, floors=TWO, n=7, w=0.044, nside=4, shape=None, socle=(158, 152, 144), socle_z=m(0.6), extra=strips(a, b, y0, y1, HD_R, 0.0, ((m(4.2), 0.35), (H - m(0.15), 0.6))), **KW)

    def mansard(p):
        z = (p[2] / ZW - H) / m(3.4)
        s = 0.020 - 0.066 * np.clip(z, 0, 1)
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.8, np.maximum(-z, z - 1) * m(3.4) * ZW)
    S += [rot.solid(mansard, mat=season_snow(R, snow, 0.3))] + block(rot, snow, a + 0.046, b - 0.046, y0 + 0.046, y1 - 0.046, H + m(3.3), HD_W, R, floors=(), n=1, nside=0, shape="hip", rise=m(1.7), ridge=0.6, over=0.006, noise=3)

    def dormer(ctx, c, axis):
        u, f = (ctx.x, np.abs(ctx.n[:, 1]) > 0.7) if axis == "x" else (ctx.y, np.abs(ctx.n[:, 0]) > 0.7)
        return paint(flat((246, 246, 242), 3)(ctx), f & (np.abs(u - c) < 0.022) & (np.abs(u - c) > 0.003) & (ctx.z > H + m(0.6)) & (ctx.z < H + m(1.9)), PANE)
    for x in (0.17, 0.39, 0.61, 0.83):
        for y in (y0 + 0.014, y1 - 0.014):
            S += [rot.solid(box(x - 0.040, x + 0.040, y - 0.030, y + 0.030, H + m(0.2), H + m(2.3)), mat=lambda ctx, x=x: dormer(ctx, x, "x")), rot.solid(gable_roof(x - 0.054, x + 0.054, y - 0.040, y + 0.040, H + m(2.1), H + m(3.2), 1.0, "y"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(x - 0.040, x + 0.040, y - 0.030, y + 0.030, H + m(2.2), H + m(2.95), "y"), (246, 246, 242))]
    for y in (0.48, 0.68):
        for x in (a + 0.014, b - 0.014):
            S += [rot.solid(box(x - 0.030, x + 0.030, y - 0.040, y + 0.040, H + m(0.2), H + m(2.3)), mat=lambda ctx, y=y: dormer(ctx, y, "y")), rot.solid(gable_roof(x - 0.040, x + 0.040, y - 0.054, y + 0.054, H + m(2.1), H + m(3.2), 1.0, "x"), mat=season_snow(R, snow, 0.5))]
    return S + _hd_veranda(rot, y0) + [chimney(rot, x, 0.58, H + m(3.8), H + m(6.0), (160, 88, 70), 0.024) for x in (0.32, 0.68)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def dvoriste_block(rot, snow):
    """Horní Dvořiště, the two-storey white block under a steep hipped red roof (the same photographs)"""
    a, b, y0, y1, H = 0.16, 0.84, 0.38, 0.76, m(7.2)
    kw = dict(trim=HD_T, socle=(158, 152, 144), socle_z=m(0.6), **KW)
    S = block(rot, snow, a, b, y0, y1, H, HD_W, sheet_metal(HD_R), floors=TWO, n=5, w=0.044, nside=3, shape="hip", rise=m(3.6), ridge=0.4, over=0.026, extra=strips(a, b, y0, y1, HD_R, 0.0, ((m(4.2), 0.35),)), **kw)
    S += block(rot, snow, 0.0, 1.0, y0 + 0.03, y1 - 0.06, m(4.0), HD_W, None, floors=((m(1.0), m(2.8)),), xs=(0.08, 0.92), w=0.050, nside=0, shape=None, **kw) + [rot.solid(gable_roof(0.0, 1.0, y0, y1 - 0.03, m(3.9), m(6.0), 1.4, "x"), mat=season_snow(sheet_metal(HD_R), snow, 0.5))]
    return S + _hd_veranda(rot, y0) + [chimney(rot, 0.5, 0.57, H + m(2.8), H + m(5.0), (160, 88, 70), 0.020)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def dvoriste_link(rot, snow):
    """Horní Dvořiště, the lower part between the blocks (the same photographs)"""
    y0, y1, H = 0.41, 0.70, m(5.8)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, HD_W, sheet_metal(HD_R), trim=HD_T, floors=((m(1.0), m(2.8)), (m(4.2), m(5.2))), n=7, w=0.046, nside=0, shape="x", rise=m(2.2), over=0.018, socle=(158, 152, 144), socle_z=m(0.6), **KW)
    return S + _hd_veranda(rot, 0.38) + [rot.solid(box(0.0, 1.0, 0.38, 0.42, m(3.4), m(3.9)), (156, 158, 160))] + [chimney(rot, x, 0.55, H + m(1.4), H + m(3.0), (160, 88, 70)) for x in (0.28, 0.72)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- one tile each
def bechyne(rot, snow):
    """Bechyně, the end of the first electric railway of the country: two storeys, bare blue-grey roughcast, a steep brown-red hipped roof with one steep gable to the street, broad cornices, towards the track a flat canopy on square grey pillars, a flat annex with tall windows (photos Bechyně, nádraží; Becgyně nádraží 2025
    (1))"""
    W, T, R, y0, y1, H = (166, 170, 180), (230, 226, 206), tiles((128, 78, 66), dark=0.86), 0.38, 0.74, m(6.8)
    kw = dict(trim=T, socle=(140, 142, 148), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.34, 0.90, y0, y1, H, W, R, floors=TWO, xs=(0.41, 0.51, 0.73, 0.83), w=0.050, nside=3, shape="hip", rise=m(4.0), ridge=0.35, over=0.034, extra=strips(0.34, 0.90, y0, y1, (190, 194, 202), 0.0, ((m(3.8), 0.6), (H - m(0.3), 0.9))), **kw)
    S += [rot.solid(box(0.49, 0.75, 0.56, y1 + 0.02, 0, H), mat=lambda ctx: windows((0.58, 0.66), 0.046, m(1.1), m(2.8), T)(ctx, windows((0.53, 0.575, 0.62, 0.665, 0.71), 0.026, m(5.0), m(5.7), T)(ctx, flat(W, 4)(ctx))))]
    S += [rot.solid(gable_prism(0.49, 0.75, 0.54, y1 + 0.02, H - 0.2, H + m(3.6), "y"), mat=lambda ctx: windows((0.60, 0.64), 0.026, H + m(0.9), H + m(2.0), T)(ctx, flat(W, 4)(ctx))), rot.solid(gable_roof(0.465, 0.775, 0.52, y1 + 0.045, H - m(0.4), H + m(4.2), 1.5, "y"), mat=season_snow(R, snow, 0.5))]
    S += block(rot, snow, 0.06, 0.34, y0 + 0.01, y1 - 0.03, m(4.2), W, None, floors=((m(1.0), m(3.0)),), n=3, w=0.050, nside=2, shape=None, **kw) + [gutter(rot, 0.05, 0.35, y0, y1 - 0.02, m(4.1), m(0.4), (190, 194, 202)), flat_roof(rot, 0.05, 0.35, y0, y1 - 0.02, m(4.5) - 0.6, (138, 138, 138))]
    S += [rot.solid(box(0.36, 0.94, y0 - 0.15, y0, m(3.3), m(3.8)), (176, 180, 186), snow=True)] + [rot.solid(box(x - 0.011, x + 0.011, y0 - 0.140, y0 - 0.118, 0, m(3.3)), (150, 154, 162)) for x in (0.39, 0.56, 0.74, 0.91)]
    return S + [chimney(rot, 0.44, 0.54, H + m(2.4), H + m(5.4), (166, 98, 78)), track_board(rot, 0.55, 0.73, y0 - 0.156, m(3.15), m(3.95))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def lipno(rot, snow):
    """Lipno nad Vltavou: a long low ground floor in strong yellow with a flat roof sticking out far, red edge, an open waiting corner, dark red doors, behind it a cream two-storey part with a low pitched roof and the name in red letters (photos Železniční stanice Lipno nad Vltavou (srpen 2024); Lipno nad Vltavou, nádraží, budova
    (01))"""
    Y, C, RD, y0, y1 = (246, 200, 66), (248, 236, 196), (186, 58, 50), 0.40, 0.74

    def low(ctx):
        out = flat(Y, 4)(ctx)
        n = np.abs(ctx.n[:, 1]) > 0.7
        out = windows((0.16, 0.42), 0.090, m(1.1), m(2.5), (250, 248, 238))(ctx, out)
        for c in (0.27, 0.54, 0.60):
            out = paint(out, n & (np.abs(ctx.x - c) < 0.020) & (ctx.z < m(2.4)), (150, 42, 42))
        return np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.35)))[:, None], np.array((176, 80, 64), float), out)
    S = [rot.solid(box(0.08, 0.68, y0, y1, 0, m(3.3)), mat=low), rot.solid(box(0.68, 0.86, y1 - 0.09, y1 - 0.05, 0, m(3.3)), Y), rot.solid(box(0.88, 0.92, y0 - 0.02, y0 + 0.03, 0, m(3.3)), mat=lambda ctx: np.where((np.mod(ctx.z, 1.4) < 0.4)[:, None], np.array((128, 118, 104), float), flat((172, 160, 142), 14)(ctx)))]
    S += [rot.solid(box(0.03, 0.96, y0 - 0.11, y1 - 0.02, m(3.3), m(3.75)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((150, 140, 132), 5)(ctx), np.array(RD, float)), snow=True)]
    S += block(rot, snow, 0.10, 0.50, y0 + 0.03, y1 + 0.01, m(6.4), C, None, trim=(250, 250, 244), floors=((m(4.4), m(5.7)),), xs=(0.19, 0.38), w=0.090, nside=2, shape=None, **KW) + [rot.solid(gable_roof(0.065, 0.535, y0 - 0.01, y1 + 0.05, m(6.25), m(7.8), 1.5, "x"), mat=season_snow(sheet_metal((176, 66, 56)), snow, 0.5)), rot.solid(gable_prism(0.10, 0.50, y0 + 0.03, y1 + 0.01, m(6.3), m(7.3), "x"), mat=flat(C, 4))]
    return S + [letters(rot, 0.22, 0.37, y0 + 0.024, m(5.85), m(6.35), RD, pitch=0.024), chimney(rot, 0.30, 0.60, m(7.0), m(8.6), (190, 180, 160)), track_board(rot, 0.36, 0.52, y0 - 0.114, m(3.15), m(3.9))] + apron(rot, 0.5, 0.5, (196, 190, 178), (196, 190, 178))


def trebon_lazne(rot, snow):
    """Třeboň lázně: a white modern-classic hall, its low brown gable roof reaches far over the platform on a row of white round columns, in the middle of the roof a small white clock turret with a pointed grey cap, dark green doors and windows, a round-topped window in the gable (photo Železniční zastávka Třeboň lázně (září 2026))"""
    W, G, R, a, b, y0, y1, H = (246, 246, 242), (44, 92, 68), tiles((122, 76, 64), dark=0.86), 0.12, 0.88, 0.44, 0.76, m(3.8)

    def w(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        body = np.linalg.norm(out - np.array(W, float), axis=1) < 20
        return np.where((s & body & (np.mod(ctx.z, m(0.7)) < 0.4))[:, None], out - 26, out)
    S = block(rot, snow, a, b, y0, y1, H, W, None, trim=G, floors=((m(0.4), m(2.7)),), n=6, w=0.060, nside=2, shape=None, socle=(190, 186, 178), socle_z=m(0.3), extra=w, **KW)
    yr0, yr1, top = y0 - 0.17, y1 + 0.03, H + m(2.9)
    yc = (yr0 + yr1) / 2

    def tri(ctx):
        out = flat(W, 3)(ctx)
        r = np.hypot((ctx.y - yc) * TW, (ctx.z - H - m(1.0)) * ZW)
        side = np.abs(ctx.n[:, 0]) > 0.7
        return paint(out, side & ((np.abs(ctx.y - yc) < 0.026) & (ctx.z > H + m(0.3)) & (ctx.z < H + m(1.0)) | (r < 1.7) & (ctx.z >= H + m(1.0))), PANE)
    S += [rot.solid(gable_prism(a, b, yr0 + 0.02, yr1 - 0.02, H - 0.2, top - m(0.4), "x"), mat=tri), rot.solid(gable_roof(a - 0.03, b + 0.03, yr0, yr1, H - m(0.2), top, 1.6, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(box(a - 0.02, b + 0.02, yr0 + 0.012, yr0 + 0.034, H - m(0.55), H + m(0.1)), W)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, yr0 + 0.024, 0.0115, 0, H - m(0.4)), W) for x in np.linspace(a + 0.01, b - 0.01, 7)]
    c0 = top - m(0.5)
    S += [rot.solid(box(0.465, 0.535, yc - 0.035, yc + 0.035, c0, c0 + m(1.9)), mat=lambda ctx: np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (np.hypot((np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - 0.5, ctx.y - yc)) * TW, (ctx.z - c0 - m(1.2)) * ZW) < 1.4))[:, None], np.array((60, 64, 70), float), np.array(W, float)))]
    S += [rot.solid(lambda p: np.maximum((np.maximum(np.abs(p[0] / TW - 0.5), np.abs(p[1] / TW - yc)) - 0.046 * np.clip(1 - (p[2] / ZW - c0 - m(1.9)) / m(2.0), 0, 1)) * TW * 0.9, np.maximum(c0 + m(1.9) - p[2] / ZW, p[2] / ZW - c0 - m(3.9)) * ZW), (150, 156, 160), snow=True)]
    return S + [rot.solid(box(x - 0.055, x + 0.055, y0 - 0.05, y0 - 0.025, m(0.4), m(0.55)), G) for x in (0.31, 0.69)] + [track_board(rot, 0.60, 0.80, yr0 + 0.006, H - m(0.5), H + m(0.25))] + apron(rot, 0.5, 0.5, STREET, TRACK)


CI_W, CI_Y, CI_R, CI_V = (240, 238, 230), (240, 218, 160), (122, 88, 76), (150, 84, 68)


def cicenice(rot, snow):
    """Číčenice, the junction house: upstairs plain white with a stepped, curved little gable in the middle, five windows, a brown roof with cut-off gable ends, the ground floor cream-yellow with white stone-like blocks and a blue-grey foot, along everything a veranda with a red-brown sheet roof on dark iron columns (photos
    Číčenice, nádraží; Nádraží Číčenice 01)"""
    a, b, y0, y1, H, R = 0.06, 0.94, 0.42, 0.78, m(7.0), tiles(CI_R, dark=0.86)

    def f(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.8)) & (np.linalg.norm(out - np.array(CI_W, float), axis=1) < 22), CI_Y)
    S = block(rot, snow, a, b, y0, y1, H, CI_W, None, trim=(250, 250, 246), floors=TWO, n=7, w=0.042, nside=3, shape=None, socle=(128, 140, 154), socle_z=m(0.7), extra=then(f, toothed(a, b, y0, y1, (248, 248, 242), 0.022)), **KW)
    S += clipped_roof(_Turned(rot), snow, y0, y1, a, b, H, m(3.0), flat(CI_W, 4), R, over=0.026, at=0.55, depth=0.09, t=1.4)

    def curved(p):
        x, z = np.abs(p[0] / TW - 0.5), p[2] / ZW - H
        steps = np.minimum(np.minimum(np.maximum((x - 0.120) * TW, (z - m(0.9)) * ZW), np.maximum((x - 0.082) * TW, (z - m(2.1)) * ZW)), np.maximum(np.hypot(x * TW, np.maximum(z - m(2.6), 0) * ZW * 1.25) - 0.046 * TW, (z - m(3.6)) * ZW))
        return np.maximum(steps, np.maximum(np.maximum((y0 - 0.014) * TW - p[1], p[1] - (y0 + 0.030) * TW), -z * ZW))
    S += [rot.solid(curved, mat=lambda ctx: windows((0.5,), 0.040, H + m(0.5), H + m(1.8), (222, 218, 206))(ctx, flat(CI_W, 3)(ctx)), snow=True)]
    S += [rot.solid(gable_roof(0.395, 0.605, y0 + 0.02, y0 + 0.20, H - m(0.2), H + m(2.4), 1.4, "y"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(0.41, 0.59, y0 + 0.02, y0 + 0.19, H - 0.2, H + m(1.9), "y"), CI_W)]
    S += track_roof(rot, 0.0, 1.0, y0, m(4.0), depth=0.17, sheet=CI_V, post=(66, 64, 66), n=7, drop=1.1)
    return S + [chimney(rot, x, 0.60, H + m(2.0), H + m(3.8), (170, 104, 82)) for x in (0.26, 0.74)] + [track_board(rot, 0.41, 0.59, y0 - 0.018, m(7.2), m(8.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def cicenice_end(rot, snow):
    """Číčenice, the low yellow house at the end with its gable to the track, into which the veranda runs (the same photographs)"""
    y0, y1, H = 0.30, 0.76, m(4.0)
    kw = dict(trim=(250, 250, 246), socle=(128, 140, 154), socle_z=m(0.7), shape=None, **KW)
    S = block(rot, snow, 0.42, 0.86, y0, y1, H, CI_Y, None, floors=((m(1.1), m(2.8)),), n=3, w=0.050, nside=4, extra=toothed(0.42, 0.86, y0, y1, (248, 248, 242), 0.022), **kw) + cross_gable(rot, snow, 0.42, 0.86, y0, y1, H, m(2.3), flat(CI_Y, 4), tiles(CI_R, dark=0.86), 0.034)
    S += block(rot, snow, 0.0, 0.42, 0.44, y1 - 0.02, m(3.7), CI_Y, None, floors=((m(1.1), m(2.7)),), n=3, w=0.046, nside=0, **kw) + [rot.solid(gable_roof(0.0, 0.44, 0.40, y1 + 0.02, m(3.6), m(5.6), 1.4, "x"), mat=season_snow(tiles(CI_R, dark=0.86), snow, 0.5))]
    return S + track_roof(rot, 0.0, 0.42, 0.44, m(4.0), depth=0.19, sheet=CI_V, post=(66, 64, 66), n=3, drop=1.1) + apron(rot, 0.5, 0.5, STREET, TRACK)


def kaplice(rot, snow):
    """Kaplice: bright yellow, white toothed corner blocks, a dark red boarded attic with a carved lower edge, a low middle gable to the track, a dark grey roof, in the end gable a yellow field with a half-round window and the name in red, a low yellow wing with a veranda (photos Kaplice nádraží 2024 (1) and (2))"""
    Y, D, R = (248, 212, 60), planks((140, 50, 48), 0.014), sheet_metal((84, 88, 92))
    a, b, y0, y1, H, K = 0.10, 0.62, 0.36, 0.74, m(7.6), m(6.7)
    q = toothed(a, b, y0, y1, (250, 248, 238), 0.024)

    def attic(ctx, out):
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        up = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > K + 0.8 * np.abs(np.mod(u / 0.030, 1) - 0.5))
        return np.where(up[:, None], D(ctx), out)

    def end(ctx):
        out = D(ctx)
        s = np.abs(ctx.n[:, 0]) > 0.7
        d = ctx.y - (y0 + y1) / 2
        out = paint(out, s & (np.abs(d) < 0.105) & (ctx.z < H + m(2.2) - np.abs(d) * 60), Y)
        r = np.hypot(d * TW, (ctx.z - H - m(0.9)) * ZW)
        out = paint(out, s & (r < 3.6) & (ctx.z > H + m(0.9)) & (np.abs(np.mod(np.abs(d) * TW, 2.4) - 1.2) < 0.95), PANE)
        return paint(out, s & (np.abs(ctx.z - H - m(0.35)) < m(0.22)) & (np.abs(d) < 0.070) & (np.mod(d, 0.020) < 0.013), (186, 44, 44))
    kw = dict(trim=(140, 50, 48), socle=(164, 156, 142), socle_z=m(0.8), shape=None, **KW)
    S = block(rot, snow, a, b, y0, y1, H, Y, None, floors=TWO, n=4, w=0.044, nside=2, extra=then(q, attic), **kw) + end_gables(rot, snow, a, b, y0, y1, H, m(3.3), end, R, 0.040)
    S += cross_gable(rot, snow, 0.26, 0.46, y0 - 0.010, y1 + 0.010, H - m(0.2), m(2.2), lambda ctx: windows((0.345, 0.375), 0.022, H + m(0.3), H + m(1.1))(ctx, D(ctx)), R, 0.030)
    S += block(rot, snow, 0.62, 0.95, y0 + 0.07, y1 - 0.04, m(3.7), Y, None, floors=((m(1.1), m(2.7)),), n=4, w=0.040, nside=2, **kw) + [rot.solid(gable_roof(0.61, 0.975, y0 + 0.04, y1 - 0.01, m(3.6), m(5.6), 1.4, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(0.62, 0.95, y0 + 0.07, y1 - 0.04, m(3.6), m(5.2), "x"), mat=flat(Y, 4))]
    S += track_roof(rot, 0.62, 0.97, y0 + 0.07, m(3.7), depth=0.13, sheet=(96, 98, 100), post=(92, 62, 52), n=4, drop=0.7)
    return S + [chimney(rot, x, 0.55, H + m(2.4), H + m(4.2), (172, 96, 76)) for x in (0.22, 0.50)] + [track_board(rot, 0.28, 0.44, y0 - 0.004, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def padarov(rot, snow):
    """Padařov and Vrcovice, rebuilt by June 2025: one storey, L-shaped, bright brick-red with yellow corner blocks and frames, a gable of dark red boards, a new orange tiled roof, at the entrance a low red timber-framed part (by the list's words)"""
    W, T, R = (190, 82, 62), (238, 206, 110), tiles((220, 118, 66), dark=0.86)
    y0, y1, H = 0.36, 0.72, m(4.2)
    kw = dict(trim=T, socle=(170, 160, 146), socle_z=m(0.6), shape=None, floors=((m(1.2), m(2.9)),), **KW)
    S = block(rot, snow, 0.40, 0.88, y0 + 0.05, y1 - 0.03, H, W, None, n=4, w=0.044, nside=2, extra=then(brick_rows(W, -12), toothed(0.40, 0.88, y0 + 0.05, y1 - 0.03, T)), **kw) + end_gables(rot, snow, 0.36, 0.88, y0 + 0.05, y1 - 0.03, H, m(3.0), planks((122, 44, 42)), R, 0.036)
    S += block(rot, snow, 0.12, 0.42, y0 - 0.01, y1 + 0.02, H, W, None, n=2, w=0.050, nside=3, extra=then(brick_rows(W, -12), toothed(0.12, 0.42, y0 - 0.01, y1 + 0.02, T)), **kw) + cross_gable(rot, snow, 0.12, 0.42, y0 - 0.01, y1 + 0.02, H, m(3.5), lambda ctx: windows((0.25, 0.29), 0.024, H + m(0.6), H + m(1.6), T)(ctx, planks((122, 44, 42))(ctx)), R, 0.038)
    S += [rot.solid(box(0.42, 0.62, y0 - 0.03, y0 + 0.05, 0, m(2.9)), mat=lambda ctx: np.where(((np.mod(ctx.x, 0.048) < 0.010) | (np.abs(ctx.z - m(1.2)) < 0.4))[:, None], np.array((120, 46, 42), float), np.array((206, 176, 120), float))), rot.solid(box(0.41, 0.635, y0 - 0.05, y0 + 0.06, m(2.9), m(3.2)), (206, 112, 66), snow=True)]
    return S + [chimney(rot, 0.66, 0.55, H + m(2.0), H + m(4.0), (190, 96, 72)), track_board(rot, 0.19, 0.35, y0 - 0.014, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


MODELS = {"jhc_kubova_hut": kubova_hut(False), "jhc_lipka": kubova_hut(True), "jhc_vimperk": vimperk, "jhc_dvoriste_mansard": dvoriste_mansard, "jhc_dvoriste_block": dvoriste_block, "jhc_dvoriste_link": dvoriste_link, "jhc_bechyne": bechyne, "jhc_lipno": lipno, "jhc_trebon_lazne": trebon_lazne,
          "jhc_cicenice": cicenice, "jhc_cicenice_end": cicenice_end, "jhc_kaplice": kaplice, "jhc_padarov": padarov}

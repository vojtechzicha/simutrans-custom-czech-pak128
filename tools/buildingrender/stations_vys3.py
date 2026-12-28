"""The rest of the station buildings of the Kraj Vysočina (group StationsVYS): Horní Cerekev, Velké Meziříčí, Okříšky, Kostelec u Jihlavy, Křižanov, Moravské Budějovice, Chotěboř, Bystřice nad Pernštejnem, Náměšť nad Oslavou, Stařeč, Jihlava-Staré Hory, and the
waiting hall of 1953 with its row of pillars (Rožná, Ořechov, Nížkov). After the list of the Vysočina timetable session (registers/VYS/2026-12-22/stations.md, orders 24, 25, 27-29, 31-33, 35, 41, 43, 46) and the photographs on Wikimedia Commons named per model;
vlakemjednoduse.cz was looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, chimney, letters, paint, seen, track_roof
from stations import box, gutter
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import brick_rows, end_gables, planks
from stations_ulk2 import strips
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (174, 170, 160), (180, 176, 168), (84, 92, 100)
KW = dict(glass=PANE, frame=0.007, noise=4)


def post(rot, x, y, z, col, r=0.008):
    return rot.solid(lambda p: sd_cyl_z(p, x, y, r, 0, z), col)


def cross_gable(rot, snow, xa, xb, y0, y1, H, rise, tri, roof, over=0.024):
    """a gable across the house: its end walls take the material `tri`"""
    return [rot.solid(gable_prism(xa, xb, y0, y1, H - 0.2, H + rise - 0.6, "y"), mat=tri), rot.solid(gable_roof(xa - over, xb + over, y0 - over, y1 + over, H - rise * over / ((xb - xa) / 2), H + rise + 1.0, 1.6, "y"), mat=season_snow(roof, snow, 0.5))]


# ------------------------------------------------------------- Horní Cerekev
HC_B, HC_Q, HC_L = (140, 56, 48), (222, 186, 116), (164, 78, 60)


def _hc_wall(a, b, y0, y1):
    q = strips(a, b, y0, y1, HC_Q, 0.016)

    def f(ctx, out):
        out = brick_rows(HC_B)(ctx, out)
        c = q(ctx, out)
        return np.where((np.mod(ctx.z, m(0.9)) < m(0.62))[:, None], c, out)
    return f


def cerekev_middle(rot, snow):
    """Horní Cerekev, the long two-storey house of the red family: red brick with ochre corner blocks and window frames, a low dark brown roof with red-brown boards in the end gables, along the tracks the long red-brown lean-to on slim pale green posts (photos Stanice Horní Cerekev, July 2021; Horní
    Cerekev (49533578942), 2019)"""
    a, b, y0, y1, H, R = 0.03, 0.97, 0.38, 0.74, m(7.6), sheet_metal((104, 82, 76))
    S = block(rot, snow, a, b, y0, y1, H, HC_B, None, trim=HC_Q, floors=((m(1.1), m(2.9)), (m(4.8), m(6.5))), n=11, w=0.036, nside=3, shape=None, socle=(150, 138, 124), socle_z=m(0.5), bands=((m(3.9), m(4.15), HC_Q),), extra=_hc_wall(a, b, y0, y1), **KW)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.5), planks((120, 52, 46)), R, 0.024, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.56) - 0.022) < 0.015) & (np.abs(ctx.z - H - m(0.8)) < m(0.4)), (222, 214, 196)))
    S += track_roof(rot, 0.0, 1.0, y0, m(4.0), depth=0.16, sheet=HC_L, post=(172, 196, 172), n=6, drop=2.0)
    return S + [chimney(rot, x, 0.56, H + m(1.8), H + m(3.4), (178, 100, 78)) for x in (0.26, 0.74)] + [track_board(rot, 0.40, 0.60, y0 - 0.162, m(3.0), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def cerekev_end(rot, snow):
    """Horní Cerekev, the one-storey end of red brick under the same lean-to, good for either side (the same photographs)"""
    a, b, y0, y1, H = 0.08, 0.92, 0.38, 0.70, m(3.9)
    S = block(rot, snow, a, b, y0, y1, H, HC_B, None, trim=HC_Q, floors=((m(1.1), m(2.8)),), n=5, w=0.044, nside=2, shape=None, socle=(150, 138, 124), socle_z=m(0.5), extra=_hc_wall(a, b, y0, y1), **KW)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(1.7), HC_B, sheet_metal(HC_L), 0.022) + track_roof(rot, 0.0, 1.0, y0, m(4.0), depth=0.16, sheet=HC_L, post=(172, 196, 172), n=6, drop=2.0)
    return S + [chimney(rot, 0.5, 0.54, H + m(1.2), H + m(2.8), (178, 100, 78))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------- Velké Meziříčí
VM_W, VM_T, GRAN, SLAB = (206, 194, 172), (72, 52, 44), (138, 134, 130), (196, 190, 176)


def _granite(base=GRAN):
    def f(ctx):
        out = flat(base, 12)(ctx)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        j = (np.mod(ctx.z, m(0.55)) < 0.35) | (np.mod(u + 0.021 * np.floor(ctx.z / m(0.55)), 0.042) < 0.004)
        return np.where((j & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], out - 26, out)
    return f


def mezirici_block(rot, snow):
    """Velké Meziříčí, station of 1953, the block of three storeys: grey-beige above a ground floor of granite, a very low dark red roof, two groups of dark timber balconies on the track side (photo Back view of rail station Velké Meziříčí in Velké Meziříčí, Žďár nad Sázavou District, May 2017)"""
    a, b, y0, y1, H = 0.04, 1.0, 0.40, 0.76, m(10.2)
    fl = ((m(4.4), m(5.9)), (m(7.6), m(9.1)))

    def f(ctx, out):
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.6))
        out = np.where(low[:, None], _granite()(ctx), out)
        g = low & (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(0.9)) & (ctx.z < m(2.9)) & (np.mod(ctx.x - a, 0.12) > 0.030)
        out = paint(out, g, (96, 158, 156))
        return paint(out, g & (np.mod(ctx.x - a, 0.12) > 0.040) & (np.mod(ctx.x - a, 0.12) < 0.110) & (ctx.z > m(1.1)) & (ctx.z < m(2.7)), PANE)
    S = block(rot, snow, a, b, y0, y1, H, VM_W, sheet_metal((130, 62, 56)), trim=(238, 234, 224), floors=fl, n=8, w=0.050, nside=2, shape="hip", rise=m(1.3), ridge=0.7, over=0.022, extra=f, **KW)
    for x in (0.24, 0.74):
        for z in (m(3.7), m(6.9)):
            S += [rot.solid(box(x - 0.090, x + 0.090, y0 - 0.050, y0, z, z + m(0.25)), SLAB), rot.solid(box(x - 0.090, x + 0.090, y0 - 0.052, y0 - 0.044, z + m(0.25), z + m(1.15)), VM_T)] + [rot.solid(box(e - 0.004, e + 0.004, y0 - 0.050, y0, z + m(0.25), z + m(1.15)), VM_T) for e in (x - 0.087, x + 0.087)]
    return S + [chimney(rot, x, 0.58, H + m(0.6), H + m(2.4), (190, 160, 120)) for x in (0.30, 0.66)] + [track_board(rot, 0.40, 0.58, y0 - 0.004, m(3.7), m(4.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def mezirici_canopy(rot, snow):
    """Velké Meziříčí, the free concrete canopy over the platform like a row of mushrooms, a thin slab curved up at its edges on thick round pillars, behind it a low wing with a red roof (the same photograph)"""
    y0, y1, yc, zc = 0.10, 0.44, 0.27, m(4.2)

    def slab(p):
        k = np.abs(p[1] / TW - yc) / ((y1 - y0) / 2)
        lo = zc + m(0.9) * np.clip(k, 0, 1) ** 1.6
        return np.maximum(sd_box(p, (0.0, y0, 0), (1.0, y1, zc + m(2))), np.maximum(lo - p[2] / ZW, p[2] / ZW - zc - m(1.25)) * ZW * 0.6)

    def cap(p, x):
        r = 0.022 + 0.075 * np.clip((p[2] / ZW - zc + m(1.1)) / m(1.2), 0, 1) ** 2
        return np.maximum((np.hypot(p[0] / TW - x, p[1] / TW - yc) - r) * TW * 0.7, np.maximum(-p[2], p[2] - (zc + 0.4) * ZW))
    S = [rot.solid(slab, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((166, 162, 152), 6)(ctx), np.array((212, 204, 186), float)), snow=True)] + [rot.solid(lambda p, x=x: cap(p, x), (214, 204, 180)) for x in (1 / 6, 0.5, 5 / 6)]
    S += block(rot, snow, 0.0, 1.0, 0.52, 0.78, m(3.6), VM_W, None, trim=(238, 234, 224), floors=((m(1.0), m(2.7)),), n=7, w=0.090, nside=0, shape=None, socle=GRAN, socle_z=m(0.9), **KW) + [rot.solid(gable_roof(-0.02, 1.02, 0.49, 0.81, m(3.5), m(5.4), 1.4, "x"), mat=season_snow(sheet_metal((130, 62, 56)), snow, 0.5))]
    return S + [rot.solid(box(x - 0.055, x + 0.055, 0.44, 0.465, m(0.4), m(0.55)), (128, 88, 62)) for x in (0.33, 0.67)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def mezirici_hall(rot, snow):
    """Velké Meziříčí, the hall to the street: a flat gable, along the whole front a thin concrete slab bent up over the entrance with the town's name standing on it, red-brown underneath, granite wall and square granite pillars (photos Overview of rail station Velké Meziříčí in Velké Meziříčí, Žďár nad
    Sázavou District, May 2017; the review page's Velke-Mezerici-2026-04_35, looked at only)"""
    a, b, y0, y1, H, ye = 0.06, 0.94, 0.36, 0.70, m(5.2), 0.70

    def f(ctx, out):
        s, n = np.abs(ctx.n[:, 2]) < 0.5, np.abs(ctx.n[:, 1]) > 0.7
        out = np.where((s & (ctx.z < m(3.1)))[:, None], _granite()(ctx), out)
        w = seen(ctx, "S") & (ctx.x > 0.10) & (ctx.x < 0.46) & (ctx.z > m(1.1)) & (ctx.z < m(2.8)) & (np.mod(ctx.x - 0.10, 0.12) > 0.012)
        d = seen(ctx, "S") & (np.abs(ctx.x - 0.70) < 0.13) & (ctx.z < m(2.9)) & (np.mod(ctx.x - 0.57, 0.065) > 0.008)
        t = seen(ctx, "N") & (np.abs(np.mod(ctx.x - a, 0.176) - 0.088) < 0.050) & (ctx.z > m(1.1)) & (ctx.z < m(2.9))
        return paint(out, (w | d | t) & n, PANE)
    S = block(rot, snow, a, b, y0, y1, H, VM_W, None, floors=(), n=1, nside=0, shape=None, extra=f, **KW) + end_gables(rot, snow, a, b, y0, y1, H, m(1.6), VM_W, sheet_metal((130, 62, 56)), 0.018)

    def lift(x):
        return m(3.2) + m(0.8) * np.clip(1 - (np.abs(x - 0.70) - 0.16) / 0.05, 0, 1)

    def slab(p):
        z = lift(p[0] / TW)
        return np.maximum(sd_box(p, (0.03, ye - 0.01, 0), (0.97, ye + 0.115, m(9))), np.maximum(z - p[2] / ZW, p[2] / ZW - z - m(0.38)) * ZW * 0.5)
    S += [rot.solid(slab, mat=lambda ctx: np.where((ctx.n[:, 2] < -0.4)[:, None], np.array((150, 82, 62), float), flat(SLAB, 6)(ctx)), snow=True)]
    S += [rot.solid(box(x - 0.016, x + 0.016, ye + 0.070, ye + 0.100, 0, m(4.0)), mat=_granite()) for x in (0.57, 0.655, 0.745, 0.83)]
    return S + [letters(rot, 0.545, 0.86, ye + 0.100, m(4.35), m(5.3), (236, 234, 224), pitch=0.026)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------------ Okříšky
def okrisky(rot, snow):
    """Okříšky: a very big plain house of three storeys, white-grey roughcast, a red roof, at both ends a part with a flat gable to the track and to the street (photos Okříšky-nádraží2014; Railway station Okříšky, 2008)"""
    W, R, y0, y1, H = (222, 222, 216), tiles((170, 74, 60), dark=0.86), 0.38, 0.72, m(9.9)
    fl = ((m(1.1), m(2.7)), (m(4.3), m(5.9)), (m(7.4), m(9.0)))
    kw = dict(trim=(206, 206, 200), socle=(150, 142, 132), socle_z=m(0.6), floors=fl, w=0.036, shape=None, **KW)
    S = block(rot, snow, 0.05, 0.95, y0, y1, H, W, None, xs=tuple(0.335 + 0.066 * i for i in range(6)), nside=3, **kw) + end_gables(rot, snow, 0.05, 0.95, y0, y1, H, m(2.6), W, R, 0.020)
    for a, b in ((0.04, 0.30), (0.70, 0.96)):
        S += block(rot, snow, a, b, y0 - 0.022, y1 + 0.022, H, W, None, xs=((a + b) / 2 - 0.045, (a + b) / 2 + 0.045), nside=3, **kw) + cross_gable(rot, snow, a, b, y0 - 0.022, y1 + 0.022, H, m(2.4), flat(W, 4), R, 0.022)
    return S + [chimney(rot, x, 0.55, H + m(1.9), H + m(3.4), (170, 150, 136)) for x in (0.36, 0.50, 0.64)] + [track_board(rot, 0.36, 0.52, y0 - 0.004, m(3.1), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------- Kostelec u Jihlavy
def kostelec_house(rot, snow):
    """Kostelec u Jihlavy, the old light house: two storeys, a grey roof with a clipped gable across, along the track a low ochre part under a red roof (photo Kostelec u Jihlavy, nádraží, 2015 (01))"""
    from stations_regular import clipped_roof
    W, y0, y1, H = (232, 226, 208), 0.40, 0.76, m(6.8)
    kw = dict(trim=(196, 180, 150), socle=(154, 146, 134), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.48, 0.90, y0, y1, H, W, None, floors=((m(1.1), m(2.7)), (m(4.2), m(5.8))), n=3, w=0.044, nside=3, shape=None, **kw) + clipped_roof(rot, snow, 0.48, 0.90, y0, y1, H, m(3.6), flat(W, 4), sheet_metal((136, 134, 130)), over=0.030, at=0.56, depth=0.09)
    S += block(rot, snow, 0.07, 0.48, y0 + 0.02, y1 - 0.04, m(3.4), (222, 190, 120), None, floors=((m(1.0), m(2.6)),), n=4, w=0.044, nside=2, shape=None, **kw) + end_gables(rot, snow, 0.07, 0.50, y0 + 0.02, y1 - 0.04, m(3.4), m(1.7), (222, 190, 120), sheet_metal((164, 76, 64)), 0.020)
    S += track_roof(rot, 0.05, 0.52, y0 + 0.02, m(3.4), depth=0.10, sheet=(164, 76, 64), post=(120, 82, 60), n=5, drop=1.0)
    return S + [chimney(rot, 0.76, 0.60, H + m(2.0), H + m(4.2), (178, 112, 92))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def kostelec_hall(rot, snow):
    """Kostelec u Jihlavy, the hall of the 1950s in front of it: dark red clinker with a band of windows under a broad slab roof on steel posts that comes far forward to the tracks (photos Kostelec u Jihlavy, nádraží, 2015 (01) and 2025 (01))"""
    C, y0, y1, H = (138, 58, 48), 0.40, 0.76, m(3.6)

    def w(ctx):
        out = brick_rows(C)(ctx, flat(C, 7)(ctx))
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(1.2)) & (ctx.z < m(2.9)) & (np.mod(u, 0.075) > 0.012)
        d = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.72) < 0.050) & (ctx.z < m(2.7))
        return paint(paint(out, g, (236, 232, 220)), (g & (np.mod(u, 0.075) > 0.020) & (np.mod(u, 0.075) < 0.067) & (ctx.z > m(1.35)) & (ctx.z < m(2.75))) | d, PANE)
    S = [rot.solid(box(0.10, 0.90, y0, y1, 0, H), mat=w), rot.solid(box(0.06, 0.94, y0 - 0.20, y1 + 0.03, H, H + m(0.7)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((128, 126, 124), 7)(ctx), np.array((86, 82, 80), float)), snow=True)]
    S += [post(rot, x, y0 - 0.175, H, (196, 148, 74), 0.008) for x in (0.10, 0.30, 0.50, 0.70, 0.90)] + [rot.solid(box(0.30, 0.62, y0 - 0.19, y0 - 0.17, 0, m(1.1)), (204, 200, 192))]
    return S + [track_board(rot, 0.62, 0.84, y0 - 0.202, H - 0.2, H + m(0.75))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Křižanov
def krizanov_hall(rot, snow):
    """Křižanov, the way in of 2021: a low glass hall under a flat pale slab against a long wall of yellow-grey quarry stone (review page's Krizanov-2024-03_07, looked at only; the side to the tracks is assumed)"""
    def stone(ctx):
        out = flat((190, 172, 134), 20)(ctx)
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return np.where((((np.mod(ctx.z, m(0.45)) < 0.3) | (np.mod(u + 0.017 * np.floor(ctx.z / m(0.45)), 0.036) < 0.004)) & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], out - 30, out)

    def glass(ctx):
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        fr = (np.mod(u, 0.070) < 0.008) | (np.abs(ctx.z - m(2.6)) < 0.3)
        return np.where(fr[:, None], np.array((58, 62, 68), float), np.array((104, 122, 132), float) + 16 * (np.mod(u * 3 + ctx.z / 30, 0.4) < 0.12)[:, None])
    y0, y1, H = 0.42, 0.78, m(3.8)
    S = [rot.solid(box(0.0, 1.0, y0 - 0.02, y0 + 0.03, 0, m(4.8)), mat=stone, snow=True), rot.solid(box(0.36, 0.90, y0 + 0.03, y1, 0, H), mat=glass), rot.solid(box(0.10, 0.36, y0 + 0.03, y0 + 0.14, 0, m(2.8)), (188, 186, 180), snow=True)]
    S += [rot.solid(box(0.28, 0.95, y0 + 0.0, y1 + 0.06, H, H + m(0.75)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((178, 176, 170), 6)(ctx), np.array((216, 214, 206), float)), snow=True), post(rot, 0.31, y1 + 0.03, H, (206, 204, 198), 0.013)]
    return S + [track_board(rot, 0.10, 0.30, y0 - 0.022, m(3.5), m(4.4))] + [rot.solid(box(0.12, 0.30, y1, y1 + 0.02, m(0.4), m(0.6)), (152, 106, 72))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def krizanov_house(rot, snow):
    """Křižanov, the long pale house of four floors with balconies, a low grey roof (photo Křižanov, železniční stanice (2), June 2023)"""
    W, y0, y1, H = (232, 228, 216), 0.38, 0.72, m(11.6)
    fl = tuple((m(1.0 + 2.9 * i), m(2.4 + 2.9 * i)) for i in range(4))
    S = block(rot, snow, 0.05, 0.95, y0, y1, H, W, sheet_metal((128, 128, 128)), trim=(248, 248, 244), floors=fl, n=9, w=0.042, nside=2, shape="hip", rise=m(1.6), ridge=0.72, over=0.024, socle=(160, 154, 146), socle_z=m(0.6), **KW)
    for x in (0.20, 0.50, 0.80):
        for i in (1, 2, 3):
            z = m(0.7 + 2.9 * i)
            S += [rot.solid(box(x - 0.058, x + 0.058, y0 - 0.040, y0, z, z + m(0.2)), (206, 202, 194)), rot.solid(box(x - 0.058, x + 0.058, y0 - 0.042, y0 - 0.035, z + m(0.2), z + m(1.0)), (128, 136, 144))]
    return S + [chimney(rot, x, 0.55, H + m(0.8), H + m(2.4), (180, 172, 160)) for x in (0.34, 0.66)] + [track_board(rot, 0.41, 0.59, y0 - 0.004, m(2.6), m(3.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------- houses that differ in few things
def budejovice(rot, snow):
    """Moravské Budějovice: yellow-ochre with brown-orange corner strips, frames and bands, two storeys, at both ends a broader part, in the middle a small gable of boards, boards in the end gables (photo Overview of train station at 1. máje street in Moravské Budějovice, Třebíč District, April 2024)"""
    W, T, R, B_ = (228, 184, 112), (166, 88, 54), tiles((142, 84, 62), dark=0.86), planks((126, 80, 48))
    y0, y1, H = 0.38, 0.72, m(7.2)
    kw = dict(trim=T, socle=(164, 154, 142), socle_z=m(0.7), floors=((m(1.2), m(2.9)), (m(4.5), m(6.1))), shape=None, **KW)

    def ex(a, b, ya, yb):
        return strips(a, b, ya, yb, T, 0.014, ((m(3.7), 0.8), (H - m(0.25), 0.7)))
    S = block(rot, snow, 0.05, 0.95, y0, y1, H, W, None, xs=(0.31, 0.39, 0.61, 0.69), w=0.038, nside=3, extra=ex(0.05, 0.95, y0, y1), **kw) + end_gables(rot, snow, 0.05, 0.95, y0, y1, H, m(2.6), B_, R, 0.030)
    for a, b, d, r in ((0.04, 0.25, 0.024, None), (0.75, 0.96, 0.024, None), (0.43, 0.57, 0.030, m(2.0))):
        S += block(rot, snow, a, b, y0 - d, y1 + d, H, W, None, xs=((a + b) / 2 - 0.035, (a + b) / 2 + 0.035), w=0.034, nside=3 if r is None else 0, extra=ex(a, b, y0 - d, y1 + d), **kw)
        if r:
            S += cross_gable(rot, snow, a, b, y0 - d, y1 + d, H, r, B_, R, 0.026)
        else:
            S += [rot.solid(gable_roof(a - 0.03, b + 0.03, y0 - d - 0.03, y1 + d + 0.03, H - m(0.3), H + m(2.6) + 1.2, 1.6, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(a, b, y0 - d, y1 + d, H - 0.2, H + m(2.5), "x"), mat=B_)]
    return S + [chimney(rot, x, 0.55, H + m(1.9), H + m(3.5), (172, 96, 74)) for x in (0.34, 0.66)] + [track_board(rot, 0.41, 0.59, y0 - 0.034, m(3.2), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def chotebor(rot, snow):
    """Chotěboř: cream with ochre bands, two storeys, seven windows, a dark brown roof whose end gables are of boards, a brown veranda along the whole front (photos Chotěboř, nádraží 04 and 03, October 2026)"""
    W, T, D, R = (236, 212, 160), (246, 234, 204), (92, 62, 48), tiles((112, 74, 60), dark=0.86)
    a, b, y0, y1, H = 0.12, 0.88, 0.38, 0.72, m(7.3)
    S = block(rot, snow, a, b, y0, y1, H, W, None, trim=T, floors=((m(1.1), m(2.8)), (m(4.6), m(6.2))), n=7, w=0.042, nside=3, shape=None, socle=(146, 116, 92), socle_z=m(0.7), extra=strips(a, b, y0, y1, (204, 168, 110), 0.012, ((m(3.9), 0.6), (m(4.3), 0.4))), **KW)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.9), planks((118, 86, 66)), R, 0.036, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.55) - 0.022) < 0.014) & (np.abs(ctx.z - H - m(1.0)) < m(0.45)), (226, 220, 204)))
    S += track_roof(rot, a - 0.02, b + 0.02, y0, m(3.7), depth=0.13, sheet=(110, 78, 66), post=D, n=8, drop=1.6)
    return S + [chimney(rot, x, 0.55, H + m(2.0), H + m(3.7), (172, 100, 78)) for x in (0.34, 0.66)] + [track_board(rot, 0.41, 0.59, y0 - 0.132, m(2.7), m(3.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def bystrice(rot, snow):
    """Bystřice nad Pernštejnem: white above, the ground floor of orange-brown brick, a cross gable, a brown roof, along the track a lean-to on pale blue-grey lattice posts (review page's Bystrice-nad-Pern-2024-02_20 and _12, looked at only)"""
    W, B_, R = (240, 238, 230), (192, 118, 78), tiles((128, 84, 66), dark=0.86)
    y0, y1, H = 0.38, 0.72, m(7.0)

    def f(top_n, top_s):
        def g(ctx, out):
            low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < np.where(ctx.n[:, 1] > 0.7, top_s, top_n))
            body = np.linalg.norm(out - np.array(W, float), axis=1) < 40
            return np.where((low & body)[:, None], brick_rows(B_)(ctx, flat(B_, 8)(ctx)), out)
        return g
    kw = dict(trim=(224, 220, 210), floors=((m(1.1), m(2.8)), (m(4.5), m(6.0))), shape=None, extra=f(m(3.6), m(1.0)), **KW)
    S = block(rot, snow, 0.08, 0.92, y0, y1, H, W, None, xs=(0.15, 0.24, 0.33, 0.67, 0.76, 0.85), w=0.044, nside=2, **kw) + end_gables(rot, snow, 0.08, 0.92, y0, y1, H, m(3.0), W, R, 0.026)
    S += block(rot, snow, 0.38, 0.62, y0 - 0.026, y1 + 0.026, H + m(0.4), W, None, xs=(0.45, 0.55), w=0.044, nside=0, **kw) + cross_gable(rot, snow, 0.38, 0.62, y0 - 0.026, y1 + 0.026, H + m(0.4), m(2.8), flat(W, 4), R, 0.026)
    S += track_roof(rot, 0.06, 0.94, y0 - 0.026, m(3.8), depth=0.13, sheet=(134, 92, 74), post=(158, 176, 190), n=6, drop=1.2)
    return S + [chimney(rot, 0.26, 0.55, H + m(2.1), H + m(3.8), (180, 104, 82))] + [track_board(rot, 0.60, 0.80, y0 - 0.158, m(2.9), m(3.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def namest(rot, snow):
    """Náměšť nad Oslavou: strong yellow with pale strips, a gabled middle part of two storeys between one-storey wings, dark grey metal roofs, at the end a flat-roofed glazed signal room (photo Náměšť nad Oslavou, August 2015)"""
    W, T, R = (244, 206, 72), (250, 240, 200), sheet_metal((92, 98, 106))
    y0, y1, H = 0.38, 0.74, m(6.2)
    kw = dict(trim=T, socle=(168, 158, 142), socle_z=m(0.5), **KW)
    S = block(rot, snow, 0.70, 0.95, y0 + 0.03, y1 - 0.03, m(3.3), W, None, floors=((m(1.1), m(2.6)),), n=3, w=0.044, nside=2, shape=None, **kw) + end_gables(rot, snow, 0.62, 0.95, y0 + 0.03, y1 - 0.03, m(3.3), m(2.2), W, R, 0.024)
    S += block(rot, snow, 0.30, 0.70, y0 + 0.02, y1 - 0.02, H, W, None, floors=((m(1.1), m(2.7)), (m(4.2), m(5.6))), n=4, w=0.046, nside=2, shape=None, **kw) + end_gables(rot, snow, 0.30, 0.70, y0 + 0.02, y1 - 0.02, H, m(2.8), W, R, 0.028)
    S += block(rot, snow, 0.46, 0.68, y0 - 0.025, y1 + 0.025, H, W, None, floors=((m(1.1), m(2.7)), (m(4.6), m(6.1))), n=1, w=0.080, nside=0, shape=None, extra=strips(0.46, 0.68, y0 - 0.025, y1 + 0.025, T, 0.010), **kw) + cross_gable(rot, snow, 0.46, 0.68, y0 - 0.025, y1 + 0.025, H, m(2.6), flat(W, 4), R, 0.028)
    S += block(rot, snow, 0.05, 0.31, y0 - 0.02, y1 - 0.10, m(3.2), W, None, floors=((m(1.2), m(2.6)),), n=2, w=0.100, nside=2, shape=None, **kw) + [gutter(rot, 0.04, 0.32, y0 - 0.03, y1 - 0.09, m(3.1), m(0.35), T), flat_roof(rot, 0.04, 0.32, y0 - 0.03, y1 - 0.09, m(3.45) - 0.6, (150, 148, 142))]
    return S + [chimney(rot, 0.38, 0.56, H + m(1.8), H + m(3.4), (196, 190, 180))] + [track_board(rot, 0.48, 0.66, y0 - 0.029, m(3.1), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def starec(rot, snow):
    """Stařeč: yellow, two storeys, very long, in the middle a narrow part with a small boarded gable, a dark roof, beside it the low yellow signal room (photo Stařeč,železniční stanice, 2015)"""
    W, T, R = (226, 208, 120), (244, 236, 190), sheet_metal((104, 98, 94))
    y0, y1, H = 0.40, 0.72, m(7.0)
    kw = dict(trim=T, floors=((m(1.1), m(2.8)), (m(4.5), m(6.1))), shape=None, socle=(164, 152, 132), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.22, 0.98, y0, y1, H, W, None, xs=(0.27, 0.335, 0.40, 0.465, 0.735, 0.80, 0.865, 0.93), w=0.034, nside=3, extra=strips(0.22, 0.98, y0, y1, T, 0.010, ((m(3.8), 0.5),)), **kw) + end_gables(rot, snow, 0.22, 0.98, y0, y1, H, m(2.4), planks((122, 104, 84)), R, 0.026)
    S += block(rot, snow, 0.51, 0.69, y0 - 0.024, y1 + 0.024, H, (234, 200, 74), None, xs=(0.56, 0.64), w=0.034, nside=0, extra=strips(0.51, 0.69, y0 - 0.024, y1 + 0.024, T, 0.010, ((m(3.8), 0.5),)), **kw) + cross_gable(rot, snow, 0.51, 0.69, y0 - 0.024, y1 + 0.024, H, m(2.0), planks((122, 104, 84)), R, 0.022)
    S += block(rot, snow, 0.03, 0.20, y0 - 0.06, y0 + 0.14, m(3.0), (236, 214, 110), None, trim=T, floors=((m(1.3), m(2.4)),), n=2, w=0.060, nside=1, shape=None, socle=(170, 156, 134), socle_z=m(0.7), **KW) + [gutter(rot, 0.02, 0.21, y0 - 0.07, y0 + 0.15, m(2.9), m(0.3), (214, 196, 110)), flat_roof(rot, 0.02, 0.21, y0 - 0.07, y0 + 0.15, m(3.2) - 0.6, (140, 136, 128))]
    return S + [chimney(rot, x, 0.56, H + m(1.7), H + m(3.2), (214, 206, 190)) for x in (0.34, 0.46, 0.76, 0.88)] + [track_board(rot, 0.05, 0.18, y0 - 0.074, m(3.0), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def stare_hory(rot, snow):
    """Jihlava-Staré Hory: the low cream house of 2019 with rounded corners under a broad flat roof, round windows, a glazed waiting room in the middle (photo Zastávka Jihlava-Staré Hory 2019 -2)"""
    W, D, x0, x1, y0, y1, H = (232, 212, 158), (58, 60, 62), 0.16, 0.84, 0.36, 0.70, m(3.4)

    def rounded(xa, xb, ya, yb, r, z0, z1):
        def f(p):
            qx, qy = np.abs(p[0] / TW - (xa + xb) / 2) - (xb - xa) / 2 + r, np.abs(p[1] / TW - (ya + yb) / 2) - (yb - ya) / 2 + r
            d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
            return np.maximum(d * TW, np.maximum(z0 - p[2] / ZW, p[2] / ZW - z1) * ZW)
        return f

    def w(ctx):
        out = flat(W, 4)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        g = f & (np.abs(ctx.x - 0.46) < 0.12) & (ctx.z < m(2.9))
        out = paint(paint(out, g, D), g & (np.mod(ctx.x - 0.34, 0.060) > 0.008) & (np.abs(ctx.z - m(2.1)) > 0.3), (120, 136, 144))
        out = paint(out, f & (np.abs(ctx.x - 0.25) < 0.026) & (ctx.z < m(2.3)), (150, 118, 84))
        u = np.where(f, ctx.x - 0.72, ctx.y - 0.53)
        r = np.hypot(u * TW, (ctx.z - m(1.8)) * ZW)
        o = np.abs(ctx.n[:, 2]) < 0.5
        return paint(paint(out, o & (r < 4.6), D), o & (r < 3.4), (120, 136, 144))
    S = [rot.solid(rounded(x0, x1, y0, y1, 0.07, 0, H), mat=w), rot.solid(rounded(x0 - 0.05, x1 + 0.05, y0 - 0.06, y1 + 0.06, 0.12, H, H + m(0.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((176, 170, 156), 5)(ctx), np.array((226, 206, 150), float)), snow=True)]
    S += [rot.solid(box(x - 0.045, x + 0.045, y, y + 0.022, m(0.35), m(0.55)), (156, 104, 66)) for x in (0.25, 0.70) for y in (y0 - 0.05, y1 + 0.03)]
    return S + [letters(rot, 0.34, 0.60, y0 - 0.062, H + m(0.15), H + m(0.65), (110, 100, 78), pitch=0.018), letters(rot, 0.34, 0.60, y1 + 0.062, H + m(0.15), H + m(0.65), (110, 100, 78), pitch=0.018)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def pillar_hall(rot, snow):
    """The waiting halls of 1953 between Brno and Havlíčkův Brod: a long low hall, white-grey over a foot of granite, along the track an open porch behind a row of white pillars, a thin roof that is nearly flat, at one end a higher part (photos Ořechov, železniční stanice, 2019; Rožná-nádraží2013)"""
    W, y0, y1, H = (228, 226, 218), 0.34, 0.72, m(3.6)

    def wall(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        return np.where((s & (ctx.z < m(0.9)))[:, None], _granite((160, 146, 126))(ctx), out)
    S = block(rot, snow, 0.04, 0.70, y0 + 0.11, y1, H, W, None, trim=(244, 244, 240), floors=((m(1.2), m(2.6)),), n=6, w=0.052, nside=2, shape=None, extra=wall, doors=((0.42, 0.030, m(2.3)),), **KW)
    S += [rot.solid(box(0.02, 0.71, y0 - 0.01, y1 + 0.02, H, H + m(0.45)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((150, 148, 142), 6)(ctx), np.array((236, 234, 226), float)), snow=True)]
    S += [rot.solid(box(x - 0.010, x + 0.010, y0 + 0.004, y0 + 0.026, 0, H), (240, 240, 234)) for x in np.linspace(0.05, 0.66, 6)] + [rot.solid(box(0.05, 0.17, y0 + 0.006, y0 + 0.022, 0, m(0.9)), mat=_granite((160, 146, 126)))]
    S += block(rot, snow, 0.70, 0.96, y0 + 0.02, y1 + 0.02, m(6.0), W, None, trim=(244, 244, 240), floors=((m(1.2), m(2.6)), (m(3.9), m(5.3))), n=2, w=0.060, nside=2, shape=None, extra=wall, **KW) + [gutter(rot, 0.69, 0.97, y0 + 0.01, y1 + 0.03, m(5.9), m(0.35), (236, 234, 226)), flat_roof(rot, 0.69, 0.97, y0 + 0.01, y1 + 0.03, m(6.25) - 0.6, (142, 140, 134))]
    return S + [track_board(rot, 0.30, 0.48, y0 - 0.012, H - m(0.1), H + m(0.75))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------ bus stations
def trebic_hall(rot, snow):
    """Třebíč, the hall of the bus station to the square: low, white, flat-roofed, with a deep entrance and big blue letters on the roof (street view, looked at only)"""
    W, y0, y1, H = (240, 240, 236), 0.30, 0.76, m(4.4)

    def w(ctx):
        out = flat(W, 4)(ctx)
        s = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(1.0)) & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.090) > 0.014) & ((ctx.x < 0.34) | (ctx.x > 0.66))
        return paint(out, s, PANE)

    def back(ctx):
        out = flat((150, 156, 160), 4)(ctx)
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.mod(ctx.x, 0.056) > 0.008) & (ctx.z < m(3.2)), (92, 112, 122))
    S = [rot.solid(box(0.05, 0.36, y0, y1, 0, H), mat=w), rot.solid(box(0.64, 0.95, y0, y1, 0, H), mat=w), rot.solid(box(0.36, 0.64, y0 + 0.12, y1 - 0.12, 0, H), mat=back), rot.solid(box(0.03, 0.97, y0 - 0.02, y1 + 0.02, H - m(0.5), H + m(0.4)), W, snow=True), flat_roof(rot, 0.03, 0.97, y0 - 0.02, y1 + 0.02, H + m(0.4) - 0.3, (148, 146, 140))]
    return S + [letters(rot, 0.14, 0.86, y1 + 0.004, H + m(0.45), H + m(1.75), (36, 78, 176), pitch=0.030)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def trebic_house(rot, snow):
    """Třebíč, the house of the 1970s at the bus station: brown brick, the raised middle in beige panels with a wide entrance, TŘEBÍČ in blue letters on the roof, broad stairs with blue railings (photo Třebíč, autobusové nádraží, budova, September 2016)"""
    BR, BG, BL, y0, y1, H = (110, 72, 62), (224, 216, 194), (36, 78, 176), 0.30, 0.66, m(6.6)
    kw = dict(trim=(236, 234, 226), socle=(140, 134, 126), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, 0.04, 0.96, y0, y1, H, BR, None, floors=((m(1.2), m(2.7)), (m(4.2), m(5.8))), xs=(0.09, 0.17, 0.25, 0.75, 0.83, 0.91), w=0.056, nside=2, extra=brick_rows(BR), **kw) + [gutter(rot, 0.03, 0.97, y0 - 0.01, y1 + 0.01, H - 0.2, m(0.35), (206, 200, 186)), flat_roof(rot, 0.03, 0.97, y0 - 0.01, y1 + 0.01, H + m(0.35) - 0.6, (138, 136, 130))]

    def mid(ctx):
        out = flat(BG, 4)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = np.where((((np.mod(ctx.x, 0.10) < 0.004) | (np.abs(ctx.z - m(3.6)) < 0.2)) & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], out - 24, out)
        out = paint(out, f & (np.abs(ctx.x - 0.5) < 0.110) & (ctx.z > m(4.6)) & (ctx.z < m(6.2)) & (np.mod(ctx.x, 0.055) > 0.007), PANE)
        return paint(out, f & (np.abs(ctx.x - 0.5) < 0.140) & (ctx.z < m(3.1)) & (np.mod(ctx.x, 0.047) > 0.007), PANE)
    S += [rot.solid(box(0.32, 0.68, y0 - 0.03, y1 + 0.05, m(0.5), H + m(0.9)), mat=mid, snow=True), letters(rot, 0.41, 0.59, y1 + 0.03, H + m(0.95), H + m(2.0), BL, pitch=0.030)]
    for i in range(4):
        S.append(rot.solid(box(0.34, 0.66, y1 + 0.05, y1 + 0.14 - 0.022 * i, 0, m(0.15 + 0.15 * i)), (178, 174, 166), snow=True))
    S += [rot.solid(box(x - 0.003, x + 0.003, y1 + 0.05, y1 + 0.15, m(1.2), m(1.35)), BL) for x in (0.34, 0.5, 0.66)] + [rot.solid(box(x - 0.003, x + 0.003, y1 + 0.142, y1 + 0.15, 0, m(1.3)), BL) for x in (0.34, 0.5, 0.66)]
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


def jaromerice(rot, snow):
    """Jaroměřice nad Rokytnou, the small hall of the bus station: pale blue and white under a low dark grey roof with a raised middle that carries the town's name, at the end a wall of brown boards and a glass door, a slim dark glass shelter before it (photo Overview of bus station in Jaroměřice nad Rokytnou,
    Třebíč District, August 2019)"""
    BL, W, R, y0, y1, H = (166, 200, 228), (242, 242, 238), sheet_metal((96, 102, 108)), 0.30, 0.62, m(3.5)

    def f(ctx, out):
        v = np.abs(ctx.n[:, 2]) < 0.5
        out = paint(out, v & (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.x > 0.20) & (ctx.x < 0.72) & (np.linalg.norm(out - np.array(BL, float), axis=1) < 30), W)
        return np.where((v & (ctx.n[:, 0] > 0.7))[:, None], planks((150, 96, 62))(ctx), out)
    S = block(rot, snow, 0.07, 0.93, y0, y1, H, BL, None, trim=(214, 218, 220), floors=((m(0.9), m(2.6)),), xs=(0.14, 0.28, 0.40, 0.52, 0.64), w=0.076, nside=0, doors=((0.83, 0.055, m(2.7)),), door=(110, 124, 130), socle=(170, 166, 158), socle_z=m(0.4), shape=None, extra=f, **KW)
    S += [rot.solid(gable_roof(0.04, 0.96, y0 - 0.03, y1 + 0.03, H - 0.3, H + m(1.3), 1.4, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(box(0.20, 0.74, y0 + 0.02, y1 - 0.02, H, H + m(1.5)), W), rot.solid(gable_roof(0.18, 0.76, y0 - 0.005, y1 + 0.005, H + m(1.4), H + m(2.3), 1.4, "x"), mat=season_snow(R, snow, 0.5))]
    S += [letters(rot, 0.26, 0.68, y1 - 0.014, H + m(0.5), H + m(1.25), (44, 92, 176), pitch=0.022)]
    D = (52, 56, 60)
    S += [rot.solid(box(0.08, 0.66, 0.74, 0.88, m(2.7), m(2.9)), (70, 78, 84), glass=0.35), rot.solid(box(0.08, 0.66, 0.875, 0.885, m(2.6), m(3.0)), D), rot.solid(box(0.10, 0.64, 0.75, 0.756, m(0.3), m(2.6)), (178, 200, 208), glass=0.6)] + [rot.solid(box(x - 0.005, x + 0.005, y, y + 0.010, 0, m(2.8)), D) for x in (0.10, 0.28, 0.46, 0.64) for y in (0.748, 0.868)]
    return S + [rot.solid(box(x - 0.07, x + 0.07, 0.79, 0.815, m(0.4), m(0.55)), (166, 110, 70)) for x in (0.24, 0.50)] + apron(rot, 0.5, 0.5, (196, 172, 128), TRACK)


MODELS = {"vys_trebic_hall": trebic_hall, "vys_trebic_house": trebic_house, "vys_jaromerice": jaromerice, "vys_cerekev_middle": cerekev_middle, "vys_cerekev_end": cerekev_end, "vys_mezirici_block": mezirici_block, "vys_mezirici_canopy": mezirici_canopy, "vys_mezirici_hall": mezirici_hall, "vys_okrisky": okrisky, "vys_kostelec_house": kostelec_house,
          "vys_kostelec_hall": kostelec_hall, "vys_krizanov_hall": krizanov_hall, "vys_krizanov_house": krizanov_house, "vys_budejovice": budejovice, "vys_chotebor": chotebor, "vys_bystrice": bystrice, "vys_namest": namest, "vys_starec": starec,
          "vys_stare_hory": stare_hory, "reg_pillar_hall": pillar_hall}

"""More station buildings of the Kraj Vysočina (group StationsVYS), those that stand on the owner's map: Přibyslav, Pelhřimov, Ledeč nad Sázavou, Golčův Jeníkov, Okrouhlice. After the list of the Vysočina timetable session (registers/VYS/2026-12-22/stations.md,
orders 23, 30, 34, 44, 45) and the photographs on Wikimedia Commons named per model; vlakemjednoduse.cz was looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import end_gables
from stations_ulk2 import strips
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (174, 170, 160), (180, 176, 168), (84, 92, 100)
KW = dict(glass=PANE, frame=0.007, noise=4)


def pribyslav(rot, snow):
    """Přibyslav: a plain white house of two storeys with a red roof and a gable to each end, along the tracks a long flat grey-white canopy on blue posts with blue railings (photos Nádraží v rekonstrukci (Přibyslav) 3, January 2026; Přibyslav, nové nádraží, budova, 2014)"""
    W, B_, a, b, y0, y1, H = (244, 244, 240), (44, 92, 176), 0.04, 0.96, 0.40, 0.76, m(7.4)
    kw = dict(trim=(214, 216, 214), socle=(172, 168, 160), socle_z=m(0.5), **KW)
    S = block(rot, snow, a, b, y0, y1, H, W, None, floors=((m(1.1), m(2.8)), (m(4.9), m(6.2))), n=10, w=0.034, nside=2, shape=None, **kw) + end_gables(rot, snow, a, b, y0, y1, H, m(2.6), W, tiles((178, 78, 60), dark=0.86), 0.020)
    S += [rot.solid(box(0.0, 1.0, 0.200, y0 + 0.01, m(3.3), m(4.1)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((176, 178, 176), 5)(ctx), np.array((226, 228, 226), float)), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.232, 0.0085, 0, m(3.3)), B_) for x in np.linspace(0.08, 0.92, 6)]
    S += [rot.solid(box(0.04, 0.96, 0.196, 0.200, z, z + 0.4), B_) for z in (2.2, 4.0)] + [rot.solid(box(x - 0.003, x + 0.003, 0.195, 0.201, 0, 4.4), B_) for x in np.linspace(0.06, 0.94, 12)]
    return S + [chimney(rot, 0.30, 0.57, H + m(1.6), H + m(3.0), (178, 78, 60)), chimney(rot, 0.68, 0.57, H + m(1.6), H + m(3.0), (178, 78, 60)), track_board(rot, 0.62, 0.78, y0 - 0.004, m(5.2), m(6.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


PE, PE_G = (240, 232, 204), (196, 200, 202)


def _ribbed(ctx):
    return np.where((ctx.n[:, 2] > 0.5)[:, None], flat((144, 146, 146), 5)(ctx), np.where((np.mod(ctx.z, 1.0) < 0.36)[:, None], np.array((158, 164, 168), float), np.array(PE_G, float)))


def pelhrimov_hall(rot, snow):
    """Pelhřimov, the long low hall: pale yellow under a flat roof with an edge of grey corrugated metal, towards the block an open waiting place on posts (photo Pelhrimovnadrazi, June 2020)"""
    y0, y1, H = 0.32, 0.74, m(3.7)

    def w(ctx):
        out = flat(PE, 4)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        g = f & (((np.abs(ctx.x - 0.83) < 0.090) & (ctx.z > m(0.9)) & (ctx.z < m(2.7))) | ((np.abs(ctx.x - 0.58) < 0.050) & (ctx.z > m(1.8)) & (ctx.z < m(2.6))))
        out = paint(paint(out, g, (250, 250, 246)), g & (np.mod(ctx.x, 0.060) > 0.008) & (np.abs(ctx.z - m(1.8)) > 0.0), PANE)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.4)), (150, 144, 134))

    def back(ctx):
        out = flat((206, 196, 168), 4)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (np.mod(ctx.x, 0.16) > 0.045) & (ctx.z < m(2.8)) & (ctx.z > m(0.3))
        return paint(out, g, (92, 104, 110))
    S = [rot.solid(box(0.44, 0.97, y0, y1, 0, H), mat=w), rot.solid(box(0.0, 0.44, y0 + 0.13, y1, 0, H), mat=back), rot.solid(box(0.0, 0.985, y0 - 0.030, y1 + 0.020, H, H + m(1.0)), mat=_ribbed, snow=True)]
    S += [rot.solid(box(x - 0.008, x + 0.008, y0 - 0.006, y0 + 0.010, 0, H), (120, 124, 126)) for x in (0.32, 0.18, 0.04)] + [rot.solid(box(0.26, 0.38, y0 + 0.09, y0 + 0.11, m(0.4), m(0.55)), (150, 104, 70)), rot.solid(box(0.74, 0.90, y0 - 0.05, y0 - 0.03, m(0.4), m(0.55)), (150, 104, 70))]
    return S + [track_board(rot, 0.36, 0.54, y0 - 0.036, H - m(0.05), H + m(0.85)), board(rot, 0.46, 0.64, y1 + 0.026, H + m(0.05), H + m(0.9))] + apron(rot, 0.5, 0.5, STREET, (168, 164, 156))


def pelhrimov_block(rot, snow):
    """Pelhřimov, the block of three floors at the end of the hall, pale yellow, flat roof, windows in bands (the same photograph)"""
    y0, y1, H = 0.36, 0.80, m(10.4)

    def w(ctx):
        out = flat(PE, 4)(ctx)
        f, s = np.abs(ctx.n[:, 1]) > 0.7, np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(f, ctx.x, ctx.y)
        for z0 in (m(1.1), m(4.4), m(7.6)):
            g = s & (ctx.z > z0) & (ctx.z < z0 + m(1.6)) & np.where(f, (ctx.x > 0.38) & (ctx.x < 0.90) & (np.mod(ctx.x, 0.075) > 0.012), (np.abs(np.mod(ctx.y - 0.36, 0.146) - 0.073) < 0.036))
            out = paint(out, g, PANE)
            out = paint(out, g & (np.abs(ctx.z - z0 - m(0.8)) < 0.22), (246, 246, 242))
        return paint(out, s & (ctx.z < m(0.4)), (150, 144, 134))
    S = [rot.solid(box(0.30, 1.0, y0, y1, 0, H), mat=w), gutter(rot, 0.295, 1.0, y0 - 0.006, y1 + 0.006, H - 0.2, m(0.3), (176, 178, 176)), flat_roof(rot, 0.295, 1.0, y0 - 0.006, y1 + 0.006, H + m(0.3) - 0.6, (140, 138, 134))]
    S += [rot.solid(box(0.06, 0.30, 0.42, 0.72, 0, m(3.7)), mat=lambda ctx: paint(flat(PE, 4)(ctx), (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.18) < 0.07) & (ctx.z > m(1.0)) & (ctx.z < m(2.6)), PANE)), rot.solid(box(0.05, 0.30, 0.41, 0.73, m(3.7), m(4.3)), mat=_ribbed, snow=True)]
    return S + [track_board(rot, 0.74, 0.90, y0 - 0.004, m(6.3), m(7.2)), rot.solid(box(0.696, 0.70, 0.58, 0.584, H, H + m(2.4)), (150, 60, 54))] + apron(rot, 0.5, 0.5, STREET, (168, 164, 156))


def ledec(rot, snow):
    """Ledeč nad Sázavou: one storey, pink with cream corner strips, at both ends a part that turns its gable to the track, the right one, seen from the tracks, bigger, between them a lower middle with a veranda on dark red carved posts, orange-brown tiles (photo Ledeč nad Sázavou stanice, March 2023; vlakemjednoduse.cz, 2019)"""
    PK, CR, R, D = (238, 178, 188), (240, 226, 190), tiles((186, 104, 66), dark=0.86), (110, 50, 44)
    kw = dict(trim=(122, 70, 54), socle=(158, 142, 126), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.34, 0.72, 0.40, 0.72, m(4.0), (214, 140, 96), R, floors=((m(1.0), m(2.8)),), n=4, w=0.050, nside=0, shape="x", rise=m(2.8), over=0.0, **kw)
    for a, b, rise in ((0.69, 0.96, m(2.7)), (0.03, 0.37, m(3.4))):
        xc = (a + b) / 2

        def tri(ctx, out, xc=xc):
            for d in (-0.018, 0.018):
                out = paint(out, (np.abs(ctx.x - xc - d) < 0.010) & (np.abs(ctx.z - m(5.6)) < m(0.45)), PANE)
            return paint(out, (np.abs(ctx.x - xc) < 0.050) & (np.abs(ctx.z - m(4.45)) < m(0.28)), (248, 248, 240))
        S += block(rot, snow, a, b, 0.34, 0.78, m(4.2), PK, R, floors=((m(1.1), m(2.8)),), n=2, w=0.070, nside=3, shape="y", rise=rise, over=0.038, extra=strips(a, b, 0.34, 0.78, CR, 0.022), gable=tri, **kw)
    S += track_roof(rot, 0.36, 0.70, 0.40, m(3.6), depth=0.115, sheet=(178, 102, 66), post=D, n=4, drop=0.6) + [rot.solid(box(0.36, 0.70, 0.284, 0.292, m(2.7), m(3.0)), D)]
    return S + [chimney(rot, x, 0.56, m(6.2), m(8.4), (168, 92, 70)) for x in (0.44, 0.62)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def golcuv(rot, snow):
    """Golčův Jeníkov: red brick with pale stone bands and frames, two storeys, a low clipped roof with a row of chimneys, a boarded attic in the end (photo Nádraží Golčův Jeníkov, staniční budova, July 2024)"""
    B_, ST_, R, a, b, y0, y1, H = (128, 64, 52), (206, 178, 128), sheet_metal((92, 86, 84)), 0.05, 0.95, 0.38, 0.73, m(7.6)

    def f(ctx, out):
        s = np.abs(ctx.n[:, 2]) < 0.5
        out = np.where((s & (np.mod(ctx.z, 1.0) < 0.26))[:, None], out - 14, out)
        out = strips(a, b, y0, y1, ST_, 0.014, ((m(4.0), 0.6), (H - m(0.3), 0.6)))(ctx, out)
        return paint(out, seen(ctx, "N") & (np.abs(ctx.z - m(4.0)) < m(0.3)) & (np.abs(ctx.x - 0.5) < 0.10), (36, 66, 150))
    S = block(rot, snow, a, b, y0, y1, H, B_, None, trim=ST_, floors=((m(1.1), m(3.0)), (m(4.9), m(6.6))), n=9, w=0.040, nside=3, shape=None, socle=(170, 152, 126), socle_z=m(0.5), extra=f, **KW)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.3), (86, 60, 48), R, 0.034, lambda ctx, out: paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.555) - 0.045) < 0.020) & (np.abs(ctx.z - H - m(0.6)) < m(0.4)), (196, 200, 196)))
    return S + [chimney(rot, x, 0.555, H + m(1.8), H + m(3.4), (150, 84, 66)) for x in (0.16, 0.30, 0.44, 0.58, 0.72, 0.86)] + [track_board(rot, 0.41, 0.59, y0 - 0.004, m(3.5), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def signal_house(wall, trim, raised):
    def model(rot, snow):
        """The flat-roofed signal house beside an old station house: Golčův Jeníkov, grey, two storeys; Okrouhlice, white-grey with a raised block (photos Nádraží Golčův Jeníkov, staniční budova; Okrouhlice, nádraží (02))"""
        a, b, y0, y1, H = 0.10, 0.90, 0.36, 0.74, m(6.4)
        kw = dict(trim=(246, 246, 242), socle=(150, 146, 140), socle_z=m(0.5), **KW)
        lo = m(3.8) if raised else H
        S = block(rot, snow, a, b, y0, y1, lo, wall, None, floors=((m(1.2), m(2.7)),) + (() if raised else ((m(4.2), m(5.6)),)), n=5, w=0.062, nside=2, shape=None, **kw) + [gutter(rot, a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, lo - 0.2, m(0.35), trim), flat_roof(rot, a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, lo + m(0.35) - 0.6, (142, 140, 136))]
        if raised:
            c, d = 0.46, 0.84
            S += block(rot, snow, c, d, y0 - 0.02, y1 - 0.03, m(7.2), wall, None, floors=((m(4.6), m(6.2)),), n=3, w=0.080, nside=2, shape=None, **kw) + [gutter(rot, c - 0.012, d + 0.012, y0 - 0.032, y1 - 0.018, m(7.0), m(0.35), trim), flat_roof(rot, c - 0.012, d + 0.012, y0 - 0.032, y1 - 0.018, m(7.35) - 0.6, (142, 140, 136))]
        return S + [track_board(rot, 0.20, 0.38, y0 - 0.004, m(2.9), m(3.7))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def okrouhlice(rot, snow):
    """Okrouhlice, the tall old house behind the signal house: grey-ochre plaster, two storeys and a mansard with a row of dormers with half-timber, a brown roof edge (photo Okrouhlice, nádraží (02), February 2022, from the street)"""
    W, R, a, b, y0, y1, H = (206, 192, 158), tiles((124, 84, 66), dark=0.86), 0.08, 0.92, 0.36, 0.74, m(6.8)
    kw = dict(trim=(238, 234, 220), socle=(150, 140, 126), socle_z=m(0.6), **KW)
    S = block(rot, snow, a, b, y0, y1, H, W, None, floors=((m(1.1), m(2.8)), (m(4.4), m(6.0))), n=8, w=0.042, nside=3, shape=None, extra=strips(a, b, y0, y1, (222, 212, 184), 0.014, ((m(3.7), 0.5),)), **kw)

    def mansard(p):
        z = (p[2] / ZW - H) / m(2.8)
        s = 0.024 - 0.056 * np.clip(z, 0, 1)
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.8, np.maximum(-z, z - 1) * m(2.8) * ZW)
    S += [rot.solid(mansard, mat=season_snow(R, snow, 0.3))] + block(rot, snow, a + 0.034, b - 0.034, y0 + 0.034, y1 - 0.034, H + m(2.7), W, R, floors=(), n=1, nside=0, shape="hip", rise=m(1.4), ridge=0.6, over=0.006, noise=3)

    def dormer(ctx, x):
        out = np.where((np.mod(ctx.x - x + 0.045, 0.030) < 0.006)[:, None], np.array((98, 66, 50), float), np.array((226, 214, 182), float))
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < 0.022) & (ctx.z > H + m(0.7)) & (ctx.z < H + m(1.9)), PANE)
    for x in (0.20, 0.40, 0.60, 0.80):
        for y in (y0 + 0.02, y1 - 0.02):
            S += [rot.solid(box(x - 0.042, x + 0.042, y - 0.030, y + 0.030, H + m(0.3), H + m(2.3)), mat=lambda ctx, x=x: dormer(ctx, x)), rot.solid(gable_roof(x - 0.055, x + 0.055, y - 0.040, y + 0.040, H + m(2.1), H + m(3.4), 1.0, "y"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, x, 0.55, H + m(3.6), H + m(5.6), (164, 92, 70)) for x in (0.32, 0.68)] + apron(rot, 0.5, 0.5, STREET, TRACK)


MODELS = {"vys_pribyslav_house": pribyslav, "vys_pelhrimov_hall": pelhrimov_hall, "vys_pelhrimov_block": pelhrimov_block, "vys_ledec": ledec, "vys_golcuv": golcuv, "vys_golcuv_signal": signal_house((178, 182, 184), (120, 126, 130), False), "vys_okrouhlice_signal": signal_house((226, 226, 220), (150, 154, 154), True), "vys_okrouhlice": okrouhlice}

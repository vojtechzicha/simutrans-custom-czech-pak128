"""Everyday station houses of Czech country lines (group Stations) as 1x1 station extensions, on
stationkit.py: the one-storey house and its two-storey brother, both with a cross part whose gable looks
at the track, and the small flat-roofed halt building, each in the colours seen.

After the list of the Hradec timetable session of 2026-12-22 (stations_regular_rail.md, kinds 1-3, with the
footprints from OpenStreetMap) and the Wikimedia Commons photographs named per model. Frame of stations.py:
x along the track, street at large y, platforms at small y; seen from the platforms the gable is on the right.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter, row
from stations_pak import track_board
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK = (164, 158, 148), (160, 152, 140)
PANE = (92, 106, 118)
ANTHRACITE, REDBROWN, BROWN = (74, 78, 86), (150, 78, 66), (118, 82, 68)


def attic(c, z, col=PANE, trim=(248, 248, 244), w=0.022, h=m(0.8)):
    """the little window in a gable"""
    def f(ctx, out):
        on = (np.abs(ctx.n[:, 1]) > 0.7)
        out = paint(out, on & (np.abs(ctx.x - c) < w + 0.007) & (np.abs(ctx.z - z) < h / 2 + 0.7), trim)
        return paint(out, on & (np.abs(ctx.x - c) < w) & (np.abs(ctx.z - z) < h / 2), col)
    return f


def end_gables(rot, snow, x0, x1, y0, y1, H, rise, wall, roof, over=0.032, extra=None):
    """a gable roof along the building whose end triangles are wall (block()'s own are roof)"""
    def tri(ctx):
        out = flat(wall, 6)(ctx) if not callable(wall) else wall(ctx)
        return out if extra is None else extra(ctx, out)
    return [rot.solid(gable_prism(x0, x1, y0, y1, H - 0.2, H + rise - 0.6, "x"), mat=tri),
            rot.solid(gable_roof(x0 - over, x1 + over, y0 - over, y1 + over, H - rise * over / ((y1 - y0) / 2), H + rise + 1.0, 1.6, "x"),
                      mat=season_snow(roof, snow, 0.5))]


def side_attic(c, z, col=PANE, trim=(248, 248, 244), w=0.024, h=m(0.8)):
    """the little window in an end gable"""
    def f(ctx, out):
        on = np.abs(ctx.n[:, 0]) > 0.7
        out = paint(out, on & (np.abs(ctx.y - c) < w + 0.007) & (np.abs(ctx.z - z) < h / 2 + 0.7), trim)
        return paint(out, on & (np.abs(ctx.y - c) < w) & (np.abs(ctx.z - z) < h / 2), col)
    return f


def one_storey(wall, roof, trim, veranda=None, socle=(150, 142, 130), chim=(172, 92, 72)):
    def model(rot, snow):
        """One storey, L-shaped: a long low wing along the track under a gable roof that comes far forward over the
        platform, on turned posts or on brackets, and at its end the cross part with its gable to the track, a grey
        stone plinth, one chimney (photos Janovice u Trutnova, 2026; Moravsky Karlov nadrazi; Radvanice v Čechách;
        Městečko Trnávka, nádraží (1))"""
        y0, y1, H = 0.32, 0.68, m(3.6)
        win = ((m(1.0), m(2.5)),)

        def doors(ctx, out):
            n = seen(ctx, "N")
            out = paint(out, n & (np.abs(ctx.x - 0.84) < 0.026) & (ctx.z < m(2.5)), (54, 56, 60))
            out = paint(out, n & (np.abs(ctx.x - 0.50) < 0.024) & (ctx.z < m(2.5)), (246, 246, 244))
            return paint(out, n & (np.abs(ctx.x - 0.67) < 0.034) & (ctx.z > m(1.3)) & (ctx.z < m(2.1)), (222, 226, 228))
        S = block(rot, snow, 0.34, 0.95, y0, y1, H, wall, roof, trim=trim, glass=PANE, floors=win, xs=(0.46, 0.62, 0.78), w=0.050, nside=1, back=False,
                  socle=socle, socle_z=m(0.5), shape=None, extra=doors)
        S += end_gables(rot, snow, 0.20, 0.95, y0, y1, H, m(2.9), wall, roof, 0.030, side_attic(0.5, H + m(1.0), trim=trim))
        S += block(rot, snow, 0.07, 0.37, y0 - 0.07, y1 + 0.04, H + m(0.3), wall, roof, trim=trim, glass=PANE, floors=win, xs=(0.155, 0.285), w=0.044, nside=2,
                   socle=socle, socle_z=m(0.5), shape="y", rise=m(2.7), over=0.034, gable=attic(0.22, H + m(1.2), trim=trim))
        S.append(chimney(rot, 0.60, 0.48, m(5.4), m(7.8), chim))
        col = roof_colour[id(roof)]
        if veranda:
            S += track_roof(rot, 0.37, 0.97, y0, m(3.4), depth=0.15, sheet=col, post=veranda, n=3, drop=1.6)
            S.append(track_board(rot, 0.42, 0.60, y0 - 0.150, m(2.7), m(3.4)))
        else:
            S += track_roof(rot, 0.37, 0.97, y0, m(3.5), depth=0.075, sheet=col, post=col, n=0, drop=1.0)
            S.append(track_board(rot, 0.13, 0.31, y0 - 0.071, m(3.0), m(3.7)))
        S.append(rot.solid(box(0.60, 0.74, y0 - 0.045, y0 - 0.020, m(0.35), m(0.55)), (120, 82, 58)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def two_storey(wall, roof, trim, veranda=None, brick=False, socle=(182, 170, 144)):
    def model(rot, snow):
        """The larger brother: a two-storey wing of three axes with its eaves to the track and at its end a cross part half
        a storey higher whose gable looks at the track, a small attic window in it, a thin band between the floors,
        corner strips, low roofs with wide eaves (photos Třebechovice pod Orebem staniční budova (2023); Týniště nad
        Orlicí, 2022; Potštejn, budova nádraží; Police nad Metují (2025))"""
        y0, y1, H = 0.28, 0.72, m(7.2)
        fl = ((m(1.0), m(2.8)), (m(4.7), m(6.3)))
        band = ((m(3.7), m(4.1), trim),) + (((m(6.7), m(7.2), trim),) if brick else ())

        def corners(xa, xb):
            def f(ctx, out):
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), 9)
                blocks = np.ones(ctx.z.size, bool) if brick else np.mod(ctx.z, m(0.8)) < m(0.55)
                out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.018) & blocks & ((ctx.z < m(4.0)) | brick), trim)
                n = seen(ctx, "N")
                for c in ((0.46, 0.78) if xb > 0.9 else ()):
                    out = paint(out, n & (np.abs(ctx.x - c) < 0.026) & (ctx.z < m(2.8)), (236, 236, 232))
                return out
            return f
        S = block(rot, snow, 0.36, 0.95, y0, y1, H, wall, roof, trim=trim, glass=PANE, floors=fl, xs=(0.46, 0.62, 0.78), w=0.050, nside=2, socle=socle,
                  socle_z=m(0.6), bands=band, shape=None, extra=corners(0.36, 0.95))
        S += end_gables(rot, snow, 0.22, 0.95, y0, y1, H, m(2.6), wall, roof, 0.040, side_attic(0.5, H + m(1.0), trim=trim))
        S += block(rot, snow, 0.08, 0.38, y0 - 0.04, y1 + 0.04, H + m(1.1), wall, roof, trim=trim, glass=PANE, floors=fl, xs=(0.165, 0.295), w=0.046, nside=2,
                   socle=socle, socle_z=m(0.6), bands=band, shape="y", rise=m(2.4), over=0.042, gable=attic(0.23, H + m(1.7), trim=trim, w=0.030, h=m(0.9)),
                   extra=corners(0.08, 0.38))
        S.append(chimney(rot, 0.66, 0.48, m(9), m(11.6), (176, 96, 74)))
        if veranda:
            S += track_roof(rot, 0.10, 0.98, y0 - 0.02, m(4.0), depth=0.14, sheet=(136, 140, 142), post=veranda, n=5, drop=0.8)
            S.append(track_board(rot, 0.14, 0.32, y0 - 0.162, m(3.9), m(4.8)))
        else:
            S.append(track_board(rot, 0.13, 0.33, y0 - 0.041, m(3.5), m(4.4)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def halt(wall, fascia, rim, corner=False):
    def model(rot, snow):
        """The small halt building: a plain rendered box, a flat roof that comes forward over the platform side with a
        thick edge, a door and small windows or an open corner with a bench, the blue board on the wall (photos
        Prosečné, železniční zastávka; Lovčice obec; Plchůvky, železniční stanice)"""
        x0, x1, y0, y1, H = 0.24, 0.76, 0.34, 0.62, m(3.1)

        def mat(ctx):
            out = flat(wall, 9)(ctx)
            n, s = seen(ctx, "N"), seen(ctx, "S")
            if corner:
                out = paint(out, n & (ctx.x > 0.30) & (ctx.x < 0.52) & (ctx.z < m(2.3)), (74, 70, 64))
                out = paint(out, n & (np.abs(ctx.x - 0.41) < 0.006) & (ctx.z < m(2.3)), tuple(int(v * 0.8) for v in wall))
                out = paint(out, n & (np.abs(ctx.x - 0.64) < 0.03) & (ctx.z > m(1.1)) & (ctx.z < m(2.1)), PANE)
            else:
                for c in (0.315, 0.565, 0.695):
                    out = paint(out, n & (np.abs(ctx.x - c) < 0.027) & (ctx.z > m(1.0)) & (ctx.z < m(2.2)), (62, 62, 62))
                out = paint(out, n & (np.abs(ctx.x - 0.632) < 0.023) & (ctx.z < m(2.3)), (56, 52, 50))
                out = paint(out, n & (np.abs(ctx.x - 0.44) < 0.034) & (ctx.z > m(1.0)) & (ctx.z < m(1.9)), (222, 226, 222))
            for c in (0.36, 0.60):
                out = paint(out, s & (np.abs(ctx.x - c) < 0.040) & (ctx.z > m(1.2)) & (ctx.z < m(2.1)), (246, 246, 242))
                out = paint(out, s & (np.abs(ctx.x - c) < 0.033) & (ctx.z > m(1.3)) & (ctx.z < m(2.0)), PANE)
            return out
        return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat),
                rot.solid(box(x0 - 0.02, x1 + 0.02, y0 - 0.075, y1 + 0.02, H, H + m(0.42)), fascia, snow=True),
                rot.solid(box(x0 - 0.024, x1 + 0.024, y0 - 0.079, y1 + 0.024, H + m(0.42), H + m(0.55)), rim, snow=True),
                rot.solid(box(x0 - 0.010, x1 + 0.010, y0 - 0.065, y1 + 0.010, H + m(0.55), H + m(0.60)), (138, 136, 132), snow=True),
                track_board(rot, 0.54, 0.72, y0 - 0.001 if not corner else y0 - 0.001, m(2.35), m(3.0)),
                rot.solid(box(0.30, 0.44, y0 - 0.050, y0 - 0.026, m(0.35), m(0.55)), (120, 82, 58))] + apron(rot, y0, y1, STREET, TRACK)
    return model


def plain_block(wall, roof, trim, gable, kind="render", veranda=None):
    def model(rot, snow):
        """Kind 12, the plain two-storey block: four axes, two on the ends, a band between the floors, a low gable roof with
        wide eaves, the gable often faced with brown boards; rendered with sandstone frames, of red brick with stone
        corners, or of dark red sandstone blocks (photos Butoves, Staniční budova; Kostelec nad Orlicí - train station
        (2026); Nová Paka train station 1)"""
        x0, x1, y0, y1, H = 0.15, 0.85, 0.27, 0.73, m(7.4)

        def extra(ctx, out):
            w = np.abs(ctx.n[:, 2]) < 0.5
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
            body = np.linalg.norm(out - np.array(wall, float), axis=1) < 24
            if kind == "stone":
                row_ = np.floor(ctx.z / m(0.42))
                j = (np.mod(ctx.z, m(0.42)) < 0.35) | (np.mod(s + 0.021 * np.mod(row_, 2), 0.042) < 0.005)
                out = np.where((w & body)[:, None], out + (np.mod(row_ * 7 + np.floor((s + 0.021 * np.mod(row_, 2)) / 0.042) * 5, 9)[:, None] - 4) * 1.8, out)
                out = np.where((w & body & j)[:, None], out + 15, out)
            elif kind == "brick":
                out = np.where((w & body & (np.mod(ctx.z, m(0.30)) < 0.4))[:, None], out + 14, out)
            ed = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - x0), np.abs(ctx.x - x1)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
            if kind != "stone":
                out = paint(out, w & (ed < 0.020) & (np.mod(ctx.z, m(0.8)) < m(0.55)), trim)
            n = seen(ctx, "N")
            for c in (0.235, 0.59):
                out = paint(out, n & (np.abs(ctx.x - c) < 0.028) & (ctx.z < m(2.8)), (238, 238, 234))
            return out
        S = block(rot, snow, x0, x1, y0, y1, H, wall, roof, trim=trim, glass=PANE, floors=((m(1.0), m(2.8)), (m(4.6), m(6.3))), n=4, nside=2, w=0.050,
                  socle=(188, 174, 146), socle_z=m(0.7), bands=((m(3.7), m(4.1), trim),), shape=None, extra=extra)
        S += end_gables(rot, snow, x0, x1, y0, y1, H, m(2.9), gable, roof, 0.045, side_attic(0.5, H + m(1.1), trim=trim))
        S += [chimney(rot, 0.38, 0.47, H + m(1.6), H + m(4.2), (190, 150, 126)), chimney(rot, 0.64, 0.47, H + m(1.6), H + m(4.2), (190, 150, 126))]
        if veranda:
            S += track_roof(rot, 0.12, 0.88, y0, m(3.8), depth=0.15, sheet=(116, 92, 84), post=veranda, n=4, drop=1.0)
            S.append(track_board(rot, 0.36, 0.62, y0 - 0.152, m(3.0), m(3.8)))
        else:
            S.append(track_board(rot, 0.34, 0.54, y0 - 0.001, m(3.4), m(4.2)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def twin_gables(wall, roof, trim, corner=None, stripes=(), veranda=None, vroof=(104, 108, 112), belt=None):
    def model(rot, snow):
        """Kind 13, symmetrical: a two-storey middle of four axes between two higher end parts that turn their gables to
        the track, small windows in the gables, often a veranda along the whole ground floor (photos Předměřice nad
        Labem; Hrochův-Týnec-nádraží2025; Česká Skalice - nádraží (stav listopad 2024))"""
        y0, y1, H, E = 0.30, 0.72, m(7.2), m(8.8)
        fl = ((m(1.0), m(2.7)), (m(4.5), m(6.1)))
        bands = tuple(stripes) or ((m(3.6), m(4.0), trim),)
        if belt:
            bands = bands + ((m(6.5), m(6.9), belt),)

        def edges(xa, xb):
            def f(ctx, out):
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), 9)
                return out if corner is None else paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.017), corner)
            return f

        def mid(ctx, out):
            n = seen(ctx, "N")
            for c in (0.395, 0.605):
                out = paint(out, n & (np.abs(ctx.x - c) < 0.022) & (ctx.z < m(2.7)), (112, 54, 46))
            return out
        S = block(rot, snow, 0.28, 0.72, y0, y1, H, wall, roof, trim=trim, glass=PANE, floors=fl, xs=(0.355, 0.45, 0.55, 0.645), nside=0, w=0.040,
                  socle=trim, socle_z=m(0.7), bands=bands, rise=m(2.8), over=0.02, extra=mid)
        for c in (0.18, 0.82):
            S += block(rot, snow, c - 0.13, c + 0.13, y0 - 0.04, y1 + 0.04, E, wall, roof, trim=trim, glass=PANE, floors=fl + ((m(7.3), m(8.4)),),
                       xs=(c - 0.055, c + 0.055), nside=2, w=0.040, socle=trim, socle_z=m(0.7), bands=bands, shape="y", rise=m(2.5), over=0.036,
                       gable=attic(c, E + m(1.0), trim=trim, w=0.018, h=m(0.6)), extra=edges(c - 0.13, c + 0.13))
        S.append(chimney(rot, 0.50, 0.50, m(8.6), m(11.2), (180, 96, 74)))
        if veranda:
            S += track_roof(rot, 0.05, 0.95, y0 - 0.04, m(3.9), depth=0.14, sheet=vroof, post=veranda, n=6, drop=1.2)
            S.append(track_board(rot, 0.40, 0.60, y0 - 0.182, m(3.0), m(3.8)))
        else:
            S.append(track_board(rot, 0.40, 0.60, y0 - 0.001, m(3.3), m(4.1)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def middle_gable(wall, roof, trim, wings=True, veranda=None, quoins=True):
    def model(rot, snow):
        """Kind 15 of the middle size: the middle of the front stands forward and ends in a broad gable to the track, two
        storeys and a third in the gable, low wings or a flat veranda (photos Železniční stanice Litomyšl (srpen 2022);
        Doudleby nad Orlicí (listopad 2026))"""
        y0, y1, H, G = 0.32, 0.70, m(7.2), m(8.4)
        fl = ((m(1.0), m(2.8)), (m(4.6), m(6.2)))

        def q(xa, xb):
            def f(ctx, out):
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), 9)
                return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.019) & ((np.mod(ctx.z, m(0.9)) < m(0.7)) | (not quoins)), trim)
            return f
        S = block(rot, snow, 0.20, 0.80, y0, y1, H, wall, roof, trim=(248, 248, 244), glass=PANE, floors=fl, xs=(0.275, 0.725), nside=2, w=0.044,
                  socle=(176, 166, 148), socle_z=m(0.6), bands=((m(3.7), m(4.0), trim),), shape=None, extra=q(0.20, 0.80))
        S += end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(2.8), wall, roof, 0.032, side_attic(0.51, H + m(1.1)))
        S += block(rot, snow, 0.355, 0.645, y0 - 0.05, y1 + 0.05, G, wall, roof, trim=(248, 248, 244), glass=PANE, floors=fl + ((m(7.4), m(8.7)),),
                   xs=(0.445, 0.555), nside=0, w=0.040, socle=(176, 166, 148), socle_z=m(0.6), bands=((m(3.7), m(4.0), trim),), shape="y", rise=m(3.0),
                   over=0.036, extra=q(0.355, 0.645), doors=((0.50, 0.04, m(2.6)),))
        if wings:
            for a, b in ((0.03, 0.20), (0.80, 0.97)):
                S += block(rot, snow, a, b, y0 + 0.03, y1 - 0.03, m(3.7), wall, roof, trim=(248, 248, 244), glass=PANE, floors=((m(1.0), m(2.5)),), n=1,
                           nside=1, w=0.05, socle=(176, 166, 148), socle_z=m(0.6), rise=m(1.8), over=0.022)
        S.append(chimney(rot, 0.29, 0.50, m(9), m(11.8), (168, 96, 76)))
        if veranda:
            S += track_roof(rot, 0.10, 0.90, y0 - 0.05, m(4.0), depth=0.13, sheet=(96, 100, 106), post=veranda, n=5, drop=0.6)
        S.append(track_board(rot, 0.40, 0.60, y0 - (0.182 if veranda else 0.051), m(3.0) if veranda else m(3.4), m(3.8) if veranda else m(4.2)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def brick_rows(base, d=8):
    """rows of bricks on what still has the wall's own colour"""
    def f(ctx, out):
        body = (np.abs(ctx.n[:, 2]) < 0.5) & (np.linalg.norm(out - np.array(base, float), axis=1) < 24)
        return np.where((body & (np.mod(ctx.z, 0.9) < 0.26))[:, None], out + d, out)
    return f


def boarded_gable(rot, snow, B=(128, 44, 50), Q=(236, 212, 156), Y=(206, 156, 84), T=(92, 46, 44), roof=None):
    """Kind 15 in dark wine-red brick with cream and ochre corner blocks, the middle gable clad in ochre boards with dark red timber framing: the houses
    of 1888 along Horažďovice - Klatovy - Domažlice (Běšiny and Pocinovice in the Plzeňský kraj's presentation of September 2025)"""
    roof = roof or _roofs[ANTHRACITE]
    y0, y1, H, G = 0.32, 0.70, m(7.2), m(7.8)
    fl = ((m(1.2), m(2.9)), (m(4.6), m(6.2)))

    def q(xa, xb, side):
        def f(ctx, out):
            out = brick_rows(B)(ctx, out)
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)) if side else 9)
            return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.018) & (np.mod(ctx.z, m(0.9)) < m(0.62)) & (ctx.z > m(0.9)), Q)
        return f

    def wood(ctx, out):
        out = flat(Y, 6)(ctx)
        out = paint(out, (np.mod(ctx.x - 0.315, 0.058) < 0.010) | (np.mod(ctx.z - G, m(1.3)) < 0.9), T)
        w = (np.abs(ctx.z - G - m(1.2)) < m(0.55)) & (np.abs(ctx.x - 0.5) < 0.036) & (np.abs(ctx.n[:, 1]) > 0.7)
        return paint(paint(out, w, (244, 244, 240)), w & (np.abs(np.abs(ctx.x - 0.5) - 0.017) < 0.011) & (np.abs(ctx.z - G - m(1.2)) < m(0.4)), PANE)
    S = block(rot, snow, 0.12, 0.88, y0, y1, H, B, roof, trim=(246, 244, 238), glass=PANE, floors=fl, xs=(0.17, 0.26, 0.74, 0.83), nside=2, w=0.044, socle=(150, 140, 126), socle_z=m(0.9),
              bands=((m(3.8), m(4.1), (232, 222, 196)),), shape=None, extra=q(0.12, 0.88, True))
    S += end_gables(rot, snow, 0.12, 0.88, y0, y1, H, m(2.8), B, roof, 0.036, side_attic(0.51, H + m(1.0)))
    S += block(rot, snow, 0.315, 0.685, y0 - 0.04, y1 + 0.04, G, B, roof, trim=(246, 244, 238), glass=PANE, floors=fl, xs=(0.42, 0.58), nside=0, w=0.044, socle=(150, 140, 126), socle_z=m(0.9),
               bands=((m(3.8), m(4.1), (232, 222, 196)),), shape="y", rise=m(2.7), over=0.044, extra=q(0.315, 0.685, False), gable=wood)
    S += [track_board(rot, 0.41, 0.59, y0 - 0.041, m(3.4), m(4.2)), chimney(rot, 0.26, 0.51, m(8.6), m(11.0), (150, 60, 56)), chimney(rot, 0.74, 0.51, m(8.6), m(11.0), (150, 60, 56))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def brick_gable(brick, quoin, roof, passage):
    def model(rot, snow):
        """Kind 15, small, in brick: one storey with an attic, a narrow two-storey middle with a steep gable to the track, corner blocks and window arches in another
        colour, a plinth of grey stone (photos Kdyne Bahnhof; Luby u Klatov - nádraží)"""
        y0, y1, H, G = 0.33, 0.68, m(4.6), m(6.6)

        def q(xa, xb, side):
            def f(ctx, out):
                out = brick_rows(brick)(ctx, out)
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)) if side else 9)
                out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.020) & (np.mod(ctx.z, m(0.9)) < m(0.62)) & (ctx.z > m(1.0)), quoin)
                return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(4.0)) < 0.7), (214, 216, 218))
            return f
        kw = dict(trim=quoin, glass=(196, 204, 210), socle=(150, 144, 136), socle_z=m(1.0), frame=0.012, mullion=0.005)
        S = block(rot, snow, 0.14, 0.86, y0, y1, H, brick, roof, floors=((m(1.2), m(2.9)),), xs=(0.23, 0.77), nside=1, w=0.056, shape=None, extra=q(0.14, 0.86, True), **kw)
        S += end_gables(rot, snow, 0.14, 0.86, y0, y1, H, m(3.0), brick, roof, 0.036, side_attic(0.505, H + m(0.9)))
        S += block(rot, snow, 0.36, 0.64, y0 - 0.045, y1 + 0.045, G, brick, roof, floors=((m(1.2), m(2.9)), (m(4.9), m(6.3))), xs=(0.50,), nside=0, w=0.060, shape="y", rise=m(3.4), over=0.044, extra=q(0.36, 0.64, False), **kw)
        if passage:                                     # the glazed passage with its little pavilion
            S += block(rot, snow, 0.02, 0.14, y0 + 0.05, y1 - 0.05, m(3.2), brick, roof, floors=((m(1.1), m(2.5)),), n=1, nside=1, w=0.050, shape="y", rise=m(1.8), over=0.026, extra=q(0.02, 0.14, False), **kw)
        S += [track_board(rot, 0.41, 0.59, y0 - 0.046, m(3.4), m(4.2)), chimney(rot, 0.72, 0.5, m(6.4), m(8.8), (150, 72, 60))]
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def small_gable(rot, snow, wall=(178, 174, 160), roof=None, white=(246, 246, 244), strips=False):
    """Kind 15, the small size: one storey and an attic in the broad middle gable, grey render, a brown wooden goods shed at
    its side (photo Cerekvice nad Loučnou, železniční stanice)"""
    roof = roof or _roofs[(98, 94, 94)]
    y0, y1 = 0.32, 0.70

    def edge(xa, xb):                                         # white strips at the corners
        def f(ctx, out):
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
            return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.018), white)
        return f if strips else None
    S = block(rot, snow, 0.05, 0.72, y0, y1, m(4.4), wall, roof, trim=white, glass=PANE, floors=((m(1.0), m(2.8)),), xs=(0.125, 0.645), nside=2, w=0.052,
              socle=(150, 144, 132), socle_z=m(0.5), shape=None, extra=edge(0.05, 0.72))
    S += end_gables(rot, snow, 0.05, 0.72, y0, y1, m(4.4), m(2.8), wall, roof, 0.032)
    S += block(rot, snow, 0.215, 0.555, y0 - 0.045, y1 + 0.045, m(5.6), wall, roof, trim=white, glass=PANE, floors=((m(1.0), m(2.8)), (m(4.4), m(5.8))),
               xs=(0.325, 0.445), nside=0, w=0.050, socle=(150, 144, 132), socle_z=m(0.5), shape="y", rise=m(2.8), over=0.038, doors=((0.385, 0.04, m(2.5)),),
               extra=edge(0.215, 0.555))

    def boards(ctx):
        out = flat((92, 68, 56), 8)(ctx)
        return np.where((np.mod(ctx.x + ctx.y, 0.022) < 0.005)[:, None], out - 16, out)
    S.append(rot.solid(box(0.74, 0.96, y0 + 0.06, y1 - 0.06, 0, m(3.0)), mat=boards))
    S += end_gables(rot, snow, 0.74, 0.96, y0 + 0.06, y1 - 0.06, m(3.0), m(1.8), (92, 68, 56), roof, 0.028)
    S += [track_board(rot, 0.30, 0.47, y0 - 0.046, m(3.2), m(4.0)), chimney(rot, 0.62, 0.50, m(6), m(8.4), (120, 100, 92))]
    return S + apron(rot, y0, y1, STREET, TRACK)


def big_gable(rot, snow):
    """Kind 15, the big size: nine axes, a three-axis gable with a round window, light walls in red frames, corners and
    bands, a red roof and the red veranda (photo Opočno pod Orlickými Horami, Staniční budova (listopad 2026))"""
    wall, red, roof = (222, 224, 230), (164, 72, 60), _roofs[(178, 84, 80)]
    y0, y1, H = 0.32, 0.70, m(7.2)
    fl = ((m(0.9), m(2.8)), (m(4.6), m(6.2)))

    def q(xa, xb):
        def f(ctx, out):
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), 9)
            return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.017), red)
        return f

    def rose(ctx, out):
        d = np.hypot((ctx.x - 0.5) * 64, ctx.z - (H + m(1.3)))
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, f & (d < 3.0), red)
        return paint(out, f & (d < 1.9), PANE)
    S = block(rot, snow, 0.02, 0.98, y0, y1, H, wall, roof, trim=red, glass=PANE, floors=fl, xs=(0.075, 0.17, 0.265, 0.735, 0.83, 0.925), nside=2, w=0.036,
              socle=(196, 190, 178), socle_z=m(0.5), bands=((m(3.7), m(4.1), red), (m(6.8), m(7.2), red)), shape=None, extra=q(0.02, 0.98))
    S += end_gables(rot, snow, 0.02, 0.98, y0, y1, H, m(2.2), wall, roof, 0.016)
    S += block(rot, snow, 0.345, 0.655, y0 - 0.035, y1 + 0.035, H + m(0.2), wall, roof, trim=red, glass=PANE, floors=fl, xs=(0.41, 0.50, 0.59), nside=0,
               w=0.036, socle=(196, 190, 178), socle_z=m(0.5), bands=((m(3.7), m(4.1), red),), shape="y", rise=m(3.0), over=0.034, gable=rose, extra=q(0.345, 0.655))
    S += track_roof(rot, 0.02, 0.98, y0 - 0.035, m(4.0), depth=0.14, sheet=(160, 72, 70), post=(158, 76, 68), n=6, drop=1.4)
    S.append(track_board(rot, 0.40, 0.60, y0 - 0.177, m(2.9), m(3.7)))
    return S + apron(rot, y0, y1, STREET, TRACK)


def veranda_front(wall, roof, trim, vroof, post, low=None, tower=False):
    def model(rot, snow):
        """Kind 11: a two-storey block of seven axes and a plain gable roof behind a ground-floor row, a low wing at either end
        and an open veranda between them, all under one long pent roof of sheet (photos Moravská Třebová staniční
        budova (2023); Králíky, Železniční stanice (srpen 2022); Polička staniční budova (2023))"""
        y0, y1, H = 0.36, 0.72, m(7.4)
        fl = ((m(1.0), m(2.7)), (m(5.0), m(6.5)))
        w2 = low or wall
        S = block(rot, snow, 0.20, 0.80, y0, y1, H, wall, roof, trim=trim, glass=PANE, floors=fl, n=6, nside=2, w=0.040, socle=(150, 124, 104), socle_z=m(0.5),
                  shape=None)
        S += end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(2.8), wall, roof, 0.032, side_attic(0.54, H + m(1.1), trim=trim))
        for a, b in ((0.02, 0.24), (0.76, 0.98)):
            S += block(rot, snow, a, b, y0 - 0.14, y1 - 0.06, m(3.5), w2, roof, trim=trim, glass=PANE, floors=((m(1.5), m(2.3)),), n=2, nside=1, w=0.036,
                       socle=(150, 124, 104), socle_z=m(0.5), shape=None)
        S += track_roof(rot, 0.00, 1.00, y0 + 0.02, m(4.4), depth=0.19, sheet=vroof, post=post, n=0, drop=2.6)
        S.append(rot.solid(box(0.01, 0.22, y0, y1 - 0.05, m(3.5), m(3.9)), vroof, snow=True))
        S.append(rot.solid(box(0.78, 0.99, y0, y1 - 0.05, m(3.5), m(3.9)), vroof, snow=True))
        for x in (0.32, 0.44, 0.56, 0.68):
            S.append(rot.solid(box(x - 0.006, x + 0.006, y0 - 0.150, y0 - 0.138, 0, m(3.7)), post))
        for x in (0.38, 0.62):
            S.append(rot.solid(box(x - 0.05, x + 0.05, y0 - 0.050, y0 - 0.026, m(0.35), m(0.55)), (120, 82, 58)))
        if tower:
            S += block(rot, snow, 0.50, 0.74, y0 - 0.02, y1 + 0.01, m(10.7), low or wall, roof, trim=trim, glass=PANE, floors=((m(5.0), m(6.2)), (m(8.2), m(9.4))), n=2,
                       nside=0, w=0.040, shape="flat")
        S += [chimney(rot, 0.34, 0.54, m(9), m(11.4), (176, 164, 144)), chimney(rot, 0.52, 0.54, m(9), m(11.4), (176, 164, 144)),
              track_board(rot, 0.38, 0.62, y0 - 0.172, m(3.7), m(4.5))]
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def long_low(rot, snow):
    """Kind 14, the long low house: one storey of bare grey-brown render under a tall steep tiled roof with three chimneys, a
    lean-to of dark green boards at its end (photo Sadová zastávka)"""
    wall, tile_ = (164, 152, 132), tiles((132, 92, 74), dark=0.84)
    x0, x1, y0, y1, H = 0.06, 0.84, 0.32, 0.70, m(3.6)

    def extra(ctx, out):
        n = seen(ctx, "N")
        return paint(out, n & (np.abs(ctx.x - 0.60) < 0.028) & (ctx.z < m(2.5)), (110, 62, 48))
    S = block(rot, snow, x0, x1, y0, y1, H, wall, tile_, trim=(206, 200, 184), glass=PANE, floors=((m(1.1), m(2.5)),), n=6, nside=2, w=0.042,
              socle=(140, 128, 112), socle_z=m(0.5), shape=None, extra=extra)
    S += end_gables(rot, snow, x0, x1, y0, y1, H, m(4.2), wall, tile_, 0.030, side_attic(0.51, H + m(1.4), trim=(206, 200, 184)))

    def green(ctx):
        out = flat((86, 122, 92), 8)(ctx)
        return np.where((np.mod(ctx.x + ctx.y, 0.022) < 0.005)[:, None], out - 18, out)
    S.append(rot.solid(box(x1, 0.96, y0 + 0.02, y1 - 0.10, 0, m(2.8)), mat=green))
    S.append(rot.solid(box(x1, 0.975, y0, y1 - 0.08, m(2.8), m(3.05)), (126, 104, 92), snow=True))
    for x in (0.22, 0.45, 0.68):
        S.append(chimney(rot, x, 0.51, H + m(3.2), H + m(5.4), (120, 96, 86)))
    S.append(track_board(rot, 0.85, 0.955, y0 + 0.018, m(2.0), m(2.7)))
    return S + apron(rot, y0, y1, STREET, TRACK)


def planks(col, step=0.018):
    """upright boards"""
    def f(ctx):
        out = flat(col, 6)(ctx)
        return np.where((np.mod(ctx.x + ctx.y, step) < 0.005)[:, None], out - 20, out)
    return f


def long_hut(wall, roof, ends, short=False, eaves=None, niche=False, strips=None, socle=(150, 146, 138)):
    def model(rot, snow):
        """The long low hut of the Plzeň lines: one storey, no gable to the track, a plain gable roof with a small eave, doors, a few windows, or an open niche to
        wait in; the end triangles rendered or of boards, boards under the eaves too (photos Chotěšov u Stoda, železniční zastávka (1); Vrhaveč - železniční stanice)"""
        x0, x1, y0, y1, H, rise = (0.28, 0.72, 0.35, 0.65, m(3.0), m(2.0)) if short else (0.07, 0.93, 0.35, 0.65, m(3.0), m(2.1))
        L = x1 - x0

        def mat(ctx):
            out = flat(wall, 6)(ctx)
            n, s = seen(ctx, "N"), seen(ctx, "S")
            if strips:
                e = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(ctx.x - x0, x1 - ctx.x), np.minimum(ctx.y - y0, y1 - ctx.y))
                out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (e < 0.020), strips)
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.35)), socle)
            for c in ((0.36,) if short else (0.16, 0.42)):
                d = n & (np.abs(ctx.x - x0 - c * L) < 0.026)
                out = paint(out, d & (ctx.z < m(2.3)), (240, 240, 238) if eaves else (96, 58, 50))
            if niche:
                h = n & (np.abs(ctx.x - x0 - 0.62 * L) < 0.075)
                out = paint(out, h & (ctx.z < m(2.2)), (66, 62, 58))
                out = paint(out, h & (np.abs(ctx.z - m(0.6)) < 0.5) & (np.abs(ctx.x - x0 - 0.62 * L) < 0.05), (140, 100, 70))
            for c in ((0.74,) if short else ((0.88,) if niche else (0.29, 0.62, 0.84))):
                w = n & (np.abs(ctx.x - x0 - c * L) < 0.036) & (ctx.z > m(1.0)) & (ctx.z < m(2.2))
                out = paint(paint(out, w, (246, 246, 242)), w & (np.abs(ctx.x - x0 - c * L) < 0.028) & (np.abs(ctx.x - x0 - c * L) > 0.003) & (ctx.z > m(1.15)) & (ctx.z < m(2.05)), PANE)
            for c in ((0.5,) if short else (0.2, 0.5, 0.8)):
                w = s & (np.abs(ctx.x - x0 - c * L) < 0.030) & (ctx.z > m(1.2)) & (ctx.z < m(2.1))
                out = paint(out, w, PANE)
            if eaves:                                                                             # the band of boards under the eaves
                b = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(2.35))
                out = np.where(b[:, None], planks(eaves)(ctx), out)
            return out
        S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat)]
        S += end_gables(rot, snow, x0, x1, y0, y1, H, rise, planks(ends) if eaves else ends, roof, 0.030)
        S += [track_board(rot, x0 + 0.44 * L, x0 + 0.44 * L + 0.17, y0 - 0.002, m(2.3), m(3.0)), chimney(rot, x0 + 0.24 * L, 0.52, H + m(1.0), H + m(3.0), (164, 96, 76))]
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def halt_boards(wall, boards_, all_round=False, strips=None):
    def model(rot, snow):
        """The halt with the leaning board edge: a plain box under a single roof that rises to the track and ends there in a high band of dark boards leaning outwards,
        an open corner with a bench, a window or two, the blue board on the boards (photos Želvice (train station) 01; Srby (train station) 01)"""
        x0, x1, y0, y1, zb, zf = 0.20, 0.80, 0.36, 0.66, m(2.7), m(3.9)

        def top(y):
            return zf - (zf - zb) * np.clip((y - y0 + 0.09) / (y1 - y0 + 0.11), 0, 1)

        def body(p):
            return np.maximum(sd_box(p, (x0, y0, 0), (x1, y1, zf)), (p[2] / ZW - top(p[1] / TW) + 1.0) * ZW * 0.9)

        def sheet(p):
            d = sd_box(p, (x0 - 0.025, y0 - 0.092, zb - 1), (x1 + 0.025, y1 + 0.022, zf + 1.5))
            return np.maximum(d, (np.abs(p[2] / ZW - top(p[1] / TW)) - 0.7) * ZW * 0.9)

        # the real band leans outwards; the camera would see nothing of it, so it hangs upright at the roof's edge
        lean = box(x0 - 0.020, x1 + 0.020, y0 - 0.096, y0 - 0.084, m(2.55), zf + 0.4)

        def mat(ctx):
            out = flat(wall, 7)(ctx)
            n, s = seen(ctx, "N"), seen(ctx, "S")
            if strips:
                e = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(ctx.x - x0, x1 - ctx.x), np.minimum(ctx.y - y0, y1 - ctx.y))
                out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (e < 0.018), strips)
            out = paint(out, n & (ctx.x > 0.25) & (ctx.x < 0.50) & (ctx.z < m(2.3)), tuple(int(v * 0.62) for v in wall))
            out = paint(out, n & (ctx.x > 0.44) & (ctx.x < 0.49) & (ctx.z < m(2.0)), (72, 66, 62))
            for c in (0.60, 0.71):
                out = paint(out, n & (np.abs(ctx.x - c) < 0.036) & (ctx.z > m(0.9)) & (ctx.z < m(2.0)), (84, 82, 84))
            for c in (0.36, 0.62):
                out = paint(out, s & (np.abs(ctx.x - c) < 0.035) & (ctx.z > m(1.3)) & (ctx.z < m(2.0)), PANE)
            if all_round:
                out = np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > top(ctx.y) - m(0.9)))[:, None], planks(boards_)(ctx), out)
            return out
        return [rot.solid(body, mat=mat), rot.solid(sheet, mat=season_snow(flat((120, 118, 116), 6), snow, 0.6)), rot.solid(lean, mat=planks(boards_)),
                rot.solid(box(0.29, 0.42, y0 - 0.030, y0 - 0.008, m(0.4), m(0.55)), (128, 88, 62)),
                track_board(rot, 0.53, 0.75, y0 - 0.0975, m(2.75), m(3.55))] + apron(rot, y0, y1, STREET, TRACK)
    return model


def halt_stepped(wall, foot):
    def model(rot, snow):
        """The symmetrical little halt of the 1930s: a door in the middle, one big window on each side, a foot of stone or brick, the flat roof in two steps (Přeštice-Zastávka,
        Hrádek u Rokycan in the list of the Plzeň timetable session)"""
        x0, x1, y0, y1, H = 0.24, 0.76, 0.36, 0.64, m(3.1)

        def mat(ctx):
            out = paint(flat(wall, 6)(ctx), (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.8)), foot)
            f = np.abs(ctx.n[:, 1]) > 0.7
            for c in (0.345, 0.655):
                w = f & (np.abs(ctx.x - c) < 0.056) & (ctx.z > m(1.0)) & (ctx.z < m(2.3))
                out = paint(paint(out, w, (240, 240, 236)), w & (np.mod(ctx.x - c + 0.056, 0.0373) > 0.007) & (ctx.z > m(1.12)) & (ctx.z < m(2.18)), PANE)
            return paint(out, seen(ctx, "N") & (np.abs(ctx.x - 0.5) < 0.034) & (ctx.z < m(2.4)), (92, 62, 52))
        S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), rot.solid(box(x0 - 0.03, x1 + 0.03, y0 - 0.045, y1 + 0.03, H, H + m(0.32)), (226, 222, 210), snow=True),
             rot.solid(box(0.38, 0.62, y0 - 0.020, y1 + 0.01, H + m(0.32), H + m(1.0)), wall), rot.solid(box(0.365, 0.635, y0 - 0.035, y1 + 0.025, H + m(1.0), H + m(1.25)), (226, 222, 210), snow=True)]
        return S + [track_board(rot, 0.40, 0.60, y0 - 0.0215, H + m(0.38), H + m(0.95))] + apron(rot, y0, y1, STREET, TRACK)
    return model


def clipped_roof(rot, snow, x0, x1, y0, y1, H, rise, gable, roof, over=0.036, at=0.52, depth=0.11, t=1.6):
    """a gable roof across the building (ridge along y) whose ends are cut off by a small slope; gable: the material of the end walls under it"""
    hw = (x1 - x0) / 2
    outer = gable_prism(x0 - over, x1 + over, y0 - over, y1 + over, H - rise * over / hw, H + rise + 1.0, "y")
    shell = gable_roof(x0 - over, x1 + over, y0 - over, y1 + over, H - rise * over / hw, H + rise + 1.0, t, "y")
    inner = gable_prism(x0, x1, y0, y1, H - 0.2, H + rise - 0.6, "y")

    def cut(p):                                               # > 0 above the small slope
        d = np.minimum(p[1] / TW - (y0 - over), (y1 + over) - p[1] / TW)
        return (p[2] / ZW - H - rise * at - rise * (1.06 - at) * d / depth) * ZW * 0.55
    return [rot.solid(lambda p: np.minimum(np.maximum(shell(p), cut(p)), np.maximum(outer(p), np.maximum(cut(p), -cut(p) - t * 0.6))), mat=season_snow(roof, snow, 0.5)),
            rot.solid(lambda p: np.maximum(inner(p), cut(p) + t * 0.5), mat=gable)]


def one_clipped(wall, roof, trim, boards_, post, socle=(146, 140, 130), clip=True, brick=False):
    def model(rot, snow):
        """The one-storey house of Domažlice - Tachov, the commonest of the Plzeň region: yellow fields framed in white over a foot of grey stone, the broad cross part
        with its gable to the track clad in dark boards, the gable's top cut off by a small slope, a low wing with an open veranda on posts (photos Nádraží Hostouň
        2023-07-30; Klenčí pod Čerchovem zastávka 2024 (1)); in brick, with whole gables, Klatovy město"""
        y0, y1, H = 0.33, 0.69, m(3.9)
        col = roof_colour[id(roof)]

        def frame(xa, xb, ya, yb, h):
            def f(ctx, out):
                if brick:
                    out = brick_rows(wall)(ctx, out)
                v = np.abs(ctx.n[:, 2]) < 0.5
                s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - ya), np.abs(ctx.y - yb)))
                return paint(out, v & (((s < 0.028) & ((np.mod(ctx.z, m(0.9)) < m(0.62)) | (not brick))) | (ctx.z > h - m(0.45))) & (ctx.z > m(0.7)), trim)
            return f

        def clad(ctx):
            out = planks(boards_)(ctx)
            w = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.285) < 0.045) & (np.abs(ctx.z - H - m(1.15)) < m(0.42))
            return paint(paint(out, w, (236, 232, 222)), w & (np.abs(ctx.x - 0.285) < 0.037) & (np.abs(ctx.x - 0.285) > 0.004) & (np.abs(ctx.z - H - m(1.15)) < m(0.3)), PANE)
        kw = dict(trim=(250, 250, 248), glass=PANE, socle=socle, socle_z=m(0.7))
        S = block(rot, snow, 0.44, 0.96, y0 + 0.03, y1 - 0.03, m(3.3), wall, roof, floors=((m(1.1), m(2.5)),), xs=(0.62, 0.88), w=0.046, nside=1, shape=None,
                  extra=frame(0.40, 0.96, y0 + 0.03, y1 - 0.03, m(3.3)), doors=((0.75, 0.045, m(2.5)),), **kw)
        S += end_gables(rot, snow, 0.36, 0.96, y0 + 0.03, y1 - 0.03, m(3.3), m(2.2), planks(boards_), roof, 0.030)
        S += block(rot, snow, 0.07, 0.50, y0 - 0.05, y1 + 0.05, H, wall, roof, floors=((m(1.1), m(2.7)),), xs=(0.205, 0.365), w=0.052, nside=2, shape=None,
                   extra=frame(0.07, 0.50, y0 - 0.05, y1 + 0.05, H), **kw)
        if clip:
            S += clipped_roof(rot, snow, 0.07, 0.50, y0 - 0.05, y1 + 0.05, H, m(3.2), clad, roof)
        else:
            S += [rot.solid(gable_prism(0.07, 0.50, y0 - 0.05, y1 + 0.05, H - 0.2, H + m(3.0) - 0.6, "y"), mat=clad),
                  rot.solid(gable_roof(0.034, 0.536, y0 - 0.086, y1 + 0.086, H - m(3.0) * 0.036 / 0.215, H + m(3.0) + 1.0, 1.6, "y"), mat=season_snow(roof, snow, 0.5))]
        S += track_roof(rot, 0.50, 0.98, y0 + 0.03, m(3.3), depth=0.15, sheet=col, post=post, n=4, drop=1.4)
        return S + [track_board(rot, 0.19, 0.38, y0 - 0.0515, m(2.85), m(3.55)), chimney(rot, 0.60, 0.51, m(4.8), m(7.0), (178, 96, 72))] + apron(rot, y0, y1, STREET, TRACK)
    return model


def skin(model, **kw):
    """the same house in other colours"""
    return lambda rot, snow: model(rot, snow, **kw)


# track_roof takes a plain colour, the blocks a material: the pairs
_roofs = {k: sheet_metal(k) for k in (ANTHRACITE, REDBROWN)}
_roofs[BROWN] = tiles(BROWN, dark=0.86)
_roofs[(152, 154, 156)] = sheet_metal((152, 154, 156))
_roofs[(98, 94, 94)] = tiles((98, 94, 94), dark=0.86)
_roofs[(178, 84, 80)] = sheet_metal((178, 84, 80))
_roofs[(104, 74, 74)] = sheet_metal((104, 74, 74))
_roofs[(150, 78, 62)] = tiles((150, 78, 62), dark=0.86)
_roofs[(124, 52, 54)] = sheet_metal((124, 52, 54))
roof_colour = {id(v): k for k, v in _roofs.items()}
SAND = (208, 184, 138)

MODELS = {
    "reg_one_cream": one_storey((248, 238, 208), _roofs[ANTHRACITE], (250, 250, 248)),
    "reg_one_white": one_storey((240, 242, 244), _roofs[REDBROWN], (120, 74, 60), veranda=(146, 66, 50)),
    "reg_one_yellow": one_storey((238, 200, 108), _roofs[BROWN], (250, 246, 232), veranda=(112, 78, 58)),
    "reg_one_grey": one_storey((158, 150, 138), _roofs[REDBROWN], (212, 214, 206), socle=(116, 110, 102), chim=(206, 200, 184)),
    "reg_two_cream": two_storey((246, 240, 220), _roofs[BROWN], SAND, veranda=(52, 112, 84)),
    "reg_two_white": two_storey((244, 246, 246), _roofs[ANTHRACITE], SAND),
    "reg_two_ochre": two_storey((234, 182, 92), _roofs[(152, 154, 156)], (220, 144, 96), veranda=(120, 126, 130)),
    "reg_two_brick": two_storey((138, 128, 118), _roofs[(98, 94, 94)], (184, 84, 62), brick=True, socle=(176, 166, 146)),
    "reg_two_grey": two_storey((172, 160, 144), _roofs[REDBROWN], (148, 136, 120), socle=(138, 130, 118)),
    "reg_halt_white": halt((226, 226, 222), (214, 182, 76), (176, 48, 52)),
    "reg_halt_ochre": halt((236, 186, 84), (238, 238, 232), (132, 138, 142)),
    "reg_halt_cream": halt((242, 234, 176), (232, 226, 180), (118, 78, 60)),
    "reg_halt_grey": halt((160, 156, 148), (150, 146, 138), (120, 116, 110), corner=True),
    # kind 12
    "reg_block_salmon": plain_block((240, 190, 146), _roofs[ANTHRACITE], (206, 178, 132), (240, 190, 146)),
    "reg_block_ochre": plain_block((228, 178, 92), _roofs[REDBROWN], (178, 82, 64), (228, 178, 92)),
    "reg_block_brick": plain_block((158, 74, 62), _roofs[BROWN], (204, 190, 160), (206, 194, 162), "brick", veranda=(74, 70, 68)),
    "reg_block_stone": plain_block((122, 84, 76), _roofs[(98, 94, 94)], (150, 116, 98), (88, 66, 54), "stone"),
    "reg_block_grey": plain_block((166, 158, 146), _roofs[BROWN], (150, 140, 126), (112, 82, 64)),
    # kind 13
    "reg_twin_salmon": twin_gables((240, 198, 168), _roofs[ANTHRACITE], (250, 248, 242), corner=(250, 248, 242)),
    "reg_twin_white": twin_gables((242, 242, 238), _roofs[(98, 94, 94)], (242, 242, 238),
                                  stripes=((m(0.9), m(2.9), (226, 196, 172)), (m(4.4), m(6.2), (226, 196, 172)), (m(7.2), m(8.5), (226, 196, 172))),
                                  veranda=(82, 62, 58), vroof=(112, 106, 102)),
    "reg_twin_cream": twin_gables((246, 226, 180), _roofs[ANTHRACITE], (228, 214, 176), corner=(136, 158, 150), veranda=(156, 58, 48), belt=(166, 66, 54)),
    "reg_twin_ochre": twin_gables((230, 182, 96), _roofs[REDBROWN], (244, 226, 180)),
    "reg_twin_grey": twin_gables((168, 162, 150), _roofs[BROWN], (150, 144, 132)),
    # kind 15
    "reg_middle_yellow": middle_gable((240, 222, 160), _roofs[BROWN], (206, 156, 74)),
    "reg_middle_grey": middle_gable((230, 230, 226), _roofs[ANTHRACITE], (152, 166, 184), wings=False, veranda=(92, 62, 58), quoins=False),
    "reg_middle_ochre": middle_gable((222, 172, 92), _roofs[REDBROWN], (198, 148, 78)),
    "reg_middle_small": small_gable, "reg_middle_big": big_gable,
    # the Plzeň lines: Špičák, Nýrsko, Dobřany; Přeštice; Běšiny, Pocinovice; Kdyně; Luby, Malonice
    "reg_middle_white_quoins": middle_gable((240, 206, 126), _roofs[BROWN], (248, 248, 246), wings=False),
    "reg_middle_slate": middle_gable((146, 148, 152), tiles((122, 52, 50), dark=0.86), (244, 244, 244), wings=False, veranda=(66, 68, 72)),
    "reg_middle_boarded": boarded_gable,
    "reg_small_brick_red": brick_gable((158, 48, 50), (238, 212, 130), tiles((98, 100, 106), dark=0.86), True),
    "reg_small_brick_dark": brick_gable((112, 52, 48), (214, 192, 140), _roofs[BROWN], False),
    # kind 11
    "reg_veranda_salmon": veranda_front((240, 182, 122), _roofs[(98, 94, 94)], (150, 82, 56), (160, 172, 176), (104, 72, 60), low=(246, 208, 178)),
    "reg_veranda_green": veranda_front((178, 208, 180), _roofs[(104, 74, 74)], (122, 146, 126), (110, 74, 72), (96, 70, 66)),
    "reg_veranda_yellow": veranda_front((232, 208, 84), _roofs[(152, 154, 156)], (248, 246, 236), (176, 170, 162), (132, 74, 56), low=(206, 158, 78), tower=True),
    "reg_veranda_cream": veranda_front((242, 230, 194), _roofs[REDBROWN], (250, 248, 240), (146, 88, 76), (112, 74, 58), low=(150, 104, 74)),
    # kind 14
    "reg_long_grey": long_low,
    # the Plzeň list, nos. 10, 26, 50, 54
    "reg_middle_boarded_grey": skin(boarded_gable, B=(186, 84, 62), Q=(226, 226, 222), Y=(190, 190, 184), T=(116, 50, 48), roof=_roofs[(98, 94, 94)]),
    "reg_long_cream": long_hut((240, 224, 180), _roofs[(98, 94, 94)], (240, 224, 180), short=True), "reg_long_yellow": long_hut((240, 210, 120), _roofs[(150, 78, 62)], (240, 210, 120), strips=(246, 244, 236)),
    "reg_long_carved": long_hut((244, 230, 156), _roofs[BROWN], (206, 150, 62), eaves=(206, 150, 62), niche=True),
    "reg_leaning_red": halt_boards((242, 228, 180), (122, 46, 42)), "reg_leaning_yellow": halt_boards((240, 208, 112), (124, 44, 42), strips=(246, 246, 242)),
    "reg_leaning_brown": halt_boards((228, 190, 120), (92, 60, 46)),
    "reg_stepped_yellow": halt_stepped((240, 212, 124), (142, 136, 126)), "reg_stepped_cream": halt_stepped((242, 232, 198), (160, 84, 64)),
    "reg_one_clipped": one_clipped((244, 206, 92), _roofs[(150, 78, 62)], (248, 248, 246), (104, 46, 42), (120, 50, 44)),
    "reg_one_clipped_brown": one_clipped((240, 214, 104), _roofs[BROWN], (248, 248, 246), (74, 52, 44), (56, 50, 50)),
    "reg_one_brick": one_clipped((142, 52, 50), _roofs[(98, 94, 94)], (242, 240, 232), (150, 110, 70), (96, 52, 46), clip=False, brick=True),
    "reg_small_lemon": skin(small_gable, wall=(246, 230, 130), roof=_roofs[(124, 52, 54)], strips=True), "reg_small_peach": skin(small_gable, wall=(246, 206, 164), roof=_roofs[(124, 52, 54)], strips=True),
}

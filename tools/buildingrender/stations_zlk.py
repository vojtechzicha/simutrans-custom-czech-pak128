"""Station buildings of the Zlínský kraj (group StationsZLK) as 1x1 station extensions, on stationkit.py and the shared
houses of stations_hkk.py. Frame of stations.py: x along the track, street front at large y, platforms at small y; seen from
the street the small x is on the left. Long buildings are pieces in a row; the order is at the top of station.yaml.

After the list of the Zlínský timetable session of 2026-12-22 (stations.md in its registers folder) and the Wikimedia
Commons photographs named per model.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box
from stationkit import apron, block, board, capsule, chimney, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_hkk import A0, A1, PANE, along, boards, chain, corners, doors, long_house, ridge_x, wall
from stations_olk import arches, flat_roof
from stations_pak import prism, track_board
from stations_regular import attic, end_gables, side_attic
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles


def roof_solid(rot, snow, x0, x1, y0, y1, H, rise, mat, hip0=False, hip1=False, k=0.16, start=0.0):
    """a gable roof along the building; an end may be hipped (start > 0: only from that share of the height, a clipped
    gable), else it carries on into the neighbour or ends in its triangle"""
    yc, hw = (y0 + y1) / 2, (y1 - y0) / 2

    def f(p):
        x, y, t = p[0] / TW, p[1] / TW, np.clip((p[2] / ZW - H) / rise, 0, 1)
        h = k * np.clip((t - start) / (1 - start), 0, 1)
        d = np.maximum(np.abs(y - yc) - hw * (1 - t), np.maximum((x0 + (h if hip0 else 0)) - x, x - (x1 - (h if hip1 else 0))))
        return np.maximum(d * TW * 0.62, np.maximum(H * ZW - p[2], p[2] - (H + rise - 0.3) * ZW))
    return rot.solid(f, mat=season_snow(mat, snow, 0.5))


def ornament(ctx, out, on, field, ink=(244, 236, 216), pitch=0.026):
    """a painted folk ornament: light flourishes on a dark field"""
    s, z = along(ctx) * TW, ctx.z * ZW
    p = pitch * TW
    a, b = np.mod(s, p) - p / 2, np.mod(z, p) - p / 2
    r = np.hypot(a, b)
    lines = (np.abs(r - p * 0.34) < 0.42) | (r < 0.55) | ((np.abs(a) < 0.35) & (np.abs(b) > p * 0.3))
    out = paint(out, on, field)
    return paint(out, on & lines, ink)


# ----------------------------------------------------------------- Uherské Hradiště, Uherský Brod
UY0, UY1 = 0.30, 0.74


def slovacko(gable, brod):
    def model(rot, snow):
        """Uherské Hradiště (1930) and its mirrored twin Uherský Brod, in the folk style of Slovácko: cream walls, a high red
        tiled roof with clipped ends and little boarded dormers, red-brown bands painted with white ornaments under the eaves;
        to the street a tall gable of herringbone boards over a balcony and three arches in a painted field, beside it a bay with
        its own hood; to the tracks a long veranda on forked red-brown timber posts on pink plinths (photos Uherské Hradiště
        staniční budova 2023; Uherské Hradiště, nádraží (01), (03); Železniční stanice Uherský Brod (listopad 2026); Uherský Brod,
        nádraží a fontána)"""
        cream, field = (250, 236, 192), ((140, 62, 52) if not brod else (170, 56, 48))
        tile_ = tiles((178, 94, 72) if not brod else (184, 86, 68), dark=0.86)
        post, plinth = ((152, 74, 60), (212, 142, 122)) if not brod else ((166, 60, 50), (206, 116, 96))
        sheet = (150, 96, 78) if not brod else (176, 78, 64)
        # the outer end is on the left for Hradiště's wing and Brod's gable part
        left = (not gable) != brod
        X = (lambda x: 1 - x) if brod else (lambda x: x)
        x0, x1 = (0.05, A1) if left else (A0, 0.95)
        H = m(7.0)
        xs_all = (0.13, 0.25, 0.37, 0.49, 0.61, 0.73, 0.85, 0.95) if left else (0.05, 0.15, 0.27, 0.39, 0.51, 0.63, 0.75, 0.87)

        def extra(ctx, out):
            n, s = seen(ctx, "N"), seen(ctx)
            band = wall(ctx) & (ctx.z > m(6.35))
            out = ornament(ctx, out, band & (n | (np.abs(ctx.n[:, 0]) > 0.7)), field)
            for c in xs_all:                                            # shutters or panels between the upper windows
                out = paint(out, (n | s) & (np.abs(np.abs(ctx.x - c) - 0.031) < 0.007) & (ctx.z > m(4.4)) & (ctx.z < m(6.0)), field if brod else (186, 104, 84))
            for a, b in ((0.30, 0.44), (0.56, 0.70)):
                out = ornament(ctx, out, n & (ctx.x > a + 0.045) & (ctx.x < b - 0.045) & (ctx.z > m(4.4)) & (ctx.z < m(6.1)), field, pitch=0.020)
                out = ornament(ctx, out, n & (ctx.x > a + 0.045) & (ctx.x < b - 0.045) & (ctx.z > m(1.2)) & (ctx.z < m(2.9)), field, pitch=0.020)
            return paint(out, wall(ctx) & (ctx.z < m(0.7)), field if brod else (206, 150, 126))
        S = block(rot, snow, x0, x1, UY0, UY1, H, cream, None, trim=(252, 250, 244), glass=PANE, floors=((m(1.0), m(3.0)), (m(4.4), m(6.0))), xs=xs_all, nside=2, w=0.042, shape=None, extra=extra)
        S.append(roof_solid(rot, snow, x0 - (0.025 if left else 0), x1 + (0 if left else 0.025), UY0 - 0.035, UY1 + 0.035, H - m(0.2), m(4.4), tile_, hip0=left, hip1=not left, k=0.17, start=0.0))
        gold, dark = (220, 184, 116), (122, 56, 48)

        def herring(cx, base, half):
            def g(ctx, out):
                out = flat(gold, 6)(ctx)
                u = np.abs(ctx.x - cx) * TW
                out = np.where((np.mod(u + ctx.z * ZW * 0.9, 2.4) < 0.7)[:, None], out - 34, out)
                return paint(out, (np.abs(ctx.x - cx) < 0.006) | (ctx.z < base + 0.9), dark)
            return g
        # the little boarded dormers towards the tracks
        for c in ((0.34, 0.66) if left else (0.32, 0.66)):
            S.append(rot.solid(gable_prism(c - 0.055, c + 0.055, UY0 + 0.022, UY0 + 0.20, H + m(0.7), H + m(2.3), "y"), mat=lambda ctx, c=c: herring(c, H + m(0.7), 0.05)(ctx, None)))
            S.append(rot.solid(gable_roof(c - 0.070, c + 0.070, UY0 + 0.010, UY0 + 0.22, H + m(0.45), H + m(2.75), 1.4, "y"), mat=season_snow(tile_, snow, 0.5)))
        S.append(chimney(rot, 0.72 if left else 0.30, 0.53, H + m(2.6), H + m(5.6), (182, 98, 78), 0.026))
        if gable:
            c = X(0.42) if not brod else 1 - 0.42
            S += block(rot, snow, c - 0.20, c + 0.20, UY1 - 0.02, UY1 + 0.045, m(4.0), cream, None, trim=(252, 250, 244), glass=PANE, shape=None, extra=lambda ctx, out: arches(
                (c - 0.115, c, c + 0.115), 0.074, m(0.9), m(1.9), PANE, (250, 246, 236))(ctx, paint(ornament(ctx, out, wall(ctx) & (ctx.z > m(0.7)), field), wall(ctx) & (ctx.z < m(0.7)), (206, 150, 126))))
            rail_ = (72, 142, 104) if not brod else (242, 238, 230)
            S += [rot.solid(box(c - 0.22, c + 0.22, UY1 - 0.01, UY1 + 0.075, m(4.0), m(4.25)), (232, 220, 190), snow=True),
                  rot.solid(lambda p: np.maximum(sd_box(p, (c - 0.215, UY1 + 0.060, m(4.25)), (c + 0.215, UY1 + 0.070, m(5.2))),
                                                 np.minimum((np.abs(np.mod(p[0] / TW, 0.022) - 0.011) - 0.0062) * TW, np.abs(np.abs(p[2] / ZW - m(4.72)) - m(0.42)) - 0.35)), rail_),
                  board(rot, c - 0.095, c + 0.095, UY1 + 0.071, m(4.35), m(5.05))]
            S.append(rot.solid(gable_prism(c - 0.165, c + 0.165, UY0 + 0.20, UY1 + 0.030, H - m(0.1), H + m(4.6), "y"), mat=lambda ctx: _rose(c, H + m(0.9), dark)(ctx, herring(c, H - m(0.1), 0.16)(ctx, None))))
            S.append(rot.solid(gable_roof(c - 0.190, c + 0.190, UY0 + 0.20, UY1 + 0.060, H - m(0.75), H + m(5.3), 1.6, "y"), mat=season_snow(tile_, snow, 0.5)))
        else:
            c = X(0.40) if not brod else 1 - 0.40

            def bay(ctx):
                out = flat(cream, 5)(ctx)
                n = ctx.n
                u = -(ctx.x - c) * n[:, 1] + (ctx.y - UY1) * n[:, 0]
                for a, b in ((m(1.4), m(2.9)), (m(4.4), m(6.0))):
                    out = paint(out, wall(ctx) & (np.abs(u) < 0.024) & (ctx.z > a - 0.8) & (ctx.z < b + 0.8), (252, 250, 244))
                    out = paint(out, wall(ctx) & (np.abs(u) < 0.017) & (ctx.z > a) & (ctx.z < b), PANE)
                return paint(out, wall(ctx) & (ctx.z > m(6.5)), field)
            S.append(prism(rot, c, UY1 + 0.005, 0.085, 0, m(7.2), mat=bay))
            S.append(rot.solid(lambda p: np.maximum((np.maximum(np.abs(p[0] - c * TW), np.abs(p[1] - UY1 * TW)) - 0.108 * TW * np.clip((m(10.2) - p[2] / ZW) / m(3.0), 0, 1)) * 0.6, np.maximum(m(7.2) - p[2] / ZW, p[2] / ZW - m(10.1)) * ZW),
                               mat=season_snow(tile_, snow, 0.5)))
        # the veranda on forked posts
        vx0, vx1 = (0.02 if left else A0), (A1 if left else 0.98)
        S += track_roof(rot, vx0, vx1, UY0, m(4.0), depth=0.19, sheet=sheet, post=post, n=0, drop=1.6)
        for x in row(3, vx0, vx1):
            y = UY0 - 0.172
            S += [rot.solid(box(x - 0.018, x + 0.018, y - 0.016, y + 0.016, 0, m(0.9)), plinth), rot.solid(box(x - 0.011, x + 0.011, y - 0.010, y + 0.010, m(0.9), m(3.5)), post)]
            for d in (-0.055, 0.055):
                S.append(capsule(rot, (x, y, m(1.7)), (x + d, y, m(3.5)), 0.75, post))
        S.append(track_board(rot, 0.40, 0.62, UY0 - 0.196, m(3.3), m(4.1)))
        return S + apron(rot, UY0, UY1)
    return model


def _rose(c, z, frame):
    """the round window with spokes and the two small lights beside it"""
    def f(ctx, out):
        on = np.abs(ctx.n[:, 1]) > 0.7
        d = np.hypot((ctx.x - c) * TW, (ctx.z - z) * ZW)
        out = paint(paint(out, on & (d < 3.1), frame), on & (d < 2.1), (232, 236, 236))
        return paint(out, on & (np.abs(np.abs(ctx.x - c) - 0.070) < 0.012) & (np.abs(ctx.z - z) < 2.0), (244, 240, 226))
    return f


# ----------------------------------------------------------------- Vsetín
def _vsetin(end):
    def model(rot, snow):
        """Vsetín, the terminal building of 2024: a long flat block, glass on the ground floor, above it a screen of horizontal
        grey-brown battens before the windows, the short end of white perforated panels with the orange mark (photos Vsetín,
        Staniční budova (říjen 2026); vlakemjednoduse.cz 2024-05 no. 71)"""
        x0, y0, y1, H = (0.06 if end else A0), 0.26, 0.74, m(7.8)
        orange = (236, 112, 40)

        def mat(ctx):
            ns = np.abs(ctx.n[:, 1]) > 0.7
            up = ctx.z > m(3.3)
            out = np.where(up[:, None], flat((122, 112, 106), 5)(ctx), flat((104, 128, 132), 5)(ctx))
            win = ns & up & (np.mod(ctx.x, 0.14) > 0.045) & (((ctx.z > m(4.0)) & (ctx.z < m(5.2))) | ((ctx.z > m(5.9)) & (ctx.z < m(7.1))))
            out = paint(out, win, (92, 98, 106))
            out = np.where((up & (np.mod(ctx.z, 1.5) < 0.62))[:, None], out + 30, out)
            g = ns & ~up & ((np.mod(ctx.x, 0.075) < 0.006) | (ctx.z > m(3.0)) | (ctx.z < m(0.25)))
            out = paint(out, g, (70, 74, 78))
            e = np.abs(ctx.n[:, 0]) > 0.7
            s = ctx.y * TW
            tree = (np.mod(s + 3.0 * np.sin(ctx.z * 0.33), 6.3) < 1.1) | (np.mod(s - ctx.z * 0.55, 8.9) < 0.9)
            pan = np.where((tree & (ctx.n1 < 0.75))[:, None], np.array((192, 192, 188), float), flat((236, 234, 228), 4)(ctx))
            pan = np.where((np.mod(ctx.z, m(1.9)) < 0.3)[:, None], pan - 18, pan)
            out = np.where(e[:, None], pan, out)
            return np.where((ns & (ctx.x < x0 + 0.02) & bool(end))[:, None], np.array((236, 234, 228), float), out)
        S = [rot.solid(box(x0, A1, y0, y1, 0, H), mat=mat), gutter(rot, x0 - 0.002, A1, y0 - 0.003, y1 + 0.003, H, m(0.3), (150, 142, 134)), flat_roof(rot, x0, A1, y0, y1, H + m(0.25), (168, 168, 164))]
        if end:                                                       # the mark, three slanted bars, and the name
            for k in range(3):
                S.append(rot.solid(box(x0 - 0.012, x0 - 0.002, 0.40, 0.50, m(5.1 + 0.75 * k), m(5.5 + 0.75 * k)), orange))
            S += [letters(rot, 0.60, 0.86, y1 + 0.008, m(3.25), m(4.05), (246, 246, 244), pitch=0.0433, duty=0.66), rot.solid(box(0.54, 0.585, y1 + 0.004, y1 + 0.010, m(3.2), m(4.05)), orange)]
        S += [rot.solid(box(x, x + 0.16, 0.42, 0.56, H + m(0.3), H + m(1.2)), (186, 188, 188), snow=True) for x in (0.30, 0.66)]
        return S + apron(rot, y0, y1, (178, 176, 170), (178, 178, 176))
    return model


# ----------------------------------------------------------------- Rožnov pod Radhoštěm
R_YELLOW, R_ANTH = (246, 212, 134), sheet_metal((82, 88, 96))


def roznov_main(rot, snow):
    """Rožnov pod Radhoštěm after the repair of 2023: the two-storey block turns its wide clipped gable to the tracks, dark
    timbering over yellow panels after Dušan Jurkovič, sandstone frames, an anthracite roof; before it the canopy on slanted
    grey posts (photos train station after reconstruction in 2023, … 2; Železniční stanice Rožnov pod Radhoštěm 01)"""
    x0, x1, y0, y1, H, dark, sand = 0.18, 0.82, 0.32, 0.76, m(7.0), (72, 48, 44), (176, 154, 122)

    def timbered(ctx, out):
        out = flat(R_YELLOW, 6)(ctx)
        z = ctx.z - H
        beams = (np.mod(ctx.x - 0.5 + 0.03, 0.06) < 0.010) | (np.abs(z - m(0.15)) < 0.7) | (np.abs(z - m(1.5)) < 0.5)
        out = paint(out, beams | (z > m(2.4)), dark)
        return paint(out, (np.abs(ctx.x - 0.5) < 0.062) & (z > m(0.5)) & (z < m(1.35)) & (np.mod(ctx.x - 0.5, 0.042) > 0.008), PANE)
    S = block(rot, snow, x0, x1, y0, y1, H, R_YELLOW, None, trim=sand, glass=(96, 76, 66), floors=((m(1.0), m(2.8)), (m(4.6), m(6.2))), xs=(0.29, 0.43, 0.57, 0.71), nside=2, w=0.044, frame=0.013,
              socle=sand, socle_z=m(0.6), bands=((m(3.7), m(4.0), (226, 196, 132)),), shape=None, extra=corners(x0, x1, (252, 228, 164), 0.02, m(0.8), 1e9, y0, y1))
    tri = gable_prism(x0, x1, y0 - 0.012, y1 + 0.012, H, H + m(4.0), "y")

    def under(p):
        """the timbered triangle, cut off below the clipped part of the roof"""
        t = np.clip((p[2] / ZW - H - m(1.7)) / m(2.6), 0, 1)
        return np.maximum(tri(p), np.maximum((y0 - 0.014 + 0.15 * t) * TW - p[1], p[1] - (y1 + 0.014 - 0.15 * t) * TW) * 0.7)
    S.append(rot.solid(under, mat=lambda ctx: timbered(ctx, None)))
    gr = gable_roof(x0 - 0.050, x1 + 0.050, y0 - 0.034, y1 + 0.034, H - m(0.62), H + m(4.5), 1.6, "y")

    def clipped(p):
        t = np.clip((p[2] / ZW - H - m(1.9)) / m(2.6), 0, 1)
        return np.maximum(gr(p), np.maximum((y0 - 0.034 + 0.15 * t) * TW - p[1], p[1] - (y1 + 0.034 - 0.15 * t) * TW) * 0.7)
    S.append(rot.solid(clipped, mat=season_snow(R_ANTH, snow, 0.5)))

    def cap(p):
        """the little hipped plane that closes the clipped gable"""
        t = (p[2] / ZW - H - m(1.9)) / m(2.6)
        hw = 0.32 * (1 - (p[2] / ZW - H) / m(4.2))
        d = np.maximum((np.abs(p[0] / TW - 0.5) - hw) * TW * 0.6, np.maximum((y0 - 0.034 + 0.15 * t) * TW - p[1], p[1] - (y1 + 0.034 - 0.15 * t) * TW) * 0.7)
        return np.maximum(d, np.maximum(H + m(1.9) - p[2] / ZW, p[2] / ZW - H - m(4.2)) * ZW)
    S += [rot.solid(cap, mat=season_snow(R_ANTH, snow, 0.5)), chimney(rot, 0.38, 0.60, H + m(2.4), H + m(5.2), (176, 104, 82))]
    S += _roznov_canopy(rot, y0) + _roznov_low(rot, snow, A0, x0, y0 + 0.03, y1 - 0.06) + _roznov_low(rot, snow, x1, A1, y0 + 0.03, y1 - 0.06)
    S.append(track_board(rot, 0.34, 0.60, y0 - 0.02, m(4.0), m(4.9)))
    return S + apron(rot, y0, y1)


def _roznov_canopy(rot, y0, x0=A0, x1=A1):
    grey = (92, 98, 108)
    S = track_roof(rot, x0, x1, y0 + 0.03, m(4.0), depth=0.21, sheet=grey, post=grey, n=0, drop=1.0)
    S.append(rot.solid(box(x0, x1, y0 - 0.184, y0 - 0.176, m(3.3), m(3.95)), grey))
    for x in row(3, x0, x1):
        for d in (-0.030, 0.030):
            S.append(capsule(rot, (x, y0 - 0.150, 0), (x + d, y0 - 0.150, m(3.5)), 0.65, grey))
    return S


def _roznov_low(rot, snow, x0, x1, y0, y1, end=False):
    n = max(1, int(round((x1 - x0) / 0.15)))
    S = block(rot, snow, x0, x1, y0, y1, m(3.8), R_YELLOW, None, trim=(226, 196, 132), glass=(96, 76, 66), floors=((m(0.9), m(2.7)),), n=n, nside=2 if end else 0, w=0.05, socle=(176, 154, 122), socle_z=m(0.5), shape=None)
    S.append(roof_solid(rot, snow, x0, x1 + (0.03 if end else 0), y0 - 0.03, y1 + 0.03, m(3.8), m(1.8), R_ANTH, hip1=end, k=0.2))
    return S


def roznov_wing(rot, snow):
    """Rožnov pod Radhoštěm, the one-storey part with the hipped anthracite roof and the canopy"""
    return _roznov_low(rot, snow, A0, 0.94, 0.35, 0.70, True) + _roznov_canopy(rot, 0.32, A0, 0.97) + apron(rot, 0.35, 0.70)


# ----------------------------------------------------------------- Luhačovice, Valašské Klobouky
def luhacovice(rot, snow):
    """Luhačovice (1905), the terminus of the spa town: light yellow walls, white gables with grey folk ornament, dark red
    panels with white ornament at the corners, the name on red bands, red tiled roofs, a veranda on dark timber posts (photos
    Železniční stanice Luhačovice (listopad 2026); Luhačovice, nádraží)"""
    yellow, white, red, dark = (250, 242, 176), (244, 242, 236), (150, 46, 48), (112, 62, 54)
    y0, y1, H = 0.34, 0.70, m(4.2)
    roof = tiles((160, 78, 68), dark=0.86)
    fl = ((m(1.0), m(2.7)),)

    def panels(xa, xb, ya, yb):
        def f(ctx, out):
            ns = np.abs(ctx.n[:, 1]) > 0.7
            s = np.where(ns, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - ya), np.abs(ctx.y - yb)))
            out = paint(out, wall(ctx) & (s < 0.040), white)
            return ornament(ctx, out, wall(ctx) & (s > 0.008) & (s < 0.034) & (ctx.z > m(0.8)) & (np.mod(ctx.z, m(1.15)) > m(0.2)) & (ctx.z < m(4.0)), red, pitch=0.022)
        return f

    def gab(c):
        def f(ctx, out):
            out = flat(white, 4)(ctx)
            s, z = (ctx.x - c) * TW, (ctx.z - H - m(1.4)) * ZW
            r = np.hypot(s, z)
            curls = (np.abs(np.mod(r, 2.6) - 1.3) < 0.42) & (r > 3.2) & (np.mod(np.arctan2(z, s) * 5, 2.0) < 1.35)
            out = paint(out, curls, (158, 156, 160))
            return attic(c, H + m(1.3), w=0.020, h=m(0.8))(ctx, out)
        return f
    kw = dict(trim=(250, 250, 248), glass=PANE, socle=red, socle_z=m(0.6))
    S = block(rot, snow, 0.34, 0.95, y0, y1, H, yellow, None, floors=fl, xs=(0.45, 0.62, 0.78), nside=1, w=0.05, shape=None,
              extra=chain(panels(-9, 0.95, y0, y1), lambda ctx, out: ornament(ctx, out, seen(ctx, "N") & (np.abs(ctx.x - 0.70) < 0.034) & (ctx.z > m(1.0)) & (ctx.z < m(2.9)), red, pitch=0.022),
                          doors((0.53, 0.86), 0.05, m(2.7), (246, 246, 244))), **kw)
    S += end_gables(rot, snow, 0.20, 0.95, y0, y1, H, m(3.6), white, roof, 0.036, side_attic(0.52, H + m(1.2)))
    S += block(rot, snow, 0.07, 0.36, y0 - 0.05, y1 + 0.03, H, yellow, roof, floors=fl, xs=(0.155, 0.275), nside=2, w=0.044, shape="y", rise=m(3.6), over=0.040, gable=gab(0.215),
               extra=panels(0.07, 0.36, y0 - 0.05, y1 + 0.03), **kw)
    S += track_roof(rot, 0.36, 0.97, y0, m(3.9), depth=0.17, sheet=(108, 92, 88), post=dark, n=5, drop=1.2)
    for y in (y0 - 0.052, y1 + 0.031):                               # the name on its red band
        S.append(board(rot, 0.135, 0.295, y, m(3.3), m(4.1), red, white, pitch=0.018, t=0.004))
    S += [track_board(rot, 0.40, 0.56, y0 - 0.172, m(3.6), m(4.5)), chimney(rot, 0.60, 0.52, m(6.4), m(8.8), (190, 170, 150))]
    return S + apron(rot, y0, y1)


def klobouky(rot, snow):
    """Valašské Klobouky, the kind of the "Masaryk line" of 1928: a two-storey block of grey roughcast with red brick between
    the windows under a steep hipped roof with a small dormer, beside it a low hall under a large red tiled roof and a red
    timber veranda (photo Valašské Klobouky, nádraží)"""
    grey, brick, orange, red = (184, 178, 166), (166, 78, 62), (214, 160, 112), (168, 52, 52)
    y0, y1 = 0.30, 0.74
    old, new = tiles((132, 100, 92), dark=0.84), sheet_metal((158, 78, 74))

    def bricks(ctx, out):
        for a, b in ((m(1.2), m(2.8)), (m(4.6), m(6.2))):
            on = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.225) < 0.030) & (ctx.z > a) & (ctx.z < b)
            out = paint(out, on, brick)
        return out
    S = block(rot, snow, 0.05, 0.40, y0, y1, m(7.4), grey, None, trim=(246, 246, 242), glass=PANE, floors=((m(1.2), m(2.8)), (m(4.6), m(6.2))), xs=(0.16, 0.29), nside=3, w=0.056,
              socle=(150, 144, 132), socle_z=m(0.7), bands=((m(3.9), m(4.1), (206, 198, 178)),), shape=None, extra=bricks)
    S.append(roof_solid(rot, snow, 0.03, 0.42, y0 - 0.03, y1 + 0.03, m(7.4), m(3.6), old, True, True, 0.15))
    for y in (y0 + 0.07, y1 - 0.07):
        S.append(rot.solid(gable_prism(0.19, 0.26, y - 0.05, y + 0.05, m(8.1), m(9.4), "y"), (150, 118, 92)))
    S += block(rot, snow, 0.40, 0.95, y0 + 0.05, y1 - 0.04, m(3.8), orange, None, trim=(150, 96, 70), glass=(92, 72, 60), floors=((m(0.8), m(2.7)),), xs=(0.49, 0.60, 0.73, 0.85), nside=2, w=0.05, shape=None)
    S.append(roof_solid(rot, snow, 0.40, 0.975, y0 + 0.02, y1 - 0.01, m(3.8), m(3.6), new, False, True, 0.22))
    S += track_roof(rot, 0.41, 0.99, y0 + 0.05, m(3.9), depth=0.19, sheet=(180, 76, 72), post=red, n=0, drop=1.4)
    for x in (0.44, 0.70, 0.96):
        y = y0 - 0.125
        S.append(rot.solid(box(x - 0.014, x + 0.014, y - 0.012, y + 0.012, 0, m(3.4)), red))
        for d in (-0.055, 0.055):
            S.append(capsule(rot, (x, y, m(2.2)), (x + d, y, m(3.4)), 0.7, red))
    S += [track_board(rot, 0.52, 0.80, y0 - 0.02, m(4.1), m(5.0)), chimney(rot, 0.30, 0.52, m(9.8), m(12.2), (156, 92, 76))]
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- Valašské Meziříčí
def _valmez(tower):
    def model(rot, snow):
        """Valašské Meziříčí (1937-39), late functionalism: white concrete walls with wide window strips, at one end a tower block
        of four floors, then two floors, then one; blue letters on white boards, a brown canopy along the platform (photos
        Valašské Meziříčí, nádraží 1, 3; the street side was not seen and follows the track side)"""
        white, y0, y1 = (240, 240, 236), 0.30, 0.74
        kw = dict(trim=(210, 208, 200), glass=(104, 112, 118), socle=(158, 154, 146), socle_z=m(0.8), shape=None, frame=0.004)
        if tower:
            S = block(rot, snow, 0.05, 0.50, y0 - 0.02, y1 + 0.02, m(13.0), white, None, floors=((m(1.2), m(2.7)), (m(4.4), m(5.9)), (m(7.9), m(9.4)), (m(11.0), m(11.9))), xs=(0.17, 0.38), nside=3, w=0.10, mullion=0.005, **kw)
            S += [gutter(rot, 0.05, 0.50, y0 - 0.022, y1 + 0.022, m(13.0), m(0.3), (190, 188, 180)), flat_roof(rot, 0.05, 0.50, y0 - 0.02, y1 + 0.02, m(13.25), (128, 126, 122))]
            S += block(rot, snow, 0.50, A1, y0, y1, m(7.6), white, None, floors=((m(1.2), m(2.7)), (m(4.6), m(6.1))), xs=(0.60, 0.74, 0.88), nside=0, w=0.08, **kw)
            S += [gutter(rot, 0.50, A1, y0 - 0.002, y1 + 0.002, m(7.6), m(0.3), (190, 188, 180)), flat_roof(rot, 0.50, A1, y0, y1, m(7.85), (128, 126, 122))]
            blue = (56, 92, 148)
            for y in (y0 - 0.026, y1 + 0.021):
                S.append(board(rot, 0.09, 0.47, y, m(6.6), m(7.4), (236, 236, 230), blue, pitch=0.027, t=0.005))
            for x in (0.14, 0.20, 0.32):
                S.append(capsule(rot, (x, 0.5, m(13)), (x, 0.5, m(14.6)), 0.35, (170, 172, 172)))
        else:
            S = block(rot, snow, A0, 0.96, y0, y1, m(4.8), white, None, floors=((m(1.0), m(3.0)),), n=6, nside=2, w=0.09, doors=((0.5, 0.05, m(3.0)),), **kw)
            S += [gutter(rot, A0, 0.96, y0 - 0.002, y1 + 0.002, m(4.8), m(0.3), (190, 188, 180)), flat_roof(rot, A0, 0.96, y0, y1, m(5.05), (128, 126, 122))]
        a, b = (0.52, A1) if tower else (A0, 0.98)
        S += track_roof(rot, a, b, y0, m(4.4), depth=0.19, sheet=(120, 84, 74), post=(88, 72, 68), n=3, drop=0.4)
        S.append(rot.solid(box(a, b, y0 - 0.194, y0 - 0.186, m(3.9), m(4.6)), (108, 62, 52)))
        return S + apron(rot, y0, y1)
    return model


# ----------------------------------------------------------------- Kroměříž
K_CREAM, K_FOOT, K_ROOF = (248, 226, 170), (196, 120, 90), tiles((92, 90, 92), dark=0.86)


def _kromeriz(main):
    def model(rot, snow):
        """Kroměříž (1880): a cream block with a terracotta foot under dark roofs, beside it a projecting part with a broad gable,
        then a lower middle with a glazed arcade to the street and a second, smaller gable; to the tracks a long veranda on white
        V-shaped posts (photos Kroměříž staniční budova (2023); Kroměříž, nádraží 1)"""
        y0, y1 = 0.32, 0.72
        kw = dict(trim=(222, 186, 128), glass=PANE, socle=K_FOOT, socle_z=m(0.9), w=0.044)
        fl = ((m(1.2), m(3.0)), (m(4.9), m(6.5)))
        if main:
            S = block(rot, snow, 0.04, 0.90, y0, y1, m(7.8), K_CREAM, None, floors=fl, xs=(0.12, 0.25, 0.38), nside=2, bands=((m(4.0), m(4.3), (232, 198, 138)),), shape=None, **kw)
            S += end_gables(rot, snow, 0.04, 0.80, y0, y1, m(7.8), m(2.8), K_CREAM, K_ROOF, 0.034, side_attic(0.52, m(8.9), trim=(222, 186, 128)))
            S += block(rot, snow, 0.50, 0.98, y0 - 0.03, y1 + 0.04, m(8.2), K_CREAM, K_ROOF, floors=fl, xs=(0.62, 0.74, 0.86), nside=0, bands=((m(4.0), m(4.3), (232, 198, 138)),), shape="y", rise=m(3.0), over=0.042,
                       gable=attic(0.74, m(9.4), trim=(222, 186, 128)), doors=((0.74, 0.06, m(3.0)),), extra=corners(0.50, 0.98, (236, 206, 148), 0.020), **kw)
            S += [board(rot, 0.64, 0.84, y1 + 0.041, m(7.0), m(7.8)), chimney(rot, 0.24, 0.52, m(9.4), m(12), (166, 92, 74))]
        else:
            S = block(rot, snow, A0, 0.95, y0 + 0.02, y1 - 0.03, m(6.6), K_CREAM, None, floors=((m(1.2), m(3.0)), (m(4.7), m(5.7))), xs=(0.06, 0.16, 0.26, 0.36, 0.46, 0.90), nside=2, shape=None, **kw)
            S += end_gables(rot, snow, A0, 0.95, y0 + 0.02, y1 - 0.03, m(6.6), m(2.4), K_CREAM, K_ROOF, 0.030)
            S += block(rot, snow, 0.54, 0.84, y0 - 0.01, y1, m(7.0), K_CREAM, K_ROOF, floors=((m(1.2), m(3.0)), (m(4.7), m(6.1))), xs=(0.61, 0.69, 0.77), nside=0, shape="y", rise=m(2.4), over=0.036,
                       gable=attic(0.69, m(8.0), trim=(222, 186, 128)), **kw)

            def arcade(ctx):
                out = flat((96, 106, 110), 5)(ctx)
                return np.where(((np.mod(ctx.x, 0.028) < 0.005) | (np.mod(ctx.z, m(1.1)) < 0.4))[:, None], np.array((58, 60, 62), float), out)
            S += [rot.solid(box(0.0, 0.52, y1 - 0.03, y1 + 0.03, 0, m(3.6)), mat=arcade), rot.solid(box(-0.01, 0.53, y1 - 0.03, y1 + 0.04, m(3.6), m(3.9)), (110, 112, 112), snow=True), chimney(rot, 0.30, 0.52, m(8), m(10.4), (166, 92, 74))]
        a, b = (0.02, A1) if main else (A0, 0.98)
        yv = y0 - 0.03 if main else y0
        S += track_roof(rot, a, b, yv, m(4.2), depth=0.18, sheet=(146, 88, 76), post=(238, 236, 228), n=0, drop=0.8)
        for x in row(4, a, b):
            for d in (-0.030, 0.030):
                S.append(capsule(rot, (x, y0 - 0.185, 0), (x + d, y0 - 0.185, m(3.7)), 0.5, (238, 236, 228)))
        S.append(track_board(rot, 0.36, 0.60, y0 - 0.216, m(3.5), m(4.4)))
        return S + apron(rot, y0, y1)
    return model


def kromeriz_bus(rot, snow):
    """Kroměříž, the hall of the bus station: two floors of dark red panels in white and aluminium frames, a rough concrete
    pier, a glazed ground floor at the entrance (photo Kroměříž, autobusové nádraží (4))"""
    x0, x1, y0, y1, H, red = 0.08, 0.92, 0.22, 0.74, m(7.2), (156, 36, 50)

    def mat(ctx):
        s = along(ctx)
        out = flat(red, 6)(ctx)
        glass = ((ctx.z > m(4.4)) & (ctx.z < m(6.0))) | ((ctx.z > m(1.0)) & (ctx.z < m(2.7)))
        out = paint(out, wall(ctx) & glass, (118, 134, 146))
        ent = seen(ctx) & (np.abs(ctx.x - 0.50) < 0.17) & (ctx.z < m(3.3))
        out = paint(out, ent, (74, 88, 96))
        out = paint(out, wall(ctx) & ((np.mod(s, 0.056) < 0.007) | (np.abs(ctx.z - m(3.5)) < 0.6) | (np.abs(ctx.z - m(6.0)) < 0.35) | (np.abs(ctx.z - m(4.4)) < 0.35)), (226, 226, 226))
        return paint(out, ent & (np.mod(ctx.x, 0.085) < 0.009), (190, 60, 48))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), gutter(rot, x0, x1, y0 - 0.004, y1 + 0.004, H, m(0.35), (214, 216, 218)), flat_roof(rot, x0, x1, y0, y1, H + m(0.3), (140, 138, 134)),
         rot.solid(box(0.27, 0.33, y1 - 0.02, y1 + 0.075, 0, H + m(0.7)), mat=flat((186, 180, 168), 18)), rot.solid(box(0.67, 0.73, y1 - 0.02, y1 + 0.075, 0, H + m(0.7)), mat=flat((186, 180, 168), 18)),
         rot.solid(box(0.33, 0.67, y1, y1 + 0.06, m(3.3), m(3.8)), (206, 208, 208), snow=True), board(rot, 0.40, 0.60, y1 + 0.061, m(3.35), m(3.8), (40, 52, 92), (240, 240, 240))]
    return S + apron(rot, y0, y1)


def hradiste_bus(rot, snow):
    """Uherské Hradiště, the hall of the bus station: a two-storey blue block with strips of windows between white piers, the
    white name along the parapet, a flat blue canopy before the glazed ground floor (photo Uherské Hradiště, autobusové
    nádraží)"""
    x0, x1, y0, y1, H, blue = 0.05, 0.95, 0.24, 0.74, m(7.4), (84, 134, 186)

    def mat(ctx):
        s = along(ctx)
        out = flat(blue, 5)(ctx)
        up = wall(ctx) & (ctx.z > m(4.4)) & (ctx.z < m(6.0))
        out = paint(out, up, (112, 130, 148))
        out = paint(out, up & (np.mod(s, 0.105) < 0.018), (232, 234, 234))
        lo = wall(ctx) & (ctx.z < m(3.1)) & (ctx.z > m(0.3))
        out = paint(out, lo, (66, 78, 90))
        return paint(out, lo & (np.mod(s, 0.105) < 0.016), (206, 210, 212))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), gutter(rot, x0, x1, y0 - 0.004, y1 + 0.004, H, m(0.3), (60, 104, 156)), flat_roof(rot, x0, x1, y0, y1, H + m(0.25), (150, 150, 148))]
    for a, b in ((y1, y1 + 0.10), (y0 - 0.10, y0)):
        S.append(rot.solid(box(x0 + 0.08, x1 - 0.08, a, b, m(3.2), m(3.8)), (62, 110, 166), snow=True))
        for x in row(4, x0 + 0.10, x1 - 0.10):
            yy = b - 0.012 if a > 0.5 else a + 0.012
            S.append(rot.solid(box(x - 0.007, x + 0.007, yy - 0.007, yy + 0.007, 0, m(3.2)), (206, 210, 212)))
    for y in (y0 - 0.006, y1 + 0.002):
        S.append(board(rot, x0 + 0.06, x1 - 0.06, y, m(6.25), m(7.2), blue, (246, 246, 246), pitch=0.030, t=0.004))
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- Bystřice pod Hostýnem
B_BLUE = (40, 88, 178)


def _bystrice(hall):
    def model(rot, snow):
        """Bystřice pod Hostýnem (1970), the "Brussels style": a high hall with relief panels of aluminium over a glazed front, a
        glass wall in blue frames beside them, a square clock, wide steps; the long low part of grey-brown roughcast with
        piers of light brick; along the tracks a veranda of blue corrugated sheet on blue posts (photos Bystřice pod
        Hostýnem, nádraží (001); Bystřice pod Hostýnem stanice)"""
        y0, y1 = 0.30, 0.72
        x0, x1 = (0.06, A1) if hall else (A0, 0.96)
        H = m(7.4) if hall else m(4.4)

        def mat(ctx):
            s, n = seen(ctx), seen(ctx, "N")
            if not hall:
                out = flat((166, 156, 142), 14)(ctx)
                u = np.mod(ctx.x, 0.32)
                out = paint(out, wall(ctx) & ((u < 0.055) | (ctx.z < m(0.7))), (214, 158, 126))
                w = (s | n) & (u > 0.075) & (np.mod(u - 0.075, 0.085) < 0.052) & (ctx.z > m(1.2)) & (ctx.z < m(2.8))
                return paint(paint(out, w, (246, 246, 244)), w & (np.mod(u - 0.075, 0.085) > 0.007) & (np.mod(u - 0.075, 0.085) < 0.045) & (ctx.z > m(1.35)) & (ctx.z < m(2.65)), PANE)
            out = flat((208, 210, 210), 5)(ctx)
            a, b = np.mod(ctx.x, 0.066) / 0.066, np.mod(ctx.z, m(1.05)) / m(1.05)
            out = np.where((a + b < 1)[:, None], out + 10, out - 16)
            glass = (ctx.x > 0.66) & (ctx.z > m(0.6)) | (ctx.z < m(3.4))
            out = paint(out, wall(ctx) & glass, (132, 158, 178))
            fr = glass & ((np.mod(along(ctx), 0.075) < 0.008) | (np.mod(ctx.z, m(1.7)) < 0.45))
            out = paint(out, wall(ctx) & fr, B_BLUE)
            c = s & (np.abs(ctx.x - 0.54) < 0.036) & (np.abs(ctx.z - m(4.9)) < m(0.62))
            out = paint(out, c, (40, 42, 46))
            out = paint(out, c & (np.abs(ctx.x - 0.54) < 0.030) & (np.abs(ctx.z - m(4.9)) < m(0.50)), (244, 244, 240))
            return paint(out, c & (((np.abs(ctx.x - 0.54) < 0.004) & (ctx.z > m(4.9)) & (ctx.z < m(5.3))) | ((np.abs(ctx.z - m(4.9)) < 0.35) & (ctx.x > 0.54) & (ctx.x < 0.562))), (30, 30, 32))
        S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), gutter(rot, x0 - 0.01, x1 + (0.01 if x1 < 1 else 0), y0 - 0.012, y1 + 0.012, H, m(0.4), B_BLUE), flat_roof(rot, x0, x1, y0, y1, H + m(0.35), (140, 138, 134))]
        if hall:
            S += [rot.solid(box(0.10, 0.64, y1, y1 + 0.13, m(3.4), m(3.9)), B_BLUE, snow=True), rot.solid(box(0.12, 0.62, y1, y1 + 0.10, 0, m(0.45)), (150, 146, 140))]
            for x in (0.13, 0.37, 0.61):
                S.append(rot.solid(box(x - 0.007, x + 0.007, y1 + 0.110, y1 + 0.124, 0, m(3.4)), B_BLUE))
            S.append(track_board(rot, 0.36, 0.64, y0 - 0.002, m(4.6), m(5.6)))
        S += track_roof(rot, x0, x1, y0, m(3.9), depth=0.20, sheet=(52, 104, 194), post=B_BLUE, n=4, drop=0.6)
        S.append(rot.solid(box(x0, x1, y0 - 0.204, y0 - 0.196, m(3.3), m(4.0)), B_BLUE))
        return S + apron(rot, y0, y1)
    return model


# ----------------------------------------------------------------- Staré Město u Uherského Hradiště
def _stare_mesto(main):
    def model(rot, snow):
        """Staré Město u Uherského Hradiště, bright yellow: at the ends two-storey parts that turn broad gables with cornices to the
        tracks, between them a long part with a row of small windows under an orange tiled roof, along the platform a veranda on
        brown posts (photo Staré Město u Uherského Hradiště staniční budova (listopad 2024))"""
        yellow, light, y0, y1 = (250, 222, 74), (252, 238, 150), 0.32, 0.74
        roof = tiles((186, 112, 78), dark=0.86)
        kw = dict(trim=(250, 248, 238), glass=PANE, socle=(196, 170, 110), socle_z=m(0.6), w=0.044)
        a, b = (0.03, A1) if main else (A0, A1)
        S = block(rot, snow, a, b, y0 + 0.01, y1 - 0.02, m(6.2), yellow, None, floors=((m(1.0), m(2.9)), (m(4.6), m(5.5))), xs=(0.60, 0.70, 0.80, 0.90) if main else row(8, A0, A1), nside=0, shape=None, **kw)
        S.append(roof_solid(rot, snow, 0.3 if main else A0, A1, y0 - 0.02, y1 + 0.01, m(6.2), m(2.2), roof))
        if main:
            S += block(rot, snow, 0.05, 0.50, y0 - 0.03, y1 + 0.03, m(7.4), yellow, roof, floors=((m(1.0), m(2.9)), (m(4.8), m(6.4))), xs=(0.15, 0.275, 0.40), nside=2, bands=((m(3.9), m(4.2), light),), shape="y", rise=m(3.0),
                       over=0.030, gable=chain(lambda ctx, out: paint(out, ctx.z < m(7.9), light), attic(0.275, m(9.0), trim=(250, 248, 238))), extra=corners(0.05, 0.50, light, 0.018), **kw)
            S += [chimney(rot, 0.18, 0.50, m(9.6), m(12.2), (206, 186, 160)), chimney(rot, 0.40, 0.56, m(9.0), m(11.6), (206, 186, 160))]
        S += track_roof(rot, 0.03 if main else A0, A1, y0 - 0.03, m(4.0), depth=0.17, sheet=(150, 100, 82), post=(112, 66, 58), n=4, drop=0.6)
        S.append(track_board(rot, 0.56, 0.84, y0 - 0.204, m(3.4), m(4.3)) if main else board(rot, 0.36, 0.64, y1 - 0.019, m(3.4), m(4.2)))
        return S + apron(rot, y0, y1)
    return model


# ----------------------------------------------------------------- Hulín
def _hulin(main):
    def model(rot, snow):
        """Hulín, the building between the tracks: at one end a two-storey cream block with its gable and round window to the
        platform, brown lines between the floors; behind it the long low part under a red sheet roof with a veranda on thin brown
        posts on both sides (photos Hulín nádraží 1; Železniční stanice Hulín)"""
        cream, brown, y0, y1 = (250, 238, 200), (166, 112, 84), 0.30, 0.70
        roof = sheet_metal((166, 80, 72))
        kw = dict(trim=(206, 164, 122), glass=(110, 96, 88), socle=(222, 206, 168), socle_z=m(0.6), w=0.044)
        S = []
        a, b = (0.44, A1) if main else (A0, 0.95)
        S += block(rot, snow, a, b, y0 + 0.02, y1 - 0.02, m(4.2), cream, None, floors=((m(0.9), m(2.8)),), xs=(0.54, 0.66, 0.78, 0.90) if main else row(6, A0, 0.95), nside=2, shape=None, **kw)
        S.append(roof_solid(rot, snow, a, b + (0 if main else 0.025), y0 - 0.01, y1 + 0.01, m(4.2), m(2.6), roof, False, not main, 0.2))
        for face, yy in ((1, y0 + 0.02), (-1, y1 - 0.02)):
            if face == 1:
                S += track_roof(rot, a, b, yy, m(4.0), depth=0.17, sheet=(154, 78, 70), post=(122, 72, 62), n=4, drop=1.2)
            else:
                S.append(rot.solid(lambda p, yy=yy: np.maximum(sd_box(p, (a, yy, m(3.4)), (b, yy + 0.17, m(4.4))), np.abs(p[2] / ZW - (m(4.0) - 1.2 * np.clip((p[1] / TW - yy) / 0.17, 0, 1))) * 0.8 - 0.45),
                                   mat=season_snow(sheet_metal((154, 78, 70)), snow, 0.5)))
                for x in row(4, a, b):
                    S.append(rot.solid(box(x - 0.005, x + 0.005, yy + 0.153, yy + 0.163, 0, m(3.7)), (122, 72, 62)))
        if main:
            def rnd(ctx, out):
                on = np.abs(ctx.n[:, 1]) > 0.7
                d = np.hypot((ctx.x - 0.25) * TW, (ctx.z - m(8.6)) * ZW)
                return paint(paint(out, on & (d < 2.6), (206, 164, 122)), on & (d < 1.6), (96, 92, 92))
            S += block(rot, snow, 0.05, 0.45, y0 - 0.06, y1 + 0.06, m(7.4), cream, roof, floors=((m(1.0), m(2.7)), (m(4.8), m(6.4))), xs=(0.14, 0.25, 0.36), nside=3, bands=((m(3.7), m(3.9), brown), (m(4.2), m(4.35), brown)), shape="y",
                       rise=m(2.8), over=0.030, gable=rnd, **kw)
            S.append(chimney(rot, 0.70, 0.50, m(6), m(8.6), (206, 190, 166)))
        S += [track_board(rot, 0.58, 0.82, y0 - 0.152, m(3.3), m(4.2)) if main else track_board(rot, 0.36, 0.62, y0 - 0.152, m(3.3), m(4.2)), chimney(rot, 0.86 if main else 0.40, 0.50, m(6), m(8.6), (206, 190, 166))]
        return S + apron(rot, y0, y1, (172, 168, 160), (172, 168, 160))
    return model


# ----------------------------------------------------------------- Velké Karlovice, Karolinka
def karlovice(rot, snow):
    """Velké Karlovice (1908), type 16/H of the state railways: a plain block of five axes in grey-beige roughcast whose broad
    dark brown gable holds a third floor, before it a red-brown timber veranda with glazed ends (photo Velké Karlovice,
    Staniční budova (říjen 2026))"""
    beige, x0, x1, y0, y1, H, red = (190, 176, 158), 0.12, 0.88, 0.32, 0.72, m(7.0), (132, 48, 46)
    roof = sheet_metal((92, 70, 64))
    white = (246, 246, 246)
    kw = dict(trim=white, glass=(120, 132, 148), socle=(160, 148, 132), socle_z=m(0.6), w=0.052)
    fl = ((m(1.0), m(2.8)), (m(4.4), m(6.0)))
    S = block(rot, snow, x0, x1, y0, y1, H, beige, None, floors=fl, xs=(0.21, 0.79), nside=2, shape=None, **kw)
    S.append(roof_solid(rot, snow, x0 - 0.035, x1 + 0.035, y0 - 0.035, y1 + 0.035, H, m(2.4), roof))
    S += end_gables(rot, snow, x0, x1, y0, y1, H, m(2.2), beige, roof, 0.034, side_attic(0.52, H + m(0.9)))

    def third(ctx, out):
        on = np.abs(ctx.n[:, 1]) > 0.7
        for c in (0.39, 0.50, 0.61):
            out = paint(out, on & (np.abs(ctx.x - c) < 0.033) & (ctx.z > m(7.2)) & (ctx.z < m(8.7)), white)
            out = paint(out, on & (np.abs(ctx.x - c) < 0.026) & (ctx.z > m(7.35)) & (ctx.z < m(8.55)), (120, 132, 148))
        return out
    S += block(rot, snow, 0.28, 0.72, y0 - 0.012, y1 + 0.012, m(7.8), beige, roof, floors=fl, xs=(0.39, 0.50, 0.61), nside=0, shape="y", rise=m(3.4), over=0.050, gable=third, extra=third, **kw)
    S += track_roof(rot, 0.05, 0.95, y0 - 0.01, m(3.9), depth=0.19, sheet=(148, 58, 56), post=red, n=4, drop=1.0)
    for x in (0.06, 0.94):                                             # the glazed ends of the veranda
        S.append(rot.solid(box(x - 0.004, x + 0.004, y0 - 0.18, y0 - 0.012, 0, m(3.3)), mat=lambda ctx: np.where(((ctx.z < m(1.2)) | (np.mod(ctx.y, 0.03) < 0.006) | (np.mod(ctx.z, m(0.6)) < 0.4))[:, None],
                                                                                                             np.array(red, float), np.array((150, 160, 162), float))))
    S += [rot.solid(box(0.34, 0.94, y0 - 0.182, y0 - 0.176, m(0.85), m(1.05)), red), track_board(rot, 0.41, 0.59, y0 - 0.014, m(6.15), m(6.9)), chimney(rot, 0.36, 0.55, m(9), m(12), (150, 96, 80))]
    return S + apron(rot, y0, y1)


def karolinka(rot, snow):
    """Karolinka, the new small halt building: a flat frame of light concrete, a waiting room of glass with dark mullions, then a
    wall of rough stone and one of brown boards, thin steel canopies (photos Karolinka, Staniční budova (říjen 2026); … z ulice)"""
    conc, y0, y1, H = (208, 204, 194), 0.36, 0.64, m(3.6)

    def mat(ctx):
        out = flat(conc, 6)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        z = (ctx.z > m(0.3)) & (ctx.z < m(3.0))
        g = z & ((ns & (ctx.x > 0.13) & (ctx.x < 0.46)) | ((ctx.n[:, 0] < -0.7) & (ctx.y > y0 + 0.03) & (ctx.y < y1 - 0.03)))
        out = paint(out, g, (118, 138, 144))
        out = paint(out, g & (np.mod(along(ctx), 0.030) < 0.005), (52, 56, 60))
        st = z & ns & (ctx.x > 0.56) & (ctx.x < 0.70)
        out = np.where(st[:, None], flat((156, 148, 136), 34)(ctx), out)
        bd = z & ns & (ctx.x > 0.75) & (ctx.x < 0.89)
        return np.where(bd[:, None], np.where((np.mod(ctx.z, 1.1) < 0.3)[:, None], np.array((112, 74, 56), float), np.array((146, 98, 74), float)), out)
    S = [rot.solid(box(0.09, 0.50, y0, y1, 0, H), mat=mat), rot.solid(box(0.50, 0.92, y0 + 0.02, y1 - 0.02, 0, m(3.2)), mat=mat),
         rot.solid(box(0.10, 0.49, y0 + 0.01, y1 - 0.01, H, H + 0.5), (176, 176, 172), snow=True), rot.solid(box(0.51, 0.91, y0 + 0.03, y1 - 0.03, m(3.2), m(3.2) + 0.5), (176, 176, 172), snow=True),
         track_board(rot, 0.12, 0.27, y0 - 0.001, m(2.9), m(3.6)), board(rot, 0.14, 0.28, y1 + 0.001, m(2.9), m(3.6))]
    for y in (y0 - 0.075, y1 + 0.005):
        S.append(rot.solid(box(0.16, 0.90, y, y + 0.07, m(3.0), m(3.12)), (76, 96, 104), snow=True))
    S.append(rot.solid(box(0.60, 0.74, y1 + 0.09, y1 + 0.13, 0, m(0.8)), mat=flat((156, 50, 54), 40)))
    return S + apron(rot, y0, y1, (176, 172, 164), (186, 178, 170))


holesov = long_house((250, 238, 186), sheet_metal((148, 154, 160)), (238, 196, 92), n=10, gable=None, corner=(238, 196, 92), bands=((m(3.7), m(4.2), (242, 206, 108)), (m(6.8), m(7.2), (242, 206, 108))),
                     frames=(248, 248, 244), socle=(196, 110, 80), veranda=(186, 84, 56), vroof=(196, 92, 62), forked=True, chims=(0.30,), chim=(196, 170, 140),
                     extra=lambda ctx, out: paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & ((np.abs(ctx.x - 0.34) < 0.010) | (np.abs(ctx.x - 0.66) < 0.010)), (238, 196, 92)))
holesov.__doc__ = """Holešov: a long two-storey house in light yellow with ochre strips and bands under a grey sheet roof, a long orange-red
timber veranda (photo Holešov staniční budova (2023))"""
otrokovice = long_house((248, 232, 180), tiles((182, 104, 76), dark=0.86), (226, 200, 148), n=9, bands=((m(3.9), m(4.1), (226, 200, 148)),), frames=(150, 104, 76), socle=(206, 186, 140),
                        veranda=(150, 152, 150), vroof=(176, 180, 184), chims=(0.22, 0.60), chim=(196, 170, 140))
otrokovice.__doc__ = """Otrokovice: a long plain two-storey house, cream, brown window frames on the ground floor, a red tiled roof with wide
eaves, before it the light roof of platform 1 (photos Nádraží Otrokovice, z ulice; Otrokovice, nádraží (1))"""

MODELS = {
    "zlk_hradiste_gable": slovacko(True, False), "zlk_hradiste_wing": slovacko(False, False), "zlk_brod_gable": slovacko(True, True), "zlk_brod_wing": slovacko(False, True),
    "zlk_vsetin_end": _vsetin(True), "zlk_vsetin_middle": _vsetin(False), "zlk_roznov_main": roznov_main, "zlk_roznov_wing": roznov_wing, "zlk_luhacovice": luhacovice, "zlk_klobouky": klobouky,
    "zlk_valmez_tower": _valmez(True), "zlk_valmez_wing": _valmez(False), "zlk_kromeriz_main": _kromeriz(True), "zlk_kromeriz_wing": _kromeriz(False), "zlk_kromeriz_bus": kromeriz_bus,
    "zlk_hradiste_bus": hradiste_bus, "zlk_bystrice_hall": _bystrice(True), "zlk_bystrice_wing": _bystrice(False), "zlk_stare_mesto_main": _stare_mesto(True), "zlk_stare_mesto_wing": _stare_mesto(False),
    "zlk_hulin_main": _hulin(True), "zlk_hulin_wing": _hulin(False), "zlk_karlovice": karlovice, "zlk_karolinka": karolinka, "zlk_holesov": holesov, "zlk_otrokovice": otrokovice,
}

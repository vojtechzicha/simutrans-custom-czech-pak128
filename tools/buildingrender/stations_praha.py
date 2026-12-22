"""Railway station buildings of Prague as 1x1 station extensions, on stationkit.py: the frame
of stations.py (street front at large y, platforms at small y).

After photographs of vlakemjednoduse.cz and Wikipedia looked at on 2026-12-22, named per
model. Long buildings are shortened to one tile or cut into pieces that join along the track:
Praha hl.n. is Clock + Wing + Hall + Wing (repeat the wing).
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stationkit import (apron, block, board, capsule, chimney, clock, letters, paint, rusticate, seen, track_roof)
from stations import DARK, box, gutter, row
from stations_olk import arches, flat_roof
from village import flat, gable_prism, gable_roof, hip_prism, m, sd_ellipsoid, season_snow, sheet_metal, tiles

# ----------------------------------------------------------------- Praha hl.n.
STONE, SAND, REDT, PANEL = (226, 212, 188), (206, 172, 116), tiles((206, 96, 66), 1.8), (178, 62, 50)


def hln_hall(rot, snow):
    """Praha hl.n., the middle of Fanta's building of 1901-09: the great half-round window in a
    broad stone arch, the green iron awning over the doors, red panels in the gable above, two towers
    with clocks, sand-coloured lantern storeys and glazed caps, the red dome of the hall behind
    (photos Secesní budova Hlavního nádraží, PragerHbf Jugst 1 and 3)"""
    y0, y1, H = 0.24, 0.72, m(10.6)
    xc, zc, r = 0.5, m(3.9), 0.165

    def front(ctx):
        out = flat(STONE, 6)(ctx)
        f = seen(ctx)
        d = np.hypot((ctx.x - xc) * TW, (ctx.z - zc) * ZW) / TW
        up = ctx.z >= zc
        out = paint(out, f & up & (d < r + 0.055), (240, 230, 210))
        out = paint(out, f & up & (np.abs(d - r - 0.055) < 0.004), (190, 176, 150))
        win = f & up & (d < r)
        out = paint(out, win, (70, 84, 76))
        out = paint(out, win & ((np.mod(ctx.x - xc + 0.011, 0.055) < 0.009) | (np.abs(np.mod(ctx.z - zc, m(1.5)) - 0.4) < 0.4)), (84, 130, 100))
        door = f & (ctx.z < m(3.0)) & (np.abs(ctx.x - xc) < 0.17)
        out = paint(out, door, (112, 48, 38))
        out = paint(out, door & (np.mod(ctx.x - 0.33, 0.057) < 0.016), STONE)
        pan = f & (ctx.z > m(8.2)) & (ctx.z < m(9.9)) & (np.abs(ctx.x - xc) < 0.20) & (d > r + 0.065)
        out = paint(out, pan, PANEL)
        return paint(out, pan & (np.mod(ctx.x - 0.31, 0.045) < 0.013), (244, 236, 220))

    def attic(p):
        k = np.abs(p[0] / TW - xc)
        top = H + m(2.6) - m(8.0) * np.clip(k - 0.05, 0, 1) - m(2.0) * (k > 0.052)
        return np.maximum(sd_box(p, (0.28, y1 - 0.05, H - 1), (0.72, y1 + 0.004, H + m(2.8))), (p[2] / ZW - top) * 0.5)

    def attic_mat(ctx):
        out = flat(STONE, 5)(ctx)
        w = seen(ctx) & (np.abs(ctx.z - (H + m(0.6))) < 2.0) & (np.abs(ctx.x - xc) < 0.10) & (np.mod(ctx.x - 0.40, 0.034) < 0.020)
        return paint(out, w, (96, 84, 78))
    S = [rot.solid(box(0.24, 0.76, 0.50, y1, 0, H), mat=front), rot.solid(attic, mat=attic_mat),
         rot.solid(box(0.28, 0.72, 0.50, y1 - 0.04, H, H + 0.6), (150, 146, 140), snow=True)]
    # the domed hall behind the front

    def drum(ctx):
        out = flat((234, 214, 170), 4)(ctx)
        ang = np.arctan2(ctx.y - 0.42, ctx.x - xc)
        return paint(out, (ctx.z > m(7.6)) & (ctx.z < m(9.2)) & (np.mod(ang, 0.24) < 0.13), (96, 92, 92))
    S.append(rot.solid(lambda p: sd_cyl_z(p, xc, 0.42, 0.215, 0, m(9.8)), mat=drum))
    S.append(rot.solid(lambda p: np.maximum(sd_ellipsoid(p, xc, 0.42, m(9.6), 0.225, 0.225, m(4.0)), (m(9.8) - p[2] / ZW) * ZW),
                       mat=season_snow(REDT, snow, 0.4)))
    S.append(rot.solid(lambda p: sd_cyl_z(p, xc, 0.42, 0.030, m(13.2), m(14.4)), SAND))
    # the two towers
    for tx in (0.155, 0.845):
        def tower(ctx, tx=tx):
            out = flat(STONE, 6)(ctx)
            out = paint(out, ctx.z > m(10.8), SAND)
            side = np.abs(ctx.n[:, 2]) < 0.5
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - tx, ctx.y - 0.665)
            out = paint(out, side & (np.abs(s) < 0.030) & (((ctx.z > m(0.6)) & (ctx.z < m(2.8))) | ((ctx.z > m(4.2)) & (ctx.z < m(6.2))) | ((ctx.z > m(6.9)) & (ctx.z < m(8.4)))), (104, 72, 62))
            out = paint(out, side & ((np.abs(ctx.z - m(3.5)) < 0.8) | (np.abs(ctx.z - m(6.55)) < 0.6)), (242, 232, 214))
            for f in "SN":
                out = clock(ctx, out, tx, m(9.6), 5.0, f, dial=(150, 176, 186), rim=(150, 116, 72))
            return clock(ctx, clock(ctx, out, 0.665, m(9.6), 5.0, "E", (150, 176, 186), (150, 116, 72), "y"), 0.665, m(9.6), 5.0, "W", (150, 176, 186), (150, 116, 72), "y")
        S.append(rot.solid(box(tx - 0.085, tx + 0.085, 0.58, 0.75, 0, m(11.4)), mat=tower))
        S.append(gutter(rot, tx - 0.098, tx + 0.098, 0.567, 0.763, m(11.4), m(0.4), SAND))

        def lantern(ctx, tx=tx):
            ang = np.arctan2(ctx.y - 0.665, ctx.x - tx)
            out = flat(SAND, 8)(ctx)
            return paint(out, (np.mod(ang + 0.2, np.pi / 4) < 0.42) & (ctx.z > m(12.4)) & (ctx.z < m(14.2)), (104, 80, 56))
        S.append(rot.solid(lambda p, tx=tx: sd_cyl_z(p, tx, 0.665, 0.070, m(11.6), m(14.6)), mat=lantern))
        S.append(rot.solid(lambda p, tx=tx: sd_cyl_z(p, tx, 0.665, 0.080, m(14.6), m(15.0)), SAND, snow=True))
        S.append(rot.solid(lambda p, tx=tx: sd_ellipsoid(p, tx, 0.665, m(15.0), 0.052, 0.052, m(1.7)), (126, 146, 152)))
        S.append(capsule(rot, (tx, 0.665, m(16.4)), (tx, 0.665, m(17.4)), 0.5, (90, 90, 88)))
    # the two-storey ring round the dome towards the tracks
    S += block(rot, snow, 0.10, 0.90, 0.28, 0.52, m(6.6), STONE, sheet_metal((150, 146, 140)), trim=(244, 234, 216), glass=(96, 90, 90),
               floors=((m(3.7), m(5.4)),), n=8, w=0.05, nside=1, shape="flat", bands=((m(3.0), m(3.4), (240, 228, 204)),))
    # low links to the wings, awning, letters
    for x0, x1 in ((-0.05, 0.10), (0.90, 1.05)):
        S += _hln_arcade(rot, snow, x0, x1, 1)
    S.append(rot.solid(box(0.30, 0.70, y1, y1 + 0.10, m(3.3), m(3.7)), (78, 126, 98), snow=True))
    for x in row(5, 0.31, 0.69):
        S.append(capsule(rot, (x, y1 + 0.09, m(3.3)), (x, y1, m(1.9)), 0.4, (64, 106, 82)))
    S.append(letters(rot, 0.38, 0.62, y1 + 0.095, m(3.7), m(4.4), (240, 240, 236), 0.024))
    return S + apron(rot, 0.24, y1 + 0.03, (166, 160, 152), (168, 164, 158))


def _hln_arcade(rot, snow, x0, x1, n):
    y0, y1, H = 0.30, 0.70, m(6.8)
    xs = [max(x0, 0) + (min(x1, 1) - max(x0, 0)) * (k + 0.5) / n for k in range(n)]
    w = min(0.085, (min(x1, 1) - max(x0, 0)) / n * 0.62)
    low, up = arches(xs, w, 0, m(1.9), (92, 74, 66), (244, 234, 216)), arches(xs, w * 0.8, m(3.7), m(4.9), (96, 90, 90), (244, 234, 216))
    lown, upn = arches(xs, w, 0, m(1.9), (92, 74, 66), (244, 234, 216), -1), arches(xs, w * 0.8, m(3.7), m(4.9), (96, 90, 90), (244, 234, 216), -1)

    def mat(ctx):
        out = flat(STONE, 6)(ctx)
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & ((np.abs(ctx.z - m(3.2)) < 0.8) | (ctx.z > H - m(0.5))), (240, 228, 204))
        return upn(ctx, lown(ctx, up(ctx, low(ctx, out))))
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), gutter(rot, x0, x1, y0 - 0.014, y1 + 0.014, H, m(0.35), (232, 218, 192)),
            rot.solid(gable_prism(x0 - 0.1, x1 + 0.1, y0 - 0.014, y1 + 0.014, H + m(0.35), H + m(2.7), "x") if x1 - x0 > 0.5 else
                      (lambda p: np.maximum(gable_prism(x0 - 0.1, x1 + 0.1, y0 - 0.014, y1 + 0.014, H + m(0.35), H + m(2.7), "x")(p),
                                            np.maximum(x0 * TW - p[0], p[0] - x1 * TW))), mat=season_snow(REDT, snow))]


def hln_wing(rot, snow):
    """Praha hl.n., a piece of the long two-storey wings: an arcade below, round-headed windows
    above, a red tile roof (photo PragerHbf Jugst 1)"""
    return _hln_arcade(rot, snow, -0.05, 1.05, 6) + apron(rot, 0.30, 0.70, (166, 160, 152), (168, 164, 158))


def hln_clock(rot, snow):
    """Praha hl.n., the pavilion at the end of the wings: a four-storey palace of pale stone with red
    panels, a red roof and the dark clock tower at its corner (photos Praha hlavní nádraží, celkový pohled
    and 2022; drawing of 1909)"""
    x0, x1, y0, y1, H = 0.06, 0.92, 0.24, 0.76, m(11.8)
    fl = ((m(1.0), m(2.8)), (m(4.0), m(5.8)), (m(6.8), m(8.4)), (m(9.3), m(10.6)))

    def panels(ctx, out):
        wall = np.abs(ctx.n[:, 2]) < 0.5
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - x0, ctx.y - y0)
        is_wall = np.abs(out - np.array(STONE, float)).sum(-1) < 30
        return paint(out, wall & is_wall & (ctx.z > m(6.6)) & (ctx.z < m(10.8)) & (np.mod(s, 0.1433) < 0.022), PANEL)
    S = block(rot, snow, x0, x1, y0, y1, H, STONE, REDT, trim=(244, 234, 216), glass=(86, 88, 94), floors=fl, n=6, nside=4, w=0.052, socle=(196, 182, 158),
              socle_z=m(0.7), bands=((m(3.3), m(3.7), (240, 228, 204)), (m(6.2), m(6.5), (240, 228, 204)), (H - m(0.6), H, SAND)), shape="hip", ridge=0.45, rise=m(3.0),
              extra=panels, cornice=SAND)
    tx, ty = 0.80, 0.64

    def tower(ctx):
        out = flat((108, 88, 66), 8)(ctx)
        for f, c, ax in (("S", tx, "x"), ("N", tx, "x"), ("E", ty, "y"), ("W", ty, "y")):
            out = clock(ctx, out, c, m(14.0), 5.4, f, axis=ax)
        return out
    S += [rot.solid(box(tx - 0.085, tx + 0.085, ty - 0.085, ty + 0.085, H, m(15.6)), mat=tower),
          rot.solid(box(tx - 0.10, tx + 0.10, ty - 0.10, ty + 0.10, m(15.6), m(15.9)), (92, 76, 58), snow=True),
          rot.solid(lambda p: sd_ellipsoid(p, tx, ty, m(15.9), 0.075, 0.075, m(1.5)), (74, 72, 66)),
          capsule(rot, (tx, ty, m(17.2)), (tx, ty, m(18.0)), 0.6, (150, 124, 72))]
    return S + apron(rot, y0, y1, (166, 160, 152), (168, 164, 158))


# ----------------------------------------------------------------- Masarykovo nádraží
def masarykovo(rot, snow):
    """Masarykovo nádraží, the front of the train shed on Havlíčkova: a wall of brown glass in dark
    green iron under two gables with rows of white rosettes, the little arched porch of red wood
    between them, a plastered base; behind it the tiled shed roof with its glazed ridge, open to the
    platforms (photo Praha-Masarykovo nádraží 00)"""
    y0, y1 = 0.12, 0.76
    green, glass, base = (48, 82, 66), (126, 86, 66), (232, 206, 144)
    spans = ((0.0, 0.40, m(6.2), m(10.0)), (0.56, 1.0, m(6.2), m(10.6)))
    roof = sheet_metal((112, 132, 118), 0.03)

    def prof(x):
        z = np.full(np.shape(x), m(6.2))
        for a, b, e, t in spans:
            c, h = (a + b) / 2, (b - a) / 2
            z = np.where((x >= a) & (x <= b), e + (t - e) * (1 - np.abs(x - c) / h), z)
        k = np.abs(x - 0.48) / 0.08
        return np.where(k < 1, m(7.2) + m(0.8) * (1 - k), z)

    def wall(p):
        return np.maximum(sd_box(p, (0.0, y1 - 0.02, 0), (1.0, y1, m(11.0))), (p[2] / ZW - prof(p[0] / TW)) * 0.55)

    def front(ctx):
        out = flat(glass, 16)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, (np.mod(ctx.x, 0.016) < 0.003) | (np.mod(ctx.z, m(0.55)) < 0.35), (92, 78, 62))
        out = paint(out, (np.mod(ctx.x, 0.1) < 0.010) | (np.abs(ctx.z - m(4.6)) < 1.0), green)
        d = prof(ctx.x) - ctx.z
        out = paint(out, d < m(0.75), green)
        out = paint(out, f & (np.abs(d - m(0.40)) < 0.7) & (np.mod(ctx.x, 0.026) < 0.011), (236, 232, 214))
        out = paint(out, f & (np.abs(ctx.z - m(4.6)) < 0.6) & (np.mod(ctx.x, 0.026) < 0.011), (236, 232, 214))
        out = paint(out, ctx.z < m(1.2), base)
        porch = np.abs(ctx.x - 0.48) < 0.062
        head = np.hypot((ctx.x - 0.48) * TW, (ctx.z - m(5.0)) * ZW) < 0.052 * TW
        out = paint(out, f & porch, green)
        out = paint(out, f & porch & (np.abs(ctx.x - 0.48) < 0.054) & ((ctx.z < m(5.0)) | head), (170, 84, 46))
        return paint(out, f & (np.abs(ctx.x - 0.48) < 0.034) & (ctx.z < m(4.2)), (52, 44, 40))
    S = [rot.solid(wall, mat=front)]
    for a, b, e, t in spans:
        c = (a + b) / 2

        def shed(ctx, c=c):
            out = roof(ctx)
            ridge = (np.abs(ctx.x - c) < 0.055) & (ctx.n[:, 2] > 0.3)
            pane = np.where((np.mod(ctx.y, 0.05) < 0.008)[:, None], np.array((96, 116, 104), float), np.array((176, 196, 196), float))
            return np.where(ridge[:, None], pane, out)
        S.append(rot.solid(gable_roof(a - 0.005, b + 0.005, y0, y1 - 0.01, e, t + 0.8, 1.6, "y"), mat=season_snow(shed, snow, 0.4)))
        for y in (0.16, 0.30, 0.44, 0.58):
            for x in (a + 0.015, b - 0.015):
                S.append(rot.solid(lambda p, x=x, y=y: sd_cyl_z(p, x, y, 0.008, 0, e), green))
        S.append(rot.solid(box(a + 0.01, b - 0.01, y0 + 0.02, y0 + 0.03, e - m(0.8), e), (134, 66, 44)))
    S.append(rot.solid(box(0.40, 0.56, y0, y1 - 0.01, m(5.9), m(6.2)), (122, 136, 126), snow=True))
    S.append(rot.solid(box(0.42, 0.54, 0.22, 0.60, 0, m(3.0)), mat=flat((236, 214, 160), 5), snow=True))
    return S + apron(rot, y0, y1, (154, 150, 144), (198, 194, 184)) + [rot.solid(box(0.0, 1.0, y0, y1, 0, 0.4), (198, 194, 184))]


# ----------------------------------------------------------------- Smíchov
def smichov(rot, snow):
    """Praha-Smíchov (1953-56): walls of travertine; on the left the closed block with the name on
    its roof, on the right the hall with a deep row of windows between fins, in front the long flat
    canopy over shops and doors (photo Nádraží Praha-Smíchov, vstup)"""
    y0, y1 = 0.26, 0.66
    trav = (218, 204, 176)

    def slabs(ctx):
        out = flat(trav, 9)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return np.where(((np.mod(s, 0.045) < 0.003) | (np.mod(ctx.z, m(0.9)) < 0.3))[:, None], out - 20, out)

    def hall(ctx):
        out = slabs(ctx)
        for f in "SN":
            on = seen(ctx, f) & (ctx.z > m(5.2)) & (ctx.z < m(7.9)) & (ctx.x > 0.36) & (ctx.x < 0.98)
            out = paint(out, on, (76, 82, 88))
            out = paint(out, on & (np.mod(ctx.x - 0.36, 0.062) < 0.020), (230, 220, 196))
        return out

    def shops(ctx):
        out = flat((206, 196, 176), 6)(ctx)
        f = seen(ctx) & (ctx.z < m(2.9))
        out = paint(out, f & (np.mod(ctx.x, 0.12) > 0.014), (84, 92, 98))
        for a, c in ((0.42, (226, 200, 52)), (0.54, (196, 60, 48)), (0.90, (72, 142, 92))):
            out = paint(out, f & (ctx.x > a) & (ctx.x < a + 0.07) & (ctx.z > m(1.9)), c)
        return out
    return [rot.solid(box(0.02, 0.32, y0, y1 + 0.02, 0, m(11.2)), mat=slabs), flat_roof(rot, 0.02, 0.32, y0, y1 + 0.02, m(11.2), (150, 148, 142)),
            rot.solid(box(0.32, 1.02, y0, y1, 0, m(9.0)), mat=hall), flat_roof(rot, 0.32, 1.02, y0, y1, m(9.35), (150, 148, 142)),
            gutter(rot, 0.32, 1.02, y0 - 0.006, y1 + 0.006, m(9.0), m(0.35), (232, 222, 198)),
            letters(rot, 0.06, 0.29, y1 + 0.01, m(11.2), m(12.2), (74, 78, 84), 0.026),
            rot.solid(box(-0.02, 1.02, y1 + 0.02, y1 + 0.10, 0, m(3.0)), mat=shops),
            rot.solid(box(-0.05, 1.05, y1, y1 + 0.20, m(3.2), m(4.2)), mat=slabs, snow=True),
            rot.solid(box(0.24, 0.34, y1 + 0.20, y1 + 0.206, m(3.0), m(4.0)), (240, 206, 40)), board(rot, 0.35, 0.56, y1 + 0.20, m(3.0), m(4.0))] \
        + [rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 + 0.17, 0.009, 0, m(3.2)), (196, 190, 176)) for x in (0.08, 0.36, 0.64, 0.92)] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.6), 0.15, (176, 172, 162), (170, 166, 156), 4) + apron(rot, y0, y1, (150, 146, 140))


# ----------------------------------------------------------------- Bubny
def bubny(rot, snow):
    """Praha-Bubny (2025): the station under its platform deck: walls of pale grey fluted panels with
    a wide dark glass entrance, above them the open deck between concrete pillars under one great
    concrete slab with round lights, the black box of the stairs slanting up through it (photo
    Praha-Bubny 2025-08 11)"""
    y0, y1, zd, zs = 0.10, 0.82, m(5.6), m(11.8)
    conc, panel = (196, 192, 184), (206, 206, 200)

    def low(ctx):
        out = flat(panel, 4)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = np.where((np.mod(s, 0.012) < 0.0045)[:, None], out - 24, out)
        g = seen(ctx) & (ctx.x > 0.16) & (ctx.x < 0.80) & (ctx.z < m(3.3))
        out = paint(out, g, (44, 58, 62))
        out = paint(out, g & (np.mod(ctx.x, 0.064) < 0.004), (96, 110, 112))
        return paint(out, g & (np.abs(ctx.x - 0.44) < 0.10) & (np.abs(ctx.z - m(2.9)) < 0.9) & (np.mod(ctx.x, 0.02) < 0.014), (244, 244, 240))

    def slab(ctx):
        out = flat(conc, 6)(ctx)
        under = ctx.n[:, 2] < -0.5
        for hx in (0.25, 0.75):
            for hy in (0.28, 0.64):
                on = np.hypot(ctx.x - hx, ctx.y - hy) < 0.085
                out = paint(out, on & under, (236, 240, 214))
                out = paint(out, on & (ctx.n[:, 2] > 0.5), (150, 168, 172))
                out = paint(out, on & (ctx.n[:, 2] > 0.5) & (np.mod(ctx.x, 0.024) < 0.006), (112, 116, 118))
        return out
    S = [rot.solid(box(0.02, 0.98, y0 + 0.04, y1 - 0.03, 0, zd), mat=low, snow=True),
         rot.solid(box(0.0, 1.0, y0, y1, zs, zs + m(0.9)), mat=slab, snow=True),
         rot.solid(box(0.05, 0.95, y1 - 0.045, y1 - 0.040, zd, zd + m(1.1)), (170, 200, 204))]
    for x in row(5, 0.0, 1.0):
        for y in (y0 + 0.04, y1 - 0.05):
            S.append(rot.solid(box(x - 0.016, x + 0.016, y - 0.016, y + 0.016, zd, zs), conc))

    def stairs(p):
        k = (p[0] / TW - 0.30) / 0.34
        z = zd + (zs + m(1.6) - zd) * k
        return np.maximum(sd_box(p, (0.30, 0.52, zd), (0.64, 0.62, zs + m(2.0))), np.maximum(p[2] / ZW - z, z - m(1.5) - p[2] / ZW) * 0.55)
    S.append(rot.solid(stairs, (54, 58, 66)))
    S += [rot.solid(box(0.41, 0.425, y1 - 0.030, y1 - 0.026, m(3.4), m(4.2)), (222, 84, 40)),
          letters(rot, 0.435, 0.58, y1 - 0.024, m(3.5), m(4.1), (60, 64, 68), 0.020)]
    return S + apron(rot, y0, y1, (188, 184, 176), (188, 184, 176))


# ----------------------------------------------------------------- Radotín
def radotin(rot, snow):
    """Praha-Radotín (2023): one white slab roof with a raked edge over the dark glass waiting room, an
    open passage to the trains and the end of the white house, the Správa železnic sign on top (photo
    Praha-Radotín 2024-02 02)"""
    y0, y1, zr = 0.28, 0.68, m(4.6)
    white, dark = (242, 242, 238), (46, 52, 60)

    def room(ctx):
        out = flat((84, 104, 114), 8)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = paint(out, (np.mod(s, 0.058) < 0.006) | (np.abs(ctx.z - m(2.8)) < 0.4) | (ctx.z < m(0.4)), dark)
        return paint(out, (ctx.z > m(1.0)) & (ctx.z < m(2.4)) & (np.mod(s + 0.02, 0.116) < 0.030), (166, 148, 124))

    def slab(p):
        k = np.clip((p[2] / ZW - zr) / m(1.1), 0, 1)
        g = 0.06 * (1 - k)
        d = sd_box(p, (-0.02, y0 - 0.08, zr), (0.80, y1 + 0.16, zr + m(1.1)))
        return np.maximum(d, np.maximum((y0 - 0.08 + g) * TW - p[1], p[1] - (y1 + 0.16 - g) * TW) * 0.8)

    def house(ctx):
        out = flat((236, 236, 232), 3)(ctx)
        w = seen(ctx) & (ctx.z > m(5.0)) & (ctx.z < m(6.6)) & (np.abs(ctx.x - 0.90) < 0.035)
        out = paint(out, w, (62, 74, 88))
        return paint(out, seen(ctx) & (ctx.z < m(2.6)) & (np.abs(ctx.x - 0.90) < 0.035), dark)

    def sign(ctx):
        out = np.broadcast_to(np.array((196, 200, 202), float), (ctx.z.size, 3)).copy()
        return paint(out, ctx.x < 0.31, (214, 72, 44))
    return [rot.solid(box(0.02, 0.44, y0, y1, 0, zr), mat=room), rot.solid(slab, white, snow=True),
            rot.solid(box(0.72, 0.76, y1 + 0.02, y1 + 0.06, 0, zr), white), rot.solid(box(0.72, 0.76, y0, y0 + 0.04, 0, zr), white),
            rot.solid(box(0.54, 0.64, 0.40, 0.52, 0, zr), (214, 212, 206)), rot.solid(box(0.55, 0.63, 0.52, 0.525, m(1.6), m(2.6)), (38, 74, 150)),
            rot.solid(box(0.80, 1.0, y0 - 0.02, y1 + 0.10, 0, m(7.4)), mat=house),
            rot.solid(gable_prism(0.78, 1.02, y0 - 0.04, y1 + 0.12, m(7.4), m(9.2), "x"), mat=season_snow(sheet_metal((108, 104, 104)), snow)),
            rot.solid(lambda p: np.maximum(sd_box(p, (0.24, y1 + 0.02, zr + m(1.3)), (0.72, y1 + 0.03, zr + m(2.4))),
                                           np.where(p[0] / TW < 0.31, -1.0, (np.mod(p[0] / TW - 0.33, 0.034) - 0.024) * TW)), mat=sign),
            rot.solid(box(0.24, 0.72, y1 + 0.02, y1 + 0.028, zr + m(1.1), zr + m(1.25)), (150, 154, 158))] \
        + apron(rot, y0, y1, (178, 164, 152), (178, 176, 172)) + [rot.solid(box(0.0, 0.80, y0, y1, 0, 0.4), (168, 166, 160))]


# ----------------------------------------------------------------- Vršovice, Dejvice
def vrsovice(rot, snow):
    """Praha-Vršovice (1880): sand-yellow with paler surrounds, two gabled pavilions of three storeys at
    the ends, a pedimented middle with three round-headed doors, brick chimneys on a dark roof (photo
    Praha-Vršovice 2023-02 82)"""
    y0, y1 = 0.28, 0.70
    wall, trim, roof = (238, 214, 164), (250, 236, 202), sheet_metal((92, 78, 72))
    kw = dict(wall=wall, roof=roof, trim=trim, glass=(92, 88, 84), w=0.036, socle=(196, 176, 140), socle_z=m(0.8), bands=((m(4.0), m(4.4), trim),))
    fl = ((m(5.2), m(6.7)),)

    def low(xs, w=0.044):
        a, b = arches(xs, w, m(1.3), m(2.7), (92, 88, 84), trim), arches(xs, w, m(1.3), m(2.7), (92, 88, 84), trim, -1)
        return lambda ctx, out: b(ctx, a(ctx, out))
    xs = row(8, 0.08, 0.92)
    S = block(rot, snow, 0.04, 0.96, y0 + 0.02, y1 - 0.02, m(7.6), floors=fl, xs=xs, rise=m(1.8), extra=low(xs), **kw)
    for x0, x1 in ((0.0, 0.24), (0.76, 1.0)):
        xs = row(2, x0 + 0.02, x1 - 0.02)
        S += block(rot, snow, x0, x1, y0 - 0.02, y1 + 0.04, m(9.8), floors=fl + ((m(8.0), m(9.0)),), xs=xs, shape="y", rise=m(2.2), over=0.035, extra=low(xs), **kw)
    xs = row(3, 0.40, 0.60)

    def tri(ctx, out):
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - m(8.9)) * ZW)
        return paint(out, d < 2.2, (110, 96, 82))
    S += block(rot, snow, 0.385, 0.615, y0, y1 + 0.01, m(8.0), floors=fl, xs=xs, shape="y", rise=m(1.9), over=0.03, extra=low(xs, 0.052), gable=tri, **kw)
    return S + [chimney(rot, x, 0.5, m(8.6), m(10.8), (168, 84, 66)) for x in (0.31, 0.69)] + [board(rot, 0.42, 0.58, y1 + 0.01, m(7.0), m(7.7), wall, (110, 84, 60))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.4), 0.14, (112, 104, 98), (52, 50, 50), 7) + apron(rot, y0, y1, (150, 148, 144))


def dejvice(rot, snow):
    """Praha-Dejvice (1873): pale yellow-green, the middle house of three storeys with round-headed windows
    under a balustrade, long single-storey wings with tall arches, the green iron verandah along the
    platform (photos of December 2021, 06 and 23)"""
    y0, y1 = 0.29, 0.70
    wall, trim, glass = (234, 230, 192), (250, 248, 226), (96, 96, 90)

    def arcs(xs, w, rows):
        fs = [arches(xs, w, a, b, glass, trim, s) for a, b in rows for s in (1, -1)]

        def f(ctx, out):
            for g in fs:
                out = g(ctx, out)
            return out
        return f
    kw = dict(wall=wall, trim=trim, glass=glass, socle=(206, 200, 176), socle_z=m(0.7))
    zinc = sheet_metal((146, 152, 148))
    S = block(rot, snow, -0.02, 1.02, y0 + 0.02, y1 - 0.02, m(5.0), roof=zinc, xs=(), rise=m(1.1), extra=arcs(row(8), 0.066, ((m(0.9), m(2.9)),)),
              bands=((m(4.4), m(5.0), trim),), nside=0, **kw)
    S += block(rot, snow, 0.27, 0.73, y0, y1 + 0.02, m(10.6), roof=zinc, floors=((m(8.6), m(9.8)),), n=7, w=0.030, shape="flat",
               extra=arcs(row(7, 0.27, 0.73), 0.040, ((m(0.9), m(2.7)), (m(5.6), m(7.2)))), bands=((m(4.6), m(5.0), trim), (m(8.0), m(8.4), trim)), **kw)

    def rail(p):
        d = np.maximum(sd_box(p, (0.26, y0 - 0.01, m(10.9)), (0.74, y1 + 0.03, m(11.6))), -sd_box(p, (0.27, y0, m(10.0)), (0.73, y1 + 0.02, m(13.0))))
        u = np.mod(p[0] / TW + p[1] / TW, 0.022)
        return np.maximum(d, np.where((p[2] / ZW > m(11.45)) | (p[2] / ZW < m(11.0)), -1.0, (u - 0.013) * TW))
    S.append(rot.solid(rail, trim))
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.4), 0.15, (120, 142, 122), (64, 96, 74), 9) + apron(rot, y0, y1, (156, 152, 146))


MODELS = {f"praha_{k}": v for k, v in dict(
    hln_hall=hln_hall, hln_wing=hln_wing, hln_clock=hln_clock, masarykovo=masarykovo, smichov=smichov, bubny=bubny, radotin=radotin,
    vrsovice=vrsovice, dejvice=dejvice).items()}

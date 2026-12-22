"""Station buildings (výpravní budovy) of Brno and Jihomoravský kraj as 1x1
station extensions, on the renderer and helpers of village.py.

Model frame as there: x east, y south, the street front at large y, the
platforms at small y; layout 0 faces south. The engine turns an extension
towards the stop beside it (gen_stops.building_sheet), so a building placed
next to a platform shows it its back and the street its front.

A tile stands for about 24 m. Long buildings are cut into pieces that join
along x (east-west beside an east-west track): the middle pavilion once, the
wing as often as needed on either side. Heights are real, 4 px per metre, times
the object's own stretch; a wall may be at most 64 px above the back corner of
its tile (images have height level 0 only), which is why the tall Brno hl.n.
keeps a smaller stretch than the small country stations.

After Wikimedia Commons photographs looked at on 2026-12-22, named per model.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from village import (Facade, SNOW, flat, gable_prism, gable_roof, hip_prism, linden, m, paving, pyramid, season_snow,
                     sheet_metal, tiles, union)

GLASS = (70, 82, 96)
DARK = (44, 48, 54)
WHITE = (238, 236, 228)


def box(x0, x1, y0, y1, z0, z1):
    return lambda p: sd_box(p, (x0, y0, z0), (x1, y1, z1))


def windows(face, centres, w, z0, z1, kind="window"):
    return [(face, c - w / 2, c + w / 2, z0, z1, kind) for c in centres]


def row(n, lo=0.0, hi=1.0):
    """n positions evenly over lo..hi, half a step from the ends: a row that
    carries on over the tile edge"""
    return [lo + (hi - lo) * (k + 0.5) / n for k in range(n)]


def both(op):
    """the same openings on the back (N) as on the front (S)"""
    return op + [("N",) + o[1:] for o in op if o[0] == "S"]


def gutter(rot, x0, x1, y0, y1, z, t, color):
    """a cornice / eaves strip round a box at height z, t px tall"""
    return rot.solid(box(x0, x1, y0, y1, z, z + t), color, snow=True)


# ----------------------------------------------------------------- Brno hl.n.
BRNO_TRIM = (250, 249, 244)
BRNO_ROOF = (96, 88, 82)


def hln_wing(rot, snow):
    """Brno hl.n., a piece of the long wings: three storeys of white neo-
    Renaissance front with shops under a string course, round-headed windows on
    the first floor, a bracketed cornice, a low dark roof (photos Brno hlavní
    nádraží 1, hlavní budova 2024-10-31)"""
    y0, y1, H = 0.26, 0.72, m(13.2)
    xs = row(6)
    op = both(windows("S", row(3), 0.21, m(0.4), m(3.4), "shop") + windows("S", xs, 0.062, m(5.2), m(7.9))
              + windows("S", xs, 0.062, m(9.2), m(11.3)))
    fac = Facade(WHITE, op, {"window": GLASS, "shop": DARK, "frame": BRNO_TRIM}, socle=(150, 146, 138), socle_z=m(0.4),
                 bands=[(m(4.0), m(4.5), BRNO_TRIM), (m(8.4), m(8.7), BRNO_TRIM), (H - m(0.9), H, (214, 210, 200))],
                 framed=("window",), frame=0.010, frame_z=m(0.3), mullion=0.004)
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=fac),
            gutter(rot, -0.1, 1.1, y0 - 0.014, y1 + 0.014, H, m(0.45), BRNO_TRIM),
            rot.solid(gable_prism(-0.2, 1.2, y0 - 0.016, y1 + 0.016, H + m(0.45), H + m(2.9), "x"), mat=season_snow(sheet_metal(BRNO_ROOF), snow)),
            rot.solid(box(0.22, 0.27, 0.40, 0.44, H, H + m(3.6)), (188, 150, 124)),
            rot.solid(box(0.72, 0.77, 0.54, 0.58, H, H + m(3.6)), (188, 150, 124)),
            paving(rot, 0, 1, y1, 1, (172, 168, 160), 0.04), paving(rot, 0, 1, 0, y0, (172, 168, 160), 0.04)]


def hln_hall(rot, snow):
    """Brno hl.n., the Art Nouveau entrance pavilion of the rebuilding of 1902-1905: a tall white Art Nouveau block with three high windows between paired
    columns, an attic with a balustrade, the dark mansard with its iron cresting
    and corner figures, the glass awning over the doors, and the clock tower on
    its left (photos průčelí hlavní budovy, main facade of station concours)"""
    x0, x1, y0, y1, H = 0.17, 0.94, 0.18, 0.78, m(14.2)
    xc = (0.415, 0.555, 0.695)
    op = windows("S", xc, 0.094, m(5.0), m(11.0), "tall") + windows("S", xc, 0.080, 0, m(3.3), "door")
    op += windows("S", (0.255, 0.865), 0.05, m(5.6), m(8.0)) + windows("N", row(4, x0, x1), 0.09, m(4.8), m(10.0), "tall")
    op += windows("E", (0.34, 0.50, 0.66), 0.07, m(5.2), m(9.0)) + windows("W", (0.30, 0.44), 0.07, m(5.2), m(9.0))
    fac = Facade((242, 240, 232), op, {"window": GLASS, "tall": (62, 74, 90), "door": DARK, "frame": BRNO_TRIM},
                 socle=(168, 164, 156), socle_z=m(0.6),
                 bands=[(m(4.1), m(4.5), BRNO_TRIM), (m(11.8), m(12.4), (206, 202, 190)), (H - m(0.5), H, BRNO_TRIM)],
                 framed=("tall", "window"), frame=0.010, frame_z=m(0.35), noise=4.0)

    def facade(ctx):
        out = fac(ctx)
        # glazing bars of the high windows
        f = np.abs(ctx.n[:, 1]) > 0.7
        for c in xc:
            bar = f & (np.abs(ctx.x - c) < 0.047) & (ctx.z > m(5.0)) & (ctx.z < m(11.0)) & (
                (np.mod(ctx.x - c + 0.047, 0.0313) < 0.005) | (np.abs(ctx.z - m(9.4)) < 0.45))
            out = np.where(bar[:, None], np.array((206, 204, 196), float), out)
        return out
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=facade),
         gutter(rot, x0 - 0.012, x1 + 0.012, y0 - 0.012, y1 + 0.012, H, m(0.4), BRNO_TRIM)]
    # paired half columns between the windows
    for c in (0.345, 0.485, 0.625, 0.765):
        for d in (-0.011, 0.011):
            S.append(rot.solid(lambda p, c=c + d: sd_cyl_z(p, c, y1 + 0.004, 0.009, m(4.5), m(11.8)), (248, 246, 240)))
    # attic, mansard with cresting, figures
    S.append(rot.solid(box(x0 + 0.03, x1 - 0.03, y0 + 0.03, y1 - 0.03, H, H + m(1.0)), (226, 222, 212), snow=True))
    zr0, zr1 = H + m(1.0), H + m(3.1)

    slopes = hip_prism(x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, zr0, zr0 + m(8.0), 0.18)

    def mansard(p):
        return np.maximum(slopes(p), p[2] - zr1 * ZW)
    slate = tiles((92, 94, 98), 1.8, 0.86)

    def mansard_mat(ctx):
        flat_top = ctx.n[:, 2] > 0.95
        return np.where(flat_top[:, None], np.array((128, 130, 128), float), slate(ctx))
    S.append(rot.solid(mansard, mat=season_snow(mansard_mat, snow, 0.8)))
    # the iron cresting: a thin fence round the edge of the flat top
    S.append(rot.solid(lambda p: np.maximum(np.abs(slopes((p[0], p[1], np.full_like(p[2], zr1 * ZW)))) - 0.4,
                                            np.maximum(zr1 * ZW - p[2], p[2] - (zr1 + 1.8) * ZW)), (52, 56, 60)))
    for fx in (x0 + 0.05, x1 - 0.05):
        S.append(rot.solid(lambda p, fx=fx: sd_capsule(p, (fx, y1 - 0.045, H + m(0.8)), (fx, y1 - 0.045, H + m(2.8)), 1.3), (58, 62, 58)))
        S.append(rot.solid(lambda p, fx=fx: sd_capsule(p, (fx - 0.035, y1 - 0.045, H + m(3.0)), (fx + 0.035, y1 - 0.045, H + m(2.2)), 0.8),
                           (58, 62, 58)))
    # awning
    S.append(rot.solid(box(0.33, 0.78, y1, y1 + 0.085, m(3.7), m(4.0)), (150, 170, 176), snow=True))
    S.append(rot.solid(box(0.33, 0.78, y1 + 0.078, y1 + 0.088, m(3.5), m(4.25)), (92, 98, 100)))
    # the clock tower
    tx0, tx1, ty0, ty1, TH = 0.03, 0.205, 0.58, 0.765, m(15.6)

    def tower(ctx):
        out = np.broadcast_to(np.array((244, 242, 234), float), (ctx.z.size, 3)).copy()
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - (tx0 + tx1) / 2, ctx.y - (ty0 + ty1) / 2)
        side = np.abs(ctx.n[:, 2]) < 0.5
        d = np.hypot(s * TW, (ctx.z - m(13.6)) * ZW)
        out = np.where((side & (d < 5.2))[:, None], np.array((96, 92, 84), float), out)
        out = np.where((side & (d < 4.2))[:, None], np.array((250, 250, 246), float), out)
        hand = side & (d < 3.6) & ((np.abs(s * TW) < 0.5) & (ctx.z > m(13.6)) | (np.abs(ctx.z - m(13.6)) < 0.4) & (s > 0))
        out = np.where(hand[:, None], np.array((30, 30, 32), float), out)
        win = side & (np.abs(s) < 0.028) & (((ctx.z > m(5.4)) & (ctx.z < m(7.8))) | ((ctx.z > m(9.2)) & (ctx.z < m(11.0))))
        out = np.where(win[:, None], np.array(GLASS, float), out)
        band = side & ((np.abs(ctx.z - m(4.3)) < 0.8) | (np.abs(ctx.z - m(11.7)) < 0.8))
        return np.where(band[:, None], np.array((214, 210, 200), float), out)
    S.append(rot.solid(box(tx0, tx1, ty0, ty1, 0, TH), mat=tower))
    S.append(gutter(rot, tx0 - 0.012, tx1 + 0.012, ty0 - 0.012, ty1 + 0.012, TH, m(0.4), BRNO_TRIM))
    for cx in (tx0 + 0.01, tx1 - 0.01):
        for cy in (ty0 + 0.01, ty1 - 0.01):
            S.append(rot.solid(lambda p, cx=cx, cy=cy: sd_cyl_z(p, cx, cy, 0.010, TH, TH + m(1.5)), BRNO_TRIM))
    S.append(rot.solid(pyramid((tx0 + tx1) / 2, (ty0 + ty1) / 2, 0.07, TH + m(0.4), TH + m(2.0)),
                       mat=season_snow(flat((74, 74, 78)), snow, 0.4)))
    # the low link to the wing on the east side
    S.append(paving(rot, 0, 1, y1, 1, (172, 168, 160), 0.04))
    S.append(paving(rot, 0, 1, 0, y0, (172, 168, 160), 0.04))
    return S


def kralovo_pole(rot, snow):
    """Brno-Královo Pole: the salmon-red windowless hall front with its dark
    vertical joints under a roof falling to one side, the deep entrance under a
    dark canopy with the letter boxes BRNO - KRÁLOVO POLE (photo Budovcova,
    železniční stanice 01)"""
    x0, x1, y0, y1 = 0.05, 0.95, 0.27, 0.74
    red, deep = (206, 108, 92), (150, 70, 58)

    def height(x):
        return m(10.2) - m(2.6) * (x / TW - x0) / (x1 - x0)

    def hall(p):
        d = sd_box(p, (x0, y0, 0), (x1, y1, m(11.0)))
        return np.maximum(d, (p[2] / ZW - height(p[0])) * 0.8)

    def mat(ctx):
        up = ctx.n[:, 2] > 0.6
        out = flat(red, 7)(ctx)
        f = ctx.n[:, 1] > 0.7
        joint = (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.x - x0, 0.15) < 0.006)
        out = np.where(joint[:, None], np.array(deep, float), out)
        rim = (~up) & (ctx.z > height(ctx.x * TW) - 1.6)
        out = np.where(rim[:, None], np.array((112, 58, 50), float), out)
        door = f & (ctx.x > 0.30) & (ctx.x < 0.76) & (ctx.z < m(3.2))
        out = np.where(door[:, None], np.array((58, 50, 48), float), out)
        glass = door & (ctx.x > 0.42) & (ctx.x < 0.64) & (np.mod(ctx.x, 0.055) > 0.006)
        out = np.where(glass[:, None], np.array((112, 126, 130), float), out)
        back = (ctx.n[:, 1] < -0.7) & (ctx.z > m(1.0)) & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.1) < 0.06)
        out = np.where(back[:, None], np.array(GLASS, float), out)
        return np.where(up[:, None], np.array(SNOW if snow else (110, 106, 104), float), out)

    def sign(ctx):
        letters = (np.mod(ctx.x, 0.030) < 0.021) & (np.abs(ctx.z - m(4.35)) < 1.0) & (ctx.n[:, 1] > 0.7)
        return np.where(letters[:, None], np.array((214, 218, 220), float), np.array((66, 62, 62), float))
    return [rot.solid(hall, mat=mat),
            rot.solid(box(0.26, 0.80, y1, y1 + 0.09, m(3.2), m(3.7)), (74, 68, 66), snow=True),
            rot.solid(box(0.31, 0.75, y1 + 0.045, y1 + 0.065, m(3.8), m(4.9)), mat=sign),
            paving(rot, 0.03, 0.97, y1, 0.98, (138, 134, 130), 0.05), paving(rot, 0.03, 0.97, 0, y0, (172, 164, 150), 0.05)]


# ----------------------------------------------------------------- Břeclav
BRE_WALL, BRE_TRIM = (238, 222, 182), (250, 244, 224)


def breclav_wing(rot, snow):
    """Břeclav, a piece of the long wings: two storeys, cream with light window
    frames, a low grey roof (photos Břeclav nádraží, nádraží 20240814-01)"""
    y0, y1, H = 0.28, 0.70, m(8.0)
    xs = row(5)
    op = both(windows("S", xs, 0.075, m(1.3), m(3.4)) + windows("S", xs, 0.070, m(5.0), m(6.8)))
    fac = Facade(BRE_WALL, op, {"window": GLASS, "frame": BRE_TRIM}, socle=(170, 160, 138), socle_z=m(0.7),
                 bands=[(m(4.0), m(4.35), BRE_TRIM), (H - m(0.5), H, BRE_TRIM)], framed=("window",), frame=0.009, frame_z=m(0.22),
                 mullion=0.004)
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=fac),
            rot.solid(gable_prism(-0.2, 1.2, y0 - 0.02, y1 + 0.02, H, H + m(2.6), "x"),
                      mat=season_snow(sheet_metal((132, 134, 136)), snow)),
            paving(rot, 0, 1, y1, 1, (168, 162, 152), 0.045), paving(rot, 0, 1, 0, y0, (168, 162, 152), 0.045)]


def breclav_hall(rot, snow):
    """Břeclav, the entrance pavilion: a taller cream block with five round-
    headed windows over the flat-roofed porch, the parapet with the name
    (photo Břeclav nádraží)"""
    x0, x1, y0, y1, H = 0.12, 0.88, 0.22, 0.72, m(10.6)
    xs = row(5, 0.19, 0.81)
    op = windows("S", xs, 0.078, m(4.7), m(7.3), "arch") + windows("N", xs, 0.078, m(4.7), m(8.0), "arch")
    op += windows("N", row(4, 0.19, 0.81), 0.09, 0, m(2.8), "door") + windows("E", (0.38, 0.56), 0.07, m(5.0), m(7.4))
    op += windows("W", (0.38, 0.56), 0.07, m(5.0), m(7.4))
    teal = (88, 132, 140)
    fac = Facade(BRE_WALL, op, {"window": GLASS, "arch": teal, "door": DARK, "frame": BRE_TRIM}, socle=(170, 160, 138),
                 socle_z=m(0.7), bands=[(m(3.8), m(4.2), BRE_TRIM), (m(8.9), m(9.3), BRE_TRIM), (H - m(0.4), H, BRE_TRIM)],
                 framed=("arch", "window"), frame=0.011, frame_z=m(0.25))

    def facade(ctx):
        out = fac(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        for c in xs:                                       # the round heads
            d = np.hypot((ctx.x - c) * TW, (ctx.z - m(7.3)) * ZW)
            head = f & (ctx.n[:, 1] > 0) & (ctx.z >= m(7.3))
            out = np.where((head & (d < 4.5))[:, None], np.array(BRE_TRIM, float), out)
            out = np.where((head & (d < 3.5))[:, None], np.array(teal, float), out)
        name = (ctx.n[:, 1] > 0.7) & (np.abs(ctx.z - m(9.85)) < 1.1) & (np.abs(ctx.x - 0.5) < 0.13) & (np.mod(ctx.x, 0.034) < 0.022)
        return np.where(name[:, None], np.array((34, 74, 140), float), out)
    porch = Facade((232, 226, 208), windows("S", row(5, 0.16, 0.84), 0.09, m(0.3), m(2.7), "door"), {"door": DARK, "frame": BRE_TRIM})
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=facade),
            gutter(rot, x0 - 0.01, x1 + 0.01, y0 - 0.01, y1 + 0.01, H, m(0.35), BRE_TRIM),
            rot.solid(box(x0 + 0.02, x1 - 0.02, y0 + 0.02, y1 - 0.02, H, H + m(0.35) + 0.25), (132, 134, 134), snow=True),
            rot.solid(box(0.10, 0.90, y1, y1 + 0.12, 0, m(3.2)), mat=porch),
            gutter(rot, 0.09, 0.91, y1, y1 + 0.13, m(3.2), m(0.4), (150, 152, 152)),
            # the wings' ends run up to the pavilion
            rot.solid(box(-0.1, x0, 0.28, 0.70, 0, m(8.0)), mat=Facade(BRE_WALL, [], {"frame": BRE_TRIM}, bands=[
                (m(4.0), m(4.35), BRE_TRIM), (m(7.5), m(8.0), BRE_TRIM)], socle=(170, 160, 138), socle_z=m(0.7))),
            rot.solid(box(x1, 1.1, 0.28, 0.70, 0, m(8.0)), mat=Facade(BRE_WALL, [], {"frame": BRE_TRIM}, bands=[
                (m(4.0), m(4.35), BRE_TRIM), (m(7.5), m(8.0), BRE_TRIM)], socle=(170, 160, 138), socle_z=m(0.7))),
            rot.solid(inter_x(gable_prism(-0.2, 1.2, 0.26, 0.72, m(8.0), m(10.6), "x"), x0, x1),
                      mat=season_snow(sheet_metal((132, 134, 136)), snow)),
            paving(rot, 0, 1, y1 + 0.12, 1, (168, 162, 152), 0.045), paving(rot, 0, 1, 0, y0, (168, 162, 152), 0.045)]


def inter_x(fn, x0, x1):
    """the parts of a solid west of x0 and east of x1"""
    return lambda p: np.maximum(fn(p), np.minimum(p[0] - x0 * TW, x1 * TW - p[0]))


# ----------------------------------------------------------------- Znojmo
def znojmo(rot, snow):
    """Znojmo: the 1980s block with its blank white panel front carrying the
    blue ZNOJMO and the ČD sign, the window grid framed in brown brick at one
    end, the low brick entrance; pale blue towards the tracks (photos Znojmo
    Bahnhof3, GuentherZ 0070, železniční stanice)"""
    x0, x1, y0, y1, H = 0.04, 0.96, 0.30, 0.70, m(11.4)
    brick, white, blue = (128, 74, 56), (244, 246, 248), (30, 72, 150)

    def mat(ctx):
        n = ctx.n
        out = flat(white, 3)(ctx)
        f = n[:, 1] > 0.7
        panel = f & (np.mod(ctx.x, 0.12) < 0.004)
        out = np.where(panel[:, None], np.array((222, 226, 230), float), out)
        g = f & (ctx.x > 0.64) & (ctx.x < 0.88) & (ctx.z < m(9.4))
        out = np.where(g[:, None], np.array(brick, float), out)
        win = g & (np.mod(ctx.x - 0.64, 0.06) > 0.012) & (np.mod(ctx.z, m(2.35)) > m(0.75))
        out = np.where(win[:, None], np.array((150, 176, 190), float), out)
        name = f & (np.abs(ctx.z - m(8.6)) < 1.7) & (ctx.x > 0.10) & (ctx.x < 0.34) & (np.mod(ctx.x - 0.10, 0.040) < 0.026)
        out = np.where(name[:, None], np.array(blue, float), out)
        logo = f & (np.abs(ctx.z - m(8.6)) < 2.6) & (np.abs(ctx.x - 0.49) < 0.040)
        ring = logo & ((np.abs(ctx.x - 0.49) > 0.024) | (np.abs(ctx.z - m(8.6)) > 1.4) | (np.abs(ctx.z - m(8.6)) < 0.45))
        out = np.where(ring[:, None], np.array(blue, float), out)
        b = n[:, 1] < -0.7
        out = np.where(b[:, None], np.array((176, 204, 228), float), out)
        bw = b & (np.mod(ctx.x, 0.10) > 0.03) & (np.mod(ctx.z, m(3.6)) > m(1.2)) & (np.mod(ctx.z, m(3.6)) < m(2.9))
        out = np.where(bw[:, None], np.array(GLASS, float), out)
        return np.where((n[:, 2] > 0.6)[:, None], np.array(SNOW if snow else (138, 138, 136), float), out)
    entry = Facade(brick, windows("S", (0.16, 0.26, 0.36), 0.07, 0, m(2.8), "door"), {"door": (90, 112, 122), "frame": WHITE})
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat),
            rot.solid(box(0.07, 0.45, y1, y1 + 0.12, 0, m(3.5)), mat=entry),
            gutter(rot, 0.05, 0.47, y1, y1 + 0.14, m(3.5), m(0.7), (236, 238, 238)),
            paving(rot, 0.02, 0.98, y1, 0.98, (160, 154, 146), 0.045), paving(rot, 0.02, 0.98, 0, y0, (160, 156, 148), 0.045)]


# ----------------------------------------------------------------- country stations
RED_ROOF = (178, 92, 62)


def kyjov(rot, snow):
    """Kyjov: the white two-storey house with the gabled middle risalit under a
    red tiled roof, the low flat wing beside it, the blue entrance canopy with
    the name (photos Kyjov, nádraží 2 and staniční budova 2023)"""
    wall, trim = (240, 240, 236), (214, 214, 208)
    x0, x1, y0, y1, H = 0.06, 0.66, 0.30, 0.66, m(7.4)
    xm = (x0 + x1) / 2
    xs = (0.12, 0.21, 0.51, 0.60)
    op = both(windows("S", xs, 0.045, m(1.3), m(3.1)) + windows("S", xs, 0.045, m(4.8), m(6.5)))
    op += windows("W", (0.40, 0.56), 0.05, m(1.3), m(3.1)) + windows("W", (0.40, 0.56), 0.05, m(4.8), m(6.5))
    cols = {"window": GLASS, "door": DARK, "frame": trim}
    fac = Facade(wall, op, cols, socle=(150, 150, 148), socle_z=m(0.6), framed=("window",), frame=0.008, frame_z=m(0.2))
    rx0, rx1, ry1 = xm - 0.095, xm + 0.095, y1 + 0.035
    rop = both(windows("S", (xm - 0.045, xm + 0.045), 0.045, m(4.8), m(6.5)) + windows("S", (xm - 0.03, xm + 0.03), 0.026, m(8.0), m(9.1))
               + windows("S", (xm,), 0.13, 0, m(2.7), "door"))
    rfac = Facade(wall, rop, cols, framed=("window",), frame=0.008, frame_z=m(0.2))
    roof = season_snow(tiles(RED_ROOF), snow)
    rwall = union(box(rx0, rx1, y0 - 0.02, ry1, 0, H), gable_prism(rx0, rx1, y0 - 0.02, ry1, H - 0.01, H + m(3.2), "y"))
    wing = Facade(wall, both(windows("S", (0.73, 0.82, 0.91), 0.05, m(1.0), m(2.7))), cols, framed=("window",), frame=0.007)
    blue = (36, 84, 160)

    def canopy(ctx):
        name = (ctx.n[:, 1] > 0.7) & (np.abs(ctx.x - xm) < 0.055) & (np.mod(ctx.x, 0.022) < 0.014)
        return np.where(name[:, None], np.array((240, 240, 240), float), np.array(blue, float))
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=fac),
            rot.solid(hip_prism(x0 - 0.02, x1 + 0.02, y0 - 0.02, y1 + 0.02, H, H + m(3.4), 0.40), mat=roof),
            rot.solid(rwall, mat=rfac),
            rot.solid(gable_roof(rx0 - 0.02, rx1 + 0.02, y0 - 0.035, ry1 + 0.02, H - m(0.2), H + m(3.6), m(0.45), "y"), mat=roof),
            rot.solid(box(x1, 0.96, 0.36, 0.64, 0, m(3.6)), mat=wing),
            gutter(rot, x1, 0.97, 0.35, 0.65, m(3.6), m(0.35), (170, 172, 172)),
            rot.solid(box(xm - 0.10, xm + 0.10, ry1, ry1 + 0.07, m(2.9), m(3.6)), mat=canopy, snow=True),
            paving(rot, 0.03, 0.97, y1, 0.97, (150, 144, 138), 0.04), paving(rot, 0.03, 0.97, 0, y0, (168, 162, 152), 0.045)]


def lednice(rot, snow):
    """Lednice (1901, built for the Liechtensteins): red brick with patterned
    bands and cream corner stones, two gabled two-storey ends with green
    timberwork, the lower middle with a green veranda towards the platform, dark
    slate roofs, tall red chimneys (photos The railway station Lednice,
    nadrazni budova)"""
    brick, cream, green = (156, 62, 52), (236, 222, 182), (30, 104, 86)
    slate = season_snow(tiles((86, 88, 94), 1.4, 0.82), snow)
    cols = {"window": (112, 128, 136), "door": green, "frame": cream}

    def brickwork(fac, zb):
        def mat(ctx):
            out = fac(ctx)
            wall = np.all(np.abs(out - np.array(brick, float)) < 14, axis=1)
            course = wall & (np.mod(ctx.z, 1.1) < 0.28)
            out = np.where(course[:, None], out * 0.86, out)
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
            lat = wall & (ctx.z > zb + 1.6) & (np.mod(s * TW + ctx.z * 1.2, 4.2) < 1.1)
            lat |= wall & (ctx.z > zb + 1.6) & (np.mod(s * TW - ctx.z * 1.2, 4.2) < 1.1)
            return np.where(lat[:, None], np.array((206, 150, 120), float), out)
        return mat
    S = []
    H, zb = m(7.0), m(3.9)
    for x0, x1 in ((0.08, 0.34), (0.66, 0.92)):
        y0, y1 = 0.26, 0.72
        xc = (x0 + x1) / 2
        op = both(windows("S", (xc - 0.055, xc + 0.055), 0.042, m(1.1), m(3.1)) + windows("S", (xc - 0.055, xc + 0.055), 0.042, m(4.8), m(6.4))
                  + windows("S", (xc,), 0.04, m(7.7), m(8.8)))
        fc = "W" if x0 < 0.5 else "E"
        op += windows(fc, (0.36, 0.50, 0.62), 0.042, m(1.1), m(3.1)) + windows(fc, (0.36, 0.50, 0.62), 0.042, m(4.8), m(6.4))
        fac = Facade(brick, op, cols, socle=(206, 196, 168), socle_z=m(0.6), bands=[(zb, zb + 1.6, cream)], framed=("window",),
                     frame=0.012, frame_z=m(0.3), mullion=0.004, noise=8)
        wall = union(box(x0, x1, y0, y1, 0, H), gable_prism(x0, x1, y0, y1, H - 0.01, H + m(3.6), "y"))
        S.append(rot.solid(wall, mat=brickwork(fac, zb)))
        for cx in (x0, x1):
            for cy in (y0, y1):
                S.append(rot.solid(lambda p, cx=cx, cy=cy: sd_box(p, (cx - 0.008, cy - 0.008, 0), (cx + 0.008, cy + 0.008, H)), cream))
        S.append(rot.solid(gable_roof(x0 - 0.025, x1 + 0.025, y0 - 0.03, y1 + 0.03, H - m(0.3), H + m(4.1), m(0.5), "y"), mat=slate))
        for gy in (y0 - 0.032, y1 + 0.026):                      # green barge boards
            S.append(rot.solid(inter_y(gable_roof(x0 - 0.028, x1 + 0.028, y0 - 0.034, y1 + 0.034, H - m(0.5), H + m(4.0), m(0.8), "y"),
                                       gy, gy + 0.008), green))
    mid = Facade(brick, both(windows("S", row(3, 0.36, 0.64), 0.042, m(1.1), m(3.1))) + windows("N", (0.50,), 0.04, 0, m(2.8), "door"), cols,
                 socle=(206, 196, 168), socle_z=m(0.6), bands=[(zb, zb + 1.6, cream)], framed=("window",), frame=0.012, frame_z=m(0.3),
                 mullion=0.004, noise=8)
    S.append(rot.solid(box(0.34, 0.66, 0.34, 0.66, 0, m(5.0)), mat=brickwork(mid, zb)))
    S.append(rot.solid(gable_prism(0.32, 0.68, 0.32, 0.68, m(5.0), m(8.4), "x"), mat=slate))
    # the veranda on the platform side
    S.append(rot.solid(box(0.34, 0.66, 0.24, 0.34, m(3.2), m(3.6)), green, snow=True))
    for vx in (0.36, 0.45, 0.55, 0.64):
        S.append(rot.solid(box(vx - 0.006, vx + 0.006, 0.245, 0.257, 0, m(3.2)), green))
    for cx in (0.40, 0.60):
        S.append(rot.solid(box(cx - 0.014, cx + 0.014, 0.48, 0.51, m(6.0), m(10.2)), (150, 44, 40)))
    S.append(paving(rot, 0.05, 0.95, 0, 0.26, (176, 160, 134), 0.06))
    S += linden(rot, 0.90, 0.90, r=0.09, h=m(7.0), snow=snow)
    return S


def inter_y(fn, y0, y1):
    """the slice of a solid between y0 and y1"""
    return lambda p: np.maximum(fn(p), np.maximum(y0 * TW - p[1], p[1] - y1 * TW))


def boskovice(rot, snow):
    """Boskovice: the low grey country station (its year is an estimate): a gabled house at each
    end, the long middle between them with a veranda on green posts towards the
    platform, brown tiles with green barge boards, the BOSKOVICE boards
    (photos nádraží stav říjen 2024, Železniční stanice Boskovice)"""
    wall, green = (176, 170, 158), (52, 116, 84)
    roof = season_snow(tiles((138, 88, 66)), snow)
    cols = {"window": (120, 130, 134), "door": (96, 70, 50), "frame": (232, 230, 222), "name": (60, 62, 66)}
    S = []
    H = m(3.9)
    for x0, x1 in ((0.05, 0.31), (0.69, 0.95)):
        y0, y1 = 0.26, 0.70
        xc = (x0 + x1) / 2
        op = both(windows("S", (xc,), 0.10, m(1.0), m(2.8)) + windows("S", (xc,), 0.055, m(4.9), m(5.9)))
        op += windows("N", (xc,), 0.17, m(3.5), m(4.4), "name")
        op += windows("W" if x0 < 0.5 else "E", (0.36, 0.50, 0.62), 0.05, m(1.0), m(2.8))
        fac = Facade(wall, op, cols, socle=(130, 124, 114), socle_z=m(0.6), framed=("window",), frame=0.007, frame_z=m(0.18), mullion=0.004,
                     noise=12)
        S.append(rot.solid(union(box(x0, x1, y0, y1, 0, H), gable_prism(x0, x1, y0, y1, H - 0.01, H + m(3.0), "y")), mat=fac))
        S.append(rot.solid(gable_roof(x0 - 0.025, x1 + 0.025, y0 - 0.03, y1 + 0.03, H - m(0.3), H + m(3.4), m(0.45), "y"), mat=roof))
        for gy in (y0 - 0.032, y1 + 0.024):
            S.append(rot.solid(inter_y(gable_roof(x0 - 0.028, x1 + 0.028, y0 - 0.036, y1 + 0.036, H - m(0.5), H + m(3.3), m(0.7), "y"),
                                       gy, gy + 0.008), green))
    mid = Facade(wall, both(windows("S", row(3, 0.33, 0.67), 0.05, m(1.0), m(2.8))) + windows("N", (0.44, 0.56), 0.045, 0, m(2.6), "door"),
                 cols, socle=(130, 124, 114), socle_z=m(0.6), framed=("window",), frame=0.007, frame_z=m(0.18), mullion=0.004, noise=12)
    S.append(rot.solid(box(0.31, 0.69, 0.36, 0.64, 0, m(3.6)), mat=mid))
    S.append(rot.solid(gable_prism(0.29, 0.71, 0.28, 0.66, m(3.3), m(5.9), "x"), mat=roof))
    for vx in (0.34, 0.45, 0.55, 0.66):
        S.append(rot.solid(box(vx - 0.007, vx + 0.007, 0.285, 0.299, 0, m(3.4)), green))
    S.append(rot.solid(box(0.485, 0.515, 0.46, 0.49, m(5.0), m(7.6)), (150, 96, 78)))
    S.append(paving(rot, 0.03, 0.97, 0, 0.34, (150, 146, 138), 0.08))
    S += linden(rot, 0.12, 0.90, r=0.09, h=m(6.5), snow=snow)
    return S


def zidlochovice(rot, snow):
    """Židlochovice (renovated 2019): the white house of the old station under a
    new orange hipped roof, the gabled lean-to with the big ŽIDLOCHOVICE board
    beside it (photos Železniční stanice Židlochovice, nádraží 3)"""
    wall, trim = (236, 236, 236), (206, 208, 210)
    cols = {"window": GLASS, "door": DARK, "frame": trim, "name": (66, 70, 76)}
    roof = season_snow(tiles((204, 96, 52)), snow)
    x0, x1, y0, y1, H = 0.34, 0.82, 0.30, 0.70, m(7.0)
    xs = row(3, 0.37, 0.79)
    op = both(windows("S", xs, 0.05, m(1.2), m(3.0)) + windows("S", xs, 0.05, m(4.7), m(6.2)))
    op += windows("E", (0.42, 0.58), 0.05, m(1.2), m(3.0)) + windows("E", (0.42, 0.58), 0.05, m(4.7), m(6.2))
    fac = Facade(wall, op, cols, socle=(150, 152, 154), socle_z=m(0.6), bands=[(m(3.7), m(4.0), trim)], framed=("window",), frame=0.008,
                 frame_z=m(0.2))
    ax0, ax1, ay0, ay1, AH = 0.12, x0, 0.34, 0.66, m(3.4)
    afac = Facade(wall, windows("W", (0.50,), 0.15, m(2.9), m(3.7), "name") + windows("W", (0.50,), 0.05, m(4.5), m(5.4))
                  + both(windows("S", (0.23,), 0.07, 0, m(2.6), "door")), cols, socle=(150, 152, 154), socle_z=m(0.6))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=fac),
         rot.solid(hip_prism(x0 - 0.03, x1 + 0.03, y0 - 0.03, y1 + 0.03, H, H + m(3.2), 0.14), mat=roof),
         rot.solid(box(0.56, 0.60, 0.44, 0.48, H, H + m(4.3)), (196, 92, 60)),
         rot.solid(union(box(ax0, ax1, ay0, ay1, 0, AH), gable_prism(ax0, ax1, ay0, ay1, AH - 0.01, AH + m(2.4), "x")), mat=afac),
         rot.solid(gable_roof(ax0 - 0.04, ax1, ay0 - 0.03, ay1 + 0.03, AH - m(0.3), AH + m(2.8), m(0.4), "x"),
                   mat=season_snow(flat((120, 122, 124)), snow)),
         paving(rot, 0.06, 0.94, y1, 0.97, (168, 170, 172), 0.03), paving(rot, 0.06, 0.94, 0, y0, (150, 152, 154), 0.03)]
    return S


# ----------------------------------------------------------------- Zvonařka, the street side
def zvonarka_front(rot, snow):
    """ÚAN Zvonařka from the street (renewed 2021): the car-park deck on its
    steel frame behind heavy sand-coloured concrete parapet panels with ribs, the
    white letters on top, the glazed hall with the brick-red band sweeping down
    to the ground (photos UAN Zvonařka 002, 020, obr01 2024-06). Its deck is as
    high as the stands' (brno.zvonarka), so place it beside them."""
    conc, red = (190, 178, 160), (164, 70, 58)
    zb, zt = 17.4, 21.4

    def panels(ctx):
        out = flat(conc, 9)(ctx)
        j = np.mod(np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y), 0.125) < 0.007
        return np.where(j[:, None], out * 0.8, out)

    def hall(ctx):
        f = ctx.n[:, 1] > 0.7
        out = np.broadcast_to(np.array((104, 122, 130), float), (ctx.z.size, 3)).copy()
        out = np.where((np.mod(ctx.x, 0.05) < 0.006)[:, None], np.array((52, 54, 58), float), out)
        sweep = f & (ctx.z > 11.0 - 9.0 * np.clip((ctx.x - 0.55) / 0.35, 0, 1)) & (ctx.z < 14.2 - 9.0 * np.clip((ctx.x - 0.55) / 0.35, 0, 1))
        return np.where((sweep | (ctx.z > 14.4))[:, None], np.array(red, float), out)

    def frame(p):
        d = 1e9
        for yy in (0.10, 0.45, 0.80):
            d = np.minimum(d, sd_capsule(p, (0.0, yy, zb), (1.0, yy, zb), 0.45))
        for i in range(4):
            c = (i + 0.5) / 4
            for yy in (0.10, 0.80):
                d = np.minimum(d, sd_capsule(p, (c, yy, zt), (c - 0.125, yy, zb), 0.35))
                d = np.minimum(d, sd_capsule(p, (c, yy, zt), (c + 0.125, yy, zb), 0.35))
        return d

    def letters(ctx):
        return np.broadcast_to(np.array((246, 246, 244), float), (ctx.z.size, 3))
    S = [rot.solid(box(-0.1, 1.1, 0.12, 0.66, 0, zb - 0.5), mat=hall),
         rot.solid(frame, (222, 214, 198)),
         rot.solid(box(-0.1, 1.1, 0.0, 0.84, zt, zt + 1.4), mat=season_snow(flat((124, 122, 120), 7), snow)),
         rot.solid(box(-0.1, 1.1, 0.84, 0.885, zt - 1.8, zt + 3.6), mat=panels, snow=True)]
    for k in range(4):
        c = (k + 0.5) / 4
        S.append(rot.solid(box(c - 0.018, c + 0.018, 0.885, 0.905, zt - 2.8, zt + 4.2), mat=panels))
    for k in range(9):
        c = 0.17 + k * 0.083
        S.append(rot.solid(box(c - 0.026, c + 0.026, 0.855, 0.870, zt + 4.0, zt + 7.4), mat=letters))
        S.append(rot.solid(box(c - 0.010, c + 0.010, 0.853, 0.872, zt + 4.9, zt + 6.4), (120, 118, 112)))
    for c in (0.25, 0.75):
        S.append(rot.solid(lambda p, c=c: sd_cyl_z(p, c, 0.80, 0.017, 0, zb), (222, 214, 198)))
    S.append(paving(rot, 0, 1, 0.66, 1, (178, 140, 124), 0.03))
    S.append(paving(rot, 0, 1, 0, 0.12, (178, 140, 124), 0.03))
    return S


MODELS = {
    "brno_hln_hall": hln_hall, "brno_hln_wing": hln_wing, "brno_kralovo_pole": kralovo_pole,
    "jmk_breclav_hall": breclav_hall, "jmk_breclav_wing": breclav_wing, "jmk_znojmo": znojmo, "jmk_kyjov": kyjov,
    "jmk_lednice": lednice, "jmk_boskovice": boskovice, "jmk_zidlochovice": zidlochovice,
    "brno_zvonarka_front": zvonarka_front,
}

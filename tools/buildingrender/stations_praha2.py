"""Station buildings of the owner's second choice in Prague (group StationsPraha, 28 December 2026): Praha-Libeň, the tower of Praha-Rajská zahrada, Uhříněves, Sedlec, Horní Počernice, Klánovice. After the list registers/STC/2026-12-28/stations_rail.md and the photographs on Wikimedia Commons named per model.
The frame is stationkit.py's: x east, y south, the street front at large y, the tracks at small y; seen from the tracks the left end is at large x."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule
from stationkit import apron, block, board, chimney, letters, paint, track_roof
from stations import box, gutter, row
from stations_jhc4 import toothed
from stations_kvk2 import windows
from stations_lbk2 import then
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import clipped_roof, end_gables, planks
from stations_ulk2 import strips
from stations_ulk3 import KW, PANE, TWO, round_window
from stations_vys import _Turned
from stations_vys3 import cross_gable, post
from village import flat, gable_roof, hip_prism, m, season_snow, sheet_metal

STREET, TRACK = (176, 172, 162), (184, 180, 172)


def side_of(ctx, axis="x"):
    """the walls that look along y (axis x: their place is ctx.x) or along x"""
    return np.abs(ctx.n[:, 1 if axis == "x" else 0]) > 0.7


# ------------------------------------------------------------------- Libeň
LI_C, LI_G, LI_B, LI_BAR = (184, 180, 170), (92, 122, 138), (42, 88, 178), (196, 202, 206)


def liben_hall(rot, snow):
    """Praha-Libeň, the hall of the 1970s: a flat cube of smooth grey concrete and high glass walls with thin light bars, broad outside stairs to the doors under the white letters PRAHA LIBEŇ; to the tracks grey sheet over a band of glass, and ribbed concrete with two round holes (photos Praha-Libeň nádražní budova;
    Praha-Libeň, nádražní budova, z nástupiště)"""
    a, b, y0, y1, F, H = 0.03, 1.0, 0.24, 0.66, m(1.5), m(10.0)

    def w(ctx):
        out, z = flat(LI_C, 6)(ctx), ctx.z
        s, n, e = ctx.n[:, 1] > 0.7, ctx.n[:, 1] < -0.7, np.abs(ctx.n[:, 0]) > 0.7
        doors = s & (ctx.x > a + 0.05) & (ctx.x < b - 0.05) & (z > F) & (z < m(4.7))
        high = s & (ctx.x > 0.60) & (ctx.x < 0.78) & (z > m(4.7)) & (z < H - m(0.4))
        ends = e & (ctx.x < 0.5) & (z > F + m(0.2)) & (z < H - m(0.3))
        low = n & (ctx.x < 0.52) & (z > F) & (z < m(5.0))
        sheet = n & (ctx.x < 0.52) & (z >= m(5.0))
        out = paint(out, sheet, (172, 178, 184))
        g = doors | high | ends | low
        out = paint(out, g, LI_G)
        out = np.where((g & (np.mod(z, m(2.6)) > m(1.3)))[:, None], out + 16, out)
        out = paint(out, ends & (np.abs(z - m(4.6)) < m(0.45)), LI_B)
        u = np.where(e, ctx.y, ctx.x)
        out = paint(out, (g | sheet) & (np.mod(u, 0.042) < 0.007), LI_BAR)
        out = paint(out, (doors | low) & (z > m(4.4)), (70, 76, 84))
        ribs = n & (ctx.x >= 0.52) & (np.mod(ctx.x - 0.52, 0.096) < 0.010)
        out = np.where(ribs[:, None], out - 26, out)
        for c in (0.68, 0.76):
            out = paint(out, n & (np.hypot((ctx.x - c) * TW, (z - m(7.4)) * ZW) < 1.3), (58, 60, 64))
        return out
    S = [rot.solid(box(a - 0.01, b, y0 - 0.01, y1 + 0.02, 0, F), (148, 144, 136)), rot.solid(box(a, b, y0, y1, F, H), mat=w), gutter(rot, a - 0.006, b, y0 - 0.006, y1 + 0.006, H, m(0.5), (150, 152, 152)), flat_roof(rot, a - 0.006, b + 0.02, y0 - 0.006, y1 + 0.006, H + m(0.5) - 0.5, (134, 134, 130))]
    S += [rot.solid(box(0.10, 0.92, y1 + 0.02, y1 + 0.05 + 0.030 * k, 0, F * (1 - k / 5)), (190, 186, 176) if k % 2 else (168, 164, 156), snow=True) for k in range(5)]
    S += [rot.solid(box(x - 0.012, x + 0.012, y1 + 0.02, y1 + 0.17, 0, F + m(0.5)), (150, 146, 138), snow=True) for x in (0.10, 0.51, 0.92)]
    S += [rot.solid(box(a + 0.04, b - 0.04, y1, y1 + 0.075, m(4.7), m(5.2)), (120, 122, 124), snow=True)]
    return S + [letters(rot, 0.12, 0.57, y1 + 0.012, m(5.6), m(6.7), (246, 246, 244), pitch=0.036, duty=0.70), rot.solid(box(0.20, 0.30, 0.38, 0.48, H, H + m(1.6)), (164, 166, 166), snow=True), track_board(rot, 0.60, 0.80, y0 - 0.012, m(4.4), m(5.4))] + apron(rot, 0.5, 0.5, (186, 180, 168), TRACK)


def liben_wing(end):
    def model(rot, snow):
        """Praha-Libeň, the office wing: four storeys, all rows of windows between deep blue panels over a light ground floor, `end`: its bare beige concrete end wall (photos Vysočany, Českomoravská 24, nádraží Praha-Libeň (01); Praha-Libeň, nádražní budova, z nástupiště)"""
        b, y0, y1, H = (0.94 if end else 1.0), 0.28, 0.62, m(11.0)

        def w(ctx):
            out, z = flat((206, 196, 172), 6)(ctx), ctx.z
            f = side_of(ctx)
            up = f & (z > m(3.2)) & (z < H - m(0.3))
            out = paint(out, f & (z <= m(3.2)), (216, 214, 206))
            out = paint(out, up, LI_B)
            t = np.mod(z - m(3.2), m(2.55))
            win = up & (t > m(0.85)) & (t < m(2.3))
            out = paint(out, win, (238, 240, 240))
            u = np.mod(ctx.x, 1 / 12) * 12
            out = paint(out, win & (np.abs(u - 0.5) < 0.38) & (np.abs(u - 0.62) > 0.05), (78, 90, 104))
            out = paint(out, up & (np.minimum(u, 1 - u) < 0.050), (186, 194, 202))
            out = paint(out, f & (z > m(1.0)) & (z < m(2.4)) & (np.mod(ctx.x, 1 / 6) * 6 > 0.25) & (np.mod(ctx.x, 1 / 6) * 6 < 0.75), (84, 92, 100))
            e = ctx.n[:, 0] > 0.7
            for c, h in ((0.36, 0.016), (0.50, 0.007), (0.53, 0.007)):
                for k in range(4):
                    out = paint(out, e & (np.abs(ctx.y - c) < h) & (z > m(1.2 + 2.55 * k)) & (z < m(2.5 + 2.55 * k)), (92, 96, 100))
            return np.where((e & (np.mod(z, m(2.55)) < 0.4))[:, None], out - 18, out)
        S = [rot.solid(box(0.0, b, y0, y1, 0, H), mat=w), gutter(rot, 0.0, b + (0.008 if end else 0), y0 - 0.008, y1 + 0.008, H, m(0.4), (140, 146, 152)), flat_roof(rot, -0.02, b + (0.0 if end else 0.02), y0 - 0.008, y1 + 0.008, H + m(0.4) - 0.5, (136, 134, 128))]
        S += [rot.solid(box(0.40, 0.56, y1, y1 + 0.075, m(3.0), m(3.35)), (150, 152, 152), snow=True), rot.solid(box(0.58, 0.66, 0.40, 0.50, H, H + m(1.5)), (176, 174, 166), snow=True)]
        return S + apron(rot, 0.5, 0.5, (186, 180, 168), TRACK)
    return model


# ----------------------------------------------------------- Rajská zahrada
RZ_Y, RZ_D, RZ_C = (246, 208, 28), (52, 54, 60), (186, 182, 170)


def rajska_tower(rot, snow):
    """Praha-Rajská zahrada, the tower between platform and road: bare light concrete for the lift, beside it a black steel frame with bright yellow stairs and railings, from which a black lattice footbridge with yellow sides goes towards the road (photo Praha-Rajská zahrada, z lávky přes Chlumeckou, May 2024)"""
    x0, x1, x2, y0, y1, H, D = 0.24, 0.52, 0.76, 0.26, 0.56, m(13.4), m(5.4)

    def conc(ctx):
        out = flat(RZ_C, 9)(ctx)
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        return np.where(((np.mod(ctx.z, m(2.2)) < 0.35) | (np.mod(u, 0.08) < 0.003))[:, None], out - 16, out)
    S = [rot.solid(box(x1 + 0.02, x2, y0, y1, 0, H), mat=conc, snow=True), rot.solid(box(x2 - 0.075, x2 - 0.012, y1, y1 + 0.010, H - m(1.9), H - m(0.4)), (38, 40, 46)), rot.solid(box(x2 - 0.056, x2 - 0.030, y1 + 0.010, y1 + 0.013, H - m(1.5), H - m(0.8)), (244, 244, 244)),
         rot.solid(box(x1 - 0.045, x1 + 0.02, y0 + 0.02, y1 + 0.01, 0, H - m(0.8)), RZ_D, snow=True)]
    for z in (D, m(9.0), H - m(1.4)):                                  # floors of the open frame
        S += [rot.solid(box(x0, x1 - 0.03, y0, y1, z, z + m(0.35)), RZ_D if z < H - m(2) else (70, 74, 80), snow=True)]
        if z < H - m(2):
            for y in (y0 + 0.004, y1 - 0.004):
                S += [rot.solid(lambda p, y=y, z=z: np.maximum(sd_box(p, (x0, y - 0.004, z), (x1 - 0.045, y + 0.004, z + m(1.6))), np.minimum(np.abs(p[2] / ZW - z - m(1.5)) - 0.35, (np.abs(np.mod(p[0] / TW, 0.022) - 0.011) - 0.0028) * TW)), RZ_Y)]
            S += [rot.solid(lambda p, z=z: np.maximum(sd_box(p, (x0 - 0.004, y0, z), (x0 + 0.004, y1, z + m(1.6))), np.minimum(np.abs(p[2] / ZW - z - m(1.5)) - 0.35, (np.abs(np.mod(p[1] / TW, 0.022) - 0.011) - 0.0028) * TW)), RZ_Y)]
    S += [rot.solid(box(x0 + 0.03, x1 - 0.05, y0 + 0.02, y0 + 0.03, H - m(4.0), H - m(1.4)), RZ_Y)]
    S += [rot.solid(box(x - 0.009, x + 0.009, y - 0.009, y + 0.009, 0, H - m(1.4)), RZ_D) for x in (x0 + 0.005, x1 - 0.05) for y in (y0 + 0.006, y1 - 0.006)]

    def flight(xa, xb, za, zb, y):                                       # a yellow flight of stairs outside the frame
        def f(p):
            t = np.clip((p[0] / TW - xa) / (xb - xa), 0, 1)
            z = p[2] / ZW - za - (zb - za) * t
            return np.maximum(np.maximum(np.maximum(min(xa, xb) * TW - p[0], p[0] - max(xa, xb) * TW), np.abs(p[1] - y * TW) - 0.030 * TW), np.maximum(-z - m(0.4), z - m(1.0)) * 0.6)
        return rot.solid(f, RZ_Y)
    S += [flight(0.06, x0 + 0.02, 0.4, D, y0 + 0.06), flight(x0 + 0.02, x1 - 0.06, D, m(9.0), y0 + 0.05)]

    def lattice(p):                                                       # the footbridge to the road
        z, u = p[2] / ZW - D, np.mod((p[1] / TW - y1) / 0.146, 1)
        at = np.minimum(np.abs(p[0] - (x0 + 0.012) * TW), np.abs(p[0] - (x1 - 0.045) * TW)) - 0.75
        bars = np.minimum(np.minimum(np.abs(z), np.abs(z - m(3.4))) - 0.7, np.abs(np.abs(2 * u - 1) * m(3.4) - z) * 0.55 - 0.65)
        return np.maximum(np.maximum(at, np.maximum(y1 * TW - p[1], p[1] - TW)), np.maximum(bars, np.maximum(-z - m(0.2), z - m(3.7))))
    S += [rot.solid(box(x0 + 0.012, x1 - 0.045, y1, 1.0, D - m(0.2), D + m(0.15)), (150, 148, 142), snow=True), rot.solid(lattice, RZ_D)]
    S += [rot.solid(box(x - 0.003, x + 0.003, y1, 1.0, D + m(0.2), D + m(1.5)), RZ_Y) for x in (x0 + 0.024, x1 - 0.057)]
    S += [rot.solid(box(x - 0.010, x + 0.010, 0.90, 0.92, 0, D), RZ_D) for x in (x0 + 0.016, x1 - 0.049)]
    return S + apron(rot, 0.5, 0.5, (182, 178, 168), (186, 182, 174))


# --------------------------------------------------------------- Uhříněves
UH_W, UH_T, UH_R, UH_K, UH_L = (242, 224, 164), (252, 244, 212), (98, 72, 62), (52, 46, 46), (150, 84, 64)


def uhrineves_house(rot, snow):
    """Praha-Uhříněves: two storeys, cream-yellow since about 2023 (pink on the photographs), lighter corner stones and window frames, the whole top of the end walls a gable of black carved timber under a dark brown roof that reaches far out, such a gable to the street too; along the track a low red-brown lean-to roof
    (photos Nádraží Praha-Uhříněves, z nástupiště; Uhříněves, nádraží, od Dopravní ulice; the colour by the list's words)"""
    a, b, y0, y1, H, rise = 0.05, 0.93, 0.40, 0.74, m(7.4), m(4.2)
    R, K = sheet_metal(UH_R), planks(UH_K, 0.020)

    def tri(axis, c):
        def f(ctx):
            out = K(ctx)
            u, face = (ctx.x, side_of(ctx)) if axis == "x" else (ctx.y, side_of(ctx, "y"))
            out = paint(out, face & (np.abs(ctx.z - H - m(0.5)) < 0.5), (92, 82, 78))
            for d in (-0.030, 0.030):
                out = paint(out, face & (np.abs(u - c - d) < 0.015) & (ctx.z > H + m(1.1)) & (ctx.z < H + m(2.3)), (190, 178, 160))
                out = paint(out, face & (np.abs(u - c - d) < 0.010) & (ctx.z > H + m(1.2)) & (ctx.z < H + m(2.2)), PANE)
            return out
        return f
    q = then(toothed(a, b, y0, y1, UH_T, 0.024), strips(a, b, y0, y1, UH_T, 0.0, ((m(3.9), 0.6),)))
    kw = dict(trim=UH_T, socle=(170, 162, 150), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, a, b, y0, y1, H, UH_W, None, floors=TWO, n=7, w=0.040, nside=2, extra=q, **kw)
    S += clipped_roof(_Turned(rot), snow, y0, y1, a, b, H, rise, lambda ctx: tri("x", (y0 + y1) / 2)(ctx), R, over=0.050, at=0.72, depth=0.07, t=1.5)
    c0, c1 = 0.12, 0.46
    S += block(rot, snow, c0, c1, y1 - 0.02, y1 + 0.055, H, UH_W, None, floors=TWO, n=3, w=0.040, nside=0, extra=then(toothed(c0, c1, y1 - 0.02, y1 + 0.055, UH_T, 0.024), strips(c0, c1, y1, y1 + 0.055, UH_T, 0.0, ((m(3.9), 0.6),))), **kw)
    S += clipped_roof(rot, snow, c0, c1, 0.57, y1 + 0.055, H, rise, tri("x", (c0 + c1) / 2), R, over=0.046, at=0.72, depth=0.07, t=1.5)
    S += track_roof(rot, 0.0, 1.0, y0, m(3.9), depth=0.17, sheet=UH_L, post=(96, 74, 66), n=6, drop=0.8)
    S += [rot.solid(box(x - 0.026, x + 0.026, y0 - 0.02, y0 + 0.09, H + m(1.0), H + m(2.0)), (112, 86, 74), snow=True) for x in (0.72,)]
    return S + [chimney(rot, x, 0.57, H + rise - m(0.6), H + rise + m(1.0), (226, 224, 216)) for x in (0.52, 0.66, 0.80)] + [track_board(rot, 0.60, 0.80, y0 - 0.172, m(3.2), m(4.1)), board(rot, 0.20, 0.38, y1 + 0.056, m(6.4), m(7.2)), rot.solid(box(a - 0.008, a, 0.48, 0.66, m(4.9), m(5.8)), (31, 63, 148))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def uhrineves_wing(rot, snow):
    """Praha-Uhříněves, what stands beside it: the low wing under the red-brown roof, before it the glass box over the stairs with its blue edge, and the old square water tower of light plaster with a flat pyramid roof (photos Nádraží Praha-Uhříněves, z nástupiště; Nádraží Praha-Uhříněves, věž (01))"""
    y0, y1 = 0.40, 0.72
    kw = dict(trim=UH_T, socle=(170, 162, 150), socle_z=m(0.5), shape=None, **KW)
    S = block(rot, snow, 0.34, 1.0, y0, y1, m(3.8), UH_W, None, floors=((m(1.1), m(2.7)),), n=5, w=0.044, nside=2, extra=toothed(0.34, 1.02, y0, y1, UH_T, 0.022), **kw) + end_gables(rot, snow, 0.34, 1.0, y0 - 0.02, y1, m(3.8), m(1.3), UH_W, sheet_metal(UH_L), 0.030)
    # the stairs' glass box
    G, BL = (188, 212, 218), (52, 92, 168)
    x0, x1, ya, yb = 0.42, 0.96, y0 - 0.17, y0 - 0.045

    def pane(ctx):
        out = np.tile(np.array(G, float), (ctx.z.size, 1))
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        out = np.where((np.mod(u, 0.060) < 0.007)[:, None], np.array((90, 100, 112), float), out)
        return np.where((ctx.z < m(0.9))[:, None], np.array((232, 230, 222), float), out)
    S += [rot.solid(box(x0, x1, ya, yb, 0, m(3.0)), mat=pane), rot.solid(box(x0 - 0.014, x1 + 0.014, ya - 0.012, yb + 0.012, m(3.0), m(3.5)), BL, snow=True), rot.solid(box(x0 + 0.004, x1 - 0.004, ya + 0.006, yb - 0.006, m(3.5), m(3.5) + 0.4), (196, 210, 214), snow=True)]
    # the water tower
    a, b, c, d, H = 0.05, 0.27, 0.44, 0.66, m(10.4)
    P_ = (228, 222, 206)

    def tower(ctx):
        out = flat(P_, 6)(ctx)
        u = np.where(side_of(ctx), ctx.x - (a + b) / 2, ctx.y - (c + d) / 2)
        z = ctx.z
        arch = (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(z - m(6.2) + 1.2 * np.abs(np.sin(u * 95))) < 0.45)
        out = np.where(arch[:, None], out - 44, out)
        out = paint(out, (np.abs(u) < 0.030) & (z > m(7.6)) & (z < m(9.2)), (120, 78, 58))
        out = paint(out, (np.abs(u) < 0.021) & (np.abs(u) > 0.003) & (z > m(7.8)) & (z < m(9.0)), PANE)
        door = side_of(ctx) & (np.abs(u) < 0.026) & (z < m(2.0) + 2.2 * np.sqrt(np.clip(1 - (u / 0.026) ** 2, 0, 1)))
        return paint(out, door, (74, 62, 56))
    S += [rot.solid(box(a, b, c, d, 0, H), mat=tower), rot.solid(hip_prism(a - 0.040, b + 0.040, c - 0.040, d + 0.040, H, H + m(1.8), 0.0), mat=season_snow(sheet_metal((104, 74, 66)), snow, 0.5)), chimney(rot, 0.20, 0.60, H, H + m(2.4), (150, 104, 84), 0.013)]
    S += [rot.solid(box(0.27, 0.35, 0.48, 0.62, 0, m(3.0)), mat=flat(P_, 5)), rot.solid(box(0.26, 0.36, 0.46, 0.64, m(3.0), m(3.4)), UH_L, snow=True)]
    return S + [chimney(rot, 0.70, 0.58, m(4.6), m(6.0), (226, 224, 216))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------------ Sedlec
def sedlec(rot, snow):
    """Praha-Sedlec: a small long one-storey house along the track, at one end the roof reaches out over an open porch on green posts under a gable of dark green boards with a carved edge and the white board PRAHA SEDLEC, at the other a plastered gable with a half-round window; beige plaster, white corner stones and light brick
    arches, a reddish roof (photos Praha-Sedlec, budova zastávky, May 2017; Praha-Sedlec, budova (01); without the graffiti)"""
    a, b, e, y0, y1, H, rise = 0.10, 0.66, 0.90, 0.32, 0.72, m(4.0), m(2.5)
    W, T, G, R = (222, 192, 138), (244, 240, 228), (32, 74, 70), sheet_metal((160, 88, 70))

    def arch(ctx, out):
        n = side_of(ctx)
        for c in row(4, a + 0.02, b - 0.02):
            d = np.hypot((ctx.x - c) * TW, (ctx.z - m(2.1)) * ZW)
            out = paint(out, n & (ctx.z > m(2.8)) & (d > 4.2) & (d < 6.6) & (np.abs(ctx.x - c) < 0.045), T)
        return out
    S = block(rot, snow, a, b, y0, y1, H, W, None, trim=(116, 74, 52), floors=((m(1.1), m(2.8)),), xs=row(4, a + 0.02, b - 0.02), w=0.036, nside=2, shape=None, socle=(150, 142, 130), socle_z=m(0.6), extra=then(arch, toothed(a, b, y0, y1, T, 0.026)), **KW)
    c = (y0 + y1) / 2

    def west(ctx):
        out = flat(W, 4)(ctx)
        z = ctx.z - H - m(0.7)
        d = np.hypot((ctx.y - c) * TW, z * ZW)
        out = paint(out, side_of(ctx, "y") & (z > -0.6) & (d < 4.0), T)
        return paint(out, side_of(ctx, "y") & (z > 0) & (d < 2.7), (92, 62, 50))
    from village import gable_prism
    S += [rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + rise - 0.6, "x"), mat=west)]

    def green(ctx):
        out = planks(G, 0.020)(ctx)
        f = side_of(ctx, "y")
        z0, z1 = H - m(0.10), H + m(0.85)
        out = paint(out, f & (np.abs(ctx.y - c) < 0.125) & (ctx.z > z0) & (ctx.z < z1), (240, 238, 226))
        return paint(out, f & (np.abs(ctx.y - c) < 0.108) & (np.abs(ctx.z - (z0 + z1) / 2) < m(0.24)) & (np.mod(ctx.y, 0.020) < 0.013), (40, 40, 42))
    ov = 0.055

    def fringe(p):                                              # the porch gable: boards with a carved lower edge
        g = gable_prism(e - 0.014, e, y0 - ov, y1 + ov, H - m(1.0), H + rise, "x")(p)
        zz = p[2] / ZW
        return np.maximum(g, (H - m(0.75) + 0.5 * np.abs(np.sin(p[1] / TW * 150)) - zz) * ZW)
    S += [rot.solid(fringe, mat=green), rot.solid(gable_roof(a - 0.050, e + 0.024, y0 - ov, y1 + ov, H - rise * ov / ((y1 - y0) / 2), H + rise + 1.0, 1.5, "x"), mat=season_snow(R, snow, 0.5))]
    for x in (a - 0.052, e + 0.020):                             # green barge boards
        S += [rot.solid(gable_roof(x, x + 0.008, y0 - ov - 0.006, y1 + ov + 0.006, H - rise * ov / ((y1 - y0) / 2) - 0.5, H + rise + 1.3, 2.6, "x"), (44, 92, 86))]
    S += [post(rot, x, y, H - m(0.5), G, 0.011) for x in (e - 0.012, e - 0.13) for y in (y0 - 0.02, y1 + 0.02)]
    S += [rot.solid(box(b, e, y, y + 0.012, H - m(0.9), H - m(0.45)), G) for y in (y0 - 0.026, y1 + 0.014)] + [rot.solid(box(b, e, y0 - 0.02, y1 + 0.02, 0, 0.7), (150, 136, 118)), rot.solid(box(b + 0.02, e - 0.03, y1 - 0.03, y1 - 0.006, 0.7, m(2.4)), G), rot.solid(box(b + 0.002, b + 0.03, 0.40, 0.60, m(0.7), m(0.95)), (134, 92, 62))]
    return S + [chimney(rot, 0.42, 0.52, H + m(2.4), H + m(4.4), (232, 230, 222), 0.014), track_board(rot, 0.70, 0.86, y0 - 0.030, m(2.5), m(3.4))] + apron(rot, 0.5, 0.5, (150, 156, 112), (182, 170, 148))


# --------------------------------------------------------- Horní Počernice
PO_W, PO_T, PO_R = (236, 226, 198), (246, 240, 220), sheet_metal((92, 90, 92))


def pocernice_house(rot, snow):
    """Praha-Horní Počernice after the repair of 2024-25: a two-storey house in one light cream, flat classical gables with a cornice at both ends, dark windows; on the track side the grey lean-to roof along the platform; the low part to the hall begins at its side (photos Nádražní budova Praha - Počernice, November 2025;
    Praha-Horní Počernice, nádražní budova, z nástupiště)"""
    a, b, y0, y1, H = 0.06, 0.70, 0.40, 0.76, m(7.4)
    kw = dict(trim=(214, 202, 172), socle=(206, 194, 164), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, a, b, y0, y1, H, PO_W, None, floors=TWO, n=4, w=0.040, nside=3, extra=strips(a, b, y0, y1, PO_T, 0.014, ((m(3.9), 0.7), (H - m(0.2), 0.9))), **kw)

    def tri(ctx):
        out = flat(PO_W, 4)(ctx)
        f = side_of(ctx, "y")
        for d in (-0.024, 0.024):
            out = paint(out, f & (np.abs(ctx.y - 0.58 - d) < 0.012) & (ctx.z > H + m(0.5)) & (ctx.z < H + m(1.5)), PANE)
        return paint(out, f & (np.abs(ctx.z - H - m(0.15)) < 0.4), (206, 194, 164))
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.7), tri, PO_R, 0.026) + [rot.solid(gable_roof(x, x + 0.007, y0 - 0.026, y1 + 0.026, H - m(0.4), H + m(2.7) + 1.0, 2.4, "x"), PO_T) for x in (a - 0.029, b + 0.022)]
    S += _pocernice_link(rot, snow, b, 1.0, 2)
    S += track_roof(rot, 0.0, 1.0, y0, m(4.0), depth=0.16, sheet=(150, 152, 152), post=(108, 74, 62), n=6, drop=0.8)
    return S + [chimney(rot, 0.30, 0.58, H + m(2.0), H + m(4.0), (150, 84, 66)), chimney(rot, 0.54, 0.58, H + m(2.0), H + m(4.0), (206, 196, 172)), track_board(rot, 0.41, 0.59, y0 - 0.162, m(3.3), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def _pocernice_link(rot, snow, a, b, n):
    S = block(rot, snow, a, b, 0.41, 0.72, m(4.3), PO_W, None, trim=(214, 202, 172), socle=(206, 194, 164), socle_z=m(0.6), shape=None, floors=(), n=1, nside=0, extra=lambda ctx, out: windows(row(n, a, b), 0.036, 0, m(2.6), (214, 202, 172))(ctx, out), glass=PANE, frame=0.007, noise=4)
    def doors(ctx, out):
        s = ctx.n[:, 1] > 0.7
        for c in row(n, a, b):
            out = paint(out, s & (np.abs(ctx.x - c) < 0.020) & (ctx.z < m(2.7)), (96, 58, 44))
        return out
    S += [rot.solid(box(a, b, 0.7195, 0.7215, 0, m(4.3)), mat=lambda ctx: doors(ctx, flat(PO_W, 4)(ctx)))]
    return S + [rot.solid(box(a, b, 0.40, 0.735, m(4.3), m(4.7)), (150, 150, 148), snow=True)]


def pocernice_hall(rot, snow):
    """Praha-Horní Počernice, the hall whose front rises in steps to the middle, a half-round window on top, three blind panels with a dark sill, bands of fine brickwork at the corners, all in the same light cream (the same photographs)"""
    a, b, y0, y1, H = 0.24, 0.90, 0.40, 0.76, m(5.6)
    c, hw = (a + b) / 2, (b - a) / 2

    def top(x):
        s = np.abs(x - c) / hw
        return np.where(s < 0.40, H + m(1.9), np.where(s < 0.72, H + m(1.2), H + m(0.5)))

    def w(ctx):
        out, z = flat(PO_W, 4)(ctx), ctx.z
        f = side_of(ctx)
        u = np.where(f, ctx.x, ctx.y)
        near = np.where(f, np.minimum(ctx.x - a, b - ctx.x), np.minimum(ctx.y - y0, y1 - ctx.y))
        out = np.where(((near < 0.075) & (np.mod(z, 1.0) < 0.32) & (z < H - m(0.6)) & (z > m(1.0)))[:, None], out - 22, out)
        for z_, h_ in ((m(1.0), 0.5), (H - m(0.5), 0.6), (H + m(0.35), 0.5)):
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(z - z_) < h_), PO_T)
        out = paint(out, f & (z > top(ctx.x) - m(0.28)), PO_T)
        for k in (-1, 0, 1):
            on = f & (np.abs(ctx.x - c - 0.135 * k) < 0.058)
            out = paint(out, on & (z > m(1.5)) & (z < m(4.4)), (222, 210, 180))
            out = paint(out, on & (z > m(1.4)) & (z < m(1.75)), (70, 66, 62))
        d = np.hypot((ctx.x - c) * TW, (z - H - m(0.65)) * ZW)
        out = paint(out, f & (z > H + m(0.55)) & (d < 3.6), PO_T)
        return paint(out, f & (z > H + m(0.65)) & (d < 2.6), PANE)

    def front(p):
        thin = np.minimum(np.abs(p[1] / TW - y0 - 0.010), np.abs(p[1] / TW - y1 + 0.010)) - 0.012
        return np.maximum(np.maximum(a * TW - p[0], p[0] - b * TW), np.maximum(thin * TW, np.maximum(-p[2], (p[2] / ZW - top(p[0] / TW)) * ZW * 0.7)))
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=w), rot.solid(front, mat=w, snow=True), rot.solid(gable_roof(a - 0.01, b + 0.01, y0 + 0.02, y1 - 0.02, H - 0.2, H + m(0.9), 1.2, "x"), mat=season_snow(PO_R, snow, 0.5))]
    S += _pocernice_link(rot, snow, 0.0, a, 2) + block(rot, snow, b, 0.99, 0.46, 0.70, m(3.6), PO_W, PO_R, trim=(214, 202, 172), floors=(), n=1, nside=0, shape="flat", doors=((0.945, 0.044, m(2.5)),), glass=PANE, frame=0.007, noise=4)
    return S + track_roof(rot, 0.0, 0.99, y0, m(4.0), depth=0.16, sheet=(150, 152, 152), post=(108, 74, 62), n=6, drop=0.8) + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------------- Klánovice
def klanovice(rot, snow):
    """Praha-Klánovice: a long low house of the 1950s-60s in light plaster with many windows, above its middle a square upper floor with a flat roof clad in light timber, along the track a canopy of ribbed sheet on dark green steel posts, at its end the glass hall over the stairs in the same green frames (photos Praha-Klánovice,
    staniční budova, 2015; Praha Klanovice U trativodu nadrazi, 2019; Praha, Klánovice, stanice, 2021)"""
    W, G, y0, y1, H = (238, 236, 228), (24, 84, 60), 0.42, 0.76, m(4.0)
    S = [rot.solid(box(0.16, 0.98, y0, y1, 0, H), mat=lambda ctx: windows(row(8, 0.18, 0.96), 0.058, m(1.0), m(2.8), (150, 128, 104), ys=row(3, y0, y1))(ctx, paint(flat(W, 4)(ctx), ctx.z < m(0.5), (170, 168, 160)))), gutter(rot, 0.15, 0.99, y0 - 0.012, y1 + 0.012, H, m(0.4), (206, 204, 196)), flat_roof(rot, 0.15, 0.99, y0 - 0.012, y1 + 0.012, H + m(0.4) - 0.5, (132, 130, 124))]
    a, b, H2 = 0.44, 0.76, m(8.0)

    def wood(ctx):
        out = flat((218, 164, 104), 8)(ctx)
        out = np.where((np.mod(ctx.z, 1.15) < 0.32)[:, None], out - 24, out)
        lo = ctx.z < H + m(1.9)
        out = np.where(lo[:, None], flat((226, 206, 172), 5)(ctx), out)
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - H - m(1.3)) < m(0.42)) & (np.mod(u, 0.080) > 0.026), PANE)
    S += [rot.solid(box(a, b, y0 + 0.02, y1 - 0.02, H, H2), mat=wood), gutter(rot, a - 0.016, b + 0.016, y0 + 0.004, y1 - 0.004, H2, m(0.35), (120, 116, 110)), flat_roof(rot, a - 0.016, b + 0.016, y0 + 0.004, y1 - 0.004, H2 + m(0.35) - 0.5, (128, 126, 120))]
    S += track_roof(rot, 0.12, 1.0, y0, m(4.1), depth=0.19, sheet=(44, 100, 76), post=G, n=6, drop=-0.6) + [rot.solid(box(0.12, 1.0, y0 - 0.194, y0 - 0.182, m(3.9), m(4.8)), G)]

    def cage(ctx):
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        out = np.tile(np.array((178, 204, 200), float), (ctx.z.size, 1))
        out = paint(out, ctx.z < m(0.8), (196, 194, 186))
        return paint(out, (np.mod(u, 0.040) < 0.007) | (np.abs(ctx.z - m(0.9)) < 0.4) | (ctx.z > m(3.0)), G)
    S += [rot.solid(box(0.01, 0.115, y0 - 0.17, y1 - 0.02, 0, m(3.4)), mat=cage), rot.solid(box(0.0, 0.125, y0 - 0.185, y1 - 0.005, m(3.4), m(3.8)), (60, 112, 90), snow=True)]
    return S + [track_board(rot, 0.36, 0.56, y0 - 0.196, m(3.9), m(4.8)), board(rot, 0.48, 0.70, y1 + 0.012, m(4.0), m(4.9))] + apron(rot, 0.5, 0.5, STREET, (178, 172, 162))


MODELS = {"praha_liben_hall": liben_hall, "praha_liben_wing": liben_wing(False), "praha_liben_end": liben_wing(True), "praha_rajska_tower": rajska_tower, "praha_uhrineves_house": uhrineves_house, "praha_uhrineves_wing": uhrineves_wing, "praha_sedlec": sedlec, "praha_pocernice_house": pocernice_house,
          "praha_pocernice_hall": pocernice_hall, "praha_klanovice": klanovice}

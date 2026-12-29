"""Station buildings of the Jihomoravský kraj outside Brno, the second choice (group StationsJMK, 29 December 2026): Hodonín, Bílovice nad Svitavou, Adamov, Veselí nad Moravou, Moravský Písek, Blansko, Strážnice, Rájec-Jestřebí, Sokolnice-Telnice, Petrov u Strážnice. After the list
registers/JMK/2026-12-29/stations_rail.md and the photographs on Wikimedia Commons named per model.
The frame is stationkit.py's: x east, y south, the street front at large y, the tracks at small y; seen from the tracks the left end is at large x. All of them but Hodonín stand west or north of their tracks on the owner's map, so the game shows their track side."""
from __future__ import annotations

import numpy as np

import core
from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, track_roof
from stations import box, gutter, row
from stations_jhc import Clip
from stations_kvk2 import windows
from stations_lbk2 import arched, rubble, then
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import brick_rows, clipped_roof, end_gables, planks
from stations_stc2 import attic, flipped, side_of
from stations_ulk2 import strips
from stations_ulk3 import KW, PANE, TWO
from stations_vys import _Turned
from stations_vys3 import cross_gable, post
from village import flat, gable_prism, gable_roof, hip_prism, m, season_snow, sheet_metal, tiles

STREET, TRACK = (176, 172, 162), (184, 180, 172)


def frustum(a, b, y0, y1, z0, z1, lo, hi, power=1.0):
    """a roof cut flat on top: `lo` wider than the plan at z0, `hi` (negative: narrower) at z1"""
    def f(p):
        t = np.clip((p[2] / ZW - z0) / (z1 - z0), 0, 1) ** power
        s = lo + (hi - lo) * t
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.62, np.maximum(z0 - p[2] / ZW, p[2] / ZW - z1) * ZW)
    return f


def on_wall(ctx, axis="x"):
    """places on the walls facing the street and the tracks ('x') or the ends ('y') and the coordinate along them"""
    return side_of(ctx, axis), (ctx.x if axis == "x" else ctx.y)


def fields(xs, ys, w, z0, z1, col):
    """broad fields of another colour round the windows"""
    def f(ctx, out):
        for axis, cs in (("x", xs), ("y", ys)):
            s, u = on_wall(ctx, axis)
            for c in cs:
                out = paint(out, s & (np.abs(u - c) < w / 2) & (ctx.z > z0) & (ctx.z < z1), col)
        return out
    return f


def end_board(rot, x, ya, yb, z0, z1):
    """the blue name board on an end wall"""
    return board(_Turned(rot), ya, yb, x, z0, z1, t=0.007)


def low_brick(col, joint, z1, d=8):
    """a foot of bricks"""
    def f(ctx, out):
        s = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < z1)
        return np.where(s[:, None], np.where((np.mod(ctx.z, 1.0) < 0.3)[:, None], np.array(joint, float), np.array(col, float)), out)
    return f


# ----------------------------------------------------------------- Hodonín
HO_Y, HO_G, HO_R, HO_K, HO_B, HO_D = (240, 186, 88), (148, 142, 130), (164, 60, 55), (98, 44, 46), (152, 70, 58), (54, 52, 56)


def _ho_walls(xs, ys, w, zt, square=True, zw=(m(1.5), m(3.5))):
    """grey pilasters and frieze, yellow fields, round-arched dark windows, small square ones under the cornice, a foot of red brick"""
    def f(ctx, out):
        out = fields(xs, ys, w, m(0.9), zt, HO_Y)(ctx, out)
        r = 0.023
        for axis, cs in (("x", xs), ("y", ys)):
            s, u = on_wall(ctx, axis)
            for c in cs:
                d = np.hypot((u - c) * TW, np.maximum(ctx.z - zw[1], 0) * ZW)
                on = s & (ctx.z > zw[0])
                out = paint(out, on & (d < r * TW + 1.0) & (np.abs(u - c) < r + 0.016), HO_G)
                out = paint(out, on & (d < r * TW), HO_D)
                out = paint(out, on & (d < r * TW) & (np.abs(u - c) < 0.0028), (92, 90, 92))
                if square:
                    out = paint(out, s & (np.abs(u - c) < 0.026) & (np.abs(ctx.z - m(5.9)) < m(0.5)), HO_G)
                    out = paint(out, s & (np.abs(u - c) < 0.020) & (np.abs(ctx.z - m(5.9)) < m(0.36)), HO_D)
        return low_brick(HO_B, (176, 110, 92), m(0.9))(ctx, out)
    return f


def _ho_canopy(rot, a, b, y0, n):
    """the canopy along the tracks: dark red iron posts, a broad light grey edge"""
    return track_roof(rot, a, b, y0, m(4.4), depth=0.21, sheet=(150, 150, 148), post=HO_K, n=n, drop=0.5) + [rot.solid(box(a, b, y0 - 0.216, y0 - 0.206, m(3.9), m(4.6)), (168, 172, 172), snow=True)]


def hodonin_pavilion(rot, snow):
    """Hodonín, a corner pavilion: warm yellow between grey pilasters, tall round-arched dark windows, small square ones under a deep grey cornice on brackets, a foot of red brick, a steep red sheet roof cut flat on top with a dark iron cresting round the flat; beside it the lower middle begins, at its outer side a low
    yellow annexe with a grey edge (photos Hodonín, železniční stanice (1763), 2021; Hodonín staniční budova (červen 2024))"""
    rot = Clip(rot)
    a, b, y0, y1, H, h = 0.17, 0.72, 0.35, 0.80, m(7.4), m(3.5)
    R = sheet_metal(HO_R, 0.026)
    xs, ys = row(3, a + 0.03, b - 0.03), row(3, y0 + 0.025, y1 - 0.025)
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=lambda ctx: _ho_walls(xs, ys, 0.112, m(6.6))(ctx, flat(HO_G, 5)(ctx)))]

    def eaves(ctx):                                                                # brackets under the cornice
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        return np.where(((np.mod(u, 0.030) < 0.012) & (ctx.z < H - m(0.05)))[:, None], np.array((112, 106, 98), float), np.array((164, 158, 146), float))
    S += [rot.solid(box(a - 0.016, b + 0.016, y0 - 0.016, y1 + 0.016, H - m(0.7), H + m(0.15)), mat=eaves)]
    S += [rot.solid(frustum(a, b, y0, y1, H + m(0.15), H + h, 0.040, -0.115), mat=season_snow(R, snow, 0.4)), rot.solid(box(a + 0.112, b - 0.112, y0 + 0.112, y1 - 0.112, H + h, H + h + 0.6), HO_K, snow=True)]
    i, zc = 0.116, H + h + 0.5

    def crest(p):                                                                   # iron lace round the flat top
        z = p[2] / ZW - zc
        ring = np.maximum(sd_box(p, (a + i, y0 + i, zc), (b - i, y1 - i, zc + m(1.05))), -sd_box(p, (a + i + 0.010, y0 + i + 0.010, zc - 1), (b - i - 0.010, y1 - i - 0.010, zc + 9)))
        u = np.mod((p[0] + p[1]) / TW, 0.036) / 0.036
        lace = np.minimum(np.abs(z - m(0.92)) - 0.42, np.minimum((np.abs(u - 0.5) - 0.16) * 0.036 * TW, np.abs(z - 0.2) - 0.35))
        return np.maximum(ring, lace)
    S += [rot.solid(crest, HO_K)] + [rot.solid(box(x - 0.006, x + 0.006, y - 0.006, y + 0.006, zc, zc + m(1.9)), HO_K) for x in (a + i + 0.004, b - i - 0.004) for y in (y0 + i + 0.004, y1 - i - 0.004)]
    S += _ho_middle(rot, snow, b, 1.02, (0.80, 0.93))
    S += [rot.solid(box(0.02, a, y0 + 0.05, y1 - 0.06, 0, m(3.7)), mat=lambda ctx: low_brick(HO_B, (176, 110, 92), m(0.9))(ctx, windows((), 0, 0, 0)(ctx, flat(HO_Y, 5)(ctx)))), gutter(rot, 0.008, a, y0 + 0.038, y1 - 0.048, m(3.7), m(0.8), (166, 170, 170)), flat_roof(rot, 0.008, a, y0 + 0.038, y1 - 0.048, m(4.5) - 0.5)]
    S += [rot.solid(box((a + b) / 2 - 0.026, (a + b) / 2 + 0.026, y1, y1 + 0.004, m(0.3), m(3.3)), HO_D), rot.solid(box((a + b) / 2 - 0.05, (a + b) / 2 + 0.05, y1, y1 + 0.05, 0, m(0.35)), (172, 168, 158), snow=True)]
    return S + _ho_canopy(rot, 0.0, 1.0, 0.40, 4) + [board(rot, (a + b) / 2 - 0.088, (a + b) / 2 + 0.088, y1 + 0.004, m(4.35), m(5.35))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def _ho_middle(rot, snow, a, b, xs):
    y0, y1, H = 0.40, 0.75, m(4.9)
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=lambda ctx: _ho_walls(xs, (), 0.088, m(4.0), False)(ctx, flat(HO_G, 5)(ctx))), gutter(rot, a, b, y0 - 0.012, y1 + 0.012, H - m(0.25), m(0.35), (164, 158, 146))]
    return S + [rot.solid(gable_roof(a - 0.01, b + 0.02, y0 - 0.030, y1 + 0.030, H, H + m(2.5), 1.5, "x"), mat=season_snow(sheet_metal(HO_R, 0.026), snow, 0.5))]


def hodonin_middle(rot, snow):
    """Hodonín, the lower middle between the pavilions, one storey of the same tall arched windows under a plain red roof (the same photographs)"""
    rot = Clip(rot)
    xs = row(7, 0.0, 1.0)
    S = _ho_middle(rot, snow, -0.05, 1.05, xs) + [chimney(rot, x, 0.60, m(6.4), m(8.4), (150, 66, 56), 0.013) for x in (0.26, 0.80)]
    S += [rot.solid(box(xs[k] - 0.024, xs[k] + 0.024, 0.75, 0.755, m(0.3), m(3.3)), HO_D) for k in (1, 5)]
    return S + _ho_canopy(rot, 0.0, 1.0, 0.40, 4) + [track_board(rot, 0.40, 0.60, 0.186, m(3.0), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Bílovice nad Svitavou
BI_W, BI_R, BI_S, BI_P = (242, 241, 236), (202, 104, 68), (156, 132, 102), (138, 164, 152)


def _bi_foot(ctx, out):
    low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(1.0))
    return np.where(low[:, None], rubble(BI_S, (116, 96, 72))(ctx, flat(BI_S, 14)(ctx)), out)


def _bi_veranda(rot, snow, a, b, posts):
    """the long open veranda: a dark flat-pitched roof on carved posts of light grey-green, a white wall behind"""
    y0, y1, H = 0.28, 0.72, m(3.9)

    def wall(ctx):
        out = _bi_foot(ctx, flat(BI_W, 4)(ctx))
        s, u = on_wall(ctx)
        out = paint(out, s & (np.abs(np.mod(u, 0.5) - 0.13) < 0.024) & (ctx.z < m(2.3)), (150, 152, 148))                          # doors
        out = paint(out, s & (np.abs(np.mod(u, 0.5) - 0.36) < 0.052) & (np.abs(ctx.z - m(1.9)) < m(0.55)), (62, 68, 76))           # poster cases
        return out
    S = [rot.solid(box(a, b, y1 - 0.075, y1 - 0.055, 0, m(4.3)), mat=wall), rot.solid(gable_roof(a - 0.01, b + 0.01, y0 - 0.02, y1 + 0.02, H, H + m(1.7), 1.4, "x"), mat=season_snow(sheet_metal((74, 74, 76), 0.022), snow, 0.3)),
         rot.solid(box(a, b, y0 + 0.004, y0 + 0.018, H - m(0.55), H - m(0.1)), BI_P), rot.solid(box(a, b, y0, y1, 0, 0.5), (160, 156, 148))]
    for x in posts:
        S.append(post(rot, x, y0 + 0.011, H, BI_P, 0.010))
        for d in (-1, 1):
            S.append(rot.solid(lambda p, x=x, d=d: np.maximum(np.abs(p[1] - (y0 + 0.011) * TW) - 0.55, np.maximum(np.abs((p[0] - x * TW) * d - (p[2] / ZW - H + m(1.55)) * ZW * 0.95) * 0.7 - 0.6, np.maximum(H - m(1.55) - p[2] / ZW, p[2] / ZW - H + m(0.3)) * ZW)), BI_P))
    return S


def bilovice_house(rot, snow):
    """Bílovice nad Svitavou, the villa of 1913, white since 2020: two storeys on a foot of rough brown stone under a high tent roof of orange tiles, small clipped gables to the tracks and the end, at the street side a square tower of four storeys with three small windows high up and a very steep pointed tiled roof with two
    iron points; beside the house the veranda begins (photos Bílovice-nad-Svitavou-zastávka2021; Bílovice nad Svitavou (DSC00251); Bilovice nad Svitavou (train station) 2019-05-31, both in the old paint)"""
    a, b, y0, y1, H = 0.08, 0.80, 0.34, 0.74, m(7.4)
    R, T = tiles(BI_R, dark=0.86, speck=0.06), season_snow(tiles(BI_R, dark=0.86, speck=0.06), snow, 0.5)
    kw = dict(trim=(196, 198, 194), shape=None, extra=_bi_foot, **KW)
    S = block(rot, snow, a, b, y0, y1, H, BI_W, None, floors=TWO, xs=(0.17, 0.27, 0.42, 0.53), w=0.044, nside=0, **kw)
    S += [rot.solid(hip_prism(a - 0.040, b + 0.040, y0 - 0.040, y1 + 0.040, H, H + m(5.0), 0.26), mat=T)]
    # the bay to the tracks at the veranda's end, the bay of the end wall
    S += block(rot, snow, 0.58, b, y0 - 0.026, 0.60, H + m(0.2), BI_W, None, floors=TWO, n=2, w=0.040, nside=0, back=True, **kw)
    S += clipped_roof(rot, snow, 0.58, b, y0 - 0.026, 0.66, H + m(0.2), m(2.9), attic(flat(BI_W, 4), 0.69, H + m(0.7), 0.018, m(0.8), 3, "x", (196, 198, 194), 0.034), R, over=0.030, at=0.50, depth=0.10)
    Q = _Turned(rot)
    S += block(Q, snow, 0.42, 0.68, a - 0.024, 0.40, H + m(0.2), BI_W, None, floors=TWO, n=3, w=0.040, nside=0, **kw)
    S += clipped_roof(Q, snow, 0.42, 0.68, a - 0.024, 0.44, H + m(0.2), m(3.0), attic(flat(BI_W, 4), 0.55, H + m(0.7), 0.018, m(0.8), 3, "x", (196, 198, 194), 0.034), R, over=0.030, at=0.50, depth=0.10)
    # the flat-roofed part with its round arch towards the street
    S += block(rot, snow, a, 0.42, y1 - 0.02, 0.88, H - m(0.2), BI_W, None, floors=TWO, n=2, w=0.044, nside=1, **kw) + [gutter(rot, a - 0.012, 0.42, y1, 0.892, H - m(0.2), m(0.3), (120, 116, 112)), flat_roof(rot, a - 0.012, 0.42, y1 - 0.03, 0.892, H + m(0.1) - 0.4, (126, 122, 118))]
    # the tower
    t0, t1, u0, u1, HT = 0.42, 0.62, 0.68, 0.88, m(10.6)

    def shaft(ctx):
        out = flat(BI_W, 4)(ctx)
        for ax, c in (("x", (t0 + t1) / 2), ("y", (u0 + u1) / 2)):
            s, u = on_wall(ctx, ax)
            for k in (-1, 0, 1):
                out = paint(out, s & (np.abs(u - c - 0.046 * k) < 0.013) & (np.abs(ctx.z - m(9.4)) < m(0.72)), (72, 76, 80))
            out = paint(out, s & (np.abs(u - c) < 0.018) & (np.abs(ctx.z - m(6.0)) < m(0.7)), (72, 76, 80))
            q = np.minimum(np.abs(u - c + 0.1), np.abs(u - c - 0.1)) < 0.018
            out = paint(out, s & q & (np.mod(ctx.z, m(0.8)) < m(0.45)) & (ctx.z < m(7.6)), (214, 210, 200))
        return _bi_foot(ctx, out)
    S += [rot.solid(box(t0, t1, u0, u1, 0, HT), mat=shaft), rot.solid(frustum(t0, t1, u0, u1, HT - m(0.15), HT + m(1.2), 0.038, -0.004), mat=T)]
    ym, zt = (u0 + u1) / 2, HT + m(6.6)

    def chisel(p):                                                              # steep on all sides, ending in a short ridge along x
        t = np.clip((p[2] / ZW - HT - m(1.1)) / (zt - HT - m(1.1)), 0, 1)
        sx, sy = -0.002 - 0.072 * t, -0.002 - 0.096 * t
        return np.maximum(np.maximum(np.maximum((t0 - sx) * TW - p[0], p[0] - (t1 + sx) * TW), np.maximum((u0 - sy) * TW - p[1], p[1] - (u1 + sy) * TW)) * 0.9, np.maximum(HT + m(1.0) - p[2] / ZW, p[2] / ZW - zt) * ZW)
    S += [rot.solid(chisel, mat=T)] + [rot.solid(box(x - 0.005, x + 0.005, ym - 0.005, ym + 0.005, zt - 1, zt + m(1.0)), (84, 82, 80)) for x in (t0 + 0.078, t1 - 0.078)]
    S += [chimney(rot, 0.40, 0.54, H + m(3.6), H + m(6.0), (206, 204, 198), 0.020)]
    return S + _bi_veranda(rot, snow, b, 1.0, (0.90,)) + [track_board(rot, 0.24, 0.48, y0 - 0.004, m(3.4), m(4.2)), end_board(rot, a - 0.032, 0.45, 0.65, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def bilovice_veranda(rot, snow):
    """Bílovice nad Svitavou, the long timber veranda along the platform beside the villa (photos Bílovice-nad-Svitavou-zastávka2021; Bílovice nad Svitavou (DSC00247))"""
    return _bi_veranda(rot, snow, 0.0, 0.94, (0.05, 0.225, 0.40, 0.575, 0.75, 0.92)) + [rot.solid(box(x - 0.06, x + 0.06, 0.58, 0.615, m(0.45), m(0.62)), (112, 84, 60)) for x in (0.24, 0.72)] + [track_board(rot, 0.40, 0.60, 0.282, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Strážnice
SZ_Y, SZ_R, SZ_K, SZ_F = (250, 224, 128), (66, 64, 66), (92, 54, 46), (250, 249, 244)
SZ_RED, SZ_BLUE = (214, 52, 48), (38, 66, 168)


def flowers(xs, w, z0, z1, ys=(), h=m(0.75)):
    """white frames whose upper part is a band of red and blue flowers"""
    def f(ctx, out):
        for axis, cs in (("x", xs), ("y", ys)):
            s, u = on_wall(ctx, axis)
            for c in cs:
                d = np.abs(u - c)
                out = paint(out, s & (d < w / 2 + 0.012) & (ctx.z > z0 - 0.6) & (ctx.z < z1 + h + 0.7), SZ_F)
                band = s & (d < w / 2 + 0.010) & (ctx.z > z1 + 0.5) & (ctx.z < z1 + h + 0.4)
                k = np.floor((u - c) / 0.0135 + 100) + np.floor((ctx.z - z1 - 0.5) / 1.5)
                out = paint(out, band & (np.mod(k, 2) == 0), SZ_RED)
                out = paint(out, band & (np.mod(k, 4) == 1), SZ_BLUE)
                out = paint(out, s & (d < w / 2) & (d > 0.003) & (ctx.z > z0) & (ctx.z < z1), PANE)
        return out
    return f


def _sz_arch(c, face):
    """the wide white arch full of flowers round the brown door"""
    def f(ctx, out):
        s = (ctx.n[:, 1] * face > 0.7)
        d = np.hypot((ctx.x - c) * TW, np.maximum(ctx.z - m(2.2), 0) * ZW)
        out = paint(out, s & (d < 5.2), SZ_F)
        ring = s & (d < 4.7) & (d > 3.0) & (ctx.z > m(1.9))
        k = np.floor(np.arctan2((ctx.z - m(2.2)) * ZW, (ctx.x - c) * TW) / 0.30)
        out = paint(out, ring & (np.mod(k, 2) == 0), SZ_RED)
        out = paint(out, ring & (np.mod(k, 4) == 1), SZ_BLUE)
        return paint(out, s & (d < 2.2), (176, 88, 46))
    return f


def straznice_house(rot, snow):
    """Strážnice: two storeys, light yellow, every window in a white frame with a band of red and blue Slovácko flowers on top, the door in a wide white arch full of flowers, a dark flat hipped roof with brown eaves (photos Strážnice nádraží, staniční budova; Staniční budova (říjen 2023); Straznice; Slovácký motiv u dveří)"""
    a, b, y0, y1, H = 0.10, 0.88, 0.38, 0.76, m(7.2)
    up, dn = row(5, a + 0.02, b - 0.02), row(5, a + 0.02, b - 0.02)

    def walls(ctx):
        out = flat(SZ_Y, 4)(ctx)
        n = ctx.n[:, 1] < 0
        tr = flowers(up, 0.046, m(4.2), m(5.4))(ctx, flowers(dn[:4], 0.046, m(1.1), m(2.5))(ctx, out))
        st = flowers((0.17, 0.30, 0.38, 0.46, 0.56, 0.64, 0.72, 0.81), 0.038, m(4.2), m(5.4))(ctx, flowers((0.17, 0.28, 0.60, 0.69, 0.79), 0.040, m(1.1), m(2.5))(ctx, out))
        out = np.where(n[:, None], _sz_arch(dn[4], -1)(ctx, tr), _sz_arch(0.44, 1)(ctx, st))
        return flowers((), 0.050, m(4.2), m(5.4), ys=(0.50,))(ctx, out)
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=walls), rot.solid(box(a - 0.038, b + 0.038, y0 - 0.038, y1 + 0.038, H - m(0.25), H + m(0.15)), SZ_K), rot.solid(hip_prism(a - 0.044, b + 0.044, y0 - 0.044, y1 + 0.044, H + m(0.1), H + m(2.5), 0.42), mat=season_snow(tiles(SZ_R, dark=0.84, speck=0.04), snow, 0.5))]
    S += _sz_low(rot, b, 1.0, None, (0.95,))
    S += [chimney(rot, x, y, H + m(1.4), H + m(z), (240, 238, 230), 0.013) for x, y, z in ((0.32, 0.62, 3.2), (0.52, 0.60, 3.0), (0.70, 0.52, 3.2))]
    return S + [track_board(rot, 0.40, 0.58, y0 - 0.002, m(3.15), m(3.95)), board(rot, 0.34, 0.54, y1 + 0.002, m(3.5), m(4.1)), end_board(rot, a - 0.007, 0.60, 0.73, m(5.0), m(5.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def _sz_low(rot, a, b, posts, xs, wall_end=False):
    """the long low wing: on the track side open under its flat roof"""
    H, y0, yb, y1 = m(3.7), 0.30, 0.46, 0.72

    def walls(ctx):
        out = flat(SZ_Y, 4)(ctx)
        n = ctx.n[:, 1] < 0
        tr = flowers(xs, 0.046, 0.4, m(2.2), h=m(0.6))(ctx, out)
        for c in xs:
            tr = paint(tr, side_of(ctx) & (np.abs(ctx.x - c) < 0.023) & (ctx.z < m(2.2)), (236, 238, 236))
        st = flowers(row(max(1, round((b - a) * 8)), a, b), 0.044, m(1.0), m(2.4), h=m(0.6))(ctx, out)
        return np.where(n[:, None], tr, st)

    def roof(ctx):
        return np.where((ctx.n[:, 2] > 0.6)[:, None], flat((136, 130, 126), 6)(ctx), np.array((112, 48, 48), float))
    S = [rot.solid(box(a, b, yb, y1, 0, H), mat=walls), rot.solid(box(a, b + (0.012 if b < 1 else 0), y0 - 0.012, y1 + 0.016, H, H + m(0.55)), mat=roof, snow=True), rot.solid(box(a, b, y0, yb, 0, 0.5), (164, 156, 148))]
    return S + [rot.solid(box(x - 0.014, x + 0.014, y0, y0 + 0.024, 0, H), (134, 48, 50)) for x in posts or ()]


def straznice_wing(rot, snow):
    """Strážnice, the long low yellow wing, on the track side open under a canopy on dark red posts, white doors with the same flowers behind, towards the street a row of flowered windows (the same photographs)"""
    S = _sz_low(rot, 0.0, 0.92, (0.06, 0.34, 0.62, 0.895), (0.12, 0.25, 0.46, 0.57, 0.80))
    S += [rot.solid(box(0.905, 0.93, 0.44, 0.74, 0, m(5.0)), SZ_Y, snow=True)]
    return S + [rot.solid(box(x - 0.055, x + 0.055, 0.42, 0.455, m(0.45), m(0.62)), (140, 74, 60)) for x in (0.36, 0.69)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Adamov
AD_W, AD_R, AD_F, AD_K = (194, 184, 166), (70, 74, 82), (132, 96, 58), (186, 96, 72)


def _ad_windows(floors, track, w=0.030, ys=()):
    """small windows in brown frames; `track`: other places on the platform side"""
    def f(ctx, out):
        n = ctx.n[:, 1] < 0
        a = b = out
        for xs, z0, z1 in floors:
            a = windows(xs, w, z0, z1, AD_F)(ctx, a)
        for xs, z0, z1 in track:
            b = windows(xs, w, z0, z1, AD_F)(ctx, b)
        out = np.where((side_of(ctx) & n)[:, None], b, a)
        return windows((), w, m(4.6), m(6.0), AD_F, ys=ys)(ctx, out)
    return f


def _ad_house(rot, snow, a, b, y0, y1, H, wins, rise=m(2.2), over=0.030):
    R = sheet_metal(AD_R, 0.024)
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=lambda ctx: wins(ctx, paint(flat(AD_W, 4)(ctx), ctx.z < m(0.35), (96, 96, 98)))), rot.solid(box(a - over, b + over, y0 - over, y1 + over, H - m(0.12), H + m(0.18)), (58, 62, 70), snow=True)]
    return S + [rot.solid(hip_prism(a - over, b + over, y0 - over, y1 + over, H + m(0.15), H + rise, max(0.0, 0.9 * ((b - a) - (y1 - y0)))), mat=season_snow(R, snow, 0.4))]


def adamov_house(rot, snow):
    """Adamov, the house beside the roofed platform: a plain block of two storeys, smooth beige-grey, small windows in brown frames, upstairs none towards the platform, a flat hipped roof of dark grey sheet with a red brick chimney, at the outer end a part of one storey (photos Adamov, nádraží, březen 2024 07 and 05)"""
    a, b, y0, y1, H = 0.06, 0.64, 0.38, 0.76, m(7.0)
    dn, up = row(4, a, b), row(4, a, b)
    S = _ad_house(rot, snow, a, b, y0, y1, H, _ad_windows(((up, m(4.6), m(6.0)), (dn, m(1.1), m(2.5))), ((dn, m(1.1), m(2.5)),), 0.044, ys=row(3, y0, y1)))
    S += _ad_house(rot, snow, b - 0.01, 0.95, y0 + 0.05, y1 - 0.03, m(3.8), _ad_windows((((0.72, 0.86), m(1.1), m(2.5)),), (((0.72, 0.86), m(1.1), m(2.5)),), 0.040), m(1.5), 0.024)
    S += [chimney(rot, 0.22, 0.58, H + m(1.0), H + m(3.4), AD_K, 0.017), rot.solid(box(0.18, 0.20, y1, y1 + 0.004, 0, m(2.3)), (96, 72, 52))]
    return S + [track_board(rot, 0.26, 0.46, y0 - 0.002, m(3.5), m(4.4)), board(rot, 0.26, 0.46, y1 + 0.002, m(3.4), m(4.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def adamov_second(rot, snow):
    """Adamov, the other house, beyond the stair building: the same block with a row of windows upstairs too, air conditioners and the owner's white sign on its free end (photos Adamov, nádraží, březen 2024 01; Adamov - Adamov zastávka, 2025-04, obr01)"""
    a, b, y0, y1, H = 0.12, 0.90, 0.38, 0.78, m(7.0)
    up, dn = (0.17, 0.35, 0.42, 0.62, 0.69, 0.85), (0.17, 0.33, 0.50, 0.68, 0.85)
    W = _ad_windows(((up, m(4.6), m(6.0)), (dn, m(1.1), m(2.5))), ((up, m(4.6), m(6.0)), (dn, m(0.6), m(2.5))), 0.036)

    def walls(ctx, out):
        out = W(ctx, out)
        s = (ctx.n[:, 0] < -0.7)
        for y, z in ((0.66, 3.3), (0.72, 3.3), (0.66, 2.2), (0.72, 2.2)):
            out = paint(out, s & (np.abs(ctx.y - y) < 0.022) & (np.abs(ctx.z - m(z)) < m(0.42)), (232, 234, 234))
        return paint(out, s & (np.abs(ctx.y - 0.50) < 0.055) & ((np.abs(ctx.z - m(5.4)) < 0.5) | (np.abs(ctx.z - m(5.0)) < 0.5)), (246, 246, 246))
    S = _ad_house(rot, snow, a, b, y0, y1, H, walls)
    return S + [chimney(rot, 0.62, 0.60, H + m(1.2), H + m(2.8), (150, 152, 154), 0.010), track_board(rot, 0.22, 0.42, y0 - 0.002, m(3.2), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def adamov_bridge(rot, snow):
    """Adamov, the stair building between the two houses, all clad in white perforated sheet with a pattern of triangles; out of its upper floor the white lattice footbridge leaves over the platform and the tracks (jmk2.adamov_bridge goes on) (photos Adamov, nádraží, březen 2024 10 and 01)"""
    import jmk2 as B
    from msk_bridge import px
    a, b, y0, y1 = 0.16, 0.84, 0.36, 0.72
    top = px(B.AD_DECK + B.AD_H + 3.0)

    def sheet(ctx):
        z = ctx.z * core.STRETCH[1]
        u = np.where(side_of(ctx), ctx.x - a, ctx.y - y0)
        p, h = 0.136, 12.0                                                           # triangles standing and hanging in turn, some filled more densely
        k, t = np.floor(u / p), np.floor(z / h)
        q, v = np.mod(u, p) / p, np.mod(z, h) / h
        q = np.where(np.mod(k + t, 2) == 0, q, 1 - q)
        out = np.where((q > v)[:, None], np.array((222, 224, 226), float), np.array((196, 199, 203), float))
        out = np.where((np.mod(k * 2 + t * 3, 5) < 1)[:, None], np.array((232, 234, 235), float), out)
        line = (np.abs(q - v) < 0.085) | (np.mod(z, h) < 0.8)
        out = np.where(line[:, None], np.array((246, 247, 248), float), out)
        out = np.where((((np.floor(u * 128) + np.floor(z)) % 2 == 0) & ~line)[:, None], out - 12, out)
        return np.where((z < 1.6)[:, None], np.array((150, 150, 150), float), out)
    S = [rot.solid(box(a, b, y0, y1, 0, top), mat=sheet), gutter(rot, a - 0.006, b + 0.006, y0 - 0.006, y1 + 0.006, top - 0.2, 0.7, (236, 238, 238)), flat_roof(rot, a - 0.006, b + 0.006, y0 - 0.006, y1 + 0.006, top + 0.5 - 0.4, (170, 174, 176))]
    S += [rot.solid(box(0.40, 0.60, y1, y1 + 0.004, 0, m(2.6)), (92, 98, 104)), rot.solid(box(0.24, 0.40, y0 - 0.004, y0, 0, m(2.6)), (92, 98, 104))]
    # the fence of white bars on both sides of the building
    S += [rot.solid(lambda p, x0=x0, x1=x1: np.maximum(sd_box(p, (x0, 0.30, 0), (x1, 0.306, m(1.5))), (np.abs(np.mod(p[0] / TW, 0.022) - 0.011) - 0.0045) * TW), (236, 238, 238)) for x0, x1 in ((0.0, a), (b, 1.0))]
    B.adamov_span(0.0, y0, lambda fn, col, mat, sn: S.append(rot.solid(fn, col, mat=mat, snow=sn)))
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Veselí nad Moravou
VM_W, VM_T, VM_C, VM_E, VM_F = (248, 228, 176), (124, 54, 50), (244, 214, 156), (134, 58, 46), (250, 250, 248)
VM_Y = (0.44, 0.74, m(7.6))


def _vm_long(rot, snow, a, b, xs):
    """the long house: towards the street a ground floor of dark red-brown tiles under a deep cream canopy, wide white windows above it and small dark red slots; towards the tracks cream with two rows of windows, dark red eaves"""
    y0, y1, H = VM_Y
    P = (120, 176, 184)

    def walls(ctx):
        out = flat(VM_W, 4)(ctx)
        st = low_brick(VM_T, (100, 42, 42), m(3.3))(ctx, out)
        for c in xs:
            d = np.abs(ctx.x - c)
            for lo, hi in ((m(0.9), m(2.7)), (m(4.2), m(5.7))):
                st = paint(st, (d < 0.052) & (ctx.z > lo) & (ctx.z < hi), VM_F)
                st = paint(st, (d < 0.044) & (np.abs(np.mod((ctx.x - c) / 0.044 * 1.5 + 0.5, 1) - 0.5) < 0.40) & (ctx.z > lo + 0.7) & (ctx.z < hi - 0.5), P)
            st = paint(st, (np.abs(ctx.x - c - 0.04) < 0.022) & (np.abs(ctx.z - m(6.6)) < 0.8), (160, 52, 48))
        tr = paint(out, ctx.z < m(0.5), (150, 140, 128))
        for c in xs:
            d = np.abs(ctx.x - c)
            for lo, hi in ((m(1.0), m(2.7)), (m(4.4), m(6.1))):
                tr = paint(tr, (d < 0.050) & (ctx.z > lo) & (ctx.z < hi), VM_F)
                tr = paint(tr, (d < 0.043) & (d > 0.004) & (ctx.z > lo + 0.6) & (ctx.z < hi - 0.5), P)
        s = side_of(ctx)
        return np.where((s & (ctx.n[:, 1] > 0))[:, None], st, np.where(s[:, None], tr, out))
    S = [rot.solid(box(a, b, y0, y1, 0, H), mat=walls), rot.solid(box(a, b, y1 - 0.05, y1 + 0.004, H - 0.2, H + m(0.7)), VM_W, snow=True), rot.solid(box(a, b, y0 - 0.034, y1 - 0.05, H - m(0.1), H + m(0.3)), VM_E, snow=True), rot.solid(box(a, b, y0 - 0.022, y1 - 0.05, H + m(0.3), H + m(0.3) + 0.5), (126, 120, 116), snow=True)]
    return S + [rot.solid(box(a, b, y1, y1 + 0.150, m(3.3), m(3.85)), VM_C, snow=True)]


def _vm_canopy(rot, a, b, n):
    """the orange canopy over the platform at the house"""
    y0 = VM_Y[0]
    return track_roof(rot, a, b, y0, m(4.0), depth=0.19, sheet=(130, 130, 130), post=(222, 128, 40), n=n, drop=-0.4) + [rot.solid(box(a, b, y0 - 0.196, y0 - 0.184, m(3.5), m(4.4)), (226, 122, 40), snow=True)]


def veseli_middle(rot, snow):
    """Veselí nad Moravou, the long house of two storeys, cream, with the orange canopy at the platform; it can repeat (photos Veselí nad Moravou nádraží (říjen 2023); Veselí nad Moravou, nádraží (1) and (3), 2020)"""
    rot = Clip(rot)
    y0, y1, H = VM_Y
    S = _vm_long(rot, snow, -0.05, 1.05, row(6, 0.0, 1.0)) + _vm_canopy(rot, 0.0, 1.0, 4)
    S += [post(rot, x, y1 + 0.135, m(3.3), (196, 172, 134), 0.010) for x in row(4)] + [chimney(rot, 0.36, 0.60, H, H + m(2.0), VM_T, 0.016)]
    return S + [board(rot, 0.36, 0.64, y1 + 0.151, m(3.85), m(4.85)), track_board(rot, 0.38, 0.62, y0 - 0.196, m(4.4), m(5.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def veseli_end(rot, snow):
    """Veselí nad Moravou, the plain end of the long house (the same photographs)"""
    rot = Clip(rot)
    a, y0, y1, H = 0.10, *VM_Y
    S = _vm_long(rot, snow, a, 1.05, (0.19, 0.35, 0.51, 0.67, 0.83, 0.96)) + _vm_canopy(rot, 0.30, 1.0, 3)
    return S + [post(rot, x, y1 + 0.135, m(3.3), (196, 172, 134), 0.010) for x in (0.16, 0.42, 0.68, 0.94)] + [track_board(rot, 0.52, 0.76, y0 - 0.196, m(4.4), m(5.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def veseli_tower(rot, snow):
    """Veselí nad Moravou, the end with the higher blocks: a tall blank end wall with VESELÍ n. M. in brown letters, beside it towards the street the block of flats of four storeys (photo Veselí nad Moravou nádraží (říjen 2023))"""
    rot = Clip(rot)
    y0, y1, H = VM_Y
    S = _vm_long(rot, snow, -0.05, 0.30, (0.06, 0.20)) + _vm_canopy(rot, 0.0, 0.22, 1)
    a, b, HA = 0.28, 0.80, m(9.0)

    def end(ctx):
        out = windows((0.40, 0.54, 0.68), 0.052, m(4.6), m(6.1), VM_F)(ctx, windows((0.40, 0.54, 0.68), 0.052, m(1.2), m(2.8), VM_F)(ctx, flat(VM_W, 4)(ctx)))
        s = ctx.n[:, 0] > 0.7
        out = windows((), 0.046, m(1.2), m(2.5), VM_F, ys=(0.56,))(ctx, windows((), 0.046, m(4.0), m(5.3), VM_F, ys=(0.56,))(ctx, out))
        name = s & (np.abs(ctx.z - m(7.7)) < m(0.42)) & (np.abs(ctx.y - 0.49) < 0.125) & (np.mod(ctx.y, 0.0270) < 0.0165) & (np.abs(ctx.y - 0.455) > 0.012)
        return paint(out, name, (128, 74, 48))
    S += [rot.solid(box(a, b, 0.35, 0.66, 0, HA), mat=end), gutter(rot, a - 0.006, b + 0.006, 0.344, 0.666, HA, m(0.3), (150, 92, 72)), flat_roof(rot, a - 0.006, b + 0.006, 0.344, 0.666, HA + m(0.3) - 0.4, (130, 124, 120))]
    c0, c1, u0, u1, HB = 0.40, 0.94, 0.64, 0.92, m(12.2)

    def flats(ctx):
        out = flat((250, 226, 160), 4)(ctx)
        for k in range(4):
            out = windows(row(3, c0, c1), 0.056, m(1.2 + 2.9 * k), m(2.6 + 2.9 * k), VM_F, ys=(0.78,) if k < 3 else ())(ctx, out)
        return paint(out, ctx.z < m(0.6), (150, 140, 128))
    S += [rot.solid(box(c0, c1, u0, u1, 0, HB), mat=flats), gutter(rot, c0 - 0.010, c1 + 0.010, u0 - 0.010, u1 + 0.010, HB, m(0.35), (128, 66, 54)), flat_roof(rot, c0 - 0.010, c1 + 0.010, u0 - 0.010, u1 + 0.010, HB + m(0.35) - 0.4, (126, 120, 118))]
    return S + [rot.solid(box(0.60, 0.606, 0.76, 0.766, HB, HB + m(2.6)), (150, 154, 156)), rot.solid(box(0.584, 0.622, 0.76, 0.766, HB + m(2.0), HB + m(2.0) + 0.6), (150, 154, 156))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Moravský Písek
MP_W, MP_L, MP_B, MP_R, MP_K = (232, 224, 204), (242, 238, 226), (112, 144, 168), (142, 56, 54), (84, 60, 50)


def _mp_walls(y0):
    """off-white, a pale moulding between the floors, the ground floor grey-blue towards the platform and white towards the street"""
    def f(ctx, out):
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.9)) & (np.linalg.norm(out - np.array(MP_W, float), axis=1) < 16)
        out = paint(out, low, MP_L)
        out = paint(out, low & side_of(ctx) & (ctx.n[:, 1] < 0), MP_B)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(4.0)) < 0.55), (206, 196, 176))
    return f


def _mp_canopy(rot, a, b, n):
    y0 = 0.40
    return track_roof(rot, a, b, y0, m(4.1), depth=0.20, sheet=(112, 70, 66), post=(86, 48, 48), n=n, drop=0.9) + [rot.solid(box(a, b, y0 - 0.206, y0 - 0.196, m(3.1), m(3.5)), (92, 52, 50))]


def _mp_gable(rot, snow, xa, xb, y0, y1, H, rise, over, at):
    """a low gable with a wide dark timber edge"""
    R = sheet_metal(MP_R, 0.026)
    S = cross_gable(rot, snow, xa, xb, y0, y1, H, rise, attic(flat(MP_W, 4), (xa + xb) / 2, H - m(0.2) + rise * 0.12, 0.012, m(0.8), 2, "x", (214, 204, 184), 0.030) if at else flat(MP_W, 4), R, over)
    hw = (xb - xa) / 2
    for y in (y0 - over - 0.006, y1 + over):
        S.append(rot.solid(gable_roof(xa - over - 0.004, xb + over + 0.004, y, y + 0.006, H - rise * over / hw - m(0.35), H + rise + 0.6, 2.4, "y"), MP_K))
    return S


def pisek_side(rot, snow):
    """Moravský Písek, one end of the mirrored house: two storeys, off-white and weathered, low gables with a wide dark timber edge under dark red sheet, at the outer street corner a square tower of three storeys under the same kind of roof; the ground floor grey-blue at the platform under a dark canopy on thin posts; the long low part
    begins (photos Moravský Písek, nádraží (5) and (4), 2025; Moravský Písek staniční budova (2023))"""
    rot = Clip(rot)
    a, b, y0, y1, H = 0.09, 0.72, 0.40, 0.72, m(7.6)
    R = sheet_metal(MP_R, 0.026)
    kw = dict(trim=(250, 249, 244), shape=None, extra=_mp_walls(y0), **KW)
    S = block(rot, snow, a, b, y0, y1, H, MP_W, None, floors=TWO, xs=(0.16, 0.28, 0.40, 0.52, 0.64), w=0.040, nside=2, **kw)
    S += [rot.solid(gable_roof(a - 0.036, b + 0.036, y0 - 0.040, y1 + 0.040, H - m(0.2), H + m(2.3), 1.5, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + m(2.1), "x"), mat=flat(MP_W, 4)), rot.solid(lambda p: np.maximum(gable_roof(a - 0.042, a - 0.034, y0 - 0.044, y1 + 0.044, H - m(0.6), H + m(2.3) + 0.4, 2.4, "x")(p), p[1] - 0.61 * TW), MP_K), rot.solid(gable_roof(b + 0.034, b + 0.042, y0 - 0.044, y1 + 0.044, H - m(0.6), H + m(2.3) + 0.4, 2.4, "x"), MP_K)]
    for xa, xb in ((a + 0.055, a + 0.245), (b - 0.22, b - 0.01)):                  # the shallow bays with their gables, to the platform at both ends, to the street at the inner one
        lo, hi = (y0 - 0.012, 0.56) if xa < 0.3 else (y0 - 0.012, y1 + 0.020)
        S += block(rot, snow, xa, xb, lo, hi, H, MP_W, None, floors=TWO, n=2, w=0.036, nside=0, **kw) + _mp_gable(rot, snow, xa, xb, lo, hi, H, m(1.7), 0.034, False)
    t0, t1, u0, u1, HT = 0.05, 0.27, 0.62, 0.85, m(10.6)
    S += block(rot, snow, t0, t1, u0, u1, HT, MP_W, None, floors=TWO, n=2, w=0.034, nside=2, **kw) + _mp_gable(rot, snow, t0, t1, u0, u1, HT, m(1.5), 0.046, False)

    def slots(ctx):
        out = flat(MP_W, 4)(ctx)
        for ax, c in (("x", (t0 + t1) / 2), ("y", (u0 + u1) / 2)):
            s, u = on_wall(ctx, ax)
            out = paint(out, s & (np.abs(np.abs(u - c) - 0.022) < 0.010) & (np.abs(ctx.z - m(9.1)) < m(0.62)), (96, 78, 70))
        return out
    S += [rot.solid(box(t0 - 0.001, t1 + 0.001, u0 - 0.001, u1 + 0.001, m(7.4), HT - 0.3), mat=slots)]
    S += _mp_low(rot, snow, b, 1.02, (0.80, 0.93))
    S += [chimney(rot, x, 0.55, H + m(1.4), H + m(3.4), (206, 192, 168), 0.014) for x in (0.40, 0.56)] + [chimney(rot, a - 0.018, 0.47, 0, H + m(3.4), (222, 212, 190), 0.018)]
    return S + _mp_canopy(rot, 0.12, 1.0, 5) + apron(rot, 0.5, 0.5, STREET, TRACK)


def _mp_low(rot, snow, a, b, xs):
    y0, y1, H = 0.42, 0.70, m(4.2)
    return block(rot, snow, a, b, y0, y1, H, MP_W, None, floors=((m(1.1), m(2.8)),), xs=xs, w=0.040, nside=0, trim=(250, 249, 244), shape=None, extra=_mp_walls(y0), **KW) + [rot.solid(gable_roof(a - 0.01, b + 0.01, y0 - 0.030, y1 + 0.030, H, H + m(2.3), 1.5, "x"), mat=season_snow(sheet_metal(MP_R, 0.026), snow, 0.5))]


def pisek_middle(rot, snow):
    """Moravský Písek, the long low part between the two towered ends (the same photographs)"""
    rot = Clip(rot)
    S = _mp_low(rot, snow, -0.05, 1.05, row(7, 0.0, 1.0)) + _mp_canopy(rot, 0.0, 1.0, 5) + [chimney(rot, x, 0.56, m(5.6), m(7.6), (206, 192, 168), 0.013) for x in (0.24, 0.78)]
    return S + [board(rot, 0.38, 0.62, 0.702, m(3.0), m(3.9)), track_board(rot, 0.38, 0.62, 0.194, m(3.3), m(4.2)), rot.solid(box(0.44, 0.49, 0.70, 0.703, 0, m(2.8)), (92, 66, 54))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Blansko
BK_B, BK_R, BK_Y, BK_P, BK_G = (168, 84, 66), (170, 44, 44), (240, 198, 84), (196, 180, 150), (84, 92, 100)
BK_Y0, BK_Y1 = 0.40, 0.74


def blansko_hall(rot, snow):
    """Blansko, the hall: red-brown brick, towards the platform a wide field of yellow panels in four parts over a glass front with sliding doors, towards the street a tall glass wall in a yellow frame, thin yellow walls standing out of the flat roof at both ends (photos Blansko, nádraží (3) and (4), 2018)"""
    y0, y1, H = BK_Y0 - 0.02, BK_Y1 + 0.02, m(7.6)
    f0, f1 = 0.22, 0.90                                                               # the yellow field on the platform side; seen from there the narrow windows are on the right

    def walls(ctx):
        out = brick_rows(BK_B)(ctx, flat(BK_B, 5)(ctx))
        x, z = ctx.x, ctx.z
        tr = st = out
        on = (x > f0) & (x < f1)
        k = np.mod((x - f0) / (f1 - f0) * 4, 1)
        i = np.floor((x - f0) / (f1 - f0) * 4)
        glass = on & (z < m(2.9)) & (z > np.where((i == 1) | (i == 2), 0.4, m(1.0)))
        tr = paint(tr, glass, BK_G)
        tr = paint(tr, glass & ((np.mod(k * 4, 1) < 0.16) | (np.abs(z - m(2.3)) < 0.35)), (206, 210, 212))
        tr = paint(tr, on & (z > m(2.9)) & (z < m(6.4)), BK_Y)
        tr = paint(tr, on & (z > m(2.9)) & (z < m(6.4)) & ((k < 0.055) | (k > 0.945)), (206, 160, 60))
        tr = paint(tr, on & (np.abs(z - m(3.0)) < 0.4), (206, 160, 60))
        for c in (0.055, 0.105, 0.155):
            for lo, hi in ((m(0.9), m(2.7)), (m(4.0), m(6.2))):
                tr = paint(tr, (np.abs(x - c) < 0.016) & (z > lo) & (z < hi), (60, 62, 68))
        fr = (np.abs(x - 0.5) < 0.31) & (z < m(6.4))
        gl = (np.abs(x - 0.5) < 0.275) & (z < m(5.8))
        st = paint(st, fr, BK_Y)
        st = paint(st, gl, (70, 82, 96))
        st = paint(st, gl & ((np.mod(x - 0.225, 0.055) < 0.007) | (np.mod(z, m(1.45)) < 0.5)), (44, 48, 54))
        s = side_of(ctx)
        return np.where((s & (ctx.n[:, 1] > 0))[:, None], st, np.where(s[:, None], tr, out))
    S = [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=walls), rot.solid(box(0.0, 1.0, y0 - 0.008, y1 + 0.008, H, H + m(0.3)), (66, 66, 70), snow=True), rot.solid(box(0.02, 0.98, y0 + 0.012, y1 - 0.012, H + m(0.3), H + m(0.3) + 0.4), (128, 126, 124), snow=True)]
    S += [rot.solid(box(x, x + 0.022, y0 + 0.10, y1 + 0.004, H - 1, H + m(1.6)), (244, 206, 96), snow=True) for x in (0.0, 0.978)]
    return S + [track_board(rot, 0.42, 0.58, y0 - 0.002, m(3.2), m(4.1))] + apron(rot, 0.5, 0.5, STREET, (168, 164, 156))


def _bk_wing(rot, snow, a, b, up, xs):
    y0, y1, H = BK_Y0, BK_Y1, m(6.8)

    def walls(ctx):
        out = np.where((ctx.z > m(3.3))[:, None], flat(up, 5)(ctx), brick_rows(BK_B)(ctx, flat(BK_B, 5)(ctx)))
        return windows(xs, 0.056, m(4.3), m(5.9), (248, 248, 246), ys=(0.57,))(ctx, windows(xs, 0.056, m(1.1), m(2.6), (248, 248, 246))(ctx, out))
    return [rot.solid(box(a, b, y0, y1, 0, H), mat=walls), gutter(rot, a - 0.006, b + 0.006, y0 - 0.008, y1 + 0.008, H, m(0.3), (150, 152, 156)), flat_roof(rot, a - 0.006, b + 0.006, y0 - 0.008, y1 + 0.008, H + m(0.3) - 0.4, (130, 128, 126))]


def blansko_wing(rot, snow):
    """Blansko, the wing painted dark red above a brick ground floor, towards the street the low restaurant in the same red with yellow letters (photos Blansko, nádraží (3) and (4), 2018)"""
    b = 0.92
    S = _bk_wing(rot, snow, 0.0, b, BK_R, row(5, 0.0, b))

    def pub(ctx):
        out = flat((150, 42, 42), 5)(ctx)
        s = ctx.n[:, 1] > 0.7
        out = paint(out, s & (np.abs(ctx.z - m(3.2)) < m(0.36)) & (np.abs(ctx.x - 0.50) < 0.22) & (np.mod(ctx.x, 0.034) < 0.022), (244, 200, 66))
        return np.where(s[:, None], windows((0.26, 0.74), 0.080, m(0.9), m(2.4), (248, 248, 246))(ctx, out), out)
    S += [rot.solid(box(0.14, 0.88, BK_Y1 - 0.01, 0.90, 0, m(3.9)), mat=pub), rot.solid(box(0.13, 0.89, BK_Y1, 0.91, m(3.9), m(4.2)), (112, 34, 36), snow=True), rot.solid(box(0.48, 0.53, 0.90, 0.904, 0, m(2.3)), (216, 220, 220))]
    return S + apron(rot, 0.5, 0.5, STREET, (168, 164, 156))


def blansko_end(rot, snow):
    """Blansko, the beige wing over a brick ground floor, towards the platform the despatcher's glazed bay in white frames under a red roof (photo Blansko (DSC00274), 2018)"""
    a = 0.06
    S = _bk_wing(rot, snow, a, 1.0, BK_P, row(5, a, 1.0))

    def bay(ctx):
        u = np.where(side_of(ctx), ctx.x - 0.14, ctx.y - 0.30)
        out = paint(np.tile(np.array((116, 134, 146), float), (ctx.z.size, 1)), (np.mod(u, 0.046) < 0.008) | (np.abs(ctx.z - m(2.0)) < 0.4) | (ctx.z > m(2.9)), (246, 246, 244))
        return np.where((ctx.z < m(0.9))[:, None], brick_rows(BK_B)(ctx, flat(BK_B, 5)(ctx)), out)
    S += [rot.solid(box(0.14, 0.38, 0.31, BK_Y0 + 0.01, 0, m(3.0)), mat=bay), rot.solid(box(0.125, 0.395, 0.295, BK_Y0 + 0.01, m(3.0), m(3.35)), (164, 48, 48), snow=True)]
    S += [rot.solid(box(x - 0.03, x + 0.03, 0.375, 0.395, 0, m(0.55)), (206, 74, 110)) for x in (0.50, 0.72)]
    return S + apron(rot, 0.5, 0.5, STREET, (168, 164, 156))


# ----------------------------------------------------------------- Rájec-Jestřebí
RJ_W, RJ_K, RJ_R = (246, 246, 242), (62, 48, 44), (92, 92, 92)


def rajec_side(rot, snow):
    """Rájec-Jestřebí, one half of the house: two white storeys under a big dark grey roof with a clipped gable end, the gable white with a few black timbers and one window, a lean-to roof on heavy dark brown timber posts with braces round the ground floor; the other half is its mirror image (photos Rájec-Jestřebí, stacidomo, 3, 2021; Rájec-Jestřebí, vlaková zastávka;
    the street side is taken to be the same)"""
    rot = Clip(rot)
    a, y0, y1, H, hz = 0.16, 0.36, 0.76, m(6.3), m(3.3)
    R = tiles(RJ_R, dark=0.84, speck=0.05)
    up, dn, wide = (0.24, 0.37, 0.71, 0.84, 0.955), (0.24, 0.40, 0.56, 0.72, 0.90), 0.535

    def walls(ctx):
        out = flat(RJ_W, 4)(ctx)
        out = windows(up, 0.042, m(3.9), m(5.5), RJ_K, ys=(0.50,))(ctx, windows(dn, 0.050, m(0.9), m(2.4), RJ_K, ys=(0.48, 0.64))(ctx, out))
        s, u = on_wall(ctx)
        w = s & (np.abs(u - wide) < 0.066) & (ctx.z > m(3.8)) & (ctx.z < m(5.6))
        out = paint(out, w, RJ_K)
        return paint(out, w & (np.abs(u - wide) < 0.058) & (np.abs(np.mod(u - wide + 0.0195, 0.039) - 0.0195) < 0.0155) & (ctx.z > m(4.0)) & (ctx.z < m(5.4)), PANE)

    def gable(ctx):                                                                    # in the turned frame: the gable's width runs along x
        out = flat(RJ_W, 4)(ctx)
        z, u = ctx.z - H, ctx.x - (y0 + y1) / 2
        out = paint(out, (np.abs(z - m(0.35)) < 0.5) | (np.abs(z - m(1.5)) < 0.45) | ((np.abs(np.abs(u) - 0.092) < 0.006) & (z > m(0.35))), RJ_K)
        w = (np.abs(u) < 0.028) & (z > m(0.8)) & (z < m(2.4))
        return paint(paint(out, w, (120, 76, 52)), w & (np.abs(u) < 0.020) & (np.abs(u) > 0.003) & (z > m(1.0)) & (z < m(2.2)), PANE)
    S = [rot.solid(box(a, 1.05, y0, y1, 0, H), mat=walls)]
    S += clipped_roof(_Turned(rot), snow, y0, y1, a, 1.6, H, m(4.6), gable, R, over=0.036, at=0.66, depth=0.13, t=1.6)
    for y in (y0 + 0.055, y1 - 0.055):                                                 # the three-cornered dormer
        S.append(rot.solid(gable_prism(0.555, 0.625, min(y, 0.56), max(y, 0.56), H + m(1.2), H + m(2.0), "y"), mat=lambda ctx: paint(R(ctx), side_of(ctx), (126, 70, 58))))
    d = 0.125

    def lean(p):
        q = np.maximum(np.maximum(a * TW - p[0], (y0 * TW - p[1])), p[1] - y1 * TW)                 # distance outward from the walls
        z = p[2] / ZW - hz - m(0.35) + np.clip(q / TW / d, 0, 1) * m(0.75)
        return np.maximum(np.maximum(q - d * TW, -q - 0.5), np.maximum(z - 0.4, -z - 0.8) * ZW * 0.8)
    S += [rot.solid(lean, mat=season_snow(sheet_metal((78, 70, 68), 0.024), snow, 0.3))]
    ze = hz - m(0.45)
    for y, s in ((y0 - d + 0.018, 1), (y1 + d - 0.018, -1)):
        S.append(rot.solid(box(a - d + 0.01, 1.0, y - 0.008, y + 0.008, ze - m(0.35), ze), RJ_K))
        for x in (a - d + 0.020, 0.30, 0.54, 0.78, 1.0):
            S.append(rot.solid(box(x - 0.011, x + 0.011, y - 0.011, y + 0.011, 0, ze), RJ_K))
            S += [rot.solid(lambda p, x=x, y=y, k=k: np.maximum(np.abs(p[1] - y * TW) - 0.6, np.maximum(np.abs((p[0] - x * TW) * k - (p[2] / ZW - ze + m(1.3)) * ZW) * 0.7 - 0.6, np.maximum(ze - m(1.3) - p[2] / ZW, p[2] / ZW - ze) * ZW)), RJ_K) for k in (-1, 1)]
    S += [rot.solid(box(a - d + 0.009, a - d + 0.031, y - 0.011, y + 0.011, 0, ze), RJ_K) for y in (0.48, 0.66)] + [rot.solid(box(a - d + 0.012, a - d + 0.028, y0 - d + 0.01, y1 + d - 0.01, ze - m(0.35), ze), RJ_K)]
    S += [chimney(rot, x, 0.60, H + m(3.4), H + m(5.4), (150, 96, 78), 0.011) for x in (0.42,)]
    return S + [track_board(rot, 0.60, 0.80, y0 - d + 0.006, ze - m(0.95), ze - m(0.05)), end_board(rot, a - 0.007, 0.57, 0.74, m(4.6), m(5.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Sokolnice-Telnice
SO_W, SO_G, SO_R, SO_T, SO_D = (248, 243, 230), (172, 188, 200), (92, 96, 102), (208, 172, 122), (212, 190, 150)


def _so_walls(a, b, y0, y1, bands=()):
    """light grey-blue corners, bands and foot on cream-white"""
    q = strips(a, b, y0, y1, SO_G, 0.012, bands)

    def f(ctx, out):
        return paint(q(ctx, out), (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(0.7)), (150, 156, 162))
    return f


SO_KW = dict(trim=SO_G, glass=(150, 138, 116), frame=0.009, noise=4, shape=None)


def _so_gable(rot, snow, xa, xb, y0, y1, H, rise, over=0.040):
    """a gable with light timber under its eaves and two narrow slots"""
    R = sheet_metal(SO_R, 0.024)
    xc, hw = (xa + xb) / 2, (xb - xa) / 2

    def tri(ctx):
        out = attic(flat(SO_W, 4), xc, H + rise * 0.08, 0.008, m(0.8), 2, "x", SO_G, 0.026)(ctx)
        d = rise * (1 - np.abs(ctx.x - xc) / hw) - (ctx.z - H)
        return paint(out, side_of(ctx) & (d < m(0.40)), SO_G)
    S = cross_gable(rot, snow, xa, xb, y0, y1, H, rise, tri, R, over)
    for y in (y0 - over - 0.006, y1 + over):
        S.append(rot.solid(gable_roof(xa - over, xb + over, y, y + 0.006, H - rise * over / hw - 0.8, H + rise + 0.7, 1.7, "y"), SO_T))
    return S


def _so_low(rot, snow, a, b, xs):
    y0, y1, H = 0.40, 0.74, m(4.2)
    return block(rot, snow, a, b, y0, y1, H, SO_W, None, floors=((m(1.2), m(3.0)),), xs=xs, w=0.038, nside=0, extra=_so_walls(-9, 9, -9, 9), **SO_KW) + [rot.solid(gable_roof(a - 0.01, b + 0.01, y0 - 0.034, y1 + 0.034, H, H + m(2.5), 1.5, "x"), mat=season_snow(sheet_metal(SO_R, 0.024), snow, 0.5))]


def sokolnice_middle(rot, snow):
    """Sokolnice-Telnice, the middle: two storeys with a narrow gabled bay at each corner under a dark grey hipped roof, cream-white with light grey-blue frames, bands and corners, beige windows and doors; its low wings go on from both sides (shape after Sokolnice-Telnice nádraží and nádraží 2, 2013; the colours of the repair
    of 2022-23 after the designers' picture named in the list; the street side is taken to be the same)"""
    rot = Clip(rot)
    a, b, y0, y1, H = 0.06, 0.94, 0.38, 0.76, m(7.4)
    bands = ((m(4.0), 0.55),)
    S = block(rot, snow, a, b, y0, y1, H, SO_W, None, floors=((m(1.2), m(3.0)), (m(4.8), m(6.2))), xs=row(5, 0.24, 0.76), w=0.038, nside=2, extra=_so_walls(a, b, y0, y1, bands), doors=((0.448, 0.042, m(2.9)), (0.552, 0.042, m(2.9))), door=SO_D, **SO_KW)
    S += [rot.solid(hip_prism(a - 0.036, b + 0.036, y0 - 0.036, y1 + 0.036, H, H + m(3.0), 0.44), mat=season_snow(sheet_metal(SO_R, 0.024), snow, 0.5))]
    for xa, xb in ((a - 0.004, 0.225), (0.775, b + 0.004)):
        S += block(rot, snow, xa, xb, y0 - 0.026, y1 + 0.026, H + m(0.5), SO_W, None, floors=((m(1.2), m(3.0)), (m(4.8), m(6.2))), n=1, w=0.040, nside=0, extra=_so_walls(xa, xb, y0 - 0.026, y1 + 0.026, bands), **SO_KW) + _so_gable(rot, snow, xa, xb, y0 - 0.026, y1 + 0.026, H + m(0.5), m(1.9), 0.034)
    S += [chimney(rot, x, 0.57, H + m(2.2), H + m(4.2), (196, 186, 166), 0.016) for x in (0.38, 0.62)]
    return S + [track_board(rot, 0.38, 0.62, y0 - 0.002, m(3.5), m(4.4)), board(rot, 0.38, 0.62, y1 + 0.002, m(3.5), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sokolnice_side(rot, snow):
    """Sokolnice-Telnice, a low wing that ends in a gabled cross house (the same photographs)"""
    rot = Clip(rot)
    xa, xb, y0, y1, H = 0.10, 0.44, 0.35, 0.80, m(4.3)
    S = _so_low(rot, snow, xb, 1.02, row(5, xb, 1.0))
    S += block(rot, snow, xa, xb, y0, y1, H, SO_W, None, floors=((m(1.2), m(3.0)),), n=2, w=0.044, nside=3, extra=_so_walls(xa, xb, y0, y1), **SO_KW) + _so_gable(rot, snow, xa, xb, y0, y1, H, m(2.7), 0.046)
    return S + [chimney(rot, x, y, H + m(1.6), H + m(3.6), (196, 186, 166), 0.014) for x, y in ((0.32, 0.60), (0.74, 0.60))] + [end_board(rot, xa - 0.007, 0.46, 0.68, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sokolnice_half(rot, snow):
    """Sokolnice-Telnice, the left half of the whole house on one tile: the gabled cross house, the low wing and half of the two-storey middle with its corner bay; the right half is its mirror image (for places with two tiles; the same photographs)"""
    rot = Clip(rot)
    y0, y1, H, bands = 0.38, 0.76, m(7.4), ((m(4.0), 0.55),)
    fl = ((m(1.2), m(3.0)), (m(4.8), m(6.2)))
    a = 0.58
    S = block(rot, snow, a, 1.42, y0, y1, H, SO_W, None, floors=fl, xs=(0.80, 0.94), w=0.040, nside=2, extra=_so_walls(a, 9, y0, y1, bands), doors=((0.94, 0.042, m(2.9)),), door=SO_D, **SO_KW)
    S += [rot.solid(hip_prism(a - 0.036, 1.456, y0 - 0.036, y1 + 0.036, H, H + m(2.8), 0.42), mat=season_snow(sheet_metal(SO_R, 0.024), snow, 0.5))]
    S += block(rot, snow, a - 0.004, 0.725, y0 - 0.026, y1 + 0.026, H + m(0.5), SO_W, None, floors=fl, n=1, w=0.040, nside=0, extra=_so_walls(a - 0.004, 0.725, y0 - 0.026, y1 + 0.026, bands), **SO_KW) + _so_gable(rot, snow, a - 0.004, 0.725, y0 - 0.026, y1 + 0.026, H + m(0.5), m(1.9), 0.034)
    xa, xb, HL = 0.05, 0.31, m(4.3)
    S += _so_low(rot, snow, xb, a, (0.38, 0.455, 0.53))
    S += block(rot, snow, xa, xb, 0.35, 0.80, HL, SO_W, None, floors=((m(1.2), m(3.0)),), n=2, w=0.040, nside=3, extra=_so_walls(xa, xb, 0.35, 0.80), **SO_KW) + _so_gable(rot, snow, xa, xb, 0.35, 0.80, HL, m(2.4), 0.040)
    S += [chimney(rot, 0.86, 0.57, H + m(2.0), H + m(4.0), (196, 186, 166), 0.016), chimney(rot, 0.45, 0.60, HL + m(1.6), HL + m(3.4), (196, 186, 166), 0.013)]
    return S + [track_board(rot, 0.86, 1.0, y0 - 0.002, m(3.5), m(4.4)), board(rot, 0.86, 1.0, y1 + 0.002, m(3.5), m(4.4)), end_board(rot, xa - 0.007, 0.46, 0.68, m(3.2), m(4.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Petrov u Strážnice
PE_W, PE_G, PE_B, PE_T, PE_L = (242, 238, 222), (146, 148, 150), (72, 146, 206), (150, 166, 182), (134, 138, 140)


def _pe_frame(rot, a, b, posts):
    """the light blue steel frame that carries the thin canopy"""
    y0, z = 0.17, m(3.9)

    def top(ctx):
        return np.where((ctx.n[:, 2] > 0.6)[:, None], flat((150, 156, 160), 6)(ctx) - 14 * (np.mod(ctx.x, 0.030) < 0.010)[:, None], np.array(PE_B, float))
    S = [rot.solid(box(a, b, y0 + 0.02, 0.40, z - 0.8, z), mat=top, snow=True), rot.solid(box(a, b, y0 + 0.012, y0 + 0.024, z - 1.4, z + 0.5), PE_B)]
    for x in posts:
        S += [rot.solid(box(x - 0.010, x + 0.010, y0 - 0.010, y0 + 0.010, 0, z + m(0.75)), PE_B), rot.solid(box(x - 0.008, x + 0.008, y0, 0.36, z + m(0.40), z + m(0.75)), PE_B)]
    return S


def petrov_round(rot, snow):
    """Petrov u Strážnice, the round glass waiting room: white above, a dark grey band, a ring of tall windows in white frames, a grey foot, before it the light blue steel frame with the thin canopy and the name board (photos Petrov u Strážnice, Staniční budova (říjen 2023); Petrov u Strážnice; Petrov u Strážnice, železniční zastávka (2);
    the street side is taken to be plain)"""
    xc, yc, r, H = 0.56, 0.58, 0.30, m(4.7)

    def wall(ctx):
        z = ctx.z
        t = np.arctan2(ctx.y - yc, ctx.x - xc)
        out = flat(PE_W, 6)(ctx)
        out = paint(out, z < m(3.5), PE_G)
        ring = (z > m(0.95)) & (z < m(3.0)) & ((ctx.y < yc + 0.12))
        k = np.mod(t, 0.24) / 0.24
        out = paint(out, ring, (250, 250, 248))
        out = paint(out, ring & (k > 0.20) & (z > m(1.05)) & (np.abs(z - m(2.35)) > 0.45) & (z < m(2.9)), (70, 80, 90))
        return paint(out, (z < m(0.95)), (172, 174, 174))
    S = [rot.solid(lambda p: sd_cyl_z(p, xc, yc, r, 0, H), mat=wall), rot.solid(lambda p: sd_cyl_z(p, xc, yc, r + 0.006, H, H + m(0.18)), (84, 82, 80), snow=True), rot.solid(lambda p: sd_cyl_z(p, xc, yc, r - 0.014, H + m(0.18), H + m(0.18) + 0.4), (142, 138, 130), snow=True)]

    def straight(ctx):
        out = paint(flat(PE_W, 6)(ctx), ctx.z < m(0.7), PE_T)
        s = ctx.n[:, 1] < -0.7
        return paint(out, s & (np.abs(ctx.x - 0.10) < 0.036) & (ctx.z < m(2.2)), (250, 250, 248))
    S += [rot.solid(box(0.0, xc, 0.40, 0.76, 0, m(4.0)), mat=straight), rot.solid(box(0.0, xc - 0.1, 0.392, 0.768, m(4.0), m(4.0) + 0.6), (132, 128, 122), snow=True)]
    S += [rot.solid(box(0.30, 0.37, yc - r - 0.01 + 0.055, yc - r + 0.12, 0, m(2.9)), (250, 250, 248)), rot.solid(box(0.31, 0.36, yc - r + 0.040, yc - r + 0.12, 0.6, m(2.6)), (74, 84, 94))]

    def name(ctx):
        out = np.tile(np.array((44, 124, 196), float), (ctx.z.size, 1))
        return paint(out, (np.abs(ctx.z - m(4.35)) < 0.85) & (np.abs(ctx.x - 0.62) < 0.10) & (np.mod(ctx.x, 0.030) < 0.020), (250, 250, 250))
    return S + _pe_frame(rot, 0.0, 0.92, (0.30, 0.91)) + [rot.solid(box(0.50, 0.76, 0.150, 0.158, m(3.75), m(4.95)), mat=name)] + apron(rot, 0.5, 0.5, (170, 164, 150), (182, 170, 148))


def petrov_canopy(rot, snow):
    """Petrov u Strážnice, the flat part open to the platform, its walls and piers of grey-blue tiles, the canopy on the light blue frame going on; at the end the small flat white dwelling on a brick foot with its tall brick chimney (photos Petrov u Strážnice, Staniční budova (říjen 2023); Petrov u Strážnice, železniční zastávka (1))"""
    H = m(4.0)

    def tile_(ctx):
        out = flat(PE_T, 5)(ctx)
        return np.where((np.mod(ctx.z, 1.3) < 0.36)[:, None], out - 16, out)

    def back(ctx):
        out = paint(flat(PE_W, 6)(ctx), ctx.z < m(0.7), PE_T)
        s = ctx.n[:, 1] < -0.7
        out = paint(out, s & (np.abs(ctx.x - 0.90) < 0.052) & (ctx.z < m(2.9)), (84, 124, 142))
        return paint(out, s & (np.abs(ctx.x - 0.90) < 0.046) & (ctx.z > m(2.2)) & (ctx.z < m(2.8)) & (np.mod(ctx.x, 0.018) < 0.010), (44, 48, 54))
    S = [rot.solid(box(0.36, 1.0, 0.46, 0.76, 0, H), mat=back), rot.solid(box(0.35, 1.0, 0.392, 0.768, H, H + 0.6), (132, 128, 122), snow=True)]
    S += [rot.solid(box(x0, x1, 0.38, 0.50, 0, H - 0.2), mat=tile_) for x0, x1 in ((0.36, 0.46), (0.53, 0.63), (0.70, 0.80))]
    a, b, y0, y1, HD = 0.05, 0.32, 0.46, 0.80, m(3.7)

    def flatlet(ctx):
        out = windows(row(2, a, b), 0.070, m(1.7), m(2.9), (250, 250, 248), ys=(0.63,))(ctx, flat((248, 244, 230), 5)(ctx))
        return np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(1.0)))[:, None], brick_rows((168, 104, 78))(ctx, flat((168, 104, 78), 6)(ctx)), out)
    S += [rot.solid(box(a, b, y0, y1, 0, HD), mat=flatlet), rot.solid(box(a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, HD, HD + m(0.25)), (92, 78, 72), snow=True), flat_roof(rot, a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, HD + m(0.25) - 0.3, (142, 138, 130))]
    S += [rot.solid(box(a - 0.03, a + 0.010, 0.60, 0.66, 0, m(6.0)), mat=lambda ctx: np.where((ctx.z > m(5.5))[:, None], np.array((206, 198, 184), float), brick_rows((176, 104, 74))(ctx, flat((176, 104, 74), 6)(ctx))), snow=True)]
    return S + _pe_frame(rot, 0.34, 1.0, (0.35, 0.66, 0.985)) + apron(rot, 0.5, 0.5, (170, 164, 150), (182, 170, 148))


MODELS = {"jmk_hodonin_left": hodonin_pavilion, "jmk_hodonin_middle": hodonin_middle, "jmk_hodonin_right": flipped(hodonin_pavilion),
          "jmk_bilovice_house": bilovice_house, "jmk_bilovice_veranda": bilovice_veranda,
          "jmk_straznice_house": straznice_house, "jmk_straznice_wing": straznice_wing,
          "jmk_adamov_house": adamov_house, "jmk_adamov_house_bridge": adamov_bridge, "jmk_adamov_second": adamov_second,
          "jmk_veseli_end": veseli_end, "jmk_veseli_middle": veseli_middle, "jmk_veseli_tower": veseli_tower,
          "jmk_pisek_left": pisek_side, "jmk_pisek_middle": pisek_middle, "jmk_pisek_right": flipped(pisek_side),
          "jmk_blansko_end": blansko_end, "jmk_blansko_hall": blansko_hall, "jmk_blansko_wing": blansko_wing,
          "jmk_rajec_left": rajec_side, "jmk_rajec_right": flipped(rajec_side),
          "jmk_sokolnice_left": sokolnice_side, "jmk_sokolnice_middle": sokolnice_middle, "jmk_sokolnice_right": flipped(sokolnice_side),
          "jmk_sokolnice_half_left": sokolnice_half, "jmk_sokolnice_half_right": flipped(sokolnice_half), "jmk_petrov_round": petrov_round, "jmk_petrov_canopy": petrov_canopy}

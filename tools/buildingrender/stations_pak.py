"""Station buildings of the Pardubický kraj (group StationsPAK) as 1x1 station extensions, on
stationkit.py: x along the track, the street front at large y, the platforms at small y. Seen
from the street the small x is on the left, seen from the platforms on the right.

After the Wikimedia Commons photographs named per model (Brandýs also zdopravy.cz, July 2023),
looked at on 2026-12-22; the choice of stations and the facts are the Pardubický timetable
session's list of the same day. Long buildings are cut into pieces that join along x.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stationkit import (SIGN, apron, block, board, capsule, chimney, clock, letters, paint, rusticate, seen, track_roof)
from stations import box, gutter, row, windows
from stations_olk import arches, flat_roof
from village import Facade, flat, gable_prism, gable_roof, hip_prism, m, season_snow, sheet_metal, tiles

WHITE = (240, 238, 230)
PANE = (92, 108, 122)


def wall(ctx):
    return np.abs(ctx.n[:, 2]) < 0.5


def cone(rot, x, y, r, z0, z1, color, sides=8):
    """a pointed roof on a many-sided plan"""
    ang = np.arange(sides) * 2 * np.pi / sides + np.pi / sides

    def f(p):
        px, py, zz = p[0] - x * TW, p[1] - y * TW, p[2] / ZW
        d = np.max([px * np.cos(a) + py * np.sin(a) for a in ang], axis=0)
        return np.maximum((d - r * TW * np.clip((z1 - zz) / (z1 - z0), 0, 1)) * 0.7, np.maximum(z0 - zz, zz - z1) * ZW)
    return rot.solid(f, color, snow=True)


def prism(rot, x, y, r, z0, z1, mat=None, color=None, sides=8):
    """a many-sided tower"""
    ang = np.arange(sides) * 2 * np.pi / sides + np.pi / sides

    def f(p):
        px, py = p[0] - x * TW, p[1] - y * TW
        d = np.max([px * np.cos(a) + py * np.sin(a) for a in ang], axis=0) - r * TW
        return np.maximum(d, np.maximum(z0 * ZW - p[2], p[2] - z1 * ZW))
    return rot.solid(f, mat=mat) if mat is not None else rot.solid(f, color)


def track_board(rot, x0, x1, y, z0, z1):
    """the blue name board on the platform side"""
    return board(rot, x0, x1, y - 0.008, z0, z1)


# ----------------------------------------------------------------- Pardubice hl.n.
P_BRICK, P_BLACK, P_FRAME = (170, 86, 70), (46, 44, 46), (112, 50, 44)


def _bands(color, step=m(0.45), d=9):
    """ceramic strips with light joints"""
    def f(ctx):
        out = flat(color, 6)(ctx)
        return np.where((np.mod(ctx.z, step) < step * 0.22)[:, None], out + d, out)
    return f


def pardubice_wing(rot, snow):
    """Pardubice hl.n., a piece of the long two-storey wings: brick-red ceramic, wide windows with
    dark red frames on both floors, darker below, a flat roof (photo nádražní budova (001))"""
    y0, y1, H = 0.28, 0.70, m(8.2)
    ctw = _bands(P_BRICK)
    xs = row(5)

    def mat(ctx):
        out = ctw(ctx)
        out = np.where((ctx.z < m(3.6))[:, None], out * 0.72, out)
        for f in "SN":
            on = seen(ctx, f)
            for z0, z1 in ((m(1.2), m(2.8)), (m(4.9), m(6.7))):
                for c in xs:
                    w = on & (np.abs(ctx.x - c) < 0.068) & (ctx.z > z0) & (ctx.z < z1)
                    out = paint(out, w, P_FRAME)
                    out = paint(out, w & (np.abs(ctx.x - c) < 0.060) & (np.abs(np.abs(ctx.x - c) - 0.034) > 0.005), (150, 164, 176))
        return out
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=mat), gutter(rot, -0.1, 1.1, y0 - 0.006, y1 + 0.006, H, m(0.35), (132, 66, 54)),
            flat_roof(rot, -0.1, 1.1, y0, y1, H + m(0.35), (134, 130, 126))] + apron(rot, y0, y1, (160, 160, 160), (170, 170, 170))


def pardubice_hall(rot, snow):
    """Pardubice hl.n., the low hall of 1958: a wall of glossy black tiles with a row of small
    windows and the doors, the deep black canopy, a band of glass blocks, a brick-red parapet, the
    white letters PARDUBICE before it, at the left end the bare red block with the clock (photos
    nádražní budova (006), (009))"""
    y0, y1, H = 0.24, 0.72, m(9.0)
    brick, black = _bands(P_BRICK), _bands(P_BLACK, m(0.4), 14)

    def mat(ctx):
        out = brick(ctx)
        hall = ctx.x > 0.17
        low = hall & (ctx.z < m(4.2)) & wall(ctx)
        out = np.where(low[:, None], black(ctx), out)
        glass = hall & wall(ctx) & (ctx.z > m(5.6)) & (ctx.z < m(7.4))
        out = paint(out, glass, (172, 182, 178))
        out = paint(out, glass & ((np.mod(ctx.x, 0.055) < 0.008) | (np.abs(ctx.z - m(6.5)) < 0.4)), (128, 134, 134))
        slit = low & seen(ctx) & (ctx.z > m(2.3)) & (ctx.z < m(3.3)) & (ctx.x < 0.56) & (np.mod(ctx.x, 0.07) > 0.018)
        out = paint(out, slit, (186, 184, 172))
        door = low & seen(ctx) & (ctx.z < m(3.0)) & (ctx.x > 0.60) & (ctx.x < 0.92) & (np.mod(ctx.x, 0.08) > 0.012)
        out = paint(out, door, (112, 126, 134))
        back = low & seen(ctx, "N") & (ctx.z > m(1.0)) & (ctx.z < m(3.2)) & (np.mod(ctx.x, 0.11) > 0.03)
        out = paint(out, back, (74, 84, 94))
        # the clock: a spoked black ring of white drums on the bare wall
        s = seen(ctx) & (ctx.x < 0.17)
        dx, dz = (ctx.x - 0.075) * TW, (ctx.z - m(5.8)) * ZW
        d, ang = np.hypot(dx, dz), np.arctan2(dz, dx)
        ring = s & (d < 7.4) & (d > 4.6)
        out = paint(out, ring, (38, 38, 40))
        out = paint(out, ring & (np.abs(np.mod(ang + np.pi / 12, np.pi / 6) - np.pi / 12) < 0.13), (240, 240, 236))
        return paint(out, s & (d < 4.0) & ((np.abs(dx) < 0.55) & (dz > 0) | (np.abs(dz) < 0.55) & (dx > 0)), (240, 240, 236))
    S = [rot.solid(box(-0.05, 1.05, y0, y1, 0, H), mat=mat), gutter(rot, -0.05, 1.05, y0 - 0.006, y1 + 0.006, H, m(0.35), (140, 70, 58)),
         flat_roof(rot, -0.05, 1.05, y0, y1, H + m(0.35), (126, 122, 120)),
         rot.solid(box(0.17, 1.05, y1, y1 + 0.085, m(3.9), m(5.2)), mat=black, snow=True),
         letters(rot, 0.26, 0.90, y1 + 0.060, m(5.3), m(7.5), (240, 242, 244), pitch=0.0711, duty=0.70),
         board(rot, 0.60, 0.92, y1 + 0.086, m(4.1), m(4.8), P_BLACK, (226, 226, 222))]
    return S + apron(rot, y0, y1, (156, 156, 158), (170, 170, 170))


def pardubice_tower(rot, snow):
    """Pardubice hl.n., the former hotel: a slab across the track with six rows of wide windows and
    three strips of glass blocks on its long sides, bare towards the square, light panels in bands
    towards the platforms; the wing passes under it and at its foot stands the glazed black
    pavilion of the restaurant (photos nádražní budova (001), stanice (prosinec 2026))"""
    y0, y1, H = 0.28, 0.70, m(4.4)
    tx0, tx1, ty0, ty1, T = 0.31, 0.69, 0.17, 0.83, m(18.6)
    brick, black = _bands(P_BRICK, m(0.62), 7), _bands(P_BLACK, m(0.4), 14)
    fl = [(m(5.0 + 2.25 * k), m(6.25 + 2.25 * k)) for k in range(6)]
    ys = [ty1 - 0.045 - 0.066 * k for k in range(2)] + [ty1 - 0.33 - 0.054 * k for k in range(6)]

    def mat(ctx):
        out = brick(ctx)
        for f in "EW":
            on = seen(ctx, f)
            for a, b in fl:
                for c in ys:
                    w = on & (np.abs(ctx.y - c) < 0.021) & (ctx.z > a) & (ctx.z < b)
                    out = paint(out, w, (176, 186, 194))
                    out = paint(out, w & (np.abs(ctx.y - c) < 0.004), P_FRAME)
            strip = on & (ctx.y < ty1 - 0.155) & (ctx.y > ty1 - 0.285) & (ctx.z > m(5.0)) & (ctx.z < m(17.6))
            out = paint(out, strip & (np.mod(ty1 - 0.155 - ctx.y, 0.0433) < 0.027), (178, 190, 188))
        n = seen(ctx, "N")
        for a, b in fl:
            out = paint(out, n & (ctx.z > a) & (ctx.z < b) & (np.abs(ctx.x - 0.5) < 0.16), (214, 206, 196))
        s = seen(ctx, "S")
        return np.where((s & (np.mod(ctx.x, 0.03) < 0.006))[:, None], out - 12, out)

    def low(ctx):
        out = brick(ctx) * 0.80
        w = (seen(ctx) | seen(ctx, "N")) & (ctx.z > m(1.2)) & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.18) > 0.05)
        return paint(out, w, (144, 156, 168))

    def pavilion(ctx):
        out = black(ctx)
        g = wall(ctx) & (ctx.z > m(0.5)) & (ctx.z < m(2.9))
        out = paint(out, g, (126, 150, 156))
        return paint(out, g & ((np.mod(ctx.x, 0.05) < 0.007) & (np.abs(ctx.n[:, 1]) > 0.7)), P_BLACK)
    S = [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=low), flat_roof(rot, -0.1, 1.1, y0, y1, H, (134, 130, 126)),
         rot.solid(box(tx0, tx1, ty0, ty1, 0, T), mat=mat), flat_roof(rot, tx0, tx1, ty0, ty1, T, (128, 124, 120)),
         gutter(rot, tx0 - 0.004, tx1 + 0.004, ty0 - 0.004, ty1 + 0.004, T - m(0.3), m(0.3), (150, 74, 60)),
         rot.solid(box(0.10, 0.90, y1, 0.90, 0, m(3.4)), mat=pavilion), flat_roof(rot, 0.10, 0.90, y1, 0.90, m(3.4), (92, 90, 90))]
    for x, y in ((0.36, 0.24), (0.60, 0.30), (0.62, 0.72)):
        S.append(capsule(rot, (x, y, T), (x, y, T + m(1.8)), 0.45, (196, 198, 200)))
    return S + apron(rot, y0, y1, (160, 160, 160), (170, 170, 170))


# ----------------------------------------------------------------- Česká Třebová
C_ORANGE, C_CREAM, C_ROOF = (208, 100, 64), (238, 212, 146), (84, 74, 70)
C_BROWN = (138, 104, 88)


def trebova_hall(rot, snow):
    """Česká Třebová, the hall of 1921-24: terracotta-orange, a large dark hipped roof, the
    triangular gable with the white winged wheel and the clock over four tall windows, a stair
    turret with a pointed brown roof on either side of the entrance (photos nádraží, čelní pohled;
    fontána Koule a nádraží)"""
    y0, y1, H = 0.22, 0.66, m(8.2)
    tall = [0.385, 0.462, 0.538, 0.615]

    def extra(ctx, out):
        for f in "SN":
            on = seen(ctx, f)
            for c in tall:
                w = on & (np.abs(ctx.x - c) < 0.028) & (ctx.z > m(3.9)) & (ctx.z < m(7.0))
                out = paint(out, w, (86, 78, 72))
                out = paint(out, w & ((np.abs(ctx.x - c) < 0.004) | (np.abs(ctx.z - m(5.5)) < 0.4)), (214, 176, 120))
            out = paint(out, on & (np.abs(ctx.x - 0.5) < 0.10) & (ctx.z < m(3.0)), (62, 56, 56))
        return out
    S = block(rot, snow, 0.03, 0.97, y0, y1, H, C_ORANGE, tiles(C_ROOF, dark=0.86), trim=C_CREAM, glass=(86, 80, 76),
              floors=((m(1.3), m(2.9)), (m(4.4), m(6.2))), xs=(0.075, 0.925), w=0.042, socle=(172, 82, 56), socle_z=m(0.7),
              shape="hip", rise=m(5.0), ridge=0.44, extra=extra)
    gx0, gx1, gy = 0.355, 0.645, y1 + 0.02

    def gable(ctx):
        out = flat(C_ORANGE, 5)(ctx)
        f = seen(ctx)
        out = paint(out, f & (ctx.z > H - m(0.2)) & (ctx.z < H + m(0.9)) & (np.mod(ctx.x - 0.40, 0.026) < 0.014) & (np.abs(ctx.x - 0.5) > 0.045)
                    & (np.abs(ctx.x - 0.5) < 0.11), (244, 240, 230))
        wing = f & (np.abs(ctx.z - (H + m(2.5))) < 0.9 + 14 * np.abs(ctx.x - 0.5)) & (np.abs(ctx.x - 0.5) < 0.045)
        out = paint(out, wing, (246, 246, 242))
        return clock(ctx, out, 0.5, H + m(1.0), 3.9)
    rise = m(4.2)
    S.append(rot.solid(box(gx0, gx1, y1 - 0.05, gy, 0, H + m(0.1)), mat=lambda ctx: extra(ctx, flat(C_ORANGE, 5)(ctx))))
    S.append(rot.solid(gable_prism(gx0, gx1, y1 - 0.20, gy, H, H + rise - 0.8, "y"), mat=gable))
    S.append(rot.solid(gable_roof(gx0 - 0.02, gx1 + 0.02, y1 - 0.22, gy + 0.012, H - m(0.55), H + rise + 0.8, 1.5, "y"), (188, 78, 52)))
    S.append(board(rot, 0.40, 0.60, gy + 0.001, H - m(1.1), H - m(0.25)))

    def turret(ctx):
        out = flat(C_ORANGE, 5)(ctx)
        out = paint(out, (ctx.z > m(5.6)) & (ctx.z < m(6.1)) | (ctx.z > m(8.0)), (222, 128, 84))
        ang = np.mod(np.arctan2(ctx.n[:, 1], ctx.n[:, 0]), np.pi / 2)
        w = (np.minimum(np.abs(ang), np.abs(ang - np.pi / 2)) < 0.2) | (np.abs(ang - np.pi / 4) < 0.2)
        return paint(out, w & wall(ctx) & ((np.abs(ctx.z - m(7.0)) < m(0.6)) | (np.abs(ctx.z - m(4.0)) < m(0.8))) & (ctx.n1 > 0.15), (108, 82, 74))
    for x in (0.225, 0.775):
        S.append(prism(rot, x, y1 + 0.005, 0.082, 0, m(8.7), mat=turret))
        S.append(cone(rot, x, y1 + 0.005, 0.102, m(8.7), m(12.4), C_BROWN))
        S.append(capsule(rot, (x, y1 + 0.005, m(12.0)), (x, y1 + 0.005, m(13.2)), 0.5, (70, 60, 56)))
    S.append(rot.solid(box(0.36, 0.64, gy, gy + 0.15, m(3.3), m(3.6)), (112, 150, 176), glass=0.35))
    for x in (0.39, 0.61):
        S.append(rot.solid(box(x - 0.006, x + 0.006, gy + 0.125, gy + 0.137, 0, m(3.3)), (128, 132, 136)))
    return S + track_roof(rot, -0.02, 1.02, y0, m(4.6), sheet=(118, 112, 108), post=(70, 70, 74), n=4) + apron(rot, y0, y1, (176, 170, 164), (146, 142, 136))


def trebova_wing(rot, snow):
    """Česká Třebová, a wing: an orange ground floor with tall windows, cream-yellow bands between
    the two upper rows, a small raised gable window in the dark roof, the lighter roof of platform 1
    along the tracks (photos Česká Třebová - 6; nádraží.jpg)"""
    y0, y1, H = 0.24, 0.66, m(10.0)
    xs = row(6)
    S = block(rot, snow, -0.1, 1.1, y0, y1, H, C_ORANGE, tiles(C_ROOF, dark=0.86), trim=(196, 92, 60), glass=(88, 92, 98),
              floors=((m(1.2), m(3.4)), (m(5.1), m(6.7)), (m(7.9), m(9.2))), xs=xs, w=0.056, socle=(150, 76, 56), socle_z=m(0.7),
              bands=((m(5.0), m(6.8), C_CREAM), (m(7.8), m(9.3), C_CREAM)), rise=m(3.6), over=0.02)
    dx0, dx1 = 0.40, 0.60
    S += block(rot, snow, dx0, dx1, y1 - 0.10, y1 + 0.006, H + m(1.9), C_ORANGE, tiles(C_ROOF, dark=0.86), trim=C_CREAM,
               floors=((m(10.3), m(11.4)),), xs=(0.46, 0.54), w=0.040, shape="y", rise=m(1.6), nside=0, back=False, over=0.012)
    return S + track_roof(rot, -0.05, 1.05, y0, m(4.6), sheet=(118, 112, 108), post=(70, 70, 74), n=4) + apron(rot, y0, y1, (150, 160, 120), (146, 142, 136))


def trebova_pavilion(rot, snow):
    """Česká Třebová, an end pavilion: higher than the wing, a tall orange ground floor and two
    upper floors with cream bands under a dark hipped roof with chimneys (photo Česká Třebová - 6)"""
    x0, x1, y0, y1, H = 0.12, 0.90, 0.16, 0.80, m(12.0)
    S = block(rot, snow, x0, x1, y0, y1, H, C_ORANGE, tiles(C_ROOF, dark=0.86), trim=(196, 92, 60), glass=(88, 92, 98),
              floors=((m(1.4), m(3.6)), (m(5.9), m(7.7)), (m(9.3), m(10.9))), n=5, nside=5, w=0.052, socle=(150, 76, 56), socle_z=m(0.8),
              bands=((m(4.6), m(5.6), C_CREAM), (m(7.9), m(9.1), C_CREAM), (m(11.2), m(12.0), C_CREAM)), shape="hip", rise=m(4.6), ridge=0.30)
    S += [chimney(rot, 0.38, 0.48, H + m(2), H + m(5.6), (96, 90, 88)), chimney(rot, 0.64, 0.48, H + m(2), H + m(5.6), (96, 90, 88))]
    return S + apron(rot, y0, y1, (150, 160, 120), (146, 142, 136))


# ----------------------------------------------------------------- Choceň
H_CREAM, H_TRIM, H_ROOF = (238, 226, 188), (250, 246, 230), (92, 86, 84)
H_POST = (116, 66, 58)


def chocen_veranda(rot, x0, x1, y0):
    return track_roof(rot, x0, x1, y0, m(4.7), depth=0.12, sheet=(196, 196, 190), post=H_POST, n=5, drop=1.6)


def chocen_block(rot, snow):
    """Choceň, a big block of 1875: three storeys over the platforms, cream with smooth corners,
    windows 1 + 3 + 1, a wide cornice under a very flat dark hipped roof with light chimneys, the
    veranda on thin red-brown iron posts along the tracks (photos železniční stanice (srpen 2022);
    nádraží 2023 (1))"""
    x0, x1, y0, y1, H = 0.06, 0.94, 0.20, 0.78, m(12.0)
    xs = (0.15, 0.40, 0.50, 0.60, 0.85)
    q = rusticate(x0, x1, H_TRIM, 0.022)

    def extra(ctx, out):
        for f in (1, -1):
            out = arches(xs, 0.056, m(1.2), m(3.4), PANE, H_TRIM, f)(ctx, out)
        return q(ctx, out)
    S = block(rot, snow, x0, x1, y0, y1, H, H_CREAM, sheet_metal(H_ROOF), trim=H_TRIM, glass=PANE,
              floors=((m(5.2), m(7.4)), (m(8.7), m(10.5))), xs=xs, nside=5, w=0.050, socle=(206, 194, 160), socle_z=m(0.8),
              bands=((m(4.4), m(4.8), H_TRIM), (m(8.0), m(8.3), H_TRIM)), shape="hip", rise=m(1.9), ridge=0.36, over=0.040,
              cornice=H_TRIM, extra=extra)
    for x, y in ((0.36, 0.44), (0.62, 0.46), (0.52, 0.58)):
        S.append(chimney(rot, x, y, H + m(0.8), H + m(3.0), (222, 212, 184)))
    return S + chocen_veranda(rot, -0.05, 1.05, y0) + [track_board(rot, 0.36, 0.64, y0 - 0.128, m(2.6), m(3.4))] + apron(rot, y0, y1, (160, 158, 154), (178, 164, 152))


def chocen_wing(rot, snow):
    """Choceň, a piece of the long low wing: arched windows on both sides, a dark hipped roof, the
    veranda along the tracks (photos as the block; Pernerova, nádražní budova)"""
    y0, y1, H = 0.24, 0.72, m(5.2)
    xs = row(5)

    def extra(ctx, out):
        for f in (1, -1):
            out = arches(xs, 0.075, m(1.2), m(3.6), PANE, H_TRIM, f)(ctx, out)
        return np.where((wall(ctx) & (ctx.z < m(4.2)) & (np.mod(ctx.z, m(0.6)) < 0.45))[:, None], out - 16, out)
    S = block(rot, snow, -0.1, 1.1, y0, y1, H, H_CREAM, sheet_metal(H_ROOF), trim=H_TRIM, socle=(206, 194, 160), socle_z=m(0.8),
              xs=(), nside=0, bands=((m(4.4), m(5.2), H_TRIM),), rise=m(2.4), over=0.024, extra=extra)
    return S + chocen_veranda(rot, -0.05, 1.05, y0) + apron(rot, y0, y1, (160, 158, 154), (178, 164, 152))


def chocen_end(rot, snow):
    """Choceň, the corner pavilion: the low wing ends in a little block of its own with stone-like
    corners and a hipped roof (photo železniční stanice (srpen 2022), left)"""
    y0, y1, H = 0.24, 0.72, m(5.2)
    x0, x1 = 0.46, 0.92
    q = rusticate(x0, x1, H_TRIM, 0.024)

    def low(ctx, out):
        for f in (1, -1):
            out = arches((0.06, 0.20, 0.34), 0.075, m(1.2), m(3.6), PANE, H_TRIM, f)(ctx, out)
        return out

    def end(ctx, out):
        for f in (1, -1):
            out = arches((0.60, 0.78), 0.075, m(1.4), m(3.9), PANE, H_TRIM, f)(ctx, out)
        return q(ctx, out)
    S = block(rot, snow, -0.1, 0.50, y0, y1, H, H_CREAM, sheet_metal(H_ROOF), trim=H_TRIM, socle=(206, 194, 160), socle_z=m(0.8), xs=(),
              nside=0, bands=((m(4.4), m(5.2), H_TRIM),), rise=m(2.4), over=0.024, extra=low)
    S += block(rot, snow, x0, x1, y0 - 0.03, y1 + 0.03, H + m(0.7), H_CREAM, sheet_metal(H_ROOF), trim=H_TRIM, socle=(206, 194, 160),
               socle_z=m(0.8), xs=(), nside=2, floors=((m(1.4), m(3.6)),), w=0.06, cornice=H_TRIM, shape="hip", rise=m(2.8), ridge=0.12,
               over=0.036, extra=end)
    return S + chocen_veranda(rot, -0.05, 0.94, y0 - 0.02) + [track_board(rot, 0.70, 0.88, y0 - 0.146, m(2.6), m(3.4))] + apron(rot, y0, y1, (160, 158, 154), (178, 164, 152))


# ----------------------------------------------------------------- Ústí nad Orlicí
U_BRICK, U_SAND, U_PLASTER = (176, 84, 66), (212, 184, 126), (208, 202, 188)
U_TIMBER, U_GREEN, U_ROOF = (118, 56, 46), (78, 140, 110), (98, 82, 74)


def half_timber(ctx, out, axis="x", c=0.5, base=0.0):
    """dark red framing over the light infill of a gable"""
    s = (ctx.x if axis == "x" else ctx.y) - c
    z = ctx.z - base
    on = np.mod(np.abs(s), 0.055) < 0.012
    on |= np.mod(z, m(1.5)) < 0.8
    on |= np.abs(np.mod(np.abs(s) * TW - z * 0.9, 8.0) - 4) < 0.7
    return paint(out, on & wall(ctx), U_TIMBER)


def usti_main(rot, snow):
    """Ústí nad Orlicí, the main block of 1874 between the tracks: ground and first floor of red
    brick panels between yellow sandstone corners and frames, a light plastered second floor, wide
    half-timbered gables on all sides, green windows, brick chimneys (photos Staniční budova; Stará
    budova nádraží Českých drah, 2014; nádraží 04)"""
    x0, x1, y0, y1, H = 0.12, 0.88, 0.14, 0.86, m(10.6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    fl = ((m(1.0), m(2.9), (96, 66, 58)), (m(4.6), m(6.4), U_GREEN), (m(8.0), m(9.6), U_GREEN))
    corner = 0.030

    def mat(ctx):
        out = np.where((ctx.z < m(7.4))[:, None], flat(U_BRICK, 9)(ctx), flat(U_PLASTER, 9)(ctx))
        w = wall(ctx)
        for z0, z1 in ((m(3.5), m(4.0)), (m(7.1), m(7.6)), (0, m(0.8))):
            out = paint(out, w & (ctx.z >= z0) & (ctx.z < z1), U_SAND)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        s = np.where(ns, ctx.x - cx, ctx.y - cy)
        half = np.where(ns, (x1 - x0) / 2, (y1 - y0) / 2)
        st = (half - np.abs(s) < corner) | (np.abs(np.abs(s) - 0.175) < 0.014)
        out = paint(out, w & st & (ctx.z < m(7.4)) & (np.mod(ctx.z, m(0.8)) < m(0.62)), U_SAND)
        for a, b, col in fl:
            for c in (-0.27, -0.09, 0.0, 0.09, 0.27):
                d = np.abs(s - c)
                out = paint(out, w & (d < 0.036) & (ctx.z > a - m(0.25)) & (ctx.z < b + m(0.25)), U_SAND)
                out = paint(out, w & (d < 0.023) & (ctx.z > a) & (ctx.z < b), col)
                out = paint(out, w & (d < 0.017) & (ctx.z > a + 0.8) & (ctx.z < b - 0.8) & (d > 0.004), (82, 92, 100))
        return out
    roof = season_snow(tiles(U_ROOF, dark=0.84), snow, 0.5)
    rise = m(3.6)
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat)]
    S.append(rot.solid(gable_prism(x0 - 0.05, x1 + 0.05, y0 - 0.05, y1 + 0.05, H - m(0.3), H + rise, "x"), mat=roof))
    g = 0.235

    def tri(axis, c):
        def f(ctx):
            out = half_timber(ctx, flat((214, 186, 136), 6)(ctx), axis, c, H)
            s = (ctx.x if axis == "x" else ctx.y) - c
            return paint(out, wall(ctx) & (np.abs(s) < 0.026) & (ctx.z > H + m(0.9)) & (ctx.z < H + m(2.1)), U_GREEN)
        return f
    S.append(rot.solid(gable_prism(cx - g, cx + g, y0 - 0.02, y1 + 0.02, H - 0.3, H + rise - 1.8, "y"), mat=tri("x", cx)))
    S.append(rot.solid(gable_roof(cx - g - 0.03, cx + g + 0.03, y0 - 0.06, y1 + 0.06, H - m(0.55), H + rise + 0.4, 1.6, "y"), mat=roof))
    S.append(rot.solid(gable_prism(x0 - 0.03, x1 + 0.03, cy - g, cy + g, H - 0.3, H + rise - 1.8, "x"), mat=tri("y", cy)))
    for x, y in ((0.32, 0.38), (0.50, 0.50), (0.68, 0.38)):
        S.append(chimney(rot, x, y, H + m(1.6), H + rise + m(1.8), (184, 104, 74)))
    S += [board(rot, cx - 0.11, cx + 0.11, y1 + 0.001, m(3.7), m(4.4)), track_board(rot, cx - 0.11, cx + 0.11, y0, m(3.7), m(4.4))]
    return S + apron(rot, y0, y1, UO_PAVE, UO_PAVE)


UO_PAVE = (184, 180, 172)


def usti_wing(rot, snow):
    """Ústí nad Orlicí, the low yellow wing with arched doors behind a veranda on carved dark red
    posts, and the two-storey pavilion at its end, brick below and half-timbered above (photo
    Staniční budova)"""
    y0, y1, H = 0.32, 0.66, m(4.6)
    yellow = (228, 190, 96)
    xs = [0.40 + 0.115 * k for k in range(6)]

    def extra(ctx, out):
        for f in (1, -1):
            out = arches(xs, 0.062, m(0.6), m(3.2), (104, 72, 54), U_SAND, f)(ctx, out)
        return out
    roof = tiles(U_ROOF, dark=0.84)
    S = block(rot, snow, 0.28, 1.1, y0, y1, H, yellow, roof, trim=U_SAND, xs=(), nside=0, rise=m(2.4), over=0.02, extra=extra)
    post = (128, 52, 42)
    for s, yb in ((-1, y0), (1, y1)):
        yo = yb + s * 0.13
        S.append(rot.solid(box(0.30, 1.05, min(yb, yo), max(yb, yo), m(3.7), m(4.0)), (110, 92, 84), snow=True))
        for x in row(6, 0.30, 1.05):
            S.append(rot.solid(box(x - 0.007, x + 0.007, yo - 0.007, yo + 0.007, 0, m(3.7)), post))
            S.append(capsule(rot, (x, yo, m(2.7)), (x + 0.045, yo, m(3.7)), 0.5, post))
            S.append(capsule(rot, (x, yo, m(2.7)), (x - 0.045, yo, m(3.7)), 0.5, post))

    def pav(ctx, out):
        up = wall(ctx) & (ctx.z > m(4.4))
        return np.where(up[:, None], half_timber(ctx, flat((214, 176, 116), 6)(ctx), "x", 0.165, m(4.4)), out)
    S += block(rot, snow, 0.04, 0.29, 0.22, 0.76, m(7.4), U_BRICK, roof, trim=U_SAND, glass=U_GREEN, n=2, nside=3, w=0.045, socle=U_SAND,
               socle_z=m(0.8), floors=((m(1.3), m(3.2)), (m(5.0), m(6.5))), shape="y", rise=m(2.8), over=0.035,
               gable=lambda ctx, out: half_timber(ctx, flat((214, 176, 116), 6)(ctx), "x", 0.165, m(7.4)), extra=pav)
    return S + apron(rot, 0.22, 0.76, UO_PAVE, UO_PAVE)


# ----------------------------------------------------------------- Ústí nad Orlicí město
M_WHITE, M_BLUE, M_ROOF = (236, 236, 230), (138, 154, 172), (98, 78, 68)
M_WOOD = (116, 48, 46)


def mesto_low(rot, snow, x0, x1, xs, hip0=False, hip1=False):
    """the one-storey part with arched windows and the hipped brown roof"""
    y0, y1, H = 0.26, 0.72, m(4.8)

    def extra(ctx, out):
        for f in (1, -1):
            out = arches(xs, 0.056, m(0.9), m(3.1), (112, 118, 122), (250, 250, 246), f)(ctx, out)
        return out
    S = block(rot, snow, x0, x1, y0, y1, H, M_WHITE, tiles(M_ROOF, dark=0.84), trim=M_WHITE, socle=(170, 172, 172), socle_z=m(0.6), xs=(),
              nside=0, shape=None, extra=extra)
    a, b = x0 - (0.03 if hip0 else 0.45), x1 + (0.03 if hip1 else 0.45)
    S.append(rot.solid(lambda p: np.maximum(hip_prism(a, b, y0 - 0.03, y1 + 0.03, H, H + m(3.6), (b - a) - 0.52)(p),
                                            sd_box(p, (x0 - 0.03, 0, 0), (x1 + 0.03, 1, 90))), mat=season_snow(tiles(M_ROOF, dark=0.84), snow, 0.5)))
    return S


def mesto_tower(rot, snow):
    """Ústí nad Orlicí město, the building of 1845: the tall water tower with cut corners, white with
    a grey-blue frame, two small windows and the blue board, a flat dark roof with a short round
    chimney, between low parts with arched windows (photos zastávka město; zastávka Ústí nad
    Orlicí město)"""
    S = mesto_low(rot, snow, -0.1, 1.1, (0.06, 0.18, 0.82, 0.94))
    x, y, r, H = 0.50, 0.35, 0.185, m(12.2)

    def mat(ctx):
        out = flat(M_WHITE, 4)(ctx)
        out = paint(out, wall(ctx) & ((ctx.z > H - m(0.9)) & (ctx.z < H - m(0.5))), M_BLUE)
        for f in "SN":
            on = seen(ctx, f)
            fr = on & (np.abs(ctx.x - x) < 0.066) & (ctx.z > m(6.0)) & (ctx.z < m(10.2))
            out = paint(out, fr & ((np.abs(ctx.x - x) > 0.056) | (ctx.z > m(9.8))), M_BLUE)
            out = paint(out, on & (np.abs(np.abs(ctx.x - x) - 0.026) < 0.012) & (ctx.z > m(7.9)) & (ctx.z < m(9.3)), (92, 98, 104))
        return out
    S.append(prism(rot, x, y, r, 0, H, mat=mat))
    S.append(prism(rot, x, y, r + 0.030, H, H + m(0.35), color=(214, 214, 208)))
    S.append(cone(rot, x, y, r + 0.030, H + m(0.35), H + m(1.7), M_ROOF))
    S.append(rot.solid(lambda p: sd_cyl_z(p, x, y, 0.040, H + m(0.9), H + m(2.2)), (120, 104, 92), snow=True))
    S += [track_board(rot, x - 0.075, x + 0.075, y - r, m(5.0), m(5.9)), board(rot, x - 0.075, x + 0.075, y + r, m(5.0), m(5.9))]
    return S + apron(rot, 0.26, 0.72, (150, 160, 120), (180, 176, 168))


def mesto_wing(rot, snow):
    """Ústí nad Orlicí město, the long low part with its row of arched windows and brick chimneys"""
    S = mesto_low(rot, snow, -0.1, 1.1, row(6))
    S += [chimney(rot, 0.34, 0.42, m(7), m(10), (164, 116, 84)), chimney(rot, 0.62, 0.42, m(7), m(10), (164, 116, 84))]
    return S + apron(rot, 0.26, 0.72, (150, 160, 120), (180, 176, 168))


def mesto_garden(rot, snow):
    """Ústí nad Orlicí město, the east end: the hipped end of the low part and the glazed wooden
    winter garden of 1905, dark red timber with cream panels, many small panes, a flat roof with a
    wide decorated edge (photo historická budova)"""
    S = mesto_low(rot, snow, 0.48, 1.1, (0.58, 0.74, 0.90), hip0=True)
    S.append(chimney(rot, 0.80, 0.42, m(7), m(10), (164, 116, 84)))
    x0, x1, y0, y1, H = 0.06, 0.48, 0.20, 0.66, m(4.2)

    def mat(ctx):
        out = flat((236, 222, 180), 4)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - x0, ctx.y - y0)
        w = wall(ctx)
        g = w & (ctx.z > m(0.9)) & (ctx.z < m(2.9)) & (np.mod(s, 0.105) > 0.022)
        out = paint(out, g, (94, 104, 108))
        out = paint(out, g & ((np.mod(s, 0.0210) < 0.006) | (np.mod(ctx.z, 2.2) < 0.45)), (238, 232, 210))
        lattice = w & (ctx.z > m(3.1)) & (ctx.z < m(3.8))
        out = paint(out, lattice & (np.mod(s * TW + ctx.z, 3.0) < 1.3), M_WOOD)
        return paint(out, w & ((np.mod(s + 0.006, 0.105) < 0.014) | (np.abs(ctx.z - m(3.0)) < 0.5) | (ctx.z > m(3.9)) | (ctx.z < 0.8)), M_WOOD)
    S.append(rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat))
    S.append(rot.solid(box(x0 - 0.035, x1 + 0.01, y0 - 0.035, y1 + 0.035, H, H + m(0.6)), (104, 60, 54), snow=True))
    S.append(flat_roof(rot, x0 - 0.035, x1, y0 - 0.035, y1 + 0.035, H + m(0.6), (112, 100, 92)))
    S.append(track_board(rot, 0.18, 0.34, y0 - 0.036, m(4.1), m(4.8)))
    return S + apron(rot, 0.26, 0.72, (150, 160, 120), (180, 176, 168))


# ----------------------------------------------------------------- Svitavy
S_CREAM, S_RED = (242, 230, 188), (146, 50, 48)


def _svitavy(rot, snow, middle, end=False):
    y0, y1, H = 0.28, 0.72, m(7.6)
    x1 = 0.88 if end else 1.1
    xs = [x for x in (0.08, 0.15, 0.30, 0.42, 0.58, 0.70, 0.85, 0.92) if x < x1 - 0.05]
    S = block(rot, snow, -0.1, x1, y0, y1, H, S_CREAM, sheet_metal(S_RED), trim=(250, 250, 246), glass=PANE,
              floors=((m(1.3), m(3.0)), (m(4.9), m(6.5))), xs=xs, nside=3 if end else 0, w=0.044, socle=(206, 198, 170), socle_z=m(0.6),
              shape=None if end else "x", rise=m(2.4), over=0.03)
    if end:
        a = -0.6
        S.append(rot.solid(lambda p: np.maximum(hip_prism(a, x1 + 0.03, y0 - 0.03, y1 + 0.03, H, H + m(2.4), (x1 - a) - 0.42)(p),
                                                sd_box(p, (-0.1, 0, 0), (1.1, 1, 90))), mat=season_snow(sheet_metal(S_RED), snow, 0.5)))
    if middle:
        for y in (y0 - 0.012, y1 - 0.03):
            S.append(rot.solid(box(0.24, 0.76, y, y + 0.042, m(6.9), m(9.0)), mat=flat(S_CREAM, 4), snow=True))
            S.append(gutter(rot, 0.23, 0.77, y - 0.006, y + 0.048, m(9.0), m(0.3), (250, 246, 226)))
        S += [track_board(rot, 0.40, 0.60, y0 - 0.013, m(7.4), m(8.4)), board(rot, 0.40, 0.60, y1 + 0.013, m(7.4), m(8.4))]
    for x in ((0.30, 0.66) if not middle else (0.16, 0.84)):
        S.append(chimney(rot, x, 0.50, H + m(1.4), H + m(3.6), (166, 76, 62)))
    S += track_roof(rot, -0.05, min(x1, 1.05) + (0.03 if end else 0), y0, m(4.4), depth=0.15, sheet=(158, 56, 54), post=(128, 42, 40), n=5, drop=1.8)
    for x in row(5, -0.05, min(x1, 1.05)):
        for d in (-0.04, 0.04):
            S.append(capsule(rot, (x, y0 - 0.138, m(2.9)), (x + d, y0 - 0.138, m(3.8)), 0.45, (128, 42, 40)))
    return S + apron(rot, y0, y1, (156, 158, 160), (182, 172, 156))


def svitavy_wing(rot, snow):
    """Svitavy, a piece of the long plain building of the first line: cream, two storeys, single and
    paired white windows, a low dark red roof with chimneys, the veranda with a dark red roof on
    carved posts along the tracks (photos staniční budova (2023), z ulice (2023))"""
    return _svitavy(rot, snow, False)


def svitavy_hall(rot, snow):
    """Svitavy, the middle with its raised attic and the blue board"""
    return _svitavy(rot, snow, True)


def svitavy_end(rot, snow):
    """Svitavy, the east end under the hipped roof"""
    return _svitavy(rot, snow, False, True)


# ----------------------------------------------------------------- Brandýs nad Orlicí
B_YEL, B_TRIM, B_ROOF, B_TURQ = (240, 222, 158), (252, 250, 238), (138, 130, 122), (86, 158, 156)


def brandys_main(rot, snow):
    """Brandýs nad Orlicí, the main building of about 1910 after its repair of 2023: pale yellow, a
    gabled part at either end and three axes between them, arched doors and windows below, three
    little square windows in every gable, a brown-grey sheet roof with two tall chimneys, the old
    letters BRANDÝS N/O on the end gable (photos nádražní budova; zdopravy.cz, July 2023)"""
    x0, x1, y0, y1, H = 0.06, 0.94, 0.24, 0.76, m(7.8)
    xs = (0.13, 0.23, 0.38, 0.50, 0.62, 0.77, 0.87)

    def extra(ctx, out):
        for f in (1, -1):
            out = arches(xs, 0.052, m(0.9), m(3.3), B_TURQ, B_TRIM, f)(ctx, out)
        return out
    roof = sheet_metal(B_ROOF)
    S = block(rot, snow, x0, x1, y0, y1, H, B_YEL, roof, trim=B_TRIM, glass=(96, 130, 134), floors=((m(4.9), m(6.8)),), xs=xs, nside=2, w=0.044,
              socle=(204, 176, 132), socle_z=m(0.7), bands=((m(4.1), m(4.4), B_TRIM),), rise=m(3.6), over=0.03, extra=extra)

    def little(c, axis, word=False):
        def f(ctx, out):
            s = (ctx.x if axis == "x" else ctx.y) - c
            out = paint(out, (np.abs(ctx.z - (H + m(1.5))) < 1.3) & ((np.abs(s) < 0.012) | (np.abs(np.abs(s) - 0.040) < 0.012)), (86, 98, 102))
            if word:
                out = paint(out, (np.abs(ctx.z - (H - m(0.2))) < 1.2) & (np.abs(s) < 0.15) & (np.mod(s + 1, 0.032) < 0.020), (142, 66, 48))
            return out
        return f
    for c in (0.18, 0.82):
        S += block(rot, snow, c - 0.12, c + 0.12, y0 - 0.02, y1 + 0.02, H, B_YEL, roof, trim=B_TRIM, glass=(96, 130, 134), floors=((m(4.9), m(6.8)),),
                   xs=(c - 0.05, c + 0.05), nside=0, w=0.044, socle=(204, 176, 132), socle_z=m(0.7), bands=((m(4.1), m(4.4), B_TRIM),), shape="y",
                   rise=m(3.0), over=0.025, gable=little(c, "x"), extra=extra)

    def end(ctx):
        return little(0.5, "y", True)(ctx, flat(B_YEL, 5)(ctx))
    S.append(rot.solid(gable_prism(x0 - 0.004, x1 + 0.004, y0, y1, H - m(1.0), H + m(3.0), "x"), mat=end))
    S += [chimney(rot, 0.40, 0.46, H + m(2), H + m(5.8), (206, 190, 158)), chimney(rot, 0.58, 0.46, H + m(2), H + m(5.4), (206, 190, 158)),
          track_board(rot, 0.40, 0.60, y0 - 0.001, m(3.5), m(4.2))]
    return S + apron(rot, y0, y1, (160, 158, 156), (186, 186, 184))


def brandys_hall(rot, snow):
    """Brandýs nad Orlicí, the low wooden waiting hall, brown frames with light green panels and
    many small panes, and the smaller two-storey house beside it with a brown brick band (photos of
    2008-09; its colours after the repair weren't seen, the house takes the main building's)"""
    y0, y1, H = 0.32, 0.68, m(3.7)

    def mat(ctx):
        out = flat((150, 192, 158), 5)(ctx)
        w = wall(ctx)
        g = w & (ctx.z > m(1.3)) & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.15) > 0.045)
        out = paint(out, g, (84, 96, 98))
        out = paint(out, g & ((np.mod(ctx.x, 0.025) < 0.006) | (np.mod(ctx.z, 2.0) < 0.4)), (206, 214, 196))
        return paint(out, w & ((np.mod(ctx.x, 0.075) < 0.010) | (np.abs(ctx.z - m(1.2)) < 0.5) | (np.abs(ctx.z - m(3.1)) < 0.5)), (120, 82, 58))
    S = [rot.solid(box(-0.1, 0.52, y0, y1, 0, H), mat=mat),
         rot.solid(gable_prism(-0.1, 0.52, y0 - 0.03, y1 + 0.03, H, H + m(1.7), "x"), mat=season_snow(sheet_metal(B_ROOF), snow, 0.5))]
    S += block(rot, snow, 0.50, 0.92, 0.26, 0.74, m(6.8), B_YEL, sheet_metal(B_ROOF), trim=B_TRIM, glass=(96, 130, 134), n=3, nside=2, w=0.05,
               floors=((m(1.3), m(2.9)), (m(4.4), m(5.9))), socle=(204, 176, 132), socle_z=m(0.7), bands=((m(3.4), m(4.0), (150, 88, 66)),),
               rise=m(2.8), over=0.03)
    S.append(chimney(rot, 0.70, 0.46, m(8), m(11), (206, 190, 158)))
    return S + apron(rot, 0.26, 0.74, (160, 158, 156), (186, 186, 184))


# ----------------------------------------------------------------- Přelouč
R_YEL, R_MAUVE, R_ROOF = (242, 182, 74), (152, 108, 104), (104, 76, 64)


def prelouc(rot, snow):
    """Přelouč: warm yellow, long and two-storeyed, the middle a floor higher in mauve-brown under a
    low hipped roof, a mauve box-like bay on the upper floor at either end, a dark tiled roof with
    brick chimneys, the veranda on dark posts along the tracks with its glazed end (photos Nádraží
    Přelouč; nadrazi4; stanice)"""
    x0, x1, y0, y1, H = 0.02, 0.98, 0.26, 0.70, m(7.0)
    roof = tiles(R_ROOF)
    fl = ((m(1.2), m(2.8)), (m(4.4), m(5.9)))
    white = (250, 248, 242)
    S = block(rot, snow, x0, x1, y0, y1, H, R_YEL, roof, trim=white, glass=PANE, floors=fl, xs=(0.19, 0.275, 0.36, 0.72, 0.80), w=0.046, nside=2,
              socle=(214, 192, 150), socle_z=m(0.8), rise=m(3.8), over=0.028)
    for c in (0.085, 0.915):
        for ya, yb in ((y0 - 0.028, y0), (y1, y1 + 0.028)):
            def bay(ctx, c=c):
                out = flat(R_MAUVE, 5)(ctx)
                on = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - c) < 0.034) & (ctx.z > m(4.4)) & (ctx.z < m(6.0))
                return paint(paint(out, on, white), on & (np.abs(ctx.x - c) < 0.027) & (np.abs(ctx.x - c) > 0.004), PANE)
            S.append(rot.solid(box(c - 0.060, c + 0.060, ya, yb, m(3.5), H - m(0.1)), mat=bay, snow=True))
    mx0, mx1 = 0.42, 0.66

    def mid(ctx, out):
        s = seen(ctx)
        ed = (np.abs(ctx.x - mx0) < 0.024) | (np.abs(ctx.x - mx1) < 0.024) | (ctx.z < m(4.2))
        keep = np.linalg.norm(out - np.array(R_YEL, float), axis=1) < 26
        return paint(out, s & ed & keep, R_MAUVE)
    S += block(rot, snow, mx0, mx1, y1 - 0.16, y1 + 0.05, m(9.4), R_YEL, roof, trim=white, glass=PANE, floors=fl + ((m(7.6), m(8.4)),),
               xs=(0.485, 0.595), w=0.044, nside=0, back=False, socle=(214, 192, 150), socle_z=m(0.8), shape="hip", rise=m(2.0), ridge=0.2,
               over=0.028, extra=mid, doors=((0.54, 0.05, m(2.6)),))
    S += [rot.solid(box(0.48, 0.60, y1 + 0.05, y1 + 0.09, m(3.0), m(3.25)), (112, 82, 76), snow=True),
          board(rot, 0.48, 0.60, y1 + 0.051, m(3.5), m(4.1))]
    for x in (0.22, 0.38, 0.72, 0.86):
        S.append(chimney(rot, x, 0.46, H + m(2.4), H + m(5.0), (184, 98, 72)))
    S += track_roof(rot, 0.02, 0.98, y0 - 0.028, m(4.0), depth=0.13, sheet=(96, 84, 80), post=(60, 56, 56), n=6, drop=1.4)

    def panes(ctx):
        out = flat((232, 220, 180), 4)(ctx)
        g = wall(ctx) & (ctx.z > m(1.1))
        out = paint(out, g, (128, 140, 144))
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, g & ((np.mod(s, 0.022) < 0.006) | (np.mod(ctx.z, 2.2) < 0.4)), (240, 240, 234))
    S.append(rot.solid(box(0.78, 0.98, y0 - 0.150, y0, 0, m(3.5)), mat=panes))
    return S + apron(rot, y0, y1, (178, 150, 122), (166, 166, 162))


# ----------------------------------------------------------------- Dlouhá Třebová
def dlouha_trebova(rot, snow):
    """Dlouhá Třebová (1971): a box of concrete and grey-brown render, the waiting room hanging out
    over the entrance as a glass box with thin dark frames, the blue board on its flat roof edge, a
    concrete terrace with stairs beside it; towards the platform a long flat canopy hung on black
    steel frames (photos Dlouhá Třebová Nádraží 1, 4)"""
    conc, grey = (150, 144, 134), (166, 156, 146)
    y0, y1, H = 0.26, 0.60, m(6.8)

    def mat(ctx):
        out = flat(grey, 9)(ctx)
        out = paint(out, seen(ctx) & (ctx.x > 0.54) & (ctx.x < 0.74) & (ctx.z > m(4.9)) & (ctx.z < m(5.4)) & (np.mod(ctx.x, 0.05) > 0.008), (78, 86, 92))
        out = paint(out, seen(ctx) & (ctx.x > 0.26) & (ctx.x < 0.36) & (ctx.z < m(2.6)), (66, 62, 60))
        n = seen(ctx, "N") & (ctx.z > m(0.4)) & (ctx.z < m(2.9)) & (ctx.x > 0.20) & (ctx.x < 0.76) & (np.mod(ctx.x, 0.14) > 0.05)
        out = paint(out, n, (92, 102, 106))
        return paint(out, n & ((np.mod(ctx.x, 0.02) < 0.005) | (np.mod(ctx.z, 2.4) < 0.4)), (190, 192, 188))

    def glassbox(ctx):
        out = flat(conc, 7)(ctx)
        g = wall(ctx) & (ctx.z > m(3.5)) & (ctx.z < m(6.0)) & (seen(ctx) | seen(ctx, "W"))
        out = paint(out, g, (158, 172, 176))
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, g & ((np.mod(s, 0.075) < 0.008) | (np.abs(ctx.z - m(4.3)) < 0.35)), (62, 60, 58))
    S = [rot.solid(box(0.14, 0.80, y0, y1, 0, H), mat=mat), rot.solid(box(0.08, 0.52, y0 + 0.08, y1 + 0.14, m(3.0), H), mat=glassbox),
         gutter(rot, 0.075, 0.525, y0 + 0.075, y1 + 0.145, H, m(0.3), conc), gutter(rot, 0.52, 0.805, y0 - 0.005, y1 + 0.005, H, m(0.3), conc),
         flat_roof(rot, 0.08, 0.80, y0, y1 + 0.13, H + m(0.3), (138, 134, 128)),
         board(rot, 0.14, 0.40, y1 + 0.146, m(6.1), m(7.1)), board(rot, 0.16, 0.38, y1 + 0.141, m(3.0), m(3.5)),
         rot.solid(box(0.62, 0.96, y1, y1 + 0.16, m(1.9), m(3.2)), mat=flat(conc, 10), snow=True),
         rot.solid(box(0.76, 0.79, y1 + 0.10, y1 + 0.13, 0, m(1.9)), conc)]
    for k in range(6):
        S.append(rot.solid(box(0.62 - 0.030 * (k + 1), 0.62 - 0.030 * k, y1 + 0.02, y1 + 0.13, 0, m(1.9 - 0.32 * (k + 1)) + 0.4), mat=flat(conc, 8), snow=True))
    black = (44, 48, 54)
    S.append(rot.solid(box(0.05, 0.95, y0 - 0.17, y0 - 0.02, m(3.1), m(3.5)), (126, 144, 150), snow=True))
    for x in row(4, 0.05, 0.95):
        S += [rot.solid(box(x - 0.006, x + 0.006, y0 - 0.175, y0 - 0.163, 0, m(4.2)), black), rot.solid(box(x - 0.005, x + 0.005, y0 - 0.175, y0, m(4.1), m(4.3)), black)]
    S.append(track_board(rot, 0.36, 0.64, y0 - 0.176, m(3.6), m(4.7)))
    return S + apron(rot, y0, y1, (132, 156, 98), (176, 154, 140))


# ----------------------------------------------------------------- Lanškroun, Rudoltice
def lanskroun(rot, snow):
    """Lanškroun: three storeys in bright yellow-orange with a brown base and dark red sheet roofs, a
    gabled middle projecting on both sides, the low hipped addition at the east end (photos staniční
    budova (2023), (z ulice))"""
    y, base, red = (244, 178, 86), (152, 98, 66), (150, 44, 42)
    roof, white = sheet_metal(red), (250, 250, 246)
    y0, y1, H = 0.28, 0.70, m(8.4)
    fl = ((m(1.2), m(2.9)), (m(4.4), m(6.1)))
    S = block(rot, snow, 0.06, 0.70, y0, y1, H, y, roof, trim=white, glass=PANE, floors=fl, xs=(0.125, 0.635), nside=2, w=0.050, socle=base,
              socle_z=m(0.8), rise=m(3.4), over=0.035)
    S += block(rot, snow, 0.23, 0.55, y0 - 0.05, y1 + 0.05, H + m(0.6), y, roof, trim=white, glass=PANE, floors=fl + ((m(7.4), m(8.8)),),
               xs=(0.33, 0.45), nside=0, w=0.044, socle=base, socle_z=m(0.8), shape="y", rise=m(3.6), over=0.035)
    S += block(rot, snow, 0.70, 0.94, y0 + 0.02, y1 - 0.02, m(4.0), y, roof, trim=white, glass=PANE, floors=((m(1.2), m(2.7)),), n=1, nside=1, w=0.06,
               socle=base, socle_z=m(0.8), shape="hip", rise=m(2.4), ridge=0.05, over=0.03)
    S += [track_board(rot, 0.29, 0.49, y0 - 0.051, m(3.3), m(4.1)), chimney(rot, 0.60, 0.46, H + m(2), H + m(5), (216, 170, 84))]
    return S + apron(rot, y0, y1, (160, 156, 148), (178, 176, 170))


def rudoltice(rot, snow):
    """Rudoltice v Čechách (1930): a tower-like three-storey block with a hipped roof, a two-storey part
    beside it and a flat single-storey end, cream with a pale red stone base, dark windows, grey
    roofs and brick chimneys (photo staniční budova (2023))"""
    c, base, roof, dark = (244, 234, 198), (208, 152, 140), tiles((112, 116, 116), dark=0.86), (70, 66, 66)
    y0, y1 = 0.26, 0.72
    fl = ((m(1.0), m(3.0)), (m(5.2), m(6.8)))
    S = block(rot, snow, 0.28, 0.62, y0 + 0.02, y1 - 0.02, m(7.6), c, roof, trim=dark, glass=PANE, floors=fl, xs=(0.36, 0.45, 0.54), nside=0, w=0.046,
              socle=base, socle_z=m(0.9), bands=((m(3.8), m(4.2), (252, 246, 222)),), shape="hip", rise=m(2.8), ridge=0.3, over=0.03, frame=0.006)
    S += block(rot, snow, 0.60, 0.92, y0, y1, m(10.6), c, roof, trim=dark, glass=PANE, floors=fl + ((m(8.2), m(9.8)),), xs=(0.69, 0.83), nside=2, w=0.052,
               socle=base, socle_z=m(0.9), bands=((m(3.8), m(4.2), (252, 246, 222)),), shape="hip", rise=m(3.4), ridge=0.04, over=0.035, frame=0.006)
    S += block(rot, snow, 0.06, 0.30, y0 + 0.02, y1 - 0.06, m(4.4), c, flat((150, 148, 142)), trim=(252, 246, 222), glass=PANE, floors=((m(1.0), m(2.9)),),
               n=3, nside=2, w=0.036, socle=base, socle_z=m(0.9), shape="flat")
    S += [chimney(rot, 0.76, 0.48, m(12.6), m(15.4), (168, 84, 66)), chimney(rot, 0.44, 0.48, m(9), m(11.8), (168, 84, 66)),
          track_board(rot, 0.38, 0.56, y0 + 0.019, m(3.7), m(4.6)), board(rot, 0.38, 0.56, y1 - 0.019, m(3.7), m(4.6))]
    return S + apron(rot, y0, y1, (160, 156, 148), (178, 170, 156))


# ----------------------------------------------------------------- Letohrad
L_GREY, L_WHITE, L_ROOF = (186, 188, 190), (232, 232, 230), (142, 146, 150)


def letohrad_veranda(rot, x0, x1, y0):
    return track_roof(rot, x0, x1, y0, m(4.3), depth=0.15, sheet=(158, 162, 166), post=(62, 66, 72), n=4, drop=1.4)


def letohrad_main(rot, snow):
    """Letohrad, the three-storey block with its gable to the tracks and the next stretch of the
    two-storey row, grey and white plaster, grey sheet roofs with brown edges, the wide veranda with
    a grey standing-seam roof on dark steel posts (photos železniční stanice Letohrad (srpen 2022);
    Staniční budova od ulice)"""
    y0, y1 = 0.28, 0.72
    roof, brown = sheet_metal(L_ROOF), (150, 84, 66)
    fl = ((m(1.2), m(2.9)), (m(4.7), m(6.2)))
    S = block(rot, snow, 0.50, 1.1, y0, y1, m(7.2), L_WHITE, roof, trim=(250, 250, 250), glass=PANE, floors=fl, xs=(0.62, 0.76, 0.90), nside=0, w=0.050,
              socle=(120, 122, 126), socle_z=m(0.8), rise=m(2.4), over=0.025, cornice=brown)
    S += block(rot, snow, 0.08, 0.52, y0 - 0.03, y1 + 0.03, m(9.4), L_GREY, roof, trim=(250, 250, 250), glass=PANE, floors=fl + ((m(7.6), m(9.0)),),
               xs=(0.20, 0.40), nside=3, w=0.056, socle=(120, 122, 126), socle_z=m(0.8), bands=((0, m(3.8), L_WHITE), (m(3.8), m(4.1), brown)),
               shape="y", rise=m(2.8), over=0.035)
    S += [track_board(rot, 0.20, 0.40, y0 - 0.181, m(2.9), m(3.7)), board(rot, 0.62, 0.80, y1 + 0.001, m(3.3), m(4.1)),
          chimney(rot, 0.34, 0.50, m(11), m(14), (178, 104, 80))]
    return S + letohrad_veranda(rot, 0.05, 1.05, y0 - 0.03) + apron(rot, y0, y1, (168, 162, 156), (194, 192, 186))


def letohrad_wing(rot, snow):
    """Letohrad, a piece of the long two-storey row with a small gabled block in it"""
    y0, y1 = 0.28, 0.72
    roof, brown = sheet_metal(L_ROOF), (150, 84, 66)
    fl = ((m(1.2), m(2.9)), (m(4.7), m(6.2)))
    S = block(rot, snow, -0.1, 1.1, y0, y1, m(7.2), L_WHITE, roof, trim=(250, 250, 250), glass=PANE, floors=fl, xs=(0.08, 0.20, 0.82, 0.94), nside=0,
              w=0.050, socle=(120, 122, 126), socle_z=m(0.8), rise=m(2.4), over=0.025, cornice=brown)
    S += block(rot, snow, 0.32, 0.68, y0 - 0.02, y1 + 0.02, m(8.2), L_GREY, roof, trim=(250, 250, 250), glass=PANE, floors=fl + ((m(7.4), m(8.6)),),
               xs=(0.42, 0.58), nside=0, w=0.050, socle=(120, 122, 126), socle_z=m(0.8), bands=((0, m(3.8), L_WHITE),), shape="y", rise=m(2.6), over=0.03)
    return S + letohrad_veranda(rot, -0.05, 1.05, y0 - 0.02) + apron(rot, y0, y1, (168, 162, 156), (194, 192, 186))


# ----------------------------------------------------------------- Hlinsko
def hlinsko(rot, snow):
    """Hlinsko v Čechách after its rebuilding of 2025-26: plain cream-beige, three storeys, two
    gabled ends with light grey timber trusses and a flat-eaved middle of three axes, blue-grey
    sheet roofs, the low dark veranda and the small glazed cube with the board on the platform
    (photos stanice Hlinsko v Čechách, July 2026; přestavba nádraží)"""
    c, roof, dark = (234, 222, 198), sheet_metal((104, 120, 138)), (74, 78, 84)
    y0, y1, H = 0.30, 0.72, m(9.0)
    fl = ((m(1.2), m(2.7)), (m(4.3), m(5.7)), (m(7.0), m(8.2)))
    S = block(rot, snow, 0.28, 0.72, y0, y1, H - m(0.4), c, roof, trim=dark, glass=PANE, floors=fl, xs=(0.38, 0.50, 0.62), nside=0, w=0.036, frame=0.005,
              rise=m(2.2), over=0.02, cornice=(120, 134, 150))

    def truss(cx):
        def f(ctx, out):
            s, z = np.abs(ctx.x - cx), ctx.z - H
            on = (np.abs(z - m(0.8)) < 0.7) | (s < 0.008) | (np.abs(z - m(0.8) - (0.10 - s) * 60) < 0.8)
            return paint(out, on & (np.abs(ctx.n[:, 1]) > 0.7), (176, 182, 186))
        return f
    for cx in (0.17, 0.83):
        S += block(rot, snow, cx - 0.13, cx + 0.13, y0 - 0.03, y1 + 0.03, H, c, roof, trim=dark, glass=PANE, floors=fl, xs=(cx,), nside=2, w=0.040,
                   frame=0.005, shape="y", rise=m(3.0), over=0.035, gable=truss(cx))
    S += track_roof(rot, 0.10, 0.96, y0 - 0.03, m(3.7), depth=0.14, sheet=(78, 82, 88), post=(110, 116, 122), n=5, drop=1.0)

    def cube(ctx):
        out = flat(c, 4)(ctx)
        g = wall(ctx) & (ctx.z > m(0.6)) & (ctx.z < m(2.7))
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        return paint(out, g & (np.mod(s, 0.05) > 0.014), (112, 126, 134))
    S += [rot.solid(box(0.02, 0.16, y0 - 0.17, y0 - 0.03, 0, m(3.9)), mat=cube, snow=True), track_board(rot, 0.025, 0.155, y0 - 0.171, m(2.9), m(3.7)),
          board(rot, 0.42, 0.58, y1 + 0.001, m(3.0), m(3.8))]
    return S + apron(rot, y0, y1, (156, 158, 154), (180, 178, 172))


# ----------------------------------------------------------------- Chrudim
CR_YEL, CR_ROOF, CR_WIN = (242, 200, 86), (92, 72, 64), (188, 106, 56)


def _chrudim(rot, snow, hall):
    y0, y1, H = 0.24, 0.62, m(6.8)
    S = block(rot, snow, -0.1, 1.1, y0, y1, H, CR_YEL, tiles(CR_ROOF, dark=0.84), trim=CR_WIN, glass=(104, 96, 92),
              floors=((m(1.1), m(3.0)), (m(4.4), m(5.9))), xs=row(5), nside=0, w=0.062, socle=(150, 148, 146), socle_z=m(0.7),
              bands=((m(3.7), m(4.0), (250, 222, 140)),), rise=m(4.4), over=0.028)
    for x in ((0.16, 0.82) if hall else (0.30, 0.70)):
        S.append(chimney(rot, x, 0.42, H + m(3.0), H + m(5.8), (188, 90, 66)))
    S += track_roof(rot, -0.05, 1.05, y0, m(4.4), depth=0.15, sheet=(120, 104, 94), post=(42, 58, 132), n=4, drop=1.4)
    if hall:
        S += block(rot, snow, 0.36, 0.64, y1 - 0.18, y1 + 0.012, H + m(0.4), CR_YEL, tiles(CR_ROOF, dark=0.84), trim=CR_WIN, glass=(104, 96, 92),
                   floors=((m(4.4), m(5.9)), (m(7.3), m(8.1))), xs=(0.46, 0.54), nside=0, w=0.040, shape="y", rise=m(2.4), over=0.02, back=False,
                   doors=((0.5, 0.10, m(2.8)),))
        S.append(board(rot, 0.40, 0.60, y1 + 0.013, m(3.1), m(3.9), (24, 40, 92)))
        # the free canopy: a glass wing on a light truss, white columns, the letters
        def wing(p):
            u = np.clip((p[0] / TW - 0.5) / 0.46, -1.3, 1.3)
            z = p[2] / ZW - (m(4.6) - m(1.0) * u * u)
            return np.maximum(sd_box(p, (0.04, y1 + 0.10, m(2.6)), (0.96, y1 + 0.30, m(5.4))), (np.abs(z) - 0.7) * ZW * 0.8)

        def lattice(ctx):
            on = (np.mod(ctx.x, 0.035) < 0.010) | (np.mod(ctx.y, 0.05) < 0.010)
            return np.where(on[:, None], np.array((150, 158, 160), float), np.array((176, 200, 200), float))
        S.append(rot.solid(wing, mat=lattice, glass=0.25))
        for x in (0.20, 0.50, 0.80):
            S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, y1 + 0.20, 0.016, 0, m(4.0)), (238, 238, 234)))
        S.append(letters(rot, 0.30, 0.66, y1 + 0.305, m(4.4), m(5.8), (246, 248, 248), pitch=0.0514, duty=0.70))
    return S + apron(rot, y0, y1, (156, 146, 136), (150, 130, 116))


def chrudim_hall(rot, snow):
    """Chrudim, the middle of the long yellow building with the small gable, and before it the free
    canopy curved like a wing, glass on a light steel truss and thick white columns, with the white
    letters CHRUDIM; the roof on dark blue posts along the tracks (photos nádraží (1), (2), May 2026)"""
    return _chrudim(rot, snow, True)


def chrudim_wing(rot, snow):
    """Chrudim, a piece of the long yellow building"""
    return _chrudim(rot, snow, False)


# ----------------------------------------------------------------- Svitavy bus station
def svitavy_icom(rot, snow):
    """Svitavy, the bus station building of ICOM transport after 2017: two smooth white blocks of
    different height, royal blue windows, doors and thin canopies, the blue sign ICOM transport on the
    higher one and blue letters AUTOBUSOVÉ NÁDRAŽÍ SVITAVY on the lower (photo Svitavy, aŭtobusa
    stacidomo, 4, 2021)"""
    white, blue = (244, 244, 244), (38, 74, 178)
    grey = flat((150, 150, 146))
    y0, y1 = 0.26, 0.70
    up, down = (m(4.6), m(6.2)), (m(0.5), m(2.7))
    S = block(rot, snow, 0.04, 0.48, y0, y1, m(7.6), white, grey, trim=blue, glass=PANE, floors=(up, down), xs=(0.12, 0.22, 0.32, 0.42), nside=2,
              w=0.050, frame=0.006, shape="flat", doors=((0.32, 0.05, m(2.6)),), door=blue)
    S += block(rot, snow, 0.48, 0.96, y0, y1 - 0.03, m(6.8), white, grey, trim=blue, glass=PANE, floors=((m(4.4), m(5.7)), down),
               xs=(0.55, 0.63, 0.71, 0.79, 0.87), nside=2, w=0.042, frame=0.006, shape="flat", doors=((0.55, 0.07, m(2.7)),), door=blue)
    for x0, x1, y in ((0.28, 0.37, y1), (0.50, 0.68, y1 - 0.03), (0.76, 0.90, y1 - 0.03)):
        S.append(rot.solid(box(x0, x1, y, y + 0.06, m(3.0), m(3.3)), blue, snow=True))
    S += [board(rot, 0.10, 0.30, y1 + 0.001, m(6.5), m(7.3), blue), letters(rot, 0.51, 0.93, y1 - 0.024, m(3.4), m(4.2), blue, pitch=0.0156, duty=0.64)]
    return S + apron(rot, y0, y1, (166, 162, 156), (166, 162, 156))


MODELS = {"pak_" + k: v for k, v in dict(
    pardubice_wing=pardubice_wing, pardubice_hall=pardubice_hall, pardubice_tower=pardubice_tower,
    trebova_hall=trebova_hall, trebova_wing=trebova_wing, trebova_pavilion=trebova_pavilion,
    chocen_block=chocen_block, chocen_wing=chocen_wing, chocen_end=chocen_end, usti_main=usti_main, usti_wing=usti_wing,
    mesto_tower=mesto_tower, mesto_wing=mesto_wing, mesto_garden=mesto_garden,
    svitavy_wing=svitavy_wing, svitavy_hall=svitavy_hall, svitavy_end=svitavy_end, brandys_main=brandys_main, brandys_hall=brandys_hall,
    prelouc=prelouc, dlouha_trebova=dlouha_trebova, lanskroun=lanskroun, rudoltice=rudoltice, letohrad_main=letohrad_main,
    letohrad_wing=letohrad_wing, hlinsko=hlinsko, chrudim_hall=chrudim_hall, chrudim_wing=chrudim_wing,
    svitavy_icom=svitavy_icom).items()}

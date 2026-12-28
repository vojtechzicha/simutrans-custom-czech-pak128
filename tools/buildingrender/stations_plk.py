"""Station buildings of the Plzeňský kraj (group StationsPLK) as 1x1 station extensions, on stationkit.py. Frame of stations.py:
x along the track, street front at large y, platforms at small y; seen from the street the small x is on the left. Long buildings
are pieces in a row; the order is at the top of station.yaml.

After the list of the Plzeň timetable session of 2026-12-22 (stations_rail.md in its registers folder), the Wikimedia Commons
photographs named per model and the kraj's presentation of September 2025 (Plzeň hl.n. from the air, Klatovy).
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stationkit import apron, block, board, capsule, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_hkk import A0, A1, boards, chain, corners, doors, wall
from stations_msk import bricks, stripes
from stations_olk import arches, flat_roof
from stations_pak import cone, track_board
from stations_regular import attic, end_gables, middle_gable, planks, side_attic, twin_gables
from stations_regular import _roofs as RR
from stations_zlk import roof_solid
from village import flat, gable_prism, gable_roof, hip_prism, m, pyramid, season_snow, sd_ellipsoid, sheet_metal, tiles

PANE, WHITE = (84, 98, 112), (246, 246, 242)
STREET, TRACK = (164, 162, 158), (170, 164, 156)
ORANGE, REDT, WINE, BROWNT, DARK = tiles((188, 92, 58)), tiles((168, 66, 52)), tiles((124, 50, 46)), tiles((104, 78, 68)), tiles((78, 78, 84))

# ----------------------------------------------------------------- Plzeň hl.n.
P_SAND, P_LIGHT, P_COPPER, P_DOME = (236, 206, 148), (248, 228, 182), (112, 76, 58), (118, 196, 176)
P_TEAL = (30, 110, 98)


def _scales(xc, yc, ribs, half):
    """the dome's scales with copper ribs running up to its top"""
    def mat(ctx):
        out = flat(P_DOME, 10)(ctx)
        out = np.where((np.mod(ctx.z + 0.8 * np.floor((ctx.x + ctx.y) / 0.012), 1.7) < 0.45)[:, None], out - 20, out)
        ang = np.arctan2(ctx.y - yc, ctx.x - xc)
        d = np.hypot(ctx.x - xc, ctx.y - yc)
        step = 2 * np.pi / ribs
        near = np.abs(np.mod(ang + step / 2, step) - step / 2) * np.maximum(d, 0.02) < half
        return paint(out, near, P_COPPER)
    return mat


def _balcony(rot, x0, x1, y):
    """the balcony over the street with its teal railing and the flat glass canopy on teal posts above it"""
    S = [rot.solid(box(x0, x1, y, y + 0.090, m(3.0), m(3.5)), (226, 214, 190), snow=True),
         rot.solid(box(x0, x1, y + 0.012, y + 0.088, m(6.4), m(6.75)), (156, 178, 176), snow=True)]

    def rail(ctx):
        on = (np.mod(ctx.x, 0.020) < 0.010) | (np.abs(ctx.z - m(4.4)) < 0.5)
        return np.where(on[:, None], np.array(P_TEAL, float), np.array((116, 152, 140), float))
    S.append(rot.solid(box(x0, x1, y + 0.082, y + 0.088, m(3.5), m(4.5)), mat=rail))
    n = max(1, int(round((x1 - x0) / 0.17)))
    for x in row(n, x0, x1):
        S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, y + 0.080, 0.006, 0, m(6.4)), P_TEAL))
    return S


def _p_wall(xs, w, upper=True):
    f = [arches(xs, w, m(0.5), m(2.2), (92, 66, 50), P_LIGHT, 1), arches(xs, w, m(4.0), m(5.4), (92, 66, 50), P_LIGHT, 1), stripes(-1, 2, 0, m(3.2), P_SAND, m(0.5), 18)]
    if upper:
        f += [arches(xs, w * 0.9, m(7.6), m(9.0), (96, 104, 116), P_LIGHT, 1), arches(xs, w * 0.9, m(7.6), m(9.0), (96, 104, 116), P_LIGHT, -1)]
    return chain(*f, arches(xs, w, m(1.0), m(2.6), (92, 66, 50), P_LIGHT, -1))


def plzen_dome(rot, snow):
    """Plzeň hl.n., the middle: the huge oval dome of light turquoise scales with dark copper ribs, a brown lantern under a green tent roof, the flat
    gable over the three-part arched window, the balcony and the canopy with the clock and the letters (photos Plzeň hlavní nádraží 2026; Plzeň
    hlavní nádraží, hlavní vchod 2026; the kraj's aerial view)"""
    y0, y1, H, xc, yc = 0.20, 0.74, m(10.2), 0.5, 0.46

    def front(ctx):
        out = flat(P_SAND, 6)(ctx)
        out = _p_wall((0.09, 0.19, 0.81, 0.91), 0.045)(ctx, out)
        f = seen(ctx)
        zc = m(7.8)
        d = np.hypot((ctx.x - xc) * TW, (ctx.z - zc) * ZW) / TW
        big = f & (np.abs(ctx.x - xc) < 0.135) & (((ctx.z > m(6.9)) & (ctx.z < zc)) | ((ctx.z >= zc) & (d < 0.135)))
        rim = f & (np.abs(ctx.x - xc) < 0.155) & (((ctx.z > m(6.9)) & (ctx.z < zc)) | ((ctx.z >= zc) & (d < 0.155)))
        out = paint(paint(out, rim, P_LIGHT), big, (86, 96, 110))
        out = paint(out, big & ((np.abs(np.abs(ctx.x - xc) - 0.050) < 0.009) | (np.mod(ctx.z, m(0.9)) < 0.3)), (150, 120, 92))
        return paint(out, wall(ctx) & (np.abs(ctx.z - m(9.9)) < m(0.3)), P_LIGHT)

    def attic_(p):
        k = np.abs(p[0] / TW - xc)
        return np.maximum(sd_box(p, (0.28, y1 - 0.06, H - 1), (0.72, y1 + 0.010, H + m(2.4))), (p[2] / ZW - H - m(0.3) - m(2.0) * np.clip(1 - k / 0.22, 0, 1)) * 0.6)

    def am(ctx):
        out = flat(P_LIGHT, 5)(ctx)
        return paint(out, seen(ctx) & (np.hypot((ctx.x - xc) * TW, (ctx.z - H - m(0.9)) * ZW) < 3.0), (206, 170, 110))
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=front), gutter(rot, A0, A1, y0 - 0.010, y1 + 0.010, H, m(0.35), P_LIGHT), rot.solid(attic_, mat=am)]
    zb = H + m(0.3)
    S.append(rot.solid(lambda p: np.maximum(sd_ellipsoid(p, xc, yc, zb, 0.455, 0.275, m(8.4)), (zb - p[2] / ZW) * ZW), mat=season_snow(_scales(xc, yc, 12, 0.012), snow, 0.6)))
    top = zb + m(7.9)

    def lant(ctx):
        out = flat(P_COPPER, 6)(ctx)
        return paint(out, wall(ctx) & (np.mod(ctx.x + ctx.y, 0.022) < 0.010) & (np.abs(ctx.z - top - m(0.9)) < m(0.55)), (64, 46, 40))
    S += [rot.solid(box(xc - 0.105, xc + 0.105, yc - 0.065, yc + 0.065, top - m(0.8), top + m(1.6)), mat=lant), gutter(rot, xc - 0.118, xc + 0.118, yc - 0.078, yc + 0.078, top + m(1.6), m(0.3), P_COPPER),
          rot.solid(hip_prism(xc - 0.100, xc + 0.100, yc - 0.060, yc + 0.060, top + m(1.9), top + m(3.2), 0.08), (70, 130, 116), snow=True),
          capsule(rot, (xc, yc, top + m(3.0)), (xc, yc, top + m(4.6)), 0.5, (56, 96, 88))]
    S += _balcony(rot, A0, A1, y1)
    S.append(letters(rot, 0.18, 0.82, y1 + 0.090, m(6.8), m(7.7), (236, 236, 232), 0.030))
    S.append(rot.solid(lambda p: np.maximum(np.hypot(p[0] - xc * TW, p[2] - m(8.1) * ZW) - 3.6, np.abs(p[1] - (y1 + 0.02) * TW) - 1.2), (240, 240, 236)))
    S += track_roof(rot, A0, A1, y0, m(4.6), depth=0.13, sheet=(150, 154, 156), post=P_TEAL, n=5, drop=0.6)
    return S + apron(rot, y0, y1, STREET, TRACK)


def plzen_tower(rot, snow):
    """Plzeň hl.n., the corner tower on either side of the dome: a square block of sand-coloured plaster with a small turquoise dome, copper ribs and
    a thin pole, a one-storey wing beside it with a row of green-framed attic windows"""
    y0, y1, H, xc, yc, h = 0.20, 0.78, m(11.4), 0.5, 0.56, 0.20

    def t(ctx):
        out = flat(P_SAND, 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - xc, ctx.y - yc)
        w = wall(ctx)
        for z0, z1, hw, c in ((0.6, 2.6, 0.030, (92, 66, 50)), (4.0, 5.8, 0.030, (92, 66, 50)), (7.2, 9.2, 0.034, (96, 74, 62))):
            for e in (-0.09, 0.09):
                on = w & (np.abs(s - e) < hw)
                out = paint(out, on & (np.abs(ctx.z - m((z0 + z1) / 2)) < m((z1 - z0) / 2 + 0.25)) | (w & (np.abs(s - e) < hw + 0.012) & (np.abs(ctx.z - m((z0 + z1) / 2)) < m((z1 - z0) / 2 + 0.2))), P_LIGHT)
                out = paint(out, on & (ctx.z > m(z0)) & (ctx.z < m(z1)), c)
        out = stripes(-1, 2, 0, m(3.2), P_SAND, m(0.5), 18)(ctx, out)
        out = paint(out, w & (np.abs(np.abs(s) - h + 0.016) < 0.012) & (ctx.z > m(6.6)), P_LIGHT)
        return paint(out, w & ((np.abs(ctx.z - m(6.6)) < 1.0) | (np.abs(ctx.z - m(10.6)) < 1.2)), P_LIGHT)
    S = [rot.solid(box(xc - h, xc + h, yc - h, yc + h, 0, H), mat=t), gutter(rot, xc - h - 0.014, xc + h + 0.014, yc - h - 0.014, yc + h + 0.014, H, m(0.45), P_LIGHT),
         rot.solid(lambda p: np.maximum(sd_ellipsoid(p, xc, yc, H + m(0.4), h - 0.015, h - 0.015, m(4.6)), (H + m(0.4) - p[2] / ZW) * ZW), mat=season_snow(_scales(xc, yc, 8, 0.010), snow, 0.6)),
         rot.solid(lambda p: sd_cyl_z(p, xc, yc, 0.024, H + m(4.6), H + m(5.8)), P_COPPER), capsule(rot, (xc, yc, H + m(5.6)), (xc, yc, H + m(8.4)), 0.4, (92, 100, 100))]
    for a in (-1, 1):                                    # small finials on the corners
        for b in (-1, 1):
            S.append(rot.solid(lambda p, a=a, b=b: sd_cyl_z(p, xc + a * (h - 0.016), yc + b * (h - 0.016), 0.014, H, H + m(1.3)), P_LIGHT))

    def low(ctx):
        out = _p_wall(row(6), 0.05, False)(ctx, flat(P_SAND, 6)(ctx))
        at = wall(ctx) & (ctx.z > m(5.2)) & (ctx.z < m(6.4)) & (np.mod(ctx.x, 0.10) > 0.024) & (np.abs(ctx.n[:, 1]) > 0.7)
        return paint(out, at, (74, 110, 104))
    S += [rot.solid(box(A0, A1, y0, 0.70, 0, m(6.9)), mat=low), gutter(rot, A0, A1, y0 - 0.01, 0.71, m(6.9), m(0.3), P_LIGHT), rot.solid(hip_prism(A0, A1, y0, 0.70, m(7.1), m(8.4), 1.04), mat=season_snow(sheet_metal((132, 124, 118)), snow, 0.5))]
    S += _balcony(rot, A0, A1, y1)
    S += track_roof(rot, A0, A1, y0, m(4.6), depth=0.13, sheet=(150, 154, 156), post=P_TEAL, n=5, drop=0.6)
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Klatovy
K_CREAM, K_FIN = (224, 212, 178), (232, 224, 200)


def _klatovy_canopy(rot, x0, x1, y0=0.70, n=3):
    S = [rot.solid(box(x0, x1, y0, y0 + 0.16, m(3.5), m(4.0)), (228, 206, 138), snow=True)]
    for x in row(n, x0, x1):
        S.append(rot.solid(box(x - 0.010, x + 0.010, y0 + 0.125, y0 + 0.145, 0, m(3.5)), (110, 62, 52)))
    return S


def klatovy_hall(rot, snow):
    """Klatovy, the hall of 1959 (Josef Danda): a row of narrow upright concrete fins with glass between them under a low hipped orange-red tiled roof,
    the thin flat cream canopy along the whole front, glass doors between brown-red pillars (photos Klatovy nadrazi; Klatovy, nádraží (001); the kraj's
    presentation)"""
    y0, y1, H = 0.26, 0.70, m(9.6)

    def w(ctx):
        out = flat(K_CREAM, 5)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        fin = ns & (ctx.z > m(4.3)) & (ctx.z < m(8.6))
        out = paint(out, fin & (np.mod(ctx.x, 0.050) < 0.028), (74, 82, 88))
        out = paint(out, fin & (np.mod(ctx.x, 0.050) >= 0.028), K_FIN)
        g = ns & (ctx.z < m(3.2))
        out = paint(out, g, (70, 80, 86))
        return paint(out, g & (np.mod(ctx.x, 0.125) < 0.030), (124, 66, 54))
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=w), gutter(rot, A0, A1, y0 - 0.016, y1 + 0.016, H, m(0.4), K_FIN), roof_solid(rot, snow, A0, A1, y0 - 0.02, y1 + 0.02, H + m(0.4), m(2.8), ORANGE)]
    S += _klatovy_canopy(rot, A0, A1)
    S.append(board(rot, 0.36, 0.64, 0.862, m(4.0), m(4.9)))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.14, sheet=(216, 196, 134), post=(110, 62, 52), n=3, drop=0.0)
    return S + apron(rot, y0, y1, STREET, TRACK)


def _klatovy_end(left):
    def model(rot, snow):
        """Klatovy, the slightly lower block at the end of the hall: upright grooves, a square dark clock, the hipped end of the tiled roof behind it, a side
        wall of cream-yellow brick tiles"""
        y0, y1, H = 0.26, 0.70, m(9.0)
        f = (lambda x: 1 - x) if left else (lambda x: x)
        a, b = sorted((f(A0), f(0.62)))
        c, d = sorted((f(0.62), f(0.94)))

        def w(ctx):
            out = flat(K_CREAM, 5)(ctx)
            ns = np.abs(ctx.n[:, 1]) > 0.7
            out = np.where((ns & (np.mod(ctx.x, 0.024) < 0.007) & (ctx.z > m(4.2)))[:, None], out - 26, out)
            out = paint(out, ns & (np.abs(ctx.x - f(0.78)) < 0.052) & (np.abs(ctx.z - m(7.0)) < m(1.1)), (46, 48, 52))
            out = paint(out, ns & (np.hypot((ctx.x - f(0.78)) * TW, (ctx.z - m(7.0)) * ZW) < 3.2), (206, 206, 200))
            s = (np.abs(ctx.n[:, 0]) > 0.7) & (((ctx.z > m(1.0)) & (ctx.z < m(3.0))) | ((ctx.z > m(5.4)) & (ctx.z < m(7.4)))) & (np.mod(ctx.y - 0.28, 0.08) > 0.030)
            return paint(out, s, (84, 90, 96))

        def hall(ctx):
            out = flat(K_CREAM, 5)(ctx)
            ns = np.abs(ctx.n[:, 1]) > 0.7
            fin = ns & (ctx.z > m(4.3)) & (ctx.z < m(8.6))
            out = paint(out, fin & (np.mod(ctx.x, 0.050) < 0.028), (74, 82, 88))
            g = ns & (ctx.z < m(3.2))
            return paint(paint(out, g, (70, 80, 86)), g & (np.mod(ctx.x, 0.125) < 0.030), (124, 66, 54))
        S = [rot.solid(box(a, b, y0, y1, 0, m(9.6)), mat=hall), gutter(rot, a, b, y0 - 0.016, y1 + 0.016, m(9.6), m(0.4), K_FIN), rot.solid(box(c, d, y0 + 0.02, y1 + 0.02, 0, H), mat=w),
             gutter(rot, c, d, y0 + 0.01, y1 + 0.03, H, m(0.35), K_FIN), flat_roof(rot, c, d, y0 + 0.02, y1 + 0.02, H + m(0.3), (150, 144, 136)),
             roof_solid(rot, snow, a, b, y0 - 0.02, y1 + 0.02, m(10.0), m(2.8), ORANGE, left, not left, 0.24)]
        S += _klatovy_canopy(rot, A0, A1)
        S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.14, sheet=(216, 196, 134), post=(110, 62, 52), n=3, drop=0.0)
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def klatovy_walk(rot, snow):
    """Klatovy, the canopy that runs on beside the building as an open covered walk on dark brown pillars"""
    S = _klatovy_canopy(rot, A0, A1, 0.56, 3)
    S.append(rot.solid(box(A0, A1, 0.58, 0.60, 0, m(1.0)), (150, 100, 78)))
    return S + apron(rot, 0.30, 0.56, STREET, TRACK)


# ----------------------------------------------------------------- Domažlice
D_CREAM, D_YEL, D_ORA, D_GREY = (240, 232, 206), (240, 206, 122), (226, 116, 60), (92, 96, 102)


def domazlice_cream(rot, snow):
    """Domažlice, the two-storey cream wing with its hipped red tiled roof (photo Železniční stanice Domažlice (říjen 2026))"""
    S = block(rot, snow, 0.05, A1, 0.32, 0.68, m(6.8), D_CREAM, REDT, trim=(188, 150, 110), glass=PANE, floors=((m(1.0), m(2.6)), (m(4.2), m(5.7))), n=5, nside=2, w=0.040, socle=(176, 170, 158),
              socle_z=m(0.6), shape=None, frame=0.004)
    S.append(roof_solid(rot, snow, 0.03, A1, 0.29, 0.71, m(6.8), m(3.0), REDT, True, False))
    S.append(rot.solid(box(0.30, 0.38, 0.46, 0.54, m(8), m(11.4)), (232, 222, 194), snow=True))
    return S + apron(rot, 0.32, 0.68, STREET, TRACK)


def _domazlice_yellow(gable_at):
    def model(rot, snow):
        """Domažlice, a yellow-ochre gabled front under bright red tiles with the grey sheet canopy on thin posts along the ground floor (photos Domažlice
        nádraží 2024; Železniční stanice Domažlice (říjen 2026))"""
        g0, g1 = gable_at
        S = block(rot, snow, A0, A1, 0.35, 0.65, m(5.2), D_CREAM, REDT, trim=(188, 150, 110), glass=PANE, floors=((m(1.0), m(2.7)),), n=6, nside=0, w=0.040, socle=(176, 170, 158), socle_z=m(0.6), shape=None, frame=0.004)
        S.append(roof_solid(rot, snow, A0, A1, 0.32, 0.68, m(5.2), m(3.2), REDT))
        S += block(rot, snow, g0, g1, 0.29, 0.71, m(6.8), D_YEL, REDT, trim=(196, 156, 96), glass=PANE, floors=((m(1.0), m(2.7)), (m(4.3), m(5.9))), n=2, nside=0, w=0.042, socle=(176, 170, 158), socle_z=m(0.6),
                   shape="y", rise=m(3.2), over=0.030, frame=0.004, extra=attic((g0 + g1) / 2, m(7.8), w=0.030))
        S += track_roof(rot, A0, A1, 0.29, m(3.7), depth=0.17, sheet=(126, 130, 132), post=(160, 164, 166), n=5, drop=0.7)
        return S + apron(rot, 0.29, 0.71, STREET, TRACK)
    return model


def domazlice_orange(rot, snow):
    """Domažlice, the modern orange block with a flat dark grey roof sticking far out, grey window bands, standing on square light pillars, the big blue
    board (photos Domažlice nádraží 2024; Nádraží Domažlice, zvenku)"""
    x0, x1, y0, y1, z0, H = 0.12, 0.88, 0.20, 0.76, m(3.6), m(11.0)

    def w(ctx):
        out = flat(D_ORA, 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        for a, b in ((5.4, 7.0), (8.4, 10.2)):
            band = wall(ctx) & (ctx.z > m(a - 0.35)) & (ctx.z < m(b + 0.35)) & (np.minimum(np.abs(s - 0.18), np.abs(s - 0.82)) > 0.0) & (s > 0.22) & (s < 0.80)
            out = paint(out, band, D_GREY)
            out = paint(out, band & (ctx.z > m(a)) & (ctx.z < m(b)) & (np.mod(s - 0.22, 0.095) > 0.030), (58, 66, 76))
        return out
    S = [rot.solid(box(x0, x1, y0, y1, z0, H), mat=w), rot.solid(box(0.20, 0.80, 0.32, 0.64, 0, z0), (206, 104, 56)), rot.solid(box(x0 - 0.06, x1 + 0.06, y0 - 0.08, y1 + 0.05, H, H + m(0.45)), (84, 88, 94), snow=True)]
    for x in (0.16, 0.33, 0.50, 0.67, 0.84):
        for y in (y0 + 0.025, y1 - 0.025):
            S.append(rot.solid(box(x - 0.020, x + 0.020, y - 0.020, y + 0.020, 0, z0), (184, 198, 210)))
    S += [track_board(rot, 0.32, 0.62, y0 - 0.001, m(4.1), m(5.0)), board(rot, 0.36, 0.64, y1 + 0.001, m(4.1), m(5.0))]
    S += block(rot, snow, A0, x0, 0.35, 0.65, m(5.2), D_CREAM, REDT, floors=(), n=1, nside=0, shape=None) + [roof_solid(rot, snow, A0, x0, 0.32, 0.68, m(5.2), m(3.2), REDT)]
    S += block(rot, snow, x1, A1, 0.35, 0.65, m(5.2), D_CREAM, DARK, floors=(), n=1, nside=0, shape=None) + [roof_solid(rot, snow, x1, A1, 0.32, 0.68, m(5.2), m(3.2), DARK)]
    return S + apron(rot, 0.24, 0.74, STREET, TRACK)


def domazlice_white(rot, snow):
    """Domažlice, the old white wing on the right with a grey roof and a brown timber canopy"""
    S = block(rot, snow, A0, 0.94, 0.33, 0.67, m(6.4), (238, 238, 234), DARK, trim=(204, 204, 200), glass=PANE, floors=((m(1.0), m(2.6)), (m(4.1), m(5.5))), n=5, nside=2, w=0.040, socle=(150, 142, 132),
              socle_z=m(0.9), shape=None)
    S.append(roof_solid(rot, snow, A0, 0.96, 0.30, 0.70, m(6.4), m(2.8), tiles((132, 134, 138)), False, True))
    S += track_roof(rot, A0, 0.94, 0.33, m(3.9), depth=0.15, sheet=(120, 124, 128), post=(112, 78, 58), n=4, drop=0.8)
    return S + apron(rot, 0.33, 0.67, STREET, TRACK)


# ----------------------------------------------------------------- Rokycany
R_SAL, R_BRICK = (240, 186, 138), (150, 66, 52)


def rokycany_tower(rot, snow):
    """Rokycany, the stepped block of the 1920s: three storeys, then four, then the square clock tower of five with a flat top and a white-blue clock on its
    corner, salmon-orange plaster with fields of dark red brick, small balconies, a cornice over every step (photos Railway Station Rokycany 309 A;
    Rokycany, nádraží)"""
    y0, y1 = 0.30, 0.70

    def w(xs, zs, brick):
        def mat(ctx):
            out = flat(R_SAL, 6)(ctx)
            ns = np.abs(ctx.n[:, 1]) > 0.7
            s = np.where(ns, ctx.x, ctx.y)
            for x0_, x1_, z0_, z1_ in brick:
                f = ns & (ctx.x > x0_) & (ctx.x < x1_) & (ctx.z > z0_) & (ctx.z < z1_)
                out = np.where(f[:, None], bricks(R_BRICK)(ctx, np.tile(np.array(R_BRICK, float), (ctx.z.size, 1))), out)
            for c in xs:
                for z in zs:
                    on = wall(ctx) & (np.abs(s - c) < 0.026) & (ctx.z > z) & (ctx.z < z + m(1.6))
                    out = paint(paint(out, wall(ctx) & (np.abs(s - c) < 0.032) & (ctx.z > z - 0.6) & (ctx.z < z + m(1.7)), (232, 236, 240)), on, (92, 112, 140))
            return paint(out, wall(ctx) & (ctx.z < m(0.9)), (112, 74, 60))
        return mat
    zs = (m(1.2), m(4.5), m(7.8), m(11.1), m(14.0))
    S = []
    for xa, xb, ya, yb, H, xs, n, br in ((A0, 0.36, y0 + 0.02, y1, m(10.6), (0.08, 0.17, 0.27), 3, ((0.12, 0.22, m(3.9), m(9.8)),)),
                                         (0.58, 0.96, y0, y1 - 0.01, m(10.0), (0.66, 0.75, 0.85), 3, ((0.70, 0.80, m(3.9), m(9.6)),)),
                                         (0.32, 0.64, y0 + 0.01, y1 + 0.03, m(16.4), (0.40, 0.49, 0.58), 5, ((0.35, 0.61, m(12.9), m(13.9)), (0.35, 0.61, m(15.7), m(16.4))))):
        S.append(rot.solid(box(xa, xb, ya, yb, 0, H), mat=w(xs, zs[:n], br)))
        S.append(gutter(rot, xa - 0.018, xb + 0.018, ya - 0.018, yb + 0.018, H, m(0.4), (150, 78, 62)))
        S.append(flat_roof(rot, xa, xb, ya, yb, H + m(0.3), (120, 112, 106)))
    for x, z in ((0.17, m(4.3)), (0.17, m(7.6)), (0.75, m(4.3)), (0.75, m(7.6))):          # small balconies
        S.append(rot.solid(box(x - 0.055, x + 0.055, y1, y1 + 0.045, z - m(0.2), z), (232, 184, 142)))
        S.append(rot.solid(box(x - 0.055, x + 0.055, y1 + 0.040, y1 + 0.045, z, z + m(0.9)), (134, 76, 62)))
    for face, yy in (("S", y1 + 0.031), ("N", y0 + 0.009)):
        S.append(rot.solid(lambda p, yy=yy: np.maximum(np.hypot(p[0] - 0.40 * TW, p[2] - m(14.8) * ZW) - 4.2, np.abs(p[1] - yy * TW) - 0.8), (70, 120, 170)))
        S.append(rot.solid(lambda p, yy=yy: np.maximum(np.hypot(p[0] - 0.40 * TW, p[2] - m(14.8) * ZW) - 3.1, np.abs(p[1] - yy * TW) - 1.0), (244, 246, 246)))
    S += _rok_canopy(rot, A0, 0.60)
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.13, sheet=(116, 110, 108), post=(178, 176, 172), n=4, drop=0.4)
    return S + apron(rot, y0, y1, STREET, TRACK)


def _rok_canopy(rot, x0, x1):
    S = [rot.solid(box(x0, x1, 0.70, 0.83, m(3.2), m(3.75)), (238, 190, 146), snow=True)]
    for x in row(max(2, int(round((x1 - x0) * 6))), x0, x1):
        S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.812, 0.010, 0, m(3.2)), (236, 178, 130)))
    return S


def _rokycany_hall(end):
    def model(rot, snow):
        """Rokycany, the long low hall: a dark grey tiled roof with red chimneys, brown timber windows between brick pillars, the deep flat canopy on round salmon
        columns (photos Railway Station Rokycany 309 A; Rokycany, nádraží, budova, z nástupiště)"""
        x0 = 0.05 if end else A0

        def ex(ctx, out):
            ns = np.abs(ctx.n[:, 1]) > 0.7
            p = ns & (np.mod(ctx.x, 0.125) < 0.030) & (ctx.z < m(4.0))
            return np.where(p[:, None], bricks(R_BRICK)(ctx, np.tile(np.array(R_BRICK, float), (ctx.z.size, 1))), out)
        S = block(rot, snow, x0, A1, 0.32, 0.70, m(4.6), R_SAL, DARK, trim=(214, 160, 116), glass=(98, 70, 54), floors=((m(1.0), m(2.9)),), xs=[c + 0.015 for c in row(8)][1 if end else 0:], nside=2, w=0.062, socle=(112, 74, 60),
                  socle_z=m(0.9), shape=None, extra=ex)
        S.append(roof_solid(rot, snow, x0 - 0.02, A1, 0.29, 0.72, m(4.6), m(3.2), DARK, end, False))
        for x in (0.30, 0.62):
            S.append(chimney(rot, x, 0.51, m(6.6), m(8.8), (168, 78, 60), 0.020))
        S += _rok_canopy(rot, x0, A1)
        S.append(board(rot, 0.36, 0.64, 0.832, m(3.3), m(4.2)))
        S += track_roof(rot, x0, A1, 0.32, m(4.0), depth=0.15, sheet=(116, 110, 108), post=(178, 176, 172), n=4, drop=0.4)
        return S + apron(rot, 0.32, 0.70, STREET, TRACK)
    return model


# ----------------------------------------------------------------- Horšovský Týn
def horsovsky_tyn(rot, snow):
    """Horšovský Týn: peach-yellow walls with broad light blue bands and corner strips, two storeys and a low attic floor, a flat gable to the track, dark
    red tiles, the long veranda with a dark red roof on thin posts (photo Výpravní budova Horšovský Týn)"""
    Y, B, R = (244, 210, 134), (112, 146, 194), (112, 36, 40)
    fl = ((m(1.0), m(2.7)), (m(4.5), m(6.1)), (m(7.5), m(8.4)))
    H, y0, y1 = m(9.0), 0.34, 0.68
    bands = ((m(3.8), m(4.2), B), (m(6.8), m(7.2), B))
    S = block(rot, snow, 0.10, 0.86, y0, y1, H, Y, WINE, trim=WHITE, glass=PANE, floors=fl, xs=(0.18, 0.78), nside=2, w=0.044, socle=(150, 142, 132), socle_z=m(0.6), bands=bands, rise=m(2.8), over=0.034,
              frame=0.004, extra=corners(0.10, 0.86, B, 0.020, ya=y0, yb=y1))
    S += block(rot, snow, 0.28, 0.68, y0 - 0.03, y1 + 0.03, H, Y, WINE, trim=WHITE, glass=PANE, floors=fl, xs=(0.37, 0.48, 0.59), nside=0, w=0.040, socle=(150, 142, 132), socle_z=m(0.6), bands=bands, shape="y",
               rise=m(2.8), over=0.034, frame=0.004, extra=corners(0.28, 0.68, B, 0.016))
    S += block(rot, snow, 0.86, 0.985, y0 + 0.02, y1 - 0.02, m(3.6), Y, WINE, trim=WHITE, floors=((m(1.0), m(2.4)),), n=1, nside=0, w=0.05, rise=m(1.4), extra=corners(0.86, 0.985, B, 0.014))
    S += track_roof(rot, 0.02, 0.98, y0 - 0.03, m(4.2), depth=0.19, sheet=(120, 42, 44), post=R, n=6, drop=0.8)
    S.append(track_board(rot, 0.34, 0.62, y0 - 0.222, m(3.1), m(4.0)))
    S.append(chimney(rot, 0.74, 0.5, m(10), m(12.4), (170, 88, 70)))
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Plzeň-Jižní Předměstí
J_PEACH, J_RED, J_TRIM = (232, 188, 134), (166, 78, 58), (150, 84, 64)


def jizni_hall(rot, snow):
    """Plzeň-Jižní Předměstí (1921), the tall hall: peach walls over brick-red, brown-red corner strips and cornices, tall windows in threes, a brown sheet roof
    between ornamental gables with a square clock, the lower part over an open arcade of round arches along the platform (photos Plzeň-Jižní
    Předměstí; Plzen ZST Jizni Predmesti d)"""
    x0, x1, y0, y1, H = 0.06, A1, 0.36, 0.76, m(10.6)

    def w(ctx):
        out = flat(J_PEACH, 6)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        s = np.where(ns, ctx.x, ctx.y)
        wl = wall(ctx)
        for c in ((0.30, 0.54, 0.78) if True else ()):
            g = ns & (np.abs(ctx.x - c) < 0.070) & (ctx.z > m(4.6)) & (ctx.z < m(8.0))
            out = paint(out, ns & (np.abs(ctx.x - c) < 0.082) & (ctx.z > m(4.3)) & (ctx.z < m(8.5)), J_TRIM)
            out = paint(out, g & (np.mod(ctx.x - c + 0.070, 0.0467) > 0.010), (76, 82, 90))
        e = wl & ~ns & (np.abs(ctx.y - 0.56) < 0.07) & (ctx.z > m(4.6)) & (ctx.z < m(8.0))
        out = paint(out, e, (76, 82, 90))
        out = paint(out, wl & (ctx.z < m(3.6)), J_RED)
        out = paint(out, ns & (ctx.z < m(2.6)) & (np.abs(np.mod(ctx.x, 0.16) - 0.08) < 0.036), (92, 62, 50))
        q = wl & (np.minimum(np.abs(s - (x0 if True else 0)), 9) < 0.024) & (np.mod(ctx.z, m(0.9)) < m(0.6))
        out = paint(out, q & ns, J_TRIM)
        return paint(out, wl & ((np.abs(ctx.z - m(3.8)) < 1.0) | (np.abs(ctx.z - m(9.4)) < 1.4)), (244, 214, 170))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=w), gutter(rot, x0 - 0.02, x1, y0 - 0.02, y1 + 0.02, H, m(0.5), J_TRIM)]
    S.append(rot.solid(gable_prism(x0 + 0.03, x1, y0, y1, H + m(0.5), H + m(4.2), "x"), mat=season_snow(sheet_metal((134, 92, 72)), snow, 0.5)))

    def gable(p):
        yy, z = np.abs(p[1] / TW - 0.56), p[2] / ZW
        top = H + m(0.5) + m(1.4) + m(3.0) * np.clip(1 - yy / 0.17, 0, 1) * (yy < 0.17)
        return np.maximum(sd_box(p, (x0 - 0.005, y0 + 0.005, H), (x0 + 0.035, y1 - 0.005, H + m(5.4))), (z - top) * 0.45)

    def gm(ctx):
        out = flat((226, 184, 128), 6)(ctx)
        orn = (np.mod(ctx.y * 37 + ctx.z * 0.33, 1) < 0.28) & (ctx.z > H + m(1.0))
        out = paint(out, orn, (150, 96, 70))
        c = (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.y - 0.56) < 0.040) & (np.abs(ctx.z - H - m(2.2)) < m(0.85))
        out = paint(out, c, (242, 238, 226))
        return paint(out, c & ((np.abs(ctx.y - 0.56) < 0.005) | (np.abs(ctx.z - H - m(2.2)) < 0.4)), (60, 50, 46))
    S.append(rot.solid(gable, mat=gm))
    # the arcade with a storey of windows over it, along the platform
    ax0, ax1, ay0, ah = 0.20, A1, 0.19, m(7.0)

    def arc(ctx):
        out = flat(J_PEACH, 6)(ctx)
        n = seen(ctx, "N")
        u = np.mod(ctx.x - ax0, 0.137) - 0.0685
        hole = (np.abs(ctx.n[:, 1]) > 0.7) & (((ctx.z < m(2.3)) & (np.abs(u) < 0.052)) | (np.hypot(u * TW, (ctx.z - m(2.3)) * ZW) < 0.052 * TW))
        out = paint(out, wall(ctx) & (ctx.z < m(0.8)), J_TRIM)
        out = paint(out, hole, (74, 48, 42))
        win = n & (ctx.z > m(4.7)) & (ctx.z < m(6.0)) & (np.abs(np.mod(ctx.x - ax0, 0.0685) - 0.034) < 0.019)
        out = paint(out, win, (80, 86, 94))
        return paint(out, wall(ctx) & ((np.abs(ctx.z - m(4.1)) < 0.8) | (np.abs(ctx.z - m(6.6)) < 0.8)), J_TRIM)
    S += [rot.solid(box(ax0, ax1, ay0, y0 + 0.01, 0, ah), mat=arc), rot.solid(lambda p: np.maximum(sd_box(p, (ax0 - 0.015, ay0 - 0.02, ah), (ax1, y0 + 0.01, ah + m(1.8))), (p[2] / ZW - ah - m(1.7) * np.clip((p[1] / TW - ay0 + 0.02) / 0.18, 0, 1)) * ZW * 0.7),
                                                                              mat=season_snow(sheet_metal((134, 92, 72)), snow, 0.5))]
    for x in (0.34, 0.61, 0.88):
        S += block(rot, snow, x - 0.035, x + 0.035, ay0 + 0.02, ay0 + 0.12, ah + m(1.5), J_PEACH, sheet_metal((134, 92, 72)), floors=((ah + m(0.4), ah + m(1.2)),), n=1, nside=0, w=0.030, shape="y", rise=m(0.7), over=0.010)
    return S + apron(rot, ay0, y1, STREET, TRACK)


def jizni_wing(rot, snow):
    """Plzeň-Jižní Předměstí, the low two-storey wing with its own hipped brown roof and the letters PLZEŇ JIŽNÍ PŘEDMĚSTÍ"""
    H = m(6.4)

    def ex(ctx, out):
        out = paint(out, wall(ctx) & (ctx.z < m(3.0)) & (np.linalg.norm(out - np.array(J_PEACH, float), axis=1) < 24), J_RED)
        t = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.z - m(4.7)) < m(0.32)) & (np.abs(ctx.x - 0.52) < 0.20) & (np.mod(ctx.x, 0.022) < 0.014)
        return paint(out, t, (92, 54, 44))
    S = block(rot, snow, A0, 0.90, 0.30, 0.72, H, J_PEACH, sheet_metal((134, 92, 72)), trim=J_TRIM, glass=(84, 86, 92), floors=((m(0.9), m(2.4)), (m(3.9), m(5.4))), xs=(0.10, 0.22, 0.80), nside=3, w=0.046, socle=(120, 66, 54),
              socle_z=m(0.5), bands=((m(3.0), m(3.4), J_TRIM),), shape=None, cornice=J_TRIM, extra=ex)
    S.append(roof_solid(rot, snow, A0, 0.93, 0.27, 0.75, H, m(3.4), sheet_metal((134, 92, 72)), False, True, 0.26))
    S.append(chimney(rot, 0.40, 0.51, m(8.6), m(11.4), (190, 128, 90), 0.024))
    return S + apron(rot, 0.30, 0.72, STREET, TRACK)


# ----------------------------------------------------------------- Sušice
def susice(rot, snow):
    """Sušice: bright brick-red walls with yellow and white corner blocks, white windows, a plinth of pale granite, under the roof a whole band of yellow boards
    with dark red timber framing, clipped gables of the same boards, orange-red tiles, tall pale brick chimneys, the veranda on green posts to the track
    (photo Sušice, nádražní budova)"""
    B, Q, Y, T = (178, 52, 48), (238, 208, 128), (238, 200, 108), (108, 40, 40)
    fl = ((m(1.3), m(3.0)), (m(4.8), m(6.4)))
    H, y0, y1 = m(8.4), 0.32, 0.68

    def timber(ctx, out):
        out = flat(Y, 6)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = paint(out, (np.mod(s, 0.055) < 0.010) | (np.mod(ctx.z - H, m(1.3)) < 0.8), T)
        w = (np.abs(ctx.z - H - m(1.1)) < m(0.5)) & (np.abs(ctx.x - 0.5) < 0.036) & (np.abs(ctx.n[:, 1]) > 0.7)
        return paint(out, w, (232, 236, 238))

    def frieze(xa, xb):
        q = corners(xa, xb, Q, 0.018, m(0.9), m(7.1), y0, y1)

        def f(ctx, out):
            out = q(ctx, bricks(B, 8)(ctx, out))
            return np.where((wall(ctx) & (ctx.z > m(7.1)))[:, None], timber(ctx, out), out)
        return f
    S = block(rot, snow, 0.06, 0.94, y0, y1, H, B, ORANGE, trim=WHITE, glass=PANE, floors=fl, xs=(0.13, 0.24, 0.76, 0.87), nside=2, w=0.044, socle=(184, 180, 172), socle_z=m(0.9), bands=((m(3.8), m(4.1), (232, 226, 210)),),
              shape=None, extra=frieze(0.06, 0.94))
    S.append(roof_solid(rot, snow, 0.03, 0.97, y0 - 0.035, y1 + 0.035, H, m(3.4), ORANGE, True, True, 0.13, 0.45))
    S.append(rot.solid(gable_prism(0.064, 0.936, y0, y1, H - 0.2, H + m(1.9), "x"), mat=lambda ctx: timber(ctx, None)))
    S += block(rot, snow, 0.31, 0.69, y0 - 0.03, y1 + 0.05, H, B, ORANGE, trim=WHITE, glass=PANE, floors=fl, xs=(0.39, 0.50, 0.61), nside=0, w=0.044, socle=(184, 180, 172), socle_z=m(0.9), bands=((m(3.8), m(4.1), (232, 226, 210)),),
               shape="y", rise=m(3.0), over=0.036, gable=timber, extra=frieze(0.31, 0.69))
    for x in (0.24, 0.60, 0.80):
        S.append(chimney(rot, x, 0.50, m(9.6), m(12.6), (214, 186, 142), 0.022))
    S.append(board(rot, 0.41, 0.59, y1 + 0.051, m(3.7), m(4.5)))
    S += track_roof(rot, 0.02, 0.98, y0 - 0.03, m(4.2), depth=0.17, sheet=(120, 112, 106), post=(44, 98, 74), n=6, drop=0.7)
    return S + apron(rot, y0, y1 + 0.05, STREET, TRACK)


# ----------------------------------------------------------------- Horažďovice předměstí
def _horazdovice(end):
    def model(rot, snow):
        """Horažďovice předměstí: pale peach walls with white corner strips, brown-red tiles, gabled parts standing forward (the ones at the ends higher) with the name in
        dark brown letters, the grey sheet canopy on dark red posts along the whole house (photos Horažďovice předměstí, nádraží (1); Bahnhof
        Horazdovice predmesti1 2008-07-13)"""
        P, R = (244, 222, 182), (122, 30, 38)
        y0, y1 = 0.33, 0.68
        fl = ((m(1.0), m(2.7)), (m(4.4), m(6.0)))
        S = block(rot, snow, A0, A1, y0, y1, m(6.8), P, REDT, trim=WHITE, glass=PANE, floors=fl, n=6, nside=0, w=0.040, socle=(120, 112, 104), socle_z=m(0.7), shape=None, frame=0.004)
        S.append(roof_solid(rot, snow, A0, A1, y0 - 0.03, y1 + 0.03, m(6.8), m(2.6), WINE))
        G, xa, xb = (m(9.4), 0.18, 0.82) if end else (m(7.4), 0.30, 0.70)

        def name(ctx, out):
            out = corners(xa, xb, WHITE, 0.018)(ctx, out)
            z = m(7.6) if end else m(6.75)
            t = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.z - z) < m(0.34)) & (np.abs(ctx.x - 0.5) < 0.13) & (np.mod(ctx.x, 0.024) < 0.015)
            return paint(out, t, (84, 50, 42))
        S += block(rot, snow, xa, xb, y0 - 0.03, y1 + 0.03, G, P, WINE, trim=WHITE, glass=PANE, floors=fl, xs=(0.28, 0.50, 0.72) if end else (0.42, 0.58), nside=0, w=0.044, socle=(120, 112, 104), socle_z=m(0.7), shape="y",
                   rise=m(2.8), over=0.034, frame=0.004, extra=name, gable=attic(0.5, G + m(0.8)))
        S.append(chimney(rot, 0.88, 0.5, m(8), m(10.4), (172, 88, 68)))
        S += track_roof(rot, A0, A1, y0 - 0.03, m(4.0), depth=0.19, sheet=(140, 144, 148), post=R, n=5, drop=0.8)
        S.append(track_board(rot, 0.37, 0.63, y0 - 0.222, m(3.7), m(4.6)))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


# ----------------------------------------------------------------- Plzeň zastávka, Železná Ruda
def plzen_zastavka(rot, snow):
    """Plzeň zastávka: smooth white walls over a grey plinth, a cornice between the storeys, the tall orange-red hipped roof with a steep gable to the track, the big blue
    board on the end wall, on the street side the round turret with its pointed red roof (photos Plzen-zastavka; Plzeň zastávka, 2 and 3)"""
    W, H, y0, y1 = (236, 238, 238), m(7.6), 0.32, 0.70
    fl = ((m(1.0), m(3.0)), (m(5.0), m(6.6)))
    S = block(rot, snow, 0.10, 0.90, y0, y1, H, W, ORANGE, trim=(216, 220, 222), glass=(112, 78, 56), floors=fl, xs=(0.17, 0.26, 0.74, 0.83), nside=1, w=0.040, socle=(150, 154, 160), socle_z=m(0.9), bands=((m(3.9), m(4.4), (214, 218, 222)),),
              shape=None, cornice=(216, 220, 222), frame=0.005)
    S.append(roof_solid(rot, snow, 0.07, 0.93, y0 - 0.03, y1 + 0.03, H, m(4.4), ORANGE, True, True, 0.20))
    S += block(rot, snow, 0.34, 0.66, y0 - 0.02, y1 - 0.10, H, W, ORANGE, trim=(216, 220, 222), glass=(112, 78, 56), floors=fl, xs=(0.42, 0.50, 0.58), nside=0, w=0.038, socle=(150, 154, 160), socle_z=m(0.9),
               bands=((m(3.9), m(4.4), (214, 218, 222)),), shape="y", rise=m(5.0), over=0.022, frame=0.005, gable=attic(0.5, H + m(1.5), w=0.036, h=m(1.3)))
    S += [rot.solid(lambda p: sd_cyl_z(p, 0.16, y1, 0.075, 0, m(8.4)), mat=arches((), 0.1, 0, 1, W, W) and (lambda ctx: paint(paint(flat(W, 4)(ctx), wall(ctx) & (ctx.z < m(0.9)), (150, 154, 160)), wall(ctx) & (np.mod(np.arctan2(ctx.y - y1, ctx.x - 0.16), 0.9) < 0.34) & (((ctx.z > m(5.0)) & (ctx.z < m(6.8))) | ((ctx.z > m(1.2)) & (ctx.z < m(3.0)))), (112, 78, 56)))),
          cone(rot, 0.16, y1, 0.092, m(8.4), m(13.2), (176, 74, 52), 14), chimney(rot, 0.72, 0.50, m(10), m(13.4), (176, 92, 66), 0.022)]
    S.append(rot.solid(box(0.899, 0.906, 0.40, 0.62, m(5.4), m(6.4)), (31, 63, 148)))
    S.append(track_board(rot, 0.40, 0.60, y0 - 0.021, m(3.8), m(4.5)))
    S += block(rot, snow, 0.40, 0.72, y1 - 0.02, y1 + 0.09, m(3.8), W, ORANGE, trim=(216, 220, 222), floors=(), n=1, nside=0, rise=m(1.4), doors=((0.56, 0.07, m(2.6)),), door=(112, 36, 36))
    return S + apron(rot, y0, y1, STREET, (162, 156, 150))


def dormer(rot, snow, x, w, y0, y1, z0, z1, rise, col, roof, pane=(60, 66, 74), frame=(196, 200, 204)):
    """a small gabled dormer through a roof, seen on both sides"""
    def mat(ctx):
        out = flat(col, 5)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, ns & (np.abs(ctx.x - x) < w * 0.34) & (ctx.z > z0 + (z1 - z0) * 0.25) & (ctx.z < z1), frame)
        return paint(out, ns & (np.abs(ctx.x - x) < w * 0.24) & (ctx.z > z0 + (z1 - z0) * 0.34) & (ctx.z < z1 - 0.4), pane)
    return [rot.solid(box(x - w / 2, x + w / 2, y0, y1, z0, z1), mat=mat), rot.solid(gable_prism(x - w / 2 - 0.008, x + w / 2 + 0.008, y0 - 0.010, y1 + 0.010, z1, z1 + rise, "y"), mat=season_snow(roof, snow, 0.5))]


def _zr_mesto(part):
    def model(rot, snow):
        """Železná Ruda město: one long storey of pale mint walls under a dark slate and sheet mansard roof with a row of small pointed dormers, in the middle a second storey with white
        boards rising through the roof, the canopy on white cast-iron columns with low black railings along the track (photo Železná Ruda město
        (srpen 2024))"""
        M, H, y0, y1 = (216, 226, 200), m(4.2), 0.32, 0.70
        S = block(rot, snow, 0.06 if part == "l" else A0, 0.94 if part == "r" else A1, y0, y1, H, M, DARK, trim=(196, 204, 182), glass=(112, 66, 54), floors=((m(1.0), m(2.8)),), n=5, nside=2, w=0.050, socle=(150, 148, 140), socle_z=m(0.5),
                  shape=None, extra=doors((0.5,), 0.05, m(2.6), (128, 40, 40), "N"))
        xa, xb = (0.06 if part == "l" else A0), (0.94 if part == "r" else A1)

        def mans(p):
            x, y, z = p[0] / TW, p[1] / TW, p[2] / ZW
            t = np.clip((z - H) / m(2.6), 0, 1)
            ins = 0.030 * t
            d = np.maximum(np.maximum(xa - 0.02 + (ins if part == "l" else 0) - x, x - (xb + 0.02 - (ins if part == "r" else 0))), np.maximum(y0 - 0.02 + ins - y, y - (y1 + 0.02 - ins)))
            return np.maximum(d * TW * 0.9, np.maximum(H * ZW - p[2], p[2] - (H + m(2.6)) * ZW))

        def slate(ctx):
            out = flat((98, 108, 118), 8)(ctx)
            s = np.where(np.abs(ctx.n[:, 1]) > 0.5, ctx.x, ctx.y)
            return np.where((np.mod(s, 0.030) < 0.005)[:, None], out + 20, out)
        S += [rot.solid(mans, mat=season_snow(slate, snow, 0.6)), roof_solid(rot, snow, xa, xb, y0 + 0.01, y1 - 0.01, H + m(2.6), m(1.7), tiles((92, 98, 106)), part == "l", part == "r", 0.18)]
        for x in ((0.22, 0.42, 0.62, 0.84) if part == "l" else (0.16, 0.38, 0.58, 0.78) if part == "r" else (0.09, 0.91)):
            S += dormer(rot, snow, x, 0.060, y0 - 0.006, y1 + 0.006, H + m(0.2), H + m(1.6), m(1.0), (112, 122, 132), DARK)
        if part == "m":
            white = (238, 240, 238)

            def boarded(ctx):
                out = flat(white, 4)(ctx)
                out = np.where((np.mod(ctx.z, 1.0) < 0.3)[:, None], out - 18, out)
                s_ = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - 0.20, ctx.y - y0)
                win = wall(ctx) & (ctx.z > m(5.2)) & (ctx.z < m(6.8)) & (np.abs(np.mod(s_, 0.15) - 0.075) < 0.021)
                return paint(out, win, (112, 66, 54))
            S.append(rot.solid(box(0.20, 0.80, y0 - 0.006, y1 + 0.006, H + 0.5, m(7.6)), mat=boarded))
            S.append(rot.solid(hip_prism(0.17, 0.83, y0 - 0.036, y1 + 0.036, m(7.6), m(10.0), 0.36), mat=season_snow(DARK, snow, 0.5)))
            S.append(track_board(rot, 0.34, 0.66, y0 - 0.182, m(3.7), m(4.6)))
        S += track_roof(rot, xa, xb, y0, m(4.1), depth=0.17, sheet=(84, 88, 94), post=(232, 234, 232), n=5, drop=0.6)

        def iron(ctx):
            on = (np.mod(ctx.x + ctx.z * 0.012, 0.024) < 0.008) | (np.abs(ctx.z - m(1.0)) < 0.5)
            return np.where(on[:, None], np.array((44, 46, 50), float), np.array((150, 150, 144), float))
        S.append(rot.solid(box(xa + 0.02, xb - 0.02, y0 - 0.162, y0 - 0.157, 0.3, m(1.0)), mat=iron))
        return S + apron(rot, y0, y1, STREET, (184, 170, 142))
    return model


def zr_centrum(rot, snow):
    """Železná Ruda centrum: a small yellow hut under a big dark shingled roof with two low pyramid tops, open corners with benches behind parapets of dark boards on
    dark timber posts, a very big blue board across the front (photos Železniční zastávka Železná Ruda centrum (srpen 2024); Železná Ruda centrum,
    zastávka od ulice)"""
    D, Y, y0, y1 = (74, 54, 46), (248, 208, 140), 0.34, 0.66

    def sh(ctx):
        out = flat((84, 78, 78), 10)(ctx)
        return np.where((np.mod(ctx.z + 0.5 * np.floor((ctx.x + ctx.y) / 0.018), 1.1) < 0.35)[:, None], out - 18, out)

    def dark(ctx):
        out = flat(D, 7)(ctx)
        return np.where((np.mod(ctx.z, 0.9) < 0.25)[:, None], out - 16, out)
    S = [rot.solid(box(0.40, 0.72, y0 + 0.02, y1 - 0.02, 0, m(3.1)), mat=lambda ctx: paint(flat(Y, 5)(ctx), wall(ctx) & (np.abs(np.abs(ctx.x - 0.56) - 0.075) < 0.040) & (ctx.z > m(0.8)) & (ctx.z < m(2.3)), (70, 46, 42)))]
    for a, b in ((0.12, 0.40), (0.72, 0.88)):
        for y in (y0 + 0.012, y1 - 0.018):
            S.append(rot.solid(box(a, b, y, y + 0.006, 0, m(1.1)), mat=dark))
        S.append(rot.solid(box(a + 0.03, b - 0.03, 0.47, 0.53, m(0.5), m(0.65)), (128, 92, 66)))
    for x in (0.12, 0.26, 0.40, 0.72, 0.88):
        for y in (y0 + 0.012, y1 - 0.012):
            S.append(rot.solid(box(x - 0.007, x + 0.007, y - 0.007, y + 0.007, 0, m(2.9)), D))
    S += [rot.solid(box(0.08, 0.92, y0 - 0.03, y1 + 0.03, m(2.8), m(3.05)), D, snow=False),
          rot.solid(lambda p: np.minimum(hip_prism(0.07, 0.56, y0 - 0.04, y1 + 0.04, m(3.0), m(5.6), 0.06)(p), hip_prism(0.44, 0.93, y0 - 0.04, y1 + 0.04, m(3.0), m(5.6), 0.06)(p)), mat=season_snow(sh, snow, 0.5)),
          track_board(rot, 0.40, 0.78, y0 - 0.042, m(2.7), m(3.8)), board(rot, 0.36, 0.70, y1 + 0.042, m(2.7), m(3.8))]
    return S + apron(rot, 0.40, 0.60, (176, 164, 142), (176, 164, 142))


def slovany_lift(rot, snow):
    """Plzeň-Slovany, the square lift tower of bare light concrete with a black clock drawn straight on the wall, the straight dark steel staircase up to the footbridge (the kraj's
    presentation of 2025, page 2)"""
    H, C, D = m(11.5), (194, 192, 184), (60, 64, 68)

    def w(ctx):
        out = flat(C, 6)(ctx)
        out = np.where((wall(ctx) & (np.mod(ctx.z, m(2.7)) < 0.4))[:, None], out - 18, out)
        for f, s in ((np.abs(ctx.n[:, 1]) > 0.7, ctx.x - 0.72), (np.abs(ctx.n[:, 0]) > 0.7, ctx.y - 0.50)):
            d, ang = np.hypot(s * TW, (ctx.z - m(9.4)) * ZW), np.arctan2((ctx.z - m(9.4)) * ZW, s * TW)
            out = paint(out, f & (np.abs(d - 6.0) < 1.0) & (np.mod(ang + 0.12, np.pi / 6) < 0.24), (30, 30, 32))
            out = paint(out, f & (d < 4.8) & (((np.abs(s * TW) < 0.6) & (ctx.z > m(9.4))) | ((np.abs(ctx.z - m(9.4)) < 0.6) & (s > 0))), (30, 30, 32))
        return paint(out, (ctx.n[:, 1] < -0.7) & (ctx.z < m(2.6)) & (np.abs(ctx.x - 0.72) < 0.045), (92, 104, 112))
    S = [rot.solid(box(0.62, 0.82, 0.40, 0.60, 0, H), mat=w), rot.solid(box(0.60, 1.02, 0.42, 0.58, m(6.6), m(7.0)), D, snow=True)]

    def stair(p):
        x, z = p[0] / TW, p[2] / ZW
        line = m(6.8) * np.clip((x - 0.04) / 0.56, 0, 1)
        return np.maximum(sd_box(p, (0.02, 0.44, 0), (0.62, 0.56, m(7.0))), np.abs(z - line + m(0.2)) * ZW * 0.6 - 1.0)

    def rail(p, y):
        x, z = p[0] / TW, p[2] / ZW
        line = m(6.8) * np.clip((x - 0.04) / 0.56, 0, 1) + m(1.0)
        return np.maximum(sd_box(p, (0.02, y - 0.003, 0), (0.62, y + 0.003, m(8.2))), np.abs(z - line) * ZW * 0.6 - 0.5)
    S += [rot.solid(stair, D), rot.solid(lambda p: rail(p, 0.44), D), rot.solid(lambda p: rail(p, 0.56), D)]
    for x in (0.30, 0.46):
        S.append(rot.solid(box(x - 0.008, x + 0.008, 0.49, 0.51, 0, m(6.8) * (x - 0.04) / 0.56 - 1), D))
    return S + apron(rot, 0.40, 0.60, STREET, (198, 192, 180))


# ----------------------------------------------------------------- Železná Ruda-Alžbětín
AL_STONE, AL_RED, AL_GREY, AL_MINT = (206, 200, 186), (182, 34, 50), (128, 126, 122), (120, 206, 172)


def _granite(xa, xb, z1, door):
    """walls of pale granite blocks, rows of windows in white frames, wide doors on the ground floor"""
    def f(ctx):
        out = flat(AL_STONE, 9)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        r = np.floor(ctx.z / m(0.75))
        k = np.mod(np.floor((s + 0.021 * np.mod(r, 2)) / 0.042) * 7 + r * 5, 11)
        out = out + (k[:, None] - 5) * 2.2
        out = np.where((wall(ctx) & ((np.mod(ctx.z, m(0.75)) < 0.4) | (np.mod(s + 0.021 * np.mod(r, 2), 0.042) < 0.004)))[:, None], out - 20, out)
        f_ = np.abs(ctx.n[:, 1]) > 0.7
        u = np.mod(ctx.x - 0.02, 0.107) / 0.107
        w = f_ & (np.abs(u - 0.5) < 0.20) & (ctx.x > xa) & (ctx.x < xb)
        out = paint(out, w & (np.abs(u - 0.5) < 0.27) & (ctx.z < m(2.9)), door)
        out = paint(out, w & (ctx.z < m(2.75)) & (np.abs(u - 0.5) < 0.12) & (ctx.z > m(1.0)), (96, 116, 116))
        out = paint(out, w & (ctx.z > m(4.2)) & (ctx.z < m(5.8)), WHITE)
        out = paint(out, w & (ctx.z > m(4.35)) & (ctx.z < m(5.65)) & (np.abs(u - 0.5) < 0.15) & (np.abs(u - 0.5) > 0.02), PANE)
        g = (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.mod(ctx.y - 0.02, 0.10) - 0.05) < 0.022) & (((ctx.z > m(1.1)) & (ctx.z < m(2.7))) | ((ctx.z > m(4.2)) & (ctx.z < m(5.8))))
        return paint(out, g, (120, 128, 132))
    return f


def _alzbetin_end(left, boards_, door):
    def model(rot, snow):
        """Železná Ruda-Alžbětín, one end of the border station: two floors of pale granite blocks, over them a floor and a huge gable of boards with rows of white windows, a low dark sheet roof
        with wide eaves on brackets, a spike on the ridge, stone chimneys; the Czech end in bright brick red with mint green doors, the German one in grey with dark green doors (photos Železná
        Ruda-Alžbětin staniční budova (říjen 2026); Bahnhof Bayerisch Eisenstein CZ 2012 06 18)"""
        xa, xb, y0, y1, zs, H, rise = (0.10, A1, 0.28, 0.74, m(6.6), m(9.4), m(3.2)) if left else (A0, 0.90, 0.28, 0.74, m(6.6), m(9.4), m(3.2))
        gx = xa if left else xb
        stone = _granite(xa + 0.02, xb - 0.02, zs, door)

        def red(ctx):
            out = planks(boards_, 0.020)(ctx)
            f_ = np.abs(ctx.n[:, 1]) > 0.7
            u = np.abs(np.mod(ctx.x - 0.02, 0.107) - 0.0535)
            w = f_ & (u < 0.022) & (ctx.z > m(7.3)) & (ctx.z < m(8.7)) & (ctx.x > xa + 0.02) & (ctx.x < xb - 0.02)
            e = (np.abs(ctx.n[:, 0]) > 0.7) & (((np.abs(np.mod(ctx.y - 0.02, 0.10) - 0.05) < 0.020) & (ctx.z > m(7.3)) & (ctx.z < m(8.7))) |
                                              ((np.abs(ctx.y - 0.51) < 0.10) & (np.abs(np.mod(ctx.y - 0.41, 0.042) - 0.021) < 0.011) & (ctx.z > m(10.4)) & (ctx.z < m(11.2))))
            out = paint(out, w | e, WHITE)
            return paint(out, (w & (u < 0.015) & (u > 0.003) & (ctx.z > m(7.45)) & (ctx.z < m(8.55))), PANE)
        S = [rot.solid(box(xa, xb, y0, y1, 0, zs), mat=stone), rot.solid(box(xa - 0.006, xb + 0.006, y0 - 0.008, y1 + 0.008, zs, H), mat=red),
             rot.solid(gable_prism(xa - 0.006, xb + 0.006, y0 - 0.008, y1 + 0.008, H - 0.2, H + rise - 0.6, "x"), mat=red)]
        ov = 0.050
        S.append(rot.solid(gable_roof(xa - (ov if left else 0.0), xb + (0.0 if left else ov), y0 - ov, y1 + ov, H - rise * ov / 0.23 + 1.6, H + rise + 2.4, 1.6, "x"), mat=season_snow(sheet_metal((92, 88, 90)), snow, 0.5)))
        S.append(rot.solid(box(gx - (0.034 if left else -0.026), gx - (0.026 if left else -0.034), 0.502, 0.518, H + rise - 2, H + rise + m(1.4)), boards_))
        for x in ((0.40, 0.72) if left else (0.28, 0.60)):
            S.append(chimney(rot, x, 0.56, H + m(1.8), H + m(3.9), (186, 178, 162)))

        def name(ctx):
            on = (np.abs(ctx.z - m(9.75)) < 0.8) & (np.mod(ctx.y, 0.020) < 0.013) & (np.abs(ctx.y - 0.51) < 0.10)
            return paint(np.tile(np.array((30, 62, 148), float), (ctx.z.size, 1)), on, WHITE)
        S.append(rot.solid(box(gx - 0.014 if left else gx + 0.007, gx - 0.007 if left else gx + 0.014, 0.39, 0.63, m(9.2), m(10.2)), mat=name))
        return S + apron(rot, y0, y1, STREET, TRACK)
    return model


def alzbetin_middle(rot, snow):
    """Železná Ruda-Alžbětín, the long two-storey middle of the same granite under an orange-red roof, the canopy on posts along the tracks; the state border runs through it"""
    H, y0, y1 = m(6.8), 0.32, 0.70
    S = [rot.solid(box(A0, A1, y0, y1, 0, H), mat=_granite(0, 1, H, (112, 176, 150)))]
    S.append(roof_solid(rot, snow, A0, A1, y0 - 0.03, y1 + 0.03, H, m(2.6), ORANGE))
    S += track_roof(rot, A0, A1, y0, m(4.0), depth=0.19, sheet=(118, 112, 108), post=(110, 74, 58), n=5, drop=0.6)
    S.append(chimney(rot, 0.5, 0.54, H + m(1.6), H + m(3.6), (186, 178, 162)))
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- Bezdružice, Stříbro, Tachov
def bezdruzice_wing(rot, snow):
    """Bezdružice, the low yellow wing with its gable beside the house (atlasdrah.net 12144, May 2023)"""
    Y, y0, y1, H = (246, 226, 118), 0.36, 0.68, m(3.6)
    S = block(rot, snow, 0.06, 0.62, y0, y1, H, Y, RR[(150, 78, 62)], trim=WHITE, glass=PANE, floors=((m(1.0), m(2.5)),), n=3, nside=1, w=0.050, socle=(170, 164, 150), socle_z=m(0.5), shape=None,
              extra=corners(0.06, 0.62, WHITE, 0.018, ya=y0, yb=y1))
    S += end_gables(rot, snow, 0.06, 0.62, y0, y1, H, m(2.3), Y, RR[(150, 78, 62)], 0.030, side_attic(0.52, H + m(0.9)))
    return S + apron(rot, y0, y1, STREET, TRACK)


def tachov(rot, snow):
    """Tachov after the repair of 2023: a yellow two-storey block with cream corner strips under a hipped orange-red tile roof, a gable of dark red boards at its end, a wide wine-red canopy
    round the ground floor on yellow posts, a low yellow wing under the same roof (the kraj's presentation of 2025, page 7; Tachov, nádraží, 2019, for the shape)"""
    Y, C, y0, y1, H = (240, 204, 108), (250, 240, 208), 0.34, 0.70, m(7.2)
    fl = ((m(1.0), m(2.7)), (m(4.7), m(6.2)))
    S = block(rot, snow, 0.08, 0.66, y0, y1, H, Y, ORANGE, trim=C, glass=PANE, floors=fl, n=4, nside=2, w=0.042, socle=(168, 160, 146), socle_z=m(0.5), shape="hip", rise=m(2.8), ridge=0.4, over=0.04,
              bands=((m(3.9), m(4.2), C),), extra=corners(0.08, 0.66, C, 0.020, ya=y0, yb=y1))
    S += block(rot, snow, 0.10, 0.30, y0 - 0.035, y1 + 0.035, H + m(0.2), Y, ORANGE, trim=C, glass=PANE, floors=fl, xs=(0.20,), nside=0, w=0.060, shape="y", rise=m(2.6), over=0.036,
               gable=lambda ctx, out: planks((126, 44, 48))(ctx), extra=corners(0.10, 0.30, C, 0.018))
    S += block(rot, snow, 0.66, 0.95, y0 + 0.02, y1 - 0.03, m(3.6), Y, ORANGE, trim=C, glass=PANE, floors=((m(1.0), m(2.5)),), n=2, nside=1, w=0.050, socle=(168, 160, 146), socle_z=m(0.5), shape="x", rise=m(1.9))
    S += track_roof(rot, 0.03, 0.71, y0 - 0.03, m(3.9), depth=0.12, sheet=(128, 44, 52), post=Y, n=5, drop=1.0)
    S += [rot.solid(box(0.03, 0.70, y1, y1 + 0.10, m(3.3), m(3.6)), (128, 44, 52), snow=True)] + [rot.solid(box(x - 0.007, x + 0.007, y1 + 0.082, y1 + 0.096, 0, m(3.3)), Y) for x in (0.06, 0.26, 0.47, 0.67)]
    S.append(track_board(rot, 0.36, 0.58, y0 - 0.152, m(3.0), m(3.8)))
    return S + apron(rot, y0, y1, STREET, TRACK)


# ----------------------------------------------------------------- houses of bus stations: Terminál Bory, Rokycany
def bory(rot, snow):
    """Plzeň, Terminál Bory (2023): the ground floor and one end in dark red-brown brick, the upper floor white with a round white clock and wide dark windows, the flat roof with a yellow-ochre edge
    running out over the entrance on slim posts, a low pavilion of orange-red panels with tall glass doors beside it (street view of July 2023 named in the list)"""
    B, y0, y1, H, Z = (124, 66, 56), 0.34, 0.70, m(7.4), m(3.8)

    def w(ctx):
        out = flat((240, 240, 236), 4)(ctx)
        low = (ctx.z < Z) | (ctx.x < 0.16)
        out = np.where((wall(ctx) & low)[:, None], bricks(B, 8)(ctx, np.tile(np.array(B, float), (ctx.z.size, 1))), out)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = paint(out, f & (ctx.x > 0.40) & (ctx.x < 0.62) & (ctx.z > m(4.7)) & (ctx.z < m(6.3)) & (np.mod(ctx.x - 0.40, 0.055) > 0.008), (58, 66, 76))
        out = paint(out, f & (ctx.x > 0.20) & (ctx.x < 0.62) & (ctx.z < m(2.9)) & (np.mod(ctx.x - 0.20, 0.070) > 0.010), (70, 86, 96))
        d = np.hypot((ctx.x - 0.28) * TW, (ctx.z - m(5.6)) * ZW)
        out = paint(out, f & (d < 4.4), (44, 46, 50))
        return paint(paint(out, f & (d < 3.6), (250, 250, 248)), f & (d < 3.0) & (((np.abs((ctx.x - 0.28) * TW) < 0.5) & (ctx.z > m(5.6))) | ((np.abs(ctx.z - m(5.6)) < 0.5) & (ctx.x > 0.28))), (30, 32, 36))

    def panels(ctx):
        out = flat((222, 92, 48), 6)(ctx)
        out = np.where((np.mod(ctx.x + ctx.y, 0.040) < 0.004)[:, None], out - 24, out)
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(np.mod(ctx.x - 0.72, 0.085) - 0.042) < 0.026) & (ctx.z < m(2.7)), (74, 90, 100))
    S = [rot.solid(box(0.05, 0.66, y0, y1, 0, H), mat=w), rot.solid(box(0.03, 0.70, y0 - 0.04, y1 + 0.12, H, H + m(0.45)), (222, 172, 62), snow=True), flat_roof(rot, 0.05, 0.68, y0 - 0.02, y1 + 0.10, H + m(0.4), (150, 148, 144)),
         rot.solid(box(0.70, 0.97, y0 + 0.05, y1 - 0.05, 0, m(3.2)), mat=panels), rot.solid(box(0.69, 0.98, y0 + 0.04, y1 - 0.04, m(3.2), m(3.45)), (120, 116, 112), snow=True)]
    for x in (0.08, 0.36, 0.65):
        S.append(rot.solid(box(x - 0.006, x + 0.006, y1 + 0.096, y1 + 0.108, 0, H), (206, 208, 208)))
    return S + apron(rot, y0, y1, (178, 174, 166), (178, 174, 166))


def rokycany_bus_house(rot, snow):
    """Rokycany, the house of the bus station: low and flat-roofed, dark grey plaster with a ribbon of small windows, a higher part with a cream ribbed band and a brown glazed porch (photo Rokycany,
    Jiráskova, autobusové nádraží, budova)"""
    G, y0, y1 = (122, 114, 112), 0.32, 0.70

    def low(ctx):
        out = flat(G, 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        return paint(paint(out, f & (ctx.z > m(1.9)) & (ctx.z < m(3.0)) & (np.mod(ctx.x, 0.062) > 0.026), (232, 232, 228)), f & (ctx.z > m(2.05)) & (ctx.z < m(2.85)) & (np.mod(ctx.x, 0.062) > 0.033) & (np.mod(ctx.x, 0.062) < 0.055), PANE)

    def high(ctx):
        out = flat(G, 5)(ctx)
        band = wall(ctx) & (ctx.z > m(3.3))
        cream = flat((226, 214, 158), 4)(ctx)
        cream = np.where((np.mod(ctx.x + ctx.y, 0.016) < 0.005)[:, None], cream - 26, cream)
        out = np.where(band[:, None], cream, out)
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z < m(3.0)) & (ctx.z > m(0.4)) & (np.mod(ctx.x, 0.070) > 0.012) & (ctx.x < 0.46), (86, 58, 52))
    S = [rot.solid(box(0.46, 0.96, y0, y1, 0, m(3.7)), mat=low), gutter(rot, 0.46, 0.96, y0, y1, m(3.7), m(0.3), (150, 144, 138)), flat_roof(rot, 0.46, 0.96, y0, y1, m(3.95), (132, 128, 124)),
         rot.solid(box(0.06, 0.48, y0 - 0.02, y1 + 0.03, 0, m(4.9)), mat=high), rot.solid(box(0.05, 0.49, y0 - 0.03, y1 + 0.04, m(4.9), m(5.15)), (108, 82, 74), snow=True), flat_roof(rot, 0.06, 0.48, y0 - 0.02, y1 + 0.03, m(5.1), (132, 128, 124)),
         rot.solid(box(0.20, 0.34, y1 + 0.03, y1 + 0.10, 0, m(2.7)), mat=lambda ctx: np.where(((np.mod(ctx.x + ctx.y, 0.035) < 0.008) | (ctx.z > m(2.45)))[:, None], np.array((98, 58, 50), float), np.array((104, 118, 124), float)))]
    return S + apron(rot, y0, y1, STREET, STREET)


MODELS = {
    "plk_alzbetin_cz": _alzbetin_end(True, AL_RED, AL_MINT), "plk_bory": bory, "plk_rokycany_bus_house": rokycany_bus_house, "plk_alzbetin_middle": alzbetin_middle, "plk_alzbetin_de": _alzbetin_end(False, AL_GREY, (38, 84, 62)),
    "plk_bezdruzice": middle_gable((246, 226, 118), RR[(150, 78, 62)], WHITE, wings=False, veranda=(124, 40, 44), quoins=False), "plk_bezdruzice_wing": bezdruzice_wing,
    "plk_stribro": twin_gables((248, 234, 194), RR[(150, 78, 66)], (206, 158, 78), corner=(206, 158, 78), veranda=(66, 66, 70), vroof=(150, 152, 154), belt=(206, 158, 78)), "plk_tachov": tachov,
    "plk_slovany_lift": slovany_lift, "plk_plzen_dome": plzen_dome, "plk_plzen_tower": plzen_tower,
    "plk_klatovy_hall": klatovy_hall, "plk_klatovy_l": _klatovy_end(True), "plk_klatovy_r": _klatovy_end(False), "plk_klatovy_walk": klatovy_walk,
    "plk_domazlice_cream": domazlice_cream, "plk_domazlice_yellow": _domazlice_yellow((0.30, 0.74)), "plk_domazlice_orange": domazlice_orange, "plk_domazlice_white": domazlice_white,
    "plk_rokycany_tower": rokycany_tower, "plk_rokycany_hall": _rokycany_hall(False), "plk_rokycany_end": _rokycany_hall(True),
    "plk_horsovsky_tyn": horsovsky_tyn, "plk_jizni_hall": jizni_hall, "plk_jizni_wing": jizni_wing, "plk_susice": susice,
    "plk_horazdovice_end": _horazdovice(True), "plk_horazdovice_middle": _horazdovice(False),
    "plk_plzen_zastavka": plzen_zastavka, "plk_zr_mesto_l": _zr_mesto("l"), "plk_zr_mesto_m": _zr_mesto("m"), "plk_zr_mesto_r": _zr_mesto("r"), "plk_zr_centrum": zr_centrum,
}

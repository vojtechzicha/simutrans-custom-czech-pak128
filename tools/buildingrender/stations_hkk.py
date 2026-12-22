"""Station buildings of the Královéhradecký kraj (group StationsHKK) as 1x1 station extensions, on stationkit.py. Frame
of stations.py: x along the track, street front at large y, platforms at small y; seen from the street the small x is
on the left. Long buildings are pieces in a row; the order is at the top of station.yaml.

After the list of the Hradec timetable session of 2026-12-22 (stations.md in its registers folder) and the Wikimedia
Commons photographs named per model. Where a side is not on any photo seen, the docstring says so.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule
from stationkit import apron, block, board, capsule, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_olk import arches, flat_roof
from stations_pak import cone, prism, track_board
from stations_regular import attic, end_gables, side_attic
from village import flat, gable_prism, gable_roof, hip_prism, m, season_snow, sheet_metal, tiles

A0, A1 = -0.02, 1.02               # a piece whose neighbours carry on
PANE = (84, 98, 112)


def wall(ctx):
    return np.abs(ctx.n[:, 2]) < 0.5


def along(ctx):
    return np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)


def ashlar(ctx, out, base, h=m(0.42), w=0.042, joint=16, vary=2.0, tol=26):
    """stone blocks on every wall point that still has the wall's own colour"""
    body = wall(ctx) & (np.linalg.norm(out - np.array(base, float), axis=1) < tol)
    r = np.floor(ctx.z / h)
    s = along(ctx) + 0.5 * w * np.mod(r, 2)
    j = (np.mod(ctx.z, h) < 0.32) | (np.mod(s, w) < 0.0045)
    out = np.where(body[:, None], out + (np.mod(r * 7 + np.floor(s / w) * 5, 9)[:, None] - 4) * vary, out)
    return np.where((body & j)[:, None], out + joint, out)


def corners(xa, xb, color, w=0.018, pitch=None, zmax=1e9, ya=None, yb=None):
    """corner strips (or quoins, with a pitch) of a front from xa to xb"""
    def f(ctx, out):
        s = np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb))
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, s, 9 if ya is None else np.minimum(np.abs(ctx.y - ya), np.abs(ctx.y - yb)))
        q = np.ones(ctx.z.size, bool) if pitch is None else np.mod(ctx.z, pitch) < pitch * 0.68
        return paint(out, wall(ctx) & (s < w) & q & (ctx.z < zmax), color)
    return f


def boards(color, trim=None, c=0.5, half=0.3, axis="x"):
    """a boarded gable: upright boards, an edge of `trim`"""
    def f(ctx, out=None):
        out = flat(color, 6)(ctx)
        s = ctx.x if axis == "x" else ctx.y
        return np.where((np.mod(s, 0.020) < 0.005)[:, None], out - 20, out)
    return f


def doors(at, w, z1, color, face="N"):
    def f(ctx, out):
        n = seen(ctx, face)
        for c in at:
            out = paint(out, n & (np.abs(ctx.x - c) < w / 2) & (ctx.z < z1), color)
        return out
    return f


def chain(*fs):
    def f(ctx, out):
        for g in fs:
            out = g(ctx, out)
        return out
    return f


def ridge_x(rot, snow, x0, x1, y0, y1, H, rise, roof, over=0.03, half=None):
    """a gable roof whose ends carry on into the neighbour"""
    return rot.solid(gable_prism(x0, x1, y0 - over, y1 + over, H, H + rise, "x"), mat=season_snow(roof, snow, 0.5))


# ----------------------------------------------------------------- Hradec Králové hl.n.
H_CREAM, H_LIGHT, H_GREEN, H_TILE = (232, 214, 176), (240, 226, 194), (70, 138, 120), (132, 100, 88)
H_TURQ = (66, 160, 142)
HY0, HY1 = 0.24, 0.74


def hradec_front(rot, snow):
    """Hradec Králové hl.n. (1929-35), the long lower front: flat pilasters between tall windows over a dark ground floor,
    a plain parapet (photos hlavní nádraží a nový terminál MHD; pohled na hlavní nádraží z hotelu Černigov)"""
    H = m(9.0)

    def mat(ctx):
        out = flat(H_CREAM, 6)(ctx)
        s, n = seen(ctx), seen(ctx, "N")
        u = np.abs(np.mod(ctx.x, 1 / 6) - 1 / 12)
        win = (s | n) & (u < 0.046) & (ctx.z > m(3.4)) & (ctx.z < m(7.6))
        out = paint(out, win, (74, 84, 88))
        out = paint(out, win & ((np.abs(np.mod(ctx.x, 1 / 6) - 1 / 12) < 0.004) | (np.mod(ctx.z, m(1.25)) < 0.45)), (150, 156, 148))
        shop = (s | n) & (ctx.z < m(2.7)) & (u < 0.062)
        out = paint(out, shop, (66, 72, 78))
        out = paint(out, shop & (ctx.z > m(2.2)), H_GREEN)
        out = paint(out, wall(ctx) & (ctx.z > m(2.9)) & (ctx.z < m(3.2)), H_LIGHT)
        return paint(out, wall(ctx) & (ctx.z > m(8.1)) & (ctx.z < m(8.4)), (206, 188, 150))
    S = [rot.solid(box(A0, A1, HY0, HY1, 0, H), mat=mat), gutter(rot, A0, A1, HY0 - 0.012, HY1 + 0.012, H, m(0.4), H_LIGHT),
         ridge_x(rot, snow, A0, A1, HY0 + 0.012, HY1 - 0.012, H + m(0.3), m(1.8), sheet_metal((104, 98, 94)), 0.0)]
    S += track_roof(rot, A0, A1, HY0, m(4.8), depth=0.17, sheet=(150, 140, 126), post=H_TURQ, n=3, drop=0.6)
    return S + apron(rot, HY0, HY1, (170, 166, 160), (156, 154, 150))


def hradec_tower(rot, snow):
    """Hradec Králové hl.n., the hall with the large dark glazed field and the square clock tower: a black square clock on
    each side, a narrow window strip below, the tall green copper lantern with its mast"""
    H, T = m(9.4), m(17.6)
    tx0, tx1, ty0, ty1 = 0.62, 0.765, 0.475, 0.62

    def hall(ctx):
        out = flat(H_CREAM, 6)(ctx)
        s, n = seen(ctx), seen(ctx, "N")
        g = (s & (ctx.x > 0.08) & (ctx.x < 0.52) & (ctx.z > m(3.6)) & (ctx.z < m(8.0)))
        out = paint(out, g, (62, 60, 58))
        out = paint(out, g & ((np.mod(ctx.x - 0.08, 0.055) < 0.007) | (np.mod(ctx.z, m(1.3)) < 0.45)), (104, 98, 90))
        d = s & (ctx.z < m(2.8)) & (ctx.x > 0.10) & (ctx.x < 0.94) & (np.mod(ctx.x, 0.10) > 0.022)
        out = paint(out, d, (70, 80, 88))
        w = n & (ctx.z > m(1.0)) & (ctx.z < m(7.8)) & (np.abs(np.mod(ctx.x, 0.2) - 0.1) < 0.052)
        out = paint(out, w, (76, 88, 92))
        out = paint(out, w & ((np.mod(ctx.z, m(1.25)) < 0.45) | (np.abs(ctx.z - m(4.4)) < m(0.5))), (178, 172, 150))
        return paint(out, wall(ctx) & (ctx.z > m(8.6)) & (ctx.z < m(8.9)), (206, 188, 150))

    def shaft(ctx):
        out = flat(H_LIGHT, 6)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        s = np.where(ns, ctx.x - (tx0 + tx1) / 2, ctx.y - (ty0 + ty1) / 2)
        w = wall(ctx)
        out = paint(out, w & (np.abs(s) < 0.013) & (ctx.z > m(9.6)) & (ctx.z < m(14.0)) & (np.mod(ctx.z, m(0.85)) > m(0.25)), (70, 72, 74))
        dial = w & (np.abs(s) < 0.050) & (np.abs(ctx.z - m(15.6)) < m(1.15))
        out = paint(out, dial, (42, 42, 44))
        out = paint(out, dial & (np.hypot(s * TW, (ctx.z - m(15.6)) * ZW) < 3.7) & (np.hypot(s * TW, (ctx.z - m(15.6)) * ZW) > 2.9), (222, 214, 190))
        return paint(out, dial & (((np.abs(s) * TW < 0.5) & (ctx.z > m(15.6)) & (ctx.z < m(16.3))) | ((np.abs(ctx.z - m(15.6)) < 0.4) & (s > 0) & (s < 0.030))), (232, 224, 200))

    def copper(ctx):
        out = flat((92, 160, 136), 10)(ctx)
        return np.where((np.mod(along(ctx), 0.022) < 0.008)[:, None], out - 34, out)
    cx, cy = (tx0 + tx1) / 2, (ty0 + ty1) / 2
    S = [rot.solid(box(A0, A1, HY0, HY1, 0, H), mat=hall), gutter(rot, A0, A1, HY0 - 0.012, HY1 + 0.012, H, m(0.4), H_LIGHT),
         flat_roof(rot, A0, A1, HY0, HY1, H + m(0.35), (118, 112, 106)),
         rot.solid(box(tx0, tx1, ty0, ty1, 0, T), mat=shaft), gutter(rot, tx0 - 0.008, tx1 + 0.008, ty0 - 0.008, ty1 + 0.008, T, m(0.3), H_LIGHT),
         rot.solid(box(cx - 0.046, cx + 0.046, cy - 0.046, cy + 0.046, T, T + m(2.7)), mat=copper),
         rot.solid(box(cx - 0.036, cx + 0.036, cy - 0.036, cy + 0.036, T + m(2.7), T + m(3.2)), mat=copper),
         capsule(rot, (cx, cy, T + m(3.2)), (cx, cy, T + m(4.2)), 0.4, (120, 140, 132)),
         rot.solid(box(0.06, 0.96, HY1, HY1 + 0.07, m(2.9), m(3.3)), (196, 188, 170), snow=True)]
    S += track_roof(rot, A0, A1, HY0, m(4.8), depth=0.17, sheet=(150, 140, 126), post=H_TURQ, n=3, drop=0.6)
    S.append(track_board(rot, 0.36, 0.64, HY0 - 0.172, m(4.3), m(5.0)))
    return S + apron(rot, HY0, HY1, (170, 166, 160), (156, 154, 150))


def _hradec_wing(end):
    def model(rot, snow):
        """Hradec Králové hl.n., the end wings: three full floors, a cornice and a low attic floor of small windows, a brown
        tiled hipped roof, green window frames; on the platform the lean-to on turquoise posts with its red edge (photo
        Železniční stanice Hradec Králové hlavní nádraží (prosinec 2026))"""
        x1 = 0.94 if end else A1
        fl = ((m(1.0), m(2.7)), (m(4.1), m(5.8)), (m(7.0), m(8.6)))
        xs = tuple(c for c in (0.07, 0.19, 0.31, 0.43, 0.55, 0.67, 0.79, 0.91) if c < x1 - 0.05)
        S = block(rot, snow, A0, x1, HY0, HY1, m(9.6), H_CREAM, None, trim=H_GREEN, glass=(120, 130, 132), floors=fl, xs=xs, nside=4, w=0.050, frame=0.005,
                  socle=(178, 166, 144), socle_z=m(0.7), bands=((m(3.3), m(3.6), H_LIGHT),), shape=None)
        S.append(gutter(rot, A0, x1 + 0.014, HY0 - 0.014, HY1 + 0.014, m(9.3), m(0.45), H_LIGHT))
        S += block(rot, snow, A0, x1 - (0.03 if end else 0), HY0 + 0.03, HY1 - 0.03, m(12.2), H_CREAM, None, trim=H_GREEN, glass=(120, 130, 132),
                   floors=((m(10.4), m(11.4)),), xs=xs, nside=4, w=0.036, frame=0.005, shape=None)
        roof = season_snow(tiles(H_TILE, dark=0.86), snow, 0.5)
        if end:
            S.append(rot.solid(lambda p: np.maximum(hip_prism(A0 - 1.0, x1 + 0.0, HY0 + 0.0, HY1 - 0.0, m(12.2), m(16.0), 1.46)(p), (A0 * TW - p[0])), mat=roof))
        else:
            S.append(rot.solid(gable_prism(A0, A1, HY0, HY1, m(12.2), m(16.0), "x"), mat=roof))
        S += track_roof(rot, A0, x1, HY0, m(4.8), depth=0.17, sheet=(150, 140, 126), post=H_TURQ, n=3, drop=0.6)
        if end:
            S.append(rot.solid(box(x1 - 0.30, x1 + 0.004, HY0 - 0.176, HY0 - 0.168, m(4.0), m(4.8)), (190, 50, 52)))
        return S + apron(rot, HY0, HY1, (170, 166, 160), (156, 154, 150))
    return model


def hradec_terminal_hall(rot, snow):
    """Hradec Králové, the hall of the Terminál hromadné dopravy: glass walls and a black slatted block under a white shell
    on lattice arches, the letters HRADEC KRÁLOVÉ on a grey-white beam, a leaning lattice mast with cables (photos
    autobusové nádraží, pohled z dálky; Terminál hromadné dopravy 01, 08)"""
    x0, x1, y0, y1 = 0.18, 0.90, 0.24, 0.74

    def hall(ctx):
        out = flat((104, 122, 130), 6)(ctx)
        s = along(ctx)
        out = np.where(((np.mod(s, 0.045) < 0.006) | (np.mod(ctx.z, m(1.5)) < 0.4))[:, None], np.array((70, 78, 84), float), out)
        dark = wall(ctx) & (ctx.x > 0.62)
        slats = np.where((np.mod(ctx.z, 1.5) < 0.6)[:, None], np.array((74, 74, 80), float), np.array((46, 46, 52), float))
        return np.where(dark[:, None], slats, out)

    def zv(x):
        return m(6.6) + m(4.2) * np.sin(np.pi * np.clip((x - 0.10) / 0.90, 0, 1)) ** 0.8

    def shell(p):
        x, z = p[0] / TW, p[2] / ZW
        d = sd_box(p, (0.10, 0.06, m(6)), (1.0, 0.95, m(12)))
        return np.maximum(d, (np.abs(z - zv(x)) - 0.55) * 0.62)

    def lunette(p):
        x, z = p[0] / TW, p[2] / ZW
        return np.maximum(sd_box(p, (x0, y0 + 0.01, m(5.6)), (x1, y1 - 0.01, m(12))), (z - zv(x) + 0.5) * 0.62)

    def truss(p):
        x, z = p[0] / TW, p[2] / ZW
        t = zv(x) - 0.55 - z
        d = np.minimum(sd_box(p, (0.10, 0.94, m(5)), (1.0, 0.95, m(12))), sd_box(p, (0.10, 0.06, m(5)), (1.0, 0.07, m(12))))
        web = np.maximum((np.abs(np.mod(x, 0.06) - 0.03) - 0.005) * TW, np.abs(t - 1.2) - 1.2)
        return np.maximum(d, np.minimum((np.abs(t - 2.4) - 0.35) * 0.62, web))

    def white(ctx):
        out = flat((238, 238, 234), 4)(ctx)
        return np.where((np.mod(ctx.x, 0.11) < 0.005)[:, None], out - 24, out)
    grey = (186, 190, 192)
    S = [rot.solid(box(x0, x1, y0, y1, 0, m(4.7)), mat=hall), rot.solid(box(x0 - 0.03, x1 + 0.03, y0 - 0.02, y1 + 0.02, m(4.7), m(5.6)), (214, 212, 206), snow=True),
         rot.solid(lunette, mat=lambda ctx: np.where((np.mod(along(ctx), 0.05) < 0.007)[:, None], np.array((232, 234, 234), float), flat((150, 178, 190), 5)(ctx))),
         rot.solid(shell, mat=white, snow=True), rot.solid(truss, grey),
         board(rot, x0 + 0.04, 0.60, y1 + 0.021, m(4.75), m(5.5), (214, 212, 206), (52, 52, 56), pitch=0.032)]
    for x in (0.12, 0.98):
        for y in (0.12, 0.88):
            S.append(capsule(rot, (x, y, 0), (x, y, m(6.4)), 1.1, (226, 226, 222)))
    top, steel = (0.02, 0.50, m(13.6)), (146, 152, 158)
    for y in (0.40, 0.60):
        S += [capsule(rot, (0.055, y, 0), top, 0.75, steel), capsule(rot, top, (0.14, 0.5 + (y - 0.5) * 3.6, zv(0.14)), 0.3, steel)]
    for k in (0.25, 0.45, 0.65):                     # the rungs of the lattice
        S.append(capsule(rot, (0.055 - 0.035 * k, 0.40 + 0.10 * k, m(13.6) * k), (0.055 - 0.035 * k, 0.60 - 0.10 * k, m(13.6) * k), 0.45, steel))
    return S + apron(rot, y0, y1, (186, 178, 168), (186, 178, 168))


# ----------------------------------------------------------------- Trutnov, Hostinné
T_OCHRE, T_SALMON, T_RED, T_SAND = (216, 164, 48), (206, 122, 96), (146, 72, 58), (204, 186, 156)
T_ROOF = tiles((86, 84, 86), dark=0.86)
TY0, TY1 = 0.30, 0.74


def _trutnov(wall_, stone, gable=T_OCHRE, trim=T_SALMON, roof=T_ROOF, quoin=T_SAND, sheet=(108, 96, 90), post=(176, 112, 88), alone=False, name=None):
    def model(rot, snow):
        x0, x1, H = 0.08, 0.92, m(7.6)
        fl = ((m(1.0), m(3.0)), (m(4.8), m(6.6)))
        q = corners(x0, x1, quoin, 0.022, m(0.9), m(7.0), TY0, TY1) if stone else (lambda c, o: o)
        q2 = corners(0.36, 0.64, quoin, 0.020, m(0.9), m(7.0)) if stone else (lambda c, o: o)
        st = (lambda ctx, out: ashlar(ctx, out, wall_, joint=14)) if stone else (lambda c, o: o)
        soc = (112, 58, 50) if not stone else quoin
        band = ((m(3.9), m(4.3), quoin if stone else (232, 230, 226)), (m(7.1), m(7.6), (240, 238, 232)))
        kw = dict(trim=(244, 240, 232), glass=PANE, floors=fl, w=0.046, socle=soc, socle_z=m(0.8), bands=band)
        S = block(rot, snow, x0, x1, TY0, TY1, H, wall_, roof, xs=(0.155, 0.275, 0.725, 0.845), nside=3, shape=None,
                  extra=chain(st, q, doors((0.215, 0.785), 0.05, m(2.8), (120, 64, 50))), **kw)
        S += end_gables(rot, snow, x0, x1, TY0, TY1, H, m(3.0), boards(gable, axis="y"), roof, 0.045, side_attic(0.52, H + m(1.1), trim=(244, 240, 232)))
        S += block(rot, snow, 0.36, 0.64, TY0 - 0.02, TY1 + 0.03, H + m(0.2), wall_, roof, xs=(0.45, 0.55), nside=0, shape="y", rise=m(2.4), over=0.036,
                   gable=chain(lambda c, o: boards(gable)(c), attic(0.5, H + m(1.1), trim=trim, w=0.016, h=m(0.6))), extra=chain(st, q2),
                   doors=((0.50, 0.05, m(2.8)),), **kw)
        # the salmon barge boards and the pointed finials
        for x in (x0 - 0.045, x1 + 0.045):
            S.append(capsule(rot, (x, 0.52, H + m(2.8)), (x, 0.52, H + m(4.6)), 0.5, trim))
        S.append(capsule(rot, (0.5, TY1 + 0.065, H + m(2.3)), (0.5, TY1 + 0.065, H + m(3.9)), 0.5, trim))
        for x in (0.20, 0.32, 0.70, 0.82):
            S.append(chimney(rot, x, 0.52, H + m(1.8), H + m(4.4), (132, 60, 52)))
        if not alone:
            S += track_roof(rot, A0, A1, TY0 - 0.02, m(4.4), depth=0.19, sheet=sheet, post=post, n=4, drop=1.4)
            for x in row(4, A0, A1):
                for d in (-0.05, 0.05):
                    S.append(capsule(rot, (x, TY0 - 0.198, m(2.7)), (x + d, TY0 - 0.198, m(3.8)), 0.45, post))
        if name:
            S += [board(rot, 0.40, 0.60, TY1 + 0.031, m(3.7), m(4.5)), track_board(rot, 0.40, 0.60, TY0 - 0.021, m(3.7), m(4.5))]
        return S + apron(rot, TY0, TY1)
    return model


trutnov_red = _trutnov(T_RED, True)
trutnov_red.__doc__ = """Trutnov hl.n., the block of dark brick-red stone with pale rough corners, a projecting middle with its
own gable, ochre boarded gables with salmon trim and pointed finials, many brick chimneys (photos Železniční stanice Trutnov
hlavní nádraží (říjen 2026); Trutnov, hlavní nádraží, budova)"""
trutnov_white = _trutnov((244, 244, 246), False)
hostinne = _trutnov((122, 88, 78), True, (128, 78, 58), (96, 58, 48), sheet_metal((158, 72, 64)), (152, 128, 108), alone=True, name=True)
hostinne.__doc__ = "Hostinné: a longer version of the red block of Trutnov in dark red-brown sandstone, brown boarded gables, a red roof (photo Hostinne nadrazi, 2013)"


def trutnov_link(rot, snow):
    """Trutnov hl.n., the one-storey links: white, a dark red plinth, the long canopy on salmon-brown posts with brackets"""
    post = (176, 112, 88)
    S = block(rot, snow, A0, A1, TY0 + 0.02, TY1 - 0.06, m(3.9), (244, 244, 246), None, trim=T_SALMON, glass=PANE, floors=((m(1.1), m(2.9)),),
              n=5, nside=0, w=0.05, socle=(118, 54, 48), socle_z=m(0.8), shape=None)
    S.append(ridge_x(rot, snow, A0, A1, TY0 + 0.02, TY1 - 0.06, m(3.9), m(1.9), T_ROOF, 0.03))
    S += track_roof(rot, A0, A1, TY0 - 0.02, m(4.4), depth=0.19, sheet=(108, 96, 90), post=post, n=4, drop=1.4)
    for x in row(4, A0, A1):
        for d in (-0.05, 0.05):
            S.append(capsule(rot, (x, TY0 - 0.198, m(2.7)), (x + d, TY0 - 0.198, m(3.8)), 0.45, post))
    S.append(track_board(rot, 0.36, 0.64, TY0 - 0.212, m(3.9), m(4.8)))
    return S + apron(rot, TY0, TY1)


# ----------------------------------------------------------------- Náchod
N_OCHRE, N_RED, N_PANEL = (226, 168, 62), (152, 66, 50), (176, 170, 160)
NY0, NY1 = 0.32, 0.76


def _nachod(middle):
    def model(rot, snow):
        """Náchod: the upper floor ochre-orange with dark red arched window frames, corner strips and cornice, the ground floor
        of plain grey panels, a slate-grey roof (raised in the middle, with small white dormers), a row of tall brick
        chimneys, the flat grey canopy on one row of steel posts (photo Náchod - železniční stanice (stav v únoru 2020);
        the street side was not seen and follows the track side)"""
        H, slate = m(8.0), tiles((104, 102, 104), dark=0.86)
        xs = row(6, 0, 1)

        def mat(ctx):
            out = flat(N_OCHRE, 7)(ctx)
            w = wall(ctx)
            out = paint(out, w & (ctx.z < m(4.2)), N_PANEL)
            out = paint(out, w & (ctx.z < m(4.2)) & (np.mod(ctx.x, 0.10) < 0.005), (152, 146, 136))
            for f in (1, -1):
                out = arches(xs, 0.048, m(5.0), m(6.5), PANE, N_RED, f)(ctx, out)
            low = (seen(ctx) | seen(ctx, "N")) & (ctx.z < m(3.0)) & (np.abs(np.mod(ctx.x, 0.2) - 0.1) < 0.034)
            out = paint(out, low & (ctx.z > m(0.9)), (92, 104, 114))
            out = paint(out, low & (np.mod(np.floor(ctx.x / 0.2), 2) == 0), (214, 212, 204))
            out = paint(out, w & (ctx.z > m(7.5)), N_RED)
            strips = (0.02, 0.98) if middle else (0.98,)
            for c in strips:
                out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - c) < 0.026) & (ctx.z > m(4.2)), N_RED)
            return out
        S = [rot.solid(box(A0, A1, NY0, NY1, 0, H), mat=mat)]
        if middle:
            S.append(rot.solid(hip_prism(A0, A1, NY0 - 0.02, NY1 + 0.02, H, H + m(3.8), 0.62), mat=season_snow(slate, snow, 0.5)))
            for x in row(4, 0.18, 0.82):
                for y in (NY0 + 0.075, NY1 - 0.075):
                    S.append(rot.solid(lambda p, x=x, y=y: np.maximum(np.hypot(p[0] - x * TW, p[2] - (H + m(1.2)) * ZW) - 2.6, np.abs(p[1] - y * TW) - 2.4),
                                       mat=lambda ctx, x=x: paint(flat((226, 226, 222), 3)(ctx), wall(ctx) & (np.hypot((ctx.x - x) * TW, (ctx.z - H - m(1.3)) * ZW) < 1.5), (78, 84, 92))))
        else:
            S.append(ridge_x(rot, snow, A0, A1, NY0, NY1, H, m(2.6), slate, 0.02))
        for x in ((0.14, 0.40, 0.62, 0.88) if middle else (0.24, 0.72)):
            S.append(chimney(rot, x, 0.54, H + m(1.8), H + m(5.0), (146, 104, 84)))
        S.append(rot.solid(box(A0, A1, NY0 - 0.20, NY0, m(3.9), m(4.3)), (150, 152, 154), snow=True))
        S.append(rot.solid(box(A0, A1, NY0 - 0.204, NY0 - 0.196, m(3.7), m(4.45)), (118, 122, 126)))
        for x in (0.17, 0.5, 0.83):
            S.append(rot.solid(box(x - 0.008, x + 0.008, NY0 - 0.176, NY0 - 0.160, 0, m(3.9)), (140, 146, 152)))
        if middle:
            S += [track_board(rot, 0.38, 0.62, NY0 - 0.205, m(3.6), m(4.5)), board(rot, 0.38, 0.62, NY1 + 0.001, m(3.3), m(4.1))]
        return S + apron(rot, NY0, NY1)
    return model


# ----------------------------------------------------------------- Jaroměř
J_CREAM, J_STRIP, J_ROOF = (244, 230, 194), (224, 206, 166), sheet_metal((106, 96, 92))


def jaromer_block(rot, snow):
    """Jaroměř after the repair of 2024-25: a two-storey block whose two gables look at the street, cream with slightly
    darker strips and frames, brown windows, wide dark eaves (photos autobusové nádraží (1); nádraží po modernizaci 2)"""
    y0, y1, H = 0.28, 0.76, m(7.2)
    fl = ((m(1.0), m(2.8)), (m(4.7), m(6.3)))
    kw = dict(trim=J_STRIP, glass=(112, 88, 76), floors=fl, w=0.046, socle=(206, 194, 168), socle_z=m(0.7), bands=((m(3.7), m(4.1), J_STRIP),))
    S = block(rot, snow, 0.05, 0.95, y0, y1, H, J_CREAM, J_ROOF, xs=(0.41, 0.50, 0.59), nside=3, rise=m(2.2), over=0.03, extra=corners(0.05, 0.95, J_STRIP), **kw)
    for c in (0.20, 0.80):
        S += block(rot, snow, c - 0.15, c + 0.15, y0 - 0.02, y1 + 0.03, H + m(0.4), J_CREAM, J_ROOF, xs=(c - 0.065, c + 0.065), nside=0, shape="y", rise=m(2.4),
                   over=0.040, gable=attic(c, H + m(1.3), (112, 88, 76), J_STRIP, 0.016, m(0.7)), extra=corners(c - 0.15, c + 0.15, J_STRIP), **kw)
    S += [chimney(rot, 0.42, 0.52, m(9), m(11.4), (150, 96, 80)), chimney(rot, 0.58, 0.52, m(9), m(11.4), (150, 96, 80))]
    S += track_roof(rot, A0, A1, y0 - 0.02, m(3.9), depth=0.13, sheet=(120, 100, 92), post=(96, 76, 66), n=5, drop=1.0)
    return S + apron(rot, y0, y1)


def jaromer_middle(rot, snow):
    """Jaroměř, the long one-storey middle between the two blocks, a verandah towards the tracks"""
    y0, y1 = 0.28, 0.72
    S = block(rot, snow, A0, A1, y0, y1, m(4.4), J_CREAM, None, trim=J_STRIP, glass=(112, 88, 76), floors=((m(1.0), m(3.0)),), n=6, nside=0, w=0.05,
              socle=(206, 194, 168), socle_z=m(0.7), bands=((m(3.9), m(4.4), J_STRIP),), shape=None, doors=((0.50, 0.06, m(2.9)),))
    S.append(ridge_x(rot, snow, A0, A1, y0, y1, m(4.4), m(2.2), J_ROOF, 0.035))
    S += track_roof(rot, A0, A1, y0 - 0.02, m(3.9), depth=0.13, sheet=(120, 100, 92), post=(96, 76, 66), n=5, drop=1.0)
    S += [track_board(rot, 0.36, 0.64, y0 - 0.152, m(3.4), m(4.3)), board(rot, 0.38, 0.62, y1 + 0.001, m(3.2), m(3.9)), chimney(rot, 0.3, 0.5, m(5.6), m(8.0), (150, 96, 80))]
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- Jičín
def jicin_block(rot, snow):
    """Jičín, the pale yellow house of three floors under a steep brown roof with four brick chimneys, a square clock
    (photo Jičín, Staniční budova z ulice, 2023)"""
    x0, x1, y0, y1, H = 0.10, 0.90, 0.24, 0.74, m(9.2)
    fl = ((m(1.1), m(2.8)), (m(4.0), m(5.7)), (m(7.2), m(8.1)))

    def extra(ctx, out):
        s = seen(ctx)
        d = s & (np.abs(ctx.x - 0.70) < 0.030) & (np.abs(ctx.z - m(3.4)) < m(0.65))
        out = paint(out, d, (60, 60, 62))
        out = paint(out, d & (np.abs(ctx.x - 0.70) < 0.023) & (np.abs(ctx.z - m(3.4)) < m(0.5)), (240, 240, 234))
        return paint(out, d & (np.abs(ctx.x - 0.70) < 0.005) & (ctx.z > m(3.4)) & (ctx.z < m(3.8)), (40, 40, 42))
    roof = tiles((116, 92, 82), dark=0.84)
    S = block(rot, snow, x0, x1, y0, y1, H, (246, 226, 152), None, trim=(248, 248, 244), glass=PANE, floors=fl, xs=(0.20, 0.45, 0.80), nside=2, w=0.050,
              socle=(168, 156, 136), socle_z=m(0.7), bands=((m(6.3), m(6.6), (226, 202, 126)),), shape=None, extra=extra)
    S += end_gables(rot, snow, x0, x1, y0, y1, H, m(4.2), (246, 226, 152), roof, 0.026, side_attic(0.49, H + m(1.4)))
    for x in (0.18, 0.40, 0.60, 0.82):
        S.append(chimney(rot, x, 0.49, H + m(2.8), H + m(5.6), (158, 90, 72)))
    return S + apron(rot, y0, y1, (160, 156, 150), (172, 168, 160))


def _jicin_low(hall):
    def model(rot, snow):
        """Jičín, the white functionalist hall with large grid windows and a dark clinker plinth; the entrance is a deep porch on
        dark brown clinker pillars and above it a figure flies on a winged wheel (photos Jičín-nádraží2020; Staniční
        budova z ulice)"""
        y0, y1, H = 0.28, 0.74, m(4.4)
        white, clinker = (240, 240, 236), (76, 54, 50)

        def mat(ctx):
            out = flat(white, 5)(ctx)
            s, n = seen(ctx), seen(ctx, "N")
            u = np.mod(ctx.x, 0.25)
            win = (s | n) & (u > 0.035) & (u < 0.215) & (ctx.z > m(1.0)) & (ctx.z < m(3.3))
            if hall:
                win = win & ((ctx.x < 0.48) | n)
            out = paint(out, win, (84, 94, 102))
            out = paint(out, win & ((np.mod(u - 0.035, 0.045) < 0.007) | (np.mod(ctx.z - m(1.0), m(0.77)) < 0.5)), (246, 246, 244))
            return paint(out, wall(ctx) & (ctx.z < m(0.55)), clinker)

        def brick(ctx):
            out = flat(clinker, 9)(ctx)
            return np.where((np.mod(ctx.z, 1.0) < 0.25)[:, None], out + 20, out)
        S = [rot.solid(box(A0, A1 if hall else 0.94, y0, y1, 0, H), mat=mat), gutter(rot, A0, A1 if hall else 0.95, y0 - 0.012, y1 + 0.012, H, m(0.35), (222, 222, 216)),
             flat_roof(rot, A0, A1 if hall else 0.94, y0, y1, H + m(0.35), (150, 146, 140))]
        if hall:
            # the higher hall behind, the porch, its pillars and the statue on the roof's corner
            S += block(rot, snow, 0.40, 0.98, y0 + 0.03, y1 - 0.12, m(6.8), (246, 238, 212), None, trim=white, glass=(96, 108, 118), floors=((m(5.3), m(6.3)),), n=5, nside=2,
                       w=0.07, shape=None)
            S += [gutter(rot, 0.39, 0.99, y0 + 0.02, y1 - 0.11, m(6.8), m(0.35), white), flat_roof(rot, 0.40, 0.98, y0 + 0.03, y1 - 0.12, m(7.15), (150, 146, 140)),
                  rot.solid(box(0.52, 0.94, y1 - 0.002, y1 + 0.002, 0, m(3.7)), (52, 42, 40)),
                  rot.solid(box(0.50, 0.96, y1 - 0.02, y1 + 0.11, m(3.7), m(4.5)), white, snow=True)]
            for x in (0.53, 0.93):
                S.append(rot.solid(box(x - 0.022, x + 0.022, y1 + 0.062, y1 + 0.104, 0, m(3.7)), mat=brick))
            sx, sy, dark = 0.58, y1 + 0.06, (62, 54, 50)
            S += [rot.solid(box(sx - 0.030, sx + 0.030, sy - 0.026, sy + 0.026, m(4.5), m(5.5)), (92, 80, 74)),
                  rot.solid(lambda p: np.maximum(np.hypot(p[0] - (sx + 0.010) * TW, p[2] - m(6.2) * ZW) - 2.6, np.abs(p[1] - sy * TW) - 0.8), dark),
                  capsule(rot, (sx - 0.050, sy, m(6.0)), (sx + 0.045, sy, m(7.5)), 1.0, dark), capsule(rot, (sx + 0.030, sy, m(7.3)), (sx + 0.085, sy, m(7.6)), 0.55, dark),
                  capsule(rot, (sx + 0.020, sy, m(7.2)), (sx - 0.020, sy, m(8.5)), 0.6, dark), board(rot, 0.20, 0.40, y1 + 0.001, m(3.5), m(4.3)),
                  track_board(rot, 0.36, 0.64, y0, m(3.5), m(4.3))]
        return S + apron(rot, y0, y1, (160, 156, 150), (172, 168, 160))
    return model


# ----------------------------------------------------------------- Meziměstí
M_YELLOW, M_RED, M_CREAM = (238, 218, 108), (188, 74, 60), (238, 228, 196)
MY0, MY1 = 0.34, 0.64


def _mezimesti_track(rot, x0, x1):
    """the yellow wall with red arched frames, the canopy on cream iron columns with a lattice band"""
    S = track_roof(rot, x0, x1, MY0, m(5.0), depth=0.20, sheet=(140, 80, 74), post=M_CREAM, n=4, drop=2.0)

    def lattice(p):
        u = np.mod(p[0] / TW * 1.0 + p[2] / ZW * 0.013, 0.030), np.mod(p[0] / TW - p[2] / ZW * 0.013, 0.030)
        d = sd_box(p, (x0, MY0 - 0.192, m(3.5)), (x1, MY0 - 0.186, m(4.4)))
        bars = np.minimum(np.abs(u[0] - 0.015), np.abs(u[1] - 0.015)) * TW - 0.42
        rails = np.minimum(np.abs(p[2] / ZW - m(3.55)), np.abs(p[2] / ZW - m(4.35))) - 0.35
        return np.maximum(d, np.minimum(bars, rails))
    S.append(rot.solid(lattice, M_CREAM))
    for x in row(4, x0, x1):
        S.append(capsule(rot, (x, MY0 - 0.188, 0), (x, MY0 - 0.188, m(0.9)), 0.9, (74, 54, 52)))
    return S


def _mezimesti_wall(xs):
    def mat(ctx):
        out = flat(M_YELLOW, 6)(ctx)
        for f in (1, -1):
            out = arches(xs, 0.046, m(0.7), m(2.9), (226, 222, 200), M_RED, f)(ctx, out)
            on = ctx.n[:, 1] * f > 0.7
            for c in xs:
                out = paint(out, on & (np.abs(ctx.x - c) < 0.015) & (ctx.z > m(1.1)) & (ctx.z < m(2.9)), (96, 108, 116))
        out = paint(out, wall(ctx) & (ctx.z < m(0.6)), M_RED)
        return paint(out, wall(ctx) & (ctx.z > m(4.9)), (240, 232, 204))
    return mat


def mezimesti_veranda(rot, snow, x1=A1):
    """Meziměstí (1875), the long low part: to the street a glazed timber veranda, bay after bay of arched windows in cream
    frames on a red sandstone plinth, to the tracks the yellow wall with red arched frames under the canopy on slender
    columns (photos Dworzec Meziměstí; Meziměstí (train station); nástupiště obr01)"""
    H, roof = m(5.6), sheet_metal((142, 78, 72))

    def glazed(ctx):
        out = flat((244, 238, 218), 4)(ctx)
        s = along(ctx)
        u = np.mod(s, 0.0833) - 0.0417
        g = wall(ctx) & (np.abs(u) < 0.033) & (ctx.z > m(1.5)) & ((ctx.z < m(3.1)) | (np.hypot(u * TW, (ctx.z - m(3.1)) * ZW) < 0.033 * TW))
        out = paint(out, g, (112, 128, 136))
        out = paint(out, g & ((np.abs(np.mod(u, 0.022) - 0.011) < 0.0022) | (np.mod(ctx.z, m(0.8)) < 0.35)), (244, 238, 218))
        return paint(out, wall(ctx) & (ctx.z < m(0.8)), (150, 88, 72))
    S = [rot.solid(box(A0, x1, MY0, MY1, 0, H), mat=_mezimesti_wall(row(7, 0, x1 - 0.02))),
         ridge_x(rot, snow, A0, x1 + (0.02 if x1 < 1 else 0), MY0, MY1, H, m(1.9), roof, 0.02),
         rot.solid(box(A0, x1, MY1, MY1 + 0.13, 0, m(4.0)), mat=glazed)]
    top = m(4.0)
    S.append(rot.solid(lambda p: np.maximum(sd_box(p, (A0, MY1, top), (x1 + (0.01 if x1 < 1 else 0), MY1 + 0.145, top + m(1.6))),
                                            (p[2] / ZW - top - m(0.35) - m(1.1) * np.clip((MY1 + 0.145 - p[1] / TW) / 0.145, 0, 1)) * 0.8), mat=season_snow(roof, snow, 0.5)))
    for x in (0.25, 0.72):
        S.append(chimney(rot, x, 0.50, m(6.6), m(8.8), (206, 190, 170)))
    S += _mezimesti_track(rot, A0, x1)
    S += [rot.solid(box(0.44, 0.56, MY1 + 0.13, MY1 + 0.13 + 0.02 * k, 0, m(0.9) - m(0.28) * k), (176, 168, 156)) for k in (1, 2, 3)]
    S.append(track_board(rot, 0.38, 0.62, MY0 - 0.200, m(4.2), m(5.1)))
    return S + apron(rot, MY0, MY1)


def mezimesti_end(rot, snow):
    """Meziměstí, the closed end of the low part"""
    return mezimesti_veranda(rot, snow, 0.90)


def mezimesti_pavilion(rot, snow):
    """Meziměstí, the tall pavilion with the mansard roof, round dormers and a cornice (photos Meziměstí - nádraží; (train
    station); its colour today was not seen and is assumed to be the yellow and red of the track side)"""
    x0, x1, y0, y1, H = 0.08, 0.92, 0.26, 0.78, m(6.6)
    top = m(3.0)

    def mat(ctx):
        out = _mezimesti_wall(row(5, x0, x1))(ctx)
        w = wall(ctx)
        for c in (y0 + 0.13, (y0 + y1) / 2, y1 - 0.13):
            e = np.abs(ctx.n[:, 0]) > 0.7
            out = paint(out, e & (np.abs(ctx.y - c) < 0.036) & (ctx.z > m(0.6)) & (ctx.z < m(3.7)), M_RED)
            out = paint(out, e & (np.abs(ctx.y - c) < 0.022) & (ctx.z > m(1.0)) & (ctx.z < m(3.3)), (112, 122, 126))
        out = paint(out, w & (ctx.z > m(4.9)), M_YELLOW)
        out = corners(x0, x1, (244, 236, 208), 0.022, None, 1e9, y0, y1)(ctx, out)
        return paint(out, w & ((ctx.z > m(6.0)) | ((ctx.z > m(4.6)) & (ctx.z < m(5.0)))), (244, 236, 208))

    def mansard(p):
        x, y, z = p[0] / TW, p[1] / TW, p[2] / ZW
        k = 0.060 * np.clip((z - H) / top, 0, 1)
        d = np.maximum(np.maximum(x0 + 0.01 + k - x, x - x1 + 0.01 + k), np.maximum(y0 + 0.01 + k - y, y - y1 + 0.01 + k)) * TW
        return np.maximum(d, np.maximum(H - z, z - H - top) * ZW) * 0.9

    def slate(ctx):
        out = tiles((112, 104, 104), dark=0.88)(ctx)
        ns = np.abs(ctx.n[:, 1]) > np.abs(ctx.n[:, 0])
        s = np.where(ns, ctx.x - 0.5, ctx.y - (y0 + y1) / 2)
        w = np.abs(ctx.n[:, 2]) < 0.7
        for c in (-0.24, 0.0, 0.24):
            c = np.where(ns, c, c * 0.62)
            d = np.hypot((s - c) * TW, (ctx.z - H - m(1.5)) * ZW)
            out = paint(out, w & (d < 3.6), (166, 92, 66))
            out = paint(out, w & (d < 2.2), (60, 62, 66))
        return out
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=mat), gutter(rot, x0 - 0.018, x1 + 0.018, y0 - 0.018, y1 + 0.018, H, m(0.35), (244, 236, 208)),
         rot.solid(mansard, mat=slate), gutter(rot, x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, H + top, m(0.25), (150, 84, 70)),
         rot.solid(hip_prism(x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, H + top + m(0.25), H + top + m(1.4), 0.34), mat=season_snow(sheet_metal((142, 78, 72)), snow, 0.5)),
         capsule(rot, (0.5, 0.52, H + top + m(1.2)), (0.5, 0.52, H + top + m(2.4)), 0.4, (120, 124, 126))]
    # the canopy runs on along the tracks from the low part
    S += [q for q in _mezimesti_track(rot, x0, A1)]
    S.append(board(rot, 0.36, 0.64, y1 + 0.001, m(4.0), m(4.7)))
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- Ostroměř, Nový Bydžov, Česká Skalice
def towers(base, top, roof, gable, trim, belt, stone=True, quoin=None, canopy=(70, 72, 76), post=(76, 80, 84), wood=False, name="blue", vent=None):
    def model(rot, snow):
        """A square three-storey tower at each end under a low gabled roof, a two-storey part between them. Ostroměř: ochre
        sandstone blocks, dark red-brown boarded gables, black letters on a white band, a narrow dark canopy; Nový Bydžov:
        the top floor of the towers white, a grey roof, wall lanterns; Česká Skalice: plastered cream, grey-green corners, a
        dark red band and round vents (photos Ostroměř, Staniční budova; Nový-Bydžov-nádraží2022; Česká Skalice - nádraží
        (stav listopad 2024))"""
        y0, y1, H, E = 0.30, 0.72, m(6.8), m(9.6)
        fl = ((m(1.0), m(2.7)), (m(4.3), m(5.9)))
        split = m(6.9)
        bands = ((m(3.4), m(3.8), trim), (split - m(0.2), split + m(0.2), belt))

        def stones(ctx, out):
            if stone:
                out = ashlar(ctx, out, base, joint=13, vary=2.4)
            if top is not None:
                out = np.where((wall(ctx) & (ctx.z > split + m(0.2)) & (np.linalg.norm(out - np.array(base, float), axis=1) < 40))[:, None], np.array(top, float), out)
            return out

        def lamps(ctx, out):
            s = seen(ctx)
            for c in (0.36, 0.46, 0.54, 0.64):
                out = paint(out, s & (np.abs(ctx.x - c) < 0.006) & (np.abs(ctx.z - m(2.8)) < m(0.35)), (50, 48, 48))
            return out
        kw = dict(trim=(246, 244, 236), glass=PANE, w=0.040, socle=trim, socle_z=m(0.6), bands=bands)
        S = block(rot, snow, 0.26, 0.74, y0, y1, H, base, roof, floors=fl, xs=(0.33, 0.44, 0.56, 0.67), nside=0, rise=m(1.8), over=0.02,
                  extra=chain(stones, lamps if top is not None and stone else (lambda c, o: o), doors((0.385, 0.615), 0.044, m(2.6), (236, 234, 226)),
                              doors((0.50,), 0.05, m(2.7), (92, 70, 58), "S")), **kw)
        for c in (0.16, 0.84):
            vents = (lambda ctx, out, c=c: paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.hypot((ctx.x - c) * TW, (ctx.z - E - m(0.9)) * ZW) < 1.5), vent)) if vent else None
            if stone:
                g = chain(lambda ctx, out: boards(gable)(ctx), attic(c, E + m(0.9), trim=(200, 190, 176), w=0.013, h=m(0.6)))
            else:
                g = vents
            q = corners(c - 0.125, c + 0.125, quoin, 0.020, None, 1e9, y0 - 0.03, y1 + 0.03) if quoin else (lambda c_, o: o)
            S += block(rot, snow, c - 0.125, c + 0.125, y0 - 0.03, y1 + 0.03, E, base, roof, floors=fl + ((m(7.6), m(8.8)),), xs=(c,) if stone else (c - 0.05, c + 0.05),
                       nside=2, shape="y", rise=m(1.9), over=0.048, gable=g, extra=chain(stones, q), **kw)
        for x in (0.34, 0.50, 0.66):
            S.append(chimney(rot, x, 0.52, m(7.8), m(10.0), (176, 104, 82)))
        if canopy is not None:
            S += track_roof(rot, 0.02, 0.98, y0 - 0.03, m(3.7), depth=0.15, sheet=canopy, post=post, n=6, drop=0.8)
            if wood:
                for x in row(6, 0.02, 0.98):
                    S.append(rot.solid(box(x - 0.010, x + 0.010, y0 - 0.176, y0 - 0.156, 0, m(3.4)), post))
        S.append(track_board(rot, 0.40, 0.60, y0 - 0.182, m(3.0), m(3.8)))
        if name == "letters":
            S += [board(rot, 0.36, 0.64, y0 - 0.009, m(6.0), m(6.7), (240, 238, 230), (40, 40, 42), pitch=0.030), board(rot, 0.36, 0.64, y1 + 0.001, m(6.0), m(6.7), (240, 238, 230), (40, 40, 42), pitch=0.030)]
        else:
            S.append(board(rot, 0.40, 0.60, y1 + 0.001, m(5.9), m(6.7)))
        return S + apron(rot, y0, y1)
    return model


# ----------------------------------------------------------------- Smiřice
def smirice(rot, snow):
    """Smiřice (1863), a villa in pale green with darker green bands: an octagonal three-storey tower with a tent roof on the
    left, a two-storey middle with a timber arcade upstairs, on the right a projecting part with a small stepped gable; to
    the tracks a long grey lean-to on thin dark posts with a green railing (photos Smiřice, nádraží (1); Smiřice,
    železniční stanice)"""
    green, band, wood = (214, 234, 212), (132, 176, 148), (182, 98, 66)
    y0, y1 = 0.34, 0.70
    roof = sheet_metal((112, 116, 120))
    fl = ((m(1.0), m(2.7)), (m(4.6), m(6.2)))
    bands = ((m(3.5), m(3.9), band), (m(6.8), m(7.2), band))
    kw = dict(trim=(248, 248, 244), glass=(120, 92, 76), socle=(170, 176, 166), socle_z=m(0.8), bands=bands)

    def arcade(ctx, out):
        out = arches((0.36, 0.45, 0.54, 0.63), 0.040, m(1.2), m(2.3), (120, 92, 76), (248, 248, 244), 1)(ctx, out)
        s = seen(ctx) & (ctx.z > m(4.1)) & (ctx.z < m(6.8))
        out = paint(out, s & ((np.mod(ctx.x - 0.31, 0.085) < 0.012) | (ctx.z > m(6.3)) | (ctx.z < m(4.4))), wood)
        return out
    S = block(rot, snow, 0.28, 0.70, y0, y1, m(7.2), green, roof, floors=(fl[1],), xs=(0.395, 0.48, 0.565), nside=0, w=0.036, rise=m(1.6), over=0.02, extra=arcade, **kw)
    S += block(rot, snow, 0.66, 0.90, y0 - 0.02, y1 + 0.06, m(7.6), green, roof, floors=fl, xs=(0.735, 0.78, 0.825), nside=2, w=0.024, shape="hip", rise=m(1.6), over=0.022, ridge=0.2, **kw)
    # the small stepped gables
    for x, y in ((0.78, y1 + 0.062), (0.78, y0 - 0.020), (0.40, y0 - 0.001)):
        for hw, h in ((0.066, 0.3), (0.042, 0.8), (0.018, 1.3)):
            S.append(rot.solid(box(x - hw, x + hw, y - 0.012, y + 0.004, m(6.6), m(7.4 + h)), green, snow=True))
        S.append(rot.solid(box(x - 0.074, x + 0.074, y - 0.014, y + 0.006, m(7.0), m(7.25)), band))
    tx, ty, tr, T = 0.18, 0.60, 0.135, m(10.4)

    def tower(ctx):
        out = flat(green, 5)(ctx)
        w = wall(ctx)
        for a, b in ((m(3.5), m(3.9)), (m(6.8), m(7.2)), (m(9.8), m(10.4)), (0, m(0.8))):
            out = paint(out, w & (ctx.z >= a) & (ctx.z < b), band if a else (170, 176, 166))
        n = ctx.n
        ang = np.arctan2(n[:, 1], n[:, 0])
        u = -(ctx.x - tx) * np.sin(ang) + (ctx.y - ty) * np.cos(ang)          # along the facet
        for a, b, pw in ((m(1.2), m(2.8), 0.026), (m(4.6), m(6.2), 0.026), (m(7.9), m(9.1), 0.022)):
            f = w & (np.abs(u) < pw + 0.008) & (ctx.z > a - 1) & (ctx.z < b + 1)
            out = paint(out, f, (248, 248, 244))
            out = paint(out, f & (np.abs(u) < pw) & (np.abs(u) > 0.004) & (ctx.z > a) & (ctx.z < b), (120, 92, 76))
        return out
    S += [prism(rot, tx, ty, tr, 0, T, mat=tower), prism(rot, tx, ty, tr + 0.012, T - m(0.3), T + m(0.1), color=band), cone(rot, tx, ty, tr + 0.012, T + m(0.1), T + m(2.0), (128, 132, 136))]
    S += track_roof(rot, 0.02, 0.98, y0 - 0.02, m(3.6), depth=0.17, sheet=(150, 154, 156), post=(44, 48, 46), n=6, drop=1.2)
    S.append(track_board(rot, 0.42, 0.60, y0 - 0.192, m(3.1), m(3.9)))
    for z in (m(0.5), m(1.0)):
        S.append(rot.solid(box(0.04, 0.96, y0 - 0.182, y0 - 0.176, z - 0.25, z + 0.25), (66, 128, 98)))
    S.append(chimney(rot, 0.52, 0.52, m(8), m(10.4), (128, 124, 120)))
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- Rychnov nad Kněžnou
def rychnov(rot, snow):
    """Rychnov nad Kněžnou, bright yellow, two storeys, a grey roof with cut-off ends and in the middle a wide dark red-brown
    timber gable like a mountain house; low side parts and a grey veranda roof on dark posts along the tracks (photos
    staniční budova (2023); staniční budova z ulice)"""
    yellow, timber, y0, y1, H = (244, 206, 70), (112, 52, 46), 0.36, 0.74, m(6.8)
    roof = tiles((150, 150, 154), dark=0.88)
    fl = ((m(1.1), m(2.8)), (m(4.5), m(6.1)))
    S = block(rot, snow, 0.16, 0.84, y0, y1, H, yellow, None, trim=(248, 248, 244), glass=PANE, floors=fl, xs=(0.25, 0.75), nside=2, w=0.048,
              socle=(170, 92, 72), socle_z=m(0.9), shape=None)

    def clipped(p):
        """a gable roof with its ends cut off at a slant"""
        base = gable_prism(0.16 - 0.045, 0.84 + 0.045, y0 - 0.045, y1 + 0.045, H - m(0.4), H + m(3.2), "x")(p)
        x, z = p[0] / TW, p[2] / ZW
        k = 0.11 * np.clip((z - H - m(1.2)) / m(2.0), 0, 1)
        return np.maximum(base, np.maximum(0.115 + k - x, x - 0.885 + k) * TW * 0.8)
    S.append(rot.solid(clipped, mat=season_snow(roof, snow, 0.5)))

    def tri(ctx, out):
        out = boards(timber)(ctx)
        beams = (np.abs(ctx.z - H - m(0.2)) < 0.7) | (np.abs(np.abs(ctx.x - 0.5) - 0.11) < 0.007)
        out = paint(out, beams, (82, 40, 38))
        return attic(0.5, H + m(1.3), trim=(240, 238, 230), w=0.034, h=m(1.1))(ctx, out)
    S += block(rot, snow, 0.32, 0.68, y0 - 0.02, y1 + 0.03, H, yellow, roof, trim=(248, 248, 244), glass=PANE, floors=fl, xs=(0.43, 0.57), nside=0, w=0.048,
               socle=(170, 92, 72), socle_z=m(0.9), shape="y", rise=m(3.0), over=0.055, gable=tri)
    for a, b in ((0.02, 0.17), (0.83, 0.98)):
        S += block(rot, snow, a, b, y0 - 0.02, y1 - 0.12, m(3.3), yellow, sheet_metal((150, 152, 156)), trim=(248, 248, 244), glass=PANE, floors=((m(1.4), m(2.3)),), n=1, nside=1, w=0.06,
                   shape="flat")
    S += track_roof(rot, 0.0, 1.0, y0 - 0.02, m(4.1), depth=0.17, sheet=(146, 148, 152), post=(70, 60, 58), n=6, drop=1.4)
    S += [track_board(rot, 0.40, 0.60, y0 - 0.021, m(6.1), m(6.8)), board(rot, 0.19, 0.31, y1 + 0.001, m(3.1), m(3.8)), chimney(rot, 0.70, 0.55, m(9), m(11.6), (156, 140, 126))]
    return S + apron(rot, y0, y1)


# ----------------------------------------------------------------- the long two-storey houses
def long_house(base, roof, trim, floors=((m(1.0), m(2.8)), (m(4.7), m(6.3))), n=9, gable=None, corner=None, bands=(), socle=(150, 142, 130), frames=None, veranda=None,
               vroof=(120, 100, 94), extra=None, rise=m(2.6), pitch=None, forked=False, lattice=None, chims=(0.25, 0.75), chim=(160, 92, 74), gx=(0.35, 0.65), glass=PANE, vx=(0.02, 0.98)):
    def model(rot, snow):
        y0, y1, H = 0.32, 0.72, m(7.2)
        fr = frames or trim
        xs = [x for x in row(n, 0.03, 0.97) if gable is None or not gx[0] - 0.02 < x < gx[1] + 0.02]
        kw = dict(trim=fr, glass=glass, floors=floors, w=0.040, socle=socle, socle_z=m(0.7), bands=bands)
        cz = corners(0.03, 0.97, corner, 0.018, pitch, 1e9, y0, y1) if corner else (lambda c, o: o)
        ex = extra or (lambda c, o: o)
        S = block(rot, snow, 0.03, 0.97, y0, y1, H, base, None, xs=xs, nside=2, shape=None, extra=chain(ex, cz), **kw)
        S += end_gables(rot, snow, 0.03, 0.97, y0, y1, H, rise, base, roof, 0.028, side_attic(0.52, H + m(1.0), trim=fr, w=0.018, h=m(0.7)))
        if gable:
            c2 = corners(gx[0], gx[1], corner, 0.018, pitch) if corner else (lambda c, o: o)
            S += block(rot, snow, gx[0], gx[1], y0 - 0.03, y1 + 0.03, H + m(0.2), base, roof, xs=row(3, gx[0] + 0.03, gx[1] - 0.03), nside=0, shape="y", rise=rise + m(0.4), over=0.034,
                       gable=gable, extra=chain(ex, c2), **kw)
        for x in chims:
            S.append(chimney(rot, x, 0.52, H + m(1.6), H + rise + m(1.8), chim))
        if veranda:
            yv = y0 - 0.03
            S += track_roof(rot, vx[0], vx[1], yv, m(4.1), depth=0.15, sheet=vroof, post=veranda, n=6, drop=1.0)
            for x in row(6, vx[0], vx[1]):
                if forked:
                    S.append(rot.solid(box(x - 0.009, x + 0.009, yv - 0.146, yv - 0.130, 0, m(3.6)), veranda))
                    for d in (-0.045, 0.045):
                        S.append(capsule(rot, (x, yv - 0.138, m(2.3)), (x + d, yv - 0.138, m(3.7)), 0.6, veranda))
            if lattice:
                def f(p):
                    u, v = np.mod(p[0] / TW + p[2] / ZW * 0.016, 0.036), np.mod(p[0] / TW - p[2] / ZW * 0.016, 0.036)
                    d = sd_box(p, (vx[0], yv - 0.152, m(3.3)), (vx[1], yv - 0.146, m(4.2)))
                    return np.maximum(d, np.minimum(np.minimum(np.abs(u - 0.018), np.abs(v - 0.018)) * TW - 0.45, np.minimum(np.abs(p[2] / ZW - m(3.35)), np.abs(p[2] / ZW - m(4.15))) - 0.4))
                S.append(rot.solid(f, lattice))
            S.append(track_board(rot, 0.41, 0.59, yv - 0.160, m(2.8), m(3.6)))
        else:
            S.append(track_board(rot, 0.40, 0.60, y0 - 0.031, m(3.4), m(4.2)))
        S.append(board(rot, 0.41, 0.59, y1 + 0.031 if gable else y1 + 0.001, m(3.4), m(4.1)))
        return S + apron(rot, y0, y1)
    return model


def _round_window(c, z, frame, r=2.7, under=None):
    def f(ctx, out):
        on = np.abs(ctx.n[:, 1]) > 0.7
        d = np.hypot((ctx.x - c) * TW, (ctx.z - z) * ZW)
        return paint(paint(out, on & (d < r), frame), on & (d < r - 1.1), PANE)
    return f


def _brick_lines(base):
    def f(ctx, out):
        body = wall(ctx) & (np.linalg.norm(out - np.array(base, float), axis=1) < 24)
        return np.where((body & (np.mod(ctx.z, m(0.35)) < 0.35))[:, None], out + 12, out)
    return f


HR = (138, 52, 58)
hronov = long_house(HR, sheet_metal((150, 66, 62)), (128, 88, 70), gable=_round_window(0.5, m(8.5), (128, 88, 70)), corner=(128, 88, 70), bands=((m(3.7), m(4.1), (128, 88, 70)),
                    (m(6.8), m(7.2), (128, 88, 70))), socle=(170, 160, 142), frames=(214, 184, 96), veranda=(236, 226, 196), vroof=(158, 66, 62), forked=True, extra=_brick_lines(HR), pitch=m(0.9))
hronov.__doc__ = """Hronov: wine-red walls, brown brick corners and window arches, yellow frames, a centre gable with a round window, a
long red veranda roof on cream forked timber posts (photo Hronov, železniční stanice (srpen 2022); the roof was under
scaffolding and is assumed red)"""
horice = long_house((248, 238, 176), tiles((136, 94, 78), dark=0.84), (214, 214, 206), n=10, corner=(214, 214, 206), bands=((m(3.6), m(4.3), (214, 214, 206)),), frames=(140, 78, 60),
                    socle=(196, 196, 188), veranda=(232, 228, 216), vroof=(140, 82, 66), forked=True, vx=(0.24, 0.98), chims=(0.18, 0.50, 0.84))
horice.__doc__ = """Hořice v Podkrkonoší: a long two-storey house, pale yellow with pale grey bands, a brown tiled roof, a veranda on carved
white posts (photo Hořice-train-station2011a)"""
broumov = long_house((206, 192, 172), sheet_metal((166, 74, 72)), (232, 208, 130), n=8, gable=attic(0.5, m(8.6), trim=(248, 248, 244), w=0.016, h=m(0.7)), corner=(232, 208, 130),
                     frames=(248, 248, 244), bands=((m(6.9), m(7.2), (176, 58, 58)),), veranda=(128, 156, 172), vroof=(150, 172, 184), lattice=(128, 156, 172), chim=(196, 176, 150))
broumov.__doc__ = """Broumov: beige roughcast, yellow corner strips, a cross gable, a red roof with a red scalloped edge, before it a
blue-grey steel lattice canopy (photo Železniční stanice Broumov (říjen 2026))"""


def kostelec(rot, snow):
    """Červený Kostelec: cream with pink panels and a pink cornice, a wavy gable in the middle, a grey metal roof, a yellow
    stone plinth, brown windows (photo Červený Kostelec - nádraží (stav červen 2023))"""
    cream, pink, x0, x1, y0, y1, H = (250, 230, 184), (228, 162, 152), 0.08, 0.92, 0.30, 0.72, m(7.4)
    xs = (0.16, 0.26, 0.41, 0.50, 0.59, 0.74, 0.84)

    def extra(ctx, out):
        ns = np.abs(ctx.n[:, 1]) > 0.7
        for a, b in ((0.115, 0.305), (0.38, 0.62), (0.695, 0.885)):
            out = paint(out, ns & (ctx.x > a) & (ctx.x < b) & (ctx.z > m(3.4)) & (ctx.z < m(4.4)), pink)
        for c in (0.335, 0.665):
            out = paint(out, ns & (np.abs(ctx.x - c) < 0.010) & (ctx.z < m(6.7)), (238, 212, 162))
        return paint(out, wall(ctx) & (ctx.z > m(6.7)), pink)
    S = block(rot, snow, x0, x1, y0, y1, H, cream, None, trim=(238, 212, 162), glass=(118, 78, 58), floors=((m(1.2), m(2.9)), (m(4.8), m(6.3))), xs=xs, nside=2, w=0.042,
              socle=(206, 168, 104), socle_z=m(0.9), shape=None, extra=chain(extra, doors((0.41, 0.59), 0.042, m(2.7), (118, 78, 58))))
    S.append(rot.solid(hip_prism(x0 - 0.02, x1 + 0.02, y0 - 0.02, y1 + 0.02, H, H + m(3.0), 0.5), mat=season_snow(sheet_metal((168, 170, 174)), snow, 0.5)))

    def wavy(p):
        x, z = p[0] / TW, p[2] / ZW
        u = np.abs(x - 0.5) / 0.19
        top = H + m(0.7) + m(2.3) * np.clip(np.cos(np.clip(u, 0, 1) * np.pi / 2), 0, 1) ** 0.75
        d = np.maximum((np.abs(x - 0.5) - 0.19) * TW, np.maximum(H * ZW - p[2], (z - top) * 0.55 * ZW))
        return np.maximum(d, np.minimum(np.abs(p[1] - (y1 + 0.004) * TW), np.abs(p[1] - (y0 - 0.004) * TW)) - 1.1)

    def face(ctx):
        out = flat(cream, 5)(ctx)
        ns = np.abs(ctx.n[:, 1]) > 0.7
        for c in (0.44, 0.50, 0.56):
            out = paint(out, ns & (np.abs(ctx.x - c) < 0.015) & (ctx.z > H + m(0.7)) & (ctx.z < H + m(1.9)), (118, 78, 58))
        return out
    S.append(rot.solid(wavy, mat=face, snow=True))
    S.append(rot.solid(gable_prism(0.36, 0.64, y0, y1, H, H + m(2.4), "y"), mat=season_snow(sheet_metal((168, 170, 174)), snow, 0.5)))
    for x in (x0 + 0.02, x1 - 0.02):
        S.append(rot.solid(box(x - 0.018, x + 0.018, y1 - 0.02, y1 + 0.012, H, H + m(0.9)), cream, snow=True))
    for c in (0.41, 0.59):
        S.append(rot.solid(box(c - 0.032, c + 0.032, y0 - 0.045, y0, m(2.8), m(3.05)), (126, 98, 80), snow=True))
    S += [track_board(rot, 0.41, 0.59, y0, m(3.5), m(4.3)), board(rot, 0.41, 0.59, y1 + 0.001, m(3.5), m(4.3))]
    return S + apron(rot, y0, y1)


def starkoc(rot, snow):
    """Starkoč, the junction: grey plaster with red brick corners, a cross gable, a dark red roof and a large dark red canopy
    on forked posts that wraps round the house (photo Starkoč - nádraží (stav červen 2023))"""
    grey, brick, dred = (206, 200, 190), (164, 78, 60), (134, 50, 48)
    x0, x1, y0, y1, H = 0.20, 0.82, 0.32, 0.70, m(7.0)
    roof = sheet_metal((124, 58, 56))
    fl = ((m(1.0), m(2.7)), (m(4.8), m(6.2)))
    kw = dict(trim=(248, 248, 244), glass=PANE, floors=fl, w=0.044, socle=(176, 168, 154), socle_z=m(0.6), bands=((m(6.5), m(7.0), brick),))
    S = block(rot, snow, x0, x1, y0, y1, H, grey, None, xs=(0.58, 0.67, 0.76), nside=2, shape=None, extra=corners(x0, x1, brick, 0.020, None, 1e9, y0, y1), **kw)
    S += end_gables(rot, snow, x0, x1, y0, y1, H, m(2.6), grey, roof, 0.034, side_attic(0.51, H + m(1.0)))
    S += block(rot, snow, 0.24, 0.52, y0 - 0.035, y1 + 0.035, H + m(0.3), grey, roof, xs=(0.33, 0.43), nside=0, shape="y", rise=m(2.8), over=0.036,
               gable=attic(0.38, H + m(1.3), w=0.013, h=m(0.6)), extra=corners(0.24, 0.52, brick, 0.018), **kw)
    # the canopy: a ring round three sides, its sheet falling outwards
    X0, X1, Y0, Y1, z = 0.04, 0.98, y0 - 0.20, y1 + 0.10, m(4.4)

    def ring(p):
        x, y = p[0] / TW, p[1] / TW
        dx, dy = np.maximum(x0 - x, x - x1) / 0.16, np.maximum(y0 - y, y - y1) / 0.20
        k = np.clip(np.maximum(dx, dy), 0, 1)
        d = np.maximum(sd_box(p, (X0, Y0, z - 6), (X1, Y1, z + 2)), -sd_box(p, (x0, y0, 0), (x1, y1, z + 9)))
        zz = p[2] / ZW
        return np.maximum(d, np.maximum(zz - (z - 2.4 * k + 0.5), (z - 2.4 * k - 0.5) - zz) * 0.8)
    S.append(rot.solid(ring, mat=season_snow(sheet_metal((132, 64, 60)), snow, 0.5)))
    posts = [(x, Y0 + 0.014) for x in row(5, X0, X1)] + [(X1 - 0.014, y) for y in (0.34, 0.56)] + [(X0 + 0.014, y) for y in (0.34, 0.56)] + [(x, Y1 - 0.012) for x in (0.14, 0.86)]
    for x, y in posts:
        S.append(rot.solid(box(x - 0.010, x + 0.010, y - 0.010, y + 0.010, 0, z - 2.0), dred))
        if y < 0.2:
            for d in (-0.05, 0.05):
                S.append(capsule(rot, (x, y, m(2.2)), (x + d, y, m(3.7)), 0.6, dred))
    S += [track_board(rot, 0.40, 0.58, Y0 - 0.002, m(3.0), m(3.8)), board(rot, 0.58, 0.76, y1 + 0.001, m(3.6), m(4.2), (240, 240, 236), (40, 60, 130)), chimney(rot, 0.60, 0.51, m(8.4), m(10.8), (150, 120, 104))]
    return S + apron(rot, y0, y1)


def small_house(base, gwall, roof, trim, bracket, plinth, diamonds=False):
    def model(rot, snow):
        """The small plan of Adršpach and Rokytnice v Orlických horách: a gabled end and a low part under deep eaves. Adršpach:
        yellow walls, blue-grey gables, dark slate, yellow brackets; Rokytnice: the gable clad in grey slate diamonds, dark red
        trim (photos Adršpach (Adersbach) - train station; Rokytnice v Orlických Horách staniční budova (listopad 2026))"""
        y0, y1, H = 0.34, 0.70, m(3.8)
        win = ((m(1.0), m(2.5)),)
        rf = season_snow(roof, snow, 0.5)

        def clad(ctx, out):
            if diamonds:
                body = wall(ctx) & (np.linalg.norm(out - np.array(gwall, float), axis=1) < 26)
                s = along(ctx) * TW
                d = (np.mod(s + ctx.z * ZW, 4.2) < 0.7) | (np.mod(s - ctx.z * ZW, 4.2) < 0.7)
                out = np.where((body & d)[:, None], out - 16, out)
            return out
        S = block(rot, snow, 0.34, 0.95, y0, y1, H, base, None, trim=trim, glass=PANE, floors=win, xs=(0.46, 0.66, 0.86), nside=1, w=0.05, socle=plinth, socle_z=m(0.8), shape=None,
                  extra=doors((0.56, 0.76), 0.05, m(2.6), (116, 70, 50)))
        S += end_gables(rot, snow, 0.20, 0.95, y0, y1, H, m(2.6), gwall, roof, 0.040, side_attic(0.52, H + m(0.9), trim=trim))
        S += block(rot, snow, 0.07, 0.36, y0 - 0.09, y1 + 0.03, H + m(0.5), gwall, roof, trim=trim, glass=PANE, floors=win, xs=(0.155, 0.275), nside=2, w=0.044, socle=plinth, socle_z=m(0.8),
                   shape="y", rise=m(2.7), over=0.042, gable=chain(clad, attic(0.215, H + m(1.4), trim=trim)), extra=clad)
        S += track_roof(rot, 0.36, 0.99, y0, m(3.7), depth=0.12, sheet=(112, 108, 108), post=bracket, n=0 if not diamonds else 4, drop=1.2)
        if not diamonds:
            for x in (0.44, 0.60, 0.76, 0.92):
                S.append(capsule(rot, (x, y0 - 0.002, m(2.3)), (x, y0 - 0.095, m(3.4)), 0.6, bracket))
        S += [chimney(rot, 0.62, 0.52, m(5.4), m(7.4), (150, 92, 78)), track_board(rot, 0.13, 0.30, y0 - 0.092, m(3.0), m(3.8)), board(rot, 0.56, 0.76, y1 + 0.001, m(2.7), m(3.4))]
        return S + apron(rot, y0, y1)
    return model


STONE = (206, 180, 132)
MODELS = {
    "hkk_hradec_front": hradec_front, "hkk_hradec_tower": hradec_tower, "hkk_hradec_wing": _hradec_wing(False), "hkk_hradec_end": _hradec_wing(True),
    "hkk_hradec_terminal": hradec_terminal_hall,
    "hkk_trutnov_red": trutnov_red, "hkk_trutnov_white": trutnov_white, "hkk_trutnov_link": trutnov_link, "hkk_hostinne": hostinne,
    "hkk_nachod_middle": _nachod(True), "hkk_nachod_side": _nachod(False), "hkk_jaromer_block": jaromer_block, "hkk_jaromer_middle": jaromer_middle,
    "hkk_jicin_block": jicin_block, "hkk_jicin_hall": _jicin_low(True), "hkk_jicin_wing": _jicin_low(False),
    "hkk_mezimesti_pavilion": mezimesti_pavilion, "hkk_mezimesti_veranda": mezimesti_veranda, "hkk_mezimesti_end": mezimesti_end,
    "hkk_ostromer": towers(STONE, None, tiles((88, 86, 88), dark=0.86), (112, 62, 54), (222, 204, 164), (222, 204, 164), name="letters"),
    "hkk_novy_bydzov": towers((212, 184, 136), (244, 242, 236), sheet_metal((140, 142, 146)), (128, 66, 54), (244, 242, 236), (244, 242, 236), canopy=(150, 70, 60), post=(140, 62, 54)),
    "hkk_skalice": towers((248, 230, 192), None, sheet_metal((98, 102, 108)), None, (232, 214, 174), (166, 64, 54), stone=False, quoin=(150, 170, 160), canopy=(136, 142, 146),
                          post=(142, 54, 46), wood=True, vent=(170, 60, 50)),
    "hkk_smirice": smirice, "hkk_rychnov": rychnov, "hkk_hronov": hronov, "hkk_horice": horice, "hkk_broumov": broumov, "hkk_kostelec": kostelec, "hkk_starkoc": starkoc,
    "hkk_adrspach": small_house((246, 220, 130), (188, 200, 210), tiles((106, 100, 100), dark=0.86), (248, 248, 244), (236, 190, 72), (182, 176, 166)),
    "hkk_rokytnice": small_house((226, 222, 212), (208, 206, 200), tiles((150, 150, 154), dark=0.88), (176, 60, 62), (164, 54, 54), (186, 182, 172), diamonds=True),
}

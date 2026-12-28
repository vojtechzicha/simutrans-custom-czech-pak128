"""More station houses of the Jihočeský kraj: České Budějovice, Soběslav, the bus station hall of Tábor (group StationsJHC) and the house with the tower-like end block that serves many stations (group Stations). After the list of the Jihočeský
timetable session (stations_rail.md nos. 1, 17, 33; stations_road.md no. 7; 28 December 2026) and the photographs on Wikimedia Commons named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_cyl_z
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_kvk import arc_attic, arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_ulk2 import mirror, strips
from village import flat, m, sheet_metal, tiles

STREET, TRACK, PANE = (176, 170, 160), (172, 166, 156), (84, 92, 100)

# ----------------------------------------------------------------- České Budějovice
CB, CB_LIGHT, CB_DARK, CB_SLATE, CB_DOME = (232, 212, 172), (246, 232, 200), (62, 52, 48), sheet_metal((92, 104, 122)), (104, 92, 86)


def _cb_wall(H, bands, xs, rows, w=0.044, arch=True):
    def f(ctx, out):
        side_ = np.abs(ctx.n[:, 2]) < 0.5
        out = np.where((side_ & (ctx.z < m(4.2)) & (np.mod(ctx.z, m(0.75)) < m(0.13)))[:, None], out - 20, out)
        for z, h in bands:
            out = paint(out, side_ & (np.abs(ctx.z - z) < h), CB_LIGHT)
        for face in ("S", "N"):
            for z0, sp in rows:
                out = arches(ctx, out, xs, w, z0, sp, CB_DARK, CB_LIGHT, face=face)
        return out
    return f


def cb_wing(rot, snow, a=0.0, b=1.0):
    """České Budějovice (1908, repaired 2020-24), a two-storey wing: sand-cream plaster, tall dark windows under small arches, a wavy cornice, a grey slate roof, along the tracks the lean-to roof of platform 1 (photo Nádražní budova, České
    Budějovice 2024 (01))"""
    n = max(1, int(round((b - a) * 7)))
    xs = [a + (b - a) * (i + 0.5) / n for i in range(n)]
    H = m(8.8)
    S = block(rot, snow, a, b, 0.36, 0.72, H, CB, CB_SLATE, trim=CB_LIGHT, glass=CB_DARK, floors=(), xs=[], nside=0, shape="x", rise=m(1.7), over=0.0, noise=4, socle=(196, 180, 150), socle_z=m(0.7),
              extra=_cb_wall(H, ((m(4.3), 0.6), (H - m(0.3), 0.7)), xs, ((m(0.8), m(2.7)), (m(5.0), m(7.1)))))
    S.append(rot.solid(lambda p: np.maximum(np.maximum(a * TW - p[0], p[0] - b * TW), np.maximum((np.abs(p[1] / TW - 0.722) - 0.010) * TW, np.maximum(H - 0.4 - p[2] / ZW, p[2] / ZW - H - 0.6 - 1.5 * np.abs(np.cos(np.pi * (p[0] / TW - a) * n / (b - a)))) * ZW * 0.6)), CB_LIGHT, snow=True))
    return S + ([*_cb_lean(rot, a, b), *apron(rot, 0.5, 0.5, STREET, (190, 188, 182))] if b - a > 0.99 else [])


def _cb_lean(rot, a, b):
    return track_roof(rot, a, b, 0.36, m(4.6), depth=0.155, sheet=(132, 138, 144), post=(66, 72, 82), n=5, drop=0.9)


def cb_end(flip):
    def model(rot, snow):
        """České Budějovice, an end: the three-storey corner block with a flat curved gable, a grey-blue hipped slate roof and a brick chimney"""
        X = mirror(flip)
        a, b = X(0.18, 0.96)
        H, xc = m(12.0), (a + b) / 2
        xs = [a + (b - a) * (i + 0.5) / 5 for i in range(5)]

        def f(ctx, out):
            out = _cb_wall(H, ((m(4.3), 0.6), (m(8.2), 0.4), (H - m(0.3), 0.7)), xs, ((m(0.8), m(2.7)),))(ctx, out)
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), np.minimum(np.abs(ctx.y - 0.33), np.abs(ctx.y - 0.76)))
            return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.020) & (ctx.z > m(4.3)), CB_LIGHT)
        S = block(rot, snow, a, b, 0.33, 0.76, H, CB, CB_SLATE, trim=CB_LIGHT, glass=CB_DARK, floors=((m(5.0), m(7.4)), (m(9.0), m(10.9))), xs=xs, w=0.044, nside=3, shape="hip", rise=m(2.2), ridge=0.35, over=0.016, frame=0.010, noise=4, socle=(196, 180, 150), socle_z=m(0.7), extra=f)
        S += [arc_attic(rot, xc, 0.115, 0.768, H - 0.3, m(2.0), CB_LIGHT, t=0.026), chimney(rot, xc + 0.10, 0.52, H + m(0.8), H + m(3.6), (166, 88, 66))]
        for x in (a + 0.02, b - 0.02, xc - 0.13, xc + 0.13):
            S.append(rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.762, 0.010, H - 0.3, H + m(1.0)), CB_LIGHT, snow=True))
        return S + cb_wing(rot, snow, *X(0.0, 0.18)) + _cb_lean(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, (190, 188, 182))
    return model


def cb_hall(rot, snow):
    """České Budějovice, the high hall: a broad dome-like roof of dark metal, cut off flat on top by a dark balustrade with a small lantern, before it two square towers with obelisks on their corners, between them one tall window in a lattice
    pattern under a curved gable, below it a flat dark canopy with a round clock and brown doors (photos Nádražní budova, České Budějovice 2024 (01) and (09))"""
    H, T, yf = m(11.4), m(14.0), 0.80

    def hall(ctx):
        out = flat(CB, 4)(ctx)
        side_ = np.abs(ctx.n[:, 2]) < 0.5
        out = np.where((side_ & (ctx.z < m(4.2)) & (np.mod(ctx.z, m(0.75)) < m(0.13)))[:, None], out - 20, out)
        for z in (m(4.4), H - m(0.4)):
            out = paint(out, side_ & (np.abs(ctx.z - z) < 0.6), CB_LIGHT)
        g = seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.105) & (ctx.z > m(5.2)) & (ctx.z < m(10.6))
        out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.120) & (ctx.z > m(4.9)) & (ctx.z < m(10.9)), CB_LIGHT)
        u, v = np.mod((ctx.x - 0.5) * TW + ctx.z * 1.1, 6.0), np.mod((ctx.x - 0.5) * TW - ctx.z * 1.1, 6.0)
        out = paint(paint(out, g, (232, 214, 168)), g & ((u < 0.9) | (v < 0.9)), CB_DARK)
        out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.10) & (ctx.z < m(2.9)), (96, 62, 46))
        return paint(out, seen(ctx, "N") & (np.mod(ctx.x - 0.5 + 0.07, 0.14) < 0.050) & (np.abs(ctx.x - 0.5) < 0.28) & (ctx.z > m(5.6)) & (ctx.z < m(9.0)), CB_DARK)
    S = [rot.solid(box(0.10, 0.90, 0.30, yf - 0.05, 0, H), mat=hall)]

    def dome(p):
        z = (p[2] / ZW - H) / m(4.2)
        k = np.sqrt(np.clip(1 - np.clip(z, 0, 1) ** 1.8 * 0.72, 0, 1))
        return np.maximum(np.maximum(np.abs(p[0] / TW - 0.5) - 0.345 * k, np.abs(p[1] / TW - 0.52) - 0.205 * k) * TW * 0.8, np.maximum(-z, z - 1) * m(4.2) * ZW)

    def skin(ctx):
        out = flat(CB_DOME, 5)(ctx)
        s = np.where(np.abs(ctx.n[:, 0]) > np.abs(ctx.n[:, 1]), ctx.y, ctx.x)
        return np.where((np.mod(s, 0.034) < 0.006)[:, None], out - 16, out)

    def rail(ctx):
        return np.where(((np.mod(ctx.x + ctx.y, 0.024) < 0.010) | (np.abs(ctx.n[:, 2]) > 0.5))[:, None], np.array((48, 44, 46), float), np.array((92, 84, 80), float))
    Z = H + m(4.2)
    S += [rot.solid(dome, mat=skin, snow=True), rot.solid(box(0.31, 0.69, 0.40, 0.64, Z - 0.2, Z + m(0.8)), mat=rail), rot.solid(box(0.325, 0.675, 0.415, 0.625, Z + m(0.8) - 0.1, Z + m(0.8) + 0.2), (104, 98, 94), snow=True), rot.solid(lambda p: sd_cyl_z(p, 0.5, 0.52, 0.026, Z, Z + m(1.7)), (58, 52, 52)),
          rot.solid(lambda p: sd_cyl_z(p, 0.5, 0.52, 0.006, Z, Z + m(3.0)), (40, 38, 42))]
    for a, b in ((0.15, 0.36), (0.64, 0.85)):
        xc = (a + b) / 2

        def f(ctx, out, xc=xc):
            side_ = np.abs(ctx.n[:, 2]) < 0.5
            for z in (m(4.4), m(8.0), T - m(0.4)):
                out = paint(out, side_ & (np.abs(ctx.z - z) < 0.6), CB_LIGHT)
            return arches(ctx, out, (xc,), 0.060, m(0.9), m(2.7), CB_DARK, CB_LIGHT)
        S += block(rot, snow, a, b, yf - 0.16, yf + 0.02, T, CB, None, trim=CB_LIGHT, glass=CB_DARK, floors=((m(5.2), m(7.2)), (m(8.8), m(10.8))), xs=(xc - 0.045, xc + 0.045), w=0.040, nside=2, shape=None, frame=0.009, noise=4, extra=f)
        S += [gutter(rot, a - 0.010, b + 0.010, yf - 0.17, yf + 0.03, T - 0.2, m(0.4), CB_LIGHT), flat_roof(rot, a - 0.01, b + 0.01, yf - 0.17, yf + 0.03, T + m(0.4) - 0.4, (120, 112, 104))]
        for x in (a + 0.012, b - 0.012):
            for y in (yf - 0.148, yf + 0.008):
                S.append(rot.solid(lambda p, x=x, y=y: np.maximum((np.maximum(np.abs(p[0] / TW - x), np.abs(p[1] / TW - y)) - 0.012 * np.clip(1 - (p[2] / ZW - T) / m(2.6), 0, 1)) * TW, np.maximum(T - p[2] / ZW, p[2] / ZW - T - m(2.6)) * ZW), (74, 62, 60)))
    S += [arc_attic(rot, 0.5, 0.135, yf - 0.045, H - 0.4, m(2.5), CB_LIGHT, t=0.030), rot.solid(lambda p: np.maximum(np.hypot(p[0] - 0.5 * TW, (p[2] / ZW - H - m(1.0)) * ZW) - 3.2, np.abs(p[1] - (yf - 0.028) * TW) - 0.8), (196, 172, 126))]
    S += [rot.solid(box(0.36, 0.64, yf - 0.05, yf + 0.13, m(3.3), m(3.8)), (58, 54, 56), snow=True), rot.solid(lambda p: np.maximum(np.hypot(p[0] - 0.5 * TW, (p[2] / ZW - m(4.7)) * ZW) - 3.0, np.abs(p[1] - (yf + 0.125) * TW) - 0.6), mat=lambda ctx: np.where((np.hypot((ctx.x - 0.5) * TW, (ctx.z - m(4.7)) * ZW) < 2.3)[:, None], np.array((248, 248, 244), float), np.array((48, 46, 50), float)))]
    return S + cb_wing(rot, snow, 0.0, 0.10) + cb_wing(rot, snow, 0.90, 1.0) + _cb_lean(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, (190, 188, 182))


# ----------------------------------------------------------------- Soběslav
def sobeslav(rot, snow):
    """Soběslav (repaired, May 2023): a long two-storey house, warm yellow with slightly paler strips, a wine-red roof, white windows, in the end gable a small round window and the name in black on white, along the track a light veranda with a pale
    sheet roof on thin grey posts (photo Soběslav, opravená nádražní budova)"""
    a, b, y0, y1, H, Y = 0.05, 0.95, 0.37, 0.71, m(8.0), (248, 204, 104)
    from stations_regular import end_gables

    def gab(ctx, out):
        e = np.abs(ctx.n[:, 0]) > 0.7
        out = paint(out, e & (np.hypot((ctx.y - 0.54) * TW, (ctx.z - H - m(1.4)) * ZW) < 2.0), PANE)
        return paint(out, e & (np.abs(ctx.y - 0.54) < 0.070) & (np.abs(ctx.z - H - m(0.2)) < m(0.32)), (246, 246, 242))
    kw = dict(trim=(252, 250, 240), glass=PANE, frame=0.007, noise=4, socle=(188, 170, 128), socle_z=m(0.6))
    S = block(rot, snow, a, b, y0, y1, H, Y, None, floors=((m(1.1), m(2.8)), (m(4.8), m(6.4))), n=8, w=0.044, nside=2, shape=None, extra=strips(a, b, y0, y1, (252, 222, 146), 0.022, ((m(3.9), 0.6), (H - m(0.3), 0.6))), **kw)
    S += end_gables(rot, snow, a, b, y0, y1, H, m(2.9), Y, tiles((142, 58, 56), dark=0.86), 0.030, gab) + [chimney(rot, x, 0.55, H + m(1.8), H + m(3.8), (214, 176, 120)) for x in (0.24, 0.52, 0.78)]
    return S + track_roof(rot, 0.16, 0.95, y0, m(4.1), depth=0.150, sheet=(196, 198, 194), post=(150, 154, 156), n=6, drop=0.7) + [track_board(rot, 0.44, 0.62, 0.218, m(2.9), m(3.7))] + apron(rot, 0.5, 0.5, STREET, (184, 178, 168))


# ----------------------------------------------------------------- the house with the tower-like end
def tower_end(wall, strip, roof, both=False, foot=(168, 158, 144), annex=None, veranda=None):
    def model(rot, snow):
        """A house of the Emperor Franz Joseph Railway (1869-71): a long two-storey part with its eaves to the track and at one end, or at both, a narrow block one storey higher that turns its gable to the track like a tower, with corner strips and a
        small round window in the gable (photos Železniční stanice Třeboň (září 2026); Suchdol nad Lužnicí, nádraží)"""
        y0, y1, H, T = 0.36, 0.70, m(7.2), m(10.4)
        kw = dict(trim=(250, 250, 244), glass=PANE, frame=0.007, noise=4, socle=foot, socle_z=m(0.8))
        T0 = ((0.06, 0.31), (0.69, 0.94)) if both else ((0.62, 0.90),)
        a, b = (0.30, 0.70) if both else (0.10, 0.63)
        S = block(rot, snow, a, b, y0, y1, H, wall, roof, floors=((m(1.1), m(2.8)), (m(4.4), m(6.0))), n=5, w=0.042, nside=0 if both else 2, shape="x", rise=m(1.9), over=0.012 if both else 0.022, extra=strips(a, b, y0, y1, strip, 0.0 if both else 0.018, ((m(3.7), 0.5),)), **kw)
        for c, d in T0:
            xc = (c + d) / 2
            S += block(rot, snow, c, d, y0 - 0.035, y1 + 0.035, T, wall, roof, floors=((m(1.1), m(2.8)), (m(4.4), m(6.0)), (m(7.8), m(9.3))), n=2, w=0.042, nside=3, shape="y", rise=m(2.2), over=0.030, extra=strips(c, d, y0 - 0.035, y1 + 0.035, strip, 0.024, ((m(3.7), 0.5), (m(7.0), 0.5))),
                       gable=lambda ctx, out, xc=xc: paint(out, np.hypot((ctx.x - xc) * TW, (ctx.z - T - m(0.8)) * ZW) < 2.0, strip), **kw)
        S += [chimney(rot, x, 0.55, H + m(1.0), H + m(3.4), (168, 96, 78)) for x in ((0.42, 0.58) if both else (0.22, 0.46))]
        if annex:
            S += block(rot, snow, 0.90, 1.0, 0.36, 0.62, m(3.6), annex, roof, floors=((m(1.2), m(2.6)),), n=1, w=0.044, nside=1, shape="x", rise=m(1.1), over=0.010, **kw)
        if veranda:
            S += track_roof(rot, 0.04, 0.62, y0, m(4.0), depth=0.145, sheet=veranda[0], post=veranda[1], n=5, drop=0.7)
        return S + [track_board(rot, 0.30 if not both else 0.41, 0.48 if not both else 0.59, y0 - (0.150 if veranda else 0.004), m(3.3) if not veranda else m(2.8), m(4.1) if not veranda else m(3.6))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


# ----------------------------------------------------------------- Tábor, the bus station hall
WHITE, BROWN, STONE = (240, 240, 236), (84, 56, 46), (94, 72, 66)


def _tabor_low(rot, a, b):
    y0, y1, H = 0.30, 0.74, m(6.4)

    def w(ctx):
        out = flat(WHITE, 4)(ctx)
        f = (np.abs(ctx.n[:, 1]) > 0.7)
        for z0, z1 in ((m(1.7), m(2.7)), (m(4.2), m(5.5))):
            g = f & (ctx.z > z0) & (ctx.z < z1) & (np.abs(np.mod(ctx.x - a, 0.20) - 0.10) < 0.034)
            out = paint(out, g, (92, 104, 112))
        st = ctx.z < m(1.2)
        return np.where(st[:, None], np.where((np.mod(ctx.z, 1.0) < 0.28)[:, None], np.array(STONE, float) - 16, flat(STONE, 8)(ctx)), out)
    return [rot.solid(box(a, b, y0, y1, 0, H), mat=w), rot.solid(box(a, b, y0 - 0.02, y1 + 0.03, H, H + m(0.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.6)[:, None], flat((128, 120, 114), 6)(ctx), np.array(BROWN, float)), snow=True)]


def tabor_bus_wing(rot, snow):
    """Tábor, the bus station, a low white wing of the hall with its dark brown roof edge on a foot of brown stone (photo Tábor, autobusové nádraží, hala)"""
    return _tabor_low(rot, 0.0, 1.0) + apron(rot, 0.5, 0.5, STREET, (168, 166, 162))


def tabor_bus_hall(rot, snow):
    """Tábor, the bus station hall: a tall glazed front under a flat arch, all in dark brown ribs, between low white wings (the same photograph)"""
    r, y0, y1, H = 0.40, 0.28, 0.77, m(9.4)

    def top(p):
        return H * np.sqrt(np.clip(1 - (np.abs(p[0] / TW - 0.5) / (r + 0.02)) ** 2.3, 0, 1)) + m(1.2)

    def hall(p):
        return np.maximum(np.maximum((np.abs(p[0] / TW - 0.5) - r) * TW, np.maximum(y0 * TW - p[1], p[1] - y1 * TW)), np.maximum(-p[2] / ZW, p[2] / ZW - top(p)) * ZW * 0.6)

    def shell(p):
        return np.maximum(np.maximum((np.abs(p[0] / TW - 0.5) - r - 0.012) * TW, np.maximum((y0 - 0.02) * TW - p[1], p[1] - (y1 + 0.03) * TW)), np.maximum(top(p) - 0.2 - p[2] / ZW, p[2] / ZW - top(p) - 1.5) * ZW * 0.6)

    def w(ctx):
        out = flat((104, 116, 120), 5)(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = np.where((f & ((np.mod(ctx.x - 0.5 + 0.02, 0.040) < 0.010) | (np.mod(ctx.z, m(2.1)) < 0.6)))[:, None], np.array(BROWN, float), out)
        out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.12) & (np.abs(ctx.z - m(3.4)) < m(0.4)), (244, 240, 232))
        out = paint(out, seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.10) & (np.abs(ctx.z - m(3.4)) < m(0.22)) & (np.mod(ctx.x, 0.020) < 0.013), (214, 92, 40))
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - m(6.8)) * ZW)
        return paint(paint(out, seen(ctx, "S") & (d < 5.0), (60, 42, 36)), seen(ctx, "S") & (d < 3.8), (226, 222, 212))
    S = [rot.solid(hall, mat=w), rot.solid(shell, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.25)[:, None], flat((112, 84, 72), 6)(ctx), np.array(BROWN, float)), snow=True)]
    return S + _tabor_low(rot, 0.0, 0.10) + _tabor_low(rot, 0.90, 1.0) + apron(rot, 0.5, 0.5, STREET, (168, 166, 162))


RED = sheet_metal((196, 48, 46))
MODELS = {"jhc_cb_left": cb_end(True), "jhc_cb_right": cb_end(False), "jhc_cb_wing": cb_wing, "jhc_cb_hall": cb_hall, "jhc_sobeslav": sobeslav, "jhc_tabor_bus_hall": tabor_bus_hall, "jhc_tabor_bus_wing": tabor_bus_wing,
          "jhc_tower_ochre": tower_end((232, 182, 92), (248, 234, 200), tiles((150, 70, 56), dark=0.86), veranda=((128, 74, 60), (92, 60, 48))), "jhc_tower_pale": tower_end((246, 224, 164), (252, 244, 218), tiles((178, 88, 62), dark=0.86), annex=(246, 224, 164)),
          "jhc_tower_lemon": tower_end((250, 240, 176), (252, 252, 250), RED, foot=(142, 60, 60), annex=(248, 240, 196)), "jhc_tower_both": tower_end((248, 184, 62), (252, 244, 220), sheet_metal((190, 58, 52)), both=True)}

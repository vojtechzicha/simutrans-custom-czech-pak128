"""The other station buildings of the Karlovarský kraj (group StationsKVK): Kraslice, Nová Role, Nové Sedlo u Lokte, Chodov, Vojtanov, Hazlov, Rotava, Mariánské Lázně město, Dolní Žandov, Lipová u Chebu, Lázně Kynžvart, Aš město, Karlovy Vary-Dvory, Vojkovice nad Ohří, Hřebeny, Potůčky, the funiculars Imperial
and Diana, the bus station house of Chodov, the airport and the market hall of Karlovy Vary. After the list of the Karlovarský timetable session (registers/KVK/2026-12-28/stations_rail.md nos. 21, 24, 25, 27-36, 41, 42, 45 and stations_road.md nos. 1, 9, 10, 12, 18) and the photographs on Wikimedia Commons named per
model; atlasdrah.net (2023) was looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule
from stationkit import apron, block, chimney, clock, letters, paint, seen, track_roof
from stations import box, gutter, row
from stations_lbk2 import arched, then
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import brick_rows, clipped_roof, end_gables, planks
from stations_ulk2 import strips
from stations_vys import _Turned
from stations_vys3 import _granite, cross_gable, post
from village import flat, gable_prism, gable_roof, m, season_snow, sheet_metal, tiles

STREET, TRACK, PANE = (174, 170, 160), (180, 176, 168), (84, 92, 100)
KW = dict(glass=PANE, frame=0.007, noise=4)
TWO = ((m(1.1), m(2.8)), (m(4.5), m(6.1)))


def timbered(field, wood, pitch=0.075, braces=True, rows=(m(1.9),)):
    """half-timbering: posts, rails and slanting braces on a light field"""
    def f(ctx, z0=0.0, h=m(3.4)):
        out = flat(field, 5)(ctx)
        s = np.abs(ctx.n[:, 2]) < 0.5
        u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        k = np.mod(u, pitch) / pitch
        on = (k < 0.14) | np.any([np.abs(ctx.z - z0 - r) < 0.35 for r in rows], axis=0) | (ctx.z - z0 < 0.6)
        if braces:
            t = np.clip((ctx.z - z0) / h, 0, 1)
            on |= (np.abs(np.abs(k - 0.57) - 0.40 * np.abs(2 * t - 1)) < 0.075) & (np.mod(np.floor(u / pitch), 3) == 1)
        return paint(out, s & on, wood)
    return f


def windows(xs, w, z0, z1, trim=(244, 242, 236), face="xy", ys=()):
    def f(ctx, out):
        for axis, cs in (("x", xs), ("y", ys)):
            u, face_ = (ctx.x, np.abs(ctx.n[:, 1]) > 0.7) if axis == "x" else (ctx.y, np.abs(ctx.n[:, 0]) > 0.7)
            for c in cs:
                out = paint(out, face_ & (np.abs(u - c) < w / 2 + 0.007) & (ctx.z > z0 - 0.5) & (ctx.z < z1 + 0.5), trim)
                out = paint(out, face_ & (np.abs(u - c) < w / 2) & (np.abs(u - c) > 0.003) & (ctx.z > z0) & (ctx.z < z1), PANE)
        return out
    return f


# ----------------------------------------------------------------- Kraslice
KR_W, KR_R, KR_V = (218, 158, 64), (150, 58, 58), (196, 158, 104)


def _kr_veranda(rot, a, b, y0, z=m(3.9)):
    S = track_roof(rot, a, b, y0, z, depth=0.17, sheet=KR_R, post=(184, 104, 66), n=max(2, round((b - a) * 6)), drop=0.7)
    return S + [rot.solid(box(a, b, y0 - 0.170, y0 - 0.162, z - m(0.95), z - m(0.25)), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.z * 0.012, 0.022) < 0.009)[:, None], np.array((132, 98, 62), float), np.array(KR_V, float)))]


def kraslice_house(rot, snow):
    """Kraslice, the classical house of 1886: worn ochre-yellow, one storey with a row of tiny square windows under the eaves, in the middle a pediment with a round window over three half-round ones, a red-brown hipped roof, along the tracks the veranda of light brown timber with lattice (photos Kraslice nádraží srpen 2021;
    Kraslice nádraží duben 2026)"""
    y0, y1, H, R = 0.42, 0.78, m(6.0), sheet_metal(KR_R)
    small = [c for c in np.linspace(0.08, 0.30, 4)] + [c for c in np.linspace(0.70, 0.92, 4)]
    S = block(rot, snow, 0.03, 0.97, y0, y1, H, KR_W, R, trim=(232, 214, 184), floors=((m(0.9), m(3.0)),), xs=(0.09, 0.19, 0.29, 0.71, 0.81, 0.91), w=0.046, nside=3, shape="hip", rise=m(2.1), ridge=0.7, over=0.020, socle=(150, 138, 122), socle_z=m(0.6), extra=then(windows(small, 0.026, m(4.6), m(5.3), (240, 226, 200)), strips(0.03, 0.97, y0, y1, (230, 206, 170), 0.014, ((m(4.0), 0.7),))), **KW)
    a, b, yn, ys = 0.35, 0.65, y0 - 0.020, y1 + 0.020
    S += block(rot, snow, a, b, yn, ys, H, KR_W, None, trim=(232, 214, 184), floors=((m(0.9), m(3.0)),), n=3, w=0.050, nside=0, shape=None, extra=then(arched((0.42, 0.50, 0.58), ((0, m(4.7)),), 0.050, (236, 214, 180)), strips(a, b, yn, ys, (230, 206, 170), 0.014, ((m(4.0), 0.7), (H - m(0.2), 0.8)))), **KW)
    S += cross_gable(rot, snow, a, b, yn, ys, H, m(2.2), lambda ctx: np.where((np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(0.75)) * ZW) < 1.9)[:, None], np.array(PANE, float), flat(KR_W, 5)(ctx)), R, 0.022)
    return S + _kr_veranda(rot, 0.0, 1.0, yn) + [chimney(rot, x, 0.60, H + m(1.4), H + m(3.0), (166, 88, 70)) for x in (0.26, 0.74)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def kraslice_timber(rot, snow):
    """Kraslice, the long low house beside it: black-brown timbers with white fields under a red-brown sheet roof, small gables (atlasdrah.net, 2023, looked at only)"""
    T, y0, y1, H, R = timbered((236, 234, 226), (62, 46, 40)), 0.42, 0.74, m(3.6), sheet_metal(KR_R)
    wall = lambda ctx: windows((0.12, 0.27, 0.42, 0.57, 0.72, 0.87), 0.042, m(1.1), m(2.6), ys=(0.52, 0.64))(ctx, T(ctx))
    S = [rot.solid(box(0.03, 0.97, y0, y1, 0, H), mat=wall)] + end_gables(rot, snow, 0.03, 0.97, y0, y1, H, m(2.3), planks((78, 58, 48)), R, 0.030)
    S += [rot.solid(gable_prism(0.62, 0.84, y0 - 0.03, y1 + 0.03, 0, H + m(1.6), "y"), mat=T), rot.solid(gable_roof(0.595, 0.865, y0 - 0.055, y1 + 0.055, H - m(0.3), H + m(2.2), 1.5, "y"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, x, 0.58, H + m(1.5), H + m(3.2), (166, 88, 70)) for x in (0.24, 0.50)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def kraslice_passage(rot, snow):
    """Kraslice, the open passage between the two houses under the veranda (the same pictures)"""
    S = _kr_veranda(rot, 0.0, 1.0, 0.40) + [rot.solid(box(0.0, 1.0, 0.40, 0.76, m(3.7), m(4.0)), mat=sheet_metal(KR_R), snow=True), rot.solid(box(0.0, 1.0, 0.752, 0.76, m(2.9), m(3.7)), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.z * 0.012, 0.022) < 0.009)[:, None], np.array((132, 98, 62), float), np.array(KR_V, float)))]
    S += [rot.solid(box(x - 0.008, x + 0.008, y - 0.008, y + 0.008, 0, m(3.8)), (184, 104, 66)) for x in (0.10, 0.37, 0.63, 0.90) for y in (0.56, 0.75)]
    return S + [rot.solid(box(x - 0.08, x + 0.08, 0.60, 0.63, m(0.4), m(0.55)), (150, 106, 70)) for x in (0.24, 0.76)] + apron(rot, 0.5, 0.5, STREET, STREET)


# ----------------------------------------------------------------- Nová Role
def nova_role(rot, snow):
    """Nová Role: cream-yellow with orange-brown corner blocks, above the two storeys an attic floor of dark timbers with cream fields under a half-hipped black roof with a small gable of the same timbers, a veranda with a black roof on thin posts, a pavilion at each end (atlasdrah.net, 2023, looked at only)"""
    W, Q, R, D = (244, 226, 164), (224, 154, 72), sheet_metal((70, 76, 80)), (62, 62, 58)
    a, b, y0, y1, H, A = 0.29, 0.71, 0.38, 0.74, m(6.9), m(8.6)
    q = strips(a, b, y0, y1, Q, 0.022, ((m(3.8), 0.6),))

    def ex(ctx, out):
        c = q(ctx, out)
        return np.where((np.mod(ctx.z, m(0.8)) < m(0.55))[:, None], c, out)
    kw = dict(trim=(248, 244, 226), socle=(176, 106, 78), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, a, b, y0, y1, H, W, None, floors=TWO, n=4, w=0.042, nside=2, extra=ex, **kw)
    T = timbered((244, 230, 186), D, pitch=0.045, rows=(m(0.8),))
    S += [rot.solid(box(a - 0.012, b + 0.012, y0 - 0.012, y1 + 0.012, H, A), mat=lambda ctx: windows((0.38, 0.62), 0.040, H + m(0.45), H + m(1.35), ys=(0.50, 0.62))(ctx, T(ctx, H, m(1.7))))]
    S += clipped_roof(_Turned(rot), snow, y0 - 0.012, y1 + 0.012, a - 0.012, b + 0.012, A, m(2.6), lambda ctx: T(ctx, A, m(2.0)), R, over=0.036, at=0.40, depth=0.10, t=1.4)
    S += clipped_roof(rot, snow, 0.41, 0.59, y0 - 0.036, y1 + 0.036, A - m(0.2), m(2.6), lambda ctx: T(ctx, A, m(2.0)), R, over=0.030, at=0.55, depth=0.07, t=1.4)
    for x0, x1 in ((0.02, 0.13), (0.87, 0.98)):
        S += block(rot, snow, x0, x1, y0 - 0.09, y1 - 0.06, m(3.4), W, None, floors=((m(1.1), m(2.6)),), n=1, w=0.046, nside=2, extra=strips(x0, x1, y0 - 0.09, y1 - 0.06, Q, 0.014), **kw) + [rot.solid(box(x0 - 0.016, x1 + 0.016, y0 - 0.11, y1 - 0.04, m(3.4), m(3.75)), (76, 80, 84), snow=True)]
    S += [rot.solid(box(0.13, 0.29, y0 + 0.08, y1 - 0.06, 0, m(3.4)), W), rot.solid(box(0.71, 0.87, y0 + 0.08, y1 - 0.06, 0, m(3.4)), W)] + track_roof(rot, 0.12, 0.88, y0 + 0.08, m(4.0), depth=0.21, sheet=(76, 80, 84), post=D, n=8, drop=0.8)
    return S + [chimney(rot, 0.62, 0.60, m(10.4), m(12.4), (236, 190, 80)), track_board(rot, 0.41, 0.59, y0 - 0.134, m(3.1), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------- Nové Sedlo
def _bands(ctx, zs, hw, frame, panel, pitch=0.055):
    """long bands of framed windows"""
    out = flat(panel, 4)(ctx)
    s = np.abs(ctx.n[:, 2]) < 0.5
    u = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
    for z in zs:
        g = s & (np.abs(ctx.z - z) < hw)
        out = paint(paint(out, g, frame), g & (np.mod(u, pitch) > 0.008) & (np.abs(ctx.z - z) < hw - 0.6), PANE)
    return out


NS_P, NS_F, NS_B = (112, 62, 54), (206, 196, 184), (128, 70, 56)


def sedlo_wing(rot, snow):
    """Nové Sedlo u Lokte, the long late socialist wing: two storeys of brown-framed windows in bands over a ground floor of dark red-brown tiles, a flat roof (atlasdrah.net, May 2023, looked at only)"""
    y0, y1, H = 0.34, 0.72, m(9.4)

    def w(ctx):
        out = _bands(ctx, (m(5.0), m(7.8)), m(0.95), NS_F, NS_P)
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.5))
        out = np.where(low[:, None], brick_rows(NS_B)(ctx, flat(NS_B, 8)(ctx)), out)
        return paint(out, low & (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.z - m(2.0)) < m(0.7)) & (np.mod(ctx.x, 0.166) < 0.080), PANE)
    return [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=w), gutter(rot, 0.0, 1.0, y0 - 0.010, y1 + 0.010, H - 0.2, m(0.4), (198, 192, 182)), flat_roof(rot, 0.0, 1.0, y0 - 0.010, y1 + 0.010, H + m(0.4) - 0.6, (138, 134, 128))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def sedlo_entrance(rot, snow):
    """Nové Sedlo u Lokte, the entrance: a block of light travertine with four high upright pillars and dark glass between them, a blue board on top; to the tracks a bright blue glazed block (the same pictures)"""
    TR, y0, y1, H = (214, 204, 182), 0.34, 0.72, m(9.4)

    def main(ctx):
        out = _bands(ctx, (m(5.0), m(7.8)), m(0.95), NS_F, NS_P)
        n = seen(ctx, "N") & (np.abs(ctx.x - 0.5) < 0.17) & (ctx.z > m(3.6))
        out = paint(out, n, (44, 112, 188))
        out = paint(out, n & (np.abs(ctx.z - m(6.4)) < m(1.1)) & (np.mod(ctx.x, 0.056) > 0.008), PANE)
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.5))
        return np.where(low[:, None], brick_rows(NS_B)(ctx, flat(NS_B, 8)(ctx)), out)

    def trav(ctx):
        out = flat(TR, 8)(ctx)
        return np.where((((np.mod(ctx.z, m(0.9)) < 0.3) | (np.mod(ctx.x + ctx.y, 0.05) < 0.003)) & (np.abs(ctx.n[:, 2]) < 0.5))[:, None], out - 18, out)
    S = [rot.solid(box(0.0, 1.0, y0, y1, 0, H), mat=main), flat_roof(rot, 0.0, 1.0, y0, y1, H - 0.3, (138, 134, 128)), rot.solid(box(0.22, 0.78, y1, y1 + 0.03, 0, m(10.2)), (52, 48, 52))]
    S += [rot.solid(box(a, b, y1 - 0.02, y1 + 0.09, 0, z), mat=trav, snow=True) for a, b, z in ((0.18, 0.31, m(11.2)), (0.38, 0.45, m(11.0)), (0.53, 0.60, m(11.0)), (0.67, 0.82, m(11.9)))]
    return S + [rot.solid(box(0.36, 0.64, y1 + 0.05, y1 + 0.07, m(10.4), m(11.3)), (36, 74, 168)), rot.solid(box(0.18, 0.82, y1 + 0.09, y1 + 0.16, 0, m(0.3)), (186, 180, 170)), track_board(rot, 0.40, 0.60, y0 - 0.004, m(8.6), m(9.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def chodov(rot, snow):
    """Chodov, the new house of February 2024: a low long wedge of light grey concrete with upright grooves and grass on its roof, rising from the ground at one end, at the other a flat roof that sticks far out over the entrance on dark square pillars, a glass hall under it, the blue board on the edge (after the words of the
    list, which saw the designer's pictures; no photograph of the finished house seen)"""
    C, y0, y1 = (196, 196, 190), 0.34, 0.72

    def top(x):
        return m(0.6) + m(3.4) * np.clip((0.97 - x) / 0.55, 0, 1)

    def wedge(p):
        x, z = p[0] / TW, p[2] / ZW
        return np.maximum(sd_box(p, (0.30, y0, 0), (0.97, y1, m(5))), (z - top(x)) * ZW * 0.85)

    def groove(ctx):
        out = flat(C, 5)(ctx)
        grass = ctx.n[:, 2] > 0.5
        out = np.where(((np.mod(ctx.x + ctx.y, 0.016) < 0.006) & ~grass)[:, None], out - 20, out)
        return np.where(grass[:, None], flat((112, 142, 82), 18)(ctx), out)
    S = [rot.solid(wedge, mat=groove, snow=True), rot.solid(box(0.14, 0.32, y0 + 0.04, y1 - 0.04, 0, m(3.8)), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.y, 0.045) < 0.007)[:, None], np.array((62, 66, 72), float), np.array((112, 134, 146), float)))]
    S += [rot.solid(box(0.02, 0.46, y0 - 0.02, y1 + 0.02, m(3.8), m(4.6)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((112, 142, 82), 18)(ctx), np.array(C, float)), snow=True)] + [rot.solid(box(0.045, 0.065, y, y + 0.02, 0, m(3.8)), (66, 70, 76)) for y in (y0 + 0.02, y1 - 0.04)]
    return S + [track_board(rot, 0.12, 0.30, y0 - 0.024, m(3.85), m(4.55))] + apron(rot, 0.5, 0.5, (190, 188, 182), (190, 188, 182))


# ----------------------------------------------------------------- Vojtanov
VO_R, VO_B = (150, 56, 60), (214, 200, 172)


def vojtanov_block(rot, snow):
    """Vojtanov, the former border station, the block at each end: three storeys under a low hipped roof, the end walls dark wine red, the walls to the track and the street beige, round arches below (atlasdrah.net, May 2023, looked at only; photo Bahnhof Vojtanov, Empfangsgebäude (Gleisseite))"""
    a, b, y0, y1, H = 0.08, 0.92, 0.38, 0.76, m(10.2)
    fl = ((m(1.0), m(2.4)), (m(4.6), m(6.2)), (m(7.6), m(9.1)))

    def f(ctx, out):
        body = np.linalg.norm(out - np.array(VO_B, float), axis=1) < 26
        return paint(out, body & (np.abs(ctx.n[:, 0]) > 0.7), VO_R)
    S = block(rot, snow, a, b, y0, y1, H, VO_B, sheet_metal((106, 78, 72)), trim=(226, 208, 184), floors=fl, n=6, w=0.044, nside=3, shape="hip", rise=m(1.9), ridge=0.6, over=0.040, socle=(150, 142, 132), socle_z=m(0.6), extra=then(f, arched(row(6, a, b), ((0, m(2.4)),), 0.044, (226, 208, 184), y0, y1, 3)), **KW)
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.3), depth=0.16, sheet=(84, 70, 68), post=(150, 140, 126), n=2, drop=0.2) + [chimney(rot, x, 0.57, H + m(1.0), H + m(2.6), (160, 96, 80)) for x in (0.36, 0.64)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def vojtanov_hall(rot, snow):
    """Vojtanov, the very long one-storey hall between the blocks with round-arched doors, over its whole length a canopy on curved iron brackets (the same pictures)"""
    y0, y1, H = 0.38, 0.72, m(4.6)
    xs = tuple((i + 0.5) / 7 for i in range(7))
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, VO_B, sheet_metal((122, 74, 68)), trim=(226, 208, 184), floors=((m(0.8), m(2.6)),), xs=xs, w=0.056, nside=0, shape="x", rise=m(1.6), over=0.018, socle=(150, 142, 132), socle_z=m(0.6), extra=arched(xs, ((0, m(2.6)),), 0.056, (196, 176, 150)), **KW)
    S += track_roof(rot, 0.0, 1.0, y0, m(4.3), depth=0.16, sheet=(84, 70, 68), post=(150, 140, 126), n=0, drop=0.2)
    S += [rot.solid(lambda p, x=x, z=z, y=y: sd_capsule(p, (x, y0, m(2.6)), (x, y, z), 0.45), (150, 140, 126)) for x in xs for y, z in ((y0 - 0.07, m(3.7)), (y0 - 0.15, m(4.0)))]
    return S + [chimney(rot, 0.5, 0.55, H + m(0.9), H + m(2.4), (160, 96, 80))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------- one tile each
def hazlov(rot, snow):
    """Hazlov: a slim cream block of three storeys under a low hipped roof with deep eaves, small windows on the top floor, below a black-brown canopy with a hanging lattice edge, a low wing with round-arched windows on one side (photo Hazlov (nádraží) 2008-11-01)"""
    W, y0, y1, H = (236, 224, 188), 0.38, 0.74, m(9.8)
    kw = dict(trim=(206, 202, 192), socle=(166, 160, 150), socle_z=m(0.6), **KW)
    S = block(rot, snow, 0.28, 0.72, y0, y1, H, W, sheet_metal((92, 74, 68)), floors=((m(1.1), m(2.8)), (m(4.5), m(6.2)), (m(7.9), m(8.8))), n=5, w=0.034, nside=3, shape="hip", rise=m(1.7), ridge=0.3, over=0.046, extra=strips(0.28, 0.72, y0, y1, (208, 206, 198), 0.012, ((m(3.8), 0.6), (m(7.2), 0.5))), **kw)
    S += block(rot, snow, 0.72, 0.96, y0 + 0.03, y1 - 0.04, m(3.6), W, None, floors=((m(1.0), m(2.2)),), n=3, w=0.044, nside=2, shape=None, extra=arched(row(3, 0.72, 0.96), ((0, m(2.2)),), 0.044, (206, 202, 192)), **kw) + [rot.solid(gable_roof(0.70, 0.98, y0 + 0.005, y1 - 0.015, m(3.5), m(5.0), 1.3, "x"), mat=season_snow(sheet_metal((92, 74, 68)), snow, 0.5))]
    S += track_roof(rot, 0.22, 0.78, y0, m(3.8), depth=0.13, sheet=(70, 58, 54), post=(70, 56, 50), n=5, drop=0.6) + [rot.solid(box(0.22, 0.78, y0 - 0.132, y0 - 0.126, m(2.7), m(3.2)), mat=lambda ctx: np.where((np.mod(ctx.x, 0.018) < 0.009)[:, None], np.array((70, 56, 50), float), np.array((132, 116, 100), float)))]
    return S + [chimney(rot, 0.5, 0.56, H + m(1.2), H + m(2.8), (160, 96, 78)), track_board(rot, 0.41, 0.59, y0 - 0.004, m(6.4), m(7.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


RO_W, RO_T = (232, 172, 66), (246, 240, 222)


def rotava(rot, snow):
    """Rotava: a long two-storey house, orange-ochre with cream-white bands, corner strips and frames, a grey sheet roof with two small gables near the ends (photos Rotava vlaková stanice (1) and (2))"""
    a, b, y0, y1, H, R = 0.03, 0.97, 0.38, 0.72, m(7.0), sheet_metal((146, 148, 148))
    kw = dict(trim=RO_T, socle=(160, 152, 140), socle_z=m(0.5), shape=None, floors=TWO, **KW)
    S = block(rot, snow, a, b, y0, y1, H, RO_W, None, xs=(0.065, 0.335, 0.42, 0.505, 0.59, 0.675, 0.935), w=0.036, nside=3, extra=strips(a, b, y0, y1, RO_T, 0.016, ((m(3.8), 0.8), (H - m(0.2), 0.7))), **kw)
    S += clipped_roof(_Turned(rot), snow, y0, y1, a, b, H, m(2.5), flat(RO_W, 4), R, over=0.030, at=0.60, depth=0.08, t=1.4)
    for c in (0.20, 0.81):
        S += block(rot, snow, c - 0.085, c + 0.085, y0 - 0.020, y1 + 0.020, H, RO_W, None, n=2, w=0.034, nside=0, extra=strips(c - 0.085, c + 0.085, y0 - 0.020, y1 + 0.020, RO_T, 0.016, ((m(3.8), 0.8),)), **kw) + cross_gable(rot, snow, c - 0.085, c + 0.085, y0 - 0.020, y1 + 0.020, H, m(1.7), lambda ctx, c=c: paint(flat(RO_W, 4)(ctx), np.hypot((ctx.x - c) * TW, (ctx.z - H - m(0.55)) * ZW) < 1.3, PANE), R, 0.030)
    return S + [chimney(rot, x, 0.55, H + m(1.7), H + m(3.6), (168, 146, 124)) for x in (0.38, 0.50, 0.62)] + [track_board(rot, 0.60, 0.76, y0 - 0.004, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def rotava_shed(rot, snow):
    """Rotava, the goods shed: black-brown timbers with ochre fields on a stone foot, a wide grey roof on brackets; good beside any old station (atlasdrah.net, 2023, looked at only)"""
    T, y0, y1, H = timbered((214, 158, 78), (66, 48, 38), pitch=0.095, rows=(m(2.6),)), 0.34, 0.74, m(4.8)

    def w(ctx):
        out = T(ctx, m(1.0), m(3.8))
        d = (np.abs(ctx.n[:, 1]) > 0.7) & ((np.abs(ctx.x - 0.30) < 0.060) | (np.abs(ctx.x - 0.70) < 0.060)) & (ctx.z > m(1.0)) & (ctx.z < m(3.6))
        out = np.where(d[:, None], planks((98, 66, 46), 0.014)(ctx), out)
        return np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(1.0)))[:, None], _granite((150, 144, 134))(ctx), out)
    S = [rot.solid(box(0.10, 0.90, y0, y1, 0, H), mat=w)] + end_gables(rot, snow, 0.10, 0.90, y0, y1, H, m(2.4), lambda ctx: T(ctx, H, m(2.4)), sheet_metal((146, 148, 146)), 0.060)
    S += [rot.solid(box(0.12, 0.88, y0 - 0.055, y0, 0, m(1.0)), mat=_granite((150, 144, 134)), snow=True)] + [rot.solid(lambda p, x=x, y=y, e=e: sd_capsule(p, (x, y, m(3.4)), (x, e, m(4.5)), 0.5), (66, 48, 38)) for x in (0.12, 0.37, 0.63, 0.88) for y, e in ((y0, y0 - 0.055), (y1, y1 + 0.055))]
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


def lazne_mesto(rot, snow):
    """Mariánské Lázně město: a two-storey flat-roofed box, the ground floor of glass between slanting pillars of cream stone, a flat brown roof edge sticking out all round above it, the upper floor half pale grey with a balcony, half dusty pink with the blue board (atlasdrah.net, April 2023, looked at only)"""
    y0, y1, zf, H = 0.34, 0.72, m(3.6), m(7.2)

    def up(ctx):
        out = np.where((ctx.x > 0.46)[:, None], flat((206, 204, 194), 4)(ctx), flat((184, 122, 134), 4)(ctx))
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.62) < 0.10) & (ctx.z > m(4.7)) & (ctx.z < m(6.5)) & (np.mod(ctx.x, 0.066) > 0.008)
        return paint(out, g, PANE)
    S = [rot.solid(box(0.24, 0.76, y0 + 0.05, y1 - 0.03, 0, zf), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.y, 0.052) < 0.007)[:, None], np.array((180, 184, 184), float), np.array((98, 116, 126), float))), rot.solid(box(0.22, 0.78, y0 + 0.02, y1, zf + m(0.4), H), mat=up), flat_roof(rot, 0.22, 0.78, y0 + 0.02, y1, H - 0.2, (142, 138, 132)), gutter(rot, 0.215, 0.785, y0 + 0.015, y1 + 0.005, H - 0.3, 0.8, (168, 160, 150)), rot.solid(box(0.12, 0.88, y0 - 0.06, y1 + 0.05, zf, zf + m(0.45)), (118, 92, 76), snow=True)]

    def pillar(p, x, y):
        w = 0.030 + 0.016 * np.clip(1 - p[2] / ZW / zf, 0, 1)
        return np.maximum(np.maximum((np.abs(p[0] / TW - x) - w) * TW, (np.abs(p[1] / TW - y) - 0.026) * TW) * 0.95, np.maximum(-p[2], p[2] - zf * ZW))
    S += [rot.solid(lambda p, x=x, y=y: pillar(p, x, y), mat=_granite((216, 200, 160))) for x in (0.22, 0.50, 0.78) for y in (y0 + 0.02, y1 - 0.02)] + [rot.solid(box(0.47, 0.78, y0 - 0.035, y0 - 0.028, m(4.1), m(5.0)), mat=planks((112, 78, 58), 0.4)), rot.solid(box(0.47, 0.78, y0 - 0.034, y0 - 0.026, m(4.6), m(5.0)), (112, 78, 58))]
    return S + [track_board(rot, 0.25, 0.43, y0 + 0.014, m(5.5), m(6.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def zandov(rot, snow):
    """Dolní Žandov: warm yellow with cream-white corner blocks, bands and frames, two storeys and seven windows, over the middle three a broad clipped gable of dark red-brown boards, a dark grey roof (photo Dolní Žandov vlakové nádraží (2))"""
    W, T, R, a, b, y0, y1, H = (240, 208, 134), (248, 240, 218), sheet_metal((96, 98, 102)), 0.12, 0.88, 0.36, 0.72, m(7.2)
    kw = dict(trim=T, socle=(170, 160, 146), socle_z=m(0.6), shape=None, floors=TWO, **KW)
    S = block(rot, snow, a, b, y0, y1, H, W, None, xs=(0.18, 0.27, 0.73, 0.82), w=0.042, nside=3, extra=strips(a, b, y0, y1, T, 0.018, ((m(3.8), 0.8), (H - m(0.2), 0.7))), **kw) + [rot.solid(gable_roof(a - 0.04, b + 0.04, y0 - 0.04, y1 + 0.04, H - m(0.2), H + m(2.4), 1.5, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(a, b, y0, y1, H - 0.2, H + m(1.9), "x"), mat=planks((104, 44, 42)))]
    S += block(rot, snow, 0.34, 0.66, y0 - 0.02, y1 + 0.02, H, W, None, n=3, w=0.044, nside=0, extra=strips(0.34, 0.66, y0 - 0.02, y1 + 0.02, T, 0.018, ((m(3.8), 0.8),)), **kw)
    S += clipped_roof(rot, snow, 0.34, 0.66, y0 - 0.02, y1 + 0.02, H, m(3.0), lambda ctx: windows((0.47, 0.53), 0.030, H + m(0.5), H + m(1.3))(ctx, planks((104, 44, 42))(ctx)), R, over=0.044, at=0.55, depth=0.08, t=1.4)
    return S + [chimney(rot, x, 0.54, H + m(1.6), H + m(3.4), (150, 142, 134)) for x in (0.24, 0.76)] + [track_board(rot, 0.41, 0.59, y0 - 0.024, m(3.4), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def lipova(rot, snow):
    """Lipová u Chebu: small, pink plaster in blocks with cream corner stones and frames, one storey with a two-storey gabled part, wine-red gable edges, grey-brown roof, a low pink pavilion at one side (photo Lipová u Chebu - nádraží, budova)"""
    W, T, R = (198, 108, 112), (238, 222, 190), sheet_metal((122, 116, 110))
    y0, y1 = 0.36, 0.72

    def quoin(a, b, ya, yb):
        q = strips(a, b, ya, yb, T, 0.022)
        return lambda ctx, out: np.where((np.mod(ctx.z, m(0.9)) < m(0.6))[:, None], q(ctx, brick_rows(W, -10)(ctx, out)), brick_rows(W, -10)(ctx, out))
    kw = dict(trim=T, socle=(164, 156, 144), socle_z=m(0.8), shape=None, **KW)
    S = block(rot, snow, 0.12, 0.46, y0 + 0.02, y1 - 0.02, m(4.6), W, None, floors=((m(1.3), m(3.0)),), n=2, w=0.050, nside=3, extra=quoin(0.12, 0.46, y0 + 0.02, y1 - 0.02), **kw) + end_gables(rot, snow, 0.12, 0.50, y0 + 0.02, y1 - 0.02, m(4.6), m(3.2), W, R, 0.034)
    S += block(rot, snow, 0.44, 0.70, y0 - 0.02, y1 + 0.02, m(7.0), W, None, floors=((m(1.3), m(3.0)), (m(4.8), m(6.3))), n=2, w=0.046, nside=2, extra=quoin(0.44, 0.70, y0 - 0.02, y1 + 0.02), **kw) + cross_gable(rot, snow, 0.44, 0.70, y0 - 0.02, y1 + 0.02, m(7.0), m(2.4), flat(W, 5), R, 0.038)
    S += block(rot, snow, 0.70, 0.92, y0 + 0.04, y1 - 0.06, m(3.4), W, None, floors=((m(1.2), m(2.6)),), n=2, w=0.050, nside=2, extra=quoin(0.70, 0.92, y0 + 0.04, y1 - 0.06), **kw) + [rot.solid(gable_roof(0.69, 0.945, y0 + 0.01, y1 - 0.03, m(3.3), m(4.7), 1.3, "x"), mat=season_snow(R, snow, 0.5))]
    return S + [chimney(rot, 0.33, 0.54, m(6.6), m(8.4), (210, 200, 184)), track_board(rot, 0.48, 0.66, y0 - 0.024, m(3.6), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def kynzvart(rot, snow):
    """Lázně Kynžvart: strong yellow with pale violet-grey corner strips, a long two-storey part and at one end a three-storey cross part with its gable to the track, dark grey roof (photo Lázně Kynžvart - nádraží, budova z perónu)"""
    W, T, R, y0, y1 = (240, 194, 84), (204, 200, 210), sheet_metal((100, 102, 106)), 0.36, 0.74
    kw = dict(trim=T, socle=(166, 160, 154), socle_z=m(0.5), shape=None, **KW)
    S = block(rot, snow, 0.32, 0.94, y0 + 0.03, y1 - 0.03, m(6.8), W, None, floors=((m(1.1), m(2.7)), (m(4.4), m(5.9))), n=6, w=0.040, nside=2, extra=strips(0.32, 0.94, y0 + 0.03, y1 - 0.03, T, 0.014, ((m(3.7), 0.5),)), **kw) + end_gables(rot, snow, 0.28, 0.94, y0 + 0.03, y1 - 0.03, m(6.8), m(2.4), W, R, 0.028)
    S += block(rot, snow, 0.07, 0.34, y0 - 0.02, y1 + 0.02, m(9.4), W, None, floors=((m(1.1), m(2.7)), (m(4.2), m(5.6)), (m(7.2), m(8.6))), n=2, w=0.044, nside=3, extra=strips(0.07, 0.34, y0 - 0.02, y1 + 0.02, T, 0.016), **kw) + cross_gable(rot, snow, 0.07, 0.34, y0 - 0.02, y1 + 0.02, m(9.4), m(2.3), lambda ctx: paint(flat(W, 4)(ctx), np.hypot((ctx.x - 0.205) * TW, (ctx.z - m(10.3)) * ZW) < 1.7, T), R, 0.034)
    return S + [chimney(rot, 0.62, 0.55, m(8.6), m(10.4), (150, 142, 134)), track_board(rot, 0.12, 0.29, y0 - 0.024, m(5.9), m(6.7))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def as_mesto(rot, snow):
    """Aš město: strong lemon yellow with brick-red bands, window caps and roof edges, a bright red sheet roof, two storeys, a tiny gable in the middle, a low wing at both ends, a veranda on dark red carved posts (atlasdrah.net, May 2023, looked at only)"""
    W, T, R, y0, y1, H = (246, 218, 66), (194, 92, 62), sheet_metal((200, 72, 60)), 0.38, 0.72, m(6.8)

    def caps(xs):
        return lambda ctx, out: paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & np.any([(np.abs(ctx.x - c) < 0.030) & (np.abs(ctx.z - z - m(0.28)) < m(0.2)) for c in xs for z in (m(2.8), m(6.0))], axis=0), T)
    kw = dict(trim=(246, 244, 236), socle=T, socle_z=m(0.5), shape=None, **KW)
    xs = row(6, 0.20, 0.80)
    S = block(rot, snow, 0.20, 0.80, y0, y1, H, W, None, floors=((m(1.1), m(2.8)), (m(4.5), m(6.0))), xs=xs, w=0.040, nside=2, extra=then(strips(0.20, 0.80, y0, y1, T, 0.0, ((m(3.8), 0.6), (H - m(0.2), 0.6))), caps(xs)), **kw) + end_gables(rot, snow, 0.20, 0.80, y0, y1, H, m(2.5), W, R, 0.030)
    S += cross_gable(rot, snow, 0.43, 0.57, y0 - 0.006, y1 + 0.006, H - m(0.3), m(1.5), flat(W, 4), R, 0.024)
    for a, b in ((0.03, 0.20), (0.80, 0.97)):
        S += block(rot, snow, a, b, y0 + 0.03, y1 - 0.03, m(3.6), W, None, floors=((m(1.1), m(2.8)),), n=2, w=0.040, nside=2, extra=then(strips(a, b, y0 + 0.03, y1 - 0.03, T, 0.0, ((m(3.5), 0.6),)), caps(row(2, a, b))), **kw) + [rot.solid(gable_roof(a - 0.015, b + 0.015, y0 + 0.005, y1 - 0.005, m(3.5), m(5.0), 1.3, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_prism(a, b, y0 + 0.03, y1 - 0.03, m(3.5), m(4.6), "x"), mat=flat(W, 4))]
    S += track_roof(rot, 0.10, 0.62, y0, m(3.6), depth=0.13, sheet=(190, 84, 68), post=(130, 48, 46), n=6, drop=0.8) + [rot.solid(box(0.62, 0.628, y0 - 0.12, y0, 0, m(3.0)), (196, 70, 52))]
    return S + [chimney(rot, x, 0.55, H + m(1.8), H + m(3.4), (206, 196, 180)) for x in (0.34, 0.66)] + [track_board(rot, 0.44, 0.56, y0 - 0.012, m(6.0), m(6.8))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def dvory(rot, snow):
    """Karlovy Vary-Dvory, a house of the 1930s: yellow, two storeys, a flat roof with a thin edge, a round bay with small-paned white windows (photo Železniční zastávka Karlovy Vary-Dvory, 2022)"""
    W, a, b, y0, y1, H = (240, 218, 138), 0.12, 0.88, 0.38, 0.72, m(6.8)
    S = block(rot, snow, a, b, y0, y1, H, W, None, trim=(248, 248, 244), floors=((m(1.1), m(2.9)), (m(4.5), m(6.0))), xs=(0.18, 0.30, 0.42, 0.84), w=0.064, nside=2, shape=None, socle=(170, 162, 148), socle_z=m(0.5), extra=strips(a, b, y0, y1, (120, 108, 92), 0.0, ((m(3.8), 0.4),)), **KW)

    def bay(ctx):
        out = flat(W, 4)(ctx)
        t = np.arctan2(ctx.x - 0.70, -(ctx.y - y0 - 0.02))
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (((ctx.z > m(4.5)) & (ctx.z < m(6.0))) | ((ctx.z > m(1.3)) & (ctx.z < m(2.8))))
        out = paint(out, g, (248, 248, 244))
        return paint(out, g & (np.mod(t, 0.30) > 0.05) & (np.abs(np.mod(ctx.z, m(0.75)) - m(0.37)) < m(0.30)), PANE)
    S += [rot.solid(lambda p: np.maximum((np.hypot(p[0] / TW - 0.70, (p[1] / TW - y0 - 0.02) * 1.15) - 0.110) * TW * 0.85, np.maximum(-p[2] / ZW, p[2] / ZW - H + 0.6) * ZW), mat=bay)]
    S += [gutter(rot, a - 0.022, b + 0.022, y0 - 0.022, y1 + 0.022, H, m(0.28), (150, 132, 104)), flat_roof(rot, a - 0.022, b + 0.022, y0 - 0.022, y1 + 0.022, H + m(0.28) - 0.5, (138, 134, 126)), rot.solid(lambda p: np.maximum((np.hypot(p[0] / TW - 0.70, (p[1] / TW - y0 - 0.02) * 1.15) - 0.126) * TW * 0.85, np.maximum(H - p[2] / ZW, p[2] / ZW - H - m(0.28)) * ZW), (150, 132, 104), snow=True)]
    return S + [chimney(rot, 0.5, 0.60, H, H + m(1.6), (170, 96, 74)), track_board(rot, 0.24, 0.46, y0 - 0.004, m(3.2), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def vojkovice(rot, snow):
    """Vojkovice nad Ohří: yellow, two storeys, very long, a gabled part one step higher in the middle, a red-brown roof, along the whole ground floor a veranda with a dark edge on brown posts (atlasdrah.net, May 2023, looked at only)"""
    W, R, y0, y1, H = (232, 206, 112), tiles((140, 84, 68), dark=0.86), 0.39, 0.73, m(6.4)
    kw = dict(trim=(246, 244, 236), socle=(160, 150, 134), socle_z=m(0.5), shape=None, **KW)
    S = block(rot, snow, 0.03, 0.97, y0, y1, H, W, None, floors=((m(1.1), m(2.7)), (m(4.4), m(5.7))), xs=(0.09, 0.19, 0.29, 0.71, 0.81, 0.91), w=0.046, nside=2, **kw) + end_gables(rot, snow, 0.03, 0.97, y0, y1, H, m(2.6), W, R, 0.030)
    S += block(rot, snow, 0.35, 0.65, y0 - 0.02, y1 + 0.02, m(7.4), W, None, floors=((m(1.1), m(2.7)), (m(4.6), m(6.1))), n=4, w=0.040, nside=0, **kw) + cross_gable(rot, snow, 0.35, 0.65, y0 - 0.02, y1 + 0.02, m(7.4), m(2.6), lambda ctx: windows((0.485, 0.515), 0.022, m(8.0), m(8.9))(ctx, flat(W, 4)(ctx)), R, 0.034)
    S += track_roof(rot, 0.0, 1.0, y0 - 0.02, m(3.7), depth=0.13, sheet=(104, 72, 62), post=(120, 80, 60), n=9, drop=0.7)
    return S + [chimney(rot, x, 0.56, H + m(1.8), H + m(3.6), (120, 96, 86)) for x in (0.20, 0.32, 0.78)] + [track_board(rot, 0.66, 0.82, y0 - 0.156, m(2.9), m(3.7))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def hrebeny(rot, snow):
    """Hřebeny, the old station of 1876: ochre-brown plaster with brick showing through, two storeys and an attic with its gable to the track, narrow windows with arched caps, a low wing with a red roof (photo Hřebeny nádraží (1))"""
    W, y0, y1, R = (206, 150, 70), 0.36, 0.74, sheet_metal((150, 146, 140))

    def worn(ctx, out):
        k = (np.sin(ctx.x * 71 + ctx.z * 0.9) + np.sin(ctx.y * 53 - ctx.z * 1.3) + np.sin((ctx.x + ctx.y) * 29) > 2.15) & (np.linalg.norm(out - np.array(W, float), axis=1) < 26)
        return np.where(k[:, None], brick_rows((156, 88, 66))(ctx, flat((156, 88, 66), 8)(ctx)), out)
    kw = dict(trim=(226, 196, 140), socle=(140, 126, 108), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, 0.54, 0.88, y0, y1, m(7.2), W, None, floors=TWO, n=3, w=0.036, nside=3, extra=worn, **kw) + cross_gable(rot, snow, 0.54, 0.88, y0, y1, m(7.2), m(3.0), lambda ctx: windows((0.71,), 0.036, m(7.8), m(8.9), (226, 196, 140))(ctx, flat(W, 6)(ctx)), R, 0.040)
    S += block(rot, snow, 0.14, 0.54, y0 + 0.03, y1 - 0.03, m(3.8), W, None, floors=((m(1.1), m(2.7)),), n=4, w=0.040, nside=2, extra=worn, **kw) + end_gables(rot, snow, 0.14, 0.54, y0 + 0.03, y1 - 0.03, m(3.8), m(2.8), W, sheet_metal((158, 64, 56)), 0.026)

    def name(ctx):
        out = flat((222, 180, 110), 4)(ctx)
        return paint(out, (np.abs(ctx.z - m(4.0)) < m(0.2)) & (np.mod(ctx.x, 0.024) < 0.015) & (np.abs(ctx.x - 0.71) < 0.12), (40, 34, 30))
    return S + [rot.solid(box(0.57, 0.85, y0 - 0.006, y0, m(3.65), m(4.35)), mat=name), chimney(rot, 0.36, 0.55, m(5.8), m(7.6), (156, 88, 70))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def potucky(rot, snow):
    """Potůčky, the last Czech station below the ridge: one storey, light yellow with white corner strips, a long low part between a cross part and an end with a gable, dark grey roofs, salmon-coloured slabs on the side walls (photo Potucky - Nadrazi CD - 01)"""
    W, T, SL, R, y0, y1, H = (244, 226, 138), (248, 246, 238), (222, 158, 128), sheet_metal((104, 108, 112)), 0.36, 0.72, m(4.0)

    def side(ctx, out):
        return paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.linalg.norm(out - np.array(W, float), axis=1) < 26), SL)
    kw = dict(trim=T, socle=(166, 160, 150), socle_z=m(0.5), shape=None, floors=((m(1.2), m(2.8)),), **KW)
    S = block(rot, snow, 0.14, 0.90, y0 + 0.02, y1 - 0.02, H, W, None, xs=(0.42, 0.50, 0.58, 0.68, 0.76), w=0.040, nside=3, extra=then(side, strips(0.14, 0.90, y0 + 0.02, y1 - 0.02, T, 0.022)), **kw) + end_gables(rot, snow, 0.14, 0.90, y0 + 0.02, y1 - 0.02, H, m(3.0), SL, R, 0.034)
    S += block(rot, snow, 0.12, 0.36, y0 - 0.02, y1 + 0.02, H, W, None, n=2, w=0.046, nside=3, extra=then(side, strips(0.12, 0.36, y0 - 0.02, y1 + 0.02, T, 0.022)), **kw) + cross_gable(rot, snow, 0.12, 0.36, y0 - 0.02, y1 + 0.02, H, m(2.9), lambda ctx: windows((0.225, 0.255), 0.022, H + m(0.5), H + m(1.4))(ctx, flat(W, 4)(ctx)), R, 0.034)
    S += track_roof(rot, 0.36, 0.92, y0 + 0.02, m(3.5), depth=0.10, sheet=(104, 108, 112), post=(150, 104, 70), n=5, drop=0.6)
    return S + [track_board(rot, 0.16, 0.32, y0 - 0.024, m(3.1), m(3.9))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------- the funiculars, Karlovy Vary
def imperial(rot, snow):
    """Lanovka Imperial, the upper station of 1907: a small castle of red-brown brick with cream bands, a square tower with a steep orange-red tiled roof and stone gables, at its foot a house under steep tiles with dark half-timbering, a round corner turret, the door in brown stone (photo Imperial funicular - upper station)"""
    B_, C, R = (158, 84, 70), (226, 200, 158), tiles((200, 92, 62), dark=0.86)
    T = timbered((230, 206, 160), (74, 48, 42), pitch=0.05, rows=(m(0.8),))
    y0, y1 = 0.32, 0.74
    kw = dict(trim=C, socle=(140, 108, 90), socle_z=m(1.1), shape=None, **KW)
    S = block(rot, snow, 0.16, 0.66, y0, y1, m(4.6), B_, None, floors=((m(1.6), m(3.3)),), n=4, w=0.050, nside=3, extra=strips(0.16, 0.66, y0, y1, C, 0.0, ((m(4.3), 0.7),)), **kw)
    S += [rot.solid(box(0.15, 0.67, y0 - 0.010, y1 + 0.010, m(4.6), m(7.2)), mat=lambda ctx: windows((0.24, 0.36, 0.48, 0.60), 0.046, m(5.2), m(6.6), ys=(0.44, 0.62))(ctx, T(ctx, m(4.6), m(2.6))))] + clipped_roof(_Turned(rot), snow, y0 - 0.010, y1 + 0.010, 0.15, 0.67, m(7.2), m(4.6), lambda ctx: T(ctx, m(7.2), m(3.4)), R, over=0.036, at=0.60, depth=0.08, t=1.5)
    S += cross_gable(rot, snow, 0.20, 0.38, y0 - 0.03, y1 + 0.03, m(7.0), m(3.0), lambda ctx: T(ctx, m(7.0), m(2.6)), R, 0.024)
    a, b, ya, yb, zt = 0.62, 0.84, 0.44, 0.70, m(13.6)
    S += block(rot, snow, a, b, ya, yb, zt, B_, None, floors=((m(5.4), m(6.8)), (m(8.4), m(9.8))), n=1, w=0.050, nside=1, extra=strips(a, b, ya, yb, C, 0.012, ((m(4.4), 0.8), (m(7.6), 0.6), (m(11.0), 0.8), (m(13.2), 1.0))), **kw)
    S += [rot.solid(box(a - 0.012, b + 0.012, ya - 0.012, yb + 0.012, m(11.4), m(13.0)), mat=lambda ctx: np.where((((np.mod(np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y), 0.052) > 0.018) & (np.abs(ctx.n[:, 2]) < 0.5)))[:, None], np.array((70, 58, 56), float), np.array(C, float)))]

    def cone(p):
        d = np.maximum(np.abs(p[0] / TW - (a + b) / 2) - (b - a) / 2 - 0.022, np.abs(p[1] / TW - (ya + yb) / 2) - (yb - ya) / 2 - 0.022)
        z = (p[2] / ZW - zt) / m(3.8)
        return np.maximum((d + 0.115 * np.clip(z, 0, 2)) * TW * 0.8, np.maximum(-z, z - 1.0) * m(3.8) * ZW)
    S += [rot.solid(cone, mat=season_snow(R, snow, 0.5))]

    def turret(p, z0, z1, r0, r1):
        z = p[2] / ZW
        return np.maximum((np.hypot(p[0] / TW - 0.16, p[1] / TW - y1) - (r0 + (r1 - r0) * np.clip((z - z0) / (z1 - z0), 0, 1))) * TW * 0.9, np.maximum(z0 - z, z - z1) * ZW)
    S += [rot.solid(lambda p: turret(p, m(2.6), m(7.0), 0.052, 0.052), mat=lambda ctx: T(ctx, m(2.6), m(4.4))), rot.solid(lambda p: turret(p, m(7.0), m(10.4), 0.070, 0.002), mat=season_snow(R, snow, 0.5))]
    return S + [rot.solid(box(0.67, 0.79, yb, yb + 0.014, 0, m(3.6)), mat=lambda ctx: np.where(((np.abs(ctx.x - 0.73) < 0.036) & (ctx.z < m(2.9)))[:, None], np.array((62, 46, 40), float), _granite((150, 118, 92))(ctx))), chimney(rot, 0.46, 0.53, m(10.6), m(13.0), (150, 84, 68))] + apron(rot, 0.5, 0.5, STREET, STREET)


def diana_lower(rot, snow):
    """Lanovka Diana, the lower station in Stará louka: a small light grey-beige classical house, a triangular gable with a half-round window, before it a bulging round front with the door, wide stairs (photo Karlovy Vary dolní stanice lanovky na Dianu červen 2020)"""
    W, T, y0, y1, H = (222, 214, 196), (240, 234, 220), 0.30, 0.66, m(7.4)
    R = sheet_metal((150, 156, 154))
    kw = dict(trim=T, socle=(170, 160, 146), socle_z=m(1.0), shape=None, **KW)
    S = block(rot, snow, 0.16, 0.84, y0, y1 - 0.04, H - m(0.4), W, R, floors=((m(1.5), m(3.0)), (m(4.6), m(6.0))), xs=(0.21, 0.79), w=0.046, nside=3, extra=strips(0.16, 0.84, y0, y1 - 0.04, T, 0.0, ((H - m(0.7), 0.9),)), **{**kw, "shape": "hip"}, rise=m(1.6), ridge=0.5, over=0.018)
    S += block(rot, snow, 0.28, 0.72, y0 - 0.01, y1, H, W, None, floors=((m(5.0), m(6.2)),), xs=(0.36, 0.45, 0.55, 0.64), w=0.036, nside=0, extra=strips(0.28, 0.72, y0 - 0.01, y1, T, 0.014, ((H - m(0.3), 1.0),)), **kw)

    def tri(ctx):
        r = np.hypot((ctx.x - 0.5) * TW, (ctx.z - H - m(0.5)) * ZW)
        return paint(flat(W, 4)(ctx), (r < 4.6) & (ctx.z > H + m(0.5)) & (np.abs(ctx.n[:, 1]) > 0.7) & (np.mod(ctx.x - 0.5, 0.024) > 0.004), PANE)
    S += cross_gable(rot, snow, 0.28, 0.72, y0 - 0.01, y1, H, m(2.9), tri, R, 0.030)

    def bow(p, g, z0, z1):
        return np.maximum((np.hypot((p[0] / TW - 0.5) / 1.35, p[1] / TW - y1 + 0.02) - 0.115 - g) * TW * 0.72, np.maximum(z0 - p[2] / ZW, p[2] / ZW - z1) * ZW)

    def front(ctx):
        out = flat(W, 4)(ctx)
        d = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(3.3)) & (ctx.z > m(0.6))
        out = paint(out, d & (np.abs(ctx.x - 0.5) < 0.045), (88, 58, 46))
        out = paint(out, d & (np.abs(ctx.x - 0.60) < 0.032) & (ctx.z > m(1.4)), PANE)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.x - 0.46) < 0.060) & (np.abs(ctx.z - m(3.9)) < m(0.35)), (52, 128, 70))
    S += [rot.solid(lambda p: bow(p, 0.0, 0, m(4.6)), mat=front), rot.solid(lambda p: bow(p, 0.014, m(4.6), m(5.0)), T, snow=True)] + [rot.solid(box(0.26, 0.74, y1 + 0.08, y1 + 0.20 - 0.028 * i, 0, m(0.18 + 0.16 * i)), (176, 170, 158), snow=True) for i in range(4)]
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


def diana_upper(rot, snow):
    """Lanovka Diana, the upper station: a beige concrete house on the slope with one very steep side of green-grey copper sheet, the big letters VÝSTUP over the door (photo Karlovy Vary, horní stanice lanové dráhy Diana a rozhledna, 2008, from afar; the rest by the list's words)"""
    W, CU, x0, x1, y0, y1 = (218, 206, 178), (92, 102, 96), 0.20, 0.80, 0.30, 0.72

    def top(y):
        return m(9.6) - m(6.2) * np.clip((y - y0) / (y1 - y0 - 0.02), 0, 1)

    def body(p):
        return np.maximum(sd_box(p, (x0, y0, 0), (x1, y1, m(12))), (p[2] / ZW - top(p[1] / TW)) * ZW * 0.55)

    def slab(p):
        z = top(p[1] / TW)
        return np.maximum(sd_box(p, (x0 - 0.02, y0 - 0.02, 0), (x1 + 0.02, y1 + 0.02, m(13))), np.maximum(z - p[2] / ZW, p[2] / ZW - z - m(0.35)) * ZW * 0.55)

    def w(ctx):
        out = flat(W, 6)(ctx)
        n = seen(ctx, "N")
        out = paint(out, n & (np.abs(ctx.x - 0.5) < 0.085) & (ctx.z < m(3.0)), (86, 96, 100))
        out = paint(out, n & (np.mod(ctx.x, 0.12) > 0.05) & (np.abs(ctx.z - m(6.6)) < m(0.7)), PANE)
        return paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.y - 0.42) < 0.05) & (np.abs(ctx.z - m(3.4)) < m(0.9)), PANE)
    def copper(ctx):                                             # dark grey-green, nearly grey, brown streaks, the seams run down the slope
        out = flat(CU, 5)(ctx)
        k = np.clip(np.sin(ctx.x * 97) * 0.6 + np.sin(ctx.x * 41 + 2) * 0.6 - 0.45, 0, 1)
        out = out + (np.array((104, 84, 70), float) - out) * (0.7 * k)[:, None]
        return np.where((np.mod(ctx.x, 0.046) < 0.007)[:, None], out - 20, out)
    S = [rot.solid(body, mat=w), rot.solid(slab, mat=season_snow(copper, snow, 0.5))]
    S += block(rot, snow, 0.28, 0.72, y1 - 0.02, y1 + 0.12, m(3.2), W, None, trim=(236, 228, 206), floors=((m(1.1), m(2.5)),), n=3, w=0.070, nside=1, shape=None, **KW) + [rot.solid(box(0.26, 0.74, y1 - 0.03, y1 + 0.14, m(3.2), m(3.55)), CU, snow=True)]
    return S + [letters(rot, 0.40, 0.60, y0 - 0.010, m(3.5), m(4.5), (70, 74, 76), pitch=0.032)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# -------------------------------------------- Chodov bus station, airport, market hall
def chodov_bus(rot, snow):
    """Chodov, the bus station house of December 2011: low and white, a higher middle under a half-round barrel roof whose front is a big arch of red-brown wood with a white clock, grey letters below, low wings with a dark red ribbed edge (by the list's words, from the street view)"""
    W, y0, y1, H = (238, 238, 232), 0.32, 0.68, m(3.6)
    S = block(rot, snow, 0.03, 0.97, y0, y1, H, W, None, trim=(150, 156, 160), floors=((m(0.9), m(2.7)),), xs=(0.09, 0.19, 0.29, 0.71, 0.81, 0.91), w=0.066, nside=2, shape=None, socle=(168, 164, 156), socle_z=m(0.4), **KW)
    S += [rot.solid(box(0.015, 0.985, y0 - 0.02, y1 + 0.06, H, H + m(0.8)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], flat((150, 148, 144), 5)(ctx), np.where((np.mod(ctx.z, 0.9) < 0.3)[:, None], np.array((104, 34, 40), float), np.array((138, 46, 52), float))), snow=True)] + [post(rot, x, y1 + 0.05, H, (160, 166, 170)) for x in (0.05, 0.20, 0.34, 0.66, 0.80, 0.95)]
    r, zc = 0.155, m(3.4)

    def barrel(p, g):
        s = np.abs(p[0] / TW - 0.5)
        top = zc + m(4.6) * np.sqrt(np.clip(1 - (s / (r + g)) ** 2, 0, 1)) + g * 60
        return np.maximum((s - r - g) * TW, np.maximum(-p[2] / ZW, p[2] / ZW - top) * ZW * 0.45)

    def front(ctx):
        out = flat(W, 4)(ctx)
        s, z = (ctx.x - 0.5) / r, (ctx.z - zc) / m(4.6)
        arch = (np.hypot(s, np.maximum(z, 0)) < 0.98) & (ctx.z > m(4.1)) & (np.abs(ctx.n[:, 1]) > 0.7)
        out = np.where(arch[:, None], planks((150, 82, 54), 0.022)(ctx), out)
        out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - 0.5) < 0.10) & (ctx.z < m(2.9)) & (np.mod(ctx.x, 0.05) > 0.007), PANE)
        for f in ("S", "N"):
            out = clock(ctx, out, 0.5, m(6.1), 3.4, f)
        return out
    S += [rot.solid(lambda p: np.maximum(barrel(p, 0.0), np.maximum((y0 - 0.02) * TW - p[1], p[1] - (y1 + 0.02) * TW)), mat=front), rot.solid(lambda p: np.maximum(np.maximum(barrel(p, 0.012), -barrel(p, -0.002)), np.maximum((y0 - 0.05) * TW - p[1], p[1] - (y1 + 0.05) * TW)), mat=season_snow(sheet_metal((186, 190, 190)), snow, 0.5))]
    return S + [letters(rot, 0.39, 0.61, y1 + 0.03, m(3.25), m(4.0), (110, 114, 118), pitch=0.018)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def airport(rot, snow):
    """Karlovy Vary, Letiště: the airport hall, a long low silver-grey oval shell of ribbed metal with a dark lens-shaped glass front (by the list's words, from the street view of May 2023)"""
    y0, a, b, h = 0.50, 0.495, 0.21, m(4.0)

    def shell(p):
        q = np.sqrt(((p[0] / TW - 0.5) / a) ** 2 + ((p[1] / TW - y0) / b) ** 2 + (np.maximum(p[2] / ZW, 0) / h) ** 2)
        return np.maximum((q - 1) * b * TW * 0.8, -p[2])

    def mat(ctx):
        out = flat((156, 160, 164), 4)(ctx)
        out = np.where((np.mod(ctx.x, 0.030) < 0.008)[:, None], out - 20, out)
        lens = (np.abs(ctx.y - y0) > 0.06) & (((ctx.x - 0.5) / 0.26) ** 2 + (np.maximum(ctx.z, 0) / m(2.4)) ** 2 < 1)
        g = np.where((np.mod(ctx.x, 0.046) < 0.006)[:, None], np.array((116, 124, 130), float), np.array((50, 60, 70), float))
        return np.where(lens[:, None], g, out)
    return [rot.solid(shell, mat=season_snow(mat, snow, 0.75))] + apron(rot, 0.5, 0.5, STREET, STREET)


def market_hall(rot, snow):
    """Karlovy Vary, Městská tržnice behind the bus stop Tržnice: cream, two rows of arched windows, a broad curved gable to the street, a dark roof with a small dark tower (photo Tržnice v Karlových Varech 1, March 2026)"""
    W, D, y0, y1, H = (244, 234, 204), (74, 68, 66), 0.24, 0.78, m(7.0)
    R = tiles((92, 78, 74), dark=0.88)
    kw = dict(trim=(250, 246, 228), socle=(190, 180, 160), socle_z=m(0.6), shape=None, **KW)
    xs = row(8, 0.03, 0.97)
    S = block(rot, snow, 0.03, 0.97, y0, y1, H, W, None, floors=((m(1.0), m(2.9)), (m(4.4), m(5.6))), xs=xs, w=0.052, nside=4, extra=then(arched(xs, ((0, m(5.6)),), 0.052, (250, 246, 228), y0, y1, 4), strips(0.03, 0.97, y0, y1, (226, 212, 176), 0.014, ((m(3.7), 0.7),))), **kw)
    S += clipped_roof(_Turned(rot), snow, y0, y1, 0.03, 0.97, H, m(3.9), flat(W, 4), R, over=0.020, at=0.5, depth=0.12, t=1.4)
    a, b = 0.32, 0.68

    def top(x):
        s = np.clip(np.abs(x - 0.5) / ((b - a) / 2), 0, 1)
        return H + m(4.4) * (0.62 * np.sqrt(np.clip(1 - s ** 2, 0, 1)) + 0.38 * (1 - s))

    def gable(p):
        return np.maximum(sd_box(p, (a, y0 - 0.022, 0), (b, y1 + 0.022, m(14))), (p[2] / ZW - top(p[0] / TW)) * ZW * 0.42)

    def g_mat(ctx):
        out = flat(W, 4)(ctx)
        out = windows((0.40, 0.467, 0.533, 0.60), 0.044, m(1.0), m(2.9))(ctx, out)
        out = arched((0.40, 0.467, 0.533, 0.60), ((0, m(5.6)),), 0.044, (250, 246, 228))(ctx, windows((0.40, 0.467, 0.533, 0.60), 0.044, m(4.4), m(5.6))(ctx, out))
        out = windows((0.455, 0.50, 0.545), 0.024, m(8.6), m(9.6))(ctx, out)
        k = (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.z - m(7.4)) < m(0.32)) & (np.abs(ctx.x - 0.5) < 0.13) & (np.mod(ctx.x, 0.020) < 0.012)
        out = paint(out, k, (118, 104, 80))
        return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > top(ctx.x) - m(0.35)), (250, 246, 228))
    S += [rot.solid(gable, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.35)[:, None], R(ctx), g_mat(ctx)), snow=True)]
    S += [rot.solid(box(0.468, 0.532, 0.478, 0.542, m(10.6), m(12.6)), mat=lambda ctx: np.where((np.mod(ctx.x + ctx.y, 0.022) < 0.010)[:, None], np.array((150, 140, 124), float), np.array(D, float))), rot.solid(lambda p: np.maximum(np.maximum(np.abs(p[0] / TW - 0.5), np.abs(p[1] / TW - 0.51)) * TW - 0.044 * TW * np.clip(1 - (p[2] / ZW - m(12.6)) / m(2.2), 0, 1), np.maximum(m(12.6) - p[2] / ZW, p[2] / ZW - m(14.8)) * ZW) * 0.8, D, snow=True)]
    return S + apron(rot, 0.5, 0.5, STREET, STREET)


MODELS = {"kvk_kraslice_house": kraslice_house, "kvk_kraslice_timber": kraslice_timber, "kvk_kraslice_passage": kraslice_passage, "kvk_nova_role": nova_role, "kvk_sedlo_wing": sedlo_wing, "kvk_sedlo_entrance": sedlo_entrance, "kvk_chodov": chodov, "kvk_vojtanov_block": vojtanov_block, "kvk_vojtanov_hall": vojtanov_hall,
          "kvk_hazlov": hazlov, "kvk_rotava": rotava, "kvk_rotava_shed": rotava_shed, "kvk_lazne_mesto": lazne_mesto, "kvk_zandov": zandov, "kvk_lipova": lipova, "kvk_kynzvart": kynzvart, "kvk_as_mesto": as_mesto, "kvk_dvory": dvory, "kvk_vojkovice": vojkovice, "kvk_hrebeny": hrebeny, "kvk_potucky": potucky,
          "kvk_imperial": imperial, "kvk_diana_lower": diana_lower, "kvk_diana_upper": diana_upper, "kvk_chodov_bus": chodov_bus, "kvk_airport": airport, "kvk_market_hall": market_hall}

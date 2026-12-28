"""Station buildings of the owner's second choice in the Středočeský kraj (group StationsSTC, 28 December 2026): Roztoky u Prahy, Všetaty, Řevnice, Čáslav, Strančice, Velim, Stará Boleslav, Dobřichovice, Lužná u Rakovníka, Křivoklát, Libčice nad Vltavou. After the list registers/STC/2026-12-28/stations_rail.md and the photographs on Wikimedia Commons named per model.
The frame is stationkit.py's: x east, y south, the street front at large y, the tracks at small y; seen from the tracks the left end is at large x."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box as sd_box_
from stationkit import apron, block, board, chimney, paint, track_roof
from stations import box, gutter, row
from stations_jhc import Clip
from stations_jhc4 import toothed
from stations_kvk2 import timbered, windows
from stations_lbk2 import arched, rubble, then
from stations_pak import cone, track_board
from stations_regular import clipped_roof, end_gables, planks
from stations_ulk2 import strips
from stations_ulk3 import KW, PANE, TWO
from stations_vys import _Turned
from stations_vys3 import cross_gable, post
from village import flat, gable_prism, gable_roof, hip_prism, m, season_snow, sheet_metal, tiles

STREET, TRACK = (176, 172, 162), (184, 180, 172)


class Mirrored:
    """a rot whose model is turned left to right"""

    def __init__(self, rot):
        self.rot = rot

    def solid(self, fn, color=(160, 160, 160), mat=None, **k):
        def turned(ctx):
            return mat(type(ctx)(1 - ctx.x, ctx.y, ctx.z, ctx.n * np.array([-1.0, 1.0, 1.0]), ctx.n1, ctx.n2))
        return self.rot.solid(lambda p: fn((TW - p[0], p[1], p[2])), color, mat=turned if mat is not None else None, **k)


def flipped(model):
    def f(rot, snow):
        return model(Mirrored(rot), snow)
    f.__doc__ = model.__doc__
    return f


def side_of(ctx, axis="x"):
    return np.abs(ctx.n[:, 1 if axis == "x" else 0]) > 0.7


def attic(mat, c, z, w, h, n=2, axis="x", trim=(236, 228, 206), gap=0.034):
    """small windows in a gable"""
    def f(ctx):
        out = mat(ctx)
        u = ctx.x if axis == "x" else ctx.y
        for k in range(n):
            d = np.abs(u - c - gap * (k - (n - 1) / 2))
            out = paint(out, side_of(ctx, axis) & (d < w / 2 + 0.005) & (ctx.z > z - 0.4) & (ctx.z < z + h + 0.4), trim)
            out = paint(out, side_of(ctx, axis) & (d < w / 2) & (ctx.z > z) & (ctx.z < z + h), PANE)
        return out
    return f


def edged_roof(rot, snow, x0, x1, y0, y1, H, rise, gable, roof, edge, **kw):
    """a clipped gable roof with a coloured board along its edges"""
    over = kw.pop("over", 0.044)
    return clipped_roof(rot, snow, x0, x1, y0 - 0.009, y1 + 0.009, H - 2.0, rise, gable, flat(edge, 4), over=over, t=1.6, **kw)[:1] + clipped_roof(rot, snow, x0, x1, y0, y1, H, rise, gable, roof, over=over, t=1.5, **kw)


# ----------------------------------------------------------------- Roztoky
RO_W, RO_P, RO_R, RO_G = (232, 186, 104), (220, 118, 90), (164, 72, 56), (34, 80, 62)
RO_KW = dict(trim=RO_P, socle=(206, 122, 92), socle_z=m(0.9), shape=None, **KW)


def _ro(a, b, y0, y1, xs, nside):
    return then(arched(xs, ((0, m(2.7)),), 0.040, RO_P, y0, y1, nside), strips(a, b, y0, y1, (242, 208, 138), 0.0, ((m(3.9), 0.6), (m(4.3), 0.3))))


def roztoky_big(rot, snow):
    """Roztoky u Prahy, the listed villa, its high end: ochre plaster with pink-red arches over doors and windows, wide clipped gables under red tiles to the street, the tracks and the end, tiled corner turrets between them, deep eaves of dark green carved timber (photos Roztoky u Prahy, nádražní budova z ulice; nádraží (2), 2024)"""
    b, y0, y1, H, R = 0.88, 0.36, 0.74, m(7.0), tiles(RO_R, dark=0.88)
    xs = row(6, 0.0, b)
    S = block(rot, snow, 0.0, b, y0, y1, H, RO_W, None, floors=TWO, xs=xs, w=0.040, nside=3, extra=_ro(-1, b, y0, y1, xs, 3), **RO_KW)
    c0, c1 = 0.24, 0.74
    G = lambda c, ax: attic(flat(RO_W, 5), c, H + m(1.5), 0.020, m(0.7), 3, ax, RO_P, 0.036)
    S += [rot.solid(gable_roof(-0.02, 0.60, y0 - 0.034, y1 + 0.034, H - m(0.4), H + m(3.6), 1.5, "x"), mat=season_snow(R, snow, 0.5))]
    S += edged_roof(_Turned(rot), snow, y0, y1, 0.40, b, H, m(4.4), G((y0 + y1) / 2, "x"), R, RO_G, at=0.56, depth=0.10)
    bay = row(3, c0, c1)
    S += block(rot, snow, c0, c1, y0 - 0.046, y1 + 0.046, H, RO_W, None, floors=TWO, xs=bay, w=0.040, nside=0, extra=_ro(-1, 3, y0, y1, bay, 0), **RO_KW)
    S += edged_roof(rot, snow, c0, c1, y0 - 0.046, y1 + 0.046, H, m(4.4), G((c0 + c1) / 2, "x"), R, RO_G, at=0.56, depth=0.10)
    for y in (y0 + 0.006, y1 - 0.006):                                     # the tiled corners between the gables
        S += [rot.solid(box(b - 0.085, b + 0.022, y - 0.045, y + 0.045, H - m(0.9), H + m(1.5)), mat=season_snow(R, snow, 0.2)), rot.solid(box(b - 0.088, b + 0.026, y - 0.049, y + 0.049, H - m(1.2), H - m(0.9)), RO_G),
              rot.solid(hip_prism(b - 0.100, b + 0.034, y - 0.056, y + 0.056, H + m(1.5), H + m(3.6), 0.0), mat=season_snow(R, snow, 0.5))]
    S += [chimney(rot, x, 0.55, H + m(3.4), H + m(5.6), (206, 100, 74)) for x in (0.40, 0.56)]
    return S + [board(rot, 0.52, 0.72, y1 + 0.047, m(3.7), m(4.5)), track_board(rot, 0.03, 0.21, y0 - 0.004, m(3.7), m(4.5)), rot.solid(box(b, b + 0.007, 0.46, 0.64, m(3.7), m(4.6)), (31, 63, 148))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def roztoky_small(rot, snow):
    """Roztoky u Prahy, the villa's other half: the lower roof runs on to a small clipped gable with a round-arched window, green eaves and brackets (the same photographs)"""
    a, y0, y1, H, R = 0.10, 0.36, 0.74, m(7.0), tiles(RO_R, dark=0.88)
    xs = row(6, a, 1.0)
    S = block(rot, snow, a, 1.0, y0, y1, H, RO_W, None, floors=TWO, xs=xs, w=0.040, nside=3, extra=_ro(a, 2, y0, y1, xs, 3), **RO_KW)
    S += [rot.solid(gable_roof(0.30, 1.02, y0 - 0.034, y1 + 0.034, H - m(0.4), H + m(3.6), 1.5, "x"), mat=season_snow(R, snow, 0.5)), rot.solid(gable_roof(0.44, 1.02, y0 - 0.042, y1 + 0.042, H - m(0.62), H + m(3.2), 1.6, "x"), RO_G)]
    S += edged_roof(_Turned(rot), snow, y0, y1, a, 0.50, H, m(3.6), attic(flat(RO_W, 5), 0.55, H + m(1.0), 0.024, m(0.9), 1, "x", RO_P), R, RO_G, at=0.50, depth=0.10, over=0.034)
    c0, c1 = 0.15, 0.40
    S += block(rot, snow, c0, c1, y0 - 0.038, y1 + 0.038, H + m(0.3), RO_W, None, floors=TWO[:1], xs=(0.275,), w=0.050, nside=0, extra=_ro(-1, 3, y0, y1, (0.275,), 0), **RO_KW)
    S += edged_roof(rot, snow, c0, c1, y0 - 0.038, y1 + 0.038, H + m(0.3), m(2.9), attic(flat(RO_W, 5), (c0 + c1) / 2, H + m(1.1), 0.020, m(0.7), 1, "x", RO_P), R, RO_G, at=0.66, depth=0.07, over=0.040)
    S += [rot.solid(box(c0 + 0.02, c1 - 0.02, y, y + 0.012, H - m(2.5), H + m(0.6)), mat=lambda ctx: arched(((c0 + c1) / 2,), ((0, H - m(0.9)),), 0.060, RO_P)(ctx, windows(((c0 + c1) / 2,), 0.060, H - m(2.3), H - m(0.9), RO_P)(ctx, flat(RO_W, 5)(ctx)))) for y in (y0 - 0.040, y1 + 0.028)]
    S += [chimney(rot, x, 0.55, H + m(2.8), H + m(4.6), (206, 100, 74)) for x in (0.54, 0.86)]
    return S + [track_board(rot, 0.62, 0.84, y0 - 0.004, m(3.7), m(4.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def roztoky_hall(rot, snow):
    """Roztoky u Prahy, the open timber hall on the first platform beside the villa: dark green posts, beams and braces, white brick between the timbers of its back and end walls, a low green roof; it goes on from tile to tile (photos Roztoky u Prahy, nádražní budova (01); nádraží, zastřešení)"""
    y0, y1, H, G = 0.20, 0.74, m(4.6), (32, 74, 60)

    def infill(ctx):
        out = timbered((232, 232, 226), G, pitch=0.090, braces=False, rows=(m(1.5), m(3.0), H - 0.6))(ctx)
        white = np.linalg.norm(out - np.array(G, float), axis=1) > 60
        out = np.where((white & (np.mod(ctx.z, 0.95) < 0.26))[:, None], out - 26, out)
        return paint(out, white & side_of(ctx) & (np.abs(ctx.z - m(3.6)) < m(0.36)) & (np.mod(ctx.x, 0.27) < 0.09), (58, 66, 70))
    S = [rot.solid(box(0.0, 1.0, y1 - 0.016, y1, 0, H), mat=infill), rot.solid(box(0.02, 0.036, 0.42, y1, 0, H), mat=infill)]
    S += [rot.solid(gable_roof(-0.02, 1.02, y0 - 0.02, y1 + 0.04, H - m(0.2), H + m(1.0), 1.5, "x"), mat=season_snow(sheet_metal((70, 112, 94)), snow, 0.5)), rot.solid(box(0.0, 1.0, y0 + 0.01, y0 + 0.024, H - m(0.8), H - m(0.2)), G)]
    for x in row(4):
        S += [post(rot, x, y, H, G, 0.011) for y in (y0 + 0.017, 0.46)]
        for d in (-1, 1):
            S.append(rot.solid(lambda p, x=x, d=d: np.maximum(np.abs(p[1] - (y0 + 0.017) * TW) - 0.6, np.maximum(np.abs((p[0] - x * TW) * d - (p[2] / ZW - H + m(1.7)) * ZW * 0.95) * 0.7 - 0.55, np.maximum(H - m(1.7) - p[2] / ZW, p[2] / ZW - H + m(0.4)) * ZW)), G))
    S += [rot.solid(box(x - 0.07, x + 0.07, 0.56, 0.60, m(0.45), m(0.62)), (120, 84, 56)) for x in (0.25, 0.75)] + [rot.solid(box(0.0, 1.0, y0, y1, 0, 0.5), (150, 148, 140))]
    return S + [track_board(rot, 0.41, 0.59, y0 + 0.004, H - m(1.0), H - m(0.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Všetaty
VS_W, VS_F, VS_S, VS_K, VS_R = (240, 232, 204), (244, 238, 218), (200, 170, 118), (88, 48, 38), (78, 72, 72)


def _vs_stone(a, b, y0, y1):
    def f(ctx, out):
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(1.0))
        return np.where(low[:, None], rubble(VS_S, (166, 136, 92))(ctx, flat(VS_S, 8)(ctx)), out)
    return f


def _vs_veranda(rot, a, b, y0, y1):
    """the low part between the houses: a yellowish wall with doors behind carved brown posts under a dark roof"""
    S = [rot.solid(box(a, b, 0.46, y1 - 0.06, 0, m(4.0)), mat=lambda ctx: _vs_stone(0, 0, 0, 0)(ctx, windows(row(3, a, b), 0.044, m(1.1), m(2.8), VS_K)(ctx, flat(VS_W, 5)(ctx)))), rot.solid(gable_roof(a - 0.01, b + 0.01, 0.44, y1 - 0.03, m(3.9), m(5.6), 1.4, "x"), mat=sheet_metal(VS_R), snow=True)]
    S += track_roof(rot, a, b, 0.47, m(4.2), depth=0.20, sheet=(98, 88, 84), post=(118, 66, 48), n=3, drop=0.9) + [rot.solid(box(a, b, 0.276, 0.288, m(3.2), m(3.7)), (118, 66, 48))]
    return S + [rot.solid(box(a, b, 0.280, 0.284, z, z + 0.4), (128, 78, 58)) for z in (m(0.6), m(1.2))]


def vsetaty_big(rot, snow):
    """Všetaty, the larger house: white plaster on a foot of yellow stone, the whole upper floor dark brown half-timbering with white fields and crossed braces, brown boarded gables to the tracks and the street, a dark roof; at its side the veranda between the two houses begins (photos Všetaty, nádražní budova, 2015; nádraží, hodiny, 2024)"""
    a, b, y0, y1, H1, H = 0.34, 0.86, 0.30, 0.78, m(4.4), m(8.0)
    T = timbered(VS_F, VS_K, pitch=0.0867, rows=(m(0.9), H - H1 - 0.5))
    xs = row(3, a, b)

    def up(ctx):
        return windows(xs, 0.036, H1 + m(1.0), H1 + m(2.7), VS_K, ys=row(3, y0, y1))(ctx, T(ctx, H1, H - H1))
    S = block(rot, snow, a, b, y0, y1, H1, VS_W, None, trim=(134, 82, 60), floors=((m(1.5), m(3.2)),), xs=(xs[0], xs[2]), w=0.052, nside=3, shape=None, extra=_vs_stone(a, b, y0, y1), **KW)
    S += [rot.solid(box(a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, H1, H), mat=up)]
    S += cross_gable(rot, snow, a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, H, m(3.3), attic(planks((104, 58, 44), 0.018), (a + b) / 2, H + m(1.1), 0.026, m(1.0), 1), sheet_metal(VS_R), 0.044)
    S += [rot.solid(box((a + b) / 2 - 0.005, (a + b) / 2 + 0.005, y, y + 0.008, H + m(2.6), H + m(4.6)), VS_K) for y in (y0 - 0.052, y1 + 0.044)]
    return S + _vs_veranda(rot, 0.0, a, y0, y1) + [track_board(rot, 0.08, 0.26, 0.274, m(3.1), m(4.0)), chimney(rot, 0.60, 0.62, H + m(2.6), H + m(4.6), (170, 92, 70))] + apron(rot, 0.5, 0.5, STREET, (190, 172, 146))


def vsetaty_small(rot, snow):
    """Všetaty, the other house, higher and narrower: two plastered floors with yellow bands on the stone foot, the half-timbered floor over them under a low hipped roof with a small gable to the tracks; at its side the veranda begins (photos Všetaty, nádražní budova; nádraží, budova)"""
    a, b, y0, y1, H1, H = 0.12, 0.62, 0.32, 0.76, m(6.4), m(9.2)
    T = timbered(VS_F, VS_K, pitch=0.0833, rows=(m(0.8), H - H1 - 0.5))
    xs = row(3, a, b)
    S = block(rot, snow, a, b, y0, y1, H1, VS_W, None, trim=(134, 82, 60), floors=((m(1.4), m(2.9)), (m(4.3), m(5.6))), xs=xs, w=0.038, nside=3, shape=None, extra=then(_vs_stone(a, b, y0, y1), strips(a, b, y0, y1, (226, 184, 84), 0.0, ((m(3.8), 0.5), (H1 - 0.6, 0.5)))), **KW)
    S += [rot.solid(box(a - 0.008, b + 0.008, y0 - 0.008, y1 + 0.008, H1, H), mat=lambda ctx: windows(xs, 0.034, H1 + m(0.8), H1 + m(2.1), VS_K, ys=row(3, y0, y1))(ctx, T(ctx, H1, H - H1)))]
    S += [rot.solid(hip_prism(a - 0.046, b + 0.046, y0 - 0.046, y1 + 0.046, H - m(0.2), H + m(2.4), 0.16), mat=season_snow(sheet_metal(VS_R), snow, 0.5))]
    S += cross_gable(rot, snow, 0.25, 0.49, y0 - 0.014, y1 + 0.014, H, m(1.8), attic(planks((104, 58, 44), 0.018), 0.37, H + m(0.4), 0.022, m(0.6), 1), sheet_metal(VS_R), 0.030)
    return S + _vs_veranda(rot, b, 1.0, y0, y1) + [chimney(rot, x, 0.60, H + m(1.6), H + m(3.4), (170, 92, 70)) for x in (0.26, 0.48)] + apron(rot, 0.5, 0.5, STREET, (190, 172, 146))


# ----------------------------------------------------------------- Řevnice
RE_W, RE_T, RE_K, RE_R = (252, 230, 112), (222, 180, 62), (112, 44, 44), (92, 86, 86)
RE_KW = dict(trim=RE_T, socle=(196, 172, 134), socle_z=m(0.9), shape=None, **KW)


def revnice_gable(rot, snow):
    """Řevnice, the part with the broad gable: strong lemon yellow with darker yellow corner blocks and frames on a stone foot, the top floor under the roof wine-brown boards, wine-red doors; at the outer side the lower recessed end (photo Řevnice, nádraží (2), July 2025; the track side is taken to be the same)"""
    y0, y1, H, a, b = 0.38, 0.76, m(7.6), 0.30, 0.90
    R, K = sheet_metal(RE_R), planks(RE_K, 0.018)
    S = block(rot, snow, 0.05, 1.0, y0 + 0.02, y1 - 0.02, H - m(0.2), RE_W, None, floors=TWO, xs=(0.11, 0.22, 0.95), w=0.040, nside=2, extra=toothed(0.05, 2, y0 + 0.02, y1 - 0.02, RE_T, 0.026), **RE_KW)
    S += clipped_roof(_Turned(rot), snow, y0 + 0.02, y1 - 0.02, 0.05, 1.3, H - m(0.2), m(3.0), lambda ctx: K(ctx), R, over=0.046, at=0.30, depth=0.12, t=1.5)
    xs = row(3, a + 0.02, b - 0.02)
    S += block(rot, snow, a, b, y0 - 0.02, y1 + 0.02, H, RE_W, None, floors=TWO, xs=xs, w=0.046, nside=0, extra=then(toothed(a, b, y0 - 0.02, y1 + 0.02, RE_T, 0.026), strips(a, b, y0, y1, RE_T, 0.0, ((m(3.9), 0.8),))), doors=tuple((c, 0.050, m(3.0)) for c in xs), door=(128, 40, 40), **RE_KW)
    S += [rot.solid(box(a - 0.008, b + 0.008, y0 - 0.028, y1 + 0.028, H, H + m(0.9)), mat=K)]
    S += clipped_roof(rot, snow, a - 0.008, b + 0.008, y0 - 0.028, y1 + 0.028, H + m(0.9), m(3.4), attic(K, (a + b) / 2, H + m(1.4), 0.024, m(1.1), 3, "x", (170, 90, 78), 0.040), R, over=0.050, at=0.52, depth=0.10, t=1.5)
    return S + [chimney(rot, x, 0.57, H + m(2.8), H + m(4.8), (214, 206, 190)) for x in (0.52, 0.70)] + [board(rot, 0.50, 0.70, y1 + 0.022, m(3.5), m(4.4)), track_board(rot, 0.50, 0.70, y0 - 0.024, m(3.5), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def revnice_end(rot, snow):
    """Řevnice, the quieter part: the same lemon yellow, at its end the wine-brown boarded gable, beside it the low yellow annexe (the same photograph)"""
    b, y0, y1, H = 0.70, 0.40, 0.74, m(7.4)
    R, K = sheet_metal(RE_R), planks(RE_K, 0.018)
    S = block(rot, snow, 0.0, b, y0, y1, H, RE_W, None, floors=TWO, xs=(0.12, 0.33, 0.54), w=0.048, nside=2, extra=then(toothed(-1, b, y0, y1, RE_T, 0.026), strips(-1, b, y0, y1, RE_T, 0.0, ((m(3.9), 0.8),))), **RE_KW)
    S += [rot.solid(box(b - 0.02, b + 0.007, y0, y1, H - m(0.6), H - 0.4), mat=K)]
    S += clipped_roof(_Turned(rot), snow, y0, y1, -0.4, b + 0.006, H, m(3.0), attic(K, 0.57, H + m(0.7), 0.024, m(1.0), 2, "x", (170, 90, 78)), R, over=0.050, at=0.62, depth=0.08, t=1.5)
    S += block(rot, snow, b + 0.03, 0.97, 0.46, 0.70, m(3.4), RE_W, None, floors=((m(1.0), m(2.3)),), n=2, w=0.036, nside=1, **RE_KW) + [rot.solid(gable_roof(b, 0.99, 0.44, 0.72, m(3.3), m(4.6), 1.3, "x"), mat=season_snow(sheet_metal((150, 146, 140)), snow, 0.5))]
    return S + [chimney(rot, 0.36, 0.57, H + m(2.2), H + m(4.2), (214, 206, 190)), chimney(rot, 0.88, 0.58, m(4.2), m(5.8), (196, 186, 170), 0.012)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Čáslav
CA_W, CA_T, CA_R, CA_V = (188, 80, 60), (226, 214, 200), (98, 96, 100), (134, 62, 54)


def caslav_left(rot, snow):
    """Čáslav, one half of the long house: brick-red plaster with pale corner strips and white window frames, a one-storey wing and half of the two-storey middle with its flat triangular gable, dark grey roofs, the canopy with a dark red-brown roof on thin posts along the whole length; the other half is its mirror image (photos
    Čáslav železniční stanice (srpen 2025); Čáslav-nádraží-z-lávky2024)"""
    rot = Clip(rot)
    y0, y1, R = 0.42, 0.76, sheet_metal(CA_R)
    kw = dict(trim=(246, 244, 238), socle=(140, 128, 120), socle_z=m(0.6), shape=None, **KW)
    H1, H, a = m(4.2), m(7.8), 0.46
    S = block(rot, snow, 0.05, a, y0 + 0.02, y1 - 0.02, H1, CA_W, None, floors=((m(1.1), m(2.8)),), n=4, w=0.042, nside=2, extra=strips(0.05, a, y0 + 0.02, y1 - 0.02, CA_T, 0.018), **kw) + end_gables(rot, snow, 0.05, a, y0 + 0.02, y1 - 0.02, H1, m(2.4), CA_W, R, 0.030)
    S += block(rot, snow, a, 1.3, y0, y1, H, CA_W, None, floors=TWO, xs=(0.55, 0.68, 0.81, 0.94), w=0.044, nside=2, extra=strips(a, 3, y0, y1, CA_T, 0.020, ((m(4.6), 0.5), (H - m(0.15), 0.7))), **kw) + end_gables(rot, snow, a, 1.3, y0, y1, H, m(2.4), CA_W, R, 0.040)
    S += cross_gable(rot, snow, 0.80, 1.20, y0 - 0.010, y1 + 0.010, H, m(1.7), attic(flat(CA_W, 5), 1.0, H + m(0.35), 0.050, m(0.6), 1), R, 0.030)
    S += track_roof(rot, 0.0, 1.0, y0, m(4.4), depth=0.18, sheet=CA_V, post=(92, 76, 70), n=6, drop=1.0) + [rot.solid(box(0.0, 1.0, y0 - 0.186, y0 - 0.178, m(3.3), m(3.7)), (104, 48, 44))]
    return S + [chimney(rot, x, 0.58, H + m(1.6), H + m(3.2), (190, 100, 74)) for x in (0.62, 0.86)] + [rot.solid(box(0.88, 1.0, y0 - 0.192, y0 - 0.184, m(3.0), m(3.9)), (31, 63, 148))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# --------------------------------------------------------------- Strančice
SN_W, SN_T, SN_R = (238, 236, 234), (164, 160, 162), sheet_metal((150, 148, 144))
SN_KW = dict(trim=SN_T, socle=(138, 134, 134), socle_z=m(0.9), shape=None, **KW)


def _sn(a, b, y0, y1, H):
    def brackets(ctx, out):
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > H - m(0.75)) & (ctx.z < H - m(0.15)) & (np.mod(u, 0.026) < 0.010), (118, 114, 114))
    return then(toothed(a, b, y0, y1, SN_T, 0.028), strips(a, b, y0, y1, SN_T, 0.0, ((m(3.9), 0.7),)), brackets)


def strancice_house(rot, snow):
    """Strančice, the greater part of the house: two storeys, white with rough grey corner stones and window frames, a row of small brackets under a low grey hipped roof (photos Strančice, nádraží (2), August 2026; Strančice, nádražní budova, z lávky)"""
    rot = Clip(rot)
    b, y0, y1, H = 0.92, 0.38, 0.76, m(7.8)
    S = block(rot, snow, -0.5, b, y0, y1, H, SN_W, None, floors=TWO, xs=row(6, 0.0, b), w=0.042, nside=3, extra=_sn(-3, b, y0, y1, H), doors=((0.383, 0.050, m(2.8)),), door=(70, 66, 68), **SN_KW)
    S += [rot.solid(hip_prism(-1.0, b + 0.046, y0 - 0.046, y1 + 0.046, H, H + m(2.2), 1.50), mat=season_snow(SN_R, snow, 0.5))]
    return S + [chimney(rot, x, 0.57, H + m(1.6), H + m(3.2), (140, 134, 132)) for x in (0.20, 0.62)] + [track_board(rot, 0.36, 0.56, y0 - 0.004, m(3.5), m(4.4)), rot.solid(box(b, b + 0.007, 0.48, 0.66, m(3.5), m(4.4)), (31, 63, 148))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def strancice_end(rot, snow):
    """Strančice, the end of the house and the low gabled annexe beside it, white under a light grey roof (the same photographs)"""
    rot = Clip(rot)
    a, y0, y1, H = 0.42, 0.38, 0.76, m(7.8)
    S = block(rot, snow, a, 1.5, y0, y1, H, SN_W, None, floors=TWO, xs=(0.50, 0.65, 0.80, 0.94), w=0.042, nside=3, extra=_sn(a, 3, y0, y1, H), **SN_KW)
    S += [rot.solid(hip_prism(a - 0.046, 2.0, y0 - 0.046, y1 + 0.046, H, H + m(2.2), 1.14), mat=season_snow(SN_R, snow, 0.5))]
    S += block(rot, snow, 0.06, a, 0.44, 0.74, m(3.8), SN_W, None, floors=((m(1.1), m(2.6)),), n=3, w=0.040, nside=2, extra=toothed(0.06, 2, 0.44, 0.74, SN_T, 0.022), **SN_KW) + end_gables(rot, snow, 0.06, a, 0.44, 0.74, m(3.8), m(2.4), SN_W, SN_R, 0.034)
    return S + [chimney(rot, 0.74, 0.57, H + m(1.6), H + m(3.2), (140, 134, 132)), chimney(rot, 0.24, 0.60, m(5.4), m(7.0), (140, 134, 132), 0.012)] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ------------------------------------------------------------------- Velim
VE_W, VE_R, VE_T = (242, 230, 196), (204, 40, 42), (252, 244, 220)
VE_KW = dict(trim=(178, 120, 84), socle=(214, 200, 166), socle_z=m(0.6), shape=None, **KW)


def _ve_roof(c="x"):
    def f(ctx):                                                            # red sheet in rows, like tiles
        out = tiles(VE_R, row_px=1.5, dark=0.84, speck=0.03)(ctx)
        return out
    return f


def dome(rot, snow, a, b, y0, y1, H, h1, h2, over=0.040, spike=True):
    """a red roof whose lower part bulges like a bell, a flatter tent on it with a spike"""
    def low(p):
        t = np.clip((p[2] / ZW - H) / h1, 0, 1)
        s = over - (over + 0.055) * np.sin(t * np.pi / 2) ** 1.6
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.75, np.maximum(H - 0.4 - p[2] / ZW, p[2] / ZW - H - h1) * ZW)
    S = [rot.solid(low, mat=season_snow(_ve_roof(), snow, 0.2)), rot.solid(hip_prism(a + 0.043, b - 0.043, y0 + 0.043, y1 - 0.043, H + h1, H + h1 + h2, max(0.0, (b - a) - (y1 - y0))), mat=season_snow(_ve_roof(), snow, 0.5)), rot.solid(box(a + 0.040, b - 0.040, y0 + 0.040, y1 - 0.040, H + h1 - 0.5, H + h1 + 0.35), (164, 26, 30))]
    if spike:
        S += [rot.solid(box((a + b) / 2 - 0.006, (a + b) / 2 + 0.006, (y0 + y1) / 2 - 0.006, (y0 + y1) / 2 + 0.006, H + h1 + h2 - 0.8, H + h1 + h2 + m(0.9)), (170, 30, 34))]
    return S


def _ve_porch(rot, snow, a, b):
    """the deep eaves over the open porch on the track side"""
    S = [rot.solid(gable_roof(a - 0.01, b + 0.01, 0.24, 0.84, m(3.9), m(7.4), 1.5, "x"), mat=season_snow(_ve_roof(), snow, 0.5))]
    return S + [post(rot, x, 0.265, m(4.0), (150, 60, 48), 0.009) for x in row(3, a, b)] + [rot.solid(box(a, b, 0.258, 0.272, m(3.7), m(4.1)), (150, 60, 48))]


def velim_dome(rot, snow):
    """Velim, repaired before 2023, the end with the high domed roof: one storey, light cream, bright red metal roof with a spike, before it on the platform the glass shelter in a red-brown frame (photo Velim, nádražní budova, August 2023)"""
    a, b, y0, y1, H = 0.28, 0.90, 0.34, 0.80, m(4.4)
    S = block(rot, snow, 0.0, b, y0 + 0.03, y1 - 0.02, H - 0.4, VE_W, None, floors=((m(1.1), m(2.9)),), xs=(0.08, 0.20), w=0.044, nside=0, **VE_KW) + _ve_porch(rot, snow, 0.0, 0.42)
    S += block(rot, snow, a, b, y0, y1, H, VE_W, None, floors=((m(1.1), m(2.9)),), n=3, w=0.050, nside=3, extra=strips(a, b, y0, y1, VE_T, 0.018, ((H - 0.6, 0.6),)), **VE_KW) + dome(rot, snow, a, b, y0, y1, H, m(3.6), m(2.6))

    def pane(ctx):
        u = np.where(side_of(ctx), ctx.x, ctx.y)
        out = np.tile(np.array((150, 172, 180), float), (ctx.z.size, 1))
        out = paint(out, ctx.z < m(0.9), VE_W)
        return paint(out, (np.mod(u - 0.36, 0.088) < 0.010) | (ctx.z > m(2.7)), (160, 78, 58))
    return S + [rot.solid(box(0.36, 0.80, 0.19, 0.30, 0, m(2.9)), mat=pane), rot.solid(box(0.345, 0.815, 0.175, 0.315, m(2.9), m(3.3)), (150, 66, 50), snow=True)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def velim_middle(rot, snow):
    """Velim, the long low middle, its red roof reaching over the open porch on the track side; it can repeat (the same photograph)"""
    S = block(rot, snow, 0.0, 1.0, 0.37, 0.78, m(4.2), VE_W, None, floors=((m(1.1), m(2.9)),), n=5, w=0.048, nside=0, doors=((0.5, 0.050, m(2.9)),), door=(150, 92, 62), **VE_KW) + _ve_porch(rot, snow, 0.0, 1.0)
    return S + [rot.solid(box(x - 0.07, x + 0.07, 0.33, 0.355, m(0.45), m(0.62)), (136, 92, 60)) for x in (0.25, 0.75)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def velim_end(rot, snow):
    """Velim, the end with the small dome over the entrance and the flat domed roof beside it (the same photograph)"""
    a, b, y0, y1, H = 0.10, 0.48, 0.32, 0.80, m(4.4)
    S = block(rot, snow, b - 0.02, 1.0, 0.37, 0.78, m(4.2), VE_W, None, floors=((m(1.1), m(2.9)),), xs=(0.58, 0.92), w=0.044, nside=0, doors=((0.75, 0.060, m(3.0)),), door=(150, 92, 62), **VE_KW) + _ve_porch(rot, snow, b, 1.0)
    S += block(rot, snow, a, b, y0, y1, H, VE_W, None, floors=((m(1.1), m(2.9)),), n=2, w=0.050, nside=3, extra=strips(a, b, y0, y1, VE_T, 0.018, ((H - 0.6, 0.6),)), **VE_KW) + dome(rot, snow, a, b, y0, y1, H, m(1.8), m(1.1), spike=False)
    S += [rot.solid(box(0.64, 0.86, 0.42, 0.72, m(5.2), m(6.8)), mat=season_snow(_ve_roof(), snow, 0.2))] + dome(rot, snow, 0.64, 0.86, 0.45, 0.67, m(6.6), m(1.4), m(1.7), over=0.024)
    return S + [track_board(rot, 0.66, 0.84, 0.254, m(3.6), m(4.5))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------- Stará Boleslav
SB_B, SB_S, SB_K, SB_R, SB_L = (146, 82, 62), (84, 80, 78), (98, 62, 48), (92, 86, 88), (232, 224, 204)
SB_Y = (0.42, 0.78, m(7.4))


def _sb_walls(a, b, y0, y1):
    """nearly black rough stone below, red-brown brick above, a pale line between them"""
    def f(ctx, out):
        from stations_regular import brick_rows
        out = brick_rows(SB_B)(ctx, out)
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(4.0)) & (np.linalg.norm(out - np.array(SB_B, float), axis=1) < 30)
        out = np.where(low[:, None], rubble(SB_S, (60, 56, 55))(ctx, flat(SB_S, 8)(ctx)), out)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(4.0)) < 0.5), (178, 160, 130))
    return f


SB_KW = dict(trim=SB_L, shape=None, **KW)


def _sb_house(rot, snow, a, b, xs):
    y0, y1, H = SB_Y
    S = block(rot, snow, a, b, y0, y1, H, SB_B, None, floors=TWO, xs=xs, w=0.040, nside=2, extra=_sb_walls(a, b, y0, y1), **SB_KW)
    return S


def _sb_veranda(rot, a, b):
    y0 = SB_Y[0]
    return track_roof(rot, a, b, y0, m(4.4), depth=0.19, sheet=(120, 108, 102), post=(110, 66, 50), n=max(2, round((b - a) * 6)), drop=1.0) + [rot.solid(box(a, b, y0 - 0.186, y0 - 0.174, m(3.3), m(3.8)), (110, 66, 50)), rot.solid(box(a, b, y0 - 0.17, y0, 0, 0.6), (168, 150, 124))]


def _sb_gable(name):
    """the end gable of brick over the white band with the station's name"""
    y0, y1, H = SB_Y

    def f(ctx):
        from stations_regular import brick_rows
        out = attic(lambda c: brick_rows(SB_B)(c, flat(SB_B, 6)(c)), (y0 + y1) / 2, H + m(1.0), 0.026, m(1.2), 2, "y", SB_L)(ctx)
        band = side_of(ctx, "y") & (np.abs(ctx.z - H - m(0.30)) < m(0.34))
        out = paint(out, band, (240, 238, 228))
        return paint(out, band & (np.abs(ctx.z - H - m(0.30)) < m(0.16)) & (np.abs(ctx.y - (y0 + y1) / 2) < 0.12) & (np.mod(ctx.y, 0.018) < 0.011), (52, 48, 48))
    return f


def boleslav_cabin(rot, snow):
    """Stará Boleslav, the end with the cabin: below nearly black rough stone, above red-brown brick, a white band with the name under the gable, brown timber eaves; along the track the deep veranda on brown posts that ends in a little half-timbered cabin, white with green lattice (photos Stará Boleslav, nádražní budova (01);
    nádražní budova, z ulice; nádraží, zastřešení, October 2024)"""
    y0, y1, H = SB_Y
    a = 0.12
    R = sheet_metal(SB_R)
    S = _sb_house(rot, snow, a, 1.0, row(4, a, 1.0)) + end_gables(rot, snow, a, 1.4, y0, y1, H, m(3.4), _sb_gable(True), R, 0.054)
    S = S + [rot.solid(gable_roof(a - 0.060, a - 0.052, y0 - 0.056, y1 + 0.056, H - m(1.2), H + m(3.4) + 1.2, 2.4, "x"), SB_K)] + _sb_veranda(rot, 0.10, 1.0)
    T = timbered((240, 238, 230), (92, 52, 44), pitch=0.052, braces=False, rows=(m(1.1), m(2.9)))

    def cab(ctx):
        out = T(ctx)
        u = np.where(side_of(ctx), ctx.x - 0.02, ctx.y - (y0 - 0.17))
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - m(2.0)) < m(0.75)) & (np.abs(np.mod(u, 0.156) - 0.078) < 0.022), (120, 134, 136))
        lat = side_of(ctx) & (ctx.n[:, 1] < 0) & (ctx.x > 0.115) & (ctx.z > m(1.1)) & (ctx.z < m(3.4))
        return np.where(lat[:, None], np.where((np.mod(ctx.x * 90 + ctx.z, 1.7) < 0.85)[:, None], np.array((88, 150, 124), float), np.array((226, 232, 222), float)), out)
    S += [rot.solid(box(0.02, 0.16, y0 - 0.175, y0 - 0.005, 0, m(3.6)), mat=cab), rot.solid(box(0.0, 0.18, y0 - 0.200, y0 + 0.01, m(3.6), m(4.0)), (112, 100, 96), snow=True)]
    return S + [chimney(rot, 0.52, 0.60, H + m(2.8), H + m(4.6), (150, 92, 72))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def boleslav_middle(rot, snow):
    """Stará Boleslav, the middle with its small gable to the street and the tracks, the veranda going on (the same photographs)"""
    y0, y1, H = SB_Y
    R = sheet_metal(SB_R)
    S = _sb_house(rot, snow, 0.0, 1.0, (0.08, 0.20, 0.80, 0.92)) + [rot.solid(gable_roof(-0.02, 1.02, y0 - 0.054, y1 + 0.054, H - m(1.05), H + m(3.4) + 1.0, 1.6, "x"), mat=season_snow(R, snow, 0.5))]
    a, b = 0.30, 0.70
    S += block(rot, snow, a, b, y0 - 0.014, y1 + 0.05, H + m(0.5), SB_B, None, floors=TWO, n=3, w=0.040, nside=0, extra=_sb_walls(a, b, y0 - 0.014, y1 + 0.05), doors=((0.5, 0.054, m(3.0)),), door=(116, 84, 62), **SB_KW)
    from stations_regular import brick_rows
    S += cross_gable(rot, snow, a, b, y0 - 0.014, y1 + 0.05, H + m(0.5), m(2.9), attic(lambda c: paint(brick_rows(SB_B)(c, flat(SB_B, 6)(c)), side_of(c) & (np.abs(c.z - H - m(0.8)) < m(0.26)), (240, 238, 228)), 0.5, H + m(1.5), 0.026, m(1.0), 2, "x", SB_L), R, 0.046)
    return S + _sb_veranda(rot, 0.0, 1.0) + [chimney(rot, x, 0.60, H + m(2.8), H + m(4.6), (150, 92, 72)) for x in (0.14, 0.86)] + [board(rot, 0.41, 0.59, y1 + 0.052, m(3.6), m(4.5)), track_board(rot, 0.41, 0.59, y0 - 0.192, m(3.2), m(4.1))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def boleslav_end(rot, snow):
    """Stará Boleslav, the other end, plain, with the same gable (the same photographs)"""
    y0, y1, H = SB_Y
    b = 0.86
    S = _sb_house(rot, snow, 0.0, b, row(4, 0.0, b)) + end_gables(rot, snow, -0.4, b, y0, y1, H, m(3.4), _sb_gable(True), sheet_metal(SB_R), 0.054)
    return S + [rot.solid(gable_roof(b + 0.052, b + 0.060, y0 - 0.056, y1 + 0.056, H - m(1.2), H + m(3.4) + 1.2, 2.4, "x"), SB_K)] + _sb_veranda(rot, 0.0, 0.92) + [chimney(rot, 0.40, 0.60, H + m(2.8), H + m(4.6), (150, 92, 72))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# -------------------------------------------------------------- Dobřichovice
DO_W, DO_T, DO_R = (248, 230, 164), (228, 186, 90), sheet_metal((98, 96, 98))
DO_Y = (0.40, 0.76, m(7.6))


def _do_front(xs):
    def f(ctx, out):
        H = DO_Y[2]
        s = np.abs(ctx.n[:, 2]) < 0.5
        out = strips(-3, 3, 0, 1, DO_T, 0.0, ((m(4.1), 0.8), (H - m(0.9), 0.5), (H - m(0.15), 0.9)))(ctx, out)
        for c in xs:                                                              # pilasters between the windows of the upper floor
            out = paint(out, side_of(ctx) & (np.abs(ctx.x - c) < 0.009) & (ctx.z > m(4.3)) & (ctx.z < H - m(1.0)), DO_T)
        low = s & (ctx.z < m(3.9)) & (np.linalg.norm(out - np.array(DO_W, float), axis=1) < 16)
        return np.where((low & (np.mod(ctx.z, m(0.55)) < 0.4))[:, None], out - 24, out)
    return f


def _do_veranda(rot, a, b, n):
    """the veranda on white cast iron columns and the low yellow fence"""
    y0 = DO_Y[0]
    S = track_roof(rot, a, b, y0, m(4.2), depth=0.17, sheet=(150, 152, 150), post=(244, 244, 238), n=n, drop=0.8) + [rot.solid(box(a, b, y0 - 0.168, y0 - 0.158, m(3.2), m(3.6)), (244, 244, 238))]
    S += [rot.solid(lambda p, x=x: np.maximum(np.abs(p[1] - (y0 - 0.163) * TW) - 0.5, np.maximum(np.abs(np.abs(p[0] - x * TW) - (p[2] / ZW - m(2.6)) * ZW * 0.8) * 0.75 - 0.5, np.maximum(m(2.6) - p[2] / ZW, p[2] / ZW - m(3.3)) * ZW)), (244, 244, 238)) for x in row(n, a, b)]
    return S + [rot.solid(lambda p: np.maximum(sd_box_(p, (a, y0 - 0.215, 0), (b, y0 - 0.209, m(1.0))), np.minimum(np.abs(p[2] / ZW - m(0.9)) - 0.3, (np.abs(np.mod(p[0] / TW, 0.024) - 0.012) - 0.003) * TW)), (244, 214, 70))]


def dobrichovice_side(rot, snow):
    """Dobřichovice, an end of the yellow villa: two storeys, pilasters between the windows, a low dark hipped roof, beside it the flat-roofed one-storey corner block; the veranda on white cast iron columns begins (photos Dobřichovice, nádraží (2), July 2025; Dobřichovice, železniční nádraží, 2008)"""
    rot = Clip(rot)
    y0, y1, H = DO_Y
    a = 0.34
    xs = (0.46, 0.66, 0.88)
    kw = dict(trim=DO_T, socle=(206, 184, 130), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, a, 1.5, y0, y1, H, DO_W, None, floors=TWO, xs=xs, w=0.044, nside=3, extra=then(_do_front((0.56, 0.77, 0.985)), toothed(a, 5, y0, y1, DO_T, 0.026)), **kw) + [rot.solid(hip_prism(a - 0.034, 2.4, y0 - 0.034, y1 + 0.034, H + m(0.2), H + m(2.2), 1.70), mat=season_snow(DO_R, snow, 0.5)), gutter(rot, a - 0.02, 1.2, y0 - 0.02, y1 + 0.02, H - 0.2, m(0.35), DO_T)]
    S += block(rot, snow, 0.05, a, y0 - 0.15, y1 - 0.04, m(4.4), DO_W, None, floors=((m(1.1), m(2.9)),), n=2, w=0.046, nside=3, extra=toothed(0.05, 5, y0 - 0.15, y1 - 0.04, DO_T, 0.024), **kw) + [gutter(rot, 0.036, a + 0.014, y0 - 0.164, y1 - 0.026, m(4.4), m(0.55), DO_T)]
    from stations_olk import flat_roof
    S += [flat_roof(rot, 0.036, a + 0.014, y0 - 0.164, y1 - 0.026, m(4.95) - 0.5, (138, 134, 126))]
    return S + _do_veranda(rot, a, 1.0, 3) + [chimney(rot, x, 0.58, H + m(1.6), H + m(3.4), (206, 100, 64)) for x in (0.62, 0.92)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def dobrichovice_middle(rot, snow):
    """Dobřichovice, the middle under the flat triangular pediment (the same photographs)"""
    y0, y1, H = DO_Y
    a, b = 0.24, 0.76
    kw = dict(trim=DO_T, socle=(206, 184, 130), socle_z=m(0.6), shape=None, **KW)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, DO_W, None, floors=TWO, xs=(0.11, 0.30, 0.50, 0.70, 0.89), w=0.044, nside=0, extra=_do_front((0.015, 0.205, 0.40, 0.60, 0.795, 0.985)), doors=((0.5, 0.056, m(3.0)),), door=(128, 70, 48), **kw) + [rot.solid(gable_roof(-0.02, 1.02, y0 - 0.034, y1 + 0.034, H + m(0.1), H + m(2.2) + 0.4, 1.4, "x"), mat=season_snow(DO_R, snow, 0.5)), gutter(rot, 0.0, 1.0, y0 - 0.02, y1 + 0.02, H - 0.2, m(0.35), DO_T)]

    def ped(ctx):
        d = m(2.3) * (1 - np.abs(ctx.x - 0.5) / 0.26) - (ctx.z - H - m(0.2))
        return paint(flat(DO_W, 4)(ctx), side_of(ctx) & ((d < m(0.55)) | (ctx.z < H + m(0.6))), DO_T)
    S += cross_gable(rot, snow, a, b, y0 - 0.026, y1 + 0.026, H + m(0.2), m(2.3), ped, DO_R, 0.010)
    return S + _do_veranda(rot, 0.0, 1.0, 4) + [chimney(rot, x, 0.58, H + m(1.8), H + m(3.4), (206, 100, 64)) for x in (0.12, 0.88)] + [track_board(rot, 0.41, 0.59, y0 - 0.174, m(3.3), m(4.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Lužná
LU_W, LU_J, LU_R, LU_B = (232, 224, 202), (196, 184, 158), sheet_metal((112, 104, 102)), (146, 66, 54)
LU_Y = (0.42, 0.78)


def _lu(xs=(), arches=True):
    """whitish cut stone, a round arch over every door and window of the ground floor"""
    def f(ctx, out):
        out = rubble(LU_W, LU_J)(ctx, out)
        out = arched(xs, ((0, m(2.7)),), 0.044, (206, 194, 168))(ctx, out) if arches else out
        return strips(-3, 3, 0, 1, (244, 238, 220), 0.0, ((m(4.2), 0.7),))(ctx, out)
    return f


LU_KW = dict(trim=(250, 246, 234), socle=(186, 176, 154), socle_z=m(0.6), shape=None, **KW)


def luzna_middle(rot, snow):
    """Lužná u Rakovníka, the two-storey middle of whitish cut stone with round-arched openings behind the veranda; it can repeat (photos Lužná u Rakovníka - nádraží (stav červen 2026) (1) and (5))"""
    y0, y1, H = *LU_Y, m(7.6)
    xs = row(5, 0.0, 1.0)
    S = block(rot, snow, 0.0, 1.0, y0, y1, H, LU_W, None, floors=TWO, xs=xs, w=0.044, nside=0, extra=_lu(xs), **LU_KW) + [rot.solid(gable_roof(-0.02, 1.02, y0 - 0.036, y1 + 0.036, H - m(0.3), H + m(2.2), 1.5, "x"), mat=season_snow(LU_R, snow, 0.5))]
    return S + _lu_veranda(rot, 0.0, 1.0, 4) + [chimney(rot, x, 0.60, H + m(1.5), H + m(3.2), (206, 196, 172)) for x in (0.3, 0.8)] + apron(rot, 0.5, 0.5, STREET, TRACK)


def _lu_veranda(rot, a, b, n):
    return track_roof(rot, a, b, LU_Y[0], m(4.2), depth=0.17, sheet=(126, 116, 112), post=(150, 70, 58), n=n, drop=0.8) + [rot.solid(box(a, b, LU_Y[0] - 0.174, LU_Y[0] - 0.164, m(3.4), m(3.8)), (150, 70, 58))]


def luzna_end(hut):
    def model(rot, snow):
        """Lužná u Rakovníka, an end of the house: a three-storey part of white cut stone with a gable to the street, the tracks and the end, red-brown roof edges, round holes in the corners, beside it the middle begins; at one end the dark low hut stands before it (the same photographs)"""
        y0, y1, H, H2 = *LU_Y, m(10.0), m(7.6)
        b, a = 0.90, 0.30
        xs = row(3, a, b)
        S = block(rot, snow, 0.0, a, y0, y1, H2, LU_W, None, floors=TWO, xs=(0.07, 0.21), w=0.044, nside=0, extra=_lu((0.07, 0.21)), **LU_KW) + [rot.solid(gable_roof(-0.02, a + 0.02, y0 - 0.036, y1 + 0.036, H2 - m(0.3), H2 + m(2.2), 1.5, "x"), mat=season_snow(LU_R, snow, 0.5))]
        Y0, Y1 = y0 - 0.02, y1 + 0.03
        fl = TWO + ((m(7.7), m(9.0)),)
        S += block(rot, snow, a, b, Y0, Y1, H, LU_W, None, floors=fl[:2], xs=xs, w=0.044, nside=3, extra=then(_lu(xs), windows((), 0, 0, 0)), **LU_KW)

        rise, yc, xc = m(3.1), (Y0 + Y1) / 2, (a + b) / 2

        def tri(axis, c):                                                           # the window of the third storey stands in the gable
            def f(ctx):
                out = rubble(LU_W, LU_J)(ctx, flat(LU_W, 6)(ctx))
                u, z = (ctx.x if axis == "x" else ctx.y) - c, ctx.z - H
                out = paint(out, side_of(ctx, axis) & (np.abs(u) < 0.036) & (z > -m(0.9)) & (z < m(1.0)), (250, 246, 234))
                return paint(out, side_of(ctx, axis) & (np.abs(u) < 0.029) & (np.abs(u) > 0.003) & (z > -m(0.7)) & (z < m(0.8)), PANE)
            return f
        RF = season_snow(LU_R, snow, 0.5)
        S += [rot.solid(gable_prism(a, b, Y0, Y1, H - 0.2, H + rise - 0.6, "y"), mat=tri("x", xc)), rot.solid(gable_prism(a, b, Y0, Y1, H - 0.2, H + rise - 0.6, "x"), mat=tri("y", yc))]
        S += [rot.solid(gable_roof(a, b, Y0 - 0.044, Y1 + 0.044, H, H + rise + 1.0, 1.6, "y"), mat=RF), rot.solid(gable_roof(a - 0.01, b + 0.044, Y0, Y1, H, H + rise + 1.0, 1.6, "x"), mat=RF)]
        S += [rot.solid(gable_roof(a - 0.003, b + 0.003, y, y + 0.007, H - 0.6, H + rise + 1.2, 2.4, "y"), LU_B) for y in (Y0 - 0.050, Y1 + 0.043)] + [rot.solid(gable_roof(b + 0.043, b + 0.050, Y0 - 0.003, Y1 + 0.003, H - 0.6, H + rise + 1.2, 2.4, "x"), LU_B)]

        def third(ctx):
            out = rubble(LU_W, LU_J)(ctx, flat(LU_W, 6)(ctx))
            for ax, c in (("x", (a + b) / 2), ("y", yc)):
                u = ctx.x if ax == "x" else ctx.y
                out = paint(out, side_of(ctx, ax) & (np.abs(u - c) < 0.036) & (ctx.z > H - m(0.9)), (250, 246, 234))
                out = paint(out, side_of(ctx, ax) & (np.abs(u - c) < 0.029) & (np.abs(u - c) > 0.003) & (ctx.z > H - m(0.7)), PANE)
                for d in (-0.20, 0.20) if ax == "x" else (-0.14, 0.14):
                    out = paint(out, side_of(ctx, ax) & (np.hypot((u - c - d) * TW, (ctx.z - m(8.6)) * ZW) < 1.9), PANE)
            return out
        S += [rot.solid(box(a - 0.001, b + 0.001, Y0 - 0.001, Y1 + 0.001, m(7.2), H - 0.2), mat=third)]
        S += _lu_veranda(rot, 0.0, 0.84, 4) + [track_board(rot, 0.52, 0.72, Y0 - 0.004, m(4.5), m(5.4)), rot.solid(box(b, b + 0.007, 0.50, 0.70, m(4.6), m(5.6)), (31, 100, 180))]
        if hut:
            S += [rot.solid(box(0.72, 0.98, 0.10, 0.30, 0, m(3.0)), mat=lambda ctx: windows(row(3, 0.72, 0.98), 0.060, m(1.4), m(2.5), (92, 56, 50), ys=row(2, 0.10, 0.30))(ctx, paint(flat((112, 70, 62), 6)(ctx), ctx.z < m(1.2), (190, 172, 150)))), rot.solid(box(0.69, 1.0, 0.07, 0.33, m(3.0), m(3.5)), (82, 74, 74), snow=True)]
        return S + [chimney(rot, 0.60, 0.60, H + m(2.4), H + m(4.0), (206, 196, 172))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


# --------------------------------------------------------------- Křivoklát
def krivoklat(rot, snow):
    """Křivoklát, the stop below the castle: a mountain hut of the 1970s: a foot of brown field stone, a white ground floor, a slanting dark brown timber roof whose peak is off the middle, a big balcony of dark planks round the corner, beside it the glass waiting room in timber frames (photos Křivoklát, železniční zastávka (01);
    železniční zastávka, budova, April 2014)"""
    W, K, ST, R = (234, 232, 224), (84, 52, 42), (158, 128, 94), (142, 78, 54)
    y0, y1, F = 0.36, 0.76, m(4.0)
    pk, xl, xr = (0.34, m(9.2)), (0.04, m(6.2)), (0.98, m(3.9))

    def zr(x):
        return np.where(x < pk[0], xl[1] + (pk[1] - xl[1]) * (x - xl[0]) / (pk[0] - xl[0]), pk[1] + (xr[1] - pk[1]) * (x - pk[0]) / (xr[0] - pk[0]))

    def roof(p):
        z = p[2] / ZW - zr(p[0] / TW)
        return np.maximum(sd_box_(p, (xl[0], y0 - 0.12, 0), (xr[0], y1 + 0.06, pk[1] + 3)), np.maximum(-z - 1.7, z) * ZW * 0.75)

    def under(p):
        return np.maximum(sd_box_(p, (0.12, y0, 0), (0.94, y1, pk[1])), (p[2] / ZW - zr(p[0] / TW) + 1.2) * ZW * 0.75)

    def wall(ctx):
        x, z = ctx.x, ctx.z
        s = np.abs(ctx.n[:, 2]) < 0.5
        out = np.where((z > F + m(1.3))[:, None], planks(K, 0.018)(ctx), flat(W, 5)(ctx))
        out = windows((0.20, 0.27, 0.42, 0.52), 0.036, m(1.5), m(2.9), (92, 62, 50), ys=(0.50, 0.62))(ctx, out)
        up = side_of(ctx) & (x > 0.20) & (x < 0.54) & (z > F + m(0.2)) & (z < F + m(1.2)) & (np.mod(x, 0.115) < 0.075)
        out = paint(out, up, PANE)
        room = side_of(ctx) & (x > 0.60) & (z > m(0.9))                                   # the waiting room, all glass between timber posts
        u = np.mod(x - 0.60, 0.056)
        out = paint(out, room, (156, 172, 176))
        out = paint(out, room & ((u < 0.014) | (np.abs(z - m(2.9)) < 0.7)), (110, 66, 50))
        out = paint(out, room & (np.abs(z - m(2.9)) < 0.35), W)
        low = s & (z < m(1.1))
        return np.where(low[:, None], rubble(ST, (112, 88, 64))(ctx, flat(ST, 16)(ctx)), out)
    S = [rot.solid(under, mat=wall), rot.solid(roof, mat=season_snow(sheet_metal(R, 0.030), snow, 0.5))]
    for y in (y0 - 0.127, y1 + 0.060):                                                   # dark boards along the roof's edge
        S.append(rot.solid(lambda p, y=y: np.maximum(sd_box_(p, (xl[0], y, 0), (xr[0], y + 0.007, pk[1] + 3)), np.maximum(zr(p[0] / TW) - 2.3 - p[2] / ZW, p[2] / ZW - zr(p[0] / TW) - 0.2) * ZW * 0.75), K))
    b0, b1, c0 = 0.05, 0.60, y0 - 0.10
    S += [rot.solid(box(b0, b1, c0, y0 + 0.01, F - m(0.1), F + m(0.25)), (214, 210, 200), snow=True), rot.solid(box(b0, 0.13, c0, y1 - 0.04, F - m(0.1), F + m(0.25)), (214, 210, 200), snow=True)]

    def rails(p):                                                                          # planks laid level, posts between them
        z = p[2] / ZW - F
        slat = np.maximum(np.abs(np.mod(z, m(0.36)) - m(0.18)) - m(0.12), np.maximum(-z, z - m(1.45))) * ZW
        front = sd_box_(p, (b0, c0 - 0.004, F), (b1, c0 + 0.006, F + m(1.5)))
        end = sd_box_(p, (b0 - 0.004, c0, F), (b0 + 0.006, y1 - 0.04, F + m(1.5)))
        return np.maximum(np.minimum(front, end), slat)
    S += [rot.solid(rails, (96, 60, 46))] + [rot.solid(box(x - 0.005, x + 0.005, c0 - 0.006, c0 + 0.004, F - m(0.2), F + m(1.6)), K) for x in np.linspace(b0 + 0.004, b1, 6)]
    return S + [track_board(rot, 0.42, 0.58, c0 - 0.006, F - m(0.55), F + m(0.55)), rot.solid(box(0.69, 0.72, y0 - 0.03, y0 - 0.02, m(2.9), m(3.7)), (52, 130, 200))] + apron(rot, 0.5, 0.5, (170, 164, 150), (182, 174, 160))


# ----------------------------------------------------------------- Libčice
LB_W, LB_S, LB_R, LB_G = (246, 226, 166), (212, 184, 128), (178, 82, 60), (38, 80, 62)


def mansard(rot, snow, a, b, y0, y1, H, h, top, windows_=(), ends=(), inset=0.052, over=0.026):
    """a steep red tiled mansard with a thick dark green edge below and above it, half-round dormers in dark green, a low tiled tent on top"""
    R = tiles(LB_R, dark=0.86)

    def low(p):
        t = np.clip((p[2] / ZW - H) / h, 0, 1)
        s = over - (over + inset) * t ** 0.85
        return np.maximum(np.maximum(np.maximum((a - s) * TW - p[0], p[0] - (b + s) * TW), np.maximum((y0 - s) * TW - p[1], p[1] - (y1 + s) * TW)) * 0.75, np.maximum(H - p[2] / ZW, p[2] / ZW - H - h) * ZW)
    i = inset - 0.012
    S = [gutter(rot, a - over - 0.006, b + over + 0.006, y0 - over - 0.006, y1 + over + 0.006, H - m(0.35), m(0.55), LB_G), rot.solid(low, mat=season_snow(R, snow, 0.15)), gutter(rot, a + i, b - i, y0 + i, y1 - i, H + h - 0.4, m(0.35), LB_G),
         rot.solid(hip_prism(a + i + 0.004, b - i - 0.004, y0 + i + 0.004, y1 - i - 0.004, H + h + m(0.2), H + h + top, max(0.0, (b - a) - (y1 - y0) + 0.02)), mat=season_snow(R, snow, 0.5))]

    def eye(c, y, axis):                                                                  # a half-round dormer
        def f(p):
            u, v = (p[0], p[1]) if axis == "x" else (p[1], p[0])
            r = np.hypot((u - c * TW) / 1.45, np.maximum(p[2] - (H + m(0.7)) * ZW, 0))
            return np.maximum(r - 3.0, np.maximum(np.abs(v - y * TW) - 0.030 * TW, (H + m(0.7)) * ZW - p[2]))

        def mat(ctx):
            u = ctx.x if axis == "x" else ctx.y
            r = np.hypot((u - c) * TW / 1.45, (ctx.z - H - m(0.7)) * ZW)
            f_ = side_of(ctx, axis)
            return paint(np.tile(np.array(LB_G, float), (ctx.z.size, 1)), f_ & (r < 1.9) & (np.abs((u - c) * TW) > 0.4), (92, 104, 108))
        return rot.solid(f, mat=mat)
    for c in windows_:
        S += [eye(c, y, "x") for y in (y0 + 0.012, y1 - 0.012)]
    for x, c in ends:
        S.append(eye(c, x, "y"))
    return S


def _lb_walls(a, b, y0, y1):
    def f(ctx, out):
        low = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z < m(1.1)) & (np.linalg.norm(out - np.array(LB_W, float), axis=1) < 24)
        out = np.where(low[:, None], rubble(LB_S, (182, 152, 98))(ctx, flat(LB_S, 8)(ctx)), out)
        return strips(a, b, y0, y1, (252, 238, 192), 0.012)(ctx, out)
    return f


LB_KW = dict(trim=(118, 78, 56), shape=None, **KW)


def _lb_veranda(rot, a, b, n):
    y0 = 0.38
    S = track_roof(rot, a, b, y0, m(4.1), depth=0.18, sheet=(92, 104, 98), post=LB_G, n=n, drop=0.4) + [rot.solid(box(a, b, y0 - 0.186, y0 - 0.174, m(3.4), m(4.0)), LB_G)]
    return S + [rot.solid(lambda p: np.maximum(sd_box_(p, (a, y0 - 0.175, 0), (b, y0 - 0.169, m(1.2))), np.minimum(np.abs(p[2] / ZW - m(1.1)) - 0.3, (np.abs(np.mod(p[0] / TW, 0.030) - 0.015) - 0.003) * TW)), (48, 110, 84))]


def libcice_big(rot, snow):
    """Libčice nad Vltavou, the larger block and the one-storey end: light cream walls on a foot of yellow stone, steep red tiled mansards with a thick dark green edge and half-round dormers, red-brown chimneys, along the track a flat canopy on dark green posts with a green railing (photos Libčice nad Vltavou, nádraží (3), November
    2023; nádražní budova, z ulice K Nádraží; nádražní budova, 2009)"""
    y0, y1, H, H1 = 0.38, 0.78, m(7.4), m(4.4)
    a, b, e = 0.06, 0.60, 0.95
    S = block(rot, snow, a, b, y0, y1, H, LB_W, None, floors=TWO, n=3, w=0.048, nside=3, extra=_lb_walls(a, b, y0, y1), doors=((0.33, 0.060, m(3.0)),), door=(92, 62, 48), **LB_KW) + mansard(rot, snow, a, b, y0, y1, H, m(2.6), m(1.4), (0.33,), ((a + 0.012, 0.58), (b - 0.012, 0.58)))
    S += block(rot, snow, b, e, y0 + 0.02, y1 + 0.02, H1, LB_W, None, floors=((m(1.3), m(3.1)),), n=3, w=0.040, nside=0, extra=_lb_walls(b, e, y0 + 0.02, y1 + 0.02), **LB_KW) + mansard(rot, snow, b, e, y0 + 0.02, y1 + 0.02, H1, m(2.0), m(0.7), (0.775,), ((e - 0.012, 0.60),), inset=0.040)
    S += block(rot, snow, 0.0, a, y0 + 0.03, y1 - 0.05, H - m(0.4), LB_W, None, floors=TWO, n=1, w=0.03, nside=0, extra=_lb_walls(-1, 2, 0, 1), **LB_KW) + [rot.solid(gable_roof(-0.02, a + 0.05, y0 + 0.01, y1 - 0.03, H - m(0.5), H + m(1.8), 1.5, "x"), mat=season_snow(tiles(LB_R, dark=0.86), snow, 0.5))]
    return S + _lb_veranda(rot, 0.0, 0.92, 5) + [chimney(rot, x, 0.60, H + m(3.0), H + m(5.4), (190, 104, 84)) for x in (0.24, 0.42)] + [board(rot, 0.66, 0.90, y1 + 0.052, H1 + m(0.9), H1 + m(1.9)), track_board(rot, 0.40, 0.62, 0.19, m(3.9), m(5.0))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def libcice_small(rot, snow):
    """Libčice nad Vltavou, the smaller block with the same mansard and the lower part between, on its street side the small round stair turret with a green pointed cap (the same photographs)"""
    y0, y1, H = 0.38, 0.76, m(7.2)
    a, b = 0.08, 0.50
    S = block(rot, snow, a, b, y0, y1, H, LB_W, None, floors=TWO, n=3, w=0.040, nside=3, extra=_lb_walls(a, b, y0, y1), **LB_KW) + mansard(rot, snow, a, b, y0, y1, H, m(2.4), m(1.2), (0.29,), ((a + 0.012, 0.57), (b - 0.012, 0.57)))
    S += block(rot, snow, b, 1.0, y0 + 0.03, y1 - 0.03, H - m(0.4), LB_W, None, floors=TWO, xs=(0.58, 0.88), w=0.040, nside=0, extra=_lb_walls(-1, 2, 0, 1), **LB_KW) + [rot.solid(gable_roof(b - 0.05, 1.02, y0 + 0.01, y1 - 0.01, H - m(0.5), H + m(1.8), 1.5, "x"), mat=season_snow(tiles(LB_R, dark=0.86), snow, 0.5)), rot.solid(box(b, 1.0, y0 + 0.004, y1 - 0.004, H - m(0.75), H - m(0.4)), LB_G)]
    tx, ty = 0.72, y1 - 0.015

    def drum(ctx):
        out = _lb_walls(-9, 9, -9, 9)(ctx, flat(LB_W, 4)(ctx))
        w = (np.abs(ctx.x - tx) < 0.016) & (ctx.n[:, 1] > 0.3)
        return paint(out, w & (((ctx.z > m(3.4)) & (ctx.z < m(4.9))) | ((ctx.z > m(6.2)) & (ctx.z < m(7.6)))), PANE)
    from stations_pak import prism
    S += [prism(rot, tx, ty, 0.066, 0, m(8.4), mat=drum, sides=16), cone(rot, tx, ty, 0.088, m(8.4), m(9.6), (72, 128, 104), 16), cone(rot, tx, ty, 0.044, m(8.8), m(11.0), (72, 128, 104), 16)]
    return S + _lb_veranda(rot, 0.06, 1.0, 5) + [chimney(rot, x, 0.57, H + m(z), H + m(z + 2.2), (190, 104, 84)) for x, z in ((0.22, 2.6), (0.60, 1.2), (0.90, 1.2))] + apron(rot, 0.5, 0.5, STREET, TRACK)


def strancice_end_bridge(rot, snow):
    """Strančice, the end of the house where the footbridge starts: beside the wall the lift tower all of glass, from it the white lattice bridge goes out over the first track (rail2.strancice_bridge goes on), towards the street the covered stairs come down, beside them the low annexe (photos Strančice, nádraží (2); nádraží, nadchod;
    nádražní budova, z lávky; the tower stands at the house for the owner's map: "footbridge cannot be just between stations")"""
    import core
    import rail2 as B
    from msk_bridge import px
    rot = Clip(rot)
    a, y0, y1, H = 0.62, 0.38, 0.76, m(7.8)
    S = block(rot, snow, a, 1.5, y0, y1, H, SN_W, None, floors=TWO, xs=(0.71, 0.90), w=0.042, nside=3, extra=_sn(a, 3, y0, y1, H), **SN_KW)
    S += [rot.solid(hip_prism(a - 0.046, 2.0, y0 - 0.046, y1 + 0.046, H, H + m(2.2), 0.94), mat=season_snow(SN_R, snow, 0.5))]
    S += block(rot, snow, 0.04, 0.32, 0.44, 0.74, m(3.8), SN_W, None, floors=((m(1.1), m(2.6)),), n=2, w=0.040, nside=2, extra=toothed(0.04, 0.32, 0.44, 0.74, SN_T, 0.022), **SN_KW) + end_gables(rot, snow, 0.04, 0.32, 0.44, 0.74, m(3.8), m(2.4), SN_W, SN_R, 0.030)
    x0, x1, c0, c1, top = 0.37, 0.63, 0.20, 0.46, px(B.SB_DECK + 19.0)

    def pane(ctx):
        z = ctx.z * core.STRETCH[1]
        u = np.where(side_of(ctx), ctx.x - x0, ctx.y - c0)
        out = np.tile(np.array(B.ST_G, float), (z.size, 1)) + 14 * (np.mod(np.floor(z / 6.0), 2) - 0.5)[:, None]
        return paint(out, (np.mod(z, 6.0) < 1.0) | (np.mod(u + 0.004, 0.065) < 0.010), (104, 134, 134))
    S += [rot.solid(box(x0, x1, c0, c1, 0, top), mat=pane), rot.solid(box(x0 - 0.010, x1 + 0.010, c0 - 0.010, c1 + 0.010, top, top + 0.9), B.ST_W, snow=True)]
    B.footbridge(0.0, c0, lambda fn, col, mat, glass: S.append(rot.solid(fn, col, mat=mat, glass=glass, snow=mat is not None)))
    foot, deck = 0.96, px(B.SB_DECK)                                                # the stairs to the street

    def line(p):
        return deck * np.clip((foot - p[1] / TW) / (foot - c1), 0, 1)

    def stairs(lo, hi, w, inner=0.0):
        def f(p):
            z, u = p[2] / ZW - line(p), np.abs(p[0] - 0.475 * TW)
            return np.maximum(np.maximum(np.maximum(c1 * TW - p[1], p[1] - foot * TW), np.maximum(u - w * TW, inner * TW - u)), np.maximum(np.maximum(lo - z, z - hi) * 0.6, -p[2]))
        return f

    def glazed(ctx):
        out = np.tile(np.array(B.ST_G, float), (ctx.z.size, 1))
        return paint(out, np.mod(ctx.y, 0.050) < 0.009, B.ST_W)
    w = 0.088
    S += [rot.solid(stairs(-1.6, 0.4, w), (168, 168, 164), snow=True), rot.solid(stairs(0.4, 1.2, w, w - 0.010), B.ST_W), rot.solid(stairs(1.2, m(2.3), w, w - 0.008), mat=glazed), rot.solid(stairs(m(2.3), m(2.3) + 0.9, w + 0.012), (150, 164, 164), snow=True)]
    S += [rot.solid(box(x - 0.007, x + 0.007, 0.70, 0.714, 0, deck * (foot - 0.70) / (foot - c1) - 1.0), B.ST_W) for x in (0.40, 0.55)]
    return S + [chimney(rot, 0.80, 0.57, H + m(1.6), H + m(3.2), (140, 134, 132)), chimney(rot, 0.18, 0.60, m(5.4), m(7.0), (140, 134, 132), 0.012)] + apron(rot, 0.5, 0.5, STREET, TRACK)


MODELS = {"stc_strancice_end_bridge": strancice_end_bridge, "stc_roztoky_big": roztoky_big, "stc_roztoky_small": roztoky_small, "stc_roztoky_hall": roztoky_hall, "stc_vsetaty_big": vsetaty_big, "stc_vsetaty_small": vsetaty_small, "stc_revnice_gable": revnice_gable, "stc_revnice_end": revnice_end,
          "stc_caslav_left": caslav_left, "stc_caslav_right": flipped(caslav_left), "stc_strancice_house": strancice_house, "stc_strancice_end": strancice_end,
          "stc_velim_dome": velim_dome, "stc_velim_middle": velim_middle, "stc_velim_end": velim_end, "stc_boleslav_cabin": boleslav_cabin, "stc_boleslav_middle": boleslav_middle, "stc_boleslav_end": boleslav_end,
          "stc_dobrichovice_left": dobrichovice_side, "stc_dobrichovice_middle": dobrichovice_middle, "stc_dobrichovice_right": flipped(dobrichovice_side), "stc_luzna_left": flipped(luzna_end(False)), "stc_luzna_middle": luzna_middle, "stc_luzna_right": luzna_end(True),
          "stc_krivoklat": krivoklat, "stc_libcice_big": libcice_big, "stc_libcice_small": libcice_small}

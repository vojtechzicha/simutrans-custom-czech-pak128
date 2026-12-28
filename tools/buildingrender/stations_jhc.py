"""Station houses of the Jihočeský kraj on stationkit.py: Veselí nad Lužnicí, Jindřichův Hradec, Tábor, Písek with Putim and Volary's wing (group StationsJHC), the houses of Záhoří, Kardašova Řečice and Božejovice as skins of stations_vys.red_attic, and
the two shapes that serve many stations (group Stations): the ochre house with brick trim and the high house with the broad gable. After the list of the Jihočeský timetable session (stations_rail.md, nos. 3, 8-10, 12, 13, 32; 28 December 2026) and the
photographs named per model; the albums of atlasdrah.net and vlakemjednoduse.cz were looked at only."""
from __future__ import annotations

import numpy as np

from core import TW, ZW
from stationkit import apron, block, board, chimney, paint, seen, track_roof
from stations import box, gutter
from stations_kvk import arches
from stations_olk import flat_roof
from stations_pak import track_board
from stations_regular import clipped_roof
from stations_ulk2 import pediment, strips
from stations_vys import _Turned, _timbered, brick_rows, red_attic
from village import flat, m, sheet_metal, tiles

STREET, TRACK, PANE = (176, 170, 160), (172, 166, 156), (84, 92, 100)


class Clip:
    """a rot that cuts every solid at the sides of its tile, for houses whose pieces go on in the next one"""

    def __init__(self, rot):
        self.rot = rot

    def solid(self, f, *a, **k):
        return self.rot.solid(lambda p: np.maximum(f(p), np.maximum(-p[0], p[0] - TW)), *a, **k)


# ----------------------------------------------------------------- the long brick houses of the Transversal railway
def long_brick(kind, wall, quoin, attic, roof, canopy, sheet, gable=False, doors=(98, 40, 40), storey2=True):
    """two storeys of red brick with pale corner blocks and window frames, above them a light attic with dark half-timber under a wide roof with clipped gable ends, along the tracks a veranda; kind: left, middle or right piece; gable: the broad
    cross gable to the street"""
    lo, hi = {"left": (0.12, 1.8), "middle": (-0.8, 1.8), "right": (-0.8, 0.88)}[kind]

    def model(rot, snow):
        c = Clip(rot)
        y0, y1, H, K = 0.36, 0.70, m(8.0), m(6.7)
        xs = [x for x in np.arange(1 / 14, 1, 1 / 7) if lo + 0.05 < x < hi - 0.05]

        def dress(xa, xb, ends=True):
            def f(ctx, out):
                near = np.abs(out - np.array(wall, float)).max(1) < 14
                out = np.where(near[:, None], brick_rows(wall)(ctx, out), out)
                v = np.abs(ctx.n[:, 2]) < 0.5
                fr = np.abs(ctx.n[:, 1]) > 0.7
                s = np.where(fr, np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)) if ends else 9)
                out = paint(out, v & (s < 0.026) & (np.mod(ctx.z, m(0.8)) < m(0.6)) & (ctx.z > m(0.7)), quoin)
                return np.where((v & (ctx.z > K))[:, None], attic(K)(ctx), out)
            return f
        kw = dict(trim=quoin, glass=PANE, floors=((m(1.1), m(2.9)), (m(4.5), m(6.1))), w=0.042, socle=(164, 158, 150), socle_z=m(0.8), shape=None, frame=0.009, bands=((m(3.6), m(3.9), quoin),))
        S = block(c, snow, lo, hi, y0, y1, H, wall, roof, xs=xs, nside=2, extra=dress(lo, hi), **kw)

        def end_wall(ctx):
            out = attic(K)(ctx)
            on = np.abs(ctx.n[:, 0]) > 0.7
            for w, col in ((0.044, (244, 240, 226)), (0.036, PANE)):
                out = paint(out, on & (np.abs(ctx.y - 0.53) < w) & (np.abs(ctx.z - H - m(0.8)) < m(0.65) - (0 if col != PANE else 0.7)), col)
            return out
        S += clipped_roof(_Turned(c), snow, y0, y1, lo, hi, H, m(3.0), end_wall, roof, over=0.034, at=0.58, depth=0.10, t=1.4)
        if gable:
            g0, g1, G = 0.27, 0.73, m(8.0)                                    # its ridge ends under that of the long roof

            def front(ctx):
                out = attic(K)(ctx)
                on = np.abs(ctx.n[:, 1]) > 0.7
                for w, col in ((0.046, (244, 240, 226)), (0.038, PANE)):
                    out = paint(out, on & (np.abs(ctx.x - 0.5) < w) & (np.abs(ctx.z - G - m(0.8)) < m(0.65) - (0 if col != PANE else 0.7)), col)
                return out
            S += block(c, snow, g0, g1, 0.56, y1 + 0.050, G, wall, roof, xs=(0.355, 0.50, 0.645), nside=0, doors=((0.50, 0.050, m(2.7)),), door=doors, extra=dress(g0, g1, False), back=False, **kw)
            S += clipped_roof(rot, snow, g0, g1, 0.56, y1 + 0.050, G, m(2.6), front, roof, over=0.032, at=0.60, depth=0.09, t=1.4)
        S += [chimney(rot, x, 0.55, m(9.6), m(12.2), (206, 178, 150)) for x in ((0.34, 0.82) if kind == "left" else (0.18, 0.66) if kind == "right" else (0.14, 0.86))]
        S += track_roof(rot, max(lo - 0.02, 0.0), min(hi + 0.02, 1.0), y0, m(4.2), depth=0.155, sheet=sheet, post=canopy, n=6, drop=0.8)
        return S + [track_board(rot, 0.40, 0.60, y0 - 0.158, m(2.9), m(3.7))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    model.__doc__ = long_brick.__doc__
    return model


VESELI = dict(wall=(156, 62, 60), quoin=(240, 226, 192), attic=_timbered((240, 226, 190), (124, 44, 44)), roof=sheet_metal((96, 108, 122)), canopy=(120, 40, 40), sheet=(206, 88, 62), doors=(196, 44, 44))
HRADEC = dict(wall=(184, 66, 54), quoin=(238, 214, 150), attic=_timbered((234, 206, 136), (110, 56, 44)), roof=sheet_metal((132, 98, 82)), canopy=(92, 88, 86), sheet=(134, 122, 114))


def veseli_annex(rot, snow):
    """Veselí nad Lužnicí, the low annex at the end of the veranda: pink-red and cream under the same orange-red roof (photo Železniční stanice Veselí nad Lužnicí (září roku 2026))"""
    def f(ctx, out):
        n = np.abs(out - np.array((238, 224, 200), float)).max(1) < 10
        return np.where((n & (np.mod(ctx.x + 0.10, 0.46) < 0.22))[:, None], brick_rows((190, 84, 84))(ctx, flat((190, 84, 84), 7)(ctx)), out)
    S = block(rot, snow, 0.0, 0.92, 0.32, 0.64, m(4.0), (238, 224, 200), sheet_metal((190, 82, 60)), trim=(170, 60, 58), glass=PANE, floors=((m(1.2), m(2.8)),), n=6, w=0.050, shape="x", rise=m(1.5), over=0.022, nside=2, frame=0.012, socle=(164, 158, 150), socle_z=m(0.7), extra=f, noise=5)
    return S + apron(rot, 0.5, 0.5, STREET, TRACK)


def hradec_wing(rot, snow):
    """Jindřichův Hradec, the low red wing at an end, with yellow corner blocks under a flat pitched roof (photo Jindřichův Hradec 20260701 091037)"""
    wall, q = HRADEC["wall"], HRADEC["quoin"]

    def f(ctx, out):
        near = np.abs(out - np.array(wall, float)).max(1) < 14
        out = np.where(near[:, None], brick_rows(wall)(ctx, out), out)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x), np.abs(ctx.x - 0.62)), np.minimum(np.abs(ctx.y - 0.38), np.abs(ctx.y - 0.68)))
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.026) & (np.mod(ctx.z, m(0.8)) < m(0.6)), q)
    return block(rot, snow, 0.0, 0.62, 0.38, 0.68, m(4.0), wall, sheet_metal((120, 112, 108)), trim=q, glass=PANE, floors=((m(1.2), m(2.8)),), n=4, w=0.044, shape="x", rise=m(1.5), over=0.020, nside=2, frame=0.009, socle=(164, 158, 150), socle_z=m(0.7), extra=f) + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- Tábor
T_OCH, T_PALE, T_STONE, T_SLATE = (240, 204, 122), (238, 222, 184), (220, 206, 176), tiles((92, 92, 96), dark=0.86)


def _tabor_veranda(rot):
    return track_roof(rot, 0.0, 1.0, 0.36, m(4.3), depth=0.155, sheet=(128, 74, 60), post=(76, 56, 48), n=6, drop=0.8)


def tabor_house(rot, snow):
    """Tábor, one of the two matching houses of the Emperor Franz Joseph Railway: ochre-yellow, paler upstairs, corner blocks of stone, arched windows with pale frames, a dark slate-grey roof with light chimneys and in the middle a broad low gable, a
    veranda on dark brown iron columns along the tracks (vlakemjednoduse.cz, July 2020 and August 2025)"""
    a, b, y0, y1, H = 0.03, 0.97, 0.36, 0.71, m(8.4)
    xs = [0.10, 0.20, 0.30, 0.42, 0.50, 0.58, 0.70, 0.80, 0.90]

    def f(ctx, out):
        near = np.abs(out - np.array(T_OCH, float)).max(1) < 10
        out = np.where((near & (ctx.z > m(4.4)))[:, None], flat(T_PALE, 4)(ctx), out)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
        out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (s < 0.024) & (np.mod(ctx.z, m(0.8)) < m(0.6)), T_STONE)
        for z in (m(4.4), m(8.1)):
            out = paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (np.abs(ctx.z - z) < 0.5), (250, 242, 218))
        for fc in ("S", "N"):
            for z0, sp in ((m(0.8), m(2.5)), (m(5.0), m(6.6))):
                out = arches(ctx, out, xs, 0.042, z0, sp, (90, 82, 78), (250, 242, 218), face=fc)
        return out
    S = block(rot, snow, a, b, y0, y1, H, T_OCH, T_SLATE, trim=(250, 242, 218), glass=(90, 82, 78), floors=((m(1.0), m(2.8)), (m(5.0), m(6.8))), xs=[], nside=2, shape="x", rise=m(2.5), over=0.026, frame=0.008, socle=(196, 184, 160), socle_z=m(0.7), noise=4, extra=f)
    S += block(rot, snow, 0.36, 0.64, y0 - 0.004, y1 + 0.022, H + m(0.5), T_OCH, T_SLATE, trim=(250, 242, 218), glass=(90, 82, 78), floors=(), xs=[], nside=0, shape="y", rise=m(2.2), over=0.030, noise=4, extra=lambda ctx, out: f(ctx, out), gable=lambda ctx, out: paint(paint(out, (np.abs(ctx.x - 0.5) < 0.040) & (np.abs(ctx.z - H - m(1.0)) < m(0.65)), (250, 242, 218)), (np.abs(ctx.x - 0.5) < 0.032) & (np.abs(ctx.z - H - m(1.0)) < m(0.5)), (90, 82, 78)))
    S += [chimney(rot, x, 0.56, m(9.8), m(12.0), (222, 206, 172)) for x in (0.13, 0.27, 0.73, 0.87)]
    return S + _tabor_veranda(rot) + apron(rot, 0.5, 0.5, STREET, (184, 176, 162))


def tabor_hall(rot, snow):
    """Tábor, the low hall between the two houses: yellow under a dark red sloping roof, glass doors under a small flat canopy, the navy board"""
    def f(ctx, out):
        d = seen(ctx, "S") & (np.abs(ctx.x - 0.5) < 0.16) & (ctx.z < m(2.9))
        return paint(paint(out, d, (76, 92, 102)), d & (np.mod(ctx.x - 0.34, 0.080) < 0.007), (226, 228, 224))
    S = block(rot, snow, 0.0, 1.0, 0.36, 0.71, m(4.7), (244, 206, 112), sheet_metal((140, 58, 50)), trim=(250, 242, 218), glass=(90, 82, 78), floors=((m(1.1), m(2.9)),), xs=[0.10, 0.21, 0.79, 0.90], w=0.052, nside=0, shape="x", rise=m(1.9), over=0.0, frame=0.008, socle=(196, 184, 160), socle_z=m(0.6), noise=4, extra=f)
    S += [rot.solid(box(0.31, 0.69, 0.71, 0.80, m(3.1), m(3.5)), (206, 204, 198), snow=True), board(rot, 0.40, 0.60, 0.792, m(3.5), m(4.5)), track_board(rot, 0.41, 0.59, 0.202, m(2.9), m(3.8))]
    return S + _tabor_veranda(rot) + apron(rot, 0.5, 0.5, STREET, (184, 176, 162))


# ----------------------------------------------------------------- Písek, Putim
P_CREAM, P_RED, P_ROOF = (246, 236, 208), (180, 62, 60), tiles((130, 60, 52), dark=0.86)


def _grid(xa, xb, y0, y1, cols):
    """broad brick-red strips: the corners, single uprights, a band between the floors, the high foot"""
    def f(ctx, out):
        near = np.abs(out - np.array(P_CREAM, float)).max(1) < 10
        v = near & (np.abs(ctx.n[:, 2]) < 0.5)
        fr = np.abs(ctx.n[:, 1]) > 0.7
        on = (ctx.z < m(1.0)) | (np.abs(ctx.z - m(4.0)) < 1.1)
        for x in cols:
            on |= fr & (np.abs(ctx.x - x) < 0.016)
        on |= fr & (np.minimum(np.abs(ctx.x - xa), np.abs(ctx.x - xb)) < 0.028)
        on |= ~fr & ((np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)) < 0.028) | (np.abs(np.abs(ctx.y - (y0 + y1) / 2) - 0.060) < 0.012))
        return np.where((v & on)[:, None], flat(P_RED, 5)(ctx), out)
    return f


def pisek(kind):
    lo, hi, g = (0.06, 1.94, 1.0) if kind == "left" else (-0.94, 0.94, 0.0)

    def model(rot, snow):
        """Písek (repaired until 2023), one half of the long two-storey house: cream walls divided by broad brick-red strips, a dark red-brown roof, small dark windows, at the joint of the two halves the low gable with its round window, a brown veranda
        on dark iron columns (photos Písek, hlavní nádraží po rekonstrukci; VB v žst Písek po rekonstrukci 2023 nástupiště)"""
        c = Clip(rot)
        y0, y1, H = 0.37, 0.70, m(7.9)
        xs = [x for x in np.arange(lo + 0.10, hi - 0.05, 0.12)]
        cols = [lo + 0.40, lo + 0.70, hi - 0.70, hi - 0.40]
        kw = dict(trim=(250, 246, 232), glass=(96, 52, 50), floors=((m(1.3), m(2.9)), (m(4.9), m(6.5))), w=0.042, frame=0.006, noise=4)
        S = block(c, snow, lo, hi, y0, y1, H, P_CREAM, P_ROOF, xs=xs, nside=2, shape=None, extra=_grid(lo, hi, y0, y1, cols), **kw)
        from stations_regular import end_gables
        S += end_gables(c, snow, lo, hi, y0, y1, H, m(2.6), P_CREAM, P_ROOF, 0.030, lambda ctx, out: paint(paint(out, (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(np.abs(ctx.y - 0.535) - 0.060) < 0.012), P_RED), (np.abs(ctx.n[:, 0]) > 0.7) & (np.hypot((ctx.y - 0.535) * TW, (ctx.z - H - m(1.0)) * ZW) < 2.3), (96, 52, 50)))
        gx = [g - 0.12, g, g + 0.12]
        S += block(c, snow, g - 0.20, g + 0.20, y0 - 0.006, y1 + 0.020, H + m(0.3), P_CREAM, P_ROOF, xs=gx, nside=0, shape="y", rise=m(2.0), over=0.026, extra=_grid(g - 0.20, g + 0.20, y0, y1, ()), gable=lambda ctx, out: paint(paint(out, np.hypot((ctx.x - g) * TW, (ctx.z - H - m(1.3)) * ZW) < 3.0, P_RED), np.hypot((ctx.x - g) * TW, (ctx.z - H - m(1.3)) * ZW) < 2.1, (96, 52, 50)), **kw)
        S += [chimney(rot, x, 0.55, m(9.4), m(11.4), (210, 200, 184)) for x in ((0.30, 0.68) if kind == "left" else (0.32, 0.70))]
        if kind == "left":
            S += [track_board(rot, 0.40, 0.60, y0 - 0.158, m(2.9), m(3.7))]
        a, b = (lo, 1.0) if kind == "left" else (0.0, hi)
        return S + track_roof(rot, a, b, y0, m(4.1), depth=0.155, sheet=(120, 82, 70), post=(62, 54, 54), n=6, drop=0.8) + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def putim(rot, snow):
    """Putim: the same red and cream scheme on a small house, a broad gable with a round window, beside it a low wing with an open waiting place under a red roof (atlasdrah.net 11872, 10, June 2025)"""
    a, b, y0, y1, H = 0.08, 0.60, 0.34, 0.70, m(7.6)
    red = tiles((196, 78, 60), dark=0.86)
    kw = dict(trim=(250, 246, 232), glass=(92, 70, 64), floors=((m(1.3), m(2.9)), (m(4.8), m(6.3))), w=0.044, frame=0.006, noise=4)
    S = block(rot, snow, a, b, y0, y1, H, P_CREAM, red, n=4, nside=2, shape="x", rise=m(2.2), over=0.026, extra=_grid(a, b, y0, y1, ()), **kw)
    S += block(rot, snow, 0.20, 0.48, y0 - 0.030, y1 + 0.030, H + m(0.2), P_CREAM, red, n=2, nside=0, shape="y", rise=m(2.2), over=0.028, extra=_grid(0.20, 0.48, y0, y1, ()), gable=lambda ctx, out: paint(out, np.hypot((ctx.x - 0.34) * TW, (ctx.z - H - m(1.2)) * ZW) < 2.5, (92, 70, 64)), **kw)
    S += block(rot, snow, b, 0.96, 0.38, 0.66, m(3.4), P_CREAM, red, trim=(250, 246, 232), glass=(92, 70, 64), floors=((m(1.1), m(2.6)),), n=2, w=0.050, nside=1, shape="x", rise=m(1.7), over=0.024, frame=0.006, noise=4, extra=lambda ctx, out: paint(out, seen(ctx, "N") & (ctx.x < 0.80) & (ctx.z < m(2.8)), (74, 60, 54)))
    return S + [track_board(rot, 0.25, 0.43, y0 - 0.032, m(3.2), m(4.0)), chimney(rot, 0.14, 0.54, m(9.0), m(10.8), (196, 110, 84))] + apron(rot, 0.5, 0.5, STREET, TRACK)


# ----------------------------------------------------------------- two shapes for many stations
def brick_trim(wall, gable=False, brick=(134, 58, 48), roof=(84, 80, 80), porch=None):
    def model(rot, snow):
        """The house of the Rakovník - Protivín railway (1875): two storeys, a low dark roof with brick chimneys, ochre plaster and everything else in dark red brick: corners, two strips on the front, the band between the floors, the arches over the
        windows and the toothed cornice; a small glazed signal porch at one end (photo Nádraží Mirovice 2020 01; atlasdrah.net 11878, 16)"""
        a, b, y0, y1, H = 0.10, 0.80, 0.35, 0.68, m(8.0)
        xs = [0.165, 0.255, 0.405, 0.495, 0.645, 0.735]

        def f(ctx, out):
            near = np.abs(out - np.array(wall, float)).max(1) < 16
            v = near & (np.abs(ctx.n[:, 2]) < 0.5)
            fr = np.abs(ctx.n[:, 1]) > 0.7
            s = np.where(fr, np.minimum(np.abs(ctx.x - a), np.abs(ctx.x - b)), np.minimum(np.abs(ctx.y - y0), np.abs(ctx.y - y1)))
            on = (s < 0.024) | (fr & ((np.abs(ctx.x - 0.330) < 0.014) | (np.abs(ctx.x - 0.570) < 0.014))) | (np.abs(ctx.z - m(3.9)) < 0.9) | (ctx.z < m(1.0)) | (ctx.z > H - m(0.6))
            on |= (ctx.z > H - m(1.0)) & (np.mod(ctx.x + ctx.y, 0.022) < 0.011)
            for z in (m(3.05), m(6.75)):
                for x in xs:
                    on |= fr & (np.abs(ctx.x - x) < 0.034) & (np.abs(ctx.z - z) < 0.8)
            return np.where((v & on)[:, None], brick_rows(brick)(ctx, flat(brick, 7)(ctx)), out)
        kw = dict(trim=(248, 246, 238), glass=PANE, floors=((m(1.2), m(2.8)), (m(4.9), m(6.5))), w=0.046, frame=0.006, noise=9, extra=f)
        R = sheet_metal(roof)
        S = block(rot, snow, a, b, y0, y1, H, wall, R, xs=xs, nside=2, shape="x", rise=m(1.9), over=0.034, **kw)
        if gable:
            S += block(rot, snow, 0.330, 0.570, y0 - 0.010, y1 + 0.012, H + m(0.3), wall, R, xs=(0.405, 0.495), nside=0, shape="y", rise=m(1.9), over=0.026, gable=lambda ctx, out: paint(out, np.hypot((ctx.x - 0.45) * TW, (ctx.z - H - m(1.1)) * ZW) < 2.6, brick), **kw)
        S += [chimney(rot, x, 0.53, H + m(1.0), H + m(3.0), (156, 78, 62)) for x in (0.20, 0.37, 0.55, 0.70)]
        S += block(rot, snow, b, 0.95, 0.27, 0.56, m(3.3), porch or wall, R, trim=(248, 246, 238), glass=PANE, floors=((m(1.3), m(2.8)),), n=2, w=0.052, nside=3, shape="x", rise=m(0.9), over=0.020, frame=0.006, noise=8)
        return S + [track_board(rot, 0.355, 0.545, y0 - 0.004, m(3.4), m(4.3))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def high_gable(wall, strip, roof, veranda, post, low=None, clip=False, storeys=3, annex=None, glazed=None):
    def model(rot, snow):
        """The high house of the Šumava lines: narrow and tall, three storeys, white corner strips and frames, a broad gable in the middle with three small windows and a small round one on top, red-brown tiles, along the ground floor a long flat veranda
        on thin posts (photo Volary železniční stanice (srpen 2024); atlasdrah.net 12034, 12044, 11745; clip: the clipped gable of Milevsko)"""
        a, b, y0, y1 = 0.16, 0.84, 0.38, 0.72
        H = m(8.0) if storeys == 3 else m(7.0)
        fl = ((m(1.1), m(2.8)), (m(4.6), m(6.1)))
        kw = dict(trim=(250, 250, 244), glass=PANE, frame=0.007, noise=4, socle=(172, 164, 152), socle_z=m(0.7))
        S = block(rot, snow, a, b, y0, y1, H, wall, roof, floors=fl, xs=(0.215, 0.785), w=0.040, nside=2, shape="x", rise=m(2.7), over=0.032, extra=strips(a, b, y0, y1, strip, 0.018, ((m(3.8), 0.4),)), **kw)
        g0, g1, G = 0.27, 0.73, H + m(1.3 if storeys == 3 else 0.5)

        def top(ctx, out):
            for x in (0.41, 0.50, 0.59) if storeys == 3 else (0.44, 0.56):
                for w, col in ((0.026, (250, 250, 244)), (0.019, PANE)):
                    out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - x) < w) & (np.abs(ctx.z - G - m(0.35)) < (m(0.75) if col != PANE else m(0.6))), col)
            return paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.hypot((ctx.x - 0.5) * TW, (ctx.z - G - m(2.0)) * ZW) < 1.9), PANE)
        kg = dict(kw, floors=fl, xs=(0.37, 0.50, 0.63), w=0.040, nside=0, extra=strips(g0, g1, y0, y1, strip, 0.016, ((m(3.8), 0.4),)))
        if clip:
            S += block(rot, snow, g0, g1, y0 - 0.030, y1 + 0.030, G, wall, None, shape=None, **kg) + clipped_roof(rot, snow, g0, g1, y0 - 0.030, y1 + 0.030, G, m(3.1), lambda ctx: top(ctx, flat(wall, 4)(ctx)), roof, over=0.034, at=0.60, depth=0.09, t=1.5)
        else:
            S += block(rot, snow, g0, g1, y0 - 0.030, y1 + 0.030, G, wall, roof, shape="y", rise=m(3.1), over=0.036, gable=top, **kg)
        S += [chimney(rot, x, 0.55, H + m(1.6), H + m(3.8), (178, 104, 82)) for x in (0.21, 0.79)]
        if annex:
            S += block(rot, snow, 0.0, a, 0.30, 0.66, m(3.5), annex, None, trim=(250, 250, 244), glass=PANE, floors=((m(1.2), m(2.7)),), n=1, w=0.090, nside=2, shape=None, frame=0.007, noise=4) + [rot.solid(box(-0.0, a + 0.01, 0.28, 0.68, m(3.5), m(3.9)), (128, 96, 82), snow=True)]
        S += track_roof(rot, 0.04 if not annex else a, 0.96, y0 - 0.030, m(4.0), depth=0.150, sheet=veranda, post=post, n=6, drop=0.6)
        if glazed:
            for x in (0.05, 0.95):
                S.append(rot.solid(box(x - 0.006, x + 0.006, 0.205, 0.35, m(0.2), m(3.4)), mat=lambda ctx: np.where(((np.mod(ctx.y, 0.036) < 0.008) | (np.mod(ctx.z, m(1.1)) < 0.5))[:, None], np.array(glazed, float), np.array((150, 164, 168), float))))
        return S + [track_board(rot, 0.41, 0.59, 0.196, m(3.5), m(4.4))] + apron(rot, 0.5, 0.5, STREET, TRACK)
    return model


def volary_wing(rot, snow):
    """Volary, the lower two-storey wing on the left: wide windows, one tall chimney, the veranda goes on (photo Volary železniční stanice (srpen 2024))"""
    wall = (248, 232, 190)
    S = block(rot, snow, 0.04, 1.0, 0.39, 0.71, m(6.6), wall, sheet_metal((158, 66, 58)), trim=(250, 250, 244), glass=PANE, floors=((m(1.1), m(2.8)), (m(4.5), m(5.8))), n=4, w=0.080, nside=2, shape="x", rise=m(2.0), over=0.020, frame=0.007, socle=(172, 164, 152), socle_z=m(0.7), noise=4)
    return S + [chimney(rot, 0.90, 0.55, m(7.0), m(11.0), (178, 104, 82))] + track_roof(rot, 0.04, 1.0, 0.35, m(4.0), depth=0.150, sheet=(150, 66, 58), post=(70, 62, 60), n=6, drop=0.6) + apron(rot, 0.5, 0.5, STREET, TRACK)


REDTILE = tiles((168, 74, 60), dark=0.86)
MODELS = {
    "jhc_veseli_left": long_brick("left", **VESELI), "jhc_veseli_middle": long_brick("middle", gable=True, **VESELI), "jhc_veseli_right": long_brick("right", **VESELI), "jhc_veseli_annex": veseli_annex,
    "jhc_hradec_left": long_brick("left", **HRADEC), "jhc_hradec_right": long_brick("right", gable=True, **HRADEC), "jhc_hradec_wing": hradec_wing, "jhc_tabor_house": tabor_house, "jhc_tabor_hall": tabor_hall,
    "jhc_pisek_left": pisek("left"), "jhc_pisek_right": pisek("right"), "jhc_putim": putim, "jhc_volary_wing": volary_wing,
    "jhc_zahori": red_attic((172, 66, 54), (246, 208, 96), _timbered((246, 206, 92), (164, 60, 48)), sheet_metal((128, 136, 142)), brick=True), "jhc_recice": red_attic((206, 82, 48), (232, 184, 110), _timbered((214, 130, 66), (120, 56, 40)), sheet_metal((142, 70, 56)), brick=True, canopy=(100, 62, 52), sheet=(136, 76, 62)),
    "jhc_bozejovice": red_attic((146, 78, 60), (222, 186, 122), _timbered((222, 196, 140), (92, 58, 48)), sheet_metal((112, 118, 124)), brick=True, canopy=(74, 72, 72), sheet=(112, 118, 124)),
    "jhc_trim_ochre": brick_trim((226, 172, 84)), "jhc_trim_ochre_gable": brick_trim((206, 156, 84), gable=True), "jhc_trim_cream": brick_trim((244, 232, 202), brick=(172, 66, 56), roof=(120, 66, 58)),
    "jhc_high_cream": high_gable((248, 232, 190), (250, 250, 244), REDTILE, (150, 66, 58), (70, 62, 60)), "jhc_high_timber": high_gable((244, 224, 176), (250, 250, 244), REDTILE, (134, 72, 60), (88, 58, 46), glazed=(92, 60, 46)),
    "jhc_high_ochre": high_gable((234, 184, 98), (250, 240, 214), REDTILE, (128, 58, 50), (52, 84, 68)), "jhc_high_lemon": high_gable((250, 222, 92), (190, 92, 66), tiles((190, 92, 62), dark=0.86), (126, 78, 62), (110, 60, 50), annex=(250, 222, 92)),
    "jhc_high_white": high_gable((248, 248, 244), (236, 236, 230), tiles((222, 112, 62), dark=0.86), (110, 72, 56), (232, 196, 84), glazed=(96, 62, 48)), "jhc_high_pale": high_gable((252, 240, 182), (252, 252, 246), sheet_metal((92, 98, 106)), (108, 104, 102), (96, 88, 84), clip=True, storeys=2, annex=(250, 238, 170)),
}

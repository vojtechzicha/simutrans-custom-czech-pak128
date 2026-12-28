"""Footbridges over the tracks (group Footbridges, bridge.yaml): the red covered one of Pardubice hl.n., the open grey steel one of Skalice nad Svitavou and the closed one
of Ostrava-Vítkovice.

In the game a footbridge is a road bridge nobody needs to drive on: any number of tiles long, over tracks and platforms, its deck 32 px above the ground, just over the station roofs. Frame of
core.py: a along the bridge, c across it, z screen px from the ground (STRETCH is not used: the heights here are the drawn ones). The deck is modelled at DECK above the ground; the span's
picture is moved down by that much, because the game draws a span's tile at its own height, and so is the picture of an end on a slope. A pillar stands on every tile's a = 0 edge: that is the middle of an island platform or the gap between
two tracks. The end tile holds the stairs, and at Pardubice the lift.

Photographs: Pardubice hlavní nádraží, lávka v březnu 2024; Pardubice hlavní nádraží, uvnitř lávky; Pardubice, zastávka Vápenka s lávkou; Skalice n. Sv. 2017 (1); Skalice nad Svitavou (train
station)5; Skalice nad Svitavou, nádraží.
"""
from __future__ import annotations

import numpy as np

from core import Solid, TW, ZW, sd_box, sd_cyl_z
from metro import noisy

DECK, W = 32.0, 0.105                       # height of the walkway, half its width


def box(lo, hi, col=None, mat=None, glass=0.0, snow=False):
    return Solid(lambda p: sd_box(p, lo, hi), col or (200, 200, 200), "back", glass, mat, snow)


class Dir:
    """the tile's a axis as it is, or turned round: x = 1 is always the side where the bridge goes on"""

    def __init__(self, flip):
        self.flip = flip

    def a(self, x0, x1):
        return (1 - x1, 1 - x0) if self.flip else (x0, x1)

    def x(self, p):
        return 1 - p[0] / TW if self.flip else p[0] / TW

    def ctx(self, ctx):
        return 1 - ctx.a if self.flip else ctx.a


def on_slope(solids, d, h):
    """An end on a hillside: the ground climbs from 0 at the side where the bridge goes on to the walkway at the far edge, so the last piece of the bridge runs level into it. What lies under
    the ground is cut away; no stairs, no lift, no support."""
    def cut(f):
        return lambda p: np.maximum(f(p), (h * (1 - d.x(p)) - p[2] / ZW) * ZW * 0.7)
    for s in solids:
        s.fn = cut(s.fn)
    return solids


# ----------------------------------------------------------------- Pardubice
RED, REDD, CONC, ROOFP = (206, 34, 42), (150, 26, 34), (206, 204, 198), (206, 210, 212)


def _tube(d, x0, x1, z0, wall=5.0, rise=13.0):
    """the covered way: red side beams, red round arches every eighth of a tile, a light grey roof strip along the crown and wire mesh between"""
    def shell(p, t):
        s, z = np.abs(p[1] / TW - 0.5) / W, p[2] / ZW - z0 - wall
        r = np.hypot(s, np.clip(z, 0, None) / rise)
        along = np.maximum(x0 - d.x(p), d.x(p) - x1) * TW
        return np.maximum(np.maximum(along, np.abs(r - 1.0) * W * TW * 0.75 - t), (z0 + wall - 0.5) * ZW - p[2])
    a0, a1 = d.a(x0, x1)
    crown = lambda p: np.maximum(shell(p, 0.45), (np.abs(p[1] / TW - 0.5) - W * 0.62) * TW)      # noqa: E731
    ribs = lambda p: np.maximum(shell(p, 0.85), (np.abs(np.mod(p[0] / TW, 0.125) - 0.0625) - 0.0085) * TW)          # noqa: E731
    S = [box((a0, 0.5 - W, z0 - 2.6), (a1, 0.5 + W, z0), (170, 168, 164), snow=False)]
    for c in (0.5 - W, 0.5 + W - 0.010):
        S.append(box((a0, c, z0 - 3.0), (a1, c + 0.010, z0 + wall), RED))
        S.append(box((a0, c - 0.002, z0 + wall - 0.9), (a1, c + 0.012, z0 + wall), (228, 70, 72)))
    return S + [Solid(crown, ROOFP, "back"), Solid(ribs, RED, "back", snow=False), Solid(lambda p: shell(p, 0.30), (196, 204, 208), "back", 0.72, None, False)]


def _pillar(x, d, col=CONC, r=0.018, spread=0.0):
    a = d.a(x, x)[0]
    a = min(max(a, r + 0.002), 1 - r - 0.002)
    S = [Solid(lambda p, c=c: sd_cyl_z(p, a, c, r, 0, DECK - 2.8), col, "back", snow=False) for c in ((0.5 - spread, 0.5 + spread) if spread else (0.5,))]
    return S + [box((a - 0.024, 0.5 - W + 0.01, DECK - 4.4), (a + 0.024, 0.5 + W - 0.01, DECK - 2.6), col)]


def pardubice(kind, d, h=DECK):
    """Pardubice hl.n. (2023): a red steel footbridge covered with round red arches, wire mesh and a light roof on pale concrete pillars; at the end a red staircase and a concrete lift tower with
    a glass front"""
    if kind == "span":
        return _tube(d, 0.0, 1.0, DECK) + _pillar(0.0, d, spread=0.055)
    if kind == "slope":
        return on_slope(_tube(d, 0.0, 1.0, h), d, h)
    x1 = 0.60                                                      # the stairs rise from x = 0.04 to x1
    S = _tube(d, x1 + 0.02, 1.0, h) + _stairs(d, 0.04, x1, h, RED, (176, 174, 170), solid=RED)
    a0, a1 = d.a(x1 + 0.02, x1 + 0.08)
    S.append(box((a0, 0.5 - W + 0.012, 0), (a1, 0.5 + W - 0.012, h - 2.6), CONC))
    t0, t1 = d.a(0.70, 0.90)

    def tower(ctx):
        out = noisy((222, 222, 218), ctx, 5)
        g = (np.abs(ctx.n[:, 0]) > 0.7) & (np.abs(ctx.c - (0.5 + W + 0.075)) < 0.034) | (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.a - (t0 + t1) / 2) < 0.045)
        out = np.where((g & (ctx.z > 1) & (ctx.z < h + 15))[:, None], np.array((126, 160, 176), float), out)
        return np.where((g & (np.mod(ctx.z, 7.0) < 0.8))[:, None], np.array((190, 196, 198), float), out)
    S += [box((t0, 0.5 + W + 0.002, 0), (t1, 0.5 + W + 0.150, h + 19), mat=tower), box((t0 - 0.006, 0.5 + W - 0.004, h + 19), (t1 + 0.006, 0.5 + W + 0.156, h + 20.5), RED, snow=True)]
    return S


def _stairs(d, x0, x1, h, side_col, step_col, solid=None, wall=5.0):
    """straight stairs along the bridge; solid: closed sides of that colour, otherwise a steel string with a railing"""
    def line(p):
        return h * np.clip((d.x(p) - x0) / (x1 - x0), 0, 1)

    def flight(p):
        z = p[2] / ZW
        lo = np.maximum(x0 - d.x(p), d.x(p) - x1 - 0.02) * TW
        return np.maximum(np.maximum(lo, (np.abs(p[1] / TW - 0.5) - W + 0.010) * TW), np.maximum(z - line(p), line(p) - 2.4 - z) * ZW * 0.65)

    def steps(ctx):
        x = d.ctx(ctx)
        out = noisy(step_col, ctx, 5)
        return np.where((np.mod(x - x0, 0.030) < 0.010)[:, None], out - 46, out)

    def cheek(c):
        def f(p):
            z = p[2] / ZW
            lo = np.maximum(x0 - 0.01 - d.x(p), d.x(p) - x1 - 0.03) * TW
            e = np.maximum(lo, (np.abs(p[1] / TW - c) - 0.0055) * TW)
            if solid is not None:
                return np.maximum(e, np.maximum(z - line(p) - wall, line(p) - 3.0 - z) * ZW * 0.65)
            rail = np.minimum(np.abs(z - line(p) - 6.2) - 0.5, np.minimum(np.abs(z - line(p) + 1.2) - 1.3, np.maximum((np.abs(np.mod(d.x(p), 0.060) - 0.030) - 0.0045) * TW / ZW, np.abs(z - line(p) - 2.6) - 3.4)))
            return np.maximum(e, rail * ZW * 0.65)
        return f
    return [Solid(flight, mat=steps, part="back")] + [Solid(cheek(c), side_col, "back", snow=False) for c in (0.5 - W + 0.004, 0.5 + W - 0.004)]


# ----------------------------------------------------------------- Skalice nad Svitavou
STEEL, STEELD = (164, 170, 176), (120, 126, 132)


def _open_way(d, x0, x1, z0):
    a0, a1 = d.a(x0, x1)

    def deck(ctx):
        out = noisy((150, 146, 140), ctx, 6)
        return np.where((np.mod(ctx.a, 0.05) < 0.004)[:, None], out - 18, out)

    def truss(p):                                             # the girder under the walkway: two booms and diagonals
        x, z = p[0] / TW, p[2] / ZW
        u = np.abs(np.mod(x, 0.125) - 0.0625) / 0.0625
        return np.minimum(np.minimum(np.abs(z - z0 + 0.6) - 0.7, np.abs(z - z0 + 5.6) - 0.6), np.abs(z - z0 + 5.6 - 5.0 * u) * 0.55 - 0.45)

    def rail(p):
        x, z = p[0] / TW, p[2] / ZW
        return np.minimum(np.abs(z - z0 - 6.4) - 0.55, np.minimum(np.abs(z - z0 - 1.2) - 0.35, np.maximum((np.abs(np.mod(x, 0.0312) - 0.0156) - 0.0028) * TW / ZW, np.abs(z - z0 - 3.4) - 3.0)))
    S = [box((a0, 0.5 - W, z0 - 1.2), (a1, 0.5 + W, z0), mat=deck, snow=True)]
    for c in (0.5 - W, 0.5 + W - 0.008):
        S.append(Solid(lambda p, c=c: np.maximum(sd_box(p, (a0, c, z0 - 6.4), (a1, c + 0.008, z0 + 0.4)), truss(p) * ZW * 0.7), STEELD, "back", snow=False))
        S.append(Solid(lambda p, c=c: np.maximum(sd_box(p, (a0, c, z0), (a1, c + 0.006, z0 + 7.2)), rail(p) * ZW * 0.7), STEEL, "back", snow=False))
    return S


def skalice(kind, d, h=DECK):
    """Skalice nad Svitavou: the open footbridge of light grey steel, a lattice girder with railings of upright bars on slim steel supports, straight stairs at its ends"""
    if kind == "span":
        S = _open_way(d, 0.0, 1.0, DECK)
        a = d.a(0.0, 0.0)[0]
        a = 0.012 if a < 0.5 else 0.988
        for c in (0.5 - W + 0.014, 0.5 + W - 0.014):
            S.append(box((a - 0.009, c - 0.009, 0), (a + 0.009, c + 0.009, DECK - 1.2), STEELD))
        return S + [box((a - 0.007, 0.5 - W + 0.014, z), (a + 0.007, 0.5 + W - 0.014, z + 1.0), STEELD) for z in (9.0, 20.0)]
    if kind == "slope":
        return on_slope(_open_way(d, 0.0, 1.0, h), d, h)
    S = _open_way(d, 0.60, 1.0, h) + _stairs(d, 0.04, 0.60, h, STEEL, (150, 146, 140))
    a0, a1 = d.a(0.62, 0.64)
    for c in (0.5 - W + 0.014, 0.5 + W - 0.014):
        S.append(box((a0, c - 0.009, 0), (a1, c + 0.009, h - 1.2), STEELD))
    return S


# ----------------------------------------------------------------- Ostrava-Vítkovice
VBLUE, VDARK, VCREAM, VWHITE, VROOF, VTILE = (56, 124, 176), (40, 62, 92), (232, 224, 200), (222, 224, 220), (104, 110, 118), (226, 172, 48)


def _corridor(d, x0, x1, z0, w, cream=False):
    """the closed way of 1967: a light parapet under a band of windows in blue steel, a flat roof with a blue edge; cream: the stair hall, glazed all over with milky panes in a dark blue grid"""
    a0, a1 = d.a(x0, x1)

    def wall(ctx):
        z = ctx.z - z0
        along = np.where(np.abs(ctx.c - 0.5) > w - 0.004, ctx.a, ctx.c)          # the side or the end (ctx.n is in the real frame)
        if cream:
            grid = (np.mod(along, 0.050) < 0.008) | (np.mod(z, 4.6) < 0.9)
            out = np.where(grid[:, None], np.array(VDARK, float), np.array(VCREAM, float))
        else:
            pane = (z > 5.4) & (z < 11.6)
            out = np.where(pane[:, None], np.array((150, 178, 192), float), noisy(VWHITE, ctx, 5))
            out = np.where((pane & (np.mod(along, 0.0625) < 0.009) | (np.abs(z - 5.2) < 0.5))[:, None], np.array(VBLUE, float), out)
        return np.where(((z < 0.6) | (z > 11.8))[:, None], np.array(VBLUE, float), out)
    return [box((a0, 0.5 - w, z0 - 2.4), (a1, 0.5 + w, z0), (92, 94, 98), snow=False), box((a0, 0.5 - w, z0), (a1, 0.5 + w, z0 + 12.6), mat=wall),
            box((a0, 0.5 - w - 0.010, z0 + 12.6), (a1, 0.5 + w + 0.010, z0 + 14.0), VBLUE, mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy(VROOF, ctx, 6), np.array(VBLUE, float)), snow=True)]


def vitkovice(kind, d, h=DECK):
    """Ostrava-Vítkovice (1967, photos Ostrava-Vítkovice (GM-00-006), (GM-00-076), (GM-00-084), (GM-00-085), (GM-00-087)): the closed footbridge from the hall to the island platform, light
    parapets under windows in blue steel on blue columns; its stairs start in a hall of milky glass and run down between blue railings over a wall of yellow tiles"""
    w = 0.135
    if kind == "span":
        S = _corridor(d, 0.0, 1.0, DECK, w)
        a = 0.020
        for c in (0.5 - w + 0.020, 0.5 + w - 0.020):
            S.append(box((a - 0.012, c - 0.012, 0), (a + 0.012, c + 0.012, DECK - 2.4), VBLUE))
        return S + [box((a - 0.010, 0.5 - w + 0.010, DECK - 5.0), (a + 0.010, 0.5 + w - 0.010, DECK - 2.4), VBLUE)]
    if kind == "slope":
        return on_slope(_corridor(d, 0.0, 1.0, h, w), d, h)
    x0, x1 = 0.04, 0.60

    def line(p):
        return h * np.clip((d.x(p) - x0) / (x1 - x0), 0, 1)

    def tiled(p):                                             # the wall under the stairs
        z = p[2] / ZW
        lo = np.maximum(x0 + 0.02 - d.x(p), d.x(p) - x1 - 0.02) * TW
        return np.maximum(np.maximum(lo, (np.abs(p[1] / TW - 0.5) - W + 0.004) * TW), np.maximum(z - line(p) + 1.6, -z) * ZW * 0.65)

    def tiles(ctx):
        out = noisy(VTILE, ctx, 6)
        return np.where((np.mod(ctx.z, 2.0) < 0.35)[:, None], out - 26, out)
    S = _corridor(d, x1, 1.0, h, w, cream=True) + _stairs(d, x0, x1, h, VBLUE, (170, 172, 174)) + [Solid(tiled, mat=tiles, part="back", snow=False)]
    for x in (x1 + 0.03, 0.97):
        a = d.a(x, x)[0]
        S += [box((a - 0.012, c - 0.012, 0), (a + 0.012, c + 0.012, h - 2.4), VBLUE) for c in (0.5 - w + 0.020, 0.5 + w - 0.020)]
    return S


MODELS = {"pardubice": pardubice, "skalice": skalice, "vitkovice": vitkovice}

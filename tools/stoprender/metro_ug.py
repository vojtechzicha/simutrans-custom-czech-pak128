"""Prague's underground metro stations as cutaway rail stops for tunnel tiles.

The game shows a tunnel tile from above with the earth taken away, so a station
is drawn like a doll's house: no ceiling, the track wall away from the viewer at
full height (that is where Prague's stations carry their colour), the one towards
the viewer cut down to a kerb, and the pylons or columns cut at head height. The
window band of a standing train is never covered: a point at real c and true
height Z hides the ground at c - Z / 64, and nothing in front of a train is taller
than PYLON (12 px, 21.6 px drawn at the 1.8 stretch).

Four cross-sections, one function each, with the station's look as a style (STYLES):

    naves   mined, three naves: middle hall, two rows of pylons, each track in its
            own tube with a curved wall (most of lines A and B)
    hall    cut and cover: one flat-roofed hall over an island platform, with or
            without columns (most of line C)
    vault   mined, one wide vault over an island platform (Kobylisy, Bořislavka, Petřiny)
    side    side platforms, columns between the tracks (Hlavní nádraží, Prosek)

Canonical frame as in metro.py: the tile's platform at small c, the track axis at
c = 0.5. In the first three the platform is an island whose middle is the tile
edge c = 0; in `side` the platform's back wall stands at c = 0.05.

Every station is two 8-layout objects like the native Metro_*_Z3 / _Z4: -L has the
platform on the far side of its track (north or west), -P on the near side. An
island station is -P on the north / west track and -L on the south / east one, a
side-platform station the other way round. A 16-layout stop would copy its side
from the 8-layout stop it replaces and come out wrong on one track.
"""
from __future__ import annotations

import sys

import numpy as np

import metro_ug_styles
from core import TW, ZW, Solid, lightness, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import EDGE, PLAT_H, ends, gables, hexrgb, island_platform, noisy, platform, side, wall_part

PYLON = 12.0          # height the pylons and columns are cut at, model px
WALL = 0.82           # track wall at the foot
CUT = (150, 147, 140)      # concrete where the drawing cuts it
CONCRETE = (132, 129, 122)
STEEL = (206, 210, 214)
DARK = (26, 25, 27)
LINE = {"A": 0x01DD01, "B": 0xFFFF53, "C": 0xFF211D, "-": 0xE3E3FF}     # always-lit specials: the direction signs
TUBE = 0xE3E3FF            # always-lit white: fluorescent tubes


def rgb(c):
    return np.array(hexrgb(c) if isinstance(c, int) else c, float)


def lit(h):
    return tuple(int(v) for v in hexrgb(h))


# ----------------------------------------------------------------- distances
def sd_curve(p, pts, half, a0, a1):
    """A shell of 2 * half world px around the polyline pts [(c, z)] of the
    cross-section, from a0 to a1 along the track."""
    x, y, z = p
    d = np.full(np.shape(y), 1e9)
    for (c0, z0), (c1, z1) in zip(pts, pts[1:]):
        ax, az, bx, bz = c0 * TW, z0 * ZW, c1 * TW, z1 * ZW
        dx, dz = bx - ax, bz - az
        t = np.clip(((y - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz), 0, 1)
        d = np.minimum(d, np.hypot(y - ax - t * dx, z - az - t * dz))
    return np.maximum(d - half, np.maximum(a0 * TW - x, x - a1 * TW))


def sd_end(p, a0, a1, top_fn, c0, c1):
    """An end wall: the slab a0..a1 filled up to top_fn(c) px."""
    x, y, z = p
    c = np.clip(y / TW, c0, c1)
    da = np.maximum(a0 * TW - x, x - a1 * TW)
    dc = np.maximum(c0 * TW - y, y - c1 * TW)
    dz = np.maximum(-2 - z, (z - top_fn(c) * ZW) * 0.45)
    return np.maximum(np.maximum(da, dc), dz)


# ----------------------------------------------------------------- wall claddings
# A cladding is a function (ctx, h) -> rgb; h is the height on the wall in model px.
def bubbles(rows, base, pa=1 / 8, pz=3.3, z0=4.0, dish=False):
    """Line A's anodised aluminium panels, each pressed into a dome (or a dish).
    rows: colours from the bottom up; above them the base (champagne)."""
    cols = [rgb(c) for c in rows]
    base = rgb(base)

    def m(ctx, h):
        k = np.floor((h - z0) / pz)
        out = np.broadcast_to(base, (h.size, 3)).copy()
        for i, c in enumerate(cols):
            out = np.where((k == i)[:, None], c, out)
        x = (np.mod(ctx.a / pa, 1) - 0.5) * 2
        y = (np.mod((h - z0) / pz, 1) - 0.5) * 2
        if dish:
            y = -y
        inside = (x / 0.8) ** 2 + (y / 0.86) ** 2 < 1
        shine = ((x + 0.12) / 0.42) ** 2 + ((y - 0.34) / 0.4) ** 2 < 1
        f = np.where(inside, np.where(shine, 1.3, np.where(y - 0.4 * x < -0.42, 0.62, 1.0)), 0.7)
        out = np.clip(out * f[:, None] + np.where(inside & shine, 34, 0)[:, None], 0, 250)
        return np.where((h > z0)[:, None], out, rgb(0x6E6455))
    return m


def panels(bands, pa=1 / 8, joint=0.82, plinth=0x4A4643):
    """Flat panels in horizontal bands: [(up to height, colour or [colours along
    the wall]), ...], with a joint every pa of a tile."""
    def m(ctx, h):
        out = np.broadcast_to(rgb(plinth), (h.size, 3)).copy()
        lo = 3.5
        cell = np.floor(ctx.a / pa + 1e-6).astype(int)
        for hi, col in bands:
            sel = (h >= lo) & (h < hi)
            if isinstance(col, (list, tuple)) and not np.isscalar(col[0]) or isinstance(col, list):
                pal = np.stack([rgb(c) for c in col])
                c = pal[cell % len(pal)]
            else:
                c = np.broadcast_to(rgb(col), (h.size, 3))
            out = np.where(sel[:, None], c, out)
            lo = hi
        j = np.mod(ctx.a, pa) < 0.012
        return np.where((j & (h > 3.5))[:, None], out * joint, out) + (ctx.n1[:, None] - 0.5) * 5
    return m


def staves(colors, pa=1 / 16, plinth=0x2B2826, top=None, ztop=99):
    """Vertical ceramic staves (Hurdis tiles), colours in the given order."""
    pal = np.stack([rgb(c) for c in colors])

    def m(ctx, h):
        k = np.floor(ctx.a / pa + 1e-6).astype(int)
        out = pal[k % len(pal)]
        x = np.mod(ctx.a / pa, 1)
        out = out * np.where(x < 0.22, 0.78, np.where(x < 0.6, 1.06, 0.98))[:, None]
        out = np.where((h < 3.5)[:, None], rgb(plinth), out)
        if top is not None:
            out = np.where((h > ztop)[:, None], rgb(top), out)
        return out
    return m


def lenses(glass, base, z0=8.0, z1=15.0, pa=1 / 13, pz=2.3, plinth=0x3A2418, shine=0xE8C9A0):
    """Pressed glass: a band of bulging pieces between plain slabs."""
    def m(ctx, h):
        out = noisy(rgb(base), ctx, 5)
        out = np.where((h < 5.5)[:, None], rgb(plinth), out)
        band = (h > z0) & (h < z1)
        x = np.abs(np.mod(ctx.a / pa, 1) - 0.5) * 2
        y = np.mod((h - z0) / pz, 1)
        g = np.where(((y > 0.55) & (x < 0.6))[:, None], rgb(shine), rgb(glass))
        g = np.where((x > 0.82)[:, None], rgb(glass) * 0.6, g)
        return np.where(band[:, None], g, out)
    return m


def marble(light, dark=None, split=9.0, pa=1 / 7, relief=0.0, strip=None):
    """Stone slabs with joints: dark below `split`, light above; relief shades
    every other slab as if it stood out; strip: a band under the ceiling."""
    def m(ctx, h):
        out = np.broadcast_to(rgb(light), (h.size, 3)).copy()
        if dark is not None:
            out = np.where((h < split)[:, None], rgb(dark), out)
        cell = np.floor(ctx.a / pa) + np.floor(h / 5.2)
        out = out * (1 - relief * np.mod(cell, 2))[:, None]
        vein = (ctx.n2 > 0.86)[:, None]
        out = np.where(vein, out * 0.92, out)
        j = (np.mod(ctx.a, pa) < 0.011) | (np.mod(h, 5.2) < 0.4)
        out = np.where(j[:, None], out * 0.84, out)
        if strip is not None:
            out = np.where((h > 15.2)[:, None], rgb(strip), out)
        return np.where((h < 3.2)[:, None], rgb(0x45423F), out)
    return m


def ribs(dark, light, z1, top, band=None, pz=1.55, plinth=0x322824):
    """Bands of pressed glass lying along the wall (Jinonice); band: the name strip."""
    def m(ctx, h):
        y = np.mod(h / pz, 1)
        out = np.where((y > 0.62)[:, None], rgb(light), rgb(dark))
        if band is not None:
            out = np.where(((h > band[0]) & (h < band[1]))[:, None], rgb(band[2]), out)
        out = np.where((h > z1)[:, None], rgb(top), out)
        return np.where((h < 3.5)[:, None], rgb(plinth), out)
    return m


def planks(light, mid, gap, pa=1 / 9, ztop=15.5):
    """Holešovice's ceramic strips, laid slanting."""
    def m(ctx, h):
        t = ctx.a + h * 0.011
        k = np.floor(t / pa)
        x = np.mod(t / pa, 1)
        out = np.where((np.mod(k + np.floor(h / 3.1), 2) == 0)[:, None], rgb(light), rgb(mid))
        out = np.where((x < 0.2)[:, None], rgb(gap), out)
        return np.where(((h < 3.5) | (h > ztop))[:, None], rgb(gap), out)
    return m


def tiles(colors, top, pa=1 / 16, pz=1.7, z0=3.5, z1=12.8, plinth=0x3A332C):
    """Small tiles in mixed colours (Florenc B) under a plain vault."""
    pal = np.stack([rgb(c) for c in colors])

    def m(ctx, h):
        i, j = np.floor(ctx.a / pa + 1e-6).astype(int), np.floor((h - z0) / pz).astype(int)
        out = pal[(i * 7 + j * 5 + (i * j) % 3) % len(pal)]
        out = np.where((h > z1)[:, None], rgb(top), out)
        return np.where((h < z0)[:, None], rgb(plinth), out)
    return m


def windows(low, pane, frame, z0=7.5, z1=15.0, pa=1 / 8):
    """A brick parapet with daylight windows over it (Zličín)."""
    def m(ctx, h):
        out = noisy(rgb(low), ctx, 8)
        x = np.mod(ctx.a / pa, 1)
        win = (h > z0) & (h < z1)
        out = np.where(win[:, None], np.where((x < 0.14)[:, None], rgb(frame), rgb(pane)), out)
        return np.where((h >= z1)[:, None], rgb(frame), out)
    return m


# ----------------------------------------------------------------- shared parts
def indoors(mat, ew=1.0, ns=0.9):
    """Lamplight instead of the pak's sun: a wall keeps its own colour, a shade
    darker on the walls that face east, so the two directions still differ."""
    def m(ctx):
        f = np.where(np.abs(ctx.n[:, 0]) > np.abs(ctx.n[:, 1]), ns, ew)
        return mat(ctx) / lightness(ctx.n)[:, None] * f[:, None]
    return m


def cutaway(tile, wall_pts, clad, S, tube=TUBE, thick=0.9, rim=CUT):
    """The track wall: full where it faces the viewer, a kerb where it would
    stand between the viewer and the train."""
    if tile.near:
        S.append(Solid(lambda p: sd_curve(p, wall_pts, thick, 0, 1),
                       mat=indoors(lambda ctx: clad(ctx, ctx.z)), part="back", snow=False))
        ct, zt = wall_pts[-1]
        S.append(Solid(lambda p: sd_box(p, (0, ct - 0.014, zt - 0.1), (1, ct + 0.02, zt + 0.8)), rim, part="back", snow=False))
        if tube is not None:
            S.append(Solid(lambda p: sd_box(p, (0, ct - 0.026, zt - 0.3), (1, ct - 0.012, zt + 0.3)), part="back", lit=lit(tube)))
    else:
        S.append(Solid(lambda p: sd_box(p, (0, WALL - 0.012, 0), (1, WALL + 0.012, 1.8)), rim, part="front", snow=False))


def power_rail(tile, S, c=0.625):
    """The yellow cover of the third rail, on the wall side of the track."""
    S.append(Solid(lambda p: sd_box(p, (0, c - 0.008, 0), (1, c + 0.008, 1.5)), (222, 176, 34), part=wall_part(tile), snow=False))


def floor(tile, S, color, edge=(222, 220, 212), c0=0.0, stripe=None):
    """The platform slab: paving, a pale edge and the dashed safety line."""
    part = side(tile)
    ce = 0.5 - EDGE
    color = rgb(color)

    def mat(ctx):
        out = noisy(color, ctx, 7)
        if stripe is not None:
            kind, col = stripe
            if kind == "across":            # bands across the platform
                on = np.mod(ctx.a, 1 / 4) < 0.05
            elif kind == "checks":          # small dark squares (Petřiny)
                on = (np.mod(ctx.a, 1 / 8) < 0.05) & (np.mod(ctx.c + 0.03, 1 / 9) < 0.05)
            elif kind == "squares":         # large frames down the middle (Anděl)
                u, w = np.abs(np.mod(ctx.a, 1 / 2) - 0.25), ctx.c
                on = (np.maximum(u * 0.62, w) < 0.115) & ~(np.maximum(u * 0.62, w) < 0.06)
            else:                           # "edge": slabs along the platform edges (Budějovická)
                on = (np.mod(ctx.a, 1 / 2) < 0.2) & (ctx.c > 0.21) & (ctx.c < 0.31)
            out = np.where((on & (ctx.n[:, 2] > 0.7))[:, None], rgb(col), out)
        j = (np.mod(ctx.a, 1 / 16) < 0.007) & (ctx.n[:, 2] > 0.7)
        out = np.where(j[:, None], out - 10, out)
        dash = (ctx.c > ce - 0.055) & (ctx.c < ce - 0.034) & (np.mod(ctx.a, 1 / 12) < 1 / 20)
        out = np.where(dash[:, None], rgb(0xF4F2EA), out)
        out = np.where((ctx.c > ce - 0.016)[:, None], rgb(edge), out)
        return np.where((ctx.n[:, 2] < 0.7)[:, None], rgb(0x6E6A64), out)
    S.append(Solid(lambda p: sd_box(p, (0, c0, -2), (1, ce, PLAT_H)), mat=mat, part=part, snow=False))


def portal(tile, S, top_fn, c0, c1, color, trim=None, hole=(0.5, 8.6, 0.135, 11.5)):
    """The end walls: at the far end (north or west) a wall as high as the
    station's section, with the tunnel mouth; at the near end only its kerb."""
    hc, hz, hr, hh = hole
    if tile.end_a0:
        def mat(ctx):
            out = noisy(color(ctx) if callable(color) else rgb(color), ctx, 6)
            k = np.hypot((ctx.c - hc) / hr, (ctx.z - hz) / hh)
            if trim is not None:
                out = np.where((k < 1.17)[:, None], rgb(trim), out)
            out = np.where((k < 1)[:, None], rgb(DARK), out)
            return np.where((ctx.n[:, 2] > 0.55)[:, None], rgb(CUT), out)
        S.append(Solid(lambda p: sd_end(p, 0.0, 0.035, top_fn, c0, c1), mat=indoors(mat, 0.94, 0.84), part="back", snow=False))
    if tile.end_a1:
        wp = wall_part(tile)
        S.append(Solid(lambda p: sd_box(p, (0.972, 0.5 + 0.15, 0), (1, c1, 1.8)), CUT, part=wp, snow=False))
        S.append(Solid(lambda p: sd_box(p, (0.972, c0, 0), (1, 0.5 - EDGE, PLAT_H + 1.2)), CUT, part=side(tile), snow=False))


def stairs(tile, S, width=0.13, rail=STEEL, color=(120, 118, 116), a1=0.34, top=17.0, c0=0.0, balustrade=(70, 66, 64)):
    """Escalators from the middle of the platform up through the far end wall."""
    if not tile.end_a0:
        return
    part = side(tile)

    def flight(p):
        x, y, z = p
        a = x / TW
        t = np.clip((a1 - a) / (a1 - 0.03), 0, 1)
        zt = PLAT_H + (top - PLAT_H) * np.floor(t * 9) / 9
        d = np.maximum((z - zt * ZW) * 0.5, -z)
        return np.maximum(d, np.maximum(np.maximum(0.03 * TW - x, x - a1 * TW),
                                        np.maximum(c0 * TW - y, y - (c0 + width) * TW)))
    S.append(Solid(flight, color, part=part, snow=False))
    for c in ((c0 + width,) if c0 == 0 else (c0, c0 + width)):
        S.append(Solid(lambda p, c=c: sd_capsule(p, (a1 + 0.02, c, PLAT_H + 2.6), (0.03, c, top + 2.6), 1.5), balustrade, part=part, snow=False))
        S.append(Solid(lambda p, c=c: sd_capsule(p, (a1 + 0.02, c, PLAT_H + 4.0), (0.03, c, top + 4.0), 0.7), rail, part=part, snow=False))


def fittings(tile, S, line, a=0.5, c1=0.08, z=13.0, totem=True, bench=None, bc=0.03):
    """The hanging direction sign in the line's colour, the yellow information
    stand, a bench."""
    part = side(tile)
    if not (tile.end_a0 or tile.end_a1):
        S.append(Solid(lambda p: sd_box(p, (a - 0.012, 0.0, z), (a + 0.012, c1, z + 1.9)), part=part, lit=lit(LINE[line])))
    if totem and not tile.near:
        S.append(Solid(lambda p: sd_box(p, (a + 0.21, 0.0, PLAT_H), (a + 0.25, 0.045, PLAT_H + 7.5)), (236, 172, 40), part=part, snow=False))
    if bench is not None:
        S.append(Solid(lambda p: sd_box(p, (a - 0.31, bc, PLAT_H), (a - 0.17, bc + 0.05, PLAT_H + 2.0)), bench, part=part, snow=False))


def posts(tile, S, n, size, c, color, h=PYLON, round_=False, rail=STEEL, cap=CUT, clad=None, lo=0.0):
    """A row of n pylons or columns a tile, centred at c, cut at h, with the
    steel bumper rail at the foot."""
    part = side(tile)
    da, dc = size
    for k in range(n):
        ac = (k + 0.5) / n
        if tile.end_a0 and ac - da / 2 < lo:
            continue

        def mat(ctx, ac=ac):
            out = clad(ctx, ac) if clad else noisy(rgb(color), ctx, 7)
            if rail is not None:
                r = (ctx.z > PLAT_H + 0.5) & (ctx.z < PLAT_H + 1.5)
                out = np.where(r[:, None], rgb(rail), out)
            return np.where((ctx.n[:, 2] > 0.7)[:, None], rgb(cap), out)
        if round_:
            fn = lambda p, ac=ac: sd_cyl_z(p, ac, c, da / 2, 0, h)
        else:
            fn = lambda p, ac=ac: sd_box(p, (ac - da / 2, c - dc / 2, 0), (ac + da / 2, c + dc / 2, h), r=1.1)
        S.append(Solid(fn, mat=mat, part=part, snow=False))


def arc(c_foot, z_foot, cx, rx, rz, deg, n=9):
    """The track wall's section: upright to z_foot, then an ellipse about (cx, z_foot)."""
    ph = np.radians(np.linspace(0, deg, n))
    return [(c_foot, 0.0)] + [(cx + rx * np.cos(t), z_foot + rz * np.sin(t)) for t in ph]


# ----------------------------------------------------------------- the four sections
def naves(tile, line="A", clad=None, floor_c=(176, 172, 166), stripe=None, pylon=(196, 192, 184), n=3, size=(0.19, 0.115),
          pylon_clad=None, end=(150, 146, 138), trim=None, tube=TUBE, stair=True, bench=None, cap=CUT, rail=STEEL,
          round_=False):
    """Mined, three naves: the middle hall between two rows of pylons, a tube a track."""
    S = []
    wall = arc(WALL, 5.0, WALL - 0.36, 0.36, 20.5, 55)
    cutaway(tile, wall, clad, S, tube)
    floor(tile, S, floor_c, stripe=stripe)
    power_rail(tile, S)
    posts(tile, S, n, size, 0.215, pylon, clad=pylon_clad, cap=cap, rail=rail, round_=round_)

    def top(c):
        tube_ = 5 + 20.5 * np.sqrt(np.clip(1 - ((c - 0.5) / 0.36) ** 2, 0, 1))
        mid = 9 + 13.5 * np.sqrt(np.clip(1 - (c / 0.235) ** 2, 0, 1))
        return np.where(c < 0.215, mid, np.maximum(tube_, 9))
    portal(tile, S, top, 0.0, WALL + 0.012, end, trim)
    if stair:
        stairs(tile, S)
    fittings(tile, S, line, bench=bench)
    return S


def hall(tile, line="C", clad=None, floor_c=(178, 175, 170), stripe=None, columns=None, end=(168, 165, 158), trim=None,
         tube=TUBE, h=18.0, stair=True, bench=None, soffit=None, gallery=None, lamps=False):
    """Cut and cover: upright walls, one hall over the island, perhaps columns."""
    S = []
    wall = [(WALL, 0.0), (WALL, h)]
    if soffit is not None:           # the edge of the ceiling, leaning over the track
        wall_s = [(WALL, h), (WALL - 0.10, h + 3.0)]
        if tile.near:
            S.append(Solid(lambda p: sd_curve(p, wall_s, 0.9, 0, 1), soffit, part="back", snow=False))
    cutaway(tile, wall, clad, S, tube)
    floor(tile, S, floor_c, stripe=stripe)
    power_rail(tile, S)
    if columns:
        posts(tile, S, **columns)
    portal(tile, S, lambda c: np.full_like(c, h), 0.0, WALL + 0.012, end, trim)
    if stair:
        stairs(tile, S, width=0.15, top=15.0)
    if gallery is not None and tile.near:       # a walkway along the far wall, over the track
        S.append(Solid(lambda p: sd_box(p, (0, WALL - 0.13, h - 2.0), (1, WALL, h - 0.6)), gallery, part="back", snow=False))
        S.append(Solid(lambda p: sd_box(p, (0, WALL - 0.135, h - 0.6), (1, WALL - 0.125, h + 2.6)), (180, 200, 206), part="back", glass=0.5, snow=False))
        S.append(Solid(lambda p: sd_box(p, (0, WALL - 0.137, h + 2.4), (1, WALL - 0.123, h + 3.1)), STEEL, part="back", snow=False))
    if lamps:                        # round lamps on posts along the middle of the platform
        for k in range(2):
            ac = 0.25 + 0.5 * k
            if tile.near or (tile.end_a0 and k == 0):
                continue
            S.append(Solid(lambda p, ac=ac: sd_cyl_z(p, ac, 0.012, 0.012, PLAT_H, 13), STEEL, part=side(tile), snow=False))
            S.append(Solid(lambda p, ac=ac: sd_cyl_z(p, ac, 0.012, 0.03, 13, 15.5), part=side(tile), lit=lit(TUBE)))
    fittings(tile, S, line, bench=bench)
    return S


def vault(tile, line="A", clad=None, floor_c=(186, 184, 180), stripe=None, end=(200, 198, 194), trim=None, tube=TUBE,
          ribs=None, stair=True, bench=None, end_clad=None):
    """Mined, one wide vault over both tracks and the island."""
    S = []
    cw = 0.88
    wall = arc(cw, 4.0, 0.0, cw, 27.0, 47, n=12)
    if tile.near:
        S.append(Solid(lambda p: sd_curve(p, wall, 0.9, 0, 1), mat=indoors(lambda ctx: clad(ctx, ctx.z)), part="back", snow=False))
        ct, zt = wall[-1]
        S.append(Solid(lambda p: sd_box(p, (0, ct - 0.014, zt - 0.1), (1, ct + 0.02, zt + 0.8)), CUT, part="back", snow=False))
        if tube is not None:
            S.append(Solid(lambda p: sd_box(p, (0, ct - 0.026, zt - 0.3), (1, ct - 0.012, zt + 0.3)), part="back", lit=lit(tube)))
        if ribs is not None:
            for k in range(4):
                S.append(Solid(lambda p, ar=k / 4: sd_curve(p, wall, 1.7, ar + 0.0, ar + 0.028), ribs, part="back", snow=False))
    else:
        S.append(Solid(lambda p: sd_box(p, (0, cw - 0.012, 0), (1, cw + 0.012, 1.8)), CUT, part="front", snow=False))
    floor(tile, S, floor_c, stripe=stripe)
    power_rail(tile, S)

    def top(c):
        return 4 + 27.0 * np.sqrt(np.clip(1 - (c / cw) ** 2, 0, 1))
    portal(tile, S, top, 0.0, cw + 0.012, end_clad or end, trim)
    if stair:
        stairs(tile, S, width=0.16)
    fittings(tile, S, line, bench=bench)
    return S


def side_platforms(tile, line="C", clad=None, floor_c=(178, 175, 170), stripe=None, columns=None, end=(160, 157, 150),
                   trim=None, tube=TUBE, h=18.0, bench=None):
    """Side platforms: the wall behind the platform, columns between the tracks."""
    S = []
    wc = 0.05
    if not tile.near:
        S.append(Solid(lambda p: sd_box(p, (0, wc - 0.012, 0), (1, wc + 0.012, h)), mat=indoors(lambda ctx: clad(ctx, ctx.z)), part="back", snow=False))
        S.append(Solid(lambda p: sd_box(p, (0, wc - 0.014, h), (1, wc + 0.014, h + 0.8)), CUT, part="back", snow=False))
        if tube is not None:
            S.append(Solid(lambda p: sd_box(p, (0, wc + 0.012, h - 0.5), (1, wc + 0.026, h + 0.1)), part="back", lit=lit(tube)))
    else:
        S.append(Solid(lambda p: sd_box(p, (0, wc - 0.012, 0), (1, wc + 0.012, PLAT_H + 1.2)), CUT, part="front", snow=False))
    floor(tile, S, floor_c, c0=wc, stripe=stripe)
    power_rail(tile, S)
    if columns and not tile.near:            # the row between the tracks, at the tile edge: drawn once, low
        n, w, col = columns["n"], columns["size"], columns["color"]
        for k in range(n):
            ac = (k + 0.5) / n
            S.append(Solid(lambda p, ac=ac: sd_box(p, (ac - w / 2, 1 - w * 0.75, 0), (ac + w / 2, 1.0, columns.get("h", 9.0)), r=0.8),
                           mat=lambda ctx: np.where((ctx.n[:, 2] > 0.7)[:, None], rgb(CUT), noisy(rgb(col), ctx, 6)), part="front", snow=False))
    portal(tile, S, lambda c: np.full_like(c, h), wc - 0.012, 1.0, end, trim)
    part = side(tile)
    S.append(Solid(lambda p: sd_box(p, (0.488, wc + 0.05, 13.0), (0.512, wc + 0.17, 14.9)), part=part, lit=lit(LINE[line])))
    if bench is not None:
        for ac in (0.25, 0.75):
            S.append(Solid(lambda p, ac=ac: sd_box(p, (ac - 0.07, wc + 0.03, PLAT_H), (ac + 0.07, wc + 0.075, PLAT_H + 2.0)), bench, part=part, snow=False))
    return S


side_platforms.sides = True

SECTIONS = {"naves": naves, "hall": hall, "vault": vault, "side": side_platforms}

STYLES = metro_ug_styles.build(sys.modules[__name__])


def underground(tile, style):
    s = dict(STYLES[style])
    solids = SECTIONS[s.pop("section")](tile, **s)
    for x in solids:
        x.ground = True         # casts no shadow: there is no sun down here
    return solids


def island(style):
    return STYLES[style]["section"] != "side"


underground.underground = True       # one season is enough: a tunnel never sees snow


# ----------------------------------------------------------------- on the surface
# Three stations of the network that stand above ground in the owner's game, as roofed
# halls like those of metro.py, but in -L / -P pairs too. Their roofs are glazed where they
# would hide a train (core.rooflights).
def _hall_wall(tile, S, wc, h, mat, part):
    a0, a1 = ends(tile)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.012, 0), (a1, wc + 0.012, h)), mat=mat, part=part))


def hurka(tile):
    """Bělohlavová's Hůrka: a long low hall beside the park, dark tiles below a band of
    small-paned windows, a flat roof with wine-red arched skylights along its middle."""
    S = []
    wp, a0, a1 = wall_part(tile), *ends(tile)
    wc, h = 0.95, 21.0
    S.append(island_platform(tile, color=(150, 146, 142)))

    def wall(ctx):
        out = noisy((124, 96, 82), ctx, 8)
        x, y = np.mod(ctx.a * 8, 1), np.mod(ctx.z / 3.2, 1)
        win = (ctx.z > 8) & (ctx.z < 17.6)
        out = np.where(win[:, None], np.where(((x < 0.16) | (y < 0.2))[:, None], rgb(0x8A3040), rgb(0xA9C0C6)), out)
        return np.where((ctx.z > 19)[:, None], rgb(0xC9C5BC), out)
    _hall_wall(tile, S, wc, h, wall, wp)

    def roof(p):
        d = sd_box(p, (a0, 0.0, h), (a1, wc + 0.02, h + 1.6))
        return np.maximum(d, -sd_box(p, (0.14, -0.1, h - 2), (0.86, 0.15, h + 4)))
    S.append(Solid(roof, (178, 174, 166), part="front"))
    top = lambda c: h + 1.6 + 9.0 * np.sqrt(np.clip(1 - (c / 0.16) ** 2, 0, 1))
    S.append(Solid(lambda p: sd_profile(p, 0.14, 0.86, 0.0, 0.16, top, 0.6), (190, 212, 220), part="front", glass=0.8, snow=False))
    for k in range(7):
        ar = 0.14 + 0.12 * k
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.011, ar + 0.011, 0.0, 0.16, lambda c: top(c) + 0.3, 1.3), (142, 44, 62), part="front", snow=False))
    S.append(Solid(lambda p: sd_box(p, (0.13, 0.145, h + 1.4), (0.87, 0.17, h + 2.8)), (142, 44, 62), part="front"))
    S += gables(tile, 0.0, wc + 0.02, lambda c: np.full_like(c, h), (150, 122, 106))
    return S


def luziny(tile):
    """Kotas's Lužiny: white tiled walls, the pavement of the shopping street for a roof, and
    along its middle a glass barrel vault on red-brown arches; the vault's end is the
    round-headed portal over the stairs."""
    S = []
    wp, a0, a1 = wall_part(tile), *ends(tile)
    wc, h = 0.95, 20.0
    S.append(island_platform(tile, color=(188, 190, 194)))

    def wall(ctx):
        out = noisy((230, 232, 234), ctx, 5)
        j = (np.mod(ctx.a, 1 / 10) < 0.012) | (np.mod(ctx.z, 4.0) < 0.5)
        out = np.where(j[:, None], rgb(0xC2C8CE), out)
        return np.where((ctx.z < 2.5)[:, None], rgb(0x7A7672), out)
    _hall_wall(tile, S, wc, h, wall, wp)
    pave = lambda ctx: np.where(((np.mod(ctx.a, 1 / 6) < 0.01) | (np.mod(ctx.c, 1 / 6) < 0.012))[:, None], rgb(0xA89C8E), noisy((192, 180, 166), ctx, 7))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.2, h), (a1, wc + 0.02, h + 1.6)), mat=pave, part="front"))
    top = lambda c: h + 1.0 + 12.0 * np.sqrt(np.clip(1 - (c / 0.215) ** 2, 0, 1))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, 0.215, top, 0.6), (200, 220, 226), part="front", glass=0.8, snow=False))
    for k in range(9):
        ar = k / 8
        if a0 - 1e-6 <= ar <= a1 + 1e-6:
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.009, ar + 0.009, 0.0, 0.215, lambda c: top(c) + 0.3, 1.2), (168, 62, 40), part="front", snow=False))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.098, 0.112, lambda c: top(c) + 0.3, 1.2), (168, 62, 40), part="front", snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.198, h + 0.5), (a1, 0.225, h + 3.4)), (228, 230, 232), part="front"))
    S += gables(tile, 0.0, 0.215, top, (168, 62, 40))
    S += gables(tile, 0.215, wc + 0.02, lambda c: np.full_like(c, h), (226, 228, 230))
    return S


def vysehrad(tile):
    """Hubička's Vyšehrad, at the head of the Nusle bridge: side platforms behind walls of
    glass from end to end, dark round columns with a red collar, a flat white roof."""
    S = []
    sp, a0, a1 = side(tile), *ends(tile)
    wc, h = 0.06, 19.0
    S.append(platform(tile, wc + 0.01, color=(186, 190, 184)))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.012, 0), (a1, wc + 0.012, PLAT_H + 1.0)), (150, 148, 144), part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.006, PLAT_H + 1.0), (a1, wc + 0.006, h)), (176, 206, 220), part=sp, glass=0.68, snow=False))
    for k in range(9):
        ar = min(max(k / 8, a0 + 0.008), a1 - 0.008)
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.008, wc - 0.012, 0), (ar + 0.008, wc + 0.012, h)), (74, 80, 88), part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.012, 10.6), (a1, wc + 0.012, 11.6)), (200, 44, 40), part=sp))
    for ac in (0.25, 0.75):
        S.append(Solid(lambda p, ac=ac: sd_cyl_z(p, ac, 0.3, 0.018, 0, h),
                       mat=lambda ctx: np.where(((ctx.z > 13) & (ctx.z < 15.5))[:, None], rgb(0xD23A32), rgb(0x3E444C)), part=sp))
    sheets = lambda ctx: np.where(((np.mod(ctx.a, 1 / 8) < 0.012) & (ctx.n[:, 2] > 0.7))[:, None], rgb(0xAFADA6), noisy((214, 212, 204), ctx, 5))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.03, h), (a1, 1.0, h + 1.2)), mat=sheets, part="front"))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.52, h + 1.2), (a1, 0.6, h + 3.0)), (196, 194, 188), part="front"))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.036, h - 0.6), (a1, wc - 0.02, h + 2.6)), (232, 232, 226), part="front"))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.975, h + 1.0), (a1, 1.0, h + 2.2)), (176, 174, 168), part="front"))
    S += gables(tile, wc, 1.0, lambda c: np.full_like(c, h), (176, 206, 220), glass=0.5)
    return S


hurka.island = luziny.island = True
for _m in (hurka, luziny, vysehrad):
    _m.rooflights = {"min_area": 0.03}

MODELS = {"metro_ug": underground, "metro_hurka": hurka, "metro_luziny": luziny, "metro_vysehrad": vysehrad}

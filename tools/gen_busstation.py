#!/usr/bin/env python3
"""Render the sprite sheets for the bus station sets (stand bays, islands, buildings).

Reads ``station-road/<set>/station.yaml`` and writes ``sprites/<sprite>.png``
for every object with a ``generate: {kind: ..., style: ...}`` block. A bus
station is built from 1x1 tiles that join into long roofed islands:

    stands      lane with a stand bay on both kerbs (fork keys layover=2,
                standbay=1; 2 layouts: 0 N-S, 1 E-W). Half an island with half
                the canopy runs along both tile edges.
    standwait   lane with a stand bay on the island kerb and a plain waiting
                bay on the other (layover=2, standbay=2; 4 layouts by stand
                side: 0 east, 1 north, 2 west, 3 south, the BusLayover-OneSide
                order, so layout L-1 is layout L turned clockwise)
    island      station extension: the other half of an island and its canopy,
                lawn behind; 4 layouts, the island on the side of the stop
                (0 north, 1 west, 2 south, 3 east, as tool_station_building_aux
                picks them)
    building    station extension: the station building behind half an island;
                4 layouts as island

The fork's engine parks buses at fixed bay centres (map frame, tile units from
the lane centre line), so the kerbs below are shared with the engine
(simutrans-122.0 convoi_t::get_bay_offset): stand bays at +-0.36, the waiting
bay of a standwait tile at 0.40 (the layover value). Lanes are the native
pak128.cs road: asphalt +-0.335, lane centres +-0.135.

An island is centred on the tile edge: each tile draws the half on its own
side, so two neighbouring tiles (stands | stands, stands | standwait, island |
stands) make one two-faced island with columns down its middle, and a row of
tiles makes one continuous roof. Canopy parts on the near (east or south) edge
go into the front image, so they are drawn over a bus standing in that bay;
everything else is the back image.

Styles: ``icom1`` (Pelhrimov and Humpolec, ICOM transport: terracotta roof
tops on blue steel, grey pavers with a red band, the white ICOM building) and
``general`` (a nondescript Czech bus station: grey sheet roof on grey steel,
concrete slabs, a plain flat-roofed waiting room). ``--roof blue`` renders the
icom1 roof tops blue instead, for comparison (written only with --preview).

The renderer is tools/gen_shops.py's box ray caster (lighting, decals, rotation
of the layouts, special colours). Needs numpy and Pillow.

Heights are drawn ``stretch`` (station.yaml) times taller than the model's
4 px/m, like the pak128.cs station art (about 1.8x the vehicles); plan
positions stay, so the kerbs keep the engine's bays. Raised that much, the
island roof's image falls on the driving lane beside the island, not on the
bus in the stand bay under it (checked in the fork harness, 2026-11-30).

Usage:
    python tools/gen_busstation.py station-road/autobusova-nadrazi [--only SPRITE] [--preview DIR]
                                   [--stretch S --out DIR]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent / "stoprender")]
import gen_shops as gs  # noqa: E402
from gen_shops import Box, Sign, Bitmap, noisy, rgb, with_snow, grid_lines, hash2  # noqa: E402

TILE, KEY = gs.TILE, gs.KEY
L_TOP, L_PX, L_NX, L_PY, L_NY = gs.L_TOP, gs.L_PX, gs.L_NX, gs.L_PY, gs.L_NY

# --- geometry shared with the engine (tile units across the lane, from its centre line) -----------
ROAD = 0.335                # native asphalt half-width
STAND = 0.36                # stand bay centre (engine)
WAIT = 0.40                 # waiting bay centre (engine, the layover value)
BUS_HALF = 0.065            # half the width of a native bus
ISLAND = 0.44               # island kerb on a stand bay side: half an island 0.44..0.50
WAIT_KERB = 0.476           # kerb on a waiting bay side, lawn beyond it

# --- drawing -----------------------------------------------------------------------------------------
KERB_H = 1.5                # island and kerb height, model px (drawn KERB_PX when stretched)
BENCH_H = 1.6
KERB_PX, BENCH_PX = 3.5, 4.5  # as drawn at a stretch: the stock platform edge is about 4 px, benches 5
ROOF_IN = 0.40              # canopy edge over the bay (canopy 0.40..0.60 across the island centre)
ROOF_Z0, ROOF_Z1 = 16.0, 17.5
COLS = (1 / 6, 1 / 2, 5 / 6)  # columns along the tile; spacing 1/3, so rows of tiles keep it
COL_W = 0.011               # half a column (each tile draws its half)
LINE_W = 0.017

ASPHALT = (88, 90, 92)      # pak128.cs city road grey (as tools/gen_layover.py)
CONCRETE = (158, 156, 150)
WHITE = (226, 226, 220)
YELLOW = (232, 196, 40)

STYLES = {
    "icom1": dict(
        roof=(190, 96, 62), roof_rib=(168, 82, 52), trim=(30, 74, 150), steel=(34, 82, 160),
        under=(112, 128, 148), pave=(150, 150, 146), pave_joint=(126, 126, 122), band=(168, 80, 66),
        kerb=(190, 188, 182), box=(30, 74, 150), panel=(232, 232, 228), bench=(124, 86, 58),
        bin=(170, 168, 162)),
    "general": dict(
        roof=(124, 128, 132), roof_rib=(104, 108, 112), trim=(84, 88, 92), steel=(96, 100, 104),
        under=(140, 142, 144), pave=(172, 170, 162), pave_joint=(140, 138, 130), band=None,
        kerb=(196, 194, 188), box=(236, 236, 232), panel=(52, 52, 56), bench=(116, 110, 100),
        bin=(150, 150, 146)),
    # Jihlava, the station of ICOM transport: long roofs of dark blue-grey corrugated sheet on dark blue-grey posts, grey paving, lanes in granite setts (photos Jihlava autobusové nádraží 03 and 05, May 2026)
    "jihlava": dict(
        roof=(92, 104, 124), roof_rib=(70, 80, 100), trim=(56, 66, 86), steel=(58, 70, 92),
        under=(96, 106, 122), pave=(164, 162, 156), pave_joint=(136, 134, 128), band=None,
        kerb=(192, 190, 184), box=(236, 236, 232), panel=(38, 84, 160), bench=(134, 92, 60),
        bin=(168, 166, 160), setts=(124, 122, 120)),
}
BLUE_ROOF = dict(roof=(46, 92, 168), roof_rib=(36, 78, 146))


def mat(fn):
    """Wrap a per-sample colour function into a gen_shops material."""
    def m(ctx):
        return fn(ctx), None
    return m


def plain(color, var=5, snow=True):
    def f(ctx):
        col = noisy(color, ctx.n1, var)
        return with_snow(ctx, col) if snow else col
    return mat(f)


# --- ground ------------------------------------------------------------------------------------------

class LaneGround:
    """Ground of a lane tile in layout-0 local coordinates (lane along y, c = x - 0.5).
    `sides` maps +1 (east) / -1 (west) to 'stand', 'wait' or None."""

    def __init__(self, sides, st):
        self.sides, self.st = sides, st

    def __call__(self, ctx):
        c = ctx.x - 0.5
        a = ctx.y
        ac = np.abs(c)
        col = noisy(ASPHALT, ctx.n1, 10)
        if self.st.get("setts"):                    # granite setts in the lane, their rows across it
            pa = 1 / 48
            row = np.floor(a / pa).astype(int)
            col = noisy(self.st["setts"], ctx.n1, 24)
            j = grid_lines(c + (row % 2) * pa / 2 + 1, pa, 0.0035) | grid_lines(a, pa, 0.0035)
            col[j] = col[j] - 22
        paint = np.zeros(len(c), bool)
        soft = np.zeros(len(c), bool)
        for sgn, kind in self.sides.items():
            side = (c * sgn) > 0
            if kind == "stand":
                # lay-by edge, broken, where the bus's outer side runs
                ln = side & (ac >= STAND - BUS_HALF - LINE_W - 0.012) & (ac < STAND - BUS_HALF - 0.012) \
                    & (np.mod(a, 0.125) < 0.07)
                col[ln] = rgb(WHITE) + (ctx.n1[ln, None] - 0.5) * 6
                paint |= ln
            elif kind == "wait":
                bay = side & (ac >= ROAD - LINE_W) & (ac < WAIT_KERB)
                col[bay] = noisy(CONCRETE, ctx.n1[bay], 7)
                j = bay & (np.mod(a, 0.125) < 0.012)
                col[j] = rgb((130, 128, 122))
                ln = side & (ac >= ROAD - LINE_W) & (ac < ROAD) & (np.mod(a, 0.125) < 0.07)
                col[ln] = rgb(WHITE) + (ctx.n1[ln, None] - 0.5) * 6
                paint |= ln
                lawn = side & (ac >= WAIT_KERB + 0.014)
                col[lawn] = gs.grass_col(gs.Ctx(n1=ctx.n1[lawn], n2=ctx.n2[lawn]))
                soft |= lawn
        if ctx.snow:
            col = snowy(ctx, col, soft, paint)
        return col, None


class LawnGround:
    """Lawn with an optional paved path (x0, x1, y0, y1) in local coordinates."""

    def __init__(self, st, paths=()):
        self.st, self.paths = st, paths

    def __call__(self, ctx):
        col = gs.grass_col(ctx)
        soft = np.ones(len(ctx.x), bool)
        for x0, x1, y0, y1 in self.paths:
            p = (ctx.x >= x0) & (ctx.x < x1) & (ctx.y >= y0) & (ctx.y < y1)
            col[p] = paving(ctx, p, self.st, band=False)
            soft &= ~p
        if ctx.snow:
            col = snowy(ctx, col, soft, np.zeros(len(ctx.x), bool))
        return col, None


def snowy(ctx, col, soft, paint):
    """Grass under full cover; paved areas ploughed into patches between trodden snow."""
    snowc = gs.ground_snow(ctx)
    cell = hash2(np.floor(ctx.x / 0.05).astype(int), np.floor(ctx.y / 0.05).astype(int), 7)
    wet = ~soft & (cell < 0.5) & ~paint
    return np.where(wet[:, None], col * 0.55 + snowc * 0.45,
                    np.where(soft[:, None], snowc, snowc * 0.9 + col * 0.1))


def paving(ctx, sel, st, band=True):
    """Island paving: small grey blocks (icom1, with a red band along the middle)
    or square concrete slabs (general)."""
    x, y = ctx.x[sel], ctx.y[sel]
    n1 = ctx.n1[sel]
    col = noisy(st["pave"], n1, 8)
    if st["band"] is not None:
        pa = 1 / 45                 # periods divide the tile, so rows of tiles join seamlessly
        row = np.floor(x / pa).astype(int)
        j = grid_lines(y + (row % 2) * pa / 2, pa, 0.0035) | grid_lines(x, pa, 0.0035)
        col[j] = rgb(st["pave_joint"])
        if band:
            # red band along the island centre line (the tile edge)
            red = (np.abs(x - 0.5) > 0.5 - 0.022) | (x < 0.022)
            col[red] = noisy(st["band"], n1[red], 8)
    else:
        j = grid_lines(y, 0.05, 0.004) | grid_lines(x, 0.05, 0.004)
        col[j] = rgb(st["pave_joint"])
    return col


# --- island and canopy ----------------------------------------------------------------------------------

def island_mat(st):
    def f(ctx):
        n = len(ctx.x)
        col = np.zeros((n, 3))
        top = ctx.face == L_TOP
        col[top] = paving(ctx, top, st)
        # kerb stone: the island's outer 0.012 on top, and its face
        kerb = top & (np.abs(np.abs(ctx.x - 0.5) - ISLAND) < 0.012)
        col[kerb] = noisy(st["kerb"], ctx.n1[kerb], 5)
        col[~top] = noisy(st["kerb"], ctx.n1[~top], 5) * 0.96
        return with_snow(ctx, col)
    return mat(f)


def roof_mat(st, edge_x):
    """Corrugated roof sheet: ribs across the island, a trim line along the
    canopy's outer edge, fascia on the sides."""
    def f(ctx):
        n = len(ctx.x)
        col = noisy(st["roof"], ctx.n1, 6)
        top = ctx.face == L_TOP
        rib = top & grid_lines(ctx.y, 1 / 32, 0.009)
        col[rib] = noisy(st["roof_rib"], ctx.n1[rib], 4)
        trim = top & (np.abs(ctx.x - edge_x) < 0.012)
        col[trim] = noisy(st["trim"], ctx.n1[trim], 4)
        col[~top] = noisy(st["trim"], ctx.n1[~top], 4)
        out = with_snow(ctx, col)
        return out
    return mat(f)


def half_island(st, side, roof=True, signs=False, props=True):
    """Boxes of half an island on the `side` edge (+1 east, -1 west) of a
    layout-0 tile (lane along y): kerb, paving, half columns, half roof,
    beams, hanging stand-sign boxes and the odd bench and bin."""
    if side > 0:
        ix0, ix1 = 0.5 + ISLAND, 1.0
        rx0, rx1 = 0.5 + ROOF_IN, 1.0
        cx0, cx1 = 1.0 - COL_W, 1.0
        mid = 1.0
    else:
        ix0, ix1 = 0.0, 0.5 - ISLAND
        rx0, rx1 = 0.0, 0.5 - ROOF_IN
        cx0, cx1 = 0.0, COL_W
        mid = 0.0
    out = [Box(ix0, ix1, 0.0, 1.0, 0.0, KERB_H, island_mat(st))]
    if not roof:
        return out
    steel = plain(st["steel"], 4, snow=False)
    for y in COLS:
        out.append(Box(cx0, cx1, y - 0.007, y + 0.007, KERB_H, ROOF_Z0, steel))
        out.append(Box(rx0, rx1, y - 0.004, y + 0.004, ROOF_Z0 - 1.0, ROOF_Z0, steel))
    edge = rx0 if side > 0 else rx1
    out.append(Box(rx0, rx1, 0.0, 1.0, ROOF_Z0, ROOF_Z1, roof_mat(st, edge)))
    if signs:
        # a stand-sign box hung from the beam at mid tile, across the island
        # over the island, clear of a bus in the bay (bus side at STAND + BUS_HALF = 0.425)
        bx0, bx1 = (0.5 + ISLAND + 0.004, 0.5 + 0.484) if side > 0 else (0.5 - 0.484, 0.5 - ISLAND - 0.004)
        out.append(Box(bx0, bx1, 0.497, 0.503, ROOF_Z0 - 4.5, ROOF_Z0 - 1.0, sign_box_mat(st, bx0, bx1)))
    if props:
        px = (mid - 0.03) if side > 0 else (mid + 0.03)
        bench = plain(st["bench"], 6)
        out.append(Box(px - 0.008, px + 0.008, 0.29, 0.38, KERB_H, KERB_H + BENCH_H, bench))
        out.append(Box(px - 0.007, px + 0.007, 0.70, 0.714, KERB_H, KERB_H + 3.0, plain(st["bin"], 5), shape="ellipsoid"))
    return out


def sign_box_mat(st, x0, x1):
    """Stand-sign box: the number field (box colour) on the lane side, the
    line-list panel beyond it. The game draws the real number plate itself."""
    lane_side_low = x0 > 0.5        # east island half: the lane is to the west (low x)

    def f(ctx):
        col = noisy(st["box"], ctx.n1, 3)
        t = (ctx.x - x0) / (x1 - x0)
        if not lane_side_low:
            t = 1 - t
        panel = (ctx.face != L_TOP) & (t > 0.42) & (t < 0.92) & (ctx.z > ROOF_Z0 - 4.0) & (ctx.z < ROOF_Z0 - 1.5)
        col[panel] = noisy(st["panel"], ctx.n1[panel], 3)
        return with_snow(ctx, col)
    return mat(f)


# --- buildings -----------------------------------------------------------------------------------------------

FONT_ICOM = {
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "C": [".###", "#...", "#...", "#...", "#...", "#...", ".###"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
}


def render_wall(color):
    def f(ctx):
        col = noisy(color, ctx.n1, 4)
        col[ctx.z < 1.2] = noisy((120, 120, 118), ctx.n1[ctx.z < 1.2], 4)
        return col
    return f


def windows_on(wall, faces, spans, z0, z1, frame, door=None):
    """Material: a wall colour function with windows [a0, a1) on the given local
    faces between z0 and z1 (lit-at-night glass in a coloured frame), and an
    optional door (face, a0, a1, z1)."""
    def f(ctx):
        col = wall(ctx)
        sp = np.full(len(ctx.x), -1)
        al = gs.along(ctx)
        for face in faces:
            on = ctx.face == face
            for a0, a1 in spans:
                w = on & (al >= a0) & (al < a1) & (ctx.z >= z0) & (ctx.z < z1)
                fr = w & ((al - a0 < 0.008) | (a1 - al < 0.008) | (ctx.z < z0 + 0.7) | (ctx.z >= z1 - 0.7))
                gl = w & ~fr
                col[fr] = rgb(frame)
                col[gl] = rgb(gs.GLASS_DARK)
                sp[gl] = gs.GLASS_DARK
        if door is not None:
            face, a0, a1, dz = door
            d = (ctx.face == face) & (al >= a0) & (al < a1) & (ctx.z < dz)
            fr = d & ((al - a0 < 0.008) | (a1 - al < 0.008) | (ctx.z >= dz - 0.7))
            gl = d & ~fr
            col[fr] = rgb(frame)
            col[gl] = rgb(gs.GLASS)
            sp[gl] = gs.GLASS
        top = ctx.face == L_TOP
        col[top] = noisy((150, 150, 148), ctx.n1[top], 6)
        if ctx.snow:
            col[top] = gs.snow_col(ctx)[top] - 4
        return col, sp
    return f


def gable_roof(x0, x1, y0, y1, z0, z1, wall_fn, tiles=(146, 62, 44), steps=40, eave=0.02):
    """Gabled roof with the ridge along x, as thin steps (each well under a pixel,
    so the treads and risers blend into one slope). Gable ends are wall."""
    yc = (y0 + y1) / 2
    hw = (y1 - y0) / 2 + eave
    out = []

    def f(ctx):
        col = wall_fn(ctx)
        roofp = (ctx.face == L_TOP) | (ctx.face == L_PY) | (ctx.face == L_NY)
        r = noisy(tiles, ctx.n1, 10)
        rows = np.mod(ctx.z, 1.6) < 0.45
        r[rows] *= 0.86
        col[roofp] = r[roofp]
        if ctx.snow:
            col[roofp] = gs.snow_col(ctx)[roofp] - 6
        return col, None

    for k in range(steps):
        za = z0 + (z1 - z0) * k / steps
        zb = z0 + (z1 - z0) * (k + 1) / steps
        w = hw * (1 - (k + 0.5) / steps)
        out.append(Box(x0, x1, yc - w, yc + w, za, zb, f))
    return out


def icom_building(st):
    """ICOM transport's station building (Pelhrimov): white render, a red-brown
    gabled roof with the gable towards the stands, blue window frames, the
    blue ICOM lettering on the gable wall and an 'MHD ->' plaque."""
    x0, x1, y0, y1 = 0.08, 0.80, 0.14, 0.86
    eaves, ridge = 14.0, 31.0
    white = render_wall((236, 236, 232))
    blue = (34, 82, 160)
    body = windows_on(white, (L_PY, L_NY), [(0.16, 0.26), (0.34, 0.44), (0.52, 0.62)], 3.0, 9.0, blue)

    def body_m(ctx):
        col, sp = body(ctx)
        # east (gable) wall: door and two windows below the lettering
        al = gs.along(ctx)
        e = ctx.face == L_PX
        for a0, a1 in ((0.20, 0.32), (0.68, 0.80)):
            w = e & (al >= a0) & (al < a1) & (ctx.z >= 2.5) & (ctx.z < 6.0)
            fr = w & ((al - a0 < 0.008) | (a1 - al < 0.008) | (ctx.z < 3.2) | (ctx.z >= 5.3))
            col[w & ~fr] = rgb(gs.GLASS_DARK)
            sp[w & ~fr] = gs.GLASS_DARK
            col[fr] = rgb(blue)
        d = e & (al >= 0.44) & (al < 0.56) & (ctx.z < 6.0)
        dfr = d & ((al - 0.44 < 0.008) | (0.56 - al < 0.008) | (ctx.z >= 5.3))
        col[d & ~dfr] = rgb(gs.GLASS)
        sp[d & ~dfr] = gs.GLASS
        col[dfr] = rgb(blue)
        return col, sp

    lettering = Bitmap(22, 7)
    lettering.text("ICOM", FONT_ICOM, blue, x=0, y=0, spacing=1)
    plaque = Bitmap(13, 5, fill=blue)
    plaque.text("MHD", gs.FONT5, (240, 240, 236), x=0, y=0, spacing=1)
    walls = Box(x0, x1, y0, y1, 0.0, eaves, body_m, signs={L_PY: [Sign(plaque, x1 - 0.10, 9.5)]})

    def gable_wall(ctx):
        return noisy((236, 236, 232), ctx.n1, 4)

    out = [walls] + gable_roof(x0 - 0.02, x1 + 0.02, y0, y1, eaves, ridge, gable_wall)
    # the lettering sits in the gable triangle, on a plate flush with the gable end
    yc = (y0 + y1) / 2
    out.append(Box(x1 + 0.02, x1 + 0.024, yc - 0.17, yc + 0.17, eaves + 0.5, eaves + 8.5,
                   lambda ctx: (noisy((236, 236, 232), ctx.n1, 4), None),
                   signs={L_PX: [Sign(lettering, yc, eaves + 8.0)]}))
    # chimney
    out.append(Box(x0 + 0.12, x0 + 0.17, 0.42, 0.47, ridge - 8, ridge + 3, plain((150, 70, 52), 8)))
    return out


def plain_building(st):
    """A nondescript flat-roofed waiting room with a ticket window: grey-beige
    render, a dark band of windows, an attic edge."""
    x0, x1, y0, y1 = 0.10, 0.78, 0.16, 0.84
    h = 13.0
    wall = render_wall((214, 208, 194))
    body = windows_on(wall, (L_PX, L_PY, L_NX, L_NY), [(0.14, 0.32), (0.38, 0.56)], 4.0, 10.0, (70, 72, 76),
                      door=(L_PX, 0.62, 0.74, 8.0))
    out = [Box(x0, x1, y0, y1, 0.0, h, body)]
    attic = plain((96, 98, 100), 4)
    t = 0.014
    out += [Box(x0 - 0.01, x1 + 0.01, y0 - 0.01, y0 - 0.01 + t, h, h + 1.5, attic),
            Box(x0 - 0.01, x1 + 0.01, y1 + 0.01 - t, y1 + 0.01, h, h + 1.5, attic),
            Box(x0 - 0.01, x0 - 0.01 + t, y0 - 0.01, y1 + 0.01, h, h + 1.5, attic),
            Box(x1 + 0.01 - t, x1 + 0.01, y0 - 0.01, y1 + 0.01, h, h + 1.5, attic)]
    # entrance canopy over the door
    out.append(Box(x1, x1 + 0.06, 0.58, 0.78, 8.5, 9.3, plain((110, 112, 116), 4)))
    out += gs.hvac(0.30, 0.40, z=h, h=2.5)
    return out


# --- scenes ------------------------------------------------------------------------------------------------

class Obj:
    def __init__(self, layouts, boxes, ground, front_ok=True, rot=0):
        self.layouts = layouts
        self.boxes = boxes
        self.ground = ground
        self.front_ok = front_ok    # vehicles stand on the tile: near canopy goes to the front image
        self.rot = rot              # engine layout L is gen_shops layout (L + rot) % 4 of the local scene


# A station extension's layout is the side its stop is on (tool_station_building_aux:
# 0 north, 1 west, 2 south, 3 east). The local scenes have the island along the east
# edge, which gen_shops layout g turns to east, north, west, south for g = 0..3.
EXT_ROT = 1


def make_object(kind, st):
    if kind == "stands":
        boxes = half_island(st, +1, signs=True) + half_island(st, -1, signs=True)
        return Obj(2, boxes, LaneGround({+1: "stand", -1: "stand"}, st))
    if kind == "standwait":
        boxes = half_island(st, +1, signs=True)
        # kerb on the waiting side
        boxes.append(Box(0.5 - WAIT_KERB - 0.014, 0.5 - WAIT_KERB, 0.0, 1.0, 0.0, KERB_H, plain(st["kerb"], 4)))
        return Obj(4, boxes, LaneGround({+1: "stand", -1: "wait"}, st))
    if kind == "island":
        boxes = half_island(st, +1, signs=False)
        boxes += gs.bush(0.30, 0.25, seed=3) + gs.bush(0.22, 0.72, seed=5)
        return Obj(4, boxes, LawnGround(st, paths=[(0.86, 0.94, 0.0, 1.0)]), front_ok=False, rot=EXT_ROT)
    if kind == "building":
        boxes = half_island(st, +1, signs=False, props=False)
        boxes += icom_building(st) if st.get("building") == "icom" else plain_building(st)
        return Obj(4, boxes, LawnGround(st, paths=[(0.80, 0.94, 0.0, 1.0), (0.0, 0.10, 0.0, 1.0)]),
                   front_ok=False, rot=EXT_ROT)
    raise SystemExit(f"unknown kind {kind}")


def is_front(b):
    """A canopy part on the near (east or south) edge of the world tile."""
    return b.z1 > KERB_H + 0.5 and (b.x0 >= 0.5 + ROOF_IN - 1e-6 or b.y0 >= 0.5 + ROOF_IN - 1e-6)


STRETCH = [1.0]             # heights drawn this many times the model's (set by --stretch)


def model_z(m, s):
    """Material wrapper: the material still sees model heights."""
    def f(ctx):
        z = ctx.z
        ctx.z = z / s
        try:
            return m(ctx)
        finally:
            ctx.z = z
    return f


def stretched(boxes):
    """The boxes drawn STRETCH times taller, like the pak128.cs station art
    (about 1.8x the vehicles' 4 px/m)."""
    s = STRETCH[0]
    if s == 1.0:
        return boxes
    return [Box(b.x0, b.x1, b.y0, b.y1, b.z0 * s, b.z1 * s, model_z(b.mat, s),
                {f: [Sign(g.bitmap, g.at, g.top * s) for g in lst] for f, lst in b.signs.items()},
                b.roof, b.shape) for b in boxes]


def render(obj, layout, snow, seed=5):
    """(back, front) 128x128 images of one layout; front None when empty."""
    layout = (layout + obj.rot) % 4
    world, _ = gs.world_boxes(obj.boxes, (1, 1), layout)
    front_k = [k for k, b in enumerate(world) if obj.front_ok and is_front(b)]
    back_boxes = stretched([b for k, b in enumerate(obj.boxes) if k not in front_k])
    front_boxes = stretched([b for k, b in enumerate(obj.boxes) if k in front_k])
    back = layer(back_boxes, obj.ground, layout, snow, seed, ground_on=True)
    front = layer(front_boxes, obj.ground, layout, snow, seed, ground_on=False) if front_boxes else None
    return back, front


def layer(boxes, ground, layout, snow, seed, ground_on=True):
    r = gs.Render(boxes, (1, 1), layout, ground).cast()
    if not ground_on:
        r.idx = np.where(r.idx == -1, -2, r.idx)
    r.shade(snow, seed)
    out, mask, owner, spec = gs.downsample(r)
    out, spec = gs.stamp_decals(r, out, spec)
    img = gs.to_rgb_image(out, mask, spec)
    cell = gs.split_tiles(img, owner, mask, r)[0]
    if not mask.any():
        return None
    return Image.fromarray(cell, "RGB")


# --- sheet, icon -------------------------------------------------------------------------------------------------

SHEET_ROWS = 9


def sheet_cell(kind, season, layout):
    row = (0 if kind == "back" else 2) + season * 4 + layout // 8
    return row, layout % 8


def thumb(img, box=(0, 40, 128, 128), size=(30, 21)):
    arr = np.array(img.convert("RGB"))
    m = ~np.all(arr == np.array(KEY), axis=-1)
    rgba = Image.fromarray(np.dstack([arr, m * 255]).astype(np.uint8), "RGBA").crop(box).resize(size, Image.LANCZOS)
    t = np.array(rgba)
    t[..., 3] = np.where(t[..., 3] > 110, 255, 0)
    return Image.fromarray(t, "RGBA")


def draw_icon(full):
    """32x32 toolbar button: bevelled grey square with the tile in miniature."""
    icon = Image.new("RGB", (32, 32))
    d = ImageDraw.Draw(icon)
    for y in range(32):
        g = int(208 - y * 2.0)
        d.line([(0, y), (31, y)], fill=(g, g, g))
    d.line([(0, 0), (31, 0)], fill=(245, 245, 245))
    d.line([(0, 0), (0, 31)], fill=(245, 245, 245))
    d.line([(0, 31), (31, 31)], fill=(83, 83, 83))
    d.line([(31, 0), (31, 31)], fill=(83, 83, 83))
    t = thumb(full)
    icon.paste(t, (1, 9), t)
    return icon


def composite(back, front):
    img = back.copy()
    if front is not None:
        f = np.array(front)
        m = ~np.all(f == np.array(KEY), axis=-1)
        a = np.array(img)
        a[m] = f[m]
        img = Image.fromarray(a, "RGB")
    return img


def with_sign(back, layout, sign):
    """the short stop sign (tools/stoprender/signs.py) at the head of the stand on the far kerb; on the near kerb the
    roof of the island hides it from the viewer"""
    kind, name = sign
    orient = layout if kind == "stands" else {1: 1, 2: 0}.get(layout)
    if orient is None:
        return back
    import core
    import signs
    a = np.array(back)
    for x, y, _, col in signs.Mark(core.Tile(orient), name, 0.035, z=KERB_PX, short=True, off=0.09, _1=(96, 102, 108)).pixels():
        if 0 <= x < TILE and 0 <= y < TILE:
            a[y, x] = col
    return Image.fromarray(a, "RGB")


def build_sheet(obj, sign=None):
    sheet = Image.new("RGB", (TILE * 8, TILE * SHEET_ROWS), KEY)
    views = {}
    for season in (0, 1):
        for layout in range(obj.layouts):
            back, front = render(obj, layout, snow=season == 1)
            if sign:
                back = with_sign(back, layout, sign)
            views[(season, layout)] = (back, front)
            r, c = sheet_cell("back", season, layout)
            sheet.paste(back, (c * TILE, r * TILE))
            if front is not None:
                r, c = sheet_cell("front", season, layout)
                sheet.paste(front, (c * TILE, r * TILE))
    full = composite(*views[(0, 0)])
    sheet.paste(full, (0, 8 * TILE))
    sheet.paste(draw_icon(full), (TILE, 8 * TILE))
    return sheet, views


def style_for(gen, roof=None):
    st = dict(STYLES[gen["style"]])
    st["building"] = "icom" if gen["style"] == "icom1" else "plain"
    if roof == "blue" and gen["style"] == "icom1":
        st.update(BLUE_ROOF)
    return st


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("station_dir", type=Path)
    ap.add_argument("--only", action="append", help="render only these sprite names")
    ap.add_argument("--preview", type=Path, help="also write every layout of each sprite here")
    ap.add_argument("--roof", choices=["blue"], help="icom1 roof tops in blue (preview only, sprites untouched)")
    ap.add_argument("--stretch", type=float, help="draw heights this many times taller "
                    "instead of the yaml's stretch (try with --out)")
    ap.add_argument("--out", type=Path, help="write the sheets here instead of sprites/")
    args = ap.parse_args()
    spec = yaml.safe_load((args.station_dir / "station.yaml").read_text(encoding="utf-8"))
    s = args.stretch or float(spec.get("stretch", 1.0))
    if s != 1.0:
        global KERB_H, BENCH_H
        STRETCH[0] = s
        KERB_H, BENCH_H = KERB_PX / s, BENCH_PX / s
    out_dir = args.out or args.station_dir / "sprites"
    out_dir.mkdir(exist_ok=True)
    for o in spec["objects"]:
        gen = o.get("generate") or {}
        if "kind" not in gen or (args.only and o["sprite"] not in args.only):
            continue
        obj = make_object(gen["kind"], style_for(gen, args.roof))
        if obj.layouts != o.get("layouts", 16):
            raise SystemExit(f"{o['sprite']}: kind {gen['kind']} has {obj.layouts} layouts, yaml says {o.get('layouts')}")
        name = {"icom1": "vdv", "jihlava": "vdv"}.get(gen["style"], "plain")
        sheet, views = build_sheet(obj, (gen["kind"], name) if gen["kind"] in ("stands", "standwait") else None)
        if not args.roof:
            sheet.save(out_dir / f"{o['sprite']}.png", optimize=True)
            print(f"wrote {out_dir / (o['sprite'] + '.png')}")
        if args.preview:
            args.preview.mkdir(parents=True, exist_ok=True)
            strip = Image.new("RGB", (TILE * obj.layouts, TILE * 2), KEY)
            for (season, layout), (b, f) in views.items():
                strip.paste(composite(b, f), (layout * TILE, season * TILE))
            name = o["sprite"] + ("-blue" if args.roof else "")
            strip.save(args.preview / f"{name}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Village hall models (obecní úřad) on the signed-distance renderer of
tools/stoprender/core.py.

A model is written in its own frame on one tile, front facing south:
    x   east, 0..1 tile
    y   south, 0..1 tile (the front, towards the road, is at large y)
    z   height in model px (core.PXM = 4 px per metre; core.STRETCH makes it taller)

Layout L turns the model a quarter anticlockwise per step, so the front faces
south (0), east (1), north (2) and west (3), as the engine expects of a
building facing the road (fork villages, building_desc_t::village_hall) and as
gebaeude_t::rotate90 turns layout L into L - 1. The core renders in the real
tile frame with a = u (east) and c = v (south) (core.Tile(1)), so its shadow
wrap along a never moves a caster across the sun's path. Every solid and
material here is wrapped by `Rot`, which maps real coordinates and normals into
the model frame; a rotation keeps distances, so the fields stay exact.

Materials get a `MCtx`: model x, y, z, the model-frame normal and noise. Snow
on pitched roofs is painted by the roof materials themselves (core only snows
surfaces whose normal is nearly vertical).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "stoprender"))
import core  # noqa: E402
from core import Solid, TW, ZW, sd_box, sd_cyl_z, inter, sub  # noqa: E402

# Native pak128.cs village palette (building.ObytnyDum, kaplicka, Hasici_1)
ROOF_RED = (181, 18, 22)
WALL_YELLOW = (214, 173, 20)
TRIM = (214, 226, 214)
GLASS = (48, 52, 200)
GLASS_DARK = (20, 20, 110)
SOCLE = (122, 128, 120)
SNOW = (244, 246, 252)


# ----------------------------------------------------------------- rotation
R = {0: ((1, 0), (0, 1)), 1: ((0, -1), (1, 0)), 2: ((-1, 0), (0, -1)), 3: ((0, 1), (-1, 0))}


class MCtx:
    def __init__(self, x, y, z, n, n1, n2):
        self.x, self.y, self.z, self.n, self.n1, self.n2 = x, y, z, n, n1, n2


class Rot:
    """Builds core solids for one layout from model-frame fields and materials."""

    def __init__(self, layout):
        self.layout = layout
        (self.a, self.b), (self.c, self.d) = R[layout]

    def pos(self, u, v):
        du, dv = u - 0.5, v - 0.5
        return self.a * du + self.b * dv + 0.5, self.c * du + self.d * dv + 0.5

    def solid(self, fn, color=(160, 160, 160), mat=None, snow=False, lit=None, glass=0.0, ground=False):
        h = TW / 2

        def f(p, fn=fn):
            X, Y, Z = p
            dx, dy = X - h, Y - h
            return fn((self.a * dx + self.b * dy + h, self.c * dx + self.d * dy + h, Z))

        m = None
        if mat is not None:
            def m(ctx, mat=mat):
                x, y = self.pos(ctx.a, ctx.c)
                n = ctx.n
                nm = np.stack([self.a * n[:, 0] + self.b * n[:, 1], self.c * n[:, 0] + self.d * n[:, 1], n[:, 2]], -1)
                return mat(MCtx(x, y, ctx.z, nm, ctx.n1, ctx.n2))
        s = Solid(f, color, part="back", glass=glass, mat=m, snow=snow, lit=lit)
        s.ground = ground
        return s


# ----------------------------------------------------------------- fields (model frame, world px)
def sd_plane(p, nx, ny, nz, d):
    """Half-space n.p <= d (n in tile units / screen px, scaled to world px)."""
    x, y, z = p
    k = np.sqrt(nx * nx + ny * ny + nz * nz)
    return (nx * x + ny * y + nz * z - d) / k


def gable_prism(x0, x1, y0, y1, ze, zr, axis="x"):
    """A gable roof volume: ridge along `axis` at height zr (px), eaves at ze."""
    def f(p):
        x, y, z = p
        X0, X1, Y0, Y1 = x0 * TW, x1 * TW, y0 * TW, y1 * TW
        ZE, ZR = ze * ZW, zr * ZW
        box = sd_box(p, (x0, y0, ze), (x1, y1, zr + 0.5))
        if axis == "x":
            hw = (Y1 - Y0) / 2
            yc = (Y0 + Y1) / 2
            s1 = sd_plane((x, y - yc, z - ZE), 0, (ZR - ZE), hw, (ZR - ZE) * hw)
            s2 = sd_plane((x, yc - y, z - ZE), 0, (ZR - ZE), hw, (ZR - ZE) * hw)
        else:
            hw = (X1 - X0) / 2
            xc = (X0 + X1) / 2
            s1 = sd_plane((x - xc, y, z - ZE), (ZR - ZE), 0, hw, (ZR - ZE) * hw)
            s2 = sd_plane((xc - x, y, z - ZE), (ZR - ZE), 0, hw, (ZR - ZE) * hw)
        return inter(box, s1, s2)
    return f


def hip_prism(x0, x1, y0, y1, ze, zr, ridge=0.0):
    """A hipped roof volume; `ridge` is the ridge length along x (tile units)."""
    def f(p):
        x, y, z = p
        X0, X1, Y0, Y1 = x0 * TW, x1 * TW, y0 * TW, y1 * TW
        ZE, ZR = ze * ZW, zr * ZW
        hy = (Y1 - Y0) / 2
        yc = (Y0 + Y1) / 2
        hx = (X1 - X0) / 2 - ridge * TW / 2
        xc = (X0 + X1) / 2
        rise = ZR - ZE
        box = sd_box(p, (x0, y0, ze), (x1, y1, zr + 0.5))
        planes = [sd_plane((x, y - yc, z - ZE), 0, rise, hy, rise * hy),
                  sd_plane((x, yc - y, z - ZE), 0, rise, hy, rise * hy),
                  sd_plane((x - xc - ridge * TW / 2, y, z - ZE), rise, 0, hx, rise * hx),
                  sd_plane((xc - ridge * TW / 2 - x, y, z - ZE), rise, 0, hx, rise * hx)]
        return inter(box, *planes)
    return f


def shell(outer, t, cutter=None):
    """A roof shell: the volume minus `cutter` (default the volume itself)
    lowered by t px. A gable roof needs a cutter longer than the roof, or the
    shared end faces count as surface and the gable ends come out solid."""
    cut = cutter or outer

    def f(p):
        x, y, z = p
        return sub(outer(p), cut((x, y, z + t * ZW)))
    return f


def gable_roof(x0, x1, y0, y1, ze, zr, t, axis="x"):
    outer = gable_prism(x0, x1, y0, y1, ze, zr, axis)
    if axis == "x":
        cutter = gable_prism(x0 - 0.2, x1 + 0.2, y0, y1, ze, zr, axis)
    else:
        cutter = gable_prism(x0, x1, y0 - 0.2, y1 + 0.2, ze, zr, axis)
    return shell(outer, t, cutter)


def union(*fs):
    def f(p):
        return np.minimum.reduce([g(p) for g in fs])
    return f


def sd_ellipsoid(p, cx, cy, cz, rx, ry, rz):
    """Ellipsoid centred at (cx, cy) tile units, cz px; radii tile units / px."""
    x, y, z = p
    X, Y, Z = (x - cx * TW) / (rx * TW), (y - cy * TW) / (ry * TW), (z - cz * ZW) / (rz * ZW)
    k = np.sqrt(X * X + Y * Y + Z * Z)
    return (k - 1) * min(rx * TW, ry * TW, rz * ZW)


def pyramid(xc, yc, half, z0, z1):
    """A square pyramid (turret cap) on (xc, yc), base half-size `half` tile units."""
    def f(p):
        x, y, z = p
        h = half * TW
        H = (z1 - z0) * ZW
        X, Y, Z = np.abs(x - xc * TW), np.abs(y - yc * TW), z - z0 * ZW
        s1 = sd_plane((X, 0, Z), H, 0, h, H * h)
        s2 = sd_plane((0, Y, Z), 0, H, h, H * h)
        return inter(-Z, s1, s2, Z - H)
    return f


# ----------------------------------------------------------------- materials
def season_snow(base_fn, snow, threshold=0.25):
    """Roof material: snow on every upward face in winter (rows of white with a
    few dark tile edges at the eaves are left to the shading)."""
    def mat(ctx):
        col = base_fn(ctx)
        if snow:
            up = ctx.n[:, 2] > threshold
            s = np.array(SNOW, float) - (ctx.n1 < 0.12)[:, None] * 10
            col = np.where(up[:, None], s, col)
        return col
    return mat


def tiles(color, row_px=1.6, dark=0.78, speck=0.10):
    """Clay tiles: a dark course line every `row_px` px of height and a speckle."""
    c = np.array(color, float)

    def mat(ctx):
        z = ctx.z
        line = np.mod(z, row_px) < 0.45
        out = np.broadcast_to(c, (z.size, 3)).copy()
        out *= np.where(line, dark, 1.0)[:, None]
        out *= (1 - speck * (ctx.n1 < 0.25))[:, None]
        return out
    return mat


def sheet_metal(color, seam=0.018):
    c = np.array(color, float)

    def mat(ctx):
        s = np.where(np.abs(ctx.n[:, 0]) > np.abs(ctx.n[:, 1]), ctx.y, ctx.x)
        line = np.mod(s, seam) < seam * 0.25
        out = np.broadcast_to(c, (s.size, 3)).copy()
        return out * np.where(line, 0.86, 1.0)[:, None]
    return mat


class Facade:
    """Openings painted on the walls of a box x0..x1 x y0..y1.

    openings: list of (face, s0, s1, z0, z1, kind) with face 'S' 'N' 'E' 'W', s
    the position along the face (x for S / N, y for E / W, tile units) and z in
    px; kind is a key of `colours`. A window gets a `surround` frame of
    `frame` tile units / px when its kind is in `framed`."""

    def __init__(self, wall, openings, colours, socle=None, socle_z=0.0, bands=(), framed=(), frame=0.012,
                 frame_z=0.9, mullion=None, noise=5.0):
        self.wall = np.array(wall, float)
        self.openings = openings
        self.colours = {k: np.array(v, float) for k, v in colours.items()}
        self.socle = None if socle is None else np.array(socle, float)
        self.socle_z = socle_z
        self.bands = [(z0, z1, np.array(c, float)) for z0, z1, c in bands]
        self.framed = set(framed)
        self.frame, self.frame_z = frame, frame_z
        self.mullion = mullion
        self.noise = noise

    def __call__(self, ctx):
        n = ctx.n
        face = np.where(np.abs(n[:, 1]) >= np.abs(n[:, 0]), np.where(n[:, 1] > 0, "S", "N"),
                        np.where(n[:, 0] > 0, "E", "W"))
        s = np.where((face == "S") | (face == "N"), ctx.x, ctx.y)
        z = ctx.z
        out = np.broadcast_to(self.wall, (z.size, 3)).copy()
        out += (ctx.n1[:, None] - 0.5) * self.noise
        for z0, z1, c in self.bands:
            out = np.where(((z >= z0) & (z < z1))[:, None], c, out)
        if self.socle is not None:
            out = np.where((z < self.socle_z)[:, None], self.socle, out)
        for fc, s0, s1, z0, z1, kind in self.openings:
            on = face == fc
            if kind in self.framed:
                fr = on & (s >= s0 - self.frame) & (s < s1 + self.frame) & (z >= z0 - self.frame_z) & (z < z1 + self.frame_z)
                out = np.where(fr[:, None], self.colours["frame"], out)
            hit = on & (s >= s0) & (s < s1) & (z >= z0) & (z < z1)
            col = self.colours[kind]
            if kind == "window" and self.mullion is not None:
                mid = (s0 + s1) / 2
                mul = hit & (np.abs(s - mid) < self.mullion)
                out = np.where(hit[:, None], col, out)
                out = np.where(mul[:, None], self.colours["frame"], out)
            else:
                out = np.where(hit[:, None], col, out)
        return out


def flat(color, var=4.0):
    c = np.array(color, float)

    def mat(ctx):
        return c + (ctx.n1[:, None] - 0.5) * var
    return mat


def czech_flag(x_pole, y_pole, z0, z1, length, along="x"):
    """Material of a flag hanging from a pole at (x_pole, y_pole): white over
    red, a blue wedge from the hoist."""
    def mat(ctx):
        t = np.abs((ctx.x - x_pole) if along == "x" else (ctx.y - y_pole)) / length    # 0 at the hoist
        h = (ctx.z - z0) / (z1 - z0)                                                   # 0 bottom, 1 top
        out = np.where((h >= 0.5)[:, None], np.array((236, 236, 236), float), np.array((206, 22, 30), float))
        wedge = t < 0.5 * (1 - np.abs(h - 0.5) * 2)
        return np.where(wedge[:, None], np.array((22, 56, 150), float), out)
    return mat


# ----------------------------------------------------------------- shared props
def flagpole(rot, x, y, h, flag_len=0.075, flag_h=None, along="x"):
    """A free-standing pole with a Czech flag at the top (h px tall)."""
    fh = flag_h if flag_h is not None else 0.6 * flag_len * TW / ZW
    S = [rot.solid(lambda p: sd_cyl_z(p, x, y, 0.0045, 0, h), (226, 228, 230)),
         rot.solid(lambda p: sd_cyl_z(p, x, y, 0.007, h, h + 1.2), (212, 172, 40))]
    sgn = 1
    if along == "x":
        S.append(rot.solid(lambda p: sd_box(p, (x, y - 0.002, h - fh - 0.6), (x + sgn * flag_len, y + 0.002, h - 0.6)),
                           mat=czech_flag(x, y, h - fh - 0.6, h - 0.6, flag_len, "x")))
    else:
        S.append(rot.solid(lambda p: sd_box(p, (x - 0.002, y, h - fh - 0.6), (x + 0.002, y + flag_len, h - 0.6)),
                           mat=czech_flag(x, y, h - fh - 0.6, h - 0.6, flag_len, "y")))
    return S


def linden(rot, x, y, r=0.11, h=34.0, seed=0, snow=False):
    leaf = np.array((58, 104, 40), float)

    def mat(ctx):
        k = 0.82 + 0.36 * ctx.n1 + 0.12 * (ctx.n[:, 2])
        col = leaf[None, :] * k[:, None]
        if snow:
            up = ctx.n[:, 2] > 0.45
            col = np.where((up & (ctx.n2 > 0.35))[:, None], np.array(SNOW, float), col)
        return col

    def crown(p):
        d = sd_ellipsoid(p, x, y, h * 0.64, r, r, h * 0.36)
        bump = 0.9 * np.sin(p[0] * 0.9 + seed) * np.sin(p[1] * 1.1) * np.sin(p[2] * 0.7)
        return d + bump
    return [rot.solid(lambda p: sd_cyl_z(p, x, y, 0.011, 0, h * 0.45), (84, 62, 40)),
            rot.solid(crown, mat=mat)]


def bench(rot, x0, x1, y, wood=(150, 104, 60), legs=(70, 72, 76)):
    return [rot.solid(lambda p: sd_box(p, (x0, y - 0.012, 1.6), (x1, y + 0.012, 2.2)), wood),
            rot.solid(lambda p: sd_box(p, (x0, y - 0.013, 2.2), (x1, y - 0.008, 3.6)), wood),
            rot.solid(lambda p: sd_box(p, (x0 + 0.004, y - 0.01, 0), (x0 + 0.01, y + 0.01, 1.6)), legs),
            rot.solid(lambda p: sd_box(p, (x1 - 0.01, y - 0.01, 0), (x1 - 0.004, y + 0.01, 1.6)), legs)]


def notice_board(rot, x0, x1, y, frame=(70, 54, 40), paper=(226, 226, 212), roofc=(90, 60, 40)):
    """Úřední deska: a glazed case on two posts with a little roof."""
    return [rot.solid(lambda p: sd_box(p, (x0, y - 0.006, 0), (x0 + 0.006, y, 7.0)), frame),
            rot.solid(lambda p: sd_box(p, (x1 - 0.006, y - 0.006, 0), (x1, y, 7.0)), frame),
            rot.solid(lambda p: sd_box(p, (x0, y - 0.008, 3.0), (x1, y - 0.001, 7.0)), mat=board_mat(x0, x1, frame, paper)),
            rot.solid(lambda p: sd_box(p, (x0 - 0.004, y - 0.014, 7.0), (x1 + 0.004, y + 0.004, 7.8)), roofc)]


def board_mat(x0, x1, frame, paper):
    f, pa = np.array(frame, float), np.array(paper, float)

    def mat(ctx):
        inner = (ctx.x > x0 + 0.006) & (ctx.x < x1 - 0.006) & (ctx.z > 3.6) & (ctx.z < 6.4)
        return np.where(inner[:, None], pa - (ctx.n1[:, None] < 0.3) * 40, f)
    return mat


def paving(rot, x0, x1, y0, y1, color, joints=0.03, var=8.0):
    c = np.array(color, float)

    def mat(ctx):
        j = (np.mod(ctx.x, joints) < joints * 0.12) | (np.mod(ctx.y, joints) < joints * 0.12)
        return (c + (ctx.n1[:, None] - 0.5) * var) * np.where(j, 0.86, 1.0)[:, None]
    return rot.solid(lambda p: sd_box(p, (x0, y0, -1), (x1, y1, 0.35)), mat=mat, snow=True, ground=True)


def flowerbed(rot, x0, x1, y0, y1, snow=False):
    def mat(ctx):
        k = ctx.n1
        col = np.where((k > 0.72)[:, None], np.array((206, 40, 60), float),
                       np.where((k > 0.55)[:, None], np.array((226, 196, 40), float), np.array((70, 116, 44), float)))
        return col
    S = [rot.solid(lambda p: sd_box(p, (x0, y0, -1), (x1, y1, 1.1)), (150, 150, 146), ground=True),
         rot.solid(lambda p: sd_box(p, (x0 + 0.006, y0 + 0.006, 1.1), (x1 - 0.006, y1 - 0.006, 1.9)), mat=mat, snow=snow)]
    return S


# ----------------------------------------------------------------- the hall bodies
def m(metres):
    return core.m2z(metres)


def old_hall(rot, snow, pal):
    """The older hall (about 1900): one storey under a steep gable roof with the
    long side and the door to the road, a decorated gable on each end, a bell
    turret (zvonička) on the ridge, a flag pole and the notice board in front.
    pal: wall, trim, roof, glass, door, socle, turret, cap, pave colours."""
    x0, x1, y0, y1 = 0.17, 0.83, 0.22, 0.61
    ze = m(4.1)
    zr = ze + m(4.6)
    ov = 0.022
    xm = (x0 + x1) / 2
    win = []
    ww, wz0, wz1 = 0.052, m(1.3), m(3.1)
    for xc in (x0 + 0.07, x0 + 0.17, x0 + 0.25, x1 - 0.25, x1 - 0.17, x1 - 0.07):
        win.append(("S", xc - ww / 2, xc + ww / 2, wz0, wz1, "window"))
        win.append(("N", xc - ww / 2, xc + ww / 2, wz0, wz1, "window"))
    win.append(("S", xm - 0.03, xm + 0.03, 0, m(3.0), "door"))
    win.append(("S", xm - 0.016, xm + 0.016, m(3.35), m(4.0), "arms"))
    for yc in ((y0 + y1) / 2 - 0.07, (y0 + y1) / 2 + 0.07):
        win.append(("E", yc - ww / 2, yc + ww / 2, wz0, wz1, "window"))
        win.append(("W", yc - ww / 2, yc + ww / 2, wz0, wz1, "window"))
    for yc in ((y0 + y1) / 2,):    # attic windows in the gables
        win.append(("E", yc - 0.022, yc + 0.022, ze + m(1.2), ze + m(2.4), "window"))
        win.append(("W", yc - 0.022, yc + 0.022, ze + m(1.2), ze + m(2.4), "window"))
    fac = Facade(pal["wall"], win, {"window": pal["glass"], "door": pal["door"], "frame": pal["trim"],
                                    "arms": pal["arms"]},
                 socle=pal["socle"], socle_z=m(0.6), bands=[(ze - m(0.35), ze, pal["trim"])],
                 framed=("window", "door"), frame=0.008, frame_z=m(0.22), mullion=0.0035)
    wall = union(lambda p: sd_box(p, (x0, y0, 0), (x1, y1, ze)),
                 gable_prism(x0, x1, y0, y1, ze - 0.01, zr - m(0.3), "x"))
    roof = gable_roof(x0 - ov, x1 + ov, y0 - ov, y1 + ov, ze - m(0.35), zr, m(0.45), "x")
    S = [rot.solid(wall, mat=fac),
         rot.solid(roof, mat=season_snow(pal["roof_mat"], snow))]
    # chimney
    S.append(rot.solid(lambda p: sd_box(p, (x0 + 0.12, 0.38, ze), (x0 + 0.145, 0.405, zr + m(0.6))), pal["chimney"]))
    # bell turret on the ridge, mid-roof: shaft, open belfry, cap, ball and cross
    tx, ty, th = xm, (y0 + y1) / 2, 0.022
    zt0, zt1 = zr - m(1.0), zr + m(2.0)
    S.append(rot.solid(lambda p: sd_box(p, (tx - th, ty - th, zt0), (tx + th, ty + th, zt1)), mat=turret_mat(pal, tx, ty, th, zt1)))
    S.append(rot.solid(pyramid(tx, ty, th + 0.01, zt1, zt1 + m(2.3)), mat=season_snow(flat(pal["cap"], 6), snow, 0.4)))
    S.append(rot.solid(lambda p: sd_cyl_z(p, tx, ty, 0.004, zt1 + m(2.0), zt1 + m(3.2)), (200, 160, 50)))
    S.append(rot.solid(lambda p: sd_box(p, (tx - 0.009, ty - 0.003, zt1 + m(2.7)), (tx + 0.009, ty + 0.003, zt1 + m(2.95))), (200, 160, 50)))
    # forecourt: path to the door, notice board, bench, flag pole, linden
    S.append(paving(rot, xm - 0.05, xm + 0.05, y1, 0.98, pal["pave"]))
    S.append(paving(rot, x0 - 0.02, x1 + 0.02, y1, y1 + 0.05, pal["pave"]))
    S += notice_board(rot, x0 + 0.03, x0 + 0.11, y1 + 0.12)
    S += bench(rot, x1 - 0.13, x1 - 0.04, y1 + 0.13)
    S += flagpole(rot, xm + 0.095, y1 + 0.09, m(9.0))
    S += linden(rot, 0.13, 0.16, r=0.12, h=m(9.0), snow=snow)
    if pal.get("flowers"):
        S += flowerbed(rot, x0, xm - 0.06, y1 + 0.005, y1 + 0.03, snow)
        S += flowerbed(rot, xm + 0.06, x1, y1 + 0.005, y1 + 0.03, snow)
    return S


def turret_mat(pal, tx, ty, th, zt1):
    w, dark = np.array(pal["turret"], float), np.array((40, 34, 30), float)

    def mat(ctx):
        s = np.where(np.abs(ctx.n[:, 1]) >= np.abs(ctx.n[:, 0]), ctx.x - tx, ctx.y - ty)
        opening = (np.abs(s) < th * 0.5) & (ctx.z > zt1 - m(1.6)) & (ctx.z < zt1 - m(0.4))
        return np.where(opening[:, None], dark, w)
    return mat


def postwar_hall(rot, snow, pal):
    """The post-war MNV (1950s-70s, akce Z): a two-storey block with a low
    hipped roof, banded double windows, a concrete entrance canopy, the siren
    on a mast above the roof and three flag poles in front."""
    x0, x1, y0, y1 = 0.24, 0.76, 0.22, 0.58
    ze = m(6.8)
    zr = ze + m(2.4)
    ov = 0.02
    xm = (x0 + x1) / 2
    win = []
    ww = 0.062
    for zz0, zz1 in ((m(1.1), m(2.6)), (m(4.2), m(5.7))):
        for xc in (x0 + 0.06, x0 + 0.15, x1 - 0.15, x1 - 0.06):
            win.append(("S", xc - ww / 2, xc + ww / 2, zz0, zz1, "window"))
            win.append(("N", xc - ww / 2, xc + ww / 2, zz0, zz1, "window"))
        for yc in ((y0 + y1) / 2 - 0.07, (y0 + y1) / 2 + 0.07):
            win.append(("E", yc - ww / 2, yc + ww / 2, zz0, zz1, "window"))
            win.append(("W", yc - ww / 2, yc + ww / 2, zz0, zz1, "window"))
    win.append(("S", xm - 0.032, xm + 0.032, 0, m(2.7), "door"))
    win.append(("S", xm - 0.032, xm + 0.032, m(4.0), m(5.9), "window"))
    win.append(("S", xm - 0.06, xm + 0.06, m(3.15), m(3.75), "sign"))
    fac = Facade(pal["wall"], win, {"window": pal["glass"], "door": pal["door"], "frame": pal["trim"],
                                    "sign": pal["sign"]},
                 socle=pal["socle"], socle_z=m(0.7), framed=("window",), frame=0.005, frame_z=m(0.18),
                 mullion=0.003, noise=9.0)
    S = [rot.solid(lambda p: sd_box(p, (x0, y0, 0), (x1, y1, ze)), mat=fac),
         rot.solid(shell(hip_prism(x0 - ov, x1 + ov, y0 - ov, y1 + ov, ze - m(0.2), zr, ridge=0.18), m(0.4)),
                   mat=season_snow(pal["roof_mat"], snow, 0.3))]
    # entrance canopy on two posts
    S.append(rot.solid(lambda p: sd_box(p, (xm - 0.07, y1, m(2.85)), (xm + 0.07, y1 + 0.07, m(3.15))), mat=season_snow(flat((196, 196, 190)), snow, 0.8)))
    for dx in (-0.06, 0.06):
        S.append(rot.solid(lambda p, dx=dx: sd_box(p, (xm + dx - 0.004, y1 + 0.058, 0), (xm + dx + 0.004, y1 + 0.066, m(2.85))), (150, 150, 146)))
    # chimney and the siren on its mast
    S.append(rot.solid(lambda p: sd_box(p, (x1 - 0.12, 0.33, ze), (x1 - 0.095, 0.355, zr + m(0.7))), pal["chimney"]))
    sx, sy = x0 + 0.13, (y0 + y1) / 2
    S.append(rot.solid(lambda p: sd_cyl_z(p, sx, sy, 0.005, zr - m(1.0), zr + m(2.4)), (110, 112, 116)))
    S.append(rot.solid(lambda p: sd_cyl_z(p, sx, sy, 0.024, zr + m(2.4), zr + m(3.3)), (150, 154, 160)))
    S.append(rot.solid(lambda p: sd_cyl_z(p, sx, sy, 0.012, zr + m(3.3), zr + m(3.8)), (120, 124, 130)))
    # forecourt: concrete slabs, three flag poles, notice board, bench, a birch-like tree
    S.append(paving(rot, x0 - 0.03, x1 + 0.03, y1, y1 + 0.10, pal["pave"], joints=0.05))
    S.append(paving(rot, xm - 0.05, xm + 0.05, y1 + 0.10, 0.98, pal["pave"], joints=0.05))
    for k, dx in enumerate((-0.03, 0.0, 0.03)):
        S += flagpole(rot, x1 + 0.045 + dx, y1 + 0.16 + dx * 0.4, m(8.6) + k * 0.0, flag_len=0.06) if k == 1 else \
            [rot.solid(lambda p, dx=dx: sd_cyl_z(p, x1 + 0.045 + dx, y1 + 0.16 + dx * 0.4, 0.0045, 0, m(8.0)), (226, 228, 230))]
    S += notice_board(rot, x0 + 0.02, x0 + 0.10, y1 + 0.16, frame=(60, 62, 66), roofc=(70, 72, 76))
    S += bench(rot, x0 + 0.13, x0 + 0.22, y1 + 0.17)
    S += linden(rot, 0.86, 0.15, r=0.11, h=m(8.5), seed=2, snow=snow)
    return S


# ----------------------------------------------------------------- variants
OLD = dict(wall=WALL_YELLOW, trim=TRIM, glass=GLASS, door=(98, 52, 24), socle=SOCLE, arms=(200, 30, 30),
           roof_mat=tiles(ROOF_RED), chimney=(214, 220, 214), turret=(222, 226, 220), cap=(70, 40, 30),
           pave=(150, 146, 136))
RENOVATED = dict(wall=(236, 214, 150), trim=(246, 246, 240), glass=(70, 88, 150), door=(120, 80, 44),
                 socle=(150, 140, 126), arms=(200, 30, 30), roof_mat=tiles((122, 44, 36), dark=0.82),
                 chimney=(236, 214, 150), turret=(246, 246, 240), cap=(64, 72, 76), pave=(170, 150, 140),
                 flowers=True)
POSTWAR = dict(wall=(176, 170, 156), trim=(110, 76, 50), glass=GLASS_DARK, door=(110, 76, 50), socle=(120, 118, 112),
               sign=(176, 24, 24), roof_mat=sheet_metal((92, 94, 98)), chimney=(150, 74, 56), pave=(168, 168, 160))


def stary(rot, snow):
    return old_hall(rot, snow, OLD)


def renovovany(rot, snow):
    return old_hall(rot, snow, RENOVATED)


def povalecny(rot, snow):
    return postwar_hall(rot, snow, POSTWAR)


MODELS = {"stary": stary, "povalecny": povalecny, "renovovany": renovovany}

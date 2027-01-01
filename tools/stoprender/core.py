"""Signed-distance renderer for station tiles in the pak128 projection.

gen_platforms.py ray-marches a heightfield, which cannot draw anything that
overhangs (a roof over the track, a canopy over a bay). Here a scene is a list
of solids, each a signed-distance function in the tile frame, so vaults,
canopies on columns and glass walls are one expression each.

Tile frame (as in gen_platforms.py):
    a  along the track / road, 0 = north (N-S) or west (E-W) tile edge, 1 = the other
    c  across it, 0 = far tile edge, 0.5 = track axis, 1 = near edge
    z  height above the tile ground in screen px (4 px = 1 m, as the vehicles)

A scene is written for the platform on the far side (small c). Layout bit 8
(platform on the near side) mirrors c -> 1 - c, bit 1 turns the scene to an
east-west track; the end bits 2 / 4 are passed to the scene so it can close
the hall or canopy there. Distances are in world px: one tile side is TW px,
one screen px of height ZW px.

Each solid belongs to a part:
    back   drawn before the vehicles of the tile (far side, ground level)
    front  drawn over them (near side, roofs over the track)
The back image holds the back solids alone; the front image holds the pixels
where a front solid is the first surface hit with every solid present, so a
front roof never shows through a back wall.

Glass is a material with alpha: the ray goes on through it and the colours
behind are blended in; where nothing of the tile lies behind, the pixel keeps
its alpha, which makeobj stores as a semi-transparent pixel (32 steps, colour
reduced to 3-4-3 bits), so trains show through glass roofs.

Lighting is pak128's: sun from the south 60 degrees up, flat tops x1.0, south
faces x0.835, east faces x0.61 (gen_platforms.LIGHT / AMB / DIF).
"""
from __future__ import annotations

import os

import numpy as np

TILE = 128
SS = 2 if os.environ.get("STOPRENDER_DRAFT") else 3    # samples per pixel edge; a draft is for looking only
KEY = (231, 255, 255)
TW = 90.5                   # tile side in world px
ZW = 1 / 0.866              # screen px of height -> world px
PXM = 4.0                   # screen px per metre of height
LIGHT = np.array([0.0, 0.5, 0.866])
AMB, DIF = 0.61, 0.45
ZMAX = 120.0                # highest point a scene may reach, screen px

SPECIALS = {
    0x244B67, 0x395E7C, 0x4C7191, 0x6084A7, 0x7497BD, 0x88ABD3, 0x9CBEE9, 0xB0D2FF,
    0x7B5803, 0x8E6F04, 0xA18605, 0xB49D07, 0xC6B408, 0xD9CB0A, 0xECE20B, 0xFFF90D,
    0x57656F, 0x7F9BF1, 0xFFFF53, 0xFF211D, 0x01DD01, 0x6B6B6B, 0x9B9B9B, 0xB3B3B3,
    0xC9C9C9, 0xDFDFDF, 0xE3E3FF, 0xC1B1D1, 0x4D4D4D, 0xFF017F, 0x0101FF, 0xE7FFFF,
}
LIT = {0x4D4D4D, 0x57656F, 0xFFFF53, 0xFF211D, 0x01DD01, 0xE3E3FF, 0x7F9BF1}  # specials a material may ask for


# ----------------------------------------------------------------- coordinates
def W(a=None, c=None, z=None):
    """Tile units / screen px -> world px."""
    out = []
    if a is not None:
        out.append(a * TW)
    if c is not None:
        out.append(c * TW)
    if z is not None:
        out.append(z * ZW)
    return out[0] if len(out) == 1 else tuple(out)


# Height exaggeration of the structures (owner, 2026-11-30: true-to-scale
# roofs looked small next to the pak128.cs art, whose canopies, shelters and
# signs are drawn about 1.6-2x the vehicles' 4 px/m). Everything above
# STRETCH[0] screen px (0: platforms and kerbs too, as thick as the native ones) is drawn STRETCH[1] times
# taller; models keep their measured heights. Solid.dist maps the true z
# back to model z, which only shrinks distances, so marching stays safe.
STRETCH = [0.0, 1.0]


def model_z(z):
    """True screen-px height -> model height."""
    z0, s = STRETCH
    if s == 1.0:
        return z
    return np.where(z > z0, z0 + (z - z0) / s, z)


def true_z(z):
    """Model height -> true screen-px height."""
    z0, s = STRETCH
    return z0 + (z - z0) * s if z > z0 else z


def m2z(metres):
    """Height in metres -> screen px."""
    return metres * PXM


# ----------------------------------------------------------------- SDF primitives
# Every primitive takes world-px arrays (x along a, y along c, z up) and returns
# the signed distance (negative inside).

def sd_box(p, lo, hi, r=0.0):
    """Axis-aligned box between corners lo and hi (tile frame: (a, c, z) in tile
    units / screen px), edges rounded by r world px."""
    x, y, z = p
    lo = (lo[0] * TW, lo[1] * TW, lo[2] * ZW)
    hi = (hi[0] * TW, hi[1] * TW, hi[2] * ZW)
    cx, cy, cz = [(l + h) / 2 for l, h in zip(lo, hi)]
    hx, hy, hz = [(h - l) / 2 - r for l, h in zip(lo, hi)]
    qx, qy, qz = np.abs(x - cx) - hx, np.abs(y - cy) - hy, np.abs(z - cz) - hz
    outside = np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2 + np.maximum(qz, 0) ** 2)
    inside = np.minimum(np.maximum(qx, np.maximum(qy, qz)), 0)
    return outside + inside - r


def sd_cyl_z(p, a, c, r, z0, z1):
    """Vertical cylinder (a column) at (a, c), radius r tile units, from z0 to z1 px."""
    x, y, z = p
    d = np.hypot(x - a * TW, y - c * TW) - r * TW
    zc, zh = (z0 + z1) / 2 * ZW, (z1 - z0) / 2 * ZW
    dz = np.abs(z - zc) - zh
    return np.minimum(np.maximum(d, dz), 0) + np.hypot(np.maximum(d, 0), np.maximum(dz, 0))


def sd_cyl_a(p, c, z, r, a0, a1, rz=None):
    """Cylinder along a (a vault) with axis at (c, z), radius r tile units across
    and rz px up (an ellipse; default the same size), from a0 to a1."""
    x, y, zz = p
    ry = r * TW
    rzw = (rz if rz is not None else r * TW / ZW) * ZW
    # scaled ellipse distance (exact enough for near-circles)
    k = np.hypot((y - c * TW) / ry, (zz - z * ZW) / rzw)
    d = (k - 1) * min(ry, rzw)
    ac, ah = (a0 + a1) / 2 * TW, (a1 - a0) / 2 * TW
    da = np.abs(x - ac) - ah
    return np.minimum(np.maximum(d, da), 0) + np.hypot(np.maximum(d, 0), np.maximum(da, 0))


def sd_shell(d, t):
    """Turn a solid into a shell of thickness t world px (its surface layer)."""
    return np.abs(d + t / 2) - t / 2


def sd_halfspace_z(p, z0, above=True):
    """Everything above (or below) height z0 px."""
    return (z0 * ZW - p[2]) if above else (p[2] - z0 * ZW)


def sd_slab(p, lo, hi, z_lo_fn, thick):
    """A sloped or curved roof slab over the box [lo, hi] in (a, c): its lower
    surface at z_lo_fn(a, c) px, thickness thick px."""
    x, y, z = p
    a, c = x / TW, y / TW
    zl = z_lo_fn(a, c) * ZW
    dz = np.maximum(zl - z, z - zl - thick * ZW)
    da = np.maximum(lo[0] * TW - x, x - hi[0] * TW)
    dc = np.maximum(lo[1] * TW - y, y - hi[1] * TW)
    # the slope makes dz an over-estimate; scale it down for safe marching
    return np.maximum(np.maximum(da, dc), dz * 0.5)


def inter(*ds):
    out = ds[0]
    for d in ds[1:]:
        out = np.maximum(out, d)
    return out


def sub(d, cut):
    return np.maximum(d, -cut)


# ----------------------------------------------------------------- scene objects
class Solid:
    """fn(p) -> distance; mat(ctx) -> rgb array (or None to use colour); part
    'back' | 'front'; glass: alpha 0..1 (0 = opaque)."""

    def __init__(self, fn, color=(160, 160, 160), part="back", glass=0.0, mat=None, snow=True, lit=None,
                 mirror=False):
        self.fn, self.color, self.part, self.glass, self.mat = fn, color, part, glass, mat
        self.snow = snow
        self.lit = lit          # an always-lit / night-lit special RGB, used as is
        self.mirror = mirror    # drawn mirrored across the axis, c -> 1 - c (the other kerb)

    def dist(self, p):
        x, y, z = p
        if STRETCH[1] != 1.0:
            z = model_z(z / ZW) * ZW
        if self.mirror:
            y = TW - y
        return self.fn((x, y, z))


def mirrored(solids, part="front"):
    """The same solids on the other side of the axis (the other kerb of a
    both-sides stop), as `part`; road markings and anything else at ground
    level that was back stays back."""
    out = []
    for s in solids:
        if hasattr(s, "other_side"):                     # a stop sign (signs.Mark)
            out.append(s.other_side(part))
            continue
        m = Solid(s.fn, s.color, s.part if s.part == "back" and getattr(s, "ground", False) else part,
                  s.glass, s.mat, s.snow, s.lit, mirror=not s.mirror)
        out.append(m)
    return out


class Ctx:
    """What a material sees at the hit points: tile-frame a, c (canonical, i.e.
    already mirrored for near platforms), z (px), normal n (real frame), noise."""

    def __init__(self, a, c, z, n, n1, n2):
        self.a, self.c, self.z, self.n, self.n1, self.n2 = a, c, z, n, n1, n2


class Tile:
    def __init__(self, layout):
        self.orient = layout & 1
        self.end_a1 = bool(layout & 2)
        self.end_a0 = bool(layout & 4)
        self.near = bool(layout & 8)
        self.layout = layout

    def canon(self, u, v):
        """Real tile coords (u east, v south) -> canonical (a, c)."""
        a, c = (v, u) if self.orient == 0 else (u, v)
        if self.near:
            c = 1 - c
        return a, c


# ----------------------------------------------------------------- marching
def _rays():
    n = TILE * SS
    j, i = np.mgrid[0:n, 0:n]
    sx = (i + 0.5) / SS
    sy = (j + 0.5) / SS
    return sx.ravel(), sy.ravel()


SX, SY = _rays()
RAY_LEN = np.sqrt(2 * (TW / 64) ** 2 + ZW ** 2)    # world px of ray per screen px of z


def point(tile, sx, sy, z):
    X = (sx - 64.0) / 64.0
    Yz = (sy - 64.5 + z) / 32.0
    u, v = (Yz + X) / 2, (Yz - X) / 2
    a, c = tile.canon(u, v)
    inside = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    return u, v, a, c, inside


def field(solids, tile, u, v, z):
    """(distance, index of nearest solid) at real coords, clipped to the tile."""
    a, c = tile.canon(u, v)
    p = (a * TW, c * TW, z * ZW)
    best = np.full(np.shape(u), 1e9)
    idx = np.full(np.shape(u), -1, np.int16)
    for k, s in enumerate(solids):
        d = s.dist(p)
        better = d < best
        best = np.where(better, d, best)
        idx = np.where(better, k, idx)
    # the tile's own footprint only: distance to leaving the unit square in u, v
    du = np.maximum(-u, u - 1) * TW
    dv = np.maximum(-v, v - 1) * TW
    clip = np.maximum(du, dv)
    best = np.maximum(best, clip)
    return best, idx


def march(solids, tile, active, zmax=ZMAX, eps=0.15, max_steps=400, z_start=None):
    """Sphere-trace every ray of `active` down from zmax. Returns hit mask, z of
    the hit, solid index."""
    n = SX.size
    z = np.full(n, zmax, float) if z_start is None else z_start.copy()
    hit = np.zeros(n, bool)
    sidx = np.full(n, -1, np.int16)
    live = active.copy()
    for _ in range(max_steps):
        if not live.any():
            break
        ii = np.nonzero(live)[0]
        X = (SX[ii] - 64.0) / 64.0
        Yz = (SY[ii] - 64.5 + z[ii]) / 32.0
        u, v = (Yz + X) / 2, (Yz - X) / 2
        d, k = field(solids, tile, u, v, z[ii])
        got = d < eps
        hit[ii[got]] = True
        sidx[ii[got]] = k[got]
        step = np.maximum(d, eps * 0.5) / RAY_LEN
        z[ii] -= np.where(got, 0, step)
        dead = got | (z[ii] < -2)
        live[ii[dead]] = False
    return hit, z, sidx


def normals(solids, tile, u, v, z, h=0.35):
    """Gradient of the field in real world px (u -> x east, v -> y south, z up)."""
    def f(du, dv, dz):
        return field(solids, tile, u + du / TW, v + dv / TW, z + dz / ZW)[0]
    gx = f(h, 0, 0) - f(-h, 0, 0)
    gy = f(0, h, 0) - f(0, -h, 0)
    gz = f(0, 0, h) - f(0, 0, -h)
    n = np.stack([gx, gy, gz], -1)
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)


def lightness(n):
    return AMB + DIF * np.clip(n @ LIGHT, 0, 1)


def noise(seed):
    r = np.random.default_rng(seed).random((TILE, TILE))
    return r.repeat(SS, 0).repeat(SS, 1).ravel()


def snow_rgb(n1):
    s = 247 + (n1 > 0.5) * 6 - (n1 < 0.06) * 8
    return np.stack([s, s, s + 0.0], -1)


SHADOW = 0.30           # how much a full shadow darkens a sunlit surface


def shadow_field(casters, tile, u, v, z):
    """Distance to the nearest caster with the station taken as continuous
    along the way (a wraps round), so a roof on the next tile shades this one;
    nothing exists beyond the tile across the way."""
    a, c = tile.canon(u, v)
    a = np.mod(a, 1.0)
    p = (a * TW, c * TW, z * ZW)
    best = np.full(np.shape(u), 1e9)
    idx = np.full(np.shape(u), -1, np.int16)
    for k, s in enumerate(casters):
        d = s.dist(p)
        better = d < best
        best = np.where(better, d, best)
        idx = np.where(better, k, idx)
    dc = np.maximum(-c, c - 1) * TW
    return np.maximum(best, dc), idx


def sun_shadow(casters, tile, u, v, z, nrm, max_steps=90):
    """Factor (<= 1) for every point: a ray towards the pak128 sun (from the
    south, 60 degrees up); glass casts a lighter shadow."""
    out = np.ones(np.shape(u))
    if not casters:
        return out
    facing = (nrm @ LIGHT) > 0.02
    ii = np.nonzero(facing)[0]
    if ii.size == 0:
        return out
    lu = u[ii].copy()
    lv = v[ii] + nrm[ii, 1] * 0.8 / TW + 0.5 * 1.2 / TW
    lz = z[ii] + nrm[ii, 2] * 0.8 / ZW + 0.866 * 1.2 / ZW
    lu = lu + nrm[ii, 0] * 0.8 / TW
    live = np.ones(ii.size, bool)
    hitk = np.full(ii.size, -1, np.int16)
    for _ in range(max_steps):
        if not live.any():
            break
        jj = np.nonzero(live)[0]
        d, k = shadow_field(casters, tile, lu[jj], lv[jj], lz[jj])
        got = d < 0.2
        hitk[jj[got]] = k[got]
        t = np.maximum(d, 0.3)
        lv[jj] += 0.5 * t / TW
        lz[jj] += 0.866 * t / ZW
        gone = got | (lz[jj] > ZMAX) | (lv[jj] > 3)
        live[jj[gone]] = False
    shaded = hitk >= 0
    strength = np.array([SHADOW * (1 - casters[k].glass * 0.85) if k >= 0 else 0.0 for k in hitk])
    out[ii] = np.where(shaded, 1 - strength, 1.0)
    return out


def shade_hits(solids, tile, idx_rays, z, sidx, snow, n1, n2, casters=None):
    """RGB, alpha and lit-flag for the hit rays idx_rays."""
    X = (SX[idx_rays] - 64.0) / 64.0
    Yz = (SY[idx_rays] - 64.5 + z) / 32.0
    u, v = (Yz + X) / 2, (Yz - X) / 2
    nrm = normals(solids, tile, u, v, z)
    a, c = tile.canon(u, v)
    col = np.zeros((idx_rays.size, 3))
    alpha = np.ones(idx_rays.size)
    litmask = np.zeros(idx_rays.size, bool)
    for k, s in enumerate(solids):
        sel = sidx == k
        if not sel.any():
            continue
        if s.lit is not None:
            col[sel] = s.lit
            litmask[sel] = True
            continue
        cs = (1 - c[sel]) if s.mirror else c[sel]
        ctx = Ctx(a[sel], cs, model_z(z[sel]), nrm[sel], n1[idx_rays][sel], n2[idx_rays][sel])
        base = np.broadcast_to(np.array(s.mat(ctx) if s.mat else s.color, float), (sel.sum(), 3)).copy()
        if snow and s.snow and s.glass == 0:
            up = nrm[sel][:, 2] > 0.75
            base = np.where(up[:, None], snow_rgb(n1[idx_rays][sel]), base)
        col[sel] = base * lightness(nrm[sel])[:, None]
        alpha[sel] = 1.0 - s.glass
    if casters:
        sh = sun_shadow(casters, tile, u, v, z, nrm)
        col = np.where(litmask[:, None], col, col * sh[:, None])
    return col, alpha, litmask


def exit_solid(solid, tile, rays, z, step=0.25, max_steps=200):
    """March the rays on from z until they leave `solid` (its field > 0), so a
    glass pane is counted once however obliquely it is hit."""
    z = z.copy()
    live = np.ones(rays.size, bool)
    for _ in range(max_steps):
        if not live.any():
            break
        ii = np.nonzero(live)[0]
        X = (SX[rays[ii]] - 64.0) / 64.0
        Yz = (SY[rays[ii]] - 64.5 + z[ii]) / 32.0
        u, v = (Yz + X) / 2, (Yz - X) / 2
        a, c = tile.canon(u, v)
        d = solid.dist((a * TW, c * TW, z[ii] * ZW))
        out = d > 0.05
        live[ii[out]] = False
        z[ii[~out]] -= step
    return z - step


def true_zv(z):
    z0, s = STRETCH
    return np.where(z > z0, z0 + (z - z0) * s, z)


GLAZING = (188, 206, 214)


_FP = None


def footprint(s):
    """Share of the tile's ground plan a solid covers at any height: roofs and
    slabs are broad, arches, ribs, trusses, columns, fascias and walls thin."""
    global _FP
    if _FP is None:
        g = (np.arange(32) + 0.5) / 32
        a, c, z = np.meshgrid(g, g, np.arange(0.0, ZMAX, 1.5), indexing="ij")
        _FP = (a * TW, c * TW, z * ZW)
    d = s.dist(_FP)
    return float((d.min(axis=2) < 0).mean())


def rooflights(solids, tile, zmin=20.0, lo=0.26, hi=0.44, glass=0.6, min_area=0.05, tint=None):
    """Glaze every solid less clear than `glass` (except those marked
    `nocut`, the signs) where, seen from the game's camera, it lies
    over a vehicle standing on this or a neighbouring track: a point at real
    c and true height Z covers the ground at c - Z / 64, and a vehicle body
    (centre line c = 0.5 of each track tile, its window band 4..15 px) shows at
    w = c - Z / 64 in lo..hi, every whole tile (a bus in the near lane or a
    tram on its lower body: the model's own lo, hi). Only above zmin (true px), so
    walls and anything at the vehicles' height stay as drawn. The band follows
    the stretch, so a taller roof gets its rooflight further towards the
    viewer, like the hand-placed ones of the 1:1 halls. Only broad solids
    (footprint >= min_area of the tile) are glazed, so arches, ribs and
    walls keep their colour. `tint` replaces the glass colour, for a roof that
    should read as its own material (concrete, plants) and still show the bus."""
    s_ = STRETCH[1]
    g = np.hypot(1 / TW, s_ / (64 * ZW))       # |grad w| per world px
    mid, half = (lo + hi) / 2, (hi - lo) / 2

    def band(p, flip):
        x, y, z = p
        c = (1 - y / TW) if flip else y / TW
        Z = true_zv(z / ZW)
        w = c - Z / 64
        dw = np.abs(np.mod(w - mid + 0.5, 1.0) - 0.5) - half
        return np.maximum(dw / g, (zmin - Z) * ZW / s_)
    out = []
    for s in solids:
        if (s.glass >= glass or s.lit is not None or getattr(s, "ground", False) or getattr(s, "nocut", False)
                or footprint(s) < min_area):
            out.append(s)
            continue
        flip = bool(tile.near) != bool(s.mirror)
        fn = s.fn
        opaque = Solid(lambda p, fn=fn, flip=flip: np.maximum(fn(p), -band(p, flip)), s.color, s.part, s.glass, s.mat,
                       s.snow, None, s.mirror)
        glazed = Solid(lambda p, fn=fn, flip=flip: np.maximum(fn(p), band(p, flip)), tint or GLAZING, s.part, glass,
                       None, False, None, s.mirror)
        out += [opaque, glazed]
    return out


def render(solids, tile, part, snow=False, seed=7, glaze=None, probe=None):
    """One image of the given part ('back' | 'front'): (RGBA float, lit mask).

    back: the back solids alone. front: every solid takes part in occlusion;
    a pixel belongs to the front image when its first hit is a front solid.
    Through front glass the ray goes on; the next front surface adds its colour,
    a back surface ends the ray (what lies behind it, including the vehicle on
    the tile, shows through the remaining alpha in the game).

    probe: a height per pixel of the picture (-1: none), for something set on it
    afterwards. Then the result is (picture, colour, share) with what lies
    nearer to the viewer than that height: its colour, already weighted, and the
    share of light it lets through."""
    n1, n2 = noise(seed), noise(seed + 1)
    casters = [s for s in solids if not getattr(s, "ground", False)]
    if glaze is not None:
        solids = rooflights(solids, tile, **glaze)
    scene = [s for s in solids if s.part == "back"] if part == "back" else list(solids)
    if not scene or (part == "front" and not any(s.part == "front" for s in scene)):
        return None
    active = np.ones(SX.size, bool)
    acc = np.zeros((SX.size, 3))
    trans = np.ones(SX.size)
    covered = np.zeros(SX.size, bool)
    litpx = np.zeros(SX.size, bool)
    z_start = np.full(SX.size, ZMAX)
    if probe is not None:
        zp = np.repeat(np.repeat(probe, SS, 0), SS, 1).ravel()
        pacc, ptrans, todo = np.zeros((SX.size, 3)), np.ones(SX.size), zp >= 0
    for layer in range(6):
        hit, z, sidx = march(scene, tile, active, z_start=z_start)
        if probe is not None:
            free = todo & active & ~(hit & (z > zp))          # nothing (more) stands before it
            pacc[free], ptrans[free], todo = acc[free], trans[free], todo & ~free
            if part == "front":
                blind = todo & hit & ~np.array([s.part == "front" for s in scene], bool)[sidx]
                ptrans[blind], todo = 0.0, todo & ~blind
        ii = np.nonzero(hit)[0]
        if ii.size == 0:
            break
        z_i, s_i = z[ii], sidx[ii]
        if part == "front":
            is_front = np.array([scene[k].part == "front" for k in s_i], bool)
            ii, z_i, s_i = ii[is_front], z_i[is_front], s_i[is_front]
            if ii.size == 0:
                break
        col, alpha, lit = shade_hits(scene, tile, ii, z_i, s_i, snow, n1, n2, casters=casters)
        acc[ii] += trans[ii, None] * alpha[:, None] * col
        litpx[ii] |= lit & (trans[ii] > 0.99)
        covered[ii] = True
        trans[ii] *= (1 - alpha)
        # rays through glass go on from where they leave that pane
        through = alpha < 0.999
        active = np.zeros(SX.size, bool)
        z_start = np.full(SX.size, ZMAX)
        for k in np.unique(s_i[through]):
            sel = through & (s_i == k)
            rays = ii[sel]
            z_start[rays] = exit_solid(scene[k], tile, rays, z_i[sel])
            active[rays] = True
    opacity = 1 - trans
    rgb = np.where(opacity[:, None] > 0, acc / np.maximum(opacity, 1e-6)[:, None], 0)
    out = np.zeros((TILE * SS * TILE * SS, 4))
    out[:, :3] = rgb
    out[:, 3] = np.where(covered, opacity, 0)
    if probe is None:
        return downsample(out, litpx)
    ptrans[todo] = 0.0

    def mean(v):
        return v.reshape(TILE, SS, TILE, SS, -1).mean(axis=(1, 3))
    return downsample(out, litpx), mean(pacc), mean(ptrans)[..., 0]


def downsample(out, litpx):
    n = TILE
    o = out.reshape(n, SS, n, SS, 4)
    al = o[..., 3]
    cnt = (al > 0).sum(axis=(1, 3))
    cov = cnt * 2 >= SS * SS
    w = al
    tot = (o[..., :3] * w[..., None]).sum(axis=(1, 3))
    wsum = w.sum(axis=(1, 3))
    rgb = np.where(wsum[..., None] > 0, tot / np.maximum(wsum, 1e-6)[..., None], 0)
    alpha = np.where(cnt > 0, wsum / np.maximum(cnt, 1), 0)
    lit = litpx.reshape(n, SS, n, SS).sum(axis=(1, 3)) * 2 >= SS * SS
    img = np.zeros((n, n, 4))
    img[..., :3] = rgb
    img[..., 3] = np.where(cov, alpha, 0)
    return img, lit


def edge_darken(img, step=26.0, factor=0.86):
    """pak128 pixel-art edges: an opaque pixel next to a clearly brighter one
    (a material or face boundary inside the image) is darkened a step, as in
    the `edges` of the old train renderer's polish. Outer silhouettes are left alone,
    so tiles still join without seams."""
    out = img.copy()
    opaque = img[..., 3] >= 0.97
    L = img[..., :3] @ np.array([0.299, 0.587, 0.114])
    fac = np.ones(L.shape)
    for dy, dx in ((-1, 0), (0, -1), (1, 0), (0, 1)):
        nb = np.roll(np.roll(L, dy, 0), dx, 1)
        nbo = np.roll(np.roll(opaque, dy, 0), dx, 1)
        fac = np.where(opaque & nbo & ((nb - L) > step), factor, fac)
    out[..., :3] = img[..., :3] * fac[..., None]
    return out


def to_image(res, lit_snap=True):
    """(img float RGBA, lit mask) -> PIL RGBA: opaque pixels exact RGB, special
    colours nudged off unless the pixel is a lit special; alpha quantised to
    makeobj's 32 steps; fully clear pixels transparent."""
    from PIL import Image
    img, lit = res
    img = edge_darken(img)
    a = img[..., 3]
    q = np.clip(np.rint(img[..., :3]), 0, 255).astype(np.int32)
    val = (q[..., 0] << 16) | (q[..., 1] << 8) | q[..., 2]
    bad = np.isin(val, list(SPECIALS)) & ~(lit & np.isin(val, list(LIT)))
    q[..., 2] = np.where(bad, np.where(q[..., 2] > 0, q[..., 2] - 1, 1), q[..., 2])
    alpha = np.where(a >= 0.97, 255, np.round(a * 31) * 8)
    alpha = np.where(a < 0.04, 0, alpha)
    out = np.zeros((TILE, TILE, 4), np.uint8)
    out[..., :3] = q
    out[..., 3] = alpha
    out[out[..., 3] == 0] = (*KEY, 0)
    return Image.fromarray(out, "RGBA")


def sd_capsule(p, p0, p1, r):
    """Segment from p0 to p1 ((a, c, z) in tile units / screen px), radius r world px."""
    x, y, z = p
    ax, ay, az = p0[0] * TW, p0[1] * TW, p0[2] * ZW
    bx, by, bz = p1[0] * TW, p1[1] * TW, p1[2] * ZW
    px, py, pz = x - ax, y - ay, z - az
    dx, dy, dz = bx - ax, by - ay, bz - az
    h = np.clip((px * dx + py * dy + pz * dz) / max(dx * dx + dy * dy + dz * dz, 1e-9), 0, 1)
    return np.sqrt((px - dx * h) ** 2 + (py - dy * h) ** 2 + (pz - dz * h) ** 2) - r


def sd_profile(p, a0, a1, c0, c1, z_fn, thick):
    """A roof shell over a0..a1 x c0..c1 whose underside follows z_fn(c) (px)
    across the track and is the same along it: the exact 2-D distance to the
    curve is replaced by the vertical one scaled by the slope, which is safe
    for marching."""
    x, y, z = p
    a, c = x / TW, y / TW
    cc = np.clip(c, c0, c1)
    zl = z_fn(cc) * ZW
    eps = 1e-3
    slope = (z_fn(np.clip(cc + eps, c0, c1)) - z_fn(np.clip(cc - eps, c0, c1))) * ZW / (2 * eps * TW)
    k = np.sqrt(1 + slope ** 2)
    dz = np.maximum(zl - z, z - zl - thick * ZW) / k
    da = np.maximum(a0 * TW - x, x - a1 * TW)
    dc = np.maximum(c0 * TW - y, y - c1 * TW)
    return np.maximum(np.maximum(da, dc), dz)

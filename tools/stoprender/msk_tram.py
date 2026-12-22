"""The tram stops of Ostrava (group StationsMSK, tram_track): a post, a shelter or none, and a ground, in the new
anthracite style of the DPO (since 2021) and the older yellow and blue one. 8-layout objects for one side: L the far
one (north or west of the track), P the near one.

After the list of the Moravskoslezský timetable session of 2026-12-23 (stops_ostrava_tram.md, kinds 1-8) and Wikimedia Commons
photographs named per part.

Grounds: `island` between the track and the traffic lane, with a railing; `street`, the pavement at the kerb, for tracks
laid in a road, where the game's cars would drive over an island; `fast`, the wide platforms of the fast tracks with a railing between
the tracks; `village`, the strip beside the single track of line 5. The post stands only on the tile where the platform's head is: where
the front door of a tram running on the right stops.
"""
from __future__ import annotations

import copy

import numpy as np

import bus
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_profile
from metro import ends, noisy, side
from pak_road import INK, SIGNW, arched_shelter, nocut

EDGE = 0.385                       # platform edge, 0.115 from the track axis as in tram.py
ANTH, YELLOW, BLUE = (62, 66, 72), (236, 176, 40), (36, 104, 186)
HEAD, NAVY, RED = (30, 92, 190), (28, 48, 104), (190, 66, 58)
GLASS = (196, 212, 214)


def bx(tile, lo, hi, col=None, mat=None, glass=0.0, snow=False):
    return Solid(lambda p: sd_box(p, lo, hi), col or (160, 160, 160), side(tile), glass, mat, snow)


def shifted(solids, dc):
    """the solids moved by dc across the track (the shelters of pak_road.py stand at a kerb)"""
    out = []
    for s in solids:
        def mat(ctx, m=s.mat):
            q = copy.copy(ctx)
            q.c = ctx.c - dc
            return m(q)
        n = Solid(lambda p, f=s.fn: f((p[0], p[1] - dc * TW, p[2])), s.color, s.part, s.glass, None if s.mat is None else mat, s.snow, s.lit, s.mirror)
        out.append(n)
    return out


# ----------------------------------------------------------------- grounds
def _slab(tile, c0, c1, z, base, joints, line, kerb=(206, 202, 192), back=True):
    a0, a1 = ends(tile, 0.02)

    def mat(ctx):
        out = noisy(base, ctx, 9)
        if joints:
            j = (np.mod(ctx.a, 0.028) < 0.004) | (np.mod(ctx.c, 0.028) < 0.004)
            out = np.where(j[:, None], out - 14, out)
        d = c1 - ctx.c
        out = np.where(((d > 0.018) & (d < 0.044))[:, None], noisy(line, ctx, 12), out)
        k = (d < 0.016) | (back & (ctx.c - c0 < 0.010)) | (tile.end_a0 & (ctx.a - a0 < 0.010)) | (tile.end_a1 & (a1 - ctx.a < 0.010))
        return np.where(k[:, None], np.array(kerb, float), out)
    return Solid(lambda p: sd_box(p, (a0, c0, -1), (a1, c1, z)), mat=mat, part=side(tile))


def railing(tile, c, col, z=4.4, rails=2, bars=False):
    """along the platform's back: posts and two thin rails (the real third one would close it to a wall at this size); bars: one field with
    upright bars and a wooden rail to lean on"""
    a0, a1 = ends(tile, 0.03)
    S = [bx(tile, (a0, c - 0.0018, zz - 0.17), (a1, c + 0.0018, zz + 0.17), col) for zz in np.linspace(z, 1.2 + (z - 1.2) / rails, rails)]
    k = 0
    while k / 8 <= 1:
        a = k / 8
        if a0 - 1e-6 <= a <= a1 + 1e-6:
            S.append(bx(tile, (a - 0.003, c - 0.003, 0), (a + 0.003, c + 0.003, z + 0.2), col))
        k += 1
    if bars:
        for a in np.arange(0.39, 0.61, 0.030):
            S.append(bx(tile, (a - 0.0014, c - 0.0014, 1.6), (a + 0.0014, c + 0.0014, z), col))
        S.append(bx(tile, (0.375, c + 0.002, z - 0.1), (0.625, c + 0.008, z + 0.5), (150, 100, 62)))
    return nocut(S)


def middle_rail(tile, col):
    """the railing between two tracks, drawn by the far tile only"""
    if tile.near:
        return []
    a0, a1 = ends(tile, 0.0)
    S = [Solid(lambda p, z=z: sd_box(p, (a0, 0.992, z - 0.3), (a1, 0.998, z + 0.3)), col, part="front", snow=False) for z in (3.0, 4.6)]
    for k in range(9):
        S.append(Solid(lambda p, a=k / 8: sd_box(p, (a - 0.004, 0.990, 0), (a + 0.004, 0.998, 4.9)), col, part="front", snow=False))
    return nocut(S)


GROUNDS = {
    # ground -> (style -> solids), the back edge for shelters, the post's place across the track, platform height
    "island": (lambda t, new: [_slab(t, 0.165, EDGE, 1.2, (170, 158, 148) if new else (160, 160, 158), True, RED)]
               + railing(t, 0.171, ANTH if new else BLUE, bars=new), 0.176, 0.300),
    "street": (lambda t, new: [_slab(t, 0.0, bus.KERB, 1.0, (172, 166, 158) if new else (104, 104, 106), new, RED, back=False)], 0.0, 0.118),
    "fast": (lambda t, new: [_slab(t, 0.085, EDGE, 1.2, (170, 168, 164) if new else (118, 118, 120), new, RED)]
             + middle_rail(t, (150, 154, 158) if new else YELLOW), 0.100, 0.290),
    "village": (lambda t, new: [_slab(t, 0.180, EDGE, 0.9, (126, 126, 128) if new else (108, 108, 110), False, (204, 78, 52), kerb=(180, 178, 172))], 0.120, 0.270),
}


# ----------------------------------------------------------------- posts
def _head_end(tile):
    """where a tram on the right-hand track has its front: the south end on the west side of a north-south track, the west end on the
    north side of an east-west one, and the other way round on the near side"""
    at_a1 = (tile.orient == 0) != bool(tile.near)
    if at_a1:
        return 0.90 if tile.end_a1 else None
    return 0.10 if tile.end_a0 else None


def tram_square(ctx, out, c, z, r, w):
    """the blue tram stop square: white field, the black tram seen from the front"""
    s, dz = ctx.c - c, ctx.z - z
    out = np.where(((np.abs(s) < w) & (np.abs(dz) < r))[:, None], np.array(HEAD, float), out)
    out = np.where(((np.abs(s) < w * 0.66) & (np.abs(dz) < r * 0.70))[:, None], np.array(SIGNW, float), out)
    return np.where(((np.abs(s) < w * 0.30) & (np.abs(dz) < r * 0.46))[:, None], np.array(INK, float), out)


def flag_post(tile, c):
    """The new post: two dark uprights, the tall one with the blue flag, tram sign over the name in white, a white timetable panel between
    them (photos Ostrava tram 2026 03, 06, 13)"""
    a = _head_end(tile)
    if a is None:
        return []
    w = 0.052

    def flag(ctx):
        out = np.tile(np.array(HEAD, float), (ctx.z.size, 1))
        out = tram_square(ctx, out, c - w / 2 - 0.004, 13.6, 1.35, w * 0.44)
        s = ctx.c - (c - w / 2 - 0.004)
        out = np.where(((np.abs(ctx.z - 11.5) < 0.30) & (np.abs(s) < w * 0.40))[:, None], np.array(SIGNW, float), out)
        return np.where(((np.abs(ctx.z - 10.6) < 0.22) & (np.abs(s) < w * 0.32) & (np.mod(ctx.c, 0.010) < 0.006))[:, None], np.array((210, 222, 240), float), out)

    def panel(ctx):
        out = np.tile(np.array((236, 238, 236), float), (ctx.z.size, 1))
        out = np.where((np.mod(ctx.z, 0.9) < 0.3)[:, None], np.array((190, 194, 198), float), out)
        return np.where((ctx.z > 7.0)[:, None], np.array((236, 200, 70), float), out)
    return nocut([bx(tile, (a - 0.006, c - 0.006, 0), (a + 0.006, c + 0.006, 15.2), ANTH), bx(tile, (a - 0.005, c - w - 0.004, 0), (a + 0.005, c - w + 0.006, 7.8), ANTH),
                  bx(tile, (a - 0.005, c - w - 0.006, 9.8), (a + 0.005, c - 0.002, 15.3), mat=flag), bx(tile, (a - 0.004, c - w + 0.004, 3.8), (a + 0.004, c - 0.004, 7.6), mat=panel)])


def bottle_post(tile, c):
    """The older post: a yellow tube that opens like a fork into a narrow frame with a rounded top, in it the tram sign, the name on a
    blue strip and the lines on a white one; a timetable case at chest height (photo Ostrava, Nová Ves, vodárna, zastávky)"""
    a = _head_end(tile)
    if a is None:
        return []
    h = 0.026
    cc = c - 0.020

    def face(ctx):
        out = np.tile(np.array((244, 244, 240), float), (ctx.z.size, 1))
        out = tram_square(ctx, out, cc, 13.0, 1.4, h - 0.004)
        out = np.where((np.abs(ctx.z - 11.0) < 0.42)[:, None], np.array(HEAD, float), out)
        return np.where(((np.abs(ctx.z - 10.1) < 0.22) & (np.mod(ctx.c, 0.010) < 0.006))[:, None], np.array(INK, float), out)

    def tube(p0, p1, r=0.55):
        return Solid(lambda p: sd_capsule(p, p0, p1, r), YELLOW, side(tile), snow=False)

    def case(ctx):
        rim = (np.abs(ctx.c - cc) > 0.017) | (np.abs(ctx.z - 5.3) > 1.7)
        return np.where(rim[:, None], np.array(YELLOW, float), np.where((np.mod(ctx.z, 0.9) < 0.3)[:, None], np.array((196, 198, 198), float), np.array((238, 240, 238), float)))
    S = [tube((a, cc, 0), (a, cc, 7.4), 0.75), bx(tile, (a - 0.003, cc - h, 9.7), (a + 0.003, cc + h, 14.6), mat=face), bx(tile, (a - 0.006, cc - 0.022, 3.2), (a + 0.006, cc + 0.022, 7.4), mat=case)]
    for s in (-1, 1):
        S += [tube((a, cc, 7.2), (a, cc + s * h, 9.4)), tube((a, cc + s * h, 9.4), (a, cc + s * h, 14.2)), tube((a, cc + s * h, 14.2), (a, cc + s * 0.012, 15.3))]
    S.append(tube((a, cc - 0.012, 15.3), (a, cc + 0.012, 15.3)))
    return nocut(S)


# ----------------------------------------------------------------- shelters
B0, B1 = 0.27, 0.73


def _open(tile):
    a0, a1 = ends(tile, 0.02)
    return a0 <= B0 - 0.02 and B1 + 0.02 <= a1


def stepped(tile, cb):
    """The new shelter: thin anthracite posts, clear glass, one flat pane of roof per bay, each tilted up to the track and stepped a little
    above the last, a dark band with the stop's name in white, a brown bench, a lit poster case as the end wall (photo Ostrava-Vítkovice (GM-00-178);
    the operator's magazine 2/2026 as described in the list)"""
    if not _open(tile):
        return []
    S, n, cf = [], 5, cb + 0.112
    w = (B1 - B0) / n
    for k in range(n):
        x0, x1 = B0 + k * w, B0 + (k + 1) * w

        def rz(c, k=k):
            return 10.4 + 0.42 * k + 2.0 * np.clip((c - cb) / (cf + 0.02 - cb), 0, 1)

        def pane(ctx, x0=x0, x1=x1):
            rim = (ctx.a - x0 < 0.007) | (x1 - ctx.a < 0.007) | (np.abs(ctx.c - cb) < 0.009) | (np.abs(ctx.c - cf - 0.02) < 0.010)
            up = ctx.n[:, 2] > 0.3
            out = np.where(up[:, None], np.array((198, 206, 210), float), np.array((170, 176, 180), float))
            return np.where((rim | (np.abs(ctx.n[:, 2]) < 0.3))[:, None], np.array(ANTH, float), out)
        S.append(Solid(lambda p, x0=x0, x1=x1, rz=rz: sd_profile(p, x0, x1, cb - 0.004, cf + 0.02, rz, 0.75), mat=pane, part=side(tile)))
        S.append(bx(tile, (x0 - 0.004, cb - 0.004, 1), (x0 + 0.004, cb + 0.004, 10.4 + 0.42 * k), ANTH))
    S.append(bx(tile, (B1 - 0.004, cb - 0.004, 1), (B1 + 0.004, cb + 0.004, 12.2), ANTH))
    for a in (B0, B1):
        S.append(bx(tile, (a - 0.004, cf - 0.004, 1), (a + 0.004, cf + 0.004, 12.0), ANTH))

    def band(ctx):
        txt = (np.abs(ctx.z - 9.5) < 0.34) & (np.abs(ctx.a - 0.42) < 0.085) & (np.mod(ctx.a, 0.013) < 0.009)
        return np.where(txt[:, None], np.array((244, 244, 244), float), np.array((44, 48, 54), float))

    def ad(ctx):
        pic = (ctx.z > 2.6) & (ctx.z < 8.8) & (np.abs(ctx.n[:, 0]) > 0.6) & (ctx.c > cb + 0.012) & (ctx.c < cf - 0.012)
        out = np.where(pic[:, None], np.array((232, 234, 236), float), np.array(ANTH, float))
        return np.where((pic & (np.abs(ctx.z - 6.4) < 1.4))[:, None], np.array((0, 156, 200), float), out)
    S += [bx(tile, (B0, cb - 0.003, 8.6), (B1, cb + 0.003, 10.4), mat=band), bx(tile, (B0, cb - 0.002, 1.8), (B1, cb + 0.002, 8.6), GLASS, glass=0.62),
          bx(tile, (B0 - 0.002, cb, 1.8), (B0 + 0.002, cf, 9.6), GLASS, glass=0.62), bx(tile, (B1 - 0.007, cb, 1.6), (B1 + 0.007, cf, 9.6), mat=ad),
          bx(tile, (B0 + 0.06, cb + 0.010, 3.2), (B1 - 0.10, cb + 0.036, 3.8), (158, 98, 58)), bx(tile, (B0 + 0.06, cb + 0.004, 4.6), (B1 - 0.10, cb + 0.009, 5.8), (158, 98, 58))]
    return nocut(S)


def arches(tile, cb):
    """The older shelter: strong blue square tubes, clear glass, a row of small milky barrel vaults, the stop's name on a dark blue board under
    the roof (photo Ostrava, 294)"""
    S = arched_shelter(tile, BLUE, b0=B0, bays=4, w=(B1 - B0) / 4, sheet=(228, 232, 226), poster=True, bench=(78, 72, 70))
    if not S:
        return []

    def name(ctx):
        txt = (np.abs(ctx.z - 9.0) < 0.36) & (np.abs(ctx.a - 0.44) < 0.075) & (np.mod(ctx.a, 0.014) < 0.009)
        return np.where(txt[:, None], np.array((240, 240, 240), float), np.array(NAVY, float))
    S.append(bx(tile, (0.35, 0.128, 8.1), (0.53, 0.134, 9.9), mat=name))
    return nocut(shifted(S, cb - 0.022))


def grey_hut(tile, cb):
    """Horní Lhota: a light grey hut open to the track, its back a dark perforated sheet with the name on it, the roof plate rising to the track, a brown
    bench (photo Ostrava tram 2026 13)"""
    if not _open(tile):
        return []
    b0, b1, cf = 0.34, 0.66, cb + 0.105
    pale = (206, 210, 210)

    def rz(c):
        return 9.6 + 1.5 * np.clip((c - cb) / 0.12, 0, 1)

    def back(ctx):
        out = noisy((74, 78, 84), ctx, 5)
        out = np.where(((np.mod(ctx.a, 0.012) < 0.005) & (np.mod(ctx.z, 0.9) < 0.4))[:, None], out + 24, out)
        out = np.where(((np.abs(ctx.z - 8.2) < 0.36) & (np.abs(ctx.a - 0.5) < 0.07) & (np.mod(ctx.a, 0.013) < 0.009))[:, None], np.array((240, 240, 240), float), out)
        return np.where((ctx.c < cb + 0.004)[:, None], noisy(pale, ctx, 5), out)
    S = [bx(tile, (b0, cb, 0), (b1, cb + 0.012, 9.8), mat=back), Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, cb - 0.006, cf + 0.016, rz, 1.0), (222, 226, 226), part=side(tile)),
         bx(tile, (b0 + 0.02, cb + 0.016, 2.8), (b1 - 0.02, cb + 0.042, 3.4), (150, 92, 56))]
    for a in (b0 + 0.007, b1 - 0.007):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.007, a + 0.007, cb, cf, lambda c: 0 * c, 10.2), pale, part=side(tile), snow=False))
    return nocut(S)


def timber_hut(tile, cb):
    """Dolní Lhota: a dark timber hut under a broad hipped roof with the name on its ridge board (photo DolniLhota OV-2006-12-29-ZastavkaTramvaji)"""
    if not _open(tile):
        return []
    b0, b1, cf = 0.36, 0.64, cb + 0.105
    cm = (cb + cf) / 2

    def rz(c):
        return 13.4 - 4.4 * np.abs(c - cm) / 0.082

    def hip(p):
        a, z = p[0] / TW, p[2] / ZW
        d = sd_profile(p, b0 - 0.045, b1 + 0.045, cm - 0.082, cm + 0.082, rz, 1.0)
        k = np.minimum(a - (b0 - 0.045), (b1 + 0.045) - a)
        return np.maximum(d, (z - (9.6 + 44.0 * np.clip(k, 0, 1))) * ZW * 0.6)

    def shingle(ctx):
        out = noisy((124, 82, 60), ctx, 12)
        return np.where((np.mod(ctx.z, 0.9) < 0.3)[:, None], out - 22, out)

    def planks(ctx):
        out = noisy((112, 72, 48), ctx, 10)
        return np.where((np.mod(ctx.a + ctx.c, 0.016) < 0.004)[:, None], out - 20, out)

    def name(ctx):
        txt = (np.abs(ctx.z - 12.9) < 0.4) & (np.mod(ctx.a, 0.013) < 0.009) & (np.abs(ctx.a - 0.5) < 0.06)
        return np.where(txt[:, None], np.array((238, 206, 96), float), np.array((84, 54, 38), float))
    S = [bx(tile, (b0, cb, 0), (b1, cb + 0.012, 9.6), mat=planks), Solid(hip, mat=shingle, part=side(tile)), bx(tile, (b0 + 0.02, cb + 0.016, 2.8), (b1 - 0.02, cb + 0.040, 3.4), (146, 98, 62)),
         bx(tile, (0.425, cm + 0.022, 11.9), (0.575, cm + 0.030, 13.9), mat=name)]
    for a in (b0 + 0.006, b1 - 0.006):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.007, a + 0.007, cb, cf, lambda c: 0 * c, 6.4), mat=planks, part=side(tile), snow=False))
        S.append(bx(tile, (a - 0.006, cf - 0.008, 0), (a + 0.006, cf + 0.002, 9.6), mat=planks))
    return nocut(S)


def stop(ground, new, shelter=None):
    def model(tile):
        make, cb, cp = GROUNDS[ground]
        S = make(tile, new)
        if shelter is not None:
            S += shelter(tile, cb + 0.012)
        return S + (flag_post if new else bottle_post)(tile, cp)
    model.rooflights = {"lo": 0.30, "hi": 0.45, "zmin": 16.0} if ground != "street" else {"lo": 0.28, "hi": 0.45, "zmin": 16.0}
    if ground == "street":
        model.road = True
    return model


MODELS = {}
for _g in GROUNDS:
    for _new in (True, False):
        _k = f"ostr_{_g}_{'new' if _new else 'old'}"
        MODELS[_k] = stop(_g, _new)
        MODELS[_k + "_shelter"] = stop(_g, _new, (grey_hut if _new else timber_hut) if _g == "village" else (stepped if _new else arches))

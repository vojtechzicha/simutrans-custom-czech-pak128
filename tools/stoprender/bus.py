"""Prague bus terminals with a stand canopy of their own, as road stops.

Each object is an 8-layout road stop drawn for one kerb, like the pak128.cs
road stops _L / _P (the engine drops layout bit 8 for 8-layout stops, so the
side is fixed per object): gen_stops.py renders the far side for side "L"
and mirrors it to the near side for "P". The canonical frame is core.py's:
the stand platform on the far side, small c.

Road geometry (pak128.cs city road): asphalt +-0.335 tile across the centre
line (c 0.165 .. 0.835), lane centres +-0.135 (the far lane at c 0.365), a
bus about 0.13 wide (c 0.30 .. 0.43 in the far lane). The platform fills the
kerb strip c 0 .. 0.165 and the canopies reach at most c 0.24, short of the
bus, so a bus standing at the stop always shows in full on an L tile and
mostly on a P tile, where the canopy stands in front of it.

Everything of the stand is on the platform side, so its part is side(tile):
behind the bus on an L tile, over it on a P tile. Road markings lie on the
asphalt under the bus and are always back.

Heights: canopies 13-18 px (3.5-4.5 m at 4 px/m); a bus is about 14 px.
"""
from __future__ import annotations

import numpy as np

import core
from core import Solid, TW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, hexrgb, noisy, side

KERB = 0.165          # asphalt edge
PLAT_Z = 2.0          # raised stand platform, px


def platform(tile, base, band=None, band_w=0.022, joints=0.03, a_gap=0.0):
    """The stand platform along the kerb with an optional coloured band along
    its kerb edge."""
    a0, a1 = ends(tile, a_gap)

    def mat(ctx):
        out = noisy(base, ctx, 8)
        j = (np.mod(ctx.a, joints) < 0.004) | (np.mod(ctx.c, joints) < 0.004)
        out = np.where(j[:, None], out - 16, out)
        if band is not None:
            b = ctx.c > KERB - band_w
            out = np.where(b[:, None], noisy(band, ctx, 6), out)
        kerb = ctx.c > KERB - 0.006
        return np.where(kerb[:, None], np.array((196, 196, 190), float), out)
    return Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, KERB, PLAT_Z)), mat=mat, part=side(tile))


def stop_marking(tile, color=(226, 186, 40)):
    """The yellow bus stop marking (V 11a) on the asphalt: a zigzag between two
    lines, over the whole stand lane from the kerb to the centre line."""
    c0, c1 = KERB + 0.015, 0.485

    def m(p):
        x, y, z = p
        a, c = x / TW, y / TW
        period = 1 / 4
        t = np.mod(a, period) / period
        zig = c0 + (c1 - c0) * np.abs(2 * t - 1)
        # distance to the zigzag measured across, scaled by its slope
        slope = 2 * (c1 - c0) / period
        d_zig = np.abs(c - zig) / np.sqrt(1 + slope ** 2)
        d_line = np.minimum(d_zig, np.minimum(np.abs(c - c0), np.abs(c - c1)))
        dz = np.abs(z - 0.42 / 0.866) - 0.15
        return np.maximum(d_line * TW - 0.5, dz)
    s = Solid(m, color, part="back", snow=False)
    s.ground = True
    return s


def setts(tile, c0=KERB, c1=0.31, color=(98, 98, 100)):
    """Granite setts paving the stand lane."""
    def mat(ctx):
        out = noisy(color, ctx, 22)
        j = (np.mod(ctx.a + (np.floor(ctx.c / 0.016) % 2) * 0.008, 0.016) < 0.003) | (np.mod(ctx.c, 0.016) < 0.003)
        return np.where(j[:, None], out - 26, out)
    s = Solid(lambda p: sd_box(p, (0, c0, -1), (1, c1, 0.25)), mat=mat, part="back", snow=False)
    s.ground = True
    return s


def every(tile, step, offset=0.0):
    """Positions along the tile at a regular spacing, inside the stop's a range."""
    a0, a1 = ends(tile, 0.02)
    out = []
    k = 0
    while True:
        a = offset + k * step
        if a > 1 + 1e-6:
            break
        if a0 - 1e-6 <= a <= a1 + 1e-6:
            out.append(a)
        k += 1
    return out


PID_RED = hexrgb(0xD7262E)
PID_BLUE = hexrgb(0x1F4FA0)
EDGE = 0.142          # outer edge of every canopy: over the platform, short of the kerb
SIGN_C = 0.159        # the označník stands on the kerb, in front of the canopy (head clear of EDGE)


def oznacnik(tile, a, c=SIGN_C):
    """The PID bus stop sign (označník) in the colours of the pak128.cs one
    (Zast._BUS_TSK_(novy_IS)): a red pole with white panels under the blue
    square head with a white rim and the white bus. It stands on the kerb in
    front of the canopy edge, 13.6 px (3.4 m) tall, the height of the real
    sign, so it never runs into a roof."""
    sp = side(tile)
    ha, hc = 0.034, 0.013          # wider than the real sign, like the native one; head stays clear of EDGE

    def pole(ctx):
        z = ctx.z
        out = np.tile(np.array(PID_RED, float), (z.size, 1))
        white = ((z > 3.5) & (z < 5.5)) | ((z > 6.5) & (z < 9.2))
        return np.where(white[:, None], np.array((240, 240, 238), float), out)
    S = [Solid(lambda p: sd_box(p, (a - ha, c - hc, 0), (a + ha, c + hc, 10.4)), mat=pole, part=sp, snow=False)]

    def head(ctx):
        z = ctx.z
        rim = (z < 10.9) | (z > 13.1)
        out = np.where(rim[:, None], np.array((240, 240, 240), float), np.array(PID_BLUE, float))
        bus = np.abs(z - 12.0) < 0.55
        return np.where((bus & ~rim)[:, None], np.array((240, 240, 240), float), out)
    S.append(Solid(lambda p: sd_box(p, (a - ha - 0.003, c - hc - 0.002, 10.4), (a + ha + 0.003, c + hc + 0.002, 13.6)),
                   mat=head, part=sp, snow=False))
    for s in S:
        s.nocut = True          # never glazed (core.rooflights)
    return S


def furniture(tile, bench=(150, 104, 60), legs=(70, 72, 76)):
    """A bench and a PID bin under the canopy."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = []
    if a0 <= 0.62 <= a1:
        S.append(Solid(lambda p: sd_box(p, (0.55, 0.05, PLAT_Z + 1.4), (0.69, 0.075, PLAT_Z + 2.0)), bench, part=sp))
        S.append(Solid(lambda p: sd_box(p, (0.55, 0.05, PLAT_Z + 2.0), (0.69, 0.056, PLAT_Z + 3.4)), bench, part=sp))
        for al in (0.565, 0.675):
            S.append(Solid(lambda p, al=al: sd_box(p, (al - 0.004, 0.055, PLAT_Z), (al + 0.004, 0.07, PLAT_Z + 1.4)),
                           legs, part=sp, snow=False))
    if a0 <= 0.38 <= a1:
        S.append(Solid(lambda p: sd_cyl_z(p, 0.38, 0.1, 0.009, PLAT_Z, PLAT_Z + 3.6), (70, 98, 74), part=sp))
    return S


def signs(tile, c=SIGN_C):
    """One označník per tile, near its start, inside the stop, plus the
    stand's bench and bin."""
    a0, a1 = ends(tile, 0.02)
    out = oznacnik(tile, 0.2, c) if a0 <= 0.2 <= a1 else []
    return out + furniture(tile)


# ----------------------------------------------------------------- Letňany
LETNANY = dict(red=hexrgb(0xC0322B), silver=hexrgb(0xB4B9BE), teal=hexrgb(0x3E7F9A), blue=hexrgb(0x2F52B5),
               ochre=hexrgb(0xC9A86A), band=hexrgb(0xA3473A), glass=(206, 226, 232))


def letnany(tile, o=LETNANY):
    """The 2008 terminal at metro Letňany: a glass roof on a red steel purlin
    grid and paired silver tube columns; at the back a cage of bent silver
    tubes, glazed teal, curving over into the roof; blue triangular trusses
    above; ochre pavers with a red strip along the kerb, setts in the lane."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    roof = 16.0
    S.append(platform(tile, o["ochre"], o["band"], joints=0.025))
    S.append(setts(tile))
    S.append(stop_marking(tile))

    def back_z(c):          # quarter barrel from the ground at c 0.01 to the roof at c 0.08
        t = np.clip((0.08 - c) / 0.07, 0, 1)
        return PLAT_Z + (roof - PLAT_Z) * np.sqrt(np.clip(1 - t ** 2, 0, 1))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.01, 0.08, back_z, 0.8), o["teal"], part=sp, glass=0.45, snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.08, roof), (a1, EDGE, roof + 0.8)), o["glass"], part=sp, glass=0.6, snow=False))
    for ar in every(tile, 1 / 12):       # bent silver tubes over the back
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, 0.01, 0.08, lambda c: back_z(c) + 0.5, 1.0),
                       o["silver"], part=sp, snow=False))
    for cc in (0.08, EDGE - 0.008):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.008, roof + 0.6), (a1, cc + 0.008, roof + 2.2)), o["red"], part=sp))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.006, 0.08, roof + 0.6), (ar + 0.006, EDGE, roof + 1.6)), o["red"], part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        for da in (-0.014, 0.014):
            S.append(Solid(lambda p, ar=ar, da=da: sd_cyl_z(p, ar + da, 0.118, 0.007, PLAT_Z, roof), o["silver"], part=sp))
    if a0 <= 0.5 <= a1:
        def truss(p):
            d = sd_capsule(p, (0.38, 0.11, roof + 2), (0.5, 0.11, roof + 9), 0.8)
            d = np.minimum(d, sd_capsule(p, (0.62, 0.11, roof + 2), (0.5, 0.11, roof + 9), 0.8))
            return np.minimum(d, sd_capsule(p, (0.38, 0.11, roof + 2), (0.62, 0.11, roof + 2), 0.8))
        S.append(Solid(truss, o["blue"], part=sp))
    S += signs(tile)
    return S


# ----------------------------------------------------------------- Opatov
OPATOV = dict(ochre=hexrgb(0xDFCB82), ochre_dark=hexrgb(0xB8A35C), slab=(170, 168, 160), under=(96, 94, 88),
              pave=(176, 174, 168), glass=(170, 196, 200))


def opatov(tile, o=OPATOV):
    """The 1980 terminal on the road bridge at Opatov: a long flat slab with a
    deep yellow-ochre fascia on yellow columns, glazed back wall in yellow
    mullions, and short yellow portal pylons on the roof with stays down to
    its edge."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    z0, z1 = 14.0, 17.5
    S.append(platform(tile, o["pave"]))
    S.append(stop_marking(tile))

    def slab_mat(ctx):
        up = ctx.n[:, 2] > 0.7
        down = ctx.n[:, 2] < -0.7
        out = np.where(up[:, None], noisy(o["slab"], ctx, 6), noisy(o["ochre"], ctx, 6))
        seam = (~up) & (np.abs(ctx.z - (z0 + z1) / 2) < 0.4)
        out = np.where(seam[:, None], np.array(o["ochre_dark"], float), out)
        return np.where(down[:, None], np.array(o["under"], float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, z0), (a1, EDGE, z1)), mat=slab_mat, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.01, 0.1, PLAT_Z), (ar + 0.01, 0.12, z0)), o["ochre"], part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.012, PLAT_Z), (a1, 0.02, z0)), o["glass"], part=sp, glass=0.55, snow=False))
    for ar in every(tile, 1 / 12):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.004, 0.01, PLAT_Z), (ar + 0.004, 0.022, z0)), o["ochre"], part=sp))
    if a0 <= 0.5 <= a1:
        top = z1 + 11

        def pylon(p):
            d = sd_box(p, (0.49, 0.02, z1), (0.51, 0.04, top))
            d = np.minimum(d, sd_box(p, (0.49, 0.11, z1), (0.51, 0.13, top)))
            return np.minimum(d, sd_box(p, (0.49, 0.02, top - 1.6), (0.51, 0.13, top)))
        S.append(Solid(pylon, o["ochre"], part=sp))

        def stays(p):
            d = 1e9
            for cc in (0.03, 0.12):
                for ae in (0.12, 0.88):
                    d = np.minimum(d, sd_capsule(p, (0.5, cc, top - 0.8), (ae, cc, z1), 0.3))
            return d
        S.append(Solid(stays, (200, 186, 110), part=sp, snow=False))
    S += signs(tile)
    return S


# ----------------------------------------------------------------- Na Knížecí
KNIZECI = dict(red=hexrgb(0xB0322A), fascia=hexrgb(0xA8A8A4), roof=(150, 150, 148), mesh=hexrgb(0x3A3A3A),
               pave=(170, 168, 164), glass=(176, 198, 204))


def na_knizeci(tile, o=KNIZECI):
    """The 1985 Smíchov terminal: flat roofs with a light grey panel fascia on
    paired brick-red steel posts, a red diagonal beam grid under the roof and
    glazed back walls in red frames."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    z0, z1 = 13.0, 15.5
    S.append(platform(tile, o["pave"]))
    S.append(stop_marking(tile))

    def roof_mat(ctx):
        up = ctx.n[:, 2] > 0.7
        out = np.where(up[:, None], noisy(o["roof"], ctx, 5), noisy(o["fascia"], ctx, 10))
        speck = (~up) & (ctx.n1 > 0.85)
        return np.where(speck[:, None], out - 30, out)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, z0), (a1, EDGE, z1)), mat=roof_mat, part=sp))

    def grid(p):
        x, y, z = p
        a, c = x / TW, y / TW
        k = np.mod(a + c, 0.12)
        d_diag = (np.minimum(k, 0.12 - k) - 0.006) * TW
        k2 = np.mod(a - c, 0.12)
        d_diag = np.minimum(d_diag, (np.minimum(k2, 0.12 - k2) - 0.006) * TW)
        return np.maximum(d_diag, sd_box(p, (a0, 0.005, z0 - 1.2), (a1, EDGE - 0.005, z0)))
    S.append(Solid(grid, o["red"], part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        for dc in (0.085, 0.12):
            S.append(Solid(lambda p, ar=ar, dc=dc: sd_box(p, (ar - 0.006, dc - 0.006, PLAT_Z), (ar + 0.006, dc + 0.006, z0)),
                           o["red"], part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.012, PLAT_Z), (a1, 0.02, z0)), o["glass"], part=sp, glass=0.55, snow=False))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.01, PLAT_Z), (ar + 0.005, 0.022, z0)), o["red"], part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.01, PLAT_Z + 4.5), (a1, 0.022, PLAT_Z + 5.3)), o["red"], part=sp))
    S += signs(tile)
    return S


# ----------------------------------------------------------------- Skalka
SKALKA = dict(post=hexrgb(0xB78A5A), beam=hexrgb(0x916C47), vault=(236, 238, 234), brick=hexrgb(0x6E3A2A),
              brick_j=hexrgb(0x8A5A48), pave=(168, 164, 158))


def skalka(tile, o=SKALKA):
    """The 1990 terminal at metro Skalka: a timber pergola of posts and beams
    in front of the dark red-brown brick vestibule, roofed with white
    translucent barrel strips laid side by side across it."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    zb = 13.0
    S.append(platform(tile, o["pave"]))
    S.append(stop_marking(tile))

    def brick(ctx):
        out = noisy(o["brick"], ctx, 10)
        row = np.floor(ctx.z / 1.2)
        j = (np.mod(ctx.z, 1.2) < 0.25) | (np.mod(ctx.a + (row % 2) * 0.01, 0.02) < 0.003)
        return np.where(j[:, None], np.array(o["brick_j"], float), out)
    # the vestibule's wall; on the near kerb only its foot, or it would hide the bus
    wall_z = 4.0 if tile.near else zb + 3
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 0), (a1, 0.03, wall_z)), mat=brick, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        for cc in (0.05, 0.125):
            S.append(Solid(lambda p, ar=ar, cc=cc: sd_box(p, (ar - 0.009, cc - 0.009, PLAT_Z), (ar + 0.009, cc + 0.009, zb)),
                           o["post"], part=sp))
    for cc in (0.05, 0.125):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.011, zb - 0.4), (a1, cc + 0.011, zb + 1.6)), o["beam"], part=sp))
    n = 8
    w = 1 / n

    def barrels(p):
        x, y, z = p
        a = x / TW
        k = np.floor(a / w)
        ac = (k + 0.5) * w
        r = w * 0.5 * TW
        d = np.hypot(x - ac * TW, np.maximum(z - (zb + 1.6) / 0.866, 0) * 1.0) - r
        d = np.maximum(d, (zb + 1.6) / 0.866 - z)
        dc = np.maximum(0.03 * TW - y, y - EDGE * TW)
        da = np.maximum(a0 * TW - x, x - a1 * TW)
        return np.maximum(np.maximum(np.abs(d + 0.4) - 0.4, dc), da)
    S.append(Solid(barrels, o["vault"], part=sp, glass=0.4, snow=False))
    S += signs(tile)
    return S


# ----------------------------------------------------------------- Nádraží Veleslavín
VELESLAVIN = dict(post=hexrgb(0xC8CCCF), stone=hexrgb(0x76736E), cage=(150, 152, 150), glass=(200, 220, 226),
                  pave=(176, 176, 172), red=hexrgb(0xC0392B))


def veleslavin(tile, o=VELESLAVIN):
    """The 2015 terminal at Nádraží Veleslavín: a glass lean-to sloping
    towards the road on slender light grey posts, backed by a tall gabion
    retaining wall of grey stone in wire cages."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S.append(platform(tile, o["pave"]))
    S.append(stop_marking(tile))

    def gabion(ctx):
        out = noisy(o["stone"], ctx, 34)
        cage = (np.mod(ctx.z, 4.0) < 0.35) | (np.mod(ctx.a, 0.06) < 0.004)
        return np.where(cage[:, None], np.array(o["cage"], float), out)
    # on the near kerb only the foot of the wall, or it would hide the bus
    wall_z = 4.4 if tile.near else 21
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 0), (a1, 0.035, wall_z)), mat=gabion, part=sp))

    def roof_z(c):
        return 16.5 - 3.0 * np.clip((c - 0.035) / (EDGE - 0.035), 0, 1)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.035, EDGE, roof_z, 0.7), o["glass"], part=sp, glass=0.62, snow=False))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.004, ar + 0.004, 0.035, EDGE, lambda c: roof_z(c) + 0.4, 0.9),
                       o["post"], part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, EDGE - 0.012, 12.9), (a1, EDGE, 14.1)), o["post"], part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.125, 0.006, PLAT_Z, 13.9), o["post"], part=sp))
    S += signs(tile)
    return S


# ----------------------------------------------------------------- Depo Hostivař
DEPO = dict(steel=hexrgb(0x909090), steel_d=(112, 112, 114), glass=(196, 216, 222), pave=(160, 160, 158),
            band=hexrgb(0xA8463C))


def depo_hostivar(tile, o=DEPO):
    """The 2006 terminal at metro Depo Hostivař: one row of round grey steel
    columns at the back with grey beams cantilevered over the stands, holes
    cut through them, carrying a slightly pitched glass roof; grey pavers with
    red bands."""
    S = []
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    zr = 15.0
    S.append(platform(tile, o["pave"], o["band"], band_w=0.012))
    S.append(stop_marking(tile))

    def roof_top(c):
        return zr + 1.6 - 1.6 * np.clip((c - 0.04) / (EDGE - 0.04), 0, 1)
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.035, 0.012, PLAT_Z, zr + 2), o["steel"], part=sp))

        def beam(p, ar=ar):
            x, y, z = p
            c = y / TW
            top = roof_top(c) / 0.866
            d = np.maximum(np.maximum(np.abs(x - ar * TW) - 0.4, np.maximum(0.02 * TW - y, y - EDGE * TW)),
                           np.maximum(z - top, (zr - 1.4) / 0.866 - z))
            for hc in (0.07, 0.11):
                hole = np.hypot(y - hc * TW, z - (zr - 0.2) / 0.866) - 0.9
                d = np.maximum(d, -hole)
            return d
        S.append(Solid(beam, o["steel_d"], part=sp))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.02, EDGE, roof_top, 0.7), o["glass"], part=sp, glass=0.62, snow=False))
    S += signs(tile)
    return S


def na_knizeci_both(tile):
    """Na Knížecí stands on both kerbs of one road tile, as the islands there
    serve a lane on either side: the far kerb as drawn, the near one its
    mirror image, in the front image."""
    far = core.Tile(tile.layout & 7)
    S = na_knizeci(far)
    return S + mirrored(S, part="front")


for _m in (letnany, opatov, na_knizeci, na_knizeci_both, skalka, veleslavin, depo_hostivar):
    _m.road = True
    # glazed where the stretched canopy falls over a bus in the near lane (core.rooflights)
    _m.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0}
letnany.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0, "glass": 0.75}
skalka.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0, "glass": 0.8}      # two layers of barrel roof

MODELS = {
    "bus_letnany": letnany,
    "bus_opatov": opatov,
    "bus_na_knizeci": na_knizeci,
    "bus_na_knizeci_both": na_knizeci_both,
    "bus_skalka": skalka,
    "bus_veleslavin": veleslavin,
    "bus_depo_hostivar": depo_hostivar,
}

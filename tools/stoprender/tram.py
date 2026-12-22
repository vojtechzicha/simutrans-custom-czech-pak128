"""The Barrandov tram line's stops (Patrik Kotas, 2003) as 16-layout tram stops.

Every stop of the line has its own colour and its own steel-and-glass roof,
and side platforms only. A stop is drawn like the side-platform metro halls
(metro.py): one tile per track, its platform on the far side (small c) of the
canonical frame, the middle between the two tracks at c = 1. Build the second
track's stop on the first track's near side (east or south), so the two
platforms face away from each other.

Parts shared by the stops: a low platform (Prague tram platforms stand about
20 cm high), the shelter over the back half of the platform, kept short of
the tram (c <= 0.34; a tram fills c 0.42 .. 0.58), a row of arches spanning
both tracks (half an arch per tile, rising to its crown over the middle), and
the railing between the tracks with posts in the stop's colour, drawn by the
far-platform tile only so it is not doubled. Arches are thin, so a standing
tram always shows; their globe lamps are the always-lit special colour.

Colours and forms after the Commons photographs of each stop (research notes
2026-11-29): K Barrandovu blue, Chaplinovo náměstí red, Sídliště Barrandov
white, Hlubočepy white, Geologická yellow, Poliklinika Barrandov green.
"""
from __future__ import annotations

import numpy as np

from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile, sd_slab
from metro import ends, hexrgb, noisy, side

EDGE = 0.115          # platform edge from the track axis
PLAT_Z = 1.2          # tram platform, px
LAMP = (255, 255, 83)  # always-lit special (0xFFFF53)
TAN, GREY = hexrgb(0xA39488), hexrgb(0x8E8F8C)


def platform(tile, edge_col=(206, 204, 198)):
    a0, a1 = ends(tile, 0.04)
    c_edge = 0.5 - EDGE

    def mat(ctx):
        blk = (np.floor(ctx.a / 0.03) + np.floor(ctx.c / 0.03)) % 2
        out = np.where(blk[:, None] > 0, noisy(TAN, ctx, 8), noisy(GREY, ctx, 8))
        j = (np.mod(ctx.a, 0.03) < 0.004) | (np.mod(ctx.c, 0.03) < 0.004)
        out = np.where(j[:, None], out - 14, out)
        edge = ctx.c > c_edge - 0.025
        out = np.where(edge[:, None], noisy(edge_col, ctx, 5), out)
        line = (ctx.c > c_edge - 0.036) & (ctx.c < c_edge - 0.028)
        return np.where(line[:, None], np.array((236, 236, 232), float), out)
    return Solid(lambda p: sd_box(p, (a0, 0.02, -1), (a1, c_edge, PLAT_Z)), mat=mat, part=side(tile))


def railing(tile, color):
    """Between the tracks: square posts in the stop's colour, a grey tube rail.
    Only the far-platform tile draws it (both tiles meet at c = 1)."""
    if tile.near:
        return []
    a0, a1 = ends(tile, 0.04)
    S = [Solid(lambda p: sd_box(p, (a0, 0.993, 3.4), (a1, 1.0, 4.2)), (170, 172, 176), part="front")]
    k = 0
    while k / 10 <= 1:
        ak = k / 10
        if a0 <= ak <= a1:
            S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.005, 0.99, 0), (ak + 0.005, 1.0, 4.4)), color, part="front"))
        k += 1
    return S


def arches(tile, color, kind="box", crown=30.0, foot_c=0.06, every=0.5, lamps=True, holes=True):
    """Half arches spanning both tracks, from a foot behind the platform to
    the crown over the middle (c = 1)."""
    a0, a1 = ends(tile, 0.04)
    S = []

    def zc(c):
        t = np.clip((1 - c) / (1 - foot_c), 0, 1)
        return crown * np.sqrt(np.clip(1 - t ** 2, 0, 1))

    k = 0
    while True:
        ar = every / 2 + k * every
        if ar > 1:
            break
        k += 1
        if not (a0 <= ar <= a1):
            continue
        if kind == "lattice":
            # triangular space frame: two lower chords and one upper
            for da, dz in ((-0.012, 0.0), (0.012, 0.0), (0.0, 2.2)):
                S.append(Solid(lambda p, ar=ar, da=da, dz=dz: sd_profile(p, ar + da - 0.003, ar + da + 0.003, foot_c, 1.0,
                                                                        lambda c: zc(c) + dz, 0.7), color, part="front"))
        elif kind == "hoop":
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.004, ar + 0.004, foot_c, 1.0, zc, 0.9), color, part="front"))
        else:
            def box(p, ar=ar):
                d = sd_profile(p, ar - 0.007, ar + 0.007, foot_c, 1.0, lambda c: zc(c) - 1.6, 2.2)
                if holes:
                    x, y, z = p
                    c = y / TW
                    ph = np.mod(c, 0.08) - 0.04
                    hole = np.hypot(ph * TW, z - (zc(np.clip(c, foot_c, 1)) - 0.5) * ZW) - 0.75
                    d = np.maximum(d, -hole)
                return d
            S.append(Solid(box, color, part="front"))
        if lamps:
            lc = 0.72
            lz = float(zc(np.array([lc]))[0])
            S.append(Solid(lambda p, ar=ar, lc=lc, lz=lz: sd_capsule(p, (ar, lc, lz - 4.5), (ar, lc, lz - 0.5), 0.25),
                           (60, 60, 64), part="front", snow=False))
            S.append(Solid(lambda p, ar=ar, lc=lc, lz=lz: sd_capsule(p, (ar, lc, lz - 5.4), (ar, lc, lz - 5.4), 0.9),
                           LAMP, part="front", snow=False, lit=LAMP))
    return S


def sign(tile, a=0.25, c=0.32):
    """The PID tram stop sign: a red pole with the blue head (tram stops carry
    the same označník as the buses)."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    if not (a0 <= a <= a1):
        return []
    ha, hc = 0.03, 0.015          # wider than the real sign, like the native one

    def pole(ctx):
        out = np.tile(np.array(hexrgb(0xD7262E), float), (ctx.z.size, 1))
        white = (ctx.z > 3.5) & (ctx.z < 8.5)
        return np.where(white[:, None], np.array((240, 240, 238), float), out)

    def head(ctx):
        rim = (ctx.z < 10.4) | (ctx.z > 12.6)
        return np.where(rim[:, None], np.array((240, 240, 240), float), np.array(hexrgb(0x1F4FA0), float))
    S = [Solid(lambda p: sd_box(p, (a - ha, c - hc, PLAT_Z), (a + ha, c + hc, 9.9)), mat=pole, part=sp, snow=False),
         Solid(lambda p: sd_box(p, (a - ha - 0.003, c - hc - 0.002, 9.9), (a + ha + 0.003, c + hc + 0.002, 13.1)),
               mat=head, part=sp, snow=False)]
    for s in S:
        s.nocut = True
    return S


def glass_wall(tile, color, frame, c=0.05, z1=11.0, step=1 / 12, glass=0.55):
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [Solid(lambda p: sd_box(p, (a0, c - 0.004, PLAT_Z), (a1, c + 0.004, z1)), color, part=sp, glass=glass, snow=False)]
    k = 0
    while k * step <= 1:
        ak = k * step
        if a0 - 1e-6 <= ak <= a1 + 1e-6:
            S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.004, c - 0.006, PLAT_Z), (ak + 0.004, c + 0.006, z1)),
                           frame, part=sp))
        k += 1
    S.append(Solid(lambda p: sd_box(p, (a0, c - 0.006, z1 - 0.8), (a1, c + 0.006, z1)), frame, part=sp))
    return S


GLASS = (198, 222, 228)


# ----------------------------------------------------------------- K Barrandovu (blue)
def sails(tile, mast):
    """A white membrane along the back of the platform, pulled up to a mast in
    the middle of the tile and down to the ground anchors between the masts."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    c0, c1 = 0.0, 0.24

    def zf(a, c):
        wave = 0.5 + 0.5 * np.cos(2 * np.pi * (a - 0.5))
        return 20.0 + 9.0 * wave ** 1.4 - 5.0 * np.clip(c / c1, 0, 1) * wave - 3.0 * np.clip(1 - c / 0.10, 0, 1) * (1 - wave)

    def cloth(ctx):
        return np.where((np.mod(ctx.a, 1 / 6) < 0.006)[:, None], noisy((214, 218, 220), ctx, 3), noisy((250, 250, 248), ctx, 3))
    S = [Solid(lambda p: sd_slab(p, (a0, c0), (a1, c1), zf, 0.8), mat=cloth, part=sp, glass=0.12, snow=False)]
    if a0 <= 0.5 <= a1:
        for da in (-0.05, 0.05):
            S.append(Solid(lambda p, da=da: sd_capsule(p, (0.5 + da, 0.02, 0.0), (0.5, 0.05, 33.0), 0.55), mast, part=sp, snow=False))
        for k in range(1, 8):
            t0, t1 = (k - 1) / 8, k / 8
            s0 = 1 if k % 2 else -1
            S.append(Solid(lambda p, t0=t0, t1=t1, s0=s0: sd_capsule(
                p, (0.5 + s0 * 0.05 * (1 - t0), 0.02 + 0.03 * t0, 33 * t0), (0.5 - s0 * 0.05 * (1 - t1), 0.02 + 0.03 * t1, 33 * t1), 0.35),
                mast, part=sp, snow=False))
    return S


def k_barrandovu(tile):
    """In a cutting: each platform under a sloping glass canopy on curved blue
    I-beam ribs with round holes; big blue perforated arches over the trench
    with hanging globe lamps; over the edges of the cutting white sails between
    raked blue lattice masts (photo Praha - Tramvajová trať Hlubočepy -
    Barrandov 0792)."""
    blue, blue_l = hexrgb(0x3E67A0), hexrgb(0x4A76B5)
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [platform(tile)]

    def rz(c):              # canopy underside, high at the back, curving down to the front
        t = np.clip((c - 0.05) / 0.28, 0, 1)
        return 17.0 - 4.0 * t * t

    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.05, 0.33, rz, 0.7), GLASS, part=sp, glass=0.62, snow=False))
    for k in range(9):
        ar = k / 8
        if a0 - 1e-6 <= ar <= a1 + 1e-6:
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, 0.05, 0.33, lambda c: rz(c) + 0.6, 1.4),
                           blue_l, part=sp))
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.045, PLAT_Z), (ar + 0.005, 0.06, 17.6)), blue, part=sp))
    S += glass_wall(tile, GLASS, blue, c=0.04, z1=10)
    S += sails(tile, blue_l)
    S += arches(tile, blue, "box", crown=34.0, foot_c=0.03)
    S += railing(tile, blue)
    S += sign(tile)
    return S


# ----------------------------------------------------------------- Chaplinovo náměstí (red)
def chaplinovo(tile):
    """Quarter-barrel shelters of red C-ribs, glazed, with red-framed glass back
    walls; red perforated arches over the tracks with hanging lamps; red
    railings between the tracks."""
    red = hexrgb(0xD0302D)
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [platform(tile)]

    def qz(c):              # quarter barrel: up from the back at c 0.04 to the roof edge at c 0.3
        t = np.clip((0.3 - c) / 0.26, 0, 1)
        return PLAT_Z + (16.0 - PLAT_Z) * np.sqrt(np.clip(1 - t ** 2, 0, 1))

    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.04, 0.3, qz, 0.7), GLASS, part=sp, glass=0.6, snow=False))
    for k in range(9):
        ar = k / 8
        if a0 - 1e-6 <= ar <= a1 + 1e-6:
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.006, ar + 0.006, 0.04, 0.3, lambda c: qz(c) + 0.5, 1.5),
                           red, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.29, 15.2), (a1, 0.31, 16.8)), red, part=sp))
    S += arches(tile, red, "box", crown=32.0, foot_c=0.03)
    S += railing(tile, red)
    S += sign(tile, c=0.34)
    return S


# ----------------------------------------------------------------- Sídliště Barrandov (white)
def sidliste_barrandov(tile):
    """Long glazed tube shelters of white curved tubular ribs (a C-section open
    to the track) with the orange-red lighting beam along the top edge, a
    green-tinted glass noise wall behind, and white triangular lattice
    arches over both tracks with pendant lamps."""
    white, orange = (240, 240, 238), hexrgb(0xE0502A)
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [platform(tile)]

    def cz(c):              # C-section: back wall rising and curving over to the front edge
        t = np.clip((0.3 - c) / 0.24, 0, 1)
        return PLAT_Z + (16.0 - PLAT_Z) * np.sqrt(np.clip(1 - t ** 2, 0, 1))

    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.06, 0.3, cz, 0.7), GLASS, part=sp, glass=0.62, snow=False))
    for k in range(13):
        ar = k / 12
        if a0 - 1e-6 <= ar <= a1 + 1e-6:
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, 0.06, 0.3, lambda c: cz(c) + 0.5, 1.3),
                           white, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.285, 15.0), (a1, 0.31, 16.6)), orange, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.02, 0), (a1, 0.03, 13.0)), hexrgb(0x7FA89A), part=sp, glass=0.5, snow=False))
    S += arches(tile, white, "lattice", crown=34.0, foot_c=0.03)
    S += railing(tile, (220, 220, 220))
    S += sign(tile)
    return S


# ----------------------------------------------------------------- Hlubočepy (white)
def hlubocepy(tile):
    """On the viaduct deck: short glass mono-pitch roofs, each on one raked
    white box column, a tunnel of white tubular hoop arches with globe lamps
    over the tracks, and the concrete parapet with its red cap stripe."""
    white = hexrgb(0xE9E9EE)
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [platform(tile)]
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, 0), (a1, 0.025, 5.0)), (186, 184, 178), part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, -0.002, 5.0), (a1, 0.027, 5.8)), hexrgb(0xB8352E), part=sp))
    for ac in (0.25, 0.75):
        if not (a0 <= ac <= a1):
            continue
        S.append(Solid(lambda p, ac=ac: sd_capsule(p, (ac, 0.06, PLAT_Z), (ac, 0.14, 14.5), 1.0), white, part=sp))
        S.append(Solid(lambda p, ac=ac: sd_profile(p, ac - 0.16, ac + 0.16, 0.06, 0.31,
                                                   lambda c: 15.5 - 2.0 * (c - 0.06) / 0.25, 0.7),
                       GLASS, part=sp, glass=0.6, snow=False))
        S.append(Solid(lambda p, ac=ac: sd_box(p, (ac - 0.16, 0.295, 12.8), (ac + 0.16, 0.315, 13.8)), white, part=sp))
    S += arches(tile, white, "hoop", crown=28.0, foot_c=0.03, every=0.25)
    S += railing(tile, white)
    S += sign(tile, a=0.5)
    return S


# ----------------------------------------------------------------- Geologická / Poliklinika Barrandov
def pavilion(tile, frame, roof_col, truss, mast):
    """Short pavilion: a flat glass roof on raked columns with a round gutter
    pipe along its front edge and a bowstring arch truss riding on top, glass
    back walls in coloured frames; a central mast between the tracks."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.06)
    S = [platform(tile)]
    p0, p1 = max(a0, 0.12), min(a1, 0.88)
    zr = 14.5
    S.append(Solid(lambda p: sd_box(p, (p0, 0.05, zr), (p1, 0.32, zr + 0.8)), roof_col, part=sp, glass=0.45, snow=False))
    S.append(Solid(lambda p: sd_capsule(p, (p0, 0.32, zr + 0.4), (p1, 0.32, zr + 0.4), 0.9), frame, part=sp))
    for ac in (p0 + 0.04, 0.5, p1 - 0.04):
        S.append(Solid(lambda p, ac=ac: sd_capsule(p, (ac, 0.07, PLAT_Z), (ac, 0.16, zr), 0.9), frame, part=sp))

    def bow(p):
        x, y, z = p
        a = x / TW
        t = np.clip((a - p0) / (p1 - p0), 0, 1)
        zt = (zr + 0.8 + 7.0 * np.sin(np.pi * t)) * ZW
        d_arch = np.hypot(np.maximum(np.abs(y - 0.19 * TW) - 0.6, 0), z - zt) - 0.8
        da = np.maximum(p0 * TW - x, x - p1 * TW)
        return np.maximum(d_arch * 0.5, da)
    S.append(Solid(bow, truss, part=sp))
    for k in range(1, 6):
        ah = p0 + (p1 - p0) * k / 6
        zt = zr + 0.8 + 7.0 * np.sin(np.pi * k / 6)
        S.append(Solid(lambda p, ah=ah, zt=zt: sd_capsule(p, (ah, 0.19, zr + 0.8), (ah, 0.19, zt), 0.3), truss, part=sp))
    S += glass_wall(tile, GLASS, frame, c=0.045, z1=10.5)
    if not tile.near and a0 <= 0.5 <= a1:
        S.append(Solid(lambda p: sd_box(p, (0.49, 0.985, 0), (0.51, 1.0, 34)), mast, part="front"))
        for ae in (0.15, 0.85):
            S.append(Solid(lambda p, ae=ae: sd_capsule(p, (0.5, 0.99, 33), (ae, 0.99, 22), 0.25), (150, 150, 150),
                           part="front", snow=False))
    S += railing(tile, mast)
    S += sign(tile, a=0.2)
    return S


def geologicka(tile):
    y = hexrgb(0xF2B02E)
    return pavilion(tile, y, (214, 226, 230), y, y)


def poliklinika_barrandov(tile):
    return pavilion(tile, hexrgb(0x2E7D6A), hexrgb(0x6FA898), hexrgb(0x2E7D6A), hexrgb(0x8CC43C))


# ----------------------------------------------------------------- Vltavská
def vltavska(tile):
    """The 1980s stops at Vltavská, beside and under the magistrála: long flat
    roofs with a deep beige profiled fascia and a dark underside, on
    petrol-blue columns whose heads flare out in a Y, over red and grey
    pavers. The magistrála deck itself is the game's road bridge."""
    petrol, beige, under = hexrgb(0x284E70), hexrgb(0xC9B48E), (66, 70, 76)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, edge_col=(168, 92, 78))]
    z0, z1 = 13.0, 15.6

    def roof_mat(ctx):
        up = ctx.n[:, 2] > 0.7
        down = ctx.n[:, 2] < -0.7
        out = np.where(up[:, None], noisy((150, 148, 142), ctx, 6), noisy(beige, ctx, 6))
        rib = (~up) & (~down) & (np.mod(ctx.z, 0.9) < 0.3)
        out = np.where(rib[:, None], out - 22, out)
        return np.where(down[:, None], np.array(under, float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.04, z0), (a1, 0.33, z1)), mat=roof_mat, part=sp))
    for k in range(4):
        ac = (k + 0.5) / 4
        if not (a0 <= ac <= a1):
            continue

        def col(p, ac=ac):
            d = sd_capsule(p, (ac, 0.17, PLAT_Z), (ac, 0.17, 9.5), 1.0)
            d = np.minimum(d, sd_capsule(p, (ac, 0.17, 9.5), (ac, 0.08, z0), 0.8))
            return np.minimum(d, sd_capsule(p, (ac, 0.17, 9.5), (ac, 0.27, z0), 0.8))
        S.append(Solid(col, petrol, part=sp))
    # low benches along the back
    S.append(Solid(lambda p: sd_box(p, (max(a0, 0.2), 0.05, PLAT_Z), (min(a1, 0.8), 0.09, PLAT_Z + 2.2)), (176, 172, 164), part=sp))
    S += sign(tile, a=0.25, c=0.36)
    return S


MODELS = {
    "tram_vltavska": vltavska,
    "tram_k_barrandovu": k_barrandovu,
    "tram_chaplinovo": chaplinovo,
    "tram_sidliste_barrandov": sidliste_barrandov,
    "tram_hlubocepy": hlubocepy,
    "tram_geologicka": geologicka,
    "tram_poliklinika_barrandov": poliklinika_barrandov,
}

for _m in MODELS.values():
    # glazed where the stretched roofs fall over a tram (core.rooflights)
    _m.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0}
k_barrandovu.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0, "glass": 0.85}      # sail and canopy, two layers

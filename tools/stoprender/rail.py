"""Prague railway stations with distinctive platform roofs, as 16-layout rail stops.

Two kinds:

Platform canopies (Masarykovo, hl.n. platforms 5-7 and the 2008 butterflies,
Zahradní Město, Holešovice, Smíchov, Výstaviště, the 2020s SŽ canopy of
Vysočany / Radotín / Eden). Each tile carries its own half of a platform
(canonical small c, 55 cm high) and its half of the canopy over it, the
canopy's column row on the platform-side tile edge (c = 0). Two tracks that
share an island therefore make one island with its canopy whole (the column
row splits at the tile edge, half drawn by each tile); a track whose platform
is on the outside of the station makes a side platform with the columns
along its back. Canopies end over the platform (c <= 0.31), short of the
train.

Hall and slab structures that span several tracks (the Fanta train shed of
Praha hl.n., the Bubny slab). They are drawn in real tile coordinates, not
mirrored by the platform side (core.Solid(mirror=tile.near) undoes the
mirror), so a hall keeps its shape whichever side the engine puts the
platform. The Fanta shed is three objects per nave, placed per track as the
owner agreed (2026-11-29): FantaLeft (the nave's west / north springing),
FantaCrown, FantaRight. A nave over three tracks is Left + Crown + Right; the
second nave follows on the next three tracks. Its roof is glazed between a
crown strip and the springings, so the trains show.

Uncovered platforms (`*_open`, owner 2026-12-22: a station with a roof over
every platform tile is wrong): real roofs end after a part of the platform. Each
station has its bare platform too, the same slab with lamps, the name board, a
bench and a bin, which joins the covered tiles without a seam. Any neighbouring
oriented stop tile counts for the end bits (hausbauer.cc), so neither object
draws an end where the two meet.

Colours and forms from the research notes of 2026-11-29 (Commons
photographs, Czech Wikipedia, archiweb, SŽ).
"""
from __future__ import annotations

import numpy as np

from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, hexrgb, noisy, side

EDGE = 0.115          # platform edge from the track axis
PLAT_Z = 2.2          # 55 cm platform, px
CAN_C = 0.31          # canopies end here, short of the train (c >= 0.42)


def platform(tile, base=(184, 182, 176), tactile=True, line=None):
    """the 55 cm platform on the far side; line: colour of the safety line in
    place of the white one with the tactile strip"""
    a0, a1 = ends(tile, 0.04)
    c_edge = 0.5 - EDGE

    def mat(ctx):
        out = noisy(base, ctx, 7)
        j = (np.mod(ctx.a, 0.04) < 0.004)
        out = np.where(j[:, None], out - 12, out)
        band = ctx.c > c_edge - 0.024
        out = np.where(band[:, None], noisy((206, 206, 200), ctx, 4), out)
        wl = (ctx.c > c_edge - 0.034) & (ctx.c < c_edge - 0.027)
        out = np.where(wl[:, None], np.array((236, 236, 232) if line is None else line, float), out)
        if tactile:
            t = (ctx.c > c_edge - 0.06) & (ctx.c < c_edge - 0.048)
            out = np.where(t[:, None], np.array((222, 214, 178), float), out)
        return out
    return Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, c_edge, PLAT_Z)), mat=mat, part=side(tile))


def real(tile, solid, part=None):
    """A solid drawn in real tile coordinates (c = 0 far / north / west edge),
    whatever the platform side."""
    solid.mirror = tile.near
    if part is not None:
        solid.part = part
    return solid


def every(tile, step, offset=0.0, gap=0.04):
    a0, a1 = ends(tile, gap)
    out, k = [], 0
    while offset + k * step <= 1 + 1e-6:
        a = offset + k * step
        if a0 - 1e-6 <= a <= a1 + 1e-6:
            out.append(a)
        k += 1
    return out


YELLOW = (228, 188, 62)      # the guiding line of the platforms rebuilt since about 2010


def benches(tile, seat, legs=(52, 56, 60), at=(0.12, 0.86), c=0.05, w=0.055, back=True):
    """benches under a roof, along the middle of the island"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = []
    for a in at:
        if not (a0 <= a - w and a + w <= a1):
            continue
        S.append(Solid(lambda p, a=a: sd_box(p, (a - w, c - 0.018, PLAT_Z + 1.2), (a + w, c + 0.022, PLAT_Z + 1.8)), seat, part=sp))
        if back:
            S.append(Solid(lambda p, a=a: sd_box(p, (a - w, c - 0.020, PLAT_Z + 1.8), (a + w, c - 0.012, PLAT_Z + 3.3)), seat, part=sp))
        for al in (a - w * 0.8, a + w * 0.8):
            S.append(Solid(lambda p, al=al: sd_box(p, (al - 0.004, c - 0.012, PLAT_Z), (al + 0.004, c + 0.016, PLAT_Z + 1.2)), legs,
                           part=sp, snow=False))
    return S


def stairs(tile, panel, rail_col, a=(0.32, 0.68), cw=0.105, z1=6.2, glass=0.0, step=0.06, wall=None, wall_z=3.6):
    """the way down to the subway in the middle of the island: a dark hole
    inside a balustrade of `panel` between posts and a top rail of `rail_col`;
    wall: a solid parapet of that colour below the panels, up to wall_z"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    b0, b1 = a
    if not (a0 <= b0 and b1 <= a1):
        return []

    def shell(p, z0, z, t=0.006):
        return np.maximum(sd_box(p, (b0, -0.02, z0), (b1, cw, z)), -sd_box(p, (b0 + t, -0.05, z0 - 1), (b1 - t, cw - t, z + 1)))
    S = [Solid(lambda p: sd_box(p, (b0, -0.01, PLAT_Z), (b1, cw, PLAT_Z + 0.25)), (46, 46, 50), part=sp, snow=False)]
    zp = PLAT_Z
    if wall is not None:
        S.append(Solid(lambda p: shell(p, PLAT_Z, wall_z, 0.012), wall, part=sp))
        zp = wall_z
    if panel is not None:
        S.append(Solid(lambda p: shell(p, zp, z1 - 0.5), panel, part=sp, glass=glass, snow=False))
    S.append(Solid(lambda p: shell(p, z1 - 0.5, z1 + 0.3, 0.010), rail_col, part=sp, snow=False))
    n = max(1, int(round((b1 - b0) / step)))
    for k in range(n + 1):
        ak = b0 + (b1 - b0) * k / n
        S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.004, cw - 0.008, zp), (ak + 0.004, cw + 0.002, z1)), rail_col, part=sp, snow=False))
    return S


def edge_sign(tile, at, w=0.075, z=(10.9, 13.0), c=None, col=(31, 63, 148), text=(240, 240, 240)):
    """a station name board hung at the roof's edge over the platform"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    c = CAN_C - 0.016 if c is None else c
    S = []
    for a in at:
        if not (a0 <= a - w and a + w <= a1):
            continue

        def mat(ctx, a=a):
            on = (np.abs(ctx.z - (z[0] + z[1]) / 2) < 0.5) & (np.abs(ctx.a - a) < w * 0.82) & (np.mod(ctx.a, 0.02) < 0.014)
            return np.where(on[:, None], np.array(text, float), np.array(col, float))
        S.append(Solid(lambda p, a=a: sd_box(p, (a - w, c - 0.006, z[0]), (a + w, c + 0.006, z[1])), mat=mat, part=sp, snow=False))
    return S


# ----------------------------------------------------------------- generic flat canopy
def flat_canopy(tile, z=15.0, thick=1.4, soffit=(200, 200, 198), top=(176, 176, 172), fascia=None,
                fascia_h=1.4, col=(60, 62, 66), col_c=0.0, col_r=0.012, col_square=False, step=1 / 4,
                taper=0.0, fascia_glass=None):
    """A flat canopy over the platform half (c 0 .. CAN_C) on one row of
    columns at col_c (0 = the platform-side tile edge, split between two
    tiles of an island)."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = []

    def slab_mat(ctx):
        up = ctx.n[:, 2] > 0.7
        down = ctx.n[:, 2] < -0.7
        out = np.where(up[:, None], noisy(top, ctx, 5), noisy(fascia if fascia else soffit, ctx, 4))
        # the cut faces towards the next tile are the roof going on, not its edge
        cut = (ctx.c < 0.006) | ((ctx.a < 0.006) & (a0 < 0.001)) | ((ctx.a > 0.994) & (a1 > 0.999))
        out = np.where((cut & ~down)[:, None], noisy(top, ctx, 5) * 1.12, out)
        return np.where(down[:, None], noisy(soffit, ctx, 4), out)

    def slab(p):
        x, y, zz = p
        c = y / TW
        t = np.clip(c / CAN_C, 0, 1)
        lo = (z + taper * t) * ZW
        hi = (z + thick - taper * t * 0.6) * ZW
        dz = np.maximum(lo - zz, zz - hi)
        da = np.maximum(a0 * TW - x, x - a1 * TW)
        dc = np.maximum(-0.01 * TW - y, y - CAN_C * TW)
        return np.maximum(np.maximum(da, dc), dz)
    S.append(Solid(slab, mat=slab_mat, part=sp))
    if fascia:
        S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.012, z - fascia_h + thick), (a1, CAN_C, z + thick)), fascia, part=sp))
    if fascia_glass:
        S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.006, z - 2.6), (a1, CAN_C, z)), fascia_glass, part=sp,
                       glass=0.45, snow=False))
    for ar in every(tile, step, step / 2):
        if col_square:
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - col_r, col_c - col_r, PLAT_Z), (ar + col_r, col_c + col_r, z)),
                           col, part=sp))
        else:
            S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, col_c, col_r, PLAT_Z, z), col, part=sp))
    return S


# ----------------------------------------------------------------- Masarykovo
def masarykovo(tile):
    """Masarykovo nádraží: the V-shaped canopies on one row of riveted dark
    green columns with curved brackets, dark sheet, over worn asphalt (photos
    of April 2022, vlakemjednoduse.cz)."""
    from brno import v_canopy          # brno.py imports this module
    green = hexrgb(0x33473B)
    return v_canopy(green, green, (84, 88, 84), (112, 106, 98), MAS_BASE, tactile=False, riveted=True)(tile)


MAS_BASE = (170, 166, 158)


# ----------------------------------------------------------------- Praha hl.n. platforms 5-7 and extensions
def hln_vault(tile):
    """Praha hl.n. platforms 5-7 (1994): a shallow segmental barrel vault over
    each island, echoing the Fanta hall, in translucent sheet (weathered tan from above) on
    curved purlins, carried by two rows of dark green-grey steel columns with a
    lattice edge girder; red brick parapets round the stairs and red boarded
    lift huts (photos 1. nástupiště 5, podchody; nástupiště 5 and 6, jižní
    výtah; 7. nástupiště, centrální podchod)."""
    dark, sheet_top, sheet_under = hexrgb(0x414B4A), (194, 170, 138), hexrgb(0xE8E6DD)
    brick, hut = (178, 78, 60), (176, 66, 72)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, line=YELLOW)]

    def vz(c):
        t = np.clip(c / CAN_C, 0, 1)
        return 15.0 + 4.0 * np.sqrt(np.clip(1 - t ** 2, 0, 1))

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy(sheet_top, ctx, 6), noisy(sheet_under, ctx, 4))
        cor = np.mod(ctx.a, 0.02) < 0.008
        return np.where(cor[:, None], out - 14, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.7), mat=sheet, part=sp, glass=0.25, snow=True))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.004, ar + 0.004, -0.01, CAN_C, lambda c: vz(c) - 0.9, 0.9),
                       dark, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.012, 13.6), (a1, CAN_C, 15.2)), dark, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.2, 0.009, PLAT_Z, 15.2), dark, part=sp))
    S += stairs(tile, None, dark, a=(0.30, 0.56), z1=6.0, wall=brick, wall_z=4.4, step=0.065)
    if tile.end_a0 or tile.end_a1:            # one lift hut at the end of the platform, not on every tile
        ha = 0.17 if tile.end_a0 else 0.83

        def boards(ctx):
            out = np.where((np.mod(ctx.z, 1.4) < 0.3)[:, None], np.array((150, 52, 60), float), noisy(hut, ctx, 5))
            door = (np.abs(ctx.a - ha) < 0.035) & (ctx.z < 8.4) & (ctx.c > 0.095)
            return np.where(door[:, None], np.array((44, 74, 60), float), out)
        S.append(Solid(lambda p: sd_box(p, (ha - 0.06, -0.01, PLAT_Z), (ha + 0.06, 0.10, 10.6)), mat=boards, part=sp))
    return S


def hln_butterfly(tile):
    """Praha hl.n., the platforms beyond the hall: dark steel roofs whose two
    wings rise outwards from a glazed ridge over the middle of the island, on
    two rows of paired dark columns (photos of August 2023,
    vlakemjednoduse.cz)."""
    dark, sheet, soffit = hexrgb(0x3A3D3F), (104, 104, 100), (150, 136, 108)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, line=YELLOW)]
    cg = 0.115

    def glass_z(c):
        return 16.4 - 1.6 * np.clip(c / cg, 0, 1)

    def wing_z(c):
        return 13.6 + 2.6 * np.clip((c - cg) / (CAN_C - cg), 0, 1)

    def mat(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy(sheet, ctx, 6), noisy(soffit, ctx, 5))
        seam = up & (np.mod(ctx.a, 0.05) < 0.006)
        return np.where(seam[:, None], out - 18, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, cg, glass_z, 0.5), (186, 208, 212), part=sp, glass=0.35, snow=False))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, cg, CAN_C, wing_z, 0.9), mat=mat, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 15.6), (a1, CAN_C, 17.4)), dark, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, cg - 0.008, 13.2), (a1, cg + 0.008, 15.4)), dark, part=sp))
    for ar in every(tile, 1 / 12):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, -0.01, cg, lambda c: glass_z(c) - 0.2, 0.9), dark, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        for da in (-0.014, 0.014):
            S.append(Solid(lambda p, ar=ar, da=da: sd_box(p, (ar + da - 0.007, 0.160, PLAT_Z), (ar + da + 0.007, 0.180, 14.2)), dark, part=sp))
    return S + benches(tile, (70, 74, 78), at=(0.25, 0.75))


# ----------------------------------------------------------------- 2020s canopies
ZM_LIME, ZM_GREEN, ZM_RIM = hexrgb(0xBAD02F), hexrgb(0x2F6B3C), (214, 216, 216)


def zahradni_mesto(tile, look="stripes"):
    """Praha-Zahradní Město (2021), after the photos of the opening day
    (dopravacek.eu, 24 Sep 2021): a thin flat canopy on dark columns, a light
    grey truss along its top. Under a thin light rim the roof edge rakes
    inwards in lime-green panels, plain at the ends and with dark green
    diagonal stripes along the sides. The game looks down on the roof and would
    never show that underside, so it is drawn as an upright band.
    look: 'stripes', 'plain' (lime only) or 'patches' (striped sections between
    light grey ones, as on the long real roof)."""
    S = [platform(tile, line=YELLOW)]
    S += flat_canopy(tile, z=15.0, thick=0.9, soffit=hexrgb(0xB7C73F), top=(196, 198, 196), col=hexrgb(0x3A3D40),
                     fascia=ZM_RIM, fascia_h=0.9, col_c=0.03, col_square=True, col_r=0.01)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    low = 12.3

    def side_mat(ctx):
        out = noisy(ZM_LIME, ctx, 4)
        along = np.abs(ctx.n[:, 0 if tile.orient == 0 else 1]) > 0.5         # the long sides; the ends stay plain
        if look != "plain":
            dark = along & (np.mod(ctx.a * 8 + (ctx.z - low) * 0.16, 1.0) < 0.40)
            out = np.where(dark[:, None], noisy(ZM_GREEN, ctx, 4), out)
        if look == "patches":
            grey = along & (np.abs(ctx.a - 0.5) + (ctx.z - low) * 0.012 < 0.20)
            out = np.where(grey[:, None], noisy((168, 170, 170), ctx, 4), out)
        return out
    S += rake(tile, side_mat, ZM_RIM, low=low, top=15.95, split=15.2)
    tz0, tz1, tc = 15.9, 20.0, 0.14
    S.append(Solid(lambda p: sd_box(p, (a0, tc - 0.006, tz1 - 0.5), (a1, tc + 0.006, tz1 + 0.5)), (204, 206, 208), part=sp))
    for ar in every(tile, 1 / 8, gap=0.04):
        for d in (1, -1):
            nxt = ar + d / 16
            if a0 - 1e-6 <= nxt <= a1 + 1e-6:
                S.append(Solid(lambda p, ar=ar, nxt=nxt: sd_capsule(p, (ar, tc, tz0), (nxt, tc, tz1), 0.35),
                               (204, 206, 208), part=sp, snow=False))
    return S


HOL_BLUE = hexrgb(0x24508C)
HOL_BASE = (188, 180, 160)


def holesovice(tile):
    """Praha-Holešovice (1985): roofs of exposed beams whose sides rise a
    little outwards, light panels at their ends, on blue square columns; blue
    balustrades with milky green glass round the stairs and blue seats
    (photos of April 2023, vlakemjednoduse.cz)."""
    beam, top, light = (104, 100, 92), (140, 140, 136), (206, 206, 202)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=HOL_BASE, line=YELLOW)]

    def zf(c):
        return 13.6 + 1.9 * np.clip(c / CAN_C, 0, 1)

    def mat(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy(top, ctx, 6), noisy((86, 84, 80), ctx, 5))
        rib = np.mod(ctx.a, 0.04) < 0.012
        out = np.where((up & rib)[:, None], out - 10, out)
        return np.where((up & (ctx.c < 0.018))[:, None], np.array(beam, float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, zf, 1.0), mat=mat, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, 14.8), (a1, CAN_C, 17.0)), light, part=sp))
    for flag, x0, x1 in ((tile.end_a0, a0, a0 + 0.012), (tile.end_a1, a1 - 0.012, a1)):
        if flag:
            S.append(Solid(lambda p, x0=x0, x1=x1: sd_profile(p, x0, x1, -0.01, CAN_C, lambda c: zf(c) - 0.6, 2.2), light, part=sp))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, -0.01, CAN_C, lambda c: zf(c) - 1.0, 1.0), beam, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.013, 0.115, PLAT_Z), (ar + 0.013, 0.141, 14.4)), HOL_BLUE, part=sp))
    S += stairs(tile, (186, 220, 208), HOL_BLUE, a=(0.32, 0.68))
    return S + benches(tile, HOL_BLUE, (60, 70, 86), at=(0.12, 0.88), w=0.075)


SMI_BASE = (176, 178, 182)


def smichov(tile):
    """Praha-Smíchov (2026): long roofs with a dark upper rim over a pale raked
    underside, on round black columns; dark glass round the stairs, benches of
    brown slats (photos of October 2026, vlakemjednoduse.cz). The raked
    underside is drawn as an upright band, as at Zahradní Město."""
    black, rim, pale = hexrgb(0x26282B), (66, 70, 76), (228, 226, 220)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=SMI_BASE, line=YELLOW)]
    S += flat_canopy(tile, z=15.0, thick=0.9, soffit=pale, top=(160, 162, 164), fascia=rim, fascia_h=0.9, col=black, col_c=0.0,
                     col_r=0.015, step=1 / 3)
    S += rake(tile, lambda ctx: noisy(pale, ctx, 3), rim, low=12.9, top=16.1, split=14.8)
    S += stairs(tile, (74, 86, 96), black, a=(0.36, 0.64), z1=10.6, glass=0.35, step=0.045)
    return S + benches(tile, (142, 92, 60), black, at=(0.14, 0.86))


def rake(tile, mat, rim, low, top, split):
    """The raked underside of a roof edge drawn upright so that the game shows
    it: `mat` below `split`, the colour `rim` above, along the track edge, the
    station's ends and, on a near platform, the back edge too."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)

    def m(ctx):
        return np.where((ctx.z > split)[:, None], noisy(rim, ctx, 3), mat(ctx))
    S = []
    for c0, c1 in ((CAN_C - 0.012, CAN_C), (-0.01, 0.010)) if tile.near else ((CAN_C - 0.012, CAN_C),):
        S.append(Solid(lambda p, c0=c0, c1=c1: sd_box(p, (a0, c0, low), (a1, c1, top)), mat=m, part=sp))
    for end, x0, x1 in ((tile.end_a0, a0, a0 + 0.012), (tile.end_a1, a1 - 0.012, a1)):
        if end:
            S.append(Solid(lambda p, x0=x0, x1=x1: sd_box(p, (x0, -0.01, low), (x1, CAN_C, top)), mat=m, part=sp))
    return S


SMO_BASE = (152, 150, 144)


def smichov_1956(tile):
    """Praha-Smíchov before the rebuilding of the 2020s: concrete roofs with a
    raked yellow underside on two rows of thick round columns, cream tiled
    parapets round the stairs, asphalt (photos of May 2023,
    vlakemjednoduse.cz)."""
    conc, yellow, cream = (176, 172, 162), (226, 178, 74), (220, 210, 174)
    S = [platform(tile, base=SMO_BASE, tactile=False)]
    S += flat_canopy(tile, z=14.6, thick=1.2, soffit=yellow, top=(158, 154, 146), fascia=conc, fascia_h=1.2, col=(170, 166, 156),
                     col_c=0.135, col_r=0.018, step=1 / 3)
    S += rake(tile, lambda ctx: noisy(yellow, ctx, 6), conc, low=11.9, top=16.0, split=14.7)

    def tiled(ctx):
        out = noisy(cream, ctx, 5)
        j = (np.mod(ctx.a, 0.022) < 0.004) | (np.mod(ctx.z, 0.8) < 0.2)
        return np.where(j[:, None], out - 26, out)
    st = stairs(tile, None, cream, a=(0.36, 0.64), z1=5.4, wall=cream, wall_z=5.0, step=1.0)
    for q in st[1:2]:
        q.mat = tiled
    return S + st


VYST_LIGHT = (218, 218, 212)


def vystaviste(tile):
    """Praha-Výstaviště (2025): a flat canopy with a deep fascia of light grey
    panels on dark steel columns along the back edge, full-height glass
    screens with a steel handrail behind the platform (photos of August 2025,
    vlakemjednoduse.cz)."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    dark = hexrgb(0x2B2E31)

    def panels(ctx):
        out = noisy(VYST_LIGHT, ctx, 4)
        return np.where((np.mod(ctx.a, 1 / 9) < 0.007)[:, None], out - 34, out)
    S = [platform(tile, base=(180, 182, 184), line=YELLOW)]
    S += flat_canopy(tile, z=15.0, thick=1.2, soffit=(206, 206, 202), top=(176, 176, 172), fascia=VYST_LIGHT,
                     fascia_h=3.4, col=dark, col_c=0.03, col_r=0.009, col_square=True, step=1 / 4)
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.006, 12.8), (a1, CAN_C + 0.002, 16.2)), mat=panels, part=sp))
    if tile.near:
        S.append(Solid(lambda p: sd_box(p, (a0, -0.012, 13.6), (a1, 0.0, 16.2)), mat=panels, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.004, PLAT_Z), (a1, 0.012, 15.0)), (186, 210, 214), part=sp, glass=0.6,
                   snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.014, PLAT_Z + 4.0), (a1, 0.022, PLAT_Z + 4.7)), (190, 194, 196), part=sp, snow=False))
    return S + benches(tile, dark, dark, at=(0.38, 0.62), c=0.07)


GREY_BASE = (178, 176, 172)


def vysocany(tile):
    """Praha-Vysočany (2023): white gull-wing roofs. A low white spine runs over
    the middle of the island, sky-blue glass on white beams rises from it on
    either side, the outer wings are white sheet with a deep edge; two rows of
    white square columns, black benches (photos of February 2024,
    vlakemjednoduse.cz)."""
    white, blue = (238, 240, 238), (74, 172, 210)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=GREY_BASE, line=YELLOW)]
    c1, c2 = 0.045, 0.165

    def zf(c):
        return 13.0 + 4.0 * np.clip((c - c1) / (CAN_C - c1), 0, 1)

    def wing(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((226, 228, 226), ctx, 4), noisy((112, 116, 120), ctx, 5))
        return np.where((up & (np.mod(ctx.a, 1 / 8) < 0.006))[:, None], out - 22, out)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 12.4), (a1, c1, 13.9)), white, part=sp))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, c1, c2, zf, 0.6), blue, part=sp, glass=0.14, snow=False))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, c2, CAN_C, zf, 0.9), mat=wing, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.012, 15.9), (a1, CAN_C, 18.4)), white, part=sp))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, c1, c2, lambda c: zf(c) - 0.3, 1.2), white, part=sp))
    for flag, x0, x1 in ((tile.end_a0, a0, a0 + 0.012), (tile.end_a1, a1 - 0.012, a1)):
        if flag:            # the white gable that follows the wings
            S.append(Solid(lambda p, x0=x0, x1=x1: sd_profile(p, x0, x1, -0.01, CAN_C, lambda c: zf(c) - 0.7, 2.1), white, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.011, 0.155, PLAT_Z), (ar + 0.011, 0.177, 15.0)), white, part=sp))
    return S + benches(tile, (42, 46, 50), at=(0.25, 0.5, 0.75))


def radotin(tile):
    """Praha-Radotín (2023): thin white roofs with a pointed edge on two rows of
    broad white faceted columns, dark steel posts for the displays, the stairs
    in a dark glazed cage, black benches (photos of May 2023,
    vlakemjednoduse.cz)."""
    white, dark = (242, 242, 238), hexrgb(0x2E343C)
    sp = side(tile)
    S = [platform(tile, base=GREY_BASE, line=YELLOW)]
    S += flat_canopy(tile, z=14.6, thick=1.7, soffit=white, top=(222, 222, 218), col=white, col_c=0.150, col_square=True,
                     col_r=0.019, taper=0.7, step=1 / 3)

    def facet(ctx):
        out = noisy(white, ctx, 3)
        return np.where((np.abs(np.mod(ctx.a - 1 / 6 + 0.02, 1 / 3) - 0.02) < 0.003)[:, None], out - 40, out)
    for q in S[-len(every(tile, 1 / 3, 1 / 6)):]:
        q.mat = facet
    S += stairs(tile, (70, 84, 96), dark, a=(0.37, 0.63), z1=11.6, glass=0.35, step=0.045)
    for ar in every(tile, 1.0, 0.5):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.010, 0.140, PLAT_Z), (ar + 0.010, 0.160, 14.6)), dark, part=sp))
    return S + benches(tile, (46, 50, 54), at=(0.08, 0.27, 0.73, 0.92), w=0.045)


def eden(tile):
    """Praha-Eden (2020): light grey roofs whose edge is folded into lighter and
    darker facets, on broad flat grey pillars, the blue name boards between
    them (photos of October 2022, vlakemjednoduse.cz)."""
    light, dark = (226, 228, 228), (112, 118, 128)
    S = [platform(tile, base=GREY_BASE, line=YELLOW)]
    S += flat_canopy(tile, z=15.0, thick=0.9, soffit=light, top=(190, 192, 192), fascia=light, fascia_h=0.9, col=(200, 204, 202),
                     col_c=0.0, col_square=True, col_r=0.010, step=1.0)

    def facets(ctx):
        u = np.abs(np.mod(ctx.a, 0.5) - 0.25)
        on = u < 0.125 + (ctx.z - 12.7) * 0.012
        return np.where(on[:, None], noisy(light, ctx, 3), noisy(dark, ctx, 3))
    S += rake(tile, facets, light, low=12.7, top=16.1, split=15.2)
    sp = side(tile)
    for ar in every(tile, 1 / 2, 0.0, gap=0.06):
        lo, hi = max(ar - 0.026, 0.0), min(ar + 0.026, 1.0)
        S.append(Solid(lambda p, lo=lo, hi=hi: sd_box(p, (lo, 0.110, PLAT_Z), (hi, 0.136, 15.0)), (204, 208, 206), part=sp))
    return S + edge_sign(tile, (0.25, 0.75), z=(10.6, 12.7)) + benches(tile, (176, 180, 182), (120, 124, 128), at=(0.25, 0.75))


HOS_RED = hexrgb(0xC4262C)


def hostivar(tile):
    """Praha-Hostivař: V-shaped roofs of ribbed sheet on a bright red steel
    frame of lattice arms, purlins and columns, red handrails round the stairs
    (photos of March 2023, vlakemjednoduse.cz)."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=GREY_BASE, line=YELLOW)]

    def vz(c):
        return 13.0 + 3.4 * np.clip(c / CAN_C, 0, 1)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((168, 170, 170), ctx, 5), noisy((126, 128, 130), ctx, 5))
        out = np.where((np.mod(ctx.a, 0.028) < 0.011)[:, None], out - 13, out)
        return np.where((up & (ctx.c < 0.022))[:, None], np.array(HOS_RED, float), out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.012, 15.6), (a1, CAN_C, 18.0)), HOS_RED, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.011, 0.090, PLAT_Z), (ar + 0.011, 0.112, 14.2)), HOS_RED, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.006, ar + 0.006, 0.0, CAN_C, lambda c: vz(c) - 0.7, 0.7), HOS_RED, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.10, 11.0), (ar, CAN_C - 0.02, 14.6), 0.45), HOS_RED, part=sp))
        for da in (-1 / 8, 1 / 8):       # the lattice purlin along the row of columns
            if a0 <= ar + da <= a1:
                S.append(Solid(lambda p, ar=ar, da=da: sd_capsule(p, (ar, 0.10, 11.2), (ar + da, 0.10, 14.0), 0.4), HOS_RED, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.094, 10.8), (a1, 0.106, 11.6)), HOS_RED, part=sp))
    return S + stairs(tile, None, HOS_RED, a=(0.33, 0.67), z1=5.6, wall=(214, 212, 204), wall_z=3.8, step=0.05)


VRS_BASE = (184, 184, 180)


# ----------------------------------------------------------------- Praha-Bubny slab
def bubny(tile):
    """Praha-Bubny (2025): one flat concrete slab over all tracks and
    platforms on round exposed-concrete columns, with regular round skylights
    fitted with lamellae. The slab is the same on every tile; its skylights
    sit where the camera looks down through a slab at 31 px onto the track (real c 0.48 .. 0.94), so
    the trains show."""
    soffit, colc, top = hexrgb(0xA9A59D), hexrgb(0xBDB9B2), (156, 154, 150)
    a0, a1 = ends(tile, 0.02)
    S = [platform(tile, base=(176, 174, 170))]
    z0, z1 = 31.0, 34.0
    holes = [(0.25, 0.71), (0.75, 0.71)]

    def slab(p):
        d = sd_box(p, (a0, 0.0, z0), (a1, 1.0, z1))
        x, y, z = p
        for ha, hc in holes:
            hole = np.hypot(x - ha * TW, y - hc * TW) - 0.23 * TW
            d = np.maximum(d, -hole)
        return d

    def slab_mat(ctx):
        up = ctx.n[:, 2] > 0.7
        return np.where(up[:, None], noisy(top, ctx, 5), noisy(soffit, ctx, 5))
    S.append(real(tile, Solid(slab, mat=slab_mat), "front"))
    for ha, hc in holes:
        def lam(p, ha=ha, hc=hc):
            x, y, z = p
            ring = np.hypot(x - ha * TW, y - hc * TW) - 0.23 * TW
            slats = np.abs(np.mod(x - ha * TW, 0.06 * TW) - 0.03 * TW) - 0.005 * TW
            dz = np.maximum((z0 + 0.6) / 0.866 - z, z - (z1 - 0.4) / 0.866)
            return np.maximum(np.maximum(ring, slats), dz)
        S.append(real(tile, Solid(lam, (140, 140, 138), snow=False), "front"))
    # columns on the platform, two per tile
    sp = side(tile)
    for ar in every(tile, 1 / 2, 1 / 4, gap=0.02):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.17, 0.022, PLAT_Z, z0), colc, part=sp))
    return S


# ----------------------------------------------------------------- Fanta train shed
FANTA = dict(spring=21.0, rise=21.0, steel=hexrgb(0x9EA3A6), sheet=hexrgb(0xA8AFB3), glass=(220, 228, 232))


def fanta(piece, o=FANTA):
    """Praha hl.n., the Fanta train shed (Marjanko and Kornfeld, 1905-06): a
    nave of 33.3 m is three tiles across, `piece` 0 (west / north springing),
    1 (crown), 2 (east / south springing). A flattened basket-handle arch of
    riveted lattice ribs every quarter tile on box-and-lattice columns at the
    springings; dark sheet in a strip at the eaves and along the crown, wide
    bands of small-paned glazing between (so the trains show); glazed gables at the station ends
    with the ironwork band low down."""
    def model(tile):
        a0, a1 = ends(tile, 0.03)
        S = [platform(tile, line=YELLOW)]

        def zs(c):          # roof underside over the nave, real c -> px
            s = np.clip(piece + c, 0, 3)
            return o["spring"] + o["rise"] * np.sqrt(np.clip(1 - ((s - 1.5) / 1.5) ** 2, 0, 1)) ** 0.8

        def roof_mat(ctx):
            s = piece + ctx.c
            sheet = (s < 0.12) | (s > 2.88) | (np.abs(s - 1.5) < 0.16)
            out = np.where(sheet[:, None], noisy(o["sheet"], ctx, 5), np.array(o["glass"], float))
            bars = (~sheet) & ((np.mod(ctx.a, 1 / 16) < 0.004) | (np.mod(s, 0.1) < 0.01))
            return np.where(bars[:, None], np.array((120, 126, 130), float), out)

        # the roof splits into sheet (opaque) and glazed bands, as two solids
        def band(lo, hi):
            c0, c1 = max(0.0, lo - piece), min(1.0, hi - piece)
            return (c0, c1) if c1 > c0 else None
        for lo, hi, glass in ((0, 0.12, 0.0), (0.12, 1.34, 0.62), (1.34, 1.66, 0.0), (1.66, 2.88, 0.62), (2.88, 3, 0.0)):
            b = band(lo, hi)
            if b is None:
                continue
            c0, c1 = b
            S.append(real(tile, Solid(lambda p, c0=c0, c1=c1: sd_profile(p, a0, a1, c0, c1, zs, 0.8), mat=roof_mat,
                                      glass=glass, snow=glass == 0), "front"))
        # lattice arch ribs every quarter tile, just under the roof
        for ar in every(tile, 1 / 4, 0.0, gap=0.03):
            S.append(real(tile, Solid(lambda p, ar=ar: sd_profile(p, ar - 0.005, ar + 0.005, 0.0, 1.0,
                                                                  lambda c: zs(c) - 1.8, 1.8), o["steel"]), "front"))
        # columns at the springings
        col_c = {0: 0.0, 2: 1.0}.get(piece)
        if col_c is not None:
            part = "back" if col_c == 0.0 else "front"
            for ar in every(tile, 1 / 4, 0.0, gap=0.03):
                S.append(real(tile, Solid(lambda p, ar=ar: sd_box(p, (ar - 0.012, col_c - 0.012, 0), (ar + 0.012, col_c + 0.012,
                                                                                                     o["spring"] + 1)),
                                          o["steel"]), part))
            # eaves girder along the springing
            S.append(real(tile, Solid(lambda p: sd_box(p, (a0, col_c - 0.016, o["spring"] - 1.5), (a1, col_c + 0.016,
                                                                                                    o["spring"] + 1.5)),
                                      o["steel"]), part))
        # glazed gables at the station ends
        for flag, ae, part in ((tile.end_a0, a0, "back"), (tile.end_a1, a1, "front")):
            if not flag:
                continue

            def gable(p, ae=ae):
                x, y, z = p
                c = y / TW
                zt = zs(np.clip(c, 0, 1)) / 0.866
                da = np.abs(x - ae * TW) - 0.4
                dz = np.maximum((o["spring"] - 4) / 0.866 - z, z - zt)
                return np.maximum(np.maximum(da, dz * 0.7), np.maximum(-y, y - TW))

            def gable_mat(ctx):
                s = piece + ctx.c
                grid = (np.mod(s, 0.08) < 0.012) | (np.mod(ctx.z, 3.0) < 0.4)
                return np.where(grid[:, None], np.array((112, 118, 122), float), np.array(o["glass"], float))
            S.append(real(tile, Solid(gable, mat=gable_mat, glass=0.55, snow=False), part))

            def iron(p, ae=ae):
                return sd_box(p, (ae - 0.005, 0.0, o["spring"] - 5.5), (ae + 0.005, 1.0, o["spring"] - 3.5))
            S.append(real(tile, Solid(iron, o["steel"]), part))
        return S
    return model


# ----------------------------------------------------------------- uncovered platforms
LED = (0xE3, 0xE3, 0xFF)       # always-lit specials for the lamp heads: white LED,
SODIUM = (0xFF, 0xFF, 0x53)    # the old yellow lamps
SIGN_BLUE = hexrgb(0x1F3F94)   # the railway station name boards


def lamps(tile, post, head=LED, kind="led", at=(0.25,), h=27.0 / 1.8):
    """Platform lamps on the platform-side tile edge (c = 0, split between two
    tiles of an island like the canopy columns). kind: 'led' a flat head on a
    short arm over the platform, 'cobra' a curved arm, 'mushroom' a round cap
    on the post, 'globe' a ball."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = []
    for al in at:
        if not a0 <= al <= a1:
            continue
        S.append(Solid(lambda p, al=al: sd_cyl_z(p, al, 0.0, 0.010, PLAT_Z, h), post, part=sp, snow=False))
        if kind == "mushroom":
            S.append(Solid(lambda p, al=al: sd_cyl_z(p, al, 0.0, 0.050, h, h + 0.8), post, part=sp))
            S.append(Solid(lambda p, al=al: sd_cyl_z(p, al, 0.0, 0.032, h - 0.7, h), head, part=sp, lit=head))
        elif kind == "globe":
            S.append(Solid(lambda p, al=al: sd_capsule(p, (al, 0.0, h + 0.9), (al, 0.0, h + 0.9), 1.6), head, part=sp, lit=head))
        else:
            rise = 1.0 if kind == "cobra" else 0.0
            S.append(Solid(lambda p, al=al: sd_capsule(p, (al, 0.0, h - 0.2), (al, 0.09, h + rise), 0.5), post, part=sp,
                           snow=False))
            S.append(Solid(lambda p, al=al: sd_box(p, (al - 0.014, 0.05, h + rise - 0.55), (al + 0.014, 0.125, h + rise)), head,
                           part=sp, lit=head))
            S.append(Solid(lambda p, al=al: sd_box(p, (al - 0.016, 0.045, h + rise), (al + 0.016, 0.13, h + rise + 0.45)), post,
                           part=sp))
    return S


def name_board(tile, colour=SIGN_BLUE, text=(240, 240, 240), a=0.62, w=0.12, z=(7.0, 9.4), post=(120, 124, 130)):
    """The station name board on two posts, facing the track: a white line of
    letters on the board"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    if not (a0 <= a - w and a + w <= a1):
        return []

    def mat(ctx):
        zm = (z[0] + z[1]) / 2
        letters = (np.abs(ctx.z - zm) < 0.45) & (np.abs(ctx.a - a) < w * 0.8) & (np.mod(ctx.a, 0.022) < 0.015)
        return np.where(letters[:, None], np.array(text, float), np.array(colour, float))
    S = [Solid(lambda p: sd_box(p, (a - w, 0.012, z[0]), (a + w, 0.026, z[1])), mat=mat, part=sp, snow=False)]
    for ap in (a - w * 0.7, a + w * 0.7):
        S.append(Solid(lambda p, ap=ap: sd_box(p, (ap - 0.005, 0.014, PLAT_Z), (ap + 0.005, 0.024, z[0])), post, part=sp, snow=False))
    return S


def platform_furniture(tile, bench=(120, 96, 70), bin_col=(90, 94, 98), a=0.40):
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = []
    if a0 <= a - 0.07 and a + 0.07 <= a1:
        S.append(Solid(lambda p: sd_box(p, (a - 0.07, 0.03, PLAT_Z + 1.1), (a + 0.07, 0.075, PLAT_Z + 1.7)), bench, part=sp))
        S.append(Solid(lambda p: sd_box(p, (a - 0.07, 0.03, PLAT_Z + 1.7), (a + 0.07, 0.038, PLAT_Z + 3.0)), bench, part=sp))
        S.append(Solid(lambda p: sd_cyl_z(p, a + 0.105, 0.05, 0.012, PLAT_Z, PLAT_Z + 2.2), bin_col, part=sp))
    return S


def open_platform(base=(184, 182, 176), tactile=True, post=(150, 154, 158), kind="led", head=LED, sign=SIGN_BLUE,
                  text=(240, 240, 240), bench=(120, 96, 70), fence=None, line=None):
    """The part of a platform beyond its roof: the same slab as the covered
    object of the station (so the two join without a seam), a lamp, the name
    board, a bench and a bin. fence: colour of a railing along the back."""
    def model(tile):
        S = [platform(tile, base=base, tactile=tactile, line=line)]
        S += lamps(tile, post, head, kind)
        if tile.end_a0 or tile.end_a1:      # the name stands at the platform's ends, not on every tile
            S += name_board(tile, sign, text)
        S += platform_furniture(tile, bench)
        if fence:
            sp = side(tile)
            a0, a1 = ends(tile, 0.04)
            for z in (4.0, 5.6):
                S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.004, z - 0.3), (a1, 0.012, z + 0.3)), fence, part=sp, snow=False))
            for ar in every(tile, 1 / 8):
                S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.002, PLAT_Z), (ar + 0.005, 0.014, 5.9)), fence, part=sp,
                               snow=False))
        return S
    model.island = True
    return model


MODELS = {
    "rail_masarykovo": masarykovo,
    "rail_hln_vault": hln_vault,
    "rail_hln_butterfly": hln_butterfly,
    "rail_zahradni_mesto": zahradni_mesto,
    "rail_holesovice": holesovice,
    "rail_smichov": smichov,
    "rail_vystaviste": vystaviste,
    "rail_vysocany": vysocany,
    "rail_radotin": radotin,
    "rail_eden": eden,
    "rail_hostivar": hostivar,
    "rail_smichov_1956": smichov_1956,
    "rail_bubny": bubny,
    "rail_fanta_left": fanta(0),
    "rail_fanta_crown": fanta(1),
    "rail_fanta_right": fanta(2),
    # the uncovered parts of the same platforms
    "rail_hln_open": open_platform(post=(74, 71, 67), line=YELLOW),
    "rail_masarykovo_open": open_platform(base=MAS_BASE, tactile=False, post=hexrgb(0x33473B), kind="globe",
                                          head=SODIUM, bench=hexrgb(0x5B4535)),
    "rail_bubny_open": open_platform(base=(176, 174, 170), post=hexrgb(0xBDB9B2)),
    "rail_zahradni_mesto_open": open_platform(post=(176, 180, 184), bench=(142, 92, 60), line=YELLOW),
    "rail_holesovice_open": open_platform(base=HOL_BASE, post=HOL_BLUE, kind="cobra", head=SODIUM, bench=HOL_BLUE, line=YELLOW),
    "rail_smichov_open": open_platform(base=SMI_BASE, post=hexrgb(0x2B2D30), bench=(142, 92, 60), line=YELLOW),
    "rail_smichov_1956_open": open_platform(base=SMO_BASE, tactile=False, post=(150, 152, 150), kind="cobra", head=SODIUM),
    "rail_vystaviste_open": open_platform(base=(180, 182, 184), post=hexrgb(0x2B2E31), bench=(46, 50, 54), line=YELLOW),
    "rail_vysocany_open": open_platform(base=GREY_BASE, post=(52, 58, 66), bench=(46, 50, 54), line=YELLOW),
    "rail_radotin_open": open_platform(base=GREY_BASE, post=(46, 52, 60), bench=(46, 50, 54), sign=hexrgb(0x1F3A7A), line=YELLOW),
    "rail_eden_open": open_platform(base=GREY_BASE, post=hexrgb(0xCDD0D2), bench=(176, 180, 182), line=YELLOW),
    "rail_hostivar_open": open_platform(base=GREY_BASE, post=(170, 174, 176), bench=HOS_RED, line=YELLOW),
}

CANOPIES = ("rail_masarykovo", "rail_hln_vault", "rail_hln_butterfly", "rail_zahradni_mesto", "rail_holesovice", "rail_smichov",
            "rail_smichov_1956", "rail_vysocany", "rail_radotin", "rail_eden", "rail_hostivar")
for _k in CANOPIES:
    MODELS[_k].island = True
for _k in CANOPIES + ("rail_vystaviste",):
    MODELS[_k].rooflights = {}  # glazed where the stretched canopy falls over a train (core.rooflights)
for _k in ("rail_bubny", "rail_fanta_left", "rail_fanta_crown", "rail_fanta_right"):
    MODELS[_k].rooflights = {"min_area": 0.01}  # glazed where the stretched roof or wall falls over a train

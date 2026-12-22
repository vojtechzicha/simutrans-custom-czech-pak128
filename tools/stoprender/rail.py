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
    """Masarykovo nádraží (1862 roofs): a row of green cast-iron columns along
    the island with ornamental curved brackets, carrying a low-pitched roof
    with a dark timber-boarded soffit, its ridge over the columns, and a
    timber valance along the eaves."""
    green, timber, roof, valance = hexrgb(0x2E4D3C), hexrgb(0x4A3A30), (120, 122, 124), hexrgb(0x5B4535)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile, base=(170, 166, 158), tactile=False)]

    def rz(c):
        return 17.5 - 3.0 * np.clip(c / CAN_C, 0, 1)

    def roof_mat(ctx):
        up = ctx.n[:, 2] > 0.5
        out = np.where(up[:, None], noisy(roof, ctx, 6), noisy(timber, ctx, 6))
        seam = up & (np.mod(ctx.a, 0.03) < 0.005)
        return np.where(seam[:, None], out - 16, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.1), mat=roof_mat, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.008, 13.2), (a1, CAN_C + 0.002, 14.6)), valance, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.012, PLAT_Z, 17.3), green, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.019, PLAT_Z, PLAT_Z + 1.2), green, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.0, 0.018, 15.8, 16.6), green, part=sp))   # capital
        # curved brackets out to the roof, both along the platform and across it
        for p0, p1 in (((ar, 0.0, 12.5), (ar, 0.12, 16.6)), ((ar, 0.0, 13.5), (ar - 0.07, 0.0, 16.8)),
                       ((ar, 0.0, 13.5), (ar + 0.07, 0.0, 16.8))):
            S.append(Solid(lambda p, p0=p0, p1=p1: sd_capsule(p, p0, p1, 0.45), green, part=sp))
    return S


# ----------------------------------------------------------------- Praha hl.n. platforms 5-7 and extensions
def hln_vault(tile):
    """Praha hl.n. platforms 5-7 (1994): a shallow segmental barrel vault over
    each island, echoing the Fanta hall, in translucent white corrugated sheet
    (tan from above) on curved purlins, carried by two rows of dark steel
    columns with a lattice edge girder."""
    dark, sheet_top, sheet_under = hexrgb(0x4A4743), hexrgb(0xC8AE8C), hexrgb(0xE8E6DD)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile)]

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
    return S


def hln_butterfly(tile):
    """Praha hl.n., the 2008-09 extensions of platforms 1-4 beyond the hall:
    butterfly (V-profile) canopies, dark grey, on one central row of slim
    paired steel columns."""
    grey = hexrgb(0x3F4448)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile)]

    def vz(c):
        return 14.0 + 3.2 * np.clip(c / CAN_C, 0, 1)

    def mat(ctx):
        up = ctx.n[:, 2] > 0.3
        return np.where(up[:, None], noisy((112, 116, 120), ctx, 5), noisy(grey, ctx, 4))
    S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.9), mat=mat, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.008, 16.0), (a1, CAN_C, 18.1)), grey, part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        for da in (-0.012, 0.012):
            S.append(Solid(lambda p, ar=ar, da=da: sd_cyl_z(p, ar + da, 0.0, 0.006, PLAT_Z, 14.2), grey, part=sp))
    return S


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
    S = [platform(tile)]
    S += flat_canopy(tile, z=15.0, thick=0.9, soffit=hexrgb(0xB7C73F), top=(196, 198, 196), col=hexrgb(0x3A3D40),
                     fascia=ZM_RIM, fascia_h=0.9, col_c=0.03, col_square=True, col_r=0.01)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    top, rim, low = 15.95, 15.2, 12.3

    def band(striped):
        def mat(ctx):
            out = noisy(ZM_LIME, ctx, 4)
            if striped and look != "plain":
                dark = np.mod(ctx.a * 8 + (ctx.z - low) * 0.16, 1.0) < 0.40
                out = np.where(dark[:, None], noisy(ZM_GREEN, ctx, 4), out)
            if striped and look == "patches":
                grey = np.abs(ctx.a - 0.5) + (ctx.z - low) * 0.012 < 0.20
                out = np.where(grey[:, None], noisy((168, 170, 170), ctx, 4), out)
            return np.where((ctx.z > rim)[:, None], noisy(ZM_RIM, ctx, 3), out)
        return mat
    for c0, c1 in ((CAN_C - 0.012, CAN_C), (-0.01, 0.010)) if tile.near else ((CAN_C - 0.012, CAN_C),):
        S.append(Solid(lambda p, c0=c0, c1=c1: sd_box(p, (a0, c0, low), (a1, c1, top)), mat=band(True), part=sp))
    for end, x0, x1 in ((tile.end_a0, a0, a0 + 0.012), (tile.end_a1, a1 - 0.012, a1)):
        if end:
            S.append(Solid(lambda p, x0=x0, x1=x1: sd_box(p, (x0, -0.01, low), (x1, CAN_C, top)), mat=band(False), part=sp))
    tz0, tz1, tc = 15.9, 20.0, 0.14
    S.append(Solid(lambda p: sd_box(p, (a0, tc - 0.006, tz1 - 0.5), (a1, tc + 0.006, tz1 + 0.5)), (204, 206, 208), part=sp))
    for ar in every(tile, 1 / 8, gap=0.04):
        for d in (1, -1):
            nxt = ar + d / 16
            if a0 - 1e-6 <= nxt <= a1 + 1e-6:
                S.append(Solid(lambda p, ar=ar, nxt=nxt: sd_capsule(p, (ar, tc, tz0), (nxt, tc, tz1), 0.35),
                               (204, 206, 208), part=sp, snow=False))
    return S


def holesovice(tile):
    """Praha-Holešovice (1985): long flat canopies of exposed steel beams with
    a dark mesh soffit on one row of square blue steel columns."""
    S = [platform(tile)]
    S += flat_canopy(tile, z=14.5, thick=1.6, soffit=hexrgb(0x4A4D50), top=(150, 152, 154), fascia=(92, 96, 100),
                     col=hexrgb(0x2F5C99), col_c=0.06, col_square=True, col_r=0.011)
    sp = side(tile)
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, -0.01, 13.6), (ar + 0.005, CAN_C, 14.6)), (70, 74, 80), part=sp))
    return S


def smichov(tile):
    """Praha-Smíchov (2026): flat canopies with tapered tray edges and a light
    grey soffit on a central row of dark anthracite round columns."""
    S = [platform(tile)]
    S += flat_canopy(tile, z=15.0, thick=1.8, soffit=hexrgb(0xC7CACC), top=(186, 188, 188), col=hexrgb(0x2B2D30),
                     col_c=0.0, col_r=0.013, taper=0.8)
    return S


def vystaviste(tile):
    """Praha-Výstaviště (2025): a flat canopy with a deep boxy fascia in beige
    panels on dark steel columns along the back edge, full-height glass
    screens behind the platform."""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [platform(tile)]
    S += flat_canopy(tile, z=15.0, thick=1.2, soffit=(196, 192, 184), top=(170, 168, 162), fascia=hexrgb(0xCFC6B4),
                     fascia_h=3.4, col=hexrgb(0x2B2E31), col_c=0.03, col_r=0.009, col_square=True, step=1 / 4)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.004, PLAT_Z), (a1, 0.012, 15.0)), (186, 210, 214), part=sp, glass=0.6,
                   snow=False))
    return S


def sz2020(trim):
    """The 2020s SŽ Prague canopy (Vysočany, Radotín, Eden): a long thin light
    flat canopy with tapered edges on one central row of square columns,
    platform only; the trim differs per station."""
    def model(tile):
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)
        S = [platform(tile)]
        if trim == "vysocany":
            S += flat_canopy(tile, z=15.0, thick=1.2, soffit=(240, 240, 238), top=(214, 214, 210), col=(240, 240, 238),
                             col_c=0.0, col_square=True, col_r=0.012, taper=0.6, fascia_glass=hexrgb(0x4FB3C8))
            for ar in every(tile, 1 / 10):
                S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.006, 0.0, 14.7), (ar + 0.006, CAN_C - 0.01, 15.0)),
                               hexrgb(0x3C3F44), part=sp))
        elif trim == "radotin":
            S += flat_canopy(tile, z=15.0, thick=1.4, soffit=(244, 244, 242), top=(214, 214, 210), col=(242, 242, 240),
                             col_c=0.0, col_square=True, col_r=0.012, taper=0.6, fascia=hexrgb(0x1F3A7A), fascia_h=1.0)
            S.append(Solid(lambda p: sd_box(p, (max(a0, 0.3), 0.004, PLAT_Z), (min(a1, 0.7), 0.012, 11.0)), (190, 210, 216),
                           part=sp, glass=0.55, snow=False))
            S.append(Solid(lambda p: sd_box(p, (max(a0, 0.3), 0.002, 10.4), (min(a1, 0.7), 0.014, 11.2)), (40, 44, 50),
                           part=sp))
        else:   # eden
            S += flat_canopy(tile, z=15.0, thick=1.2, soffit=hexrgb(0xCDD0D2), top=(196, 198, 198), col=hexrgb(0xCDD0D2),
                             col_c=0.0, col_square=True, col_r=0.013, taper=0.6)
            if a0 <= 0.5 <= a1:
                S.append(Solid(lambda p: sd_box(p, (0.42, CAN_C - 0.03, 12.6), (0.58, CAN_C - 0.022, 14.6)), hexrgb(0x1F3A7A),
                               part=sp))
        return S
    return model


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
FANTA = dict(spring=21.0, rise=21.0, steel=hexrgb(0x9EA3A6), sheet=hexrgb(0x55595D), glass=(220, 228, 232))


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
        S = [platform(tile)]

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
    "rail_vysocany": sz2020("vysocany"),
    "rail_radotin": sz2020("radotin"),
    "rail_eden": sz2020("eden"),
    "rail_bubny": bubny,
    "rail_fanta_left": fanta(0),
    "rail_fanta_crown": fanta(1),
    "rail_fanta_right": fanta(2),
    # the uncovered parts of the same platforms
    "rail_hln_open": open_platform(post=(74, 71, 67)),
    "rail_masarykovo_open": open_platform(base=(170, 166, 158), tactile=False, post=hexrgb(0x2E4D3C), kind="globe",
                                          head=SODIUM, bench=hexrgb(0x5B4535)),
    "rail_bubny_open": open_platform(base=(176, 174, 170), post=hexrgb(0xBDB9B2)),
    "rail_zahradni_mesto_open": open_platform(post=hexrgb(0x3A3D40), bench=hexrgb(0xB7C73F)),
    "rail_holesovice_open": open_platform(post=hexrgb(0x2F5C99), kind="cobra", head=SODIUM),
    "rail_smichov_open": open_platform(post=hexrgb(0x2B2D30)),
    "rail_vystaviste_open": open_platform(post=hexrgb(0x2B2E31), bench=hexrgb(0xCFC6B4)),
    "rail_vysocany_open": open_platform(post=(236, 236, 234)),
    "rail_radotin_open": open_platform(post=(236, 236, 234), sign=hexrgb(0x1F3A7A)),
    "rail_eden_open": open_platform(post=hexrgb(0xCDD0D2)),
}

for _k in ("rail_masarykovo", "rail_hln_vault", "rail_hln_butterfly", "rail_zahradni_mesto", "rail_holesovice",
           "rail_smichov", "rail_vysocany", "rail_radotin", "rail_eden"):
    MODELS[_k].island = True

for _k in ("rail_masarykovo", "rail_hln_vault", "rail_hln_butterfly", "rail_zahradni_mesto", "rail_holesovice",
           "rail_smichov", "rail_vystaviste", "rail_vysocany", "rail_radotin", "rail_eden"):
    MODELS[_k].rooflights = {}  # glazed where the stretched canopy falls over a train (core.rooflights)
for _k in ("rail_bubny", "rail_fanta_left", "rail_fanta_crown", "rail_fanta_right"):
    MODELS[_k].rooflights = {"min_area": 0.01}  # glazed where the stretched roof or wall falls over a train

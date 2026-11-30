"""Prague metro stations that show above ground, as 16-layout rail stops.

Each model is a function tile -> [Solid], written in the canonical frame of
core.py: the tile's own platform on the far side (small c), the track axis at
c = 0.5. A hall that spans two tracks is drawn half per track tile:

    side platforms (Střížkov, Motol, Černý Most): the crown of the roof at
        c = 1, the edge between the two tracks; each tile carries its own
        platform and outer wall. Built as two tracks whose platforms face
        away from each other.
    island platform (Luka, Depo Hostivař): the crown at c = 0, over the
        middle of the island; each tile carries its half of the island.

Which of the two a pair of tracks becomes is the engine's choice (layout bit
8): a track built next to a stop on its neighbour takes the opposite side of
it. See station.yaml for the build order.

Heights in screen px at 4 px/m, but the halls are drawn at the height of the
native pak128.cs halls (roof about 36-48 px), not at true scale: a cell has
only about 64 px above the far tile corner.
"""
from __future__ import annotations

import numpy as np

from core import (Solid, TW, sd_box, sd_capsule, sd_cyl_z, sd_profile)

EDGE = 0.115          # platform edge from the track axis (as gen_platforms.py)
PLAT_H = 4.0          # metro platform height, px (1.1 m)
TRAIN_TOP = 22.0      # highest point of a metro car above the ground, px


def hexrgb(h):
    return ((h >> 16) & 255, (h >> 8) & 255, h & 255)


def noisy(base, ctx, var=6):
    b = np.array(base, float)
    return b + (ctx.n1[:, None] - 0.5) * var


def ends(tile, gap=0.03):
    """a range of the hall on this tile: closed where the station ends."""
    return (gap if tile.end_a0 else 0.0), (1 - gap if tile.end_a1 else 1.0)


def side(tile):
    """The part of things on the platform side (canonical small c): behind the
    vehicle on a far-side tile, in front of it when the layout mirrors them
    to the near side."""
    return "front" if tile.near else "back"


# ----------------------------------------------------------------- shared pieces
def platform(tile, c_back, color=(196, 195, 190), edge_line=(232, 200, 40), z=PLAT_H, edge_col=(220, 220, 214)):
    part = side(tile)
    a0, a1 = ends(tile, 0.05)
    c_edge = 0.5 - EDGE

    def mat(ctx):
        out = noisy(color, ctx, 6)
        # paving joints across the platform
        j = (np.mod(ctx.a, 0.0625) < 0.006)
        out = np.where(j[:, None], out - 14, out)
        band = ctx.c > c_edge - 0.03
        out = np.where(band[:, None], noisy(edge_col, ctx, 4), out)
        line = (ctx.c > c_edge - 0.045) & (ctx.c < c_edge - 0.034)
        out = np.where(line[:, None], np.array(edge_line, float), out)
        return out
    return Solid(lambda p: sd_box(p, (a0, c_back, -2), (a1, c_edge, z)), mat=mat, part=part)


# ----------------------------------------------------------------- Střížkov
STRIZKOV = dict(
    wall_c=0.07,          # outer glass wall
    eave=17.0,            # roof edge height over the wall, px
    crown=34.0,           # roof height at the middle of the hall (c = 1), px
    arch_c=0.36,          # the white arch, over the platform
    arch_z=47.0,          # its top, px
    white=hexrgb(0xE6ECEE),
    red=hexrgb(0xE5483A),
    wallglass=hexrgb(0x2E4A44),
    roofglass=(196, 222, 232),
)


def strizkov(tile, o=STRIZKOV):
    S = []
    wc, eave, crown = o["wall_c"], o["eave"], o["crown"]
    a0, a1 = ends(tile)

    def roof_z(c):
        t = np.clip((1 - c) / (1 - wc), 0, 1)
        return eave + (crown - eave) * np.sqrt(np.clip(1 - t ** 2, 0, 1))

    # platform and the red handrail along its back, by the glass wall
    S.append(platform(tile, wc + 0.01))
    pa0, pa1 = ends(tile, 0.05)
    sp = side(tile)
    S.append(Solid(lambda p: sd_box(p, (pa0, wc + 0.03, PLAT_H + 3.2), (pa1, wc + 0.045, PLAT_H + 4.2)), o["red"], part=sp))

    # outer wall: dark green-grey glass, opaque panels at platform level
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.008, 0), (a1, wc + 0.004, eave)), o["wallglass"], glass=0.5, snow=False, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.009, 0), (a1, wc + 0.005, PLAT_H + 3)), (70, 92, 88), part=sp))

    # Y columns: a trunk splitting into two branches that carry the eave
    for k in range(4):
        ac = (k + 0.5) / 4
        if ac < a0 or ac > a1:
            continue
        trunk_top = eave * 0.45

        def col(p, ac=ac):
            d = sd_capsule(p, (ac, wc, 0), (ac, wc, trunk_top), 1.3)
            d = np.minimum(d, sd_capsule(p, (ac, wc, trunk_top), (ac - 0.1, wc + 0.01, eave), 1.0))
            return np.minimum(d, sd_capsule(p, (ac, wc, trunk_top), (ac + 0.1, wc + 0.01, eave), 1.0))
        S.append(Solid(col, o["white"], part=sp))

    # eave beam
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.012, eave - 1.0), (a1, wc + 0.02, eave + 1.2)), o["white"], part="front"))

    # glass roof with white ribs across it every eighth of a tile
    S.append(Solid(lambda p: sd_profile(p, a0, a1, wc, 1.0, roof_z, 0.8), o["roofglass"], part="front", glass=0.78, snow=False))
    for k in range(7):
        ar = k / 6
        if ar < a0 - 1e-6 or ar > a1 + 1e-6:
            continue

        def rib(p, ar=ar):
            return sd_profile(p, ar - 0.006, ar + 0.006, wc, 1.0, lambda c: roof_z(c) + 0.6, 1.4)
        S.append(Solid(rib, o["white"], part="front"))
    # purlin along the crown and one halfway up
    for cp in (0.55,):
        S.append(Solid(lambda p, cp=cp: sd_profile(p, a0, a1, cp - 0.01, cp + 0.01, lambda c: roof_z(c) + 0.6, 1.2), o["white"], part="front"))

    # hall ends: glass gables
    if tile.end_a0:
        S.append(Solid(lambda p: _gable(p, a0, wc, roof_z), o["roofglass"], part="back", glass=0.7, snow=False))
    if tile.end_a1:
        S.append(Solid(lambda p: _gable(p, a1, wc, roof_z), o["roofglass"], part="front", glass=0.7, snow=False))

    # the white arch over the hall; on the end tiles it comes down to its foot
    az, ac = o["arch_z"], o["arch_c"]

    def arch_z(a):
        z = np.full_like(a, az)
        if tile.end_a0:
            t = np.clip(a / 0.95, 0, 1)
            z = np.minimum(z, az * np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)))
        if tile.end_a1:
            t = np.clip((1 - a) / 0.95, 0, 1)
            z = np.minimum(z, az * np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)))
        return z

    def arch(p):
        x, y, zz = p
        a = x / TW
        zt = arch_z(a) * (1 / 0.866)
        dz = np.maximum(zz - zt, (zt - 3.6 * (1 / 0.866)) - zz) * 0.35
        dc = np.abs(y - ac * TW) - 0.018 * TW
        da = np.maximum(-x, x - TW)
        return np.maximum(np.maximum(dz, dc), da)
    S.append(Solid(arch, o["white"], part="front"))
    # hangers from the arch down to the roof
    for k in range(4):
        ah = (k + 0.25) / 4
        if not (a0 <= ah <= a1):
            continue
        top = float(arch_z(np.array([ah]))[0]) - 3
        bot = float(roof_z(np.array([ac]))[0])
        if top > bot + 2:
            S.append(Solid(lambda p, ah=ah, top=top, bot=bot: sd_capsule(p, (ah, ac, bot), (ah, ac, top), 0.35),
                           (200, 206, 210), part="front", snow=False))
    return S


def _gable(p, a_end, wc, roof_z):
    x, y, z = p
    a, c = x / TW, y / TW
    zt = roof_z(np.clip(c, wc, 1.0)) * (1 / 0.866)
    da = np.abs(x - a_end * TW) - 0.4
    dz = np.maximum(-z, z - zt)
    dc = np.maximum(wc * TW - y, y - TW)
    return np.maximum(np.maximum(da, dz * 0.7), dc)


# ----------------------------------------------------------------- shared hall kit
def wall_part(tile):
    """Things on the side away from the platform (canonical large c): in front
    of the vehicle on a far-side tile, behind it when mirrored."""
    return "back" if tile.near else "front"


def ellipse_rise(c_lo, z_lo, c_hi, z_hi, crown_at_hi=True):
    """Roof underside rising as a quarter ellipse from (c_lo, z_lo) to the crown."""
    def z(c):
        if crown_at_hi:
            t = np.clip((c_hi - c) / (c_hi - c_lo), 0, 1)
        else:
            t = np.clip((c - c_lo) / (c_hi - c_lo), 0, 1)
        return z_lo + (z_hi - z_lo) * np.sqrt(np.clip(1 - t ** 2, 0, 1))
    return z


def vault(tile, c_lo, c_hi, z_fn, color, glass=0.0, thick=0.8, ribs=0, rib_color=None, rib_w=0.006,
          rib_h=1.4, mat=None, snow=True):
    """A roof shell over the tile's a range between c_lo and c_hi with its
    underside at z_fn(c), plus `ribs` evenly spaced ribs per tile across it."""
    a0, a1 = ends(tile)
    S = [Solid(lambda p: sd_profile(p, a0, a1, c_lo, c_hi, z_fn, thick), color, part="front",
               glass=glass, mat=mat, snow=snow and glass == 0)]
    for k in range(ribs + 1):
        ar = k / ribs if ribs else None
        if ar is None or ar < a0 - 1e-6 or ar > a1 + 1e-6:
            continue
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - rib_w, ar + rib_w, c_lo, c_hi,
                                                   lambda c: z_fn(c) + thick * 0.5, rib_h),
                       rib_color, part="front"))
    return S


def gables(tile, c_lo, c_hi, z_fn, color, glass=0.0, z0=0.0):
    """Close the hall at the station ends with a wall up to the roof line."""
    S = []
    a0, a1 = ends(tile)
    for flag, ae, part in ((tile.end_a0, a0, "back"), (tile.end_a1, a1, "front")):
        if not flag:
            continue

        def g(p, ae=ae):
            x, y, z = p
            c = y / TW
            zt = z_fn(np.clip(c, c_lo, c_hi)) * (1 / 0.866)
            da = np.abs(x - ae * TW) - 0.45
            dz = np.maximum(z0 / 0.866 - z, z - zt)
            dc = np.maximum(c_lo * TW - y, y - c_hi * TW)
            return np.maximum(np.maximum(da, dz * 0.7), dc)
        S.append(Solid(g, color, part=part, glass=glass, snow=False))
    return S


def stripes_mat(base, along_c=True, period=0.02, dark=10):
    """Corrugated sheet: light / dark stripes running down the slope."""
    def m(ctx):
        out = noisy(base, ctx, 4)
        coord = ctx.a if along_c else ctx.c
        s = np.mod(coord, period) < period / 2
        return np.where(s[:, None], out - dark, out)
    return m


# ----------------------------------------------------------------- Rajská zahrada
RAJSKA = dict(blue=hexrgb(0x2B5A93), rib=hexrgb(0x3F7CC0), glass=hexrgb(0x7DA8DC), white=hexrgb(0xE4ECF2),
              plinth=hexrgb(0x2A303A), navy=hexrgb(0x16304A), orange=hexrgb(0xF2902A))


def rajska_zahrada(tile, o=RAJSKA):
    """Kotas's blue glass half-vault lying in the slope: a dark plinth, the vault
    rising from it on blue arch ribs to a white crown band; the operations
    block with its round-windowed vent stack at the station's west/north end."""
    S = []
    wc = 0.06
    plinth = 7.0
    zf = ellipse_rise(wc, plinth, 1.0, 36.0)
    sp = side(tile)
    a0, a1 = ends(tile)
    S.append(platform(tile, wc + 0.01))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.01, 0), (a1, wc + 0.01, plinth)), o["plinth"], part=sp))
    # orange balcony band along the back of the platform
    S.append(Solid(lambda p: sd_box(p, (a0, wc + 0.012, PLAT_H + 3), (a1, wc + 0.03, PLAT_H + 4.4)), o["orange"], part=sp))

    def glass_mat(ctx):
        out = noisy(o["glass"], ctx, 5)
        crown = ctx.c > 0.86
        out = np.where(crown[:, None], np.array(o["white"], float), out)
        # horizontal glazing bars every few px of height
        bar = np.mod(ctx.z, 7.0) < 0.9
        return np.where((bar & ~crown)[:, None], np.array(o["blue"], float), out)
    S += vault(tile, wc, 1.0, zf, None, glass=0.6, mat=glass_mat, ribs=4, rib_color=o["rib"], rib_w=0.01, rib_h=2.2)
    S += gables(tile, wc, 1.0, zf, o["glass"], glass=0.5, z0=plinth)
    if tile.end_a0 and not tile.near:
        # vent stack with portholes on the end tile of the first track only
        def stack(p):
            return sd_cyl_z(p, 0.12, 0.2, 0.07, 0, 56)

        def stack_mat(ctx):
            out = noisy(o["white"], ctx, 4)
            ang = np.arctan2(ctx.c - 0.2, ctx.a - 0.12)
            port = (np.mod(ctx.z, 9.0) > 4.5) & (np.mod(ctx.z, 9.0) < 7.5) & (np.mod(ang, 0.9) < 0.4) & (ctx.z > 12)
            band = (ctx.z > 48) & (ctx.z < 52)
            out = np.where(port[:, None], np.array(o["navy"], float), out)
            return np.where(band[:, None], np.array(o["blue"], float), out)
        S.append(Solid(stack, mat=stack_mat, part=sp))
        S.append(Solid(lambda p: sd_cyl_z(p, 0.12, 0.2, 0.075, 55, 58), o["blue"], part=sp))
    return S


# ----------------------------------------------------------------- Nemocnice Motol
MOTOL = dict(stone=hexrgb(0xB6B3AA), teal=hexrgb(0x598684), rib=(196, 198, 200), glass=(206, 224, 228),
             timber=hexrgb(0x8A7356), timber_dark=hexrgb(0x6E5A42), roof=(150, 150, 146))


def nemocnice_motol(tile, o=MOTOL):
    """Sýs's station set into the hillside along Kukulova: the long side wall
    clad in horizontal timber boards under a light grey coping, a low glass
    vault on close grey ribs behind it over the tracks, and the taller timber
    vestibule block with its rounded roof edge at the first track's end."""
    S = []
    wc = 0.07
    wall_h = 15.0
    zf = ellipse_rise(wc, wall_h, 1.0, 30.0)
    sp = side(tile)
    a0, a1 = ends(tile)
    S.append(platform(tile, wc + 0.01))

    def timber(ctx):
        out = noisy(o["timber"], ctx, 10)
        boards = np.mod(ctx.z, 1.6) < 0.45
        out = np.where(boards[:, None], np.array(o["timber_dark"], float), out)
        # a few slit windows low in the wall
        win = (ctx.z > 4) & (ctx.z < 6.2) & (np.mod(ctx.a, 0.5) > 0.12) & (np.mod(ctx.a, 0.5) < 0.38)
        return np.where(win[:, None], np.array((62, 72, 78), float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.012, 0), (a1, wc + 0.006, wall_h)), mat=timber, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.016, wall_h - 0.4), (a1, wc + 0.01, wall_h + 1.0), r=0.4),
                   o["roof"], part=sp))
    S += vault(tile, wc, 1.0, zf, o["glass"], glass=0.74, ribs=8, rib_color=o["rib"], rib_w=0.007, rib_h=1.6)
    S += gables(tile, wc, 1.0, zf, o["glass"], glass=0.7, z0=wall_h)
    if tile.end_a0 and not tile.near:
        def block(p):
            return sd_box(p, (0.02, 0.0, 0), (0.34, 0.3, 25), r=2.5)

        def block_mat(ctx):
            out = timber(ctx)
            top = ctx.n[:, 2] > 0.8
            return np.where(top[:, None], np.array(o["roof"], float), out)
        S.append(Solid(block, mat=block_mat, part=sp))
    return S


# ----------------------------------------------------------------- Černý Most
CERNY = dict(wall=hexrgb(0xE2DCD6), wall_dark=hexrgb(0xB9B2AC), roof=(176, 174, 170), green=hexrgb(0x55B062),
             vault=hexrgb(0x8FB0A4), win=(70, 84, 92))


def cerny_most(tile, o=CERNY):
    """Martínková's terminus: an enclosed off-white concrete hall with a flat
    roof, small windows in the side walls, a green-glazed barrel vault along
    the middle of the roof and green railings on its edge."""
    S = []
    wc = 0.05
    h = 30.0
    sp = side(tile)
    a0, a1 = ends(tile)
    S.append(platform(tile, wc + 0.01))

    def wall_mat(ctx):
        out = noisy(o["wall"], ctx, 5)
        win = (ctx.z > 17) & (ctx.z < 21) & (np.mod(ctx.a, 0.125) > 0.03) & (np.mod(ctx.a, 0.125) < 0.095)
        out = np.where(win[:, None], np.array(o["win"], float), out)
        seam = np.mod(ctx.z, 8.0) < 0.6
        return np.where(seam[:, None], np.array(o["wall_dark"], float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.02, 0), (a1, wc + 0.01, h)), mat=wall_mat, part=sp))

    def roof_mat(ctx):
        out = noisy(o["roof"], ctx, 6)
        edge = ctx.c < wc + 0.04
        return np.where(edge[:, None], np.array(o["wall"], float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.02, h - 3), (a1, 0.19, h)), mat=roof_mat, part="front"))
    # green railing on the roof edge
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.01, h), (a1, wc + 0.004, h + 3)), o["green"], part="front", glass=0.35))
    # green-glazed barrel vault over the middle (its axis on the tile edge c = 1)
    # the flat roof stops short of the track; the vault spans the tracks and
    # the strip the camera looks through onto either of them, so the trains
    # show through its green glass
    S += vault(tile, 0.18, 1.0, lambda c: h - 3 + 13 * np.sqrt(np.clip(1 - ((1 - c) / 0.82) ** 2, 0, 1)),
               o["vault"], glass=0.62, ribs=4, rib_color=o["green"], rib_w=0.008, rib_h=1.5)
    S += gables(tile, wc - 0.02, 1.0, lambda c: np.full_like(c, h - 3), o["wall"])
    return S


# ----------------------------------------------------------------- island halls
def island_platform(tile, color=(200, 199, 194)):
    return platform(tile, 0.0, color=color)


LUKA = dict(roof=hexrgb(0x7C91A8), wall=hexrgb(0xE6E3D8), green=hexrgb(0x2F6B5A), glass=(190, 214, 220))


def luka(tile, o=LUKA):
    """Lacinová's long low island-platform hall: white walls glazed behind the
    tracks between green steel posts, a shallow blue corrugated roof and a
    row of green-framed glass pyramids along the middle of it."""
    S = []
    wp = wall_part(tile)
    a0, a1 = ends(tile)
    wc = 0.95
    S.append(island_platform(tile))
    # outer wall behind the track: low white parapet, glazing, green posts
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.006, 0), (a1, wc + 0.02, 7)), o["wall"], part=wp))
    S.append(Solid(lambda p: sd_box(p, (a0, wc, 7), (a1, wc + 0.01, 22)), o["glass"], part=wp, glass=0.6, snow=False))
    for k in range(5):
        ak = k / 4
        if a0 - 1e-6 <= ak <= a1 + 1e-6:
            S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.012, wc - 0.004, 0), (ak + 0.012, wc + 0.02, 23)),
                           o["green"], part=wp))
    zf = lambda c: 26.0 - 4.0 * np.clip(c / wc, 0, 1)
    roof_m = stripes_mat(o["roof"], along_c=True, period=0.016)
    # rooflight over the track, so a standing train shows: from the game's
    # camera a roof at 24 px looks down on ground about 0.3 tile further back,
    # so the opening sits that far towards the viewer of the track (in real
    # tile terms always 0.48 .. 0.82; mirrored on a near-platform tile)
    r0, r1 = (0.18, 0.52) if tile.near else (0.48, 0.82)
    S += vault(tile, 0.0, r0, zf, None, thick=1.6, mat=roof_m)
    S += vault(tile, r1, wc + 0.03, zf, None, thick=1.6, mat=roof_m)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.004, 20.5), (a1, wc + 0.035, 23.5)), o["wall"], part="front"))
    S.append(Solid(lambda p: sd_box(p, (a0, r0, 23.0), (a1, r1, 26.5)), o["glass"], part="front", glass=0.72, snow=False))
    for k in range(9):
        ak = k / 8
        if a0 - 1e-6 <= ak <= a1 + 1e-6:
            S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.005, r0, 25.5), (ak + 0.005, r1, 27.0)), o["green"], part="front"))
    # glass pyramids over the island, one per quarter tile
    for k in range(4):
        ak = (k + 0.5) / 4
        if not (a0 <= ak <= a1):
            continue

        def pyr(p, ak=ak):
            x, y, z = p
            base = 27.4 / 0.866
            hw = 0.075 * TW
            d = np.maximum(np.abs(x - ak * TW), np.abs(y - 0.0)) - hw
            return np.maximum(d + (z - base) * 1.4, base - 0.5 - z) * 0.6
        S.append(Solid(pyr, (176, 206, 204), part="front", glass=0.4, snow=False))
        S.append(Solid(lambda p, ak=ak: sd_box(p, (ak - 0.08, 0.0, 26.2), (ak + 0.08, 0.08, 27.6)), o["green"], part="front"))
    S += gables(tile, 0.0, wc + 0.03, zf, o["wall"])
    return S


luka.island = True

DEPO = dict(clad=hexrgb(0x86AEBC), clad_dark=hexrgb(0x6C93A2), roof=(168, 166, 160), sky=(184, 210, 220),
            orange=hexrgb(0xE8A317), frame=(90, 96, 104))


def depo_hostivar(tile, o=DEPO):
    """The western end of the depot hall at Hostivař: pale blue cladding, a
    flat roof crossed by rows of glazed gable skylights, and the station's
    glass entrance canopy on the end block."""
    S = []
    wp = wall_part(tile)
    a0, a1 = ends(tile)
    wc = 0.95
    h = 32.0
    S.append(island_platform(tile, color=(176, 176, 174)))

    def clad(ctx):
        out = noisy(o["clad"], ctx, 5)
        pil = np.mod(ctx.a, 0.25) < 0.03
        out = np.where(pil[:, None], np.array(o["clad_dark"], float), out)
        band = (ctx.z > 24) & (ctx.z < 27)
        return np.where(band[:, None], np.array(o["orange"], float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, wc - 0.01, 0), (a1, wc + 0.03, h)), mat=clad, part=wp))
    sky_a = [(k + 0.5) / 2 for k in range(2)]

    def roof(p):
        d = sd_box(p, (a0, 0.0, h - 2.5), (a1, wc + 0.03, h))
        for ak in sky_a:      # openings under the skylights
            d = np.maximum(d, -sd_box(p, (ak - 0.16, -0.1, h - 4), (ak + 0.16, wc - 0.04, h + 2)))
        return d
    S.append(Solid(roof, o["roof"], part="front"))
    # gable skylights across the roof, two per tile
    for k in range(2):
        ak = (k + 0.5) / 2
        if not (a0 <= ak <= a1):
            continue

        def sky(p, ak=ak):
            x, y, z = p
            hw = 0.17 * TW
            ridge = (h + 7) / 0.866
            d_c = np.maximum(-y, y - (wc - 0.03) * TW)
            prism = np.maximum(np.abs(x - ak * TW) - hw + (z - h / 0.866) * 1.3, h / 0.866 - 0.5 - z)
            return np.maximum(np.maximum(prism * 0.6, d_c), z - ridge)
        S.append(Solid(sky, o["sky"], part="front", glass=0.7, snow=False))
    S += gables(tile, 0.0, wc + 0.03, lambda c: np.full_like(c, h - 2.5), o["clad"])
    if tile.end_a0:
        # glass entrance canopy at the end
        S.append(Solid(lambda p: sd_box(p, (0.0, 0.05, 20), (0.06, 0.6, 21.5)), o["frame"], part="front"))
    return S


depo_hostivar.island = True

# stretched halls: glaze the roofs where they fall over a train (core.rooflights);
# the other halls' own openings still do at their stretch
for _m in (cerny_most, luka, depo_hostivar):
    _m.rooflights = {"min_area": 0.01}     # the walls too, which hide the near track


MODELS = {
    "strizkov": strizkov,
    "rajska_zahrada": rajska_zahrada,
    "nemocnice_motol": nemocnice_motol,
    "cerny_most": cerny_most,
    "luka": luka,
    "depo_hostivar": depo_hostivar,
}

"""Stops and stations of Brno and Jihomoravský kraj that have a look of their
own: platform canopies, tram stops and bus stations (their station buildings
are in tools/buildingrender/stations.py).

Same frames and rules as the Prague ones (rail.py, tram.py, bus.py): a model is
written for the platform on the far side (small c), canopies end over the
platform, everything on the platform side changes to the front image with the
layout, heights are the real ones at 4 px/m and the yaml's stretch makes them
taller.

Railway platforms. The ČSD V-shaped canopy (`v_canopy`) stands at Brno hl.n.,
Brno-Židenice and Břeclav in three outfits: one row of steel columns along the
island (c = 0), arms rising to both sides, corrugated sheet, the gutter over
the columns. Every station has its uncovered platform beside the covered one
(rail.open_platform).

Tram stops: Nemocnice Bohunice (2022), Jírova (the underground station in
Líšeň), Stránská skála (the old terminus shelter) and Výstaviště - hlavní vstup
(with the dispatcher's tower as an object of its own).

Bus stations: ÚAN Zvonařka before and after its 2021 renewal, Hodonín, Kyjov,
Břeclav, Znojmo.

Colours and forms after Wikimedia Commons photographs looked at on 2026-12-22;
each docstring names what it shows.
"""
from __future__ import annotations

import numpy as np

import core
from core import Solid, TW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, hexrgb, noisy, side
import rail
from rail import CAN_C, PLAT_Z, SODIUM, every, open_platform
import tram
import bus

GREEN = hexrgb(0x24483A)           # Brno hl.n. steel
ZID_BLUE = hexrgb(0x234A78)        # Židenice beams
ZID_COL = hexrgb(0x2C6FA8)
BRE_BLUE = hexrgb(0x2A5CA0)        # Břeclav, Znojmo


# ----------------------------------------------------------------- railway canopies
def v_canopy(col, beam, soffit, top, base, twin=False, fascia=None, rise=3.4, z0=12.6, tactile=True, line=None,
             riveted=False):
    """The V-profile platform canopy: columns on the platform-side tile edge, a
    curved bracket and an arm rising to the roof edge at every column, purlins
    along the platform, corrugated sheet; twin: double columns."""
    def model(tile):
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)
        S = [rail.platform(tile, base=base, tactile=tactile, line=line)]

        def vz(c):
            return z0 + rise * np.clip(c / CAN_C, 0, 1)

        def sheet(ctx):
            up = ctx.n[:, 2] > 0.3
            out = np.where(up[:, None], noisy(top, ctx, 5), noisy(soffit, ctx, 5))
            cor = np.mod(ctx.a, 0.028) < 0.011
            out = np.where(cor[:, None], out - 12, out)
            gutter = up & (ctx.c < 0.022)
            return np.where(gutter[:, None], np.array(beam, float), out)
        S.append(Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, vz, 0.8), mat=sheet, part=sp))
        S.append(Solid(lambda p: sd_box(p, (a0, CAN_C - 0.010, z0 + rise - 0.5), (a1, CAN_C + 0.002, z0 + rise + 1.1)),
                       fascia or beam, part=sp))
        for cc in (0.10, 0.20):
            S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.006, float(vz(cc)) - 0.9), (a1, cc + 0.006, float(vz(cc)))),
                           beam, part=sp))
        for ar in every(tile, 1 / 3, 1 / 6):
            for da in ((-0.016, 0.016) if twin else (0.0,)):
                S.append(Solid(lambda p, a=ar + da: sd_box(p, (a - 0.009, -0.012, PLAT_Z), (a + 0.009, 0.012, z0 + 0.4)), col,
                               part=sp))
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.02, -0.016, PLAT_Z), (ar + 0.02, 0.016, PLAT_Z + 1.0)), col, part=sp))
            # the arm under the sheet and the curved bracket
            S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.007, ar + 0.007, 0.0, CAN_C, lambda c: vz(c) - 1.5, 1.5), beam,
                           part=sp))
            S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.0, z0 - 4.4), (ar, 0.095, z0 + 0.2), 0.45), beam, part=sp))
        return S
    model.island = True
    model.rooflights = {}
    return model


HLN_BASE = (176, 172, 164)
hln_canopy = v_canopy(GREEN, GREEN, (118, 124, 116), (92, 100, 96), HLN_BASE, twin=True, line=(222, 196, 92))
hln_open = open_platform(base=HLN_BASE, post=GREEN, kind="globe", head=SODIUM, line=(222, 196, 92), bench=(96, 100, 104))
ZID_BASE = (158, 154, 146)
zidenice_canopy = v_canopy(ZID_COL, ZID_BLUE, (186, 170, 148), (150, 146, 138), ZID_BASE, tactile=False)
zidenice_open = open_platform(base=ZID_BASE, tactile=False, post=(150, 154, 156), kind="cobra", head=SODIUM)
KP_BASE = (172, 164, 150)
kralovo_pole_open = open_platform(base=KP_BASE, tactile=False, line=(226, 196, 60), post=(226, 228, 228), kind="led")
BRE_BASE = (182, 178, 168)
breclav_canopy = v_canopy(BRE_BLUE, BRE_BLUE, (190, 194, 196), (164, 168, 172), BRE_BASE, line=(224, 192, 58))
breclav_open = open_platform(base=BRE_BASE, line=(224, 192, 58), post=(150, 156, 160), kind="cobra", head=SODIUM)
ZIDL_BASE = (150, 152, 154)


def zidlochovice(tile):
    """Židlochovice (2019): the curved platform of dark grey pavers with a pale
    tactile strip and the small glass shelter in an anthracite frame; LED lamps
    on light posts (photo Železniční stanice Židlochovice)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    dark = (52, 56, 60)
    S = open_platform(base=ZIDL_BASE, post=(196, 200, 204), sign=hexrgb(0x1F3F94), bench=dark)(tile)
    x0, x1, h = 0.12, 0.33, 11.0
    if tile.end_a0:                          # one shelter, on the first tile of the platform
        S.append(Solid(lambda p: sd_box(p, (x0 - 0.02, 0.0, h), (x1 + 0.02, 0.17, h + 0.9)), dark, part=sp))
        S.append(Solid(lambda p: sd_box(p, (x0, 0.012, PLAT_Z + 0.6), (x1, 0.02, h)), (176, 200, 208), part=sp, glass=0.5,
                       snow=False))
        for a in (x0, x1):
            S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.005, 0.01, PLAT_Z), (a + 0.005, 0.03, h)), dark, part=sp))
            S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.003, 0.02, PLAT_Z + 0.6), (a + 0.003, 0.13, h)), (176, 200, 208), part=sp,
                           glass=0.55, snow=False))
    return S


# ----------------------------------------------------------------- tram stops
def ids_sign(tile, a=0.22, c=0.335):
    """The IDS JMK stop sign: a dark grey post, the blue square with the white
    vehicle and the white panel of line numbers under it"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    if not a0 <= a <= a1:
        return []
    ha, hc = 0.028, 0.012

    def head(ctx):
        z = ctx.z
        out = np.tile(np.array(hexrgb(0x1D4FA3), float), (z.size, 1))
        veh = (np.abs(z - 12.0) < 0.7) & (np.abs(ctx.a - a) < ha * 0.62)
        out = np.where(veh[:, None], np.array((242, 242, 242), float), out)
        return np.where((z < 10.2)[:, None], np.array((236, 236, 232), float), out)
    S = [Solid(lambda p: sd_box(p, (a - 0.008, c - 0.006, tram.PLAT_Z), (a + 0.008, c + 0.006, 7.8)), (78, 82, 88), part=sp, snow=False),
         Solid(lambda p: sd_box(p, (a - ha, c - hc, 7.8), (a + ha, c + hc, 13.4)), mat=head, part=sp, snow=False)]
    for s in S:
        s.nocut = True
    return S


def paved(tile, base, edge=(150, 78, 66), joint=0.035, plat_z=tram.PLAT_Z, c0=0.0):
    """a paved tram platform with the red tactile edge of Brno"""
    a0, a1 = ends(tile, 0.04)
    c_edge = 0.5 - tram.EDGE

    def mat(ctx):
        out = noisy(base, ctx, 9)
        j = (np.mod(ctx.a, joint) < 0.004) | (np.mod(ctx.c, joint) < 0.004)
        out = np.where(j[:, None], out - 14, out)
        red = (ctx.c > c_edge - 0.062) & (ctx.c < c_edge - 0.022)
        out = np.where(red[:, None], noisy(edge, ctx, 8), out)
        return np.where((ctx.c > c_edge - 0.014)[:, None], np.array((206, 204, 198), float), out)
    return Solid(lambda p: sd_box(p, (a0, c0 - 0.01, -1), (a1, c_edge, plat_z)), mat=mat, part=side(tile))


def bohunice(tile):
    """Nemocnice Bohunice (2022): the terminus in the cutting beside the
    hospital: long flat canopies of teal-tinted glass on a white steel grid, one
    row of square white columns with arms to the track, grey and red pavers
    (photos of 45T 1760 and 1763 at the stop)"""
    white, glass = (238, 240, 240), (142, 196, 188)
    sp = side(tile)
    a0, a1 = ends(tile, 0.04)
    S = [paved(tile, (164, 162, 160))]
    z = 13.5

    def rz(c):
        return z + 1.2 * np.clip(c / 0.33, 0, 1)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, 0.33, rz, 0.5), glass, part=sp, glass=0.5, snow=False))
    for ar in every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.006, ar + 0.006, 0.0, 0.33, lambda c: rz(c) + 0.5, 0.7), white, part=sp))
    for cc in (0.0, 0.17, 0.325):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.008, float(rz(cc)) - 0.6), (a1, cc + 0.008, float(rz(cc)) + 1.0)), white,
                       part=sp))
    for ar in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.013, 0.07, tram.PLAT_Z), (ar + 0.013, 0.096, z + 0.4)), white, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.083, z - 3.4), (ar, 0.24, float(rz(0.24)) - 0.3), 0.6), white, part=sp))
    return S + ids_sign(tile)


def jirova(tile):
    """Jírova in Líšeň (1998), an underground tram stop. Here its concrete box
    stands in the open cutting: a flat slab over
    both tracks on square concrete columns, the back wall tiled ochre with a
    dark plinth, turf and paving on the slab, the strip lights under it
    (photos Underground tram station in Brno-Líšeň)"""
    conc, ochre = (178, 174, 164), (206, 178, 96)
    sp = side(tile)
    a0, a1 = ends(tile, 0.03)
    z0, z1 = 18.0, 21.0
    S = [paved(tile, (188, 176, 128), edge=(120, 112, 96))]

    def wall(ctx):
        out = noisy(ochre, ctx, 10)
        j = (np.mod(ctx.a, 0.05) < 0.005) | (np.mod(ctx.z, 1.6) < 0.25)
        out = np.where(j[:, None], out - 24, out)
        return np.where((ctx.z < 3.2)[:, None], np.array((92, 84, 74), float), out)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 0), (a1, 0.035, z0)), mat=wall, part=sp))

    def slab(ctx):
        up = ctx.n[:, 2] > 0.7
        turf = up & (ctx.c < 0.30)
        out = noisy(conc, ctx, 8)
        out = np.where(turf[:, None], noisy((104, 138, 78), ctx, 14), out)
        joint = up & ~turf & ((np.mod(ctx.a, 0.125) < 0.006) | (np.mod(ctx.c, 0.125) < 0.006))
        return np.where(joint[:, None], out - 18, out)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, z0), (a1, 1.0, z1)), mat=slab, part="front"))
    for ar in every(tile, 1 / 3, 1 / 6, gap=0.03):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.018, 0.13, tram.PLAT_Z), (ar + 0.018, 0.166, z0)), conc, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0 + 0.05, 0.27, z0 - 0.5), (a1 - 0.05, 0.285, z0)), rail.LED, part=sp, lit=rail.LED, snow=False))
    # the parapet of the slab at the station's ends
    for flag, ae in ((tile.end_a0, a0), (tile.end_a1, a1)):
        if flag:
            S.append(Solid(lambda p, ae=ae: sd_box(p, (ae - 0.01, 0.0, z0 - 0.8), (ae + 0.01, 1.0, z1 + 2.2)), conc, part="front"))
    return S + ids_sign(tile)


def stranska_skala(tile):
    """Stránská skála (1950s): the long shelter of the old terminus, a curved
    boarded roof under dark roofing felt on brown timber posts, plastered ends,
    a cracked concrete platform (photo Stránská skála, konečná)"""
    felt, board, wood, plaster = (74, 72, 72), (110, 84, 60), hexrgb(0x5A4230), (196, 178, 146)
    sp = side(tile)
    a0, a1 = ends(tile, 0.05)
    S = [paved(tile, (166, 160, 148), edge=(156, 150, 138), joint=0.12)]

    def rz(c):
        t = np.clip((c - 0.13) / 0.23, -1, 1)
        return 9.6 + 5.6 * np.sqrt(np.clip(1 - 0.86 * t ** 2, 0, 1))

    def roof(ctx):
        up = ctx.n[:, 2] > 0.1
        out = np.where(up[:, None], noisy(felt, ctx, 8), noisy(board, ctx, 8))
        seam = up & (np.mod(ctx.a, 0.08) < 0.006)
        return np.where(seam[:, None], out + 14, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, 0.355, rz, 0.9), mat=roof, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.02, 0), (a1, 0.045, 11.4)), mat=lambda ctx: noisy(plaster, ctx, 16), part=sp))
    for ar in every(tile, 1 / 4, 1 / 8, gap=0.05):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.010, 0.29, tram.PLAT_Z), (ar + 0.010, 0.31, 12.0)), wood, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.30, 8.6), (ar - 0.05, 0.30, 11.8), 0.5), wood, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_capsule(p, (ar, 0.30, 8.6), (ar + 0.05, 0.30, 11.8), 0.5), wood, part=sp))
    for flag, ae, s_ in ((tile.end_a0, a0, 1), (tile.end_a1, a1, -1)):
        if flag:
            lo, hi = sorted((ae, ae + s_ * 0.03))

            def gable(p, lo=lo, hi=hi):
                x, y, z = p
                d = sd_box(p, (lo, 0.02, 0), (hi, 0.26, 17.0))
                return np.maximum(d, (z - rz(np.clip(y / TW, 0, 0.355)) / 0.866) * 0.6)
            S.append(Solid(gable, mat=lambda ctx: noisy(plaster, ctx, 16), part=sp))
    S.append(Solid(lambda p: sd_box(p, (max(a0, 0.2), 0.06, tram.PLAT_Z), (min(a1, 0.8), 0.10, tram.PLAT_Z + 2.0)), wood, part=sp))
    return S


def vystaviste(tower):
    """Výstaviště - hlavní vstup: the long pale concrete platforms before the
    trade fair with grey railings and mushroom lamps; tower: the round
    dispatcher's cabin on its concrete stem with the steel stairs (photo
    Dispečink na zastávce tramvají Výstaviště)"""
    conc, steel = (206, 208, 206), (150, 156, 160)

    def model(tile):
        sp = side(tile)
        a0, a1 = ends(tile, 0.04)
        S = [paved(tile, (194, 188, 178), edge=(176, 168, 156), joint=0.06)]
        for z in (3.0, 4.6):
            S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.006, z - 0.25), (a1, 0.014, z + 0.25)), steel, part=sp, snow=False))
        for ar in every(tile, 1 / 6):
            S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.005, 0.004, 0), (ar + 0.005, 0.016, 4.9)), steel, part=sp, snow=False))
        if tower and a0 <= 0.4 and 0.75 <= a1:
            ta, tc = 0.52, 0.17
            S.append(Solid(lambda p: sd_cyl_z(p, ta, tc, 0.030, 0, 9.0), conc, part=sp))
            S.append(Solid(lambda p: sd_cyl_z(p, ta, tc, 0.052, 8.2, 9.6), conc, part=sp))

            def cabin(ctx):
                ang = np.arctan2(ctx.c - tc, ctx.a - ta)
                win = (ctx.z > 12.2) & (ctx.z < 16.4) & (np.mod(ang, np.pi / 4) > 0.14)
                out = noisy(conc, ctx, 5)
                out = np.where(win[:, None], np.array((112, 134, 146), float), out)
                return np.where((win & (np.abs(ctx.z - 14.3) < 0.3))[:, None], np.array(conc, float), out)
            S.append(Solid(lambda p: sd_cyl_z(p, ta, tc, 0.098, 9.6, 17.6), mat=cabin, part=sp))
            S.append(Solid(lambda p: sd_cyl_z(p, ta, tc, 0.118, 17.6, 18.7), (168, 176, 172), part=sp))
            for dc in (0.10, 0.145):
                S.append(Solid(lambda p, dc=dc: sd_capsule(p, (0.90, dc + 0.02, tram.PLAT_Z), (0.61, dc + 0.02, 10.0), 0.4), steel, part=sp,
                               snow=False))
            for k in range(7):
                t = (k + 0.5) / 7
                S.append(Solid(lambda p, t=t: sd_box(p, (0.90 - 0.29 * t - 0.012, 0.12, tram.PLAT_Z + 8.6 * t),
                                                     (0.90 - 0.29 * t + 0.012, 0.165, tram.PLAT_Z + 8.6 * t + 0.4)), steel, part=sp))
        else:
            S += rail.lamps(tile, steel, rail.LED, "mushroom", at=(0.6,), h=14.0)
        return S + ids_sign(tile)
    return model


for _m in (bohunice, jirova, stranska_skala):
    _m.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0}


# ----------------------------------------------------------------- bus stations
KERB, BPZ = bus.KERB, bus.PLAT_Z
B_EDGE = bus.EDGE                  # canopies end short of the bus


def bus_sign(tile, a=0.2, c=bus.SIGN_C, yellow=False):
    """The stand sign on the kerb: the IDS JMK blue head, or Kyjov's yellow
    timetable box with the white number cube"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    hc = 0.012
    if yellow:
        box, num = hexrgb(0xD89A20), (240, 240, 236)

        def mat(ctx):
            sheet = (ctx.z > 5.6) & (ctx.z < 8.8) & (np.abs(ctx.a - a) < 0.024)
            return np.where(sheet[:, None], np.array((222, 222, 214), float), np.array(box, float))
        S = [Solid(lambda p: sd_box(p, (a - 0.030, c - 0.004, 0), (a - 0.024, c + 0.004, 5.0)), box, part=sp, snow=False),
             Solid(lambda p: sd_box(p, (a + 0.024, c - 0.004, 0), (a + 0.030, c + 0.004, 5.0)), box, part=sp, snow=False),
             Solid(lambda p: sd_box(p, (a - 0.032, c - hc, 4.8), (a + 0.032, c + hc, 9.8)), mat=mat, part=sp, snow=False),
             Solid(lambda p: sd_box(p, (a - 0.014, c - hc, 10.4), (a + 0.014, c + hc, 12.8)), num, part=sp, snow=False)]
    else:
        ha = 0.030

        def head(ctx):
            z = ctx.z
            out = np.tile(np.array(hexrgb(0x1D4FA3), float), (z.size, 1))
            veh = (np.abs(z - 11.8) < 0.65) & (np.abs(ctx.a - a) < ha * 0.62)
            out = np.where(veh[:, None], np.array((242, 242, 242), float), out)
            return np.where((z < 10.0)[:, None], np.array((236, 236, 232), float), out)
        S = [Solid(lambda p: sd_box(p, (a - 0.008, c - 0.006, 0), (a + 0.008, c + 0.006, 7.4)), (78, 82, 88), part=sp, snow=False),
             Solid(lambda p: sd_box(p, (a - ha, c - hc, 7.4), (a + ha, c + hc, 13.2)), mat=head, part=sp, snow=False)]
    for s in S:
        s.nocut = True
    return S


def zvonarka_side(tile, steel, soffit):
    """one kerb of Zvonařka: the stand platform, round columns with the
    fan-shaped heads, benches"""
    sp = side(tile)
    S = [bus.platform(tile, (178, 140, 124), joints=0.028)]
    for ar in bus.every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.055, 0.017, BPZ, 15.0), steel, part=sp))
        for da, dc in ((-0.13, 0.0), (0.13, 0.0), (0.0, 0.10), (-0.09, 0.08), (0.09, 0.08)):
            S.append(Solid(lambda p, ar=ar, da=da, dc=dc: sd_capsule(p, (ar, 0.055, 13.2), (ar + da, 0.055 + dc, 17.4), 0.55), steel,
                           part=sp, snow=False))
    return S + bus.furniture(tile)


def zvonarka(steel, chord, deck=(168, 162, 152)):
    """ÚAN Zvonařka (Radúz Russ, 1984-88): the stands under a steel space
    frame that carries a car park; concrete parapet panels round the deck. The
    renewal by Chybik + Kristof (2021) painted the steel light beige; before, it
    was rust brown on blue columns (photos UAN Zvonařka 010, 020, 030 and ÚAN
    Zvonařka, nástupiště). Stands on both kerbs of the lane."""
    def model(tile):
        far = core.Tile(tile.layout & 7)
        a0, a1 = ends(far, 0.0)
        S = zvonarka_side(far, steel, chord)
        S.append(bus.stop_marking(far, (214, 206, 190)))
        out = S + mirrored(S, part="front")
        zb, zt = 17.4, 21.4                       # lower and upper chords of the frame

        def frame(p):
            x, y, z = p
            d = 1e9
            for cc in (0.0, 0.25, 0.5, 0.75, 1.0):
                d = np.minimum(d, sd_capsule(p, (0.0, cc, zb), (1.0, cc, zb), 0.45))
            for aa in (0.0, 0.25, 0.5, 0.75, 1.0):
                d = np.minimum(d, sd_capsule(p, (aa, 0.0, zb), (aa, 1.0, zb), 0.45))
            for i in range(4):
                for j in range(4):
                    ca, cc = (i + 0.5) / 4, (j + 0.5) / 4
                    for sa, sc in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                        d = np.minimum(d, sd_capsule(p, (ca, cc, zt), (ca + sa / 8, cc + sc / 8, zb), 0.32))
            return d
        out.append(Solid(frame, chord, part="front", snow=False))

        def top(ctx):
            up = ctx.n[:, 2] > 0.7
            o = np.where(up[:, None], noisy((124, 122, 120), ctx, 7), noisy(deck, ctx, 8))
            bay = up & (np.mod(ctx.a, 1 / 8) < 0.008) & (np.abs(ctx.c - 0.5) > 0.16)
            row = up & (np.abs(np.abs(ctx.c - 0.5) - 0.16) < 0.004)
            return np.where((bay | row)[:, None], np.array((222, 222, 218), float), o)
        out.append(Solid(lambda p: sd_box(p, (0.0, 0.0, zt), (1.0, 1.0, zt + 1.4)), mat=top, part="front"))
        return out
    model.road = True
    # both lanes: a bus in the far one shows at w 0.06 .. 0.33, in the near one up to 0.60
    model.rooflights = {"lo": 0.06, "hi": 0.60, "zmin": 14.0, "glass": 0.72}
    return model


def hodonin(tile):
    """Hodonín: rows of light corrugated-sheet roofs, one low edge at the back,
    on paired turquoise steel columns, white railings behind the stands
    (photos Hodonín, autobusové nádraží 1 and 3)"""
    turq, white = hexrgb(0x2FA7A2), (232, 234, 232)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (150, 132, 120), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 12.4 + 3.0 * np.clip(c / B_EDGE, 0, 1)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((128, 130, 130), ctx, 6), noisy((78, 74, 70), ctx, 6))
        return np.where((np.mod(ctx.a, 0.026) < 0.010)[:, None], out - 12, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.010, 14.6), (a1, B_EDGE, 16.6)), turq, part=sp))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        for da in (-0.020, 0.020):
            S.append(Solid(lambda p, a=ar + da: sd_box(p, (a - 0.007, 0.052, BPZ), (a + 0.007, 0.068, 13.6)), turq, part=sp))
        for z in (5.0, 8.0, 11.0):
            S.append(Solid(lambda p, ar=ar, z=z: sd_box(p, (ar - 0.02, 0.055, z), (ar + 0.02, 0.065, z + 0.7)), turq, part=sp, snow=False))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.007, ar + 0.007, 0.0, B_EDGE, lambda c: rz(c) - 1.3, 1.3), turq, part=sp))
    for z in (4.0, 6.0):
        S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.006, z - 0.25), (a1, 0.014, z + 0.25)), white, part=sp, snow=False))
    for ar in bus.every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_box(p, (ar - 0.004, 0.004, BPZ), (ar + 0.004, 0.016, 6.2)), white, part=sp, snow=False))
    return S + bus_sign(tile) + bus.furniture(tile)


def kyjov(tile):
    """Kyjov: a flat roof of blue steel lattice girders on slender blue posts
    with a corrugated blue edge, the yellow timetable boxes with the white
    number cubes (photos Autobusove nadrazi Kyjov 01 and Kyjov, autobusové
    nádraží 1)"""
    blue = hexrgb(0x25468E)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (164, 160, 154), joints=0.03), bus.stop_marking(tile, (222, 222, 216))]
    zb, zt = 12.8, 15.2

    def roof(ctx):
        up = ctx.n[:, 2] > 0.7
        out = np.where(up[:, None], noisy((116, 122, 134), ctx, 6), noisy(blue, ctx, 5))
        return np.where((np.mod(ctx.a, 0.024) < 0.009)[:, None], out - 12, out)
    S.append(Solid(lambda p: sd_box(p, (a0, 0.0, zt), (a1, B_EDGE, zt + 1.1)), mat=roof, part=sp))
    for cc in (0.02, B_EDGE - 0.010):
        S.append(Solid(lambda p, cc=cc: sd_box(p, (a0, cc - 0.004, zb), (a1, cc + 0.004, zb + 0.5)), blue, part=sp, snow=False))
        for ar in bus.every(tile, 1 / 6):
            for d in (1, -1):
                n = ar + d / 12
                if a0 - 1e-6 <= n <= a1 + 1e-6:
                    S.append(Solid(lambda p, ar=ar, n=n, cc=cc: sd_capsule(p, (ar, cc, zb + 0.2), (n, cc, zt), 0.28), blue, part=sp,
                                   snow=False))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        for cc in (0.02, 0.110):
            S.append(Solid(lambda p, ar=ar, cc=cc: sd_box(p, (ar - 0.006, cc - 0.006, BPZ), (ar + 0.006, cc + 0.006, zb)), blue, part=sp))
    return S + bus_sign(tile, yellow=True) + bus.furniture(tile)


def breclav_bus(tile):
    """Břeclav: long glass roofs on light grey steel, waving gently along the
    stands, on round posts with white kerb bollards (photos Břeclav,
    autobusové nádraží 1 and 3)"""
    steel, glass = (190, 196, 198), (178, 208, 200)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (150, 146, 142), joints=0.026), bus.stop_marking(tile, (222, 222, 216))]

    def wave(p, thick, z_off):
        x, y, z = p
        a = x / TW
        zl = (14.2 + 1.3 * np.sin(2 * np.pi * a) + z_off) / 0.866
        d = np.maximum(zl - z, z - zl - thick / 0.866) * 0.9
        return np.maximum(np.maximum(d, np.maximum(a0 * TW - x, x - a1 * TW)), np.maximum(-y, y - B_EDGE * TW))
    S.append(Solid(lambda p: wave(p, 0.6, 0.0), glass, part=sp, glass=0.5, snow=False))
    for ar in bus.every(tile, 1 / 8):
        S.append(Solid(lambda p, ar=ar: np.maximum(wave(p, 1.3, -0.3), np.abs(p[0] - ar * TW) - 0.45), steel, part=sp))
    for cc in (0.006, 0.07, B_EDGE - 0.006):
        S.append(Solid(lambda p, cc=cc: np.maximum(wave(p, 1.5, -0.4), np.abs(p[1] - cc * TW) - 0.45), steel, part=sp))
    for ar in bus.every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.07, 0.008, BPZ, 13.6), steel, part=sp))
    for ar in bus.every(tile, 1 / 4):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.155, 0.007, 0, 4.4), (232, 234, 232), part=sp))
    return S + bus_sign(tile) + bus.furniture(tile)


def znojmo_bus(tile):
    """Znojmo: a long roof of white trapezoidal sheet rising towards the lane on
    one row of thick round light posts, open to both sides, red LED stand
    displays under it (photo Znojmo, autobusové nádraží 1)"""
    white, post = (226, 228, 226), (188, 194, 192)
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (160, 152, 144), joints=0.022), bus.stop_marking(tile, (222, 222, 216))]

    def rz(c):
        return 12.0 + 4.0 * np.clip(c / B_EDGE, 0, 1)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy(white, ctx, 4), noisy((196, 194, 186), ctx, 5))
        return np.where((np.mod(ctx.a, 0.030) < 0.011)[:, None], out - 16, out)
    S.append(Solid(lambda p: sd_profile(p, a0, a1, 0.0, B_EDGE, rz, 0.8), mat=sheet, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, B_EDGE - 0.008, 15.4), (a1, B_EDGE, 16.9)), white, part=sp))
    for ar in bus.every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, ar=ar: sd_cyl_z(p, ar, 0.062, 0.013, BPZ, 13.2), post, part=sp))
        S.append(Solid(lambda p, ar=ar: sd_profile(p, ar - 0.007, ar + 0.007, 0.0, B_EDGE, lambda c: rz(c) - 1.2, 1.2), post, part=sp))
    if a0 <= 0.40 and 0.60 <= a1:
        S.append(Solid(lambda p: sd_box(p, (0.43, 0.104, 10.6), (0.57, 0.118, 12.4)), (30, 32, 36), part=sp, snow=False))
        S.append(Solid(lambda p: sd_box(p, (0.45, 0.112, 11.2), (0.55, 0.121, 11.8)), (214, 48, 40), part=sp, snow=False))
    return S + bus_sign(tile) + bus.furniture(tile)


for _m in (hodonin, kyjov, breclav_bus, znojmo_bus):
    _m.road = True
    _m.rooflights = {"lo": 0.42, "hi": 0.6, "zmin": 14.0}


MODELS = {
    "brno_hln_canopy": hln_canopy,
    "brno_hln_open": hln_open,
    "brno_zidenice_canopy": zidenice_canopy,
    "brno_zidenice_open": zidenice_open,
    "brno_kralovo_pole_open": kralovo_pole_open,
    "jmk_breclav_canopy": breclav_canopy,
    "jmk_breclav_open": breclav_open,
    "jmk_zidlochovice": zidlochovice,
    "brno_bohunice": bohunice,
    "brno_jirova": jirova,
    "brno_stranska_skala": stranska_skala,
    "brno_vystaviste": vystaviste(False),
    "brno_vystaviste_tower": vystaviste(True),
    "brno_zvonarka": zvonarka((222, 214, 198), (214, 206, 190)),
    "brno_zvonarka_1988": zvonarka((84, 128, 178), (142, 86, 54)),
    "jmk_hodonin_bus": hodonin,
    "jmk_kyjov_bus": kyjov,
    "jmk_breclav_bus": breclav_bus,
    "jmk_znojmo_bus": znojmo_bus,
}
MODELS["jmk_zidlochovice"].island = True

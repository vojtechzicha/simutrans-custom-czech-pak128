"""Platforms of the owner's second choice of stations in Praha and the Středočeský kraj (28 December 2026): Praha-Rajská zahrada, Vršovice, Podbaba and Kačerov (group StationsPraha), Kladno, Strančice and Srbsko (group StationsSTC). After the list registers/STC/2026-12-28/stations_rail.md (P2, P3, P4, P9,
S4, S6, S11) and the photographs on Wikimedia Commons named per model.

Same frame and rules as rail.py: a model is written for the platform on the far side (small c), roofs end over the platform, heights are real at 4 px/m and the yaml's stretch makes them taller. The camera never sees a raked underside, so it is drawn as an upright band on the roof's edge (`_skirt`)."""
from __future__ import annotations

import numpy as np

import core
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_profile
from metro import ends, noisy, side
from msk_bridge import px
from rail import CAN_C, PLAT_Z, YELLOW, benches, every, flat_canopy, name_board, open_platform, platform

BLACK, GLASS = (44, 46, 50), (190, 210, 214)


def _box(tile, lo, hi, col=(200, 200, 200), mat=None, glass=0.0, snow=False, part=None):
    return Solid(lambda p: sd_box(p, lo, hi), col, part or side(tile), glass, mat, snow)


def _tip(tile, reach, round_=False):
    """half the width of a roof (tile units) at every place along the tile: it narrows towards the platform's end, to a point or round"""
    def f(a):
        w = np.full(np.shape(a), CAN_C)
        for end, d in ((tile.end_a0, np.asarray(a) - 0.04), (tile.end_a1, 0.96 - np.asarray(a))):
            if end:
                t = np.clip(d / reach, 0, 1)
                w = np.minimum(w, CAN_C * (np.sqrt(1 - (1 - t) ** 2) if round_ else 0.42 + 0.58 * t))
        return w
    return f


def _wing(tile, zf, t, mat, width, c0=-0.01, edge=None):
    """a roof slab whose underside follows zf(c), cut to the plan `width(a)`; edge = (height below, height above, material): the band along its outer side"""
    a0, a1 = ends(tile, 0.04)

    def plan(p):
        return np.maximum(np.maximum(a0 * TW - p[0], p[0] - a1 * TW), np.maximum(c0 * TW - p[1], (p[1] / TW - width(p[0] / TW)) * TW * 0.8))

    def slab(p):
        z, lo = p[2] / ZW, zf(np.clip(p[1] / TW, 0, CAN_C))
        return np.maximum(plan(p), np.maximum(lo - z, z - lo - t) * ZW * 0.85)
    S = [Solid(slab, mat=mat, part=side(tile))]
    if edge:
        lo, hi, em = edge

        def band(p):
            z = p[2] / ZW
            c_in = (width(p[0] / TW) - p[1] / TW - 0.012) * TW * 0.8                       # > 0 further in than the band
            if tile.near:                                                                # its back edge faces the viewer on the near side
                c_in = np.minimum(c_in, (p[1] / TW - c0 - 0.012) * TW)
            for end, x in ((tile.end_a0, a0), (tile.end_a1, a1)):
                if end:
                    c_in = np.minimum(c_in, np.abs(p[0] - x * TW) - 0.012 * TW)
            return np.maximum(np.maximum(plan(p), c_in), np.maximum(lo - z, z - hi) * ZW)
        S.append(Solid(band, mat=em, part=side(tile)))
    return S


# ------------------------------------------------- Rajská zahrada and Kačerov
LONG = {"rajska": dict(rim=(238, 239, 236), under=(222, 223, 220), gap=(84, 86, 88), top=(214, 216, 214), post=BLACK, stripe=None, base=(182, 180, 176)),
        "kacerov": dict(rim=(188, 190, 190), under=(206, 207, 206), gap=(120, 122, 124), top=(92, 96, 102), post=BLACK, stripe=(196, 198, 198), base=(172, 172, 170))}


def long_roof(look):
    """The thin flat roof of the stops of the 2020s on one row of black square posts, two edges one above the other with a dark gap between them. Praha-Rajská zahrada: white all over (photos Praha-Rajská zahrada, zastřešené nástupiště; Železniční zastávka Praha-Rajská zahrada (září 2024)); Praha-Kačerov: dark grey sheet on top,
    light grey panels below, the posts with a light stripe (photos Train stop Praha - Kačerov (2024); Praha-Kačerov, zastávka, 2025 (08))"""
    L = LONG[look]

    def model(tile):
        a0, a1 = ends(tile, 0.04)
        S = [platform(tile, base=L["base"], line=YELLOW)] + flat_canopy(tile, z=15.0, thick=0.9, soffit=L["under"], top=L["top"], fascia=L["rim"], fascia_h=0.9, col=L["post"], col_c=0.0, col_r=0.014, col_square=True, step=1 / 3)

        def edge(ctx):
            out = np.where((ctx.z > 15.1)[:, None], noisy(L["rim"], ctx, 3), noisy(L["under"], ctx, 3))
            out = np.where((np.abs(ctx.z - 14.75) < 0.45)[:, None], np.array(L["gap"], float), out)
            return np.where(((ctx.z < 14.3) & (np.mod(ctx.a, 1 / 6) < 0.006))[:, None], out - 30, out)
        from rail import rake
        S += rake(tile, edge, L["rim"], low=12.4, top=16.4, split=15.2)
        if L["stripe"]:
            S += [_box(tile, (a - 0.004, 0.010, PLAT_Z), (a + 0.004, 0.0165, 12.6), L["stripe"]) for a in every(tile, 1 / 3, 1 / 6)]
        return S + benches(tile, BLACK, BLACK, at=(1 / 3, 2 / 3), w=0.050)
    model.island, model.rooflights = True, {}
    return model


def kacerov_wall(tile):
    """Praha-Kačerov, the end of the island: the concrete wall beside the stairs with its painting, two figures in red and blue on a pale ground (photo Train stop Praha - Kačerov (2024))"""
    S = open_platform(base=LONG["kacerov"]["base"], post=(70, 74, 80), bench=BLACK, line=YELLOW)(tile)
    b0, b1, z1 = 0.14, 0.86, 10.6
    a0, a1 = ends(tile, 0.04)
    if not (a0 <= b0 and b1 <= a1):
        return S

    def wall(ctx):
        out, u, z = noisy((190, 188, 182), ctx, 7), ctx.a - b0, (ctx.z - PLAT_Z)
        s = np.abs(ctx.n[:, 0 if tile.orient == 0 else 1]) > 0.5
        out = np.where((s & (u > 0.06) & (u < 0.62) & (z > 0.8) & (z < 7.6))[:, None], np.array((214, 226, 232), float), out)
        stair = (np.floor((u - 0.08) / 0.040) + 1) * 0.72                                                              # red stairs climbing over the panel, two blue figures before them
        on = (u > 0.08) & (u < 0.44)
        out = np.where((s & on & (z > 0.8) & (z < stair + 0.4))[:, None], np.array((204, 74, 58), float), out)
        out = np.where((s & on & (np.abs(z - stair - 0.55) < 0.38))[:, None], np.array((246, 246, 244), float), out)
        for c, h in ((0.50, 5.4), (0.58, 4.2)):
            out = np.where((s & (np.abs(u - c) < 0.012 + 0.014 * (z > h - 2.4) * (z < h - 0.9)) & (z > 0.9) & (z < h))[:, None], np.array((48, 92, 160), float), out)
        return out
    return S[:1] + [_box(tile, (b0, -0.01, PLAT_Z), (b1, 0.022, z1), mat=wall, snow=True), _box(tile, (b0 + 0.02, 0.022, PLAT_Z), (b0 + 0.05, 0.075, 9.0), (150, 148, 144), snow=True),
                                                         _box(tile, (b1 - 0.10, -0.01, PLAT_Z), (b1, 0.12, z1 + 3.2), (58, 62, 70), snow=True), _box(tile, (b1 - 0.092, 0.118, PLAT_Z), (b1 - 0.008, 0.123, z1), (106, 122, 132))] + name_board(tile, a=0.40, w=0.10, z=(z1 + 0.2, z1 + 2.8))


# ----------------------------------------------------------------- Vršovice
VR = (236, 238, 238)


def vrsovice(tile):
    """Praha-Vršovice since 2020: a white roof that rises a little to both edges like a shallow wing, smooth white sheet above and below, a rounded tip at its end, on pairs of light grey steel posts (photos Overview of platform from footbridge over Praha-Vršovice train station; Nádraží Praha-Vršovice)"""
    def top(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((224, 228, 229), ctx, 4), noisy((206, 208, 206), ctx, 4))
        out = np.where((up & (np.mod(ctx.a, 1 / 14) < 0.006))[:, None], out - 16, out)
        return np.where((up & (np.abs(ctx.c - 0.035) < 0.016))[:, None], np.array((196, 202, 206), float), out)     # the gutter in the middle

    def edge(ctx):
        return np.where((ctx.z > 15.6)[:, None], noisy((246, 247, 246), ctx, 2), noisy((198, 200, 200), ctx, 3) - 8 * (np.mod(ctx.a, 1 / 7) < 0.006)[:, None])
    S = [platform(tile, base=(188, 187, 183), line=YELLOW)] + _wing(tile, lambda c: 13.6 + 2.6 * c / CAN_C, 0.9, top, _tip(tile, 0.26, True), edge=(13.9, 17.2, edge))
    for a in every(tile, 1 / 4, 1 / 8):
        S.append(_box(tile, (a - 0.010, 0.085, PLAT_Z), (a + 0.010, 0.105, 14.4), (164, 168, 172)))
    return S + benches(tile, (92, 96, 100), (92, 96, 100), at=(0.25, 0.75), w=0.050, c=0.03)


vrsovice.island, vrsovice.rooflights = True, {}


# ----------------------------------------------------------------- Podbaba
PO_G, PO_Y, PO_W = (30, 104, 82), (240, 202, 50), (226, 226, 220)


def _podbaba_wall(tile, zt, glass_from=6.2):
    """the low white wall with its row of yellow panels, above it glass in green frames"""
    a0, a1 = ends(tile, 0.04)

    def wall(ctx):
        out = noisy(PO_W, ctx, 5)
        u = np.mod(ctx.a, 1 / 4) - 1 / 8
        zz = ctx.z - PLAT_Z
        return np.where(((np.abs(u) < 0.096) & (zz > 0.7) & (zz < 2.9 - 2.2 * (np.abs(u) / 0.096) ** 2 * 0.35))[:, None], np.array(PO_Y, float), out)
    S = [_box(tile, (a0, 0.004, PLAT_Z), (a1, 0.022, glass_from), mat=wall, snow=True), _box(tile, (a0, 0.010, glass_from), (a1, 0.015, zt), GLASS, glass=0.55)]
    S += [_box(tile, (a - 0.006, 0.004, PLAT_Z), (a + 0.006, 0.020, zt + 0.3), PO_G) for a in every(tile, 1 / 8)]
    return S + [_box(tile, (a0, 0.006, z - 0.25), (a1, 0.019, z + 0.25), PO_G) for z in (glass_from + 0.1, zt)]


def podbaba(tile):
    """Praha-Podbaba: a dark green steel lean-to with a ribbed roof, yellow below, that rises to the track; its back is a low white wall with a row of bright yellow panels and glass in green frames above (photos Praha-Podbaba, nástupiště a podchod; Praha-Podbaba, nástupiště na Prahu, podchod; 655 podbaba1). Outer platforms:
    build the wall on the outside of the tracks"""
    a0, a1 = ends(tile, 0.04)

    def zf(c):
        return 12.2 + 3.6 * np.clip(c / CAN_C, 0, 1)

    def top(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((52, 128, 104), ctx, 5), np.array(PO_Y, float))
        return np.where((up & (np.mod(ctx.a, 1 / 28) < 0.012))[:, None], out - 20, out)

    def edge(ctx):                                                          # the green gutter, below it the yellow of the underside between the beams
        out = np.where((ctx.z > 15.3)[:, None], noisy(PO_G, ctx, 3), noisy((222, 180, 44), ctx, 4))
        return np.where(((ctx.z <= 15.3) & (np.mod(ctx.a + 0.012, 1 / 8) < 0.024))[:, None], np.array(PO_G, float), out)
    S = [platform(tile, base=(180, 176, 170), line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.012, CAN_C, zf, 0.8), mat=top, part=side(tile)), _box(tile, (a0, CAN_C - 0.012, 13.8), (a1, CAN_C, 17.0), mat=edge, snow=True)]
    if tile.near:
        S.append(_box(tile, (a0, -0.014, 11.6), (a1, -0.004, 13.2), PO_G, snow=True))
    for end, x0, x1 in ((tile.end_a0, a0, a0 + 0.010), (tile.end_a1, a1 - 0.010, a1)):
        if end:
            S.append(Solid(lambda p, x0=x0, x1=x1: sd_profile(p, x0, x1, -0.012, CAN_C, lambda c: zf(c) - 0.5, 1.8), PO_G, part=side(tile)))
    S += _podbaba_wall(tile, 12.2)
    for a in every(tile, 1 / 4, 1 / 8):
        S += [_box(tile, (a - 0.009, 0.200, PLAT_Z), (a + 0.009, 0.218, 14.4), PO_G), Solid(lambda p, a=a: sd_capsule(p, (a, 0.21, 11.4), (a, CAN_C - 0.03, 15.4), 0.45), PO_G, part=side(tile), snow=False)]
    return S + [_box(tile, (a - 0.006, 0.150, PLAT_Z), (a + 0.006, 0.156, 5.8), PO_Y) for a in every(tile, 1 / 4, 0.0) if a0 + 0.02 < a < a1 - 0.02] + benches(tile, (70, 84, 80), at=(0.25, 0.75), c=0.07, w=0.050)


def podbaba_open(tile):
    """the platform beyond the roof, the wall with its yellow panels and the green glass screen going on (photo Praha-Podbaba, nástupiště a podchod)"""
    S = open_platform(base=(180, 176, 170), post=(150, 156, 158), bench=(70, 84, 80), line=YELLOW)(tile)
    return S + _podbaba_wall(tile, 9.6)


podbaba.rooflights = {}


# ----------------------------------------------------------------- Kladno
KL_BASE, KL_S, KL_P = (158, 152, 146), (172, 176, 180), (62, 64, 70)


def _facets(ctx, low, split):
    """smooth silver-grey panels, every second joint slanting"""
    out = noisy(KL_S, ctx, 3) - ((split - ctx.z) * 9)[:, None]
    u = np.mod(ctx.a, 1 / 4)
    j = (np.abs(u - (split - ctx.z) * 0.012) < 0.004) | (np.abs(u - 1 / 8) < 0.003)
    return np.where(j[:, None], out - 34, out)


def kladno(tile):
    """Kladno, the wide island roof of 2025: its underside folds up from the middle to both edges in smooth silver-grey panels, a thin light edge, thick dark square posts, tapering to its end (photos Kladno nádraží 3 (2026), nádraží1 and nádraží2 (2026))"""
    def top(ctx):
        out = noisy((150, 153, 156), ctx, 5)
        return np.where((np.mod(ctx.a, 1 / 8) < 0.006)[:, None], out - 14, out)

    def edge(ctx):
        return np.where((ctx.z > 15.7)[:, None], noisy((214, 217, 220), ctx, 2), _facets(ctx, 11.8, 15.7))
    S = [platform(tile, base=KL_BASE, line=YELLOW)] + _wing(tile, lambda c: np.full(np.shape(c), 15.4), 1.3, top, _tip(tile, 0.40), edge=(12.2, 16.8, edge))
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(_box(tile, (a - 0.020, 0.030, PLAT_Z), (a + 0.020, 0.070, 15.4), KL_P))
    return S + benches(tile, KL_P, KL_P, at=(1 / 3, 2 / 3), w=0.045)


def kladno_narrow(tile):
    """Kladno, the narrow flat roof of the same family over the outer platforms, on thick dark posts along the back; Kladno-Ostrovec has it too (photos Kladno nádraží1 (2026); Železniční stanice Kladno-Ostrovec, pod střechou)"""
    a0, a1 = ends(tile, 0.04)
    c1 = 0.225

    def slab(ctx):
        out = np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((150, 153, 156), ctx, 5), np.where((ctx.z > 15.4)[:, None], noisy((214, 217, 220), ctx, 2), _facets(ctx, 12.8, 15.4)))
        return np.where(((ctx.n[:, 2] > 0.5) & (np.mod(ctx.a, 1 / 8) < 0.006))[:, None], out - 14, out)
    S = [platform(tile, base=KL_BASE, line=YELLOW), _box(tile, (a0, -0.01, 15.0), (a1, c1, 16.4), mat=slab, snow=True), _box(tile, (a0, c1 - 0.012, 13.0), (a1, c1, 16.4), mat=slab, snow=True)]
    if tile.near:
        S.append(_box(tile, (a0, -0.01, 13.4), (a1, 0.002, 16.4), mat=slab, snow=True))
    S += [_box(tile, (a - 0.018, 0.012, PLAT_Z), (a + 0.018, 0.048, 15.0), KL_P) for a in every(tile, 1 / 3, 1 / 6)]
    S.append(_box(tile, (a0, 0.0, PLAT_Z), (a1, 0.010, PLAT_Z + 3.6), (178, 176, 170), snow=True))                # the low concrete wall behind the platform
    return S + benches(tile, KL_P, KL_P, at=(1 / 3, 2 / 3), w=0.045, c=0.06)


kladno.island, kladno.rooflights, kladno_narrow.rooflights = True, {}, {}


# ----------------------------------------------------------------- Strančice
ST_W, ST_R, ST_G, ST_BASE = (228, 230, 228), (104, 94, 84), (158, 196, 192), (184, 180, 172)


def _st_z(c):
    return 13.0 + 4.6 * np.clip(np.asarray(c) / CAN_C, 0, 1) ** 1.7


def strancice(tile, wall=True):
    """Strančice, the platform roof: a wing of dark brown-grey sheet curved up towards the track on white steel ribs and slanting white legs, glass behind (photos Strančice, nádraží (2), August 2026; Strančice, nádražní budova, z lávky)"""
    a0, a1 = ends(tile, 0.04)

    def top(ctx):
        out = noisy(ST_R, ctx, 5)
        return np.where((np.mod(ctx.a, 1 / 20) < 0.012)[:, None], out - 14, out)
    S = [platform(tile, base=ST_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.012, CAN_C, _st_z, 0.7), mat=top, part=side(tile)), _box(tile, (a0, CAN_C - 0.010, 16.6), (a1, CAN_C, 18.6), ST_W, snow=True)]
    if tile.near and wall:
        S.append(_box(tile, (a0, -0.014, 12.4), (a1, -0.004, 13.9), ST_W, snow=True))
    S += [Solid(lambda p, a=a: sd_profile(p, a - 0.007, a + 0.007, -0.012, CAN_C, lambda c: _st_z(c) - 1.0, 1.0), ST_W, part=side(tile), snow=False) for a in every(tile, 1 / 8)]
    for a in every(tile, 1 / 4, 1 / 8):
        S += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.090, PLAT_Z), (a, 0.040, 13.2), 0.75), ST_W, part=side(tile), snow=False), Solid(lambda p, a=a: sd_capsule(p, (a, 0.090, PLAT_Z + 3), (a, 0.235, 15.4), 0.55), ST_W, part=side(tile), snow=False)]
    if wall:
        S += [_box(tile, (a0, 0.010, PLAT_Z + 0.8), (a1, 0.014, 11.4), (196, 214, 216), glass=0.6)] + [_box(tile, (a - 0.004, 0.006, PLAT_Z), (a + 0.004, 0.016, 12.8), ST_W) for a in every(tile, 1 / 8)]
    return S + benches(tile, (120, 124, 128), at=(0.25, 0.75), c=0.075, w=0.050)


def strancice_island(tile):
    """the same roof over an island: two wings rising to their own tracks from a gutter in the middle, no glass wall between them (a form for the owner's map, where Strančice has two islands)"""
    a0, a1 = ends(tile, 0.04)
    return strancice(tile, wall=False) + [_box(tile, (a0, -0.012, 12.6), (a1, 0.022, 14.2), ST_W, snow=True)]


strancice.rooflights, strancice_island.rooflights, strancice_island.island = {}, {}, True
SB_DECK, SB_HW = 34.0, 0.105                    # the footbridge: drawn height of its deck in screen px, half its width


def footbridge(c0, c1, add):
    """The white lattice bridge of Strančice from c0 to c1 across the track, in the middle of the tile, at its drawn height; add(field, colour, mat, glass) takes its parts. Shared with the house it starts from (stations_stc2.strancice_end_bridge)"""
    def zz(p):
        return p[2] / ZW * core.STRETCH[1]

    def across(p):
        return np.maximum(c0 * TW - p[1], p[1] - c1 * TW)

    def sides(p):
        z, u = zz(p) - SB_DECK, np.mod(p[1] / TW, 1 / 8) * 8
        at = np.abs(np.abs(p[0] - 0.5 * TW) - (SB_HW - 0.006) * TW) - 0.5
        lat = np.minimum(np.minimum(np.abs(z - 0.4), np.abs(z - 11.6)) - 0.8, np.minimum(np.abs(np.abs(2 * u - 1) * 11.2 - z) * 0.55 - 0.7, np.abs(z - 5.2) - 0.45))
        return np.maximum(np.maximum(across(p), at), np.maximum(lat, np.maximum(-z, z - 12.4)) * 0.5)

    def hood(p, d=0.0, t=1.0):
        s = np.clip(np.abs(p[0] / TW - 0.5) / (SB_HW + 0.016), 0, 1)
        z = zz(p) - SB_DECK - 11.8 - 4.2 * (1 - s ** 2) - d
        return np.maximum(np.maximum(across(p), np.abs(p[0] - 0.5 * TW) - (SB_HW + 0.016) * TW), np.maximum(-z, z - t) * 0.4)

    def hood_mat(ctx):
        out = noisy((150, 164, 164), ctx, 4)
        return np.where((np.mod(ctx.c if hasattr(ctx, "c") else ctx.y, 1 / 8) < 0.018)[:, None], np.array(ST_W, float), out)
    # the deck, the lattice sides with their mesh, the curved roof on hoops
    add(lambda p: np.maximum(across(p), np.maximum(np.abs(p[0] - 0.5 * TW) - SB_HW * TW, np.abs(zz(p) - SB_DECK + 1.2) * 0.5 - 0.6)), (150, 152, 150), None, 0.0)
    add(sides, ST_W, None, 0.0)
    add(lambda p: np.maximum(across(p), np.maximum(np.abs(np.abs(p[0] - 0.5 * TW) - (SB_HW - 0.012) * TW) - 0.3, np.abs(zz(p) - SB_DECK - 2.9) * 0.5 - 1.2)), (176, 178, 172), None, 0.35)
    add(hood, ST_W, hood_mat, 0.0)


def strancice_bridge(tile):
    """Strančice, the footbridge at an outer platform: the lift tower all of glass, the slanting steel leg, and the white lattice bridge with its curved roof going over the track to the edge of the tile, where the other platform's half meets it (photos Strančice, nádraží (2); Strančice, nádraží, nadchod; Strančice, nádražní budova, z lávky)"""
    sp, b0, b1 = side(tile), 0.5 - SB_HW, 0.5 + SB_HW
    c0, t0, t1 = 0.075, 0.36, 0.64                      # the tower's track side, its ends along the platform
    S = [platform(tile, base=ST_BASE, line=YELLOW)]
    top = px(SB_DECK + 19.0)

    def pane(ctx):
        z = ctx.z * core.STRETCH[1]
        u = np.where(np.abs(ctx.n[:, 0 if tile.orient == 0 else 1]) > 0.7, ctx.a - t0, ctx.c)
        out = np.tile(np.array(ST_G, float), (z.size, 1)) + 14 * (np.mod(np.floor(z / 6.0), 2) - 0.5)[:, None]
        return np.where(((np.mod(z, 6.0) < 1.0) | (np.mod(u + 0.004, 0.070) < 0.010))[:, None], np.array((104, 134, 134), float), out)
    S += [_box(tile, (t0, -0.012, PLAT_Z), (t1, c0, top), mat=pane), _box(tile, (t0 - 0.010, -0.016, top), (t1 + 0.010, c0 + 0.010, top + 0.8), ST_W, snow=True), _box(tile, (0.455, c0, PLAT_Z), (0.545, c0 + 0.004, px(18.0)), (92, 108, 112))]
    footbridge(c0, 1.0, lambda fn, col, mat, glass: S.append(Solid(fn, col, "front", glass, mat, mat is not None)))
    # the slanting leg and its foot
    S += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.20, PLAT_Z), (a, 0.36, px(SB_DECK - 2.0)), 0.9), ST_W, part=sp, snow=False) for a in (b0 + 0.02, b1 - 0.02)]
    return S


# ----------------------------------------------------------------- Srbsko
SR_BASE, RUST = (170, 166, 160), (142, 74, 44)


def srbsko(shelter):
    def model(tile):
        """Srbsko, rebuilt in 2025: a long shelter whose ends are solid plates of rust-brown steel, between them glass in black frames, a flat dark roof; light paving, a yellow line, a black railing (photos Zrekonstruovaná železniční zastávka v Srbsku; Nově zrekonstruovaná železniční zastávka v Srbsku)"""
        a0, a1 = ends(tile, 0.04)
        S = [platform(tile, base=SR_BASE, tactile=False, line=(236, 172, 40)), _box(tile, (a0, 0.375, PLAT_Z), (a1, 0.385, PLAT_Z + 0.02), (112, 114, 116))]
        S += [_box(tile, (a0, 0.002, z), (a1, 0.010, z + 0.5), BLACK) for z in (PLAT_Z + 1.2, PLAT_Z + 4.0)] + [_box(tile, (a - 0.003, 0.002, PLAT_Z), (a + 0.003, 0.010, PLAT_Z + 4.2), BLACK) for a in every(tile, 1 / 22)]
        b0, b1, c0, c1, zt = 0.16, 0.84, 0.024, 0.165, 11.4
        if not shelter or not (a0 <= b0 and b1 <= a1):
            from rail import lamps, platform_furniture
            return S + lamps(tile, (52, 56, 62), at=(0.25,)) + (name_board(tile, post=BLACK, a=0.62) if tile.end_a0 or tile.end_a1 else []) + platform_furniture(tile, (142, 92, 60), a=0.42)

        def plate(ctx):
            out = noisy(RUST, ctx, 16)
            out = np.where((np.abs(np.mod(ctx.c - c0, 0.07) - 0.035) > 0.0325)[:, None], out - 16, out)
            return np.where((np.abs(ctx.z - 7.0) < 0.6)[:, None] & (np.mod(ctx.c + ctx.a, 0.022) < 0.012)[:, None], np.array((66, 40, 30), float), out)
        for b in (b0, b1 - 0.055):                                             # the rusty cases at both ends, open towards the track
            S.append(_box(tile, (b, c0, PLAT_Z), (b + 0.055, c1, zt), mat=plate))
        S += [_box(tile, (b0 + 0.055, c0 - 0.002, PLAT_Z + 0.6), (b1 - 0.055, c0 + 0.003, zt - 0.4), GLASS, glass=0.58)]
        S += [_box(tile, (a - 0.005, c0 - 0.004, PLAT_Z), (a + 0.005, c0 + 0.006, zt), BLACK) for a in np.linspace(b0 + 0.06, b1 - 0.06, 6)] + [_box(tile, (a - 0.005, c1 - 0.008, PLAT_Z), (a + 0.005, c1, zt), BLACK) for a in np.linspace(b0 + 0.06, b1 - 0.06, 4)[1:3]]

        def roof(ctx):
            return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((108, 112, 118), ctx, 5), np.array((58, 62, 68), float))
        S.append(_box(tile, (b0 - 0.024, c0 - 0.020, zt), (b1 + 0.024, c1 + 0.024, zt + 1.5), mat=roof, snow=True))
        return S + [_box(tile, (0.32, c0 + 0.020, PLAT_Z + 1.4), (0.68, c0 + 0.050, PLAT_Z + 2.0), (150, 96, 60))]
    return model


MODELS = {
    "rail_rajska": long_roof("rajska"), "rail_rajska_open": open_platform(base=LONG["rajska"]["base"], post=(58, 62, 68), bench=BLACK, line=YELLOW),
    "rail_kacerov": long_roof("kacerov"), "rail_kacerov_open": open_platform(base=LONG["kacerov"]["base"], post=(70, 74, 80), bench=BLACK, line=YELLOW), "rail_kacerov_wall": kacerov_wall,
    "rail_vrsovice": vrsovice, "rail_vrsovice_open": open_platform(base=(188, 187, 183), post=(150, 154, 158), bench=(92, 96, 100), line=YELLOW),
    "rail_podbaba": podbaba, "rail_podbaba_open": podbaba_open,
    "stc_kladno": kladno, "stc_kladno_narrow": kladno_narrow, "stc_kladno_open": open_platform(base=KL_BASE, post=KL_P, bench=KL_P, line=YELLOW),
    "stc_strancice": strancice, "stc_strancice_island": strancice_island, "stc_strancice_bridge": strancice_bridge, "stc_strancice_open": open_platform(base=ST_BASE, post=(196, 200, 200), bench=(120, 124, 128), line=YELLOW),
    "stc_srbsko": srbsko(True), "stc_srbsko_open": srbsko(False),
}

"""Bus stations of the Plzeňský kraj outside Plzeň (group StationsPLK, road): Klatovy (the new terminal of December 2025), Domažlice, Rokycany, Sušice and Planá (January 2026), on the
parts of bus.py and zlk_st.py. L is the far kerb (north or west of the road), P the near one.

After the list of the Plzeň timetable session of 2026-12-22 (stations_road.md, entries 8 to 11 and 27) and the pictures named per model.
"""
from __future__ import annotations

import numpy as np

import bus
from bus import EDGE, KERB, every, setts
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import bar
from metro import ends, noisy, side
from pak_road import both
import signs
from zlk_st import clear, number_post, v_bus

ANTH, TIMBER = (62, 66, 72), (150, 108, 76)


def _plan(tile, w=EDGE, round0=True, round1=True, a0=0.0, a1=1.0):
    """half width of an island roof at a: whole, or a half circle at its ends"""
    def f(a):
        k = np.ones_like(np.asarray(a, float)) * w
        for on, e in ((round0, a - a0), (round1, a1 - a)):
            if on:
                k = np.minimum(k, w * np.sqrt(np.clip(1 - (np.clip(w - e, 0, w) / w) ** 2, 0, 1)))
        return k
    return f


def _slab(tile, plan, z0, z1, mat, a0, a1, taper=0.0):
    def d(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = np.clip((z1 - z) / (z1 - z0), 0, 1)
        e = np.maximum(c - plan(a) + taper * t, np.maximum(a0 - a, a - a1))
        return np.maximum(np.maximum(e, -0.01 - c) * TW * 0.6, np.maximum(z0 - z, z - z1) * ZW)
    return Solid(d, mat=mat, part=side(tile))


def _glazed_wall(tile, a0, a1, n, zt, c=0.050, bench=True):
    """the wall of Klatovy: slim anthracite posts close together with glass between them on a low plinth that carries a timber bench"""
    lo, hi = ends(tile, 0.02)
    if a0 < lo or a1 > hi:
        return []
    S = [bar(tile, (a0 - 0.02, c - 0.012, 0.4), (a1 + 0.02, c + 0.012, 2.4), ANTH), bar(tile, (a0, c - 0.002, 2.4), (a1, c + 0.002, zt), (176, 198, 206), glass=0.62)]
    for a in np.linspace(a0, a1, n):
        S.append(bar(tile, (a - 0.0045, c - 0.008, 2.4), (a + 0.0045, c + 0.008, zt), ANTH))
    return S + ([bar(tile, (a0 - 0.02, c + 0.008, 2.4), (a1 + 0.02, c + 0.036, 3.1), TIMBER)] if bench else [])


def _white_top(ctx):
    top = noisy((232, 234, 234), ctx, 4)
    return np.where((ctx.n[:, 2] > 0.6)[:, None], top, np.array(ANTH, float))


KL_BASE, KL_LANE = (176, 158, 154), (196, 194, 190)


def klatovy_oval(tile):
    """Klatovy, the single shelter: an oval roof slab with fully round ends, white on top, a thin anthracite edge, on eight slim posts close together with glass between them, a low plinth with
    a timber bench (zdopravy.cz, December 2025)"""
    S = [bus.platform(tile, KL_BASE, joints=0.036), setts(tile, KERB, 0.31, KL_LANE)]
    a0, a1 = ends(tile, 0.02)
    if a0 <= 0.16 and 0.84 <= a1:
        S.append(_slab(tile, _plan(tile, a0=0.16, a1=0.84), 13.0, 14.4, _white_top, 0.16, 0.84, 0.010))
        S += _glazed_wall(tile, 0.30, 0.70, 8, 13.1)
    return S + number_post(tile, 0.10, ANTH)


def klatovy_long(tile):
    """Klatovy, the long roof from the station house along the lanes: one flat slab, white on top with a thick anthracite edge, its far end fully round, on one line of strong dark posts, under it
    the same glazed walls (iROZHLAS and the kraj's page, December 2025)"""
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, KL_BASE, joints=0.036), setts(tile, KERB, 0.31, KL_LANE), _slab(tile, _plan(tile, round0=False, round1=tile.end_a1, a0=a0, a1=a1), 13.4, 15.6, _white_top, a0, a1, 0.006)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.040, 0.013, bus.PLAT_Z, 13.6), ANTH, part=side(tile), snow=False))
    return S + _glazed_wall(tile, 0.36, 0.64, 6, 13.5) + number_post(tile, 0.10, ANTH)


def domazlice(tile):
    """Domažlice, Poděbradova: a high flat roof with a band of light grey ribbed sheet about a metre deep all round, dark boards underneath, its end drawn out to a point like a ship's bow, on slim
    grey steel posts, low white railings, tall white stand boards (photos Domažlice, autobusové nádraží Poděbradova; autobusové nádraží (9347))"""
    a0, a1 = ends(tile, 0.02)

    def plan(a):
        k = np.ones_like(np.asarray(a, float)) * EDGE
        return np.minimum(k, EDGE * np.clip((a1 - a) / 0.42, 0, 1)) if tile.end_a1 else k

    def sheet(ctx):
        rib = np.mod(ctx.a + ctx.c, 0.020) < 0.007
        out = np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((126, 128, 130), ctx, 6), noisy((206, 206, 206), ctx, 4))
        return np.where((rib & (ctx.n[:, 2] < 0.6))[:, None], out - 30, out)
    S = [bus.platform(tile, (150, 148, 146), joints=0.04), _slab(tile, plan, 13.6, 17.4, sheet, a0, a1)]
    for a in every(tile, 1 / 3, 1 / 6):
        if not (tile.end_a1 and a > 0.80):
            S.append(bar(tile, (a - 0.0065, 0.086, bus.PLAT_Z), (a + 0.0065, 0.099, 13.8), (134, 138, 142)))
    for z in (3.2, 5.0):
        S.append(bar(tile, (a0, 0.010, z - 0.25), (a1, 0.016, z + 0.25), (236, 236, 234)))
    for a in every(tile, 1 / 6, 1 / 12):
        S.append(bar(tile, (a - 0.004, 0.009, bus.PLAT_Z), (a + 0.004, 0.017, 5.2), (236, 236, 234)))
    if a0 <= 0.46 <= a1:
        def disc(ctx):
            d = np.hypot((ctx.a - 0.46) * TW, (ctx.z - 9.0) * ZW)
            out = np.tile(np.array((244, 244, 242), float), (ctx.z.size, 1))
            return np.where((((d < 2.1) & (d > 1.4)) | (np.abs(ctx.a - 0.46) < 0.004) & (d < 1.0))[:, None], np.array((30, 32, 36), float), out)
        S.append(bar(tile, (0.433, 0.112, bus.PLAT_Z), (0.487, 0.122, 11.4), None, mat=disc))
    return S + bus.furniture(tile, bench=(112, 160, 196))


rokycany_bus = v_bus((206, 208, 206), (134, 124, 114), (112, 104, 98), (150, 142, 134), (150, 146, 142), (58, 132, 92), (140, 184, 210), steel=(198, 202, 202),
                     doc="""Rokycany: butterfly roofs of brown-grey corrugated sheet on one row of white-grey steel posts with slanting arms, green railings, light blue benches (photo Rokycany, autobusové
nádraží (08), November 2026)""")


def susice(tile):
    """Sušice at the railway station: one long low roof of dark corrugated sheet, nearly flat, on a row of white posts that fork into a Y at the top, square white number boards, short orange-red tube
    railings, light blue benches (street view of October 2022 named in the list)"""
    a0, a1 = ends(tile, 0.02)
    sp = side(tile)
    rz = lambda c: 12.6 + 1.3 * np.clip(c / EDGE, 0, 1)                                           # noqa: E731

    def sheet(ctx):
        out = np.where((ctx.n[:, 2] > 0.3)[:, None], noisy((96, 92, 92), ctx, 7), noisy((110, 106, 104), ctx, 5))
        return np.where((np.mod(ctx.a, 0.026) < 0.010)[:, None], out - 18, out)
    S = [bus.platform(tile, (146, 144, 142), joints=0.05), Solid(lambda p: sd_profile(p, a0, a1, -0.01, EDGE, rz, 1.0), mat=sheet, part=sp)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(bar(tile, (a - 0.008, 0.0, bus.PLAT_Z), (a + 0.008, 0.010, 9.0), (238, 238, 236)))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.004, 8.8), (a, 0.096, 13.0), 0.62), (238, 238, 236), part=sp, snow=False))
        if a0 <= a + 0.05 <= a1:
            S.append(bar(tile, (a + 0.012, 0.004, 7.8), (a + 0.052, 0.009, 10.2), (246, 246, 244)))
            S.append(bar(tile, (a + 0.027, 0.009, 8.4), (a + 0.036, 0.0105, 9.6), (30, 32, 36)))
    for m0 in (0.17, 0.67):
        if a0 <= m0 and m0 + 0.18 <= a1:
            S.append(bar(tile, (m0, 0.118, 5.0), (m0 + 0.18, 0.124, 5.5), (226, 84, 40)))
            S += [bar(tile, (q - 0.003, 0.118, bus.PLAT_Z), (q + 0.003, 0.124, 5.4), (226, 84, 40)) for q in (m0 + 0.004, m0 + 0.09, m0 + 0.176)]
    return S + bus.furniture(tile, bench=(132, 180, 208))


def plana(tile):
    """Planá, Petrské předměstí (January 2026): a long thin roof slab, nearly black, with fully round ends, its edge tapering like a boat's with a row of gills, on broad upright slabs of raw concrete
    set across the island and thin black posts, big free letters of grey steel on the roof's edge (gallery of tachovsky.denik.cz, January 2026)"""
    a0, a1 = ends(tile, 0.02)
    sp, plan = side(tile), _plan(tile, round0=tile.end_a0, round1=tile.end_a1, a0=a0, a1=a1)

    def dark(ctx):
        out = np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((70, 72, 76), ctx, 5), np.array((40, 42, 46), float))
        return np.where(((np.mod(ctx.a, 0.022) < 0.009) & (ctx.n[:, 2] < 0.6))[:, None], np.array((92, 94, 98), float), out)
    S = [bus.platform(tile, (188, 184, 178), joints=0.04), setts(tile, KERB, 0.31, (104, 104, 106)), _slab(tile, plan, 13.0, 15.2, dark, a0, a1, 0.016)]

    def raw(ctx):
        out = noisy((192, 190, 184), ctx, 7)
        return np.where((np.mod(ctx.z, 3.4) < 0.3)[:, None], out - 18, out)
    if a0 <= 0.47 and 0.53 <= a1:
        S.append(bar(tile, (0.478, 0.0, bus.PLAT_Z), (0.522, 0.088, 13.2), None, mat=raw))
    for a in (0.18, 0.80):
        if a0 <= a <= a1:
            S.append(bar(tile, (a - 0.005, 0.050, bus.PLAT_Z), (a + 0.005, 0.060, 13.2), (30, 32, 36)))
    lo, hi = max(a0, 0.16 if tile.end_a0 else 0.02), min(a1, 0.84 if tile.end_a1 else 0.98)

    def letters(p):
        a, z = p[0] / TW, p[2] / ZW
        u = np.mod(a, 0.050)
        stroke = np.minimum(np.abs(u - 0.008) - 0.0045, np.maximum(np.abs(u - 0.022) - 0.015, np.minimum(np.abs(z - 17.9), np.abs(z - 16.5)) * 0.010 - 0.0045))
        return np.maximum(sd_box(p, (lo, EDGE - 0.034, 15.2), (hi, EDGE - 0.028, 18.4)), stroke * TW * 0.7)
    S.append(Solid(letters, (176, 182, 188), part=sp, snow=False))
    return S + [x for m0 in (0.28, 0.62) if a0 <= m0 and m0 + 0.10 <= a1 for x in [bar(tile, (m0, 0.040, 2.4), (m0 + 0.10, 0.066, 3.1), TIMBER)]]


MODELS = {"plk_klatovy_oval": clear(klatovy_oval, (232, 234, 234)), "plk_klatovy_long": clear(klatovy_long, (232, 234, 234)), "plk_domazlice_bus": clear(domazlice, (126, 128, 130)), "plk_rokycany_bus": rokycany_bus,
          "plk_susice_bus": clear(susice, (96, 92, 92)), "plk_plana_bus": clear(plana, (70, 72, 76))}
for _k in ("plk_domazlice_bus", "plk_susice_bus", "plk_plana_bus"):
    MODELS[_k] = signs.signed(MODELS[_k], "idpk1")
MODELS["plk_rokycany_bus_bs"] = both(MODELS["plk_rokycany_bus"])

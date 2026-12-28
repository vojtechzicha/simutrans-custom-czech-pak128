"""The tram stops of Liberec and Jablonec nad Nisou (VZ-StationsLBK-tram), after the list of the session of the Liberecký kraj (stops_lbk.md of 28 December 2026, kinds T1-T3) and photographs on Wikimedia Commons: in the street the raised
pavement with the red post, the islands with a glazed railing, and the platforms of line 11, rebuilt until May 2024, beside their own track. The post stands on the tile with the platform's head."""
from __future__ import annotations

import numpy as np

import bus
import signs
from core import TW, ZW, Solid, sd_box
from lbk_road import LIBEREC_GREEN
from metro import ends, noisy, side
from msk_tram import EDGE, _slab, bx, railing, shifted
from pak_road import arched_shelter, nocut
from ulk_tram import flat

GREY, PALE, RED, GLASS = (92, 98, 104), (196, 192, 184), (182, 78, 68), (196, 214, 216)


def _street(tile):
    """a raised pavement with a pale stone kerb and a red strip"""
    return [_slab(tile, 0.0, bus.KERB, 1.0, (168, 146, 138), True, RED, kerb=(216, 212, 202), back=False)]


def _island(tile):
    """a paved island, towards the road a railing of grey posts with clear glass (photo Liberec tram 2025 5)"""
    a0, a1 = ends(tile, 0.03)
    return [_slab(tile, 0.165, EDGE, 1.2, (172, 168, 162), True, RED)] + railing(tile, 0.171, GREY, rails=1, z=5.0) + nocut([bx(tile, (a0, 0.1705, 1.6), (a1, 0.1715, 4.7), GLASS, glass=0.55)])


def _own(tile):
    """beside the line's own track: pale paving with a line of red, its side of pale concrete blocks with a row of round holes, a dark grey tube railing at the back (report of 4 May 2024, looked at only)"""
    S = [_slab(tile, 0.140, EDGE, 1.8, PALE, True, RED, kerb=(222, 218, 208))]
    a0, a1 = ends(tile, 0.02)

    def holes(ctx):
        out = noisy((206, 202, 192), ctx, 6)
        h = (np.mod(ctx.a, 0.050) - 0.025) ** 2 * 64 ** 2 + ((ctx.z - 0.9) * 1.4) ** 2 < 0.55
        return np.where(h[:, None], np.array((104, 102, 98), float), out)
    return S + [bx(tile, (a0, EDGE, -0.5), (a1, EDGE + 0.003, 1.7), mat=holes)] + railing(tile, 0.146, (72, 76, 82), z=5.2)


def green(tile, cb):
    """the arched shelter of Liberec (lbk_road.liberec)"""
    S = arched_shelter(tile, LIBEREC_GREEN, b0=0.27, bays=4, w=0.115, sheet=(214, 216, 204), poster=True, bench=(116, 84, 60))
    return nocut(shifted(S, cb - 0.022)) if S else []


def long_flat(tile, cb):
    """the islands' shelter: grey steel, a long flat roof, glass, a poster case as its end wall (nádraží, U Lomu)"""
    S = flat(tile, cb)
    if not S:
        return S

    def ad(ctx):
        pic = (ctx.z > 2.6) & (ctx.z < 8.4) & (np.abs(ctx.n[:, 0]) > 0.6)
        out = np.where(pic[:, None], np.array((228, 230, 232), float), np.array(GREY, float))
        return np.where((pic & (np.abs(ctx.z - 6.2) < 1.3))[:, None], np.array((190, 60, 70), float), out)
    return S + nocut([bx(tile, (0.752, cb, 1.6), (0.768, cb + 0.110, 9.4), mat=ad)])


def panelled(tile, cb):
    """the new shelter of line 11: a grey steel frame, a flat ribbed roof, glass, one closed wall of orange-brown panels"""
    S = flat(tile, cb)

    def wall(ctx):
        out = noisy((176, 104, 62), ctx, 7)
        return np.where((np.mod(ctx.z, 2.2) < 0.3)[:, None], out - 34, out)
    return S + nocut([bx(tile, (0.24, cb - 0.003, 1.4), (0.41, cb + 0.004, 9.2), mat=wall), bx(tile, (0.236, cb, 1.4), (0.246, cb + 0.110, 9.4), mat=wall)]) if S else S


def _stop(ground, sign, c, shelter=None, cb=0.0, z=1.2):
    def model(tile):
        return ground(tile) + (shelter(tile, cb) if shelter else []) + signs.tram(tile, sign, c, z)
    model.__doc__ = shelter.__doc__ if shelter else ground.__doc__
    model.rooflights = {"lo": 0.30, "hi": 0.45, "zmin": 16.0}
    if ground is _street:
        model.road = True
    return model


MODELS = {"lbk_t_street": _stop(_street, "dpmlj_red", 0.098, z=1.0), "lbk_t_street_arched": _stop(_street, "dpmlj_red", 0.098, green, 0.016, 1.0), "lbk_t_street_led": _stop(_street, "dpmlj_led", 0.105, z=1.0),
          "lbk_t_street_led_arched": _stop(_street, "dpmlj_led", 0.105, green, 0.016, 1.0), "lbk_t_island": _stop(_island, "dpmlj_led", 0.300), "lbk_t_island_flat": _stop(_island, "dpmlj_led", 0.300, long_flat, 0.184),
          "lbk_t_own": _stop(_own, "dpmlj_led", 0.290, z=1.8), "lbk_t_own_panelled": _stop(_own, "dpmlj_led", 0.290, panelled, 0.160, 1.8)}


# ---------------------------------------------------------------------- Fügnerova and Šaldovo náměstí
F_RED, F_WHITE, MILK = (206, 48, 44), (232, 228, 214), (222, 228, 228)


def fugnerova_arch(tile):
    """Terminal Fügnerova, the middle of the building: a high round arch over the tram track like the end of a glass barrel, all steel in bright red, in it a black and white clock 4.5 m wide; the trams pass under it (photos Fügnerova station, Liberec, 2026-04-22; Trams in Liberec (8)). One tile, once"""
    zs, h, r0 = 10.0, 14.5, 0.475
    S = [bx(tile, (0.0, c0, 0), (1.0, c1, 0.6), mat=lambda ctx: noisy((196, 188, 172), ctx, 8) - np.where((np.mod(ctx.a, 0.045) < 0.004) | (np.mod(ctx.c, 0.045) < 0.004), 14.0, 0.0)[:, None]) for c0, c1 in ((0.0, 0.30), (0.70, 1.0))]
    for s in S:
        s.part = "back"

    def rad(p):
        u, v = (p[1] / TW - 0.5) / r0, (p[2] / ZW - zs) / h
        return np.sqrt(u * u + np.maximum(v, 0) ** 2)

    def shell(t0, t1):
        def f(p):
            r = rad(p)
            return np.maximum(np.maximum(-p[0], p[0] - TW), np.maximum(np.maximum(t0 - r, r - t1) * 14.0, (zs - 0.2 - p[2] / ZW) * ZW))
        return f

    def rib(a):
        def f(p):
            r = rad(p)
            return np.maximum((np.abs(p[0] / TW - a) - 0.012) * TW, np.maximum(np.maximum(0.95 - r, r - 1.045) * 14.0, (zs - 0.2 - p[2] / ZW) * ZW))
        return f

    def end(a):
        def f(p):
            return np.maximum((np.abs(p[0] / TW - a) - 0.008) * TW, np.maximum((rad(p) - 0.965) * 14.0, (zs - p[2] / ZW) * ZW))
        return f

    def face(ctx):
        c, z = (ctx.c - 0.5) * 64, (ctx.z - zs - 6.2) * 1.55
        d = np.hypot(c, z)
        an = np.arctan2(c, z)
        out = np.where(((np.mod(c + 32, 6.4) < 0.8) | (np.mod(ctx.z - zs, 3.6) < 0.5))[:, None], np.array((186, 92, 88), float), np.array((196, 206, 208), float))
        out = np.where((d < 11.6)[:, None], np.array((236, 238, 236), float), out)
        out = np.where(((d < 11.6) & (d > 7.6) & (np.abs(np.mod(an + np.pi / 12, np.pi / 6) - np.pi / 12) < 0.17))[:, None], np.array((34, 34, 38), float), out)
        hand = ((np.abs(an - 0.95) < 0.14) & (d < 7.0)) | ((np.abs(an + 2.2) < 0.12) & (d < 8.4))
        return np.where((hand | (np.abs(d - 11.8) < 0.7))[:, None], np.array((34, 34, 38), float), out)
    top = [Solid(shell(0.975, 1.015), (214, 222, 222), "front", 0.40, None, False)] + [Solid(rib(a), F_RED, "front", snow=False) for a in (0.02, 0.26, 0.5, 0.74, 0.98)] + [Solid(end(a), mat=face, part="front", glass=0.12, snow=False) for a in (0.03, 0.97)]
    legs = [Solid(lambda p, a=a, c=c: sd_box(p, (a - 0.018, c - 0.014, 0), (a + 0.018, c + 0.014, zs + 0.4)), F_RED, "back" if c < 0.5 else "front", snow=False) for a in (0.05, 0.95) for c in (0.035, 0.965)]
    legs += [Solid(lambda p, a=a: sd_box(p, (a - 0.010, 0.03, zs - 0.6), (a + 0.010, 0.97, zs + 0.5)), F_RED, "front", snow=False) for a in (0.03, 0.97)]
    return S + legs + top


def hoop(tile):
    """a tall grey steel hoop across the street that carries the wire"""
    P = [Solid(lambda p, c=c: sd_box(p, (0.488, c - 0.008, 0), (0.512, c + 0.008, 21.0)), GREY, "back" if (c < 0.5) != tile.near else "front", snow=False) for c in (0.035, 0.965)]
    return P + [Solid(lambda p: sd_box(p, (0.490, 0.035, 20.4), (0.510, 0.965, 21.6)), GREY, "front", snow=False)]


def _stone(tile):
    """the pedestrian street of pale stone slabs with the hoops over it (photo Liberec, ulice Fügnerova, 2026)"""
    return [_slab(tile, 0.0, bus.KERB, 0.8, (202, 196, 182), True, RED, kerb=(216, 212, 202), back=False)] + hoop(tile)


def _beds(tile):
    """Šaldovo náměstí: wide islands with beds of red flowers and a dark green railing (photo Šaldovo náměstí, Liberec, 2026)"""
    G = (34, 84, 62)

    def bed(ctx):
        k = np.mod(np.floor(ctx.a * 90) * 7 + np.floor(ctx.c * 200) * 3, 5)
        return np.where((k < 2)[:, None], np.array((202, 44, 50), float), np.where((k < 4)[:, None], np.array((66, 120, 60), float), np.array((92, 142, 76), float)))
    S = [_slab(tile, 0.130, EDGE, 1.2, (176, 170, 162), True, RED)] + railing(tile, 0.172, G, z=4.8)
    a0, a1 = ends(tile, 0.03)
    return S + nocut([bx(tile, (a0, 0.134, 1.0), (a1, 0.165, 2.4), mat=bed)])


def bays(tile, cb):
    """Šaldovo náměstí: one very long dark shelter whose roof is a row of small milky bays with a red-brown edge"""
    a0, a1 = ends(tile, 0.04)
    D, E = (54, 56, 60), (134, 66, 52)

    def roof(ctx):
        t = np.abs(np.mod(ctx.a, 0.10) - 0.05) / 0.05
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array(E, float), np.where((t > 0.84)[:, None], np.array(E, float), np.array(MILK, float) - 26 * (1 - t)[:, None]))
    S = [Solid(lambda p: np.maximum(sd_box(p, (a0, cb, 9.4), (a1, cb + 0.120, 13.0)), (p[2] / ZW - 10.6 - 1.7 * np.sqrt(np.clip(1 - ((np.mod(p[0] / TW, 0.10) - 0.05) / 0.05) ** 2, 0, 1))) * ZW * 0.5), mat=roof, part=side(tile))]
    S += [bx(tile, (a0 + 0.01, cb + 0.002, 1.2), (a1 - 0.01, cb + 0.005, 9.4), (150, 166, 170), glass=0.55)] + [bx(tile, (a - 0.005, cb, 1.2), (a + 0.005, cb + 0.010, 9.6), D) for a in np.arange(0.05, 1.0, 0.10) if a0 < a < a1]
    return nocut(S + [bx(tile, (a0 + 0.08, cb + 0.020, 2.8), (a1 - 0.08, cb + 0.045, 3.4), (120, 84, 60))])


for _m in (fugnerova_arch,):
    _m.road = True
    _m.rooflights = None
MODELS.update({"lbk_t_fugnerova_arch": fugnerova_arch, "lbk_t_fugnerova": _stop(_stone, "dpmlj_led", 0.105, z=0.8), "lbk_t_fugnerova_shelter": _stop(_stone, "dpmlj_led", 0.105, green, 0.016, 0.8), "lbk_t_saldovo": _stop(_beds, "dpmlj_led", 0.300, bays, 0.176)})

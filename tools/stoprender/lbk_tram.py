"""The tram stops of Liberec and Jablonec nad Nisou (VZ-StationsLBK-tram), after the list of the session of the Liberecký kraj (stops_lbk.md of 28 December 2026, kinds T1-T3) and photographs on Wikimedia Commons: in the street the raised
pavement with the red post, the islands with a glazed railing, and the platforms of line 11, rebuilt until May 2024, beside their own track. The post stands on the tile with the platform's head."""
from __future__ import annotations

import numpy as np

import bus
import signs
from core import Solid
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

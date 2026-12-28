"""The tram stops of Most and Litvínov (VZ-StationsULK-tram) and the terminal at Litvínov station (its tram platform here, its bus stands in VZ-StationsULK-road), after the list of the Ústecký timetable session (stations_road.md nos. 4, 6, 7, 8;
28 December 2026) and street pictures of Panoramax (CC BY-SA, March 2026: 51ca859d and cac9a557 1. náměstí, 90ab1702 Sportovní hala, 28bc1c29 Souš). The terminal was seen on the pictures of a project study (iti-ucha.cz), looked at only."""
from __future__ import annotations

import numpy as np

import bus
import signs
from core import Solid, sd_profile
from msk_tram import EDGE, _slab, bx, railing, shifted
from metro import noisy, side
from pak_road import arched_shelter, nocut
from plk_road import wing

SLATE, GREEN_GREY, ZINC, RED = (70, 74, 80), (112, 126, 122), (170, 176, 180), (176, 84, 72)


def flat(tile, cb):
    """The shelter of the town platforms: grey-green steel posts, clear glass, a thin flat sheet roof that rises a little to one side, one bench (street pictures 51ca859d, 90ab1702)"""
    b0, b1, cf = 0.24, 0.76, cb + 0.110
    if (tile.end_a0 and b0 < 0.02) or (tile.end_a1 and b1 > 0.98):
        return []

    def rz(c):
        return 9.6 + 1.3 * np.clip((np.asarray(c) - cb) / 0.13, 0, 1)

    def sheet(ctx):
        out = noisy((176, 184, 182), ctx, 4)
        out = np.where((np.mod(ctx.a, 0.030) < 0.007)[:, None], out - 14, out)
        return np.where((ctx.n[:, 2] < 0.4)[:, None], np.array(GREEN_GREY, float), out)
    S = [Solid(lambda p: sd_profile(p, b0 - 0.014, b1 + 0.014, cb - 0.012, cf + 0.024, rz, 0.7), mat=sheet, part=side(tile)), bx(tile, (b0, cb - 0.002, 1.8), (b1, cb + 0.002, 9.0), (196, 212, 214), glass=0.62), bx(tile, (b0 + 0.08, cb + 0.016, 3.0), (b1 - 0.08, cb + 0.042, 3.6), (140, 100, 68))]
    for a in np.linspace(b0, b1, 5):
        S.append(bx(tile, (a - 0.004, cb - 0.004, 1), (a + 0.004, cb + 0.004, 9.8), GREEN_GREY))
    for a in (b0, b1):
        S += [bx(tile, (a - 0.004, cf - 0.004, 1), (a + 0.004, cf + 0.004, 10.8), GREEN_GREY), bx(tile, (a - 0.002, cb, 1.8), (a + 0.002, cf, 9.0), (196, 212, 214), glass=0.62)]
    return nocut(S)


def arches(tile, cb):
    """The shelter outside the town: three shallow arches of milky sheet on grey tubes (street picture 28bc1c29, Souš)"""
    S = arched_shelter(tile, ZINC, b0=0.26, bays=3, w=0.160, sheet=(214, 220, 216), poster=False, bench=(140, 100, 68))
    return nocut(shifted(S, cb - 0.022)) if S else []


def striped(tile, cb):
    """Litvínov, nádraží (2022): slim dark grey posts, one flat glass roof with broad white stripes, rows of white paper clips on the glass (the shelter of plk_road.wing, darker)"""
    S = wing(tile)
    for s in S:
        if s.mat is None and tuple(s.color) == (112, 118, 122):
            s.color = SLATE
    return nocut(shifted(S, cb - 0.012)) if S else []


def _city(tile):
    return [_slab(tile, 0.165, EDGE, 1.2, (164, 162, 158), True, RED)] + railing(tile, 0.171, SLATE, rails=3, z=4.8)


def _fast(tile):
    return [_slab(tile, 0.120, EDGE, 1.2, (150, 150, 148), True, (196, 190, 176))] + railing(tile, 0.126, ZINC)


def _common(tile):
    """a common platform, trams on its inner edge and buses on the outer one: cream-grey blocks with a brick-red strip along the edge"""
    return [_slab(tile, 0.0, EDGE, 1.2, (202, 196, 182), True, RED, kerb=(226, 222, 212), back=False)]


def _stop(ground, shelter=None, cb=0.176, sign="most_led", c=0.290):
    def model(tile):
        S = ground(tile) + (shelter(tile, cb) if shelter else [])
        return S + signs.tram(tile, sign, c, 1.2)
    model.__doc__ = shelter.__doc__ if shelter else None
    model.rooflights = {"lo": 0.30, "hi": 0.45, "zmin": 16.0}
    return model


def litvinov_bus(tile):
    """Litvínov, nádraží, a bus stand of the terminal: the other edge of the common platform, a bay of light concrete, yellow zigzag, the striped shelter, the post with the black display (page 1 and 3 of the project study)"""
    S = [bus.platform(tile, (202, 196, 182), RED, joints=0.03), bus.setts(tile, color=(178, 176, 170)), bus.stop_marking(tile)]
    shelter = wing(tile)
    for s in shelter:
        if s.mat is None and tuple(s.color) == (112, 118, 122):
            s.color = SLATE
    return S + shelter + signs.post(tile, "most_led", 0.11, z=2.0)


litvinov_bus.road = True
MODELS = {"ulk_t_city": _stop(_city, None, sign="most"), "ulk_t_city_flat": _stop(_city, flat), "ulk_t_fast": _stop(_fast, None, 0.130, "most", 0.28), "ulk_t_fast_arches": _stop(_fast, arches, 0.140, "most", 0.29),
          "ulk_t_litvinov": _stop(_common, striped, 0.060, c=0.29), "ulk_t_litvinov_open": _stop(_common, None, c=0.29), "ulk_litvinov_bus": litvinov_bus}

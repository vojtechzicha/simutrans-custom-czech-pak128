"""The ordinary road stops of the Ústecký kraj (VZ-StationsULK-road), after the lists of the Ústecký timetable session (stops_regular.md and stations_road.md of 28 December 2026): in the villages the plain old Czech disc, for which the kraj has
no design of its own, with the shelters seen there, and the looks of the towns: Ústí nad Labem's red pillar, Teplice's dark blue post with its yellow back and the blue arches, the plate with the yellow name strip of Most and Litvínov, the
blue barrels of Chomutov and Jirkov, Děčín's pillar in an orange-red frame. Street pictures of Panoramax (CC BY-SA) and photographs on Wikimedia Commons are named per model; pictures of transphoto.org and street views were looked at only."""
from __future__ import annotations

import numpy as np

import signs
from bus import EDGE
from core import Solid, sd_profile
from iredo_road import SHELTERS, box, inside, part, patch, timber, village
from iredo_road import curved as red_curved
from metro import noisy, side
from msk_road import tinted
from pak_road import arched_shelter, litter, nocut
from plk_road import DARK_GREEN, _shelter, city_light, dark_glass

NAVY, SKY, VIOLET, SLATE, ZINC, ANTHRACITE = (34, 48, 128), (44, 108, 178), (78, 50, 62), (74, 78, 84), (176, 182, 186), (58, 62, 68)


def _post(name, bin_=None):
    def draw(tile):
        S = signs.post(tile, name)
        return S + litter(tile, signs.head(tile, off=0.19), 0.075, bin_, z=0.3) if S and bin_ else S
    return draw


def sheet_hut(tile):
    """The hut of the road Chomutov - Klášterec: a steel frame clad in pale green-grey sheet, closed on three sides and higher at the road, over the opening a panel with the name of the village in big dark capitals (street pictures of Zelená and
    Málkov, July 2024)"""
    b0, b1, cf = 0.39, 0.75, 0.112
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 9.4 + 2.8 * np.clip(np.asarray(c) / cf, 0, 1)

    def sheet(ctx):
        out = noisy((142, 172, 160), ctx, 5)
        return np.where((np.mod(ctx.a + ctx.c, 0.022) < 0.005)[:, None], out - 14, out)

    def name(ctx):
        out = noisy((150, 180, 168), ctx, 4)
        t = (np.abs(ctx.z - 10.5) < 0.85) & (np.abs(ctx.a - 0.57) < 0.125) & (np.mod(ctx.a - 0.445, 0.042) < 0.028) & (ctx.n[:, 1] ** 2 + ctx.n[:, 0] ** 2 > 0.5)
        return np.where(t[:, None], np.array((44, 54, 54), float), out)

    def top(ctx):
        return np.where((ctx.n[:, 2] > 0.4)[:, None], noisy((168, 176, 174), ctx, 6), np.array((116, 142, 132), float))
    S = [patch(tile, b0 - 0.02, b1 + 0.02), box(tile, (b0, 0.0, 0), (b1, 0.008, 9.4), mat=sheet), box(tile, (b0, cf - 0.006, 9.0), (b1, cf + 0.002, 12.0), mat=name), box(tile, (b0 + 0.04, 0.018, 2.7), (b1 - 0.04, 0.044, 3.3), (150, 116, 78))]
    for a in (b0, b1 - 0.010):
        S += [box(tile, (a, 0.0, 0), (a + 0.010, cf, 8.8), mat=sheet), Solid(lambda p, a=a: sd_profile(p, a, a + 0.010, 0.0, cf, lambda c: rz(c) - 4.0, 3.9), mat=sheet, **part(tile))]
    return nocut(S + [Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, -0.008, cf + 0.012, rz, 0.6), mat=top, part=side(tile))])


def blue_arches(tile):
    """Teplice: dark blue posts, a row of shallow arches along the street, blue ribs and milky brown-green sheet, a slatted bench, a poster case at one end (street pictures U Vlastního krbu, Divadlo, Policie ČR; 2024 and 2026)"""
    return arched_shelter(tile, NAVY, b0=0.20, bays=3, w=0.225, sheet=(186, 188, 160), poster=True, bench=(158, 116, 74))


def barrels(tile):
    """Chomutov and Jirkov: a blue frame, three small barrels of milky white sheet, a poster case, a white bench (street pictures Kadaňská kaplička, Lipská I; July 2024)"""
    return arched_shelter(tile, SKY, b0=0.33, bays=3, w=0.145, sheet=(230, 234, 230), poster=True, bench=(226, 226, 220))


def grey_arches(tile):
    """Most, 1. náměstí: a dark grey frame under four shallow arches of milky sheet (street picture b1ea3adf, March 2026)"""
    return arched_shelter(tile, SLATE, b0=0.26, bays=4, w=0.140, sheet=(206, 212, 210), poster=False, bench=(128, 100, 74))


def decin(tile):
    """Děčín: a thin anthracite frame, glass back and short glass sides, a flat dark roof whose broad front edge carries the stop's name in white capitals (street view of Želenice and Masarykovo náměstí, April 2023)"""
    S = _shelter(tile, ANTHRACITE, lambda c: 9.8 + 0 * np.asarray(c), (92, 98, 106), 0.8, 0.60, (150, 154, 158))
    if not S:
        return S

    def name(ctx):
        t = (np.abs(ctx.z - 10.4) < 0.50) & (np.abs(ctx.a - 0.58) < 0.120) & (np.mod(ctx.a, 0.0165) < 0.0110)
        return np.where(t[:, None], np.array((246, 248, 250), float), np.array((44, 48, 56), float))
    return S + nocut([box(tile, (0.346, EDGE - 0.004, 9.2), (0.814, EDGE + 0.003, 11.6), mat=name)])


BOARDS = {(102, 68, 54): (52, 92, 76), (100, 68, 54): (52, 92, 76)}                                             # Rybniště: the high edge of dark green boards
KINDS = {"hut": (SHELTERS["masonry"][0], "verge"), "greenhut": (tinted(SHELTERS["masonry"][0], BOARDS), "verge"), "timber": (tinted(timber, {(146, 98, 58): (116, 102, 88), (158, 62, 48): (122, 126, 128)}), "verge"),
         "glass": (tinted(dark_glass, {DARK_GREEN: ZINC}), "paving"), "sheethut": (sheet_hut, "verge"), "shingle": (tinted(SHELTERS["nameplate"][0], {(206, 92, 66): (128, 124, 122), (34, 92, 62): (112, 84, 66), (236, 214, 84): (112, 84, 66)}), "paving"),
         "barrels": (lambda t: arched_shelter(t, VIOLET, b0=0.31, bays=4, w=0.120, sheet=(228, 230, 226), poster=False), "paving")}
grey_curved = tinted(red_curved, {(176, 86, 64): (84, 88, 94), (186, 120, 102): (150, 154, 156)})
TOWNS = {"usti": (_post("usti"), {"": None, "_glass": city_light, "_curved": grey_curved}), "teplice": (_post("teplice"), {"": None, "_arches": blue_arches}),
         "most": (_post("most"), {"": None, "_arches": grey_arches, "_curved": tinted(red_curved, {(176, 86, 64): ZINC, (186, 120, 102): (188, 192, 194)})}), "most_led": (_post("most_led"), {"": None, "_arches": grey_arches}),
         "chomutov": (_post("chomutov"), {"": None, "_barrels": barrels, "_green": tinted(barrels, {SKY: DARK_GREEN})}), "decin": (_post("decin"), {"": None, "_glass": decin})}
MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"ulk_r_{_g}{_e}"] = village(_post("duk"), None, _g, _x)
    for _n, (_f, _g) in KINDS.items():
        MODELS[f"ulk_r_{_n}{_e}"] = village(_post("duk"), _f, _g, _x)
    for _t, (_s, _l) in TOWNS.items():
        for _n, _f in _l.items():
            MODELS[f"ulk_r_{_t}{_n}{_e}"] = village(_s, _f, "paving", _x)

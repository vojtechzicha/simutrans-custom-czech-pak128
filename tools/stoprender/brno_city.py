"""The ordinary stops of Brno's trams, trolleybuses and buses (group StationsBrno): today's post (signs.brno), five kinds of shelter and the grounds they
stand on, put together from parts. 8-layout objects for one side: L the far one (north or west of the way), P the near one.

After the list of the timetable session of 2026-12-22 / 28 (stops_brno.md, kinds 1-6; order_art_brno.md), which rests on 246 stops seen on Mapy.com's
street view and the photos on its stop cards, looked at only; the pictures named per part.

Grounds of the trams: `track`, the raised platform beside the track's own ballast; `street`, the pavement at the kerb, for tracks laid in a road, where
the game's cars would drive over an island; `streetrail`, the same with the grey railing of the rebuilt islands behind the waiting people. The post stands
only on the tile with the platform's head. Every tram stop also comes with the black departure board on the post, as about half of the real ones have.
"""
from __future__ import annotations

import numpy as np

import bus
from bus import EDGE
from core import Solid, sd_box, sd_profile
from iredo_road import GLASS, box, inside, part, village
from metro import ends, noisy, side
from msk_tram import EDGE as TRAM_EDGE, _slab, railing, shifted
from pak_road import PAVE_Z, arched_shelter, litter, nocut
import signs

GREY, RED, STEEL = (170, 170, 168), (158, 66, 60), (150, 156, 160)
DARK, BLUE, SILVER = (52, 56, 62), (30, 92, 190), (178, 184, 188)


# ----------------------------------------------------------------- shelters, at a kerb (c = 0 the back)
def tilted(frame, sheet, beam, sign=(46, 50, 56)):
    """Kind 3, the present standard: a flat roof of ribbed sheets between cross beams, rising towards the track and reaching far forward; glass at the back and
    one side with white marks, a slatted bench, a poster case for the other end, the dark board with the name in white under the roof's edge (Kotlanova 2026,
    blue; Přístaviště 2024, silver; Krematorium 2026, ARENA BRNO 2025, dark)"""
    b0, b1, n = 0.29, 0.77, 3

    def model(tile):
        if not inside(tile, b0 - 0.02, b1 + 0.02):
            return []

        def rz(c):
            return 9.0 + 2.9 * np.clip((np.asarray(c) - 0.012) / (EDGE - 0.012), 0, 1.1)

        def roof(ctx):
            out = noisy(sheet, ctx, 4)
            out = np.where((np.mod(ctx.a, 0.016) < 0.005)[:, None], out - 16, out)
            u = np.mod(ctx.a - b0, (b1 - b0) / n)
            edge = (u < 0.007) | (u > (b1 - b0) / n - 0.007) | (ctx.a < b0 + 0.004) | (ctx.a > b1 - 0.004) | (ctx.c > EDGE - 0.010) | (ctx.c < 0.020)
            return np.where((edge | (ctx.n[:, 2] < 0.5))[:, None], np.array(beam, float), out)

        def name(ctx):
            txt = (np.abs(ctx.z - 9.6) < 0.36) & (np.abs(ctx.a - 0.53) < 0.085) & (np.mod(ctx.a, 0.013) < 0.009)
            return np.where(txt[:, None], np.array((246, 246, 246), float), np.array(sign, float))

        def ad(ctx):
            pic = (ctx.z > 2.2) & (ctx.z < 8.4) & (ctx.c > 0.034) & (ctx.c < 0.094) & (np.abs(ctx.n[:, 0]) > 0.6)
            out = np.where(pic[:, None], np.array((232, 234, 232), float), np.array(frame, float))
            return np.where((pic & (np.abs(ctx.z - 6.0) < 1.5))[:, None], np.array((214, 120, 52), float), out)
        S = [Solid(lambda p: sd_profile(p, b0 - 0.010, b1 + 0.010, 0.010, EDGE + 0.004, rz, 0.8), mat=roof, part=side(tile)),
             box(tile, (b0, 0.022, 1.4), (b1, 0.026, 8.8), GLASS, glass=0.58), box(tile, (b0 - 0.002, 0.026, 1.4), (b0 + 0.002, 0.092, 9.2), GLASS, glass=0.58),
             box(tile, (b0, 0.020, 5.4), (b1, 0.027, 5.9), (236, 240, 240)), box(tile, (b0, 0.020, 8.6), (b1, 0.029, 9.3), frame), box(tile, (b0, 0.020, 1.2), (b1, 0.028, 1.7), frame),
             box(tile, (b0 + 0.13, 0.108, 8.8), (b1 - 0.10, 0.114, 10.4), mat=name), box(tile, (b1 - 0.007, 0.026, 1.4), (b1 + 0.009, 0.100, 9.2), mat=ad),
             box(tile, (b0 + 0.05, 0.044, 2.6), (b1 - 0.08, 0.072, 3.2), (150, 104, 70))]
        for a in np.linspace(b0, b1, n + 1):
            S.append(box(tile, (a - 0.005, 0.018, PAVE_Z), (a + 0.005, 0.030, 9.2), frame))
        for a in (b0, b1):
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.016, EDGE, lambda c: rz(c) - 0.7, 1.0), frame, **part(tile)))
        S.append(box(tile, (b0 - 0.005, 0.090, PAVE_Z), (b0 + 0.005, 0.100, 10.4), frame))
        return nocut(S)
    return model


def arched(tile):
    """Kind 2, the older standard: dark blue-grey square posts, a small milky, yellowed barrel vault over every bay, a lit poster case as the end wall
    (Fügnerova, Bieblova, Voříškova, 2023)"""
    return arched_shelter(tile, (58, 68, 86), b0=0.29, bays=4, w=0.12, sheet=(222, 212, 184), poster=True, bench=(84, 74, 70))


def barrel(tile):
    """Kind 4: hoops of bright steel tube at the ends and between the bays, one long yellowed roof running along the platform, rounded over the front and
    curving down at the back; brownish glass, a poster case at one end (Filkukova 2023, Dunajská 2024-25, Červinkova 2025)"""
    b0, b1, n, cm = 0.29, 0.77, 3, 0.080
    if not inside(tile, b0 - 0.02, b1 + 0.02):
        return []

    def rz(c):
        c = np.asarray(c)
        back = 4.6 + 6.8 * np.sqrt(np.clip(1 - ((cm - c) / 0.066) ** 2, 0, 1))
        front = 8.4 + 3.0 * np.sqrt(np.clip(1 - ((c - cm) / 0.064) ** 2, 0, 1))
        return np.where(c < cm, back, front)

    def hoop(ctx):
        u = np.abs(np.mod(ctx.a - b0 + 0.08, (b1 - b0) / n) - 0.08)
        return (u < 0.008) | (ctx.a < b0 + 0.006) | (ctx.a > b1 - 0.006)

    def sheet(ctx):
        out = noisy((226, 214, 178), ctx, 5)
        out = np.where((ctx.c < 0.046)[:, None], out - 26, out)
        return np.where((hoop(ctx) | (ctx.c > 0.137))[:, None], np.array((206, 212, 216), float), out)

    def ad(ctx):
        pic = (ctx.z > 2.2) & (ctx.z < 8.0) & (ctx.c > 0.034) & (ctx.c < 0.100) & (np.abs(ctx.n[:, 0]) > 0.6)
        return np.where(pic[:, None], np.array((70, 120, 168), float), np.array(SILVER, float))
    S = [Solid(lambda p: sd_profile(p, b0 - 0.008, b1 + 0.008, 0.015, 0.143, rz, 1.1), mat=sheet, part=side(tile)),
         box(tile, (b0, 0.018, 1.4), (b1, 0.022, 5.2), (176, 162, 146), glass=0.45), box(tile, (b0 - 0.002, 0.024, 1.4), (b0 + 0.002, 0.120, 8.6), (186, 176, 162), glass=0.5),
         box(tile, (b1 - 0.006, 0.030, 1.4), (b1 + 0.008, 0.106, 8.8), mat=ad), box(tile, (b0 + 0.05, 0.044, 2.6), (b1 - 0.08, 0.072, 3.2), (142, 98, 66))]
    for a in np.linspace(b0, b1, n + 1):
        S.append(box(tile, (a - 0.005, 0.014, PAVE_Z), (a + 0.005, 0.024, 5.4), (206, 212, 216)))
    for a in (b0, b1):
        S += [box(tile, (a - 0.005, 0.132, PAVE_Z), (a + 0.005, 0.142, 8.8), (206, 212, 216)),
              Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.015, 0.142, lambda c: rz(c) + 0.2, 1.3), (206, 212, 216), **part(tile))]
    return nocut(S)


def slats(tile):
    """Kind 5, the Modřice line: a long flat roof of orange-red ribbed sheet tilted up to the track, blue-grey posts, no glass, the back of five orange-yellow
    slats; it runs on from tile to tile (Moravanská, Modřická cihelna, 2023)"""
    a0, a1 = ends(tile, 0.10)
    post = (98, 114, 134)

    def rz(c):
        return 10.2 + 1.9 * np.clip((np.asarray(c) - 0.010) / (EDGE - 0.010), 0, 1)

    def sheet(ctx):
        out = noisy((212, 88, 52), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.020) < 0.006)[:, None], out - 24, out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((170, 66, 42), float), out)
    S = [Solid(lambda p: sd_profile(p, a0, a1, 0.008, EDGE, rz, 0.8), mat=sheet, part=side(tile))]
    for z in np.linspace(2.2, 8.4, 5):
        S.append(box(tile, (a0 + 0.02, 0.020, z - 0.40), (a1 - 0.02, 0.026, z + 0.40), (240, 172, 60)))
    for a in np.arange(0.125, 1.0, 0.25):
        if a0 < a < a1:
            S += [box(tile, (a - 0.006, 0.012, PAVE_Z), (a + 0.006, 0.022, 10.2), post),
                  Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.014, EDGE - 0.004, lambda c: rz(c) - 0.7, 0.9), post, **part(tile))]
    if inside(tile, 0.30, 0.70):
        S.append(box(tile, (0.32, 0.040, 2.6), (0.68, 0.068, 3.2), (142, 98, 66)))
    return nocut(S)


def steel(tile):
    """The older shelter, only on roads: an open frame of grey steel tubes under a flat sheet, next to no glass (Čejkovická, Kamenný vrch)"""
    b0, b1, col, zt = 0.31, 0.75, (132, 138, 142), 9.8
    if not inside(tile, b0 - 0.02, b1 + 0.02):
        return []

    def sheet(ctx):
        out = noisy((176, 176, 172), ctx, 9)
        return np.where((np.mod(ctx.a, 0.024) < 0.007)[:, None], out - 20, out)
    S = [Solid(lambda p: sd_box(p, (b0 - 0.014, 0.008, zt), (b1 + 0.014, EDGE, zt + 0.8)), mat=sheet, part=side(tile)), box(tile, (b0 - 0.015, EDGE - 0.006, zt - 0.4), (b1 + 0.015, EDGE + 0.001, zt + 0.9), col)]
    for z in (3.6, 6.4):
        S.append(box(tile, (b0, 0.020, z - 0.25), (b1, 0.025, z + 0.25), col))
        S += [box(tile, (a - 0.002, 0.024, z - 0.25), (a + 0.002, 0.110, z + 0.25), col) for a in (b0, b1)]
    for a in np.linspace(b0, b1, 3):
        S.append(box(tile, (a - 0.005, 0.016, PAVE_Z), (a + 0.005, 0.028, zt), col))
    for a in (b0, b1):
        S.append(box(tile, (a - 0.005, 0.106, PAVE_Z), (a + 0.005, 0.116, zt), col))
    S.append(box(tile, (b0 + 0.05, 0.042, 2.6), (b1 - 0.05, 0.070, 3.2), (150, 100, 64)))
    return nocut(S)


SHELTERS = {"dark": tilted(DARK, (112, 118, 122), DARK), "blue": tilted(BLUE, (196, 206, 212), BLUE), "silver": tilted(SILVER, (216, 220, 222), (166, 172, 176)),
            "arched": arched, "barrel": barrel, "slats": slats, "steel": steel}


# ----------------------------------------------------------------- the trams' grounds
def cross_field(tile, c0, c1, z):
    """the red field across the pavement that leads a blind passenger to the first door, at the platform's head"""
    a0, a1 = ends(tile, 0.02)
    at_a1 = signs.ew(tile) == bool(tile.near)
    if not (tile.end_a1 if at_a1 else tile.end_a0):
        return []
    lo, hi = (a1 - 0.17, a1 - 0.12) if at_a1 else (a0 + 0.12, a0 + 0.17)
    return [Solid(lambda p: sd_box(p, (lo, c0, 0), (hi, c1, z + 0.12)), mat=lambda ctx: noisy(RED, ctx, 12), part=side(tile), snow=False)]


def _pavement(tile):
    return [_slab(tile, 0.0, bus.KERB, 1.0, GREY, True, RED, back=False)] + cross_field(tile, 0.012, bus.KERB - 0.02, 1.0)


GROUNDS = {  # the ground, the back of a shelter, the post's place across the track, its height
    "track": (lambda t: [_slab(t, 0.085, TRAM_EDGE, 1.2, GREY, True, RED)] + railing(t, 0.091, STEEL), 0.102, 0.290, 1.2),
    "streetrail": (lambda t: _pavement(t) + railing(t, 0.006, STEEL, bars=False), 0.014, 0.100, 1.0),
    "street": (_pavement, 0.0, 0.100, 1.0),
}


def tram_stop(ground, shelter=None, led=False):
    def model(tile):
        make, cb, cp, z = GROUNDS[ground]
        S = make(tile)
        if shelter is not None:
            S += shifted(SHELTERS[shelter](tile), cb) if cb else SHELTERS[shelter](tile)
        return S + signs.tram(tile, "brno_tram_led" if led else "brno_tram", cp, z)
    model.rooflights = {"lo": 0.30, "hi": 0.45, "zmin": 16.0}
    if ground != "track":
        model.road = True
    return model


# ----------------------------------------------------------------- the road stops
def post(tile):
    return signs.post(tile, "brno") + litter(tile, signs.head(tile, off=0.17), 0.075, (84, 116, 88), z=0.3)


def mast(tile):
    """the plate and the timetable case strapped to a light grey lamp mast (12 of the 52 road signs looked at)"""
    return signs.post(tile, "brno_mast")


def verge(tile):
    return signs.post(tile, "brno")


ROAD = {"sign": (post, None, "kerb"), "mast": (mast, None, "kerb"), "verge": (verge, None, "grass")}
ROAD.update({k: (post, SHELTERS[k], "kerb") for k in ("arched", "dark", "silver", "barrel", "blue", "steel")})
TRAM = {"track": (None, "dark", "arched", "barrel", "silver", "blue", "slats"), "streetrail": (None, "dark", "arched", "barrel", "blue", "slats"),
        "street": (None, "dark", "arched", "barrel", "blue")}

MODELS = {}
for _g, _l in TRAM.items():
    for _s in _l:
        for _led in (False, True):
            MODELS[f"brno_t_{_g}_{_s or 'post'}" + ("_led" if _led else "")] = tram_stop(_g, _s, _led)
for _k, (_p, _s, _g) in ROAD.items():
    for _x in (False, True):
        MODELS[f"brno_r_{_k}" + ("_bs" if _x else "")] = village(_p, _s, _g, _x)

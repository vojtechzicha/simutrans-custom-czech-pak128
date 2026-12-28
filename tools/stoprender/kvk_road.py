"""The ordinary road stops of the Karlovarský kraj (VZ-StationsKVK-road), after the list of the Karlovarský timetable session (stops_regular.md of 28 December 2026: 54 village stops and 22 stops of Karlovy Vary seen on street view, looked at
only) and photographs on Wikimedia Commons: the round IDOK sign alone and with the village shelters, and the two posts of Karlovy Vary with the shelter of three small arches. Drawn new are the log cabin with its raised roof, the plastered box
that opens to the road like a mouth and the yellow shelter with three waves; the other shelters are those of the IREDO, Plzeň and Moravskoslezský sets in the colours seen here."""
from __future__ import annotations

import numpy as np

import signs
from bus import EDGE
from core import Solid, TW, ZW, sd_box, sd_profile
from iredo_road import SHELTERS, box, inside, part, patch, village
from metro import noisy, side
from msk_road import tinted, white_hut
from pak_road import arched_shelter, litter, nocut
from plk_road import DARK_GREEN, TURQUOISE, curved, dark_glass


def idok(tile):
    return signs.post(tile, "idok")


def dpkv(tile):
    return signs.post(tile, "dpkv")


def dpkv_led(tile):
    S = signs.post(tile, "dpkv_led")
    return S + litter(tile, signs.head(tile, off=0.19), 0.075, (70, 76, 82), z=0.3) if S else []


def cabin(tile):
    """The commonest shelter of the villages: a cabin of lying boards, red-brown, open in front with a bench along the back, one flat roof that rises to the road and reaches far out over the front, the stop's name on a white board under it
    (photos Tůně (Pomezí nad Ohří), autobusová zastávka 2020; Andělská Hora (KV), zastávka horní obec)"""
    b0, b1, cf = 0.36, 0.78, 0.094
    if not inside(tile, b0 - 0.03, b1 + 0.03):
        return []

    def rz(c):
        return 8.6 + 4.4 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def planks(ctx):
        out = noisy((164, 88, 48), ctx, 9)
        return np.where((np.mod(ctx.z, 1.15) < 0.32)[:, None], out - 30, out)

    def roof(ctx):
        out = noisy((116, 84, 66), ctx, 8)
        out = np.where((np.mod(ctx.a, 0.030) < 0.006)[:, None], out - 14, out)
        return np.where((ctx.n[:, 2] < 0.45)[:, None], np.array((122, 72, 42), float), out)

    def name(ctx):
        t = (np.abs(ctx.z - 9.9) < 0.36) & (np.abs(ctx.a - 0.57) < 0.105) & (np.mod(ctx.a, 0.014) < 0.009)
        return np.where(t[:, None], np.array((36, 66, 168), float), np.array((240, 242, 244), float))
    wall = lambda a0, a1, c0, c1: Solid(lambda p: sd_profile(p, a0, a1, c0, c1, lambda c: rz(c) - 4.4, 4.0), mat=planks, **part(tile))          # noqa: E731  up to the slope of the roof
    S = [patch(tile, b0 - 0.03, b1 + 0.03, (176, 172, 166))]
    S += [box(tile, (b0, 0.0, 0), (b1, 0.012, 9.0), mat=planks)]
    for a in (b0, b1 - 0.014):
        S += [box(tile, (a, 0.0, 0), (a + 0.014, cf, 8.8), mat=planks), wall(a, a + 0.014, 0.0, cf)]
    S += [box(tile, (b0 + 0.014, cf - 0.010, 0), (b0 + 0.085, cf, 9.4), mat=planks), box(tile, (b1 - 0.085, cf - 0.010, 0), (b1 - 0.014, cf, 9.4), mat=planks), box(tile, (b0 + 0.06, 0.020, 2.8), (b1 - 0.06, 0.044, 3.4), (150, 96, 56)),
          Solid(lambda p: sd_profile(p, b0 - 0.028, b1 + 0.028, -0.012, EDGE + 0.004, rz, 0.9), mat=roof, part=side(tile)), box(tile, (b0 + 0.090, cf, 9.0), (b1 - 0.090, cf + 0.006, 10.8), mat=name)]
    return nocut(S)


def mouth(tile):
    """The box that is typical here: three plastered walls and a thick flat roof as one body, the side walls narrow at the ground and wide at the top, so that the whole opens to the road like a mouth (street view of Okrouhlá, 2021; photo Dolní
    Lipina (Lipová), autobusová zastávka 2020, the pink one)"""
    b0, b1 = 0.37, 0.77
    if not inside(tile, b0, b1):
        return []

    def plaster(ctx):
        out = noisy((238, 236, 228), ctx, 7)
        return np.where((ctx.z < 1.2)[:, None], out - 36, out)
    lean = lambda c: 0 * np.asarray(c) + 11.4 * (np.asarray(c) - 0.058) / 0.062                       # the front edge of a side wall: from c 0.058 at the ground to 0.120 at the top
    S = [patch(tile, b0 - 0.02, b1 + 0.02, (176, 172, 166)), box(tile, (b0, 0.0, 0), (b1, 0.014, 11.2), mat=plaster), box(tile, (b0, 0.0, 10.4), (b1, 0.126, 11.9), mat=plaster), box(tile, (b0 + 0.02, 0.018, 2.7), (b1 - 0.02, 0.042, 3.3), (134, 88, 58))]
    for a in (b0, b1 - 0.018):
        S.append(Solid(lambda p, a=a: np.maximum(sd_box(p, (a, 0.0, 0), (a + 0.018, 0.124, 11.6)), (lean(p[1] / TW) - p[2] / ZW) * ZW * 0.28), mat=plaster, **part(tile)))
    return nocut(S)


YELLOW, GREY, ANTHRACITE, BOTTLE = (240, 196, 44), (178, 184, 188), (62, 66, 72), (44, 88, 66)


def waves(tile):
    """Round Cheb: a bright yellow frame, glass sides over yellow panels, a roof of three small waves (photo Dolní Dvory (Cheb), autobusová zastávka 2020)"""
    S = arched_shelter(tile, YELLOW, b0=0.34, bays=3, w=0.145, sheet=(236, 224, 176), poster=False, bench=(150, 106, 70))
    return S + nocut([box(tile, (0.34, 0.018, 0.4), (0.775, 0.026, 3.4), YELLOW)] + [box(tile, (a - 0.003, 0.026, 0.4), (a + 0.003, 0.082, 3.4), YELLOW) for a in (0.343, 0.772)]) if S else []


def arches(tile):
    """Karlovy Vary: a dark green frame, the roof a row of three small barrel vaults, a clear glass back, a poster case at one end (photo Bus stop Slavie (Lidická, Karlovy Vary) 1, March 2026)"""
    return arched_shelter(tile, DARK_GREEN, b0=0.32, bays=3, w=0.150, sheet=(206, 208, 196), poster=True, bench=(84, 66, 54))


KINDS = {"timber": (cabin, "verge"), "darktimber": (tinted(cabin, {(164, 88, 48): (92, 62, 50), (122, 72, 42): (74, 50, 40)}), "verge"), "mouth": (mouth, "verge"), "mouthpink": (tinted(mouth, {(238, 236, 228): (222, 168, 164)}), "verge"),
         "mouthred": (tinted(mouth, {(238, 236, 228): (152, 58, 52)}), "verge"), "hut": (white_hut, "verge"), "nameplate": SHELTERS["nameplate"], "glass": (tinted(dark_glass, {DARK_GREEN: GREY}), "paving"), "greenglass": (dark_glass, "paving"),
         "darkglass": (tinted(dark_glass, {DARK_GREEN: ANTHRACITE}), "paving"), "curved": (tinted(curved, {TURQUOISE: BOTTLE}), "paving"), "yellow": (waves, "paving")}
MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"kvk_r_{_g}{_e}"] = village(idok, None, _g, _x)
    for _n, (_f, _g) in KINDS.items():
        MODELS[f"kvk_r_{_n}{_e}"] = village(idok, _f, _g, _x)
    for _k, _s in (("city", dpkv), ("led", dpkv_led)):
        MODELS[f"kvk_r_{_k}{_e}"] = village(_s, None, "paving", _x)
        MODELS[f"kvk_r_{_k}_arches{_e}"] = village(_s, arches, "paving", _x)

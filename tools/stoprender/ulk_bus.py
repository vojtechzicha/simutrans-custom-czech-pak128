"""Bus stations of the Ústecký kraj (group StationsULK): Chomutov, Litoměřice, Žatec, Louny and Lovosice, after the list of the Ústecký timetable session (stations_road.md nos. 12-14, 20, 21; 28 December 2026) and the photographs on Wikimedia
Commons named per model. Litvínov's stands are in ulk_tram.py. `side: BS` in the yaml puts a stand on both kerbs."""
from __future__ import annotations

import numpy as np

import bus
import signs
from bus import EDGE, every, setts
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_cyl_z, sd_profile
from hkk import bar
from metro import ends, noisy, side
from pak_road import nocut
from zlk_st import clear


def chomutov(tile):
    """Chomutov: a long half-barrel, dark green steel posts at the lane and curved ribs, honey-brown clear sheet that comes down at the back to a low wall of beige split blocks, dark red railings, grey paving with a brick-red strip (photo Chomutov,
    autobusové nádraží, 2014)"""
    green, a0, a1, sp = (42, 104, 84), *ends(tile, 0.02), side(tile)
    zc, r = 3.0, 11.6

    def rz(c):
        t = np.clip((0.118 - np.asarray(c)) / 0.118, -0.2, 1)
        return zc + r * np.sqrt(np.clip(1 - np.maximum(t, 0) ** 2.4, 0, 1)) + 0.4

    def sheet(ctx):
        out = noisy((186, 160, 112), ctx, 5)
        return np.where((np.mod(ctx.a + 1 / 24, 1 / 12) < 0.010)[:, None], np.array(green, float), out)

    def wall(ctx):
        out = noisy((198, 184, 158), ctx, 12)
        return np.where(((np.mod(ctx.a, 0.040) < 0.005) | (np.mod(ctx.z, 1.2) < 0.25))[:, None], out - 22, out)
    S = [bus.platform(tile, (170, 164, 158), (176, 84, 72), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.002, EDGE + 0.010, rz, 0.7), mat=sheet, part=sp, glass=0.12), bar(tile, (a0, 0.0, bus.PLAT_Z), (a1, 0.014, 3.4 if tile.near else 6.4), (198, 184, 158), mat=wall),
         bar(tile, (a0, EDGE + 0.004, 14.0), (a1, EDGE + 0.012, 15.2), green)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, EDGE - 0.022, 0.0085, bus.PLAT_Z, 14.6), green, part=sp, snow=False))
    return S + bus.furniture(tile, bench=(150, 108, 74))


def louny(tile):
    """Louny: short islands, each under its own wide V-shaped roof with a dark underside on two square concrete pillars, its edge deep blue, white tube railings, blue benches (photo Louny, autobusové nádraží, 2014)"""
    return _wing(tile, (36, 72, 156))


def louny_red(tile):
    """Louny, the first islands: the same with a dark wine-red edge (the same photograph)"""
    return _wing(tile, (122, 40, 46))


def _wing(tile, edge):
    a0, a1, sp = *ends(tile, 0.03), side(tile)

    def rz(c):
        return 12.6 + 3.6 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def sheet(ctx):
        out = noisy((104, 108, 116), ctx, 6)
        out = np.where((np.mod(ctx.a, 0.125) < 0.006)[:, None], out - 16, out)
        rim = (ctx.a < a0 + 0.016) & tile.end_a0 | (ctx.a > a1 - 0.016) & tile.end_a1 | (ctx.c > EDGE - 0.012)
        return np.where((rim | (ctx.n[:, 2] < 0.35))[:, None], np.array(edge, float), out)

    def conc(ctx):
        out = noisy((172, 170, 162), ctx, 8)
        return np.where((ctx.z < 4.0)[:, None], out - 26, out)
    S = [bus.platform(tile, (162, 160, 154), joints=0.045), Solid(lambda p: sd_profile(p, a0, a1, -0.004, EDGE + 0.006, rz, 0.9), mat=sheet, part=sp), bar(tile, (a0, EDGE, 15.8), (a1, EDGE + 0.008, 17.4), edge)]
    S += [bar(tile, (a - 0.020, 0.028, bus.PLAT_Z), (a + 0.020, 0.066, 13.6), (172, 170, 162), mat=conc) for a in every(tile, 1 / 2, 1 / 4)]
    for z in (3.4, 5.2):
        S.append(bar(tile, (a0 + 0.02, 0.004, z - 0.22), (a1 - 0.02, 0.009, z + 0.22), (232, 234, 232)))
    return S + bus.furniture(tile, bench=(44, 96, 178))


def lovosice(tile):
    """Lovosice (2018): a narrow island with rounded ends, grey paving in a brick-red border, a slim frame of dark grey steel with a flat glass roof and glass sides, dark railings (photo Lovosice, bus, 2018)"""
    dark, a0, a1, sp = (64, 68, 74), *ends(tile, 0.04), side(tile)

    def pane(ctx):
        rim = (np.mod(ctx.a, 0.125) < 0.010) | (ctx.c < 0.010) | (ctx.c > 0.112) | (np.abs(ctx.n[:, 2]) < 0.4)
        return np.where(rim[:, None], np.array(dark, float), np.array((178, 200, 204), float))
    S = [bus.platform(tile, (176, 172, 166), (178, 86, 72), joints=0.03), Solid(lambda p: sd_box(p, (a0, 0.0, 12.4), (a1, 0.122, 13.2)), mat=pane, part=sp, glass=0.25), bar(tile, (a0, 0.006, bus.PLAT_Z + 0.8), (a1, 0.010, 11.0), (196, 212, 214), glass=0.62)]
    for a in every(tile, 1 / 4, 1 / 8):
        S += [bar(tile, (a - 0.0045, c - 0.0045, bus.PLAT_Z), (a + 0.0045, c + 0.0045, 12.6), dark) for c in (0.008, 0.112)]
    S.append(bar(tile, (a0, 0.004, 10.8), (a1, 0.012, 11.4), dark))
    return S + bus.furniture(tile, bench=(120, 96, 78))


def litomerice(box):
    def model(tile):
        """Litoměřice (2015): one great glass roof between white slanting beams that rises from the platform over the buses, under it lemon-yellow boxes with a white head field and an i, a departure board and a window, yellow benches, paving in
        pinkish red and grey (photos Autobusové nádraží LT, 2021; 20160617 Litoměřice bus)"""
        white, yellow, a0, a1, sp = (232, 234, 230), (236, 230, 40), *ends(tile, 0.02), side(tile)

        def rz(c):
            return 11.8 + 5.0 * np.clip(np.asarray(c) / EDGE, 0, 1)

        def pane(ctx):
            fin = (np.mod(ctx.a, 1 / 10) < 0.018) | (ctx.c > EDGE - 0.012) | (ctx.c < 0.010)
            return np.where((fin | (np.abs(ctx.n[:, 2]) < 0.3))[:, None], np.array(white, float), noisy((168, 204, 200), ctx, 4))
        S = [bus.platform(tile, (186, 176, 168), (186, 104, 92), joints=0.034), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.004, rz, 1.0), mat=pane, part=sp, glass=0.10), bar(tile, (a0, EDGE - 0.004, 16.6), (a1, EDGE + 0.006, 18.2), white, snow=True)]
        B = []
        for a in every(tile, 1 / 2, 1 / 4):
            B += [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.040, bus.PLAT_Z), (a + s * 0.090, 0.085, 14.6), 1.05), white, sp, snow=False) for s in (-1, 1)]
        if box:
            def front(ctx):
                out = np.tile(np.array(yellow, float), (ctx.z.size, 1))
                s = ctx.a - 0.5
                out = np.where(((np.abs(ctx.z - 9.6) < 1.1) & (s < -0.020))[:, None], np.array((244, 244, 240), float), out)
                out = np.where(((np.abs(ctx.z - 9.6) < 0.8) & (np.abs(s + 0.036) < 0.004))[:, None], np.array((30, 32, 36), float), out)
                led = (np.abs(ctx.z - 7.4) < 0.95) & (np.abs(s) < 0.044)
                out = np.where(led[:, None], np.array((34, 36, 40), float), out)
                out = np.where((led & (np.mod(ctx.z, 0.8) < 0.4) & (np.mod(ctx.a, 0.016) < 0.010))[:, None], np.array((232, 136, 40), float), out)
                return np.where(((ctx.z < 5.4) & (ctx.z > 2.6) & (np.abs(s) < 0.032))[:, None], np.array((96, 110, 118), float), out)
            B.append(bar(tile, (0.44, 0.026, bus.PLAT_Z), (0.56, 0.082, 10.8), yellow, mat=front))
        S += nocut(B)
        return S + [bar(tile, (x - 0.07, 0.060, 2.6), (x + 0.07, 0.090, 3.2), yellow) for x in (0.25, 0.75)]
    return model


def zatec(tile):
    """Žatec (2015): an anthracite shelter on the pavement, a grey pane roof that slopes down to the back, frameless glass, black benches, the black board with its head field and red timetable fields; a bay of grey setts behind a light stone
    kerb (photos Žatec autobusové nádraží; Žatec, autobusové nádraží (1), August 2026)"""
    dark = (54, 58, 66)

    def rz(c):
        return 9.6 + 2.4 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def pane(ctx):
        rim = (np.mod(ctx.a - 0.16, 0.68 / 5) < 0.010) | (ctx.c < 0.012) | (ctx.c > EDGE - 0.010) | (np.abs(ctx.n[:, 2]) < 0.4)
        return np.where(rim[:, None], np.array(dark, float), np.array((134, 146, 156), float))

    def board(ctx):
        out = np.tile(np.array((38, 40, 46), float), (ctx.z.size, 1))
        red = (ctx.z > 3.4) & (ctx.z < 8.4) & (ctx.c > 0.030) & (ctx.c < 0.092)
        out = np.where(red[:, None], np.array((168, 38, 50), float), out)
        out = np.where((red & (np.abs(ctx.z - 5.6) < 1.5) & (np.abs(np.mod(ctx.c - 0.030, 0.031) - 0.0155) < 0.011))[:, None], np.array((236, 236, 232), float), out)
        return np.where(((np.abs(ctx.z - 9.8) < 0.45) & (np.abs(ctx.c - 0.061) < 0.026) & (np.mod(ctx.c, 0.011) < 0.007))[:, None], np.array((240, 240, 240), float), out)
    b0, b1 = 0.16, 0.84
    S = [bus.platform(tile, (150, 146, 142), (206, 200, 188), joints=0.022), setts(tile), Solid(lambda p: sd_profile(p, b0, b1, 0.008, EDGE, rz, 0.7), mat=pane, part=side(tile), glass=0.10), bar(tile, (b0, 0.012, bus.PLAT_Z + 0.6), (b1, 0.016, 9.4), (196, 212, 214), glass=0.62)]
    for a in np.linspace(b0, b1, 5):
        S.append(bar(tile, (a - 0.0045, 0.010, bus.PLAT_Z), (a + 0.0045, 0.019, 10.0), dark))
    S += [bar(tile, (b0 + 0.06, 0.030, 2.6), (b1 - 0.06, 0.056, 3.2), (44, 46, 52))]
    S += [bar(tile, (0.935, 0.024, bus.PLAT_Z), (0.947, 0.098, 10.8), dark, mat=board)]
    return nocut(S)


MODELS = {"ulk_chomutov": signs.signed(clear(chomutov, (196, 172, 128)), "duk"), "ulk_louny": signs.signed(clear(louny, (120, 124, 132)), "duk"), "ulk_louny_red": signs.signed(clear(louny_red, (120, 124, 132)), "duk"), "ulk_lovosice": signs.signed(clear(lovosice, (190, 210, 212)), "duk"),
          "ulk_litomerice": signs.signed(clear(litomerice(False), (180, 212, 208)), "duk"), "ulk_litomerice_box": signs.signed(clear(litomerice(True), (180, 212, 208)), "duk"), "ulk_zatec": signs.signed(zatec, "duk")}
zatec.road = MODELS["ulk_zatec"].road = True

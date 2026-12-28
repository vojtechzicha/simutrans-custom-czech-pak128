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
from pak_road import nocut, road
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


# ------------------------------------------------------------- Roudnice, Děčín, Kadaň, Varnsdorf (nos. 15, 16, 17, 22)
def roudnice(shelter):
    def model(tile):
        """Roudnice nad Labem, Karlovo náměstí: stands along the kerbs of the old square, grey setts, a light stone kerb, a bench and a white bin beside the slim pillar; on the house side small shelters of grey steel with a flat glass roof (Panoramax, July 2024, 50.42415, 14.26052)"""
        from bus import KERB, setts
        from core import sd_box
        a0, a1, sp, G = *ends(tile, 0.02), side(tile), (150, 156, 160)

        def stones(ctx):
            out = noisy((150, 146, 140), ctx, 20)
            j = (np.mod(ctx.a + (np.floor(ctx.c / 0.016) % 2) * 0.008, 0.016) < 0.003) | (np.mod(ctx.c, 0.016) < 0.003)
            out = np.where(j[:, None], out - 26, out)
            return np.where((ctx.c > KERB - 0.012)[:, None], noisy((206, 202, 192), ctx, 6), out)
        S = [Solid(lambda p: sd_box(p, (a0, -0.004, -1), (a1, KERB, 1.0)), mat=stones, part=sp), setts(tile, KERB, 0.5, (124, 122, 118))]
        P = [bar(tile, (0.60, 0.050, 0.9), (0.66, 0.080, 4.4), (238, 238, 234)), bar(tile, (0.60, 0.050, 4.4), (0.66, 0.080, 4.9), (150, 154, 158))] if a0 < 0.6 and a1 > 0.66 else []
        if shelter and a0 <= 0.24 and a1 >= 0.54:
            P += [bar(tile, (0.22, 0.004, 10.0), (0.54, 0.112, 10.7), (204, 214, 216), glass=0.2), bar(tile, (0.22, 0.108, 9.7), (0.54, 0.114, 10.8), G), bar(tile, (0.24, 0.010, 1.6), (0.52, 0.014, 10.0), (190, 208, 212), glass=0.6)]
            P += [bar(tile, (a - 0.005, c - 0.005, 0.9), (a + 0.005, c + 0.005, 10.2), G) for a in (0.24, 0.38, 0.52) for c in (0.012, 0.104)] + [bar(tile, (0.27, 0.032, 2.6), (0.49, 0.058, 3.2), (140, 98, 68))]
        elif a0 <= 0.26 and a1 >= 0.46:
            P += [bar(tile, (0.27, 0.050, 2.6), (0.45, 0.078, 3.2), (140, 98, 68)), bar(tile, (0.27, 0.050, 3.6), (0.45, 0.055, 5.4), (140, 98, 68))] + [bar(tile, (a, 0.050, 0.9), (a + 0.008, 0.078, 2.6), (90, 92, 94)) for a in (0.28, 0.43)]
        return S + nocut(P) + signs.stand(tile, "roudnice", c=0.110, z=1.0)
    return model


def decin(tile):
    """Děčín, the bus station in Uhelná: over a long straight island a row of single-pitch roofs on slim grey posts at the back, red steel beams and ribs under milky yellowish sheets, rising towards the kerb, a glass back wall, slatted red bins (photos Děčín, autobusové nádraží; Děčín, autobusové nádraží, stání 4, 2011)"""
    a0, a1, sp, R, G = *ends(tile, 0.02), side(tile), (196, 50, 46), (150, 156, 160)

    def rz(c):
        return 11.2 + 3.4 * np.clip(np.asarray(c) / EDGE, 0, 1)
    S = [bus.platform(tile, (158, 112, 96), (188, 184, 176), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, -0.004, EDGE + 0.008, rz, 0.7), mat=lambda ctx: np.where(((np.mod(ctx.a, 1 / 8) < 0.012) | (ctx.c > EDGE - 0.002) | (ctx.c < 0.006) | (ctx.n[:, 2] < 0.3))[:, None], np.array(R, float), noisy((228, 222, 186), ctx, 5)), part=sp)]
    P = [bar(tile, (a - 0.006, 0.006, bus.PLAT_Z), (a + 0.006, 0.018, 11.4), G) for a in every(tile, 1 / 4, 1 / 8)] + [Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.010, EDGE, lambda c: rz(c) - 1.3, 1.2), R, sp, snow=False) for a in every(tile, 1 / 4, 1 / 8)]
    P += [bar(tile, (a0, 0.010, bus.PLAT_Z + 0.8), (a1, 0.014, 10.6), (190, 208, 210), glass=0.6)] + [bar(tile, (a - 0.09, 0.030, bus.PLAT_Z + 1.8), (a + 0.09, 0.056, bus.PLAT_Z + 2.4), (150, 106, 72)) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P)


def kadan(tile):
    """Kadaň, the bus station beside the railway station: a long roof of ribbed sheet, red-brown on top and dark below, on one row of thick round posts in emerald green, green tube railings along the back, a floor of old square slabs, orange bins (photos Kadaň, autobusové nádraží (3) and (4), 2016)"""
    a0, a1, sp, E = *ends(tile, 0.02), side(tile), (30, 134, 98)

    def rz(c):
        c = np.asarray(c)
        return 12.8 + 2.6 * np.clip(1 - np.abs(c - 0.060) / 0.095, 0, 1)

    def sheet(ctx):
        out = noisy((148, 66, 60), ctx, 7)
        out = np.where((np.mod(ctx.a, 0.024) < 0.008)[:, None], out - 18, out)
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((70, 60, 58), float), out)
    S = [bus.platform(tile, (160, 154, 146), None, joints=0.045), Solid(lambda p: sd_profile(p, a0, a1, -0.014, EDGE + 0.010, rz, 0.9), mat=sheet, part=sp)]
    P = [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.060, 0.0140, bus.PLAT_Z, 14.0), E, sp, snow=False) for a in every(tile, 1 / 2, 1 / 4)]
    P += [bar(tile, (a0, 0.003, z - 0.25), (a1, 0.008, z + 0.25), E) for z in (3.8, 5.8)] + [bar(tile, (a - 0.004, 0.002, bus.PLAT_Z), (a + 0.004, 0.009, 6.1), E) for a in every(tile, 1 / 6, 1 / 12)]
    return S + nocut(P + [bar(tile, (a - 0.016, 0.044, bus.PLAT_Z), (a + 0.016, 0.076, bus.PLAT_Z + 2.8), (232, 128, 44)) for a in every(tile, 1, 0.42)])


def varnsdorf(tile):
    """Varnsdorf, the new bus station: a pergola of dark grey steel, one row of posts, a long light flat roof of milky sheet on many thin cross ribs, open on all sides, brown benches, everything paved in grey setts (photo Varnsdorf autobus nádraží, July 2023)"""
    from bus import KERB, setts
    from core import sd_box
    a0, a1, sp, D = *ends(tile, 0.02), side(tile), (62, 66, 72)
    S = [bus.platform(tile, (146, 142, 136), None, joints=0.018), setts(tile, KERB, 0.5, (126, 122, 116)), Solid(lambda p: sd_box(p, (a0, -0.002, 13.0), (a1, EDGE + 0.004, 13.6)), mat=lambda ctx: np.where(((np.mod(ctx.a, 1 / 20) < 0.012) | (ctx.n[:, 2] < 0.4))[:, None], np.array(D, float), noisy((216, 222, 222), ctx, 4)), part=sp, glass=0.15)]
    P = [bar(tile, (a - 0.008, 0.050, bus.PLAT_Z), (a + 0.008, 0.066, 13.0), D) for a in every(tile, 1 / 3, 1 / 6)] + [bar(tile, (a0, 0.052, 12.2), (a1, 0.064, 13.0), D)] + [bar(tile, (a - 0.10, 0.074, bus.PLAT_Z + 1.8), (a + 0.10, 0.100, bus.PLAT_Z + 2.4), (150, 100, 66)) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P)


MODELS.update({"ulk_roudnice": road(roudnice(False), lights=False), "ulk_roudnice_shelter": road(roudnice(True), lights=False), "ulk_decin_bus": signs.signed(clear(decin, (226, 220, 190)), "decin_stand"), "ulk_kadan": signs.signed(clear(kadan, (160, 96, 90)), "duk"), "ulk_varnsdorf_bus": signs.signed(clear(varnsdorf, (216, 222, 222)), "duk")})
for _k, _z in (("ulk_decin_bus", 11.0), ("ulk_kadan", 12.0), ("ulk_varnsdorf_bus", 12.0)):
    MODELS[_k].rooflights = {**MODELS[_k].rooflights, "zmin": _z, "lo": 0.22}

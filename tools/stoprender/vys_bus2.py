"""The smaller bus stations and terminals of the Kraj Vysočina (group StationsVYS): Velké Meziříčí, Želetava, Telč, Jemnice, Ledeč nad Sázavou, Luka nad Jihlavou, Račice. After the list of the Vysočina timetable session (registers/VYS/2026-12-22/stations.md, orders 38-40, 47, 49-51) and the photographs on
Wikimedia Commons named per model. -L the far kerb, -P the near one, -BS both."""
from __future__ import annotations

import numpy as np

import bus
import signs
from bus import EDGE
from core import Solid, footprint, sd_profile
from iredo_road import SHELTERS, box, inside, village
from metro import ends, noisy, side
from msk_road import tinted
from pak_road import PAVE_Z, nocut
from vys_bus import PZ, bar
from zlk_st import clear

STEEL = (150, 156, 160)


def _sign(name, **kw):
    return lambda tile: signs.post(tile, name, **kw)


def pink_curved(tile):
    """Velké Meziříčí: the glass shelters in grey steel under a pinkish translucent roof that stand in a row along both kerbs (photo Bus station in Velké Meziříčí, Žďár nad Sázavou District, May 2014)"""
    return tinted(SHELTERS["curved"][0], {(214, 218, 216): (216, 178, 170), (186, 120, 102): STEEL, (176, 86, 64): STEEL}, reach=24)(tile)


def red_edge(tile):
    """Ledeč nad Sázavou, Husovo náměstí: the small glass shelter in grey steel with a red roof edge (photo Ledeč nad Sázavou, autobusové nádraží, September 2019)"""
    b0, b1, zt, RED = 0.34, 0.80, 9.8, (190, 48, 46)
    if not inside(tile, b0, b1):
        return []
    S = [Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, 0.010, EDGE, lambda c: zt + 1.0 * np.clip(np.asarray(c) / EDGE, 0, 1), 0.7), mat=lambda ctx: np.where((np.mod(ctx.a - b0, (b1 - b0) / 4) < 0.006)[:, None], np.array(STEEL, float), noisy((196, 208, 212), ctx, 4)), part=side(tile), glass=0.25),
         box(tile, (b0 - 0.014, EDGE - 0.007, zt + 0.1), (b1 + 0.014, EDGE + 0.002, zt + 1.5), RED), box(tile, (b0, 0.022, 1.4), (b1, 0.026, zt), (190, 208, 212), glass=0.58)]
    for a in (b0, b1):
        S += [box(tile, (a - 0.008, 0.010, zt - 0.1), (a + 0.008, EDGE, zt + 1.1), RED), box(tile, (a - 0.002, 0.026, 1.4), (a + 0.002, 0.108, zt), (190, 208, 212), glass=0.58), box(tile, (a - 0.005, 0.104, PAVE_Z), (a + 0.005, 0.114, zt + 0.4), STEEL)]
    S += [box(tile, (a - 0.005, 0.018, PAVE_Z), (a + 0.005, 0.030, zt + 0.2), STEEL) for a in np.linspace(b0, b1, 4)] + [box(tile, (b0 + 0.06, 0.042, 2.6), (b1 - 0.10, 0.072, 3.2), (150, 104, 66))]
    return nocut(S)


def zeletava(tile):
    """Želetava, the terminal in use since February 2024: a low shelter of raw concrete under a flat slab that reaches out to the road, a long bench in it (street view, looked at only)"""
    b0, b1, zt, C = 0.22, 0.82, 9.6, (186, 182, 174)
    if not inside(tile, b0, b1):
        return []

    def raw(ctx):
        out = noisy(C, ctx, 9)
        u = np.where(np.abs(ctx.n[:, 0]) > 0.7, ctx.c, ctx.a)
        return np.where(((np.mod(u, 0.100) < 0.004) | (np.abs(np.mod(ctx.z, 4.6) - 0.1) < 0.18))[:, None], out - 24, out)
    S = [box(tile, (b0 - 0.014, -0.004, zt), (b1 + 0.014, EDGE + 0.002, zt + 1.3), mat=raw), box(tile, (b0, 0.0, 0.5), (b1, 0.016, 3.0 if tile.near else zt), mat=raw)]
    S += [box(tile, (a - 0.010, 0.0, 0.5), (a + 0.010, 0.110, zt), mat=raw) for a in ((b0 + 0.008, b1 - 0.008) if not tile.near else (b0 + 0.008,))] + ([box(tile, (b1 - 0.018, 0.060, 0.5), (b1 + 0.002, 0.110, zt), mat=raw)] if tile.near else [])
    return nocut(S + [box(tile, (b0 + 0.05, 0.030, 2.3), (b1 - 0.06, 0.062, 3.0), (168, 116, 74))])


def telc(tile):
    """Telč, Hradecká škola, 2014: a long thin white roof, a little sloping, on broad wall slabs clad in upright white boards, a dark back wall with a round clock, long dark benches (photo Telč, zastávka (002), July 2015)"""
    a0, a1 = ends(tile, 0.03)
    W, D = (232, 230, 224), (52, 58, 56)

    def rz(c):
        return 10.6 - 0.9 * np.clip(1 - np.asarray(c) / EDGE, 0, 1)

    def boards(ctx):
        u = np.where(np.abs(ctx.n[:, 0]) > 0.7, ctx.c, ctx.a)
        return np.where((np.mod(u, 0.016) < 0.004)[:, None], noisy(W, ctx, 5) - 26, noisy(W, ctx, 5))

    def back(ctx):
        out = noisy(D, ctx, 5)
        w = np.hypot((ctx.a - 0.40) * 64, (ctx.z - 7.0) * 1.0)
        out = np.where((w < 1.7)[:, None], np.array((240, 240, 236), float), out)
        out = np.where(((w < 1.0) & ((np.abs(ctx.a - 0.40) < 0.005) & (ctx.z > 7.0) | (np.abs(ctx.z - 7.0) < 0.3) & (ctx.a > 0.40)))[:, None], np.array((30, 30, 32), float), out)
        return np.where(((np.abs(ctx.a - 0.26) < 0.030) & (ctx.z > 5.4) & (ctx.z < 8.6))[:, None], np.array((206, 214, 212), float), out)
    S = [Solid(lambda p: sd_profile(p, a0, a1, -0.006, EDGE + 0.004, rz, 0.9), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((214, 214, 208), ctx, 5), np.array((244, 244, 240), float)), part=side(tile))]
    S += [bar(tile, (0.17, 0.0, PZ), (0.50, 0.010, 3.0 if tile.near else 10.0), mat=back), bar(tile, (0.19, 0.016, PZ + 1.2), (0.48, 0.048, PZ + 2.2), (70, 74, 72)), bar(tile, (0.67, 0.016, PZ + 1.2), (0.86, 0.048, PZ + 2.2), (70, 74, 72))]
    for a in (0.10, 0.60):                                                    # the wall slabs stand in line with the road, one near it, one at the back
        S += [bar(tile, (a - 0.055, 0.100, PZ), (a + 0.055, 0.114, 10.6), mat=boards)] if not tile.near else [bar(tile, (a - 0.020, 0.100, PZ), (a + 0.020, 0.114, 10.6), mat=boards)]
        S += [bar(tile, (a + 0.260, 0.002, PZ), (a + 0.345, 0.012, 3.0 if tile.near else 10.0), mat=boards)]
    return nocut(S) + [bus.platform(tile, (176, 160, 146), None, joints=0.025)] + signs.stand(tile, "plain", _1=(84, 88, 90))


def jemnice(tile):
    """Jemnice and Kamenice nad Lipou: over a short island in the asphalt yard a small one-slope corrugated roof on thin bright blue posts, the stand's number on a white board (photo Overview of bus station in V Ráji street in Jemnice, Třebíč District, March 2024)"""
    a0, a1, B = *ends(tile, 0.05), (38, 92, 190)

    def rz(c):
        return 10.4 + 1.9 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def sheet(ctx):
        out = noisy((116, 122, 128), ctx, 6)
        out = np.where((np.mod(ctx.a, 0.022) < 0.008)[:, None], out - 16, out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array(B, float), out)
    S = [bus.platform(tile, (150, 146, 140), None, joints=0.03)]
    R = []
    for lo, hi in ((0.06, 0.46), (0.56, 0.96)):
        x0, x1 = max(lo, a0), min(hi, a1)
        R += [Solid(lambda p, x0=x0, x1=x1: sd_profile(p, x0, x1, -0.004, EDGE + 0.002, rz, 0.7), mat=sheet, part=side(tile))]
        for a in (x0 + 0.03, x1 - 0.03):
            R += [bar(tile, (a - 0.005, 0.010, PZ), (a + 0.005, 0.020, 10.6), B), bar(tile, (a - 0.005, 0.104, PZ), (a + 0.005, 0.114, 11.6), B)]
        R += [bar(tile, (x0 + 0.02, 0.012, 8.6), (x1 - 0.02, 0.018, 9.2), B), bar(tile, (x0 + 0.07, 0.026, PZ + 1.8), (x1 - 0.12, 0.056, PZ + 2.4), (150, 106, 70))]
        R += [bar(tile, (x1 - 0.085, EDGE - 0.004, 8.3), (x1 - 0.045, EDGE + 0.001, 11.0), mat=lambda ctx, x=x1 - 0.065: np.where(((np.abs(ctx.a - x) < 0.006) & (np.abs(ctx.z - 9.6) < 0.8))[:, None], np.array((30, 34, 44), float), np.array((244, 244, 240), float)))]
    return S + nocut(R)


def luka(tile):
    """Luka nad Jihlavou, the waiting hall on the square: long and low, a hipped roof of red-brown tiles, pale green walls over a brown foot, one half open behind orange timber posts, in it a bench and notice boards (photo Luka nad Jihlavou - autobusová zastávka na náměstí, July 2015)"""
    b0, b1, zt, G, F, O = 0.10, 0.90, 9.0, (206, 222, 166), (120, 96, 88), (222, 144, 54)
    if not inside(tile, b0, b1):
        return []
    c0, c1, cm = -0.004, EDGE + 0.004, 0.066

    def roof(p):
        from core import TW, ZW
        a, c = p[0] / TW, p[1] / TW
        d = np.minimum(np.minimum(a - b0 + 0.02, b1 + 0.02 - a) * 0.75, np.minimum(c - c0, c1 - c))
        top = zt + 0.7 + 4.2 * np.clip(d / 0.070, 0, 1)
        return np.maximum(np.maximum(np.maximum((b0 - 0.02 - a) * TW, (a - b1 - 0.02) * TW), np.maximum((c0 - c) * TW, (c - c1) * TW)), np.maximum(p[2] / ZW - top, zt - p[2] / ZW) * ZW * 0.55)

    def tiles_(ctx):
        out = noisy((150, 84, 64), ctx, 13)
        out = np.where((np.mod(ctx.z, 1.0) < 0.32)[:, None], out - 20, out)
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((226, 222, 206), float), out)

    def wall(ctx):
        out = noisy(G, ctx, 5)
        out = np.where((ctx.z < 3.4)[:, None], noisy(F, ctx, 6), out)
        f = ctx.c > 0.095
        d = f & ((np.abs(ctx.a - 0.17) < 0.022) | (np.abs(ctx.a - 0.24) < 0.022)) & (ctx.z < 7.2)
        w = f & (np.abs(ctx.a - 0.38) < 0.055) & (ctx.z > 3.6) & (ctx.z < 7.2)
        n = ~f & (ctx.a > 0.54) & (ctx.a < 0.84) & (np.mod(ctx.a - 0.54, 0.16) < 0.12) & (ctx.z > 4.6) & (ctx.z < 7.4)
        out = np.where(d[:, None], np.array((104, 66, 50), float), out)
        return np.where((w | n)[:, None], np.array((92, 98, 98), float), out)
    S = [Solid(roof, mat=tiles_, part=side(tile)), box(tile, (b0, 0.004, 0.4), (0.48, 0.104, zt + 0.4), mat=wall)]
    S += [box(tile, (0.48, 0.004, 0.4), (b1, 0.018, 3.4 if tile.near else zt + 0.4), mat=wall), box(tile, (b1 - 0.014, 0.004, 0.4), (b1, 0.060, 3.4 if tile.near else zt + 0.4), mat=wall), box(tile, (0.54, 0.030, 2.4), (0.84, 0.056, 3.1), (110, 84, 66))]
    return nocut(S + [box(tile, (a - 0.007, 0.116, 0.4), (a + 0.007, 0.128, zt + 0.4), O) for a in (0.52, 0.70, 0.88)])


def racice(tile):
    """Račice, the turning place: a bright yellow hut, one half of it glazed, under a big flat corrugated roof on orange steel posts with slanting arms (photo Bus station in Račice, Třebíč District, June 2012; the whole after the street view, looked at only)"""
    a0, a1, Y, O = *ends(tile, 0.03), (240, 214, 52), (226, 142, 44)

    def rz(c):
        return 13.0 + 1.5 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def sheet(ctx):
        out = noisy((158, 160, 156), ctx, 6)
        out = np.where((np.mod(ctx.a, 0.026) < 0.009)[:, None], out - 16, out)
        return np.where((ctx.n[:, 2] < 0.5)[:, None], np.array(O, float), out)

    def hut(ctx):
        out = noisy(Y, ctx, 5)
        f = ctx.c > 0.080
        w = f & (np.abs(ctx.a - 0.27) < 0.040) & (ctx.z > 4.6) & (ctx.z < 8.0)
        g = f & (ctx.a > 0.40) & (ctx.a < 0.58) & (ctx.z > 3.4) & (ctx.z < 8.6)
        n = f & (np.abs(ctx.a - 0.36) < 0.026) & (np.abs(ctx.z - 8.0) < 0.6)
        out = np.where((w | (g & (np.mod(ctx.a - 0.40, 0.045) > 0.007)))[:, None], np.array((150, 170, 176), float), out)
        return np.where(n[:, None], np.array((242, 242, 238), float), out)
    S = [bus.platform(tile, (176, 104, 86), None, joints=0.03)]
    R = [Solid(lambda p: sd_profile(p, a0, a1, -0.010, EDGE + 0.004, rz, 0.8), mat=sheet, part=side(tile))]
    if a0 <= 0.18 and 0.60 <= a1:
        R += [bar(tile, (0.19, 0.004, PZ), (0.59, 0.086, 9.6), mat=hut), bar(tile, (0.18, 0.0, 9.6), (0.60, 0.092, 10.4), (232, 200, 48))]
    for a in (0.12, 0.66, 0.90):
        if a0 < a < a1:
            R += [bar(tile, (a - 0.008, 0.006, PZ), (a + 0.008, 0.022, 13.2), O), Solid(lambda p, a=a: sd_profile(p, a - 0.006, a + 0.006, 0.020, 0.095, lambda c: 9.8 + 3.2 * np.clip((np.asarray(c) - 0.02) / 0.075, 0, 1), 0.9), O, side(tile), snow=False)]
    return S + nocut(R + [bar(tile, (0.69, 0.028, PZ + 1.8), (0.87, 0.056, PZ + 2.4), (150, 104, 68))])


def _glazed(model, colour, zmin):
    """the see-through band of zlk_st.clear for a roof lower than its usual limit"""
    def m(tile):
        S = model(tile)
        for r in S:
            if footprint(r) >= 0.05:
                r.nocut = False                       # the broad roofs only, the rest keeps nocut()
        return S
    m.__doc__ = model.__doc__
    clear(m, colour)
    m.rooflights = {**m.rooflights, "zmin": zmin, "lo": 0.20}
    return m


MODELS = {"vys_jemnice": signs.signed(_glazed(jemnice, (116, 122, 128), 9.5), "number", _1=(38, 92, 190)), "vys_telc": _glazed(telc, (214, 214, 208), 9.0), "vys_racice": signs.signed(_glazed(racice, (158, 160, 156), 11.5), "vdv")}
for _x in (False, True):
    _e = "_bs" if _x else ""
    MODELS.update({f"vys_mezirici_bus{_e}": village(_sign("vdv"), pink_curved, "kerb", _x), f"vys_ledec_bus{_e}": village(_sign("vdv"), red_edge, "paving", _x), f"vys_zeletava{_e}": village(_sign("vdv"), zeletava, "paving", _x), f"vys_luka{_e}": village(_sign("vdv"), luka, "paving", _x)})

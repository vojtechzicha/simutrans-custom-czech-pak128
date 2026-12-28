"""Bus stations of the Liberecký kraj (group StationsLBK), after the list of the Liberecký timetable session (registers/LBK/2026-12-28/stations_road.md nos. 1-8, 28 December 2026) and the photographs on Wikimedia Commons named per model."""
from __future__ import annotations

import numpy as np

import bus
import core
import signs
from bus import EDGE, every
from core import Solid, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from kvk import bar
from metro import ends, noisy, side
from pak_road import nocut
from zlk_st import clear, road

GREEN, GREEN_L = (32, 92, 62), (52, 122, 84)


def arcade(tile):
    """Liberec, autobusové nádraží: a covered walk round the yard, dark green steel posts that spread at the top like a tree into curved ribs, above them a long rounded roof of clear greyish panes, green benches, brown-red paving (photos Liberec Bus Station 1 and 2; Liberec bus
    station (2026)-3)"""
    a0, a1, sp = *ends(tile, 0.02), side(tile)
    z0 = 13.0

    def rz(c):
        u = np.clip(np.asarray(c) / EDGE, 0, 1)
        return z0 + 4.2 * np.sin(np.pi * (0.16 + 0.84 * u) * 0.94)

    def pane(ctx):
        return np.where(((np.mod(ctx.a, 1 / 6) < 0.012) | (np.abs(np.mod(ctx.c, 0.047) - 0.0235) < 0.0035))[:, None], np.array(GREEN_L, float), noisy((190, 204, 200), ctx, 5))
    S = [bus.platform(tile, (158, 124, 112), (186, 182, 174), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.010, rz, 0.7), mat=pane, part=sp, glass=0.42), bar(tile, (a0, EDGE + 0.004, z0 + 0.4), (a1, EDGE + 0.012, z0 + 1.7), GREEN), bar(tile, (a0, -0.002, z0 + 1.6), (a1, 0.006, z0 + 2.9), GREEN)]
    P = []
    for a in every(tile, 1 / 2, 1 / 4):
        P += [Solid(lambda p, a=a, s=s: sd_cyl_z(p, a + s * 0.018, 0.060, 0.0075, bus.PLAT_Z, 11.4), GREEN, sp, snow=False) for s in (-1, 1)]
        P += [Solid(lambda p, a=a, c=c, z=z: sd_capsule(p, (a, 0.060, 10.6), (a, c, z), 0.55), GREEN, sp, snow=False) for c, z in ((0.012, 14.4), (0.136, 13.8))]
        P += [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.060, 10.6), (a + s * 0.10, 0.075, 16.0), 0.5), GREEN, sp, snow=False) for s in (-1, 1)]
    return S + nocut(P) + bus.furniture(tile, bench=GREEN_L, legs=GREEN)


def turnov(tile):
    """Turnov, the terminal: one flat slab of pale concrete with a broad smooth edge over several lanes, on slim round columns with yellow plates for the number of the stand, narrow islands with grey railings and orange-yellow benches, lanes partly in stone setts (photos Turnov
    nadrazi bus; Turnov, Terminál u žel. st., stání 6 - 11)"""
    far = core.Tile(tile.layout & 7)
    a0, a1 = ends(far, 0.0)
    CONC, sp = (206, 200, 186), side(far)
    S = [bus.platform(far, (190, 176, 142), (206, 200, 186), joints=0.03)]
    for a in every(far, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.040, 0.0135, bus.PLAT_Z, 17.0), CONC, part=sp))
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.026, 0.056, 9.6), (a + 0.026, 0.060, 13.0)), mat=lambda ctx, a=a: np.where(((np.abs(ctx.a - a) < 0.012) & (np.abs(ctx.z - 11.3) < 1.0))[:, None], np.array((40, 40, 42), float), np.array((240, 200, 48), float)), part=sp, snow=False))
    S += [bar(far, (a0 + 0.03, 0.010, z - 0.22), (a1 - 0.03, 0.015, z + 0.22), (150, 156, 160)) for z in (3.6, 5.4)] + bus.furniture(far, bench=(238, 172, 44), legs=(150, 156, 160))
    out = S + mirrored(S, part="front")

    def slab(ctx):
        up = ctx.n[:, 2] > 0.7
        o = np.where(up[:, None], noisy((146, 144, 138), ctx, 7), noisy((212, 206, 192), ctx, 5))
        return np.where((up & (np.mod(ctx.a, 0.5) < 0.008))[:, None], o - 16, o)
    out.append(Solid(lambda p: sd_box(p, (0.0, 0.0, 17.0), (1.0, 1.0, 20.4)), mat=slab, part="front"))
    return out


def wing(edge, post, top, under, glass, z0=13.0, rise=2.6):
    def model(tile):
        """Semily, the terminal of December 2024: a long thin winged roof, anthracite with a pale underside, on square posts, along it a wall of clear glass with thin upright bars (photos Semily - nádraží po rekonstrukci (stav září 2024) (2); Semily nádraží 2024 (1)); in white on
        round black posts it is the roof of Hrádek nad Nisou (August 2026, seen on dated pictures only)"""
        a0, a1, sp = *ends(tile, 0.02), side(tile)

        def rz(c):
            return z0 + rise * np.clip(np.asarray(c) / EDGE, 0, 1)

        def mat(ctx):
            out = noisy(top, ctx, 5)
            return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(edge, float), out)
        S = [bus.platform(tile, (192, 190, 184), (206, 204, 198), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.010, rz, 0.8), mat=mat, part=sp), bar(tile, (a0, EDGE + 0.003, z0 + rise - 0.8), (a1, EDGE + 0.012, z0 + rise + 0.8), edge)]
        P = [bar(tile, (a - 0.010, 0.030, bus.PLAT_Z), (a + 0.010, 0.050, z0 + 0.6), post) for a in every(tile, 1 / 2, 1 / 4)]
        if glass:
            low = tile.near                                                                   # on the near kerb the wall would hide the bus
            P += [Solid(lambda p: sd_box(p, (a0 + 0.02, 0.010, bus.PLAT_Z), (a1 - 0.02, 0.014, 5.0 if low else 11.0)), (178, 204, 210), part=sp, glass=0.62)]
            P += [bar(tile, (a - 0.003, 0.009, bus.PLAT_Z), (a + 0.003, 0.016, 5.0 if low else 11.4), post) for a in np.arange(1 / 12, 1.0, 1 / 6) if a0 < a < a1]
        return S + nocut(P) + bus.furniture(tile, bench=(150, 154, 156), legs=(84, 88, 94))
    return model


def lipa(tile):
    """Česká Lípa, autobusové nádraží: islands with a dark brown roof on slim red steel posts, rising to both sides like a flat V, a bright red tube railing (photos Autobusové nádraží Česká Lípa (2); Bus station Česká Lípa 2022 (2))"""
    a0, a1, sp = *ends(tile, 0.02), side(tile)
    RED, BR = (198, 44, 40), (92, 64, 52)

    def rz(c):
        return 12.6 + 2.8 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def mat(ctx):
        out = noisy((112, 84, 70), ctx, 6)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(BR, float), out)
    S = [bus.platform(tile, (164, 158, 150), (186, 182, 174), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.010, rz, 1.0), mat=mat, part=sp), bar(tile, (a0, EDGE + 0.003, 14.2), (a1, EDGE + 0.012, 16.2), BR)]
    P = []
    for a in every(tile, 1 / 2, 1 / 4):
        P += [bar(tile, (a - 0.008, 0.034, bus.PLAT_Z), (a + 0.008, 0.050, 13.0), RED), Solid(lambda p, a=a: sd_capsule(p, (a, 0.042, 10.6), (a, 0.120, 14.6), 0.6), RED, sp, snow=False)]
    P += [bar(tile, (a0 + 0.04, 0.004, z - 0.25), (a1 - 0.04, 0.009, z + 0.25), RED) for z in (3.8, 5.6)]
    P += [Solid(lambda p: sd_box(p, (0.30, EDGE - 0.012, 10.0), (0.36, EDGE - 0.007, 13.2)), mat=lambda ctx: np.where(((np.abs(ctx.a - 0.33) < 0.013) & (np.abs(ctx.z - 11.6) < 1.0) & (np.abs(np.abs(ctx.a - 0.33) - 0.004) > 0.003))[:, None], np.array((244, 244, 240), float), np.array((34, 34, 38), float)), part=sp, snow=False)] if a0 < 0.30 and a1 > 0.36 else []
    return S + nocut(P) + bus.furniture(tile, bench=(150, 60, 50))


def bor(tile):
    """Nový Bor, a stand of the bus station: a gate of white round steel tube bent over at the top, on it a short tilted roof of grey ribbed sheet, a bench, white railings (photo Nový Bor, autobusové nádraží, stanoviště č. 1)"""
    a0, a1, sp = *ends(tile, 0.02), side(tile)
    W = (238, 240, 240)
    S, P = [bus.platform(tile, (178, 170, 160), (196, 192, 184), joints=0.03)], []
    if a0 < 0.24 and a1 > 0.76:
        def mat(ctx):
            out = noisy((166, 170, 172), ctx, 5)
            return np.where((np.mod(ctx.a, 0.022) < 0.009)[:, None], out - 18, out)
        S.append(Solid(lambda p: sd_profile(p, 0.26, 0.74, 0.012, EDGE + 0.004, lambda c: 11.4 + 2.6 * np.clip(np.asarray(c) / EDGE, 0, 1), 0.8), mat=mat, part=sp))
        for a in (0.30, 0.70):
            P += [Solid(lambda p, a=a, q0=q0, q1=q1: sd_capsule(p, (a, *q0), (a, *q1), 0.75), W, sp, snow=False) for q0, q1 in (((0.020, bus.PLAT_Z), (0.020, 15.4)), ((0.020, 15.4), (0.030, 16.8)), ((0.030, 16.8), (0.118, 16.8)), ((0.118, 16.8), (0.128, 15.4)), ((0.128, 15.4), (0.128, bus.PLAT_Z)))]
        P += [bar(tile, (0.40, 0.030, 3.4), (0.60, 0.050, 4.0), (120, 92, 66))]
    P += [bar(tile, (x0, 0.004, z - 0.25), (x1, 0.009, z + 0.25), W) for z in (3.8, 5.6) for x0, x1 in ((a0 + 0.02, 0.22), (0.78, a1 - 0.02)) if x1 - x0 > 0.05]
    return S + nocut(P)


def tanvald_mast(tile):
    """Tanvald, Terminál, the stand with the mast: a high grey steel mast with cables, on it a white sail roof cut in steps like a wing, below it a low flat grey roof over benches with a glass back, yellowish paving (photo Bus and train terminal, Tanvald)"""
    a0, a1, sp = *ends(tile, 0.02), side(tile)
    G, SAIL = (112, 120, 130), (238, 240, 238)
    S, P = [bus.platform(tile, (204, 186, 140), (206, 202, 192), joints=0.028)], []
    P += [bar(tile, (a0, 0.004, 10.2), (a1, 0.092, 11.2), (120, 132, 144))]
    P += [bar(tile, (a - 0.006, 0.012, bus.PLAT_Z), (a + 0.006, 0.024, 10.4), G) for a in every(tile, 1 / 3, 1 / 6)]
    P += [Solid(lambda p: sd_box(p, (a0 + 0.02, 0.010, bus.PLAT_Z), (a1 - 0.02, 0.013, 5.0 if tile.near else 9.6)), (176, 200, 208), part=sp, glass=0.60)]
    if a0 < 0.3 and a1 > 0.7:
        P += [Solid(lambda p: sd_cyl_z(p, 0.5, 0.060, 0.011, bus.PLAT_Z, 27.0), G, sp, snow=False)]
        for k in range(5):
            c0, c1 = 0.045 + 0.020 * k, 0.074 + 0.020 * k
            P.append(Solid(lambda p, k=k, c0=c0, c1=c1: sd_box(p, (0.28 + 0.03 * k, c0, 15.8 + 0.8 * k), (0.72 - 0.03 * k, c1, 16.6 + 0.8 * k)), SAIL, sp, snow=True))
        P += [Solid(lambda p, a=a: sd_capsule(p, (0.5, 0.060, 26.4), (a, 0.135, 19.4), 0.28), (150, 158, 166), sp, snow=False) for a in (0.38, 0.62)]
    return S + nocut(P) + bus.furniture(tile, bench=(150, 156, 160))


def tanvald_wall(tile):
    """Tanvald, Terminál, the other side: a row of dark blue walls with openings and a small canopy, on it the sign TERMINÁL TANVALD (the same photograph)"""
    a0, a1, sp = *ends(tile, 0.02), side(tile)
    B = (40, 58, 108)
    zt = 4.6 if tile.near else 10.0

    def wall(ctx):
        out = noisy(B, ctx, 4)
        g = (np.abs(np.mod(ctx.a, 0.25) - 0.125) < 0.070) & (ctx.z > 4.6) & (ctx.z < 8.6)
        return np.where(g[:, None], np.array((124, 146, 158), float), out)
    S, P = [bus.platform(tile, (198, 186, 160), (206, 202, 192), joints=0.028)], [bar(tile, (a0 + 0.01, 0.004, bus.PLAT_Z), (a1 - 0.01, 0.020, zt), mat=wall)]
    if not tile.near:
        P += [bar(tile, (a0 + 0.10, 0.004, 10.0), (a1 - 0.10, 0.110, 10.9), (52, 72, 126))]
        if a0 < 0.35 and a1 > 0.65:
            P += [bar(tile, (0.34, 0.012, 11.0), (0.66, 0.018, 14.0), mat=lambda ctx: np.where(((np.abs(np.abs(ctx.z - 12.5) - 0.75) < 0.42) & (np.abs(ctx.a - 0.5) < 0.13) & (np.mod(ctx.a, 0.022) < 0.014))[:, None], np.array((46, 62, 110), float), np.array((236, 238, 236), float)))]
    return S + nocut(P) + bus.furniture(tile, bench=(60, 82, 140))


def harrachov(museum=False):
    def model(tile):
        """Harrachov: a very long roof of dark brown shingles, one slope, rounded down at the back like half a barrel, on thick dark brown timber posts with slanted braces; museum: under its end a round grey wall with a big ski picture (photos Harrachov, autobusové nádraží (1) and (2))"""
        a0, a1, sp = *ends(tile, 0.02), side(tile)
        W, SH = (74, 48, 38), (92, 64, 54)

        def rz(c):
            u = np.clip(np.asarray(c) / EDGE, 0, 1)
            return 16.6 - 6.4 * np.clip(1 - u * 2.3, 0, 1) ** 2 + 0.8 * u

        def mat(ctx):
            out = noisy(SH, ctx, 8)
            out = np.where((np.mod(ctx.c, 0.016) < 0.005)[:, None], out - 16, out)
            return np.where((ctx.n[:, 2] < 0.25)[:, None], np.array(W, float), out)
        S = [bus.platform(tile, (170, 164, 156), (190, 186, 178), joints=0.04), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.012, rz, 1.1), mat=mat, part=sp), bar(tile, (a0, EDGE + 0.004, 15.8), (a1, EDGE + 0.014, 18.0), W)]
        P = []
        for a in every(tile, 1 / 3, 1 / 6):
            P += [bar(tile, (a - 0.010, 0.106, bus.PLAT_Z), (a + 0.010, 0.124, 16.4), W)]
            P += [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.115, 11.6), (a + s * 0.07, 0.115, 16.0), 0.7), W, sp, snow=False) for s in (-1, 1)]
        if museum:
            def pic(ctx):
                out = noisy((168, 166, 162), ctx, 6)
                u, z = ctx.a, ctx.z
                on = (u > 0.42) & (u < 0.96) & (z > 5.0) & (z < 13.0)
                k = np.floor(u * 19) + np.floor(z / 2.2)
                c = np.where((np.mod(k, 4) < 1)[:, None], np.array((196, 58, 48), float), np.where((np.mod(k, 4) < 2)[:, None], np.array((236, 236, 232), float), np.where((np.mod(k, 4) < 3)[:, None], np.array((70, 116, 176), float), np.array((222, 176, 60), float))))
                return np.where(on[:, None], c, np.where(((u > 0.08) & (u < 0.34) & (np.abs(z - 9.0) < 1.6) & (np.mod(u, 0.045) < 0.026))[:, None], np.array((236, 236, 232), float), out))
            P = [bar(tile, (a0, 0.030, bus.PLAT_Z), (a1, 0.100, 5.0 if tile.near else 15.4), mat=pic)] + P
        else:
            P += bus.furniture(tile, bench=(120, 80, 56))
        return S + nocut(P)
    return model


def fugnerova(tile):
    """Terminal Fügnerova, a piece of the wings: over the bus road a long low hall of red steel with white and glass panels under a cream-white curved roof with red ribs and red masts with cables, along both kerbs canopies of red steel arms bent like a hockey stick with milky white panels and a dark gutter as the
    edge (photos Fügnerova station, Liberec, 2026-04-22; Trams in Liberec (8))"""
    far = core.Tile(tile.layout & 7)
    RED, MILKY, CREAM, sp = (206, 48, 44), (226, 230, 230), (234, 228, 206), side(far)
    a0, a1 = 0.0, 1.0

    def rz(c):
        return 11.4 + 1.6 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def pane(ctx):
        return np.where((np.mod(ctx.a, 1 / 6) < 0.014)[:, None], np.array(RED, float), noisy(MILKY, ctx, 4))
    S = [bus.platform(far, (180, 164, 154), (206, 202, 192), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.010, rz, 0.7), mat=pane, part=sp, glass=0.25), bar(far, (a0, EDGE + 0.004, 12.6), (a1, EDGE + 0.013, 13.8), (70, 72, 76))]
    for a in (1 / 6, 1 / 2, 5 / 6):
        S += [bar(far, (a - 0.012, 0.030, bus.PLAT_Z), (a + 0.012, 0.050, 15.0), RED), Solid(lambda p, a=a: sd_capsule(p, (a, 0.040, 8.6), (a, 0.120, 12.0), 0.7), RED, sp, snow=False)]
    S += bus.furniture(far, bench=(170, 60, 52)) + signs.stand(far, "dpmlj_led")
    out = S + mirrored([x for x in S if not isinstance(x, signs.Mark)], part="front") + [m.other_side() for m in S if isinstance(m, signs.Mark)]

    def hall(p):
        u, v = (p[1] / core.TW - 0.5) / 0.40, (p[2] / core.ZW - 17.0) / 5.6
        r = np.sqrt(u * u + np.maximum(v, 0) ** 2)
        return np.maximum(np.maximum(-p[0], p[0] - core.TW), np.maximum((r - 1.0) * 5.6 * core.ZW * 0.6, (14.4 - p[2] / core.ZW) * core.ZW))

    def skin(ctx):
        up = ctx.z > 17.2
        rib = np.mod(ctx.a, 0.125) < 0.013
        win = (~up) & (np.mod(ctx.a, 0.0625) > 0.010)
        o = np.where(up[:, None], noisy(CREAM, ctx, 6), np.array(RED, float))
        o = np.where(win[:, None], np.where((np.mod(np.floor(ctx.a / 0.0625), 3) < 1)[:, None], np.array((240, 240, 236), float), np.array((128, 146, 156), float)), o)
        return np.where((rib | (np.abs(ctx.z - 17.0) < 0.4) | (np.abs(ctx.z - 14.6) < 0.4))[:, None], np.array(RED, float), o)
    out.append(Solid(hall, mat=skin, part="front"))
    for a in (1 / 4, 3 / 4):
        out.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.86, 0.007, 12.0, 25.0), RED, "front", snow=False))
    return out


def glass_island(kind):
    def model(tile):
        """Mimoň: a long pale island with red fields, on it nearly black glass shelters with flat roofs, dots on the glass, a dark fence behind (photos Mimoň AN 2025 (1) and (2)); Doksy, rebuilt until February 2026: a dark steel shelter with glass panes, a railing (seen from the air only, on the page named in the list)"""
        a0, a1, sp = *ends(tile, 0.02), side(tile)
        D, G = ((30, 32, 36), (112, 124, 128)) if kind == "mimon" else ((62, 66, 72), (176, 196, 200))
        S, P = [bus.platform(tile, (204, 200, 190), (188, 74, 64) if kind == "mimon" else (216, 212, 204), joints=0.03)], []
        b0, b1 = 0.30, 0.78
        if a0 < b0 and a1 > b1:
            def pane(ctx):
                dot = (np.mod(ctx.a, 0.022) < 0.007) & (np.abs(np.mod(ctx.z, 1.4) - 0.7) < 0.24) & (ctx.z > 5.4) & (ctx.z < 8.4)
                return np.where(dot[:, None], np.array((228, 232, 232), float), np.array(G, float))
            P += [Solid(lambda p: sd_box(p, (b0, 0.022, bus.PLAT_Z + 0.4), (b1, 0.025, 11.0)), mat=pane, part=sp, glass=0.35)] + [Solid(lambda p, a=a: sd_box(p, (a - 0.002, 0.024, bus.PLAT_Z + 0.4), (a + 0.002, 0.090, 11.0)), mat=pane, part=sp, glass=0.35) for a in (b0 + 0.004, b1 - 0.004)]
            P += [bar(tile, (a - 0.006, 0.018, bus.PLAT_Z), (a + 0.006, 0.030, 11.4), D) for a in np.linspace(b0, b1, 5)] + [bar(tile, (b0 - 0.012, 0.010, 11.2), (b1 + 0.012, 0.112, 12.4), D, snow=True), bar(tile, (b0 + 0.05, 0.034, 3.6), (b1 - 0.05, 0.056, 4.2), (150, 112, 76))]
        if kind == "mimon":
            P += [bar(tile, (a0, 0.000, bus.PLAT_Z), (a1, 0.006, 5.2), (48, 52, 54))]
        else:
            P += [bar(tile, (x0, 0.004, z - 0.22), (x1, 0.009, z + 0.22), D) for z in (3.8, 5.6) for x0, x1 in ((a0 + 0.02, 0.24), (0.84, a1 - 0.02)) if x1 - x0 > 0.05]
        return S + nocut(P)
    return model


ROOFS = {"lbk_bus_semily": ((58, 64, 74), (52, 58, 68), (92, 98, 106), True, (120, 126, 134)), "lbk_bus_hradek": ((238, 240, 240), (40, 42, 46), (206, 210, 212), False, (222, 226, 228))}
MODELS = {k: signs.signed(clear(wing(e, p, t, None, g), tint), "idol") for k, (e, p, t, g, tint) in ROOFS.items()}
road(arcade)
road(turnov)
road(fugnerova)
fugnerova.rooflights = {"lo": 0.06, "hi": 0.60, "zmin": 14.0, "tint": (226, 218, 200)}
arcade.rooflights = {"lo": 0.28, "hi": 0.57, "zmin": 14.0, "tint": (206, 218, 214), "min_area": 0.008}
turnov.rooflights = {"lo": 0.06, "hi": 0.60, "zmin": 16.0, "tint": (190, 190, 184)}
MODELS.update({"lbk_bus_liberec": signs.signed(arcade, "liberec_an"), "lbk_bus_turnov": turnov, "lbk_bus_mimon": signs.signed(road(glass_island("mimon")), "idol"), "lbk_bus_doksy": signs.signed(road(glass_island("doksy")), "idol"), "lbk_bus_fugnerova": fugnerova, "lbk_bus_lipa": signs.signed(clear(lipa, (128, 100, 86)), "idol"), "lbk_bus_bor": signs.signed(clear(bor, (178, 182, 184)), "idol"),
               "lbk_bus_tanvald": signs.signed(clear(tanvald_mast, (200, 206, 208)), "idol"), "lbk_bus_tanvald_wall": signs.signed(clear(tanvald_wall, (90, 108, 150)), "idol"),
               "lbk_bus_harrachov": signs.signed(clear(harrachov(), (112, 84, 72)), "idol"), "lbk_bus_harrachov_museum": clear(harrachov(True), (112, 84, 72))})


# ------------------------------------------------ Frýdlant, Jilemnice, Stráž pod Ralskem, Jablonec (nos. 9, 10, 13, 16)
def frydlant(tile):
    """Frýdlant: one long narrow glass shelter of thin grey steel with a flat roof and many small panes on an island in the asphalt yard (photo Frýdlant - autobusové nádraží (stav prosinec 2026) (1))"""
    a0, a1, sp, G = *ends(tile, 0.03), side(tile), (158, 164, 168)
    z0 = 12.4

    def pane(ctx):
        u = np.where(np.abs(ctx.n[:, 0]) > 0.7, ctx.c, ctx.a)
        return np.where(((np.mod(u, 1 / 16) < 0.006) | (np.abs(np.mod(ctx.z, 3.0) - 0.2) < 0.22))[:, None], np.array(G, float), np.array((196, 210, 212), float))
    S = [bus.platform(tile, (164, 160, 152), None, joints=0.03), Solid(lambda p: sd_box(p, (a0, 0.0, z0), (a1, 0.118, z0 + 0.8)), mat=lambda ctx: np.where(((ctx.n[:, 2] < 0.5) | (np.mod(ctx.a, 1 / 8) < 0.008))[:, None], np.array(G, float), noisy((190, 202, 204), ctx, 4)), part=sp, glass=0.30)]
    P = [bar(tile, (a0, 0.004, bus.PLAT_Z + 0.6), (a1, 0.008, z0), mat=pane, glass=0.42)] + [bar(tile, (a - 0.002, 0.008, bus.PLAT_Z + 0.6), (a + 0.002, 0.070, z0), mat=pane, glass=0.42) for a in every(tile, 1 / 2, 1 / 4)]
    P += [bar(tile, (a - 0.004, c - 0.004, bus.PLAT_Z), (a + 0.004, c + 0.004, z0), G) for a in every(tile, 1 / 4, 1 / 8) for c in (0.006, 0.108)] + [bar(tile, (a - 0.10, 0.024, bus.PLAT_Z + 1.8), (a + 0.10, 0.050, bus.PLAT_Z + 2.4), (150, 106, 72)) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P)


def jilemnice(tile):
    """Jilemnice: a long flat dark canopy on slim red steel posts with red railings between them (photos Jilemnice Autobusove nadrazi, 2025; Jilemnice autobusove nadrazi, 2019)"""
    a0, a1, sp, R = *ends(tile, 0.02), side(tile), (170, 52, 48)
    z0 = 12.6
    S = [bus.platform(tile, (150, 148, 144), None, joints=0.0), Solid(lambda p: sd_box(p, (a0, -0.004, z0), (a1, EDGE + 0.004, z0 + 1.3)), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.5)[:, None], np.array((72, 62, 60), float), noisy((106, 100, 98), ctx, 6)), part=sp)]
    P = [bar(tile, (a - 0.005, 0.030, bus.PLAT_Z), (a + 0.005, 0.040, z0), R) for a in every(tile, 1 / 4, 1 / 8)] + [bar(tile, (a - 0.004, 0.034, z0 - 1.0), (a + 0.004, EDGE - 0.01, z0), R) for a in every(tile, 1 / 4, 1 / 8)]
    P += [bar(tile, (a0, 0.033, z - 0.22), (a1, 0.037, z + 0.22), R) for z in (3.8, 5.6)] + [bar(tile, (a - 0.09, 0.050, bus.PLAT_Z + 1.8), (a + 0.09, 0.076, bus.PLAT_Z + 2.4), (150, 106, 72)) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(P)


def straz(letter, wall):
    def model(tile):
        """Stráž pod Ralskem: two long roofs of dark corrugated sheet that rise to the lane, on slim bright blue steel posts; canopy A has a closed back wall of ribbed sheet, canopy B is open with blue-grey railings; at the head a white plate with the big letter (photos Stráž pod Ralskem, autobusové nádraží (1) and (2), 2026).
        The real ones bend in a slight curve, these are straight"""
        a0, a1, sp, B = *ends(tile, 0.02), side(tile), (54, 112, 196)

        def rz(c):
            return 11.4 + 3.4 * np.clip(np.asarray(c) / EDGE, 0, 1)

        def sheet(ctx):
            out = noisy((92, 90, 88), ctx, 7)
            out = np.where((np.mod(ctx.a, 0.020) < 0.007)[:, None], out - 16, out)
            return np.where((ctx.n[:, 2] < 0.4)[:, None], np.array((62, 62, 64), float), out)
        S = [bus.platform(tile, (152, 150, 146), None, joints=0.0), Solid(lambda p: sd_profile(p, a0, a1, -0.008, EDGE + 0.010, rz, 0.8), mat=sheet, part=sp)]
        P = [bar(tile, (a - 0.006, c - 0.006, bus.PLAT_Z), (a + 0.006, c + 0.006, float(rz(c)) - 0.2), B) for a in every(tile, 1 / 3, 1 / 6) for c in ((0.010, 0.104) if wall else (0.030,))]
        P += [Solid(lambda p, a=a: sd_capsule(p, (a, 0.030, 9.4), (a, 0.128, float(rz(0.128)) - 0.6), 0.5), B, sp, snow=False) for a in every(tile, 1 / 3, 1 / 6)]
        if wall:
            P += [bar(tile, (a0, -0.002, bus.PLAT_Z), (a1, 0.006, 3.4 if tile.near else 11.0), mat=lambda ctx: np.where((np.mod(ctx.a, 0.018) < 0.006)[:, None], np.array((150, 146, 134), float), np.array((176, 172, 158), float)))]
            P += [bar(tile, (a - 0.09, 0.020, bus.PLAT_Z + 1.8), (a + 0.09, 0.046, bus.PLAT_Z + 2.4), (124, 92, 70)) for a in every(tile, 1 / 2, 1 / 4)]
        else:
            P += [bar(tile, (a0, 0.012, z - 0.22), (a1, 0.017, z + 0.22), (120, 140, 164)) for z in (3.6, 5.4)]
        return S + nocut(P) + (signs.stand(tile, f"letter_{letter.lower()}") if signs.leads(tile) else [])
    return model


def jablonec(tile):
    """Jablonec nad Nisou, the old bus station in the sloping yard: broad islands of small grey-brown stones with single dark green glass shelters under a rounded roof (photo AN Jablonec nad Nisou, od Lipanské, 2013; the shelters by the list's words, 2022)"""
    a0, a1, sp, G = *ends(tile, 0.02), side(tile), (42, 98, 70)
    S = [bus.platform(tile, (152, 142, 128), None, joints=0.018)]
    b0, b1 = 0.28, 0.72
    if not (a0 <= b0 and b1 <= a1):
        return S

    def rz(c):
        return 9.6 + 2.4 * np.sqrt(np.clip(1 - ((np.asarray(c) - 0.064) / 0.070) ** 2, 0, 1))
    P = [Solid(lambda p: sd_profile(p, b0 - 0.014, b1 + 0.014, 0.000, 0.128, rz, 0.7), mat=lambda ctx: np.where((np.mod(ctx.a - b0, 0.055) < 0.010)[:, None], np.array(G, float), noisy((74, 132, 100), ctx, 5)), part=sp), bar(tile, (b0, 0.010, bus.PLAT_Z + 0.8), (b1, 0.014, 9.8), (188, 206, 200), glass=0.55)]
    P += [bar(tile, (a - 0.002, 0.014, bus.PLAT_Z + 0.8), (a + 0.002, 0.108, 9.8), (188, 206, 200), glass=0.55) for a in (b0, b1)] + [bar(tile, (a - 0.005, c - 0.005, bus.PLAT_Z), (a + 0.005, c + 0.005, 10.4), G) for a in np.linspace(b0, b1, 3) for c in (0.010, 0.116)]
    return S + nocut(P + [bar(tile, (b0 + 0.05, 0.030, bus.PLAT_Z + 1.8), (b1 - 0.05, 0.056, bus.PLAT_Z + 2.4), (150, 106, 72))])


def _low(model, tint, zmin=10.5):
    """the see-through band for a roof lower than the usual limit of 14"""
    clear(model, tint)
    model.rooflights = {**model.rooflights, "zmin": zmin, "lo": 0.22}
    return model


MODELS.update({"lbk_bus_frydlant": signs.signed(road(frydlant), "idol"), "lbk_bus_jilemnice": signs.signed(_low(jilemnice, (106, 100, 98)), "idol"), "lbk_bus_straz_a": _low(straz("A", True), (92, 90, 88)), "lbk_bus_straz_b": _low(straz("B", False), (92, 90, 88)), "lbk_bus_jablonec": signs.signed(road(jablonec), "number", _1=(110, 116, 120))})

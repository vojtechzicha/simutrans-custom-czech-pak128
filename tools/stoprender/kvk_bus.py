"""Terminals and bus stations of the Karlovarský kraj (group StationsKVK, road): Karlovy Vary Tržnice, terminál and Horní nádraží, Cheb, Sokolov, Mariánské Lázně, Aš, Kynšperk nad Ohří and Horní Slavkov, Habartov, Toužim, Kraslice, Františkovy Lázně Sady, Nejdek, and the town posts of Cheb and
Mariánské Lázně. After the list of the Karlovarský timetable session (registers/KVK/2026-12-28/stations_road.md and stops_regular.md) and the photographs on Wikimedia Commons named per model; where none is named the look follows the list's words, written from the street view.
-L the far kerb, -P the near one, where back walls are only a low foot, so the bus shows."""
from __future__ import annotations

import numpy as np

import bus
import signs
from bus import EDGE, KERB, every, setts
from core import TW, ZW, Solid, sd_box, sd_capsule, sd_cyl_z, sd_profile
from iredo_road import box, inside, patch, village
from kvk_road import idok, waves
from metro import ends, noisy, side
from msk_road import tinted
from pak_road import nocut, road
from plk_road import DARK_GREEN, dark_glass
from vys_bus import bar, rods
from zlk_st import clear

PZ = bus.PLAT_Z


def low_roof(model, tint, zmin=10.5, glazed_area=0.05):
    """the see-through band in the roof's colour, also for a roof lower than the usual limit of 14; nocut() is taken off the broad roofs"""
    from core import footprint

    def m(tile):
        S = model(tile)
        for r in S:
            if not isinstance(r, signs.Mark) and footprint(r) >= glazed_area:
                r.nocut = False
        return S
    m.__doc__ = model.__doc__
    clear(m, tint)
    m.rooflights = {**m.rooflights, "zmin": zmin, "lo": 0.22}
    return m


def seat(tile, a, w=0.09, c=0.030, col=(150, 106, 72)):
    return bar(tile, (a - w, c, PZ + 1.8), (a + w, c + 0.026, PZ + 2.4), col)


def cap(tile, p0, p1, r, col):
    return Solid(lambda p: sd_capsule(p, p0, p1, r), col, side(tile), snow=False)


# ------------------------------------------------------------ Karlovy Vary
def trznice(tile):
    """Karlovy Vary, Tržnice: one very long flat roof, a slim light grey slab with a smooth metal edge that thins out to a point at the ends, light brown timber triangles underneath (drawn as the lower part of its edge), on one row of thick round white-grey posts, white pillars with green and blue print"""
    a0, a1 = ends(tile, 0.0)

    def slab(p):
        a, c = p[0] / TW, p[1] / TW
        d = np.minimum(a - a0 if tile.end_a0 else 9.0, a1 - a if tile.end_a1 else 9.0)
        w = EDGE * np.clip(d / 0.42, 0, 1) ** 0.7
        return np.maximum(np.maximum(np.maximum((a0 - a) * TW, (a - a1) * TW), np.maximum(-0.004 * TW - p[1], (c - w - 0.002) * TW * 0.8)), np.maximum(14.4 - p[2] / ZW, p[2] / ZW - 16.4) * ZW)

    def mat(ctx):
        edge = np.where((ctx.z < 15.2)[:, None], np.where((np.mod(ctx.a, 0.10) < 0.05)[:, None], np.array((196, 146, 98), float), np.array((168, 118, 76), float)), np.array((214, 216, 216), float))
        return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((186, 188, 188), ctx, 5), edge)
    S = [bus.platform(tile, (112, 110, 112), (176, 82, 70), joints=0.0), Solid(slab, mat=mat, part=side(tile))]
    R = [rods(tile, a, 0.046, 0.0135, PZ, 14.4, (222, 222, 218)) for a in every(tile, 1 / 2, 1 / 4)] + [seat(tile, a, 0.07, 0.066) for a in every(tile, 1 / 2, 0.0) if a0 + 0.1 < a < a1 - 0.1]
    if a0 <= 0.40 and 0.50 <= a1:
        R.append(bar(tile, (0.40, 0.030, PZ), (0.44, 0.060, 9.4), mat=lambda ctx: np.where((np.abs(ctx.z - 7.6) < 0.9)[:, None], np.array((66, 150, 88), float), np.where((np.abs(ctx.z - 5.6) < 0.7)[:, None], np.array((44, 96, 180), float), np.array((240, 242, 240), float)))))
    return S + nocut(R)


UMB = (44, 84, 64)


def umbrella(tile):
    """Karlovy Vary, terminál: a row of separate shelters like umbrellas, four dark green posts in the middle with branching arms carry a shallow arched roof of milky plastic whose green ribs curve down to the kerb (photos Karlovy Vary, terminál (03) and (02))"""
    a0, a1 = ends(tile, 0.02)

    def rz(c):
        return 14.2 - 3.6 * ((np.asarray(c) - 0.066) / 0.082) ** 2
    S = [bus.platform(tile, (150, 146, 142), None, joints=0.0)]
    R = []
    for m_ in (0.25, 0.75):
        lo, hi = max(m_ - 0.19, a0), min(m_ + 0.19, a1)
        S.append(Solid(lambda p, lo=lo, hi=hi: sd_profile(p, lo, hi, -0.008, EDGE + 0.006, rz, 0.7), mat=lambda ctx, lo=lo: np.where(((np.mod(ctx.a - lo, 0.0625) < 0.010) | (ctx.n[:, 2] < 0.25))[:, None], np.array(UMB, float), noisy((216, 218, 200), ctx, 4)), part=side(tile)))
        for da in (-0.030, 0.030):
            for c in (0.050, 0.082):
                R.append(rods(tile, m_ + da, c, 0.0052, PZ, 10.4, UMB))
            for s in (-1, 1):
                R.append(cap(tile, (m_ + da, 0.066, 9.6), (m_ + da + s * 0.02, 0.066 + s * 0.060, 11.4), 0.45, UMB))
        R += [cap(tile, (m_ - 0.030, 0.066, 9.8), (m_ - 0.15, 0.066, 13.4), 0.45, UMB), cap(tile, (m_ + 0.030, 0.066, 9.8), (m_ + 0.15, 0.066, 13.4), 0.45, UMB), seat(tile, m_, 0.10, 0.012, (126, 92, 66))]
    return S + nocut(R)


def bent(tile):
    """Karlovy Vary, terminál, the other kerb: older long shelters with a brown-yellow bent roof, dark posts and a glass back (photo Karlovy Vary, terminál (02))"""
    a0, a1 = ends(tile, 0.03)
    D = (62, 62, 58)

    def rz(c):
        return 9.4 + 3.6 * np.sqrt(np.clip(1 - (np.clip(np.asarray(c) - 0.004, 0, 1) / 0.150) ** 2, 0, 1))
    S = [bus.platform(tile, (170, 164, 156), None, joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.004, rz, 0.7), mat=lambda ctx: np.where(((np.mod(ctx.a, 1 / 12) < 0.009) | (ctx.n[:, 2] < 0.15))[:, None], np.array(D, float), noisy((196, 172, 112), ctx, 6)), part=side(tile))]
    R = [bar(tile, (a0, 0.008, PZ + 0.8), (a1, 0.012, 9.6), (190, 204, 200), glass=0.55)] + [bar(tile, (a - 0.005, 0.004, PZ), (a + 0.005, 0.014, 12.4), D) for a in every(tile, 1 / 6, 1 / 12)] + [seat(tile, a) for a in every(tile, 1 / 2, 1 / 4)]
    return S + nocut(R)


def horni(tile):
    """Karlovy Vary, Horní nádraží: a glass roof, a row of slanting blue-grey steel fins, all leaning the same way, on one long tube on thick round white-grey posts, light benches of red-brown slats, a pale blue-grey railing"""
    a0, a1 = ends(tile, 0.03)
    B = (110, 132, 154)
    S = [bus.platform(tile, (200, 196, 188), (150, 150, 148), joints=0.03), Solid(lambda p: sd_box(p, (a0, 0.0, 14.2), (a1, EDGE + 0.004, 14.8)), (198, 214, 220), part=side(tile), glass=0.55)]
    R = [bar(tile, (a0, 0.056, 11.8), (a1, 0.072, 12.8), B)] + [rods(tile, a, 0.064, 0.0125, PZ, 12.0, (222, 222, 218)) for a in every(tile, 1 / 2, 1 / 4)]
    for a in every(tile, 1 / 10, 1 / 20):
        if a - 0.03 > a0 and a + 0.03 < a1:
            R.append(cap(tile, (a - 0.028, 0.004, 13.6), (a + 0.028, EDGE - 0.002, 13.6), 0.72, B))
    R += [bar(tile, (a0, 0.002, z - 0.25), (a1, 0.007, z + 0.25), (156, 172, 188)) for z in (3.8, 5.8)] + [seat(tile, a, 0.10, 0.030, (150, 84, 62)) for a in every(tile, 1 / 2, 0.0) if a0 + 0.12 < a < a1 - 0.12]
    return S + nocut(R)


# --------------------------------------------------------------------- Cheb
CH_R, CH_D, CH_B = (190, 36, 48), (146, 26, 38), (70, 158, 214)


def _blue_roof(ctx, pitch=1 / 6):
    g = (np.mod(ctx.a, pitch) < 0.016) | (ctx.c < 0.008) | (ctx.c > EDGE - 0.006) | (np.abs(ctx.c - 0.070) < 0.005) | (ctx.n[:, 2] < 0.4)
    return np.where(g[:, None], np.array(CH_R, float), noisy(CH_B, ctx, 6))


def cheb_kerb(tile):
    """Cheb, terminal of 2012, the long outer kerb: a narrow roof of brick-red steel beams and bright blue glass on thick square light grey concrete pillars, between them walls of blue glass (photos Cheb autobusové nádraží leden 2020; the kerb by the list's words)"""
    a0, a1 = ends(tile, 0.0)
    S = [bus.platform(tile, (116, 114, 116), (176, 82, 70), joints=0.03), Solid(lambda p: sd_box(p, (a0, -0.004, 13.4), (a1, EDGE + 0.006, 14.8)), mat=_blue_roof, part=side(tile))]
    R = []
    for a in every(tile, 1 / 3, 1 / 6):
        R.append(bar(tile, (a - 0.026, 0.004, PZ), (a + 0.026, 0.040, 11.2), mat=lambda ctx: noisy((196, 196, 192), ctx, 7)))
        R += [bar(tile, (a + s * 0.016 - 0.004, 0.016, 11.2), (a + s * 0.016 + 0.004, 0.026, 13.4), CH_D) for s in (-1, 1)]
        R.append(bar(tile, (a - 0.010, 0.020, 12.4), (a + 0.010, EDGE - 0.004, 13.4), CH_D))
    R += [bar(tile, (a - 0.135, 0.016, PZ + 0.6), (a + 0.135, 0.021, 3.4 if tile.near else 11.6), CH_B, glass=0.30) for a in every(tile, 1 / 3, 1 / 3) if a0 + 0.14 <= a <= a1 - 0.14]
    return S + nocut(R + [seat(tile, a, 0.08, 0.046, (118, 120, 124)) for a in every(tile, 1 / 3, 0.0) if a0 + 0.1 < a < a1 - 0.1])


def cheb_island(tile):
    """Cheb, the round island: a flat roof of red beams with blue glass at its edge, out of it stand tall red spikes, thin steel fins like thorns that hold it with thin cables, under it grey concrete slabs (photos Cheb autobusové nádraží leden 2020; Autobusový terminál, 2016). Drawn straight, a piece of the ring per tile"""
    a0, a1 = ends(tile, 0.0)

    def mat(ctx):
        g = (np.mod(ctx.a, 1 / 6) < 0.016) | (ctx.c < 0.082) | (ctx.c > EDGE - 0.006) | (ctx.n[:, 2] < 0.4)
        return np.where(g[:, None], np.where((ctx.n[:, 2] < 0.4)[:, None], np.array(CH_R, float), noisy(CH_D, ctx, 6)), noisy(CH_B, ctx, 6))
    S = [bus.platform(tile, (176, 174, 170), (176, 82, 70), joints=0.03), Solid(lambda p: sd_box(p, (a0, -0.004, 13.0), (a1, EDGE + 0.006, 14.4)), mat=mat, part=side(tile))]
    R = []
    for a, top in ((0.25, 31.0), (0.75, 27.0)):
        if not a0 < a < a1:
            continue

        def spike(p, a=a, top=top):
            z = p[2] / ZW
            w = 0.030 * np.clip((top - z) / (top - 9.0), 0, 1) ** 0.85 * np.clip(0.45 + z / 16.0, 0, 1)
            return np.maximum(np.maximum((np.abs(p[0] / TW - a) - w) * TW * 0.9, (np.abs(p[1] / TW - 0.056) - 0.007) * TW), np.maximum(PZ - z, z - top) * ZW)
        R += [Solid(spike, mat=lambda ctx: np.where((np.abs(np.abs(ctx.c - 0.056) - 0.007) < 0.0015)[:, None], np.array(CH_R, float), np.array(CH_D, float)), part=side(tile), snow=False)]
        R += [cap(tile, (a, 0.056, top - 8), (a + s * 0.20, 0.110, 14.6), 0.16, (120, 40, 46)) for s in (-1, 1)]
    R += [bar(tile, (a - 0.07, 0.024, PZ), (a + 0.07, 0.040, 6.4), mat=lambda ctx: noisy((176, 174, 170), ctx, 8)) for a in every(tile, 1 / 2, 0.0) if a0 + 0.08 < a < a1 - 0.08]
    return S + nocut(R)


# ------------------------------------------------------------------ Sokolov
def sokolov(tile):
    """Sokolov, terminál, 2011: light and thin, long lean-to roofs of clear glass on light grey steel, one row of thin round posts, narrow glass panes with a red line across them, light grey tube railings (photos Sokolov, Terminál; Sokolov u Terminálu)"""
    a0, a1 = ends(tile, 0.02)
    G = (178, 184, 188)

    def rz(c):
        return 11.8 + 2.0 * np.clip(np.asarray(c) / EDGE, 0, 1)
    S = [bus.platform(tile, (186, 184, 180), (176, 82, 70), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.008, rz, 0.5), mat=lambda ctx: np.where(((np.mod(ctx.a, 1 / 8) < 0.009) | (ctx.n[:, 2] < 0.4) | (ctx.c > EDGE - 0.004))[:, None], np.array(G, float), noisy((206, 220, 222), ctx, 4)), part=side(tile), glass=0.45)]
    R = [rods(tile, a, 0.030, 0.0065, PZ, 12.4, G) for a in every(tile, 1 / 4, 1 / 8)] + [cap(tile, (a, 0.030, 11.4), (a, EDGE - 0.01, 13.2), 0.4, G) for a in every(tile, 1 / 4, 1 / 8)]
    R += [bar(tile, (a - 0.05, 0.012, PZ + 1.0), (a + 0.05, 0.016, 9.6), mat=lambda ctx: np.where((np.abs(ctx.z - 6.2) < 0.4)[:, None], np.array((206, 52, 48), float), np.array((196, 212, 216), float)), glass=0.4) for a in every(tile, 1 / 4, 0.0) if a0 + 0.06 < a < a1 - 0.06]
    return S + nocut(R + [seat(tile, a, 0.07, 0.040) for a in every(tile, 1 / 2, 1 / 4)])


# ---------------------------------------------------------- Mariánské Lázně
def lazne_wave(tile):
    """Mariánské Lázně, terminal of 2012 at the railway station: a long white roof in waves like a sail that swings up and down over every pair of posts, slim white posts that lean together like a narrow A, a small white mast over each pair (photos Mariánské Lázně (IMG 20220721 172844); Mariánské Lázně, Nádražní
    náměstí, autobusový terminál)"""
    a0, a1 = ends(tile, 0.02)
    W = (240, 242, 242)

    def top(a, c):
        return 11.2 + 2.8 * (0.5 + 0.5 * np.cos(2 * np.pi * (a * 3 - 0.5))) + 2.2 * np.clip(c / EDGE, 0, 1)

    def sail(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        t = top(a, c)
        return np.maximum(np.maximum(np.maximum((a0 - a) * TW, (a - a1) * TW), np.maximum(-0.006 * TW - p[1], (c - EDGE - 0.006) * TW)), np.maximum(t - z, z - t - 0.8) * ZW * 0.6)

    def mat(ctx):
        lit = 0.90 + 0.12 * np.sin(2 * np.pi * (ctx.a * 3 - 0.25))                # the waves read by their light and shade
        return np.where((ctx.n[:, 2] < 0.3)[:, None], np.array((206, 212, 216), float), np.array(W, float) * lit[:, None])
    S = [bus.platform(tile, (186, 182, 172), (150, 82, 72), joints=0.03), Solid(sail, mat=mat, part=side(tile))]
    R = []
    for a in every(tile, 1 / 3, 1 / 6):
        R += [cap(tile, (a + s * 0.034, 0.036, PZ), (a + s * 0.006, 0.046, 13.4), 0.5, W) for s in (-1, 1)] + [rods(tile, a, 0.046, 0.0045, 13.0, 19.0, W), bar(tile, (a - 0.012, 0.042, 7.0), (a + 0.012, 0.048, 10.0), mat=lambda ctx, a=a: np.where(((np.abs(ctx.a - a) < 0.005) & (np.abs(ctx.z - 8.6) < 0.8))[:, None], np.array((238, 240, 240), float), np.array((34, 40, 70), float)))]
    R += [bar(tile, (a - 0.055, 0.010, PZ + 0.8), (a + 0.055, 0.014, 8.4), (196, 212, 216), glass=0.5) for a in every(tile, 1 / 3, 0.0) if a0 + 0.06 < a < a1 - 0.06]
    return S + nocut(R)


# ----------------------------------------------------------------------- Aš
AN = (66, 70, 76)


def as_roof(clock):
    def model(tile):
        """Aš, the terminal of 2023-24: a long thin flat roof, white-grey sheet above and below with an anthracite band between, on one row of anthracite posts with short slanting arms, low boxes of red brick; with the clock: near the end the roof runs through a tower of two slabs of bare concrete with a big square white
        clock (photos Aš - železniční stanice Aš, hodinová věž, 2026-07, obr01; Aš - železniční stanice Aš, 2026-07, obr01)"""
        a0, a1 = ends(tile, 0.0)

        def mat(ctx):
            band = np.abs(ctx.z - 13.4) < 0.55
            return np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((204, 206, 204), ctx, 5), np.where(band[:, None], np.array(AN, float), np.array((226, 228, 226), float)))
        S = [bus.platform(tile, (204, 200, 192), None, joints=0.03), Solid(lambda p: sd_box(p, (a0, -0.004, 12.4), (a1, EDGE + 0.004, 14.4)), mat=mat, part=side(tile))]
        R = []
        for a in ((0.20, 0.80) if clock else (0.25, 0.75)):
            if a0 < a < a1:
                R += [bar(tile, (a - 0.008, 0.044, PZ), (a + 0.008, 0.060, 12.4), AN)] + [cap(tile, (a, 0.052, 9.6), (a, c, 12.4), 0.55, AN) for c in (0.008, 0.112)]
        if clock:
            conc = lambda ctx: np.where((np.mod(ctx.z, 6.2) < 0.25)[:, None], noisy((186, 184, 178), ctx, 9) - 18, noisy((186, 184, 178), ctx, 9))

            def face(ctx):
                u, v = (ctx.a - 0.5) * 64, ctx.z - 26.4
                out = np.tile(np.array((242, 246, 246), float), (ctx.z.size, 1))
                k = (np.abs(ctx.c - 0.014) < 0.003) | (np.abs(ctx.c - 0.108) < 0.003)                  # ctx.n is in the real frame, so the faces are found by c
                hand = (np.abs(u - 0.2) < 0.55) & (v > -0.4) & (v < 2.4) | (np.abs(v) < 0.42) & (u > -0.3) & (u < 2.4)
                return np.where((k & hand)[:, None], np.array((26, 28, 32), float), out)
            R += [bar(tile, (a - 0.018, 0.018, PZ), (a + 0.018, 0.104, 31.0), mat=conc) for a in (0.405, 0.595)] + [bar(tile, (0.387, 0.018, 30.4), (0.613, 0.104, 31.4), (150, 148, 144)), bar(tile, (0.423, 0.014, 22.6), (0.577, 0.108, 30.4), mat=face)]
        R += [bar(tile, (a - 0.045, 0.030, PZ), (a + 0.045, 0.072, 5.4), mat=lambda ctx: np.where((np.mod(ctx.z, 0.8) < 0.22)[:, None], np.array((150, 72, 54), float), noisy((180, 92, 68), ctx, 8))) for a in ((0.05, 0.95) if clock else (0.5,)) if a0 + 0.05 <= a <= a1 - 0.045]
        return S + nocut(R)
    return model


# ---------------------------------- Kynšperk, Habartov, Toužim, Kraslice
def kynsperk(tile):
    """Kynšperk nad Ohří and Horní Slavkov: a long flat roof of milky glass strips on dark thin steel, a little higher at the road, carried by orange-brown laminated timber beams on one row of round grey steel posts, a long bench"""
    a0, a1 = ends(tile, 0.02)
    T, D = (204, 128, 62), (72, 76, 80)

    def rz(c):
        return 12.8 + 1.6 * np.clip(np.asarray(c) / EDGE, 0, 1)
    S = [bus.platform(tile, (182, 176, 168), (176, 82, 70), joints=0.03), Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE + 0.006, rz, 0.6), mat=lambda ctx: np.where(((np.mod(ctx.a, 1 / 10) < 0.008) | (ctx.n[:, 2] < 0.4) | (ctx.c > EDGE - 0.002))[:, None], np.array(D, float), noisy((220, 226, 222), ctx, 4)), part=side(tile), glass=0.2)]
    R = []
    for a in every(tile, 1 / 4, 1 / 8):
        R += [Solid(lambda p, a=a: sd_profile(p, a - 0.009, a + 0.009, 0.002, EDGE, lambda c: rz(c) - 1.7, 1.6), T, side(tile), snow=False), rods(tile, a, 0.056, 0.0075, PZ, 11.8, (166, 172, 176))]
    return S + nocut(R + [bar(tile, (a0 + 0.04, EDGE - 0.004, 12.9), (a1 - 0.04, EDGE + 0.001, 13.7), T)] + [seat(tile, a, 0.20, 0.026, (204, 134, 72)) for a in every(tile, 1 / 2, 1 / 4)])


def habartov(tile):
    """Habartov, the large old bus station: a thin roof of dark ribbed sheet folded into a shallow V of unequal halves on one row of rust-red steel posts with short slanting arms, black and yellow stripes at their feet"""
    a0, a1 = ends(tile, 0.02)
    R_ = (158, 74, 52)

    def rz(c):
        c = np.asarray(c)
        return 11.8 + np.where(c > 0.046, 3.0 * (c - 0.046) / 0.096, 1.7 * (0.046 - c) / 0.050)
    S = [bus.platform(tile, (142, 140, 136), None, joints=0.0), Solid(lambda p: sd_profile(p, a0, a1, -0.006, EDGE + 0.006, rz, 0.7), mat=lambda ctx: np.where((ctx.n[:, 2] < 0.4)[:, None], np.array((86, 80, 78), float), np.where((np.mod(ctx.a, 0.022) < 0.008)[:, None], noisy((104, 100, 98), ctx, 7) - 18, noisy((104, 100, 98), ctx, 7))), part=side(tile))]
    R = []
    for a in every(tile, 1 / 3, 1 / 6):
        R += [bar(tile, (a - 0.008, 0.038, PZ), (a + 0.008, 0.054, 12.0), mat=lambda ctx: np.where((ctx.z < 5.0)[:, None], np.where((np.mod(ctx.z, 1.5) < 0.75)[:, None], np.array((236, 200, 52), float), np.array((38, 38, 40), float)), np.array(R_, float)))] + [cap(tile, (a, 0.046, 9.4), (a, c, z), 0.5, R_) for c, z in ((0.006, 12.8), (0.118, 13.4))]
    return S + nocut(R)


def _railing(tile, c, lo, hi, cols, z=(3.6, 5.6), step=1 / 8):
    """a waist-high tube railing; two colours alternate"""
    m_ = lambda ctx: np.where((np.mod(ctx.a, step) < step / 2)[:, None], np.array(cols[0], float), np.array(cols[1], float))
    return [bar(tile, (lo, c, k - 0.28), (hi, c + 0.006, k + 0.28), mat=m_) for k in z] + [bar(tile, (a - 0.004, c, 0.5), (a + 0.004, c + 0.006, z[-1]), cols[0]) for a in every(tile, step, step / 2) if lo < a < hi]


def _tubes(tile, c, lo, hi, post_, rail, z=(3.4, 5.4)):
    """a plain tube railing: posts in one colour, thin rails in another"""
    return [bar(tile, (lo, c + 0.001, k - 0.20), (hi, c + 0.005, k + 0.20), rail) for k in z] + [bar(tile, (a - 0.0045, c, 0.5), (a + 0.0045, c + 0.006, z[-1] + 0.4), post_) for a in every(tile, 1 / 6, 1 / 12) if lo < a < hi]


def touzim(tile):
    """Toužim, the old bus station: narrow islands with waist-high tube railings painted red and white, small huts of grey-blue corrugated sheet in a frame of red steel tubes, open to the lane, a flat corrugated roof"""
    a0, a1 = ends(tile, 0.03)
    R_, B, PALE = (190, 54, 48), (132, 152, 166), (232, 206, 200)
    rib = lambda ctx: np.where((np.mod(ctx.a + ctx.c, 0.016) < 0.006)[:, None], noisy(B, ctx, 5) - 22, noisy(B, ctx, 5))
    S = [bus.platform(tile, (138, 136, 134), None, joints=0.0)]
    b0, b1 = 0.30, 0.62
    if not (a0 <= b0 and b1 <= a1):
        return S + nocut(_tubes(tile, 0.012, a0, a1, R_, PALE))
    R = [bar(tile, (b0, 0.006, PZ), (b1, 0.014, 3.4 if tile.near else 10.0), mat=rib), bar(tile, (b0, 0.006, PZ), (b0 + 0.008, 0.090, 3.4 if tile.near else 10.0), mat=rib), bar(tile, (b1 - 0.008, 0.006, PZ), (b1, 0.090, 10.0), mat=rib), bar(tile, (b0 - 0.014, 0.0, 10.0), (b1 + 0.014, 0.118, 10.8), mat=rib)]
    R += [bar(tile, (a - 0.005, c - 0.005, PZ), (a + 0.005, c + 0.005, 10.4), R_) for a in (b0, b1) for c in (0.008, 0.104)] + [bar(tile, (b0 - 0.014, 0.112, 9.8), (b1 + 0.014, 0.120, 10.6), R_), seat(tile, (b0 + b1) / 2, 0.11, 0.024)]
    return S + nocut(R + _tubes(tile, 0.012, a0, b0 - 0.02, R_, PALE) + _tubes(tile, 0.012, b1 + 0.02, a1, R_, PALE))


def kraslice(tile):
    """Kraslice: a long lane of big dark stone setts, a narrow kerb with a low blue-green tube railing, no roof at all"""
    a0, a1 = ends(tile, 0.02)
    G = (62, 132, 132)
    return [bus.platform(tile, (150, 146, 140), None, joints=0.03), setts(tile, KERB, 0.5, (96, 94, 96))] + nocut(_railing(tile, 0.014, a0, a1, (G, G), z=(3.6, 5.4)))


# ------------------------------------------------------------- town stops
def sady(tile):
    """Františkovy Lázně, Sady: a long low pavilion in the spa's classical style, square light pillars, a low grey sheet roof with a strip of glass along the ridge, in the middle a temple front with a triangular gable and a blue-grey board under it"""
    b0, b1, W, zt = 0.12, 0.88, (232, 228, 216), 9.4
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return zt + 1.0 + 2.6 * np.clip(1 - np.abs(np.asarray(c) - 0.066) / 0.078, 0, 1)
    sheet = lambda ctx: np.where((np.abs(ctx.c - 0.066) < 0.014)[:, None], np.array((186, 208, 214), float), np.where((np.mod(ctx.a, 0.035) < 0.005)[:, None], noisy((148, 152, 154), ctx, 5) - 16, noisy((148, 152, 154), ctx, 5)))
    S = [patch(tile, b0 - 0.03, b1 + 0.03, (206, 190, 150)), Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, -0.006, 0.134, rz, 0.7), mat=sheet, part=side(tile)), box(tile, (b0, 0.0, zt), (b1, 0.128, zt + 1.4), W)]
    S += [box(tile, (a - 0.010, c - 0.010, 0.4), (a + 0.010, c + 0.010, zt), W) for a in np.linspace(b0 + 0.012, b1 - 0.012, 8) for c in (0.012, 0.114)] + [box(tile, (b0 + 0.05, 0.030, 2.4), (b1 - 0.05, 0.056, 3.1), (150, 112, 78))]

    def front(p):
        a, z = np.abs(p[0] / TW - 0.5), p[2] / ZW
        return np.maximum(np.maximum((a - 0.115) * TW, np.maximum(0.090 * TW - p[1], p[1] - 0.146 * TW)), np.maximum(zt - z, z - (zt + 1.8 + 3.6 * np.clip(1 - a / 0.115, 0, 1))) * ZW * 0.6)

    def fm(ctx):
        k = (ctx.c > 0.140) & (np.abs(ctx.z - zt - 0.9) < 0.75) & (np.abs(ctx.a - 0.5) < 0.095)
        out = np.where(k[:, None], np.array((74, 104, 134), float), np.where((ctx.n[:, 2] > 0.3)[:, None], np.array((148, 152, 154), float), np.array((240, 238, 228), float)))
        return np.where((k & (np.abs(ctx.z - zt - 0.9) < 0.35) & (np.mod(ctx.a, 0.022) < 0.014))[:, None], np.array((240, 240, 236), float), out)
    return nocut(S + [Solid(front, mat=fm, part=side(tile))] + [box(tile, (0.5 + s * 0.095 - 0.012, 0.118, 0.4), (0.5 + s * 0.095 + 0.012, 0.142, zt), (240, 238, 228)) for s in (-1, 1)])


def pink_box(tile):
    """The upright thin-walled concrete box south of Cheb: old pink, the inner corners rounded, a pink concrete bench (photos Dolní Lipina (Lipová), autobusová zastávka 2020; Palič (2016) 08)"""
    b0, b1, P_ = 0.39, 0.75, (222, 168, 164)
    if not inside(tile, b0, b1):
        return []
    H, t, r = 11.6, 1.05, 2.2                                      # world px: height of the box, its walls, the rounding inside

    def mat(ctx):
        out = noisy(P_, ctx, 8)
        inner = (ctx.c < 0.110) & (ctx.c > 0.004) & (ctx.a > b0 + 0.014) & (ctx.a < b1 - 0.014) & (ctx.z < H - 1.0)
        return np.where(inner[:, None], out - (46 if tile.near else 40), np.where((ctx.z < 1.0)[:, None], out - 30, out))

    def shell(p):
        out = sd_box(p, (b0, 0.0, 0), (b1, 0.116, H))
        x, z = np.abs(p[0] - (b0 + b1) / 2 * TW), p[2] - H * ZW / 2
        hx, hz = (b1 - b0) / 2 * TW - t - r, H * ZW / 2 - t * 1.4 - r
        q = np.hypot(np.maximum(x - hx, 0), np.maximum(np.abs(z) - hz, 0)) + np.minimum(np.maximum(x - hx, np.abs(z) - hz), 0) - r
        return np.maximum(out, -np.maximum(q, 0.016 * TW - p[1]))
    return nocut([patch(tile, b0 - 0.02, b1 + 0.02, (176, 172, 166)), Solid(shell, mat=mat, part=side(tile)), box(tile, (b0 + 0.02, 0.014, 2.6), (b1 - 0.02, 0.044, 3.4), (206, 150, 146))])


NEJ = (146, 42, 46)


def nejdek(tile):
    """Nejdek: a small shelter of dark red steel, the posts bend outwards at the top, two wide flat white arches with a thin dark red edge, clear glass at the back, a bench of brown slats (compared with the street view of July 2021 by session IDPK)"""
    b0, b1, z0 = 0.34, 0.76, 10.0
    if not inside(tile, b0, b1):
        return []
    w = (b1 - b0) / 2

    def arch(p):
        a, z = p[0] / TW, p[2] / ZW
        u = np.mod(a - b0, w) / w
        t = z0 + 1.9 * np.sqrt(np.clip(1 - ((u - 0.5) / 0.62) ** 2, 0, 1)) - 0.9
        return np.maximum(np.maximum(np.maximum((b0 - 0.010 - a) * TW, (a - b1 - 0.010) * TW), np.maximum(-0.002 * TW - p[1], p[1] - EDGE * TW)), np.maximum(t - z, z - t - 0.75) * ZW * 0.8)
    S = [Solid(arch, mat=lambda ctx: np.where(((ctx.c > EDGE - 0.007) | (ctx.c < 0.006) | (np.minimum(np.mod(ctx.a - b0, w), w - np.mod(ctx.a - b0, w)) < 0.006))[:, None], np.array(NEJ, float), noisy((242, 242, 238), ctx, 3)), part=side(tile)), box(tile, (b0, 0.016, 1.2), (b1, 0.020, z0 - 0.4), (194, 210, 212), glass=0.62)]
    for a in (b0, b0 + w, b1):
        S += [box(tile, (a - 0.0055, 0.012, 0.4), (a + 0.0055, 0.024, z0), NEJ), box(tile, (a - 0.0055, 0.092, 0.4), (a + 0.0055, 0.103, 7.6), NEJ), Solid(lambda p, a=a: sd_capsule(p, (a, 0.098, 7.4), (a, EDGE - 0.004, z0 + 0.2), 0.42), NEJ, side(tile), snow=False)]
    return nocut(S + [box(tile, (b0 + 0.05, 0.034, z), (b1 - 0.05, y, z + 0.5), (122, 78, 56)) for z, y in ((2.6, 0.062), (4.2, 0.038))])


TOWN = {"cheb": (lambda t: signs.post(t, "cheb"), {"sign": None, "yellow": waves}), "mlazne": (lambda t: signs.post(t, "mlazne"), {"sign": None, "glass": tinted(dark_glass, {DARK_GREEN: (150, 156, 160)})})}
MODELS = {"kvb_trznice": signs.signed(low_roof(trznice, (186, 188, 188), 13.0), "number", _1=(60, 96, 176)), "kvb_umbrella": signs.signed(low_roof(umbrella, (216, 218, 200), 10.0, 0.04), "kv_number"), "kvb_bent": signs.signed(low_roof(bent, (196, 172, 112), 9.6), "kv_number"),
          "kvb_horni": signs.signed(road(horni), "dpkv_led"), "kvb_cheb": signs.signed(low_roof(cheb_kerb, (110, 176, 214), 12.0), "cheb_stand"), "kvb_cheb_island": low_roof(cheb_island, (176, 90, 100), 12.0), "kvb_sokolov": signs.signed(road(sokolov), "sokolov"),
          "kvb_lazne": low_roof(lazne_wave, (232, 236, 238), 10.6), "kvb_as": signs.signed(low_roof(as_roof(False), (204, 206, 204), 11.5), "idok"), "kvb_as_clock": low_roof(as_roof(True), (204, 206, 204), 11.5), "kvb_kynsperk": signs.signed(low_roof(kynsperk, (220, 226, 222), 11.0), "idok"),
          "kvb_habartov": signs.signed(low_roof(habartov, (104, 100, 98)), "idok"), "kvb_touzim": signs.signed(road(touzim), "idok"), "kvb_kraslice": signs.signed(road(kraslice, lights=False), "idok")}
for _x in (False, True):
    _e = "_bs" if _x else ""
    MODELS[f"kvb_nejdek{_e}"] = village(idok, nejdek, "paving", _x)
    MODELS[f"kvb_sady{_e}"] = village(idok, sady, "paving", _x)
    MODELS[f"kvb_pink{_e}"] = village(idok, pink_box, "verge", _x)
    for _k, (_s, _q) in TOWN.items():
        for _n, _f in _q.items():
            MODELS[f"kvb_{_k}_{_n}{_e}"] = village(_s, _f, "paving", _x)

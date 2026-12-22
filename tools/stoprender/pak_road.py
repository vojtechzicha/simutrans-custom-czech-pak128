"""Road stops of the Pardubický kraj (group StationsPAK, road): the everyday stops of the
Pardubice transit company (DPMP) and of Česká Třebová, the Pardubice terminals and the bus
stations of the kraj, on the frame and helpers of bus.py.

After the photographs named per model (Wikimedia Commons), looked at on 2026-12-22; the choice and
the facts are the Pardubický timetable session's list of the same day (stops_town.md). As in bus.py
an object is drawn for one kerb: L the far one (north or west of the road), P the near one; `both`
makes one object of the two.
"""
from __future__ import annotations

import numpy as np

import bus
from bus import EDGE, KERB, SIGN_C, every, setts, stop_marking
from core import Solid, TW, ZW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side

PAVE_Z = 0.9                       # an ordinary pavement, not a raised stand platform
BLUE, SIGNW, INK = (30, 84, 172), (242, 242, 240), (34, 34, 38)
DP_GREEN, DP_RED = (38, 78, 60), (196, 40, 48)
BIN_GREEN = (66, 168, 78)


def nocut(solids):
    """signs are never glazed (core.rooflights)"""
    for s in solids:
        s.nocut = True
    return solids


def both(model):
    """one object with the same stand on both kerbs"""
    def m(tile):
        S = model(tile)
        return S + mirrored(S, part="front")
    m.road = True
    lights = getattr(model, "rooflights", None)
    if lights is not None:
        m.rooflights = lights
    return m


def road(model, lights=True):
    model.road = True
    if lights:
        model.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0}
    return model


# ----------------------------------------------------------------- shared pieces
def pavement(tile, base=(168, 166, 162), strip=(178, 82, 70)):
    """grey paving behind a high light kerb, the strip of red knobbed tiles along it"""
    a0, a1 = ends(tile, 0.0)

    def mat(ctx):
        out = noisy(base, ctx, 9)
        j = (np.mod(ctx.a, 0.028) < 0.004) | (np.mod(ctx.c, 0.028) < 0.004)
        out = np.where(j[:, None], out - 14, out)
        if strip is not None:
            s = (ctx.c > KERB - 0.034) & (ctx.c < KERB - 0.014)
            out = np.where(s[:, None], noisy(strip, ctx, 12), out)
        return np.where((ctx.c > KERB - 0.012)[:, None], np.array((206, 204, 196), float), out)
    return Solid(lambda p: sd_box(p, (a0, -0.01, -1), (a1, KERB, PAVE_Z)), mat=mat, part=side(tile))


def square(ctx, out, a, z, r=1.4, w=0.026, vehicle=1):
    """the blue stop square with the white field and the black vehicle"""
    on = (np.abs(ctx.a - a) < w) & (np.abs(ctx.z - z) < r)
    out = np.where(on[:, None], np.array(BLUE, float), out)
    field = (np.abs(ctx.a - a) < w * 0.66) & (np.abs(ctx.z - z) < r * 0.66)
    out = np.where(field[:, None], np.array(SIGNW, float), out)
    return np.where((field & (np.abs(ctx.z - z) < r * 0.24) & (np.abs(ctx.a - a) < w * 0.52))[:, None], np.array(INK, float), out)


def litter(tile, a, c=0.146, color=BIN_GREEN, z=1.4):
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    sp = side(tile)
    return [Solid(lambda p: sd_box(p, (a - 0.014, c - 0.010, PAVE_Z + z), (a + 0.014, c + 0.010, PAVE_Z + z + 2.6)), color, part=sp),
            Solid(lambda p: sd_box(p, (a - 0.015, c - 0.011, PAVE_Z + z + 2.0), (a + 0.015, c + 0.011, PAVE_Z + z + 2.5)),
                  tuple(int(v * 0.55) for v in color), part=sp, snow=False)]


# ----------------------------------------------------------------- DPMP
def dpmp_post(tile, a=0.16, c=SIGN_C):
    """no. 2, the sign on a thin grey tube: the blue square with the vehicle, the white plate with the
    black frame, a small timetable sheet, the bright green bin on the same pole (photos Černá za
    Bory, Na Vsi; Výzkumný ústav)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    sp, hw = side(tile), 0.030

    def head(ctx):
        out = np.tile(np.array(BLUE, float), (ctx.z.size, 1))
        out = np.where(((np.abs(ctx.a - a) > hw - 0.003) | (np.abs(ctx.z - 11.9) > 1.55))[:, None], np.array(SIGNW, float), out)
        return square(ctx, out, a, 11.9, 1.45, hw - 0.003)

    def plate(ctx):
        out = np.tile(np.array(SIGNW, float), (ctx.z.size, 1))
        out = np.where(((np.abs(ctx.a - a) > hw - 0.003) | (np.abs(ctx.z - 9.0) > 0.75))[:, None], np.array(INK, float), out)
        text = (np.abs(ctx.z - 9.2) < 0.28) & (np.abs(ctx.a - a) < hw * 0.7) & (np.mod(ctx.a, 0.010) < 0.007)
        return np.where(text[:, None], np.array(INK, float), out)
    S = [Solid(lambda p: sd_box(p, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, 13.6)), (158, 162, 166), part=sp, snow=False),
         Solid(lambda p: sd_box(p, (a - hw, c - 0.006, 10.2), (a + hw, c + 0.008, 13.6)), mat=head, part=sp, snow=False),
         Solid(lambda p: sd_box(p, (a - hw, c - 0.006, 8.0), (a + hw, c + 0.008, 9.95)), mat=plate, part=sp, snow=False),
         Solid(lambda p: sd_box(p, (a - 0.013, c - 0.006, 5.0), (a + 0.013, c + 0.009, 7.4)), (232, 232, 226), part=sp, snow=False)]
    return nocut(S + litter(tile, a, c - 0.004))


def dpmp_board(tile, a=0.18, c=SIGN_C - 0.004):
    """no. 3, the panel post: two light grey posts with the stop square, the name plate, the red
    DPMP mark and the timetable case between them, open at the foot, a green bin beside it (photo U
    Kostelíčka)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a - 0.04 and a + 0.08 <= a1):
        return []
    sp, hw = side(tile), 0.032

    def mat(ctx):
        out = np.tile(np.array((206, 208, 210), float), (ctx.z.size, 1))
        out = square(ctx, out, a, 11.8, 1.35, hw - 0.006)
        near = np.abs(ctx.a - a) < hw - 0.007
        out = np.where((near & (np.abs(ctx.z - 9.6) < 0.55))[:, None], np.array(SIGNW, float), out)
        out = np.where((near & (np.abs(ctx.z - 9.7) < 0.2) & (np.mod(ctx.a, 0.010) < 0.007))[:, None], np.array(INK, float), out)
        out = np.where(((np.abs(ctx.a - a) < 0.014) & (np.abs(ctx.z - 8.3) < 0.42))[:, None], np.array(DP_RED, float), out)
        case = near & (ctx.z > 4.9) & (ctx.z < 7.6)
        out = np.where(case[:, None], np.array((228, 224, 212), float), out)
        return np.where((case & (np.mod(ctx.z, 0.6) < 0.22))[:, None], np.array((150, 146, 140), float), out)
    S = [Solid(lambda p: sd_box(p, (a - hw, c - 0.007, 3.4), (a + hw, c + 0.007, 13.4)), mat=mat, part=sp, snow=False)]
    for s in (-1, 1):
        S.append(Solid(lambda p, s=s: sd_box(p, (a + s * hw - 0.004, c - 0.008, 0), (a + s * hw + 0.004, c + 0.008, 13.8)), (188, 192, 196), part=sp, snow=False))
    return nocut(S + litter(tile, a + 0.075, c - 0.006, z=0.2))


DIGITS = {"1": (".#", "##", ".#", ".#", ".#"), "2": ("##", ".#", "##", "#.", "##"), "4": ("#.#", "#.#", "###", "..#", "..#")}


def pillar(tile, a=0.16, c=SIGN_C - 0.006, number="4"):
    """no. 4, the black slab of the terminals: the stop square on top, a glass case, the very large
    white stand number, vent slots at the foot (photos Vápenka, stanoviště 2; Terminál Univerzita,
    nástupiště 4)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    sp, hw = side(tile), 0.026
    pat = DIGITS[number]
    n = len(pat[0])

    def mat(ctx):
        out = np.tile(np.array((36, 36, 40), float), (ctx.z.size, 1))
        out = square(ctx, out, a, 11.2, 0.95, 0.017)
        glass = (np.abs(ctx.a - a) < 0.017) & (ctx.z > 7.6) & (ctx.z < 9.8)
        out = np.where(glass[:, None], np.array((214, 208, 172), float), out)
        col = np.clip(((ctx.a - a) / 0.030 + 0.5) * n, 0, n - 0.01).astype(int)
        row = np.clip((7.0 - ctx.z) / 3.4 * 5, 0, 4.99).astype(int)
        on = (np.abs(ctx.a - a) < 0.015) & (ctx.z > 3.6) & (ctx.z < 7.0)
        lut = np.array([[ch == "#" for ch in r] for r in pat])
        out = np.where((on & lut[row, col])[:, None], np.array((244, 244, 242), float), out)
        vent = (np.abs(ctx.a - a) < 0.018) & (np.abs(ctx.z - 1.6) < 0.3) & (np.mod(ctx.a, 0.008) < 0.005)
        return np.where(vent[:, None], np.array((96, 96, 100), float), out)
    return nocut([Solid(lambda p: sd_box(p, (a - hw, c - 0.010, 0), (a + hw, c + 0.010, 12.6)), mat=mat, part=sp, snow=False)])


def flag(tile, a=0.16, c=SIGN_C, dark=True):
    """no. 7, the flag sign: a high thin dark post, the blue square and the name plate fixed to one side
    (photos třída Míru, zastávka Třída Míru (02); Chrudim, zastávka před nádražím)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a and a + 0.07 <= a1):
        return []
    sp, plate = side(tile), (44, 46, 50) if dark else (34, 84, 168)

    def head(ctx):
        out = np.tile(np.array(SIGNW, float), (ctx.z.size, 1))
        return square(ctx, out, a + 0.033, 12.4, 1.5, 0.026)

    def name(ctx):
        out = np.tile(np.array(plate, float), (ctx.z.size, 1))
        on = (np.abs(ctx.z - 9.9) < 0.3) & (np.abs(ctx.a - a - 0.033) < 0.022) & (np.mod(ctx.a, 0.009) < 0.006)
        return np.where(on[:, None], np.array(SIGNW, float), out)
    return nocut([Solid(lambda p: sd_box(p, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, 14.4)), (44, 46, 50), part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (a + 0.005, c - 0.006, 10.8), (a + 0.062, c + 0.007, 14.2)), mat=head, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (a + 0.005, c - 0.006, 9.1), (a + 0.062, c + 0.007, 10.6)), mat=name, part=sp, snow=False)])


def arched_shelter(tile, frame, b0=0.30, bays=4, w=0.125, sheet=(212, 220, 218), poster=True, board=None, bench=(156, 116, 76), rail=None):
    """no. 1 and its relatives: a slim steel frame, glass back and sides, the roof a row of small barrel
    vaults side by side, each running from the back wall to the road, so the front edge is a wave of
    arcs; a plank bench, a timetable board, a poster case for an end wall"""
    a0, a1 = ends(tile, 0.02)
    b1 = b0 + bays * w
    if not (a0 <= b0 and b1 <= a1):
        return []
    sp, cb, cf, zt, h = side(tile), 0.026, 0.132, 9.8, 1.7
    S = []

    def arc(a):
        u = np.mod(a - b0, w) / w * 2 - 1
        return zt + h * np.sqrt(np.clip(1 - u ** 2, 0, 1))

    def vault(p, c0, c1, t0, t1):
        a, z = p[0] / TW, p[2] / ZW
        d = np.maximum(np.maximum(b0 * TW - p[0], p[0] - b1 * TW), np.maximum(c0 * TW - p[1], p[1] - c1 * TW))
        return np.maximum(d, np.maximum(arc(a) + t0 - z, z - arc(a) - t1) * ZW * 0.6)
    S.append(Solid(lambda p: vault(p, cb - 0.004, cf + 0.006, 0.0, 0.5), sheet, part=sp, glass=0.18))
    for c in (cb, cf):
        S.append(Solid(lambda p, c=c: vault(p, c - 0.005, c + 0.005, -0.4, 0.55), frame, part=sp, snow=False))
        S.append(Solid(lambda p, c=c: sd_box(p, (b0, c - 0.004, zt - 0.7), (b1, c + 0.004, zt)), frame, part=sp, snow=False))
        for k in range(bays + 1):
            a = b0 + k * w
            if c == cf and 0 < k < bays:
                continue                                    # open towards the road
            S.append(Solid(lambda p, a=a, c=c: sd_box(p, (a - 0.005, c - 0.005, PAVE_Z), (a + 0.005, c + 0.005, zt)), frame, part=sp, snow=False))
    for a in (b0, b1):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.004, cb, zt - 0.7), (a + 0.004, cf, zt)), frame, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0, cb - 0.002, PAVE_Z + 0.8), (b1, cb + 0.002, zt - 0.6)), (190, 210, 212), part=sp, glass=0.62, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0 - 0.002, cb, PAVE_Z + 0.8), (b0 + 0.002, cf, zt - 0.6)), (190, 210, 212), part=sp, glass=0.62, snow=False))
    if rail is not None:
        S.append(Solid(lambda p: sd_box(p, (b0, cb + 0.002, 4.6), (b1, cb + 0.007, 5.3)), rail, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0 + 0.05, cb + 0.008, 2.6), (b1 - 0.06, cb + 0.034, 3.2)), bench, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0 + 1.4 * w, cb + 0.003, 5.8), (b0 + 2.2 * w, cb + 0.008, 8.6)), (238, 238, 234), part=sp, snow=False))
    if poster:
        def ad(ctx):
            out = np.tile(np.array((150, 154, 158), float), (ctx.z.size, 1))
            pic = (ctx.z > 2.2) & (ctx.z < 8.4) & (ctx.c > cb + 0.012) & (ctx.c < cf - 0.012) & (np.abs(ctx.n[:, 0]) > 0.6)
            out = np.where(pic[:, None], np.array((52, 74, 112), float), out)
            return np.where((pic & (np.abs(ctx.z - 6.6) < 0.8))[:, None], np.array((224, 186, 74), float), out)
        S.append(Solid(lambda p: sd_box(p, (b1 - 0.006, cb, 1.6), (b1 + 0.008, cf, 9.0)), mat=ad, part=sp, snow=False))
    else:
        S.append(Solid(lambda p: sd_box(p, (b1 - 0.002, cb, PAVE_Z + 0.8), (b1 + 0.002, cf, zt - 0.6)), (190, 210, 212), part=sp, glass=0.62, snow=False))
    if board is not None:
        m0, m1 = (b0 + b1) / 2 - 0.11, (b0 + b1) / 2 + 0.11

        def name(ctx):
            out = np.tile(np.array((246, 246, 244), float), (ctx.z.size, 1))
            edge = (ctx.a < m0 + 0.004) | (ctx.a > m1 - 0.004) | (np.abs(ctx.z - 13.4) > 1.0)
            text = (np.abs(ctx.z - 13.4) < 0.45) & (ctx.a > m0 + 0.055) & (ctx.a < m1 - 0.02) & (np.mod(ctx.a, 0.015) < 0.010)
            out = np.where((text | edge)[:, None], np.array(INK, float), out)
            arms = (np.abs(ctx.a - m0 - 0.026) < 0.012) & (np.abs(ctx.z - 13.4) < 0.75)
            return np.where(arms[:, None], np.array(board, float), out)
        S.append(Solid(lambda p: sd_box(p, (m0, cf - 0.006, 12.1), (m1, cf + 0.004, 14.7)), mat=name, part=sp, snow=False))
    return nocut(S)


@road
def dpmp_shelter(tile):
    """The standard shelter of Pardubice, dark green with four arched bays, and the sign no. 2 (photos
    Zborovské náměstí; Bezdíčkova se sněhem; Dašice, zastávka náměstí 2); the bay of granite setts"""
    return [pavement(tile), setts(tile)] + arched_shelter(tile, DP_GREEN) + dpmp_post(tile)


@road
def dpmp_sign(tile):
    """The plain stop: sign no. 2 and a bench"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [pavement(tile), setts(tile)] + dpmp_post(tile, 0.30)
    if a0 <= 0.44 and 0.62 <= a1:
        S.append(Solid(lambda p: sd_box(p, (0.45, 0.050, 2.4), (0.61, 0.078, 3.0)), (134, 84, 66), part=sp))
        S.append(Solid(lambda p: sd_box(p, (0.45, 0.046, 3.4), (0.61, 0.052, 5.0)), (134, 84, 66), part=sp))
        for a in (0.465, 0.595):
            S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.004, 0.046, PAVE_Z), (a + 0.004, 0.078, 2.4)), (52, 54, 58), part=sp, snow=False))
    return S


@road
def dpmp_panel(tile):
    """The panel post of the narrower streets"""
    return [pavement(tile), setts(tile)] + dpmp_board(tile, 0.34)


@road
def dpmp_pillar(tile):
    """The black pillar alone"""
    return [pavement(tile), setts(tile)] + pillar(tile, 0.34, number="2")


@road
def trebova_shelter(tile):
    """no. 5, Česká Třebová: the black relative with three bays, a wooden back rail and the white name
    board with the red town arms on its roof, the round regional sign beside it (photos Na Zámostí;
    Tesco)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    S = [pavement(tile, strip=None), setts(tile)]
    S += arched_shelter(tile, (52, 48, 46), b0=0.32, bays=3, w=0.155, sheet=(206, 210, 206), poster=False, board=(178, 36, 44),
                        bench=(142, 92, 58), rail=(142, 92, 58))
    a, c = 0.18, SIGN_C
    if a0 <= a <= a1:
        blue = (40, 92, 172)

        def head(ctx):
            d = np.hypot((ctx.a - a) * TW, (ctx.z - 11.6) * ZW)
            out = np.where((d > 2.9)[:, None], np.array(blue, float), np.array(SIGNW, float))
            return np.where(((np.abs(ctx.z - 11.9) < 0.4) & (d < 2.2))[:, None], np.array(INK, float), out)

        def disc(p):
            return np.maximum(np.hypot(p[0] - a * TW, p[2] - 11.6 * ZW) - 3.6, np.abs(p[1] - c * TW) - 0.55)
        S += nocut([Solid(lambda p: sd_box(p, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, 10.4)), blue, part=sp, snow=False),
                    Solid(disc, mat=head, part=sp, snow=False),
                    Solid(lambda p: sd_box(p, (a - 0.016, c - 0.007, 6.2), (a + 0.016, c + 0.008, 9.0)), (232, 232, 228), part=sp, snow=False)])
        S += litter(tile, 0.255, 0.100, (44, 72, 56), z=0.0)
    return S


@road
def mir_shelter(tile):
    """no. 6, the black shelter of Třída Míru and Vápenka: square black posts, a thin flat roof with black
    cross-beams and glass between them reaching forward and rising to the road, glass back, a low
    bench, with the flag sign (photos Vápenka s lávkou; třída Míru, U Grandu)"""
    sp, black = side(tile), (44, 46, 50)
    a0, a1 = ends(tile, 0.02)
    b0, b1 = 0.34, 0.82
    S = [pavement(tile, (186, 184, 180), None), setts(tile, color=(150, 146, 140))] + flag(tile, 0.18)
    if not (a0 <= b0 and b1 <= a1):
        return S

    def rz(c):
        return 9.8 + 9.0 * (c - 0.03)
    S.append(Solid(lambda p: sd_profile(p, b0, b1, 0.024, EDGE, rz, 0.5), (190, 204, 208), part=sp, glass=0.35))
    for k in range(9):
        a = b0 + (b1 - b0) * k / 8
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.024, EDGE + 0.002, lambda c: rz(c) - 0.3, 1.0), black, part=sp, snow=False))
    for c in (0.028, EDGE - 0.004):
        S.append(Solid(lambda p, c=c: sd_profile(p, b0 - 0.004, b1 + 0.004, c - 0.006, c + 0.006, lambda q: rz(q) - 0.3, 1.1), black, part=sp, snow=False))
    for k in range(4):
        a = b0 + (b1 - b0) * k / 3
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.007, 0.022, PAVE_Z), (a + 0.007, 0.036, 9.8)), black, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0, 0.027, 1.8), (b1, 0.031, 9.4)), (196, 212, 214), part=sp, glass=0.62, snow=False))
    S.append(Solid(lambda p: sd_box(p, (b0 + 0.08, 0.040, 2.2), (b1 - 0.10, 0.070, 2.9)), black, part=sp, snow=False))
    return nocut(S)


@road
def flag_dark(tile):
    """The flag sign with the dark plate (Třída Míru, U Grandu)"""
    return [pavement(tile, (186, 184, 180), None), setts(tile, color=(150, 146, 140))] + flag(tile, 0.34)


@road
def flag_blue(tile):
    """The flag sign with the blue plate (Chrudim, Dopravní terminál; Jevíčko)"""
    return [pavement(tile, (176, 172, 164), None), setts(tile)] + flag(tile, 0.34, dark=False)


# ----------------------------------------------------------------- the Pardubice terminals
def pointed_roof(tile, edge, panel, z=14.4, dip=1.6, cb=0.0, thick=1.1):
    """The flat wide roof of the terminals: light panels sloping down to the middle of the island, a sharp
    dark edge, both ends running out to a tilted point"""
    sp = side(tile)

    def end(c):
        t = np.clip(c / EDGE, 0, 1)
        lo = 0.02 + 0.13 * (1 - t) if tile.end_a0 else -0.01
        hi = 0.98 - 0.13 * (1 - t) if tile.end_a1 else 1.01
        return lo, hi

    def fn(p, c0=cb, c1=EDGE, up=None):
        a, c, zz = p[0] / TW, p[1] / TW, p[2] / ZW
        lo, hi = end(c)
        d = np.maximum(np.maximum(lo - a, a - hi) * TW * 0.7, np.maximum(c0 * TW - p[1], p[1] - c1 * TW))
        zu = z + dip * np.clip(c / EDGE, 0, 1)
        return np.maximum(d, np.maximum(zu - zz, zz - (z + dip + thick)) * ZW * 0.8)

    def mat(ctx):
        up = ctx.n[:, 2] > 0.5
        out = np.where(up[:, None], noisy((132, 136, 140), ctx, 6), noisy(panel, ctx, 4))
        j = (np.mod(ctx.a, 0.083) < 0.004) & ~up
        out = np.where(j[:, None], out - 24, out)
        lo, hi = end(ctx.c)
        rim = (ctx.c > EDGE - 0.010) | ((np.abs(ctx.a - lo) < 0.014) & bool(tile.end_a0)) | ((np.abs(ctx.a - hi) < 0.014) & bool(tile.end_a1))
        return np.where((rim & (ctx.z > z + dip * 0.6))[:, None], np.array(edge, float), out)
    return [Solid(fn, mat=mat, part=sp)]


def blocks(tile, items):
    """walls under the roof: (a0, a1, c0, c1, z1, material or colour)"""
    sp = side(tile)
    e0, e1 = ends(tile, 0.02)
    S = []
    for a0, a1, c0, c1, z1, m in items:
        if e0 <= a0 and a1 <= e1:
            q = dict(mat=m) if callable(m) else dict(color=m)
            S.append(Solid(lambda p, a0=a0, a1=a1, c0=c0, c1=c1, z1=z1: sd_box(p, (a0, c0, bus.PLAT_Z), (a1, c1, z1)), part=sp, snow=False, **q))
    return S


def concrete(ctx):
    out = noisy((176, 172, 160), ctx, 12)
    return np.where((np.mod(ctx.z, 3.6) < 0.25)[:, None], out - 14, out)


@road
def terminal_a(tile):
    """Pardubice hl.n., Terminál A (2017): the roof with the tilted pointed ends and a dark grey-blue edge on
    raw concrete wall blocks, one with a red panel, dark benches, black pillars (photos Renault Citybus
    - 161; 32Tr SOR na Hlavním nádraží v Pardubicích (2), (3))"""
    def red(ctx):
        return np.where((np.abs(ctx.a - 0.665) < 0.045)[:, None], noisy((190, 44, 40), ctx, 6), concrete(ctx))
    S = [bus.platform(tile, (156, 154, 150), (176, 90, 76), joints=0.03), setts(tile, color=(128, 126, 122))]
    S += pointed_roof(tile, (58, 74, 96), (206, 204, 198))
    S += blocks(tile, [(0.40, 0.80, 0.0, 0.060, 14.9, red), (0.10, 0.30, 0.030, 0.062, 3.6, (58, 58, 62))])
    return S + pillar(tile, 0.20, number="4")


@road
def terminal_b(tile):
    """Pardubice hl.n., Terminál B (2023), the regional bus station: the sister of Terminál A with walls of
    strong blue panels between the concrete blocks and very large white numbers on the pillars"""
    def wall(ctx):
        blue = (np.mod(ctx.a, 0.50) > 0.16)
        out = np.where(blue[:, None], noisy((34, 92, 178), ctx, 5), concrete(ctx))
        return np.where((blue & (np.mod(ctx.a, 0.056) < 0.005))[:, None], out - 26, out)
    S = [bus.platform(tile, (166, 164, 160), (176, 90, 76), joints=0.03), stop_marking(tile, (226, 226, 220))]
    S += pointed_roof(tile, (64, 68, 74), (212, 212, 208))
    S += blocks(tile, [(0.30, 0.92, 0.0, 0.056, 14.9, wall), (0.06, 0.24, 0.030, 0.062, 3.6, (150, 152, 154))])
    return S + pillar(tile, 0.20, number="1")


@road
def univerzita(tile):
    """Terminál Univerzita (2023): the thin roof with sharp tilted ends on slim black posts, low concrete
    walls with wooden seats, sand-yellow blocks with the screens, pillars with very large numbers (photos
    nástupiště 1 a 3; linkový autobus; nástupiště 4)"""
    sp = side(tile)

    def seat(ctx):
        up = ctx.z > 3.4
        return np.where(up[:, None], noisy((166, 104, 66), ctx, 9), concrete(ctx))

    def yellow(ctx):
        out = noisy((212, 180, 104), ctx, 7)
        scr = (np.abs(ctx.a - 0.50) < 0.030) & (ctx.z > 6.0) & (ctx.z < 9.6)
        return np.where(scr[:, None], np.array((40, 44, 50), float), out)
    S = [bus.platform(tile, (178, 176, 172), (176, 82, 70), joints=0.03), setts(tile)]
    S += pointed_roof(tile, (62, 66, 72), (214, 212, 206), z=14.0, dip=1.4, thick=0.9)
    for a in every(tile, 1 / 4, 1 / 8):
        for c in (0.020, 0.122):
            S.append(Solid(lambda p, a=a, c=c: sd_box(p, (a - 0.006, c - 0.006, bus.PLAT_Z), (a + 0.006, c + 0.006, 15.0)), (40, 40, 44), part=sp, snow=False))
    S += blocks(tile, [(0.45, 0.55, 0.030, 0.070, 11.2, yellow), (0.62, 0.92, 0.030, 0.066, 3.9, seat), (0.24, 0.40, 0.030, 0.066, 3.9, seat)])
    return S + pillar(tile, 0.17, number="4")


# ----------------------------------------------------------------- the bus stations
def vz(z0, rise):
    return lambda c: z0 + rise * np.clip(c / EDGE, 0, 1)


def wing(tile, fn, mat, t=0.8, glass=0.0, c0=0.0):
    a0, a1 = ends(tile, 0.02)
    return Solid(lambda p: sd_profile(p, a0, a1, c0, EDGE, fn, t), mat=mat if callable(mat) else None, color=mat if not callable(mat) else (200, 200, 200),
                 part=side(tile), glass=glass)


def chrudim_bus(tile):
    """Chrudim, the bus station: butterfly roofs of cream-brown sheet on dark green steel posts with arched arms,
    a white stand number on the post, light green tube railings, bays of granite setts (photos Chrudim
    … k autobusovému a vlakovému nádraží 110, 120)"""
    green, lime = (52, 88, 72), (150, 190, 130)
    sp, rz = side(tile), vz(12.6, 3.6)
    a0, a1 = ends(tile, 0.02)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.3
        out = np.where(up[:, None], noisy((172, 160, 138), ctx, 6), noisy((214, 200, 172), ctx, 6))
        return np.where((np.mod(ctx.a, 0.03) < 0.010)[:, None], out - 16, out)
    S = [bus.platform(tile, (150, 144, 136), joints=0.03), setts(tile), wing(tile, rz, sheet),
         Solid(lambda p: sd_box(p, (a0, EDGE - 0.008, 15.6), (a1, EDGE, 17.4)), (210, 198, 172), part=sp)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.011, 0.0, bus.PLAT_Z), (a + 0.011, 0.018, 12.8)), green, part=sp))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.008, a + 0.008, 0.0, EDGE - 0.01, lambda c: rz(c) - 1.3, 1.3), green, part=sp))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.012, 9.0), (a, 0.080, 13.6), 0.6), green, part=sp))
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.016, 0.018, 8.2), (a + 0.016, 0.024, 10.4)), SIGNW, part=sp, snow=False))
    for z in (4.0, 5.8):
        S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.004, z - 0.25), (a1, 0.010, z + 0.25)), lime, part=sp, snow=False))
    return S + bus.furniture(tile, bench=(150, 118, 86))


def chrudim_terminal(tile):
    """Chrudim, Dopravní terminál (2020): the inclined glass roof on an open lattice of light grey tubes and thick
    round white columns, the flag sign with the blue plate, a cobbled bay with white markings (photos zastávka
    dopravní terminál; zastávka před nádražím)"""
    grey, sp, rz = (190, 196, 200), side(tile), vz(13.2, 3.8)
    a0, a1 = ends(tile, 0.02)
    S = [bus.platform(tile, (166, 160, 152), joints=0.03), setts(tile), stop_marking(tile, (222, 222, 216)),
         wing(tile, lambda c: rz(c) + 1.6, (196, 216, 220), 0.5, 0.45)]

    def lattice(p):
        """a flat space truss: bars along both diagonals under the glass"""
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        u, v = np.mod(a + c, 0.07), np.mod(a - c, 0.07)
        bars = (np.minimum(np.minimum(u, 0.07 - u), np.minimum(v, 0.07 - v)) * TW) - 0.32
        d = np.maximum(np.maximum(a0 * TW - p[0], p[0] - a1 * TW), np.maximum(-p[1], p[1] - EDGE * TW))
        return np.maximum(np.maximum(d, bars), np.maximum(rz(c) - z, z - rz(c) - 1.4) * ZW * 0.8)
    S.append(Solid(lattice, grey, part=sp, snow=False))
    S.append(Solid(lambda p: sd_box(p, (a0, EDGE - 0.007, 16.8), (a1, EDGE, 18.8)), grey, part=sp, snow=False))
    for a in every(tile, 1, 1 / 2):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.055, 0.028, bus.PLAT_Z, 14.4), (238, 238, 234), part=sp))
    return S + flag(tile, 0.16, dark=False) + bus.furniture(tile, bench=(64, 60, 58))


def litomysl(tile):
    """Litomyšl (2008): along the brick-red building with large dark glazed fronts a flat roof of light natural
    timber, slightly tilted up, on square wooden posts, round holes in it, blue number signs (photos Autobusové
    nádraží Litomyšl 1, 2)"""
    wood, sp, rz = (206, 156, 96), side(tile), vz(12.4, 2.6)
    a0, a1 = ends(tile, 0.02)

    def boards(ctx):
        out = noisy(wood, ctx, 12)
        up = ctx.n[:, 2] > 0.5
        out = np.where((np.mod(ctx.a, 0.05) < 0.010)[:, None], out - 30, out)
        return np.where(up[:, None], noisy((168, 160, 148), ctx, 7), out)

    def front(ctx):
        out = noisy((160, 72, 56), ctx, 8)
        g = (np.mod(ctx.a, 0.25) > 0.045) & (ctx.z < 9.4) & (ctx.c > 0.02)
        out = np.where(g[:, None], np.array((58, 68, 76), float), out)
        out = np.where((g & (np.mod(ctx.a, 0.05) < 0.005))[:, None], np.array((104, 112, 118), float), out)
        back = (ctx.c < 0.004) & (ctx.z > 7.0) & (ctx.z < 10.4) & (np.mod(ctx.a, 1 / 6) > 0.055)
        return np.where(back[:, None], np.array((74, 84, 92), float), out)
    roof = wing(tile, rz, boards, 1.0, c0=0.030)
    base = roof.fn

    def holed(p):
        a = np.mod(p[0] / TW, 0.25) - 0.125
        return np.maximum(base(p), 0.026 * TW - np.hypot(a * TW, p[1] - 0.092 * TW))
    roof.fn = holed
    S = [bus.platform(tile, (164, 160, 154), joints=0.03), stop_marking(tile, (226, 226, 220)), roof,
         Solid(lambda p: sd_box(p, (a0, 0.0, bus.PLAT_Z), (a1, 0.032, 13.6)), mat=front, part=sp),
         Solid(lambda p: sd_box(p, (a0, EDGE - 0.012, 14.0), (a1, EDGE, 16.0)), wood, part=sp)]
    for a in every(tile, 1 / 4, 1 / 8):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.013, 0.112, bus.PLAT_Z), (a + 0.013, 0.134, 14.6)), wood, part=sp))
    a = 0.25
    if a0 <= a <= a1:
        S += nocut([Solid(lambda p: sd_box(p, (a - 0.006, SIGN_C - 0.005, 0), (a + 0.006, SIGN_C + 0.005, 8.4)), (44, 48, 54), part=sp, snow=False),
                    Solid(lambda p: sd_box(p, (a - 0.020, SIGN_C - 0.006, 8.4), (a + 0.020, SIGN_C + 0.007, 11.6)), (36, 92, 176), part=sp, snow=False)])
    return S


def _trebova_terminal(glass_col, alpha, rise):
    def model(tile):
        """Česká Třebová, Terminál Jana Pernera (2010): the V roof on one row of grey posts, one wing of turquoise
        glass, the other of clear glass on a grey steel grid (photos autobusové nádraží (3); náměstí Jana Pernera,
        fontána a nádraží)"""
        grey, sp, rz = (132, 140, 146), side(tile), vz(17.2 - rise, rise)
        a0, a1 = ends(tile, 0.02)
        S = [bus.platform(tile, (164, 162, 158), joints=0.03), setts(tile), stop_marking(tile, (226, 226, 220)),
             wing(tile, rz, glass_col, 0.6, alpha)]
        for c in (0.030, 0.066, 0.102, EDGE - 0.005):
            S.append(Solid(lambda p, c=c: sd_box(p, (a0, c - 0.004, float(rz(c)) - 0.8), (a1, c + 0.004, float(rz(c)))), grey, part=sp, snow=False))
        for a in every(tile, 1 / 6, 1 / 12):
            S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.004, a + 0.004, 0.0, EDGE, lambda c: rz(c) - 0.8, 0.9), grey, part=sp, snow=False))
        for a in every(tile, 1 / 3, 1 / 6):
            S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.012, 0.0, bus.PLAT_Z), (a + 0.012, 0.016, 17.6 - rise)), (160, 166, 170), part=sp))
        S.append(Solid(lambda p: sd_box(p, (a0, EDGE - 0.006, 16.2), (a1, EDGE, 18.4)), (176, 184, 188), part=sp, snow=False))
        return S + bus.furniture(tile, bench=(96, 100, 104))
    return model


# the wing over the far kerb rises less, or the camera would see only its edge
trebova_terminal_l = _trebova_terminal((186, 206, 210), 0.30, 1.4)
trebova_terminal_p = _trebova_terminal((30, 132, 164), 0.22, 5.0)


def hlinsko_bus(tile):
    """Hlinsko (2019): one large flat roof with a thin dark edge, light brown wooden slats underneath, on anthracite
    posts, boxes clad in anthracite ribbed sheet with large light letters, brown benches (photo Autobusové
    nádraží v Hlinsku)"""
    anth, sp = (66, 70, 74), side(tile)
    a0, a1 = ends(tile, 0.02)

    def roof(ctx):
        up = ctx.n[:, 2] > 0.5
        out = np.where(up[:, None], noisy((122, 120, 116), ctx, 6), noisy((188, 138, 92), ctx, 9))
        return np.where(((ctx.c > EDGE - 0.010) & (ctx.z > 15.0))[:, None], np.array((58, 54, 52), float), out)

    def box_(ctx):
        out = noisy(anth, ctx, 4)
        out = np.where((np.mod(ctx.a, 0.018) < 0.006)[:, None], out - 16, out)
        t = (np.abs(ctx.z - 10.8) < 0.9) & (np.abs(ctx.a - 0.62) < 0.13) & (np.mod(ctx.a, 0.022) < 0.014)
        return np.where(t[:, None], np.array((226, 220, 204), float), out)
    S = [bus.platform(tile, (190, 186, 180), joints=0.03), stop_marking(tile, (226, 226, 220)),
         Solid(lambda p: sd_box(p, (a0, 0.0, 14.4), (a1, EDGE, 16.0)), mat=roof, part=sp)]
    S += blocks(tile, [(0.40, 0.84, 0.0, 0.056, 14.4, box_)])
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.007, 0.112, bus.PLAT_Z), (a + 0.007, 0.126, 14.4)), anth, part=sp, snow=False))
    return S + flag(tile, 0.14) + bus.furniture(tile, bench=(140, 92, 60))


def _hermanuv(wall):
    def model(tile):
        """Heřmanův Městec (2023): a long low roof of raw light concrete on thick round columns, the plate bent up at
        its edge, on one side a building clad in rust-brown panels (photo autobusové nádraží)"""
        sp = side(tile)
        a0, a1 = ends(tile, 0.02)

        def rz(c):
            return 12.8 + 2.4 * np.clip((c - 0.085) / 0.057, 0, 1)

        def conc(ctx):
            out = noisy((190, 188, 180), ctx, 9)
            return np.where((np.mod(ctx.a, 0.25) < 0.006)[:, None], out - 24, out)

        def rust(ctx):
            out = noisy((136, 78, 54), ctx, 10)
            out = np.where((np.mod(ctx.a, 0.062) < 0.005)[:, None], out - 24, out)
            g = (np.abs(ctx.a - 0.70) < 0.10) & (ctx.z < 10.6)
            return np.where(g[:, None], np.array((72, 82, 90), float), out)
        S = [bus.platform(tile, (182, 178, 172), joints=0.03), stop_marking(tile, (226, 226, 220)),
             Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, rz, 1.6), mat=conc, part=sp)]
        if wall:
            S += blocks(tile, [(0.10, 0.92, 0.0, 0.050, 12.9, rust)])
        for a in every(tile, 1 / 2, 1 / 4):
            S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, 0.082, 0.022, bus.PLAT_Z, 13.0), mat=conc, part=sp))
        return S + bus.furniture(tile, bench=(118, 122, 126)) + bus_post(tile)
    return model


def bus_post(tile, a=0.16, c=SIGN_C, color=(96, 102, 108)):
    """a plain stand sign: the blue square over a timetable box"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    sp = side(tile)

    def mat(ctx):
        out = np.tile(np.array(SIGNW, float), (ctx.z.size, 1))
        return square(ctx, out, a, 11.7, 1.35, 0.026)
    return nocut([Solid(lambda p: sd_box(p, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, 13.2)), color, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (a - 0.028, c - 0.006, 10.2), (a + 0.028, c + 0.008, 13.2)), mat=mat, part=sp, snow=False),
                  Solid(lambda p: sd_box(p, (a - 0.020, c - 0.006, 5.8), (a + 0.020, c + 0.008, 9.0)), (230, 230, 224), part=sp, snow=False)])


def policka(tile):
    """Polička: one very long thin flat roof with a white edge on light grey posts, open at the back, blue railings, the
    white board _autobusové nádraží_Polička over its end, yellow bus boxes (photo Policka, autobusove nadrazi)"""
    grey, blue, sp, rz = (186, 190, 194), (48, 92, 168), side(tile), vz(13.0, 1.2)
    a0, a1 = ends(tile, 0.02)

    def sheet(ctx):
        up = ctx.n[:, 2] > 0.5
        return np.where(up[:, None], noisy((150, 152, 154), ctx, 5), noisy((206, 206, 202), ctx, 5))
    S = [bus.platform(tile, (150, 144, 140), joints=0.03), stop_marking(tile), wing(tile, rz, sheet),
         Solid(lambda p: sd_box(p, (a0, EDGE - 0.008, 13.6), (a1, EDGE, 15.4)), (236, 236, 232), part=sp)]
    for a in every(tile, 1 / 3, 1 / 6):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.008, 0.040, bus.PLAT_Z), (a + 0.008, 0.056, 13.4)), grey, part=sp))
        S.append(Solid(lambda p, a=a: sd_capsule(p, (a, 0.050, 11.0), (a, 0.120, 14.0), 0.45), grey, part=sp, snow=False))
    for z in (4.2, 6.2):
        S.append(Solid(lambda p, z=z: sd_box(p, (a0, 0.006, z - 0.3), (a1, 0.014, z + 0.3)), blue, part=sp, snow=False))
    if tile.end_a0 or tile.end_a1:
        m = 0.24 if tile.end_a0 else 0.76

        def name(ctx):
            out = np.tile(np.array((246, 246, 244), float), (ctx.z.size, 1))
            t = (np.abs(ctx.z - 17.0) < 0.5) & (np.abs(ctx.a - m) < 0.17) & (np.mod(ctx.a, 0.016) < 0.011)
            out = np.where(t[:, None], np.array((96, 100, 104), float), out)
            return np.where((t & (ctx.a > m + 0.08))[:, None], np.array((200, 40, 40), float), out)
        S += nocut([Solid(lambda p: sd_box(p, (m - 0.20, EDGE - 0.010, 15.2), (m + 0.20, EDGE - 0.002, 18.8)), mat=name, part=sp, snow=False)])
    return S + bus_post(tile, color=blue) + bus.furniture(tile)


def svitavy_bus(tile):
    """Svitavy, the waiting roof beside the ICOM building: a dark frame, glazed back with posters, a flat dark green
    roof, white-and-red railings, dark red lamp posts with yellow feet (photo Autobusové nádraží, Svitavy (4))"""
    dark, sp, rz = (50, 62, 56), side(tile), vz(11.6, 0.8)
    a0, a1 = ends(tile, 0.02)

    def back(ctx):
        out = np.tile(np.array((116, 132, 134), float), (ctx.z.size, 1))
        k = np.floor(ctx.a / 0.09).astype(int)
        poster = (np.mod(ctx.a, 0.09) > 0.018) & (ctx.z > 5.0) & (ctx.z < 9.4) & (k % 3 != 0)
        cols = np.array([(206, 210, 206), (72, 116, 176), (214, 176, 90)], float)[k % 3]
        return np.where(poster[:, None], cols, out)
    S = [bus.platform(tile, (166, 160, 150), joints=0.03), stop_marking(tile, (226, 226, 220)), wing(tile, rz, (62, 88, 72), 1.2),
         Solid(lambda p: sd_box(p, (a0, 0.020, 3.6), (a1, 0.028, 11.4)), mat=back, part=sp, snow=False)]
    for a in every(tile, 1 / 6, 1 / 12):
        S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.006, 0.016, bus.PLAT_Z), (a + 0.006, 0.032, 11.6)), dark, part=sp, snow=False))
    a, red = 0.86, (138, 38, 44)
    if a <= a1:
        S += nocut([Solid(lambda p: sd_cyl_z(p, a, SIGN_C, 0.008, 0, 24.0), red, part=sp, snow=False),
                    Solid(lambda p: sd_cyl_z(p, a, SIGN_C, 0.013, 0, 3.2), (228, 184, 40), part=sp, snow=False),
                    Solid(lambda p: sd_capsule(p, (a, SIGN_C, 23.8), (a, SIGN_C + 0.10, 24.8), 0.5), red, part=sp, snow=False),
                    Solid(lambda p: sd_box(p, (a - 0.014, SIGN_C + 0.08, 24.0), (a + 0.014, SIGN_C + 0.14, 24.9)), (236, 226, 190), part=sp,
                          lit=(255, 255, 83), snow=False)])
    return S + bus_post(tile, color=(128, 134, 140)) + bus.furniture(tile, bench=(120, 88, 62))


MODELS = {"pakr_" + k: v for k, v in dict(
    dpmp_shelter=dpmp_shelter, dpmp_shelter_bs=both(dpmp_shelter), dpmp_sign=dpmp_sign, dpmp_sign_bs=both(dpmp_sign),
    dpmp_panel=dpmp_panel, dpmp_pillar=dpmp_pillar, trebova_shelter=trebova_shelter, mir_shelter=mir_shelter,
    flag_dark=flag_dark, flag_blue=flag_blue, terminal_a=terminal_a, terminal_b=terminal_b, univerzita=univerzita,
    chrudim_bus=chrudim_bus, chrudim_terminal=chrudim_terminal, litomysl=litomysl,
    trebova_terminal_l=trebova_terminal_l, trebova_terminal_p=trebova_terminal_p, hlinsko_bus=hlinsko_bus,
    hermanuv_l=_hermanuv(True), hermanuv_p=_hermanuv(False), policka=policka, svitavy_bus=svitavy_bus).items()}
for _m in MODELS.values():
    if not getattr(_m, "road", False):
        road(_m)

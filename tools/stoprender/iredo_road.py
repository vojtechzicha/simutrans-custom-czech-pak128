"""The ordinary road stops of the IREDO area, Královéhradecký and Pardubický kraj (group
StationsIREDO): the round signs of the two kraje on a grey tube, nine kinds of village shelter, the
stop of Hradec Králové's city transport and the older tube posts, on the parts of pak_road.py.

A stop is a sign, a shelter and a kind of ground, so the objects are put together from parts
(`village`). L is the far kerb, P the near one; BS has the shelter on the far kerb and only the sign
on the other, as most villages do.

After the list of the Hradec timetable session of 2026-12-22 (stations_regular_bus.md), which rests on
200 stops, and the pictures named per part: Wikimedia Commons, for the Trutnov shelter, the leaning
hut and the city shelter Mapy.com's street view (only looked at).
"""
from __future__ import annotations

import numpy as np

from bus import EDGE, SIGN_C, every, setts
from core import Solid, TW, ZW, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from metro import ends, noisy, side
from pak_road import BLUE, INK, PAVE_Z, SIGNW, arched_shelter, litter, nocut, pavement, road, square

NAVY, TUBE = (32, 58, 146), (164, 168, 170)
GLASS = (190, 208, 212)


def part(tile):
    """how a piece is drawn on this tile: its side, not cut by any roof light, no snow"""
    return dict(part=side(tile), snow=False)


def box(tile, lo, hi, col=None, **kw):
    q = {**part(tile), **kw}
    return Solid(lambda p: sd_box(p, lo, hi), col, **q) if "mat" not in q else Solid(lambda p: sd_box(p, lo, hi), **q)


def patch(tile, b0, b1, base=(170, 164, 156), c1=0.160):
    """a small paved patch in the verge, under a shelter"""
    def mat(ctx):
        out = noisy(base, ctx, 10)
        j = (np.mod(ctx.a, 0.026) < 0.004) | (np.mod(ctx.c, 0.026) < 0.004)
        return np.where(j[:, None], out - 14, out)
    return Solid(lambda p: sd_box(p, (b0, -0.005, -1), (b1, c1, 0.5)), mat=mat, part=side(tile))


# ----------------------------------------------------------------- signs
def disc(tile, a, c, z, r=3.7, word=True):
    """the round stop sign: white with a blue cap and foot and the black bus"""
    def mat(ctx):
        dz = (ctx.z - z) * ZW
        d = np.hypot((ctx.a - a) * TW, dz)
        out = np.tile(np.array(SIGNW, float), (ctx.z.size, 1))
        out = np.where(((np.abs(dz) > r * 0.62) | (d > r * 0.96))[:, None], np.array(BLUE, float), out)
        return np.where(((np.abs(dz - r * 0.06) < r * 0.19) & (np.abs(ctx.a - a) * TW < r * 0.52))[:, None], np.array(INK, float), out)
    return Solid(lambda p: np.maximum(np.hypot(p[0] - a * TW, p[2] - z * ZW) - r, np.abs(p[1] - c * TW) - 0.5), mat=mat, **part(tile))


def kraj_post(tile, kraj, a=0.18, c=SIGN_C):
    """The kraj's sign on a galvanised tube. "khk": under the disc a plate with a wide dark blue band for the
    stop's name (photos Jaroměř, zastávka Juta 2; Chlumec nad Cidlinou, Sokolovna 1, označení VDKHK); "pak":
    the plate all white with black text and the red and blue beads (photos Česká Třebová, Parník,
    Armaturka 1; Podhradí, Dívčí skok 1); at chest height a light grey board with timetables"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a <= a1:
        return []
    hw = 0.029

    def plate(ctx):
        s, z = ctx.a - a, ctx.z
        out = np.tile(np.array(SIGNW, float), (z.size, 1))
        letters = np.mod(ctx.a, 0.009) < 0.006
        if kraj == "khk":
            band = (z > 8.55) & (z < 9.65)
            out = np.where(band[:, None], np.array(NAVY, float), out)
            out = np.where((band & (np.abs(z - 9.1) < 0.28) & (np.abs(s) < hw * 0.72) & letters)[:, None], np.array(SIGNW, float), out)
            out = np.where(((np.abs(s) < 0.005) & (np.abs(z - 8.2) < 0.22))[:, None], np.array(NAVY, float), out)
            return np.where(((np.abs(s + hw * 0.72) < 0.005) & (np.abs(z - 9.95) < 0.2))[:, None], np.array((206, 40, 52), float), out)
        out = np.where(((np.abs(z - 8.8) < 0.28) & (np.abs(s) < hw * 0.72) & letters)[:, None], np.array(INK, float), out)
        beads = (np.abs(z - 9.8) < 0.24) & (s > 0) & (s < hw * 0.85)
        return np.where((beads & letters)[:, None], np.where((np.mod(ctx.a, 0.018) < 0.009)[:, None], np.array((206, 40, 52), float), np.array(NAVY, float)), out)

    def sheet(ctx):
        out = np.tile(np.array((224, 226, 226), float), (ctx.z.size, 1))
        lines = (np.mod(ctx.z, 0.75) < 0.28) & (np.abs(ctx.a - a) < 0.012)
        return np.where(lines[:, None], np.array((158, 162, 166), float), out)
    return nocut([box(tile, (a - 0.0045, c - 0.0045, 0), (a + 0.0045, c + 0.0045, 13.6), TUBE), disc(tile, a, c + 0.004, 12.5),
                  box(tile, (a - hw, c - 0.005, 7.9), (a + hw, c + 0.008, 10.3), mat=plate),
                  box(tile, (a - 0.016, c - 0.005, 3.6), (a + 0.016, c + 0.009, 6.9), mat=sheet)])


def city_post(tile, a=0.18, c=SIGN_C - 0.002):
    """Hradec Králové (DPMHK): two slim light grey uprights with everything between them, the blue stop
    square on top, the small red arrow of the DP, the stop's name, the clock and the timetable cases in
    yellow and pink, open at the feet, an orange bin beside it (photos Zastávka Moravské Předměstí; Jiráskovo náměstí,
    autobusová zastávka)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a - 0.03 and a + 0.08 <= a1):
        return []
    hw = 0.027

    def mat(ctx):
        s, z = ctx.a - a, ctx.z
        out = np.tile(np.array((226, 228, 230), float), (z.size, 1))
        out = square(ctx, out, a, 12.3, 1.2, hw - 0.004)
        out = np.where(((np.abs(s) < 0.010) & (np.abs(z - 10.6) < 0.26))[:, None], np.array((206, 40, 48), float), out)
        out = np.where(((np.abs(z - 9.8) < 0.24) & (np.abs(s) < hw * 0.75) & (np.mod(ctx.a, 0.008) < 0.0055))[:, None], np.array(INK, float), out)
        out = np.where(((np.abs(z - 8.9) < 0.34) & (np.abs(s) < 0.014))[:, None], np.array((52, 40, 40), float), out)
        case = (np.abs(s) < hw - 0.007) & (z > 4.3) & (z < 8.2)
        out = np.where(case[:, None], np.where((s > 0.006)[:, None], np.array((222, 150, 176), float), np.array((236, 224, 150), float)), out)
        return np.where((case & (np.mod(z, 1.0) < 0.3))[:, None], np.array((190, 192, 194), float), out)
    S = [box(tile, (a - hw, c - 0.006, 2.6), (a + hw, c + 0.006, 13.6), mat=mat)]
    for s in (-1, 1):
        S.append(box(tile, (a + s * hw - 0.0035, c - 0.007, 0), (a + s * hw + 0.0035, c + 0.007, 14.0), (196, 200, 204)))
    return nocut(S + litter(tile, a + 0.066, c - 0.008, (232, 122, 40), z=0.4))


def hoop_post(tile, a=0.30, c=SIGN_C):
    """The older ČSAD post around Hradec: one yellow tube bent over like a walking stick, the white disc hanging
    in the bend, a narrow case with timetables (photo Zastávka Řestoky 03)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a and a + 0.08 <= a1):
        return []
    yel, r, zc = (232, 196, 44), 0.030, 11.6
    S = [box(tile, (a - 0.005, c - 0.005, 0), (a + 0.005, c + 0.005, zc), yel)]
    pts = [(a + r - r * np.cos(t), zc + r * TW / ZW * np.sin(t)) for t in np.linspace(0, np.pi, 7)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        S.append(Solid(lambda p, q=(xa, za, xb, zb): sd_capsule(p, (q[0], c, q[1]), (q[2], c, q[3]), 0.42), yel, **part(tile)))
    S += [disc(tile, a + r, c, 11.2, 1.75), box(tile, (a - 0.013, c - 0.006, 4.6), (a + 0.013, c + 0.008, 8.4), (224, 226, 224))]
    return nocut(S)


def arch_post(tile, a=0.30, c=SIGN_C):
    """The other older post: two bare tubes joined by a half circle with the disc in it and a wide board with
    timetables between the legs (photos Jevíčko, zastávka škola; Hronov, Čapkova)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a - 0.04 and a + 0.04 <= a1):
        return []
    r, zc = 0.032, 11.0

    def sheet(ctx):
        out = np.tile(np.array((168, 172, 174), float), (ctx.z.size, 1))
        pap = (np.mod(ctx.a - a + 0.032, 0.022) < 0.018) & (ctx.z > 5.4) & (ctx.z < 8.6)
        return np.where(pap[:, None], np.array((232, 232, 226), float), out)
    S = [box(tile, (a + s * r - 0.0045, c - 0.0045, 0), (a + s * r + 0.0045, c + 0.0045, zc), TUBE) for s in (-1, 1)]
    pts = [(a - r * np.cos(t), zc + r * TW / ZW * np.sin(t)) for t in np.linspace(0, np.pi, 7)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        S.append(Solid(lambda p, q=(xa, za, xb, zb): sd_capsule(p, (q[0], c, q[1]), (q[2], c, q[3]), 0.40), TUBE, **part(tile)))
    S += [disc(tile, a, c, 11.4, 1.8), box(tile, (a - r - 0.004, c - 0.005, 4.8), (a + r + 0.004, c + 0.007, 9.2), mat=sheet)]
    return nocut(S)


# ----------------------------------------------------------------- shelters
def inside(tile, b0, b1):
    a0, a1 = ends(tile, 0.02)
    return a0 <= b0 and b1 <= a1


def nameplate(tile):
    """The shelter that says Hradecko: grey tubes, boards at the back and sides, a low hipped roof of orange-red
    shingles reaching out all round, in the middle of its front edge the dark green plate curved on top with the
    name in yellow (photos bus stop in Ruprechtice; Panská Habrová)"""
    b0, b1, zt = 0.36, 0.78, 9.4
    if not inside(tile, b0, b1):
        return []
    r0, r1, c0, c1 = b0 - 0.030, b1 + 0.030, -0.004, EDGE + 0.004
    half = (c1 - c0) / 2

    def roof(p):
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        h = 4.4 * np.clip(np.minimum(np.minimum(a - r0, r1 - a), np.minimum(c - c0, c1 - c)) / half, 0, 1)
        d = np.maximum(np.maximum(r0 - a, a - r1), np.maximum(c0 - c, c - c1)) * TW
        return np.maximum(d, np.maximum(zt - 0.5 - z, z - zt - 0.3 - h) * ZW * 0.6)

    def shingle(ctx):
        out = noisy((206, 92, 66), ctx, 14)
        out = np.where((np.mod(ctx.z, 0.8) < 0.22)[:, None], out - 22, out)
        return np.where((ctx.z < zt + 0.1)[:, None], np.array((112, 84, 66), float), out)

    def boards(ctx):
        out = noisy((160, 98, 56), ctx, 10)
        return np.where((np.mod(ctx.a + ctx.c, 0.018) < 0.004)[:, None], out - 28, out)
    m = (b0 + b1) / 2

    def plate(ctx):
        out = np.tile(np.array((34, 92, 62), float), (ctx.z.size, 1))
        t = (np.abs(ctx.z - 11.0) < 0.34) & (np.abs(ctx.a - m) < 0.052) & (np.mod(ctx.a, 0.011) < 0.0075)
        return np.where(t[:, None], np.array((236, 214, 84), float), out)

    def curved(p):
        a, z = p[0] / TW - m, p[2] / ZW
        top = 11.7 + 0.8 * np.sqrt(np.clip(1 - (a / 0.070) ** 2, 0, 1))
        return np.maximum(np.maximum(np.abs(a) - 0.070, np.maximum(c1 - 0.006 - p[1] / TW, p[1] / TW - c1 - 0.002)) * TW, np.maximum(9.9 - z, z - top) * ZW)
    S = [patch(tile, r0, r1), Solid(roof, mat=shingle, part=side(tile)), Solid(curved, mat=plate, **part(tile)),
         box(tile, (b0, 0.012, 1.4), (b1, 0.020, zt), mat=boards)]
    for a in (b0, b1):
        S += [box(tile, (a - 0.004, 0.014, 1.4), (a + 0.004, 0.074, zt), mat=boards)]
        for c in (0.016, 0.126):
            S.append(Solid(lambda p, a=a, c=c: sd_cyl_z(p, a, c, 0.0065, 0, zt), (150, 154, 156), **part(tile)))
    S.append(box(tile, (b0 + 0.03, 0.024, 2.6), (b1 - 0.03, 0.050, 3.2), (112, 80, 56)))
    S.append(Solid(lambda p: sd_cyl_z(p, b1 + 0.016, 0.130, 0.011, 1.6, 3.8), (176, 180, 182), **part(tile)))
    return nocut(S)


def masonry(tile):
    """The plastered waiting hut: a closed box, cream over a foot of stone, a doorway and two wide windows in
    ochre frames, the flat roof rising towards the road and reaching far out, boards underneath and a deep dark
    brown edge (photos Pecka, Bělá u Pecky, bus stop; Jinolice)"""
    b0, b1 = 0.34, 0.80
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 9.0 + 2.8 * np.clip(c / EDGE, 0, 1)

    def wall(ctx):
        out = noisy((236, 226, 202), ctx, 7)
        foot = ctx.z < 3.3
        out = np.where(foot[:, None], noisy((156, 122, 106), ctx, 34), out)
        front = ctx.c > 0.094
        for s0, s1, z0, z1 in ((0.385, 0.525, 3.5, 7.6), (0.655, 0.765, 3.5, 7.6), (0.560, 0.625, 0.0, 7.8)):
            fr = front & (ctx.a > s0 - 0.012) & (ctx.a < s1 + 0.012) & (ctx.z > z0 - 0.5) & (ctx.z < z1 + 0.5)
            out = np.where(fr[:, None], np.array((222, 164, 72), float), out)
            on = front & (ctx.a > s0) & (ctx.a < s1) & (ctx.z > z0) & (ctx.z < z1)
            out = np.where(on[:, None], np.array((66, 70, 72) if z0 else (48, 44, 42), float), out)
            if z0:
                out = np.where((on & (np.mod(ctx.a - s0, (s1 - s0) / 3) < 0.005))[:, None], np.array((44, 42, 42), float), out)
        return out

    def top(ctx):
        up = ctx.n[:, 2] > 0.5
        return np.where(up[:, None], noisy((142, 148, 152), ctx, 8), noisy((100, 68, 54), ctx, 7))
    r0, r1 = b0 - 0.035, b1 + 0.035
    S = [patch(tile, r0, r1, c1=0.160), box(tile, (b0, 0.0, 0), (b1, 0.098, 9.6), mat=wall),
         Solid(lambda p: np.maximum(sd_profile(p, b0, b1, 0.0, 0.098, lambda c: rz(c) - 3.0, 3.0), -200), mat=wall, **part(tile)),
         Solid(lambda p: sd_profile(p, r0, r1, -0.004, EDGE + 0.004, rz, 0.9), mat=top, part=side(tile)),
         box(tile, (r0, EDGE - 0.004, 10.7), (r1, EDGE + 0.006, 12.9), (102, 68, 54)), box(tile, (r0, EDGE - 0.005, 12.7), (r1, EDGE + 0.007, 13.2), (150, 166, 178))]
    return nocut(S)


def flat_glass(tile, poster=False):
    """The glass shelter: thin dark square posts, glass at the back and sides, a thin flat light roof, a slatted
    bench (street view: Hustířany; Hradec, Na kotli; photo Chlumec nad Cidlinou, Klicperovo náměstí)"""
    b0, b1, zt, dark = 0.36, 0.80, 9.8, (62, 56, 54)
    if not inside(tile, b0, b1):
        return []
    S = [Solid(lambda p: sd_box(p, (b0 - 0.012, 0.012, zt), (b1 + 0.012, EDGE, zt + 0.8)), (222, 222, 218), part=side(tile)),
         box(tile, (b0 - 0.013, EDGE - 0.006, zt - 0.5), (b1 + 0.013, EDGE + 0.001, zt + 0.5), dark),
         box(tile, (b0, 0.024, 1.4), (b1, 0.028, zt), GLASS, glass=0.58), box(tile, (b0 - 0.002, 0.026, 1.4), (b0 + 0.002, 0.100, zt), GLASS, glass=0.58)]
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.005, 0.020, PAVE_Z), (a + 0.005, 0.032, zt), dark))
    for a in (b0, b1):
        S.append(box(tile, (a - 0.005, 0.096, PAVE_Z), (a + 0.005, 0.108, zt), dark))
        S.append(box(tile, (a - 0.004, 0.026, zt - 0.6), (a + 0.004, 0.104, zt), dark))
    S.append(box(tile, (b0, 0.022, 1.2), (b1, 0.031, 1.7), dark))
    S += [box(tile, (b0 + 0.06, 0.044, 2.6), (b1 - 0.10, 0.074, 3.2), (196, 118, 62) if not poster else (64, 60, 58))]
    if poster:
        def ad(ctx):
            pic = (ctx.z > 2.0) & (ctx.z < 8.6) & (ctx.c > 0.034) & (ctx.c < 0.094) & (np.abs(ctx.n[:, 0]) > 0.6)
            out = np.where(pic[:, None], np.array((156, 186, 60), float), np.array((74, 76, 80), float))
            return np.where((pic & (np.abs(ctx.z - 5.6) < 1.2))[:, None], np.array((236, 238, 230), float), out)
        S.append(box(tile, (b1 - 0.007, 0.026, 1.4), (b1 + 0.009, 0.102, 9.2), mat=ad))
    else:
        S.append(box(tile, (b1 - 0.002, 0.026, 1.4), (b1 + 0.002, 0.100, zt), GLASS, glass=0.58))
    return nocut(S)


def timber(tile):
    """The timber cabin: brown planks, the gable to the road with a doorway in the middle and a window on each side,
    a red roof with a light edge and a wide overhang (photo Máslojedy 2022-04 03; street view Krouna, Rychnov)"""
    b0, b1 = 0.40, 0.76
    if not inside(tile, b0, b1):
        return []
    m, half, ze, rise = (b0 + b1) / 2, (b1 - b0) / 2 + 0.030, 7.6, 5.4

    def planks(ctx):
        out = noisy((146, 98, 58), ctx, 12)
        out = np.where((np.mod(ctx.z, 0.9) < 0.22)[:, None], out - 30, out)
        front = ctx.c > 0.106
        s = np.abs(ctx.a - m)
        out = np.where((front & (s < 0.048) & (ctx.z < 7.0))[:, None], np.array((48, 38, 32), float), out)
        w = front & (np.abs(s - 0.112) < 0.034) & (ctx.z > 3.4) & (ctx.z < 6.6)
        out = np.where(w[:, None], np.array((82, 92, 96), float), out)
        return np.where((w & (np.abs(s - 0.112) < 0.004))[:, None], np.array((120, 80, 48), float), out)

    def gable(p):
        a, z = np.abs(p[0] / TW - m), p[2] / ZW
        d = np.maximum((b0 - p[0] / TW), (p[0] / TW - b1)) * TW
        d = np.maximum(d, np.maximum(0.002 * TW - p[1], p[1] - 0.112 * TW))
        return np.maximum(d, (z - (ze + rise * (1 - a / half))) * ZW * 0.6)

    def slab(p):
        a, z = np.abs(p[0] / TW - m), p[2] / ZW
        top = ze + rise * (1 - a / half)
        d = np.maximum((a - half) * TW, np.maximum(-0.006 * TW - p[1], p[1] - (EDGE + 0.002) * TW))
        return np.maximum(d, np.maximum(top - z, z - top - 1.0) * ZW * 0.6)

    def sheet(ctx):
        out = noisy((158, 62, 48), ctx, 9)
        out = np.where((np.mod(ctx.c, 0.020) < 0.005)[:, None], out - 20, out)
        return np.where((np.abs(ctx.n[:, 1]) > 0.7)[:, None], np.array((176, 184, 190), float), out)
    return nocut([patch(tile, b0 - 0.03, b1 + 0.03), Solid(gable, mat=planks, **part(tile)), Solid(slab, mat=sheet, part=side(tile))])


def curved(tile):
    """The steel shelter of Trutnov, red-brown with one long milky roof rounded down towards the road, glass walls,
    a red-brown bench, a green bin (street view Trutnov, nemocnice)"""
    b0, b1, col = 0.36, 0.80, (176, 86, 64)
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 9.2 + 2.2 * np.sqrt(np.clip(1 - (np.clip(c - 0.02, 0, 1) / (EDGE - 0.016)) ** 2, 0, 1))

    def sheet(ctx):
        out = noisy((214, 218, 216), ctx, 4)
        return np.where((np.mod(ctx.a - b0, (b1 - b0) / 4) < 0.005)[:, None], np.array((186, 120, 102), float), out)
    S = [Solid(lambda p: sd_profile(p, b0 - 0.010, b1 + 0.010, 0.012, EDGE, rz, 0.7), mat=sheet, part=side(tile)),
         box(tile, (b0 - 0.010, EDGE - 0.007, 8.6), (b1 + 0.010, EDGE + 0.001, 9.6), col), box(tile, (b0, 0.018, 9.0), (b1, 0.028, 9.8), col),
         box(tile, (b0, 0.021, 1.4), (b1, 0.025, 9.0), GLASS, glass=0.58)]
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.0045, 0.018, PAVE_Z), (a + 0.0045, 0.028, 11.0), col))
    for a in (b0, b1):
        S += [box(tile, (a - 0.0045, 0.112, PAVE_Z), (a + 0.0045, 0.122, 9.4), col), box(tile, (a - 0.002, 0.024, 1.4), (a + 0.002, 0.116, 9.0), GLASS, glass=0.58),
              box(tile, (a - 0.0035, 0.024, 8.8), (a + 0.0035, 0.118, 9.5), col)]
    S.append(box(tile, (b0 + 0.13, 0.040, 2.6), (b1 - 0.10, 0.068, 3.2), col))
    return nocut(S + litter(tile, b0 + 0.028, 0.100, (84, 116, 84), z=0.6))


def arched(tile):
    """The glass shelter with two arched bays and a long white name board on its roof (photo Kozodirky zastavka)"""
    return arched_shelter(tile, (150, 156, 160), b0=0.37, bays=2, w=0.205, sheet=(206, 214, 214), poster=False, board=(246, 246, 244),
                          bench=(132, 84, 62), rail=(116, 72, 58))


def tilted(tile):
    """The new shelter of the rebuilt stops: dark grey steel, a glass roof tilted up towards the road like a wing with
    its ribs showing, glass back and one side, a long slatted bench (photos Bernartice, nám.; Smiřice, zastávka MěÚ)"""
    b0, b1, col = 0.36, 0.80, (76, 84, 90)
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 8.8 + 2.8 * np.clip(c / EDGE, 0, 1.1)
    S = [Solid(lambda p: sd_profile(p, b0, b1, 0.010, EDGE + 0.004, rz, 0.5), (178, 196, 202), part=side(tile), glass=0.30),
         box(tile, (b0, 0.020, 1.2), (b1, 0.024, 9.2), GLASS, glass=0.58), box(tile, (b1 - 0.002, 0.022, 1.2), (b1 + 0.002, 0.108, 9.4), GLASS, glass=0.58)]
    for a in np.linspace(b0, b1, 8):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.0035, a + 0.0035, 0.010, EDGE + 0.004, lambda c: rz(c) - 0.4, 1.0), col, **part(tile)))
    for c in (0.012, EDGE):
        S.append(Solid(lambda p, c=c: sd_profile(p, b0 - 0.006, b1 + 0.006, c - 0.005, c + 0.005, lambda q: rz(q) - 0.5, 1.2), col, **part(tile)))
    for a in np.linspace(b0, b1, 4):
        S.append(box(tile, (a - 0.007, 0.014, PAVE_Z), (a + 0.007, 0.028, 9.2), col))
    S.append(box(tile, (b0 + 0.04, 0.046, 2.5), (b1 - 0.05, 0.076, 3.1), (128, 98, 76)))
    return nocut(S + litter(tile, b0 - 0.050, 0.060, (232, 122, 40), z=1.2))


def leaning(tile):
    """The dark timber hut whose side walls lean outwards, a wide doorway between two bands of small panes, a nearly flat
    roof with a brown edge on a concrete foot (street view Samšina, Drštěkryje)"""
    m, half = 0.58, 0.165
    if not inside(tile, m - 0.22, m + 0.22):
        return []

    def body(p):
        a, z = np.abs(p[0] / TW - m), p[2] / ZW
        d = np.maximum((a - half - 0.0042 * z) * TW * 0.9, np.maximum(0.002 * TW - p[1], p[1] - 0.108 * TW))
        return np.maximum(d, np.maximum(-z, z - 9.6 - 1.4 * np.clip(p[1] / TW / EDGE, 0, 1)) * ZW)

    def planks(ctx):
        out = noisy((82, 68, 58), ctx, 9)
        out = np.where((np.mod(ctx.z, 0.8) < 0.2)[:, None], out - 16, out)
        out = np.where((ctx.z < 0.9)[:, None], np.array((172, 168, 158), float), out)
        front, s = ctx.c > 0.102, np.abs(ctx.a - m)
        out = np.where((front & (s < 0.056) & (ctx.z > 0.6) & (ctx.z < 7.6))[:, None], np.array((30, 28, 28), float), out)
        w = front & (np.abs(s - 0.110) < 0.040) & (ctx.z > 4.8) & (ctx.z < 7.2)
        out = np.where(w[:, None], np.array((112, 120, 122), float), out)
        return np.where((w & ((np.mod(s - 0.070, 0.027) < 0.005) | (np.abs(ctx.z - 6.0) < 0.2)))[:, None], np.array((60, 50, 44), float), out)

    def rz(c):
        return 9.6 + 1.4 * np.clip(c / EDGE, 0, 1)
    r = half + 0.060
    return nocut([patch(tile, m - r, m + r, (152, 148, 138)), Solid(body, mat=planks, **part(tile)),
                  Solid(lambda p: sd_profile(p, m - r, m + r, -0.004, EDGE + 0.002, rz, 1.3), (112, 82, 66), part=side(tile))])


def plastered(tile):
    """The open plastered shelter: three white walls and one between two bays, no front, a sloping roof of
    red-brown sheet, a bench along the back (photo bus station in Hynčice)"""
    b0, b1, white = 0.33, 0.81, (234, 232, 224)
    if not inside(tile, b0, b1):
        return []

    def rz(c):
        return 10.2 - 1.6 * np.clip(c / EDGE, 0, 1)

    def plaster(ctx):
        out = noisy(white, ctx, 8)
        return np.where((ctx.z < 1.2)[:, None], out - 40, out)

    def sheet(ctx):
        out = noisy((136, 78, 64), ctx, 8)
        return np.where((np.mod(ctx.a, 0.020) < 0.007)[:, None], out - 20, out)
    S = [patch(tile, b0 - 0.02, b1 + 0.02), box(tile, (b0, 0.0, 0), (b1, 0.014, 10.2), mat=plaster),
         Solid(lambda p: sd_profile(p, b0 - 0.020, b1 + 0.020, -0.004, EDGE - 0.004, rz, 0.9), mat=sheet, part=side(tile))]
    for a in (b0 + 0.008, (b0 + b1) / 2, b1 - 0.008):
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.009, a + 0.009, 0.0, 0.112, lambda c: 0 * c, 8.9), mat=plaster, **part(tile)))
    S.append(box(tile, (b0 + 0.02, 0.016, 2.4), (b1 - 0.02, 0.040, 3.0), (140, 104, 74)))
    return nocut(S)


# ----------------------------------------------------------------- stops
def village(sign, shelter=None, ground="verge", across=False):
    """a stop of the parts; across: the sign alone on the other kerb too"""
    def model(tile):
        S = []
        if ground == "paving":
            S += [pavement(tile), setts(tile)]
        elif shelter is None:
            S.append(patch(tile, 0.13, 0.36))
        post = sign(tile)
        S += (shelter(tile) if shelter else []) + post
        if across:
            other = ([pavement(tile), setts(tile)] if ground == "paving" else [patch(tile, 0.13, 0.36)]) + sign(tile)
            S += mirrored(other, part="front")
        return S
    return road(model, lights=False)


SIGNS = {"khk": lambda t: kraj_post(t, "khk"), "pak": lambda t: kraj_post(t, "pak")}
SHELTERS = {"nameplate": (nameplate, "verge"), "masonry": (masonry, "verge"), "glass": (flat_glass, "paving"), "timber": (timber, "verge"),
            "curved": (curved, "paving"), "arched": (arched, "paving"), "tilted": (tilted, "paving"), "leaning": (leaning, "verge"),
            "plastered": (plastered, "verge")}

MODELS = {}
for _k, _s in SIGNS.items():
    for _g in ("verge", "paving"):
        for _x in (False, True):
            MODELS[f"ired_{_k}_{_g}" + ("_bs" if _x else "")] = village(_s, None, _g, _x)
    for _n, (_f, _g) in SHELTERS.items():
        for _x in (False, True):
            MODELS[f"ired_{_k}_{_n}" + ("_bs" if _x else "")] = village(_s, _f, _g, _x)
for _x in (False, True):
    MODELS["ired_city" + ("_bs" if _x else "")] = village(city_post, None, "paving", _x)
    MODELS["ired_city_glass" + ("_bs" if _x else "")] = village(city_post, lambda t: flat_glass(t, True), "paving", _x)
MODELS["ired_hoop"] = village(hoop_post)
MODELS["ired_arch"] = village(arch_post)

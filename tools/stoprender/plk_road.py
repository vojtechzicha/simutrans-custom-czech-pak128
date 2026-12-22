"""Road stops of the Plzeňský kraj (group StationsPLK, road): the everyday stop of Plzeň's city transport
(PMDP), the village stops with the sign of IDPK and the two bus stations of Plzeň, on the parts of bus.py, pak_road.py and
iredo_road.py.

After the photographs named per model (Wikimedia Commons), looked at on 2026-12-22. As in bus.py an object
is drawn for one kerb: L the far one (north or west of the road), P the near one; `_bs` is the city stop
with the shelter on the far kerb and the sign on the other too.
"""
from __future__ import annotations

import numpy as np

import bus
from bus import EDGE, KERB, SIGN_C, every, setts
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_profile
from hkk import bar
from iredo_road import GLASS, TUBE, box, inside, masonry, part, patch, plastered, timber, village
from metro import ends, noisy, side
from pak_road import INK, PAVE_Z, SIGNW, arched_shelter, nocut, road, square
from zlk_st import clear, number_post

FRAME_GREEN = (58, 122, 74)        # the frame of the timetable case and of the older shelters
STEEL = (172, 178, 182)


def pl_post(tile, a=0.18, c=SIGN_C - 0.002):
    """PMDP: two light grey posts with everything on them, the blue square, the white plate with the stop's name over the fields of
    the lines (the night ones black), the timetable case in its green frame (photos Zastávka Doubravka 1 (Plzeň) 1; Zastávka Na
    Rychtářce (Plzeň) 1; Plzeň, Na Sudech, autobusová zastávka)"""
    a0, a1 = ends(tile, 0.02)
    if not a0 <= a - 0.03 <= a + 0.03 <= a1:
        return []
    hw = 0.029

    def sign(ctx):
        return square(ctx, np.tile(np.array(SIGNW, float), (ctx.z.size, 1)), a, 12.5, 1.5, hw)

    def name(ctx):
        s, z = ctx.a - a, ctx.z
        out = np.tile(np.array((244, 244, 240), float), (z.size, 1))
        out = np.where(((np.abs(z - 9.95) < 0.22) & (np.abs(s) < hw * 0.70) & (np.mod(ctx.a, 0.008) < 0.0055))[:, None], np.array(INK, float), out)
        field = (np.abs(z - 9.0) < 0.34) & (np.mod(s + hw, hw / 2) > 0.003)
        return np.where((field & (s > 0))[:, None], np.array(INK, float), out)

    def case(ctx):
        s, z = ctx.a - a, ctx.z
        out = np.tile(np.array(FRAME_GREEN, float), (z.size, 1))
        inner = (np.abs(s) < hw - 0.006) & (z > 4.5) & (z < 7.3)
        out = np.where(inner[:, None], np.array((236, 238, 232), float), out)
        out = np.where((inner & (np.mod(z, 0.9) < 0.3))[:, None], np.array((192, 196, 192), float), out)
        return np.where((z > 7.6)[:, None], np.array((238, 240, 236), float), out)
    S = [box(tile, (a - hw, c - 0.006, 11.0), (a + hw, c + 0.006, 14.0), mat=sign), box(tile, (a - hw, c - 0.006, 8.5), (a + hw, c + 0.006, 10.5), mat=name),
         box(tile, (a - hw, c - 0.006, 4.0), (a + hw, c + 0.006, 8.1), mat=case)]
    for s in (-1, 1):
        S.append(box(tile, (a + s * 0.013 - 0.0035, c - 0.005, 0), (a + s * 0.013 + 0.0035, c + 0.004, 11.4), (188, 192, 194)))
    return nocut(S)


def _shelter(tile, frame, rz, sheet, thick, glass, bench, poster=False, roof_glass=0.0):
    """a shelter of posts, a glazed back and one roof profile over it"""
    b0, b1 = 0.36, 0.80
    if not inside(tile, b0, b1):
        return []
    mat = sheet if callable(sheet) else None
    S = [Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, 0.012, EDGE, rz, thick), None if mat else sheet, mat=mat, part=side(tile), glass=roof_glass) if mat is None
         else Solid(lambda p: sd_profile(p, b0 - 0.012, b1 + 0.012, 0.012, EDGE, rz, thick), mat=mat, part=side(tile), glass=roof_glass)]
    top = float(rz(np.array(0.022)))
    S.append(box(tile, (b0, 0.020, 1.4), (b1, 0.024, top - 0.4), GLASS, glass=glass))
    for z in (1.4, top - 0.6):
        S.append(box(tile, (b0, 0.018, z - 0.3), (b1, 0.027, z + 0.3), frame))
    for a in np.linspace(b0, b1, 4):
        S += [box(tile, (a - 0.005, 0.016, PAVE_Z), (a + 0.005, 0.028, top), frame),
              Solid(lambda p, a=a: sd_profile(p, a - 0.004, a + 0.004, 0.016, EDGE - 0.004, lambda c: rz(c) - thick * 0.8, 0.7), frame, **{"part": side(tile), "snow": False})]
    for a in (b0, b1):
        S += [box(tile, (a - 0.002, 0.024, 1.4), (a + 0.002, 0.082, top - 0.6), GLASS, glass=glass), box(tile, (a - 0.0045, 0.078, PAVE_Z), (a + 0.0045, 0.088, float(rz(np.array(0.083)))), frame)]
    S.append(box(tile, (b0 + 0.06, 0.040, 2.6), (b1 - 0.12, 0.068, 3.2), bench))
    if poster:
        def ad(ctx):
            pic = (ctx.z > 2.2) & (ctx.z < 8.4) & (ctx.c > 0.030) & (ctx.c < 0.078) & (np.abs(ctx.n[:, 0]) > 0.6)
            out = np.where(pic[:, None], np.array((226, 228, 224), float), np.array(frame, float))
            return np.where((pic & (np.abs(ctx.z - 6.2) < 1.3))[:, None], np.array((66, 132, 178), float), out)
        S.append(box(tile, (b1 - 0.007, 0.024, 1.4), (b1 + 0.009, 0.084, 9.0), mat=ad))
    return nocut(S)


def green(tile):
    """The older shelter of Plzeň: a green steel frame, the grey sheet roof bent down at both edges, a green slatted bench (photo
    Zastávka Na Rychtářce (Plzeň) 1)"""
    def rz(c):
        t = np.clip((np.asarray(c) - 0.077) / 0.065, -1, 1)
        return 9.6 + 1.5 * np.sqrt(np.clip(1 - t ** 4, 0, 1))

    def sheet(ctx):
        out = noisy((158, 160, 156), ctx, 6)
        return np.where((np.mod(ctx.a, 0.055) < 0.005)[:, None], out - 22, out)
    return _shelter(tile, FRAME_GREEN, rz, sheet, 0.8, 0.58, (74, 116, 74))


def steel(tile):
    """The steel shelter with a glass roof printed with white stripes, falling to the back (photo Plzeň, Na Sudech, autobusová
    zastávka)"""
    def rz(c):
        return 9.2 + 1.6 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def pane(ctx):
        out = np.tile(np.array((206, 218, 220), float), (ctx.z.size, 1))
        out = np.where((np.mod(ctx.c, 0.022) < 0.011)[:, None], np.array((240, 243, 243), float), out)
        return np.where((np.abs(np.mod(ctx.a - 0.36, 0.44 / 3) - 0.0) < 0.006)[:, None], np.array(STEEL, float) - 20, out)
    return _shelter(tile, STEEL, rz, pane, 0.6, 0.66, (150, 154, 156))


def city_light(tile):
    """The dark shelter with a poster case at its end and a flat roof (photo Plzeň, Masarykova)"""
    return _shelter(tile, (62, 66, 70), lambda c: 9.9 + 0 * np.asarray(c), (120, 126, 128), 0.8, 0.58, (92, 96, 98), poster=True)


# ----------------------------------------------------------------- the villages: IDPK
IDPK_BLUE, DARK_GREEN, TURQUOISE = (28, 92, 198), (38, 84, 66), (66, 170, 156)


def idpk_head(tile, a, c, z):
    """the disc of IDPK, blue cap and foot, the small green-blue-yellow mark and thin black words on white; under it the silver
    plate with the stop's name in black and the green IDPK with the lines, then the timetable case"""
    r_ = 4.1

    def face(ctx):
        s, dz = (ctx.a - a) * TW, (ctx.z - z) * ZW
        out = np.tile(np.array(SIGNW, float), (dz.size, 1))
        out = np.where(((np.abs(dz) > r_ * 0.56) | (np.hypot(s, dz) > r_ * 0.95))[:, None], np.array(IDPK_BLUE, float), out)
        mark = (np.abs(dz) < r_ * 0.26) & (s > -r_ * 0.80) & (s < -r_ * 0.40)
        out = np.where(mark[:, None], np.where((dz > 0)[:, None], np.array((92, 176, 72), float), np.array((58, 140, 214), float)), out)
        return np.where(((np.abs(dz) < r_ * 0.20) & (s > -r_ * 0.20) & (s < r_ * 0.72))[:, None], np.array((126, 130, 134), float), out)

    def plate(ctx):
        s = ctx.a - a
        out = np.tile(np.array((206, 210, 212), float), (s.size, 1))
        out = np.where(((np.abs(ctx.z - z + 4.45) < 0.24) & (s < 0.010) & (s > -0.032))[:, None], np.array(INK, float), out)
        return np.where(((np.abs(ctx.z - z + 4.5) < 0.5) & (s > 0.018) & (s < 0.034))[:, None], np.array((62, 160, 96), float), out)

    def case(ctx):
        out = np.tile(np.array((150, 154, 156), float), (ctx.z.size, 1))
        pap = (np.abs(ctx.a - a) < 0.026) & (np.mod(ctx.a - a + 0.026, 0.026) < 0.022) & (np.abs(ctx.z - z + 7.4) < 1.3)
        return np.where(pap[:, None], np.array((236, 238, 236), float), out)
    return [Solid(lambda p: np.maximum(np.hypot(p[0] - a * TW, p[2] - z * ZW) - r_, np.abs(p[1] - (c + 0.003) * TW) - 0.5), mat=face, **part(tile)),
            box(tile, (a - 0.038, c - 0.004, z - 5.3), (a + 0.038, c + 0.007, z - 3.7), mat=plate), box(tile, (a - 0.030, c - 0.004, z - 9.1), (a + 0.030, c + 0.007, z - 5.7), mat=case)]


def idpk_legs(tile, a=0.18, c=SIGN_C):
    """The village sign of IDPK on two legs joined by a half circle, the disc filling the arch (photos Rokycany, Dvořákova, zastávka
    nem. rozc., sloupek (01); Brnířov, zastávka směr Klatovy; Bor, zastávka ZŠ 2)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a - 0.055 and a + 0.055 <= a1):
        return []
    r_, zc = 0.050, 12.0
    S = [box(tile, (a + s * r_ - 0.0045, c - 0.0045, 0), (a + s * r_ + 0.0045, c + 0.0045, zc), TUBE) for s in (-1, 1)]
    pts = [(a - r_ * np.cos(t), zc + r_ * TW / ZW * np.sin(t)) for t in np.linspace(0, np.pi, 7)]
    for (xa, za), (xb, zb) in zip(pts, pts[1:]):
        S.append(Solid(lambda p, q=(xa, za, xb, zb): sd_capsule(p, (q[0], c, q[1]), (q[2], c, q[3]), 0.42), TUBE, **part(tile)))
    return nocut(S + idpk_head(tile, a, c, zc))


def idpk_tube(tile, a=0.18, c=SIGN_C):
    """The same sign on one tube, as at rebuilt stops (photos Hrádek (RO), zastávka kult.dům; Zruč-Senec, zastávka U Drudíků)"""
    a0, a1 = ends(tile, 0.02)
    if not (a0 <= a - 0.045 and a + 0.045 <= a1):
        return []
    return nocut([box(tile, (a - 0.0045, c - 0.0055, 0), (a + 0.0045, c + 0.0035, 12.4), TUBE)] + idpk_head(tile, a, c, 12.4))


def wing(tile):
    """The new shelter of 2026: grey flat posts, a roof plane rising to the road with milky striped glass, white rings like paper
    clips side by side on the glass back (photos Zbůch nám. bus; Hrádek (RO), zastávka kult.dům)"""
    def rz(c):
        return 9.0 + 2.6 * np.clip(np.asarray(c) / EDGE, 0, 1)

    def pane(ctx):
        out = np.tile(np.array((222, 226, 222), float), (ctx.z.size, 1))
        out = np.where((np.mod(ctx.a, 0.030) < 0.010)[:, None], np.array((196, 204, 202), float), out)
        rim = (np.abs(ctx.c - 0.012) < 0.008) | (np.abs(ctx.c - EDGE) < 0.009) | (np.mod(ctx.a - 0.360 + 0.005, 0.44 / 3) < 0.010)
        return np.where(rim[:, None], np.array((112, 118, 122), float), out)
    S = _shelter(tile, (112, 118, 122), rz, pane, 0.6, 0.62, (76, 72, 70))
    if S:
        def clips(ctx):
            return np.tile(np.array((250, 250, 250), float), (ctx.z.size, 1))
        S += nocut([box(tile, (a - 0.0035, 0.024, 4.3), (a + 0.0035, 0.028, 7.1), mat=clips) for a in np.arange(0.385, 0.790, 0.0215)])
    return S


def dark_glass(tile):
    """The commonest shelter of the villages: a dark green steel frame, clear glass, a flat light roof (photo Chotěšov (PJ), zastávka
    u hřbitova)"""
    return _shelter(tile, DARK_GREEN, lambda c: 9.8 + 0 * np.asarray(c), (214, 220, 214), 0.8, 0.60, (112, 88, 64))


def curved(tile):
    """Turquoise steel, sides and back of milky ribbed sheet, the roof one sheet bent down at both edges (photo Zruč-Senec, zastávka
    rozcestí 2)"""
    def rz(c):
        t = np.clip((np.asarray(c) - 0.070) / 0.075, -1, 1)
        return 9.0 + 2.2 * np.sqrt(np.clip(1 - t ** 2 * 0.92, 0, 1))

    def sheet(ctx):
        out = noisy((190, 214, 206), ctx, 4)
        out = np.where((np.mod(ctx.a, 0.014) < 0.005)[:, None], out - 14, out)
        return np.where((np.mod(ctx.a - 0.355, 0.44 / 3) < 0.010)[:, None], np.array(TURQUOISE, float), out)
    return _shelter(tile, TURQUOISE, rz, sheet, 0.7, 0.42, (118, 84, 60))


def barrels(tile):
    """Plasy: barrel bays side by side on dark green posts, yellowish sheets (photo Plasy, autobusová zastávka)"""
    return arched_shelter(tile, DARK_GREEN, b0=0.30, bays=4, w=0.135, sheet=(222, 214, 176), poster=False, bench=(136, 98, 66))


# ----------------------------------------------------------------- the two bus stations
def hlavni(tile):
    """Plzeň, Terminál Hlavní nádraží (2017): one broad white roof over the whole island, both halves rising from the gutter in the
    middle to a deep white edge, with grey roof windows beside the gutter, on concrete posts that spread upwards; light paving,
    dark railings at the stairs down (photo Pilseno, fervojstacia aŭtobusa stacio, 1)"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)

    def rz(c):
        return 14.0 + 1.9 * np.clip(c / EDGE, 0, 1)

    def sheet(ctx):
        out = np.where((ctx.n[:, 2] > 0.3)[:, None], noisy((232, 235, 238), ctx, 4), np.array((206, 208, 210), float))
        out = np.where((np.mod(ctx.a, 0.031) < 0.006)[:, None], out - 11, out)
        win = (np.abs(np.mod(ctx.a, 0.25) - 0.125) < 0.034) & (ctx.c > 0.022) & (ctx.c < 0.070)
        out = np.where((win & (ctx.n[:, 2] > 0.3))[:, None], np.array((142, 150, 156), float), out)
        return np.where((ctx.c < 0.006)[:, None], np.array((120, 126, 122), float), out)

    def fascia(ctx):
        out = np.tile(np.array((226, 228, 230), float), (ctx.z.size, 1))
        return np.where((np.mod(ctx.a, 0.125) < 0.005)[:, None], out - 40, out)
    S = [bus.platform(tile, (196, 194, 188), (226, 224, 218), joints=0.034), setts(tile, color=(112, 112, 114)),
         Solid(lambda p: sd_profile(p, a0, a1, 0.0, EDGE, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, EDGE - 0.007, 14.7), (a1, EDGE, 17.2), WHITE_EDGE, snow=True, mat=fascia)]
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(bar(tile, (a - 0.014, 0.0, bus.PLAT_Z), (a + 0.014, 0.022, 13.4), (186, 186, 182)))
        S.append(Solid(lambda p, a=a: sd_profile(p, a - 0.012, a + 0.012, 0.0, 0.070, lambda c: rz(c) - 0.7 - 0.0 * c, 1.2), (186, 186, 182), part=sp))
    if tile.end_a0:                                      # the railing round the stairs
        for z in (3.0, 4.9):
            S.append(bar(tile, (0.04, 0.074, z - 0.25), (0.21, 0.080, z + 0.25), (54, 58, 62)))
        for a in np.linspace(0.042, 0.208, 5):
            S.append(bar(tile, (a - 0.003, 0.074, bus.PLAT_Z), (a + 0.003, 0.080, 5.1), (54, 58, 62)))
    return S + number_post(tile, 0.40, (120, 126, 130)) + bus.furniture(tile, bench=(150, 112, 76))


WHITE_EDGE = (230, 232, 234)


def can(tile):
    """Plzeň, Centrální autobusové nádraží (CAN) at Husova: long narrow platforms under grey corrugated roofs that go up and down
    along the island in shallow gables with a rust-red edge, dark steel beams on broad white concrete posts, dark benches (photos
    Pilsen bus station; 01. and 02. Cenrální autobusové nádraží Plzeň; Plzeň, CAN (1))"""
    sp = side(tile)
    a0, a1 = ends(tile, 0.02)
    STEP, RISE, Z0 = 0.5, 3.0, 13.0

    def zr(a):
        return Z0 + RISE * (1 - np.abs(np.mod(a, STEP) - STEP / 2) / (STEP / 2))

    def slab(lo, hi, c0, c1):
        def fn(p):
            a, zz = p[0] / TW, p[2] / ZW
            d = np.maximum(np.maximum(a0 - a, a - a1) * TW, np.maximum(c0 * TW - p[1], p[1] - c1 * TW))
            z = zr(a)
            return np.maximum(d, np.maximum(z + lo - zz, zz - (z + hi)) * ZW * 0.85)
        return fn

    def sheet(ctx):
        out = noisy((150, 152, 150), ctx, 8)
        out = np.where((np.mod(ctx.a, 0.025) < 0.009)[:, None], out - 15, out)
        return np.where((np.abs(np.mod(ctx.a, STEP) - STEP / 2) < 0.009)[:, None], out + 26, out)
    S = [bus.platform(tile, (158, 154, 148), joints=0.036), Solid(slab(0.0, 0.9, 0.0, EDGE), mat=sheet, part=sp),
         Solid(slab(-0.5, 1.1, EDGE - 0.006, EDGE), (148, 78, 66), part=sp), Solid(slab(-1.3, 0.0, 0.060, 0.072), (54, 66, 78), part=sp)]
    for a in every(tile, STEP, 0.0) + ([0.03] if tile.end_a0 else []) + ([0.97] if tile.end_a1 else []):
        S.append(bar(tile, (max(a - 0.017, a0), 0.052, bus.PLAT_Z), (min(a + 0.017, a1), 0.080, 13.2), (222, 226, 226)))
    for m in (0.25, 0.75):
        if a0 <= m - 0.10 and m + 0.10 <= a1:
            for lo, hi in (((m - 0.09, 0.056, 3.2), (m + 0.09, 0.078, 3.8)), ((m - 0.09, 0.054, 4.8), (m + 0.09, 0.059, 5.8))):
                S.append(bar(tile, lo, hi, (84, 68, 58)))
            for s in (-0.08, 0.08):
                S.append(bar(tile, (m + s - 0.004, 0.056, bus.PLAT_Z), (m + s + 0.004, 0.074, 3.4), (58, 66, 72)))
    return S + number_post(tile, 0.36, (120, 126, 130))


def city_arches(tile):
    """The commonest shelter of Plzeň: a dark green frame, a row of three small barrel vaults of milky plastic, a back of green upright bars instead of glass, a poster case at one end
    (the list's count of the street view: about half of all shelters)"""
    S = arched_shelter(tile, (34, 78, 58), b0=0.33, bays=3, w=0.155, sheet=(222, 222, 206), poster=True, bench=(120, 88, 62))
    return S + nocut([box(tile, (a - 0.0016, 0.022, 1.6), (a + 0.0016, 0.026, 9.2), (52, 104, 78)) for a in np.arange(0.345, 0.79, 0.0165)]) if S else []


def folded(tile):
    """The hut of folded steel sheet, typical for the west of the kraj: dark green panels narrow at the floor and wide at the top, so the side walls lean outwards and the doorway between the
    two front panels is a trapezium, a flat slope of corrugated sheet rising to the road (photo Krašov (Bezvěrov), zastávka)"""
    b0, b1, col = 0.38, 0.76, (46, 104, 66)
    if not inside(tile, b0 - 0.04, b1 + 0.04):
        return []
    m0 = (b0 + b1) / 2

    def rz(c):
        return 9.6 + 1.7 * np.clip(np.asarray(c) / 0.13, 0, 1)

    def hut(p):                                           # leaning outwards by 0.03 on every side
        a, c, z = p[0] / TW, p[1] / TW, p[2] / ZW
        k = 0.030 * np.clip(z / 10, 0, 1.1)
        d = np.maximum(np.abs(a - m0) - (b1 - b0) / 2 - k, np.maximum(0.018 - c, c - 0.100 - k))
        return np.maximum(d * TW * 0.8, np.maximum(-z, z - rz(c)) * ZW * 0.7)

    def sheet(ctx):
        out = noisy(col, ctx, 7)
        out = np.where((np.mod(ctx.a, 0.075) < 0.004)[:, None], out - 16, out)
        door = (ctx.c > 0.060) & (np.abs(ctx.n[:, 1]) > 0.6) & (np.abs(ctx.a - m0) < 0.062 - 0.026 * np.clip(ctx.z / 9.0, 0, 1)) & (ctx.z < 9.4)
        return np.where(door[:, None], np.array((40, 34, 30), float), out)

    def roof(ctx):
        out = noisy((74, 128, 92), ctx, 6)
        return np.where((np.mod(ctx.a, 0.10) < 0.022)[:, None], np.array((206, 196, 128), float), np.where((np.mod(ctx.a, 0.017) < 0.006)[:, None], out - 18, out))
    return nocut([patch(tile, b0 - 0.05, b1 + 0.05), Solid(hut, mat=sheet, **part(tile)), Solid(lambda p: sd_profile(p, b0 - 0.045, b1 + 0.045, 0.0, EDGE, rz, 0.8), mat=roof, part=side(tile))])


SHELTERS = {"arches": city_arches, "green": green, "steel": steel, "citylight": city_light}
VILLAGE = {"glass": (idpk_legs, dark_glass, "paving"), "plastered": (idpk_legs, plastered, "verge"), "masonry": (idpk_legs, masonry, "verge"),
           "timber": (idpk_legs, timber, "verge"), "curved": (idpk_legs, curved, "paving"), "barrels": (idpk_legs, barrels, "paving"),
           "wing": (idpk_tube, wing, "paving"), "folded": (idpk_legs, folded, "verge")}
MODELS = {"plk_hlavni": clear(hlavni, (232, 235, 238)), "plk_can": clear(can, (150, 152, 150))}
for _x in (False, True):
    _e = "_bs" if _x else ""
    MODELS["plk_city" + _e] = village(pl_post, None, "paving", _x)
    for _n, _f in SHELTERS.items():
        MODELS[f"plk_city_{_n}{_e}"] = village(pl_post, _f, "paving", _x)
    for _g in ("verge", "paving"):
        MODELS[f"idpk_legs_{_g}{_e}"] = village(idpk_legs, None, _g, _x)
        MODELS[f"idpk_tube_{_g}{_e}"] = village(idpk_tube, None, _g, _x)
    for _n, (_s, _f, _g) in VILLAGE.items():
        MODELS[f"idpk_{_n}{_e}"] = village(_s, _f, _g, _x)

"""The ordinary road stops of the Moravskoslezský kraj (group StationsMSK): the yellow ODIS post with the shelters of the kraj, the city stops of Opava, Havířov, Karviná and Frýdek-Místek and the green
arch of the villages round them. -L the far kerb, -P the near one, -BS the shelter on the far kerb and the sign alone on the other.

After the list of the Moravskoslezský timetable session (stations_regular.md, orders A to N: 134 stops seen in Mapy.com's street view, looked at only, and on Wikimedia Commons). Most shelters of the kraj are those of the
IREDO and Zlín sets in other colours (`tinted`); its own are the white hut with the deep dark roof edge and the timber A of Bystřice.
"""
from __future__ import annotations

import numpy as np

import plk_road
import signs
from bus import EDGE
from core import Solid, TW, ZW, sd_box, sd_profile
from iredo_road import arched, box, curved, flat_glass, inside, nameplate, part, patch, tilted, timber, village
from metro import noisy, side
from pak_road import arched_shelter, litter, nocut
from zlk_road import tiled


def tinted(shelter, table, reach=60):
    """the same shelter in other colours: what is painted near a colour of `table` moves to its new one, shade and pattern with it"""
    def model(tile):
        out = []
        for s in shelter(tile):
            if s.mat is None:
                s.color = table.get(tuple(s.color), s.color)
            else:
                def mat(ctx, m=s.mat):
                    c = m(ctx)
                    done = np.zeros(len(c), bool)
                    for a, b in table.items():
                        on = ~done & (np.abs(c - np.array(a, float)).max(axis=1) < reach) & (np.abs((c - np.array(a, float)) - (c - np.array(a, float)).mean(axis=1, keepdims=True)).max(axis=1) < 9)
                        c = np.where(on[:, None], np.clip(c + np.array(b, float) - np.array(a, float), 0, 252), c)
                        done |= on
                    return c
                s.mat = mat
            out.append(s)
        return out
    model.__doc__ = shelter.__doc__
    return model


# ----------------------------------------------------------------- posts
def post(name, bin_=None, c=0.10):
    def draw(tile):
        S = signs.post(tile, name, c)
        return S + litter(tile, signs.head(tile, off=0.17), c - 0.020, bin_, z=0.3) if bin_ else S
    return draw


POSTS = {"odis": post("odis"), "opava": post("opava"), "havirov": post("havirov", (132, 138, 136)), "karvina": post("karvina", (62, 120, 80)), "arch": post("arch_green", (62, 120, 80))}


# ----------------------------------------------------------------- the kraj's own shelters
def white_hut(tile):
    """The commonest shelter of the kraj: three plastered walls, open in front, under a flat roof with a deep edge of dark brown boards all round, the white board with the stop's name on it, a bench along the back (photo
    Albrechtice (KA), zastávka vodojem)"""
    b0, b1 = 0.33, 0.79
    if not inside(tile, b0 - 0.03, b1 + 0.03):
        return []
    m = (b0 + b1) / 2

    def plaster(ctx):
        out = noisy((240, 236, 222), ctx, 7)
        return np.where((ctx.z < 1.6)[:, None], out - 46, out)

    def edge(ctx):
        out = noisy((92, 64, 50), ctx, 8)
        out = np.where((np.mod(ctx.a + ctx.c, 0.020) < 0.005)[:, None], out - 18, out)
        return np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((128, 122, 116), ctx, 8), out)

    def name(ctx):
        t = (np.abs(ctx.z - 10.7) < 0.36) & (np.abs(ctx.a - m) < 0.066) & (np.mod(ctx.a, 0.013) < 0.009)
        return np.where(t[:, None], np.array((40, 44, 60), float), np.array((248, 248, 246), float))
    S = [patch(tile, b0 - 0.03, b1 + 0.03), box(tile, (b0, 0.0, 0), (b1, 0.014, 9.6), mat=plaster), Solid(lambda p: sd_box(p, (b0 - 0.022, -0.010, 9.2), (b1 + 0.022, EDGE - 0.002, 11.6)), mat=edge, part=side(tile)),
         box(tile, (b0 + 0.02, 0.016, 2.4), (b1 - 0.02, 0.042, 3.1), (136, 94, 62)), box(tile, (m - 0.080, EDGE - 0.003, 9.7), (m + 0.080, EDGE + 0.003, 11.7), mat=name)]
    for a in (b0 + 0.008, b1 - 0.008):
        S.append(box(tile, (a - 0.009, 0.0, 0), (a + 0.009, 0.116, 9.4), mat=plaster))
    return nocut(S)


def a_frame(tile):
    """Bystřice: a small house that is all roof, a steep triangle of bright red sheet open to the road, brown boards behind, low log walls and benches on each side of the doorway (photo Bus stop shelter in Paseky Bystrice
    2026-03-15; the red roof: street view of u Cupka and u Baráků)"""
    m, half, top, foot = 0.57, 0.190, 15.2, 2.0
    if not inside(tile, m - half - 0.03, m + half + 0.03):
        return []

    def line(a):
        return top - (top - foot) * a / half

    def sheet(ctx):
        out = noisy((204, 58, 46), ctx, 9)
        out = np.where(((np.mod(ctx.z * 0.55 + ctx.c * 60, 1.0) < 0.16) | (np.mod(ctx.z * 0.55 - ctx.c * 60, 1.0) < 0.16))[:, None], out - 26, out)
        return np.where((ctx.c > EDGE - 0.003)[:, None], np.array((122, 80, 50), float), out)

    def roof(p):
        a, z = np.abs(p[0] / TW - m), p[2] / ZW
        d = np.maximum((a - half - 0.012) * TW, np.maximum(-0.006 * TW - p[1], p[1] - EDGE * TW))
        k = (z - line(a)) * 0.17 * ZW
        return np.maximum(np.maximum(d, np.maximum(-k, k - 1.3)), (foot - 0.8 - z) * ZW)

    def inner(p):
        a, z = np.abs(p[0] / TW - m), p[2] / ZW
        return np.maximum(np.maximum((z - line(a) + 0.4) * 0.17 * ZW, -p[2]), np.maximum(0.004 * TW - p[1], p[1] - 0.104 * TW))

    def boards(ctx):
        out = noisy((150, 98, 58), ctx, 10)
        out = np.where((np.mod(ctx.a, 0.018) < 0.004)[:, None], out - 24, out)
        out = np.where(((ctx.z < 4.4))[:, None], noisy((112, 72, 46), ctx, 10), out)
        out = np.where(((ctx.z < 4.4) & (np.mod(ctx.z, 1.1) < 0.3))[:, None], out - 22, out)
        door = (np.abs(ctx.a - m) < 0.050) & (ctx.z < 8.4) & (ctx.c > 0.095)
        return np.where(door[:, None], np.array((52, 40, 34), float), out)
    return nocut([patch(tile, m - half - 0.02, m + half + 0.02), Solid(inner, mat=boards, **part(tile)), Solid(roof, mat=sheet, part=side(tile))]
                 + [box(tile, (m + s * 0.105 - 0.038, 0.108, 2.2), (m + s * 0.105 + 0.038, 0.128, 2.9), (166, 116, 70)) for s in (-1, 1)])


GREEN, HGREEN, BLACK, FBLUE = (46, 92, 70), (62, 96, 80), (38, 40, 44), (34, 88, 190)
_dark = (62, 56, 54)


def havirov_arches(tile):
    """Havířov: dark green steel, glass, a row of shallow milky arches, a lit poster case at one end (street view Magistrát, střed)"""
    return arched_shelter(tile, HGREEN, b0=0.31, bays=4, w=0.115, sheet=(224, 228, 218), poster=True, bench=(140, 98, 64))


def karvina_black(tile):
    """Karviná: black square posts, a flat dark roof, glass, a lit poster case for one side wall, a wooden bench (street view univerzita, Poštovní)"""
    return plk_road._shelter(tile, BLACK, lambda c: 9.9 + 0 * np.asarray(c), (74, 78, 82), 0.8, 0.58, (150, 102, 64), poster=True)


def frydek_blue(tile):
    """Frýdek-Místek: a royal blue frame under a ribbed plastic roof bent a little at the front, an orange bench (photo Místek, zastávka Riviéra)"""
    def rz(c):
        c = np.asarray(c)
        return 9.4 + 1.9 * np.clip(c / 0.100, 0, 1) - 1.5 * np.clip((c - 0.100) / 0.042, 0, 1) ** 2

    def sheet(ctx):
        out = noisy((206, 214, 214), ctx, 4)
        out = np.where((np.mod(ctx.a, 0.016) < 0.005)[:, None], out - 18, out)
        return np.where((np.abs(np.mod(ctx.a - 0.36, 0.44 / 3)) < 0.007)[:, None], np.array(FBLUE, float), out)
    return plk_road._shelter(tile, FBLUE, rz, sheet, 0.7, 0.58, (232, 134, 52), roof_glass=0.12)


BROWN_ROOF, SHINGLE = (92, 66, 52), (112, 72, 54)
KINDS = {  # name -> (post, shelter, ground)
    "verge": ("odis", None, "verge"), "paving": ("odis", None, "paving"), "hut": ("odis", white_hut, "verge"), "glass": ("odis", tinted(flat_glass, {_dark: (128, 134, 138)}), "paving"),
    "timber": ("odis", tinted(timber, {(158, 62, 48): BROWN_ROOF}), "verge"), "arched": ("odis", arched, "paving"), "curved": ("odis", curved, "paving"),
    "nameplate": ("odis", tinted(nameplate, {(206, 92, 66): SHINGLE, (34, 92, 62): (136, 164, 52)}), "verge"), "tilted": ("odis", tilted, "paving"), "tiled": ("odis", tiled, "verge"), "aframe": ("odis", a_frame, "verge"),
    "opava": ("opava", None, "paving"), "opava_glass": ("opava", tinted(flat_glass, {_dark: GREEN, (222, 222, 218): (196, 206, 198)}), "paving"), "havirov": ("havirov", None, "paving"), "havirov_arched": ("havirov", havirov_arches, "paving"),
    "karvina": ("karvina", None, "paving"), "karvina_glass": ("karvina", karvina_black, "paving"), "frydek_glass": ("karvina", frydek_blue, "paving"), "arch": ("arch", None, "verge"),
}
MODELS = {}
for _k, (_p, _s, _g) in KINDS.items():
    for _x in (False, True):
        MODELS[f"msk_r_{_k}" + ("_bs" if _x else "")] = village(POSTS[_p], _s, _g, _x)

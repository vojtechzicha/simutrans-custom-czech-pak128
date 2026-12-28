"""Brno's stops with a look of their own (group StationsBrno), beside the ordinary ones of brno_city.py and the first four of brno.py: Mendlovo náměstí, Pisárky, Železniční,
Modřice smyčka, Tylova, Obřany Babická, Štefánikova čtvrť, Lesná Čertova rokle, and the two below ground, Líšeň Jírova and Západní brána.

After the list of the timetable session of 2026-12-28 (order_art_brno.md, section 8) and the pictures named per model: Wikimedia Commons for the two below ground, for the
others the photos on Mapy.com's stop cards, looked at only. 8-layout objects for one side, -L the far platform, -P the near one.
"""
from __future__ import annotations

import numpy as np

from brno_city import GROUNDS
from core import Solid, mirrored, sd_box, sd_capsule, sd_cyl_z, sd_profile
from iredo_road import GLASS, box, inside, part
from metro import EDGE, PLAT_H, ends, noisy, side
from metro_ug import LINE, TUBE, hall, lit, side_platforms, stairs
from msk_tram import railing
from pak_road import PAVE_Z, nocut, pavement
import signs

BLACK, WHITE = (38, 40, 44), (244, 244, 242)


def steps(tile, n, gap=0.02, offset=0.5):
    """positions along the tile, n a tile, that lie inside the platform"""
    a0, a1 = ends(tile, 0.02)
    return [(k + offset) / n for k in range(n) if a0 + gap < (k + offset) / n < a1 - gap]


# ----------------------------------------------------------------- in the street
def _paved(tile, base, strip):
    return [pavement(tile, base, strip)]


def slabs(tile):
    """thin white square slabs, each on one post in its middle, white benches under them, a red mast leaning over the platform"""
    S = []
    for a in steps(tile, 2):
        def top(ctx, a=a):
            rim = np.maximum(np.abs(ctx.a - a) / 0.150, np.abs(ctx.c - 0.074) / 0.066) > 0.86
            out = np.where((ctx.n[:, 2] > 0.6)[:, None], noisy((226, 228, 228), ctx, 4), np.array(WHITE, float))
            return np.where((rim & (ctx.n[:, 2] > 0.6))[:, None], np.array(WHITE, float), out)
        S += [Solid(lambda p, a=a: sd_box(p, (a - 0.150, 0.008, 11.6), (a + 0.150, 0.140, 12.7)), mat=top, part=side(tile)),
              Solid(lambda p, a=a: sd_cyl_z(p, a, 0.074, 0.011, PAVE_Z, 11.8), (232, 234, 234), **part(tile)),
              box(tile, (a - 0.095, 0.040, 2.4), (a - 0.018, 0.066, 3.3), WHITE), box(tile, (a + 0.018, 0.040, 2.4), (a + 0.095, 0.066, 3.3), WHITE)]
    if inside(tile, 0.40, 0.60):
        S.append(Solid(lambda p: sd_capsule(p, (0.485, 0.020, 0), (0.535, 0.020, 25.0), 0.75), (196, 48, 42), **part(tile)))
    return nocut(S)


def mendlovo_tram(tile):
    """Mendlovo náměstí, rebuilt 2022: brown-grey paving with a dark tactile strip (stop card 23034134; notes of 2022-2026)"""
    return _paved(tile, (158, 148, 138), (96, 92, 90)) + slabs(tile) + signs.tram(tile, "brno_tram_led", 0.105, 1.0)


def mendlovo_road(across=False):
    def model(tile):
        S = _paved(tile, (158, 148, 138), (96, 92, 90)) + slabs(tile) + signs.post(tile, "brno")
        if across:
            S += mirrored(_paved(tile, (158, 148, 138), (96, 92, 90)) + signs.across(lambda t: signs.post(t, "brno"), tile), part="front")
        return S
    model.road = True
    model.__doc__ = mendlovo_tram.__doc__
    return model


def zeleznicni(tile):
    """Železniční, on the new Plotní street (2021): one very long canopy of light grey steel, the glass roof rising towards the track, frames every few metres, panes at the back, black
    benches (stop card 24031768, May 2025)"""
    a0, a1 = ends(tile, 0.05)
    col = (186, 190, 192)

    def rz(c):
        return 10.4 + 2.4 * np.clip((np.asarray(c) - 0.008) / 0.134, 0, 1)

    def pane(ctx):
        out = noisy((176, 194, 200), ctx, 4)
        return np.where((np.mod(ctx.a + 1 / 24, 1 / 12) < 0.012)[:, None], np.array(col, float), out)
    S = GROUNDS["street"][0](tile) + [Solid(lambda p: sd_profile(p, a0, a1, 0.006, 0.142, rz, 0.5), mat=pane, part=side(tile), glass=0.25)]
    for c in (0.010, 0.138):
        S.append(Solid(lambda p, c=c: sd_profile(p, a0, a1, c - 0.005, c + 0.005, lambda q: rz(q) + 0.2, 1.2), col, **part(tile)))
    S.append(box(tile, (a0 + 0.01, 0.014, 1.6), (a1 - 0.01, 0.018, 9.6), GLASS, glass=0.55))
    for a in steps(tile, 6):
        S += [box(tile, (a - 0.006, 0.008, PAVE_Z), (a + 0.006, 0.022, 10.6), col), Solid(lambda p, a=a: sd_profile(p, a - 0.005, a + 0.005, 0.010, 0.140, lambda c: rz(c) - 0.5, 1.0), col, **part(tile))]
    for a in steps(tile, 2):
        S.append(box(tile, (a - 0.12, 0.034, 1.0), (a + 0.12, 0.058, 3.0), BLACK))
    return nocut(S) + signs.tram(tile, "brno_tram_led", 0.105, 1.0, short=True)


def tylova(tile):
    """Tylova: a glazed dark steel shed on a brown-red base wall under one steep roof of dark red ribbed sheet that rises to the track, its white side fascia a wedge, the departure board hanging
    from the high edge; platform with a red strip and a black railing (stop card 15205557, 2024 and 2025)"""
    make, _, cp, z = GROUNDS["street"]
    S = make(tile) + railing(tile, 0.006, BLACK, bars=False)
    b0, b1, dark = 0.22, 0.82, (58, 56, 58)
    if not inside(tile, b0 - 0.02, b1 + 0.02):
        return S + signs.tram(tile, "brno_tram", cp, z)

    def rz(c):
        return 9.4 + 7.2 * np.clip((np.asarray(c) - 0.004) / 0.140, 0, 1)

    def roof(ctx):
        out = noisy((136, 54, 48), ctx, 6)
        out = np.where((np.mod(ctx.a, 0.020) < 0.006)[:, None], out - 22, out)
        low = ctx.z < rz(ctx.c) + 1.5 - 0.75                                 # the fascia under the sheet, at the sides and along the high edge
        rim = (ctx.a < b0 - 0.024) | (ctx.a > b1 + 0.024) | (ctx.c > 0.142)
        return np.where((low & rim)[:, None], np.array((236, 234, 230), float), out)

    def wall(ctx):
        out = noisy((104, 62, 54), ctx, 8)
        u = np.mod(ctx.a - b0, (b1 - b0) / 8)
        out = np.where(((ctx.z > 3.4) & (u > 0.008))[:, None], np.array((164, 180, 184), float), out)
        return np.where(((ctx.z > 3.4) & ((u <= 0.008) | (np.abs(ctx.z - 3.7) < 0.3)))[:, None], np.array(dark, float), out)
    S += [Solid(lambda p: sd_profile(p, b0 - 0.03, b1 + 0.03, 0.002, 0.146, rz, 1.5), mat=roof, part=side(tile)), box(tile, (b0, 0.016, 0), (b1, 0.024, 9.4), mat=wall),
          box(tile, (b0 + 0.06, 0.036, 2.6), (b1 - 0.10, 0.062, 3.3), (120, 84, 62))]
    for a in (b0 + 0.004, b1 - 0.004):
        S += [Solid(lambda p, a=a: sd_profile(p, a - 0.004, a + 0.004, 0.018, 0.086, lambda c: 0 * c + 3.4, 3.4), (104, 62, 54), **part(tile)),
              Solid(lambda p, a=a: np.maximum(sd_box(p, (a - 0.003, 0.020, 3.4), (a + 0.003, 0.084, 13.2)), sd_profile(p, a - 0.01, a + 0.01, 0.0, 0.146, rz, 30)), (150, 166, 170), part=side(tile), glass=0.35, snow=False)]
    for a in np.linspace(b0 + 0.006, b1 - 0.006, 4):
        S.append(box(tile, (a - 0.006, 0.088, PAVE_Z), (a + 0.006, 0.100, 13.4), dark))
    led = lambda ctx: np.where(((np.mod(ctx.a, 0.022) < 0.014) & (np.abs(ctx.z - 14.0) < 0.5))[:, None], np.array((232, 48, 40), float), np.array((30, 30, 34), float))
    S.append(box(tile, (0.46, 0.138, 12.9), (0.58, 0.147, 15.1), mat=led))
    return nocut(S) + signs.tram(tile, "brno_tram", cp, z)


# ----------------------------------------------------------------- beside their own track
def _track(tile):
    return GROUNDS["track"][0](tile)


def modrice(tile):
    """Modřice, smyčka: one row of round grey columns that open into Y arms under a long milky curved roof with a dark blue edge, timber benches between them, red strips in the paving
    (panorama 100865347, 2023)"""
    a0, a1 = ends(tile, 0.05)
    c0, c1, cm = 0.120, 0.330, 0.222

    def rz(c):
        return 12.0 + 2.6 * np.sqrt(np.clip(1 - ((np.asarray(c) - cm) / 0.135) ** 2, 0, 1))

    def sheet(ctx):
        out = noisy((226, 226, 214), ctx, 5)
        out = np.where((np.mod(ctx.a, 1 / 6) < 0.010)[:, None], np.array((170, 176, 178), float), out)
        return np.where(((ctx.c < c0 + 0.012) | (ctx.c > c1 - 0.012) | (tile.end_a0 & (ctx.a < a0 + 0.012)) | (tile.end_a1 & (ctx.a > a1 - 0.012)))[:, None], np.array((38, 58, 120), float), out)
    S = _track(tile) + [Solid(lambda p: sd_profile(p, a0, a1, c0, c1, rz, 0.9), mat=sheet, part=side(tile), glass=0.12)]
    for a in steps(tile, 2):
        S.append(Solid(lambda p, a=a: sd_cyl_z(p, a, cm, 0.0135, 1.0, 8.6), (156, 160, 164), **part(tile)))
        for c, da in ((c0 + 0.02, -0.045), (c1 - 0.02, -0.045), (c0 + 0.02, 0.045), (c1 - 0.02, 0.045)):
            S.append(Solid(lambda p, a=a, c=c, da=da: sd_capsule(p, (a, cm, 8.2), (a + da, c, float(rz(c)) - 0.9), 0.55), (156, 160, 164), **part(tile)))
    if inside(tile, 0.38, 0.62):
        for a in (0.5,):
            S.append(box(tile, (a - 0.11, cm - 0.014, 2.6), (a + 0.11, cm + 0.014, 3.4), (164, 112, 70)))
    return nocut(S) + signs.tram(tile, "brno_tram", 0.300, 1.2, short=True)


def pavilion(wall, slab, edge, note):
    """a low waiting pavilion of DPMB: half open with a bench, half a closed cabin, under one thick flat slab"""
    def model(tile):
        S = _track(tile)
        b0, b1, bm, c0, c1 = 0.14, 0.88, 0.52, 0.112, 0.226
        if inside(tile, b0 - 0.03, b1 + 0.03):
            def panels(ctx):
                out = noisy(wall, ctx, 5)
                j = (np.mod(ctx.a - b0, 0.09) < 0.005) | (np.mod(ctx.c - c0, 0.057) < 0.004)
                return np.where((j & (ctx.n[:, 2] < 0.5))[:, None], out - 24, out)

            def roof(ctx):
                out = np.where((ctx.n[:, 2] > 0.5)[:, None], noisy(slab, ctx, 4), np.array(slab, float))
                return np.where(((ctx.n[:, 2] < 0.5) & (ctx.z < 11.4))[:, None], np.array(edge, float), out)
            S += [box(tile, (bm, c0, 0), (b1, c1, 10.6), mat=panels), box(tile, (b0, c0, 0), (bm, c0 + 0.010, 10.6), mat=panels), box(tile, (b0, c0, 0), (b0 + 0.010, c1 - 0.03, 10.6), mat=panels),
                  Solid(lambda p: sd_box(p, (b0 - 0.030, c0 - 0.016, 10.2), (b1 + 0.030, c1 + 0.040, 12.8)), mat=roof, part=side(tile)),
                  box(tile, (b0 + 0.04, c0 + 0.018, 2.8), (bm - 0.04, c0 + 0.050, 3.6), (160, 108, 66)), box(tile, (bm + 0.13, c1 - 0.001, 1.2), (bm + 0.21, c1 + 0.003, 8.6), tuple(int(v * 0.62) for v in wall))]
            S.append(box(tile, (b0 + 0.002, c1 + 0.014, 0), (b0 + 0.014, c1 + 0.026, 10.4), (120, 124, 128)))
        return nocut(S) + signs.tram(tile, "brno_tram", 0.290, 1.2)
    model.__doc__ = note
    return model


def certova_rokle(tile):
    """Lesná, Čertova rokle: the long pavilion of the loop: a flat white slab far out over thin posts, the wall behind painted all over with a red and white tram, a timber kiosk with a yellow
    door at one end (stop card 15205385, 2023 and 2024)"""
    a0, a1 = ends(tile, 0.05)
    c0, c1 = 0.100, 0.300
    S = _track(tile)

    def mural(ctx):
        out = noisy((222, 214, 196), ctx, 6)
        low, x = ctx.z < 1.6, ctx.a
        body = (ctx.z > 2.4) & (ctx.z < 7.8) & (x > 0.12) & (x < 0.80)
        out = np.where(body[:, None], np.array((228, 226, 222), float), out)
        out = np.where((body & (ctx.z < 4.4))[:, None], np.array((190, 52, 52), float), out)
        win = body & (ctx.z > 5.0) & (ctx.z < 7.0) & (np.mod(x, 0.075) > 0.014)
        out = np.where(win[:, None], np.array((92, 98, 108), float), out)
        swirl = (np.abs(ctx.z - 5.0 - 2.2 * np.sin(x * 19)) < 0.45) & ~win
        out = np.where(swirl[:, None], np.array((58, 56, 60), float), out)
        return np.where(low[:, None], np.array((176, 104, 78), float), out)
    S += [box(tile, (a0 + 0.02, c0 + 0.022, 0), (a1 - 0.02, c0 + 0.036, 9.8), mat=mural),
          Solid(lambda p: sd_box(p, (a0, c0 - 0.010, 9.8), (a1, c1, 11.3)), mat=lambda ctx: np.where((ctx.n[:, 2] > 0.5)[:, None], noisy((214, 212, 204), ctx, 6), np.array(WHITE, float)), part=side(tile))]
    for a in steps(tile, 3):
        S.append(box(tile, (a - 0.005, c1 - 0.022, 0), (a + 0.005, c1 - 0.012, 9.9), (196, 198, 198)))
    if tile.end_a1:
        def kiosk(ctx):
            out = noisy((138, 92, 58), ctx, 8)
            out = np.where((np.mod(ctx.a + ctx.c, 0.016) < 0.004)[:, None], out - 16, out)
            return np.where(((np.abs(ctx.a - (a1 - 0.16)) < 0.032) & (ctx.z < 8.0) & (np.abs(ctx.n[:, 1 if tile.orient == 1 else 0]) > 0.5))[:, None], np.array((232, 188, 62), float), out)
        S.append(box(tile, (a1 - 0.24, c0 + 0.036, 0), (a1 - 0.03, c0 + 0.120, 9.8), mat=kiosk))
    elif inside(tile, 0.3, 0.7):
        S.append(box(tile, (0.30, c0 + 0.046, 2.8), (0.70, c0 + 0.076, 3.5), (160, 108, 66)))
    return nocut(S) + signs.tram(tile, "brno_tram", 0.290, 1.2)


def pisarky(tile):
    """Pisárky, under the road bridge of Žabovřeská: the deck over the platform on a row of thick bright blue round columns, blue cross beams reaching over the tracks with the sky between them, a light
    railing (stop card 15206009, 2023 and 2025)"""
    blue, sp = (34, 92, 204), side(tile)
    a0, a1 = ends(tile, 0.0)
    S = _track(tile)

    def deck(ctx):
        out = noisy((104, 104, 106), ctx, 7)
        out = np.where((np.abs(ctx.c - 0.150) < 0.004)[:, None] & (np.mod(ctx.a, 0.25) < 0.14)[:, None], np.array((236, 236, 230), float), out)
        kerb = (ctx.c > 0.292) | (ctx.c < 0.020)
        return np.where((kerb | (ctx.n[:, 2] < 0.5))[:, None], noisy((198, 196, 190), ctx, 5), out)
    S.append(Solid(lambda p: sd_box(p, (a0, -0.01, 18.2), (a1, 0.312, 20.0)), mat=deck, part=sp))
    S.append(Solid(lambda p: sd_box(p, (a0, 0.300, 20.0), (a1, 0.312, 22.4)), (206, 204, 198), part=sp, snow=False))
    S += nocut([Solid(lambda p: sd_box(p, (a0, 0.262, 16.4), (a1, 0.290, 18.2)), blue, part=sp, snow=False)])
    for a in steps(tile, 3, gap=0.0):
        S += nocut([Solid(lambda p, a=a: sd_cyl_z(p, a, 0.276, 0.024, 1.0, 16.6), blue, part=sp, snow=False),
                    Solid(lambda p, a=a: sd_box(p, (a - 0.012, 0.290, 16.4), (a + 0.012, 1.0, 18.0)), blue, part="front", snow=False)])
    return S + signs.tram(tile, "brno_tram_led", 0.330, 1.2, short=True)


# ----------------------------------------------------------------- below ground, on railway tiles
LETTERS = {"Z": ("###", "..#", ".#.", "#..", "###"), "Á": (".#.", "#.#", "###", "#.#", "#.#"), "A": (".#.", "#.#", "###", "#.#", "#.#"), "P": ("##.", "#.#", "##.", "#..", "#.."), "D": ("##.", "#.#", "#.#", "#.#", "##."),
           "N": ("#.#", "###", "###", "#.#", "#.#"), "Í": (".#.", ".#.", ".#.", ".#.", ".#."), "B": ("##.", "#.#", "##.", "#.#", "##."), "R": ("##.", "#.#", "##.", "#.#", "#.#"), "J": ("..#", "..#", "..#", "#.#", ".#."),
           "O": (".#.", "#.#", "#.#", "#.#", ".#."), "V": ("#.#", "#.#", "#.#", "#.#", ".#."), " ": ("...",) * 5, "L": ("#..", "#..", "#..", "#..", "###"), "I": (".#.", ".#.", ".#.", ".#.", ".#."), "Š": ("###", "#..", "###", "..#", "###"),
           "E": ("###", "#..", "##.", "#..", "###"), "Ň": ("#.#", "###", "###", "#.#", "#.#")}


def word(ctx, tile, text, z, a=0.5):
    """where the letters of `text` lie on a wall that faces the viewer, a letter 3 x 5 pixels of the finished picture; it reads from left to right in both directions of the track"""
    from core import STRETCH
    x = (ctx.a - a) * 64 * (1 if tile.orient == 1 else -1)                    # to the right on the screen
    k = np.floor(x + len(text) * 2).astype(int)
    r = np.floor((z - ctx.z) * STRETCH[1]).astype(int)
    on = np.zeros(k.shape, bool)
    for i, ch in enumerate(text):
        g = np.array([[q == "#" for q in row] for row in LETTERS[ch]])
        q = k - 4 * i
        ok = (q >= 0) & (q < 3) & (r >= 0) & (r < 5)
        on |= ok & g[np.clip(r, 0, 4), np.clip(q, 0, 2)]
    return on


def _under(solids):
    """a metro station's solids without what belongs to the metro: the third rail, the lit direction sign, the yellow information stand"""
    out = [s for s in solids if s.color not in ((222, 176, 34), (236, 172, 40)) and s.lit != lit(LINE["-"])]
    for s in out:
        s.ground = True
    return out


def zapadni_brana(tile):
    """Západní brána (2022): an island in a deep pit of bare light grey concrete, the sun falling in stripes through the glass roof (left out: a cutaway), the name in black capitals on the wall, bright yellow edges,
    a row of square concrete columns, black escalators, dark benches with yellow ends (Commons, Tramvajová zastávka Západní brána 01-07, January 2023)"""
    def concrete(ctx, h):
        out = noisy((200, 197, 190), ctx, 6)
        out = np.where((np.mod(ctx.a, 1 / 3) < 0.006)[:, None], out - 26, out)
        out = np.where(((np.mod(ctx.a, 1 / 12) < 0.010) & (np.mod(h, 3.4) < 0.5))[:, None], out - 14, out)
        sun = np.mod(ctx.a * 3 + h / 14, 1) < 0.30
        out = np.where((sun & (h > 5))[:, None], out + 24, out)
        return np.where(word(ctx, tile, "ZÁPADNÍ BRÁNA", 12.5)[:, None], np.array((30, 30, 32), float), np.clip(out, 0, 248))
    S = hall(tile, line="-", clad=concrete, floor_c=(158, 154, 150), columns=dict(n=2, size=(0.085, 0.085), c=0.0, color=(188, 185, 178), rail=None), end=(176, 173, 166), h=20.0, stair=False,
             bench=(98, 52, 44), tube=None)
    ce = 0.5 - EDGE
    S.append(Solid(lambda p: sd_box(p, (0, ce - 0.060, PLAT_H - 0.2), (1, ce - 0.018, PLAT_H + 0.14)), (238, 196, 40), part=side(tile), snow=False))
    stairs(tile, S, width=0.13, top=15.0, color=(58, 58, 62))
    return _under(S) + signs.tram(tile, "brno_tram_led", 0.300, PLAT_H, short=True, off=0.46)


def jirova_below(tile):
    """Líšeň, Jírova (1998): a covered cutting under the square, two side platforms of polished grey slabs, one row of square concrete columns between the tracks, walls of large grey blocks with shop fronts and
    graffiti, the lamp tubes in rows, the black name board (Commons, Underground tram station in Brno-Líšeň 1-5; stop card 15205181, 2023)"""
    def blocks(ctx, h):
        out = noisy((168, 166, 156), ctx, 8)
        row = np.floor(h / 3.0)
        out = np.where(((np.mod(h, 3.0) < 0.35) | (np.mod(ctx.a + 0.0625 * np.mod(row, 2), 0.125) < 0.006))[:, None], out - 24, out)
        shop = (ctx.a > 0.08) & (ctx.a < 0.34) & (h > 2.4) & (h < 11.0)
        out = np.where(shop[:, None], np.where((np.mod(ctx.a - 0.08, 0.065) < 0.008)[:, None] | (np.abs(h - 9.2) < 0.4)[:, None], np.array((226, 226, 222), float), np.array((132, 150, 156), float)), out)
        g = (np.abs(ctx.a - 0.80) < 0.13) & (np.abs(h - 6.0 - 1.4 * np.sin(ctx.a * 40)) < 2.2)
        out = np.where(g[:, None], np.array((206, 72, 118), float), out)
        out = np.where((g & (np.abs(h - 6.0 - 1.4 * np.sin(ctx.a * 40)) < 0.7))[:, None], np.array((246, 236, 232), float), out)
        board = (np.abs(ctx.a - 0.53) < 0.215) & (np.abs(h - 13.4) < 2.4)
        out = np.where(board[:, None], np.array((26, 26, 30), float), out)
        return np.where((board & word(ctx, tile, "JÍROVA", 14.8, 0.53))[:, None], np.array((246, 246, 246), float), out)
    S = side_platforms(tile, line="-", clad=blocks, floor_c=(162, 160, 152), columns=dict(n=3, size=0.075, color=(186, 182, 170), h=10.0), end=(120, 118, 110), h=18.0, bench=(120, 84, 58), tube=None)
    S += [Solid(lambda p, a=a: sd_box(p, (a - 0.055, 0.064, 16.2), (a + 0.055, 0.078, 16.9)), part=side(tile), lit=lit(TUBE)) for a in (0.10, 0.35, 0.60, 0.85) if not tile.near]
    return _under(S) + signs.tram(tile, "brno_tram_led", 0.300, PLAT_H, short=True)


zapadni_brana.underground = jirova_below.underground = True
zapadni_brana.island = True
for _m in (mendlovo_tram, zeleznicni, tylova):
    _m.road = True
for _m in (zeleznicni, tylova):
    _m.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 16.0}
modrice.rooflights = pisarky.rooflights = certova_rokle.rooflights = {"lo": 0.28, "hi": 0.45, "zmin": 13.0}

babicka = pavilion((206, 206, 202), (236, 236, 232), (222, 88, 44), "Obřany, Babická: light grey panels under a white slab with an orange-red edge (panorama 105084979, 2023)")
stefanikova = pavilion((84, 88, 94), (96, 100, 106), (226, 96, 44), "Štefánikova čtvrť: the same pavilion in dark grey with an orange-red band (panorama 105080481, 2023)")

MODELS = {"brno_mendlovo_tram": mendlovo_tram, "brno_mendlovo_road": mendlovo_road(), "brno_mendlovo_road_bs": mendlovo_road(True), "brno_zeleznicni": zeleznicni, "brno_tylova": tylova, "brno_modrice": modrice,
          "brno_babicka": babicka, "brno_stefanikova": stefanikova, "brno_certova_rokle": certova_rokle, "brno_pisarky": pisarky, "brno_zapadni_brana": zapadni_brana, "brno_jirova_below": jirova_below}

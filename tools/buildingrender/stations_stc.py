"""Station buildings of the Středočeský kraj as 1x1 station extensions, on stationkit.py: the
frame of stations.py (street front at large y, platforms at small y).

After photographs of vlakemjednoduse.cz, archiweb.cz (Příbram bus station) and Czech
Wikipedia (Benešov, Příbram, Čerčany) looked at on 2026-12-22, named per model. Long buildings
are shortened to one tile, or cut into Hall + Wing. Left out: Mladá Boleslav hl.n. (a new
building is under way since 2024), Kladno and Rakovník (only photos from before their
rebuilding were found).
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stationkit import (apron, block, board, capsule, chimney, clock, letters, paint, rusticate, seen, track_roof)
from stations import DARK, box, gutter, row
from stations_olk import arches, flat_roof
from village import flat, gable_prism, hip_prism, m, season_snow, sheet_metal, tiles

RED_TILE, SLATE, ZINC = (190, 84, 62), (92, 96, 102), (136, 142, 146)


# ----------------------------------------------------------------- Kolín
KW = (240, 240, 236)


def kolin_hall(rot, snow):
    """Kolín, the hall of the 1950s after its renewal: white, a high block with three great
    windows of dark panes, a thin canopy over the wide steps, a lower block with a dark roof edge on
    its right (photo Kolín 2020-06-11 35)"""
    y0, y1 = 0.26, 0.70
    glass, bar = (66, 86, 108), (54, 58, 64)

    def hall(ctx):
        out = flat(KW, 3)(ctx)
        for f in "SN":
            on = seen(ctx, f) & (ctx.z > m(5.4)) & (ctx.z < m(9.6))
            for c in (0.20, 0.42, 0.64):
                w = on & (np.abs(ctx.x - c) < 0.092)
                out = paint(out, w, glass)
                out = paint(out, w & ((np.mod(ctx.x - c, 0.046) < 0.006) | (np.abs(ctx.z - m(8.2)) < 0.5)), bar)
        door = seen(ctx) & (ctx.z < m(3.4)) & (ctx.x > 0.42) & (ctx.x < 0.72)
        out = paint(out, door, (52, 60, 70))
        out = paint(out, door & (np.mod(ctx.x, 0.05) < 0.006), (150, 156, 160))
        post = seen(ctx) & (ctx.z > m(1.5)) & (ctx.z < m(2.7)) & (ctx.x < 0.36) & (np.mod(ctx.x, 0.11) > 0.025)
        return paint(out, post, (84, 62, 54))

    def right(ctx):
        out = flat(KW, 3)(ctx)
        win = (seen(ctx) | seen(ctx, "E")) & (ctx.z > m(3.6)) & (ctx.z < m(5.6)) & (np.abs(ctx.x - 0.92) < 0.045)
        out = paint(out, win, glass)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(7.6)), (84, 88, 92))
    return [rot.solid(box(-0.05, 0.78, y0, y1, 0, m(10.8)), mat=hall), flat_roof(rot, -0.05, 0.78, y0, y1, m(11.1), (150, 152, 150)),
            gutter(rot, -0.05, 0.79, y0 - 0.008, y1 + 0.008, m(10.8), m(0.3), (214, 216, 214)),
            rot.solid(box(0.78, 1.05, y0 + 0.02, y1 + 0.06, 0, m(8.3)), mat=right), flat_roof(rot, 0.78, 1.05, y0 + 0.02, y1 + 0.06, m(8.3), (96, 100, 104)),
            rot.solid(box(-0.05, 0.80, y1, y1 + 0.13, m(3.9), m(4.4)), (222, 224, 222), snow=True),
            rot.solid(box(0.10, 0.80, y1, y1 + 0.10, 0, m(0.3)), (166, 162, 156)), rot.solid(box(0.08, 0.82, y1, y1 + 0.15, 0, m(0.15)), (176, 172, 166)),
            board(rot, 0.10, 0.30, y1 + 0.131, m(4.4), m(5.4))] + apron(rot, y0, y1, (150, 148, 146))


def kolin_wing(rot, snow):
    """Kolín, a piece of the long two-storey wing: white, rows of dark windows, a flat roof
    with a dark edge (photo Kolín 2024-02 17)"""
    y0, y1 = 0.30, 0.70
    return block(rot, snow, -0.05, 1.05, y0, y1, m(7.4), KW, sheet_metal((112, 116, 120)), trim=(206, 208, 206), glass=(66, 80, 98),
                 floors=((m(1.3), m(3.0)), (m(4.6), m(6.3))), xs=row(6), w=0.085, shape="flat", frame=0.004,
                 bands=((m(6.9), m(7.4), (84, 88, 92)),)) + apron(rot, y0, y1, (150, 148, 146))


# ----------------------------------------------------------------- Nymburk
def nymburk(rot, snow):
    """Nymburk hl.n.: pale yellow, three storeys between two corner towers whose brown boarded
    attics carry flat pyramid roofs with wide eaves, a brick-red base, the dark timber roof over the
    first platform (photos of March 2025, 15 and 46)"""
    y0, y1 = 0.28, 0.72
    wall, brown, base = (240, 222, 164), (112, 72, 52), (164, 82, 62)
    fl = ((m(1.6), m(3.4)), (m(4.9), m(6.6)), (m(7.9), m(9.3)))
    S = block(rot, snow, 0.22, 0.78, y0 + 0.02, y1 - 0.02, m(10.4), wall, sheet_metal((78, 76, 78)), floors=fl, n=5, w=0.042, socle=base, socle_z=m(1.2),
              rise=m(1.6), doors=((0.5, 0.12, m(3.0)),), cornice=(222, 202, 150))

    def attic(ctx, out):
        on = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(11.0))
        out = paint(out, on, brown)
        return paint(out, on & (np.mod(ctx.x + ctx.y, 0.03) < 0.006), (78, 50, 38))
    for x0, x1 in ((0.03, 0.24), (0.76, 0.97)):
        S += block(rot, snow, x0, x1, y0, y1, m(12.4), wall, sheet_metal((78, 76, 78)), floors=fl, n=2, w=0.042, socle=base, socle_z=m(1.2), shape="hip",
                   rise=m(1.7), over=0.035, ridge=0.1, extra=attic)
    S += [chimney(rot, 0.38, 0.5, m(10.4), m(13.4)), chimney(rot, 0.62, 0.5, m(10.4), m(13.4)), board(rot, 0.41, 0.59, y1 - 0.02, m(6.9), m(7.7)),
          rot.solid(box(0.40, 0.60, y1 - 0.02, y1 + 0.06, m(3.2), m(3.6)), (96, 74, 60), snow=True)]
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.4), 0.15, (96, 88, 82), (70, 50, 42), 7) + apron(rot, y0, y1, (120, 118, 116))


# ----------------------------------------------------------------- Beroun
BW = (214, 208, 194)


def beroun_hall(rot, snow):
    """Beroun: the hall block in pale stone, its front a deep light frame round the great dark
    window of stained glass, the clock above and glass doors below, red and grey letters on the roof;
    two-storey wings on both sides (photo Beroun 2025-04 01)"""
    y0, y1, H = 0.24, 0.74, m(10.6)

    def front(ctx):
        out = flat(BW, 4)(ctx)
        f = seen(ctx)
        frame = f & (ctx.x > 0.25) & (ctx.x < 0.75) & (ctx.z > m(3.6)) & (ctx.z < m(8.6))
        out = paint(out, f & (ctx.x > 0.235) & (ctx.x < 0.765) & (ctx.z < m(9.0)), (236, 232, 222))
        cells = np.sin(ctx.x * 190.0 + np.floor(ctx.z / 2.2) * 2.4) * np.sin(ctx.z * 1.9 + np.floor(ctx.x * 40))
        out = paint(out, frame, (72, 76, 92))
        out = paint(out, frame & (cells > 0.35), (118, 124, 150))
        out = paint(out, frame & (cells < -0.55), (132, 84, 84))
        out = paint(out, frame & ((np.mod(ctx.x - 0.25, 0.0625) < 0.005) | (np.mod(ctx.z, m(1.0)) < 0.5)), (44, 46, 52))
        door = f & (ctx.x > 0.25) & (ctx.x < 0.75) & (ctx.z < m(3.0))
        out = paint(out, door, (76, 84, 92))
        out = paint(out, door & (np.mod(ctx.x - 0.25, 0.0625) < 0.007), (176, 180, 180))
        back = seen(ctx, "N") & (ctx.z > m(5.0)) & (ctx.z < m(8.6)) & (np.mod(ctx.x, 0.08) > 0.02)
        return clock(ctx, paint(out, back, (96, 108, 118)), 0.5, m(9.75), 3.4, dial=BW, rim=(120, 116, 108))
    S = [rot.solid(box(0.21, 0.79, y0, y1, 0, H), mat=front), flat_roof(rot, 0.21, 0.79, y0, y1, H + m(0.3), (142, 142, 140)),
         gutter(rot, 0.205, 0.795, y0 - 0.006, y1 + 0.010, H, m(0.3), (236, 232, 222)),
         letters(rot, 0.36, 0.41, y1 - 0.02, H + m(0.3), H + m(1.5), (206, 64, 44), 0.06, 0.9),
         letters(rot, 0.43, 0.63, y1 - 0.02, H + m(0.5), H + m(1.3), (96, 98, 102))]
    for x0, x1 in ((-0.05, 0.21), (0.79, 1.05)):
        S += _beroun_side(rot, snow, x0, x1, 2)
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.6), 0.13, (168, 174, 180), (31, 77, 184), 5) + apron(rot, y0, y1, (178, 170, 156))


def _beroun_side(rot, snow, x0, x1, n):
    return block(rot, snow, x0, x1, 0.28, 0.69, m(7.6), BW, sheet_metal((146, 146, 142)), trim=(196, 190, 176), glass=(74, 84, 92),
                 floors=((m(1.2), m(3.0)), (m(4.7), m(6.4))), xs=row(n, max(x0, 0), min(x1, 1)), w=0.105, shape="flat", frame=0.004, mullion=0.003)


def beroun_wing(rot, snow):
    """Beroun, a piece of the two-storey wings (photo Beroun 2025-04 01)"""
    return _beroun_side(rot, snow, -0.05, 1.05, 8) + track_roof(rot, 0.0, 1.0, 0.28, m(4.6), 0.15, (168, 174, 180), (31, 77, 184), 5) \
        + apron(rot, 0.28, 0.69, (178, 170, 156))


# ----------------------------------------------------------------- Kralupy nad Vltavou
def kralupy(rot, snow):
    """Kralupy nad Vltavou: a wall of glass leaning out over the street between light ribs, a
    sloping copper-green sheet roof with the town's name on it, below the slab a recessed ground
    floor of grey marble with lit glass doors (photo Kralupy 2024-09 15)"""
    y0, y1, zs, zt = 0.26, 0.66, m(4.2), m(10.4)

    def glass_wall(p):
        lean = 0.05 * np.clip((p[2] / ZW - zs) / (zt - zs), 0, 1)
        return np.maximum(sd_box(p, (0.02, y0, zs), (0.98, y1 + 0.10, zt)), (p[1] / TW - (y1 + 0.04 + lean)) * TW * 0.9)

    def glazing(ctx):
        out = flat((124, 146, 162), 5)(ctx)
        sky = np.clip((ctx.z - zs) / (zt - zs), 0, 1)[:, None]
        out = out + sky * np.array((26, 24, 18), float)
        f = np.abs(ctx.n[:, 1]) > 0.5
        out = paint(out, f & (np.mod(ctx.x - 0.02, 0.08) < 0.010), (222, 224, 222))
        out = paint(out, f & (np.abs(ctx.z - m(7.6)) < 0.5), (196, 200, 200))
        return paint(out, np.abs(ctx.n[:, 0]) > 0.7, (206, 204, 196))

    def ground(ctx):
        out = flat((132, 136, 132), 14)(ctx)
        f = seen(ctx)
        d = f & (ctx.z < m(3.0)) & (np.mod(ctx.x - 0.10, 0.27) < 0.17) & (ctx.x > 0.10) & (ctx.x < 0.90)
        out = paint(out, d, (214, 190, 116))
        return paint(out, d & (np.mod(ctx.x, 0.034) < 0.006), (96, 100, 100))
    copper = season_snow(sheet_metal((104, 122, 108), 0.024), snow, 0.4)

    def roof(p):
        return np.maximum(sd_box(p, (0.02, y0, zt), (0.98, y1 + 0.10, zt + m(2.3))),
                          (p[2] / ZW - zt - (y1 + 0.095 - p[1] / TW) * 50.0) * 0.7)
    return [rot.solid(box(0.05, 0.95, y0, y1, 0, zs), mat=ground), rot.solid(box(0.0, 1.0, y0 - 0.01, y1 + 0.10, zs - m(0.5), zs), (216, 214, 206), snow=True),
            rot.solid(glass_wall, mat=glazing), rot.solid(roof, mat=copper),
            letters(rot, 0.26, 0.74, y1 - 0.08, zt + m(2.3), zt + m(3.3), (228, 228, 224), 0.030)] \
        + track_roof(rot, 0.0, 1.0, y0, m(5.0), 0.13, (150, 146, 138), (44, 87, 150), 5) + apron(rot, y0, y1, (158, 154, 148))


# ----------------------------------------------------------------- Lysá nad Labem
def lysa(rot, snow):
    """Lysá nad Labem: a long two-storey house in pale greenish yellow with white surrounds,
    two cross gables with carved bargeboards, a grey sheet roof, the roof on white posts along the
    first platform (photos of September 2023, 104 and 105)"""
    y0, y1 = 0.29, 0.70
    wall, fl = (226, 220, 184), ((m(1.0), m(3.0)), (m(4.7), m(6.3)))
    roof = sheet_metal((126, 132, 138))
    S = block(rot, snow, 0.0, 1.0, y0, y1, m(7.4), wall, roof, floors=fl, n=9, w=0.042, socle=(198, 182, 142), socle_z=m(0.7), rise=m(1.9),
              doors=((0.5, 0.07, m(2.9)),))

    def tri(ctx, out):
        w = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(9.3)) & (ctx.z < m(10.1)) & (np.abs(np.mod(ctx.x - 0.10, 0.50) - 0.12) < 0.012)
        return paint(out, w, (74, 86, 100))
    for xc in (0.22, 0.72):
        S += block(rot, snow, xc - 0.115, xc + 0.115, y0 - 0.015, y1 + 0.022, m(8.6), wall, roof, floors=fl + ((m(7.2), m(8.3)),), n=2, w=0.042,
                   socle=(198, 182, 142), socle_z=m(0.7), shape="y", rise=m(2.2), over=0.03, gable=tri)
    return S + [board(rot, 0.40, 0.58, y1, m(6.5), m(7.2)), chimney(rot, 0.47, 0.5, m(8.8), m(10.8), (214, 204, 180))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.2), 0.14, (130, 136, 140), (232, 232, 224), 8) + apron(rot, y0, y1, (150, 146, 140))


# ----------------------------------------------------------------- Poděbrady
PC, PB = (238, 234, 208), (184, 82, 58)


def _brick(ctx):
    out = flat(PB, 12)(ctx)
    r = np.floor(ctx.z / 1.0)
    s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
    return np.where(((np.mod(ctx.z, 1.0) < 0.22) | (np.mod(s + (r % 2) * 0.012, 0.024) < 0.003))[:, None], np.array((206, 132, 108), float), out)


def podebrady_hall(rot, snow):
    """Poděbrady (1931): a low front of red brick with VÝCHOD and VSTUP, a cream slab with a
    strip of windows over it, above them the cream hall with one long window and the clock tower on
    the left, the turquoise pylon before the entrance (photo Poděbrady 2025-03 26)"""
    y0, y1 = 0.24, 0.78

    def ground(ctx):
        out = _brick(ctx)
        f = seen(ctx)
        for a, b in ((0.14, 0.36), (0.60, 0.82)):
            on = f & (ctx.x > a) & (ctx.x < b) & (ctx.z < m(3.1))
            out = paint(out, on, (62, 48, 42))
            out = paint(out, on & (np.mod(ctx.x, 0.036) < 0.006), (120, 96, 80))
        slit = f & (ctx.z > m(1.2)) & (ctx.z < m(2.8)) & ((ctx.x > 0.42) & (ctx.x < 0.56) | (ctx.x > 0.86)) & (np.mod(ctx.x, 0.034) < 0.014)
        return paint(out, slit, (60, 66, 72))

    def strip(ctx):
        out = flat(PC, 3)(ctx)
        on = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(4.2)) & (ctx.z < m(5.3)) & (np.mod(ctx.x + ctx.y, 0.075) > 0.012)
        return paint(out, on, (86, 98, 104))

    def hall(ctx):
        out = flat(PC, 3)(ctx)
        for f in "SN":
            on = seen(ctx, f) & (ctx.z > m(7.0)) & (ctx.z < m(8.9)) & (ctx.x > 0.19) & (ctx.x < 0.85)
            out = paint(out, on, (88, 100, 108))
            out = paint(out, on & (np.mod(ctx.x - 0.19, 0.055) < 0.008), (110, 72, 56))
        return out

    def tower(ctx):
        return clock(ctx, clock(ctx, flat(PC, 3)(ctx), 0.09, m(12.2), 4.6, "S"), 0.43, m(12.2), 4.6, "W", axis="y")
    return [rot.solid(box(0.0, 1.0, y0, y1, 0, m(3.7)), mat=ground), rot.solid(box(-0.01, 1.01, y0 - 0.01, y1 + 0.05, m(3.7), m(4.1)), PC, snow=True),
            rot.solid(box(0.0, 1.0, y0 + 0.02, y1 - 0.04, m(4.1), m(5.7)), mat=strip), flat_roof(rot, 0.0, 1.0, y0 + 0.02, y1 - 0.04, m(5.7), (152, 150, 142)),
            rot.solid(box(0.14, 0.90, 0.34, 0.66, m(5.6), m(10.4)), mat=hall), flat_roof(rot, 0.14, 0.90, 0.34, 0.66, m(10.65), (158, 156, 148)),
            gutter(rot, 0.135, 0.905, 0.335, 0.665, m(10.4), m(0.25), PC),
            rot.solid(box(0.02, 0.16, 0.36, 0.50, m(5.6), m(13.6)), mat=tower), flat_roof(rot, 0.02, 0.16, 0.36, 0.50, m(13.6), (158, 156, 148)),
            board(rot, 0.44, 0.60, 0.66, m(9.2), m(10.0)), rot.solid(box(0.485, 0.535, y1 + 0.06, y1 + 0.09, 0, m(5.0)), (128, 194, 178)),
            letters(rot, 0.17, 0.33, y1 + 0.045, m(4.1), m(4.8), (120, 74, 58), 0.026), letters(rot, 0.63, 0.79, y1 + 0.045, m(4.1), m(4.8), (120, 74, 58), 0.026)] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.0), 0.15, (112, 124, 108), (60, 102, 80), 6) + apron(rot, y0, y1, (160, 150, 138))


def podebrady_rotunda(rot, snow):
    """Poděbrady, the southern end: the glass rotunda in a turquoise frame under a cream ring, on a
    brick base, between a cream two-storey house and a low brick wing (photo Poděbrady 2025-03 23)"""
    xc, yc, r, frame = 0.56, 0.62, 0.20, (52, 140, 128)

    def drum(ctx):
        ang = np.arctan2(ctx.y - yc, ctx.x - xc)
        out = flat(PC, 3)(ctx)
        g = (ctx.z > m(1.0)) & (ctx.z < m(7.0))
        out = paint(out, g, (92, 112, 122))
        panel = g & (ctx.z > m(4.6)) & (ctx.z < m(5.9))
        k = np.floor(ang / (np.pi / 6))
        out = paint(out, panel & (np.mod(k, 2) == 0), (232, 234, 230))
        out = paint(out, panel & (np.mod(k, 2) == 1), (38, 142, 96))
        bar = g & ((np.mod(ang, np.pi / 6) < 0.075) | (np.abs(np.mod(ctx.z - m(1.0), m(1.2)) - 0.3) < 0.3))
        out = paint(out, bar, frame)
        return np.where((ctx.z < m(1.0))[:, None], _brick(ctx), out)
    y0 = 0.28
    S = block(rot, snow, -0.05, 0.42, y0, 0.68, m(7.0), PC, sheet_metal((146, 144, 136)), trim=(206, 204, 180), glass=(74, 100, 100),
              floors=((m(1.4), m(3.0)), (m(4.4), m(6.0))), xs=(0.08, 0.27), w=0.12, shape="flat", frame=0.004)
    return S + [rot.solid(box(0.60, 1.05, y0, 0.66, 0, m(4.2)), mat=_brick), gutter(rot, 0.60, 1.05, y0 - 0.01, 0.675, m(4.2), m(1.0), PC),
                flat_roof(rot, 0.60, 1.05, y0, 0.66, m(5.2), (152, 150, 142)),
                rot.solid(lambda p: sd_cyl_z(p, xc, yc, r, 0, m(7.0)), mat=drum), rot.solid(lambda p: sd_cyl_z(p, xc, yc, r + 0.015, m(7.0), m(8.7)), PC),
                rot.solid(lambda p: sd_cyl_z(p, xc, yc, r - 0.01, m(8.7), m(8.8)), (158, 156, 148), snow=True)] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.0), 0.15, (112, 124, 108), (60, 102, 80), 6) + apron(rot, y0, 0.68, (160, 150, 138))


# ----------------------------------------------------------------- Český Brod
def cesky_brod(rot, snow):
    """Český Brod: pinkish plaster cut by rows of cream bands, a brick-red base, big round-headed
    windows on the ground floor, a steep orange tile roof with a wide middle gable that carries the
    clock and two corner gables (photos of July 2024, 09 and 24)"""
    y0, y1, H = 0.27, 0.71, m(9.2)
    wall, cream, base, roof = (222, 176, 146), (244, 222, 186), (176, 82, 60), tiles((222, 118, 74), 1.8)
    fl = ((m(5.6), m(7.0)), (m(7.6), m(8.8)))

    def striped(ctx, out):
        s = (np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.z, m(0.85)) < m(0.26)) & (ctx.z > m(1.4))
        win = np.abs(out - np.array((96, 56, 48), float)).sum(-1) < 60
        return paint(out, s & ~win, cream)

    def walls(n, xs, w):
        a, b = arches(xs, w, m(1.5), m(3.0), (84, 66, 62), cream), arches(xs, w, m(1.5), m(3.0), (84, 66, 62), cream, -1)
        return lambda ctx, out: b(ctx, a(ctx, striped(ctx, out)))
    kw = dict(wall=wall, roof=roof, trim=cream, glass=(96, 56, 48), floors=fl, socle=base, socle_z=m(1.2), w=0.034, frame=0.006, mullion=None)
    S = block(rot, snow, 0.0, 1.0, y0, y1, m(6.4), rise=m(2.6), n=8, extra=walls(4, (0.07, 0.93), 0.085), **{**kw, "floors": fl[:1]})
    S += block(rot, snow, 0.16, 0.84, y0, y1, H, rise=m(3.0), n=7, extra=walls(5, row(5, 0.24, 0.76), 0.070), **kw)

    def tri(ctx, out):
        out = striped(ctx, out)
        return clock(ctx, out, 0.5, m(11.6), 4.4)
    S += block(rot, snow, 0.33, 0.67, y0 - 0.01, y1 + 0.03, H, shape="y", rise=m(4.6), n=4, over=0.012, gable=tri,
               extra=walls(3, row(3, 0.33, 0.67), 0.078), **kw)
    for xc in (0.215, 0.785):
        S += block(rot, snow, xc - 0.055, xc + 0.055, y0 - 0.005, y1 + 0.02, H, shape="y", rise=m(2.4), n=1, over=0.010, gable=striped,
                   extra=walls(1, (xc,), 0.062), **kw)
    return S + [board(rot, 0.42, 0.58, y1 + 0.03, m(4.4), m(5.2))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.4), 0.15, (150, 152, 152), (228, 224, 210), 6) + apron(rot, y0, y1 + 0.03, (178, 158, 142))


# ----------------------------------------------------------------- Úvaly
def uvaly(rot, snow):
    """Úvaly: white walls under steep blue-grey sheet roofs: the high middle house with its hipped
    mansard, the half-round turret on its right and low wings (photos Úvaly 00 and 15)"""
    y0, y1 = 0.28, 0.70
    wall, sheet = (232, 234, 234), sheet_metal((126, 152, 168))
    kw = dict(wall=wall, roof=sheet, trim=(250, 250, 248), glass=(82, 74, 72), socle=(178, 180, 180), socle_z=m(0.8), w=0.040)
    S = block(rot, snow, 0.0, 1.0, y0, y1, m(4.4), floors=((m(1.3), m(3.0)),), n=8, rise=m(2.6), shape="hip", ridge=0.7, **kw)
    S += block(rot, snow, 0.28, 0.66, y0 - 0.02, y1 + 0.02, m(7.6), floors=((m(1.3), m(3.0)), (m(4.6), m(6.2))), n=4, shape="hip", ridge=0.25,
               rise=m(5.0), doors=((0.47, 0.06, m(2.7)),), **kw)
    tx, ty, tr = 0.74, 0.60, 0.105

    def drum(ctx):
        out = flat(wall, 3)(ctx)
        ang = np.arctan2(ctx.y - ty, ctx.x - tx)
        return paint(out, (np.mod(ang, 0.7) < 0.36) & (ctx.z > m(4.4)) & (ctx.z < m(6.0)), (82, 74, 72))

    def cone(p):
        r = np.hypot(p[0] - tx * TW, p[1] - ty * TW)
        z = p[2] / ZW
        return np.maximum(np.maximum((r - (tr + 0.018) * TW * np.clip((m(10.0) - z) / m(3.4), 0, 1)) * 0.8, (m(6.6) - z) * ZW), (z - m(9.8)) * ZW)
    S += [rot.solid(lambda p: sd_cyl_z(p, tx, ty, tr, 0, m(6.6)), mat=drum), rot.solid(cone, mat=season_snow(sheet, snow, 0.4)),
          board(rot, 0.36, 0.52, y1 + 0.02, m(6.4), m(7.2)), chimney(rot, 0.40, 0.46, m(10.0), m(13.4), (206, 206, 204))]
    return S + apron(rot, y0, y1, (176, 160, 142))


# ----------------------------------------------------------------- Kutná Hora
def kutna_hora(rot, snow):
    """Kutná Hora hl.n.: orange brick with sandstone corners and surrounds, tall white windows, the
    middle bay under a dark red timber gable, a dark roof on red eaves (photo Kutná Hora 2024-05 29)"""
    y0, y1, H = 0.27, 0.71, m(8.0)
    brick, stone, red = (202, 136, 100), (214, 192, 146), (152, 36, 34)
    fl = ((m(1.6), m(3.8)), (m(5.6), m(7.1)))
    kw = dict(wall=brick, roof=sheet_metal((86, 84, 86)), trim=stone, glass=(222, 224, 220), floors=fl, socle=(196, 176, 134), socle_z=m(1.3), w=0.036,
              frame=0.012, bands=((m(4.4), m(4.8), stone), (m(7.6), m(8.0), stone)), mullion=0.006, noise=14.0)
    S = block(rot, snow, 0.02, 0.98, y0, y1, H, rise=m(1.8), n=8, over=0.030, extra=rusticate(0.02, 0.98, stone, 0.030), **kw)
    S.append(gutter(rot, -0.012, 1.012, y0 - 0.032, y1 + 0.032, H, m(0.3), red))

    def tri(ctx, out):
        out = paint(out, np.ones(ctx.z.size, bool), red)
        out = paint(out, np.mod(ctx.x, 0.02) < 0.004, (112, 26, 26))
        return paint(out, (np.abs(ctx.z - m(9.8)) < 1.4) & (np.abs(np.abs(ctx.x - 0.5) - 0.018) < 0.010), (238, 232, 220))
    S += block(rot, snow, 0.38, 0.62, y0 - 0.02, y1 + 0.03, m(8.8), shape="y", rise=m(3.0), n=2, over=0.028, gable=tri,
               extra=rusticate(0.38, 0.62, stone, 0.034), doors=((0.5, 0.075, m(3.4)),), door=(112, 62, 40), **{**kw, "floors": fl[1:]})
    return S + [board(rot, 0.41, 0.59, y1 + 0.03, m(4.2), m(5.1))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.6), 0.15, (104, 100, 98), (35, 80, 168), 5) + apron(rot, y0, y1, (140, 136, 130))


# ----------------------------------------------------------------- Čelákovice
def celakovice(rot, snow):
    """Čelákovice: pale plaster under red sheet: the three-storey house with its pyramid roof, the
    two-storey one beside it, the new pavilion clad in dark brown boards with the town's name, the
    folded olive green canopy over the platform (photos of March 2026, 68, 82 and 14)"""
    y0, y1 = 0.28, 0.70
    wall, red = (226, 220, 204), sheet_metal((172, 62, 58))
    kw = dict(wall=wall, roof=red, trim=(246, 244, 236), glass=(84, 92, 100), w=0.044, socle=(190, 184, 172), socle_z=m(0.7))
    fl = ((m(1.2), m(3.0)), (m(4.4), m(6.1)), (m(7.5), m(9.0)))
    S = block(rot, snow, 0.34, 0.66, y0, y1, m(10.0), floors=fl, n=3, shape="hip", ridge=0.1, rise=m(3.4), **kw)
    S += block(rot, snow, 0.02, 0.34, y0 + 0.02, y1 - 0.02, m(7.0), floors=fl[:2], n=3, shape="hip", ridge=0.35, rise=m(2.4), **kw)

    def clad(ctx):
        out = flat((104, 58, 50), 6)(ctx)
        out = np.where((np.mod(ctx.x + ctx.y, 0.022) < 0.005)[:, None], np.array((74, 40, 36), float), out)
        gap = seen(ctx) & (ctx.x > 0.78) & (ctx.x < 0.86) & (ctx.z < m(3.0))
        out = paint(out, gap, (150, 172, 160))
        name = seen(ctx) & (ctx.x > 0.87) & (ctx.x < 0.99) & (np.abs(ctx.z - m(2.9)) < 1.0) & (np.mod(ctx.x, 0.018) < 0.012)
        return paint(out, name, (232, 226, 214))
    olive = (170, 178, 84)
    S += [rot.solid(box(0.68, 1.0, y0 + 0.02, y1 + 0.03, 0, m(3.9)), mat=clad), flat_roof(rot, 0.68, 1.0, y0 + 0.02, y1 + 0.03, m(3.9), (120, 116, 110)),
          board(rot, 0.42, 0.58, y1, m(6.4), m(7.2)), chimney(rot, 0.18, 0.5, m(8.0), m(10.6))]
    S.append(rot.solid(box(0.0, 1.0, y0 - 0.15, y0, m(3.7), m(4.2)), (206, 202, 190), snow=True))

    def fold(p):
        k = np.abs(np.mod(p[0] / TW, 0.25) - 0.125) / 0.125
        return np.maximum(sd_box(p, (0.0, y0 - 0.16, m(2.9)), (1.0, y0 - 0.145, m(4.4))), (m(3.7) - m(0.8) * k - p[2] / ZW) * 0.6)
    S.append(rot.solid(fold, olive))
    for x in row(4):
        S.append(rot.solid(box(x - 0.012, x + 0.012, y0 - 0.14, y0 - 0.12, 0, m(3.7)), (190, 184, 170)))
    return S + apron(rot, y0, y1, (170, 160, 146))


# ----------------------------------------------------------------- Karlštejn
def karlstejn(rot, snow):
    """Karlštejn: cream plaster with rusticated sandstone corners on a stone base, an attic of dark
    timber framing, a slate roof with a broad cross gable, KARLŠTEJN on the end wall (photos of
    October 2024, 04, 08 and 42)"""
    y0, y1, H = 0.27, 0.72, m(9.4)
    wall, stone, wood = (240, 232, 214), (206, 172, 146), (92, 62, 48)
    slate = tiles((88, 92, 96), 1.8, 0.86)

    def attic(ctx, out):
        on = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(8.0))
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = paint(out, on & ((np.mod(s, 0.035) < 0.008) | (ctx.z < m(8.25)) | (ctx.z > m(9.1))), wood)
        return rusticate(0.17, 0.83, stone, 0.030)(ctx, out)
    fl = ((m(1.6), m(3.3)), (m(5.2), m(7.0)))
    kw = dict(wall=wall, roof=slate, trim=stone, glass=(96, 76, 66), floors=fl, w=0.056, socle=(150, 146, 142), socle_z=m(1.2), frame=0.008,
              bands=((m(4.2), m(4.6), stone),))
    S = block(rot, snow, 0.17, 0.83, y0, y1, H, n=5, rise=m(2.6), over=0.035, extra=attic, **kw)

    def tri(ctx, out):
        w = (np.mod(ctx.x, 0.035) < 0.008) | (np.abs(ctx.z - m(10.2)) < 0.5)
        return paint(out, w, wood)
    S += block(rot, snow, 0.34, 0.66, y0 - 0.015, y1 + 0.03, H, n=2, shape="y", rise=m(3.4), over=0.035, extra=attic, gable=tri,
               doors=((0.5, 0.06, m(2.9)),), **kw)
    S += [board(rot, 0.42, 0.58, y1 + 0.03, m(7.2), m(7.9)), chimney(rot, 0.28, 0.5, m(10.6), m(13.2))]
    for x0, x1 in ((0.0, 0.17), (0.83, 1.0)):       # the low houses beside it
        S += block(rot, snow, x0, x1, y0 + 0.06, y1 - 0.06, m(3.6), wall, sheet_metal((112, 110, 106)), floors=((m(1.2), m(2.6)),), n=1, w=0.06, rise=m(0.8))
    return S + track_roof(rot, 0.0, 1.0, y0, m(4.2), 0.15, (104, 104, 106), (62, 58, 60), 6) + apron(rot, y0, y1, (152, 148, 142))


# ----------------------------------------------------------------- Benešov, Čerčany
def _gabled_pair(rot, snow, wall, trim, roof, posts, sheet, sign_z):
    """the houses of the line to Tábor: a three-storey gabled house at one end, a second gable
    in the middle, two storeys between them"""
    y0, y1 = 0.28, 0.71
    fl = ((m(1.3), m(3.2)), (m(4.6), m(6.3)), (m(7.7), m(9.2)))
    kw = dict(wall=wall, roof=roof, trim=trim, glass=(92, 72, 62), w=0.038, socle=(196, 176, 140), socle_z=m(0.8), frame=0.010,
              bands=((m(3.9), m(4.25), trim), (m(6.9), m(7.2), trim)))
    S = block(rot, snow, 0.0, 1.0, y0 + 0.02, y1 - 0.02, m(6.9), floors=fl[:2], n=9, rise=m(2.0), **kw)
    q = rusticate(0.72, 0.98, trim, 0.020, m(20.0))
    S += block(rot, snow, 0.72, 0.98, y0 - 0.01, y1 + 0.02, m(10.0), floors=fl, n=2, shape="y", rise=m(2.6), over=0.03, extra=q, **kw)
    S += block(rot, snow, 0.26, 0.48, y0, y1 + 0.01, m(8.0), floors=fl[:2], n=2, shape="y", rise=m(2.4), over=0.025, **kw)
    return S + [board(rot, 0.77, 0.93, y1 + 0.02, *sign_z), chimney(rot, 0.60, 0.5, m(8.0), m(10.4), (206, 152, 116))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.2), 0.15, sheet, posts, 6) + apron(rot, y0, y1, (156, 150, 142))


def benesov(rot, snow):
    """Benešov u Prahy: warm yellow with cream surrounds and pilasters under red roofs, a red
    verandah along the platform (photo Benešov u Prahy, železniční stanice, August 2025)"""
    return _gabled_pair(rot, snow, (246, 206, 122), (252, 242, 214), tiles((178, 68, 58), 1.8), (150, 60, 52), (176, 74, 64), (m(3.9), m(4.8)))


def cercany(rot, snow):
    """Čerčany: lemon yellow with white surrounds under green roofs, a grey-green verandah (photo
    Čerčany, železniční stanice, August 2025)"""
    return _gabled_pair(rot, snow, (246, 224, 132), (252, 250, 232), sheet_metal((92, 122, 108)), (84, 108, 98), (110, 132, 120), (m(6.9), m(7.7)))


# ----------------------------------------------------------------- Příbram
def pribram(rot, snow):
    """Příbram: bright yellow walls in a frame of red brick, stepped brickwork under the eaves, a
    middle gable with a round window, a grey roof with a row of pale chimneys (photo Vlak Arriva
    vlaky ve stanici Příbram)"""
    y0, y1, H = 0.28, 0.71, m(8.0)
    yellow, red = (246, 196, 72), (190, 62, 36)
    fl = ((m(1.6), m(3.4)), (m(5.2), m(6.8)))

    def trimmed(edges, top):
        def f(ctx, out):
            wall = np.abs(ctx.n[:, 2]) < 0.5
            teeth = wall & (ctx.z > top - m(0.9)) & (ctx.z < top - m(0.3) + m(0.3) * (np.mod(ctx.x + ctx.y, 0.024) < 0.012))
            out = paint(out, teeth | (wall & (ctx.z > top - m(0.35))), red)
            for e in edges:
                out = paint(out, (np.abs(ctx.n[:, 1]) > 0.7) & (np.abs(ctx.x - e) < 0.013), red)
            return out
        return f
    kw = dict(wall=yellow, roof=sheet_metal((142, 146, 150)), trim=red, glass=(214, 220, 222), floors=fl, w=0.038, socle=red, socle_z=m(1.2), frame=0.010,
              bands=((m(4.1), m(4.7), red),), mullion=0.004)
    S = block(rot, snow, 0.02, 0.98, y0, y1, H, n=9, rise=m(2.2), extra=trimmed((0.03, 0.27, 0.73, 0.97), H), doors=((0.5, 0.06, m(2.8)),), **kw)

    def tri(ctx, out):
        edge = np.abs(np.abs(ctx.x - 0.5) / 0.13 + (ctx.z - m(8.6)) / m(2.6) - 0.90) < 0.10
        out = paint(out, edge, red)
        d = np.hypot((ctx.x - 0.5) * TW, (ctx.z - m(9.4)) * ZW)
        return paint(paint(out, d < 3.6, red), d < 2.2, (232, 214, 190))
    S += block(rot, snow, 0.37, 0.63, y0 - 0.01, y1 + 0.022, m(8.6), n=3, shape="y", rise=m(2.6), over=0.022, gable=tri, extra=trimmed((0.38, 0.62), m(8.6)), **kw)
    S += [chimney(rot, x, 0.5, m(9.6), m(11.8), (236, 216, 168)) for x in (0.12, 0.24, 0.78, 0.88)]
    return S + [board(rot, 0.43, 0.57, y1 + 0.022, m(4.1), m(4.9))] \
        + track_roof(rot, 0.0, 1.0, y0, m(4.4), 0.15, (150, 150, 152), (170, 60, 40), 7) + apron(rot, y0, y1, (156, 150, 142))


# ----------------------------------------------------------------- bike tower
def biketower(rot, snow):
    """The bike tower that stands at Beroun, Lysá nad Labem, Poděbrady and other stations: a glass
    drum round a steel rack full of bicycles, on a pale concrete base with the blue entrance under
    a glass awning (photos Beroun 2024-10 02, Lysá nad Labem 2023-09 43 and 94)"""
    xc, yc, r, H = 0.5, 0.5, 0.20, m(11.6)

    def glass(ctx):
        ang = np.arctan2(ctx.y - yc, ctx.x - xc)
        out = flat((142, 172, 188), 8)(ctx)
        bikes = (np.mod(ctx.z, m(1.15)) < m(0.62)) & (np.mod(ang + np.floor(ctx.z / m(1.15)) * 0.07, 0.26) < 0.17)
        out = paint(out, bikes, (92, 106, 118))
        tint = np.floor(ang / 0.26) + np.floor(ctx.z / m(1.15)) * 3
        out = paint(out, bikes & (np.mod(tint, 5) == 0) & (np.mod(ctx.z, m(1.15)) < m(0.3)), (182, 70, 56))
        out = paint(out, bikes & (np.mod(tint, 7) == 1) & (np.mod(ctx.z, m(1.15)) < m(0.3)), (48, 96, 176))
        bar = (np.mod(ang, np.pi / 6) < 0.05) | (np.mod(ctx.z - m(1.2), m(2.6)) < 0.7)
        out = paint(out, bar, (206, 214, 218))
        return paint(out, ctx.z > H - m(0.7), (72, 88, 104))

    def base(ctx):
        out = flat((206, 202, 192), 6)(ctx)
        ang = np.arctan2(ctx.y - yc, ctx.x - xc)
        return paint(out, (np.mod(ang, 0.5) < 0.34) & (ctx.z > m(0.5)) & (ctx.z < m(1.6)), (150, 176, 186))
    blue = (26, 74, 160)

    def entry(ctx):
        out = flat(blue, 4)(ctx)
        d = seen(ctx) & (np.abs(ctx.x - xc) < 0.035) & (ctx.z < m(2.3))
        return paint(out, d, (222, 206, 120))
    return [rot.solid(lambda p: sd_cyl_z(p, xc, yc, r + 0.008, 0, m(1.9)), mat=base), rot.solid(lambda p: sd_cyl_z(p, xc, yc, r, m(1.9), H), mat=glass),
            rot.solid(lambda p: sd_cyl_z(p, xc, yc, r + 0.010, H, H + m(0.35)), (188, 196, 200), snow=True),
            rot.solid(box(xc - 0.10, xc + 0.10, yc + 0.12, yc + 0.225, 0, m(2.8)), mat=entry),
            rot.solid(box(xc - 0.15, xc + 0.15, yc + 0.12, yc + 0.275, m(2.9), m(3.1)), (164, 200, 206), snow=True),
            board(rot, xc - 0.09, xc + 0.09, yc + 0.268, m(3.1), m(4.0), blue)] + apron(rot, 0.30, 0.72, (176, 168, 156), (176, 168, 156))


# ----------------------------------------------------------------- bus station buildings
def pribram_bus_house(rot, snow):
    """Příbram bus station (2009): a two-storey glass front in grey steel under a slanting deck of
    mesh, the orange box at its upper right corner, the high mesh screen with the town's arms and the
    orange wall with NÁDRAŽÍ on the left (photos of archiweb.cz, 2, 4 and 16)"""
    y0, y1 = 0.28, 0.70
    orange, steel, mesh = (232, 104, 34), (150, 158, 164), (176, 182, 186)

    def glass(ctx):
        out = flat((104, 134, 156), 8)(ctx)
        wall = np.abs(ctx.n[:, 2]) < 0.5
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, ctx.y)
        out = paint(out, wall & (ctx.z < m(3.6)) & (np.mod(s, 0.06) > 0.03), (72, 92, 110))
        out = paint(out, wall & ((np.mod(s - 0.28, 0.06) < 0.006) | (np.abs(ctx.z - m(3.8)) < 1.0) | (ctx.z > m(7.6))), (210, 216, 218))
        inside = seen(ctx) & (ctx.z > m(4.4)) & (ctx.z < m(7.0)) & (ctx.x > 0.52) & (ctx.x < 0.66)
        return paint(out, inside & (np.mod(ctx.x, 0.06) > 0.012), (186, 104, 78))

    def deck(p):
        top = m(8.0) + m(1.3) * (p[0] / TW - 0.24) / 0.6
        return np.maximum(sd_box(p, (0.24, y0 - 0.02, m(7.6)), (0.86, y1 + 0.05, m(9.8))), (np.maximum(p[2] / ZW - top - m(0.45), top - m(0.45) - p[2] / ZW)) * 0.9)

    def lattice(ctx):
        out = flat(mesh, 6)(ctx)
        k = np.mod(ctx.x * 40 + ctx.z * 0.55, 2.0)
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (k < 0.4), (112, 120, 126))

    def screen(ctx):
        out = flat((178, 188, 194), 6)(ctx)
        bar = (np.mod(ctx.z, m(1.0)) < 0.7) | (np.mod(ctx.x, 0.038) < 0.006)
        out = paint(out, bar, (120, 130, 138))
        arms = seen(ctx) & (ctx.z > m(10.4)) & (ctx.z < m(14.0)) & (ctx.x > 0.13)
        out = paint(out, arms, (246, 246, 244))
        out = paint(out, arms & (np.abs(ctx.x - 0.20) < 0.026) & (ctx.z > m(11.9)) & (ctx.z < m(13.6)), (196, 44, 44))
        out = paint(out, arms & (np.abs(ctx.x - 0.20) < 0.026) & (ctx.z > m(11.9)) & (ctx.z < m(12.4)), (60, 132, 72))
        out = paint(out, arms & (np.abs(ctx.z - m(11.1)) < 0.9) & (np.mod(ctx.x, 0.02) < 0.013) & (ctx.x > 0.15), (150, 60, 60))
        return paint(out, seen(ctx) & (ctx.x < 0.10) & (ctx.z > m(13.2)) & (np.mod(ctx.z, m(0.8)) > 0.8), (190, 60, 50))

    def wall(ctx):
        out = flat(orange, 6)(ctx)
        out = np.where((np.mod(ctx.z, m(0.7)) < 0.4)[:, None], out - 22, out)
        return paint(out, seen(ctx) & (np.mod(ctx.x + 0.02, 0.055) < 0.030) & (np.abs(ctx.z - m(1.9)) < m(0.7)), (92, 90, 92))
    return [rot.solid(box(0.24, 0.84, y0, y1, 0, m(8.0)), mat=glass), rot.solid(deck, mat=lattice, snow=True),
            rot.solid(box(0.80, 0.98, y0 + 0.04, y1 + 0.03, m(4.4), m(7.8)), orange, snow=True),
            rot.solid(box(0.845, 0.945, y1 + 0.03, y1 + 0.034, m(5.2), m(7.0)), (196, 206, 212)),
            rot.solid(box(0.84, 0.98, y0 + 0.04, y1, 0, m(4.4)), (206, 204, 198)),
            rot.solid(box(0.07, 0.27, 0.60, 0.625, 0, m(15.0)), mat=screen), rot.solid(box(0.0, 0.24, 0.63, 0.66, 0, m(3.6)), mat=wall, snow=True),
            capsule(rot, (0.09, 0.59, 0), (0.09, 0.59, m(15.0)), 0.7, steel), capsule(rot, (0.25, 0.59, 0), (0.25, 0.59, m(15.0)), 0.7, steel)] \
        + apron(rot, y0, y1, (188, 184, 176), (176, 172, 166))


def melnik_bus_house(rot, snow):
    """Mělník bus station: a white block with tall panels of glass bricks, a little clock tower on its
    roof, AUTOBUSOVÉ NÁDRAŽÍ MĚLNÍK in blue, a brick wing with blue windows on the right (photo
    Mělník 2025-03 50)"""
    y0, y1 = 0.30, 0.70
    white, blue = (242, 242, 238), (40, 84, 160)

    def hall(ctx):
        out = flat(white, 3)(ctx)
        for f in "SN":
            for a, b in ((0.14, 0.28), (0.44, 0.58)):
                on = seen(ctx, f) & (ctx.x > a) & (ctx.x < b) & (ctx.z > m(1.0)) & (ctx.z < m(5.4))
                out = paint(out, on, (186, 196, 196))
                out = paint(out, on & ((np.mod(ctx.x, 0.018) < 0.005) | (np.mod(ctx.z, 1.8) < 0.5)), (132, 144, 146))
        door = seen(ctx) & (ctx.x > 0.30) & (ctx.x < 0.42) & (ctx.z < m(3.0))
        out = paint(out, door, blue)
        out = paint(out, door & (np.mod(ctx.x, 0.03) > 0.008), (96, 118, 136))
        name = seen(ctx) & (ctx.x > 0.10) & (ctx.x < 0.60) & (np.abs(ctx.z - m(6.4)) < 1.4) & (np.mod(ctx.x, 0.024) < 0.016)
        return paint(out, name, (46, 112, 190))

    def turret(ctx):
        out = flat(white, 3)(ctx)
        g = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(7.6)) & (ctx.z < m(9.6))
        out = paint(out, g, (120, 144, 160))
        return clock(ctx, out, 0.36, m(8.6), 4.0, dial=(120, 144, 160), rim=(240, 240, 240))

    def brick(ctx):
        out = flat((176, 92, 72), 14)(ctx)
        w = (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(2.2)) & (ctx.z < m(3.3)) & (np.mod(ctx.x + ctx.y, 0.11) < 0.075)
        out = paint(out, w, (110, 130, 150))
        return paint(out, (np.abs(ctx.n[:, 2]) < 0.5) & (ctx.z > m(4.0)), blue)
    return [rot.solid(box(0.04, 0.66, y0, y1, 0, m(7.2)), mat=hall), flat_roof(rot, 0.04, 0.66, y0, y1, m(7.2), (156, 156, 152)),
            rot.solid(box(0.27, 0.45, 0.42, 0.60, m(7.2), m(9.9)), mat=turret), rot.solid(box(0.25, 0.47, 0.40, 0.62, m(9.9), m(10.3)), white, snow=True),
            rot.solid(box(0.66, 0.98, y0 + 0.02, y1 + 0.04, 0, m(4.5)), mat=brick), flat_roof(rot, 0.66, 0.98, y0 + 0.02, y1 + 0.04, m(4.5), (132, 130, 128)),
            rot.solid(box(0.06, 0.64, y1, y1 + 0.10, m(3.4), m(3.8)), (74, 80, 88), snow=True)] \
        + [rot.solid(box(x - 0.006, x + 0.006, y1 + 0.082, y1 + 0.094, 0, m(3.4)), (74, 80, 88)) for x in (0.10, 0.28, 0.44, 0.60)] \
        + apron(rot, y0, y1, (178, 142, 124), (178, 142, 124))


MODELS = {f"stc_{k}": v for k, v in dict(
    kolin_hall=kolin_hall, kolin_wing=kolin_wing, nymburk=nymburk, beroun_hall=beroun_hall, beroun_wing=beroun_wing, kralupy=kralupy, lysa=lysa,
    podebrady_hall=podebrady_hall, podebrady_rotunda=podebrady_rotunda, cesky_brod=cesky_brod, uvaly=uvaly, kutna_hora=kutna_hora,
    celakovice=celakovice, karlstejn=karlstejn, benesov=benesov, cercany=cercany, pribram=pribram, biketower=biketower,
    pribram_bus_house=pribram_bus_house, melnik_bus_house=melnik_bus_house).items()}

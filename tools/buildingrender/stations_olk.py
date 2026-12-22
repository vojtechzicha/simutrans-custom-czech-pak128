"""Station buildings of the Olomoucký kraj as 1x1 station extensions, in the frame and
with the helpers of stations.py (street front at large y, platforms at small y).

After Wikimedia Commons photographs looked at on 2026-12-22, named per model. Left out
for want of a photo of the street side: Hranice na Moravě, Teplice nad Bečvou.
"""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_box, sd_capsule, sd_cyl_z
from stations import DARK, GLASS, both, box, gutter, row, windows
from village import (Facade, flat, gable_prism, gable_roof, hip_prism, m, paving, season_snow, sheet_metal, tiles, union)

# ----------------------------------------------------------------- Olomouc hl.n.
BRICK, STONE = (188, 128, 100), (212, 202, 174)


def flat_roof(rot, x0, x1, y0, y1, z, color=(132, 130, 126)):
    """the sheet of a flat roof inside its stone or concrete edging (gutter)"""
    return rot.solid(box(x0 + 0.022, x1 - 0.022, y0 + 0.022, y1 - 0.022, z, z + 0.6), color, snow=True)


def olomouc_wing(rot, snow):
    """Olomouc hl.n., a piece of the long brick wings: two storeys of white windows under
    pale lintels over a plinth storey, the concrete string course, a flat roof with a
    dark edge (photos Budova stanice Olomouc hlavní nádraží, Olomouc hlavní nádraží 2026)"""
    y0, y1, H = 0.28, 0.72, m(10.6)
    xs = row(5)
    op = both(windows("S", xs, 0.105, m(1.6), m(4.2)) + windows("S", xs, 0.105, m(6.6), m(9.0)))
    fac = Facade(BRICK, op, {"window": (112, 124, 134), "frame": STONE}, socle=(122, 92, 76), socle_z=m(0.8),
                 bands=[(m(5.2), m(5.6), STONE), (H - m(0.4), H, STONE)], framed=("window",), frame=0.012, frame_z=m(0.35),
                 mullion=0.005, noise=12.0)
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=fac),
            gutter(rot, -0.1, 1.1, y0 - 0.018, y1 + 0.018, H, m(0.4), (92, 84, 80)),
            paving(rot, 0, 1, y1, 1, (166, 160, 152), 0.045), paving(rot, 0, 1, 0, y0, (172, 166, 156), 0.045)]


def olomouc_hall(rot, snow):
    """Olomouc hl.n., the hall of 1938: a tall brick block, seven stone pilasters with dark
    glazing between them in a stone frame, the central pylon with the winged wheel, the
    blue letters OLOMOUC hl. n. over the flat canopy, three high windows in each side and
    the clock turret at the back corner (photos Olomouc hlavní nádraží budova; nádražní
    budova z tramvajové zastávky)"""
    x0, x1, y0, y1, H = 0.10, 0.84, 0.20, 0.76, m(13.4)
    f0, f1, z0, z1 = 0.20, 0.74, m(4.6), m(11.4)
    side_y = (0.34, 0.48, 0.62)
    op = [("W", c - 0.028, c + 0.028, m(5.0), m(10.6), "tall") for c in side_y]
    op += [("E", c - 0.028, c + 0.028, m(5.0), m(10.6), "tall") for c in side_y]
    op += windows("N", row(4, x0, x1), 0.08, m(5.0), m(10.6), "tall") + windows("S", row(5, 0.24, 0.70), 0.07, 0, m(3.0), "door")
    fac = Facade(BRICK, op, {"tall": (74, 70, 72), "door": DARK, "frame": STONE}, socle=(150, 142, 128), socle_z=m(0.5),
                 bands=[(H - m(0.9), H, STONE)], noise=12.0)

    def front(ctx):
        out = fac(ctx)
        f = (ctx.n[:, 1] > 0.7) & (ctx.x > f0) & (ctx.x < f1) & (ctx.z > z0) & (ctx.z < z1)
        pitch = (f1 - f0) / 7.0
        u = np.mod(ctx.x - f0, pitch) / pitch
        out = np.where(f[:, None], np.array(STONE, float), out)
        out = np.where((f & (u > 0.24) & (u < 0.76) & (ctx.z < z1 - 1.6))[:, None], np.array((76, 70, 70), float), out)
        return np.where((ctx.n[:, 2] > 0.6)[:, None], np.array((126, 124, 120), float), out)
    xc = (x0 + x1) / 2
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=front, snow=True),
         gutter(rot, x0 - 0.010, x1 + 0.010, y0 - 0.010, y1 + 0.010, H, m(0.35), (196, 188, 166)),
         flat_roof(rot, x0, x1, y0, y1, H + m(0.35)),
         # pylon and winged wheel
         rot.solid(box(xc - 0.016, xc + 0.016, y1, y1 + 0.022, m(3.6), H + m(1.0)), STONE),
         rot.solid(lambda p: sd_cyl_z(p, xc, y1 + 0.010, 0.020, H + m(1.0), H + m(1.7)), (84, 122, 104)),
         rot.solid(lambda p: sd_capsule(p, (xc, y1 + 0.010, H + m(1.3)), (xc - 0.085, y1 + 0.010, H + m(2.1)), 0.9), (84, 122, 104)),
         rot.solid(lambda p: sd_capsule(p, (xc, y1 + 0.010, H + m(1.3)), (xc + 0.085, y1 + 0.010, H + m(2.1)), 0.9), (84, 122, 104))]
    # canopy with the letters

    def letters(ctx):
        on = (ctx.n[:, 1] > 0.7) & (np.mod(ctx.x - 0.27, 0.036) < 0.026) & (np.abs(ctx.x - 0.545) > 0.018)
        return np.where(on[:, None], np.array((30, 116, 206), float), np.array((168, 128, 108), float))
    S.append(rot.solid(box(x0 - 0.02, x1 + 0.02, y1, y1 + 0.13, m(3.4), m(3.8)), (206, 206, 200), snow=True))
    S.append(rot.solid(box(0.27, 0.72, y1 + 0.030, y1 + 0.040, m(4.0), m(5.3)), mat=letters))
    for cx in (0.14, 0.32, 0.62, 0.80):
        S.append(rot.solid(lambda p, cx=cx: sd_cyl_z(p, cx, y1 + 0.115, 0.007, 0, m(3.4)), (190, 190, 186)))
    # the clock turret behind the hall
    tx0, tx1, ty0, ty1, TH = 0.80, 0.97, 0.20, 0.37, m(14.6)

    def turret(ctx):
        out = flat(BRICK, 12)(ctx)
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - (tx0 + tx1) / 2, ctx.y - (ty0 + ty1) / 2)
        wall = np.abs(ctx.n[:, 2]) < 0.5
        zc = m(12.0)
        d = np.hypot(s * TW, (ctx.z - zc) * ZW)
        ang = np.arctan2((ctx.z - zc) * ZW, s * TW)
        tick = wall & (d > 3.4) & (d < 5.4) & (np.abs(np.mod(ang + np.pi / 12, np.pi / 6) - np.pi / 12) < 0.16)
        hand = wall & (d < 3.0) & ((np.abs(s * TW) < 0.55) & (ctx.z > zc) | (np.abs(ctx.z - zc) < 0.45) & (s > 0))
        out = np.where((tick | hand)[:, None], np.array((240, 226, 176), float), out)
        win = wall & (np.abs(s) < 0.026) & (((ctx.z > m(4.8)) & (ctx.z < m(6.6))) | ((ctx.z > m(7.6)) & (ctx.z < m(9.4))))
        return np.where(win[:, None], np.array(GLASS, float), out)
    S.append(rot.solid(box(tx0, tx1, ty0, ty1, 0, TH), mat=turret))
    S.append(rot.solid(box(tx0 - 0.02, tx1 + 0.02, ty0 - 0.02, ty1 + 0.02, TH, TH + m(0.45)), (120, 104, 94), snow=True))
    return S + [paving(rot, 0.0, 1.0, y1, 1.0, (166, 160, 152), 0.045), paving(rot, 0.0, 1.0, 0, y0, (172, 166, 156), 0.045)]


# ----------------------------------------------------------------- Přerov
PR_WALL, PR_TRIM, SLATE = (236, 212, 168), (246, 230, 196), (98, 108, 116)


def prerov_wing(rot, snow):
    """Přerov, a piece of the wings: two storeys of sand-yellow neo-Renaissance front, paired
    windows in light surrounds, a low dark roof (photo Přerov, nádraží)"""
    y0, y1, H = 0.27, 0.71, m(8.8)
    xs = row(4)
    op = both(windows("S", xs, 0.085, m(1.5), m(3.6)) + windows("S", xs, 0.085, m(5.4), m(7.5)))
    fac = Facade(PR_WALL, op, {"window": GLASS, "frame": PR_TRIM}, socle=(196, 176, 142), socle_z=m(0.9),
                 bands=[(m(4.4), m(4.8), PR_TRIM), (H - m(0.7), H, (222, 194, 146))], framed=("window",), frame=0.013, frame_z=m(0.35),
                 mullion=0.006)
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=fac),
            gutter(rot, -0.1, 1.1, y0 - 0.018, y1 + 0.018, H, m(0.35), PR_TRIM),
            rot.solid(gable_prism(-0.2, 1.2, y0 - 0.02, y1 + 0.02, H + m(0.35), H + m(1.9), "x"), mat=season_snow(sheet_metal(SLATE), snow)),
            paving(rot, 0, 1, y1, 1, (160, 154, 148), 0.045), paving(rot, 0, 1, 0, y0, (178, 156, 136), 0.045)]


def prerov_hall(rot, snow):
    """Přerov, the middle pavilion of 1893: three storeys, five axes with arched windows on
    the first floor and triple windows above, a bracketed cornice with a low pediment, the
    slate mansard with its iron cresting (photo Přerov, nádraží)"""
    x0, x1, y0, y1, H = 0.10, 0.90, 0.22, 0.77, m(12.6)
    xs = row(5, 0.16, 0.84)
    op = both(windows("S", xs, 0.062, m(5.4), m(7.9)) + windows("S", xs, 0.070, m(9.3), m(10.9)) + windows("S", (xs[0], xs[4]), 0.062, m(1.5), m(3.7))
              + windows("S", xs[1:4], 0.070, 0, m(3.7), "door"))
    op += [(f, c - 0.03, c + 0.03, a, b, "window") for f in "WE" for c in (0.36, 0.50, 0.64)
           for a, b in ((m(5.4), m(7.9)), (m(9.3), m(10.9)))]
    fac = Facade(PR_WALL, op, {"window": GLASS, "door": DARK, "frame": PR_TRIM}, socle=(196, 176, 142), socle_z=m(0.9),
                 bands=[(m(4.4), m(4.9), PR_TRIM), (m(8.4), m(8.7), PR_TRIM), (H - m(1.0), H, (224, 196, 148))],
                 framed=("window",), frame=0.012, frame_z=m(0.35), mullion=0.005)
    xc = (x0 + x1) / 2
    slopes = hip_prism(x0 + 0.02, x1 - 0.02, y0 + 0.02, y1 - 0.02, H + m(0.4), H + m(6.0), 0.30)
    zt = H + m(2.8)
    slate = tiles(SLATE, 1.8, 0.86)
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=fac),
         gutter(rot, x0 - 0.018, x1 + 0.018, y0 - 0.018, y1 + 0.018, H, m(0.45), PR_TRIM),
         rot.solid(lambda p: np.maximum(slopes(p), p[2] - zt * ZW), mat=season_snow(slate, snow, 0.8)),
         rot.solid(lambda p: np.maximum(np.abs(slopes((p[0], p[1], np.full_like(p[2], zt * ZW)))) - 0.4,
                                        np.maximum(zt * ZW - p[2], p[2] - (zt + 1.6) * ZW)), (64, 74, 82)),
         rot.solid(gable_prism(xc - 0.17, xc + 0.17, y1 - 0.02, y1 + 0.022, H + m(0.3), H + m(1.7), "y"), PR_TRIM),
         paving(rot, 0, 1, y1, 1, (160, 154, 148), 0.045), paving(rot, 0, 1, 0, y0, (178, 156, 136), 0.045)]
    return S


# ----------------------------------------------------------------- Zábřeh na Moravě
def zabreh_hall(rot, snow):
    """Zábřeh na Moravě, the ticket hall of 2006: a low glazed front under a grey fascia and
    the glass clock tower with its blue framing and wide roof (photo Zábřeh na Moravě,
    nádraží (1))"""
    y0, y1, H = 0.28, 0.70, m(4.4)
    frame, pane = (176, 190, 198), (92, 150, 190)

    def front(ctx):
        out = flat((188, 192, 194), 5)(ctx)
        g = (np.abs(ctx.n[:, 1]) > 0.7) & (ctx.z > m(0.3)) & (ctx.z < m(3.1))
        out = np.where(g[:, None], np.array((116, 146, 172), float), out)
        out = np.where((g & (np.mod(ctx.x, 0.07) < 0.007))[:, None], np.array((226, 230, 232), float), out)
        out = np.where((g & (ctx.x < 0.34) & (np.abs(ctx.z - m(1.9)) < 2.4))[:, None], np.array((206, 212, 220), float), out)
        return np.where((ctx.n[:, 2] > 0.6)[:, None], np.array((140, 142, 142), float), out)
    tx0, tx1, ty0, ty1, TH = 0.52, 0.80, 0.50, 0.78, m(12.6)

    def glass(ctx):
        s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x - tx0, ctx.y - ty0)
        wall = np.abs(ctx.n[:, 2]) < 0.5
        w = tx1 - tx0
        out = np.broadcast_to(np.array(pane, float), (ctx.z.size, 3)).copy()
        sky = np.clip((ctx.z / TH)[:, None], 0, 1)
        out = out * (1 - 0.35 * sky) + np.array((190, 220, 236), float) * 0.35 * sky
        bar = wall & ((np.mod(ctx.z, m(1.8)) < 0.7) | (s < 0.012) | (s > w - 0.012) | (np.abs(s - w / 2) < 0.005))
        out = np.where(bar[:, None], np.array(frame, float), out)
        d = np.hypot((s - w / 2) * TW, (ctx.z - m(10.4)) * ZW)
        hand = wall & (d < 5.0) & ((np.abs((s - w / 2) * TW) < 0.6) & (ctx.z > m(10.4)) | (np.abs(ctx.z - m(10.4)) < 0.5) & (s < w / 2))
        out = np.where(hand[:, None], np.array((240, 214, 90), float), out)
        door = wall & (np.abs(s - w / 2) < 0.06) & (ctx.z < m(2.8))
        return np.where(door[:, None], np.array((40, 58, 78), float), out)
    return [rot.solid(box(-0.05, 1.05, y0, y1, 0, H), mat=front, snow=True),
            gutter(rot, -0.05, 1.05, y0 - 0.01, y1 + 0.035, H - m(1.1), m(1.1), (150, 160, 166)),
            rot.solid(box(tx0, tx1, ty0, ty1, 0, TH), mat=glass),
            rot.solid(box(tx0 - 0.03, tx1 + 0.03, ty0 - 0.03, ty1 + 0.03, TH, TH + m(0.5)), (86, 98, 110), snow=True),
            paving(rot, 0, 1, y1, 1, (172, 162, 148), 0.045), paving(rot, 0, 1, 0, y0, (176, 172, 164), 0.045)]


def zabreh_old(rot, snow):
    """Zábřeh na Moravě, the old building of 1845: cream, two storeys, arched ground-floor
    windows, blue frames, a low dark hipped roof (photos Zábřeh na Moravě, nádraží (1),
    Stanice Zábřeh na Moravě)"""
    x0, x1, y0, y1, H = 0.05, 0.95, 0.27, 0.72, m(8.2)
    xs = row(5, x0, x1)
    op = both(windows("S", xs, 0.070, m(1.2), m(3.5)) + windows("S", xs, 0.066, m(5.2), m(7.0)))
    op += [(f, c - 0.03, c + 0.03, a, b, "window") for f in "WE" for c in (0.38, 0.61) for a, b in ((m(1.2), m(3.5)), (m(5.2), m(7.0)))]
    fac = Facade((240, 230, 200), op, {"window": (84, 104, 136), "frame": (250, 246, 232)}, socle=(178, 170, 150), socle_z=m(0.7),
                 bands=[(m(4.2), m(4.6), (226, 212, 176)), (H - m(0.4), H, (226, 212, 176))], framed=("window",), frame=0.010,
                 frame_z=m(0.25), mullion=0.005)
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=fac),
            rot.solid(hip_prism(x0 - 0.03, x1 + 0.03, y0 - 0.03, y1 + 0.03, H, H + m(2.4), 0.50),
                      mat=season_snow(tiles((112, 88, 78)), snow)),
            paving(rot, 0, 1, y1, 1, (172, 162, 148), 0.045), paving(rot, 0, 1, 0, y0, (176, 172, 164), 0.045)]


# ----------------------------------------------------------------- Prostějov
def prostejov_hall(rot, snow):
    """Prostějov hl.n. (1952): the windowless red brick front of the hall with the white
    relief of a girl with a dove, over a low row of shops and the concrete entrance canopy
    (photos Prostějov hlavní nádraží 2026, Budova stanice Prostějov hlavní nádraží)"""
    y0, y1, H = 0.24, 0.62, m(10.0)
    red = (194, 108, 92)

    def wall(ctx):
        out = flat(red, 12)(ctx)
        out = np.where(((np.abs(ctx.n[:, 2]) < 0.5) & (np.mod(ctx.x, 0.125) < 0.004))[:, None], np.array((170, 94, 80), float), out)
        back = (ctx.n[:, 1] < -0.7) & (ctx.z > m(3.6)) & (ctx.z < m(8.6)) & (np.mod(ctx.x, 0.11) < 0.080)
        out = np.where(back[:, None], np.array(GLASS, float), out)
        return np.where((ctx.n[:, 2] > 0.6)[:, None], np.array((150, 148, 142), float), out)

    def shops(ctx):
        out = flat((222, 212, 192), 5)(ctx)
        f = ctx.n[:, 1] > 0.7
        g = f & (ctx.z > m(0.6)) & (ctx.z < m(2.3)) & (ctx.x < 0.50) & (np.mod(ctx.x, 0.082) > 0.010)
        out = np.where(g[:, None], np.array((150, 160, 170), float), out)
        for k, c in enumerate(((236, 206, 70), (60, 110, 176), (206, 72, 60), (72, 142, 92))):
            sign = f & (ctx.z > m(2.4)) & (ctx.z < m(2.9)) & (ctx.x > 0.03 + 0.12 * k) & (ctx.x < 0.12 + 0.12 * k)
            out = np.where(sign[:, None], np.array(c, float), out)
        door = f & (ctx.x > 0.60) & (ctx.x < 0.88) & (ctx.z < m(2.8)) & (np.mod(ctx.x, 0.056) > 0.008)
        return np.where(door[:, None], np.array((62, 72, 82), float), out)
    fig = (232, 230, 222)
    return [rot.solid(box(-0.05, 1.05, y0, y1, 0, H), mat=wall, snow=True),
            gutter(rot, -0.05, 1.05, y0 - 0.014, y1 + 0.014, H, m(0.35), (224, 220, 208)),
            flat_roof(rot, -0.1, 1.1, y0, y1, H + m(0.35)),
            rot.solid(box(-0.05, 1.05, y1, y1 + 0.12, 0, m(3.2)), mat=shops, snow=True),
            rot.solid(box(0.54, 0.94, y1 + 0.12, y1 + 0.21, m(3.0), m(3.5)), (206, 200, 186), snow=True),
            rot.solid(lambda p: sd_cyl_z(p, 0.58, y1 + 0.19, 0.008, 0, m(3.0)), (190, 186, 176)),
            rot.solid(lambda p: sd_cyl_z(p, 0.90, y1 + 0.19, 0.008, 0, m(3.0)), (190, 186, 176)),
            rot.solid(box(0.62, 0.76, y1 + 0.210, y1 + 0.216, m(3.0), m(3.6)), (30, 104, 186)),
            # the relief: skirt, body, raised arm with the dove
            rot.solid(lambda p: sd_capsule(p, (0.225, y1 + 0.006, m(5.3)), (0.245, y1 + 0.006, m(6.5)), 2.1), fig),
            rot.solid(lambda p: sd_capsule(p, (0.245, y1 + 0.006, m(6.5)), (0.250, y1 + 0.006, m(7.7)), 1.3), fig),
            rot.solid(lambda p: sd_capsule(p, (0.250, y1 + 0.006, m(7.3)), (0.292, y1 + 0.006, m(8.3)), 0.8), fig),
            paving(rot, 0, 1, y1 + 0.12, 1, (166, 158, 148), 0.045), paving(rot, 0, 1, 0, y0, (172, 164, 152), 0.045)]


def prostejov_hotel(rot, snow):
    """Prostějov hl.n., the three-storey restaurant and hotel wing: beige facing, rows of
    square windows, a glazed ground floor, a flat roof (photo Prostějov hl. n. 2026)"""
    x0, x1, y0, y1, H = 0.0, 0.96, 0.26, 0.72, m(10.2)
    xs = row(7, x0, x1)
    op = both(windows("S", xs, 0.080, m(4.2), m(5.9)) + windows("S", xs, 0.080, m(7.4), m(9.1)) + windows("S", xs, 0.112, m(0.6), m(2.9), "shop"))
    op += [("E", c - 0.03, c + 0.03, a, b, "window") for c in (0.38, 0.60) for a, b in ((m(4.2), m(5.9)), (m(7.4), m(9.1)))]
    fac = Facade((226, 214, 186), op, {"window": GLASS, "shop": (96, 108, 118), "frame": (244, 240, 228)}, socle=(168, 158, 138), socle_z=m(0.5),
                 bands=[(m(3.3), m(3.6), (206, 192, 162))], framed=("window",), frame=0.007, frame_z=m(0.2), mullion=0.004)
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=fac),
            gutter(rot, x0, x1 + 0.014, y0 - 0.014, y1 + 0.014, H, m(0.35), (208, 200, 184)),
            flat_roof(rot, x0 - 0.05, x1, y0, y1, H + m(0.35)),
            paving(rot, 0, 1, y1, 1, (166, 158, 148), 0.045), paving(rot, 0, 1, 0, y0, (172, 164, 152), 0.045)]


# ----------------------------------------------------------------- Šumperk
SU_WALL, SU_TRIM = (240, 204, 84), (250, 246, 230)


def arches(xs, w, z0, z1, colour, trim, face=1):
    """round-headed openings painted on the S (face 1) / N (-1) front"""
    def paint(ctx, out):
        f = ctx.n[:, 1] * face > 0.7
        for c in xs:
            for grow, col in ((0.012, trim), (0.0, colour)):
                hw = w / 2 + grow
                u = ctx.x - c
                head = np.hypot(u * TW, (ctx.z - z1) * ZW) < hw * TW
                on = f & (((np.abs(u) < hw) & (ctx.z >= z0 - (0.8 if grow else 0)) & (ctx.z <= z1)) | (head & (ctx.z > z1)))
                out = np.where(on[:, None], np.array(col, float), out)
        return out
    return paint


def sumperk_wing(rot, snow):
    """Šumperk, a piece of the single-storey wings: yellow with white-framed round-headed
    windows and a white cornice, a low roof (photo Nádraží Šumperk 2026)"""
    y0, y1, H = 0.28, 0.70, m(5.8)
    xs = row(4)
    fac = Facade(SU_WALL, [], {}, socle=(196, 184, 156), socle_z=m(0.8), bands=[(H - m(0.8), H - m(0.3), SU_TRIM)])
    s, n = arches(xs, 0.105, m(1.1), m(3.1), (92, 72, 72), SU_TRIM), arches(xs, 0.105, m(1.1), m(3.1), (92, 72, 72), SU_TRIM, -1)
    return [rot.solid(box(-0.1, 1.1, y0, y1, 0, H), mat=lambda ctx: n(ctx, s(ctx, fac(ctx)))),
            gutter(rot, -0.1, 1.1, y0 - 0.02, y1 + 0.02, H, m(0.35), SU_TRIM),
            rot.solid(gable_prism(-0.2, 1.2, y0 - 0.02, y1 + 0.02, H + m(0.35), H + m(1.8), "x"),
                      mat=season_snow(sheet_metal((120, 122, 126)), snow)),
            paving(rot, 0, 1, y1, 1, (166, 162, 156), 0.045), paving(rot, 0, 1, 0, y0, (168, 162, 152), 0.045)]


def sumperk_hall(rot, snow):
    """Šumperk, the neo-baroque middle of 1900: yellow, three high round-headed windows
    behind a balcony, pedimented windows beside them, a white cornice and attic, the clock
    in its curved gable, a dark awning over the doors (photos Nádraží Šumperk 2026,
    železniční stanice, průčelí)"""
    x0, x1, y0, y1, H = 0.09, 0.91, 0.22, 0.76, m(10.4)
    xs = (0.385, 0.50, 0.615)
    op = both(windows("S", (0.19, 0.81), 0.060, m(5.6), m(7.7)) + windows("S", (0.19, 0.81), 0.060, m(1.2), m(3.2))
              + windows("S", xs, 0.078, 0, m(3.0), "door"))
    op += [(f, c - 0.03, c + 0.03, a, b, "window") for f in "WE" for c in (0.36, 0.50, 0.64) for a, b in ((m(1.2), m(3.2)), (m(5.6), m(7.7)))]
    fac = Facade(SU_WALL, op, {"window": GLASS, "door": (112, 48, 44), "frame": SU_TRIM}, socle=(196, 184, 156), socle_z=m(0.8),
                 bands=[(m(4.1), m(4.6), SU_TRIM), (H - m(1.1), H - m(0.4), SU_TRIM)], framed=("window",), frame=0.012, frame_z=m(0.4))
    s, n = arches(xs, 0.078, m(5.2), m(7.5), GLASS, SU_TRIM), arches(xs, 0.078, m(5.2), m(7.5), GLASS, SU_TRIM, -1)
    zc, xc = H + m(1.7), 0.50

    def gable(p):
        body = sd_box(p, (xc - 0.085, y1 - 0.045, H), (xc + 0.085, y1 + 0.004, H + m(1.7)))
        head = np.maximum(np.hypot((p[0] / TW - xc) * TW, p[2] - zc * ZW) - 0.075 * TW, np.maximum((y1 - 0.045) * TW - p[1], p[1] - (y1 + 0.004) * TW))
        return np.minimum(body, head)

    def clock(ctx):
        d = np.hypot((ctx.x - xc) * TW, (ctx.z - zc) * ZW)
        f = ctx.n[:, 1] > 0.7
        out = np.broadcast_to(np.array(SU_TRIM, float), (ctx.z.size, 3)).copy()
        out = np.where((f & (d < 4.6))[:, None], np.array((92, 92, 96), float), out)
        out = np.where((f & (d < 3.8))[:, None], np.array((252, 252, 250), float), out)
        hand = f & (d < 3.2) & ((np.abs((ctx.x - xc) * TW) < 0.5) & (ctx.z > zc) | (np.abs(ctx.z - zc) < 0.4) & (ctx.x > xc))
        return np.where(hand[:, None], np.array((36, 36, 40), float), out)
    return [rot.solid(box(x0, x1, y0, y1, 0, H), mat=lambda ctx: n(ctx, s(ctx, fac(ctx)))),
            gutter(rot, x0 - 0.018, x1 + 0.018, y0 - 0.018, y1 + 0.018, H, m(0.45), SU_TRIM),
            rot.solid(box(x0 + 0.02, x1 - 0.02, y0 + 0.02, y1 - 0.02, H, H + m(0.9)), SU_TRIM, snow=True),
            rot.solid(hip_prism(x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, H + m(0.9), H + m(2.8), 0.36),
                      mat=season_snow(sheet_metal((104, 108, 114)), snow)),
            rot.solid(gable, mat=clock),
            rot.solid(box(0.32, 0.68, y1, y1 + 0.045, m(4.2), m(5.2)), SU_TRIM, snow=True),
            rot.solid(box(0.24, 0.76, y1, y1 + 0.10, m(3.3), m(3.65)), (92, 74, 66), snow=True),
            rot.solid(box(0.40, 0.60, y1 + 0.100, y1 + 0.106, m(3.1), m(3.8)), (40, 92, 160)),
            paving(rot, 0, 1, y1, 1, (166, 162, 156), 0.045), paving(rot, 0, 1, 0, y0, (168, 162, 152), 0.045)]


# ----------------------------------------------------------------- the country stations
def stepanov(rot, snow):
    """Štěpánov (1857): rough reddish-brown stone with thin brick stripes, two storeys, the
    gabled middle with a round window, single-storey wings of the same stone, light window
    surrounds, a grey roof (photo Štěpánov (OL), nádraží (1))"""
    trim, grey = (214, 204, 186), (126, 132, 138)
    x0, x1, y0, y1, H = 0.22, 0.78, 0.29, 0.69, m(7.8)

    def stone(fac):
        def mat(ctx):
            out = fac(ctx)
            wall = np.abs(ctx.n[:, 2]) < 0.5
            base = np.all(np.abs(out - np.array((146, 116, 102), float)) < 16, axis=1)
            stripe = wall & base & (np.mod(ctx.z, m(1.0)) < 0.55)
            return np.where(stripe[:, None], np.array((174, 98, 76), float), out)
        return mat
    xs, xm = (0.29, 0.38, 0.62, 0.71), 0.50
    cols = {"window": (116, 128, 138), "door": DARK, "frame": trim}
    op = both(windows("S", xs, 0.045, m(1.2), m(3.1)) + windows("S", xs, 0.045, m(4.9), m(6.7)))
    fac = Facade((146, 116, 102), op, cols, socle=(124, 104, 92), socle_z=m(0.6), framed=("window",), frame=0.009, frame_z=m(0.3), noise=20.0)
    rx0, rx1 = xm - 0.075, xm + 0.075
    rop = both(windows("S", (xm - 0.03, xm + 0.03), 0.036, m(4.9), m(6.7)) + windows("S", (xm,), 0.075, 0, m(2.9), "door"))
    rfac = Facade((146, 116, 102), rop, cols, framed=("window",), frame=0.009, frame_z=m(0.3), noise=20.0)

    def oculus(ctx):
        out = stone(rfac)(ctx)
        d = np.hypot((ctx.x - xm) * TW, (ctx.z - m(8.3)) * ZW)
        f = np.abs(ctx.n[:, 1]) > 0.7
        out = np.where((f & (d < 2.6))[:, None], np.array(trim, float), out)
        return np.where((f & (d < 1.6))[:, None], np.array(GLASS, float), out)
    roof = season_snow(tiles(grey), snow)
    rwall = union(box(rx0, rx1, y0 - 0.025, y1 + 0.025, 0, H), gable_prism(rx0, rx1, y0 - 0.025, y1 + 0.025, H - 0.01, H + m(1.8), "y"))
    S = [rot.solid(box(x0, x1, y0, y1, 0, H), mat=stone(fac)),
         rot.solid(gable_roof(x0 - 0.02, x1 + 0.02, y0 - 0.03, y1 + 0.03, H - m(0.2), H + m(2.9), m(0.4), "x"), mat=roof),
         rot.solid(gable_prism(x0, x1, y0, y1, H - 0.01, H + m(2.4), "x"), mat=stone(fac)),
         rot.solid(rwall, mat=oculus),
         rot.solid(gable_roof(rx0 - 0.02, rx1 + 0.02, y0 - 0.045, y1 + 0.045, H - m(0.2), H + m(2.2), m(0.4), "y"), mat=roof)]
    for a, b in ((0.03, x0), (x1, 0.97)):
        c = (a + b) / 2
        wop = both(windows("S", (c - 0.045, c + 0.045), 0.045, m(1.1), m(2.8)))
        wf = Facade((146, 116, 102), wop, cols, socle=(124, 104, 92), socle_z=m(0.6), framed=("window",), frame=0.009, frame_z=m(0.3), noise=20.0)
        S += [rot.solid(union(box(a, b, 0.34, 0.65, 0, m(3.8)), gable_prism(a, b, 0.34, 0.65, m(3.8) - 0.01, m(5.4), "x")), mat=stone(wf)),
              rot.solid(gable_roof(a - 0.015, b + 0.015, 0.32, 0.67, m(3.7), m(5.8), m(0.35), "x"), mat=roof)]
    return S + [paving(rot, 0.02, 0.98, y1, 0.97, (164, 158, 150), 0.045), paving(rot, 0.02, 0.98, 0, y0, (170, 164, 154), 0.045)]


def grygov(rot, snow):
    """Grygov (1899): orange-red brick with yellow brick corners, bands and window heads, the
    two-storey block with its half-hipped gable of green boards turned to the track, the
    lower wing beside it, dark tiles (photos výpravní budova čp. 122 Grygov, Stanice
    Grygov (1))"""
    red, yel, green = (208, 108, 70), (226, 188, 118), (70, 104, 92)
    cols = {"window": (70, 76, 82), "door": (84, 58, 48), "frame": yel}
    bx0, bx1, by0, by1, H = 0.50, 0.90, 0.20, 0.74, m(7.6)
    ax0, ax1, ay0, ay1, h = 0.08, 0.50, 0.30, 0.68, m(4.4)

    def quoins(fac, edges):
        def mat(ctx):
            out = fac(ctx)
            wall = np.abs(ctx.n[:, 2]) < 0.5
            s = np.where(np.abs(ctx.n[:, 1]) > 0.7, ctx.x, -9.0)
            for e in edges:
                q = wall & (np.abs(s - e) < 0.020 + 0.008 * (np.mod(ctx.z, m(0.9)) < m(0.45)))
                out = np.where(q[:, None], np.array(yel, float), out)
            return out
        return mat
    bs = (0.60, 0.70, 0.80)
    op = both(windows("S", bs, 0.050, m(1.3), m(3.2)) + windows("S", bs, 0.050, m(5.0), m(6.8)))
    op += windows("E", (0.36, 0.56), 0.05, m(1.3), m(3.2)) + windows("E", (0.36, 0.56), 0.05, m(5.0), m(6.8))
    f1 = Facade(red, op, cols, socle=(198, 168, 118), socle_z=m(0.7), bands=[(m(4.0), m(4.35), yel), (H - m(0.4), H, yel)],
                framed=("window",), frame=0.012, frame_z=m(0.35), noise=14.0)
    aop = both(windows("S", (0.17, 0.40), 0.055, m(1.3), m(3.0)) + windows("S", (0.285,), 0.085, 0, m(3.0), "door"))
    f2 = Facade(red, aop, cols, socle=(198, 168, 118), socle_z=m(0.7), bands=[(h - m(0.35), h, yel)], framed=("window",), frame=0.012,
                frame_z=m(0.35), noise=14.0)

    def boards(ctx):
        out = flat(green, 6)(ctx)
        return np.where((np.mod(ctx.x, 0.020) < 0.005)[:, None], out - 18, out)
    roof = season_snow(tiles((104, 100, 98)), snow)
    zr = H + m(3.6)

    def half_hip(p):                               # the gable ends clipped by a small hip
        r = gable_roof(bx0 - 0.03, bx1 + 0.03, by0 - 0.05, by1 + 0.05, H - m(0.3), zr, m(0.45), "y")(p)
        return r
    return [rot.solid(box(bx0, bx1, by0, by1, 0, H), mat=quoins(f1, (bx0, bx1))),
            rot.solid(gable_prism(bx0, bx1, by0, by1, H - 0.01, zr - m(0.5), "y"), mat=boards),
            rot.solid(half_hip, mat=roof),
            rot.solid(box(ax0, ax1, ay0, ay1, 0, h), mat=quoins(f2, (ax0,))),
            rot.solid(gable_prism(ax0, ax1, ay0, ay1, h - 0.01, h + m(2.4), "x"), mat=boards),
            rot.solid(gable_roof(ax0 - 0.03, ax1, ay0 - 0.03, ay1 + 0.03, h - m(0.2), h + m(2.9), m(0.4), "x"), mat=roof),
            rot.solid(box(0.68, 0.72, 0.44, 0.48, H, zr + m(1.2)), (190, 92, 62)),
            rot.solid(box(0.24, 0.28, 0.47, 0.51, h, h + m(4.0)), (190, 92, 62)),
            paving(rot, 0.03, 0.97, by1, 0.97, (168, 160, 148), 0.045), paving(rot, 0.03, 0.97, 0, by0, (172, 166, 154), 0.045)]


MODELS = {f"olk_{k}": v for k, v in dict(
    olomouc_hall=olomouc_hall, olomouc_wing=olomouc_wing, prerov_hall=prerov_hall, prerov_wing=prerov_wing,
    zabreh_hall=zabreh_hall, zabreh_old=zabreh_old, prostejov_hall=prostejov_hall, prostejov_hotel=prostejov_hotel,
    sumperk_hall=sumperk_hall, sumperk_wing=sumperk_wing, stepanov=stepanov, grygov=grygov).items()}

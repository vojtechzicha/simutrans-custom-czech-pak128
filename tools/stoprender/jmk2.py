"""Platforms of the second choice of stations in the Jihomoravský kraj outside Brno (group StationsJMK, 29 December 2026): Adamov with its footbridge, Veselí nad Moravou, Blansko. After the list registers/JMK/2026-12-29/stations_rail.md and the photographs on Wikimedia Commons named per model.

Same frame and rules as rail.py and rail2.py: a model is written for the platform on the far side (small c), roofs end over the platform, heights are real at 4 px/m and the yaml's stretch makes them taller; an underside never shows, so its colour is an upright band on the roof's edge."""
from __future__ import annotations

import numpy as np

import core
from core import Solid, TW, ZW, sd_box, sd_capsule, sd_profile
from brno import v_canopy
from metro import ends, noisy, side
from msk_bridge import px
from rail import CAN_C, PLAT_Z, SIGN_BLUE, SODIUM, YELLOW, benches, every, open_platform, platform
from rail2 import _box, _wing

# ----------------------------------------------------------------- Adamov
AD_BASE, AD_W, AD_O, AD_TOP, AD_C, AD_L, AD_B = (188, 184, 176), (240, 241, 240), (226, 92, 44), (156, 166, 162), (170, 166, 158), (222, 224, 226), (62, 66, 72)
AD_DECK, AD_HW, AD_H = 34.0, 0.105, 13.0                      # the footbridge: drawn height of its walkway in screen px, half its width, height of its sides


def adamov(tile):
    """Adamov, rebuilt with the line in 2021-23: a thin flat roof with a white edge, bright orange below, on wide white posts (photos Adamov, nádraží, březen 2024 07 and 10; roof from above 05)"""
    def top(ctx):
        out = noisy(AD_TOP, ctx, 4)
        return np.where((np.mod(ctx.a, 1 / 8) < 0.006)[:, None], out - 12, out)

    def edge(ctx):
        out = np.where((ctx.z > 14.3)[:, None], noisy(AD_W, ctx, 2), noisy(AD_O, ctx, 5))
        return np.where((np.abs(ctx.z - 14.2) < 0.22)[:, None], out - 40, out)
    S = [platform(tile, base=AD_BASE, line=YELLOW)] + _wing(tile, lambda c: np.full(np.shape(c), 14.2), 1.0, top, lambda a: np.full(np.shape(a), CAN_C), edge=(12.7, 15.7, edge))
    for a in every(tile, 1 / 2, 1 / 4):
        S.append(_box(tile, (a - 0.026, 0.0, PLAT_Z), (a + 0.026, 0.030, 14.2), AD_W))
    return S + benches(tile, AD_B, AD_B, at=(0.50,), w=0.055)


adamov.island, adamov.rooflights = True, {}
PANES = ((52, 98, 206), (66, 182, 204), (112, 92, 190), (58, 118, 214), (232, 206, 84), (72, 190, 200), (170, 98, 176), (46, 86, 190))


def glass_box(s, z, k0=0):
    """the coloured panes of the lift towers from the place along a wall and the height in the box, drawn px"""
    i, j = np.floor(s / 0.052 + 50).astype(int), np.floor(z / 6.4).astype(int)
    out = np.array(PANES, float)[(i * 3 + j * 5 + k0) % len(PANES)]
    return np.where(((np.mod(s, 0.052) < 0.006) | (np.mod(z, 6.4) < 0.9))[:, None], np.array((214, 218, 220), float), out)


def adamov_span(c0, c1, add, cap=None):
    """Adamov's white lattice footbridge from c0 to c1 across the tracks in the middle of the tile, at its drawn height; add(field, colour, mat, snow) takes its parts. Shared with the stair building it starts from (stations_jmk2.adamov_bridge); cap: the c where it may end, closed by a frame"""
    def zz(p):
        return p[2] / ZW * core.STRETCH[1] - AD_DECK

    def across(p):
        return np.maximum(c0 * TW - p[1], p[1] - c1 * TW)

    def off(p):
        return np.abs(p[0] - 0.5 * TW)

    def lattice(p):
        z, u = zz(p), np.mod(p[1] / TW, 0.10) / 0.10
        bars = np.minimum(np.abs(np.abs(2 * u - 1) * AD_H - z), np.abs((1 - np.abs(2 * u - 1)) * AD_H - z)) * 0.42 - 0.60
        chord = np.minimum(np.abs(z - 0.2) - 1.1, np.abs(z - AD_H) - 0.9)
        return np.maximum(np.maximum(across(p), np.abs(off(p) - (AD_HW - 0.005) * TW) - 0.45), np.maximum(np.minimum(bars, chord), np.maximum(-z - 1.2, z - AD_H - 0.9)) * 0.5)

    def slab(lo, hi, w):
        return lambda p: np.maximum(across(p), np.maximum(off(p) - w * TW, np.maximum(lo - zz(p), zz(p) - hi) * 0.5))
    add(slab(-1.6, 0.4, AD_HW), (150, 152, 152), None, False)
    add(slab(0.4, 3.4, AD_HW - 0.018), AD_O, None, False)                                    # the orange-red walkway behind the lattice
    add(lattice, AD_L, None, False)

    def roof(ctx):
        out = noisy((206, 210, 210), ctx, 3)
        return np.where((np.mod(ctx.c if hasattr(ctx, "c") else ctx.y, 0.10) < 0.010)[:, None], out - 16, out)
    add(slab(AD_H + 0.6, AD_H + 1.8, AD_HW + 0.008), AD_L, roof, True)
    if cap is not None:
        add(lambda p: np.maximum(np.abs(p[1] - cap * TW) - 0.45, np.maximum(off(p) - AD_HW * TW, np.maximum(-1.6 - zz(p), zz(p) - AD_H - 1.0) * 0.5)), (186, 192, 194), None, False)


def adamov_bridge(tile, c1=1.0):
    """Adamov, the platform under the footbridge: the white lattice bridge goes over platform and track to the edge of the tile, where the next piece or the stair building at the house meets it; beside it, on the side away from the platform roof, the lift tower of grey ribbed concrete with its box of blue, turquoise, violet and yellow panes, on the other side the orange-red
    stairs inside a slanting white lattice cage (photos Adamov, nádraží, březen 2024 01, 03 and 10). One such tile stands on every track the bridge crosses, all in one row, beginning at Building-Adamov-Bridge"""
    sp = side(tile)
    S = [platform(tile, base=AD_BASE, line=YELLOW)]
    t0, t1, ct = 0.612, 0.768, 0.105
    zt = px(AD_DECK + 20.0)

    def along(ctx):
        return np.where(np.abs(ctx.n[:, 0 if tile.orient == 0 else 1]) > 0.7, ctx.a - t0, ctx.c)

    def tower(ctx):
        z = ctx.z * core.STRETCH[1]
        rib = np.where((np.mod(along(ctx), 0.021) < 0.009)[:, None], np.array((146, 142, 134), float), noisy(AD_C, ctx, 5))
        out = np.where((z > AD_DECK - 1.0)[:, None], glass_box(along(ctx), z - AD_DECK + 1.0, 3 if tile.near else 0), rib)
        return np.where((np.abs(z - AD_DECK + 0.4) < 0.7)[:, None], np.array(AD_L, float), out)
    S += [_box(tile, (t0, -0.008, PLAT_Z), (t1, ct, zt), mat=tower), _box(tile, (t0 - 0.008, -0.010, zt), (t1 + 0.008, ct + 0.008, zt + 0.7), AD_L, snow=True)]
    S.append(_box(tile, (t0 + 0.040, ct, PLAT_Z), (t1 - 0.040, ct + 0.004, PLAT_Z + 5.2), (196, 200, 202)))
    part = "front" if c1 == 1.0 else sp
    adamov_span(0.0, c1, lambda fn, col, mat, snow: S.append(Solid(fn, col, part, 0.0, mat, snow)), cap=0.003 if c1 == 1.0 else c1 - 0.003)
    # the stairs along the platform
    b0, b1, cs = 0.015, 0.5 - AD_HW, 0.098
    zd = px(AD_DECK) - PLAT_Z

    def line(p):
        return PLAT_Z + zd * np.clip((p[0] / TW - b0) / (b1 - b0), 0, 1)

    def flight(lo, hi, c0, c1, k=0.62):
        def f(p):
            z = p[2] / ZW - line(p)
            return np.maximum(np.maximum(np.maximum(b0 * TW - p[0], p[0] - b1 * TW), np.maximum(c0 * TW - p[1], p[1] - c1 * TW)), np.maximum(np.maximum(lo - z, z - hi) * k * ZW, (PLAT_Z - p[2] / ZW) * ZW))
        return f

    def steps(ctx):
        return np.where((np.mod(ctx.a, 0.022) < 0.007)[:, None], np.array((176, 62, 30), float), np.array(AD_O, float))

    def cage(p):
        z, u = p[2] / ZW - line(p), np.mod(p[0] / TW, 0.060) / 0.060
        bars = np.abs((u + z / 6.6) - np.round(u + z / 6.6)) * 0.060 * TW * 0.8 - 0.42
        return np.maximum(flight(-0.2, 6.6, cs - 0.007, cs)(p), bars)
    S += [Solid(flight(-1.6, 0.5, -0.008, cs - 0.008), mat=steps, part=sp, snow=False), Solid(flight(-1.9, 0.2, cs - 0.010, cs), AD_L, part=sp, snow=False), Solid(cage, AD_L, part=sp, snow=False), Solid(flight(6.4, 7.5, -0.008, cs + 0.004), AD_L, part=sp)]
    return S


def adamov_bridge_end(tile):
    """Adamov, the end of the footbridge over the last island: tower and stairs as adamov_bridge, the bridge closed at the platform's edge and not going over the track (for the owner's map, where a hillside begins right behind the last track)"""
    return adamov_bridge(tile, 0.125)


adamov_bridge.island = adamov_bridge_end.island = True

# ----------------------------------------------------------------- Veselí nad Moravou
VE_O, VE_BASE = (240, 156, 40), (180, 178, 172)


def veseli(tile):
    """Veselí nad Moravou: a concrete butterfly roof, two wings that rise in a curve from one row of posts, everything strong orange-yellow with a dark grey edge, the blue name board standing on its head (photos Veselí nad Moravou železniční stanice , Nástupiště, 2024; nádraží (říjen 2023))"""
    def zf(c):
        return 12.6 + 3.8 * (np.clip(c / CAN_C, 0, 1)) ** 0.8

    def top(ctx):
        out = noisy((128, 130, 130), ctx, 6)
        return np.where((ctx.c < 0.018)[:, None], np.array((84, 88, 90), float), out)

    def edge(ctx):
        out = np.where((ctx.z > 16.7)[:, None], np.array((92, 98, 100), float), noisy(VE_O, ctx, 6))
        return np.where(((ctx.z <= 16.7) & (np.mod(ctx.a + 1 / 6 + 0.012, 1 / 3) < 0.024))[:, None], np.array((206, 122, 26), float), out)     # the ribs over the posts
    S = [platform(tile, base=VE_BASE, line=YELLOW)] + _wing(tile, zf, 0.9, top, lambda a: np.full(np.shape(a), CAN_C), edge=(14.6, 17.6, edge))
    for a in every(tile, 1 / 3, 1 / 6):
        S += [_box(tile, (a - 0.022, 0.0, PLAT_Z), (a + 0.022, 0.034, 13.0), VE_O),
              Solid(lambda p, a=a: np.maximum(np.maximum(np.abs(p[0] - a * TW) - 0.014 * TW, -p[1]), np.maximum((p[1] / TW - 0.034 - 0.12 * np.clip((p[2] / ZW - 8.6) / 5.2, 0, 1) ** 2) * TW * 0.7, np.maximum(8.6 - p[2] / ZW, p[2] / ZW - zf(p[1] / TW) + 0.3) * ZW)), VE_O, part=side(tile), snow=False)]
    a0, a1 = ends(tile, 0.04)
    for end, a in ((tile.end_a0, a0 + 0.012), (tile.end_a1, a1 - 0.012)):
        if end:
            def board(ctx):
                out = np.tile(np.array((30, 66, 160), float), (ctx.z.size, 1))
                on = (np.abs(ctx.z - 18.4) < 0.55) & (ctx.c < 0.150) & (np.mod(ctx.c, 0.020) < 0.013)
                return np.where(on[:, None], np.array((240, 242, 244), float), out)
            S.append(_box(tile, (a - 0.007, -0.01, 17.0), (a + 0.007, 0.170, 19.8), mat=board))
    return S + benches(tile, (56, 60, 64), at=(1 / 3, 2 / 3), w=0.050)


veseli.island, veseli.rooflights = True, {}

# ----------------------------------------------------------------- Blansko
BL_BASE = (164, 160, 154)
BL_BLUE, BL_RED = (42, 66, 140), (168, 46, 48)
MODELS = {
    "jmk_adamov": adamov, "jmk_adamov_open": open_platform(base=AD_BASE, post=(158, 164, 168), bench=AD_B, line=YELLOW), "jmk_adamov_bridge": adamov_bridge, "jmk_adamov_bridge_end": adamov_bridge_end,
    "jmk_veseli": veseli, "jmk_veseli_open": open_platform(base=VE_BASE, post=(150, 156, 160), bench=(56, 60, 64), line=YELLOW),
    # Blansko (photo Blansko (DSC00283), 2018): an almost flat roof of dark red corrugated sheet on red beams and one row of dark blue steel posts
    "jmk_blansko": v_canopy(BL_BLUE, (118, 44, 46), (150, 62, 58), (138, 58, 58), BL_BASE, fascia=BL_RED, rise=1.4, z0=13.6, tactile=False, line=(222, 186, 60)),
    "jmk_blansko_open": open_platform(base=BL_BASE, tactile=False, post=(150, 154, 156), kind="cobra", head=SODIUM, line=(222, 186, 60)),
}

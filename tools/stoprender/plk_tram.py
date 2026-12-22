"""The tram stops of Plzeň (group StationsPLK, tram_track), on the grounds of msk_tram.py with the city's post of plk_road.py: the island with a tube railing, the
pavement at the kerb for tracks laid in a road, the line to the university. L is the far side (north or west of the track), P the near one; the post stands on the
tile with the platform's head.

After the list of the Plzeň timetable session of 2026-12-23 (stations_road.md, entries 2-5) and the photographs Tramvajova zastavka Radnice Slovany (Koterovska, Plzen)
and Plzen U letiste zastavka a (Wikimedia Commons). The red-framed shelter follows the list's description of the street view.
"""
from __future__ import annotations

import numpy as np

import bus
from core import Solid, TW, sd_box, sd_profile
from metro import noisy, side
from msk_tram import B0, B1, EDGE, GLASS, RED, _head_end, _open, _slab, bx, railing
from pak_road import nocut
from plk_road import pl_post

GREY, GREEN, BLACK, ORANGE = (150, 156, 160), (40, 92, 70), (48, 50, 54), (222, 74, 38)


def post(tile, c):
    a = _head_end(tile)
    return [] if a is None else pl_post(tile, 0.87 if a > 0.5 else 0.13, c)


def red_frame(tile, cb):
    """Plzeň's own shelter: nearly black square posts, a thin flat black roof of five bays, clear glass with a white stripe, dark benches, and at one end a post and a beam
    in bright orange-red that runs out over the platform"""
    if not _open(tile):
        return []
    cf, n = cb + 0.100, 5
    b0, b1 = B0 - 0.04, B1 + 0.02
    S = [bx(tile, (b0 - 0.01, cb - 0.010, 10.6), (b1, cf + 0.018, 11.5), BLACK, snow=True)]

    def glass(ctx):
        return np.where((np.abs(ctx.z - 6.4) < 0.30)[:, None], np.array((250, 250, 250), float), np.array(GLASS, float))
    S.append(bx(tile, (b0, cb - 0.002, 1.8), (b1, cb + 0.002, 10.4), GLASS, glass=0.62))
    S.append(bx(tile, (b0, cb - 0.0024, 6.1), (b1, cb + 0.0024, 6.7), (246, 246, 246)))
    for k in range(n + 1):
        a = b0 + (b1 - b0) * k / n
        S.append(bx(tile, (a - 0.005, cb - 0.005, 1), (a + 0.005, cb + 0.005, 10.8), BLACK))
    for k in range(0, n, 2):
        a = b0 + (b1 - b0) * (k + 0.5) / n
        S.append(bx(tile, (a - 0.036, cb + 0.012, 3.0), (a + 0.036, cb + 0.036, 3.6), (70, 66, 64)))
    for lo, hi in (((b1 - 0.002, cb - 0.008, 1), (b1 + 0.016, cb + 0.010, 12.6)), ((b1 - 0.002, cb - 0.008, 11.4), (b1 + 0.016, cf + 0.050, 12.7))):
        S.append(bx(tile, lo, hi, ORANGE))
    return nocut(S)


def long_green(tile, cb):
    """The long green shelter of Radnice Slovany: slim dark green posts, a flat, slightly rising milky roof on thin arms, large posters in the glass back, a dark bench"""
    if not _open(tile):
        return []
    b0, b1, cf = B0 - 0.05, B1 + 0.05, cb + 0.110

    def rz(c):
        return 10.0 + 1.1 * np.clip((c - cb) / 0.12, 0, 1)

    def roof(ctx):
        out = noisy((212, 220, 212), ctx, 4)
        return np.where((np.mod(ctx.a - b0, (b1 - b0) / 6) < 0.008)[:, None], np.array(GREEN, float), out)

    def ads(ctx):
        k = np.floor((ctx.a - b0) / ((b1 - b0) / 6))
        cols = np.array(((236, 236, 232), (36, 70, 140), (206, 60, 50), (238, 206, 80), (44, 104, 92), (230, 230, 226)), float)
        return cols[np.clip(k, 0, 5).astype(int)]
    S = [Solid(lambda p: sd_profile(p, b0 - 0.01, b1 + 0.01, cb - 0.01, cf + 0.012, rz, 0.7), mat=roof, part=side(tile)), bx(tile, (b0, cb - 0.002, 1.8), (b1, cb + 0.002, 9.8), GLASS, glass=0.6)]
    w = (b1 - b0) / 6
    for k in (1, 2, 4):
        S.append(bx(tile, (b0 + k * w + 0.010, cb - 0.003, 3.6), (b0 + (k + 1) * w - 0.010, cb + 0.003, 8.8), mat=ads))
    for k in range(7):
        S.append(bx(tile, (b0 + k * w - 0.004, cb - 0.004, 1), (b0 + k * w + 0.004, cb + 0.004, 10.0), GREEN))
    S.append(bx(tile, (b0 + 0.10, cb + 0.012, 3.0), (b1 - 0.16, cb + 0.036, 3.6), (62, 58, 56)))
    return nocut(S)


def painted(tile, cb):
    """Univerzita and Technická (2019): three big panels in brown timber frames on a concrete base, painted with squares, quarter circles and triangles in red, black and white,
    under a thin anthracite roof rising to the track"""
    if not _open(tile):
        return []
    b0, b1, z0, z1 = 0.17, 0.83, 3.0, 10.4
    w = (b1 - b0) / 3
    cell = w / 7.4

    def wall(ctx):
        k = np.clip(np.floor((ctx.a - b0) / w), 0, 2)
        u, v = np.mod(ctx.a - b0, w), ctx.z - z0
        frame = (u < 0.012) | (u > w - 0.012) | (v < 0.7) | (v > z1 - z0 - 0.7)
        i, j = np.floor((u - 0.012) / cell), np.floor((v - 0.7) / 1.5)
        fu, fv = np.mod((u - 0.012) / cell, 1), np.mod((v - 0.7) / 1.5, 1)
        h = np.mod(i * 7 + j * 13 + k * 5 + i * j * 3, 11)
        white, black, red = np.array((240, 240, 236), float), np.array((38, 38, 42), float), np.array((206, 40, 44), float)
        out = np.tile(white, (ctx.z.size, 1))
        full = (h < 3) | ((h == 5) & (np.hypot(fu, fv) < 1.0)) | ((h == 7) & (fu > fv))
        out = np.where(full[:, None], np.where((np.mod(h + i, 3) == 0)[:, None], red, black), out)
        return np.where(frame[:, None], np.array((150, 94, 58), float), out)

    def rz(c):
        return 11.0 + 1.0 * np.clip((c - cb) / 0.13, 0, 1)
    S = [bx(tile, (b0 - 0.01, cb - 0.004, 0), (b1 + 0.01, cb + 0.050, z0), (178, 176, 170), snow=True), bx(tile, (b0, cb, z0), (b1, cb + 0.012, z1), mat=wall),
         Solid(lambda p: sd_profile(p, b0 - 0.03, b1 + 0.03, cb - 0.016, cb + 0.130, rz, 0.9), (66, 70, 76), part=side(tile))]
    for a in (b0, b0 + w, b0 + 2 * w, b1):
        S.append(bx(tile, (a - 0.006, cb - 0.002, z0), (a + 0.006, cb + 0.020, 11.4), (58, 62, 68)))
    return nocut(S)


def _stop(ground, shelter=None):
    def model(tile):
        if ground == "island":
            S, cb, cp = [_slab(tile, 0.165, EDGE, 1.2, (164, 162, 158), True, RED)] + railing(tile, 0.171, GREY), 0.188, 0.310
        elif ground == "street":
            S, cb, cp = [_slab(tile, 0.0, bus.KERB, 1.0, (160, 158, 154), True, RED, back=False)], 0.012, 0.128
        else:
            S, cb, cp = [_slab(tile, 0.085, EDGE, 1.2, (150, 146, 142), True, RED)], 0.105, 0.300
        if shelter is not None:
            S += shelter(tile, cb)
        return S + post(tile, cp)
    model.rooflights = {"lo": 0.30 if ground != "street" else 0.28, "hi": 0.45, "zmin": 16.0}
    if ground == "street":
        model.road = True
    return model


MODELS = {
    "pltr_island": _stop("island"), "pltr_island_red": _stop("island", red_frame), "pltr_island_green": _stop("island", long_green),
    "pltr_street": _stop("street"), "pltr_street_green": _stop("street", long_green), "pltr_uni": _stop("uni", painted), "pltr_uni_open": _stop("uni"),
}

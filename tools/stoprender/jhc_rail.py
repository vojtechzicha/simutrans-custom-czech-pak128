"""Railway platforms of the Jihočeský kraj (group StationsJHC), after the list of the Jihočeský timetable session (stations_rail.md, 28 December 2026) and the photographs named per model."""
from __future__ import annotations

import numpy as np

from core import Solid, sd_capsule, sd_cyl_z, sd_profile
from kvk import bar
from metro import ends, noisy, side
from pak_road import nocut
from rail import CAN_C, PLAT_Z, YELLOW, benches, every, open_platform, platform

V_RED, V_BASE = (196, 40, 44), (170, 160, 150)


def veseli(tile):
    """Veselí nad Lužnicí: everything in strong red, two rows of round posts, on them a wide, very flat butterfly roof of light ribbed sheet; the row of round holes of its cross beams shows on the red edge (photo Železniční stanice Veselí nad Lužnicí
    (září roku 2026); vlakemjednoduse.cz, August 2025)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 13.8

    def rz(c):
        return z0 + 1.7 * np.clip(np.asarray(c) / CAN_C, 0, 1)

    def sheet(ctx):
        out = noisy((186, 188, 186), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.028) < 0.010)[:, None], out - 14, out)
        rim = (ctx.c < 0.016) | (tile.end_a0 & (ctx.a < a0 + 0.012)) | (tile.end_a1 & (ctx.a > a1 - 0.012)) | (ctx.n[:, 2] < 0.35)
        return np.where(rim[:, None], np.array(V_RED, float), out)

    def edge(ctx):
        hole = (np.mod(ctx.a, 1 / 18) - 1 / 36) ** 2 * 64 ** 2 + ((ctx.z - z0 - 1.9) * 1.5) ** 2 < 0.85
        return np.where(hole[:, None], np.array((104, 26, 30), float), np.array(V_RED, float))
    S = [platform(tile, base=V_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.008, z0 + 0.7), (a1, CAN_C + 0.003, z0 + 3.0), mat=edge)]
    P = []
    for a in every(tile, 1 / 3, 1 / 6):
        P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.075, 0.0085, PLAT_Z, z0 + 0.6), V_RED, sp, snow=False), Solid(lambda p, a=a: sd_capsule(p, (a, 0.075, z0 - 1.4), (a, 0.150, z0 + 0.6), 0.55), V_RED, sp, snow=False)]
    return S + nocut(P) + benches(tile, (62, 62, 66), (70, 72, 76), at=(0.0, 0.5, 1.0), c=0.04)


veseli.island = True
veseli.rooflights = {"zmin": 13.0}
MODELS = {"jhc_veseli": veseli, "jhc_veseli_open": open_platform(base=V_BASE, line=YELLOW, post=(170, 176, 180), kind="led", bench=(62, 62, 66), fence=V_RED)}

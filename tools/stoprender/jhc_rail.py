"""Railway platforms of the Jihočeský kraj (group StationsJHC), after the list of the Jihočeský timetable session (stations_rail.md, 28 December 2026) and the photographs named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, Solid, sd_capsule, sd_cyl_z, sd_profile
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


# ----------------------------------------------------------------- České Budějovice
CB_GREY, CB_BASE, CB_GREEN = (70, 76, 86), (190, 188, 182), (34, 136, 106)


def budejovice(stairs=False):
    def model(tile):
        """České Budějovice: the old iron roof kept in the rebuilding, a low pitched tent of grey sheet on two rows of slim dark grey cast iron columns with rings and leaf capitals; on the piece with the stairs their green-turquoise railing with Art
        Nouveau flowers (photos České Budějovice, nádraží, nástupiště; Nástupiště České Budějovice 1 and 4; vlakemjednoduse.cz, March 2025)"""
        a0, a1, sp = *ends(tile, 0.04), side(tile)
        z0 = 12.8

        def rz(c):
            return z0 + 3.4 * (1 - np.clip(np.asarray(c) / CAN_C, 0, 1))

        def sheet(ctx):
            out = noisy((150, 156, 164), ctx, 5)
            out = np.where((np.mod(ctx.a, 0.040) < 0.010)[:, None], out - 16, out)
            ridge = ctx.c < 0.010
            return np.where((ridge | (ctx.n[:, 2] < 0.35))[:, None], np.array(CB_GREY, float), out)
        S = [platform(tile, base=CB_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.8), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.006, z0 - 0.5), (a1, CAN_C + 0.004, z0 + 1.0), CB_GREY)]
        P = []
        for a in every(tile, 1 / 3, 1 / 6):
            P += [Solid(lambda p, a=a: sd_cyl_z(p, a, 0.120, 0.0070, PLAT_Z, z0 + 0.8), CB_GREY, sp, snow=False), Solid(lambda p, a=a: sd_cyl_z(p, a, 0.120, 0.0125, PLAT_Z, PLAT_Z + 1.8), CB_GREY, sp, snow=False), Solid(lambda p, a=a: sd_cyl_z(p, a, 0.120, 0.0120, z0 - 2.2, z0 - 1.2), CB_GREY, sp, snow=False)]
            P += [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, 0.120, z0 - 1.6), (a + s * 0.060, 0.120, z0 + 0.4), 0.5), CB_GREY, sp, snow=False) for s in (-1, 1)]
        for on, e in ((tile.end_a0, a0), (tile.end_a1, a1)):
            if on:
                P.append(bar(tile, (e - 0.006, 0.0, z0 - 2.4), (e + 0.006, 0.098, z0 - 0.2), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 + 1.3) < 0.6) & (ctx.c < 0.088) & (np.mod(ctx.c, 0.018) < 0.012))[:, None], np.array((244, 246, 248), float), np.array((34, 48, 104), float))))
        if stairs:
            def iron(ctx):
                u, v = np.mod(ctx.a, 0.060) - 0.030, ctx.z - PLAT_Z - 2.4
                ring = np.abs(np.hypot(u * 64, v) - 1.1) < 0.35
                return np.where((ring | (np.abs(ctx.z - PLAT_Z - 4.3) < 0.35) | (np.abs(ctx.z - PLAT_Z - 0.6) < 0.3) | (np.abs(u) < 0.004) | (np.abs(np.abs(u) - 0.030) < 0.004))[:, None], np.array(CB_GREEN, float), np.array((150, 196, 180), float))
            P += [bar(tile, (0.16, 0.076, PLAT_Z), (0.84, 0.081, PLAT_Z + 4.7), mat=iron), bar(tile, (0.16, 0.0, PLAT_Z), (0.166, 0.081, PLAT_Z + 4.7), CB_GREEN), bar(tile, (0.18, -0.005, PLAT_Z), (0.83, 0.070, PLAT_Z + 0.15), (52, 54, 58))]
            return S + nocut(P)
        return S + nocut(P) + benches(tile, CB_GREEN, (60, 66, 74), at=(0.0, 0.5, 1.0), c=0.05)
    model.island = True
    model.rooflights = {"zmin": 13.0}
    return model


MODELS.update({"jhc_cb": budejovice(), "jhc_cb_stairs": budejovice(True), "jhc_cb_open": open_platform(base=CB_BASE, line=YELLOW, post=(170, 176, 180), kind="cobra", bench=CB_GREEN)})


# ----------------------------------------------------------------- České Velenice
VE_C, VE_BASE, VE_BLUE = (226, 196, 134), (180, 176, 168), (62, 104, 190)


def velenice(tile):
    """České Velenice: a wide thin concrete roof in warm sand-yellow, rising towards both edges, on one row of thick posts that open into arms like a tree (photos Železniční stanice České Velenice (září 2026); České Velenice - nádraží, nástupiště, 2024-03, obr01;
    atlasdrah.net 11796 in the list)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    z0 = 11.6

    def rz(c):
        return z0 + 3.4 * np.clip(np.asarray(c) / CAN_C, 0, 1) ** 1.3

    def slab(ctx):
        out = noisy((206, 186, 142), ctx, 7)
        out = np.where((ctx.c < 0.010)[:, None], out - 26, out)
        rim = (ctx.c > CAN_C - 0.010) | (ctx.n[:, 2] < 0.35)
        return np.where(rim[:, None], np.array(VE_C, float) + 10, out)

    def tree(p, a):
        x, c, z = np.abs(p[0] / TW - a), p[1] / TW, p[2] / ZW
        t = np.clip((z - (z0 - 5.0)) / 6.0, 0, 1) ** 2
        return np.maximum(np.maximum((x - 0.020 - 0.085 * t) * TW, np.maximum(-c, c - 0.026 - 0.120 * t) * TW) * 0.6, np.maximum(PLAT_Z - z, z - rz(c)) * ZW * 0.6)
    S = [platform(tile, base=VE_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 1.1), mat=slab, part=sp), bar(tile, (a0, CAN_C - 0.006, z0 + 2.6), (a1, CAN_C + 0.004, z0 + 4.5), tuple(v + 8 for v in VE_C))]
    P = [Solid(lambda p, a=a: tree(p, a), VE_C, sp, snow=False) for a in every(tile, 1 / 2, 1 / 4)]
    for on, e in ((tile.end_a0, a0), (tile.end_a1, a1)):
        if on:
            P.append(bar(tile, (e - 0.006, 0.0, z0 - 1.6), (e + 0.006, 0.090, z0 + 0.4), mat=lambda ctx: np.where(((np.abs(ctx.z - z0 + 0.6) < 0.6) & (ctx.c < 0.080) & (np.mod(ctx.c, 0.018) < 0.012))[:, None], np.array((244, 246, 248), float), np.array((34, 48, 104), float))))
    return S + nocut(P) + benches(tile, VE_BLUE, (70, 78, 92), at=(0.0, 0.5, 1.0), c=0.05)


velenice.island = True
velenice.rooflights = {"zmin": 13.0}
MODELS.update({"jhc_velenice": velenice, "jhc_velenice_open": open_platform(base=VE_BASE, line=YELLOW, post=(170, 176, 180), kind="cobra", bench=VE_BLUE, fence=VE_BLUE)})


# ------------------------------------------------ Zliv, Jindřichův Hradec narrow gauge, Nové Údolí, Tábor B (nos. 25, 27, 36, 37)
ZL_BLUE, ZL_BASE = (70, 86, 108), (164, 146, 130)
JHMD_RED, JHMD_BASE = (122, 40, 40), (166, 160, 150)


def udoli(tile):
    """Nové Údolí, the terminal at the Bavarian border: a long timber hall open on both sides, dark red-brown boards, a steep gable roof of grey shingles, posts with slanting braces, benches, windows without glass in the board wall, green-turquoise railings (photos Nové Údolí železniční zastávka (srpen 2024); Nové Údolí
    železniční stanice)"""
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    D, cm = (124, 64, 48), CAN_C / 2
    z0 = 12.6

    def rz(c):
        return z0 + 6.2 * (1 - np.abs(np.asarray(c) - cm) / (cm + 0.02))

    def roof(ctx):
        out = noisy((116, 122, 126), ctx, 9)
        out = np.where((np.mod(ctx.z, 1.3) < 0.4)[:, None], out - 14, out)
        return np.where((ctx.n[:, 2] < 0.2)[:, None], np.array((98, 54, 42), float), out)

    def boards(ctx):
        out = noisy(D, ctx, 8)
        return np.where((np.mod(ctx.z, 1.1) < 0.3)[:, None], out - 18, out)
    top = 6.4 if tile.near else z0
    S = [platform(tile, base=(176, 168, 158), line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.018, CAN_C + 0.018, rz, 0.9), mat=roof, part=sp)]
    P = [bar(tile, (a, 0.004, PLAT_Z), (b, 0.012, top), mat=boards) for a, b in ((a0, 0.10), (0.24, 0.42), (0.58, 0.76), (0.90, a1)) if b > a] + [bar(tile, (a0, 0.004, PLAT_Z), (a1, 0.012, 6.4), mat=boards)]
    if not tile.near:
        P.append(bar(tile, (a0, 0.004, 10.2), (a1, 0.012, z0), mat=boards))
    for a in every(tile, 1 / 3, 1 / 6):
        P += [bar(tile, (a - 0.008, CAN_C - 0.020, PLAT_Z), (a + 0.008, CAN_C - 0.004, z0 + 0.4), D)] + [Solid(lambda p, a=a, s=s: sd_capsule(p, (a, CAN_C - 0.012, 9.6), (a + s * 0.055, CAN_C - 0.012, z0 + 0.2), 0.5), D, sp, snow=False) for s in (-1, 1)]
    if tile.end_a0 or tile.end_a1:
        e = a0 + 0.006 if tile.end_a0 else a1 - 0.006
        P.append(Solid(lambda p: np.maximum(np.maximum((np.abs(p[0] / TW - e) - 0.006) * TW, np.maximum(0.006 * TW - p[1], p[1] - (CAN_C - 0.006) * TW)), np.maximum(z0 - 0.4 - p[2] / ZW, p[2] / ZW - rz(p[1] / TW)) * ZW * 0.6), mat=boards, part=sp, snow=False))
    return S + nocut(P) + benches(tile, (150, 98, 64), D, at=(0.33, 0.67), c=0.05)


def tabor_b(tile):
    """Tábor, "nástupiště B" of the line to Bechyně beside the station square: a low narrow platform of pink-red paving with a grey edge, a bright blue railing along its back, no roof (by the list's words)"""
    from low import Z as LOW_Z
    a0, a1, sp, B = *ends(tile, 0.03), side(tile), (40, 104, 206)

    def pave(ctx):
        out = noisy((190, 122, 112), ctx, 9)
        out = np.where(((np.mod(ctx.a, 0.026) < 0.004) | (np.mod(ctx.c, 0.026) < 0.004))[:, None], out - 16, out)
        return np.where((ctx.c > 0.300)[:, None], noisy((176, 174, 168), ctx, 6), out)
    from core import sd_box
    S = [Solid(lambda p: sd_box(p, (a0, 0.13, -1), (a1, 0.335, LOW_Z)), mat=pave, part=sp)]
    S += [bar(tile, (a0, 0.140, LOW_Z + z), (a1, 0.146, LOW_Z + z + 0.5), B) for z in (1.9, 3.9)] + [bar(tile, (a - 0.004, 0.139, LOW_Z), (a + 0.004, 0.147, LOW_Z + 4.3), B) for a in every(tile, 1 / 8, 1 / 16)]
    if tile.end_a0 or tile.end_a1:
        c = 0.20 if tile.end_a0 else 0.80
        S += [bar(tile, (c - 0.075, 0.155, LOW_Z + 6.4), (c + 0.075, 0.162, LOW_Z + 9.2), mat=lambda ctx: np.where(((np.abs(ctx.z - LOW_Z - 7.8) < 0.55) & (np.mod(ctx.a, 0.018) < 0.011) & (np.abs(ctx.a - c) < 0.062))[:, None], np.array((240, 240, 240), float), np.array((30, 62, 158), float)))] + [bar(tile, (x - 0.004, 0.156, LOW_Z), (x + 0.004, 0.161, LOW_Z + 6.6), (130, 136, 142)) for x in (c - 0.06, c + 0.06)]
    return nocut(S)


def _canopy(col, top, base, under=(150, 154, 156), rise=2.2, line=None):
    from brno import v_canopy
    return v_canopy(col, col, under, top, base, fascia=top, rise=rise, z0=13.2, tactile=False, line=line)


udoli.rooflights = {"lo": 0.26, "hi": 0.44, "zmin": 11.0, "tint": (150, 156, 158)}
MODELS.update({"jhc_zliv": _canopy(ZL_BLUE, (122, 80, 68), ZL_BASE, line=YELLOW), "jhc_zliv_open": open_platform(base=ZL_BASE, tactile=False, line=YELLOW, post=(120, 128, 138), kind="cobra"),
               "jhc_jhmd": _canopy(JHMD_RED, (132, 134, 134), JHMD_BASE), "jhc_jhmd_open": open_platform(base=JHMD_BASE, tactile=False, post=(120, 70, 66), kind="cobra", fence=JHMD_RED),
               "jhc_udoli": udoli, "jhc_udoli_open": open_platform(base=(176, 168, 158), line=YELLOW, post=(92, 100, 100), kind="led", fence=(40, 140, 128)), "jhc_tabor_b": tabor_b})

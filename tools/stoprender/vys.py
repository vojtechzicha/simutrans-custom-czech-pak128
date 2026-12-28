"""Railway platforms of the Kraj Vysočina (group StationsVYS), after the list of the Vysočina timetable session (stations.md of 28 December 2026) and the photographs named per model."""
from __future__ import annotations

from brno import v_canopy
from core import Solid, sd_box
from metro import ends, side
from rail import SODIUM, open_platform

BLUE, SOFFIT, SHEET = (34, 62, 152), (202, 204, 200), (112, 118, 126)


def blue_butterfly(base, tactile, line):
    """Havlíčkův Brod, Žďár nad Sázavou (high platform) and Jihlava (concrete slabs): one row of strong blue steel posts, two arms rising to both sides, ribbed sheet with a pale underside, the blue
    name board standing on the roof's head (photos Jihlava nádraží (2); První nástupiště v Havlíčkově Brodě 02; Nádraží Žďár nad Sázavou 08)"""
    canopy = v_canopy(BLUE, BLUE, SOFFIT, SHEET, base, fascia=BLUE, tactile=tactile, line=line)

    def model(tile):
        S = canopy(tile)
        a0, a1 = ends(tile, 0.04)
        for end, a in ((tile.end_a0, a0 + 0.012), (tile.end_a1, a1 - 0.012)):
            if end:
                def board(ctx):
                    import numpy as np
                    out = np.tile(np.array((30, 66, 160), float), (ctx.z.size, 1))
                    on = (np.abs(ctx.z - 18.2) < 0.55) & (ctx.c < 0.115) & (np.mod(ctx.c, 0.020) < 0.013)
                    return np.where(on[:, None], np.array((240, 242, 244), float), out)
                S.append(Solid(lambda p, a=a: sd_box(p, (a - 0.007, -0.01, 16.9), (a + 0.007, 0.135, 19.5)), mat=board, part=side(tile), snow=False))
        return S
    model.__dict__.update(canopy.__dict__)
    return model


HIGH, LOW, TRB = (190, 186, 178), (152, 148, 140), (176, 174, 170)
YELLOW = (222, 190, 62)
MODELS = {
    "vys_blue": blue_butterfly(HIGH, True, YELLOW),
    "vys_blue_open": open_platform(base=HIGH, line=YELLOW, post=(150, 156, 160), kind="cobra", head=SODIUM),
    "vys_blue_low": blue_butterfly(LOW, False, None),
    "vys_blue_low_open": open_platform(base=LOW, tactile=False, post=(150, 156, 160), kind="cobra", head=SODIUM),
    # Třebíč (photos Overview of reconstructed Třebíč train station; Brejlovec2): anthracite posts, a white ribbed underside
    "vys_trebic_rail": v_canopy((52, 56, 62), (52, 56, 62), (226, 228, 228), (120, 124, 130), TRB, line=YELLOW, rise=2.6),
    "vys_trebic_rail_open": open_platform(base=TRB, line=YELLOW, post=(52, 56, 62), kind="led", fence=(44, 108, 190)),
}


# ---------------------------------------------------------------------- Přibyslav
P_DARK, P_BASE = (62, 66, 72), (186, 184, 178)


def pribyslav(tile):
    """Přibyslav, rebuilt since 2025: one dark anthracite steel roof over the island in a single slope, on a row of dark posts, white panels between its beams, under it a long glass wall in dark frames on a base of grey split stone round the stairs, a raw concrete lift box at the end (photos Nádraží v rekonstrukci
    (Přibyslav) 1 and Nádraží v rekonstrukci (Přibyslav), January 2026). The slope runs on over both halves of an island: it rises towards the track of the tile whose platform is on the near side"""
    import numpy as np
    from kvk import bar
    from metro import noisy
    from pak_road import nocut
    from rail import CAN_C, benches, every, platform
    from core import sd_profile
    a0, a1, sp = *ends(tile, 0.04), side(tile)
    s = 1.0 if tile.near else -1.0
    zm = 14.6

    def rz(c):
        return zm + s * 2.0 * np.clip(np.asarray(c) / CAN_C, 0, 1)

    def sheet(ctx):
        out = noisy((104, 108, 114), ctx, 5)
        out = np.where((np.mod(ctx.a, 0.050) < 0.008)[:, None], out - 14, out)
        return np.where((ctx.n[:, 2] < 0.35)[:, None], np.array(P_DARK, float), out)

    def rake(ctx):
        return np.where((np.mod(ctx.a, 1 / 6) < 0.020)[:, None], np.array(P_DARK, float), np.array((234, 236, 236), float))
    ze = zm + s * 2.0
    S = [platform(tile, base=P_BASE, line=YELLOW), Solid(lambda p: sd_profile(p, a0, a1, -0.01, CAN_C, rz, 0.9), mat=sheet, part=sp), bar(tile, (a0, CAN_C - 0.008, ze - 0.9), (a1, CAN_C + 0.002, ze + 0.1), mat=rake), bar(tile, (a0, CAN_C - 0.004, ze + 0.1), (a1, CAN_C + 0.004, ze + 1.1), P_DARK)]
    P = [bar(tile, (a - 0.012, 0.0, 4.0), (a + 0.012, 0.018, zm), P_DARK) for a in every(tile, 1 / 3, 1 / 6)]
    if not (tile.end_a0 or tile.end_a1):
        def stone(ctx):
            j = (np.mod(ctx.z, 0.9) < 0.18) | (np.mod(ctx.a + 0.02 * np.floor(ctx.z / 0.9), 0.040) < 0.005)
            return np.where(j[:, None], np.array((112, 110, 106), float), noisy((150, 146, 140), ctx, 12))
        P += [bar(tile, (0.0, 0.070, 3.5), (1.0, 0.078, 6.0), mat=stone), Solid(lambda p: sd_box(p, (0.0, 0.072, 6.0), (1.0, 0.076, 11.6)), (184, 202, 208), part=sp, glass=0.55)]
        P += [bar(tile, (a - 0.004, 0.070, 6.0), (a + 0.004, 0.078, 12.0), P_DARK) for a in np.arange(1 / 16, 1.0, 1 / 8)] + [bar(tile, (0.0, 0.069, 11.6), (1.0, 0.079, 12.1), P_DARK), bar(tile, (0.0, -0.002, 3.5), (1.0, 0.066, 3.7), (58, 58, 60))]
    else:
        P += benches(tile, (72, 78, 84), P_DARK, at=(0.5,), c=0.06)
        if tile.end_a1 and not tile.end_a0:
            P.append(bar(tile, (0.60, 0.0, 3.5), (0.74, 0.060, 13.0), mat=lambda ctx: np.where(((np.abs(ctx.a - 0.67) < 0.035) & (ctx.z < 9.6) & (np.abs(ctx.n[:, 1]) > 0.7))[:, None], np.array((112, 118, 126), float), noisy((176, 174, 168), ctx, 9))))
    return S + nocut(P)


pribyslav.island = True
pribyslav.rooflights = {"zmin": 13.0}
MODELS.update({"vys_pribyslav": pribyslav, "vys_pribyslav_open": open_platform(base=P_BASE, line=YELLOW, post=(96, 102, 108), kind="led", bench=(72, 78, 84))})

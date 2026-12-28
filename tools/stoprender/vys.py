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
    "vys_trebic": v_canopy((52, 56, 62), (52, 56, 62), (226, 228, 228), (120, 124, 130), TRB, line=YELLOW, rise=2.6),
    "vys_trebic_open": open_platform(base=TRB, line=YELLOW, post=(52, 56, 62), kind="led", fence=(44, 108, 190)),
}

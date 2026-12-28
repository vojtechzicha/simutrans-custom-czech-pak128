"""The ordinary road stops of the Liberecký kraj (VZ-StationsLBK-road), after the list of the session of that kraj (stops_lbk.md of 28 December 2026: 64 village stops on street view, looked at only) and photographs on Wikimedia Commons:
the IDOL sign of the villages with their shelters, the red and the grey posts of Liberec with the green arched shelter, the new shelter of Jablonec nad Nisou and the round-topped post of Česká Lípa. The owner chose the signs from pictures on
28 December 2026."""
from __future__ import annotations

import numpy as np

import signs
from bus import EDGE
from core import Solid, sd_profile
from iredo_road import SHELTERS, box, timber, village
from metro import side
from msk_road import tinted
from pak_road import arched_shelter, litter, nocut
from plk_road import DARK_GREEN, _shelter, city_light, dark_glass, folded, wing

ZINC, ANTHRACITE, LIBEREC_GREEN = (168, 174, 178), (58, 62, 68), (46, 92, 78)


def _post(name, bin_=None):
    def draw(tile):
        S = signs.post(tile, name)
        return S + litter(tile, signs.head(tile, off=0.19), 0.075, bin_, z=0.3) if S and bin_ else S
    return draw


def one_arch(tile):
    """One wide arch of milky sheet on grey posts, glass on three sides, an orange bench (photo Staré Splavy, hl. sil. (01), 2024)"""
    return arched_shelter(tile, ZINC, b0=0.41, bays=1, w=0.330, sheet=(222, 226, 220), poster=False, bench=(204, 104, 52))


def small_arches(tile):
    """The same with a row of three small arches in green (Osečná)"""
    return arched_shelter(tile, DARK_GREEN, b0=0.34, bays=3, w=0.145, sheet=(224, 228, 222), poster=False, bench=(150, 104, 66))


def liberec(tile):
    """The shelter of Liberec: dark green to teal posts, clear glass, a row of four small barrels of milky sheet, a wooden bench and a lit poster case as the end wall (photo Liberec I-Staré Město - tramvajová zastávka Průmyslová škola
    (listopad 2026))"""
    return arched_shelter(tile, LIBEREC_GREEN, b0=0.27, bays=4, w=0.135, sheet=(214, 216, 204), poster=True, bench=(116, 84, 60))


def klasterni(tile):
    """The new shelter of Liberec (Klášterní, 2025): thin nearly black posts, a flat roof rising to the road whose brown boards show along its edge, white marks on the glass"""
    def rz(c):
        return 9.6 + 2.2 * np.clip(np.asarray(c) / EDGE, 0, 1)
    S = _shelter(tile, (40, 42, 46), rz, (104, 108, 112), 0.6, 0.62, (150, 106, 70))
    if not S:
        return S
    top = float(rz(np.array(EDGE)))
    return S + nocut([box(tile, (0.348, EDGE - 0.003, top - 1.0), (0.812, EDGE + 0.004, top + 0.7), (158, 104, 62))] + [box(tile, (a - 0.003, 0.024, 5.4), (a + 0.003, 0.028, 6.6), (246, 248, 248)) for a in np.arange(0.385, 0.790, 0.030)])


MASONRY = {(156, 122, 106): (186, 184, 178), (236, 226, 202): (242, 242, 236), (102, 68, 54): (148, 52, 58), (100, 68, 54): (148, 52, 58), (222, 164, 72): (206, 204, 196)}      # Lázně Libverda: white, a dark red roof edge
LOGS = {(206, 92, 66): (128, 92, 72), (34, 92, 62): (112, 84, 66), (236, 214, 84): (112, 84, 66), (160, 98, 56): (96, 66, 50)}                     # Svojkov: round logs under a low hipped roof
KINDS = {"timber": (tinted(timber, {(146, 98, 58): (134, 84, 54)}), "verge"), "logs": (tinted(SHELTERS["nameplate"][0], LOGS), "verge"), "masonry": (tinted(SHELTERS["masonry"][0], MASONRY), "verge"), "plastered": (SHELTERS["plastered"][0], "verge"),
         "tilted": (SHELTERS["tilted"][0], "paving"), "glass": (tinted(dark_glass, {DARK_GREEN: ANTHRACITE}), "paving"), "curved": (one_arch, "paving"), "arched": (small_arches, "paving"), "sheet": (folded, "verge"), "jablonec": (wing, "paving")}
MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _g in ("verge", "paving"):
        MODELS[f"lbk_r_{_g}{_e}"] = village(_post("idol"), None, _g, _x)
    for _n, (_f, _g) in KINDS.items():
        MODELS[f"lbk_r_{_n}{_e}"] = village(_post("idol"), _f, _g, _x)
    for _n, _s, _f in (("red", "dpmlj_red", None), ("red_arched", "dpmlj_red", liberec), ("grey", "dpmlj_grey", None), ("grey_arched", "dpmlj_grey", liberec), ("led", "dpmlj_led", None), ("led_flat", "dpmlj_led", city_light), ("klasterni", "dpmlj_grey", klasterni),
                       ("ceskalipa", "ceskalipa", None), ("ceskalipa_glass", "ceskalipa", tinted(dark_glass, {DARK_GREEN: ZINC}))):
        MODELS[f"lbk_r_{_n}{_e}"] = village(_post(_s, (52, 118, 74) if _s == "ceskalipa" else None), _f, "paving", _x)

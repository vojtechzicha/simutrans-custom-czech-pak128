"""The ordinary road stops of the Liberecký kraj, after the list of the session of that kraj (stops_lbk.md of 28 December 2026) and photographs on Wikimedia Commons: the IDOL sign of the villages and the posts of Liberec. Under construction: the
models are not in any station.yaml yet."""
from __future__ import annotations

import signs
from iredo_road import village


def _post(name):
    return lambda tile: signs.post(tile, name)


MODELS = {}
for _x in (False, True):
    _e = "_bs" if _x else ""
    for _n, _s in (("idol", "idol"), ("red", "dpmlj_red"), ("grey", "dpmlj_grey"), ("led", "dpmlj_led")):
        MODELS[f"lbk_r_{_n}{_e}"] = village(_post(_s), None, "paving", _x)

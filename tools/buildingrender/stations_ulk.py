"""Buildings at the stations of the Ústecký kraj (group StationsULK) on stationkit.py, after the lists of the Ústecký timetable session (28 December 2026) and the photographs named per model."""
from __future__ import annotations

import numpy as np

from core import TW, ZW, sd_cyl_z
from stationkit import apron, letters, paint, seen
from stations import box, gutter
from stations_olk import flat_roof
from village import flat, m

STONE, BLACK = (222, 200, 152), (46, 48, 54)


def _sandstone(ctx):
    out = flat(STONE, 9)(ctx)
    row = np.floor(ctx.z / 1.25)
    s = np.where(np.abs(ctx.n[:, 1]) > np.abs(ctx.n[:, 0]), ctx.x, ctx.y)
    return np.where(((np.mod(ctx.z, 1.25) < 0.25) | (np.mod(s + row * 0.021, 0.052) < 0.005))[:, None], out - 22, out)


def zatec_terminal(rot, snow):
    """Žatec, the bus terminal (2015): low blocks of pale yellow sandstone with passages between them under one thin black flat roof with the white name along its edge, out of which a windowless round drum of the same stone rises (photos Žatec
    autobusové nádraží; Žatec, autobusové nádraží (1), August 2026)"""
    H = m(4.2)

    def wall(ctx):
        out = _sandstone(ctx)
        f = np.abs(ctx.n[:, 1]) > 0.7
        d = f & (np.abs(ctx.x - 0.46) < 0.050) & (ctx.z < m(2.8))
        out = paint(out, d, (112, 42, 44))
        w = f & (np.abs(ctx.x - 0.86) < 0.060) & (ctx.z > m(0.8)) & (ctx.z < m(2.8))
        return paint(out, w, (74, 86, 96))
    S = [rot.solid(box(a, b, 0.32, 0.62, 0, H), mat=wall) for a, b in ((0.06, 0.22), (0.34, 0.60), (0.74, 0.96))]
    S += [rot.solid(box(0.0, 1.0, 0.24, 0.74, H, H + m(0.55)), BLACK, snow=True), flat_roof(rot, 0.0, 1.0, 0.24, 0.74, H + m(0.55) - 0.2, (92, 92, 96)), letters(rot, 0.18, 0.72, 0.742, H - 0.1, H + m(0.5), (244, 244, 244), pitch=0.022, duty=0.66)]
    S += [rot.solid(lambda p: np.maximum(sd_cyl_z(p, 0.60, 0.46, 0.135, 0, m(8.0)), 0 * p[0] - 200), mat=_sandstone), rot.solid(lambda p: sd_cyl_z(p, 0.60, 0.46, 0.125, m(8.0) - 0.4, m(8.0) + 0.1), (150, 148, 142), snow=True)]
    S += [rot.solid(lambda p, x=x: sd_cyl_z(p, x, 0.715, 0.006, 0, H), BLACK) for x in (0.04, 0.28, 0.67, 0.97)]
    return S + apron(rot, 0.5, 0.5, (176, 170, 160), (170, 166, 158))


MODELS = {"ulk_zatec_terminal": zatec_terminal}

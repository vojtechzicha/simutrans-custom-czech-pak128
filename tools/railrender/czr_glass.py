"""Night-lit passenger windows on the CZR ČD railjet / InterJet / ComfortJet art.

Lubak91 drew the side window band in plain greys inside a black (000000) frame:
4A4A4A panes, darker pillars and, over part of the band, a patch of lighter and
darker reflection greys. None of them is a lit-window special, so the cars never
lit up at night. `light(tile, col)` recolours the glass inside the frame:

- pillars and the darkest greys (mean <= 0x31) stay as drawn;
- reflections lighter than the panes (mean >= 0x52) -> 0x57656F (special 16);
- everything else (the panes, 3A3A3A..4A4A52) -> 0x4D4D4D (special 28).

With `windows_lit_when_loaded` the build then lights them only while passengers
are aboard. The band is found from its black frame lines: a short run of pixels
between two frame pixels, scanned down the columns in the side views (ne / sw) and
along the rows in the diagonal views (where the frame lines are 2-px steps), close
under the body top (not the bogies) and outside the end `END` of the car. Door
glass, the cab windscreen and the gangway glass have no black frame round them
and stay plain. The end-on views nw / se show no side glass.
"""
import numpy as np

from render import T

PANE = np.array([0x4D, 0x4D, 0x4D], np.uint8)   # special 28
REFL = np.array([0x57, 0x65, 0x6F], np.uint8)   # special 16
DARK_MAX = 0x31   # mean at or below: pillar / frame shade, kept
REFL_MIN = 0x52   # mean at or above: light reflection
END = 0.12        # share of the car's length at each end that is never band
RUN_MAX = {True: 4, False: 8}  # glass run between two frame pixels, at most:
#                                 vertical (side views, band 3 rows) / horizontal
TOP_MAX = 14      # band pixels lie at most this far below the body top in their column
# screen axis of the car per view (0=w, 1=nw, 2=n, 3=ne, 4=e, 5=se, 6=s, 7=sw)
AXIS = {0: (2, 1), 2: (2, -1), 3: (1, 0), 4: (2, 1), 6: (2, -1), 7: (1, 0)}


def band(tile, col):
    """Boolean mask of the side window band: short vertical runs of non-black
    pixels between two black frame pixels, in the upper body, away from the ends."""
    h, w = tile.shape[:2]
    mask = np.zeros((h, w), bool)
    if col not in AXIS:
        return mask
    ax, ay = AXIS[col]
    body = (tile != np.array(T, np.uint8)).any(2)
    ys, xs = np.nonzero(body)
    if not len(xs):
        return mask
    proj = xs * ax + ys * ay
    lo, hi = proj.min(), proj.max()
    margin = END * (hi - lo)
    black = (tile == 0).all(2)
    top = np.where(body.any(0), body.argmax(0), h)   # body top per pixel column
    # The frame lines are solid across the scan: columns in the side views,
    # rows in the diagonal views (there they are 2-px steps).
    vertical = ay == 0
    lines = range(w) if vertical else range(h)
    for i in lines:
        bl = np.nonzero(black[:, i] if vertical else black[i, :])[0]
        for a, b in zip(bl[:-1], bl[1:]):
            if not 1 < b - a <= RUN_MAX[vertical] + 1:
                continue
            for j in range(a + 1, b):
                x, y = (i, j) if vertical else (j, i)
                if y - top[x] > TOP_MAX:
                    continue
                p = x * ax + y * ay
                if lo + margin < p < hi - margin:
                    mask[y, x] = True
    return mask


def light(tile, col):
    """A copy of one 128x128 tile with its passenger glass in the lit specials."""
    out = tile.copy()
    m = band(tile, col)
    if not m.any():
        return out
    lum = tile.astype(int).mean(2)
    t = tile.astype(int)
    grey = t.max(2) - t.min(2) <= 0x10
    out[m & grey & (lum > DARK_MAX) & (lum < REFL_MIN)] = PANE
    out[m & grey & (lum >= REFL_MIN)] = REFL
    return out


def light_row(row):
    return [light(t, c) for c, t in enumerate(row)]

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


# ------------------------------------------------------------------ ÖBB railjet
# The CZR ÖBB railjet frames its window band in red, not black, and only the
# Bmpvz / Ampz have 4A4A4A panes: the Bmpz, ARbmpz and Afmpz glass is a dark
# red-tinted grey (311919, 212129, 292931 ...). All cars share one drawing, so
# the band is a strip of the perpendicular coordinate d per view, measured on
# the 4A4A4A panes of a reference car (`strips`). Along each d line, runs of dark
# low-chroma pixels at least `OBB_MIN_RUN` steps long are glass; red paint, the
# pink "railjet" logo of the ARbmpz and the cab door break or never start a run.
# Pane and pillar greys change from view to view (in the n view the Bmpz panes
# are a 191919..211019 dither between 101010 pillars), so a pillar is a dark pixel
# (<= OBB_PILLAR_MAX) at least OBB_PILLAR_STEP darker than the brightest pixel
# within two steps of it along the line; it stays as drawn.
OBB_PILLAR_MAX = 0x2A   # pillars are at most this light ...
OBB_PILLAR_STEP = 6     # ... and this much darker than the panes beside them
OBB_GLASS_MAX = 0x68    # brighter than this is paint, not glass
OBB_CHROMA = 0x1A       # max - min channel of glass pixels
OBB_MIN_RUN = 5


def _d(xs, ys, col):
    ax, ay = AXIS[col]
    return ys if ay == 0 else (2 * ys - xs if ay > 0 else 2 * ys + xs)


def strips(row, min_count=5):
    """{col: (dlo, dhi)} of the window band, from a car with 4A4A4A panes."""
    out = {}
    for col in AXIS:
        ys, xs = np.nonzero((row[col] == [0x4A, 0x4A, 0x4A]).all(2))
        d = _d(xs, ys, col)
        vals, counts = np.unique(d, return_counts=True)
        cnt = dict(zip(vals.tolist(), counts.tolist()))
        lo = hi = max(cnt, key=cnt.get)
        while cnt.get(lo - 1, 0) >= min_count:
            lo -= 1
        while cnt.get(hi + 1, 0) >= min_count:
            hi += 1
        out[col] = (lo, hi)
    return out


def light_strip(tile, col, strip):
    out = tile.copy()
    if col not in AXIS:
        return out
    h, w = tile.shape[:2]
    body = (tile != np.array(T, np.uint8)).any(2)
    ys, xs = np.nonzero(body)
    if not len(xs):
        return out
    ax, ay = AXIS[col]
    proj = xs * ax + ys * ay
    lo, hi = proj.min(), proj.max()
    margin = END * (hi - lo)
    t = tile.astype(int)
    lum = t.mean(2)
    glass = body & (t.max(2) - t.min(2) <= OBB_CHROMA) & (lum <= OBB_GLASS_MAX)
    for d in range(strip[0], strip[1] + 1):
        # the pixels of line d in order along the car
        if ay == 0:
            pts = [(x, d) for x in range(w)]
        else:
            pts = [(x, (d + x) // 2 if ay > 0 else (d - x) // 2) for x in range(w)
                   if (d + x) % 2 == 0]
        pts = [(x, y) for x, y in pts if 0 <= y < h]
        run = []
        for x, y in pts + [(None, None)]:
            if x is not None and glass[y, x]:
                run.append((x, y))
                continue
            if len(run) >= OBB_MIN_RUN:
                ls = [lum[ry, rx] for rx, ry in run]
                for k, (rx, ry) in enumerate(run):
                    p = rx * ax + ry * ay
                    if not lo + margin < p < hi - margin:
                        continue
                    near = max(ls[max(0, k - 2):k + 3])
                    if ls[k] <= OBB_PILLAR_MAX and ls[k] <= near - OBB_PILLAR_STEP:
                        continue
                    out[ry, rx] = REFL if lum[ry, rx] >= REFL_MIN else PANE
            run = []
    return out


def light_row_strips(row, strips_):
    return [light_strip(t, c, strips_.get(c)) if c in strips_ else t.copy()
            for c, t in enumerate(row)]

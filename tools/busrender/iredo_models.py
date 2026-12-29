"""Regional (IREDO, Královéhradecký kraj) buses as box models for the pak128
road projection, on the RegioJet coach pipeline (rj_vrender raycaster,
rj_busmodels.Coach helpers, rj_buses.calibration, rj_lane placement), so they
share the scale of the VZ-RegioJet and DPP Crossway PRO renders: lengths x
1.08, drawn width 3.1 m, true heights at 4.2 px/m, every livery band a whole
number of pixel rows counted from the body bottom Z0.

A bus is one body class (geometry, glazing, doors, ends) and one Livery
(paint and decals). The body asks the livery for the colour of every painted
pixel, so one livery paints every body and one body takes every livery.

Positions are REAL metres from the front (x). +v = right-hand (door) side,
-v = left (driver) side; on the right side screen-left is the rear, on the
left side screen-left is the front. Pixel rows k count up from Z0 (0.238 m
each): k = 0 is the lowest body row.

Pixel decals (Transdev figure, CDS lettering) are laid out in screen columns
(Coach.colidx), so they stay crisp in every view and read as seen in both
side views.
"""
import math

from rj_vrender import Box, Sh, PXZ
import rj_busmodels as C
from rj_busmodels import Coach, lerp

# ------------------------------------------------------------------ palette
GLASS = C.GLASS                   # special 28, lit when loaded
GLASS_HI = C.GLASS_HI             # special 16
SCREEN = C.SCREEN                 # driver's glass, never lit
SCREEN_HI = C.SCREEN_HI
BLACK = C.BLACK
PILLAR = (0x26, 0x27, 0x29)
UNDER = C.UNDER
PLATE = C.PLATE
HEAD = C.HEAD
TAIL = C.TAIL
CHROME = C.CHROME
MIRROR = (0x22, 0x22, 0x24)
MARKER = (0xF0, 0x8A, 0x20)       # amber side marker lamps (plain colour)
GRILLE = (0x6A, 0x6C, 0x6E)
GRILLE_DK = (0x44, 0x46, 0x48)
GREY_LINE = (0xA8, 0xAA, 0xAC)    # Iveco front bar
SCREEN_L = (0x4C, 0x5A, 0x66)     # lighter driver's / windscreen glass (SOR), never lit
SCREEN_LHI = (0x68, 0x7A, 0x8A)
LED = (0xF0, 0xA0, 0x18)          # amber destination LEDs (plain colour)
KHK_PANEL = (0xE4, 0xE5, 0xE8)    # the KHK sticker panel over the rear window
KHK_RED = (0xD6, 0x22, 0x2A)
KHK_BLUE = (0x1E, 0x4F, 0xA0)


def inside(x, a, b):
    return a <= x < b


# Body shape of the bodies that have a low() (the SOR CN / C / LC and ICN so
# far). The owner found the SORs "too tall and boxy at the bottom" next to the
# CZR / VTPsim hand-drawn buses (2026-10-22); on the comparison page of
# 2026-10-24 they kept the body on the ground and took the photo rear.
#   low     2.76 m wide (11-12 px end on, like the hand-drawn buses), the
#           lowest body row left off so the bus stands on its wheels (dark, a
#           grey hub, two rows below the body), the window band up to the roof
#           edge (a livery with a coloured strip over the windows keeps one row
#           of it), the SOR hump of HUMP, no rub strip, 1 px roof pods
#           narrowed with the body (a livery's roof bands show beside them),
#           the SOR rear as photographed (SOR_REAR "photo") and the livery's own
#           roof colour (white, like the hand-drawn buses)
#   low1    the first draft of 2026-10-22: as low, but the plain "block" rear
#           and white roofs drawn grey (ROOF_GREY)
#   raised  low with the body raised one row (Z0) on 1.1 m wheels with a light
#           hub and the rub strip kept (LOW_RUB); not taken (2026-10-24: the
#           front wheel turns into a black block with the rub strip)
#   orig    the shape before 2026-10-22 (3.1 m wide, flat bottom, square black
#           arches, a white strip over the windows, tall pods)
_LOW = dict(W2=1.38, SKIRT=1, ROUND_WHEEL=True, UNDER_INSET=None, hub_color=(0x5E, 0x60, 0x64),
            LOW_REAR=True, POD_W2=0.80)
SHAPES = {"low": dict(_LOW, SOR_REAR="photo", ROOF_GREY=None),
          "low1": dict(_LOW, SOR_REAR="block", ROOF_GREY=(0xC6, 0xC8, 0xCA)),
          "raised": dict(_LOW, Z0=0.538, wheel_r=0.55, hub_color=(0x9A, 0x9E, 0xA2), LOW_RUB=True,
                         SOR_REAR="photo", ROOF_GREY=None),
          "orig": None}
SHAPE = ["low"]

# The SOR hump (photos of SOR CN 12 on Wikimedia Commons: Liberec, autobusové nádraží,
# autobus (01) and (02); Milín; Příbram, autobusové nádraží, SOR; Radostice). The owner asked
# for it on 2026-12-22 ("taller in the back, but still not humpy"), turned down the falling
# roof (crest) and the taller rear (knee), so every humped SOR takes `low`. Over the bay of
# the middle door the roof edge, the window tops and the window bottoms climb together in a
# slant, the crest is right behind the door, and the roof falls a little towards the rear.
#   step   the square one-row step of 2026-10-24
#   knee   the slant, two rows high, then level
#   crest  the slant, two rows high, falling one row towards the rear
#   edge   crest with a row of body colour between the glass and the roof edge
#   low    knee with the front section one row lower, so the rear is no taller than with the
#          step and the front and rear windows are equally high
HUMPS = {"step": None, "knee": dict(rise=2.0, fall=0.0), "crest": dict(rise=2.0, fall=1.0),
         "edge": dict(rise=2.0, fall=1.0, edge=True), "low": dict(rise=2.0, fall=0.0, front=-1)}
HUMP = ["low"]


# ====================================================================== liveries
class Livery:
    """Plain white (BusLine KHK, KAD and every other plain white bus)."""
    slug = "bila"
    body = (0xF2, 0xF2, 0xF0)
    roof = (0xEE, 0xEE, 0xEB)
    ac = (0xEC, 0xEC, 0xE9)
    seam = (0xDA, 0xDB, 0xD9)
    bumper = None                 # colour of the lowest front/rear rows, None = body

    def side(self, bus, x, k, right):
        """decal colour at real x (from the front), row k; None = body paint."""
        return None

    def front(self, bus, v, k):
        return None

    def rear(self, bus, v, k):
        return None

    def ac_side(self):
        return Sh(tuple(c * 0.93 for c in self.ac))


class Transdev(Livery):
    """Transdev Čechy (ex-AUDIS BUS): white with the big red Transdev figure
    on each side just behind the front axle, small red mark on the front."""
    slug = "transdev"
    RED = (0xD8, 0x1E, 0x2C)
    # the figure as seen, top row first: hook stroke on the left, dot head
    # top right, the body/leg stroke running down to the right
    FIG = ["..##.#",
           ".#....",
           "#..##.",
           "#.##..",
           "#.#...",
           "#..#..",
           "#...#."]
    # the figure in five and in four rows, for lower panels shorter than FIG
    FIG_S = ["..##.#",
             "##.##.",
             "#.##..",
             "#.#.#.",
             "#.#..#"]
    FIG_XS = ["..##.#",
              "##.##.",
              "#.##..",
              "#.#.#."]

    def fig(self, bus, x):
        """(top row, figure): under the glazing; on a body standing on its
        wheels (SKIRT) the tallest figure that fits the panel"""
        if not bus.SKIRT:
            return bus.R_BAND0 - 1, self.FIG
        band = bus.band_at(x)
        top = (band[0] if band else bus.R_BAND0) - 1
        rows = top + 1 - bus.SKIRT
        for f in (self.FIG, self.FIG_S):
            if rows >= len(f):
                return top, f
        return top, self.FIG_XS

    def side(self, bus, x, k, right):
        k_top, fig = self.fig(bus, x)
        r = k_top - k
        if not 0 <= r < len(fig):
            return None
        x0 = bus.axles[0] + bus.FIG_DX            # left edge as seen
        if right:
            # screen-left is the rear: start at the rear end of the figure
            xs = x0 + 1.25
            c = bus.colidx(x, xs, backwards=True)
        else:
            c = bus.colidx(x, x0)
        row = fig[r]
        if 0 <= c < len(row) and row[c] == "#":
            return self.RED
        return None

    def front(self, bus, v, k):
        if k == 3 and 0.30 <= v < 0.55:
            return self.RED
        return None


class CDS(Livery):
    """CDS Náchod: all-over yellow, big red CDS and black NÁCHOD between the
    axles under the windows."""
    slug = "cds"
    body = (0xF6, 0xC4, 0x00)
    roof = (0xF8, 0xCC, 0x10)
    ac = (0xF8, 0xCC, 0x10)
    seam = (0xD8, 0xA8, 0x00)
    RED = (0xD8, 0x1E, 0x24)
    INK = (0x22, 0x22, 0x24)
    # 4-row bold caps, top row first
    TXT = ["###.##...##",
           "#...#.#.#..",
           "#...#.#...#",
           "###.##..##."]
    # the same in three rows, for a lower panel that has no room for four
    # (the Setra LE standing on its wheels, SKIRT)
    TXT_S = ["###.##...##",
             "#...#.#..#.",
             "###.##..##."]

    def side(self, bus, x, k, right):
        top = bus.R_BAND0 - 2
        txt = self.TXT if top + 1 - len(self.TXT) >= bus.SKIRT else self.TXT_S
        r = top - k
        if not 0 <= r < len(txt):
            return None
        mid = (bus.axles[0] + bus.axles[1]) / 2
        n = len(txt[0])
        half = n * bus.pw() / 2
        if right:
            c = bus.colidx(x, mid + half, backwards=True)
        else:
            c = bus.colidx(x, mid - half)
        if 0 <= c < n and txt[r][c] == "#":
            return self.RED
        return None

    def front(self, bus, v, k):
        if k == 3 and -0.35 <= v < 0.35:
            return self.RED
        return None


class PTransport(Livery):
    """P-transport Broumov: golden yellow-orange, red skirt, a red sweep
    rising from the front lower corner over the front half, a second sweep
    between the axles, two red pinstripes under the windows, red bumpers,
    red roof A/C pod."""
    slug = "ptransport"
    body = (0xF7, 0xB2, 0x14)
    roof = (0xF8, 0xBA, 0x22)
    ac = (0xD6, 0x22, 0x1C)
    seam = (0xD8, 0x94, 0x08)
    RED = (0xD6, 0x22, 0x1C)
    bumper = (0xD6, 0x22, 0x1C)

    def side(self, bus, x, k, right):
        L = bus.real_len
        b0 = bus.R_BAND0
        if k == b0 - 1:
            return self.RED                         # band under the windows
        if x < 0.22 * L and k == b0 - 2:
            return self.RED                         # ... widening at the front
        if x < 1.1 and k <= b0 - 2:
            return self.RED                         # front lower corner
        xs, xe = 0.12 * L, 0.74 * L
        if xs <= x < xe:                            # the lower sweep
            t = (x - xs) / (xe - xs)
            if k < 3.4 * t ** 1.3:
                return self.RED
        if x >= L - 0.40 and k <= 1:
            return self.RED                         # rear bumper corner
        return None

    def front(self, bus, v, k):
        if k <= 2:
            return self.RED
        return None

    def rear(self, bus, v, k):
        if k <= 1:
            return self.RED
        if k == bus.R_BAND0 - 1:
            return self.RED                         # the band continues across the rear
        return None


class DvurKralove(Livery):
    """MHD Dvůr Králové nad Labem (KAD): white with a green waist band and
    skirt and the town photo wrap between them, reduced to its colour fields
    front to rear: lions, the arcaded square (sky, red roofs, facades), the
    blown-glass baubles. Same palette and zones as khk_small.DvurKralove on
    the Dekstra LF 38."""
    slug = "dvurkralove"
    GREEN = (0x46, 0xAA, 0x3A)
    P = {"sky": (0x86, 0xAE, 0xD8), "facade": (0xD6, 0xB8, 0x86), "facade2": (0xE8, 0xD8, 0xB4),
         "roofs": (0xA4, 0x4C, 0x34), "bauble": (0x7A, 0x4E, 0x30), "bauble_hi": (0xC8, 0x9A, 0x48),
         "lion": (0xB8, 0x82, 0x44), "lion_dk": (0x6E, 0x4A, 0x28)}
    bumper = (0x46, 0xAA, 0x3A)

    def side(self, bus, x, k, right):
        b0 = bus.R_BAND0
        if k == b0 - 1 or k == bus.SKIRT:
            return self.GREEN
        u = x / bus.real_len
        if u < 0.30 or not 1 <= k < b0 - 1:
            return None
        r = (b0 - 2) - k                      # 0 = first photo row under the band
        n = b0 - 2
        d = (bus.colidx(x, 0.0) + k) % 2 == 0
        P = self.P
        if u < 0.50:
            return P["lion_dk"] if (r == 1 and d) or (r >= n - 1 and not d) else P["lion"]
        if u < 0.75:
            if r == 0:
                return P["sky"]
            if r == 1:
                return P["roofs"]
            return P["facade"] if d else P["facade2"]
        return P["bauble_hi"] if d and r % 2 else P["bauble"]

    def front(self, bus, v, k):
        if k == bus.SKIRT or (k == 4 and abs(v) > 0.95):
            return self.GREEN
        return None

    def rear(self, bus, v, k):
        if k == bus.SKIRT or k == bus.R_BAND0 - 1:
            return self.GREEN
        if 1 <= k < bus.R_BAND0 - 1 and k >= 3:
            return self.P["facade"] if int(v * 4) % 2 else self.P["sky"]
        return None


class BusLineGreen(Livery):
    """BusLine (legacy): all-over medium green, white BusLine swoosh."""
    slug = "buslinezelena"
    body = (0x3C, 0xA6, 0x3E)
    roof = (0x44, 0xAE, 0x46)
    ac = (0x44, 0xAE, 0x46)
    seam = (0x2E, 0x88, 0x30)
    WHITE = (0xF2, 0xF2, 0xF0)

    def side(self, bus, x, k, right):
        # white swoosh: a 1-row stripe rising gently towards the rear over
        # the rear half, under the windows
        L = bus.real_len
        if x >= 0.50 * L:
            t = (x - 0.50 * L) / (0.45 * L)
            if t <= 1.0 and k == int(round(bus.R_BAND0 - 3 + 2 * t)):
                return self.WHITE
        return None


class BusLineLime(BusLineGreen):
    """BusLine / ex-OverLine (legacy): all-over yellow-green."""
    slug = "buslinezlutozelena"
    body = (0xC2, 0xD8, 0x2C)
    roof = (0xCA, 0xDE, 0x38)
    ac = (0xCA, 0xDE, 0x38)
    seam = (0xA0, 0xB4, 0x20)
    WHITE = (0x5E, 0x8E, 0x2A)     # dark green BusLine swoosh on lime


class BilaPK(Livery):
    """Pardubický kraj white (BusLine Pardubicko, ARRIVA autobusy, ZDAR, UMBRELLA,
    CAR-TOUR): plain white, no KHK sticker (the kraj's only mark is its small logo,
    front lower left and rear lower right: one blue pixel each); on the SOR CN the
    step under the raised rear windows is painted black ('černé zarovnání hrbu')"""
    slug = "bilapk"
    sticker = False
    PK_BLUE = (0x00, 0x6B, 0xB6)

    def side(self, bus, x, k, right):
        if getattr(bus, "ROOF_STEP", None) and bus.REAR_FILM:
            band = bus.band_at(x)
            if band and bus.BAND[0][2] <= k < band[0]:
                return BLACK
        return None

    def front(self, bus, v, k):
        return self.PK_BLUE if k == 3 and 0.62 <= v < 0.80 else None

    def rear(self, bus, v, k):
        return self.PK_BLUE if k == 2 and -0.90 <= v < -0.72 else None


class BiloSediva(BilaPK):
    """8H9 0929 and 8H9 0906 of Transdev Čechy, on hire to BusLine Pardubicko: white with a grey strip along the
    skirt (register vuz/144794, photo 449286 of 15 July 2026)"""
    slug = "bilosediva"

    def side(self, bus, x, k, right):
        return (0x9C, 0xA2, 0xA6) if k <= bus.SKIRT + 1 and x > 1.4 else super().side(bus, x, k, right)


class ArrivaTyrkys(Livery):
    """ARRIVA Východní Čechy turquoise-cream (the pre-2022 scheme, SOR CN 10,5 of
    2015-17 at Chrudim): turquoise body, cant and roof, a cream front mask that
    wraps round the front corner to behind the front door, a thin yellow stripe
    along the side at bumper height, no KHK sticker"""
    slug = "arrivatyrkysova"
    sticker = False
    cant = True                    # a turquoise strip over the windows
    body = (0x2E, 0x9A, 0xA0)
    roof = (0x48, 0xAC, 0xB2)
    ac = (0x48, 0xAC, 0xB2)
    seam = (0x26, 0x86, 0x8C)
    CREAM = (0xE9, 0xE2, 0xCE)
    YELLOW = (0xF2, 0xC2, 0x00)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        if band and k >= band[1]:
            return None                                  # cant: body turquoise
        if k == 1:
            return self.YELLOW
        if x < bus.DOORS[0][1] + 0.35 and k >= 2:
            return self.CREAM                            # the cream front corner
        return None

    def front(self, bus, v, k):
        return self.CREAM if k >= 2 else None

    def rear(self, bus, v, k):
        return None


class ZdarBiloModra(Livery):
    """ZDAR white-blue-red (the five 2015 SOR CN 12,3 at Polička): white, a red
    stripe under the windows, the blue rear face and a blue sweep up the rear
    corner, a red band under the rear window, white bumper, no KHK sticker"""
    slug = "zdarbilomodra"
    sticker = False
    BLUE = (0x00, 0x38, 0x8A)
    RED = (0xC8, 0x26, 0x2D)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        b0 = band[0] if band else bus.R_BAND0
        L = bus.real_len
        if x >= L - 0.55 - 0.10 * k and k >= 1:
            return self.BLUE                             # the sweep up the rear corner
        if k == b0 - 1:
            return self.RED
        return None

    def rear(self, bus, v, k):
        g0 = bus.REAR_GLASS[0]
        if k == g0 - 1:
            return self.RED
        if bus.SKIRT + 1 <= k < g0 - 1:                 # over the white bumper
            return self.BLUE
        return None


class Bors(Livery):
    """BORS Břeclav yellow-blue on an ex-BORS SOR CN 12 outside MSK (no kraj ring):
    royal blue skirt, amber belt, blue strip over the windows, yellow front mask
    over a blue bumper"""
    slug = "bors"
    sticker = False
    cant = True                    # the blue strip over the windows
    body = (0xE6, 0x99, 0x28)
    roof = (0xEE, 0xEE, 0xEA)
    ac = (0xEC, 0xEC, 0xE8)
    seam = (0xC8, 0x82, 0x20)
    bumper = (0x35, 0x51, 0x88)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        b0 = band[0] if band else bus.R_BAND0
        if k <= 1:
            return self.bumper
        if k == getattr(bus, "RUB", None):
            return None
        if k < b0:
            return self.body
        if band and k >= band[1]:
            return self.bumper
        return None

    def front(self, bus, v, k):
        return self.bumper if k <= 1 else None

    def rear(self, bus, v, k):
        return self.bumper if k <= 2 else None


LIVERIES = {c.slug: c for c in (Livery, Transdev, CDS, PTransport, DvurKralove, BusLineGreen, BusLineLime,
                                BilaPK, BiloSediva, ArrivaTyrkys, ZdarBiloModra, Bors)}


# ====================================================================== body
class RegioBus(Coach):
    """Common two-axle regional bus. Subclasses set the specs:

    real_len, axles, DOORS = ((x0, x1, kind), ...) on the right side,
    kind 'le' (glazed to the floor, low entry) or 'hf' (high floor, glazing
    from the window line, painted lower panel); BAND = ((x0, x1, k0, k1), ...)
    glazing rows k0..k1-1 per stretch; R_TOP side-wall top row; ROOF_STEP
    (x, rows) a raised rear roof from x backwards; RUB a black rub-strip row
    (or None); AC (x0, x1) the roof A/C pod."""
    TAIL_W = 0.22                  # width of the tail-lamp column (m); too narrow for some lengths: it falls between two pixels
    Z0 = 0.30
    wheel_r = 0.50
    arch_rows = 4
    R_BAND0 = 6                    # lowest glazing row (paint above it is the band)
    R_TOP = 12
    ROOF_STEP = None
    ROUND = 0.0                    # inset of the rounded corners / roof edges (m), 0 = boxy
    DOOR_RAISE = 0                 # rows the door glazing rises above the window band
    RUB = None
    AC = (2.4, 5.6)
    AC_H = 0.20
    FIG_DX = 0.55                  # Transdev figure: metres behind the front axle
    REAR_GLASS = (7, 10)           # rear window rows (k0, k1 inclusive)
    ENGINE_GRILLE = True
    KHK_STICKER = True             # the kraj sticker panel on the rear window (IREDO buses)
    SKIRT = 0                      # body rows left off the bottom: the body stands on its wheels
    ROUND_WHEEL = False            # round tyres in a rounded arch (else the square black arch)
    UNDER_INSET = 0.35             # inset of the dark underbody box, None = no box
    LOW_REAR = False               # the SOR rear of the low shape
    ROOF_GREY = None               # a white livery roof drawn in this grey
    POD_W2 = 0.95                  # half width of the roof A/C pod / CNG fairing (m)
    LOW_RUB = False                # the low shape keeps the body's rub strip (RUB / RUB_ROW)

    def __init__(self, livery):
        self.lv = LIVERIES[livery]()
        super().__init__(livery)
        common = SHAPES[SHAPE[0]]
        if common is None or self.low.__func__ is RegioBus.low:
            return
        # the common keys first, so a body's low() can read them (LOW_RUB, SOR_REAR)
        for key, val in common.items():
            setattr(self, key, val)
        low = self.low()
        if low is None:
            for key in common:                      # the body keeps its one shape
                delattr(self, key)
            return
        for key, val in low.items():
            setattr(self, key, val)
        r = self.lv.roof
        if self.ROOF_GREY and min(r) >= 0xE0 and max(r) - min(r) < 12:
            self.lv.roof = self.ROOF_GREY

    def low(self):
        """this body's attributes in the low shape (merged over SHAPES),
        None = the body keeps its one shape"""
        return None

    # ---------------------------------------------------------- helpers
    def paint(self, c):
        return Sh(c)

    def body_col(self, x, k, right):
        d = self.lv.side(self, x, k, right)
        if d is not None:
            return Sh(d)
        return Sh(self.lv.body)

    def top_row(self, x):
        """the side-wall top row at real x (raised rear roof)."""
        if self.KNEE:
            return self.R_TOP + int(math.floor(self.rise(x) + 0.5))
        if self.ROOF_STEP and x >= self.ROOF_STEP[0]:
            return self.R_TOP + self.ROOF_STEP[1]
        return self.R_TOP

    REAR_FILM = True               # white buses: black film under the raised rear windows (2020+)
    KNEE = None                    # (foot x, crest x, rise, fall, rear x) of the SOR hump, in rows

    def rise(self, x):
        """height of the roof over R_TOP at real x, in rows (not rounded)"""
        x0, x1, up, down, x2 = self.KNEE
        if x <= x0:
            return 0.0
        if x <= x1:
            return up * (x - x0) / (x1 - x0)
        return up - down * min(1.0, (x - x1) / (x2 - x1))

    def band_at(self, x):
        for x0, x1, k0, k1 in self.BAND:
            if x0 <= x < x1:
                if self.SKIRT and getattr(self.lv, "cant", False):
                    k1 = min(k1, self.top_row(x) - 1)   # the livery's strip over the windows stays
                return k0, k1
        return None

    GLASS_HI_ROWS = 1              # lighter (special 16) rows under the top frame
    HOPPER = False                 # top-hinged hopper windows: frame line in every other pane
    HATCHES = ()                   # roof hatch centres (real x)

    def glass(self, k, k1):
        if k == k1 - 1:
            return BLACK
        if k1 - 1 - self.GLASS_HI_ROWS <= k < k1 - 1:
            return GLASS_HI
        return GLASS

    def pane(self, x, right):
        """index of the window pane at x (counted from the front)."""
        return sum(1 for p in self.pillars(right) if p <= x)

    # -------------------------------------------------------------- sides
    def side(self, u, z, right):
        x = self.X(u)
        k = self.row(z)
        L = self.real_len
        w = self.wheel(u, z)
        if w is not None:
            return w
        if right:
            d = self.door(x, k)
            if d is not None:
                return d
        if k >= self.top_row(x):
            return Sh(self.lv.roof)
        if self.KNEE and k >= self.top_row(L - 0.1) - 1 and x > L - self.ROUND * 0.8:
            return Sh(self.lv.roof)     # the rounded rear corner's upper step: roof, like its ledge
        band = self.band_at(x)
        if band and band[0] <= k < band[1]:
            b0, b1 = band
            if x < 0.14:
                return SCREEN                               # windscreen wrap
            if not right and x < 1.30:
                return SCREEN_HI if k == b1 - 1 else SCREEN  # driver's window
            if x >= L - 0.22:
                return self.body_col(x, k, right)           # rear corner post
            for p in self.pillars(right):
                if self.vline(x, p):
                    return PILLAR
            if self.HOPPER and k == b1 - 3 and self.pane(x, right) % 2 == 1:
                return BLACK
            return self.glass(k, b1)
        if x < 0.14 and k >= 4:
            return SCREEN
        if not right and x < 1.30 and band and k == band[0] - 1 and self.DRIVER_DIP:
            return SCREEN
        # decals first, then the body's own fittings on top
        d = self.lv.side(self, x, k, right)
        if d is not None:
            return Sh(d)
        if self.RUB is not None and k == self.RUB:
            return Sh(BLACK)
        if self.ENGINE_GRILLE and right and L - 1.20 <= x < L - 0.30 and 1 <= k <= 3:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        if k == 1:
            for mx in self.markers():
                if self.vline(x, mx):
                    return MARKER
        if 1 <= k <= 3:
            for p in self.seams(right):
                if self.vline(x, p):
                    return Sh(self.lv.seam)
        return Sh(self.lv.body)

    DRIVER_DIP = False

    def markers(self):
        return (1.9, self.axles[0] + 1.6, self.axles[1] - 1.5, self.real_len - 0.45)

    def seams(self, right):
        return ()

    def door(self, x, k):
        for d0, d1, kind in self.DOORS:
            if not d0 <= x < d1:
                continue
            band = self.band_at(x) or (self.R_BAND0, self.R_TOP - 1)
            top = band[1] + self.DOOR_RAISE
            if k >= top:
                return None
            if k == top - 1 and self.DOOR_RAISE:
                return BLACK                               # door header
            if self.vline(x, d0) or (d1 - self.pw() <= x < d1):
                return BLACK
            if kind == "le":
                if k >= 1:
                    return self.glass(k, top) if k >= band[0] else GLASS
                return self.body_col(x, k, True)
            # high floor: glazing from the window line, painted panel below
            if k >= band[0] - 1:
                return self.glass(k, top)
            if k == 1:
                return SCREEN
            return self.body_col(x, k, True)
        return None

    # -------------------------------------------------------------- ends
    def front(self, v, z):
        k = self.row(z)
        av = abs(v)
        d = self.lv.front(self, v, k)
        return self.front_face(v, av, k, d)

    def front_face(self, v, av, k, d):
        raise NotImplementedError

    def rear(self, v, z):
        av = abs(v)
        k = self.row(z)
        g0, g1 = self.REAR_GLASS
        sticker = self.KHK_STICKER and getattr(self.lv, "sticker", True)
        if g0 <= k <= g1 and av < self.W2 - 0.22 and not sticker:
            return GLASS_HI if k == g1 else GLASS
        if g0 <= k <= g1 and av < self.W2 - 0.22:
            # the KHK sticker: a light panel over the upper rear window with
            # the red/blue chevron at the bus's left (viewer's right) and the
            # rear LED number on the other side
            if k >= g1 - 1:
                if k == g1 and 0.55 <= v < 0.95:
                    return KHK_RED
                if k == g1 - 1 and 0.55 <= v < 0.95:
                    return KHK_BLUE
                if -1.05 <= v < -0.65:
                    return getattr(self.lv, "disp", LED) if k == g1 else BLACK
                return KHK_PANEL
            return GLASS
        if k >= self.top_row(self.real_len - 0.1):
            return Sh(self.lv.roof)
        d = self.lv.rear(self, v, k)
        if d is not None:
            return Sh(d)
        if 1 <= k <= 3 and av > self.W2 - self.TAIL_W:
            return TAIL
        if k == 1 and av < 0.28:
            return PLATE
        if k == 0:
            if self.lv.bumper:
                return Sh(self.lv.bumper)
            return Sh(self.lv.seam) if av < 1.0 else Sh(self.lv.body)
        return Sh(self.lv.body)

    def wheel(self, u, z):
        if not self.ROUND_WHEEL:
            return super().wheel(u, z)
        if z >= self.zr(self.arch_rows):
            return None
        R = self.wheel_r
        for a in self.axles:
            du = u - self.U(a)
            if abs(du) < R + 0.30:
                r = math.hypot(du, z - R)
                if r < self.hub_r:
                    return self.hub(z)
                if r < R:
                    return C.TIRE
                if r < R + 0.20:
                    return C.ARCH
        return None

    TIRE_EDGE = (0x30, 0x30, 0x32)  # round wheels: the tyre box's corners, so the wheel shows whole

    def mat_tire(self, face, u, v, z):
        if not self.ROUND_WHEEL or face not in ("+v", "-v"):
            return super().mat_tire(face, u, v, z)
        w = self.wheel(u, z)
        return self.TIRE_EDGE if w in (None, C.ARCH) else w

    def roof(self, u, v):
        x = self.X(u)
        for h in self.HATCHES:
            if abs(x - h) < 0.32 and abs(v) < 0.34:
                return (0x5C, 0x5E, 0x62)
        return self.lv.roof

    STEP_FACE = 0.80               # the raised roof's front face, darker than the roof

    def mat_step(self, face, u, v, z):
        """the raised rear roof: its sides continue the side walls, its front
        face is a shaded roof-colour wall with a dark gutter at its foot."""
        if face == "+u":
            if self.row(z) == self.R_TOP:
                return Sh(PILLAR)
            return Sh(tuple(c * self.STEP_FACE for c in self.lv.roof))
        if face == "-u":
            return self.rear(v, z)
        return self.mat_body(face, u, v, z)

    def ac(self, face, u, v, z):
        if face == "+z":
            return self.lv.ac
        return self.lv.ac_side()

    KNEE_SHADE = 0.90              # the slant of the roof, turned away from the light

    def mat_knee(self, face, u, v, z):
        """the slant and the raised rear roof: the walls go on, the roof of the slant is a
        shade darker, its upper edge (the crest) a light line"""
        if face == "+z" or face == "+u":
            x = self.X(u)
            x0, x1 = self.KNEE[:2]
            r = self.roof(u, v)
            if r != self.lv.roof:
                return r
            if x0 <= x < x1:
                return tuple(int(c * self.KNEE_SHADE) for c in self.lv.roof)
            return self.lv.roof
        return self.mat_body(face, u, v, z)

    def knee_boxes(self, ztop):
        """the raised roof as thin slices that follow rise(): the walls full width, the roof
        slab over them inset like the front roof's"""
        U, rl = self.U, self.real_len
        ri = self.ROUND or 0.03
        x0, end = self.KNEE[0], rl - (self.ROUND * 0.8 if self.ROUND else 0)
        n = int(math.ceil((end - x0) / 0.12))
        out = []
        for i in range(n):
            a, b = x0 + (end - x0) * i / n, x0 + (end - x0) * (i + 1) / n
            wall = self.zr(self.top_row((a + b) / 2))              # whole rows, as the paint
            # smooth up the slant, whole rows behind the crest (hatches stay whole)
            top = ztop + self.rise((a + b) / 2) * PXZ if (a + b) / 2 < self.KNEE[1] else wall
            if wall > ztop + 1e-6:
                out.append(Box(U(b), U(a), -self.W2, self.W2, ztop, wall, self.mat_knee))
            out.append(Box(U(b), U(a), -self.W2 + ri, self.W2 - ri, ztop, max(top, wall) + 0.08, self.mat_knee))
        return out

    # -------------------------------------------------------------- geometry
    def model(self):
        L = self.L
        U = self.U
        rl = self.real_len
        ztop = self.zr(self.R_TOP)
        B = self.mat_body
        roof_z = ztop + 0.08
        zb = self.zr(self.SKIRT)
        r = self.ROUND
        if r:
            # rounded body: the end caps and the roof slab are inset, so the
            # corners and the roof edges read as curved
            c = r * 0.8
            zrear = self.zr(self.top_row(rl - 0.1)) if self.KNEE else ztop   # the hump's rear cap
            boxes = [
                Box(U(rl - c), U(c), -self.W2, self.W2, zb, ztop, B),
                Box(U(c), U(0.0), -self.W2 + r, self.W2 - r, zb, ztop - PXZ, B),
                Box(U(c), U(0.0), -self.W2 + 2 * r, self.W2 - 2 * r, ztop - PXZ, ztop, B),
                Box(U(rl), U(rl - c), -self.W2 + r, self.W2 - r, zb, zrear - PXZ, B),
                Box(U(rl), U(rl - c), -self.W2 + 2 * r, self.W2 - 2 * r, zrear - PXZ, zrear, B),
                Box(U(rl - c - 0.10), U(c + 0.10), -self.W2 + r, self.W2 - r, ztop, roof_z, B),
            ]
        else:
            boxes = [
                Box(U(rl - 0.08), U(0.08), -self.W2, self.W2, zb, ztop, B),
                Box(U(0.08), U(0.0), -self.W2 + 0.07, self.W2 - 0.07, zb, ztop, B),
                Box(U(rl), U(rl - 0.08), -self.W2 + 0.07, self.W2 - 0.07, zb, ztop, B),
                Box(U(rl - 0.10), U(0.10), -self.W2 + 0.03, self.W2 - 0.03, ztop, roof_z, B),
            ]
        if self.UNDER_INSET is not None:
            ui = self.UNDER_INSET
            boxes.append(Box(U(rl - 0.5), U(0.5), -self.W2 + ui, self.W2 - ui, 0.0, zb, self.const(UNDER)))
        if self.KNEE:
            boxes += self.knee_boxes(ztop)
            roof_z = max(roof_z, ztop + self.KNEE[2] * PXZ)
        elif self.ROOF_STEP:
            xs, n = self.ROOF_STEP
            zs = self.zr(self.R_TOP + n)
            ri = self.ROUND or 0.03
            boxes.append(Box(U(rl - (self.ROUND * 0.8 if self.ROUND else 0)), U(xs), -self.W2, self.W2, ztop, zs, self.mat_step))
            boxes.append(Box(U(rl - 0.10 - ri), U(xs + 0.10), -self.W2 + ri, self.W2 - ri, zs, zs + 0.08, B))
            roof_z = max(roof_z, zs)
        if self.AC:
            a0, a1 = self.AC
            boxes.append(Box(U(a1), U(a0), -self.POD_W2, self.POD_W2, ztop + 0.08,
                             ztop + 0.08 + self.AC_H, self.ac))
        for a in self.axles:
            boxes.append(Box(U(a) - 0.5, U(a) + 0.5, -self.W2 + 0.07, self.W2 - 0.07, 0.0,
                             zb + 0.01, self.mat_tire))
        lines = []
        for s in (-1, 1):
            p0 = (L - 0.10, s * (self.W2 - 0.25), ztop - 0.12)
            p1 = (L + 0.30, s * (self.W2 + 0.12), ztop - 0.20)
            p2 = (L + 0.32, s * (self.W2 + 0.16), ztop - 0.85)
            lines += [(p0, p1, MIRROR), (p1, p2, MIRROR)]
        return L, boxes, lines


# ---------------------------------------------------------------------- Crossway
class CrosswayFace:
    """Iveco Crossway (2013+) front: deep windscreen with the destination
    display on top, body-coloured mask, grey IVECO bar, low headlights."""
    WS = SCREEN                    # windscreen glass (the low shape takes the lighter SOR glass)
    WS_HI = SCREEN_HI

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            if av < self.W2 - 0.30:
                return getattr(self.lv, "disp", LED) if av < 0.9 else BLACK
            return BLACK
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return self.WS_HI if k == top - 2 else self.WS
        if k == 4:
            return BLACK if av > self.W2 - 0.07 else Sh(d or self.lv.body)
        if d is not None:
            return Sh(d)
        if k == 3:
            return Sh(GREY_LINE) if av < 1.05 else Sh(self.lv.body)
        if k == 2:
            if av > self.W2 - 0.48:
                return HEAD
            return Sh(self.lv.body)
        if k == 1:
            return PLATE if av < 0.28 else Sh(self.lv.bumper or self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class CrosswayLELine(CrosswayFace, RegioBus):
    """Iveco Crossway LE LINE 12M (2013+ front): low-entry interurban, doors
    2-2-0 (double front door ahead of the front axle, double middle door
    between the axles), black glazing band 1.73-2.92 m, A/C over the front
    half of the roof."""
    real_len = 12.0
    axles = (2.65, 8.73)
    DOORS = ((0.32, 1.32, "le"), (5.10, 6.30, "le"))
    BAND = ((0.0, 12.0, 6, 11),)
    AC = (2.4, 5.9)
    FIG_DX = 0.55
    LAMP_W = 0.30                  # width of the tail-lamp column (m); at 0.22 the 10,8M / 12,8M lost it between two pixels
    LOW_TOP = 12                   # low shape: wall top row (12 = 3.16 m as measured, 11 = 2.92 m like the SOR CN)

    def low(self):
        """the low shape: the side glazing from 1.73 m up to the roof edge (a
        livery with a strip over the windows keeps one row of it) over five
        rows of lower panel, as on the photos (glazing 1.6-3.0 m, roof edge
        3.1 m) and the CZR / Lubak91 Crossways; two rows of the lighter glass
        under the top frame; the lighter SOR windscreen glass; the rear window
        high under the roof; the A/C pod at most 0.24 m"""
        top = self.LOW_TOP
        return dict(R_TOP=top, BAND=tuple((x0, x1, k0, top) for x0, x1, k0, k1 in self.BAND),
                    REAR_GLASS=(top - 4, top - 2), GLASS_HI_ROWS=2, AC_H=min(self.AC_H, 0.24),
                    WS=SCREEN_L, WS_HI=SCREEN_LHI)

    def rear(self, v, z):
        """in the low shape (LOW_REAR) the Crossway rear: the rear window under
        the roof with the high brake lamps at its top corners, the plain engine
        lid with its top seam, the tall tail-lamp clusters down the corners and
        the plate in the bumper (photo of 6Z9 6480, the CZR / Lubak91 rears)"""
        if not self.LOW_REAR:
            return super().rear(v, z)
        av = abs(v)
        k = self.row(z)
        top = self.top_row(self.real_len - 0.1)
        if k >= top:
            return Sh(self.lv.roof)
        g0, g1 = self.REAR_GLASS
        edge = av > self.W2 - self.LAMP_W
        if k > g1:
            return TAIL if edge else Sh(self.lv.body)       # high brake lamps over the window
        if g0 <= k and not edge:
            return super().rear(v, z)                       # the rear window (and the KHK sticker)
        if self.SKIRT < k < g0 - 1 and edge:
            return TAIL
        if k <= self.SKIRT and av < 0.28:
            return PLATE
        d = self.lv.rear(self, v, k)
        if d is not None:
            return Sh(d)
        if k <= self.SKIRT:
            return Sh(self.lv.bumper or self.lv.body)
        if k == g0 - 1:
            return Sh(self.lv.seam)                         # top edge of the engine lid
        return Sh(self.lv.body)

    def pillars(self, right):
        if right:
            return (2.62, 4.05, 6.85, 8.15, 9.65, 11.0)
        return (2.62, 4.05, 5.55, 7.05, 8.55, 10.05)

    def seams(self, right):
        return (4.1, 9.9) if right else (1.5, 3.6, 5.5, 7.3, 9.9)


class CrosswayLELine108(CrosswayLELine):
    real_len = 10.8
    axles = (2.60, 7.70)
    DOORS = ((0.32, 1.32, "le"), (4.55, 5.75, "le"))
    BAND = ((0.0, 10.8, 6, 11),)
    AC = (2.3, 5.4)

    def pillars(self, right):
        if right:
            return (2.62, 4.0, 6.30, 7.70, 9.25)
        return (2.62, 4.05, 5.55, 7.05, 8.55, 9.95)


class CrosswayLELine145(CrosswayLELine):
    """14.5M: three axles (tag axle), middle door ahead of the rear bogie."""
    real_len = 14.5
    axles = (2.75, 10.10, 11.50)
    DOORS = ((0.32, 1.32, "le"), (6.40, 7.60, "le"))
    BAND = ((0.0, 14.5, 6, 11),)
    AC = (2.5, 6.4)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 8.10, 9.60, 11.1, 12.6, 13.6)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.1, 11.6, 13.1)

    def markers(self):
        return (1.9, 4.5, 7.5, 9.0, self.real_len - 0.45)


class CrosswayLine(CrosswayLELine):
    """Iveco Crossway LINE 12M: high floor, doors 1-1-0 (narrow front door,
    middle door between the axles), the window line one row higher, 'swoosh'
    dip behind the front door."""
    DOORS = ((0.30, 1.28, "hf"), (7.02, 7.97, "hf"))
    BAND = ((0.0, 12.0, 6, 11),)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 8.05, 9.65, 11.00)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.10)


class CrosswayLine13(CrosswayLine):
    """Iveco Crossway LINE 13M: 12.96 m on two axles, wheelbase 7.065 m (the maker's data sheet; photographs of 7C6 1593), the narrow second door right before the rear wheel"""
    real_len = 13.0
    axles = (2.65, 9.72)
    DOORS = ((0.30, 1.28, "hf"), (8.05, 9.00, "hf"))
    BAND = ((0.0, 13.0, 6, 11),)
    AC = (2.5, 6.2)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 7.10, 9.10, 10.6, 12.0)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.1, 11.6)


class IrisbusFace:
    """Irisbus Crossway (2006-2013) front: windscreen with a body-coloured
    cap and the display behind it, a black band with the headlamps across
    the lower front, a chrome Irisbus bar under the windscreen."""
    WS = SCREEN
    WS_HI = SCREEN_HI

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return Sh(self.lv.body) if av > self.W2 - 0.25 else (
                getattr(self.lv, "disp", LED) if av < 0.9 else BLACK)
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return self.WS_HI if k == top - 2 else self.WS
        if k == 4:
            return Sh(CHROME) if av < 0.55 else Sh(d or self.lv.body)
        if d is not None:
            return Sh(d)
        if k == 3:
            return Sh(self.lv.body)
        if k == 2:
            if av > self.W2 - 0.50:
                return HEAD
            return Sh(GRILLE_DK)
        if k == 1:
            return PLATE if av < 0.28 else Sh(self.lv.bumper or self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class IrisbusCrosswayLE(IrisbusFace, CrosswayLELine):
    """Irisbus Crossway LE 12M (2007-2013), the same body as the Iveco
    Crossway LE LINE with the Irisbus front."""


class IrisbusCrosswayLE108(IrisbusFace, CrosswayLELine108):
    """Irisbus Crossway LE 10,8M."""


class IrisbusCrossway(IrisbusFace, CrosswayLine):
    """Irisbus Crossway 12M (high floor, 2006-2013)."""


class IrisbusCrossway128(IrisbusCrossway):
    """Irisbus Crossway 12,8M: 12.8 m, two axles, one bay longer."""
    real_len = 12.8
    axles = (2.65, 9.10)
    DOORS = ((0.30, 1.28, "hf"), (7.30, 8.25, "hf"))
    BAND = ((0.0, 12.8, 6, 11),)
    AC = (2.5, 6.0)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 7.10, 8.35, 9.85, 11.35)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.10, 11.55)


class IrisbusCrossway106(IrisbusCrossway):
    """Irisbus Crossway 10,6M."""
    real_len = 10.6
    axles = (2.55, 7.55)
    DOORS = ((0.30, 1.28, "hf"), (6.00, 6.95, "hf"))
    BAND = ((0.0, 10.6, 6, 11),)
    AC = (2.3, 5.3)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 7.05, 8.55, 9.75)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 9.85)


class CrosswayLECity12(CrosswayLELine):
    """Iveco Crossway LE CITY 12M: the LE body with three double doors
    (2-2-2, the rear one behind the rear axle)."""
    DOORS = ((0.32, 1.32, "le"), (5.10, 6.30, "le"), (9.80, 11.00, "le"))

    def pillars(self, right):
        if right:
            return (2.62, 4.05, 6.85, 8.15, 9.70)
        return (2.62, 4.05, 5.55, 7.05, 8.55, 10.05)


class CrosswayLECity108(CrosswayLELine108):
    """Iveco Crossway LE CITY 10,8M: two double doors (2-2-0)."""


# Crossway variants of the town fleets (crossway_town.py) and the PID 12,8M
class CrosswayLECity145(CrosswayLELine145):
    """Crossway LE CITY 14,5M: doors 2-2-1, the single rear door behind the
    tag axle (DPMB, DPP)."""
    DOORS = ((0.32, 1.32, "le"), (6.40, 7.60, "le"), (12.70, 13.45, "le"))


class CrosswayLECity108x3(CrosswayLECity108):
    """the Český Těšín LE CITY 10,8M demonstrator: three double doors, the
    rear one behind the rear axle"""
    DOORS = ((0.32, 1.32, "le"), (4.40, 5.60, "le"), (8.65, 9.85, "le"))


class CrosswayLECity12Hybrid(CrosswayLECity12):
    """the DPMP LE CITY 12M hybrid (69): the battery box over the middle roof"""
    AC = (2.5, 8.6)


class IrisbusCrosswayLE128(IrisbusFace, CrosswayLELine):
    """Irisbus Crossway LE 12,8M (DPP, Praha): the LE body one bay longer,
    three double doors with the rear one behind the rear axle"""
    real_len = 12.8
    axles = (2.65, 9.10)
    DOORS = ((0.32, 1.32, "le"), (5.10, 6.30, "le"), (10.50, 11.70, "le"))
    BAND = ((0.0, 12.8, 6, 11),)
    AC = (2.5, 6.0)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 6.85, 8.35, 9.85)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.10, 11.55)


class CrosswayPro13(CrosswayLine13):
    """Iveco Crossway PRO 13M: the LINE 13M body (two axles) with the PRO's
    high window line; drawn as the LINE 13M with fixed windows."""


# ---------------------------------------------------------------------- SOR CN
class SorFace:
    """SOR CN / C front: a very deep flat windscreen in a black surround,
    the display behind its top edge, body-coloured lower front with the
    twin headlamps in black pods at the corners and the SOR badge."""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            if av < self.W2 - 0.30:
                return getattr(self.lv, "disp", LED) if av < 0.9 else BLACK
            return BLACK
        if k >= 4:
            if av > self.W2 - 0.08:
                return BLACK
            return SCREEN_LHI if k >= top - 3 else SCREEN_L
        if k == 3:
            return BLACK if av > self.W2 - 0.08 else Sh(d or self.lv.body)
        if d is not None:
            return Sh(d)
        if k == 2:
            if av > self.W2 - 0.55:
                return HEAD if av > self.W2 - 0.45 else BLACK
            return Sh(CHROME) if av < 0.12 else Sh(self.lv.body)
        if k == 1:
            return PLATE if av < 0.28 else Sh(self.lv.bumper or self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class SorCN(SorFace, RegioBus):
    """SOR CN 12,3 (2020+): low-entry interurban. Doors 1-2-0 (single front
    door ahead of the front axle, double middle door just behind the half
    length). Behind the middle door the floor, the window line and the roof
    step up (the SOR 'hump'), drawn two rows high so it reads at pak128 scale
    like the VTPsim hand art; the middle door rises two rows above the window
    line into the step; rounded caps and roof edges; top-hinged hopper
    windows in every other pane; thin black rub strip at the arch tops.
    Approved variant R6 (comparison page, 2026-10-04). From the BusLine KHK
    #7036 left side and the AUDIS BUS 7H5 3048 rear photos."""
    real_len = 12.3
    axles = (2.55, 9.15)
    arch_rows = 3
    RUB = 3
    DOORS = ((0.30, 1.25, "le"), (5.95, 7.15, "le"))
    BAND = ((0.0, 7.15, 5, 11), (7.15, 12.3, 7, 13))
    ROOF_STEP = (6.6, 2)
    REAR_GLASS = (8, 12)
    ROUND = 0.32
    DOOR_RAISE = 2
    GLASS_HI_ROWS = 4
    HOPPER = True
    HATCHES = (6.0, 10.6)
    AC = (2.2, 5.6)
    FIG_DX = 0.50

    def low(self):
        """the low shape: wall top 2.92 m, the hump one row (the window line
        still steps up two rows behind the middle door) and the window band
        up to the roof edge, no rub strip, the fairing 1 px"""
        top = 11
        hump = 1 if self.ROOF_STEP else 0

        def wall(x0):
            return top + (hump if self.ROOF_STEP and x0 >= self.ROOF_STEP[0] else 0)
        knee = HUMPS[HUMP[0]] if hump else None
        if knee:
            return self.low_knee(top, **knee)
        kt = top + hump                                     # first roof row at the rear
        glass = (kt - 5, kt - 2) if self.SOR_REAR == "photo" else (self.REAR_GLASS[0], kt - 1)
        return dict(R_TOP=top, ROOF_STEP=(self.ROOF_STEP[0], 1) if self.ROOF_STEP else None,
                    BAND=tuple((x0, x1, k0, wall(x0)) for x0, x1, k0, k1 in self.BAND),
                    REAR_GLASS=glass, DOOR_RAISE=min(self.DOOR_RAISE, 1),
                    RUB=self.RUB if self.LOW_RUB else None, AC_H=min(self.AC_H, 0.24))

    def low_knee(self, top, rise, fall, edge=False, front=0):
        """the low shape with the hump as a slant over the bay of the middle door (HUMPS)"""
        top += front
        d0, d1 = self.BAND[0][1] - 1.20, self.BAND[0][1]        # the slant ends at the door's rear edge
        rl, k0 = self.real_len, self.BAND[0][2]
        knee = (d0, d1, rise, fall, rl - 0.4)
        self.KNEE = knee
        self.R_TOP = top
        cuts = [0.0] + [i / 100 for i in range(1, int(rl * 100))
                        if self.top_row(i / 100) != self.top_row((i - 1) / 100)] + [rl]
        band = []
        for a, b in zip(cuts, cuts[1:]):
            x = (a + b) / 2
            up = min(2, int(math.floor(2 * (x - d0) / (d1 - d0) + 0.5))) if x > d0 else 0
            band.append((a, b, k0 + up, self.top_row(x) - (1 if edge else 0)))
        kt = self.top_row(rl - 0.1)
        return dict(R_TOP=top, KNEE=knee, ROOF_STEP=(self.ROOF_STEP[0], 1), BAND=tuple(band),
                    REAR_GLASS=(kt - 5, kt - 2) if self.SOR_REAR == "photo" else (self.REAR_GLASS[0], kt - 1),
                    HATCHES=tuple(h for h in self.HATCHES if not d0 - 0.35 < h < d1 + 0.35),
                    DOOR_RAISE=0, RUB=self.RUB if self.LOW_RUB else None, AC_H=min(self.AC_H, 0.24))

    SOR_REAR = "photo"             # the rear of the low shape: "photo" or "block" (see rear())
    SOR_BUMPER = "body"            # photo rear: "body" (the white moulding) or "dark"

    def rear(self, v, z):
        """in the low shape (LOW_REAR) SOR_REAR "photo" (rear_photo) or "block":
        a black bumper with the plate, tall red lamp clusters at the corners,
        the engine grille between them and the rear window over the engine lid"""
        if not self.LOW_REAR:
            return super().rear(v, z)
        if self.SOR_REAR == "photo":
            return self.rear_photo(v, z)
        av = abs(v)
        k = self.row(z)
        if k >= self.top_row(self.real_len - 0.1):
            return Sh(self.lv.roof)
        g0, g1 = self.REAR_GLASS
        if g0 <= k <= g1 and av < self.W2 - 0.22:
            return super().rear(v, z)                       # the rear window (and the KHK sticker)
        if 2 <= k <= 4 and av > self.W2 - 0.30:
            return TAIL
        if k <= 1:
            if av < 0.28:
                return PLATE
            return Sh(self.lv.bumper) if self.lv.bumper else BLACK
        d = self.lv.rear(self, v, k)
        if d is not None:
            return Sh(d)
        if k == 3 and av < self.W2 - 0.45:
            return Sh(GRILLE_DK)
        return Sh(self.lv.body)

    def rear_photo(self, v, z):
        """the SOR CN / CNG rear as photographed (CN 8,5 at Transexpo 2009,
        BusLine CNG 12 and CNG 10,5): the rear window just under the roof cap
        (small red marker lamps at the cap's corners), the engine lid with a
        louvre line, tall red lamp clusters at both corners, the plate low in
        the middle and the bumper moulding at the bottom"""
        av = abs(v)
        k = self.row(z)
        kt = self.top_row(self.real_len - 0.1)
        if k >= kt:
            return Sh(self.lv.roof)
        edge = av > self.W2 - 0.22
        if k == kt - 1 and edge:
            return TAIL                                     # marker lamps at the roof cap's corners
        g0, g1 = self.REAR_GLASS
        if g0 <= k <= g1 and not edge:
            return RegioBus.rear(self, v, z)                # the rear window (and the KHK sticker)
        # lamps and plate over the paint, the livery's decals over the bare body
        if self.SKIRT + 1 <= k <= g0 - 2 and av > self.W2 - 0.30:
            return TAIL                                     # the lamp clusters
        if k == self.SKIRT + 1 and av < 0.28:
            return PLATE
        d = self.lv.rear(self, v, k)
        if d is not None:
            return Sh(d)
        if k == self.SKIRT:
            if self.lv.bumper:
                return Sh(self.lv.bumper)
            return Sh(GRILLE_DK) if self.SOR_BUMPER == "dark" else Sh(self.lv.seam)
        if k == g0 - 2 and av < self.W2 - 0.40:
            return Sh(GRILLE_DK)                            # the engine lid louvres
        return Sh(self.lv.body)

    def pillars(self, right):
        if right:
            return (2.40, 3.55, 4.85, 7.15, 8.55, 9.95, 11.30)
        return (2.40, 3.70, 5.05, 6.45, 7.85, 9.30, 10.75)


class SorCN12(SorCN):
    """SOR CN 12 of the older generation on the CN 12,3 body: the white ones have no black film
    under the raised rear windows (photos on Wikimedia Commons: Liberec, autobusové nádraží,
    autobus (01); Radostice, 2026)"""
    REAR_FILM = False


class SorCN105(SorCN):
    real_len = 10.6
    axles = (2.55, 7.85)
    DOORS = ((0.30, 1.25, "le"), (5.05, 6.25, "le"))
    BAND = ((0.0, 6.25, 5, 11), (6.25, 10.6, 7, 13))
    ROOF_STEP = (5.7, 2)
    HATCHES = (5.0, 9.1)
    AC = (2.0, 4.9)

    def pillars(self, right):
        if right:
            return (2.40, 3.70, 6.25, 7.65, 9.10)
        return (2.40, 3.75, 5.10, 6.50, 7.90, 9.30)


class SorCN95(SorCN):
    real_len = 9.5
    axles = (2.50, 6.95)
    DOORS = ((0.30, 1.25, "le"), (4.35, 5.55, "le"))
    BAND = ((0.0, 5.55, 5, 11), (5.55, 9.5, 7, 13))
    ROOF_STEP = (5.0, 2)
    HATCHES = (4.4, 8.1)
    AC = (2.0, 4.5)
    FIG_DX = 0.40

    def pillars(self, right):
        if right:
            return (2.40, 3.40, 5.55, 6.95, 8.30)
        return (2.40, 3.75, 5.10, 6.50, 7.95)


class SorCN85(SorCN):
    real_len = 8.5
    axles = (2.30, 6.20)
    DOORS = ((0.30, 1.25, "le"), (3.85, 5.05, "le"))
    BAND = ((0.0, 5.05, 5, 11), (5.05, 8.5, 7, 13))
    ROOF_STEP = (4.5, 2)
    HATCHES = (3.9, 7.3)
    AC = (1.8, 4.1)
    FIG_DX = 0.35

    def pillars(self, right):
        if right:
            return (2.30, 3.30, 5.05, 6.40, 7.60)
        return (2.30, 3.65, 5.00, 6.35, 7.60)


class SorCNG(SorCN):
    """SOR CNG 12,3: the CN 12,3 with the CNG tank fairing over the front
    (low) roof instead of the A/C pod."""
    AC = (0.9, 6.3)
    AC_H = 0.34
    HATCHES = (10.6,)


class SorC105(SorCN):
    """SOR C 10,5 (high floor, 2005-2015): the SOR face on a single-level
    body, flat roof, doors 1-1-0 (narrow front door, single middle door
    between the axles), the window line high all along, hopper windows."""
    real_len = 10.5
    axles = (2.50, 7.65)
    RUB = 3
    R_TOP = 13
    DOORS = ((0.30, 1.20, "hf"), (4.70, 5.55, "hf"))
    BAND = ((0.0, 10.5, 7, 12),)
    ROOF_STEP = None
    REAR_GLASS = (8, 11)
    DOOR_RAISE = 0
    HATCHES = (3.6, 7.8)
    AC = None

    def low(self):
        """the low shape: wall top 3.16 m, the window band one row lower and up
        to the roof edge, no rub strip"""
        glass = (7, 10) if self.SOR_REAR == "photo" else (self.REAR_GLASS[0] - 1, self.REAR_GLASS[1] - 1)
        return dict(R_TOP=12, BAND=tuple((x0, x1, k0 - 1, 12) for x0, x1, k0, k1 in self.BAND),
                    REAR_GLASS=glass, RUB=self.RUB if self.LOW_RUB else None,
                    AC_H=min(self.AC_H, 0.24))

    def pillars(self, right):
        if right:
            return (2.40, 3.55, 5.60, 7.00, 8.40, 9.60)
        return (2.40, 3.75, 5.10, 6.45, 7.80, 9.20)


class SorC95(SorC105):
    real_len = 9.5
    axles = (2.45, 6.90)
    DOORS = ((0.30, 1.20, "hf"), (4.20, 5.05, "hf"))
    BAND = ((0.0, 9.5, 7, 12),)
    HATCHES = (3.4, 7.0)

    def pillars(self, right):
        if right:
            return (2.40, 3.40, 5.10, 6.45, 7.95)
        return (2.40, 3.75, 5.10, 6.45, 7.90)


class SorLC12(SorC105):
    """SOR LC 12 / LC 10,5 (long-distance, high floor): the C body with
    fixed windows (no hoppers), luggage lockers between the axles, doors
    1-1-0 with the middle door between the axles, roof A/C."""
    real_len = 12.0
    axles = (2.65, 8.60)
    R_TOP = 13
    DOORS = ((0.30, 1.20, "hf"), (5.70, 6.55, "hf"))
    BAND = ((0.0, 12.0, 7, 12),)
    HOPPER = False
    HATCHES = (3.8, 9.2)
    AC = (2.6, 5.4)

    def pillars(self, right):
        if right:
            return (2.40, 4.05, 6.60, 8.20, 9.80, 11.2)
        return (2.40, 4.05, 5.70, 7.35, 9.00, 10.65)

    def seams(self, right):
        return (3.4, 4.8, 7.4) if right else (3.4, 4.8, 6.2, 7.4)


class SorLC105(SorLC12):
    real_len = 10.5
    axles = (2.50, 7.65)
    DOORS = ((0.30, 1.20, "hf"), (4.70, 5.55, "hf"))
    BAND = ((0.0, 10.5, 7, 12),)
    HATCHES = (3.6, 7.8)
    AC = (2.4, 4.6)

    def pillars(self, right):
        if right:
            return (2.40, 3.55, 5.60, 7.00, 8.40, 9.60)
        return (2.40, 3.75, 5.10, 6.45, 7.80, 9.20)


# ---------------------------------------------------------------------- SOR BN
# The city SORs of the CN family (owner, 2026-10-24: every SOR on the common
# base). Same body as the CN: the single front door, a double centre door just
# ahead of the rear axle, the floor, window line and roof stepping up behind it;
# some have a rear door behind the rear axle. From the photos of the ČSAD Semily
# BNG 12 METAN (right side), Arriva 9455 (BN 10,5) and the BN 9,5 / 8,5 notes,
# and VTPsim's BN sheets (door positions).
class SorBN12(SorCN):
    """SOR BN 12 (11.79 m), doors 1-2-0 (DPP 4511-4560, ABOUT ME 1968/1969)"""
    real_len = 11.79
    axles = (2.58, 9.04)
    DOORS = ((0.40, 1.35, "le"), (6.55, 7.85, "le"))
    BAND = ((0.0, 7.85, 5, 11), (7.85, 11.79, 7, 13))
    ROOF_STEP = (7.3, 2)
    HATCHES = (5.4, 10.2)
    AC = (2.2, 5.4)

    def pillars(self, right):
        if right:
            return (2.40, 3.75, 5.15, 8.85, 10.40)
        return (2.40, 3.75, 5.15, 6.55, 7.95, 9.35, 10.75)


class SorBN12R(SorBN12):
    """SOR BN 12 with the double rear door behind the rear axle (1-2-2:
    Studénka 62-9904)"""
    DOORS = SorBN12.DOORS + ((9.80, 10.90, "le"),)

    def pillars(self, right):
        if right:
            return (2.40, 3.75, 5.15, 8.85, 11.20)
        return super().pillars(right)


class SorBNG12(SorBN12R):
    """SOR BNG 12 (CNG): the 1-2-2 BN 12 with the CNG fairing over the front
    roof (ČSAD Semily METAN, Frýdek-Místek 607-609)"""
    AC = (0.9, 7.0)
    AC_H = 0.34
    HATCHES = (10.2,)


class SorBN105(SorCN):
    """SOR BN 10,5 (10.4 m), doors 1-2-1: the double centre door just ahead of
    the rear axle, a single rear door behind it (Arriva 9455 / ABOUT ME 1958)"""
    real_len = 10.4
    axles = (2.50, 7.70)
    DOORS = ((0.30, 1.20, "le"), (5.60, 6.80, "le"), (8.55, 9.35, "le"))
    BAND = ((0.0, 6.80, 5, 11), (6.80, 10.4, 7, 13))
    ROOF_STEP = (6.3, 2)
    HATCHES = (4.9, 9.4)
    AC = (2.0, 4.9)

    def pillars(self, right):
        if right:
            return (2.40, 3.75, 5.10, 9.80)
        return (2.40, 3.75, 5.10, 6.45, 7.80, 9.15)


class SorBN95(SorCN):
    """SOR BN 9,5 (9.6 m), doors 1-2-0: the double centre door just ahead of the
    rear axle (Praha ABOUT ME / Arriva City / ČSAD SČ, DPMP 21-22, Orlová 434)"""
    real_len = 9.6
    axles = (2.45, 7.00)
    DOORS = ((0.30, 1.20, "le"), (4.90, 6.10, "le"))
    BAND = ((0.0, 6.10, 5, 11), (6.10, 9.6, 7, 13))
    ROOF_STEP = (5.6, 2)
    HATCHES = (4.4, 8.4)
    AC = (2.0, 4.5)
    FIG_DX = 0.40

    def pillars(self, right):
        if right:
            return (2.40, 3.65, 7.95, 8.85)
        return (2.40, 3.75, 5.10, 6.45, 7.85)


class SorBN95R(SorBN95):
    """SOR BN 9,5 with a single rear door behind the rear axle (1-2-1: Krnov
    81-1005 / 81-1006, ex MHD Nitra)"""
    DOORS = SorBN95.DOORS + ((7.85, 8.60, "le"),)

    def pillars(self, right):
        if right:
            return (2.40, 3.65, 9.00)
        return super().pillars(right)


class SorBN85(SorBN95):
    """SOR BN 8,5 (8.5 m), doors 1-2-0: the BN 9,5 with about 1.2 m less
    wheelbase, one window bay between the front axle and the centre door"""
    real_len = 8.5
    axles = (2.30, 5.85)
    DOORS = ((0.30, 1.20, "le"), (3.75, 4.95, "le"))
    BAND = ((0.0, 4.95, 5, 11), (4.95, 8.5, 7, 13))
    ROOF_STEP = (4.45, 2)
    HATCHES = (3.3, 7.4)
    AC = (1.8, 3.6)
    FIG_DX = 0.35

    def pillars(self, right):
        if right:
            return (2.30, 6.85, 7.75)
        return (2.30, 3.65, 5.00, 6.35, 7.60)

"""Paints of the Zlínský kraj's buses (orders of the Zlínský timetable session,
2026-12-22), listed and built by idsjmk.py: the regional ones of VZ-IDZK (TQM, Z-Group,
KRODOS BUS, RVS, the kraj's own IDZK livery) and the towns Vsetín, Valašské Meziříčí,
Uherské Hradiště and Kroměříž. The bodies are the repo's shared ones (iredo_models.py,
sor_town.py, praha_man.py, praha_small.py); this module only holds their paint.

Every paint was read off photos on seznam-autobusu.cz (by vehicle number /vuz/) or
mhdfoto.cz, named in the docstrings. Where only one side of a bus was on a photo, the other
side follows it."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np                                                      # noqa: E402
import iredo_models as M                                                # noqa: E402
import sor_town as ST                                                   # noqa: E402
import praha_man as PM                                                  # noqa: E402
import praha_small as PS                                                # noqa: E402

WHITE = (0xF2, 0xF2, 0xF0)
WLED = (0xEC, 0xEE, 0xE4)          # white LED displays
BLACK = (0x1B, 0x1B, 0x1C)


def sill(bus, x):
    band = bus.band_at(x)
    return band[0] if band else bus.R_BAND0


def lamp_or_plate(bus, v, k):
    """the headlamps and the plate, which a front decal must leave free"""
    av = abs(v)
    return (k == 2 and av > bus.W2 - 0.50) or (k == bus.SKIRT and av < 0.28)


def tick(x, step=0.47):
    """every other pixel column of a comb of short vertical strokes"""
    return int(x / step * 2) % 2 == 0


# ====================================================================== regional paints
class Paint(M.Livery):
    sticker = False
    disp = M.LED


class Tqm(Paint):
    """TQM - holding: yellow all over with the A/C, a red and a blue stripe leaning
    backwards across the lower side between the axles (their foot right behind the front
    wheel) and smaller ones on the nose under the windscreen; rear plain yellow, white
    displays. Crossway LE LINE 12M 1TX 9346 (/vuz/95950), 14,5M 1TX 9350 (/vuz/95137), 10,8M
    9T7 1465 (/vuz/55546); no photo shows the right side, it follows the left."""
    slug = "tqmzluta"
    YEL = (0xF3, 0xC8, 0x08)
    RED = (0xDE, 0x26, 0x20)
    BLUE = (0x2C, 0x38, 0xA8)
    body = YEL
    roof = (0xF6, 0xCE, 0x14)
    ac = (0xF6, 0xCE, 0x14)
    seam = (0xD0, 0xAA, 0x08)
    disp = WLED

    def side(self, bus, x, k, right):
        if k >= sill(bus, x):
            return None
        a = x - bus.axles[0] - 0.55 - 0.50 * (k - 1)
        w = min(1.75, (bus.axles[1] - bus.axles[0]) * 0.29)
        if 0 <= a < w:
            return self.RED
        return self.BLUE if w + 0.25 <= a < 2 * w + 0.25 else None

    def front(self, bus, v, k):
        if not 3 <= k <= 4:
            return None
        a = -v + 0.30 - 0.24 * (k - 2)                      # leaning up to the vehicle's left
        return self.RED if 0 <= a < 0.42 else self.BLUE if 0.62 <= a < 1.04 else None


class Zelena(Paint):
    """Z-Group's plain bright green buses (from Slovakia): Crossway LE LINE 13M 3K7 9527
    (/vuz/45772), the SOR CN 12 3K7 4799 / 4811 / 4807 by the register; orange displays"""
    slug = "zlk-zelena"
    body = (0x58, 0xC8, 0x40)
    roof = (0x62, 0xD0, 0x4A)
    ac = (0x62, 0xD0, 0x4A)
    seam = (0x46, 0xA8, 0x32)


class Krodos(Paint):
    """KRODOS BUS (now Z-Group): white, the sky-blue band right under the windows on both
    sides, on the nose and across the engine lid, the navy krodosbus lettering behind the
    front wheel. SOR CN 12 5Z4 3912 (/vuz/46825: the band's lower edge stays level and its
    top climbs with the windows behind the middle door), Irisbus Crossway LE 12M 4Z6 7697
    (/vuz/30666)."""
    slug = "krodosmodrobila"
    BLUE = (0x46, 0x9C, 0xE4)
    NAVY = (0x24, 0x28, 0x74)
    body = WHITE
    roof = (0xEE, 0xEE, 0xEB)

    def low(self, bus):
        return min(b[2] for b in bus.BAND) - 2

    def side(self, bus, x, k, right):
        if not self.low(bus) <= k < sill(bus, x):
            return None
        a = x - bus.axles[0] - 0.80
        if k == self.low(bus) + 1:
            if 0 <= a < 1.15:
                return self.NAVY
            if 1.15 <= a < 1.85:
                return WHITE
        return self.BLUE

    def front(self, bus, v, k):
        return self.BLUE if 3 <= k <= 4 else None

    def rear(self, bus, v, k):
        top = bus.REAR_GLASS[0] - (3 if bus.LOW_REAR and hasattr(bus, "rear_photo") else 2)
        return self.BLUE if 3 <= k <= top else None


class Rvs(Paint):
    """RVS (now ARRIVA autobusy): cream with the roof and the A/C, the lower half of both
    sides blue, nose and rear all cream. Crossway LE LINE 12M 6E0 6513 (/vuz/65799)."""
    slug = "rvskremovomodra"
    body = (0xEC, 0xE0, 0xA4)
    roof = (0xF0, 0xE6, 0xB4)
    ac = (0xF0, 0xE6, 0xB4)
    seam = (0xCE, 0xC2, 0x8A)
    BLUE = (0x30, 0x84, 0xDC)

    def side(self, bus, x, k, right):
        return self.BLUE if k <= bus.SKIRT + 1 else None


class Idzk(Paint):
    """the kraj's own livery (Integrovaná doprava Zlínského kraje): white, the light violet
    roof over a navy strip along the roof edge, a comb of navy strokes along the skirt from
    the front wheel back and one under the rear window. Crossway LE CITY 10,8M 7Z5 0793
    (/vuz/119008)."""
    slug = "idzk"
    cant = True
    NAVY = (0x38, 0x3A, 0x86)
    body = (0xF4, 0xF4, 0xF4)
    roof = (0xB2, 0x8E, 0xDE)
    ac = (0xF0, 0xF0, 0xF0)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        if band and k >= band[1]:
            return self.NAVY
        if k == bus.SKIRT and x > bus.axles[0] + 0.5 and tick(x):
            return self.NAVY
        return None

    def rear(self, bus, v, k):
        if k == bus.REAR_GLASS[0] - 2 and abs(v) < bus.W2 - 0.15 and tick(v + 5):
            return self.NAVY
        return None


class DukZelenaSor(Zelena):
    """the green SOR CN 12 of Z-Group (3K7 4799 / 4811 / 4807, /vuz/50262): the darker green of
    Doprava Ústeckého kraje, where they ran until 12/2023, without its graphics"""
    slug = "zlk-zelena-sor"
    body = (0x44, 0xAE, 0x48)
    roof = (0x54, 0xBC, 0x56)
    ac = (0x54, 0xBC, 0x56)
    seam = (0x36, 0x90, 0x3A)


class RetrobusLE(Paint):
    """RETROBUS yellow-black on its low-entry Crossway 7M9 29000 (/vuz/106841, photo of 12
    September 2026): orange-yellow, the black of the glazing hanging two rows lower between
    the axles and behind the rear one, a black panel under the windscreen, yellow rear"""
    slug = "retrobus-le"
    YEL = (0xF6, 0xA8, 0x1C)
    body = YEL
    roof = (0xFA, 0xB2, 0x2C)
    ac = (0xFA, 0xB2, 0x2C)
    seam = (0xD2, 0x8C, 0x12)

    def side(self, bus, x, k, right):
        b0 = sill(bus, x)
        a0, a1 = bus.axles[0], bus.axles[-1]
        if b0 - 2 <= k < b0 and (a0 + 0.95 < x < a1 - 0.80 or a1 + 0.80 < x < bus.real_len - 0.45):
            return BLACK
        return None

    def front(self, bus, v, k):
        return BLACK if k == 4 else None


def single_front_door(cls):
    """a Crossway body with the single front door, 1-2-0"""
    return type(cls.__name__ + "One", (cls,), {"DOORS": ((0.32, 1.10, "le"),) + cls.DOORS[1:],
                                               "__doc__": cls.__doc__})


TqmLE12, TqmLE108, TqmLE145 = (single_front_door(c) for c in
                               (M.CrosswayLELine, M.CrosswayLELine108, M.CrosswayLELine145))


for _lv in (Tqm, Zelena, DukZelenaSor, RetrobusLE, Krodos, Rvs, Idzk):
    M.LIVERIES[_lv.slug] = _lv


# ====================================================================== lettering
# letters 5 (VALMEZ on the 12 m bus) and 3 pixels wide (on the 9 m one)
FONT5 = {"V": ("#...#", "#...#", ".#.#.", ".#.#.", "..#.."),
         "A": ("..#..", ".#.#.", ".#.#.", "#####", "#...#"),
         "L": ("#....", "#....", "#....", "#....", "####."),
         "M": ("#...#", "##.##", "#.#.#", "#...#", "#...#"),
         "E": ("####.", "#....", "###..", "#....", "####."),
         "Z": ("#####", "...#.", "..#..", ".#...", "#####")}
FONT3 = {"V": ("#.#", "#.#", "#.#", "#.#", ".#."), "A": (".#.", "#.#", "#.#", "###", "#.#"),
         "L": ("#..", "#..", "#..", "#..", "###"), "M": ("#.#", "###", "###", "#.#", "#.#"),
         "E": ("###", "#..", "##.", "#..", "###"), "Z": ("###", "..#", ".#.", "#..", "###")}


def word_at(font, word, col, row, rows):
    """is pixel (col, row from the bottom) of a pixel-font word set"""
    w = len(font["V"][0])
    n, c = divmod(col, w + 1)
    if not 0 <= n < len(word) or c == w or not 0 <= row < rows:
        return False
    return font[word[n]][int((rows - 1 - row) * 5 / rows)][c] == "#"


# ====================================================================== towns (sor_town.py palettes)
VAL_RED = (0xE2, 0x16, 0x20)


def valmez_word(v, p, u, right):
    """VALMEZ in white letters over the whole glazing, one letter pixel to a screen pixel"""
    rows = int(round((v.ZWIN1 - v.ZWIN0) / 0.25))
    a = 2.10
    col = ((a + 35 * ST.CW - u) if right else (u - a)) / ST.CW
    return WHITE if col >= 0 and word_at(FONT5, "VALMEZ", int(col), ST.glass_row(v, p), rows) else None


SKY = (0x4C, 0xA8, 0xE6)
MEADOW = (0x4E, 0xA8, 0x3C)
FOREST = (0x24, 0x7A, 0x30)
SUN = (0xF2, 0xD8, 0x24)
FIG_RED = (0xC8, 0x34, 0x2C)
CLOUD = (0xDC, 0xEC, 0xF6)


def valassko(v, p, u, right):
    """the Vsetín wrap: meadows and forest on the lower body, climbing over the lowest row of
    the glass, with the yellow and red figures of the folk-song pictures"""
    row = ST.glass_row(v, p)
    if row > 1 or p.z >= v.ZWIN1:
        return None
    if right and any(a <= u < b for a, b in v.doors):
        return None
    x = u if not right else v.U[-1] - u
    if u < 1.9:
        return None
    for a in (3.1, 5.9, 8.6):                           # a figure: yellow body, red scarf
        if a <= x < a + 0.50 and -3 <= row <= 0:
            return SUN
        if a + 0.50 <= x < a + 0.75 and -2 <= row <= -1:
            return FIG_RED
    if row == 1:
        return MEADOW if int(x * 1.3) % 4 == 1 else None    # the hill tops
    if row == 0:
        return MEADOW
    return None


ST.TOWNS["vsetin_nb"] = dict(
    body=SKY, roof=(0xEE, 0xEE, 0xEC), pod=(0xF2, 0xF2, 0xF0), cant=SKY, lower=MEADOW,
    skirt=(0.50, FOREST), overlay=valassko, disp=ST.LEDG,
    front=dict(bumper=FOREST, chin=MEADOW, mask=MEADOW, mask_top=BLACK, trim=SKY),
    rear=dict(bumper=FOREST, panel=MEADOW, upper=SKY))
# TQM's town buses of Valašské Meziříčí: red all over with the CNG fairing (/vuz/107086)
ST.TOWNS["valmez_uw"] = dict(
    body=VAL_RED, roof=VAL_RED, pod=VAL_RED, lower=VAL_RED, overlay=valmez_word, disp=ST.AMBER,
    front=dict(bumper=VAL_RED, mask=VAL_RED), rear=dict(bumper=VAL_RED, panel=VAL_RED, upper=VAL_RED))
# Kroměřížské technické služby: white over the red lower third, orange displays (/vuz/65767)
KM_RED = (0xDC, 0x1E, 0x26)
ST.TOWNS["kromeriz_uw"] = dict(
    body=WHITE, roof=(0xEE, 0xEE, 0xEC), lower=WHITE, skirt=(0.50, KM_RED), disp=ST.AMBER,
    front=dict(bumper=KM_RED, mask=WHITE), rear=dict(bumper=KM_RED, panel=WHITE, upper=WHITE))


def town(spec, palette):
    """the rows of a sor_town.py body in one of the palettes above"""
    def build():
        import odis_town as T
        return T.town_rows(spec, palette)()
    return build


# ====================================================================== Poulička (praha_man.py)
def ramp(top):
    """a colour's four face values, stepped as praha_man.RED_A"""
    f = lambda k: int("%02X%02X%02X" % tuple(int(c * k) for c in top), 16)      # noqa: E731
    return {"top": f(1.0), "S": f(0.95), "SE": f(0.90), "E": f(0.84)}


P_RED = ramp((0xE4, 0x20, 0x24))
P_GREY = ramp((0x8E, 0x92, 0x98))
P_WHITE = 0xEDEDEB


class Poulicka:
    """mixin for "Poulička", the town buses of Uherské Hradiště (ZDS Psota): the praha_man.py
    bodies in red instead of the PID grey and red, white displays"""
    reds = []

    def c(self, pal, face):
        red = {id(p) for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK)}
        return super().c(P_RED if id(pal) in red else P_GREY if pal is PM.AC_A else pal, face)

    @property
    def disp(self):
        return 0xECEEE4

    def tick(self, u, pu):
        return int(u / pu + 1e-6) % 2 == 0


class PoulickaCitaro(Poulicka, PM.CitaroC2K):
    """Citaro C2 K 3BM 2324 (/vuz/138469): combs of white strokes along the top of the
    glazing behind the cab and at the rear, the white Poulička lettering between the axles,
    grey roof units"""

    def band_extra(self, face, u, h, pu, ph, right):
        top = self.win_top(u, right)
        if top - ph <= h < top and (0.5 < u < 3.4 or 7.0 < u < 9.0) and self.tick(u, pu):
            return PM.rgb(P_WHITE)
        return super().band_extra(face, u, h, pu, ph, right)

    def lower_extra(self, face, u, h, pu, ph, right):
        if 0.72 <= h < 0.72 + ph and 3.7 <= u < 5.9 and not (right and PM.any_in(u, self.doors_r)):
            return PM.rgb(P_WHITE) if int(u / pu) % 4 != 3 else None
        return None


class PoulickaMan(Poulicka, PM.LionsCity10E):
    """Lion's City 10E EL4 02EB (/vuz/140198): the black of the glazing runs down to the
    wheel-arch tops, leaving red arches and a red skirt with a comb of black strokes; the
    silver slash behind the cab; the white Poulička lettering"""

    def band_extra(self, face, u, h, pu, ph, right):
        if abs(u - 2.05 - (h - 1.2) * 0.30) < pu * 0.6 and not (right and PM.any_in(u, self.doors_r)):
            return PM.rgb(0xC6C9CD)
        return super().band_extra(face, u, h, pu, ph, right)

    def lower_extra(self, face, u, h, pu, ph, right):
        if right and PM.any_in(u, self.doors_r):
            return None
        arch = min(abs(u - a) for a in self.axles)
        if h >= 0.80 and arch > 0.85 and u > 0.35:
            if 3.7 <= u < 5.9 and h < 0.80 + ph and int(u / pu) % 4 != 3:
                return PM.rgb(P_WHITE)
            return PM.rgb(PM.BLACK)
        if h < self.SKIRT + ph and arch > 0.85 and self.tick(u, pu):
            return PM.rgb(PM.BLACK)
        return None


# ====================================================================== Kroměříž (praha_man.py)
K_RED = ramp((0xDE, 0x2C, 0x26))
K_WHITE = ramp((0xF6, 0xF6, 0xF4))


class KromerizMan:
    """mixin for the town livery of Kroměříž on the MANs (12E EL6 48FJ, /vuz/148710; 12C 7Z6
    8808 before its wrap, /vuz/118799): the black of the glazing reaches down to a white line
    that climbs over the wheels, a red skirt, white pillars and roof edge, the silver-white
    slash behind the cab, a black face over the red bumper"""
    reds = []

    def c(self, pal, face):
        if any(pal is p for p in (PM.RED_A, PM.RED_A_SK)):
            return super().c(K_RED, face)
        return super().c(K_WHITE if any(pal is p for p in (PM.GREY, PM.GREY_SK)) else pal, face)

    @property
    def disp(self):
        return PM.AMBER

    def skirt_pal(self, u, right):
        return K_RED

    def band_extra(self, face, u, h, pu, ph, right):
        if abs(u - 2.05 - (h - 1.2) * 0.30) < pu * 0.6 and not (right and PM.any_in(u, self.doors_r)):
            return super().c(PM.WHITE, face)
        return super().band_extra(face, u, h, pu, ph, right)

    def lower_extra(self, face, u, h, pu, ph, right):
        if right and PM.any_in(u, self.doors_r):
            return None
        if h < self.SKIRT + 2 * ph:
            return self.c(PM.RED_A, face)
        if h < self.SKIRT + 3 * ph or min(abs(u - a) for a in self.axles) < 0.85:
            return self.c(PM.GREY, face)
        return PM.rgb(PM.BLACK)

    def front_corner(self, face, u, h, pu, ph, right):
        return self.c(PM.RED_A if h < self.SKIRT + 2 * ph else PM.GREY, face) if h >= self.SKIRT else None

    rear_corner = front_corner

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        if c is not None and self.SKIRT <= h < self.SKIRT + ph:
            return self.c(PM.RED_A, face)
        if c == self.c(PM.RED_A, face):
            return PM.rgb(PM.BLACK)                         # no PID blocks: the black face
        return c

    def rear(self, face, v, h, pv, ph):
        c = super().rear(face, v, h, pv, ph)
        if c is None or c == PM.rgb(PM.TAIL):
            return c
        if h < self.SKIRT + 2 * ph:
            return self.c(PM.RED_A, face)
        return self.c(PM.GREY, face) if c == self.c(PM.RED_A, face) else c


class KromerizHybrid(KromerizMan, PM.Hybrid):
    """MAN NL 330 Lion's City 12C EfficientHybrid"""


class LionsCity12E(PM.NewGen):
    """MAN Lion's City 12 E (NL 326): the 12C body with the battery housing along the whole
    roof, the A/C on its rear half, no engine tower"""
    louvre = (99, 99)
    hatches = []

    def __init__(self, view, livery="A", variant=None):
        super().__init__(view, livery, variant)
        self.roof_parts = [dict(kind="fair", u0=0.25, u1=11.90, inset=0.0, h0=0.0, h1=0.28),
                           dict(kind="ac", u0=8.10, u1=10.40, inset=0.45, h0=0.28, h1=0.40)]


class Kromeriz12E(KromerizMan, LionsCity12E):
    pass


# ---------------------------------------------------------------- Volvo 7900 hybrid
V_GREY = ramp((0x9C, 0xA4, 0xAE))
V_COPPER = ramp((0xC4, 0x5C, 0x2A))


class Volvo7900H(PM.CitaroC2):
    """Volvo 7900 LH hybrid of Kroměříž (4SZ 3292, /vuz/94474, photo of 5 May 2023) in the
    grey-brown metallic of STIB Brussels, its own paint under the adverts: the tall
    windscreen in a black surround, the grey nose with the black grille between lamps sunk
    into copper corners, the copper skirt breaking up in streaks, tall roof housings at both
    ends with the lower roof between them"""
    L = 12.08
    axles = [2.72, 8.67]
    doors_r = [(0.28, 1.55), (5.85, 7.10), (9.70, 10.95)]
    posts_r = [3.05, 4.45, 8.25, 11.30]
    posts_l = [1.50, 3.00, 4.50, 6.00, 7.50, 9.00, 10.50]
    reds = []
    sidedisp = (2.00, 3.20)
    hatches = []
    louvre = (10.60, 11.90)

    def __init__(self, view, livery="A", variant=None):
        super().__init__(view, livery, variant)
        self.roof_parts = [dict(kind="fair", u0=0.20, u1=3.40, inset=0.12, h0=0.0, h1=0.36),
                           dict(kind="fair", u0=3.40, u1=7.80, inset=0.35, h0=0.0, h1=0.12),
                           dict(kind="fair", u0=7.80, u1=11.95, inset=0.12, h0=0.0, h1=0.28)]

    def c(self, pal, face):
        grey = any(pal is p for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A))
        return super().c(V_GREY if grey else pal, face)

    def skirt_pal(self, u, right):
        return V_COPPER

    def copper(self, face):
        return super().c(V_COPPER, face)

    def lower_extra(self, face, u, h, pu, ph, right):
        if right and PM.any_in(u, self.doors_r):
            return None
        if h < self.SKIRT + ph or (h < self.SKIRT + 2 * ph and int(u / pu) % 6 not in (2, 3)):
            return self.copper(face)
        return None

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        if c is None or h >= 1.00:
            return c
        if c == PM.rgb(PM.HEAD):
            return c
        if h < self.SKIRT + ph or (h < 0.80 and abs(v - self.W / 2) > 0.80):
            return self.copper(face)
        return PM.rgb(PM.BLACK) if h < 0.80 else self.c(PM.GREY, face)

    def rear(self, face, v, h, pv, ph):
        c = super().rear(face, v, h, pv, ph)
        if c is None or c == PM.rgb(PM.TAIL) or h >= self.SKIRT + 2 * ph:
            return c
        return self.copper(face)


# ---------------------------------------------------------------- Ekobus
EKO_GREEN = 0x86BA2C
EKO_DARK = 0x2F8C34
EKO_BLUE = 0x5CB4E2


class EkobusMan(PM.OldGen):
    """MAN NL 273 Lion's City CNG of ČSAD BUS Uherské Hradiště (6Z1 4804, /vuz/72974, photo of
    20 August 2020), "Ekobus, modro-zelená grafika": white, the green ekobus label under the
    windows behind the front wheel, the light blue field with a dark green wave from there to
    the rear corner, a blue ring before the rear wheel, the same label and wave across the
    rear; the long CNG housing on the roof. A fleet graphic of the operator, no paid advert."""
    reds = []

    def __init__(self, view, livery="A", variant=None):
        super().__init__(view, livery, variant)
        self.roof_parts = [dict(kind="fair", u0=1.80, u1=7.00, inset=0.22, h0=0.0, h1=0.42),
                           dict(kind="ac", u0=7.60, u1=10.20, inset=0.30, h0=0.0, h1=0.20)]

    def logos(self):
        return []

    def c(self, pal, face):
        body = any(pal is p for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A))
        return super().c(PM.WHITE if body else pal, face)

    def lower_extra(self, face, u, h, pu, ph, right):
        if right and PM.any_in(u, self.doors_r):
            return None
        g = super().lower_extra(face, u, h, pu, ph, right)
        row = int((h - self.SKIRT) / ph)                    # 0 the lowest of the four rows
        if g is not None:
            return g
        if 3.0 <= u < 5.6 and row >= 2:
            white = row == 2 and 3.3 <= u < 5.3 and int(u / pu) % 4 != 3
            return self.c(PM.WHITE, face) if white else PM.rgb(EKO_GREEN)
        wave = {0: (5.9, 6.6), 1: (6.4, 7.6), 2: (7.4, 8.6), 3: (8.4, 10.0)}.get(row)
        if wave and wave[0] <= u < wave[1]:
            return PM.rgb(EKO_DARK)
        if u >= 5.6 and (row >= 3 or (row == 2 and u < 10.6)):
            return PM.rgb(EKO_BLUE)
        if row <= 1 and 4.9 <= u < 6.4 and not 5.3 <= u < 5.7:
            return PM.rgb(EKO_BLUE)                         # the ring
        return None

    def rear(self, face, v, h, pv, ph):
        c = super().rear(face, v, h, pv, ph)
        if c != self.c(PM.GREY, face) or h >= 1.72:
            return c
        if h >= 1.72 - 2 * ph:
            return PM.rgb(EKO_GREEN)
        return PM.rgb(EKO_BLUE) if h >= 1.72 - 3.2 * ph else c


def man_centred(cls):
    """the rows of a 12 m praha_man.py body on the native lane, as idsjmk.man_rows"""
    def build():
        row = PM.build_row(cls, "A", PM.V12 if issubclass(cls, PM.NewGen) else None, label=cls.__name__)
        return [[np.array(t)[:, :, :3].copy() for t in row]]
    return build


def man_rule(cls, length):
    def build():
        row = PM.build_row_rule(cls, "A", PM.V12, length)
        return [[np.array(t)[:, :, :3].copy() for t in row]]
    return build


# ====================================================================== BMC Neocity 9 CNG
class ValmezBmc(PS.Bus):
    """the Neocity in Valašské Meziříčí's red with the VALMEZ letters over the glazing"""

    def tex_side(self, p, u):
        c = super().tex_side(p, u)
        sp = self.sp
        a = 1.75
        col = ((a + 23 * ST.CW - u) if p.face == "right" else (u - a)) / ST.CW
        rows = int(round((sp["zw1"] - sp["zw0"]) / 0.25))
        if c is not None and col >= 0 and word_at(FONT3, "VALMEZ", int(col), int((p.z - sp["zw0"]) // 0.25), rows):
            return WHITE
        return c


def neocity9():
    """BMC Neocity 9 CNG 2TE 5644 (/vuz/109048): the Neocity 8.5 half a metre longer, red all
    over, the A/C at the front and the tall CNG housing over the rear half of the roof"""
    sp = PS.mk(PS.NEOCITY, L=8.98, wtail=0.30, axles=[2.25, 6.95], doors=[(0.40, 1.45), (4.20, 5.55)],
               engine=(7.75, 8.98), glass=(0.20, 8.98),
               pods=[(1.60, 3.40, 0.16, 0.80, "tower"), (4.10, 7.90, 0.40, 0.92, "tower")],
               livery=dict(kind="A", blocks_r=[], blocks_l=[], bands=[], rub=None, zcant=2.60))
    m = ValmezBmc(sp)
    m.sp = sp
    red = (VAL_RED, tuple(int(c * 0.94) for c in VAL_RED))
    remap = {PS.col(src, f): PS.col(red, f) for src in (PS.GREY, PS.RED) for f in list(PS.SH) + ["top"]}
    tiles = []
    for d in PS.DIRS:
        img, _ = PS.render(d, m.boxes(), m.tex, m.L, np.array(PS.ORIGINS[d]))
        for a, b in remap.items():
            img[np.all(img == a, axis=2)] = b
        tiles.append(img)
    return [tiles]

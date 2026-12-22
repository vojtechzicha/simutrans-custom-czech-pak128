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
    wheel) and smaller ones on the nose; rear plain yellow, white displays. Crossway LE LINE
    12M 1TX 9346 (/vuz/95950); the right side isn't on that photo and follows the left."""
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
        if not 1 <= k <= 4 or lamp_or_plate(bus, v, k):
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


class TqmLE12(M.CrosswayLELine):
    """Iveco Crossway LE LINE 12M with the single front door, 1-2-0 (TQM)"""
    DOORS = ((0.32, 1.10, "le"), (5.10, 6.30, "le"))


for _lv in (Tqm, Zelena, Krodos, Rvs, Idzk):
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
    sp = PS.mk(PS.NEOCITY, L=8.98, axles=[2.25, 6.95], doors=[(0.40, 1.45), (4.20, 5.55)],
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

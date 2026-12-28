"""Bodies and paints of single buses and coaches on the Pardubický and Prague timetable sheets (list of the Pardubický
timetable session, 2026-12-22: fleet.txt in its registers folder), built by idsjmk.py.

The bus register was closed to us that evening, so the paints come from Wikimedia Commons photographs of the same type or
the same operator, named per class; what only the register's words say is marked "words".
"""
import iredo_coachmodels as CM
import iredo_models as M
import jmk_coaches as JC
import praha_man as PM
import rj_busmodels as RJ
from iredo_coachmodels import SILVER
from iredo_models import BLACK, HEAD, PLATE
from rj_vrender import Sh


# ====================================================================== Karosa Axer, Transisère
class Transisere(JC.Paint):
    """The scheme of the Isère department: white, under the windows a yellow and a blue band all round the bus (photos Temsa
    Tourmalin n°211 & Irisbus Axer n°811 - Transisère (Chambéry); Autocar du transisère à Maubec)"""
    slug = "pc-transisere"
    YELLOW, BLUE = (0xF6, 0xC4, 0x12), (0x1E, 0x74, 0xC4)

    def side(self, bus, x, k, right):
        return self.YELLOW if k in (4, 5) else self.BLUE if k == 3 else None

    def rear(self, bus, v, k):
        return self.YELLOW if k in (4, 5) else self.BLUE if k == 3 else None


class AxerTransisere(CM.KarosaAxerTown):
    """9AB 0088: the Axer 12,8M drawn on the 12M body like the white one of Nová Paka, with the Irisbus front of 2003 as on
    no. 811: white below the bands, twin round lamps, a black slot between them"""

    def front_face(self, v, av, k, d):
        lv = self.lv
        if k in (4, 5):
            return Sh(lv.YELLOW)
        if k == 3:
            return Sh(lv.body) if 0.10 < v < 0.75 else Sh(lv.BLUE)          # the white LE DÉPARTEMENT line
        if k == 2:
            return HEAD if self.W2 - 0.62 < av < self.W2 - 0.12 else BLACK if av < 0.50 else Sh(lv.body)
        return super().front_face(v, av, k, None)


# ====================================================================== Setra
class SetraS415H(CM.SetraS418LE):
    """Setra S 415 H (MultiClass 400), 12.2 m, two axles, high floor: the S 4xx face, one level row of high windows up to the
    roof, the light SETRA arrow behind the front door, doors 1-1-0 (photos Setra S 415 H Vorführwagen, both sides; Setra S 415 H -
    Blanc-Garin (Albertville)); 7AD 2324 is white (words)"""
    real_len = 12.2
    axles = (2.72, 8.82)
    R_TOP = 13
    BAND = ((0.0, 12.2, 7, 12),)
    DOORS = ((0.30, 1.20, "hf"), (6.90, 7.75, "hf"))
    REAR_GLASS = (8, 11)
    AC = (4.2, 7.6)
    HATCHES = (3.0, 10.0)
    KHK_STICKER = False

    def band_k0(self, x):
        return None

    def deco(self, x, k, right):
        if k == 6 and 1.25 <= x < 2.60 or k == 5 and 1.25 <= x < 1.80:
            return Sh(SILVER)                                               # the arrow under the first window
        return None

    def pillars(self, right):
        return (2.45, 4.05, 5.65, 7.75, 9.35, 10.95) if right else (2.45, 4.05, 5.65, 7.25, 8.85, 10.45)

    def markers(self):
        return (1.9, 4.6, 7.2, self.real_len - 0.45)


class SetraS416GTHD2(JC.SetraS415GTHD):
    """Setra S 416 GT-HD/2, 13.02 m, two axles: the longer sister of the S 415 GT-HD"""
    real_len = 13.02
    axles = (2.76, 9.62)
    BAND = ((0.0, 13.02, 8, 14),)
    DOORS = ((0.32, 1.22, "hf"), (7.95, 8.75, "hf"))
    AC = (3.8, 8.6)
    HATCHES = (11.2,)

    def pillars(self, right):
        return (4.30, 6.20, 9.70, 11.40) if right else (4.30, 6.20, 8.10, 10.00, 11.80)

    def seams(self, right):
        return (4.2, 5.9, 11.2) if right else (4.2, 5.9, 7.6, 11.2)


class GirardotGreen(JC.Paint):
    """1AA Y544 (VOVA AD), still in the green of the French coach firm Girardot (photo Beaune - Maisonneuve & Girardot - Setra
    S 515 HD, the coach behind) "with white stripes" (words); the two thin stripes along the lower side are where such stripes
    usually run, not seen"""
    slug = "pc-girardot"
    body = (0x6E, 0xC6, 0x2C)
    roof = (0x7A, 0xD0, 0x38)
    ac = (0x7A, 0xD0, 0x38)
    seam = (0x56, 0xA2, 0x1E)

    def side(self, bus, x, k, right):
        return (0xF2, 0xF4, 0xEE) if k in (2, 5) and x > 1.45 else None


class SetraS417UL(SetraS415H):
    """Setra S 417 UL (MultiClass 400), 14.05 m, three axles (tag axle), doors 1-2-0, on the face and windows of the S 415 H;
    7E4 5006 of CAR-TOUR came from Karlssonbuss in Sweden in 2024 (register vuz/120673, photo of 2 August 2024)"""
    real_len = 14.05
    axles = (2.72, 9.40, 10.85)
    BAND = ((0.0, 14.05, 7, 12),)
    DOORS = ((0.30, 1.20, "hf"), (6.90, 8.20, "hf"))
    AC = (3.4, 7.0)
    HATCHES = (2.4, 11.6)

    def roof(self, u, v):
        return self.lv.SILVER_ROOF if self.X(u) > 9.7 else super().roof(u, v)

    def side(self, u, z, right):
        if self.X(u) > 9.7 and self.row(z) >= self.R_TOP - 1:
            return Sh(self.lv.SILVER)                                       # the roof edge changes with the roof
        return super().side(u, z, right)

    def hub(self, z):
        return Sh((0xE4, 0xE4, 0xE0))                                       # white wheel covers

    def pillars(self, right):
        return (2.45, 4.05, 5.65, 9.60, 11.20, 12.70) if right else (2.45, 4.05, 5.65, 7.25, 8.85, 10.45, 12.05)

    def markers(self):
        return (1.9, 4.6, 7.4, 12.2, self.real_len - 0.45)


class CarTourGreen(JC.Paint):
    """dark green to the drive axle, silver-grey behind it and at the rear, two pale arcs over the front wheel (photo of
    2 August 2024, Chlumec nad Cidlinou)"""
    slug = "pc-cartour-zelena"
    body, roof, ac, seam = (0x1E, 0x62, 0x4C), (0x2A, 0x7E, 0x60), (0x2A, 0x7E, 0x60), (0x16, 0x4C, 0x3A)
    SILVER, SILVER_ROOF, ARC = (0xB2, 0xB6, 0xBA), (0xC2, 0xC6, 0xC8), (0x62, 0x92, 0x82)

    def side(self, bus, x, k, right):
        if x > 9.0 + 0.06 * k:
            return self.SILVER
        for r in (2.9, 1.9):                                   # the arcs, falling from the belt towards the drive axle
            if 1.3 < x < 4.6 and k <= 5 and abs((((x - 1.3) / 1.15) ** 2 + (k - 1) ** 2 * 0.36) ** 0.5 - r) < 0.17:
                return self.ARC
        return None

    def rear(self, bus, v, k):
        lamp, plate = 1 <= k <= 3 and abs(v) > bus.W2 - bus.TAIL_W, k == 1 and abs(v) < 0.28
        return None if lamp or plate else self.SILVER


class LionBlue(JC.Paint):
    """BUS B0B03 of BOBOSPED: deep blue all over (register vuz/115714, photos of October 2023 and 2024)"""
    slug = "pc-modra"
    body, roof, ac, seam = (0x30, 0x30, 0xA0), (0x40, 0x42, 0xB4), (0x40, 0x42, 0xB4), (0x24, 0x24, 0x7C)


class JetlinerBeige(JC.Paint):
    """B0B 0BUS9 of BOBOSPED: silver-beige metallic, the black and red bobosped oval on the front and small behind the front
    door (register vuz/41918, photo 317085 of 29 July 2021)"""
    slug = "pc-bezova"
    body, roof, ac, seam = (0xA8, 0xA2, 0x96), (0xB8, 0xB3, 0xA8), (0xB8, 0xB3, 0xA8), (0x8A, 0x84, 0x7A)
    RED = (0xD2, 0x1E, 0x26)

    def front(self, bus, v, k):
        return None if k != 3 or abs(v) > 0.52 else BLACK if v > 0 else self.RED

    def side(self, bus, x, k, right):
        return (self.RED if x > 1.85 else BLACK) if k == 2 and 1.60 <= x < 2.10 else None


# ====================================================================== Setra ComfortClass 500 (coaches of the Trutnov and Broumov area)
class Setra500HDFace:
    """the ComfortClass 500: the tall windscreen down to a black mask with the SETRA bar under it, slanted lamps under orange
    indicators, the bumper in body colour (busphoto 745416, 736560, 638174)"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return M.SCREEN_HI if k == top - 2 else M.SCREEN
        if k == 4:
            if av > self.W2 - 0.42:
                return Sh(M.MARKER)
            return Sh(d) if d is not None else BLACK
        if k == 3:
            return HEAD if av > self.W2 - 0.50 else Sh(SILVER)
        if k == 1 and av < 0.28:
            return PLATE
        return Sh(self.lv.body if k else self.lv.seam)


class SetraS515HD(Setra500HDFace, JC.SetraS415GTHD):
    """Setra S 515 HD, 12.3 m, two axles, doors 1-1-0"""
    real_len = 12.3
    axles = (2.88, 8.97)


class SetraS516HD3(SetraS515HD):
    """Setra S 516 HD/3, 13.1 m, three axles"""
    real_len = 13.12
    axles = (2.88, 8.85, 10.20)
    BAND = ((0.0, 13.12, 8, 14),)
    DOORS = ((0.32, 1.22, "hf"), (7.05, 7.85, "hf"))
    AC = (4.0, 9.0)
    HATCHES = (11.3,)

    def pillars(self, right):
        return (4.30, 6.00, 8.50, 10.20, 11.80) if right else (4.30, 6.00, 7.70, 9.40, 11.10)


class SetraS517HD(SetraS515HD):
    """Setra S 517 HD, 14.05 m, three axles"""
    real_len = 14.05
    axles = (2.88, 9.78, 11.13)
    BAND = ((0.0, 14.05, 8, 14),)
    DOORS = ((0.32, 1.22, "hf"), (7.95, 8.75, "hf"))
    AC = (4.4, 9.8)
    HATCHES = (12.2,)

    def pillars(self, right):
        return (4.30, 6.00, 9.30, 11.00, 12.60) if right else (4.30, 6.00, 7.70, 9.40, 11.10, 12.60)


class Tad(JC.Paint):
    """TAD, Trutnovská autobusová doprava: white, the blue letters TAD behind the front axle, the red dotted globe over the
    rear one, a thin red line along the lower side (busphoto 745416, 736560, 636868)"""
    slug = "pc-tad"
    BLUE, RED, LINE = (0x1E, 0x3C, 0xA4), (0xDC, 0x30, 0x38), (0xE4, 0x92, 0x8C)
    WORD = ["bbb..b..bb.",
            ".b..bbb.b.b",
            ".b..b.b.bb."]
    GLOBE = ["..r.r..",
             ".r.r.r.",
             "r.r.r.r",
             ".r.r.r.",
             "..r.r.."]

    def side(self, bus, x, k, right):
        import regions as R
        top = bus.R_BAND0 - 1
        c = R._decal(bus, x, k, right, 3.35, top, self.WORD, {"b": self.BLUE})
        if c is None:
            c = R._decal(bus, x, k, right, bus.axles[-1] - 1.0, top, self.GLOBE, {"r": self.RED})
        return c if c is not None else self.LINE if k == 2 else None

    def front(self, bus, v, k):
        return (0xF0, 0xF0, 0xEE) if k == 4 and abs(v) < 0.40 else None

    def rear(self, bus, v, k):
        if k == bus.REAR_GLASS[0] - 2:
            return self.BLUE if -0.95 < v < -0.15 else self.RED if 0.45 < v < 0.90 else None
        return None


class PTransportWhite(JC.Paint):
    """P-transport's white coach 7H7 9774 (busphoto 638174): a red band over an orange one behind three slanting strokes, a thin
    dark red line under them"""
    slug = "pc-ptransport"
    RED, ORANGE, WINE = (0xCC, 0x1E, 0x34), (0xF2, 0xA4, 0x34), (0xA8, 0x22, 0x38)

    def side(self, bus, x, k, right):
        top = bus.R_BAND0 - 1
        if x > bus.real_len - 0.75 or k > top:
            return None
        s = x - 3.0 - 0.30 * (k - 3)                       # the strokes lean with the edge of the windows
        if s < 0 or (s < 1.5 and int(s / bus.pw()) % 2):
            return None
        return self.RED if k >= top - 1 else self.ORANGE if k >= top - 3 else self.WINE if k == 2 else None

    def front(self, bus, v, k):
        return (0xF0, 0xF0, 0xEE) if k == 4 and abs(v) < 0.50 else None


for _c in (Transisere, GirardotGreen, CarTourGreen, LionBlue, JetlinerBeige, Tad, PTransportWhite):
    M.LIVERIES[_c.slug] = _c


# ====================================================================== Setra S 531 DT, one colour
def s531dt(body, roof, dark, seam):
    """The double-decker of rj_busmodels.py in one metallic paint: RegioJet's yellow swapped for it, without the arrow between
    the decks, the pictograms and the lettering; the black glazing with its sweep stays, as it is the coach's own"""
    class Plain(RJ.SetraS531DT):
        ARROW = FUN = LOGO = (99.0, 99.0)
        PICTOS = ()

    def rows():
        new = dict(YEL=body, YEL_ROOF=roof, YEL_DK=dark, YEL_HATCH=dark, YEL_COVER=dark, YEL_SEAM=seam, RED=body)
        old = {k: getattr(RJ, k) for k in new}
        from rj_buses import row_for
        try:
            for k, v in new.items():
                setattr(RJ, k, v)
            return [row_for(Plain, "zluta")]
        finally:
            for k, v in old.items():
                setattr(RJ, k, v)
    return rows


REGABUS = s531dt((0x7C, 0x1C, 0x32), (0x8C, 0x26, 0x3E), (0x56, 0x12, 0x22), (0x62, 0x16, 0x28))        # "wine-red metallic" (words)
KATEV = s531dt((0x62, 0x3A, 0x86), (0x70, 0x46, 0x96), (0x44, 0x26, 0x60), (0x4E, 0x2E, 0x6C))          # "violet metallic" (words)
# the Setra S 431 DT, the double-decker before the S 531: the same body in plain metallic paint (words of the timetable sessions, 28 December 2026; no photograph seen)
NOBLESS = s531dt((0x2A, 0x2B, 0x30), (0x36, 0x38, 0x3E), (0x1E, 0x1F, 0x23), (0x44, 0x46, 0x4C))        # N0B LESS3, black
DMD = s531dt((0x84, 0x88, 0x8E), (0x92, 0x96, 0x9C), (0x66, 0x6A, 0x70), (0x74, 0x78, 0x7E))            # DMD 00012, grey metallic


# ====================================================================== MAN Lion's Intercity LE 12, white
class WhiteIntercityLE(PM.IntercityLE):
    """7J4 4443 of ZDAR, white all over (words) on the body of the PID one"""
    reds = []

    def c(self, pal, face):
        white = {id(p) for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A)}
        return super().c(PM.WHITE if id(pal) in white else pal, face)

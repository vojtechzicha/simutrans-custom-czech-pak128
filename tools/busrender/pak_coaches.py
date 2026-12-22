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
    TAIL_W = 0.30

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


for _c in (Transisere, GirardotGreen):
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


# ====================================================================== MAN Lion's Intercity LE 12, white
class WhiteIntercityLE(PM.IntercityLE):
    """7J4 4443 of ZDAR, white all over (words) on the body of the PID one"""
    reds = []

    def c(self, pal, face):
        white = {id(p) for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A)}
        return super().c(PM.WHITE if id(pal) in white else pal, face)

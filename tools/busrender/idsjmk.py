"""Jihomoravský kraj (IDS JMK) regional buses and the town buses of Znojmo and
Vyškov: render the sprite sheets and write the family.yaml of every family.

    python tools/busrender/idsjmk.py [family ...] [--yaml] [--preview DIR] [--jobs N]

Packaging (as VZ-IREDO / VZ-ODIS): one object per type x livery shared by every
operator that runs it; the operator appears only in the livery display name.

    idsjmk/        agency IDSJMK     -> VZ-IDSJMK-bus      regional buses
    mhd-znojmo/    agency MHDZnojmo  -> VZ-MHDZnojmo-bus   MHD Znojmo (AKV bus, ZDS Psota)
    mhd-vyskov/    agency MHDVyskov  -> VZ-MHDVyskov-bus   MHD Vyškov (VYDOSbus)

The Brno city lines of BDS-BUS keep their own pak (VZ-Brno-bus): its SOR CN 12
and Crossway LE CITY 12M in the IDS JMK scheme serve the regional lines too and
have no copy here. They are painted with this module's IdsJmk (sor_city.py,
crossway_town.py), so the scheme reads the same in both paks.

Scope: the 669 buses recorded on the seven Jihomoravský timetable sheets in
December 2026 (seznam-autobusu.cz, inventory of the timetable session of
2026-12-22). The paints were read off photos of the vehicles named in the
livery docstrings, opened on seznam-autobusu.cz the same day. Advert wraps get
no object.
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import iredo_models as M                                                # noqa: E402
import iredo_coachmodels as CM                                          # noqa: E402
import odis as O                                                        # noqa: E402
import pid as P                                                         # noqa: E402
import regions as R                                                     # noqa: E402
from iredo_models import BLACK                                          # noqa: E402
from rj_vrender import Sh                                               # noqa: E402
from rj_buses import row_for                                            # noqa: E402
from rj_buscommon import save_rows, preview                             # noqa: E402
from iredo import fields, BUS, MIDI                                     # noqa: E402

LEDG = (0x62, 0xD6, 0x4A)          # green LED displays, on every IDS JMK bus seen
WHITE = (0xF2, 0xF2, 0xF0)
JMK_RED = (0xE1, 0x1B, 0x22)       # IDS JMK red (roof)
JMK_GREY = (0x9A, 0x98, 0x94)      # IDS JMK metallic grey (lower body)
BELT = (0x3A, 0x3C, 0x3F)          # dark belt line of the SORs


def sill(bus, x):
    band = bus.band_at(x)
    return band[0] if band else bus.R_BAND0


def lamp_or_plate(bus, v, k):
    """the headlamps and the plate, which a front decal must leave free"""
    av = abs(v)
    return (k == getattr(bus, "LAMP_ROW", 2) and av > bus.W2 - 0.50) or (k == bus.SKIRT and av < 0.28)


# ====================================================================== liveries
class Paint(M.Livery):
    sticker = False
    disp = LEDG
    led = LEDG                     # SetraFace reads `led`


class Bila(Paint):
    """plain white, no kraj sticker of any kind"""
    slug = "jmk-bila"


class IdsJmk(Paint):
    """IDS JMK scheme ('schéma IDS JMK, bílo-šedá s červenou střechou'): red roof
    with its edge, the black glazing up to it, a white band under the windows,
    the metallic grey lower body and bumpers, white A/C pod, white rear over a
    grey bumper. Photos: Crossway LE LINE 12M 2BS 7071 (330240 / 330241), SOR CN
    12 2BN 8527, SOR ICN 12 3BF 5467, Setra S 415 LE 6E8 1191 and S 515 LE
    7E3 5028, MAN EL 293 6J9 5212, LEÜ 330 7J3 4351, Rošero First 7J1 5573.

    The roof is red all over on the SORs, Crossways and Setras. The MANs have only
    a red strip along the roof edge under a light grey roof (praha_man.py "J").
    The SOR CN wears a dark belt line where the grey meets the white; the SOR
    ICN has the belt line across the white and the grey only as a skirt; both
    carry a broad red strip over the windows (JMK_CANT)."""
    slug = "idsjmk"
    body = (0xF0, 0xF0, 0xEE)
    roof = JMK_RED
    ac = (0xEC, 0xEC, 0xEA)
    seam = (0xC4, 0xC4, 0xC2)
    bumper = JMK_GREY
    KIND = "plain"                 # set per body: plain | cn | icn

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        b0 = band[0] if band else bus.R_BAND0
        if band and k >= band[1]:
            return JMK_RED                               # the roof edge / red strip over the windows
        if self.KIND == "icn":
            return JMK_GREY if k <= bus.SKIRT else BELT if k == 3 else None
        if self.KIND == "cn":
            return JMK_GREY if k < 3 else BELT if k == 3 else None
        front = bus.band_at(0.5)
        low = min(b0, front[0] if front else b0)         # the grey keeps one height along the bus
        return JMK_GREY if k < low - 2 or k <= bus.SKIRT else None

    def front(self, bus, v, k):
        if k > 2 or lamp_or_plate(bus, v, k):
            return None
        return JMK_GREY

    def rear(self, bus, v, k):
        return JMK_GREY if k <= bus.SKIRT + (1 if self.KIND != "plain" else 0) else None


class BorsJmk(Paint):
    """BORS Břeclav / BORS BUS yellow-blue: amber body, roof and A/C, the royal
    blue lower body and bumpers, a blue block under the windscreen on the
    vehicle's right and one on the rear left. Crossway LE LINE 12M 1BX 4075,
    Scania Interlink 1BJ 0981 / 0982 (now Tourbus, still in this paint)."""
    slug = "borszlutomodra"
    AMBER = (0xF7, 0xA8, 0x1B)
    BLUE = (0x26, 0x36, 0xB4)
    body = AMBER
    roof = AMBER
    ac = AMBER
    seam = (0xD6, 0x8E, 0x14)
    bumper = BLUE

    def side(self, bus, x, k, right):
        front = bus.band_at(0.5)
        low = front[0] if front else bus.R_BAND0
        return self.BLUE if k < low - 2 or k <= bus.SKIRT else None

    def front(self, bus, v, k):
        if lamp_or_plate(bus, v, k):
            return None
        if k <= bus.SKIRT or (k <= 4 and v > 0.45):
            return self.BLUE
        return None

    def rear(self, bus, v, k):
        g0 = bus.REAR_GLASS[0]
        return self.BLUE if k <= 2 or (k < g0 - 1 and -1.0 <= v < -0.45) else None


class Psota(Paint):
    """ZDS Psota (Znojmo) white-yellow: white, the yellow lower body up to the
    wheel-arch tops, a thin yellow line right under the windows, yellow bumpers.
    Crossway LE LINE 14,5M 2BT 5697, Citywide Suburban LE 12,6M CNG 2BD 4750."""
    slug = "psotabilozluta"
    YELLOW = (0xF2, 0xC4, 0x12)
    body = WHITE
    roof = (0xEE, 0xEE, 0xEB)
    ac = (0xEC, 0xEC, 0xE9)
    bumper = YELLOW

    def side(self, bus, x, k, right):
        b0 = sill(bus, x)
        if k == b0 - 1 or k <= bus.SKIRT + 1:
            return self.YELLOW
        return None

    def front(self, bus, v, k):
        return self.YELLOW if k <= bus.SKIRT and not lamp_or_plate(bus, v, k) else None

    def rear(self, bus, v, k):
        return self.YELLOW if k <= bus.SKIRT + 1 else None


class Adosa(Paint):
    """ADOSA (Rosice) white-brown: white, the stripe pair under the windows, the
    orange over the dark brown, from behind the front door to the rear corner;
    the black grille between the lamps. SOR CN 12 1BY 6390."""
    slug = "adosabilohneda"
    ORANGE = (0xD8, 0x8A, 0x30)
    BROWN = (0x6E, 0x40, 0x22)

    def side(self, bus, x, k, right):
        front = bus.band_at(2.0)
        b0 = front[0] if front else bus.R_BAND0
        if x < bus.axles[0] - 0.9 or x > bus.real_len - 0.45:
            return None
        return self.ORANGE if k == b0 - 1 else self.BROWN if k == b0 - 2 else None

    def front(self, bus, v, k):
        av = abs(v)
        if k == 3 and av < 0.95:
            return self.ORANGE if av < 0.45 and v > -0.45 and int((v + 0.45) / 0.3) % 2 == 0 else WHITE
        return BLACK if k == 2 and av < 0.80 else None


class Tisnov(Paint):
    """ČSAD Tišnov white-blue: white, the light blue line over the dark blue one
    under the windows from the front axle to the rear corner, the blue emblem
    on the front. Crossway LE LINE 12M NP 2BB 6474, SOR CG 12 1BA 9463."""
    slug = "tisnovbilomodra"
    LIGHT = (0x4C, 0xA6, 0xE0)
    DARK = (0x24, 0x3C, 0x9C)

    def side(self, bus, x, k, right):
        front = bus.band_at(2.0)
        b0 = front[0] if front else bus.R_BAND0
        if x < bus.axles[0] + 0.75 or x > bus.real_len - 0.35:
            return None
        return self.LIGHT if k == b0 - 1 else self.DARK if k == b0 - 2 else None

    def front(self, bus, v, k):
        return self.DARK if k == 3 and abs(v) < 0.32 else None


class Kyjov(Paint):
    """ČSAD Kyjov Bus white-blue: white, blocks of a violet-blue line over the
    sky-blue one under the windows behind the front axle and over the rear
    quarter, the violet band with the name round the rear and under the
    windscreen. Crossway LINE 12M 9B2 0462."""
    slug = "kyjovbilomodra"
    VIOLET = (0x3C, 0x3A, 0x98)
    SKY = (0x5C, 0xB4, 0xE6)

    def side(self, bus, x, k, right):
        L = bus.real_len
        b0 = sill(bus, x)
        if not (0.08 * L <= x < 0.30 * L or 0.73 * L <= x < L):
            return None
        return self.VIOLET if k == b0 - 1 else self.SKY if k == b0 - 2 else None

    def front(self, bus, v, k):
        return self.VIOLET if k == 4 and abs(v) < 0.95 or k == 3 and abs(v) < 0.70 else None

    def rear(self, bus, v, k):
        g0 = bus.REAR_GLASS[0]
        return self.VIOLET if k == g0 - 2 else None


class Dopaz(Paint):
    """DOPAZ (Velké Opatovice) white with the coloured graphic: rows of red and
    blue dashes low along the side and the big blue-white-red DOPAZ lettering
    between the axles. Crossway LE LINE 12M 1BF 0870 (one bus)."""
    slug = "dopazbarevna"
    RED = (0xD8, 0x2A, 0x24)
    BLUE = (0x2A, 0x50, 0xB0)
    TEXT = ["bbb.bbb.bbb.bbb.bbb",
            "b.b.b.b.b.b.b.b...b",
            "rrr.rrr.r...r.r.rrr"]

    def side(self, bus, x, k, right):
        b0 = sill(bus, x)
        x0 = bus.axles[0] + 0.95
        w = len(self.TEXT[0]) * bus.pw()
        r = b0 - 2 - k
        if x0 - 0.1 <= x < x0 + w + 0.1:
            if not 0 <= r < 3:
                return None
            c = bus.colidx(x, x0 + w, backwards=True) if right else bus.colidx(x, x0)
            ch = self.TEXT[r][c] if 0 <= c < len(self.TEXT[r]) else "."
            return {"b": self.BLUE, "r": self.RED}.get(ch)
        c = bus.colidx(x, 0.0)
        if x > 1.4 and k in (b0 - 2, b0 - 3) and (c + k) % 3 != 0:
            return self.RED if k == b0 - 2 else self.BLUE if x > x0 else None
        return None

    def front(self, bus, v, k):
        return self.BLUE if k == 4 and abs(v) < 0.70 and int((v + 0.7) / 0.18) % 2 == 0 else None


class Sebus(Paint):
    """SEBUS violet-white: white over a violet lower body, violet front and rear
    lower parts and roof edge, violet wheels. SOR CN 12 1BF 8998 (one bus)."""
    slug = "sebusfialovobila"
    VIOLET = (0x82, 0x5C, 0xB4)
    bumper = VIOLET

    def side(self, bus, x, k, right):
        return self.VIOLET if k <= 3 else None

    def front(self, bus, v, k):
        return self.VIOLET if k <= 2 and not lamp_or_plate(bus, v, k) else None

    def rear(self, bus, v, k):
        return self.VIOLET if k <= 3 else None


class BdsYellow(Paint):
    """Břežanská dopravní společnost yellow with the blue road graphic: yellow
    all over, a blue ribbon with a white line curving over the rear axle and
    down behind it, the same across the front and the rear. Crossway LE LINE
    12M 1BE 9994 (one bus)."""
    slug = "bdszlutomodra"
    BLUE = (0x2C, 0x3A, 0x9C)
    body = (0xF4, 0xB4, 0x1C)
    roof = (0xF6, 0xBC, 0x28)
    ac = (0xF6, 0xBC, 0x28)
    seam = (0xD0, 0x96, 0x14)

    def side(self, bus, x, k, right):
        b0 = sill(bus, x)
        a = bus.axles[-1]
        if a - 2.4 <= x < bus.real_len - 0.2 and k == b0 - 1:
            return self.BLUE
        if a - 2.4 <= x < a - 0.4 and k == b0 - 3 - int((a - 0.4 - x) / 1.0):
            return self.BLUE
        if a - 1.2 <= x < bus.real_len - 0.5 and k == b0 - 2:
            return WHITE if bus.colidx(x, 0.0) % 4 == 0 else self.BLUE
        return None

    def front(self, bus, v, k):
        if k == 4 and v < 0.30 or k == 3 and v > -0.30:
            return self.BLUE
        return None

    def rear(self, bus, v, k):
        g0 = bus.REAR_GLASS[0]
        d = (g0 - 2 - k) * 0.42
        if 2 <= k <= g0 - 2 and d - 1.1 <= v < d - 0.2:
            return self.BLUE
        return self.BLUE if k == 2 else None


class Zelena(Paint):
    """plain green (BDS-BUS, three cars bought second-hand: 5L1 5065 / 5061 /
    5019), body, roof and bumpers; white A/C pod."""
    slug = "zelena"
    body = (0x3E, 0xAE, 0x2E)
    roof = (0x50, 0xBA, 0x3E)
    seam = (0x32, 0x92, 0x26)


class ZnojmoRed(Paint):
    """MHD Znojmo red of the two older ZDS Psota SORs: red body, roof and front,
    white CNG fairing. SOR BNG 10,5 1BS 6684."""
    slug = "znojmocervena-sor"
    body = (0xD8, 0x20, 0x24)
    roof = (0xDE, 0x2A, 0x2C)
    seam = (0xB4, 0x18, 0x1C)


class Vydos(Paint):
    """VYDOSbus white-blue (MHD Vyškov): white, the light-blue ribbon that starts
    under the windscreen corner, dips behind the front wheel, climbs to the
    windows ahead of the rear axle and runs on round the rear, the dark-blue
    'vydos' + light-blue 'bus' on the side and the front. Crossway LE LINE 12M
    2BD 4138."""
    slug = "vydosbilomodra"
    SKY = (0x3E, 0x9C, 0xDC)
    NAVY = (0x24, 0x34, 0x74)
    LOGO = ["nn.nn.nn.ss.ss",
            "n..n..nn.s..ss"]

    def side(self, bus, x, k, right):
        L = bus.real_len
        b0 = sill(bus, x)
        a0, a1 = bus.axles[0], bus.axles[-1]
        # the ribbon: two strokes with the white field for the name between them
        if x < a0 + 0.5:
            if k == max(1, b0 - 1 - int((a0 + 0.5 - x) / 0.75)):
                return self.SKY
        elif a1 - 3.6 <= x < a1 - 0.6:
            if k == bus.SKIRT + 1 + int((x - a1 + 3.6) / 1.0):
                return self.SKY
        elif x >= a1 - 0.6 and k == b0 - 1:
            return self.SKY
        x0 = a0 + 0.95
        r = b0 - 1 - k
        if 0 <= r < 2:
            w = len(self.LOGO[0]) * bus.pw()
            c = bus.colidx(x, x0 + w, backwards=True) if right else bus.colidx(x, x0)
            ch = self.LOGO[r][c] if 0 <= c < len(self.LOGO[r]) else "."
            return {"n": self.NAVY, "s": self.SKY}.get(ch)
        return None

    def front(self, bus, v, k):
        if k == 4 and abs(v) < 0.75:
            return self.NAVY if v > -0.15 else self.SKY
        return None

    def rear(self, bus, v, k):
        g0 = bus.REAR_GLASS[0]
        if k == g0 - 2:
            return self.SKY
        return self.NAVY if k == g0 - 3 and abs(v) < 0.50 else None


for _lv in (Bila, IdsJmk, BorsJmk, Psota, Adosa, Tisnov, Kyjov, Dopaz, Sebus, BdsYellow, Zelena, ZnojmoRed,
            Vydos):
    M.LIVERIES[_lv.slug] = _lv


# ====================================================================== bodies
class Jmk(O.Regio):
    """body mixin: no kraj sticker, green LED displays; how the body wears the
    IDS JMK scheme (KIND) and whether it carries the red strip over the windows"""
    DISP = LEDG
    KIND = "plain"
    JMK_CANT = False

    def __init__(self, livery):
        super().__init__(livery)
        if isinstance(self.lv, IdsJmk):
            self.lv.KIND = self.KIND
            self.lv.cant = self.JMK_CANT


def body(name, base, **attrs):
    return type(name, (Jmk, base), attrs)


class CrosswayLECity13(M.CrosswayLELine):
    """Iveco Crossway LE CITY 13M: 13 m on two axles (photos of 7J2 7555: no tag
    axle), doors 2-2-0 with the double middle door between the axles"""
    real_len = 12.96
    axles = (2.65, 9.30)
    DOORS = ((0.32, 1.32, "le"), (5.60, 6.80, "le"))
    BAND = ((0.0, 12.96, 6, 11),)
    AC = (2.5, 6.0)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 7.35, 8.65, 10.15, 11.65)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.10, 11.60)


class SorCG12(O.OSorC12):
    """SOR CG 12: the high-floor C 12 with the CNG hump over the front half of
    the roof (white with a blue line along it, photo of 1BA 9463), doors 1-1-0"""
    DOORS = ((0.30, 1.20, "hf"), (5.60, 6.50, "hf"))
    AC = (1.6, 6.2)
    AC_H = 0.50

    def low(self):
        return dict(super().low(), AC_H=0.44)

    def ac(self, face, u, v, z):
        if face in ("+v", "-v") and isinstance(self.lv, Tisnov) and 2.2 <= self.X(u) < 5.6:
            return Sh(Tisnov.LIGHT)
        return super().ac(face, u, v, z)


class SorBNG105(M.SorBN105):
    """SOR BNG 10,5: the 1-2-1 BN 10,5 with the CNG fairing over the front roof"""
    AC = (0.9, 5.8)
    AC_H = 0.40
    HATCHES = (9.4,)


JCrosswayLE = body("JCrosswayLE", M.CrosswayLELine)
JCrosswayLE108 = body("JCrosswayLE108", M.CrosswayLELine108)
JCrosswayLE145 = body("JCrosswayLE145", M.CrosswayLELine145)
JCrosswayLENP = body("JCrosswayLENP", O.OCrosswayLELineNP)
JCrosswayLEHybrid = body("JCrosswayLEHybrid", M.CrosswayLELine, AC=(2.5, 8.6))
JCrosswayLECity13 = body("JCrosswayLECity13", CrosswayLECity13)
JCrossway = body("JCrossway", M.CrosswayLine)
JCrossway13 = body("JCrossway13", M.CrosswayLine13)
JCrosswayPro = body("JCrosswayPro", R.CrosswayPro12)
JSetra415 = body("JSetra415", CM.SetraS415LE, LAMP_ROW=3)
JSetra418 = body("JSetra418", CM.SetraS418LE, LAMP_ROW=3)
JSetra515 = body("JSetra515", P._SetraS515LE, LAMP_ROW=3)
JSorCN12 = body("JSorCN12", M.SorCN, KIND="cn", JMK_CANT=True)
JSorCN105 = body("JSorCN105", M.SorCN105, KIND="cn", JMK_CANT=True)
JSorCN95 = body("JSorCN95", M.SorCN95, KIND="cn", JMK_CANT=True)
JSorICN12 = body("JSorICN12", CM.SorICN, KIND="icn", LAMP_ROW=3)
JSorC12 = body("JSorC12", O.OSorC12)
JSorC105 = body("JSorC105", M.SorC105)
JSorC95 = body("JSorC95", M.SorC95)
JSorCG12 = body("JSorCG12", SorCG12)
JSorBNG105 = body("JSorBNG105", SorBNG105)
JSorBN95 = body("JSorBN95", M.SorBN95)


# ====================================================================== families
JMK = ("IDSJMK", "IDS JMK", "IDS JMK", "vehicle-bus/idsjmk")
ZNOJMO = ("MHDZnojmo", "MHD Znojmo", "MHD Znojmo", "vehicle-bus/mhd-znojmo")
VYSKOV = ("MHDVyskov", "MHD Vyškov", "MHD Vyškov", "vehicle-bus/mhd-vyskov")

# yaml colour -> (M.LIVERIES key, name_en, name_cs)
LIVERY = {
    "idsjmk": ("idsjmk", "IDS JMK white-grey, red roof", "IDS JMK bílo-šedá s červenou střechou"),
    "bila": ("jmk-bila", "white", "bílá"),
    "borszlutomodra": ("borszlutomodra", "BORS yellow-blue", "BORS žluto-modrá"),
    "psotabilozluta": ("psotabilozluta", "ZDS Psota white-yellow", "ZDS Psota bílo-žlutá"),
    "adosabilohneda": ("adosabilohneda", "ADOSA white-brown", "ADOSA bílo-hnědá"),
    "tisnovbilomodra": ("tisnovbilomodra", "ČSAD Tišnov white-blue", "ČSAD Tišnov bílo-modrá"),
    "kyjovbilomodra": ("kyjovbilomodra", "ČSAD Kyjov white-blue", "ČSAD Kyjov bílo-modrá"),
    "dopazbarevna": ("dopazbarevna", "DOPAZ white with coloured graphics", "DOPAZ bílá s barevnou grafikou"),
    "sebusfialovobila": ("sebusfialovobila", "SEBUS violet-white", "SEBUS fialovo-bílá"),
    "bdszlutomodra": ("bdszlutomodra", "BDS yellow-blue", "BDS žluto-modrá"),
    "zelena": ("zelena", "green", "zelená"),
    "znojmocervena": ("znojmocervena-sor", "Znojmo red", "Znojmo červená"),
    "vydosbilomodra": ("vydosbilomodra", "VYDOSbus white-blue", "VYDOSbus bílo-modrá"),
}


def fam(region, type_, name, like, liveries, note, model=None, rows=None, intro=None, role=BUS,
        copyright="vojtechzicha", sprite=None, **over):
    """like: the family (under vehicle-bus/) of the same type whose figures this one
    takes, so that swapping one for the other changes no capacity or speed;
    over: single fields that differ; rows: {colour: function returning the rows}
    for sheets that are not a box model of `model`"""
    if intro:
        over["intro_year"] = intro
    return dict(region=region, type=type_, name=name, like=like, liveries=liveries, note=note, model=model,
                rows=rows or {}, role=role, copyright=copyright, sprite=sprite, over=over)


FAMILIES = {
    # ------------------------------------------------------------ Iveco Crossway
    "idsjmk/crossway_le_line_12m": fam(JMK, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M",
        "pid/crossway_le_line_12m",
        [("idsjmk", "ČSAD Kyjov Bus, BDS-BUS, ZDS Psota, DOPAZ, SEBUS-bus, ČSAD Tišnov, Z-Group bus, ADOSA"),
         ("borszlutomodra", "BORS Břeclav"), ("psotabilozluta", "ZDS Psota"),
         ("kyjovbilomodra", "ČSAD Kyjov Bus"), ("dopazbarevna", "DOPAZ"), ("bdszlutomodra", "BDS"),
         ("zelena", "BDS-BUS")],
        "Iveco Crossway LE LINE 12M low-entry interurban, the biggest type of the kraj: 178\n"
        "buses in the IDS JMK scheme (2BS 7071, photos seznam-autobusu 330240 / 330241),\n"
        "29 of BORS Břeclav in yellow-blue (1BX 4075), 3 of ZDS Psota in white-yellow,\n"
        "3 green ones of BDS-BUS (5L1 5065), 2 of ČSAD Kyjov Bus in white-blue and one\n"
        "each of DOPAZ (1BF 0870) and Břežanská dopravní společnost (1BE 9994) in their\n"
        "own paint. The plain white ones are the VZ-IREDO object.", JCrosswayLE),
    "idsjmk/crossway_le_line_12m_np": fam(JMK, "Crossway_LE_Line_12M_NP", "Iveco Crossway LE LINE 12M NP",
        "pid/crossway_le_line_12m_np",
        [("idsjmk", "ČSAD Tišnov, ČSAD Kyjov Bus, ZDS Psota"), ("tisnovbilomodra", "ČSAD Tišnov")],
        "Iveco Crossway LE LINE 12M NP (CNG; engine_type diesel, no smoke), the long flat\n"
        "CNG fairing: 17 in the IDS JMK scheme, 6 of ČSAD Tišnov in white-blue (2BB 6474).",
        JCrosswayLENP),
    "idsjmk/crossway_le_line_12m_hybrid": fam(JMK, "Crossway_LE_Line_12M_Hybrid",
        "Iveco Crossway LE LINE 12M Hybrid", "pid/crossway_le_line_12m_hybrid",
        [("idsjmk", "ČSAD Tišnov")],
        "Iveco Crossway LE LINE 12M Hybrid, the battery box over the middle roof: 4 of ČSAD\n"
        "Tišnov (2BZ 0344 - 0346) in the IDS JMK scheme.", JCrosswayLEHybrid),
    "idsjmk/crossway_le_line_14_5m": fam(JMK, "Crossway_LE_Line_14_5M", "Iveco Crossway LE LINE 14,5M",
        "pid/crossway_le_line_14_5m",
        [("idsjmk", "ČSAD Hodonín"), ("psotabilozluta", "ZDS Psota")],
        "Iveco Crossway LE LINE 14,5M, three axles: 10 of ČSAD Hodonín on line 109 in the IDS\n"
        "JMK scheme, 6 of ZDS Psota on lines 108 / 815 / 816 in white-yellow (2BT 5697).",
        JCrosswayLE145),
    "idsjmk/crossway_le_line_10_8m": fam(JMK, "Crossway_LE_Line_10_8M", "Iveco Crossway LE LINE 10,8M",
        "pid/crossway_le_line_10_8m", [("idsjmk", "ČSAD Tišnov")],
        "Iveco Crossway LE LINE 10,8M low-entry: ČSAD Tišnov 2BS 7342 in the IDS JMK scheme.",
        JCrosswayLE108),
    "idsjmk/crossway_le_city_13m": fam(JMK, "Crossway_LE_City_13M", "Iveco Crossway LE CITY 13M",
        "pid/crossway_le_line_13m", [("bila", "BDS-BUS")],
        "Iveco Crossway LE CITY 13M on two axles, doors 2-2-0: 4 of BDS-BUS (7J2 7555,\n"
        "7J2 7480), white with small operator lettering, which is left out.", JCrosswayLECity13, speed=85),
    "idsjmk/crossway_line_12m": fam(JMK, "Crossway_Line_12M", "Iveco Crossway LINE 12M",
        "pid/crossway_line_12m",
        [("borszlutomodra", "BORS Břeclav"), ("kyjovbilomodra", "ČSAD Kyjov Bus")],
        "Iveco Crossway LINE 12M high-floor interurban: 5 of BORS Břeclav in yellow-blue, 3 of\n"
        "ČSAD Kyjov Bus in white-blue (9B2 0462).", JCrossway),
    "idsjmk/crossway_line_13m": fam(JMK, "Crossway_Line_13M", "Iveco Crossway LINE 13M",
        "pid/crossway_line_13m", [("psotabilozluta", "ZDS Psota")],
        "Iveco Crossway LINE 13M high-floor interurban, tag axle: one of ZDS Psota on line 817\n"
        "(register; the paint as on the operator's other buses).", JCrossway13),
    "idsjmk/crossway_pro_12m": fam(JMK, "Crossway_Pro_12M", "Iveco Crossway PRO 12M",
        "idol/crossway_pro_12m", [("adosabilohneda", "ADOSA")],
        "Iveco Crossway PRO 12M high-floor interurban: ADOSA 1BD 3913 (register; the paint as\n"
        "on the operator's SOR CN 12).", JCrosswayPro),
    # ------------------------------------------------------------ Setra
    "idsjmk/setra_s_515_le": fam(JMK, "Setra_S_515_LE", "Setra S 515 LE", "pid/setra_s_515_le",
        [("idsjmk", "ČSAD Ústí nad Orlicí")],
        "Setra S 515 LE: 47 of ČSAD Ústí nad Orlicí (Boskovice, 2024-2026) in the IDS JMK\n"
        "scheme (7E3 5028).", JSetra515),
    "idsjmk/setra_s_515_le_hybrid": fam(JMK, "Setra_S_515_LE_Hybrid", "Setra S 515 LE hybrid",
        "pid/setra_s_515_le", [("idsjmk", "ČSAD Ústí nad Orlicí, TRADO-BUS")],
        "Setra S 515 LE hybrid (48 V mild hybrid): 4 of ČSAD Ústí nad Orlicí and one of\n"
        "TRADO-BUS in the IDS JMK scheme. Drawn as the S 515 LE; the hybrid part doesn't show.",
        JSetra515),
    "idsjmk/setra_s_415_le_business": fam(JMK, "Setra_S_415_LE_business", "Setra S 415 LE business",
        "pid/setra_s_415_le_business", [("idsjmk", "ČSAD Ústí nad Orlicí")],
        "Setra S 415 LE business: 39 of ČSAD Ústí nad Orlicí in the IDS JMK scheme (6E8 1191).",
        JSetra415),
    "idsjmk/setra_s_418_le_business": fam(JMK, "Setra_S_418_LE_business", "Setra S 418 LE business",
        "pid/setra_s_418_le_business", [("idsjmk", "ČSAD Ústí nad Orlicí")],
        "Setra S 418 LE business, three axles: 5 of ČSAD Ústí nad Orlicí on lines 106 / 660 in\n"
        "the IDS JMK scheme.", JSetra418),
    # ------------------------------------------------------------ SOR
    "idsjmk/sor_cn_12": fam(JMK, "SOR_CN_12", "SOR CN 12", "pid/sor_cn_12",
        [("bila", "BDS-BUS, ČSAD Hodonín, Tourbus, Břežanská dopravní společnost"),
         ("adosabilohneda", "ADOSA"), ("psotabilozluta", "ZDS Psota"), ("sebusfialovobila", "SEBUS-bus")],
        "SOR CN 12 low-entry interurban: 33 plain white, 12 of ADOSA in white-brown (1BY 6390),\n"
        "2 of ZDS Psota in white-yellow, one of SEBUS-bus in violet-white (1BF 8998). The 62 in\n"
        "the IDS JMK scheme are the VZ-Brno object.", JSorCN12, intro=2004),
    "idsjmk/sor_cn_12_3": fam(JMK, "SOR_CN_12_3", "SOR CN 12,3", "pid/sor_cn_12_3",
        [("psotabilozluta", "ZDS Psota")],
        "SOR CN 12,3 low-entry interurban: ZDS Psota 2BB 3288 in white-yellow.", JSorCN12),
    "idsjmk/sor_cn_10_5": fam(JMK, "SOR_CN_10_5", "SOR CN 10,5", "pid/sor_cn_10_5",
        [("idsjmk", "ČSAD Tišnov, ČSAD Hodonín")],
        "SOR CN 10,5 low-entry interurban: 31 of ČSAD Tišnov (2BX 1045) and one of ČSAD\n"
        "Hodonín in the IDS JMK scheme.", JSorCN105),
    "idsjmk/sor_cn_9_5": fam(JMK, "SOR_CN_9_5", "SOR CN 9,5", "pid/sor_cn_9_5",
        [("idsjmk", "ČSAD Tišnov, BDS-BUS"), ("bila", "ČSAD Hodonín"), ("psotabilozluta", "ZDS Psota")],
        "SOR CN 9,5 low-entry interurban: 4 of ČSAD Tišnov and one of BDS-BUS in the IDS JMK\n"
        "scheme, 6 white ones of ČSAD Hodonín, ZDS Psota 1BP 7123 in white-yellow.", JSorCN95,
        intro=2007),
    "idsjmk/sor_icn_12": fam(JMK, "SOR_ICN_12", "SOR ICN 12", "pid/sor_icn_12",
        [("idsjmk", "BDS-BUS, ADOSA, ČSAD Tišnov, ČSAD Hodonín, Tourbus")],
        "SOR ICN 12 low-entry interurban: 16 of five operators in the IDS JMK scheme\n"
        "(3BF 5467).", JSorICN12),
    "idsjmk/sor_c_12": fam(JMK, "SOR_C_12", "SOR C 12", "odis/sor_c_12", [("bila", "ČSAD Hodonín")],
        "SOR C 12 high-floor interurban: 8 white ones of ČSAD Hodonín (1BS 1925 - 1930).", JSorC12,
        intro=2005),
    "idsjmk/sor_c_10_5": fam(JMK, "SOR_C_10_5", "SOR C 10,5", "pid/sor_c_10_5",
        [("tisnovbilomodra", "ČSAD Tišnov")],
        "SOR C 10,5 high-floor interurban: ČSAD Tišnov 1BA 9464 in white-blue.", JSorC105, intro=2005),
    "idsjmk/sor_c_9_5": fam(JMK, "SOR_C_9_5", "SOR C 9,5", "pid/sor_c_9_5", [("bila", "ČSAD Hodonín")],
        "SOR C 9,5 high-floor interurban: ČSAD Hodonín 1BS 1902, white.", JSorC95, intro=2005),
    "idsjmk/sor_cg_12": fam(JMK, "SOR_CG_12", "SOR CG 12", "odis/sor_c_12",
        [("tisnovbilomodra", "ČSAD Tišnov")],
        "SOR CG 12, the high-floor C 12 on CNG (engine_type diesel, no smoke) with the tall\n"
        "tank hump over the front half: ČSAD Tišnov 1BA 9463 in white-blue.", JSorCG12, intro=2011,
        weight=12, power=228, cost=640000, smoke=None),
    # ------------------------------------------------------------ MHD Vyškov
    "mhd-vyskov/crossway_le_line_12m": fam(VYSKOV, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M",
        "pid/crossway_le_line_12m", [("vydosbilomodra", "ČD Bus")],
        "Iveco Crossway LE LINE 12M low-entry. MHD Vyškov (lines 741 / 743): 3 of ČD Bus\n"
        "in the VYDOSbus paint, white with the blue ribbon (2BD 4138).", JCrosswayLE),
    # ------------------------------------------------------------ MHD Znojmo
    "mhd-znojmo/sor_bng_10_5": fam(ZNOJMO, "SOR_BNG_10_5", "SOR BNG 10,5", "mhd-havirov/sor_bng_10_5",
        [("znojmocervena", "ZDS Psota")],
        "SOR BNG 10,5 low-entry city bus on CNG, doors 1-2-1: ZDS Psota 121 (1BS 6684), red with\n"
        "the white tank fairing; line 825 in 2026.", JSorBNG105),
    "mhd-znojmo/sor_bn_9_5": fam(ZNOJMO, "SOR_BN_9_5", "SOR BN 9,5", "praha/sor_bn_9_5",
        [("znojmocervena", "ZDS Psota")],
        "SOR BN 9,5 low-entry city bus: ZDS Psota 1BS 6521, red; line 825 in 2026.", JSorBN95),
}


def family_fields(f):
    """the figures of the same type's existing family, with this one's own"""
    import yaml
    with open(os.path.join(REPO, "vehicle-bus", *f["like"].split("/"), "family.yaml"), encoding="utf-8") as fh:
        flds = dict(yaml.safe_load(fh)["vehicles"][0]["fields"])
    for k, v in f["over"].items():
        if v is None:
            flds.pop(k, None)
        else:
            flds[k] = v
    return flds


def yaml_text(key, f):
    agency, en, cs, _ = f["region"]
    m = f["model"]
    lines = [
        f"agency: {agency}",
        f'type: "{f["type"]}"',
        "# Sprites carry their own lane placement (body footprint on the median of",
        "# native pak128.cs 12 m buses), so no extra shift.",
        "image_offset: [0, 0]",
        "# Windows light up at night only while passengers are aboard.",
        "windows_lit_when_loaded: true",
        f"copyright: {f['copyright']}",
        "",
        "display:",
        f'  agency_en: "{en}"',
        f'  agency_cs: "{cs}"',
        f'  family_en: "{f["name"]}"',
        f'  family_cs: "{f["name"]}"',
        "",
    ]
    lines += ["# " + ln for ln in f["note"].split("\n")]
    if f["sprite"]:
        lines += ["# " + ln for ln in ("Sprite: " + f["sprite"]).split("\n")]
    else:
        base = next(b for b in m.__mro__[1:] if b is not Jmk and b.__module__ != "builtins")
        lines += [f"# Sprite: original box-model render (vojtechzicha), body {base.__name__} of",
                  f"# tools/busrender/{base.__module__.replace('__main__', 'idsjmk')}.py; regenerate with "
                  "tools/busrender/idsjmk.py."]
    lines += [
        f"# Figures as vehicle-bus/{f['like']}.",
        "# Generated by tools/busrender/idsjmk.py --yaml.",
        "",
        "vehicles:",
        f'  - id: "{f["type"]}"',
        f'    display_id: "{f["name"]}"',
        f'    role_en: "{f["role"][0]}"',
        f'    role_cs: "{f["role"][1]}"',
        "    row: 0",
        "    prev: []",
        "    next: []",
        "    fields:",
    ]
    lines += [f"      {k}: {v}" for k, v in family_fields(f).items()]
    lines += ["", "liveries:"]
    for slug, ops in f["liveries"]:
        _, len_, lcs = LIVERY[slug]
        lines += [f"  - color: {slug}", f'    name_en: "{len_} · {ops}"', f'    name_cs: "{lcs} · {ops}"']
    return "\n".join(lines) + "\n"


def make(key):
    """render every livery of one family; returns its rows for the preview"""
    f = FAMILIES[key]
    d = os.path.join(REPO, f["region"][3], key.split("/")[-1], "sprites")
    os.makedirs(d, exist_ok=True)
    rows_all = []
    for slug, _ in f["liveries"]:
        rows = f["rows"][slug]() if slug in f["rows"] else [row_for(f["model"], LIVERY[slug][0])]
        save_rows(rows, os.path.join(d, f"{slug}.png"))
        rows_all += rows
    return key, rows_all


def main(argv):
    def opt(name, default=None):
        if name not in argv:
            return default
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return v
    prev, jobs = opt("--preview"), int(opt("--jobs", 6))
    do_yaml = "--yaml" in argv
    names = [a for a in argv if a != "--yaml"]
    keys = [k for k in FAMILIES if not names or k in names or k.split("/")[-1] in names]
    if prev:
        os.makedirs(prev, exist_ok=True)
    with ProcessPoolExecutor(max(1, min(jobs, len(keys) or 1))) as ex:
        for key, rows in ex.map(make, keys):
            f = FAMILIES[key]
            if do_yaml:
                with open(os.path.join(REPO, f["region"][3], key.split("/")[-1], "family.yaml"), "w",
                          encoding="utf-8", newline="\n") as fh:
                    fh.write(yaml_text(key, f))
            print("wrote", key, [s for s, _ in f["liveries"]])
            if prev:
                preview(rows, os.path.join(prev, f"{key.replace('/', '-')}.png"), z=4)


if __name__ == "__main__":
    main(sys.argv[1:])

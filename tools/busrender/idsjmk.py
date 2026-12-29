"""Jihomoravský kraj (IDS JMK) regional buses and the town buses of Znojmo and
Vyškov: render the sprite sheets and write the family.yaml of every family.

    python tools/busrender/idsjmk.py [family ...] [--yaml] [--preview DIR] [--jobs N]

Packaging (as VZ-IREDO / VZ-ODIS): one object per type x livery shared by every
operator that runs it; the operator appears only in the livery display name.

    idsjmk/        agency IDSJMK     -> VZ-IDSJMK-bus      regional buses
    mhd-znojmo/    agency MHDZnojmo  -> VZ-MHDZnojmo-bus   MHD Znojmo (AKV bus, ZDS Psota)
    mhd-vyskov/    agency MHDVyskov  -> VZ-MHDVyskov-bus   MHD Vyškov (VYDOSbus)

The coaches of the long-distance lines (jmk_coaches.py) go into the pak of their
operator's kraj, as VZ-ODIS and VZ-VDV do:
    idsok/         agency IDSOK      -> VZ-IDSOK-bus       Olomoucký kraj, coaches and
                                                           the regional types no pak had
    mhd-zabreh/    agency MHDZabreh  -> VZ-MHDZabreh-bus   MHD Zábřeh
    mhd-hranice/   agency MHDHranice -> VZ-MHDHranice-bus  MHD Hranice, the Irisbus
    flixbus/       agency FlixBus    -> VZ-FlixBus-bus     FlixBus coaches of any partner
    idzk/          agency IDZK       -> VZ-IDZK-bus        Zlínský kraj
    regiojet/      agency RegioJet   -> VZ-RegioJet-bus    STUDENT AGENCY's vans
    cd-bus/        agency CDBus      -> VZ-CDBus-bus       ČD Bus, whose replacement
                                                           services run in every kraj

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

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import iredo_models as M                                                # noqa: E402
import iredo_coachmodels as CM                                          # noqa: E402
import odis as O                                                        # noqa: E402
import pid as P                                                         # noqa: E402
import regions as R                                                     # noqa: E402
import odis_town as T                                                   # noqa: E402
import khk_town as K                                                    # noqa: E402
import khk_small as KS                                                  # noqa: E402
import sor_town as ST                                                   # noqa: E402
import praha_man as PM                                                  # noqa: E402
import praha_busair as BA                                               # noqa: E402
import jmk_coaches as JC
import pak_coaches as PC                                                # noqa: E402
import plk as PK                                                        # noqa: E402  (Plzeňský kraj)
import kvkraj as KV                                                     # noqa: E402  (Karlovarský kraj)
import lbkraj as LK                 # noqa: E402  (Liberecký kraj)
import zlk as Z                                                         # noqa: E402  (its paints)
import praha_small as PS                                                # noqa: E402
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


class BorsTown(BorsJmk):
    """BORS on the Břeclav town buses: amber, the blue band under the windows from
    behind the front axle and round the rear, the blue bumper under the amber front
    (Citywide II 2BI 9571, photos 318614, 331218, 414932)"""
    slug = "bors-breclav"

    def side(self, bus, x, k, right):
        if x < bus.axles[0] + 0.55:
            return None
        return self.BLUE if k == bus.R_BAND0 - 1 else None

    def front(self, bus, v, k):
        return self.BLUE if k <= 2 and not lamp_or_plate(bus, v, k) else None

    def rear(self, bus, v, k):
        return self.BLUE if k == bus.R_BAND0 - 1 or (k <= bus.SKIRT and abs(v) >= 0.28) else None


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


class CdBus(Paint):
    """ČD Bus white-blue: the buses taken over from VYDOS BUS in August 2022 keep its
    light-blue ribbon and wear ČDBus lettering. The ribbon rises from the headlamp to
    the windows over the front wheel, again from the skirt behind that wheel to a
    zigzag at the rear axle, and runs on under the windows round the rear. Crossway LE
    12,8M 7B5 3457 (photo 427503), LE 12M 9B5 5077 (vhdfoto 30515), SOR C 12 9B5 6033
    (416635, vhdfoto 26588)."""
    slug = "cdbusbilomodra"
    SKY = (0x3E, 0x9C, 0xDC)
    NAVY = (0x24, 0x34, 0x74)
    LOGO = ("ss.nn.nn", "ss.nnnnn")
    CELL = 0.27

    def side(self, bus, x, k, right):
        b0 = sill(bus, x)
        a0, a1 = bus.axles[0], bus.axles[-1]
        lo, hi = bus.SKIRT, b0 - 1
        # the lettering behind the front wheel, reading left to right on both sides
        r = hi - k
        if 0 <= r < 2:
            i = int(np.floor((x - a0 - 1.15) / self.CELL))
            if 0 <= i < len(self.LOGO[r]):
                ch = self.LOGO[r][len(self.LOGO[r]) - 1 - i if right else i]
                if ch != ".":
                    return self.NAVY if ch == "n" else self.SKY
        if x < a0 + 0.45:                                    # up from the headlamp
            return self.SKY if k == lo + 1 + int(round((hi - lo - 1) * x / (a0 + 0.45))) else None
        z0, z1 = a1 - 1.45, a1 + 0.80
        if a0 + 0.90 <= x < z0:                              # up from the skirt
            t = (x - a0 - 0.90) / (z0 - a0 - 0.90)
            return self.SKY if k == lo + int((hi - lo) * t) else None
        if z0 <= x < z1 and k in (hi, hi - 1):               # the zigzag
            return self.SKY if (int((x - z0) / self.CELL) + 2 * (hi - k)) % 4 else None
        return self.SKY if x >= z1 and k == hi else None

    def front(self, bus, v, k):
        if k == 4 and 0.58 <= v < 1.00:
            return self.NAVY
        return self.SKY if k == 3 and abs(v) > bus.W2 - 0.26 else None

    def rear(self, bus, v, k):
        return self.SKY if k == bus.REAR_GLASS[0] - 2 else None


for _lv in (Bila, IdsJmk, BorsJmk, BorsTown, CdBus, Psota, Adosa, Tisnov, Kyjov, Dopaz, Sebus, BdsYellow, Zelena, ZnojmoRed,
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


# ---------------------------------------------------------------- new coach bodies
class ScaniaCitywide2LF115(Jmk, CM.ScaniaCW2Face, CM.CoachBus):
    """Scania Citywide II LF 11,5M CNG: low floor, doors 2-2-2, the black glazing up
    to the roof edge, the CNG hump over the front half with black sides and the top
    in body colour, a low box over the rear. BORS 2BI 9571 is named Orchidej and
    wears an orchid on its middle door (photos 318614, 331218, 414932)."""
    real_len = 11.5
    axles = (2.72, 8.20)
    R_TOP = 12
    R_BAND0 = 5
    BAND = ((0.0, 11.5, 5, 12),)
    DOORS = ((0.32, 1.52, "le"), (4.75, 5.95, "le"), (9.05, 10.25, "le"))
    REAR_GLASS = (7, 10)
    GLASS_HI_ROWS = 2
    LAMP_ROW = 3
    AC = None
    FAIRING = (1.60, 6.60, 0.24, 0.40)
    REAR_AC = (8.60, 10.60, 0.18)
    ENGINE_GRILLE = False
    ORCHID = ("GPPG", "PWPG", "GPPP", "GGPG", "GPGG", "PPPG", "GPWP", "GGPG", "GGGG", "GPGG")

    def front_face(self, v, av, k, d):
        if k == 4 and av < self.W2 - 0.07:
            return Sh(M.CHROME) if av < 0.30 else Sh(self.lv.body)      # SCANIA on the body colour
        return super().front_face(v, av, k, d)

    def fairing(self, face, u, v, z):
        return self.lv.ac if face == "+z" else BLACK

    def roof(self, u, v):
        return BLACK if 0.15 < self.X(u) < 1.35 and abs(v) < 0.85 else super().roof(u, v)

    def door(self, x, k):
        c = super().door(x, k)
        d0, d1 = self.DOORS[1][:2]
        if c in (M.GLASS, M.GLASS_HI) and d0 <= x < d1:
            row = self.ORCHID[k % len(self.ORCHID)]
            return Sh({"G": (0x62, 0x9C, 0x46), "P": (0xD6, 0x48, 0x96), "W": (0xF0, 0xC4, 0xDC)}[
                row[min(3, int((x - d0) / (d1 - d0) * 4))]])
        return c

    def pillars(self, right):
        if right:
            return (2.62, 4.60, 7.40, 8.85)
        return (2.62, 4.20, 5.80, 7.40, 9.00, 10.40)

    def seams(self, right):
        return (4.0, 6.9) if right else (4.0, 5.6, 6.9, 9.6)


class CrosswayLECity108Zabreh(M.CrosswayLECity108):
    """Iveco Crossway LE CITY 10,8M with a single rear door, 2-2-1 (MHD Zábřeh)"""
    DOORS = ((0.32, 1.32, "le"), (4.40, 5.60, "le"), (8.85, 9.60, "le"))


class IrisbusLE128Regio(M.IrisbusCrosswayLE128):
    """Irisbus Crossway LE 12,8M interurban, doors 1-2-0 (ČD Bus, ex VYDOS BUS)"""
    DOORS = ((0.32, 1.10, "le"), (5.10, 6.30, "le"))

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 6.85, 8.35, 9.85, 11.35)
        return super().pillars(right)


class IrisbusLE12Regio(M.IrisbusCrosswayLE):
    """Irisbus Crossway LE 12M interurban, doors 1-2-0"""
    DOORS = ((0.32, 1.10, "le"), (5.10, 6.30, "le"))


class InterlinkFace:
    """Scania Interlink LD front: the tall windscreen with the display behind
    its top, the body-colour panel with the SCANIA letters between the lamps,
    the livery's bumper"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return M.LED if av < 0.95 else BLACK
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return M.SCREEN_HI if k == top - 2 else M.SCREEN
        if k == 4:
            return BLACK
        if k == 3 and av > self.W2 - 0.45:
            return M.HEAD
        if k == 2 and av < 0.45:
            return Sh(M.CHROME)                           # the SCANIA letters
        if k in (2, 3):
            return Sh(self.lv.body) if av < 0.85 else Sh(d if d is not None else self.lv.body)
        if k == 1 and av < 0.28:
            return M.PLATE
        return Sh(self.lv.bumper or self.lv.seam)


class ScaniaInterlink147(InterlinkFace, CM.CoachBus):
    """Scania Interlink LD 14,7M: high floor, three axles (tag axle), doors
    1-2-0 with the double middle door ahead of the drive axle, high window line,
    the A/C over the rear third (photos of 1BJ 0981)"""
    real_len = 14.7
    axles = (2.75, 10.05, 11.45)
    R_TOP = 13
    R_BAND0 = 7
    BAND = ((0.0, 14.7, 7, 13),)
    DOORS = ((0.30, 1.25, "hf"), (7.60, 8.80, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (8, 11)
    AC = (8.6, 11.8)
    AC_H = 0.20
    HATCHES = (3.6, 13.0)
    GLASS_HI_ROWS = 2

    def pillars(self, right):
        if right:
            return (2.45, 4.10, 5.75, 7.40, 10.20, 11.80, 13.30)
        return (2.45, 4.10, 5.75, 7.40, 9.05, 10.70, 12.30, 13.60)

    def markers(self):
        return (1.9, 4.6, 7.2, 9.0, self.real_len - 0.45)

    def seams(self, right):
        return (4.4, 6.0) if right else (4.4, 6.0, 7.6, 9.0)


class LionsRegioL(BA.LionsRegio):
    """MAN Lion's Regio L (ÜL 364): the 12.25 m Regio of praha_busair.py stretched
    to 13.9 m with a tag axle, doors 1-2-0, the black dome over the cab running
    back over the front of the roof, wheel covers in body colour"""
    real_len = 13.9
    axles = (2.78, 9.35, 10.80)
    BAND = ((0.0, 13.9, 7, 12),)
    DOORS = ((0.30, 1.25, "hf"), (6.95, 8.15, "hf"))
    AC = (2.2, 5.2)
    AC_H = 0.20
    HATCHES = (6.8, 11.0)
    HUB_COVER = True

    def pillars(self, right):
        if right:
            return (3.60, 5.70, 9.60, 11.60)
        return (3.60, 5.70, 7.80, 9.90, 11.90)

    def seams(self, right):
        return (4.40, 5.90, 12.2) if right else (4.40, 5.90, 7.40, 12.2)

    def roof(self, u, v):
        return BLACK if self.X(u) < 1.05 else super().roof(u, v)


class TourbusBlue(Paint):
    """Tourbus metallic light blue: body, roof and bumpers. MAN Lion's Regio L
    1BT 5781, 1BT 3762."""
    slug = "tourbusmodra"
    body = (0x4F, 0xA3, 0xC6)
    roof = (0x62, 0xB2, 0xD2)
    ac = (0x62, 0xB2, 0xD2)
    seam = (0x3E, 0x86, 0xA6)


class ZnojmoStripe(Paint):
    """MHD Znojmo red with the white stripe: red roof edge and lower body, a
    white band under the black glazing, the white rear panel over red. Isuzu
    NOVO Citi Life 5K1 3463, Conecto LF II 5K1 2682 (the SOR BN 8,5 by the
    register's words)."""
    slug = "znojmocervena-pruh"
    body = ZnojmoRed.body
    roof = ZnojmoRed.roof
    seam = ZnojmoRed.seam

    def side(self, bus, x, k, right):
        return WHITE if k == sill(bus, x) - 1 else None

    def front(self, bus, v, k):
        return WHITE if k == 3 else None

    def rear(self, bus, v, k):
        return WHITE if bus.SKIRT + 1 < k < bus.REAR_GLASS[0] - 1 else None


for _lv in (TourbusBlue, ZnojmoStripe):
    M.LIVERIES[_lv.slug] = _lv

JInterlink = body("JInterlink", ScaniaInterlink147)
JRegioL = body("JRegioL", LionsRegioL)
JSorBN85 = body("JSorBN85", M.SorBN85)
JSorCNG12 = body("JSorCNG12", O.OSorCNG12)


# ---------------------------------------------------------------- MAN (praha_man.py)
class JmkMan:
    """mixin for the new-generation MAN bodies in the IDS JMK scheme ("J"): the
    white cab pillars, the white line under the black face over the grey bumper,
    the white rear over grey, the red strip along the roof edge and a light
    roof (photos of 7J3 4351)"""

    def c(self, pal, face):
        return super().c(PM.AC_J if pal is PM.AC_B else pal, face)   # the hybrid module

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        if self.SKIRT <= h < self.SKIRT + ph or c == self.c(PM.GREY, face):
            return self.c(PM.WHITE if h >= 0.72 else PM.GREY_J, face)
        return c

    def rear(self, face, v, h, pv, ph):
        c = super().rear(face, v, h, pv, ph)
        if h >= self.H - ph:
            return self.c(PM.RED_J, face)
        if self.SKIRT <= h < self.SKIRT + ph:
            return self.c(PM.GREY_J_SK, face)
        if c == self.c(PM.GREY, face):
            return self.c(PM.WHITE if h >= 0.72 else PM.GREY_J, face)
        return c

    def front_corner(self, face, u, h, pu, ph, right):
        if h >= self.band_top(u, right):
            return self.c(PM.RED_J, face)
        return super().front_corner(face, u, h, pu, ph, right) if h >= 0.86 else None

    def rear_corner(self, face, u, h, pu, ph, right):
        if h >= self.band_top(u, right):
            return self.c(PM.RED_J, face)
        return super().rear_corner(face, u, h, pu, ph, right) if h >= 0.86 else None


class JIntercityLE(JmkMan, PM.IntercityLE):
    """MAN Lion's Intercity LE 12 (LEÜ 330 / 360)"""


class JIntercityLEHybrid(JmkMan, PM.IntercityLE):
    """the EfficientHybrid: the ultracapacitor module behind the A/C"""

    def extra_parts(self):
        return [dict(kind="hybrid", u0=7.45, u1=9.55, inset=0.45, h0=0.0, h1=0.35)]


class JLionsCityLE(PM.OldGen):
    """MAN EL 293 Lion's City LE: the old-generation Lion's City body with two
    double doors (2-2-0) and the A/C over the front half (photos of 6J9 5212)"""
    doors_r = [(0.25, 1.50), (5.55, 6.85)]
    posts_r = [2.90, 4.25, 8.10, 9.65, 10.95]
    ac = (2.00, 5.00)
    hatches = [(6.30, 6.85), (9.40, 9.95)]


class WhiteMan(PM.Hybrid):
    """the Lion's City 12C EfficientHybrid all white with green displays (3BS 6247)"""
    reds = []
    disp = PM.LIME

    def c(self, pal, face):
        white = {id(p) for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A)}
        return super().c(PM.WHITE if id(pal) in white else pal, face)


class CitaroO530(PM.OldGen):
    """Mercedes-Benz Citaro O 530 (first generation, facelift) on the
    old-generation box: 11.95 m, wheelbase 5.85 m, doors 2-2-2, the deep
    windscreen with the display behind it, a white front with the star and the
    lamps low at its corners, the engine tower at the rear left, plain white
    (2B5 6700)"""
    L = 11.95
    axles = [2.70, 8.55]
    doors_r = [(0.25, 1.50), (5.40, 6.70), (9.20, 10.45)]
    ac = (3.20, 5.60)
    disp = PM.LIME

    def c(self, pal, face):
        white = {id(p): PM.WHITE for p in (PM.GREY, PM.GREY_SK, PM.RED_J, PM.GREY_J, PM.GREY_J_SK, PM.ROOF_J)}
        return super().c(white.get(id(pal), pal), face)

    def front(self, face, v, h, pv, ph):
        W = self.W
        c = super().front(face, v, h, pv, ph)
        if 0.52 <= h < 0.52 + ph and 0.60 <= v < W - 0.60:
            return self.c(PM.WHITE, face)                  # no grille strip
        if 0.80 <= h < 0.80 + ph and abs(v - W / 2) < 0.16:
            return PM.rgb(PM.SEAM)                         # the star
        return c


MAN_GREY = dict(grey_top=0.95)      # the grey lower body two rows deep


def man_rows(cls, livery="J", variant=None):
    def build():
        row = PM.build_row(cls, livery, variant, label=cls.__name__)
        return [[np.array(t)[:, :, :3].copy() for t in row]]
    return build


# ---------------------------------------------------------------- repainted sheets
L12 = [[11.5, 12.0, 12.5]]
GREEN_DISP = (0xF0A018, 0xF7A21B, 0xECEEE4)
LAMP_GLASS = set(T.CW_ALLOW)         # specials Lubak91's Citywide uses for lamp glass


def z_light(displays):
    """light neutrals (the white body) and small orange marks; the 3ČSAD green as
    a zone of its own, so that it is not shaded as dark white; the sheet's
    display colours are no paint"""
    def zone(c):
        if T.hexc(c) in T.H.SPECIAL or T.hexc(c) in displays:
            return None
        if T.neutral(c, 0xB0, tol=18) or T.hexc(c) == 0xF55F1B:
            return "white"
        if c[1] > c[0] + 0x30 and c[1] > c[2] + 0x20:
            return "green"
        return None
    return zone


def chain(*fs):
    """decals() applied one after the other"""
    def draw(o, paint, geo, d, r):
        for f in fs:
            o = f(o, paint, geo, d, r)
        return o
    return draw


def area(colour, z0, z1, faces=("right", "left", "front", "rear"), f0=0.0, f1=1.0, s=None):
    """decals(): `colour` on the painted pixels of `faces` between the heights z0..z1
    (m), on the sides between the body fractions f0..f1; shaded like the white
    it replaces"""
    ids = {K.FACE_ID[f] for f in faces}
    sides = {K.FACE_ID["right"], K.FACE_ID["left"]}

    def draw(o, paint, geo, d, r):
        o = o.copy()
        for y, x in zip(*np.where(paint)):
            f = int(geo["face"][y, x])
            if f not in ids or not z0 <= float(geo["z"][y, x]) < z1:
                continue
            if f in sides and not f0 <= float(geo["frac"][y, x]) < f1:
                continue
            k = max(0.55, min(1.12, T.lum(o[y, x]) / T.lum(WHITE)))
            o[y, x] = T.scaled(colour, k)
        return o
    return draw


def under_windows(colours, f0=0.0, f1=1.0):
    """decals(): one row per colour right under the window band of both sides"""
    def draw(o, paint, geo, d, r):
        if d not in T.SIDE:
            return o
        panel = T.lower_panel(o, paint, geo, d)
        o = o.copy()
        for x, (y, face, f) in panel.items():
            if face in (4, 5) and f0 <= f < f1:
                for i, c in enumerate(colours):
                    T.put(o, paint, x, y + i, c)
        return o
    return draw


def fill(colour, lo=0x78, zmin=0.75):
    """decals(): the light neutral pixels the zone map left out (soft edges of
    Lubak91's sheets, light pixels over the wheel arches) in `colour`; below zmin
    only the wheels are light, they stay"""
    def draw(o, paint, geo, d, r):
        o = o.copy()
        for y, x in zip(*np.where(~T.is_bg(o))):
            c = tuple(int(v) for v in o[y, x])
            if T.hexc(c) in T.H.SPECIAL - LAMP_GLASS or not T.neutral(c, lo, tol=32):
                continue
            if geo["face"][y, x] != 1 and float(geo["z"][y, x]) < zmin:
                if T.hexc(c) in LAMP_GLASS:
                    o[y, x] = (c[0], c[1], c[2] - 1)         # the plain colour next to the special
                continue
            o[y, x] = T.scaled(colour, max(0.60, min(1.08, T.lum(c) / 226.0)))
        return o
    return draw


def bonnet(colour):
    """decals(): a van front that sticks out of the fitted box counts as roof
    (top_mask); its lower half goes back to `colour`"""
    def draw(o, paint, geo, d, r):
        o = o.copy()
        ys = np.where((~T.is_bg(o)).any(axis=1))[0]
        mid = (ys.min() + ys.max()) / 2 if len(ys) else 0
        for y, x in zip(*np.where(paint)):
            if d in T.SIDE and not geo["face"][:, x].any() and y > mid - 4:
                o[y, x] = colour
        return o
    return draw


def green_red_displays(o, paint, geo, d, r):
    """VTPsim's Conecto has its displays in the tail-lamp red: green, except the
    lamps low on the body"""
    o = o.copy()
    for y, x in zip(*np.where((o == np.array((0xFF, 0x21, 0x1D))).all(axis=2))):
        if float(geo["z"][y, x]) > 2.0:
            o[y, x] = LEDG
    return o


def sheet(src, side, roof, decals=None, Ls=L12, pods=None, pod_cols=None, displays=GREEN_DISP):
    """a repo sheet repainted: its white (and green) body in `side`, its roof in
    `roof`, then the decals; its `displays` colours turn green"""
    def build():
        rows = src() if callable(src) else T.load_rows(src)
        return T.repaint(rows, z_light(displays), {"white": (side, roof), "green": (side, roof)}, Ls, decals, pods, pod_cols,
                         T.disp(LEDG, frm=displays))
    return build


CONECTO = "vehicle-bus/mhd-kolin/conecto_lf/sprites/bila.png"
CITYWIDE_LF = "vehicle-bus/mhd-frydek-mistek/scania_citywide_lf_12m_cng/sprites/3csadbilozelena.png"
ZRED, ZROOF = ZnojmoRed.body, ZnojmoRed.roof
WHITE_POD = ((0xEC, 0xEC, 0xEA), (0xF4, 0xF4, 0xF2))
PMDP_RED, PMDP_CRIMSON = ST.PMDP_RED, ST.PMDP_CRIMSON
DSZO_YEL, DSZO_ROOF, DSZO_BLUE = (0xF6, 0xA6, 0x1C), (0xFA, 0xB4, 0x34), (0x1C, 0x50, 0xB4)   # as sor_town.py


L15 = [[13.5, 14.5, 15.5]]


def citywide_suburban_15m():
    """the three-axle Citywide Suburban LE 15M in plain white, amber displays"""
    rows = P.scania_port("CZ-ODIS-ScaniaCitywideLE15M_Suburban-Green", L15)()
    white = (WHITE, (0xEE, 0xEE, 0xEC))
    return T.repaint(rows, z_light(()), {"white": white, "green": white}, L15, None, None, None,
                     T.disp(M.LED, frm=(T.LEDW,)))


def citywide_suburban():
    rows, _ = T.port_native("CZ-ODIS-ScaniaCitywideLE128M_Suburban-Green", L12[0], LEDG, T.CSAD_GREEN)
    return O.strip_marks(rows, L12)


class RZnojmo(KS.RLivery):
    """the ZnojmoStripe paint on VTPsim's NovoCiti (khk_small.repaint): the black
    glasshouse up to the red roof edge, the white band under it, two rows deep
    behind the rear wheel, the red lower body, the white mask line over the red
    bumper, the white rear panel"""
    body = WHITE
    roof = ZROOF
    pod = (0xEC, 0xEC, 0xEA)
    sticker = False

    def side(self, px):
        if px.rk < 1:
            return ZRED if int(round(px.h * px.H)) == 0 else BLACK
        return WHITE if px.rk == 1 or (px.u > 0.90 and px.rk <= 2) else ZRED

    def front(self, px):
        return ZRED if px.h >= 0.80 or px.h < 0.08 else None

    def rear(self, px):
        return ZRED if px.h >= 0.80 or px.h < 0.08 else None


class RPmdp(RZnojmo):
    """PMDP Plzeň on the NovoCiti: as on its SOR NB 12, the crimson roof edge, the white band under the windows, the red lower
    body (register's words "červeno-bílá", no photo of 643, 644 or 658 seen)"""
    roof = (0xF2, 0xF2, 0xF0)

    def side(self, px):
        if px.rk < 1:
            return PMDP_CRIMSON if int(round(px.h * px.H)) == 0 else BLACK
        return WHITE if px.rk == 1 else PMDP_RED

    def front(self, px):
        return PMDP_RED if px.h >= 0.80 else None

    def rear(self, px):
        return PMDP_RED if px.h >= 0.80 else None


def novociti(paint=None):
    tiles = KS.repaint(KS.load_row(KS.NOVO_BASE), KS.NOVO_SPEC, paint or RZnojmo(), sticker=False)
    out = []
    for t in tiles:
        t = t.copy()
        for frm in GREEN_DISP:
            t[(t == np.array((frm >> 16, frm >> 8 & 255, frm & 255))).all(axis=2)] = LEDG
        out.append(t)
    return [out]


def town_rows(spec, palette):
    """a sor_town.py body in a palette of this module (JMK_TOWNS)"""
    def build():
        ST.TOWNS.setdefault("jmk_" + palette, JMK_TOWNS[palette])
        return T.town_rows(spec, "jmk_" + palette)()
    return build


def tisnov_lines(v, p, u, right):
    """the light blue line over the dark blue one under the windows, from behind
    the front axle to the rear corner"""
    if u < v.M(3.6) or u > v.U[-1] - 0.35:
        return None
    return {0: Tisnov.LIGHT, 1: Tisnov.DARK}.get(ST.lower_row(v, p))


JMK_TOWNS = {
    "tisnov": dict(body=WHITE, roof=(0xEE, 0xEE, 0xEC), lower=WHITE, disp=LEDG, decal=tisnov_lines,
                   front=dict(bumper=WHITE, mask=WHITE), rear=dict(bumper=WHITE, panel=WHITE, upper=WHITE)),
    "bila": dict(body=WHITE, roof=(0xEE, 0xEE, 0xEC), lower=WHITE, disp=LEDG,
                 front=dict(bumper=WHITE, mask=WHITE), rear=dict(bumper=WHITE, panel=WHITE, upper=WHITE)),
    # BORS on the SOR NSG 12: the amber body and roof over the blue lower body
    # and bumpers, as on the operator's other buses (no photo of 2BU 5300)
    "bors": dict(body=BorsJmk.AMBER, roof=BorsJmk.AMBER, pod=BorsJmk.AMBER, lower=BorsJmk.AMBER,
                 skirt=(0.50, BorsJmk.BLUE), disp=LEDG,
                 front=dict(bumper=BorsJmk.BLUE, chin=BorsJmk.AMBER, mask=BLACK, corner=BorsJmk.AMBER,
                            trim=BorsJmk.AMBER),
                 rear=dict(bumper=BorsJmk.BLUE, panel=BorsJmk.AMBER, upper=BLACK)),
}


# ====================================================================== families
JMK = ("IDSJMK", "IDS JMK", "IDS JMK", "vehicle-bus/idsjmk")
ZNOJMO = ("MHDZnojmo", "MHD Znojmo", "MHD Znojmo", "vehicle-bus/mhd-znojmo")
VYSKOV = ("MHDVyskov", "MHD Vyškov", "MHD Vyškov", "vehicle-bus/mhd-vyskov")
IDSOK = ("IDSOK", "IDSOK", "IDSOK", "vehicle-bus/idsok")
IDZK = ("IDZK", "IDZK", "IDZK", "vehicle-bus/idzk")
REGIOJET = ("RegioJet", "RegioJet", "RegioJet", "vehicle-bus/regiojet")
ZABREH = ("MHDZabreh", "MHD Zábřeh", "MHD Zábřeh", "vehicle-bus/mhd-zabreh")
HRANICE = ("MHDHranice", "MHD Hranice", "MHD Hranice", "vehicle-bus/mhd-hranice")
FLIXBUS = ("FlixBus", "FlixBus", "FlixBus", "vehicle-bus/flixbus")
DSZO = ("DSZO", "DSZO", "DSZO", "vehicle-bus/dszo")
VSETIN = ("MHDVsetin", "MHD Vsetín", "MHD Vsetín", "vehicle-bus/mhd-vsetin")
VALMEZ = ("MHDValasskeMezirici", "MHD Valašské Meziříčí", "MHD Valašské Meziříčí", "vehicle-bus/mhd-valasske-mezirici")
UHRADISTE = ("MHDUherskeHradiste", "MHD Uherské Hradiště", "MHD Uherské Hradiště", "vehicle-bus/mhd-uherske-hradiste")
KROMERIZ = ("MHDKromeriz", "MHD Kroměříž", "MHD Kroměříž", "vehicle-bus/mhd-kromeriz")
IREDO = ("IREDO", "IREDO", "IREDO", "vehicle-bus/iredo")
PRAHA = ("Praha", "Praha", "Praha", "vehicle-bus/praha")
IDOL = ("IDOL", "IDOL", "IDOL", "vehicle-bus/idol")
IDPK = ("IDPK", "IDPK", "IDPK", "vehicle-bus/idpk")
IDOK = ("IDOK", "IDOK", "IDOK", "vehicle-bus/idok")
PMDP = ("PMDP", "PMDP", "PMDP", "vehicle-bus/pmdp")
CDBUS = ("CDBus", "ČD Bus", "ČD Bus", "vehicle-bus/cd-bus")
COACH = ("coach", "zájezdový autobus")
VAN = ("minibus", "mikrobus")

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
    "tourbusmodra": ("tourbusmodra", "metallic blue", "modrá metalíza"),
    "znojmocervena": ("znojmocervena-sor", "Znojmo red", "Znojmo červená"),
    "znojmocervenobila": ("znojmocervena-pruh", "Znojmo red with a white stripe", "Znojmo červená s bílým pruhem"),
    "vydosbilomodra": ("vydosbilomodra", "VYDOSbus white-blue", "VYDOSbus bílo-modrá"),
    "bors-breclav": ("bors-breclav", "BORS yellow-blue", "BORS žluto-modrá"),
    "cdbusbilomodra": ("cdbusbilomodra", "ČD Bus white-blue", "ČD Bus bílo-modrá"),
    # jmk_coaches.py
    "bila-idsok": ("jc-bila", "white", "bílá"),
    "arrivamodra": ("jc-arrivamodra", "Arriva light blue", "Arriva světle modrá"),
    "arrivaexpress": ("jc-arrivaexpress", "white, Arriva Express", "bílá, Arriva Express"),
    "tisnov-crossway": ("jc-tisnov", "ČSAD Tišnov white-blue", "ČSAD Tišnov bílo-modrá"),
    "zgroupzelena": ("jc-zgroup", "Z-Group bus white with a green landscape", "Z-Group bus bílá se zelenou krajinou"),
    "csadvsetin": ("jc-csadvsetin", "ČSAD Vsetín white with green and grey stripes",
                   "ČSAD Vsetín bílá se zeleným a šedým pruhem"),
    "autoexpres": ("jc-autoexpres", "Autoexpres white-green", "Autoexpres bílo-zelená"),
    "tyrkysova": ("jc-tyrkysova", "turquoise metallic", "tyrkysová metalíza"),
    "retrobuszluta": ("jc-retrobus", "RETROBUS yellow", "RETROBUS žlutá"),
    "retrobuszlutocerna": ("jc-retrobus-cerna", "RETROBUS yellow, black roof", "RETROBUS žlutá s černou střechou"),
    "autokaremoranzova": ("jc-autokarem", "Autokarem.cz orange", "Autokarem.cz oranžová"),
    "boboexpress": ("jc-boboexpress", "red, boboexpress", "červená, boboexpress"),
    "stribrnametaliza": ("jc-stribrna", "silver metallic", "stříbrná metalíza"),
    "retrobus-modra": ("jc-retrobus-modra", "RETROBUS yellow, blue roof", "RETROBUS žlutá s modrou střechou"),
    "retrobus-maska": ("jc-retrobus-maska", "RETROBUS yellow, black mask", "RETROBUS žlutá s černou maskou"),
    "3csad-hranice": ("jc-3csad", "3ČSAD white-green", "3ČSAD bílo-zelená"),
    "olympia": ("jc-olympia", "Olympia Olomouc, pink", "Olympia Olomouc, růžová"),
    "vvautobusymodra": ("jc-vvautobusy", "VV autobusy navy-white", "VV autobusy modro-bílá"),
    "flixbuszelena": (None, "FlixBus green, black roof", "FlixBus zelená s černou střechou"),
    "cervena": (None, "red", "červená"),
    "tmaveseda": (None, "dark grey", "tmavě šedá"),
    "bilazelenomodra": ("odis-zgroup", "white with green-blue graphic", "bílá se zeleno-modrou grafikou"),
    "arrivatyrkysova": ("arrivatyrkysova", "turquoise-cream", "tyrkysovo-krémová"),
    "dszozlutomodra": (None, "DSZO yellow-blue", "DSZO žluto-modrá"),
    # zlk.py
    "tqmzluta": ("tqmzluta", "TQM yellow", "TQM žlutá"),
    "zelena-zlk": ("zlk-zelena", "green", "zelená"),
    "krodosmodrobila": ("krodosmodrobila", "KRODOS BUS blue-white", "KRODOS BUS modro-bílá"),
    "rvskremovomodra": ("rvskremovomodra", "RVS cream-blue", "RVS krémovo-modrá"),
    "idzk": ("idzk", "IDZK white, violet roof", "IDZK bílá s fialovou střechou"),
    "valassko": (None, "green-blue with pictures of Valašsko", "zeleno-modrá s motivem Valašska"),
    "valmezcervena": (None, "red, VALMEZ", "červená, VALMEZ"),
    "poulickacervena": (None, "Poulička red", "Poulička červená"),
    "kromerizcervenobila": (None, "red-white", "červeno-bílá"),
    "kromerizbilocervena": (None, "white-red", "bílo-červená"),
    "stibsedohneda": (None, "STIB grey-brown metallic", "STIB šedo-hnědá metalíza"),
    "ekobus": (None, "white with green-blue graphics, Ekobus", "bílá se zeleno-modrou grafikou, Ekobus"),
    "zelena-sor": ("zlk-zelena-sor", "green", "zelená"),
    # plk.py
    "plzenskykraj": ("plzenskykraj", "Plzeňský kraj", "Plzeňský kraj"),
    "karlovarskykraj": ("karlovarskykraj", "Karlovarský kraj", "Karlovarský kraj"),
    # lbkraj.py
    "zluta-idol": ("lk-zluta", "yellow", "žlutá"),
    "cervena-idol": ("lk-cervena", "red", "červená"),
    "litourcervena": ("lk-litour", "LI TOUR red", "LI TOUR, červená"),
    "seda-idol": ("lk-seda", "grey metallic", "šedá metalíza"),
    "buslinezelena": ("buslinezelena", "BusLine green", "BusLine, zelená"),
    "idol": ("idol", "white, IDOL", "bílá, IDOL"),
    # pak_coaches.py
    "transisere": ("pc-transisere", "Transisère white-yellow-blue", "Transisère bílo-žluto-modrá"),
    "cernametaliza": ("-", "black", "černá"),
    "sedametaliza": ("-", "grey metallic", "šedá metalíza"),
    "tad": ("pc-tad", "white, TAD", "bílá, TAD"),
    "ptransportbila": ("pc-ptransport", "P-transport white-red-orange", "P-transport bílo-červeno-oranžová"),
    "girardotzelena": ("pc-girardot", "Girardot green", "Girardot zelená"),
    "vinovametaliza": (None, "wine red metallic", "vínová metalíza"),
    "fialovametaliza": (None, "violet metallic", "fialová metalíza"),
    "pmdpcervenobila": (None, "PMDP red-white", "PMDP červeno-bílá"),
    "zelenoseda": ("pc-cartour-zelena", "green-grey", "zeleno-šedá"),
    "modra": ("pc-modra", "blue", "modrá"),
    "bezovametaliza": ("pc-bezova", "beige metallic", "béžová metalíza"),
    "retrobus-le": ("retrobus-le", "RETROBUS yellow-black", "RETROBUS žluto-černá"),
}


def fam(region, type_, name, like, liveries, note, model=None, rows=None, intro=None, role=BUS,
        copyright="vojtechzicha", sprite=None, **over):
    """like: the family (under vehicle-bus/) of the same type whose figures this one
    takes, so that swapping one for the other changes no capacity or speed;
    liveries: [(yaml colour, operators[, LIVERY entry if not the colour's own])];
    over: single fields that differ; rows: {colour: function returning the rows}
    for sheets that are not a box model of `model`"""
    if intro:
        over["intro_year"] = intro
    return dict(region=region, type=type_, name=name, like=like, liveries=liveries, note=note, model=model,
                rows=rows or {}, role=role, copyright=copyright, sprite=sprite, over=over)


def coach(cls):
    """a jmk_coaches.py / regions.py body as it is, without the IDS JMK mixin"""
    return type("J" + cls.__name__, (cls,), {})


class ZIrisbusLE128(O.Regio, M.IrisbusCrosswayLE128):
    """the Irisbus Crossway LE 12,8M for Z-Group's graphic, which runs over the glass"""
    DISP = M.LED


class ZCrosswayLine(O.Regio, M.CrosswayLine):
    """the Crossway LINE 12M for Z-Group's graphic, which runs over the glass"""
    DISP = M.LED


VAN_SPRITE = "original box-model render (vojtechzicha), body Van of\ntools/busrender/jmk_coaches.py; " \
             "regenerate with tools/busrender/idsjmk.py."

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
        [("borszlutomodra", "BORS Břeclav"), ("kyjovbilomodra", "ČSAD Kyjov Bus"),
         ("tisnovbilomodra", "ČSAD Tišnov")],
        "Iveco Crossway LINE 12M high-floor interurban: 5 of BORS Břeclav in yellow-blue, 4 of\n"
        "ČSAD Kyjov Bus in white-blue (9B2 0461, 9B2 0462), ČSAD Tišnov 2BB 6476 in\n"
        "white-blue.", JCrossway),
    "idsjmk/crossway_line_13m": fam(JMK, "Crossway_Line_13M", "Iveco Crossway LINE 13M",
        "pid/crossway_line_13m", [("psotabilozluta", "ZDS Psota")],
        "Iveco Crossway LINE 13M high-floor interurban, two axles: one of ZDS Psota on line 817\n"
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
    "idsjmk/sor_cng_12": fam(JMK, "SOR_CNG_12", "SOR CNG 12", "odis/sor_cng_12",
        [("tisnovbilomodra", "ČSAD Tišnov")],
        "SOR CNG 12 low-entry interurban on CNG (engine_type diesel, no smoke): ČSAD Tišnov\n"
        "1BA 9460 in white-blue.", JSorCNG12),
    "idsjmk/sor_nsg_12": fam(JMK, "SOR_NSG_12", "SOR NSG 12", "mdpo/sor_nsg_12",
        [("borszlutomodra", "BORS Břeclav")],
        "SOR NSG 12 low-floor city bus on CNG: BORS Břeclav 2BU 5300 on the Břeclav town lines\n"
        "(register 2026-12-22, no photo seen; the paint as on the operator's other buses).",
        rows={"borszlutomodra": town_rows("FM_NSG12", "bors")},
        sprite="original box-model render (vojtechzicha): the SOR NS 12 body of dpmhk.py\n"
               "painted by sor_town.py in a palette of tools/busrender/idsjmk.py."),
    # ------------------------------------------------------------ MAN
    "idsjmk/lions_intercity_le_12": fam(JMK, "Lions_Intercity_LE_12", "MAN Lion's Intercity LE 12",
        "praha/lions_intercity_le_12", [("idsjmk", "BDS-BUS")],
        "MAN Lion's Intercity LE 12 (LEÜ 330 and 360): 9 of BDS-BUS in the IDS JMK scheme\n"
        "(7J3 4351), with only a red strip along the roof edge.",
        rows={"idsjmk": man_rows(JIntercityLE, variant=MAN_GREY)},
        sprite="original box-model render (vojtechzicha): JIntercityLE of\n"
               "tools/busrender/idsjmk.py on the praha_man.py body."),
    "idsjmk/lions_intercity_le_12_hybrid": fam(JMK, "Lions_Intercity_LE_12_Hybrid",
        "MAN Lion's Intercity LE 12 EfficientHybrid", "praha/lions_intercity_le_12",
        [("idsjmk", "ČSAD Tišnov")],
        "MAN Lion's Intercity LE 12 EfficientHybrid (LEÜ 360): 6 of ČSAD Tišnov (2BZ 0350 -\n"
        "0354) in the IDS JMK scheme.",
        rows={"idsjmk": man_rows(JIntercityLEHybrid, variant=MAN_GREY)},
        sprite="original box-model render (vojtechzicha): JIntercityLEHybrid of\n"
               "tools/busrender/idsjmk.py on the praha_man.py body."),
    "idsjmk/lions_city_le_el293": fam(JMK, "Lions_City_LE_EL293", "MAN Lion's City LE (EL 293)",
        "brno/lions_city_nl283", [("idsjmk", "BDS-BUS")],
        "MAN EL 293 Lion's City LE low-entry, doors 2-2-0: 4 of BDS-BUS (6J9 5212 - 5215) in\n"
        "the IDS JMK scheme.",
        rows={"idsjmk": man_rows(JLionsCityLE, variant=MAN_GREY)},
        sprite="original box-model render (vojtechzicha): JLionsCityLE of\n"
               "tools/busrender/idsjmk.py on the praha_man.py old-generation body."),
    "idsjmk/lions_city_12c_hybrid": fam(JMK, "Lions_City_12C_Hybrid",
        "MAN Lion's City 12C EfficientHybrid", "praha/lions_city_12c_hybrid", [("bila", "ČAD Blansko")],
        "MAN Lion's City 12C EfficientHybrid (NL 330): 2 of ČAD Blansko (3BS 6247, 3BS 6257) on\n"
        "lines 222 / 223, white.",
        rows={"bila": man_rows(WhiteMan, "A", PM.V12)},
        sprite="original box-model render (vojtechzicha): the praha_man.py Hybrid body in\n"
               "white (WhiteMan of tools/busrender/idsjmk.py)."),
    "idsjmk/lions_regio_l": fam(JMK, "Lions_Regio_L", "MAN Lion's Regio L", "iredo/setra_s_419_ul",
        [("tourbusmodra", "Tourbus")],
        "MAN Lion's Regio L (ÜL 364), high-floor regional coach, 13.9 m, tag axle, doors 1-2-0: 3\n"
        "of Tourbus (1BT 5781, 1BT 3762, 1BT 5780) in metallic light blue.", JRegioL, intro=2005,
        payload=90),
    # ------------------------------------------------------------ Scania
    "idsjmk/citywide_lf_12m_cng": fam(JMK, "Citywide_LF_12M_CNG", "Scania Citywide LF 12M CNG",
        "mhd-havirov/scania_citywide_lf_12m_cng", [("borszlutomodra", "BORS Břeclav")],
        "Scania Citywide LF 12M CNG low-floor city bus: BORS Břeclav (1BM 7603, 1BM 7604 and\n"
        "others), the Břeclav town lines 561-569: amber with the blue line under the windows,\n"
        "the blue bumper and the blue rear sweep.",
        rows={"borszlutomodra": sheet(CITYWIDE_LF, BorsJmk.AMBER, BorsJmk.AMBER,
              chain(fill(BorsJmk.AMBER), area(BorsJmk.BLUE, 0.96, 1.21, ("right", "left")),
                    area(BorsJmk.BLUE, 0.0, 0.80, ("front",)), area(BorsJmk.BLUE, 1.20, 1.45, ("rear",))),
              pods=[[(0.12, 0.56, 0.34, 0.95)]], pod_cols=(BorsJmk.AMBER, BorsJmk.AMBER),
              displays=GREEN_DISP + (0xFFFFFF,))},
        copyright="Lubak91",
        sprite="the Frýdek-Místek Citywide LF 12M CNG sheet repainted by\n"
               "tools/busrender/idsjmk.py (odis_town.repaint)."),
    "idsjmk/citywide_ii_lf_11_5m_cng": fam(JMK, "Citywide_II_LF_11_5M_CNG", "Scania Citywide II LF 11,5M CNG",
        "idsjmk/citywide_lf_12m_cng", [("borszlutomodra", "BORS Břeclav", "bors-breclav")],
        "Scania Citywide II LF 11,5M CNG low-floor city bus, doors 2-2-2 (CNG; engine_type\n"
        "diesel, no smoke): BORS Břeclav 2BI 9571 Orchidej (2021), the Břeclav town lines 561-569,\n"
        "amber with the blue band and bumper, the orchid on the middle door (photos 318614,\n"
        "331218, 397534, 414932).",
        ScaniaCitywide2LF115, intro=2021, payload=90),
    "idsjmk/citywide_suburban_le_12_6m_cng": fam(JMK, "Citywide_Suburban_LE_12_6M_CNG",
        "Scania Citywide Suburban LE 12,6M CNG", "odis/scania_citywide_suburban_le_12_6m_cng",
        [("psotabilozluta", "ZDS Psota")],
        "Scania Citywide Suburban LE 12,6M CNG: ZDS Psota 131 (2BD 4750) on line 108, white-\n"
        "yellow.",
        rows={"psotabilozluta": sheet(citywide_suburban, WHITE, (0xF4, 0xF4, 0xF2),
              chain(under_windows([Psota.YELLOW]), area(Psota.YELLOW, 0.0, 0.80)),
              pods=[[(0.14, 0.50, 0.26, 0.90)]], pod_cols=WHITE_POD)},
        copyright="VTPsim",
        sprite="VTPsim's pak128.cs Citywide LE suburban (frozen in tools/busrender/src/odis/)\n"
               "ported by odis_town.port_native, repainted by tools/busrender/idsjmk.py."),
    "idsjmk/interlink_ld_14_7m": fam(JMK, "Interlink_LD_14_7M", "Scania Interlink LD 14,7M",
        "pid/crossway_le_line_14_5m", [("borszlutomodra", "Tourbus")],
        "Scania Interlink LD 14,7M high-floor interurban, three axles, doors 1-2-0: 2 of Tourbus\n"
        "(1BJ 0981, 1BJ 0982, ex BORS Břeclav) on line 107, still in the BORS yellow-blue.",
        JInterlink, intro=2016, payload=105),
    # ------------------------------------------------------------ others
    "idsjmk/rosero_first": fam(JMK, "Rosero_First", "Rošero First FCLEI", "jikord/rosero_first",
        [("idsjmk", "BDS-BUS")],
        "ROŠERO-P First FCLEI low-entry midibus on the Iveco Daily: 4 of BDS-BUS in the IDS JMK\n"
        "scheme (7J1 5573).", role=MIDI,
        rows={"idsjmk": sheet("vehicle-bus/praha/rosero_first/sprites/bila.png", WHITE, JMK_RED,
              chain(bonnet(WHITE), area(JMK_GREY, 0.0, 0.85)), Ls=[[7.0, 7.5, 8.0]],
              pods=[[(0.20, 0.45, 0.24, 0.75)]], pod_cols=WHITE_POD)},
        copyright="VTPsim",
        sprite="VTPsim's Rošero First (the white Prague sheet) repainted by\n"
               "tools/busrender/idsjmk.py (odis_town.repaint)."),
    "idsjmk/urbanway_12m_cng": fam(JMK, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG",
        "mhd-karvina/urbanway_12m_cng", [("tisnovbilomodra", "ČSAD Tišnov")],
        "Iveco Urbanway 12M CNG low-floor city bus: ČSAD Tišnov 1BA 9470 on line 304, white-blue\n"
        "(register; the paint as on the operator's other buses).",
        rows={"tisnovbilomodra": town_rows("UW12_CNG", "tisnov")},
        sprite="original box-model render (vojtechzicha): the Urbanway body of dpmhk.py painted\n"
               "by sor_town.py in a palette of tools/busrender/idsjmk.py."),
    "idsjmk/citelis_12m": fam(JMK, "Citelis_12M", "Irisbus Citelis 12M", "mdpo/citelis_12m",
        [("bila", "ČAD Blansko")],
        "Irisbus Citelis 12M low-floor city bus: 2 of ČAD Blansko on lines 221 / 223, white.",
        rows={"bila": town_rows("CIT12", "bila")},
        sprite="original box-model render (vojtechzicha): the Citelis body of dpmhk.py painted by\n"
               "sor_town.py in a palette of tools/busrender/idsjmk.py."),
    "idsjmk/citaro_o530": fam(JMK, "Citaro_O530", "Mercedes-Benz Citaro O 530", "mhd-kolin/conecto_lf",
        [("bila", "ČSAD Kyjov Bus")],
        "Mercedes-Benz Citaro O 530 low-floor city bus: ČSAD Kyjov Bus 2B5 6700 on the Kyjov town\n"
        "line 672, white (register 2026; older photos show the Kyjov town band).",
        rows={"bila": man_rows(CitaroO530)}, intro=2005,
        sprite="original box-model render (vojtechzicha): CitaroO530 of tools/busrender/idsjmk.py\n"
               "on the praha_man.py old-generation box."),
    "idsjmk/conecto_lf": fam(JMK, "Conecto_LF", "Mercedes-Benz Conecto LF", "mhd-kolin/conecto_lf",
        [("kyjovbilomodra", "ČSAD Kyjov Bus")],
        "Mercedes-Benz Conecto LF low-floor city bus, doors 2-2-2: ČSAD Kyjov Bus 5B8 7727 on the\n"
        "Kyjov town line 673, white with the blue 'Městská doprava Kyjov' band.",
        rows={"kyjovbilomodra": sheet(CONECTO, WHITE, (0xF4, 0xF4, 0xF2),
              chain(green_red_displays, area(Kyjov.VIOLET, 0.88, 1.13, ("right", "left"), 0.02, 0.45),
                    area(Kyjov.VIOLET, 0.95, 1.20, ("front", "rear"))))},
        copyright="VTPsim",
        sprite="VTPsim's Conecto LF (the white Kolín sheet) with the band drawn by\n"
               "tools/busrender/idsjmk.py."),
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
    "mhd-znojmo/sor_bn_8_5": fam(ZNOJMO, "SOR_BN_8_5", "SOR BN 8,5", "iredo/sor_bn_8_5",
        [("znojmocervena", "AKV bus", "znojmocervenobila")],
        "SOR BN 8,5 low-entry midibus: 4K5 8356, red with the white stripe (register\n"
        "2026-12-22, no photo seen; the stripe as on the Isuzu and Conecto).", JSorBN85),
    "mhd-znojmo/conecto_lf": fam(ZNOJMO, "Conecto_LF", "Mercedes-Benz Conecto LF II", "mhd-kolin/conecto_lf",
        [("znojmocervena", "AKV bus", "znojmocervenobila")],
        "Mercedes-Benz Conecto LF II low-floor city bus, doors 2-2-2: AKV bus on the MHD Znojmo\n"
        "lines 801 / 803 / 804 (5K1 2682): red roof and lower body, the white band under the\n"
        "windows, the white nose with the red grille, the white rear panel.",
        rows={"znojmocervena": sheet(CONECTO, WHITE, ZROOF,
              chain(green_red_displays, area(ZRED, 0.0, 0.92, ("right", "left")),
                    area(ZRED, 0.0, 0.55, ("rear",)), area(ZRED, 0.85, 1.10, ("front",))))},
        copyright="VTPsim",
        sprite="VTPsim's Conecto LF (the white Kolín sheet) repainted by\n"
               "tools/busrender/idsjmk.py (odis_town.repaint)."),
    "mhd-znojmo/novociti_life": fam(ZNOJMO, "NovoCiti_Life", "Isuzu NOVO Citi Life", "mhd-kolin/novociti_life",
        [("znojmocervena", "AKV bus", "znojmocervenobila")],
        "Isuzu NOVO Citi Life low-floor midibus: AKV bus on the MHD Znojmo lines 801 - 809\n"
        "(5K1 3463): the black glasshouse between the red roof edge and the white band, red lower\n"
        "body, the white rear panel, the white A/C unit.", role=MIDI,
        rows={"znojmocervena": novociti},
        copyright="VTPsim",
        sprite="VTPsim's NovoCiti Life (the DPMP sheet) repainted by khk_small.repaint in\n"
               "tools/busrender/idsjmk.py."),
    # ------------------------------------------- Olomoucký kraj, regional (request of
    # the Olomoucký timetable session, 2026-12-22; every other plain white type of the
    # kraj is an object of another pak)
    "idsok/crossway_le_line_12m_np": fam(IDSOK, "Crossway_LE_Line_12M_NP", "Iveco Crossway LE LINE 12M NP",
        "pid/crossway_le_line_12m_np", [("bila", "FTL", "bila-idsok")],
        "Iveco Crossway LE LINE 12M NP (CNG; engine_type diesel, no smoke), the long flat CNG\n"
        "fairing: 10 of FTL, the regional lines of Prostějov (7M9 1036, 6M9 8692), white.",
        coach(O.OCrosswayLELineNP)),
    "idsok/crossway_le_city_14_5m": fam(IDSOK, "Crossway_LE_City_14_5M", "Iveco Crossway LE CITY 14,5M",
        "dpp/crossway_le_city_14_5m", [("bila", "ARRIVA autobusy", "bila-idsok")],
        "Iveco Crossway LE CITY 14,5M, three axles, doors 2-2-1: 7 of ARRIVA autobusy at Olomouc and\n"
        "Litovel on the busiest lines from Olomouc, 302, 345, 346 and 364 (2TD 3133), white. The\n"
        "doors are those of the type's other cars; the register gives none.",
        coach(M.CrosswayLECity145)),
    "idsok/citywide_suburban_le_15m": fam(IDSOK, "Citywide_Suburban_LE_15M", "Scania Citywide Suburban LE 15M",
        "pid/scania_citywide_le_15m", [("bila", "ARRIVA autobusy", "bila-idsok")],
        "Scania Citywide Suburban LE 15M (diesel), three axles: 3 of ARRIVA autobusy, Olomouc, lines\n"
        "302, 345 and 364 (1TM 7404), white with the black window band.",
        rows={"bila": citywide_suburban_15m}, copyright="VTPsim",
        sprite="VTPsim's pak128.cs Citywide LE 15M suburban (frozen in\ntools/busrender/src/odis/) ported and "
               "repainted by tools/busrender/idsjmk.py."),
    "idsok/irisbus_crossway_le_12m": fam(IDSOK, "Irisbus_Crossway_LE_12M", "Irisbus Crossway LE 12M",
        "iredo/irisbus_crossway_le_12m", [("retrobuszluta", "RETROBUS", "retrobus-le")],
        "Irisbus Crossway LE 12M, doors 1-2-0: RETROBUS 7M9 29000 (2013, ex Slovak Lines), yellow\n"
        "and black since its rebuild of September 2024, when it also got the front of the newer\n"
        "Iveco Crossway, as drawn (/vuz/106841).", coach(Z.TqmLE12)),
    "idsok/crossway_le_line_13m": fam(IDSOK, "Crossway_LE_Line_13M", "Iveco Crossway LE LINE 13M",
        "pid/crossway_le_line_13m", [("bila", "ARRIVA autobusy", "bila-idsok")],
        "Iveco Crossway LE LINE 13M, two axles: 3 of ARRIVA autobusy, Olomouc, lines 340, 343 and 351\n"
        "(2TA 3355), white.", coach(P._CrosswayLELine13)),
    "idsok/crossway_le_city_12m_np": fam(IDSOK, "Crossway_LE_City_12M_NP", "Iveco Crossway LE CITY 12M NP",
        "pid/crossway_le_city_12m_np", [("bila", "FTL", "bila-idsok")],
        "Iveco Crossway LE CITY 12M NP (CNG; engine_type diesel, no smoke), doors 2-2-0: 3 of FTL,\n"
        "Prostějov - Olomouc 400, 401 and 411 (6M5 7842), white.", coach(O.OCrosswayLECity)),
    "idsok/sor_cng_12_3": fam(IDSOK, "SOR_CNG_12_3", "SOR CNG 12,3", "pid/sor_cng_12_3",
        [("bila", "FTL", "bila-idsok")],
        "SOR CNG 12,3 (CNG; engine_type diesel, no smoke): 2 of FTL, lines 401, 405, 931 and 932\n"
        "(5M9 3035), white. Drawn as the SOR CNG 12, like the PID one.", coach(O.OSorCNG12)),
    "idsok/sor_cn_12": fam(IDSOK, "SOR_CN_12", "SOR CN 12", "idsjmk/sor_cn_12",
        [("olympia", "ARRIVA autobusy")],
        "SOR CN 12 of ARRIVA autobusy, 9T2 8711 (2013), in the whole-body paint of the shopping\n"
        "centre Olympia, whose shuttle is line 61 Olomouc, Tržnice - Velký Týnec: pink with the\n"
        "film over the side windows, magenta front and bumpers, since August 2024 (photos 444235,\n"
        "443245). A shopping shuttle's own paint gets an object, like IKEA and Fashion Arena.",
        coach(JC.SorCN12Film), intro=2013),
    "idsok/irisbus_crossway_12m": fam(IDSOK, "Irisbus_Crossway_12M", "Irisbus Crossway 12M",
        "pid/irisbus_crossway_12m", [("retrobuszluta", "RETROBUS", "retrobus-maska"),
                                     ("vvautobusymodra", "HEXIBUS")],
        "Irisbus Crossway 12M: RETROBUS 4H3 5533 (2008), doors 1-1-0, on coach line 332001 Olomouc -\n"
        "České Budějovice, yellow with the black mask, rebuilt in 2022 with the front of the Iveco\n"
        "Crossway (vhdfoto 42073); HEXIBUS 8M1 4599 (2012), doors 2-2-0, on coach line 853, in the\n"
        "navy-white of VV autobusy (photos 387320 and 394225 of two others in that paint).",
        rows={"retrobuszluta": lambda: [row_for(JC.CrosswayLineRetro, "jc-retrobus-maska")],
              "vvautobusymodra": lambda: [row_for(JC.CrosswayDoubleDoor, "jc-vvautobusy")]},
        sprite="original box-model render (vojtechzicha), bodies CrosswayLineRetro and\nCrosswayDoubleDoor of "
               "tools/busrender/jmk_coaches.py; regenerate with\ntools/busrender/idsjmk.py.", intro=2008),
    "idsok/beulas_aura": fam(IDSOK, "Beulas_Aura", "Irisbus Beulas Aura", "odis/lions_coach_l",
        [("retrobuszluta", "RETROBUS", "retrobus-modra")],
        "Irisbus Beulas Aura, three axles, 67 seats: RETROBUS 7U5 8558 (2008) on coach line 332001\n"
        "Olomouc - Brno - České Budějovice, yellow under black glazing since August 2026, the roof\n"
        "still light blue (photos 450260, 451987). The register gives no length; 15 m is an\n"
        "assumption from the seats.", coach(JC.BeulasAura), role=COACH, intro=2008, payload=67,
        weight=17, length=10, power=331),
    "idsok/karosa_c955_recreo": fam(IDSOK, "Karosa_C955_Recreo", "Karosa C 955 Récréo",
        "mhd-nova-paka/karosa_axer", [("bila", "HEXIBUS", "bila-idsok")],
        "Karosa C 955.1071 Récréo, doors 2-2-0: HEXIBUS 2TX 4291 (2006, from France), the last\n"
        "Karosa in line service of the kraj, coach line 853 Konice - Hanušovice, August 2026,\n"
        "white (photo 450267).", coach(JC.KarosaRecreo), intro=2006, power=228),
    "idsok/daily_70c21_erduman": fam(IDSOK, "Daily_70C21_Erduman", "Erduman Iveco Daily 70C21",
        "jikord/sprinter_519_erduman", [("bila", "VOJTILA TRANS")],
        "Erduman Iveco Daily 70C21 minibus: VOJTILA TRANS 8M2 4610 (2024) and one more, lines around\n"
        "Uničov and Moravský Beroun, white since February 2026 (photos 442802, 455223). The\n"
        "register gives no length or capacity; 8 m and 27 are assumptions.",
        role=("minibus", "minibus"), intro=2024, length=6, payload=27, weight=5, power=152,
        rows={"bila": lambda: [PS.build(JC.DAILY_ERDUMAN)]},
        sprite="original box-model render (vojtechzicha), spec DAILY_ERDUMAN of\ntools/busrender/jmk_coaches.py "
               "on the minibus model of praha_small.py;\nregenerate with tools/busrender/idsjmk.py."),
    "mhd-hranice/irisbus_crossway_le_10_8m": fam(HRANICE, "Irisbus_Crossway_LE_10_8M", "Irisbus Crossway LE 10,8M",
        "pid/irisbus_crossway_le_10_8m", [("3csadbilozelena", "Transdev Slezsko", "3csad-hranice")],
        "Irisbus Crossway LE 10,8M, doors 2-2-1: Transdev Slezsko 408 (8T3 0334, 2013) on line 2 of\n"
        "MHD Hranice, 3ČSAD white-green, green displays (photos 448566, 327660).",
        coach(JC.IrisbusLE108Hranice), intro=2013),
    "flixbus/tourismo_rhd_m2": fam(FLIXBUS, "Tourismo_RHD_M2", "Mercedes-Benz Tourismo RHD M/2", "dpp/tourismo_rhd",
        [("flixbuszelena", "FlixBus")],
        "Mercedes-Benz Tourismo RHD M/2, two axles: H+S BUSSI 1AB J177, 1AB J277 and 1AA Y724\n"
        "(2023) for FlixBus, green with the black roof by the register's words; no photo there.\n"
        "One pak for FlixBus, whose partners run in every kraj.",
        role=COACH, intro=2017, rows={"flixbuszelena": lambda: [row_for(JC.FlixTourismo, "bila")]},
        sprite="original box-model render (vojtechzicha), body FlixTourismo of\ntools/busrender/jmk_coaches.py "
               "(the DPP Tourismo); regenerate with\ntools/busrender/idsjmk.py."),
    "mhd-zabreh/crossway_le_city_10_8m": fam(ZABREH, "Crossway_LE_City_10_8M", "Iveco Crossway LE CITY 10,8M",
        "iredo/crossway_le_city_10_8m", [("bila", "ARRIVA autobusy", "bila-idsok")],
        "Iveco Crossway LE CITY 10,8M, doors 2-2-1: the 3 buses of MHD Zábřeh, ARRIVA autobusy (1TH\n"
        "9641 - 9643), white.", coach(CrosswayLECity108Zabreh)),
    # the other DSZO families: sor_town.py, solaris_town.py, crossway_town.py
    "dszo/rosero_first_xl": fam(DSZO, "Rosero_First_XL", "Rošero First FCLLI XL", "pid/rosero_first_xl",
        [("dszozlutomodra", "")],
        "ROŠERO-P First FCLLI XL low-entry midibus on the Iveco Daily 70C: Dopravní společnost\n"
        "Zlín-Otrokovice 908 (December 2023), line 51, yellow with the blue lower body (photos\n"
        "405624, 417956).", role=MIDI, intro=2023,
        rows={"dszozlutomodra": sheet("vehicle-bus/praha/rosero_first/sprites/bila.png", DSZO_YEL, DSZO_ROOF,
              chain(bonnet(DSZO_YEL), fill(DSZO_YEL), area(DSZO_BLUE, 0.0, 0.95)), Ls=[[7.0, 7.5, 8.0]],
              pods=[[(0.20, 0.45, 0.24, 0.75)]], pod_cols=(DSZO_YEL, DSZO_ROOF))},
        copyright="VTPsim",
        sprite="VTPsim's Rošero First (the white Prague sheet) repainted by\n"
               "tools/busrender/idsjmk.py (odis_town.repaint)."),
    # ------------------------------------------------------------ PMDP Plzeň (the big buses: sor_town.py, solaris_town.py)
    "pmdp/novociti_life": fam(PMDP, "NovoCiti_Life", "Isuzu NOVO Citi Life", "mhd-kolin/novociti_life", [("pmdpcervenobila", "")],
        "Isuzu NOVO Citi Life low-floor midibus: PMDP Plzeň 643, 644 and 658, Karlov (list of 22 Dec 2026).", role=MIDI, intro=2019,
        rows={"pmdpcervenobila": lambda: novociti(RPmdp())}, copyright="VTPsim",
        sprite="VTPsim's NovoCiti Life (the DPMP sheet) repainted by khk_small.repaint in\ntools/busrender/idsjmk.py."),
    "pmdp/rosero_first": fam(PMDP, "RoseroFirst", "Rošero First FCLLI", "jikord/rosero_first", [("pmdpcervenobila", "")],
        "ROŠERO-P First FCLLI low-entry midibus: PMDP Plzeň 634 and 635, Karlov (list of 22 Dec 2026).\n"
        "Red-white by the register's words, drawn like the other PMDP buses; no photo seen.", role=MIDI, intro=2020,
        rows={"pmdpcervenobila": sheet("vehicle-bus/praha/rosero_first/sprites/bila.png", WHITE, (0xF2, 0xF2, 0xF0),
              chain(area(PMDP_RED, 0.0, 0.80), area(PMDP_CRIMSON, 2.38, 2.62, faces=("right", "left"))), Ls=[[7.0, 7.5, 8.0]])},
        copyright="VTPsim",
        sprite="VTPsim's Rošero First (the white Prague sheet) repainted by\ntools/busrender/idsjmk.py (odis_town.repaint)."),
    # ------------------------------------------------------------ ČD Bus
    "cd-bus/irisbus_crossway_le_12_8m": fam(CDBUS, "Irisbus_Crossway_LE_12_8M", "Irisbus Crossway LE 12,8M",
        "pid/irisbus_crossway_le_12_8m", [("cdbusbilomodra", "ČD Bus")],
        "Irisbus Crossway LE 12,8M, doors 1-2-0: ČD Bus 7B3 9519, 7B5 3457 and 7B3 9804 (2010, ex\n"
        "VYDOS BUS), Šumperk since 2025, on services that replace trains, such as S11 / S12 Opava -\n"
        "Hlučín / Chuchelná in autumn 2026. 7B5 3460 wears an advert wrap and has no object.",
        body("JIrisbusLE128", IrisbusLE128Regio), intro=2010),
    "cd-bus/irisbus_crossway_le_12m": fam(CDBUS, "Irisbus_Crossway_LE_12M", "Irisbus Crossway LE 12M",
        "mhd-spindleruv-mlyn/irisbus_crossway_le_12m", [("cdbusbilomodra", "ČD Bus")],
        "Irisbus Crossway LE 12M: ČD Bus 9B5 5077 (2012, ex VYDOS BUS), Šumperk since May 2025, on\n"
        "services that replace trains. Its door layout is not in the register; drawn 1-2-0 like the\n"
        "12,8M.", body("JIrisbusLE12", IrisbusLE12Regio), intro=2012),
    "cd-bus/sor_c_12": fam(CDBUS, "SOR_C_12", "SOR C 12", "odis/sor_c_12", [("cdbusbilomodra", "ČD Bus")],
        "SOR C 12 high-floor interurban, doors 1-2: ČD Bus 9B5 6033 (2014, ex VYDOS BUS), Šumperk\n"
        "since May 2025, on services that replace trains.", JSorC12, intro=2014),
    # ------------------------------------------- coaches of the long-distance lines
    "idsok/irizar_i6s_15_4m": fam(IDSOK, "Irizar_i6S_15_4M", "Irizar i6S Efficient 15,4M", "iredo/irizar_i4_14m",
        [("arrivamodra", "ARRIVA autobusy")],
        "Irizar i6S Efficient 15.37 on Scania, 15.37 m, three axles, doors 1-1-0: ARRIVA autobusy,\n"
        "Olomouc 2TL 6292, 2TK 5958 and 2TK 7956 (2023) on line 721341 Brno - Olomouc in Arriva's\n"
        "light blue (photos seznam-autobusu.cz, 25 March 2024 and 12 October 2025). The register\n"
        "gives no engine; 302 kW as the i4 on the same Scania chassis is an assumption.",
        coach(JC.IrizarI6S), role=COACH, intro=2023, cost=1000000, payload=65, weight=18, runningcost=35,
        fixed_cost=185),
    "idsok/lions_coach_l": fam(IDSOK, "Lions_Coach_L", "MAN Lion's Coach L", "odis/lions_coach_l",
        [("arrivaexpress", "ARRIVA autobusy")],
        "MAN RHC 444 Lion's Coach L, 13.9 m, tag axle: ARRIVA autobusy, Olomouc 1TC 5692 (2016) on\n"
        "line 721341 Brno - Olomouc. The register calls the paint a turquoise Arriva Express wrap;\n"
        "the photos (373829, 442404) show the white coach with the big turquoise lettering.",
        coach(R.LionsCoachL), role=COACH, intro=2016, power=324),
    "idsok/magelys_pro_12_8m": fam(IDSOK, "Magelys_Pro_12_8M", "Iveco Magelys PRO 12,8M", "odis/magelys_pro_12_2m",
        [("retrobuszluta", "RETROBUS", "retrobuszlutocerna")],
        "Iveco Magelys PRO 12,8M, doors 1-1-0, 55 seats: RETROBUS 7M9 98000 (2015) on line 870107\n"
        "Karviná - Ostrava - Olomouc - Brno, yellow under black glazing and a black roof since\n"
        "September 2026 (photos 452498, 456641). The operator is seated in Olomoucký kraj.",
        coach(JC.MagelysPro128), role=COACH, intro=2015, payload=55, length=9, power=294),
    "idsok/evadys_h_12m": fam(IDSOK, "Evadys_H_12M", "Irisbus Evadys H 12M", "iredo/evadys_12m",
        [("retrobuszluta", "RETROBUS")],
        "Irisbus Evadys H 12M, doors 1-2-0: RETROBUS 1TD 1432 (2008) on line 870107 Karviná -\n"
        "Ostrava - Olomouc - Brno, yellow since May 2024 (photos 456396, 425980).",
        coach(JC.EvadysH12), intro=2008, power=280),
    # ------------------------------------------- regional buses of the Zlínský kraj
    # (inventory of the Zlínský timetable session, 2026-12-22; the rest of the kraj's buses use
    # the white, Transdev and 3ČSAD objects of VZ-IREDO, VZ-ODIS and VZ-IDSJMK)
    "idzk/irisbus_crossway_le_12_8m": fam(IDZK, "Irisbus_Crossway_LE_12_8M", "Irisbus Crossway LE 12,8M",
        "pid/irisbus_crossway_le_12_8m", [("bilazelenomodra", "Z-Group bus")],
        "Irisbus Crossway LE 12,8M: Z-Group bus 7Z3 4716, Holešov, lines 250 and 254, in the\n"
        "operator's own white with the navy and green graphic, as VZ-ODIS-Crossway_LE_Line_12M.",
        ZIrisbusLE128),
    "idzk/crossway_line_12m": fam(IDZK, "Crossway_Line_12M", "Iveco Crossway LINE 12M", "iredo/crossway_line_12m",
        [("bilazelenomodra", "Z-Group bus")],
        "Iveco Crossway LINE 12M high-floor interurban, doors 1-1-0: Z-Group bus 6Z8 6821, Holešov,\n"
        "lines 250 and 251, white with the navy and green graphic.", ZCrosswayLine),
    "idzk/crossway_line_10_8m": fam(IDZK, "Crossway_Line_10_8M", "Iveco Crossway LINE 10,8M",
        "jikord/crossway_line_10_8m", [("bila", "ARRIVA autobusy", "bila-idsok")],
        "Iveco Crossway LINE 10,8M high-floor interurban, doors 1-1-0: ARRIVA autobusy 2TH 5777,\n"
        "Zlín, line 153, white.", coach(R.CrosswayLine108)),
    "idzk/sor_cn_12": fam(IDZK, "SOR_CN_12", "SOR CN 12", "iredo/sor_cn_12",
        [("arrivatyrkysova", "ARRIVA autobusy"), ("krodosmodrobila", "Z-Group bus"),
         ("zelena", "Z-Group bus", "zelena-sor")],
        "SOR CN 12 low-entry interurban, drawn on the CN 12,3 body as in VZ-IREDO: ARRIVA autobusy\n"
        "5E8 2841, Zlín, lines 180 and 442, in the turquoise-cream with the yellow stripe that it\n"
        "brought from Pardubický kraj; 5 of Z-Group bus, Kroměříž, in the blue-white of KRODOS BUS\n"
        "(5Z4 3912, /vuz/46825) and 4 of Z-Group's Kopřivnice garage in the green of\n"
        "their years in Ústecký kraj, without its graphics (3K7 4799, /vuz/50262).", coach(M.SorCN)),
    # the kraj's town buses (zlk.py)
    "mhd-vsetin/sor_nbg_12": fam(VSETIN, "SOR_NBG_12", "SOR NBG 12", "dpmb/sor_nbg_12",
        [("valassko", "Z-Group bus")],
        "SOR NBG 12 (CNG), doors 2-2-2: 14 of Z-Group bus on the town lines 601-611, wrapped in\n"
        "green and blue pictures of Valašsko with four folk-song lines (6Z8 1916, /vuz/95053).\n"
        "At this size the four look the same, so they are one object.",
        rows={"valassko": Z.town("DPMB_NBG12", "vsetin_nb")}, intro=2020,
        sprite="original box-model render (vojtechzicha): the SOR NB 12 of tools/busrender/dpmhk.py\n"
               "in a palette of zlk.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-valasske-mezirici/urbanway_12m_cng": fam(VALMEZ, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG",
        "iredo/urbanway_12m_cng", [("valmezcervena", "TQM - holding")],
        "Iveco Urbanway 12M CNG, doors 2-2-2: 10 of TQM - holding on the town lines, red with the\n"
        "white letters VALMEZ across the windows (2TD 5778, /vuz/107086).",
        rows={"valmezcervena": Z.town("UW12_CNG", "valmez_uw")}, intro=2021,
        sprite="original box-model render (vojtechzicha): the Urbanway 12M of tools/busrender/dpmhk.py\n"
               "in a palette of zlk.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-valasske-mezirici/bmc_neocity_9_cng": fam(VALMEZ, "BMC_Neocity_9_CNG", "BMC Neocity 9 CNG",
        "praha/bmc_neocity_8_5", [("valmezcervena", "TQM - holding")],
        "BMC Neocity 9 CNG (engine_type diesel, no smoke), doors 1-2: 2 of TQM - holding on line\n"
        "10, red with the letters VALMEZ (2TE 5644, /vuz/109048).",
        rows={"valmezcervena": Z.neocity9}, intro=2022, role=MIDI, smoke=None,
        sprite="original box-model render (vojtechzicha): the Neocity of tools/busrender/praha_small.py\n"
               "half a metre longer, painted by zlk.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-uherske-hradiste/citaro_c2_k": fam(UHRADISTE, "Citaro_C2_K", "Mercedes-Benz Citaro C2 K",
        "pid/citaro_c2_k", [("poulickacervena", "ZDS Psota")],
        "Mercedes-Benz Citaro C2 K, doors 2-2-2: 9 of ZDS Psota on the town lines, the red\n"
        "\"Poulička\" livery (3BM 2324, /vuz/138469).",
        rows={"poulickacervena": Z.man_rule(Z.PoulickaCitaro, 7)}, role=MIDI,
        sprite="original box-model render (vojtechzicha): praha_man.CitaroC2K painted by zlk.py;\n"
               "regenerate with tools/busrender/idsjmk.py."),
    "mhd-uherske-hradiste/lions_city_10e": fam(UHRADISTE, "Lions_City_10E", "MAN Lion's City 10E",
        "pid/lions_city_10e", [("poulickacervena", "ZDS Psota")],
        "MAN Lion's City 10E (NL 326, battery-electric), doors 2-2-0: 4 of ZDS Psota on the town\n"
        "lines, the red \"Poulička\" livery (EL4 02EB, /vuz/140198, photo mhdfoto.cz 87142).",
        rows={"poulickacervena": Z.man_rule(Z.PoulickaMan, 7)}, role=MIDI,
        sprite="original box-model render (vojtechzicha): praha_man.LionsCity10E painted by zlk.py;\n"
               "regenerate with tools/busrender/idsjmk.py."),
    "mhd-kromeriz/lions_city_12e": fam(KROMERIZ, "Lions_City_12E", "MAN Lion's City 12E",
        "idsjmk/lions_city_12c_hybrid", [("kromerizbilocervena", "Kroměřížské technické služby")],
        "MAN Lion's City 12E (NL 326, battery-electric), doors 2-2-2: 2 of 4 planned of Kroměřížské\n"
        "technické služby since May 2026, the town livery (EL6 48FJ, /vuz/148710). Capacity as the\n"
        "12C hybrid.",
        rows={"kromerizbilocervena": Z.man_centred(Z.Kromeriz12E)}, intro=2020, cost=950000,
        weight=13, runningcost=20, engine_type="battery", power=240, smoke=None,
        sprite="original box-model render (vojtechzicha): class Kromeriz12E of\n"
               "tools/busrender/zlk.py on the boxes of praha_man.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-kromeriz/lions_city_12c_hybrid": fam(KROMERIZ, "Lions_City_12C_Hybrid",
        "MAN Lion's City 12C EfficientHybrid", "idsjmk/lions_city_12c_hybrid",
        [("kromerizbilocervena", "Kroměřížské technické služby")],
        "MAN Lion's City 12C EfficientHybrid (NL 330), doors 2-2-2: 2 of Kroměřížské technické\n"
        "služby (2024) in the town livery (7Z6 8808 before its advert wrap, /vuz/118799; both\n"
        "carry one now, which gets no object).",
        rows={"kromerizbilocervena": Z.man_centred(Z.KromerizHybrid)},
        sprite="original box-model render (vojtechzicha): class KromerizHybrid of\n"
               "tools/busrender/zlk.py on the boxes of praha_man.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-kromeriz/volvo_7900_hybrid": fam(KROMERIZ, "Volvo_7900_Hybrid", "Volvo 7900 Hybrid",
        "idsjmk/lions_city_12c_hybrid", [("stibsedohneda", "Kroměřížské technické služby")],
        "Volvo 7900 LH hybrid, doors 2-2-2, 34 + 63 places, Volvo D5K 177 kW: 2 of Kroměřížské\n"
        "technické služby since 2021. They never wore the town livery: both carry adverts over the\n"
        "grey-brown metallic of STIB Brussels, which shows between two wraps (4SZ 3292, /vuz/94474,\n"
        "photo of 5 May 2023).",
        rows={"stibsedohneda": Z.man_centred(Z.Volvo7900H)}, intro=2013, payload=97, power=177,
        sprite="original box-model render (vojtechzicha): class Volvo7900H of\n"
               "tools/busrender/zlk.py on the boxes of praha_man.py; regenerate with tools/busrender/idsjmk.py."),
    "mhd-kromeriz/urbanway_12m_cng": fam(KROMERIZ, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG",
        "iredo/urbanway_12m_cng", [("kromerizcervenobila", "Kroměřížské technické služby")],
        "Iveco Urbanway 12M CNG, doors 2-2-2: 5 of Kroměřížské technické služby in the town livery,\n"
        "white over red (5Z9 2171, /vuz/65767). Advert wraps get no object.",
        rows={"kromerizcervenobila": Z.town("UW12_CNG", "kromeriz_uw")},
        sprite="original box-model render (vojtechzicha): the Urbanway 12M of tools/busrender/dpmhk.py\n"
               "in a palette of zlk.py; regenerate with tools/busrender/idsjmk.py."),
    "idzk/crossway_le_line_12m": fam(IDZK, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M",
        "pid/crossway_le_line_12m",
        [("tqmzluta", "TQM - holding"), ("rvskremovomodra", "ARRIVA autobusy"), ("arrivatyrkysova", "ARRIVA autobusy")],
        "Iveco Crossway LE LINE 12M low-entry interurban: 42 of TQM - holding (Valašské Meziříčí,\n"
        "Rožnov) in the operator's yellow with the red and blue stripe (1TX 9346, /vuz/95950, doors\n"
        "1-2-0) and ARRIVA autobusy 6E0 6513 (Zlín, line 250) still in the cream-blue of RVS\n"
        "(/vuz/65799); ARRIVA's 2TU 0870 (line 160, /vuz/53228) in the old turquoise-cream. The white\n"
        "ones are the VZ-IREDO object, Z-Group's graphic the VZ-ODIS one.",
        coach(Z.TqmLE12)),
    "idzk/crossway_le_line_14_5m": fam(IDZK, "Crossway_LE_Line_14_5M", "Iveco Crossway LE LINE 14,5M",
        "pid/crossway_le_line_14_5m", [("tqmzluta", "TQM - holding")],
        "Iveco Crossway LE LINE 14,5M, three axles: 4 of TQM - holding, Rožnov pod Radhoštěm,\n"
        "lines 120 and 979 (1TX 9350, /vuz/95137), yellow, doors 1-2-0.", coach(Z.TqmLE145)),
    "idzk/crossway_le_line_10_8m": fam(IDZK, "Crossway_LE_Line_10_8M", "Iveco Crossway LE LINE 10,8M",
        "pid/crossway_le_line_10_8m", [("tqmzluta", "TQM - holding")],
        "Iveco Crossway LE LINE 10,8M: 2 of TQM - holding, Valašské Meziříčí, line 630 (9T7 1465,\n"
        "/vuz/55546), yellow, doors 1-2-0.", coach(Z.TqmLE108)),
    "idzk/crossway_le_line_13m": fam(IDZK, "Crossway_LE_Line_13M", "Iveco Crossway LE LINE 13M",
        "pid/crossway_le_line_13m", [("zelena", "Z-Group bus", "zelena-zlk")],
        "Iveco Crossway LE LINE 13M, two axles: 14 of Z-Group bus (Kroměříž, Vsetín, Holešov; ex\n"
        "Slovakia), plain green (3K7 9527, /vuz/45772).", coach(P._CrosswayLELine13)),
    "idzk/crossway_le_city_10_8m": fam(IDZK, "Crossway_LE_City_10_8M", "Iveco Crossway LE CITY 10,8M",
        "mhd-zabreh/crossway_le_city_10_8m", [("idzk", "ČSAD BUS Uherské Hradiště")],
        "Iveco Crossway LE CITY 10,8M, doors 2-2-1: 3 of ČSAD BUS Uherské Hradiště on line 300 in\n"
        "the kraj's own IDZK livery (7Z5 0793, /vuz/119008).", coach(CrosswayLECity108Zabreh)),
    "idzk/irisbus_crossway_le_12m": fam(IDZK, "Irisbus_Crossway_LE_12M", "Irisbus Crossway LE 12M",
        "iredo/irisbus_crossway_le_12m", [("krodosmodrobila", "Z-Group bus")],
        "Irisbus Crossway LE 12M: 4 of Z-Group bus, Kroměříž, still in the blue-white of KRODOS\n"
        "BUS (4Z6 7697, /vuz/30666).", coach(M.IrisbusCrosswayLE)),
    "idzk/lions_city_nl273_cng": fam(IDZK, "Lions_City_NL273_CNG", "MAN NL 273 Lion's City CNG",
        "brno/lions_city_nl283", [("ekobus", "ČSAD BUS Uherské Hradiště")],
        "MAN NL 273 Lion's City CNG (E 2876, 200 kW; engine_type diesel, no smoke), doors 2-2-2: 2\n"
        "of ČSAD BUS Uherské Hradiště, line 374, in the operator's Ekobus graphics (6Z1 4804,\n"
        "/vuz/72974).",
        rows={"ekobus": Z.man_centred(Z.EkobusMan)}, intro=2007, power=200, smoke=None,
        sprite="original box-model render (vojtechzicha): class EkobusMan of\n"
               "tools/busrender/zlk.py on the boxes of praha_man.py; regenerate with tools/busrender/idsjmk.py."),
    # ------------------------------------------------------------ plk.py (Plzeňský kraj, ARRIVA)
    "idpk/crossway_le_line_10_8m": fam(IDPK, "Crossway_LE_Line_10_8M", "Iveco Crossway LE LINE 10,8M", "pid/crossway_le_line_10_8m",
        [("plzenskykraj", "ARRIVA")],
        "Iveco Crossway LE LINE 10,8M, doors 1-2-0: the commonest bus of the kraj (2020, 178 on the timetable\n"
        "session's pages of December 2026).", PK.Crossway108, intro=2020),
    "idpk/lions_city_le_el293": fam(IDPK, "Lions_City_LE_EL293", "MAN Lion's City LE (EL 293)", "idsjmk/lions_city_le_el293",
        [("plzenskykraj", "ARRIVA")], "MAN EL 293 Lion's City LE, doors 1-2-0 (drawn 2-2-0 like the one of IDS JMK): 92 buses.",
        rows={"plzenskykraj": man_rows(PK.man(JLionsCityLE), livery="A")}, intro=2020,
        sprite="original box-model render (vojtechzicha): PK.man on JLionsCityLE of\n"
               "tools/busrender/idsjmk.py (praha_man.py old-generation body), paint of tools/busrender/plk.py."),
    "idpk/setra_s_418_le_business": fam(IDPK, "Setra_S_418_LE_business", "Setra S 418 LE business", "pid/setra_s_418_le_business",
        [("plzenskykraj", "ARRIVA")], "Setra S 418 LE business, 14.6 m, three axles: 37 buses.", PK.Setra418, intro=2020),
    "idpk/setra_s_416_le_business": fam(IDPK, "Setra_S_416_LE_business", "Setra S 416 LE business", "pid/setra_s_415_le_business",
        [("plzenskykraj", "ARRIVA")], "Setra S 416 LE business, 13.04 m on two axles: 29 buses. The S 415 LE lengthened between the axles;\n"
        "capacity, weight and price between the S 415 and the S 418.",
        PK.Setra416, intro=2020, length=9, payload=97, weight=12, cost=710000, runningcost=28, fixed_cost=145),
    "idpk/dekstra_le_37": fam(IDPK, "Dekstra_LE_37", "Dekstra LE 37", "iredo/dekstra_le_37", [("plzenskykraj", "ARRIVA")],
        "Iveco-Dekstra LE 37, 7.7 m, doors 1-2: 12 buses.", rows={"plzenskykraj": PK.dekstra}, role=("midibus", "midibus"), intro=2020,
        copyright="VTPsim",
        sprite="VTPsim's LE 37 art (the Tábor Dekstra LF 38 sheet) repainted zone by zone by\ntools/busrender/plk.py on khk_small.py."),
    "idpk/rosero_first": fam(IDPK, "Rosero_First", "Rošero First", "iredo/rosero_first", [("plzenskykraj", "ARRIVA")],
        "Rošero-P First: 4 buses. No photo seen; the paint is assumed from the kraj's other buses.",
        rows={"plzenskykraj": PK.rosero}, role=("midibus", "midibus"), intro=2020, copyright="VTPsim",
        sprite="VTPsim's Rošero First art repainted zone by zone by\ntools/busrender/plk.py on khk_small.py."),
    "idpk/setra_s_518_le": fam(IDPK, "Setra_S_518_LE", "Setra S 518 LE", "pid/setra_s_418_le_business", [("plzenskykraj", "ARRIVA")],
        "Setra S 518 LE, 14.6 m, three axles: 3 buses. The S 418 body with the MultiClass 500 front. No photo\n"
        "seen; the paint is assumed from the kraj's other buses.", PK.Setra518, intro=2022),
    # ------------------------------------------------------------ kvkraj.py (Karlovarský kraj)
    "idok/rosero_first_cng": fam(IDOK, "Rosero_First_CNG", "Rošero First FCLLI CNG", "odis/rosero_first_cng", [("karlovarskykraj", "Dopravní podnik Karlovy Vary, VV autobusy, Cvinger bus, ZEPRA")],
        "Rošero-P First FCLLI CNG (CNG; engine_type diesel, no smoke), 8.04 m, 20 seats and 9 standing places: the kraj's own\n"
        "small buses, 109 of them in service since 1 January 2024. White with the kraj's sign.", rows={"karlovarskykraj": KV.rosero}, role=("midibus", "midibus"),
        intro=2024, intro_month=1, payload=29, power=100, copyright="VTPsim",
        sprite="VTPsim's Rošero First art repainted by\ntools/busrender/kvkraj.py on khk_small.py."),
    "idok/sor_icng_10_5": fam(IDOK, "SOR_ICNG_10_5", "SOR ICNG 10,5", "odis/sor_icng_10_5", [("karlovarskykraj", "Dopravní podnik Karlovy Vary and small operators")],
        "SOR ICNG 10,5 (CNG; engine_type diesel, no smoke), doors 1-2-0, 37 seats and 42 standing places: the kraj's own buses,\n"
        "61 of them in service since 1 January 2024. White with the kraj's sign; the front of 2023 with the silver brow.", KV.SorICNG105, intro=2024, intro_month=1, payload=79, power=206),
    "idok/crossway_le_line_14_5m": fam(IDOK, "Crossway_LE_Line_14_5M", "Iveco Crossway LE LINE 14,5M", "pid/crossway_le_line_14_5m", [("karlovarskykraj", "Dopravní podnik Karlovy Vary")],
        "Iveco Crossway LE LINE 14,5M mild hybrid with the face of 2024, 60 seats: 6 buses of Dopravní podnik Karlovy Vary since\n"
        "January 2025, in the kraj's white with its signs (busportal 20504).", KV.KCrossway145, intro=2025, intro_month=1),
    "idok/crossway_le_line_12m": fam(IDOK, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M", "pid/crossway_le_line_12m_hybrid", [("karlovarskykraj", "Dopravní podnik Karlovy Vary")],
        "Iveco Crossway LE LINE 12M mild hybrid with the face of 2024, 45 seats: 7 buses of Dopravní podnik Karlovy Vary since\n"
        "January 2025, in the kraj's white with its signs (busportal 20504).", KV.KCrossway, intro=2025, intro_month=1),
    "idok/sor_icn_12_3": fam(IDOK, "SOR_ICN_12_3", "SOR ICN 12,3", "iredo/sor_icn_12_3", [("karlovarskykraj", "Dopravní podnik Karlovy Vary")],
        "SOR ICN 12,3, 45 seats: 7 buses of Dopravní podnik Karlovy Vary since January 2025. White with the kraj's signs by the\n"
        "words of busportal 20504; no photo seen.", KV.SorICN123, intro=2025, intro_month=1),
    # ------------------------------------------------------------ lbkraj.py (Liberecký kraj, 28 Dec 2026; words of the bus register, no photographs seen)
    "idol/sor_cn_9_5": fam(IDOL, "SOR_CN_9_5", "SOR CN 9,5", "iredo/sor_cn_9_5", [("buslinezelena", "BusLine LK")],
        "SOR CN 9,5: five buses of BusLine LK of 2014 in its older green (5L1 1204, 1205, 1206, 1215; 5L1 1201 on the town lines of\n"
        "Česká Lípa).", type("LSorCN95", (M.SorCN95,), {"KHK_STICKER": False}), intro=2014),
    "idol/sor_cn_10_5": fam(IDOL, "SOR_CN_10_5", "SOR CN 10,5", "iredo/sor_cn_10_5", [("zluta", "ČSAD Liberec", "zluta-idol")],
        "SOR CN 10,5: ČSAD Liberec 8T8 7603 and 8T8 7604 (2013), yellow by the register's word.",
        type("LSorCN105", (M.SorCN105,), {"KHK_STICKER": False}), intro=2013),
    "idol/irisbus_crossway_le_12m": fam(IDOL, "Irisbus_Crossway_LE_12M", "Irisbus Crossway LE 12M", "iredo/irisbus_crossway_le_12m", [("cervena", "BusLine LK", "cervena-idol")],
        "Irisbus Crossway LE 12M: BusLine LK 6L3 3350 and 6L3 3363 (2012), red by the register's word; their white IDOLKA and\nSíťovka stickers are left out.",
        type("LIrisbusLE", (M.IrisbusCrosswayLE,), {"KHK_STICKER": False}), intro=2012),
    "idol/crossway_le_city_14_5m": fam(IDOL, "Crossway_LE_City_14_5M", "Iveco Crossway LE CITY 14,5M", "idsok/crossway_le_city_14_5m", [("zluta", "BusLine LK", "zluta-idol")],
        "Iveco Crossway LE CITY 14,5M: BusLine LK 6L4 5916 (2020, Jablonec), yellow by the register's word.",
        type("LCity145", (M.CrosswayLECity145,), {"KHK_STICKER": False}), intro=2020),
    "idol/intouro_ii_m": fam(IDOL, "Intouro_II_M", "Mercedes-Benz Intouro II M", "iredo/mercedes_intouro", [("idol", "ČSAD Liberec")],
        "Mercedes-Benz Intouro II M: ČSAD Liberec 7L0 8633 and 7L0 8651 (2018, Frýdlant), white with the red IDOL stickers; drawn on\n"
        "the body of the first Intouro (12.14 m).", type("LIntouroII", (CM.MercedesIntouro,), {"KHK_STICKER": False}), intro=2018),
    "idol/setra_s_517_hd": fam(IDOL, "Setra_S_517_HD", "Setra S 517 HD", "iredo/setra_s_517_hd", [("litourcervena", "LI TOUR")],
        "Setra S 517 HD: three coaches of LI TOUR (DMD 00016 of 2024 on line 000383), red with the operator's name by words.", PC.SetraS517HD, role=COACH),
    "idol/tourismo_17_rhd": fam(IDOL, "Tourismo_17_RHD", "Mercedes-Benz Tourismo 17 RHD", "idzk/lions_coach_l", [("sedametaliza", "D.M.D-GROUP", "seda-idol")],
        "Mercedes-Benz Tourismo 17 RHD, 14 m, three axles: two of D.M.D-GROUP (DMD 00007 of 2014 on line 000027), grey metallic by\n"
        "the register's word. Figures as the Lion's Coach L.", coach(LK.TourismoRHD17), role=COACH, intro=2014),
    # ------------------------------------------------------------ pak_coaches.py (Pardubický kraj, Prague)
    "iredo/karosa_axer": fam(IREDO, "Karosa_Axer", "Karosa Axer", "mhd-nova-paka/karosa_axer", [("transisere", "POASS")],
        "Karosa Axer 12,8M (C 956.1076), high floor, drawn as the 12M like the one of Nová Paka: POASS\n"
        "Technologies 9AB 0088 on line 680075 Polička - Chrudim - Praha, still in the paint of the\n"
        "French Transisère network (Commons photo of its sister no. 811).", PC.AxerTransisere),
    "iredo/setra_s_415_h": fam(IREDO, "Setra_S_415_H", "Setra S 415 H", "iredo/mercedes_intouro", [("bila", "CAR-TOUR", "bila-idsok")],
        "Setra S 415 H high-floor intercity, 12.2 m, two axles, doors 1-1-0 (assumed): 7AD 2324 on the\n"
        "Holicko lines (650612, 650615, 650680), white by the register's word. Shape after Commons\n"
        "photos of the type; figures as the Intouro of the same size.", PC.SetraS415H, intro=2006),
    "iredo/irisbus_evadys_h_12m": fam(IREDO, "Irisbus_Evadys_H_12M", "Irisbus Evadys H 12M", "iredo/evadys_12m", [("bila", "Michal Pelc", "bila-idsok")],
        "Irisbus Evadys H 12M, doors 1-2-0, plain white: Michal Pelc 7SC 3485 on coach line 169230; it stands for\n"
        "the operator's Evadys H 12,8M 7Z0 2714 (line 169221) too. White by the register's word; body after\n"
        "the photos of RETROBUS 1TD 1432.", coach(JC.EvadysH12), intro=2008, power=280),
    "iredo/setra_s_417_ul": fam(IREDO, "Setra_S_417_UL", "Setra S 417 UL", "iredo/setra_s_419_ul", [("zelenoseda", "CAR-TOUR")],
        "Setra S 417 UL high-floor intercity, 14.05 m, three axles (tag axle), doors 1-2-0: CAR-TOUR 7E4\n"
        "5006 (2013, from Sweden in 2024) on the coach line 610001 Hradec Králové - České Budějovice, green\n"
        "with a silver-grey rear (register vuz/120673).", PC.SetraS417UL, intro=2006),
    "iredo/setra_s_416_gt_hd_2": fam(IREDO, "Setra_S_416_GT_HD_2", "Setra S 416 GT-HD/2", "idzk/setra_s_415_gt_hd",
        [("girardotzelena", "VOVA AD")],
        "Setra S 416 GT-HD/2, 13.02 m, two axles: VOVA AD 1AA Y544 on line 000174, green with white\n"
        "stripes by the register's words; the green from a Commons photo of a Girardot coach, the place\n"
        "of the stripes assumed.", PC.SetraS416GTHD2, role=COACH, intro=2008, length=9),
    "iredo/setra_s_515_hd": fam(IREDO, "Setra_S_515_HD", "Setra S 515 HD", "dpp/tourismo_rhd",
        [("tad", "TAD"), ("ptransportbila", "P-transport")],
        "Setra S 515 HD (ComfortClass 500), 12.3 m, two axles, doors 1-1-0: TAD 8H1 7124 and 8H3 3370 (busphoto 745416),\n"
        "P-transport 7H7 9774 (638174). Figures as the Tourismo of the same size.", PC.SetraS515HD, role=COACH, intro=2013),
    "iredo/setra_s_516_hd_3": fam(IREDO, "Setra_S_516_HD_3", "Setra S 516 HD/3", "idzk/tourismo_16_rhd", [("tad", "TAD")],
        "Setra S 516 HD/3 (ComfortClass 500), 13.1 m, three axles: TAD 7H8 8668 and TAD 30LET (busphoto 736560).\n"
        "Figures as the Tourismo 16.", PC.SetraS516HD3, role=COACH, intro=2013),
    "iredo/setra_s_517_hd": fam(IREDO, "Setra_S_517_HD", "Setra S 517 HD", "idzk/lions_coach_l",
        [("tad", "TAD"), ("bila", "CAR-TOUR, A-EXPRESS", "bila-idsok")],
        "Setra S 517 HD (ComfortClass 500), 14.05 m, three axles: seven of TAD (busphoto 636868 of 7H6 9444), the white\n"
        "ones of CAR-TOUR (743065) and A-EXPRESS 9AV 6490 on line 000217. Figures as the Lion's Coach L.", PC.SetraS517HD,
        role=COACH, intro=2013),
    "iredo/lions_intercity_le_12": fam(IREDO, "Lions_Intercity_LE_12", "MAN Lion's Intercity LE 12", "praha/lions_intercity_le_12",
        [("bila", "ZDAR")],
        "MAN Lion's Intercity LE 12: ZDAR 7J4 4443, white by the register's word.", rows={"bila": man_rows(PC.WhiteIntercityLE, "A")},
        sprite="original box-model render (vojtechzicha): WhiteIntercityLE of\ntools/busrender/pak_coaches.py on the praha_man.py body."),
    "praha/setra_s531dt": fam(PRAHA, "Setra_S531DT", "Setra S 531 DT", "regiojet/setra_s531dt",
        [("vinovametaliza", "REGABUS"), ("fialovametaliza", "Katev")],
        "Setra S 531 DT double-decker on the long lines through Prague: REGABUS 1AH S737 (000063 Plzeň -\n"
        "Praha - Brno - Rachiv), Katev 9AS 3218 and 9AT 3276 (000329 Plzeň - Praha - Brno - Chişinău). One\n"
        "metallic colour each by the register's words, no photo seen; the shades are assumptions.",
        role=COACH, rows={"vinovametaliza": PC.REGABUS, "fialovametaliza": PC.KATEV},
        sprite="original box-model render (vojtechzicha): the RegioJet body of rj_busmodels.py without\nRegioJet's graphics (tools/busrender/pak_coaches.py)."),
    "praha/setra_s431dt": fam(PRAHA, "Setra_S431DT", "Setra S 431 DT", "regiojet/setra_s531dt",
        [("cernametaliza", "NOBLESS LINE"), ("sedametaliza", "DMD")],
        "Setra S 431 DT double-decker (TopClass 400) on the long lines: NOBLESS LINE N0B LESS3, black (000050 Praha -\n"
        "Plzeň - Bern), and DMD 00012, grey metallic (000211). No photograph seen; drawn on the S 531 DT's body.",
        role=COACH, intro=2002, rows={"cernametaliza": PC.NOBLESS, "sedametaliza": PC.DMD},
        sprite="original box-model render (vojtechzicha): the RegioJet body of rj_busmodels.py without\nRegioJet's graphics (tools/busrender/pak_coaches.py)."),
    "idzk/lions_coach_l": fam(IDZK, "Lions_Coach_L", "MAN Lion's Coach L", "odis/lions_coach_l",
        [("bila", "BOBOSPED"), ("modra", "BOBOSPED")],
        "MAN RHC 444 Lion's Coach L, 13.9 m, tag axle: BOBOSPED BUS B0B04 (2015) on line 802\n"
        "Brno - Zlín - Valašské Klobouky, plain white, and the RHC 484 BUS B0B03 (2015), deep blue.",
        coach(R.LionsCoachL), role=COACH, intro=2015, power=324),
    "idzk/tourliner_n2216_3_shdl": fam(IDZK, "Tourliner_N2216_3_SHDL", "Neoplan Tourliner N 2216/3 SHDL",
        "odis/lions_coach_l", [("bila", "BOBOSPED")],
        "Neoplan N 2216/3 SHDL Tourliner, 13.9 m, tag axle: BOBOSPED BUS B0B05 (2019) on line 802\n"
        "Brno - Zlín - Valašské Klobouky, plain white. No photo of it on the register; the body\n"
        "follows the two-axle Tourliner 4SD 4198 (photo 455860), its engine (338 kW) too.",
        coach(JC.TourlinerSHDL), role=COACH, intro=2019, power=338),
    "idzk/jetliner_c": fam(IDZK, "Jetliner_C", "Neoplan Jetliner C", "odis/magelys_pro_12_2m",
        [("cervena", "BOBOSPED", "boboexpress"), ("bezovametaliza", "BOBOSPED")],
        "Neoplan Jetliner C, 13.1 m, two axles, doors 1-1-0: BOBOSPED B0B 0BUS3 (2016, ex Slovak\n"
        "Lines) on line 802 Brno - Zlín - Valašské Klobouky, red with the black boboexpress\n"
        "lettering (photo vhdfoto 40209). The register gives no engine or length; 294 kW as the\n"
        "Magelys and 13.1 m are assumptions.",
        coach(JC.JetlinerC), role=COACH, intro=2016, payload=57, length=9),
    "idzk/lions_coach": fam(IDZK, "Lions_Coach", "MAN Lion's Coach", "odis/magelys_pro_12_2m",
        [("autokaremoranzova", "BOBOSPED")],
        "MAN RHC 444 Lion's Coach, the 12 m two-axle body, doors 1-1-0: BOBOSPED B0B 0BUS2 (2016,\n"
        "ex Autokarem.cz) on line 802 Brno - Zlín - Valašské Klobouky, still in the Autokarem.cz\n"
        "orange (photos 454807, 452613).",
        coach(JC.LionsCoach12), role=COACH, intro=2016, power=324),
    "idzk/setra_s_415_gt_hd": fam(IDZK, "Setra_S_415_GT_HD", "Setra S 415 GT-HD", "dpp/tourismo_rhd",
        [("stribrnametaliza", "Z-Group bus")],
        "Setra S 415 GT-HD, 12.2 m, two axles, doors 1-1-0: Z-Group bus, Vsetín 2Z6 1844 (2006),\n"
        "the through coach Brno - Zlín - Vsetín, silver metallic (photos 409349, 316636). The\n"
        "register names the engine (OM 457 LA), not its power; 315 kW is an assumption.",
        coach(JC.SetraS415GTHD), role=COACH, intro=2006),
    "idzk/evadys_13m": fam(IDZK, "Evadys_13M", "Iveco Evadys 13M", "jikord/evadys_13m",
        [("zgroupzelena", "Z-Group bus")],
        "Iveco Evadys 13M of the 2025 model, doors 1-0-1: Z-Group bus, Vsetín 7Z9 6869 on line\n"
        "721380, white with the green landscape of July 2026 (photos 441380, 451396).",
        coach(JC.Evadys13R), power=294),
    "idzk/tourismo_rh": fam(IDZK, "Tourismo_RH", "Mercedes-Benz Tourismo RH", "dpp/tourismo_rhd",
        [("csadvsetin", "Z-Group bus")],
        "Mercedes-Benz Tourismo RH, the generation before the RHD, 12.14 m, doors 1-1-0: Z-Group\n"
        "bus (ČSAD Vsetín) 4Z3 1951 (2010) on line 721380, still in the ČSAD Vsetín paint\n"
        "(photos 123539, 123540). The register names the engine (OM 457 hLA), not its power;\n"
        "260 kW is an assumption.",
        coach(JC.TourismoRH), role=COACH, intro=2010, power=260),
    "idzk/tourismo_16_rhd": fam(IDZK, "Tourismo_16_RHD", "Mercedes-Benz Tourismo 16 RHD/2", "dpp/tourismo_rhd",
        [("bila", "Z-Group bus", "bila-idsok")],
        "Mercedes-Benz Tourismo 16 RHD/2, 13.0 m, two axles, doors 1-1-0: Z-Group bus, Kroměříž 7Z4 0230\n"
        "(2018), white by the register's word (vuz/113298); no photo of the bus seen.",
        coach(JC.TourismoRHD16), role=COACH, intro=2014, length=9),
    "idsjmk/evadys_h_12_8m": fam(JMK, "Evadys_H_12_8M", "Irisbus Evadys H 12,8M", "jikord/evadys_13m",
        [("bila", "PG-BUS")],
        "Irisbus Evadys H 12,8M, doors 1-1-0: PG-BUS 2BU 6531 (2012, from France in 2023) on line\n"
        "721370, white (photos 373817, 439604).",
        coach(JC.EvadysH), intro=2012),
    "idsjmk/irisbus_crossway_12m": fam(JMK, "Irisbus_Crossway_12M", "Irisbus Crossway 12M", "pid/irisbus_crossway_12m",
        [("tisnovbilomodra", "ex ČSAD Tišnov", "tisnov-crossway")],
        "Irisbus Crossway 12M with the wide second door, 2-2-0: 5B3 4315 (2008), ČSAD Tišnov's\n"
        "until 2021, on line 721371 in 2026 and still in the Tišnov paint (photos 138532, 71737).",
        coach(JC.CrosswayDoubleDoor), intro=2008),
    "idsjmk/futura_fhd2_129": fam(JMK, "Futura_FHD2_129", "VDL Futura2 FHD2-129", "odis/magelys_pro_12_2m",
        [("tyrkysova", "Autoexpres CZ"), ("autoexpres", "Autoexpres CZ")],
        "VDL Futura2 FHD2-129, 12.9 m, two axles, doors 1-1-0: Autoexpres CZ on line 721330, BUB\n"
        "UBUS6 in turquoise metallic and 2BV 5544 (2016) in white with green graphics. No photo of\n"
        "either on the register: both paints follow its words, the greens those of the operator's\n"
        "BUBUBUS coach (photo 330617).",
        coach(JC.FuturaFHD2), role=COACH, intro=2016, payload=57, length=9, power=271),
    "idsjmk/peugeot_expert": fam(JMK, "Peugeot_Expert", "Peugeot Expert", "praha/sprinter_519_erduman",
        [("tmaveseda", "Štěpán Kučák")],
        "Peugeot Expert van, 5.13 m, 8 passengers: Štěpán Kučák, Pohořelice 1TX 6965 (2012) on\n"
        "line 721375, dark grey. No photo on the register.", role=VAN, intro=2012,
        rows={"tmaveseda": JC.van_rows(JC.PEUGEOT_EXPERT)}, sprite=VAN_SPRITE,
        cost=70000, payload=8, weight=2, runningcost=7, fixed_cost=45, length=4, power=94),
    "regiojet/sprinter_tourer": fam(REGIOJET, "Sprinter_Tourer", "Mercedes-Benz Sprinter Tourer",
        "praha/sprinter_519_erduman", [("cervena", "STUDENT AGENCY")],
        "Mercedes-Benz Sprinter Tourer 211 CDI, a factory van with 8 passenger seats: STUDENT\n"
        "AGENCY 3BC 1057 and 3BH 3219 (from Gepard Express, August 2025) on line 721310 Brno -\n"
        "Praha airport. Plain red since December 2025 by the register; the photos (388123,\n"
        "427441) show the same red with the Gepard Express lettering.", role=VAN, intro=2023,
        rows={"cervena": JC.van_rows(JC.SPRINTER_TOURER)}, sprite=VAN_SPRITE,
        cost=110000, payload=8, weight=3, runningcost=8, fixed_cost=50, length=4, power=84),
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
    for slug, ops, *entry in f["liveries"]:
        _, len_, lcs = LIVERY[entry[0] if entry else slug]
        ops = f" · {ops}" if ops else ""                    # none: the pak is one company's own
        lines += [f"  - color: {slug}", f'    name_en: "{len_}{ops}"', f'    name_cs: "{lcs}{ops}"']
    return "\n".join(lines) + "\n"


def make(key):
    """render every livery of one family; returns its rows for the preview"""
    f = FAMILIES[key]
    d = os.path.join(REPO, f["region"][3], key.split("/")[-1], "sprites")
    os.makedirs(d, exist_ok=True)
    rows_all = []
    for slug, _, *entry in f["liveries"]:
        rows = (f["rows"][slug]() if slug in f["rows"] else
                [row_for(f["model"], LIVERY[entry[0] if entry else slug][0])])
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
            print("wrote", key, [lv[0] for lv in f["liveries"]])
            if prev:
                preview(rows, os.path.join(prev, f"{key.replace('/', '-')}.png"), z=4)


if __name__ == "__main__":
    main(sys.argv[1:])

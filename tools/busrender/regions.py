"""Buses of the neighbouring regions that work PID lines in Středočeský kraj:
render the sprite sheets and write the family.yaml of every family.

    python tools/busrender/regions.py [family ...] [--yaml] [--preview DIR]

Packaging (owner, 2026-11-02): one pak per region, like VZ-IREDO / VZ-ODIS,
one object per type x livery shared by every operator that runs it; the
operator appears only in the livery display name. A plain white bus uses the
existing white object (VZ-IREDO / VZ-DPPraha) and a PID grey-red one the
VZ-PID object; these paks hold only the regions' and operators' own paint.

    idol/     agency IDOL   -> VZ-IDOL-bus     Liberecký kraj (IDOL)
    jikord/   agency JIKORD -> VZ-JIKORD-bus   Jihočeský kraj (IDESKA)
    duk/      agency DUK    -> VZ-DUK-bus      Ústecký kraj (DÚK)
    vdv/      agency VDV    -> VZ-VDV-bus      Kraj Vysočina (VDV, Veřejná doprava Vysočiny)
    odis/     agency ODIS   -> VZ-ODIS-bus     only the touring coaches of long-distance lines from
                                               Moravskoslezský kraj; the regional buses are odis.py's

Scope: the buses the PID live map showed on the twelve Středočeský okres
sheets on 2026-11-02 (fleet desk request of simutrans-timetable-4d), paint
checked on seznam-autobusu.cz the same day; widened on 2026-11-03 (owner:
"if something exists in the real PID, it should be modeled") to every
region's paint the register gives for the buses on those sheets.

Bodies and liveries are those of iredo_models.py / iredo_coachmodels.py (the
coach pipeline, the low shape), with the liveries and the few new bodies
below. No KHK sticker on any of them.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import iredo_models as M                       # noqa: E402
import iredo_coachmodels as CM                 # noqa: E402
from iredo_models import BLACK, Sh             # noqa: E402
from rj_buses import row_for                   # noqa: E402
from rj_buscommon import save_rows, preview    # noqa: E402
from iredo import fields, BUS, MIDI            # noqa: E402
import praha_busair as BA                      # noqa: E402  (the Lion's Regio face)
import jhkraj as JH                            # noqa: E402  (GW BUS, IDESKA on the buses of 2026)

WHITE = (0xF2, 0xF2, 0xF0)


def _decal(bus, x, k, right, x0, top, fig, colours):
    """a pixel decal laid out in screen columns from real x0 (its front end),
    reading left to right as seen on both sides; top = its top row"""
    r = top - k
    if not 0 <= r < len(fig):
        return None
    w = len(fig[0]) * bus.pw()
    if right:
        c = bus.colidx(x, x0 + w, backwards=True)
    else:
        c = bus.colidx(x, x0)
    row = fig[r]
    if 0 <= c < len(row) and row[c] != ".":
        return colours[row[c]]
    return None


def sill(bus, x):
    band = bus.band_at(x)
    return band[0] if band else bus.R_BAND0


# ====================================================================== liveries
class Idol(M.Livery):
    """IDOL (Liberecký kraj): white, the red IDOL ring with 'idol' and the red
    'Liberecký kraj' stripes logo under the windows behind the front door, a
    red IDOL mark on the lower front (left) and rear. BusLine LK 270 (photo
    seznam-autobusu 433880), 258 (432066 / 432067); ČSAD Liberec 643 / 777
    ('červený polep IDOL'). No KHK sticker."""
    slug = "idol"
    sticker = False
    RED = (0xD7, 0x1F, 0x26)
    # as seen, front end on the left: 'Liberecký kraj' stripes, gap, ring + 'idol'
    LOGO = ["r.r.....rr.rr.r",
            ".r.r...r..rr.rr"]

    def side(self, bus, x, k, right):
        top = sill(bus, x) - 2
        x0 = bus.axles[0] + 0.45
        return _decal(bus, x, k, right, x0, top, self.LOGO, {"r": self.RED})

    def front(self, bus, v, k):
        return self.RED if k == 3 and -0.95 <= v < -0.55 else None

    def rear(self, bus, v, k):
        return self.RED if k == 3 and 0.50 <= v < 0.90 else None


class Ideska(M.Livery):
    """IDESKA (Jihočeský kraj, 2026): dark petrol green body and roof, the
    glazing band black up to the roof edge, a bright green stroke across the
    upper glazing over the rear axle that drops to a green bar at the rear
    corner, white IDESKA lettering on the lower side, the lower front petrol
    green under a black band. ČSAD AUTOBUSY České Budějovice 17271 (Evadys
    13M, 2026, photo seznam-autobusu 453150)."""
    slug = "ideska"
    sticker = False
    body = (0x0A, 0x62, 0x64)
    roof = (0x1C, 0x78, 0x76)
    ac = (0x1C, 0x78, 0x76)
    seam = (0x08, 0x50, 0x52)
    cant = True
    GREEN = (0x4E, 0xB0, 0x3E)
    disp = (0x62, 0xD6, 0x4A)                           # green LED destination display
    TEXT = ["w.ww.ww.ww.w.w.ww",
            "w.ww.ww..w.ww..ww"]

    def side(self, bus, x, k, right):
        if getattr(bus, "IDESKA_2026", False):
            return JH.ideska_side(self, bus, x, k, right)
        L = bus.real_len
        band = bus.band_at(x)
        k0, k1 = band if band else (bus.R_BAND0, bus.R_TOP)
        # the stroke (a foil over the upper glazing on the bus) drawn on the cant
        # over the rear axle, and the green bar down the rear corner
        if k >= k1:
            return self.GREEN if 0.58 * L <= x < 0.80 * L else BLACK
        if x >= L - 1.15 and 1 <= k < k0 - 1:
            return self.GREEN
        x0 = bus.axles[1] - 0.6 - len(self.TEXT[0]) * bus.pw()
        return _decal(bus, x, k, right, x0, k0 - 2, self.TEXT, {"w": WHITE})

    def front(self, bus, v, k):
        return WHITE if k == 3 and abs(v) < 0.30 else None

    def rear(self, bus, v, k):
        return self.GREEN if 3 <= k <= 5 and v < -0.60 else None


class Busem(M.Livery):
    """BUSEM (ČSAD AUTOBUSY České Budějovice's brand before IDESKA): white; the big
    blue lettering of the sides is drawn by the body mixin jhkraj.BigBusem, here
    the small one with its birds over the IVECO letters of the front and the blue
    web address on the rear (photographs P2 to P5 of registers/JHC/2026-12-28/
    lettering.md; rear: photo seznam-autobusu 273658 of 17231)."""
    slug = "busem"
    sticker = False
    BLUE = (0x1F, 0x4E, 0x9A)
    YELLOW = (0xF2, 0xC2, 0x1A)
    RED = (0xD4, 0x22, 0x2A)

    def front(self, bus, v, k):
        if k != 3 or not -0.62 <= v < 0.50:
            return None
        return self.BLUE if v < 0.25 else self.RED

    def rear(self, bus, v, k):
        return self.BLUE if k == 3 and abs(v) < 0.80 else None


class DukZelena(M.Livery):
    """DÚK (Doprava Ústeckého kraje) green: green body, lighter green roof,
    black glazing band, the black windscreen surround down to the lamps on the
    front. DSÚK 12908 (Otokar Vectio U LE, 2023, photos seznam-autobusu
    368238, 444644); the 'Na výlet' advert band left out."""
    slug = "dukzelena"
    sticker = False
    body = (0x4A, 0xAC, 0x2C)
    roof = (0x62, 0xBE, 0x44)
    ac = (0x62, 0xBE, 0x44)
    seam = (0x3C, 0x92, 0x24)
    disp = (0xF4, 0xF4, 0xF0)                           # white LED displays (Bustec)

    def rear(self, bus, v, k):
        return None


class Vdv(M.Livery):
    """VDV (Veřejná doprava Vysočiny, Kraj Vysočina): white, the black glazing
    band, panels of green and light-green chevrons on the lower side (between
    the middle door and the rear axle, and from the rear axle to the rear
    corner) and on the lower front corner, the small VDV mark behind the middle
    door. ČSAD AUTOBUSY České Budějovice 18151 (Crossway LE LINE 14,5M, photo
    seznam-autobusu 451432); the same 'bílá & polep VDV, zelené šipky' on its
    18101-18106 (LE LINE 10,8M) and ABOUT ME 18154 (14,5M), all on PID line 401
    in 2026."""
    slug = "vdv"
    sticker = False
    GREEN = (0x8C, 0xC4, 0x3E)
    LIGHT = (0xC8, 0xE2, 0x9C)
    disp = (0x62, 0xD6, 0x4A)                           # green LED displays
    led = disp                                          # the Setra faces read it under this name

    def chevron(self, bus, x, k):
        c = bus.colidx(x, 0.0)
        return self.GREEN if (c + k) % 2 == 0 else self.LIGHT

    def side(self, bus, x, k, right):
        L = bus.real_len
        b0 = sill(bus, x)
        if not 1 <= k < b0:
            return None
        if 0.56 * L <= x < 0.76 * L or 0.86 * L <= x < L - 0.20:
            return self.chevron(bus, x, k)
        if x < 0.55 and 2 <= k < b0:
            return self.chevron(bus, x, k)
        return None


class Icom(M.Livery):
    """ICOM transport white-blue ('ICOM, bílo-modrá', Pelhřimov, Jihlava,
    Humpolec): white body and roof, the black glazing band, a navy band along
    the lower side that wraps round the front and rear bumpers, the navy
    'ICOM' and the white-on-blue 'transport' on the white panel over the rear
    axle, and under the windscreen a navy strip with the white ICOM and a
    blue 'transport' box; green LED displays. Setra S 415 LE business
    7J0 8185 (2022; photos seznam-autobusu 398428, vhdfoto 23602). The thin
    light-blue line over the navy band is narrower than a pixel row and left
    out; at this size the lettering is two rows of navy strokes and a blue box; the rear was not photographed (navy bumper, as the front)."""
    slug = "icom"
    sticker = False
    NAVY = (0x1E, 0x3C, 0x8C)
    LIGHT = (0x3A, 0x6C, 0xC4)                          # the "transport" box
    bumper = NAVY
    led = (0x62, 0xD6, 0x4A)                            # green LED display (SetraFace)
    # as seen, front end on the left: the navy 'ICOM', then the 'transport' box
    LOGO = ["nnnnnnnn.llllllll",
            "n.n.n.nn.llllllll"]

    def side(self, bus, x, k, right):
        if k <= 2:
            return self.NAVY
        x0 = bus.axles[1] + 0.25
        return _decal(bus, x, k, right, x0, sill(bus, x) - 1, self.LOGO,
                      {"n": self.NAVY, "l": self.LIGHT})

    def front(self, bus, v, k):
        if k == 1 and abs(v) < 0.30:
            return None                                  # the plate
        return self.NAVY if k <= 2 else None

    def rear(self, bus, v, k):
        return self.NAVY if k <= 2 else None

    def screen_band(self, v):
        if -0.62 <= v < -0.10:
            return WHITE
        if 0.02 <= v < 0.50:
            return self.LIGHT
        return self.NAVY



class IcomZelena(Icom):
    """TRADO-BUS's Setra S 418 LE business of 2024 (ICOM group, seven buses): the
    whole body pale mint green, front, back and skirt, the roof and the roof edge
    violet-blue, the logo of Icom in blue straight on the green (busphoto 1032616,
    1033001, as described by the Vysocina timetable session, 2026-12-28)."""
    slug = "icomzelena"
    MINT = (0xB5, 0xD9, 0xBE)
    VIOLET = (0x5B, 0x70, 0xBC)
    body = MINT
    roof = VIOLET
    ac = VIOLET
    bumper = None
    seam = (0x8E, 0xB0, 0x98)

    def side(self, bus, x, k, right):
        return _decal(bus, x, k, right, bus.axles[1] + 0.25, sill(bus, x) - 1, self.LOGO,
                      {"n": self.NAVY, "l": self.LIGHT})

    def front(self, bus, v, k):
        return None

    def rear(self, bus, v, k):
        return None

    def screen_band(self, v):
        return None

for _lv in (Idol, Ideska, Busem, DukZelena, Vdv, Icom, IcomZelena):
    M.LIVERIES[_lv.slug] = _lv


def _setra5(name):
    """the Setra 500 bodies of pid.py (S 510 LE, S 515 LE) and the S 518 LE: the S 418 LE's body with the 500 front"""
    import pid as P
    if name == "518":
        return type("SetraS518LE", (P.Setra500Face, CM.SetraS418LE), {"__doc__": "Setra S 518 LE", "__module__": __name__})
    return {"515": P._SetraS515LE, "510": P._SetraS510LE}[name]


# ====================================================================== repaints
# VTPsim's midibus and Scania sheets, repainted zone by zone (odis_town.repaint,
# the artist's shading kept), for the regions' paint on bodies the box models
# don't have
def _T():
    import odis_town as T
    return T


COACH = ("coach", "zájezdový autobus")
DUK_ZONES = {"white": (DukZelena.body, DukZelena.roof)}
IDESKA_ZONES = {"white": (Ideska.body, Ideska.roof)}
MINT = (0xBC, 0xE6, 0xC6)                               # ČSAD Liberec light green
MINT_ROOF = (0xC8, 0xEC, 0xD0)
MINT_ZONES = {"white": (MINT, MINT_ROOF)}


def _side_band(colour, f0, f1, z0, z1):
    """decals(): `colour` on the side faces between body fractions f0..f1 and
    heights z0..z1 m, shaded like the paint it replaces"""
    def draw(o, paint, geo, d, r):
        T = _T()
        import numpy as np
        if d not in T.SIDE:
            return o
        o = o.copy()
        side = (geo["face"] == 4) | (geo["face"] == 5)
        for y, x in zip(*np.where(paint & side)):
            f, z = float(geo["frac"][y, x]), float(geo["z"][y, x])
            if f0 <= f < f1 and z0 <= z < z1:
                o[y, x] = colour
        return o
    return draw


def stratos_mint():
    """VTPsim's Stratos LE 37 (the Prague trikolóra sheet) all in the ČSAD
    Liberec light green, white LED displays"""
    import pid as P
    T = _T()
    return T.repaint(T.load_rows("vehicle-bus/praha/stratos_le_37/sprites/pidcervenomodrobila.png"),
                     P.z_any_light, MINT_ZONES, [[7.0, 7.5, 8.0]], None, None, None,
                     T.disp(T.LEDW, frm=(0xF0A018, 0xF7A21B, 0xECEEE4)))


def stratos_green():
    """the same in ČSAD Liberec's full green (three buses of 2015, "zelená" by the register's word, no photograph seen)"""
    old = MINT_ZONES["white"]
    MINT_ZONES["white"] = ((0x3C, 0xA0, 0x4C), (0x4A, 0xAE, 0x5A))
    try:
        return stratos_mint()
    finally:
        MINT_ZONES["white"] = old


def rosero_ideska():
    """VTPsim's Rošero First (the white Prague sheet) in the IDESKA petrol green
    with the green bar at the rear corner"""
    import pid as P
    T = _T()
    return T.repaint(T.load_rows("vehicle-bus/praha/rosero_first/sprites/bila.png"), P.z_any_light,
                     IDESKA_ZONES, [[7.0, 7.5, 8.0]], _side_band(Ideska.GREEN, 0.90, 0.99, 0.45, 1.75),
                     None, None, T.disp(Ideska.disp, frm=(0xF0A018, 0xF7A21B, 0xECEEE4)))


def citywide_duk():
    """VTPsim's pak128.cs Citywide LE suburban (frozen in src/odis/, ported as
    for pid.py) all in the DÚK green, white LED displays"""
    import pid as P
    T = _T()
    Ls = [[11.5, 12.0, 12.5]]
    return T.repaint(P.scania_port("CZ-ODIS-ScaniaCitywideLE128M_Suburban-Green", Ls)(), P.z_any_light,
                     DUK_ZONES, Ls, None, None, None,
                     T.disp(DukZelena.disp, frm=(0xF0A018, 0xF7A21B, 0xECEEE4)))


def _line13(livery):
    import pid as P
    return P._CrosswayLELine13(livery)


def duk_daily(base):
    """the Dekstra / Rošero sheet of khk_small.py all in the DÚK green"""
    import khk_small as KS

    class RDuk(KS.RLivery):
        body, roof, pod, sticker = DukZelena.body, DukZelena.roof, DukZelena.roof, False

        def side(self, px):
            return None if px.rk >= 1 else self.roof if int(round(px.h * px.H)) == 0 else KS.BLACK
    KS.RLIVERIES["dukzelena"] = RDuk
    if base == "LF38":
        return [KS.repaint_job(KS.LF38_BASE, KS.LF38_SPEC, ac=(0.70, 0.90), sticker=False, pods=False)("dukzelena")]
    return [KS.repaint_job(KS.FIRST_BASE, KS.FIRST_SPEC, sticker=False)("dukzelena")]


# ====================================================================== bodies
class CrosswayPro12(M.CrosswayLine):
    """Iveco Crossway PRO 12M: the LINE 12M body with the PRO's high window
    line, drawn as the LINE 12M with fixed windows (as CrosswayPro13)."""


class CrosswayLine108(M.CrosswayLine):
    """Iveco Crossway LINE 10,8M: high floor, doors 1-1-0, the middle door
    between the axles; the LE LINE 10,8M's length and axles."""
    real_len = 10.8
    axles = (2.60, 7.70)
    DOORS = ((0.30, 1.28, "hf"), (5.85, 6.80, "hf"))
    BAND = ((0.0, 10.8, 6, 11),)
    AC = (2.3, 5.4)

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.60, 7.05, 8.55, 9.75)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 9.85)


class IntouroL(CM.MercedesIntegroL):
    """Mercedes-Benz Intouro III L: 13.1 m, tag axle, doors 1-2-0 (the double
    middle door ahead of the drive axle), the Integro II L body with the
    Intouro face. BusLine LK 258 (2024, photos seznam-autobusu 432066 /
    432067)."""
    DOORS = ((0.30, 1.25, "hf"), (6.40, 7.60, "hf"))


class Evadys13(CM.IvecoEvadys):
    """Iveco Evadys 13M: 12.96 m, two axles, wheelbase 7.07 m (Iveco data
    sheet). 17271 shows no middle door on its right side (photo
    seznam-autobusu 453150), so doors 1-0-0."""
    real_len = 12.96
    axles = (2.66, 9.73)
    BAND = ((0.0, 12.96, 7, 12),)
    DOORS = ((0.30, 1.25, "hf"),)
    AC = (6.9, 10.8)

    def pillars(self, right):
        if right:
            return (2.60, 4.70, 6.80, 8.90, 11.00)
        return (2.60, 4.70, 6.80, 8.90, 11.00)

    def seams(self, right):
        return (4.3, 6.4, 10.6)


class VectioFace:
    """Otokar Vectio U LE front: the tall windscreen with the display behind
    its top, a black band carrying the OTOKAR letters under it, the lower
    front in body colour with the lamps at the corners (photo 368238)."""
    WS = M.SCREEN
    WS_HI = M.SCREEN_HI

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return getattr(self.lv, "disp", M.LED) if av < 0.9 else BLACK
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return self.WS_HI if k == top - 2 else self.WS
        if k == 4:
            return Sh(M.CHROME) if av < 0.30 else BLACK
        if d is not None:
            return Sh(d)
        if k == 3:
            return Sh(self.lv.body)
        if k == 2:
            return M.HEAD if av > self.W2 - 0.45 else Sh(self.lv.body)
        if k == 1:
            return M.PLATE if av < 0.28 else Sh(self.lv.bumper or self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class VectioULE(VectioFace, M.CrosswayLELine108):
    """Otokar Vectio U LE: low-entry midibus, 9.27 m (Otokar data sheet),
    doors 1-2-0 (the double door between the axles, just ahead of the rear
    wheel), the black glazing band, the A/C over the front half of the roof.
    DSÚK 12908 / 12940 / 12942 / 12943 (2023, photos seznam-autobusu 368238,
    444644)."""
    real_len = 9.27
    axles = (2.15, 6.60)
    DOORS = ((0.30, 1.20, "le"), (4.25, 5.45, "le"))
    BAND = ((0.0, 9.27, 6, 11),)
    AC = (2.0, 4.6)

    def pillars(self, right):
        if right:
            return (2.40, 3.65, 6.00, 7.50, 8.60)
        return (2.40, 3.75, 5.10, 6.45, 7.80, 8.75)

    def seams(self, right):
        return (3.4, 7.6) if right else (1.4, 3.2, 5.0, 7.6)


class MagelysPro(CM.IvecoEvadys):
    """Iveco Magelys PRO 12,2M: high-floor touring coach, 12.2 x 2.55 x 3.46 m, two
    axles, doors 1-1-0; the Evadys body (the Evadys took its front from the
    Magelys) without the black swoosh, with one long run of glazing that slopes down to the
    front corner (7M9 98000, photos seznam-autobusu 452498, 456641). No photo of
    2TU 6746 on its register page (2026-12-22)."""
    KHK_STICKER = False
    real_len = 12.2
    axles = (2.75, 8.90)
    BAND = ((0.0, 12.2, 7, 13),)
    DOORS = ((0.30, 1.20, "hf"), (7.30, 8.10, "hf"))
    AC = (5.2, 8.8)
    HATCHES = (3.2, 10.4)

    def deco(self, x, k, right):
        # the glazing falls in one slope to the lamps at the front corner
        if self.SKIRT + 1 < k < self.R_BAND0 and 0.14 < x < 0.50 + (k - 2) * 0.45:
            return BLACK
        return None

    def pillars(self, right):
        if right:
            return (2.60, 4.55, 6.50, 9.10, 10.70)
        return (2.60, 4.55, 6.50, 8.45, 10.40)


class LionsCoachL(BA.LionsRegioFace, CM.CoachBus):
    """MAN Lion's Coach L: high-floor touring coach, 13.9 x 2.55 x 3.87 m, tag axle,
    doors 1-1-0 with the middle door ahead of the drive axle, the glazing high
    over the luggage bays, the black dome over the cab and the black sweep behind the
    driver's window and the front door down to the skirt (1TC 5692, photo
    seznam-autobusu 373829)"""
    KHK_STICKER = False
    real_len = 13.9
    axles = (2.78, 9.40, 10.85)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 13.9, 8, 13),)
    DOORS = ((0.35, 1.20, "hf"), (7.90, 8.70, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    AC = (6.2, 9.4)
    AC_H = 0.16
    HATCHES = (3.8, 11.8)
    LOUVRE = (1.10, 0.25)

    def low(self):
        return dict(super().low(), hub_color=(0x9C, 0xA0, 0xA4))

    def deco(self, x, k, right):
        if self.SKIRT <= k < self.R_BAND0 and x >= 1.24:     # the black sweep behind the cab
            t = (k - 1) / (self.R_BAND0 - 2)
            if x < 1.54 + 0.95 * t * t:
                return BLACK
        a, b = self.LOUVRE
        L = self.real_len
        if not right and L - a <= x < L - b and 2 <= k < 5:
            return Sh(M.GRILLE) if k % 2 else Sh(M.GRILLE_DK)
        return None

    def roof(self, u, v):
        return BLACK if self.X(u) < 0.80 else super().roof(u, v)

    def pillars(self, right):
        if right:
            return (2.80, 5.20, 7.60, 10.60, 12.40)
        return (2.80, 5.20, 7.60, 10.00, 12.20)

    def seams(self, right):
        return (4.3, 5.9, 12.4) if right else (4.3, 5.9, 7.5, 12.4)


# ====================================================================== families
IDOL = ("IDOL", "IDOL", "IDOL", "vehicle-bus/idol")
JIKORD = ("JIKORD", "IDESKA", "IDESKA", "vehicle-bus/jikord")
DUK = ("DUK", "DÚK", "DÚK", "vehicle-bus/duk")
VDV = ("VDV", "VDV", "VDV", "vehicle-bus/vdv")
STRAKONICE = ("MHDStrakonice", "MHD Strakonice", "MHD Strakonice", "vehicle-bus/mhd-strakonice")
ODIS = ("ODIS", "ODIS", "ODIS", "vehicle-bus/odis")      # coaches of long-distance lines from MSK

LIVERY = {
    "idol": ("white, IDOL", "bílá, IDOL"),
    "ideska": ("IDESKA petrol green", "IDESKA, tmavě zelená se zelenými pruhy"),
    "busem": ("white, busem", "bílá, busem"),
    "gwbus": ("GW BUS white-blue", "GW BUS, bílo-modrá"),
    "dukzelena": ("DÚK green", "DÚK, zelená"),
    "svetlezelena": ("light green", "světle zelená"),
    "zelena": ("green", "zelená"),
    "vdv": ("VDV white, green chevrons", "VDV, bílá se zelenými šipkami"),
    "icom": ("ICOM white-blue", "ICOM, bílo-modrá"),
    "icomzelena": ("ICOM pale green, blue roof", "ICOM, světle zelená, modrá střecha"),
    "bila": ("white", "bílá"),
}


def fam(region, model, type_, name, role, liveries, flds, note, rows=None, copyright="vojtechzicha",
        sprite=None):
    """model: a box-model body class; rows: {livery slug: function returning the
    rows} for the repainted sheets (then model is None and sprite says how)"""
    return dict(region=region, model=model, type=type_, name=name, role=role,
                liveries=liveries, fields=flds, note=note, rows=rows or {}, copyright=copyright,
                sprite=sprite)


FAMILIES = {
    # ------------------------------------------------------------ IDOL
    "idol/crossway_line_13m": fam(IDOL, M.CrosswayLine13, "Crossway_Line_13M", "Iveco Crossway LINE 13M", BUS,
        [("idol", "BusLine LK, ČSAD Liberec")],
        fields(650000, 88, 100, 12, 265, 9, 2018),
        "Iveco Crossway LINE 13M high-floor interurban, two axles, doors 1-2-0. On PID\n"
        "lines (Mladoboleslavsko, Mělnicko) 2026: BusLine LK 270 (2025, photo\n"
        "seznam-autobusu 433880), white with the IDOL logos, and ČSAD Liberec 11695\n"
        "(register 'VKT, bílá', the IDOL logos on photo seznam-autobusu 435867)."),
    "idol/crossway_pro_12m": fam(IDOL, CrosswayPro12, "Crossway_Pro_12M", "Iveco Crossway PRO 12M", BUS,
        [("idol", "BusLine LK, ČSAD Liberec")],
        fields(640000, 80, 100, 11, 265, 8, 2015),
        "Iveco Crossway PRO 12M high-floor interurban, doors 1-2-0. On PID lines\n"
        "(Mladoboleslavsko) 2026: BusLine LK 305 (2017), ČSAD Liberec 643 (2015, ex ČAD\n"
        "Blansko), white with the IDOL logos. KAD's plain white one is the VZ-DPPraha\n"
        "white object."),
    "idol/intouro_iii_l": fam(IDOL, IntouroL, "Intouro_III_L", "Mercedes-Benz Intouro III L", BUS,
        [("idol", "BusLine LK")],
        fields(700000, 96, 100, 13, 260, 9, 2024),
        "Mercedes-Benz Intouro III L high-floor intercity, 13.1 m, tag axle, doors\n"
        "1-2-0. On PID lines (Mladoboleslavsko, line 720) 2026: BusLine LK 258 / 271 /\n"
        "272 (2024), white with the IDOL logos (photos seznam-autobusu 432066 / 432067)."),
    "idol/irisbus_crossway_12_8m": fam(IDOL, M.IrisbusCrossway128, "Irisbus_Crossway_12_8M",
        "Irisbus Crossway 12,8M", BUS,
        [("idol", "ČSAD Liberec")],
        fields(590000, 86, 100, 12, 243, 9, 2006),
        "Irisbus Crossway 12,8M high-floor interurban. On PID lines (line 345) 2026:\n"
        "ČSAD Liberec 777 (2012, ex Diendorfer / ABAS), white with the IDOL logos."),
    "idol/irisbus_crossway_le_10_8m": fam(IDOL, M.IrisbusCrosswayLE108, "Irisbus_Crossway_LE_10_8M",
        "Irisbus Crossway LE 10,8M", BUS,
        [("idol", "ČSAD Liberec")],
        fields(570000, 80, 100, 10, 213, 7, 2013, run=23, fixed=116),
        "Irisbus Crossway LE 10,8M low-entry. On PID lines 2026: ČSAD Liberec 642\n"
        "(live map 10642), white with the IDOL logos (photo seznam-autobusu 322625)."),
    "idol/crossway_le_line_12m": fam(IDOL, M.CrosswayLELine, "Crossway_LE_Line_12M",
        "Iveco Crossway LE LINE 12M", BUS,
        [("idol", "ČSAD Liberec")],
        fields(640000, 92, 100, 11, 243, 8, 2014, run=26, fixed=131),
        "Iveco Crossway LE LINE 12M low-entry interurban. On PID lines 2026: ČSAD\n"
        "Liberec 11611, 11645, 11697, white (register 2026-11-03), the IDOL logos as\n"
        "on every ČSAD Liberec bus of the kraj contract."),
    "idol/crossway_le_line_14_5m": fam(IDOL, M.CrosswayLELine145, "Crossway_LE_Line_14_5M",
        "Iveco Crossway LE LINE 14,5M", BUS,
        [("idol", "ČSAD Liberec")],
        fields(720000, 110, 100, 14, 265, 10, 2018, run=29, fixed=147),
        "Iveco Crossway LE LINE 14,5M, three axles. On PID lines 2026: ČSAD Liberec\n"
        "645, 654 (live map 10645, 10654), 11656 (2021), white with the IDOL logos\n"
        "(register 2026-11-03)."),
    "idol/stratos_le_37": fam(IDOL, None, "Stratos_LE_37", "SKD Iveco Stratos LE 37", MIDI,
        [("svetlezelena", "ČSAD Liberec"), ("zelena", "ČSAD Liberec")],
        fields(290000, 37, 90, 5, 132, 5, 2016, run=15, fixed=80),
        "SKD Iveco Stratos LE 37 midibus. On PID lines 2026: ČSAD Liberec 759 (live map\n"
        "10759), light green (photo seznam-autobusu 154795); 761-763 of 2015 full green by the\n"
        "register's word, no photo.",
        rows={"svetlezelena": stratos_mint, "zelena": stratos_green}, copyright="VTPsim",
        sprite="VTPsim's Stratos LE 37 (the Prague sheet, vehicle-bus/praha/stratos_le_37)\n"
               "repainted by odis_town.repaint in tools/busrender/regions.py."),
    # ------------------------------------------------------------ JIKORD
    "jikord/evadys_13m": fam(JIKORD, Evadys13, "Evadys_13M", "Iveco Evadys 13M", BUS,
        [("ideska", "ČSAD AUTOBUSY České Budějovice")],
        fields(740000, 80, 100, 13, 265, 9, 2026),
        "Iveco Evadys 13M high-floor intercity coach, 12.96 m, two axles. On PID lines\n"
        "(Příbramsko) 2026: ČSAD AUTOBUSY České Budějovice 17271 / 17272 (2026,\n"
        "Prachatice), the IDESKA scheme (photo seznam-autobusu 453150)."),
    "jikord/crossway_line_10_8m": fam(JIKORD, CrosswayLine108, "Crossway_Line_10_8M",
        "Iveco Crossway LINE 10,8M", BUS,
        [("busem", "ČSAD AUTOBUSY České Budějovice"), ("gwbus", "GW BUS")],
        fields(580000, 75, 100, 10, 210, 7, 2017),
        "Iveco Crossway LINE 10,8M high-floor interurban, doors 1-2-0. On PID lines\n"
        "(Příbramsko) 2026: ČSAD AUTOBUSY České Budějovice 17231 / 17233 (2017,\n"
        "Písek), white with the big busem lettering on both sides (7C6 9242, the operator's magazine 20,\n"
        "p. 8: door side and front). GW BUS runs 18 and more of them on the lines round České\n"
        "Budějovice (paint: busportal.cz 21459).",
        rows={"busem": lambda: [row_for(type("BusemCrosswayLine108", (JH.BigBusem, CrosswayLine108), {}), "busem")]}),
    "jikord/crossway_line_13m": fam(JIKORD, JH.busem_line13, "Crossway_Line_13M", "Iveco Crossway LINE 13M", BUS,
        [("busem", "ČSAD AUTOBUSY České Budějovice")], fields(650000, 88, 100, 12, 265, 9, 2016),
        "Iveco Crossway LINE 13M high-floor interurban, two axles, doors 1-1-0: nine and more buses of\n"
        "ČSAD AUTOBUSY České Budějovice of 2016, the big busem on both sides (7C6 1593, busphoto.eu\n"
        "223234; driver's side: the operator's magazine 24, p. 3)."),
    "jikord/crossway_le_line_10_8m": fam(JIKORD, JH.busem_le108, "Crossway_LE_Line_10_8M", "Iveco Crossway LE LINE 10,8M", BUS,
        [("busem", "ČSAD AUTOBUSY České Budějovice")], fields(590000, 80, 100, 10, 210, 7, 2014, run=24, fixed=120),
        "Iveco Crossway LE LINE 10,8M low-entry: buses of ČSAD AUTOBUSY České Budějovice of 2019-20\n"
        "(8C8 6799, 9C0 2702). Busem paint by the operator's list; no photograph of this length seen, the\n"
        "lettering is placed as on the LE 12M."),
    "jikord/dekstra_le_37": fam(JIKORD, None, "Dekstra_LE_37", "Dekstra LE 37", MIDI,
        [("busem", "ČSAD AUTOBUSY České Budějovice")], fields(300000, 37, 90, 5, 132, 5, 2021),
        "Iveco-Dekstra LE 37: two minibuses of ČSAD AUTOBUSY České Budějovice (9C2 6335, the operator's\n"
        "magazine 25, p. 5: driver's side and front; the door side after its older minibuses).",
        rows={"busem": JH.busem_dekstra}, copyright="VTPsim",
        sprite="VTPsim's LE 37 art repainted zone by zone on khk_small.py (jhkraj.busem_dekstra)."),
    # the regional buses round České Budějovice, after the list of the Jihočeský timetable session (28 Dec 2026)
    "jikord/crossway_line_12m": fam(JIKORD, JH.type_line12, "Crossway_Line_12M", "Iveco Crossway LINE 12M", BUS,
        [("gwbus", "GW BUS"), ("busem", "ČSAD AUTOBUSY České Budějovice")], fields(620000, 85, 100, 11, 235, 8, 2017),
        "Iveco Crossway LINE 12M high-floor interurban, doors 1-1-0: ten and more buses of GW BUS\n"
        "(paint: busportal.cz 21459), and four of ČSAD AUTOBUSY České Budějovice (8C3 7238, 9C0 3542) with\n"
        "the big busem as on its 13M (no photograph of a 12M by its plate).",
        rows={"busem": lambda: [row_for(JH.busem_line12, "busem")]}),
    "jikord/crossway_line_12m_2024": fam(JIKORD, JH.JCrosswayLine, "Crossway_Line_12M_2024", "Iveco Crossway LINE 12M (2024)", BUS,
        [("ideska", "GW BUS"), ("gwbus", "GW BUS")], fields(620000, 85, 100, 11, 235, 8, 2025),
        "Iveco Crossway LINE 12M with the face of 2024: GW BUS 2026 in the kraj's green and three in its\n"
        "own white and blue (1CE 2399, 1CE 2465, 1CH 8904; both on the picture of busportal.cz 21459).",
        rows={"gwbus": lambda: [row_for(JH.GwCrosswayLine2024, "gwbus")]}),
    "jikord/crossway_line_10_8m_2024": fam(JIKORD, type("JCrosswayLine108", (JH.Stroke, JH.O.CrosswayFace2024, CrosswayLine108), {"__module__": __name__}), "Crossway_Line_10_8M_2024", "Iveco Crossway LINE 10,8M (2024)", BUS,
        [("ideska", "GW BUS, COMETT PLUS")], fields(580000, 75, 100, 10, 210, 7, 2025),
        "Iveco Crossway LINE 10,8M with the face of 2024 in the kraj's green: seven buses of GW BUS\n"
        "(1CH 7963, 1CH 8272) and two of COMETT PLUS (1CF 5212, 1CJ 2436). No photograph of this length\n"
        "seen, the strokes as on the LINE 12M (busportal.cz 21459)."),
    "mhd-strakonice/lions_city_12c": fam(STRAKONICE, None, "Lions_City_12C", "MAN Lion's City 12C", BUS,
        [("bila", "ČSAD STTRANS")], fields(660000, 90, 90, 11, 243, 8, 2019, run=25, fixed=130),
        "MAN Lion's City 12C, diesel: the town buses of Strakonice (1CA 6446 white by the operator's list,\n"
        "its COOP sticker left out; 1CH 3826 under an advert). No photograph seen.",
        rows={"bila": JH.white_man12}, sprite="original box-model render (vojtechzicha): WhiteMan12 of tools/busrender/jhkraj.py on the\nLion's City body of praha_man.py."),
    "jikord/crossway_le_line_12m": fam(JIKORD, JH.type_le12, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M", BUS,
        [("gwbus", "GW BUS"), ("busem", "ČSAD AUTOBUSY České Budějovice")], fields(640000, 92, 100, 11, 243, 8, 2014, run=26, fixed=131),
        "Iveco Crossway LE LINE 12M: about eleven buses of GW BUS of 2014-2022, and ČSAD AUTOBUSY České\n"
        "Budějovice's older ones with the big busem lettering (Commons, Třeboň, autobus busem u autobusového\n"
        "nádraží (01).jpg, 2017: door side; the operator's magazine 27, p. 7: driver's side and front). Its\n"
        "plain white ones of 2022 use VZ-IREDO's bilapk.",
        rows={"busem": lambda: [row_for(JH.busem_le12, "busem")]}),
    "jikord/crossway_le_line_12m_2024": fam(JIKORD, JH.JCrosswayLE, "Crossway_LE_Line_12M_2024", "Iveco Crossway LE LINE 12M (2024)", BUS,
        [("ideska", "ČSAD AUTOBUSY České Budějovice, BusLine")], fields(640000, 92, 100, 11, 243, 8, 2025, run=26, fixed=131),
        "Iveco Crossway LE LINE 12M with the face of 2024 in the kraj's green: ČSAD AUTOBUSY České\n"
        "Budějovice from January 2026, BusLine from October 2026 (busline.cz; its first two still\n"
        "without the light green strokes). The strokes as on GW BUS's Crossway (busportal.cz 21459)."),
    "jikord/crossway_le_line_13m": fam(JIKORD, _line13, "Crossway_LE_Line_13M", "Iveco Crossway LE LINE 13M", BUS,
        [("gwbus", "GW BUS")], fields(660000, 98, 100, 12, 265, 9, 2014),
        "Iveco Crossway LE LINE 13M: two buses of GW BUS (7C6 3333, Commons photo Zliv, zastávka\n"
        "žel. st.; 8C8 9086)."),
    "jikord/crossway_le_line_14_5m": fam(JIKORD, JH.JCrosswayLE145, "Crossway_LE_Line_14_5M", "Iveco Crossway LE LINE 14,5M", BUS,
        [("ideska", "ČSAD AUTOBUSY České Budějovice")], fields(720000, 110, 100, 14, 265, 10, 2025, run=29, fixed=147),
        "Iveco Crossway LE LINE 14,5M with the face of 2024 in the kraj's green, ČSAD AUTOBUSY České\n"
        "Budějovice 2026 (its magazine Busem 33)."),
    "jikord/lions_intercity_le_12": fam(JIKORD, None, "Lions_Intercity_LE_12", "MAN Lion's Intercity LE 12", BUS,
        [("ideska", "GW BUS"), ("gwbus", "GW BUS")], fields(650000, 86, 100, 12, 243, 8, 2020, run=26, fixed=131),
        "MAN Lion's Intercity LE 12, 47 seats and 39 standing places: eight buses of GW BUS of 2026\n"
        "in the kraj's green (1CI 3295, 1CI 3764, 1CI 3948; busportal.cz 21459), and its white-blue ones of\n"
        "2022-24 (cs-dopravak.cz, zdopravy.cz: at the handover, without the red GW BUS).",
        rows={"ideska": JH.ideska_man, "gwbus": JH.gw_man}, sprite="original box-model render (vojtechzicha): IdeskaMan and GwMan of tools/busrender/jhkraj.py\non the Lion's Intercity body of praha_man.py."),
    "jikord/lions_intercity_le_13": fam(JIKORD, None, "Lions_Intercity_LE_13", "MAN Lion's Intercity LE 13", BUS,
        [("gwbus", "GW BUS")], fields(690000, 92, 100, 12, 243, 9, 2024, run=27, fixed=135),
        "MAN Lion's Intercity LE 13, 13.14 m on two axles: two buses of GW BUS of April 2024\n"
        "(cs-dopravak.cz). Capacity and price are assumed.",
        rows={"gwbus": JH.gw_man13}, sprite="original box-model render (vojtechzicha): GwMan13 of tools/busrender/jhkraj.py on\nthe Lion's Intercity body of praha_man.py."),
    "jikord/rosero_first": fam(JIKORD, None, "Rosero_First", "Rošero First FCLLI", MIDI,
        [("ideska", "BusLine jižní Čechy")],
        fields(300000, 38, 90, 6, 132, 5, 2021, run=15, fixed=82),
        "ROŠERO-P First FCLLI low-entry midibus on the Iveco Daily. On PID lines\n"
        "(Příbramsko) 2026: BusLine jižní Čechy 17011, the IDESKA scheme (register\n"
        "2026-11-03; no photo, the scheme as on the IDESKA Evadys, inferred).",
        rows={"ideska": rosero_ideska}, copyright="VTPsim",
        sprite="VTPsim's Rošero First (the white Prague sheet, vehicle-bus/praha/rosero_first)\n"
               "repainted by odis_town.repaint in tools/busrender/regions.py."),
    # ------------------------------------------------------------ VDV
    "vdv/crossway_le_line_10_8m": fam(VDV, M.CrosswayLELine108, "Crossway_LE_Line_10_8M",
        "Iveco Crossway LE LINE 10,8M", BUS,
        [("vdv", "ČSAD AUTOBUSY České Budějovice")],
        fields(590000, 80, 100, 10, 210, 7, 2014, run=24, fixed=120),
        "Iveco Crossway LE LINE 10,8M low-entry. On PID line 401 2026: ČSAD AUTOBUSY\n"
        "České Budějovice 18101, 18102, 18104, 18106, the VDV white with green chevrons\n"
        "(register 2026-11-03; drawn after 18151, photo seznam-autobusu 451432)."),
    "vdv/crossway_le_line_12m": fam(VDV, M.CrosswayLELine, "Crossway_LE_Line_12M",
        "Iveco Crossway LE LINE 12M", BUS,
        [("vdv", "ČSAD AUTOBUSY České Budějovice")],
        fields(720000, 81, 100, 12, 265, 8, 2019, run=26, fixed=130, gear=56, intro_month=6),
        "Iveco Crossway LE LINE 12M low-entry. VDV line 250 Pelhřimov - Humpolec -\n"
        "Havlíčkův Brod 2026: ČSAD AUTOBUSY České Budějovice, 35 buses at the Pelhřimov\n"
        "and Humpolec depots (e.g. 7J9 6315, 7J8 4832), register 'bílá & polep VDV,\n"
        "zelené šipky' (fleet desk simutrans-timetable-04, 2026-11-23); the paint of the\n"
        "VDV 10,8M / 14,5M. Stats as the DPMB Crossway LE LINE 12M."),
    "vdv/crossway_le_line_14_5m": fam(VDV, M.CrosswayLELine145, "Crossway_LE_Line_14_5M",
        "Iveco Crossway LE LINE 14,5M", BUS,
        [("vdv", "ČSAD AUTOBUSY České Budějovice, ABOUT ME")],
        fields(720000, 110, 100, 14, 265, 10, 2018, run=29, fixed=147),
        "Iveco Crossway LE LINE 14,5M, three axles. On PID line 401 2026: ČSAD AUTOBUSY\n"
        "České Budějovice 18151-18153 and ABOUT ME 18154, the VDV white with green\n"
        "chevrons (photo seznam-autobusu 451432)."),
    "vdv/setra_s_415_le_business": fam(VDV, CM.SetraS415LE, "Setra_S_415_LE_business",
        "Setra S 415 LE business", BUS,
        [("icom", "ICOM transport")],
        fields(680000, 90, 100, 11, 260, 8, 2014, run=27, fixed=139),
        "Setra S 415 LE business. ICOM transport's long-distance line 350410 Pelhřimov -\n"
        "Praha, Roztyly (timetable session simutrans-timetable-ee, 2026-11-30): register\n"
        "2026-11-23, 32 at the Pelhřimov garage, all in 'ICOM, bílo-modrá' (photos of\n"
        "7J0 8185: seznam-autobusu 398428, vhdfoto 23602). Stats as the IREDO / DÚK\n"
        "S 415 LE business, so it can replace the white stand-in."),
    # the ICOM group on the pages of Vysocina (order of the Vysocina timetable session, 2026-12-28)
    "vdv/setra_s_515_le": fam(VDV, _setra5("515"), "Setra_S_515_LE", "Setra S 515 LE", BUS,
        [("icom", "ICOM transport"), ("vdv", "ICOM transport")],
        fields(700000, 92, 100, 11, 260, 8, 2024, run=28, fixed=143),
        "Setra S 515 LE of ICOM transport: about 50 buses white-blue (busphoto 1032620),\n"
        "the newest ones in the VDV white with green arrows. Stats as the VZ-PID one."),
    "vdv/setra_s_510_le": fam(VDV, _setra5("510"), "Setra_S_510_LE", "Setra S 510 LE", BUS,
        [("icom", "ICOM transport"), ("vdv", "ICOM transport")],
        fields(650000, 80, 100, 10, 250, 7, 2024, run=26, fixed=133),
        "Setra S 510 LE of ICOM transport, about 18 buses: no photo was seen, the paint\n"
        "is that of the S 515 LE. Stats as the VZ-PID one."),
    "vdv/setra_s_518_le": fam(VDV, _setra5("518"), "Setra_S_518_LE", "Setra S 518 LE", BUS,
        [("icom", "ICOM transport")],
        fields(760000, 108, 100, 13, 290, 10, 2022, run=30, fixed=155),
        "Setra S 518 LE of ICOM transport (busphoto 1033010, 731696). Stats as the\n"
        "VZ-IDPK one."),
    "vdv/setra_s_418_le_business": fam(VDV, CM.SetraS418LE, "Setra_S_418_LE_business", "Setra S 418 LE business", BUS,
        [("icomzelena", "TRADO-BUS")],
        fields(780000, 112, 100, 14, 290, 10, 2016, run=31, fixed=159),
        "Setra S 418 LE business of TRADO-BUS (ICOM group), seven buses of 2024: all pale\n"
        "green under a violet-blue roof (busphoto 1032616, 1033001). Stats as the\n"
        "VZ-IREDO one."),
    # ------------------------------------------------------------ MSK coaches
    "odis/magelys_pro_12_2m": fam(ODIS, MagelysPro, "Magelys_Pro_12_2M", "Iveco Magelys PRO 12,2M", COACH,
        [("bila", "Zdeněk Jelínek")],
        fields(860000, 53, 100, 13, 294, 8, 2013),
        "Iveco Magelys PRO 12,2M high-floor touring coach. Long-distance line 850152 Krnov -\n"
        "Brno 2026: Zdeněk Jelínek, Bruntál, 2TU 6746 (request of the Moravskoslezský\n"
        "timetable session, 2026-12-22). The register gives 'SNAP, bílá s barevnou grafikou'\n"
        "without a photo, so the coach is drawn plain white, without the graphics."),
    "odis/lions_coach_l": fam(ODIS, LionsCoachL, "Lions_Coach_L", "MAN Lion's Coach L", COACH,
        [("bila", "Zdeněk Jelínek")],
        fields(980000, 57, 100, 15, 346, 9, 2017),
        "MAN Lion's Coach L high-floor touring coach, 13.9 m, tag axle. Long-distance line\n"
        "850152 Krnov - Brno 2026: Zdeněk Jelínek, Bruntál, 2TV 8040, plain white (register\n"
        "2026-12-22, no photo)."),
    # ------------------------------------------------------------ DÚK
    # the kraj's own buses, after the list of the Ústecký timetable session (28 Dec 2026)
    "duk/crossway_le_line_14_5m": fam(DUK, M.CrosswayLELine145, "Crossway_LE_Line_14_5M", "Iveco Crossway LE LINE 14,5M", BUS,
        [("dukzelena", "DSÚK")], fields(720000, 110, 100, 14, 265, 10, 2018, run=29, fixed=147),
        "Iveco Crossway LE LINE 14,5M, three axles: 38 buses of DSÚK (e.g. 1UM 1955). The green is\n"
        "assumed for DSÚK's Crossways; the 12M in the same paint is on the Commons photo 'Rumburk,\n"
        "Komenského, autobus DÚK' (3K7 9532), its advert words and picture bands left out."),
    "duk/crossway_le_line_13m": fam(DUK, _line13, "Crossway_LE_Line_13M", "Iveco Crossway LE LINE 13M", BUS,
        [("dukzelena", "DSÚK")], fields(660000, 98, 100, 12, 265, 9, 2014),
        "Iveco Crossway LE LINE 13M: 19 buses of DSÚK (e.g. 1UU 1847)."),
    "duk/crossway_le_line_12m": fam(DUK, M.CrosswayLELine, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M", BUS,
        [("dukzelena", "Doprava Teplice, DSÚK")], fields(640000, 92, 100, 11, 243, 8, 2014, run=26, fixed=131),
        "Iveco Crossway LE LINE 12M: 17 buses, Doprava Teplice (e.g. 2UC 6592) and others; photo Rumburk,\n"
        "Komenského, autobus DÚK (3K7 9532)."),
    "duk/sor_cn_12": fam(DUK, M.SorCN12, "SOR_CN_12", "SOR CN 12", BUS,
        [("dukzelena", "AKV bus")], fields(600000, 90, 100, 11, 235, 8, 2013),
        "SOR CN 12: 12 buses of AKV bus (e.g. 5K0 4993) in the DÚK green."),
    "duk/rosero_first": fam(DUK, None, "Rosero_First", "Rošero First", MIDI,
        [("dukzelena", "DSÚK")], fields(290000, 33, 90, 5, 132, 5, 2009),
        "Rošero-P First FCLLI: 3 minibuses of DSÚK (e.g. 1UX 5943); the green is assumed for them.",
        rows={"dukzelena": lambda: duk_daily("FIRST")}, copyright="VTPsim",
        sprite="VTPsim's Rošero First art repainted zone by zone on khk_small.py."),
    "duk/dekstra_le_37": fam(DUK, None, "Dekstra_LE_37", "Dekstra LE 37", MIDI,
        [("dukzelena", "DSÚK")], fields(300000, 37, 90, 5, 132, 5, 2009),
        "Iveco-Dekstra LE 37: 2 minibuses of DSÚK (e.g. 1UI 5366); the green is assumed for them.",
        rows={"dukzelena": lambda: duk_daily("LF38")}, copyright="VTPsim",
        sprite="VTPsim's LE 37 art repainted zone by zone on khk_small.py."),
    "duk/vectio_u_le": fam(DUK, VectioULE, "Vectio_U_LE", "Otokar Vectio U LE", MIDI,
        [("dukzelena", "DSÚK")],
        fields(520000, 62, 90, 9, 220, 6, 2023),
        "Otokar Vectio U LE low-entry midibus, 9.27 m, doors 1-2-0, Cummins B6.7 220 kW.\n"
        "On PID lines (Kladensko, Rakovnicko; lines 708 and others) 2026: DSÚK 12908 /\n"
        "12940 / 12942 / 12943 (2023, Louny), DÚK green (photos seznam-autobusu\n"
        "368238, 444644)."),
    "duk/setra_s_415_le_business": fam(DUK, CM.SetraS415LE, "Setra_S_415_LE_business",
        "Setra S 415 LE business", BUS,
        [("dukzelena", "UMBRELLA")],
        fields(680000, 90, 100, 11, 260, 8, 2014, run=27, fixed=139),
        "Setra S 415 LE business. On PID lines (Rakovnicko, line 415) 2026: UMBRELLA\n"
        "City Lines 12425, DÚK green (photo seznam-autobusu 444247)."),
    "duk/citywide_le_12m": fam(DUK, None, "Citywide_LE_12M", "Scania Citywide LE 12M", BUS,
        [("dukzelena", "DSÚK")],
        fields(780000, 95, 85, 12, 206, 8, 2019, run=30, fixed=148, gear=55),
        "Scania Citywide LE 12M. On PID lines 2026: DSÚK 12536, 12555, 12557, 12559, DÚK\n"
        "green (photos seznam-autobusu 391501, 388911); their advert bands left out.",
        rows={"dukzelena": citywide_duk}, copyright="VTPsim",
        sprite="VTPsim's pak128.cs Citywide LE suburban (frozen in tools/busrender/src/odis/)\n"
               "ported by odis_town.port_native, repainted in tools/busrender/regions.py."),
}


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
    if m is None:
        sprite = f["sprite"].splitlines()
        lines += ["# Sprite: " + sprite[0]] + ["# " + ln for ln in sprite[1:]]
    else:
        lines += [
            f"# Sprite: original box-model render (vojtechzicha), model {m.__name__} of",
            f"# tools/busrender/{m.__module__}.py; regenerate with tools/busrender/regions.py."]
    lines += [
        "# Generated by tools/busrender/regions.py --yaml.",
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
    for k, v in f["fields"].items():
        lines.append(f"      {k}: {v}")
    lines += ["", "liveries:"]
    for slug, ops in f["liveries"]:
        len_, lcs = LIVERY[slug]
        lines += [f"  - color: {slug}",
                  f'    name_en: "{len_} · {ops}"',
                  f'    name_cs: "{lcs} · {ops}"']
    return "\n".join(lines) + "\n"


def main(argv):
    prev = None
    if "--preview" in argv:
        i = argv.index("--preview")
        prev = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    do_yaml = "--yaml" in argv
    argv = [a for a in argv if a != "--yaml"]
    for key, f in FAMILIES.items():
        if argv and key not in argv and key.split("/")[-1] not in argv:
            continue
        d = os.path.join(REPO, f["region"][3], key.split("/")[-1])
        os.makedirs(os.path.join(d, "sprites"), exist_ok=True)
        rows_all = []
        for slug, _ in f["liveries"]:
            if slug in f["rows"]:
                rows = f["rows"][slug]()
            else:
                rows = [row_for(f["model"], slug)]
            rows_all += rows
            save_rows(rows, os.path.join(d, "sprites", f"{slug}.png"))
        if do_yaml:
            with open(os.path.join(d, "family.yaml"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(yaml_text(key, f))
        print("wrote", key, [s for s, _ in f["liveries"]])
        if prev:
            os.makedirs(prev, exist_ok=True)
            preview(rows_all, os.path.join(prev, f"{key.replace('/', '-')}.png"), z=4)


if __name__ == "__main__":
    main(sys.argv[1:])

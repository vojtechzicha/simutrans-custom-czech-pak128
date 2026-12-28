"""Town fleets of the Ústecký kraj (Ústí nad Labem, Teplice, Chomutov - Jirkov, Děčín, Litoměřice) and of Vysočina (Jihlava,
Třebíč, Havlíčkův Brod, Žďár nad Sázavou) on the bodies of sor_town.py and solaris_town.py, and the single regional buses of both
krajs on the other box models. The paints were read off photographs of
transphoto.org, busphoto.eu and Wikimedia Commons (28 December 2026; the numbers stand at each palette); the vehicles follow the
lists of the Ústecký and the Vysočina timetable session.

    python tools/busrender/more_towns.py [family ...] [--yaml] [--preview DIR]

A family names the existing one whose figures it copies (`like`), so a page that swaps its stand-in keeps capacity and speed."""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np                   # noqa: E402
import dpmhk as H                    # noqa: E402
import dpo_solaris as DS             # noqa: E402
import odis_town as OT               # noqa: E402
import idsjmk as J                   # noqa: E402
import iredo_coachmodels as CM       # noqa: E402
import iredo_models as IM            # noqa: E402
import jhkraj as JH                  # noqa: E402
import jmk_coaches as JC             # noqa: E402
import lbkraj                        # noqa: E402,F401  (the palettes of Liberec)
import odis as O                     # noqa: E402
import praha_man as PM               # noqa: E402
import regions as R                  # noqa: E402
import solaris_town as SO            # noqa: E402
import zlk as Z                      # noqa: E402
from rj_buscommon import save_rows   # noqa: E402
from rj_buses import row_for         # noqa: E402
from rj_vrender import Sh            # noqa: E402
import sor_town as ST                # noqa: E402

WHITE, ROOFW, BLACK, SILVER, AMBER, LEDG = ST.WHITE, ST.ROOFW, ST.BLACK, ST.SILVER, ST.AMBER, ST.LEDG
GREY_POLES = dict(pole=(0xB4, 0xB8, 0xBC), tip=(0x30, 0x32, 0x34), base=(0.15, (0x50, 0x54, 0x58)))


def tail(colour, a, b):
    """the lower body in `colour` from a slant between a (at the skirt) and b (at the windows) to the rear end; metres"""
    def draw(v, p, u, right):
        za, zb = getattr(v, "ZB", None), getattr(v, "ZBAND0", None)
        if za is None:
            za, zb = v.Z0, v.ZWIN0
        r = min(1.0, max(0.0, (p.z - za) / (zb - za)))
        return colour if u >= v.M(a + (b - a) * r) else None
    return draw


# ---------------------------------------------------------------------- Teplice
# 30Tr 110 (transphoto 1962711), 32Tr 113 (2031509), 33Tr 221 (2031506), 28Tr 216 (2324413): yellow roof and roof boxes, the
# yellow band under the black glazing over the blue lower half; the SOR NS bodies edge the black front in blue with a yellow smile
# over the blue bumper. The rears follow the yellow rear corners of these photographs
TP_YEL, TP_ROOF, TP_BLUE = (0xF6, 0xCC, 0x1A), (0xFA, 0xD6, 0x30), (0x26, 0x44, 0xA6)
_TP = dict(body=TP_YEL, roof=TP_ROOF, lower=TP_YEL, skirt=(0.50, TP_BLUE), disp=AMBER, poles=GREY_POLES)
ST.TOWNS.update({
    "tp_ns": dict(_TP, front=dict(bumper=TP_BLUE, chin=TP_BLUE, smile=TP_YEL, mask=BLACK, corner=SILVER, trim=TP_BLUE),
                  rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL)),
    "tp_nb": dict(_TP, cant=TP_YEL, disp=LEDG, front=dict(bumper=TP_BLUE, chin=TP_YEL, mask=TP_YEL, band=TP_YEL, trim=TP_YEL),
                  rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL)),
    "tp_sol": dict(_TP, cant=TP_YEL, polecol="26tr", front=dict(bumper=TP_BLUE, mask=TP_YEL, stripe=TP_YEL),
                   rear=dict(bumper=TP_BLUE, panel=TP_YEL, upper=TP_YEL, stripe=TP_YEL)),
})

# ---------------------------------------------------------------------- Ústí nad Labem
# white over red: 27Tr 612 (transphoto 1961701) and 645 (2083484, Urbino IV: red wheel arches and rear end), 28Tr 412 (2083481),
# Urbanway 65 and 807 (busphoto 590661, 764956), Urbino 15 202 (666772), SOR NS 12 106 (879161) and NS 18 811 (990633): the
# black front edged in red over a white nose, the red climbing to the windows at the rear. The A/C unit over the cab of the
# Urbino III bodies is red. The Urbino 18 805 was seen under an advert only and gets the city paint
UL_RED = (0xE0, 0x2E, 0x26)
_UL = dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, UL_RED), disp=AMBER)
_UL_REAR = dict(bumper=UL_RED, panel=WHITE, upper=WHITE)
_UL_NS = dict(bumper=WHITE, chin=WHITE, smile=WHITE, mask=BLACK, corner=BLACK, trim=UL_RED)
ST.TOWNS.update({
    "ul_ns12": dict(_UL, decal=tail(UL_RED, 6.70, 8.10), front=_UL_NS, rear=dict(bumper=UL_RED, panel=UL_RED, upper=BLACK)),
    "ul_ns18": dict(_UL, decal=tail(UL_RED, 15.60, 17.00), front=_UL_NS, rear=dict(bumper=UL_RED, panel=UL_RED, upper=BLACK)),
    "ul_uw": dict(_UL, front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol": dict(_UL, ac_front=UL_RED, polecol="26tr", front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol_cng": dict(_UL, front=dict(bumper=UL_RED, mask=WHITE), rear=_UL_REAR),
    "ul_sol4": dict(_UL, arch=(UL_RED, 0.20), polecol="26tr", decal=tail(UL_RED, 15.40, 16.40),
                    front=dict(bumper=UL_RED, bumper_mid=WHITE, mask=WHITE), rear=dict(bumper=UL_RED, panel=UL_RED, upper=WHITE)),
})

# ---------------------------------------------------------------------- Chomutov - Jirkov
# white, the light blue lower band under a grey stripe, blue bumper: 26Tr 109 (transphoto 2336159), 27Tr 030 (2169501), Urbino 18
# IV 324 (busphoto 665058). The Urbanway 263 was seen only under the company's own CNG graphic (879116) and gets the city paint; the
# SOR NSG of December 2026 were not on any photograph, their front is assumed
CH_BLUE, CH_GREY = (0x36, 0x92, 0xDC), (0xB2, 0xB6, 0xBA)
_CH = dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.25, CH_BLUE), stripe=(0.25, 0.50, CH_GREY), disp=AMBER)
_CH_REAR = dict(bumper=CH_BLUE, panel=WHITE, upper=WHITE)
ST.TOWNS.update({
    "ch_sol": dict(_CH, polecol="26tr", front=dict(bumper=CH_BLUE, mask=WHITE), rear=_CH_REAR),
    "ch_uw": dict(_CH, front=dict(bumper=CH_BLUE, mask=WHITE), rear=_CH_REAR),
    "ch_ns": dict(_CH, front=dict(bumper=CH_BLUE, chin=CH_BLUE, smile=WHITE, mask=BLACK, corner=SILVER, trim=WHITE),
                  rear=dict(bumper=CH_BLUE, panel=WHITE, upper=BLACK)),
})

# ---------------------------------------------------------------------- Jihlava
# cream, the red band low on the side over a dark grey skirt, the thin red line over the windows: TNS 12 20 (transphoto 2260274),
# 32Tr 100 (2353643), 26Tr 94 (2095753, Urbino IV: the red climbs round the wheel arches), Commons "RadniceBusJihlava.jpg" (Urbino
# 237) and "CitelisJihlava.jpg"
JI_CREAM, JI_ROOF, JI_RED, JI_GREY = (0xEF, 0xE5, 0xCC), (0xF2, 0xEA, 0xD6), (0xD9, 0x32, 0x2A), (0x43, 0x4A, 0x52)
_JI = dict(body=JI_CREAM, roof=JI_ROOF, lower=JI_CREAM, skirt=(0.25, JI_GREY), stripe=(0.25, 0.50, JI_RED), disp=AMBER, poles=GREY_POLES)
ST.TOWNS.update({
    "ji_ns": dict(_JI, cant=JI_RED, front=dict(bumper=JI_RED, chin=JI_RED, smile=JI_CREAM, mask=BLACK, corner=SILVER, trim=JI_RED),
                  rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=BLACK)),
    "ji_cit": dict(_JI, cant=JI_RED, front=dict(bumper=JI_RED, mask=JI_CREAM), rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM)),
    "ji_sol": dict(_JI, cant=JI_RED, polecol="26tr", front=dict(bumper=JI_RED, mask=JI_CREAM, stripe=JI_CREAM),
                   rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM, stripe=JI_CREAM)),
    "ji_sol4": dict(_JI, arch=(JI_RED, 0.20), polecol="26tr", front=dict(bumper=BLACK, bumper_mid=JI_RED, mask=JI_CREAM, stripe=JI_CREAM),
                    rear=dict(bumper=JI_RED, panel=JI_CREAM, upper=JI_CREAM, stripe=JI_CREAM)),
    # Urbanway 10,5M No 240: plain cream (busphoto 661519)
    "ji_uw": dict(body=JI_CREAM, roof=JI_ROOF, lower=JI_CREAM, cant=JI_CREAM, disp=AMBER, front=dict(bumper=JI_CREAM, mask=JI_CREAM),
                  rear=dict(bumper=JI_CREAM, panel=JI_CREAM, upper=JI_CREAM)),
})

# ---------------------------------------------------------------------- Třebíč, Havlíčkův Brod, Žďár
# Třebíč, SOR NS 12 of 2024 (busphoto 851715, 851713): the broad red band
# under the windows, down to the ground ahead of the front wheel, white under it over a black sill, the black front edged in red
TR_RED = (0xD8, 0x26, 0x2B)


def trebic(v, p, u, right):
    return TR_RED if u < v.axles[0] + 0.45 or p.z >= v.ZB + 0.50 else None


# Havlíčkův Brod, TS (busphoto 673263, 653517): white, the lower third red, the "TS HB"
# mark behind the front wheel
HB_RED = (0xD4, 0x2A, 0x25)


def brod_logo(v, p, u, right):
    a = v.M(3.55)
    if v.ZB + 0.50 <= p.z < v.ZB + 0.75 and a <= u < a + 1.00:
        return (0x44, 0x3A, 0x3E)                            # the red box alone would melt into the red below
    return None


ST.TOWNS.update({
    "tr_ns": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.25, BLACK), decal=trebic, disp=(0xEC, 0xEE, 0xE4),
                  front=dict(bumper=WHITE, chin=WHITE, smile=TR_RED, mask=BLACK, corner=BLACK, trim=TR_RED),
                  rear=dict(bumper=BLACK, panel=TR_RED, upper=BLACK)),
    "hb_uw": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, HB_RED), decal=brod_logo, disp=AMBER,
                  front=dict(bumper=HB_RED, bumper_mid=WHITE, mask=WHITE), rear=dict(bumper=HB_RED, panel=WHITE, upper=WHITE)),
    "hb_sw": dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, HB_RED), decal=brod_logo, disp=AMBER,
                  front=dict(bumper=HB_RED, mask=WHITE), rear=dict(bumper=HB_RED, panel=WHITE, upper=WHITE)),
    "zd_red": dict(body=(0xD7, 0x26, 0x1E), roof=(0xDC, 0x34, 0x2A), lower=(0xD7, 0x26, 0x1E), cant=(0xD7, 0x26, 0x1E), disp=LEDG,
                   front=dict(bumper=(0xD7, 0x26, 0x1E), mask=(0xD7, 0x26, 0x1E)),
                   rear=dict(bumper=(0xD7, 0x26, 0x1E), panel=(0xD7, 0x26, 0x1E), upper=(0xD7, 0x26, 0x1E))),
})

# ---------------------------------------------------------------------- the DÚK green, Teplice's buses
# SOR NS 18 of DSÚK (zdopravy 267903 "in the DÚK colours", no photograph seen: green all over with the SOR's black front); Urbino 15
# LE 371 (busphoto 699473)
_G, _GR = R.DukZelena.body, R.DukZelena.roof
ST.TOWNS.update({
    "duk_ns": dict(body=_G, roof=_GR, lower=_G, disp=(0xEC, 0xEE, 0xE4),
                   front=dict(bumper=_G, chin=_G, smile=_G, mask=BLACK, corner=SILVER, trim=_G), rear=dict(bumper=_G, panel=_G, upper=BLACK)),
    "duk_sol": dict(body=_G, roof=_GR, lower=_G, cant=_G, ac_front=_GR, disp=AMBER, front=dict(bumper=_G, mask=_G, stripe=_G),
                    rear=dict(bumper=_G, panel=_G, upper=_G, stripe=_G)),
    "zd_nb": dict(body=WHITE, roof=ROOFW, lower=WHITE, cant=WHITE, disp=AMBER, front=dict(bumper=WHITE, chin=WHITE, mask=WHITE, trim=WHITE),
                  rear=dict(bumper=WHITE, panel=WHITE, upper=WHITE)),
    "zd_ebn": dict(body=WHITE, roof=ROOFW, lower=WHITE, disp=AMBER, front=dict(bumper=WHITE, chin=BLACK, mask=BLACK, trim=WHITE),
                   rear=dict(bumper=WHITE, panel=WHITE, upper=BLACK)),
})


# ---------------------------------------------------------------------- Karlovarský kraj: Karlovy Vary, Cheb, Mariánské Lázně, Sokolov
# after the notes and pictures of the Karlovarský timetable session (vehicles_for_pak.md part 4, 28 December 2026). DPKV: bright blue
# below, white above, patches of green and turquoise triangles behind the front wheel and before the tail, black tail corner; Urbanway
# 468 and 449 (busportal 20261, dpkv.cz), 18M 437 (mhdzive.cz, 2017), SOR NSG 12 469-472 (mhdzive.cz, busportal 20402)
KV_BLUE, KV_GREEN, KV_TQ = (0x14, 0x90, 0xEA), (0x3A, 0xA2, 0x68), (0x06, 0xB0, 0xCC)


def kv_patches(first, last):
    """two patches of triangles, each a pixel narrower with every row: green and turquoise by turns"""
    def draw(v, p, u, right):
        r = lower_px(v, p)
        for a, w in ((v.M(first), 4), (v.M(last), 3)):
            c = int(math.floor((u - a) / 0.34))
            if 0 <= c < w and r in (1, 2, 3) and abs(c - (w - 1) / 2) <= (r if c % 2 else 4 - r) * 0.5 + 0.1:
                return KV_GREEN if (c + r) % 2 else KV_TQ
        return None
    return draw


def lower_px(v, p):
    return int((p.z - v.ZB) / 0.25)


_KV = dict(body=WHITE, roof=ROOFW, lower=WHITE, skirt=(0.50, KV_BLUE), disp=AMBER)
_KV_REAR = dict(bumper=KV_BLUE, panel=BLACK, upper=BLACK)
ST.TOWNS.update({
    "kv_uw": dict(_KV, decal=kv_patches(3.75, 10.20), rear=_KV_REAR,
                  front=dict(bumper=KV_BLUE, mask=WHITE, stripe=lambda t: KV_BLUE if abs(t) < 0.42 else WHITE if abs(t) < 0.55 else KV_GREEN if abs(t) < 0.85 else KV_TQ)),
    "kv_uw18": dict(_KV, decal=kv_patches(3.75, 15.90), rear=_KV_REAR,
                    front=dict(bumper=KV_BLUE, mask=WHITE, stripe=lambda t: KV_GREEN if t < -0.35 else WHITE if t < -0.18 else KV_BLUE if t < 0.60 else WHITE)),
    "kv_ns": dict(_KV, decal=kv_patches(3.75, 10.10), rear=dict(bumper=KV_BLUE, panel=WHITE, upper=BLACK),
                  front=dict(bumper=BLACK, chin=lambda t: KV_TQ if abs(t) > 0.55 else KV_GREEN if abs(t) > 0.35 else KV_BLUE, smile=WHITE, mask=BLACK, corner=WHITE, trim=WHITE)),
})
# DP Cheb, Urbanway 705 (mhdcheb.cz, January 2026) and new without signs (mhdzive.cz, 2023): white, the thin dark line along the
# panels, black rear and tail corner, the red lozenge cross with CH on the nose and between the axles, a big one over the last window
# of the left side
CB_RED, CB_LINE = (0xD6, 0x20, 0x30), (0x9A, 0x9C, 0xA0)
CB_SIGN = [".R......", "RRR.RR.R", ".R......"]                      # the cross and CH, a pixel 0.24 m


def cheb_side(v, p, u, right):
    r = lower_px(v, p)
    c = int(math.floor((u - v.M(3.45)) / 0.24))
    if 0 <= c < 8 and r in (1, 2, 3) and CB_SIGN[3 - r][7 - c if right else c] == "R":
        return CB_RED
    return CB_LINE if r == 1 and not 0 <= c < 8 else None


def cheb_cross(v, p, u, right):
    if right:
        return None
    du, dz = abs(u - v.M(10.35)) / 0.24, abs(p.z - v.ZBAND0 - 0.55) / 0.25
    return CB_RED if (du < 0.6 and dz < 2.6) or (dz < 0.6 and du < 2.6) else None


ST.TOWNS["cheb_uw"] = dict(body=WHITE, roof=ROOFW, lower=WHITE, decal=cheb_side, overlay=cheb_cross, disp=AMBER,
                           front=dict(bumper=WHITE, mask=WHITE, stripe=lambda t: CB_RED if -0.40 < t < -0.22 or -0.10 < t < 0.35 else WHITE),
                           rear=dict(bumper=WHITE, panel=BLACK, upper=BLACK))
# Mariánské Lázně, 30Tr 60 and 64 (Commons "Trolejbus ŠKODA 30Tr MDML 60 (Mariánské Lázně - Husova).jpg", "Trolejbus v Mariánských
# lázních, ve směru Velká Hleďsebe.jpg"): a warm full yellow all over, roof boxes too
ML_YEL, ML_ROOF = (0xF4, 0xBE, 0x0C), (0xFA, 0xCA, 0x20)
ST.TOWNS["ml_nb"] = dict(body=ML_YEL, roof=ML_ROOF, pod=ML_ROOF, lower=ML_YEL, cant=ML_YEL, disp=AMBER, poles=GREY_POLES,
                         front=dict(bumper=ML_YEL, chin=ML_YEL, mask=ML_YEL, trim=ML_YEL), rear=dict(bumper=ML_YEL, panel=ML_YEL, upper=ML_YEL))
SOK_BLUE = (0x4A, 0xAA, 0xFA)


class SokolovMan(PM.NewGen):
    """Lion's City 12C of MHD Sokolovsko (LIGNETA; cs-dopravak.cz, May 2024): white, one light blue stripe at the height of the hubs, instead of it the towns' coats of arms between the front wheel and the second door, green displays"""
    reds = []
    disp = PM.LIME

    def c(self, pal, face):
        body = any(pal is q for q in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A))
        return super().c(PM.WHITE if body else pal, face)

    def lower_extra(self, face, u, h, pu, ph, right):
        if right and PM.any_in(u, self.doors_r) or min(abs(u - a) for a in self.axles) < 0.75 or u < 0.5:
            return super().lower_extra(face, u, h, pu, ph, right)
        a = self.axles[0]
        if a + 0.75 < u < a + 2.7:
            k = int((u - a) / pu)
            if self.SKIRT + 2 * ph <= h < self.SKIRT + 3 * ph and k % 2 == 0:
                return ((0xC8, 0x3A, 0x34), (0xD8, 0xB0, 0x3A), (0x3A, 0x62, 0xB0))[k // 2 % 3]
        elif self.SKIRT + ph <= h < self.SKIRT + 2 * ph:
            return SOK_BLUE
        return super().lower_extra(face, u, h, pu, ph, right)


def model(cls, livery):
    """the rows of an iredo_models.py body in a livery class"""
    IM.LIVERIES[livery.slug] = livery
    return lambda: [row_for(cls, livery.slug)]


class TepliceBus(J.Paint):
    """Scania Citywide II LF 304 (busphoto 656931): yellow over blue, the yellow band under the windscreen, yellow roof edge"""
    slug = "tp-bus"
    body, roof, ac, seam, bumper = TP_YEL, TP_ROOF, TP_ROOF, TP_BLUE, TP_BLUE
    disp = led = IM.LED

    def side(self, bus, x, k, right):
        return TP_BLUE if k <= 2 else None

    def front(self, bus, v, k):
        return TP_BLUE if k <= 2 and not J.lamp_or_plate(bus, v, k) else None

    def rear(self, bus, v, k):
        return TP_BLUE if k <= 2 and not J.lamp_or_plate(bus, v, k) else None


class TpCitywide(J.ScaniaCitywide2LF115):
    """without the orchid of the Břeclav bus on the middle door"""
    DISP = IM.LED

    def door(self, x, k):
        return super(J.ScaniaCitywide2LF115, self).door(x, k)


class RTeplice(J.RZnojmo):
    """NovoCiti Life 303 (busphoto 765029): the yellow roof, rear corner and line under the windows over the blue lower body"""
    body, roof, pod = TP_YEL, TP_ROOF, TP_ROOF

    def side(self, px):
        if px.u > 0.95:
            return TP_YEL if px.rk <= 1 else TP_BLUE
        if px.rk < 1:
            return TP_YEL if int(round(px.h * px.H)) == 0 else BLACK
        return TP_YEL if px.rk == 1 else TP_BLUE

    def front(self, px):
        return TP_BLUE if px.h >= 0.80 else TP_YEL if px.h < 0.08 else None

    def rear(self, px):
        return TP_BLUE if px.h >= 0.80 else TP_YEL


class Litomerice(J.Paint):
    """the town's design on the Crossway LE 10,8M 5K4 0415 (busphoto 688514): white, a sandy skyline of the town along the lower
    side, an ochre block behind the front door"""
    slug = "litomericebila"
    SAND, OCHRE, VIOLET = (0xD2, 0xC6, 0xB0), (0xC8, 0x98, 0x40), (0x5A, 0x50, 0xA4)
    LINE = (1, 2, 1, 1, 3, 1, 2, 2, 1, 3, 1, 1, 2, 1)
    disp = led = IM.LED

    def side(self, bus, x, k, right):
        if x < 1.45:
            return None
        if x < 2.0:
            return self.OCHRE
        return self.SAND if k <= self.LINE[int(x / 0.40) % len(self.LINE)] else None


class LitCrossway(O.CrosswayFace2024, IM.CrosswayLECity108):
    """Crossway LE CITY 10,8M with the front of 2024, the violet town sign over the windscreen"""

    def front_face(self, v, av, k, d):
        if k == self.R_TOP - 1 and 0.05 < v < 0.60:
            return Sh(Litomerice.VIOLET)
        return super().front_face(v, av, k, d)


class RLitomerice(J.RZnojmo):
    """the same design on the NovoCiti (1AE B318; no photograph seen)"""
    body, roof = WHITE, ROOFW

    def side(self, px):
        if px.rk < 1:
            return WHITE if int(round(px.h * px.H)) == 0 else BLACK
        n = Litomerice.LINE[int(px.u * 24) % len(Litomerice.LINE)]
        return Litomerice.OCHRE if 0.16 < px.u < 0.22 else Litomerice.SAND if px.rk > 4 - n else WHITE

    def front(self, px):
        return None

    rear = front


# ---------------------------------------------------------------------- Děčín: white, the red town arms behind the front door
# (busphoto 267168 of the NL 273 838, 760746 of the NG 313 235, 931275 of the Dekstra 703)
class DecinMan:
    reds = []

    def logos(self):
        return []

    def c(self, pal, face):
        body = any(pal is p for p in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A))
        return super().c(PM.WHITE if body else pal, face)

    def lower_extra(self, face, u, h, pu, ph, right):
        g = super().lower_extra(face, u, h, pu, ph, right)
        if g is None and 1.62 <= u < 1.62 + pu and 0.80 <= h < 0.80 + ph * 1.5:
            return (0xB4, 0x2A, 0x30)
        return g


class DecinNL(DecinMan, PM.OldGen):
    def __init__(self, view, livery="A", variant=None):
        super().__init__(view, livery, variant)
        self.roof_parts = [dict(kind="fair", u0=1.80, u1=7.00, inset=0.22, h0=0.0, h1=0.42),
                           dict(kind="ac", u0=7.60, u1=10.20, inset=0.30, h0=0.0, h1=0.20)]


class DecinNG(DecinMan, PM.LionsCityG):
    def __init__(self, view, livery="A", variant=None):
        super().__init__(view, livery, variant)
        a, b = self.roof_parts
        self.roof_parts = [dict(a, kind="fair", inset=0.22, h1=0.42, u0=a["u0"] - 1.2), b]


def decin_ng():
    return [[np.array(t)[:, :, :3].copy() for t in x] for x in PM.build_artic_rows(DecinNG, "A", None)]


def decin_dekstra():
    return OT.repaint(OT.load_rows(OT.DEK_SRC), OT.z_comett, {"white": ((0xF2, 0xF2, 0xF0), (0xF6, 0xF6, 0xF4))}, [[7.0, 7.5, 8.0]],
                      None, None, None, OT.disp(OT.LEDW))


# ---------------------------------------------------------------------- single buses of Vysočina
class AutoBey(J.Paint):
    """AUTO-BEY 7E1 6284 "Express Vysočina" (autobey.cz/img/vozy/iveco-1.jpg as described by the Vysočina timetable session): white, the
    black of the windows sweeping down behind the front door, a grey map with Vysočina in green, dark lettering over the rear axle, the black
    front"""
    slug = "expressvysocina"
    GREY, GREEN, INK = (0xC2, 0xC6, 0xC8), (0x5A, 0xAE, 0x3C), (0x3A, 0x3E, 0x46)
    disp = led = IM.LED

    def side(self, bus, x, k, right):
        top = bus.R_BAND0 - 1
        band = bus.band_at(x)
        if band:
            top = band[0] - 1
        if 1.30 <= x < 2.9 and k >= top - int((2.9 - x) / 0.42):
            return BLACK
        a = bus.axles[1]
        if a - 1.0 <= x < a + 1.0 and k == top - 1:
            return self.INK if int((x - a + 1.0) / bus.pw()) % 3 != 2 else None
        m = 0.52 * bus.real_len
        if m <= x < m + 1.8 and top - 2 <= k <= top - 1:
            return self.GREEN if m + 0.7 <= x < m + 1.2 and k == top - 2 else self.GREY
        return None

    def front(self, bus, v, k):
        if J.lamp_or_plate(bus, v, k) or k < 2:
            return None
        return BLACK


class BlueMetallic(J.Paint):
    """the plain blue metallic of the Lion's Coach 3AY 6081 (words of the list, no photograph seen)"""
    slug = "modrametaliza"
    body, roof, ac, seam = (0x2C, 0x52, 0x92), (0x3A, 0x62, 0xA4), (0x3A, 0x62, 0xA4), (0x20, 0x40, 0x78)


class Whitebus(J.Bila):
    slug = "ulv-bila"
    disp = led = IM.LED


# the SOR EBN 8 (photograph of 5E4 8103, busphoto 361278): 8 m, doors 1-2-0, two battery boxes
EBN8 = ST.mk(H.EBN95, real_len=8.0, axles=[2.20, 5.90], doors=[(0.30, 1.40), (3.10, 4.35)], drv=(0.35, 1.40), sidedisp=(1.90, 3.00),
             pods=[(1.20, 3.00, 0.28, 0.95, ST.FAIR), (5.20, 7.20, 0.28, 0.95, ST.FAIR)])

# ---------------------------------------------------------------------- bodies the two modules lack
# the Škoda 28Tr itself is MODELS["28tr"] of solaris_town.py
SO.MODELS["u15le"] = DS.mk(DS.MODELS["u15"], doors=[(0.30, 1.20), (5.25, 6.55)], single=[0])
# the A/C unit of the Ústí cars stands up over the front dome (photos of 412, 612, 202)
UL_AC = dict(a=0.80, b=2.40, h=0.42, hw=0.72, kind="fair")
SO.MODELS["28tr_ul"] = dict(SO.MODELS["28tr"], kit=[UL_AC] + SO.MODELS["28tr"]["kit"][1:])
SO.MODELS["27tr_ul"] = dict(SO.MODELS["27tr"], kit=[UL_AC] + SO.MODELS["27tr"]["kit"][1:])
UW105_CNG = ST.mk(ST.UW105, pods=[(1.60, 7.20, 0.36, 1.00, ST.FAIR), (9.30, 10.40, 0.20, 0.85, "dark")])
NS12E = ST.mk(H.NS12, pods=[(1.70, 11.75, 0.26, 1.10, ST.FAIR)])
M = H.MODELS
WHITERED = ("white-red", "bílo-červená")


def fam(folder, agency, town, type_, name, like, body, palette, livery, note, lens=None, engine=None, copyright="vojtechzicha",
        sprite=None, **over):
    """like: the family whose figures are copied (over: single ones that differ, None drops one); body: a body of solaris_town.py
    with its section lengths `lens`, a body of sor_town.py, or a function returning the rows (then sprite says how)"""
    return dict(folder=folder, agency=agency, town=town, type=type_, name=name, like=like, body=body, palette=palette, livery=livery,
                note=note, lens=lens, engine=engine, copyright=copyright, sprite=sprite, over=over)


T_, B_ = "vehicle-trolleybus/", "vehicle-bus/"
TP = ("MDTeplice", ("MD Teplice", "MD Teplice"))
UL = ("DPUsti", ("DPMÚL", "DPMÚL"))
CH = ("DPChomutov", ("DPCHJ", "DPCHJ"))
JI = ("DPJihlava", ("DPM Jihlava", "DPM Jihlava"))
TPL = ("mdtzlutomodra", "MD Teplice yellow-blue", "MD Teplice žluto-modrá")
ULL = ("dpmulbilocervena", "DPMÚL white-red", "DPMÚL bílo-červená")
CHL = ("dpchjbilomodra", "DPCHJ white-blue", "DPCHJ bílo-modrá")
JIL = ("jihlavakremovocervena", "Jihlava cream-red", "Jihlava krémovo-červená")
TRL = ("trebicbilocervena", "MHD Třebíč white-red", "MHD Třebíč bílo-červená")
HBL = ("havlickuvbrodbilocervena", "MHD Havlíčkův Brod white-red", "MHD Havlíčkův Brod bílo-červená")
DC = ("DPDecin", ("DP Děčín", "DP Děčín"))
DU = ("DUK", ("DÚK", "DÚK"))
VD = ("VDV", ("VDV", "VDV"))
LT = ("MHDLitomerice", ("MHD Litoměřice", "MHD Litoměřice"))
ZD = ("MHDZdar", ("MHD Žďár", "MHD Žďár"))
DUL = ("dukzelena", "DÚK green", "DÚK zelená")
DCL = ("decinbila", "DP Děčín white", "DP Děčín bílá")
LTL = ("litomericebila", "MHD Litoměřice white with the town's skyline", "MHD Litoměřice bílá se siluetou města")
WHL = ("bila", "white", "bílá")
KA = ("DPKarlovyVary", ("DPKV", "DPKV"))
CB = ("DPCheb", ("DP Cheb", "DP Cheb"))
MZ = ("MDMarianskeLazne", ("MD Mariánské Lázně", "MD Mariánské Lázně"))
SK = ("MHDSokolov", ("MHD Sokolovsko", "MHD Sokolovsko"))
KAL = ("dpkvbilomodra", "DPKV white-blue", "DPKV bílo-modrá")
MAN = "class {} of tools/busrender/more_towns.py on the boxes of praha_man.py"
BOX = "body {} painted by tools/busrender/more_towns.py"

BU = ("DPCeskeBudejovice", ("DPMČB", "DPMČB"))
JN = ("MHDJindrichuvHradec", ("MHD Jindřichův Hradec", "MHD Jindřichův Hradec"))
PI = ("MHDPisek", ("MHD Písek", "MHD Písek"))
BUL = ("dpmcbcervena", "DPMČB red", "DPMČB červená")
JNL = ("jhmodrozluta", "MHD Jindřichův Hradec blue-yellow", "MHD Jindřichův Hradec modro-žlutá")
PIL = ("pisekzluta", "MHD Písek yellow with the blue arches", "MHD Písek žlutá s modrými oblouky")
U18_4D = DS.mk(DS.MODELS["u18_4"], kit=[dict(a=2.30, b=6.20, h=0.30, hw=1.00, kind="fair", rf=1.00, rr=0.30), dict(a=12.30, b=13.90, h=0.26, hw=0.85, kind="fair")])
DS.MODELS["u18_4d"] = U18_4D
# the Škoda 29BB on the short Urbino 8,9 LE: single front door, the double one ahead of the rear axle, the battery box over the front half
DS.MODELS["29bb"] = DS.mk(DS.U10, real_len=8.95, axles=[2.10, 6.43], doors=[(0.38, 1.18), (3.85, 5.05)], sidedisp=(1.55, 2.75),
                          kit=[dict(a=1.70, b=5.30, h=0.40, hw=0.98, kind="fair", rf=0.50, rr=0.40), dict(a=6.30, b=7.90, h=0.22, hw=0.78, kind="fair")])

LB = ("DPLiberec", ("DPMLJ", "DPMLJ"))
LBL = ("dpmljzelenobila", "DPMLJ green-yellow-white", "DPMLJ zeleno-žluto-bílá")

FAMILIES = [
    # ---- Liberec (paints in lbkraj.py)
    fam(B_ + "dplj/urbanway_12m_cng", *LB, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG, "lb_uw", LBL,
        "Iveco Urbanway 12M CNG of Dopravní podnik měst Liberce a Jablonce nad Nisou, 17 buses of 2017 and 2018."),
    fam(B_ + "dplj/urbanway_12m", *LB, "Urbanway_12M", "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m", ST.UW12, "lb_uw", LBL,
        "Iveco Urbanway 12M of Dopravní podnik měst Liberce a Jablonce nad Nisou, about 15 buses of 2015-2017; drawn as\nthe CNG ones without their roof box."),
    fam(B_ + "dplj/citelis_12m", *LB, "Citelis_12M", "Irisbus Citelis 12M", B_ + "mdpo/citelis_12m", ST.CIT12, "lb_cit", LBL,
        "Irisbus Citelis 12M of Dopravní podnik měst Liberce a Jablonce nad Nisou, six buses of 2013 (704)."),
    fam(B_ + "dplj/sor_ns_12", *LB, "SOR_NS_12", "SOR NS 12", B_ + "pmdp/sor_ns_12", ST.MOST_NS12, "lb_ns", LBL,
        "SOR NS 12 of Dopravní podnik měst Liberce a Jablonce nad Nisou, 21 and more buses of 2020-2023 (733, 742)."),
    fam(B_ + "dplj/sor_nsg_12", *LB, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "lb_ns", LBL,
        "SOR NSG 12 of Dopravní podnik měst Liberce a Jablonce nad Nisou, ten buses of 2024; painted as the NSG 18 (no\nphotograph seen)."),
    fam(B_ + "dplj/sor_nsg_18", *LB, "SOR_NSG_18", "SOR NSG 18", B_ + "mhd-havirov/sor_nsg_18", OT.NSG18, "lb_ns", LBL,
        "SOR NSG 18 of Dopravní podnik měst Liberce a Jablonce nad Nisou, 16 buses of 2024 (580, 581)."),
    fam(B_ + "dplj/urbino_18_iv_cng", *LB, "Urbino_18_IV_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s4", "u18_4", "lb_sol4", LBL,
        "Solaris Urbino 18 IV CNG of Dopravní podnik měst Liberce a Jablonce nad Nisou, ten buses of 2020 (590-599).", lens=[8, 6]),
    # ---- Jihočeský kraj (paints in jhkraj.py)
    fam(T_ + "dpmcb/33tr", *BU, "33Tr", "Škoda 33Tr SOR", T_ + "dszo/33tr", M["33tr"], "cb_ns", BUL,
        "Škoda 33Tr SOR with a traction battery of Dopravní podnik města České Budějovice, 35 cars of 2025 (412-446)."),
    fam(T_ + "dpmcb/27tr", *BU, "27Tr", "Škoda 27Tr Solaris", T_ + "dszo/27tr", "27tr", "cb_sol", BUL,
        "Škoda 27Tr Solaris on the Urbino 18 III of DP města České Budějovice, six cars (089-094), wires only.", lens=[8, 6]),
    fam(T_ + "dpmcb/27tr_battery", *BU, "27Tr_battery", "Škoda 27Tr Solaris (battery)", T_ + "dszo/27tr", "27trp", "cb_sol4", BUL,
        "Škoda 27Tr Solaris with a traction battery on the Urbino 18 IV of DP města České Budějovice, eleven cars of\n2018 (401-411): battery vehicles, so they may leave the wire.", lens=[8, 6], engine="battery"),
    fam(T_ + "dpmcb/25tr", *BU, "25Tr", "Škoda 25Tr Irisbus", T_ + "dszo/25tr", ST.CIT25TR, "cb_cit", BUL,
        "Škoda 25Tr Irisbus of DP města České Budějovice, nine cars (080-088), wires only. Seen on photographs under\nadverts only; the red is assumed, as the operator paints everything red since 2012."),
    fam(B_ + "dpmcb/urbino_12_iv_cng", *BU, "Urbino_12_IV_CNG", "Solaris Urbino 12 CNG", B_ + "dpmo/solaris_urbino_12_iv", "u12_4", "cb_sol4", BUL,
        "Solaris Urbino 12 IV CNG of DP města České Budějovice, 19 buses of 2018 (107-126).", lens=[8]),
    fam(B_ + "dpmcb/urbino_18_iv_cng", *BU, "Urbino_18_IV_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s4", "u18_4", "cb_sol4", BUL,
        "Solaris Urbino 18 IV CNG of DP města České Budějovice, five buses of 2018 (102-106).", lens=[8, 6]),
    fam(B_ + "dpmcb/urbino_18_iv", *BU, "Urbino_18_IV", "Solaris Urbino 18", B_ + "pmdp/urbino_18_iv", "u18_4d", "cb_sol4", BUL,
        "Solaris Urbino 18 IV of DP města České Budějovice, nine buses of 2021 (179-187).", lens=[8, 6]),
    fam(B_ + "dpmcb/urbino_18_iii", *BU, "Urbino_18_III", "Solaris Urbino 18 III", B_ + "pmdp/urbino_18_iii", "u18_3", "cb_sol3w",
        ("dpmcbcervenobila", "DPMČB red with a white band", "DPMČB červená s bílým pruhem"), "Solaris Urbino 18 III of DP města České Budějovice, three buses of 2015 (175, 176).", lens=[8, 6]),
    fam(B_ + "dpmcb/citelis_12m", *BU, "Citelis_12M", "Irisbus Citelis 12M", B_ + "mdpo/citelis_12m", ST.CIT12, "cb_cit", BUL,
        "Irisbus Citelis 12M of DP města České Budějovice, twelve buses."),
    fam(B_ + "dpmcb/citelis_18m", *BU, "Citelis_18M", "Irisbus Citelis 18M", B_ + "dszo/citelis_18m", ST.CIT18, "cb_cit", BUL,
        "Irisbus Citelis 18M of DP města České Budějovice, five buses; in the red of the 12M (no photograph seen)."),
    fam(B_ + "dpmcb/urbanway_18m_hybrid", *BU, "Urbanway_18M_Hybrid", "Iveco Urbanway 18M Hybrid", B_ + "dpmhk/urbanway_18m_hybrid", M["uw18h"], "cb_uw", BUL,
        "Iveco Urbanway 18M mild hybrid of DP města České Budějovice, six buses of March 2025 (188-193)."),
    fam(B_ + "dpmcb/lions_city_18c", *BU, "Lions_City_18C", "MAN Lion's City 18C", B_ + "pid/lions_city_18c", JH.man18, None, BUL,
        "MAN Lion's City 18C of DP města České Budějovice, five buses of August 2026 (194-198).", sprite="class CbMan18 of tools/busrender/jhkraj.py on the boxes of praha_man.py"),
    fam(B_ + "dpmcb/lions_city_12c", *BU, "Lions_City_12C", "MAN Lion's City 12C", B_ + "praha/lions_city_12c", JH.man12, None, BUL,
        "MAN Lion's City 12C of DP města České Budějovice, two buses of August 2026 (244, 245).", sprite="class CbMan12 of tools/busrender/jhkraj.py on the boxes of praha_man.py"),
    fam(B_ + "dpmcb/crossway_le_line_12m", *BU, "Crossway_LE_Line_12M", "Iveco Crossway LE LINE 12M", B_ + "dszo/crossway_le_line_12m", model(type("CbCrosswayLE", (IM.CrosswayLELine,), {}), JH.CbCrossway), None, BUL,
        "Iveco Crossway LE of DP města České Budějovice, about seven buses with the older ones (260, 261, ...).", sprite="body CrosswayLELine painted by tools/busrender/jhkraj.py"),
    fam(B_ + "dpmcb/29bb", *BU, "29BB", "Škoda 29BB", B_ + "mhd-zdar/sor_ebn_8", "29bb", "cb_29", BUL,
        "Škoda 29BB, the electric midibus on the Solaris Urbino 8,9 LE of DP města České Budějovice, eleven buses of 2018\n(301-310 and one more). Places, power and price are assumed.",
        lens=[6], payload=60, speed=80, weight=10, power=160, intro_year=2018, retire_year=2060, cost=640000),
    fam(B_ + "mhd-jindrichuv-hradec/lions_city_12e", *JN, "Lions_City_12E", "MAN Lion's City 12E", B_ + "mhd-kromeriz/lions_city_12e", JH.jh_man, None, JNL,
        "MAN Lion's City 12E of ČSAD AUTOBUSY České Budějovice on the town lines of Jindřichův Hradec, four buses since\n1 January 2026 (EL2 92EU, EL2 93EU, EL8 41EX).", sprite="class JhMan of tools/busrender/jhkraj.py on the boxes of praha_man.py"),
    fam(B_ + "mhd-jindrichuv-hradec/urbanway_12m", *JN, "Urbanway_12M", "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m", ST.UW12, "jh_uw", JNL,
        "Iveco Urbanway 12M of ČSAD AUTOBUSY České Budějovice on the town lines of Jindřichův Hradec, five buses since\n1 January 2026."),
    fam(B_ + "mhd-pisek/sor_ebn_11", *PI, "SOR_EBN_11", "SOR EBN 11", B_ + "dpmhk/sor_ebn_11", M["ebn11"], "pi_ebn", PIL,
        "SOR EBN 11 of ČSAD AUTOBUSY České Budějovice on the town lines of Písek, four buses of 2020; painted as the EBN 8."),
    fam(B_ + "mhd-pisek/sor_ebn_8", *PI, "SOR_EBN_8", "SOR EBN 8", B_ + "mhd-zdar/sor_ebn_8", EBN8, "pi_ebn", PIL,
        "SOR EBN 8 of ČSAD AUTOBUSY České Budějovice on the town lines of Písek, one bus of 2020."),
    fam(B_ + "mhd-pisek/urbanway_12m_cng", *PI, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG, "pi_uw", PIL,
        "Iveco Urbanway 12M CNG of ČSAD AUTOBUSY České Budějovice on the town lines of Písek, two buses of 2020; painted\nas the EBN 8, no photograph seen."),
    # ---- Karlovarský kraj
    fam(B_ + "dpkv/urbanway_12m_cng", *KA, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG, "kv_uw", KAL,
        "Iveco Urbanway 12M CNG of Dopravní podnik Karlovy Vary (449, 468)."),
    fam(B_ + "dpkv/urbanway_18m_cng", *KA, "Urbanway_18M_CNG", "Iveco Urbanway 18M CNG", B_ + "dpmb/urbanway_18m_cng", ST.UW18_CNG_, "kv_uw18", KAL,
        "Iveco Urbanway 18M CNG of Dopravní podnik Karlovy Vary (441, 442); paint of No 437 (2017)."),
    fam(B_ + "dpkv/urbanway_18m", *KA, "Urbanway_18M", "Iveco Urbanway 18M", B_ + "dszo/urbanway_18m", ST.UW18, "kv_uw18", KAL,
        "Iveco Urbanway 18M of Dopravní podnik Karlovy Vary, the two diesel ones (437)."),
    fam(B_ + "dpkv/sor_nsg_12", *KA, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "kv_ns", KAL,
        "SOR NSG 12 of Dopravní podnik Karlovy Vary, four buses of November 2024 (469-472)."),
    fam(B_ + "dp-cheb/urbanway_12m_cng", *CB, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG, "cheb_uw",
        ("chebbila", "DP Cheb white with the red cross", "DP Cheb bílá s červeným křížem"), "Iveco Urbanway 12M CNG of Dopravní podnik Cheb, nine buses of 2023."),
    fam(T_ + "mdml/30tr", *MZ, "30Tr", "Škoda 30Tr SOR", T_ + "dpmp/30tr", M["30tr"], "ml_nb", ("mdmlzluta", "MD Mariánské Lázně yellow", "MD Mariánské Lázně žlutá"),
        "Škoda 30Tr SOR of Městská doprava Mariánské Lázně, eight cars, wires only."),
    fam(B_ + "mhd-sokolov/lions_city_12c", *SK, "Lions_City_12C", "MAN Lion's City 12C", B_ + "praha/lions_city_12c", J.man_rows(SokolovMan, "A"), None,
        ("sokolovbilomodra", "MHD Sokolovsko white with a blue stripe", "MHD Sokolovsko bílá s modrým pruhem"), "MAN Lion's City 12C of MHD Sokolovsko (LIGNETA), eleven buses of 2024 (1-11).", sprite=MAN.format("SokolovMan")),
    # ---- Teplice
    fam(T_ + "mdt/30tr", *TP, "30Tr", "Škoda 30Tr SOR", T_ + "dpmp/30tr", M["30tr"], "tp_nb", TPL,
        "Škoda 30Tr SOR of Městská doprava Teplice, eight cars (110-112, 115-119), wires only."),
    fam(T_ + "mdt/32tr", *TP, "32Tr", "Škoda 32Tr SOR", T_ + "dszo/32tr", M["32tr"], "tp_ns", TPL,
        "Škoda 32Tr SOR of Městská doprava Teplice, 16 cars (113, 114, 120-133), all with a traction battery."),
    fam(T_ + "mdt/33tr", *TP, "33Tr", "Škoda 33Tr SOR", T_ + "dszo/33tr", M["33tr"], "tp_ns", TPL,
        "Škoda 33Tr SOR of Městská doprava Teplice, nine cars (221-229), all with a traction battery."),
    fam(T_ + "mdt/28tr", *TP, "28Tr", "Škoda 28Tr Solaris", T_ + "dpmp/28tr", "28tr", "tp_sol", TPL,
        "Škoda 28Tr Solaris, 15 m, of Městská doprava Teplice, six cars (215-220), wires only.", lens=[10]),
    # ---- Ústí nad Labem
    fam(T_ + "dpmul/27tr", *UL, "27Tr", "Škoda 27Tr Solaris", T_ + "dszo/27tr", "27tr_ul", "ul_sol", ULL,
        "Škoda 27Tr Solaris on the Urbino 18 III of DP města Ústí nad Labem, 610-619, wires only.", lens=[8, 6]),
    fam(T_ + "dpmul/27tr_battery", *UL, "27Tr_battery", "Škoda 27Tr Solaris (battery)", T_ + "dszo/27tr", "27trp", "ul_sol4", ULL,
        "Škoda 27Tr Solaris with a traction battery of DP města Ústí nad Labem, 620-628 and 638-670, drawn after 645\\n"
        "on the Urbino 18 IV: battery vehicles, so they may leave the wire.", lens=[8, 6], engine="battery"),
    fam(T_ + "dpmul/28tr", *UL, "28Tr", "Škoda 28Tr Solaris", T_ + "dpmp/28tr", "28tr_ul", "ul_sol", ULL,
        "Škoda 28Tr Solaris, 15 m, of DP města Ústí nad Labem, 18 cars (410-427).", lens=[10]),
    fam(B_ + "dpmul/urbanway_12m_cng", *UL, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG,
        "ul_uw", ULL, "Iveco Urbanway 12M CNG of DP města Ústí nad Labem, 39 buses (64-102)."),
    fam(B_ + "dpmul/urbanway_18m_cng", *UL, "Urbanway_18M_CNG", "Iveco Urbanway 18M CNG", B_ + "dpmb/urbanway_18m_cng", ST.UW18_CNG_,
        "ul_uw", ULL, "Iveco Urbanway 18M CNG of DP města Ústí nad Labem, five buses (806-810)."),
    fam(B_ + "dpmul/sor_ns_18", *UL, "SOR_NS_18", "SOR NS 18", B_ + "dp-most-litvinov/sor_ns_18", ST.MOST_NS18, "ul_ns18", ULL,
        "SOR NS 18 of DP města Ústí nad Labem, six buses of 2024 (811-816)."),
    fam(B_ + "dpmul/sor_ns_12", *UL, "SOR_NS_12", "SOR NS 12", B_ + "pmdp/sor_ns_12", ST.MOST_NS12, "ul_ns12", ULL,
        "SOR NS 12 of DP města Ústí nad Labem, six buses of 2024 (103-108)."),
    fam(B_ + "dpmul/urbino_18_iii_cng", *UL, "Urbino_18_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s3_cng", "u18_3cng",
        "ul_sol_cng", ULL, "Solaris Urbino 18 III CNG of DP města Ústí nad Labem, one bus (805).", lens=[8, 6]),
    # ---- Chomutov - Jirkov
    fam(T_ + "dpchj/27tr", *CH, "27Tr", "Škoda 27Tr Solaris", T_ + "dszo/27tr", "27tr", "ch_sol", CHL,
        "Škoda 27Tr Solaris of DP měst Chomutova a Jirkova, nine cars (027-036 without 035).", lens=[8, 6]),
    fam(T_ + "dpchj/26tr", *CH, "26Tr", "Škoda 26Tr Solaris", T_ + "dszo/26tr", "26tr", "ch_sol", CHL,
        "Škoda 26Tr Solaris of DP měst Chomutova a Jirkova, five cars (109, 110, ...).", lens=[8]),
    fam(B_ + "dpchj/urbino_18_iv_cng", *CH, "Urbino_18_IV_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s4", "u18_4", "ch_sol",
        CHL, "Solaris Urbino 18 IV CNG of DP měst Chomutova a Jirkova, five buses (323-327).", lens=[8, 6]),
    fam(B_ + "dpchj/urbino_18_iii_cng", *CH, "Urbino_18_CNG", "Solaris Urbino 18 CNG", B_ + "dpo/solarisurbino18_s3_cng", "u18_3cng",
        "ch_sol", CHL, "Solaris Urbino 18 III CNG of DP měst Chomutova a Jirkova, one bus (322).", lens=[8, 6]),
    fam(B_ + "dpchj/urbino_12_iv_cng", *CH, "Urbino_12_IV_CNG", "Solaris Urbino 12 CNG", B_ + "dpmo/solaris_urbino_12_iv", "u12_4",
        "ch_sol", CHL, "Solaris Urbino 12 IV CNG of DP měst Chomutova a Jirkova (265-276, 281).", lens=[8]),
    fam(B_ + "dpchj/urbanway_12m_cng", *CH, "Urbanway_12M_CNG", "Iveco Urbanway 12M CNG", B_ + "dpmb/urbanway_12m_cng", ST.UW12_CNG,
        "ch_uw", CHL, "Iveco Urbanway 12M CNG of DP měst Chomutova a Jirkova, three buses (258, 260, 261)."),
    fam(B_ + "dpchj/urbanway_10_5m_cng", *CH, "Urbanway_10_5M_CNG", "Iveco Urbanway 10,5M CNG", B_ + "mdpo/urbanway_10_5m", UW105_CNG,
        "ch_uw", CHL, "Iveco Urbanway 10,5M CNG of DP měst Chomutova a Jirkova, two buses (262, 263)."),
    fam(B_ + "dpchj/sor_nsg_12", *CH, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "ch_ns", CHL,
        "SOR NSG 12 of DP měst Chomutova a Jirkova, three buses of December 2026 (283-285); no photograph\\nwas seen, the front is assumed."),
    fam(B_ + "dpchj/sor_nsg_18", *CH, "SOR_NSG_18", "SOR NSG 18", B_ + "mhd-havirov/sor_nsg_18", OT.NSG18, "ch_ns", CHL,
        "SOR NSG 18 of DP měst Chomutova a Jirkova, one bus of December 2026 (328); no photograph was seen,\\nthe front is assumed."),
    # ---- Jihlava
    fam(T_ + "dpmj/32tr_battery", *JI, "32Tr_battery", "Škoda 32Tr SOR (battery)", T_ + "dszo/32tr", M["32tr"], "ji_ns", JIL,
        "Škoda 32Tr SOR with a traction battery of DPM Jihlava, 14 cars (10-16, 23-31 as on the list)."),
    fam(T_ + "dpmj/32tr", *JI, "32Tr", "Škoda 32Tr SOR", T_ + "dpmb/32tr", M["32tr"], "ji_ns", JIL,
        "Škoda 32Tr SOR of DPM Jihlava without a battery, 91-100: wires only.", engine="electric"),
    fam(T_ + "dpmj/tns_12_battery", *JI, "TNS_12_battery", "SOR TNS 12 (battery)", T_ + "dpmb/tns_12", ST.DPMB_TNS12, "ji_ns", JIL,
        "SOR TNS 12 with a traction battery of DPM Jihlava, four cars (20 and on).", engine="battery"),
    fam(T_ + "dpmj/26tr", *JI, "26Tr", "Škoda 26Tr Solaris", T_ + "dpmb/26tr", "26tr", "ji_sol", JIL,
        "Škoda 26Tr Solaris on the Urbino 12 III of DPM Jihlava.", lens=[8]),
    fam(T_ + "dpmj/26tr_iv", *JI, "26Tr_IV", "Škoda 26Tr Solaris IV", T_ + "dpo/26trsolaris", "26trnu", "ji_sol4", JIL,
        "Škoda 26Tr Solaris on the Urbino 12 IV of DPM Jihlava, one car (94).", lens=[8]),
    fam(B_ + "dpmj/sor_nsg_12", *JI, "SOR_NSG_12", "SOR NSG 12", B_ + "mdpo/sor_nsg_12", OT.NSG12, "ji_ns", JIL,
        "SOR NSG 12 of DPM Jihlava, four buses (242 and on)."),
    fam(B_ + "dpmj/citelis_12m_cng", *JI, "Citelis_12M_CNG", "Irisbus Citelis 12M CNG", B_ + "dpmb/citelis_12m_cng", ST.CIT12_CNG,
        "ji_cit", JIL, "Irisbus Citelis 12M CNG of DPM Jihlava, four buses."),
    fam(B_ + "dpmj/urbino_12_iv_cng", *JI, "Urbino_12_IV_CNG", "Solaris Urbino 12 CNG", B_ + "dpmo/solaris_urbino_12_iv", "u12_4",
        "ji_sol4", JIL, "Solaris Urbino 12 IV CNG of DPM Jihlava, two buses (237, ...).", lens=[8]),
    fam(B_ + "dpmj/urbanway_10_5m_cng", *JI, "Urbanway_10_5M_CNG", "Iveco Urbanway 10,5M CNG", B_ + "mdpo/urbanway_10_5m", UW105_CNG,
        "ji_uw", ("jihlavakremova", "Jihlava cream", "Jihlava krémová"), "Iveco Urbanway 10,5M CNG of DPM Jihlava, one bus (240)."),
    # ---- Třebíč, Havlíčkův Brod, Žďár nad Sázavou
    fam(B_ + "mhd-trebic/sor_ns_12", "MHDTrebic", ("MHD Třebíč", "MHD Třebíč"), "SOR_NS_12", "SOR NS 12", B_ + "pmdp/sor_ns_12",
        ST.MOST_NS12, "tr_ns", TRL, "SOR NS 12 of BORS Břeclav on the town lines of Třebíč, 15 buses of 2024."),
    fam(B_ + "mhd-trebic/sor_ns_12_electric", "MHDTrebic", ("MHD Třebíč", "MHD Třebíč"), "SOR_NS_12_electric", "SOR NS 12 electric",
        B_ + "dpmhk/sor_ns_12_electric", NS12E, "tr_ns", TRL,
        "SOR NS 12 electric of BORS Břeclav on the town lines of Třebíč, ten buses of 2024 (EL0 81CZ - EL0 90CZ)."),
    fam(B_ + "mhd-havlickuv-brod/urbanway_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Urbanway_12M",
        "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m", ST.UW12, "hb_uw", HBL,
        "Iveco Urbanway 12M of Technické služby Havlíčkův Brod, six buses (13-17, 20)."),
    fam(B_ + "mhd-havlickuv-brod/streetway_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Streetway_12M",
        "Iveco Streetway 12M", B_ + "mhd-krnov/streetway_12m", ST.SW12, "hb_sw", HBL,
        "Iveco Streetway 12M of Technické služby Havlíčkův Brod, two buses (18, 19)."),
    fam(B_ + "mhd-havlickuv-brod/citelis_12m", "MHDHavlickuvBrod", ("MHD Havlíčkův Brod", "MHD Havlíčkův Brod"), "Citelis_12M",
        "Irisbus Citelis 12M", B_ + "mdpo/citelis_12m", ST.CIT12, "hb_uw", HBL,
        "Irisbus Citelis 12M of Technické služby Havlíčkův Brod, one bus (12): seen only under an advert,\\nso it wears the paint of the others."),
    fam(B_ + "mhd-zdar/urbanway_12m", "MHDZdar", ("MHD Žďár", "MHD Žďár"), "Urbanway_12M", "Iveco Urbanway 12M", B_ + "mdpo/urbanway_12m",
        ST.UW12, "zd_red", ("cervena", "red", "červená"),
        "Iveco Urbanway 12M of ZDAR on the town lines of Žďár nad Sázavou, two buses all in red (busphoto 616478)."),
    # ---- the second half of both lists
    fam(B_ + "duk/sor_ns_18", *DU, "SOR_NS_18", "SOR NS 18", B_ + "dp-most-litvinov/sor_ns_18", ST.MOST_NS18, "duk_ns", DUL,
        "SOR NS 18 of Dopravní společnost Ústeckého kraje, three buses."),
    fam(B_ + "duk/urbino_15_le", *DU, "Urbino_15_LE", "Solaris Urbino 15 LE", B_ + "pid/solaris_urbino_15_iii_le", "u15le", "duk_sol", DUL,
        "Solaris Urbino 15 III LE of Dopravní společnost Ústeckého kraje, one bus (371).", lens=[10]),
    fam(B_ + "mdt/citywide_ii_lf_11_5m_cng", *TP, "Citywide_II_LF_11_5M_CNG", "Scania Citywide II LF 11,5M CNG",
        B_ + "idsjmk/citywide_ii_lf_11_5m_cng", model(TpCitywide, TepliceBus), None, TPL,
        "Scania Citywide II LF 11,5M CNG of Městská doprava Teplice, five buses (304-308).",
        sprite=BOX.format("ScaniaCitywide2LF115 of idsjmk.py")),
    fam(B_ + "mdt/novociti_life", *TP, "NovoCiti_Life", "Isuzu NOVO Citi Life", B_ + "iredo/novociti_life",
        lambda: J.novociti(RTeplice()), None, TPL, "Isuzu NOVO Citi Life of Městská doprava Teplice, 302, 303 and 315 (309 is white).",
        copyright="VTPsim", sprite="the DPMP NovoCiti sheet repainted by tools/busrender/more_towns.py"),
    fam(B_ + "mhd-litomerice/crossway_le_city_10_8m", *LT, "Crossway_LE_City_10_8M", "Iveco Crossway LE CITY 10,8M",
        B_ + "mhd-zabreh/crossway_le_city_10_8m", model(LitCrossway, Litomerice), None, LTL,
        "Iveco Crossway LE CITY 10,8M with the front of 2024, AKV bus on the town lines of Litoměřice, four buses\n"
        "(5K4 0390, 0394, 0415, 6SM 7542).", sprite=BOX.format("LitCrossway")),
    fam(B_ + "mhd-litomerice/novociti_life", *LT, "NovoCiti_Life", "Isuzu NOVO Citi Life", B_ + "iredo/novociti_life",
        lambda: J.novociti(RLitomerice()), None, LTL,
        "Isuzu NOVO Citi Life, AKV bus on the town lines of Litoměřice, one bus (1AE B318); no photograph was seen,\n"
        "it wears the design of the Crossways.", copyright="VTPsim", sprite="the DPMP NovoCiti sheet repainted by tools/busrender/more_towns.py"),
    fam(B_ + "dpdc/lions_city_nl273_cng", *DC, "Lions_City_NL273_CNG", "MAN NL 273 Lion's City CNG", B_ + "idzk/lions_city_nl273_cng",
        Z.man_centred(DecinNL), None, DCL, "MAN NL 273 Lion's City CNG of DP města Děčína, 18 buses (833-850); many carry adverts.",
        sprite=MAN.format("DecinNL")),
    fam(B_ + "dpdc/lions_city_ng313_cng", *DC, "Lions_City_NG313_CNG", "MAN NG 313 Lion's City G CNG", B_ + "pid/lions_city_g",
        decin_ng, None, DCL, "MAN NG 313 Lion's City G CNG of DP města Děčína, three buses (234-236).", sprite=MAN.format("DecinNG"),
        smoke=None),
    fam(B_ + "dpdc/dekstra_lf_38_cng", *DC, "Dekstra_LF_38_CNG", "Dekstra LF 38 CNG", B_ + "mhd-tabor/dekstra_lf_38_cng", decin_dekstra,
        None, DCL, "Dekstra LF 38 CNG of DP města Děčína, five midibuses (703-707).", copyright="VTPsim",
        sprite="the Tábor Dekstra LF 38 CNG sheet repainted by tools/busrender/more_towns.py"),
    fam(B_ + "vdv/sor_cn_8_5", *VD, "SOR_CN_8_5", "SOR CN 8,5", B_ + "pid/sor_cn_8_5", model(type("VSorCN85", (IM.SorCN85,), {}), Whitebus),
        None, WHL, "SOR CN 8,5 of DOREZA, one bus (7J2 8989).", sprite=BOX.format("SorCN85 of iredo_models.py")),
    fam(B_ + "vdv/sor_icn_9_5", *VD, "SOR_ICN_9_5", "SOR ICN 9,5", B_ + "iredo/sor_icn_9_5",
        model(type("VSorICN95", (CM.SorICN95,), {}), Whitebus), None, WHL, "SOR ICN 9,5 in plain white, one bus of Vysočina.",
        sprite=BOX.format("SorICN95 of iredo_coachmodels.py")),
    fam(B_ + "vdv/irisbus_crossway_le_10_8m", *VD, "Irisbus_Crossway_LE_10_8M", "Irisbus Crossway LE 10,8M",
        B_ + "idol/irisbus_crossway_le_10_8m", model(type("VIrisbus108", (IM.IrisbusCrosswayLE108,), {}), Whitebus), None, WHL,
        "Irisbus Crossway LE 10,8M in plain white, one bus of Vysočina.", sprite=BOX.format("IrisbusCrosswayLE108 of iredo_models.py")),
    fam(B_ + "vdv/evadys_13m", *VD, "Evadys_13M", "Iveco Evadys 13M", B_ + "jikord/evadys_13m",
        model(type("VEvadys13", (R.Evadys13,), {}), AutoBey), None, ("expressvysocina", "Express Vysočina · AUTO-BEY", "Express Vysočina · AUTO-BEY"),
        "Iveco Evadys 13M of AUTO-BEY, two coaches (7E1 6284, ...).", sprite=BOX.format("Evadys13 of regions.py")),
    fam(B_ + "vdv/lions_coach", *VD, "Lions_Coach", "MAN Lion's Coach", B_ + "idzk/lions_coach",
        model(type("VLionsCoach", (JC.LionsCoach12,), {}), BlueMetallic), None, ("modrametaliza", "blue metallic", "modrá metalíza"),
        "MAN RHC 444 Lion's Coach in plain blue metallic, one coach (3AY 6081).", sprite=BOX.format("LionsCoach12 of jmk_coaches.py")),
    fam(B_ + "mhd-zdar/sor_bn_12", *ZD, "SOR_BN_12", "SOR BN 12", B_ + "dpp/sor_bn_12", model(type("VSorBN12", (IM.SorBN12,), {}), Whitebus),
        None, WHL, "SOR BN 12 of ZDAR, one bus (5J1 9804); its paint of today is not known.", sprite=BOX.format("SorBN12 of iredo_models.py")),
    fam(B_ + "mhd-zdar/sor_nbg_12", *ZD, "SOR_NBG_12", "SOR NBG 12", B_ + "dpmb/sor_nbg_12", ST.DPMB_NBG12, "zd_nb", WHL,
        "SOR NBG 12 of ZDAR, one bus (4E8 8965); its paint of today is not known."),
    fam(B_ + "mhd-zdar/sor_ebn_8", *ZD, "SOR_EBN_8", "SOR EBN 8", B_ + "dpmhk/sor_ebn_9_5", EBN8, "zd_ebn", WHL,
        "SOR EBN 8, 8 m, doors 1-2-0: two buses of ZDAR on the town lines of Žďár nad Sázavou.", payload=53, length=6),
]


def vehicles(f):
    """the vehicles block of the family f is like, with f's type in the ids"""
    s = open(os.path.join(REPO, f["like"], "family.yaml"), encoding="utf-8").read()
    old = re.search(r'^type: "(.+)"', s, re.M).group(1)
    blk = re.search(r"^vehicles:\n(.*?)^liveries:", s, re.M | re.S).group(1)
    n = blk.count("- id:")
    if n > f_sections(f):                                # a family of single buses (12M and 12M CNG): the first one
        blk = "  - id:" + blk.split("  - id:")[1]
    blk = re.sub(r'\n +display_id: ".*?"', "", blk)
    k = [0]

    def ident(m):
        k[0] += 1
        sec = "" if f_sections(f) == 1 else "-" + "AB"[k[0] - 1]
        return f'  - id: "{f["type"]}{sec}"\n    display_id: "{f["name"]}"'
    blk = re.sub(r'  - id: "(.+?)"', ident, blk)
    if f_sections(f) == 2:
        a, b = blk.split("  - id:")[1:]
        a = re.sub(r'next: \[.*?\]', f'next: ["{f["type"]}-B"]', a)
        b = re.sub(r'prev: \[.*?\]', f'prev: ["{f["type"]}-A"]', b)
        blk = "  - id:" + a + "  - id:" + b
    for k, v in f["over"].items():
        blk = re.sub(rf"\n +{k}: .*", "", blk) if v is None else re.sub(rf"(\n +{k}: ).*", rf"\g<1>{v}", blk)
    if f["engine"]:
        blk = re.sub(r"engine_type: \w+", "engine_type: " + f["engine"], blk)
    assert old and "loaded_row" not in blk, f["folder"]
    return blk.rstrip("\n") + "\n"


def f_sections(f):
    if f["lens"]:
        return len(f["lens"])
    if callable(f["body"]):
        return 2 if "- id:" in open(os.path.join(REPO, f["like"], "family.yaml"), encoding="utf-8").read().split("next: [", 1)[-1] else 1
    return len(f["body"].get("cu") or [8])


def yaml_text(f):
    slug, en, cs = f["livery"]
    src = "tools/busrender/" + ("dpo_solaris.py" if f["lens"] else "dpmhk.py")
    note = ["# " + x for x in f["note"].replace("\\n", "\n").split("\n")]
    like = f'# Figures as {f["like"]}.'
    art = ([like, "# Sprite: " + f["sprite"] + "."] if f["sprite"] else
           [like + " Sprite: original box-model render (vojtechzicha), the body of",
            f"# {src} painted by tools/busrender/more_towns.py."])
    return "\n".join([
        f'agency: {f["agency"]}', f'type: "{f["type"]}"',
        "# Sprites carry their own lane placement, so no extra shift.", "image_offset: [0, 0]",
        "# Windows light up at night only while passengers are aboard.", "windows_lit_when_loaded: true", f"copyright: {f['copyright']}", "",
        "display:", f'  agency_en: "{f["town"][0]}"', f'  agency_cs: "{f["town"][1]}"', f'  family_en: "{f["name"]}"', f'  family_cs: "{f["name"]}"', "",
        *note, *art, "# Generated by tools/busrender/more_towns.py --yaml.", "",
        "vehicles:", vehicles(f), "liveries:", f"  - color: {slug}", f'    name_en: "{en}"', f'    name_cs: "{cs}"']) + "\n"


def main(argv):
    prev = argv[argv.index("--preview") + 1] if "--preview" in argv else None
    names = [a for a in argv if not a.startswith("--") and a != prev]
    for f in FAMILIES:
        key = f["folder"].split("/", 1)[1]
        if names and key not in names and key.split("/")[0] not in names:
            continue
        d = os.path.join(REPO, *f["folder"].split("/"))
        os.makedirs(os.path.join(d, "sprites"), exist_ok=True)
        out = os.path.join(d, "sprites", f["livery"][0] + ".png")
        if callable(f["body"]):
            rows = f["body"]()
            sheet = save_rows(rows, out)
        else:
            rows = SO.build(f["body"], f["palette"], f["lens"]) if f["lens"] else ST.build(f["body"], f["palette"])
            sheet = H.save_rows(rows, out)
        if "--yaml" in argv:
            with open(os.path.join(d, "family.yaml"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(yaml_text(f))
        if prev:
            os.makedirs(prev, exist_ok=True)
            H.preview(sheet, os.path.join(prev, key.replace("/", "-") + ".png"))
        print(key, len(rows))


if __name__ == "__main__":
    main(sys.argv[1:])

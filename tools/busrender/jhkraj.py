"""The paints of the Jihočeský kraj (28 December 2026, after the list of the Jihočeský timetable session, registers/JHC/2026-12-28/fleets.md):

- the red of Dopravní podnik města České Budějovice on the bodies of sor_town.py, solaris_town.py, praha_man.py and iredo_models.py (listed in
  more_towns.py),
- the blue and yellow town buses of Jindřichův Hradec and the yellow ones of Písek (listed there too),
- the kraj's IDESKA green on the Iveco bodies with the face of 2024 and on the MAN, and GW BUS's own white and blue (listed in regions.py).

The photographs are named at each paint; those of the operators and of the press were looked at only."""
from __future__ import annotations

import math

import numpy as np

import iredo_models as M
import odis as O
import praha_man as PM
import sor_town as ST

WHITE, ROOFW, BLACK, SILVER, AMBER = ST.WHITE, ST.ROOFW, ST.BLACK, ST.SILVER, ST.AMBER
LEDW = (0xEC, 0xEE, 0xE4)


def pal(c):
    """a praha_man.py palette of one colour, shaded like its own"""
    r = lambda k: (int(min(255, c[0] * k)) << 16) | (int(min(255, c[1] * k)) << 8) | int(min(255, c[2] * k))
    return {"top": r(1.05), "S": r(1.0), "SE": r(0.95), "E": r(0.89)}


# ---------------------------------------------------------------------- České Budějovice
# red all over, roof and roof boxes too, black glazing (Commons "Škoda 27Tr Solaris ČB (02).jpg", "Trolley-bus in České Budějovice.jpg", "Solaris Urbino 18 in
# České Budějovice.jpg", "Solaris Urbino 12 IV CNG, linka 1, DP České Budějovice.jpg"; the operator's gallery "Současný vozový park": Citelis, Crossway, Urbino
# 18 IV, 29BB); the 33Tr of 2025 (Commons "Trolejbus č. 425 „Marta“.jpg", "Trolejbus Škoda 33Tr, Č. Budějovice (01).jpg"), the Urbanways of 2025
# (dpmcb.cz, March 2025) and the MANs of 2026 (vlcoun.cz) in a darker red. On the Urbino IV the wheel arches and the outer bumper are black, the
# Urbino 18 III of 2015 have a white band under the windows
RED, DRED = (0xDC, 0x20, 0x26), (0xC2, 0x1E, 0x2C)


def _red(c, **kw):
    return dict(dict(body=c, roof=c, lower=c, cant=c, disp=LEDW, front=dict(bumper=c, mask=c), rear=dict(bumper=c, panel=c, upper=c)), **kw)


ST.TOWNS.update({
    "cb_ns": _red(DRED, pod=DRED, front=dict(bumper=DRED, chin=DRED, smile=SILVER, mask=BLACK, corner=BLACK, trim=DRED), rear=dict(bumper=DRED, panel=DRED, upper=BLACK),
                  poles=dict(pole=(0x3A, 0x3C, 0x40), tip=(0x2A, 0x2C, 0x30), base=(0.15, (0x30, 0x32, 0x36)))),
    "cb_sol": _red(RED, polecol="yellow", front=dict(bumper=RED, mask=RED, stripe=SILVER), rear=dict(bumper=RED, panel=RED, upper=RED, stripe=RED)),
    "cb_29": _red(RED, front=dict(bumper=RED, mask=RED, stripe=RED), rear=dict(bumper=RED, panel=RED, upper=RED, stripe=RED)),
    "cb_sol4": _red(RED, cant4=RED, arch=(BLACK, 0.16), polecol="26tr", front=dict(bumper=BLACK, bumper_mid=RED, mask=RED, stripe=RED), rear=dict(bumper=RED, panel=RED, upper=RED, stripe=RED)),
    "cb_sol3w": _red(RED, sill=WHITE, front=dict(bumper=RED, mask=RED, stripe=SILVER), rear=dict(bumper=RED, panel=RED, upper=RED, stripe=RED)),
    "cb_cit": _red(RED, pod=RED, poles=dict(pole=(0xF2, 0xC8, 0x00), tip=(0x30, 0x32, 0x34), base=(0.15, (0x50, 0x54, 0x58)))),
    "cb_uw": _red(DRED, pod=DRED),
})


class RedMan:
    """mixin of the MANs 194-198 and 244, 245 (vlcoun.cz, August and September 2026): dark red all over, the black face with a silver line over the red nose and its black grille"""
    reds = []
    hatches = []
    BODY = pal(DRED)
    disp = 0xECEEE4

    def c(self, p, face):
        return super().c(self.BODY if any(p is q for q in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A)) else p, face)

    def lower_extra(self, face, u, h, pu, ph, right):
        return None

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        if h >= self.SKIRT + ph and 0.45 <= h < 0.85 and 0.55 <= v < self.W - 0.55:
            return PM.rgb(PM.BLACK)
        if 0.98 <= h < 0.98 + ph and pv < v < self.W - pv:
            return PM.rgb(0xB8BCC0)
        return c


def _man(cls):
    def rows():
        return [[np.array(t)[:, :, :3].copy() for t in PM.build_row(cls, "A", None, label=cls.__name__)]]
    return rows


class CbMan12(RedMan, PM.NewGen):
    pass


CbMan18 = type("CbMan18", (RedMan, PM.LionsCity18C), {"reds": [], "LOGOS": [], "hatches": []})


def man18():
    return [[np.array(t)[:, :, :3].copy() for t in r] for r in PM.build_artic_rows(CbMan18, "A", PM.V12)]


man12 = _man(CbMan12)


class CbCrossway(M.Livery):
    """the Crossways 260 and 261 (the operator's gallery): red all over"""
    slug = "cbcervena"
    body = roof = ac = RED
    bumper = RED
    seam = (0xC0, 0x1A, 0x20)
    sticker = False
    disp = LEDW


# ---------------------------------------------------------------------- Jindřichův Hradec
# the MAN Lion's City 12E and the Urbanway 12M of the town lines (cs-dopravak.cz, December 2025; magazine Busem 32 and 34): blue nose, skirt and tail, the yellow lower
# side from behind the front wheel to the rear axle, the yellow edge under the roof, blue roof boxes
JH_BLUE, JH_YEL = (0x24, 0x4C, 0xB4), (0xF6, 0xE0, 0x26)


def _jh(u, a0, a1, r):
    """r: how far up the lower body, 0..1"""
    if u < a0 + 0.55 + 0.35 * r or r < 0.20:
        return JH_BLUE
    return JH_BLUE if u > a1 - 0.95 + 1.70 * r else JH_YEL


def jh_side(v, p, u, right):
    return _jh(u, v.axles[0], v.axles[-1], (p.z - v.ZB) / (v.ZBAND0 - v.ZB))


ST.TOWNS["jh_uw"] = dict(body=JH_YEL, roof=(0x34, 0x5C, 0xC0), pod=JH_BLUE, lower=JH_YEL, cant=JH_YEL, decal=jh_side, disp=AMBER, front=dict(bumper=JH_BLUE, mask=JH_BLUE), rear=dict(bumper=JH_BLUE, panel=JH_BLUE, upper=JH_BLUE))


class JhMan(RedMan, PM.NewGen):
    BLUE, YEL = pal(JH_BLUE), pal(JH_YEL)
    BODY = BLUE
    disp = PM.AMBER

    def upper_pal(self, u, right):
        return self.YEL

    def roof_pal(self, u, v):
        return self.BLUE if 0.35 < v < self.W - 0.35 else self.YEL

    def front_corner(self, face, u, h, pu, ph, right):
        return PM.rgb(self.YEL[PM.shade_key(self.view, face)]) if h > 0.9 else None

    def rear_corner(self, face, u, h, pu, ph, right):
        return None

    def lower_extra(self, face, u, h, pu, ph, right):
        c = _jh(u, self.axles[0], self.axles[-1], (h - self.SKIRT) / (self.band_bot(u, right) - self.SKIRT))
        return PM.rgb((self.YEL if c == JH_YEL else self.BLUE)[PM.shade_key(self.view, face)])


jh_man = _man(JhMan)

# ---------------------------------------------------------------------- Písek
# the SOR EBN 8 (Commons "SOR EBN 8 na AN v Písku.jpg", May 2023): yellow all over, the three blue arches of the bridge over the word PÍSEK between the axles, a thin blue
# ring at the tail; the Urbanway 12M CNG and the EBN 11 in the same paint (no photograph seen)
PI_YEL, PI_BLUE = (0xF4, 0xC4, 0x1A), (0x1E, 0x62, 0xB4)
ARCHES = [".BBB.BBB.BBB.", "B...B...B...B"]
PWORD = ["BB.B.BBB.BB.B", "B..B.B.B.B.BB"]


def pisek(v, p, u, right):
    mid = (v.axles[0] + v.axles[-1]) / 2
    k = int(math.floor((u - mid + 6.5 * 0.26) / 0.26))
    r = int(math.floor((p.z - v.ZBAND0) / 0.25))
    if right and any(a <= u < b for a, b in ((d[0], d[1]) for d in v.doors)):
        return None
    if 0 <= k < 13:
        kk = 12 - k if right else k
        if r in (0, 1):
            return PI_BLUE if ARCHES[1 - r][kk] == "B" else None
        if r in (-2, -3):
            return PI_BLUE if PWORD[-2 - r][kk] == "B" else None
    return None


_PI = dict(body=PI_YEL, roof=(0xF8, 0xCE, 0x2E), pod=PI_YEL, lower=PI_YEL, cant=PI_YEL, overlay=pisek, disp=AMBER)
ST.TOWNS.update({
    "pi_ebn": dict(_PI, front=dict(bumper=PI_YEL, chin=PI_YEL, mask=BLACK, trim=PI_YEL), rear=dict(bumper=PI_YEL, panel=PI_YEL, upper=PI_YEL)),
    "pi_uw": dict(_PI, front=dict(bumper=PI_YEL, mask=PI_YEL), rear=dict(bumper=PI_YEL, panel=PI_YEL, upper=PI_YEL)),
})


# ---------------------------------------------------------------------- GW BUS
class GwBus(M.Livery):
    """GW BUS (busportal.cz 21459, 2026: a white Crossway from its left side beside a green one; Commons "Zliv, zastávka žel. st.jpg": the rear): white, the blue skirt with thin blue lines over it, blue and red stripes at the rear corner,
    the red GW BUS between the axles and small on the front, blue bumpers"""
    slug = "gwbus"
    sticker = False
    BLUE, PALE, RED = (0x2C, 0x86, 0xD6), (0xA6, 0xCC, 0xEE), (0xD2, 0x22, 0x36)
    bumper = BLUE
    seam = BLUE
    disp = (0x62, 0xD6, 0x4A)
    TEXT = ["rr.r.r..rrr.r.r.rr", "rr.rrr..rr..rrr.rr"]

    def side(self, bus, x, k, right):
        s, L = bus.SKIRT, bus.real_len
        band = bus.band_at(x)
        top = (band[0] if band else bus.R_BAND0) - 1
        if k <= s:
            return self.BLUE
        if k == s + 1:
            return self.PALE
        if x >= L - 1.35 and k in (top, top - 1):
            return self.RED if k == top else self.BLUE
        w = bus.pw()
        c = int((x - (bus.axles[0] + 0.95)) // w)
        n = len(self.TEXT[0])
        if x >= bus.axles[0] + 0.95 and 0 <= top - k < 2 and c < n:
            return self.RED if self.TEXT[top - k][n - 1 - c if right else c] == "r" else None
        return None

    def front(self, bus, v, k):
        return self.RED if k == 3 and abs(v) < 0.34 and int((v + 0.34) / 0.17) != 1 else None

    def rear(self, bus, v, k):
        return self.RED if k == 5 and abs(v) < 0.42 and int((v + 0.42) / 0.17) != 2 else None


M.LIVERIES[GwBus.slug] = GwBus


# ---------------------------------------------------------------------- IDESKA on the Iveco of 2024 and on the MAN
class Stroke:
    """body mixin: the light green stroke of IDESKA over the upper glazing behind the front axle (busportal.cz 21459: the Crossway and the MAN from their left side); regions.Ideska draws the rest"""
    KHK_STICKER = False
    IDESKA_2026 = True
    STROKE = (0x58, 0xBE, 0x44)

    def front_face(self, v, av, k, d):
        c = super().front_face(v, av, k, d)
        return self.lv.disp if c == M.LED else c

    def side(self, u, z, right):
        c = super().side(u, z, right)
        if c is M.GLASS or c is M.GLASS_HI or c == M.BLACK:
            x, k = self.X(u), self.row(z)
            if (right and self.door(x, k) is not None) or not self.band_at(x):
                return c
            top = self.band_at(x)[1] - 1
            x0 = self.axles[0] + (1.75 if right else 0.45)
            if (top - 2 <= k <= top - 1 and x0 <= x < x0 + 2.3) or (k == top and x0 + 1.9 <= x < x0 + 2.3):
                return self.STROKE
        return c


class JCrosswayLE(Stroke, O.CrosswayFace2024, M.CrosswayLELine):
    """Crossway LE LINE 12M with the face of 2024 (busline.cz, October 2026)"""


class JCrosswayLE145(Stroke, O.CrosswayFace2024, M.CrosswayLELine145):
    """Crossway LE LINE 14,5M with the face of 2024"""


class JCrosswayLine(Stroke, O.CrosswayFace2024, M.CrosswayLine):
    """Crossway LINE 12M, high floor, with the face of 2024 (busportal.cz 21459)"""


# ---------------------------------------------------------------------- the big busem lettering
class BigBusem:
    """body mixin: the big blue busem between the axles on both sides, left of it as seen its birds in red and yellow; where a letter lies on the glass it has a white outline (photographs, named in registers/JHC/2026-12-28/lettering.md: LE 12M P6 and P16, LINE 13M P3 to P5, LINE 10,8M P2). The letters are drawn three pixels high,
    WIDE for the straight views (0.25 m a column), NARROW for the diagonal ones (0.375 m); DROP: on the long high-floor bodies the word stands under the glass and only the b and the upper birds reach into it"""
    KHK_STICKER = False
    DROP = False
    INK = {"b": (0x1E, 0x4C, 0xA6), "w": (0xF4, 0xF5, 0xF5), "y": (0xF2, 0xC2, 0x1A), "r": (0xD8, 0x28, 0x2C)}
    WIDE = [".y.ww...................",
            "r.wbwwwwwwwwwwwwwwwwwwww",
            "r.wbbbwbwbwwbbwbbbwbbbbb",
            ".y.b.b.b.b..b..bb..b.b.b",
            ".r.bbb.bbb.bb..bbb.b.b.b"]
    NARROW = [".y.w...........",
              "r.wbwwwwwwwwwww",
              "r.wbbwbwbwbwbbb",
              ".y.bb.b.b.b.b.b",
              ".r.bb.bbb.b.b.b"]
    WIDE_D = [".y......................",
              "r.wbw...................",
              "r..bbb.b.b..bb.bbb.bbbbb",
              ".y.b.b.b.b..b..bb..b.b.b",
              ".r.bbb.bbb.bb..bbb.b.b.b"]
    NARROW_D = [".y.............",
                "r.wb...........",
                "r..bb.b.b.b.bbb",
                ".y.bb.b.b.b.b.b",
                ".r.bb.bbb.b.b.b"]

    def side(self, u, z, right):
        c = super().side(u, z, right)
        if self.wheel(u, z) is not None:
            return c
        wide = self.pw() < 0.30
        fig = (self.WIDE_D if wide else self.NARROW_D) if self.DROP else (self.WIDE if wide else self.NARROW)
        x, k = self.X(u), self.row(z)
        r = (self.band_at(x) or (self.R_BAND0,))[0] + (1 if self.DROP else 2) - k
        if not 0 <= r < len(fig):
            return c
        w, mid = len(fig[0]) * self.pw(), (self.axles[0] + self.axles[1]) / 2
        i = self.colidx(x, mid + w / 2, backwards=True) if right else self.colidx(x, mid - w / 2)
        return self.INK[fig[r][i]] if 0 <= i < len(fig[r]) and fig[r][i] != "." else c


class GwCrosswayLine2024(O.CrosswayFace2024, M.CrosswayLine):
    """GW BUS's Crossway LINE 12M with the face of 2024 in its own white and blue (busportal.cz 21459), the display in the livery's colour"""
    KHK_STICKER = False

    def front_face(self, v, av, k, d):
        c = super().front_face(v, av, k, d)
        return self.lv.disp if c == M.LED else c


type_line12 = type("GwCrosswayLine", (M.CrosswayLine,), {"KHK_STICKER": False, "__module__": __name__})
type_le12 = type("GwCrosswayLE", (M.CrosswayLELine,), {"KHK_STICKER": False, "__module__": __name__})
busem_le12 = type("BusemCrosswayLE", (BigBusem, M.CrosswayLELine), {"__module__": __name__})
busem_le108 = type("BusemCrosswayLE108", (BigBusem, M.CrosswayLELine108), {"__module__": __name__})
busem_line12 = type("BusemCrosswayLine", (BigBusem, M.CrosswayLine), {"DROP": True, "__module__": __name__})
busem_line13 = type("BusemCrosswayLine13", (BigBusem, M.CrosswayLine13), {"DROP": True, "__module__": __name__})


def ideska_side(lv, bus, x, k, right):
    """the lower side on these bodies: the light green bar before and over the rear axle, the white IDESKA before it"""
    band = bus.band_at(x)
    top = (band[0] if band else bus.R_BAND0) - 1
    a1 = bus.axles[1]
    if x >= a1 - 1.05 and (k == top or (x < a1 - 0.70 and k > bus.SKIRT)):
        return lv.GREEN if x < bus.real_len - 0.45 else None
    w = bus.pw()
    n = len(lv.TEXT[0])
    x0 = a1 - 1.45 - n * w
    c = int((x - x0) // w)
    if 0 <= top - 1 - k < 2 and x >= x0 and c < n:
        return (0xF4, 0xF5, 0xF5) if lv.TEXT[top - 1 - k][n - 1 - c if right else c] == "w" else None
    return None


class IdeskaMan(RedMan, PM.IntercityLE):
    """MAN Lion's Intercity LE 12 of GW BUS (1CI 3948, busportal.cz 21459)"""
    GREENS, LIGHT, INK = pal((0x10, 0x74, 0x68)), pal((0x58, 0xBE, 0x44)), pal((0xF4, 0xF5, 0xF5))
    BODY = GREENS
    disp = PM.LIME
    TEXT = ["w.ww.ww.ww.w.w.ww", "w.ww.ww..w.ww..ww"]

    def _k(self, p, face):
        return PM.rgb(p[PM.shade_key(self.view, face)])

    def band_extra(self, face, u, h, pu, ph, right):
        wt = self.win_top(u, right)
        x0 = self.axles[0] + (1.75 if right else 0.45)
        if not (right and PM.any_in(u, self.doors_r)) and ((wt - 3 * ph <= h < wt - ph and x0 <= u < x0 + 2.3) or (wt - ph <= h < wt and x0 + 1.9 <= u < x0 + 2.3)):
            return self._k(self.LIGHT, face)
        return super().band_extra(face, u, h, pu, ph, right)

    def lower_extra(self, face, u, h, pu, ph, right):
        a1, r = self.axles[1], int((self.band_bot(u, right) - h) // ph)
        if u >= a1 - 1.05 and (r == 0 or (u < a1 - 0.70 and h > self.SKIRT + ph)) and u < self.L - 0.45:
            return self._k(self.LIGHT, face)
        n, x0 = len(self.TEXT[0]), a1 - 1.45 - len(self.TEXT[0]) * pu
        c = int((u - x0) // pu)
        if r in (1, 2) and u >= x0 and c < n and self.TEXT[r - 1][n - 1 - c if right else c] == "w" and not (right and PM.any_in(u, self.doors_r)):
            return self._k(self.INK, face)
        return None

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        if 0.98 + ph <= h < 0.98 + 2 * ph and abs(v - self.W / 2) < 0.45:
            return PM.rgb(0xF4F5F5)
        return c


ideska_man = _man(IdeskaMan)


class GwMan(RedMan, PM.IntercityLE):
    """MAN Lion's Intercity LE of GW BUS (cs-dopravak.cz, December 2022 and April 2024; zdopravy.cz, spring 2024): white, the blue skirt in bands with thin white lines along the whole length, a short orange-red stripe at the rear corner, blue bumpers; the red GW BUS was not on them at the handover, and no later picture was found"""
    BODY = PM.WHITE
    BLUE, MID, STRIPE = pal((0x1E, 0x62, 0xCC)), pal((0x86, 0xB2, 0xE6)), pal((0xE0, 0x46, 0x2A))
    disp = PM.LIME

    def _k(self, p, face):
        return PM.rgb(p[PM.shade_key(self.view, face)])

    def skirt_pal(self, u, right):
        return self.BLUE

    def lower_extra(self, face, u, h, pu, ph, right):
        r = int((h - self.SKIRT) // ph)
        if r <= 2:
            return self._k(self.MID if r == 1 else self.BLUE, face)
        return self._k(self.STRIPE, face) if r == 3 and u >= self.L - 1.25 else None

    def front(self, face, v, h, pv, ph):
        c = super().front(face, v, h, pv, ph)
        return self._k(self.BLUE, face) if h < self.SKIRT + ph else c

    def rear(self, face, v, h, pv, ph):
        c = super().rear(face, v, h, pv, ph)
        return self._k(self.BLUE, face) if h < self.SKIRT + ph else c


class GwMan13(GwMan):
    """the LE 13: 70 cm more between the axles, two axles like the LE 12 (MAN's press text: 13.14 m against 12.44 m)"""
    L = 12.98
    axles = [2.70, 9.49]
    doors_r = [(0.30, 1.20), (7.25, 8.45)]
    posts_r = [3.20, 4.90, 6.60, 10.25, 11.60]
    posts_l = [1.60, 3.20, 4.90, 6.55, 8.10, 9.55, 10.90, 11.95]
    hatches = []


gw_man, gw_man13 = _man(GwMan), _man(GwMan13)


class WhiteMan12(PM.NewGen):
    """the diesel Lion's City 12C in plain white: the town buses of Strakonice (ČSAD STTRANS), by words"""
    reds, hatches = [], []

    def c(self, p, face):
        return super().c(PM.WHITE if any(p is q for q in (PM.GREY, PM.GREY_SK, PM.RED_A, PM.RED_A_SK, PM.AC_A)) else p, face)


def white_man12():
    return [[np.array(t)[:, :, :3].copy() for t in PM.build_row(WhiteMan12, "A", PM.V12, label="WhiteMan12")]]


def busem_dekstra():
    """the Dekstra LE 37 of ČSAD AUTOBUSY České Budějovice (9C2 6335, the operator's magazine 25, January 2022: driver's side and front): white, the big busem further back than on the Crossway, its birds a little behind the middle and partly on the glass, the word ending over the rear wheel, the small one on the bonnet.
    Door side after the operator's older minibuses on the Daily (magazine 16): birds before the rear wheel, the word towards the front door"""
    import khk_small as KS

    class RBusem(KS.RLivery):
        sticker = False
        FIG = BigBusem.NARROW_D
        START = {"L": 0.42, "R": 0.24}                              # where the birds begin, counted from the left end as seen

        def _ink(self, px, r):
            c = int(px.seen() - self.START[px.vis] * px.N) if px.vis in self.START else -1
            return BigBusem.INK.get(self.FIG[r][c]) if 0 <= r < len(self.FIG) and 0 <= c < len(self.FIG[0]) else None

        def side(self, px):
            return self._ink(px, px.rk + 1)

        def glass(self, px):
            return self._ink(px, px.rk + 1) if px.rk >= -1 else None

        def front(self, px):
            return BigBusem.INK["b"] if 0.50 <= px.h < 0.60 and 0.34 <= px.lr < 0.62 else None
    KS.RLIVERIES["busem"] = RBusem
    return [KS.repaint_job(KS.LF38_BASE, KS.LF38_SPEC, ac=(0.70, 0.90), sticker=False, pods=False)("busem")]

#!/usr/bin/env python3
"""The paint of the Plzeňský kraj on its regional buses (VZ-IDPK-bus, families listed and built by idsjmk.py).

Every ARRIVA bus of the kraj wears it since June 2020: bright blue up to the windows, black glazing to the roof edge, a white roof, white
front corners round the lamps, the lower halves of the middle door yellow (the front door stays dark), and the kraj's arcs in green, yellow
and white: steep stems behind the front axle that bend over the front wheel, a small bunch behind the rear axle; the white word PLZEŇSKÝ KRAJ
under a green and yellow arc on the side and on the front. Read off four press photographs of May 2020 (Urban Transport Magazine 13539:
Crossway LE LINE 10,8M, MAN EL 293, Setra S 418 LE business, Dekstra LE 37); the left side and the rear were not seen, they follow the right one.
"""
import iredo_coachmodels as CM
import iredo_models as M
import khk_small as KS
import pid as P
import praha_man as PM
from iredo_models import Sh

BLUE, YELLOW, WHITE = (0x0E, 0x6A, 0xDC), (0xF8, 0xD6, 0x18), (0xF0, 0xF1, 0xF0)
GREEN, GOLD = (0x3C, 0xB4, 0x4A), (0xF2, 0xDC, 0x3C)
INK = {"G": GREEN, "Y": GOLD, "W": WHITE}
# as seen from the front end of the bus (column 0 nearest the front), top row under the windows
STEMS = ["WG.GY.", "...GY.", "...G.Y"]
BUNCH = ["GY.", ".GY"]
WORD = ["GGY.", "WWWW"]


class PlzenKraj(M.Livery):
    slug = "plzenskykraj"
    body, roof, ac, seam = BLUE, (0xEE, 0xEF, 0xEE), (0xE8, 0xE9, 0xE8), (0x0A, 0x58, 0xBC)
    bumper = BLUE
    sticker = False
    disp = led = M.LED

    def marks(self, bus):
        """(left edge from the front in metres, pattern)"""
        a0, a1 = bus.axles[0], bus.axles[-1]
        out = [(a0 - 0.35, STEMS), (a1 + 0.85, BUNCH)]
        return out

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        if band and k >= band[1]:
            return self.roof                               # the Setras' strip over the glazing
        top = (band[0] if band else bus.R_BAND0) - 1
        marks = self.marks(bus)
        if not right:
            marks.append(((bus.axles[0] + bus.axles[1]) / 2 - 0.4, WORD))
        for x0, pat in marks:
            c, r = int((x - x0) // bus.pw()), top - k
            if x >= x0 and 0 <= r < len(pat) and c < len(pat[0]) and pat[r][c] != ".":
                return INK[pat[r][c]]
        return None

    def front(self, bus, v, k):
        """white corners, the word on the blue middle"""
        if k <= 3 and abs(v) > bus.W2 - (0.52 if k > 1 else 0.36):
            return WHITE if k != 2 or isinstance(bus, CM.SetraFace) else None                 # row 2: the Crossway's lamps
        if k == 4 and abs(v) < 0.34 and not isinstance(bus, CM.SetraFace):
            return GREEN if v < 0 else WHITE
        return None

    def screen_band(self, v):
        """the Setra's strip under the windscreen is blue, with the word"""
        return WHITE if abs(v) < 0.34 else BLUE


M.LIVERIES[PlzenKraj.slug] = PlzenKraj


class YellowDoor:
    """the doors behind the front one: yellow leaves under the glass"""

    def door(self, x, k):
        c = super().door(x, k)
        d0 = self.DOORS[0][1]
        band = self.band_at(x) or (self.R_BAND0, 0)
        if c is None or x < d0 or not self.SKIRT <= k < band[0]:
            return c
        return Sh(YELLOW) if c != M.BLACK or k < band[0] - 1 else c


class SetraS416LE(CM.SetraS415LE):
    """Setra S 416 LE business: 13.04 m on two axles, the S 415 LE with 0.86 m more between the axles"""
    real_len = 13.04
    axles = (2.72, 9.58)
    BAND = ((0.0, 13.04, 4, 11),)
    RISE = (9.05, 10.85)
    DOORS = ((0.30, 1.25, "le"), (7.80, 9.00, "le"))
    AC = (4.9, 9.0)
    HATCHES = (3.5, 11.1)

    def pillars(self, right):
        if right:
            return (2.45, 3.95, 5.45, 6.70, 10.60, 11.95)
        return (2.45, 3.95, 5.45, 6.95, 8.45, 9.95, 11.40)

    def markers(self):
        return (1.9, 4.6, 7.4, self.real_len - 0.45)


class SetraCap:
    """the cap over the windscreen white like the roof"""

    def front_face(self, v, av, k, d):
        return Sh(self.lv.roof) if k == self.R_TOP - 1 else super().front_face(v, av, k, d)


Crossway108 = type("Crossway108", (YellowDoor, M.CrosswayLELine108), {})
Setra418 = type("Setra418", (SetraCap, YellowDoor, CM.SetraS418LE), {})
Setra518 = type("Setra518", (SetraCap, YellowDoor, P.Setra500Face, CM.SetraS418LE), {"__doc__": "Setra S 518 LE: the S 418 body with the 500 front"})
Setra416 = type("Setra416", (SetraCap, YellowDoor, SetraS416LE), {})


# ---------------------------------------------------------------------- MAN EL 293
def _pal(c):
    return {f: sum(int(v * k) << s for v, s in zip(c, (16, 8, 0))) for f, k in (("top", 1.0), ("S", 0.97), ("SE", 0.93), ("E", 0.87))}


P_BLUE, P_BLUE_SK, P_YEL, P_WHITE = _pal(BLUE), _pal((0x0B, 0x58, 0xBC)), _pal(YELLOW), _pal(WHITE)
P_INK = {k: _pal(v) for k, v in INK.items()}


def man(base):
    """the MAN body `base` (praha_man.OldGen) in the paint of the kraj"""
    class PlzenMan(base):
        reds = []
        sidedisp = None

        def c(self, pal, face):
            swap = {id(PM.GREY): P_WHITE if face == "top" else P_BLUE, id(PM.GREY_SK): P_BLUE_SK, id(PM.AC_A): P_WHITE}
            return super().c(swap.get(id(pal), pal), face)

        def upper_pal(self, u, right):
            return P_WHITE

        def side(self, face, u, h, pu, ph):
            c = super().side(face, u, h, pu, ph)
            if face == "right" and self.SKIRT + ph <= h < self.band_bot(u, True):
                for d0, d1 in self.doors_r[1:]:
                    if d0 <= u < d1:
                        return self.c(P_YEL, face)
            return c

        def lower_extra(self, face, u, h, pu, ph, right):
            c = super().lower_extra(face, u, h, pu, ph, right) if right else None
            if c is not None and right and u > self.engine_r[0]:
                return c
            r = int((self.band_bot(u, right) - h) // ph)
            marks = [(self.axles[0] - 0.35, STEMS), (self.axles[-1] + 0.85, BUNCH)]
            if not right:
                marks.append((sum(self.axles[:2]) / 2 - 0.4, WORD))
            for x0, pat in marks:
                k = int((u - x0) // pu)
                if u >= x0 and 0 <= r < len(pat) and k < len(pat[0]) and pat[r][k] != ".":
                    return self.c(P_INK[pat[r][k]], face)
            return None

        def front(self, face, v, h, pv, ph):
            c = super().front(face, v, h, pv, ph)
            W, mb = self.W, self.var.get("mask_top", 1.12)
            if h < self.SKIRT or h >= mb:
                return self.c(P_WHITE, face) if h >= self.H - ph else c
            if 0.60 <= h < 0.60 + ph and (v < pv or v > W - pv):
                return c                                              # the lamps
            if min(v, W - v) < 0.55:
                return self.c(P_WHITE, face)
            return self.c(P_BLUE, face)

        def rear(self, face, v, h, pv, ph):
            if self.SKIRT + ph <= h < 1.72 and PM.rgb(PM.TAIL) != (c := super().rear(face, v, h, pv, ph)):
                return self.c(P_BLUE, face)
            c = super().rear(face, v, h, pv, ph)
            return self.c(P_WHITE, face) if h >= self.H - ph else c
    PlzenMan.__name__ = "Plzen" + base.__name__
    return PlzenMan


# ---------------------------------------------------------------------- Dekstra LE 37 (VTPsim's sheet)
class RPlzen(KS.RLivery):
    """the repaint of the Dekstra: white bonnet corners and roof, blue lower body, the yellow leaves of the rear door"""
    body = BLUE
    roof = (0xF2, 0xF2, 0xF0)
    sticker = False
    DOOR = (0.74, 0.97)

    def side(self, px):
        if px.rk < 1:
            return WHITE if int(round(px.h * px.H)) == 0 else KS.BLACK
        if px.u < 0.07:
            return WHITE
        for u0, pat in ((0.50, WORD), (0.60, BUNCH)):
            c, r = int((px.u - u0) * px.N), px.rk - 1
            if px.u >= u0 and 0 <= r < len(pat) and c < len(pat[0]) and pat[r][c] != ".":
                return INK[pat[r][c]]
        return BLUE

    def front(self, px):
        return WHITE if px.h < 0.2 or not 0.28 <= px.lr <= 0.72 else BLUE

    def rear(self, px):
        return WHITE if px.h < 0.10 else BLUE


KS.RLIVERIES["plzenskykraj"] = RPlzen


def _daily(source, spec, **kw):
    """VTPsim's sheet repainted, then the panes of the rear door under the window line in yellow (the repaint leaves dark glass alone)"""
    base = KS.load_row(source)
    tiles = KS.repaint_job(source, spec, sticker=False, **kw)("plzenskykraj")
    for c, d in enumerate(KS.DIRS):
        if KS.VIS[d] != "R":
            continue
        face, u, h, _ = KS.geometry(base[c], d, spec[d])
        hb = KS.band_bottom(base[c], face, h)
        for y in range(128):
            for x in range(128):
                if face[y, x] == KS.SIDE and RPlzen.DOOR[0] <= u[y, x] <= RPlzen.DOOR[1] and h[y, x] > hb and KS.glassy(base[c][y, x]):
                    tiles[c][y, x] = YELLOW
    return [tiles]


def dekstra():
    return _daily(KS.LF38_BASE, KS.LF38_SPEC, ac=(0.70, 0.90), pods=False)


def rosero():
    return _daily(KS.FIRST_BASE, KS.FIRST_SPEC)

"""Bodies and paints of the coaches and vans on the long-distance lines of the
Jihomoravský and Moravskoslezský timetable sheets (requests of the two timetable
sessions, 2026-12-22).
idsjmk.py lists the families and builds them; each goes into the pak of its
operator's kraj (IDSJMK, IDSOK for Olomoucký, IDZK for Zlínský kraj) or, for
STUDENT AGENCY, into RegioJet's.

Photo numbers are seznam-autobusu.cz dokumentacka ids, opened on 2026-12-22.
"""
import numpy as np

import iredo_models as M
import iredo_coachmodels as CM
import dpp_coaches as DC
import odis as O
import odis_town as T
import praha_small as PS
import regions as R
from iredo_models import BLACK, HEAD, PLATE, CHROME, GRILLE, GRILLE_DK, SCREEN, SCREEN_HI
from iredo_coachmodels import SILVER
from rj_vrender import Sh

LED = M.LED
CELL = 0.27                        # one pixel along the side in the ne / sw views (m)


def word(bus, x, k, right, xc, k0, glyphs):
    """lettering on the side: glyphs are rows of a string, top row first, '.' =
    nothing; centred on xc, its lowest row at k0. It reads left to right on both
    sides: the right side shows the front on the right, the left side on the left."""
    row = k0 + len(glyphs) - 1 - k
    if not 0 <= row < len(glyphs):
        return None
    n = len(glyphs[row])
    x0 = xc - n * CELL / 2
    i = int(np.floor((x - x0) / CELL))
    if not 0 <= i < n:
        return None
    c = glyphs[row][n - 1 - i if right else i]
    return None if c == "." else c


# ====================================================================== bodies
class IrizarI6S(CM.I4Face, CM.CoachBus):
    """Irizar i6S Efficient 15.37 on Scania: 15.37 x 2.55 m, three axles (tag axle),
    doors 1-1-0. The raised cap over the front of the roof, the window line that
    drops towards the windscreen, high glazing over the luggage bays (2TL 6292,
    photos of 25 March 2024 and 12 October 2025)."""
    real_len = 15.37
    axles = (2.75, 10.15, 11.55)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 15.37, 8, 14),)
    DOORS = ((0.35, 1.25, "hf"), (8.10, 8.95, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    AC = None
    HATCHES = (12.6,)
    FAIRING = (0.45, 6.20, 0.24, 0.22)
    FAIRING_ROOF = True

    def band_k0(self, x):
        return 6 if x < 1.45 else 7 if x < 2.30 else None

    def pillars(self, right):
        if right:
            return (2.45, 4.60, 6.75, 9.90, 12.00, 13.90)
        return (2.45, 4.60, 6.75, 8.90, 11.05, 13.20)

    def markers(self):
        return (2.4, 5.2, 7.4, 13.0, self.real_len - 0.50)

    def seams(self, right):
        return (4.3, 6.0, 12.8) if right else (4.3, 6.0, 7.7, 12.8)


class EvadysH(CM.IrisbusEvadysH):
    """Irisbus Evadys H 12,8M as 2BU 6531 stands (photos 373817, 439604): white cap
    and roof edge, the window line that drops at the driver's window, the louvre on
    the left rear corner, the big black windscreen with the display behind it"""
    BAND = ((0.0, 12.8, 7, 13),)
    ENGINE_GRILLE = False

    def band_k0(self, x):
        return 6 if x < 2.20 else None

    def deco(self, x, k, right):
        if not right and self.real_len - 1.30 <= x < self.real_len - 0.35 and 2 <= k < 6:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return None


class EvadysH12(CM.IrisbusEvadysH):
    """Irisbus Evadys H 12M, doors 1-2-0 with the double door just ahead of the rear
    axle, the silver strip along the roof edge and the raised cap in body colour
    (1TD 1432, photos 456396, 425980)"""
    real_len = 12.0
    axles = (2.65, 8.45)
    BAND = ((0.0, 12.0, 7, 12),)
    DOORS = ((0.30, 1.25, "hf"), (6.45, 7.65, "hf"))
    FAIRING = (0.35, 11.55, 0.22, 0.22)
    ENGINE_GRILLE = False

    def band_k0(self, x):
        return 6 if x < 2.20 else None

    def deco(self, x, k, right):
        if not right and self.real_len - 0.95 <= x < self.real_len - 0.35 and 2 <= k < 6:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return super().deco(x, k, right)

    def pillars(self, right):
        if right:
            return (2.60, 4.50, 9.10, 10.55)
        return (2.60, 4.50, 6.40, 8.30, 10.20)

    def seams(self, right):
        return (4.0, 5.6, 9.8) if right else (4.0, 5.6, 7.2, 9.8)


class MagelysPro128(R.MagelysPro):
    """Iveco Magelys PRO 12,8M: one step longer than the 12,2M (7M9 98000)"""
    real_len = 12.8
    axles = (2.75, 9.45)
    BAND = ((0.0, 12.8, 7, 13),)
    DOORS = ((0.30, 1.20, "hf"), (7.90, 8.70, "hf"))
    AC = (5.4, 9.0)
    HATCHES = (3.2, 11.0)

    def pillars(self, right):
        if right:
            return (2.60, 4.70, 6.80, 9.60, 11.20)
        return (2.60, 4.70, 6.80, 8.90, 11.00)


class CrosswayDoubleDoor(M.IrisbusCrossway):
    """Irisbus Crossway 12M with the wide second door: 5B3 4315 (2008), doors 2-2-0,
    both glazed to the step (photos 138532, 71737)"""
    DOORS = ((0.30, 1.40, "le"), (6.75, 7.95, "le"))

    def pillars(self, right):
        if right:
            return (2.62, 4.10, 5.45, 9.20, 10.60)
        return (2.62, 4.10, 5.60, 7.10, 8.60, 10.10)


class EvadysFace2025:
    """Iveco Evadys front of the 2025 model: the windscreen runs down into one deep
    black mask, IVECO in grey on the body colour between slim lamps, a black slot
    in the bumper (photos 441380, 451396)"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return LED if -0.95 < v < 0.55 else BLACK
        if k >= 6:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k in (4, 5):
            return BLACK
        if d is not None:
            return Sh(d)
        if k == 3:
            if av > self.W2 - 0.45:
                return HEAD
            return Sh(SILVER) if av < 0.55 else Sh(self.lv.body)
        if k == 2:
            return BLACK if av < self.W2 - 0.55 else Sh(self.lv.body)
        if k == 1:
            return PLATE if av < 0.28 else Sh(self.lv.body)
        return Sh(self.lv.bumper or self.lv.seam)


class Evadys13R(EvadysFace2025, R.Evadys13):
    """Iveco Evadys 13M of 2025, doors 1-0-1: the rear door behind the rear axle
    (7Z9 6869). The glazing drops in a straight slope to the front corner."""
    DOORS = ((0.30, 1.25, "hf"), (10.85, 11.70, "hf"))
    BAND = ((0.0, 12.96, 7, 13),)

    def deco(self, x, k, right):
        if self.SKIRT + 1 < k < self.R_BAND0 and x < 0.55 + (k - 2) * 0.42 and x > 0.14:
            return BLACK
        return None

    def pillars(self, right):
        if right:
            return (2.60, 4.70, 6.80, 8.90)
        return (2.60, 4.70, 6.80, 8.90, 11.00)


class TourismoRHFace:
    """Mercedes-Benz Tourismo RH (2006-2017) front: the windscreen up to the roof
    with the display behind it, body colour below, big clear lamps at the corners,
    the star between them (photo 123539)"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return LED if av < 0.85 else BLACK
        if k >= 6:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k in (2, 3) and av > self.W2 - (0.52 if k == 3 else 0.42):
            return HEAD
        if k == 3 and av < 0.20:
            return BLACK                                  # the star's black slot
        if k == 1 and av < 0.28:
            return PLATE
        if d is not None:
            return Sh(d)
        if k == 2:
            return Sh(GRILLE_DK) if av < 0.75 else Sh(self.lv.body)
        return Sh(self.lv.body)


class TourismoRH(TourismoRHFace, CM.CoachBus):
    """Mercedes-Benz Tourismo RH: 12.14 x 2.55 m, two axles, doors 1-1-0 with the
    middle door just ahead of the rear axle, A/C in the middle of the roof, the
    louvre on the left rear corner (4Z3 1951, photos 123539, 123540)"""
    real_len = 12.14
    axles = (2.76, 8.85)
    R_TOP = 13
    R_BAND0 = 7
    BAND = ((0.0, 12.14, 7, 13),)
    DOORS = ((0.32, 1.22, "hf"), (7.25, 8.10, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (8, 11)
    AC = (4.6, 7.6)
    AC_H = 0.20
    HATCHES = (3.0, 10.2)
    ENGINE_GRILLE = False

    def band_k0(self, x):
        return 6 if x < 1.60 else None

    def deco(self, x, k, right):
        if not right and self.real_len - 0.95 <= x < self.real_len - 0.40 and 4 <= k < 7:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return None

    def pillars(self, right):
        if right:
            return (2.45, 4.35, 6.25, 9.10, 10.75)
        return (2.45, 4.35, 6.25, 8.15, 10.05)

    def seams(self, right):
        return (4.2, 5.7, 10.3) if right else (4.2, 5.7, 7.2, 10.3)


class TourismoRHD16(TourismoRH):
    """Mercedes-Benz Tourismo 16 RHD/2: the 13.0 m two-axle body of the same generation, one more window (7Z4 0230,
    vuz/113298, white; dimensions of the type, no photo of the bus)"""
    real_len = 13.0
    axles = (2.76, 9.70)
    BAND = ((0.0, 13.0, 7, 13),)
    DOORS = ((0.32, 1.22, "hf"), (8.10, 8.95, "hf"))
    AC = (4.8, 8.0)
    HATCHES = (3.0, 11.0)

    def pillars(self, right):
        return (2.45, 4.35, 6.25, 9.95, 11.60) if right else (2.45, 4.35, 6.25, 8.15, 10.05, 11.75)

    def seams(self, right):
        return (4.2, 5.9, 11.1) if right else (4.2, 5.9, 7.6, 11.1)


class FuturaFace:
    """VDL Futura FHD2 front: the tall windscreen with the display behind its top,
    a black apron under it, lamps drawn up the corners"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return Sh(self.lv.body) if av > self.W2 - 0.22 else (LED if av < 0.85 else BLACK)
        if k >= 6:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k == 5:
            return BLACK
        if k in (3, 4) and av > self.W2 - (0.30 if k == 4 else 0.46):
            return HEAD
        if k == 4:
            return Sh(CHROME) if av < 0.25 else BLACK     # VDL on the apron
        if k == 1 and av < 0.28:
            return PLATE
        if d is not None:
            return Sh(d)
        if k == 2:
            return Sh(GRILLE_DK) if av < 0.70 else Sh(self.lv.body)
        return Sh(self.lv.body if k else self.lv.seam)


class FuturaFHD2(FuturaFace, CM.CoachBus):
    """VDL Futura FHD2-129: 12.9 x 2.55 m, two axles, doors 1-1-0. Its mark is the
    body-colour arch behind the front axle, from the skirt up over the glazing"""
    real_len = 12.9
    axles = (2.85, 9.25)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 12.9, 8, 14),)
    DOORS = ((0.35, 1.25, "hf"), (7.55, 8.40, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    AC = (5.0, 8.2)
    AC_H = 0.18
    HATCHES = (3.4, 10.8)

    def band_k0(self, x):
        return 6 if x < 1.50 else 7 if x < 2.20 else None

    def deco(self, x, k, right):
        if k >= self.R_BAND0 and k < self.R_TOP:
            x0 = 2.40 + 0.09 * (k - self.R_BAND0)
            if x0 <= x < x0 + 0.32:
                return Sh(self.lv.body)
        return None

    def pillars(self, right):
        if right:
            return (4.60, 6.50, 9.40, 11.20)
        return (4.60, 6.50, 8.40, 10.30)

    def seams(self, right):
        return (4.4, 6.0, 10.8) if right else (4.4, 6.0, 7.6, 10.8)


class TourlinerFace:
    """Neoplan Tourliner front: the raked windscreen under the dark dome, a black
    apron, narrow lamps drawn outwards, the wide grille slot (photo 455860)"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return BLACK
        if k >= 5:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k == 4:
            return BLACK
        if k == 3 and av > self.W2 - 0.55:
            return HEAD
        if k == 1 and av < 0.28:
            return PLATE
        if d is not None:
            return Sh(d)
        if k == 2:
            return Sh(GRILLE_DK) if av < 0.62 else Sh(self.lv.body)
        return Sh(self.lv.body if k else self.lv.seam)


class TourlinerSHDL(TourlinerFace, CM.CoachBus):
    """Neoplan N 2216/3 SHDL Tourliner: 13.9 x 2.55 m, three axles (tag axle), doors
    1-1-0. Its mark is the slanted pillar in body colour behind the front door and
    the driver's window, from the roof down and back to the sill, and the dark dome
    over the cab (the two-axle SHD on photo 455860; none of BUS B0B05)."""
    real_len = 13.9
    axles = (2.78, 9.40, 10.85)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 13.9, 8, 14),)
    DOORS = ((0.35, 1.20, "hf"), (7.90, 8.70, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    AC = (6.0, 9.2)
    AC_H = 0.16
    HATCHES = (3.8, 11.8)
    ENGINE_GRILLE = False

    def band_k0(self, x):
        return 6 if x < 1.60 else 7 if x < 2.50 else None

    def deco(self, x, k, right):
        L = self.real_len
        if self.R_BAND0 - 1 <= k < self.R_TOP:
            x0 = 1.55 + 0.20 * (self.R_TOP - 1 - k)
            if x0 <= x < x0 + 0.34:
                return Sh(self.lv.body)
        if not right and L - 1.10 <= x < L - 0.35 and 3 <= k < 6:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return None

    def roof(self, u, v):
        return BLACK if self.X(u) < 1.00 else super().roof(u, v)

    def pillars(self, right):
        if right:
            return (4.90, 6.90, 9.60, 11.60)
        return (4.90, 6.90, 8.90, 10.90)

    def seams(self, right):
        return (4.3, 5.9, 12.4) if right else (4.3, 5.9, 7.5, 12.4)


class JetlinerC(TourlinerSHDL):
    """Neoplan Jetliner C: 13.1 x 2.55 m, two axles, doors 1-1-0, the Tourliner's
    slanted pillar, front and dark dome (B0B 0BUS3, photo vhdfoto 40209)"""
    real_len = 13.1
    axles = (2.78, 9.60)
    BAND = ((0.0, 13.1, 8, 14),)
    DOORS = ((0.35, 1.20, "hf"), (7.95, 8.75, "hf"))
    AC = (5.4, 8.6)
    HATCHES = (3.8, 11.2)

    def pillars(self, right):
        if right:
            return (4.90, 6.90, 9.70, 11.40)
        return (4.90, 6.90, 8.90, 10.90)

    def seams(self, right):
        return (4.3, 5.9, 11.4) if right else (4.3, 5.9, 7.5, 11.4)


class LionsCoach12(R.LionsCoachL):
    """MAN RHC 444 Lion's Coach: the 12 m two-axle body, the raised cap over the front
    of the roof in body colour, louvres on both rear corners (B0B 0BUS2, photos
    454807, 452613)"""
    real_len = 12.0
    axles = (2.78, 8.75)
    BAND = ((0.0, 12.0, 8, 13),)
    DOORS = ((0.35, 1.20, "hf"), (7.05, 7.85, "hf"))
    AC = None
    HATCHES = (7.2, 10.2)
    FAIRING = (0.40, 5.00, 0.24, 0.20)
    FAIRING_ROOF = True
    ENGINE_GRILLE = False

    def deco(self, x, k, right):
        L = self.real_len
        if L - 1.35 <= x < L - 0.30 and 2 <= k < 6:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return super().deco(x, k, right)

    def roof(self, u, v):
        return CM.CoachBus.roof(self, u, v)

    def pillars(self, right):
        if right:
            return (2.80, 4.90, 6.70, 9.10, 10.70)
        return (2.80, 4.90, 7.00, 9.10, 10.90)

    def seams(self, right):
        return (4.3, 5.8, 10.3) if right else (4.3, 5.8, 7.3, 10.3)


class SetraGTFace:
    """Setra S 4xx GT-HD front: the windscreen from the roof to a black foot, body
    colour below with the SETRA letters, big lamps under orange indicators
    (photos 409349, 316636)"""

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k >= 6:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k == 5:
            return BLACK
        if av > self.W2 - 0.48 and k in (2, 3, 4):
            return Sh(M.MARKER) if k == 4 else HEAD if k == 3 else Sh(self.lv.body)
        if k == 1 and av < 0.28:
            return PLATE
        if d is not None:
            return Sh(d)
        if k == 3 and av < 0.55:
            return BLACK if int(av / 0.18) % 2 == 0 else Sh(self.lv.body)     # S E T R A
        return Sh(self.lv.body if k else self.lv.seam)


class SetraS415GTHD(SetraGTFace, CM.CoachBus):
    """Setra S 415 GT-HD: 12.2 x 2.55 m, two axles, doors 1-1-0 with the middle door
    ahead of the rear axle, the glazing that sweeps down behind the driver's window
    and the front door, the long A/C box (2Z6 1844)"""
    real_len = 12.2
    axles = (2.76, 8.84)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 12.2, 8, 14),)
    DOORS = ((0.32, 1.22, "hf"), (7.25, 8.05, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    HUB_COVER = True
    AC = (3.6, 8.2)
    AC_H = 0.16
    HATCHES = (10.4,)
    ENGINE_GRILLE = False

    def deco(self, x, k, right):
        if 4 <= k < self.R_BAND0 and 1.20 <= x < 1.45 + 0.09 * (k - 3) ** 2:
            return BLACK                                  # the sweep
        L = self.real_len
        if not right and L - 1.10 <= x < L - 0.35 and 3 <= k < 7:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return None

    def pillars(self, right):
        if right:
            return (4.30, 6.10, 8.90, 10.60)
        return (4.30, 6.10, 7.90, 9.70, 11.0)

    def seams(self, right):
        return (4.2, 5.7, 10.4) if right else (4.2, 5.7, 7.2, 10.4)


class BeulasAura(CM.CoachBus):
    """Irisbus Beulas Aura: 15.0 x 2.55 m (67 seats; the length is an assumption),
    three axles, doors 1-1-0. The body colour rises from the front corner in one long
    curve to the high window line; black from there up (7U5 8558, photos 450260,
    451987)"""
    real_len = 15.0
    axles = (2.85, 10.05, 11.45)
    R_TOP = 14
    R_BAND0 = 8
    BAND = ((0.0, 15.0, 8, 14),)
    DOORS = ((0.35, 1.25, "hf"), (8.05, 8.90, "hf"))
    WRAP_K0 = 6
    REAR_GLASS = (9, 12)
    AC = (6.4, 9.4)
    AC_H = 0.16
    HATCHES = (4.0, 12.6)
    ENGINE_GRILLE = False

    def deco(self, x, k, right):
        if 3 <= k < self.R_BAND0 and 1.24 <= x < 1.30 + 2.1 * ((k - 2) / 5) ** 2.4:
            return BLACK                                  # the curve behind the cab
        L = self.real_len
        if L - 1.20 <= x < L - 0.35 and 3 <= k < 7:
            return Sh(GRILLE) if k % 2 else Sh(GRILLE_DK)
        return None

    def front_face(self, v, av, k, d):
        top = self.R_TOP
        if k >= top:
            return Sh(self.lv.roof)
        if k == top - 1:
            return BLACK
        if k >= 6:
            if av > self.W2 - 0.07:
                return BLACK
            return SCREEN_HI if k == top - 2 else SCREEN
        if k in (4, 5):
            return BLACK
        if k == 3:
            return HEAD if av > self.W2 - 0.55 else BLACK
        if k == 1 and av < 0.28:
            return PLATE
        if d is not None:
            return Sh(d)
        if k == 2 and av < 0.50:
            return Sh(SILVER)
        return Sh(self.lv.body if k else self.lv.seam)

    def pillars(self, right):
        if right:
            return (4.60, 6.70, 9.70, 11.70, 13.50)
        return (4.60, 6.70, 8.80, 10.90, 13.00)

    def seams(self, right):
        return (4.4, 6.0, 12.6) if right else (4.4, 6.0, 7.6, 12.6)


class CrosswayLineRetro(M.CrosswayLine):
    """the Irisbus Crossway 12M 4H3 5533 (2008), rebuilt in 2022 with the front of the
    Iveco Crossway; doors 1-1-0 (vhdfoto 42073)"""


class IrisbusLE108Hranice(M.IrisbusCrosswayLE108):
    """Irisbus Crossway LE 10,8M with a single rear door, 2-2-1 (8T3 0334, photos
    448566, 327660)"""
    DOORS = ((0.32, 1.32, "le"), (4.55, 5.75, "le"), (8.85, 9.60, "le"))
    KHK_STICKER = False
    CSAD_SWEEP = False

    def pillars(self, right):
        if right:
            return (2.62, 4.0, 6.30, 7.70)
        return super().pillars(right)


class SorCN12Film(O.OSorCN12):
    """SOR CN 12 with a film over the side windows (9T2 8711, photos 444235, 443245):
    the panes show the paint's film colour and never light up"""

    def side(self, u, z, right):
        c = super().side(u, z, right)
        x, k = self.X(u), self.row(z)
        if c in (M.GLASS, M.GLASS_HI) and not (right and self.door(x, k) is not None):
            return Sh(self.lv.FILM_HI if c is M.GLASS_HI else self.lv.FILM)
        return c


class FlixTourismo(DC.TourismoNew):
    """the DPP Tourismo RHD M/2 body in FlixBus green with the black roof and the white
    FLIXBUS on the sides (register of 1AB J177; no photo of the bus there)"""
    GREEN = (0x6E, 0xCC, 0x14)

    def body(self):
        return self.GREEN

    def roofc(self):
        return (0x22, 0x24, 0x22)

    def seamc(self):
        return (0x58, 0xA8, 0x0E)

    def over_band(self, x, k, right):
        return Sh(self.roofc())

    def ac(self, face, u, v, z):
        return (0x2E, 0x30, 0x2E) if face == "+z" else Sh((0x1C, 0x1E, 0x1C))

    def decor(self, x, k, right):
        c = word(self, x, k, right, 5.4, 5, ["##.#.##.#.##", "#..#..#.#.##"])
        return Sh((0xF4, 0xF6, 0xF2)) if c else None

    def rear_decor(self, v, k):
        return Sh((0xF4, 0xF6, 0xF2)) if k == 6 and abs(v) < 0.55 else None


class KarosaRecreo(CM.KarosaAxer):
    """Karosa C 955.1071 Récréo (2006), the Axer body with the lamps in body colour
    over a grey bumper, doors 2-2-0 (2TX 4291, photo 450267)"""

    def front_face(self, v, av, k, d):
        if k == 2:
            return HEAD if self.W2 - 0.62 < av < self.W2 - 0.12 else Sh(self.lv.body)
        if k == 5:
            return Sh(self.lv.body) if av > self.W2 - 0.10 else BLACK
        if k <= 1 and not (k == 1 and av < 0.28):
            return Sh((0x8E, 0x90, 0x92))
        return super().front_face(v, av, k, d)


# ====================================================================== liveries
class Paint(M.Livery):
    sticker = False


TURQ = (0x16, 0xA6, 0xB8)          # Arriva's light turquoise (photos of 2TL 6292)


class ArrivaTurquoise(Paint):
    """Arriva light blue / turquoise all over with the pale slash that runs from the
    roof down to the front wheel arch and the white arriva under the windows"""
    slug = "jc-arrivamodra"
    body = TURQ
    roof = (0x2C, 0xB4, 0xC4)
    ac = (0x2C, 0xB4, 0xC4)
    seam = (0x12, 0x8E, 0x9E)
    PALE = (0xE2, 0xF0, 0xF4)
    WHITE = (0xF2, 0xF6, 0xF6)

    def side(self, bus, x, k, right):
        x0 = 2.05 + 0.085 * k
        if x0 <= x < x0 + 0.34:
            return self.PALE
        return self.WHITE if word(bus, x, k, right, 5.6, 5, ["#......", "##.#.##"]) else None

    def front(self, bus, v, k):
        return self.WHITE if k == 3 and 0.42 <= v < 0.72 else None


class ArrivaExpress(Paint):
    """white with the big turquoise 'arrivaexpress' between the axles; the register
    calls it a turquoise wrap, the photos (373829 of 2023, 442404 of 2026) show the
    white coach with the lettering"""
    slug = "jc-arrivaexpress"
    A = (0x34, 0x9C, 0xA6)
    X = (0x0E, 0x7C, 0x88)

    def side(self, bus, x, k, right):
        c = word(bus, x, k, right, 5.9, 5, ["......X..X......", "aaa.aaXXXXXXX.XX"])
        return {"a": self.A, "X": self.X}.get(c)


class White(Paint):
    slug = "jc-bila"


class TisnovLow(Paint):
    """ČSAD Tišnov white-blue on the high-floor Crossway: the light blue line over
    the dark blue one a third of the way down the side, from behind the front axle
    to the rear corner (photos 138532, 71737)"""
    slug = "jc-tisnov"
    LIGHT = (0x4C, 0xA6, 0xE0)
    DARK = (0x24, 0x3C, 0x9C)
    ROW = 4

    def side(self, bus, x, k, right):
        if x < bus.axles[0] + 0.55 + 0.25 * (self.ROW - k) or x > bus.real_len - 0.25:
            return None
        return self.LIGHT if k == self.ROW else self.DARK if k == self.ROW - 1 else None


class ZGroupGreen(Paint):
    """Z-Group bus white with the green landscape along the skirt between the axles
    and the green and blue Z-GROUP BUS under the windows (photo 451396)"""
    slug = "jc-zgroup"
    GREEN = (0x22, 0xA6, 0x5C)
    LIGHT = (0x5C, 0xC4, 0x7E)
    NAVY = (0x2C, 0x4A, 0x74)
    # the skyline: height in rows over the skirt at equal steps from the front axle back
    HILLS = (1, 2, 3, 2, 2, 3, 4, 3, 2, 2, 3, 3, 2, 3, 4, 4, 3, 2, 2, 3, 2, 1)

    def side(self, bus, x, k, right):
        a0, a1 = bus.axles[0] + 0.75, bus.axles[1] - 0.70
        if a0 <= x < a1:
            h = self.HILLS[int((x - a0) / (a1 - a0) * len(self.HILLS))]
            top = bus.SKIRT + h - 1
            if k <= top:
                return self.LIGHT if k == top and h > 2 else self.GREEN
        c = word(bus, x, k, right, 6.4, 6, ["G.NNNNN.GG"])
        return {"G": self.GREEN, "N": self.NAVY}.get(c)


class CsadVsetin(Paint):
    """ČSAD Vsetín white with a grey stripe over a green one under the windows, the
    dark ČSAD emblem on them, both running round the front and the rear (photos
    123539, 123540)"""
    slug = "jc-csadvsetin"
    GREEN = (0x1F, 0x94, 0x4A)
    GREY = (0x9E, 0xA2, 0xA4)
    DARK = (0x14, 0x46, 0x3E)

    def side(self, bus, x, k, right):
        if word(bus, x, k, right, 5.3, 4, ["###", "###"]):
            return self.DARK
        if x < 2.0 or x > bus.real_len - 2.2:
            return None
        return self.GREY if k == 5 else self.GREEN if k == 4 else None

    def front(self, bus, v, k):
        if k == 4:
            return self.DARK if 0.30 <= v < 0.72 else self.GREEN
        return self.GREY if k == 5 else None

    def rear(self, bus, v, k):
        if k == 6:
            return self.DARK if abs(v) < 0.28 else self.GREEN
        return None


class Autoexpres(Paint):
    """Autoexpres white with graphics in two greens (the register's words; no photo
    of 2BV 5544 there): drawn as two green sweeps up the rear of the side, in the
    greens of the operator's BUBUBUS coach (photo 330617)"""
    slug = "jc-autoexpres"
    GREEN = (0x2E, 0xA8, 0x3C)
    DARK = (0x12, 0x74, 0x34)

    def side(self, bus, x, k, right):
        if k >= bus.R_BAND0:
            return None
        d = x - (bus.real_len - 4.9 + 0.42 * (k - 1))
        if d >= 1.25:
            return self.DARK
        return self.GREEN if d >= 0 else None

    def front(self, bus, v, k):
        return self.GREEN if k == 2 and av_between(v, 0.70, 1.10) else None

    def rear(self, bus, v, k):
        return self.DARK if bus.SKIRT < k < bus.REAR_GLASS[0] - 1 and abs(v) < bus.W2 - 0.22 else None


class TurquoiseMetallic(Paint):
    """turquoise metallic all over (BUB UBUS6 on line 721330, by the register's words)"""
    slug = "jc-tyrkysova"
    body = (0x1E, 0x8E, 0x9A)
    roof = (0x34, 0x9E, 0xAA)
    ac = (0x34, 0x9E, 0xAA)
    seam = (0x18, 0x78, 0x82)


class AutokaremOrange(Paint):
    """Autokarem.cz orange all over, the black bobosped emblem low by the front door
    (B0B 0BUS2, photos 454807, 452613)"""
    slug = "jc-autokarem"
    body = (0xE6, 0x58, 0x26)
    roof = (0xEE, 0x6C, 0x3A)
    ac = (0xEE, 0x6C, 0x3A)
    seam = (0xBE, 0x46, 0x1C)

    def side(self, bus, x, k, right):
        return BLACK if k == 2 and 1.75 <= x < 2.15 else None


class BoboexpressRed(Paint):
    """red all over with the black boboexpress lettering between the axles (B0B
    0BUS3, photo vhdfoto 40209 of 2025)"""
    slug = "jc-boboexpress"
    body = (0xD8, 0x2A, 0x2C)
    roof = (0xE2, 0x3C, 0x3E)
    ac = (0xE2, 0x3C, 0x3E)
    seam = (0xB2, 0x20, 0x22)

    def side(self, bus, x, k, right):
        if word(bus, x, k, right, 6.2, 4, ["#..#........", "############"]):
            return BLACK
        return None

    def front(self, bus, v, k):
        return BLACK if k == 3 and abs(v) < 0.40 else None


class SilverMetallic(Paint):
    """silver metallic all over with the small dark Z-GROUP BUS lettering (2Z6 1844,
    photo 409349)"""
    slug = "jc-stribrna"
    body = (0xA9, 0xAC, 0xB4)
    roof = (0xBC, 0xBF, 0xC6)
    ac = (0xBC, 0xBF, 0xC6)
    seam = (0x8C, 0x8F, 0x97)
    INK = (0x34, 0x3A, 0x46)

    def side(self, bus, x, k, right):
        return self.INK if word(bus, x, k, right, 5.2, 5, ["..#...", "######"]) else None


class RetrobusYellow(Paint):
    """RETROBUS yellow all over (Evadys H 1TD 1432, photos 456396, 425980)"""
    slug = "jc-retrobus"
    body = (0xF2, 0xA0, 0x18)
    roof = (0xF6, 0xAC, 0x28)
    ac = (0xF6, 0xAC, 0x28)
    seam = (0xC8, 0x80, 0x10)


class RetrobusBlackRoof(RetrobusYellow):
    """yellow under the glazing, black from the windows up over the whole roof
    (Magelys PRO 7M9 98000, photos 452498, 456641)"""
    slug = "jc-retrobus-cerna"
    roof = (0x20, 0x20, 0x24)
    ac = (0x2A, 0x2A, 0x2E)

    def side(self, bus, x, k, right):
        return BLACK if k >= bus.R_BAND0 else None

    def rear(self, bus, v, k):
        return BLACK if k >= bus.REAR_GLASS[0] else None


class RetrobusBlueRoof(RetrobusYellow):
    """yellow under black glazing, the light blue roof of the coach's earlier paint
    (Beulas Aura 7U5 8558 since August 2026, photos 450260, 451987)"""
    slug = "jc-retrobus-modra"
    roof = (0x5A, 0x98, 0xD6)
    ac = (0x6A, 0xA4, 0xDC)

    def side(self, bus, x, k, right):
        return BLACK if k >= bus.R_BAND0 else None

    def rear(self, bus, v, k):
        return BLACK if k >= bus.REAR_GLASS[0] else None


class RetrobusMask(RetrobusYellow):
    """yellow all over with the black mask under the windscreen (Crossway 4H3 5533,
    vhdfoto 42073)"""
    slug = "jc-retrobus-maska"

    def front(self, bus, v, k):
        return BLACK if k == 4 else None


class CsadGreenLed(T.CsadWG):
    """3ČSAD white-green with green LED displays"""
    slug = "jc-3csad"
    disp = (0x62, 0xD6, 0x4A)


class Olympia(Paint):
    """the shopping centre Olympia Olomouc: pink all over, the film over the windows
    included, a magenta front and rear bumper, light blue and magenta graphics (SOR CN
    12 9T2 8711, photos 444235, 443245)"""
    slug = "jc-olympia"
    PINK = (0xE6, 0x86, 0xBA)
    MAGENTA = (0xC4, 0x2A, 0x90)
    FILM = (0xC0, 0x6C, 0x9C)
    FILM_HI = (0xCC, 0x7A, 0xAA)
    SKY = (0x8E, 0xC4, 0xE4)
    body = PINK
    roof = (0xEE, 0xE2, 0xEA)
    ac = (0xEE, 0xE8, 0xEC)
    seam = (0xD0, 0x72, 0xA6)
    bumper = MAGENTA
    disp = (0x62, 0xD6, 0x4A)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        if band and k >= band[1]:
            return self.MAGENTA if x < 1.2 else None
        if x < 0.55 and k < 5:
            return self.MAGENTA                           # the front's colour round the corner
        d = x - 7.6 - 0.30 * k
        if 0 <= d < 0.55:
            return self.SKY                               # the figure over the rear half
        if k in (2, 4) and int(x / 0.54) % 3 == 0 and 1.6 < x < 7.0:
            return self.MAGENTA                           # the thin line drawing
        return None

    def front(self, bus, v, k):
        return self.MAGENTA if k <= 4 else None

    def rear(self, bus, v, k):
        if k <= 1:
            return self.MAGENTA
        return self.MAGENTA if k in (3, 4) and -0.95 <= v < -0.45 else None


class VvAutobusy(Paint):
    """VV autobusy: navy lower body rising to the roof at the rear, a white belt under
    the windows that takes the whole front, the light blue stripe in it (Crossway 12M
    of the same paint, photos 387320, 394225)"""
    slug = "jc-vvautobusy"
    NAVY = (0x24, 0x2A, 0x6C)
    SKY = (0x3C, 0x82, 0xD0)

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        b0 = band[0] if band else bus.R_BAND0
        L = bus.real_len
        if x > L - 1.55 - 0.45 * (b0 - 1 - min(k, b0 - 1)):
            return self.NAVY
        if k <= b0 - 4 or (k == b0 - 3 and x > 0.55):
            return self.NAVY if x > 0.20 else None
        return self.SKY if k == b0 - 2 and 3.0 <= x < L - 2.6 else None

    def front(self, bus, v, k):
        return self.NAVY if k <= 2 and abs(v) > 0.72 else None

    def rear(self, bus, v, k):
        return self.NAVY


def av_between(v, a, b):
    return a <= abs(v) < b


for _lv in (ArrivaTurquoise, ArrivaExpress, White, TisnovLow, ZGroupGreen, CsadVsetin, Autoexpres,
            TurquoiseMetallic, RetrobusYellow, RetrobusBlackRoof,
            AutokaremOrange, BoboexpressRed, SilverMetallic, RetrobusBlueRoof, RetrobusMask, CsadGreenLed,
            Olympia, VvAutobusy):
    M.LIVERIES[_lv.slug] = _lv


# ====================================================================== vans
class Van(PS.Bus):
    """a factory van in one paint: body colour on bonnet, roof and pillars, dark
    plastic bumpers and side strip. The spec adds paint=(top, side), trim=(top, side)
    and trim_z, the height the strip reaches on the sides."""

    def __init__(self, sp):
        super().__init__(sp)
        self.paint, self.trim = sp["paint"], sp["trim"]

    def tex(self, p):
        if p.face == "top" and p.box == "body" and p.z < self.zr - 0.01:
            return PS.col(self.paint, "top")               # bonnet, foot of the windscreen
        return super().tex(p)

    def tex_roof(self, p, u):
        return PS.col(self.paint, "top")

    def tex_pod(self, p, u, k):
        return PS.col(self.trim, p.face)

    def cant(self, p, u):
        return PS.col(self.paint, p.face)

    def lower_pair(self, u, right):
        return self.paint

    def lower(self, p, u, right):
        return PS.col(self.trim if p.z < self.sp["trim_z"] else self.paint, p.face)

    def tex_screen(self, p):
        return PS.col(self.paint, "front") if abs(p.t) > self.HW - 0.12 else PS.GLASS2

    def tex_front(self, p):
        a, z, HW = abs(p.t), p.z, self.HW
        lamp, grille = self.sp["lamp"], self.sp["grille"]
        if a > HW - 0.42 and lamp[0] <= z < lamp[1]:
            return PS.HEADL if a < HW - 0.10 else PS.col(self.paint, "front")
        if a < 0.58 and grille[0] <= z < grille[1]:
            return PS.BLACK
        if z < 0.50 and a < 0.28:
            return M.PLATE
        return PS.col(self.trim if z < self.sp["bumper_z"] else self.paint, "front")

    def tex_rear(self, p):
        a, z, HW = abs(p.t), p.z, self.HW
        if z < 0.50:
            return M.PLATE if a < 0.28 else PS.col(self.trim, "rear")
        if a > HW - 0.18 and 0.75 <= z < 1.45:
            return PS.TAILL
        if self.zw0 <= z < self.zw1 and a < HW - 0.18:
            return PS.FRAME if a < 0.05 and self.sp.get("split", True) else PS.GLASS
        return PS.col(self.paint, "rear")


# Mercedes-Benz Sprinter Tourer 211 CDI (907), 5.93 x 2.02 x 2.36 m, wheelbase
# 3.67 m, the low roof, sliding door on the right (3BC 1057, 3BH 3219; photos
# 388123, 427441 in the earlier Gepard Express wrap: red with dark plastic
# bumpers and side strip; plain red since December 2025 by the register)
SPRINTER_TOURER = dict(
    L=5.93, W=2.02, axles=[1.00, 4.67], wr=0.36, z0=0.30, zr=2.36, zw0=1.30, zw1=2.02, zb=1.25,
    hood=1.12, rake=[(0.55, 1.45), (0.80, 1.80), (1.05, 2.36)],
    doors=[], ldoors=[(1.05, 1.90)], drv=(1.05, 1.90), sidedisp=(9, 9),
    engine=None, glass=(1.10, 5.75), pitch=1.25, pods=[(1.60, 2.60, 0.10, 0.62, "ac")],
    mirror_u=1.00, mirror_z=(1.25, 1.65), front="van", rear="van",
    lamp=(0.80, 1.05), grille=(0.62, 1.02), bumper_z=0.75, trim_z=0.62,
    paint=((0xDC, 0x26, 0x24), (0xCC, 0x20, 0x20)), trim=((0x42, 0x43, 0x46), (0x3A, 0x3B, 0x3E)),
    livery=dict(kind="A"),
)
# Peugeot Expert (second generation, 2012), 5.13 x 1.90 x 1.94 m, wheelbase
# 3.12 m, dark grey (1TX 6965; no photo on the register)
PEUGEOT_EXPERT = PS.mk(
    SPRINTER_TOURER, L=5.13, W=1.90, axles=[0.95, 4.07], wr=0.33, zr=1.94, zw0=1.12, zw1=1.68, zb=1.08,
    hood=1.00, rake=[(0.60, 1.25), (0.90, 1.50), (1.20, 1.94)],
    ldoors=[(1.15, 2.00)], drv=(1.15, 2.00), glass=(1.20, 4.98), pods=[],
    mirror_u=1.10, mirror_z=(1.05, 1.35), lamp=(0.72, 0.95), grille=(0.38, 0.62), bumper_z=0.0, trim_z=0.0,
    split=False, paint=((0x5C, 0x60, 0x66), (0x52, 0x55, 0x5A)))


# Erduman Iveco Daily 70C21 (2024), about 8.0 x 2.3 m: the converted minibus body behind
# the Daily's own bonnet, plain white (8M2 4610, photos 442802, 455223); the length is an
# assumption
DAILY_ERDUMAN = PS.mk(
    PS.SPRINTER_W, L=8.00, axles=[1.00, 5.55], hood=1.20, glass=(0.85, 7.75),
    rake=[(0.40, 1.55), (0.60, 1.95), (0.72, 2.82)],
    pods=[(5.40, 7.20, 0.22, 0.72, "ac")])


def van_rows(spec):
    def build():
        m = Van(spec)
        return [[PS.render(d, m.boxes(), m.tex, m.L, np.array(PS.ORIGINS[d]))[0] for d in PS.DIRS]]
    return build

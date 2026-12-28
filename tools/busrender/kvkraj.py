"""The paint of the Karlovarský kraj's own buses (agency IDOK, families listed in idsjmk.py): white all over (RAL 9010), no stripes; the kraj's sign, a V of a narrow lower blue wedge and a taller red one with the dark words
"Karlovarský kraj" beside it, on the front, both sides and the rear, and the smaller IDOK sign towards the rear axle. After the notes of the Karlovarský timetable session (vehicles_for_pak.md, 28 December 2026) and the photographs named
there (Dopraváček.eu and busportal.cz, November 2023), which were looked at only.
"""
from __future__ import annotations

import iredo_coachmodels as CM
import iredo_models as M
import khk_small as KS
import odis as O

WHITE, BLUE, RED, TEXT = (0xF6, 0xF6, 0xF3), (0x1B, 0x33, 0x85), (0xCE, 0x2A, 0x42), (0x8A, 0x90, 0xA8)
INK = {"B": BLUE, "R": RED, "T": TEXT}
# column 0 on the viewer's left; the wedges and the two lines of words
SIGN = ["..R.....", "B.R.TTTT", ".BR.TT.."]
SIGN2 = ["B.R.TTTT", ".BR.TT.."]
IDOK = ["T.BR.TT", "TTTTTT."]


def at(pat, col, row):
    """the ink of a pattern at a column and a row, or None"""
    if 0 <= row < len(pat) and 0 <= col < len(pat[0]) and pat[row][col] != ".":
        return INK[pat[row][col]]
    return None


class KarlovarskyKraj(M.Livery):
    slug = "karlovarskykraj"
    body, roof, ac, seam = WHITE, (0xF2, 0xF2, 0xEF), (0xEE, 0xEE, 0xEB), (0xDE, 0xDF, 0xDC)
    sticker = False
    disp = led = M.LED

    def side(self, bus, x, k, right):
        band = bus.band_at(x)
        top = (band[0] if band else bus.R_BAND0) - 1
        a0, a1 = bus.axles[0], bus.axles[-1]
        # the front of the bus is on the viewer's right on the door side and on their left on the other, the words always read from left to right
        for x0, pat in ((a0 + (0.95 if right else 0.55), SIGN2), (a1 - (0.35 if right else 1.75), IDOK)):
            c = int((x - x0) // bus.pw())
            ink = at(pat, len(pat[0]) - 1 - c if right else c, top - k)
            if x >= x0 and ink:
                return ink
        return None

    def front(self, bus, v, k):
        return at(["BRTTT"], int((v + 0.42) // 0.17), 2 - k) if v >= -0.42 else None

    def rear(self, bus, v, k):
        return at(SIGN, int((v + 0.30) // 0.17), 5 - k) if v >= -0.30 else None


M.LIVERIES[KarlovarskyKraj.slug] = KarlovarskyKraj


class SorICNG105(O.Regio, CM.SorICN105):
    """SOR ICNG 10,5 (2023): the ICN 10,5 with its silver brow and lamp pods, the long high white tank box over the front half, a low box behind it, the thin dark line along the side"""
    AC = (1.4, 5.7)
    AC_H = 0.42
    REAR_AC = (7.6, 9.9, 0.20)
    HATCHES = ()
    DISP = M.LED
    LOW_RUB = True

    def low(self):
        return dict(super().low(), AC_H=0.28, REAR_AC=(7.6, 9.9, 0.12))


class RKvk(KS.RLivery):
    """the Rošero: white all over, the black bumper left as drawn"""
    body = WHITE
    roof = (0xF2, 0xF2, 0xEF)
    sticker = False

    def side(self, px):
        for u0, pat in ((0.40, SIGN), (0.68, IDOK)):
            c = int((px.u - u0) * px.N)
            ink = at(pat, len(pat[0]) - 1 - c if KS.VIS[px.d] == "R" else c, px.rk - 1)
            if px.u >= u0 and ink:
                return ink
        return WHITE

    def front(self, px):
        if px.h > 0.88:
            return (0x2A, 0x2B, 0x2E)
        ink = at(["BR.TT"], int((px.lr - 0.36) * 9), px.rk - 1) if px.lr >= 0.36 else None
        return ink or WHITE

    def rear(self, px):
        ink = at(SIGN[1:], int((px.lr - 0.28) * 9), px.rk - 2) if px.lr >= 0.28 else None
        return ink or WHITE


KS.RLIVERIES["karlovarskykraj"] = RKvk


def rosero():
    return [KS.repaint_job(KS.FIRST_BASE, KS.FIRST_SPEC, sticker=False)("karlovarskykraj")]

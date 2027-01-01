#!/usr/bin/env python3
"""OLD STYLE, only for the sheets still made this way; new trains: tools/blendrender (since 2027-01-01).

DP Praha: the cars of the Petřín funicular.

    python tools/railrender/dpp_funicular.py                # both families
    python tools/railrender/dpp_funicular.py lanovka_2026   # only this family dir
    python tools/railrender/dpp_funicular.py --preview DIR  # also write 4x previews

Sheets: vehicle-rail/dpp/<family>/sprites/<livery>.png. Drawn from scratch with the
pak128.cs-calibrated box renderer (railkit) in the old render style (style.py).
Cars of 12.1-12.3 m as length 6, 2.40-2.45 m wide. Heights are in model px of 0.375 m.

Sources (research 2026-09-26, cs.wikipedia, dpp.cz, Commons photos):
  1985 Vagónka Studénka cars (3rd generation, last ran 13 Sep 2024): cream body,
  teal-green window frames, skirt and front apron; 2026 Doppelmayr / Garaventa cars
  (4th generation, trial service from 22 Sep 2026): white shell framing gloss-black
  ends, almost fully glazed sides, dark roof.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE))
FAM_DIR = os.path.join(REPO, "vehicle-rail", "dpp")

import railkit as R  # noqa: E402
import style  # noqa: E402
from railkit import Paint, Part, Lit  # noqa: E402
from render import DIRS  # noqa: E402

PX = 0.375                 # metres per model px

# ------------------------------------------------------------------ colours
DARK = (0x24, 0x26, 0x28)       # rubber, seams, underframe
BOGIE = (0x23, 0x24, 0x26)
BOGIE_FRAME = (0x3C, 0x3F, 0x42)
UNDER = (0x2E, 0x30, 0x32)
CABGLASS = (0x1C, 0x20, 0x24)   # windscreens: plain (not lit)
DISPLAY = (0x16, 0x17, 0x18)
DISPLAY_TXT = (0xF0, 0x8A, 0x20)
WHITE = (0xEE, 0xEF, 0xEC)

# Petřín 1985
F_CREAM = (0xE6, 0xDE, 0xC4)
F_TEAL = (0x1C, 0x6A, 0x66)
F_ROOF = Paint((0xCE, 0xC6, 0xAE), top=(0xDA, 0xD2, 0xBA))
# Petřín 2026
N_WHITE = (0xEE, 0xF0, 0xF0)
N_BLACK = (0x16, 0x18, 0x1A)
N_ROOF = Paint((0x4A, 0x4E, 0x52), top=(0x58, 0x5C, 0x60))


def P(c):
    return Paint(c)


# ------------------------------------------------------------------ helpers
def bogies(parts, u0, L, M, centres, W, owner, zb):
    for bm in centres:
        c = u0 + bm / M
        parts.append(Part(c - 0.55, c + 0.55, -W + 0.12, W - 0.12, 0.0, zb,
                          lambda f, u, v, z, d: P(BOGIE_FRAME) if (f in ("+v", "-v") and z > zb - 0.7)
                          else P(BOGIE), owner))


def in_spans(m, spans):
    for i, sp in enumerate(spans):
        if sp[0] <= m <= sp[1]:
            return i, sp
    return None, None


# ------------------------------------------------------------------ funicular
class Funicular:
    """Petřín funicular car, drawn level (the engine draws every vehicle level on
    slopes as well). gen: 1985 | 2026. Both ends are cab ends: headlights at the
    leading end, tail lights at the trailing end."""

    L = 6.0

    def __init__(self, gen, u0=0.0, owner="C"):
        self.gen, self.u0, self.owner = gen, u0, owner
        self.Lm = 12.1 if gen == 1985 else 12.3
        self.M = self.Lm / self.L
        self.W = 0.92 * (2.40 if gen == 1985 else 2.45) / 2.85
        self.ZB = 1.4
        self.ZS = 8.0
        self.ZR = 8.6
        # 4 compartments, each with a door on both sides (1985: door + 2 windows)
        cm = self.Lm / 4
        self.comp = [(k * cm, (k + 1) * cm) for k in range(4)]

    def side_old(self, f, u, v, z, d):
        m = (u - self.u0) * self.M
        if z >= 7.6:
            return P(F_CREAM)
        if z < 2.4:
            return P(F_TEAL)                                  # teal skirt
        # compartments: door (front third) then two windows, teal frames
        for (a, b) in self.comp:
            if a <= m <= b:
                w = b - a
                door = (a + 0.15, a + 0.15 + 0.85)
                if door[0] <= m <= door[1]:
                    if 2.8 <= z <= 7.3 and door[0] + 0.1 <= m <= door[1] - 0.1:
                        return R.GLASS
                    return P(F_TEAL)
                wa = door[1] + 0.2
                ww = (b - 0.2 - wa) / 2
                for k in range(2):
                    x0 = wa + k * ww
                    if x0 + 0.04 <= m <= x0 + ww - 0.04 and 3.2 <= z <= 7.5:
                        if x0 + 0.12 <= m <= x0 + ww - 0.12 and 3.4 <= z <= 7.3:
                            return R.GLASS_HI if z > 6.6 else R.GLASS
                        return P(F_TEAL)
        return P(F_CREAM)

    def face_old(self, f, u, v, z, d, lead):
        av = abs(v)
        if z >= 7.6:
            return P(F_CREAM)
        if 4.2 <= z <= 7.3 and av <= self.W - 0.08:
            # 3-pane windscreen with cream mullions
            if abs(av - self.W / 3) < 0.05:
                return P(F_CREAM)
            return P(CABGLASS)
        if z < 4.0:
            if 1.9 <= z <= 2.6 and 0.40 <= av <= 0.62:
                return Lit(R.HEAD if lead else R.TAIL)
            if 2.9 <= z <= 3.5 and av <= 0.12:
                return P(WHITE)                               # DPP logo
            return P(F_TEAL)                                  # teal front apron
        return P(F_CREAM)

    def side_new(self, f, u, v, z, d):
        m = (u - self.u0) * self.M
        if z >= 7.2:
            return P(N_WHITE)                                 # white shell top edge
        if z < 3.0:
            return P(N_WHITE)                                 # white skirt
        if m < 0.45 or m > self.Lm - 0.45:
            return P(N_WHITE)                                 # shell frames the ends
        # glazing with slim black mullions ~1.3 m apart; door sills in white
        n = 9
        span = self.Lm - 0.7
        k = (m - 0.35) / span * n
        if abs(k - round(k)) * span / n < 0.06:
            return P(N_BLACK)
        for (a, b) in self.comp:
            if a + 0.3 <= m <= a + 1.1 and z < 3.3:
                return P(N_WHITE)
        return R.GLASS_HI if z > 6.8 else R.GLASS

    def face_new(self, f, u, v, z, d, lead):
        av = abs(v)
        if av > self.W - 0.14 or z >= 7.4 or z < 2.0:
            return P(N_WHITE)                                 # white frame round the end
        if z >= 4.6:
            return P(N_BLACK)                                 # windscreen, gloss black
        if 2.2 <= z <= 2.8 and 0.36 <= av <= 0.56:
            return Lit(R.HEAD if lead else R.TAIL)
        if 3.4 <= z <= 4.0 and av <= 0.1:
            return P(WHITE)                                   # DPP logo
        return P(N_BLACK)

    def parts(self):
        u0, L, W, o = self.u0, self.L, self.W, self.owner
        old = self.gen == 1985
        side = self.side_old if old else self.side_new
        face = self.face_old if old else self.face_new
        roof = F_ROOF if old else N_ROOF

        def body(f, u, v, z, d):
            if f == "+z":
                return roof
            if f in ("+v", "-v"):
                return side(f, u, v, z, d)
            return face(f, u, v, z, d, f == "-u")

        parts = [Part(u0 + 0.05, u0 + L - 0.05, -W, W, self.ZB, self.ZS, body, o)]
        gut = P(style.GUTTER)
        parts.append(Part(u0 + 0.08, u0 + L - 0.08, -W + 0.05, W - 0.05, self.ZS, self.ZS + 0.3,
                          lambda f, u, v, z, d: roof if f == "+z" else gut, o))
        parts.append(Part(u0 + 0.15, u0 + L - 0.15, -W + 0.15, W - 0.15, self.ZS + 0.3, self.ZR,
                          lambda f, u, v, z, d: roof, o))
        if not old:     # black equipment box at each roof end
            bx = Paint((0x22, 0x24, 0x26), top=(0x2E, 0x30, 0x32))
            for (a, b) in ((0.5, 1.4), (L - 1.4, L - 0.5)):
                parts.append(Part(u0 + a, u0 + b, -0.45, 0.45, self.ZR, self.ZR + 0.5, lambda *a_: bx, o))
        # frame + two axles (funicular cars run on two single axles / short bogies)
        parts.append(Part(u0 + 0.6, u0 + L - 0.6, -W + 0.18, W - 0.18, 0.0, self.ZB,
                          lambda *a_: P(UNDER), o))
        bogies(parts, u0, L, self.M, (2.2, self.Lm - 2.2), W, o, self.ZB)
        return parts


# ------------------------------------------------------------------ families
# family dir -> (vehicles: [(id, builder)], liveries: {slug: (en, cs)})
FAMILIES = {
    "lanovka_1985": dict(liv="kremovozelena", rows=[
        ("1985", lambda: Funicular(1985).parts()),
    ]),
    "lanovka_2026": dict(liv="bilocerna", rows=[
        ("2026", lambda: Funicular(2026).parts()),
    ]),
}


def rows_of(fam, polish=True):
    rows = []
    for (_, build) in FAMILIES[fam]["rows"]:
        parts = build()
        rows.append([R.vehicle_tile(parts, [], d, 0.0, {"C"}) for d in DIRS])
    if polish:
        from PIL import Image
        sheet = np.zeros((128 * len(rows), 1024, 3), np.uint8)
        for r, tiles in enumerate(rows):
            for c, t in enumerate(tiles):
                sheet[r * 128:(r + 1) * 128, c * 128:(c + 1) * 128] = t
        sheet = np.array(style.polish(Image.fromarray(sheet), **style.POLISH))
        rows = [[sheet[r * 128:(r + 1) * 128, c * 128:(c + 1) * 128] for c in range(8)]
                for r in range(len(rows))]
    return rows


def main(argv):
    prev = None
    if "--preview" in argv:
        i = argv.index("--preview")
        prev = argv[i + 1]
        del argv[i:i + 2]
    fams = argv or list(FAMILIES)
    for fam in fams:
        rows = rows_of(fam)
        out = os.path.join(FAM_DIR, fam, "sprites", FAMILIES[fam]["liv"] + ".png")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        R.save_rows(rows, out)
        print("wrote", out)
        if prev:
            os.makedirs(prev, exist_ok=True)
            R.preview(rows, os.path.join(prev, fam + ".png"),
                      labels=[v for (v, _) in FAMILIES[fam]["rows"]])


if __name__ == "__main__":
    main(sys.argv[1:])

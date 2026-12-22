#!/usr/bin/env python3
"""Draw the Czech road signs of motorways and roads for motor vehicles (signal-road/).

IZ 1a Dálnice, IZ 1b Konec dálnice (green), IZ 2a Silnice pro motorová vozidla, IZ 2b its end (blue), after the drawings of the
Ministry of Transport (decree 294/2015; Commons "CZ-IZ01a Dálnice (2016)" and sisters, public domain). The faces are set pixel by
pixel, since a scaled drawing turns to mush at this size.

Sheet: 4 columns (the image directions N, S, W, E), one row of images, then a row with the cursor (col 0) and the 32x32 icon
(col 1), as tools/sign_extract.py writes it. Every image holds a pair of signs, one on each side of the road: the face in S and E,
the back in N and W; the back of an end sign carries the no-entry disc for drivers coming the wrong way. The posts stand where
those of pak128.cs's Autobahn_* signs stand.

Usage:
    python tools/gen_roadsigns.py signal-road/dalnice/sprites [--variant C]

Variant C (a 12 px face with the white rim of the real sign) is the owner's pick of 2026-12-23. A and B are the old size without
and with the rim, D is as large as C without it.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pak_extract import SPECIAL_PALETTE  # noqa: E402

BG = (231, 255, 255)
GREEN, BLUE, RED, WHITE = (0, 122, 66), (0, 78, 160), (204, 16, 32), (244, 244, 244)
POST_L, POST_D = (174, 176, 178), (142, 145, 148)
BACK, BACK_EDGE = (120, 124, 128), (98, 102, 106)

# W white, h half tone, . the field
MOTORWAY = {
    10: """
..........
...W..W...
...W..W...
...W..W...
..hW..Wh..
..WW..WW..
..........
.WWWWWWWW.
.W......W.
..WW..WW..
..WW..WW..
..WW..WW..
.hWW..WWh.
.WWW..WWW.
.WWW..WWW.
..........""",
    12: """
............
...hW..Wh...
...hW..Wh...
...WW..WW...
...WW..WW...
..hWW..WWh..
............
.WWWWWWWWWW.
..W......W..
..hWW..WWh..
..hWW..WWh..
..WWW..WWW..
..WWW..WWW..
.hWWW..WWWh.
.hWWW..WWWh.
.WWWW..WWWW.
.WWWW..WWWW.
............""",
    14: """
..............
....WW..WW....
....WW..WW....
...hWW..WWh...
...hWW..WWh...
...WWW..WWW...
...WWW..WWW...
..............
.WWWWWWWWWWWW.
..W........W..
...WWW..WWW...
...WWW..WWW...
..hWWW..WWWh..
..hWWW..WWWh..
..WWWW..WWWW..
..WWWW..WWWW..
.hWWWW..WWWWh.
.hWWWW..WWWWh.
.WWWWW..WWWWW.
..............""",
}
CAR = {
    10: """
..........
..........
..........
...WWWW...
..W....W..
..W....W..
.WWWWWWWW.
.W.WWWW.W.
.W.WWWW.W.
.WWWWWWWW.
.WWWWWWWW.
.WW....WW.
..........
..........
..........
..........""",
    12: """
............
............
............
............
...WWWWWW...
...W....W...
..W......W..
.WWWWWWWWWW.
.W..WWWW..W.
.W..W..W..W.
.WWWWWWWWWW.
.WWWWWWWWWW.
.WW......WW.
............
............
............
............
............""",
    14: """
..............
..............
..............
..............
....WWWWWW....
...W......W...
...W......W...
..W........W..
.WWWWWWWWWWWW.
.W..WWWWWW..W.
.W..W....W..W.
.WWWWWWWWWWWW.
.WWWWWWWWWWWW.
..WW......WW..
..WW......WW..
..............
..............
..............
..............
..............""",
}
# variant -> width of the field, white rim round it
VARIANTS = {"A": (10, False), "B": (10, True), "C": (12, True), "D": (14, False)}
SIGNS = {"Motorway-Start": ("motorway", False), "Motorway-End": ("motorway", True), "Expressway-Start": ("car", False), "Expressway-End": ("car", True)}
# the left edge and the top of the old 10x16 plates per image, and their slant (+1: down to the right)
OLD = [(((64, 33), (118, 60)), 1, False), (((0, 65), (54, 92)), 1, True), (((0, 60), (54, 33)), -1, False), (((64, 92), (118, 65)), -1, True)]


def mix(a, b, t):
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


def face(sign, variant):
    """the flat plate as a dict (x, y) -> colour and its size"""
    kind, end = SIGNS[sign]
    n, rim = VARIANTS[variant]
    field = GREEN if kind == "motorway" else BLUE
    rows = (MOTORWAY if kind == "motorway" else CAR)[n].strip().split("\n")
    h = len(rows)
    P = {(x, y): {"W": WHITE, "h": mix(field, WHITE, 0.5), ".": field}[ch] for y, r in enumerate(rows) for x, ch in enumerate(r)}
    if end:                                                # the red stroke from the lower left to the upper right corner
        t = 2 if n < 14 else 3
        for y in range(h):
            x0 = round((h - 1 - y) * (n - t) / (h - 1))
            for x in range(x0, x0 + t):
                P[x, y] = RED
    if rim:
        P = {(x + 1, y + 1): c for (x, y), c in P.items()}
        n, h = n + 2, h + 2
        for x in range(n):
            P[x, 0] = P[x, h - 1] = WHITE
        for y in range(h):
            P[0, y] = P[n - 1, y] = WHITE
    return P, n, h


def disc(w):
    """no entry (B 2) for the back of an end sign"""
    P, r = {}, w / 2
    for y in range(w + 2):
        for x in range(w):
            dx, dy = x + 0.5 - r, (y + 0.5 - (w + 2) / 2) * w / (w + 2)
            if dx * dx + dy * dy <= r * r + 0.3:
                P[x, y] = WHITE if abs(y + 0.5 - (w + 2) / 2) < 1.1 and abs(dx) < r - 1.6 else RED
    return P


def stand(im, x0, top, slant, plate, w, h, back, end):
    """one sign on its two posts; x0, top: the old 10x16 plate here. The feet stay where they were; a wider plate is centred on
    them and pushed in where it would leave the tile"""
    px = im.load()
    X = min(max(x0 + 5 - w // 2, 0), 128 - w)

    def off(x):
        return top + ((x - x0) // 2 if slant > 0 else (x0 + 9 - x) // 2)
    gap = 2 if w < 14 else 3
    feet = (X + w // 2 - 1 - gap, X + w // 2 - 1 + gap)
    for f in feet:
        for y in range(off(f) + 15, off(f) + 32):
            px[f, y], px[f + 1, y] = POST_L, POST_D
    for i in range(w):
        t = off(X + i) + 16 - h
        for j in range(h):
            px[X + i, t + j] = plate[i, j] if not back else (BACK_EDGE if j in (0, h - 1) or i in (0, w - 1) else BACK)
    if back:
        for f in feet:
            for y in range(off(f) + 17 - h, off(f) + 15):
                px[f, y], px[f + 1, y] = POST_L, POST_D
        if end:
            d = min(w, 12)
            for (i, j), c in disc(d).items():
                x = X + (w - d) // 2 + i
                px[x, off(x) + 16 - h + (h - d - 2) // 2 + j] = c


def big_face(sign, n=22):
    """the sign for the icon, drawn from its outlines at 8x and scaled down: here there is room for the real proportions"""
    kind, end = SIGNS[sign]
    s = 8
    N = n * s
    field = GREEN if kind == "motorway" else BLUE
    im = Image.new("RGB", (N, N), field)
    d = ImageDraw.Draw(im)
    k = N / 100
    q = lambda pts: [(x * k, y * k) for x, y in pts]                            # noqa: E731
    d.rectangle([5 * k, 5 * k, 95 * k, 95 * k], fill=WHITE)
    d.rectangle([9.5 * k, 9.5 * k, 90.5 * k, 90.5 * k], fill=field)
    if kind == "motorway":
        for m in (0, 1):
            f = (lambda pts: [(100 - x, y) for x, y in pts]) if m else (lambda pts: pts)
            d.polygon(q(f([(37, 14), (47, 14), (46.5, 39), (32, 39)])), fill=WHITE)
            d.polygon(q(f([(31, 48), (46, 48), (45, 87), (24, 87)])), fill=WHITE)
        d.rectangle([13 * k, 41 * k, 87 * k, 45.5 * k], fill=WHITE)
        for x in (19, 75):
            d.rectangle([x * k, 41 * k, (x + 6) * k, 51 * k], fill=WHITE)
    else:
        d.polygon(q([(33, 27), (67, 27), (76, 46), (84, 48), (84, 66), (16, 66), (16, 48), (24, 46)]), fill=WHITE)
        d.polygon(q([(35, 31), (65, 31), (71, 44), (29, 44)]), fill=field)
        for x in (24.5, 75.5):
            d.ellipse([(x - 5.5) * k, 49.5 * k, (x + 5.5) * k, 60.5 * k], fill=field)
        for y in (51, 56):
            d.rectangle([34 * k, y * k, 66 * k, (y + 2.4) * k], fill=field)
        for x in (21, 69):
            d.rectangle([x * k, 64 * k, (x + 10) * k, 73 * k], fill=WHITE)
    if end:
        d.line(q([(10, 90), (90, 10)]), fill=RED, width=int(9 * k))
    return im.resize((n, n), Image.LANCZOS)


def icon(sign):
    im = Image.new("RGB", (32, 32))
    px = im.load()
    for y in range(32):
        for x in range(32):
            v = 200 - (x + y) * 64 // 62
            px[x, y] = (v, v, v)
    for i in range(32):
        px[i, 0] = px[0, i] = (226, 226, 226)
        px[i, 31] = px[31, i] = (92, 92, 92)
    im.paste(big_face(sign), (5, 5))
    return im


def sheet(sign, variant):
    plate, w, h = face(sign, variant)
    end = SIGNS[sign][1]
    im = Image.new("RGB", (512, 256), BG)
    for col, (places, slant, front) in enumerate(OLD):
        t = Image.new("RGB", (128, 128), BG)
        for x0, top in places:
            stand(t, x0, top, slant, plate, w, h, not front, end)
        im.paste(t, (col * 128, 0))
    px = im.load()                                          # the cursor: the plate seen flat
    X, Y = 64 - w // 2, 128 + 88 - h
    for f in (X + w // 2 - 3, X + w // 2 + 1):
        for y in range(Y + h, Y + h + 20):
            px[f, y], px[f + 1, y] = POST_L, POST_D
    for (i, j), c in plate.items():
        px[X + i, Y + j] = c
    im.paste(icon(sign), (128, 128))
    special = {c[:3] for c in SPECIAL_PALETTE.values()}
    for y in range(256):
        for x in range(512):
            if px[x, y] in special and px[x, y] != BG:
                r, g, b = px[x, y]
                px[x, y] = (r, g, b - 1 if b else 1)
    return im


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--variant", default="C", choices=sorted(VARIANTS))
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for s in SIGNS:
        sheet(s, a.variant).save(a.out / f"{s.lower()}.png")
        print("wrote", a.out / f"{s.lower()}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

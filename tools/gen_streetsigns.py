#!/usr/bin/env python3
"""Draw the Czech street signs (signal-road/ulice/): one way (IP 4b), no entry (B 2), both on one tile, roundabout with give way (C 1 under P 4).

Usage:
    python tools/gen_streetsigns.py signal-road/ulice/sprites [--preview PNG]

Set pixel by pixel like the stop signs (tools/stoprender/signs.py), the style the owner approved on 28 December 2026: flat colours, no half tones, no white rim, 26-33 px high with
the post; a round sign stays round, the square plate is slanted across the road while its arrow stays upright and even.

Which picture is which (engine repo, documentation/fork-features/street-signs.md): the game asks for the picture of the direction the traffic comes FROM, in the order N, S, W, E.
Traffic keeps right, and the viewer looks from the south-east, so plates turned south or east show their face, those turned north or west their grey back.
  one way: at the end where the traffic comes in, on its right, facing it: N, S, W, E
  no entry (faces_exit=1): read by whoever would come in at the other end, so it faces S, N, E, W; on a bend the game goes by the way out
  roundabout: stands on the ring, on the first tile after an arm, and faces the driver coming from that arm: W, E, S, N
Sheet: 4 columns; row 0 the pictures; for the combined sign rows 1 and 2 its `part`s, the one way and the no entry sign alone (more than four pictures would make it a traffic light
for older programs); the last row the cursor (col 0) and the 32x32 icon (col 1).
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

BG = (231, 255, 255)
INK = dict(B=(0x14, 0x54, 0xC8), W=(0xF6, 0xF7, 0xF7), R=(0xD8, 0x1C, 0x28), G=(0x86, 0x8C, 0x92), P=(0xB4, 0xBA, 0xBE), p=(0x8C, 0x92, 0x98))
PLATE = ["BBBBBBBB"] * 10
ARROW = ["..WW..", ".WWWW.", "WWWWWW", "..WW..", "..WW..", "..WW..", "..WW.."]
DISC = ["..RRRR..", ".RRRRRR.", "RRRRRRRR", "RRRRRRRR", "RRRRRRRR", "RRRRRRRR", ".RRRRRR.", "..RRRR.."]
RING = ["....BBBB....",                                       # three arrows, one stroke each, anticlockwise: the right one up, the top one left, the bottom one right
        "..BBBBBBBB..",
        ".BBWBBBBBBB.",
        ".BWWWWWBWBB.",
        "BBBWBBBWWWBB",
        "BBBBBBBBWBBB",
        "BBWBBBBBWBBB",
        "BBWBBBWBWBBB",
        ".BWWWWWWBBB.",
        ".BBBBBWBBBB.",
        "..BBBBBBBB..",
        "....BBBB...."]
GIVE = ["RRRRRRRRRR", "RRWWWWWWRR", ".RRWWWWRR.", ".RRWWWWRR.", "..RRWWRR..", "..RRWWRR..", "...RRRR...", "....RR...."]

# where the foot of the post stands on the tile, and which way the plate is turned
CORNER = {"NW": (69, 66), "SE": (59, 125), "SW": (5, 93), "NE": (123, 98)}
READ_FROM = {"N": "NW", "S": "SE", "W": "SW", "E": "NE"}                          # the corner of a sign that faces the driver coming from there
ONE_WAY = [(READ_FROM[d], d) for d in "NSWE"]
NO_ENTRY = [(READ_FROM[d], d) for d in "SNEW"]
ROUND = [("NW", "W"), ("SE", "E"), ("SW", "S"), ("NE", "N")]


def face(kind: str, seen: bool, across: int) -> list[tuple[int, int, tuple]]:
    """(x from the post, height over the ground, colour) of every pixel; across: +1 a plate across a north-south road, whose right end is the lower one on the screen, -1 across an east-west one"""
    out = []

    def put(rows, base, slanted=False, plain=None):
        w = len(rows[0])
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != ".":
                    out.append((i - w // 2, base + len(rows) - 1 - j - (((i - w // 2) // 2) * across if slanted else 0), INK[plain or ch]))
    back = None if seen else "G"
    if kind == "oneway":
        put(PLATE, 17, True, back)
        if seen:
            put(ARROW, 19 if across > 0 else 18)
    elif kind == "noentry":
        put(DISC, 17, plain=back)
        if seen:                                          # the bar lies across the road like the plate, with one step
            out.extend((i - 4, 20 + dz + ((i < 4) == (across > 0)), INK["W"]) for i in range(1, 7) for dz in (0, 1))
    else:
        put(RING, 10, plain=back)
        put(GIVE, 22, plain=back)
    return out


def draw(img: Image.Image, kind: str, corner: str, facing: str) -> None:
    (X, Y), seen = CORNER[corner], facing in "SE"
    F = face(kind, seen, 1 if facing in "NS" else -1)
    if kind == "roundabout" and corner in ("SW", "NE"):       # its disc is wider and would be cut at the tile's edge
        X, Y = (X + 2, Y + 1) if corner == "SW" else (X - 2, Y - 1)
    top, low = max(h for _, h, _ in F), min(h for x, h, _ in F if x in (-1, 0))
    post = [(x, h, INK["P" if x else "p"]) for x in (-1, 0) for h in range(0, low + 1 if seen else top - 1)]
    for x, h, c in (post + F if seen else F + post):
        img.putpixel((X + x, Y - h), (*c, 255))


SIGNS = {"oneway": [[[("oneway", *q)] for q in ONE_WAY]], "noentry": [[[("noentry", *q)] for q in NO_ENTRY]], "roundabout": [[[("roundabout", *q)] for q in ROUND]]}
SIGNS["oneway-noentry"] = [[a + b for a, b in zip(SIGNS["oneway"][0], SIGNS["noentry"][0])], SIGNS["oneway"][0], SIGNS["noentry"][0]]


def icon(kinds: list[str]) -> Image.Image:
    ic = Image.new("RGBA", (32, 32), (196, 198, 200, 255))
    for q, kind in enumerate(kinds):
        x0 = 16 if len(kinds) == 1 else 8 + 15 * q
        flat = [(i - 4, 17 + j, INK["B"]) for j in range(10) for i in range(8)] + [(i - 3, 25 - j, INK[ch]) for j, r in enumerate(ARROW) for i, ch in enumerate(r) if ch != "."]
        px = flat if kind == "oneway" else face(kind, True, 1)
        low = min(h for x, h, _ in px if x in (-1, 0))
        for x, h, c in [(x, h, INK["P" if x else "p"]) for x in (-1, 0) for h in range(3, low + 1)] + px:
            if 0 <= x0 + x < 32 and 0 <= 34 - h < 32:
                ic.putpixel((x0 + x, 34 - h), (*c, 255))
    return ic


def sheet(name: str) -> Image.Image:
    rows = SIGNS[name]
    im = Image.new("RGBA", (512, 128 * (len(rows) + 1)), (*BG, 0))
    for j, row in enumerate(rows):
        for k, posts in enumerate(row):
            t = Image.new("RGBA", (128, 128), (*BG, 0))
            for p in sorted(posts, key=lambda p: CORNER[p[1]][1]):
                draw(t, *p)
            im.paste(t, (128 * k, 128 * j))
    y = 128 * len(rows)
    im.paste(im.crop((128, 64, 256, 128)), (0, y + 64))                          # the cursor is the picture of traffic from the south
    im.paste(icon(name.split("-")), (128, y))
    return im


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out", type=Path)
    ap.add_argument("--preview", type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    S = {n: sheet(n) for n in SIGNS}
    for n, im in S.items():
        flat = Image.new("RGB", im.size, BG)
        flat.paste(im, (0, 0), im)
        flat.save(a.out / f"{n}.png", optimize=True)
        print("wrote", a.out / f"{n}.png")
    if a.preview:
        o = Image.new("RGBA", (512, 128 * sum(im.height // 128 - 1 for im in S.values())), (104, 108, 112, 255))
        y = 0
        for im in S.values():
            im = im.crop((0, 0, 512, im.height - 128))
            o.alpha_composite(im, (0, y))
            y += im.height
        o.resize((o.width * 2, o.height * 2), 0).convert("RGB").save(a.preview)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

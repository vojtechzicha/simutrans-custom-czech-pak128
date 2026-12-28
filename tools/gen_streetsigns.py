#!/usr/bin/env python3
"""Draw the Czech street signs (signal-road/ulice/): one way (IP 4b), no entry (B 2), both on one tile, roundabout with give way (C 1 under P 4), minimum speed (C 6a), road closed (B 1 over the barrier Z 2).

Usage:
    python tools/gen_streetsigns.py signal-road/ulice/sprites [--preview PNG]

Set pixel by pixel like the stop signs (tools/stoprender/signs.py), the style the owner approved on 28 December 2026: flat colours, no half tones, no white rim, 26-33 px high with
the post; a round sign stays round, the square plate is slanted across the road while its arrow stays upright and even.

Which picture is which (engine repo, documentation/fork-features/street-signs.md): the game asks for the picture of the direction the traffic comes FROM, in the order N, S, W, E.
Traffic keeps right, and the viewer looks from the south-east, so plates turned south or east show their face, those turned north or west their grey back.
  one way: at the end where the traffic comes in, on its right, facing it: N, S, W, E
  no entry (faces_exit=1): read by whoever would come in at the other end, so it faces S, N, E, W; on a bend the game goes by the way out
  roundabout: stands on the ring, on the first tile after an arm, and faces the driver coming from that arm: W, E, S, N
  minimum speed: for both directions, a sign at each end of the road, on the right of the traffic that comes in there and facing it: N, S, W, E; its figures lean with the plate
  road closed: at each end a barrier across the whole road, over its middle the round sign, facing whoever comes in there: N, S, W, E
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

DISC10 = ["...BBBB...", ".BBBBBBBB.", ".BBBBBBBB.", "BBBBBBBBBB", "BBBBBBBBBB", "BBBBBBBBBB", "BBBBBBBBBB", ".BBBBBBBB.", ".BBBBBBBB.", "...BBBB..."]
DISC12 = ["....BBBB....", "..BBBBBBBB..", ".BBBBBBBBBB.", ".BBBBBBBBBB.", "BBBBBBBBBBBB", "BBBBBBBBBBBB", "BBBBBBBBBBBB", "BBBBBBBBBBBB", ".BBBBBBBBBB.", ".BBBBBBBBBB.", "..BBBBBBBB..", "....BBBB...."]
DIGIT = {"0": ["WWW", "W.W", "W.W", "W.W", "WWW"], "1": ["W", "W", "W", "W", "W"], "3": ["WWW", "..W", ".WW", "..W", "WWW"], "5": ["WWW", "W..", "WWW", "..W", "WWW"], "8": ["WWW", "W.W", "WWW", "W.W", "WWW"]}
CLOSED = ["..RRRRRR..", ".RRWWWWRR.", "RRWWWWWWRR", "RWWWWWWWWR", "RWWWWWWWWR", "RWWWWWWWWR", "RWWWWWWWWR", "RRWWWWWWRR", ".RRWWWWRR.", "..RRRRRR.."]
MIDDLE = {"N": (92, 82), "S": (36, 110), "W": (36, 82), "E": (92, 110)}             # the middle of the road at each end of the tile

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
    elif kind[:3] == "min":
        n = kind[3:]
        disc = DISC12 if len(n) == 3 else DISC10
        put(disc, 17, plain=back)
        if seen:                                          # every figure upright, the next one a step lower or higher, as the plate lies across the road
            for k, (c, x) in enumerate(zip(n, ((-3, 1) if across > 0 else (-4, 0)) if len(n) == 2 else (-4, -2, 2))):
                top = (24 if len(n) == 2 else 26) - (k if across > 0 else len(n) - 1 - k)
                out.extend((x + i, top - j, INK["W"]) for j, r in enumerate(DIGIT[c]) for i, ch in enumerate(r) if ch != ".")
    elif kind == "closed":
        put(CLOSED, 14, plain=back)
    else:
        put(RING, 10, plain=back)
        put(GIVE, 22, plain=back)
    return out


def barrier(img: Image.Image, X: int, Y: int, across: int) -> None:
    """Z 2: a red and white board across the whole road (44 px on the widest city roads) on two feet"""
    for x in (-18, 17):
        for h in range(7):
            img.putpixel((X + x, Y - h + (x // 2) * across), (*INK["p"], 255))
        for d in (-2, -1, 1, 2):
            img.putpixel((X + x + d, Y + (x // 2) * across), (*INK["p"], 255))
    for x in range(-20, 20):
        for h in range(6, 11):
            img.putpixel((X + x, Y - h + (x // 2) * across), (*INK["RW"[((x + 20) // 5) % 2]], 255))


def draw_closed(img: Image.Image, end: str) -> None:
    (X, Y), seen, across = MIDDLE[end], end in "SE", 1 if end in "NS" else -1
    F = face("closed", seen, across)
    post = [(x, h, INK["P" if x else "p"]) for x in (-1, 0) for h in range(0 if seen else 11, 15 if seen else 22)]
    if not seen:                                          # from behind the sign hangs before the board
        barrier(img, X, Y, across)
    for x, h, c in (post + F if seen else F + post):
        img.putpixel((X + x, Y - h), (*c, 255))
    if seen:
        barrier(img, X, Y, across)


def draw(img: Image.Image, kind: str, corner: str, facing: str) -> None:
    if kind == "closed":
        return draw_closed(img, facing)
    (X, Y), seen = CORNER[corner], facing in "SE"
    F = face(kind, seen, 1 if facing in "NS" else -1)
    if kind in ("roundabout", "min100") and corner in ("SW", "NE"):       # its disc is wider and would be cut at the tile's edge
        X, Y = (X + 2, Y + 1) if corner == "SW" else (X - 2, Y - 1)
    top, low = max(h for _, h, _ in F), min(h for x, h, _ in F if x in (-1, 0))
    post = [(x, h, INK["P" if x else "p"]) for x in (-1, 0) for h in range(0, low + 1 if seen else top - 1)]
    for x, h, c in (post + F if seen else F + post):
        img.putpixel((X + x, Y - h), (*c, 255))


SIGNS = {"oneway": [[[("oneway", *q)] for q in ONE_WAY]], "noentry": [[[("noentry", *q)] for q in NO_ENTRY]], "roundabout": [[[("roundabout", *q)] for q in ROUND]]}
SIGNS["oneway-noentry"] = [[a + b for a, b in zip(SIGNS["oneway"][0], SIGNS["noentry"][0])], SIGNS["oneway"][0], SIGNS["noentry"][0]]


SIGNS.update({k: [[[(k, *q)] for q in ONE_WAY]] for k in ("closed", "min30", "min50", "min80", "min100")})


def icon(kinds: list[str]) -> Image.Image:
    ic = Image.new("RGBA", (32, 32), (196, 198, 200, 255))
    if kinds == ["closed"]:
        t = Image.new("RGBA", (128, 128), (*BG, 0))
        draw_closed(t, "S")
        t = t.crop((20, 82, 52, 114))
        ic.alpha_composite(t, (0, 2))
        return ic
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

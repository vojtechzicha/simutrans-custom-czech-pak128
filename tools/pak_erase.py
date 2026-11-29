#!/usr/bin/env python3
"""Erase stray pixels from one building image of a compiled pak, in place.

Fixes an upstream pak without rebuilding it: the object keeps its name, so a
savegame that uses it still loads, and every other byte of the pak stays the
same. The chosen image is decoded, the pixels inside the given rectangle
(tile coordinates, ``x0 y0 x1 y1``, end exclusive) are made transparent, and
the image is re-encoded exactly as makeobj's ``image_writer_t::encode_image``
does (bounding box trimmed to what is left). Only image node version 3 (every
pak128 built since 2010 or so) is handled.

``--colour RRGGBB`` limits the erase to pixels that decode to that colour
(RGB555, as pak_extract.py prints them).

Before writing, every image in the pak is re-encoded from its own pixels and
must come out byte-identical, so the encoder is checked on the file it patches.

Usage:
    python tools/pak_erase.py <in.pak> <out.pak> <building name> <tile> \
        <back|front> <x0> <y0> <x1> <y1> [--season N] [--colour RRGGBB]
"""

import argparse
import struct
import sys
from pathlib import Path

from pak_extract import Node, parse_pak, pixel_to_rgba

TRANSPARENT_FLAG = 0x8000


def write_node(node: Node, out: bytearray) -> None:
    assert len(node.data) < 0xFFFF, "large nodes are not handled"
    out += node.type.encode("ascii") + struct.pack("<HH", len(node.children), len(node.data)) + node.data
    for c in node.children:
        write_node(c, out)


def serialize(buf: bytes, version: int, root: Node) -> bytes:
    out = bytearray(buf[:buf.index(b"\x1A") + 1])
    out += struct.pack("<I", version)
    write_node(root, out)
    return bytes(out)


def decode_v3(data: bytes):
    """IMG node v3 -> (x, y, zoomable, grid of raw u16 values or None)."""
    x, y, w = struct.unpack_from("<hhh", data, 0)
    assert data[6] == 3, "only image node version 3"
    h = struct.unpack_from("<h", data, 7)[0]
    zoomable = data[9]
    vals = struct.unpack_from("<%dH" % ((len(data) - 10) // 2), data, 10)
    grid = [[None] * w for _ in range(h)]
    p = 0
    for r in range(h):
        col = vals[p]
        p += 1
        while True:
            n = vals[p] & ~TRANSPARENT_FLAG
            p += 1
            for _ in range(n):
                grid[r][col] = vals[p]
                p += 1
                col += 1
            nxt = vals[p]
            p += 1
            if nxt == 0:
                break
            col += nxt
    assert p == len(vals), "trailing data in image"
    return x, y, zoomable, grid


def encode_v3(x: int, y: int, zoomable: int, grid) -> bytes:
    """Mirror of makeobj image_writer_t::encode_image + the v3 node header."""
    rows = [r for r, line in enumerate(grid) if any(v is not None for v in line)]
    if not rows:
        return struct.pack("<hhhBhB", 1, 1, 0, 3, 0, zoomable)  # makeobj: an empty image sits at 1,1
    cols = [c for line in grid for c, v in enumerate(line) if v is not None]
    xmin, xmax, ymin, ymax = min(cols), max(cols), rows[0], rows[-1]
    w = xmax - xmin + 1
    out = []
    for line in grid[ymin:ymax + 1]:
        line = line[xmin:xmax + 1]
        i = 0
        pairs = 0
        while i < w:
            clear = 0
            while i < w and line[i] is None:
                clear += 1
                i += 1
            out.append(clear)
            counter = len(out)
            out.append(0)
            count = 0
            flag = 0
            while i < w and line[i] is not None:
                v = line[i]
                if v >= 0x8020 and not flag:
                    if count:
                        out[counter] = count
                        out.append(TRANSPARENT_FLAG)
                        counter = len(out)
                        out.append(0)
                        count = 0
                    flag = TRANSPARENT_FLAG
                elif v < 0x8020 and flag:
                    if count:
                        out[counter] = count + flag
                        out.append(TRANSPARENT_FLAG)
                        counter = len(out)
                        out.append(0)
                        count = 0
                    flag = 0
                out.append(v)
                count += 1
                i += 1
            if pairs > 0 and count == 0:
                del out[-2:]
            else:
                out[counter] = count + flag
                pairs += 1
        out.append(0)
    head = struct.pack("<hhhBhB", x + xmin, y + ymin, w, 3, ymax - ymin + 1, zoomable)
    return head + struct.pack("<%dH" % len(out), *out)


def walk(node: Node):
    yield node
    for c in node.children:
        yield from walk(c)


def text(node: Node) -> str:
    return node.data.split(b"\0")[0].decode("latin-1")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pak", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("name")
    ap.add_argument("tile", type=int)
    ap.add_argument("part", choices=("back", "front"))
    ap.add_argument("rect", type=int, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    ap.add_argument("--season", type=int, default=0)
    ap.add_argument("--colour")
    a = ap.parse_args()

    buf = a.pak.read_bytes()
    version, root = parse_pak(buf)
    assert serialize(buf, version, root) == buf, "pak does not round-trip"
    for n in walk(root):
        if n.type == "IMG\0" and len(n.data) >= 10 and n.data[6] == 3:
            assert encode_v3(*decode_v3(n.data)) == n.data, "encoder disagrees with makeobj"

    buil = next((n for n in walk(root) if n.type == "BUIL" and text(n.children[0]) == a.name), None)
    if buil is None:
        print(f"no building {a.name} in {a.pak}", file=sys.stderr)
        return 1
    tile = next(t for t in buil.children if t.type == "TILE" and struct.unpack_from("<H", t.data, 4)[0] == a.tile)
    arr = tile.children[2 * a.season + (a.part == "front")]
    img = arr.children[0].children[0]
    x, y, zoomable, grid = decode_v3(img.data)
    x0, y0, x1, y1 = a.rect
    want = None
    if a.colour:
        c = int(a.colour, 16)
        want = ((c >> 16) & 0xFF, (c >> 8) & 0xFF, c & 0xFF, 255)
    erased = 0
    for r, line in enumerate(grid):
        for c, v in enumerate(line):
            if v is None or not (x0 <= x + c < x1 and y0 <= y + r < y1):
                continue
            if want is None or pixel_to_rgba(v) == want:
                line[c] = None
                erased += 1
    img.data = encode_v3(x, y, zoomable, grid)
    a.out.write_bytes(serialize(buf, version, root))
    nx, ny, nw = struct.unpack_from("<hhh", img.data, 0)
    nh = struct.unpack_from("<h", img.data, 7)[0]
    print(f"erased {erased} px; image now at {nx},{ny} {nw}x{nh}; wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

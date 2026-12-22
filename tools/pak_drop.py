#!/usr/bin/env python3
"""Take objects out of a compiled pak and leave every other object byte for byte as it was.

Usage: python tools/pak_drop.py <in.pak> <out.pak> NAME [NAME ...]

A pak is a text header, 0x1A, a version and one ROOT node whose children are the objects. The named children are cut out and the
root's count is lowered; nothing is decoded or written anew. The result is read back and compared with the original. Every name must
be there exactly once, or nothing is written.
"""
from __future__ import annotations

import struct
import sys


def node_end(buf: bytes, pos: int) -> tuple[int, int, int]:
    """(data start, data end, end of the whole node) of the node at pos"""
    nchildren, size = struct.unpack_from("<HH", buf, pos + 4)
    data = pos + 8
    if size == 0xFFFF:
        size, = struct.unpack_from("<I", buf, data)
        data += 4
    end = data + size
    for _ in range(nchildren):
        end = node_end(buf, end)[2]
    return data, data + size, end


def objects(buf: bytes) -> tuple[int, list[tuple[str, bytes]], int]:
    """the root's position, its children as (type:name, bytes) and the end of the root"""
    root = buf.index(b"\x1a") + 5
    assert buf[root:root + 4] == b"ROOT", "no ROOT node"
    n, = struct.unpack_from("<H", buf, root + 4)
    pos, out = node_end(buf, root)[1], []
    for _ in range(n):
        data, dend, end = node_end(buf, pos)
        nd, _, _ = node_end(buf, dend)                       # the first child of an object is its name
        out.append((buf[dend:dend + 4].decode("latin-1") + ":" + buf[nd:buf.index(b"\0", nd)].decode("latin-1"), buf[pos:end]))
        pos = end
    return root, out, pos


def main() -> int:
    src, dst, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    buf = open(src, "rb").read()
    root, objs, end = objects(buf)
    have = [n.split(":", 1)[1] for n, _ in objs]
    for n in names:
        if have.count(n) != 1:
            print(f"{n}: {have.count(n)} times in {src}, nothing written", file=sys.stderr)
            return 1
    keep = [(n, b) for n, b in objs if n.split(":", 1)[1] not in names]
    start = node_end(buf, root)[1]
    new = buf[:root + 4] + struct.pack("<H", len(keep)) + buf[root + 6:start] + b"".join(b for _, b in keep) + buf[end:]
    assert objects(new)[1] == keep and len(new) == len(buf) - sum(len(b) for n, b in objs if n.split(":", 1)[1] in names)
    open(dst, "wb").write(new)
    print(f"{dst}: {len(objs)} objects -> {len(keep)}, the others unchanged; kept: {', '.join(n.split(':', 1)[1] for n, _ in keep)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

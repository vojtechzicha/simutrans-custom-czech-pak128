#!/usr/bin/env python3
"""Draw the footbridges of a bridge.yaml (models in tools/stoprender/footbridge.py).

Usage: python tools/gen_bridges.py bridge-road/lavky [--only SPRITE] [--out DIR]

The sheet is described at BRIDGE_IMAGES in build.py. A span's tile is drawn by the game at its own height, 32 px above the ground, so its picture, modelled from the ground up, is moved down by that;
an end on a slope is drawn at the height of its upper edge and moved down the same way.
"""
from __future__ import annotations

import argparse
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml
from PIL import Image

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent / "stoprender"), str(Path(__file__).resolve().parent / "buildingrender")]
import core  # noqa: E402
import footbridge as F  # noqa: E402
import gen_stops  # noqa: E402

T, KEY = 128, (231, 255, 255)
COLS = 18                                                           # the columns of BRIDGE_IMAGES
# the bridge goes on towards: the tile's orientation (0 north-south) and whether its a axis is turned round
TOWARDS = {"n": (0, True), "s": (0, False), "e": (1, False), "w": (1, True)}


def cell(job):
    style, col, snow = job
    core.STRETCH[0], core.STRETCH[1] = 0.0, 1.0
    if col < 2:
        solids, orient, drop = F.MODELS[style]("span", F.Dir(False)), col, int(F.DECK)
    elif col >= 10:
        orient, flip = TOWARDS["nsew"[(col - 2) % 4]]
        h = F.DECK / 2 if col < 14 else F.DECK
        solids, drop = F.MODELS[style]("slope", F.Dir(flip), h), int(h)
    else:
        orient, flip = TOWARDS["nsew"[(col - 2) % 4]]
        solids, drop = F.MODELS[style]("ramp", F.Dir(flip), F.DECK / 2 if col < 6 else F.DECK), 0
    img = core.to_image(core.render(solids, core.Tile(orient), "back", snow=snow, seed=11 + col))
    out = Image.new("RGBA", (T, T), (*KEY, 0))
    out.paste(img, (0, drop))
    return out


def sheet(style, ex):
    jobs = [(style, c, s) for s in (False, True) for c in range(COLS)]
    cells = list(ex.map(cell, jobs))
    im = Image.new("RGBA", (T * COLS, T * 3), (*KEY, 0))
    for (_, c, s), i in zip(jobs, cells):
        im.paste(i, (c * T, T if s else 0))
    im.paste(cells[1], (0, 2 * T))
    im.paste(gen_stops.icon((cells[1],), ground=False), (T, 2 * T))
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bridge_dir", type=Path)
    ap.add_argument("--only", action="append")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    out = a.out or a.bridge_dir / "sprites"
    out.mkdir(parents=True, exist_ok=True)
    spec = yaml.safe_load((a.bridge_dir / "bridge.yaml").read_text(encoding="utf-8"))
    with ProcessPoolExecutor(10) as ex:
        for obj in spec["objects"]:
            if not a.only or obj["sprite"] in a.only:
                sheet(obj["generate"]["model"], ex).save(out / f"{obj['sprite']}.png", optimize=True)
                print("wrote", out / f"{obj['sprite']}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Render the sprite sheets of the modelled city buildings (tools/buildingrender/).

Reads a ``building.yaml`` and writes ``sprites/<sprite>.png`` for every object
with ``generate: {model: NAME}`` (MODELS of tools/buildingrender/village.py) or
``generate: {native: NAME}`` (a native house with the hall's turret and flag,
SHEETS of tools/buildingrender/native.py; summer images only).
Every object is 1x1 with four layouts and two seasons, one image per row:

    row  season * 4 + layout        (season 0 summer, 1 snow)

Layout 0 has the front facing south, 1 east, 2 north, 3 west; layout L + 1 is
layout L turned a quarter anticlockwise, as gebaeude_t::rotate90 expects.

--preview DIR writes, per object, its eight images on grass, at 1x and 3x;
--reference PNG puts reference tiles (128 px, one per column, e.g. a native
house extracted from pak128.cs) at both ends of each row.

Usage:
    python tools/gen_buildings.py building-city/obecni-urad [--only SPRITE] [--preview DIR] [--stretch S]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "stoprender"))
sys.path.insert(0, str(HERE / "buildingrender"))
import core  # noqa: E402
import village  # noqa: E402
import native  # noqa: E402

MODELS = {**village.MODELS}
TILE = core.TILE
KEY = core.KEY
LAYOUTS, SEASONS = 4, 2


def render(model, layout, snow, params=None):
    rot = village.Rot(layout)
    solids = model(rot, snow, **(params or {}))
    res = core.render(solids, core.Tile(1), "back", snow=snow, seed=11 + layout)
    img = core.to_image(res)
    if np.array(img)[0, :, 3].any():
        raise SystemExit(f"layout {layout}: the building reaches the top of its cell")
    return img


def build_sheet(model, params=None):
    sheet = Image.new("RGBA", (TILE, TILE * LAYOUTS * SEASONS), (*KEY, 0))
    for season in range(SEASONS):
        for layout in range(LAYOUTS):
            img = render(model, layout, season == 1, params)
            sheet.paste(img, (0, (season * LAYOUTS + layout) * TILE))
    return sheet


# ----------------------------------------------------------------- preview
GRASS = np.array((78, 136, 56), float)
SNOWG = np.array((222, 224, 232), float)


def ground_tile(snow, seed=0):
    """A pak128 ground diamond (top vertex at y 64, bottom at 127)."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:TILE, 0:TILE]
    inside = np.abs(x + 0.5 - 64) / 64 + np.abs(y + 0.5 - 96) / 32 <= 1
    base = SNOWG if snow else GRASS
    col = base[None, None, :] + rng.normal(0, 6 if not snow else 3, (TILE, TILE, 1))
    out = np.zeros((TILE, TILE, 4), np.uint8)
    out[..., :3] = np.clip(col, 0, 255)
    out[..., 3] = inside * 255
    return Image.fromarray(out, "RGBA")


def keyed(img):
    a = np.array(img.convert("RGBA"))
    key = (a[..., 0] == KEY[0]) & (a[..., 1] == KEY[1]) & (a[..., 2] == KEY[2])
    a[..., 3] = np.where(key, 0, a[..., 3])
    return Image.fromarray(a, "RGBA")


def preview(sheet, ref, out_dir, name):
    """One row per season: a reference house, the four layouts, another reference house."""
    ref_tiles = []
    if ref is not None:
        r = keyed(ref)
        ref_tiles = [r.crop((k * TILE, 0, (k + 1) * TILE, TILE)) for k in range(r.width // TILE)]
    cols = LAYOUTS + (2 if ref_tiles else 0)
    canvas = Image.new("RGBA", (cols * TILE, SEASONS * TILE), (120, 150, 100, 255))
    for season in range(SEASONS):
        row = [keyed(sheet.crop((0, (season * LAYOUTS + l) * TILE, TILE, (season * LAYOUTS + l + 1) * TILE)))
               for l in range(LAYOUTS)]
        if ref_tiles:
            row = [ref_tiles[0]] + row + [ref_tiles[1 % len(ref_tiles)]]
        for k, img in enumerate(row):
            canvas.alpha_composite(ground_tile(season == 1, seed=k), (k * TILE, season * TILE))
            canvas.alpha_composite(img, (k * TILE, season * TILE))
    out_dir.mkdir(parents=True, exist_ok=True)
    canvas.save(out_dir / f"{name}-1x.png")
    canvas.resize((canvas.width * 3, canvas.height * 3), Image.NEAREST).save(out_dir / f"{name}-3x.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("set_dir", type=Path)
    ap.add_argument("--only")
    ap.add_argument("--preview", type=Path)
    ap.add_argument("--stretch", type=float, help="height factor instead of the yaml's")
    ap.add_argument("--out", type=Path, help="write the sheets here instead of sprites/")
    ap.add_argument("--reference", type=Path, help="PNG of 128 px reference tiles for the preview")
    args = ap.parse_args()
    spec = yaml.safe_load((args.set_dir / "building.yaml").read_text(encoding="utf-8"))
    core.STRETCH[:] = [0.0, args.stretch or spec.get("stretch", 1.0)]
    ref = Image.open(args.reference) if args.reference else None
    out_dir = args.out or args.set_dir / "sprites"
    out_dir.mkdir(parents=True, exist_ok=True)
    for obj in spec["objects"]:
        gen = obj.get("generate")
        if not gen or (args.only and obj["sprite"] != args.only):
            continue
        if "native" in gen:
            sheet = native.SHEETS[gen["native"]].sheet()
        else:
            sheet = build_sheet(MODELS[gen["model"]], gen.get("params"))
        sheet.save(out_dir / f"{obj['sprite']}.png")
        print(f"  {obj['sprite']}.png")
        if args.preview:
            preview(sheet, ref, args.preview, obj["sprite"])


if __name__ == "__main__":
    main()

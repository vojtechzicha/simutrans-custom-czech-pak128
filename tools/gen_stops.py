#!/usr/bin/env python3
"""Render the sprite sheets of the modelled stops (tools/stoprender/).

Reads a ``station.yaml`` and writes ``sprites/<sprite>.png`` for every object
with ``generate: {model: NAME}``; NAME is a model of tools/stoprender (MODELS
of metro.py, ...). Every object is a 16-layout through stop on the standard
station sheet (see gen_platforms.py): rows 0-1 back images and rows 2-3 front
images of season 0, rows 4-7 the same with snow, row 8 the build cursor and
the 32x32 icon. Back and front images may be semi-transparent (glass).

--preview DIR writes, per object, a small station of two parallel tracks x 3
tiles in both orientations, with a vehicle (``preview_vehicle`` in the yaml:
sheet, row, y offset) standing between the back and front images, the way the
game draws it.

Usage:
    python tools/gen_stops.py station-rail/praha-metro [--only SPRITE] [--preview DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "stoprender"))
import gen_platforms as gp  # noqa: E402
import core  # noqa: E402
import metro  # noqa: E402

MODELS = {**metro.MODELS}
TILE = core.TILE
KEY = core.KEY


def layer_images(model, layout, snow):
    t = core.Tile(layout)
    solids = model(t)
    back = core.render(solids, t, "back", snow=snow, seed=11 + layout)
    front = core.render(solids, t, "front", snow=snow, seed=31 + layout)
    return (core.to_image(back) if back else None), (core.to_image(front) if front else None)


def check_headroom(img, name, layout):
    if img is None:
        return
    a = np.array(img)[..., 3]
    if a[0].any():
        raise SystemExit(f"{name}: layout {layout} reaches the top of its cell")


def build_sheet(model, name):
    sheet = Image.new("RGBA", (TILE * 8, TILE * 9), (*KEY, 0))
    cache = {}
    for season in (0, 1):
        for layout in range(16):
            back, front = layer_images(model, layout, season == 1)
            check_headroom(back, name, layout)
            check_headroom(front, name, layout)
            cache[(season, layout)] = (back, front)
            for kind, img in (("back", back), ("front", front)):
                if img is None:
                    continue
                r, c = gp.sheet_cell(kind, season, layout)
                sheet.paste(img, (c * TILE, r * TILE))
    back, front = cache[(0, 0)]
    cur = Image.new("RGBA", (TILE, TILE), (*KEY, 0))
    for img in (back, front):
        if img is not None:
            cur.alpha_composite(img)
    sheet.paste(cur, (0, 8 * TILE))
    sheet.paste(icon(cache[(0, 8)]), (TILE, 8 * TILE))
    return sheet, cache


def icon(layers):
    t, m = gp.track_image(0)
    base = Image.fromarray(np.dstack([np.clip(t, 0, 255), m * 255]).astype(np.uint8), "RGBA")
    for img in layers:
        if img is not None:
            base.alpha_composite(img)
    bb = base.getbbox() or (0, 0, TILE, TILE)
    crop = base.crop(bb)
    crop.thumbnail((30, 26), Image.LANCZOS)
    arr = np.array(crop)
    arr[..., 3] = np.where(arr[..., 3] > 100, 255, 0)
    crop = Image.fromarray(arr, "RGBA")
    ic = gp.draw_icon(Image.new("RGBA", (92, 55), (0, 0, 0, 0))).convert("RGBA")
    # draw_icon put an empty close-up in; paste ours over the button body
    ic.paste(crop, (1 + (30 - crop.width) // 2, 31 - crop.height), crop)
    out = Image.new("RGBA", (TILE, TILE), (*KEY, 0))
    out.paste(ic.convert("RGB"), (0, 0))
    return out


# ----------------------------------------------------------------- preview
def ground_tile(track_orient):
    g = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    arr = np.zeros((TILE, TILE, 4), np.uint8)
    jj, ii = np.mgrid[0:TILE, 0:TILE]
    X = (ii + 0.5 - 64.0) / 64.0
    Y = (jj + 0.5 - 64.5) / 32.0
    u, v = (Y + X) / 2, (Y - X) / 2
    inside = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    n = np.random.default_rng(1).random((TILE, TILE))
    arr[inside] = np.stack([96 + n[inside] * 14, 132 + n[inside] * 14, 72 + n[inside] * 8,
                            np.full(inside.sum(), 255)], -1).astype(np.uint8)
    g = Image.fromarray(arr, "RGBA")
    if track_orient is not None:
        t, m = gp.track_image(track_orient)
        g.alpha_composite(Image.fromarray(np.dstack([np.clip(t, 0, 255), m * 255]).astype(np.uint8), "RGBA"))
    return g


def vehicle_cell(spec, direction):
    if not spec:
        return None
    sheet = Image.open(spec["sheet"]).convert("RGBA")
    cols = {"w": 0, "nw": 1, "n": 2, "ne": 3, "e": 4, "se": 5, "s": 6, "sw": 7}
    r = spec.get("row", 0)
    cell = sheet.crop((cols[direction] * TILE, r * TILE, (cols[direction] + 1) * TILE, (r + 1) * TILE))
    arr = np.array(cell)
    arr[..., 3] = np.where(np.all(arr[..., :3] == KEY, -1), 0, 255)
    out = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    out.paste(Image.fromarray(arr, "RGBA"), (0, spec.get("yoff", 4)))
    return out


def preview(model, cache, vspec, snow=False):
    """Two tracks x three tiles, side platforms or island as the model wants,
    in both orientations, a vehicle on the first track's middle tile."""
    island = getattr(model, "island", False)
    W, H = TILE * 8, TILE * 4
    canvas = Image.new("RGBA", (W, H), (60, 60, 60, 255))
    for orient, ox in ((0, 0), (1, W // 2)):
        tiles = []
        for t in range(2):          # track index (across)
            for s in range(3):      # position along
                if orient == 0:
                    x, y = t, s
                else:
                    x, y = s, t
                layout = orient
                # side platforms: first track far, second near; island: first near, second far
                near = (t == 1) != island
                layout |= 8 if near else 0
                if s == 0:
                    layout |= 4
                if s == 2:
                    layout |= 2
                tiles.append((x, y, layout, t, s))
        tiles.sort(key=lambda q: (q[0] + q[1], q[1]))
        vdir = "s" if orient == 0 else "e"
        veh = vehicle_cell(vspec, vdir)
        for x, y, layout, t, s in tiles:
            sx = ox + 64 + (x - y) * 64 + (128 if orient == 0 else 0)
            sy = 96 + (x + y) * 32
            g = ground_tile(orient)
            back, front = cache[(1 if snow else 0, layout)]
            cell = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
            cell.alpha_composite(g)
            if back is not None:
                cell.alpha_composite(back)
            if veh is not None and s == 1:
                cell.alpha_composite(veh)
            if front is not None:
                cell.alpha_composite(front)
            canvas.alpha_composite(cell, (sx, sy))
    return canvas


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("station_dir", type=Path)
    ap.add_argument("--only", action="append")
    ap.add_argument("--preview", type=Path)
    a = ap.parse_args()
    spec = yaml.safe_load((a.station_dir / "station.yaml").read_text(encoding="utf-8"))
    out = a.station_dir / "sprites"
    out.mkdir(exist_ok=True)
    vspec = spec.get("preview_vehicle")
    if vspec:
        vspec = dict(vspec, sheet=str((a.station_dir / vspec["sheet"]).resolve()))
    for obj in spec["objects"]:
        gen = obj.get("generate") or {}
        name = obj["sprite"]
        if "model" not in gen or (a.only and name not in a.only):
            continue
        model = MODELS[gen["model"]]
        sheet, cache = build_sheet(model, name)
        sheet.save(out / f"{name}.png", optimize=True)
        print(f"wrote {out / (name + '.png')}")
        if a.preview:
            a.preview.mkdir(parents=True, exist_ok=True)
            for snow in (False, True):
                pv = preview(model, cache, vspec, snow)
                pv.save(a.preview / f"{name}{'-snow' if snow else ''}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

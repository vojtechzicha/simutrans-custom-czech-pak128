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

Objects with ``generate: {building: NAME}`` are station buildings
(tools/buildingrender/stations.py), 1x1 extensions with four layouts.

Usage:
    python tools/gen_stops.py station-rail/praha-metro [--only SPRITE] [--preview DIR] [--jobs N]
    STOPRENDER_DRAFT=1 python tools/gen_stops.py ... --out DIR --preview DIR     (quick look)
"""
from __future__ import annotations

import argparse
import os
import sys
from concurrent.futures import ProcessPoolExecutor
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
import metro_ug  # noqa: E402
import signs  # noqa: E402
import bus  # noqa: E402
import tram  # noqa: E402
import rail  # noqa: E402
import rail2  # noqa: E402
import jmk2  # noqa: E402
import brno  # noqa: E402
import brno_city  # noqa: E402
import brno_own  # noqa: E402
import olk  # noqa: E402
import pak  # noqa: E402
import pak_road  # noqa: E402
import iredo_road  # noqa: E402
import regular  # noqa: E402
import low  # noqa: E402
import hkk  # noqa: E402
import zlk_st  # noqa: E402
import plk_road  # noqa: E402
import plk_bus  # noqa: E402
import plk_rail  # noqa: E402
import plk_tram  # noqa: E402
import zlk_road  # noqa: E402
import vys_road  # noqa: E402
import vys  # noqa: E402
import vys_bus  # noqa: E402
import vys_bus2  # noqa: E402
import kvk  # noqa: E402
import msk_tram  # noqa: E402
import msk  # noqa: E402
import msk_road  # noqa: E402
import jhc_road  # noqa: E402
import kvk_road  # noqa: E402
import kvk_bus  # noqa: E402
import ulk_road  # noqa: E402
import lbk_road  # noqa: E402
import lbk_tram  # noqa: E402
import ulk_tram  # noqa: E402
import ulk_bus  # noqa: E402
import ulk_rail  # noqa: E402
import jhc_rail  # noqa: E402
import jhc_bus  # noqa: E402
import lbk_rail  # noqa: E402
import lbk_bus  # noqa: E402
import stc  # noqa: E402
sys.path.insert(0, str(HERE / "buildingrender"))
import village  # noqa: E402
import stations  # noqa: E402
import stations_olk  # noqa: E402
import stations_pak  # noqa: E402
import stations_regular  # noqa: E402
import stations_hkk  # noqa: E402
import stations_zlk  # noqa: E402
import stations_msk  # noqa: E402
import stations_plk  # noqa: E402
import stations_plk2  # noqa: E402
import stations_kvk  # noqa: E402
import stations_kvk2  # noqa: E402
import stations_ulk  # noqa: E402
import stations_ulk2  # noqa: E402
import stations_ulk3  # noqa: E402
import stations_jhc  # noqa: E402
import stations_jhc2  # noqa: E402
import stations_jhc3  # noqa: E402
import stations_jhc4  # noqa: E402
import stations_lbk  # noqa: E402
import stations_lbk2  # noqa: E402
import stations_stc  # noqa: E402
import stations_stc2  # noqa: E402
import stations_jmk2  # noqa: E402
import stations_praha  # noqa: E402
import stations_praha2  # noqa: E402
import stations_vys  # noqa: E402
import stations_vys2  # noqa: E402
import stations_vys3  # noqa: E402


def merged(*modules):
    """the models of all modules under one roof; a name two modules use would silently replace one of them (Třebíč's town stop was drawn as its railway platform for a day)"""
    out, home = {}, {}
    for mod in modules:
        for name, model in mod.MODELS.items():
            assert name not in home, f"model {name} is in {home[name]} and in {mod.__name__}"
            out[name], home[name] = model, mod.__name__
    return out


MODELS = merged(metro, metro_ug, bus, tram, rail, rail2, jmk2, brno, brno_city, brno_own, olk, pak, pak_road, iredo_road, regular, low, hkk, zlk_st, stc, plk_road, plk_bus, zlk_road, vys_road, vys, vys_bus, vys_bus2, kvk, msk_tram, msk, msk_road, jhc_road, kvk_bus, kvk_road, ulk_road, lbk_road, lbk_tram, ulk_tram, ulk_bus, ulk_rail, jhc_rail, jhc_bus, lbk_rail, lbk_bus, plk_rail, plk_tram)
BUILDINGS = merged(stations, stations_olk, stations_pak, stations_regular, stations_hkk, stations_zlk, stations_stc, stations_stc2, stations_jmk2, stations_praha, stations_praha2, stations_msk, stations_plk, stations_plk2, stations_kvk2, stations_kvk, stations_ulk, stations_ulk3, stations_ulk2, stations_jhc, stations_jhc2, stations_jhc4, stations_jhc3, stations_lbk2, stations_lbk, stations_vys2, stations_vys3, stations_vys)
TILE = core.TILE
KEY = core.KEY


DRAFT = bool(os.environ.get("STOPRENDER_DRAFT"))   # summer only, coarser: for previews, never for sprites/
SEASONS = (0,) if DRAFT else (0, 1)


def layer(solids, t, part, snow, seed, glaze, marks):
    """one picture of a stop, its signs set on it pixel by pixel behind what stands nearer to the viewer"""
    marks = [m for m in marks if m.part == part]
    if not marks:
        res = core.render(solids, t, part, snow=snow, seed=seed, glaze=glaze)
        return core.to_image(res) if res else None
    H, C = signs.field(marks)
    res = core.render(solids, t, part, snow=snow, seed=seed, glaze=glaze, probe=H)
    if res is None:
        img, over, share = Image.new("RGBA", (TILE, TILE), (*KEY, 0)), np.zeros((TILE, TILE, 3)), np.ones((TILE, TILE))
    else:
        img, over, share = core.to_image(res[0]), res[1], res[2]
    a = np.array(img)
    on = (H >= 0) & (share > 0.04)
    rgb = np.where(share[..., None] > 0.97, C, over + share[..., None] * C)
    a[on] = np.dstack([np.clip(np.rint(rgb), 0, 255), np.full((TILE, TILE), 255)]).astype(np.uint8)[on]
    return Image.fromarray(a, "RGBA")


def layer_images(model, layout, snow, params=None):
    t = core.Tile(layout)
    solids = model(t, **(params or {}))
    glaze = getattr(model, "rooflights", None)
    marks = [s for s in solids if isinstance(s, signs.Mark)]
    solids = [s for s in solids if not isinstance(s, signs.Mark)]
    back = layer(solids, t, "back", snow, 11 + layout, glaze, marks)
    front = layer(solids, t, "front", snow, 31 + layout, glaze, marks)
    if getattr(model, "band", None):
        # the track crossing of the narrow platforms, under the platform or (band_over) on a flat path
        ground = np.array(gp.render_layer(layout, None, model.band, False, "ground", snow)[0])
        ground = Image.fromarray(np.dstack([ground, np.where(np.all(ground == KEY, -1), 0, 255)]).astype(np.uint8), "RGBA")
        back = back or Image.new("RGBA", (TILE, TILE), (*KEY, 0))
        under, over = (back, ground) if getattr(model, "band_over", False) else (ground, back)
        back = Image.alpha_composite(under, over)
        a = np.array(back)
        a[a[..., 3] == 0] = (*KEY, 0)
        back = Image.fromarray(a, "RGBA")
    return back, front


def check_headroom(img, name, layout):
    if img is None:
        return
    a = np.array(img)[..., 3]
    if a[0].any():
        raise SystemExit(f"{name}: layout {layout} reaches the top of its cell")


def build_sheet(model, name, layouts=16, side=None, params=None):
    """The station sheet. With layouts=8 the object has no side bit of its own
    (the engine drops bit 8): side 'L' draws every layout with the platform on
    the far side, 'P' on the near side, as the pak128.cs road stops _L / _P.
    The cache is keyed by the full 4-bit layout either way."""
    sheet = Image.new("RGBA", (TILE * 8, TILE * 9), (*KEY, 0))
    cache = {}
    for season in SEASONS[:1] if getattr(model, "underground", False) else SEASONS:
        for layout in range(layouts):
            full = layout
            if layouts == 8:
                full = (layout & 7) | (8 if side == "P" else 0)
            back, front = layer_images(model, full, season == 1, params)
            check_headroom(back, name, layout)
            check_headroom(front, name, layout)
            cache[(season, full)] = (back, front)
            for kind, img in (("back", back), ("front", front)):
                if img is None:
                    continue
                r, c = gp.sheet_cell(kind, season, layout)
                sheet.paste(img, (c * TILE, r * TILE))
    first = next((k[1] for k in cache if k[1] & 7 == 6), min(k[1] for k in cache)) if layouts == 8 else min(k[1] for k in cache)     # a stop of one tile: it has its sign
    back, front = cache[(0, first)]
    cur = Image.new("RGBA", (TILE, TILE), (*KEY, 0))
    for img in (back, front):
        if img is not None:
            cur.alpha_composite(img)
    sheet.paste(cur, (0, 8 * TILE))
    icon_layout = 8 if layouts != 8 and (0, 8) in cache else first
    sheet.paste(icon(cache[(0, icon_layout)], getattr(model, "road", False)), (TILE, 8 * TILE))
    return sheet, cache


def icon(layers, road=False, ground=True):
    if not ground:
        base = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    elif road:
        base = road_tile(0)
    else:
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


# ----------------------------------------------------------------- station buildings
def building_sheet(model, name):
    """A station building: a 1x1 extension with four layouts on the station
    sheet's back images (columns 0-3). The engine turns an extension towards the
    stop beside it: layout 0 has the stop to its north, 1 west, 2 south, 3 east
    (simtool.cc tool_station_building_aux), so the street front looks south, east,
    north and west, as buildingrender's Rot turns it."""
    sheet = Image.new("RGBA", (TILE * 8, TILE * 9), (*KEY, 0))
    views = {}
    for season in SEASONS:
        for layout in range(4):
            solids = model(village.Rot(layout), season == 1)
            img = core.to_image(core.render(solids, core.Tile(1), "back", snow=season == 1, seed=11 + layout))
            check_headroom(img, name, layout)
            views[(season, layout)] = img
            r, c = gp.sheet_cell("back", season, layout)
            sheet.paste(img, (c * TILE, r * TILE))
    sheet.paste(views[(0, 0)], (0, 8 * TILE))
    sheet.paste(icon((views[(0, 0)],), ground=False), (TILE, 8 * TILE))
    return sheet, views


def building_preview(views):
    canvas = Image.new("RGBA", (TILE * 4, TILE * 2), (60, 60, 60, 255))
    for (season, layout), img in views.items():
        cell = ground_tile(None)
        cell.alpha_composite(img)
        canvas.alpha_composite(cell, (layout * TILE, season * TILE))
    return canvas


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


def road_tile(orient):
    """A plain asphalt road tile (pak128.cs city road: asphalt +-0.335 tile
    across the centre line, lane centres +-0.135), for previews and icons."""
    arr = np.zeros((TILE, TILE, 4), np.uint8)
    jj, ii = np.mgrid[0:TILE, 0:TILE]
    X = (ii + 0.5 - 64.0) / 64.0
    Y = (jj + 0.5 - 64.5) / 32.0
    u, v = (Y + X) / 2, (Y - X) / 2
    c = u if orient == 0 else v
    a = v if orient == 0 else u
    inside = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    n = np.random.default_rng(2).random((TILE, TILE))
    asph = inside & (np.abs(c - 0.5) < 0.335)
    side = inside & ~asph
    arr[side] = np.stack([150 + n[side] * 10, 148 + n[side] * 10, 140 + n[side] * 10, np.full(side.sum(), 255)], -1).astype(np.uint8)
    arr[asph] = np.stack([92 + n[asph] * 8, 92 + n[asph] * 8, 96 + n[asph] * 8, np.full(asph.sum(), 255)], -1).astype(np.uint8)
    dash = inside & (np.abs(c - 0.5) < 0.006) & (np.mod(a, 0.25) < 0.12)
    arr[dash] = (220, 220, 214, 255)
    return Image.fromarray(arr, "RGBA")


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


def preview(model, cache, vspec, snow=False, island=None):
    """Two tracks x three tiles, side platforms or island as the model wants,
    in both orientations, a vehicle on the first track's middle tile."""
    island = getattr(model, "island", False) if island is None else island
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


def preview_road(model, cache, vspec, side, snow=False):
    """A straight road of three stop tiles in each orientation with a bus in
    the stand lane in the middle tile (right-hand traffic: the far kerb is
    served southbound / westbound, the near one northbound / eastbound)."""
    W, H = TILE * 6, TILE * 3
    canvas = Image.new("RGBA", (W, H), (60, 60, 60, 255))
    near = side == "P"
    for orient, ox in ((0, 0), (1, W // 2)):
        tiles = []
        for s in range(3):
            x, y = (0, s) if orient == 0 else (s, 0)
            layout = orient | (8 if near else 0)
            if s == 0:
                layout |= 4
            if s == 2:
                layout |= 2
            tiles.append((x, y, layout, s))
        tiles.sort(key=lambda q: (q[0] + q[1], q[1]))
        vdir = {(0, False): "s", (1, False): "w", (0, True): "n", (1, True): "e"}[(orient, near)]
        veh = vehicle_cell(vspec, vdir)
        for x, y, layout, s in tiles:
            sx = ox + 64 + (x - y) * 64 + (128 if orient == 0 else 0)
            sy = 32 + (x + y) * 32
            back, front = cache[(1 if snow else 0, layout)]
            cell = road_tile(orient)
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
    ap.add_argument("--stretch", type=float, help="height exaggeration (default: the yaml's `stretch`, else 1)")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) // 2), help="objects rendered at once")
    ap.add_argument("--out", type=Path, help="write the sheets here instead of sprites/")
    a = ap.parse_args()
    spec = yaml.safe_load((a.station_dir / "station.yaml").read_text(encoding="utf-8"))
    core.STRETCH[1] = a.stretch if a.stretch else float(spec.get("stretch", 1.0))
    if DRAFT and not a.out:
        raise SystemExit("STOPRENDER_DRAFT renders are for looking: give --out")
    out = a.out or a.station_dir / "sprites"
    out.mkdir(parents=True, exist_ok=True)
    vspec = spec.get("preview_vehicle")
    if vspec:
        vspec = dict(vspec, sheet=str((a.station_dir / vspec["sheet"]).resolve()))
    jobs = [(obj, spec, vspec, out, a.preview, a.stretch) for obj in spec["objects"]
            if ({"model", "building"} & set(obj.get("generate") or {})) and (not a.only or obj["sprite"] in a.only)]
    # one process per object: a sheet is 32-64 ray-marched images
    with ProcessPoolExecutor(max(1, min(a.jobs, len(jobs) or 1))) as ex:
        for done in ex.map(make, jobs):
            print(f"wrote {done}", flush=True)
    return 0


def make(job):
    """render one object: its sheet, and its previews if asked"""
    obj, spec, vspec, out, prev, stretch = job
    gen = obj["generate"]
    name = obj["sprite"]
    core.STRETCH[1] = stretch or float(gen.get("stretch", spec.get("stretch", 1.0)))
    if "building" in gen:
        sheet, views = building_sheet(BUILDINGS[gen["building"]], name)
        sheet.save(out / f"{name}.png", optimize=True)
        if prev:
            prev.mkdir(parents=True, exist_ok=True)
            building_preview(views).save(prev / f"{name}.png")
        return out / f"{name}.png"
    model = MODELS[gen["model"]]
    if gen.get("side") == "BS":                            # any stand on both kerbs of the road
        model, gen = pak_road.both(model), {**gen, "side": "L"}
    params = {k: v for k, v in gen.items() if k not in ("model", "side", "stretch")}
    sheet, cache = build_sheet(model, name, obj.get("layouts", 16), gen.get("side"), params)
    sheet.save(out / f"{name}.png", optimize=True)
    if prev:
        prev.mkdir(parents=True, exist_ok=True)
        island = metro_ug.island(params["style"]) if "style" in params else None
        if obj.get("layouts", 16) == 8 and not getattr(model, "road", False):     # -L / -P rail stops: the other side too
            cache = build_sheet(model, name, 16, None, params)[1]
        for snow in (False, True)[:1 if getattr(model, "underground", False) else len(SEASONS)]:
            if getattr(model, "road", False):
                pv = preview_road(model, cache, vspec, gen.get("side", "L"), snow)
            else:
                pv = preview(model, cache, vspec, snow, island)
            pv.save(prev / f"{name}{'-snow' if snow else ''}.png")
    return out / f"{name}.png"


if __name__ == "__main__":
    sys.exit(main())

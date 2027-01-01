#!/usr/bin/env python3
"""Build script for the VZ pak128 addon set.

Walks every ``vehicle-*/.../family.yaml`` under the project root, groups them by
(agency, mode), and emits one ``.pak`` per group into ``dist/`` — e.g.
``dist/VZ-CeskeDrahy-rail.pak`` contains every family and livery for ČD's rail
fleet. Station sets (``station-*/.../station.yaml``), industry sets
(``industry-*/.../industry.yaml``), signal sets (``signal-*/.../signal.yaml``)
and building sets (``building-*/.../building.yaml``) are grouped the same way
by their ``group`` field, e.g. ``dist/VZ-Stations-rail.pak``,
``dist/VZ-Supermarkets-city.pak``.
A set with ``install: false`` builds into ``dist/hold/`` instead, which the
install step never reads; a set with ``makeobj: fork`` is compiled with
``MAKEOBJ_FORK_PATH`` (the fork's makeobj, which knows keys the stock one drops).
Per-livery DAT / PNG files live side-by-side inside one shared build directory
so a single ``makeobj`` invocation bundles them.

Usage:
    python build.py                # build every agency-mode pak
    python build.py --clean        # wipe build/ and dist/ first, then build
    python build.py <path>         # build the agency-mode pak that <path> belongs to
                                   # (family dir, family.yaml, or agency dir all work)
    python build.py --no-install   # skip the install step (see below)
    python build.py -y             # auto-confirm orphan deletion during install

After a successful build, if ``PAK_TARGET_DIR`` is set in the environment (or
``.env``), the script syncs both the paks and their translation files:
``dist/VZ-*.pak`` is copied to ``PAK_TARGET_DIR/`` and
``dist/text/<lang>.VZ-*.tab`` is copied to ``PAK_TARGET_DIR/text/``. (Simutrans
only loads loose translation tabs from the pak's ``text/`` subfolder, and only
matches a dot-separated language prefix/suffix in the filename — see
``translator::load_files_from_folder`` in simutrans-extended.) It prompts before
deleting any VZ artifact that exists in the target but not in dist (``-y`` skips
the prompt); legacy tab filenames left at the pak root by older builds are
swept up by the same prompt. Skip the install step with ``--no-install`` or by
leaving ``PAK_TARGET_DIR`` unset.

``makeobj`` is located via the ``MAKEOBJ_PATH`` environment variable; if unset,
``makeobj`` on PATH is used. A ``.env`` file in the project root is auto-loaded
on startup (existing environment variables take precedence); see ``.env.example``.
"""

from __future__ import annotations

import argparse
import contextlib
import filecmp
import io
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
DIST = ROOT / "dist"

DIRECTIONS = ["w", "nw", "n", "ne", "e", "se", "s", "sw"]
# pixels of one carunit of travel in each of these directions
CARUNIT_STEP = [(-4, -2), (0, -2 * 2**.5), (4, -2), (4 * 2**.5, 0), (4, 2), (0, 2 * 2**.5), (-4, 2), (-4 * 2**.5, 0)]


def load_dotenv(path: Path) -> None:
    """Minimal .env loader. KEY=VALUE per line; blank lines and ``#`` comments
    are ignored. Optional surrounding single/double quotes are stripped. Existing
    environment variables are NOT overwritten."""
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        if key and key not in os.environ:
            os.environ[key] = value


def slug(s: str) -> str:
    return s.replace(".", "_")


def basename_for(family: dict, livery: dict) -> str:
    """The per-livery object basename: used for object name=, the livery's PNG
    file in the shared build dir, and sprite refs inside the .dat."""
    return f"VZ-{family['agency']}-{slug(family['type'])}-{livery['color']}"


SOURCE_ROOTS = {"family.yaml": "vehicle-", "station.yaml": "station-", "industry.yaml": "industry-",
                "signal.yaml": "signal-", "building.yaml": "building-", "bridge.yaml": "bridge-"}
SET_YAMLS = ("station.yaml", "industry.yaml", "signal.yaml", "building.yaml", "bridge.yaml")


def mode_for(source_yaml: Path) -> str:
    """Derive the transport mode from the top-level folder (vehicle-rail → rail,
    station-rail → rail, industry-city → city)."""
    rel = source_yaml.relative_to(ROOT)
    top = rel.parts[0]
    prefix = SOURCE_ROOTS[source_yaml.name]
    assert top.startswith(prefix), f"unexpected top folder: {top}"
    return top[len(prefix):]


def group_for(source_yaml: Path, data: dict) -> str:
    """The pak group token: a vehicle family's agency, a station or industry
    set's group."""
    return data["agency"] if source_yaml.name == "family.yaml" else data["group"]


def pak_basename_for(agency: str, mode: str) -> str:
    """The output .pak basename: VZ-<Agency>-<mode>."""
    return f"VZ-{agency}-{mode}"


# Simutrans special colours that light up at night on windows (image_t::rgbtab
# 16, 17, 27, 28), mapped to a visually identical plain colour: by day the two
# render the same, at night only the special one glows.
WINDOW_LIGHTS_TO_UNLIT = {
    (0x57, 0x65, 0x6F): (0x57, 0x65, 0x6E),
    (0x7F, 0x9B, 0xF1): (0x7F, 0x9B, 0xF0),
    (0xC1, 0xB1, 0xD1): (0xC1, 0xB1, 0xD0),
    (0x4D, 0x4D, 0x4D): (0x4D, 0x4D, 0x4E),
}
UNLIT_SUFFIX = "-unlit"


def write_unlit_png(src: Path, dst: Path) -> None:
    """Copy src to dst with every lit-window special colour replaced by its plain
    twin. Needs Pillow (only for families that use windows_lit_when_loaded)."""
    from PIL import Image

    img = Image.open(src)
    img = img.convert("RGBA" if "A" in img.getbands() else "RGB")
    step = len(img.getbands())
    lookup = {bytes(k): bytes(v) for k, v in WINDOW_LIGHTS_TO_UNLIT.items()}
    data = bytearray(img.tobytes())
    for i in range(0, len(data), step):
        new = lookup.get(bytes(data[i:i + 3]))
        if new:
            data[i:i + 3] = new
    Image.frombytes(img.mode, img.size, bytes(data)).save(dst)


def in_livery(vehicle: dict, livery: dict) -> bool:
    """A vehicle's optional `liveries:` list names the liveries it exists in
    (e.g. a trailer never painted in a railcar's regional scheme); default all."""
    only = vehicle.get("liveries")
    return only is None or livery["color"] in only


def check_vehicle_liveries(family: dict) -> None:
    colors = {lv["color"] for lv in family["liveries"]}
    for v in family["vehicles"]:
        unknown = set(v.get("liveries") or []) - colors
        if unknown:
            raise ValueError(f"vehicle {v['id']}: unknown liveries {sorted(unknown)}")


def emit_dat(family: dict, livery: dict, siblings: dict | None = None) -> str:
    bn = basename_for(family, livery)
    # Upstream credit first, vojtechzicha last and only once (families whose
    # art is drawn here from scratch may name just vojtechzicha).
    # A livery with its own upstream art (a 1:1 port) may carry its own credit.
    credits = [c.strip() for c in str(livery.get("copyright", family["copyright"])).split(",")]
    credits = [c for c in credits if c and c.lower() != "vojtechzicha"]
    copyright_line = ", ".join(credits + ["vojtechzicha"])
    check_vehicle_liveries(family)
    by_id = {v["id"]: v for v in family["vehicles"]}
    vehicles = [v for v in family["vehicles"] if in_livery(v, livery)]
    blocks = []

    other_ids = {v["id"]: [p["id"] for p in vehicles if p["id"] != v["id"]] for v in vehicles}
    # Pixel offset makeobj applies to every image. The historical [0, 4] suits the
    # rail sources; road sprites drawn to the pak128.cs lane convention need [0, 0].
    x_off, y_off = family.get("image_offset", [0, 4])
    # centred: the 3D models of tools/blendrender are drawn in the middle of their
    # cells, or vehicles longer than half a tile would not fit; the picture moves back
    # by the pixels of sheet.py's middle(). Keep the two in step.
    def offset(vehicle: dict, direction: int) -> str:
        dx = dy = 0
        if family.get("centred"):
            length = int({**vehicle["fields"], **livery.get("fields", {})}["length"])
            sx, sy = CARUNIT_STEP[direction]
            dx, dy = round((4 - length / 2) * sx), round((4 - length / 2) * sy)
        return f"{x_off + dx},{y_off + dy}"

    for v in vehicles:
        obj_name = f"{bn}-{slug(v['id'])}"
        lines = [
            "obj=vehicle",
            f"name={obj_name}",
            f"copyright={copyright_line}",
        ]
        # A livery may override vehicle fields (e.g. an upstream object ported 1:1
        # into a family keeps its own cost, dates and length).
        for k, val in {**v["fields"], **livery.get("fields", {})}.items():
            lines.append(f"{k}={val}")
        if v.get("extended"):
            lines.append("")
            lines.append("# extended")
            for k, val in v["extended"].items():
                lines.append(f"{k}={val}")
        lines.append("")
        reverse = v.get("reverse", False)
        # windows_lit_when_loaded: the sheet as drawn (glass on the lit-at-night
        # special colours) becomes the freight image, shown while anyone is aboard;
        # the empty image is a derived copy whose glass never lights up.
        lit_when_loaded = family.get("windows_lit_when_loaded", False)
        empty_bn = f"{bn}{UNLIT_SUFFIX}" if lit_when_loaded else bn
        for col, d in enumerate(DIRECTIONS):
            src_col = (col + 4) % 8 if reverse else col
            lines.append(f"emptyimage[{d}]={empty_bn}.{v['row']}.{src_col},{offset(v, col)}")
        if lit_when_loaded:
            for col, d in enumerate(DIRECTIONS):
                src_col = (col + 4) % 8 if reverse else col
                lines.append(f"freightimage[{d}]={bn}.{v['row']}.{src_col},{offset(v, col)}")
        elif v.get("loaded_row") is not None:
            # a separately drawn loaded image (e.g. passengers at the windows of an
            # upstream port) on its own sheet row
            for col, d in enumerate(DIRECTIONS):
                src_col = (col + 4) % 8 if reverse else col
                lines.append(f"freightimage[{d}]={bn}.{v['loaded_row']}.{src_col},{offset(v, col)}")
        lines.append("")
        can_head = v.get("head", True)
        can_tail = v.get("tail", True)
        prev_partners = v.get("prev", other_ids[v["id"]])
        next_partners = v.get("next", other_ids[v["id"]])
        # couple_liveries: a partner id resolves to that vehicle in EVERY livery
        # of the family (so cars of different paint can couple), not just this one.
        # true = both sides; "prev" / "next" = that side only, e.g. multiple units
        # of any livery couple end to end while the cars inside a unit match.
        # Liveries a partner does not exist in (its `liveries:` list) are skipped.
        couple = v.get("couple_liveries", False)
        def partner_bns(pid: str, side: str) -> list[str]:
            pv = by_id.get(pid, {})
            if couple is True or couple == side:
                return [basename_for(family, lv) for lv in family["liveries"] if in_livery(pv, lv)]
            return [bn] if in_livery(pv, livery) else []
        # A partner written "<family folder>/<id>" is a vehicle of a sibling family
        # in the same agency-mode pak (e.g. a T3R.PLF leading a T3R.P trailer). It
        # resolves to that family's object in the SAME livery and is skipped when
        # the sibling has no such livery/vehicle, so no dangling constraint is emitted.
        # couple_sibling_liveries (true | "prev" | "next", like couple_liveries):
        # on that side it resolves to the sibling's object in EVERY livery instead
        # (e.g. a red-cream T3R.P coupled with a wine-silver T3R.PLF).
        sib_couple = v.get("couple_sibling_liveries", False)
        def partner_entries(pid: str, side: str) -> list[str]:
            if "/" not in pid:
                return [f"{b}-{slug(pid)}" for b in partner_bns(pid, side)]
            folder, vid = pid.split("/", 1)
            other = (siblings or {}).get(folder)
            if other is None:
                raise ValueError(f"vehicle {v['id']}: unknown sibling family '{folder}' in partner '{pid}'")
            ov = {x["id"]: x for x in other["vehicles"]}.get(vid)
            if ov is None:
                raise ValueError(f"vehicle {v['id']}: sibling '{folder}' has no vehicle '{vid}'")
            if sib_couple is True or sib_couple == side:
                return [f"{basename_for(other, olv)}-{slug(vid)}"
                        for olv in other["liveries"] if in_livery(ov, olv)]
            olv = next((lv for lv in other["liveries"] if lv["color"] == livery["color"]), None)
            if olv is None or not in_livery(ov, olv):
                return []
            return [f"{basename_for(other, olv)}-{slug(vid)}"]
        # prev/next: any -> no constraint on that side at all, so the vehicle couples
        # with anything, like native locomotives and coaches (loco-hauled stock).
        def entries(partners, open_end: bool, side: str) -> list[str]:
            if partners == "any":
                return []
            return (["none"] if open_end else []) + [
                e for pid in partners for e in partner_entries(pid, side)]
        for idx, entry in enumerate(entries(prev_partners, can_head, "prev")):
            lines.append(f"Constraint[Prev][{idx}]={entry}")
        for idx, entry in enumerate(entries(next_partners, can_tail, "next")):
            lines.append(f"Constraint[Next][{idx}]={entry}")
        blocks.append("\n".join(lines))

    sep = "\n" + "-" * 40 + "\n\n"
    return sep.join(blocks) + "\n"


# Modes that use Czech railway "class" nomenclature in display strings. For
# these, display strings include a "Class <id>" / "řada <id>" prefix between
# agency and family name. Other modes (bus, tram, …) drop the prefix because
# buses/trams don't have a class numbering scheme in Czech transport usage —
# the family name (e.g. "Tatra T3", "Irisbus Citelis 12M") already names them.
MODES_WITH_CLASS_PREFIX = {"rail"}


def emit_tab_entries(family: dict, livery: dict, lang: str, mode: str) -> list[str]:
    """Return the per-object lines (object name + display string) for one
    family×livery in a given language. The lines are emitted as bare pairs with
    no blank separator (matching the upstream tab format Simutrans expects)."""
    bn = basename_for(family, livery)
    disp = family["display"]
    if lang == "en":
        agency, fam_name = disp["agency_en"], disp["family_en"]
        livery_name, class_word, role_key = livery["name_en"], "Class", "role_en"
    elif lang == "cz":
        agency, fam_name = disp["agency_cs"], disp["family_cs"]
        livery_name, class_word, role_key = livery["name_cs"], "řada", "role_cs"
    else:
        raise ValueError(f"unsupported lang: {lang}")

    use_class = mode in MODES_WITH_CLASS_PREFIX

    out: list[str] = []
    for v in family["vehicles"]:
        if not in_livery(v, livery):
            continue
        obj_name = f"{bn}-{slug(v['id'])}"
        if use_class:
            disp_id = v.get("display_id", v["id"])
            display = f"{agency} {class_word} {disp_id} {fam_name} {v[role_key]} ({livery_name})"
        else:
            display = f"{agency} {fam_name} {v[role_key]} ({livery_name})"
        out.append(obj_name)
        out.append(display)
    return out


# Station sets (station-<mode>/.../station.yaml). An object is a 16-layout
# through stop unless it sets ``layouts`` (e.g. 2 or 4 for the road layover
# stops of tools/gen_layover.py), drawn on the standard sheet of
# tools/gen_platforms.py:
# rows 0-1 back / 2-3 front images for season 0 (layouts 0-7, 8-15), rows 4-7
# the same for season 1 (snow), row 8 = build cursor (col 0) and 32x32 toolbar
# icon (col 1). Cells left entirely transparent are not referenced.
STATION_LAYOUTS = 16
STATION_SEASONS = 2
STATION_CURSOR = (8, 0)
STATION_ICON = (8, 1)
MODE_WAYTYPES = {"rail": "track", "road": "road", "tram": "tram_track"}
TRANSPARENT_RGB = (231, 255, 255)


def station_basename(spec: dict, obj: dict) -> str:
    return f"VZ-{spec['group']}-{obj['id']}"


def station_sheet_cell(kind: str, season: int, layout: int) -> tuple[int, int]:
    row = (0 if kind == "back" else 2) + season * 4 + layout // 8
    return row, layout % 8


def nonempty_cells(png: Path, tile: int = 128) -> set[tuple[int, int]]:
    """(row, col) of every sheet cell holding at least one visible pixel."""
    from PIL import Image

    img = Image.open(png).convert("RGB")
    cells = set()
    for r in range(img.height // tile):
        for c in range(img.width // tile):
            colors = img.crop((c * tile, r * tile, (c + 1) * tile, (r + 1) * tile)).getcolors(1 << 16)
            if colors is None or any(rgb != TRANSPARENT_RGB for _, rgb in colors):
                cells.add((r, c))
    return cells


def emit_station_dat(spec: dict, obj: dict, mode: str, cells: set[tuple[int, int]]) -> str:
    bn = station_basename(spec, obj)
    layouts = obj.get("layouts", STATION_LAYOUTS)
    credit = spec.get("copyright")
    fields = {"type": "stop", "waytype": MODE_WAYTYPES[mode], "noinfo": 1}
    fields.update(obj.get("fields", {}))
    lines = [
        "obj=building",
        f"name={bn}",
        f"copyright={credit + ', ' if credit else ''}vojtechzicha",
        f"dims=1,1,{layouts}",
    ]
    lines += [f"{k}={v}" for k, v in fields.items()]
    lines.append(f"icon=> {bn}.{STATION_ICON[0]}.{STATION_ICON[1]}")
    lines.append(f"cursor={bn}.{STATION_CURSOR[0]}.{STATION_CURSOR[1]}")
    lines.append("")
    for season in range(STATION_SEASONS):
        for layout in range(layouts):
            for kind, key in (("back", "BackImage"), ("front", "FrontImage")):
                row, col = station_sheet_cell(kind, season, layout)
                if (row, col) in cells:
                    lines.append(f"{key}[{layout}][0][0][0][0][{season}]={bn}.{row}.{col}")
    return "\n".join(lines) + "\n"


def emit_station_tab_entries(spec: dict, obj: dict, lang: str) -> list[str]:
    return [station_basename(spec, obj), obj["name_en"] if lang == "en" else obj["name_cs"]]


def stage_station_set(station_yaml: Path, mode: str, out_dir: Path,
                      tab_lines: dict[str, list[str]]) -> tuple[int, int]:
    """Write the .dat/.png of every object of one station.yaml into out_dir."""
    spec = yaml.safe_load(station_yaml.read_text(encoding="utf-8"))
    ok = fail = 0
    for obj in spec["objects"]:
        bn = station_basename(spec, obj)
        png_src = station_yaml.parent / "sprites" / f"{obj['sprite']}.png"
        if not png_src.exists():
            print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
            fail += 1
            continue
        shutil.copy2(png_src, out_dir / f"{bn}.png")
        dat = emit_station_dat(spec, obj, mode, nonempty_cells(png_src))
        (out_dir / f"{bn}.dat").write_text(dat, encoding="utf-8")
        for lang in TAB_LANGS:
            tab_lines[lang].extend(emit_station_tab_entries(spec, obj, lang))
        ok += 1
    return ok, fail


# Signal sets (signal-<mode>/.../signal.yaml): roadsign objects on the sheet
# layout of tools/sign_extract.py / gen_signals.py: 4 columns (images N, S, W,
# E) by one row per state, Image[4 * row + col], plus a last row with the
# cursor (col 0) and the 32x32 toolbar icon (col 1). ``parts: N`` in the yaml: the
# last N rows of pictures are part[] (street signs with two posts, fork only).
def emit_signal_dat(spec: dict, obj: dict, mode: str, state_rows: int) -> str:
    bn = station_basename(spec, obj)
    credit = obj.get("copyright", spec.get("copyright"))
    lines = [
        "obj=roadsign",
        f"name={bn}",
        f"copyright={credit + ', ' if credit else ''}vojtechzicha",
        f"waytype={MODE_WAYTYPES[mode]}",
    ]
    lines += [f"{k}={v}" for k, v in obj.get("fields", {}).items()]
    part_from = 4 * (state_rows - obj.get("parts", 0))
    for i in range(4 * state_rows):
        key = f"Image[{i}]" if i < part_from else f"part[{i - part_from}]"
        lines.append(f"{key}={bn}.{i // 4}.{i % 4}")
    lines.append(f"cursor={bn}.{state_rows}.0")
    lines.append(f"icon=> {bn}.{state_rows}.1")
    return "\n".join(lines) + "\n"


def stage_signal_set(signal_yaml: Path, mode: str, out_dir: Path,
                     tab_lines: dict[str, list[str]]) -> tuple[int, int]:
    """Write the .dat/.png of every object of one signal.yaml into out_dir."""
    from PIL import Image

    spec = yaml.safe_load(signal_yaml.read_text(encoding="utf-8"))
    ok = fail = 0
    for obj in spec["objects"]:
        bn = station_basename(spec, obj)
        png_src = signal_yaml.parent / "sprites" / f"{obj['sprite']}.png"
        if not png_src.exists():
            print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
            fail += 1
            continue
        state_rows = Image.open(png_src).height // 128 - 1
        shutil.copy2(png_src, out_dir / f"{bn}.png")
        (out_dir / f"{bn}.dat").write_text(emit_signal_dat(spec, obj, mode, state_rows), encoding="utf-8")
        for lang in TAB_LANGS:
            tab_lines[lang].extend(emit_station_tab_entries(spec, obj, lang))
        ok += 1
    return ok, fail


# Paks this run could not build (fork makeobj missing); the install step must
# not treat their installed copies as orphans.
SKIPPED_PAKS: set[str] = set()


def makeobj_for(family_yamls: list[Path]) -> str | None:
    """The makeobj for a group: MAKEOBJ_FORK_PATH for sets with ``makeobj: fork``
    (None if unset), else MAKEOBJ_PATH or makeobj on PATH."""
    if set_option(family_yamls, "makeobj", "stock") == "fork":
        return os.environ.get("MAKEOBJ_FORK_PATH") or None
    return os.environ.get("MAKEOBJ_PATH", "makeobj")


def set_option(family_yamls: list[Path], key: str, default):
    """A set-level option (e.g. install, makeobj) of the group's signal/station
    yaml files; the first one that sets it wins."""
    for fy in sorted(family_yamls):
        if fy.name in SET_YAMLS:
            data = yaml.safe_load(fy.read_text(encoding="utf-8"))
            if key in data:
                return data[key]
    return default


# Industry sets (industry-<location>/.../industry.yaml): city consumer
# factories drawn by tools/gen_shops.py. Every object has four layouts and two
# seasons on one sheet: row = season * 4 + layout, column = tile y * w + x of
# that layout, where the odd layouts swap the object's dims. makeobj keys tile
# images as backimage[layout][y][x][height][phase][season].
# An object with `front` (a port with an animated sign, tools/factory_extract.py)
# also has front images below: row = 8 + (season * 4 + layout) * tiles + tile,
# column = animation phase, drawn `front.offset` px up-left of their place.
INDUSTRY_LAYOUTS = 4
INDUSTRY_SEASONS = 2


def industry_basename(spec: dict, obj: dict) -> str:
    return f"VZ-{spec['group']}-{obj['id']}"


def industry_fields(spec: dict, obj: dict) -> dict:
    """Set defaults, then the size class's fields, then the object's own."""
    fields = dict(spec.get("defaults", {}))
    fields.update(spec["classes"][obj["class"]].get("fields", {}))
    fields.update(obj.get("fields", {}))
    return fields


def industry_goods(spec: dict, obj: dict) -> list[dict]:
    return spec["goods"][obj.get("goods", spec["classes"][obj["class"]]["goods"])]


def emit_industry_dat(spec: dict, obj: dict, cells: set[tuple[int, int]]) -> str:
    bn = industry_basename(spec, obj)
    credit = spec.get("copyright")
    lines = [
        "obj=factory",
        f"name={bn}",
        f"copyright={credit + ', ' if credit else ''}vojtechzicha",
    ]
    lines += [f"{k}={v}" for k, v in industry_fields(spec, obj).items()]
    for i, g in enumerate(industry_goods(spec, obj)):
        lines += [
            f"inputgood[{i}]={g['good']}",
            f"inputcapacity[{i}]={g['capacity']}",
            f"inputsupplier[{i}]={g.get('suppliers', 0)}",
            f"inputfactor[{i}]={g['factor']}",
        ]
    x_dim, y_dim = obj["dims"]
    lines.append(f"dims={x_dim},{y_dim},{INDUSTRY_LAYOUTS}")
    lines.append("")
    for season in range(INDUSTRY_SEASONS):
        for layout in range(INDUSTRY_LAYOUTS):
            w, h = (x_dim, y_dim) if layout % 2 == 0 else (y_dim, x_dim)
            row = season * INDUSTRY_LAYOUTS + layout
            for y in range(h):
                for x in range(w):
                    lines.append(f"backimage[{layout}][{y}][{x}][0][0][{season}]={bn}.{row}.{y * w + x}")
    if "front" in obj:
        ox, oy = obj["front"]["offset"]
        tiles = x_dim * y_dim
        for season in range(INDUSTRY_SEASONS):
            for layout in range(INDUSTRY_LAYOUTS):
                w, h = (x_dim, y_dim) if layout % 2 == 0 else (y_dim, x_dim)
                for y in range(h):
                    for x in range(w):
                        row = 2 * INDUSTRY_LAYOUTS + (season * INDUSTRY_LAYOUTS + layout) * tiles + y * w + x
                        phase = 0
                        while (row, phase) in cells:
                            lines.append(f"frontimage[{layout}][{y}][{x}][0][{phase}][{season}]="
                                         f"{bn}.{row}.{phase},{ox},{oy}")
                            phase += 1
    return "\n".join(lines) + "\n"


def emit_industry_tab_entries(spec: dict, obj: dict, lang: str) -> list[str]:
    """The factory's name, plus the text of its info window's Details tab
    (``factory_<name>_details``) when the object has one."""
    bn = industry_basename(spec, obj)
    suffix = "en" if lang == "en" else "cs"
    out = [bn, obj[f"name_{suffix}"]]
    details = obj.get(f"details_{suffix}")
    if details:
        out += [f"factory_{bn}_details", " ".join(details.split())]
    return out


def stage_industry_set(industry_yaml: Path, out_dir: Path,
                       tab_lines: dict[str, list[str]]) -> tuple[int, int]:
    """Write the .dat/.png of every object of one industry.yaml into out_dir."""
    spec = yaml.safe_load(industry_yaml.read_text(encoding="utf-8"))
    ok = fail = 0
    for obj in spec["objects"]:
        bn = industry_basename(spec, obj)
        png_src = industry_yaml.parent / "sprites" / f"{obj['sprite']}.png"
        if not png_src.exists():
            print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
            fail += 1
            continue
        shutil.copy2(png_src, out_dir / f"{bn}.png")
        cells = nonempty_cells(png_src) if "front" in obj else set()
        (out_dir / f"{bn}.dat").write_text(emit_industry_dat(spec, obj, cells), encoding="utf-8")
        for lang in TAB_LANGS:
            tab_lines[lang].extend(emit_industry_tab_entries(spec, obj, lang))
        ok += 1
    return ok, fail


# Building sets (building-<location>/.../building.yaml): 1x1 city buildings
# drawn by tools/gen_buildings.py, four layouts by two seasons, one image per
# row: row = season * 4 + layout, column 0. Layout 0 faces south, 1 east, 2
# north, 3 west. The set's `defaults` (type, level, needs_ground, climates, ...)
# come first, then the object's `fields`; a season whose rows are empty is left
# out (the engine then shows season 0).
BUILDING_LAYOUTS = 4
BUILDING_SEASONS = 2


def emit_building_dat(spec: dict, obj: dict, cells: set[tuple[int, int]]) -> str:
    bn = station_basename(spec, obj)
    credit = obj.get("copyright", spec.get("copyright"))
    fields = dict(spec.get("defaults", {}))
    fields.update(obj.get("fields", {}))
    lines = [
        "obj=building",
        f"name={bn}",
        f"copyright={credit + ', ' if credit else ''}vojtechzicha",
        f"dims=1,1,{BUILDING_LAYOUTS}",
    ]
    lines += [f"{k}={v}" for k, v in fields.items()]
    lines.append("")
    for season in range(BUILDING_SEASONS):
        for layout in range(BUILDING_LAYOUTS):
            row = season * BUILDING_LAYOUTS + layout
            if (row, 0) in cells:
                lines.append(f"backimage[{layout}][0][0][0][0][{season}]={bn}.{row}.0")
    return "\n".join(lines) + "\n"


def stage_building_set(building_yaml: Path, out_dir: Path,
                       tab_lines: dict[str, list[str]]) -> tuple[int, int]:
    """Write the .dat/.png of every object of one building.yaml into out_dir."""
    spec = yaml.safe_load(building_yaml.read_text(encoding="utf-8"))
    ok = fail = 0
    for obj in spec["objects"]:
        bn = station_basename(spec, obj)
        png_src = building_yaml.parent / "sprites" / f"{obj['sprite']}.png"
        if not png_src.exists():
            print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
            fail += 1
            continue
        shutil.copy2(png_src, out_dir / f"{bn}.png")
        (out_dir / f"{bn}.dat").write_text(emit_building_dat(spec, obj, nonempty_cells(png_src)), encoding="utf-8")
        for lang in TAB_LANGS:
            tab_lines[lang].extend(emit_station_tab_entries(spec, obj, lang))
        ok += 1
    return ok, fail


# Bridge sets (bridge-<mode>/.../bridge.yaml): footbridges, drawn by
# tools/gen_bridges.py. Sheet: row = season (0, 1 snow), columns 0-1 the span
# north-south / east-west, 2-5 the end tile on flat ground for a bridge one
# level up, 6-9 two levels up, 10-13 the end on a slope one level high, 14-17
# on one two levels high, each for a bridge that goes on to the north, south,
# east and west; row 2 the cursor (col 0) and the icon (col 1). Everything is a
# back image: nobody drives there.
BRIDGE_IMAGES = ([("image", d, i) for i, d in enumerate(("ns", "ew"))]
                 + [(k, d, c + i) for k, c in (("start", 10), ("ramp", 2), ("start2", 14), ("ramp2", 6))
                    for i, d in enumerate("nsew")])


def emit_bridge_dat(spec: dict, obj: dict, mode: str) -> str:
    bn = station_basename(spec, obj)
    credit = obj.get("copyright", spec.get("copyright"))
    fields = dict(spec.get("defaults", {}))
    fields.update(obj.get("fields", {}))
    lines = ["obj=bridge", f"name={bn}", f"copyright={credit + ', ' if credit else ''}vojtechzicha",
             f"waytype={MODE_WAYTYPES[mode]}"]
    lines += [f"{k}={v}" for k, v in fields.items()]
    lines += [f"icon=> {bn}.2.1", f"cursor={bn}.2.0", ""]
    lines += [f"back{key}[{d}][{season}]={bn}.{season}.{col}" for season in (0, 1) for key, d, col in BRIDGE_IMAGES]
    return "\n".join(lines) + "\n"


def stage_bridge_set(bridge_yaml: Path, mode: str, out_dir: Path,
                     tab_lines: dict[str, list[str]]) -> tuple[int, int]:
    """Write the .dat/.png of every object of one bridge.yaml into out_dir."""
    spec = yaml.safe_load(bridge_yaml.read_text(encoding="utf-8"))
    ok = fail = 0
    for obj in spec["objects"]:
        bn = station_basename(spec, obj)
        png_src = bridge_yaml.parent / "sprites" / f"{obj['sprite']}.png"
        if not png_src.exists():
            print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
            fail += 1
            continue
        shutil.copy2(png_src, out_dir / f"{bn}.png")
        (out_dir / f"{bn}.dat").write_text(emit_bridge_dat(spec, obj, mode), encoding="utf-8")
        for lang in TAB_LANGS:
            tab_lines[lang].extend(emit_station_tab_entries(spec, obj, lang))
        ok += 1
    return ok, fail


# Languages emitted for each agency-mode pak. Filenames are <lang>.<pak_bn>.tab
# (e.g. cz.VZ-CeskeDrahy-rail.tab) — Simutrans's translator::load_files_from_folder
# only matches a DOT-separated language prefix/suffix, not the underscore form
# used by some upstream orphan files at the pak root. Czech uses 'cz' (not 'cs')
# to match this pak's language code. Encoding is UTF-8 with BOM: Simutrans
# auto-detects via is_unicode_file() and decodes correctly for both languages,
# so we keep full diacritics in both en and cz.
TAB_LANGS = ("en", "cz")
TAB_DIRNAME = "text"
HOLD_DIRNAME = "hold"  # dist/hold/: built but never installed (install: false)
UTF8_BOM = b"\xef\xbb\xbf"


def build_pak(agency: str, mode: str, family_yamls: list[Path]) -> tuple[int, int]:
    """Build a single agency-mode pak from the given family.yaml (or
    station.yaml / industry.yaml) files. Returns (succeeded, failed)
    liveries/objects."""
    pak_bn = pak_basename_for(agency, mode)
    if makeobj_for(family_yamls) is None:
        # Not a failure: this machine just can't build it. Stock makeobj would
        # silently drop the fork-only keys, so skip, and keep the installed copy.
        print(f"  [skip] {pak_bn}: needs the fork's makeobj (set MAKEOBJ_FORK_PATH); "
              "an installed copy is kept", file=sys.stderr)
        SKIPPED_PAKS.add(pak_bn)
        return 0, 0
    out_dir = BUILD / pak_bn
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    held = not set_option(family_yamls, "install", True)
    dist = DIST / HOLD_DIRNAME if held else DIST
    dist.mkdir(parents=True, exist_ok=True)

    tab_lines: dict[str, list[str]] = {lang: [] for lang in TAB_LANGS}

    # Sibling families of this pak, by folder name, for cross-family partners.
    siblings = {fy.parent.name: yaml.safe_load(fy.read_text(encoding="utf-8"))
                for fy in family_yamls if fy.name == "family.yaml"}

    ok = fail = 0
    for fy in sorted(family_yamls):
        if fy.name in SET_YAMLS:
            if fy.name == "station.yaml":
                s_ok, s_fail = stage_station_set(fy, mode, out_dir, tab_lines)
            elif fy.name == "signal.yaml":
                s_ok, s_fail = stage_signal_set(fy, mode, out_dir, tab_lines)
            elif fy.name == "building.yaml":
                s_ok, s_fail = stage_building_set(fy, out_dir, tab_lines)
            elif fy.name == "bridge.yaml":
                s_ok, s_fail = stage_bridge_set(fy, mode, out_dir, tab_lines)
            else:
                s_ok, s_fail = stage_industry_set(fy, out_dir, tab_lines)
            ok += s_ok
            fail += s_fail
            continue
        family = yaml.safe_load(fy.read_text(encoding="utf-8"))
        family_dir = fy.parent
        for livery in family["liveries"]:
            bn = basename_for(family, livery)
            png_src = family_dir / "sprites" / f"{livery['color']}.png"
            if not png_src.exists():
                print(f"  [skip] {bn}: missing sprite {png_src}", file=sys.stderr)
                fail += 1
                continue
            shutil.copy2(png_src, out_dir / f"{bn}.png")
            if family.get("windows_lit_when_loaded", False):
                write_unlit_png(png_src, out_dir / f"{bn}{UNLIT_SUFFIX}.png")
            # the same sheet at double size: the fork's makeobj adds it to the
            # images and the fork shows it when zoomed in (others ignore it)
            double_src = png_src.with_name(f"{livery['color']}@2x.png")
            if double_src.exists():
                shutil.copy2(double_src, out_dir / f"{bn}@2x.png")
                if family.get("windows_lit_when_loaded", False):
                    write_unlit_png(double_src, out_dir / f"{bn}{UNLIT_SUFFIX}@2x.png")
            (out_dir / f"{bn}.dat").write_text(emit_dat(family, livery, siblings), encoding="utf-8")
            for lang in TAB_LANGS:
                tab_lines[lang].extend(emit_tab_entries(family, livery, lang, mode))
            ok += 1

    if ok == 0:
        print(f"  [skip] {pak_bn}: no liveries built", file=sys.stderr)
        return ok, fail

    tab_out = dist / TAB_DIRNAME
    tab_out.mkdir(exist_ok=True)
    for lang in TAB_LANGS:
        body = "\n".join(tab_lines[lang]) + "\n"
        (tab_out / f"{lang}.{pak_bn}.tab").write_bytes(UTF8_BOM + body.encode("utf-8"))

    pak = dist / f"{pak_bn}.pak"
    makeobj = makeobj_for(family_yamls)
    try:
        # makeobj on Windows silently writes an empty pak when given absolute,
        # backslash, or trailing-slashless input dir paths. So: forward slashes,
        # relative to ROOT, and a trailing slash on the input directory.
        # The pak is written into build/ and moves to dist/ only when makeobj has
        # finished: a crash leaves half a pak, and a later narrower run installs
        # everything it finds in dist/.
        part = BUILD / f"{pak_bn}.pak"
        rel_pak = part.relative_to(ROOT).as_posix()
        rel_out = out_dir.relative_to(ROOT).as_posix() + "/"
        # makeobj writes objects in the order it finds the .dat files: sorted
        # (NTFS order) on Windows, unordered elsewhere (APFS: hash order). So
        # outside Windows pass the files in NTFS order, keeping the paks
        # byte-identical to the ones built on Windows.
        inputs = [rel_out] if os.name == "nt" else sorted(
            (p.relative_to(ROOT).as_posix() for p in out_dir.glob("*.dat")), key=str.upper)
        result = subprocess.run(
            [makeobj, "pak128", rel_pak, *inputs],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print(
            f"  [fail] {pak_bn}: makeobj not found (set MAKEOBJ_PATH or add it to PATH)",
            file=sys.stderr,
        )
        return 0, ok + fail

    if result.returncode != 0:
        print(f"  [fail] {pak_bn}: makeobj exit {result.returncode}", file=sys.stderr)
        if result.stdout:
            print(result.stdout, file=sys.stderr)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        part.unlink(missing_ok=True)
        return 0, ok + fail

    os.replace(part, pak)
    print(f"  [ok]   {pak_bn} -> {pak.relative_to(ROOT)} ({ok} liveries){' (held: not installed)' if held else ''}")
    return ok, fail


def build_group(job: tuple[str, str, list[Path]]) -> tuple[int, int, str, str]:
    """build_pak in a worker process: its counts and what it printed"""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        ok, fail = build_pak(*job)
    return ok, fail, out.getvalue(), err.getvalue()


def all_families() -> list[Path]:
    """All family.yaml files under a vehicle-* root, station.yaml files
    under a station-* root and industry.yaml files under an industry-* root."""
    found = []
    for name, prefix in SOURCE_ROOTS.items():
        found += [
            p
            for p in ROOT.rglob(name)
            if p.relative_to(ROOT).parts and p.relative_to(ROOT).parts[0].startswith(prefix)
        ]
    return found


def group_by_agency_mode(family_yamls: list[Path]) -> dict[tuple[str, str], list[Path]]:
    groups: dict[tuple[str, str], list[Path]] = defaultdict(list)
    for fy in family_yamls:
        data = yaml.safe_load(fy.read_text(encoding="utf-8"))
        groups[(group_for(fy, data), mode_for(fy))].append(fy)
    return groups


def select_target_groups(target: Path | None, all_groups: dict[tuple[str, str], list[Path]]) -> dict[tuple[str, str], list[Path]]:
    """If target is None, return every group. Otherwise expand the target up to
    the agency-mode pak(s) it belongs to: a family path picks its own group; an
    agency dir picks every group whose families live under it."""
    if target is None:
        return all_groups
    target = target.resolve()
    if not target.exists():
        print(f"no such path: {target}", file=sys.stderr)
        return {}

    if target.is_file() and target.name in SOURCE_ROOTS:
        data = yaml.safe_load(target.read_text(encoding="utf-8"))
        key = (group_for(target, data), mode_for(target))
        return {key: all_groups.get(key, [])} if key in all_groups else {}

    if target.is_dir():
        selected: dict[tuple[str, str], list[Path]] = {}
        for key, fys in all_groups.items():
            if any(target in fy.parents for fy in fys):
                selected[key] = fys
        if selected:
            return selected

    print(f"no family.yaml, station.yaml, industry.yaml, signal.yaml or building.yaml found at or under {target}",
          file=sys.stderr)
    return {}


# Names and Build window cards ---------------------------------------------------
# names/texts.tsv  object, English, Czech: names of other authors' objects that have none
# names/words.tsv  English, Czech: card names, switches and values
# names/cards.tsv  object, card, place, switch=value …: cards of other authors' objects
# `card:` of a station or signal object: {name, place, section, <Switch>: <value>, …}
NAMES = ROOT / "names"
NAMES_TAB = "VZ-Names"
CARDS_DIRNAME = "build"
CARD_FILES = ("VZ-cards.tsv", "VZ-cards-other.tsv")


def read_tsv(path: Path) -> list[list[str]]:
    if not path.is_file():
        return []
    return [line.split("\t") for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


def vz_cards() -> tuple[list[list[str]], list[str]]:
    """The card lines of our own objects, from the `card:` entries of the sets, and the
    objects of one mode that share a card without a switch to tell them apart."""
    rows, errors, seen = [], [], {}
    for source in all_families():
        if source.name not in ("station.yaml", "signal.yaml", "bridge.yaml"):
            continue
        with source.open(encoding="utf-8") as fh:
            spec = yaml.safe_load(fh)
        for obj in spec["objects"]:
            card = dict(obj.get("card") or {})
            if card:
                name, place = card.pop("name"), card.pop("place", "")
                section = card.pop("section", None)          # moves the object to that section
                switches = [f"{k}={v}" for k, v in card.items()]
                rows.append([f"VZ-{spec['group']}-{obj['id']}", name, place] + switches)
                kind = (mode_for(source), source.name, dict(obj.get("fields") or {}).get("type"))
                twin = seen.setdefault((kind, name, tuple(sorted(switches))), rows[-1][0])
                if twin != rows[-1][0]:
                    errors.append(f"{rows[-1][0]}: same card and switches as {twin}")
                if section:
                    rows[-1].append(f"section={section}")
    return sorted(rows), errors


def check_cards(rows: list[list[str]], words: dict[str, str]) -> list[str]:
    """One line per object, only known words. Twins among other authors' objects are not
    looked for: ways differ by the form the game adds, and the same card on two
    toolbar tabs is two cards."""
    errors, seen = [], set()
    for obj, card, _place, *switches in rows:
        if obj in seen:
            errors.append(f"{obj}: two card lines")
        seen.add(obj)
        used = [card] + [w for s in switches if not s.startswith("section=") for w in s.split("=", 1)]
        errors += [f"{obj}: no Czech for {w!r} in names/words.tsv" for w in used
                   if w not in words and not re.fullmatch(r"\d+( km/h)?", w)]
        errors += [f"{obj}: {s!r} is not switch=value" for s in switches if "=" not in s]
    return errors


def build_names() -> int:
    """Write dist/text/<lang>.VZ-Names.tab and dist/build/VZ-cards*.tsv; returns the errors."""
    words = {en: cs for en, cs in read_tsv(NAMES / "words.tsv")}
    own, errors = vz_cards()
    other = read_tsv(NAMES / "cards.tsv")
    errors += check_cards(own + other, words)
    for e in errors:
        print(f"  [fail] names: {e}", file=sys.stderr)
    if errors:
        return len(errors)
    texts = read_tsv(NAMES / "texts.tsv")
    tabs = {"en": [(o, en) for o, en, _ in texts if en],
            "cz": [(o, cs) for o, _, cs in texts if cs] + [(en, cs) for en, cs in words.items() if en != cs]}
    (DIST / TAB_DIRNAME).mkdir(parents=True, exist_ok=True)
    (DIST / CARDS_DIRNAME).mkdir(parents=True, exist_ok=True)
    for lang, pairs in tabs.items():
        body = "".join(f"{key}\n{text}\n" for key, text in pairs)
        (DIST / TAB_DIRNAME / f"{lang}.{NAMES_TAB}.tab").write_bytes(UTF8_BOM + body.encode("utf-8"))
    for name, rows in zip(CARD_FILES, (own, other)):
        head = "# object\tcard\tplace\tswitch=value ... (generated by build.py of simutrans-custom-czech-pak128)\n"
        body = "".join("\t".join(r) + "\n" for r in rows)
        (DIST / CARDS_DIRNAME / name).write_bytes((head + body).encode("utf-8"))
    print(f"names: {len(tabs['en'])} English and {len(tabs['cz'])} Czech texts, "
          f"{len(own)} + {len(other)} cards")
    return 0


def planned_pak_names(groups: dict[tuple[str, str], list[Path]]) -> set[str]:
    """Pak filenames the build is expected to produce in dist/ for the given
    agency-mode groups."""
    return {f"{pak_basename_for(a, m)}.pak" for (a, m) in groups}


def planned_tab_names(groups: dict[tuple[str, str], list[Path]]) -> set[str]:
    """Tab filenames the build is expected to produce in dist/text/."""
    return {
        f"{lang}.{pak_basename_for(a, m)}.tab"
        for (a, m) in groups
        for lang in TAB_LANGS
    } | {f"{lang}.{NAMES_TAB}.tab" for lang in TAB_LANGS}


def prune_stale_artifacts(planned_paks: set[str], planned_tabs: set[str]) -> int:
    """Delete VZ-*.pak files in dist/ and <lang>.VZ-*.tab files in dist/text/
    that no longer match a planned output for any agency-mode group."""
    count = 0
    if DIST.is_dir():
        for pak in DIST.glob("VZ-*.pak"):
            if pak.name not in planned_paks:
                pak.unlink()
                print(f"pruned stale {pak.relative_to(ROOT)}")
                count += 1
    tab_dir = DIST / TAB_DIRNAME
    if tab_dir.is_dir():
        for lang in TAB_LANGS:
            for tab in tab_dir.glob(f"{lang}.VZ-*.tab"):
                if tab.name not in planned_tabs:
                    tab.unlink()
                    print(f"pruned stale {tab.relative_to(ROOT)}")
                    count += 1
    return count


def _collect_paks(directory: Path) -> dict[str, Path]:
    """Map filename -> path for every VZ-*.pak in directory."""
    if not directory.is_dir():
        return {}
    return {p.name: p for p in directory.glob("VZ-*.pak")}


def _collect_tabs(directory: Path) -> dict[str, Path]:
    """Map filename -> path for every <lang>.VZ-*.tab in directory."""
    if not directory.is_dir():
        return {}
    found: dict[str, Path] = {}
    for lang in TAB_LANGS:
        for p in directory.glob(f"{lang}.VZ-*.tab"):
            found[p.name] = p
    return found


# Legacy filenames previously written to the pak root by older build.py versions.
# They were never loaded by Simutrans (wrong location, wrong filename convention),
# but they linger in PAK_TARGET_DIR and should be cleaned up on install.
_LEGACY_TAB_PATTERNS = ("en_VZ-*.tab", "cz_VZ-*.tab", "VZ-*.en.tab", "VZ-*.cs.tab")


def install_paks(target_dir: Path, assume_yes: bool) -> int:
    """Sync VZ-*.pak from dist/ into target_dir and <lang>.VZ-*.tab from
    dist/text/ into target_dir/text/.

    Any VZ artifact in either target location without a counterpart in dist is
    an orphan; prompt once before deleting (``assume_yes`` skips the prompt).
    Returns the count of files copied."""
    dist_paks = _collect_paks(DIST)
    dist_tabs = _collect_tabs(DIST / TAB_DIRNAME)
    target_text = target_dir / TAB_DIRNAME

    kept_paks = {f"{bn}.pak" for bn in SKIPPED_PAKS}
    kept_tabs = {f"{lang}.{bn}.tab" for bn in SKIPPED_PAKS for lang in TAB_LANGS}
    pak_orphans = [
        p for n, p in sorted(_collect_paks(target_dir).items())
        if n not in dist_paks and n not in kept_paks
    ]
    tab_orphans = [
        p for n, p in sorted(_collect_tabs(target_text).items())
        if n not in dist_tabs and n not in kept_tabs
    ]
    # Legacy tabs at the pak root from old build.py versions are always orphans.
    legacy_orphans: list[Path] = []
    for pattern in _LEGACY_TAB_PATTERNS:
        legacy_orphans.extend(target_dir.glob(pattern))
    orphans = pak_orphans + tab_orphans + legacy_orphans

    if orphans:
        print(f"\n{len(orphans)} VZ artifact(s) in {target_dir} have no match in dist/:")
        for o in orphans:
            print(f"  - {o.relative_to(target_dir)}")
        if assume_yes:
            print("  (auto-deleting, -y given)")
            delete = True
        else:
            try:
                ans = input("Delete these orphans? [y/N] ").strip().lower()
            except EOFError:
                ans = ""
            delete = ans in ("y", "yes")
        if delete:
            for o in orphans:
                o.unlink()
                print(f"  removed {o.relative_to(target_dir)}")
        else:
            print("  keeping orphans")

    # Copy only what differs: the target is synced by OneDrive, which uploads
    # every file written, changed or not.
    def install(src: Path, dst: Path) -> bool:
        if dst.is_file() and filecmp.cmp(src, dst, shallow=False):
            return False
        shutil.copy2(src, dst)
        print(f"  installed {dst.relative_to(target_dir)}")
        return True

    copied = 0
    for name, src in sorted(dist_paks.items()):
        copied += install(src, target_dir / name)
    if dist_tabs:
        target_text.mkdir(exist_ok=True)
        for name, src in sorted(dist_tabs.items()):
            copied += install(src, target_text / name)
    cards = [DIST / CARDS_DIRNAME / n for n in CARD_FILES if (DIST / CARDS_DIRNAME / n).is_file()]
    if cards:
        (target_dir / CARDS_DIRNAME).mkdir(exist_ok=True)
        for src in cards:
            copied += install(src, target_dir / CARDS_DIRNAME / src.name)
    total = len(dist_paks) + len(dist_tabs) + len(cards)
    print(f"\ninstalled {copied} file(s) to {target_dir}, {total - copied} already up to date")
    return copied


def run_install(assume_yes: bool) -> None:
    target = os.environ.get("PAK_TARGET_DIR")
    if not target:
        print("\nPAK_TARGET_DIR not set — skipping install step")
        return
    target_dir = Path(target)
    if not target_dir.is_dir():
        print(
            f"\nPAK_TARGET_DIR={target} does not exist or is not a directory — "
            "skipping install step",
            file=sys.stderr,
        )
        return
    install_paks(target_dir, assume_yes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build VZ pak128 addons.")
    parser.add_argument(
        "target",
        nargs="?",
        type=Path,
        help="Optional path to narrow the build. Resolves to the agency-mode pak(s) it belongs to.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Wipe build/ and dist/ before building.",
    )
    parser.add_argument(
        "--no-install",
        action="store_true",
        help="Skip copying built paks into PAK_TARGET_DIR even when it is set.",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=0,
        help="Paks built at the same time (default: the processor cores less two).",
    )
    parser.add_argument(
        "-y", "--yes",
        action="store_true",
        help="Auto-confirm orphan deletion during the install step.",
    )
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")

    if args.clean:
        for d in (BUILD, DIST):
            if d.exists():
                shutil.rmtree(d)
                print(f"cleaned {d.relative_to(ROOT)}")

    families = all_families()
    if not families:
        print("no families found", file=sys.stderr)
        return 1

    all_groups = group_by_agency_mode(families)
    # Paks this machine can't build (fork makeobj missing) are never orphans,
    # whether or not this run's target includes them.
    for (agency, mode), fys in all_groups.items():
        if makeobj_for(fys) is None:
            SKIPPED_PAKS.add(pak_basename_for(agency, mode))
    prune_stale_artifacts(planned_pak_names(all_groups), planned_tab_names(all_groups))

    target_groups = select_target_groups(args.target, all_groups)
    if not target_groups:
        return 1

    total_ok = total_fail = 0
    jobs = [(agency, mode, fys) for (agency, mode), fys in sorted(target_groups.items())]
    if len(jobs) == 1 or args.jobs == 1:
        results = map(build_group, jobs)
    else:
        # every pak has its own build directory and files, so they can run side by side
        pool = ProcessPoolExecutor(min(len(jobs), args.jobs or max(1, (os.cpu_count() or 2) - 2)))
        results = pool.map(build_group, jobs)
    for (agency, mode, fys), (ok, fail, out, err) in zip(jobs, results):
        family_list = ", ".join(sorted(fy.parent.name for fy in fys))
        print(f"== {pak_basename_for(agency, mode)} ({family_list}) ==")
        print(out, end="")
        print(err, end="", file=sys.stderr, flush=True)
        total_ok += ok
        total_fail += fail

    total_fail += build_names()

    print(f"\nbuilt {total_ok} liveries | failed {total_fail}")

    if total_fail == 0 and not args.no_install:
        run_install(assume_yes=args.yes)

    return 0 if total_fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())

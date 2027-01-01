# simutrans-custom-czech-pak128

Custom Czech addon set for Simutrans (Extended) pak128. Maintained by vojtechzicha.

## How the build works

`.dat`, `.tab`, and `.pak` files are **generated**, not hand-written. Each vehicle family is described once in a `family.yaml`; the build script (`build.py`) groups families by `(agency, transport-mode)`, expands every livery, drops the result into a shared `build/VZ-<Agency>-<mode>/` directory, and invokes `makeobj` once per group to produce `dist/VZ-<Agency>-<mode>.pak`.

```
python build.py                # build every agency-mode pak
python build.py --clean        # wipe build/ and dist/ first
python build.py <path>         # narrow to one agency-mode pak (family dir,
                               # family.yaml, or agency dir all work — the
                               # target is always expanded to the full
                               # agency-mode group, never partial)
python build.py --no-install   # skip the post-build install step
python build.py --jobs 1       # one pak after another (default: side by side,
                               # a full build takes about 10 s on the Mac)
python build.py -y             # auto-confirm orphan deletion during install
.\build.ps1                    # PowerShell wrapper, same args
```

On every run the build also **auto-prunes** stale artifacts in `dist/`: any `dist/VZ-*.pak` or `dist/text/<lang>.VZ-*.tab` whose name no longer matches a current agency-mode group is deleted so `dist/` stays in sync with the source tree.

makeobj writes each pak into `build/`, and only a finished one moves to `dist/`: makeobj crashed once halfway (2026-12-28, a read before the start of a file name in its `searchfolder.cc`), and the next narrower run would have installed the half pak it left in `dist/`.

After a successful build, if `PAK_TARGET_DIR` is set in `.env` (or the process environment) and points to an existing directory, `build.py` syncs both layers into it: `dist/VZ-*.pak` → `PAK_TARGET_DIR/`, and `dist/text/<lang>.VZ-*.tab` → `PAK_TARGET_DIR/text/`. Tabs MUST live in the pak's `text/` subfolder and use a dot-separated language prefix (`cz.VZ-…tab`, not `cz_VZ-…tab`) — Simutrans's `translator::load_files_from_folder` only scans `text/*.tab` and only matches the dot form. Any VZ artifact in the target without a counterpart in `dist/` is an orphan and the user is prompted before it's deleted (`-y` auto-confirms); legacy tab filenames at the pak root from older build.py versions (`<lang>_VZ-*.tab`, `VZ-*.<lang>.tab`) are also swept up. If `PAK_TARGET_DIR` is unset, missing, or `--no-install` is passed, the install step is skipped.

**The installed pakset must always be what `main` builds, on every PC.** On the owner's desktop `PAK_TARGET_DIR` is `D:\OneDrive\Games\Simutrans\pak128.cs`: the pak128.cs folder of the Steam game on this PC *and* on the owner's other PCs is a junction to it (their `Games\Simutrans\install.ps1` sets that up), so whatever is installed there is what every PC plays, and a pak missing there makes the owner's save fail to load on all of them. So:
- After every change merged to `main`, build and install it (`python build.py`, or `python build.py <path>` for the touched pak). Never leave a commit on `main` uninstalled, and never install from a branch or worktree that is not merged: the next install from `main` would silently replace it.
- Install only into that folder, never into a Steam folder's `pak128.cs` directly.
- A set built with the fork makeobj (`makeobj: fork`) needs a fork exe that knows its keys; the fork repo's `tools/windows/steam-fork.sh update` installs the exe on this PC and in OneDrive for the other PCs.
- To check: `python build.py --no-install`, then every `dist/VZ-*.pak` and `dist/text/*.tab` must be byte-identical to the file in `PAK_TARGET_DIR` (on 2026-10-16 all 71 were, after `VZ-DPMostLitvinov-bus` from 6f9742a was installed). The install step copies only the files that differ, since OneDrive uploads every file written.

`makeobj` is located via the `MAKEOBJ_PATH` environment variable; if unset, the build runs `makeobj` from `PATH`. Requires `pyyaml` and `Pillow` (`pip install pyyaml pillow`) and Python 3.7+.

The owner's MacBook builds the same paks byte for byte (all 213 files on 2026-10-16), so it may build and install from `main` too. makeobj writes objects in the order it finds the `.dat` files; Windows lists them in NTFS order, but macOS (APFS) returns them unordered, so outside Windows `build.py` passes the files in NTFS order instead of the directory. On the Mac, run the build with `.venv/bin/python` (a uv venv with pyyaml, Pillow, numpy and scipy, which the generators need). makeobj there is built from a clean `git archive origin/main` of `../simutrans-122.0` into its git-ignored `build/makeobj-src/` (`make -C makeobj CFG=mac-release`); `.env` points both `MAKEOBJ_PATH` and `MAKEOBJ_FORK_PATH` at it, and `PAK_TARGET_DIR` at `~/Library/CloudStorage/OneDrive-Personal/Games/Simutrans/pak128.cs`, the same OneDrive folder.

**Do not hand-edit `.dat` or `.tab` files.** Edit the relevant `family.yaml` or the per-livery PNG instead.

## Naming convention

Two distinct names matter — one for the shipped `.pak` and one for individual objects/sprites inside it.

**Pak filename** (one per agency × transport-mode): `VZ-<Agency>-<mode>.pak`

- `Agency` — PascalCase Czech transport agency name (e.g. `CeskeDrahy`, `RegioJet`, `LeoExpress`, `DPPraha`).
- `mode` — the `vehicle-*/` root folder slug without the `vehicle-` prefix (`rail`, `bus`, `tram`, `trolleybus`, `water`, `air`).
- Example: `dist/VZ-CeskeDrahy-rail.pak` contains every ČD rail family and every livery thereof.

**Object basename** (used for `name=`, per-livery PNG file inside the build dir, and sprite refs in `.dat`): `VZ-<Agency>-<Type>-<Color>`

- `Type` — class designation of the lead/named unit of the family; dots replaced with underscores (e.g. `814.0` → `814_0`).
- `Color` — livery name in Czech without diacritics (e.g. `zlutozelena`, `najbrt2`, `pidsedocervena`).
- Final object `name=` adds the per-vehicle id suffix: `VZ-CeskeDrahy-814_0-zlutozelena-914`.

A single `family.yaml` + `<color>.png` pair holds the entire matched set (e.g. cab + motor of one DMU). The build emits one `.dat` + one `.png` per family×livery inside the shared agency-mode build dir, plus one `en.` and one `cz.` `.tab` per agency-mode pak (in `dist/text/`) listing every object's display string.

## Directory layout

```
simutrans-custom-czech-pak128/
  build.py, build.ps1, .gitignore, CLAUDE.md
  build/                          # generated per-livery source trees (git-ignored)
  dist/                           # final .pak files (git-ignored)
  vehicle-rail/                   # one folder per transport mode
    <agency>/                     # e.g. ceske-drahy/  — pure container, no files
      <family>/                   # e.g. 814_0/  — one vehicle family
        family.yaml               # data model: base + liveries
        sprites/
          <color>.png             # one consolidated 1024×N PNG per livery
          <color>@2x.png          # optional: the same at double size, for zooming in
```

Transport modes: `vehicle-rail/`, `vehicle-bus/`, `vehicle-tram/`, `vehicle-trolleybus/`, `vehicle-water/` and `vehicle-air/` (no families yet). Bus, tram and trolleybus are separate modes rather than one generic `vehicle-road/`, so each pak holds one kind of rolling stock. The build script walks every `vehicle-*/...family.yaml` regardless of depth and groups by the `agency:` field plus the `vehicle-*` mode root. Family folder names are conventionally the slugified type (`814.0` → `814_0`); the agency folder name is organizational only — the canonical agency identifier is the `agency:` field inside `family.yaml`. Station objects live in parallel `station-*/` roots, city industries in `industry-*/` roots, rail signals in `signal-*/` roots, city buildings in `building-*/` roots and footbridges in `bridge-*/` roots (see "Stations", "Industries", "Signals" and "Buildings" below).

## `family.yaml` schema

```yaml
agency: CeskeDrahy            # PascalCase, goes into basename verbatim
type: "814.0"                 # used as basename Type token; dots → underscores when emitted
copyright: Sim                # original upstream credit; build appends ", vojtechzicha"
#                             # required: fully original art uses `copyright: vojtechzicha`
# image_offset: [0, 4]        # optional x,y pixel offset makeobj applies to every image
#                             # (default [0, 4], suited to the rail sources); road families
#                             # whose sprites are already placed at the native pak128.cs
#                             # lane position use [0, 0]
# windows_lit_when_loaded: true  # the sheet as drawn becomes the loaded (freight) image and
#                             # the build derives an empty image whose window glass never
#                             # lights up; see "Night-lit windows" below

display:
  agency_en: "ČD"
  agency_cs: "ČD"
  family_en: "RegioNova"
  family_cs: "RegioNova"

vehicles:
  - id: "914"                 # unique key; suffix on object name=; dots → underscores
    role_en: "cab car"
    role_cs: "řídicí vůz"
    row: 0                    # row in sprites/<color>.png (0-indexed)
    # Optional:
    # display_id: "914"       # override id for display strings (used when id has a -front/-rear discriminator)
    # head: true              # whether Constraint[Prev] gets `none` (default true)
    # tail: true              # whether Constraint[Next] gets `none` (default true)
    # prev: ["partner_id", …] # explicit Constraint[Prev] partners (default: all OTHER vehicles in family)
    # next: ["partner_id", …] # explicit Constraint[Next] partners (default: all OTHER vehicles in family)
    #                         # a partner "<family folder>/<id>" names a vehicle of a SIBLING family in the
    #                         # same agency-mode pak (e.g. prev: ["t3r_p/T3R.P"] lets a T3R.PLF couple with
    #                         # a T3R.P); it resolves to the same livery and is skipped where the sibling
    #                         # lacks that livery. Declare it on both vehicles (Prev and Next must agree).
    # couple_sibling_liveries: true  # (or prev / next) sibling partners resolve to that vehicle in
    #                         # EVERY livery of the sibling family, e.g. a red-cream T3R.P with a
    #                         # wine-silver T3R.PLF. Set it on both sides with couple_liveries.
    # prev: any / next: any   # no constraint on that side at all: couples with anything, like native
    #                         # locomotives and coaches (loco-hauled stock, the front of a Talgo set)
    # loaded_row: 3           # sheet row of a separately drawn loaded image (upstream ports whose
    #                         # loaded image differs; families without windows_lit_when_loaded only)
    # reverse: false          # if true, share another row's sprites but rotate direction labels 180°
    #                         # (col index shifts by +4 mod 8 — used for the rear motor of a trio)
    # couple_liveries: false  # if true, each prev/next partner id resolves to that vehicle in EVERY
    #                         # livery of the family, so cars of different paint can couple into one
    #                         # consist (e.g. a tram that runs solo or as a mixed-livery 2-car set)
    #                         # `prev` / `next` limit it to that side: multiple units of any livery
    #                         # couple end to end (lead car `prev`, rear car `next`) while the cars
    #                         # inside one unit match, so the depot still auto-completes a unit
    # liveries: [color, …]    # only build this vehicle in the listed liveries (default: all), e.g. a
    #                         # trailer that never wore a railcar's regional scheme (810 family's 010).
    #                         # Partner constraints skip liveries the partner doesn't exist in, and
    #                         # the sheets of the other liveries don't need its row
    fields:                   # core simutrans vehicle fields, emitted in order
      cost: 979000
      payload: 97
      …
    extended:                 # `# extended` section; omit/empty to skip entirely
      axles: 2

  - id: "814.0"
    …

liveries:
  - color: zlutozelena
    name_en: "yellow-green"
    name_cs: "žluto-zelená"
  - color: najbrt2
    name_en: "Najbrt 2"
    name_cs: "Najbrt 2"
    # Optional per livery (used to port an upstream object 1:1 into a family):
    # copyright: "TommPa9"   # this livery's upstream credit instead of the family's
    # fields: {cost: 4251600, intro_year: 1993, retire_year: 2009}  # override the
    #                        # vehicles' fields in this livery only
```

Vehicle IDs keep their natural form with dots (`"814.0"`) in YAML; the build emits the dot→underscore conversion only where required (filename and object `name=`). Display strings in `.tab` files use the dotted form (or `display_id` if set).

Canonical examples: `vehicle-rail/ceske-drahy/814_0/family.yaml` (simple 2-car push-pull), `vehicle-rail/ceske-drahy/814_2/family.yaml` (3-car trio with separate front/rear motor definitions).

## Object naming inside `.dat`

The `name=` field is `<object-basename>-<id_underscored>`, where the object basename is the per-livery `VZ-<Agency>-<Type>-<Color>` form (not the agency-mode pak basename). Every object in a multi-vehicle file gets a unique suffix. Examples:

- `VZ-CeskeDrahy-814_0-zlutozelena-914`    (control trailer, class 914)
- `VZ-CeskeDrahy-814_0-zlutozelena-814_0`  (motor car, class 814.0)

Object names are stable across the per-livery → per-agency-mode pak repackaging: existing savegames that reference these names continue to work.

## Copyright

Every object's `copyright=` line carries the **original upstream credit first**, then `vojtechzicha` at the end, comma-separated. The build assembles this from `family.copyright` automatically. Example: `copyright=Sim, vojtechzicha`.

## Sprites / PNG

- One PNG per livery, located at `<family>/sprites/<color>.png`. Pre-composited at the final size — the build copies it verbatim. New trains also have `<color>@2x.png`, the same sheet at double size.
- How a sheet is made depends on the kind: trains only as 3D models ("Trains: the new style"), the others as their sections say.
- Tile size is 128×128 (pak128). Width is `8 × 128 = 1024 px`; height is `vehicles × 128 px`.
- **One set of images per vehicle** in the source PNG. The build may derive a second set from it (see "Night-lit windows"); never draw a separate loaded/empty sheet.
- Rows in the PNG correspond to vehicles in `family.yaml`, in declaration order. The DAT references tiles via `<basename>.<row>.<col>`.
- Column ordering is the Simutrans 8-direction convention: `0=w, 1=nw, 2=n, 3=ne, 4=e, 5=se, 6=s, 7=sw`.
- Drop any source columns/rows that are not referenced — upstream files often include a 9th column of stacked extras intended for other pak sizes.
- Background transparent color is RGB `(231, 255, 255)`; preserve it when compositing or recoloring. In an RGBA sheet it has alpha 0, and half-transparent pixels are kept (32 steps).
- Some exact RGB values are Simutrans **special colours** (`image_t::rgbtab`): makeobj stores them as player colours, lamps or night-lit windows instead of plain pixels. Avoid them unless intended; notably plain `0x6B6B6B` / `0x9B9B9B` become non-darkening greys (use `0x6B6B6C` etc.). `tools/pak_extract.py` writes extracted specials as their exact rgbtab colour so they round-trip.

### Night-lit windows

Convention: a vehicle's windows light up at night **only while passengers are aboard**.

- Draw all window glass in the lit-at-night specials: `0x4D4D4D` (special 28, dark grey by day, warm yellow at night) for glass, `0x57656F` (special 16) for lighter glass/reflections. Headlights `0xFFFF53` and tail lights `0xFF211D` are always lit and unaffected. Cab and driver glass stays plain (a step off the specials, e.g. `0x4D4D4E`), so a driver's cab stays dark at night. The whole DPO fleet follows this since 2026-10-20; some older VZ buses still draw the windscreen lit.
- Set `windows_lit_when_loaded: true` in `family.yaml` (every family does). The build then copies the sheet as the loaded image (`freightimage`, shown whenever at least one passenger is aboard) and writes a derived `<basename>-unlit.png` for `emptyimage`, where each lit-window special is swapped for a plain colour one step away (`0x4D4D4D` → `0x4D4D4E`, …). The two look identical by day; at night only a loaded vehicle's windows glow.
- Needs Pillow at build time.

### Trains: the new style (`tools/blendrender/`)

**The owner, 1 January 2027: "we'll never do the old style train ever again. We'll make sure all match the 847 scale but take inspiration from CZTR."** Everything in `vehicle-rail/` that is made or changed from now on is a 3D model rendered in Blender, like the RegioFox `vehicle-rail/ceske-drahy/847`, the first one and the pattern, and the RegioShark `844`. CZTR ("Czech realistic replacement") is the OpenTTD set whose look the owner wants: soft light, muted and slightly dirty paint, real roof equipment and running gear, a light ground shadow.

- **Never use the old methods for a train again**: no box renders (`tools/railrender/`), no zone repaints of pak128.CS drawings (`tools/railpaint/`), no ported drawings. Their sections below only explain the sheets that are still there.
- **A request for a train means the new style, without asking.** Also a new livery, an art fix or another operator's copy of a train that is still in the old style: model the train and do all liveries of that family, so that no family mixes the two. One body is one script, with the liveries of every operator that runs it.
- **Other old trains stay until the owner asks for them.** Redoing them all is the plan, the order is theirs. Done so far: every diesel unit and railcar of every operator, with their control cars and trailers (1 January 2027, 46 families; table below). Left: electric and battery units, locomotives, coaches (also the railcar coaches KŽC Bix / Bmx and MBM Blm), the metro and the funicular.
- **Only trains so far.** Later every asset will be redone in this style; until the owner says so, trams, buses, trolleybuses, ships, stations, buildings and signs keep the methods described in their sections.
- CZTR is inspiration, our trains are our own models. Its sets are under CC BY-SA 3.0; converting its sprites (tried on 2027-01-01, it works) would put that licence on our sheets, so only if the owner asks for it.

#### Scale: all match the 847

- Across and up 1 px = 1/3.667 m, for locomotives too (the old ones were drawn 2-3 px taller than coaches; no more).
- Along the track `length` = metres x 11 / 22.2, rounded (`kit.length`): 7.5 m = 4, 14 m = 7, 16.5 m = 8, 19 m = 9, a 22.2 m section of the 847 = 11, 24.5 m = 12, 26.4 m = 13. Metres over the couplers or buffers, for a section of a unit up to the middle of the joint. `sheet.py` refuses a family.yaml that says otherwise, and the model fills its `length` exactly, so joints close.
- Keep the model's real size; never fit it to the old sheet, its outline or its `length`. Every vehicle of a train shares one scale and one rail line. (Fitting each car to our old outline made a double-decker and a single-decker uneven.)
- A train that gets longer may no longer fit a platform: see "Before it ships".

#### Making one

1. **References.** The side drawing on vagonweb.cz for measures (known length over its pixels gives the scale), photographs from Wikimedia Commons: the side, the front, and one from above for the roof. Nothing of them goes into the art. List them in the script. No drawing (844): read windows, doors and seams off several photographs and solve them together, `tools/blendrender/measure/` shows how; the lens is in the photograph's EXIF. Look for photographs of every livery, the old sheets and yaml notes had the Plzeň front wrong.
2. **The model**, one script in `tools/blendrender/` on `railcar.py` (the shared parts of a unit: `hull` with its nose line, `Paint` with windows, doors, lettering and dirt, `buffers`, `plough`, `hoses`, `fan`, `horn`) and `stage.py` (light, camera, materials, `skin` for a body, `prim` for boxes and cylinders, `bogie`, the render loop) and `kit.py` (scale, the paint of each livery, `noise`, `pchip`, `light_roof`; a new livery's colours go there, so that all its trains match). Copy the structure of `lint.py` (half a unit, joint at x = 0, cab at +x) or `m262.py` (a railcar with two cabs): outline from measured points, paint as a function of x, y, z, livery from `LIVERY`, operator from `FAMILY`. A row of equal windows on one photograph gives the whole side to 2-3 cm: fit the projection so that they come out equal, scale by the published length. Don't touch light, camera or scale: they make the trains match. Give it real bogies, underframe and roof equipment; the old coaches have no visible bogies in the diagonal views.
3. **Check the shape by measuring, not by eye**: `sheet.py FAMILY --check DIR` renders it straight from the side and from the places of the photographs. Lay the outline over the drawing, or the model over the photograph from the same camera (the `s14` view of `cd_844.py`). The first 847 nose was up to 0.9 m too low and only that showed it.
4. **Sheets**: an entry in `families.py` (script, metres of every row, lamps, liveries), then `python tools/blendrender/sheet.py [operator/family[/livery]] [--preview DIR] [--jobs N]`. It renders the eight directions in colour and as masks and writes `<livery>.png` and `<livery>@2x.png`, about 15 s a livery. Needs Blender 5 and a Metal GPU.
   - **The graphics card fails without an error** when it is busy: noise, black squares, flat silhouettes (all three came on 1 January 2027, more often with 4 jobs). `sheet.py` looks at every view for it and repeats it; still look at every sheet before it ships.
   - A unit whose joints fall between whole lengths has `lengths` in `families.py` (GTW 17.30 + 4.06 + 17.30 m = 8 + 3 + 8): one scale for the whole unit, each section at its true place. Never squeeze or stretch a short module to a whole length.
   - The old savers refuse to write over a sheet that has an `@2x` twin.
5. **Set as full pixels, never blended**: passengers' glass in the lit special `4D4D4D` (cab glass stays plain), one lamp pixel a lamp (`FFFF53` in front, `FF211D` at the rear), and any thin line that matters, such as the yellow 1st class stripe, drawn about twice its height (owner: blended in it was "less visible than in photos").
6. **A white or light grey roof needs `kit.light_roof`**, or domes and steps in it can't be seen (owner, comparing PID and Plzeň with Najbrt). Strengthening light and shadow in the finished picture was tried instead and only bleached the white.

A livery is only new paint on the same model. Lettering is a hint, not text. A livery or wrap gets its own sheet when one can tell it apart at normal zoom (owner, 1 January 2027); decals, names and small logos don't count.

| Script | Trains |
| --- | --- |
| `cd_847.py`, `cd_844.py` | ČD RegioFox, RegioShark |
| `rs1.py` | Regio-Shuttle RS1: ČD 840, 841, 841.2, 841.3, GWTR 841.2, agilis and Die Länderbahn 650 |
| `m152.py` | M 152.0: 809, 810, 811, 816 and the trailers 010, 011, 012 of ČD, GWTR, KŽC, AŽD, Gepard, Railway Capital |
| `m814.py` | RegioNova: ČD 814.0 + 914, 814.2, GWTR 814.5 |
| `m813.py` | the Zvolen rebuilds: ZSSK 813 + 913, KŽC 813.2 + 913.2 |
| `m84x.py` | ČD 842, 843, 854, 043, 054, 943, 954, KŽC 851 |
| `lint.py` | LINT 41 and 27: Arriva and Leo Express 846, 832, 648 |
| `db628.py` | 628.2: Arriva and GWTR 845 + 945, RegioJet 628.2 |
| `desiro.py` | Desiro 642: Arriva, ČD, DB Regio, Die Länderbahn |
| `gtw.py` | GTW 2/6: ČD and Arriva 848 |
| `regiosprinter.py` | RegioSprinter: GWTR and AŽD 818, Die Länderbahn CZ 654 |
| `db612.py`, `m262.py`, `m131.py` | DB 612, KŽC 830 / 831, MBM M 131.1 |

#### Before it ships

- Keep the object names, so that saves keep their trains; if one must go, `legacy/pak128cs-road-signs/compat.tab` turns the old name into the new.
- Look at it in the fork harness (see "Seeing a stop in the game"; `night 5` for the night): several directions, at the zooms 2/1, 3/2, 1/1 and 1/2, by day, by night with and without passengers, coupled to its neighbours.
- If its `length` changed: load a copy of the owner's newest save with the new pak, let it run and compare `stuck` with the old pak; tell the owner how much longer the trains are.
- Show the owner old and new side by side with a photograph. Say in which zoom a picture was taken: the sharp one shows only when zoomed in.

#### Sheets at double size (`<livery>@2x.png`)

A sheet exactly twice as wide and high beside a vehicle's normal one: the fork shows it when zoomed in, at normal zoom nothing changes (fork `documentation/fork-features/double-size-pictures.md`). `sheet.py` writes it, `build.py` copies it (and its unlit twin) next to the normal sheet and the fork's makeobj adds it to the images by itself; the yaml needs nothing. An older game or the stock one skips it and shows the normal picture, an older makeobj leaves it out without a word, so build with one from 2027.

### Old style: rendered rail sprites (`tools/railrender/`)

*Only for the sheets that are still there. New trains: "Trains: the new style" above. Since 1 January 2027 no diesel unit or railcar comes from here: what this section says about `lint.py`, `db628.py`, `desiro.py`, `gtw.py`, `cd_848.py`, `regiosprinter.py`, `db612.py`, `arriva_lint.py`, `gwtr_rs1.py`, `gwtr_m152.py`, `rj_628.py`, `ops_desiro.py` and `ops_regiosprinter.py` is history, and `mbm_hurvinek.py` draws only the Blm.*

The Leo Express families (`vehicle-rail/leo-express/`) are original art rendered from box models, not painted: `render.py` is an orthographic box raycaster in the pak128 projection, and `railkit.py` calibrates it to native pak128.cs rail art. That calibration covers the front anchor per view (source-sheet pixels before the default rail `image_offset` [0, 4]), body half-width 0.92 carunit, side wall height 10 model px, the ne/sw views drawn 18 % taller, and per-face shading. It fits CD_Bmz241 in all 8 views to within 1 px. Scale is 26.4 m = 13 carunits.

The model scripts are `vectron.py`, `ric.py` (ex-DB IC coaches and the RDC couchette), `flirt.py`, `lint.py` (LINT 41/27 with the livery as a colour table) and `talgo.py`. Regenerate the sheets with `python tools/railrender/leo.py [family …] [--preview DIR]`; change a model and regenerate rather than editing the PNGs.

The RegioJet families (`vehicle-rail/regiojet/`) use the same renderer; `python tools/railrender/regiojet.py [family …] [--preview DIR]` regenerates them. `rjcoach.py` draws every coach type from its vagonWEB side drawing (10 px = 1 m): one window/door list per body (in metres from the front buffer), the roof profile (flat Eurofima, ex-DB with the thin yellow line, Astra, round UIC-X with sloping ends) and small lettering. At 70 px per coach the window rhythm, door type and roof colour are what keeps the types apart, so keep those exact. Vehicle ids are the RJ car codes (A000, Bp200, …). The other scripts are `rj_locos.py`, `rj_pesa.py`, `rj_665.py`, `rj_628.py` (Arriva's `db628.py` geometry), `rj_shunters.py` and `rj_regiopanter.py`. The last one paints the DÚK scheme as a zone dict on the shared RegioPanter body of `tools/railpaint/panter.py`.

The Arriva (`vehicle-rail/arriva/`) and GW Train Regio (`vehicle-rail/gw-train-regio/`) families work the same way with their own drivers, `arriva.py` and `gwtr.py`. They use the models `db628.py` (ex-DB 628.2, shared by both operators), `desiro.py`, `gtw.py`, `arriva_lint.py` (on `lint.py`) and `regiosprinter.py`. The ČD 848 is the same GTW model in Najbrt 2 (`cd_848.py`, the owner's pick of 2026-10-20 over the repainted ZSSK 840 drawing). Where an operator runs the same body as a ČD family, the sheet is a zone-map repaint of the ČD sheet instead, so the two operators share one silhouette: `regiopanter_idpk.py` (ČD 650), `gwtr_rs1.py` (ČD 841.2) and `gwtr_m152.py` (ČD 810 / 814.0). Those scripts read the ČD sheet at run time, so regenerate them after changing it.

The ČD loco-hauled coaches (`vehicle-rail/ceske-drahy/coach_*`, `13ev`, `comfortjet`) come from `cdcoach.py` + the driver `cd_coaches.py`, which also writes their `family.yaml` (`python tools/railrender/cd_coaches.py [family …] [--yaml] [--preview DIR]`; review the yaml diff). Same vagonWEB method as `rjcoach.py` (drawings `popisy/img/CD/<name>-a.gif`), 24.5 m cars as length 12, 26.4–26.9 m as 13, in Najbrt 2 (Najbrt 1 = grey roof, no light line; BD = blue lower body; restaurant / sleeper / couchette cars take the dark window band). The yellow 1st-class line covers only the 1st-class part (`first` spans). Look-alike types keep the real details that differ: window rhythm, plug / folding / honecker doors, AC units vs roof vents, pictograms, and on the ex-ÖBB cars the window frame colour (vagonWEB variants `-br` / `-cr` / `-mr` = white / black / blue frames). Driving trailers (sysel, 13Ev) come as `-front` (cab leading) and `-rear` (cab at the tail), each rendered, not `reverse`d. Their cabs are modelled from horizontal slabs along a nose profile (`sysel_nose_m`, `ev_nose_m`), after the vagonWEB drawings and photos: the Sysel's sky-blue cab with the dark-blue hood and lamp, and the 13Ev's long raked nose. The Sysel head is raked further back than on the drawing so it reads at 1×; the user picked that over the measured version (2026-10-11). Double-deckers use `dd()`. The `railjet`, `interjet` and `comfortjet` families are 1:1 ports of the CZR sets (art frozen in `src/czr_cd_jets.png` in the CZR pak's object order, lifted 4 px, the pak-extract offset; coupling lists, cost, capacity, speed and weight as read from the pak, table `CZR` in `cd_coaches.py`). The ComfortJet adds the Afmpz 880 (the CZR railjet cab car) and the BRmpz 882 (the ARbmpz 892 without the yellow line). Lubak91 drew their glass in plain greys, so `czr_glass.py` recolours the side window band inside its black frame to the lit specials (panes `4D4D4D`, light reflections `57656F`; pillars, door glass, windscreens and gangway glass stay plain), and the cars light up when loaded (2026-12-01).

The ČD locomotives (`vehicle-rail/ceske-drahy/`: 111, 113, 151, 162, 163, 193, 210, 242, 362, 371, 380, 384, 704, 714, 743_2, 750, 750_7, 754, 794, 799, 1216) are rendered the same way, one script per body group, each taking `[family …] [--preview DIR]`: `cd_loco_modern.py` (193/384 on `vectron.py`), `cd_loco_classic.py` (the 1216 Taurus; its `Taurus` class also paints the ÖBB 1116/1216 and PKP EU44 through `taurus.py`), `cd_loco_centrecab.py` (111/113/210), `cd_loco_hood.py` (714, 743.2) and `cd_loco_shunter.py` (704/794/799). Three classes keep TommPa9's hand-drawn pak128.cs sheets because the user preferred them to any render: the 151, 242 and 380 (static sheets, extracted and shifted up 4 px to source coordinates, credited per family). Two body groups are TommPa9's drawings repainted instead, the user's pick over every render (2026-10-10): the Eso / Peršing / Bastard (162, 163, 362, 371) from `tools/railpaint/cd_eso.py` and the Brejlovec (754, 750.7, 750) from `tools/railpaint/cd_brejlovec.py` (see "Old style: painted rail sprites"). All paint comes from `cd_loco_livery.py` (colour slugs and names too): Najbrt 2 on a loco is `LOCO_SKY` upper body, a white stripe at headlight level and sapphire below, lighter than the RAL 5015 on the units, as every loco photo shows.

The Prague metro and the Petřín funicular (`vehicle-rail/dpp/`: 81_71m, m1, lanovka_1985, lanovka_2026 → `VZ-DPPraha-rail.pak`) come from `dpp_metro.py` (`python tools/railrender/dpp_metro.py [family …] [--preview DIR]`). Metro cars (19.2–19.5 m) are length 9, like TommPa9's native Metro_8171M, at coach width (the true 2.71 m section looked skinny next to the natives). Each five-car set is only buildable whole: separate rows for the lead and rear cab cars (length 9, so no `reverse`), and the repeated middle car (4Mt, M1.2) appears twice as `-2` / `-4` on one row. The metro is `electric` like the native one. The funicular cars (length 6) are drawn level, since the engine draws every vehicle level on slopes, and are `battery` vehicles, so the funicular track needs no catenary.

#### Old render style (agreed 2026-09-26, replaced on 2027-01-01)

Box renders lost against the hand-drawn pak128.cs art, and the ČD 362 "Eso" render read as a rounded "Laminatka". The user picked the agreed style over four rounds of variants. `tools/railrender/style.py` holds its rules and constants, and `tools/railrender/src/style_ref_362.png` is the approved 362. No new train follows it any more; the sheets made with it did:

- **Shape before paint.** Take the class's signature shape from photos. A boxy loco gets sharp corners, a vertical front and a flat roof with a hard edge; chamfers, stepped roofs and leaning fronts are only for rounded bodies.
- **Roof edge.** A dark gutter where roof meets body, never a light rim.
- **Livery zones.** Use the photo's proportions; measure them.
- **Signature detail.** Ribbing, louvre bands and roof equipment where the real loco has them. No 1-px side lettering.
- **Pantographs.** Light arms with a dark 2-px head bar.
- **Post-process.** Run `style.polish(img, **style.POLISH)` on every rendered sheet.

At that time, before a rendered family shipped: publish a comparison page for the user to pick from. Show photos, the native or hand-drawn reference, and 2–4 variants at 1× and 3× on grass. Existing sheets were drawn before this style and stay as they are unless the user asks.

The rule then was: where TommPa9 drew the class himself, repaint his drawing rather than render the class. It no longer holds, the next Eso or Brejlovec is a 3D model. On 2026-10-10 the user replaced the ČD Eso and Brejlovec renders with repaints of his sheets ("this is what I expected"); see `handpaint.py` under "Old style: painted rail sprites".

The small and foreign operator families (KŽC, AŽD, Die Länderbahn, DB Regio, ÖBB, ZSSK, MÁV, PKP Intercity, Koleje Dolnośląskie / Śląskie, European Sleeper, …) have one model script each; `ops.py` lists them and regenerates the ones without a main of their own. `coachkit.py` is the shared builder for loco-hauled coaches: length, windows and doors in metres off the vagonWEB side drawings (both sides), bogies, roof type, and the livery as a colour table with horizontal bands, 1-px lines and marks; `ops_coaches.py`, `es_coaches.py`, `zssk_coaches.py` and `mav_pkp_coaches.py` drive it. To give an existing model another operator's livery, write a wrapper (`ops_desiro.py`, `ops_vectron.py`, `ops_regiosprinter.py`, `arriva_lint.py`) instead of editing the shared model, so the other families' sheets stay byte-identical.

The ÖBB railjet (`vehicle-rail/obb/railjet`) is the CZR set (Lubak91) ported 1:1, art frozen in `src/czr_obb_railjet.png`, regenerated by `obb_railjet.py`. Unlike CZR, every car exists both ways round: ids -1..-7 run with the locomotive leading and the Afmpz cab at the tail, ids -R1..-R7 are the set travelling the other way with the Afmpz cab leading. A turned car is its column c + 4 tile moved onto the bounding box of its own column-c tile. This reproduces CZR's hand-drawn reversed ČD Afmpz 890 to 1 px. Its glass is lit by `czr_glass.light_row_strips` before the cars are turned: the band has a red frame and the Bmpz / ARbmpz / Afmpz glass is a dark red-tinted grey, so the band strip is measured on the Bmpvz's 4A4A4A panes and runs of dark low-chroma pixels along it are lit (pillars, the ARbmpz "railjet" logo and the cab glass stay as drawn). The dark glass reads lighter by day than CZR drew it (2026-12-01). Its railjet livery has a train end, so the 1216 has a second object, `1216-rear` (`taurus.py` `TURNED`): the loco turned round, for pushing at the tail of an -R set.

Articulated units are modelled on one u axis and each car's tile keeps only its own pixels. Lettering must read left to right as seen: on the +v side screen-left is the vehicle's rear, on the -v side its front. Locomotives are drawn about 2–3 px taller than coaches, like the natives (ČD 363, 380, ÖBB 1216).

### Old style: painted rail sprites (`tools/railpaint/`)

*Only for the sheets that are still there. New trains: "Trains: the new style" above. Since 1 January 2027 no diesel unit comes from here: `cd_sukafon.py`, `cd_rs1.py`, `cd_84x_85x.py`, `cd_642.py` and `cd_814.py` have no sheets left.*

Every ČD electric unit family (`vehicle-rail/ceske-drahy/`) is painted, not rendered: its sheets are zone-map repaints of upstream pak128.CS / pak128_czr drawings (TommPa9, Sim and others), so they keep the native pak128.cs look and shading. `body.py` builds a per-pixel zone map of one sprite row from row rules in the pure views (ne/sw sides, nw/se ends), and `warp.py` carries it into the diagonal views (each is a sheared copy of a pure view). Every pixel gets a zone, a row offset k and a position u along the car. `paint.py` then recolours zone by zone, multiplying by each pixel's shade factor so the original lighting survives. `palette.py` holds the shared colours: Najbrt, PID, ČD red-cream, IDPK, the battery-unit scheme and JMK.

`panter.py` is the shared RegioPanter body: cars `A` (pantograph cab, cab at the front), `M` (middle) and `B` (cab at the rear), plus `P` in `cd_panter.py` (a B car with A's pantograph, via `panto_xfer.py`). A livery is a dict of zone → colour or callable(ctx). The zone names and the `paint_car` / `sheet` / `geo` API are documented at the top of `panter.py`. To add a scheme on the same silhouette, write one more dict (see the ČD ones in `cd_panter.py`) and add its family to `FAMILIES`. `interpanter.py` recolours the InterPanter class by class; it has only one livery. `cd_panter_yaml.py` generates the Panter `family.yaml` files so they stay uniform.

One module paints each group of families:

| Module | Families |
| --- | --- |
| `cd_sukafon.py` (on the older `zonemap.py` framework) | 809, 810 + 010, 811 + 012 |
| `cd_rs1.py` | 840, 841, 841.2, 841.3 |
| `cd_84x_85x.py` | 842 + 054 / 954, 843 + 043 / 943, 854 |
| `cd_642.py` | 642 Desiro |
| `cd_814.py` | 814.0 + 914, 814.2 trio |
| `cd_471.py` | 471 CityElefant |
| `cd_680.py` | 680 Pendolino |
| `cd_panter.py`, `interpanter.py` (driver `cd_emu.py`) | 440, 640, 640.1, 640.2, 650, 650.2, 690.0, 690.2, 530, 550, 660.0, 660.1 |
| `cd_eso.py` (on `handpaint.py`) | locomotives 162, 163, 362, 371 |
| `cd_brejlovec.py` (on `handpaint.py`) | locomotives 754, 750.7, 750 |
| `ops_eso.py` (on `cd_eso.py`) | RegioJet 162, 362.2; ZSSK 361.1; ŽSR 362 |

The two locomotive painters use `handpaint.py` instead of `body.py` / `warp.py`. It aligns every TommPa9 sheet of the body (21 of the Eso in `src/tommpa9_eso/`, 11 of the Brejlovec in `src/tommpa9_brejlovec/`) column by column against the pure views' row profile and forces the face tops onto exact 2:1 stairs, so each pixel gets a face (side, end, roof, under), an exact row K and a position U. On these sheets `warp.py`'s sheared row map came out a row off in every other diagonal column, which breaks the one-row stripes of a loco this small. A livery is either rules on (face, K), such as Najbrt 2, or the layout of his own sheet in that livery: each of his colours maps to a zone and the zone takes a colour from `palette.py` / `cd_loco_livery.py`. Faces are shaded per view in his palette steps (`FACT`). Every Eso keeps the details of its class's own sheet and gets a dark roof gutter. `ops_eso.py` paints the other operators' locos on the same body: the RegioJet 162 and 362.2 on his CD 162 sheet, with his own "|| REGIOJET" lettering taken pixel for pixel from his RJ 162 (`src/tommpa9_eso_other/`), the ZSSK 361.1 on his ZSSK sheet and the ŽSR 362 (`VZ-ZSR-rail.pak`) on his ŽSR sheet. Every Brejlovec gets the 754's details redrawn: louvre panels behind cab 1, six portholes, a small louvre before cab 2, the radiator grille raised a pixel above the roof and goggle frames wrapping round the cab corners. The 750.7 gets one wide windscreen.

Regenerate everything with `python tools/railpaint/cd.py [family …] [--preview DIR]`, or one group with its module (`python tools/railpaint/cd_814.py [--preview DIR]`, `cd_emu.py [family …] [--yaml]` for the Panters). `cd.py` runs each painter in its own process, because `paint.py` caches shading per body name. A clean run leaves `git status` unchanged. Change the painters and regenerate rather than editing the PNGs. The upstream bases are frozen in `tools/railpaint/src/` in **source coordinates**. Sprites extracted from compiled paks with `tools/pak_extract.py` usually sit **4 px lower**, because makeobj already applied the rail `image_offset` [0, 4]. Check the wheel line against the rule below, and shift such a base up 4 px before painting on it, or the vehicle will ride 4 px low. All ČD rail sheets have their wheels at y = 93 in the ne/sw views.

### Rendered bus sprites (`tools/busrender/`)

The DPMHK Hradec Králové families (`vehicle-bus/dpmhk/`, `vehicle-trolleybus/dpmhk/`) are rendered, not painted: `render.py` is the orthographic box raycaster in the pak128 road projection (1.5 px/m across, 4 px/m up; the same one the Prague/Brno SOR NS renders used) and `dpmhk.py` holds one parametric body model (SOR NS, SOR NB, Iveco Urbanway, SOR EBN), the DPMHK liveries as texture rules, trolley poles aimed at the pak128.cs wire of the own lane, and the per-view lane origins (a bare 12 m box on the median footprint of native 12 m buses). Single vehicles are drawn at real length; articulated sections at 4/3 m per carunit with the (4 − L/2) shift, joints at the real positions. Livery bands are whole multiples of 0.25 m, i.e. whole pixel rows in every view. Regenerate with `python tools/busrender/dpmhk.py [family …] [--preview DIR]`; change the model and regenerate rather than editing the PNGs.

The Iveco Streetway 12M / 18M has its own `dpmhk.py` body (`SW12` / `SW18`, faces `sw`), similar to the Urbanway but not the same (owner, 2026-10-28), after 38 photos of DPP, Havířov, Karviná and the Pardubice demonstrator: the sill at 1.35 m with the black band up to the roof edge, the off-side black sweep down to the front corner and the rear louvre grille (`sw_side`), the all-black arched windscreen over a black lamp strip, the black upper rear with the window on the right and the grille on the left, white rear corner pillars, the dark roof box over the rear on the diesels. Drivers paint its faces through `sw_paint(role, t)`. The DPP / Praha cars come from praha.py (PID grey-red), Pardubice and Krnov from sor_town.py, Havířov and Karviná from odis_town.py (`sw_rows`, the sor_town palettes).

The Temsa Avenue Electron (Škoda E'City 36BB, Škoda 36Tr) has its own `dpmhk.py` body `TM12` (faces `tm`), the owner's pick A of 2026-10-28. It replaced three drawings that differed. The body has a full-length light roof band (`TM_FAIR`), the black dome over the cab (`tm_cap`, palette role `cap`), axles and doors from busphoto 660439, and the E'City's folded pantograph (`TM_PANTO`). praha.py renders the DPP E'City and 36Tr, sor_town.py the MDPO (`mdpo_tm`) and DPO (`dpo_tm`) 36Tr; their colours are checked against transphoto.org photos.

The SOR city bodies take the common SOR base too (owner, 2026-10-24). These are the specs with `sor=True`: NS, NB, EBN, the Praha NC 18, the DPO EBN 10,5 and the Škoda 30Tr–33Tr built on them. `dpmhk.SOR_SHAPE` (`low`, or `orig` for the bodies before) starts the body one pixel row higher (`SKIRT`), so the bus stands on its wheels, and runs the black window band to the roof edge. Paint that marks the bottom of the body (skirt strips, door steps) is laid from `ZB`, the body's lowest point, not from `Z0`. On fronts and rears the bottom holds face-only parts (bumpers, aprons, lamps), so `Veh.face_split` paints the face below that height plus `SKIRT` as it was one row lower, and the row above it (plain panel, mask or windscreen) is the one given up. It is set per class and face: dpmhk NB / EBN fronts and NS / NB rears, praha NS / NB fronts, khk_town EBN, sor_town fronts. Livery bands that wrap round from the sides keep their heights (odis_town, the DPO EBN 10,5, the Prague red rear band).

Every SOR body on the base except the NB has its window line one pixel row higher (`dpmhk.WINRISE` 0.25 m, the owner's pick B for the towns, 2026-10-24), so one body has one window line in every pak. On 2026-10-28 it went from the town and DPP bodies to all of them, so a Prague TNS trolleybus lines up with the NS bus beside it. A spec's `winrise` overrides it. The NB 12 / NB 18 bodies (`nb=True`, the 30Tr / 31Tr / TNB too) have their own roof, `dpmhk.NB_SHAPE`. The owner picked `bold` on 2026-10-28, because the plain box (`box`) read like an Urbanway. Both roof ends are rounded off in two steps: the top row stops 0.8 m short of the front and rear, and the row under it 0.3 m. The outer roof strip is a shade darker, so the roof edge reads rounded. The NB keeps its own low window line (`winrise` 0) with the black band up to the roof edge, the owner's window line B of 2026-10-28: with the raised sill and a roof-coloured top row it had two rows less glass than VTPsim's NB and the real bus. A livery with a roof-edge colour of its own (sor_town `roofedge`, the DPO TNB) keeps it on the top row of the side. The 2-2-2 NB 12 (DPMB, Chrudim) is `NB12_3D`, the DPP layout without its third door. On the front the windscreen runs up over the lower step and the destination display sits on the recessed middle step, as the glass curves up into the dome on the real bus. Each ledge takes the colour of the end face above it. Roof boxes start behind the rounded ends. At the rear the side glazing stops at a body-colour corner panel (`NB_CORNER`, 0.55 m) and the rear face is body colour round the inset rear window with rounded corners (`nb_rear_glass`), as on DPP 6608 and VTPsim's NB; a livery whose rear is black (`nb_corner` None) keeps the band round the corner. `dome` (one step) and `shoulder` (one step plus the edge) stay selectable.

Every SOR NS / NB / NBG / EBN town family and the trolleybuses on those bodies come from `tools/busrender/sor_town.py`: Kladno, Most, DPMB, DPMO, MDPO, Frýdek-Místek, Havířov, Krnov, Třinec, Trutnov, Chrudim (`iredo/sor_nb_12`), Hranice, Nový Jičín, Přerov, the DPO TNB 12, and since 2026-10-28 the DPMB 31Tr / 32Tr and DPMP 30Tr / 32Tr (VTPsim's hand art before), so every SOR trolleybus is drawn on the body of its bus. It also paints the Iveco Urbanway 12M / 10,5M / 18M and Irisbus Citelis 12M / 18M (their own `dpmhk.py` body `CIT12_` / `CIT18_`, faces `cit`: the lower roof with a white rim over the band, the framed flat windscreen with the teardrop headlamps, the body-colour panel behind the rear door, the off-side louvres, the full-width rear window; Havířov's through odis_town `town_rows`) town fleets (DPMB, Mladá Boleslav, Pardubice, Kladno, Opava, Frýdek-Místek, Tábor, Třinec) on the `dpmhk.py` Urbanway body (axles as published since 2026-10-28: 12M 2.71 / 8.83 m, 18M 17.91 m with 2.71 / 8.065 / 14.74 m and the joint at 9.90 m), faces `uw1` / `uw2` and rear `uw` in the palette (`<town>_uw`), since 2026-10-28 instead of Lubak91's sheets (owner: one drawing per bus type). The IREDO copy (pk_town.py), the ODIS 10,5M (odis.py) and the Havířov, Karviná and Orlová Urbanways (odis_town.py `UW_SRC`) are built from those renders. It paints the `dpmhk.py` bodies from one palette per town (`TOWNS`: body, roof, lower body, skirt, front and rear colours, decals). The town liveries need the raised window line (`dpmhk.WINRISE`): without it their lower bands came out too thin. The windscreen and the driver's window are plain glass, dark at night. Articulated sections follow the bodies: NS 18 and NB 18 8 + 6 carunits. The yamls are hand-written. Run `python tools/busrender/sor_town.py [family …] [--preview DIR]`.

The RegioJet coach buses (`vehicle-bus/regiojet/`) come from `tools/busrender/rj_buses.py`. It uses its own vectorised copy of the DP Ostrava bus raycaster (`rj_vrender.py`), with the models in `rj_busmodels.py` and lane placement in `rj_lane.py`. The long coaches are drawn about 1.08 × their real length, like the native Citywide 15 and the upstream Irizar. The per-view shift is measured on a plain box of the model's footprint and then applied to the model, so a longer body extends along the lane and never sideways.

The DP Ostrava buses and trolleybuses are all generated:

- **Solaris family.** The Urbino 10/12/15/18 III (12 / 18 also CNG) and IV, 26Tr, 27Tr and Trollino 12/15/18 (`vehicle-bus/dpo/`, `vehicle-trolleybus/dpo/`) come from `tools/busrender/dpo_solaris.py`, one parametric model on the `dpmhk.py` renderer. It places every vehicle itself by the section rule. Usage: `[family …] [--preview DIR] [--opt key=value]`; `--variants DIR` writes the look options without touching `sprites/`. The defaults are the owner's pick of 2026-10-20; the B options (subtle IV cap, subtle III dome, lighter fairing tops, blue Trollino roof) stay available through `--opt`.
- **All the others** come from `python tools/busrender/dpo_other.py [family …] [--preview DIR] [--variant ekova=B|ebn=B]`.
  - The Ekova Electron 12 and the SOR EBN 10.5 are rendered as subclasses of the `dpmhk.py` body (`dpo_other_bodies.py`); variant A of each ships.
  - The Dekstra LE 37 and the Rošero First are VTPsim's LE 37 art from the Prague package, repainted zone by zone in DPO turquoise (`dpo_other_rebase.py`).
  - The Urbis DD and 21Tr are patched (`dpo_other_patch.py`) from frozen copies in `tools/busrender/src/dpo/`, so a run is byte-identical.
  - The SOR TNB 12 comes from `sor_town.py` (above).
  - A box frame fitted to each frozen sheet gives the side faces their u/z coordinates. The trolley poles are re-drawn in their photographed colours and aimed at the `dpmhk.py` wires, which match the pak128.cs `elec_trolleybus_plain_2000` wire in the straight views.

`tools/busrender/dpo_lane.py` moves a sheet along the road only (no sideways move, so poles stay on the wire) to the native 12 m position by the length rule. It and `odis_town.port_native` measure against VTPsim's native-placed DPP NB 12, frozen in `tools/busrender/src/sor_nb_12-lane-ref.png`. Both generators apply that position themselves, so `dpo_lane.py --dry-run` reports every DPO sheet "ok". Turquoise sheets use `tools/tramrender/dpo_palette.py`: body `00ADD6`, roof `44C1E4`, plain cab glass.

### Rendered tram sprites (`tools/tramrender/`)

The DPO Škoda 39T (`vehicle-tram/dpo/39t_forcitysmart`) comes from `dpo_39t.py`. It is a parameter set for `fieldtram.py`, the two-section one-way tram model, which draws on `fieldrender.py`, an implicit-surface raymarcher in the rail projection of `tools/railrender/render.py`. A solid is a field function, so a nose rounded in plan, a raked windscreen and a curved roof shoulder are one expression each, where the box renderers stack bricks. One ray per pixel centre keeps edges and livery bands crisp. `flat=True` paints every side in one colour in every view, with `top_steps` steps on the shoulder, like the native DPO trams. Regenerate with `python tools/tramrender/dpo_39t.py [--variant NAME] [--out PNG]`.

Every section is drawn complete, the way the native trams are. The engine's draw order covers the hidden end of a section. Cutting each tile to the pixels its section owns in a straight consist would leave a notch on curves. Each section's front sits on the front anchor of the native DPO trams, so any section lengths close at the joints (check with `consist_preview.py`).

The DPO Tango NF2 comes from `dpo_tango.py`, another parameter set for `fieldtram.py` (9 + 8, after the Stadler type sketch). Its `--variant` keeps the roof options; `soft` ships (the owner's pick of 2026-10-20). That is slate equipment between the fairings plus the AC box over the cab.

`dpo_palette.py` holds the DPO turquoise scheme chosen on 2026-10-18 for every DPO vehicle: body `00ADD6` (Pantone 312 C), roof `44C1E4` (the same paint lit from above, lighter on photos), flat sides with one shoulder step.

`tramkit.py` and `dpo_trio.py` edit existing tram sheets in place (roof boxes, ASCII pixel patches). The DPO KT8D5R.N1, T3 (drawn as the T3R.P that runs today), T3SUCS (the classic look, kept as its own object) and T6A5 are TommPa9's / Lubak91's drawings patched by `dpo_tatra.py`. It handles the single-arm pantograph, the KT8's saloon rear end, lamps and plain cab glass, and paints the turquoise KT8 from a zone map. Its AC pods (owner-approved 2026-10-20) can be left out with `--no-ac`. `dpo_astra.py` does the Astra and the Trio. All of them start from bases frozen in `src/dpo/`. The DPO Varios (`variolf`, `variolf2`, `variolf2_plus`, `variolf3`, `variolf3_s2`) are TommPa9's drawings painted by `dpo_vario.py`: one per-pixel zone map of the shared Pelikán module, built from his blue-yellow sheets frozen in `src/dpo_vario/`, paints every livery. A colour map of one livery into another loses lines; paint from the zones instead.

### Prague and Brno packages for other operators (`vehicle-bus/praha/`, `vehicle-bus/brno/`, `vehicle-water/praha/`)

City vehicles of operators other than the city's transit company go into one package per city, not one per operator: agency `Praha` builds `VZ-Praha-bus.pak` and `VZ-Praha-water.pak`, and agency `Brno` builds `VZ-Brno-bus.pak`. `VZ-DPPraha-*` and `VZ-DPBrno-*` stay the transit company's own fleet, and the regional PID lines have their own package (next section). There is one object per type × livery, shared by every operator that runs it. The operator is never in `name=`; it appears only in the livery display name, e.g. `name_en: "PID red-blue-white · Arriva City, ABOUT ME"`.

The scope is the vehicles seen on city lines (Prague 100–299 and the 900s), in every real livery, as agreed with the Prague and Brno timetable sessions. Advert wraps get no object, except the standing Fashion Arena livery of line 238. The PID schemes are operator-independent: `pidsedocervena` (grey with red columns, 2021+) and `pidcervenomodrobila` (the older red-blue-white) must read the same as on the DPP families.

Sheets that are repaints of upstream or VZ art are kept as PNGs, like the DPP repaints. The rendered ones regenerate with `python tools/busrender/<driver>.py [family …] [--preview DIR]`:

- `praha.py` holds the PID liveries on the `dpmhk.py` bodies: SOR NS 12 / NS 18 / NC 18, the Urbanway 12M, the DPP NS 18, the DPP Urbanway 18M Hybrid (8 + 6) and the Brno Urbanway. It also draws the DPP SOR NB 12 / NB 18, ENS 12 and TNS 12 / TNS 18 and the Praha NB 12 on the same bodies.
- `praha_man.py` draws MAN Lion's City 12C (and EfficientHybrid), L (14.7 m, length 10), NL 293 / NL 283 (old generation) and Lion's Intercity LE 12.
- `praha_small.py` draws BMC Neocity 8.5, BMC Procity 10.6, TEMSA MD9 LE and the Erduman Sprinter 519. `length` follows the DPP scale: 12 m = 8, about 9.5 m = 7, about 9 m = 6, 7.5 m = 5.
- `dpp_coaches.py` (on the RegioJet coach modules) draws DPP's Crossway PRO 10.8M / 12M and the Tourismo RHD / 15 RHD (length 10). The Crossway PROs follow `iredo_models.SHAPE` like the regional Crossways.
- `sor_city.py` draws the SORs outside the IREDO / PID / ODIS drivers on the common SOR base (`iredo_models.SHAPE`): the Praha CN 9,5 and ICN 9,5, the DPP and DPMB ICN 9,5, the Brno CN 12 (IDS JMK) and the BN / BNG city SORs of Praha, DPP, DPMP, Studénka, Krnov and Frýdek-Místek. The owner asked on 2026-10-24 for every SOR to move onto that base, body by body. The families' yamls are hand-written. The BN bodies (`iredo_models.SorBN12`, `SorBN12R`, `SorBNG12`, `SorBN105`, `SorBN95`, `SorBN95R`, `SorBN85`) are the CN body with city doors: a double centre door just ahead of the rear axle, the step behind it, sometimes a rear door. The Orlová and Nový Jičín BN (odis_town.py), the Trutnov BN 8,5 (khk_town.py) and the IREDO BN 8,5 (pk_town.py) render on them too.
- `praha_busair.py` draws BusAir's bus (Dinarica's private airport line hl. n. – Hradčanská – Letiště, from 26 Oct 2026, outside PID): the first-generation MAN Lion's Regio 12.25 m (doors 1-0-0) on the `iredo_coachmodels.py` coach body, in Dinarica's plain red. The pink BusAir graphic Dinarica published is announced for later and is drawn on other bodies, so it has no object yet.
- `praha_ikea.py` paints the IKEA line's only bus (IKEA 2, Černý Most – IKEA Černý Most; Arriva Střední Čechy 9501, Conecto LF II): IKEA's forest wrap on the side faces of VTPsim's white Conecto LF. The window glass keeps the lit specials. Like Fashion Arena, it is a standing shopping-shuttle livery, not an advert wrap.

The PID ferries (Naomi type for P1 / P5 / P6, Kazi type Baba for P2, Holka 2 for P4) come from `python tools/shiprender/praha_ferries.py [family …] [--preview DIR]` (models in `boatkit.py`). They sit on the water lane of the native small ferries (`fitlane.py` re-derives it from `src/`), with `image_offset: [0, 0]` and `length: 8`. Only the Naomi and Kazi wheelhouse glass lights up.

### PID regional lines (`vehicle-bus/pid/`)

Agency `PID` builds `VZ-PID-bus.pak` with the buses of the suburban and regional PID contracts (35 areas from 12/2024, 13 operators, about 1,530 buses; October 2026 rosters). It holds only the type × livery combinations that `VZ-Praha` / `VZ-DPPraha` don't already have, because the regional lines use those city objects as they are. 92 % of the fleet wears the PID 2021 grey-red, 6 % the old trikolóra. Since 2026-11-03 everything that runs in the real PID gets modelled (owner: "if something exists in the real PID, it should be modeled"): an operator's own scheme gets its object too (e.g. `arrivacitycervena`, ARRIVA CITY's red SOR CN 8,5), and so does a non-commercial special scheme (DPP's "90 let trolejbusů" on the NB 18 and the 36Tr). Advert wraps, full or rear-only, still get no object (owner, 2026-11-03): the bus takes its base paint's object. A graphic on many buses of several operators (the VDV chevrons) is a livery, not a wrap.

`tools/busrender/pid.py` paints the IREDO coach-pipeline bodies (and the odis.py CNG roofs) with two liveries:
- `pidsedocervena`: grey body, a black glazing band up to the roof edge, and a red column behind the front axle and one over the rear axle (body `PID_COLS` overrides). Each column covers the lower body and the cant and crosses the roof as a band. A red block sits on the vehicle's left of the lower front and rear.
- `pidcervenomodrobila`: blue roof and cant, white band, red lower body.

The colours are those of praha.py "A" / "B". The articulated types come from two more models:
- `praha_man.py`'s `Artic` mixin draws the MAN Lion's City 18C (on the 12C body), the Lion's City G (on the NL 293 body) and the Mercedes-Benz Citaro C2 GÜ (`CitaroC2`, a Citaro face on the NewGen box). Positions are given in real metres and mapped onto the drawn sections (7 + 6 carunits of `MPU` m). Each section is placed by the section rule and has its own bellows half (`build_artic_rows`).
- `praha_man.LionsCity10E` is the 12C body shortened to 10.575 m with the battery roof. `build_row_rule` places a single-section body by the section rule instead of centring it.
- `pid.PSolaris` is a subclass of `dpo_solaris.Solaris` that paints the DPO Urbino 18 III / IV models in both PID liveries ("pa" / "pb"). The DPO sheets stay untouched.

Run `python tools/busrender/pid.py [family …] [--yaml] [--preview DIR]`. Still to come (TODO): the one-off bodies the repo doesn't have.

### Neighbouring regions on PID lines (`vehicle-bus/idol/`, `vehicle-bus/jikord/`, `vehicle-bus/duk/`)

Some buses on the Středočeský PID lines belong to operators of the neighbouring regions and wear their region's or their own paint. They go into one pak per region (owner, 2026-11-02): agency `IDOL` → `VZ-IDOL-bus` (Liberecký kraj, white with the red IDOL logos, and ČSAD Liberec's light-green Stratos), `JIKORD` → `VZ-JIKORD-bus` (Jihočeský kraj: the IDESKA petrol green and the older ČSAD AUTOBUSY ČB white "busem"), `DUK` → `VZ-DUK-bus` (Ústecký kraj, DÚK green; since 2026-12-28 also the kraj's own fleet after the list of the Ústecký timetable session: the Crossway LE LINE 12M, 13M and 14,5M, SOR CN 12, Rošero First and Dekstra LE 37) and `VDV` → `VZ-VDV-bus` (Kraj Vysočina: the VDV white with green chevrons, line 401, and since 2026-11-23 the Crossway LE LINE 12M of VDV line 250 Pelhřimov – Humpolec – Havlíčkův Brod; also the Kraj Vysočina operators' own paint, such as ICOM transport's white-blue Setra S 415 LE business of line 350410 Pelhřimov – Praha, Roztyly, since 2026-11-30; since 2026-12-28 also its S 510 LE, S 515 LE and S 518 LE and TRADO-BUS's pale green S 418 LE with the violet-blue roof, after the list of the Vysočina timetable session). A plain white bus uses the existing white object (VZ-IREDO / VZ-DPPraha), and a PID grey-red one uses the VZ-PID object. `tools/busrender/regions.py [family …] [--yaml] [--preview DIR]` renders them on the iredo_models / iredo_coachmodels bodies, and adds the Crossway LINE 10,8M, Evadys 13M, Intouro III L and Otokar Vectio U LE bodies. The white JIKORD Erduman Sprinter comes from `praha_small.py` (`SPRINTER_W`). The scope is what the PID live map showed on 2026-11-02, with each paint checked on seznam-autobusu.cz (widened on 2026-11-03 to every paint the register gives for those buses). Midibus and Scania types the box models lack are VTPsim sheets repainted zone by zone (`odis_town.repaint`). Since 2026-12-22 it also draws the white touring coaches of a Bruntál operator's long-distance line (Magelys PRO, Lion's Coach L); they are in `VZ-ODIS-bus`, the pak of the operator's kraj. Town lines of Kraj Vysočina get an `MHD<Town>` pak of their own: `MHDPelhrimov` → `VZ-MHDPelhrimov-bus` holds ICOM transport's Isuzu NOVO Citi Life in ICOM's violet-blue with the white fade (photos vhdfoto 41661–41670, 43532). It is the DPMP NovoCiti sheet repainted by `tools/busrender/khk_small.py` (`RIcom`), like the Říčany car.

### Jihomoravský kraj (`vehicle-bus/idsjmk/`, `vehicle-bus/mhd-znojmo/`, `vehicle-bus/mhd-vyskov/`)

Agency `IDSJMK` builds `VZ-IDSJMK-bus.pak` with the kraj's regional buses, `MHDZnojmo` and `MHDVyskov` the town buses of Znojmo and Vyškov. As in IREDO there is one object per type × paint and the operator appears only in the livery display name. The scope is the 669 buses recorded on the seven Jihomoravský timetable sheets in December 2026 (inventory of the timetable session, 2026-12-22). `VZ-Brno-bus` keeps its SOR CN 12 and Crossway LE CITY 12M in the IDS JMK scheme; the regional lines use those two objects, so they have no copy here.

`tools/busrender/idsjmk.py [family …] [--yaml] [--preview DIR] [--jobs N]` builds everything; a run takes seconds and is byte-identical. `fam(like=…)` names the existing family of the same type whose figures it copies, so swapping a stand-in for the new object changes no capacity or speed.

- **IDS JMK paint** (`IdsJmk`): red roof, black glazing, a white band, the metallic grey lower body and bumpers, green LED displays. The roof is red all over on the SORs, Crossways and Setras (photos of 2BN 8515, 2BS 7071). The MANs have only a red strip along the roof edge under a light roof. The SOR CN wears a dark belt line between white and grey; the SOR ICN has the belt line across the white and grey only at the skirt. `sor_city.py` and `crossway_town.py` paint the two Brno buses from the same class or colours.
- **Operators' paints**: BORS, ZDS Psota, ADOSA, ČSAD Tišnov, ČSAD Kyjov, DOPAZ, SEBUS, BDS, Tourbus, VYDOSbus and MHD Znojmo, each read off photos named in the livery docstrings. Where no photo was seen (SOR NSG 12, SOR BN 8,5, a few single buses) the family note says so.
- **Bodies of its own**: `CrosswayLECity13`, `ScaniaCitywide2LF115`, `SorCG12`, `ScaniaInterlink147`, `LionsRegioL`, and on `praha_man.py` the `JmkMan` mixin, `JLionsCityLE` (EL 293) and `CitaroO530`.
- **Coaches of the long-distance lines** (`tools/busrender/jmk_coaches.py`, listed and built by `idsjmk.py`): a coach goes into the pak of its operator's kraj, like the ones in `VZ-ODIS` and `VZ-VDV`. That added agencies `IDSOK` (Olomoucký kraj: Arriva's Irizar i6S and the Arriva Express Lion's Coach L, RETROBUS's Magelys PRO 12,8M and Evadys H 12M) and `IDZK` (Zlínský kraj: Z-Group's Evadys 13M, Tourismo RH and Setra S 415 GT-HD, BOBOSPED's Lion's Coach and Lion's Coach L, Tourliner and Jetliner C); STUDENT AGENCY's Sprinter Tourer is in `VZ-RegioJet-bus`. The Lion's Coach L and the Magelys PRO are one body for all paks (`regions.LionsCoachL`, `regions.MagelysPro`). `Van` draws factory vans in one paint. The family notes say where no photo was seen (Futura, Tourliner, Peugeot Expert) and which engine powers are assumed.
- **Single buses of the Pardubický sheets** (`tools/busrender/pak_coaches.py`, listed and built by `idsjmk.py`, 2026-12-22): the Axer in the French Transisère paint, Setra S 415 H and S 416 GT-HD/2, a white Lion's Intercity LE 12 (all `VZ-IREDO`), and the RegioJet Setra S 531 DT in one metallic colour (`s531dt`) for REGABUS and Katev (`VZ-Praha`). The bus register was closed that evening, so some paints are by its words only; the family notes say which. When it opened again: the Setra S 417 UL of CAR-TOUR, the white Crossway LE LINE 12M with the grey skirt (`bilosediva`), and in `VZ-IDZK` the blue Lion's Coach L and the beige Jetliner C. Since 2026-12-28 also the Setra ComfortClass 500 (S 515 HD, S 516 HD/3, S 517 HD in `VZ-IREDO`) for TAD, P-transport and in plain white, after photographs, and the Setra S 431 DT (`VZ-Praha`) in black and grey on the S 531 DT's body, by words only.
- **ČD Bus** (`vehicle-bus/cd-bus/`, agency `CDBus` → `VZ-CDBus-bus.pak`, also built by `idsjmk.py`): its replacement services run in every kraj, so it has one pak instead of copies. `CdBus` is the VYDOS light-blue ribbon with ČDBus lettering, on the Irisbus Crossway LE 12M / 12,8M and the SOR C 12.
- **Olomoucký kraj** (`vehicle-bus/idsok/`, `mhd-zabreh/`, one bus of `mhd-hranice/`; request of the Olomoucký timetable session, 2026-12-22): only the types and paints no other pak has. Most of the kraj's buses are plain white and use the existing white objects (owner's rule of 2026-11-02), even where that object sits in another kraj's pak. `Olympia` is the shopping centre's shuttle paint, with a film over the side windows that never lights up.
- **FlixBus** (`vehicle-bus/flixbus/` → `VZ-FlixBus-bus.pak`): one pak for the brand, whichever partner runs the coach.
- **Repaints** (`sheet`, `area`, `fill`): the Conecto, Citywide LF, Citywide Suburban, Rošero and NovoCiti. `area` paints by height on the fitted box, which gives unbroken lines where following the window edge does not.

### Zlínský kraj (`vehicle-bus/idzk/`, `mhd-vsetin/`, `mhd-valasske-mezirici/`, `mhd-uherske-hradiste/`, `mhd-kromeriz/`)

Built by `idsjmk.py` like the other Moravian krajs (orders of the Zlínský timetable session, 2026-12-22); the paints are in `tools/busrender/zlk.py`, each read off the photo named by its /vuz/ number.

- Regional, `VZ-IDZK`: TQM yellow with the red and blue stripe (`Tqm`), Z-Group's plain green, KRODOS BUS, RVS and the kraj's own livery `idzk` (violet roof, combs of navy strokes). White, Transdev and 3ČSAD buses use the objects of the other krajs.
- Town paks: `MHDVsetin` (one object for the four folk-song wraps), `MHDValasskeMezirici` (red with VALMEZ across the windows, a pixel font drawn one letter pixel to a screen pixel: `FONT5`, `FONT3` on the 9 m Neocity), `MHDUherskeHradiste` ("Poulička" red on the praha_man.py bodies, mixin `Poulicka`), `MHDKromeriz` (white over red, on the MANs with the black glazing down to a white line over the wheels, mixin `KromerizMan`; a bus under an advert gets its own paint: the MANs the town livery, the Volvo 7900 hybrids the STIB grey-copper they came in, body `Volvo7900H`).

### DSZO Zlín - Otrokovice (`vehicle-bus/dszo/`, `vehicle-trolleybus/dszo/`)

Agency `DSZO` builds `VZ-DSZO-bus.pak` and `VZ-DSZO-trolleybus.pak`: every type recorded on its duties in December 2026 (Zlínský timetable session), in the one livery `dszozlutomodra`. Adverts get no object, so the 25Tr and the 35Tr, which all carried one that autumn, wear their own paint of earlier photos.

- The palettes `dszo_ns`, `dszo_tns`, `dszo_nb`, `dszo_uw` are in `sor_town.py`, `dszo_sol` / `dszo_sol18` in `solaris_town.py`, `t-dszo` in `crossway_town.py`; the Rošero is a repaint in `idsjmk.py`. The yellow, roof and blue are the same three colours in all four files.
- Bodies made for it: the Citelis 10,5M (`CIT105`) and the Škoda trolleybuses on the Citelis and Urbanway bodies, 24Tr, 25Tr and 35Tr (`CIT24TR`, `CIT25TR`, `UW35TR`).
- Battery trolleybuses (30Tr, 32Tr, 33Tr, 35Tr) are `engine_type: battery`, the 24Tr with its diesel generator `diesel`, so they may leave the wire.
- No photo of the rear of the SOR NS types was seen; it follows the other DSZO rears.

### PMDP Plzeň (`vehicle-bus/pmdp/`, `vehicle-trolleybus/pmdp/`)

`VZ-PMDP-bus.pak` and `VZ-PMDP-trolleybus.pak`, made on 2026-12-22 from the two lists of the September peak sheets (`pak_request.md` of plzen-bus and plzen-trolleybus). All on existing bodies: the palettes `pmdp_nb`, `pmdp_ns`, `pmdp_cit` are in `sor_town.py`, `pmdp_26tr`, `pmdp_27tr`, `pmdp_nu`, `pmdp_u3`, `pmdp_u4` in `solaris_town.py`.

- Buses are red-white, the SOR NS red-black-white; trolleybuses white over dark green, on the Urbino IV body (26TrNU, 27TrNU) lime with dark green arches.
- Cars with a traction battery are `engine_type: battery` (26TrNU, 27TrNU and the second object `26Tr-Bat` for 565-582); the others need the wire.
- **Not seen on a photo**: a red-white Urbino 18, the NS 18, the battery boxes of the 26Tr. The midibuses (NOVO Citi Life 643, 644, 658 and Rošero First 634, 635) are repaints in `idsjmk.py`, red-white by the register's words only.

### Plzeňský kraj (`vehicle-bus/idpk/`)

Agency `IDPK` builds `VZ-IDPK-bus.pak` with the kraj's regional buses, all of ARRIVA and all in one paint since June 2020 (`plzenskykraj`; order of the Plzeň timetable session, 2026-12-28; about 355 buses). `idsjmk.py` lists and builds them, the paint is in `tools/busrender/plk.py`, read off four press photographs: `PlzenKraj` for the box bodies, `man()` for the MAN EL 293, `RPlzen` for VTPsim's Dekstra and Rošero sheets.

- `YellowDoor` paints the lower leaves of every door but the front one, `SetraCap` the white cap over a Setra's windscreen. The Setra S 416 LE business (`SetraS416LE`) is the S 415 body with a longer wheelbase.
- No photo was seen of the Rošero First and the Setra S 518 LE; their paint is assumed. The single Sprinter 316 has no object: body and seats are unknown.

### Karlovarský kraj (`vehicle-bus/idok/`)

Agency `IDOK` builds `VZ-IDOK-bus.pak` with the kraj's white buses (orders of the Karlovarský timetable session, 2026-12-28), one paint `karlovarskykraj`: white all over, on every side the kraj's sign (a V of a narrow blue and a taller red wedge with two dark lines of words) and the IDOK sign. The kraj's own since January 2024: `Rosero_First_CNG` (109) and `SOR_ICNG_10_5` (61); DPKV's bigger ones since January 2025: `Crossway_LE_Line_14_5M`, `Crossway_LE_Line_12M` (both with the Iveco face of 2024) and `SOR_ICN_12_3` (by words, no photo seen). `idsjmk.py` lists and builds them, the paint is in `tools/busrender/kvkraj.py`.

The towns are in `more_towns.py`: `DPKarlovyVary` (`vehicle-bus/dpkv/`, blue below, white above, patches of green and turquoise triangles; Urbanway 12M CNG, 18M, 18M CNG, SOR NSG 12 and, from `crossway_town.py`, the Crossway LE CITY 12M NP), `DPCheb` (white, the red cross with CH), `MHDSokolov` (MAN Lion's City 12C, white with a light blue stripe and the towns' arms) and `MDMarianskeLazne` (Škoda 30Tr, yellow all over).

### Jihočeský kraj (`vehicle-bus/dpmcb/`, `vehicle-trolleybus/dpmcb/`, `mhd-jindrichuv-hradec/`, `mhd-pisek/`, `jikord/`)

Made on 2026-12-28 after the vehicle list of the Jihočeský timetable session (`JHC/2026-12-28/fleets.md`); the paints are in `tools/busrender/jhkraj.py`, the photographs named at each.

- `DPCeskeBudejovice`: red all over, the 33Tr, Urbanways and MANs of 2025-26 a step darker; listed in `more_towns.py`. Trolleybuses 33Tr, 27Tr, `27Tr_battery`, 25Tr; eleven buses, among them the Škoda 29BB (`29bb`, the Urbino 8,9 LE as an electric midibus), whose power and price are assumed. The 25Tr was seen only under adverts, its red is assumed.
- `MHDJindrichuvHradec` (blue and yellow) and `MHDPisek` (yellow, the blue arches of the bridge), also in `more_towns.py`.
- `VZ-JIKORD` (`regions.py`): GW BUS's white-blue (`gwbus`) on four Crossways, and the kraj's green `ideska` on the Crossways with the face of 2024 (types `…_2024` where the older face exists too) and on the MAN Lion's Intercity LE 12. The mixin `Stroke` lays the light green stroke over the window glass.
- The busem buses of ČSAD AUTOBUSY České Budějovice (`busem`): the big lettering between the axles on both sides, partly on the glass with a white outline, its birds left of the word (`jhkraj.BigBusem`, a mixin for any box body; the Dekstra through `busem_dekstra`). Photographs: `registers/JHC/2026-12-28/lettering.md`. Assumed: the LE LINE 10,8M and the LINE 12M, the door side of the Dekstra. GW BUS's white-blue MANs are `GwMan` and `GwMan13`, without the red GW BUS, which no picture of them shows.
- The Crossway 13 m, high and low floor, has two axles (the maker's data sheets; corrected on 2026-12-29).
- `MHDStrakonice` → `VZ-MHDStrakonice-bus` (listed in `regions.py`): the white MAN Lion's City 12C of ČSAD STTRANS, by words.
- **Still to do**: ČSAD AUTOBUSY's SOR C 10,5 and Magelys PRO, STTRANS's Lion's City M and Crossway LINE 10,8M (no picture of today's paint), the Streetway ELEC of Český Krumlov, the Volvo 7900 of České Budějovice, StiBus.

### Liberecký kraj (`vehicle-tram/dplj/`, `vehicle-bus/dplj/`, `idol/`, `mhd-ceska-lipa/`, `mhd-jablonec/`)

Made on 2026-12-28 after the Liberecký timetable session's list (`LBK/2026-12-28/order_art_vehicles.md`, `vehicle_photos.md`).

- **Trams** (`VZ-DPLiberec-tram`): `python tools/tramrender/liberec.py` paints T3R.PV and T3M.04 on the Olomouc T3R.P sheet and T3R.PLF and T3R.SLF on the Prague T3R.PLF sheet, zone by zone; the SLF takes the single-arm pantograph of the Plzeň sheet, shifted onto the same body. It reads those sheets at run time, so run it again after changing one of them. All four couple with each other. Left out: EVO 2 no. 84, T3SUCS, T3R.P.
- **Town buses** (`VZ-DPLiberec-bus`, palettes in `tools/busrender/lbkraj.py`, listed in `more_towns.py`): white over an orange-yellow band and a green foot; the SORs with the black face and the green rear, the Urbino 18 with a green roof.
- **Single regional buses** (`VZ-IDOL-bus` through `idsjmk.py`, `regions.py` and `praha_small.py`; `VZ-MHDCeskaLipa-bus`, `VZ-MHDJablonec-bus`): the paints by the words of the bus register only, no photographs seen. The Isuzu Citibus is drawn on the BMC Neocity's box, the Sprinters of Bus Design and VDL on the Erduman's.
- ČD 841.3 in the kraj's colours is a second livery of `841_3` (`tools/blendrender/rs1.py`). The Conecto of Česká Lípa in the paint of Třebíč is `VZ-IREDO-Conecto_LF-bilacervenypruh`.

### Town fleets of the Ústecký kraj and Vysočina (`tools/busrender/more_towns.py`)

Made on 2026-12-28 after the lists of the Ústecký and Vysočina timetable sessions and photographs named at each palette. It paints the bodies of `sor_town.py` and `solaris_town.py` and writes the yamls too (`--yaml`; `fam(like=…)` names the family whose figures are copied).

- `MDTeplice` (`mdt`, yellow over blue: 30Tr, 32Tr, 33Tr, 28Tr), `DPUsti` (`dpmul`, white over red), `DPChomutov` (`dpchj`, white with a light blue band under a grey stripe), `DPJihlava` (`dpmj`, cream with a red band over a grey skirt), `MHDTrebic`, `MHDHavlickuvBrod`, `MHDZdar`.
- The second half of the lists came the same day: `DPDecin` (`dpdc`, white with the red town arms), `MHDLitomerice` (white with a sandy skyline), Teplice's Citywide and NovoCiti, the DÚK SOR NS 18 and Urbino 15 LE, and the single buses of Vysočina in `VZ-VDV` and `VZ-MHDZdar`. Their bodies come from the other modules (`model(cls, livery)`), so `body` may also be a function returning the rows.
- Trolleybuses with a traction battery are objects of their own (`27Tr_battery`, `32Tr_battery`, `TNS_12_battery`, `engine_type: battery`) where the town also has cars that need the wire. The Ústí `27Tr` is the Urbino III body, `27Tr_battery` the Urbino IV one.
- The 28Tr is drawn on the Urbino 15 III body (`28tr`); since the same day the DPMP 28Tr too (`solaris_town.py`, the owner's yes to one drawing per type).
- **Not seen on a photo**: the SOR NSG 12 / 18 of Chomutov (front assumed), the DÚK SOR NS 18, the NovoCiti of Litoměřice, the Lion's Coach, the older buses of Žďár; most rears. The Ústí Urbino 18, the Chomutov Urbanways and the Citelis of Havlíčkův Brod were seen only under adverts and wear the town's paint. **Still without an object**: Děčín's green Lion's City 12E / 18E (no photo), its Conecto LF G, the Lion's Intercity 12 and the Volvo 9700 (no body).

### Královéhradecký kraj (`vehicle-bus/iredo/`, `vehicle-bus/mhd-<town>/`)

The kraj's regional buses are named after the integrated system: agency `IREDO` builds `VZ-IREDO-bus.pak`, which also holds the town lines integrated in IREDO (Náchod, Rychnov nad Kněžnou, Týniště, Vrchlabí, Dvůr Králové). Town systems outside IREDO get their own `MHD<Town>` pak (Trutnov, Špindlerův Mlýn, Jičín, Nová Paka, Kostelec nad Orlicí). As in Prague, there is one object per type × livery and the operator appears only in the livery display name.

Pardubický kraj's IREDO buses are in the same pak (October 2026: 8 areas, 2022–2032 contracts).
- Its white buses carry no KHK sticker, so they are the livery `bilapk`. A livery switches the sticker off with `sticker = False`, in both iredo_models and khk_small. The SOR CN roof step is painted black.
- Further liveries: Arriva's turquoise-cream, ZDAR's white-blue-red, BORS, and the PID trikolóra on the older SOR CN 12.
- CAR-TOUR's one-offs: the Setra S 419 UL is pid.py's body in `bilapk` (iredo_coaches.py falls back to pid.py for models it lacks), and the Citaro C2 LE Ü is `praha_man.CitaroC2LEU` repainted white by pk_town.py.
- Its integrated town lines (Chrudim, Přelouč) are in VZ-IREDO too. Ústí nad Orlicí, Litomyšl and Polička have their own `MHD<Town>` paks, built by `tools/busrender/pk_town.py` from copies and repaints of repo sheets.

The kraj has no uniform IREDO paint. Each contract operator keeps its own scheme: `bila` (BusLine KHK, KAD), `transdev` (white with the big red Transdev figure), `cds` (CDS Náchod yellow with the red CDS), `ptransport` (P-transport yellow-red), plus the legacy BusLine `buslinezelena` / `buslinezlutozelena` and the 3ČSAD white-green (`3csadbilozelena`, `CsadWG` of odis_town.py) on three buses Transdev Čechy took over. Every IREDO bus carries the kraj sticker, drawn as a light panel over the upper rear window; town-pak buses don't. The scope is the vehicles each operator ran in October 2026. On seznam-autobusu.cz, count only operator periods that are open-ended ("od m/yyyy"): a vehicle in service elsewhere has already left.

The art regenerates with:

- `iredo.py` (models in `iredo_models.py`, on the RegioJet coach modules): the SOR CN / C and Crossway families. The SOR CN's signature (raised rear roof and window line, the middle door rising into it, rounded caps, hopper windows) is drawn exaggerated, as the user required, so it reads like the VTPsim hand art.
- `iredo_coaches.py` (models in `iredo_coachmodels.py`): Setra S 415 / 418 LE, Evadys, Arway, Irizar i4, Axer, SOR ICN, the Mercedes-Benz Intouro / Integro II L and the Scania Citywide II LE (the last two also used by pid.py).
- `khk_small.py`: midibuses and vans, rendered on `praha_small.py` or repainted from VTPsim's sheets.
- `khk_town.py`: the SOR EBN on the `dpmhk.py` bodies, and the Trutnov and Špindlerův Mlýn fleets (Trutnov's SOR NB 12 / NBG 18 come from `sor_town.py`).

Each driver takes `[family …] [--yaml] [--preview DIR]`; `--yaml` regenerates the family.yaml files from the driver's tables.

Every box body with a `low()` takes the body shape `iredo_models.SHAPE`, and so do the drivers built on these models (pid.py, odis.py, odis_town.py). The default is `low`, the owner's pick of 2026-10-24 after the SORs read "too tall and boxy at the bottom" next to the CZR / VTPsim hand art:
- 2.76 m wide, the lowest body row left off so the bus stands on its wheels (`SKIRT`);
- the window band up to the roof edge;
- 1 px roof pods, and the livery's own (white) roof;
- the SOR rear as photographed (`SOR_REAR "photo"`): rear window under the roof cap, red marker lamps at its corners, a louvre line, tall lamp clusters, the plate, the bumper.

A rear lamp narrower than about 0.45 m can fall between two pixels of the diagonal rear views and vanish there; on 2026-12-22 that was fixed on 42 sheets (`TAIL_W` of the coach bodies, `TAIL_DIAG` of the Tourismo, `wtail` in praha_small.py, `wlamp` in khk_small.py). After adding a body, check that columns 0 and 2 of its sheet hold `FF211D` as column 1 does.

The owner turned down a raised body on bigger wheels with the rub strip (shape `raised`): the front wheel became a black block. The first draft (`low1`: grey roofs, a plain block rear) and the shape before 2026-10-22 (`orig`) also stay selectable. Use `odis.py --shape NAME [--out DIR]`, or set `iredo_models.SHAPE[0]` before running another driver. A body's `low()` returns its own rows (wall top, glazing, rear window) and can read the shape's common keys.

The SOR hump (`iredo_models.HUMP`, owner's pick of 2026-12-22, `low`) is a slant, not a step. Over the bay of the middle door the roof edge and the windows climb two rows together, and behind the door the roof stays level to the rear. The rear is as high as with the old one-row step, the front section one row lower. It goes on every humped SOR: CN, CNG, BN and BNG in all lengths, in every pak (the Havířov BNG 10,5, the C and the ICN are flat). The owner turned down a roof that falls again behind the door (`crest`: "humps back") and a taller rear (`knee`). `HUMPS` keeps them, `edge` and the old `step` selectable. The rounded rear end must reach the rear roof (`zrear`) and take the roof colour in its top row; otherwise stray pixels show at the rear corner and in the rear window. White CN 12 buses (`SorCN12`) have no black film under the raised rear windows, the CN 12,3 has it (`REAR_FILM`).

The Iveco and coach bodies took the shape the same day. The Crossway family (`CrosswayLELine.low()`: every length and the Irisbus fronts) keeps its measured 3.16 m wall (`LOW_TOP` 12; 11 is the SOR height, turned down) with the glazing from 1.73 m up to the roof edge, two rows of the lighter glass, the lighter windscreen and its own rear (`CrosswayLELine.rear`: rear window under the roof, brake lamps over it, tall tail-lamp clusters down the corners, the plate in the bumper). Every other `CoachBus` (Setra S 4xx / 5xx LE, Evadys, Arway, Karosa Axer, Irizar i4, Mercedes Intouro / Integro II L, Scania Citywide II LE) takes the width, wheels and roof but keeps its own height and window line. The DPP Crossway PRO (`dpp_coaches.py`) reads the same `SHAPE`.

### Solaris town fleets (`tools/busrender/solaris_town.py`)

Since 2026-10-28 the TommPa9 Škoda 26Tr (Brno, Pardubice, Opava) and 27Tr (Brno) and Solaris Urbino 18 (Brno, Olomouc, Tábor), Urbino 12 III / IV (Olomouc, Tábor), Urbino 10,5 (DPP; its PID grey-red through pid.solaris) and the Škoda Perun 26BB HE (Třinec; Trutnov through khk_town.py) sheets are rendered on the `dpo_solaris.py` bodies instead (owner: one drawing per bus type, every 18 m articulated bus at 8 + 6 carunits). `SVeh` paints the Solaris model from sor_town.py's town palettes (`TOWNS`) and a few of its own (`cant4` / `cant_zone` for the band over the windows, `arch`, `fair_wedge`, `polecol`, a front `stripe` / `apron` / `patch`). Both Peruns are on the Urbino 12 IV electric body. Run `python tools/busrender/solaris_town.py [family …] [--preview DIR]`; the yamls are hand-written.

### Crossway LE town fleets (`tools/busrender/crossway_town.py`)

After the redraw, three audits on 2026-10-28 compared every new town sheet with the hand-drawn sheet it replaced, using photos as the judge. The details the photos confirmed are back in the palettes: band and display colours, roof equipment, pole colours, the Urbanway's dark rear roof unit. Those the photos contradict stay out. When a body changes, keep these details; the palette comments cite the photos.

Since 2026-10-28 every Iveco / Irisbus Crossway LE town family (Brno, DPMB, DPMP, DPP, Praha, Český Těšín, Frýdek-Místek, Přerov, Příbram, Tábor) is rendered on the `iredo_models.py` Crossway bodies instead of Lubak91's sheets (owner: one drawing per bus type). The town variants live in `iredo_models.py` too: `CrosswayLECity145` (2-2-1), `CrosswayLECity108x3`, `CrosswayLECity12Hybrid` (the DPMP battery box) and the low-entry `IrisbusCrosswayLE128`, which PID's 12,8M uses as well. A town livery is a `TownBands` row scheme registered by `town()`: `skirt` / `raised` / `sill` / `lower` / `cant` bands and a `rise` diagonal, optionally limited to a stretch of the side, `FRONT` rows and the display colour `disp` (the Crossway faces read `lv.disp`); the PID, 3ČSAD and plain-white liveries come from their own drivers. The DPMB LE CITY NP has its own body (`CrosswayLECity12NP`, two roof boxes), the DPP 14,5M carries the PID columns over the roof (`pid.body`). The Trutnov car stays in khk_town.py, rendered in the same Arriva blue. Run `python tools/busrender/crossway_town.py [family …] [--preview DIR]`; the yamls are hand-written.

### Moravskoslezský kraj (ODIS) town buses (`vehicle-bus/mhd-<town>/`)

Every ODIS town with MHD has its own `MHD<Town>` pak (user, 2026-10-20). The ODIS regional pak (`VZ-ODIS-bus`, next section) holds only regional buses, never a town fleet. Ostrava (`DPOstrava`), Opava (`DPOpava`), Frýdek-Místek, Třinec, Český Těšín, Nový Jičín, Studénka and Krnov already had one. The four towns the region had folded in got theirs from `tools/busrender/odis_town.py`:

- `MHDHavirov`: the blue city scheme on everything except the three 2018 e-buses.
- `MHDKarvina`: the white-black SOR NS 12, plus 3ČSAD white-green and white.
- `MHDOrlova`: 3ČSAD white-green and the white Isuzu.
- `MHDBruntal`: one SOR CNG 12 with the BRUNTÁL logo and the kraj ring in green.

The scope is what each town runs in October 2026, including depot buses that work its lines every day (the Orlová Stratos 619, Crossways 600 / 411 and the Irisbus Crossway LE 393 / 401). The Dekstra 448 came back from storage in October 2026. It leaves out stored buses, other reserves and regional stand-ins; a regional bus that works a town line is the town line's VZ-ODIS object. The old `CZ-ODIS-*` (VTPsim, `CZ-vehicle-bus.pak`) and `CZR-ODIS-*` objects stay installed. The green CZ-ODIS buses are the 3ČSAD white-green group scheme; the CZR "Red" ones are Transdev Morava regional and the "WhiteGray" ones the plain kraj regional scheme.

`odis_town.py` picks the method per type:

- The SOR NS 12 / NSG 12 / NSG 18 are painted on the `dpmhk.py` bodies by its `OVeh`. The cars from 2023 on get the 2023 SOR face.
- The SOR CN (CNG 10,5, BNG 10,5, CNG 12) and the Crossway LE LINE 10,8M use the `iredo_models.py` classes, with liveries registered from the driver.
- Every other type is a repo sheet repainted zone by zone (`repaint`). The fitted box splits roof from side, so the Havířov roof gets the lighter blue. Shading comes from each pixel's luminance over its zone median. Roof boxes are added with `add_pods`, and the city logo and slogan follow the window band line.
- Types the repo had no body of are ported from VTPsim's ODIS sheets, frozen in `tools/busrender/src/odis/`: the Citelis, Citywide LE 15M, BN 9,5 and Stratos LF 38. `port_native` turns their glass into the lit specials (driver's glass plain) and moves every view onto the native lane by the length rule.
- Same body and same paint as an existing family is a copy of its sheet: the F-M 3ČSAD Urbanway / Citywide (displays turned white LED) and the 2018 3ČSAD e-bus.

The 3ČSAD white-green is one paint in every package: `CsadWG` with the green `CSAD["green"]` 57A639, a yellow-green near RAL 6018. The owner picked it on 2026-10-24 over the emerald 22B14C, which read "too green". The white band from the skirt to the windows is never shorter than the green, because in the game the bus must read white and green. `CSAD_GREEN` (the emerald) is only the key that VTPsim's green is ported as before a repaint. The static Frýdek-Místek 3ČSAD sheets are frozen as ported in `src/odis/FM-*`. `odis_town.py --csad-static` writes the F-M sheets from them in the new green. The Havířov, Karviná and Orlová sheets also read them, so the Havířov blue repaints don't change.

Run `python tools/busrender/odis_town.py [family …] [--yaml] [--preview DIR]`. A run is byte-identical.

### Moravskoslezský kraj (ODIS) regional buses (`vehicle-bus/odis/`)

Agency `ODIS` builds `VZ-ODIS-bus.pak` with the kraj's regional buses only. As in IREDO there is one object per type × livery, and the operator appears only in the livery display name. The scope is the October 2026 fleet of the three contract operators: Transdev Morava, Transdev Slezsko and Z-Group bus. No other operator holds a kraj contract.

The kraj sets no body colour, so each operator keeps its own scheme. Every scheme adds the kraj ring over the rear axle on both sides, in the operator's colours:

- `transdev`: Transdev Morava, white with the big red figure and the ring in reds.
- `3csadbilozelena`: Transdev Slezsko, the 3ČSAD white-green (odis_town's `CsadWG`, see the town section) with the ring in greens. The unchosen greens stay available for previews: `--variant csad=B|C|old`.
- `bila`: Z-Group bus, white with the ring in the kraj's grey, red and blue.
- `bilazelenykruh` / `bilacervenykruh`: Transdev Slezsko's white buses, green ring in Havířovsko and red in Hlučínsko.
- `odiscervenocerna`: the uniform red ODIS scheme of the contracts from 12/2025 (Jablunkovsko–Třinecko). It has no ring.

`tools/busrender/odis.py` builds every sheet and imports `odis_town.py` for its repaint tools:

- **The ring:** `Ring` follows the kraj design manual (three bands of twelve segments, open at the lower front). It is drawn 2.1 m across, centred 0.4 m behind the rear axle and 1.4 m up, and tinted on the glass.
- **SOR CN / CNG / C / ICN, Crossway LE LINE / LE CITY, Setra S 415 LE:** the IREDO box models with the `Regio` mixin, which handles the ring on the glass, white LED displays and a second roof box (`REAR_AC`). Their CNG fairings follow the photos.
  - The NP Crossways are CNG (Iveco's Natural Power) with a long flat fairing.
  - The 2025 Crossway and the ICNG 12,3 get their own faces, `CrosswayFace2024` and `IcnFace2025`.
- **Scania Citywide LE 12M / Suburban 12,6M / LE 13,7M / LE 15M / Suburban 15M:** VTPsim's ODIS sheets frozen in `tools/busrender/src/odis/`, ported by `port_native`. VTPsim's stand-in for the ring is painted out (`strip_marks`), then the sheet is repainted and gets its CNG pods and the ring (`ring_decal`).
- **Dekstra LE 37 L CNG, Rošero First CNG, Urbanway 10,5M CNG:** repaints of the IREDO and MDPO sheets. The 3ČSAD skirt is painted by height (`skirt_decal`) and the red ODIS decals by `odis_red_decal`.
- **MAN Lion's City Ü CNG:** `praha_man.OldGen` with two doors and the CNG roof.

Run `python tools/busrender/odis.py [family …] [--yaml] [--preview DIR]`. A run is byte-identical.

## Multi-vehicle consists

This Simutrans build does **not** support `bidirectional=1` (auto-flip) or `can_lead_from_rear=1`. Don't emit them. Multi-vehicle consists are modelled by **separate vehicle definitions per consist position**, each with its own sprite row.

### Section placement for `length` ≠ 8 (gaps at the joints)

Simutrans anchors every vehicle at its **front** and places the next vehicle's anchor `length` carunits behind it (16 carunits = 1 tile; `convoi_t`: `dist = driven - vlen`). A sprite drawn like a native 8-carunit section (body centred in the tile) has its body centre 4 carunits behind its anchor. So a section of length `L` must have its body shifted **along its direction of travel by (4 − L/2) carunits** relative to a tile-centred drawing: `L = 12` → 2 carunits backward, `L = 10` → 1 backward, `L = 6` → 1 forward. Centring every section regardless of length leaves gaps or overlaps between sections of different lengths (a 12 + 6 tram drawn centred shows a 3-carunit gap). The body must also be `L` carunits long (1 carunit = 1.5 m in these sprites).

Screen pixels per carunit of travel: n/s/e/w `(±4, ±2)`, ne/sw `(±5.66, 0)`, nw/se `(0, ±2.83)`.

The lead section of an articulated road vehicle must be at most 8 carunits, as on every native bus. A bus stops with its front near the middle of the stop tile, so a longer lead section puts the next section's anchor on the tile before. On a curve that section is then drawn turned (SOR NB 18 at 9 + 5, 2026-10-29).

Check every multi-section vehicle with `python tools/consist_preview.py <sheet.png> <len0,len1,...> <out.png>` (lengths in consist order, lead first; `--rows` to pick sprite rows). It composites the rows with the engine's spacing and draw order in all 8 directions; sections must meet at the joints in every view. Upstream multi-section sprites (e.g. the DPO Tango NF2, 8 + 6) already follow this.

### Simple 2-car (cab + motor), e.g. 814.0

The cab and motor sprite series in the source already have their cabs at opposite physical ends, so one definition per vehicle is enough. Each gets reciprocal constraints with `none`:

```
Constraint[Prev][0]=none
Constraint[Prev][1]=<partner>
Constraint[Next][0]=none
Constraint[Next][1]=<partner>
```

The depot builds the consist in either order. Note: with no `bidirectional` support, sprites are correct only in the consist's natural direction of travel; the reverse direction will look as if the vehicles are moving backwards (the cabs don't visually flip). That matches Simutrans's standard behavior for non-bidirectional vehicles.

### Trio with end-pieces (motor + middle + motor), e.g. 814.2

The two motor cars sit at opposite ends with cabs pointing outward — visually identical but mirrored. We model this with **two motor definitions** (`-front` and `-rear`) that **share the same sprite row** but emit shifted direction indices via `reverse: true`. The PNG only needs one motor row plus one middle row.

How the index shift works: every Simutrans 8-direction column gets remapped by +4 (mod 8) for the reversed vehicle, so the rear motor's `[w]` direction draws the front motor's column-4 (`[e]`) sprite, etc. The result: the rear motor's cab appears on the opposite physical end from the front motor in every compass direction.

```yaml
vehicles:
  - id: "814.2-front"
    display_id: "814.2"        # display strings still say "Class 814.2"
    row: 0
    head: true                 # Constraint[Prev][0]=none
    tail: false                # NO Constraint[Next][0]=none
    prev: []                   # nothing valid in front (must be at head)
    next: ["014"]              # only the middle car can follow
    …

  - id: "014"
    row: 1
    head: false                # cannot lead
    tail: false                # cannot trail
    prev: ["814.2-front"]
    next: ["814.2-rear"]
    …

  - id: "814.2-rear"
    display_id: "814.2"
    row: 0                     # same row as front motor
    reverse: true              # shifts column indices by +4
    head: false
    tail: true
    prev: ["014"]
    next: []
    …
```

PNG layout: row 0 = motor sprites, row 1 = middle sprites. Total 1024×256.

With these constraints, the only buildable consist is `front + middle + rear`.

`reverse: true` is only exact for `length: 8` sections: a 180°-rotated sprite keeps its body offset, which is wrong for any other length (see "Section placement"). Units whose end cars are not 8 carunits long (e.g. the Leo Express FLIRT 480, LINT 41, and the RegioSprinter's cab module A 5 + middle module M 2 + cab module B 5) draw the rear cab car as its own row instead.

### Loco-hauled stock

Locomotives and coaches that run in mixed trains set `prev: any` and `next: any`, so no `Constraint` lines are emitted and they couple with any locomotive or coach, VZ or native (e.g. `vehicle-rail/leo-express/193` Vectron, `ic` ex-DB coaches). Fixed articulated sets hauled by a locomotive (Talgo) use `prev: any` only on the car that faces the locomotive. Locomotives carry no passengers, so their families set `windows_lit_when_loaded: false` and draw the cab glass in plain colours.

## Stations (`station.yaml`)

Station objects live under `station-<mode>/<set>/station.yaml` (e.g. `station-rail/uzke-nastupiste/`) and are grouped by the `group:` field instead of `agency:`: every set with `group: Stations` in `station-rail/` goes into `dist/VZ-Stations-rail.pak` (+ `en.`/`cz.VZ-Stations-rail.tab`). Object `name=` is `VZ-<group>-<id>` (e.g. `VZ-Stations-UzkeNastupiste-deska-prechod`); display names come verbatim from `name_en` / `name_cs`. `copyright:` is optional upstream credit (original work omits it and gets plain `vojtechzicha`).

```yaml
group: Stations
objects:
  - id: UzkeNastupiste-deska          # name= suffix
    sprite: uzke-deska                # sprites/uzke-deska.png
    generate: {style: deska}          # parameters for tools/gen_platforms.py
    name_en: "Narrow platform (concrete slabs)"
    name_cs: "Úzké nástupiště (betonové desky)"
    fields: {level: 1, enables_pax: 1, intro_year: 1960}   # extra .dat fields
```

The build emits `obj=building`, `type=stop`, `waytype=track`, `noinfo=1`, `dims=1,1,16` plus `fields`, and references only non-empty sheet cells. Every station object is a **16-layout through stop** on one standard 1024×1152 sheet: rows 0–1 back images and rows 2–3 front images for season 0 (layouts 0–7 / 8–15 across the columns), rows 4–7 the same for season 1 (snow), row 8 col 0 = build cursor, col 1 = 32×32 toolbar icon (top-left of the cell). Image offset is 0,0 (the art is drawn at the true tile diamond, top vertex at y≈64.5).

Layout bits, set by the engine (`simtool.cc` `tool_station_aux`, `hausbauer_t::build_station_extension_depot`): `1` = east–west track, `2` = no stop tile at the south/east end (ramp there), `4` = none at the north/west end, `8` = platform on the near (east/south, lower-on-screen) side instead of the far side. Near-side platforms go into the **front** image (drawn over the train on that tile); everything at ground level (crossing panels) stays in the **back** image. Map rotation remaps layouts through bit 8 (`gebaeude_t::rotate90`), so the side must always follow bit 8; an object cannot pin its platform to one fixed side.

The engine picks bit 8, not the pak: a tile with no oriented stop around it gets the far side, a tile with a stop on the same track copies that tile's side, and a tile next to a stop on the neighbouring track only gets the opposite side (adjacent platform tracks alternate and form islands). To put several narrow platforms on the same side of their tracks, start each one on a tile with nothing beside it and extend it along the track.

Sheets are **generated**: `python tools/gen_platforms.py station-rail/uzke-nastupiste [--only <sprite>]` (needs numpy + Pillow) ray-marches a small heightfield per layout with pak128 lighting (sun from the south, flat top ×1.0, south faces ×0.835, east faces ×0.61) and writes `sprites/<sprite>.png`. Geometry is matched to pak128.cs: platform edge 0.115 tile from the track axis, like the asphalt platforms, and the crossing band spans a = 0.365–0.635 of the tile, like `Asfaltove_nastupiste_se_sluzebnim_prejezdem`, so a crossing row continues through both. `crossing_end: true` makes the "konec přechodu" variant for the last track: the path covers only the platform side and ramps up onto the platform (which keeps its full height), so it never crosses the track into nothing; the engine can't know which track is the last one, so this is a separate object. Rails over crossing panels are redrawn in screen space on the pak128.cs rail pixels (they sit ½ px below the geometric axis). Change the art in the generator and regenerate; don't paint the sheets by hand.

### Modelled stops (`tools/gen_stops.py`, `tools/stoprender/`)

Stops with roofs, halls or canopies over the track or road are drawn by `tools/stoprender/core.py`, a signed-distance ray-marcher in the station tile frame of gen_platforms.py (`a` along the way, `c` across it, `z` screen px at 4 px/m). gen_platforms.py's heightfield cannot overhang. A model is a function `tile -> [Solid]` written for the platform on the far side; layout bit 8 mirrors it. Each solid is `back` (drawn before the vehicle on the tile) or `front` (drawn over it). Things on the platform side switch to `front` on a mirrored tile (`metro.side`), and things on the other side switch the opposite way (`wall_part`). The front image keeps only pixels whose first hit is a front solid, and a back solid behind front glass ends the ray, so the vehicle shows through. Glass is a solid with `glass` = transparency; it comes out as semi-transparent PNG pixels, which makeobj keeps (32 alpha steps, 3-4-3 colour). `python tools/gen_stops.py <station dir> [--only SPRITE] [--preview DIR]` writes the 16-layout sheets (8 layouts and a fixed `side` for -L / -P objects); the preview lays out two tracks × 3 tiles with `preview_vehicle` standing between the back and front images. Cells must stay below their top row: build.py emits height level 0 only.

- **One object per station, half the hall per track tile.** Side-platform halls have their crown at `c = 1`; build the second track on the first one's near side (east or south). Island halls (`island = True`) have it at `c = 0`; build the second track on the far side (west or north). Built the other way, the halves come out back to back.
- **Drawn taller than the vehicles, like the pak128.cs art** (owner, 2026-11-30: true-to-scale stops "look small" next to the rest of the game). The native covered platform, shelters and označník are drawn about 1.8× the vehicles' 4 px/m. So `station.yaml` sets `stretch: 1.8` (`core.STRETCH`): models keep their measured heights, and the renderer draws everything, platforms included, that many times taller. A hall that would then leave its 128 px cell takes the largest factor that fits, in `generate: {stretch: …}`: Střížkov, Černý Most and the Fanta pieces 1.5, Depo Hostivař 1.7, Rajská zahrada 1.2. Front images have only height level 0, so a taller hall would need a lower roof. Signs (označník) are also drawn wider than the real ones, like the native sign.
- **A standing vehicle must show** (owner, 2026-11-29). A point at real `c` and true height `Z` covers the ground at `c − Z/64`, so a stretched roof hides vehicles on its own track and on the neighbouring one. A model with `rooflights` (`core.rooflights`) gets a glazed band (alpha 0.4) cut through every solid above `zmin` wherever it falls over a vehicle body (`w = c − Z/64` in `lo..hi` of every track, by default 0.26–0.44, a train's window band; `bus.py` and `tram.py` set their own bands). Only broad solids are glazed (`min_area`, the share of the tile's plan a solid covers: 0.05, so arches, ribs, trusses, columns and walls keep their colour; the halls use 0.01, which glazes their walls too). The band follows the stretch. Every model has it except Střížkov, Rajská zahrada and Motol, whose own openings still show the trains. Drawing the roof behind the vehicle, as the native canopies do, was tried and rejected: the train on the near track then seems to ride on the roof. Check with a scene of two tracks × three tiles, counting the next tiles' images drawn over each vehicle, not one tile alone. With 1.8 a vehicle under a near-side or neighbouring roof is seen through that glass at about 14–36 % (hl.n. vault 14 %, Výstaviště 16 %); before the stretch, the open canopies left about 75 % clear. A vehicle with no roof over it stays 85–100 % visible.
- **Checking in the game:** build with `--no-install` and copy the pak into a fork harness work dir's `addons/pak128.cs/`. Run `sim -use_workdir -singleuser -objects pak128.cs/ -addons -forktest SCRIPT`, building both track orders with `stations` / `vstations`, a convoy that waits for a full load, then `snap`.

`station-rail/praha-metro/` (`group: StationsPraha` → `VZ-StationsPraha-rail.pak`, objects `VZ-StationsPraha-Metro-<Station>`) holds Prague metro stations whose platforms show above ground (`tools/stoprender/metro.py`):
- side platforms: Střížkov and Nemocnice Motol (timber side wall, owner's correction). Rajská zahrada and Černý Most are only in `praha-metro-podzemni` as -L / -P pairs since 2026-12-22, when their 16-layout objects were removed at the owner's request; their models stay in `metro.py`;
- island: Luka and Depo Hostivař.

Reference photos and the researched geometry are in the model docstrings.

Every sprite has sun shadows (`core.sun_shadow`: a ray towards the pak128 sun from each hit, roofs shade platforms and lanes, glass a little; along the way the structure counts as continuous, so the next tile's roof shades this one). It also has `core.edge_darken`, the pak128 edge step at face and material boundaries inside an image, but no outer outline, which would show as seams between tiles.

`station-rail/praha-metro-podzemni/` (`group: StationsPrahaMetro` → `VZ-StationsPrahaMetro-rail.pak`, `tools/stoprender/metro_ug.py`, made on 2026-12-22) holds the metro stations below ground, plus the three surface ones `praha-metro` lacks (Hůrka, Lužiny, Vyšehrad).
- **Cutaways**: no ceiling, the track wall away from the viewer at full height in the station's colours, the near one cut down to a kerb, pylons and columns cut at 12 px (`PYLON`) so they never cover a standing train's windows. No sun shadows, walls lit evenly (`indoors`), one season.
- **Four sections, one style per look**: `naves` (mined, three naves), `hall` (cut and cover), `vault` (one wide vault) and `side` (side platforms). The styles are in `metro_ug_styles.py`: claddings (`bubbles`, `panels`, `staves`, `lenses`, `marble`, …), pylons, floor, end walls, read off Wikimedia Commons photographs. A new look is one more style and two yaml objects.
- **-L / -P pairs with 8 layouts**, like the native `Metro_*_Z3` / `_Z4`, on one card with the `Side` switch. A 16-layout stop copies its side from the old stop beside it on the track, and the native metro stops have only 8 layouts, so built over them it always gets the far side. An island station is -P on the north / west track and -L on the south / east one; a side-platform station (Hlavní nádraží, Prosek, Vyšehrad, Rajská zahrada, Černý Most) the other way round. The price: the side is fixed, so rotating the map leaves the halves back to back (checked 2026-12-22), as it does with the native pairs.
- **Shared objects**: marble hall (Muzeum C, Florenc C, Pražského povstání, Budějovická, Háje), ceramic hall (Vltavská, Roztyly, Chodov, Opatov), I. P. Pavlova (+ Pankrác), Petřiny (+ Bořislavka), Vysočanská (+ Kolbenova), and a plain one for sidings. A shared object's id names its lead station only, so the other can get its own look later. The object names in both languages list the stations, so the Build window's search finds them.
- Rajská zahrada and Černý Most are halls of `metro.py` as such pairs, because 16-layout ones came out wrong over the stops in the owner's save. After changing those two models, regenerate this set.
- Station → object, with pictures from the game: the artifact "Prague Metro: which object for which station".

`station-road/praha-terminaly/` (→ `VZ-StationsPraha-road.pak`, `tools/stoprender/bus.py`) holds six Prague bus terminal canopies: Letňany, Opatov, Na Knížecí, Skalka, Nádraží Veleslavín and Depo Hostivař.
- They are 8-layout road stops, so the engine never turns their side. As with the pak128.cs stops, `-L` draws the far kerb (north or west of the road) and `-P` the near one (`generate: {side: P}` mirrors the model).
- Na Knížecí, whose islands serve a lane either side, is one object with both kerbs (`core.mirrored`; ground-level solids with `ground = True` stay in the back image).
- Every canopy ends over the platform (`bus.EDGE` 0.142), short of the bus lane.
- On the near kerb (`-P`) the back walls of Skalka and Nádraží Veleslavín are only a low foot, because the full wall hid the bus (2026-12-22).
- Each stand has the short PID označník (see "Stop signs").
- Each stand also has a bench and a bin, and the yellow V 11a zigzag spans the stand lane from the kerb to the centre line.

`station-tram/` (`waytype=tram_track`) has `praha-barrandov/` (→ `VZ-StationsPraha-tram.pak`, `tools/stoprender/tram.py`): the Barrandov line's stops, each in its own colour, plus Vltavská.
- The Barrandov stops are Hlubočepy, Geologická, K Barrandovu, Chaplinovo náměstí, Poliklinika Barrandov and Sídliště Barrandov.
- Side platforms, built like the side-platform metro halls. Arches span both tracks, half per tile, and their globe lamps use the always-lit 0xFFFF53.
- The railing between the tracks is drawn by the far-platform tile only, so it isn't doubled.
- K Barrandovu has its white sails on blue lattice masts since 2026-12-22.
- The other Prague tram stops researched on 2026-11-29 have standard shelters. Nádraží Zahradní Město's look is the railway deck above it, which is the game's rail bridge.

`station-rail/praha-nadrazi/` (also `VZ-StationsPraha-rail.pak`, `tools/stoprender/rail.py`) holds Prague railway stations with distinctive platform roofs. All were checked against photographs on 2026-12-22 (vlakemjednoduse.cz has 20-60 photos of every platform per station; Commons, Czech Wikipedia), and most were redrawn.
- **Platform canopies**: Masarykovo, hl.n. platforms 5-7 (`HlnVault`) and the extensions beyond the hall (`HlnButterfly`), Zahradní Město, Holešovice, Smíchov (`Smichov` 2026, `Smichov1956` the yellow concrete roofs before), Výstaviště, Vysočany, Radotín, Eden and the red Hostivař. Each keeps its column row on the platform-side tile edge (`c = 0`), so two tracks sharing an island make one whole island canopy. Build the second track on the first one's far side (west or north). An outward platform becomes a side platform.
- **What the game shows of a canopy** (owner's correction of Zahradní Město, 2026-12-22): the camera looks down, so an underside never shows. A colour or pattern that sits on a raked underside is drawn as an upright band on the roof's edge (`rail.rake`). Under a roof only the lower two fifths of a column at the back and everything near the platform edge can be seen, so balustrades (`rail.stairs`), benches (`rail.benches`) and name boards (`rail.edge_sign`) carry a station's colour. Without them the modern flat roofs all looked alike.
- **Structures over every track**, drawn in real tile coordinates (`rail.real`: `Solid(mirror=tile.near)` undoes the platform mirror):
  - The Fanta train shed of hl.n. is three objects per 3-track nave, placed per track from west to east (north to south): `FantaLeft`, `FantaCrown`, `FantaRight`. The owner agreed to this multi-object split on 2026-11-29. The roof is light grey sheet only at the eaves and along the crown, glazed between, so trains show.
  - The Bubny slab (`Bubny`), one object for every track. Its round skylights sit at real `c` 0.71, placed for the 1:1 slab at 31 px. Since the stretch, the glazed rooflight band is what shows the trains.
- **Buildings** (`tools/buildingrender/stations_praha.py`): hl.n. as Clock + Wing + Hall + Wing in a row, Masarykovo, Smíchov, Bubny, Radotín, Vršovice, Dejvice.
- **The owner's second choice** (2026-12-28, 22 stations of Praha and the Středočeský kraj, list `registers/STC/2026-12-28/stations_rail.md`): platforms in `tools/stoprender/rail2.py`, buildings in `tools/buildingrender/stations_praha2.py` and `stations_stc2.py`. In Prague the roofs of Rajská zahrada and Kačerov (one model `long_roof`, white and dark grey; `Rail-Kacerov-Wall` is the painted wall at the island's end), Vršovice, Podbaba (outer platforms, the wall on the outside of the tracks), each with its `-Open`; the houses Libeň (Hall, Wing that repeats, WingEnd with the end wall), Uhříněves (Wing with the water tower, House; cream-yellow today, pink on the photographs), Sedlec, Horní Počernice (House, Hall), Klánovice and the lift tower of Rajská zahrada.
- **Left out**: Ruzyně (the owner, 2026-12-28: the line is being rebuilt until 2029); Zličín has a standard shelter.

**Stands on both kerbs**: most bus stations in the owner's saves have a stand on each kerb of a road tile, so nearly every bus station has a `-BS` object beside `-L` and `-P` (2026-12-28). `generate: {model: X, side: BS}` draws any stand model on both kerbs (`pak_road.both`): the near one is the model as drawn for `-P`, with the low back walls that let the bus show. Left out are Česká Třebová and Heřmanův Městec, whose two sides differ.

### Stop signs (`tools/stoprender/signs.py`)

The owner turned down three sets of rendered or half-toned signs and approved these on 2026-12-28 ("stops are much better!"); their model is the owner's own `CZR-Stops-ODIS`. Every stop and bus station has them.

- **Drawn as letters, a letter a pixel**: `SIGNS[name] = Drawing(up, low, back, …)`, 24-31 px high, plates 6-8 px wide, flat colours from `INK`, no half tones. `gen_stops.py` slants the drawing by one row every two columns, so the plate stands across the road. The rows of a round sign (`disc`) stay upright, or it no longer looks round.
- **One sign for a stop** (owner on Ostrava, Elektra, 28 December 2026: "you are doubling označníky"): `signs.post` and `signs.tram` draw it only on the tile with the stop's head (`leads`), the other tiles of a longer stop have the shelter or a paved strip. Only the stands of a bus station (`signs.stand`) have one each. The engine takes any stop tile in line as the same stop, so where an `-L` stands right ahead of a `-P` in one line, neither has a sign; put one tile of road between them.
- **At the head of the stop**, beside the front of the standing bus: `head(tile)`. The viewer sees the front of the timetable on the far side of an east-west road and the near side of a north-south one, elsewhere its plain back. A flag fixed to one side (`flag=True`) always points away from the road.
- **`along=True`** turns the part under the plate 90 degrees, along the road and from the pole back along the stop: Liberec's red post, whose timetable frame stands across its plate.
- **In a model** a sign is a `Mark` among the solids: `signs.post` for a stop, `signs.stand` for a stand under a canopy, `signs.tram` for a tram platform (only on the tile with its head), `signs.signed(model, name)` for a station whose model has none. The mark is set on the finished picture behind what stands nearer to the viewer (`probe` in `core.render`).
- **Under a canopy** the sign is short (20 px), so it never meets the roof. On the far kerb it stands at the road's edge, on the near kerb behind the platform, where the roof doesn't hide it.
- Signs: `khk`, `pak`, `idpk` / `idpk1`, `pmdp`, `dszo`, `idzk`, `odis`, `dpo` / `dpo_old`, `pid` / `pid_tram`, `brno` / `brno_tram` / `brno_tram_led`, `znojmo`, `hodonin`, `breclav`, `dpmhk`, `hk`, `dpmp`, `dpmp_board`, `pillar1/2/4`, `flag_dark` / `flag_blue`, `hoop`, `arch`, `kyjov`, `olomouc`, `beroun`, and `plain` / `number` with a post in the station's colour (`_1=`). The photographs are named at each drawing.
- **Brno** has today's post (blue square, blue and red band, deep blue timetable case) since 28 December 2026: the owner rejected the ochre post of 2010, which is gone everywhere. The tram stops exist twice, with the plain post and as `…-LED` with the black departure board on top (`signs.renamed` swaps the drawing of a finished model).

### Uncovered platforms (owner, 2026-12-22)

A station whose every platform tile has a roof is wrong: real roofs end after a part of the platform. Every railway station object with a canopy therefore has a `…-Open` partner on the same slab (`rail.open_platform`): lamps on the platform-side tile edge, a bench and a bin on every tile, and the name board only on the tile where the platform ends. Build the roof over a part and carry on with the open one. The engine counts any oriented stop as a neighbour, so the two join without a seam and neither draws an end there. `Rail-Hln-Open` continues the Fanta shed, the vaults and the butterflies of Praha hl.n. A new station with a canopy gets both objects. The metro halls have none: their platforms are roofed end to end.

### Brno and Jihomoravský kraj (`station-*/brno-*`, `station-*/jmk-*`)

`group: StationsBrno` (`-rail`, `-road`, `-tram`) and `group: StationsJMK` (`-rail`, `-road`), made on 2026-12-22 after Wikimedia Commons photographs named in the docstrings. Models are in `tools/stoprender/brno.py`.

- **Platforms**: `v_canopy` is the ČSD V-shaped canopy in three outfits (Brno hl.n. green, Brno-Židenice and Břeclav blue), each with its open partner; Brno-Královo Pole and Židlochovice are open platforms only.
- **Tram stops**, side platforms like Barrandov, each also as `-LED`: Nemocnice Bohunice, Jírova, Stránská skála, Výstaviště. `Vystaviste-Tower` is one tile of the Výstaviště platforms with the dispatcher's cabin; use it once.
- **Bus stations**: ÚAN Zvonařka (since 2021, and `-1988` in its first colours) has stands on both kerbs under the car-park deck; lanes side by side make the hall. Its glazed band covers both lanes (`lo` 0.06, `hi` 0.60). Hodonín, Kyjov, Břeclav and Znojmo are `-L` / `-P` objects like the Prague terminals.
- **Station buildings** (`generate: {building: NAME}`, models in `tools/buildingrender/stations.py` on the helpers of `village.py`): 1×1 extensions (`type: extension`, `layouts: 4`), which the engine turns towards the stop beside them; layout 0 has its street front to the south and the platform to the north. Long buildings are pieces in a row along the track: Brno hl.n. and Břeclav are Wing + Hall + Wing, `Zvonarka-Front` repeats. The others are single: Brno-Královo Pole, Znojmo, Kyjov, Lednice, Boskovice, Židlochovice. Station buildings take mail as well (`enables_post: 1`), as the native ones do; otherwise a station whose building is replaced loses its mail lines. A building sets its own `stretch`, because a wall can stand at most 64 px above the back corner of its tile. Something as tall as the hl.n. clock tower fits only at 1.0.

- **Ten more stations of the kraj** (2026-12-29, the owner's order, list `registers/JMK/2026-12-29/stations_rail.md`; `tools/stoprender/jmk2.py`, `tools/buildingrender/stations_jmk2.py`): the houses of Hodonín, Bílovice nad Svitavou, Adamov, Veselí nad Moravou, Moravský Písek, Blansko, Strážnice, Rájec-Jestřebí, Sokolnice-Telnice and Petrov u Strážnice, and the platform roofs of Adamov, Veselí and Blansko with their `-Open`. The order of the pieces, seen from the street, is in `station.yaml`; the `Middle` of Veselí and Moravský Písek may be left out. Adamov has two houses with the white stair building between them: its footbridge starts there (`Building-Adamov-Bridge`) and one `Rail-Adamov-Bridge` stands on every track it crosses, all in one row; the last one must have its platform on the outer side, so the bridge ends at the lift tower, or be a `Rail-Adamov-BridgeEnd`, which closes the bridge over an island (as on the owner's map, a hillside begins behind the last track). Sokolnice's whole house on two tiles is `HalfLeft` + `HalfRight`. The bridge is one drawing for both (`jmk2.adamov_span`). `Veseli` in the names of `StationsJHC` is Veselí nad Lužnicí.
- **Assumed there, not seen**: Sokolnice's colours follow the designers' picture of the repair, its street side the track side; the veranda of Bílovice since the rebuilding of 2022; Blansko is as photographed in 2018; the street sides of Rájec and Petrov; most intro years.
- **The ordinary city stops** (`station-tram/brno-bezne/`, `station-road/brno-bezne/`, `tools/stoprender/brno_city.py`, 2026-12-28, after the timetable session's 246 stops looked at) are put together from today's post, seven shelters in `SHELTERS` (`tilted` in dark, blue and silver, `arched`, `barrel`, `slats` of the Modřice line, `steel` only for roads) and grounds. Trams: `Tram-Brno-<Track|StreetRail|Street>-<Shelter|Post>[-LED]-<L|P>`; `Track` is the platform beside its own ballast, the two `Street` grounds keep to the kerb because their track lies in a road. Buses and trolleybuses: `Stop-DPMB-<kind>-<L|P|BS>`, among them `Sign-Mast` (plate and case strapped to a lamp mast, one drawing) and `Sign-Verge` (no pavement). `village(…)` knows the grounds `kerb` and `grass` for them.

- **Stops with a look of their own** (`tools/stoprender/brno_own.py`, 2026-12-28), pairs of 8 layouts in `station-tram/brno-zastavky/`: Mendlovo náměstí (also for buses, `Stop-Mendlovo-<L|P|BS>`), Železniční, Tylova, Modřice smyčka, Obřany Babická and Štefánikova čtvrť (`pavilion` in two colours), Lesná Čertova rokle, Pisárky under its road bridge (only blue beams over the track, so the trams show). After the photos on Mapy.com's stop cards, looked at only. Výstaviště has its black shelter in the portal frame, alone (`-Shelter`) and beside the dispatcher's cabin (`-Tower`).
- **Below ground** (`station-rail/brno-podzemni/`, railway tiles): Západní brána (island: -P north / west, -L south / east) and Líšeň Jírova (side platforms: -L north / west), cutaways on the halls of `metro_ug.py`; `word` writes a station's name on the wall, a letter 3 x 5 pixels of the finished picture.

`gen_stops.py` renders the objects of a set in parallel (`--jobs`). Its `merged()` refuses a model name that two modules use: one would silently replace the other, as happened to the town stop of Třebíč, which was drawn as the railway platform. `STOPRENDER_DRAFT=1 … --out DIR --preview DIR` gives a quick coarse look and refuses to write into `sprites/`.

**Seeing a stop in the game** takes a second with the fork's harness. Make a scratch work dir with links to the game's `config`, `text`, `font`, `themes` and to the installed `pak128.cs`, a copy of `../simutrans-122.0/tests/simuconf.tab`, and the freshly built paks in `addons/pak128.cs/`. Then run `../simutrans-122.0/build/default/sim -use_workdir -singleuser -objects pak128.cs/ -nosound -nomidi -addons -forktest SCRIPT` with `SDL_VIDEODRIVER=dummy`. The script uses `newworld`, `track`, `stations NAME X0 X1 Y`, `station NAME X Y` (extensions too), `run 400` (or the buildings show as building sites) and `snap X Y 2 FILE.bmp`.

### Olomoucký kraj (`station-*/olk-*`)

`group: StationsOLK` (`-rail`, `-road`, `-tram`), made on 2026-12-22 from the Olomoucký timetable session's list (`stations.md` in its registers folder) and Wikimedia Commons photographs. Models are in `tools/stoprender/olk.py` (platforms on `brno.v_canopy`, bus stations, the tram stop) and `tools/buildingrender/stations_olk.py`.

- **Platforms** with their open partners: Olomouc hl.n., Přerov, Zábřeh na Moravě, Hranice na Moravě.
- **Buildings**: Olomouc hl.n. and Přerov and Šumperk (Wing + Hall + Wing), Zábřeh (Hall with the glass clock tower + Old), Prostějov hl.n. (Hall + Hotel), Štěpánov, Grygov, Hanušovice (Wing + Hall + Wing), Hranice (Hall + Wing, the Hall on the left seen from the street; the street side is an assumption, all photos show the platforms), and the bus station houses of Olomouc and Mohelnice. `flat_roof` lays the grey sheet inside a flat roof's edging; without it the whole roof takes the colour of the `gutter`.
- **Bus stations** Šumperk, Přerov, Olomouc and Mohelnice (`-L` / `-P`; Mohelnice's planted concrete roof uses the `tint` of `core.rooflights`, so the glazed band keeps the roof's colour), the tram stop Olomouc, Hlavní nádraží.
- **Left out**: the building of Teplice nad Bečvou (under repair), the Prostějov terminal Újezd (no photo).

### Středočeský kraj (`station-*/stc-*`)

`group: StationsSTC` (`-rail`, `-road`), made on 2026-12-22 at the owner's request from the busiest stops of the kraj in the PID timetable. There are no trams in the kraj. Models are in `tools/stoprender/stc.py` and `tools/buildingrender/stations_stc.py`; `stationkit.py` beside it holds the parts shared with the Prague buildings (`block` a plastered house with its roof, `board`, `letters`, `clock`, `track_roof`).

- **Platforms** with their open partners: Kolín, Kutná Hora hl.n., Nymburk hl.n., Lysá nad Labem, Poděbrady, Český Brod, Říčany, Čelákovice, Beroun, Kralupy nad Vltavou.
- **Buildings**: Kolín and Beroun (Wing + Hall + Wing), Poděbrady (Hall + Rotunda), Kutná Hora, Nymburk, Lysá, Český Brod, Úvaly, Čelákovice, Karlštejn, Kralupy, Benešov, Čerčany, Příbram, and the bike tower that stands at several stations.
- **Bus stations** (`-L` / `-P`): Kolín, Příbram, Mělník, Beroun, Benešov (the rust-red roof), Slaný, with the buildings of Příbram and Mělník.
- **The owner's second choice** (2026-12-28, see "Prague"): the platform roofs of Kladno (wide island roof, `-Narrow` for the outer platforms and Kladno-Ostrovec), Strančice and Srbsko (shelter with ends of rusty steel); the houses of Roztoky, Všetaty, Řevnice, Čáslav, Strančice, Velim, Stará Boleslav, Dobřichovice, Lužná, Křivoklát and Libčice, cut to the tiles their old houses take on the owner's map; the order of the pieces is in `station.yaml`. **A footbridge starts at the station building, never only between two platforms** (the owner, twice: Vítkovice and Strančice): `Building-Strancice-EndBridge` is the end of the house with the lift tower and the stairs to the street, and `Rail-Strancice-Bridge` carries the bridge over the track of its own tile, so one stands on every track the bridge crosses, all in one row. The tower of Rajská zahrada is drawn without its bridge, which would end in the air. `Rail-Strancice` has a glass back wall, `-Island` is the same roof as two wings over an island. `Mirrored` in `stations_stc2.py` turns a finished model left to right. Kladno's new house opens in 2027 and is still to be drawn.
- **Still wanted, no current photographs found**: the bus stations Kladno (rebuilt after 2012), Mladá Boleslav, Vlašim, Rakovník, Kutná Hora, Čáslav; the station buildings of Rakovník and Mladá Boleslav hl.n. (a new one is being built). Benešov, Čerčany, Úvaly, Karlštejn and Příbram have a building but no platform of their own.

### Pardubický kraj (`station-rail/pak-nadrazi/`, `station-road/pak-zastavky/`)

`group: StationsPAK`, made on 2026-12-22 from the Pardubický timetable session's list (`stations.md` in its registers folder) and Wikimedia Commons photographs. Platforms are in `tools/stoprender/pak.py`, buildings in `tools/buildingrender/stations_pak.py` (on `stationkit.py`).

- **Platforms** with their open partners: Pardubice hl.n. (`folded`, also in grey for Pardubice-Rosice), Česká Třebová (its lift house only on the end tiles), Choceň, Svitavy (the rooflight band takes the sheet's own colour through `tint`), Ústí nad Orlicí, Letohrad, and the timber shelter of Brandýs nad Orlicí on an outer platform.
- **Buildings** for 13 stations; the order of the pieces, seen from the street, is at the top of `station.yaml`.
- **Everyday stops** (`tools/stoprender/pak_road.py`): the Pardubice city stop as shelter or sign, each also for both kerbs (`-BS`, model wrapped in `both`), panel post, black pillar, Třída Míru, Česká Třebová, the flag sign with a blue plate. `arched_shelter` is one drawing in several looks (frame, bays, poster case, name board).
- **Terminals and bus stations**: Pardubice Terminál A, B and Univerzita (`pointed_roof`), Česká Třebová, Chrudim (two), Litomyšl, Hlinsko, Heřmanův Městec, Polička, Svitavy with the ICOM building. Česká Třebová and Heřmanův Městec differ by side; `-P` above and `-L` below make the whole island. A roof over the far kerb that rises towards the road shows only its edge, so keep its rise small.
- The footbridge of Pardubice hl.n. is in `bridge-road/lavky/`. **Left out**: the roof of Přelouč's island platform (no photo seen); the bus stations of Králíky, Lanškroun, Moravská Třebová and Ústí nad Orlicí (no free photo).

### Královéhradecký kraj (`station-rail/hkk-nadrazi/`, `station-road/hkk-zastavky/`)

`group: StationsHKK`, made on 2026-12-22 from the Hradec timetable session's list (`stations.md` in its registers folder) and Wikimedia Commons photographs. Platforms and bus stations are in `tools/stoprender/hkk.py`, buildings in `tools/buildingrender/stations_hkk.py`.

- **Platforms** with their open partners: Hradec Králové hl.n. (the turquoise roofs, to be replaced by 2031), Jaroměř, Týniště nad Orlicí, Svoboda nad Úpou (the timber wave of the terminal).
- **Buildings** in pieces: Hradec Králové hl.n. (Front, Tower, Wing, End), Trutnov, Náchod, Jaroměř, Jičín, Meziměstí; the order, seen from the street, is at the top of `station.yaml`. The hall of the Terminál HD in Hradec stands beside its road stops. Thirteen more are one tile each. `towers` (Ostroměř, Nový Bydžov, Česká Skalice), `long_house` (Hronov, Hořice, Broumov), `_trutnov` (also Hostinné) and `small_house` (Adršpach, Rokytnice) are one shape in several skins.
- **Bus stations** (`-L` / `-P`): Hradec Králové Terminál HD and the stands before its main station, Trutnov, Jaroměř, Nová Paka, Svoboda nad Úpou, and `Bus-Svoboda-Arch`, the timber barrel over the lane. On the near kerb the back walls are low or clear, so the bus shows.
- **Assumed, not seen**: the street side of Náchod, the colour of Meziměstí's pavilion after the repair, the roof of Hronov.
- **Left out**: the bus stations of Náchod (no free photo of the arc of 2014), Dvůr Králové (being rebuilt) and Pec pod Sněžkou (no photo); Chlumec nad Cidlinou (to be rebuilt from 2027).

### Zlínský kraj (`station-rail/zlk-nadrazi/`, `station-road/zlk-zastavky/`)

`group: StationsZLK`, made on 2026-12-22 from the Zlínský timetable session's list (`stations.md` in its registers folder, written from texts only) and photographs from Wikimedia Commons and vlakemjednoduse.cz. Platforms and bus stations are in `tools/stoprender/zlk_st.py` (`zlk.py` in busrender holds the bus paints), buildings in `tools/buildingrender/stations_zlk.py`.

- **Platforms** with their open partners: Vsetín, Uherský Brod (the glass roof shared by trains and buses), Otrokovice and Staré Město (`arched`), Valašské Meziříčí, Hulín.
- **Buildings**: `slovacko` draws Uherské Hradiště and its mirrored twin Uherský Brod, two pieces each; also in pieces Vsetín (End, Middle), Rožnov pod Radhoštěm, Valašské Meziříčí, Kroměříž, Bystřice pod Hostýnem, Staré Město and Hulín; single ones Luhačovice, Valašské Klobouky, Velké Karlovice, Karolinka, Holešov, Otrokovice; the bus station halls of Uherské Hradiště and Kroměříž.
- **Bus stations** (`-L` / `-P`): Zlín, Uherské Hradiště, Kroměříž and Rožnov are one model in four outfits (`v_bus`); Uherský Brod, Holešov, Otrokovice. `clear` gives them a wider rooflight band in the roof's own colour (`hi` 0.57), so the bus on the near kerb shows.
- **Left out**: Zlín střed (no photo of the house, to be pulled down), the bus stations of Vsetín (new since 30 August 2026, no photo), Luhačovice, Valašské Klobouky and Valašské Meziříčí. The street side of Valašské Meziříčí is assumed.

### Plzeňský kraj (`station-*/plk-*`)

`group: StationsPLK`, made on 2026-12-22 and 23 from the Plzeň timetable session's lists (`stations_rail.md`, `stops_regular.md`, `stations_road.md`) and Commons photographs.

- **Railway** (`plk-nadrazi`, `tools/stoprender/plk_rail.py`, `tools/buildingrender/stations_plk.py`): Plzeň hl.n. (the dome with two towers, the folded roof on two rows of columns, the head platform), Klatovy, Rokycany, Domažlice, Horažďovice předměstí, Plzeň-Jižní Předměstí, Plzeň-Slovany, Sušice, Horšovský Týn, Plzeň zastávka and both stops of Železná Ruda. Since 2026-12-28 also Železná Ruda-Alžbětín (Czech end, middle with the state border, German end), Bezdružice with its wing, Stříbro and Tachov (after a small picture in the kraj's presentation, so less sure). What repeats along the lines went into the ordinary stations: five skins of `House-MiddleGable-…` and the shelters `Teal` and `BlueEdge`.
- **Smaller stations** (`tools/buildingrender/stations_plk2.py`, one tile each, 2026-12-28): Blovice, Holoubkov, Kařízek, Pňovany, Plzeň-Křimice, Blížejov, Horní Bříza, Radnice, Pačejov, Kozolupy, Ošelín, Hamry-Hojsova Stráž and the water tower of Plasy (`Building-Plasy-WaterTower`, good for any old station). Left out: Planá u Mariánských Lázní (no picture after the repair), Nýřany (being rebuilt), Ejpovice.
- **Tram stops** (`plk-zastavky`, `tools/stoprender/plk_tram.py`) on the grounds of `msk_tram.py`: island, kerb and the university line with its painted wall.
- **Road stops** (`station-road/plk-zastavky/`, `tools/stoprender/plk_road.py`):
- **City stop** (`Stop-PMDP-*`): the PMDP sign on two posts (blue square, name plate with the lines, green-framed timetable case), alone or with four shelters; `Arches`, dark green with three small vaults, is the commonest. It is a `village(...)` of `iredo_road.py`; `_shelter` draws all three from a frame colour and a roof profile.
- **Village stops** (`Stop-IDPK-*`): the round IDPK sign on two legs joined by an arch or on one tube (`idpk_head`), alone or with eight shelters: dark green glass (the commonest), the folded steel hut of the west (`Folded`), turquoise with a bent roof, four small barrels, the grey one of 2026 with white rings on the glass, and the plastered, masonry and timber huts of the IREDO set.
- **Bus stations** (`-L` / `-P`): Hlavní nádraží (the broad white roof of 2017) and the Centrální autobusové nádraží, whose roofs go up and down along the island.
- **Bus stations of the towns** (`tools/stoprender/plk_bus.py`, 2026-12-28): Klatovy (the terminal of December 2025: oval shelters and the long roof), Domažlice, Rokycany (also `-BS`), Sušice and Planá with its free letters on the roof; the houses of Terminál Bory and of the bus station Rokycany. Klatovy, Sušice and Planá follow news pictures and street views named in the list.

### Moravskoslezský kraj (`station-*/msk-*`)

`group: StationsMSK`, made on 2026-12-23 and 28 from the Moravskoslezský timetable session's list (`stations.md` in its registers folder, all 26 entries) and Commons photographs. Models are in `tools/stoprender/msk.py` and `tools/buildingrender/stations_msk.py`.

- **Platforms** (`station-rail/msk-nadrazi/`) with their open partners: Třinec, Opava východ (with the glass wing), Frýdek-Místek, Ostrava-Vítkovice, Suchdol nad Odrou, Bohumín (also a tile with the stairs to the subway), Studénka, Ostrava hl.n., Havířov. `Rail-Mosnov` is the airport's train hall, closed over both tracks: one island, so build the second track on the first one's far side (west or north), or the walls stand between the tracks.
- **Buildings**: Ostrava-Svinov, Frýdek-Místek, Opava východ, Ostrava střed, Ostrava-Vítkovice, Český Těšín and Suchdol nad Odrou (one brick pattern, `_tesin_wall`), Bohumín, Karviná hl.n., Studénka, Bruntál, Ostrava hl.n., Havířov and Krnov in pieces, the order at the top of `station.yaml`; Opava západ and Nový Jičín město on one tile.
- **Bus stations** (`station-road/msk-terminaly/`, `-L` / `-P`): Havířov, whose gate `Havirov-Gate-BS` is one tile at the entrance, Ostrava-Svinov, Bruntál (the boat-shaped roof, rounded at the ends of the platform), Karviná hl.n. (the wave), Nový Jičín with yellow railings and Kopřivnice without (also for Třinec), Ostrava ÚAN and Krnov (one arched roof in two outfits), Jablunkov, Rýmařov, Český Těšín, Ostrava-Hranečník, the forecourt of Ostrava hl.n. and Frýdek-Místek (`-L` / `-P` only, until its new terminal). Jablunkov's round roof is drawn straight, in two objects with the pillars 1 and 2, 4 and 5.
- **The footbridge of Ostrava-Vítkovice** (`tools/stoprender/msk_bridge.py`, the owner's correction of 2026-12-28: "it needs to go from the building") is four pieces in one row of tiles across the tracks: `Building-OstravaVitkovice-Bridge` (the office wing with the violet block; the corridor leaves its upper floor), `Rail-OstravaVitkovice-Bridge` on platform 1, `-Bridge-Stairs` on the island's near track and `-Bridge-StairsBack` on its far track. Every piece draws the corridor at the same drawn height (`DECK`, `WALL` in screen px, whatever its `stretch`), so they join. No bridge tool, no free end tile.
- **Numbers on a wall**: `numbered` lays a digit out on the pixel grid of the finished picture, one step per column, and picks the wall by its real direction (`ctx.n` is in the real frame, `ctx.a` / `ctx.c` are not). Drawn in the tile frame, the numbers showed on one road direction only.
- **Assumed, not seen**: the side of the office wing at Ostrava hl.n., the outside of the Mošnov hall; Český Těšín's terminal and Hranečník follow the list's description. **Left out**: the footbridges of Třinec and Ostrava hl.n., which span all tracks, and the glazed stairs there.

**Village and city stops** (`station-road/msk-zastavky/`, `tools/stoprender/msk_road.py`, 2026-12-28, after 134 stops looked at): the yellow `odis` post alone and with nine shelters, the city posts of Opava, Havířov, Karviná / Frýdek-Místek with their shelters, the green arch; `-L`, `-P`, `-BS`. Most shelters are those of the IREDO and Zlín sets in other colours: `tinted(shelter, {old colour: new colour})`. New are `white_hut` (the commonest of the kraj) and `a_frame` (Bystřice).

Ostrava's tram stops (`station-tram/msk-zastavky/`, `VZ-StationsMSK-tram.pak`, `tools/stoprender/msk_tram.py`) were drawn after the list of the Moravskoslezský timetable session and Commons photographs; the owner had asked for them.

- `Tram-Ostrava-<Ground>-<New|Old>[-Shelter]-<L|P>`: four grounds, two styles (anthracite since 2021; yellow post and blue shelter before), with or without a shelter. `Island` has a railing, `Fast` one between the two tracks, `Village` is line 5 with the huts of Horní and Dolní Lhota.
- **`Street` is for tracks laid in a road**: it keeps to the pavement behind the kerb, because the game's cars would drive over an island.
- The post stands only on the tile with the platform's head (`_head_end`: trams run on the right), so mix shelter and open tiles in one platform. L is the platform of the tram running south or west.
- `shifted` moves a kerb shelter of `pak_road.py` across the track. The railings have two thin rails; the real three close to a wall at the 1.8 stretch.

### Village stops of the IREDO area (`station-road/iredo-zastavky/`)

`group: StationsIREDO` (`VZ-StationsIREDO-road.pak`), the ordinary stops of the Královéhradecký and Pardubický kraj, made on 2026-12-22 from the Hradec timetable session's list (`stations_regular_bus.md`, 200 stops looked at). `tools/stoprender/iredo_road.py` puts them together from parts, `village(sign, shelter, ground, across)`: the round sign of either kraj (`KHK` with the dark blue name band, `PAK` all white) alone in the verge or on paving, or with one of nine shelters; Hradec Králové's city stop (`DPMHK`); two older tube posts (`Old`). `-BS` has the shelter on the far kerb and only the sign on the other, as most villages do. To add a shelter write one function and one line in `SHELTERS`.

### Village stops of the Zlínský kraj (`station-road/zlk-bezne/`)

`group: StationsZLK` (in `VZ-StationsZLK-road.pak` with the bus stations), made on 2026-12-22 after 48 stops photographed on Wikimedia Commons. `tools/stoprender/zlk_road.py` uses `village(...)` of `iredo_road.py`: the IDZK sign (`Stop-IDZK-*`, blue square with the striped Z) alone or with nine shelters, four of them the IREDO ones; its own are the walled hut with a tiled roof, the flat-roofed house and the steel box in green, yellow and blue (`STEEL`, one line per colour). `Stop-DSZO-*` is the blue city post of Zlín and Otrokovice.

### Karlovarský kraj (`station-rail/kvk-nadrazi/`, `station-road/kvk-zastavky/`) and Jihočeský kraj (`station-rail/jhc-nadrazi/`, `station-road/jhc-zastavky/`)

- `group: StationsKVK`, begun on 2026-12-28 from the Karlovarský timetable session's list (`stations_rail.md`, 46 entries): Cheb (brick tower, low wings, the blue roof whose red triangles are drawn on its edge, because their real place under the roof never shows), Karlovy Vary (the silver shell in three pieces, the flat roofs, `Rail-KarlovyVary-Iron`, the iron hall roof over platform and track) and Karlovy Vary dolní nádraží. Models: `tools/stoprender/kvk.py`, `tools/buildingrender/stations_kvk.py`. Mariánské Lázně (white over sand-coloured blocks; the platform roof in a double curve with a glass crown), Františkovy Lázně (salmon pink since the repair of 2025), Sokolov (cocoa brown and grey-violet fields, dark green platform roof) and Aš (concrete and brick house, `Building-As-Tower` with the long roof). **Still to do**: Bečov nad Teplou (under repair until 2027).
- Its ordinary road stops (`station-road/kvk-zastavky/`, `VZ-StationsKVK-road`, `tools/stoprender/kvk_road.py`): the round IDOK sign alone and with eleven shelters, new among them `cabin` (raised roof), `mouth` (the plastered box that opens to the road, three colours) and `waves` (yellow, round Cheb); Karlovy Vary's posts `dpkv` (two legs, red-framed case) and `dpkv_led` with the shelter of three arches.
- **Terminals** (`station-road/kvk-terminaly/`, `tools/stoprender/kvk_bus.py`, 2026-12-28, `-L` / `-P` / `-BS`): Karlovy Vary (Tržnice, whose slab thins out to a point at the ends; the green umbrellas and the long bent shelter of the terminal; Horní nádraží), Cheb (`Island` with the red spikes, `Kerb`), Sokolov, Mariánské Lázně (the white waves), Aš (`Bus-As`, once `Bus-As-Clock` with the clock tower), Kynšperk (five in a row are Horní Slavkov), Habartov, Toužim, Kraslice, Nejdek. In `kvk-zastavky` also the pavilion of Františkovy Lázně, Sady, the town posts of Cheb and Mariánské Lázně, the shingle shelter with the IDOK sign; `Stop-IDOK-LeaningBox-Pink` keeps its name but stands upright, as the real pink boxes do. Where no photograph is named in a model it follows the list's words.
- **The other stations** (nos. 21-45, `tools/buildingrender/stations_kvk2.py`): Kraslice (House, Passage, Timber), Nová Role, Nové Sedlo u Lokte (Wing, Entrance, Wing, and `Rail-NoveSedlo`), Chodov (the wedge of 2024), Vojtanov (Block, Hall, Block), Hazlov, Rotava with its goods shed, Mariánské Lázně město, Dolní Žandov, Lipová, Lázně Kynžvart, Aš město, Karlovy Vary-Dvory, Vojkovice, Hřebeny, Potůčky; the funicular stations `Building-LanovkaImperial`, `-LanovkaDiana-Lower`, `-Upper`; in the road pak the house of Chodov's bus station, the airport hall and the market hall of Karlovy Vary. In the ordinary stations `Platform-Ribbed-WoodSlats` (Teplička) and `-BlueWall` (Velký Luh). By words only: Chodov's house, Diana's upper station, the bus station house of Chodov, the airport.
- In a model `ctx.n` is in the real frame and `ctx.a` / `ctx.c` are in the tile's: find a face by `ctx.c`, or it is painted on one road direction only (the clock of Aš).
- `group: StationsJHC`, railway (`station-rail/jhc-nadrazi/`, `jhc_rail.py`, `stations_jhc.py`), begun with the stations on the owner's map: Veselí nad Lužnicí with its red roofs, Jindřichův Hradec, Tábor, Písek (pieces that go on in the next tile are cut by `Clip`), Putim, Volary's wing, and Záhoří, Kardašova Řečice and Božejovice as skins of `stations_vys.red_attic`. České Budějovice (`stations_jhc2.py`: Left, Wing, Hall, Wing, Right, all at `stretch: 1.1` so they join; platforms on iron columns, `-Stairs` with the green railing) and Soběslav followed the same day, then Strakonice, České Velenice (the yellow concrete roofs on tree-like posts), Protivín and Český Krumlov (`stations_jhc3.py`). The smaller ones (nos. 20-37) are in `stations_jhc4.py` and `jhc_rail.py`: Kubova Huť, Lipka, Vimperk, Horní Dvořiště (Block, Link, Block, Mansard), Bechyně, Lipno, Třeboň lázně, Číčenice (House, End), Kaplice, Padařov; the platforms `Rail-Zliv`, `-JindrichuvHradec-NarrowGauge`, `-NoveUdoli` (the timber hall, an outer platform) and `-Tabor-B`; in the ordinary stations `Platform-Low-DarkHut`, `-Low-GableHut` and `-Ribbed-RedTimber`. By words only: Padařov, Tábor B, the log hut, the red timber shelter. Of the second list (no. 38) Sezimovo Ústí, Sepekov and Březnice (`VZ-StationsSTC-Building-Breznice`) are in `stations_ulk3.py`, because they stand on the owner's map; `Platform-Ribbed-DarkBox` is the box of Závišín. The others have near objects.
- `group: StationsJHC`: the village stops (`tools/stoprender/jhc_road.py`): the round sign with the empty white middle, alone and with nine shelters; its own are `Glass` (light grey with the blue line, also the city shelter of České Budějovice) and `Porch`. The city stops of České Budějovice are `Stop-DPMCB-<Sign|Shelter>` and, with the display, `Stop-DPMCB-Display-<Sign|Shelter>`.
- Bus stations (`station-road/jhc-terminaly/`, `tools/stoprender/jhc_bus.py`, `-L` / `-P` / `-BS`): Tábor (red beams, orange stand numbers, the hall as Wing, Hall, Wing) and one roof in three colours for six towns: `Bus-JindrichuvHradec` (also Dačice), `Bus-Kaplice` (also Trhové Sviny, Týn nad Vltavou), `Bus-Bechyne`; České Budějovice on the Mercury roof and Český Krumlov (`sails`: folds of cloth along the tile, the pattern repeats three times), Písek with its house, Strakonice (one roof over the lane, stands on both kerbs, `side: L` only).

### Ústecký kraj (`station-*/ulk-*`)

`group: StationsULK`, begun on 2026-12-28 from the lists of the Ústecký timetable session (`ULK/2026-12-22/stops_regular.md`, `stations_road.md`, `stations_rail.md`) and free street pictures of Panoramax. The ordinary road stops (`tools/stoprender/ulk_road.py`): villages `Stop-DUK-*` with the plain old disc (the kraj has no sign of its own) and seven shelters, new among them `sheet_hut` with the village's name on its front; the towns `Stop-Usti-*` (red pillar), `-Teplice-*` (blue post, yellow back, blue arches), `-Most-*` (yellow name strip, also with the display), `-Chomutov-*` and `-Klasterec-Barrels`, `-Decin-*` (orange-red frame). Tram stops (`station-tram/ulk-zastavky/`, `ulk_tram.py`): Most's low platforms with the railing and the fast line outside the town, and the terminal of Litvínov, whose common platform has its bus edge in `Bus-Litvinov`. Bus stations (`station-road/ulk-terminaly/`, `ulk_bus.py`, `-L` / `-P` / `-BS`): Chomutov, Louny in two colours, Lovosice, Litoměřice (with and without the yellow box), Žatec with its sandstone building (`tools/buildingrender/stations_ulk.py`). Railway (`station-rail/ulk-nadrazi/`, `ulk_rail.py`, `stations_ulk.py`): the platform roofs of Ústí hl. n. (blue wings with oval holes, their timber underside drawn as a board edge), Děčín hl. n. (green umbrella), Lovosice and Roudnice (`Rail-Lovosice`, anthracite), Most and its relatives (one `_skin` in five colours: Most, Bílina, Dolní Zálezly, Chomutov město, Teplice), Litoměřice město (green), and the buildings of Most, Děčín, Teplice, Ústí, Lovosice, Žatec, and in `stations_ulk2.py` Chomutov, Roudnice, Litoměřice město, Ústí západ, Louny, Střekov, Postoloprty (in pieces, the order at the top of `station.yaml`), Obrnice and Prackovice. The rest followed the same day (`stations_ulk3.py`, `ulk_bus.py`): Březno u Chomutova, Litvínov, Kadaň (Hall, Box), Litoměřice horní nádraží (End, Middle), Rumburk (End, Wing, Middle), Varnsdorf, Děčín východ, Podbořany, Kryry, Rybniště, Benešov nad Ploučnicí, Hněvice (also Hrobce), Břvany; the bus stations Roudnice (Karlovo náměstí), Děčín, Kadaň, Varnsdorf with its pavilion. Of Děčín východ only the house in use is drawn. **Left**: rail 26, 32, 33 and the small houses of 36, road 7, 18, 19 (near objects exist).

### Liberecký kraj (`station-road/lbk-zastavky/`, `station-tram/lbk-zastavky/`)

`group: StationsLBK`, made on 2026-12-28 from the list `LBK/2026-12-28/stops_lbk.md`; the owner chose the signs from pictures ("the top part has different orientation" on the red post, then yes). Road stops (`tools/stoprender/lbk_road.py`): `Stop-IDOL-*` with nine shelters, `Stop-Jablonec`, `Stop-DPMLJ-*` for Liberec (red post, grey frame, display, each alone or with a shelter, new `liberec` and `klasterni`), `Stop-CeskaLipa*`. Tram stops (`lbk_tram.py`): `Tram-Street*`, `Tram-Island*` with the glazed railing, `Tram-Own*` for the rebuilt line 11.

Railway (`station-rail/lbk-nadrazi/`, `tools/stoprender/lbk_rail.py`, `tools/buildingrender/stations_lbk.py`, 2026-12-28), begun with what stands on the owner's map: Liberec (Gable, Link, Middle, Link, Gable, all at `stretch: 1.0`; the old iron roofs, `-Stairs`, the timber waves of platform 5 as `-Rear`), Česká Lípa (the folded hall in two pieces, `lipa(high)` cut by `Clip`; the flat platform roof), Turnov, Mimoň, Nový Bor, Doksy, Staré Splavy, and `House-OneStorey-PlainBrick` for the line Liberec - Česká Lípa. Chrastava, Semily and Hrádek nad Nisou share the open platform `Rail-Semily-Open`. In the ordinary stations: `House-TimberTop-<Orange|Grey>` (Křižany, Zdislava, Rynoltice) and `Platform-Ribbed-RailingBlue[Glass]` (the line Liberec - Tanvald - Železný Brod).

Bus stations (`station-road/lbk-terminaly/`, `lbk_bus.py`, `-L` / `-P` / `-BS`): Liberec (green arcades under glass), Semily, Hrádek, Česká Lípa, Nový Bor, Tanvald (`-Tanvald` the mast with the sail, `-Tanvald-Wall` the other kerb), Harrachov (`-Museum` for its end), and Turnov, one slab over the lane with stands on both kerbs. Halls: Česká Lípa, Nový Bor, Tanvald's snack house.

Mimoň and Doksy (with its waiting house) are plain islands with their own shelters; Dubá is `VZ-StationsIREDO-Stop-Old-Hoop`.

**Terminal Fügnerova** is two objects: `Bus-Fugnerova`, the wings over the bus road with stands on both kerbs (`station-road/lbk-terminaly`), and `Tram-Fugnerova-Arch`, the glass arch with the clock on one tile of the tram track (`lbk_tram.py`). The game allows no stop on a crossing, so the arch stands on the tram tile right before the bus road, best on its southern or eastern side, where nothing hides it; with two tracks each gets one. `Tram-Fugnerova[-Shelter]` is the stop in the pedestrian street behind it with the steel hoops, `Tram-Saldovo` Šaldovo náměstí.

More station houses (nos. 9, 13-16, 18-20): Tanvald (two halves), Železný Brod, Frýdlant and Jablonné in three pieces, Jablonec, Hrádek, Chrastava, Semily.

**The smaller stations** (nos. 21-51, `tools/buildingrender/stations_lbk2.py`, none on the owner's map yet): Kořenov (Wing, Middle, Wing), the island building of Liberec (`Building-Liberec-Island`, `-Island-Middle` between two of them), Harrachov, Martinice, Hodkovice, Rokytnice, Raspenava, Zahrádky, Smržovka dolní nádraží, Stráž nad Nisou, Svor, Skalice, Jilemnice, Josefův Důl, Mníšek, Nové Město pod Smrkem, Sychrov, Jesenný, Desná, Rychnov. In the ordinary stations: `House-RedArches-<Cream|Yellow>` (Blíževedly, Stvolínky), `House-ClippedVeranda-<Cream|White>` and `House-ClippedMiddle-Cream` (Martinice - Rokytnice), `House-RedStrips-<White|OffWhite>` (Višňová, Černousy), `House-RisingRoof-<White|Grey>` (Syřenov, Sedlejovice), `Platform-Ribbed-Logs` (Harrachov) and `Platform-Low-ConcreteShell` (Spálov). By words only, without a photograph of today: Harrachov's house, Smržovka dolní nádraží, the blue of Sychrov, the colours of Rychnov and Nové Město, the rising huts.

**The last bus stations** (nos. 9, 10, 13, 14, 16): Frýdlant, Jilemnice with its hall, Stráž pod Ralskem (canopies A and B, drawn straight; their letters are the signs `letter_a` / `letter_b`), the old station of Jablonec nad Nisou with its house, the kiosk of Lomnice nad Popelkou. The loops (N3-N8) need no objects of their own. The list is done.

### Kraj Vysočina (`station-road/vys-zastavky/`, `station-road/vys-terminaly/`, `station-rail/vys-nadrazi/`)

`group: StationsVYS`, begun on 2026-12-28 from the Vysočina timetable session's list (`stations.md` in its registers folder, 51 objects in order of need) and the photographs named in the models.

- **Village and town stops** (`tools/stoprender/vys_road.py`, orders 1 and 2): the round VDV sign alone and with the ten shelters of `iredo_road.py` / `zlk_road.py`, the two-post town signs of Jihlava and Třebíč alone and with the flat glass shelter; `-L`, `-P`, `-BS`.
- **Railway** (`tools/stoprender/vys.py`, `tools/buildingrender/stations_vys.py`): the blue butterfly roof of Havlíčkův Brod, Žďár nad Sázavou (paved) and Jihlava (slabs), Třebíč's platform, and `red_attic`, one house in six skins for seven stations (orders 6, 7, 15).
- **Big stations** (orders 3-5, 8-14): Jihlava město (the orange building of June 2026, its free canopy with the round hole, the island platform), Havlíčkův Brod, Jihlava, Světlá nad Sázavou, Žďár nad Sázavou with the mosaic, Třebíč, Nové Město na Moravě. The order of the pieces, seen from the street, is at the top of `station.yaml`.
- **Bus stations** (`station-road/vys-terminaly/`, `tools/stoprender/vys_bus.py`, `-L` / `-P`, orders 5, 12, 13, 16, 17): Žďár (`-Wall` under the concrete roof, `-Island`), the forecourt of Jihlava město, Třebíč's terminal, Havlíčkův Brod, Nové Město.
- Jihlava's bus station is a style of the lane tiles (`station-road/autobusova-nadrazi`, order 18).
- **On the owner's map** (`stations_vys2.py`, orders 22, 23, 26, 30, 34, 44, 45): Přibyslav with its one-slope roof (`pribyslav`: the slope runs on over both halves of an island, by `tile.near`), Pelhřimov (Block, Hall), Ledeč nad Sázavou, Golčův Jeníkov and Okrouhlice, each with its signal house; the roofed stairs of Ostrov nad Oslavou are `Platform-Ribbed-StairsStone` (half of an island) in the ordinary stations, with `Platform-<Low|Console>-SheetBlue` and `Platform-Ribbed-GlassGrey` (orders 19 and 21). `Stop-VDV-Gabled` is order 20.
- **The rest of the list** (2026-12-28): `stations_vys3.py` has Horní Cerekev (End, Middle, End), Velké Meziříčí (Hall, Canopy, Block), Okříšky, Kostelec u Jihlavy, Křižanov, Moravské Budějovice, Chotěboř, Bystřice nad Pernštejnem, Náměšť nad Oslavou, Stařeč, Jihlava-Staré Hory, the houses of the bus stations Třebíč and Jaroměřice, and `House-PillarHall-White` of the ordinary stations; `Platform-Ribbed-TimberBrick` is the shelter of Vlkov-Osová. The smaller bus stations are in `tools/stoprender/vys_bus2.py`: Velké Meziříčí, Želetava, Telč Hradecká škola, Jemnice (also Kamenice nad Lipou), Ledeč, Luka nad Jihlavou, Račice (`-L` / `-P` only). A roof lower than 14 px needs its own `zmin` for the see-through band (`_glazed`), and `nocut` must not cover the roof itself.
- **Assumed, not seen**: the track side of the Křižanov hall; Želetava, the white hall of Třebíč and the whole of Račice follow the street view, Bystřice the review page.

### Everyday railway stations (`station-rail/bezne-stanice/`)

In the general group `Stations` (`VZ-Stations-rail.pak`, with the narrow platforms), because they stand all over the country. Made on 2026-12-22 from the Hradec timetable session's list (`stations_regular_rail.md`, kinds 1-15 of about 150 stops looked at; kinds 16-18, seen once or twice, are left out). Models are in `tools/stoprender/regular.py` and `tools/buildingrender/stations_regular.py`.

- **`Platform-<edge>-<shelter>`**: three slabs, `Ribbed` (the light concrete blocks of the new rebuilds), `Console` (slabs on consoles, a railing at the back) and `Low` (gravel), each `Open` or with a shelter: precast concrete, glass, masonry, a hut of boards or sheet metal. A shelter is one function in `SHELTERS`; `COMBOS` says which slab gets it.
- **`House-<shape>-<colour>`**: 33 station houses on one tile each (`type: extension`): `OneStorey`, `TwoStorey`, `Halt`, `Block`, `TwinGables`, `MiddleGable`, `Veranda`, `LongLow`. A further colour is one line in `MODELS` and one object. `end_gables` makes a gable roof whose end triangles are wall; `block(shape="x")` paints them as roof.
- **From the Plzeň list (2026-12-28)**: the shapes `LongHut`, `HaltBoards` (its leaning board edge hangs upright, or the camera would not see it), `HaltStepped` and `Clipped` (`clipped_roof` cuts a gable's top off), and more skins (`skin(model, …)`); the shelters `Anthracite` (the railway's newest look), `SteelBlue` and `Panel<Yellow|White>`; since the same evening `House-Flat1970s-<Pink|Beige>`, `Platform-Low-LeaningSheet`, `-Console-ArchedSheet`, `-Ribbed-RedTiles` and `-Ribbed-LongCanopy` (the long flat roof with glass walls of the newest rebuilds; it runs on from tile to tile).
- **From the Karlovarský list (2026-12-28, `tools/buildingrender/stations_kvk.py`)**: `House-Pavilions-…` (the line Karlovy Vary - Mariánské Lázně), `House-TwinGables-<…>` with a veranda, `House-Tall-…` and `House-HeadWing-…` (Ore Mountains); the slab `Narrow` (`narrow_slab`: old slabs on blocks, grass behind, where the shelter stands) with the shelters `WhiteBox`, `YellowBox`, `DoubleBox`, `CutCorners`, `SplitBlocks` and `Braced<Teal|Blue|Brown>`, some also on `Console` and `Low`; `Platform-Console-GreenPassage`, the glazed stair house of the corridor Planá - Cheb, which runs on from tile to tile.
- **From the Jihočeský list (2026-12-28, `stations_jhc.py`)**: `House-BrickTrim-<Ochre|OchreGable|Cream>` (line Zdice - Protivín: Mirovice, Čimelice, Čížová, Vráž, Milín, Tochovice) and `House-HighGable-<Cream|Timber|Ochre|Lemon|White|Pale>` (Volary, Prachatice, Lenora, Volyně, Blatná, Slavonice, Milevsko). `House-TowerEnd-<Ochre|Pale|Lemon|Both>` (`stations_jhc2.py`): the houses of the Emperor Franz Joseph Railway with a tower-like gabled block (Planá nad Lužnicí, Suchdol nad Lužnicí, Třeboň with one at both ends). `Platform-Console-Stairs<Arched|Flat>` and `Platform-Ribbed-StairsArched` are the roofed stairs of the line Tábor - Veselí, which run on from tile to tile; the ribbed one is half of an island. `House-HighMiddle-<Cream|Yellow|Ochre>` (line České Budějovice - Želnava) and `House-TwoVillas-<Yellow|Cream>` (Rybník, Kamenný Újezd) are in `stations_jhc3.py`; the shelters `SteelHut<Grey|Red>` (line Tábor - Bechyně) and `ConcreteHood[Green]` in `regular.py`.
- **From the Ústecký list (2026-12-28)**: the shelters `BlueBox` (19 stations of the Elbe line; on an island take the `Ribbed` one, the console slab has a railing at its back) and `LeaningHut<Blue|Yellow>` (line 131), the slab `WhiteEdge` (`white_slab`, the AŽD line Čížkovice - Obrnice) open and with its glass shelter, and `Platform-Ribbed-Teal`.
- **`Platform-<Ribbed|Console>-Roof<Teal|Blue|Grey|Red>`**: a long V roof (`brno.v_canopy` on the ordinary slab) that goes on tile after tile and as `-Open`. For ordinary stations with a long island roof; build the second track on the first one's far side (west or north).

### Low platforms and stabling yards (`station-rail/nizka-nastupiste/`)

The pieces round the narrow platforms (71 objects in `VZ-Stations-rail.pak`, `tools/stoprender/low.py`, 2026-12-22), after photographs of Velký Osek and Chlumec nad Cidlinou (vlakemjednoduse.cz) and the yard Praha-jih (Commons). The owner's rule: **a narrow platform lies only between two tracks, never as platform 1 at the house, never on the outside, never as half an island.** Those places get:
- `Low-House-<Tiles|Asphalt|Paving>`: platform 1 along the station house. The `-BlackCanopy` / `-GreyCanopy` tiles go only where the house stands behind them.
- `Low-Platform-<Slabs|Gravel|Paving|Asphalt>`: islands and outer platforms, with five shelters. Slabs with grass between them is the real Chlumec.
- `Yard-<Grey|Cinder>`: flat paths for stabling yards (`-Power`, `-Mast`, `-Crossing`, `-Walkway`). Each tile draws half a path on both sides of its track, so two neighbours share one whatever side the engine gives them.

Lamp and `-Bench` tiles alternate; one shelter per platform is enough. One look per station, variety between stations. A model's `band` attribute makes `gen_stops.py` draw the crossing of `gen_platforms.py` under it, so it continues the narrow platforms' crossing to the pixel. Pieces: `-Crossing` at platform 1 or an outer platform, `-CrossingThrough` where tracks follow behind an island, `-CrossingEnd` on the far half of the last island. The crossing pieces also take mail, because they replace the native service crossing, which does.

### Bus layover bays (`station-road/odstavne-stani/`)

`VZ-Stations-road.pak` holds three road stops where buses wait out their layover beside the road: `BusLayover-DeadEnd` (`layover=3`, 4 layouts in stock terminal order, two bays at ±0.25 tile and a paved turning area), `BusLayover-OneSide` (`layover=1`, 4 layouts: N-S bays east, E-W bays north, N-S bays west, E-W bays south, two bays at 0.275 / 0.415) and `BusLayover-BothSides` (`layover=2`, 2 layouts, bays at ±0.40). An object sets `layouts:` in station.yaml when it has fewer than 16. The `layover` key exists only in the simutrans-122.0 fork, so the set is `makeobj: fork`; installed since 2026-10-10 with fork exe d2dd317. The engine parks buses at these bay centres (map frame, tile units from the road centre line; native asphalt ±0.335, lanes ±0.135), so keep `tools/gen_layover.py` and the engine in step. Regenerate with `python tools/gen_layover.py station-road/odstavne-stani`.

### Bus stations (`station-road/autobusova-nadrazi/`)

`VZ-BusStations-road.pak` builds a bus station from 1×1 lane tiles with stand bays: a loading bus stands in a bay off its lane, so the others drive past it. The `standbay` key exists only in the simutrans-122.0 fork (engine session simutrans-122-0-82, 2026-11-29), on top of `layover=2`:
- `*-Stands` (`standbay=1`): stand bays on both kerbs, 2 layouts.
- `*-StandWait` (`standbay=2`): a stand bay on the island kerb and a plain waiting bay (Hold only, not a stand) on the other. It has 4 layouts by stand side (0 east, 1 north, 2 west, 3 south, the BusLayover-OneSide order), and placing it again turns it round.
- `*-Island` and `*-Building` are station extensions: the other half of an island (lawn behind), and the station building behind half an island.

Each tile draws half an island along each stand edge. Two neighbouring lanes therefore share one island, and a row of tiles makes one continuous roof. Canopy parts on the near (east or south) edge go into the front image. The engine parks a loading bus 0.36 from the lane centre and a waiting one at 0.40, and `tools/gen_busstation.py` draws the kerbs there, so keep the two in step.

Like the Prague stops, the tiles are drawn taller than the vehicles (`stretch: 1.8` in station.yaml, the owner's pick of 2026-11-30): every height is multiplied, the plan is not, the kerb is drawn 3.5 px and the canopy underside about 29 px up. The higher roof helps: at true height it covered the bus in the stand bay under it down to the wheels, while at 1.8 its image falls on the driving lane beside the island, so no rooflights are needed (fork harness, all 21 stands of the `standbays_pulse` layout taken). `--stretch S --out DIR` renders another factor without touching `sprites/`.

Three styles:
- `Jihlava`: dark blue-grey corrugated roofs, lanes in granite setts (2026-12-28; no building).
- `ICOM1`: ICOM transport's stations at Pelhřimov and Humpolec. Terracotta roof tops on blue steel (aerials), grey pavers with a red band, the white gabled ICOM building. Chosen over blue tops on 2026-11-29; `--roof blue --preview DIR` renders those for comparison.
- `General`: a nondescript Czech station.

Pelhřimov is two lanes of 7 tiles: lane A `ICOM1-Stands` (buses enter from the south), lane B `ICOM1-StandWait` layout 2, one-way southbound (one-way signs on the plain road at its ends, since a stand tile holds only one sign) so no bus loads in its lane. `ICOM1-Building` stands west of lane A by stands 15/14, 15 tiles in all (timetable session, 2026-11-29). Lane A's own edge draws half the west island; `ICOM1-Island` tiles west of it would make it full width, left out for the least space.

Installed since 2026-11-29 for the Mac app (fork e68afcf); an older exe (the Windows PCs until `steam-fork.sh update`) reads these as plain layover tiles. Regenerate with `python tools/gen_busstation.py station-road/autobusova-nadrazi [--only SPRITE] [--preview DIR]`.

## Industries (`industry.yaml`)

City consumer industries live under `industry-<location>/<set>/industry.yaml` (e.g. `industry-city/supermarkety/`) and are grouped by `group:` like stations: `group: Supermarkets` in `industry-city/` builds `dist/VZ-Supermarkets-city.pak`. Object `name=` is `VZ-<group>-<id>` (e.g. `VZ-Supermarkets-Kaufland`); `name_en` / `name_cs` are the display names and the optional `details_en` / `details_cs` become the `factory_<name>_details` text of the info window's Details tab.

```yaml
group: Supermarkets
defaults: {location: city, electricity_amount: 0, electricity_boost: 0, mapcolor: 147}
goods:                                # input goods profiles
  store:
    - {good: food, capacity: 25, suppliers: 1, factor: 5}   # inputgood/-capacity/-supplier/-factor
classes:                              # size classes: default goods profile + shared fields
  store: {goods: store, fields: {productivity: 55, range: 55, passenger_demand: 1, passenger_boost: 12}}
objects:
  - id: Zabka                         # name= suffix
    sprite: zabka                     # sprites/zabka.png
    dims: [1, 1]
    class: store
    # goods: cash_carry               # optional: another goods profile
    generate: {model: store, brand: zabka}   # tools/gen_shops.py model + brand
    fields: {distributionweight: 3, intro_year: 2008}
    name_en: "Žabka"
    name_cs: "Žabka"
```

The build emits `obj=factory` with `defaults`, the class fields and the object fields (in that order, later ones win), the goods profile as `inputgood[i]`…, and `dims=X,Y,4`. Every object has **four layouts and two seasons** on one sheet: row = `season * 4 + layout`, column = tile `y * w + x` of that layout (odd layouts swap the dims). makeobj keys tile images as `backimage[layout][y][x][height][phase][season]`. Map rotation turns layout L into L − 1 (`gebaeude_t::rotate90`), so layout L + 1 must be layout L turned a quarter anticlockwise: layout 0 has the shop front facing south, 1 east, 2 north, 3 west. Only use goods that some pak128.cs factory produces; `sugar` and `soft_drinks`, which the upstream shops list, have no producer.

Sheets are **generated**: `python tools/gen_shops.py industry-city/supermarkety [--only <sprite>] [--preview <dir>]` (needs numpy + Pillow). It ray-casts axis-aligned boxes and ellipsoids over a textured ground plane with the same pak128 lighting as `gen_platforms.py`, assigns every sample to the tile its surface stands on (anything that can hide a surface stands further south or east, so the engine's back-to-front tile order reassembles the building), and stamps pixel-font signs onto walls and roof logos in world orientation, so they read left to right in every layout. There is one building model per size class (`store` 1×1, `market` 1×2, `hyper` 2×2), shared by all chains of that class; a chain (`BRANDS` in the generator) sets the colours, sign lockup, emblem, roof logo and lorry livery. Shop glass uses the lit-window specials and sign lettering or lightbox boards the lamp specials, so shops glow at night; roof logos and lorries use plain colours. Grass and snow match the pak128.CS temperate and snow ground textures. Change the art in the generator and regenerate; don't paint the sheets by hand.

`industry-city/restaurace/` (`group: Restaurants`, `VZ-Restaurants-city.pak`) holds upstream city factories ported 1:1 instead: Sarlock's Simutrans Fried Chicken from pak128.cs `factories.pak`, with its art, goods, productivity and range unchanged and the passenger and mail values of a 1×2 supermarket. Upstream it had passenger demand 50 against 3 for a supermarket, and distribution weight 40, so a map filled up with them (owner, 2026-10-25). The port spawns at weight 2. The native stays installed by the owner's choice, so the port is named "Simutrans Fried Chicken (VZ)" to tell the two apart in the Build industry list; the save's SFCs were renamed to the port. Keep `productivity` as upstream: a factory's passenger demand is scaled by its saved production base over the type's `productivity`. `python tools/factory_extract.py <pak> <factory name> <out.png> [--front-offset X Y]` writes such a sheet from a compiled pak and prints its data in industry.yaml terms. An animated sign is front images: an object with `front: {offset: [X, Y]}` has them below the back images (row `8 + (season * 4 + layout) * tiles + tile`, column = phase), drawn X, Y px up-left of their place so a sign that overhangs its tile fits its cell; build.py emits them with that offset.

## Buildings (`building.yaml`)

City buildings live under `building-<location>/<set>/building.yaml`, grouped by `group:` like stations. `building-city/obecni-urad/` (`group: VillageHalls` → `VZ-VillageHalls-city.pak`) holds the village halls (obecní úřad) of the fork's villages (simutrans-122.0, `documentation/fork-regions-plan.md` section 4). A village is a named part of a city with its hall at the centre. Object `name=` is `VZ-<group>-<id>`, and the display names are `name_en` / `name_cs`.

The build emits `obj=building`, `dims=1,1,4`, the set's `defaults`, then the object's `fields` (later ones win), and `backimage[layout][0][0][0][0][season]` for every non-empty sheet row. Every object is 1x1 with four layouts and two seasons, one image per row: row = `season * 4 + layout`, column 0. Layout 0 has the front facing south, 1 east, 2 north, 3 west. Layout L + 1 is L turned a quarter anticlockwise, as `gebaeude_t::rotate90` expects. The fork faces a hall's front to its first road neighbour in that order (none: layout 0). Layouts 2 and 3 show the back, so the turret, siren and flags rise above the roof. `needs_ground: 1` keeps the engine's grass or snow under the sprite; leaving `climates` out means all land climates.

The halls are `type=villagehall` (`building_desc_t::village_hall` 40, fork d555477), which only the fork makeobj knows, so the set is `makeobj: fork`. An exe before d555477 ignores them ("unknown subtype"), so the pak loads everywhere; the fork harness's `list villagehalls` lists them. The game picks at random among the halls available that year, seeded by the hall's position, so every variant is dated and none retires:

| Object | Look | Intro |
| --- | --- | --- |
| `Stary` | older hall: one storey, ochre, red tiles, bell turret (zvonička) on the ridge, flag pole, notice board | 1800 |
| `Venkovsky` | Cvejnas's native `building.ObytnyDum` with the same turret and a flag pole; no snow image, like the native | 1800 |
| `Povalecny` | post-war MNV: two storeys, grey brizolit, low hipped sheet roof, the siren on its mast, three flag poles | 1950 |
| `Renovovany` | `Stary` renovated: cream, white windows, darker tiles, flower beds | 1995 |

The owner kept all four on 2026-12-02. Sheets are generated: `python tools/gen_buildings.py building-city/obecni-urad [--only SPRITE] [--preview DIR] [--reference PNG]`. Models are in `tools/buildingrender/village.py`, on the SDF renderer of `tools/stoprender/core.py`: each model is written facing south and is turned per layout by `Rot`, a real rotation, never the station mirror. The yaml's `stretch` (1.4) is measured against the native house. Native-based halls are in `tools/buildingrender/native.py`: the house frozen in `src/` as extracted (buildings have no image offset), with the turret rendered onto each view's ridge. `--preview` puts each layout on grass, with `--reference` tiles (e.g. a native house) at both ends.

## Footbridges (`bridge.yaml`)

`bridge-road/lavky/` (`group: Footbridges` → `VZ-Footbridges-road.pak`) holds the footbridges (lávky) of Pardubice hl.n. and Skalice nad Svitavou, asked for by the owner on 2026-12-28 and approved from pictures. The covered one of Osová Bítýška with its brick-red lift towers followed the same day, after the Vysočina list. The one of Ostrava-Vítkovice leaves the station building, which a bridge end can't show, so it is made of station pieces (see "Moravskoslezský kraj"). Models are in `tools/stoprender/footbridge.py`; `python tools/gen_bridges.py bridge-road/lavky` draws the sheets.

- To the game a footbridge is a road bridge (`obj=bridge`) of any length. It runs from a free flat tile to a free flat tile over tracks and platforms; only the two end tiles must hold no stop.
- A bridge from flat ground stands two levels up, 32 px, just over the drawn station roofs. A span's tile is drawn at that height, so its picture is modelled from the ground up and moved down 32 px (`DECK`), pillars included; the engine's own pillars are not used. One pillar stands on each tile's northern or western edge, the middle of an island platform.
- `build.py` writes `backimage[ns|ew]`, `backramp` / `backstart` (one level) and `backramp2` / `backstart2` (two levels) for `n s e w`, each with a snow picture; the direction is where the bridge goes on. An end on a slope (`backstart`) has a picture of its own (`on_slope`): the deck runs level into the hillside, without stairs or lift; the game draws it at the height of the slope's upper edge.
- The engine lays a piece of road in front of each end. Remove it, or connect it to nothing: then no city car drives over the footbridge.

## Signals (`signal.yaml`)

Rail signals live under `signal-rail/signals/signal.yaml` (`group: Signals` → `dist/VZ-Signals-rail.pak`). Object `name=` is `VZ-Signals-<id>`; `fields` are the makeobj roadsign keys (`is_signal`, `is_presignal`, `free_route`, `is_longblocksignal`, `single_way`, `end_of_choose`, `min_speed`, `cost`, `offset_left`, `intro_year`, …). The build emits `obj=roadsign`, `waytype=track`, `Image[4*row+col]` for every state row, then `cursor` and `icon`.

Sheet layout (from `tools/sign_extract.py` and `tools/gen_signals.py`): 4 columns, the image directions N, S, W, E, by one row per state, plus a last row with the cursor in col 0 and the 32×32 icon in col 1. The engine uses states 0 (red) and 1 (green) for plain, long, P and hradlo signals, and state 2 for presignals, so those ship 8 and 12 images. In the simutrans-122.0 fork choose and LT signals (e43fc17) and autoblocks (c9ac259) with exactly 12 images also show state 2, yellow. Don't go past those counts: a plain signal with 16+ images has its images 8+ read as a second set for electrified track (`signal_t::calc_image`).

Two keys exist only in the simutrans-122.0 fork (PR #4): `is_platformsignal=1` (P, with `is_signal=1`; 8 images) and `station_boundary=1` (LT: 4 images for a static board like D3-LT, or 8 / 12 for red, green and yellow aspects; the fork shows an LT's aspects instead of treating it as a traffic light). A third, `is_blockpost=1` (with `is_signal=1`; 8 images), marks the hradlo (block post) signals, and a fourth, `is_autoblock=1` (with `is_signal=1`; 12 images: red, green, yellow), the automatic block signals: red while the block ahead up to the next signal is reserved or occupied by another train, otherwise green when the block ends at another autoblock and yellow (since fork c9ac259) when it has a switch or ends at any other signal, a station boundary or a buffer stop (an 8-image autoblock shows green instead); running and reservation are those of a plain signal. Autoblocks belong on double track or plain block lines, not between a P and its LT (a signal there turns the P's section mode off). The fork's tool places autoblocks one-way only (clicking again turns them round); a Block signal placed two-way before fork 4740a3e stays two-way, where its aspect can be wrong though driving is not affected. The stock makeobj silently drops them, so the set says `makeobj: fork` and builds with `MAKEOBJ_FORK_PATH`. Where that variable is unset, the build skips the pak and the install step keeps the installed copy. (`install: false` on a set would build it into `dist/hold/`, which is never installed.)

- **D1**, in three styles: `New` (AŽD 70), `Old` (SSSR mast signals) and `Dwarf` (SSSR dwarfs). Each style has Block, Main, Shunt, PreSignal, Choose, Long, P and LT (`VZ-Signals-D1-<Style>-<Function>`). The style is only the look; the function is shown by a plate (štítek) under the head in the real D1 colours, except Main. Block is the automatic block signal (`is_autoblock`, generator function `autoblock`): white plate and white mast (D1 čl. 69), in 12 images: red, green, yellow (one yellow lamp, výstraha; the dwarf's green lamp recoloured). Main is the plain signal (red until a train reserves the block) with the hradlo's look on a two-lamp head (red and green only, red-white mast) and no plate at all, the only D1 signal without one. Shunt blue, presignal black, long red, choose red plus a direction indicator box on top of the head, lit when a route is set, in 12 images: red, green, yellow (the train was sent to another platform than its schedule's, or through a diverging route; two yellows on AŽD 70 and SSSR, one on the dwarf), P red plus a white track-number plate. LT is the style's entry signal (vjezdové návěstidlo): the entry-signal head, a solid red plate with a white L and no direction box, in 12 images: red (no train let in), green (straight route through the throat), yellow (diverging route: two yellows, 40 km/h, on the AŽD 70 5-lamp head with the calling-on lamp and on the SSSR double head; one yellow on the dwarf). Hradlo signals: `D1-New-AH` (automatic, AŽD 70 with a relay cabinet) and `D1-Old-Hradlo` (manual, SSSR with the block post hut, drawn in the N and W images only so a placed pair shows one hut); both have the red plate and red-white mast band that ČD D1 čl. 67 gives every main signal except automatic block ones.
- **D3**: `VZ-Signals-D3-LT` is the plain lichoběžníková tabulka (D1 čl. 976, drawing Ž09-3). `VZ-Signals-D3-P` is a low Místo zastavení board (čl. 988) with no lamp, so red and green look the same (user's choice: the train's behaviour shows the state). Boards stand across the track and are drawn in the pak128 projection, like pak128.cs's `Minimum*` boards: the painted face in the N/W images, the grey back in S/E, slanting 1 px per 2 px.
- **1:1 ports**: the one-way and end-of-choose signs, the Minimum speed boards and RailGate, under `VZ-Signals-<original name>`.

The D1/D3 sheets are generated from the extracted pak128.cs art in `signal-rail/pak128cs-source/` (all 76 objects of `infrastructure.rail_signals.pak`, with `objects.yaml`): run `python tools/gen_signals.py signal-rail/signals [--only ID] [--preview DIR]`. To change the art, change the generator. Lamps use the always-lit specials `FF211D`, `01DD01`, `FFFF53` and `0101FF`. `signal-rail/migration-map.tsv` maps every old pak128.cs signal name to its VZ successor, keeping the same function flag, for the savegame migration. The mechanical ČSD semaphores (`Mechanic_*`) are not in the VZ pak. They are kept, with their original names, in `legacy/rail-signals-mechanic/infrastructure.rail_signals_mechanic.pak`, a committed backup built with the stock makeobj from the `.dat` and sprites next to it.

### Road signs (`signal-road/`)

`signal-road/dalnice/` (`group: Signs` → `VZ-Signs-road.pak`) holds the Czech motorway signs IZ 1a, IZ 1b (green), IZ 2a and IZ 2b (blue): one-way signs, the start ones with a minimum speed of 80 and 50 km/h. `python tools/gen_roadsigns.py signal-road/dalnice/sprites` draws them pixel by pixel (variant C, the owner's pick of 2026-12-23) on the posts of the old `Autobahn_*` signs. Those twelve are out of the pakset: `tools/pak_drop.py` cuts objects out of an upstream pak and leaves the rest byte-identical, and `compat.tab` turns the old names into the new ones when a save is loaded (`legacy/pak128cs-road-signs/README.md`).

`signal-road/ulice/` (same pak) holds the street signs one way (IP 4b), no entry (B 2), both on one tile and the roundabout with give way (C 1 under P 4), approved by the owner on 2026-12-28. `python tools/gen_streetsigns.py signal-road/ulice/sprites [--preview PNG]` sets them pixel by pixel like the stop signs: no white rim, no half tones, the arrow upright and even on a slanted plate. Since the same evening also minimum speed 30 / 50 / 80 / 100 (C 6a, `Minimum-30` …) and road closed (`RoadClosed`: B 1 over the barrier Z 2 across the whole road), both for the two directions of the road. The owner wants only signs that exist on Czech roads, so the pakset's own choose signs stay (four proposals were turned down). They replace pak128.cs's `OneWay`, `NoEntry`, `RoundAbout`, `Minimum30` to `100`, `RoadClosed` and the `_Zn` twins, which are out of the two old paks (`legacy/pak128cs-road-signs/README.md`).
- The game asks for the picture of the direction the traffic comes from (N, S, W, E). A one way sign faces that traffic; a no entry sign faces whoever would come in at the other end, so its pictures face S, N, E, W and it carries `faces_exit=1` (fork ebd58ac: on a bend the picture goes by the way out); the roundabout sign stands on the ring and faces the driver of the arm before it.
- `parts: 2` in the yaml makes the last two picture rows `part[0..7]` (the one way and the no entry sign alone, for bends). More than four `Image`s would make a road sign a traffic light for older programs.

## Names and Build window cards (`names/`)

The fork's Build window (owner, 2026-12-22) shows every buildable object as a picture card and keeps the versions of one thing on one card. The pakset supplies the names and the cards; every run of `build.py` writes them and the install copies them:

- `dist/text/en.VZ-Names.tab` / `cz.VZ-Names.tab`: names for other authors' objects that have none, plus the Czech of all card words.
- `dist/build/VZ-cards.tsv` (our objects) and `VZ-cards-other.tsv` (everybody else's), one object a line: object, card, place, `switch=value` fields. The format is `docs/build-window/SPEC.md` in the OneDrive Simutrans folder. An exe without the window ignores `build/`.

Sources:

- **Our stations and signals** carry a `card:` in their yaml: `card: {name: "Praha hl.n.", place: "Praha", Roof: "Canopy"}`. `name` is the card, `place` the place filter, `section` moves the object to another section of the window (`"Bus stations"`, the one the game can't tell by itself), every other key is a switch and starts with a capital letter. A new station or signal object gets one. Two objects of one mode with the same card must differ in a switch; the build fails otherwise.
- `names/cards.tsv`: the cards of other authors' objects. `names/texts.tsv`: their names, only where the pakset's own `en.tab` / `cz.tab` has none (an empty field = the pakset's text stays).
- `names/words.tsv`: English → Czech for every card name, switch and value. The build fails on a word that is missing here. These words share the game's one text table, so never use one the game already has for something else (`None`, `Post`, `Goods`, `General`, `Origin`); say `No roof`, `Grey pole`, `For freight`.

Since 2026-12-22 every object the player can meet has a text in both languages (4,036 had none in one or both): vehicles follow the pattern of the pakset's own texts, wagons name the category they carry (read from the pak), `RES_LL_NN` buildings have only level and number. The game reads `*.VZ-Names.tab` after `cz.tab` / `en.tab` and the later text wins, so an entry here also replaces a pakset text, such as the Czech names `cz.tab` cuts at 60 characters. No `%` in a text: the game may take it for a format code.

Names state the version: "Označník TSK, starý přístřešek, vlevo". `Side` is `Left side`, `Right side` or `Both sides`; use the existing switch words before inventing one. Object names never change, saves use them. An object nobody can identify gets no name and goes on a list instead of a guess.

## Patched upstream paks (`legacy/`)

An upstream add-on with an art bug is fixed in place rather than ported, when saves use its objects: the pak keeps its name and object names. `python tools/pak_erase.py <in.pak> <out.pak> <building> <tile> <back|front> X0 Y0 X1 Y1 [--colour RRGGBB]` erases pixels from one building image and re-encodes it as makeobj does (it first checks that it re-encodes every image of that pak byte for byte). `legacy/few-bus-stops/` holds VTPsim's `FewBusStops1.pak` (the TSK 1970 stop): the original, the patched copy to install and the command, since 2026-11-29. `legacy/pak128cs-road-stops/` holds the pakset's own `infrastructure.road_stops.pak`, patched on 2026-11-30: the same `#DEFFFF` disc removed from the modern TSK shelter `_P` (layouts 3 and 7). Install such a pak by copying it over the one in `PAK_TARGET_DIR`; build.py doesn't touch non-VZ files.

## Localization

For each agency-mode pak, the build emits one `en.<pak-basename>.tab` and one `cz.<pak-basename>.tab` (e.g. `en.VZ-CeskeDrahy-rail.tab`, `cz.VZ-CeskeDrahy-rail.tab`) into `dist/text/`, covering every object across every family and livery in the pak. These files install into `PAK_TARGET_DIR/text/` alongside the pak's main `cz.tab` / `en.tab` — that's the only place Simutrans's translator scans for loose translation files. Filename rules (from `translator::load_files_from_folder`): the language code must be a dot-separated prefix or suffix (`cz.foo.tab` or `foo.cz.tab` both match; `cz_foo.tab` does not). Czech uses `cz`, not `cs`, to match this pak's language code. Files are UTF-8 with BOM — Simutrans's `is_unicode_file()` auto-detects the BOM and decodes correctly for any language, so full Czech diacritics are preserved in both `cz` and `en` strings. Each `.tab` file is a bare list of pairs:

```
<object name #1>
<display name in this language>

<object name #2>
<display name in this language>
```

Display string templates (built into `build.py`) — vary by mode:
- Rail (uses Czech railway "class/řada" nomenclature):
  - EN: `<agency_en> Class <id> <family_en> <role_en> (<name_en>)`
  - CS: `<agency_cs> řada <id> <family_cs> <role_cs> (<name_cs>)`
- Bus, tram, and all other modes (no class numbering scheme — the family name names the model):
  - EN: `<agency_en> <family_en> <role_en> (<name_en>)`
  - CS: `<agency_cs> <family_cs> <role_cs> (<name_cs>)`

The set of class-prefix modes is defined as `MODES_WITH_CLASS_PREFIX` in `build.py` (currently `{"rail"}`). `<id>` uses the natural dotted form (e.g. `Class 814.0`). Encoding: UTF-8 with BOM (see above). Czech display strings use full diacritics; diacritics-free forms are reserved for filenames and object `name=`.

### Livery `name_en` / `name_cs` convention

Translate color descriptions; keep proper nouns (agency names, region names, designer names) in Czech in both languages.

- `žluto-zelená` → `name_en: "yellow-green"` (color: translated)
- `šedo-červená` → `name_en: "grey-red"` (color: translated)
- `PID šedo-červená` → `name_en: "PID grey-red"` (PID kept; color translated)
- `Plzeňský kraj`, `Pardubický kraj`, `Kraj Vysočina` → `name_en` stays identical to `name_cs` (region names not translated, retain diacritics)
- `Najbrt 2` → `name_en` stays identical to `name_cs` (designer name)

## Scope rules

- Only ship variants the user has explicitly asked for. Upstream sets often include trio, bike-carrier, etc. variants — leave them out unless requested.
- Strip unreferenced sprite columns/rows; keep PNGs minimal.
- All addon assets use the `VZ-` filename prefix so this addon set never collides with the upstream pak being shadowed.
